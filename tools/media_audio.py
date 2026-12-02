# Sound clips for the CDC question pack, synthesised so they carry no copyright.
# Writes WAV files, then build_pack.py converts them to MP3 with ffmpeg.
import math, random, struct, wave, os, sys

RATE = 22050

def tone(freq, dur, vol=0.5, harmonics=(1,), attack=0.01, release=0.05):
    n = int(RATE * dur); out = []
    for i in range(n):
        t = i / RATE
        env = min(1, t / attack) * min(1, (dur - t) / release)
        v = sum(math.sin(2 * math.pi * freq * (k + 1) * t) * h for k, h in enumerate(harmonics)) / sum(harmonics)
        out.append(v * env * vol)
    return out

def silence(dur): return [0.0] * int(RATE * dur)

def drum(dur, f0, f1, vol, noise=0.15):
    n = int(RATE * dur); out = []; ph = 0; rnd = random.Random(7)
    for i in range(n):
        t = i / RATE; f = f1 + (f0 - f1) * math.exp(-t * 25); ph += 2 * math.pi * f / RATE
        out.append((math.sin(ph) + noise * (rnd.random() * 2 - 1) * math.exp(-t * 60)) * math.exp(-t * 9) * vol)
    return out

def write(path, samples):
    with wave.open(path, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, s)) * 32000)) for s in samples))

def pitch():  # same note length and loudness, rising pitch
    s = silence(0.4)
    for f in (262, 330, 392, 523):
        s += tone(f, 0.8, 0.5) + silence(0.45)
    return s

def sos():
    s = silence(0.3)
    for _ in range(2):
        for mark in "...---...":
            s += tone(660, 0.16 if mark == "." else 0.48, 0.45, attack=0.005, release=0.01) + silence(0.16)
        s += silence(1.0)
    return s

def beats():  # an 8 beat cycle (like keherwa), played three times, first beat stressed
    s = silence(0.3)
    for _ in range(3):
        for i in range(8):
            s += drum(0.42, 220 if i == 0 else 330, 70 if i == 0 else 160, 0.9 if i == 0 else 0.45)
    return s

def saptak():  # Sa Re Ga Ma Pa Dha Ni Sa' on a harmonium-like tone
    sa = 261.63; ratios = (1, 9/8, 5/4, 4/3, 3/2, 5/3, 15/8, 2)
    s = silence(0.3)
    for r in ratios:
        s += tone(sa * r, 0.6, 0.45, harmonics=(1, .6, .4, .25, .15), attack=0.04, release=0.08) + silence(0.12)
    return s

CLIPS = {"pitch": pitch, "sos": sos, "beats": beats, "saptak": saptak}

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in CLIPS.items():
        write(os.path.join(out, k + ".wav"), f())
    print(len(CLIPS), "clips")
