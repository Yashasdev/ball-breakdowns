"""Season Over (breakdowns/season_over.py): the steps come from the final scores, and "out" is never claimed early."""

import csv
import io

from breakdowns import make, report, season_over

FIELDS = ["season", "game_type", "week", "gameday", "home_team", "away_team", "home_score", "away_score", "espn"]
# the sample team's season: week, day, opponent, us, them
LOG = [(1, "2026-09-13", "IND", 41, 23), (2, "2026-09-20", "NO", 17, 24), (3, "2026-09-27", "DAL", 34, 31), (4, "2026-10-04", "TEN", 24, 18),
       (5, "2026-10-11", "ATL", 30, 23), (6, "2026-10-18", "CLE", 10, 13), (7, "2026-10-25", "CIN", 13, 35), (8, "2026-11-01", "BUF", 10, 36),
       (9, "2026-11-05", "JAX", 10, 33), (10, "2026-11-16", "LAC", 20, 23), (11, "2026-11-22", "CAR", 33, 35), (12, "2026-11-29", "HOU", 23, 26),
       (14, "2026-12-13", "TB", 32, 33), (15, "2026-12-20", "PIT", 13, 13)]


def scores():
    f = io.StringIO()
    out = csv.DictWriter(f, FIELDS)
    out.writeheader()
    for w, day, opp, us, them in LOG:
        out.writerow(dict(zip(FIELDS, [2026, "REG", w, day, "BAL", opp, us, them, 1])))
    return f.getvalue()


def test_steps_follow_the_scores():
    games, _ = season_over.season(season_over.item("over-01"), scores())
    assert [g["h"] for g in games] == [1, 0, 1, 2, 3, 2, 1, 0, -1, -2, -3, -4, -5, -5]
    assert games[4]["rec"] == "4-1" and games[-1]["rec"] == "4-9-1"


def test_the_ball_lands_on_every_game_once_and_in_order():
    it = season_over.item("over-01")
    games, _ = season_over.season(it, scores())
    tl = season_over.timeline(it, games, make.rough_voices(it))
    assert [h["g"] for h in tl["hops"]] == list(range(tl["first"] + 1, len(games)))
    assert all(a["at"] < b["at"] - b["dur"] + 0.01 for a, b in zip(tl["hops"], tl["hops"][1:]))
    assert [s["t"] for s in tl["board"]] == sorted(s["t"] for s in tl["board"])
    assert tl["record"] == "4-9-1" and tl["dates"] == "SEPT 13 – DEC 20"


def test_out_means_seven_teams_already_past_the_best_finish():
    names = [a for a, (_, c, _) in report.TEAMS.items() if c == "AFC"]
    tab = {a: {"conf": "AFC", "w": 8 if k <= 7 else 4, "l": 6, "t": 0} for k, a in enumerate(names)}
    tab[names[0]] = {"conf": "AFC", "w": 4, "l": 9, "t": 1}      # best finish: 7.5 wins
    assert season_over.surely_out(names[0], tab)
    tab[names[1]]["w"] = 7                                       # only six are past it now
    assert not season_over.surely_out(names[0], tab)


def test_a_published_item_has_its_day_and_caption_and_is_listed():
    from breakdowns import build
    for it in build.season_over():
        meta = season_over.info(it, 30.0, season_over.track_for(it["id"]))
        assert meta["format"] == "over" and len(meta["day"]) == 10 and meta["send"].startswith("Send this to a")
        assert all(meta[k] for k in ("title", "hook", "why", "ask", "who"))
