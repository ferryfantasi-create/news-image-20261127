"""Paint the 27 November 2026 world-news digest with Pillow.

Run:  python3 draw_image.py
Writes entry.png (1024x1024) next to this file. All 40 stories are
dated Friday 27 November 2026, grouped into 7 regions, each carrying
a claim tag: [C] confirmed by two or more sources, [O] official
(government, court or central bank), [R] reported by a single outlet
or a claim. The picture is fully reproducible from this file alone:
no network, no clock, no randomness.
"""
from PIL import Image, ImageDraw, ImageFont

CANVAS_W, CANVAS_H = 1024, 1024
PAPER = (248, 244, 233)
NAVY = (24, 44, 72)
GOLD = (232, 183, 58)
RED = (176, 30, 36)
INK = (20, 20, 20)
TEAL = (16, 110, 100)
GREY = (110, 105, 90)
SEA = (214, 228, 232)
LAND = (190, 180, 150)

FONT_FILES = {
    "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "sans-reg": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
}


def load_font(kind, size):
    try:
        return ImageFont.truetype(FONT_FILES[kind], size)
    except OSError:
        return ImageFont.load_default()


def wrap_text(draw, text, face, max_width):
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=face) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_lines(draw, x, y, lines, face, leading, fill=INK):
    for line in lines:
        draw.text((x, y), line, font=face, fill=fill)
        y += leading
    return y


def draw_para(draw, x, y, text, face, max_width, leading, fill=INK):
    return draw_lines(draw, x, y, wrap_text(draw, text, face, max_width),
                      face, leading, fill)


# (story number, headline, tag) — 40 stories, 7 regions, all 27 Nov 2026.
STORIES = [
    ("MIDDLE EAST", [
        (1, "US disables second ship defying Iran port blockade", "C"),
        (2, "Iran adviser: Hormuz will not reopen; Brent $94.61", "R"),
        (3, "Israeli strikes kill 4+ in Gaza; MSF clinic hit, 2 dead", "R"),
        (4, "Mecca Pact meets, condemns Houthi attacks on Saudi", "O"),
        (5, "Baghdad orders takeover of Kurdish oil exports", "O"),
    ]),
    ("EUROPE", [
        (6, "Zelensky hits back as Trump calls Putin 'a friend'", "O"),
        (7, "Russia hits Ukraine energy; Kyiv halts power exports", "R"),
        (8, "Spain votes Sunday; conservatives lead polls", "R"),
        (9, "Germany approves biggest defence rise since Cold War", "O"),
        (10, "Estonia shuts five Russia road crossings from Dec 1", "O"),
        (11, "Norse Atlantic bankrupt; UK energy bills up 26%", "O"),
        (12, "Serbia sets presidential election for 27 December", "O"),
        (13, "Depardieu ordered to stand trial on rape charges", "O"),
    ]),
    ("NORTH AMERICA", [
        (14, "Thanksgiving storm leaves thousands without power", "O"),
        (15, "Canada court upholds Quebec religious-symbols ban", "O"),
        (16, "US tariff plan faces backlash; Japan rate may hit 15%", "R"),
        (17, "Mexico complains over DEA cartel tip hotline", "O"),
        (18, "FCC clears SpaceX plan for up to 1m satellites", "O"),
    ]),
    ("LATIN AMERICA", [
        (19, "Venezuela to scrap ban on opposition holding office", "O"),
        (20, "Lula picks Bradesco chief Trabuco as finance minister", "O"),
        (21, "Argentina bars central bank from funding government", "O"),
        (22, "IDB pledges $10bn for Peru over four years", "O"),
        (23, "Costa Rica bars UN rapporteur Albanese", "O"),
    ]),
    ("ASIA-PACIFIC", [
        (24, "NZ Luxon coalition one seat short of majority", "R"),
        (25, "Taiwan votes Saturday; China meddling feared", "R"),
        (26, "China stocks post biggest rise in two years", "R"),
        (27, "China expands defence education plan to 2030", "O"),
        (28, "Myanmar rejects parts of ICJ Rohingya order", "O"),
        (29, "India-US trade deal nearly complete", "R"),
        (30, "Bank of Korea raises rates to 3.25%", "O"),
        (31, "Tokyo core inflation 2.9%, highest since Jul 2025", "O"),
        (32, "Bogor mine flood: 13 dead, 14 missing as search ends", "R"),
        (33, "Bangkok oil facility blast injures 9, three critical", "R"),
    ]),
    ("AFRICA", [
        (34, "Kenya cult leader convicted over 123 more deaths", "O"),
        (35, "DR Congo Ebola passes 12,000 cases, 5,900 dead", "O"),
        (36, "UN: hunger worsens in 16 hotspots, Sudan worst", "O"),
        (37, "Guinea-Bissau junta delays vote to November 2028", "O"),
        (38, "Niger: 13 soldiers killed in Sanam attack", "R"),
    ]),
    ("SCIENCE & CLIMATE", [
        (39, "Earth passes 2C warming for seven days running", "O"),
        (40, "Hera reveals stadium-sized crater on Dimorphos", "O"),
    ]),
]

LEFT_REGIONS = STORIES[0:3]    # Middle East, Europe, N. America: 18 stories
RIGHT_REGIONS = STORIES[3:7]   # LatAm, Asia-Pacific, Africa, Science: 22

DAY_PARTS = [
    ("00-06 UTC", "US stops blockade ship; Hormuz shut"),
    ("06-12 UTC", "Germany defence rise; Estonia shuts"),
    ("12-18 UTC", "Thanksgiving storm; FCC clears SpaceX"),
    ("18-24 UTC", "Spain vote nears; Ebola passes 12,000"),
]

REGION_KEY = ["1 Mid East", "2 Europe", "3 N America", "4 LatAm",
              "5 Asia-Pac", "6 Africa", "7 Sci & Clim"]


def draw_region_list(draw, x, y, regions, width):
    body = load_font("sans-reg", 13)
    for name, stories in regions:
        draw.text((x, y), name, font=load_font("sans", 14), fill=RED)
        y += 22
        for num, headline, tag in stories:
            text = "%d. %s [%s]" % (num, headline, tag)
            y = draw_lines(draw, x, y,
                           wrap_text(draw, text, body, width),
                           body, 17)
            y += 2
        y += 2
    return y


def draw_schematic_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SEA, outline=GREY, width=1)
    # Rough continent blobs, scaled to the box.
    draw.polygon([(x + 8, y + h * 0.14), (x + w * 0.27, y + h * 0.06),
                  (x + w * 0.33, y + h * 0.24), (x + w * 0.24, y + h * 0.40),
                  (x + w * 0.14, y + h * 0.37), (x + w * 0.04, y + h * 0.28)],
                 fill=LAND)  # North America
    draw.polygon([(x + w * 0.27, y + h * 0.48), (x + w * 0.37, y + h * 0.45),
                  (x + w * 0.39, y + h * 0.72), (x + w * 0.33, y + h * 0.92),
                  (x + w * 0.28, y + h * 0.72)], fill=LAND)  # South America
    draw.polygon([(x + w * 0.48, y + h * 0.11), (x + w * 0.58, y + h * 0.08),
                  (x + w * 0.59, y + h * 0.24), (x + w * 0.52, y + h * 0.28),
                  (x + w * 0.48, y + h * 0.22)], fill=LAND)  # Europe
    draw.polygon([(x + w * 0.48, y + h * 0.33), (x + w * 0.61, y + h * 0.30),
                  (x + w * 0.64, y + h * 0.52), (x + w * 0.59, y + h * 0.75),
                  (x + w * 0.51, y + h * 0.61)], fill=LAND)  # Africa
    draw.polygon([(x + w * 0.61, y + h * 0.08), (x + w * 0.93, y + h * 0.05),
                  (x + w * 0.99, y + h * 0.24), (x + w * 0.91, y + h * 0.41),
                  (x + w * 0.76, y + h * 0.37), (x + w * 0.66, y + h * 0.27)],
                 fill=LAND)  # Asia
    draw.polygon([(x + w * 0.86, y + h * 0.75), (x + w * 0.97, y + h * 0.72),
                  (x + w * 0.99, y + h * 0.84), (x + w * 0.91, y + h * 0.89),
                  (x + w * 0.85, y + h * 0.83)], fill=LAND)  # Australia
    dots = {"1": (0.68, 0.31), "2": (0.53, 0.19), "3": (0.18, 0.23),
            "4": (0.33, 0.64), "5": (0.82, 0.22), "6": (0.56, 0.52),
            "7": (0.78, 0.85)}
    for num, (fx, fy) in dots.items():
        cx, cy = x + w * fx, y + h * fy
        draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED)
        draw.text((cx - 4, cy - 7), num, font=load_font("sans", 12),
                  fill=(255, 255, 255))


def build():
    img = Image.new("RGB", (CANVAS_W, CANVAS_H), PAPER)
    d = ImageDraw.Draw(img)

    # --- Header ---
    d.rectangle([0, 0, CANVAS_W, 88], fill=NAVY)
    d.text((16, 8), "THE WORLD IN ONE DAY", font=load_font("serif", 40),
           fill=(255, 255, 255))
    d.text((16, 56), "FRIDAY,  27  NOVEMBER  2026",
           font=load_font("sans", 19), fill=GOLD)
    d.text((700, 20), "40 STORIES", font=load_font("sans", 22),
           fill=(255, 255, 255))
    d.text((700, 50), "7 REGIONS  \u2022  ONE DAY",
           font=load_font("sans", 17), fill=(255, 255, 255))

    # --- Lead story ---
    d.text((16, 96), "GULF OF OMAN  \u2022  LEAD  \u2022  CONFIRMED [C]",
           font=load_font("sans", 15), fill=RED)
    headline = "US DISABLES SECOND SHIP DEFYING IRAN BLOCKADE"
    headline_face = load_font("serif", 20)
    for size in (26, 24, 22, 20):
        face = load_font("serif", size)
        if d.textlength(headline, font=face) <= 672:
            headline_face = face
            break
    d.text((16, 116), headline, font=headline_face, fill=INK)
    body_end = draw_para(
        d, 16, 150,
        "A second vessel trying to breach the US blockade of Iranian ports "
        "is disabled in the Gulf of Oman; the crew is safe, US Central "
        "Command says. Tehran says Hormuz \u2018will not reopen\u2019 as Brent "
        "hits $94.61.",
        load_font("sans-reg", 14), 672, 17)
    d.rectangle([700, 96, 1008, body_end + 4], outline=NAVY, width=2)
    d.text((716, 104), "WHY IT LEADS", font=load_font("sans", 14), fill=NAVY)
    draw_para(d, 716, 126,
              "The day\u2019s sharpest escalation at sea: a second "
              "blockade-busting ship stopped, Hormuz shut, oil climbing.",
              load_font("sans-reg", 13), 276, 17)

    # --- UTC timeline strip ---
    ty = body_end + 8
    d.rectangle([16, ty, 1008, ty + 34], fill=NAVY)
    d.text((28, ty + 8), "UTC TIMELINE", font=load_font("sans", 14),
           fill=GOLD)
    seg_w = 196
    for i, (span, event) in enumerate(DAY_PARTS):
        x0 = 180 + i * seg_w
        if i:
            d.line([(x0, ty + 6), (x0, ty + 28)], fill=(120, 140, 170),
                   width=1)
        d.text((x0 + 8, ty + 6), span, font=load_font("sans", 12),
               fill=(255, 255, 255))
        d.text((x0 + 8, ty + 20), event, font=load_font("sans-reg", 9),
               fill=(210, 215, 225))

    # --- Story grid, two columns ---
    gy = ty + 34 + 8
    col_w = 484
    end_left = draw_region_list(d, 16, gy, LEFT_REGIONS, col_w)
    end_right = draw_region_list(d, 524, gy, RIGHT_REGIONS, col_w)
    grid_end = max(end_left, end_right)
    assert grid_end <= 820, "grid overflow: %d" % grid_end

    # --- Footer: map | date check | legend ---
    fy = grid_end + 10
    fh = 1012 - fy
    assert fh >= 160, "footer too short: %d" % fh
    d.line([(16, fy - 4), (1008, fy - 4)], fill=GREY, width=2)
    for bx, bw in [(16, 316), (344, 316), (672, 336)]:
        d.rectangle([bx, fy, bx + bw, fy + fh], outline=GREY, width=2)

    d.text((28, fy + 8), "WORLD MAP \u2014 REGIONS 1-7",
           font=load_font("sans", 13), fill=NAVY)
    map_h = fh - 96
    draw_schematic_map(d, 28, fy + 30, 292, map_h)
    key_y = fy + fh - 56
    for i, name in enumerate(REGION_KEY):
        kx = 28 + (i % 4) * 76
        ky = key_y + (i // 4) * 16
        d.text((kx, ky), name, font=load_font("sans-reg", 10), fill=INK)
    d.text((28, key_y + 36), "Schematic map, not to scale.",
           font=load_font("sans-reg", 10), fill=GREY)

    d.text((356, fy + 8), "DATE CHECK \u2014 27 NOV ONLY",
           font=load_font("sans", 13), fill=RED)
    checks = [
        ("X", "Kuwait drone strike \u2014 26 Nov, excluded"),
        ("X", "Cairo tanker fire \u2014 25 Nov, excluded"),
        ("X", "ECB picks de Cos \u2014 26 Nov, excluded"),
        ("X", "Nvidia reinstates Huang \u2014 24-26 Nov"),
        ("OK", "All 40 stories dated 27 Nov 2026"),
    ]
    cy = fy + 32
    for mark, text in checks:
        d.text((356, cy), mark, font=load_font("sans", 13),
               fill=RED if mark == "X" else TEAL)
        d.text((384, cy), text, font=load_font("sans-reg", 12), fill=INK)
        cy += 20
    draw_para(d, 356, cy + 4,
              "Follow-ups only with a 27 Nov development. "
              "Checked vs the 27 Nov digest (121 stories, 852 headlines).",
              load_font("sans-reg", 11), 292, 14, fill=GREY)

    d.text((684, fy + 8), "HOW TO READ \u2014 TAGS",
           font=load_font("sans", 13), fill=NAVY)
    legend = [
        ("[C]", "CONFIRMED \u2014 2+ sources"),
        ("[O]", "OFFICIAL \u2014 govt / court / bank"),
        ("[R]", "REPORTED \u2014 1 outlet / claim"),
    ]
    ly = fy + 32
    for tag, text in legend:
        d.text((684, ly), tag, font=load_font("sans", 12), fill=NAVY)
        d.text((716, ly), text, font=load_font("sans-reg", 12), fill=INK)
        ly += 20
    draw_para(d, 684, ly + 4,
              "Sources: BBC, Reuters, AP, CBS, ESA, courts. "
              "All stories Friday 27 Nov 2026 (UTC). "
              "Numbers 1-40 follow the story list. "
              "Drawn by program; no network; deterministic.",
              load_font("sans-reg", 11), 312, 14, fill=GREY)

    return img, grid_end, fy, fh


def main():
    img, grid_end, fy, fh = build()
    img.save("entry.png")
    print("wrote entry.png", img.size, "grid_end", grid_end,
          "footer", fy, fh)


if __name__ == "__main__":
    main()
