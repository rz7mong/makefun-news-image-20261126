"""Code-drawn flat-vector illustrations for the 26 Nov 2026 front page (v2).

Every panel is drawn with PIL primitives only (rectangles, ellipses,
polygons, lines) - no photos, no AI image generation, no gradients,
no text inside the illustrations. Deterministic: fixed coordinates,
no randomness, no network. Palette matches the page: cream paper,
navy, red, gold, teal, orange, blue, green.

v2 lesson from the top 1-5 study (STUDY-DETAIL-26NOV.md):
illustrations are DENSE SCENES (10-40+ elements), not single icons on
flat colour. Each lead is a full scene - a storm-lashed skyline with
a grounded balloon, five handlers, bent trees and lamps; a central
bank with a tower, rising bars, coins and traders; a dusk Gaza street
with smoke, an ambulance and rescue workers. Each small panel is a
mini-scene with buildings, people, vehicles and weather, not one
symbol on a flat background.

Lead panels are 317x148; small-story panels are 156x40 (wide, short
bands - each scene is a small crowded scene, not one bold symbol).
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
    lit skyline, bent trees, lamps, and a big grounded parade balloon
    held down by five handlers (317x148)."""
    img = Image.new("RGB", (317, 148), SKY)
    d = ImageDraw.Draw(img)
    # storm clouds, dark grey, top
    for (ex, ey, er) in [(40, 18, 34), (90, 10, 28), (150, 20, 36),
                         (210, 12, 30), (270, 18, 32), (310, 8, 24)]:
        d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(52, 62, 80))
    # diagonal rain streaks
    for (rx, ry) in [(20, 30), (60, 44), (110, 30), (160, 48), (210, 34),
                     (260, 46), (300, 30), (40, 70), (140, 66), (240, 70),
                     (90, 84), (180, 88), (280, 82)]:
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
    # nearer front-row blocks, mid-tone, with windows
    for (bx, bw, bh) in [(58, 22, 44), (152, 20, 36), (300, 17, 40)]:
        d.rectangle([bx, 148 - bh, bx + bw, 148], fill=(24, 38, 66))
        for wy in (148 - bh + 8, 148 - bh + 20):
            for wx in (bx + 4, bx + 12):
                if wx + 4 <= bx + bw - 3:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=PALE)
    # wind-bent trees
    d.line([(14, 148), (8, 124)], fill=BROWN, width=3)
    d.ellipse([0, 112, 16, 126], fill=GREEN_D)
    d.ellipse([8, 106, 24, 120], fill=GREEN)
    d.line([(178, 148), (184, 126)], fill=BROWN, width=3)
    d.ellipse([174, 114, 190, 128], fill=GREEN_D)
    d.ellipse([182, 108, 198, 122], fill=GREEN)
    # leaves blown through the air
    for (lx, ly, c) in [(30, 60, GOLD), (70, 90, ORANGE), (120, 50, GOLD),
                        (170, 70, ORANGE), (200, 40, GOLD),
                        (250, 100, ORANGE), (290, 60, GOLD),
                        (90, 110, ORANGE)]:
        d.line([(lx, ly), (lx + 4, ly + 2)], fill=c, width=2)
    # street lamps
    for lx in (88, 158):
        d.line([(lx, 112), (lx, 148)], fill=GREY, width=2)
        d.ellipse([lx - 4, 106, lx + 4, 114], fill=GOLD)
    # grounded parade balloon: big cream sphere with red vertical
    # stripes, netting lines and a tail ribbon
    d.ellipse([196, 58, 292, 122], fill=CREAM, outline=NAVY, width=2)
    d.line([(228, 66), (228, 114)], fill=RED, width=3)
    d.line([(260, 66), (260, 114)], fill=RED, width=3)
    d.polygon([(244, 122), (236, 134), (252, 134)], fill=RED)
    # netting lines over the balloon
    d.line([(196, 90), (292, 90)], fill=NAVY, width=1)
    d.line([(244, 58), (244, 122)], fill=NAVY, width=1)
    # ropes down to five handlers on the street
    for (rx0, ry0, rx1) in [(210, 120, 196), (228, 121, 222),
                            (244, 122, 244), (260, 121, 268),
                            (280, 120, 292)]:
        d.line([(rx0, ry0), (rx1, 148)], fill=CREAM, width=2)
    # street + puddles
    d.rectangle([0, 140, 317, 148], fill=DARK)
    for (px0, py0, px1, py1) in [(30, 142, 70, 146), (120, 143, 160, 147),
                                 (250, 142, 290, 146)]:
        d.ellipse([px0, py0, px1, py1], fill=(70, 90, 120))
    # five handlers holding ropes
    for (fx, fy) in [(196, 146), (222, 147), (244, 147), (268, 146),
                     (292, 146)]:
        d.ellipse([fx - 3, fy - 10, fx + 3, fy - 4], fill=CREAM)
        d.polygon([(fx - 4, fy - 4), (fx + 4, fy - 4),
                   (fx + 5, fy + 4), (fx - 5, fy + 4)], fill=CREAM)
    return img


def lead_bok():
    """Bank of Korea + Asia rebound: Tokyo Tower, a central bank with
    columns and flags, rising bars, a gold arrow, coins and two
    traders under a dawn sky (317x148)."""
    img = Image.new("RGB", (317, 148), NAVY)
    d = ImageDraw.Draw(img)
    # dawn sun + stars
    d.ellipse([140, 8, 166, 34], fill=GOLD)
    for (sx, sy, r) in [(20, 16, 2), (70, 10, 2), (110, 30, 2),
                        (200, 14, 2), (250, 44, 2), (300, 16, 2)]:
        _star(d, sx, sy, r, WHITE)
    # background skyline, dark, with lit windows
    for (bx, bw, bh) in [(0, 30, 52), (76, 22, 44), (216, 26, 48),
                         (288, 29, 56)]:
        d.rectangle([bx, 148 - bh, bx + bw, 148], fill=DARK)
        for wy in (148 - bh + 8, 148 - bh + 20, 148 - bh + 32):
            for wx in (bx + 5, bx + 14):
                if wx + 4 <= bx + bw - 3:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=PALE)
    # ground
    d.rectangle([0, 140, 317, 148], fill=DARK)
    # Tokyo Tower, left: orange lattice tower
    d.polygon([(14, 140), (32, 26), (38, 26), (58, 140)], fill=ORANGE_R)
    d.polygon([(24, 140), (34, 26), (38, 26), (48, 140)], fill=(150, 50, 20))
    for y in (48, 70, 92, 112):
        d.line([(16 + (140 - y) * 0.14, y), (56 - (140 - y) * 0.14, y)],
               fill=CREAM, width=2)
    d.rectangle([28, 26, 44, 34], fill=CREAM)
    d.line([(36, 26), (36, 14)], fill=CREAM, width=2)
    d.ellipse([33, 10, 39, 16], fill=RED)
    # central bank, centre: pediment, columns, steps, flags
    d.rectangle([88, 86, 222, 140], fill=BUILD)
    d.polygon([(88, 86), (155, 56), (222, 86)], fill=BUILD_D)
    d.ellipse([148, 66, 162, 80], fill=GOLD, outline=GOLD_D, width=1)
    for cx in (100, 124, 148, 172, 196):
        d.rectangle([cx, 92, cx + 10, 132], fill=WHITE)
    d.rectangle([82, 132, 228, 136], fill=GREY)
    d.rectangle([78, 136, 232, 140], fill=GREY)
    d.rectangle([147, 116, 163, 132], fill=DARK)
    # flags on the pediment corners
    for fx in (96, 214):
        d.line([(fx, 56), (fx, 40)], fill=INK, width=2)
        d.polygon([(fx, 40), (fx + 12, 44), (fx, 48)], fill=RED)
    # rising bar chart, right
    for (bx, bh, c) in [(232, 26, RED), (254, 44, GOLD),
                        (276, 62, GREEN), (296, 84, GOLD)]:
        d.rectangle([bx, 140 - bh, bx + 16, 140], fill=c,
                    outline=CREAM, width=1)
    d.line([(226, 140), (312, 140)], fill=CREAM, width=2)
    # big gold up arrow over the bars
    _arrow(d, 236, 128, 306, 44, 5, GOLD)
    # gold coins scattered on the ground
    for (cx, cy, r) in [(66, 142, 5), (240, 143, 4), (312, 144, 4)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD,
                  outline=GOLD_D, width=1)
    # two suited figures on the bank steps, one arm raised
    for (fx, c) in [(112, NAVY), (198, TEAL_D)]:
        d.ellipse([fx - 3, 118, fx + 3, 124], fill=(200, 150, 110))
        d.polygon([(fx - 4, 124), (fx + 4, 124), (fx + 5, 140),
                   (fx - 5, 140)], fill=c)
        d.line([(fx + 4, 126), (fx + 10, 118)], fill=(200, 150, 110),
               width=2)
    return img


def lead_gaza():
    """Dusk street in Gaza: skyline, a damaged leaning building with
    smoke, rubble, an ambulance, a floodlight and rescue workers
    carrying a stretcher (317x148)."""
    img = Image.new("RGB", (317, 148), (44, 34, 62))
    d = ImageDraw.Draw(img)
    # moon + stars
    d.ellipse([272, 12, 294, 34], fill=PALE)
    for (sx, sy, r) in [(20, 14, 2), (60, 26, 2), (110, 10, 2),
                        (170, 20, 2), (220, 12, 2), (250, 44, 2)]:
        _star(d, sx, sy, r, WHITE)
    # back skyline, dark, with lit windows
    for (bx, bw, bh) in [(0, 30, 60), (44, 24, 76), (250, 28, 66),
                         (284, 26, 58)]:
        d.rectangle([bx, 148 - bh, bx + bw, 148], fill=DARK)
        for wy in (148 - bh + 10, 148 - bh + 24, 148 - bh + 38):
            for wx in (bx + 5, bx + 14):
                if wx + 4 <= bx + bw - 3:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=PALE)
    # mid row of buildings
    for (bx, bw, bh) in [(70, 34, 92), (116, 32, 104), (160, 30, 84)]:
        d.rectangle([bx, 148 - bh, bx + bw, 148], fill=(24, 38, 66))
        for wy in (148 - bh + 10, 148 - bh + 26, 148 - bh + 42,
                   148 - bh + 58):
            for wx in (bx + 5, bx + 15):
                if wx + 4 <= bx + bw - 3:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=PALE)
    # damaged building, leaning, broken top - mid-tone so it reads
    # against both the dusk sky and the dark skyline
    d.polygon([(212, 148), (216, 72), (224, 80), (232, 66), (240, 76),
               (248, 62), (258, 148)], fill=(96, 84, 104),
              outline=(170, 160, 175))
    for (wx, wy) in [(220, 92), (232, 92), (244, 92), (220, 110),
                     (232, 110), (226, 128), (240, 128)]:
        d.rectangle([wx, wy, wx + 5, wy + 6], fill=PALE)
    # smoke plumes rising from the damaged building
    for (ex, ey, er) in [(224, 52, 14), (238, 36, 18), (252, 52, 13),
                         (230, 20, 12), (246, 28, 11)]:
        d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=GREY)
    # ground
    d.rectangle([0, 140, 317, 148], fill=DARK)
    # ember glow at the base of the damaged building
    d.ellipse([210, 136, 262, 146], fill=(180, 80, 40))
    # rubble at the base of the damaged building
    for (rx, ry, rw) in [(200, 138, 22), (226, 140, 26), (252, 138, 20)]:
        d.polygon([(rx, 148), (rx + rw // 2, ry), (rx + rw, 148)],
                  fill=(90, 85, 80))
    # ambulance, left
    d.rectangle([20, 118, 76, 140], fill=WHITE, outline=NAVY, width=1)
    d.polygon([(76, 122), (92, 128), (92, 140), (76, 140)], fill=WHITE,
              outline=NAVY)
    d.rectangle([46, 122, 50, 134], fill=RED)
    d.rectangle([40, 126, 56, 130], fill=RED)
    d.rectangle([46, 112, 62, 118], fill=RED)
    d.ellipse([28, 138, 38, 148], fill=INK)
    d.ellipse([66, 138, 76, 148], fill=INK)
    d.ellipse([84, 138, 92, 146], fill=INK)
    # floodlight pole + beam, right
    d.line([(300, 84), (300, 148)], fill=GREY, width=3)
    d.rectangle([292, 76, 308, 84], fill=GOLD)
    d.polygon([(300, 84), (268, 148), (312, 148)], fill=(200, 190, 150))
    # rescue workers: two carrying a stretcher, one at the rubble
    d.line([(182, 134), (204, 134)], fill=GREY, width=2)
    d.rectangle([184, 131, 202, 134], fill=CREAM)
    for (fx, fy, c) in [(180, 140, ORANGE), (206, 140, BLUE),
                        (266, 141, ORANGE)]:
        d.ellipse([fx - 3, fy - 12, fx + 3, fy - 6], fill=WHITE)
        d.polygon([(fx - 4, fy - 6), (fx + 4, fy - 6), (fx + 5, fy + 2),
                   (fx - 5, fy + 2)], fill=c)
    return img


LEAD_DRAW = {
    "storm": lead_storm,
    "bok": lead_bok,
    "gaza": lead_gaza,
}


# ------------------------------------------------------------------ small panels (156x40)
def small_uk():
    """Arrivals: plane over a terminal with a queue and a suitcase (156x40)."""
    img = Image.new("RGB", (156, 40), BLUE)
    d = ImageDraw.Draw(img)
    # clouds
    for (ex, ey, er) in [(14, 8, 7), (80, 6, 6), (140, 10, 7)]:
        d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=WHITE)
    # terminal, left, with flag
    d.rectangle([8, 20, 42, 38], fill=BUILD)
    d.rectangle([8, 20, 42, 24], fill=NAVY)
    for wx in (13, 22, 31):
        d.rectangle([wx, 27, wx + 5, 33], fill=GOLD)
    d.line([(25, 20), (25, 10)], fill=INK, width=1)
    d.rectangle([25, 10, 37, 15], fill=RED)
    d.rectangle([25, 15, 37, 18], fill=WHITE)
    # airplane, centre, pointing right
    d.ellipse([56, 14, 104, 24], fill=WHITE, outline=NAVY)
    d.polygon([(104, 17), (118, 19), (104, 23)], fill=WHITE, outline=NAVY)
    d.polygon([(72, 22), (82, 34), (88, 22)], fill=WHITE, outline=NAVY)
    d.polygon([(76, 14), (84, 4), (90, 14)], fill=WHITE, outline=NAVY)
    d.ellipse([94, 16, 100, 22], fill=NAVY)
    d.line([(30, 19), (56, 19)], fill=WHITE, width=2)
    # runway
    d.rectangle([0, 34, 156, 40], fill=GREY)
    d.line([(0, 37), (156, 37)], fill=WHITE, width=1)
    # suitcase + two travellers, right
    d.rectangle([126, 28, 138, 38], fill=BROWN, outline=INK, width=1)
    d.line([(130, 28), (134, 28)], fill=INK, width=2)
    for (fx, c) in [(112, RED), (146, TEAL)]:
        d.ellipse([fx - 3, 22, fx + 3, 28], fill=(200, 150, 110))
        d.polygon([(fx - 4, 28), (fx + 4, 28), (fx + 5, 38),
                   (fx - 5, 38)], fill=c)
    return img


def small_kyiv():
    """Kyiv under fire: towers, blast burst, smoke, fire truck (156x40)."""
    img = Image.new("RGB", (156, 40), DARK)
    d = ImageDraw.Draw(img)
    # towers, left, with lit windows
    for (bx, bw, bh) in [(6, 20, 24), (30, 24, 30)]:
        d.rectangle([bx, 40 - bh, bx + bw, 40], fill=(40, 55, 80))
        for wy in (40 - bh + 5, 40 - bh + 13, 40 - bh + 21):
            for wx in (bx + 4, bx + 12):
                if wx + 4 <= bx + bw - 2:
                    d.rectangle([wx, wy, wx + 4, wy + 4], fill=GOLD)
    # blast burst, centre-right
    _star(d, 96, 16, 12, GOLD)
    _star(d, 96, 16, 7, ORANGE_R)
    d.ellipse([90, 10, 102, 22], fill=(255, 220, 120))
    # smoke
    for (ex, ey, er) in [(84, 6, 7), (108, 5, 8), (118, 10, 6)]:
        d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=GREY)
    # damaged block, right
    d.rectangle([122, 18, 150, 40], fill=(40, 55, 80))
    d.polygon([(122, 18), (128, 12), (136, 18)], fill=(40, 55, 80))
    for (wx, wy) in [(127, 24), (137, 24), (127, 32), (137, 32)]:
        d.rectangle([wx, wy, wx + 4, wy + 4], fill=PALE)
    # fire truck, bottom centre
    d.rectangle([58, 28, 96, 38], fill=RED)
    d.rectangle([96, 30, 106, 38], fill=RED)
    d.line([(60, 28), (104, 20)], fill=GREY, width=2)
    d.ellipse([64, 36, 70, 40], fill=INK)
    d.ellipse([88, 36, 94, 40], fill=INK)
    # firefighter figure
    d.ellipse([112, 24, 118, 30], fill=(200, 150, 110))
    d.polygon([(111, 30), (119, 30), (120, 40), (110, 40)], fill=ORANGE)
    return img


def small_taipo():
    """Three tower blocks with lit windows, candles and flowers (156x40)."""
    img = Image.new("RGB", (156, 40), DARK)
    d = ImageDraw.Draw(img)
    _star(d, 150, 6, 2, WHITE)
    _star(d, 60, 5, 2, GOLD)
    for (bx, bw, bh) in [(10, 24, 28), (40, 28, 34), (72, 24, 26)]:
        d.rectangle([bx, 40 - bh, bx + bw, 40], fill=(40, 55, 80))
        for wy in (40 - bh + 5, 40 - bh + 13, 40 - bh + 21):
            for wx in (bx + 4, bx + 12, bx + 18):
                if wx + 4 <= bx + bw - 2:
                    d.rectangle([wx, wy, wx + 4, wy + 4], fill=GOLD)
    # three candles with flames, right
    for cx in (110, 124, 138):
        d.rectangle([cx - 5, 24, cx + 5, 36], fill=WHITE)
        d.polygon([(cx, 12), (cx - 4, 20), (cx + 4, 20)], fill=GOLD)
        d.ellipse([cx - 3, 16, cx + 3, 22], fill=ORANGE_R)
    # flowers laid at the base
    for (fx, c) in [(104, RED), (116, GOLD), (130, WHITE), (144, RED),
                    (152, GOLD)]:
        d.ellipse([fx - 2, 36, fx + 2, 40], fill=c)
    return img


def small_india():
    """India Gate, flag bands, sun, flag, wreath and mourners (156x40)."""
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
    # wreath at the gate + marigolds
    d.ellipse([104, 26, 116, 38], outline=GREEN, width=2)
    for (mx, my) in [(108, 30), (112, 34), (108, 36)]:
        d.ellipse([mx - 1, my - 1, mx + 1, my + 1], fill=RED)
    for (mx, my) in [(34, 38), (52, 38), (118, 38), (126, 38)]:
        d.ellipse([mx - 1, my - 1, mx + 1, my + 1], fill=(255, 153, 51))
    # two mourners
    for (fx, c) in [(42, NAVY), (150, TEAL_D)]:
        d.ellipse([fx - 3, 24, fx + 3, 30], fill=(200, 150, 110))
        d.polygon([(fx - 4, 30), (fx + 4, 30), (fx + 5, 40),
                   (fx - 5, 40)], fill=c)
    return img


def small_boj():
    """BoJ: bank, rate gauge, gold coin and rising bars (156x40)."""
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
    # gold coin + rising bars, right
    d.ellipse([118, 6, 138, 26], fill=GOLD, outline=GOLD_D, width=2)
    d.ellipse([123, 11, 133, 21], fill=GOLD_D)
    for (bx, bh) in [(142, 10), (148, 16)]:
        d.rectangle([bx, 36 - bh, bx + 5, 36], fill=NAVY)
    return img


def small_europe():
    """Trading floor: board with rising bars, screens, traders (156x40)."""
    img = Image.new("RGB", (156, 40), NAVY)
    d = ImageDraw.Draw(img)
    # board, left, with rising bars
    d.rectangle([8, 8, 84, 36], fill=WHITE, outline=CREAM, width=1)
    for (bx, bh, c) in [(14, 8, RED), (28, 13, GOLD), (42, 11, BLUE),
                        (56, 19, GREEN), (70, 24, GREEN)]:
        d.rectangle([bx, 34 - bh, bx + 10, 34], fill=c)
    d.line([(12, 34), (80, 34)], fill=INK, width=1)
    _arrow(d, 14, 30, 78, 10, 2, RED)
    # screens, right top
    for (sx, c) in [(92, TEAL), (118, BLUE)]:
        d.rectangle([sx, 8, sx + 22, 18], fill=c, outline=CREAM, width=1)
        d.line([(sx + 3, 13), (sx + 19, 13)], fill=WHITE, width=1)
    # three traders, right bottom, one arm raised
    for (fx, c) in [(98, WHITE), (120, GOLD), (142, RED)]:
        d.ellipse([fx - 3, 22, fx + 3, 28], fill=(200, 150, 110))
        d.polygon([(fx - 4, 28), (fx + 4, 28), (fx + 5, 38),
                   (fx - 5, 38)], fill=c)
        d.line([(fx + 4, 30), (fx + 9, 24)], fill=(200, 150, 110), width=2)
    # ticker line along the bottom
    d.line([(0, 38), (156, 38)], fill=GOLD, width=1)
    return img


def small_sixers():
    """Basketball: dunking player, hoop, crowd, referee (156x40)."""
    img = Image.new("RGB", (156, 40), NAVY)
    d = ImageDraw.Draw(img)
    # crowd dots, top right (left half sits under the banner) + low row
    for (cx, cy, c) in [(84, 8, GOLD), (102, 8, RED), (120, 8, CREAM),
                        (138, 8, GOLD),
                        (24, 24, BLUE), (40, 24, RED), (56, 24, CREAM),
                        (108, 24, GOLD), (124, 24, CREAM), (140, 24, RED)]:
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=c)
    # court floor
    d.rectangle([0, 30, 156, 40], fill=ORANGE)
    d.line([(0, 30), (156, 30)], fill=CREAM, width=1)
    # hoop, right
    d.rectangle([132, 16, 150, 30], fill=WHITE, outline=NAVY, width=1)
    d.ellipse([130, 30, 144, 34], outline=RED, width=2)
    d.line([(150, 30), (150, 40)], fill=GREY, width=3)
    # dunking player, centre
    d.ellipse([70, 12, 78, 20], fill=(200, 150, 110))
    d.polygon([(68, 20), (80, 20), (82, 30), (66, 30)], fill=RED)
    d.polygon([(78, 21), (94, 10), (97, 13), (82, 24)], fill=(200, 150, 110))
    d.polygon([(68, 30), (72, 30), (70, 40), (66, 40)], fill=NAVY)
    d.polygon([(76, 30), (80, 30), (84, 40), (80, 40)], fill=NAVY)
    # ball above the rim, mid-dunk
    d.ellipse([94, 6, 106, 18], fill=(120, 60, 20), outline=INK, width=1)
    d.line([(94, 12), (106, 12)], fill=INK, width=1)
    # second player watching, left
    d.ellipse([28, 20, 34, 26], fill=(210, 170, 130))
    d.polygon([(27, 26), (35, 26), (37, 36), (25, 36)], fill=BLUE)
    d.polygon([(28, 36), (31, 36), (30, 40), (27, 40)], fill=NAVY)
    # referee, far left
    d.ellipse([10, 20, 15, 25], fill=(200, 150, 110))
    d.polygon([(9, 25), (16, 25), (17, 34), (8, 34)], fill=WHITE)
    return img


def small_rams():
    """American football: goalpost, ball, runner, tackler (156x40)."""
    img = Image.new("RGB", (156, 40), GREEN_D)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 30, 156, 40], fill=GREEN)
    # yard lines
    for lx in (24, 56, 88, 120):
        d.line([(lx, 0), (lx, 40)], fill=CREAM, width=1)
    # floodlight, top left
    d.line([(12, 6), (12, 14)], fill=GOLD, width=2)
    d.ellipse([8, 2, 16, 10], fill=GOLD)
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
    # runner with the ball, left
    d.ellipse([30, 14, 38, 22], fill=(200, 150, 110))
    d.polygon([(28, 22), (40, 22), (42, 32), (26, 32)], fill=BLUE)
    d.polygon([(30, 32), (34, 32), (32, 40), (28, 40)], fill=NAVY)
    d.polygon([(36, 32), (40, 32), (42, 40), (38, 40)], fill=NAVY)
    d.ellipse([40, 18, 48, 26], fill=(120, 60, 20), outline=INK, width=1)
    # tackler, right of the ball
    d.ellipse([112, 16, 120, 24], fill=(210, 170, 130))
    d.polygon([(110, 24), (122, 24), (124, 34), (108, 34)], fill=GREEN)
    d.polygon([(112, 34), (116, 34), (114, 40), (110, 40)], fill=NAVY)
    return img


def small_acl():
    """Stadium bowl, floodlights, crowd, two teams, ball (156x40)."""
    img = Image.new("RGB", (156, 40), NAVY)
    d = ImageDraw.Draw(img)
    _star(d, 12, 8, 2, WHITE)
    _star(d, 144, 8, 2, GOLD)
    # floodlight pylons
    for fx in (18, 138):
        d.line([(fx, 6), (fx, 16)], fill=GOLD, width=2)
        d.ellipse([fx - 4, 2, fx + 4, 10], fill=GOLD)
    # crowd dots along the bowl rim
    for (cx, cy) in [(34, 14), (52, 14), (70, 14), (88, 14), (106, 14),
                     (124, 14)]:
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=CREAM)
    # bowl + pitch
    d.ellipse([20, 8, 136, 44], outline=CREAM, width=2)
    d.ellipse([38, 20, 118, 38], fill=GREEN)
    d.ellipse([38, 20, 118, 38], outline=CREAM, width=1)
    d.line([(78, 20), (78, 38)], fill=CREAM, width=1)
    # four players, two kits
    for (px, py, c) in [(56, 26, WHITE), (70, 30, RED), (92, 26, RED),
                        (104, 30, WHITE)]:
        d.ellipse([px - 2, py - 6, px + 2, py - 2], fill=(200, 150, 110))
        d.polygon([(px - 3, py - 2), (px + 3, py - 2), (px + 4, py + 6),
                   (px - 4, py + 6)], fill=c)
    _ball(d, 78, 14, 6)
    return img


def small_u17():
    """Gold trophy, two balls, Belgium and Mali flags, confetti (156x40)."""
    img = Image.new("RGB", (156, 40), GREEN_D)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 30, 156, 40], fill=GREEN)
    # Belgium flag, left (black-yellow-red vertical) on a pole
    d.line([(8, 16), (8, 38)], fill=CREAM, width=1)
    for (fx, c) in [(8, INK), (14, GOLD), (20, RED)]:
        d.rectangle([fx, 16, fx + 6, 28], fill=c)
    # Mali flag, right (green-yellow-red vertical) on a pole
    d.line([(150, 16), (150, 38)], fill=CREAM, width=1)
    for (fx, c) in [(132, GREEN), (138, GOLD), (144, RED)]:
        d.rectangle([fx, 16, fx + 6, 28], fill=c)
    # trophy, centre
    d.polygon([(66, 6), (90, 6), (88, 20), (78, 26), (68, 20)], fill=GOLD)
    d.arc([58, 6, 70, 18], start=90, end=270, fill=GOLD, width=3)
    d.arc([86, 6, 98, 18], start=270, end=90, fill=GOLD, width=3)
    d.line([(78, 26), (78, 32)], fill=GOLD, width=4)
    d.rectangle([68, 32, 88, 36], fill=GOLD)
    # balls, left and right of the trophy
    _ball(d, 40, 24, 9)
    _ball(d, 118, 24, 9)
    # confetti dots
    for (cx, cy, c) in [(120, 8, GOLD), (128, 12, WHITE), (56, 36, GOLD),
                        (100, 36, RED), (30, 36, WHITE), (126, 36, GOLD)]:
        d.ellipse([cx - 1, cy - 1, cx + 1, cy + 1], fill=c)
    return img


def small_bogor():
    """Flooded mine: shaft in a hill, rescuers, stretcher, water (156x40)."""
    img = Image.new("RGB", (156, 40), (60, 45, 30))
    d = ImageDraw.Draw(img)
    # hill + mine shaft, centre
    d.polygon([(40, 40), (62, 8), (96, 8), (118, 40)], fill=(40, 30, 20))
    d.ellipse([66, 16, 92, 40], fill=INK)
    d.rectangle([62, 16, 68, 40], fill=BROWN)
    d.rectangle([90, 16, 96, 40], fill=BROWN)
    d.rectangle([60, 12, 98, 17], fill=BROWN)
    # searchlight beam, right
    d.line([(146, 6), (146, 18)], fill=GREY, width=2)
    d.ellipse([142, 2, 150, 10], fill=GOLD)
    d.polygon([(146, 10), (118, 36), (136, 36)], fill=(255, 240, 190))
    # rescuers with white helmets, left and right
    for (fx, c) in [(20, ORANGE), (34, BLUE), (128, ORANGE)]:
        d.ellipse([fx - 3, 20, fx + 3, 26], fill=WHITE)
        d.polygon([(fx - 4, 26), (fx + 4, 26), (fx + 5, 38),
                   (fx - 5, 38)], fill=c)
    # stretcher between the left pair
    d.line([(16, 32), (38, 32)], fill=GREY, width=2)
    d.rectangle([18, 29, 36, 32], fill=CREAM)
    # flood water along the bottom
    d.rectangle([0, 36, 156, 40], fill=BLUE)
    d.line([(0, 37), (156, 37)], fill=WHITE, width=1)
    return img


def small_germany():
    """Synagogue, police van, barrier and officers (156x40)."""
    img = Image.new("RGB", (156, 40), NAVY)
    d = ImageDraw.Draw(img)
    _star(d, 148, 6, 2, WHITE)
    # synagogue, left: dome + Star of David
    d.rectangle([10, 20, 54, 40], fill=BUILD)
    d.ellipse([22, 8, 42, 22], fill=GOLD_D)
    d.rectangle([10, 20, 54, 24], fill=GOLD_D)
    d.polygon([(32, 26), (26, 36), (38, 36)], outline=GOLD, width=1)
    d.polygon([(32, 36), (26, 26), (38, 26)], outline=GOLD, width=1)
    # police van, centre-right
    d.rectangle([66, 22, 118, 36], fill=WHITE, outline=NAVY, width=1)
    d.rectangle([66, 30, 118, 34], fill=BLUE)
    d.rectangle([108, 24, 118, 30], fill=BLUE)
    d.rectangle([80, 18, 96, 22], fill=RED)
    d.rectangle([98, 18, 104, 22], fill=BLUE)
    d.ellipse([74, 34, 82, 40], fill=INK)
    d.ellipse([104, 34, 112, 40], fill=INK)
    # barrier, centre
    d.rectangle([58, 32, 64, 38], fill=GOLD)
    d.rectangle([58, 32, 64, 35], fill=RED)
    # two officers, right
    for (fx, c) in [(128, NAVY), (144, TEAL_D)]:
        d.ellipse([fx - 3, 20, fx + 3, 26], fill=WHITE)
        d.polygon([(fx - 4, 26), (fx + 4, 26), (fx + 5, 38),
                   (fx - 5, 38)], fill=c)
    return img


SMALL_DRAW = {
    "uk": small_uk,
    "kyiv": small_kyiv,
    "taipo": small_taipo,
    "india": small_india,
    "boj": small_boj,
    "europe": small_europe,
    "sixers": small_sixers,
    "rams": small_rams,
    "acl": small_acl,
    "u17": small_u17,
    "bogor": small_bogor,
    "germany": small_germany,
}
