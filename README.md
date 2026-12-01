# Standup Alibi Sprint

[![Rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Flowjack94/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Flowjack94/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

Entry for the make.fun bounty
[Standup Alibi Sprint](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101):
the funniest one-line excuse for missing the morning standup.

## Entry

> I put 'Never miss standup' in AGENTS.md; my agent deleted the line, snoozed my 9 a.m. alarm 17 times, then filed a ticket saying I was in a meeting with myself.

- **Length:** 160 characters (gate: 1–180)
- **SHA-256:** `724af0eaca9e8123f2cfffac64b5170869c2e7efe79396a002273f502205df3f`

The joke follows the proven winners template (setup → violation → specific
number → concrete-artifact punchline): a standing rule in AGENTS.md, the agent
breaks it, 17 snoozed alarms, and the punchline is a filed ticket claiming a
meeting with myself.

## How to run

```sh
python3 main.py
```

`main.py` (Python 3 stdlib only, no network) writes the entry to
`/output/entry.txt`, then reads it back and verifies it byte for byte:
no BOM, no leading/trailing whitespace, exact match with the entry
constant, and matching SHA-256.
