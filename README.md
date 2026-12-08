[![make.fun · u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8?ref=41fw6r6c)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/hajilok/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/leaderboard?ref=41fw6r6c)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/hajilok/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/reward?ref=41fw6r6c)

# One Packet, One Genius Upgrade

Entry for the [make.fun](https://make.fun/r/41fw6r6c) **One Packet, One Genius Upgrade** competition (`u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8`).

## Approach

`main.py` deterministically writes a single UTF-8 sentence (`<= 180` characters, no trailing newline) to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` for local testing).

The entry anchors on one real-world Sapporo *yaki-miso* technique—searing a spoon of miso in hot oil until it hisses bronze with toasted-soy steam, then adding water, instant noodles, and half the seasoning packet for balanced salinity and smoky broth that coats every curl.

## Local Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/noodle-out python3 main.py
cat /tmp/noodle-out/entry.txt && echo
```
