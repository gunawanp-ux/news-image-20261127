"""Draw the 27 November 2026 front page: 45 stories, one 1024x1024 PNG.

Layout (top to bottom): masthead with the date, two lead stories with
drawn illustrations, three top stories with small icons, 40 numbered
briefs in three columns, and a closing markets bar. Everything is drawn
with Pillow primitives — no photos, no downloaded art.

Run:  python3 generate_image.py   # writes entry.png next to this file
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 22
INK = (18, 18, 18)
PAPER = (250, 246, 236)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
GREY = (90, 90, 90)
RULE = (150, 140, 120)
LIGHT = (232, 226, 210)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines fitting width."""
    lines, cur = [], ""
    for word in text.split():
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


def para(draw, x, y, width, text, fnt, fill=INK, leading=4, max_lines=None):
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def headline(draw, x, y, width, text, fnt, fill=INK, leading=2, max_lines=3):
    return para(draw, x, y, width, text, fnt, fill, leading, max_lines)


# ---------------------------------------------------------------- icons
def icon_storm(d, x, y, s):
    """Rain cloud with lightning bolt."""
    d.ellipse([x, y + s * 0.25, x + s * 0.55, y + s * 0.65], fill=(70, 90, 120))
    d.ellipse([x + s * 0.35, y + s * 0.10, x + s * 0.95, y + s * 0.60], fill=(70, 90, 120))
    d.ellipse([x + s * 0.15, y + s * 0.35, x + s * 0.80, y + s * 0.70], fill=(90, 110, 140))
    for i, rx in enumerate((0.20, 0.50, 0.80)):
        d.line([x + s * rx, y + s * 0.78, x + s * rx, y + s * 0.95],
               fill=(60, 120, 200), width=3)


def icon_mic(d, x, y, s):
    """Broadcast microphone."""
    d.rounded_rectangle([x + s * 0.35, y, x + s * 0.65, y + s * 0.55],
                        radius=int(s * 0.08), fill=(60, 60, 60))
    for i in range(3):
        yy = y + s * (0.12 + i * 0.14)
        d.line([x + s * 0.38, yy, x + s * 0.62, yy], fill=(200, 200, 200), width=2)
    d.arc([x + s * 0.15, y + s * 0.35, x + s * 0.85, y + s * 0.85],
          0, 180, fill=(60, 60, 60), width=4)
    d.line([x + s * 0.5, y + s * 0.72, x + s * 0.5, y + s * 0.95],
           fill=(60, 60, 60), width=4)
    d.line([x + s * 0.35, y + s * 0.95, x + s * 0.65, y + s * 0.95],
           fill=(60, 60, 60), width=4)


def icon_missile(d, x, y, s):
    """Missile arcing up with flame."""
    d.polygon([(x + s * 0.55, y), (x + s * 0.75, y + s * 0.30),
               (x + s * 0.60, y + s * 0.65), (x + s * 0.45, y + s * 0.65),
               (x + s * 0.35, y + s * 0.30)], fill=(120, 120, 130))
    d.polygon([(x + s * 0.35, y + s * 0.30), (x + s * 0.15, y + s * 0.55),
               (x + s * 0.38, y + s * 0.45)], fill=(178, 34, 34))
    d.polygon([(x + s * 0.75, y + s * 0.30), (x + s * 0.95, y + s * 0.55),
               (x + s * 0.70, y + s * 0.45)], fill=(178, 34, 34))
    d.polygon([(x + s * 0.50, y + s * 0.65), (x + s * 0.38, y + s * 0.95),
               (x + s * 0.62, y + s * 0.95)], fill=(240, 140, 30))
    d.polygon([(x + s * 0.50, y + s * 0.65), (x + s * 0.44, y + s * 0.85),
               (x + s * 0.56, y + s * 0.85)], fill=(250, 220, 60))


def icon_atom(d, x, y, s):
    """Atom: nucleus with three orbits."""
    cx, cy, r = x + s * 0.5, y + s * 0.5, s * 0.38
    d.ellipse([cx - r, cy - r * 0.38, cx + r, cy + r * 0.38],
              outline=(28, 68, 128), width=3)
    d.ellipse([cx - r * 0.38, cy - r, cx + r * 0.38, cy + r],
              outline=(28, 68, 128), width=3)
    d.ellipse([cx - s * 0.09, cy - s * 0.09, cx + s * 0.09, cy + s * 0.09],
              fill=(178, 34, 34))


def icon_flags(d, x, y, s):
    """Two small flags: US stripes and Russian tricolour."""
    d.rectangle([x, y, x + s * 0.48, y + s * 0.62], outline=INK, width=2)
    for i in range(4):
        d.rectangle([x, y + s * i * 0.155, x + s * 0.48, y + s * (i + 0.5) * 0.155],
                    fill=(178, 34, 34))
    d.rectangle([x, y, x + s * 0.22, y + s * 0.28], fill=(28, 68, 128))
    bx = x + s * 0.52
    for i, col in enumerate(((255, 255, 255), (0, 60, 160), (200, 30, 30))):
        d.rectangle([bx, y + s * i * 0.21, bx + s * 0.48, y + s * (i + 1) * 0.21],
                    fill=col, outline=INK, width=1)


def icon_chip(d, x, y, s):
    """AI chip."""
    d.rounded_rectangle([x + s * 0.2, y + s * 0.2, x + s * 0.8, y + s * 0.8],
                        radius=int(s * 0.06), fill=(28, 68, 128))
    d.rectangle([x + s * 0.38, y + s * 0.38, x + s * 0.62, y + s * 0.62],
                fill=(240, 200, 40))
    for i in range(3):
        off = s * (0.28 + i * 0.22)
        d.line([x + off, y, x + off, y + s * 0.2], fill=INK, width=3)
        d.line([x + off, y + s * 0.8, x + off, y + s], fill=INK, width=3)
        d.line([x, y + off, x + s * 0.2, y + off], fill=INK, width=3)
        d.line([x + s * 0.8, y + off, x + s, y + off], fill=INK, width=3)


def icon_ball(d, x, y, s):
    """American football."""
    d.ellipse([x, y + s * 0.2, x + s, y + s * 0.8], fill=(140, 70, 30))
    d.line([x + s * 0.3, y + s * 0.5, x + s * 0.7, y + s * 0.5],
           fill=(255, 255, 255), width=3)
    for i in range(3):
        xx = x + s * (0.38 + i * 0.12)
        d.line([xx, y + s * 0.42, xx, y + s * 0.58], fill=(255, 255, 255), width=2)


def icon_bat(d, x, y, s):
    """Cricket bat and ball."""
    d.polygon([(x + s * 0.30, y + s * 0.05), (x + s * 0.55, y + s * 0.05),
               (x + s * 0.60, y + s * 0.55), (x + s * 0.45, y + s * 0.95),
               (x + s * 0.25, y + s * 0.95), (x + s * 0.18, y + s * 0.55)],
              fill=(190, 150, 90), outline=INK)
    d.ellipse([x + s * 0.65, y + s * 0.70, x + s * 0.90, y + s * 0.95],
              fill=(178, 34, 34))


def icon_flame(d, x, y, s):
    """Flame."""
    d.polygon([(x + s * 0.5, y), (x + s * 0.85, y + s * 0.45),
               (x + s * 0.80, y + s * 0.80), (x + s * 0.5, y + s * 1.0),
               (x + s * 0.20, y + s * 0.80), (x + s * 0.15, y + s * 0.45)],
              fill=(240, 120, 20))
    d.polygon([(x + s * 0.5, y + s * 0.35), (x + s * 0.70, y + s * 0.60),
               (x + s * 0.62, y + s * 0.85), (x + s * 0.38, y + s * 0.85),
               (x + s * 0.30, y + s * 0.60)], fill=(250, 210, 40))


def icon_ship(d, x, y, s):
    """Tanker ship on waves."""
    d.polygon([(x + s * 0.1, y + s * 0.55), (x + s * 0.9, y + s * 0.55),
               (x + s * 0.8, y + s * 0.75), (x + s * 0.2, y + s * 0.75)],
              fill=(60, 60, 70))
    d.rectangle([x + s * 0.35, y + s * 0.30, x + s * 0.55, y + s * 0.55],
                fill=(178, 34, 34))
    d.line([x + s * 0.45, y + s * 0.05, x + s * 0.45, y + s * 0.30],
           fill=INK, width=3)
    for wy in (0.82, 0.92):
        d.arc([x, y + s * wy, x + s * 0.5, y + s * (wy + 0.12)], 0, 180,
              fill=(40, 100, 180), width=3)
        d.arc([x + s * 0.5, y + s * wy, x + s, y + s * (wy + 0.12)], 0, 180,
              fill=(40, 100, 180), width=3)


def icon_gavel(d, x, y, s):
    """Judge's gavel."""
    d.line([x + s * 0.15, y + s * 0.75, x + s * 0.85, y + s * 0.25],
           fill=(120, 80, 40), width=int(s * 0.10))
    d.rounded_rectangle([x + s * 0.55, y + s * 0.05, x + s * 0.95, y + s * 0.35],
                        radius=int(s * 0.06), fill=(90, 60, 30))
    d.rounded_rectangle([x + s * 0.05, y + s * 0.80, x + s * 0.55, y + s * 0.95],
                        radius=int(s * 0.05), fill=(150, 110, 60))


def icon_chart(d, x, y, s):
    """Falling chart with arrow."""
    d.line([x, y + s * 0.85, x + s, y + s * 0.85], fill=INK, width=3)
    d.line([x, y + s * 0.85, x, y + s * 0.1], fill=INK, width=3)
    pts = [(x + s * 0.05, y + s * 0.25), (x + s * 0.30, y + s * 0.45),
           (x + s * 0.55, y + s * 0.35), (x + s * 0.80, y + s * 0.70),
           (x + s * 0.97, y + s * 0.60)]
    d.line(pts, fill=(178, 34, 34), width=4, joint="curve")
    d.polygon([(x + s * 0.97, y + s * 0.60), (x + s * 0.82, y + s * 0.55),
               (x + s * 0.88, y + s * 0.78)], fill=(178, 34, 34))


def icon_satellite(d, x, y, s):
    """Satellite with panels."""
    d.rectangle([x + s * 0.38, y + s * 0.38, x + s * 0.62, y + s * 0.62],
                fill=(200, 200, 210), outline=INK)
    d.polygon([(x + s * 0.05, y + s * 0.30), (x + s * 0.38, y + s * 0.45),
               (x + s * 0.38, y + s * 0.60), (x + s * 0.05, y + s * 0.45)],
              fill=(28, 68, 128))
    d.polygon([(x + s * 0.62, y + s * 0.40), (x + s * 0.95, y + s * 0.25),
               (x + s * 0.95, y + s * 0.40), (x + s * 0.62, y + s * 0.55)],
              fill=(28, 68, 128))
    d.line([x + s * 0.5, y + s * 0.38, x + s * 0.5, y + s * 0.12],
           fill=INK, width=3)
    d.ellipse([x + s * 0.44, y + s * 0.02, x + s * 0.56, y + s * 0.14],
              fill=(240, 200, 40))

# ---------------------------------------------------------------- stories
LEAD1_HEAD = "Zelensky: US too focused on Middle East — and not pushing Russia hard enough"
LEAD1_BODY = ("Ukraine's president tells the BBC the US must press Moscow harder, "
              "and questions the 'strange' Trump–Putin friendship. Kyiv says Russia "
              "is preparing a mass attack on Ukraine's energy grid.")

LEAD2_HEAD = "Thanksgiving storm floods America: 1m homes dark, flights grounded"
LEAD2_BODY = ("Severe rain, wind and floods hit both US coasts on the Thanksgiving "
              "holiday, tearing roofs off and leaving almost a million customers "
              "without power as travellers faced long delays.")

TOP = [
    ("TRUMP TO PUTIN: PULL BACK",
     "Trump tells Putin to withdraw all military aggression in Europe, as the "
     "Kremlin agrees to bring European nations into December talks.",
     "flags"),
    ("RUSSIA'S BARRAGE KILLS 3",
     "Missiles and drones hit Ukraine, killing three and wounding at least ten; "
     "Ukraine hits an oil plant in Kuban and a Su-34 jet base in Volgograd.",
     "missile"),
    ("KIM: NUCLEAR ARMS FOREVER",
     "Kim Jong Un declares North Korea's nuclear armament irreversible and "
     "vows more warheads, accusing the US of raising tensions.",
     "atom"),
]

BRIEFS = [
    "Israeli strikes kill 5 in Gaza, incl. deputy education minister; US doctor says Gaza children are intentionally targeted.",
    "Saudi Arabia destroys 50 Houthi positions; Houthis strike Jazan port; refinery attack kills 1.",
    "US approves $621.9m F-16 package for Ukraine, paid for by European allies.",
    "IAEA works with Russia and Ukraine on a ceasefire to repair the Zaporizhzhia nuclear plant power link.",
    "EU summit ends in disarray as leaders cling to red lines; Merz opposes the EU budget and demands deeper cuts.",
    "UK wins 'Swiss-style' consultative rights in new EU deals — but must pay a participation fee.",
    "New Zealand's ruling coalition falls one seat short of a parliamentary majority.",
    "UK net migration lowest since 1997: 77,000 in the year to June.",
    "Huntingdon train attacker guilty of all 14 counts of attempted murder.",
    "Gérard Depardieu to stand trial for the alleged rape of an actress in 2018, a court rules.",
    "South Korea's central bank raises rates and lifts its GDP growth forecast.",
    "South Korea's top court confirms the ousted president's acquittal in a perjury case.",
    "Trump doubles down on tariffs; new levies floated on China and the EU; a 17% tariff eyed for India.",
    "Black Friday: US markets reopen for a short session; futures rise, but the S&P is set for its worst November since 2008.",
    "Nvidia faces an S&P downgrade watch; Bank of England warns AI financing threatens financial stability.",
    "Asia made a big AI bet on Nvidia. What happens now?",
    "China launches a new set of surveillance satellites into orbit.",
    "France's cybersecurity chief warns of an 'unprecedented' cyber threat.",
    "Sweden summons Russia's envoy over a Polish airspace violation and an alleged assassination plot in Denmark.",
    "India v New Zealand, 2nd Test: Gill bowls first in Christchurch; Brar debuts; Jadeja and Siraj dropped.",
    "Gukesh and Sindarov draw Game 3; the World Chess Championship stays level.",
    "Bears stun Lions on Thanksgiving as Caleb Williams throws a late game-winning touchdown.",
    "Man Utd denied at Sporting as Fernandes scores twice; Pochettino still waits for a first win.",
    "Bayern lose 2-1 at Lille — their first defeat of the season.",
    "India presents its 2036 Olympics and Paralympics hosting vision to the IOC.",
    "Cricket Australia widens its sandpapergate probe to include the 2017-18 Ashes.",
    "Bangkok oil refinery explosion: nine injured, three critically.",
    "Diesel tanker carrying up to 7,000 tonnes capsizes near Ibiza, killing one.",
    "Nearly 2,000 migrants reach Spain's Canary Islands in 24 hours — a new record.",
    "Iraq jails eight French nationals for life for joining ISIS.",
    "Myanmar says it will not comply with the genocide ruling against it.",
    "Death-sentenced Hasina's planned return puts Bangladesh on edge — and India in a bind.",
    "Argentina bars its central bank from printing money to fund government spending.",
    "Brazil: Bradesco chairman Trabuco agrees to become finance minister.",
    "DR Congo to suspend all cobalt exports from 30 November, the world's top producer says.",
    "Sudanese army says its air defences downed an FH-95 drone over South Kordofan.",
    "FAA suspends Miami flights after a FedEx cargo jet runs off the runway.",
    "ICE detains a Salvadoran man who claimed a $1,000,000 lottery prize.",
    "NHS boss warns of a 'horrible spike' in flu as hospital admissions surge.",
    "India beat Japan 4-0 to reach the women's Asian Champions Trophy semi-final.",
]

ICONS = {"flags": icon_flags, "missile": icon_missile, "atom": icon_atom,
         "storm": icon_storm, "mic": icon_mic, "chip": icon_chip,
         "ball": icon_ball, "bat": icon_bat, "flame": icon_flame,
         "ship": icon_ship, "gavel": icon_gavel, "chart": icon_chart,
         "satellite": icon_satellite}


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN

    # ---- masthead
    y = 10
    f_title = font(SERIF_B, 52)
    d.text((W // 2, y), "THE WORLD IN ONE DAY", font=f_title, fill=INK,
           anchor="ma")
    y += 58
    d.line([x0, y, x1, y], fill=INK, width=3)
    y += 6
    f_date = font(SERIF_B, 27)
    d.text((W // 2, y), "FRIDAY 27 NOVEMBER 2026", font=f_date, fill=RED,
           anchor="ma")
    y += 36
    f_sub = font(SANS, 14)
    d.text((W // 2, y), "45 stories from one day's world news  •  politics, war, markets, sport, science, culture",
           font=f_sub, fill=GREY, anchor="ma")
    y += 22
    d.line([x0, y, x1, y], fill=INK, width=3)
    y += 10

    # ---- two leads, side by side
    col_w = (x1 - x0 - 20) // 2
    lead_h = 188
    for i, (head, body, icon) in enumerate(
            [(LEAD1_HEAD, LEAD1_BODY, "mic"), (LEAD2_HEAD, LEAD2_BODY, "storm")]):
        cx = x0 + i * (col_w + 20)
        d.text((cx, y), "LEAD", font=font(SANS_B, 12), fill=RED)
        yy = headline(d, cx, y + 18, col_w, head, font(SERIF_B, 21),
                      leading=2, max_lines=3)
        yy = para(d, cx, yy + 4, col_w - 92, body, font(SANS, 13), leading=3,
                  max_lines=5)
        ICONS[icon](d, cx + col_w - 88, y + 96, 84)
        d.line([cx, y + lead_h - 8, cx + col_w, y + lead_h - 8], fill=RULE, width=1)
    y += lead_h

    # ---- three top stories
    third = (x1 - x0 - 40) // 3
    top_h = 118
    for i, (head, body, icon) in enumerate(TOP):
        cx = x0 + i * (third + 20)
        d.text((cx, y + 6), head, font=font(SANS_B, 14), fill=BLUE)
        yy = para(d, cx, y + 28, third - 62, body, font(SANS, 12), leading=3,
                  max_lines=5)
        ICONS[icon](d, cx + third - 56, y + 34, 52)
        if i < 2:
            d.line([cx + third + 10, y + 6, cx + third + 10, y + top_h - 14],
                   fill=RULE, width=1)
    y += top_h
    d.line([x0, y, x1, y], fill=INK, width=2)
    y += 10

    # ---- briefs in three columns, stories 6-45
    d.text((x0, y), "THE REST OF THE DAY — 40 MORE STORIES",
           font=font(SANS_B, 13), fill=INK)
    y += 22
    brief_top = y
    col_w3 = (x1 - x0 - 32) // 3
    f_num = font(SANS_B, 12)
    f_txt = font(SANS, 11)
    cols = [BRIEFS[0:14], BRIEFS[14:27], BRIEFS[27:40]]
    brief_end = brief_top
    for ci, col in enumerate(cols):
        cx = x0 + ci * (col_w3 + 16)
        yy = brief_top
        for j, text in enumerate(col):
            n = 6 + sum(len(c) for c in cols[:ci]) + j
            num = f"{n}."
            d.text((cx, yy), num, font=f_num, fill=RED)
            nw = d.textlength(num + " ", font=f_num)
            yy = para(d, cx + nw, yy, col_w3 - nw, text, f_txt, leading=1,
                      max_lines=3)
            yy += 4
        brief_end = max(brief_end, yy)
    y = brief_end + 2

    # ---- markets bar
    d.line([x0, y, x1, y], fill=INK, width=2)
    y += 8
    d.text((x0, y), "MARKETS — Black Friday, short session",
           font=font(SANS_B, 13), fill=INK)
    y += 22
    f_mkt = font(SANS, 12.5)
    mkt = ("US futures rise after the Thanksgiving break  •  S&P 500 set for its "
           "worst November since 2008  •  Nasdaq down almost 9% in November  •  "
           "Nvidia on S&P downgrade watch  •  Brent ~$90  •  Gold falls  •  "
           "Black Friday shopping begins")
    y = para(d, x0, y, x1 - x0 - 70, mkt, f_mkt, leading=3, max_lines=2)
    ICONS["chart"](d, x1 - 58, y - 46, 52)
    y += 8
    d.line([x0, y, x1, y], fill=INK, width=3)
    y += 6
    d.text((W // 2, y), "All 45 stories happened or were first reported on Friday 27 November 2026.",
           font=font(SANS, 12), fill=GREY, anchor="ma")

    return img


def main():
    img = build()
    out = __file__.rsplit("/", 1)[0] + "/entry.png"
    img.save(out, "PNG", optimize=True)
    import os
    print(f"wrote {out}: {img.size}, {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
