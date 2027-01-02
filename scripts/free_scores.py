"""Fallback final scores from ESPN's free public scoreboard, for when The Odds API has no credits left.

grade.py uses this automatically when a scores call to The Odds API fails. It returns events in the same
shape as The Odds API's /scores endpoint, keyed by the ledger's own game_id, so grading logic is unchanged.
A game is only matched when both team names match and ESPN's start time is within 6 hours of ours;
anything unmatched stays open rather than being guessed.

Usage:
  python3 scripts/free_scores.py --verify    # re-grade every already-graded bet from ESPN and compare
"""
import argparse
import json
import re
import unicodedata
import urllib.request
from datetime import timedelta
from zoneinfo import ZoneInfo

from common import BANKROLL_LEDGER, DOUBLE_ELIM_LEDGER, LEDGER, parse_time, read_ledger

ESPN = "https://site.api.espn.com/apis/site/v2/sports"
LEAGUES = {
    "basketball_nba": ("basketball/nba", {}),
    "americanfootball_nfl": ("football/nfl", {}),
    "americanfootball_ncaaf": ("football/college-football", {"groups": "80", "limit": "400"}),
    "icehockey_nhl": ("hockey/nhl", {}),
    "baseball_mlb": ("baseball/mlb", {}),
    "soccer_epl": ("soccer/eng.1", {}),
    "soccer_uefa_champs_league": ("soccer/uefa.champions", {}),
}
MAX_START_GAP = timedelta(hours=6)
_cache = {}


# Names The Odds API and ESPN spell differently enough that word overlap can't link them.
ALIASES = {
    "los angeles clippers": "la clippers",
    "inter milan": "internazionale",
    "umass minutemen": "massachusetts minutemen",
    "appalachian state mountaineers": "app state mountaineers",
    "slavia praha": "slavia prague",
    "sporting lisbon": "sporting cp",
}
# Words too common to link two names on their own.
COMMON = {"state", "city", "united", "club", "real", "saint", "north", "south", "east", "west", "new", "york",
          "los", "angeles", "san", "bay", "tampa", "golden", "kansas", "green", "las", "vegas", "university"}


def norm(name):
    s = name.replace("ø", "o").replace("Ø", "O")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().replace("&", " and ")
    s = " ".join(re.sub(r"[^a-z0-9 ]", " ", s).split())
    return ALIASES.get(s, s)


def team_match(a, b):
    """2 if two spellings name the same team for sure, 1 if plausibly, 0 if not. Used only together with
    the other team and a start time within MAX_START_GAP, and the best-scoring game wins."""
    a, b = norm(a), norm(b)
    if a == b:
        return 2
    ta, tb = a.split(), b.split()
    short, long_ = (ta, tb) if len(ta) <= len(tb) else (tb, ta)
    # One name inside the other at either end: "Feyenoord" / "Feyenoord Rotterdam", "RC Lens" / "Lens".
    if long_[: len(short)] == short or long_[-len(short):] == short:
        return 1
    # A shared distinctive word, but never just a shared nickname ("Auburn Tigers" vs "Missouri Tigers").
    shared = {w for w in set(ta) & set(tb) if len(w) >= 4 and w not in COMMON}
    if ta[-1] == tb[-1]:
        shared.discard(ta[-1])
    return 1 if shared else 0


def scoreboard(sport, day):
    """ESPN events for one league on one US Eastern date (YYYYMMDD), cached."""
    key = (sport, day)
    if key not in _cache:
        path, extra = LEAGUES[sport]
        q = "&".join(f"{k}={v}" for k, v in {"dates": day, **extra}.items())
        req = urllib.request.Request(f"{ESPN}/{path}/scoreboard?{q}", headers={"User-Agent": "betting-tournament-grader"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            _cache[key] = json.loads(resp.read()).get("events", [])
    return _cache[key]


def find(row):
    """Return an Odds-API-shaped completed score event for a ledger row, or None (no match, a tie between
    two candidate games, or not finished yet)."""
    if row["sport"] not in LEAGUES:
        return None
    away, home = (t.strip() for t in row["matchup"].split(" @ ", 1))
    start = parse_time(row["commence_time"])
    local = start.astimezone(ZoneInfo("America/New_York")).date()
    best, best_score, tied = None, 0, False
    for d in (local, local - timedelta(days=1), local + timedelta(days=1)):
        for ev in scoreboard(row["sport"], d.strftime("%Y%m%d")):
            comp = ev["competitions"][0]
            if len(comp["competitors"]) != 2 or abs(parse_time(ev["date"]) - start) > MAX_START_GAP:
                continue
            x, y = comp["competitors"]
            # Match by name, not by ESPN's home/away flag, which can differ at neutral sites.
            for h, w in ((x, y), (y, x)):
                hm = team_match(home, h["team"]["displayName"])
                wm = team_match(away, w["team"]["displayName"])
                if not (hm and wm):
                    continue
                if hm + wm > best_score:
                    best, best_score, tied = (h, w, ev), hm + wm, False
                elif hm + wm == best_score:
                    tied = True
    if best is None or tied:
        return None
    h, w, ev = best
    if not ev["competitions"][0]["status"]["type"].get("completed"):
        return None
    return {
        "id": row["game_id"], "completed": True, "home_team": home, "away_team": away,
        "scores": [{"name": home, "score": h["score"]}, {"name": away, "score": w["score"]}],
        "source": "espn", "espn_id": ev["id"],
    }


def scores_for(rows):
    """{sport: [events]} for the given ledger rows, in the format grade.py expects."""
    out, done = {}, set()
    for r in rows:
        if r["game_id"] in done:
            continue
        ev = find(r)
        if ev:
            out.setdefault(r["sport"], []).append(ev)
            done.add(r["game_id"])
    return out


def verify():
    from grade import outcome
    rows = [r for p in (LEDGER, BANKROLL_LEDGER, DOUBLE_ELIM_LEDGER) for r in read_ledger(p) if r["result"]]
    events = {ev["id"]: ev for evs in scores_for(rows).values() for ev in evs}
    agree, differ, missing = 0, [], []
    for r in rows:
        ev = events.get(r["game_id"])
        if not ev:
            missing.append(r)
            continue
        res = outcome(r, ev)
        if res == r["result"]:
            agree += 1
        else:
            differ.append((r, res, ev))
    print(f"already-graded bets: {len(rows)}; ESPN agrees {agree}, differs {len(differ)}, no ESPN match {len(missing)}")
    for r, res, ev in differ:
        sc = ", ".join(f"{s['name']} {s['score']}" for s in ev["scores"])
        print(f"  DIFFERS {r['date']} {r['sport']} {r['pick']} ({r['matchup']}): ledger {r['result']}, espn {res} [{sc}]")
    by = {}
    for r in missing:
        by.setdefault((r["sport"], r["matchup"], r["date"]), 0)
        by[(r["sport"], r["matchup"], r["date"])] += 1
    for (s, m, d), n in sorted(by.items()):
        print(f"  NO MATCH {d} {s} {m} ({n} bets)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()
    if args.verify:
        verify()
    else:
        ap.print_help()
