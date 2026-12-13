# Música original sintetizada, diferente para cada reel (sem áudio de terceiros).
#   python3 music2.py <segundos> <saida.wav> <nome> [humor]
# O nome (ex.: o id do reel) fixa a música; o humor escolhe a família: calm, warm, upbeat, drive.
import hashlib, sys, wave
import numpy as np
SR = 44100
PROGS = {  # graus em semitons a partir da tónica; cada acorde é uma lista de notas
    "major": [[0, 4, 7], [7, 11, 14], [9, 12, 16], [5, 9, 12]],      # I V vi IV
    "major2": [[9, 12, 16], [5, 9, 12], [0, 4, 7], [7, 11, 14]],     # vi IV I V
    "major3": [[0, 4, 7], [9, 12, 16], [5, 9, 12], [7, 11, 14]],     # I vi IV V
    "jazzy": [[2, 5, 9, 12], [7, 11, 14, 17], [0, 4, 7, 11], [9, 12, 16, 19]],  # ii7 V7 Imaj7 vi7
    "minor": [[0, 3, 7], [8, 12, 15], [3, 7, 10], [10, 14, 17]],     # i VI III VII
    "minor2": [[0, 3, 7], [5, 8, 12], [10, 14, 17], [3, 7, 10]],     # i iv VII III
}
MOODS = {
    "calm":   dict(bpm=(72, 88), progs=["major2", "jazzy", "major3"], drums=["none", "soft"], timbre=["pad", "keys"]),
    "warm":   dict(bpm=(84, 98), progs=["major", "major3", "jazzy"], drums=["soft", "boombap"], timbre=["keys", "pluck"]),
    "upbeat": dict(bpm=(104, 122), progs=["major", "major2", "major3"], drums=["four", "boombap"], timbre=["pluck", "keys"]),
    "drive":  dict(bpm=(110, 128), progs=["minor", "minor2", "major2"], drums=["four"], timbre=["saw", "pluck"]),
}

def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)

def voice(f, dur, timbre, amp):
    n = int(SR * dur); t = np.arange(n) / SR
    if timbre == "pad":
        s = sum(np.sin(2 * np.pi * f * (1 + d) * t) for d in (-0.0015, 0, 0.0015)) / 3 + 0.25 * np.sin(2 * np.pi * 2 * f * t)
        env = np.minimum(1, t / 0.35) * np.minimum(1, (dur - t) / 0.4)
    elif timbre == "keys":
        s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 3) + 0.15 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 5)
        env = np.exp(-t * 1.6) * np.minimum(1, t / 0.01) * np.minimum(1, (dur - t) / 0.05)
    elif timbre == "pluck":
        s = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 8)
        env = np.exp(-t * 4.5) * np.minimum(1, t / 0.005)
    else:  # saw suave
        s = sum(np.sin(2 * np.pi * k * f * t) / k for k in range(1, 7)) * 0.6
        env = np.minimum(1, t / 0.08) * np.minimum(1, (dur - t) / 0.2)
    return amp * s * env

def kick(): t = np.arange(int(SR * 0.3)) / SR; f = 48 + 80 * np.exp(-t * 32); return 0.8 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 10)
def snare(rng): n = int(SR * 0.18); t = np.arange(n) / SR; return (0.18 * rng.standard_normal(n) + 0.15 * np.sin(2 * np.pi * 190 * t)) * np.exp(-t * 22)
def hat(rng, a=0.05): n = int(SR * 0.05); return a * rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 70)

def add(out, x, t):
    s = int(t * SR)
    if s >= len(out): return
    e = min(len(out), s + len(x)); out[s:e] += x[:e - s]

def track(seconds, name, mood="calm"):
    h = int(hashlib.sha256(name.encode()).hexdigest(), 16)
    rng = np.random.default_rng(h % (2 ** 32))
    M = MOODS[mood]
    bpm = M["bpm"][0] + h % (M["bpm"][1] - M["bpm"][0] + 1)
    prog = PROGS[M["progs"][(h >> 8) % len(M["progs"])]]
    drums = M["drums"][(h >> 12) % len(M["drums"])]
    timbre = M["timbre"][(h >> 16) % len(M["timbre"])]
    root = 48 + (h >> 20) % 10          # tónica entre Dó3 e Lá3
    arp = ["up", "down", "updown", "broken"][(h >> 24) % 4]
    beat = 60 / bpm; bar = 4 * beat
    out = np.zeros(int(SR * (seconds + 2)))
    nbars = int(seconds / bar) + 1
    for b in range(nbars):
        ch = [root + x for x in prog[b % 4]]; t0 = b * bar
        if timbre in ("pad", "saw"):
            for m in ch: add(out, voice(mtof(m), bar, "pad" if timbre == "pad" else "saw", 0.07 / len(ch) * 3), t0)
        else:
            for k in (0, 2):
                for m in ch: add(out, voice(mtof(m), 2 * beat, "keys", 0.06), t0 + k * beat)
        add(out, voice(mtof(ch[0] - 12), bar, "pad", 0.16), t0)
        if b >= 1 or mood != "calm":   # arpejo
            notes = [m + 12 for m in ch]
            seq = {"up": notes, "down": notes[::-1], "updown": notes + notes[-2:0:-1], "broken": [notes[0], notes[2 % len(notes)], notes[1], notes[-1]]}[arp]
            step = beat / 2
            for j in range(8):
                add(out, voice(mtof(seq[j % len(seq)]), step * 1.6, "pluck", 0.045 if mood == "calm" else 0.06), t0 + j * step)
    k, sn = kick(), snare(rng)
    for i in range(int(seconds / beat) + 1):
        t = i * beat; frac = t / seconds
        if drums == "four": add(out, k, t); add(out, hat(rng), t + beat / 2); (i % 2 == 1) and add(out, sn * 0.7, t)
        elif drums == "boombap":
            if i % 4 in (0, 2) or (i % 8 == 7): add(out, k, t)
            if i % 2 == 1: add(out, sn, t)
            add(out, hat(rng, 0.035), t); add(out, hat(rng, 0.025), t + beat / 2)
        elif drums == "soft" and frac > 0.15:
            if i % 4 == 0: add(out, k * 0.6, t)
            add(out, hat(rng, 0.025), t + beat / 2)
    out = out[:int(SR * seconds)]
    fi = int(SR * 0.3); fo = int(SR * 1.2)
    out[:fi] *= np.linspace(0, 1, fi); out[-fo:] *= np.linspace(1, 0, fo)
    out = np.tanh(out * 1.5) * 0.55
    return (np.stack([out, out], 1) * 32767).astype("<i2").tobytes(), dict(bpm=bpm, drums=drums, timbre=timbre, arp=arp, root=root)

if __name__ == "__main__":
    sec, path, name = float(sys.argv[1]), sys.argv[2], sys.argv[3]
    mood = sys.argv[4] if len(sys.argv) > 4 else "calm"
    data, info = track(sec, name, mood)
    w = wave.open(path, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data); w.close()
    print(name, mood, info)
