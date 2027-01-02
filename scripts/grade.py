"""Settle ungraded rows in every ledger (flat, bankroll, double elimination) from final scores. No player grades its own bets.

Usage:
  python3 scripts/grade.py                         # fetch scores from The Odds API (last 3 days)
  python3 scripts/grade.py --scores-file s.json    # {sport_key: [odds-api score events]} (testing)
  python3 scripts/grade.py --source espn           # skip The Odds API, use ESPN's free scoreboard
  python3 scripts/grade.py --dry-run               # print what would be graded, write nothing

If The Odds API fails for a sport (e.g. out of monthly credits), that sport's scores come from ESPN's free
public scoreboard instead (scripts/free_scores.py), matched by both team names and start time.
"""
import argparse
import json

import free_scores
from common import BANKROLL_LEDGER, DOUBLE_ELIM_LEDGER, LEDGER, load_config, odds_api_get, read_ledger, write_ledger


def outcome(row, ev):
    """Return 'win' / 'loss' / 'push' for a ledger row given a completed score event."""
    scores = {s["name"]: float(s["score"]) for s in ev["scores"]}
    home, away = scores[ev["home_team"]], scores[ev["away_team"]]
    market, side = row["option_id"].split("-")[1:3]
    if market == "ML":
        winner = "HOME" if home > away else "AWAY" if away > home else "DRAW"
        return "win" if side == winner else "loss"
    point = float(row["pick"].rsplit(" ", 1)[1])
    if market == "SPREAD":
        margin = (home - away) if side == "HOME" else (away - home)
        diff = margin + point
    else:  # TOTAL
        total = home + away
        diff = (total - point) if side == "OVER" else (point - total)
    return "win" if diff > 0 else "loss" if diff < 0 else "push"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scores-file")
    ap.add_argument("--source", choices=["odds-api", "espn"], default="odds-api")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    ledgers = {path: read_ledger(path) for path in (LEDGER, BANKROLL_LEDGER, DOUBLE_ELIM_LEDGER)}
    open_rows = [r for rows in ledgers.values() for r in rows if not r["result"]]
    if not open_rows:
        print("nothing to grade")
        return

    if args.scores_file:
        raw = json.loads(open(args.scores_file).read())
    else:
        raw = {}
        for sport in sorted({r["sport"] for r in open_rows}):
            sport_rows = [r for r in open_rows if r["sport"] == sport]
            if args.source == "odds-api":
                print(f"fetching scores for {sport}")
                try:
                    raw[sport] = odds_api_get(f"/sports/{sport}/scores", daysFrom=3)
                    continue
                except Exception as e:  # out of credits, outage, etc.
                    print(f"  odds-api failed ({e}); using ESPN's free scoreboard for {sport}")
            else:
                print(f"fetching ESPN scores for {sport}")
            raw[sport] = free_scores.scores_for(sport_rows).get(sport, [])

    events = {ev["id"]: ev for evs in raw.values() for ev in evs if ev.get("completed") and ev.get("scores")}
    graded = 0
    for r in open_rows:
        ev = events.get(r["game_id"])
        if not ev:
            continue
        res = outcome(r, ev)
        stake, price = float(r["stake"]), float(r["price_decimal"])
        r["result"] = res
        r["pnl"] = f"{stake * (price - 1) if res == 'win' else -stake if res == 'loss' else 0.0:.2f}"
        graded += 1
        if args.dry_run:
            sc = ", ".join(f"{x['name']} {x['score']}" for x in ev["scores"])
            print(f"  {r['date']} {r['player']:<14} {r['pick']:<34} {res:<4} {r['pnl']:>6}  [{sc}]")
    if args.dry_run:
        print(f"dry run: would grade {graded}, still open {len(open_rows) - graded}; nothing written")
        return
    for path, rows in ledgers.items():
        if rows:
            write_ledger(rows, path)
    print(f"graded {graded}, still open {len(open_rows) - graded}")


if __name__ == "__main__":
    load_config()
    main()
