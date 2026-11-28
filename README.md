# World News — 27 November 2026

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounties/news-image-20261127)
[![repo](https://img.shields.io/badge/github-Niuyyuy%2Fworld--news--27--nov--2026-black)](https://github.com/Niuyyuy/world-news-27-nov-2026)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Niuyyuy/world-news-27-nov-2026/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Niuyyuy/world-news-27-nov-2026/reward.svg)](https://make.fun/bounty/news-image-20261127)

One dense front page that packs the whole of Friday 27 November 2026
into a single 1024×1024 image: **59 items** — 51 stories grouped into
seven sections plus eight extra briefs — each one checked against a
source dated that day. This is the morning floor entry; a rebuild from
the full day follows in the evening.

## What happened on 27 November

The day opened with Russia firing 155 drones at Ukraine overnight —
110 shot down, strikes at 27 sites — as Kyiv warned of another mass
attack on its energy grid. In Brussels, EU leaders ended a 12-hour
summit with no deal on the 2028–34 budget or a €45bn loan for Ukraine,
pushing both to December. In the Gulf, Iran's Revolutionary Guards said
two tankers struck mines in the Strait of Hormuz, and the US disabled a
ship breaching its blockade of Iranian ports, sending Brent crude
toward $97.

In Gaza, an Israeli dawn strike targeted the Hamas chief's last
surviving son, who lived, while four Palestinians were killed across
the Strip. China sent 30 aircraft around Taiwan on the eve of its
local elections, and satellite images showed it rehearsing a Taiwan
landing with civilian ships linked into a floating bridge. A
Thanksgiving nor'easter left more than 900,000 Americans without power
and pushed the 100th Macy's parade to Saturday, the first postponement
in its history. The UN warned hunger will worsen in 16 hotspots, and
Congo's Ebola outbreak passed 12,000 cases.

## The 59 items at a glance

| Section | Stories |
| --- | ---: |
| Europe & Ukraine | 9 |
| Middle East | 8 |
| Asia-Pacific | 8 |
| Americas | 9 |
| Africa | 7 |
| Economy & Markets | 5 |
| Science, Tech & Sport | 5 |
| Also in brief | 8 |
| **Total** | **59** |

## How the image is made

`draw.py` draws the front page with Pillow from the story list fixed
in that file — local DejaVu fonts, no network, no randomness — and
writes `entry.png` (1024×1024, under 1 MiB). It measures every column
before drawing and steps the body type down a half point at a time
until all three columns fit, so two runs write byte-identical output.
`main.py` copies the reviewed `entry.png` into `MAKEFUN_OUTPUT_DIR`
(falling back to `/output`) after checking it is a 1024×1024 PNG
under 1 MiB, and verifies the copy by SHA-256; `main.py --verify`
re-checks a published copy against the reviewed image without
rewriting it.

## Sources

Every story was verified against a source dated 27 November 2026:
Reuters, BBC, AP, AFP, Al Jazeera, The New York Times, UPI, and
regional outlets. All events happened, or were first reported, on
27 November 2026 in some time zone.
