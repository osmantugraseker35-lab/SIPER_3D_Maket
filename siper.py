"""SIPER Urun-1 firlatma araci (Mercedes-Benz Zetros 6x6 cekici + yari romork) - 1:72 basilabilir maket.
Kanister olcusu 6450 x 850 x 800 mm aciklanan degerdir; arac olculeri fotograflardan bu kanistere gore cikarildi.
Kod icinde olculer gercek metre, m() ile maket mm'sine cevrilir.
X: romork arkasindan cekici burnuna, Y: sol (+Y), Z: yukari, z=0 yer.
"""
import os, sys
import numpy as np
from manifold3d import Manifold, CrossSection
from ortak import *

K = 1000 / 72
TEL = 1.0                                   # ince dik uclarin kalinligi, mm


def m(v):
    return v * K


def B(x0, x1, y0, y1, z0, z1):
    return box(m(x0), m(x1), m(y0), m(y1), m(z0), m(z1))


def XZ(pts, y0, y1):
    return xz([[m(a), m(b)] for a, b in pts], m(y0), m(y1))


def YZ(pts, x0, x1):
    return yz([[m(a), m(b)] for a, b in pts], m(x0), m(x1))


def CZ(x, y, z0, z1, r, r1=None):
    return cylz(m(x), m(y), m(z0), m(z1), m(r), None if r1 is None else m(r1))


def yuz(x0, x1, z0, z1, s, y, d0, d1):
    """Yan duvar (|y| = y) uzerinde d0..d1 mm arasinda dikdortgen."""
    return box(m(x0), m(x1), s * (m(y) + d0), s * (m(y) + d1), m(z0), m(z1))


def cizgi_x(x, z0, z1, y, s, w=0.5, d=0.4):
    return box(m(x) - w / 2, m(x) + w / 2, s * (m(y) - d), s * (m(y) + 1), m(z0), m(z1))


def cizgi_z(z, x0, x1, y, s, w=0.5, d=0.4):
    return box(m(x0), m(x1), s * (m(y) - d), s * (m(y) + 1), m(z) - w / 2, m(z) + w / 2)


def kapak(x0, x1, z0, z1, y, s, d=0.4):
    """Cepecevre oyma cizgi."""
    return (cizgi_x(x0, z0, z1, y, s, d=d) + cizgi_x(x1, z0, z1, y, s, d=d)
            + cizgi_z(z0, x0, x1, y, s, d=d) + cizgi_z(z1, x0, x1, y, s, d=d))


# ------------------------------------------------------------ TEKER
TR, TI, TO = 0.60, 0.83, 1.27               # yaricap, ic ve dis yuz
JR = 0.32                                   # jant yaricapi


def teker(x, tepe):
    """Iki yandaki tekerler. Bas asagi basildigi icin lastigin ustu 45 derece tepeye (z = tepe) baglanir."""
    cx, cz, r = m(x), m(TR), m(TR)
    daire = CrossSection.circle(r, 96).translate([cx, cz])
    h = m(tepe) - cz
    yari = max(r * np.sqrt(2) - h, 0.2)
    c45 = r * np.cos(np.pi / 4)
    damla = cs([(cx - c45, cz + c45), (cx + c45, cz + c45), (cx + yari, m(tepe)), (cx - yari, m(tepe))])
    for k in range(22):                                   # dis bloklari (ust kisimdakiler kapanir)
        a = 2 * np.pi * (k + 0.5) / 22
        dis = cs([(-0.4, 0), (0.15, -0.6), (0.15, 0.6)])      # V oyuk: bas asagi baskida 45 dereceden dik
        daire -= dis.rotate(np.degrees(a)).translate([cx + r * np.cos(a), cz + r * np.sin(a)])
    kesit = daire + damla
    halka = lambda r0, r1: CrossSection.circle(r1, 72) - CrossSection.circle(r0, 72)
    cukur = halka(m(0.175), m(JR) - 0.55)                 # gobek diski ile jant dudagi arasi
    oluk = halka(m(JR), m(JR) + 0.5) + CrossSection.circle(0.6, 24)
    for k in range(6):
        a = 2 * np.pi * k / 6
        oluk += CrossSection.circle(0.36, 16).translate([1.55 * np.cos(a), 1.55 * np.sin(a)])
    govde, jant = Manifold(), Manifold()
    for s in (1, -1):
        t = c_xz(kesit, s * m(TI), s * m(TO))
        t -= c_xz(oluk.translate([cx, cz]), s * (m(TO) - 0.55), s * (m(TO) + 1))
        t -= c_xz(cukur.translate([cx, cz]), s * (m(TO) - 0.8), s * (m(TO) + 1))
        t -= c_xz(CrossSection.circle(r - 0.9, 96).translate([cx, cz]) - CrossSection.circle(r - 1.4, 96).translate([cx, cz]),
                  s * (m(TO) - 0.4), s * (m(TO) + 1))
        govde += t
        jant += c_xz(CrossSection.circle(m(JR), 72).translate([cx, cz]), s * (m(TO) - 1.2), s * (m(TO) + 1))
    return govde, jant


def tekerler(xs, tepe):
    g, j = zip(*[teker(x, tepe) for x in xs])
    return union(g), union(j)


def kemer(xs, x0, x1, z0, z1):
    """Tekerlerin ustunu orten camurluk bandi; lastikle arasi 1 mm icerlek dolu."""
    d = union(c_xz(CrossSection.circle(m(TR + 0.06), 96).translate([m(x), m(TR)]), -m(2), m(2)) for x in xs)
    bant = B(x0, x1, TI, TO + 0.02, z0, z1) + B(x0, x1, -TO - 0.02, -TI, z0, z1)
    ic = B(x0, x1, TI, TO - 0.07, z0, z1) + B(x0, x1, -TO - 0.02 + 0.09, -TI, z0, z1)
    return bant - d, ic ^ d


def ayak(x, y, z_ust, z_alt, r_dikme, r_taban):
    """Dikme ve 45 derece konik taban (bas asagi basilir)."""
    h = r_taban - r_dikme
    return (CZ(x, y, z_alt + 0.05 + h, z_ust, r_dikme) + CZ(x, y, z_alt + 0.05, z_alt + 0.05 + h, r_taban, r_dikme)
            + CZ(x, y, z_alt, z_alt + 0.0501, r_taban))


# ------------------------------------------------------------ GECMELER
PIM_W = 2.4                                  # kanister ve destek piminin y kalinligi
DT, DYC = 3.6, m(0.75)                       # destek levhasi kalinligi ve eksen y'si
PY = DYC - DT / 2 + PIM_W / 2                # pim eksenleri: |y|
PX = ((0.75, 3.0), (4.20, 3.8))              # (kanister boyunca metre, pim x uzunlugu mm)
ZD = 2.17                                    # romork guverte ustu (kanister tabani)
PIM_BOY = 3.5


def pim_sec(lx, s):
    """Ic kosesi kirik dikdortgen: sol ve sag destek yer degistiremez."""
    a, b = lx / 2, -s * PIM_W / 2
    return r_sect(lx, PIM_W) - cs([(a, b), (a - 1.4, b), (a, b + s * 1.4)])


def yuva_asagi(x, y, z, sec, boy):
    return socket(sec, boy + 0.4).mirror([0, 0, 1]).translate([x, y, z])


# ------------------------------------------------------------ KANISTERLER
CL_Y = (-0.90, 0.0, 0.90)
kut = B(0, 5.93, -1.25, 1.25, ZD, ZD + 0.151)                       # kaldirma cercevesi
for s in (1, -1):
    kut -= cizgi_z(ZD + 0.075, 0.3, 5.7, 1.25, s, w=0.7, d=0.5)
    for x in (0.35, 2.1, 3.05, 5.45):
        kut += yuz(x, x + 0.22, ZD, ZD + 0.151, s, 1.25, -0.1, 0.5)
kirmizi, etiket = [], []
for y in CL_Y:
    for z0 in (ZD + 0.15, ZD + 0.95):
        z1 = z0 + 0.80
        if y:
            g = B(0, 6.45, y - 0.425, y + 0.425, z0, z1)
        else:                                                       # ortada daralan agiz (45 derece)
            g = B(0, 6.20, -0.425, 0.425, z0, z1)
            g += hull(B(6.19, 6.20, -0.425, 0.425, z0, z1), B(6.44, 6.45, -0.175, 0.175, z0 + 0.25, z1 - 0.25))
        kut += g
kut += B(0, 5.8, -1.25, 1.25, ZD + 0.1, ZD + 1.70)                  # kanisterler arasi dolgu (oluk gorunur)
oy = Manifold()
for x in (0.55, 1.50, 2.48, 3.44, 4.40, 5.38):                      # flans ve panel cizgileri
    oy += B(x, x + 0.05, -1.4, 1.4, ZD + 0.15, ZD + 2) - B(x - 1, x + 1, -1.325 + 0.03, 1.325 - 0.03, ZD, ZD + 1.75 - 0.028)
oy += B(-1, 7, -2, 2, ZD + 0.95 - 0.018, ZD + 0.95 + 0.018) - B(-1, 8, -1.30, 1.30, 0, 9)
for y in (-0.45, 0.45):
    oy += B(-1, 7, y - 0.025, y + 0.025, ZD + 1.75 - 0.03, 9)
for s in (1, -1):
    for z0 in (ZD + 0.15, ZD + 0.95):
        for x in (0.95, 1.95, 2.95, 4.95):                          # yan yazi etiketleri
            oy += yuz(x, x + 0.30, z0 + 0.30, z0 + 0.36, s, 1.325, -0.3, 1)
            oy += yuz(x, x + 0.22, z0 + 0.44, z0 + 0.48, s, 1.325, -0.3, 1)
for y in CL_Y:
    for z0 in (ZD + 0.15, ZD + 0.95):
        # arka kapak: kosesi kirik kirmizi panel, iceride
        a, b, c0, c1 = y - 0.31, y + 0.31, z0 + 0.08, z0 + 0.66
        panel = [(a + 0.07, c0), (b - 0.07, c0), (b, c0 + 0.07), (b, c1 - 0.07), (b - 0.07, c1), (y + 0.11, c1),
                 (y + 0.08, c1 - 0.07), (y - 0.08, c1 - 0.07), (y - 0.11, c1), (a + 0.07, c1), (a, c1 - 0.07), (a, c0 + 0.07)]
        oy += YZ(panel, -0.5, 0.5 / K)
        kirmizi.append(B(-0.2, 0.62 / K, a - 0.02, b + 0.02, c0 - 0.02, c1 + 0.02))
        etiket.append(B(0, 0.5 / K, y - 0.07, y + 0.07, z0 + 0.26, z0 + 0.40))
        plaka = B(0, 0.5 / K, y - 0.20, y + 0.20, z0 + 0.71, z0 + 0.755)
        oy -= plaka
        if y:                                                       # on kapak cizgisi
            kap = rect(m(y - 0.33), m(z0 + 0.08), m(y + 0.33), m(z0 + 0.72))
            oy += c_yz(kap - kap.offset(-0.6, JT), m(6.45) - 0.45, m(7))
kut -= oy
kut += union(etiket)
kut_pim = union(peg(pim_sec(lx, s), PIM_BOY).mirror([0, 0, 1]).translate([m(x), s * PY, m(ZD)]) for x, lx in PX for s in (1, -1))
kut += kut_pim
kut_renk = [("kirmizi", union(kirmizi))]

# ------------------------------------------------------------ ROMORK ARKA (bas asagi basilir)
XB = 5.95                                    # arka / on ayrim
ar = B(0.55, XB, -0.86, 0.86, 0.72, 1.62)                           # sase
ar += B(0.45, XB, -1.25, 1.25, 1.40, ZD)                            # guverte govdesi
tg, tj = tekerler((2.08, 3.67), 1.45)
bant, dolgu = kemer((2.08, 3.67), 1.36, 4.33, 1.08, 1.45)
tg += dolgu
ar += bant
# arka egzoz saptirici
def sapt(y0, y1):
    return XZ([(-0.60, ZD), (-0.60, 2.02), (0.66, 0.98), (1.32, 0.98), (1.32, ZD)], y0, y1)


plan = hull(B(-0.7, 0.95, -1.38, 1.38, ZD - 0.02, ZD), B(-0.7, 0.95, -1.12, 1.12, 0.97, 0.99))
ar += sapt(-1.4, 1.4) ^ (plan + B(0.94, 1.4, -1.20, 1.20, 0.9, ZD))
def egik(y0, y1, x0, x1, d0, d1):
    """Saptiricinin egik yuzeyi boyunca dilim; x0..x1 yatay konum, d0 mm iceri, d1 mm disa."""
    n = np.array([-1.04, -1.26]) / np.hypot(1.04, 1.26) / K          # (x, z) disa, 1 mm
    pts = [np.array([x, 2.02 - (x + 0.60) * 1.04 / 1.26]) for x in (x0, x1)]
    return XZ([pts[0] - n * d0, pts[1] - n * d0, pts[1] + n * d1, pts[0] + n * d1], y0, y1)


def dikme(y0, u0, y1, u1, w=0.09, d1=0.3):
    """Egik yuz uzerinde (y, u) noktalari arasinda kabartma kiris; u yatay x, metre."""
    return hull(*[egik(y - w / 2, y + w / 2, u - w / 2, u + w / 2, 1.0, d1) for y, u in ((y0, u0), (y1, u1))])


ar -= egik(-0.96, 0.96, -0.48, 0.50, 0.8, 0.5)                      # kafes arasi cukur
# capraz kafes: iki yatay kiris, aralarinda zikzak, iki yanda ana kol
for u, yg in ((-0.52, 1.18), (-0.20, 1.14), (0.55, 0.98)):
    ar += dikme(-yg, u, yg, u)
zik = [(-0.95, 0.55), (-0.62, -0.20), (-0.30, 0.55), (0.0, -0.20), (0.30, 0.55), (0.62, -0.20), (0.95, 0.55)]
for (ya, ua), (yb, ub) in zip(zik, zik[1:]):
    ar += dikme(ya, ua, yb, ub)
for s in (1, -1):
    ar += dikme(s * 1.18, -0.54, s * 0.98, 0.56, 0.10)
lamba, tampon_siyah, stop, stop_cerceve = [], [], [], []
for s in (1, -1):                                                   # stop lambasi gruplari
    g = egik(s * 0.50, s * 0.98, 0.27, 0.45, 1.0, 0.6)
    ar += g; stop_cerceve.append(g)
    for i, y in enumerate((0.535, 0.645, 0.755, 0.865)):
        goz = egik(s * y, s * (y + 0.08), 0.31, 0.41, 1.0, 0.8)
        ar += goz
        (lamba if i == 3 else stop).append(goz)
for y in (-0.8, 0.0, 0.8):
    ar += egik(y - 0.13, y + 0.13, -0.20, -0.02, 1.0, 0.3)            # takoz tabani

hortum = []
U = [(0.07, 1.26), (0.09, 0.96), (0.40, 0.53), (0.52, 0.44), (0.66, 0.44), (0.78, 0.55), (0.80, 1.26)]
for s in (1, -1):                                                   # ortadan sarkan iki U hortum
    for (ya, za), (yb, zb) in zip(U, U[1:]):
        h = hull(*[cylx(m(0.55) - 1.2, m(0.55) + 0.3, s * m(y), m(z), 0.65, 20) for y, z in ((ya, za), (yb, zb))])
        ar += h; hortum.append(h)
for y in (-0.8, 0.0, 0.8):                                          # takozlar
    t = cylx(m(-0.45), m(0.25), m(y), m(1.62), m(0.09), 32)
    t += hull(t, B(0.0, 0.25, y - 0.09, y + 0.09, 1.6, 1.9))
    ar += t; tampon_siyah.append(t ^ B(-0.5, -0.33, y - 0.2, y + 0.2, 1.4, 1.75))
for s in (1, -1):                                                   # arka destek ayaklari
    ar += ayak(0.42, s * 1.13, 1.55, 0.31, 0.10, 0.23)
    ar += XZ([(0.42, 0.75), (0.95, 1.45), (0.42, 1.45)], s * 1.08, s * 1.18)
for s in (1, -1):
    ar += yuz(1.35, 3.30, 1.57, ZD, s, 1.25, -0.1, 0.9)             # arka dolap
    ar -= cizgi_x(2.55, 1.62, 2.12, 1.25 + 0.9 / K, s)
    ar -= kapak(1.42, 2.47, 1.64, 2.10, 1.25 + 0.9 / K, s)
    ar -= union(cizgi_z(z, 2.75, 3.15, 1.25 + 0.9 / K, s) for z in (1.80, 1.90, 2.00))
    ar += yuz(4.45, XB, 1.60, ZD, s, 1.25, -0.1, 0.9)               # orta dolaplar
    for x in (5.15, ):
        ar -= cizgi_x(x, 1.65, 2.12, 1.25 + 0.9 / K, s)
    ar -= kapak(4.55, 5.05, 1.68, 2.08, 1.25 + 0.9 / K, s)
    ar -= kapak(5.25, 5.86, 1.68, 2.08, 1.25 + 0.9 / K, s)
    ar += yuz(4.35, 5.88, 0.48, 1.50, s, 0.86, -0.1, m(0.44))       # alt takim dolabi
    ar -= kapak(4.43, 5.08, 0.56, 1.34, 1.30, s) + kapak(5.15, 5.80, 0.56, 1.34, 1.30, s)
    ar -= cizgi_x(4.98, 0.90, 1.05, 1.30, s, d=0.6) + cizgi_x(5.25, 0.90, 1.05, 1.30, s, d=0.6)
    for x0, z0 in ((0.98, 1.05), (3.38, 1.57)):                     # merdivenler
        ar += yuz(x0, x0 + 0.36, z0, ZD, s, 1.20, -m(0.3), 0.3)
        ar += yuz(x0, x0 + 0.07, z0, ZD, s, 1.20, 0, 1.6) + yuz(x0 + 0.29, x0 + 0.36, z0, ZD, s, 1.20, 0, 1.6)
        for z in np.arange(z0 + 0.06, ZD - 0.15, 0.23):
            ar += yuz(x0, x0 + 0.36, z, z + 0.05, s, 1.20, 0, 1.6)
    ar += yuz(0.95, 4.35, 1.42, 1.52, s, 1.25, -0.1, 0.6)           # camurluk hatti
    for x in (1.45, 2.85, 4.15):
        l = yuz(x, x + 0.14, 1.43, 1.50, s, 1.25, 0.5, 0.9)
        ar += l; lamba.append(l)
    ar += yuz(0.45, 0.95, 1.45, 2.05, s, 1.25, -0.1, 0.5)
ar += tg
ar -= union(yuva_asagi(m(x), s * PY, m(ZD), pim_sec(lx, s), PIM_BOY) for x, lx in PX for s in (1, -1))
# on parcanin dilleri
DIL = ((0.45, 6.0), (-0.45, 4.0))            # (y metre, genislik mm)
dil_z0 = m(1.65) - 5.0


def dil(y, w):
    sec = r_sect(5.0, w)
    return peg(sec, 5.5).rotate([0, -90, 0]).translate([m(XB), m(y), dil_z0 + 2.5])


for y, w in DIL:
    yv = socket(r_sect(5.0, w), 6.0).rotate([0, -90, 0]).translate([m(XB), m(y), dil_z0 + 2.5])
    ar -= yv
kama = [(-0.44, 2.08), (0.70, 1.05), (1.30, 1.05), (1.30, 2.08)]     # cevresinde kum rengi serit
disi = B(0.95, 2, -1.12, 1.12, 0, 3) + B(0.95, 2, 1.197, 3, 0, 3) + B(0.95, 2, -3, -1.197, 0, 3)     # merdiven kum kalsin
kama_yan = XZ(kama, 1.0, 1.5) + XZ(kama, -1.5, -1.0) - disi
ar_renk = [("jant", tj), ("lastik", tg - bant), ("turuncu", union(lamba)), ("kirmizi", union(hortum) + union(stop)),
           ("koyu", union(tampon_siyah) + union(stop_cerceve) + kama_yan),
           ("golge", egik(-0.96, 0.96, -0.48, 0.50, 1.1, -0.7))]

# ------------------------------------------------------------ ROMORK ON (bas asagi basilir)
ZU = 1.65
on = B(XB, 12.15, -0.86, 0.86, 1.02, ZU)
on += B(XB, 12.15, -1.20, 1.20, 1.50, ZU)
for y, w in DIL:
    on += dil(y, w)
on_koyu = []
for s in (1, -1):
    # basamakli merdiven
    on += yuz(6.00, 6.95, 0.50, ZU, s, 0.86, -0.1, m(0.20))
    for z in (0.62, 0.88, 1.14, 1.38):
        on -= box(m(6.12), m(6.83), s * m(0.86 + 0.20) - s * 1.6, s * m(2), m(z), m(z) + 2.0)
    on += yuz(6.00, 6.12, 0.50, ZU, s, 1.06, -0.1, m(0.22)) + yuz(6.83, 6.95, 0.50, ZU, s, 1.06, -0.1, m(0.22))
    # kriko ayagi
    on += ayak(7.44, s * 1.17, ZU, 0.66, 0.12, 0.23) + B(7.30, 7.58, s * 0.8, s * 1.17, 1.3, ZU)
    # havalandirmali kutu
    on += yuz(9.68, 11.55, 0.70, ZU, s, 0.86, -0.1, m(0.36))
    for x in np.arange(9.80, 11.45, 0.15):
        on -= box(m(x), m(x) + 0.55, s * (m(1.22) - 0.6), s * m(2), m(0.78), m(1.13))
    on -= cizgi_z(1.22, 9.68, 11.55, 1.22, s)
    # kabin alti merdiveni
    on += yuz(10.05, 10.47, 0.90, ZU, s, 1.22, -0.3, 0.2)
    on += yuz(10.05, 10.12, 0.90, ZU, s, 1.22, 0, 1.2) + yuz(10.40, 10.47, 0.90, ZU, s, 1.22, 0, 1.2)
    for z in (0.95, 1.18, 1.41):
        on += yuz(10.05, 10.47, z, z + 0.05, s, 1.22, 0, 1.2)
    # on park ayaklari
    on += B(11.62, 11.84, s * 0.92, s * 1.14, 0.30, ZU) + ayak(11.73, s * 1.03, 0.40, 0.19, 0.10, 0.19)
    on_koyu.append(B(11.4, 12.0, s * 0.8, s * 1.3, 0, 0.9))
    # sase oyuklari
    for x0, x1 in ((7.75, 9.45),):
        on -= yuz(x0, x1, 1.15, 1.40, s, 0.86, -0.7, 1)
dowel = r_sect(4.0, 3.0) - cs([(2, 0.5), (2, 1.6), (0.9, 1.6)])     # tek kosesi kirik
DOWEL_BOY = 2.8


def dowel_alt(x, z):
    """z yuzeyinden asagi yuva."""
    return yuva_asagi(m(x), 0, m(z), dowel, DOWEL_BOY)


def dowel_ust(x, z):
    return socket(dowel, DOWEL_BOY + 0.4).translate([m(x), 0, m(z)])


on -= dowel_alt(9.0, ZU) + dowel_alt(11.5, ZU)
on_renk = [("koyu", union(on_koyu))]

# ------------------------------------------------------------ ROMORK UST YAPI
ust = B(6.00, 13.30, -1.20, 1.20, ZU, 1.76)
for s in (1, -1):
    ust += yuz(5.97, 7.25, ZU, ZD, s, 1.25, -m(0.25), 0.9)
    for a, b in ((6.05, 6.55), (6.65, 7.18)):
        ust -= kapak(a, b, 1.74, 2.08, 1.25 + 0.9 / K, s)
koyu_u, kirmizi_u = [], []
for s in (1, -1):                                                   # kriko ust govdesi
    ust += CZ(7.44, s * 1.17, ZU, 2.22, 0.13) + CZ(7.44, s * 1.17, 2.22, 2.32, 0.08) + B(7.30, 7.58, s * 0.9, s * 1.17, ZU, 1.9)
# kumanda dolabi
kd = XZ([(8.16, ZU), (9.45, ZU), (9.45, 3.05), (9.20, 3.27), (8.30, 3.27), (8.16, 3.10)], -1.10, 1.10)
ust += kd
for s in (1, -1):
    ust -= kapak(8.26, 8.80, 1.95, 3.00, 1.10, s)
    zz = [(8.92, 2.0), (9.36, 2.25), (8.92, 2.55), (9.36, 2.85), (8.92, 3.05)]
    for a, b in zip(zz, zz[1:]):
        c = stroke([(m(a[0]), m(a[1])), (m(b[0]), m(b[1]))], 0.6)
        ust -= c_xz(c, s * (m(1.10) - 0.5), s * (m(1.10) + 1))
    # merdiven
    ust += yuz(7.98, 8.04, 1.76, 2.85, s, 1.04, -1.0, 1.1) + yuz(8.30, 8.36, 1.76, 2.85, s, 1.04, -0.2, 1.1)
    for z in np.arange(1.95, 2.85, 0.22):
        ust += yuz(7.98, 8.36, z, z + 0.045, s, 1.04, 0.2, 1.1)
    ust += B(7.98, 8.36, s * 0.9, s * 1.05, 1.70, 2.85)
    ust += yuz(8.98, 9.22, 3.02, 3.10, s, 1.10, -0.1, 0.5)
# on buyuk dolap
od = XZ([(9.62, ZU), (13.20, ZU), (13.38, 2.30), (12.95, 3.35), (10.90, 3.35), (9.62, 2.98)], -1.12, 1.12)
ust += od
ust += B(9.40, 9.65, -0.6, 0.6, ZU, 2.6)
for s in (1, -1):
    ust -= kapak(9.75, 10.85, 1.86, 2.86, 1.12, s)
    ust += yuz(9.90, 9.97, 2.20, 2.55, s, 1.12, -0.1, 0.5)         # tutamak
    for z in (2.0, 2.45, 2.72):
        ust += yuz(10.67, 10.79, z, z + 0.08, s, 1.12, -0.1, 0.4)
    ust -= cizgi_z(2.93, 9.75, 12.95, 1.25, s)
    ust -= cizgi_x(12.20, 1.80, 2.93, 1.25, s)
    # iniş basamagi
    ust += yuz(10.20, 10.27, 1.65, 1.95, s, 1.12, -0.1, 0.9) + yuz(10.70, 10.77, 1.65, 1.95, s, 1.12, -0.1, 0.9)
# kaz boynu
kb = XZ([(13.0, ZU), (15.10, ZU), (15.32, 1.85), (15.32, 2.20), (13.0, 2.20)], -0.80, 0.80)
ust += kb
for s in (1, -1):
    ust -= yuz(13.75, 14.70, 1.80, 2.04, s, 0.80, -0.5, 1)
    for x in (13.90, 14.45):
        ust += yuz(x, x + 0.14, 1.85, 1.99, s, 0.80, -0.6, 0.2)
hortum_u = []
for s in (1, -1):                                                   # kaz boynu yanindaki hortum
    iz = [(13.10, 1.72), (13.22, 2.02), (13.45, 2.10), (13.75, 2.10)]
    h = c_xz(stroke([(m(a), m(b)) for a, b in iz], 1.0), s * (m(0.80) - 0.3), s * (m(0.80) + 0.55))
    ust += h; hortum_u.append(h)
kangal = CZ(15.30, -0.50, 1.86, 2.20, 0.09)                         # spiral hortum
for z in (1.93, 2.01, 2.09):
    kangal -= CZ(15.30, -0.50, z, z + 0.03, 0.2) - CZ(15.30, -0.50, z - 0.1, z + 0.1, 0.055)
ust += kangal; hortum_u.append(kangal)
# stepne: kaz boynu ustunde yatik
st = CZ(14.05, 0, 2.20, 2.56, 0.57) - (CZ(14.05, 0, 2.45, 3, 0.36) - CZ(14.05, 0, 2.3, 3, 0.20))
for k in range(20):
    a = 2 * np.pi * k / 20
    st -= box(-0.45, 0.45, -0.35, 0.35, 0, m(1)).rotate([0, 0, np.degrees(a)]).translate([m(14.05 + 0.57 * np.cos(a)), m(0.57 * np.sin(a)), m(2.2)])
ust += st
koyu_u.append(st - CZ(14.05, 0, 2.3, 3, 0.36))
# vinc direkcigi (sag yanda)
ust += B(14.52, 14.78, -0.78, -0.52, 2.15, 2.45) + box(m(14.65) - 0.8, m(14.65) + 0.8, m(-0.65) - 0.8, m(-0.65) + 0.8, m(2.3), m(3.52))
ust += XZ([(14.70, 3.30), (14.70, 3.56), (14.25, 3.56), (14.25, 3.48), (14.55, 3.30)], -0.71, -0.59)
# dolap ustu: anten, ikaz lambasi, kamera
for x, y, z0, z1 in ((11.55, -0.45, 3.35, 3.93), (10.98, 0.55, 3.34, 3.66), (12.35, 0.75, 3.35, 3.60)):
    ust += box(m(x) - TEL / 2, m(x) + TEL / 2, m(y) - TEL / 2, m(y) + TEL / 2, m(z0), m(z1)) + CZ(x, y, z0, z0 + 0.09, 0.09)
f = CZ(12.75, -0.80, 3.30, 3.44, 0.08)
ust += B(12.65, 12.85, -0.90, -0.70, 3.0, 3.34) + f
kirmizi_u.append(f ^ B(12, 14, -2, 2, 3.34, 4))
kam = B(12.35, 12.65, -0.2, 0.2, 3.35, 3.47)
ust += kam
koyu_u.append(kam)
ust -= union(dowel_ust(x, ZU) for x in (9.0, 11.5))
# king pim yuvasi
KING = d_sect(3.0, 1.8)
ust -= socket(KING, 3.4).translate([m(13.75), 0, m(ZU)])
ust_renk = [("lastik", st - CZ(14.05, 0, 2.3, 3, 0.36)), ("jant", CZ(14.05, 0, 2.3, 3, 0.36)), ("kirmizi", union(kirmizi_u)), ("koyu", kam + union(hortum_u))]

# ------------------------------------------------------------ CEKICI ALT (bas asagi basilir)
ZC = 1.39
ca = B(12.25, 19.60, -0.86, 0.86, 0.72, ZC)
cg, cj = tekerler((13.01, 14.47, 18.80), 1.34)
ca_turuncu = []
for xs, x0, x1 in (((13.01, 14.47), 12.30, 15.20), ((18.80,), 18.14, 19.55)):
    bant, dolgu = kemer(xs, x0, x1, 1.08, ZC)
    ca += bant
    cg += dolgu - bant
for s in (1, -1):
    ca += B(12.25, 15.20, s * 0.8, s * 1.25, 1.27, ZC)              # arka camurluk
    ca += yuz(12.30, 12.42, 0.75, ZC, s, 0.86, -0.1, m(0.40))       # camurluk arkasi paclik
    # yan koruma ve alet sehpasi
    ca += yuz(15.22, 16.45, 0.72, ZC, s, 0.86, -0.1, m(0.30))
    for x in (15.30, 15.66, 16.02):
        ca -= yuz(x, x + 0.28, 0.80, 1.20, s, 1.16, -0.8, 1)
    # yakit tanki
    ca += YZ([(s * 0.8, 0.82), (s * 0.92, 0.72), (s * 1.13, 0.72), (s * 1.23, 0.82), (s * 1.23, ZC), (s * 0.8, ZC)], 16.52, 17.16)
    for x in (16.62, 17.0):
        ca -= yuz(x, x + 0.045, 0.6, 1.28, s, 1.23, -0.4, 1)
    # hava filtresi kutusu
    ca += yuz(17.20, 17.60, 0.72, ZC, s, 0.86, -0.1, m(0.38))
    for z in np.arange(0.84, 1.20, 0.09):
        ca -= yuz(17.25, 17.55, z, z + 0.035, s, 1.24, -0.4, 1)
    # kapi basamaklari
    ca += yuz(17.64, 18.12, 0.72, ZC, s, 0.86, -0.1, m(0.32))
    for z in (0.88, 1.13):
        ca -= yuz(17.70, 18.06, z, z + 0.12, s, 1.18, -1.4, 1)
# tampon: ince kiris, ortada geride vinc kutusu, alti acik
ca += B(19.55, 19.95, -0.70, 0.70, 0.72, ZC)
for y in (-0.45, -0.15, 0.15, 0.45):
    ca -= box(m(19.95) - 0.6, m(19.95) + 1, m(y) - 0.4, m(y) + 0.4, m(0.76), m(0.90))
kiris = XZ([(19.55, 0.90), (20.40, 0.90), (20.40, 1.14), (20.15, ZC), (19.55, ZC)], -1.27, 1.27)
kiris -= B(20.40 - 0.6 / K, 21, -0.28, 0.28, 0.97, 1.07)
ca += kiris
etek = XZ([(19.94, 0.72), (20.14, 0.91), (19.94, 0.91)], -0.83, 0.83)      # dilimli koruma saci
for y in np.arange(-0.70, 0.71, 0.14):
    etek -= B(19.99, 21, y - 0.022, y + 0.022, 0.6, 0.89)
ca += etek
ca_beyaz = []
for s in (1, -1):
    for y, l in ((0.84, ca_beyaz), (1.07, ca_turuncu)):
        c = cylx(m(20.38), m(20.40) + 0.45, s * m(y), m(1.02), 0.75, 24)
        ca += c; l.append(c)
    ca += XZ([(20.30, 0.90), (20.40, 0.90), (20.47, 0.97), (20.47, 1.07), (20.40, 1.14), (20.30, 1.14)],
             s * 0.48, s * 0.60)                                             # cekme kancalari
ca += cg
ca -= dowel_alt(16.5, ZC) + dowel_alt(18.0, ZC)
ca_renk = [("jant", cj), ("lastik", cg), ("turuncu", union(ca_turuncu)), ("beyaz", union(ca_beyaz)),
           ("koyu", B(19.5, 21, -2, 2, 0, ZC - 0.02) + B(15.0, 17.7, -0.9, 0.9, 0, 1.2))]

# ------------------------------------------------------------ CEKICI UST (kabin, kaput, dolaplar)
cu = B(12.25, 17.0, -0.86, 0.86, ZC, 1.47)
cu_cam, cu_koyu, cu_tur = [], [], []
# besinci teker plakasi ve king pim
cu += XZ([(13.05, ZC), (14.50, ZC), (14.05, ZU), (13.25, ZU)], -0.70, 0.70)
cu += peg(KING, 3.0).translate([m(13.75), 0, m(ZU)])
cu += B(14.6, 16.1, -0.55, 0.55, ZC, 1.62)
for s in (1, -1):
    cu += B(15.55, 15.95, s * 0.6, s * 1.05, ZC, 1.66)
for s in (1, -1):                                                   # kaz boynu altindaki oluklu kanallar
    kanal = XZ([(12.28, ZC), (12.98, ZC), (12.98, 1.54), (12.88, 1.62), (12.38, 1.62), (12.28, 1.54)], s * 0.45, s * 0.86)
    for x in (12.40, 12.55, 12.70, 12.85):
        kanal -= B(x, x + 0.045, -1, 1, 1.50, 1.7) + B(x, x + 0.045, s * 0.82, s * 0.9, ZC + 0.04, 1.7)
    cu += kanal
# kabin arkasi dolaplar
cu += B(16.00, 17.05, -1.23, 1.23, ZC, 2.28)
for s in (1, -1):
    cu -= cizgi_x(16.52, 1.46, 2.22, 1.23, s)
    cu -= cizgi_z(1.50, 16.05, 17.0, 1.23, s)
    for x in (16.07, 16.92):
        for z in (1.62, 1.88, 2.10):
            cu += yuz(x, x + 0.06, z, z + 0.07, s, 1.23, -0.1, 0.45)
# kabin
kabin = XZ([(17.00, ZC), (19.00, ZC), (19.00, 2.02), (18.62, 2.76), (18.45, 2.90), (17.10, 2.90), (17.00, 2.80)], -1.23, 1.23)
cu += kabin
# kaput: one dogru alcalir ve daralir
kaput = XZ([(18.90, ZC), (20.30, ZC), (20.30, 1.80), (20.10, 1.92), (18.90, 2.08)], -1.0, 1.0)
kaput ^= hull(B(18.8, 19.0, -1.0, 1.0, 1.0, 2.2), B(20.3, 20.32, -0.86, 0.86, 1.0, 2.2))
cu += kaput
# camurluklar (kemerli kalin)
for s in (1, -1):
    cam_l = XZ([(18.05, ZC), (19.75, ZC), (19.95, 1.59), (19.55, 1.68), (18.45, 1.68)], s * 0.9, s * 1.27)
    cu += cam_l
    far = B(19.60, 20.22, s * 0.78, s * 1.24, ZC, 1.66)
    cu += far
    oval = CrossSection.circle(m(0.075), 32).translate([m(s * 0.92), m(1.52)])
    oval += CrossSection.circle(m(0.075), 32).translate([m(s * 1.11), m(1.52)])
    oval += rect(m(s * 1.015) - m(0.095), m(1.445), m(s * 1.015) + m(0.095), m(1.595))
    koruma = c_yz(oval.offset(0.5, JT) - oval, m(20.22) - 0.1, m(20.22) + 0.4)
    far_cam = c_yz(oval, m(20.22) - 0.3, m(20.22) + 0.25)
    cu += koruma + far_cam
    cu_koyu.append(koruma); cu_tur.append(far_cam)
    sy = B(19.62, 19.82, s * 1.20, s * 1.29, 1.55, 1.62)
    cu += sy + B(19.62, 19.82, s * 1.1, s * 1.25, ZC, 1.60); cu_tur.append(sy)
# izgara: kaput burnuna oyulu, kalin yatay dilimli
cu += B(20.28, 20.33, -0.74, 0.74, ZC, 1.80) - B(20.2, 21, -0.69, 0.69, 1.41, 1.765)
for z in (1.42, 1.545, 1.67):
    for y0 in (-0.66, -0.32, 0.02, 0.36):
        d = B(20.30 - 0.8 / K, 21, y0, y0 + 0.30, z, z + 0.08)
        cu -= d; cu_koyu.append(B(20.30 - 1.2 / K, 20.30 - 0.75 / K, y0, y0 + 0.30, z, z + 0.08))
# kaput cizgileri
for s in (1, -1):
    cu -= XZ([(19.0, 1.99), (20.0, 1.83), (20.0, 1.87), (19.0, 2.03)], s * 0.55, s * 0.59)
    for x in (19.30, 19.60):
        cu -= yuz(x, x + 0.04, 1.70, 1.82, s, 0.93, -0.5, 1.2)


# on cam
def cam_duzlem(y0, y1, v0, v1, d0, d1):
    """Egik on cam duzlemi: v alt kenardan yukari (m), d yuzeyden disa (mm)."""
    a, b = np.array([19.00, 2.02]), np.array([18.62, 2.76])
    t = (b - a) / np.linalg.norm(b - a)
    n = np.array([t[1], -t[0]])
    pt = lambda v, d: a + t * v + n * d / K
    return XZ([tuple(pt(v0, d0)), tuple(pt(v0, d1)), tuple(pt(v1, d1)), tuple(pt(v1, d0))], y0, y1)


cu += cam_duzlem(-1.18, 1.18, 0.06, 0.80, -0.2, 0.45)
cu -= cam_duzlem(-1.10, 1.10, 0.12, 0.73, -0.45, 2.0)
cu_cam.append(cam_duzlem(-1.12, 1.12, 0.10, 0.75, -1.3, -0.40))
for y in (-0.75, 0.15):                                             # silecekler
    cu += cam_duzlem(y, y + 0.55, 0.14, 0.19, -0.6, 0.05)
# yan camlar ve kapi
for s in (1, -1):
    def cer(pts, pay, d0, d1):
        c = cs([(m(a), m(b)) for a, b in pts]).offset(pay, JT)
        return c_xz(c, s * (m(1.23) + d0), s * (m(1.23) + d1))
    on_cam = [(17.95, 2.10), (18.72, 2.10), (18.72, 2.18), (18.46, 2.66), (17.95, 2.66)]
    arka_cam = [(17.50, 2.10), (17.82, 2.10), (17.82, 2.66), (17.50, 2.66)]
    for p in (on_cam, arka_cam):
        cu += cer(p, 0.55, -0.1, 0.4)
        cu -= cer(p, 0.0, -0.5, 1.0)
        cu_cam.append(cer(p, 0.05, -1.3, -0.45))
    cu -= kapak(17.42, 18.80, 1.50, 2.78, 1.23, s, d=0.4)
    cu -= cizgi_x(17.88, 1.50, 2.05, 1.23, s)
    cu += yuz(17.95, 18.15, 1.92, 1.99, s, 1.23, -0.1, 0.5)          # kapi kolu
    cu += yuz(17.04, 17.38, 1.45, 2.82, s, 1.23, -0.1, 0.35)         # arka kose paneli
    # ayna: on direkte, alti 45 derece
    cu += hull(B(18.55, 18.70, s * 1.15, s * 1.21, 1.95, 2.62), B(18.55, 18.70, s * 1.32, s * 1.47, 2.25, 2.62))
    cu_koyu.append(B(18.45, 18.80, s * 1.30, s * 1.6, 2.15, 2.70))
    cu += B(18.62, 18.95, s * 0.9, s * 1.10, 1.6, 2.04)
# egzoz / hava borusu (sag)
boru = CZ(18.92, -1.27, ZC, 2.92, 0.085) + CZ(18.92, -1.27, 2.92, 3.02, 0.085, 0.17) + CZ(18.92, -1.27, 3.02, 3.16, 0.17)
boru += B(18.85, 19.0, -1.27, -0.9, ZC, 1.9)
cu += boru
cu_koyu.append(boru ^ B(18, 20, -2, 0, 1.55, 4))
# tavan
cu += B(17.30, 17.95, -0.45, 0.45, 2.88, 2.97)
cu -= B(17.36, 17.89, -0.39, 0.39, 2.945, 3) - B(17.42, 17.83, -0.33, 0.33, 2.9, 3.1)
for s in (1, -1):
    r = B(17.10, 18.35, s * 0.95, s * 1.03, 2.88, 2.99)
    cu += r
    ik = CZ(18.30, s * 0.72, 2.88, 3.05, 0.08)
    cu += ik; cu_tur.append(ik ^ B(17, 19, -2, 2, 2.92, 4))
    cu += B(17.12, 17.30, s * 0.55, s * 0.80, 2.88, 3.04)
cu -= dowel_ust(16.5, ZC) + dowel_ust(18.0, ZC)
cu_renk = [("cam", union(cu_cam)), ("turuncu", union(cu_tur)), ("koyu", union(cu_koyu))]

# ------------------------------------------------------------ DESTEK (dik konum)
ACI = 65.0
ca_, sa_ = np.cos(np.radians(ACI)), np.sin(np.radians(ACI))
T_DIK = [[ca_, 0, -sa_, sa_ * m(ZD)], [0, 1, 0, 0], [sa_, 0, ca_, m(ZD) - ca_ * m(ZD)]]     # pivot: (0, ZD)


def P(s, d=0.0):
    """Kanister alt yuzu boyunca s, altina dogru d (metre), guverteye gore."""
    return (s * ca_ + d * sa_, s * sa_ - d * ca_)


def destek_profil():
    R = lambda *p: cs([(m(a), m(b)) for a, b in p])
    taban = R((0.35, 0), (4.60, 0), (4.60, 0.30), (0.35, 0.40))
    ray = R(P(0.35), P(4.55), P(4.55, 0.42), P(0.35, 0.42))
    c = taban + ray
    for a, b in (((4.30, 0.15), P(3.55, 0.25)), ((2.55, 0.15), P(1.75, 0.25))):
        mid = tuple(np.add(a, b) / 2)
        c += CrossSection.batch_hull([CrossSection.circle(m(0.14), 24).translate([m(a[0]), m(a[1])]),
                                      CrossSection.circle(m(0.14), 24).translate([m(mid[0]), m(mid[1])])])
        c += CrossSection.batch_hull([CrossSection.circle(m(0.09), 24).translate([m(mid[0]), m(mid[1])]),
                                      CrossSection.circle(m(0.09), 24).translate([m(b[0]), m(b[1])])])
    c ^= R((-1, 0), (7, 0), (7, 6), (-1, 6))
    for a in ((4.30, 0.15), (2.55, 0.15), P(3.55, 0.25), P(1.75, 0.25)):
        c -= CrossSection.circle(0.8, 24).translate([m(a[0]), m(a[1])])
    return c


def destek(s):
    d = c_xz(destek_profil(), s * (DYC - DT / 2), s * (DYC + DT / 2)).translate([0, 0, m(ZD)])
    for x, lx in PX:
        d += peg(pim_sec(lx, s), PIM_BOY).mirror([0, 0, 1]).translate([m(x), s * PY, m(ZD)])
        yv = socket(pim_sec(lx, s), PIM_BOY + 0.4).mirror([0, 0, 1]).translate([m(x), s * PY, m(ZD)])
        d -= yv.transform(T_DIK)
    return d


des = destek(1) + destek(-1)

# ------------------------------------------------------------ PIMLER (dort adet)
def pim_tek():
    p = peg(dowel, DOWEL_BOY - 0.1)
    return p + p.mirror([0, 0, 1])


DOW = [(9.0, ZU), (11.5, ZU), (16.5, ZC), (18.0, ZC)]
pimler = union(pim_tek().translate([m(x), 0, m(z)]) for x, z in DOW)
pim_baski = union(pim_tek().rotate([90, 0, 0]).translate([i * 6.0, 0, 0]) for i in range(4))

# ------------------------------------------------------------ STAND
SX0, SX1, SY, ZS, KAL = m(-1.25), m(21.05), m(1.90), 0.6, 3.2
XS = m(9.9)                                  # iki parcanin ayrimi
levha = xy([[SX0 + 3, -SY], [SX1 - 3, -SY], [SX1, -SY + 3], [SX1, SY - 3], [SX1 - 3, SY], [SX0 + 3, SY], [SX0, SY - 3], [SX0, -SY + 3]], ZS - KAL, ZS)
for x in (2.08, 3.67, 13.01, 14.47, 18.80):
    for s in (1, -1):
        cukur = c_xz(CrossSection.circle(m(TR) + 0.15, 96).translate([m(x), m(TR)]), s * (m(TI) - 0.3), s * (m(TO) + 0.3))
        levha -= cukur
AD = "SİPER ÜRÜN-1"
yazi, w = kalin_yazi(AD, 5.0)
yazilar = yazi.translate([m(6.2) - w / 2, -SY + 1.0]) + ots(SX1 - 3.0, -SY + 2.0)     # on kenarda, aracin disinda
kab = yazilar.extrude(0.41).translate([0, 0, ZS - 0.01])


def dil_plan(x, y, w0, w1, boy, pay=0.0):
    """Kuyruklu (kirlangic) dil, +x yonune."""
    c = cs([(x - 0.01, y - w0 / 2), (x + boy, y - w1 / 2), (x + boy, y + w1 / 2), (x - 0.01, y + w0 / 2)])
    return c.offset(pay, JT) if pay else c


DILLER = ((-SY * 0.5, 7.0, 10.0), (SY * 0.5, 5.0, 8.0))
alt_dil = union(dil_plan(XS, y, a, b, 6.0).extrude(KAL).translate([0, 0, ZS - KAL]) for y, a, b in DILLER)
alt_yuva = union(dil_plan(XS, y, a, b, 6.0, CL).extrude(KAL + 2).translate([0, 0, ZS - KAL - 1]) for y, a, b in DILLER)
kesim = box(SX0 - 5, XS, -SY - 5, SY + 5, -20, 20)
st_arka = (levha ^ kesim) + alt_dil + (kab ^ kesim)
st_on = (levha - kesim) - alt_yuva + (kab - kesim) - alt_yuva

# ------------------------------------------------------------ parcalar ve renk
TUM = {
    "romork_arka": (ar, ar_renk), "romork_on": (on, on_renk), "romork_ust": (ust, ust_renk),
    "cekici_alt": (ca, ca_renk), "cekici_ust": (cu, cu_renk), "kutular": (kut, kut_renk),
    "destek": (des, []), "pimler": (pimler, []),
}


def boya(govde, liste, ana="kum"):
    out, kalan = {}, govde
    for renk, mask in liste:
        if mask.is_empty():
            continue
        p = kalan ^ mask
        out[renk] = out.get(renk, Manifold()) + p
        kalan = kalan - mask
    out[ana] = out.get(ana, Manifold()) + kalan
    return out


parcalar = {n: (g, boya(g, r, "koyu" if n == "pimler" else "kum")) for n, (g, r) in TUM.items()}

BAS_ASAGI = [[1, 0, 0], [0, -1, 0], [0, 0, -1]]
des_baski = destek(1).rotate([90, 0, 0])        # ic yuz tablada, pimler tablaya degiyor
des_baski = des_baski.translate([0, 0, -des_baski.bounding_box()[2]])
d2 = destek(-1).rotate([-90, 0, 0])
d2 = d2.translate([0, 0, -d2.bounding_box()[2]])
b1, b2 = des_baski.bounding_box(), d2.bounding_box()
d2 = d2.translate([b1[0] - b2[0], b1[4] - b2[1] + 3, 0])
stl = {
    "1_romork_arka": (ar, BAS_ASAGI), "2_romork_on": (on, BAS_ASAGI), "3_romork_ust": (ust, DIK),
    "4_cekici_alt": (ca, BAS_ASAGI), "5_cekici_ust": (cu, DIK), "6_kutular": (kut, BAS_ASAGI),
    "7_destek_2adet": (des_baski + d2, DIK), "8_pim_4adet": (pim_baski, DIK),
    "9_stand_arka": (st_arka, DIK), "10_stand_on": (st_on, DIK),
}

if __name__ == "__main__":
    OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(__file__) or ".")
    RGB.update({"kum": [0.52, 0.37, 0.19, 0.0, 0.6], "jant": [0.55, 0.42, 0.25, 0.0, 0.5], "turuncu": [0.75, 0.22, 0.01, 0.0, 0.4],
                "cam": [0.012, 0.022, 0.035, 0.5, 0.06], "koyu": [0.022, 0.022, 0.022, 0.0, 0.6], "golge": [0.2, 0.14, 0.07, 0.0, 0.7]})
    KU = lambda x0, x1, y0, y1: box(m(x0), m(x1), y0, y1, -20, 80)
    yaz(OUT, {
        "ad": "siper", "parcalar": parcalar, "stl": stl,
        "stand_renk": {"stand": (st_arka + st_on) - kab, "beyaz": kab},
        "stand_alt": ZS - KAL - 0.02,
        "explode": {"romork_arka": (-25, 0, 0), "romork_on": (0, 0, 0), "romork_ust": (0, 0, 42), "cekici_alt": (45, 0, 0),
                    "cekici_ust": (45, 0, 34), "kutular": (-25, 0, 55), "destek": (-25, 0, 0), "pimler": (20, 0, 18)},
        "kesitler": [(["romork_arka", "romork_on", "romork_ust", "kutular", "cekici_alt", "cekici_ust", "pimler"], KU(-5, 25, 0.0, 0.2), 0, (0, 0, 0)),
                     (["romork_arka", "destek"], box(-60, m(6), PY - 0.1, PY + 0.1, -20, 150), 0, (0, 0, -90))],
        "merkez": (m(9.9), 0, m(1.6)), "parcalar_cam": ((-230, -330, 250), (125, 0, 35), 55),
        "montaj_cam": ((140, -600, -10), (140, 0, -10), 370),
        "shots": [
            ("render_34.png", (505, -310, 140), (150, 0, 20), 62, 0, (2000, 1300), True, False),
            ("render_arka.png", (-300, -190, 100), (80, 0, 28), 75, 0, (1800, 1300), True, False),
            ("render_yan.png", (138, -900, 30), (138, 0, 30), 0, 305, (2400, 800), True, False),
            ("render_on.png", (900, 0, 30), (0, 0, 30), 0, 75, (1100, 1100), True, False),
            ("render_ust.png", (138, -0.1, 900), (138, 0, 0), 0, 305, (2400, 700), True, False),
            ("render_detay_on.png", (390, -140, 80), (250, 0, 27), 85, 0, (1800, 1300), True, False),
            ("render_stand.png", (450, -370, 220), (140, 0, 8), 60, 0, (2000, 1300), False, True),
        ],
    })
    # dik konum gorunumu icin ek katmanlar
    import json
    LAY = os.path.join(OUT, "_katman")
    J = json.load(open(os.path.join(LAY, "yerlesim.json")))
    J["dik"] = []
    J["dik_cam"] = ((470, -360, 190), (130, 0, 42), 62)
    for col, g in parcalar["kutular"][1].items():
        g2 = g.transform(T_DIK)
        write_stl(g2, os.path.join(LAY, f"dik__kutular__{col}.stl")); J["dik"].append([col, f"dik__kutular__{col}.stl"])
    json.dump(J, open(os.path.join(LAY, "yerlesim.json"), "w"))
    for n, (g, _) in parcalar.items():
        print(n, "hacim", round(g.volume()), "govde", len(g.decompose()))
