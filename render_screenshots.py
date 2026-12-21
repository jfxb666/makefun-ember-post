"""Render EMBER POST screenshot frames with PIL.

The build machine has no desktop browser, so these are faithful
re-renders of the game's own scene (same palette, layout and HUD
as game/index.html), not browser captures. The README says so.
Run:  python3 render_screenshots.py
Outputs screenshots/01-menu.png, 02-flight.png, 03-final-approach.png
next to this file.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

W, H, HORIZON = 1280, 720, 330
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "screenshots")


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    try:
        return ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/" + name, size)
    except OSError:
        return ImageFont.load_default()


def lerp_color(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def project(x, y, z):
    """World (x right, y down, z ahead) -> screen, as in the game."""
    s = 520 / max(60, z)
    return W / 2 + x * s, HORIZON + y * s, s


def draw_sky(d):
    stops = [
        (0.00, (28, 42, 94)),
        (0.42, (122, 74, 126)),
        (0.62, (232, 131, 90)),
        (0.72, (247, 178, 103)),
        (1.00, (44, 74, 62)),
    ]
    for y in range(H):
        t = y / H
        for i in range(len(stops) - 1):
            lo, hi = stops[i], stops[i + 1]
            if lo[0] <= t <= hi[0]:
                c = lerp_color(lo[1], hi[1], (t - lo[0]) / (hi[0] - lo[0]))
                break
        d.line([(0, y), (W, y)], fill=c)
    # Sun glow and disc.
    for r, a in [(240, 40), (150, 70), (80, 110)]:
        d.ellipse([W * .72 - r, HORIZON - 70 - r,
                   W * .72 + r, HORIZON - 70 + r],
                  fill=(255, 180, 100, a))
    d.ellipse([W * .72 - 34, HORIZON - 104,
               W * .72 + 34, HORIZON - 36], fill=(255, 233, 184))
    # Dusk clouds.
    for _ in range(26):
        x = random.random() * W
        y = 30 + random.random() * 210
        s = .5 + random.random() * 1.4
        d.ellipse([x - 70 * s, y - 17 * s, x + 70 * s, y + 17 * s],
                  fill=(255, 220, 205, 140))
        d.ellipse([x - 4 * s, y - 7 * s, x + 92 * s, y + 19 * s],
                  fill=(255, 220, 205, 140))


def draw_valley(d):
    for y in range(HORIZON, H):
        c = lerp_color((74, 107, 79), (23, 48, 31),
                       (y - HORIZON) / (H - HORIZON))
        d.line([(0, y), (W, y)], fill=c)
    # River.
    pts = []
    for i in range(21):
        z = i * 130 + 60
        x, y, _ = project(math.sin(z * .0016) * 240, 330, z)
        pts.append((x, y))
    d.line(pts, fill=(160, 220, 255, 160), width=4)
    # Snow-capped peaks on both sides.
    for i in range(40):
        z = 200 + i * 240
        side = 1 if i % 2 else -1
        bx, by, s = project(side * 560, 340, z)
        w = (180 + random.random() * 220) * s
        h = (90 + random.random() * 170) * s
        if by < HORIZON + 4:
            continue
        fill = (51, 65, 94) if side < 0 else (61, 74, 99)
        d.polygon([(bx - w, by), (bx, by - h), (bx + w, by)], fill=fill)
        d.polygon([(bx - w * .18, by - h * .82), (bx, by - h),
                   (bx + w * .18, by - h * .82), (bx, by - h * .7)],
                  fill=(255, 240, 225, 220))


def draw_runway(d):
    a = project(-95, 340, 150)
    b = project(95, 340, 150)
    c = project(46, 340, 1500)
    e = project(-46, 340, 1500)
    d.polygon([(a[0], a[1]), (b[0], b[1]), (c[0], c[1]), (e[0], e[1])],
              fill=(34, 38, 46))
    for i in range(9):
        z = 190 + i * 150
        for sx in (-95, 95):
            x, y, s = project(sx, 340, z)
            r = max(2, 7 * s)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 217, 77))
    m1 = project(0, 340, 150)
    m2 = project(0, 340, 1500)
    d.line([m1[:2], m2[:2]], fill=(255, 255, 255), width=4)


def draw_storms(d):
    for sx, sy, sz in [(-330, -60, 1400), (300, 40, 2100)]:
        x, y, s = project(sx, sy, sz)
        r = 95 * s
        for ox, oy, os_ in [(0, 0, 1), (-.6, .15, .7),
                            (.6, .12, .75), (0, -.35, .72)]:
            d.ellipse([x + ox * r - r * os_, y + oy * r - r * .48 * os_,
                       x + ox * r + r * os_, y + oy * r + r * .48 * os_],
                      fill=(38, 44, 72, 225))
        d.line([(x, y + r * .2), (x - r * .18, y + r * .62),
                (x + r * .05, y + r * .62), (x - r * .12, y + r)],
               fill=(255, 230, 120), width=max(2, int(4 * s)))


def draw_rings(d, mode):
    rings = [(0, -20, 420, True), (-150, 60, 1050, False),
             (170, -90, 1700, False), (-60, -140, 2400, False)]
    if mode == "menu":
        rings = rings[1:]
    for rx, ry, rz, nxt in reversed(rings):
        x, y, s = project(rx, ry, rz)
        rad = 64 * s
        col = (255, 217, 77) if nxt else (255, 154, 61)
        d.ellipse([x - rad, y - rad, x + rad, y + rad],
                  outline=col, width=max(3, int(9 * s)))
        if nxt:
            d.text((x, y - rad - 26), "▼", font=font(22),
                   fill=(255, 255, 255), anchor="mm")


def draw_plane(d):
    x, y = W / 2, H * .66
    # Wings and cream tips.
    d.polygon([(x - 268, y + 26), (x - 120, y - 6), (x + 120, y - 6),
               (x + 268, y + 26), (x + 120, y + 44), (x - 120, y + 44)],
              fill=(216, 84, 54))
    for wx in (-238, -196, 196, 238):
        d.ellipse([x + wx - 15, y + 17, x + wx + 15, y + 31],
                  fill=(255, 243, 214))
    # Tail, fuselage, cheatline.
    d.polygon([(x - 14, y + 86), (x, y + 28), (x + 14, y + 86),
               (x + 64, y + 104), (x + 58, y + 118),
               (x - 58, y + 118), (x - 64, y + 104)], fill=(184, 58, 46))
    d.ellipse([x - 40, y - 70, x + 40, y + 122], fill=(240, 205, 150))
    d.pieslice([x - 41, y + 40, x + 41, y + 92], 0, 180,
               fill=(232, 93, 61))
    # Cockpit, glass, pilot.
    d.ellipse([x - 27, y - 58, x + 27, y + 22], fill=(32, 48, 77))
    d.ellipse([x - 21, y - 54, x + 5, y - 14], fill=(170, 225, 255, 190))
    d.ellipse([x - 11, y - 17, x + 11, y + 5], fill=(242, 196, 155))
    d.pieslice([x - 12, y - 25, x + 12, y - 1], 180, 360,
               fill=(122, 74, 33))
    # Mail sacks and propeller blur.
    for sx in (-52, 52):
        d.ellipse([x + sx - 17, y + 22, x + sx + 17, y + 66],
                  fill=(138, 98, 56))
        d.text((x + sx, y + 44), "✉", font=font(16),
               fill=(255, 255, 255), anchor="mm")
    d.ellipse([x - 86, y - 79, x + 86, y - 53],
              outline=(255, 255, 255, 120), width=5)
    for off in (-248, 248):
        d.line([(x + off, y + 30), (x + off * 1.15, y + 150),
                (x + off * 1.3, y + 270)],
               fill=(255, 255, 255, 110), width=4)


def draw_hud(d, mode):
    gauges = [(86, "SPEED", "118", "kt"),
              (222, "ALTITUDE", "1240", "ft"),
              (W - 86, "HEADING", "090°", "")]
    for gx, label, val, unit in gauges:
        gy = H - 86
        d.ellipse([gx - 62, gy - 62, gx + 62, gy + 62],
                  fill=(10, 16, 32, 185), outline=(255, 255, 255, 140),
                  width=2)
        d.text((gx, gy - 2), val, font=font(25),
               fill=(255, 217, 77), anchor="mm")
        d.text((gx, gy + 20), label, font=font(11),
               fill=(207, 227, 255), anchor="mm")
        d.text((gx, gy - 46), unit, font=font(10),
               fill=(143, 182, 221), anchor="mm")
    d.rounded_rectangle([W / 2 - 190, 18, W / 2 + 190, 82], 14,
                        fill=(10, 16, 32, 160))
    score = "SCORE 640" if mode == "flight" else "SCORE 1820"
    rings = "Rings 6/14   Hull ♥♥♥" if mode == "flight" \
        else "Rings 14/14   Hull ♥♥♥"
    banner = "Thread the ember rings!" if mode == "flight" \
        else "Final approach — centre, descend, slow"
    d.text((W / 2, 42), score, font=font(30),
           fill=(255, 255, 255), anchor="mm")
    d.text((W / 2, 68), rings, font=font(16),
           fill=(255, 217, 160), anchor="mm")
    d.text((W / 2, 128), banner, font=font(30),
           fill=(255, 255, 255), anchor="mm",
           stroke_width=2, stroke_fill=(0, 0, 0))


def draw_menu(d):
    d.rectangle([0, 0, W, H], fill=(8, 12, 28, 150))
    d.rounded_rectangle([W / 2 - 390, H / 2 - 215,
                         W / 2 + 390, H / 2 + 215], 24,
                        fill=(16, 24, 48, 240), outline=(255, 179, 71),
                        width=3)
    d.text((W / 2, H / 2 - 150), "EMBER POST", font=font(58),
           fill=(255, 217, 77), anchor="mm")
    lines = [
        "Valley Mail Run — dusk delivery flight", "",
        "Thread 14 ember rings, dodge storm cells,",
        "then land on the lit strip: centre, low, slow.", "",
        "Steer: arrows / WASD / mouse / touch",
        "Shift boost · Ctrl slow · P pause · M mute", "",
        "▶  Press Enter or click to take off",
    ]
    for i, line in enumerate(lines):
        d.text((W / 2, H / 2 - 80 + i * 36), line, font=font(22),
               fill=(234, 242, 255), anchor="mm")


def scene(mode):
    random.seed(20261221)
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im, "RGBA")
    draw_sky(d)
    draw_valley(d)
    if mode == "final":
        draw_runway(d)
    draw_storms(d)
    draw_rings(d, mode)
    draw_plane(d)
    if mode == "menu":
        draw_menu(d)
    else:
        draw_hud(d, mode)
    return im


def main():
    os.makedirs(OUT, exist_ok=True)
    scene("menu").save(os.path.join(OUT, "01-menu.png"))
    scene("flight").save(os.path.join(OUT, "02-flight.png"))
    scene("final").save(os.path.join(OUT, "03-final-approach.png"))
    print("rendered 3 screenshots to", OUT)


if __name__ == "__main__":
    main()
