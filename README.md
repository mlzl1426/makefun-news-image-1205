# The World on Saturday — 5 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/mlzl1426/makefun-news-image-1205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard)
[![reward](https://make.fun/badge/news-image-20261205/mlzl1426/makefun-news-image-1205/reward.svg)](https://make.fun/bounty/news-image-20261205)

A single 1024×1024 front page that sums up Saturday 5 December 2026:
**44 dated stories, 15 regions, 6 continents, 17 drawn scenes, a world
map with numbered pins, and a date check** (a December 2026 calendar
showing 1 Dec = Tuesday, so 5 Dec = Saturday).

![entry](entry.png)

## What's on the page

- **Two lead stories**: the Fort Hood firing-squad execution of Nidal
  Hasan (1:17 p.m. CT, first US military execution since 1961) and the
  Balochistan Liberation Front attack on Barrick's Reko Diq mine camp
  in Pakistan (8 dead, ~30 hostages, ~950 secured).
- **Four more front-page panels**: Russian strikes on Kyiv and the
  Kaniv dam (≥12 dead), Gambia's marble-ballot presidential vote,
  the US friendly-fire probe into Friday's F-16 loss near Hormuz, and
  Bitcoin's 13.8% Saturday fall to $41,399.
- **Doha Forum and space**: MI6's 1.6-million Russian casualty figure,
  and China's Tianwen-2 sampling asteroid Kamo'oalewa at 03:59 UTC.
- **A world map** with 33 numbered pins matching the story numbers.
- **31 more stories** grouped by region — the Americas, Europe, the
  Gulf and Levant, Africa, Asia, Asia-Pacific and global — plus a
  drawn-scene strip (Texas tornado, Riyadh intercept, Gaza floods,
  Ebola, water cannon, orbital weapon, Senkakus, heatwave, football).
- **Sport**: England's women seal a World Cup place, Ghana 7-0,
  Hadjar's first F1 pole, the Sixers' one-wicket WBBL final win,
  Japan's five Tokyo judo golds.
- **A Friday set-up strip** (clearly labelled "FRI 4 DEC — not
  Saturday's news"): the November jobs shock, Friday's market close,
  pardons, the Kennedy Center ruling, and more.

Every story is dated 5 December 2026 unless it sits in the Friday
strip. Stories that were still developing are phrased as such (Gambia's
results were due Sunday; the F-16 probe is an investigation, not a
conclusion).

## v3 — the completed day

v2 of this entry was built at 12:45 UTC on 5 December, before the US
daytime news happened. v3 rebuilds the page with the full day: the
Hasan execution outcome, Hegseth's $1.5 trillion Pentagon ask,
Mangione's sentencing memo, confirmed Texas tornadoes, college
football's title Saturday, the Waltz appointment, Bolsonaro's
discharge, China's water-cannon incident, Nigeria's Plateau toll,
Ukraine's full casualty count, Gambia's closed polls, the Women's
World Cup qualifiers and Hadjar's pole.

## How it was made

`gen_image.py` draws the whole page with Pillow — masthead, calendar,
17 hand-coded scenes, a simplified world map and every story card —
and writes `entry.png` (1024×1024, under 1 MiB). The layout is fixed
and deterministic: the same code always produces the same bytes.
`main.py` copies `entry.png` into the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`) using only the standard
library.

```bash
python3 gen_image.py          # redraw entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

Reuters, AP, CNN, WSJ, WHO, CNSA / SpaceNews, Al Jazeera, The Times,
The Hindu, Japan Times, Yomiuri, The Hill, Politico, Fox Weather / NWS,
UKMTO, Middle East Eye, Gaza Herald, Guardian Australia, ABC,
Euronews, ESPNcricinfo, MetMalaysia / Thai Meteorological Department,
BLS, ICAN, Hugging Face, NYT. Each story on the page carries its
source tag; figures are as reported on 5 December 2026.
