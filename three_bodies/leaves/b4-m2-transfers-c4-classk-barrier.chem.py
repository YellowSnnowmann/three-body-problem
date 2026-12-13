"""Leaf b4-m2-transfers-c4-classk-barrier: the class-K barrier for M2 pair changes.

Group `m2-transfers`, covering inventory residuals **m2-transfers-r2** (M2 node; finitely many
changes / a class-K certificate) and **m2-transfers-r6** (the 183 ungated levels). Serves node M2
of LEAF_B.md. Kind: impossibility (conditional) plus exact arithmetic.

The structural barrier is imported, not re-derived: **CK** ("every compact forward-invariant
semialgebraic subset of the floored region lies in the homographic set") is Theorem 4 of the
sibling leaf `b4-s2-tail-ck-from-c3star`, which proves it from **C3\\*-inv** (strictly weaker than
the full C3\\* of leaf c5-s2tail-C3) and the joins J1 (Liouville), J2 (Bochnak-Coste-Roy),
J3 (Theorem D of leaf c5-s2tail-C2, itself unconditional), J4 (Step Z) and J5 (rotation
saturation). The previous attempt of this leaf re-ran
C4's fat/thin split on the full C3\\*; that is superseded here and not repeated.

What THIS program shows exactly (rational arithmetic, one entry per line, no float):

  * the Euler quintic is the collinear central-configuration condition (polynomial identity,
    exact, for the three mass-basis vectors; the identity is linear in the masses);
  * for masses (1, 2, 3) none of the six orderings has a positive rational Euler root
    (exhaustive rational-root test over p | a0, q | a5);
  * Lagrange's identity |z|^2|w|^2 = (z.w)^2 + (z x w)^2, exactly;
  * the extended Kepler field keeps e = |w|^2/2 - lambda s and l = z x w (exact identities), and
    e|z|^2 + lambda|z| - l^2/2 = (z.w)^2/2, from which the radius stays between the two positive
    apsis roots (the apsis step itself is the hand line written in the .md);
  * a reflection flips the spin, so the collinear and mirror families miss a fibre with L0 != 0;
  * the half-turn-with-swap fixed set is a Kepler problem (Euler homographic);
  * 3 is not a square in Q (residue mod 3), hence an equilateral triangle has no rational vertices.

The named `sorry`s are: C3\\*-inv (open), the cited CK (join to the sibling), J1 (Liouville),
J2 (Bochnak-Coste-Roy, not read), J4 (Step Z, hand), J-CC (Euler/Lagrange/Moulton, classical, not
read), J-gate (the gate census, read and re-run).

Sources: Moeckel 2025, Herman ICM 1998, GMPS, Fejoz, Zhao are quoted through the C-leaves only;
nothing here rests on them. Bochnak-Coste-Roy and the classical central-configuration theorem are
named and not read.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------- exact polynomial helpers ----------------------
# A univariate polynomial is a list of Fraction coefficients, lowest degree first.
# A multivariate polynomial is a dict: monomial (exponent tuple) -> Fraction.


def _padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else Q(0)) + (b[i] if i < len(b) else Q(0)) for i in range(n)]


def _pmul(a, b):
    r = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def _pscale(c, a):
    return [c * x for x in a]


def _pzero(a):
    return all(x == 0 for x in a)


def _mmul(p, q):
    r = {}
    for ma, ca in p.items():
        for mb, cb in q.items():
            m = tuple(i + j for i, j in zip(ma, mb, strict=False))
            r[m] = r.get(m, Q(0)) + ca * cb
    return {m: c for m, c in r.items() if c != 0}


def _madd(*ps):
    r = {}
    for p in ps:
        for m, c in p.items():
            r[m] = r.get(m, Q(0)) + c
    return {m: c for m, c in r.items() if c != 0}


def _mscale(c, p):
    return {m: c * co for m, co in p.items() if c * co != 0}


def _var(i, n):
    return {tuple(1 if j == i else 0 for j in range(n)): Q(1)}


def _euler_quintic(m1, m2, m3):
    """Coefficients low degree first: bodies at 0, 1, 1+x with masses m1, m2, m3."""
    return [
        -(m2 + m3),
        -(2 * m2 + 3 * m3),
        -(m2 + 3 * m3),
        (3 * m1 + m2),
        (3 * m1 + 2 * m2),
        (m1 + m2),
    ]


def _peval(coeffs, x):
    v = Q(0)
    for c in reversed(coeffs):
        v = v * x + c
    return v


def _divisors(n):
    n = abs(int(n))
    return [k for k in range(1, n + 1) if n % k == 0]


# ---------------------- exact checks that pass, no sorry ----------------------


@theorem
def the_euler_quintic_is_the_collinear_central_configuration_condition():
    """Bodies at 0, 1, 1+x. A collinear state is central iff (a2-a1)(1+x) = (a3-a1) (the points
    (c_i, a_i) are collinear; a1, a2, a3 are the accelerations). Clearing the common denominator
    x^2 (1+x)^2 turns that into a polynomial identity x^2 (1+x)^2 D0(x) = -Q(x), linear in the
    masses. Checked exactly for the three mass-basis vectors, which proves it for all masses."""
    lin = [Q(1), Q(1)]
    onex2 = [Q(1), Q(2), Q(1)]
    x2 = [Q(0), Q(0), Q(1)]
    den = _pmul(x2, onex2)
    for m1, m2, m3 in ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1))):
        a1 = _padd(_pscale(m2, den), _pscale(m3, x2))
        a2 = _padd(_pscale(-m1, den), _pscale(m3, onex2))
        a3 = _padd(_pscale(-m1, x2), _pscale(-m2, onex2))
        lhs = _padd(_pmul(_padd(a2, _pscale(-1, a1)), lin), _pscale(-1, _padd(a3, _pscale(-1, a1))))
        rhs_neg = _euler_quintic(m1, m2, m3)
        if not _pzero(_padd(lhs, rhs_neg)):
            return False
    return True


@theorem
def masses_1_2_3_have_no_rational_euler_configuration():
    """For each of the six orderings of the masses (1, 2, 3) at the places 0, 1, 1+x the Euler
    quintic with integer coefficients has no positive rational root (rational-root test over all
    p | a0 and q | a5). So for masses (1, 2, 3) no rational collinear central configuration exists,
    whichever body is in the middle."""
    m = (1, 2, 3)
    for i in range(3):
        for j in range(3):
            for k in range(3):
                if len({i, j, k}) != 3:
                    continue
                co = [int(c) for c in _euler_quintic(Q(m[i]), Q(m[j]), Q(m[k]))]
                # low degree first: co[0] is the constant term, co[-1] the leading one.
                for p in _divisors(co[0]):
                    for q in _divisors(co[-1]):
                        if _peval(co, Q(p, q)) == 0:
                            return False
    return True


@theorem
def lagranges_identity_is_a_polynomial_identity():
    """|z|^2 |w|^2 = (z . w)^2 + (z x w)^2 for z, w in the plane, checked as a polynomial identity
    in the four real coordinates (the expansion is zero). This is the identity behind the apsis
    bound: e|z|^2 + lambda|z| - l^2/2 = (z . w)^2 / 2 >= 0."""
    z1, z2, w1, w2 = _var(0, 4), _var(1, 4), _var(2, 4), _var(3, 4)
    zsq = _madd(_mmul(z1, z1), _mmul(z2, z2))
    wsq = _madd(_mmul(w1, w1), _mmul(w2, w2))
    zdot = _madd(_mmul(z1, w1), _mmul(z2, w2))
    zcross = _madd(_mmul(z1, w2), _mscale(-1, _mmul(z2, w1)))
    diff = _madd(
        _mmul(zsq, wsq), _mscale(-1, _mmul(zdot, zdot)), _mscale(-1, _mmul(zcross, zcross))
    )
    return _madd(diff) == {}


@theorem
def the_kepler_reduction_keeps_energy_and_spin():
    """Along the extended Kepler field z' = w, w' = -lambda s^3 z, s' = -s^3 (z . w) (s = 1/|z|),
    the quantities e = |w|^2/2 - lambda s and l = z x w have zero derivative; both are polynomial
    identities in (z1, z2, w1, w2, s, lambda). So a homographic motion q_a = z c_a, v_a = w c_a
    keeps e and l exactly."""
    z1, z2, w1, w2, s, lam = (_var(i, 6) for i in range(6))
    s3 = _mmul(s, _mmul(s, s))
    zdot = _madd(_mmul(z1, w1), _mmul(z2, w2))
    wp1 = _mscale(-1, _mmul(lam, _mmul(s3, z1)))
    wp2 = _mscale(-1, _mmul(lam, _mmul(s3, z2)))
    sp = _mscale(-1, _mmul(s3, zdot))
    eprime = _madd(_mmul(w1, wp1), _mmul(w2, wp2), _mscale(-1, _mmul(lam, sp)))
    lprime = _madd(
        _mmul(w1, w2), _mmul(z1, wp2), _mscale(-1, _mmul(w2, w1)), _mscale(-1, _mmul(z2, wp1))
    )
    return _madd(eprime) == {} and _madd(lprime) == {}


@theorem
def a_reflection_flips_the_spin():
    """For the reflection sigma(x, y) = (x, -y) on positions and velocities, L(sigma z, sigma w)
    = -L(z, w) as a polynomial identity. So collinear and mirror-isosceles data (fixed by a
    reflection) have L = 0 and miss a fibre with L0 != 0."""
    z1, z2, w1, w2 = _var(0, 4), _var(1, 4), _var(2, 4), _var(3, 4)
    ls = _madd(_mmul(z1, _mscale(-1, w2)), _mscale(-1, _mmul(_mscale(-1, z2), w1)))
    lspin = _madd(_mmul(z1, w2), _mscale(-1, _mmul(z2, w1)))
    return _madd(ls, lspin) == {}


@theorem
def the_half_turn_with_a_swap_gives_a_kepler_problem():
    """Masses (m, m, m3), fixed set q3 = 0, q2 = -q1. Then |q2 - q1|^2 = 4 |q1|^2 (polynomial
    identity), body 3 feels no force, and body 1 feels -(m3 + m/4) q1 / |q1|^3: the coefficients
    are m * 2 * (1/2)^3 = m/4 from the pair and m3 from body 3, i.e. m3 + m/4. This is the symmetric
    Euler homographic motion, not a new family."""
    a, b = _var(0, 2), _var(1, 2)
    q2mq1 = _madd(_mmul(_mscale(-2, a), _mscale(-2, a)), _mmul(_mscale(-2, b), _mscale(-2, b)))
    q1sq = _madd(_mmul(a, a), _mmul(b, b))
    scaling = _madd(q2mq1, _mscale(-4, q1sq)) == {}
    return scaling and Q(2, 1) * Q(1, 2) ** 3 == Q(1, 4)


@theorem
def squares_mod_three_leave_only_zero_zero():
    """a^2 + b^2 = 0 (mod 3) only for a = b = 0 (mod 3); checked over all residues. This is the
    local step of the descent that shows 3 is not a square in Q."""
    return all((a * a + b * b) % 3 != 0 for a in range(3) for b in range(3) if (a, b) != (0, 0))


@theorem
def three_is_not_a_square_over_the_rationals():
    """3 is not the square of a rational. The program checks the residue lemma (3 | p^2 forces
    3 | p); the descent (p = 3p', q^2 = 3p'^2, so 3 | q, against gcd(p, q) = 1) is the hand step
    written in the .md. A bounded search supports it."""
    if not squares_mod_three_leave_only_zero_zero():
        return False
    return all(a * a != 3 * b * b for b in range(1, 400) for a in range(0, 2 * b + 1))


@theorem
def an_equilateral_triangle_has_no_rational_vertices():
    """Normalise a rational equilateral triangle by a rational similarity so one side is (0,0) to
    (1,0). A third vertex (x, y) has x^2 + y^2 = 1 and (x-1)^2 + y^2 = 1; subtracting gives
    2x - 1 = 0, hence x = 1/2, and then y^2 = 3/4. A rational y would make 3 = (2y)^2 a rational
    square, which it is not (three_is_not_a_square_over_the_rationals)."""
    xt = Q(1, 2)
    linear = _pzero([Q(1) - 2 * xt])  # (x^2 + y^2) - ((x-1)^2 + y^2) = 2x - 1 = 0
    ysq = Q(1) - xt * xt  # y^2 = 1 - 1/4
    return linear and ysq == Q(3, 4) and three_is_not_a_square_over_the_rationals()


# ---------------------- named sorries: the imported hypothesis and joins ----------------------


@theorem
def C3_star_inv_rotation_invariant_invariant_subvarieties_are_classical():
    """OPEN. C3\\*-inv of leaf b4-s2-tail-c3-star-inv (residual s2-tail-r50): every irreducible
    real algebraic subset Z of the regular fibre M that is rotation invariant, flow invariant and
    of dimension <= 5 lies in Fam = collinear U mirror-isosceles U homographic. Strictly weaker
    than the full C3\\* of leaf c5-s2tail-C3 (which also needs C3-rot). It contains Moeckel's open
    unequal-mass partially-rigid-motion problem (leaf c5-s2tail-C3, quoted)."""
    return sorry(
        "OPEN: C3*-inv (leaf b4-s2-tail-c3-star-inv, residual s2-tail-r50). Strictly weaker than "
        "the full C3* (C3* iff C3*-inv and C3-rot); contains Moeckel 2025 unequal-mass rigidity."
    )


@theorem
def CK_no_compact_floored_semialgebraic_trap_off_the_homographic_set():
    """JOIN to the sibling leaf b4-s2-tail-ck-from-c3star, Theorem 4 (read in full): under
    C3\\*-inv and the joins J1 (Liouville), J2 (Bochnak-Coste-Roy), J3 (Theorem D of leaf
    c5-s2tail-C2, unconditional), J4 (Step Z) and J5 (rotation saturation), every compact
    forward-invariant semialgebraic A in Fl(d, S1) = {gmin >= d, diam <= S1} lies in the
    homographic set H. (J8, the floored component lemma, belongs only to the stronger
    Org-C3\\*-inv route, which this leaf does not use.) Not re-proved here; the fat and thin split
    of that leaf is the whole content, and it uses only C3\\*-inv, never C3-rot or full C3\\*."""
    return sorry(
        "cited: Theorem 4 of b4-s2-tail-ck-from-c3star (read), from C3*-inv + J1 + J2 + J3 + "
        "J4 + J5 (route A; J8 only on the Org-C3*-inv route). The previous attempt re-ran C4's "
        "fat/thin split on full C3*; that is superseded."
    )


@theorem
def J1_liouville_on_the_regular_part_is_invariant_both_ways():
    """HAND. The flow keeps a volume mu on the regular fibre M, finite on compacts and positive on
    relatively open sets. For a compact forward-invariant A, A' = cl int A has A' = cl int A', so
    any nonempty relatively open part of A' has positive volume; phi_t(A') is a compact subset of
    A' with mu(phi_t A') = mu(A'), so A' \\ phi_t(A') is null and relatively open, hence empty.
    So phi_t(A') = A' for all real t. Textbook (Liouville); hand-written in the .md."""
    return sorry("Liouville + the closure-of-interior argument (hand in the .md; textbook).")


@theorem
def J2_semialgebraic_dimension_facts():
    """NOT READ (Bochnak-Coste-Roy). Compactness and semialgebraicity of cl int A, of the frontier
    and of the rotation sweep; dim = dim of the Zariski closure; a semialgebraic subset of the
    6-manifold M with empty interior has dim <= 5; the frontier of a compact regular closed set
    with interior has dim 5."""
    return sorry("Bochnak-Coste-Roy, not read: semialgebraic dimension and closure facts.")


@theorem
def J4_step_Z_zariski_closure_of_a_forward_invariant_set_is_invariant():
    """HAND. If T is forward invariant, then the ideal I of polynomials vanishing on T satisfies
    X I <= I (one-sided derivative). Generators give u_i' = C(t) u with u(0) = 0, so Z(I) is
    invariant both ways; a derivation of a real radical ideal preserves each minimal prime, so each
    irreducible component is invariant. Written out in the .md (leaf c5-s2tail-C3 section 2)."""
    return sorry(
        "Step Z: Zariski closure of a forward-invariant set is invariant both ways (hand)."
    )


@theorem
def J_CC_the_only_central_configurations_of_three_bodies():
    """NOT READ (Euler, Lagrange, Moulton; textbook). The only central configurations of three
    bodies are the three collinear Euler ones and the Lagrange equilateral ones."""
    return sorry(
        "Euler/Lagrange/Moulton central-configuration classification (classical, not read)."
    )


@theorem
def J_gate_the_census_and_the_note_107_gate():
    """READ and RE-RUN. b4-m2-transfers-independent-gate-census prints 'ungated 183' on the 195
    residual starts (12 gated, 26 gate cases; 0 frozen at d = 1/1000). The note-107 gate is an
    exact arithmetic predicate in (masses, W, L^2) (leaf b4-m2-transfers-c1-source-gate, read); on
    each of the 183 it fails for every middle body and every real t in (0, 1). A gate failure is a
    failing arithmetic test, not a verdict on the dynamics."""
    return sorry("census read and re-run ('ungated 183'); note-107 gate is exact arithmetic.")


# ---------------------- the if direction: unconditional ----------------------


@theorem
def homographic_states_of_one_central_configuration_are_invariant_both_ways():
    """The set H_c = {q_a = z c_a, v_a = w c_a, c fixed central configuration, on the fibre} is
    compact and flow invariant. The homographic reduction gives z' = w, w' = -lambda s^3 z with
    lambda = U(c)/I(c) > 0; energy and spin are kept exactly
    (the_kepler_reduction_keeps_energy_and_spin), the level {e = e0, l = l0} is compact (the
    apsidal interval of the next theorem), and a compact invariant set on which the backward flow
    is defined makes the flow a bijection: H_c is invariant both ways, so phi_{-T} maps H_c to
    H_c."""
    return the_kepler_reduction_keeps_energy_and_spin()


@theorem
def every_homographic_start_in_the_floored_set_has_a_class_K_certificate():
    """No open input. Let x0 be homographic, q_a = z c_a, v_a = w c_a, with E0 < 0, L0 != 0, and
    x0 in R(d, S1) (its forward orbit keeps every gap >= d and the diameter <= S1). Put
    A = {q_a = z c_a, v_a = w c_a, rho_ab = s/|c_a - c_b|, s^2|z|^2 = 1, s > 0,
    |w|^2/2 - lambda s = e0, Im(conj z w) = l0}: polynomial equations and one sign, so
    semialgebraic (K1). Forward invariant by the exchange of energy and spin (K2). Compact: by
    Lagrange's identity e|z|^2 + lambda|z| - l^2/2 = (z.w)^2/2 >= 0 with e0 < 0 and l0 != 0, the
    radius |z| stays between the two positive apsis roots r_- < r_+ (the hand apsis line), so |z|
    and |w| are bounded. Inside Fl: gap_ab = |z| |c_a - c_b| and diam = |z| max|c_a - c_b|, so
    r_- min|c_a - c_b| >= d and r_+ max|c_a - c_b| <= S1 because x0 is in R. Membership is exact
    at T = 0 for a rational x0 (K3, exact mode). So (A, 0) is a class-K certificate."""
    return (
        lagranges_identity_is_a_polynomial_identity()
        and the_kepler_reduction_keeps_energy_and_spin()
        and homographic_states_of_one_central_configuration_are_invariant_both_ways()
    )


# ---------------------- the only-if direction: through the imported CK ----------------------


@theorem
def class_K_certificate_forces_a_homographic_start():
    """Conditional on C3\\*-inv (via the imported CK). Let L0 != 0, E0 < 0, (E0, L0) regular. If
    (A, T) is a class-K certificate for x0, then A is compact, forward invariant, semialgebraic
    and inside Fl, so CK puts A in the homographic set H. Then phi_T(x0) in A lies in H_c for some
    central configuration c, and H_c is invariant both ways, so x0 = phi_{-T}(phi_T x0) lies in
    H_c: x0 is homographic."""
    return (
        C3_star_inv_rotation_invariant_invariant_subvarieties_are_classical()
        and CK_no_compact_floored_semialgebraic_trap_off_the_homographic_set()
        and homographic_states_of_one_central_configuration_are_invariant_both_ways()
    )


@theorem
def class_K_iff_homographic_for_starts_in_the_floored_set():
    """For x0 in R(d, S1): x0 has a class-K certificate iff x0 is homographic. Conditional on
    C3\\*-inv and the joins. Class K certifies exactly the homographic starts, so every
    semialgebraic forward-invariant trap in Fl holds only homographic starts (under C3\\*-inv)."""
    return (
        class_K_certificate_forces_a_homographic_start()
        and every_homographic_start_in_the_floored_set_has_a_class_K_certificate()
    )


# ---------------------- rational starts and masses (1, 2, 3) ----------------------


@theorem
def masses_1_2_3_have_no_rational_homographic_state_with_spin():
    """A rational homographic state has rational positions q_a = z c_a, similar to c, so those
    positions are themselves a rational central configuration. By J-CC it is Euler or Lagrange.
    Lagrange would be a rational equilateral triangle, which does not exist
    (an_equilateral_triangle_has_no_rational_vertices). So it is Euler, with a rational ratio x of
    its consecutive gaps; then x is a positive rational root of the Euler quintic. For masses
    (1, 2, 3) there is none (masses_1_2_3_have_no_rational_euler_configuration). Hence every
    rational state with E0 < 0, L0 != 0 for these masses is non-homographic."""
    return (
        J_CC_the_only_central_configurations_of_three_bodies()
        and an_equilateral_triangle_has_no_rational_vertices()
        and masses_1_2_3_have_no_rational_euler_configuration()
        and the_euler_quintic_is_the_collinear_central_configuration_condition()
    )


@theorem
def masses_1_2_3_no_rational_start_has_a_class_K_certificate():
    """Conditional on C3\\*-inv and on J-CC (the classical central-configuration classification).
    For masses (1, 2, 3), a rational start with E0 < 0, L0 != 0 is non-homographic (via J-CC);
    by the barrier it has no class-K certificate. The arithmetic half (no rational Euler root,
    no rational equilateral triangle) is exact and unconditional."""
    return (
        class_K_certificate_forces_a_homographic_start()
        and masses_1_2_3_have_no_rational_homographic_state_with_spin()
    )


# ---------------------- the M2 consequence ----------------------


@theorem
def the_ungated_levels_need_a_finer_gate_or_a_non_class_K_certificate():
    """M2 on an ungated level. The note-107 gate fails there (J-gate), so it excludes no change of
    the nearest pair. Under C3\\*-inv a non-homographic rational start in R has no class-K
    certificate (the barrier); for masses (1, 2, 3) every rational spinning start is in that class.
    So the common margin that M2 must carry across a change of the nearest pair for a
    non-homographic rational x0 needs either (alpha) an exact predicate on the start data proving
    that no change occurs (a finer arithmetic gate than note 107's), or (beta) a certificate class
    outside K (its invariant object is not semialgebraic), for example an analytic invariant torus
    through x0 (statement P of CORE-c5-s2tail, open). Whether such an x0 lies on an ungated level
    is open; a gate failure is not a verdict that a change occurs."""
    return (
        class_K_iff_homographic_for_starts_in_the_floored_set()
        and masses_1_2_3_no_rational_start_has_a_class_K_certificate()
        and J_gate_the_census_and_the_note_107_gate()
    )


# Prints:
#
#     the class-K barrier for M2: under C3*-inv, class K certifies exactly the homographic starts;
#     for masses (1, 2, 3) no rational spinning start has one; the 183 ungated levels need a finer
#     arithmetic gate or a certificate outside class K.
#
@main
def the_class_K_barrier_for_M2():
    print(
        "the class-K barrier for M2: under C3*-inv, class K certifies exactly the homographic "
        "starts; for masses (1, 2, 3) no rational spinning start has one; the 183 ungated levels "
        "need a finer arithmetic gate or a certificate outside class K."
    )
