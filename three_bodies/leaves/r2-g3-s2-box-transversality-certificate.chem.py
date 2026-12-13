"""Lemma r2-g3-s2-box-transversality-certificate: one worked box, exact rational interval arithmetic.

Equal masses 1, 1, 1, G = 1, plane, Jacobi variables z = (q, Y, u, V) of the pair (1,2) and body 3.
I = sum m_i |x_i|^2 = (1/2)|q|^2 + (2/3)|Y|^2 and J = I'.  Section I = S = 18, band half-width 1/2.

What this program checks, all in exact Fractions with outward rounding on a 2^-40 grid:
  * a validated enclosure of the flow and of its variational flow on the window [0, 9/16] over a box
    K of launch states (half-width 1/1000 about a rational start), built from a rational reference
    orbit with a rigorous defect bound (mean value form, Picard step);
  * the cell test of the lemma: every time cell either leaves the band or has J >= eps > 0;
  * the crossing count bound N, the interval Newton enclosure of the exit time tau on all of K,
    the exit box, and the explicit Lipschitz constants of tau and of the exit map P.

Joins by reading, NOT checked by this program (the md lists them again):
  * ONE sorry, `validated_flow_and_variational_enclosure`: if the Picard test (strict containment)
    passes on a cell then the true flow, and its derivative in the start, stay in the enclosures.
    This is the textbook Picard-Lindelof / Gronwall step. Not read here, recalled only.
  * The reference orbit table NODES was made by a float RK4 run. It is only a choice of data. Its
    correctness is not used: the defect of the polynomial through it is bounded rigorously below.
  * The hand part (alternation, crossing count, implicit function theorem, Lipschitz formula)
    is in the md. It is not a program here.
  * The identity J = grad I . f is checked on the scalar components below. Vector form by hand.
No source was used. Moore's interval analysis was not read.
"""

from fractions import Fraction as Q  # F is fluorine in chemlean
from math import floor, isqrt

from chemlean import *

# ---------------------------------------------------------------- interval arithmetic (exact)
GRID = 2**40


def _fl(x):
    return Q(floor(x * GRID), GRID)


def _ce(x):
    return Q(-floor(-x * GRID), GRID)


class Itv:
    """[lo, hi] with Fraction ends. Every operation rounds outward to the grid 2^-40."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = Q(lo) if hi is None else Q(hi)

    def __repr__(self):
        return "[%.6g, %.6g]" % (
            self.lo.numerator / self.lo.denominator,
            self.hi.numerator / self.hi.denominator,
        )


def rr(lo, hi):
    return Itv(_fl(lo), _ce(hi))


def iadd(a, b):
    return rr(a.lo + b.lo, a.hi + b.hi)


def isub(a, b):
    return rr(a.lo - b.hi, a.hi - b.lo)


def ineg(a):
    return Itv(-a.hi, -a.lo)


def imul(a, b):
    p = [a.lo * b.lo, a.lo * b.hi, a.hi * b.lo, a.hi * b.hi]
    return rr(min(p), max(p))


def isq(a):
    if a.lo >= 0:
        return rr(a.lo * a.lo, a.hi * a.hi)
    if a.hi <= 0:
        return rr(a.hi * a.hi, a.lo * a.lo)
    return rr(0, max(a.lo * a.lo, a.hi * a.hi))


def irecip(a):
    assert a.lo > 0 or a.hi < 0
    return rr(1 / a.hi, 1 / a.lo)


def idiv(a, b):
    return imul(a, irecip(b))


def hull(a, b):
    return Itv(min(a.lo, b.lo), max(a.hi, b.hi))


def kmul(c, a):
    """Exact rational times interval."""
    c = Q(c)
    p = [c * a.lo, c * a.hi]
    return rr(min(p), max(p))


def mag(a):
    return max(abs(a.lo), abs(a.hi))


def width(a):
    return a.hi - a.lo


def inside(a, b):
    """a lies strictly inside the interior of b."""
    return b.lo < a.lo and a.hi < b.hi


def infl(a, rel=Q(1, 8)):
    w = a.hi - a.lo
    pad = rel * w + Q(1, 2**28)
    return Itv(_fl(a.lo - pad), _ce(a.hi + pad))


def isum(xs):
    s = Itv(0)
    for x in xs:
        s = iadd(s, x)
    return s


def usqrt(x):
    """Upper bound for sqrt of a nonnegative Fraction, on the grid."""
    n = -floor(-x * GRID * GRID)
    r = isqrt(n)
    if r * r < n:
        r += 1
    return Q(r, GRID)


def dsqrt(x):
    n = floor(x * GRID * GRID)
    return Q(isqrt(n), GRID)


def pw_m32(n):
    """N^(-3/2) for an interval N with lo > 0."""
    assert n.lo > 0
    sr = Itv(dsqrt(n.lo), usqrt(n.hi))
    assert sr.lo > 0
    return irecip(imul(n, sr))


# ---------------------------------------------------------------- the problem
KAP, M3, MM, AL, BE = Q(2), Q(1), Q(3), Q(1, 2), Q(1, 2)  # kappa, m3, total, m2/kappa, m1/kappa
MQ, MY = Q(1, 2), Q(2, 3)  # reduced masses: I = MQ |q|^2 + MY |Y|^2
S_LEVEL, DELTA = Q(18), Q(1, 2)
H = Q(1, 32)
NCELL = 18
T_END = H * NCELL
HALF = Q(1, 1000)  # half-width of the launch box K in every Jacobi coordinate
START = [Q(1), Q(0), Q(5), Q(0), Q(0), Q(4, 3), Q(1, 2), Q(0)]  # (q, Y, u, V) centre of K
NSUB, NGRP = 256, 8

NODES = [
    (1073741824, 0, 5368709120, 0, 0, 1431655765, 536870912, 0, -2129954958, 0, -132779828, 0),
    (
        1072701895,
        44724618,
        5385421642,
        27,
        -66548948,
        1430251785,
        532734940,
        2579,
        -2128705711,
        -89852319,
        -131921091,
        164221,
    ),
    (
        1069583383,
        89361491,
        5402005335,
        214,
        -133014574,
        1426040223,
        528625920,
        10207,
        -2124621095,
        -179682813,
        -131055028,
        322992,
    ),
    (
        1064390276,
        133822895,
        5418461045,
        716,
        -199308119,
        1419021989,
        524544069,
        22697,
        -2117690101,
        -269476759,
        -130182401,
        475167,
    ),
    (
        1057129347,
        178021143,
        5434789624,
        1681,
        -265340369,
        1409198467,
        520489579,
        39825,
        -2107894573,
        -359218632,
        -129304110,
        619684,
    ),
    (
        1047810161,
        221868597,
        5450991930,
        3250,
        -331021430,
        1396571542,
        516462611,
        61337,
        -2095209145,
        -448891567,
        -128421177,
        755570,
    ),
    (
        1036445111,
        265277688,
        5467068825,
        5557,
        -396260500,
        1381143657,
        512463292,
        86949,
        -2079601167,
        -538476790,
        -127534735,
        881949,
    ),
    (
        1023049441,
        308160931,
        5483021175,
        8724,
        -460965645,
        1362917877,
        508491714,
        116352,
        -2061030634,
        -627953018,
        -126646013,
        998044,
    ),
    (
        1007641291,
        350430949,
        5498849847,
        12865,
        -525043563,
        1341897982,
        504547926,
        149213,
        -2039450107,
        -717295811,
        -125756321,
        1103178,
    ),
    (
        990241740,
        392000497,
        5514555710,
        18082,
        -588399353,
        1318088572,
        500631939,
        185180,
        -2014804647,
        -806476880,
        -124867037,
        1196783,
    ),
    (
        970874861,
        432782485,
        5530139632,
        24467,
        -650936279,
        1291495202,
        496743718,
        223887,
        -1987031753,
        -895463339,
        -123979590,
        1278394,
    ),
    (
        949567781,
        472690016,
        5545602480,
        32100,
        -712555533,
        1262124537,
        492883181,
        264951,
        -1956061326,
        -984216888,
        -123095453,
        1347651,
    ),
    (
        926350752,
        511636421,
        5560945118,
        41047,
        -773155997,
        1229984535,
        489050202,
        307984,
        -1921815652,
        -1072692935,
        -122216121,
        1404303,
    ),
    (
        901257222,
        549535301,
        5576168403,
        51365,
        -832634008,
        1195084657,
        485244607,
        352587,
        -1884209426,
        -1160839643,
        -121343103,
        1448200,
    ),
    (
        874323926,
        586300579,
        5591273189,
        63096,
        -890883116,
        1157436111,
        481466176,
        398363,
        -1843149824,
        -1248596887,
        -120477909,
        1479295,
    ),
    (
        845590968,
        621846563,
        5606260320,
        76271,
        -947793858,
        1117052129,
        477714641,
        444910,
        -1798536635,
        -1335895132,
        -119622039,
        1497638,
    ),
    (
        815101924,
        656088004,
        5621130631,
        90907,
        -1003253523,
        1073948277,
        473989686,
        491834,
        -1750262468,
        -1422654221,
        -118776968,
        1503379,
    ),
    (
        782903947,
        688940187,
        5635884948,
        107010,
        -1057145939,
        1028142811,
        470290953,
        538743,
        -1698213052,
        -1508782064,
        -117944140,
        1496755,
    ),
    (
        749047876,
        720319009,
        5650524084,
        124574,
        -1109351258,
        979657067,
        466618035,
        585256,
        -1642267648,
        -1594173228,
        -117124955,
        1478094,
    ),
]
NODES = [[Q(v, 2**30) for v in row] for row in NODES]


def accel(q, y):
    """(u', V') as Itv lists, from the Jacobi form of the three-body field. q, y: lists of 2 Itv."""
    d12 = q
    d13 = [iadd(y[i], kmul(AL, q[i])) for i in range(2)]
    d23 = [isub(y[i], kmul(BE, q[i])) for i in range(2)]

    def g(d):
        s = pw_m32(iadd(isq(d[0]), isq(d[1])))
        return [imul(d[0], s), imul(d[1], s)]

    g12, g13, g23 = g(d12), g(d13), g(d23)
    au = [iadd(kmul(-KAP, g12[i]), kmul(M3, isub(g23[i], g13[i]))) for i in range(2)]
    av = [kmul(-MM / KAP, iadd(g13[i], g23[i])) for i in range(2)]
    return au, av


def field(z):
    au, av = accel(z[0:2], z[2:4])
    return [z[4], z[5], z[6], z[7], au[0], au[1], av[0], av[1]]


def jg(d):
    """Jacobian of g(d) = d |d|^-3: s I - 3 s5 d d^T."""
    n = iadd(isq(d[0]), isq(d[1]))
    s = pw_m32(n)
    s5 = imul(s, irecip(n))
    t3 = kmul(-3, s5)
    off = imul(t3, imul(d[0], d[1]))
    return [[iadd(s, imul(t3, isq(d[0]))), off], [off, iadd(s, imul(t3, isq(d[1])))]]


def mscale(c, m):
    return [[kmul(c, x) for x in r] for r in m]


def madd2(a, b):
    return [[iadd(x, y) for x, y in zip(r, s)] for r, s in zip(a, b)]


def jacobian(z):
    """8x8 interval Jacobian of the field, rows/cols ordered (q0,q1,Y0,Y1,u0,u1,V0,V1)."""
    q, y = z[0:2], z[2:4]
    d13 = [iadd(y[i], kmul(AL, q[i])) for i in range(2)]
    d23 = [isub(y[i], kmul(BE, q[i])) for i in range(2)]
    j12, j13, j23 = jg(q), jg(d13), jg(d23)
    mm = MM / KAP
    # u' = -kappa g(d12) + m3 (g(d23) - g(d13)),  V' = -(M/kappa)(g(d13) + g(d23))  (m1 = m2 = 1)
    au_q = madd2(madd2(mscale(-KAP, j12), mscale(-M3 * BE, j23)), mscale(-M3 * AL, j13))
    au_y = madd2(mscale(M3, j23), mscale(-M3, j13))
    av_q = madd2(mscale(-mm * AL, j13), mscale(mm * BE, j23))
    av_y = madd2(mscale(-mm, j13), mscale(-mm, j23))
    zero = Itv(0)
    jac = [[zero] * 8 for _ in range(8)]
    for i in range(4):
        jac[i][4 + i] = Itv(1)
    for i in range(2):
        for j in range(2):
            jac[4 + i][j] = au_q[i][j]
            jac[4 + i][2 + j] = au_y[i][j]
            jac[6 + i][j] = av_q[i][j]
            jac[6 + i][2 + j] = av_y[i][j]
    return jac


def hull_mat(a, b):
    return [[hull(x, y) for x, y in zip(r, s)] for r, s in zip(a, b)]


def matmul(a, b):
    n = len(a)
    return [
        [isum([imul(a[i][k], b[k][j]) for k in range(n)]) for j in range(len(b[0]))]
        for i in range(n)
    ]


def matvec(a, v):
    return [isum([imul(a[i][k], v[k]) for k in range(len(v))]) for i in range(len(a))]


def ident():
    return [[Itv(1 if i == j else 0) for j in range(8)] for i in range(8)]


def madd(a, b):
    return [[iadd(x, y) for x, y in zip(r, s)] for r, s in zip(a, b)]


# ---------------------------------------------------------------- the functions I and J
def big_i(z):
    return iadd(kmul(MQ, iadd(isq(z[0]), isq(z[1]))), kmul(MY, iadd(isq(z[2]), isq(z[3]))))


def big_j(z):
    """J = I' = 2 MQ q.u + 2 MY Y.V."""
    a = iadd(imul(z[0], z[4]), imul(z[1], z[5]))
    b = iadd(imul(z[2], z[6]), imul(z[3], z[7]))
    return iadd(kmul(2 * MQ, a), kmul(2 * MY, b))


def grad_i(z):
    return [
        kmul(2 * MQ, z[0]),
        kmul(2 * MQ, z[1]),
        kmul(2 * MY, z[2]),
        kmul(2 * MY, z[3]),
        Itv(0),
        Itv(0),
        Itv(0),
        Itv(0),
    ]


def eucl_up(vec):
    """Rational upper bound of the Euclidean norm of an interval vector."""
    return usqrt(sum((mag(x) ** 2 for x in vec), Q(0)))


def frob_up(m):
    return usqrt(sum((mag(x) ** 2 for r in m for x in r), Q(0)))


# ---------------------------------------------------------------- reference polynomial per cell
def coeffs(k):
    """b_0..b_5 per position component, so that P_c(s) = sum b_j s^j on [0, H] (quintic Hermite)."""
    out = []
    for c in range(4):
        p0, v0, a0 = NODES[k][c], NODES[k][4 + c], NODES[k][8 + c]
        p1, v1, a1 = NODES[k + 1][c], NODES[k + 1][4 + c], NODES[k + 1][8 + c]
        d0 = p1 - p0 - v0 * H - a0 * H * H / 2
        d1 = (v1 - v0 - a0 * H) * H
        d2 = (a1 - a0) * H * H
        c3 = 10 * d0 - 4 * d1 + d2 / 2
        c4 = -15 * d0 + 7 * d1 - d2
        c5 = 6 * d0 - 3 * d1 + d2 / 2
        out.append([p0, v0, a0 / 2, c3 / H**3, c4 / H**4, c5 / H**5])
    return out


def ref_state(co, s, with_acc=False):
    """Reference (P, P') and optionally P'' on an interval s, by Horner with Itv."""

    def horner(cs):
        r = Itv(cs[-1])
        for c in reversed(cs[:-1]):
            r = iadd(imul(r, s), Itv(c))
        return r

    pos, vel, acc = [], [], []
    for b in co:
        pos.append(horner(b))
        vel.append(horner([j * b[j] for j in range(1, 6)]))
        if with_acc:
            acc.append(horner([j * (j - 1) * b[j] for j in range(2, 6)]))
    return pos + vel, acc


# ---------------------------------------------------------------- one validated cell
def build_cell(k, delta0):
    co = coeffs(k)
    h = H
    subs = []
    defect = [Itv(0) for _ in range(4)]
    first = True
    rng = None
    for j in range(NSUB):
        s = Itv(h * j / NSUB, h * (j + 1) / NSUB)
        box, acc = ref_state(co, s, True)
        subs.append(box)
        au, av = accel(box[0:2], box[2:4])
        dj = [isub(x, y) for x, y in zip(au + av, acc)]
        defect = dj if first else [hull(a, b) for a, b in zip(defect, dj)]
        rng = box if first else [hull(a, b) for a, b in zip(rng, box)]
        first = False
    err = [Itv(0)] * 4 + defect
    per = NSUB // NGRP
    groups = []
    for g in range(NGRP):
        gb = subs[g * per]
        for b in subs[g * per + 1 : (g + 1) * per]:
            gb = [hull(x, y) for x, y in zip(gb, b)]
        groups.append(gb)

    def dfhull(dd):
        out = None
        for gb in groups:
            m = jacobian([iadd(x, y) for x, y in zip(gb, dd)])
            out = m if out is None else hull_mat(out, m)
        return out

    ztime = Itv(0, h)

    def image(dd):
        dfh = dfhull(dd)
        inner = [iadd(x, y) for x, y in zip(matvec(dfh, dd), err)]
        return [iadd(d0, imul(ztime, x)) for d0, x in zip(delta0, inner)], dfh, inner

    dd = [infl(x, Q(1, 4)) for x in delta0]
    for _ in range(60):
        img, dfh, inner = image(dd)
        if all(inside(a, b) for a, b in zip(img, dd)):
            break
        dd = [infl(hull(a, b), Q(1, 4)) for a, b in zip(img, dd)]
    else:
        raise AssertionError("no Picard enclosure for cell %d" % k)
    d_end = [iadd(d0, imul(Itv(h), x)) for d0, x in zip(delta0, inner)]
    d_end = [Itv(max(a.lo, b.lo), min(a.hi, b.hi)) for a, b in zip(d_end, dd)]
    # variational flow on the cell
    zd = [[infl(x, Q(1, 4)) for x in r] for r in ident()]
    for _ in range(60):
        img_z = madd(ident(), [[imul(ztime, x) for x in r] for r in matmul(dfh, zd)])
        if all(inside(img_z[i][j], zd[i][j]) for i in range(8) for j in range(8)):
            break
        zd = [[infl(hull(img_z[i][j], zd[i][j]), Q(1, 4)) for j in range(8)] for i in range(8)]
    else:
        raise AssertionError("no variational enclosure for cell %d" % k)
    z_end = madd(ident(), [[imul(Itv(h), x) for x in r] for r in matmul(dfh, zd)])
    return dict(co=co, rng=rng, D=dd, d_end=d_end, dfh=dfh, ZD=zd, Zend=z_end, err=err)


def node_box(k, delta):
    return [iadd(Itv(NODES[k][c]), delta[c]) for c in range(8)]


def cell_box(cell):
    return [iadd(a, b) for a, b in zip(cell["rng"], cell["D"])]


def run_cells():
    delta = [Itv(START[c] - HALF - NODES[0][c], START[c] + HALF - NODES[0][c]) for c in range(8)]
    deltas = [delta]
    cells = []
    zacc = ident()
    zaccs = []
    for k in range(NCELL):
        cell = build_cell(k, delta)
        cells.append(cell)
        zaccs.append(zacc)
        zacc = matmul(cell["Zend"], zacc)
        delta = cell["d_end"]
        deltas.append(delta)
    zaccs.append(zacc)
    return cells, deltas, zaccs


CELLS, DELTAS, ZACCS = run_cells()
BOXES = [cell_box(c) for c in CELLS]
NODEBOX = [node_box(k, DELTAS[k]) for k in range(NCELL + 1)]
IC = [big_i(b) for b in BOXES]
JC = [big_j(b) for b in BOXES]
IN = [big_i(b) for b in NODEBOX]
BAND_LO, BAND_HI = S_LEVEL - DELTA, S_LEVEL + DELTA


def cell_kind(k):
    if IC[k].hi < BAND_LO or IC[k].lo > BAND_HI:
        return "A"
    return "B+" if JC[k].lo > 0 else ("B-" if JC[k].hi < 0 else "bad")


KINDS = [cell_kind(k) for k in range(NCELL)]
BAND_CELLS = [k for k in range(NCELL) if KINDS[k] != "A"]
EPS = min(JC[k].lo for k in BAND_CELLS)
JMAX = max(JC[k].hi for k in BAND_CELLS)
N_BOUND = 1 + floor(T_END * JMAX / (2 * DELTA))


def gaps_positive(box):
    d13 = [iadd(box[2 + i], kmul(AL, box[i])) for i in range(2)]
    d23 = [isub(box[2 + i], kmul(BE, box[i])) for i in range(2)]
    ds = (box[0:2], d13, d23)
    return all(iadd(isq(d[0]), isq(d[1])).lo > 0 for d in ds)


# ---------------------------------------------------------------- interval Newton for the exit time
def point_time_box(k, s_pt):
    """Enclosure of Phi(t_k + s, y) for all y in K, s a rational in [0, H] (Picard form)."""
    cell = CELLS[k]
    box, _ = ref_state(cell["co"], Itv(s_pt))
    inner = matvec(cell["dfh"], cell["D"])
    inner = [iadd(x, y) for x, y in zip(inner, cell["err"])]
    delta = [iadd(d0, imul(Itv(s_pt), x)) for d0, x in zip(DELTAS[k], inner)]
    delta = [Itv(max(a.lo, b.lo), min(a.hi, b.hi)) for a, b in zip(delta, cell["D"])]
    return [iadd(a, b) for a, b in zip(box, delta)]


def sub_box(k, s_iv):
    cell = CELLS[k]
    box, _ = ref_state(cell["co"], s_iv)
    return [iadd(a, b) for a, b in zip(box, cell["D"])]


def bracket_cell():
    for k in range(NCELL):
        if IN[k].hi < S_LEVEL and IN[k + 1].lo > S_LEVEL:
            return k
    return None


def newton():
    k = bracket_cell()
    x = Itv(0, H)
    trace = []
    for _ in range(6):
        mid = (x.lo + x.hi) / 2
        mid = Q(floor(mid * GRID), GRID)
        fm = isub(big_i(point_time_box(k, mid)), Itv(S_LEVEL))
        jx = big_j(sub_box(k, x))
        assert jx.lo > 0
        new = isub(Itv(mid), idiv(fm, jx))
        x = Itv(max(x.lo, new.lo), min(x.hi, new.hi))
        trace.append(x)
    return k, x, trace


K_EXIT, TAU_S, TRACE = newton()


# ---------------------------------------------------------------- constants of the lemma on the exit cell
def lipschitz():
    k = K_EXIT
    box = sub_box(k, TAU_S)
    eps_loc = big_j(box).lo
    z = matmul([[x for x in r] for r in CELLS[k]["ZD"]], ZACCS[k])
    lam = frob_up(z)
    gi = grad_i(box)
    zt_g = [isum([imul(z[i][j], gi[i]) for i in range(8)]) for j in range(8)]
    g_up = eucl_up(zt_g)
    f_up = eucl_up(field(box))
    lip_tau = g_up / eps_loc
    lip_p = lam + f_up * lip_tau
    return dict(eps=eps_loc, lam=lam, g=g_up, f=f_up, lip_tau=lip_tau, lip_p=lip_p, box=box)


LIP = lipschitz()
RAD_K = usqrt(8 * HALF * HALF)  # Euclidean radius of K
EXIT_BOX = LIP["box"]


def fl_(x):
    return float(x)  # print only


# ---------------------------------------------------------------- theorems
@theorem
def validated_flow_and_variational_enclosure():
    return sorry(
        "Picard-Lindelof on each cell: if B + [0,h] F(box) lies strictly inside D (checked here for the"
        " deviation) then the true flow stays in ref + D on [0,h], and the variational flow stays in ZD."
        " Textbook, not read. Gronwall is its quantitative form."
    )


@theorem
def the_jacobi_pair_identity_for_the_derivative_of_i():
    """J = I' = 2 sum m_i x_i v_i equals 2 MQ q.u + 2 MY Y.V (scalar components, masses 1, 1, 1)."""
    a, b, c, d = [unknown(s) for s in ("a", "b", "c", "d")]  # x1, x2 and v1, v2 of one component
    x3, v3 = -a - b, -c - d  # centre of mass at rest
    q, y, u, vv = b - a, x3 - (a + b) / 2, d - c, v3 - (c + d) / 2
    return show(2 * (a * c + b * d + x3 * v3) == 2 * Q(1, 2) * q * u + 2 * Q(2, 3) * y * vv)


@theorem
def the_start_box_is_below_the_band():
    return (
        validated_flow_and_variational_enclosure()
        and IN[0].hi < BAND_LO
        and all(gaps_positive(b) for b in BOXES)
    )


@theorem
def every_cell_leaves_the_band_or_has_a_definite_sign():
    return (
        validated_flow_and_variational_enclosure()
        and all(kd in ("A", "B+", "B-") for kd in KINDS)
        and EPS > 0
    )


@theorem
def the_window_reaches_above_the_band():
    return validated_flow_and_variational_enclosure() and IN[NCELL].lo > BAND_HI


@theorem
def the_crossing_count_bound_is_computed():
    return (
        validated_flow_and_variational_enclosure()
        and N_BOUND >= 1
        and all(KINDS[k] != "B-" for k in BAND_CELLS)
    )


@theorem
def the_exit_time_is_enclosed_on_the_whole_box():
    return (
        validated_flow_and_variational_enclosure()
        and 0 <= TAU_S.lo <= TAU_S.hi <= H
        and width(TAU_S) < Q(1, 40)
        and LIP["eps"] > 0
    )


@theorem
def the_lipschitz_constants_are_explicit():
    """Lip tau = G / eps and Lip P = Lambda + Fmax Lip tau, rational numbers, with the bounds printed."""
    return (
        validated_flow_and_variational_enclosure()
        and LIP["lip_tau"] == LIP["g"] / LIP["eps"]
        and LIP["lip_p"] == LIP["lam"] + LIP["f"] * LIP["lip_tau"]
        and LIP["lip_tau"] < 5 / 2
        and LIP["lip_p"] < 11
    )


@theorem
def no_band_cell_has_negative_sign_so_the_orbit_crosses_exactly_once():
    """All band cells are B+: no downward crossing, so by alternation exactly one (upward) crossing."""
    return (
        validated_flow_and_variational_enclosure()
        and all(KINDS[k] == "B+" for k in BAND_CELLS)
        and IN[0].hi < S_LEVEL
    )


@theorem
def the_exit_state_lies_in_a_small_box():
    return validated_flow_and_variational_enclosure() and all(width(x) < Q(1, 5) for x in EXIT_BOX)


@main
def report():
    print("cells", NCELL, "window [0, %s]" % T_END, "kinds", "".join(k[0] for k in KINDS))
    print("I node 0", IN[0], "I node end", IN[NCELL])
    print("eps", fl_(EPS), "Jmax", fl_(JMAX), "N bound", N_BOUND)
    print("bracket cell", K_EXIT, "tau enclosure", TAU_S, "(t0 = %s)" % (K_EXIT * H))
    for t in TRACE:
        print("  newton", t)
    print(
        "local eps",
        fl_(LIP["eps"]),
        "Lambda",
        fl_(LIP["lam"]),
        "G",
        fl_(LIP["g"]),
        "Fmax",
        fl_(LIP["f"]),
    )
    print("Lip tau", fl_(LIP["lip_tau"]), "Lip P", fl_(LIP["lip_p"]), "radius of K", fl_(RAD_K))
    print("exit box widths", [fl_(width(x)) for x in EXIT_BOX])
