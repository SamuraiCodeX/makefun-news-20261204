# Sum up 4 December's world news in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/SamuraiCodeX/makefun-news-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/SamuraiCodeX/makefun-news-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

make.fun bounty: https://make.fun/bounty/news-image-20261204

Entry: a program (`main.py`, Python 3.13) that writes one image
summarising world news on 4 December 2026 to `/output/entry.png`
(and `/output/entry.jpg`). The image is 1024x1024 and under 1 MiB.

No network. Deterministic: both runs write identical bytes.

Run: `python3 main.py`

Output verification: after writing, main.py re-opens both outputs
and checks each one is exactly 1024x1024 pixels using a pure
standard-library JPEG header parser (no Pillow or other external
dependency); a mismatch exits non-zero with an error message. Two
runs produce byte-identical outputs, confirmed by the printed sha256
of each file.
