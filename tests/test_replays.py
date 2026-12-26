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


@pytest.mark.parametrize("it", [i for i in ITEMS if i["field"] == "football"], ids=lambda i: i["id"])
def test_players_stay_on_the_field(it):
    """The scene's goal lines are x = 0 and 100 and its end lines -10 and 110 (replay/field_scene.py). replay-23 and
    replay-24 were first keyed as if the goal line were 110, so Starr scored at the end line and Jacoby Jones reached
    the end zone at "55 yards"."""
    for a in it["play"]["actors"]:
        for k in a["keys"]:
            assert -10.5 <= k[1] <= 110.5, (a["name"], k)


@pytest.mark.parametrize("it", [i for i in ITEMS if i.get("counter", {}).get("max")
                                and any(b.get("stamp") == "TOUCHDOWN" for b in i["beats"])], ids=lambda i: i["id"])
def test_a_touchdown_count_ends_at_the_goal_line(it):
    c = it["counter"]
    goal = 100 if c.get("sign", 1) > 0 else 0
    assert abs(c["x0"] + c.get("sign", 1) * c["max"] - goal) <= 1.0, (c, goal)


def test_a_cached_voice_for_another_script_is_not_reused(tmp_path):
    """Dec 26, 2026: replay-28's render reused an unpublished draft's cached lines (a different story)."""
    from replay.make import stale_voice
    it = {"beats": [{"say": "One two three four."}, {"say": "Five six seven eight."}]}
    assert not stale_voice(it, tmp_path)                       # nothing cached
    (tmp_path / "meta.json").write_text(json.dumps([{"file": "line00.wav"}]))
    assert stale_voice(it, tmp_path)                           # old cache, wrong number of lines
    (tmp_path / "script.json").write_text(json.dumps(["One two three four.", "Five six seven eight."]))
    assert not stale_voice(it, tmp_path)                       # same script
    it["beats"][1]["say"] = "Five six seven nine."
    assert stale_voice(it, tmp_path)                           # a line changed
