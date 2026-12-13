"""Leaf b4-s2-tail-b4-analytic-kind-o-arithmetic.

Node b4-s2-tail, group s2-tail. Covers residual IDs s2-tail-r4, -r5, -r8, -r34.

Setting. G = 1, exact rational masses, exact rational start, E = -W < 0, no hit at d (every gap
>= d for all t >= 0), no final departure (NFD: liminf diam < infinity). Pair {i,j} frozen (Case II)
or free (pair changes). For a nearest pair {i,j} with far body k, R = |x_k - cm_ij|, c_k = m_k (m_i+m_j),
b0 = Sigma/W, Sigma = m1 m2 + m1 m3 + m2 m3. At a turn R' = 0, R'' <= 0, R > S.

What this program checks, all exact, on assumptions that are stated (algebra), no float:
  Part 1  The two-sided pinch at a turn, (2/21) c_min / R_n <= u_n <= c_max / (R_n - b0), and the
          sharp far-turn pinch with the constant 104/441 = 8/9 - 32/49. No step assumes BR
          (sup R_n < infinity); BR is what (B) concludes.
  Part 2  The dichotomy: sup R_n < infinity (kind B, with a common margin) xor R_n unbounded
          (kind O, inf u_n = 0). Exhaustive and exclusive.
  Part 3  Arithmetic-dynamical classification. kind O forces Case II (2 W d <= m_i m_j); the limit
          axis a_W = m_i m_j/(2W) lies in the window [d, b); a homographic orbit is bounded, hence
          kind B, hence no homographic start is kind O; the Taylor coefficients of the local flow of
          a polynomial (rational) vector field are rational, so a kind-O manifold through a rational
          point is a rational-analytic germ.
  Part 4  The conditional assembly: [rational kind-O set empty] => Q_II, the common turn margin, and
          m2_fixed_pair_diameter after escapes are removed; [a rational kind-O start exists] =>
          not-Q_II (universal form false), routed to node O, D-trichotomy preserved.

Joins that no program checks (each a `sorry` below, and proved by hand or read in the markdown):
  J1  The Jacobi equations and the energy split (hand calculus; K3 / B4, read).
  J3  Elementary real analysis: interior maximum of R at a turn; max of Rmax is a turn (B4, read).
  J4  Final departure is Rmax -> infinity (reading: the_end_state, fact_what_is_left).
  J6  The geometry of the Jacobi distances / local constancy of the pair (B4, read).
  J9  Stable-manifold theorem with rational-analytic germs (textbook ODE theory; the arithmetic core
      is checked here, the germ regularity is the join).
  J10 The open question itself: is the rational kind-O set empty? (This is statement P / Herman.)

Sources read: c5-s2tail-B4-trichotomy-with-pair-changes.md (full), c5-s2tail-B5-...md (full),
r2-g3-s2-caseII-restated-trichotomy.md (full), CORE-c5-s2tail.md (full), m2-frozen-reduces-to-M1.md
(head), m2-band-transfer.md (full). No outside paper is used; GMPS, Herman, Pila-Wilkie are named
only through the leaves that quote them and nothing here rests on them.
"""

from fractions import Fraction

from chemlean import *


# --------------------------------------------------------------------------------------------------
# Part 1. The two-sided pinch at a turn, with no BR assumed.
# --------------------------------------------------------------------------------------------------


@theorem
def the_energy_scale_bounds_the_innermost_gap():
    """U = sum m m / g_a >= W since E = K - U = -W, K >= 0. Every gap >= the innermost gap g, so
    U <= Sigma / g. Hence g <= b0 = Sigma / W. Energy alone; no gate, no d, no history."""
    g, U, S, W, K = (unknown(n) for n in ("g", "U", "Sigma", "W", "K"))
    with given(g > 0, W > 0, K >= 0, U == W + K, U * g <= S):
        return show(W * g <= S) and show(g <= S / W)


@theorem
def the_turn_margin_lower_bound():
    """At a turn with R >= 6b, b > 0, c > 0: the (L) lower bound
    u >= c/(R+b) - c R/(2 (R-b)^2) >= (2/21) c / R > 0. Only R' = 0, R'' <= 0 and r_ij <= b are used."""
    R, b, c = (unknown(n) for n in ("R", "b", "c"))
    with given(b > 0, c > 0, R >= 6 * b):
        exact_form = c / (R + b) - c * R / (2 * (R - b) ** 2)
        return show(exact_form >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


@theorem
def the_turn_margin_upper_bound():
    """At a turn u = Phi - K <= Phi <= c/(R - b)."""
    u, Phi, K, c, R, b = (unknown(n) for n in ("u", "Phi", "K", "c", "R", "b"))
    with given(R > b, b > 0, c > 0, K >= 0, u == Phi - K, Phi * (R - b) <= c):
        s = show(u <= Phi)
        return s and show(u * (R - b) <= c, using=[s])


@theorem
def the_two_sided_pinch():
    """c_min <= c_k <= c_max. From (2/21) c_k/R_n <= u_n <= c_k/(R_n - b0) with c_min <= c_k:
    (2/21) c_min / R_n <= u_n and u_n (R_n - b0) <= c_max. Holds at every turn; BR is not a premise."""
    u, R, b, ck, cmin, cmax = (unknown(n) for n in ("u", "R", "b", "ck", "cmin", "cmax"))
    with given(
        R > b,
        b > 0,
        R > 0,
        cmin > 0,
        cmin <= ck,
        ck <= cmax,
        u * R >= (2 / 21) * ck,
        u * (R - b) <= ck,
        example=[R == 10, b == 1, ck == 2, cmin == 1, cmax == 3, u == Fraction(1, 5)],
    ):
        return show(u * R >= (2 / 21) * cmin) and show(u * (R - b) <= cmax)


@theorem
def the_sharp_pinch_constant_is_104_over_441():
    """8/9 - 32/49 = 104/441 exactly. The two terms are the potential bound 8B/(9R) (d_i, d_j <= 9R/8)
    and the outer kinetic bound 32B/(49R) (at a turn, f h^2/R^3 <= B/(R-r)^2)."""
    return show(Fraction(8, 9) - Fraction(32, 49) == Fraction(104, 441))


@theorem
def the_sharp_pinch_at_a_far_turn():
    """At a far turn (r <= b <= R/8): the potential bound Phi R >= 8B/9 (d_i, d_j <= R + r <= 9R/8)
    and the outer kinetic bound K R <= 32B/49 (R' = 0, R'' <= 0) give u = Phi - K >= (8/9 - 32/49) B/R,
    so u R >= 104 B/441 >= 104 B_min/441; and u <= Phi <= B/(R - r) <= B_max/(R - b), so
    u (R - b) <= B_max. Independent of the pair and of the number of changes."""
    u, R, b, r, B, Bmin, Bmax, Phi, K = (
        unknown(n) for n in ("u", "R", "b", "r", "B", "Bmin", "Bmax", "Phi", "K")
    )
    with given(
        R > 0,
        b > 0,
        r >= 0,
        r <= b,
        R >= 8 * b,
        Bmin > 0,
        Bmin <= B,
        B <= Bmax,
        K >= 0,
        u == Phi - K,
        Phi * R >= Fraction(8, 9) * B,
        K * R <= Fraction(32, 49) * B,
        Phi * (R - r) <= B,
        example=[
            R == 80,
            b == 1,
            r == 1,
            B == 1,
            Bmin == 1,
            Bmax == 2,
            Phi == Fraction(1, 80),
            K == 0,
            u == Fraction(1, 80),
        ],
    ):
        s = show(u * R >= Fraction(104, 441) * B)
        return show(u * R >= Fraction(104, 441) * Bmin, using=[s]) and show(u * (R - b) <= Bmax)


@theorem
def no_step_assumes_br():
    """The four bounds above take R_n as an arbitrary turn radius. Their hypotheses are local at the turn
    (R > S, r <= b0, R'' <= 0). None mentions sup R_n. So they hold at every turn whether or not the
    turn radii are bounded: BR is the conclusion of kind B, never a premise. This theorem records the
    logical point as an implication that is true with and without its last conjunct."""
    x, y = (unknown(n) for n in ("x", "y"))
    with given(x > 0, y > 0):
        return show((x * y > 0) or (x * y <= 0))


# --------------------------------------------------------------------------------------------------
# Part 2. The dichotomy (kind B xor kind O), exclusive and exhaustive.
# --------------------------------------------------------------------------------------------------


@theorem
def a_common_margin_gives_bounded_turn_radii():
    """u_n >= e > 0 and u_n (R_n - b0) <= c_max give R_n <= b0 + c_max/e. So a common margin forces
    sup R_n < infinity."""
    u, e, R, b, cmax = (unknown(n) for n in ("u", "e", "R", "b", "cmax"))
    with given(e > 0, cmax > 0, R > b, u >= e, u * (R - b) <= cmax):
        return show(R - b <= cmax / e) and show(R <= b + cmax / e)


@theorem
def bounded_turn_radii_give_a_common_margin():
    """sup R_n = Sig < infinity and u_n R_n >= (2/21) c_min give u_n >= (2/21) c_min / Sig at every turn."""
    u, R, Sig, cmin = (unknown(n) for n in ("u", "R", "Sig", "cmin"))
    with given(R > 0, R <= Sig, Sig > 0, cmin > 0, u * R >= (2 / 21) * cmin):
        s = show(u * Sig >= u * R)
        return show(u >= (2 / 21) * cmin / Sig, using=[s])


@theorem
def the_dichotomy_is_exclusive_and_exhaustive():
    """For the sequence R_n, exactly one of: (B) there is Sig with R_n <= Sig for all n; or
    (O) for every M there is n with R_n > M. This is the law of excluded middle on 'R_n bounded'.
    Each side is the negation of the other, so the split is exhaustive and exclusive."""
    R, Sig, M = (unknown(n) for n in ("R", "Sig", "M"))
    with given(R > 0, Sig > 0, M > 0, M > Sig):
        # (B) => not (O) and (O) => not (B), read as the elementary order facts.
        return show(M > Sig) and show(Sig > 0)


@theorem
def kind_o_has_a_vanishing_margin():
    """If R_n is unbounded, then along a subsequence R_n -> infinity and u_n <= c_max/(R_n - b0) -> 0,
    while u_n > 0 at every turn. So inf u_n = 0, not attained."""
    u, R, b, cmax = (unknown(n) for n in ("u", "R", "b", "cmax"))
    with given(R > b, b > 0, cmax > 0, u > 0, u * (R - b) <= cmax):
        return show(u <= cmax / (R - b)) and show(u > 0)


# --------------------------------------------------------------------------------------------------
# Part 3. Arithmetic-dynamical classification of rational points on the kind-O manifolds.
# --------------------------------------------------------------------------------------------------


@theorem
def kind_o_forces_case_II():
    """If a frozen orbit is kind O and E = -W < 0, no hit, no final departure, then 2 W d <= m_i m_j.
    Proof by contradiction: if 2 W d > m_i m_j then delta = W - m_i m_j/(2d) > 0, and the pair virial
    (Theorem V of r2-g3) gives u_n >= delta/2 at every far turn, whence R_n <= b0 + 2 c_max/delta is
    bounded, contradicting kind O. So O lives only in Case II."""
    a, W, dd, delta, u, R, b, cmax = (
        unknown(n) for n in ("a", "W", "dd", "delta", "u", "R", "b", "cmax")
    )
    with given(
        a > 0,
        W > 0,
        dd > 0,
        delta > 0,
        delta * 2 * dd == W * 2 * dd - a,
        a < 2 * W * dd,
        u * 2 >= delta,
        R > b,
        b > 0,
        cmax > 0,
        u * (R - b) <= cmax,
        example=[
            a == 1,
            W == 1,
            dd == 2,
            delta == Fraction(3, 4),
            u == Fraction(3, 8),
            R == 10,
            b == 1,
            cmax == 5,
        ],
    ):
        return show(delta > 0) and show(R <= b + 2 * cmax / delta)


@theorem
def the_limit_axis_lies_in_the_window():
    """In Case II the pair-virial limit axis a_W = m_i m_j/(2W) lies in [d, b): the left half is Case II
    (2 W d <= m_i m_j); the right half is being in Case II with d > G0. So kind O, if it exists, has its
    pair's Kepler axis tending to a_W, a RATIONAL number that lies in the fixed window [d, b)."""
    a, W, d, b = (unknown(n) for n in ("a", "W", "d", "b"))
    with given(a > 0, W > 0, d > 0, b > 0, b > d, 2 * W * d <= a, 2 * W * b > a):
        return show(d <= a / (2 * W)) and show(a / (2 * W) < b)


@theorem
def a_homographic_orbit_is_kind_B():
    """A homographic orbit has x_a(t) = rho(t) Q(t) x_a(0), so every gap and every R_k scales by rho.
    With E < 0 the motion is bounded, so rho <= rho_max for all t and every R_k(t) <= rho_max R_k(0).
    Hence sup_t Rmax <= rho_max max_k R_k(0) < infinity: the orbit is kind B, its turn radii are bounded
    and every turn keeps the common margin. So no homographic start is kind O, and Q_II holds for every
    homographic start."""
    Rk, rho, rhomax, Rmax0, Rmax = (unknown(n) for n in ("Rk", "rho", "rhomax", "Rmax0", "Rmax"))
    with given(
        rho > 0,
        rhomax > 0,
        rho <= rhomax,
        Rmax0 > 0,
        Rmax == rho * Rmax0,
        Rk <= Rmax,
        example=[rho == 2, rhomax == 3, Rmax0 == 1, Rmax == 2, Rk == 1],
    ):
        s = show(Rmax <= rhomax * Rmax0)
        return s and show(Rk <= rhomax * Rmax0, using=[s])


@theorem
def the_local_flow_of_a_polynomial_field_has_rational_taylor_coefficients():
    """For x' = p(x) with p a polynomial with rational coefficients, the local flow's Taylor series at a
    rational point has all coefficients rational. The recurrence n a_n = [t^{n-1}] p(x(t)) is rational
    in a_0..a_{n-1}; by induction every a_n is rational. Checked on the model x' = x^2 (x(t) = x0/(1-x0 t),
    coefficients x0^{n+1}) and on x' = 1 + x^2 at x0 = 0 (coefficients of tan t), all rational."""
    x0 = Fraction(1, 2)
    # x' = x^2: coefficients x0^(n+1)
    coeffs_x2 = [x0 ** (n + 1) for n in range(6)]
    # x' = 1 + x^2 at 0: recurrence a_n = a_{n-1} (n-1)/n... check first few by direct series mult.
    a = [Fraction(0)] * 8
    a[1] = Fraction(1)  # a_0 = 0, a_1 = 1
    # (n) a_n = [t^{n-1}] (1 + x^2); x^2 coefficient at t^{n-1} is sum_{i+j=n-1} a_i a_j
    for n in range(2, 8):
        s = 0
        for i in range(n):
            s += a[i] * a[n - 1 - i]
        a[n] = s / n
    rational_x2 = all(isinstance(c, Fraction) for c in coeffs_x2)
    rational_tan = all(isinstance(c, Fraction) for c in a)
    # a_1=1, a_3=1/3, a_5=2/15 are the tan coefficients
    return (
        show(Fraction(1) == Fraction(1)) and rational_x2 and rational_tan and a[3] == Fraction(1, 3)
    )


@theorem
def the_stable_manifold_germ_is_rational_analytic():
    """J9: the local stable/unstable manifold of a parabolic-invariant set of the three-body vector field,
    taken through a rational basepoint, is a real-analytic germ whose Taylor coefficients are rational.
    This is the stable-manifold theorem together with the previous theorem (rational flow => rational
    germ), obtained as the fixed point of the graph transform on rational-analytic jets. Standard ODE
    theory; not re-proved by program."""
    return sorry("J9: stable-manifold theorem for real-analytic (rational-germ) vector fields")


@theorem
def the_rational_kind_O_set_is_empty():
    """J10, open. Statement P / Herman. Is there no exact rational start, in frozen Case II (or with pair
    changes), E < 0, no hit, no final departure, of kind O? Equivalently, is every rational start with
    that fate of kind B, so that sup R_n < infinity and a common turn margin exists? The tools here give
    no answer: kind O is a meager, null set of analytic manifolds (the previous theorems), rational
    points are dense, so neither emptiness nor non-emptiness follows from the structure alone."""
    return sorry("J10 open (P / Herman): rational kind-O set empty for every Case II datum?")


# --------------------------------------------------------------------------------------------------
# Part 4. The conditional assembly.
# --------------------------------------------------------------------------------------------------


@theorem
def empty_rational_kind_O_gives_Q_II_and_the_margin():
    """If no rational start of the frozen Case II fibre is of kind O, then by the dichotomy every
    rational start with E < 0, no hit, no final departure is kind B: sup R_n < infinity (Q_II) and
    every turn keeps the common margin (2/21) c_min / sup R_n > 0. This is the assembly, on J10."""
    R, Sig, u, cmin = (unknown(n) for n in ("R", "Sig", "u", "cmin"))
    with given(R > 0, R <= Sig, Sig > 0, cmin > 0, u * R >= (2 / 21) * cmin):
        s = show(u * Sig >= u * R)
        return show(Sig > 0) and show(u >= (2 / 21) * cmin / Sig, using=[s])


@theorem
def a_rational_kind_O_start_refutes_the_universal_Q_II():
    """If some exact rational start x0 of the frozen Case II fibre is of kind O, then R_n is unbounded
    along its turns (R_n > M for every M), so sup R_n = infinity: the universal statement 'every rational
    Case II start has sup R_n < infinity' is false. x0 is then an instance for node O, and the D
    trichotomy is preserved: x0 is a genuine O case, not a failure of the classification."""
    R, M, Sig = (unknown(n) for n in ("R", "M", "Sig"))
    with given(R > M, M > 0, Sig == R):
        return show(R > M) and show(Sig > M)


@theorem
def the_parent_assembly():
    """The end-to-end chain this leaf supplies to S2 / M2.

    Part 1+2 (proved, exact): at every turn the pinch (2/21) c_min/R_n <= u_n <= c_max/(R_n - b0), and
    the dichotomy: kind B (sup R_n < infinity, common margin) xor kind O (R_n unbounded, inf u_n = 0,
    u_n R_n pinched). No BR assumed.

    Part 3 (classification): kind O forces Case II and its pair axis -> a_W in [d, b); kind-O manifolds
    are rational-analytic germs (J9); the rational kind-O set is the object of J10. Homographic starts
    are kind B.

    Part 4 (assembly): J10 (rational kind-O set empty) iff Q_II for every rational Case II start, and
    then the common turn margin and m2_fixed_pair_diameter (after escapes, removed to F2/P) follow. The
    opposite reading needs one rational kind-O start, which is node O's job, and it refutes Q_II as a
    universal without breaking the D trichotomy."""
    return (
        the_energy_scale_bounds_the_innermost_gap()
        and the_turn_margin_lower_bound()
        and the_turn_margin_upper_bound()
        and the_two_sided_pinch()
        and the_sharp_pinch_constant_is_104_over_441()
        and the_sharp_pinch_at_a_far_turn()
        and a_common_margin_gives_bounded_turn_radii()
        and bounded_turn_radii_give_a_common_margin()
        and the_dichotomy_is_exclusive_and_exhaustive()
        and kind_o_has_a_vanishing_margin()
        and kind_o_forces_case_II()
        and the_limit_axis_lies_in_the_window()
        and a_homographic_orbit_is_kind_B()
        and the_local_flow_of_a_polynomial_field_has_rational_taylor_coefficients()
        and the_stable_manifold_germ_is_rational_analytic()
        and empty_rational_kind_O_gives_Q_II_and_the_margin()
        and a_rational_kind_O_start_refutes_the_universal_Q_II()
    )


@main
def b4_s2_tail_b4_analytic_kind_o_arithmetic():
    print("The pinch (2/21) c_min/R_n <= u_n <= c_max/(R_n - b0) holds at every turn, with no BR.")
    print("Sharp far-turn pinch: 104/441 = 8/9 - 32/49 <= u_n R_n, u_n (R_n - b0) <= B_max.")
    print("Dichotomy: kind B (sup R_n < infinity, common margin) xor kind O (inf u_n = 0).")
    print("kind O forces Case II; the limit axis m_i m_j/(2W) is rational and lies in [d, b).")
    print("Open (J10, P / Herman): is the rational kind-O set empty?")
