"""Modelos procedurales de transportadores Roca (Z arriba, metros) -> GLB.
blender -b --factory-startup --python modelos_transportadores.py -- <salida_dir> [modelo ...]
Nombres de objetos en MAYUSCULAS: render.py asigna material por nombre
(ESTRUCTURA->frame, TAPA->accent, CORREA->goma, MOTORREDUCTOR->motor, CANO/EJE->acero,
GRANEL->granel, CAJA CARTON->carton, CANGILON->accent por cfg, GANCHO->acero por cfg)."""
import bpy, bmesh, sys, os, math, random
from mathutils import Vector, Matrix

argv = sys.argv[sys.argv.index("--") + 1:]
OUTD = os.path.expanduser(argv[0])
PEDIDOS = argv[1:]
os.makedirs(OUTD, exist_ok=True)
random.seed(7)

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def link(name, bm):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    return ob

def box(name, c, s, rot=None):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector(s), verts=bm.verts)
    if rot is not None:
        bmesh.ops.rotate(bm, cent=Vector((0, 0, 0)), matrix=rot, verts=bm.verts)
    bmesh.ops.translate(bm, vec=Vector(c), verts=bm.verts)
    return link(name, bm)

def cyl(name, p1, p2, r, seg=32, cap=True):
    p1, p2 = Vector(p1), Vector(p2); d = p2 - p1; L = d.length
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=cap, segments=seg, radius1=r, radius2=r, depth=L)
    q = Vector((0, 0, 1)).rotation_difference(d.normalized())
    bmesh.ops.rotate(bm, cent=Vector((0, 0, 0)), matrix=q.to_matrix(), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(p1 + p2) / 2, verts=bm.verts)
    return link(name, bm)

def tube(name, p1, p2, r, t, seg=32):
    """cilindro hueco (caño)"""
    p1, p2 = Vector(p1), Vector(p2); d = p2 - p1; L = d.length
    bm = bmesh.new()
    for rr in (r, r - t):
        bmesh.ops.create_cone(bm, cap_ends=False, segments=seg, radius1=rr, radius2=rr, depth=L)
    # tapas anulares
    vs = sorted(bm.verts, key=lambda v: (round(v.co.z, 5), math.atan2(v.co.y, v.co.x)))
    bm.verts.ensure_lookup_table()
    q = Vector((0, 0, 1)).rotation_difference(d.normalized())
    bmesh.ops.rotate(bm, cent=Vector((0, 0, 0)), matrix=q.to_matrix(), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(p1 + p2) / 2, verts=bm.verts)
    return link(name, bm)

def extrude_profile(name, pts, width, axis="Y", closed=True, solid=None, center=(0, 0, 0)):
    """pts: lista (u,v) en el plano perpendicular a axis; se extruye 'width' centrado."""
    bm = bmesh.new()
    def P(u, v, w):
        if axis == "Y": return Vector((u, w, v))
        if axis == "X": return Vector((w, u, v))
    a = [bm.verts.new(P(u, v, -width / 2)) for u, v in pts]
    b = [bm.verts.new(P(u, v, width / 2)) for u, v in pts]
    n = len(pts); rng = range(n) if closed else range(n - 1)
    for i in rng:
        j = (i + 1) % n
        bm.faces.new((a[i], a[j], b[j], b[i]))
    if closed:
        bm.faces.new(list(reversed(a))); bm.faces.new(b)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.translate(bm, vec=Vector(center), verts=bm.verts)
    ob = link(name, bm)
    if solid:
        m = ob.modifiers.new("s", "SOLIDIFY"); m.thickness = solid; m.offset = 0
    return ob

def belt_loop(name, x0, x1, z, R, width, t=0.012, seg=24):
    """correa sin fin alrededor de dos tambores (eje Y) de radio R en x0 y x1 a altura z."""
    pts = []
    pts.append((x0, z + R)); pts.append((x1, z + R))
    for i in range(1, seg):
        a = math.pi / 2 - math.pi * i / seg
        pts.append((x1 + R * math.cos(a), z + R * math.sin(a)))
    pts.append((x1, z - R)); pts.append((x0, z - R))
    for i in range(1, seg):
        a = -math.pi / 2 - math.pi * i / seg
        pts.append((x0 + R * math.cos(a), z + R * math.sin(a)))
    bm = bmesh.new()
    a = [bm.verts.new((u, -width / 2, v)) for u, v in pts]
    b = [bm.verts.new((u, width / 2, v)) for u, v in pts]
    n = len(pts)
    for i in range(n):
        j = (i + 1) % n; bm.faces.new((a[i], a[j], b[j], b[i]))
    ob = link(name, bm)
    m = ob.modifiers.new("s", "SOLIDIFY"); m.thickness = t; m.offset = 1
    return ob

def transform(obs, M):
    for o in obs:
        o.matrix_world = M @ o.matrix_world

def apply_all():
    bpy.ops.object.select_all(action="SELECT")
    obs = list(bpy.context.scene.objects)
    bpy.context.view_layer.objects.active = obs[0]
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

def heap(name, x0, x1, base_w, h, zb, axis_pts=14, rough=0.25):
    """montón de material a granel a lo largo de X sobre una base de ancho base_w a altura zb."""
    bm = bmesh.new()
    nx = max(8, int((x1 - x0) / 0.08)); ny = 10
    rows = []
    for i in range(nx + 1):
        x = x0 + (x1 - x0) * i / nx
        taper = min(1.0, (i / nx) / 0.06, (1 - i / nx) / 0.06)
        row = []
        for j in range(ny + 1):
            y = -base_w / 2 + base_w * j / ny
            yy = 2 * y / base_w
            zz = h * taper * max(0.0, 1 - yy * yy) * (1 + rough * (random.random() - 0.5))
            row.append(bm.verts.new((x, y, zb + max(0.002, zz))))
        rows.append(row)
    for i in range(nx):
        for j in range(ny):
            bm.faces.new((rows[i][j], rows[i + 1][j], rows[i + 1][j + 1], rows[i][j + 1]))
    return link(name, bm)

def motor(prefix, c, axis="Y", L=0.45, r=0.11):
    """motorreductor simple: motor cilindrico + caja reductora"""
    c = Vector(c)
    d = Vector((0, 1, 0)) if axis == "Y" else Vector((1, 0, 0))
    obs = [box(prefix + " MOTORREDUCTOR CAJA", c, (0.26, 0.22, 0.26)),
           cyl(prefix + " MOTORREDUCTOR MOTOR", c + d * 0.13, c + d * (0.13 + L), r),
           cyl(prefix + " MOTORREDUCTOR VENTILADOR", c + d * (0.13 + L), c + d * (0.17 + L), r * 0.9)]
    return obs

def legs_frame(prefix, xs, y_half, z_top, pw=0.06):
    obs = []
    for x in xs:
        for sy in (-1, 1):
            obs.append(box(prefix + " ESTRUCTURA PATA", (x, sy * y_half, z_top / 2), (pw, pw, z_top)))
        obs.append(box(prefix + " ESTRUCTURA TRAVESANO", (x, 0, z_top * 0.25), (pw * 0.8, 2 * y_half, pw * 0.8)))
    return obs

LOGO = os.path.expanduser("~/renders/src/logo/logo_x4.png")
LOGO_B = os.path.expanduser("~/renders/src/logo/logo_x4_blanco.png")
def decal(c, w, blanco=False, normal="-Y"):
    """calco del logo en un plano vertical que mira a -Y (o -X)."""
    h = w * 600 / 1480; c = Vector(c)
    if normal == "-Y":
        r, u, n = Vector((1, 0, 0)), Vector((0, 0, 1)), Vector((0, -1, 0))
    else:
        r, u, n = Vector((0, -1, 0)), Vector((0, 0, 1)), Vector((-1, 0, 0))
    c = c + n * 0.002
    vs = [c - r * w / 2 - u * h / 2, c + r * w / 2 - u * h / 2, c + r * w / 2 + u * h / 2, c - r * w / 2 + u * h / 2]
    me = bpy.data.meshes.new("DECAL_LOGO"); me.from_pydata(vs, [], [(0, 1, 2, 3)]); me.update()
    uvl = me.uv_layers.new()
    for i, uv in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uvl.data[i].uv = uv
    ob = bpy.data.objects.new("DECAL_LOGO", me); bpy.context.scene.collection.objects.link(ob)
    m = bpy.data.materials.new("logo_b" if blanco else "logo"); m.use_nodes = True
    nt = m.node_tree; bsdf = nt.nodes["Principled BSDF"]
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(LOGO_B if blanco else LOGO)
    nt.links.new(tx.outputs["Color"], bsdf.inputs["Base Color"]); nt.links.new(tx.outputs["Alpha"], bsdf.inputs["Alpha"])
    bsdf.inputs["Roughness"].default_value = 0.45
    try: m.surface_render_method = "BLENDED"
    except Exception: pass
    me.materials.append(m)
    return ob

def export(name):
    apply_all()
    path = os.path.join(OUTD, name + ".glb")
    bpy.ops.export_scene.gltf(filepath=path, export_format="GLB", export_apply=True)
    print("EXPORT", path, flush=True)

# ------------------------------------------------------------------ cinta plana
def cinta_plana():
    reset()
    L, W, H, R = 4.0, 0.6, 0.85, 0.085
    x0, x1 = -L / 2, L / 2
    # largueros
    for sy in (-1, 1):
        box("BASTIDOR ESTRUCTURA LARGUERO", (0, sy * (W / 2 + 0.06), H - 0.02), (L + 0.1, 0.05, 0.16))
    legs_frame("PLANA", [x0 + 0.25, 0, x1 - 0.25], W / 2 + 0.06, H - 0.1)
    # cama de apoyo
    box("CAMA APOYO GALV", (0, 0, H + R - 0.012), (L - 0.15, W - 0.02, 0.006))
    # tambores
    for x in (x0, x1):
        cyl("TAMBOR CANO", (x, -W / 2 - 0.02, H), (x, W / 2 + 0.02, H), R)
        cyl("EJE TAMBOR", (x, -W / 2 - 0.12, H), (x, W / 2 + 0.12, H), 0.022)
        for sy in (-1, 1):
            box("CHUMACERA SOPORTE", (x, sy * (W / 2 + 0.11), H), (0.11, 0.04, 0.09))
    # rodillos de retorno
    for x in [x0 + 0.6 + i * 0.9 for i in range(4)]:
        cyl("RODILLO RETORNO CANO", (x, -W / 2, H - R - 0.045), (x, W / 2, H - R - 0.045), 0.03)
    belt_loop("CORREA BANDA GOMA", x0, x1, H, R + 0.001, W - 0.04, t=0.01)
    # laterales de contencion (bajos)
    for sy in (-1, 1):
        box("LATERAL TAPA", (0, sy * (W / 2 - 0.005), H + R + 0.06), (L - 0.4, 0.01, 0.1))
    # motor en tambor de cabeza + guarda
    motor("PLANA", (x1, W / 2 + 0.24, H), "Y")
    box("GUARDA TAPA TRANSMISION", (x1, W / 2 + 0.17, H), (0.3, 0.06, 0.3))
    # cajas sobre la banda
    for i, x in enumerate([-1.3, -0.3, 0.7]):
        s = (0.42, 0.34, 0.28) if i % 2 == 0 else (0.36, 0.3, 0.24)
        box("CAJA CARTON", (x, 0.0, H + R + 0.012 + s[2] / 2), s)
    decal((-0.9, -(W / 2 + 0.06) - 0.025, H - 0.02), 0.34, blanco=True)
    export("cinta_plana")

# ------------------------------------------------------------------ cinta en artesa
def troughed_profile(Wb, ang, zb):
    """perfil (y,z) de banda en artesa con 3 rodillos: centro plano Wb/3 y alas a 'ang'."""
    c = Wb / 3; a = math.radians(ang)
    return [(-c / 2 - c * math.cos(a), zb + c * math.sin(a)), (-c / 2, zb), (c / 2, zb), (c / 2 + c * math.cos(a), zb + c * math.sin(a))]

def cinta_artesa():
    reset()
    L, Wb, H, R, ang = 6.0, 0.8, 1.0, 0.16, 30
    x0, x1 = -L / 2, L / 2
    c = Wb / 3; a = math.radians(ang)
    half = c / 2 + c * math.cos(a) + 0.12
    for sy in (-1, 1):
        box("BASTIDOR ESTRUCTURA LARGUERO", (0, sy * half, H - 0.05), (L + 0.2, 0.06, 0.18))
    legs_frame("ARTESA", [x0 + 0.3, x0 + 2.2, x1 - 2.2, x1 - 0.3], half, H - 0.14)
    zb = H + 0.05
    # estaciones trio
    for x in [x0 + 0.45 + i * 0.6 for i in range(10)]:
        box("ESTACION SOPORTE ESTRUCTURA", (x, 0, zb - 0.07), (0.06, 2 * half, 0.04))
        cyl("RODILLO CARGA CANO", (x, -c / 2 + 0.01, zb - 0.033), (x, c / 2 - 0.01, zb - 0.033), 0.033)
        for sy in (-1, 1):
            p1 = Vector((x, sy * (c / 2 + 0.02), zb - 0.033)); dv = Vector((0, sy * math.cos(a), math.sin(a)))
            cyl("RODILLO CARGA CANO", p1, p1 + dv * (c - 0.03), 0.033)
            box("ESTACION SOPORTE ESTRUCTURA", (x, sy * (c / 2 + c * math.cos(a) * 0.6 + 0.04), zb), (0.04, 0.04, 0.2))
    # banda carga en artesa
    prof = troughed_profile(Wb, ang, zb)
    pts = [(u, v) for u, v in prof]
    bm = bmesh.new()
    A = [bm.verts.new((x0, y, z)) for y, z in pts]; B = [bm.verts.new((x1, y, z)) for y, z in pts]
    for i in range(len(pts) - 1):
        bm.faces.new((A[i], A[i + 1], B[i + 1], B[i]))
    ob = link("CORREA BANDA CARGA", bm); m = ob.modifiers.new("s", "SOLIDIFY"); m.thickness = 0.012; m.offset = 1
    # retorno plano
    box("CORREA BANDA RETORNO", (0, 0, H - R - 0.1), (L, Wb, 0.012))
    for x in [x0 + 0.8 + i * 1.5 for i in range(4)]:
        cyl("RODILLO RETORNO CANO", (x, -Wb / 2 - 0.04, H - R - 0.14), (x, Wb / 2 + 0.04, H - R - 0.14), 0.033)
    # tambores cabeza y cola
    for x in (x0, x1):
        cyl("TAMBOR CANO", (x, -Wb / 2 - 0.03, (zb + H - R - 0.1) / 2), (x, Wb / 2 + 0.03, (zb + H - R - 0.1) / 2), (zb - (H - R - 0.1)) / 2)
    # granel sobre la banda (corte: dejamos ver el perfil al final)
    heap("GRANEL ARENA", x0 + 0.9, x1 - 0.35, Wb * 0.82, 0.16, zb + 0.03, rough=0.35)
    # tolva de carga y faldones
    xt = x0 + 0.55
    bm = bmesh.new()
    top = [(-0.45, -0.45), (0.45, -0.45), (0.45, 0.45), (-0.45, 0.45)]
    bot = [(-0.3, -0.18), (0.3, -0.18), (0.3, 0.18), (-0.3, 0.18)]
    T = [bm.verts.new((xt + u, v, zb + 0.75)) for u, v in top]; Bv = [bm.verts.new((xt + u, v, zb + 0.25)) for u, v in bot]
    for i in range(4):
        j = (i + 1) % 4; bm.faces.new((T[i], T[j], Bv[j], Bv[i]))
    ob = link("TOLVA TAPA", bm); m = ob.modifiers.new("s", "SOLIDIFY"); m.thickness = 0.006
    for sy in (-1, 1):
        box("FALDON GOMA", (xt + 0.35, sy * 0.2, zb + 0.15), (1.1, 0.012, 0.2))
    # capota/guarda del cabezal y motor
    box("CAPOTA TAPA CABEZAL", (x1 + 0.05, 0, zb + 0.1), (0.5, Wb + 0.2, 0.08))
    motor("ARTESA", (x1, half + 0.22, (zb + H - R - 0.1) / 2), "Y", L=0.5, r=0.13)
    box("RASPADOR CHAPA ANTIDESG", (x1 + 0.18, 0, H - R - 0.02), (0.03, Wb, 0.12), Matrix.Rotation(math.radians(30), 3, "Y"))
    decal((0.6, -half - 0.03, H - 0.05), 0.38, blanco=True)
    export("cinta_artesa")

# ------------------------------------------------------------------ cinta chevron inclinada
def cinta_chevron():
    reset()
    L, W, R, ang = 5.0, 0.6, 0.1, 25
    objs_before = set()
    x0, x1 = 0.0, L
    H = 0.0
    for sy in (-1, 1):
        box("BASTIDOR ESTRUCTURA LARGUERO", (L / 2, sy * (W / 2 + 0.07), H - 0.02), (L + 0.15, 0.05, 0.18))
    for x in (x0, x1):
        cyl("TAMBOR CANO", (x, -W / 2 - 0.02, H), (x, W / 2 + 0.02, H), R)
        cyl("EJE TAMBOR", (x, -W / 2 - 0.13, H), (x, W / 2 + 0.13, H), 0.025)
    belt_loop("CORREA BANDA GOMA", x0, x1, H, R + 0.001, W - 0.04, t=0.01)
    # nervios chevron: V cada 0.3 m
    for i in range(int((L - 0.3) / 0.3)):
        xc = 0.25 + i * 0.3
        for sy in (-1, 1):
            rot = Matrix.Rotation(math.radians(sy * 28), 3, "Z")
            box("CORREA NERVIO CHEVRON GOMA", (xc + 0.06, sy * 0.12, H + R + 0.02), (0.025, 0.27, 0.03), rot)
    # material retenido entre nervios
    for i in range(int((L - 0.9) / 0.3)):
        xc = 0.45 + i * 0.3
        heap("GRANEL ARENA", xc - 0.1, xc + 0.12, W * 0.62, 0.05, H + R + 0.008, rough=0.5)
    for x in [0.5 + i * 1.0 for i in range(5)]:
        cyl("RODILLO RETORNO CANO", (x, -W / 2, H - R - 0.05), (x, W / 2, H - R - 0.05), 0.03)
    for sy in (-1, 1):
        box("LATERAL TAPA", (L / 2 - 0.1, sy * (W / 2 - 0.01), H + R + 0.09), (L - 0.6, 0.01, 0.14))
    motor("CHEVRON", (x1, W / 2 + 0.25, H), "Y", L=0.42, r=0.11)
    box("GUARDA TAPA TRANSMISION", (x1, W / 2 + 0.17, H), (0.32, 0.06, 0.32))
    decal((L * 0.42, -(W / 2 + 0.07) - 0.025, H - 0.02), 0.36, blanco=True)
    # inclinar todo y apoyar
    M = Matrix.Translation((0, 0, 0.55)) @ Matrix.Rotation(math.radians(ang), 4, "Y").inverted()
    # rotar en -ang alrededor de Y levanta el extremo x1
    M = Matrix.Translation((0, 0, 0.55)) @ Matrix.Rotation(-math.radians(ang), 4, "Y")
    transform(list(bpy.context.scene.objects), M)
    # patas verticales
    for x in (0.4, L * 0.5, L - 0.4):
        xx = x * math.cos(math.radians(ang)); zz = 0.55 + x * math.sin(math.radians(ang)) - 0.1
        for sy in (-1, 1):
            box("ESTRUCTURA PATA", (xx, sy * (W / 2 + 0.07), zz / 2), (0.06, 0.06, zz))
        box("ESTRUCTURA TRAVESANO", (xx, 0, zz * 0.3), (0.05, W + 0.14, 0.05))
    # tolva de carga abajo y tolva receptora arriba
    xt = 0.35
    bm = bmesh.new()
    T = [bm.verts.new((xt + u, v, 1.25)) for u, v in [(-0.4, -0.4), (0.4, -0.4), (0.4, 0.4), (-0.4, 0.4)]]
    Bv = [bm.verts.new((xt + u, v, 0.85)) for u, v in [(-0.2, -0.18), (0.2, -0.18), (0.2, 0.18), (-0.2, 0.18)]]
    for i in range(4):
        j = (i + 1) % 4; bm.faces.new((T[i], T[j], Bv[j], Bv[i]))
    ob = link("TOLVA TAPA", bm); m = ob.modifiers.new("s", "SOLIDIFY"); m.thickness = 0.006
    export("cinta_chevron")

# ------------------------------------------------------------------ transportador de rodillos
def ibeam(name, c, L, h=0.2, b=0.1, tw=0.008, tf=0.012):
    x, y, z = c
    return [box(name, (x, y, z + tf / 2), (L, b, tf)), box(name, (x, y, z + h / 2), (L, tw, h - 2 * tf)), box(name, (x, y, z + h - tf / 2), (L, b, tf))]

def rodillos(gravedad=False):
    reset()
    L, W, H = 6.0, 0.6, 0.75
    pitch = 0.4 if not gravedad else 0.2
    rr = 0.06 if not gravedad else 0.035
    for sy in (-1, 1):
        box("BASTIDOR ESTRUCTURA LARGUERO", (0, sy * (W / 2 + 0.05), H), (L, 0.08, 0.2 if not gravedad else 0.12))
    legs_frame("ROD", [-L / 2 + 0.3, -L / 6, L / 6, L / 2 - 0.3], W / 2 + 0.05, H - 0.1, pw=0.08)
    n = int(L / pitch)
    for i in range(n):
        x = -L / 2 + pitch / 2 + i * pitch
        cyl("RODILLO CANO", (x, -W / 2, H + 0.05), (x, W / 2, H + 0.05), rr)
        cyl("EJE RODILLO", (x, -W / 2 - 0.05, H + 0.05), (x, W / 2 + 0.05, H + 0.05), 0.012 if gravedad else 0.02)
    top = H + 0.05 + rr
    if not gravedad:
        box("GUARDA TAPA CADENA", (0, -W / 2 - 0.13, H + 0.05), (L, 0.06, 0.22))
        motor("ROD", (L / 2 - 0.4, -W / 2 - 0.4, H - 0.3), "Y", L=0.4, r=0.12)
        ibeam("CARGA VIGA ANTIDESG", (-0.6, 0, top), 3.6, h=0.3, b=0.15)
        cyl("CARGA CANO ACERO", (1.6, -0.15, top + 0.11), (2.9, -0.15, top + 0.11), 0.11)
        box("CARGA CHAPA ANTIDESG", (2.25, 0.16, top + 0.01), (1.3, 0.25, 0.02))
        decal((-1.8, -W / 2 - 0.13 - 0.03, H + 0.05), 0.42, blanco=True)
    else:
        for sy in (-1, 1):
            box("GUIA LATERAL GALV", (0, sy * (W / 2 + 0.05), top + 0.06), (L - 0.1, 0.02, 0.04))
        for x, s_ in ((-1.8, (0.5, 0.42, 0.32)), (-0.6, (0.45, 0.38, 0.28)), (0.7, (0.5, 0.42, 0.3))):
            box("CAJA CARTON", (x, 0, top + s_[2] / 2), s_)
        box("BANDEJA CHAPA GALV", (1.9, 0, top + 0.03), (0.7, 0.5, 0.06))
        decal((-1.2, -W / 2 - 0.05 - 0.04, H), 0.3, blanco=False)
        # leve pendiente
        transform(list(bpy.context.scene.objects), Matrix.Rotation(math.radians(2.0), 4, "Y"))
        for o in bpy.context.scene.objects:
            o.location.z += 0.0
    export("transportador_rodillos_gravedad" if gravedad else "transportador_rodillos")

def rodillos_gravedad():
    rodillos(gravedad=True)

def artesa_corte():
    """tramo corto de cinta en artesa para mostrar el perfil: estacion trio + retorno + granel"""
    reset()
    L, Wb, H, ang = 1.8, 0.8, 1.0, 30
    c = Wb / 3; a = math.radians(ang); half = c / 2 + c * math.cos(a) + 0.12
    zb = H + 0.05
    for sy in (-1, 1):
        box("BASTIDOR ESTRUCTURA LARGUERO", (0, sy * half, H - 0.05), (L, 0.06, 0.18))
    legs_frame("ARTESAC", [-L / 2 + 0.2, L / 2 - 0.2], half, H - 0.14)
    for x in (-0.6, 0.0, 0.6):
        box("ESTACION SOPORTE ESTRUCTURA", (x, 0, zb - 0.07), (0.06, 2 * half, 0.04))
        cyl("RODILLO CARGA CANO", (x, -c / 2 + 0.01, zb - 0.033), (x, c / 2 - 0.01, zb - 0.033), 0.033)
        for sy in (-1, 1):
            p1 = Vector((x, sy * (c / 2 + 0.02), zb - 0.033)); dv = Vector((0, sy * math.cos(a), math.sin(a)))
            cyl("RODILLO CARGA CANO", p1, p1 + dv * (c - 0.03), 0.033)
            box("ESTACION SOPORTE ESTRUCTURA", (x, sy * (c / 2 + c * math.cos(a) * 0.6 + 0.04), zb), (0.04, 0.04, 0.2))
    prof = troughed_profile(Wb, ang, zb)
    bm = bmesh.new()
    A = [bm.verts.new((-L / 2, y, z)) for y, z in prof]; B = [bm.verts.new((L / 2, y, z)) for y, z in prof]
    for i in range(len(prof) - 1):
        bm.faces.new((A[i], A[i + 1], B[i + 1], B[i]))
    ob = link("CORREA BANDA CARGA", bm); m = ob.modifiers.new("s", "SOLIDIFY"); m.thickness = 0.012; m.offset = 1
    # granel con seccion en canal (perfil cortado en el extremo)
    zc = zb + 0.012
    sec = [(-c / 2 - c * math.cos(a) * 0.85, zc + c * math.sin(a) * 0.85)] + [(y, zc + max(0.0, 0.17 * (1 - (y / (c * 1.25)) ** 2))) for y in [ -c * 1.1 + i * (2.2 * c) / 12 for i in range(13)]] + [(c / 2 + c * math.cos(a) * 0.85, zc + c * math.sin(a) * 0.85), (c / 2, zc), (-c / 2, zc)]
    extrude_profile("GRANEL ARENA", sec, L - 0.05, axis="X", closed=True)
    box("CORREA BANDA RETORNO", (0, 0, H - 0.25), (L, Wb, 0.012))
    cyl("RODILLO RETORNO CANO", (0, -Wb / 2 - 0.04, H - 0.29), (0, Wb / 2 + 0.04, H - 0.29), 0.033)
    decal((0.35, -half - 0.03, H - 0.05), 0.36, blanco=True)
    export("artesa_corte")

# ------------------------------------------------------------------ sinfin con corte
def helix_flight(name, x0, x1, r_in, r_out, pitch, t=0.008, steps_per_turn=48):
    turns = (x1 - x0) / pitch; N = int(turns * steps_per_turn)
    bm = bmesh.new(); prev = None
    for i in range(N + 1):
        th = 2 * math.pi * i / steps_per_turn; x = x0 + pitch * i / steps_per_turn
        vi = bm.verts.new((x, r_in * math.cos(th), r_in * math.sin(th)))
        vo = bm.verts.new((x, r_out * math.cos(th), r_out * math.sin(th)))
        if prev:
            bm.faces.new((prev[0], prev[1], vo, vi))
        prev = (vi, vo)
    ob = link(name, bm); m = ob.modifiers.new("s", "SOLIDIFY"); m.thickness = t; m.offset = 0
    return ob

def sinfin():
    reset()
    L, D, Hc = 4.0, 0.35, 0.9   # largo, diametro espira, altura eje
    r = D / 2; x0, x1 = -L / 2, L / 2
    # canaleta en U: fondo semicircular + laterales; con corte -> tapa solo en 1/3
    seg = 24; pts = []
    rr = r + 0.02
    pts.append((-rr, Hc + 0.18))
    for i in range(seg + 1):
        a = math.pi + math.pi * i / seg
        pts.append((rr * math.cos(a), Hc + rr * math.sin(a)))
    pts.append((rr, Hc + 0.18))
    # en Y: el perfil es (y,z) extruido en X
    bm = bmesh.new()
    A = [bm.verts.new((x0, y, z)) for y, z in pts]; B = [bm.verts.new((x1, y, z)) for y, z in pts]
    for i in range(len(pts) - 1):
        bm.faces.new((A[i], A[i + 1], B[i + 1], B[i]))
    ob = link("CANALETA U CHAPA", bm); m = ob.modifiers.new("s", "SOLIDIFY"); m.thickness = 0.006; m.offset = -1
    # pestañas y tapa (solo tramo derecho: corte para ver la espira)
    for sy in (-1, 1):
        box("CANALETA PESTANA", (0, sy * (rr + 0.03), Hc + 0.18), (L, 0.06, 0.008))
    box("TAPA CANALETA", (x1 - 0.7, 0, Hc + 0.188), (1.4, 2 * rr + 0.12, 0.008))
    # testeras
    for x in (x0, x1):
        box("TESTERA TAPA", (x, 0, Hc - 0.02), (0.012, 2 * rr + 0.12, 0.45))
        cyl("RODAMIENTO CHUMACERA", (x - 0.06 if x < 0 else x + 0.01, 0, Hc), (x - 0.01 if x < 0 else x + 0.06, 0, Hc), 0.06)
    cyl("EJE SINFIN CANO", (x0 - 0.1, 0, Hc), (x1 + 0.1, 0, Hc), 0.045)
    hf = helix_flight("ESPIRA SINFIN ACERO EJE", x0 + 0.05, x1 - 0.05, 0.045, r - 0.005, D * 0.9)
    hf.location.z = Hc
    # material en el fondo de la canaleta
    bmh = bmesh.new()
    nx = 60; ny = 12
    rows = []
    for i in range(nx + 1):
        x = x0 + 0.1 + (L - 0.2) * i / nx
        fill = 0.35 + 0.1 * math.sin(i * 0.9)
        row = []
        for j in range(ny + 1):
            a = math.pi + math.pi * j / ny
            y = (r + 0.012) * math.cos(a); zfloor = Hc + (r + 0.012) * math.sin(a)
            zs = Hc - r + fill * r * 0.9
            z = max(zfloor + 0.004, min(zs + 0.02 * (random.random() - 0.5), Hc - 0.02))
            row.append(bmh.verts.new((x, y * (0.98 if z > zfloor + 0.004 else 1), z)))
        rows.append(row)
    for i in range(nx):
        for j in range(ny):
            bmh.faces.new((rows[i][j], rows[i + 1][j], rows[i + 1][j + 1], rows[i][j + 1]))
    link("GRANEL ARENA", bmh)
    # boca de carga (sobre la tapa? carga en el tramo izquierdo abierto -> boca sobre la tapa derecha no). Carga a la izq, descarga abajo a la der
    box("BOCA CARGA TAPA", (x0 + 0.35, 0, Hc + 0.38), (0.35, 0.35, 0.4))
    box("BOCA DESCARGA TAPA", (x1 - 0.3, 0, Hc - r - 0.2), (0.3, 0.3, 0.3))
    # soportes
    for x in (x0 + 0.3, 0, x1 - 0.65):
        for sy in (-1, 1):
            box("ESTRUCTURA PATA", (x, sy * (rr + 0.04), (Hc - r) / 2), (0.05, 0.05, Hc - r))
        box("ESTRUCTURA CUNA", (x, 0, Hc - r - 0.02), (0.06, 2 * rr + 0.12, 0.05))
    motor("SINFIN", (x1 + 0.22, 0, Hc), "X", L=0.4, r=0.1)
    decal((x1 - 0.75, -rr - 0.006, Hc + 0.08), 0.36)
    export("sinfin_corte")

# ------------------------------------------------------------------ elevador de cangilones (noria) con corte
def bucket(name, c, up=True, w=0.22):
    """cangilon: perfil en (x,z) extruido en Y"""
    s = 1 if up else -1
    pts = [(0, 0), (0.12, 0), (0.15, 0.08 * s), (0.02, 0.13 * s), (0, 0.13 * s)]
    pts = [(c[0] + u * (1 if up else -1) * (1 if c[0] >= 0 else -1), c[2] + v) for u, v in pts]
    return extrude_profile(name, pts, w, axis="Y", center=(0, c[1], 0), solid=0.006, closed=True)

def noria():
    reset()
    Hn = 4.2; R = 0.25; Wc = 0.34   # altura entre tambores, radio tambor, ancho caja
    zp, zc = 0.6, 0.6 + Hn
    xa, xb = -R, R   # ramal subida (x>0) y bajada (x<0)
    # caja de pie
    box("PIE CAJA TAPA", (0, 0, zp), (1.0, 0.55, 1.0))
    # ramales: dos caños cuadrados; el de subida con ventana de corte
    for xs in (-0.32, 0.32):
        h0, h1 = zp + 0.5, zc - 0.5
        if xs > 0:
            # ramal de subida: 3 paredes (frente abierto entre 2.0 y 4.2 m)
            for (z0, z1) in ((h0, 1.4), (3.9, h1)):
                box("RAMAL CHAPA", (xs, 0, (z0 + z1) / 2), (0.34, 0.4, z1 - z0))
            zc0, zc1 = 1.4, 3.9
            box("RAMAL CHAPA", (xs, 0.2 - 0.003, (zc0 + zc1) / 2), (0.34, 0.006, zc1 - zc0))   # pared trasera
            for sx in (-1, 1):
                box("RAMAL CHAPA", (xs + sx * 0.17, 0, (zc0 + zc1) / 2), (0.006, 0.4, zc1 - zc0))
            # bordes del corte en naranja
            for z in (zc0, zc1):
                box("BORDE CORTE TAPA", (xs, -0.2, z), (0.36, 0.02, 0.02))
        else:
            box("RAMAL CHAPA", (xs, 0, (h0 + h1) / 2), (0.34, 0.4, h1 - h0))
    # cabeza
    box("CABEZA CAJA TAPA", (0, 0, zc), (1.0, 0.55, 0.7))
    bm = bmesh.new(); seg = 16
    pts = [(-0.5, zc + 0.35)] + [(0.5 * math.cos(math.pi - math.pi * i / seg), zc + 0.35 + 0.35 * math.sin(math.pi - math.pi * i / seg)) for i in range(seg + 1)] + [(0.5, zc + 0.35)]
    extrude_profile("CAPOTA CABEZA TAPA", pts, 0.55, axis="Y", closed=True)
    # descarga
    box("CANO DESCARGA TAPA", (0.72, 0, zc - 0.42), (0.6, 0.3, 0.25), Matrix.Rotation(math.radians(35), 3, "Y"))
    # boca de carga en pie
    box("BOCA CARGA TAPA", (-0.75, 0, zp + 0.25), (0.5, 0.3, 0.25), Matrix.Rotation(math.radians(35), 3, "Y"))
    motor("NORIA", (0, 0.42, zc), "Y", L=0.45, r=0.12)
    # adentro: banda y cangilones visibles en el corte (ramal de subida)
    box("CORREA BANDA NORIA", (0.32 - 0.06, 0, (zp + zc) / 2), (0.01, 0.24, zc - zp))
    for i in range(int((3.95 - 1.3) / 0.28)):
        z = 1.3 + i * 0.28
        pts = [(0.27, z), (0.39, z), (0.43, z + 0.08), (0.30, z + 0.14), (0.27, z + 0.14)]
        extrude_profile("CANGILON PLASTICO", pts, 0.22, axis="Y", solid=0.006, closed=False)
        heap("GRANEL ARENA", 0.28, 0.40, 0.18, 0.035, z + 0.06, rough=0.6)
    # bases
    box("ESTRUCTURA BASE", (0, 0, 0.05), (1.2, 0.8, 0.1))
    decal((0, -0.276, zp), 0.62, blanco=True)
    export("noria_corte")

# ------------------------------------------------------------------ monorriel aereo
def monorriel():
    reset()
    Hr = 3.2
    # recorrido: recta de 6 m + curva 180 r=1.2 + recta de vuelta 3 m
    path = []
    for i in range(13): path.append((-3 + i * 0.5, 0))
    for i in range(1, 18):
        a = -math.pi / 2 + math.pi * i / 18
        path.append((3 + 1.2 * math.cos(a), 1.2 + 1.2 * math.sin(a)))
    for i in range(7): path.append((3 - i * 0.5, 2.4))
    # viga I a lo largo del recorrido (segmentos)
    for (xa, ya), (xb, yb) in zip(path[:-1], path[1:]):
        d = Vector((xb - xa, yb - ya, 0)); L = d.length
        rot = Matrix.Rotation(math.atan2(d.y, d.x), 3, "Z")
        c = ((xa + xb) / 2, (ya + yb) / 2)
        box("VIGA RIEL ESTRUCTURA ALA", (c[0], c[1], Hr), (L + 0.01, 0.12, 0.012), rot)
        box("VIGA RIEL ESTRUCTURA ALMA", (c[0], c[1], Hr + 0.09), (L + 0.01, 0.01, 0.18), rot)
        box("VIGA RIEL ESTRUCTURA ALA", (c[0], c[1], Hr + 0.18), (L + 0.01, 0.12, 0.012), rot)
    # porticos
    for (x, y) in ((-2.7, 0), (0.3, 0), (3.0, 1.2), (0.3, 2.4)):
        for dy in (-0.9, 0.9) if True else ():
            pass
        box("ESTRUCTURA COLUMNA", (x, y - 0.0, (Hr + 0.5) / 2), (0.12, 0.12, Hr + 0.5))
        box("ESTRUCTURA MENSULA", (x, y, Hr + 0.4), (0.12, 0.12, 0.12))
        box("ESTRUCTURA COLUMNA", (x, y, Hr + 0.3), (0.05, 0.05, 0.2))
    # carros + ganchos + piezas
    for k, idx in enumerate((2, 6, 10, 22, 32)):
        x, y = path[idx]
        xn, yn = path[idx + 1]
        ang = math.atan2(yn - y, xn - x); rot = Matrix.Rotation(ang, 3, "Z")
        for s in (-1, 1):
            off = rot @ Vector((s * 0.08, 0, 0))
            cyl("CARRO RUEDA ACERO", (x + off.x, y + off.y - 0.08, Hr + 0.035), (x + off.x, y + off.y + 0.08, Hr + 0.035), 0.035)
        box("CARRO CUERPO TAPA", (x, y, Hr - 0.06), (0.25, 0.06, 0.1), rot)
        cyl("GANCHO VARILLA", (x, y, Hr - 0.11), (x, y, Hr - 0.9), 0.012)
        cyl("GANCHO GIRATORIO", (x, y, Hr - 0.86), (x, y, Hr - 0.94), 0.035)
        # pieza colgada (variada)
        if k % 2 == 0:
            box("PIEZA COLGADA ANTIDESG", (x, y, Hr - 1.6), (0.7, 0.08, 1.1), rot)
            cyl("GANCHO CADENA", (x - 0.25 * math.cos(ang), y - 0.25 * math.sin(ang), Hr - 1.05), (x, y, Hr - 0.94), 0.008)
            cyl("GANCHO CADENA", (x + 0.25 * math.cos(ang), y + 0.25 * math.sin(ang), Hr - 1.05), (x, y, Hr - 0.94), 0.008)
        else:
            cyl("PIEZA COLGADA ANTIDESG", (x, y, Hr - 1.0), (x, y, Hr - 1.9), 0.22)
            cyl("PIEZA COLGADA ANTIDESG", (x, y, Hr - 1.9), (x, y, Hr - 1.95), 0.32)
    # motor de arrastre en la curva
    motor("MONORRIEL", (4.4, 1.2, Hr + 0.35), "X", L=0.35, r=0.1)
    box("TABLERO CONTROL CHAPA", (-2.7, -0.17, 1.4), (0.45, 0.2, 0.6))
    decal((-2.7, -0.27, 1.5), 0.36)
    export("monorriel")

# ------------------------------------------------------------------ balanza de cinta (pesaje continuo)
def balanza_cinta():
    """cinta con estacion de pesaje: dos rodillos instrumentados pasantes sobre celdas de carga,
    encoder en el eje del rodillo, cajas de electronica y tablero; banda cerrada en tambores"""
    reset()
    L, W, H = 4.2, 0.8, 1.0
    half = W / 2 + 0.08
    x0, x1 = -L / 2, L / 2
    zr = H + 0.04; r = 0.04; R = 0.12
    zc = zr + r - R
    for sy in (-1, 1):
        box("BASTIDOR ESTRUCTURA LARGUERO", (0, sy * half, H - 0.06), (L + 0.1, 0.06, 0.16))
    legs_frame("BAL", [x0 + 0.3, 0.0, x1 - 0.3], half, H - 0.14)
    # tambores cabeza y cola + motorreductor
    for x in (x0, x1):
        cyl("TAMBOR CANO", (x, -W / 2 - 0.02, zc), (x, W / 2 + 0.02, zc), R)
        cyl("TAMBOR EJE", (x, -half - 0.05, zc), (x, half + 0.05, zc), 0.025)
        for sy in (-1, 1):
            box("SOPORTE TAMBOR ESTRUCTURA", (x, sy * half, zc - 0.08), (0.12, 0.06, 0.2))
    motor("BAL", (x1, half + 0.25, zc), "Y", L=0.45, r=0.11)
    belt_loop("CORREA BANDA", x0, x1, zc, R, W)
    # rodillos de carga comunes y de aproximacion
    for x in (-1.6, -1.0, -0.55, 0.55, 1.0, 1.6):
        box("ESTACION SOPORTE ESTRUCTURA", (x, 0, zr - 0.07), (0.05, 2 * half, 0.04))
        cyl("RODILLO CARGA CANO", (x, -W / 2 - 0.02, zr), (x, W / 2 + 0.02, zr), r)
    # rodillos de retorno
    for x in (-1.3, 0.0, 1.3):
        cyl("RODILLO RETORNO CANO", (x, -W / 2 - 0.02, zc - R - 0.045), (x, W / 2 + 0.02, zc - R - 0.045), 0.035)
    # dos rodillos instrumentados pasantes sobre kits con celdas de carga
    for x in (-0.2, 0.2):
        cyl("RODILLO INSTRUMENTADO EJE", (x, -half - 0.12, zr), (x, half + 0.09, zr), 0.012)
        cyl("RODILLO INSTRUMENTADO CANO", (x, -W / 2 - 0.02, zr), (x, W / 2 + 0.02, zr), r)
        for sy in (-1, 1):
            yk = sy * (half + 0.06)
            box("KIT CHAPA CORREDERA", (x, sy * (half + 0.035), zr - 0.06), (0.22, 0.008, 0.2))
            cyl("RODAMIENTO SOPORTE", (x, yk - 0.025, zr), (x, yk + 0.025, zr), 0.03)
            box("KIT PLANCHUELA SOPORTE", (x, yk, zr - 0.04), (0.2, 0.05, 0.012))
            for dx in (-0.075, 0.075):
                box("CELDA DE CARGA TAPA", (x + dx, yk, zr - 0.075), (0.035, 0.03, 0.055))
            box("KIT SOPORTE ANGULAR ESTRUCTURA", (x, yk, zr - 0.11), (0.22, 0.06, 0.012))
        # encoder acoplado al eje, del lado -Y, con su protector abierto para que se vea
        cyl("ENCODER TAPA", (x, -(half + 0.12), zr), (x, -(half + 0.17), zr), 0.035)
        box("GABINETE ENCODER CHAPA", (x, -(half + 0.145), zr - 0.06), (0.1, 0.07, 0.01))
        box("CAJA UNION GABINETE", (x, -(half + 0.075), zr - 0.28), (0.16, 0.08, 0.12))
    box("SOPORTE CAJAS ESTRUCTURA", (0.0, -(half + 0.03), zr - 0.38), (0.9, 0.01, 0.4))
    box("CAJA ACONDICIONAMIENTO GABINETE", (0.0, -(half + 0.08), zr - 0.48), (0.26, 0.09, 0.15))
    # material a granel: cordon con seccion en monticulo
    heap("GRANEL ARENA", x0 + 0.25, x1 - 0.2, W * 0.62, 0.16, zr + r + 0.012, rough=0.45)
    # tablero con pantalla tactil y botonera
    xt, yt = 1.1, -(half + 0.95)
    box("TABLERO PIE ESTRUCTURA", (xt, yt, 0.55), (0.08, 0.08, 1.1))
    box("TABLERO GABINETE", (xt, yt, 1.35), (0.6, 0.22, 0.75))
    box("PANTALLA TACTIL", (xt - 0.05, yt - 0.112, 1.45), (0.32, 0.006, 0.22))
    for dx in (0.17, 0.24):
        cyl("BOTON TAPA", (xt + dx, yt - 0.11, 1.3), (xt + dx, yt - 0.14, 1.3), 0.018)
    decal((xt - 0.05, yt - 0.113, 1.64), 0.26)
    export("balanza_cinta")

MODELOS = dict(cinta_plana=cinta_plana, cinta_artesa=cinta_artesa, cinta_chevron=cinta_chevron,
               transportador_rodillos=rodillos, transportador_rodillos_gravedad=rodillos_gravedad, artesa_corte=artesa_corte, sinfin_corte=sinfin, noria_corte=noria, monorriel=monorriel, balanza_cinta=balanza_cinta)
for k in (PEDIDOS or MODELOS):
    MODELOS[k]()
