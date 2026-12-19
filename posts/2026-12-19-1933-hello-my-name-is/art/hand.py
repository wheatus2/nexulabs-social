"""Marker handwriting drawn for this post: our own single-stroke letters, no font.
Each letter is a few pen strokes (control points, x-height = 1, baseline 0, y up). Every instance is
jittered, so no two letters are the same, and the stroke width swells and thins a little as a pen does."""
import math, random

G = {
 "y": (0.95, [[(0.06,1.0),(0.09,0.5),(0.24,0.12),(0.46,0.1),(0.68,0.42),(0.8,1.0)],
              [(0.8,1.0),(0.8,0.3),(0.72,-0.38),(0.5,-0.72),(0.2,-0.66),(0.08,-0.48)]]),
 "o": (0.98, [[(0.52,0.98),(0.24,0.86),(0.07,0.48),(0.2,0.1),(0.5,0.0),(0.8,0.18),(0.92,0.55),(0.78,0.9),(0.5,1.0),(0.34,0.9)]]),
 "u": (0.98, [[(0.07,1.0),(0.08,0.42),(0.24,0.06),(0.48,0.05),(0.7,0.36),(0.8,1.0)],
              [(0.8,1.0),(0.81,0.32),(0.92,0.0)]]),
 "r": (0.72, [[(0.1,1.0),(0.13,0.5),(0.13,0.0)],
              [(0.13,0.52),(0.28,0.86),(0.5,1.0),(0.72,0.9)]]),
 "n": (0.95, [[(0.1,1.0),(0.13,0.0)],
              [(0.13,0.56),(0.3,0.9),(0.54,1.0),(0.74,0.82),(0.8,0.42),(0.83,0.0)]]),
 "a": (1.0,  [[(0.8,0.84),(0.52,1.0),(0.22,0.82),(0.07,0.45),(0.2,0.08),(0.45,0.03),(0.7,0.32),(0.81,0.78)],
              [(0.81,1.0),(0.81,0.3),(0.94,0.0)]]),
 "m": (1.25, [[(0.08,1.0),(0.11,0.0)],
              [(0.11,0.58),(0.25,0.9),(0.44,1.0),(0.58,0.8),(0.61,0.0)],
              [(0.61,0.62),(0.78,0.93),(0.97,1.0),(1.1,0.8),(1.14,0.0)]]),
 "e": (0.95, [[(0.1,0.5),(0.48,0.54),(0.84,0.64),(0.8,0.9),(0.5,1.0),(0.2,0.82),(0.07,0.45),(0.2,0.1),(0.5,0.0),(0.86,0.2)]]),
 "c": (0.9,  [[(0.82,0.8),(0.55,1.0),(0.22,0.82),(0.07,0.45),(0.22,0.08),(0.52,0.0),(0.85,0.22)]]),
 "k": (0.88, [[(0.1,1.78),(0.12,0.9),(0.13,0.0)],
              [(0.74,1.02),(0.15,0.42)],
              [(0.36,0.64),(0.82,0.0)]]),
 "h": (0.95, [[(0.1,1.8),(0.12,0.9),(0.13,0.0)],
              [(0.13,0.56),(0.3,0.9),(0.54,1.0),(0.74,0.82),(0.8,0.42),(0.83,0.0)]]),
 "l": (0.42, [[(0.12,1.8),(0.13,0.9),(0.14,0.25),(0.24,0.02),(0.36,0.04)]]),
 ".": (0.34, [[(0.12,0.05),(0.17,0.09)]]),
 "@": (1.6,  [[(0.98,0.9),(0.74,1.02),(0.5,0.84),(0.42,0.52),(0.56,0.26),(0.8,0.3),(0.95,0.62),(0.99,0.98),
               (0.99,0.5),(1.1,0.24),(1.3,0.3),(1.43,0.66),(1.36,1.12),(1.06,1.44),(0.66,1.48),(0.26,1.24),(0.06,0.72),(0.13,0.16),(0.45,-0.2),(0.86,-0.3),(1.2,-0.16)]]),
}


def spline(P, step):
    """Catmull-Rom through the points, resampled every `step`."""
    Q = [P[0]] + P + [P[-1]]
    out = []
    for i in range(1, len(Q) - 2):
        p0, p1, p2, p3 = Q[i - 1], Q[i], Q[i + 1], Q[i + 2]
        n = max(2, int(math.dist(p1, p2) / step))
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    out.append(P[-1])
    return out


def write(text, x, base, xh, seed, nib=0.17, slant=0.12, track=0.16, skip=""):
    """Returns (svg, width). x, base in user units (y down), xh = x-height. `skip`: letters to leave out but keep room for."""
    rng = random.Random(seed)
    cx, segs = 0.0, []
    ph = rng.uniform(0, 6.28); drift = rng.uniform(-0.012, 0.004)
    for i, ch in enumerate(text):
        if ch == " ":
            cx += xh * 0.5; continue
        w, strokes = G[ch]
        sx, sy = rng.uniform(0.92, 1.08), rng.uniform(0.93, 1.08)
        rot = math.radians(rng.uniform(-3.5, 3.5)); sl = slant + rng.uniform(-0.05, 0.05)
        by = xh * (rng.uniform(-0.05, 0.05) + 0.04 * math.sin(cx / (xh * 2.4) + ph)) - cx * drift
        show = not (skip and i < len(skip) and skip[i] == "x")
        for st in strokes:
            ox, oy = rng.uniform(-.03, .03), rng.uniform(-.03, .03)
            pts = []
            for px, py in st:
                px += ox + rng.uniform(-.022, .022); py += oy + rng.uniform(-.022, .022)
                gx = (px * sx + sl * py * sy); gy = py * sy
                rx = gx * math.cos(rot) + (gy - .5) * math.sin(rot); ry = -gx * math.sin(rot) + (gy - .5) * math.cos(rot) + .5
                pts.append((x + cx + rx * xh, base - ry * xh - by))
            if not show:
                continue
            S = spline(pts, xh * 0.035)
            n = len(S); p1, p2 = rng.uniform(0, 6.28), rng.uniform(0, 6.28)
            press = rng.uniform(0.96, 1.05)
            for k in range(n - 1):
                t = k / max(1, n - 1)
                wv = nib * xh * press * (1 + 0.06 * math.sin(t * 5.1 + p1) + 0.035 * math.sin(t * 13 + p2))
                wv *= 1.07 - 0.12 * t if n > 6 else 1.25          # a touch heavier where the pen lands, lighter where it leaves
                a, b = S[k], S[k + 1]
                segs.append(f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke-width="{wv:.1f}"/>')
        cx += (w * sx + track * rng.uniform(0.7, 1.3)) * xh
    return "".join(segs), cx


def strike(x1, y1, x2, y2, xh, seed, nib=0.17, passes=2):
    """A quick back-and-forth line through something printed."""
    rng = random.Random(seed); out = []
    pts = []
    for p in range(passes):
        a, b = (x1, x2) if p % 2 == 0 else (x2, x1)
        yo = (p - (passes - 1) / 2) * xh * 0.2
        n = 5
        for i in range(n + 1):
            t = i / n
            pts.append((a + (b - a) * t + rng.uniform(-4, 4), y1 + (y2 - y1) * (t if p % 2 == 0 else 1 - t) + yo + rng.uniform(-xh * .05, xh * .05)))
    S = spline(pts, xh * 0.05)
    for k in range(len(S) - 1):
        t = k / len(S)
        wv = nib * xh * (1 + 0.06 * math.sin(t * 9))
        a, b = S[k], S[k + 1]
        out.append(f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke-width="{wv:.1f}"/>')
    return "".join(out)
