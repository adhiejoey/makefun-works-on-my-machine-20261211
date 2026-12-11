# It Works on My Machine: One Line Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/adhiejoey/makefun-works-on-my-machine-20261211/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/adhiejoey/makefun-works-on-my-machine-20261211/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for the [make.fun bounty "It Works on My Machine: One Line Excuse"](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) ($2, top 3).

## The line

> "It works on my machine — the one still on Node 18 with the March .env and a 2 a.m. deploy nobody documented; staging died at 9:03 while the CFO watched."

152 characters, one line. The excuse after "it works on my machine": the exact thing that differed (Node 18, the March .env, the undocumented 2 a.m. deploy), the exact hour it broke (9:03), the exact person watching (the CFO).

## Why this line

Four candidates were drafted and counted; this one won because it stacks three concrete differences (runtime version, stale env file, undocumented deploy) into one scene and lands the twist in the last words — staging dying at 9:03 while the CFO watched. A generic "blame the cache" joke says nothing; a timestamp plus a named witness makes the failure feel real, and every developer has said this sentence after a green local test.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (UTF-8, no trailing newline) and prints it once to stdout. Python 3.13 standard library only.
