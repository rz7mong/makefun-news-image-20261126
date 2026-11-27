"""Code-drawn illustrations for the 26 November 2026 front page.

Every panel is painted with PIL primitives - no photos, no AI images.
Human figures always have visible legs and arms in colours that
contrast with the panel behind them; a limb is never painted in the
same colour as its background, or the figure looks legless.
"""

from PIL import Image, ImageDraw

SKIN = (222, 184, 150)
SKIN_D = (188, 148, 112)
WHITE = (255, 255, 255)
CREAM = (250, 244, 228)
NAVY = (13, 32, 61)
NAVY_D = (8, 20, 40)
RED = (178, 34, 34)
GOLD = (232, 176, 44)
ORANGE = (214, 120, 20)
TEAL = (0, 128, 128)
GREEN = (60, 140, 70)
BLUE = (40, 90, 160)
GREY = (110, 105, 95)
LIGHT_GREY = (205, 205, 195)
YELLOW = (250, 210, 80)


def _canvas(w, h, bg):
    im = Image.new("RGB", (w, h), bg)
    return im, ImageDraw.Draw(im)


def _person(d, x, y, s, shirt, pants, arms="down", skin=SKIN):
    """A standing figure with feet at (x, y), height s px.

    Head, torso, two legs and two arms. Legs and arms are always drawn
    in the caller-chosen colours, which must contrast with the ground
    and sky behind the figure. poses: down / up / point / carry.
    """
    hr = max(2, int(0.09 * s))
    hx, hy = x, y - s + hr
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=skin)
    top = hy + hr
    th = int(0.38 * s)
    hw = max(2, int(0.13 * s))
    d.rectangle([x - hw, top, x + hw, top + th], fill=shirt)
    lw = max(2, int(0.06 * s))
    loff = max(2, int(0.12 * s))
    d.rectangle([x - loff, top + th, x - loff + lw, y], fill=pants)
    d.rectangle([x + loff - lw, top + th, x + loff, y], fill=pants)
    aw = max(2, s // 12)
    sx, sy = x - hw, top + 2
    if arms == "down":
        d.line([sx, sy, x - hw - 3, top + th - 1], fill=skin, width=aw)
        d.line([x + hw, sy, x + hw + 3, top + th - 1], fill=skin,
               width=aw)
    elif arms == "up":
        d.line([sx, sy, x - hw - 5, top - int(0.28 * s)], fill=skin,
               width=aw)
        d.line([x + hw, sy, x + hw + 5, top - int(0.28 * s)], fill=skin,
               width=aw)
    elif arms == "point":
        d.line([sx, sy, x - hw - 3, top + th - 1], fill=skin, width=aw)
        d.line([x + hw, sy, x + hw + int(0.30 * s), top + 2], fill=skin,
               width=aw)
    elif arms == "carry":
        d.line([sx, sy, x + int(0.22 * s), top + th + 2], fill=skin,
               width=aw)
        d.line([x + hw, sy, x + int(0.22 * s), top + th + 2], fill=skin,
               width=aw)


# ------------------------------------------------------------------ leads
def lead_storm():
    """Nor'easter night: skyline, big balloon, five handlers, bent
    trees, lamps, puddles and wind-blown leaves."""
    im, d = _canvas(317, 148, NAVY)
    # stars
    for sx, sy in [(12, 8), (48, 18), (90, 6), (130, 14), (175, 8),
                   (215, 16), (258, 6), (300, 12), (30, 30), (150, 26),
                   (240, 30), (285, 34), (70, 12), (195, 26)]:
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=WHITE)
    # clouds
    d.ellipse([18, 22, 78, 40], fill=(38, 48, 74))
    d.ellipse([210, 18, 285, 36], fill=(38, 48, 74))
    d.ellipse([120, 30, 170, 44], fill=(44, 54, 82))
    # rain
    for rx, ry in [(20, 48), (60, 40), (100, 52), (150, 44), (200, 50),
                   (240, 42), (280, 48), (40, 70), (120, 66), (220, 68),
                   (300, 66), (80, 80), (180, 78), (260, 76)]:
        d.line([rx, ry, rx - 4, ry + 10], fill=(150, 180, 220), width=1)
    # skyline with lit windows
    for bx, bw, bh in [(0, 34, 62), (38, 26, 84), (68, 30, 70),
                       (250, 30, 78), (284, 33, 66)]:
        d.rectangle([bx, 118 - bh, bx + bw, 118], fill=(10, 18, 38))
        for wx in range(bx + 5, bx + bw - 4, 9):
            for wy in range(118 - bh + 6, 112, 12):
                if (wx + wy) % 3:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=GOLD)
    # ground
    d.rectangle([0, 118, 317, 148], fill=(24, 30, 55))
    d.ellipse([30, 136, 90, 144], fill=(90, 120, 160))
    d.ellipse([210, 138, 270, 145], fill=(90, 120, 160))
    # bent trees
    d.line([12, 118, 22, 88], fill=(90, 70, 45), width=4)
    d.ellipse([16, 74, 44, 96], fill=(46, 100, 60))
    d.line([300, 118, 290, 92], fill=(90, 70, 45), width=4)
    d.ellipse([278, 78, 306, 100], fill=(46, 100, 60))
    # street lamp
    d.line([296, 118, 296, 84], fill=(120, 120, 110), width=2)
    d.ellipse([290, 76, 302, 88], fill=YELLOW)
    # big white balloon, red vertical stripes, no cross lines
    d.ellipse([104, 8, 214, 74], fill=WHITE)
    d.ellipse([104, 8, 214, 74], outline=(200, 200, 190), width=1)
    for sx in (128, 158, 188):
        d.line([sx, 12, sx, 70], fill=RED, width=3)
    # ropes down to the handlers
    for hx in (78, 118, 159, 200, 240):
        d.line([159, 72, hx, 108], fill=(220, 220, 205), width=1)
    # five handlers, full figures, light clothes on the dark ground
    for hx in (78, 118, 159, 200, 240):
        _person(d, hx, 140, 34, WHITE, LIGHT_GREY, arms="up")
    # wind-blown leaves
    for lx, ly, c in [(50, 60, ORANGE), (90, 44, GOLD), (230, 56, GREEN),
                      (270, 44, ORANGE), (150, 90, GOLD), (40, 96, GREEN),
                      (250, 96, ORANGE), (110, 100, GREEN)]:
        d.ellipse([lx, ly, lx + 4, ly + 3], fill=c)
    return im


def lead_bok():
    """Bank of Korea: bank building, Tokyo Tower, rising bars, gold
    arrow, sun, coins and two traders."""
    im, d = _canvas(317, 148, (238, 228, 198))
    # sun
    d.ellipse([272, 10, 300, 38], fill=GOLD)
    d.ellipse([272, 10, 300, 38], outline=(200, 150, 30), width=1)
    # Tokyo Tower, left
    d.polygon([(18, 140), (34, 40), (50, 140)], fill=(200, 60, 40))
    d.rectangle([24, 96, 44, 100], fill=CREAM)
    d.rectangle([27, 66, 41, 70], fill=CREAM)
    d.rectangle([14, 138, 54, 142], fill=(160, 40, 30))
    # bank building, centre
    d.polygon([(96, 78), (206, 78), (151, 52)], fill=(225, 215, 190))
    d.rectangle([100, 78, 202, 132], fill=WHITE)
    d.rectangle([100, 78, 202, 132], outline=(180, 170, 150), width=1)
    for cx in (112, 134, 168, 190):
        d.rectangle([cx, 84, cx + 8, 126], fill=(210, 200, 175))
    d.rectangle([140, 104, 162, 132], fill=NAVY)
    for sy in (132, 137, 142):
        d.rectangle([92, sy, 210, sy + 2], fill=(190, 180, 155))
    # rising bars, right
    bars = [(222, 116, 14, GREEN), (240, 104, 14, TEAL),
            (258, 92, 14, ORANGE), (276, 78, 14, GOLD),
            (294, 62, 14, RED)]
    for bx, by, bw, c in bars:
        d.rectangle([bx, by, bx + bw, 132], fill=c)
    # gold arrow climbing over the bars
    d.line([216, 118, 304, 52], fill=(190, 140, 20), width=4)
    d.line([304, 52, 288, 54], fill=(190, 140, 20), width=4)
    d.line([304, 52, 300, 68], fill=(190, 140, 20), width=4)
    # coins
    for cx, cy in [(96, 140), (112, 143), (226, 140), (244, 143)]:
        d.ellipse([cx, cy, cx + 9, cy + 9], fill=GOLD,
                  outline=(180, 130, 20), width=1)
    # two traders, dark legs on the light ground
    _person(d, 150, 142, 26, NAVY, NAVY_D, arms="point")
    _person(d, 262, 142, 26, TEAL, NAVY_D, arms="down")
    d.ellipse([272, 118, 280, 126], fill=GOLD, outline=(180, 130, 20),
              width=1)
    return im


def lead_gaza():
    """Gaza at dusk: skyline, one leaning damaged building with an
    ember glow, smoke, ambulance, floodlight and a stretcher crew."""
    im, d = _canvas(317, 148, (92, 58, 86))
    # dusk bands and low sun
    d.rectangle([0, 92, 317, 148], fill=(168, 100, 66))
    d.ellipse([268, 22, 296, 50], fill=(225, 150, 90))
    # skyline silhouettes
    for bx, bw, bh in [(0, 30, 52), (34, 24, 68), (62, 28, 46),
                       (240, 26, 60), (270, 30, 50), (300, 17, 58)]:
        d.rectangle([bx, 118 - bh, bx + bw, 118], fill=(42, 32, 52))
        for wx in range(bx + 4, bx + bw - 3, 8):
            for wy in range(118 - bh + 5, 112, 11):
                if (wx * wy) % 4 == 0:
                    d.rectangle([wx, wy, wx + 2, wy + 3], fill=YELLOW)
    # damaged leaning building: mid-tone, light outline, ember base
    d.polygon([(104, 118), (112, 52), (150, 58), (146, 118)],
              fill=(168, 148, 122))
    d.polygon([(104, 118), (112, 52), (150, 58), (146, 118)],
              outline=CREAM, width=2)
    for wx, wy in [(118, 66), (130, 70), (120, 88), (134, 92)]:
        d.rectangle([wx, wy, wx + 5, wy + 7], fill=(60, 48, 44))
    d.ellipse([100, 108, 152, 120], fill=(235, 120, 40))
    d.ellipse([112, 112, 140, 120], fill=(250, 200, 80))
    # smoke puffs rising
    for sx, sy, r in [(128, 40, 9), (138, 28, 11), (150, 16, 8),
                      (160, 6, 6)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(140, 130, 125))
    # ground
    d.rectangle([0, 118, 317, 148], fill=(55, 45, 55))
    # ambulance, left
    d.rectangle([18, 122, 66, 140], fill=WHITE)
    d.rectangle([58, 126, 78, 140], fill=WHITE)
    d.rectangle([36, 128, 48, 140], fill=RED)
    d.rectangle([40, 132, 44, 136], fill=WHITE)
    d.rectangle([30, 140, 38, 148], fill=(20, 20, 20))
    d.rectangle([62, 140, 70, 148], fill=(20, 20, 20))
    d.rectangle([38, 118, 46, 122], fill=RED)
    # floodlight, right
    d.line([292, 118, 292, 78], fill=(120, 120, 110), width=2)
    d.ellipse([285, 70, 299, 84], fill=YELLOW)
    d.polygon([(292, 78), (252, 118), (300, 118)], fill=(240, 220, 130))
    # stretcher crew, light clothes on the dark ground
    d.line([176, 130, 224, 130], fill=(200, 190, 170), width=3)
    d.rectangle([186, 128, 214, 133], fill=(210, 200, 185))
    _person(d, 172, 142, 24, WHITE, LIGHT_GREY, arms="carry")
    _person(d, 228, 142, 24, WHITE, LIGHT_GREY, arms="carry")
    return im


# ------------------------------------------------------------------ smalls
def small_uk():
    """Terminal and plane: UK net migration falls."""
    im, d = _canvas(156, 40, (200, 215, 230))
    d.ellipse([20, 4, 76, 18], fill=WHITE)
    d.polygon([(70, 8), (96, 2), (96, 14), (70, 12)], fill=WHITE)
    d.polygon([(30, 4), (40, -2), (46, 4)], fill=WHITE)
    d.rectangle([100, 22, 156, 40], fill=(150, 145, 135))
    for wx in range(106, 152, 10):
        d.rectangle([wx, 27, wx + 5, 32], fill=YELLOW)
    for tx in (8, 26, 44):
        _person(d, tx, 39, 13, NAVY, NAVY_D, arms="down")
    d.rectangle([52, 34, 60, 39], fill=(120, 60, 40))
    return im


def small_kyiv():
    """Blast and fire truck: Russia hits Kyiv."""
    im, d = _canvas(156, 40, (40, 35, 50))
    d.rectangle([0, 26, 40, 40], fill=(25, 22, 32))
    d.rectangle([110, 20, 156, 40], fill=(25, 22, 32))
    for cx, cy in [(78, 16), (88, 10), (68, 10), (78, 22), (96, 16),
                   (60, 16)]:
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=ORANGE)
    d.ellipse([72, 10, 84, 22], fill=YELLOW)
    d.rectangle([14, 28, 58, 38], fill=RED)
    d.rectangle([50, 30, 62, 38], fill=RED)
    d.line([20, 26, 46, 14], fill=(200, 200, 190), width=2)
    d.ellipse([22, 36, 28, 40], fill=(15, 15, 15))
    d.ellipse([48, 36, 54, 40], fill=(15, 15, 15))
    return im


def small_taipo():
    """Candles and flowers: Tai Po fire, a year on."""
    im, d = _canvas(156, 40, (30, 30, 55))
    d.rectangle([0, 0, 156, 14], fill=(22, 22, 42))
    for bx in (10, 26, 42, 58, 74):
        d.rectangle([bx, 14, bx + 8, 26], fill=(60, 55, 75))
    d.rectangle([20, 26, 136, 40], fill=(45, 40, 60))
    for cx in (34, 58, 82, 106, 130):
        d.rectangle([cx - 2, 30, cx + 2, 38], fill=WHITE)
        d.ellipse([cx - 2, 26, cx + 2, 30], fill=YELLOW)
    for fx, fy, c in [(26, 36, (220, 120, 160)), (48, 37, WHITE),
                      (70, 36, YELLOW), (96, 37, (220, 120, 160)),
                      (120, 36, WHITE), (140, 37, YELLOW)]:
        d.ellipse([fx - 3, fy - 3, fx + 3, fy + 3], fill=c)
    return im


def small_india():
    """Gateway of India with wreath and two mourners."""
    im, d = _canvas(156, 40, (230, 210, 170))
    d.rectangle([58, 8, 98, 40], fill=(180, 140, 90))
    d.ellipse([62, 2, 94, 18], fill=(180, 140, 90))
    d.rectangle([72, 22, 84, 40], fill=(90, 60, 45))
    d.ellipse([66, 12, 90, 36], outline=GREEN, width=3)
    d.ellipse([76, 22, 80, 26], fill=RED)
    _person(d, 24, 39, 16, NAVY_D, NAVY_D, arms="down")
    _person(d, 132, 39, 16, NAVY_D, NAVY_D, arms="down")
    d.ellipse([10, 4, 20, 12], fill=GOLD)
    d.ellipse([136, 4, 146, 12], fill=GOLD)
    return im


def small_boj():
    """Gauge and coin: BoJ hawk floats a 50 bp hike."""
    im, d = _canvas(156, 40, (235, 230, 215))
    d.ellipse([16, 8, 64, 40], outline=NAVY, width=3)
    d.line([40, 24, 56, 10], fill=RED, width=3)
    for tx, ty in [(20, 20), (28, 12), (40, 8), (52, 12), (60, 20)]:
        d.ellipse([tx - 1, ty - 1, tx + 1, ty + 1], fill=NAVY)
    d.ellipse([96, 6, 132, 34], fill=GOLD, outline=(180, 130, 20),
              width=2)
    d.ellipse([106, 14, 122, 26], outline=(180, 130, 20), width=1)
    d.line([140, 30, 150, 14], fill=GREEN, width=3)
    d.line([150, 14, 144, 16], fill=GREEN, width=3)
    d.line([150, 14, 148, 22], fill=GREEN, width=3)
    return im


def small_europe():
    """Trading floor: Europe rallies at midday."""
    im, d = _canvas(156, 40, (228, 232, 225))
    for bx, by, c in [(20, 26, GREEN), (38, 20, TEAL), (56, 14, ORANGE),
                      (74, 8, GOLD)]:
        d.rectangle([bx, by, bx + 12, 36], fill=c)
    d.line([18, 30, 40, 24, 62, 18, 82, 10, 100, 6], fill=RED, width=2)
    _person(d, 118, 38, 15, NAVY, NAVY_D, arms="point")
    _person(d, 142, 38, 15, TEAL, NAVY_D, arms="down")
    d.rectangle([0, 36, 156, 40], fill=(200, 205, 200))
    return im


def small_sixers():
    """Dunk and referee: 76ers beat Heat 111-104."""
    im, d = _canvas(156, 40, NAVY)
    d.rectangle([0, 28, 156, 40], fill=(200, 110, 40))
    d.ellipse([60, 32, 100, 38], outline=WHITE, width=1)
    # backboard and rim, right
    d.rectangle([132, 4, 140, 20], fill=WHITE)
    d.ellipse([126, 20, 140, 25], outline=ORANGE, width=2)
    # dunking player: red shirt, skin legs, white shoes, mid-air
    d.ellipse([108, 6, 116, 14], fill=SKIN)
    d.rectangle([104, 14, 120, 24], fill=RED)
    d.rectangle([106, 24, 110, 32], fill=SKIN)
    d.rectangle([112, 24, 116, 32], fill=SKIN)
    d.rectangle([105, 32, 111, 34], fill=WHITE)
    d.rectangle([111, 32, 117, 34], fill=WHITE)
    d.line([104, 16, 96, 10], fill=SKIN, width=2)
    d.line([120, 16, 128, 10], fill=SKIN, width=2)
    d.ellipse([96, 4, 104, 12], fill=ORANGE)
    # referee on the court, dark legs on the orange floor
    d.ellipse([36, 18, 42, 24], fill=SKIN)
    d.rectangle([34, 24, 44, 32], fill=WHITE)
    d.line([34, 26, 44, 26], fill=NAVY, width=1)
    d.line([34, 29, 44, 29], fill=NAVY, width=1)
    d.rectangle([36, 32, 39, 39], fill=NAVY_D)
    d.rectangle([41, 32, 44, 39], fill=NAVY_D)
    return im


def small_rams():
    """Runner and tackler: Rams beat Packers 26-13."""
    im, d = _canvas(156, 40, (45, 120, 65))
    for lx in (20, 60, 100, 140):
        d.line([lx, 0, lx, 40], fill=WHITE, width=1)
    # runner with the ball, white trousers on the green field
    d.ellipse([58, 8, 66, 16], fill=SKIN)
    d.rectangle([56, 16, 68, 26], fill=(30, 60, 140))
    d.rectangle([58, 26, 62, 36], fill=WHITE)
    d.rectangle([64, 26, 68, 36], fill=WHITE)
    d.line([56, 18, 48, 24], fill=SKIN, width=2)
    d.line([68, 18, 76, 14], fill=SKIN, width=2)
    d.ellipse([74, 10, 82, 16], fill=(120, 70, 40))
    # tackler reaching, dark trousers on the green field
    d.ellipse([96, 10, 104, 18], fill=SKIN_D)
    d.rectangle([94, 18, 106, 28], fill=(20, 100, 40))
    d.rectangle([96, 28, 100, 38], fill=NAVY_D)
    d.rectangle([102, 28, 106, 38], fill=NAVY_D)
    d.line([94, 20, 84, 16], fill=SKIN_D, width=2)
    d.line([106, 20, 114, 24], fill=SKIN_D, width=2)
    return im


def small_acl():
    """Stadium bowl and trophy: two 7-1 thrashings."""
    im, d = _canvas(156, 40, (90, 70, 110))
    d.ellipse([6, 6, 150, 52], outline=(200, 190, 210), width=2)
    d.ellipse([20, 14, 136, 46], fill=(60, 110, 60))
    for cx, cy, c in [(36, 22, WHITE), (60, 18, YELLOW), (84, 22, WHITE),
                      (108, 18, YELLOW), (48, 28, RED), (96, 28, WHITE)]:
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=c)
    # trophy, centre
    d.polygon([(72, 8), (84, 8), (82, 18), (74, 18)], fill=GOLD)
    d.rectangle([77, 18, 79, 26], fill=GOLD)
    d.rectangle([70, 26, 86, 29], fill=GOLD)
    d.line([14, 4, 14, 16], fill=(200, 200, 190), width=1)
    d.polygon([(14, 4), (24, 7), (14, 10)], fill=RED)
    d.line([142, 4, 142, 16], fill=(200, 200, 190), width=1)
    d.polygon([(142, 4), (132, 7), (142, 10)], fill=BLUE)
    return im


def small_u17():
    """Pitch, players and trophy: Mali 2-0, Belgium 6-0."""
    im, d = _canvas(156, 40, (50, 130, 70))
    d.ellipse([20, 8, 136, 44], outline=WHITE, width=1)
    d.line([78, 8, 78, 44], fill=WHITE, width=1)
    d.ellipse([74, 22, 82, 30], fill=WHITE)
    d.ellipse([74, 22, 82, 30], outline=NAVY, width=1)
    # two players, dark legs on the green pitch
    _person(d, 40, 38, 17, RED, NAVY_D, arms="down")
    _person(d, 116, 38, 17, WHITE, NAVY_D, arms="point")
    # small trophy, corner
    d.polygon([(142, 28), (150, 28), (148, 34), (144, 34)], fill=GOLD)
    d.rectangle([145, 34, 147, 38], fill=GOLD)
    return im


def small_bogor():
    """Mine entrance and stretcher: Bogor toll rises to 13."""
    im, d = _canvas(156, 40, (45, 40, 45))
    d.rectangle([52, 6, 104, 40], fill=(20, 18, 20))
    d.ellipse([56, 2, 100, 18], fill=(20, 18, 20))
    d.rectangle([52, 6, 56, 40], fill=(120, 90, 55))
    d.rectangle([100, 6, 104, 40], fill=(120, 90, 55))
    d.rectangle([52, 2, 104, 6], fill=(120, 90, 55))
    # stretcher with two rescuers, light legs on the dark ground
    d.line([16, 30, 46, 30], fill=(200, 190, 170), width=2)
    d.rectangle([22, 28, 40, 31], fill=(210, 200, 185))
    _person(d, 12, 39, 15, ORANGE, LIGHT_GREY, arms="carry")
    d.ellipse([9, 22, 15, 28], fill=YELLOW)
    _person(d, 50, 39, 15, ORANGE, LIGHT_GREY, arms="carry")
    d.ellipse([47, 22, 53, 28], fill=YELLOW)
    # rescue lamp glow
    d.ellipse([120, 26, 132, 38], fill=YELLOW)
    d.ellipse([124, 30, 128, 34], fill=WHITE)
    return im


def small_germany():
    """Synagogue and police van: two held over bomb plot."""
    im, d = _canvas(156, 40, (225, 225, 220))
    # synagogue
    d.rectangle([16, 16, 66, 40], fill=(235, 220, 185))
    d.ellipse([30, 4, 52, 20], fill=(200, 170, 120))
    d.rectangle([38, 0, 44, 8], fill=(200, 170, 120))
    for wx in (22, 32, 52):
        d.rectangle([wx, 24, wx + 6, 34], fill=NAVY)
    # police van
    d.rectangle([86, 22, 140, 36], fill=BLUE)
    d.rectangle([86, 28, 140, 32], fill=WHITE)
    d.rectangle([132, 24, 146, 36], fill=BLUE)
    d.ellipse([94, 34, 102, 40], fill=(15, 15, 15))
    d.ellipse([124, 34, 132, 40], fill=(15, 15, 15))
    d.rectangle([104, 18, 112, 22], fill=BLUE)
    # barrier
    d.rectangle([8, 34, 60, 38], fill=ORANGE)
    d.rectangle([8, 34, 20, 38], fill=WHITE)
    d.rectangle([32, 34, 44, 38], fill=WHITE)
    return im


LEAD_DRAW = {
    "storm": lead_storm,
    "bok": lead_bok,
    "gaza": lead_gaza,
}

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
