"""The weekly NFL report (Dec 2026): every team after Week N, on one screen, made fresh from the final scores.

    python -m breakdowns.report                    # today's report as JSON (nothing if there isn't one)
    python -m breakdowns.report --day 2026-12-29   # another day's

Why: trivia cards got no saves and no shares. Small sports channels that are growing post "every NFL team after Week N"
roundups (1-2.4% shared): 32 fan bases each have someone to send it to, and it's worth sending today, not some day.

Everything on screen is worked out by code from the week's final scores: nflverse's schedule file (CC BY 4.0,
https://github.com/nflverse/nflverse-data). Nothing is typed in and no opinion is passed off as a fact: records, streaks,
point differences and home/road splits. Teams and results only, never a player.

A report is for one day (item["day"]); build.py makes today's each morning and Ball Knowledge posts it that evening:
  Tuesday    all 32 teams in five tiers        Wednesday  every AFC team, one line each
  Thursday   every NFC team, one line each     Friday     the records that are lying (points scored and allowed)
There's no report on other days, before a week's last game is final, or more than five days after it.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import urllib.request
from datetime import date, datetime
from zoneinfo import ZoneInfo

SOURCE = "https://github.com/nflverse/nflverse-data/releases/download/schedules/games.csv"
KINDS = {1: "all", 2: "afc", 3: "nfc", 4: "truth"}        # date.weekday(): Tuesday to Friday
SPECIAL = {"2026-12-24": "all"}                            # the first one ever: open with the flagship
FRESH_DAYS = 5
TIERS = [("SCARY", 0.75, "#15803d"), ("LEGIT", 0.6, "#2563eb"), ("MID", 0.45, "#a16207"), ("SWEATING", 0.3, "#ea580c"),
         ("COOKED", -1, "#dc2626")]                        # name, lowest win share, color
FACT_MAX = 28
RANK = ["streak", "best", "worst", "winless", "perfect", "lie", "robbed", "outscored", "crushing", "blowout", "rout", "streak3",
        "close", "split", "five", "diff"]                  # how good a line each kind of fact makes
TEAMS = {row.split()[0]: tuple(row.split()[1:]) for row in """
ARI Cardinals NFC #97233F
ATL Falcons NFC #A71930
BAL Ravens AFC #241773
BUF Bills AFC #00338D
CAR Panthers NFC #0085CA
CHI Bears NFC #0B162A
CIN Bengals AFC #D9430B
CLE Browns AFC #311D00
DAL Cowboys NFC #002244
DEN Broncos AFC #D9430B
DET Lions NFC #0076B6
GB Packers NFC #203731
HOU Texans AFC #03202F
IND Colts AFC #002C5F
JAX Jaguars AFC #006778
KC Chiefs AFC #E31837
LAR Rams NFC #003594
LAC Chargers AFC #0074BC
LV Raiders AFC #000000
MIA Dolphins AFC #00808A
MIN Vikings NFC #4F2683
NE Patriots AFC #002244
NO Saints NFC #7A673F
NYG Giants NFC #0B2265
NYJ Jets AFC #003F2D
PHI Eagles NFC #004C54
PIT Steelers AFC #1A1A1A
SEA Seahawks NFC #002244
SF 49ers NFC #AA0000
TB Buccaneers NFC #A71930
TEN Titans AFC #2F7DBB
WSH Commanders NFC #5A1414
""".strip().splitlines()}
ALIAS = {"LA": "LAR", "WAS": "WSH"}


def fetch() -> str:
    req = urllib.request.Request(SOURCE, headers={"User-Agent": "weekly-report"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode()


def games(text: str) -> tuple[int, int, date, list[dict]]:
    """(season, week, day of that week's last game, every game up to it) for the newest week whose games are all final.
    Weeks after an unfinished one don't count, so nobody's record mixes two weeks."""
    rows = [g for g in csv.DictReader(io.StringIO(text)) if g["game_type"] == "REG"]
    done = lambda g: g["home_score"] not in ("", "NA") and g["away_score"] not in ("", "NA")  # noqa: E731
    season = max((int(g["season"]) for g in rows if done(g)), default=0)
    rows = [g for g in rows if int(g["season"]) == season]
    week = 0
    while (this := [g for g in rows if int(g["week"]) == week + 1]) and all(map(done, this)):
        week += 1
    if not week:
        raise LookupError("no finished week yet")
    played = [g for g in rows if int(g["week"]) <= week]
    return season, week, max(date.fromisoformat(g["gameday"]) for g in played if int(g["week"]) == week), played


def table(played: list[dict]) -> dict[str, dict]:
    """Every team's season so far, from final scores alone."""
    out = {a: {"abbr": a, "name": n, "conf": c, "color": k, "log": [], "home": [0, 0, 0], "road": [0, 0, 0], "pf": 0, "pa": 0,
               "close": [0, 0, 0]} for a, (n, c, k) in TEAMS.items()}
    for g in sorted(played, key=lambda g: (int(g["week"]), g["gameday"])):
        h, a = int(g["home_score"]), int(g["away_score"])
        for who, mine, theirs, where in ((g["home_team"], h, a, "home"), (g["away_team"], a, h, "road")):
            t = out[ALIAS.get(who, who)]
            k = 0 if mine > theirs else 1 if mine < theirs else 2
            t["log"].append(("W", "L", "T")[k])
            t["pf"], t["pa"], t["last"] = t["pf"] + mine, t["pa"] + theirs, mine - theirs
            for split in ([where] + (["close"] if abs(mine - theirs) <= 8 else [])):
                t[split][k] += 1
    for t in out.values():
        w, l, d = (t["log"].count(x) for x in "WLT")
        t.update(w=w, l=l, t=d, diff=t["pf"] - t["pa"], pct=(w + d / 2) / max(1, w + l + d), record=score((w, l, d)))
        n = 0
        while n < len(t["log"]) and t["log"][-1 - n] == t["log"][-1]:
            n += 1
        t["streak"] = (t["log"][-1], n)
        t["tier"] = next(name for name, low, _ in TIERS if t["pct"] >= low)
        x, y = t["pf"] ** 2.37, t["pa"] ** 2.37            # the usual points-based win expectation for the NFL
        t["expected"] = (w + l + d) * x / (x + y)
        t["luck"] = w + d / 2 - t["expected"]
    return out


def score(wlt) -> str:
    return f"{wlt[0]}-{wlt[1]}" + (f"-{wlt[2]}" if wlt[2] else "")


def order(teams) -> list[dict]:
    return sorted(teams, key=lambda t: (-t["pct"], -t["diff"], t["name"]))


def facts(t: dict, group: list[dict], label: str) -> list[tuple[str, str]]:
    """What's true and worth saying about a team, best first: (kind, text). label: "the NFL", "the AFC"."""
    out, (way, n) = [], t["streak"]
    diffs, pcts = [x["diff"] for x in group], [x["pct"] for x in group]
    if way in "WL" and n >= 4:
        out.append(("streak", f"{'Won' if way == 'W' else 'Lost'} {n} straight"))
    if t["pct"] == max(pcts) and pcts.count(t["pct"]) == 1:
        out.append(("best", f"Best record in {label}"))
    if t["pct"] == min(pcts) and pcts.count(t["pct"]) == 1:
        out.append(("worst", f"Worst record in {label}"))
    if t["pct"] > 0.5 and t["diff"] < 0:
        out.append(("lie", f"Winning, but outscored by {-t['diff']}"))
    if t["pct"] < 0.5 and t["diff"] > 0:
        out.append(("robbed", f"Losing, but +{t['diff']} in points"))
    for where in ("home", "road"):
        w, l, d = t[where]
        spot = "at home" if where == "home" else "on the road"
        if w + l + d >= 4 and w == 0:
            out.append(("winless", f"Winless {spot}"))
        if w + l + d >= 4 and l + d == 0:
            out.append(("perfect", f"Perfect {spot}"))
    if t["diff"] == min(diffs) or t["diff"] <= -100:
        out.append(("outscored", f"Outscored by {-t['diff']}"))
    if t["diff"] == max(diffs) or t["diff"] >= 100:
        out.append(("crushing", f"Outscoring teams by {t['diff']}"))
    if t["last"] <= -20:
        out.append(("blowout", f"Just lost by {-t['last']}"))
    if t["last"] >= 20:
        out.append(("rout", f"Just won by {t['last']}"))
    if way in "WL" and n == 3:
        out.append(("streak3", f"{'Won' if way == 'W' else 'Lost'} {n} straight"))
    w, l, d = t["close"]
    if w + l + d >= 4 and abs(w - l) >= 3:
        out.append(("close", f"{score(t['close'])} in one-score games"))
    hw, rw = (x[0] / max(1, sum(x)) for x in (t["home"], t["road"]))
    if abs(hw - rw) >= 0.35:
        out.append(("split", f"{score(t['home'])} home, {score(t['road'])} road"))
    five = t["log"][-5:]
    out.append(("five", f"{score([five.count(x) for x in 'WLT'])} in the last {len(five)}"))
    out.append(("diff", f"{t['diff']:+d} in points".replace("-", "−")))
    return out


def one_each(teams: list[dict], label: str) -> dict[str, str]:
    """One line per team, no kind of line more than three times, so the list doesn't read like a form."""
    used, out = {}, {}
    for t in teams:
        options = facts(t, teams, label)
        kind, text = next(((k, x) for k, x in options if used.get(k, 0) < 3), options[0])
        used[kind] = used.get(kind, 0) + 1
        out[t["abbr"]] = text
    return out


def chip(t: dict) -> dict:
    return {"abbr": t["abbr"], "color": t["color"], "record": t["record"]}


def make_item(kind: str, day: date, season: int, week: int, tab: dict[str, dict]) -> dict:
    color = {name: c for name, _, c in TIERS}
    ranked = order(tab.values())
    it = {"id": f"report-{kind}-{season}{week:02d}", "format": "report", "kind": kind, "sport": "nfl", "day": day.isoformat(),
          "chip": f"AFTER WEEK {week}", "reason": "tease", "sources": [SOURCE]}
    if kind == "all":
        tiers = []
        for name, _, c in TIERS:
            mine = [t for t in ranked if t["tier"] == name]
            if mine:
                low_tier = name in ("SWEATING", "COOKED")
                # the team with the strongest line; the best one in the good tiers, the worst one in the bad ones
                star = min(mine[::-1] if low_tier else mine, key=lambda t: RANK.index(facts(t, ranked, "the NFL")[0][0]))
                tiers.append({"name": name, "color": c, "teams": [chip(t) for t in mine],
                              "line": f"{star['name']}: {facts(star, ranked, 'the NFL')[0][1]}"})
        low = ranked[-1]
        it.update(headline="EVERY NFL TEAM", tiers=tiers, hook=f"Every NFL team after Week {week}, from scary to cooked",
                  ask="Which team is in the wrong tier?",
                  why="Sorted by record alone: " + ", ".join(f"{x['name']} {len(x['teams'])}" for x in tiers) + ".")
    elif kind in ("afc", "nfc"):
        conf = kind.upper()
        mine = [t for t in ranked if t["conf"] == conf]
        line = one_each(mine, f"the {conf}")
        low = mine[-1]
        it.update(headline=f"EVERY {conf} TEAM", hook=f"Every {conf} team after Week {week}, in one line",
                  rows=[{**chip(t), "fact": line[t["abbr"]], "tag": t["tier"], "tag_color": color[t["tier"]]} for t in mine],
                  ask="Whose line hurts the most?", why=f"{low['name']}: {line[low['abbr']].lower()}. That's the whole review.")
    else:
        by = sorted(tab.values(), key=lambda t: (-t["luck"], t["name"]))
        rows = []
        for t in by[:4] + by[-4:][::-1]:
            lucky, games_ = t["luck"] > 0, t["w"] + t["l"] + t["t"]
            should = round(t["expected"])
            rows.append({**chip(t), "fact": f"Points say {should}-{games_ - should}", "tag": "LUCKY" if lucky else "ROBBED",
                         "tag_color": "#dc2626" if lucky else "#15803d"})
        low = by[0]
        it.update(headline="RECORDS THAT LIE", hook=f"The 8 most misleading NFL records after Week {week}", rows=rows,
                  ask="Lucky or good?",
                  why="“Points say”: the record a team's scoring usually earns.")
    it["who"] = f"a {low['name']} fan"
    it["send"] = f"Send this to a {low['name']} fan."
    return it


def items(day: date | None = None, text: str | None = None) -> list[dict]:
    """The report for a day (today in New York by default): one item, or none."""
    day = day or datetime.now(ZoneInfo("America/New_York")).date()
    kind = SPECIAL.get(day.isoformat()) or KINDS.get(day.weekday())
    if not kind:
        return []
    season, week, last, played = games(text if text is not None else fetch())
    if not 0 < (day - last).days <= FRESH_DAYS:
        return []
    return [make_item(kind, day, season, week, table(played))]


def problems(it: dict) -> list[str]:
    """What's wrong with a report (empty when it's fine)."""
    out = []
    shown = [t for x in it["tiers"] for t in x["teams"]] if it["kind"] == "all" else it["rows"]
    if len({t["abbr"] for t in shown}) != len(shown) or len(shown) != {"all": 32, "afc": 16, "nfc": 16, "truth": 8}[it["kind"]]:
        out.append(f"{len(shown)} teams listed")
    out += [f"fact too long: {r['fact']}" for r in it.get("rows", []) if len(r["fact"]) > FACT_MAX]
    if len(it["hook"]) >= 80 or len(it["ask"]) >= 80 or it["who"] not in it["send"]:
        out.append("hook, ask or send line")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--day", type=date.fromisoformat)
    print(json.dumps(items(ap.parse_args().day), indent=1, ensure_ascii=False))
