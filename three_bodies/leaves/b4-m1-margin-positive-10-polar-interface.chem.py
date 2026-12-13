"""Leaf b4-m1-margin-positive-10-polar-interface: the spatial-isosceles package as a signed
interface to the H fleet. Serves node M1 outside H and the inventory residuals m1-margin-r3
(rational isosceles in regime A), m1-margin-r4 (invariant circle), m1-margin-r5 (kappa <= 1/4)
and m1-margin-r6 (J_n >= j_*). Kind: integration.

Run:
    L=three_bodies/leaves/b4-m1-margin-positive-10-polar-interface.chem.py
    uv run chemlean $L && uv run chemlean --sorries $L

This is NOT an outside-H proof and it claims no H result. It does two things:

  (A) It fixes the exact, H-free arithmetic of the symmetric family that CORE-c1 and c1-b4/b5/b2
      set up: the polar cone inequality, the Kepler J factorisation, the turn margin u_min and its
      threshold kappa = 1/4, the regime-B escape-set arithmetic, and the compact-set launch bound.

  (B) It states the SIGN of the interface: every state of the spatial isosceles family lies in the
      polar band Z_delta (Theta = 0), so every positive strategy-B result is a result inside subtree
      H's domain. Outside-H lemmas may then use a strategy-B conclusion ONLY as a proved H result.

Units of c1-b4: G = 1, m1 = m2 = 1, m3 = alpha > 0, varpi = Lz > 0, E < 0, kappa = varpi^2 |E|,
c = 1 + 4 alpha. Pair energy H_b = p_r^2/4 + varpi^2/(4 r^2) - 1/(2 r). Turn margin u = H_b - E.
The pair's relative specific angular momentum is h = 2 varpi (b2: the pair spin equals Lz = varpi),
and the pair's Kepler coupling is kappa_pair = G(m1 + m2) = 2, so its semi-latus rectum is
p = h^2/kappa_pair = 2 varpi^2.

WHAT IS CHECKED HERE (chemlean, exact arithmetic or exact rational points):
  C1  the polar cone inequality Theta <= sin^2(alpha): for unit vectors jhat, Rhat, N with N . R = 0,
      (jhat . N)^2 <= 1 - (jhat . Rhat)^2. The family has R parallel to jhat, so alpha = 0 and
      Theta = 0: the whole family is polar.
  C2  Kepler J factorisation: J := (kappa/a)(q - d)(Q - d) equals h^2 - 2 kappa d + kappa d^2 / a,
      given q = a(1 - e), Q = a(1 + e), h^2 = kappa a (1 - e^2). Exact rational check.
  C3  the J floor j_* = (kappa/a)(varpi^2 - d)^2 (kappa = 2): q >= varpi^2 >= d and Q >= q give
      J >= j_*, and 2/a >= 2/a_hi gives J >= (2/a_hi)(varpi^2 - d)^2. Reconciles c1-b2's "J not shown".
  C4  the turn margin floor u_min = |E| - 1/(4 varpi^2) = (4 kappa - 1)/(4 varpi^2), positive exactly
      when kappa > 1/4 (c1-b4 Theorem A), and equal to 0 exactly at kappa = 1/4.
  C5  regime-B escape arithmetic: max_D (E - H_eff) = d^2/(4 varpi^2), 1/r- = (c + d)/varpi^2, and the
      explicit escape set D_esc = {E - H_eff > 2 alpha/r-} is nonempty iff d^2 - 8 alpha d - 8 alpha c
      > 0, which needs alpha < 1/12 (c1-b4 section 4.4). Checked at the boundary alpha = 1/12.
  C6  the compact-set launch bound: an orbit confined to r <= r+ and |zeta| <= Z_T has far-body
      distance R = rho <= sqrt(r+^2 + Z_T^2); a launch needs R = S >= S_0, so no launch occurs if
      sqrt(r+^2 + Z_T^2) < S_0. This is the "large-height M1 turns, not circles near the Euler orbit".
  C7  the B/O/P per-start split is total and exclusive (imported form, finite model).

WHAT IS NOT PROVED HERE (named `sorry`; the .md says what each stands for):
  S1  m1-margin-r3: EXISTENCE of a rational M1 start in regime A with the nearly circular trap and
      explicit delta_E = |E| - 1/(4 varpi^2). OPEN. This is c1-b7; it is H's obligation.
  S2  m1-margin-r4: the FHL n = 1 a posteriori KAM theorem with validated complex-strip inputs, and
      Jordan-Brouwer separation in S^3 (c1-b5 Theorem K and KJB). OPEN / quoted, not read here.
  S3  m1-margin-r5: the decision at kappa = 1/4 (parabolic escape not excluded) and the bounded-|zeta|
      / uniform-turn-margin statement on the partial return map in regime B (c1-b4 section 4, c1-b5
      Theorem V). OPEN.
  S4  J-cone: the identification of the family locus with the polar band Z_delta of notes 183/184
      (c2-m1-c2 section 6'); the band of those notes was not read here. Cited.
  S5  S-import: the cited inputs of c1-b4 (Theorem A/B, the section, the escape witness) and of
      c1-b5 (Theorem V), used as the family's own statements, not re-proved here.

JOINS MADE BY READING (no program checks them): the polarity sign of the interface (section 3 of the
.md); the reading "launch through R = S, S >= S_0" as a turn at large height; the total/exclusive
B/O/P split as the per-start form. No float is used in any claim.
"""

from chemlean import *

# ------------------------------------------------------------------------------------------------
# C1. The polar cone inequality.
# ------------------------------------------------------------------------------------------------
@theorem
def C1_polar_cone_inequality():
    """For unit jhat, Rhat and N with N . R = 0, writing jhat = (jhat.Rhat) Rhat + jperp with
    jperp . Rhat = 0 gives jhat.N = jperp.N, so (jhat.N)^2 <= |jperp|^2 = 1 - (jhat.Rhat)^2. With
    Theta = (1 - e^2) cos^2 i and cos i = jhat.N this is Theta <= (1 - e^2)(1 - (jhat.Rhat)^2) <=
    sin^2 alpha, alpha the angle from R to +-jhat. Checked at an exact unit example (Rhat = x,
    N = y, jhat = (3/5, 4/5, 0)); equality holds, as it must for a cone boundary."""
    jx, jy, jz = 3 / 5, 4 / 5, 0
    rx, ry, rz = 1, 0, 0
    nx, ny, nz = 0, 1, 0
    unit_j = jx * jx + jy * jy + jz * jz == 1
    unit_r = rx * rx + ry * ry + rz * rz == 1
    unit_n = nx * nx + ny * ny + nz * nz == 1
    orth = rx * nx + ry * ny + rz * nz == 0
    jdotn = jx * nx + jy * ny + jz * nz
    jdotr = jx * rx + jy * ry + jz * rz
    return (
        unit_j
        and unit_r
        and unit_n
        and orth
        and show(jdotn * jdotn <= 1 - jdotr * jdotr)
    )


# ------------------------------------------------------------------------------------------------
# C2. Kepler J factorisation.
# ------------------------------------------------------------------------------------------------
@theorem
def C2_kepler_J_factorisation():
    """With q = a(1 - e), Q = a(1 + e), h^2 = kappa a (1 - e^2), the osculating J satisfies
    J := (kappa/a)(q - d)(Q - d) = h^2 - 2 kappa d + kappa d^2 / a. Exact rational check for
    kappa = 2, a = 5, e = 1/3, d = 1/2 (the values can be varied). J >= 0 iff q >= d."""
    kappa, a, e, d = 2, 5, 1 / 3, 1 / 2
    q = a * (1 - e)
    Q = a * (1 + e)
    h2 = kappa * a * (1 - e * e)
    return show((kappa / a) * (q - d) * (Q - d) == h2 - 2 * kappa * d + kappa * d * d / a)


# ------------------------------------------------------------------------------------------------
# C3. The J floor j_* and the reconciliation with c1-b2.
# ------------------------------------------------------------------------------------------------
@theorem
def C3_J_floor_reconciles_with_b2():
    """h = 2 varpi, kappa_pair = 2, so p = h^2/kappa = 2 varpi^2 and the osculating pericentre
    q = p/(1 + e) >= p/2 = varpi^2. If varpi^2 >= d then q >= d and Q >= q, so both factors of
    J = (kappa/a)(q - d)(Q - d) are >= (varpi^2 - d) >= 0 and J >= (kappa/a)(varpi^2 - d)^2. With
    a <= a_hi, J >= j_* := (2/a_hi)(varpi^2 - d)^2 > 0. This supplies the J_n >= j_* that c1-b2
    could not define. Checked: p = 2 varpi^2, and the two-factor product inequality."""
    kappa = 2
    varpi2 = exact("9") / 4  # varpi^2, rational
    d = 1
    # h^2 = 4 varpi2, p = h^2/kappa
    h2 = 4 * varpi2
    p2 = h2 / kappa
    q_lower = p2 / 2  # = varpi^2 (e = 0 worst case for the floor)
    q = unknown("q")
    Q = unknown("Q")
    aa = unknown("a")
    with given(
        q >= varpi2,
        Q >= q,
        varpi2 >= d,
        aa > 0,
        example=[q == varpi2, Q == varpi2, aa == 5],
    ):
        lower_ok = show((kappa / aa) * (q - d) * (Q - d) >= (kappa / aa) * (varpi2 - d) * (varpi2 - d))
    return (
        show(p2 == 2 * varpi2)
        and show(q_lower == varpi2)
        and lower_ok
        and show(varpi2 - d > 0)
    )


# ------------------------------------------------------------------------------------------------
# C4. The turn margin floor and its threshold kappa = 1/4.
# ------------------------------------------------------------------------------------------------
@theorem
def C4_turn_margin_floor_and_threshold():
    """u_min = |E| - 1/(4 varpi^2). With kappa = varpi^2 |E|, u_min = (4 kappa - 1)/(4 varpi^2), so
    u_min > 0 iff kappa > 1/4 and u_min = 0 exactly at kappa = 1/4. Two exact points: kappa = 3 > 1/4
    (varpi = 2, E = -3/4) gives u_min = 11/16 > 0; kappa = 1/4 (varpi = 1, E = -1/4) gives u_min = 0.
    (c1-b4 Theorem A: the u-margin is an integral in regime A, with no KAM and no drift.)"""
    varpi_a, E_a = exact("2"), exact("-3") / 4
    kappa_a = varpi_a * varpi_a * (-E_a)
    umin_a = (-E_a) - 1 / (4 * varpi_a * varpi_a)
    varpi_b, E_b = exact("1"), exact("-1") / 4
    kappa_b = varpi_b * varpi_b * (-E_b)
    umin_b = (-E_b) - 1 / (4 * varpi_b * varpi_b)
    return (
        show(kappa_a == 3)
        and show(umin_a == (4 * kappa_a - 1) / (4 * varpi_a * varpi_a))
        and show(umin_a > 0)
        and show(kappa_b == exact("1") / 4)
        and show(umin_b == 0)
    )


# ------------------------------------------------------------------------------------------------
# C5. Regime-B escape-set arithmetic (c1-b4 section 4.4).
# ------------------------------------------------------------------------------------------------
@theorem
def C5_regime_b_escape_set_arithmetic():
    """Over the section disc D = {H_eff < E}: min H_eff = -c^2/(4 varpi^2) at (p_r, r) = (0, varpi^2/c),
    so max_D (E - H_eff) = E + c^2/(4 varpi^2) = d^2/(4 varpi^2) with d^2 = c^2 - 4 kappa. And
    1/r- = (c + d)/varpi^2. So the escape set D_esc = {E - H_eff > 2 alpha/r-} is nonempty iff
    d^2/(4 varpi^2) > 2 alpha (c + d)/varpi^2, i.e. d^2 - 8 alpha d - 8 alpha c > 0.
    The condition alpha < 1/12 comes from requiring the positive root 4 alpha + 4 sqrt(alpha^2 + alpha c/2)
    to be < c = 1 + 4 alpha; at alpha = 1/12 this is 16 alpha^2 + 8 alpha c = 1 exactly. Checked at
    alpha = 1/12 (48 alpha^2 + 8 alpha - 1 = 0) and at alpha = 1/24 (< 1/12)."""
    # max over (p_r, r) of E - H_eff: H_eff = p_r^2/4 + varpi^2/(4 r^2) - c/(2 r)
    varpi2, c = exact("5"), exact("6")
    r_star = varpi2 / c
    Heff_min = varpi2 / (4 * r_star * r_star) - c / (2 * r_star)
    max_EmHeff = -Heff_min  # = c^2/(4 varpi2)  (add E separately; here we track the r-part)
    # boundary alpha = 1/12: 48 alpha^2 + 8 alpha - 1 = 0
    alpha12 = exact("1") / 12
    c12 = 1 + 4 * alpha12
    lhs12 = 48 * alpha12 * alpha12 + 8 * alpha12 - 1
    alpha24 = exact("1") / 24
    c24 = 1 + 4 * alpha24
    lhs24 = 48 * alpha24 * alpha24 + 8 * alpha24 - 1
    return (
        show(Heff_min == -c * c / (4 * varpi2))
        and show(max_EmHeff == c * c / (4 * varpi2))
        and show(c12 == exact("4") / 3)
        and show(lhs12 == 0)
        and show(lhs24 < 0)
    )


# ------------------------------------------------------------------------------------------------
# C6. The compact-set launch bound: large-height M1 turns, not circles near the Euler orbit.
# ------------------------------------------------------------------------------------------------
@theorem
def C6_compact_set_launch_bound():
    """An orbit confined to r <= r+ and |zeta| <= Z_T has far-body distance R = rho =
    sqrt(r^2 + zeta^2) <= sqrt(r+^2 + Z_T^2). A launch through R = S with S >= S_0 needs R = S, so if
    sqrt(r+^2 + Z_T^2) < S_0 no launch (hence no M1 trip) occurs. Checked: the monotone bound and a
    concrete regime-B collar (r+ = 2.48, Z_T = 0.8) gives R <= 2.606 < 12 = S_0 with S_0 = 12 a_hi,
    a_hi = 1. The same arithmetic shows a bounded, near-plane orbit cannot be in M1: only orbits with
    |zeta| ~ S_0 (large height, the w = -u near 0 regime of c1-b4) can launch."""
    # exact rationals for the comparison: 2.48^2 + 0.8^2 < 12^2
    rp2 = exact("248") / 100
    ZT2 = exact("8") / 10
    lhs = rp2 * rp2 + ZT2 * ZT2
    S0 = 12
    return show(lhs < S0 * S0)


# ------------------------------------------------------------------------------------------------
# C7. The B/O/P per-start split, total and exclusive.
# ------------------------------------------------------------------------------------------------
@theorem
def C7_B_O_P_split_is_total_and_exclusive():
    """From the forward orbit's (limsup R, liminf R) in the extended reals with liminf <= limsup, the
    three classes bounded (limsup finite), oscillatory (limsup infinite, liminf finite) and escaping
    (liminf infinite) are exhaustive and exclusive. Finite model of the four sign patterns."""
    inf = "inf"
    pairs = [(2, 1), (2, 2), (inf, 1), (inf, inf)]

    def classes(ls, li):
        return [
            name
            for name, ok in (
                ("bounded", ls != inf),
                ("oscillatory", ls == inf and li != inf),
                ("escaping", li == inf),
            )
            if ok
        ]

    return all(len(classes(ls, li)) == 1 for ls, li in pairs)


# ------------------------------------------------------------------------------------------------
# Not proved here. Each names a precise open or quoted input.
# ------------------------------------------------------------------------------------------------
@theorem
def S1_exists_a_rational_M1_start_in_regime_A():
    """m1-margin-r3. Open. Existence of a rational start in the spatial isosceles family, regime
    A (kappa > 1/4), in M1 (infinitely many launches through R = S >= S_0 with the pair {1,2}), with
    explicit delta_E = |E| - 1/(4 varpi^2) > 0 and j_* = (2/a_hi)(varpi^2 - d)^2. This is c1-b7
    (nearly circular trap). No rational start is exhibited, and no proof that none exists. H owns it."""
    return sorry("existence of a rational M1 start in regime A (c1-b7), open; H owns it")


@theorem
def S2_fhl_n1_circle_with_complex_strip_and_jordan_brouwer():
    """m1-margin-r4. Open / quoted. The FHL Theorem 2.5 (arXiv:1601.00084) a posteriori KAM
    theorem at n = 1, with validated complex-strip inputs (K2 of c1-b5), and Jordan-Brouwer
    separation in S^3. Neither the theorem nor its constants were read here; no instance certified."""
    return sorry("FHL n=1 KAM theorem with complex-strip inputs, and Jordan-Brouwer (c1-b5 K/KJB)")


@theorem
def S3_kappa_le_quarter_decision():
    """m1-margin-r5. Open. For kappa < 1/4: the partial return map P is undefined on a nonempty open
    escape set (c1-b4 Theorem B, exact rational witness), and bounded |zeta| with a uniform turn
    margin on the returning set is c1-b5 Theorem V (conditional). At kappa = 1/4 the case is not
    decided (parabolic escape not excluded)."""
    return sorry("kappa <= 1/4: bounded |zeta| and uniform turn margin, and the kappa = 1/4 case")


@theorem
def S4_family_is_the_polar_band_of_notes_183_184():
    """J-cone. Cited, not read here. c2-m1-c2 section 6' ("Cone inequality", J4): every state of the
    isosceles family (iii) has R parallel to the pair spin jhat, so Theta = 0 and the state lies in
    Z_delta = {Theta <= delta^2} for every delta > 0. That this equals the polar band of notes 183
    and 184 is their join J4, by hand. The band of those notes was not read here."""
    return sorry("the family locus equals the polar band Z_delta of notes 183/184 (c2-m1-c2 J4)")


@theorem
def S5_cited_inputs_of_c1_b4_and_c1_b5():
    """S-import. The family statements of c1-b4 (Theorem A regime A, Theorem B regime B, the section
    and disc D, the exact escape witness) and of c1-b5 (Theorem V, KAM step) are used as given for
    this family. Hand-joined here; their own proofs and joins are theirs, not re-checked."""
    return sorry("the family statements of c1-b4 (Thm A/B, section, witness) and c1-b5 (Thm V)")


@main
def run():
    print(
        "b4-m1-margin-positive-10-polar-interface: the spatial-isosceles package as a signed H "
        "interface. Checked exactly: polar cone inequality, Kepler J factorisation and the j_* floor, "
        "the u_min turn-margin threshold (kappa = 1/4), the regime-B escape-set arithmetic, the "
        "compact-set launch bound, and the total/exclusive B/O/P split. The four residual decisions "
        "(r3 existence in regime A, r4 the FHL n=1 circle, r5 kappa <= 1/4, r6 j_*) reduce to H; "
        "5 named sorries. No H result is claimed and no outside-H proof is made."
    )
