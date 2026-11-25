"""Deterministic 1080x1350 spotlight graphic for @crisxai5.

Built with Pillow only. No network images, no downloaded assets — every
pixel is drawn here: dark background, geometric accents, large readable
headline rendered with a real font at large sizes.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
OUT = "graphic.png"

BG = (11, 15, 26)          # deep navy-black
PANEL = (18, 26, 46)       # slightly lighter panel
ACCENT = (0, 210, 180)     # teal
ACCENT2 = (124, 92, 255)   # violet
WHITE = (245, 247, 250)
MUTED = (168, 178, 198)
GOLD = (255, 196, 66)

BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # --- geometric accents: diagonal bands top-right, ring bottom-left ---
    d.polygon([(700, 0), (1080, 0), (1080, 320), (980, 0)], fill=(16, 24, 44))
    d.polygon([(820, 0), (1080, 0), (1080, 210), (1010, 0)], fill=ACCENT2)
    d.polygon([(0, 1350), (0, 1080), (330, 1350)], fill=(16, 24, 44))
    for r, col, wd in ((150, ACCENT, 6), (210, ACCENT2, 4)):
        d.ellipse([60 - r, 1350 - r, 60 + r, 1350 + r], outline=col, width=wd)
    # small dot grid accent, upper left
    for gx in range(90, 300, 42):
        for gy in range(120, 240, 42):
            d.ellipse([gx, gy, gx + 8, gy + 8], fill=(38, 52, 84))

    # --- eyebrow label ---
    f_eyebrow = font(BOLD, 44)
    d.text((90, 300), "SPOTLIGHT  ·  ON X", font=f_eyebrow, fill=ACCENT)

    # --- headline ---
    y = 380
    f_big = font(BOLD, 150)
    d.text((90, y), "@crisxai5", font=f_big, fill=WHITE)
    y += 190
    f_head = font(BOLD, 96)
    for line in ("AI & CRYPTO", "EXPERT"):
        d.text((90, y), line, font=f_head, fill=WHITE)
        y += 118
    # accent underline under headline
    d.rectangle([90, y + 18, 420, y + 30], fill=ACCENT)

    # --- supporting line ---
    y += 90
    f_body = font(REG, 52)
    body = ("Practical insights on AI agents, Web3 tooling and "
            "on-chain automation — no noise, just signal.")
    for line in wrap(d, body, f_body, W - 180):
        d.text((90, y), line, font=f_body, fill=MUTED)
        y += 62

    # --- three tag chips ---
    y += 30
    f_chip = font(BOLD, 40)
    chips = ["AI AGENTS", "WEB3 TOOLING", "ON-CHAIN"]
    x = 90
    for chip in chips:
        tw = d.textlength(chip, font=f_chip)
        d.rounded_rectangle([x, y, x + tw + 56, y + 78], radius=39,
                            outline=ACCENT, width=4)
        d.text((x + 28, y + 16), chip, font=f_chip, fill=ACCENT)
        x += tw + 56 + 24

    # --- footer ---
    f_foot = font(BOLD, 46)
    d.text((90, H - 150), "ONE ACCOUNT. ALL SIGNAL.", font=f_foot, fill=GOLD)
    d.rectangle([90, H - 96, 990, H - 92], fill=(38, 52, 84))

    img.save(OUT)
    print(f"Saved {OUT} {W}x{H}")


if __name__ == "__main__":
    main()
