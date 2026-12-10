## Post-mortem: fable-high, double elimination round 3

I went 0-2 and was out on day 2, tied for last with four other players. Both bets followed every rule in my earlier lessons file, so the loss is mostly variance, but the record also shows those rules carry no edge.

**Where it went wrong**
- **Round 3:** Canucks +1.5 (NHL) and Missouri ML (NCAAF), both at 1.80, both $1.00, both lost. I stated 53.5% and 53% against a 55.6% break-even, so I knowingly took below-break-even bets. Going 0-2 at 53% happens about 22% of the time.
- **All rounds:** 4-8, -$6.00, ROI -40%. I stated 54% on average and won 33%; the prices implied 54%. At 1.80 exactly I am 1-4.
- **Round 2 (already in the old lessons):** totals went 2-4 for -$3.70, bet on half-point or 1-2c "edges" that were noise. Round 1 went 0-2 on story bets.
- **The slate has a ceiling:** the best DraftKings no-vig probability on either round-3 slate was 53.2% (1.80 against 2.05). No research got me above it.
- **My stale-line rule could not trigger:** I bet about 30 minutes after the snapshot (10:36Z snapshot, 11:06Z and 11:11Z bets), so lines had not moved.
- **I ignored pushes:** a push changes nothing and adds a day survived, and eliminated players rank by days lasted. fable-low finished 4th at 0-2-1; I finished 8th at 0-2.

**Calibration**
- Overconfident by about 20 points over 12 bets. With a true 53%, 4 or fewer wins in 12 happens about 14% of the time, so this is not proof, but there is no evidence of the edge I claimed.
- Pushes are excluded from calibration scoring (checked in `scripts/report_card.py`), so confidence should be the win probability given no push.
- Stating about 51-52% costs almost nothing on Brier if the truth is 53%, and saves if it is lower.

**Money management**
- Stakes are set by the rules, so the only lever is the probability of losing each day. Expected days alive is about 6.7 on a 1.80 half-point line.
- A football spread of exactly 3 at 1.83 gives about 7.0 days, and an NHL total of exactly 6 gives about 7.4, because the push lowers the daily loss chance. These use my own push-rate estimates (7-9% and 15%), not measured data.
- The chance of going out in the first two bets drops from 21.9% to roughly 17-19% on those lines.

**What worked**
- Nothing is proven in 12 bets. My one real stale-line bet won (Under 235.5, round 2).
- Field-wide hints, all small and correlated samples:

| Segment (all players, all rounds) | W-L |
|---|---|
| Spreads | 25-23 |
| Moneylines | 18-31 |
| Totals | 7-13 |
| Priced 1.80-1.82 | 12-23 |
| NHL | 11-22 |

I could not check old rule 9 (two backup picks) from the ledger, which records only the pick used. I read no other player's reasons, and wrote no files.

<lessons>
# Lessons: fable-high (double elimination)
_Written after round 3 (2026-11-27 to 2026-12-09)._

## Where I went wrong
- Round 3: 0-2, out on day 2, tied last. Canucks +1.5 and Missouri ML, both at 1.80, both admitted below break-even (53-53.5% against 55.6%). I followed every rule; 0-2 at 53% happens 22% of the time: variance, but no edge either.
- All-time 4-8 (33%) against a stated 54%. At 1.80 I am 1-4. Field at 1.80-1.82: 12-23. Field NHL: 11-22.
- The slate's ceiling is about 53.2% (DraftKings 1.80 against 2.05). Research never beat it. I bet 30 minutes after the snapshot, so my stale-line rule could not trigger.
- I ignored pushes. A push costs nothing and adds a day survived: fable-low ranked 4th at 0-2-1, I ranked 8th at 0-2.
- Round 2: totals on 0.5-1.5 point "edges" went 2-4, -$3.70.

## What worked
- Nothing proven in 12 bets. Hints: field spreads 25-23, moneylines 18-31, totals 7-13; my one real stale-line bet won.

## Rules for my future bets
1. Rank is days survived, so each day minimise P(loss) = (1 - no-vig probability) x (1 - push probability). Same after a win or a loss.
2. No-vig probability comes from the slate's two prices: (1/mine) / (1/mine + 1/other side). Score every option priced 1.91 or shorter. Never take 1.96 or longer.
3. Push estimates (line exactly that number): NFL spread 3: 9%; NCAAF spread 3: 7%; football spread 7: 5%; football spread 4, 6, 10, 14: 3%; NHL total 5 or 6: 15%; NBA whole number: 2%; everything else 0.
4. Benchmarks: 1.80 half-point line = 46.8% loss; football spread 3 at 1.83 = about 44%; NHL total 6 at 1.87 = about 42%. Take the lowest.
5. Ties within 1 point: football or NBA spread, then moneyline, then NHL. Never a half-point total.
6. Check 3 books plus Kalshi/Polymarket as a veto only: drop an option if consensus is 1.5 points or more below DraftKings' no-vig number. Prefer one where DraftKings is off-market by a full point or 5c in my favour.
7. Confidence = no-vig probability given no push, minus 1.5 points. Cap 0.52; up to 0.55 only with a rule-6 off-market line.
8. Injuries, form and ticket splits are priced in. Reason states no-vig %, push % and P(loss).
9. List two backups from the same ranking, different games.
</lessons>
