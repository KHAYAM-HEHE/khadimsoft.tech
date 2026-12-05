#!/usr/bin/env python3
"""Render PNG icons and the social share image from the logo geometry.

    python src/make_icons.py      (needs Pillow and numpy)
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = Path(__file__).resolve().parent.parent / "assets"
STOPS = [(0, (94, 234, 212)), (.55, (56, 189, 248)), (1, (129, 140, 248))]
BG = (11, 14, 20)
WHITE = (237, 240, 245)


def gradient(size, p0, p1):
    """Linear gradient image (RGB) from p0 to p1, given in pixel coordinates."""
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    t = ((xx - p0[0]) * dx + (yy - p0[1]) * dy) / (dx * dx + dy * dy)
    t = np.clip(t, 0, 1)
    out = np.zeros((size, size, 3), np.float32)
    for (t0, c0), (t1, c1) in zip(STOPS, STOPS[1:]):
        m = (t >= t0) & (t <= t1)
        f = ((t - t0) / (t1 - t0))[m][:, None]
        out[m] = np.array(c0) * (1 - f) + np.array(c1) * f
    return Image.fromarray(out.astype(np.uint8), "RGB")


def mark(size, tile=True):
    """Draw the logo mark at `size` px (supersampled)."""
    S = size * 4
    k = S / 40
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    scale, off = (0.8, 4) if tile else (1.0, 0)
    u = lambda v: (v * scale + off) * k  # noqa: E731
    if tile:
        d.rounded_rectangle([0, 0, S - 1, S - 1], radius=10 * k, fill=BG + (255,))
    d.rounded_rectangle([u(6), u(6), u(12.5), u(34)], radius=3.25 * scale * k, fill=WHITE + (255,))
    mask = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(mask)
    w = 6.5 * scale * k
    pts = [(u(32.5), u(7.5)), (u(18.5), u(20)), (u(32.5), u(32.5))]
    md.line(pts, fill=255, width=int(w), joint="curve")
    for x, y in (pts[0], pts[2]):
        md.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=255)
    r = 3.4 * scale * k
    md.ellipse([u(31) - r, u(20) - r, u(31) + r, u(20) + r], fill=255)
    grad = gradient(S, (u(14), u(6)), (u(36), u(34)))
    img.paste(grad, (0, 0), mask)
    return img.resize((size, size), Image.LANCZOS)


def font(names, size):
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            continue
    return ImageFont.load_default()


def og_image():
    W, H = 1200, 627
    base = Image.new("RGB", (W, H), (7, 9, 13))
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([700, -320, 1400, 380], fill=(30, 110, 110))
    gd.ellipse([-260, 330, 420, 900], fill=(50, 50, 120))
    glow = glow.filter(ImageFilter.GaussianBlur(140))
    base = Image.blend(base, glow, 0.55)
    d = ImageDraw.Draw(base)
    for x in range(0, W, 48):
        d.line([(x, 0), (x, H)], fill=(16, 19, 25))
    for y in range(0, H, 48):
        d.line([(0, y), (W, y)], fill=(16, 19, 25))
    m = mark(140, tile=False)
    base.paste(m, (84, 96), m)
    bold = font(["C:/Windows/Fonts/segoeuib.ttf", "DejaVuSans-Bold.ttf"], 96)
    reg = font(["C:/Windows/Fonts/segoeui.ttf", "DejaVuSans.ttf"], 34)
    semi = font(["C:/Windows/Fonts/seguisb.ttf", "C:/Windows/Fonts/segoeuib.ttf", "DejaVuSans-Bold.ttf"], 30)
    d.text((90, 270), "Khadim", font=bold, fill=WHITE)
    wk = d.textlength("Khadim", font=bold)
    d.text((90 + wk, 270), "Soft", font=font(["C:/Windows/Fonts/segoeui.ttf", "DejaVuSans.ttf"], 96), fill=(152, 161, 176))
    d.text((92, 392), "AI systems · App & web development · AI ads & video", font=reg, fill=(152, 161, 176))
    gw = int(d.textlength("khadimsoft.tech", font=semi)) + 4
    txt = Image.new("L", (gw, 44), 0)
    ImageDraw.Draw(txt).text((0, 0), "khadimsoft.tech", font=semi, fill=255)
    g = gradient(max(gw, 44), (0, 0), (gw, 0)).crop((0, 0, gw, 44))
    base.paste(g, (92, 520), txt)
    base.save(OUT / "og-image.png", optimize=True)


def main():
    for size, name in [(180, "apple-touch-icon.png"), (192, "icon-192.png"), (512, "icon-512.png"), (32, "favicon-32.png")]:
        mark(size).save(OUT / name, optimize=True)
    mark(1024, tile=False).save(OUT / "logo-1024.png", optimize=True)
    og_image()
    print("icons + og-image written to", OUT)


if __name__ == "__main__":
    main()
