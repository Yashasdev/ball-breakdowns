"""Season Over (Dec 2026): a short, funny funeral for the season of a team that's out of the playoffs.

    python -m breakdowns.season_over over-01 --check            # facts against final scores (nflverse) and ESPN
    python -m breakdowns.season_over over-01 --stills 0,3,8     # a contact sheet of those seconds
    python -m breakdowns.season_over over-01                    # voice (cached), render into out-over/
    python -m breakdowns.season_over over-01 --publish          # re-check the facts, then list the rendered video for its "day"

The season is a flight of stadium steps: a win goes up one, a loss goes down one, a tie stays level. A football walks up
to the team's best moment, then falls down every loss into a grave in the end zone. The steps, signs, record, crowd and
floodlights all come from the final scores; season_over.json adds the narration and, for blown leads, the lead itself
(sources listed there). Teams and results only: no players, injuries, logos, uniforms or footage.

A beat: say, cap (*accent*), week (the step the ball is on when the beat is done), fall (the caption word it lands on),
lead [us, them, label] (shown before the fall), run (the real scores from that lead to the final), foot (the scoreboard's bottom line; foot_at: the word it changes on), hope (the word the ball cheers up on),
open (the bottom line as the beat starts), cheer, grave (the word the ball drops into the grave on). Rendered on Yashas's Mac, never by GitHub's build. An item's "day" is the only day
it's posted: before the team's next game, because lines like "they have not won since" go stale. title, hook, why, ask
and send are for the caption.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import os
import subprocess
import tempfile
import urllib.request
from pathlib import Path

import numpy as np
import soundfile as sf

from bk import music, sound
from breakdowns import make, report

ROOT = Path(__file__).resolve().parent.parent
ITEMS = ROOT / "season_over.json"
PAGE = Path(__file__).resolve().parent / "cards" / "season_over.html"
OUT = ROOT / "out-over"
SR = sound.SR
LEAD_IN, GAP, TAIL, HOLD, PACE = 0.12, 0.13, 0.95, 1.05, 1.06         # HOLD: the headstone lands in silence; PACE: a bit quicker
ACCENT = {"BAL": "#c9a227", "DAL": "#869397"}                            # a team-like second color; gold is the fallback
ESPN = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/summary?event="


def item(item_id: str) -> dict:
    return next(i for i in json.loads(ITEMS.read_text()) if i["id"] == item_id)


# --- facts -------------------------------------------------------------------------------------------------------
def season(it: dict, text: str) -> tuple[list[dict], list[dict]]:
    """The team's games in order (with the record after each) and the league's, from final scores alone."""
    rows = [g for g in csv.DictReader(io.StringIO(text)) if g["game_type"] == "REG" and int(g["season"]) == it["season"]
            and int(g["week"]) <= it["as_of_week"]]
    if any(g["home_score"] in ("", "NA") for g in rows):
        raise SystemExit(f"week {it['as_of_week']} isn't final")
    al = lambda a: report.ALIAS.get(a, a)  # noqa: E731
    out, rec, height = [], [0, 0, 0], 0
    for g in sorted(rows, key=lambda g: (int(g["week"]), g["gameday"])):
        h, a = al(g["home_team"]), al(g["away_team"])
        if it["team"] not in (h, a):
            continue
        us, them = (int(g["home_score"]), int(g["away_score"])) if h == it["team"] else (int(g["away_score"]), int(g["home_score"]))
        k = 0 if us > them else 1 if us < them else 2
        rec[k] += 1
        height += (1, -1, 0)[k]
        opp = a if h == it["team"] else h
        out.append({"week": int(g["week"]), "opp": opp, "us": us, "them": them, "res": "WLT"[k], "h": height,
                    "rec": report.score(rec), "day": g["gameday"], "espn": g["espn"], "color": report.TEAMS[opp][2]})
    return out, rows


def surely_out(team: str, tab: dict[str, dict], games_total: int = 17) -> bool:
    """Out of the playoffs with no tiebreaker needed: seven teams in the conference already have more wins (a tie is
    half) than this team can still reach. Stricter than the league's own rule, so True is safe and False means look
    it up. The division's leader is always one of the seven when it holds."""
    t = tab[team]
    pts = lambda x: x["w"] + x["t"] / 2  # noqa: E731
    best = pts(t) + games_total - (t["w"] + t["l"] + t["t"])
    ahead = [x for x in tab.values() if x["conf"] == t["conf"] and pts(x) > best]
    return len(ahead) >= 7


def check(it: dict, text: str) -> list[str]:
    """What's wrong with an item: every score against ESPN, and every lead typed in it against ESPN's scoring plays."""
    games, played = season(it, text)
    bad = [] if surely_out(it["team"], report.table(played)) else [f"{it['team']} isn't surely out by wins alone: confirm by hand"]
    typed = {b["week"]: [tuple(b["lead"][:2]), *map(tuple, b.get("run", []))] for b in it["beats"] if b.get("lead")}
    for g in games:
        req = urllib.request.Request(ESPN + g["espn"], headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            d = json.load(r)
        side = {report.ALIAS.get(x["team"]["abbreviation"], x["team"]["abbreviation"]): x
                for x in d["header"]["competitions"][0]["competitors"]}
        us, them = (int(side[a]["score"]) for a in (it["team"], g["opp"]))
        ok = (us, them) == (g["us"], g["them"])
        home = side[it["team"]]["homeAway"] == "home"
        run = [(p["homeScore"], p["awayScore"]) if home else (p["awayScore"], p["homeScore"]) for p in d.get("scoringPlays", [])]
        want = typed.get(g["week"], [])
        print(f"week {g['week']:>2} {g['opp']:>3} {g['us']}-{g['them']} {g['res']} {g['rec']:>6}  ESPN {us}-{them}"
              + "".join(f"  {a}-{b}{'' if (a, b) in run else ' NOT SEEN'}" for a, b in want))
        if not ok:
            bad.append(f"week {g['week']}: {g['us']}-{g['them']} here, {us}-{them} on ESPN")
        if any(x not in run for x in want) or want and want[-1] != (us, them):
            bad.append(f"week {g['week']}: the score never went {want}")
    return bad


# --- timing ------------------------------------------------------------------------------------------------------
def word_at(beat: dict, word: str) -> float:
    return next(w["t"] for w in beat["words"] if w["w"].lower() == word.lower())


def timeline(it: dict, games: list[dict], voices: list[np.ndarray]) -> dict:
    t, beats = LEAD_IN, []
    for b, v in zip(it["beats"], voices):
        end = t + len(v) / SR
        beats.append({**b, "start": round(t, 3), "end": round(end, 3), "words": make.words(b["cap"], t, v)})
        t = end + (HOLD if b.get("grave") else GAP)
    index = {g["week"]: k for k, g in enumerate(games)}
    hops, board = [], []

    def show(at, g, us, them, foot, rec, run=()):
        board.append({"t": round(at, 3), "week": g["week"], "opp": g["opp"], "color": g["color"], "us": us, "them": them,
                      "foot": foot, "rec": rec, "run": list(run)})

    def result(g):
        n = abs(g["us"] - g["them"])
        return {"W": f"WON BY {n}", "L": f"LOST BY {n}", "T": "TIE"}[g["res"]]

    here = None
    grave = beats[-1]["start"]
    for b in beats:
        if "week" not in b:
            continue
        goal, land = index[b["week"]], word_at(b, b["fall"])
        if here is None:
            here = index[b["start_week"]]
            g = games[here]
            show(0, g, g["us"], g["them"], result(g), g["rec"])
            first = {"index": here}
        between = list(range(here + 1, goal))
        # the games between two stops go by quickly, spread over the time before the stop's own fall
        room = land - b["start"] - (0.9 if b.get("lead") else 0.45)
        step = min(0.46, max(0.24, room / max(1, len(between)))) if not b.get("cheer") else (land - b["start"] - 0.5) / max(1, len(between))
        for n, k in enumerate(between):
            at = b["start"] + (n + (1 if not b.get("cheer") else 0.9)) * step
            hops.append({"g": k, "at": round(at, 3), "dur": round(min(0.42, step), 3)})
            g = games[k]
            show(at, g, g["us"], g["them"], result(g), g["rec"])
            here = k
        g = games[goal]
        if b.get("open"):
            show(b["start"], games[here], games[here]["us"], games[here]["them"], b["open"], games[here]["rec"])
        if b.get("lead"):
            us, them, label = b["lead"]
            show((hops[-1]["at"] + 0.3) if between else b["start"] + 0.05, g, us, them, label, games[here]["rec"])
        hops.append({"g": goal, "at": round(land, 3), "dur": 0.42})
        foot = b.get("foot") if b.get("foot") and not b.get("foot_at") else result(g)
        show(land, g, g["us"], g["them"], foot, g["rec"], b.get("run", ()))
        if b.get("foot_at"):
            show(word_at(b, b["foot_at"]), g, g["us"], g["them"], b["foot"], g["rec"])
        if b.get("grave"):
            grave = word_at(b, b["grave"])
        here = goal
    peak = max(range(len(games)), key=lambda k: (games[k]["h"], k))
    d = lambda s: f"{('SEPT','OCT','NOV','DEC','JAN')[(int(s[5:7]) - 9) % 12]} {int(s[8:])}"  # noqa: E731
    name, _, color = report.TEAMS[it["team"]]
    send = next(b for b in beats if b["say"].startswith("Send this to"))
    return {"team": {"abbr": it["team"], "name": name, "color": color, "accent": ACCENT.get(it["team"], "#f2b632")},
            "season": it["season"], "record": games[-1]["rec"], "dates": f"{d(games[0]['day'])} – {d(games[-1]['day'])}",
            "games": games, "first": first["index"], "peak": peak, "hops": hops, "board": board, "beats": beats,
            "cheer": next(word_at(b, b.get("foot_at") or b["fall"]) for b in beats if b.get("cheer")), "whip": beats[0]["end"] - 0.05,
            "grave": round(grave, 3), "send": send["start"],
            "hope": next(([word_at(b, b["hope"]), word_at(b, b["fall"]) - 0.4] for b in beats if b.get("hope")), [0, 0]),
            "gentle": next((w["t"] for p, w in zip(send["words"], send["words"][1:]) if p["w"].endswith(".")), send["end"]), "total": round(beats[-1]["end"] + TAIL, 3)}


# --- sound -------------------------------------------------------------------------------------------------------
def soundtrack(tl: dict, voices: list[np.ndarray], track: str, path: Path) -> None:
    total = tl["total"] + make.COVER_TAIL
    n = int(total * SR) + SR
    buf, voiced, rng = np.zeros(n, np.float32), np.zeros(n, bool), np.random.default_rng(7)

    def add(x, at, gain):
        x = x if x.ndim == 1 else x.mean(axis=1)
        i = max(0, int(at * SR))
        k = min(len(x), n - i)
        if k > 0:
            buf[i:i + k] += (x[:k] * gain).astype(np.float32)

    for b, v in zip(tl["beats"], voices):
        add(v / (np.abs(v).max() or 1) * 0.9, b["start"], 1.0)
        voiced[int(b["start"] * SR): int(b["start"] * SR) + len(v)] = True
    add(sound.bass_drop(), 1.3, 0.35)                                   # thunder
    toll = music.bell(130.8, 2.4)
    toll = toll / (np.abs(toll).max() or 1)
    add(toll, 0.0, 0.4)
    add(sound.whoosh(rng, 0.7), tl["whip"], 0.4)
    for h in tl["hops"]:
        res = tl["games"][h["g"]]["res"]
        if res == "W":
            add(sound.pop(1.0 + 0.15 * tl["games"][h["g"]]["h"]), h["at"], 0.4)
        else:
            add(sound.impact(rng), h["at"], 0.5 if h["dur"] >= 0.4 else 0.35)
            add(sound.tick(), h["at"] + 0.05, 0.3)                      # a floodlight clicks off
    for s in tl["board"]:
        for k in range(len(s["run"])):
            add(sound.tick(k % 2 == 0), s["t"] + 0.14 * k, 0.25)
    add(sound.crowd(rng, 2.4), tl["cheer"] - 0.1, 0.34)
    add(sound.impact(rng), tl["grave"] + 0.75, 0.9)
    add(toll, tl["grave"] + 0.75, 0.5)
    add(sound.pop(1.3), tl["send"] + 0.5, 0.35)
    add(sound.pop(1.6), tl["send"] + 0.62, 0.35)
    bed = music.render(track, total)[:n].mean(axis=1)
    duck = np.convolve(np.where(voiced[: len(bed)], 0.30, 1.0), np.ones(4410) / 4410, mode="same")
    buf[: len(bed)] += (bed * duck * 0.24).astype(np.float32)
    buf = buf[: int(total * SR)]
    sf.write(path, buf / (np.abs(buf).max() or 1) * 0.9, SR)


def voice_lines(it: dict) -> list[np.ndarray]:
    """The breakdowns' narrator (Chatterbox, checked by faster-whisper: breakdowns.build.voice), cached in out-over/."""
    vdir = OUT / "voice" / it["id"]
    if not (vdir / "meta.json").exists():
        py = os.environ.get("BK_VOICE_PYTHON", str(Path.home() / ".venvs/voice/bin/python"))
        code = ("import json, sys; from pathlib import Path\nfrom chatterbox.tts import ChatterboxTTS\n"
                "from faster_whisper import WhisperModel\nfrom breakdowns.build import voice\n"
                "from breakdowns.season_over import item\n"
                "m = ChatterboxTTS.from_pretrained(device='cpu'); w = WhisperModel('small', device='cpu', compute_type='int8')\n"
                f"sys.exit(0 if voice(m, w, item({it['id']!r}), Path({str(vdir)!r})) else 3)\n")
        if subprocess.run([py, "-c", code], cwd=ROOT).returncode:
            raise SystemExit("a line never matched its script")
    out = []
    for m in json.loads((vdir / "meta.json").read_text()):
        quick = vdir / f"pace-{m['file']}"
        subprocess.run([make.ffmpeg(), "-y", "-loglevel", "error", "-i", str(vdir / m["file"]), "-af", f"atempo={PACE}", str(quick)], check=True)
        out.append(make.load(quick))
    return out


# --- render ------------------------------------------------------------------------------------------------------
def stills(tl: dict, times: list[float], path: Path) -> list[str]:
    """A contact sheet, and everything outside the phone's safe area or its own box at those times."""
    from PIL import Image
    from playwright.sync_api import sync_playwright
    bad, shots = set(), []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": make.W, "height": make.H})
        page.goto(PAGE.as_uri())
        page.evaluate("tl => setup(tl)", tl)
        for t in times:
            page.evaluate(f"render({t})")
            bad.update(f"{t:.1f}s {x}" for x in page.evaluate("L => unsafe(L).concat(overflowing())", make.SAFE))
            shots.append(Image.open(io.BytesIO(page.screenshot(type="jpeg", quality=92))).resize((360, 640)))
        browser.close()
    cols = 6
    sheet = Image.new("RGB", (360 * min(cols, len(shots)), 640 * -(-len(shots) // cols)))
    for k, im in enumerate(shots):
        sheet.paste(im, (360 * (k % cols), 640 * (k // cols)))
    path.parent.mkdir(exist_ok=True)
    sheet.save(path, quality=90)
    return sorted(bad)


def info(it: dict, seconds: float, track: str) -> dict:
    """What the poster needs (reels/breakdown.py in act-reels)."""
    return {"id": it["id"], "format": "over", "day": it["day"], "sport": it["sport"],
            **{k: it[k] for k in ("title", "hook", "why", "ask", "send", "who")},
            "seconds": seconds, "music": track, "sources": [u for v in it["sources"].values() for u in v if u.startswith("http")]}


def track_for(item_id: str) -> str:
    return [f"stadium-{k}" for k in range(1, 6)][int(item_id.split("-")[-1]) % 5]


def publish(it: dict, text: str) -> None:
    from breakdowns import build, cards
    from replay.publish import wait_for_build
    if bad := check(it, text):
        raise SystemExit("\n".join(bad))
    video = OUT / f"{it['id']}.mp4"
    secs = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                                capture_output=True, text=True, check=True).stdout)
    if secs > 59:
        raise SystemExit(f"{secs:.1f} s; Shorts must be under 60")
    wait_for_build()
    meta = info(it, round(secs, 2), track_for(it["id"]))
    video.with_suffix(".json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))
    subprocess.run(["gh", "release", "upload", build.RELEASE, "-R", build.REPO, "--clobber",
                    *(str(video.with_suffix(x)) for x in (".mp4", ".jpg", ".json"))], check=True)
    index = build.published_index()
    index[it["id"]] = meta
    build.OUT.mkdir(exist_ok=True)
    build.publish_index([i for i, _ in build.wanted(json.loads(build.ITEMS.read_text()), cards.load())]
                        + [i for i, _ in build.todays_report()], index)
    print(f"published {it['id']} ({secs:.1f} s) for {it['day']}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("id")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--publish", action="store_true")
    ap.add_argument("--rough", action="store_true", help="stand-in voice")
    ap.add_argument("--stills")
    ap.add_argument("--scores", type=Path, help="a saved copy of nflverse's games.csv")
    a = ap.parse_args()
    it = item(a.id)
    text = a.scores.read_text() if a.scores else report.fetch()
    if a.check:
        bad = check(it, text)
        raise SystemExit("\n".join(bad) if bad else print("all facts match"))
    if a.publish:
        return publish(it, text)
    games, _ = season(it, text)
    voices = make.rough_voices(it) if a.rough else voice_lines(it)
    tl = timeline(it, games, voices)
    if a.stills:
        times = [float(x) for x in a.stills.split(",")] if a.stills != "auto" else list(np.linspace(0, tl["total"] - 0.05, 18).round(2))
        print(OUT / f"{a.id}-stills.jpg", f"{tl['total']}s", *stills(tl, times, OUT / f"{a.id}-stills.jpg"), sep="\n")
        return
    work = Path(tempfile.mkdtemp(prefix="over-"))
    (work / "frames").mkdir()
    make.frames(tl, work / "frames", cover_at=0.6, template=PAGE)
    track = track_for(a.id)
    soundtrack(tl, voices, track, work / "sound.wav")
    make.encode(work, OUT / f"{a.id}.mp4")
    print(json.dumps({"video": str(OUT / f"{a.id}.mp4"), "seconds": round(tl["total"] + make.COVER_TAIL, 2), "music": track}))


if __name__ == "__main__":
    main()
