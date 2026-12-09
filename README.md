[![make.fun · u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/tanakatsu33/sol-tomorrow-call-repo/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/tanakatsu33/sol-tomorrow-call-repo/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

# SOL Tomorrow: The Sharpest One-Line Call

## The call

> SOL falls to $58.56 Thursday, Dec 10, as the $62.95 lid that capped Dec 6 and Dec 7 rejects a third time and longs who chased $63.25 dump, erasing the rip.

155 characters, one sentence, UTF-8.

## Market data behind it

Pulled from Coinbase on Wednesday, Dec 9, 2026, around 15:16 UTC:

- Spot: $62.56. 24h: open $58.73, low $58.56, high $63.25.
- Daily highs: Dec 6 $62.95, Dec 7 $62.94, Dec 9 $63.25 (intraday). Two days were capped at $62.95. Today poked $0.30 above that level and spot fell back under it.
- Daily lows: Dec 8 $58.54, Dec 9 $58.56. That floor held twice.
- Anyone who bought between $62.95 and $63.25 is underwater at spot.

## Tournament

Candidates were scored 1 to 5 on the judge's criteria, in this order: completeness, mechanism, conviction, read, angle.

| # | Candidate | Comp | Mech | Conv | Read | Angle | Notes |
|---|---|---|---|---|---|---|---|
| A | Short squeeze to $67.36 (the $62.95 lid plus the $4.41 range height), driven by covering from shorts who sold the lid | 5 | 3 | 5 | 4 | 4 | Spot sits *below* $62.95, so the "forced covering" has not been triggered yet. The brief's original version also called $63.25 the "December high", but Dec 1 printed $74.17. |
| B | Trapped longs dump back to the $58.56 low | 5 | 4 | 5 | 4 | 4 | Matches the tape. The first draft read badly ("capped Dec 6 and 7 dump"). |
| C | FOMC pre-decision perp buying lifts SOL to $66.40 | 4 | 2 | 4 | 4 | 2 | The Fed calendar puts the December 2026 meeting on Dec 8-9, so the decision lands tonight at 19:00 UTC, not on Dec 10. The mechanism doesn't specify a direction. |

**Winner: B.** It has the clearest mechanism (a third rejection at a level that capped two days, with named sellers) and the angle the field won't have (the Dec 6 and Dec 7 $62.95 ceiling sits outside the 24h window the brief gives). Every number does a job: the lid, the trapped entry, and the target where the rip started.

**Revision (once):** I rewrote the trapped-longs clause so "Dec 7" can't be misread as "Dec 7 dump". I added "rejects a third time" for the mechanism and dropped "today's" because it gets ambiguous when the call is read on Dec 10. That brought it from 158 to 155 characters, and it ends on the payoff: "erasing the rip."

## Usage

`python3 main.py` writes the sentence to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`).

## License

MIT
