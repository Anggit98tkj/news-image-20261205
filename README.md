# The World in One Day — Saturday 5 December 2026

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Anggit98tkj/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Anggit98tkj/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

A one-page newspaper front page summing up the world news of
**Saturday 5 December 2026**, drawn deterministically in code.

[news-image-20261205 on make.fun](https://make.fun/bounty/news-image-20261205)

## The day's stories

1. **US F-16 goes down near the Strait of Hormuz; pilot rescued** — a United
   States fighter jet went down near Iran and its pilot was rescued with the
   help of a drone boat.
2. **China's Tianwen-2 probe collects its first asteroid samples** — samples
   taken from the near-Earth asteroid Kamo'oalewa, due back on Earth in 2027.
3. **Nvidia misses its SEC filing deadline amid an inquiry** — the chip maker
   cited material weaknesses in its controls; US stocks fell.
4. **Russian strikes kill at least 12 in Ukraine** — missiles and drones hit
   Kyiv and a dam across the Dnipro river.
5. **Gambia votes as Barrow seeks a third term** — voters went to the polls
   after protests over a lack of jobs.
6. **Also today** — John Bolton sentenced to six months in prison; Mike Waltz
   named White House press secretary; Bitcoin falls 13.8% to $41,399;
   England, Ireland and Iceland reach the 2027 Women's World Cup.

## How it works

`draw.py` draws the 1024x1024 front page with Pillow (fixed palette, fixed
geometry, fixed fonts, no network, no randomness) and writes `entry.png`.
`main.py` copies `entry.png` to the output directory the grader provides
(`MAKEFUN_OUTPUT_DIR`, default `/output`), so both runs write identical bytes.
Run `draw.py` once to regenerate the image after any edit; `main.py` never
redraws, it only copies the committed image.

Run it:

```
python3 draw.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Verify determinism:

```
MAKEFUN_OUTPUT_DIR=/tmp/a python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/b python3 main.py
sha256sum /tmp/a/entry.png /tmp/b/entry.png
```

## License

MIT. See [LICENSE](LICENSE).
