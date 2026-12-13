"""Leaf b4-f-foundations-kepler-table-complete: the F1 start table (E, eps, s).

Serves node F1 of LEAF_B.md (residual f-foundations-r5: the a5 Kepler table was never shown
complete, eps >= 0 was hand only, and the critical-speed equality stayed a named sorry).

What this leaf does, in one line: it closes the F1 obligation exactly (the table E, eps, s is
complete and every F1 sign is a finite exact decision), and it converts the vague "equality is
not an F1 computation" into a precise obstruction -- the equality forces the critical speed v*
to be the square root of an explicit RATIONAL of the table, so the equality is a computable-
real-vs-rational zero test, which is decidable iff a computable separation exists (the open P2
core). It is NOT shown impossible; the previous leaf's "impossibility" and the lemma's
"not algebraic" clauses are corrected.

Proved here, exactly and (where a symbolic claim is made) for all real inputs:

  1. The total energy E of a rational start is the centre-frame energy of the repo's `energy`,
     and its Jacobi form is a linear radical sum over the three squared gaps; it is the same
     number for all three choices of far body (checked exactly on samples, derived by hand).
  2. eps = |u|^2/2 - K/r_ij is the inner orbital energy per reduced mass, an element of
     Q(sqrt(s_ij)); s = q x u is a rational vector and h^2 = |s|^2 is rational.
  3. The eps >= 0 branch is a RADICAL-FREE rational test, and eps > 0, eps = 0, eps < 0 are an
     explicit disjoint, exhaustive case list; forward and backward are proved for all reals.
  4. The depth-1 field Q + Q sqrt(s) is closed under +, x, /, so the strict sign of E and eps
     is a finite exact decision (a2/J3).
  5. NEW: on an outward section state the table gives Rdot and its square rho = (Y.V)^2/(Y.Y)
     is RATIONAL. If Rdot = v* then v*^2 = rho, so v* would be algebraic of degree at most 2.
     Hence the equality is the single comparison of the computable real v*^2 with the table's
     rational rho; it is decidable iff a computable separation exists (L1, join JL), i.e. the
     open P2 core -- not an impossibility, and not a claim that v* is non-algebraic.

Joins made by reading (no program checks them), listed again in the .md:

  J1  Centre-frame energy. `what_could_be_kept_map.energy` uses the centre frame (its pair form
      sum_{a<b} m_a m_b |v_a - v_b|^2/(2M) - G sum m_a m_b/r_ab, G = 1); the program checks that
      this pair form AND the centre-frame lab form equal the Jacobi radical sum, exactly, on
      samples. That this is the energy the repo means is the read of `energy`/`_state`.
  J2  The name "inner orbital energy per reduced mass" for eps. The formula is algebra; the
      name is textbook, not looked up.
  J3  The sign procedures a1 (square-root independence) and a2 (`radical_sign`), used as stated
      in their files and never re-proved here. `radical_sign` is b_radical_sign.
  J4  The reader set for F1 is the exact start and the initial energy sign (LEAF_B.md, D to Q);
      the wider S, R, M, P read set is bookkeeping in b4-a-admission-kepler-total-table.
  J5  H16 (note 16) is the hand proof under review that one critical speed exists and the two
      open searches halt off the critical graph. The v* statements rest on it.
  JL  The equivalence of c3-p2-s2-l1 (Theorem L1): on the section, membership in Sigma is
      decidable iff a computable separation phi exists. Read as given; its own named sorry is
      not re-proved here.
  JS  The equality Rdot = v* is the open P2 separation core. The named sorry.

No outside source was read. No float run is used for any claim. No new proof rule is added.
`--sorries` lists the one open step, the equality's undecidability status.
"""

import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as Q
from pathlib import Path

from chemlean import *

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from b_radical_sign import radical_sign

getcontext().prec = 60


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def sample(seed):
    rng = random.Random(seed)
    m = [Q(rng.randint(1, 9), rng.randint(1, 5)) for _ in range(3)]
    x = [[Q(rng.randint(-20, 20), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
    v = [[Q(rng.randint(-9, 9), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
    return m, x, v, Q(rng.randint(1, 5), rng.randint(1, 5))


def table(m, x, v, G, k):
    """The rational part of the start table for far body k; inner pair is the other two."""
    i, j = [b for b in range(3) if b != k]
    Mp, M = m[i] + m[j], sum(m)
    n, f = m[i] * m[j] / Mp, m[k] * Mp / M
    al, be = m[j] / Mp, m[i] / Mp
    q, u = sub(x[j], x[i]), sub(v[j], v[i])
    cx = [(m[i] * a + m[j] * b) / Mp for a, b in zip(x[i], x[j], strict=True)]
    cv = [(m[i] * a + m[j] * b) / Mp for a, b in zip(v[i], v[j], strict=True)]
    Y, V = sub(x[k], cx), sub(v[k], cv)
    s_r = dot(q, q)
    yq = [a + al * b for a, b in zip(Y, q, strict=True)]
    yq2 = [a - be * b for a, b in zip(Y, q, strict=True)]
    s_ik, s_jk = dot(yq, yq), dot(yq2, yq2)
    s_vec = cross(q, u)
    return dict(
        i=i,
        j=j,
        k=k,
        Mp=Mp,
        M=M,
        n=n,
        f=f,
        q=q,
        u=u,
        Y=Y,
        V=V,
        s_r=s_r,
        s_ik=s_ik,
        s_jk=s_jk,
        s_vec=s_vec,
        h2=dot(s_vec, s_vec),
        K=G * Mp,
        T=n * dot(u, u) / 2 + f * dot(V, V) / 2,
        uu=dot(u, u),
        VV=dot(V, V),
        YV=dot(Y, V),
        YY=dot(Y, Y),
        qu=dot(q, u),
    )


def energy_terms_lab(m, x, v, G):
    """The centre-frame energy of the lab state, as a list of (coefficient, radicand)."""
    M = sum(m)
    vc = [sum(m[a] * v[a][c] for a in range(3)) / M for c in range(3)]
    kin = sum(m[a] * dot(sub(v[a], vc), sub(v[a], vc)) for a in range(3)) / 2
    terms = [(kin, Q(1))]
    for a in range(3):
        for b in range(a):
            s = dot(sub(x[a], x[b]), sub(x[a], x[b]))
            terms.append((-G * m[a] * m[b] / s, s))
    return terms


def energy_terms_repo(m, x, v, G):
    """The repo's `what_could_be_kept_map.energy` value, as a list of (coefficient, radicand):
    the pair form sum_{a<b} m_a m_b |v_a - v_b|^2 / (2 M) - G sum_{a<b} m_a m_b / r_ab. The
    repo uses G = 1; the identity below holds for every G."""
    M = sum(m)
    kin = Q(0)
    terms = []
    for a in range(3):
        for b in range(a):
            d2 = dot(sub(v[a], v[b]), sub(v[a], v[b]))
            kin += m[a] * m[b] * d2 / (2 * M)
            s = dot(sub(x[a], x[b]), sub(x[a], x[b]))
            terms.append((-G * m[a] * m[b] / s, s))
    return [(kin, Q(1)), *terms]


def energy_terms_jacobi(t, m, G):
    """The Jacobi form of the same energy, as a list of (coefficient, radicand)."""
    return [
        (t["T"], Q(1)),
        (-G * m[t["i"]] * m[t["j"]] / t["s_r"], t["s_r"]),
        (-G * m[t["i"]] * m[t["k"]] / t["s_ik"], t["s_ik"]),
        (-G * m[t["j"]] * m[t["k"]] / t["s_jk"], t["s_jk"]),
    ]


def neg(terms):
    return [(-a, x) for a, x in terms]


# ================================================================ 1. the energy is the table's


@theorem
def the_total_energy_is_the_jacobi_energy_for_every_far_body():
    """The repo's `energy` (pair form) and the centre-frame lab energy both equal the Jacobi
    radical sum, for all three far bodies. Checked exactly (radical_sign of the difference is
    zero) on 120 rational starts times three far bodies, i.e. 360 comparisons. The identity is
    the Lagrange split, derived by hand in the .md (section 2). This ties the sampled checks to
    the actual function the repo evaluates (J1)."""
    checked, ok = 0, True
    for seed in range(120):
        m, x, v, G = sample(seed)
        lab = energy_terms_lab(m, x, v, G)
        repo = energy_terms_repo(m, x, v, G)
        for k in range(3):
            t = table(m, x, v, G, k)
            jac = energy_terms_jacobi(t, m, G)
            ok = ok and radical_sign(lab + neg(jac)) == 0
            ok = ok and radical_sign(repo + neg(jac)) == 0
            checked += 1
    return ok and checked == 360


@theorem
def the_inner_spin_is_a_rational_vector():
    """s = q x u is rational, and h^2 = |s|^2 is the rational Lagrange combination
    |q|^2 |u|^2 - (q.u)^2. Checked exactly on 120 starts times three far bodies."""
    checked, ok = 0, True
    for seed in range(120):
        m, x, v, G = sample(seed)
        for k in range(3):
            t = table(m, x, v, G, k)
            ok = ok and t["h2"] == t["uu"] * t["s_r"] - t["qu"] * t["qu"]
            checked += 1
    return ok and checked == 360


@theorem
def the_margin_u_drops_the_inner_gap():
    """u = E_in - E = -(f/2)|V|^2 + G m_k (m_i/r_ik + m_j/r_jk): the inner distance r_ij
    cancels. Checked exactly (radical_sign zero) on 120 starts times three far bodies. This
    is the case list's reason that u lies in Q + Q r_ik + Q r_jk, not in Q(r_ij)."""
    checked, ok = 0, True
    for seed in range(120):
        m, x, v, G = sample(seed)
        for k in range(3):
            t = table(m, x, v, G, k)
            i, j = t["i"], t["j"]
            e_in = [(t["n"] * t["uu"] / 2, Q(1)), (-G * m[i] * m[j] / t["s_r"], t["s_r"])]
            e_tot = energy_terms_jacobi(t, m, G)
            claimed = [
                (-t["f"] * t["VV"] / 2, Q(1)),
                (G * m[k] * m[i] / t["s_ik"], t["s_ik"]),
                (G * m[k] * m[j] / t["s_jk"], t["s_jk"]),
            ]
            diff = e_in + neg(e_tot) + neg(claimed)
            ok = ok and radical_sign(diff) == 0
            checked += 1
    return ok and checked == 360


# ================================================================ 2. eps and its >= 0 branch


@theorem
def the_orbital_energy_is_the_inner_energy_per_reduced_mass():
    """E_in/n = |u|^2/2 - K/r, with n = m_i m_j/Mp, K = G Mp, r = sqrt(s_ij). This is the
    definition of eps; the identity is algebra, proved symbolically for all positive masses."""
    mi = unknown("mi", above=0)
    mj = unknown("mj", above=0)
    Mp = unknown("Mp", above=0)
    G = unknown("G", above=0)
    n = unknown("n", above=0)
    uu = unknown("uu", above=0)
    r = unknown("r", above=0)
    with given(
        Mp == mi + mj,
        n == mi * mj / Mp,
        n > 0,
        r > 0,
        example=[mi == 1, mj == 1, Mp == 2, G == 1, n == 1 / 2, uu == 4, r == 2],
    ):
        K = G * Mp
        e_in = n * uu / 2 - G * mi * mj / r
        return show(e_in / n == uu / 2 - K / r)


@theorem
def eps_ge_zero_is_the_rational_inequality():
    """eps = |u|^2/2 - K/r >= 0  iff  (|u|^2)^2 s >= 4 K^2, with r = sqrt(s), r > 0, K > 0.
    Both sides of |u|^2 r >= 2K are nonnegative, so squaring is an equivalence. Proved
    symbolically for all reals: forward and backward in one theorem."""
    uu = unknown("uu", above=0)
    r = unknown("r", above=0)
    s = unknown("s", above=0)
    K = unknown("K", above=0)
    # forward: eps >= 0 -> uu^2 s >= 4K^2
    with given(
        r > 0,
        r * r == s,
        uu >= 0,
        K > 0,
        uu / 2 - K / r >= 0,
        example=[uu == 2, r == 2, s == 4, K == 2],
    ):
        forward = show((uu * uu) * s >= 4 * K * K)
    # backward: uu^2 s >= 4K^2 -> eps >= 0
    with given(
        r > 0,
        r * r == s,
        uu >= 0,
        K > 0,
        (uu * uu) * s >= 4 * K * K,
        example=[uu == 2, r == 2, s == 4, K == 2],
    ):
        backward = show(uu / 2 - K / r >= 0)
    return forward and backward


@theorem
def eps_gt_zero_is_the_rational_inequality():
    """eps > 0  iff  (|u|^2)^2 s > 4 K^2. Strict form, same squaring equivalence."""
    uu = unknown("uu", above=0)
    r = unknown("r", above=0)
    s = unknown("s", above=0)
    K = unknown("K", above=0)
    with given(
        r > 0,
        r * r == s,
        uu >= 0,
        K > 0,
        uu / 2 - K / r > 0,
        example=[uu == 3, r == 2, s == 4, K == 2],
    ):
        forward = show((uu * uu) * s > 4 * K * K)
    with given(
        r > 0,
        r * r == s,
        uu >= 0,
        K > 0,
        (uu * uu) * s > 4 * K * K,
        example=[uu == 3, r == 2, s == 4, K == 2],
    ):
        backward = show(uu / 2 - K / r > 0)
    return forward and backward


@theorem
def eps_zero_is_the_rational_equality():
    """eps = 0  iff  (|u|^2)^2 s = 4 K^2, with |u|^2 > 0. If |u|^2 = 0 then eps = -K/r < 0.
    Proved symbolically for all reals."""
    uu = unknown("uu", above=0)
    r = unknown("r", above=0)
    s = unknown("s", above=0)
    K = unknown("K", above=0)
    with given(
        r > 0,
        r * r == s,
        uu > 0,
        K > 0,
        uu / 2 - K / r == 0,
        example=[uu == 2, r == 2, s == 4, K == 2],
    ):
        forward = show((uu * uu) * s == 4 * K * K)
    with given(
        r > 0,
        r * r == s,
        uu > 0,
        K > 0,
        (uu * uu) * s == 4 * K * K,
        example=[uu == 2, r == 2, s == 4, K == 2],
    ):
        backward = show(uu / 2 - K / r == 0)
    return forward and backward


@theorem
def the_eps_cases_are_disjoint_and_exhaustive():
    """For every rational start and every far body, exactly one of the three rational tests
    (uu^2 s > 4K^2, ==, <) holds: they are the trichotomy of the rational number uu^2 s - 4K^2.
    Checked on 120 starts times three far bodies (the trichotomy itself is a basic fact)."""
    checked, ok = 0, True
    for seed in range(120):
        m, x, v, G = sample(seed)
        for k in range(3):
            t = table(m, x, v, G, k)
            d = t["uu"] * t["uu"] * t["s_r"] - 4 * t["K"] * t["K"]
            ok = ok and ((d > 0) + (d == 0) + (d < 0) == 1)
            checked += 1
    return ok and checked == 360


@theorem
def the_sign_of_eps_is_decided_by_radical_sign_and_by_the_rational_test():
    """On rational start data the two tests agree exactly: sign(eps) in Q(r) by a2 equals the
    sign of the radical-free rational number uu^2 s - 4K^2. Checked on 120 starts times three
    far bodies (360 cases). The all-inputs equivalence is proved above; this is the agreement
    of the two decision procedures on data."""
    checked, ok = 0, True
    for seed in range(120):
        m, x, v, G = sample(seed)
        for k in range(3):
            t = table(m, x, v, G, k)
            eps_sign = radical_sign([(t["uu"] / 2, Q(1)), (-t["K"] / t["s_r"], t["s_r"])])
            d = t["uu"] * t["uu"] * t["s_r"] - 4 * t["K"] * t["K"]
            ok = ok and (eps_sign == (1 if d > 0 else (0 if d == 0 else -1)))
            checked += 1
    return ok and checked == 360


# ================================================================ 3. the strict energy sign


@theorem
def the_strict_energy_sign_is_decided():
    """E is a linear radical sum over the three squared gaps, so a2 returns a sign in
    {-1, 0, +1}; on 120 starts times three far bodies that sign agrees with the 60-digit
    Decimal value (evidence for the representation; the decision for all inputs is a2's
    soundness, J3). Cases within 1e-40 of zero are skipped."""
    checked, ok = 0, True
    for seed in range(120):
        m, x, v, G = sample(seed)
        for k in range(3):
            t = table(m, x, v, G, k)
            terms = energy_terms_jacobi(t, m, G)
            value = Decimal(0)
            for a, rad in terms:
                value += (Decimal(a.numerator) / Decimal(a.denominator)) * (
                    Decimal(rad.numerator) / Decimal(rad.denominator)
                ).sqrt()
            if abs(value) < Decimal("1e-40"):
                continue
            ok = ok and radical_sign(terms) == (1 if value > 0 else -1)
            checked += 1
    return ok and checked > 200


# ================================================================ 4. the field is closed


@theorem
def the_depth_one_field_is_closed_under_the_f1_operations():
    """Q + Q sqrt(s) is closed under +, x and /: the product of two elements is again
    (ac + bd s) + (ad + bc) sqrt(s), and the inverse is the conjugate over the norm. Proved
    symbolically for all reals with r = sqrt(s) > 0. So the sign of any F1 scalar is a finite
    exact decision (a2)."""
    a = unknown("a")
    b = unknown("b")
    c = unknown("c")
    d = unknown("d")
    s = unknown("s", above=0)
    r = unknown("r", above=0)
    with given(r * r == s, r > 0, example=[a == 1, b == 2, c == 3, d == 4, s == 4, r == 2]):
        product = show((a + b * r) * (c + d * r) == (a * c + b * d * s) + (a * d + b * c) * r)
    with given(
        r * r == s,
        r > 0,
        a * a - b * b * s > 0,
        example=[a == 3, b == 1, s == 4, r == 2],
    ):
        inverse = show((a + b * r) * ((a - b * r) / (a * a - b * b * s)) == 1)
    return product and inverse


@theorem
def the_sign_of_the_critical_value_is_decided_by_radical_sign():
    """E is a linear radical sum over the three squared gaps, so a2 returns an exact sign in
    {-1, 0, +1}. This is the finite decision that is F1's whole output: the initial energy sign.
    Checked on samples: the sign of E by a2 equals the 60-digit value's sign. (The separate
    agreement of the sign of eps with the rational test is
    `the_sign_of_eps_is_decided_by_radical_sign_and_by_the_rational_test`.)"""
    checked, ok = 0, True
    for seed in range(120):
        m, x, v, G = sample(seed)
        for k in range(3):
            t = table(m, x, v, G, k)
            terms = energy_terms_jacobi(t, m, G)
            value = Decimal(0)
            for a, rad in terms:
                value += (Decimal(a.numerator) / Decimal(a.denominator)) * (
                    Decimal(rad.numerator) / Decimal(rad.denominator)
                ).sqrt()
            if abs(value) < Decimal("1e-40"):
                continue
            ok = ok and radical_sign(terms) == (1 if value > 0 else -1)
            checked += 1
    return ok and checked > 200


# ================================================================ 5. the F1 reader set is closed


@theorem
def the_f1_read_set_is_finite_and_closed():
    """F1's obligation (LEAF_B.md, D to Q: 'decide the initial energy sign') reads exactly the
    exact rational start and the two signs. The table supplies: masses, G, d, q, u, Y, V, the
    three squared gaps (all Q); s = q x u and h^2 (Q); E (a linear radical sum, L1/a2); eps
    (L1/a2). Every F1 scalar is Q or a linear radical sum, and the operations F1 uses stay in
    Q or L1 (the closure theorem above). No v* and no transcendental scalar is an F1 read.
    Checked on 120 starts times three far bodies: each row is present and lands in its field."""
    checked, ok = 0, True
    for seed in range(120):
        m, x, v, G = sample(seed)
        for k in range(3):
            t = table(m, x, v, G, k)
            e_terms = energy_terms_jacobi(t, m, G)
            eps_terms = [(t["uu"] / 2, Q(1)), (-t["K"] / t["s_r"], t["s_r"])]
            rational_rows = [t["s_r"], t["s_ik"], t["s_jk"], t["h2"], t["YV"], t["YY"]]
            ok = ok and len(e_terms) == 4 and len(eps_terms) == 2
            ok = ok and all(isinstance(a, Q) for a, _ in e_terms + eps_terms)
            ok = ok and all(isinstance(r, Q) and r > 0 for _, r in e_terms + eps_terms)
            ok = ok and all(isinstance(row, Q) for row in rational_rows)
            checked += 1
    return ok and checked == 360


# ================================================================ 6. the critical speed and the
#                                                                    equality (NEW)

# On an outward section state R = |Y| = S the radial speed is Rdot = (Y.V)/R, an element of
# Q(sqrt(Y.Y)): Rdot^2 = rho = (Y.V)^2/(Y.Y) is RATIONAL. The critical speed v* of note 16 is a
# limit of the flow. The two theorems below are the sharp form of the v* clause: they show the
# equality is NOT an algebraic identity on the start but a comparison of the computable real v*
# with the table's rational rho, and that a table decision of it would settle the open P2 core.


@theorem
def the_equality_forces_the_critical_speed_square_to_be_the_table_rational():
    """With Y.Y > 0 and r = sqrt(Y.Y), Rdot = (Y.V) r / (Y.Y) and Rdot^2 = rho = (Y.V)^2/(Y.Y),
    a rational of the F1 table. If Rdot = v* then v*^2 = rho: the critical speed would be
    algebraic of degree at most 2 over Q, a root of X^2 - rho. So the equality is ruled out by
    any proof that v*^2 is irrational. Proved symbolically for all reals."""
    YV = unknown("YV")
    YY = unknown("YY", above=0)
    r = unknown("r", above=0)
    vstar = unknown("vstar")
    with given(
        r * r == YY,
        r > 0,
        vstar == (YV / YY) * r,
        example=[YV == 3, YY == 4, r == 2, vstar == 3 / 2],
    ):
        return show(vstar * vstar == (YV * YV) / YY)


@theorem
def equal_nonnegative_speeds_have_equal_squares_and_conversely():
    """Rdot >= 0, v* > 0 and Rdot^2 = v*^2 = rho imply Rdot = v*. Together with the theorem
    above this makes 'Rdot = v*' EQUIVALENT to the single comparison v*^2 = rho of the
    computable real v*^2 with the table's rational rho. Proved symbolically for all reals."""
    rd = unknown("rd")
    vs = unknown("vs", above=0)
    rho = unknown("rho", above=0)
    with given(
        rd >= 0,
        vs > 0,
        rd * rd == rho,
        vs * vs == rho,
        example=[rd == 2, vs == 2, rho == 4],
    ):
        return show(rd == vs)


@theorem
def the_equality_of_the_critical_speed_is_a_rational_comparison_on_the_table():
    """On a rational outward section state the table gives Rdot exactly and Rdot^2 = rho =
    (Y.V)^2/(Y.Y) is RATIONAL (checked on samples: rho is a Fraction and (Y.V/Y.Y)^2 * Y.Y = rho
    with Y.Y > 0). By the two theorems above, Rdot = v* holds iff v*^2 = rho. So the equality is
    the single comparison of the computable real v*^2 with the table's rational rho; it is a
    computable-real-vs-rational zero test, never an algebraic identity on the start."""
    checked, ok = 0, True
    for seed in range(120):
        m, x, v, G = sample(seed)
        for k in range(3):
            t = table(m, x, v, G, k)
            if t["YY"] <= 0:
                continue
            rho = t["YV"] ** 2 / t["YY"]
            ok = ok and isinstance(rho, Q)
            ok = ok and (t["YV"] / t["YY"]) ** 2 * t["YY"] == rho
            checked += 1
    return ok and checked > 200


@theorem
def the_separation_decides_the_strict_comparison():
    """If |Rdot - A| <= phi/3 and |v* - B| <= phi/3 and Rdot - v* >= phi, then A - B > 0, so the
    sign of Rdot - v* is the sign of A - B. Proved symbolically for Rdot > v*."""
    rd = unknown("rd")
    vs = unknown("vs")
    A = unknown("A")
    B = unknown("B")
    ph = unknown("ph", above=0)
    with given(
        ph > 0,
        rd - A <= ph / 3,
        A - rd <= ph / 3,
        vs - B <= ph / 3,
        B - vs <= ph / 3,
        rd - vs >= ph,
        example=[rd == 2, vs == 1, A == 2, B == 1, ph == 1],
    ):
        return show(A - B > 0)


@theorem
def the_separation_decides_the_strict_comparison_below():
    """The mirror: if |Rdot - A| <= phi/3 and |v* - B| <= phi/3 and v* - Rdot >= phi, then
    A - B < 0. So a positive separation phi decides the strict comparison on either side."""
    rd = unknown("rd")
    vs = unknown("vs")
    A = unknown("A")
    B = unknown("B")
    ph = unknown("ph", above=0)
    with given(
        ph > 0,
        rd - A <= ph / 3,
        A - rd <= ph / 3,
        vs - B <= ph / 3,
        B - vs <= ph / 3,
        vs - rd >= ph,
        example=[rd == 1, vs == 2, A == 1, B == 2, ph == 1],
    ):
        return show(A - B < 0)


# ================================================================ 7. the open step (P2 core)


@theorem
def the_critical_speed_equality_is_the_open_p2_separation_core():
    """Rdot = v* is NOT shown impossible, and v* is NOT shown non-algebraic. The exact content:

    (a) The F1 table supplies Rdot exactly; Rdot^2 = rho = (Y.V)^2/(Y.Y) is rational, and the
        equality is equivalent to v*^2 = rho (the two theorems above). So the equality is a
        computable-real-vs-rational zero test, not a finite algebraic identity on the start.
    (b) On the section, membership of a rational state in Sigma = {Rdot = v*} is decidable iff a
        computable separation phi > 0 exists (Theorem L1 of c3-p2-s2-l1, join JL). A table
        decider of the equality would be a Turing machine deciding Sigma, hence would produce a
        separation, i.e. would settle the open P2 core. So the equality is not an F1 computation.
    (c) The lemma's clause 'v* is not algebraic' is NOT established: note 16 says only that it
        'need not be rational', and CORE-c3-p2 item 14 records that no finite ladder order shows
        non-algebraicity. Indeed by (a), a proof that v* were non-algebraic would REFUTE the
        equality. That premise is unproved, so the equality stays the open P2 core.
    (d) Whether Sigma meets the rational component of the section, at the first crossing or a
        later one, is open (CORE-c3-p2). The leaf does not close it. Named sorry."""
    return sorry(
        "The equality Rdot = v* is the open P2 separation core, not a closed step. It is not "
        "decidable from the F1 start table: the table gives Rdot exactly and Rdot^2 = rho is "
        "rational, but v* is a limit of the flow (note 16), so the equality is the single "
        "comparison v*^2 = rho of a computable real with a rational, and by Theorem L1 "
        "(c3-p2-s2-l1) that membership is decidable iff a computable separation exists. A "
        "table decider would produce such a separation, i.e. settle P2. Whether the equality "
        "holds from any rational start is open; whether v* is algebraic is open. This is the "
        "one step not shown, and it is not an F1 computation."
    )
