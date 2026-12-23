"""Maket betiklerinin ortak parcalari: geometri yardimcilari, gecmeler, yazi, stand, disa aktarma.
Koordinatlar mm. X: arkadan buruna, Y: sol (+Y), Z: yukari, z=0 yer.
"""
import json, os, struct, sys
import numpy as np
from manifold3d import Manifold, CrossSection, OpType, JoinType

JT = JoinType.Miter
CL = 0.13          # gecme boslugu, her yanda


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, abs(y1 - y0), z1 - z0]).translate([x0, min(y0, y1), z0])


def cs(pts):
    return CrossSection.non_zero([[list(map(float, p)) for p in pts]])


def rect(u0, v0, u1, v1):
    return CrossSection.square([u1 - u0, v1 - v0]).translate([u0, v0])


def c_xz(c, y0, y1):
    y0, y1 = sorted((y0, y1))
    return c.extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])


def c_yz(c, x0, x1):
    return c.extrude(x1 - x0).transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]])


def xz(pts, y0, y1):
    return c_xz(cs(pts), y0, y1)


def yz(pts, x0, x1):
    return c_yz(cs(pts), x0, x1)


def xy(pts, z0, z1):
    return cs(pts).extrude(z1 - z0).translate([0, 0, z0])


def cylz(x, y, z0, z1, r, r1=None, seg=48):
    return Manifold.cylinder(z1 - z0, r, r if r1 is None else r1, seg).translate([x, y, z0])


def cylx(x0, x1, y, z, r, seg=48):
    return Manifold.cylinder(x1 - x0, r, r, seg).rotate([0, 90, 0]).translate([x0, y, z])


def union(lst):
    lst = list(lst)
    return Manifold.batch_boolean(lst, OpType.Add) if lst else Manifold()


def hull(*p):
    return Manifold.batch_hull(list(p))


# ------------------------------------------------------------ gecmeler
def d_sect(r, flat, n=64):
    """D kesit: daire, +v yonunde 'flat' mesafesinde duz."""
    return CrossSection.circle(r, n) ^ rect(-r, -r, r, flat)


def r_sect(a, b):
    return rect(-a / 2, -b / 2, a / 2, b / 2)


def peg(sec, h, ch=0.5):
    """z=0'dan yukari, ucu pahli pim."""
    return sec.extrude(h - ch) + hull(sec.extrude(0.01).translate([0, 0, h - ch]),
                                      sec.offset(-ch, JT).extrude(0.01).translate([0, 0, h - 0.01]))


def socket(sec, depth, ch=0.4):
    """z=0 agzindan +z yonune yuva, agzi pahli."""
    s = sec.offset(CL, JT)
    w = s.offset(ch, JT)
    return (s.extrude(depth)
            + hull(w.extrude(0.01).translate([0, 0, -0.01]), s.extrude(0.01).translate([0, 0, ch]))
            + w.extrude(0.2).translate([0, 0, -0.2]))


# ------------------------------------------------------------ yazi
def stroke(pts, t):
    out = CrossSection()
    sq = CrossSection.square([t, t], True)
    for a, b in zip(pts, pts[1:]):
        out += CrossSection.batch_hull([sq.translate(a), sq.translate(b)])
    return out


FONT = "C:/Windows/Fonts/arialbd.ttf"


def kalin_yazi(metin, h):
    """Arial Bold dis hatlarindan yazi kesiti; h: buyuk harf yuksekligi, sol alt kose (0,0)."""
    from fontTools.ttLib import TTFont
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    f = TTFont(FONT)
    gs, cmap = f.getGlyphSet(), f.getBestCmap()
    k = h / f["OS/2"].sCapHeight
    halka, u = [], 0.0
    for ch in metin:
        ad = cmap[ord(ch)]
        pen = DecomposingRecordingPen(gs)
        gs[ad].draw(pen)
        yol = []
        for komut, p in pen.value:
            if komut in ("moveTo", "lineTo"):
                yol.append(p[0])
            elif komut == "qCurveTo":
                p0, ara = np.array(yol[-1], float), np.array(p, float)
                for i in range(len(ara) - 1):
                    c = ara[i]
                    son = ara[-1] if i == len(ara) - 2 else (c + ara[i + 1]) / 2
                    for t in np.linspace(0, 1, 9)[1:]:
                        yol.append((1 - t) ** 2 * p0 + 2 * t * (1 - t) * c + t * t * son)
                    p0 = son
            elif komut in ("closePath", "endPath") and yol:
                halka.append([((x + u) * k, y * k) for x, y in yol])
                yol = []
        u += gs[ad].width
    c = CrossSection.non_zero(halka)
    b = c.bounds()
    return c.translate([-b[0], 0]), b[2] - b[0]


def ots(x1, y0):
    """2.0 mm yuksek, 5.0 mm genis, 0.4 cizgi; sag alt kose (x1, y0)."""
    u = x1 - 5.0

    def b(a, v0, c, v1):
        return rect(u + a, y0 + v0, u + c, y0 + v1)
    o = b(0, 0, 1.4, 2.0) - b(0.4, 0.4, 1.0, 1.6)
    t = b(1.8, 1.6, 3.2, 2.0) + b(2.3, 0, 2.7, 2.0)
    s = b(3.6, 1.6, 5.0, 2.0) + b(3.6, 0.8, 4.0, 2.0) + b(3.6, 0.8, 5.0, 1.2) + b(4.6, 0, 5.0, 1.2) + b(3.6, 0, 5.0, 0.4)
    return o + t + s


# ------------------------------------------------------------ disa aktarma
def write_stl(m, path):
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3]; t = np.asarray(mesh.tri_verts)
    a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]
    n = np.cross(b - a, c - a); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    d = np.zeros(len(t), dtype=[("n", "<f4", 3), ("a", "<f4", 3), ("b", "<f4", 3), ("c", "<f4", 3), ("x", "<u2")])
    d["n"], d["a"], d["b"], d["c"] = n, a, b, c
    with open(path, "wb") as f:
        f.write(b"maket".ljust(80, b" ")); f.write(struct.pack("<I", len(t))); f.write(d.tobytes())


def baski(m, rot):
    """rot (3x3): montaj -> baski. Donus: baski parcasi ve 3x4 montaj->baski matrisi."""
    M = np.hstack([np.array(rot, float), np.zeros((3, 1))])
    p = m.transform(M.tolist())
    bb = p.bounding_box()
    off = [-(bb[0] + bb[3]) / 2, -(bb[1] + bb[4]) / 2, -bb[2]]
    M[:, 3] = off
    return p.translate(off), M.tolist()


DIK = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]

RGB = {"yesil": [0.085, 0.115, 0.06, 0.0, 0.6], "koyuyesil": [0.045, 0.062, 0.032, 0.0, 0.6], "lastik": [0.012, 0.012, 0.012, 0.0, 0.85],
       "koyu": [0.016, 0.019, 0.015, 0.0, 0.7], "palet": [0.035, 0.035, 0.032, 0.45, 0.55], "jant": [0.22, 0.24, 0.2, 0.0, 0.55],
       "kirmizi": [0.55, 0.008, 0.012, 0.0, 0.5], "beyaz": [0.8, 0.8, 0.78, 0.0, 0.5], "cam": [0.02, 0.035, 0.06, 0.4, 0.08],
       "kum": [0.42, 0.2, 0.045, 0.0, 0.6], "kamyesil": [0.07, 0.105, 0.04, 0.0, 0.6], "kamkoyu": [0.028, 0.022, 0.014, 0.0, 0.65],
       "krem": [0.48, 0.38, 0.22, 0.0, 0.55], "stand": [0.03, 0.033, 0.037, 0.0, 0.55]}
PALET_PARCA = [[0.12, 0.3, 0.55], [0.65, 0.35, 0.05], [0.45, 0.06, 0.06], [0.1, 0.4, 0.15], [0.35, 0.1, 0.45],
               [0.05, 0.45, 0.5], [0.6, 0.55, 0.05], [0.55, 0.15, 0.3], [0.3, 0.3, 0.3], [0.25, 0.14, 0.05]]


def yaz(OUT, M):
    """M: ad, parcalar{ad: (montaj, {renk: katman})}, stl{dosya: [(parca, rot)]}, explode, kesitler, shots, ..."""
    STL, LAY = os.path.join(OUT, "renksiz_STL"), os.path.join(OUT, "_katman")
    os.makedirs(STL, exist_ok=True); os.makedirs(LAY, exist_ok=True)
    for f in os.listdir(STL):
        if f.endswith(".stl"):
            os.remove(os.path.join(STL, f))
    for dosya, (m, rot) in M["stl"].items():
        p, _ = baski(m, rot)
        write_stl(p, os.path.join(STL, dosya + ".stl"))
        bb = p.bounding_box()
        print(f"{dosya}: {[round(bb[i + 3] - bb[i], 1) for i in range(3)]} mm, govde={len(p.decompose())}")
    layers = []

    def layer(grup, part, col, m):
        if m.is_empty() or m.volume() < 1e-4:
            return
        f = f"{grup}__{part}__{col}.stl"
        write_stl(m, os.path.join(LAY, f)); layers.append([grup, part, col, f])
    for n, (_, renk) in M["parcalar"].items():
        for col, m in renk.items():
            layer("m", n, col, m)
    for col, m in M["stand_renk"].items():
        layer("s", "stand", col, m)
    parca_renk = {n: PALET_PARCA[i % len(PALET_PARCA)] for i, n in enumerate(M["parcalar"])}
    for i, (parts, kutu, rot, off) in enumerate(M["kesitler"]):
        for p in parts:
            sec = M["parcalar"][p][0] ^ kutu
            if rot:
                sec = sec.rotate([0, 0, rot])
            layer(f"k{i}", p, "k", sec.translate(off))
    json.dump({"ad": M["ad"], "layers": layers, "explode": M["explode"], "rgb": RGB, "shots": M["shots"], "merkez": M["merkez"],
               "parca_renk": parca_renk, "stand_alt": M.get("stand_alt", -4.02), "parcalar_cam": M["parcalar_cam"], "montaj_cam": M["montaj_cam"]},
              open(os.path.join(LAY, "yerlesim.json"), "w"))
