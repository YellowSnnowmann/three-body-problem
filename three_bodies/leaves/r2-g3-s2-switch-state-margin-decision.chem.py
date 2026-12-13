"""Is the margin of the new pair at a switch a function of the state? (leaf r2-g3-s2, kind computation)

Joins by reading (nothing here checks them):
  H1 the Jacobi split E = E_ik + T_j - U_j with total momentum 0 (textbook; checked below only on
     exact collinear sample states, named sorry `jacobi_split_in_general`);
  H2 the velocity step: at a fixed shape a velocity pair with pair kinetic budget a, far kinetic
     budget b and angular momentum L exists iff L <= s sqrt(2 mu a) + R sqrt(2 nu b) (hand proof in
     the .md, section 2, named sorry `velocity_split_exists_iff_caps_reach_L`);
  H3 the h-range step: for h in [1, 501/500] the far pull U_j only falls and the arm R only grows
     as h grows, so the certificate at (h = 501/500 for U, h = 1 for R) covers the whole range
     (hand, .md section 3);
  H4 the 12 gated levels are quoted from `s2-switch-gate-all-levels.md` (not recomputed here);
     the floor d = 1/1000 is the default of `b_handover_gate.confinement` (read), not a stated
     parameter of the level;
  H5 W is the exact energy level; only the outward-rounded bound W_up = -energy(rows).lo >= W is
     used, and the certificate is monotone in W (a smaller true W only helps).
Sources: s2-switch-certificate-carry.md (read in full), s2-switch-gate-all-levels.md (read; table
quoted). a6-parametric-family-qe.md is a method pointer only; no quantifier elimination is run.
No outside paper. `data/what_staying_needs.csv` is read for the 195 numbers.

What it shows, exactly: for each of the 183 ungated levels there is a labelling (i, j, k), a rational
gap s and a rational margin u < 0 such that a state with (S) at h anywhere in [1, 501/500], gaps all
at least s, energy -W, angular momentum L and E_ik - E = u exists. The existence of the velocities is
certified by exact rational lower bounds for two square roots and an exact upper bound for L.
It does not show the state is reachable from any launch.
"""

import csv
import math
import sys
from fractions import Fraction as frac
from pathlib import Path

from chemlean import *

_HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_HERE))

import any_start_map  # noqa: E402
from j_monotone_map import angular_momentum_squared  # noqa: E402
from what_could_be_kept_map import energy  # noqa: E402

H_MAX = frac(501, 500)
FLOOR = frac(1, 1000)
GATED = {101, 314, 341, 376, 551, 1059, 1102, 1320, 1544, 1561, 1947, 1987}  # quoted, H4

# level -> (i, j, k, s, u): shared body i, far body j, new pair (i, k); s = r_ik, u = E_ik - E < 0.
WITNESS = {
    35: (1, 2, 0, "47/625", "-6376493/10000000"),
    61: (1, 0, 2, "363/10000", "-2965191/2000000"),
    68: (0, 1, 2, "4497/5000", "-313357/10000000"),
    71: (2, 0, 1, "8563/10000", "-33873/1250000"),
    89: (1, 2, 0, "1507/10000", "-2709/156250"),
    98: (0, 1, 2, "51/10000", "-6465283/1250000"),
    100: (1, 0, 2, "831/5000", "-486709/10000000"),
    124: (2, 0, 1, "1263/5000", "-90653/2000000"),
    179: (2, 0, 1, "7873/10000", "-87/5000"),
    192: (0, 2, 1, "407/1250", "-337833/10000000"),
    199: (1, 2, 0, "1667/10000", "-917577/2500000"),
    220: (2, 0, 1, "182/625", "-36629/5000000"),
    237: (0, 2, 1, "31/1000", "-31721/312500"),
    262: (0, 2, 1, "63/10000", "-5459039/5000000"),
    263: (2, 1, 0, "73/10000", "-17716931/10000000"),
    280: (1, 0, 2, "5153/10000", "-268903/2500000"),
    292: (0, 1, 2, "1159/10000", "-329061/2000000"),
    299: (2, 0, 1, "1633/10000", "-1044321/10000000"),
    300: (0, 1, 2, "23841/10000", "-73621/10000000"),
    306: (1, 0, 2, "3689/5000", "-59109/10000000"),
    317: (0, 1, 2, "831/10000", "-649843/10000000"),
    318: (2, 1, 0, "897/5000", "-26711/500000"),
    350: (1, 2, 0, "1433/5000", "-5257/156250"),
    379: (2, 1, 0, "273/5000", "-988519/10000000"),
    380: (0, 1, 2, "17/200", "-581203/2000000"),
    386: (1, 2, 0, "3619/10000", "-93669/1250000"),
    394: (1, 2, 0, "2113/10000", "-2448113/10000000"),
    403: (0, 1, 2, "399/500", "-143683/10000000"),
    415: (2, 1, 0, "37/1000", "-17110203/10000000"),
    421: (2, 1, 0, "88/125", "-71003/5000000"),
    422: (2, 1, 0, "541/10000", "-266247/5000000"),
    431: (0, 2, 1, "1049/10000", "-300619/1000000"),
    443: (2, 0, 1, "819/5000", "-24133/625000"),
    460: (1, 0, 2, "502/625", "-77959/10000000"),
    470: (1, 2, 0, "809/5000", "-12541/312500"),
    473: (0, 1, 2, "1269/2500", "-253889/10000000"),
    479: (0, 1, 2, "143/2500", "-7303283/10000000"),
    489: (2, 0, 1, "1763/5000", "-541389/5000000"),
    497: (0, 1, 2, "1/400", "-49242533/10000000"),
    510: (1, 2, 0, "2989/10000", "-273747/2500000"),
    524: (2, 0, 1, "241/2000", "-6473511/10000000"),
    530: (2, 1, 0, "2703/10000", "-13702/78125"),
    554: (2, 0, 1, "201/2500", "-3272097/10000000"),
    595: (0, 1, 2, "561/1000", "-128761/10000000"),
    599: (2, 0, 1, "353/1250", "-157443/10000000"),
    626: (0, 2, 1, "281/2500", "-21981/2000000"),
    646: (0, 2, 1, "2157/2500", "-143817/10000000"),
    660: (2, 1, 0, "259/10000", "-317347/400000"),
    663: (2, 1, 0, "37/125", "-161681/10000000"),
    680: (0, 2, 1, "619/2000", "-396091/5000000"),
    689: (2, 1, 0, "451/1250", "-290099/5000000"),
    707: (0, 2, 1, "71/400", "-6767/31250"),
    722: (1, 0, 2, "1433/5000", "-596893/5000000"),
    726: (1, 2, 0, "1319/10000", "-201603/10000000"),
    785: (2, 1, 0, "363/2000", "-1219893/10000000"),
    798: (2, 0, 1, "333/10000", "-22776913/10000000"),
    799: (1, 0, 2, "1/1000", "-150269259/2500000"),
    805: (0, 1, 2, "97/2000", "-306439/5000000"),
    816: (2, 0, 1, "631/10000", "-5853963/5000000"),
    829: (0, 2, 1, "411/10000", "-2722613/10000000"),
    837: (1, 2, 0, "19/50", "-471/200000"),
    845: (0, 2, 1, "193/10000", "-24313/250000"),
    858: (0, 1, 2, "379/10000", "-604851/5000000"),
    862: (1, 2, 0, "491/10000", "-2873277/10000000"),
    878: (0, 2, 1, "341/2500", "-41141/125000"),
    882: (0, 1, 2, "27/2500", "-602203/1250000"),
    893: (2, 0, 1, "1189/5000", "-156831/10000000"),
    900: (0, 2, 1, "3159/10000", "-1417167/10000000"),
    906: (0, 2, 1, "137/2500", "-42819/1000000"),
    909: (2, 0, 1, "669/10000", "-4208697/5000000"),
    912: (1, 0, 2, "5943/5000", "-5593/500000"),
    939: (2, 1, 0, "20479/10000", "-1131/78125"),
    963: (1, 0, 2, "4491/10000", "-27453/2000000"),
    979: (1, 0, 2, "849/2500", "-493607/5000000"),
    992: (2, 1, 0, "321/400", "-26079/5000000"),
    1004: (2, 0, 1, "13/5000", "-13590319/1250000"),
    1029: (1, 2, 0, "1027/5000", "-212113/2000000"),
    1072: (2, 0, 1, "901/10000", "-1112901/10000000"),
    1086: (1, 0, 2, "181/125", "-35267/2500000"),
    1098: (2, 0, 1, "4781/10000", "-157259/2500000"),
    1101: (2, 1, 0, "133/10000", "-6652511/2000000"),
    1126: (1, 0, 2, "1599/1000", "-17599/5000000"),
    1129: (0, 2, 1, "129/10000", "-19227757/10000000"),
    1144: (1, 0, 2, "157/625", "-229611/1000000"),
    1146: (0, 2, 1, "1043/10000", "-16537/312500"),
    1147: (0, 2, 1, "163/2500", "-755323/5000000"),
    1149: (1, 2, 0, "10567/10000", "-32969/1250000"),
    1152: (0, 2, 1, "433/1000", "-223031/2000000"),
    1154: (2, 0, 1, "6091/10000", "-128207/2000000"),
    1171: (0, 2, 1, "119/2500", "-5778993/10000000"),
    1181: (0, 1, 2, "2407/10000", "-111483/400000"),
    1185: (2, 1, 0, "79/10000", "-17133603/10000000"),
    1206: (1, 0, 2, "22/625", "-452609/312500"),
    1209: (0, 2, 1, "18/125", "-220449/5000000"),
    1211: (1, 2, 0, "2009/5000", "-43179/1250000"),
    1238: (0, 1, 2, "807/2500", "-360513/5000000"),
    1242: (2, 1, 0, "7567/10000", "-192309/10000000"),
    1252: (0, 2, 1, "1569/10000", "-1200583/5000000"),
    1265: (1, 2, 0, "3469/2500", "-26453/10000000"),
    1278: (1, 2, 0, "79/2500", "-20438467/10000000"),
    1288: (0, 2, 1, "401/5000", "-1181323/1250000"),
    1292: (2, 1, 0, "757/5000", "-446013/1250000"),
    1296: (1, 2, 0, "12/125", "-655193/2500000"),
    1306: (1, 0, 2, "517/1000", "-38263/10000000"),
    1307: (0, 1, 2, "28/625", "-11318187/10000000"),
    1319: (1, 2, 0, "2279/10000", "-14633/200000"),
    1329: (1, 0, 2, "16013/5000", "-16037/5000000"),
    1334: (1, 2, 0, "81/400", "-167181/2000000"),
    1360: (0, 2, 1, "347/5000", "-64923/400000"),
    1372: (1, 0, 2, "409/5000", "-357961/5000000"),
    1377: (2, 1, 0, "407/2000", "-1905063/5000000"),
    1390: (1, 2, 0, "101/1250", "-2855271/5000000"),
    1394: (2, 0, 1, "9017/10000", "-4814/78125"),
    1400: (1, 2, 0, "2313/5000", "-575769/10000000"),
    1425: (0, 2, 1, "503/10000", "-497633/1000000"),
    1426: (2, 0, 1, "1211/10000", "-1622369/10000000"),
    1452: (1, 0, 2, "5773/10000", "-88933/10000000"),
    1455: (1, 2, 0, "609/10000", "-1093729/10000000"),
    1460: (0, 1, 2, "243/625", "-508911/10000000"),
    1479: (1, 2, 0, "553/10000", "-2064679/2000000"),
    1481: (1, 2, 0, "89/1000", "-10929/156250"),
    1484: (0, 2, 1, "1/1000", "-1031683/500000"),
    1489: (0, 2, 1, "143/10000", "-12862257/2500000"),
    1492: (2, 1, 0, "3711/5000", "-839/250000"),
    1500: (0, 2, 1, "1877/5000", "-74401/500000"),
    1502: (1, 2, 0, "2273/2000", "-23901/5000000"),
    1505: (2, 0, 1, "3367/10000", "-104203/2500000"),
    1522: (1, 2, 0, "307/10000", "-611993/2000000"),
    1532: (0, 1, 2, "1431/5000", "-1630477/10000000"),
    1557: (1, 0, 2, "4337/10000", "-15881/500000"),
    1558: (1, 2, 0, "61/5000", "-3866717/10000000"),
    1564: (2, 0, 1, "2061/1000", "-135469/5000000"),
    1569: (2, 1, 0, "39/400", "-278317/2500000"),
    1593: (0, 2, 1, "409/5000", "-1128083/10000000"),
    1609: (0, 2, 1, "1773/5000", "-3933/400000"),
    1614: (1, 0, 2, "278/625", "-633183/5000000"),
    1619: (1, 0, 2, "177/10000", "-3644373/2500000"),
    1620: (0, 1, 2, "639/10000", "-100039/2500000"),
    1625: (2, 0, 1, "21/2000", "-3725729/5000000"),
    1639: (1, 2, 0, "431/1250", "-418387/10000000"),
    1641: (2, 0, 1, "31/400", "-4972097/10000000"),
    1649: (1, 0, 2, "7/400", "-2567117/1000000"),
    1652: (0, 2, 1, "841/2000", "-80221/10000000"),
    1664: (0, 1, 2, "141/10000", "-5015531/5000000"),
    1665: (2, 1, 0, "1699/10000", "-235851/10000000"),
    1680: (1, 2, 0, "767/2500", "-76701/10000000"),
    1694: (0, 1, 2, "1353/2500", "-48263/2000000"),
    1710: (1, 0, 2, "3389/5000", "-180119/10000000"),
    1712: (0, 1, 2, "1029/5000", "-267433/10000000"),
    1720: (0, 1, 2, "1453/10000", "-661397/10000000"),
    1721: (0, 2, 1, "1347/10000", "-715973/2500000"),
    1725: (1, 2, 0, "1851/2000", "-278899/10000000"),
    1739: (1, 0, 2, "159/10000", "-141311/125000"),
    1743: (2, 1, 0, "1899/2500", "-33567/1250000"),
    1746: (0, 1, 2, "27/2000", "-15643079/2500000"),
    1749: (0, 2, 1, "987/10000", "-991859/10000000"),
    1769: (1, 2, 0, "2717/10000", "-718781/10000000"),
    1772: (2, 1, 0, "2957/2000", "-38097/2000000"),
    1777: (1, 2, 0, "271/500", "-591759/5000000"),
    1783: (0, 2, 1, "7/2000", "-202469/625000"),
    1790: (1, 2, 0, "63/200", "-138869/5000000"),
    1798: (0, 1, 2, "667/2500", "-252983/10000000"),
    1799: (2, 0, 1, "24249/10000", "-11897/1000000"),
    1806: (0, 2, 1, "287/10000", "-18715731/10000000"),
    1835: (1, 0, 2, "53/2000", "-2641611/10000000"),
    1852: (1, 0, 2, "28/625", "-2233187/10000000"),
    1862: (1, 0, 2, "3429/10000", "-448507/5000000"),
    1867: (1, 0, 2, "101/2000", "-8633263/10000000"),
    1880: (0, 2, 1, "1959/5000", "-591307/5000000"),
    1893: (0, 2, 1, "4799/5000", "-250399/5000000"),
    1903: (1, 0, 2, "6881/10000", "-8647/1250000"),
    1916: (2, 0, 1, "99/10000", "-27836307/5000000"),
    1917: (0, 2, 1, "1241/10000", "-206661/10000000"),
    1922: (0, 1, 2, "801/5000", "-3480157/10000000"),
    1925: (0, 1, 2, "1833/5000", "-256359/2000000"),
    1944: (0, 2, 1, "10823/10000", "-209227/10000000"),
    1949: (2, 0, 1, "209/2000", "-649401/5000000"),
    1951: (1, 0, 2, "53/10000", "-17465209/10000000"),
    1955: (1, 2, 0, "227/5000", "-1424267/2500000"),
    1965: (2, 1, 0, "5543/10000", "-851819/10000000"),
    1967: (1, 0, 2, "1151/5000", "-2302971/10000000"),
    1991: (1, 2, 0, "67/2500", "-15460123/10000000"),
    1996: (1, 0, 2, "283/5000", "-260897/2500000"),
}


def numbers():
    with (_HERE / "data" / "what_staying_needs.csv").open(newline="") as file:
        return [int(r["number"]) for r in csv.DictReader(file)]


def _lo(q, prec=10**30):
    """Rational r with r*r <= q (exact check below)."""
    r = frac(math.isqrt(q.numerator * prec * prec // q.denominator), prec)
    assert r * r <= q
    return r


def _hi(q, prec=10**30):
    r = frac(math.isqrt(q.numerator * prec * prec // q.denominator) + 1, prec)
    assert r * r >= q
    return r


def certificate(number):
    """Exact gap X + Y - L_hi, where X + Y <= s sqrt(2 mu a) + R sqrt(2 nu b) at the worst h."""
    rows = any_start_map.draw("litmas", number)
    i, j, k, s, u = WITNESS[number]
    s, u = frac(s), frac(u)
    ms = [r[0] for r in rows]
    mi, mj, mk = ms[i], ms[j], ms[k]
    mu = mi * mk / (mi + mk)
    nu = mj * (mi + mk) / (mi + mj + mk)
    w_up = -energy(rows).lo
    a = u - w_up + mi * mk / s  # budget of the pair ik beyond its rest energy -mi mk/s
    b = mj * (mi / H_MAX + mk / (1 + H_MAX)) / s - u  # far kinetic energy T_j = U_j - u, worst h
    if not (u < 0 and a >= 0 and b > 0 and s >= FLOOR):
        return None
    arm = 1 + mk / (mi + mk)  # R / s at h = 1, collinear, j beyond i
    x = s * _lo(2 * mu * a)
    y = s * arm * _lo(2 * nu * b)
    return x + y - _hi(angular_momentum_squared(rows))


@theorem
def the_ungated_set_has_183_levels():
    nums = numbers()
    ung = sorted(n for n in nums if n not in GATED)
    return len(nums) == 195 and len(ung) == 183 and ung == sorted(WITNESS)


@theorem
def every_ungated_level_has_a_state_with_negative_margin():
    """For each of the 183 levels the exact certificate gap is >= 0, with u < 0 and s >= 1/1000."""
    return all((c := certificate(n)) is not None and c >= 0 for n in sorted(WITNESS))


@theorem
def the_margin_identity_on_exact_collinear_states():
    """E_ik - E = U_j - T_j, checked on exact rational collinear states (evidence for H1)."""
    states = [
        ((frac(1, 2), frac(1, 3), frac(1, 6)), frac(1, 5), frac(501, 500), (frac(1, 7), frac(-2, 3)), (frac(2, 5), frac(1, 9))),
        ((frac(2, 5), frac(2, 5), frac(1, 5)), frac(3, 10), frac(1), (frac(-1, 3), frac(1, 2)), (frac(3, 4), frac(-1, 5))),
        ((frac(1, 7), frac(4, 7), frac(2, 7)), frac(2, 9), frac(251, 250), (frac(5, 6), frac(1, 4)), (frac(-1, 8), frac(1, 3))),
    ]
    ok = True
    for (mi, mj, mk), s, h, rv, bv in states:
        m_pair = mi + mk
        big_m = m_pair + mj
        mu, nu = mi * mk / m_pair, mj * m_pair / big_m
        # positions on the x axis: i at 0, k at s, j at -h s; then shift to the centre of mass
        xs = {"i": frac(0), "k": s, "j": -h * s}
        cm = (mi * xs["i"] + mk * xs["k"] + mj * xs["j"]) / big_m
        pos = {n: (x - cm, frac(0)) for n, x in xs.items()}
        # Jacobi velocities: rv = relative velocity of k to i, bv = velocity of j to the pair centre
        vc = (-mj * bv[0] / big_m, -mj * bv[1] / big_m)
        vel = {
            "j": (vc[0] + bv[0], vc[1] + bv[1]),
            "i": (vc[0] - mk / m_pair * rv[0], vc[1] - mk / m_pair * rv[1]),
            "k": (vc[0] + mi / m_pair * rv[0], vc[1] + mi / m_pair * rv[1]),
        }
        mass = {"i": mi, "j": mj, "k": mk}
        kin = sum(mass[n] * (vel[n][0] ** 2 + vel[n][1] ** 2) / 2 for n in mass)
        r_ij, r_ik, r_jk = h * s, s, (1 + h) * s
        pot = -(mi * mk / r_ik + mi * mj / r_ij + mj * mk / r_jk)
        e_total = kin + pot
        e_ik = mu * (rv[0] ** 2 + rv[1] ** 2) / 2 - mi * mk / r_ik
        u_far = mj * (mi / r_ij + mk / r_jk)
        t_far = nu * (bv[0] ** 2 + bv[1] ** 2) / 2
        ok = ok and (e_ik - e_total == u_far - t_far)
        ok = ok and all(sum(mass[n] * vel[n][c] for n in mass) == 0 for c in (0, 1))
    return ok


@theorem
def jacobi_split_in_general():
    """Hand join H1, named sorry: the split holds for every state with total momentum 0."""
    return sorry("E = E_ik + T_j - U_j for every three-body state in the centre-of-mass frame (textbook)")


@theorem
def velocity_split_exists_iff_caps_reach_L():
    """Hand join H2, named sorry (proof in the .md, section 2)."""
    return sorry(
        "given pair kinetic budget a >= 0 and far budget b >= 0, velocities with exactly these tangential"
        " plus radial energies and angular momentum of size L exist iff L <= s sqrt(2 mu a) + R sqrt(2 nu b)"
    )


@theorem
def the_witness_is_not_known_to_be_reachable():
    """Not decided. The states above satisfy (S) and the level; nothing shows an admitted launch
    reaches one."""
    return sorry("open: reachability of a state with (S) and u <= 0 from an admitted launch")


@theorem
def no_state_only_margin_on_the_ungated_levels():
    """If a margin e'' > 0 had to hold at every state with (S) on the level, every witness would
    contradict it as a margin on states. Conditional on the named sorries H1 and H2 above. Whether it
    refutes (i) as stated also needs reachability, which stays open (next theorem)."""
    return (
        every_ungated_level_has_a_state_with_negative_margin()
        and jacobi_split_in_general()
        and velocity_split_exists_iff_caps_reach_L()
    )


@main
def show():
    worst = min((certificate(n), n) for n in sorted(WITNESS))
    print("levels certified:", len(WITNESS), "smallest certificate gap:", float(worst[0]), "at level", worst[1])
