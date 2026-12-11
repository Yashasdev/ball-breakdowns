"""The 3D layer of a Ball Knowledge "3D Replay": a night stadium, a football field or basketball court, simple figurines
and the ball, animated from a play spec. Runs inside Blender (4.3, EEVEE):

    blender -b --factory-startup --python replay/field_scene.py -- '<json spec>'

Draws no text: titles, counters and captions are the overlay's job (replay/make.py), so the 3D render can be reused.

Coordinates (football): x = yards from the LEFT goal line (end zones are -10..0 and 100..110), y = yards across the
field from the near sideline (0..53.33), z = up, all in yards (1 Blender unit = 1 yard). Basketball: feet, the court
centered on 0 (x -47..47, y -25..25), 1 unit = 1 foot.

spec:
  "out": frames dir, "fps", "width", "height", "seconds", "samples" (EEVEE TAA samples), "stills": [seconds...] (only
  those frames), "sport": "football" | "basketball",
  "teams": {"a": {"color": "#hex", "trim": "#hex"}, "b": {...}}, "endzones": {"left": "#hex", "right": "#hex"},
  "actors": [{"name", "team": "a"|"b", "role": "carrier"|"player"|"ghost", "keys": [[t, x, y], ...]}],
  "ball": [[t, x, y, z], ...]  (positions; held balls just follow the carrier's keys at chest height),
  "trail": {"actor": name, "from": t, "color": "#hex"}   a glowing ribbon drawn behind that actor as he runs,
  "camera": [[t, cx, cy, cz, tx, ty, tz, lens], ...]  eye and look-at point, eased between keys,
  "marks": [{"x": x, "color": "#hex", "from": t}]  lines across the field (the line to gain, where it started).
"""

import json
import math
import sys

import bpy
from mathutils import Vector

spec = json.loads(sys.argv[sys.argv.index("--") + 1])
FPS = spec.get("fps", 30)
SPORT = spec.get("sport", "football")
scene = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)


def hexrgb(h, a=1.0):
    h = h.lstrip("#")
    srgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb]
    return (*lin, a)


def material(name, rgba, rough=0.6, emit=0.0, metal=0.0, alpha=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = rgba
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = rgba
        b.inputs["Emission Strength"].default_value = emit
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
        m.surface_render_method = "BLENDED"
    return m


def box(name, size, loc, mat):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = size
    o.data.materials.append(mat)
    return o


# --- the turf: mowing stripes and lines are painted in one image-free shader -----------------------------------
def turf_material():
    m = bpy.data.materials.new("turf")
    m.use_nodes = True
    nt = m.node_tree
    n, l = nt.nodes, nt.links
    bsdf = n["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = 0.85
    tex = n.new("ShaderNodeTexCoord")
    sep = n.new("ShaderNodeSeparateXYZ")
    l.new(tex.outputs["Object"], sep.inputs[0])
    # stripes every 5 yards along x
    div = n.new("ShaderNodeMath"); div.operation = "DIVIDE"; div.inputs[1].default_value = 5.0
    l.new(sep.outputs["X"], div.inputs[0])
    fl = n.new("ShaderNodeMath"); fl.operation = "FLOOR"
    l.new(div.outputs[0], fl.inputs[0])
    md = n.new("ShaderNodeMath"); md.operation = "MODULO"; md.inputs[1].default_value = 2.0
    l.new(fl.outputs[0], md.inputs[0])
    mix = n.new("ShaderNodeMix"); mix.data_type = "RGBA"
    l.new(md.outputs[0], mix.inputs["Factor"])
    mix.inputs[6].default_value = hexrgb("#2f7d32")
    mix.inputs[7].default_value = hexrgb("#3a8f3c")
    # fine grain so it reads as grass up close
    noise = n.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 140.0
    l.new(tex.outputs["Object"], noise.inputs["Vector"])
    grain = n.new("ShaderNodeMix"); grain.data_type = "RGBA"; grain.blend_type = "MULTIPLY"
    grain.inputs["Factor"].default_value = 0.25
    l.new(mix.outputs[2], grain.inputs[6])
    l.new(noise.outputs["Color"], grain.inputs[7])
    l.new(grain.outputs[2], bsdf.inputs["Base Color"])
    return m


def stadium_football():
    L, Wd = 120.0, 53.33
    bpy.ops.mesh.primitive_plane_add(size=1, location=(50, Wd / 2, 0))
    turf = bpy.context.object
    turf.scale = (L + 24, Wd + 24, 1)
    turf.data.materials.append(turf_material())
    white = material("chalk", hexrgb("#f4f4f0"), rough=0.9, emit=0.15)
    z = 0.01
    for yd in range(0, 101, 5):  # yard lines
        box(f"yl{yd}", (0.18 if yd % 10 == 0 else 0.13, Wd, 0.01), (yd, Wd / 2, z), white)
    for yd in range(1, 100):  # hash marks
        if yd % 5:
            for yy in (0.6, Wd - 0.6, Wd / 2 - 3.08, Wd / 2 + 3.08):
                box(f"h{yd}_{yy}", (0.1, 0.65, 0.01), (yd, yy, z), white)
    for x0, x1 in ((-10, 0), (100, 110)):  # end lines and sidelines
        box(f"el{x0}", (0.2, Wd, 0.01), (x0 if x0 < 0 else x1, Wd / 2, z), white)
    for yy in (0, Wd):
        box(f"sl{yy}", (L, 0.25, 0.01), (50, yy, z), white)
    ez = spec.get("endzones", {})
    for side, x in (("left", -5), ("right", 105)):
        box(f"ez_{side}", (9.8, Wd - 0.3, 0.005), (x, Wd / 2, 0.004),
            material(f"ez_{side}", hexrgb(ez.get(side, "#1f4f24")), rough=0.85))
    # yard numbers as plain bars would look wrong; draw real digits with Blender text (no font file needed)
    for yd in range(10, 100, 10):
        num = str(yd if yd <= 50 else 100 - yd)
        for yy, rot in ((9, 0), (Wd - 9, math.pi)):
            bpy.ops.object.text_add(location=(yd, yy, 0.012), rotation=(0, 0, rot))
            t = bpy.context.object
            t.data.body = num
            t.data.align_x = "CENTER"
            t.data.align_y = "CENTER"
            t.data.size = 2.0
            t.data.materials.append(white)
    post = material("post", hexrgb("#ffd23f"), rough=0.3, emit=0.6)
    for gx, d in ((-10, -1), (110, 1)):  # goalposts on the end lines: a post, a crossbar 10 ft up, uprights 18.5 ft apart
        box(f"gp_post{gx}", (0.15, 0.15, 3.3), (gx + d * 0.6, Wd / 2, 1.65), post)
        box(f"gp_arm{gx}", (0.6, 0.12, 0.12), (gx + d * 0.3, Wd / 2, 3.33), post)
        box(f"gp_bar{gx}", (0.12, 6.17, 0.12), (gx, Wd / 2, 3.33), post)
        for yy in (Wd / 2 - 3.08, Wd / 2 + 3.08):
            box(f"gp_up{gx}{yy}", (0.12, 0.12, 10), (gx, yy, 3.33 + 5), post)
    stands(L + 20, Wd + 20, (50, Wd / 2))


def stadium_basketball():
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0))
    wood = bpy.context.object
    wood.scale = (110, 64, 1)
    wood.data.materials.append(material("wood", hexrgb("#c8925a"), rough=0.35))
    white = material("paint", hexrgb("#f4f4f0"), rough=0.5, emit=0.1)
    for x in (-47, 47):
        box(f"bl{x}", (0.17, 50, 0.01), (x, 0, 0.01), white)
    for y in (-25, 25):
        box(f"sl{y}", (94, 0.17, 0.01), (0, y, 0.01), white)
    box("mid", (0.17, 50, 0.01), (0, 0, 0.01), white)
    stands(130, 90, (0, 0))


def stands(lx, ly, center):
    """A dark bowl of seats with thousands of tiny crowd lights, and four light towers."""
    cx, cy = center
    seat = material("seats", hexrgb("#07080b"), rough=1.0)
    for k in range(6):
        h = 2.5 + k * 2.2
        gx, gy = lx / 2 + k * 4, ly / 2 + k * 4
        for (sx, sy, x, y) in ((2 * gx, 4, cx, cy - gy), (2 * gx, 4, cx, cy + gy), (4, 2 * gy, cx - gx, cy), (4, 2 * gy, cx + gx, cy)):
            box(f"tier{k}_{x}_{y}", (sx, sy, h), (x, y, h / 2), seat)
    # crowd: emissive dots scattered on the tiers (a particle-free way: one mesh of many small quads)
    import random
    rnd = random.Random(7)
    mesh = bpy.data.meshes.new("crowd")
    verts, faces = [], []
    for _ in range(9000):
        side = rnd.randrange(4)
        k = rnd.randrange(6)
        h = 2.5 + k * 2.2 + 0.15
        gx, gy = lx / 2 + k * 4, ly / 2 + k * 4
        if side < 2:
            x, y = cx + rnd.uniform(-gx, gx), cy + (gy if side else -gy) + rnd.uniform(-1.6, 1.6)
        else:
            x, y = cx + (gx if side == 3 else -gx) + rnd.uniform(-1.6, 1.6), cy + rnd.uniform(-gy, gy)
        s = rnd.uniform(0.07, 0.13)
        i = len(verts)
        verts += [(x - s, y - s, h), (x + s, y - s, h), (x + s, y + s, h), (x - s, y + s, h)]
        faces.append((i, i + 1, i + 2, i + 3))
    mesh.from_pydata(verts, [], faces)
    crowd = bpy.data.objects.new("crowd", mesh)
    scene.collection.objects.link(crowd)
    crowd.data.materials.append(material("crowd", hexrgb("#c9b48e"), emit=0.9))
    for (x, y) in ((cx - lx / 2 - 18, cy - ly / 2 - 18), (cx + lx / 2 + 18, cy - ly / 2 - 18),
                   (cx - lx / 2 - 18, cy + ly / 2 + 18), (cx + lx / 2 + 18, cy + ly / 2 + 18)):
        box(f"pole{x}{y}", (0.8, 0.8, 34), (x, y, 17), seat)
        box(f"lamp{x}{y}", (6, 1, 3), (x, y, 35), material("lamp", hexrgb("#fff6e0"), emit=30))
        bpy.ops.object.light_add(type="SPOT", location=(x, y, 36))
        sp = bpy.context.object
        sp.data.energy = spec.get("light", 1.4e6)
        sp.data.spot_size = math.radians(120)
        sp.data.spot_blend = 1.0
        sp.data.color = (1.0, 0.96, 0.88)
        d = Vector((cx, cy, 0)) - Vector((x, y, 36))
        sp.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


# --- figurines: a capsule body, a helmet sphere, jersey color with a trim band ----------------------------------
def figurine(name, team, role):
    t = spec["teams"][team]
    s = 1.0 if SPORT == "football" else 3.0   # basketball units are feet
    ghost = role == "ghost"
    a = 0.35 if ghost else 1.0
    jersey = material(f"{name}_j", hexrgb(t["color"]), rough=0.45, alpha=a)
    trim = material(f"{name}_t", hexrgb(t.get("trim", "#ffffff")), rough=0.3, alpha=a)
    bpy.ops.object.empty_add(location=(0, 0, 0))
    root = bpy.context.object
    root.name = name
    parts = []

    def add(prim, mat, **kw):
        getattr(bpy.ops.mesh, prim)(**kw)
        o = bpy.context.object
        o.data.materials.append(mat)
        bpy.ops.object.shade_smooth()
        parts.append(o)
        return o

    pants = material(f"{name}_p", hexrgb(t.get("pants", "#e8e8e8")), rough=0.5, alpha=a)
    dark = material(f"{name}_d", hexrgb("#15171c"), rough=0.6, alpha=a)
    # legs (pants), slightly apart; torso tapered (wider at the shoulders); shoulder pads; arms; helmet; facemask
    for side in (-1, 1):
        add("primitive_cylinder_add", pants, radius=0.12 * s, depth=0.85 * s, location=(0, side * 0.17 * s, 0.43 * s))
        add("primitive_uv_sphere_add", dark, radius=0.13 * s, location=(0.05 * s, side * 0.17 * s, 0.06 * s)).scale = (1.4, 0.9, 0.5)
    add("primitive_cone_add", jersey, radius1=0.26 * s, radius2=0.36 * s, depth=0.7 * s, location=(0, 0, 1.2 * s))
    add("primitive_uv_sphere_add", jersey, radius=0.42 * s, location=(0, 0, 1.55 * s)).scale = (0.75, 1.0, 0.42)
    add("primitive_cylinder_add", trim, radius=0.27 * s, depth=0.08 * s, location=(0, 0, 0.95 * s))
    for side in (-1, 1):
        arm = add("primitive_cylinder_add", jersey, radius=0.1 * s, depth=0.62 * s, location=(0.05 * s, side * 0.42 * s, 1.25 * s))
        arm.rotation_euler = (side * 0.18, 0.25, 0)
    add("primitive_uv_sphere_add", trim, radius=0.25 * s, location=(0, 0, 1.95 * s)).scale = (1.05, 0.95, 1.0)
    add("primitive_torus_add", dark, major_radius=0.17 * s, minor_radius=0.03 * s, location=(0.2 * s, 0, 1.88 * s)).rotation_euler = (0, math.pi / 2, 0)
    for p in parts:
        p.parent = root
    if role == "carrier":  # a soft halo on the ground so the eye finds him
        bpy.ops.mesh.primitive_circle_add(radius=1.1 * s, fill_type="NGON", location=(0, 0, 0.02))
        halo = bpy.context.object
        halo.data.materials.append(material(f"{name}_halo", hexrgb((spec.get("trail") or {}).get("color", "#ffd23f")),
                                            emit=1.5, alpha=0.6))
        halo.parent = root
    return root


def ease(u):
    return u * u * (3 - 2 * u)


def keyframe_path(obj, keys, z=0.0):
    """Linear in time between keys (players run at steady speed), facing the direction of travel."""
    last = len(keys) - 1
    end = max(k[0] for k in keys)
    total = int(round(spec["seconds"] * FPS))
    prev_xy = None
    for f in range(0, total + 1, 2):
        t = f / FPS
        if t <= keys[0][0]:
            x, y, h = keys[0][1], keys[0][2], 0
            nx, ny = (keys[1][1], keys[1][2]) if last else (x + 1, y)
        elif t >= end:
            x, y = keys[-1][1], keys[-1][2]
            nx, ny = x + (keys[-1][1] - keys[-2][1] if last else 1), y + (keys[-1][2] - keys[-2][2] if last else 0)
        else:
            i = max(j for j in range(last + 1) if keys[j][0] <= t)
            a, b = keys[i], keys[min(i + 1, last)]
            u = (t - a[0]) / max(1e-6, b[0] - a[0])
            x, y = a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u
            nx, ny = b[1], b[2]
        moving = f > 0 and prev_xy is not None and (x - prev_xy[0]) ** 2 + (y - prev_xy[1]) ** 2 > 1e-5
        bob = 0.09 * abs(math.sin(t * 11)) if moving else 0.0
        prev_xy = (x, y)
        obj.location = (x, y, z + bob)
        if (nx - x) ** 2 + (ny - y) ** 2 > 1e-6:
            obj.rotation_euler = (0, 0, math.atan2(ny - y, nx - x))
        obj.keyframe_insert("location", frame=f)
        obj.keyframe_insert("rotation_euler", frame=f)


def trail(actor_keys, start, color):
    """A ribbon on the turf following the carrier, revealed over time with a build modifier-free trick: one segment
    per 2 frames, each scaled from 0 to 1 at its own frame."""
    mat = material("trail", hexrgb(color), emit=1.8, alpha=0.95)
    total = int(round(spec["seconds"] * FPS))
    prev = None
    s = 1.0 if SPORT == "football" else 3.0
    for f in range(int(start * FPS), total + 1, 2):
        t = f / FPS
        ks = actor_keys
        if t > ks[-1][0]:
            break
        i = max(j for j in range(len(ks)) if ks[j][0] <= t)
        a, b = ks[i], ks[min(i + 1, len(ks) - 1)]
        u = (t - a[0]) / max(1e-6, b[0] - a[0])
        p = Vector((a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u, 0.03))
        if prev is not None and (p - prev).length > 0.01:
            mid = (p + prev) / 2
            d = p - prev
            bpy.ops.mesh.primitive_cube_add(size=1, location=mid)
            seg = bpy.context.object
            seg.scale = (d.length + 0.05, 0.6 * s, 0.02)
            seg.rotation_euler = (0, 0, math.atan2(d.y, d.x))
            seg.data.materials.append(mat)
            seg.hide_render = True
            seg.keyframe_insert("hide_render", frame=0)
            seg.hide_render = False
            seg.keyframe_insert("hide_render", frame=f)
        prev = p


def camera_rig():
    bpy.ops.object.camera_add()
    cam = bpy.context.object
    scene.camera = cam
    bpy.ops.object.empty_add()
    target = bpy.context.object
    c = cam.constraints.new("TRACK_TO")
    c.target = target
    c.track_axis = "TRACK_NEGATIVE_Z"
    c.up_axis = "UP_Y"
    keys = spec["camera"]
    total = int(round(spec["seconds"] * FPS))
    for f in range(0, total + 1):
        t = f / FPS
        if t <= keys[0][0]:
            k = keys[0]
        elif t >= keys[-1][0]:
            k = keys[-1]
        else:
            i = max(j for j in range(len(keys)) if keys[j][0] <= t)
            a, b = keys[i], keys[i + 1]
            u = ease((t - a[0]) / max(1e-6, b[0] - a[0]))
            k = [a[n] + (b[n] - a[n]) * u for n in range(len(a))]
        cam.location = k[1:4]
        target.location = k[4:7]
        cam.data.lens = k[7]
        cam.keyframe_insert("location", frame=f)
        target.keyframe_insert("location", frame=f)
        cam.data.keyframe_insert("lens", frame=f)
    cam.data.clip_end = 2000
    cam.data.dof.use_dof = True
    cam.data.dof.focus_object = target
    cam.data.dof.aperture_fstop = spec.get("fstop", 2.8)
    cam.data.sensor_width = 36


# --- build ---------------------------------------------------------------------------------------------------
(stadium_football if SPORT == "football" else stadium_basketball)()
actors = {}
for a in spec.get("actors", []):
    o = figurine(a["name"], a["team"], a.get("role", "player"))
    keyframe_path(o, a["keys"])
    actors[a["name"]] = a
if spec.get("ball"):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.18 if SPORT == "football" else 0.4, location=(0, 0, 0))
    ball = bpy.context.object
    if SPORT == "football":
        ball.scale = (1.6, 1.0, 1.0)
    glow = float(spec.get("ball_glow", 0))   # opt-in (item "ball_glow"): a lit ball that reads at long range, e.g. a kick
    ball.data.materials.append(material("ball", hexrgb("#7a3e1c" if SPORT == "football" else "#e0702a") if not glow
                                        else hexrgb("#ff9a3c"), rough=0.5, emit=glow))
    for k in spec["ball"]:
        f = int(round(k[0] * FPS))
        ball.location = k[1:4]
        ball.keyframe_insert("location", frame=f)
if spec.get("trail"):
    tr = spec["trail"]
    trail(actors[tr["actor"]]["keys"], tr.get("from", 0), tr.get("color", "#ffd23f"))
for m in spec.get("marks", []):
    s = 53.33 if SPORT == "football" else 50
    o = box(f"mark{m['x']}", (0.35, s, 0.02), (m["x"], s / 2 if SPORT == "football" else 0, 0.025),
            material(f"mark{m['x']}", hexrgb(m["color"]), emit=4.0, alpha=0.85))
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=0)
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=int(m.get("from", 0) * FPS))
camera_rig()

# night sky and a soft fill
world = bpy.data.worlds.new("night")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = hexrgb("#05070c")
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), 0, math.radians(30)))
bpy.context.object.data.energy = spec.get("sun", 1.4)
bpy.context.object.data.angle = math.radians(8)

scene.render.engine = "BLENDER_EEVEE_NEXT"
ee = scene.eevee
ee.taa_render_samples = spec.get("samples", 32)
for attr, val in (("use_shadows", True), ("use_raytracing", spec.get("raytrace", False))):
    if hasattr(ee, attr):
        setattr(ee, attr, val)
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.render.resolution_x = spec.get("width", 1080)
scene.render.resolution_y = spec.get("height", 1920)
scene.render.fps = FPS
scene.render.image_settings.file_format = "PNG"
scene.render.film_transparent = False
scene.use_nodes = True
nt = scene.node_tree
rl, comp = nt.nodes["Render Layers"], nt.nodes["Composite"]
glare = nt.nodes.new("CompositorNodeGlare")
glare.glare_type = "FOG_GLOW"
glare.quality = "MEDIUM"
glare.threshold = 0.9
glare.size = 8
lens = nt.nodes.new("CompositorNodeEllipseMask") if False else None
nt.links.new(rl.outputs["Image"], glare.inputs["Image"])
nt.links.new(glare.outputs["Image"], comp.inputs["Image"])
total = int(round(spec["seconds"] * FPS))
scene.frame_start, scene.frame_end = 0, total
out = spec["out"].rstrip("/")
if spec.get("stills"):
    for t in spec["stills"]:
        scene.frame_set(int(round(t * FPS)))
        scene.render.filepath = f"{out}/still_{t:05.2f}.png"
        bpy.ops.render.render(write_still=True)
else:
    scene.render.filepath = f"{out}/f_"
    bpy.ops.render.render(animation=True)
