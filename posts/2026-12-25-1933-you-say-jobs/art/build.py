#!/usr/bin/env python3
"""Writes art/reel.html. A custom CRM in your words: the menu of a made-up CRM, renamed with a text caret.
Round 1 (flat type only, reviewed 6) is in art/v1.
Each letter is its own span (font-size 0 until its moment), so the caret, an inline block after the word, follows by itself.
Giant words are data-ui (one span a letter would count as a word each). Real word counts per scene are in the header of reel.html."""
from pathlib import Path

BG, INK, DIM, ICE, DARK = "#15171B", "#F2F0EA", "#5C626D", "#9ED4FF", "#0F1114"

def at(t):
    return f"calc(var(--t0) + {t:.3f}s)"

def typed(word, t, step=0.06, kern=None):
    """letters appearing one by one from time t; returns (html, end time)"""
    kern = kern or {}
    out = []
    for i, ch in enumerate(word):
        k = kern.get(i)
        st = f"animation-delay:{at(t + i * step)}" + (f";margin-left:{k}em" if k else "")
        out.append(f'<b class="l" style="{st}">{ch}</b>')
    return "".join(out), t + len(word) * step

def static(word, kern=None):
    kern = kern or {}
    return "".join(f'<b style="margin-left:{kern[i]}em">{ch}</b>' if i in kern else ch for i, ch in enumerate(word))

def old(inner, sel=None, gone=None, cls=""):
    """a word that is selected at `sel` and deleted at `gone`"""
    st = []
    if sel is not None:
        st.append(f"--sel:{at(sel)}")
    if gone is not None:
        st.append(f"--gone:{at(gone)}")
    c = "w" + (" sel" if sel is not None else "") + (" del" if gone is not None else "") + (" " + cls if cls else "")
    return f'<span class="{c}" style="{";".join(st)}">{inner}</span>'

def caret(on, off=None, blink=None):
    st = f"--on:{at(on)};--off:{at(off) if off is not None else '9999s'}"
    b = f' style="animation:blink 1s steps(1) {at(blink)} infinite"' if blink is not None else ""
    return f'<i class="c" style="{st}"><u{b}></u></i>'


SURF = "#22262E"

CSS = f"""
/* "You say jobs." A custom CRM in your own words. One made-up CRM menu on graphite, built as an object with depth, and a text
   caret that renames it: Deals becomes Jobs on one giant menu row; the whole menu is renamed row by row (Leads, Proposals,
   Meetings to Enquiries, Quotes, Bookings); the row is retyped trade by trade (Cuts, Walks, Bakes, Stays); then the finished
   menu under our wordmark and the call to action with the address selected. Built by art/build.py; round 1 (type only,
   reviewed 6) is in art/v1. Interface parts are data-ui (a span a letter).
   Real word counts per scene, interface labels included: 6, 11, 6, 13. */
.scene{{overflow:hidden;visibility:hidden;color:{INK};font-family:Grotesk;
  background:radial-gradient(1500px 1300px at 78% 46%,#262B34 0%,{BG} 55%,#0D0F12 100%);
  animation:nxIn .01s linear var(--t0) both,nxOut .01s linear var(--t1) forwards,sv calc(var(--t1) - var(--t0) + .02s) linear var(--t0)}}
@keyframes sv{{0%,100%{{visibility:visible}}}}
.h{{position:absolute;left:66px;font:700 150px/1 Grotesk;letter-spacing:-.04em;white-space:nowrap;color:{INK}}}
.k{{position:absolute;left:72px;font:500 54px/1 Grotesk;letter-spacing:-.02em;color:{INK};white-space:nowrap}}
.l{{font-size:0;animation:ty .001s steps(1) both}}
b{{font-weight:inherit;font-size:inherit}}
@keyframes ty{{from{{font-size:0}}to{{font-size:1em}}}}
.w{{position:relative;z-index:0}}
.w.sel:before{{content:"";position:absolute;z-index:-1;left:-.05em;right:-.085em;top:.2em;bottom:.07em;background:{ICE};border-radius:.07em;
  transform-origin:0 50%;transform:scaleX(0);animation:sweep .26s cubic-bezier(.3,.9,.3,1) var(--sel) both}}
@keyframes sweep{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
.w.sel{{animation:inkd .14s linear calc(var(--sel) + .05s) both}}
@keyframes inkd{{to{{color:{DARK}}}}}
.w.sel.del{{animation:inkd .14s linear calc(var(--sel) + .05s) both,gone .001s steps(1) var(--gone) forwards}}
@keyframes gone{{from{{font-size:0}}to{{font-size:0}}}}
.c{{display:inline-block;width:.055em;height:.7em;margin-left:.07em;vertical-align:baseline;opacity:0;
  animation:con .001s steps(1) var(--on) forwards,coff .001s steps(1) var(--off) forwards}}
.c u{{display:block;width:100%;height:100%;background:{ICE};border-radius:.02em}}
@keyframes con{{from{{opacity:1}}to{{opacity:1}}}}
@keyframes coff{{from{{opacity:0}}to{{opacity:0}}}}
@keyframes blink{{0%{{opacity:1}}55%{{opacity:0}}100%{{opacity:0}}}}
.swapout{{animation:coff .001s steps(1) var(--off) forwards}}
.swapin{{opacity:0;animation:con .001s steps(1) var(--on) forwards}}
.arr{{opacity:0;animation:arrive .5s cubic-bezier(.16,1,.3,1) var(--on) both}}
@keyframes arrive{{from{{opacity:0;transform:translateY(28px)}}to{{opacity:1;transform:none}}}}

/* the menu, in em: 1em is the label size */
.stage{{position:absolute;inset:0;perspective:2600px;perspective-origin:50% 46%}}
.row{{position:relative;height:1.6em;border-radius:.42em;display:flex;align-items:center;padding-left:.46em;color:#8A919E;white-space:nowrap}}
.row .ic{{flex:none;width:.46em;height:.46em;border-radius:.13em;border:.06em solid currentColor;margin-right:.3em;opacity:.8}}
.row .lab{{font:700 1em/1.6em Grotesk;letter-spacing:-.035em}}
.row .n{{position:absolute;right:1.15em;top:1.37em;height:1.7em;min-width:2.6em;padding:0 .5em;border-radius:.85em;background:#101216;color:#A9B0BC;
  font:500 .36em/1 Grotesk;display:flex;align-items:center;justify-content:center;box-shadow:inset 0 .05em .14em rgba(0,0,0,.8),0 .03em 0 rgba(255,255,255,.07)}}
.row.on{{color:{INK};background:linear-gradient(#3A404C,#2C313B);
  box-shadow:inset 0 .016em 0 rgba(255,255,255,.2),inset 0 -.02em 0 rgba(0,0,0,.35),0 .03em .05em rgba(0,0,0,.5),0 .14em .3em rgba(0,0,0,.4)}}
.row.on .ic{{background:{ICE};border-color:{ICE};opacity:1}}
.row.on .n{{background:{ICE};color:{DARK};box-shadow:none}}
.row.new{{color:{INK}}}
.row.edit{{color:{INK};background:#0B0D10;
  box-shadow:inset 0 .06em .12em rgba(0,0,0,.75),0 0 0 .022em {ICE},0 0 0 .09em rgba(158,212,255,.16),0 0 .7em rgba(158,212,255,.2)}}
.row.edit .ic{{background:{ICE};border-color:{ICE};opacity:1}}
.panel{{position:absolute;width:8.4em;padding:.3em;border-radius:.72em;background:linear-gradient(160deg,#2A2F38 0%,{SURF} 42%,#1A1D23 100%);
  box-shadow:inset 0 .016em 0 rgba(255,255,255,.16),inset 0 0 0 .012em rgba(255,255,255,.07),0 .04em .08em rgba(0,0,0,.6),0 .5em .9em rgba(0,0,0,.5),0 1.3em 1.8em -.4em rgba(0,0,0,.65)}}
.panel .row+.row{{margin-top:.07em}}
.panel .hd{{height:1.25em;display:flex;align-items:center;padding-left:.38em;margin-bottom:.1em;border-bottom:.014em solid rgba(255,255,255,.08)}}
.panel .av{{width:1.64em;height:1.64em;border-radius:.45em;background:{INK};color:{DARK};font:700 .44em/1 Grotesk;display:flex;align-items:center;justify-content:center;margin-right:.68em}}
.panel .nm{{font:500 .46em/1 Grotesk;letter-spacing:-.02em;color:#C9CED6}}

/* 1: one giant menu row, Deals retyped as Jobs */
.s1 .h{{top:290px}}
.s1 .big{{position:absolute;left:76px;top:900px;width:2300px;font-size:262px;transform-origin:0 50%;transform:rotateY(-24deg) rotateZ(-7deg)}}

/* 2: the whole menu, renamed row by row */
.s2 .panel{{left:72px;top:268px;font-size:113px;transform-origin:0 50%;transform:rotateY(13deg) rotateX(2deg)}}
.s2 .h{{top:1296px;font-size:104px;line-height:1.08;left:68px}}

/* 3: the same row from its other end, retyped trade by trade */
.s3 .big{{position:absolute;right:72px;top:452px;width:2300px;font-size:262px;transform-origin:100% 50%;transform:rotateY(24deg) rotateZ(7deg)}}
.s3 .big .row{{justify-content:flex-start;padding-left:5.2em}}
.s3 .h{{top:1100px}}

/* 4: the call to action over the finished menu */
.s4 .k{{top:254px}}
.s4 .h{{top:334px;font-size:124px;line-height:1.16;left:67px}}
.s4 .tilt{{position:absolute;left:96px;top:716px;font-size:98px;transform-origin:0 0;transform:rotateY(-24deg) rotateX(9deg) rotateZ(-4deg);transform-style:preserve-3d}}
.s4 .panel{{left:0;top:0}}
.s4 .hd .nx-logo{{height:.6em}}
.s4 .h .w.sel:before{{left:-.012em;right:-.05em}}
"""

def lab(inner):
    return f'<span class="lab">{inner}</span>'

def scene1():
    jobs, end = typed("Jobs", 2.02, 0.1)
    return f"""<section class="scene s1" data-dur="4.0">
<div class="h swapout" style="--off:{at(1.98)}">Your CRM<br>says Deals.</div>
<div class="h swapin" style="--on:{at(1.98)}">You say<br>Jobs.</div>
<div class="stage" data-bleed data-ui><div class="big"><div class="row edit"><i class="ic"></i>{lab(old("Deals", sel=1.2, gone=1.98) + jobs + caret(1.98, blink=2.9))}</div></div></div>
</section>"""

def prow(was, now, n, t, step=0.055, keep=False):
    new, end = typed(now, t + 0.42, step)
    off = None if keep else end + 0.3
    car = caret(t + 0.38, off, blink=(end + 0.4 if keep else None))
    return f'<div class="row new"><i class="ic"></i>{lab(old(f"<span style=\'color:#8A919E\'>{was}</span>", sel=t, gone=t + 0.38) + new + car)}<span class="n"><b>{n}</b></span></div>', end

HD = '<div class="hd"><span class="av"><b>H</b></span><span class="nm"><b>Harbottle Kitchens</b></span></div>'

def scene2():
    r1, e1 = prow("Leads", "Enquiries", 3, 0.5)
    r2, e2 = prow("Proposals", "Quotes", 5, e1 + 0.28)
    r4, e4 = prow("Meetings", "Bookings", 4, e2 + 0.28, keep=True)
    r3 = f'<div class="row on"><i class="ic"></i>{lab("Jobs")}<span class="n"><b>12</b></span></div>'
    return f"""<section class="scene s2" data-dur="5.4">
<div class="stage" data-ui><div class="panel">{HD}{r1}{r2}{r3}{r4}</div></div>
<div class="h">So we build yours<br>in your words.</div>
</section>"""

def scene3():
    words = ["Cuts", "Walks", "Bakes", "Stays"]
    t, parts = 0.3, []
    for i, w in enumerate(words):
        html, end = typed(w, t, 0.07)
        if i < len(words) - 1:
            sel = end + 0.42
            parts.append(old(html, sel=sel, gone=sel + 0.3))
            t = sel + 0.34
        else:
            parts.append(html)
            last = end
    return f"""<section class="scene s3" data-dur="4.8">
<div class="stage" data-bleed data-ui><div class="big"><div class="row edit">{lab("".join(parts) + caret(0.0, blink=last + 0.4))}</div></div></div>
<div class="h">Or whatever<br>you call them.</div>
</section>"""

def scene4():
    rows = "".join(f'<div class="row {"on" if w == "Jobs" else "new"}"><i class="ic"></i>{lab(w)}<span class="n"><b>{n}</b></span></div>'
                   for w, n in [("Enquiries", 3), ("Quotes", 5), ("Jobs", 12), ("Bookings", 4)])
    return f"""<section class="scene s4" data-dur="4.6">
<div class="k">We build custom CRM systems.</div>
<div class="h">Book a call at<br>{old("nexulabs.co.uk", sel=1.0)}</div>
<div class="stage" data-bleed data-ui><div class="tilt"><div class="panel arr" style="--on:{at(0.15)}"><div class="hd"><!--logo:{INK},{ICE}--></div>{rows}</div></div></div>
</section>"""

html = f"<style>{CSS}</style>\n" + "\n".join([scene1(), scene2(), scene3(), scene4()]) + "\n<!--grain:0.06-->\n"
Path(__file__).with_name("reel.html").write_text(html)
print("wrote reel.html")
