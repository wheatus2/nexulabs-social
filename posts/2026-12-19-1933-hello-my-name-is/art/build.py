#!/usr/bin/env python3
"""Builds art/slide-01..03.html: the rendered picture (art/scene.py) with the type set over the table.
Run: python3 art/build.py"""
from pathlib import Path
HERE = Path(__file__).resolve().parent
BLUE = "#2233B4"
BASE = f"""
<style>
.frame{{background:#F7ABC6;color:{BLUE};font-family:Arch}}
.pic{{position:absolute;inset:0;width:1080px;height:1350px}}
.h{{position:absolute;left:72px;top:84px;font:800 150px/.93 Arch;letter-spacing:-.03em;word-spacing:.06em;color:{BLUE}}}
.k{{position:absolute;left:75px;font:700 32px/1 Arch;letter-spacing:.01em;color:{BLUE}}}
</style>
"""
def slide(n, body):
    return BASE + f'<img class="pic" src="{{{{post}}}}/art/render-{n:02d}.jpg">' + body + "<!--grain:0.04-->"

S = {
 1: '<div class="h">First,<br>the name.</div>',
 2: '<div class="h">Then<br>the email.</div>',
 3: '<div class="h">We do both.<br>And hosting.</div><div class="k" style="top:426px;font-size:44px;font-weight:800">See what we build at nexulabs.co.uk</div>',
}
for n, b in S.items():
    (HERE / f"slide-{n:02d}.html").write_text(slide(n, b))
print("built")
