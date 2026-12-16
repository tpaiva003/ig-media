#!/usr/bin/env python3
"""Verificador de reels: técnica do MP4 (o que o Instagram aceita), textos (regras das marcas) e contas.
  python3 qa_reels.py lista.json      lista: [{"id","mp4","brand","texts":[...],"caption":"...","math":[["expr", valor_esperado, tolerancia]]}]
Sai com 1 se houver erros."""
import json, re, subprocess, sys
BANNED = {"contasorg": ["revolucionário", "o melhor", "feedback", "deadline", "update", "últimas vagas"],
          "semsuor": ["revolucionar", "disruption", "game changer", "o futuro é agora"], "*": ["gta"]}
TU = re.compile(r"\b(tu|teu|tua|teus|tuas|tens|fazes|sabes|queres|podes)\b", re.I)
def probe(p):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", p]))
    v = next(s for s in j["streams"] if s["codec_type"] == "video"); a = next((s for s in j["streams"] if s["codec_type"] == "audio"), None)
    return j["format"], v, a
def faststart(p):
    with open(p, "rb") as f:
        pos = 0; order = []
        while len(order) < 6:
            f.seek(pos); h = f.read(8)
            if len(h) < 8: break
            size = int.from_bytes(h[:4], "big"); typ = h[4:8].decode("latin1"); order.append(typ)
            if size == 1: size = int.from_bytes(f.read(8), "big")
            if size == 0: break
            pos += size
    return "moov" in order and (order.index("moov") < order.index("mdat") if "mdat" in order else True)
def loud(p):
    out = subprocess.run(["ffmpeg", "-i", p, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    mean = float(re.search(r"mean_volume: (-?[\d.]+)", out).group(1)); mx = float(re.search(r"max_volume: (-?[\d.]+)", out).group(1)); return mean, mx
def check(it):
    e = []
    fmt, v, a = probe(it["mp4"]); dur = float(fmt["duration"])
    if v["codec_name"] != "h264": e.append("vídeo não é H.264")
    if v.get("pix_fmt") != "yuv420p": e.append("pix_fmt " + str(v.get("pix_fmt")))
    if (v["width"], v["height"]) != (1080, 1920): e.append(f"tamanho {v['width']}x{v['height']}")
    fps = eval(v["r_frame_rate"]); 
    if not 23 <= fps <= 60: e.append(f"fps {fps}")
    if not 3 <= dur <= 90: e.append(f"duração {dur:.1f}s")
    if int(fmt["bit_rate"]) > 5_000_000: e.append(f"débito {int(fmt['bit_rate'])/1e6:.1f} Mbps > 5")
    if not a: e.append("sem áudio")
    else:
        if a["codec_name"] != "aac": e.append("áudio não é AAC")
        if int(a["sample_rate"]) > 48000: e.append("áudio > 48 kHz")
        mean, mx = loud(it["mp4"])
        if mean < -32: e.append(f"áudio muito baixo ({mean} dB)")
        if mx > -0.1: e.append(f"áudio a saturar ({mx} dB)")
    if not faststart(it["mp4"]): e.append("moov não está no início (faststart)")
    texts = it.get("texts", []) + ([it["caption"]] if it.get("caption") else [])
    for t in texts:
        if "—" in t or "–" in t: e.append("travessão: " + t[:40])
        for w in BANNED.get(it["brand"], []) + BANNED["*"]:
            if re.search(r"\b" + re.escape(w) + r"\b", t.lower()): e.append(f"palavra proibida «{w}»: {t[:40]}")
        if any("  " in ln for ln in t.split("\n")): e.append("espaço duplo: " + t[:40])
        if re.search(r"\b([^\W\d_]\w*) \1\b", t, re.I): e.append("palavra repetida: " + t[:40])
        if re.search(r"\b\d{4,}\s?€", t) and not re.search(r"\b\d{1,3}( \d{3})+\s?€", t): e.append("milhares sem espaço: " + t[:40])
        if re.search(r"\bclara\b", t, re.I): e.append("nome que não pode aparecer: " + t[:40])
    if it["brand"] == "contasorg":
        for t in texts:
            if TU.search(t): e.append("Contas Organizadas trata por você, não por tu: " + t[:40])
    for expr, exp, tol in it.get("math", []):
        val = eval(expr)
        if abs(val - exp) > tol: e.append(f"conta errada: {expr} = {val:.2f}, no vídeo {exp}")
    if it.get("caption"):
        tags = re.findall(r"#\w+", it["caption"]); 
        if it.get("tags_in_comment") is not True and not 3 <= len(tags) <= 5: e.append(f"{len(tags)} hashtags na legenda")
        if len(it["caption"]) > 2200: e.append("legenda > 2200 caracteres")
    return dur, e
if __name__ == "__main__":
    items = json.load(open(sys.argv[1])); bad = 0
    for it in items:
        dur, e = check(it); bad += bool(e)
        print(f"{it['id']:22s} {dur:5.1f}s  " + ("OK" if not e else "ERROS:\n   - " + "\n   - ".join(e)))
    sys.exit(1 if bad else 0)
