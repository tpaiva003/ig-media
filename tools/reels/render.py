#!/usr/bin/env python3
"""Reels a partir de um spec JSON, nos dois estilos aprovados pelo Tiago (dez 2026).

  python3 render.py specs/RA-007.json [saida.mp4] [--frames 1.0,9.5]   # --frames: só tira imagens de controlo

Estilos ("style" no spec):
  chat     conversa estilo telemóvel: cenas (grupo ou conversa a dois), mensagens com hora, a escrever,
           separadores de dia, link com pré-visualização da marca, sobreposições e cartão final da marca.
  kinetic  tipografia rápida: batidas com palavras grandes (pop, shake, list, count) e fundo de destaque.
Tema ("theme"): cores e letras do cartão final e da pré-visualização; letras em fonts/.
Caras em faces/: geradas por IA, pessoas que não existem, CC0 (github.com/faker-js/assets-person-portrait).
Música original sintetizada (music2.py), diferente para cada reel e um plim por mensagem no estilo chat.
"""
import json, pathlib, subprocess, sys, wave, tempfile, shutil
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
FPS = 30

def font_css(theme):
    out = []
    for fam, f in theme.get("fonts", {}).items():
        p = (HERE / "fonts" / f["file"]).as_uri()
        out.append(f"@font-face{{font-family:{fam};src:url('{p}');font-weight:{f.get('weight','100 900')};font-style:{f.get('style','normal')}}}")
    out.append(f"@font-face{{font-family:R;src:url('{(HERE/'fonts'/'Roboto.ttf').as_uri()}')}}")
    return "\n".join(out)

def build_html(spec, path):
    tpl = (HERE / f"{spec['style']}.html").read_text()
    for sc in spec.get("scenes", []):
        if sc.get("avatar", {}).get("face"): sc["avatar"]["img"] = (HERE / "faces" / sc["avatar"]["face"]).as_uri()
    for p in spec.get("people", {}).values():
        if p.get("face"): p["img"] = (HERE / "faces" / p["face"]).as_uri()
    html = tpl.replace("/*FONTS*/", font_css(spec["theme"])).replace("<script>", "<script>window.SPEC=" + json.dumps(spec, ensure_ascii=False) + ";</script><script>", 1)
    path.write_text(html)

def capture(html, outdir, times=None):
    from playwright.sync_api import sync_playwright
    outdir.mkdir(parents=True, exist_ok=True)
    errs = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(html.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        total = pg.evaluate("setT(0)")
        ts = times if times is not None else [i / FPS for i in range(int(total * FPS))]
        for k, t in enumerate(ts):
            pg.evaluate(f"setT({t})"); pg.screenshot(path=str(outdir / f"f{k:05d}.jpg"), type="jpeg", quality=90)
        b.close()
    if errs: raise SystemExit("erro na página: " + errs[0])
    return total

def audio(spec, total, path):
    subprocess.run([sys.executable, str(HERE / "music2.py"), str(total), str(path), spec["id"], spec.get("music", "calm")], check=True)
    if spec["style"] != "chat": return
    w = wave.open(str(path)); sr = w.getframerate(); ch = w.getnchannels()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, ch).astype(np.float32) * 0.55; w.close()
    for sc in spec["scenes"]:
        for m in sc["items"]:
            if m[1] == "chip": continue
            d = int(sr * 0.12); t = np.arange(d) / sr; f = 990 if m[1] == spec["me"] else 1320
            bl = (np.sin(2*np.pi*f*t)*np.exp(-t*38) + 0.5*np.sin(2*np.pi*f*1.5*t)*np.exp(-t*50)) * 5200
            s = int((m[0] + 0.05) * sr); e = min(len(a), s + d); a[s:e] += bl[:e-s, None]
    w = wave.open(str(path), "wb"); w.setnchannels(ch); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(np.clip(a, -32767, 32767).astype(np.int16).tobytes()); w.close()

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    spec_path = pathlib.Path(args[0]); spec = json.loads(spec_path.read_text())
    out = pathlib.Path(args[1]) if len(args) > 1 else pathlib.Path(spec["id"] + ".mp4")
    work = pathlib.Path(tempfile.mkdtemp(prefix="reel-"))
    html = work / "page.html"; build_html(spec, html)
    if "--frames" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--frames") + 1].split(",")]
        capture(html, out.parent / (out.stem + "_chk"), ts); print("imagens em", out.parent / (out.stem + "_chk")); return
    total = capture(html, work / "f")
    audio(spec, total, work / "a.wav")
    tmp = out.with_suffix(".tmp.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(work / "f" / "f%05d.jpg"), "-i", str(work / "a.wav"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "44100",
                    "-af", f"afade=t=out:st={total-1.5}:d=1.5", "-shortest", "-movflags", "+faststart", str(tmp)], check=True)
    tmp.rename(out); shutil.rmtree(work); print(out)

if __name__ == "__main__":
    main()
