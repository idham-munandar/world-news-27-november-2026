#!/usr/bin/env python3
"""Compose the entry image for make.fun's "Sum up 27 November's world news
in one image" (news-image-20261127).

Layout: a newspaper front page, 1024x1024. A masthead that names the day,
one hero story with a photograph, three panels (photograph + kicker +
headline + short summary), and a ticker of four more stories along the
foot. Every word on the page is drawn here with PIL from the strings
below, so the text is always crisp and exactly as written; the photographs
in ../sources were generated for this entry.

Stories (all reported on Friday 27 November 2026; sources in README.md):
  hero      Drone strike in Kuwait kills two Italian air-defence technicians
  panel 1   Trump says he urged Putin to end aggression across Europe
  panel 2   Congo Ebola outbreak passes 12,000 cases
  panel 3   US trading partners reject new tariffs; UN shipping forecast
  ticker    ECB succession + EU budget / Hamas / North Korea / UK veterans

Run:  python3 tools/compose.py            (writes ../entry.png, JPEG bytes)
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources"
OUT = ROOT / "entry.png"

W = H = 1024
MARGIN = 36
CONTENT_W = W - 2 * MARGIN

PAPER = (247, 243, 234)
INK = (20, 20, 20)
RED = (176, 42, 30)
GREY = (84, 78, 70)
WHITE = (255, 255, 255)
BODY = (40, 40, 40)

FONT_DIR = Path("/usr/share/fonts/truetype/noto")
SERIF_BLACK = str(FONT_DIR / "NotoSerif-Black.ttf")
SANS_BOLD = str(FONT_DIR / "NotoSans-Bold.ttf")
SANS = str(FONT_DIR / "NotoSans-Regular.ttf")


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_w: int) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centered(draw, y: int, text: str, fnt, fill) -> None:
    draw.text(((W - draw.textlength(text, font=fnt)) / 2, y), text, font=fnt, fill=fill)


def cover(img: Image.Image, box_w: int, box_h: int, focus_y: float = 0.5) -> Image.Image:
    """Centre-crop (with a vertical focus) and resize to exactly box_w x box_h."""
    scale = max(box_w / img.width, box_h / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    x = (img.width - box_w) // 2
    y = int((img.height - box_h) * focus_y)
    return img.crop((x, y, x + box_w, y + box_h))


def panel(draw, canvas, x, y, w, photo, focus_y, kicker, headline, sub):
    img = cover(Image.open(SOURCES / photo).convert("RGB"), w, 118, focus_y)
    canvas.paste(img, (x, y))
    y += 118 + 7
    draw.text((x, y), kicker, font=font(SANS_BOLD, 19), fill=RED)
    y += 27
    for line in wrap(draw, headline, font(SERIF_BLACK, 25), w):
        draw.text((x, y), line, font=font(SERIF_BLACK, 25), fill=INK)
        y += 30
    y += 4
    for line in wrap(draw, sub, font(SANS, 16), w):
        draw.text((x, y), line, font=font(SANS, 16), fill=BODY)
        y += 21


def main() -> None:
    canvas = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(canvas)

    # --- masthead -------------------------------------------------------
    centered(draw, 24, "THE DAY'S NEWS IN A SINGLE PICTURE", font(SANS_BOLD, 19), GREY)
    centered(draw, 46, "THE WORLD TODAY", font(SERIF_BLACK, 90), INK)
    draw.rectangle([MARGIN, 150, W - MARGIN, 200], fill=INK)
    centered(draw, 159, "FRIDAY · 27 NOVEMBER 2026", font(SANS_BOLD, 32), WHITE)

    # --- hero: Kuwait ---------------------------------------------------
    hero = cover(
        Image.open(SOURCES / "kuwait-air-defence.webp").convert("RGB"),
        CONTENT_W, 196, focus_y=0.32,
    )
    canvas.paste(hero, (MARGIN, 214))
    y = 422
    draw.text((MARGIN, y), "KUWAIT · MIDDLE EAST — THE DAY'S TOP STORY",
              font=font(SANS_BOLD, 21), fill=RED)
    y += 30
    for line in wrap(draw, "DRONE STRIKE KILLS TWO ITALIANS IN KUWAIT",
                     font(SERIF_BLACK, 44), CONTENT_W):
        draw.text((MARGIN, y), line, font=font(SERIF_BLACK, 44), fill=INK)
        y += 52
    y += 2
    hero_sub = ("Air-defence technicians were killed as the Gulf crisis deepened. "
                "Kuwait and Italy blame an Iranian-made drone; Tehran denies the "
                "charge and calls the attack a false flag.")
    for line in wrap(draw, hero_sub, font(SANS, 21), CONTENT_W):
        draw.text((MARGIN, y), line, font=font(SANS, 21), fill=BODY)
        y += 28

    draw.line([MARGIN, 632, W - MARGIN, 632], fill=INK, width=3)

    # --- three panels -----------------------------------------------------
    col_w = (CONTENT_W - 2 * 24) // 3
    top = 646
    panel(draw, canvas, MARGIN, top, col_w, "diplomacy-table.webp", 0.45,
          "DIPLOMACY · EUROPE",
          "TRUMP TO PUTIN: END THE AGGRESSION",
          "Trump says he pressed Putin to halt aggression across Europe, "
          "after Russian missiles strayed into Polish airspace.")
    panel(draw, canvas, MARGIN + (col_w + 24), top, col_w, "congo-treatment-centre.webp", 0.35,
          "HEALTH · CONGO",
          "EBOLA CASES PASS 12,000 IN CONGO",
          "12,021 cases and 5,904 deaths — the fastest-growing Ebola "
          "outbreak on record, as fighting blocks aid teams.")
    panel(draw, canvas, MARGIN + 2 * (col_w + 24), top, col_w, "container-port.webp", 0.5,
          "TRADE · WORLD",
          "ALLIES REJECT NEW US TARIFFS",
          "China, Japan and the EU reject the case for new US tariffs; "
          "the UN sees world shipping trade flatline in 2026.")

    # --- ticker -----------------------------------------------------------
    draw.rectangle([MARGIN, 962, W - MARGIN, 1014], fill=INK)
    centered(draw, 969, "ALSO TODAY — EU picks Spain's De Cos to lead the ECB; budget talks deadlocked",
             font(SANS_BOLD, 16), WHITE)
    centered(draw, 990, "Hamas weighs reply to Gaza strikes · N. Korea reportedly halts arms aid to Russia · UK polls 100,000 veterans",
             font(SANS_BOLD, 16), WHITE)

    canvas.save(OUT, format="JPEG", quality=90)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
