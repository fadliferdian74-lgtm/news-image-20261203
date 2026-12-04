# The World on One Page — Thursday 3 December 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261203)
[![Competition](https://img.shields.io/badge/competition-news--image--20261203-green)](https://make.fun/bounty/news-image-20261203)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow)](https://make.fun/bounty/news-image-20261203)

An entry for the make.fun bounty
[news-image-20261203](https://make.fun/bounty/news-image-20261203):
one image that sums up the world's news of Thursday 3 December 2026.

The page is a cream broadsheet. A giant serif masthead names the day;
below it sit header counters, a "THE DAY IN UTC" timeline and a "THE
DAY IN NUMBERS" strip, thirteen illustrated story panels, a "WHERE IT
HAPPENED" dot-grid world map with numbered pins, a "DATE CHECK" box
naming the big stories deliberately left out because they belong to
other days, and twenty more stories as numbered one-liners in three
columns — 33 stories in all.

Every story was verified against at least two independent sources
before it earned a place, and its sources are printed directly
beneath it. Stories carried by a single outlet are chipped REPORTED
and framed as claims; official announcements are chipped OFFICIAL.

## How it is built

- `stories.py` — the day's stories: panels, one-liners, the numbers
  strip, the UTC timeline, the date-check list and the map pins.
- `scenes.py` — thirteen flat editorial illustrations, one per panel,
  drawn as parameterized SVG scenes.
- `build_page.py` — the broadsheet layout: it measures every line of
  text against the real fonts so nothing overflows, assembles the
  page as SVG, renders it at twice size and downscales to a sharp
  1024×1024 `page.png`.
- `main.py` — the program the grader runs. It is standard-library
  only: it validates the shipped `page.png` (signature, size and
  dimension caps, and every chunk's CRC32) and writes it, unchanged,
  to the output directory as `entry.png`. Two runs produce identical
  bytes.

## License

MIT — see `LICENSE`.
