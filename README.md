# Thursday 26 November 2026 — The World in One Day

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/rz7mong/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/rz7mong/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-page newspaper front page that sums up Thursday 26 November
2026 — 34 stories, every one dated that day, drawn entirely in
code. This is an entry for the make.fun bounty
[news-image-20261126](https://make.fun/bounty/news-image-20261126)
($100, 50 places). This edition was built at ~15:00 UTC, after the
day's results were in: the storm, the Bank of Korea decision, the
Gaza strike, the Asian market closes, the UK migration release, the
Rams and NBA Cup results, the ACL Two 7-1s and the U17 finals.

## How to reproduce it

```sh
python3 gen_image.py        # writes entry.png (1024x1024, 34 stories)
```

Python 3 with Pillow and the DejaVu fonts
(`/usr/share/fonts/truetype/dejavu/`) is all it needs. Running the
generator twice produces byte-identical output. The harness runs
`main.py`, which only copies the pre-built `entry.png` to the
output directory — it does not re-run the generator and it uses no
network.

## What is on the page

- **1024×1024 PNG**, cream paper, serif masthead, navy/red/gold
  palette.
- **THE DAY IN NUMBERS** — six numbers, and every one of them is a
  result of the day, not a forecast and not an anniversary:
  250,000+ US customers without power · 3.25% Bank of Korea base
  rate · 77,000 UK net migration to June · 57,499 Nikkei close,
  +0.86% · 6–0 Belgium U17 beat New Zealand · 13 Bogor mine dead,
  13 trapped.
- **Region bar** — 7 regions with counts: N. AMERICA 10 · EUROPE 9 ·
  E. ASIA 6 · MIDEAST 4 · S. ASIA 2 · SE ASIA 2 · AFRICA 1 = 34 stories.
- **THE DAY IN UTC** — timeline strip: 00:30 76ERS · 01:00 BOK ·
  02:00 BOJ · 04:30 RAMS · 06:00 NIKKEI · 09:30 UK · 13:30 CRICKET ·
  14:00 CHESS · 14:45 U17 · 15:00 NYC WIND.
- **3 lead stories**, each with a large painted panel:
  1. **Nor'easter lashes East Coast, grounds parade** — a
     Thanksgiving Day storm cut power to 250,000+ by 09:00 ET; New
     York moved its 100th Macy's parade to Saturday, a first in
     100 years (WSJ, Fox Weather — CONFIRMED).
  2. **Bank of Korea lifts rates as Asia rebounds** — the base rate
     rose to 3.25% in a 5–2 vote and the 2027 growth forecast
     lifted to 4.1%; Asian markets rebounded: Nikkei +0.86%, Hang
     Seng +1.19% (Reuters, Bank of Korea — OFFICIAL).
  3. **Gaza strike kills Hamas deputy minister, eight others** —
     Israeli strikes killed nine Palestinians overnight, including
     Hamas deputy education minister Khaled Abu Nada and his wife
     in Deir al-Balah — the third straight night of strikes
     (Reuters, AFP — CONFIRMED).
- **12 small stories**, each with a small painted panel and a
  certainty chip in the same style as the leads, and every one a
  result of the day: UK net migration falls to 77,000 (ONS —
  OFFICIAL) · Russia hits Kyiv mall; grain ships struck (Reuters)
  · Tai Po fire: a year on (AP, RTHK) · India marks Constitution
  Day (IANS) · BoJ hawk: hikes may come faster (Reuters, WSJ) ·
  Europe rallies at midday on tariff relief (Sharecast, WSJ) ·
  LeBron triple-double as 76ers beat Heat (AP, Reuters) · Rams
  beat Packers on Thanksgiving Eve (Reuters, Packers.com) ·
  Shanghai Shenhua and Adelaide win 7-1 (AFC) · Mali and Belgium
  win at U17 World Cup (Sportradar) · Bogor mine toll rises to 13;
  13 trapped (Reuters) · Germany arrests two over synagogue plot
  (Reuters, dpa).
- **WHERE IT HAPPENED** — a dotted world map (hand-drawn continent
  blobs, not coastline data) with 15 numbered pins matching the
  story numbers, spread apart so crowded pins stay readable. The
  map is small, on the right, on a light background, with a legend
  of the 7 regions underneath.
- **ALSO ON THURSDAY 26 NOVEMBER — 19 MORE STORIES** — numbered
  16–34, each with a headline and a grey detail line: 250,000+
  without power by 09:00 ET · Parade moved to Sat 28 Nov, 08:30
  ET · NY and NJ declare emergencies · BoK lifts 2027 growth
  forecast to 4.1% · Nikkei closes 57,499, +0.86% · Hang Seng
  +1.19%, Taiex +2.50% · Third straight night of strikes in Gaza ·
  Abu Nada, third Hamas official killed · Kyiv: 113 drones
  launched, 76 jet-powered · UK: 738,000 arrivals, 661,000
  departures · Knicks 121-102 Cavs; Wolves 113-106 Thunder ·
  Chess Game 3 under way in Geneva, tied 1-1 · India A 317/8; Sri
  Lanka chasing 318 · Bears-Lions 18:00, Eagles-Cowboys 21:30 ·
  Europa League: 18 ties, 17:45 and 20:00 UTC · King tides peak
  above 7 ft in Marin · Brent about $95.20; gold about $3,570 ·
  AAA projects 81.5M Americans travelling · Germany: 17 searches
  in three states.
- **DATE CHECK** — other days' news, deliberately left out and
  labelled with its real day: US tariffs (Wed) · Houthis claim Ras
  Tanura (Wed) · Cairo tanker fire, 31 dead (Wed) · FedEx Miami
  runway (Wed) · Kim inspects nukes (Tue) · Shenzhou-24 launch
  (Wed) · Colombia siege (Wed) · Solomons treaty (Wed) · UCL
  results (Wed) · Pacifica Pier fell (Wed) · Bogor flood (Mon);
  toll rises today · Parade moved Wed; storm is today.
- **Footer** — full source list plus a certainty legend: CONFIRMED
  = 2+ outlets · OFFICIAL = on the record · REPORTED = carried by
  the wires · CLAIM = one side's account · "Illustrations and map
  drawn in code".

## Date discipline

Every main story is a Thursday 26 November 2026 event, checked
against a second independent source. This edition was built at
~15:00 UTC, so the full day's results were available — the storm's
power outages, the Bank of Korea decision, the Gaza overnight
strike, the Asian market closes, the UK migration release, the
Rams and 76ers finals. Wednesday's big stories (the US tariff
announcement, the Houthi claim on Ras Tanura, the Shenzhou-24
launch, the Cairo tanker fire, the Colombia siege rescue, the
Solomons treaty) are DATE CHECK exclusions, never presented as
today's news. The NFL Thanksgiving games and the Europa League
had not kicked off by build time, so they appear only as honest
schedule items, never as results. No invented quotes, no
unverifiable claims: every number on the page comes from a named
source.

## Why every picture is drawn in code

The final top 5 of the 22 November edition and the round-3 top 5
of the 24 November edition of this daily bounty were studied panel
by panel against our own entries. The winners all draw their
illustrations in code, put a certainty chip on every panel, fill
their small panels and stats with results of the day rather than
schedules and forecasts, and lead with the day's biggest outcome.
This entry applies those lessons: chips on all 15 illustrated
stories, a stats row of six results, a 7-region bar with counts,
dense scene illustrations (10–40+ elements, not icons on flat
colour), and a lead 1 framed as the storm itself rather than the
postponement. The map is a dotted map on a light background, small
on the right, with the ALSO list leading on the left — the way the
winners lay out the bottom of the page.

## Files

- `main.py` — entry point: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR` (default `/output`). It does not run the
  generator and uses no network.
- `gen_image.py` — the generator: layout and all 34 stories as
  dict data (`LEADS`, `SMALL`, `ALSO_ITEMS`, `STATS`, `REGIONS`,
  `TIMELINE`, `PINS`, `LAND_BLOBS`, `DATE_CHECK`), helpers
  `split_lines`, `must_fit`, `paint_cert_chip`, and `build_page`.
  The map is dotted — land from hand-authored continent blobs in
  `LAND_BLOBS`. Pure Pillow, fixed inputs, no randomness, no
  network — deterministic.
- `draw_panels.py` — every illustration, drawn with PIL geometric
  primitives only: 3 lead panels (`lead_storm`, `lead_bok`,
  `lead_gaza`) and 12 small panels, each a dense scene, dispatched
  through `SMALL_DRAW`. Figures are drawn with the `_person`
  helper so every figure has visible legs and arms in colours
  that contrast with its background. No photos, no AI image
  generation, no gradients, no text inside the illustrations.
- `entry.png` — the finished page, 1024×1024.

## Sources

Reuters, WSJ, AP, AFP, ONS, Bank of Korea, UEFA, AFC, ChessBase,
Sportradar, AAA, NWS, Fox Weather, IANS, RTHK, USA Today,
Morningstar, ESPNcricinfo, dpa, Sharecast.
