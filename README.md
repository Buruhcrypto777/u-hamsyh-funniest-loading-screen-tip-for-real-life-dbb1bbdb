# Funniest Loading Screen Tip for Real Life

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![Rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/Buruhcrypto777/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![Reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/Buruhcrypto777/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

A tiny program that writes one loading screen tip for surviving everyday
adult life. The whole entry is a single sentence:

> Tip: Answer the dentist honestly about flossing to unlock the lecture you're already paying for.

## Why this tip

Everyone has sat in that chair and been asked about flossing by someone who
already knows the answer. The line borrows the loading screen's own voice —
second person, imperative, cheerfully fake-helpful — and then spends the
game verb "unlock" on the opposite of a reward. Honesty earns you a lecture,
and the last four words point out that the lecture is already on your bill.
One specific adult indignity, one clean turn, nothing left to explain.

## Run it

```bash
python3 main.py
```

The program writes the tip to `entry.txt` inside the directory named by the
`OUTPUT_DIR` environment variable (default `/output`), creating the
directory if it does not exist. For a local check:

```bash
OUTPUT_DIR=/tmp/loading-tip python3 main.py
cat /tmp/loading-tip/entry.txt
```

Pure Python standard library, deterministic, no network access. Before
writing, the program validates its own line against the entry gate: one
sentence, at most 25 words, at most 160 characters.

## Links

- Bounty: https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb
- Join make.fun: https://make.fun/r/1dmvtzwc
