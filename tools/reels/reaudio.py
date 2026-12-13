#!/usr/bin/env python3
"""Troca a música de um reel já feito, sem voltar a filmar: python3 reaudio.py video.mp4 saida.mp4 <nome> <humor> [spec.json]
Com spec de estilo chat, junta também os plins das mensagens."""
import json, subprocess, sys, pathlib, tempfile
import render
vid, out, name, mood = sys.argv[1:5]
spec = json.loads(pathlib.Path(sys.argv[5]).read_text()) if len(sys.argv) > 5 else None
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", vid]).decode())
wav = pathlib.Path(tempfile.mkdtemp()) / "a.wav"
if spec:
    spec["id"] = name; spec["music"] = mood; render.audio(spec, dur, wav)
else:
    subprocess.run([sys.executable, str(render.HERE / "music2.py"), str(dur), str(wav), name, mood], check=True)
tmp = out + ".tmp.mp4"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", "44100",
                "-af", f"afade=t=out:st={dur-1.5}:d=1.5", "-shortest", "-movflags", "+faststart", tmp], check=True)
pathlib.Path(tmp).rename(out); print(out)
