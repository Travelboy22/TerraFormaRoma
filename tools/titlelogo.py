"""Builds the title screen logo (minecraft.png) and subtitle (edition.png).

Minecraft draws minecraft.png at a fixed 256x44 GUI pixels (top 44/64 of the texture), so the
logo can only grow taller: a narrower face stretched to the full width. edition.png is drawn
128x14 at 7 GUI px above the logo's bottom edge, so the logo text stays above row 150 of 256.
Usage: python tools/titlelogo.py <out_dir> [font.ttf] [squeeze]
"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

TEXT = "TERRA\u00b7FORMA\u00b7ROMA"
GOLD_TOP, GOLD_MID, GOLD_BOT = (238, 206, 128), (205, 160, 82), (150, 98, 40)
OUTLINE = (48, 26, 10)


def gradient(h):
    g = Image.new('RGBA', (1, h))
    for y in range(h):
        t = y / max(1, h - 1)
        a, b, u = (GOLD_TOP, GOLD_MID, t / 0.5) if t < 0.5 else (GOLD_MID, GOLD_BOT, (t - 0.5) / 0.5)
        g.putpixel((0, y), tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3)) + (255,))
    return g


def logo(font_path, top=50, bottom=160, width=1008, pad=12):
    # draw big, then resize to the target box
    f = ImageFont.truetype(font_path, 400)
    words = TEXT.split('\u00b7')
    cap = f.getbbox('T')
    cap_top, cap_h = cap[1], cap[3] - cap[1]
    dot, gap = int(cap_h * 0.13), int(cap_h * 0.12)
    widths = [f.getbbox(w)[2] - f.getbbox(w)[0] for w in words]
    total = sum(widths) + (len(words) - 1) * (2 * gap + dot)
    mask = Image.new('L', (total + 40, cap_h + 40))
    d = ImageDraw.Draw(mask); x = 20
    for i, w in enumerate(words):
        d.text((x - f.getbbox(w)[0], 20 - cap_top), w, font=f, fill=255)
        x += widths[i]
        if i < len(words) - 1:
            cy = 20 + cap_h // 2; cx = x + gap + dot // 2; r = dot * 0.72
            d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=255)  # interpunct
            x += 2 * gap + dot
    mask = mask.crop(mask.getbbox())
    inner_w, inner_h = width - 2 * pad, (bottom - top) - 2 * pad
    mask = mask.resize((inner_w, inner_h), Image.LANCZOS)
    W, H = 1024, 256
    m = Image.new('L', (W, H)); ox = (W - inner_w) // 2; oy = top + pad
    m.paste(mask, (ox, oy))
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    # outline: dilated mask
    ol = m.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1))
    out.paste(Image.new('RGBA', (W, H), OUTLINE + (255,)), (0, 0), ol)
    # drop shadow below the outline
    sh = ol.filter(ImageFilter.GaussianBlur(4)).point(lambda v: v * 0.6)
    base = Image.new('RGBA', (W, H), (0, 0, 0, 0)); base.paste(Image.new('RGBA', (W, H), (20, 10, 4, 255)), (0, 5), sh)
    base.alpha_composite(out); out = base
    # gold fill with gradient over the letter height
    fill = gradient(inner_h).resize((W, inner_h))
    fl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fl.paste(fill, (0, oy))
    out.paste(fl, (0, 0), m)
    return out


if __name__ == '__main__':
    out_dir = sys.argv[1]
    font = sys.argv[2] if len(sys.argv) > 2 else 'C:/Windows/Fonts/FELIXTI.TTF'
    logo(font).save(f'{out_dir}/minecraft.png')
