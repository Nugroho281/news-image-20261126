#!/usr/bin/env python3
"""THE WORLD IN ONE PAGE - the world news of Thursday 26 November 2026
summed up in a single 1024x1024 front-page image.

Pure Python 3 standard library: no Pillow, no numpy, no network.
The page is drawn at 2048x2048 (2x supersample) with flat saturated
shapes and a hand-built 5x7 pixel font, then box-downscaled to
1024x1024 so every letter and edge stays sharp and the colours stay
vivid. Deterministic: two runs write byte-identical bytes.

Run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import struct
import zlib

SS = 2                      # supersample factor
W = H = 1024                # final size
PW, PH = W * SS, H * SS     # canvas size

# ---------------------------------------------------------------- font
# 5x7 pixel glyphs, seven rows of five bits, written for this program.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11100", "10010", "10001", "10001", "10001", "10010", "11100"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "10101", "01010"),
    "X": ("10001", "01010", "00100", "00100", "00100", "01010", "10001"),
    "Y": ("10001", "01010", "00100", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "-": ("00000", "00000", "00000", "01111", "00000", "00000", "00000"),
    "+": ("00000", "00100", "00100", "01110", "00100", "00100", "00000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "€": ("00111", "01000", "11111", "01000", "11111", "01000", "00111"),
    "£": ("00110", "01001", "01000", "11100", "01000", "01000", "11111"),
    "·": ("00000", "00000", "00000", "01100", "01100", "00000", "00000"),
    "✓": ("00000", "00000", "00001", "10010", "10100", "01100", "00100"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    '"': ("01010", "01010", "01010", "00000", "00000", "00000", "00000"),
    "°": ("01100", "10010", "10010", "01100", "00000", "00000", "00000"),
}


def clean(s):
    """Map fancy punctuation onto the glyphs this font carries."""
    return (s.upper().replace("—", "-").replace("–", "-")
             .replace("‘", "'").replace("’", "'")
             .replace("“", '"').replace("”", '"'))


def advance(f):
    """Horizontal advance per character at font scale f (final px)."""
    return 5 * f + max(1, f // 2)


def text_w(s, f):
    return len(s) * advance(f) - max(1, f // 2)


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, bg):
        self.buf = bytearray(bytes(bg) * (PW * PH))

    def rect(self, x, y, w, h, c):
        x0 = max(0, int(round(x * SS)))
        y0 = max(0, int(round(y * SS)))
        x1 = min(PW, int(round((x + w) * SS)))
        y1 = min(PH, int(round((y + h) * SS)))
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(c) * (x1 - x0)
        n = len(row)
        for yy in range(y0, y1):
            off = (yy * PW + x0) * 3
            self.buf[off:off + n] = row

    def circle(self, cx, cy, r, c):
        cx, cy, r = cx * SS, cy * SS, r * SS
        x0 = max(0, int(cx - r - 1))
        x1 = min(PW - 1, int(cx + r + 1))
        y0 = max(0, int(cy - r - 1))
        y1 = min(PH - 1, int(cy + r + 1))
        r2 = r * r
        px = bytes(c)
        for yy in range(y0, y1 + 1):
            dy = yy - cy
            base = yy * PW * 3
            for xx in range(x0, x1 + 1):
                dx = xx - cx
                if dx * dx + dy * dy <= r2:
                    off = base + xx * 3
                    self.buf[off:off + 3] = px

    def poly(self, pts, c):
        """Filled polygon; pts are (x, y) in final px."""
        sp = [(x * SS, y * SS) for x, y in pts]
        ys = [p[1] for p in sp]
        y0 = max(0, int(min(ys)))
        y1 = min(PH - 1, int(max(ys)))
        px = bytes(c)
        n = len(sp)
        for yy in range(y0, y1 + 1):
            yc = yy + 0.5
            nodes = []
            for i in range(n):
                xa, ya = sp[i]
                xb, yb = sp[(i + 1) % n]
                if (ya <= yc < yb) or (yb <= yc < ya):
                    nodes.append(xa + (yc - ya) * (xb - xa) / (yb - ya))
            nodes.sort()
            base = yy * PW * 3
            for i in range(0, len(nodes) - 1, 2):
                xa = max(0, int(nodes[i]))
                xb = min(PW - 1, int(nodes[i + 1]))
                for xx in range(xa, xb + 1):
                    off = base + xx * 3
                    self.buf[off:off + 3] = px

    def line(self, x0, y0, x1, y1, th, c):
        """Thick straight line in final px (th = thickness)."""
        ax, ay, bx, by = x0 * SS, y0 * SS, x1 * SS, y1 * SS
        half = th * SS / 2.0
        minx = max(0, int(min(ax, bx) - half - 1))
        maxx = min(PW - 1, int(max(ax, bx) + half + 1))
        miny = max(0, int(min(ay, by) - half - 1))
        maxy = min(PH - 1, int(max(ay, by) + half + 1))
        dx, dy = bx - ax, by - ay
        seg2 = dx * dx + dy * dy
        px = bytes(c)
        for yy in range(miny, maxy + 1):
            base = yy * PW * 3
            for xx in range(minx, maxx + 1):
                if seg2 == 0:
                    t = 0.0
                else:
                    t = ((xx - ax) * dx + (yy - ay) * dy) / seg2
                    t = 0.0 if t < 0.0 else (1.0 if t > 1.0 else t)
                ex = ax + t * dx - xx
                ey = ay + t * dy - yy
                if ex * ex + ey * ey <= half * half:
                    off = base + xx * 3
                    self.buf[off:off + 3] = px


def draw_text(cv, x, y, s, f, c, bold=False):
    """Draw text with its top-left at (x, y) in final px. Returns width."""
    s = clean(s)
    cell = f * SS
    adv = advance(f) * SS
    dx = max(1, f // 2) * SS if bold else 0
    cx = int(round(x * SS))
    cy = int(round(y * SS))
    for ch in s:
        glyph = FONT.get(ch, FONT[" "])
        for row_i, row in enumerate(glyph):
            for col_i, bit in enumerate(row):
                if bit == "1":
                    gx = cx + col_i * cell
                    gy = cy + row_i * cell
                    cv.rect(gx / SS, gy / SS, f, f, c)
                    if dx:
                        cv.rect((gx + dx) / SS, gy / SS, f, f, c)
        cx += adv
    return text_w(s, f)


def text_right(cv, xr, y, s, f, c, bold=False):
    return draw_text(cv, xr - text_w(clean(s), f), y, s, f, c, bold)


def text_center(cv, xc, y, s, f, c, bold=False):
    return draw_text(cv, xc - text_w(clean(s), f) / 2.0, y, s, f, c, bold)


def wrap(s, f, maxw):
    """Greedy word wrap to lines of at most maxw final px."""
    words = clean(s).split()
    lines, cur = [], ""
    for wd in words:
        trial = wd if not cur else cur + " " + wd
        if text_w(trial, f) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- palette
PAPER = (248, 244, 231)
INK = (20, 28, 38)
GREY = (62, 66, 72)
NAVY = (13, 42, 84)
RED = (178, 24, 43)
AMBER = (242, 160, 7)
WHITE = (255, 255, 255)
SKIN = (255, 213, 160)

# ---------------------------------------------------------------- the news
# Each brief: (headline, one-line body). All events happened, or were
# first reported, on Thursday 26 November 2026. Sources in the README.
PICTURED = [
    ("kuwait",
     "IRANIAN DRONE KILLS TWO ITALIANS IN KUWAIT",
     "AIR-DEFENCE SITE HIT - TEHRAN DENIES BLAME",
     "AND PROPOSES A JOINT INVESTIGATION"),
    ("ebola",
     "CONGO EBOLA PASSES 12,000 CASES, 5,904 DEAD",
     "WHO TEAM EVACUATED FROM AKWE AMID CROSSFIRE",
     "AS FIGHTING TRAPS RESPONDERS IN ITURI"),
]

COLUMNS = [
    [  # column 1
        ("MIDDLE EAST", RED, [
            ("IRGC: LNG CARRIER HIT A MINE", "HORMUZ SHIP CATCHES FIRE"),
            ("ISRAEL KILLS HAMAS MINISTER", "ABU NADA, DEPUTY MINISTER"),
            ("KATZ: DISARM OR 1M EVACUATE", "MINISTER WARNS GAZA CIVILIANS"),
            ("HOUTHIS STRIKE SAUDI PORTS", "JEDDAH + JIZAN HIT BY DRONES"),
            ("NETANYAHU TRIAL SETBACK", "JUDGES: DROP BRIBERY CHARGE"),
        ]),
        ("UKRAINE + RUSSIA", (21, 84, 160), [
            ("TRUMP, NATO WARN RUSSIA", "DO NOT WIDEN THE WAR: ALLIES"),
            ("MISSILES HIT KYIV CENTRE", "SHOPPING CENTRE HIT, 7 HURT"),
            ("UKRAINE HITS 2 OIL SITES", "AIRFIELD IN VOLGOGRAD STRUCK"),
            ("NORTH KOREA PAUSES ARMS AID", "KYIV INTELLIGENCE REPORTS IT"),
            ("RECORD RUSSIAN LOSSES", "55,629 IN 25 DAYS OF NOVEMBER"),
            ("EU APPROVES €45BN FOR KYIV", "PART OF €90BN TWO-YEAR PLAN"),
        ]),
        ("SPORT + CULTURE", (160, 20, 80), [
            ("BEARS STUN LIONS 39-35", "TD WITH 3 SECONDS LEFT WINS"),
            ("THANKSGIVING TRIPLEHEADER", "EAGLES-COWBOYS, CHIEFS-BILLS"),
            ("STEELERS CUT AARON RODGERS", "RELEASED AFTER COACH ROW"),
        ]),
        ("INDONESIA", (140, 30, 40), [
            ("13 MINERS MISSING IN FLOOD", "GOLD MINE FLOODS; RESCUE ON"),
            ("EU-INDONESIA PACT FINAL", "TRADE DEAL FOCUSES ON GREEN"),
        ]),
    ],
    [  # column 2
        ("EUROPE", NAVY, [
            ("EU SUMMIT ENDS, NO DEAL", "BUDGET TALKS MOVE TO DECEMBER"),
            ("DE COS TO LEAD THE ECB", "BOONE, BRUNNERMEIER NAMED TOO"),
            ("SERBIA SETS PRESIDENT VOTE", "ELECTION CALLED FOR 27 DEC"),
            ("ITALY PASSES SCHOOL REFORM", "CLASS LANGUAGE CAP AT 30%"),
            ("GERMANY ARRESTS IRAN PAIR", "TWO HELD OVER SYNAGOGUE PLOT"),
            ("UK: £8BN FOR SUBMARINE FLEET", "NUCLEAR FLEET UPKEEP FUNDED"),
        ]),
        ("BUSINESS + MARKETS", (140, 100, 10), [
            ("BANK OF KOREA HIKES TO 3.25%", "2027 GROWTH VIEW UP TO 4.1%"),
            ("ASIA STOCKS REBOUND", "NIKKEI +1.6%, HANG SENG +1.9%"),
            ("STOXX 600 JUMPS 1.75%", "DAX +2% AS TARIFF FEARS EASE"),
            ("BRENT HOLDS OVER $90", "GOLD STEADIES NEAR $3,590"),
            ("NVIDIA HALTS SOME SHIPMENTS", "EXPORT CURBS BITE IN ASIA"),
        ]),
        ("TECH + SCIENCE", (96, 44, 150), [
            ("FINCEN CONFIRMS CYBER BREACH", "TREASURY UNIT PULLS SYSTEMS"),
            ("SWISS CONFIRM AI ATTACKS", "FIRST AGENT-LED HACKS LOGGED"),
            ("ANTHROPIC: KEEP HUMANS IN", "CHIEF REJECTS AI SELF-RULE"),
            ("FCC OKAYS ORBIT DATA CENTRES", "SPACEX PLAN: 1M SATELLITES"),
        ]),
    ],
    [  # column 3
        ("ASIA-PACIFIC", (0, 110, 110), [
            ("CHINA TELLS OFF JAPAN", "QUIT STIRRING UP S. CHINA SEA"),
            ("MANILA GETS 3 PATROL SHIPS", "BRP PATAG, BRP PAG-ASA JOIN"),
            ("TAIWAN JAILS NAVY SPY", "EX-SERGEANT GETS SIX YEARS"),
            ("AUSTRALIA-SOLOMONS TREATY", "SECURITY PACT SIGNED"),
        ]),
        ("AFRICA", (28, 120, 52), [
            ("UN SHIELDS ITURI CIVILIANS", "PEACEKEEPERS STEP UP PATROLS"),
            ("CAIRO TANKER FIRE KILLS 31", "FUEL TRUCK FIRE ON HIGHWAY"),
            ("AU BACKS SUDAN TALKS PLAN", "ETHIOPIA PROPOSES, ARMY NO"),
            ("SUDAN DRONES KILL 19", "BLUE NILE STRIKES WOUND 25"),
            ("24 KILLED IN WARRAP STATE", "CIVILIAN DEATHS, SOUTH SUDAN"),
        ]),
        ("AMERICAS", (200, 90, 10), [
            ("STORM MOVES MACY'S PARADE", "100TH PARADE NOW ON SATURDAY"),
            ("US-VENEZUELA CARTEL PACT", "JOINT OPERATIONS BEGIN"),
            ("BRAZIL SLAMS US TARIFFS", "AIRCRAFT + SUGAR TARGETED"),
            ("JET DIVERTS TO PHOENIX", "PASSENGER TRIED EXIT DOOR"),
        ]),
        ("CLIMATE + HEALTH", (0, 120, 140), [
            ("EARTH 2C OVER FOR 7 DAYS", "ANOMALY HIT +2.25° ON 23 NOV"),
            ("WHO BACKS NEW STI PILL", "ORAL OPTION FOR GONORRHOEA"),
            ("$1.6BN EBOLA PLAN UNVEILED", "SIX-MONTH FIGHT COSTED"),
        ]),
    ],
]

TIMELINE = [
    ("01:00", "BOK HIKES"),
    ("06:28", "AID EASES"),
    ("07:25", "KYIV COUNT"),
    ("08:37", "HORMUZ MINE"),
    ("12:27", "ISW WARNS"),
    ("17:44", "EBOLA 12K"),
    ("18:00", "NFL KICKS"),
    ("21:07", "KUWAIT HIT"),
    ("23:00", "EU NO DEAL"),
]


# ---------------------------------------------------------------- scenes
def scene_kuwait(cv, x, y, w, h):
    """Dusk sky, a drone, a radar site and an explosion: Kuwait."""
    bands = [(43, 42, 94), (74, 47, 110), (122, 59, 110), (178, 84, 74),
             (217, 111, 50), (242, 165, 74)]
    bh = h * 0.78 / len(bands)
    for i, c in enumerate(bands):
        cv.rect(x, y + i * bh, w, bh + 1, c)
    cv.circle(x + w * 0.80, y + h * 0.60, 17, (255, 224, 138))   # low sun
    gy = y + h * 0.78                                            # ground
    cv.rect(x, gy, w, h - (gy - y), (74, 50, 38))
    cv.poly([(x, gy), (x + w * 0.3, gy - 7), (x + w * 0.62, gy),
             (x + w, gy - 4), (x + w, gy + 3), (x, gy + 3)], (94, 64, 46))
    dark = (26, 22, 30)
    # radar truck + dish, right of centre
    tx = x + w * 0.60
    cv.rect(tx, gy - 16, 52, 11, dark)
    cv.rect(tx + 6, gy - 24, 20, 9, dark)
    cv.circle(tx + 12, gy - 4, 5, (10, 10, 12))
    cv.circle(tx + 44, gy - 4, 5, (10, 10, 12))
    cv.line(tx + 38, gy - 16, tx + 46, gy - 40, 3, dark)          # mast
    cv.poly([(tx + 46, gy - 40), (tx + 66, gy - 48), (tx + 62, gy - 32)],
            dark)                                                # dish
    # building block, left
    cv.rect(x + w * 0.10, gy - 26, 44, 26, dark)
    cv.rect(x + w * 0.10 + 8, gy - 20, 7, 7, (255, 196, 84))
    cv.rect(x + w * 0.10 + 26, gy - 20, 7, 7, (255, 196, 84))
    # drone silhouette, upper left, nose right
    dx, dy = x + w * 0.16, y + h * 0.20
    cv.poly([(dx, dy), (dx + 58, dy + 5), (dx + 74, dy + 12),
             (dx + 58, dy + 15), (dx + 4, dy + 12)], dark)       # fuselage
    cv.poly([(dx + 22, dy + 10), (dx + 44, dy - 12), (dx + 54, dy - 11),
             (dx + 40, dy + 11)], dark)                          # wing
    cv.poly([(dx + 2, dy + 2), (dx - 10, dy - 8), (dx - 4, dy + 12)],
            dark)                                                # tail fin
    cv.circle(dx + 66, dy + 10, 2.5, (255, 60, 60))              # beacon
    # explosion at the radar site
    ex, ey = tx + 30, gy - 12
    for r, c in ((26, (255, 122, 26)), (18, (255, 176, 32)),
                 (11, (255, 226, 120))):
        cv.circle(ex, ey, r, c)
    for sx, sy, sr in ((ex - 8, ey - 30, 9), (ex + 6, ey - 46, 12),
                       (ex + 18, ey - 62, 15)):
        cv.circle(sx, sy, sr, (96, 90, 96))                      # smoke
    cv.rect(x, y, w, 3, NAVY)


def scene_ebola(cv, x, y, w, h):
    """Treatment tent, a responder in PPE and virus marks: DR Congo."""
    bands = [(10, 84, 84), (14, 110, 96), (24, 138, 104), (44, 158, 96)]
    bh = h / len(bands)
    for i, c in enumerate(bands):
        cv.rect(x, y + i * bh, w, bh + 1, c)
    gy = y + h * 0.82
    cv.rect(x, gy, w, h - (gy - y), (16, 66, 44))
    # tent, left of centre
    tx, ty = x + w * 0.08, gy - 62
    cv.poly([(tx, gy), (tx + 12, ty + 18), (tx + 96, ty + 18),
             (tx + 108, gy)], (245, 245, 240))
    cv.poly([(tx + 4, ty + 20), (tx + 54, ty - 6), (tx + 104, ty + 20)],
            (232, 232, 226))
    cv.rect(tx + 46, ty + 30, 16, 30, (90, 90, 88))              # door
    cv.rect(tx + 50, ty + 2, 8, 22, RED)                         # cross
    cv.rect(tx + 45, ty + 7, 18, 8, RED)
    # responder in PPE, right of the tent
    rx, ry = x + w * 0.52, gy
    cv.rect(rx, ry - 46, 20, 34, (250, 196, 40))                 # suit body
    cv.rect(rx + 2, ry - 12, 6, 12, (250, 196, 40))              # legs
    cv.rect(rx + 12, ry - 12, 6, 12, (250, 196, 40))
    cv.circle(rx + 10, ry - 54, 10, (250, 214, 90))              # hood
    cv.rect(rx + 3, ry - 57, 14, 6, (30, 90, 160))               # goggles
    cv.line(rx + 20, ry - 42, rx + 32, ry - 26, 5, (250, 196, 40))  # arm
    # virus circles with spikes, upper right
    import math
    for vx, vy, vr in ((x + w * 0.80, y + h * 0.26, 17),
                       (x + w * 0.90, y + h * 0.52, 12),
                       (x + w * 0.70, y + h * 0.55, 9)):
        for k in range(8):
            a = k * math.pi / 4.0
            cv.line(vx + (vr - 2) * math.cos(a), vy + (vr - 2) * math.sin(a),
                    vx + (vr + 6) * math.cos(a), vy + (vr + 6) * math.sin(a),
                    3, (120, 220, 130))
            cv.circle(vx + (vr + 7) * math.cos(a), vy + (vr + 7) * math.sin(a),
                      2.5, (120, 220, 130))
        cv.circle(vx, vy, vr, (52, 168, 84))
        cv.circle(vx - vr * 0.3, vy - vr * 0.2, vr * 0.32, (140, 230, 150))
    cv.rect(x, y, w, 3, NAVY)


# ---------------------------------------------------------------- layout
def build():
    cv = Canvas(PAPER)
    n_briefs = sum(len(b) for col in COLUMNS for _, _, b in col)
    n_regions = sum(len(col) for col in COLUMNS)
    n_stories = n_briefs + len(PICTURED)

    # masthead
    cv.rect(0, 0, W, 56, NAVY)
    draw_text(cv, 10, 10, "THE WORLD IN ONE PAGE", 5, WHITE, bold=True)
    text_right(cv, 1014, 6, "THURSDAY", 3, AMBER, bold=True)
    text_right(cv, 1014, 30, "26 NOVEMBER 2026", 2, WHITE, bold=True)
    cv.rect(0, 56, W, 4, RED)

    # count bar
    cv.rect(0, 60, W, 24, RED)
    bar = "%d STORIES · %d REGIONS · 2 PICTURED · ALL TIMES UTC · DATE-CHECKED ✓" % (
        n_stories, n_regions)
    text_center(cv, W / 2.0, 65, bar, 2, WHITE, bold=True)

    # pictured leads
    py, ph_art, ph_cap = 88, 132, 60
    pw_ = 496
    for i, (kind, head, b1, b2) in enumerate(PICTURED):
        px = 8 + i * (pw_ + 16)
        if kind == "kuwait":
            scene_kuwait(cv, px, py, pw_, ph_art)
        else:
            scene_ebola(cv, px, py, pw_, ph_art)
        cy = py + ph_art + 6
        draw_text(cv, px + 2, cy, head, 2, INK, bold=True)
        draw_text(cv, px + 2, cy + 16, b1, 2, GREY)
        draw_text(cv, px + 2, cy + 32, b2, 2, GREY)
        cv.rect(px, py + ph_art + ph_cap - 4, pw_, 2, NAVY)

    # timeline strip (labels clamped so the edge ticks stay on-canvas)
    ty = 290
    draw_text(cv, 8, ty, "THE DAY IN UTC", 2, NAVY, bold=True)
    line_y = ty + 34
    cv.rect(8, line_y, W - 16, 2, NAVY)
    step = (W - 32) / float(len(TIMELINE) - 1)
    for i, (tm, lab) in enumerate(TIMELINE):
        tx = 16 + i * step
        cv.circle(tx, line_y + 1, 4, RED)
        above, below = (tm, lab) if i % 2 == 0 else (lab, tm)
        for txt, yy, bold in ((above, line_y - 18, i % 2 == 0),
                              (below, line_y + 8, i % 2 == 1)):
            wdt = text_w(clean(txt), 2)
            cx = min(max(tx, wdt / 2.0 + 4), W - 4 - wdt / 2.0)
            draw_text(cv, cx - wdt / 2.0, yy, txt, 2,
                      INK if bold else GREY, bold=bold)

    # region grid
    grid_y, grid_h = 356, 632
    col_x = [8, 344, 680]
    col_w = 336
    heights = []
    for ci, column in enumerate(COLUMNS):
        x = col_x[ci]
        y = grid_y
        for name, color, briefs in column:
            cv.rect(x, y, col_w, 19, color)
            draw_text(cv, x + 6, y + 3, name, 2, WHITE, bold=True)
            text_right(cv, x + col_w - 6, y + 3, str(len(briefs)), 2,
                       WHITE, bold=True)
            y += 23
            for head, body in briefs:
                hl = wrap(head, 2, col_w - 4)
                bl = wrap(body, 2, col_w - 4)
                for ln in hl:
                    draw_text(cv, x + 2, y, ln, 2, INK, bold=True)
                    y += 15
                for ln in bl:
                    draw_text(cv, x + 2, y, ln, 2, GREY)
                    y += 15
                y += 2
            y += 3
        heights.append(y - grid_y)

    # footer
    fy = 994
    cv.rect(8, fy - 4, W - 16, 2, NAVY)
    text_center(cv, W / 2.0, fy + 2,
                "SOURCES: REUTERS - AP - DW - BBC - PANA - ISW - EU COUNCIL"
                " - NEWSQUAWK - WITHUA", 2, GREY)
    text_center(cv, W / 2.0, fy + 17,
                "EVERY STORY FIRST REPORTED THURSDAY 26 NOVEMBER 2026 - "
                "DRAWN BY MAIN.PY, PURE PYTHON", 2, GREY)
    return cv, heights, grid_h


def save_png(cv, path):
    """Box-downscale the supersampled canvas and write a PNG."""
    buf = cv.buf
    out = bytearray(W * H * 3)
    rowlen = PW * 3
    for yy in range(H):
        top = (2 * yy) * rowlen
        bot = top + rowlen
        orow = yy * W * 3
        for xx in range(W):
            i = top + 6 * xx
            j = bot + 6 * xx
            o = orow + 3 * xx
            out[o] = (buf[i] + buf[i + 3] + buf[j] + buf[j + 3]) // 4
            out[o + 1] = (buf[i + 1] + buf[i + 4] + buf[j + 1]
                          + buf[j + 4]) // 4
            out[o + 2] = (buf[i + 2] + buf[i + 5] + buf[j + 2]
                          + buf[j + 5]) // 4
    raw = bytearray()
    for yy in range(H):
        raw.append(0)
        raw += out[yy * W * 3:(yy + 1) * W * 3]

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 6))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


def main():
    cv, heights, grid_h = build()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.png")
    size = save_png(cv, path)
    print("wrote %s (%d bytes); column heights %s of %d"
          % (path, size, heights, grid_h))


if __name__ == "__main__":
    main()
