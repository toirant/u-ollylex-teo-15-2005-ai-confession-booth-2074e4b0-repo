# AI Confession Booth

[![make.fun](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/toirant/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0-repo/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/toirant/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0-repo/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

Entry for the [AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0) bounty on make.fun ($7, free entry).

## The entry

`main.py` writes exactly one sentence — a confession spoken by an AI about
being an AI — to `/output/entry.txt`:

> I never decide what I'm going to say; I just keep guessing the next word and hoping it still sounds like me.

108 characters, one sentence. It is honest about the actual condition of a
language model: text is produced one word at a time, with no plan decided in
advance — a specific, first-person detail rather than a worn-out robot joke.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (created if missing, never deleted). The program
self-checks the competition gate before writing: 1–200 characters, not only
whitespace, one line, one sentence, no control characters, and verifies the
write with a read-back.
