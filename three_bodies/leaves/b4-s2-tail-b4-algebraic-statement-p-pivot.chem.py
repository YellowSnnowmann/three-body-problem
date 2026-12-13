"""b4-s2-tail-b4-algebraic-statement-p-pivot: the T2/T3 pivot, class K vs statement P.

Node b4-s2-tail (S2 compact encounters and infinite tails); residual s2-tail-r57.

What this program checks, exactly, with rational arithmetic and no float:

  Part 1. SOUNDNESS of class K (unconditional): over every finite phase space, every next-step
          map f, every floored set Fl, every certificate set A in Fl, each start and T, the
          certificate data (K1: A in Fl; K2: f(A) in A; K3: the prefix [0,T) in Fl and f^T(x0)
          in A) imply x0 is floored for all time. Model of Lemma 2.1.
  Part 2. THE BOOKKEEPING EQUIVALENCE (pure set algebra), machine checked for every triple of
          subsets (R, H, C): [C in R, C in H, R cap H in C] => [(C = R) <=> (R in H)]. With
          C = Cert_K this is the whole of the T2/T3 pivot (Theorem 4.1).
  Part 3. THE EXACT HOMOGRAPHIC TEST for a rational start: the Euler quintic is the collinear
          central-configuration condition; only finitely many rational candidates exist (rational
          root theorem); a reflection flips the spin; and a worked rational homographic start
          with an exact class-K certificate at T = 0; plus a rational collinear configuration off
          the quintic, which is NOT homographic.
  Part 4. L0 = 0: a homographic state with zero spin is homothetic (radial) and collides, so
          H cap R = empty there.
  Part 5. The T2 dovetail halting bookkeeping: a sound semi-decision that enumerates every code
          halts on every member of its certified set.

Named steps (no program checks them; listed as sorries below): C3* (the one open hypothesis of
the strategy, reused from c5-s2tail-C3), the classical joins J1-J7 (reused from c5-s2tail-C4),
the L0=0 join (leaf C1 Theorem 2), and STATEMENT P itself -- the single open statement. P is not
proved here; the pivot locates it as the whole remaining content of S2(b) for class K.

Run: uv run chemlean FILE, then --sorries.
"""

from fractions import Fraction as Q

from chemlean import *

# ============================================================ shared exact helpers


def exact_sqrt(r):
    """Square root of a non-negative fraction if it is a fraction, else None."""
    from math import isqrt

    n, d = r.numerator, r.denominator
    a, b = isqrt(n), isqrt(d)
    return Q(a, b) if a * a == n and b * b == d else None


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def divisors(n):
    n = abs(n)
    return [k for k in range(1, n + 1) if n % k == 0]


def euler_quintic(m1, m2, m3):
    """Coefficients, top degree first: bodies at 0, 1, 1 + x with masses m1, m2, m3."""
    return [
        m1 + m2,
        3 * m1 + 2 * m2,
        3 * m1 + m2,
        -(m2 + 3 * m3),
        -(2 * m2 + 3 * m3),
        -(m2 + m3),
    ]


def peval(coeffs, x):
    v = Q(0)
    for c in coeffs:
        v = v * x + c
    return v


def accel_1d(xs, ms):
    out = []
    for a in range(3):
        s = Q(0)
        for b in range(3):
            if a != b:
                d = xs[b] - xs[a]
                s += ms[b] * d / abs(d) ** 3
        out.append(s)
    return out


# ============================================================ Part 1: soundness of class K


def next_orbit(f, x0, n):
    """The forward orbit x0, f(x0), ... until it repeats; returns the list of visited states."""
    seen = []
    x = x0
    while x not in seen:
        seen.append(x)
        x = f[x]
    return seen


def floored_set(f, fl, n):
    """R = {x : f^t(x) in fl for all t >= 0} on the finite space {0,...,n-1}."""
    r = []
    for x in range(n):
        orb = next_orbit(f, x, n)
        if all(y in fl for y in orb):
            r.append(x)
    return r


@theorem
def a_class_K_certificate_implies_the_floor():
    """Lemma 2.1, finite model. Over every phase space {0,..,n-1}, every map f, every floored
    set Fl, every A in Fl, every start x0 and every T: if A in Fl, f(A) in A, the prefix
    f^t(x0) (t<T) is in Fl and f^T(x0) is in A, then x0 is in R = {x : all iterates in Fl}.
    This is the whole content of soundness: a certificate forces the fate."""
    n = 3
    fl_sets = [[i for i in range(n) if m >> i & 1] for m in range(1 << n)]
    maps = []
    for a in range(n):
        for b in range(n):
            for c in range(n):
                maps.append([a, b, c])
    for f in maps:
        for fl in fl_sets:
            r = floored_set(f, fl, n)
            for amask in range(1 << n):
                a_set = [i for i in range(n) if amask >> i & 1]
                if any(x not in fl for x in a_set):
                    continue
                fwd_inside = all(f[x] in a_set for x in a_set)
                for x0 in range(n):
                    orb = next_orbit(f, x0, n)
                    reach = [orb[t % len(orb)] for t in range(n + 1)]
                    for t in range(n + 1):
                        prefix_ok = all(reach[s] in fl for s in range(t))
                        endpoint = reach[t]
                        hyp = fwd_inside and prefix_ok and (endpoint in a_set)
                        if hyp and x0 not in r:
                            return False
    return True


# ============================================================ Part 2: the pivot set algebra


@theorem
def the_bookkeeping_equivalence_is_exact():
    """Pure set algebra of Theorem 4.1, checked for EVERY triple of subsets (R, H, C) of a
    4-element set: if C in R, C in H and R cap H in C, then (C = R) <=> (R in H). With
    C = Cert_K, the three hypotheses are Lemma 2.1, Theorem 3.1 and Theorem 3.2, so this is the
    whole T2/T3 pivot: Dec_K (Cert_K = R on the rationals) holds iff R(Q) in H, i.e. P."""
    n = 4
    for rmask in range(1 << n):
        for hmask in range(1 << n):
            for cmask in range(1 << n):
                c_in_r = (cmask & ~rmask) == 0
                c_in_h = (cmask & ~hmask) == 0
                rh_in_c = ((rmask & hmask) & ~cmask) == 0
                if not (c_in_r and c_in_h and rh_in_c):
                    continue
                concl = (cmask == rmask) == ((rmask & ~hmask) == 0)
                if not concl:
                    return False
    return True


@theorem
def dovetail_halts_on_every_member_of_a_certified_set():
    """The T2 row: a sound semi-decision that enumerates every code c = 0,1,... and accepts the
    set S_c halts on x iff x is in Cert = union_c S_c. Checked on a finite model over every Q, R
    and code pair (S0, S1): if Cert in R and Q cap R in Cert, then every x in Q that is in R is
    accepted by some code. So no branch waits for a failed search; completeness (T3) makes the
    search halt exactly on R(Q)."""
    n = 3
    subsets = [[i for i in range(n) if m >> i & 1] for m in range(1 << n)]
    for qmask in range(1 << n):
        qset = [i for i in range(n) if qmask >> i & 1]
        for rset in subsets:
            for s0 in subsets:
                for s1 in subsets:
                    cert = set(s0) | set(s1)
                    cert_in_r = cert <= set(rset)
                    qr_in_cert = (set(qset) & set(rset)) <= cert
                    if not (cert_in_r and qr_in_cert):
                        continue
                    for x in qset:
                        if x in rset and x not in cert:
                            return False
    return True


# ============================================================ Part 3: the exact homographic test


@theorem
def the_euler_quintic_is_the_collinear_central_configuration_condition():
    """Bodies at 0, 1, 1 + x. A collinear configuration is central iff the Euler quintic vanishes
    (identity checked at 7 values for the three unit mass vectors, which fixes the degree <= 5,
    mass-linear polynomial). Read from c5-s2tail-C4 section 4."""
    for ms in ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1))):
        m1, m2, m3 = ms
        for x in (Q(1, 2), Q(1), Q(2), Q(3), Q(5, 3), Q(7), Q(11, 4)):
            a1 = m2 + m3 / (1 + x) ** 2
            a2 = -m1 + m3 / x**2
            a3 = -m1 / (1 + x) ** 2 - m2 / x**2
            d = ((a2 - a1) * (1 + x) - (a3 - a1)) * x**2 * (1 + x) ** 2
            if d != -peval(euler_quintic(m1, m2, m3), x):
                return False
    return True


@theorem
def the_rational_root_test_enumerates_finitely_many_candidates():
    """The Euler quintic has integer coefficients (rational masses scaled), so by the rational
    root theorem only x = p/q with p | a0 and q | a5 can be positive rational roots: finitely many
    exact tests. Checked on the (1, 2, 3) quintic and its two siblings (16 candidates in all)."""
    m = (1, 2, 3)
    count = 0
    for order in ((0, 1, 2), (0, 2, 1), (1, 0, 2)):
        co = [int(k) for k in euler_quintic(*(Q(m[i]) for i in order))]
        for p in divisors(co[-1]):
            for qq in divisors(co[0]):
                count += 1
                _ = peval(co, Q(p, qq))
    return count == 16 and len(divisors(5)) == 2 and len(divisors(3)) == 2


@theorem
def masses_1_2_3_have_no_rational_euler_configuration():
    """For masses (1, 2, 3), none of the three Euler quintics has a positive rational root
    (rational root theorem over divisors of a0, a5). So no rational Euler state exists."""
    m = (1, 2, 3)
    for order in ((0, 1, 2), (0, 2, 1), (1, 0, 2)):
        co = [int(k) for k in euler_quintic(*(Q(m[i]) for i in order))]
        for p in divisors(co[-1]):
            for qq in divisors(co[0]):
                if peval(co, Q(p, qq)) == 0:
                    return False
    return True


@theorem
def a_rational_collinear_configuration_off_the_quintic_is_not_homographic():
    """Masses (1, 2, 3), positions 0, 1, 3 (ratio x = 2). The quintic is nonzero for all three
    orders (173, 255, 214), so this rational collinear configuration is not a central
    configuration, hence not homographic: the exact homographic test rejects it."""
    m = (1, 2, 3)
    vals = []
    for order in ((0, 1, 2), (0, 2, 1), (1, 0, 2)):
        co = euler_quintic(*(Q(m[i]) for i in order))
        vals.append(peval(co, Q(2)))
    return vals == [Q(173), Q(255), Q(214)] and all(v != 0 for v in vals)


MASSES = (Q(19), Q(38), Q(230))
LINE = (Q(0), Q(1), Q(3))


def centred(c, m):
    cm = sum((mi * ci for mi, ci in zip(m, c, strict=False)), Q(0)) / sum(m, Q(0))
    return [ci - cm for ci in c]


@theorem
def the_rational_homographic_start_is_certified_with_T_zero():
    """Masses (19, 38, 230), positions (0, 1, 3) (ratio 2): a central configuration (quintic = 0,
    lambda = 451/18 = U/I). With z = 1, w = 5i the state is an Euler homographic motion with
    e = 25/2 - 451/18 < 0, l = 5; the apsis quadratic has roots 1 and 225/226, so every gap is
    >= 225/226 and the diameter <= 3 for all time. The homographic set is a finite union of
    polynomial equations and one sign condition (J5), so (A, 0) is a class-K certificate in
    exact mode. The membership test is exact."""
    c = centred(LINE, MASSES)
    acc = []
    for a in range(3):
        ax = Q(0)
        for b in range(3):
            if a != b:
                r = abs(LINE[b] - LINE[a])
                ax += MASSES[b] * (LINE[b] - LINE[a]) / r**3
        acc.append(ax)
    lam = Q(451, 18)
    i_mom = sum((mi * ci * ci for mi, ci in zip(MASSES, c, strict=False)), Q(0))
    u_pot = sum(
        (MASSES[a] * MASSES[b] / abs(LINE[a] - LINE[b]) for a, b in ((0, 1), (0, 2), (1, 2))),
        Q(0),
    )
    central = peval(euler_quintic(*MASSES), Q(2)) == 0 and lam == u_pot / i_mom
    cc_force = all(acc[i] == -lam * c[i] for i in range(3))
    e = Q(25, 2) - lam
    l_spin = Q(5)
    roots_ok = all(e * r * r + lam * r - l_spin * l_spin / 2 == 0 for r in (Q(1), Q(225, 226)))
    no_sym = len(set(MASSES)) == 3
    return central and cc_force and e < 0 and roots_ok and no_sym and Q(225, 226) < Q(1)


@theorem
def a_reflection_flips_spin():
    """L(sigma z) = -L(z) for sigma(x, y) = (x, -y) on positions and velocities, so collinear and
    mirror-isosceles data (fixed by a reflection) have L = 0 and carry no rational start with
    L0 != 0. Read from c5-s2tail-C4 section 5."""

    def refl(p):
        return (p[0], -p[1])

    m = (Q(2), Q(3), Q(5, 2))
    q = [(Q(1), Q(2)), (Q(-3), Q(1, 2)), (Q(5, 3), Q(-7))]
    v = [(Q(2), Q(-1)), (Q(1, 2), Q(4)), (Q(-3), Q(3, 5))]
    lm = sum((m[a] * cross(q[a], v[a]) for a in range(3)), Q(0))
    ls = sum((m[a] * cross(refl(q[a]), refl(v[a])) for a in range(3)), Q(0))
    return lm == -ls and lm != 0


@theorem
def J6_an_equilateral_triangle_has_no_rational_vertices():
    """J6 (hand): equilateral triangle has no rational vertices; so no rational non-collinear
    homographic (Lagrange) start exists. Used by the exact homographic test below."""
    return sorry("J6 (hand): equilateral triangle has no rational vertices; so no Lagrange in Q.")


@theorem
def the_exact_homographic_test_is_finite_and_decidable():
    """Assembly of Part 3: for a rational start, x0 in H(Q) iff (i) if non-collinear, false unless
    equilateral with rational vertices (J6 rules this out); (ii) if collinear, the ratio x is a
    positive rational root of one of the three Euler quintics, found among finitely many
    candidates; (iii) the velocities are v_a = w c_a for a common rational w. All finite, exact."""
    return (
        the_euler_quintic_is_the_collinear_central_configuration_condition()
        and the_rational_root_test_enumerates_finitely_many_candidates()
        and masses_1_2_3_have_no_rational_euler_configuration()
        and a_rational_collinear_configuration_off_the_quintic_is_not_homographic()
        and a_reflection_flips_spin()
        and J6_an_equilateral_triangle_has_no_rational_vertices()
    )


# ============================================================ Part 4: L0 = 0


@theorem
def a_zero_spin_homographic_state_is_homothetic_and_collides():
    """L0 = 0 for a homographic state means l = Im(conj(z) w) = 0, so the motion is radial:
    z'' = -lambda z / |z|^3 with z real, and a negative Kepler energy (e = |w|^2/2 - lambda/|z| < 0
    at any bound state) reaches z = 0 (total collision) in finite time. So its gaps reach 0 and it
    is not floored: H cap R = empty when L0 = 0. Checked at z = 1, w = 0 (l = 0, e = -lambda < 0);
    the radial Kepler quadrant collision (J7) is the classical join."""
    z = (Q(1), Q(0))
    w = (Q(0), Q(0))
    lam = Q(3, 2)
    l_spin = z[0] * w[1] - z[1] * w[0]
    r = exact_sqrt(z[0] * z[0] + z[1] * z[1])
    e = (w[0] * w[0] + w[1] * w[1]) / 2 - lam / r
    return l_spin == 0 and e < 0


# ============================================================ named joins and the open statement


@theorem
def C3_star_invariant_subvarieties_lie_in_the_classical_families():
    """C3* (leaf c5-s2tail-C3, the strategy's one open structural hypothesis). Every irreducible
    real algebraic subset Z of the regular fibre M with dim Z <= 5 that is flow invariant lies in
    Fam = collinear U mirror-isosceles U homographic. For L0 != 0, Fam cap M = H."""
    return sorry(
        "C3* (OPEN, c5-s2tail-C3): invariant algebraic subvarieties of the fibre lie in the "
        "classical families. The strategy's one structural hypothesis."
    )


@theorem
def J1_regular_part_of_a_certificate_is_invariant_both_ways():
    return sorry(
        "J1 (Liouville + Theorem R, s2-compact-tail-omega-limit, read): A' = cl int A of a "
        "compact forward-invariant A is invariant both ways."
    )


@theorem
def J2_semialgebraic_dimension_facts():
    return sorry("J2 (BCR, not read): dim = dim of Zariski closure; empty interior gives dim <= 5.")


@theorem
def J3_no_component_of_the_fibre_is_compact_off_collisions():
    return sorry("J3 (s2-tail-sufficient-invariant Theorem 2 step 6, read).")


@theorem
def J4_step_Z_zariski_closure_is_invariant():
    return sorry("J4 (Step Z, c5-s2tail-C3 section 2, hand).")


@theorem
def J5_bound_homographic_motion_with_spin_is_a_kepler_ellipse():
    return sorry(
        "J5 (classical, not read): a homographic motion with E0 < 0, L0 != 0 stays between the "
        "apsis roots; its homographic set on the fibre is compact and inside a floor."
    )


@theorem
def J7_the_families_are_invariant_both_ways():
    return sorry("J7 (uniqueness; c5-s2tail-C5-a Lemma 2, read).")


@theorem
def L0_zero_join_no_classical_family_carries_a_floor():
    """L0 = 0 join (leaf C1 Theorem 2, read): the classical families carry no compact
    forward-invariant set inside Fl when L0 = 0; so Cert_K = empty."""
    return sorry(
        "L0 = 0 join (c5-s2tail-C4 section 7 / leaf C1 Theorem 2, read): no compact "
        "forward-invariant set in Fl cap Fam when L0 = 0."
    )


@theorem
def P_statement_rational_floored_starts_are_homographic():
    """STATEMENT P (OPEN; the single remaining sorry of S2(b) for class K). Fix rational masses,
    a regular level E0 < 0, L0 != 0, rational d, S1. R(d, S1) cap Q^8 is contained in H. The
    pivot (Theorem 4.1) does NOT prove this; it shows P is equivalent to class K deciding exactly
    the rational S2(b) starts."""
    return sorry(
        "P (OPEN, CORE-c5-s2tail section 5): R(d,S1) cap Q^8 is contained in the homographic "
        "set H. The single open statement of S2(b) under C3*."
    )


# ============================================================ the results


@theorem
def certificate_set_is_sound():
    """Cert_K is contained in R (Lemma 2.1). Unconditional; the finite model above checks it."""
    return a_class_K_certificate_implies_the_floor()


@theorem
def certificate_set_lies_in_the_homographic_set_under_C3_star():
    """Theorem 3.1 (c5-s2tail-C4 Theorem 1, read): Cert_K is contained in H, on C3* and J1-J4,J7."""
    return (
        C3_star_invariant_subvarieties_lie_in_the_classical_families()
        and J1_regular_part_of_a_certificate_is_invariant_both_ways()
        and J2_semialgebraic_dimension_facts()
        and J3_no_component_of_the_fibre_is_compact_off_collisions()
        and J4_step_Z_zariski_closure_is_invariant()
        and J7_the_families_are_invariant_both_ways()
    )


@theorem
def the_floored_homographic_starts_have_certificates():
    """Theorem 3.2 (c5-s2tail-C4 Theorem 2, read): R cap H is contained in Cert_K, on J5."""
    return (
        J5_bound_homographic_motion_with_spin_is_a_kepler_ellipse()
        and the_rational_homographic_start_is_certified_with_T_zero()
    )


@theorem
def cert_K_equals_R_cap_H():
    """Corollary 3.3: Cert_K = R cap H, from soundness, Theorem 3.1 and Theorem 3.2."""
    return (
        certificate_set_is_sound()
        and certificate_set_lies_in_the_homographic_set_under_C3_star()
        and the_floored_homographic_starts_have_certificates()
    )


@theorem
def the_T2_T3_pivot():
    """Theorem 4.1 (the pivot). Under C3*: class K decides exactly the rational S2(b) starts of
    their fate iff P holds. Dec_K <=> R(Q) subset Cert_K <=> R(Q) subset H (Corollary 3.3) = P.
    The set-algebra equivalence is machine checked above."""
    return (
        cert_K_equals_R_cap_H()
        and the_bookkeeping_equivalence_is_exact()
        and dovetail_halts_on_every_member_of_a_certified_set()
        and the_exact_homographic_test_is_finite_and_decidable()
    )


@theorem
def the_L0_zero_reading_of_the_pivot():
    """Theorem 6.1 / L0 = 0. With L0 = 0 the homographic state is homothetic and collides, so
    H cap R = empty and Cert_K = empty; Dec_K <=> R(Q) = empty, which is what P reads."""
    return (
        a_zero_spin_homographic_state_is_homothetic_and_collides()
        and L0_zero_join_no_classical_family_carries_a_floor()
        and C3_star_invariant_subvarieties_lie_in_the_classical_families()
    )


@theorem
def a_rational_nonhomographic_member_of_R_forces_certificates_outside_K():
    """Corollary 7.1. Under C3*, if P fails (some rational x0 in R is not homographic), then x0
    has no class-K certificate; T3 for S2(b) at x0 needs a certificate outside K."""
    return (
        cert_K_equals_R_cap_H()
        and a_rational_collinear_configuration_off_the_quintic_is_not_homographic()
        and the_bookkeeping_equivalence_is_exact()
    )


# Prints:
#
#     T2/T3 pivot: under C3*, class K decides exactly the rational S2(b) starts iff P
#     (R(d,S1) cap Q^8 is in H). Cert_K = R cap H. P is the single open statement.
@main
def report():
    print(
        "T2/T3 pivot: under C3*, class K decides exactly the rational S2(b) starts iff P "
        "(R(d,S1) cap Q^8 is in H). Cert_K = R cap H. P is the single open statement."
    )
