"""Render SUNWAKE screenshot frames with PIL.

The build machine has no desktop browser, so these are faithful
re-renders of the game's own scene (same palette, layout and HUD
as game/index.html), not browser captures. The README says so.
Run:  python3 render_screenshots.py
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "screenshots")
CREAM = (255, 243, 214)
GOLD = (255, 217, 138)


def font(size):
    try:
        return ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    except OSError:
        return ImageFont.load_default()


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def sky(img, prog):
    d = ImageDraw.Draw(img, "RGBA")
    stops = [(0.0, (20, 29, 69)), (0.45, (74, 58, 110)),
             (0.72, (201, 111, 94)), (1.0, (242, 166, 94))]
    for y in range(H):
        t = y / H
        for i in range(len(stops) - 1):
            if stops[i][0] <= t <= stops[i + 1][0]:
                f = (t - stops[i][0]) / (stops[i + 1][0] - stops[i][0])
                d.line([(0, y), (W, y)],
                       fill=lerp(stops[i][1], stops[i + 1][1], f))
                break
    rng = random.Random(77)
    for _ in range(170):
        x, y = rng.random() * W, rng.random() * H * 0.62
        a = int(255 * (0.25 + 0.75 * prog) * rng.uniform(0.5, 1.0))
        r = rng.uniform(0.6, 2.3)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 248, 230, a))
    for k in range(3):  # aurora
        pts = [(x, 70 + k * 36 + math.sin(x * 0.004 + k * 1.7) * 26)
               for x in range(0, W + 24, 24)]
        d.line(pts, fill=(95 + k * 30, 212 - k * 40, 196 - k * 20, 46),
               width=26 - k * 6)
    sx, sy = W * 0.8, 300 + 260 * prog
    for r, a in [(260, 26), (170, 44), (100, 70)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 190, 110, a))
    d.ellipse([sx - 54, sy - 54, sx + 54, sy + 54], fill=(255, 227, 174))
    d.ellipse([sx - 46, sy - 46, sx + 46, sy + 46], fill=(255, 243, 214))
    return d


def whale(d, rescued, cx=665, cy=250):
    alpha = int(255 * (0.34 + 0.4 * rescued / 12))
    body = (29, 42, 94, alpha)
    d.polygon([(cx - 330, cy + 30), (cx - 240, cy - 70), (cx - 60, cy - 105),
               (cx + 120, cy - 78), (cx + 250, cy - 58), (cx + 356, cy + 34),
               (cx + 300, cy + 84), (cx + 150, cy + 112), (cx - 20, cy + 104),
               (cx - 190, cy + 96), (cx - 300, cy + 74)], fill=body)
    d.polygon([(cx - 320, cy + 26), (cx - 478, cy - 64), (cx - 398, cy + 40),
               (cx - 470, cy + 108), (cx - 322, cy + 52)], fill=body)
    d.polygon([(cx + 60, cy + 86), (cx - 46, cy + 196), (cx - 6, cy + 92)],
              fill=body)
    for i in range(12):
        mx, my = cx - 240 + i * 46, cy - 34 + math.sin(i * 1.3) * 20
        lit = i < rescued
        r = 26 if lit else 10
        d.ellipse([mx - r, my - r, mx + r, my + r],
                  fill=(255, 217, 138, 90 if lit else 30))
        rr = 4 if lit else 2.2
        d.ellipse([mx - rr, my - rr, mx + rr, my + rr],
                  fill=GOLD if lit else (170, 180, 224))
    ex, ey = cx + 258, cy + 6
    d.ellipse([ex - 34, ey - 34, ex + 34, ey + 34], fill=(255, 217, 138, 90))
    d.ellipse([ex - 9, ey - 9, ex + 9, ey + 9], fill=(255, 233, 184))
    d.ellipse([ex - 4.4, ey - 4.4, ex + 4.4, ey + 4.4], fill=(16, 23, 47))


def clouds(d, seed, front):
    rng = random.Random(seed)
    for _ in range(8):
        x, y = rng.random() * W, 60 + rng.random() * 480
        s = rng.uniform(1.05, 1.8) if front else rng.uniform(0.5, 1.05)
        col = (232, 217, 232, 64) if front else (203, 184, 221, 44)
        for ox, oy, r in [(0, 0, 64), (52, 8, 46), (-54, 10, 44), (18, -20, 42)]:
            d.ellipse([x + (ox - r) * s, y + (oy - r) * s * 0.62,
                       x + (ox + r) * s, y + (oy + r) * s * 0.62], fill=col)


def sea(d):
    for y in range(H - 64, H):
        t = (y - (H - 64)) / 64
        d.line([(0, y), (W, y)], fill=lerp((122, 74, 99), (44, 42, 85), t))
    for i in range(26):
        x = (i * 173) % (W + 120) - 60
        y = H - 64 + 8 + (i % 4) * 13
        d.line([(x, y), (x + 26 + (i % 3) * 14, y)],
               fill=(255, 217, 138, 128), width=2)


def bird(d, x, y, s=1.15, color=GOLD):
    d.line([(x - 15 * s, y), (x, y - 6 * s), (x + 16 * s, y - 2 * s)],
           fill=color, width=max(2, int(3.4 * s)))
    d.ellipse([x - 3.4 * s, y - 2.4 * s, x + 3.4 * s, y + 4.4 * s], fill=color)


def plane(d, x, y):
    for i in range(16):
        tx, ty = x - 30 - i * 17, y + math.sin(-i * 0.7) * 7 + i * 1.2
        r = 26 - i
        d.ellipse([tx - r, ty - r, tx + r, ty + r],
                  fill=(255, 190 - i * 4, 110, int(87 - i * 4.6)))
    d.polygon([(x + 52, y), (x - 40, y - 24), (x - 22, y), (x - 40, y + 26)],
              fill=(255, 246, 227))
    d.polygon([(x + 52, y), (x - 22, y), (x - 40, y + 26)],
              fill=(232, 213, 181))
    d.ellipse([x - 36, y - 10, x + 24, y + 50], fill=(255, 200, 110, 70))
    d.ellipse([x - 11, y + 15, x - 1, y + 25], fill=GOLD)


def storm(d, x, y, r):
    for k in range(5):
        a = k * 1.26
        ox, oy = x + math.cos(a) * r * 0.42, y + math.sin(a) * r * 0.3
        rr = r * 0.78
        d.ellipse([ox - rr, oy - rr, ox + rr, oy + rr], fill=(52, 62, 108, 200))
    d.line([(x + 4, y - 6), (x - 8, y + 20), (x + 3, y + 20), (x - 6, y + 48)],
           fill=(255, 240, 190), width=3)
    for i in range(7):
        rx = x - r * 0.7 + i * r * 0.23
        ry = y + r * 0.45 + (i * 37) % 46
        d.line([(rx, ry), (rx - 7, ry + 20)], fill=(170, 190, 240, 110), width=2)


def lighthouse(d, x):
    base = H - 64
    d.polygon([(x - 190, base), (x, base - 92), (x + 200, base)],
              fill=(35, 44, 88))
    tw, th, ty = 34, 210, base - 70 - 210
    for i in range(5):
        col = (243, 227, 207) if i % 2 else (198, 91, 91)
        w_t, w_b = tw - i * 2.4, tw - (i - 1) * 2.4
        d.polygon([(x - w_b / 2, ty + th - i * th / 5),
                   (x + w_b / 2, ty + th - i * th / 5),
                   (x + w_t / 2, ty + th - (i + 1) * th / 5),
                   (x - w_t / 2, ty + th - (i + 1) * th / 5)], fill=col)
    ly = ty - 16
    d.polygon([(x, ly), (x - 560, ly - 64), (x - 560, ly + 64)],
              fill=(255, 238, 180, 60))
    d.ellipse([x - 60, ly - 60, x + 60, ly + 60], fill=(255, 230, 160, 80))
    d.ellipse([x - 13, ly - 13, x + 13, ly + 13], fill=(255, 246, 218))


def panel(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], 16,
                        fill=(14, 20, 48, 184),
                        outline=(255, 217, 138, 115), width=2)


def text(d, s, x, y, size, color=CREAM, anchor="mm"):
    d.text((x, y), s, font=font(size), fill=color, anchor=anchor)


def hud(d, time_left, rescued, score, prog):
    panel(d, 28, 22, 330, 58)
    text(d, "SUNSET", 48, 42, 15, GOLD, "lm")
    text(d, f"{time_left}s", 338, 42, 24, CREAM, "rm")
    d.rounded_rectangle([48, 58, 338, 67], 5, fill=(255, 255, 255, 40))
    d.rounded_rectangle([48, 58, 48 + 290 * time_left / 72, 67], 5,
                        fill=(255, 190, 130))
    panel(d, W // 2 - 150, 22, 300, 58)
    bird(d, W // 2 - 108, 51, 0.95)
    text(d, f"{rescued} / 12", W // 2 - 58, 51, 26, CREAM, "lm")
    text(d, str(score), W // 2 + 128, 51, 26, GOLD, "rm")
    d.rounded_rectangle([W // 2 - 260, H - 34, W // 2 + 260, H - 27], 4,
                        fill=(255, 255, 255, 46))
    d.rounded_rectangle([W // 2 - 260, H - 34,
                         W // 2 - 260 + 520 * prog, H - 27], 4, fill=GOLD)
    panel(d, W - 84, 22, 56, 56)
    text(d, "♪", W - 56, 52, 28, CREAM)


def scene(prog, rescued):
    img = Image.new("RGB", (W, H), (14, 22, 48))
    d = sky(img, prog)
    whale(d, rescued)
    clouds(d, 913, False)
    sea(d)
    return img, d


def main():
    os.makedirs(OUT, exist_ok=True)
    img, d = scene(0.05, 0)  # menu
    plane(d, 435, 330)
    bird(d, 760, 300); bird(d, 900, 210); bird(d, 620, 460)
    clouds(d, 555, True)
    d.rectangle([0, 0, W, H], fill=(10, 14, 36, 87))
    text(d, "S U N W A K E", W // 2, 150, 84)
    text(d, "T H E   L A S T   S K Y   W H A L E", W // 2, 212, 25, GOLD)
    text(d, "Rescue 12 light birds. Wake the whale. Reach the lighthouse "
            "before sunset.", W // 2, 286, 24)
    text(d, "Storms steal 3 seconds — skim past them for a near-miss bonus.",
         W // 2, 324, 21, (217, 210, 242))
    panel(d, W // 2 - 170, 396, 340, 68)
    text(d, "▶  BEGIN THE FLIGHT", W // 2, 432, 27, GOLD)
    text(d, "W / S or ↑ ↓ · mouse · touch      P pause · M mute",
         W // 2, 512, 20, (207, 200, 238))
    img.save(os.path.join(OUT, "01-menu.png"))

    img, d = scene(0.45, 6)  # flight
    storm(d, 880, 420, 92); storm(d, 1150, 190, 70)
    bird(d, 700, 260); bird(d, 980, 330)
    for i in range(6):
        bird(d, 435 - 56 - i * 34, 330 + (20 if i % 2 else -14), 0.8, CREAM)
    plane(d, 435, 330)
    clouds(d, 555, True)
    hud(d, 41, 6, 975, 0.45)
    text(d, "COMBO x6", W // 2, 98, 19, (95, 212, 196))
    img.save(os.path.join(OUT, "02-flight.png"))

    img, d = scene(0.92, 11)  # lighthouse approach
    lighthouse(d, 1030)
    bird(d, 820, 240)
    for i in range(11):
        bird(d, 435 - 56 - i * 34, 300 + (20 if i % 2 else -14), 0.8, CREAM)
    plane(d, 435, 300)
    clouds(d, 555, True)
    hud(d, 9, 11, 2875, 0.92)
    img.save(os.path.join(OUT, "03-final-approach.png"))
    print("screenshots written to", OUT)


if __name__ == "__main__":
    main()
