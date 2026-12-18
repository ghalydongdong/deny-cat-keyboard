#!/usr/bin/env python3
"""Deny Everything: cat on keyboard, gibberish screen, innocent denial. 1024x1024 PNG via PIL."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
def font(size, bold=True, mono=False):
    names = (["DejaVuSansMono-Bold.ttf"] if mono else
             ["DejaVuSans-Bold.ttf"] if bold else ["DejaVuSans.ttf"])
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"):
        for n in names:
            try: return ImageFont.truetype(base + n, size)
            except OSError: pass
    return ImageFont.load_default()

def main():
    im = Image.new("RGB", (W, H), (16, 42, 54))
    d = ImageDraw.Draw(im)
    # wall glow
    for r in range(520, 0, -40):
        d.ellipse([512-r, 330-r, 512+r, 330+r], fill=(16+r//28, 42+r//16, 54+r//14))
    # monitor
    d.rounded_rectangle([112, 56, 912, 470], 28, fill=(24, 28, 34), outline=(90, 200, 220), width=8)
    d.rounded_rectangle([140, 84, 884, 442], 16, fill=(8, 24, 18))
    gib = ["asdfjkl; qwertyuiop", "zxcvbnm,,..;;''[[", "poiuytrewq lkjhgfds",
           ";;;;aaaa ssss dddd", "qazwsxedc rfvtgbyhn"]
    for i, line in enumerate(gib):
        d.text((168, 112 + i*64), line, font=font(44, mono=True), fill=(90, 255, 150))
    d.rectangle([462, 470, 562, 522], fill=(24, 28, 34))
    d.rectangle([392, 522, 632, 546], fill=(24, 28, 34))
    # keyboard slab (cat sits on it)
    d.rounded_rectangle([62, 806, 962, 982], 30, fill=(38, 44, 58), outline=(120, 140, 165), width=6)
    for row in range(3):
        for col in range(12):
            x, y = 92 + col*72, 832 + row*48
            fill = (220, 60, 60) if (row == 1 and col == 10) else (210, 220, 232)
            d.rounded_rectangle([x, y, x+56, y+34], 8, fill=fill)
    # cat body sitting on keyboard
    orange, dark, cream = (245, 150, 55), (190, 95, 25), (255, 230, 200)
    d.ellipse([272, 560, 752, 900], fill=orange)                 # body
    d.ellipse([392, 660, 632, 880], fill=cream)                  # belly
    d.polygon([(300, 430), (330, 250), (470, 370)], fill=orange) # ears
    d.polygon([(724, 430), (694, 250), (554, 370)], fill=orange)
    d.polygon([(332, 400), (348, 300), (432, 368)], fill=(255, 170, 180))
    d.polygon([(692, 400), (676, 300), (592, 368)], fill=(255, 170, 180))
    d.ellipse([282, 330, 742, 700], fill=orange)                 # head
    for x in (430, 512, 594):                                    # forehead stripes
        d.line([x, 352, x, 420], fill=dark, width=16)
    # wide innocent eyes looking sideways (away from screen)
    for cx in (420, 604):
        d.ellipse([cx-72, 452, cx+72, 596], fill=(255, 255, 255))
        d.ellipse([cx-58, 486, cx+6, 562], fill=(25, 25, 30))    # pupils left = denial
        d.ellipse([cx-46, 496, cx-24, 518], fill=(255, 255, 255))
    d.polygon([(488, 596), (536, 596), (512, 626)], fill=(230, 90, 110))  # nose
    d.arc([452, 600, 512, 656], 0, 180, fill=dark, width=8)      # mouth
    d.arc([512, 600, 572, 656], 0, 180, fill=dark, width=8)
    for dy in (-18, 6, 30):                                      # whiskers
        d.line([300, 600+dy, 150, 580+dy*2], fill=(255, 255, 255), width=7)
        d.line([724, 600+dy, 874, 580+dy*2], fill=(255, 255, 255), width=7)
    # paw planted on the red key + other paw raised in denial
    d.line([640, 740, 742, 868], fill=orange, width=74)
    d.ellipse([682, 836, 802, 926], fill=orange)
    for dx in (-32, 0, 32):
        d.line([742+dx, 878, 742+dx, 908], fill=dark, width=7)
    d.line([360, 720, 252, 612], fill=orange, width=70)
    d.ellipse([196, 548, 312, 664], fill=orange)
    for dx in (-30, 0, 30):
        d.line([254+dx, 576, 254+dx, 612], fill=dark, width=7)
    # tail curling over keyboard edge
    d.arc([700, 700, 980, 960], 300, 130, fill=orange, width=56)
    # speech bubble
    d.rounded_rectangle([596, 96, 986, 252], 42, fill=(255, 255, 255))
    d.polygon([(650, 240), (600, 330), (730, 246)], fill=(255, 255, 255))
    d.text((791, 174), "WASN'T\nME.", font=font(62), fill=(20, 20, 26), anchor="mm", align="center")
    out = Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, "PNG", optimize=True)

if __name__ == "__main__":
    main()
