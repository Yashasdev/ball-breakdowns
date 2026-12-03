"""Publish a rendered 3D Replay: python -m replay.publish replay-01

Uploads out-replay/<id>.mp4 and .jpg plus <id>.json (what the act-reels poster needs) to this repo's "videos" release
and lists it in index.json first, as "format": "crazy" with "series": "replay": Ball's 17:30 How Crazy Was It? slot
posts the next one not in its history, before any flat story. Run only after the item's facts passed a separate blind check (replay/factcheck.md) and the video rendered.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from breakdowns import build, cards  # noqa: E402
from replay import make  # noqa: E402


def info(it: dict, seconds: float, music: str) -> dict:
    return {"id": it["id"], "format": "crazy", "series": "replay", "title": it["title"], "kicker": it["kicker"], "sport": it["sport"],
            "hook": it["hook"], "ask": it["ask"], "send": it["send"], "who": it["who"], "seconds": seconds,
            "music": music, "sources": it["sources"]}


def wait_for_build() -> None:
    """GitHub's build rewrites index.json from the copy it read when it started, so publishing while it runs would be
    undone: wait until no build is running."""
    import time
    while True:
        r = subprocess.run(["gh", "run", "list", "-R", build.REPO, "-w", "build.yml", "-L", "5", "--json", "status",
                            "-q", "[.[] | select(.status != \"completed\")] | length"], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip() == "0":
            return
        print("a GitHub build is running; waiting...", flush=True)
        time.sleep(120)


def main(ids: list[str]) -> None:
    wait_for_build()
    index = build.published_index()
    for k in ids:
        it = make.item(k)
        video = make.OUT / f"{k}.mp4"
        if not video.exists():
            raise SystemExit(f"{video} isn't rendered")
        secs = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                     str(video)], capture_output=True, text=True, check=True).stdout)
        if secs > 59:
            raise SystemExit(f"{k} is {secs:.1f} s; Shorts must be under 60")
        meta = info(it, round(secs, 2), make.track_for(it))
        (make.OUT / f"{k}.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))
        subprocess.run(["gh", "release", "upload", build.RELEASE, "-R", build.REPO, "--clobber", str(video),
                        str(video.with_suffix(".jpg")), str(make.OUT / f"{k}.json")], check=True)
        index[k] = meta
        print(f"published {k} ({secs:.1f} s)")
    items = [i for i, _ in build.wanted(json.loads(build.ITEMS.read_text()), cards.load())]
    build.OUT.mkdir(exist_ok=True)
    build.publish_index(items, index)


if __name__ == "__main__":
    main(sys.argv[1:])
