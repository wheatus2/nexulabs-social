#!/usr/bin/env python3
"""Renders the three pictures with Blender's Python module (pip install bpy). Units are centimetres.
Name-badge stickers (9 x 5.76cm, print from art/print.py) on a chalk-pink card table under one low sun from the top left,
shot from the front left three ways, a sticker added each time:
  1  the web-address sticker, its near right corner not yet pressed down
  2  the email sticker going down across it, its right end still in the air
  3  the Nexulabs sticker on top of both
python3 art/scene.py <1|2|3|all> [draft|final]   ->  art/render-0N.jpg (1080 x 1350). The type is set over it in slide-0N.html."""
import sys, math
from pathlib import Path
import numpy as np
import bpy
from mathutils import Vector, Matrix

HERE = Path(__file__).resolve().parent
RW, RH = 1080, 1350
SW, SH, RAD = 9.0, 5.76, 0.36
TABLE = (0.93, 0.40, 0.56)


def orbit(t, az, el, d):
    az, el = math.radians(az), math.radians(el)
    return (t[0] - d * math.cos(el) * math.sin(az), t[1] - d * math.cos(el) * math.cos(az), t[2] + d * math.sin(el))


# sticker placements: centre x, y, turn (degrees), z; peel = (corner point u,v in 0..1, direction degrees, radius, max angle)
S1 = dict(tex=1, c=(0, 0), turn=-5, z=0.0)
S2 = dict(tex=2, c=(1.2, -5.0), turn=6, z=0.03)
S3 = dict(tex=3, c=(-0.6, -10.5), turn=-3, z=0.06)
SHOTS = {
    1: dict(stickers=[dict(S1, peel=((0.88, 0.80), -40, 0.6, 125))],
            aim=(0.36, 0.1, 0), o=(22, 48, 24.4), lens=50, f=0.12, focus=(0, -0.8, 0), shift=(0.0, 0.105)),
    2: dict(stickers=[S1, dict(S2, peel=((0.66, 0.5), 6, 3.2, 48))],
            aim=(-0.15, -3.6, 0), o=(26, 38, 27), lens=50, f=0.09, focus=(1.0, -5.8, 0), shift=(0.0, 0.19)),
    3: dict(stickers=[S1, S2, dict(S3, peel=((0.93, 0.86), -40, 0.5, 120))],
            aim=(-0.4, -9.8, 0), o=(20, 34, 19.8), lens=50, f=0.15, focus=(-0.6, -11.2, 0), shift=(0.0, 0.305)),
}


def mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    return m, m.node_tree, m.node_tree.nodes["Principled BSDF"]


def link(ob):
    bpy.context.scene.collection.objects.link(ob); return ob


def aim(ob, target):
    f = (Vector(target) - ob.location).normalized()
    r = f.cross(Vector((0, 0, 1))).normalized(); u = r.cross(f)
    ob.rotation_euler = Matrix((r, u, -f)).transposed().to_euler()


def paper_mat(k):
    m, nt, p = mat(f"sticker{k}")
    N, L = nt.nodes, nt.links
    tex = N.new("ShaderNodeTexImage"); tex.image = bpy.data.images.load(str(HERE / f".sticker-{k}.png")); tex.extension = "EXTEND"; tex.interpolation = "Cubic"
    geo = N.new("ShaderNodeNewGeometry")
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.inputs["B"].default_value = (0.83, 0.82, 0.78, 1)     # the waxy back
    L.new(geo.outputs["Backfacing"], mix.inputs["Factor"]); L.new(tex.outputs["Color"], mix.inputs["A"]); L.new(mix.outputs["Result"], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = 0.46; p.inputs["Specular IOR Level"].default_value = 0.3
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 900; nz.inputs["Detail"].default_value = 3
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.05; bp.inputs["Distance"].default_value = 0.01
    L.new(nz.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs["Normal"], p.inputs["Normal"])
    return m


def sticker(spec, k):
    nx, ny = 360, 230
    cx, cy = spec["c"]; turn = math.radians(spec["turn"])
    peel = spec.get("peel")
    vs, uvs, inside = [], [], []
    for j in range(ny + 1):
        for i in range(nx + 1):
            u, v = i / nx, j / ny
            x, y, z = (u - .5) * SW, (v - .5) * SH, 0.0
            # rounded corners: is this point inside the outline?
            ax, ay = abs(x) - (SW / 2 - RAD), abs(y) - (SH / 2 - RAD)
            inside.append(True)
            if ax > 0 and ay > 0 and ax * ax + ay * ay > RAD * RAD:          # pull the corner in onto its arc
                k_ = RAD / math.hypot(ax, ay)
                x = math.copysign(SW / 2 - RAD + ax * k_, x); y = math.copysign(SH / 2 - RAD + ay * k_, y)
                u, v = x / SW + .5, y / SH + .5
            if peel:
                (pu, pv), ang, r, amax = peel
                a = math.radians(ang); n = (math.cos(a), -math.sin(a))          # the way the lifted part points, on the sheet
                d = (x - (pu - .5) * SW) * n[0] + (y - (pv - .5) * SH) * n[1]
                if d > 0:
                    th = min(d / r, math.radians(amax)); rest = d - th * r
                    along = r * math.sin(th) + rest * math.cos(th); up = r * (1 - math.cos(th)) + rest * math.sin(th)
                    x += (along - d) * n[0]; y += (along - d) * n[1]; z = up
            X = cx + x * math.cos(turn) - y * math.sin(turn); Y = cy + x * math.sin(turn) + y * math.cos(turn)
            vs.append((X, Y, z + spec["z"] + 0.012)); uvs.append((u, v))
    fs = []
    for j in range(ny):
        for i in range(nx):
            a = j * (nx + 1) + i; q = (a, a + 1, a + nx + 2, a + nx + 1)
            if sum(inside[t] for t in q) >= 3:
                fs.append(q)
    me = bpy.data.meshes.new(f"st{k}"); me.from_pydata(vs, [], fs)
    uv = me.uv_layers.new(name="uv")
    for lp in me.loops:
        uv.data[lp.index].uv = uvs[lp.vertex_index]
    for p in me.polygons:
        p.use_smooth = True
    ob = link(bpy.data.objects.new(f"st{k}", me)); ob.data.materials.append(paper_mat(spec["tex"]))
    so = ob.modifiers.new("thick", "SOLIDIFY"); so.thickness = 0.022; so.offset = -1
    return ob


def build(n, quality):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sh = SHOTS[n]
    for k, s in enumerate(sh["stickers"]):
        sticker(s, k)
    # the table: pink card
    bpy.ops.mesh.primitive_plane_add(size=600)
    tb = bpy.context.object
    m, nt, p = mat("table"); p.inputs["Base Color"].default_value = (*TABLE, 1); p.inputs["Roughness"].default_value = 0.62
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1400; nz.inputs["Detail"].default_value = 4
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.06; bp.inputs["Distance"].default_value = 0.01
    nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], p.inputs["Normal"])
    tb.data.materials.append(m)
    # one low sun from the top left, and a pale room
    sun = bpy.data.lights.new("sun", "SUN"); sun.energy = 3.25; sun.angle = math.radians(2.2)
    so = link(bpy.data.objects.new("sun", sun)); so.location = (-600, 380, 300); aim(so, (0, 0, 0))
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (1.0, 0.93, 0.95, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.62
    cam = bpy.data.cameras.new("cam"); co = link(bpy.data.objects.new("cam", cam)); sc.camera = co
    co.location = orbit(sh["aim"], *sh["o"]); aim(co, sh["aim"])
    cam.lens = sh["lens"]; cam.sensor_fit = "VERTICAL"; cam.sensor_height = 30; cam.shift_x, cam.shift_y = sh["shift"]
    cam.dof.use_dof = True; cam.dof.aperture_fstop = sh["f"]; cam.dof.focus_distance = (Vector(sh["focus"]) - co.location).length
    cam.clip_start = 0.5; cam.clip_end = 3000
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
    draft = quality == "draft"
    sc.render.resolution_x, sc.render.resolution_y = RW, RH
    sc.render.resolution_percentage = 45 if draft else 150
    sc.cycles.samples = 28 if draft else 150
    sc.cycles.use_denoising = True
    sc.render.threads_mode = "AUTO"
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; sc.view_settings.exposure = 0; sc.view_settings.gamma = 1
    sc.render.image_settings.file_format = "PNG"
    out = HERE / (f".draft-{n}.png" if draft else f".render-{n}.png")
    sc.render.filepath = str(out)
    bpy.ops.render.render(write_still=True)
    from PIL import Image
    im = Image.open(out).convert("RGB")
    if not draft:
        im = im.resize((RW, RH), Image.LANCZOS); im.save(HERE / f"render-{n:02d}.jpg", quality=95, subsampling=0); out.unlink()
    else:
        im.save(HERE / f".draft-{n}.jpg", quality=88); out.unlink()
    (HERE / f".done-{n}-{quality}").write_text("ok")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"; q = sys.argv[2] if len(sys.argv) > 2 else "draft"
    for n in ([1, 2, 3] if which == "all" else [int(which)]):
        build(n, q)
