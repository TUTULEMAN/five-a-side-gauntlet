import json, os, re, sys, urllib.request, urllib.error

KEY_FILE = os.path.expanduser("~/workspace/your_files/elevenlabs-api-key-private.txt")
OUT = "/tmp/fsg/sfx"
os.makedirs(OUT, exist_ok=True)

raw = open(KEY_FILE, encoding="utf-8").read()
m = re.search(r"ELEVENLABS_API_KEY\s*=\s*(\S+)", raw)
assert m, "key not found in saved file"
KEY = m.group(1).strip().strip('"').strip("'")

# name, prompt, seconds, output_format
JOBS = [
    ("pick",   "Short crisp trading card flick and snap onto a table, satisfying UI pick sound, clean, no music, no voices", 0.7, "mp3_22050_32"),
    ("drop",   "Short soft card sliding back into a deck, gentle UI deselect whoosh, clean, no music, no voices", 0.7, "mp3_22050_32"),
    ("flip",   "Single playing card flip whoosh with a light paper snap, short UI sound, no music, no voices", 0.6, "mp3_22050_32"),
    ("syn",    "Magical synergy chime, sparkling golden arpeggio rising with shimmering particles, triumphant game UI reward, no voices", 1.4, "mp3_44100_64"),
    ("feud",   "Dark feud sting, low dissonant buzz with a crack and record scratch, tense game UI warning, no voices", 1.2, "mp3_44100_64"),
    ("kick",   "Referee whistle blow then football kick thump and small crowd swell, stadium five-a-side kickoff, no voices", 1.6, "mp3_44100_64"),
    ("goal",   "Football goal celebration, crowd roar eruption with air horn, stadium, no commentary, no voices speaking", 2.2, "mp3_44100_64"),
    ("win",    "Victory crowd cheer with confetti pop and uplifting chime, football stadium celebration, no speech", 2.4, "mp3_44100_64"),
    ("lose",   "Disappointed crowd groan fading out with a sad low whistle, football stadium, no speech", 2.0, "mp3_44100_64"),
    ("whistle1", "Single sharp referee whistle blow to start a football match, stadium ambience, clean, no voices", 0.8, "mp3_44100_64"),
    ("whistle2", "Two sharp referee whistle blows to end a football match, stadium ambience, clean, no voices", 1.2, "mp3_44100_64"),
    ("boss",   "Ominous boss fight sting, deep war drum hits and dark brass swell, dramatic game UI, no voices", 2.0, "mp3_44100_64"),
]

only = sys.argv[1] if len(sys.argv) > 1 else None
for name, prompt, dur, fmt in JOBS:
    if only and name != only:
        continue
    dest = os.path.join(OUT, name + ".mp3")
    if os.path.exists(dest) and os.path.getsize(dest) > 2000 and not only:
        print(name, "exists", os.path.getsize(dest)); continue
    body = json.dumps({"text": prompt, "duration_seconds": dur,
                       "prompt_influence": 0.55}).encode()
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/sound-generation?output_format={fmt}",
        data=body, method="POST",
        headers={"xi-api-key": KEY, "Content-Type": "application/json",
                 "Accept": "audio/mpeg"})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            data = r.read()
            print(name, "status", r.status, "bytes", len(data),
                  "type", r.headers.get("Content-Type"))
    except urllib.error.HTTPError as e:
        msg = e.read().decode("utf-8", "replace")[:400]
        print(name, "HTTP", e.code, msg.replace(KEY, "[redacted]"))
        continue
    except Exception as e:
        print(name, "ERR", type(e).__name__, str(e)[:200].replace(KEY, "[redacted]"))
        continue
    if len(data) < 1000:
        print(name, "suspiciously small, not saving"); continue
    open(dest, "wb").write(data)
print("done")
