"""Sofa Fluff Denial: a golden retriever, proudly innocent.

Procedural editorial-cartoon painting with Pillow, drawn at 2x and
downscaled to a smooth 1024x1024 PNG at /output/entry.png. The joke
must read at a glance: exploded left cushion, fluff everywhere
(including on the dog), one paw raised in a solemn oath, side-eye,
a tilted halo, and a speech bubble denying everything.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersampling factor
W = 1024 * S
rng = random.Random(20261219)

CREAM = (250, 238, 214)
WALL = (247, 226, 196)
WALL_D = (238, 210, 172)
FLOOR = (196, 138, 92)
FLOOR_D = (172, 114, 72)
TEAL = (38, 128, 133)
TEAL_D = (27, 99, 105)
TEAL_L = (66, 156, 158)
FLUFF = (255, 253, 248)
FLUFF_S = (226, 222, 210)
GOLD = (232, 168, 84)
GOLD_L = (246, 199, 120)
GOLD_D = (196, 126, 55)
CREAM_FUR = (252, 231, 190)
INK = (74, 48, 36)
PINK = (240, 150, 150)


def sc(box):
    return [v * S for v in box]


def pts(seq):
    return [(x * S, y * S) for x, y in seq]


class Painter:
    def __init__(self):
        self.img = Image.new("RGB", (W, W), WALL)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def rr(self, box, r, fill, outline=None, width=1):
        self.d.rounded_rectangle(sc(box), r * S, fill=fill,
                                 outline=outline, width=width * S)

    def el(self, box, fill, outline=None, width=1):
        self.d.ellipse(sc(box), fill=fill, outline=outline, width=width * S)

    def poly(self, seq, fill, outline=None, width=1):
        self.d.polygon(pts(seq), fill=fill, outline=outline, width=width * S)

    def line(self, seq, fill, width=3, joint="curve"):
        self.d.line(pts(seq), fill=fill, width=width * S, joint=joint)

    def arc(self, box, a0, a1, fill, width=3):
        self.d.arc(sc(box), a0, a1, fill=fill, width=width * S)

    def curve(self, p0, p1, p2, fill, width=3, steps=40):
        """Quadratic bezier as a smooth thick stroke."""
        seq = []
        for i in range(steps + 1):
            t = i / steps
            x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
            y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
            seq.append((x, y))
        self.line(seq, fill, width)

    def font(self, size):
        for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                     "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
            try:
                return ImageFont.truetype(path, size * S)
            except OSError:
                continue
        return ImageFont.load_default(size=size * S)

    def text(self, xy, s, size, fill=INK, anchor="mm"):
        self.d.text((xy[0] * S, xy[1] * S), s, font=self.font(size),
                    fill=fill, anchor=anchor, align="center")

    def fluff(self, cx, cy, r, n=14, squash=0.72):
        """One cloud of cushion stuffing: shaded base, bright lobes."""
        for _ in range(n):
            a = rng.uniform(0, math.tau)
            dist = rng.uniform(0, r * 0.62)
            x = cx + math.cos(a) * dist
            y = cy + math.sin(a) * dist * squash
            rr_ = rng.uniform(r * 0.34, r * 0.58)
            self.el([x - rr_, y - rr_ * squash + rr_ * 0.16,
                     x + rr_, y + rr_ * squash + rr_ * 0.16], FLUFF_S)
        for _ in range(n):
            a = rng.uniform(0, math.tau)
            dist = rng.uniform(0, r * 0.58)
            x = cx + math.cos(a) * dist
            y = cy + math.sin(a) * dist * squash - r * 0.08
            rr_ = rng.uniform(r * 0.3, r * 0.52)
            self.el([x - rr_, y - rr_ * squash, x + rr_, y + rr_ * squash],
                    FLUFF)
        for _ in range(n // 2):  # wispy curls on top
            x = cx + rng.uniform(-r, r) * 0.8
            y = cy + rng.uniform(-r, r) * 0.4
            self.arc([x - 16, y - 10, x + 16, y + 10], 180, 360,
                     (214, 208, 194), 2)

    def fur(self, cx, cy, r, n, color, spread=1.0):
        for _ in range(n):
            a = rng.uniform(0, math.tau)
            x = cx + math.cos(a) * r * rng.uniform(0.3, 1.0) * spread
            y = cy + math.sin(a) * r * rng.uniform(0.3, 1.0)
            ln = rng.uniform(10, 26)
            self.curve((x, y), (x + ln * 0.4, y + ln * 0.5),
                       (x + ln * 0.2, y + ln), color, 2, steps=8)


def paint():
    p = Painter()
    d = p.d
    # ---- room: wall, wainscot, floor, rug
    for i in range(64):  # soft vertical wall gradient
        t = i / 63
        col = tuple(int(WALL[j] + (WALL_D[j] - WALL[j]) * t) for j in range(3))
        d.rectangle([0, i * 12 * S, W, (i + 1) * 12 * S], fill=col)
    p.rr([-10, 700, 1034, 1034], 4, FLOOR)
    for x in range(-80, 1100, 128):  # floor planks
        p.line([(x, 706), (x - 60, 1024)], FLOOR_D, 3)
    p.line([(0, 700), (1024, 700)], (150, 96, 58), 5)
    p.el([90, 830, 940, 1010], (214, 96, 84))          # rug
    p.el([130, 852, 900, 990], (226, 122, 102))
    p.el([185, 874, 845, 966], (214, 96, 84))
    # crooked picture frame, knocked askew by the blast
    frame = Image.new("RGBA", (300 * S, 240 * S), (0, 0, 0, 0))
    fd = ImageDraw.Draw(frame)
    fd.rounded_rectangle([0, 0, 300 * S, 240 * S], 10 * S, fill=(140, 92, 52))
    fd.rounded_rectangle([16 * S, 16 * S, 284 * S, 224 * S], 6 * S,
                         fill=(188, 222, 232))
    fd.ellipse([196 * S, 34 * S, 256 * S, 94 * S], fill=(252, 205, 92))
    fd.polygon(pts([(16, 224), (110, 120), (180, 190), (230, 140),
                    (284, 224)]), fill=(110, 170, 110))
    frame = frame.rotate(9, resample=Image.BICUBIC, expand=True)
    p.img.paste(frame, (int(726 * S), int(48 * S)), frame)
    p.d = ImageDraw.Draw(p.img, "RGBA")
    # wall clock, stopped at the moment of the crime
    p.el([556, 66, 656, 166], (255, 252, 244), (140, 92, 52), 7)
    p.line([(606, 116), (606, 84)], INK, 5)
    p.line([(606, 116), (630, 128)], INK, 5)
    p.el([600, 110, 612, 122], INK)

    # ---- sofa
    p.el([110, 806, 930, 862], (0, 0, 0, 46))          # ground shadow
    p.rr([118, 330, 912, 668], 56, TEAL_D)             # back
    p.rr([140, 348, 500, 620], 44, TEAL)               # left back cushion
    p.rr([524, 348, 890, 620], 44, TEAL)               # right back cushion
    p.rr([140, 348, 500, 430], 44, TEAL_L)             # cushion sheen
    p.rr([524, 348, 890, 430], 44, TEAL_L)
    for bx, by in [(220, 500), (330, 500), (440, 500), (610, 500),
                   (720, 500), (830, 500)]:            # tufting buttons
        p.el([bx - 9, by - 9, bx + 9, by + 9], TEAL_D)
    p.rr([96, 470, 216, 796], 52, TEAL_D)              # arms
    p.rr([814, 470, 934, 796], 52, TEAL_D)
    p.rr([96, 470, 216, 560], 52, TEAL)
    p.rr([814, 470, 934, 560], 52, TEAL)
    p.rr([150, 612, 880, 792], 40, TEAL_D)             # seat base
    p.rr([176, 596, 512, 712], 34, TEAL)               # seat cushions
    p.rr([524, 596, 854, 712], 34, TEAL)
    for lx in (170, 830):                              # wooden legs
        p.poly([(lx, 788), (lx + 34, 788), (lx + 26, 852), (lx + 6, 852)],
               (120, 76, 44))
    # the exploded left cushion: jagged tear, dark guts, burst seams
    tear = [(196, 470), (258, 420), (300, 486), (356, 428), (398, 500),
            (452, 462), (446, 556), (478, 620), (396, 640), (372, 688),
            (296, 648), (238, 686), (222, 592), (168, 552)]
    p.poly(tear, (16, 62, 68))
    inner = [(x + (320 - x) * 0.16, y + (556 - y) * 0.16) for x, y in tear]
    p.poly(inner, (10, 44, 50))
    for i in range(0, len(tear), 2):                   # torn fabric flaps
        x, y = tear[i]
        p.poly([(x, y), (x + rng.uniform(-46, 46), y + rng.uniform(-40, 40)),
                (x + rng.uniform(-20, 20), y + rng.uniform(10, 44))], TEAL_L)
    for a in range(0, 360, 24):                        # blast lines
        rad = math.radians(a)
        x0, y0 = 320 + math.cos(rad) * 168, 556 + math.sin(rad) * 148
        x1, y1 = 320 + math.cos(rad) * 196, 556 + math.sin(rad) * 174
        if y1 > 300:
            p.line([(x0, y0), (x1, y1)], (198, 150, 96), 4)

    # ---- fluff: bursting from the tear, drifting, piled on the floor
    p.fluff(320, 540, 150, 22)
    p.fluff(238, 640, 104, 16)
    p.fluff(428, 648, 96, 16)
    p.fluff(150, 470, 70, 12)
    p.fluff(478, 470, 62, 11)
    p.fluff(300, 830, 150, 18, squash=0.5)
    p.fluff(540, 872, 120, 15, squash=0.5)
    p.fluff(120, 880, 96, 13, squash=0.5)
    p.fluff(880, 856, 104, 14, squash=0.5)
    for _ in range(46):                                # airborne wisps
        x, y = rng.uniform(60, 970), rng.uniform(240, 820)
        r = rng.uniform(7, 22)
        p.el([x - r, y - r * 0.7, x + r, y + r * 0.7], (255, 255, 252, 215))
    # paw-print trail in the fluff, cushion -> dog (the evidence)
    for i, (x, y) in enumerate([(420, 724), (486, 756), (548, 730),
                                (606, 764)]):
        p.el([x - 17, y - 13, x + 17, y + 13], (206, 198, 182))
        for dx in (-18, -6, 6, 18):
            p.el([x + dx - 6, y - 26, x + dx + 6, y - 14], (206, 198, 182))

    # ---- the dog: sitting proudly on the right cushion
    p.el([566, 742, 884, 806], (0, 0, 0, 40))          # seat shadow
    # tail thumping the cushion, motion arcs
    p.curve((826, 700), (916, 676), (930, 596), GOLD_D, 44)
    p.curve((826, 700), (916, 676), (930, 596), GOLD, 34)
    p.curve((930, 596), (936, 566), (922, 544), CREAM_FUR, 26)
    for r in (52, 80):
        p.arc([884 - r, 560 - r, 884 + r, 560 + r], -70, 30, (198, 150, 96), 4)
    # haunches and body, chest out
    p.el([566, 610, 700, 792], GOLD)
    p.el([756, 610, 890, 792], GOLD)
    p.poly([(612, 470), (848, 470), (876, 742), (584, 742)], GOLD)
    p.el([584, 452, 876, 770], GOLD)
    p.el([646, 500, 814, 768], CREAM_FUR)              # proud chest
    p.fur(730, 620, 120, 26, GOLD_L)
    p.fur(730, 640, 100, 18, (240, 214, 168))
    # hind paws splayed in the fluff
    for px in (612, 848):
        p.el([px - 52, 740, px + 52, 796], GOLD_L, GOLD_D, 3)
        for dx in (-26, 0, 26):
            p.line([(px + dx, 756), (px + dx, 782)], GOLD_D, 4)
    # left front leg planted, paw flat (nothing to hide)
    p.rr([636, 596, 700, 776], 30, GOLD)
    p.el([622, 742, 714, 796], GOLD_L, GOLD_D, 3)
    for dx in (-22, 0, 22):
        p.line([(668 + dx, 758), (668 + dx, 784)], GOLD_D, 4)
    # (right front leg is raised in a solemn oath, drawn after the head
    # so the ear cannot hide it)
    # ears, long and feathery
    p.poly([(616, 300), (540, 380), (566, 560), (650, 520), (656, 360)], GOLD_D)
    p.poly([(844, 300), (920, 380), (894, 560), (810, 520), (804, 360)], GOLD_D)
    p.fur(596, 440, 62, 16, GOLD)
    p.fur(864, 440, 62, 16, GOLD)
    # head held high
    p.el([592, 238, 868, 528], GOLD)
    p.el([612, 258, 848, 470], GOLD_L)
    p.fur(730, 300, 110, 20, GOLD)
    # muzzle, nose up, whistle of innocence
    p.el([648, 398, 812, 524], CREAM_FUR)
    p.el([694, 392, 766, 446], (58, 40, 38))
    p.el([706, 400, 736, 420], (120, 96, 92))
    p.curve((730, 446), (728, 468), (716, 480), INK, 5)
    p.el([694, 472, 726, 500], (255, 255, 255), INK, 4)  # pursed whistle lips
    p.el([704, 482, 716, 492], INK)
    p.curve((726, 486), (756, 494), (780, 474), INK, 5)  # smug smile
    p.arc([648, 430, 724, 510], 20, 120, INK, 4)       # smug cheek line
    # side-eye: pupils slid hard away from the wreck
    for ex in (662, 798):
        p.el([ex - 34, 330, ex + 34, 398], (255, 255, 255), INK, 4)
        p.el([ex + 6, 342, ex + 36, 390], (52, 36, 30))  # hard side-eye
        p.el([ex + 20, 348, ex + 31, 360], (255, 255, 255))
        p.arc([ex - 34, 330, ex + 34, 398], -60, 60, INK, 4)
        p.arc([ex - 38, 322, ex + 38, 396], 180, 360, GOLD_D, 7)  # lids
    # raised innocent brows
    p.curve((622, 316), (662, 292), (702, 310), GOLD_D, 9)
    p.curve((758, 310), (798, 292), (838, 316), GOLD_D, 9)
    # blush of the falsely accused
    p.el([606, 420, 664, 456], (244, 164, 140, 130))
    p.el([796, 420, 854, 456], (244, 164, 140, 130))
    # incriminating fluff: on the head, on the nose
    p.fluff(676, 252, 44, 9)
    p.fluff(782, 268, 34, 8)
    p.fluff(742, 404, 20, 6)
    # tilted halo, slightly dented by events
    halo = Image.new("RGBA", (280 * S, 110 * S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse([8 * S, 22 * S, 272 * S, 92 * S], outline=(250, 196, 64, 235),
               width=13 * S)
    hd.ellipse([8 * S, 18 * S, 272 * S, 86 * S], outline=(255, 226, 130, 235),
               width=6 * S)
    halo = halo.rotate(-11, resample=Image.BICUBIC, expand=True)
    p.img.paste(halo, (int(588 * S), int(158 * S)), halo)
    p.d = ImageDraw.Draw(p.img, "RGBA")
    for sx, sy in [(606, 196), (856, 178), (742, 150)]:  # halo sparkles
        p.poly([(sx, sy - 16), (sx + 5, sy - 5), (sx + 16, sy), (sx + 5, sy + 5),
                (sx, sy + 16), (sx - 5, sy + 5), (sx - 16, sy),
                (sx - 5, sy - 5)], (252, 210, 92))

    # right front leg raised in a solemn oath, clear of the ear
    p.curve((818, 576), (902, 540), (916, 438), GOLD_D, 60)
    p.curve((818, 576), (902, 540), (916, 438), GOLD, 48)
    p.fur(892, 500, 40, 8, GOLD_L)
    p.el([868, 344, 964, 444], GOLD_L, GOLD_D, 4)      # raised paw pad
    p.el([894, 390, 940, 430], PINK)
    for dx, dy in [(-32, -4), (-12, -20), (12, -20), (32, -4)]:
        p.el([916 + dx - 12, 378 + dy - 14, 916 + dx + 12, 378 + dy + 14],
             PINK)
    p.fluff(878, 452, 28, 7)                           # fluff stuck to paw
    # ---- speech bubble: the denial
    p.poly([(430, 168), (560, 300), (392, 196)], (255, 255, 255), INK, 4)
    p.rr([44, 44, 486, 196], 42, (255, 255, 255), INK, 5)
    p.text((265, 94), "It was like that", 44)
    p.text((265, 146), "when I got here.", 44)
    # a few last drifting feathers of fluff in front
    for _ in range(18):
        x, y = rng.uniform(40, 990), rng.uniform(560, 980)
        r = rng.uniform(8, 20)
        p.el([x - r, y - r * 0.7, x + r, y + r * 0.7], (255, 255, 252, 200))
    return p.img.resize((1024, 1024), Image.LANCZOS)


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    img = paint()
    path = os.path.join(out, "entry.png")
    img.save(path, optimize=True)
    if os.path.getsize(path) > 1_048_576:  # gate: at most 1 MiB
        img.quantize(colors=256, method=Image.MEDIANCUT).save(
            path, optimize=True)
    print(path, img.size, os.path.getsize(path))


if __name__ == "__main__":
    main()
