"""3D Replay: famous plays rebuilt in 3D (Blender), narrated, for Ball Knowledge Daily.

    python -m replay.make replay-01 --rough            # stand-in voice, half size: check the camera and layout fast
    python -m replay.make replay-01                    # voice (Chatterbox, am_onyx reference), render, out-replay/
    python -m replay.make replay-01 --stills 0,5,12    # a contact sheet of those seconds (no video)

Rendered on Yashas's Mac only (Blender + Chatterbox): the 3D render takes the Mac's shared Blender lock
(~/.anatomy-studio/blender.lock, the same lock Anatomy Ace's render queue uses), so two renders never overlap.
Publish with `python -m replay.publish replay-01` (uploads to the "videos" release and lists it in index.json with
"format": "replay"; act-reels' `replay` subject posts the next one).

An item (replays.json, append only; every fact checked against a box score / play-by-play, sources listed):
  id, title, kicker ("IRON BOWL · NOV 30, 2013"), sport (nfl|cfb|nba), field (football|basketball), headline (the
  first frame's big text, "\n" between lines, *accent*), teams {a, b: {abbr, color, trim}}, endzones {left, right},
  bug {a, b, clock} (the score bug at the start), counter {label, actor, x0, sign} (a running count of the yards
  that actor gained past x0), play {seconds, actors: [{name, team, role, keys: [[p, x, y]...]}], ball: [[p, x, y, z]
  or [p, "held", actor]], trail: {actor, from, color}, marks: [{x, color, from}]} in PLAY seconds,
  beats: [{say, cap (*accent*), play: [p0, p1] (the play time shown while this line is said; equal = frozen),
  cam (broadcast|skycam|chase|low|wide), bug {...} (changes), counter (true = show it), stamp ("TOUCHDOWN")}],
  ask, who, send, sources. The play's positions are a recreation (approximate); the numbers said are facts.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from bk import music, sound  # noqa: E402

ITEMS = ROOT / "replays.json"
OUT = ROOT / "out-replay"
SCENE = Path(__file__).resolve().parent / "field_scene.py"
BLENDER = os.environ.get("BLENDER", "/Applications/Blender.app/Contents/MacOS/Blender")
STUDIO = Path(os.environ.get("STUDIO_HOME", Path.home() / ".anatomy-studio"))
FPS, W, H, SR = 30, 1080, 1920, sound.SR
LEAD_IN, GAP, TAIL, COVER_TAIL, BLEND = 0.15, 0.10, 1.4, 0.5, 0.9
FONTS = ROOT / "assets" / "fonts"
ANTON = str(FONTS / "breakdown" / "Anton-Regular.ttf")
INTER = str(FONTS / "Inter-ExtraBold.otf")
MONO = str(FONTS / "breakdown" / "JetBrainsMono[wght].ttf")
YELLOW, WHITE = (255, 210, 63), (255, 255, 255)
STYLES_BY_SPORT = {"nfl": ["stadium", "drumline"], "cfb": ["drumline", "stadium"], "nba": ["phonk", "drill", "trap"]}


def load_items() -> list[dict]:
    return json.loads(ITEMS.read_text()) if ITEMS.exists() else []


def item(item_id: str) -> dict:
    return next(i for i in load_items() if i["id"] == item_id)


def track_for(it: dict) -> str:
    styles = STYLES_BY_SPORT.get(it["sport"], ["stadium"])
    options = [f"{s}-{k}" for k in range(1, 6) for s in styles]
    return options[(int(it["id"].split("-")[-1]) * 3) % len(options)]


def ffmpeg() -> str:
    return shutil.which("ffmpeg") or __import__("imageio_ffmpeg").get_ffmpeg_exe()


# --- the timeline ------------------------------------------------------------------------------------------------
def words(cap: str, start: float, voice: np.ndarray) -> list[dict]:
    """Caption words timed to the speech (same rule as breakdowns.make: share of voiced time = share of letters)."""
    toks = re.findall(r"\*[^*]+\*|\S+", cap)
    out = []
    for tok in toks:
        acc = tok.startswith("*")
        for w in (tok.strip("*").split() if acc else [tok]):
            out.append({"w": w, "acc": acc})
    frame = int(SR * 0.02)
    env = np.array([np.abs(voice[i:i + frame]).mean() for i in range(0, len(voice), frame)]) if len(voice) else np.zeros(1)
    voiced = env > max(0.01, env.max() * 0.08)
    cum = np.cumsum(voiced) / max(1, voiced.sum())
    weights = np.array([len(w["w"]) + 1 for w in out], float)
    edges = np.concatenate([[0], np.cumsum(weights) / weights.sum()])[:-1]
    for w, e in zip(out, edges):
        w["t"] = round(start + int(np.searchsorted(cum, e * 0.97)) * 0.02, 3)
    return out


def timeline(it: dict, voices: list[np.ndarray]) -> dict:
    t, beats = LEAD_IN, []
    for b, v in zip(it["beats"], voices):
        start, end = t, t + len(v) / SR
        beats.append({**b, "start": round(start, 3), "end": round(end, 3), "words": words(b["cap"], start, v)})
        t = end + GAP
    beats[-1]["end"] = round(beats[-1]["end"] + TAIL, 3)
    return {"beats": beats, "total": beats[-1]["end"]}


def play_time(tl: dict, t: float) -> float:
    """The play's clock at video time t: each beat runs its [p0, p1] across its own length (frozen if equal)."""
    for b in tl["beats"]:
        if t <= b["end"] or b is tl["beats"][-1]:
            p0, p1 = b.get("play", [0, 0])
            u = min(1.0, max(0.0, (t - b["start"]) / max(1e-6, b["end"] - b["start"])))
            # ease in/out of motion so a run doesn't start or stop with a jolt
            u = u if p0 == p1 else u * u * (3 - 2 * u) if b.get("ease") else u
            return p0 + (p1 - p0) * u
    return 0.0


def at(keys: list, p: float) -> tuple[float, float]:
    if p <= keys[0][0]:
        return keys[0][1], keys[0][2]
    for a, b in zip(keys, keys[1:]):
        if a[0] <= p <= b[0]:
            u = (p - a[0]) / max(1e-6, b[0] - a[0])
            return a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u
    return keys[-1][1], keys[-1][2]


def ball_at(play: dict, actors: dict, p: float) -> tuple[float, float, float]:
    keys = play["ball"]
    def pos(k):
        if k[1] == "held":
            x, y = at(actors[k[2]]["keys"], p)
            return x, y, 1.15
        return k[1], k[2], k[3]
    if p <= keys[0][0]:
        return pos(keys[0])
    for a, b in zip(keys, keys[1:]):
        if a[0] <= p <= b[0]:
            if a[1] == "held":
                return pos(a)
            pa, pb = pos(a), pos(b)
            u = (p - a[0]) / max(1e-6, b[0] - a[0])
            arc = 4 * u * (1 - u) * a[4] if len(a) > 4 else 0.0   # optional apex height for a kick or pass
            return pa[0] + (pb[0] - pa[0]) * u, pa[1] + (pb[1] - pa[1]) * u, pa[2] + (pb[2] - pa[2]) * u + arc
    return pos(keys[-1])


CAMS = {  # eye and look-at offsets from the focus point (football yards; d = the play's direction, +1 or -1)
    "broadcast": lambda fx, fy, d: ((fx - 4 * d, -30, 24), (fx + 6 * d, fy, 0), 40),
    "skycam": lambda fx, fy, d: ((fx - 26 * d, fy * 0.6 + 10, 24), (fx + 16 * d, fy * 0.8 + 5, 0), 30),
    "chase": lambda fx, fy, d: ((fx - 11 * d, fy - 5, 6.5), (fx + 9 * d, fy, 1), 30),
    "low": lambda fx, fy, d: ((fx + 9 * d, fy - 7, 1.8), (fx, fy, 1.3), 30),
    "setup": lambda fx, fy, d: ((fx + 30 * d, fy - 16, 20), (fx - 22 * d, fy + 2, 0), 30),
    "wide": lambda fx, fy, d: ((50 - 85 * d, 26.7, 62), (50 + 10 * d, 26.7, 0), 32),
}


def smooth(xs: np.ndarray, win: int) -> np.ndarray:
    if win < 2:
        return xs
    pad = np.pad(xs, ((win, win), (0, 0)), mode="edge")
    ker = np.ones(win) / win
    return np.stack([np.convolve(pad[:, k], ker, mode="same")[win:-win] for k in range(xs.shape[1])], axis=1)


def blender_spec(it: dict, tl: dict, out: Path, scale: float, stills: list[float] | None, samples: int) -> dict:
    play = it["play"]
    actors = {a["name"]: a for a in play["actors"]}
    n = int(round(tl["total"] * FPS)) + 1
    ts = np.arange(n) / FPS
    ps = np.array([play_time(tl, t) for t in ts])
    focus_actor = it.get("counter", {}).get("actor") or play.get("trail", {}).get("actor") or play["actors"][0]["name"]
    d = it.get("direction", 1)
    def focus_of(k):
        bi = next((i for i, b in enumerate(tl["beats"]) if ts[k] <= b["end"]), len(tl["beats"]) - 1)
        f = tl["beats"][bi].get("focus", focus_actor)
        return tuple(f) if isinstance(f, list) else at(actors[f]["keys"], ps[k])
    focus = smooth(np.array([focus_of(k) for k in range(n)]), 18)
    cams = []
    for k, t in enumerate(ts):
        bi = next((i for i, b in enumerate(tl["beats"]) if t <= b["end"]), len(tl["beats"]) - 1)
        b = tl["beats"][bi]
        fixed = lambda bb: (lambda fx, fy, dd: tuple(bb["camfix"])) if bb.get("camfix") else CAMS[bb.get("cam", "skycam")]  # noqa: E731
        cur = fixed(b)(*focus[k], b.get("dir", d))
        pb = tl["beats"][bi - 1] if bi else b
        prev_fn, prev_dir = fixed(pb), pb.get("dir", d)
        u = min(1.0, (t - b["start"]) / BLEND) if bi else 1.0
        u = u * u * (3 - 2 * u)
        prv = prev_fn(*focus[k], prev_dir)
        eye = [prv[0][j] + (cur[0][j] - prv[0][j]) * u for j in range(3)]
        look = [prv[1][j] + (cur[1][j] - prv[1][j]) * u for j in range(3)]
        lens = prv[2] + (cur[2] - prv[2]) * u
        drift = 0.6 * math.sin(t * 0.7)   # a slow handheld drift so frozen moments still breathe
        cams.append([round(t, 4), eye[0] + drift, eye[1], eye[2] + 0.3 * math.sin(t * 0.5), *look, lens])
    step = 2
    spec_actors = []
    for a in play["actors"]:
        keys = [[round(ts[k], 4), *map(lambda v: round(v, 3), at(a["keys"], ps[k]))] for k in range(0, n, step)]
        spec_actors.append({"name": a["name"], "team": a["team"], "role": a.get("role", "player"), "keys": keys})
    ball = [[round(ts[k], 4), *map(lambda v: round(v, 3), ball_at(play, actors, ps[k]))] for k in range(0, n, step)] \
        if play.get("ball") else []
    trail = dict(play["trail"]) if play.get("trail") else None
    if trail:  # the trail starts when the play clock reaches "from": find that video time
        trail["from"] = float(next((ts[k] for k in range(n) if ps[k] >= trail.get("from", 0)), 0))
    marks = [{**m, "from": float(next((ts[k] for k in range(n) if ps[k] >= m.get("from", 0)), 0))}
             for m in play.get("marks", [])]
    return {"out": str(out), "fps": FPS, "width": int(W * scale), "height": int(H * scale), "seconds": tl["total"],
            "samples": samples, "stills": stills, "sport": it.get("field", "football"), "teams": it["teams"],
            "endzones": it.get("endzones", {}), "actors": spec_actors, "ball": ball, "ball_glow": it.get("ball_glow", 0), "trail": trail, "marks": marks,
            "camera": cams, "fstop": it.get("fstop", 4.0)}


def render3d(spec: dict, locked: bool = True) -> None:
    cmd = [BLENDER, "-b", "--factory-startup", "-t", os.environ.get("BLENDER_THREADS", "4"), "--python", str(SCENE),
           "--", json.dumps(spec)]
    spec_path = Path(spec["out"]).parent / "spec.json"
    spec_path.write_text(json.dumps(spec))
    if locked:  # the Mac's shared render lock (Anatomy Ace's studio queue uses the same file)
        import fcntl
        STUDIO.mkdir(exist_ok=True)
        with open(STUDIO / "blender.lock", "w") as f:
            print("waiting for the Blender lock...", flush=True)
            fcntl.flock(f, fcntl.LOCK_EX)
            print("rendering 3D", flush=True)
            r = subprocess.run(cmd, capture_output=True, text=True)
            fcntl.flock(f, fcntl.LOCK_UN)
    else:
        r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-3000:], r.stderr[-3000:])
        raise SystemExit("Blender failed")


# --- the overlay -------------------------------------------------------------------------------------------------
_fonts: dict = {}


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    if (path, size) not in _fonts:
        _fonts[(path, size)] = ImageFont.truetype(path, size)
    return _fonts[(path, size)]


def text_center(d: ImageDraw.ImageDraw, cx: int, y: int, parts: list[tuple[str, tuple]], f, shadow=True) -> int:
    """Draw words left to right centered on cx; parts = [(text, color)]. Returns the width."""
    widths = [d.textlength(s, font=f) for s, _ in parts]
    x = cx - sum(widths) / 2
    for (s, c), w in zip(parts, widths):
        if shadow:
            d.text((x + 4, y + 5), s, font=f, fill=(0, 0, 0, 170))
        d.text((x, y), s, font=f, fill=c + (255,) if len(c) == 3 else c)
        x += w
    return int(sum(widths))


def fit(d, text: str, path: str, size: int, width: int) -> ImageFont.FreeTypeFont:
    while size > 20 and d.textlength(text, font=font(path, size)) > width:
        size -= 4
    return font(path, size)


def accent_parts(line: str) -> list[tuple[str, tuple]]:
    parts = []
    for tok in re.split(r"(\*[^*]+\*)", line):
        if tok:
            parts.append((tok.strip("*"), YELLOW if tok.startswith("*") else WHITE))
    return parts


def hexrgb(h: str) -> tuple:
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def yards(it: dict, tl: dict, t: float) -> int:
    c = it["counter"]
    x, _ = at(next(a for a in it["play"]["actors"] if a["name"] == c["actor"])["keys"], play_time(tl, t))
    n = max(0, int(round((x - c["x0"]) * c.get("sign", 1))))
    return min(n, c["max"]) if c.get("max") else n


def overlay(it: dict, tl: dict, t: float, base: Image.Image) -> Image.Image:
    img = base.convert("RGBA")
    if img.size != (W, H):
        img = img.resize((W, H), Image.LANCZOS)
    # a soft dark band behind the header and the lower third, so white text always reads
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shade)
    for y in range(0, 560):
        sd.line([(0, y), (W, y)], fill=(0, 0, 0, int(150 * (1 - y / 560) ** 1.4)))
    for y in range(1050, H):
        sd.line([(0, y), (W, y)], fill=(0, 0, 0, int(170 * min(1, (y - 1050) / 450))))
    img = Image.alpha_composite(img, shade)
    d = ImageDraw.Draw(img)
    beats = tl["beats"]
    bi = next((i for i, b in enumerate(beats) if t <= b["end"]), len(beats) - 1)
    b = beats[bi]
    # header: kicker and title
    text_center(d, W // 2, 250, [(it["kicker"], (230, 230, 230))], font(MONO, 30), shadow=False)
    title = f"3D REPLAY · {it['title'].upper()}"
    text_center(d, W // 2, 292, accent_parts(f"3D REPLAY · *{it['title'].upper()}*"), fit(d, title, ANTON, 64, 900))
    # score bug
    bug = dict(it.get("bug", {}))
    for bb in beats[: bi + 1]:
        bug.update(bb.get("bug", {}))
    if bug:
        ta, tb = it["teams"]["a"], it["teams"]["b"]
        y0, bw, bh = 392, 250, 64
        x0 = W // 2 - bw - 90
        for k, (tm, sc, x) in enumerate(((ta, bug.get("a"), x0), (tb, bug.get("b"), W // 2 + 90))):
            d.rounded_rectangle([x, y0, x + bw, y0 + bh], 12, fill=hexrgb(tm["color"]) + (235,))
            d.text((x + 18, y0 + 8), tm["abbr"], font=font(ANTON, 44), fill=WHITE)
            s = str(sc)
            d.text((x + bw - 18 - d.textlength(s, font=font(ANTON, 44)), y0 + 8), s, font=font(ANTON, 44), fill=WHITE)
        clk = bug.get("clock", "")
        d.rounded_rectangle([W // 2 - 84, y0, W // 2 + 84, y0 + bh], 12, fill=(15, 17, 22, 235))
        text_center(d, W // 2, y0 + 16, [(clk, YELLOW)], fit(d, clk, MONO, 30, 150), shadow=False)
    # the first line: the headline, big, over the 3D (also the cover)
    if bi == 0 and it.get("headline"):
        lines = it["headline"].split("\n")
        y = 560
        for ln in lines:
            plain = ln.replace("*", "")
            f = fit(d, plain, ANTON, 170, 940)
            text_center(d, W // 2, y, accent_parts(ln), f)
            y += int(f.size * 1.12)
    # the yard counter
    if b.get("counter") and it.get("counter"):
        n = yards(it, tl, t)
        s = str(n)
        f = font(ANTON, 190)
        text_center(d, W // 2, 470, [(s, YELLOW)], f)
        text_center(d, W // 2, 700, [(it["counter"]["label"], WHITE)], font(MONO, 38), shadow=True)
    # a stamp ("TOUCHDOWN") that slams in
    if b.get("stamp"):
        u = min(1.0, (t - b["start"]) / 0.25)
        size = int(200 * (1.6 - 0.6 * u))
        f = fit(d, b["stamp"], ANTON, size, 980)
        text_center(d, W // 2, 820, [(b["stamp"], YELLOW)], f)
    # captions: the current group of up to 4 words, the spoken word lit
    ws = [w for w in b["words"] if w["t"] <= t + 0.02]
    if ws and t <= b["end"] - (TAIL if b is beats[-1] else 0) + 0.6:
        k = len(ws) - 1
        g0 = (k // 4) * 4
        grp = b["words"][g0:g0 + 4]
        f = font(INTER, 62)
        parts = []
        for j, w in enumerate(grp):
            col = YELLOW if w["acc"] else WHITE
            if g0 + j > k:
                col = (255, 255, 255, 110)
            parts.append((w["w"] + (" " if j < len(grp) - 1 else ""), col))
        total = sum(d.textlength(s, font=f) for s, _ in parts)
        if total > 820:
            f = font(INTER, int(62 * 820 / total))
        text_center(d, 480, 1480, parts, f)
    # the last beat: the ask as a pill
    if b is beats[-1] and it.get("ask_short"):
        msg = it["ask_short"]
        f = fit(d, msg, INTER, 46, 760)
        wdt = d.textlength(msg, font=f)
        d.rounded_rectangle([480 - wdt / 2 - 30, 1300, 480 + wdt / 2 + 30, 1300 + f.size + 34], 30, fill=YELLOW + (255,))
        d.text((480 - wdt / 2, 1314), msg, font=f, fill=(15, 15, 15))
    return img.convert("RGB")


# --- sound -------------------------------------------------------------------------------------------------------
def soundtrack(it: dict, tl: dict, voices: list[np.ndarray], track: str, path: Path) -> None:
    total = tl["total"] + COVER_TAIL
    n = int(total * SR) + SR
    buf = np.zeros(n, np.float32)
    voiced = np.zeros(n, bool)
    rng = np.random.default_rng(5)

    def add(x, at_s, gain):
        x = x if x.ndim == 1 else x.mean(axis=1)
        i = int(at_s * SR)
        k = min(len(x), n - i)
        if k > 0 and i >= 0:
            buf[i:i + k] += x[:k] * gain

    for k, (b, v) in enumerate(zip(tl["beats"], voices)):
        add(v / (np.abs(v).max() or 1) * 0.9, b["start"], 1.0)
        voiced[int(b["start"] * SR): int(b["start"] * SR) + len(v)] = True
        if k and b.get("cam") != tl["beats"][k - 1].get("cam"):
            add(sound.whoosh(rng, 0.45), max(0, b["start"] - 0.2), 0.25)
        if b.get("stamp"):
            add(sound.impact(rng), b["start"], 0.7)
            add(sound.bass_drop(), b["start"], 0.5)
        if b.get("crowd"):
            add(sound.crowd(rng, (b["end"] - b["start"]) + 2.0), max(0, b["start"] - 0.2), 0.35)
    bed = music.render(track, total)[:n].mean(axis=1)
    duck = np.convolve(np.where(voiced[: len(bed)], 0.32, 1.0), np.ones(4410) / 4410, mode="same")
    buf[: len(bed)] += (bed * duck * 0.24).astype(np.float32)
    buf = buf[: int(total * SR)]
    sf.write(path, buf / (np.abs(buf).max() or 1) * 0.9, SR)


# --- voice -------------------------------------------------------------------------------------------------------
def rough_voices(it: dict, wps: float = 3.0) -> list[np.ndarray]:
    rng = np.random.default_rng(1)
    return [(rng.standard_normal(int(len(b["say"].split()) / wps * SR)) * 0.15).astype(np.float32) for b in it["beats"]]


def stale_voice(it: dict, vdir: Path) -> bool:
    """True when vdir holds lines voiced for a different script: script.json (the spoken lines, written with the voice)
    differs, or, for voices cached before script.json existed, the number of lines differs."""
    if not (vdir / "meta.json").exists():
        return False
    says = [b["say"] for b in it["beats"]]
    if (vdir / "script.json").exists():
        return json.loads((vdir / "script.json").read_text()) != says
    return len(json.loads((vdir / "meta.json").read_text())) != len(says)


def voice_lines(it: dict, vdir: Path) -> list[np.ndarray]:
    """Chatterbox with the am_onyx reference (the narrator Yashas picked for Ball breakdowns), every line checked by
    faster-whisper and redone if a word is off (breakdowns.build.voice). Runs in the voice venv."""
    if stale_voice(it, vdir):  # Dec 26, 2026: an unpublished draft's cached lines were reused for a new script
        print(f"{it['id']}: the cached voice is for another script; voicing again")
        (vdir / "meta.json").unlink()
    if not (vdir / "meta.json").exists():
        py = os.environ.get("BK_VOICE_PYTHON", str(Path.home() / ".venvs/voice/bin/python"))
        lines = {"id": it["id"], "beats": [{"say": b["say"], "strict": b.get("strict", False)} for b in it["beats"]]}
        (vdir.parent / "lines.json").write_text(json.dumps(lines))
        code = ("import json,sys; sys.path.insert(0, %r)\n"
                "from chatterbox.tts import ChatterboxTTS\nfrom faster_whisper import WhisperModel\n"
                "from breakdowns.build import voice\n"
                "m = ChatterboxTTS.from_pretrained(device='cpu'); w = WhisperModel('small', device='cpu', compute_type='int8')\n"
                "ok = voice(m, w, json.load(open(%r)), __import__('pathlib').Path(%r))\n"
                "sys.exit(0 if ok else 3)\n") % (str(ROOT), str(vdir.parent / "lines.json"), str(vdir))
        env = {**os.environ, "OMP_NUM_THREADS": os.environ.get("OMP_NUM_THREADS", "4")}
        r = subprocess.run([py, "-c", code], cwd=ROOT, env=env)
        if r.returncode:
            raise SystemExit(f"{it['id']}: a line never matched its script")
    (vdir / "script.json").write_text(json.dumps([b["say"] for b in it["beats"]]))
    meta = json.loads((vdir / "meta.json").read_text())
    out = []
    for m in meta:
        v, sr = sf.read(vdir / m["file"], dtype="float32")
        v = v if v.ndim == 1 else v.mean(axis=1)
        if sr != SR:
            v = np.interp(np.arange(0, len(v), sr / SR), np.arange(len(v)), v).astype(np.float32)
        out.append(v)
    return out


# --- render ------------------------------------------------------------------------------------------------------
def render(item_id: str, rough: bool = False, stills: list[float] | None = None, locked: bool = True,
           keep: Path | None = None) -> dict:
    it = item(item_id)
    work = Path(tempfile.mkdtemp(prefix=f"{item_id}-"))
    vdir = (keep or OUT / "voice") / item_id
    vdir.mkdir(parents=True, exist_ok=True)
    voices = rough_voices(it) if rough else voice_lines(it, vdir)
    tl = timeline(it, voices)
    scale = 0.5 if rough or stills else 1.0
    frames3d = work / "3d"
    frames3d.mkdir()
    spec = blender_spec(it, tl, frames3d, scale, stills, samples=12 if rough else 48)
    render3d(spec, locked=locked)
    OUT.mkdir(exist_ok=True)
    if stills:
        imgs = [overlay(it, tl, t, Image.open(frames3d / f"still_{t:05.2f}.png")) for t in stills]
        sheet = Image.new("RGB", (W * len(imgs) // 3, H // 3))
        for k, im in enumerate(imgs):
            sheet.paste(im.resize((W // 3, H // 3)), (k * W // 3, 0))
        path = OUT / f"{item_id}-stills.jpg"
        sheet.save(path, quality=90)
        shutil.rmtree(work, ignore_errors=True)
        return {"stills": str(path)}
    fdir = work / "frames"
    fdir.mkdir()
    n = int(round(tl["total"] * FPS))
    for k in range(n):
        overlay(it, tl, k / FPS, Image.open(frames3d / f"f_{k:04d}.png")).save(fdir / f"{k:05d}.jpg", quality=92)
    cover = overlay(it, tl, min(tl["beats"][0]["end"] - 0.1, 1.2), Image.open(frames3d / f"f_{min(n - 1, 30):04d}.png"))
    cover.save(fdir / "cover.jpg", quality=95)
    for j in range(int(COVER_TAIL * FPS)):  # the last half second is the cover (Instagram and TikTok use it)
        shutil.copy(fdir / "cover.jpg", fdir / f"{n + j:05d}.jpg")
    track = track_for(it)
    soundtrack(it, tl, voices, track, work / "sound.wav")
    out = OUT / f"{item_id}{'-rough' if rough else ''}.mp4"
    subprocess.run([ffmpeg(), "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(fdir / "%05d.jpg"),
                    "-i", str(work / "sound.wav"), "-vf", "vignette=PI/5,noise=alls=3:allf=t",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "libx264", "-crf", "21", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(out)],
                   check=True)
    shutil.copy(fdir / "cover.jpg", out.with_suffix(".jpg"))
    shutil.rmtree(work, ignore_errors=True)
    return {"video": str(out), "seconds": round(tl["total"] + COVER_TAIL, 2), "music": track}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("id")
    ap.add_argument("--rough", action="store_true", help="stand-in voice, half size, few samples")
    ap.add_argument("--stills", help="comma-separated seconds: a contact sheet instead of a video")
    ap.add_argument("--no-lock", action="store_true", help="skip the shared Blender lock (only for tiny tests)")
    a = ap.parse_args()
    stills = [float(x) for x in a.stills.split(",")] if a.stills else None
    print(json.dumps(render(a.id, rough=a.rough or bool(stills), stills=stills, locked=not a.no_lock)))


if __name__ == "__main__":
    main()
