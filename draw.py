#!/usr/bin/env python3
"""Render the full-day front page for Friday 27 November 2026.

A dense one-image newspaper summary of the day's world news, drawn
with Pillow from the story list baked into this file. Standard library
plus Pillow only, no network, no randomness: running it twice writes
byte-identical PNGs. The rebuild covers the whole day, including the
afternoon and evening developments the morning floor entry missed.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
FONTS = "/usr/share/fonts/truetype/dejavu"
HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "entry.png")

PAPER = (253, 252, 247)
INK = (17, 17, 17)
CRIMSON = (163, 18, 18)
DEEPBLUE = (18, 58, 92)
MUTED = (90, 88, 82)
CREAMBOX = (244, 238, 224)
LINECOL = (40, 40, 40)

LEADS = [
    ("155 DRONES HIT UKRAINE",
     "Russia fires 155 drones overnight, 83 of them jet-powered Shaheds; "
     "defences down 110, strikes hit 27 sites, and Estonia scrambles "
     "NATO jets."),
    ("EU SUMMIT ENDS IN DEADLOCK",
     "Leaders leave Brussels after 12 hours with no deal on the 2028-34 "
     "budget or a \u20ac45bn loan for Kyiv; 24 states back the loan, "
     "three hold out."),
    ("TANKERS HIT IN HORMUZ",
     "Iran's Guards say two tankers struck mines near Oman's Khasab port, "
     "one a supertanker carrying 2m barrels; Brent crude nears $97."),
]

SECTIONS = [
    ("EUROPE & UKRAINE", [
        ("155 drones hit Ukraine overnight",
         "Russia launches 155 drones, 83 of them jet Shaheds; 110 downed, "
         "strikes at 27 sites, power out in six regions."),
        ("Estonia scrambles NATO jets",
         "Tallinn issues an air-threat warning over possible drone "
         "activity as Russian drones hammer Ukraine."),
        ("Ukraine downs jet drone with laser",
         "Kyiv says it used a laser to bring down a Russian jet-powered "
         "attack drone for the first time."),
        ("Kyiv hits Russian refineries",
         "Ukrainian drones strike a pipeline hub, a refinery and a power "
         "plant; Russian refining hits a 20-year low."),
        ("EU summit ends with no budget deal",
         "Leaders fail to agree the 2028-34 budget; Costa's compromise "
         "trims \u20ac204bn, leaving about \u20ac1.78tn on the table."),
        ("ECB picks de Cos as next chief",
         "Spain's Hern\u00e1ndez de Cos will succeed Lagarde; hawkish "
         "minutes point to a December hike from 2.5%."),
        ("UK writes to 100,000 reservists",
         "Britain contacts strategic reservists for the first time since "
         "the Cold War; ministers call it a precaution."),
        ("Spain votes on Sunday",
         "S\u00e1nchez and Feij\u00f3o hold final rallies; polls put the PP "
         "near 31%, Vox near 18%, the Socialists near 30%."),
    ]),
    ("MIDDLE EAST", [
        ("Hamas chief's son survives strike",
         "Dawn Gaza City strike wounds Izzeldeen al-Hayya, 29, and his "
         "family; Hamas calls it an assassination attempt."),
        ("At least four killed in Gaza",
         "Israeli attacks across the Strip kill four on Friday as the "
         "year-old ceasefire frays further."),
        ("Two tankers hit mines in Hormuz",
         "IRGC says vessels struck mines near Khasab; one carried more "
         "than 2m barrels of crude."),
        ("Houthis hit Saudi refineries",
         "Strikes on Ras Tanura and Jazan kill one Nepalese worker and "
         "halt part of Jazan's operations."),
        ("US disables ship off Iran",
         "US military stops another vessel breaching its blockade of "
         "Iranian ports."),
        ("Kuwait summons Iran's envoy",
         "Row deepens over a drone attack that killed two Italian "
         "technicians; Tehran denies a role."),
        ("Trump claims \u2018victory in hand\u2019",
         "President rejects Netanyahu's push for strikes on Iran over "
         "chemical-weapons claims."),
    ]),
]

SECTIONS += [
    ("ASIA-PACIFIC", [
        ("China patrols around Taiwan",
         "30 aircraft and warships circle the island on the eve of local "
         "elections; 26 cross the median line."),
        ("Taiwan votes on Saturday",
         "19.65m voters choose mayors and councillors; the Taipei race "
         "pits Puma Shen against Chiang Wan-an."),
        ("China drills Taiwan landing",
         "Weeks-long Fujian exercise links civilian ships into a floating "
         "bridge, satellite images show."),
        ("Bangkok depot blast hurts nine",
         "Explosion and fire at a Bangchak oil facility injure at least "
         "nine, three critically; residents evacuated."),
        ("Karachi collapse toll reaches eight",
         "Four more bodies pulled from the six-storey building; about 10 "
         "people still trapped."),
        ("New Zealand parliament deadlocked",
         "Final count leaves Luxon's coalition one seat short on 65 of "
         "130; the Opportunity Party decides."),
        ("Australia signs Solomons treaty",
         "Canberra inks a security pact with the Solomon Islands."),
        ("Indonesia mine flood toll hits 13",
         "Thirteen dead, 13 missing after rain floods an illegal gold "
         "mine."),
    ]),
    ("AMERICAS", [
        ("Thanksgiving storm cuts power",
         "More than 800,000 lose power on the East Coast as the "
         "nor'easter brings gusts near 60 mph."),
        ("Macy's parade moves to Saturday",
         "The 100th parade is postponed for the first time ever; it steps "
         "off Saturday at 8:30 a.m."),
        ("US approves $622m F-16 deal",
         "Washington greenlights sustainment for Ukraine's F-16s, funded "
         "by four European allies."),
        ("Tariff backlash grows",
         "China and the EU hit back at Trump's new duties on 14 partners; "
         "trade chiefs meet in Vietnam."),
        ("Judge blocks birthright order",
         "A second judge halts Trump's order curtailing birthright "
         "citizenship."),
        ("Trump questions GDP figures",
         "President calls for a probe after the growth estimate is revised "
         "up to 4.3%."),
        ("Nine measles deaths in the US",
         "CDC reports nine measles-related deaths in 2026."),
        ("Black Friday test for retailers",
         "Shops chase $1tn of holiday spending as tight budgets meet "
         "AI-savvy shoppers."),
    ]),
    ("AFRICA", [
        ("Congo Ebola passes 12,000 cases",
         "12,021 infections and 5,904 deaths across eight provinces; "
         "fighting in Ituri forces responders out."),
        ("UN warns of 16 hunger hotspots",
         "Hunger set to worsen in six months; Sudan, South Sudan, "
         "Somalia, N. Nigeria and Yemen worst hit."),
        ("Kiir lifts South Sudan emergency",
         "State of emergency ends in four states ahead of February 2027 "
         "elections."),
        ("Guinea-Bissau vote put off to 2028",
         "Military junta extends its rule by two years, delaying "
         "elections."),
        ("383,000 flee Sudan's Kordofan",
         "IOM counts the displaced in a year of war in the region."),
        ("Congo suspends cobalt exports",
         "Kinshasa halts shipments of the battery metal."),
        ("Egypt arrests Cairo tanker driver",
         "A 21-year-old is detained over the crash and fire that killed "
         "31."),
        ("Haiti health crisis deepens",
         "WHO says 4.9m people need health aid as gang violence displaces "
         "1.5m and blocks clinics."),
    ]),
]

SECTIONS += [
    ("ECONOMY & MARKETS", [
        ("Brent nears $97 a barrel",
         "First weekly gain in four weeks as Hormuz and Saudi attacks lift "
         "prices; OPEC+ meets Sunday."),
        ("Norse Atlantic goes bust",
         "Norwegian unit files for bankruptcy and cancels all flights; 12 "
         "Dreamliners repossessed as fuel costs soar."),
        ("SAP weighs 10,000 job cuts",
         "AI restructuring would cut about 9% of staff; the final number "
         "is not yet set."),
        ("ECB signals December hike",
         "Minutes show most policymakers back a rise from the 2.5% deposit "
         "rate; markets price it at 94%."),
        ("China factory profits jump 20%",
         "October industrial profits rise 20.1%, the strongest in five "
         "months."),
        ("Gold near 15-month low",
         "Gold steadies near $3,566 an ounce as copper rallies 6.5% to "
         "$12,600 a tonne."),
    ]),
    ("SCIENCE, TECH & SPORT", [
        ("FIFA hit by cyberattack",
         "Criminal hackers access personal and business data; LaLiga was "
         "hit days earlier."),
        ("Gukesh draws Sindarov again",
         "Third straight draw in Geneva leaves the world title match level "
         "at 1.5-1.5; Friday is a rest day."),
        ("Brar debuts in Christchurch Test",
         "India's Gurnoor Brar makes his Test debut as Gill bowls first "
         "against New Zealand."),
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
    "Brazil's Lula picks Bradesco chief Trabuco as his next finance minister.",
    "Myanmar's junta refuses to carry out ICJ measures over the Rohingya genocide case.",
    "North Korean troops crossed the inter-Korean border about 40 times in two months.",
    "Bangladesh loses $254m of garment orders in a fortnight as wage unrest spreads.",
]

DAYLINE = [
    ("OVERNIGHT", "Russia fires 155 drones at Ukraine; 110 downed; Kyiv hits Russian refineries."),
    ("EARLY", "Dawn Gaza strike targets Hamas chief's son; China sends 30 aircraft around Taiwan."),
    ("MORNING", "EU summit ends in deadlock; New Zealand count deadlocks parliament."),
    ("MIDDAY", "UN warns hunger will worsen in 16 hotspots; Bangkok depot blast hurts nine."),
    ("AFTERNOON", "Brent nears $97; SAP weighs 10,000 cuts; Norse Atlantic files for bankruptcy."),
    ("EVENING", "US disables a ship off Iran; Thanksgiving storm leaves 800,000+ without power."),
]

N_SECTION = sum(len(items) for _, items in SECTIONS)
N_TOTAL = N_SECTION + len(BRIEFS)


def load_font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def wrap_text(canvas, text, fnt, width):
    """Greedy word wrap; returns the lines that fit inside width."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if canvas.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def paint_masthead(canvas):
    big = load_font("DejaVuSerif-Bold.ttf", 62)
    canvas.text((PAGE_W // 2, 6), "WORLD NEWS", font=big, fill=INK,
                anchor="ma")
    canvas.rectangle([28, 82, PAGE_W - 28, 84], fill=LINECOL)
    strap = load_font("DejaVuSans-Bold.ttf", 15)
    canvas.text((PAGE_W // 2, 90),
                "FRIDAY 27 NOVEMBER 2026  |  ONE DAY, EVERY REGION  |  "
                "%d STORIES" % N_TOTAL,
                font=strap, fill=CRIMSON, anchor="ma")
    canvas.rectangle([28, 112, PAGE_W - 28, 114], fill=LINECOL)


def paint_leads(canvas, top):
    """Three lead stories in cream boxes across the page."""
    gap, edge = 12, 28
    box_w = (PAGE_W - 2 * edge - 2 * gap) // 3
    head_f = load_font("DejaVuSans-Bold.ttf", 14)
    body_f = load_font("DejaVuSans.ttf", 10)
    tall = 0
    for head, body in LEADS:
        need = 6
        need += len(wrap_text(canvas, head, head_f, box_w - 16)) * 16
        need += len(wrap_text(canvas, body, body_f, box_w - 16)) * 14
        need += 6
        tall = max(tall, need)
    for i, (head, body) in enumerate(LEADS):
        x = edge + i * (box_w + gap)
        canvas.rectangle([x, top, x + box_w, top + tall], fill=CREAMBOX,
                         outline=LINECOL, width=1)
        cy = top + 6
        for line in wrap_text(canvas, head, head_f, box_w - 16):
            canvas.text((x + 8, cy), line, font=head_f, fill=CRIMSON)
            cy += 16
        for line in wrap_text(canvas, body, body_f, box_w - 16):
            canvas.text((x + 8, cy), line, font=body_f, fill=INK)
            cy += 14
    return top + tall + 8


def measure_section(canvas, items, width, head_f, head_step,
                    body_f, body_step):
    total = 20
    for head, body in items:
        total += len(wrap_text(canvas, head, head_f, width)) * head_step
        total += len(wrap_text(canvas, body, body_f, width)) * body_step
        total += 2
    return total


def paint_section(canvas, x, top, width, name, items, head_f, head_step,
                  body_f, body_step, bar_f):
    canvas.rectangle([x, top, x + width, top + 17], fill=DEEPBLUE)
    canvas.text((x + 6, top + 2), name, font=bar_f, fill=(255, 255, 255))
    cy = top + 21
    for head, body in items:
        for line in wrap_text(canvas, head, head_f, width):
            canvas.text((x, cy), line, font=head_f, fill=INK)
            cy += head_step
        for line in wrap_text(canvas, body, body_f, width):
            canvas.text((x, cy), line, font=body_f, fill=INK)
            cy += body_step
        cy += 2
    return cy


def paint_columns(canvas, top, floor_y):
    edge, gap = 28, 14
    col_w = (PAGE_W - 2 * edge - 2 * gap) // 3
    bar_f = load_font("DejaVuSans-Bold.ttf", 12)
    stacks = [[SECTIONS[0], SECTIONS[4]],
              [SECTIONS[1], SECTIONS[2]],
              [SECTIONS[3], SECTIONS[5], SECTIONS[6]]]
    for size in (9.5, 9.0, 8.5, 8.0):
        head_f = load_font("DejaVuSans-Bold.ttf", 10)
        body_f = load_font("DejaVuSans.ttf", size)
        needed = []
        for stack in stacks:
            tall = sum(measure_section(canvas, items, col_w, head_f, 11,
                                       body_f, size + 1.5) + 4
                       for _, items in stack)
            needed.append(tall)
        if max(needed) <= floor_y - top:
            break
    else:
        raise SystemExit("columns do not fit even at 8pt body: %s" % needed)
    for ci, stack in enumerate(stacks):
        x = edge + ci * (col_w + gap)
        cy = top
        for name, items in stack:
            cy = paint_section(canvas, x, cy, col_w, name, items,
                               head_f, 11, body_f, size + 1.5, bar_f)
            cy += 4
    return floor_y


def paint_briefs(canvas, top):
    head_f = load_font("DejaVuSans-Bold.ttf", 12)
    body_f = load_font("DejaVuSans.ttf", 9.5)
    canvas.rectangle([28, top, PAGE_W - 28, top + 2], fill=LINECOL)
    cy = top + 6
    canvas.text((28, cy), "ALSO IN BRIEF", font=head_f, fill=CRIMSON)
    cy += 17
    joined = "  \u2022  ".join(BRIEFS)
    for line in wrap_text(canvas, joined, body_f, PAGE_W - 56):
        canvas.text((28, cy), line, font=body_f, fill=INK)
        cy += 12
    return cy + 6


def paint_dayline(canvas, top):
    head_f = load_font("DejaVuSans-Bold.ttf", 12)
    body_f = load_font("DejaVuSans.ttf", 9)
    canvas.rectangle([28, top, PAGE_W - 28, top + 20], fill=CREAMBOX,
                     outline=LINECOL)
    canvas.text((36, top + 3), "THE DAY IN UTC", font=head_f, fill=CRIMSON)
    cy = top + 24
    joined = "  |  ".join("%s  %s" % (tag, text) for tag, text in DAYLINE)
    for line in wrap_text(canvas, joined, body_f, PAGE_W - 56):
        canvas.text((28, cy), line, font=body_f, fill=INK)
        cy += 12
    return cy


def paint_footer(canvas, top):
    fnt = load_font("DejaVuSans.ttf", 9)
    canvas.text((PAGE_W // 2, top),
                "All events happened, or were first reported, on 27 November "
                "2026. Sources: Reuters, BBC, AP, AFP, Al Jazeera, NYT.",
                font=fnt, fill=MUTED, anchor="ma")


def main():
    sheet = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    canvas = ImageDraw.Draw(sheet)
    paint_masthead(canvas)
    y = paint_leads(canvas, 122)
    paint_columns(canvas, y, 830)
    y = paint_briefs(canvas, 836)
    y = paint_dayline(canvas, y + 4)
    if y > 1004:
        raise SystemExit("dayline ends at y=%d, past the footer" % y)
    paint_footer(canvas, 1008)
    sheet.save(TARGET, format="PNG", optimize=True)
    size = os.path.getsize(TARGET)
    print("wrote %s (%d bytes, %d stories: %d section + %d brief)"
          % (TARGET, size, N_TOTAL, N_SECTION, len(BRIEFS)))
    if size > 1048576:
        raise SystemExit("entry.png over 1 MiB: %d bytes" % size)


if __name__ == "__main__":
    main()
