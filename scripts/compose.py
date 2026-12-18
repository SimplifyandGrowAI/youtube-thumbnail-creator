#!/usr/bin/env python3
"""Build a 1280x720 YouTube thumbnail from a background, a cutout and a headline.

Also makes a contact sheet and phone-size previews for review.

Compose one thumbnail:
  python3 compose.py compose --bg scene.png --cutout me-cutout.png \
      --text "Switch AI. Same brain." --highlight "brain." --side right --out t1.png

No background image? Leave out --bg for a plain dark background with a glow in your brand
colors, or add --light for a light one.

Make a contact sheet (two per row, each labeled with its file name):
  python3 compose.py sheet --out sheet.png t1.png t2.png t3.png

Make 320x180 phone-size previews next to each file (name-phone.png):
  python3 compose.py phone t1.png t2.png

Colors, font and default cutout come from brand.json next to SKILL.md (made by the setup),
or from the Phil's style preset if there is none. Needs Python 3 and Pillow
(pip install pillow). Works on macOS, Windows and Linux.
"""
import argparse
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1280, 720
HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.join(HERE, "..")


def hex_rgb(s):
    s = s.lstrip("#")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def load_brand():
    for p in (os.path.join(SKILL_DIR, "brand.json"),
              os.path.join(SKILL_DIR, "references", "styles", "phil-style.json")):
        if os.path.exists(p):
            with open(p) as f:
                return json.load(f)
    sys.exit("No brand.json found. Run the skill's setup first.")


BRAND = load_brand()
C = BRAND["colors"]
GOLD = hex_rgb(C["highlight_box"])
INK = hex_rgb(C["highlight_text"])
WHITE = hex_rgb(C.get("headline_on_dark", "#FFFFFF"))
DARK_TEXT = hex_rgb(C.get("headline_on_light", C["highlight_text"]))
DARK_BG = hex_rgb(C.get("dark_background", "#0E0E10"))
LIGHT_BG = hex_rgb(C.get("light_background", "#F5F2EA"))
GLOW = hex_rgb(C.get("glow", C["highlight_box"]))

# Fonts listed in brand.json first, then common heavy fonts on each platform.
FONT_CANDIDATES = [os.path.expanduser(p) for p in BRAND.get("fonts", {}).get("headline", {}).get("files", [])] + [
    os.path.expanduser("~/Library/Fonts/Inter-Black.ttf"),
    "/Library/Fonts/Inter-Black.ttf",
    "/System/Library/Fonts/Supplemental/Arial Black.ttf",
    os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts\Inter-Black.ttf"),
    r"C:\Windows\Fonts\Inter-Black.ttf",
    r"C:\Windows\Fonts\ariblk.ttf",
    os.path.expanduser("~/.local/share/fonts/Inter-Black.ttf"),
    "/usr/share/fonts/truetype/inter/Inter-Black.ttf",
    "/usr/share/fonts/opentype/inter/Inter-Black.otf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def find_font(path, size):
    for p in ([path] if path else []) + FONT_CANDIDATES:
        if p and os.path.exists(p):
            return ImageFont.truetype(p, size)
    sys.exit("No heavy font found. Install Inter Black (free from Google Fonts) or pass --font /path/to/font.ttf")


def cover(img, w, h):
    """Scale and center-crop img to exactly w x h."""
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x, y = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((x, y, x + w, y + h))


def plain_background(light, side):
    """A flat brand-colored background, with a soft glow behind the face on dark."""
    bg = Image.new("RGBA", (W, H), LIGHT_BG if light else DARK_BG)
    if not light:
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gx = {"right": int(W * 0.72), "left": int(W * 0.28)}.get(side, W // 2)
        r = int(H * 0.55)
        ImageDraw.Draw(glow).ellipse((gx - r, H // 2 - r, gx + r, H // 2 + r), fill=GLOW + (150,))
        bg.alpha_composite(glow.filter(ImageFilter.GaussianBlur(120)))
    return bg


def wrap(words, font, draw, max_w):
    lines, cur = [], []
    for w in words:
        test = " ".join(cur + [w])
        if cur and draw.textlength(test, font=font) > max_w:
            lines.append(cur)
            cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(cur)
    return lines


def compose(a):
    if a.bg:
        canvas = cover(Image.open(a.bg).convert("RGB"), W, H).convert("RGBA")
    else:
        canvas = plain_background(a.light, a.side)
    color = a.color or (DARK_TEXT if a.light and not a.bg else WHITE)

    cutout = a.cutout or os.path.expanduser(BRAND.get("default_cutout") or "")
    if cutout and os.path.exists(cutout):
        cut = Image.open(cutout).convert("RGBA")
        bbox = cut.getchannel("A").getbbox()
        if bbox:
            cut = cut.crop(bbox)
        target_h = int(H * a.face_height)
        cut = cut.resize((round(cut.width * target_h / cut.height), target_h), Image.LANCZOS)
        if a.side == "right":
            x = W - cut.width + int(cut.width * 0.06)
        elif a.side == "left":
            x = -int(cut.width * 0.06)
        else:
            x = (W - cut.width) // 2
        y = H - cut.height
        shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        shadow.paste((0, 0, 0, 150), (x + 10, y + 20), cut.getchannel("A"))
        canvas.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(24)))
        canvas.alpha_composite(cut, (x, y))
    elif a.cutout:
        sys.exit(f"Cutout not found: {a.cutout}")

    if a.text:
        draw = ImageDraw.Draw(canvas)
        font = find_font(a.font, a.size)
        max_w = int(W * a.text_width)
        lines = wrap(a.text.split(), font, draw, max_w)
        x0 = 56 if a.side != "left" else W - max_w - 56
        y = 44
        lh = int(a.size * 1.08)
        hl = (a.highlight or "").lower()
        glow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        shade = (0, 0, 0, 170) if sum(color) > 380 else (255, 255, 255, 120)
        ops = []
        for line in lines:
            x = x0
            for word in line:
                ww = draw.textlength(word, font=font)
                if hl and word.lower() == hl:
                    pad = int(a.size * 0.16)
                    l, t, r, b = draw.textbbox((x, y), word, font=font)
                    ops.append(("box", (l - pad, t - pad // 2, r + pad, b + pad // 2), None))
                    ops.append(("text", (x, y), word, INK))
                else:
                    ops.append(("text", (x, y), word, color))
                    gd.text((x, y), word, font=font, fill=shade)
                x += ww + draw.textlength(" ", font=font) + (int(a.size * 0.16) if hl and word.lower() == hl else 0)
            y += lh
        canvas.alpha_composite(glow.filter(ImageFilter.GaussianBlur(14)))
        draw = ImageDraw.Draw(canvas)
        for op in ops:
            if op[0] == "box":
                draw.rounded_rectangle(op[1], radius=int(a.size * 0.18), fill=GOLD)
            else:
                draw.text(op[1], op[2], font=font, fill=op[3])

    canvas.convert("RGB").save(a.out, quality=95)
    print(a.out)


def sheet(a):
    ims = [Image.open(p).convert("RGB") for p in a.files]
    tw, th, pad, cols = 640, 360, 24, 2
    rows = (len(ims) + cols - 1) // cols
    out = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * (th + 40) + (rows + 1) * pad), (34, 34, 34))
    d = ImageDraw.Draw(out)
    f = find_font(None, 20)
    for i, (im, p) in enumerate(zip(ims, a.files)):
        r, c = divmod(i, cols)
        x, y = pad + c * (tw + pad), pad + r * (th + 40 + pad)
        out.paste(cover(im, tw, th), (x, y))
        d.text((x, y + th + 8), os.path.basename(p), font=f, fill=(220, 220, 220))
    out.save(a.out)
    print(a.out)


def phone(a):
    for p in a.files:
        root, _ = os.path.splitext(p)
        Image.open(p).convert("RGB").resize((320, 180), Image.LANCZOS).save(root + "-phone.png")
        print(root + "-phone.png")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("compose")
    c.add_argument("--bg", help="background image; leave out for a plain brand background")
    c.add_argument("--light", action="store_true", help="light plain background (only without --bg)")
    c.add_argument("--cutout", help="transparent PNG of the person; defaults to default_cutout in brand.json")
    c.add_argument("--text", default="")
    c.add_argument("--highlight")
    c.add_argument("--side", choices=["left", "right", "center"], default="right")
    c.add_argument("--face-height", type=float, default=0.92, help="cutout height as a share of 720")
    c.add_argument("--size", type=int, default=112, help="headline font size in px")
    c.add_argument("--text-width", type=float, default=0.58, help="headline width as a share of 1280")
    c.add_argument("--color", type=hex_rgb, help="headline color as hex; default from brand.json")
    c.add_argument("--font")
    c.add_argument("--out", required=True)
    s = sub.add_parser("sheet")
    s.add_argument("--out", required=True)
    s.add_argument("files", nargs="+")
    p = sub.add_parser("phone")
    p.add_argument("files", nargs="+")
    a = ap.parse_args()
    {"compose": compose, "sheet": sheet, "phone": phone}[a.cmd](a)


if __name__ == "__main__":
    main()
