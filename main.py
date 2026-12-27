"""One Image: A Friendly Robot Trying to Bake Bread.

Draws the scene pixel by pixel and writes a PNG with only the
standard library, so it runs in a bare sandbox.
"""

import math
import os
import struct
import zlib

W, H = 1024, 1024
px = bytearray(W * H * 3)


def set_px(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            set_px(x, y, rgb)


def ellipse(cx, cy, rx, ry, rgb):
    for y in range(cy - ry, cy + ry + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = int(rx * math.sqrt(1 - t * t))
        rect(cx - dx, y, cx + dx + 1, y + 1, rgb)


def disc(cx, cy, r, rgb):
    ellipse(cx, cy, r, r, rgb)


def line(x0, y0, x1, y1, rgb, thick=6):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        disc(x, y, thick, rgb)



def scene():
    # Warm kitchen wall and floor.
    rect(0, 0, W, 700, (250, 226, 188))
    rect(0, 700, W, H, (176, 118, 78))
    for x in range(0, W, 128):
        line(x, 700, x - 60, H, (150, 98, 64), 3)
    # Window with morning light.
    rect(70, 80, 330, 360, (255, 248, 220))
    rect(88, 98, 312, 342, (168, 216, 240))
    disc(255, 160, 38, (255, 214, 90))
    rect(192, 98, 208, 342, (255, 248, 220))
    rect(88, 212, 312, 228, (255, 248, 220))
    # Shelf with jars.
    rect(690, 170, 970, 190, (140, 92, 58))
    for i, col in enumerate([(214, 92, 76), (96, 168, 120), (240, 190, 80)]):
        x = 720 + i * 84
        rect(x, 104, x + 56, 170, col)
        rect(x + 6, 92, x + 50, 106, (90, 64, 48))
    # Oven on the right, glowing.
    rect(700, 470, 970, 860, (84, 88, 100))
    rect(730, 540, 940, 760, (52, 44, 48))
    rect(748, 566, 922, 734, (255, 140, 52))
    ellipse(835, 700, 70, 34, (255, 196, 96))
    for i in range(4):
        disc(750 + i * 58, 508, 13, (220, 224, 232))
    # Counter with flour sack and bowl.
    rect(60, 640, 430, 680, (140, 92, 58))
    rect(84, 680, 110, 880, (116, 76, 48))
    rect(380, 680, 406, 880, (116, 76, 48))
    ellipse(180, 622, 86, 34, (96, 150, 190))
    ellipse(180, 612, 74, 24, (252, 248, 238))
    rect(300, 540, 392, 644, (238, 226, 200))
    ellipse(346, 544, 46, 18, (252, 248, 238))
    # Friendly robot, centre stage, holding a tray of bread.
    steel = (176, 196, 212)
    dark = (70, 84, 104)
    # Legs and feet.
    rect(470, 760, 510, 900, dark)
    rect(560, 760, 600, 900, dark)
    ellipse(482, 912, 52, 20, dark)
    ellipse(588, 912, 52, 20, dark)
    # Rounded body with a heart light.
    ellipse(535, 640, 132, 150, steel)
    ellipse(535, 640, 104, 122, (204, 220, 232))
    disc(535, 610, 30, (240, 96, 110))
    ellipse(520, 596, 15, 15, (240, 96, 110))
    ellipse(550, 596, 15, 15, (240, 96, 110))
    rect(478, 688, 592, 704, dark)
    for i in range(3):
        disc(505 + i * 30, 696, 7, (120, 220, 160))
    # Arms reaching forward to the tray.
    line(430, 590, 330, 690, steel, 26)
    line(640, 590, 740, 690, steel, 26)
    disc(330, 692, 30, dark)
    disc(740, 692, 30, dark)
    # Head: dome, antenna, kind eyes, smile, rosy cheeks.
    ellipse(535, 380, 150, 128, steel)
    rect(385, 380, 685, 470, steel)
    ellipse(535, 420, 122, 88, (238, 248, 252))
    line(535, 262, 535, 196, dark, 8)
    disc(535, 182, 22, (255, 196, 64))
    disc(478, 404, 26, (40, 52, 72))
    disc(592, 404, 26, (40, 52, 72))
    disc(487, 395, 9, (255, 255, 255))
    disc(601, 395, 9, (255, 255, 255))
    for a in range(15, 166, 3):
        t = math.radians(a)
        disc(int(535 + 46 * math.cos(t)), int(436 + 34 * math.sin(t)), 6, (40, 52, 72))
    ellipse(440, 452, 26, 15, (248, 170, 170))
    ellipse(630, 452, 26, 15, (248, 170, 170))
    disc(382, 400, 26, (240, 160, 80))
    disc(688, 400, 26, (240, 160, 80))
    # Chef hat, slightly askew.
    ellipse(520, 268, 118, 52, (255, 255, 255))
    ellipse(462, 232, 62, 48, (255, 255, 255))
    ellipse(580, 226, 66, 52, (255, 255, 255))
    rect(424, 262, 626, 300, (244, 244, 248))
    # Tray with a golden loaf, steam curls rising.
    rect(300, 700, 770, 722, (110, 116, 128))
    ellipse(535, 668, 150, 52, (216, 150, 76))
    ellipse(535, 648, 128, 42, (232, 172, 96))
    for i in range(3):
        x = 462 + i * 72
        line(x, 626, x + 34, 650, (196, 122, 58), 7)
    for cx in (450, 535, 620):
        for s in range(60):
            y = 596 - s * 2
            x = cx + int(16 * math.sin(s / 9.0))
            disc(x, y, 6, (255, 255, 255))
    # Flour dusting on the floor and a spilled egg.
    ellipse(360, 940, 90, 18, (252, 248, 238))
    ellipse(700, 952, 60, 14, (252, 248, 238))
    disc(770, 936, 20, (255, 204, 84))


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 6))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)


def main():
    scene()
    os.makedirs("/output", exist_ok=True)
    write_png("/output/entry.png")


if __name__ == "__main__":
    main()
