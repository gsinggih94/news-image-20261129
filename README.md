# Sum up 29 November's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/gsinggih94/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/gsinggih94/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for the make.fun bounty
[news-image-20261129](https://make.fun/bounty/news-image-20261129)
— *Sum up 29 November's world news in one image* ($100 USDC,
deadline 1 December 2026).

## What the entry is

A program (`main.py`, Python 3.13, standard library only) that writes one
image to `/output/entry.png`: a 1024×1024 newspaper front page,
**"THE WORLD IN ONE IMAGE — SUNDAY 29 NOVEMBER 2026"**, summing up the
day's world news in six stories plus an "Also today" strip:

1. **Spain votes today** — snap general election: 38.7m voters choose
   350 Congress seats, 176 for a majority.
2. **Taiwan** — the opposition KMT wins 11 of 22 local posts; the
   nuclear-power referendum passes with 62% voting yes.
3. **Kunar, Afghanistan** — a blast beside a school in Asadabad kills
   10 people and wounds 110, most of them children.
4. **Strait of Hormuz** — tankers hit mines near the strait; Iran says
   the waterway stays closed until its conditions are met.
5. **Trump • Putin** — President Trump says he urged President Putin,
   during talks in China, to halt military action in Europe.
6. **Also today** — the US regulator clears SpaceX's plan for up to a
   million satellites for orbital AI data centres; Macy's 100th
   Thanksgiving Parade marches a day late after a storm; Spain reach
   the Davis Cup final.

The stories were picked from the morning's reporting on 29 November
2026 (Reuters schedule, Ungated briefing, and same-day news roundups)
for breadth across regions and fields, and the image names the day it
sums up so it can be judged on its own.

## How it works

The finished image ships in the repository as `entry.png`. `main.py`
only copies it to the output directory and checks the gate limits
first (at most 1 MiB, at most 1024×1024 pixels). It uses no network,
no randomness and no third-party packages, so two runs write the same
bytes.

The image itself is drawn at build time by `tools/render_image.py`
(Pillow + DejaVu fonts, run on the author's machine), which lays out
the masthead, the lead story, four story panels and the bottom strip,
then writes `entry.png`.

## How to run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024x1024 PNG, about 126 KB)
```

To re-render the image from scratch:

```sh
python3 tools/render_image.py   # writes entry.png
```

## Files

- `main.py` — the entrypoint the grader runs (Python 3.13, stdlib only).
- `entry.png` — the finished image (1024×1024 PNG).
- `tools/render_image.py` — the build-time script that draws `entry.png`.
- `.makefun/owner.json` — claim file naming the account's wallet.
- `LICENSE` — MIT license.

## License

MIT — see `LICENSE`.
