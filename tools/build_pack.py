# Builds cdc-pack.js (next to index.html) from pack_questions.py and the generated media.
# Run from the repository root:  python3 tools/build_pack.py
# Needs ffmpeg (for MP3 clips) and Node with Playwright (to record the short videos).
import base64, hashlib, json, os, random, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pack_questions import Q
import media_svg, media_audio

ROOT = os.path.dirname(HERE)
MEDIA = os.path.join(HERE, "media")
GENRES = ["Math", "Science", "General knowledge", "History", "Geography", "Literature", "Sports", "Technology", "Art and music", "Current affairs"]

def make_media():
    os.makedirs(MEDIA, exist_ok=True)
    for k, v in media_svg.S.items():
        open(os.path.join(MEDIA, k + ".svg"), "w").write(v)
    for k, f in media_audio.CLIPS.items():
        wav = os.path.join(MEDIA, k + ".wav")
        media_audio.write(wav, f())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ac", "1", "-b:a", "64k", os.path.join(MEDIA, k + ".mp3")], check=True)
        os.remove(wav)
    have = [k for k in ("clock", "bargraph", "moon", "rotation", "rivers", "adjectives", "rotate", "network", "locallevels") if os.path.exists(os.path.join(MEDIA, k + ".webm"))]
    if len(have) < 9 or "--videos" in sys.argv:
        subprocess.run(["node", os.path.join(HERE, "media_video.js"), MEDIA], check=True)
        for f in os.listdir(MEDIA):
            if f.endswith(".png"): os.remove(os.path.join(MEDIA, f))

TYPES = {".svg": "image/svg+xml", ".mp3": "audio/mpeg", ".webm": "video/webm"}

def load_media(key):
    for ext, t in TYPES.items():
        p = os.path.join(MEDIA, key + ext)
        if os.path.exists(p):
            return {"type": t, "name": key + ext, "data": base64.b64encode(open(p, "rb").read()).decode()}
    raise SystemExit("missing media for " + key)

NUM = re.compile(r"[−-]?\d[\d,]*(?:\.\d+)?")
def num(s):
    m = NUM.search(s)
    return float(m.group().replace(",", "").replace("−", "-")) if m else None

def order(text, opts):
    """Numbers go smallest first; everything else is shuffled the same way every build."""
    correct = opts[0]
    vals = [num(o) for o in opts]
    if all(v is not None for v in vals) and len(set(vals)) == len(vals):
        out = sorted(opts, key=num)
    else:
        out = list(opts)
        random.Random(int(hashlib.sha1(text.encode()).hexdigest(), 16)).shuffle(out)
    return out, out.index(correct)

def main():
    make_media()
    keys = sorted({q[6] for q in Q if q[6]})
    media = {k: load_media(k) for k in keys}
    rows = []
    for genre, level, rnd, text, opts, source, key in Q:
        assert genre in GENRES, genre
        o, c = order(text, opts)
        rows.append([genre, level, rnd, text, o, c, source, key])
    pack = {"id": "cdc-nepal", "version": 1, "name": "Nepal CDC question pack",
            "levels": {"4-6": "Class 4–6", "7-9": "Class 7–9"}, "genres": GENRES, "media": media, "questions": rows}
    js = ("/* Nepal CDC question pack for Quiz Host: 10 genres x 12 questions for Class 4-6 and for Class 7-9.\n"
          "   Built by tools/build_pack.py from tools/pack_questions.py. Keep this file next to index.html. */\n"
          "window.CDC_PACK=" + json.dumps(pack, ensure_ascii=False, separators=(",", ":")) + ";\n")
    open(os.path.join(ROOT, "cdc-pack.js"), "w", encoding="utf-8").write(js)
    from collections import Counter
    print("questions", len(rows), "media", len(media), "bytes", len(js.encode()))
    print("correct letters", Counter("ABCD"[r[5]] for r in rows))

if __name__ == "__main__":
    main()
