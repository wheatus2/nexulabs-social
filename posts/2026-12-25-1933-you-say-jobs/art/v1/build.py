#!/usr/bin/env python3
"""Writes art/reel.html. A custom CRM in your words, told with a text caret: words are typed, selected and retyped.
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

CSS = f"""
/* "You say jobs." A custom CRM in your own words, told with a text caret on graphite: words are typed, selected in ice blue
   and retyped. Four scenes: Deals over Jobs; a four-row menu renamed row by row; one focused field retyped trade by trade;
   the call to action with the address selected. Built by art/build.py. Giant words are data-ui (a span a letter).
   Real word counts per scene, giant words included: 7, 8, 6, 11. */
.scene{{overflow:hidden;visibility:hidden;color:{INK};font-family:Grotesk;
  background:radial-gradient(1700px 1500px at 12% 8%,#23272E 0%,{BG} 52%,#0F1114 100%);
  animation:nxIn .01s linear var(--t0) both,nxOut .01s linear var(--t1) forwards,sv calc(var(--t1) - var(--t0) + .02s) linear var(--t0)}}
@keyframes sv{{0%,100%{{visibility:visible}}}}
.k{{position:absolute;left:72px;font:500 54px/1 Grotesk;letter-spacing:-.02em;color:{INK};white-space:nowrap}}
.g{{position:absolute;left:72px;font-weight:700;letter-spacing:-.045em;white-space:nowrap;color:{INK}}}
.g b{{font-weight:inherit}}
.l{{font-size:0;animation:ty .001s steps(1) both}}
@keyframes ty{{from{{font-size:0}}to{{font-size:1em}}}}
.w{{position:relative;z-index:0}}
.w.sel:before{{content:"";position:absolute;z-index:-1;left:0;right:-.08em;top:.13em;bottom:.07em;background:{ICE};border-radius:.035em;
  transform-origin:0 50%;transform:scaleX(0);animation:sweep .26s cubic-bezier(.3,.9,.3,1) var(--sel) both}}
@keyframes sweep{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
.w.sel{{animation:inkd .14s linear calc(var(--sel) + .05s) both}}
@keyframes inkd{{to{{color:{DARK}}}}}
.w.sel.del{{animation:inkd .14s linear calc(var(--sel) + .05s) both,gone .001s steps(1) var(--gone) forwards}}
.w.del:not(.sel){{animation:gone .001s steps(1) var(--gone) forwards}}
@keyframes gone{{from{{font-size:0}}to{{font-size:0}}}}
.dim{{color:{DIM}}}
.c{{display:inline-block;width:.07em;height:.74em;margin-left:.07em;vertical-align:baseline;opacity:0;
  animation:con .001s steps(1) var(--on) forwards,coff .001s steps(1) var(--off) forwards}}
.c u{{display:block;width:100%;height:100%;background:{ICE};border-radius:.02em}}
@keyframes con{{from{{opacity:1}}to{{opacity:1}}}}
@keyframes coff{{from{{opacity:0}}to{{opacity:0}}}}
@keyframes blink{{0%{{opacity:1}}55%{{opacity:0}}100%{{opacity:0}}}}
.swap{{animation:coff .001s steps(1) var(--off) forwards}}
.arr{{opacity:0;animation:arrive .5s cubic-bezier(.16,1,.3,1) var(--on) both}}
@keyframes arrive{{from{{opacity:0;transform:translateY(28px)}}to{{opacity:1;transform:none}}}}

/* 1: Deals, then Jobs under it */
.s1 .k1{{top:306px}}
.s1 .g1{{top:352px;font-size:372px;line-height:400px;animation:dimd .5s linear calc(var(--t0) + 1.75s) both}}
@keyframes dimd{{to{{color:{DIM}}}}}
.s1 .k2{{top:856px}}
.s1 .g2{{top:902px;font-size:372px;line-height:400px}}

/* 2: the menu, renamed row by row */
.s2 .k{{top:270px}}
.s2 .row{{position:absolute;left:72px;right:0;height:270px;border-top:3px solid #2C3038}}
.s2 .row .g{{left:0;top:26px;font-size:200px;line-height:220px}}
.s2 .r1{{top:392px}}.s2 .r2{{top:662px}}.s2 .r3{{top:932px}}.s2 .r4{{top:1202px}}
.s2 .end{{position:absolute;left:72px;right:0;top:1472px;height:3px;background:#2C3038}}

/* 3: one focused field, retyped trade by trade */
.s3 .field{{position:absolute;left:72px;top:300px;width:1200px;height:540px;border-radius:84px;background:#0C0E11;
  box-shadow:inset 0 14px 26px rgba(0,0,0,.6),inset 0 3px 4px rgba(0,0,0,.7),0 0 0 5px {ICE},0 0 0 22px rgba(158,212,255,.13),0 0 120px rgba(158,212,255,.16)}}
.s3 .field .g{{left:96px;top:74px;font-size:300px;line-height:392px}}
.s3 .h{{position:absolute;left:66px;top:960px;font:700 146px/1.04 Grotesk;letter-spacing:-.04em;white-space:nowrap}}

/* 4: the call to action, the address selected */
.s4 .k{{top:306px}}
.s4 .g{{top:372px;font-size:268px;line-height:284px}}
.s4 .addr{{position:absolute;left:72px;top:1016px;width:936px;height:216px;border-radius:26px;background:{ICE};color:{DARK};
  font:700 118px/208px Grotesk;letter-spacing:-.04em;text-align:center;white-space:nowrap;
  clip-path:inset(0 100% 0 0 round 26px);animation:addr .5s cubic-bezier(.3,.9,.3,1) var(--on) both}}
@keyframes addr{{from{{clip-path:inset(0 100% 0 0 round 26px)}}to{{clip-path:inset(0 0 0 0 round 26px)}}}}
.s4 .logo{{position:absolute;left:72px;top:1330px;height:70px}}
.s4 .logo .nx-logo{{height:70px}}
"""

def scene1():
    jobs, end = typed("Jobs", 2.0, 0.11)
    return f"""<section class="scene s1" data-dur="3.8">
<div class="k k1">Your CRM says</div>
<div class="g g1" data-ui>{static("Deals")}</div>
<div class="k k2 arr" style="--on:{at(1.55)}">You say</div>
<div class="g g2" data-ui>{jobs}{caret(1.85, blink=2.75)}</div>
</section>"""

def row(n, was, now, t, step=0.055):
    """select `was` at t, delete at t+.38 and type `now`"""
    new, end = typed(now, t + 0.42, step)
    car = caret(t + 0.38, end + 0.32)
    return (f'<div class="row r{n}"><div class="g" data-ui>{old(static(was), sel=t, gone=t + 0.38, cls="dim")}{new}{car}</div></div>', end)

def scene2():
    r1, e1 = row(1, "Leads", "Enquiries", 0.55)
    r2, e2 = row(2, "Proposals", "Quotes", e1 + 0.3)
    r4, e4 = row(4, "Meetings", "Bookings", e2 + 0.3)
    r3 = '<div class="row r3"><div class="g" data-ui>Jobs</div></div>'
    r4 = r4.replace("--off:" + at(e4 + 0.32), "--off:9999s")
    return f"""<section class="scene s2" data-dur="5.2">
<div class="k">So we build yours in your words.</div>
{r1}{r2}{r3}{r4}<div class="end"></div>
</section>"""

def scene3():
    words = ["Cuts", "Walks", "Bakes", "Stays"]
    t, parts = 0.35, []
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
<div class="field" data-bleed><div class="g" data-ui>{"".join(parts)}{caret(0.0, blink=last + 0.4)}</div></div>
<div class="h">Or whatever<br>you call them.</div>
</section>"""

def scene4():
    a, e1 = typed("Book a", 0.3, 0.065)
    b, e2 = typed("call at", e1 + 0.065, 0.065)
    return f"""<section class="scene s4" data-dur="4.4">
<div class="k">We build custom CRM systems.</div>
<div class="g" data-ui>{a}{caret(0.15, e1 + 0.065)}<br>{b}{caret(e1 + 0.065, e2 + 0.55)}</div>
<div class="addr" style="--on:{at(e2 + 0.3)}">nexulabs.co.uk</div>
<div class="logo arr" style="--on:{at(e2 + 0.95)}"><!--logo:{INK},{ICE}--></div>
</section>"""

html = f"<style>{CSS}</style>\n" + "\n".join([scene1(), scene2(), scene3(), scene4()]) + "\n<!--grain:0.05-->\n"
Path(__file__).with_name("reel.html").write_text(html)
print("wrote reel.html")
