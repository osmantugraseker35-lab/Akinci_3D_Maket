"""Bayraktar AKINCI insansiz hava araci - 1:100 basilabilir maket.
Olculer: boy 12.2 m, aciklik 20 m, yukseklik 4.1 m (Baykar). Yan ve plan profil
Baykar ve Wikimedia Commons fotograflarindan oranlandi.
s: burun ucundan geriye metre, y: eksenden sola metre, z: yerden yukari metre.
Calistirma: python akinci.py <klasor>"""
import os, sys
import numpy as np
from ortak import *
from manifold3d import Error, Mesh

S = 10.0                          # 1 m = 10 mm
X = lambda s: -s * S
xz = lambda pts: [(X(s), z*S) for s, z in pts]
DIH = 2.0                         # kanat dihedrali
ZW = 18.2                         # kanat alt yuzunun eksendeki yuksekligi
Y0 = 7.0                          # kanat kok yuzu
TUM = box([-999, -999, -999], [999, 999, 999])
SOL_Y = box([-999, 0, -999], [999, 999, 999])
SAG_Y = box([-999, -999, -999], [999, 0, 999])


def cizgi(pts, en=0.4):
    """2B cizgi boyunca oluk kesiti"""
    kare = lambda p: CrossSection.square([en, en]).translate([p[0] - en/2, p[1] - en/2])
    c = [CrossSection.batch_hull([kare(a), kare(b)]) for a, b in zip(pts, pts[1:])]
    out = c[0]
    for q in c[1:]:
        out = out + q
    return out


def yan_cizgi(pts, en=0.4):      # yandan gorunuste (s,z), iki yuze de
    return cizgi(xz(pts), en).extrude(80).rotate([90, 0, 0]).translate([0, 40, 0])


def ust_cizgi(pts, en=0.4):      # ustten gorunuste (s,y metre)
    return cizgi([(X(s), y*S) for s, y in pts], en).extrude(80).translate([0, 0, -30])


def yan_kutu(s0, s1, z0, z1, en=0.4):
    return yan_cizgi([(s0, z0), (s1, z0), (s1, z1), (s0, z1), (s0, z0)], en)


def daire(x, z, r, n=56):
    return CrossSection.circle(r, n).translate([x, z])


def xz_e(c, y0, y1):
    return c.extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])


# ------------------------------------------------------------ govde
# (s, yari en, z alt, z ust, superelips ussu), metre
ST = [(.02, .07, 1.05, 1.17, 2.0), (.12, .19, .99, 1.28, 2.0), (.32, .30, .95, 1.41, 2.1), (.80, .45, .98, 1.66, 2.2),
      (1.40, .54, 1.01, 1.91, 2.3), (2.00, .59, 1.02, 2.09, 2.4), (2.90, .63, 1.02, 2.30, 2.5), (3.60, .66, 1.02, 2.34, 2.5),
      (4.40, .66, 1.02, 2.31, 2.5), (5.30, .62, 1.02, 2.13, 2.5), (6.30, .52, 1.02, 2.02, 2.4), (7.20, .42, 1.05, 1.95, 2.3),
      (8.20, .34, 1.13, 1.89, 2.2), (9.20, .28, 1.24, 1.85, 2.1), (10.00, .22, 1.38, 1.81, 2.0), (10.70, .09, 1.55, 1.73, 2.0)]


def loft(tablo, d=0.0, n=150, seg=96):
    """d: yuzeyden iceri (+) / disari (-) otelenmis kopya, mm"""
    return govde([(X(s), w*S - d, a*S + d, b*S - d, e) for s, w, a, b, e in tablo], n, seg)


GOV = loft(ST)

# dikey kuyruk ve ustundeki cikintilar
FIN_P = [(8.55, 1.70), (9.00, 1.95), (9.22, 2.30), (9.80, 4.10), (10.62, 4.10), (10.50, 2.00), (10.48, 1.55), (9.40, 1.60)]
FIN = prism_xz(xz(FIN_P), -1.1, 1.1)


def tel(s0, s1, z, k, y):
    return box([X(s1), -y, z*S - k/2], [X(s0), y, z*S + k/2])


KUYRUK_UC = (tel(9.25, 9.90, 4.06, .8, .4)                                   # ust boru, one uzanir
             + prism_xz(xz([(9.28, 4.02), (9.36, 4.02), (9.42, 3.88), (9.35, 3.86)]), -.4, .4)
             + tel(10.45, 10.80, 3.40, .5, .25) + tel(10.42, 10.78, 2.75, .5, .25))  # firar kenari telleri


def kapsul(s0, s1, z, y, r=.65):
    return hull(ball((X(s0) - r, y, z*S), r, 20), ball((X((s0 + s1)/2), y, z*S), r, 20), ball((X(s1), y, z*S), .3, 16))


# hucum kenari tepesinde bir, iki yanda uc kucuk kapsul
KUYRUK_UC = KUYRUK_UC + kapsul(9.56, 9.98, 3.74, 0.0, .85)
for z_, s0_, s1_ in ((3.63, 9.95, 10.48), (2.90, 9.72, 10.26), (2.38, 9.56, 10.06)):
    KUYRUK_UC = KUYRUK_UC + kapsul(s0_, s1_, z_, 1.1) + kapsul(s0_, s1_, z_, -1.1)

# arka alttaki damla anten ve dikmesi
RADOM = hull(*[ball((X(s), 0, z*S), r, 28) for s, z, r in ((8.93, 1.00, 1.1), (9.12, .99, 1.75), (9.36, 1.01, 1.45), (9.52, 1.03, .7))])
RADOM = RADOM + prism_xz(xz([(8.95, 1.35), (9.38, 1.45), (9.26, 1.00), (9.04, 1.00)]), -.8, .8)

# karin ortasindaki elektro-optik kure
EO_C = (X(6.55), 0.0, 7.9)
EO = ball(EO_C, 2.35, 56) + cyl((EO_C[0], 0, 8.0), (EO_C[0], 0, 11.5), 1.7)

# burun alti uzun kapak ve kucuk antenler
BURUN_ALT = (prism_xz(xz([(.92, 1.03), (1.02, .88), (1.72, .88), (1.76, 1.05)]), -1.1, 1.1)
             + prism_xz(xz([(2.16, 1.05), (2.20, .88), (2.55, .88), (2.66, 1.05)]), -1.1, 1.1))
ANTEN = (prism_xz(xz([(.98, .95), (1.12, .95), (1.16, .70), (1.07, .70)]), -.5, .5)
         + prism_xz(xz([(3.02, 1.06), (3.34, 1.06), (3.38, .68), (3.27, .68)]), -.5, .5)      # karin anteni
         + prism_xz(xz([(7.55, 1.12), (7.80, 1.12), (7.86, .88), (7.76, .88)]), -.5, .5)
         + prism_xz(xz([(6.75, 1.90), (7.02, 1.90), (7.06, 2.13), (6.93, 2.13)]), -.5, .5)     # sirt anteni
         + prism_xz(xz([(7.50, 1.86), (7.66, 1.86), (7.66, 2.02), (7.55, 2.02)]), -.5, .5))
BURUN_ALT = BURUN_ALT + ANTEN
# ust SATCOM diski ve burun ustu hava verisi borusu
DISK = hull(ball((X(2.22), 0, 2.03*S), 1.5, 32), ball((X(2.55), 0, 2.09*S), 1.5, 32))
BORU = box([X(.72), -.5, 1.66*S], [X(.40), .5, 1.66*S + .9]) + prism_xz(xz([(.66, 1.52), (.84, 1.52), (.74, 1.70), (.66, 1.70)]), -.5, .5)


# ------------------------------------------------------------ yatay kuyruk (govde yarilariyla tek parca)
def simetrik(sle, ste, y, zc, t):
    """simetrik kesit: ust ve alt yuz"""
    u = np.array([0, .03, .1, .22, .4, .6, .8, .93, 1.0])
    f = np.array([.25, .55, .83, .99, .96, .76, .50, .34, .28])
    ust = [(X(sle + (ste - sle)*a), y, zc + max(b*t/2, .23)) for a, b in zip(u, f)]   # firar kenari en az 0.46
    return ust + [(p[0], p[1], 2*zc - p[2]) for p in ust]


STAB_K = [(0.0, 9.90, 11.25, 16.3, 2.0), (3.0, 10.02, 11.32, 15.9, 1.9), (25.0, 11.22, 12.12, 12.8, 1.1),
          (26.0, 11.38, 12.20, 12.66, .9)]


def stab(k):
    out = Manifold()
    for a, b in zip(STAB_K, STAB_K[1:]):
        out = out + hull_pts(simetrik(a[1], a[2], k*a[0], a[3], a[4]) + simetrik(b[1], b[2], k*b[0], b[3], b[4]))
    return out


STAB = stab(1) + stab(-1)
# oluklar altinda 0.6 et kalsin
oz = union([hull_pts([(X(q[s_]), k*q[0], q[3] + dz) for q in (a, b) for s_ in (1, 2) for dz in (-.3, .3)])
            for k in (1, -1) for a, b in zip(STAB_K, STAB_K[1:])]) ^ STAB
# irtifa dumeni ayrim cizgisi (ust ve alt yuz)
oluk = union([ust_cizgi([(10.88, k*.35), (11.82, k*2.42)]) + ust_cizgi([(10.88, k*.35), (11.45, k*.35)])
              + ust_cizgi([(11.82, k*2.42), (12.25, k*2.42)]) for k in (1, -1)])
kabuk = STAB - (STAB.translate([0, 0, .25]) ^ STAB.translate([0, 0, -.25]))
STAB = STAB - (kabuk ^ oluk)
alt_iz = union([ust_cizgi([(s0, k*y), (s0 + .16, k*y)], .6) for k in (1, -1) for s0, y in ((10.95, .9), (11.33, 1.8))])
STAB = STAB - ((STAB - STAB.translate([0, 0, .25])) ^ alt_iz) + oz


# ------------------------------------------------------------ kanat (yerel: alt yuz z=0)
# (y, hucum kenari s, firar kenari s, kalinlik, alt yuzun yukselmesi)
PLAN_KOK = [(Y0/S, 3.90, 6.48, .36, 0), (1.00, 3.93, 6.20, .34, 0), (1.40, 3.98, 5.98, .32, 0), (2.25, 4.12, 5.76, .28, 0),
            (3.20, 4.28, 5.62, .24, 0), (6.00, 4.72, 5.90, .19, 0)]
PLAN_UC = [(6.00, 4.72, 5.90, .19), (7.60, 4.97, 6.03, .18), (8.60, 5.22, 6.22, .17), (9.00, 5.46, 6.40, .15),
           (9.35, 5.80, 6.62, .14), (9.65, 6.24, 6.88, .12), (9.87, 6.72, 7.11, .11), (10.00, 7.20, 7.35, .10)]
_u = np.array(PLAN_UC, float)
_y = np.unique(np.concatenate([np.linspace(6.0, 8.6, 14), np.linspace(8.6, 10.0, 29)]))
UC_Y0, UC_H = 7.5, .65              # kivrimin basladigi yer ve uctaki yukselme (m)
PLAN = PLAN_KOK[:-1] + [tuple([float(v)] + [float(pchip(_u[:, 0], _u[:, k], v)) for k in (1, 2, 3)]
                              + [UC_H*max(0.0, (float(v) - UC_Y0)/(10.0 - UC_Y0))**2]) for v in _y]


def kesit(y, sle, ste, t, z):
    return (X(sle), (ste - sle)*S, y*S, z*S, t*S, .9 if y < 9.0 else .8)


KANAT = kanat([kesit(*p) for p in PLAN])
PITOT = box([X(4.50), 64.6, 0], [X(5.05), 65.6, 1.0])


def le(y):
    return float(np.interp(y, [p[0] for p in PLAN], [p[1] for p in PLAN]))


def te(y):
    return float(np.interp(y, [p[0] for p in PLAN], [p[2] for p in PLAN]))


def kanat_cizgileri(m):
    """flap, kanatcik ve panel cizgileri: ust ve alt yuze 0.25 derin"""
    ara = lambda y, o: le(y) + (te(y) - le(y))*o
    hat = lambda y0, y1, o: [(ara(y, o), y) for y in np.linspace(y0, y1, 8)]
    ortak = [hat(1.35, 2.05, .74), hat(2.55, 5.6, .72), hat(5.75, 7.15, .70)]
    ortak += [[(ara(y, o), y), (te(y) + .1, y)] for y, o in ((1.35, .74), (2.05, .74), (2.55, .72), (5.6, .72), (5.75, .70), (7.15, .70))]
    ust = ortak + [hat(2.9, 9.0, .30), [(le(1.5) - .1, 1.5), (ara(1.5, .74), 1.5)], [(le(6.0) - .1, 6.0), (ara(6.0, .3), 6.0)]]
    ust_m = union([ust_cizgi(h) for h in ust])
    alt_m = union([ust_cizgi(h) for h in ortak])
    alt_m += union([ust_cizgi([(ara(y, .52), y), (ara(y, .64), y)], .6) for y in (1.7, 2.9, 4.2, 5.4)])
    govde_ic = m.translate([0, 0, -.25])
    return m - ((m - govde_ic) ^ ust_m) - ((m - m.translate([0, 0, .25])) ^ alt_m)


KANAT = kanat_cizgileri(KANAT)
# en uctaki iplik gibi sivrilik basilmiyor, kesim yonunde kirp
KANAT = KANAT - hull_pts([(x, y, z) for x in (-90.0, -60.0) for y in (x + 171.5, 130.0) for z in (-5.0, 30.0)])


KES = 123.0                       # kesim duzlemi (yerel): y - x = KES
BIN, BIN_H = 3.0, .82             # bindirme boyu ve kalinligi


def bindirme(pay=0.0):
    """kesim yuzunden uca uzanan alt dil; ucu 45 derece, desteksiz"""
    out = []
    for y in np.linspace(5.9, 7.8, 19):
        for s in (le(y) + .15, le(y) + .62):
            out.append((X(s), y*S))
    iz = cs(out[0::2] + out[1::2][::-1])
    if pay:
        iz = iz.offset(pay, JoinType.Miter, 3.0)

    def serit_(d0, d1, z0, z1):
        yari = d0*np.sqrt(2) + KES, d1*np.sqrt(2) + KES
        p = [(x, x + c) for c in yari for x in (-90.0, -30.0)]
        return hull_pts([(x, y, z) for x, y in p for z in (z0, z1)])
    govde_ = hull(serit_(-.05, -.04, -.02, BIN_H + pay), serit_(BIN - BIN_H - .02 + pay, BIN - BIN_H + pay, -.02, BIN_H + pay))
    govde_ = govde_ + hull(serit_(BIN - BIN_H - .02 + pay, BIN - BIN_H + pay, -.02, BIN_H + pay),
                           serit_(BIN - .02 + pay, BIN + pay, -.02, 0.02))
    return govde_ ^ iz.extrude(BIN_H + pay + .1).translate([0, 0, -.05])


def uc_yari():
    """yerel cercevede y - x > KES"""
    return hull_pts([(x, y, z) for x in (-90.0, -30.0) for y in (x + KES, 130.0) for z in (-5.0, 30.0)])


def kanada_tasi(m, k):
    """yerel kanat cercevesinden ucaga; k=+1 sol, -1 sag"""
    if k < 0:
        m = m.mirror([0, 1, 0])
    return turn(m, (1, 0, 0), k*DIH).translate([0, 0, ZW])


# ------------------------------------------------------------ motor kaportalari
YN = 22.5          # motor ekseni
ZN = 16.6
XP = -36.3         # pervane gobegi arka yuzu
XK = -36.5         # kaporta on yuzu


def motor_loft(st, k, n=60):
    return govde(st, n, 72).translate([0, k*YN, 0])


# (x, yari en, z alt, z ust, us)
NAS = [(-60.0, 1.0, 17.2, 19.6, 2.0), (-56.0, 2.8, 15.0, 20.6, 2.2), (-50.0, 3.8, 13.0, 21.0, 2.4),
       (-44.0, 3.9, 12.6, 20.8, 2.4), (-39.0, 3.5, 13.0, 20.0, 2.3), (XK, 2.8, 14.0, 19.7, 2.2)]
# kanat ustune binen ust kaporta
UST = [(-61.0, 1.7, 17.6, 20.2, 2.0), (-57.5, 3.6, 17.6, 21.2, 2.2), (-53.0, 4.3, 17.6, 22.2, 2.3), (-46.0, 4.8, 17.6, 22.9, 2.4),
       (-41.0, 4.7, 17.6, 22.4, 2.4), (XK, 3.3, 17.6, 20.8, 2.2)]


def kanat_alt_yarim(m, k, ust=False):
    """m'nin kanat alt duzlemine gore ust (ust=True) ya da alt parcasi"""
    n = [0, -k*np.sin(np.radians(DIH)), np.cos(np.radians(DIH))]
    d = ZW*np.cos(np.radians(DIH))
    return m.trim_by_plane(n, d) if ust else m.trim_by_plane([-v for v in n], -d)


def ust_kaporta(k):
    m = motor_loft(UST, k)
    kab = m - motor_loft([(x, w - .35, a + .35, b - .35, e) for x, w, a, b, e in UST], k)
    giris = prism_xz([(-41.4, 19.7), (-44.6, 20.6), (-44.6, 18.8)], k*YN - 9, k*YN + 9)
    halkalar = box([-40.6, k*YN - 9, 0], [-40.2, k*YN + 9, 40]) + box([-52.2, k*YN - 9, 0], [-51.8, k*YN + 9, 40])
    return kanat_alt_yarim(m - (kab ^ (giris + halkalar)), k, True)


# askilarin aciklik boyunca yerleri (m)
ASKI_Y = (1.35, 3.55, 4.75, 5.95)


def aski(y):
    """bos silah askisi: ince dikme ve alt ray. Yerel cercevede, alt yuz z=0"""
    s0, s1 = le(y) - .28, le(y) + .74
    g = prism_xz([(X(s0), 0), (X(s1), 0), (X(s1 - .10), -2.3), (X(s0 + .22), -2.3)], y*S - .6, y*S + .6)
    ray = prism_xz([(X(s0 + .14), -2.1), (X(s1 - .06), -2.1), (X(s1 - .10), -3.0), (X(s0 + .24), -3.0)], y*S - .8, y*S + .8)
    for s in (s0 + .34, s1 - .30):       # kanca pabuclari
        ray = ray + box([X(s) - .7, y*S - .8, -3.35], [X(s) + .7, y*S + .8, -2.9])
    cizik = box([X(s1) - 1, y*S - 2, -1.4], [X(s0) + 1, y*S + 2, -1.05]) - box([-999, y*S - .4, -9], [999, y*S + .4, 9])
    return g + ray - cizik


def serit():
    """askilari kaportaya baglayan gomme kusagin 2B dis hatti (yerel)"""
    ys = [YN/S, 3.55, 4.75, 5.95]
    sm = [le(y) + .30 for y in ys]
    pts = [(X(s - .14), y*S) for s, y in zip(sm, ys)] + [(X(s + .14), y*S) for s, y in zip(sm, ys)][::-1]
    pts[0] = (pts[0][0], YN)
    return pts


def kaporta(k):
    nas = motor_loft(NAS, k)
    # cene hava alagi
    cene = govde([(-48.0, 1.3, 13.0, 15.0, 2.6), (-42.0, 2.1, 11.4, 15.0, 2.8), (XK, 2.0, 11.5, 14.8, 2.8)], 24, 48)
    nas = nas + cene.translate([0, k*YN, 0])
    for yon_ in (1, -1):                      # yan egzoz borulari
        a = np.array((-40.2, k*YN + yon_*2.6, 16.9))
        b = np.array((-44.4, k*YN + yon_*4.9, 16.9))
        boru = hull(ball(a, 1.25, 24), ball(b, 1.0, 24))
        destek = hull(ball(b, .9, 24), ball((-42.5, k*YN + yon_*2.8, 19.2), .8, 16), ball((-45.5, k*YN + yon_*2.8, 18.0), .8, 16))
        nas = nas + boru + destek
        u = (b - a)/np.linalg.norm(b - a)
        nas = nas - cyl(b - u*1.4, b + u*2.5, .62, seg=20)
    nas = kanat_alt_yarim(nas, k)
    nas = nas - govde([(XK - 3.0, 1.45, 12.2, 13.9, 2.6), (XK + 1, 1.45, 12.2, 13.9, 2.6)], 4, 40).translate([0, k*YN, 0])
    return nas


TB = .55                     # gomme dil yuksekligi


def dil_2b():
    """yerel cercevede, kanada gomulen ust yuzun izi"""
    c = cs(serit())
    c = c + CrossSection.square([1.2, .8]).translate([X(le(5.95) + .30) - .6, 59.2])
    for y in ASKI_Y:
        s0, s1 = le(y) - .28, le(y) + .74
        c = c + CrossSection.square([(s1 - s0)*S, 1.2]).translate([X(s1), y*S - .6])
    # kaportanin kanada degen yuzunun tamami dile girer, yoksa baskida havada etek kalir
    iz = turn(kaporta(1).translate([0, 0, -ZW]), (1, 0, 0), -DIH).slice(-.03)
    c = c + iz
    # ic aski: kaportaya kusakla bagli
    y = ASKI_Y[0]
    sm = le(y) + .42
    c = c + cs([(X(sm - .14), y*S), (X(sm + .14), y*S), (X(5.00), YN), (X(4.72), YN)])
    return c.offset(.5, JoinType.Miter, 3.0).offset(-.5, JoinType.Miter, 3.0)      # ince dil arasi et kalmasin


DIL = dil_2b()


def motor_aski(k):
    nas = kaporta(k)
    askilar = union([aski(y) for y in ASKI_Y])
    dil = DIL.extrude(TB + .02).translate([0, 0, -.02])
    # yuze yapisik ince kusak: dilin altinda 0.5 et, kaportaya ve askilara baglanir
    kusak = DIL.extrude(.62).translate([0, 0, -.6])
    m = kanada_tasi(askilar + dil + kusak, k) + nas
    # kaporta panel cizgileri
    halka = lambda x: box([x - .2, k*YN - 9, 0], [x + .2, k*YN + 9, 40])
    kab = nas - motor_loft([(x, w - .25, a + .25, b - .25, e) for x, w, a, b, e in NAS], k)
    return m - (kab ^ (halka(-38.6) + halka(-49.5)))


def yuva_2b():
    return DIL.offset(BOSLUK, JoinType.Miter, 3.0)


# ------------------------------------------------------------ pervane (yerel: eksen x, arka yuz x=XP)
a = np.linspace(0, 2*np.pi, 56, endpoint=False)
spin = [np.column_stack([np.full(56, XP + x), r*np.cos(a), r*np.sin(a)])
        for x, r in ((0, 2.35), (1.6, 2.33), (3.0, 2.05), (4.4, 1.5), (5.4, .9), (6.1, .35))]
SPINNER = union([hull_pts(np.vstack(p)) for p in zip(spin, spin[1:])])
zz = np.array([1.5, 3.5, 6.0, 8.5, 9.8, 10.5])
zi = np.linspace(1.5, 10.5, 30)
on_k = pchip(zz, np.array([-.65, -.85, -1.05, -.95, -.70, -.25]), zi)
ar_k = pchip(zz, np.array([.65, .80, 1.05, 1.00, .75, .25]), zi)
pala = prism_yz(list(zip(on_k, zi)) + list(zip(ar_k, zi))[::-1], XP, XP + .9)
PERVANE = SPINNER
for i in range(5):
    PERVANE = PERVANE + turn(pala, (1, 0, 0), 72*i)
PERVANE = PERVANE - (cyl([XP + 1.9, 0, 0], [XP + 2.2, 0, 0], 6) - cyl([XP + 1.8, 0, 0], [XP + 2.3, 0, 0], 2.05))
pervane_yeri = lambda k: PERVANE.translate([0, k*YN, ZN])

# ------------------------------------------------------------ inis takimlari
XG = X(4.90)                 # ana teker
RA, RB = 2.25, 1.8           # teker yaricaplari
ZA = .72*RA                  # tabani duz: teker merkezi


def teker(y0, y1, x, zc, r):
    """y ekseninde teker, iki yuzunde jant cukuru"""
    t = cyl([x, y0, zc], [x, y1, zc], r, seg=56)
    for y, d in ((y0, 1), (y1, -1)):
        jant = cyl([x, y - d, zc], [x, y + d*.3, zc], r*.55) - cyl([x, y - 2, zc], [x, y + 2, zc], r*.22)
        t = t - jant
    return t


def ana_takim():
    out = box([XG - 1.6, -3.8, 10.1], [XG + 1.6, 3.8, 12.9])
    for k in (1, -1):
        ust = np.array((XG, k*2.7, 11.4)); alt = np.array((XG, k*10.9, ZA))
        out = out + cyl(ust, alt, 1.15, 1.0, 24) + ball(ust, 1.15, 24)
        out = out + cyl(ust + (alt - ust)*.45, ust + (alt - ust)*.80, 1.4, 1.02, seg=24)
        out = out + cyl(alt, (XG, k*12.1, ZA), 1.0, seg=20) + ball(alt, 1.0, 20)
        out = out + teker(min(k*11.6, k*13.4), max(k*11.6, k*13.4), XG, ZA, RA)
    return out.trim_by_plane((0, 0, 1), 0.0)


ANA = ana_takim()
xn, zn = X(1.98), RB
BURUN_P = (cs([(xn - 1.3, 11.0), (xn + 1.3, 11.0), (xn + .9, 7.6), (xn + .8, 5.2), (xn - .8, 5.2), (xn - .9, 7.6)])
           + cs([(xn - .8, 5.6), (xn + .8, 5.6), (xn + .75, zn), (xn - .75, zn)])
           + cs([(xn + .5, 7.8), (xn + 2.1, 5.6), (xn + .5, 3.6)])
           + daire(xn, zn, RB))
BURUN_P = BURUN_P - cs([(xn + .5, 6.7), (xn + 1.1, 5.6), (xn + .5, 4.7)])
BURUN = xz_e(BURUN_P, -1.0, 1.0)
jant = cyl([xn, 0, zn], [xn, 1, zn], RB*.55) - cyl([xn, -1, zn], [xn, 2, zn], RB*.22)
for y in (-1.0, .7):
    BURUN = BURUN - jant.scale([1, .3, 1]).translate([0, y, 0])
BURUN = BURUN + ball((xn + 1.1, 0, 7.4), .9, 20).trim_by_plane((0, 1, 0), -1.0).trim_by_plane((0, -1, 0), -1.0)
BURUN = BURUN.trim_by_plane((0, 0, 1), 0.0)

# ------------------------------------------------------------ govde butunu
govde_tam = union([GOV, FIN, KUYRUK_UC, RADOM, EO, BURUN_ALT, DISK, BORU, STAB])
# panel cizgileri, kapaklar
kabuk = loft(ST, -.1) - loft(ST, .25)
halka = lambda s: box([X(s) - .2, -30, -30], [X(s) + .2, 30, 40])
oluk = union([halka(1.22), halka(3.05) ^ box([-999, -999, 14], [999, 999, 999]), halka(7.85), halka(9.0),
              yan_kutu(1.38, 2.72, 1.22, 1.93), yan_kutu(4.38, 4.98, 1.34, 1.76), yan_kutu(5.06, 5.62, 1.34, 1.74),
              yan_kutu(7.22, 7.44, 1.50, 1.66), yan_kutu(7.55, 7.74, 1.50, 1.66),
              yan_kutu(3.55, 4.05, 1.18, 1.45), yan_cizgi([(5.9, 1.18), (6.95, 1.22)]),
              yan_cizgi([(1.25, 1.55), (.62, 1.48)])])
# plan gorunusu cizgileri yalniz sirtta; karna inerse takim yatagina yaklasiyor
sirt = union([ust_cizgi([(2.75, k*.30), (3.35, k*.45), (4.95, k*.45), (5.85, k*.14)]) for k in (1, -1)])
sirt = sirt + ust_cizgi([(2.75, .30), (2.75, -.30)]) + ust_cizgi([(5.85, .14), (5.85, -.14)])
oluk = oluk + (sirt ^ box([-999, -999, 14], [999, 999, 999]))
govde_tam = govde_tam - (kabuk ^ oluk)

# kanadin hemen arkasinda, govde yaninda kemerli yuvarlak agiz (iki yan)
AGIZ_2B = daire(X(5.95), 12.7, 2.4) + CrossSection.square([4.8, 1.8]).translate([X(5.95) - 2.4, 10.9])


def agiz_kes(derin):
    m = xz_e(AGIZ_2B, 3.5, 30)
    return m + m.mirror([0, 1, 0]) - loft(ST, derin)


govde_tam = govde_tam - agiz_kes(.9)

# kanat koku dolgusu: kanat kesitinden govde sirtina ic bukey gecis
_st = np.array(ST, float)


def yumusak(a):
    a = np.clip(a, 0, 1)
    return a*a*(3 - 2*a)


def dolgu():
    """govde sirti ile kanat ust yuzu arasinda tek yuzey (yerel cerceve)"""
    pts = np.array(profil(*kesit(*PLAN[0])[:5]))
    ust = pts[:-3]
    xs, hs = ust[:, 0][::-1], ust[:, 2][::-1]          # x artan
    td = np.tan(np.radians(DIH))
    dilim = []
    for s_ in np.linspace(3.30, 7.08, 97):
        x_ = X(s_)
        gen, zb, zt, us = (float(pchip(_st[:, 0], _st[:, k], s_)) for k in (1, 2, 3, 4))
        gen, zb, zt = gen*S, zb*S, zt*S
        on, arka = yumusak((s_ - 3.30)/.65), yumusak((s_ - 6.48)/.60)
        gecis = on*(1 - arka)
        w = gen - .8 + (Y0 - gen + .8)*gecis
        h = float(np.interp(x_, xs, hs)) if xs[0] <= x_ <= xs[-1] else (.9 - 1.6*arka if s_ > 5 else -.7 + 1.6*on)
        tepe = zt - ZW
        h = min(h, tepe)
        y = w*np.sin(np.linspace(0, np.pi/2, 36))           # disa dogru siklasan dilimler
        govde_z = (zt + zb)/2 + (zt - zb)/2*np.clip(1 - (y/gen)**us, 0, 1)**(1/us) - ZW - y*td - .2
        kanat_z = h + (tepe - h)*.6*gecis*np.clip((w - y)/(w - 1.5), 0, 1)**2
        z = (govde_z + kanat_z + np.sqrt((govde_z - kanat_z)**2 + 1.0))/2
        dilim.append([(x_, 0.0, -1.0), (x_, float(w), -1.0)] + [(x_, float(a), float(b)) for a, b in zip(y[::-1], z[::-1])])
    n, m = len(dilim), len(dilim[0])
    tri = []
    for i in range(n - 1):
        for j in range(m):
            a_, b_ = i*m + j, i*m + (j + 1) % m
            tri += [(a_, b_, b_ + m), (a_, b_ + m, a_ + m)]
    for j in range(1, m - 1):
        tri += [(0, j + 1, j), ((n - 1)*m, (n - 1)*m + j, (n - 1)*m + j + 1)]
    v = np.array(dilim, np.float32).reshape(-1, 3)
    out = Manifold(Mesh(v, np.array(tri, np.uint32)))
    if out.volume() < 0:
        out = Manifold(Mesh(v, np.array(tri, np.uint32)[:, ::-1].copy()))
    assert out.status() == Error.NoError and out.volume() > 0, out.status()
    return out


for k in (1, -1):
    kes = hull_pts(profil(*kesit(*PLAN[0])[:5]) + profil(X(3.90), 2.58*S, 30.0, 0.0, .36*S))
    govde_tam = govde_tam - kanada_tasi(kes, k)
    govde_tam = govde_tam + kanada_tasi(dolgu(), k)
    govde_tam = govde_tam + kanada_tasi(hull_pts([(X(3.25), 4.0, .6), (X(3.95), Y0, .6), (X(3.95), 4.0, .6),
                                                  (X(3.55), 4.0, 2.2), (X(3.95), Y0, 2.0), (X(3.95), 4.0, 2.4)]), k)

# dumen cizgisi ve trim
fin_kabuk = FIN - box([-999, -.85, -99], [999, .85, 99]) - loft(ST, -.1)
govde_tam = govde_tam - (fin_kabuk ^ union([yan_cizgi([(10.30, 4.12), (10.14, 1.95)]), yan_cizgi([(10.19, 3.05), (10.55, 3.05)]),
                                            yan_cizgi([(10.16, 2.05), (10.52, 2.05)])]))
def yazi_yan(metin, s_orta, z, boy):
    c, g = yazi(metin, boy, .25)
    c = c.offset(.045, JoinType.Round)                # cizgiler 0.4 mm altinda kalmasin
    q = c.extrude(40.0)
    orta = X(s_orta)
    sol = xf(q, [[-1, 0, 0, orta + g/2], [0, 0, 1, 0], [0, 1, 0, z*S]])
    sag = xf(q, [[1, 0, 0, orta - g/2], [0, 0, -1, 0], [0, 1, 0, z*S]])
    return sol + sag


# kuyruk numarasi: iki yuze 0.3 oyuk
KOD = yazi_yan("J-61", 9.78, 2.05, 2.2) - box([-999, -.8, -99], [999, .8, 99])
govde_tam = govde_tam - KOD

# EO merceginin oyuklari
for y, z, r in ((0.0, 7.9, .9),):
    govde_tam = govde_tam - cyl((EO_C[0] + 1.9, y, z), (EO_C[0] + 4, y, z), r)

# agirlik haznesi: burunda, yapistirma yuzunden iki yariya girer (kuyruk agirligini dengeler)
BALAST_2B = [(1.30, 1.25), (1.55, 1.25), (1.55, 1.48), (2.35, 1.48), (2.35, 1.22), (3.60, 1.22), (3.60, 2.10), (2.60, 2.00), (2.00, 1.84), (1.30, 1.60)]
govde_tam = govde_tam - xz_e(cs(xz(BALAST_2B)), -3.5, 3.5)

# ------------------------------------------------------------ parcalar
SOL, SAG = "1_govde_sol", "2_govde_sag"
KSOL, KSAG, MSOL, MSAG = "3_kanat_sol", "4_kanat_sag", "5_motor_aski_sol", "6_motor_aski_sag"
PER, TAKIM, STAND = "8_kucuk_parcalar", "9_inis_takimi", "10_stand"
KAMA = PER                        # kamalar ve miller pervanelerle ayni dosyada

# yuva tavani 0.6'nin altina inecekse (hucum kenari burnu) tavan tamamen acilir
_govde = KANAT + turn(ust_kaporta(1).translate([0, 0, -ZW]), (1, 0, 0), -DIH)
CENTIK = (yuva_2b() - _govde.translate([0, 0, -(TB + .1 + .65)]).slice(.001)).extrude(8).translate([0, 0, -.02])
# nasel yuvasinin tavani 10 mm ustu kopru olmasin: ortada ince kaburga, dilde karsiligi
KABURGA = CrossSection.square([10.0, .8]).translate([-50.0, YN - .4])

kanat_m = {}
for k, ad in ((1, KSOL), (-1, KSAG)):
    kok_ = (KANAT - uc_yari()) + PITOT + (KANAT ^ bindirme())
    govde_kanat = kanada_tasi(kok_, k) + ust_kaporta(k)
    govde_kanat = govde_kanat - kanada_tasi((yuva_2b() - KABURGA).extrude(TB + .12).translate([0, 0, -.02]) + CENTIK, k)
    govde_kanat = govde_kanat - kanada_tasi(box([-99, -99, -20], [99, 120, 0]), k)    # alt yuz duz
    kanat_m[ad] = govde_kanat

uc_yerel = (KANAT ^ uc_yari()) - bindirme(BOSLUK)


def uc_parca(k):
    """alt yuzune L (sol) / R (sag) harfi 0.3 oyuk; alttan bakinca duz okunur"""
    c, g = yazi("L" if k > 0 else "R", 3.0)
    c = c.offset(.03, JoinType.Round).translate([-g/2, -1.5])
    c = c.transform([[0, 1, X(le(8.2) + .45)], [1 if k > 0 else -1, 0, 81.0]])
    harf = c.extrude(20).translate([0, 0, -5]) ^ (uc_yerel - uc_yerel.translate([0, 0, .3]))
    return kanada_tasi(uc_yerel - harf, k)


UC = "7_kanat_uclari"

P = {
    SOL: govde_tam ^ SOL_Y,
    SAG: govde_tam ^ SAG_Y,
    KSOL: kanat_m[KSOL],
    KSAG: kanat_m[KSAG],
    MSOL: motor_aski(1) - kanada_tasi(KABURGA.offset(BOSLUK, JoinType.Miter, 3.0).extrude(1.0), 1),
    MSAG: motor_aski(-1) - kanada_tasi(KABURGA.offset(BOSLUK, JoinType.Miter, 3.0).extrude(1.0), -1),
    PER: pervane_yeri(1) + pervane_yeri(-1),
    TAKIM: ANA + BURUN,
    UC: uc_parca(1) + uc_parca(-1),
}
G = []


def cift(ad, o, u, v, poly, derin, a_, b_, kok=0.4):
    """o duzleminden iki yana giren ayri kama; u yonu a_ parcasina"""
    u, v = np.array(u, float), np.array(v, float)
    G.append(Gecme(ad + " (a)", o, u, v, poly, derin, [KAMA], a_, kok=kok))
    G.append(Gecme(ad + " (b)", o, -u, v, [(p, -q) for p, q in poly][::-1], derin, [KAMA], b_, kok=kok))


cift("on kama (D)", (X(3.90), 0, 14.0), (0, 1, 0), (0, 0, 1), d_kesit(1.9, 1.25), 3.2, [SOL], [SAG])
cift("arka kama (pahli kare)", (X(7.35), 0, 15.0), (0, 1, 0), (0, 0, 1), dikdortgen(2.8, 2.8, 1.0), 2.4, [SOL], [SAG])


def yer(p, k):
    q = rot((1, 0, 0), k*DIH) @ np.array((p[0], k*p[1], p[2]), float) + [0, 0, ZW]
    return q


def yon(vec, k):
    d = rot((1, 0, 0), k*DIH) @ np.array((vec[0], k*vec[1], vec[2]), float)
    return d


# kanat dilleri: solda tek genis, sagda iki dar
def dil_gecme(ad, x, poly, k, kanad, govde_ad):
    o = yer((x, Y0, .92), k)
    u = yon((0, -1, 0), k)
    w = yon((0, 0, 1), k)
    v = np.cross(w, u)
    if v[0] < 0:
        poly = [(-p, q) for p, q in poly][::-1]
    G.append(Gecme(ad, o, u, v, poly, 4.2, [kanad], [govde_ad], kok=0.6))


dil_gecme("kanat dili sol", X(4.80), dikdortgen(9.0, 1.7, .8), 1, KSOL, SOL)
dil_gecme("kanat dili sag on", X(4.50), dikdortgen(3.2, 1.8, .7), -1, KSAG, SAG)
dil_gecme("kanat dili sag arka", X(5.25), dikdortgen(3.2, 1.8, .7), -1, KSAG, SAG)

for k, ad in ((1, MSOL), (-1, MSAG)):
    cift(f"pervane mili {'sol' if k > 0 else 'sag'}", (XK + .1, k*YN, ZN), (1, 0, 0), (0, 0, 1),
         d_kesit(1.15, .75), 3.2, [PER], [ad], kok=0.4)

# ana takim kopru dili: (+v,+w) kosesi pahli
G.append(Gecme("ana takim", (XG, 0, 12.9), (0, 0, 1), (1, 0, 0), dikdortgen(2.6, 7.0, 1.2), 1.8, [TAKIM], [SOL, SAG], kok=0.4))
G.append(Gecme("burun takimi", (xn, 0, 10.6), (0, 0, 1), (1, 0, 0), dikdortgen(2.4, 1.9, 1.0), 3.2,
               [TAKIM], [SOL, SAG], kok=0.8))

# ------------------------------------------------------------ stand
ZEM = 0.6                                  # tekerlek yuvasi derinligi; tekerlek alti z=0
agirlik = [P[SOL], P[SAG], P[KSOL], P[KSAG], P[MSOL], P[MSAG], P[PER], P[TAKIM], P[UC]]
XCG = 0.0             # hacim agirlikli
for m in agirlik:
    me = m.to_mesh()
    T = np.asarray(me.vert_properties, float)[:, :3][np.asarray(me.tri_verts)]
    v6 = np.einsum("ij,ij->i", T[:, 0], np.cross(T[:, 1], T[:, 2]))
    XCG += float((v6*T.sum(axis=1)[:, 0]).sum())/24.0
XCG /= sum(m.volume() for m in agirlik)
XT = float(np.clip(XCG, -60, -40))
P[STAND] = taban("AKINCI", 96.0, 60.0).translate([XT, 0, ZEM])
for x, y0, y1, zc, r_ in ((XG, 11.6, 13.4, ZA, RA), (XG, -13.4, -11.6, ZA, RA), (xn, -1.0, 1.0, zn, RB)):
    h = float(np.sqrt(r_*r_ - (zc - ZEM)**2)) + BOSLUK
    P[STAND] -= box([x - h, y0 - BOSLUK, 0.0], [x + h, y1 + BOSLUK, ZEM + 5])

# takimlarin govdeye giren kisimlarina bosluklu yatak
yatak = box([XG - 1.73, -3.93, 0], [XG + 1.73, 3.93, 13.03]) + box([xn - 1.43, -1.13, 0], [xn + 1.43, 1.13, 11.13])
for k in (1, -1):
    yatak = yatak + cyl((XG, k*2.7, 11.4), (XG, k*10.9, ZA), 1.3, 1.15, 24) + ball((XG, k*2.7, 11.4), 1.3, 24)
for ad_ in (SOL, SAG):
    P[ad_] = P[ad_] - yatak

gecmeleri_uygula(P, G)

# ------------------------------------------------------------ boya (yalniz renkli dosyalar icin)
GRI, SIYAH, KIRMIZI, BEYAZ, GUMUS, BRONZ, CAM, ANTRASIT = "gri", "siyah", "kirmizi", "beyaz", "gumus", "bronz", "cam", "antrasit"
renkler = {GRI: (0.36, 0.39, 0.43), SIYAH: (0.010, 0.010, 0.012), KIRMIZI: (0.48, 0.004, 0.006), BEYAZ: (0.80, 0.80, 0.79),
           GUMUS: (0.55, 0.56, 0.58), BRONZ: (0.45, 0.24, 0.07), CAM: (0.02, 0.04, 0.07), ANTRASIT: (0.030, 0.032, 0.036)}


def iki_yan(c, ic=.45, dis=40):
    """2B (x,z) maskesi, iki yan yuz"""
    m = xz_e(c, ic, dis)
    return m + m.mirror([0, 1, 0])


def bayrak(s_orta, z, en=4.6, boy=3.0):
    """al bayrak: zemin, hilal ve yildiz (2B x,z). Iki yuzde de direk tarafi onde"""
    cx, cz = X(s_orta), z*S
    zemin = CrossSection.square([en, boy]).translate([cx - en/2, cz - boy/2])

    def amblem():
        ox = cx + en*.14
        ay = daire(ox, cz, boy*.27) - daire(ox - boy*.08, cz, boy*.22)
        sx = ox - boy*.37
        yld = cs([(sx + (boy*.17 if i % 2 == 0 else boy*.07)*np.cos(np.radians(90 + 36*i)),
                   cz + (boy*.17 if i % 2 == 0 else boy*.07)*np.sin(np.radians(90 + 36*i))) for i in range(10)])
        return ay + yld
    z_m = xz_e(zemin, .45, 3.0)
    zemin_m = z_m + z_m.mirror([0, 1, 0])
    ambl = xz_e(amblem(), .45, 3.0) + xz_e(amblem(), -3.0, -.45)
    return zemin_m, ambl


BZ, BA = bayrak(10.04, 3.30, 3.2, 2.13)


def kokart(x, z, r):
    """al-beyaz-al halka (2B)"""
    return daire(x, z, r), daire(x, z, r*.66), daire(x, z, r*.36)


kd, kb, ko = kokart(X(8.45), 15.5, 2.0)
kok_k = iki_yan(kd - kb) + iki_yan(ko)
kok_b = iki_yan(kb - ko)
uyari = halka(3.10) ^ box([-999, -30, 12.0], [999, 30, 22.5])
uyari = uyari - box([-999, -2.0, -99], [999, 2.0, 99])
fin_s = lambda z: 9.22 + (z - 2.30)*(9.80 - 9.22)/1.80       # dikey kuyruk hucum kenari
fin_le = prism_xz(xz([(fin_s(2.30) - .1, 2.30), (fin_s(4.12) - .1, 4.12),
                      (fin_s(4.12) + .22, 4.12), (fin_s(2.30) + .22, 2.30)]), -3, 3)
stab_le = union([prism_xy([(X(9.90) + 1, k*3.0), (X(11.22) + 1, k*25.0), (X(11.22) - 3.0, k*25.0), (X(10.02) - 3.2, k*3.0)][::k], 5, 22)
                 for k in (1, -1)])
stab_le = stab_le ^ (STAB - box([-999, -3.0, -99], [999, 3.0, 99]))
eo_cam = cyl((EO_C[0] + 1.0, 0, 7.9), (EO_C[0] + 4, 0, 7.9), 1.0)
deri = loft(ST, -.1) - loft(ST, .4)     # yuzeyin disina da tasar, gri kirinti kalmasin
govde_boya = [(GRI, None), (SIYAH, fin_le - KUYRUK_UC), (ANTRASIT, agiz_kes(1.2)), (SIYAH, stab_le), (CAM, eo_cam),
              (KIRMIZI, BZ - BA), (BEYAZ, BA), (SIYAH, (KOD + KOD.translate([0, .1, 0]) + KOD.translate([0, -.1, 0])) ^ FIN), (KIRMIZI, kok_k ^ deri),
              (BEYAZ, kok_b ^ deri), (KIRMIZI, uyari ^ (GOV - loft(ST, .4)))]


def kanat_boya(k, ad):
    # hucum kenarindaki siyah buz giderici serit, kaportanin disinda
    ys = [2.85, 4.0, 6.0, 7.6, 8.6, 9.0, 9.35, 9.65, 9.87]
    pts = [(X(le(y) - .15), y*S) for y in ys] + [(X(le(y) + .24), y*S) for y in ys][::-1]
    bant = kanada_tasi(cs(pts).extrude(16).translate([0, 0, -2]), k)
    out = [(GRI, None), (SIYAH, bant)]
    if k > 0 and ad:
        cx, cy = X(le(6.2) + .50), 62.0
        halkalar = [CrossSection.circle(r, 48).translate([cx, cy]) for r in (3.2, 2.1, 1.1)]
        maske = lambda c: kanada_tasi(c.extrude(8).translate([0, 0, .5]), k) ^ (P[ad] - P[ad].translate([0, 0, -.4]))
        out += [(KIRMIZI, maske(halkalar[0] - halkalar[1])), (BEYAZ, maske(halkalar[1] - halkalar[2])), (KIRMIZI, maske(halkalar[2]))]
    return out


def uc_boya(k):
    return kanat_boya(k, None)[:2]


def motor_boya(k):
    boru = union([cyl((-41.6, k*YN + yon_*3.4, 16.9), (-44.9, k*YN + yon_*5.2, 16.9), 1.45) for yon_ in (1, -1)])
    agiz = box([XK - 3.2, k*YN - 1.6, 12.0], [XK + 1, k*YN + 1.6, 14.0])
    return [(GRI, None), (SIYAH, agiz), (BRONZ, boru)]


gobek = union([cyl((XP - 1, k*YN, ZN), (-20, k*YN, ZN), 2.45) for k in (1, -1)])
palalar = TUM - gobek
uc_bant = union([cyl((-99, k*YN, ZN), (99, k*YN, ZN), 9.6) - cyl((-99, k*YN, ZN), (99, k*YN, ZN), 8.6) for k in (1, -1)])
lastik = union([cyl((XG, -14, ZA), (XG, 14, ZA), RA + .1, seg=56) - cyl((XG, -15, ZA), (XG, 15, ZA), RA*.55)]) - box([-999, -11.5, -99], [999, 11.5, 99])
lastik = lastik + (cyl((xn, -2, zn), (xn, 2, zn), RB + .1) - cyl((xn, -3, zn), (xn, 3, zn), RB*.55))
boya = {
    SOL: govde_boya, SAG: list(govde_boya),
    KSOL: kanat_boya(1, KSOL), KSAG: kanat_boya(-1, KSAG),
    MSOL: motor_boya(1), MSAG: motor_boya(-1),
    UC: [(GRI, None), (SIYAH, uc_boya(1)[1][1] + uc_boya(-1)[1][1])],
    PER: [(GUMUS, None), (ANTRASIT, box([-999, -14, -999], [999, 14, 999])), (BEYAZ, uc_bant ^ palalar), (SIYAH, palalar)],
    TAKIM: [(GUMUS, None), (SIYAH, lastik)],
    STAND: [(ANTRASIT, None), (BEYAZ, box([XT - 70, -40, ZEM - 8.4], [XT + 70, -30.02, ZEM - .4]))],
}
for ad_ in (SOL, SAG):      # yapistirma yuzu govde rengi kalsin
    boya[ad_] = boya[ad_][:1] + [(GRI, box([-999, -.015, -99], [999, .015, 99]))] + boya[ad_][1:]
for g_ in G:                # yuva icleri govde renginde
    ic_ = xf(hull(g_._dilim(-g_.kok - .5, BOSLUK + .35), g_._dilim(g_.derin + .6, BOSLUK + .35)), g_._M())
    for k_ in g_.soket:
        boya[k_] = boya[k_][:1] + [(boya[k_][0][0], ic_)] + boya[k_][1:]

# ------------------------------------------------------------ baski yonleri (montaj -> tabla)
I = np.eye(3)
Rx, Ry = (lambda a_: rot((1, 0, 0), a_)), (lambda a_: rot((0, 1, 0), a_))
def dikme(k):
    """kanat ucu kesim yuzu tablaya: kesim normali yukari"""
    n = yon((-np.sqrt(.5), np.sqrt(.5), 0), k)
    a_ = np.cross(n, (0, 0, 1))
    return rot(a_, np.degrees(np.arccos(np.clip(n[2], -1, 1))))


orient = {
    SOL: Rx(90), SAG: Rx(-90),
    KSOL: Rx(-DIH), KSAG: Rx(DIH),
    MSOL: Rx(180) @ Rx(-DIH), MSAG: Rx(180) @ Rx(DIH),
    UC: [dikme(-1), dikme(1)],    # y sirasi: sag, sol
    PER: [I, Rx(180), Rx(180), Rx(180), Ry(-90), Ry(-90)],    # x sirasi: arka kama, on kama, iki mil, iki pervane
    TAKIM: [I, Rx(90)],                  # ana takim dik, burun takimi yatik (x sirasi)
    STAND: I,
}


ix = {g.ad: i for i, g in enumerate(G)}
kesitler = [("sol kanat dili", ix["kanat dili sol"], (1, 0, 0)), ("sağ kanat dili", ix["kanat dili sag on"], (1, 0, 0)),
            ("ön kama", ix["on kama (D) (a)"], (1, 0, 0)), ("arka kama", ix["arka kama (pahli kare) (b)"], (1, 0, 0)),
            ("pervane mili", ix["pervane mili sol (a)"], (0, 1, 0)), ("ana takım", ix["ana takim"], (1, 0, 0)),
            ("burun takımı", ix["burun takimi"], (0, 1, 0))]
patlat = {SOL: [0, 22, 0], SAG: [0, -22, 0], UC: [-9, 0, 6], KSOL: [0, 48, 6], KSAG: [0, -48, 6],
          MSOL: [0, 48, -12], MSAG: [0, -48, -12], PER: [22, 0, -12], TAKIM: [0, 0, -18], STAND: [0, 0, -40]}

if __name__ == "__main__":
    kok = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
    print("agirlik merkezi x=%.1f (burun tekeri %.1f, ana teker %.1f)" % (XCG, xn, XG))
    aktar(kok, dict(model="akinci", parts=P, orient=orient, boyalar=boya, renkler=renkler, gecmeler=G, kesitler=kesitler, patlat=patlat,
                    gorunum=dict(ad="akinci", merkez=[-60.0, 0.0, 14.0], boy=210.0, egim=0.0,
                                 stand=[STAND], dosya="0_akinci_tamami")))
