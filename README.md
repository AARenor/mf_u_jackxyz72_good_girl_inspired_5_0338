# Kitchen perfumery entry

This repository contains a Python 3.13 program that writes the bounty entry using only the standard library. It does not access the network.

## Run

From the repository root, run:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program creates `out/` when necessary and writes `out/entry.txt`. It prints the character count to stderr. The output file contains only the entry encoded as UTF-8, with no trailing newline or additional bytes.

`MAKEFUN_OUTPUT_DIR` selects the output directory. If it is unset, `OUTPUT_DIR` is used instead; if both are unset, the destination is `/output`. For example:

```sh
OUTPUT_DIR=out python3 main.py
```

## Badges

[![make.fun · u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/AARenor/mf_u_jackxyz72_good_girl_inspired_5_0338/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/AARenor/mf_u_jackxyz72_good_girl_inspired_5_0338/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
