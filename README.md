# The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You

[![Competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![Rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/Zikri167/makefun-alarm-excuse-34c0137b-r2/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![Reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/Zikri167/makefun-alarm-excuse-34c0137b-r2/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)

Bounty: https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b

A tiny offline Python program, standard library only, that always produces
the same single line. The clock in question skipped its morning duty to work
through years of being hurled at a wall, diary-style, instead of ringing.

## Run

```bash
python3 main.py
```

It writes the line to `/output/entry.txt`, uses a local `entry.txt` if that
path is not writable, and prints the line to stdout. Nothing here touches
the network or randomness, so every run gives byte-for-byte the same result.
