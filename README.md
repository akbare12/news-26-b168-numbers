# THE WORLD IN ONE PAGE — 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b168-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b168-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

**Thursday 26 November 2026 — 50 stories, 10 regions, one page.**

## Top stories

1. **Macy's 100th Thanksgiving Parade postponed** — the first weather delay in the parade's history, as a major East Coast storm brings 60 mph gusts. Rescheduled Sat 28 Nov, 08:30 ET.
2. **IRGC: 2 tankers hit mines in the Strait of Hormuz** — Iran's Revolutionary Guards claim two tankers exploded and burned after hitting sea mines; one supertanker carried over 2M barrels of crude. Claim unverified.
3. **Trump tariffs: markets rebound** — European and Asian markets recover as the new tariff salvo looks milder than feared: no stacking on July tariffs.

Plus 10 cards (Gaza, Kyiv, Bogor, Netanyahu, North Korea, SpaceX, UK migration, Russia budget, Bangkok depot, Germany plot), a world map with 11 pins, a DATE CHECK strip listing 7 stories deliberately excluded as not-26-Nov, and 37 more stories in ALSO — 50 stories in total.

## How it is built

- `gen.py` renders `entry.png` (1024×1024) at build time with Pillow, with built-in asserts: exactly 37 ALSO items, exactly the 7 DATE CHECK items, 10–12 map pins on land (pixel-checked), pin spacing, no text/art overlap, all text inside its box.
- `main.py` is standard-library only: it copies `entry.png` to `MAKEFUN_OUTPUT_DIR`.

Sources: Reuters / AP / BBC / CNN / Xinhua / NPR.

## Verification

- `entry.png` SHA-256: `6164fe7c1ff987a0c22a0a224fe3820bed73411e68c147b23956268d1dd69395`
- `entry.png` size: 175,732 bytes (1024×1024 RGB)
