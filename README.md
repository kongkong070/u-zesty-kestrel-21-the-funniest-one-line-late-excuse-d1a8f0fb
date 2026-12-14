# The Funniest One-Line Late Excuse

[![make.fun](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/kongkong070/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/kongkong070/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

A small Python program that writes one single-sentence excuse for being
late to `/output/entry.txt`:

> Sorry I'm late — the shop's automatic door wouldn't open for me, so I
> had to wait until it believed in me again.

The joke skips the traffic and dog-ate-my-homework cliches for a fresher
image — a door with a confidence problem — in one tight, sayable line.

## Run

```sh
python3 -P -s main.py
```

Writes `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when set),
deterministically, clearing only the output directory's children.
