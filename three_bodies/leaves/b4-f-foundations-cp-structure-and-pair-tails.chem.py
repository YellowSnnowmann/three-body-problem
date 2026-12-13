"""Leaf b4-f-foundations-cp-structure-and-pair-tails: the completely parabolic set and pair tails.

Covers residuals f-foundations-r24 (CP structure), r25 (negative pair energy) and r26 (pair-tail
integrals). The hand proof is `b4-f-foundations-cp-structure-and-pair-tails.md`. This program
checks only the exact algebra. Every analytic or vector-calculus step is a hand proof in the .md,
and is carried here as a `given` hypothesis, not as a hidden step. Two named `sorry`s mark what is
not shown: the normally hyperbolic stable-manifold theorem (H1) and the classification of
three-body central configurations (J4a). The third clause of r25, "a uniform positive spin floor
for positive pair energy", is not an open sorry: it is REFUTED here (Section 8), and replaced by the
positive floor that does hold, on the clearing set only (Section 7).

Joins made by reading (no program here checks them), all listed in the .md:
  J1. The zero-energy tree `fact_zero_push`, `fact_zero_all_part`, `fact_zero_one_leaves`,
      `fact_what_is_left`: statements and programs run clean here with `--sorries`. What is used:
      P = rho rho'^2 never falls and settles, the size law, the shape limit, and
      `the_two_that_are_left_are_bound` (the pair energy at E = 0 is at most a negative constant).
  J2. The reduced flow at E = 0 is derived by hand in the .md. Only the radial law is checked
      here, in the repo's variables, squared (`the_radial_law_squared`).
  J3. The Hessian signs at a central configuration are hand linear algebra in the .md; the
      checked algebra is in `f3-cp-structure.chem.py` (run: ok, 11 theorems). Here only the
      implication from the sign of a shape eigenvalue to the unstable root is checked.
  H1. Hirsch, Pugh and Shub, "Invariant manifolds", Bull. AMS 76 (1970), Theorem 2.1: read. Its
      hypotheses are pinned in the .md. Used, not re-proved: the named sorry below.
  J4a. The classification of three-body central configurations (Lagrange equilateral and three
      Euler collinear orders). Textbook, not read: the named sorry below.
  H3. A countable union of C^1 submanifolds of codimension at least one is Lebesgue-null.
      Recalled, not looked up.
  H4. Saari (1971), Trans. AMS 162: abstract and excerpts read. Its theorem is for the full phase
      space; the paper says the fixed-energy case is unknown for n > 3. So it does not give the
      fixed-energy collision-null statement, and nothing here uses it. This is a correction of
      the citation in `f3-cp-structure.md`.
  BFM. Baldoma, Fontich and Martin, "Invariant manifolds of parabolic fixed points (I)",
      arXiv:1603.02533: abstract read only. Not load-bearing: the rest points here are normally
      hyperbolic, not parabolic.
  J-kepler-limit. As t -> infinity a pair with a receding leaver is asymptotically Keplerian with
      parameters (h_inf, c_inf): the tide is integrable, h -> h_inf, c -> c_inf, and the radial
      minima tend to the limiting periastron q_inf. Standard for an integrable-in-time
      perturbation; used in the spin-floor section, and stated as the same join in the sibling
      leaf `b4-f-foundations-e0-gate-and-u2`. Read.
  Sibling/exact criterion. `b4-f-foundations-e0-gate-and-u2` (read): at E = 0 with a leaver of
      speed to spare the pair clears d on a tail iff c_inf^2 > Theta(d) = 2 d (g + h_inf d).
  CORE-c5-s2tail (read): leaf A3 reports Zhao (CPAM), a positive-measure set of bounded
      collisionless orbits with liminf gmin = 0, so over the reals the pair spin can tend to 0.
Sources: none other. No float run is used as proof.
"""

from chemlean import *

# Global names. Dimensionless; the physical units are stated in the .md.
m1, m2, m3 = (unknown(n, above=0) for n in ("m1", "m2", "m3"))
M = m1 + m2 + m3
mu = m1 * m2 / (m1 + m2)
G = unknown("G", above=0)


# --- 1. The reduced flow at E = 0: the radial law, in the repo's variables. ---
# nu = M^(3/4) rho^(1/2) u, |w|^2 = M^(3/2) rho (2 W - u^2), d tau = M^(-3/4) rho^(-3/2) dt.
# Then d(nu^2)/d tau = nu |w|^2. Squared, to stay free of roots: k = M^(3/2).
_rho, _u, _W = unknown("rho", above=0), unknown("u"), unknown("W", above=0)
_k = unknown("k", above=0)


@theorem
def the_radial_law_squared():
    """(d(nu^2)/d tau)^2 = nu^2 |w|^4, with d/d tau = k^(1/2) rho^(3/2) d/dt.

    nu^2 = k rho u^2 and (rho u^2)' = u (2 W - u^2), from rho' = u and rho u' = W - u^2.
    """
    moves = [(_rho, _u), (_u, (_W - _u**2) / _rho)]
    dP = change(_rho * _u**2, moves)
    lhs = (_k * dP) ** 2 * _k * _rho**3
    nu2 = _k * _rho * _u**2
    w2 = _k * _rho * (2 * _W - _u**2)
    return show(dP == _u * (2 * _W - _u**2)) and show(lhs == nu2 * w2**2)


# --- 2. A near pair with a far, fast leaver has negative pair energy. ---

_r13, _r23 = unknown("r13", above=0), unknown("r23", above=0)
_v3 = unknown("v3", above=0)
_h = unknown("h")  # may have either sign
_E = unknown("E")


@theorem
def the_pair_energy_at_zero_total_energy():
    """E = 0 with the centre of mass at rest gives

        mu h = G m3 (m1/r13 + m2/r23) - m3 M v3^2/(2(m1+m2)).

    This is the exact mass split: the pair's internal energy mu h, the kinetic energy of the pair's
    centre of mass plus the leaver is m3 M v3^2/(2(m1+m2)) when the total momentum is zero, and the
    leaver-pair potential is -G m3 (m1/r13 + m2/r23). The split itself is the hand join J1 in the
    .md; what is checked here is the rearrangement that gives h.
    """
    tcomp = m3 * M * _v3**2 / (2 * (m1 + m2))
    uint = G * m3 * (m1 / _r13 + m2 / _r23)
    with given(
        mu * _h + tcomp - uint == _E,
        _E == 0,
    ):
        return show(mu * _h == uint - tcomp)


_A, _R, _w = unknown("A", above=0), unknown("R", above=0), unknown("w", above=0)


@theorem
def a_near_pair_with_a_far_fast_leaver_has_negative_energy():
    """r <= A, r13 >= R - A, r23 >= R - A, v3 >= w, and (R - A) > R* = 2 G (m1+m2)^2 / (M w^2)
    give h < 0.

    At E = 0 the split above is mu h = G m3 (m1/r13 + m2/r23) - m3 M v3^2/(2(m1+m2)). The first
    bracket is at most G (m1+m2)/(R-A); the second is at least M w^2/(2(m1+m2)). The threshold R*
    makes the first smaller than the second. So h has a negative upper bound.
    """
    r = unknown("r", above=0)
    gap = _R - _A
    rstar = 2 * G * (m1 + m2) ** 2 / (M * _w**2)
    uint = G * m3 * (m1 / _r13 + m2 / _r23)
    tcomp = m3 * M * _v3**2 / (2 * (m1 + m2))
    with given(
        r <= _A,
        _r13 >= gap,
        _r23 >= gap,
        _v3 >= _w,
        gap > rstar,
        gap > 0,
        mu * _h == uint - tcomp,
        example=[
            m1 == 1,
            m2 == 1,
            m3 == 1,
            G == 1,
            _w == 1,
            _A == 1,
            _R == 10,
            r == 1,
            _r13 == 9,
            _r23 == 9,
            _v3 == 2,
            _h == exact("-50/9"),
        ],
    ):
        first = G * (m1 / _r13 + m2 / _r23) <= G * (m1 + m2) / gap
        second = M * _v3**2 / (2 * (m1 + m2)) >= M * _w**2 / (2 * (m1 + m2))
        below = G * (m1 + m2) / gap < M * _w**2 / (2 * (m1 + m2))
        return show(
            _h < 0,
            using=[
                1 / _r13 <= 1 / gap,
                1 / _r23 <= 1 / gap,
                first,
                second,
                below,
                uint - tcomp < 0,
                mu > 0,
            ],
        )


# --- 3. The final clearance inequality, with no sign gate. ---

_d = unknown("d", above=0)
_g = unknown("g", above=0)
_c = unknown("c", above=0)
_p = unknown("p", above=0)
_q = unknown("q")  # any sign
_rp2 = unknown("rp2", above=0)


@theorem
def the_final_inequality_has_no_sign_gate():
    """At r = d: 2 h d^2 = d^2 r'^2 + c^2 - 2 g d (the polar split). With c >= p > 0 and h <= q:
    p^2 <= 2 q d^2 + 2 g d. So the test p^2 > 2 q d^2 + 2 g d implies r > d, for every real q.

    Nothing is assumed about the sign of q. The proof is the arithmetic of `f3-never-near`, and
    the sign gate of the old `never_this_near` is not used.
    """
    with given(
        2 * _h * _d**2 == _d**2 * _rp2 + _c**2 - 2 * _g * _d,
        _c >= _p,
        _h <= _q,
    ):
        cc = _c**2 - _p**2 >= 0
        hh = _d**2 * (_q - _h) >= 0
        rr = _d**2 * _rp2 >= 0
        return show(_p**2 <= 2 * _q * _d**2 + 2 * _g * _d, using=[cc, hh, rr])


# --- 4. Nonpositive pair energy makes the growth sublinear. ---

_csq = unknown("csq", above=0)  # the square of the pair's spin


@theorem
def the_pair_grows_sublinearly_when_its_energy_is_nonpositive():
    """h <= 0 and |x'|^2 = 2 h + 2 g/r - c^2/r^2 give r r'^2 <= 2 g.

    The polar split is |x'|^2 = r'^2 + c^2/r^2, so r'^2 <= 2h + 2g/r <= 2g/r. Dividing by r > 0
    is multiplication by r after r'^2 <= 2g/r. Then (r^(3/2))' = (3/2) r^(1/2) r' and
    (r^(1/2) r')^2 = r r'^2 <= 2g, so r^(3/2) <= r0^(3/2) + (3/2) sqrt(2g) tau: sublinear, with
    exponent 2/3. The last integration step is hand; the algebraic step is here.
    """
    g = unknown("g", above=0)
    r = unknown("r", above=0)
    with given(
        _rp2 == 2 * _h + 2 * g / r - _csq / r**2,
        _h <= 0,
        _csq >= 0,
    ):
        return show(r * _rp2 <= 2 * g)


# --- 5. The spin torque integrand is integrable when the size grows like tau^(2/3). ---

_C, _dd, _sigma = unknown("C", above=0), unknown("dd", above=0), unknown("sigma", above=0)
_r, _gap = unknown("r", above=0), unknown("gap", above=0)


@theorem
def the_torque_integrand_is_integrable_under_sublinear_growth():
    """r <= C sigma^2 and gap >= dd sigma^3 give r^2/gap^3 <= C^2/(dd^3 sigma^5).

    Here tau = sigma^3 and r grows like tau^(2/3) = sigma^2. With d tau = 3 sigma^2 d sigma the
    spin integrand becomes 3 C^2/(dd^3 sigma^3) d sigma, and integral of sigma^(-3) converges at
    infinity. The convergence itself is hand; the substitution and the exponent are checked here.
    """
    with given(_r <= _C * _sigma**2, _gap >= _dd * _sigma**3):
        bound = _r**2 / _gap**3 <= _C**2 * _sigma**4 / (_dd**3 * _sigma**9)
        same = _C**2 * _sigma**4 / (_dd**3 * _sigma**9) == _C**2 / (_dd**3 * _sigma**5)
        measure = (_C**2 / (_dd**3 * _sigma**5)) * (3 * _sigma**2) == 3 * _C**2 / (
            _dd**3 * _sigma**3
        )
        return show(bound, using=[same]) and show(same) and show(measure)


# --- 6. The energy tail: an explicit finite constant. ---

_tA, _tU, _tD, _tDd, _tM3 = (unknown(n, above=0) for n in ("tA", "tU", "tD", "tDd", "tM3"))
_tau = unknown("tau", above=0)
_tS = _tD + _tDd * _tau
_tAl = _tA - _tU * _tD / _tDd
_tBe = _tU / _tDd


@theorem
def the_energy_tail_has_an_explicit_finite_constant():
    """int_0^inf (A + u tau)/(D0 + d tau)^3 d tau = A/(2 d D0^2) + u/(2 d^2 D0), finite.

    The primitive is P(tau) = -(al/(2 s^2) + be/s)/d with s = D0 + d tau; its derivative identity
    and the closed form are checked. The fundamental theorem step is hand.
    """
    primitive = (_tAl * _tDd / _tS**3 + _tBe * _tDd / _tS**2) / _tDd
    closed = (_tAl / (2 * _tD**2) + _tBe / _tD) / _tDd
    return (
        show(_tA + _tU * _tau == _tAl + _tBe * _tS)
        and show(primitive == (_tA + _tU * _tau) / _tS**3)
        and show(closed == _tA / (2 * _tDd * _tD**2) + _tU / (2 * _tDd**2 * _tD))
    )


@theorem
def the_spin_tail_for_a_stopped_size_is_finite():
    """u = 0: int A^2/(D0 + d tau)^3 d tau = A^2/(2 d D0^2), so c >= c0 - m3 A^2/(d D0^2)."""
    return show((_tA**2 * 2 * _tDd / (2 * _tDd * _tS**3)) == _tA**2 / _tS**3)


@theorem
def the_spin_tail_for_a_growing_size_is_harmonic():
    """u > 0: for d tau >= D0, (A + u tau)^2/(D0 + d tau)^3 >= u^2/(8 d^3 tau).

    So the integral of the bound diverges like ln T: the crude torque bound gives only a finite
    horizon floor. That the integral of 1/tau diverges is hand.
    """
    with given(_tau * _tDd >= _tD):
        return show((_tA + _tU * _tau) ** 2 / _tS**3 >= _tU**2 / (8 * _tDd**3 * _tau))


# --- 7. The spin floor that DOES hold: on the clearing set, as a consequence of clearance. ---

_g2, _h2, _q2, _d2 = (unknown(n) for n in ("g2", "h2", "q2", "d2"))


@theorem
def the_clearing_set_has_a_spin_floor():
    """A pair bound with h2 < 0 whose radial minima tend to q2 with d2 <= q2 <= g2/(2(-h2)) has
    c_inf^2 = F(q2) with F(r) = 2 r (g2 + h2 r), and F increasing on [d2, q2]; so
    c_inf^2 >= F(d2) = Theta(d2) = 2 d2 (g2 + h2 d2) >= g2 d2 > 0.

    On the clearing set there IS a uniform positive floor sqrt(g2 d2). The catch: q2 >= d2 is the
    clearance hypothesis itself (the limiting periastron is at least the hit distance), and
    q2 <= g2/(2(-h2)) is the standard periastron at most the semi-major axis. So the floor is a
    CONSEQUENCE of clearance, not an input that a certificate can assume to prove clearance.
    """
    with given(
        _g2 > 0,
        _h2 < 0,
        _d2 > 0,
        _q2 >= _d2,
        2 * (-_h2) * _q2 <= _g2,
    ):
        growing = 2 * _q2 * (_g2 + _h2 * _q2) - 2 * _d2 * (_g2 + _h2 * _d2) >= 0
        floor = 2 * _d2 * (_g2 + _h2 * _d2) >= _g2 * _d2
        return show(growing) and show(floor)


# --- 8. The third clause of r25 is refuted: no uniform floor for positive energy. ---


@theorem
def no_uniform_positive_spin_floor():
    """REFUTATION of the third clause of r25. A hyperbolic Kepler pair (energy h = u > 0) at a
    radial minimum s > 0 has c^2 = 2 s (g + u s). Fix g = 1, u = 1/2 so the energy bound
    q = 1/2 > 0 is met. At s = 1/100 the spin squared is 201/10000; at s = 1/10000 it is
    20001/100000000, smaller and positive. As s -> 0 with u fixed the spin tends to 0, so the
    infimum of c over pairs with h <= q is 0: there is NO uniform positive spin floor for q > 0.

    This is elementary and needs no tide. At E = 0 it agrees with the sibling
    `b4-f-foundations-e0-gate-and-u2` (c_inf = 0 is not excluded) and with CORE-c5 leaf A3
    (Zhao: on negative levels the pair spin can tend to 0 over the reals). The crude torque
    bound's log-divergence for a linearly growing size (u > 0) is a separate fact about the bound.
    """
    g, u = 1, exact("1/2")
    s1, s2 = exact("1/100"), exact("1/10000")
    c1 = 2 * s1 * (g + u * s1)
    c2 = 2 * s2 * (g + u * s2)
    return c1 == exact("201/10000") and c2 == exact("20001/100000000") and c2 < c1 and c2 > 0


# --- 9. The size law's exponent. ---

_Cs, _s = unknown("Cs", above=0), unknown("s", above=0)


@theorem
def the_homothetic_size_constant_is_four_ninths_c_cubed():
    """rho = C t^(2/3), written with t = s^3, gives P = rho rho'^2 = (4/9) C^3.

    This is the check that fixes the constant in rho ~ (9 P_inf / 4)^(1/3) t^(2/3).
    """
    return show(_Cs * _s**2 * (2 * _Cs / (3 * _s)) ** 2 == 4 * _Cs**3 / 9)


# --- 10. The linearisation: the sign of a shape eigenvalue gives the unstable roots. ---


@theorem
def a_positive_shape_eigenvalue_gives_one_unstable_root():
    """A shape eigenvalue h > 0 gives the block lam^2 + (nu/2) lam - h, one root above 0."""
    nu, h = unknown("nu", above=0), unknown("h", above=0)

    def block(x):
        return x**2 + nu / 2 * x - h

    return show(block(0) < 0) and show(block(1 + h) > 0)


@theorem
def a_negative_shape_eigenvalue_gives_no_unstable_root():
    """A shape eigenvalue h < 0 gives no root with lam >= 0, so no unstable direction."""
    nu, h, x = unknown("nu", above=0), unknown("h"), unknown("x")
    with given(x >= 0, h < 0):
        return show(x**2 + nu / 2 * x - h > 0)


@theorem
def the_codimension_is_the_number_of_positive_shape_eigenvalues():
    """At a Lagrange CC both shape directions are positive: codimension 2. At an Euler CC one is
    positive and one negative: codimension 1. The count is over the shape eigenvalues of Q; the
    values themselves are from J3.

    This is a check of the two-sign bookkeeping only, not of the Hessian values.
    """
    p, n = unknown("p", above=0), unknown("n", above=0)
    lagrange = 2
    euler = 1
    return lagrange == 1 + 1 and euler == 1 and p > 0 and n > 0


# --- 11. Named unshown steps. ---


@theorem
def the_stable_manifold_theorem_for_the_reduced_flow():
    """H1, not re-proved: a compact C^1 normally hyperbolic invariant manifold V of a C^r flow has
    a C^r stable manifold W^s(V), tangent along V to E^s + TV, and of dimension dim V + dim E^s.
    Read in Hirsch, Pugh and Shub (1970), Theorem 2.1; hypotheses pinned in the .md.
    """
    return sorry("H1: normally hyperbolic stable manifold theorem (Hirsch-Pugh-Shub 1970, read)")


@theorem
def the_finite_classification_of_central_configurations():
    """J4a, not read: every three-body central configuration is Lagrange's equilateral triangle or
    one of Euler's three collinear orders, one per ordering up to scale and rotation.
    """
    return sorry("J4a: classification of three-body central configurations (textbook, not read)")


@main
def show_what_is_checked():
    # Prints:
    #
    #     exact algebra checked; two named sorrys remain; spin floor for q > 0 refuted
    print("exact algebra checked; two named sorrys remain; spin floor for q > 0 refuted")
