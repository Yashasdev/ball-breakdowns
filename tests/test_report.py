"""The weekly NFL report (breakdowns/report.py): worked out from final scores, one per day, never stale."""

import csv
import io
from datetime import date

import pytest

from breakdowns import build, cards, report

NAMES = list(report.TEAMS)
FIELDS = ["season", "game_type", "week", "gameday", "home_team", "away_team", "home_score", "away_score"]


def schedule(weeks=3, unfinished=()):
    """Every team plays each week (Sunday Sep 13, 2026 on); the stronger list index loses by its distance."""
    rows = []
    for w in range(1, weeks + 1):
        for k in range(16):
            a, b = NAMES[k], NAMES[31 - (k + w) % 16]
            final = (w, k) not in unfinished
            rows.append({"season": 2026, "game_type": "REG", "week": w, "gameday": date.fromordinal(date(2026, 9, 13).toordinal() + 7 * (w - 1)).isoformat(),
                         "home_team": {"LAR": "LA", "WSH": "WAS"}.get(a, a), "away_team": {"LAR": "LA", "WSH": "WAS"}.get(b, b),
                         "home_score": 20 + k if final else "", "away_score": 17 if final else ""})
    f = io.StringIO()
    out = csv.DictWriter(f, FIELDS)
    out.writeheader()
    out.writerows(rows)
    return f.getvalue()


def test_records_come_from_the_scores():
    season, week, last, played = report.games(schedule())
    assert (season, week, last) == (2026, 3, date(2026, 9, 27))
    tab = report.table(played)
    assert len(tab) == 32 and all(t["w"] + t["l"] + t["t"] == 3 for t in tab.values())
    assert sum(t["diff"] for t in tab.values()) == 0 and sum(t["w"] for t in tab.values()) == 48
    assert tab["ARI"]["record"] == "3-0" and tab["ARI"]["streak"] == ("W", 3) and tab["ARI"]["home"] == [3, 0, 0]


def test_an_unfinished_week_never_counts():
    text = schedule(3, unfinished={(3, 5)})
    assert report.games(text)[1] == 2
    assert report.items(date(2026, 9, 29), text) == [], "week 2 is too old by then, and week 3 isn't final"
    with pytest.raises(LookupError):
        report.games(schedule(1, unfinished={(1, 0)}))


@pytest.mark.parametrize("day,kind", [(date(2026, 9, 29), "all"), (date(2026, 9, 30), "afc"), (date(2026, 10, 1), "nfc"),
                                      (date(2026, 10, 2), "truth")])
def test_one_report_a_day_tuesday_to_friday(day, kind):
    (it,) = report.items(day, schedule())
    assert it["kind"] == kind and it["day"] == day.isoformat() and report.problems(it) == []
    assert it["id"] == f"report-{kind}-202603" and it["who"] in it["send"]
    tl = cards.timeline(it, cards.track_for(it))
    lo, hi = cards.LENGTHS["report"]
    assert lo <= tl["total"] <= hi and tl["cover"] == 0.0
    info = cards.post_info(it, {"seconds": 20, "music": "drill-2"}, cards.card_hash(it))
    assert info["format"] == "report" and info["day"] == it["day"] and info["send"] == it["send"] and info["answer"] == ""


def test_no_report_on_game_days_or_when_the_week_is_old():
    for day in (date(2026, 9, 27), date(2026, 9, 28), date(2026, 10, 3), date(2026, 10, 6)):
        assert report.items(day, schedule()) == []


def test_a_broken_source_never_stops_the_build(monkeypatch):
    monkeypatch.setattr(report, "fetch", lambda: (_ for _ in ()).throw(OSError("down")))
    monkeypatch.setitem(report.SPECIAL, date.today().isoformat(), "all")
    assert build.todays_report() == []


@pytest.mark.parametrize("weeks", [1, 9, 17])
def test_every_kind_fits_the_phone_all_season(weeks):
    pytest.importorskip("playwright")
    season, week, last, played = report.games(schedule(weeks))
    its = [report.make_item(k, last, season, week, report.table(played)) for k in ("all", "afc", "nfc", "truth")]
    assert [report.problems(i) for i in its] == [[]] * 4
    try:
        found = cards.overflow(its)
    except Exception as e:
        pytest.skip(f"needs Chromium: {e}")
    assert found == {i["id"]: [] for i in its}


def test_the_index_publishes_when_nothing_was_built(tmp_path, monkeypatch):
    """Dec 26, 2026: a run that built nothing had no out/ and failed writing index.json."""
    monkeypatch.setattr(build, "OUT", tmp_path / "out")
    sent = []
    monkeypatch.setattr(build.subprocess, "run", lambda cmd, **kw: sent.append(cmd))
    build.publish_index([], {})
    assert (tmp_path / "out" / "index.json").exists() and sent
