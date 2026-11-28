#!/usr/bin/env python3
"""Draw the front page for Friday 27 November 2026.

Builds a dense one-page newspaper summary of the day's world news and
writes it to entry.png (1024x1024, under 1 MiB). Pure standard library
plus Pillow, no network, no randomness: two runs write identical bytes.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (253, 252, 247)
INK = (17, 17, 17)
RED = (163, 18, 18)
NAVY = (18, 58, 92)
GREY = (90, 88, 82)
CREAM = (244, 238, 224)
RULE = (40, 40, 40)

TOP_STORIES = [
    ("155 DRONES HIT UKRAINE",
     "Russia fires 155 drones overnight; air defences down 110, but "
     "strikes hit 27 sites and one man is killed in Zaporizhzhia."),
    ("EU SUMMIT FAILS ON UKRAINE LOAN",
     "Leaders end a 12-hour Brussels summit with no deal on the 2028-34 "
     "budget or a \u20ac45bn loan for Kyiv; talks move to December."),
    ("TANKERS HIT IN HORMUZ",
     "Iran's Guards say two tankers struck mines near Oman's Khasab port; "
     "Brent crude nears $97 as supply fears grow."),
]

SECTIONS = [
    ("EUROPE & UKRAINE", [
        ("155 drones hit Ukraine overnight",
         "Russia launches 155 drones; 110 downed, strikes at 27 sites, "
         "one killed in Zaporizhzhia."),
        ("Zelensky warns of new mass strike",
         "Kyiv says Russia is readying another mass attack on energy, "
         "logistics and services."),
        ("EU summit ends with no budget deal",
         "Leaders fail to agree the \u20ac1.6tn 2028-34 budget; 24 states "
         "back the \u20ac45bn Ukraine loan."),
        ("Spain votes on Sunday",
         "S\u00e1nchez and Feij\u00f3o hold final rallies; polls point to a "
         "right-wing win, Vox as kingmaker."),
        ("UK calls up 100,000 reservists",
         "Britain tells reservists to prepare for war; the MoD cannot "
         "contact 45,000 of them."),
        ("Tube strike hits London again",
         "Drivers walk out for a second day in eight planned winter "
         "strike days."),
        ("Germany passes record 2027 budget",
         "Bundestag approves \u20ac210bn of borrowing, the largest in the "
         "country's history."),
        ("UK publishes EU reset deal texts",
         "Pact covers food standards, linked carbon trading and youth "
         "mobility."),
        ("North Korea halts arms for Russia",
         "Kyiv intelligence says Pyongyang paused military aid, "
         "including KN-23 missiles."),
    ]),
    ("MIDDLE EAST", [
        ("Hamas chief's son survives strike",
         "Dawn Gaza City strike wounds six; Hamas says Izzeldeen "
         "al-Hayya lived."),
        ("Four killed in Gaza on Friday",
         "Israeli attacks across the Strip kill four, Wafa reports, as "
         "the ceasefire frays."),
        ("Israel says six militants killed",
         "IDF says six killed in Gaza over the past week, three tied to "
         "the 7 Oct attack."),
        ("Two tankers hit mines in Hormuz",
         "IRGC says vessels struck mines near Khasab; navy chief claims "
         "two retaken."),
        ("US disables ship off Iran",
         "US military stops another vessel breaching its blockade of "
         "Iranian ports."),
        ("Kuwait summons Iran's envoy",
         "Row deepens over a drone attack that killed two Italian "
         "technicians; Tehran denies a role."),
        ("Trump: \u2018victory in hand\u2019 on Iran",
         "President rejects Netanyahu's push for strikes on Iran over "
         "chemical weapons claims."),
        ("Erdogan ratifies Mecca defence pact",
         "Turkey approves the joint defence deal with Pakistan and "
         "Saudi Arabia."),
    ]),
    ("ASIA-PACIFIC", [
        ("China patrols around Taiwan",
         "30 aircraft and warships circle the island on the eve of local "
         "elections; 26 cross the median line."),
        ("China drills Taiwan landing",
         "Weeks-long Fujian exercise links civilian ships into a "
         "floating bridge, satellite images show."),
        ("China protests to Japan",
         "Beijing lodges a formal protest over Japanese vessels near "
         "the Diaoyu islands."),
        ("Karachi collapse toll rises to eight",
         "Four more bodies pulled from the six-storey building; about "
         "10 still trapped."),
        ("New Zealand parliament deadlocked",
         "Final count leaves Luxon's coalition on 65 of 130 seats; the "
         "Opportunity Party decides."),
        ("Australia signs Solomons treaty",
         "Canberra inks a security pact with the Solomon Islands."),
        ("India clears women's quota bills",
         "Cabinet approves women's reservation and delimitation bills."),
        ("Indonesia mine flood toll hits 13",
         "Thirteen dead, 13 missing after rain floods an illegal gold "
         "mine."),
    ]),
]

SECTIONS += [
    ("AMERICAS", [
        ("Thanksgiving storm cuts power",
         "More than 900,000 lose power on the East Coast; surges top "
         "Sandy's in places."),
        ("Macy's parade moves to Saturday",
         "The 100th parade is postponed for the first time ever as "
         "60 mph gusts hit New York."),
        ("Tariff backlash grows",
         "China and the EU hit back at Trump's new duties on 14 "
         "partners; trade chiefs meet in Vietnam."),
        ("Judge blocks birthright order",
         "A second judge halts Trump's order curtailing birthright "
         "citizenship."),
        ("US closes Nvidia chip loophole",
         "Washington bars Chinese firms from reaching Nvidia chips via "
         "other Asian states."),
        ("Trump questions GDP figures",
         "President calls for a probe after the growth estimate is "
         "revised up to 4.3%."),
        ("Nine measles deaths in the US",
         "CDC reports nine measles-related deaths in 2026."),
        ("Black Friday test for retailers",
         "Shops chase $1tn of holiday spending as tight budgets meet "
         "AI-savvy shoppers."),
        ("Venezuela may ease opposition curbs",
         "Caracas weighs removing restrictions on opposition "
         "politicians."),
    ]),
    ("AFRICA", [
        ("Congo Ebola passes 12,000 cases",
         "12,021 infections and 5,904 deaths; fighting in Ituri forces "
         "responders out."),
        ("UN warns of 16 hunger hotspots",
         "Hunger set to worsen in six months; Sudan, South Sudan, "
         "Somalia, N. Nigeria and Yemen worst hit."),
        ("Kiir lifts South Sudan emergency",
         "State of emergency ends in four states ahead of February "
         "2027 elections."),
        ("Guinea-Bissau vote put off to 2028",
         "Military junta extends its rule by two years, delaying "
         "elections."),
        ("383,000 flee Sudan's Kordofan",
         "IOM counts the displaced in a year of war in the region."),
        ("Congo suspends cobalt exports",
         "Kinshasa halts shipments of the battery metal."),
        ("Egypt arrests Cairo tanker driver",
         "A 21-year-old is detained over the crash and fire that "
         "killed 31."),
    ]),
    ("ECONOMY & MARKETS", [
        ("Brent nears $97 a barrel",
         "First weekly gain in four weeks as Hormuz and Saudi attacks "
         "lift prices; OPEC+ meets Sunday."),
        ("SAP to cut 10,000 jobs",
         "German software giant restructures for the AI era."),
        ("ECB signals December hike",
         "Minutes show most policymakers back a rise from the 2.5% "
         "deposit rate."),
        ("China factory profits jump 20%",
         "October industrial profits rise 20.1%, the strongest in five "
         "months."),
        ("Gold near 15-month low",
         "Gold steadies near $3,566 an ounce as copper rallies 6.5% to "
         "$12,600 a tonne."),
    ]),
    ("SCIENCE, TECH & SPORT", [
        ("FIFA hit by cyberattack",
         "Criminal hackers access personal and business data; LaLiga "
         "was hit days earlier."),
        ("Gukesh draws Sindarov again",
         "Third straight draw in Geneva leaves the world title match "
         "level at 1.5-1.5."),
        ("Brar debuts in Christchurch Test",
         "India's Gurnoor Brar makes his Test debut as Gill bowls "
         "first against New Zealand."),
        ("Hongten wins Asian breaking title",
         "B-Boy Hongten, 41, sweeps the world No. 2 3-0 in Hong Kong."),
        ("India pitches for 2036 Olympics",
         "India presents its hosting vision to the IOC's Future Host "
         "Commission."),
    ]),
]

BRIEFS = [
    "UK benefits site hit by \u2018live\u2019 cyber incident; DWP online services down.",
    "Serbia sets its presidential election for 27 December.",
    "Spain sends troops to El Hierro as migration arrivals surge.",
    "Costa Rica rejects the UN rapporteur on the Palestinian territories.",
    "Black Sea shipping disruption lifts European wheat to a 30-day high.",
    "Haredi protesters block the Tel Aviv airport highway over the draft.",
    "New Delhi wins hosting of the 2028 Thomas and Uber Cup badminton finals.",
    "Decathlon France confirms a customer data breach.",
]

TIMELINE = [
    ("OVERNIGHT", "Russia fires 155 drones at Ukraine; 110 downed."),
    ("EARLY", "China sends 30 aircraft around Taiwan; dawn Gaza strike targets Hamas chief's son."),
    ("MORNING", "EU summit ends with no budget deal; New Zealand count deadlocks parliament."),
    ("MIDDAY", "UN warns hunger will worsen in 16 hotspots; Karachi toll reaches eight."),
    ("AFTERNOON", "Brent nears $97; SAP cuts 10,000 jobs; Spain holds final rallies."),
    ("EVENING", "US disables a ship off Iran; Thanksgiving storm leaves 900,000 without power."),
]

TOTAL_STORIES = sum(len(items) for _, items in SECTIONS) + len(BRIEFS)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_masthead(draw):
    title = font("DejaVuSerif-Bold.ttf", 62)
    draw.text((W // 2, 6), "WORLD NEWS", font=title, fill=INK,
              anchor="ma")
    draw.rectangle([28, 82, W - 28, 84], fill=RULE)
    sub = font("DejaVuSans-Bold.ttf", 15)
    draw.text((W // 2, 90),
              "FRIDAY 27 NOVEMBER 2026  |  ONE DAY, EVERY REGION  |  "
              "%d STORIES" % TOTAL_STORIES,
              font=sub, fill=RED, anchor="ma")
    draw.rectangle([28, 112, W - 28, 114], fill=RULE)


def draw_top(draw, y):
    """Three lead stories in cream boxes across the page."""
    gap, margin = 12, 28
    bw = (W - 2 * margin - 2 * gap) // 3
    head = font("DejaVuSans-Bold.ttf", 14)
    body = font("DejaVuSans.ttf", 10)
    box_h = 0
    for h, b in TOP_STORIES:
        hlines = wrap(draw, h, head, bw - 16)
        blines = wrap(draw, b, body, bw - 16)
        box_h = max(box_h, 6 + len(hlines) * 16 + len(blines) * 14 + 6)
    for i, (h, b) in enumerate(TOP_STORIES):
        x = margin + i * (bw + gap)
        draw.rectangle([x, y, x + bw, y + box_h], fill=CREAM,
                       outline=RULE, width=1)
        hy = y + 6
        for line in wrap(draw, h, head, bw - 16):
            draw.text((x + 8, hy), line, font=head, fill=RED)
            hy += 16
        for line in wrap(draw, b, body, bw - 16):
            draw.text((x + 8, hy), line, font=body, fill=INK)
            hy += 14
    return y + box_h + 8


def section_height(draw, items, width, head_f, head_lead,
                   body_f, body_lead):
    h = 22
    for headline, body in items:
        h += len(wrap(draw, headline, head_f, width)) * head_lead
        h += len(wrap(draw, body, body_f, width)) * body_lead
        h += 2
    return h


def draw_section(draw, x, y, width, name, items, head_f, head_lead,
                 body_f, body_lead, bar_f):
    draw.rectangle([x, y, x + width, y + 19], fill=NAVY)
    draw.text((x + 6, y + 3), name, font=bar_f, fill=(255, 255, 255))
    y += 23
    for headline, body in items:
        for line in wrap(draw, headline, head_f, width):
            draw.text((x, y), line, font=head_f, fill=INK)
            y += head_lead
        for line in wrap(draw, body, body_f, width):
            draw.text((x, y), line, font=body_f, fill=INK)
            y += body_lead
        y += 2
    return y


def draw_columns(draw, y, bottom):
    margin, gap = 28, 14
    cw = (W - 2 * margin - 2 * gap) // 3
    bar_f = font("DejaVuSans-Bold.ttf", 12)
    columns = [[SECTIONS[0], SECTIONS[1]],
               [SECTIONS[2], SECTIONS[4]],
               [SECTIONS[3], SECTIONS[5], SECTIONS[6]]]
    for body_size in (9.5, 9.0, 8.5, 8.0):
        head_f = font("DejaVuSans-Bold.ttf", 10)
        body_f = font("DejaVuSans.ttf", body_size)
        need = []
        for secs in columns:
            total = sum(section_height(draw, items, cw, head_f, 12,
                                       body_f, body_size + 2) + 5
                        for _, items in secs)
            need.append(total)
        if max(need) <= bottom - y:
            break
    else:
        raise SystemExit("columns do not fit even at 8pt body: %s" % need)
    for ci, secs in enumerate(columns):
        x = margin + ci * (cw + gap)
        cy = y
        for name, items in secs:
            cy = draw_section(draw, x, cy, cw, name, items,
                              head_f, 12, body_f, body_size + 2, bar_f)
            cy += 5
    return bottom


def draw_briefs(draw, y):
    head_f = font("DejaVuSans-Bold.ttf", 12)
    body_f = font("DejaVuSans.ttf", 9.5)
    draw.rectangle([28, y, W - 28, y + 2], fill=RULE)
    y += 6
    draw.text((28, y), "ALSO IN BRIEF", font=head_f, fill=RED)
    y += 17
    joined = "  \u2022  ".join(BRIEFS)
    lines = wrap(draw, joined, body_f, W - 56)
    for line in lines:
        draw.text((28, y), line, font=body_f, fill=INK)
        y += 12
    return y + 6


def draw_timeline(draw, y):
    head_f = font("DejaVuSans-Bold.ttf", 12)
    body_f = font("DejaVuSans.ttf", 9)
    draw.rectangle([28, y, W - 28, y + 20], fill=CREAM, outline=RULE)
    draw.text((36, y + 3), "THE DAY IN UTC", font=head_f, fill=RED)
    y += 24
    parts = []
    for label, text in TIMELINE:
        parts.append("%s  %s" % (label, text))
    joined = "  |  ".join(parts)
    for line in wrap(draw, joined, body_f, W - 56):
        draw.text((28, y), line, font=body_f, fill=INK)
        y += 12
    return y


def draw_footer(draw, y):
    fnt = font("DejaVuSans.ttf", 9)
    draw.text((W // 2, y),
              "All events happened, or were first reported, on 27 November "
              "2026. Sources: Reuters, BBC, AP, AFP, Al Jazeera, NYT.",
              font=fnt, fill=GREY, anchor="ma")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    y = draw_top(draw, 122)
    draw_columns(draw, y, 830)
    y = draw_briefs(draw, 836)
    y = draw_timeline(draw, y + 4)
    if y > 1004:
        raise SystemExit("timeline ends at y=%d, past the footer" % y)
    draw_footer(draw, 1008)
    img.save(OUT, format="PNG", optimize=True)
    size = os.path.getsize(OUT)
    print("wrote %s (%d bytes, %d stories)" % (OUT, size, TOTAL_STORIES))
    if size > 1048576:
        raise SystemExit("entry.png over 1 MiB: %d bytes" % size)


if __name__ == "__main__":
    main()
