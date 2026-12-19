#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif (PIL, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACC = (251, 146, 60)
BG, PANEL, LINE, TXT, MUT = (11,15,23), (22,32,47), (38,52,76), (232,237,245), (159,176,199)
TITLE = 'Italian Regional Pasta Atlas'
SUB = 'Regional shapes, their classic sauces and exact quantities.'
STATS = [('Dry pasta (g)', 400), ('Sauce (ml)', 480), ('Cook (min)', 7), ('Salt (g)', 40)]
N = 1966

def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"):
        p = base + name
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def motif(d, cx, cy, s, phase=0.0):
    # Pasta shape wall: eight framed tiles, one glyph per regional shape.
    cols = [ACC, (74,222,128), (250,204,21), (56,189,248),
            (232,121,249), (248,113,113), (245,217,168), (52,211,153)]
    for i in range(8):
        x = cx + (-138 + (i % 4) * 72) * s
        y = cy + (-84 + (i // 4) * 92) * s
        col = cols[i]
        d.rounded_rectangle([x, y, x+64*s, y+78*s], radius=11*s, fill=PANEL, outline=col, width=3)
        gx, gy = x+32*s, y+39*s
        wob = 2*math.sin(phase + i)
        if i == 0:      # orecchiette dome
            d.pieslice([gx-19*s, gy-16*s, gx+19*s, gy+16*s], 180, 360, fill=col)
            d.ellipse([gx-19*s, gy-4*s, gx+19*s, gy+5*s], fill=(154,52,18))
        elif i == 1:    # trofie twists
            for dx in (-13, 13):
                pts = [(gx+(dx+9*math.sin((yy)/9))*s, gy+yy*s) for yy in range(-24, 25, 4)]
                d.line(pts, fill=col, width=max(2, int(6*s)))
        elif i == 2:    # tagliatelle ribbons
            for dx in (-16, 0, 16):
                d.rounded_rectangle([gx+(dx-5)*s, gy-25*s, gx+(dx+5)*s, gy+25*s], radius=4*s, fill=col)
        elif i == 3:    # bucatini tube
            d.ellipse([gx-20*s, gy-20*s, gx+20*s, gy+20*s], outline=col, width=int(9*s))
            d.ellipse([gx-4*s, gy-4*s, gx+4*s, gy+4*s], fill=BG)
        elif i == 4:    # paccheri
            d.rounded_rectangle([gx-20*s, gy-17*s, gx+20*s, gy+17*s], radius=8*s, outline=col, width=int(8*s))
        elif i == 5:    # casarecce scrolls
            for dy in (-13, 13):
                d.polygon([(gx-21*s, gy+dy*s), (gx, gy+(dy-12)*s), (gx+21*s, gy+dy*s), (gx, gy+(dy+12)*s)], fill=col)
        elif i == 6:    # pici strands
            for dy in (-13, 13):
                pts = [(gx+xx*s, gy+(dy+7*math.sin(xx/13+wob))*s) for xx in range(-23, 24, 4)]
                d.line(pts, fill=col, width=max(2, int(8*s)))
        else:           # malloreddus shell
            d.pieslice([gx-21*s, gy-18*s, gx+21*s, gy+18*s], 180, 360, fill=col)
            for dx in (-11, 0, 11):
                d.line([gx+dx*s, gy-13*s, gx+dx*s, gy+2*s], fill=(6,95,70), width=max(2, int(3*s)))

def frame(wpx, hpx, phase=0.0, full=True):
    img = Image.new("RGB", (wpx, hpx), BG)
    d = ImageDraw.Draw(img)
    for i in range(160):
        d.line([(wpx-i*3, 0), (wpx, i*2)], fill=tuple(int(BG[c]+(ACC[c]-BG[c])*0.10*(1-i/160)) for c in range(3)))
    d.text((48, 40), f"ara{N}", font=font(30, True), fill=ACC)
    d.text((48, 82), TITLE, font=font(44 if full else 34, True), fill=TXT)
    d.text((48, 140 if full else 128), SUB[:74], font=font(21), fill=MUT)
    for i, lab in enumerate(("EN", "PT", "ES")):
        x = wpx-250+i*66
        d.rounded_rectangle([x, 44, x+56, 84], radius=20, fill=ACC if i == 0 else PANEL, outline=LINE)
        d.text((x+14, 54), lab, font=font(19, True), fill=BG if i == 0 else MUT)
    motif(d, wpx//2, int(hpx*0.52), 1.45 if full else 1.05, phase)
    if full:
        cw = (wpx-96-3*16)//4
        for i, (lab, val) in enumerate(STATS[:4]):
            x = 48+i*(cw+16); y = hpx-168
            d.rounded_rectangle([x, y, x+cw, y+118], radius=18, fill=PANEL, outline=LINE, width=2)
            d.text((x+20, y+18), str(val), font=font(38, True), fill=ACC)
            d.text((x+20, y+72), lab.upper()[:26], font=font(16, True), fill=MUT)
    return img

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1280, 800).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(800, 500, phase=i*0.45, full=False) for i in range(14)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=110, loop=0)
    print("assets ok")

if __name__ == "__main__":
    main()
