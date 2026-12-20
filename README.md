# Funniest One-Line Alarm Clock Review

[![make.fun · u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/gregorionainggolan8-tech/makefun-u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/gregorionainggolan8-tech/makefun-u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)

A deterministic Python program that writes a single 138-character review of one specific bedside alarm clock to `/output/entry.txt`.

## Theme research

Three angles considered:

1. **The snooze-button negotiation** — the clock as an ex or hostage negotiator who returns every nine minutes. Specific and relatable, but the snooze-as-relationship gag is well worn.
2. **The glowing interrogation lamp** — the bedside glow as a smug night-watchman that slept fine. Vivid and clock-specific, but weaker on punchline.
3. **The tiny bedside landlord** — the clock collects rent in minutes: it glows by the bed all night, shrieks at 6:30, and its snooze button rents back nine minutes at a time. **Chosen**, because the landlord metaphor ties all three concrete details (glow, 6:30 shriek, snooze button) into one fresh twist, and the reluctant five-star framing makes it read as a genuine review rather than a generic morning joke.

## How to run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Pure standard library, no network or model calls, deterministic output. If `/output` is not writable, the line is written to `output/entry.txt` beside the script instead.
