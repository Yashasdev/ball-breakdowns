"""3D Replays (replays.json): every item is complete, says only what was checked, and fits a Short."""
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
ITEMS = json.loads((ROOT / "replays.json").read_text())
NEED = ("id", "title", "kicker", "sport", "field", "headline", "hook", "teams", "play", "beats", "ask", "who", "send",
        "sources")


def test_ids_are_numbered_in_order():
    assert [i["id"] for i in ITEMS] == [f"replay-{k:02d}" for k in range(1, len(ITEMS) + 1)]


@pytest.mark.parametrize("it", ITEMS, ids=[i["id"] for i in ITEMS])
def test_item_is_complete(it):
    assert all(k in it for k in NEED), [k for k in NEED if k not in it]
    assert it["sources"] and all(s.startswith("https://") for s in it["sources"])
    assert it["send"].startswith("Send this to ") and len(it["send"]) <= 70
    names = {a["name"] for a in it["play"]["actors"]}
    for a in it["play"]["actors"]:
        assert [k[0] for k in a["keys"]] == sorted(k[0] for k in a["keys"]), a["name"]
    for b in it["beats"]:
        assert b["say"] and b["cap"] and "play" in b
        assert b.get("cam", "skycam") in ("broadcast", "skycam", "chase", "low", "wide", "setup") or b.get("camfix")
    if it.get("counter"):
        assert it["counter"]["actor"] in names
    words = sum(len(b["say"].split()) for b in it["beats"])
    assert words / 2.6 < 52, "about 2.6 spoken words a second: keep it under a minute"
