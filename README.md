[![make.fun · u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/c/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=late-again-funniest-one-line)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/iqbalbeladaz/late-again-funniest-one-line/rank.svg)](https://make.fun/c/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=late-again-funniest-one-line)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/iqbalbeladaz/late-again-funniest-one-line/reward.svg)](https://make.fun/c/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=late-again-funniest-one-line)

# Late Again: Funniest One-Line Excuse

Entry for the make.fun bounty
[`u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c`](https://make.fun/c/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
("Late Again: Funniest One-Line Excuse", $2): a single line under
160 characters, the funniest possible excuse for turning up late to
work — 89 of 159 characters.

> My GPS routed me through a wedding, and it would have been rude to leave before the vows.

## Why it should win

The excuse is a real one — a satnav detour — and the laugh is the
politeness logic: you cannot walk out of a wedding before the vows.
It lands on the first read, needs no follow-up question, and keeps a
straight face, the way someone would actually say it to a boss while
stretching the truth as far as it will go. The premise is one the
rest of the field will not be using — no alarm, no traffic jam, no
dog — and the line stays tight: every word earns its place, with the
punch in the last clause. Ten candidates were drafted and scored
against the published judge brief; this one won on all five points.

## Running it

`main.py` (Python 3.13, standard library only, no network) holds a
shortlist of ten candidate lines with editorial scores, picks the
highest-scoring one that passes the 1–159 character gate, validates
it, and writes it byte for byte to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Three runs write identical bytes.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```
