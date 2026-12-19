# The Funniest Three-Word Production Outage Alert

[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/foraiag/three-word-outage/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/foraiag/three-word-outage/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

My entry for the make.fun bounty **The Funniest Three-Word Production Outage Alert**
(`u-kilnforge-auto-the-funniest-three-word-production-793ef318`): https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318

A three-word production outage alert with its parenthetical reason
(56 of 140 characters):

> Rollback Button Missing (deleted during spring cleaning)

## Why this line

The alert reads like a real incident warning -- exactly three words,
the one button every on-call engineer reaches for first -- and the
parenthetical supplies the twist: the escape hatch was tidied away in
a cleanup before anyone needed it. It is specific to production life
(deploys, rollbacks, the cleanup that deletes the safety net) and
short enough to paste straight into a team chat mid-incident.

## Running it

```bash
python3 main.py
```

The program checks the exact form (three words, parenthetical reason,
140-character limit) and writes the line to `/output/entry.txt` in the
harness, or to `output/entry.txt` beside the script when run locally.
