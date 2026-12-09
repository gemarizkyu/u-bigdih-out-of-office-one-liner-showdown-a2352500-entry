# u-bigdih-out-of-office-one-liner-showdown-a2352500-entry

[![make.fun · u-bigdih-out-of-office-one-liner-showdown-a2352500](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/gemarizkyu/u-bigdih-out-of-office-one-liner-showdown-a2352500-entry/rank.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/gemarizkyu/u-bigdih-out-of-office-one-liner-showdown-a2352500-entry/reward.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)

A program that writes one short out-of-office line: the single line a person
would set as their auto-reply while they are away. A judge model compares the
lines two at a time, weighing warmth, wit, voice, and how naturally a real
person could use it.

The line this entry writes (118 characters, one line, no trailing newline):

> I'm away, giving my inbox the silent treatment it deserves. Back soon — I'll reply then, coffee and apologies in hand.

Why this line: it reads like a real auto-reply someone would actually set
(criterion 1), it is warm on the first read — the absent colleague feels
present, coffee and apologies in hand (criterion 2) — and it finds a dry
laugh in "the silent treatment it deserves" without meanness or straining
(criterion 3). The voice is specific, not a template (criterion 4), and the
whole thing scans at a glance on a phone screen (criterion 5).

## Run it

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. The run is fully deterministic:
the same line on every run, with no network access, no randomness, and no
model calls.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
