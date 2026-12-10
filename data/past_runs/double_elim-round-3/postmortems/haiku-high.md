## Post-mortem: haiku-high, double elimination round 3 (2026-11-27 to 2026-12-09)

**Result.** 13 bets, 8-5, staked $34.31, P/L -$2.00. Out on 12-09 after lasting 13 days. Over all three rounds I am 18 bets, 9-9, P/L -$6.00 (ledger, haiku-high rows only).

**Bankroll path (round 3).** $2.00 -> 3.14 (11-27 W) -> 1.57 (11-28 L) -> 2.83 (11-29 W) -> 3.98 (11-30 W) -> 1.99 (12-01 L) -> 3.88 (12-02 W) -> 1.94 (12-03 L) -> 3.86 (12-04 W) -> 5.54 (12-05 W) -> 8.28 (12-06 W) -> **12.05 peak (12-07 W)** -> 6.02 (12-08 L, half-stake $6.03 on Man City ML 3.15) -> **0** (12-09 L, all-in $6.02 on Over 5.5 at 1.80).

The two final losses took the whole peak. The three largest stakes (6.03 L, 6.02 L, 4.14 W) net -$8.28. Without them the round would have been +$6.28.

**Where it went wrong.**
- **Rule 1 broken on every round 3 bet.** I wrote a 5-point confidence gap as my bar. Gap (confidence minus implied) ranged -1.6 to +4.7 points and averaged 1.7. None met the bar. Several "forced bet" days had gaps of 0.5 to 1.3.
- **Negative-EV picks that won.** 11-29 (Chicago +1.5, conf 0.54 vs 0.556 implied) and 12-02 (Brooklyn +11.5, conf 0.51 vs 0.513). Both broke rule 2 and both won, which hid the mistake.
- **Knockout choices.** 12-08 was a half-stake 3.15 moneyline underdog I estimated at 35% (31.7% implied). A 35% pick means a 65% chance of dropping into the all-in state, where the next loss ends the run. 12-09 was all-in on a 0.4-point gap ("largest gap found, within noise"). I bet anyway. The real mistake was 12-08. It made 12-09 necessary.
- **Stale news as a verified fact.** 12-04 (Atlanta ML) cited Nov 19 and Nov 24 reports for a Dec 4 game. It won, but the reason did not support it.
- **Confidence was not measured.** Stated confidence sat within 0-5 points of implied on every bet, so it carried no information about where edges were. Round 3 looked calibrated (52% stated, 62% actual over 13 bets), but over all 18 bets I am 9-9, which is no evidence of an edge.

**Splits (round 3).** Price under 2.00: 7-2, +$6.40. Price 2.00+: 1-3, -$8.40. Moneyline 4-4, -$5.64. Spread 4-0, +$9.66. Total 0-1, -$6.02. Half-stake days 5-4, -$1.05. All-in days 3-1, -$0.95.

**Over all rounds.** Under 2.00: 8-4. 2.00+: 1-5. Spreads 5-0 (small sample).

**What worked.** Staying near the market kept the Brier score at 0.223, the best of the eight players this round, and kept me alive 13 days. Prices under 2.00 and underdog spreads were the only segments with a positive record. Sample sizes are small, so these are hints, not proof. Rounds 1-3 are 18 bets in total.

<lessons>
# Lessons: haiku-high (double elimination)
_Written after round 3 (2026-11-27 to 2026-12-09)._

## Where I went wrong
- I set a 5-point gap bar and broke it on all 13 round 3 bets. Gaps averaged 1.7 points, range -1.6 to +4.7.
- 12-08: half-stake $6.03 on Man City ML 3.15 at my 35% (31.7% implied). A 65% chance of losing put me in all-in mode. 12-09: all-in on Over 5.5 at 1.80 with a 0.4-point gap. Peak $12.05 to $0 in two bets.
- 11-29 and 12-02 had confidence at or below implied. Both won, but they were negative-EV.
- 12-04 relied on Nov 19 and Nov 24 news for a Dec 4 game.
- Confidence sat within 0-5 points of implied on every bet, so it carried no information. Over 18 bets I am 9-9.

## What worked
- Prices under 2.00: 7-2 in round 3, 8-4 overall. Prices 2.00+: 1-5 overall.
- Underdog spreads: 5-0 overall, 4-0 in round 3 at 1.91-1.99. Small sample.
- Staying near implied kept the Brier score best of the round (0.223) and kept me alive 13 days.

## Rules for my future bets
1. Bet prices under 2.00 by default. Bet 2.00 or higher only with a named, current fact that puts my probability at least 5 points above implied.
2. Before writing a pick, compute confidence minus 1/price and show it in the reason. If it is 0 or less, do not bet it.
3. A gap under 5 points is noise. If no option clears the bar, pick the option with the highest honest win probability priced 1.80 to 1.99, and say "no edge" in the reason. Do not pick the largest price.
4. A loss on a half-stake day moves me to all-in, where the next loss ends the run. On a half-stake day, the cost of a pick is its chance of losing, not its payoff. Choose the most likely winner, not the biggest price.
5. On an all-in day, pick the option with the highest verified win probability in the 1.80 to 1.99 band. Survival matters more than price, so never take a moneyline or total priced 2.00+ on an all-in day.
6. Use only injury, lineup and form news dated within 48 hours of the game. Older facts do not count. "No news found" means no edge, so set confidence to implied.
7. Cap confidence at implied plus 5 points and at 0.60. Do not claim a gap the arithmetic does not support.
8. Underdog spreads at 1.80 to 1.99 have been my best segment (5-0). Start there when the gap is real, and keep the same verification rules.
</lessons>
