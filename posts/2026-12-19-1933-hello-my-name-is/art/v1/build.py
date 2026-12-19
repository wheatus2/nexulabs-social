#!/usr/bin/env python3
"""Builds art/slide-01..03.html. One 'HELLO my name is' sticker on chalk pink, drawn in SVG, seen from above
under one light from the top left. Run: python3 art/build.py"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from hand import write, strike

PINK, BLUE, PAPER, INK, SHADE = "#F4AFC6", "#1029B4", "#FCFBF6", "#16151A", "#7A1741"
W, H, R = 1000, 640, 40
BAND, FOOT = 262, 50

DEFS = f"""
<svg width="0" height="0" style="position:absolute"><defs>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".75 .6" numOctaves="3" seed="11"/><feColorMatrix values="0 0 0 0 .25  0 0 0 0 .2  0 0 0 0 .22  0 0 0 .7 -.25"/></filter>
<filter id="inkf" x="-3%" y="-10%" width="106%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".35" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.3" result="d"/><feGaussianBlur in="d" stdDeviation=".35"/></filter>
<filter id="b3" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="b12" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="12"/></filter>
<filter id="b44" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="44"/></filter>
<linearGradient id="lit" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#1b0612" stop-opacity=".13"/></linearGradient>
<linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".4" stop-color="#fff" stop-opacity="0"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient>
</defs></svg>
"""

BASE = f"""
<style>
.frame{{background:{PINK};color:{BLUE};font-family:Arch}}
.bg{{position:absolute;inset:0;background:radial-gradient(120% 90% at 18% 8%,#F9C3D5 0%,{PINK} 46%,#EC9CB8 100%)}}
.h{{position:absolute;left:72px;font:800 150px/.93 Arch;letter-spacing:-.035em;color:{BLUE}}}
.k{{position:absolute;left:76px;font:700 32px/1 Arch;letter-spacing:.01em;color:{BLUE}}}
.st{{position:absolute;transform-origin:50% 50%}}
.st svg{{display:block;overflow:visible}}
.st text{{font-family:Arch}}
.lgw .nx-logo{{height:100%;display:block}}
</style>
"""


def sticker(cx, cy, scale, rot, hand="", extra="", logo=False, hello_dy=0, printed=True):
    """The sticker, centred on (cx, cy) in frame px, `scale` px per unit / 1000 wide, turned `rot` degrees."""
    w, h = W * scale, H * scale
    a = math.radians(-rot)                       # shadows fall to the lower right of the frame whatever the turn
    def off(dx, dy):
        return dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
    s1, s2, s3 = off(34, 50), off(9, 13), off(2.2, 3.2)
    band = f"M0 {BAND}V{R}A{R} {R} 0 0 1 {R} 0H{W-R}A{R} {R} 0 0 1 {W} {R}V{BAND}Z"
    foot = f"M0 {H-FOOT}H{W}V{H-R}A{R} {R} 0 0 1 {W-R} {H}H{R}A{R} {R} 0 0 1 0 {H-R}Z"
    lg = ""
    pr = f'''<text x="{W/2}" y="{168+hello_dy}" text-anchor="middle" font-weight="800" font-size="176" letter-spacing="5" fill="{PAPER}">HELLO</text>
 <text x="{W/2}" y="{228+hello_dy}" text-anchor="middle" font-weight="700" font-size="50" letter-spacing=".5" fill="{PAPER}">my name is</text>''' if printed else ''
    if logo:
        lg = f'<div style="position:absolute;left:0;right:0;top:{(BAND+ (H-FOOT-BAND)/2)*scale:.1f}px;display:flex;justify-content:center;transform:translateY(-50%)"><span style="display:block;height:{LOGOH*scale:.1f}px" class="lgw"><!--logo:{INK},{BLUE}--></span></div>'
    return f"""
<div class="st" data-ui style="left:{cx-w/2:.1f}px;top:{cy-h/2:.1f}px;width:{w:.1f}px;height:{h:.1f}px;transform:rotate({rot}deg)">
<svg viewBox="0 0 {W} {H}" width="{w:.1f}" height="{h:.1f}">
 <g style="mix-blend-mode:multiply">
 <rect x="{s1[0]:.1f}" y="{s1[1]:.1f}" width="{W}" height="{H}" rx="{R}" fill="{SHADE}" opacity=".27" filter="url(#b44)"/>
 <rect x="{s2[0]:.1f}" y="{s2[1]:.1f}" width="{W}" height="{H}" rx="{R}" fill="{SHADE}" opacity=".3" filter="url(#b12)"/>
 <rect x="{s3[0]:.1f}" y="{s3[1]:.1f}" width="{W}" height="{H}" rx="{R}" fill="{SHADE}" opacity=".5" filter="url(#b3)"/>
 </g>
 <rect width="{W}" height="{H}" rx="{R}" fill="{PAPER}"/>
 <path d="{band}" fill="{BLUE}"/><path d="{foot}" fill="{BLUE}"/>
 {pr}
 <g fill="none" stroke="{INK}" stroke-linecap="round" filter="url(#inkf)" opacity=".97">{hand}</g>
 {extra}
 <rect width="{W}" height="{H}" rx="{R}" fill="url(#lit)"/>
 <rect width="{W}" height="{H}" rx="{R}" filter="url(#grain)" style="mix-blend-mode:multiply" opacity=".35" clip-path="inset(0 round {R}px)"/>
 <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="{R-1}" fill="none" stroke="url(#edge)" stroke-width="2"/>
</svg>{lg}</div>"""


NAMEW = 600          # how wide the written address is, in sticker units
NIB = 0.2
LOGOH = 104
def name(with_at=False, seed=7):
    """The address in marker. The @ is added later, in the room left in front of it."""
    _, wd = write("yourname.co.uk", 0, 0, 100, seed, nib=NIB)
    xh = 100 * NAMEW / wd
    x0 = (W - NAMEW) / 2 + 30
    y0 = 478
    out, _ = write("yourname.co.uk", x0, y0, xh, seed, nib=NIB)
    if with_at:
        at, aw = write("@", x0 - xh * 1.8, y0 + 3, xh * 0.98, 23, nib=NIB)
        out = at + out
    return out


def slide1():
    return BASE + DEFS + f"""<div class="bg"></div>
<div class="k" style="top:84px">Domains, email and hosting</div>
<div class="h" style="top:150px">First,<br>the name.</div>
{sticker(540, 985, 1.4, -6, name())}
<!--grain:0.05-->"""


def struck():
    return name(True) + strike(296, 206, 716, 214, 36, 5, nib=0.27, passes=2)


def slide2():
    return BASE + DEFS + f"""<div class="bg"></div>
{sticker(555, 470, 1.4, 5, struck())}
<div class="h" style="top:988px">Then<br>the email.</div>
<!--grain:0.05-->"""


def slide3():
    return BASE + DEFS + f"""<div class="bg"></div>
<div class="h" style="top:84px">We do both.<br>And hosting.</div>
<div class="k" style="top:412px;font-size:44px;font-weight:800">See what we build at nexulabs.co.uk</div>
{sticker(720, 1118, 0.84, 6, name(True), printed=False)}
{sticker(520, 812, 0.84, -5, logo=True)}
<!--grain:0.05-->"""


for i, f in enumerate((slide1, slide2, slide3), 1):
    (HERE / f"slide-{i:02d}.html").write_text(f())
print("built")
