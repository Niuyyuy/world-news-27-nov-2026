# World News — 27 November 2026

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounties/news-image-20261127)
[![repo](https://img.shields.io/badge/github-Niuyyuy%2Fworld--news--27--nov--2026-black)](https://github.com/Niuyyuy/world-news-27-nov-2026)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Niuyyuy/world-news-27-nov-2026/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Niuyyuy/world-news-27-nov-2026/reward.svg)](https://make.fun/bounty/news-image-20261127)

One dense front page that packs the whole of Friday 27 November 2026
into a single 1024×1024 image: **62 items** — 50 stories grouped into
seven sections plus twelve extra briefs — each one checked against a
source dated that day. This is the full-day rebuild: it re-verifies the
morning floor entry, fixes four errors in it, and adds the afternoon
and evening developments the morning build could not see.

## What happened on 27 November

The day opened with Russia firing 155 drones at Ukraine overnight —
83 of them jet-powered Shaheds — while Kyiv said it had shot down one
with a laser for the first time and Estonia scrambled NATO jets. In
Brussels, EU leaders ended a 12-hour summit with no deal on the
2028–34 budget or a €45bn loan for Ukraine, pushing both to a
17–18 December summit; the ECB named Spain's Hernández de Cos as its
next president. In the Gulf, Iran's Guards said two tankers struck
mines in the Strait of Hormuz, Houthi strikes hit two Saudi refineries,
and Brent crude neared $97.

In Gaza, an Israeli dawn strike targeted the Hamas chief's last
surviving son, who lived, while at least four Palestinians were killed
across the Strip. China sent 30 aircraft around Taiwan on the eve of
its local elections. A Thanksgiving nor'easter left more than 800,000
Americans without power and pushed the 100th Macy's parade to Saturday,
the first postponement in its history. Norse Atlantic filed for
bankruptcy as Iran-war fuel costs crushed airlines, SAP weighed 10,000
job cuts, and the UN warned hunger will worsen in 16 hotspots while
Congo's Ebola outbreak passed 12,000 cases.

## The 62 items at a glance

| Section | Stories |
| --- | ---: |
| Europe & Ukraine | 8 |
| Middle East | 7 |
| Asia-Pacific | 8 |
| Americas | 8 |
| Africa | 8 |
| Economy & Markets | 6 |
| Science, Tech & Sport | 5 |
| Also in brief | 12 |
| **Total** | **62** |

## What changed since the floor entry

Four errors in the morning build were fixed: the EU budget figure
(the Commission proposed nearly €2tn, not €1.6tn), the storm outage
count (over 800,000, not 900,000), the SAP item (the company is
weighing cuts of at least 10,000 jobs, not cutting them outright),
and the Gaza strike wording (several wounded, no deaths). New
late-day stories added: Estonia scrambling NATO jets, Ukraine's first
laser shoot-down of a jet drone, Kyiv's strikes on Russian refineries,
the ECB naming de Cos, the Bangkok oil depot blast, Norse Atlantic's
bankruptcy, the US approving a $622m F-16 sustainment deal for
Ukraine, Brazil picking a new finance minister, Myanmar refusing ICJ
measures, and North Korean border crossings. The Nvidia-chip item was
dropped: its reporting predates 27 November.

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
