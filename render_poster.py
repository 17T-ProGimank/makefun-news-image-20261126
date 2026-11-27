#!/usr/bin/env python3
"""Render news-image-20261126 entry.png — Thu 26 Nov 2026 world news poster.
1024x1024, Pillow + DejaVu. Fresh vector scenes, no copied assets.
NFL verified at build time (04:42 UTC Fri 27 Nov): ALL THREE finals —
Bears 39-35 Lions (AP); Eagles 39-38 Cowboys, Elliott 59-yd FG with 0:07 left
(Sportradar play-by-play + theScore + NBC Sports); Bills 13-10 Chiefs, Bass
54-yd to tie + 57-yd as time expired (Sportradar final + theScore + Buffalo
Rumblings + NBC Sports). The fabricated "Eagles 28-23 / Chiefs 27-24" scores
and the Week 7 "Cowboys 38-21" were NOT used.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu/"

def F(sz, bold=False):
    return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)

img = Image.new("RGB", (W, H), (245, 243, 238))
d = ImageDraw.Draw(img)

NAVY = (16, 32, 64); RED = (178, 34, 34); GOLD = (201, 162, 39)
INK = (24, 24, 24); MUT = (90, 90, 90); LINE = (200, 196, 188)
BADGE = {"CONFIRMED": (27, 120, 60), "OFFICIAL": (18, 80, 160),
         "REPORTED": (150, 100, 10), "CLAIM": (160, 40, 40)}

def tw(draw, text, font, maxw):
    """wrap text to pixel width"""
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w_
    if cur: lines.append(cur)
    return lines

def badge(draw, x, y, label, size=7):
    f = F(size, True)
    w_ = int(draw.textlength(label, font=f)) + 8
    draw.rounded_rectangle([x, y, x + w_, y + size + 5], radius=2, fill=BADGE[label])
    draw.text((x + 4, y + 1), label, font=f, fill=(255, 255, 255))
    return w_

def src_tag(draw, x, y, s, size=7):
    draw.text((x, y), s, font=F(size), fill=MUT)

def scene(draw, kind, x, y, w, h):
    """Fresh drawn vector scene inside box (x,y,w,h)."""
    draw.rectangle([x, y, x + w, y + h], fill=(235, 238, 240), outline=LINE)
    if kind == "nfl":
        draw.rectangle([x, y, x + w, y + h], fill=(34, 120, 60))
        for i in range(1, 6):
            lx = x + i * w // 6
            draw.line([lx, y, lx, y + h], fill=(255, 255, 255), width=1)
        draw.ellipse([x + w // 2 - 16, y + h // 2 - 8, x + w // 2 + 16, y + h // 2 + 8], fill=(120, 60, 20))
        draw.line([x + w // 2 - 10, y + h // 2 - 3, x + w // 2 + 10, y + h // 2 + 3], fill=(255, 255, 255), width=1)
        draw.line([x + 8, y + 8, x + 8, y + h - 8], fill=(255, 220, 0), width=3)
        draw.line([x + w - 8, y + 8, x + w - 8, y + h - 8], fill=(255, 220, 0), width=3)
        draw.text((x + w // 2 - 34, y + 4), "39 - 35", font=F(13, True), fill=(255, 255, 255))
    elif kind == "tariff":
        draw.rectangle([x, y, x + w, y + h], fill=(70, 110, 160))
        draw.rectangle([x + 10, y + h - 26, x + w - 10, y + h - 12], fill=(40, 40, 40))
        for i, c in enumerate([(200, 60, 60), (60, 140, 90), (220, 160, 40)]):
            draw.rectangle([x + 14 + i * 26, y + h - 52, x + 36 + i * 26, y + h - 28], fill=c, outline=(255, 255, 255))
        draw.rectangle([x + 14, y + h - 66, x + 66, y + h - 54], fill=(220, 160, 40), outline=(255, 255, 255))
        draw.text((x + w - 62, y + 5), "15%", font=F(16, True), fill=(255, 255, 255))
    elif kind == "chart":
        draw.rectangle([x, y, x + w, y + h], fill=(250, 250, 245))
        pts = [(x + 8, y + h - 14), (x + w * .25, y + h - 30), (x + w * .45, y + h - 22),
               (x + w * .65, y + h - 44), (x + w * .85, y + h - 52), (x + w - 8, y + h - 60)]
        draw.line(pts, fill=(27, 120, 60), width=3)
        for px, py in pts[1:]:
            draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(27, 120, 60))
        draw.text((x + 6, y + 3), "+2.5% TAIEX", font=F(9, True), fill=(27, 120, 60))
        draw.text((x + 6, y + 16), "NIKKEI +0.9%", font=F(8), fill=MUT)
    elif kind == "eu":
        draw.rectangle([x, y, x + w, y + h], fill=(20, 50, 120))
        import math
        cx, cy, r = x + w // 2, y + h // 2 - 1, 11
        for i in range(12):
            a = 2 * math.pi * i / 12 - math.pi / 2
            sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
            draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 220, 0))
        draw.text((x + w // 2 - 26, y + 3), "NO DEAL", font=F(10, True), fill=(255, 220, 0))
        draw.text((x + w // 2 - 30, y + h - 14), "DAY 1 - BRUSSELS", font=F(7), fill=(255, 255, 255))
    elif kind == "tanker":
        draw.rectangle([x, y, x + w, y + h * .55], fill=(200, 220, 235))
        draw.rectangle([x, y + int(h * .55), x + w, y + h], fill=(30, 80, 120))
        draw.rectangle([x + 12, y + h // 2 - 6, x + w - 12, y + h // 2 + 14], fill=(120, 40, 30))
        draw.rectangle([x + w // 2 - 8, y + h // 2 - 22, x + w // 2 + 8, y + h // 2 - 6], fill=(200, 200, 200))
        for fx in (x + 20, x + w - 30):
            draw.polygon([(fx, y + h // 2 - 6), (fx + 6, y + h // 2 - 20), (fx + 12, y + h // 2 - 6)], fill=(255, 140, 0))
        draw.text((x + 6, y + 3), "BRENT $96.57", font=F(9, True), fill=(120, 40, 30))
    elif kind == "chess":
        s = min(w, h) // 8
        ox, oy = x + (w - 8 * s) // 2, y + (h - 8 * s) // 2
        for r in range(8):
            for c in range(8):
                col = (240, 220, 190) if (r + c) % 2 == 0 else (90, 60, 40)
                draw.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s, oy + (r + 1) * s], fill=col)
        draw.ellipse([ox + 3 * s + 1, oy + 1 * s + 1, ox + 4 * s - 1, oy + 2 * s - 1], fill=(255, 255, 255), outline=(0, 0, 0))
        draw.ellipse([ox + 4 * s + 1, oy + 5 * s + 1, ox + 5 * s - 1, oy + 6 * s - 1], fill=(20, 20, 20))
        draw.text((x + 4, y + 2), "1.5-1.5", font=F(9, True), fill=(20, 20, 20))
    elif kind == "gaza":
        draw.rectangle([x, y, x + w, y + h], fill=(60, 50, 55))
        for i, bh in enumerate([30, 45, 26, 40, 34]):
            bx = x + 6 + i * (w - 12) // 5
            draw.rectangle([bx, y + h - bh, bx + (w - 12) // 5 - 4, y + h], fill=(30, 28, 30))
        draw.ellipse([x + w - 26, y + 6, x + w - 8, y + 24], fill=(220, 200, 160))
        draw.text((x + 5, y + 4), "9 KILLED", font=F(10, True), fill=(255, 255, 255))
    elif kind == "ecuador":
        draw.rectangle([x, y, x + w, y + h], fill=(250, 240, 200))
        bx = x + w // 2 + 8  # nudged right so the slot clears the "V" of VOTE
        draw.rectangle([bx - 26, y + h // 2 - 8, bx + 26, y + h // 2 + 22], fill=(150, 40, 40))
        draw.rectangle([bx - 32, y + h // 2 - 14, bx + 32, y + h // 2 - 8], fill=(90, 20, 20))
        draw.rectangle([bx - 6, y + h // 2 - 20, bx + 6, y + h // 2 - 10], fill=(255, 255, 255), outline=(0, 0, 0))
        draw.text((x + 6, y + 4), "VOTE SUN 29 NOV", font=F(8, True), fill=(120, 30, 30))
    elif kind == "india":
        draw.rectangle([x, y, x + w, y + (h // 3)], fill=(255, 150, 40))
        draw.rectangle([x, y + h // 3, x + w, y + 2 * h // 3], fill=(255, 255, 255))
        draw.rectangle([x, y + 2 * h // 3, x + w, y + h], fill=(20, 140, 70))
        cx, cy, r = x + w // 2, y + h // 2, 13
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(20, 60, 140), width=2)
        for i in range(12):
            import math
            a = 2 * math.pi * i / 12
            draw.line([cx, cy, cx + r * math.cos(a), cy + r * math.sin(a)], fill=(20, 60, 140), width=1)
        draw.text((x + 5, y + 3), "77 YEARS", font=F(9, True), fill=(120, 30, 30))
    elif kind == "europa":
        draw.rectangle([x, y, x + w, y + h], fill=(20, 110, 50))
        cx, cy, r = x + w // 2, y + h // 2, 20
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=(0, 0, 0))
        draw.polygon([(cx, cy - 7), (cx + 7, cy - 2), (cx + 4, cy + 7), (cx - 4, cy + 7), (cx - 7, cy - 2)], fill=(0, 0, 0))
        draw.text((x + 5, y + 3), "MILAN 4-2", font=F(9, True), fill=(255, 255, 255))
        draw.text((x + 5, y + h - 13), "PALACE 2-1", font=F(8, True), fill=(255, 255, 255))
    elif kind == "kenya":
        draw.rectangle([x, y, x + w, y + h], fill=(210, 200, 170))
        draw.polygon([(x + 8, y + 16), (x + w // 2, y + 4), (x + w - 8, y + 16)], fill=(120, 30, 30))
        for i in range(4):
            cx = x + 16 + i * (w - 32) // 3
            draw.rectangle([cx - 3, y + 18, cx + 3, y + h - 12], fill=(240, 235, 220))
        draw.rectangle([x + 8, y + h - 12, x + w - 8, y + h - 6], fill=(120, 30, 30))
        draw.text((x + 5, y + h - 26), "WORKS HALTED", font=F(8, True), fill=(120, 30, 30))
    elif kind == "protest":
        draw.rectangle([x, y, x + w, y + h], fill=(235, 230, 220))
        for i, px in enumerate(range(x + 12, x + w - 12, 18)):
            draw.ellipse([px, y + h - 34, px + 10, y + h - 24], fill=(40, 60, 120))
            draw.rectangle([px + 2, y + h - 24, px + 8, y + h - 8], fill=(40, 60, 120))
        draw.rectangle([x + 10, y + 8, x + 52, y + 22], fill=(255, 255, 255), outline=(0, 0, 0))
        draw.text((x + 13, y + 10), "NO 15%", font=F(8, True), fill=(160, 30, 30))
        draw.text((x + w - 46, y + 4), "15%?", font=F(9, True), fill=(160, 30, 30))
    elif kind == "euchart":
        draw.rectangle([x, y, x + w, y + h], fill=(250, 250, 245))
        vals = [12, 17, 25, 33, 40]
        bw = (w - 16) // 5
        for i, v in enumerate(vals):
            bx = x + 8 + i * bw
            draw.rectangle([bx, y + h - 8 - v, bx + bw - 4, y + h - 8], fill=(20, 80, 160))
        draw.text((x + 6, y + 3), "DAX +2.1%", font=F(9, True), fill=(20, 80, 160))
        draw.text((x + 6, y + 15), "FTSE +1.8%", font=F(8), fill=MUT)

# ---------------- MASTHEAD ----------------
d.rectangle([0, 0, W, 62], fill=NAVY)
d.text((10, 6), "THE WORLD IN ONE PAGE", font=F(26, True), fill=(255, 255, 255))
d.text((10, 38), "THURSDAY 26 NOVEMBER 2026  •  EVERY FIGURE DATED + SOURCED  •  40 STORIES, 7 REGIONS",
       font=F(10, True), fill=(255, 210, 90))
d.text((W - 10, 8), "THANKSGIVING", font=F(11, True), fill=(255, 255, 255), anchor="ra")
d.text((W - 10, 26), "EDITION 04:42 UTC", font=F(10), fill=(200, 210, 225), anchor="ra")

# ---------------- REGION TABS ----------------
y = 62
tabs = [("N. AMERICA", 7), ("LATIN AM.", 2), ("EUROPE", 5), ("MID. EAST", 6),
        ("AFRICA", 2), ("ASIA", 13), ("OCEANIA", 5)]
x = 10
for name, n in tabs:
    lab = f"{name} {n}"
    w_ = int(d.textlength(lab, font=F(9, True))) + 12
    d.rounded_rectangle([x, y + 3, x + w_, y + 19], radius=3, fill=NAVY)
    d.text((x + 6, y + 6), lab, font=F(9, True), fill=(255, 255, 255))
    x += w_ + 6
d.text((W - 10, y + 6), "TOTAL 40 STORIES", font=F(9, True), fill=NAVY, anchor="ra")

# ---------------- HEROES ----------------
heroes = [
    ("1", "nfl", "EAGLES 39-38, BILLS 13-10, BEARS 39-35",
     "Elliott 59-yd FG with 0:07 left caps a 21-point Eagles comeback. Bass 54- and 57-yd FGs win a rainy night for Buffalo. Williams to Odunze, 3 sec left: Bears take the North.",
     "CONFIRMED", "Sportradar / theScore / NBC"),
    ("2", "tariff", "TAIWAN KEEPS ITS 15% US TARIFF AS PARTNERS HIT BACK",
     "Taipei: Jan/Feb deals shield chips, over 70% of exports to the US. China, Japan, Singapore, Malaysia, "
     "Thailand and the EU protest; US-China truce extended to 10 Jan 2027.",
     "OFFICIAL", "Reuters / AP"),
    ("3", "chart", "ASIA MARKETS REBOUND TO THU CLOSES",
     "Nikkei 57,499 +0.86% · TAIEX 39,152 +2.50% · KOSPI 4,711 +0.29% · Hang Seng 22,227 +1.19% · "
     "Shanghai 3,477 +0.01%. All figures are closes.",
     "CONFIRMED", "AP / Edge Consultancy"),
]
hy, hh, hw = 84, 182, 328
for i, (num, kind, title, body, bdg, src) in enumerate(heroes):
    x = 8 + i * (hw + 8)
    d.rectangle([x, hy, x + hw, hy + hh], fill=(255, 255, 255), outline=LINE)
    d.rectangle([x, hy, x + hw, hy + 20], fill=RED)
    d.text((x + 6, hy + 3), f"HERO {num}", font=F(11, True), fill=(255, 255, 255))
    bw_ = badge(d, x + hw - 92, hy + 4, bdg)
    scene(d, kind, x + 6, hy + 26, hw - 12, 76)
    ty = hy + 108
    for ln in tw(d, title, F(11, True), hw - 12):
        d.text((x + 6, ty), ln, font=F(11, True), fill=INK); ty += 13
    for ln in tw(d, body, F(8), hw - 12):
        d.text((x + 6, ty), ln, font=F(8), fill=(50, 50, 50)); ty += 10
    d.text((x + 6, hy + hh - 13), "SOURCE: " + src, font=F(7), fill=MUT)

# ---------------- NUMBERS STRIP ----------------
y = 272
d.rectangle([0, y, W, y + 24], fill=(255, 248, 220))
d.text((8, y + 5), "THE DAY IN NUMBERS:", font=F(9, True), fill=NAVY)
nums = ("Nikkei CLOSE +0.86% 57,499 · TAIEX CLOSE +2.50% 39,152 · DAX CLOSE +2.14% 25,231 · "
        "FTSE CLOSE +1.75% 10,609 · Brent $96.57 · BOK 3.25% · Tariff 15% · Bears 39-35, Eagles 39-38, Bills 13-10 · "
        "Chess 1.5-1.5")
d.text((150, y + 5), nums, font=F(8), fill=INK)

# ---------------- TIMELINE STRIP ----------------
y = 296
d.rectangle([0, y, W, y + 24], fill=(230, 238, 248))
d.text((8, y + 5), "THE DAY IN UTC:", font=F(9, True), fill=NAVY)
tl = ("01:00 BoJ Tamura · 01:00 BOK 3.25% · 06:00 Nikkei close · 08:38 Kenya ruling · "
      "14:00 Chess G3 starts · 15:31 Tinubu · 16:30 Europe closes · 18:00 Bears-Lions KO · "
      "21:30 DAL-PHI KO · 00:40 Fri Eagles 39-38 · 01:20 Fri Chiefs-Bills KO · 04:35 Fri Bills 13-10")
d.text((128, y + 5), tl, font=F(7), fill=INK)

# ---------------- GRID 4-13 ----------------
grid = [
    ("4", "eu", "EU SUMMIT DAY 1: NO DEAL", "No agreement on the 2028-34 budget or the €45bn Ukraine loan; compromise sought before year-end.", "REPORTED", "AP / Bloomberg"),
    ("5", "tanker", "HORMUZ: IRAN CLAIMS TWO TANKERS HIT MINES", "IRGC says two tankers hit sea mines off Oman; Brent settles $96.57, +$1.96. Claim unconfirmed.", "CLAIM", "Reuters / UKMTO"),
    ("6", "chess", "CHESS G3: GUKESH-SINDAROV DRAW, 60 MOVES", "Third draw in a row in Geneva; match level 1.5-1.5. Rest day Fri; Game 4 Sat, Gukesh White.", "CONFIRMED", "Chess.com / ChessBase"),
    ("7", "gaza", "GAZA: 9 KILLED IN OVERNIGHT STRIKES", "Israeli strikes kill nine, incl. a Hamas deputy education minister and his wife in Deir al-Balah.", "REPORTED", "Reuters / CNN"),
    ("8", "ecuador", "ECUADOR CAMPAIGN ENDS; VOTE SUNDAY", "Campaign closes Thu; electoral silence Fri; 13.8m voters go to the polls Sun 29 Nov.", "REPORTED", "Rio Times / CNE"),
    ("9", "india", "INDIA MARKS CONSTITUTION DAY — 77 YEARS", "77 years since the Constitution was adopted on 26 Nov 1949; ceremonies across India.", "OFFICIAL", "Govt of India"),
    ("10", "europa", "EUROPA MD5: MILAN 4-2, PALACE 2-1", "Milan fight back from 2-0 down at Olympiacos; Palace beat Real Sociedad 2-1; all 18 fixtures final.", "CONFIRMED", "UEFA.com"),
    ("11", "kenya", "KENYA COURT HALTS US-BACKED EBOLA FACILITY", "High Court: the 50-bed facility at Laikipia Air Base breached the constitution; works stopped.", "OFFICIAL", "Reuters / AP"),
    ("12", "protest", "TARIFF BACKLASH: PARTNERS PROTEST", "China 20%, Japan up to 15%, Singapore up to 20%; Canada exempt. Levies unlikely before Feb/Mar.", "OFFICIAL", "AP / Bloomberg"),
    ("13", "euchart", "EUROPE STOCKS REBOUND TO CLOSES", "STOXX 600 +1.8% 637.50 · DAX +2.14% 25,231 · FTSE +1.75% 10,609 · CAC +1.61% · MIB +2.36%.", "CONFIRMED", "QNA / Newsquawk"),
]
d.text((8, 324), "THE DAY IN PICTURES — STORIES 4-13", font=F(10, True), fill=NAVY)
gy, gh, gw = 340, 128, 196
for i, (num, kind, title, body, bdg, src) in enumerate(grid):
    col, row = i % 5, i // 5
    x = 8 + col * (gw + 8); yy = gy + row * (gh + 8)
    d.rectangle([x, yy, x + gw, yy + gh], fill=(255, 255, 255), outline=LINE)
    scene(d, kind, x + 4, yy + 4, gw - 8, 50)
    ty = yy + 58
    d.text((x + 5, ty), num + ".", font=F(10, True), fill=RED)
    bw_ = badge(d, x + gw - 66, ty + 1, bdg, size=6)
    ty += 13
    for ln in tw(d, title, F(9, True), gw - 10)[:2]:
        d.text((x + 5, ty), ln, font=F(9, True), fill=INK); ty += 11
    for ln in tw(d, body, F(7.5), gw - 10)[:3]:
        d.text((x + 5, ty), ln, font=F(7.5), fill=(50, 50, 50)); ty += 9
    d.text((x + 5, yy + gh - 11), "SOURCE: " + src, font=F(6.5), fill=MUT)

# ---------------- ALSO ON: TEXT GRID 14-40 ----------------
textgrid = [
    (14, "Nor'easter lashes East Coast: wind + flood warnings, gusts 40-50 mph", "OFFICIAL", "AP / NWS"),
    (15, "Pentagon denies survivor benefits to widow of airman killed fighting Iran", "REPORTED", "SRK Bharat"),
    (16, "Bitcoin ETFs: $4.71bn net outflow in Nov 2026; BlackRock IBIT 88.5%", "REPORTED", "SoSoValue"),
    (17, "US markets closed Thu for Thanksgiving (Wed close: Dow 50,183 +0.33%)", "CONFIRMED", "NYSE"),
    (18, "Ecuador: prisoners without final conviction vote Thu (CNE calendar)", "REPORTED", "CNE / Cuenca Dispatch"),
    (19, "NATO sees no Mediterranean naval buildup", "REPORTED", "Breaking Defense"),
    (20, "OPEC+ countdown: quota + capacity-audit summit Sun 29 Nov", "REPORTED", "FOSS / Reuters"),
    (21, "Saudi-led coalition intercepts 2 Houthi missiles toward Riyadh + a cruise missile", "OFFICIAL", "QNA"),
    (22, "Iraq top court: Baghdad can deploy troops to secure Kurdistan borders", "REPORTED", "Hatha Alyoum"),
    (23, "India condemns Houthi Riyadh strike; 2 Indians injured (strike Tue 24)", "REPORTED", "SRK Bharat"),
    (24, "Nigeria: Tinubu honours 25 victims of 5 Oct NAF crash — flats + ₦100m per military family", "OFFICIAL", "Voice of Nigeria"),
    (25, "Bank of Korea hikes to 3.25% (+25bp); 2026 growth forecast raised to 3.9%", "OFFICIAL", "Yonhap"),
    (26, "Kim calls for wider tactical-nuclear deployment (KCNA reported Thu)", "REPORTED", "Reuters"),
    (27, "Malaysia sues Google for ~$146m", "REPORTED", "SRK Bharat"),
    (28, "India-NZ 2nd Test preview Thu (match starts Fri)", "REPORTED", "EIN Presswire"),
    (29, "Nepal: six law students take university AI detector to Supreme Court", "REPORTED", "Meridian No. 174"),
    (30, "BoJ hawk Tamura: rates must reach neutral 'soon'; even 50bp on the table", "OFFICIAL", "Reuters"),
    (31, "US envoy Sergio Gor meets ISRO chief", "REPORTED", "SRK Bharat"),
    (32, "India agrees in principle to send sports contingent to Pakistan for 2027 SAG", "REPORTED", "SRK Bharat"),
    (33, "Taiwan: BBC Verify — China-linked network behind 500+ AI deepfakes targeting DPP", "REPORTED", "EventGraph"),
    (34, "RNZ 'continuing to manage attempted cyber breach' — Thu follow-up (breach Wed 25)", "OFFICIAL", "Down Under Voices"),
    (35, "Tasmania greyhounds: premier reaffirms phase-out, no funding after 2029", "OFFICIAL", "premier.tas.gov.au"),
    (36, "Air NZ to step up carry-on baggage checks for summer", "REPORTED", "Tourism Ticker / RNZ"),
    (37, "NZ election: special votes counted Thu; official result Fri 14:00; ~399,365 specials", "REPORTED", "Electoral Commission"),
    (38, "Australia dodged Trump's latest tariffs", "REPORTED", "The Squiz"),
    (39, "NBC airs 2025 parade rerun 08:30 ET Thu (100th parade postponed)", "CONFIRMED", "NBC"),
    (40, "Thanksgiving travel: AAA 81.5m travellers; FAA 417,000 flights; 9 NE airport waivers", "REPORTED", "AAA / FAA"),
]
ay = 608
d.text((8, ay), "ALSO ON — STORIES 14-40", font=F(10, True), fill=NAVY)
rows_y = ay + 16
cw, chh = 328, 23
for i, (num, title, bdg, src) in enumerate(textgrid):
    col, row = i % 3, i // 3
    x = 8 + col * (cw + 8); yy = rows_y + row * chh
    d.text((x, yy), f"{num}.", font=F(8, True), fill=RED)
    lines = tw(d, title, F(8), cw - 96)
    d.text((x + 20, yy), lines[0], font=F(8), fill=INK)
    if len(lines) > 1:
        d.text((x + 20, yy + 9), lines[1], font=F(8), fill=INK)
    badge(d, x + cw - 56, yy + 1, bdg, size=6)
    d.text((x + 20, yy + 16) if len(lines) > 1 else (x + 20, yy + 9),
           "SOURCE: " + src, font=F(6), fill=MUT)

# ---------------- MAP + DATE CHECK ----------------
my = 835
d.text((8, my), "WHERE IT HAPPENED — 12 PINS", font=F(10, True), fill=NAVY)
mx, mw, mh = 8, 500, 92
yy = my + 16
d.rectangle([mx, yy, mx + mw, yy + mh], fill=(215, 228, 240), outline=LINE)
# simplified continents
d.polygon([(30, 30 + yy), (120, 22 + yy), (150, 45 + yy), (110, 62 + yy), (50, 58 + yy)], fill=(190, 200, 170))  # N America
d.polygon([(140, 62 + yy), (165, 60 + yy), (160, 85 + yy), (145, 82 + yy)], fill=(190, 200, 170))  # S America
d.polygon([(250, 22 + yy), (300, 18 + yy), (310, 40 + yy), (270, 44 + yy)], fill=(190, 200, 170))  # Europe
d.polygon([(255, 48 + yy), (310, 46 + yy), (320, 75 + yy), (280, 82 + yy)], fill=(190, 200, 170))  # Africa
d.polygon([(320, 20 + yy), (460, 16 + yy), (480, 55 + yy), (420, 72 + yy), (350, 55 + yy)], fill=(190, 200, 170))  # Asia
d.polygon([(430, 72 + yy), (470, 70 + yy), (475, 84 + yy), (440, 86 + yy)], fill=(190, 200, 170))  # Oceania
pins = [(70, 38, "1"), (445, 48, "2"), (275, 30, "4"), (340, 52, "5"), (282, 36, "6"),
        (318, 44, "7"), (292, 66, "11"), (385, 24, "12"), (262, 26, "13"),
        (272, 58, "24"), (420, 28, "25"), (455, 78, "34")]
for px, py, lab in pins:
    d.ellipse([mx + px - 7, yy + py - 7, mx + px + 7, yy + py + 7], fill=RED, outline=(255, 255, 255))
    d.text((mx + px - 3, yy + py - 5), lab, font=F(7, True), fill=(255, 255, 255))
d.text((mx + 4, yy + mh - 11), "Pins match story numbers on this page.", font=F(7), fill=MUT)

# DATE CHECK
dx = 524
d.text((dx, my), "DATE CHECK — NOT THU 26 NOV, SO NOT ON THIS PAGE", font=F(10, True), fill=RED)
d.rectangle([dx, yy, dx + 492, yy + mh], fill=(255, 244, 244), outline=(220, 150, 150))
dc = [
    "Air NZ misses all 434 Heathrow slots — 23 Nov", "US tariffs announced (USTR) — Wed 25 Nov",
    "Hormuz LNG-carrier mine claim — Wed 25 Nov", "US Q3 GDP 4.3% / PCE 3.8% — Wed 25 Nov",
    "Champions League Wed night — Wed 25 Nov", "Sanofi buys Insmed $41bn — Tue 24 Nov",
    "Russia claims 699 drones down — Tue 24 Nov", "Shanghai Politburo purge — Tue 24 Nov",
    "TAIEX +8.99% chip rally — Tue 24 Nov", "DR Congo summons Uganda envoy — Tue 24 Nov",
    "Singapore growth ~6% — Tue 24 Nov", "IPL 2027 auction 1,220 players — Wed 25 Nov",
    "Flipkart CEO steps down — Wed 25 Nov", "EU Parliament 2027 budget — Wed 25 Nov",
    "Macy's parade postponement announced — Wed 25 Nov", "Trump turkey pardon — Tue 24 Nov",
    "Eagles 28-23 / Chiefs 27-24 scores — FABRICATED", "Cowboys 38-21 Eagles — Week 7, Oct 26-27",
]
for i, item in enumerate(dc):
    col, row = i % 2, i // 2
    xx = dx + 6 + col * 244
    d.text((xx, yy + 4 + row * 9), "• " + item, font=F(7), fill=(120, 30, 30))

# ---------------- FOOTER ----------------
fy = 947
d.line([0, fy, W, fy], fill=LINE, width=1)
d.text((8, fy + 5), "BADGE KEY:", font=F(8, True), fill=NAVY)
bx = 78
for lab, desc in [("CONFIRMED", "2+ wires"), ("OFFICIAL", "on the record"),
                  ("REPORTED", "one outlet"), ("CLAIM", "one side says")]:
    w_ = badge(d, bx, fy + 5, lab, size=7)
    d.text((bx + w_ + 4, fy + 6), desc, font=F(7), fill=MUT)
    bx += w_ + 4 + int(d.textlength(desc, font=F(7))) + 14
d.text((8, fy + 22), "SOURCES: AP · Reuters · UEFA.com · Chess.com · QNA · Yonhap · CNE · NBC · AAA/FAA · official statements (see story tags).", font=F(7), fill=MUT)
d.text((8, fy + 32), "Market figures are Thu 26 Nov CLOSES. NFL: all three Thanksgiving games FINAL — Bears 39-35 Lions; Eagles 39-38 Cowboys", font=F(7), fill=MUT)
d.text((8, fy + 42), "(Elliott 59-yd FG, 0:07 left); Bills 13-10 Chiefs (Bass 57-yd FG as time expired).", font=F(7), fill=MUT)
d.text((8, fy + 56), "40 STORIES · 7 REGIONS · THURSDAY 26 NOVEMBER 2026 · EDITION 04:42 UTC", font=F(8, True), fill=NAVY)

img.save("/home/hatch/workspace/makefun/entries/news-image-20261126/entry.png", optimize=True)
print("saved")
