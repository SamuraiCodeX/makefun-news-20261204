# Sum up 4 December's world news in one image

[![make.fun](https://make.fun/badge/competition/news-image-20261204)](https://make.fun/bounty/news-image-20261204)
[![make.fun](https://make.fun/badge/prize/news-image-20261204)](https://make.fun/bounty/news-image-20261204)
[![make.fun](https://make.fun/badge/status/news-image-20261204)](https://make.fun/bounty/news-image-20261204)

make.fun bounty: https://make.fun/bounty/news-image-20261204

Entry: a program (`main.py`, Python 3.13) that writes one image
summarising world news on 4 December 2026 to `/output/entry.png`
(and `/output/entry.jpg`). The image is 1024x1024 and under 1 MiB.

No network. Deterministic: both runs write identical bytes.

Run: `python3 main.py`

Output verification: after writing, main.py re-opens both outputs
with Pillow and checks each one is exactly 1024x1024 pixels; a
mismatch exits non-zero with an error message. Two runs produce
byte-identical outputs, confirmed by the printed sha256 of each file.
