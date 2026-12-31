"""Le système de Koffi en 3D (Blender). python scene.py <sortie> <largeur> <échantillons> [ferme|ouverte ...]
1 unité = 1 cm du boîtier ; d = distance au mur, vers le lecteur (y = -d). Le climatiseur et la porte sont des maquettes, pas à la même échelle."""
import bpy, sys, math, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
OUT, W, SPP, ETATS = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:] or ["ferme", "ouverte"]
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; COL = S.collection
def lin(h):
    h = h.lstrip("#"); v = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in v) + (1,)
_m = {}
def mat(h, r=.45, m=0, e=0, coat=0, bump=0, bois=False, tr=0):
    k = (h, r, m, e, coat, bump, bois, tr)
    if k in _m: return _m[k]
    M = bpy.data.materials.new(h); M.use_nodes = True; nt = M.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(h); b.inputs["Roughness"].default_value = r; b.inputs["Metallic"].default_value = m
    b.inputs["Coat Weight"].default_value = coat; b.inputs["Transmission Weight"].default_value = tr
    if e: b.inputs["Emission Color"].default_value = lin(h); b.inputs["Emission Strength"].default_value = e
    if bois:
        t = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = bois
        n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 1.6; n.inputs["Detail"].default_value = 7; n.inputs["Distortion"].default_value = .6
        rp = nt.nodes.new("ShaderNodeValToRGB"); c = lin(h)
        rp.color_ramp.elements[0].position = .3; rp.color_ramp.elements[1].position = .72
        rp.color_ramp.elements[0].color = tuple(x*.72 for x in c[:3]) + (1,); rp.color_ramp.elements[1].color = tuple(min(1, x*1.12) for x in c[:3]) + (1,)
        nt.links.new(t.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], n.inputs["Vector"]); nt.links.new(n.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[0], b.inputs["Base Color"])
    if bump:
        n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 60; bm = nt.nodes.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = bump; bm.inputs["Distance"].default_value = .02
        nt.links.new(n.outputs[0], bm.inputs["Height"]); nt.links.new(bm.outputs[0], b.inputs["Normal"])
    _m[k] = M; return M
def fini(o, m, parent=None):
    o.data.materials.append(m)
    if parent: o.parent = parent
    return o
def boite(x0, x1, z0, z1, d0, d1, m, b=.06, parent=None, seg=4):
    """pavé : x, z, et distance au mur d0..d1"""
    me = bpy.data.meshes.new("b"); X = (x1-x0)/2; Y = (d1-d0)/2; Z = (z1-z0)/2
    v = [(sx*X, sy*Y, sz*Z) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    me.from_pydata(v, [], [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
    o = bpy.data.objects.new("b", me); COL.objects.link(o); o.location = ((x0+x1)/2, -(d0+d1)/2, (z0+z1)/2)
    if b:
        mo = o.modifiers.new("b", "BEVEL"); mo.width = min(b, X*.98, Y*.98, Z*.98); mo.segments = seg; mo.harden_normals = False
        for p in me.polygons: p.use_smooth = True
        w = o.modifiers.new("n", "WEIGHTED_NORMAL"); w.keep_sharp = True
    return fini(o, m, parent)
def cyl(p, r, h, m, axe="d", parent=None, b=.03, n=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, vertices=n); o = bpy.context.object
    o.location = (p[0], -p[2], p[1]); o.rotation_euler = {"d": (math.pi/2, 0, 0), "x": (0, math.pi/2, 0), "z": (0, 0, 0)}[axe]
    for q in o.data.polygons: q.use_smooth = len(q.vertices) == 4
    if b: mo = o.modifiers.new("b", "BEVEL"); mo.width = b; mo.segments = 3; mo.limit_method = "ANGLE"
    return fini(o, m, parent)
def rr(x0, x1, z0, z1, r, n=10):
    P = []
    for cx, cz, a in ((x1-r, z1-r, 0), (x0+r, z1-r, 90), (x0+r, z0+r, 180), (x1-r, z0+r, 270)):
        P += [(cx+r*math.cos(math.radians(a+90*i/n)), cz+r*math.sin(math.radians(a+90*i/n))) for i in range(n+1)]
    return P
def rond(x, z, r, n=40): return [(x+r*math.cos(2*math.pi*i/n), z+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def plaque(contours, d0, d1, m, b=.05, parent=None):
    """forme plane percée : le premier contour est le bord, les autres sont des trous"""
    c = bpy.data.curves.new("p", "CURVE"); c.dimensions = "2D"; c.fill_mode = "BOTH"; c.extrude = max((d1-d0)/2-b, .001); c.bevel_depth = b; c.bevel_resolution = 2; c.offset = -b
    for P in contours:
        s = c.splines.new("POLY"); s.points.add(len(P)-1); s.use_cyclic_u = True
        for q, (x, z) in zip(s.points, P): q.co = (x, z, 0, 1)
    o = bpy.data.objects.new("p", c); COL.objects.link(o); o.rotation_euler = (math.pi/2, 0, 0); o.location = (0, -(d0+d1)/2, 0)
    return fini(o, m, parent)
def cable(P, r, m, parent=None):
    c = bpy.data.curves.new("c", "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = 5; c.resolution_u = 16
    s = c.splines.new("BEZIER"); s.bezier_points.add(len(P)-1)
    for q, (x, z, d) in zip(s.bezier_points, P): q.co = (x, -d, z); q.handle_left_type = q.handle_right_type = "AUTO"
    o = bpy.data.objects.new("c", c); COL.objects.link(o); return fini(o, m, parent)
def coude(P, k=.7):
    """chemin à angles arrondis : ajoute deux points autour de chaque coin"""
    R = [P[0]]
    for a, b, c in zip(P, P[1:], P[2:]):
        a, b, c = map(Vector, (a, b, c)); u, v = (a-b), (c-b); t = min(k, u.length*.45, v.length*.45)
        R += [tuple(b+u.normalized()*t), tuple(b+(u.normalized()+v.normalized())*t*.28), tuple(b+v.normalized()*t)]
    R.append(P[-1]); return R
def texte(t, x, z, d, h, m, parent=None):
    c = bpy.data.curves.new("t", "FONT"); c.body = t; c.size = h; c.extrude = .004; c.align_x = "CENTER"; c.align_y = "CENTER"
    o = bpy.data.objects.new("t", c); COL.objects.link(o); o.rotation_euler = (math.pi/2, 0, 0); o.location = (x, -d, z); return fini(o, m, parent)

BLANC = mat("F4F5F2", .38, coat=.3); NOIR = mat("16191B", .4); ARG = mat("C9CDD0", .25, 1); OR = mat("D9AE52", .3, 1)
BLEU, BRUN, VIOLET = mat("2F78C4", .4), mat("C4651F", .4), mat("7550B4", .4); VERT = mat("178048", .36, coat=.35, bump=.05); VERT_IN = mat("DDEFE3", .6); COUPE = mat("8FE0AE", .5, e=.35)

# --- pièce ---
boite(-40, 11.2, -1, 24, -1, 0, mat("D3E2E4", .85, bump=.1), 0); boite(17.6, 40, -1, 24, -1, 0, mat("D3E2E4", .85, bump=.1), 0); boite(11.2, 17.6, 16.4, 24, -1, 0, mat("D3E2E4", .85, bump=.1), 0)
for i in range(-14, 15): boite(i*3+.02, i*3+2.98, -1, 0, -9, 40, mat("D9B98F", .5, coat=.25, bois=(1.6, .12, 1.6)), .04)
for a, b in ((-40, 10.5), (18.3, 40)): boite(a, b, 0, 1.1, 0, .3, BLANC, .1)
# --- porte ---
for a, b, c, e in ((10.5, 11.3, 0, 17.1), (17.5, 18.3, 0, 17.1), (11.32, 17.48, 16.3, 17.1)): boite(a, b, c, e, -.6, .45, BLANC, .1)
boite(8, 21, -1, 20, -9, -8.6, mat("BFD3DF", .9, e=.35), 0); boite(8.0, 21, 0, 1.0, -8.6, -8.3, BLANC, .08)
PIV = bpy.data.objects.new("pivot", None); COL.objects.link(PIV); PIV.location = (17.45, -.12, 0)
def P_(o): o.parent = PIV; o.matrix_parent_inverse = PIV.matrix_basis.inverted(); return o
BOIS = mat("C98F58", .45, coat=.3, bois=(2.6, 2.6, .22)); BOIS2 = mat("B97F4B", .5, coat=.2, bois=(2.6, 2.6, .22))
bpy.context.view_layer.update()
P_(plaque([[(11.35, .1), (17.45, .1), (17.45, 16.25), (11.35, 16.25)]] + [rr(12.25, 16.55, a, b, .12) for a, b in ((1.2, 7.0), (8.4, 15.2))], -.15, .4, BOIS, .05))
for a, b in ((1.2, 7.0), (8.4, 15.2)): P_(boite(12.1, 16.7, a-.1, b+.1, -.05, .12, BOIS2, 0)); P_(boite(12.75, 16.05, a+.55, b-.55, 0, .28, BOIS, .14))
P_(cyl((11.85, 7.7, .45), .34, .12, OR)); P_(cyl((11.85, 7.7, .7), .12, .5, OR)); P_(boite(11.75, 13.2, 7.58, 7.82, .85, 1.08, OR, .1))
# contact : capteur fixe sur le cadre, aimant sur la porte
boite(11.6, 13.5, 16.45, 17.0, .45, .95, BLANC, .12); boite(11.72, 13.38, 16.62, 16.83, .95, .97, BLEU, 0)
P_(boite(11.6, 13.5, 15.62, 16.15, .4, .9, BLANC, .12))
# --- climatiseur ---
plaque([rr(-17.6, -7.6, 15.1, 18.6, .55)], 0, 2.5, BLANC, .28); boite(-17.1, -8.1, 14.78, 15.35, .5, 2.42, mat("2B3338", .6), .1)
f = boite(-17.0, -8.2, 14.72, 14.86, 1.7, 3.1, BLANC, .06); f.rotation_euler[0] = math.radians(28); f.location.z -= .25
for i in range(13): boite(-16.7+i*.68, -16.62+i*.68, 14.82, 15.2, .8, 2.2, mat("69757B", .5), 0)
boite(-17.2, -8.0, 16.05, 16.09, 2.49, 2.512, mat("B9C4C2", .5), 0); boite(-9.6, -8.4, 17.55, 17.95, 2.49, 2.51, mat("DDE4E2", .4), 0)
# sonde : tube en inox dans l'air qui sort
cyl((-8.6, 12.75, 3.0), .27, 2.0, ARG, "z", b=.12); cyl((-8.6, 13.95, 3.0), .3, .6, NOIR, "z", b=.06)
# --- boîtier : 15 x 10 x 5 ---
X0, X1, Z0, Z1 = -6.6, 8.4, 4.6, 14.6
plaque([rr(X0, X1, Z0, Z1, .9), rr(X0+.35, X1-.35, Z0+.35, Z1-.35, .6)], .3, 4.55, VERT, .04)
plaque([rr(X0, X1, Z0, Z1, .9)], 0, .32, VERT, .04); boite(X0+.3, X1-.3, Z0+.3, Z1-.3, .32, .36, VERT_IN, 0)
ZC, XC = 10.85, -3.1  # la coupe du couvercle
L = [p for p in rr(X0, X1, Z0, Z1, .9)]
L = L[:22] + L[22:33] + [(XC, Z0), (XC, ZC-.45)] + [(XC+.45-.45*math.cos(math.radians(a)), ZC-.45+.45*math.sin(math.radians(a))) for a in range(15, 90, 15)] + [(XC+.45, ZC), (X1, ZC)]
plaque([L, rr(-1.35, 5.75, 11.35, 13.35, .12), rond(-4.8, 9.2, .78)], 4.55, 5.0, VERT, .04)
# tranche de la coupe, plus claire
plaque([[(XC-.02, Z0+.02), (XC+.05, Z0+.02), (XC+.05, ZC-.45)] + [(XC+.45-.40*math.cos(math.radians(a)), ZC-.45+.40*math.sin(math.radians(a))) for a in range(15, 90, 15)] + [(XC+.45, ZC-.05), (X1-.02, ZC-.05), (X1-.02, ZC+.02), (XC+.45, ZC+.02)] + [(XC+.45-.47*math.cos(math.radians(a)), ZC-.45+.47*math.sin(math.radians(a))) for a in range(75, 0, -15)] + [(XC-.02, ZC-.45)]], 4.54, 5.012, COUPE, .005)
for x, z in ((X0+.75, Z1-.75), (X1-.75, Z1-.75), (X0+.75, Z0+.75)): cyl((x, z, 5.0), .24, .12, ARG, b=.05); boite(x-.16, x+.16, z-.025, z+.025, 5.05, 5.075, NOIR, 0)
# écran : module derrière le couvercle, fenêtre
plaque([rr(-1.8, 6.2, 10.75, 13.95, .12)], 4.3, 4.45, mat("1E6B45", .4), .02); boite(-1.45, 5.85, 11.25, 13.45, 4.45, 4.86, NOIR, .05)
LX0, LX1, LZ0, LZ1 = -.98, 5.38, 11.62, 13.08
boite(LX0, LX1, LZ0, LZ1, 4.8, 4.88, mat("A9CF3A", .35, e=.42), .02)
# buzzer dans son trou
cyl((-4.8, 9.2, 4.6), .74, 1.0, mat("1A1D20", .35, coat=.3), b=.08); cyl((-4.8, 9.2, 5.1), .2, .03, mat("050505", .9), b=0)
plaque([rond(-4.8, 9.2, 1.0), rond(-4.8, 9.2, .78)], 5.0, 5.1, ARG, .03)
# --- carte Uno : 6,86 x 5,34 ---
BX, BZ, BD = .55, 5.25, 1.3
for x, z in ((1.4, 5.05), (1.52, 0.25), (6.6, 1.5), (6.6, 4.3)): cyl((BX+x, BZ+z, .8), .2, 1.0, BLANC); cyl((BX+x, BZ+z, BD+.2), .2, .1, ARG)
PCB = mat("0E7C8C", .32, coat=.5)
plaque([[(BX, BZ), (BX+6.5, BZ), (BX+6.6, BZ+.12), (BX+6.6, BZ+1.2), (BX+6.86, BZ+1.45), (BX+6.86, BZ+4.75), (BX+6.6, BZ+5.0), (BX+6.6, BZ+5.34), (BX, BZ+5.34)]], BD, BD+.16, PCB, .015)
T = BD+.16
def barrette(x, z, n):
    boite(BX+x, BX+x+.254*n, BZ+z, BZ+z+.25, T, T+.85, NOIR, .02)
    for i in range(n): boite(BX+x+.254*i+.07, BX+x+.254*i+.184, BZ+z+.068, BZ+z+.182, T+.84, T+.858, mat("8D7A45", .4, .8), 0)
barrette(1.75, 4.96, 10); barrette(4.45, 4.96, 8); barrette(2.65, .13, 8); barrette(4.88, .13, 6)
boite(BX-.65, BX+.98, BZ+3.05, BZ+4.25, T, T+1.08, ARG, .06); boite(BX-.67, BX-.64, BZ+3.25, BZ+4.05, T+.15, T+.93, NOIR, 0)
boite(BX-.2, BX+1.15, BZ+.35, BZ+1.25, T, T+1.08, NOIR, .06)
boite(BX+2.95, BX+6.5, BZ+1.0, BZ+1.68, T+.18, T+.55, NOIR, .04); cyl((BX+3.05, BZ+1.34, T+.55), .1, .02, mat("30363A", .6), b=0)
for i in range(14):
    for z in (.93, 1.7): boite(BX+3.02+i*.254, BX+3.12+i*.254, BZ+z-.03, BZ+z+.05, T, T+.38, ARG, 0)
boite(BX+2.0, BX+2.6, BZ+3.2, BZ+3.8, T, T+.12, NOIR, .02); boite(BX+2.1, BX+2.55, BZ+2.35, BZ+2.65, T, T+.32, ARG, .1)
for x in (1.55, 2.25): cyl((BX+x, BZ+1.35, T+.28), .3, .55, ARG, b=.05); cyl((BX+x, BZ+1.35, T+.03), .33, .06, NOIR, b=0)
boite(BX+.35, BX+.95, BZ+4.6, BZ+5.15, T, T+.2, ARG, .04); cyl((BX+.65, BZ+4.87, T+.28), .16, .2, mat("C0392B", .4))
for i, x in enumerate((3.3, 3.75, 4.2, 4.65)): boite(BX+x, BX+x+.2, BZ+2.2, BZ+2.32, T, T+.08, mat("3A3F42", .5), .01)
boite(BX+5.75, BX+5.95, BZ+3.35, BZ+3.5, T, T+.08, mat("55FF88", .4, e=6), .01)
boite(BX+6.05, BX+6.55, BZ+2.4, BZ+3.15, T, T+.25, NOIR, .02)
texte("UNO", BX+4.55, BZ+3.45, T+.006, 1.05, mat("F5F7F5", .5)); texte("DIGITAL", BX+4.6, BZ+4.72, T+.006, .24, mat("F5F7F5", .5)); boite(BX+3.3, BX+5.8, BZ+2.75, BZ+2.79, T, T+.006, mat("F5F7F5", .5), 0)
def tete(x, z, m): boite(BX+x-.1, BX+x+.1, BZ+z-.1, BZ+z+.1, T+.8, T+1.5, NOIR, .02)
# --- câbles ---
r = .15
cable(coude([(-8.6, 14.1, 3.0), (-8.6, 14.75, 3.0), (-7.0, 14.75, .9), (-7.0, 19.3, .22), (-4.8, 19.3, .22), (-4.8, 14.5, .9)], .75), r, BLEU).name = "f1"
cable(coude([(13.4, 16.72, .7), (14.6, 16.72, .7), (14.6, 19.3, .22), (6.7, 19.3, .22), (6.7, 14.5, .9)], .8), r, BLEU).name = "f2"
for x in (-6.0, 8.6, 11.6): boite(x-.13, x+.13, 19.08, 19.52, 0, .45, BLANC, .08)
for x in (-4.8, 6.7): cyl((x, 14.72, .9), .3, .3, NOIR, "z")
for k, (x0, brc, off) in enumerate(((-4.8, 2.0, 0), (-4.8, 2.5, .25), (6.7, 5.0, 0), (6.7, 5.5, .25))):
    cable([(x0+off*.6, 14.3, .9), (x0+off*.6, 12.6, 1.1+off), ((x0*.35+(BX+brc)*.65), 11.5+off*.8, 2.4), (BX+brc, 11.1, 3.0), (BX+brc, BZ+5.09, T+1.5)], .075, BLEU); tete(brc, 5.09, 0)
for brc, z in ((3.0, 4.97), (3.55, 4.9)): cable([(-3.95, 9.1-(3.55-brc)*.6, 4.3), (-3.0, 9.6, 3.7), (-1.0, 11.2, 3.2), (BX+brc-1, 11.5, 3.1), (BX+brc, 11.0, 2.95), (BX+brc, BZ+5.09, T+1.5)], .075, BRUN); tete(brc, 5.09, 0)
for i, brc in enumerate((5.0, 5.4, 5.8)): cable([(BX+brc, BZ+.26, T+1.5), (BX+brc+.1, BZ+.3, 3.7), (7.45+i*.13, 6.6+i*.2, 3.9), (7.3+i*.13, 9.6, 3.9), (5.6+i*.2, 11.2, 4.25)], .075, BRUN); tete(brc, .26, 0)
# USB et chargeur
boite(BX-1.9, BX-.55, BZ+3.1, BZ+4.2, T+.05, T+1.02, VIOLET, .12); boite(BX-2.3, BX-1.8, BZ+3.42, BZ+3.88, T+.3, T+.78, VIOLET, .1)
cable([(BX-2.2, BZ+3.65, T+.54), (BX-3.1, BZ+3.5, T+.5), (BX-3.45, BZ+2.4, T+.4), (-2.0, 5.4, 1.3), (-1.7, 4.4, 1.0), (-1.7, 3.4, .95), (-1.7, 2.95, 1.0)], .17, VIOLET)
cyl((-1.7, 4.5, 1.05), .32, .35, NOIR, "z")
boite(-3.1, -.3, 1.45, 3.95, 0, .14, BLANC, .1); boite(-2.55, -.85, 1.75, 2.95, .14, 1.75, BLANC, .22); boite(-1.95, -1.45, 2.9, 2.98, .75, 1.25, NOIR, 0); boite(-2.2, -1.2, 2.2, 2.55, 1.75, 1.757, VIOLET, 0)
texte("5 V", -1.7, 2.37, 1.765, .34, mat("FFFFFF", .5))

# --- le bureau de Koffi ---
CH = mat("C89B66", .5, coat=.25, bois=(.22, 2.4, 2.4)); boite(-19.5, -8.6, 5.55, 5.95, .3, 5.2, CH, .08)
for x in (-19.0, -9.2):
    for d in (.7, 4.7): boite(x-.18, x+.18, 0, 5.55, d-.18, d+.18, BLANC, .06)
z = 5.95
for h, a, b, cc in ((.42, -11.9, -9.4, "2F6296"), (.36, -11.7, -9.5, "E9E4D6"), (.48, -11.8, -9.6, "C4651F")):
    boite(a, b, z, z+h, 1.2, 4.0, mat(cc, .55), .05); boite(a+.06, b+.012, z+.07, z+h-.07, 1.25, 4.03, mat("F7F4EA", .8), 0); z += h
boite(-17.6, -13.6, 5.95, 6.1, 1.6, 4.3, mat("9AA3A8", .35, .7), .05); boite(-17.3, -13.9, 6.1, 6.12, 2.3, 3.5, mat("2B3338", .6), 0)
ec = boite(-17.6, -13.6, 6.05, 8.75, 1.45, 1.57, mat("9AA3A8", .35, .7), .05); ei = boite(-17.4, -13.8, 6.25, 8.55, 1.57, 1.585, mat("BFE3F6", .3, e=.55), 0)
for o in (ec, ei): o.rotation_euler[0] = math.radians(-9); 
ec.location.y += .28; ei.location.y += .285
# --- lumière et caméra ---
def aire(p, cible, t, e, c="FFFFFF"):
    l = bpy.data.lights.new("a", "AREA"); l.size = t; l.energy = e; l.color = lin(c)[:3]; o = bpy.data.objects.new("a", l); COL.objects.link(o)
    o.location = p; o.rotation_euler = (Vector(cible)-Vector(p)).to_track_quat("-Z", "Y").to_euler(); return o
aire((-20, -30, 38), (0, 0, 9), 11, 22000, "FFF4E6"); aire((24, -34, 18), (2, 0, 8), 22, 5200, "E3EEFF"); aire((2.6, -8, 6.0), (3, 0, 8.2), 5, 230, "FFF6E8"); aire((14.5, 6, 17), (14.5, 2, 3), 5, 900, "FFE9C9")
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = lin("DCE8F2"); w.node_tree.nodes["Background"].inputs[1].default_value = .42
cam = bpy.data.cameras.new("c"); C = bpy.data.objects.new("c", cam); COL.objects.link(C); S.camera = C; cam.type = "ORTHO"; cam.ortho_scale = 38; cam.clip_end = 300
az, el = math.radians(-15), math.radians(9); v = Vector((math.sin(az)*math.cos(el), -math.cos(az)*math.cos(el), math.sin(el))); cible = Vector((.1, 0, 9.25))
C.location = cible+v*80; C.rotation_euler = (-v).to_track_quat("-Z", "Y").to_euler()
H = round(W*.56); S.render.resolution_x, S.render.resolution_y = W, H
S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = SPP; S.cycles.use_denoising = True; S.cycles.max_bounces = 6
S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - High Contrast"; S.view_settings.exposure = .2
S.render.image_settings.file_format = "PNG"
bpy.context.view_layer.update()
def px(x, z, d): q = w2c(S, C, Vector((x, -d, z))); return [round(q.x*1600, 1), round((1-q.y)*896, 1)]
def pave(x0, x1, z0, z1, d0, d1): return [px(x, z, d) for x in (x0, x1) for z in (z0, z1) for d in (d0, d1)]
J = {"lcd": [px(LX0, LZ1, 4.88), px(LX1, LZ1, 4.88), px(LX0, LZ0, 4.88)], "led": px(-9.0, 17.75, 2.52), "air": [px(x, 14.4, 2.6) for x in (-16, -14.2, -12.4, -10.6, -8.8)], "bas": px(0, 0, 0), "son": px(-4.8, 9.2, 5.1),
 "zones": {"boite": pave(X0, X1, Z0, Z1, 0, 5), "ecran": pave(-1.4, 5.8, 11.35, 13.35, 4.8, 5), "buzzer": pave(-5.6, -3.5, 8.0, 10.2, 5, 5.1), "carte": pave(BX-.65, BX+6.86, BZ, BZ+5.34, 1.3, 2.4),
  "sonde": pave(-9.1, -8.1, 11.7, 14.7, 2.7, 3.3), "contact": pave(11.4, 13.7, 15.5, 17.1, .4, 1), "chargeur": pave(-3.1, -.3, 1.4, 4.0, 0, 1.75), "porte": pave(11.3, 17.5, 0, 16.3, 0, .4), "clim": pave(-17.6, -7.6, 15, 18.6, 0, 2.5)},
 "clim_txt": px(-14.2, 17.2, 2.52), "axes": [px(0, 0, 0), px(1, 0, 0), px(0, 1, 0), px(0, 0, 1)]}
from mathutils.geometry import interpolate_bezier as ib
for n in ("f1", "f2"):
    o = bpy.data.objects[n]; q = o.data.splines[0].bezier_points; J[n] = [px(p.x, p.z, -p.y) for a, b in zip(q, q[1:]) for p in ib(a.co, a.handle_right, b.handle_left, b.co, 6)]
json.dump(J, open(OUT+"/points.json", "w"))
for e in ETATS:
    PIV.rotation_euler[2] = math.radians(58) if e == "ouverte" else 0
    S.render.filepath = f"{OUT}/{e}.png"; bpy.ops.render.render(write_still=True)
