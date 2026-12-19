#!/usr/bin/env python3
"""The print on the three stickers, as flat textures (3000 x 1920): art/.sticker-1.png (the web address in marker),
.sticker-2.png (the email address), .sticker-3.png (the Nexulabs wordmark). Run: python3 art/print.py"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(ROOT))
from hand import write
import studio

BLUE, PAPER, INK = "#1029B4", "#FCFBF6", "#16151A"
W, H = 1000, 640
BAND, FOOT = 262, 50
NIB = 0.2


def line(text, width, seed, y0=480):
    _, wd = write(text, 0, 0, 100, seed, nib=NIB)
    xh = 100 * width / wd
    out, _ = write(text, (W - width) / 2, y0, xh, seed, nib=NIB)
    return out


def page(hand="", logo=False):
    lg = ""
    if logo:
        lg = f'<div style="position:absolute;left:0;right:0;top:{BAND + (H - FOOT - BAND) / 2}px;display:flex;justify-content:center;transform:translateY(-50%)"><span style="display:block;height:104px" class="lgw"><!--logo:{INK},{BLUE}--></span></div>'
    return f"""<style>.lgw .nx-logo{{height:100%;display:block}} text{{font-family:Arch}}</style>
<div style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;background:{PAPER}">
<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="position:absolute;left:0;top:0">
 <rect width="{W}" height="{BAND}" fill="{BLUE}"/><rect y="{H-FOOT}" width="{W}" height="{FOOT}" fill="{BLUE}"/>
 <text x="{W/2}" y="168" text-anchor="middle" font-weight="800" font-size="176" letter-spacing="5" fill="{PAPER}">HELLO</text>
 <text x="{W/2}" y="228" text-anchor="middle" font-weight="700" font-size="50" letter-spacing=".5" fill="{PAPER}">my name is</text>
 <g fill="none" stroke="{INK}" stroke-linecap="round">{hand}</g>
</svg>{lg}</div>"""


def main():
    from playwright.sync_api import sync_playwright
    pages = {1: page(line("yourname.co.uk", 600, 7)), 2: page(line("hello@yourname.co.uk", 790, 31, 474)), 3: page(logo=True)}
    with sync_playwright() as p:
        b = studio.browser(p)
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=3)
        for k, body in pages.items():
            tmp = HERE / f".p{k}.html"
            tmp.write_text(studio.doc(f'<div class="frame" style="width:{W}px;height:{H}px">{studio.expand(body, HERE.parent)}</div>', H))
            pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
            pg.screenshot(path=str(HERE / f".sticker-{k}.png")); tmp.unlink()
        b.close()
    print("printed")


if __name__ == "__main__":
    main()
