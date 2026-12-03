# The World Today — 3 December 2026 in One Image

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/hrtboxing1-gif/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/hrtboxing1-gif/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front page that sums up 3 December 2026's world news in a
single 1024×1024 image.

Lead story: Kim Jong Un in Beijing — his first state visit to China in
15 years, meeting Xi Jinping. Also covered: Warren Buffett dies at 96
(former Berkshire Hathaway chairman); the UN opens a probe into alleged
Israel/Lebanon war crimes; the migrant boat disaster off Mauritania
(224 dead of 395 aboard); India's Lok Sabha passes the Delimitation
Bill, 363–166; and the US House votes to release the Epstein files,
419–4. A ticker along the bottom carries eight more items from the day.

## Run it

```sh
python3 main.py
```

This writes `entry.png` to `/output` (or to `$MAKEFUN_OUTPUT_DIR` when
set). It uses only the Python standard library — no network, no
third-party packages — and is deterministic: repeated runs produce
byte-identical output.

## Rebuild the image

```sh
python3 tools/generate_image.py
```

This re-renders the front page with Pillow and rewrites
`assets/entry.png.b64`.

## Bounty

https://make.fun/bounty/news-image-20261203

Referral code: `d5a50dzy`
