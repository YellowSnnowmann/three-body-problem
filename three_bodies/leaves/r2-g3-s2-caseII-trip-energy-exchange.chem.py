"""Leaf r2-g3-s2-caseII-trip-energy-exchange: what the step u_{n+1} - u_n can and cannot give in
the frozen Case II setting.

Setting (read, from r2-g3-s2-caseII-restated-trichotomy): total energy E is constant. At a turn
u = E_pair - E = Phi - K, and c/(21 R/2) <= u <= c/(R - b), c = m_k (m_i + m_j), R > S = max(S1, 6b).

What is shown here, exactly (algebra on unknowns, and one induction by `repeats`):

- u_{n+1} - u_n = E_pair(n+1) - E_pair(n) = -(change of the outer energy). A definition, not a law.
- A step-local sign law is impossible: the reversing symmetry turns a step with change D into a
  step with change -D (the algebra; the symmetry itself is a named sorry).
- Rate theorem. If |step| <= C u^3 (every step, compact passage included) and C u^2 <= 1/2, then
  u_n^-2 <= u_0^-2 + 6 C n. So u_n > 0 for ever and R_n = O(sqrt n), but inf u_n may be 0.
- Sharpness. The step -C u^3 is in that class and has u_n^-2 >= u_0^-2 + 2 C n, so u_n -> 0.
- Coboundary theorem. If the step is G(x_{n+1}) - G(x_n) with a state function |G| <= C u^3 and
  C u^2 <= 1/2, then u_n >= u_0 / 3 for all n. This is a margin.
- Without a state function, "coboundary" is empty: u_n - u_0 is always one.

Joins made by reading or by hand, which no program checks (each a `sorry` below):

- The reversing symmetry of the turn map, and u o rho = u.
- The leg residual and the compact passage are not controlled: the compact passage can change u by
  an amount only bounded by c/(S - b). That bound is shown here (algebra).
- The general exponent p of the rate theorem (here checked for p = 3 only).
- The twist-map candidate is refuted by reading (markdown, section 6), not by a program here.
- The open question itself, which is Q_II of r2-g3-s2-caseII-restated-trichotomy.

Sources: r2-g3-s2-caseII-restated-trichotomy.md (read in full), m2-frozen-reduces-to-M1.md (read in
full), r2-g2-m1-moser-trapping-planar.md sections 1 to 3 (read), r2-g2-m1-energy-adiabatic-defect.md
header (read), r2-g2-m1-planar-slow-reduction.md header (read), m1o-no-summable-shortcut.md
(read in full), m1o-reentry-same-pair-gap-floor.md header (read). Subtree H not read. No outside
paper. No float is used.
"""

from chemlean import *


@theorem
def the_step_is_the_pair_energy_change():
    """E is constant. u = Ep - E at each turn. So u' - u = Ep' - Ep, and the outer energy
    Eo = E - Ep (= K - Phi) changes by the opposite amount: u = -Eo."""
    E, Ep, Ep1 = (unknown(x) for x in ("E", "Ep", "Ep1"))
    u, u1, Eo, Eo1 = (unknown(x) for x in ("u", "u1", "Eo", "Eo1"))
    with given(u == Ep - E, u1 == Ep1 - E, Eo == E - Ep, Eo1 == E - Ep1):
        return show(u1 - u == Ep1 - Ep) and show(u == -Eo) and show(u1 - u == Eo - Eo1)


@theorem
def a_step_is_bounded_only_by_the_range_of_u():
    """At turns beyond S: 0 < u <= c/(S - b). So |u' - u| < c/(S - b). Nothing smaller follows
    for a step that contains a compact passage."""
    u, u1, c, S, b = (unknown(x) for x in ("u", "u1", "c", "S", "b"))
    with given(c > 0, b > 0, S > b, u > 0, u1 > 0, u * (S - b) <= c, u1 * (S - b) <= c,
        example=[u == 1, u1 == 1, c == 10, S == 11, b == 1]):
        return show(u1 - u < c / (S - b)) and show(u - u1 < c / (S - b))


@theorem
def reversal_turns_a_step_into_its_negative():
    """If a step takes u = a to u = b, its time reversal is a step from b to a. So the set of step
    values is symmetric: D and -D occur together. No law 'every step has D >= 0' unless D = 0."""
    a, b, D, Dr = (unknown(x) for x in ("a", "b", "D", "Dr"))
    with given(D == b - a, Dr == a - b):
        return show(Dr == -D) and show(D + Dr == 0)


@theorem
def a_one_signed_law_forces_zero_step():
    """If both a step and its reversed step satisfy D >= 0, then D = 0."""
    D, Dr = unknown("D"), unknown("Dr")
    with given(Dr == -D, D >= 0, Dr >= 0):
        return show(D == 0)


C, u, u1, x = (unknown(n) for n in ("C", "u", "u1", "x"))


@theorem
def the_cubic_step_loses_at_most_six_C_in_inverse_square():
    """u' >= u (1 - C u^2), 0 < C u^2 <= 1/2, u > 0, u' > 0 give 1/u'^2 <= 1/u^2 + 6 C.
    Equivalent to u^2 <= u'^2 (1 + 6 C u^2). Tight at C u^2 = 1/2."""
    with given(C > 0, u > 0, u1 > 0, C * u**2 <= 1 / 2, u1 >= u * (1 - C * u**2)):
        step1 = show(u1**2 >= u**2 * (1 - C * u**2) ** 2)
        step2 = show((1 - C * u**2) ** 2 * (1 + 6 * C * u**2) >= 1, using=[step1])
        return show(u**2 <= u1**2 * (1 + 6 * C * u**2), using=[step1, step2])


v, v1, n, s, K = (unknown(a) for a in ("v", "v1", "n", "s", "K"))
v0 = unknown("v0")


@theorem
def the_inverse_square_grows_at_most_linearly():
    """Induction. v_{n+1} <= v_n + K (K = 6 C) gives v_n <= v_0 + n K, with v = u^-2.
    So u_n >= (u_0^-2 + 6 C n)^(-1/2) > 0: the margin stays positive and R_n = O(sqrt n)."""
    with given(K >= 0, v0 >= 0):
        return repeats(
            [(v, v + s), (n, n + 1)],
            start=[(v, v0), (n, 0)],
            keeps=[n >= 0, v <= v0 + n * K],
            new=[s],
            each=[s <= K],
        )


@theorem
def the_extreme_step_is_in_the_class_and_has_cubic_loss_exactly():
    """u' = u (1 - C u^2) has |u' - u| = C u^3 and (for 0 < C u^2 < 1) 1/u'^2 >= 1/u^2 + 2 C."""
    with given(C > 0, u > 0, C * u**2 < 1, u1 == u * (1 - C * u**2)):
        return (
            show(u - u1 == C * u**3)
            and show(u1 > 0)
            and show(u1**2 * (1 + 2 * C * u**2) <= u**2)
        )


@theorem
def the_inverse_square_of_the_extreme_orbit_grows_at_least_linearly():
    """Induction. v_{n+1} >= v_n + 2 C gives v_n >= v_0 + 2 C n, so u_n -> 0 for the extreme orbit:
    the class |step| <= C u^3 has members with inf u = 0 (in the abstract class; not claimed for dynamics)."""
    with given(C > 0, v0 >= 0):
        return repeats(
            [(v, v + 2 * C + s), (n, n + 1)],
            start=[(v, v0), (n, 0)],
            keeps=[n >= 0, v >= v0 + n * 2 * C],
            new=[s],
            each=[s >= 0],
        )


g, g1, w, w1, G0, u0 = (unknown(a) for a in ("g", "g1", "w", "w1", "G0", "u0"))


@theorem
def a_state_coboundary_gives_a_margin():
    """With w = u - G (G a function of the turn state) constant along the orbit, |G| <= C u^3 and
    C u^2 <= 1/2 at every turn: u_n >= u_0 / 3.
    Steps: w_0 = u_0 - G_0 >= u_0 (1 - C u_0^2) >= u_0/2; u_n = w_0 + G_n >= w_0 - C u_n^3 so
    u_n (1 + C u_n^2) >= w_0, and 1 + C u_n^2 <= 3/2."""
    with given(
        C > 0, u > 0, u0 > 0, C * u**2 <= 1 / 2, C * u0**2 <= 1 / 2,
        g <= C * u**3, g >= -(C * u**3), G0 <= C * u0**3, G0 >= -(C * u0**3),
        w == u0 - G0, u == w + g,
        example=[C == 1, u == exact("1/2"), u0 == exact("1/2"), g == 0, G0 == 0, w == exact("1/2")],
    ):
        a = show(w >= u0 / 2)
        b = show(u * (1 + C * u**2) >= w, using=[a])
        return show(u >= u0 / 3, using=[a, b])


@theorem
def without_a_state_function_every_orbit_is_a_coboundary():
    """u_n - u_0 = sum of steps = G_n - G_0 with G_n := u_n - u_0. So 'the step is a coboundary' means
    nothing unless G is a function of the turn state with |G| <= C u^3. Here G_n is not small."""
    uu0, uu1, Gn = unknown("uu0"), unknown("uu1"), unknown("Gn")
    with given(Gn == uu1 - uu0):
        return show(uu1 - uu0 == Gn - 0)


@theorem
def the_kepler_map_stochasticity_exponent():
    """Model only. Outer period T ~ u^(-3/2), so dT/du ~ u^(-5/2). A kick of size u^3 gives
    dT/du * kick ~ u^(1/2) -> 0. Rate exponent 1/(p-1): p = 3 gives 1/2, p = 9/2 gives 2/7."""
    assert exact("-5/2") + 3 == exact("1/2")
    assert 1 / (3 - 1) == exact("1/2")
    assert 1 / (exact("9/2") - 1) == exact("2/7")
    return True


@theorem
def the_reversing_symmetry_of_the_turn_map():
    """rho Phi rho = Phi^-1 on the turn section, and u o rho = u (u depends on |q'|, |Q'| and the gaps)."""
    return sorry("hand: time reversal of the three-body flow; turns are fixed by reversal; consecutive turns stay consecutive")


@theorem
def the_rate_theorem_for_a_general_exponent():
    """|step| <= C u^p, p > 1, C u^(p-1) <= 1/2 gives u_n^-(p-1) <= u_0^-(p-1) + 2 (2^(p-1) - 1) C n,
    by convexity of (1 - x)^-(p-1) on [0, 1/2]. Checked above for p = 3 only."""
    return sorry("hand: convex chord bound (1-x)^-(p-1) <= 1 + 2 (2^(p-1) - 1) x on [0, 1/2], then induction as for p = 3")


@theorem
def the_compact_passage_exchange_is_a_state_coboundary():
    """The strong structural claim: for the full step (outward leg, compact passage, inward leg),
    u - G is invariant with |G| <= C u^3. Open. This is Q_II of r2-g3-s2-caseII-restated-trichotomy."""
    return sorry("open: Q_II. Nothing here shows it, and nothing here refutes it")
