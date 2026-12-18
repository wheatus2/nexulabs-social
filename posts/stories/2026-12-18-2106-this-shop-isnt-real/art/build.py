#!/usr/bin/env python3
"""Builds art/slide-01..03.html for the 'This shop isn't real' Story.
Concept branding for a made-up gelato shop (Cullerby Gelato). Everything is drawn in SVG: paper tub lids
seen from above under one light from the top left, and a stamp card. Run: python3 art/build.py"""
import math
from pathlib import Path
HERE = Path(__file__).resolve().parent

CHOC, PIST, CREAM, RASP, INK = "#2A1811", "#C4DE98", "#F5EEDC", "#C2254F", "#2A1811"
PINK = "#EFB3C2"

DEFS = """
<svg width="0" height="0" style="position:absolute"><defs>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".8 .6" numOctaves="3" seed="11"/><feColorMatrix values="0 0 0 0 .22  0 0 0 0 .16  0 0 0 0 .1  0 0 0 .8 -.26"/></filter>
<filter id="fibre" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .22" numOctaves="2" seed="5"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 -.2"/></filter>
<filter id="ink" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.6"/></filter>
<filter id="stamp" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".07" numOctaves="3" seed="8" result="n"/><feColorMatrix in="n" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -3.2 2.25" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in" result="s"/><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="1" seed="2" result="f"/><feDisplacementMap in="s" in2="f" scale="3"/></filter>
<filter id="b8"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="b16"><feGaussianBlur stdDeviation="16"/></filter>
<filter id="b60" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
<linearGradient id="rimL" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".34"/></linearGradient>
<linearGradient id="stepL" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".42"/><stop offset=".5" stop-color="#000" stop-opacity=".05"/><stop offset=".6" stop-color="#fff" stop-opacity=".1"/><stop offset="1" stop-color="#fff" stop-opacity=".6"/></linearGradient>
<radialGradient id="faceL" cx=".3" cy=".24" r=".95"><stop offset="0" stop-color="#fff" stop-opacity=".2"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".16"/></radialGradient>
</defs></svg>
"""

_n = [0]
def lid(cx, cy, R, colour, rot, body, lift=1.0, blend="multiply", step=1.0):
    """A paper tub lid seen from above. body(R) returns the printed SVG, drawn about (0,0), unrotated."""
    _n[0] += 1; k = _n[0]
    rim = R * .062
    ri = R - rim
    s = lift
    ticks = 2 * math.pi * (R - rim / 2) / 150
    return f"""
<g transform="translate({cx} {cy})">
 <circle cx="{70*s}" cy="{96*s}" r="{R*.985}" fill="#0D0603" opacity=".62" filter="url(#b60)"/>
 <circle cx="{16*s}" cy="{22*s}" r="{R}" fill="#0D0603" opacity=".6" filter="url(#b16)"/>
 <circle cx="{5*s}" cy="{7*s}" r="{R}" fill="#0D0603" opacity=".55" filter="url(#b8)"/>
 <clipPath id="c{k}"><circle r="{R}"/></clipPath><clipPath id="ci{k}"><circle r="{ri}"/></clipPath>
 <circle r="{R}" fill="{colour}"/>
 <g clip-path="url(#ci{k})">
  <circle r="{ri}" fill="none" stroke="#1a0d06" stroke-opacity=".5" stroke-width="{rim*1.3}" transform="translate({rim*.5} {rim*.62})" filter="url(#b16)"/>
  <circle r="{ri}" fill="none" stroke="#1a0d06" stroke-opacity=".38" stroke-width="{rim*.34}" transform="translate({rim*.12} {rim*.15})" filter="url(#b8)" opacity=".8"/>
  <g transform="rotate({rot})" style="mix-blend-mode:{blend}">{body(R)}</g>
 </g>
 <circle r="{R}" fill="url(#faceL)"/>
 <circle r="{R-rim/2}" fill="none" stroke="url(#rimL)" stroke-width="{rim}"/>
 <circle r="{R-rim/2}" fill="none" stroke="#000" stroke-opacity=".07" stroke-width="{rim*.8}" stroke-dasharray="{ticks*.5} {ticks*.5}"/>
 <circle r="{ri}" fill="none" stroke="url(#stepL)" stroke-opacity="{step}" stroke-width="{max(3, R*.007)}"/>
 <circle r="{R-1.2}" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="2"/>
 <rect x="{-R}" y="{-R}" width="{2*R}" height="{2*R}" clip-path="url(#c{k})" filter="url(#grain)" style="mix-blend-mode:multiply" opacity=".5"/>
</g>"""

def wave(w, y, sw, colour=RASP, n=5):
    seg = w / n; d = f"M{-w/2} {y}"
    for i in range(n):
        x0 = -w / 2 + i * seg
        d += f" Q{x0+seg/4} {y-seg*.2} {x0+seg/2} {y} T{x0+seg} {y}"
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{sw}" stroke-linecap="round"/>'

def arc_text(R, txt, size, spacing, ink, r=.74):
    """Lettering on the top arc of the lid, centred, so no word is cut when the lid runs off the frame."""
    _n[0] += 1; k = _n[0]; rt = R * r
    return (f'<path id="p{k}" d="M{-rt} 0 A{rt} {rt} 0 0 1 {rt} 0" fill="none"/>'
            f'<text font-family="Arch" font-weight="700" font-size="{R*size}" letter-spacing="{R*spacing}" fill="{ink}" text-anchor="middle">'
            f'<textPath href="#p{k}" startOffset="50%">{txt}</textPath></text>')

def brand(flavour, ink=INK, wavec=RASP, up=0.0, fs=.29, name="Cullerby", arc="TYNEMOUTH SEAFRONT", fl=.41):
    def body(R, fs=fs):
        fs = R * fs
        o = -up * R
        out = arc_text(R, arc, .07, .02, ink)
        out += f'<text x="0" y="{o+R*.07}" text-anchor="middle" font-family="Fraun" font-style="italic" font-weight="600" font-size="{fs}" letter-spacing="{-fs*.02}" fill="{ink}">{name}</text>'
        out += wave(R * .8, o + R * .2, R * .028, wavec)
        out += f'<text x="0" y="{o+R*fl}" text-anchor="middle" font-family="Arch" font-weight="700" font-size="{R*.088}" letter-spacing="{R*.02}" fill="{ink}">{flavour.upper()}</text>'
        return out
    return body

LOGO = (HERE.parent.parent.parent.parent / "brand" / "nexulabs-logo-white.svg").read_text()
def ours(R):
    w = R * 1.05; h = w * 722 / 4021
    logo = LOGO.replace('fill="#FFFFFF"', f'fill="{INK}"').replace('fill="#667DFF"', f'fill="{RASP}"')
    logo = logo.replace('width="402.1" height="72.2"', f'x="{-w/2}" y="{-h/2 + R*.02}" width="{w}" height="{h}"')
    return arc_text(R, "NORTH EAST ENGLAND", .07, .02, INK) + logo

def spoon(x, y, rot, L=430, colour=RASP):
    """A flat gelato paddle, seen from above."""
    w = L * .2
    d = (f"M0 {-L/2} C{w*.62} {-L/2} {w*.6} {-L*.2} {w*.26} {-L*.06} L{w*.2} {L/2-w*.2} "
         f"Q{w*.2} {L/2} 0 {L/2} Q{-w*.2} {L/2} {-w*.2} {L/2-w*.2} L{-w*.26} {-L*.06} C{-w*.6} {-L*.2} {-w*.62} {-L/2} 0 {-L/2}Z")
    return f"""<g transform="translate({x} {y}) rotate({rot})">
 <path d="{d}" fill="#0D0603" opacity=".55" filter="url(#b16)" transform="rotate({-rot}) translate(18 26) rotate({rot})"/>
 <path d="{d}" fill="#0D0603" opacity=".6" filter="url(#b8)" transform="rotate({-rot}) translate(5 7) rotate({rot})"/>
 <path d="{d}" fill="{colour}"/>
 <path d="{d}" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="3" transform="rotate({-rot}) translate(1.5 2) rotate({rot})" clip-path="none"/>
 <ellipse cx="0" cy="{-L*.3}" rx="{w*.3}" ry="{L*.13}" fill="#000" opacity=".13" filter="url(#b8)"/>
</g>"""

def card(x, y, rot, W=470, H=300):
    """A stamp card on cream board: the wordmark, the wave and eight rings, three stamped."""
    _n[0] += 1; k = _n[0]
    dots = ""
    for i in range(8):
        cx = 70 + (i % 4) * 110; cy = 176 + (i // 4) * 84   # 70..400 across, so 70 clear each side
        dots += f'<circle cx="{cx}" cy="{cy}" r="31" fill="none" stroke="{INK}" stroke-opacity=".5" stroke-width="2.5"/>'
        if i < 3:
            dots += (f'<g transform="translate({cx} {cy}) rotate({[-14,9,-5][i]})" opacity="{[.96,.88,.93][i]}">'
                     f'<circle r="32.5" fill="{RASP}"/><path d="M-16 2 q4 -8 8 0 t8 0 t8 0 t8 0" fill="none" stroke="{CREAM}" stroke-width="4.5" stroke-linecap="round"/></g>')
    return f"""<g transform="translate({x} {y}) rotate({rot})">
 <rect width="{W}" height="{H}" rx="14" fill="#0D0603" opacity=".5" filter="url(#b16)" transform="rotate({-rot}) translate(14 20) rotate({rot})"/>
 <rect width="{W}" height="{H}" rx="14" fill="#0D0603" opacity=".6" filter="url(#b8)" transform="rotate({-rot}) translate(4 6) rotate({rot})"/>
 <clipPath id="k{k}"><rect width="{W}" height="{H}" rx="14"/></clipPath>
 <rect width="{W}" height="{H}" rx="14" fill="{CREAM}"/>
 <g style="mix-blend-mode:multiply">
  <text x="36" y="92" font-family="Fraun" font-style="italic" font-weight="600" font-size="76" letter-spacing="-1.5" fill="{INK}">Cullerby</text>
  {dots}
 </g>
 <rect width="{W}" height="{H}" rx="14" fill="url(#faceL)"/>
 <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="13" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>
 <rect width="{W}" height="{H}" clip-path="url(#k{k})" filter="url(#grain)" style="mix-blend-mode:multiply" opacity=".5"/>
</g>"""

STYLE = f"""<style>
.frame{{background:{CHOC}}}
.bg{{position:absolute;inset:0;background:radial-gradient(1500px 1300px at 250px 420px,#4A2C1F 0%,#2F1B13 52%,#1F110B 100%)}}
.wood{{position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:soft-light;opacity:.12}}
.art{{position:absolute;inset:0;width:1080px;height:1920px}}
.note{{position:absolute;left:72px;top:286px;font:500 34px/1 Grotesk;letter-spacing:.01em;color:{PIST};white-space:nowrap}}
.cta{{position:absolute;left:72px;top:590px;font:500 60px/1 Grotesk;letter-spacing:-.01em;color:{CREAM};white-space:nowrap}}
.cta b{{font-weight:700;color:{PIST}}}
.lg{{position:absolute;left:72px;top:284px}}.lg .nx-logo{{height:40px}}
h1{{position:absolute;left:70px;top:340px;font:400 196px/.97 Instrument;letter-spacing:-.022em;color:{CREAM};white-space:nowrap}}
</style>"""

def page(note, h1, art, extra=""):
    return (STYLE + DEFS + '<div class="bg"></div><svg class="wood"><rect width="100%" height="100%" filter="url(#fibre)"/></svg>'
            f'<svg class="art" viewBox="0 0 1080 1920" data-ui data-bleed>{art}</svg>'
            f'{note}<h1>{h1}</h1>{extra}<!--grain:0.05-->')

def write(n, html):
    (HERE / f"slide-{n:02d}.html").write_text(html)

def note(t): return f'<p class="note">{t}</p>'

# 1. one lid, huge, running off both sides and the bottom
write(1, page(note("Cullerby Gelato, Tynemouth"), "This shop<br>isn&rsquo;t real.",
              lid(585, 1535, 760, PIST, -7, brand("Pistachio", up=.29, fs=.275, fl=.365))))

# 2. the rest of it: a cream lid with the stamp card on its rim, a pink lid on a pistachio one, a paddle
art2 = (lid(372, 930, 300, CREAM, -8, brand("Fior di latte"))
        + f'<g transform="translate(606 604) scale(.86)">{card(0, 0, 7)}</g>'
        + lid(678, 1400, 330, PINK, 6, brand("Raspberry ripple", wavec=CREAM)))
write(2, page(note("Concept for a made-up business"), "The brand is.", art2))

# 3. yours: the top lid of the stack, printed in full ink with the viewer's own name
cta = f'<p class="cta">Book a call at <b>nexulabs.co.uk</b></p>'
logo = '<div class="lg"><!--logo:#F5EEDC,#C4DE98--></div>'
art3 = (lid(300, 1420, 400, CREAM, 0, lambda R: "")
        + lid(800, 1440, 400, PIST, 0, lambda R: "")
        + lid(542, 1200, 470, RASP, -7, brand("Your colours", ink=CREAM, wavec=PIST, name="Your name", arc="YOUR TOWN", fs=.27), blend="normal", step=.35))
write(3, page(logo, "Your turn.", art3, cta))
