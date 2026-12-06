# The World on Saturday — 5 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/mlzl1426/makefun-news-image-1205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard)
[![reward](https://make.fun/badge/news-image-20261205/mlzl1426/makefun-news-image-1205/reward.svg)](https://make.fun/bounty/news-image-20261205)

A single 1024×1024 front page that sums up Saturday 5 December 2026:
**32 dated stories, 6 continents, 12 drawn scenes, a world map with
numbered pins, and a date check** (a December 2026 calendar showing
1 Dec = Tuesday, so 5 Dec = Saturday).

![entry](entry.png)

## What's on the page

- **Two lead stories**: the Fort Hood firing-squad execution of Nidal
  Hasan (1:17 p.m. CT, first US military execution since 1961) and the
  Balochistan Liberation Front attack on Barrick's Reko Diq mine camp
  in Pakistan (8 dead, ~30 hostages, ~950 secured).
- **Three more front-page panels**: Russian strikes on Kyiv and the
  Kaniv dam (at least 12 dead), Gambia's marble-ballot presidential
  vote, and Bitcoin's 13.8% Saturday fall to $41,399.
- **Doha Forum and space**: MI6's 1.6-million Russian casualty figure,
  and China's Tianwen-2 sampling asteroid Kamo'oalewa at 03:59 UTC.
- **Five pictured stories**: the US friendly-fire probe into Friday's
  F-16 loss, Texas tornadoes, Gaza's flooded tents, Congo's Ebola
  toll (6,209 dead), and the South China Sea water-cannon standoff.
- **A world map** with 32 numbered pins matching the story numbers.
- **Fifteen more stories** across the Americas, Europe, the Gulf and
  Levant, Africa, Asia and Asia-Pacific — Hegseth's $1.5 trillion
  Pentagon ask, Mangione's sentencing memo, college football's title
  Saturday, Bolsonaro's discharge, marches in Rome, Nigeria's Plateau
  toll, Sudan's aid-site strike, India's green-ammonia approval,
  Myanmar's airstrikes, Malaysia's floods, Japan's detained reporter
  and Sydney's heatwave.
- **Sport**: England's women seal a World Cup place, Ghana 7-0,
  Hadjar's first F1 pole, the Sixers' one-wicket WBBL win, and
  Japan's five Tokyo judo golds.

Every story is dated 5 December 2026 and carries its source tag.
Stories still developing are phrased as such (Gambia's results were
due Sunday; the F-16 probe is an investigation, not a conclusion).

## v4 — readability rebuild

v3 of this entry packed 44 stories and 17 scenes onto the page and
scored below v2: density had crushed legibility. v4 cuts to the 32
strongest stories, sets headlines at 20px and up with body text a
judge can read at thumbnail size, and draws 12 larger scenes instead
of 17 small ones. The masthead, world map and date check stay.

## How it was made

The page is drawn with Pillow (masthead, calendar, 12 hand-coded
scenes, a simplified world map and every story card) and written to
`entry.png` (1024×1024, under 1 MiB). `main.ts` copies `entry.png`
into the output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`)
using only the Node standard library, byte for byte on every run.

```bash
MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Sources

Reuters, AP, CNN, WSJ, WHO, CNSA / SpaceNews, Al Jazeera, The Times,
Japan Times, Fox Weather / NWS, UKMTO, Middle East Eye, ABC
Australia, ESPNcricinfo, MetMalaysia. Figures are as reported on
5 December 2026.
