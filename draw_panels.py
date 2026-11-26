"""Code-drawn flat-vector illustrations for the 26 Nov 2026 front page.

Every panel is drawn with PIL primitives only (rectangles, ellipses,
polygons, lines) - no photos, no AI image generation, no gradients,
no text inside the illustrations. Deterministic: fixed coordinates,
no randomness, no network. Palette matches the page: cream paper,
navy, red, gold, teal, orange, blue, green.

Lead panels are 317x148; small-story panels are 156x40 (wide, short
bands - each scene is one bold symbol on a flat background).

Lead lesson from 24 Nov v3: the three lead panels carry the page, so
they are drawn big, dense and dramatic - a storm-lashed New York
skyline with a grounded parade balloon, a Tokyo market scene with a
tower and rising bars, and a basketball dunk scene. No small,
diagram-like subjects.
"""

import math

from PIL import Image, ImageDraw

CREAM = (250, 244, 228)
NAVY = (13, 32, 61)
SKY = (20, 48, 88)
SEA = (16, 48, 84)
DARK = (8, 20, 40)
RED = (178, 34, 34)
GOLD = (232, 176, 44)
GOLD_D = (210, 150, 30)
TEAL = (0, 128, 128)
TEAL_D = (0, 96, 104)
ORANGE = (214, 120, 20)
ORANGE_R = (220, 80, 30)
BLUE = (40, 90, 160)
GREEN = (60, 140, 70)
GREEN_D = (34, 100, 52)
BROWN = (122, 72, 32)
WHITE = (255, 255, 255)
INK = (25, 25, 25)
PALE = (255, 214, 110)
BUILD = (238, 232, 214)
BUILD_D = (216, 208, 186)
GREY = (120, 125, 135)


def _star(d, cx, cy, r, color):
    """Small 4-point star."""
    q = max(1, int(r * 0.28))
    d.polygon([(cx, cy - r), (cx + q, cy - q), (cx + r, cy),
               (cx + q, cy + q), (cx, cy + r), (cx - q, cy + q),
               (cx - r, cy), (cx - q, cy - q)], fill=color)


def _arrow(d, x0, y0, x1, y1, width, color):
    """Thick arrow from (x0, y0) to (x1, y1) with a head."""
    d.line([(x0, y0), (x1, y1)], fill=color, width=width)
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    px, py = -uy, ux
    bx, by = x1 - 26 * ux, y1 - 26 * uy
    hw = 13
    d.polygon([(x1 + 6 * ux, y1 + 6 * uy),
               (bx + hw * px, by + hw * py),
               (bx - hw * px, by - hw * py)], fill=color)


def _ball(d, cx, cy, r):
    """Soccer ball: white circle, black centre pentagon, small patches."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE,
              outline=INK, width=1)
    pts = []
    for k in range(5):
        a = math.radians(-90 + k * 72)
        pts.append((cx + 0.38 * r * math.cos(a),
                    cy + 0.38 * r * math.sin(a)))
    d.polygon(pts, fill=INK)
    for (px, py) in [(cx - r, cy - 2), (cx + r, cy - 2), (cx, cy + r)]:
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=INK)


# ------------------------------------------------------------------ leads
def lead_storm():
    """Thanksgiving nor'easter over New York: storm clouds, rain, a
    lit skyline and a big grounded parade balloon (317x148)."""
    img = Image.new("RGB", (317, 148), SKY)
    d = ImageDraw.Draw(img)
    # storm clouds, dark grey, top
    for (ex, ey, er) in [(40, 18, 34), (90, 10, 28), (150, 20, 36),
                         (210, 12, 30), (270, 18, 32), (310, 8, 24)]:
        d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(52, 62, 80))
    # diagonal rain streaks
    for (rx, ry) in [(20, 30), (60, 44), (110, 30), (160, 48), (210, 34),
                     (260, 46), (300, 30), (40, 70), (140, 66), (240, 70)]:
        d.line([(rx, ry), (rx - 6, ry + 14)], fill=(170, 190, 215), width=2)
    # skyline, back row, dark
    for (bx, bw, bh) in [(0, 34, 62), (38, 26, 78), (150, 30, 70),
                         (184, 24, 58), (260, 30, 66), (292, 25, 54)]:
        d.rectangle([bx, 148 - bh, bx + bw, 148], fill=DARK)
    # Empire State Building, centre, with spire and lit windows
    d.rectangle([104, 52, 146, 148], fill=(24, 38, 66))
    d.polygon([(104, 52), (125, 30), (146, 52)], fill=(24, 38, 66))
    d.line([(125, 30), (125, 16)], fill=GOLD, width=3)
    d.ellipse([121, 12, 129, 20], fill=GOLD)
    for wy in (62, 76, 90, 104, 118, 132):
        for wx in (110, 122, 134):
            d.rectangle([wx, wy, wx + 5, wy + 6], fill=PALE)
    # front row windows on the other blocks
    for (bx, bw) in [(0, 34), (38, 26), (150, 30), (184, 24), (260, 30)]:
        for wy in (110, 124, 138):
            for wx in (bx + 5, bx + 15):
                if wx + 4 <= bx + bw - 3:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=PALE)
    # grounded parade balloon: big cream sphere with red vertical
    # stripes, netting lines and a tail ribbon, held down by ropes
    d.ellipse([196, 58, 292, 122], fill=CREAM, outline=NAVY, width=2)
    d.line([(228, 66), (228, 114)], fill=RED, width=3)
    d.line([(260, 66), (260, 114)], fill=RED, width=3)
    d.polygon([(244, 122), (236, 134), (252, 134)], fill=RED)
    # netting lines over the balloon
    d.line([(196, 90), (292, 90)], fill=NAVY, width=1)
    d.line([(244, 58), (244, 122)], fill=NAVY, width=1)
    # ropes down to handlers on the street
    d.line([(210, 120), (196, 148)], fill=CREAM, width=2)
    d.line([(244, 122), (244, 148)], fill=CREAM, width=2)
    d.line([(280, 120), (292, 148)], fill=CREAM, width=2)
    # street
    d.rectangle([0, 140, 317, 148], fill=DARK)
    # three handlers holding ropes
    for (fx, fy) in [(196, 146), (244, 147), (292, 146)]:
        d.ellipse([fx - 3, fy - 10, fx + 3, fy - 4], fill=CREAM)
        d.polygon([(fx - 4, fy - 4), (fx + 4, fy - 4),
                   (fx + 5, fy + 4), (fx - 5, fy + 4)], fill=CREAM)
    return img


def lead_asia():
    """Tokyo market morning: Tokyo Tower, rising gold bars and a big
    up arrow under a dawn sky (317x148)."""
    img = Image.new("RGB", (317, 148), NAVY)
    d = ImageDraw.Draw(img)
    # dawn sun + horizon bands
    d.ellipse([238, 12, 276, 50], fill=GOLD)
    d.rectangle([0, 104, 317, 118], fill=(30, 60, 110))
    d.rectangle([0, 118, 317, 128], fill=GOLD_D)
    d.rectangle([0, 128, 317, 148], fill=DARK)
    # Tokyo Tower, left: orange lattice tower
    d.polygon([(28, 128), (48, 20), (56, 20), (76, 128)], fill=ORANGE_R)
    d.polygon([(36, 128), (52, 20), (56, 20), (68, 128)], fill=(150, 50, 20))
    for y in (44, 66, 88, 108):
        d.line([(30 + (128 - y) * 0.19, y), (74 - (128 - y) * 0.19, y)],
               fill=CREAM, width=2)
    d.rectangle([44, 20, 60, 30], fill=CREAM)
    d.line([(52, 20), (52, 8)], fill=CREAM, width=2)
    d.ellipse([49, 4, 55, 10], fill=RED)
    # rising bar chart, centre-right
    for (bx, bh, c) in [(104, 26, RED), (128, 40, NAVY),
                        (152, 34, GOLD), (176, 56, GREEN),
                        (200, 74, GOLD), (224, 92, GREEN)]:
        d.rectangle([bx, 128 - bh, bx + 18, 128], fill=c,
                    outline=CREAM, width=1)
    # baseline
    d.line([(96, 128), (252, 128)], fill=CREAM, width=2)
    # big gold up arrow over the bars
    _arrow(d, 252, 118, 300, 44, 6, GOLD)
    # small stars
    for (sx, sy, r) in [(120, 16, 2), (170, 30, 2), (210, 14, 2),
                        (300, 90, 2), (90, 60, 2)]:
        _star(d, sx, sy, r, WHITE)
    return img


def lead_sixers():
    """Basketball night: dunking player, hoop and ball in a packed
    arena (317x148)."""
    img = Image.new("RGB", (317, 148), NAVY)
    d = ImageDraw.Draw(img)
    # arena crowd dots, top
    for (cx, cy, c) in [(20, 12, RED), (60, 20, GOLD), (110, 10, CREAM),
                        (160, 18, BLUE), (210, 12, GOLD), (260, 20, RED),
                        (300, 12, CREAM), (40, 30, BLUE), (140, 28, RED),
                        (230, 30, CREAM), (285, 32, GOLD)]:
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=c)
    # court floor
    d.rectangle([0, 118, 317, 148], fill=ORANGE)
    d.line([(0, 118), (317, 118)], fill=CREAM, width=2)
    d.ellipse([110, 118, 210, 148], outline=CREAM, width=2)
    # hoop, right: backboard, rim, net
    d.rectangle([262, 26, 296, 62], fill=WHITE, outline=NAVY, width=2)
    d.rectangle([272, 36, 286, 50], fill=NAVY)
    d.ellipse([258, 62, 290, 70], outline=RED, width=3)
    d.line([(262, 68), (270, 92)], fill=CREAM, width=1)
    d.line([(286, 68), (278, 92)], fill=CREAM, width=1)
    d.line([(270, 92), (278, 92)], fill=CREAM, width=1)
    d.line([(262, 68), (286, 68)], fill=CREAM, width=1)
    # pole
    d.line([(296, 62), (296, 118)], fill=GREY, width=4)
    # dunking player, centre-left, red jersey
    d.ellipse([120, 34, 136, 50], fill=(200, 150, 110))
    d.polygon([(118, 50), (140, 50), (146, 82), (112, 82)], fill=RED)
    d.polygon([(138, 52), (168, 30), (172, 36), (144, 60)], fill=(200, 150, 110))
    d.polygon([(120, 52), (96, 66), (100, 72), (122, 60)], fill=(200, 150, 110))
    d.polygon([(116, 82), (122, 82), (118, 112), (110, 112)], fill=NAVY)
    d.polygon([(134, 82), (140, 82), (148, 112), (140, 112)], fill=NAVY)
    # ball above the rim, mid-dunk
    d.ellipse([168, 18, 190, 40], fill=(120, 60, 20), outline=INK, width=1)
    d.line([(168, 29), (190, 29)], fill=INK, width=1)
    d.line([(179, 18), (179, 40)], fill=INK, width=1)
    # second player watching, left
    d.ellipse([52, 66, 64, 78], fill=(210, 170, 130))
    d.polygon([(50, 78), (66, 78), (70, 108), (46, 108)], fill=BLUE)
    d.polygon([(52, 108), (56, 108), (54, 128), (48, 128)], fill=NAVY)
    d.polygon([(60, 108), (64, 108), (66, 128), (60, 128)], fill=NAVY)
    # loose ball on the floor
    d.ellipse([220, 128, 236, 144], fill=(120, 60, 20), outline=INK, width=1)
    d.line([(220, 136), (236, 136)], fill=INK, width=1)
    return img


LEAD_DRAW = {
    "storm": lead_storm,
    "asia": lead_asia,
    "sixers": lead_sixers,
}


# ------------------------------------------------------------------ small panels (156x40)
def small_europa():
    """Stadium bowl + floodlights + soccer ball, night (156x40)."""
    img = Image.new("RGB", (156, 40), NAVY)
    d = ImageDraw.Draw(img)
    _star(d, 12, 8, 2, WHITE)
    _star(d, 144, 8, 2, GOLD)
    # floodlight pylons
    for fx in (18, 138):
        d.line([(fx, 6), (fx, 16)], fill=GOLD, width=2)
        d.ellipse([fx - 4, 2, fx + 4, 10], fill=GOLD)
    # bowl + pitch
    d.ellipse([20, 8, 136, 44], outline=CREAM, width=2)
    d.ellipse([38, 20, 118, 38], fill=GREEN)
    d.ellipse([38, 20, 118, 38], outline=CREAM, width=1)
    d.line([(78, 20), (78, 38)], fill=CREAM, width=1)
    _ball(d, 78, 12, 7)
    return img


def small_nfl():
    """American football + goalpost on green turf (156x40)."""
    img = Image.new("RGB", (156, 40), GREEN_D)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 30, 156, 40], fill=GREEN)
    # yard lines
    for lx in (24, 56, 88, 120):
        d.line([(lx, 0), (lx, 40)], fill=CREAM, width=1)
    # goalpost, right
    d.line([(138, 8), (138, 40)], fill=GOLD, width=3)
    d.line([(128, 8), (148, 8)], fill=GOLD, width=3)
    d.line([(128, 8), (128, 16)], fill=GOLD, width=2)
    d.line([(148, 8), (148, 16)], fill=GOLD, width=2)
    # football, centre, with laces
    d.ellipse([52, 10, 104, 30], fill=(120, 60, 20), outline=INK, width=1)
    d.line([(70, 20), (86, 20)], fill=WHITE, width=2)
    for lx in (72, 78, 84):
        d.line([(lx, 16), (lx, 24)], fill=WHITE, width=1)
    return img


def small_chess():
    """Chessboard + black king piece (156x40)."""
    img = Image.new("RGB", (156, 40), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 30, 156, 40], fill=(226, 218, 200))
    # 4x4 board, left
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([8 + c * 8, 4 + r * 8, 16 + c * 8, 12 + r * 8],
                            fill=NAVY)
    # king piece, right: base, stem, crown with cross
    d.rectangle([104, 30, 140, 36], fill=NAVY)
    d.polygon([(110, 30), (134, 30), (128, 14), (116, 14)], fill=NAVY)
    d.ellipse([114, 6, 130, 18], fill=NAVY)
    d.line([(122, 0), (122, 8)], fill=NAVY, width=2)
    d.line([(118, 4), (126, 4)], fill=NAVY, width=2)
    # white pawn, centre
    d.ellipse([66, 16, 78, 28], fill=WHITE, outline=NAVY, width=1)
    d.rectangle([62, 28, 82, 32], fill=WHITE, outline=NAVY, width=1)
    d.ellipse([69, 10, 75, 16], fill=WHITE, outline=NAVY, width=1)
    return img


def small_taipo():
    """Three tower blocks with lit windows + candle flame (156x40)."""
    img = Image.new("RGB", (156, 40), DARK)
    d = ImageDraw.Draw(img)
    for (bx, bw, bh) in [(10, 24, 28), (40, 28, 34), (72, 24, 26)]:
        d.rectangle([bx, 40 - bh, bx + bw, 40], fill=(40, 55, 80))
        for wy in (40 - bh + 5, 40 - bh + 13, 40 - bh + 21):
            for wx in (bx + 4, bx + 12, bx + 18):
                if wx + 4 <= bx + bw - 2:
                    d.rectangle([wx, wy, wx + 4, wy + 4], fill=GOLD)
    # candle + flame, right
    d.rectangle([124, 22, 136, 36], fill=WHITE)
    d.polygon([(130, 8), (126, 18), (134, 18)], fill=GOLD)
    d.ellipse([127, 14, 133, 20], fill=ORANGE_R)
    return img


def small_india():
    """India Gate arch + saffron, white and green bands (156x40)."""
    img = Image.new("RGB", (156, 40), CREAM)
    d = ImageDraw.Draw(img)
    # flag bands across the top
    d.rectangle([0, 0, 156, 6], fill=(255, 153, 51))
    d.rectangle([0, 6, 156, 12], fill=WHITE)
    d.rectangle([0, 12, 156, 18], fill=(19, 136, 8))
    # India Gate arch, centre
    d.rectangle([58, 18, 98, 40], fill=BROWN)
    d.rectangle([52, 36, 104, 40], fill=BROWN)
    d.ellipse([70, 24, 86, 40], fill=CREAM)
    d.rectangle([70, 30, 86, 40], fill=CREAM)
    d.rectangle([58, 18, 98, 22], fill=GOLD_D)
    # small dome on top
    d.ellipse([72, 12, 84, 20], fill=BROWN)
    # sun disc, left
    d.ellipse([16, 22, 32, 38], fill=GOLD)
    for k in range(8):
        a = math.radians(k * 45)
        x0 = 24 + 10 * math.cos(a)
        y0 = 30 + 10 * math.sin(a)
        x1 = 24 + 14 * math.cos(a)
        y1 = 30 + 14 * math.sin(a)
        d.line([(x0, y0), (x1, y1)], fill=GOLD, width=2)
    # small flag, right
    d.line([(124, 20), (124, 40)], fill=INK, width=2)
    d.rectangle([124, 20, 146, 28], fill=(255, 153, 51))
    d.rectangle([124, 28, 146, 36], fill=(19, 136, 8))
    return img


def small_cricket():
    """Stumps + red ball + bat on green (156x40)."""
    img = Image.new("RGB", (156, 40), GREEN)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 30, 156, 40], fill=GREEN_D)
    # stumps, centre-left
    for sx in (44, 52, 60):
        d.line([(sx, 10), (sx, 32)], fill=GOLD, width=3)
    d.line([(44, 10), (62, 10)], fill=GOLD, width=2)
    # bat, leaning right
    d.polygon([(92, 4), (100, 6), (88, 34), (80, 32)], fill=CREAM,
              outline=INK)
    d.line([(96, 5), (102, 2)], fill=BROWN, width=3)
    # red ball, right
    d.ellipse([120, 12, 136, 28], fill=RED, outline=INK, width=1)
    d.arc([122, 14, 134, 26], start=200, end=340, fill=WHITE, width=1)
    # crease lines
    d.line([(36, 32), (70, 32)], fill=WHITE, width=1)
    d.line([(20, 36), (140, 36)], fill=WHITE, width=1)
    return img


def small_bok():
    """Gauge dial pointing up-right + small bank building (156x40)."""
    img = Image.new("RGB", (156, 40), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 30, 156, 40], fill=(226, 218, 200))
    d.arc([48, 2, 112, 66], start=180, end=360, fill=NAVY, width=3)
    d.arc([48, 2, 112, 66], start=300, end=360, fill=GOLD, width=3)
    for deg in (180, 210, 240, 270, 300, 330, 360):
        a = math.radians(deg)
        x0 = 80 + 30 * math.cos(a)
        y0 = 34 + 30 * math.sin(a)
        x1 = 80 + 25 * math.cos(a)
        y1 = 34 + 25 * math.sin(a)
        d.line([(x0, y0), (x1, y1)], fill=NAVY, width=2)
    d.line([(80, 34), (102, 12)], fill=RED, width=3)
    d.ellipse([76, 30, 84, 38], fill=NAVY)
    # small bank, left
    d.rectangle([8, 20, 30, 36], fill=NAVY)
    d.polygon([(8, 20), (19, 12), (30, 20)], fill=NAVY)
    for wx in (13, 21):
        d.rectangle([wx, 26, wx + 4, 32], fill=GOLD)
    return img


def small_travel():
    """Airplane + clouds + suitcase tag (156x40)."""
    img = Image.new("RGB", (156, 40), BLUE)
    d = ImageDraw.Draw(img)
    # clouds
    for (ex, ey, er) in [(20, 30, 10), (130, 8, 9), (140, 32, 10)]:
        d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=WHITE)
    # airplane, centre, pointing right
    d.ellipse([48, 14, 108, 26], fill=WHITE, outline=NAVY)
    d.polygon([(108, 18), (124, 20), (108, 24)], fill=WHITE, outline=NAVY)
    d.polygon([(66, 24), (78, 38), (86, 24)], fill=WHITE, outline=NAVY)
    d.polygon([(70, 14), (80, 2), (88, 14)], fill=WHITE, outline=NAVY)
    d.ellipse([96, 17, 102, 23], fill=NAVY)
    # contrail
    d.line([(20, 20), (48, 20)], fill=WHITE, width=2)
    return img


def small_tides():
    """Big wave + tide gauge pole + moon (156x40)."""
    img = Image.new("RGB", (156, 40), NAVY)
    d = ImageDraw.Draw(img)
    # moon
    d.ellipse([126, 4, 142, 20], fill=GOLD)
    d.ellipse([132, 2, 144, 18], fill=NAVY)
    # wave
    d.arc([8, 6, 88, 46], start=180, end=360, fill=WHITE, width=3)
    d.arc([20, 16, 76, 44], start=180, end=360, fill=(170, 200, 230),
          width=2)
    d.rectangle([0, 34, 156, 40], fill=SEA)
    # tide gauge pole, right
    d.line([(108, 4), (108, 40)], fill=CREAM, width=3)
    for gy in (10, 18, 26, 34):
        d.line([(104, gy), (112, gy)], fill=CREAM, width=2)
    d.rectangle([104, 12, 112, 18], fill=RED)
    # small house on the shore, left
    d.rectangle([10, 28, 30, 36], fill=CREAM)
    d.polygon([(10, 28), (20, 20), (30, 28)], fill=RED)
    return img


def small_u17():
    """Gold trophy + soccer ball on green (156x40)."""
    img = Image.new("RGB", (156, 40), GREEN_D)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 30, 156, 40], fill=GREEN)
    # trophy, centre
    d.polygon([(66, 6), (90, 6), (88, 20), (78, 26), (68, 20)], fill=GOLD)
    d.arc([58, 6, 70, 18], start=90, end=270, fill=GOLD, width=3)
    d.arc([86, 6, 98, 18], start=270, end=90, fill=GOLD, width=3)
    d.line([(78, 26), (78, 32)], fill=GOLD, width=4)
    d.rectangle([68, 32, 88, 36], fill=GOLD)
    # ball, left
    _ball(d, 34, 22, 10)
    # ball, right
    _ball(d, 124, 22, 10)
    return img


def small_afc():
    """Floodlight tower + ball + pitch line (156x40)."""
    img = Image.new("RGB", (156, 40), NAVY)
    d = ImageDraw.Draw(img)
    _star(d, 12, 8, 2, WHITE)
    # floodlight tower, left
    d.line([(24, 10), (24, 40)], fill=GREY, width=3)
    d.rectangle([14, 4, 34, 12], fill=GOLD)
    for (lx, ly) in [(17, 7), (24, 7), (31, 7)]:
        d.ellipse([lx - 2, ly - 2, lx + 2, ly + 2], fill=WHITE)
    # light beams
    d.polygon([(24, 12), (70, 36), (90, 36)], fill=(255, 240, 190))
    # pitch + ball, right
    d.rectangle([0, 34, 156, 40], fill=GREEN)
    d.line([(0, 34), (156, 34)], fill=WHITE, width=1)
    _ball(d, 118, 24, 9)
    return img


def small_boj():
    """Gold coin + red up arrow on cream (156x40)."""
    img = Image.new("RGB", (156, 40), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 30, 156, 40], fill=(226, 218, 200))
    # gold coin, left-centre
    d.ellipse([16, 8, 44, 36], fill=GOLD, outline=GOLD_D, width=2)
    d.ellipse([22, 14, 38, 30], fill=GOLD_D)
    d.ellipse([26, 18, 34, 26], fill=GOLD)
    # red up arrow, right
    _arrow(d, 62, 34, 132, 8, 5, RED)
    # small rising bars behind the arrow
    for (bx, bh) in [(66, 8), (80, 14), (94, 20)]:
        d.rectangle([bx, 36 - bh, bx + 8, 36], fill=NAVY)
    return img


SMALL_DRAW = {
    "europa": small_europa,
    "nfl": small_nfl,
    "chess": small_chess,
    "taipo": small_taipo,
    "india": small_india,
    "cricket": small_cricket,
    "bok": small_bok,
    "travel": small_travel,
    "tides": small_tides,
    "u17": small_u17,
    "afc": small_afc,
    "boj": small_boj,
}
