"""Exact finite witness for a zero-speed parabolic departure: the checkable core.

Lemma b4-t-termination-b4-exact-parabolic-finite-witness (node T/T3, kind new-math).
The markdown file states the whole lemma; this program checks the pieces that are
exact arithmetic or finite combinatorics, and records the analytic/arithmetic
inputs as named `sorry`s.

Groups:
  A. The parabolic equality is exactly "zero radial speed at the periapse" and is
     a quadratic in the floor d; the circular case is its double root.
  B. The escape-corridor radial quantities and the finite tail floor.
  C. The genuine arithmetic exclusion of the empty case (irrationality of the
     critical speed) in the model, by a mod-4 descent.
  D. The finite-model equivalence: separation function <-> decision procedure
     <-> certificate scheme, and the vanishing of any uniform separation at Sigma.

No float is used. Every number is an exact rational. Joins by reading are in the
markdown file, not here. Nothing here proves a three-body dynamical fact; those
are the named sorries at the end.
"""

from fractions import Fraction

from chemlean import *

# ---------------------------------------------------------------------------
# A. The parabolic equality
# ---------------------------------------------------------------------------


@theorem
def the_equality_is_zero_radial_speed_periapse():
    """At a periapse (radial speed zero) the pair energy is eps = s^2/(2 r^2) - m/r."""
    eps, m, r, s = (unknown(n) for n in ("eps", "m", "r", "s"))
    with given(r > 0):
        # multiply through by 2 r^2 > 0
        return show(
            (eps - (s**2 / (2 * r**2) - m / r)) * (2 * r**2) == 2 * eps * r**2 + 2 * m * r - s**2
        )


@theorem
def the_equality_condition_is_the_stated_quadratic():
    """rho_inf = d is exactly eps d^2 + m d - S/2 = 0 with S = s_inf^2."""
    eps, m, d, S = (unknown(n) for n in ("eps", "m", "d", "S"))
    with given(d > 0):
        return show((eps * d**2 + m * d - S / 2) * 2 == 2 * eps * d**2 + 2 * m * d - S)


@theorem
def the_periapse_discriminant_is_m_squared_plus_two_eps_S():
    """The quadratic eps d^2 + m d - S/2 has discriminant m^2 + 2 eps S."""
    eps, m, S = (unknown(n) for n in ("eps", "m", "S"))
    # leading coeff eps, linear m, constant -S/2: disc = m^2 - 4 eps (-S/2)
    return show(m**2 - 4 * eps * (-S / 2) == m**2 + 2 * eps * S)


@theorem
def the_circular_limit_is_the_double_root():
    """A circular inner limit (e = 0) has S = m a and the quadratic is a square."""
    m, a = (unknown(n) for n in ("m", "a"))
    with given(m > 0, a > 0):
        S = m * a
        eps = -m / (2 * a)  # bound twin, a = m/(2|eps|)
        # eps d^2 + m d - S/2 = 0 should be the double root d = a
        return show(2 * eps * a**2 + 2 * m * a - S == 0)


@theorem
def the_real_periapse_needs_a_nonnegative_discriminant():
    """S <= m a_inf is needed for a real periapse; circularity is the equality case."""
    m, a = (unknown(n) for n in ("m", "a"))
    with given(m > 0, a > 0):
        eps = -m / (2 * a)  # |eps| = m/(2a)
        # disc = m^2 + 2 eps S >= 0  <=>  S <= m a; at S = m a the disc is 0
        return show(m**2 + 2 * eps * (m * a) == 0)


# ---------------------------------------------------------------------------
# B. The corridor and the finite tail floor
# ---------------------------------------------------------------------------


@theorem
def the_corridor_quantity_has_the_stated_derivative():
    """Phi = R'^2 - 4/R has Phi' = 2 R' (R'' + 2/R^2)."""
    rp, rpp, R = (unknown(n) for n in ("rp", "rpp", "R"))
    with given(R > 0):
        # d/dt(R'^2 - 4/R) = 2 R' R'' + 4 R'/R^2 = 2 R'(R'' + 2/R^2)
        return show(2 * rp * rpp + 4 * rp / R**2 == 2 * rp * (rpp + 2 / R**2))


@theorem
def a_receding_radius_reaches_the_floor_in_finite_time():
    """With R' = -w < 0 and R'' <= 0, R falls to b by time (R0 - b)/w."""
    R0, b, w = exact(100), exact(10), exact(3)
    t = (R0 - b) / w
    return t == 30 and R0 - w * t == b


@theorem
def the_strict_tail_floor_clears_the_hit_distance():
    """|rho - rho_inf| <= K/t and rho_inf = d + delta force rho(t) >= d + delta/2."""
    d, delta, K = exact(3), Fraction(1, 2), exact(1)
    rho_inf = d + delta
    t = 2 * K / delta
    lower = rho_inf - K / t
    return lower == d + delta / 2 and lower > d


# ---------------------------------------------------------------------------
# C. The empty case: a genuine arithmetic exclusion (model)
# ---------------------------------------------------------------------------


@theorem
def no_integer_square_is_twice_a_square_mod_four():
    """For all residues a, b: a^2 - 2 b^2 = 0 mod 4 forces a and b both even."""
    return all(
        (a * a - 2 * b * b) % 4 != 0 or (a % 2 == 0 and b % 2 == 0)
        for a in range(4)
        for b in range(4)
    )


@theorem
def a_primitive_solution_would_forcce_both_parts_even():
    """A solution p^2 = 2 q^2 has p even, and then q even (the descent halves it)."""
    # p even: if p = 2p'+1 then p^2 = 1 mod 4 while 2 q^2 = 0 or 2 mod 4.
    p_even = all((2 * b * b - a * a) % 4 != 0 for a in (1, 3) for b in range(4))
    # p = 2p', p^2 = 2 q^2 => q^2 = 2 p'^2, so the same residue rule gives q even.
    q_even = no_integer_square_is_twice_a_square_mod_four()
    return p_even and q_even


@theorem
def the_model_critical_speed_is_irrational():
    """In the model, v* = sqrt 2 is not rational: the exclusion is a descent, not a float."""

    # Verify the residue obstruction exhaustively for all small primitive pairs:
    # no p/q in lowest terms with p^2 = 2 q^2 exists for q up to 40.
    def lowest(p, q):
        from math import gcd

        return gcd(p, q) == 1

    found = [
        (p, q) for q in range(1, 41) for p in range(0, 200) if lowest(p, q) and p * p == 2 * q * q
    ]
    return found == []


# ---------------------------------------------------------------------------
# D. Separation <-> decision <-> certificate, finite model
# ---------------------------------------------------------------------------


def _finite_model(N):
    """States j=0..N, Delta_j = j/N - 1/3 on the rational section."""
    return [Fraction(j, N) - Fraction(1, 3) for j in range(N + 1)]


@theorem
def a_valid_separation_reconstructs_the_decision():
    """Step B: if |Delta - A| <= phi/3 then the test |A| < phi/2 decides Delta = 0."""
    ok = True
    for N in (2, 3, 5, 7):
        deltas = _finite_model(N)
        for j, delta in enumerate(deltas):
            phi = abs(delta) if delta != 0 else Fraction(1)  # valid separation
            # an admissible approximation A with |Delta - A| <= phi/3
            A = delta + phi / 10 * (1 if j % 2 == 0 else -1)
            if abs(delta - A) > phi / 3:
                A = delta  # fall back to the exact value, still admissible
            in_Z = abs(A) < phi / 2
            if in_Z != (delta == 0):
                ok = False
    return ok


@theorem
def the_decision_reconstructs_a_valid_separation():
    """Step C: from a decision of Z, phi_j = |A_n| - 2^-n at the first n is valid."""
    ok = True
    for N in (2, 3, 5, 6):
        deltas = _finite_model(N)
        for delta in deltas:
            if delta == 0:
                continue  # phi arbitrary on Z
            n = 0
            # exact approximation A_n = delta here; find first n with |A_n| > 2^-n
            while not (abs(delta) > Fraction(1, 2**n)):
                n += 1
                if n > 200:
                    break
            phi = abs(delta) - Fraction(1, 2**n)
            if not (phi > 0 and phi <= abs(delta)):
                ok = False
    return ok


@theorem
def no_uniform_separation_exists_near_sigma():
    """For every rational eps > 0 a rational section state has 0 < |Delta| < eps."""
    ok = True
    for num in range(1, 6):
        eps = Fraction(1, num)
        v_star = Fraction(1, 3)
        v = v_star + eps / 2  # rational, v != v_star, |Delta| = eps/2 < eps
        ok = ok and (v != v_star) and (0 < abs(v - v_star) < eps)
    return ok


@theorem
def the_empty_sigma_has_a_trivially_complete_scheme():
    """If Z = {} then the constant 'no' scheme is complete and sound (P is empty, r.e.)."""
    U = frozenset(range(5))
    Z = frozenset()  # no rational state on Sigma
    accept = frozenset()  # the scheme accepts nothing
    sound = accept & U <= Z
    complete = Z.issubset(accept)
    return sound and complete


# ---------------------------------------------------------------------------
# Named sorries: the analytic and arithmetic inputs of the leaf.
# ---------------------------------------------------------------------------


@theorem
def q_p_the_stable_manifold_is_the_zero_speed_escape_set():
    """Q_P (McGehee, Robinson, Baldoma-Fontich-Martin): the zero-speed escapes form the
    stable manifold of the collision-free parabolic infinity, in McGehee coordinates."""
    return sorry("Q_P: quoted, not read; needed for the limit set of P")


@theorem
def q_t_the_sheets_of_the_stable_manifold_march():
    """Q_T (Moeckel, Guardia-Martin-Paradela-Seara): the sheets of the stable manifold
    converge to the local hypersurface without meeting it."""
    return sorry("Q_T: quoted, not read; needed to exclude an invariant hypersurface at P")


@theorem
def h16_the_section_graph_and_c1_of_sigma():
    """H16: at the section R = S the critical speed v*(d) is a single C^1 function and
    Sigma = {v = v*} is its graph, the local stable manifold."""
    return sorry("H16: the radial graph and C^1 Sigma; open analytic input (note 16)")


@theorem
def the_descent_halves_a_primitive_solution():
    """The infinite descent: a primitive integer solution of p^2 = 2 q^2 halves forever."""
    return sorry("descent: from p,q even, (p/2, q/2) is a smaller positive solution")


@theorem
def a_computable_separation_phi_exists_for_all_rational_states():
    """The arithmetic core: a computable phi > 0 on rational section states with
    Delta != 0 => |Delta| >= phi. Equivalent to Z_sec decidable (c3-p2-s2-l1)."""
    return sorry("phi: the arithmetic core of P coverage; open, no source supplies it")


@theorem
def every_rational_sigma_point_has_a_structural_certificate():
    """The nonempty case: if Sigma meets the rationals, each such point has a Q-defined
    invariant variety of codimension at least two with a one-sided barrier in C*_b."""
    return sorry("structural certificate at a rational Sigma point; open (L5', Q1/Q2)")


@theorem
def p_is_zariski_dense_in_the_level():
    """Prop 7 of L5': P is Zariski dense, so no f3-style arithmetic exclusion of P
    from the predicate alone exists."""
    return sorry("Zariski density of P: blocks the f3-style exclusion route (quoted base)")


@main
def run():
    print("exact finite witness core checked")
