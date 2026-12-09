"""Blender (bpy) 3D reel scene, HOME set (bedroom): dresser + rule sheet; based on scene3d.py (dock set).
Original dock docstring follows:
container on hold at a generic dock -> certificate close-up ->
'Issued by' line changes -> stamp -> crane-up for the end card.
No real logos, seals, agencies or place names (CLAUDE.md truth rules).

python3 scene3d.py <timing.json> <out_dir> [--still t1 t2 ...] [--from F] [--to F]
timing.json: {"times": [0, s2, s3, s4, s5, total], "fps": 24, "w": 720, "h": 1280, "samples": 6,
              "sku": "BAG-24-KID"}
Skills used: blender-director, environment-artist, prop-artist, materials, lighting,
camera-cinematography, rendering (see .claude/skills/<name>/SKILL.md)."""
import bpy, sys, json, math, os
from mathutils import Vector

args = sys.argv[1:]
T = json.load(open(args[0])); OUT = args[1]; os.makedirs(OUT, exist_ok=True)
FPS = T.get("fps", 24); t = T["times"]
F = lambda sec: max(1, int(round(sec * FPS)) + 1)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
sc.cycles.samples = T.get("samples", 6); sc.cycles.use_denoising = True
sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2
sc.cycles.transmission_bounces = 2; sc.cycles.volume_bounces = 0
sc.render.use_persistent_data = True
sc.render.resolution_x, sc.render.resolution_y = T.get("w", 720), T.get("h", 1280)
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = F(t[-1])
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"

# ---------- materials (materials skill: simple PBR, roughness carries the read) ----------
def mat(name, rgb, rough=0.5, metal=0.0, emit=None, estr=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = estr
    return m

M = dict(
    concrete=mat("concrete", (0.32, 0.33, 0.35), 0.85),
    paint=mat("paint_line", (0.85, 0.65, 0.10), 0.7),
    box=mat("container_red", (0.62, 0.16, 0.07), 0.45, 0.35),
    box2=mat("container_blue", (0.08, 0.20, 0.45), 0.5, 0.3),
    box3=mat("container_teal", (0.05, 0.35, 0.33), 0.5, 0.3),
    box4=mat("container_grey", (0.45, 0.46, 0.48), 0.5, 0.3),
    steel=mat("steel", (0.55, 0.56, 0.58), 0.3, 1.0),
    wood=mat("crate_wood", (0.45, 0.30, 0.16), 0.75),
    paper=mat("paper", (0.93, 0.92, 0.88), 0.9),
    ink=mat("ink", (0.08, 0.09, 0.12), 0.6),
    red=mat("red_text", (0.75, 0.05, 0.05), 0.5, emit=(0.9, 0.05, 0.05), estr=0.4),
    green=mat("green_text", (0.05, 0.45, 0.15), 0.5, emit=(0.05, 0.6, 0.2), estr=0.4),
    dgreen=mat("dark_green_text", (0.01, 0.18, 0.06), 0.5),
    white=mat("white_text", (0.95, 0.95, 0.95), 0.6),
)
beacon = mat("beacon", (0.2, 0.02, 0.02), 0.3, emit=(1.0, 0.08, 0.05), estr=0.0)

def box(name, loc, size, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = size; o.data.materials.append(m)
    return o

def text(body, loc, size, m, rot=(math.radians(90), 0, 0), align="CENTER", parent=None):
    cu = bpy.data.curves.new(body[:16], "FONT"); cu.body = body; cu.size = size; cu.align_x = align
    cu.extrude = 0.002
    o = bpy.data.objects.new(body[:16], cu); bpy.context.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot; o.data.materials.append(m)
    if parent: o.parent = parent
    return o

def vis(o, on_frames):
    """on_frames: list of (frame, visible) keyframes for render + viewport visibility."""
    for f, v in on_frames:
        o.hide_render = not v; o.hide_viewport = not v
        o.keyframe_insert("hide_render", frame=f); o.keyframe_insert("hide_viewport", frame=f)


# ---------- HOME set: bedroom (environment-artist + set-dressing + prop-artist) ----------
M.update(
    wall=mat("wall", (0.24, 0.28, 0.36), 0.9), floor=mat("floor_wood", (0.30, 0.18, 0.09), 0.45),
    dresser=mat("dresser_white", (0.86, 0.85, 0.81), 0.4), knob=mat("knob", (0.55, 0.45, 0.25), 0.3, 0.9),
    rug=mat("rug", (0.07, 0.10, 0.22), 0.95), bed=mat("blanket", (0.55, 0.42, 0.30), 0.9),
    sheet=mat("pillow", (0.9, 0.9, 0.88), 0.9), base=mat("baseboard", (0.8, 0.8, 0.78), 0.5),
    tag=mat("tag_red", (0.62, 0.05, 0.05), 0.6), frame=mat("frame", (0.12, 0.1, 0.09), 0.5),
    win=mat("window", (0.2, 0.3, 0.5), 0.2, emit=(0.35, 0.5, 0.9), estr=2.5),
)
box("floor", (0, 0, -0.01), (12, 12, 0.02), M["floor"])
box("backwall", (0, 1.12, 3.0), (12, 0.04, 6.0), M["wall"])
box("sidewall", (-2.6, -1, 3.0), (0.04, 8, 6.0), M["wall"])
box("baseboard", (0, 1.09, 0.05), (12, 0.02, 0.1), M["base"])
box("rug", (0.2, -0.4, 0.003), (2.4, 1.6, 0.006), M["rug"])
box("window", (-1.6, 1.095, 1.65), (0.9, 0.01, 1.1), M["win"])
for x in (-2.07, -1.13): box(f"wf{x}", (x, 1.09, 1.65), (0.05, 0.02, 1.15), M["base"])
box("wf_mid", (-1.6, 1.09, 1.65), (0.9, 0.02, 0.04), M["base"])
box("art", (1.05, 1.095, 1.85), (0.5, 0.02, 0.38), M["frame"])
box("art_in", (1.05, 1.08, 1.85), (0.42, 0.01, 0.30), mat("art", (0.55, 0.35, 0.2), 0.8))
box("bed", (2.1, 0.0, 0.25), (1.6, 2.1, 0.5), M["bed"])
box("pillow", (2.1, 0.85, 0.58), (1.2, 0.35, 0.16), M["sheet"])

# dresser on a pivot at its front-bottom edge (pivot kept static; verifier 2026-12-01: no tip on a SKU-tagged product)
bpy.ops.object.empty_add(location=(0, 0.5, 0.0)); piv = bpy.context.object; piv.name = "pivot"
def kid(o):
    o.parent = piv; o.matrix_parent_inverse = piv.matrix_world.inverted(); return o
kid(box("carcass", (0, 0.76, 0.66), (1.0, 0.5, 1.2), M["dresser"]))
kid(box("top", (0, 0.75, 1.275), (1.06, 0.54, 0.03), M["dresser"]))
for x in (-0.46, 0.46):
    for y in (0.53, 0.98): kid(box(f"foot{x}{y}", (x, y, 0.03), (0.05, 0.05, 0.06), M["dresser"]))
drawers = []
for i, z in enumerate((0.22, 0.5, 0.78, 1.06)):
    fr_ = box(f"drawer{i}", (0, 0.505, z), (0.94, 0.03, 0.25), M["dresser"])
    for kx in (-0.25, 0.25):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.022, location=(kx, 0.48, z)); k = bpy.context.object
        k.data.materials.append(M["knob"]); k.parent = fr_; k.matrix_parent_inverse = fr_.matrix_world.inverted()
    sides = box(f"drawerbox{i}", (0, 0.72, z - 0.01), (0.9, 0.42, 0.2), M["dresser"])
    sides.parent = fr_; sides.matrix_parent_inverse = fr_.matrix_world.inverted()
    kid(fr_); drawers.append(fr_)
# tags: fictional SKU (white) on the side
sku = kid(box("skutag", (0.505, 0.62, 0.95), (0.01, 0.2, 0.09), M["sheet"]))
skt = text(T.get("sku", "DRS-24-WHT"), (0.512, 0.62, 0.935), 0.034, M["ink"], rot=(math.radians(90), 0, math.radians(90)))
kid(skt)
if T.get("prop") == "toybox":
    # optional fictional toy package on the dresser top; the SKU moves to its front (no verdict marks on it)
    sku.hide_render = True; skt.hide_render = True
    tb = mat("toybox", (0.75, 0.08, 0.05), 0.6); lid = mat("toylid", (0.98, 0.78, 0.2), 0.5)
    kid(box("toybox", (0.3, 0.78, 1.42), (0.36, 0.24, 0.26), tb))
    kid(box("toyband", (0.3, 0.78, 1.51), (0.365, 0.245, 0.06), lid))
    kid(box("toylabel", (0.3, 0.657, 1.39), (0.26, 0.004, 0.08), M["sheet"]))
    kid(text(T.get("sku", "TOY-24-BLK"), (0.3, 0.653, 1.375), 0.034, M["ink"]))
    for i, (bx, col) in enumerate(((0.1, (0.2, 0.45, 0.85)), (0.16, (0.25, 0.7, 0.35)))):
        kid(box(f"block{i}", (bx + 0.05, 0.62, 1.32), (0.05, 0.05, 0.05), mat(f"blk{i}", col, 0.5)))
# rule sheet on top: title + lines that pop in per scene (doc_lines)
doc = box("doc", (-0.12, 0.74, 1.293), (0.46, 0.4, 0.004), M["paper"], rot=(0, 0, math.radians(6)))
kid(doc)
def on_doc(body, y_local, size, m, align="LEFT", x_local=-0.19):
    o = text(body, (0, 0, 0), size, m, rot=(0, 0, 0), align=align)
    o.parent = doc; o.matrix_parent_inverse.identity()
    o.scale = (1 / 0.46, 1 / 0.4, 1 / 0.004); o.location = (x_local / 0.46, y_local / 0.4, 0.6)
    return o
on_doc(T.get("doc_title", "16 CFR 1261"), 0.13, 0.05, M["ink"])
for k, (body, sc_i) in enumerate(T.get("doc_lines", [])):
    o = on_doc(body, 0.055 - k * 0.062, 0.031, M["dgreen"])
    vis(o, [(1, False), (F(t[sc_i] + 0.35), True)])

# scene 4: drawers slide out; the dresser stays still (verifier 2026-12-01: no tip on a SKU-tagged product)
a = t[3]
for i, d in enumerate(drawers):
    y0 = d.location.y
    for fr, dy in ((F(a + 0.1 + 0.12 * i), 0.0), (F(a + 0.6 + 0.12 * i), -0.3)):
        d.location.y = y0 + dy; d.keyframe_insert("location", index=1, frame=fr)

# ---------- lighting: warm room practicals + cool window ----------
bpy.ops.object.light_add(type="AREA", location=(-1.6, 0.6, 1.7)); wl = bpy.context.object
wl.data.energy = 90; wl.data.size = 1.0; wl.data.color = (0.55, 0.68, 1.0); wl.rotation_euler = (math.radians(-90), 0, 0)
bpy.ops.object.light_add(type="AREA", location=(0.6, -1.2, 2.8)); kl = bpy.context.object
kl.data.energy = 90; kl.data.size = 1.6; kl.data.color = (1.0, 0.8, 0.6); kl.rotation_euler = (math.radians(30), 0, math.radians(20))
bpy.ops.object.light_add(type="POINT", location=(1.6, 0.6, 1.4)); pl = bpy.context.object
pl.data.energy = 40; pl.data.color = (1.0, 0.7, 0.4); pl.data.shadow_soft_size = 0.3
bpy.ops.object.light_add(type="AREA", location=(0.1, 0.3, 2.0)); dl = bpy.context.object  # soft light on the sheet
dl.data.energy = 10; dl.data.size = 0.8
w = bpy.data.worlds.new("night"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.03, 0.04, 0.08, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0

# ---------- camera: wide -> push-in -> over the sheet -> 3/4 side while the drawers open -> pull back ----------
bpy.ops.object.empty_add(location=(0, 0.6, 0.8)); tgt = bpy.context.object
bpy.ops.object.camera_add(location=(1.6, -3.2, 1.6)); cam = bpy.context.object; sc.camera = cam
cam.data.dof.use_dof = True; cam.data.dof.focus_object = tgt; cam.data.dof.aperture_fstop = 4.0
c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
doc_c = (-0.12, 0.74, 1.29)
keys = [
    (t[0], (1.3, -3.4, 1.5), (0, 0.6, 0.75), 26),
    (t[1] - 0.2, (0.7, -2.0, 1.45), (0, 0.6, 0.8), 28),
    (t[1] + 0.9, (-0.1, 0.3, 2.05), doc_c, 34),
    (t[3] - 0.1, (-0.12, 0.34, 2.0), doc_c, 35),
    (t[3] + 0.5, (1.2, -2.3, 1.3), (0, 0.55, 0.7), 28),
    (t[4] - 0.1, (1.25, -2.4, 1.32), (0, 0.55, 0.7), 28),
    (t[4] + 1.5, (0.2, -3.8, 2.4), (0, 0.6, 0.85), 24),
    (t[5], (0.2, -4.0, 2.5), (0, 0.6, 0.85), 24),
]
for sec, cl, tl, lens in keys:
    fr = F(sec); cam.location = cl; tgt.location = tl; cam.data.lens = lens
    cam.keyframe_insert("location", frame=fr); tgt.keyframe_insert("location", frame=fr)
    cam.data.keyframe_insert("lens", frame=fr)
# ---------- render ----------
sc.render.image_settings.file_format = "PNG"
if "--still" in args:
    for s in [float(x) for x in args[args.index("--still") + 1:]]:
        sc.frame_set(F(s)); sc.render.filepath = os.path.join(OUT, f"still_{s:05.2f}.png")
        bpy.ops.render.render(write_still=True)
else:
    a = int(args[args.index("--from") + 1]) if "--from" in args else sc.frame_start
    b = int(args[args.index("--to") + 1]) if "--to" in args else sc.frame_end
    sc.frame_start, sc.frame_end = a, b
    sc.render.filepath = os.path.join(OUT, "f_"); sc.render.use_overwrite = False; sc.render.use_placeholder = True
    bpy.ops.render.render(animation=True)
print("DONE", OUT)
