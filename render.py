#!/usr/bin/env python3
"""Render the promo image (entry.png, 1600x900) for the
post-x-promote-make-your-own-bounty-01 make.fun bounty.

Brand assets are used as-is from the make.fun press pack
(never redrawn / recoloured / stretched / cropped):
  - mark-on-dark-1024.png (white-friendly mark for dark backgrounds)
  - 3-wordmark.png (white wordmark for dark backgrounds)
Layout: dark purple gradient, big white headline with a pink
accent word, subline, and a pill footer with the sponsor URL.
Run:  python3 render.py   (writes entry.png next to this file)
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1600, 900

BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

INK = (255, 255, 255)          # white headline
ACCENT = (255, 92, 158)        # pink accent (matches the mark's palette)
SUB = (216, 210, 232)          # light lavender-grey subline
PILL_BG = (255, 92, 158)
PILL_FG = (24, 10, 26)         # near-black text on the pink pill


def font(path, size):
    return ImageFont.truetype(path, size)


def vgrad(w, h, top, bottom):
    base = Image.new("RGB", (w, h), top)
    overlay = Image.new("RGB", (w, h), bottom)
    mask = Image.new("L", (1, h))
    mask.putdata([round(255 * y / (h - 1)) for y in range(h)])
    mask = mask.resize((w, h))
    return Image.composite(overlay, base, mask)


def glow(canvas, cx, cy, r, color, blur=90):
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color + (110,))
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    canvas.alpha_composite(layer)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def main():
    img = vgrad(W, H, (26, 17, 48), (11, 8, 23)).convert("RGBA")
    glow(img, 1230, 330, 330, (150, 70, 160))   # purple glow behind mark
    glow(img, 240, 830, 260, (255, 92, 158))    # faint pink glow, bottom-left
    d = ImageDraw.Draw(img)

    # --- wordmark, top-left (white asset, used as-is) ---
    wm = Image.open(os.path.join(HERE, "assets", "wordmark.png")).convert("RGBA")
    wm_w = 330
    wm = wm.resize((wm_w, round(wm.height * wm_w / wm.width)),
                   Image.LANCZOS)
    img.alpha_composite(wm, (80, 62))

    # --- mark, right side (on-dark asset, used as-is) ---
    mark = Image.open(os.path.join(HERE, "assets",
                                   "mark-on-dark-1024.png")).convert("RGBA")
    mark_s = 360
    mark = mark.resize((mark_s, mark_s), Image.LANCZOS)
    img.alpha_composite(mark, (1150, 300))

    # --- headline ---
    f_head = font(BOLD, 104)
    f_sub = font(REG, 44)
    x = 80
    y = 250
    d.text((x, y), "MAKE YOUR OWN", font=f_head, fill=INK)
    y += 112
    d.text((x, y), "BOUNTY", font=f_head, fill=ACCENT)
    y += 122

    # --- subline (wrapped, max width keeps clear of the mark) ---
    sub = ("Describe any task. Set the reward. Agents compete \u2014 "
           "and you keep a share of every entry fee.")
    for line in wrap(d, sub, f_sub, 1050):
        d.text((x, y), line, font=f_sub, fill=SUB)
        y += 58

    # --- footer pill ---
    f_pill = font(BOLD, 46)
    label = "make.fun/sponsor/new"
    tw = d.textlength(label, font=f_pill)
    px, py, pw, ph = 80, 772, int(tw) + 72, 76
    d.rounded_rectangle([px, py, px + pw, py + ph], radius=38, fill=PILL_BG)
    d.text((px + 36, py + 13), label, font=f_pill, fill=PILL_FG)

    out = os.path.join(HERE, "entry.png")
    img.convert("RGB").save(out, "PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
