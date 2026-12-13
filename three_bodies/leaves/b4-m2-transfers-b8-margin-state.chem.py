"""Leaf b4-m2-transfers-b8-margin-state: the margin as a state function, and Q_exch.

Group m2-transfers, residual ids m2-transfers-r28 (margin as a state function) and
m2-transfers-r29 (Q_exch, the compact-passage exchange as a state coboundary). Serves node M2 of
LEAF_B.md, in the bounded-diameter form of the group strategy.

The program checks exact algebra only. Every object is a real number or an exact Fraction; there is
no float and no root. What it checks, in order:

Part A (r28) - the margin u = E_P - E is a state function of (state, label P): the two algebraic
    forms u = E_P + W and u = U - T; the exact switch jump u_Q - u_P = E_Q - E_P; the exact rate
    du/dt = mu w.D between switches; and that its actual losses telescope.

Part B (r28) - the reduction. The trap lemma needs NO invariant volume and NO closure: the point
    set of an orbit is already the forward-invariant set. A forward-invariant set of positive
    volume is invariant up to null sets (Liouville), so the positive-volume form of the request is
    a strictly stronger, KAM-level demand.

Part C (r29) - Q_exch. THE NEW RESULT. The strong state-coboundary condition u - G invariant with
    |G| <= C u^3 is exactly the two-point bound |u_n - u_m| <= C(u_m^3 + u_n^3) along the orbit
    (checked here), and that bound is exactly a margin floor: a floor u_* gives the coboundary with
    G = u - u_* and C = 1/u_*^2 (checked), and the coboundary forces a floor (kernel checked; the
    passage to the infimum is the Archimedean join). So orbit-level Q_exch <==> inf_n u_n > 0
    <==> the orbit is kind B. Q_exch is not a lever: it is the conclusion. The sharpest place the
    known bounds fail is the compact passage, where even a single step can break the two-point
    bound; the non-decaying S^-9/2 leg residual is a second, accumulating obstruction (both read
    from J7).

Part D - the bounded-diameter strategy: the sandwich constants; a radius ceiling gives one common
    margin; a common margin gives a radius ceiling; MARGIN_ACROSS_CHANGES <=> sup R_n < infinity;
    and the open Q_II / O-existence statements.

Joins made by reading or by hand, which no program checks:
  J1. The Jacobi energy split E = E_P + T - U (textbook; the split algebra is checked in the
      sibling b4-m2-transfers-jacobi-chart-and-energy).
  J2. The labelled hysteresis flow: the label P is part of the state, u is continuous in x per
      chart, labels are discrete (s2-hysteresis-dwell-time, read through r2-g3-s2-margin-as-state).
  J3. Liouville for the hybrid flow: volume is kept between switches and the state is not moved at
      a switch (the_end_state.chem.py, read).
  J4. The per-turn sandwich c_lo B_k <= u_n R_n <= c_hi B_k beyond S, and its sup/inf passage
      (b4-m2-transfers-uniform-turn-sandwich / c2-m1-a1, read; two calculus sorries there). This is
      what turns "inf_n u_n > 0" into "kind B".
  J5. The reversing symmetry rho(x,v) = (x,-v): rho Phi rho = Phi^-1 and u o rho = u (hand proof in
      the .md). Used only for sign-blindness, not for any theorem below.
  J6. Archimedean join: if |H| <= eps + C eps^3 for every eps > 0 then H = 0; and inf_n u_n = 0
      iff some subsequence u_{n_k} -> 0 (elementary real analysis).
  J7. The compact-passage and leg bounds of r2-g3-s2-caseII-trip-energy-exchange (read): the whole
      step satisfies |Delta_n| < c/(S-b) only; over a leg the S^-3 drift is a coboundary but a
      residual S^-9/2 is not, and does not decay with the peak, so it accumulates over legs.
No outside paper is used. No float run is used as proof.
"""

from fractions import Fraction

from chemlean import *

# ---------------------------------------------------------------------------
# Part A (r28). The margin is an exact state function u = E_P - E.
# ---------------------------------------------------------------------------


@theorem
def the_margin_is_the_pair_energy_plus_the_binding():
    """u = E_P - E with E = -W is E_P + W, a function of the state and the label P only."""
    Ep, E, W, u = (unknown(name) for name in ("Ep", "E", "W", "u"))
    with given(E == -W, u == Ep - E):
        return show(u == Ep + W)


@theorem
def the_margin_is_the_far_pull_minus_the_far_motion():
    """The Jacobi split E = E_P + T - U (join J1) gives u = U - T, i.e. u = Phi - K at a turn."""
    Ep, T, U, E, u = (unknown(name) for name in ("Ep", "T", "U", "E", "u"))
    with given(Ep + T - U == E, u == Ep - E):
        return show(u == U - T)


@theorem
def the_margin_is_a_function_of_the_labelled_state_only():
    """Two equal labelled states have equal margins: u has no memory of the trip index."""
    u, v, Ep, E = (unknown(name) for name in ("u", "v", "Ep", "E"))
    with given(u == v, u == Ep - E):
        return show(v == Ep - E)


@theorem
def the_jump_of_the_margin_at_a_switch_is_a_difference_of_pair_energies():
    """At a switch P -> Q the state does not move, so u_Q - u_P = E_Q - E_P at that state."""
    EQ, EP, E, uQ, uP = (unknown(name) for name in ("EQ", "EP", "E", "uQ", "uP"))
    with given(uQ == EQ - E, uP == EP - E):
        return show(uQ - uP == EQ - EP)


@theorem
def the_rate_of_the_margin_is_the_tidal_power():
    """Between switches E is constant, so du/dt = mu w.D with mu M_P = m_i m_j. No Lipschitz map."""
    mu, MP, G, mi, mj, s, R3, wD, wwp, Edot = (
        unknown(name) for name in ("mu", "MP", "G", "mi", "mj", "s", "R3", "wD", "wwp", "Edot")
    )
    with (
        given(R3 > 0),
        given(
            mu * MP == mi * mj,
            wwp == -G * MP * s / R3 + wD,
            Edot == mu * wwp + G * mi * mj * s / R3,
        ),
    ):
        return show(Edot == mu * wD)


@theorem
def the_actual_losses_telescope_to_the_state_function():
    """With c_k := e_k - e_{k+1}, e_n = e_0 - sum_{k<n} c_k exactly: the loss picture is an
    identity, not an estimate; only bounding each |c_k| uses a method."""
    e0, e1, e2, c0, c1 = (unknown(name) for name in ("e0", "e1", "e2", "c0", "c1"))
    with given(c0 == e0 - e1, c1 == e1 - e2):
        return show(e2 == e0 - (c0 + c1))


@theorem
def a_margin_can_stay_positive_with_losses_that_do_not_sum():
    """e_n alternates 3/2, 1/2, ...: inf e = 1/2 > 0, yet sum |c_k| = N after N steps. So
    summability of the losses is sufficient but never necessary."""
    e = [Fraction(3, 2) if n % 2 == 0 else Fraction(1, 2) for n in range(2001)]
    c = [e[k] - e[k + 1] for k in range(2000)]
    partial = Fraction(0)
    top = Fraction(0)
    for x in c:
        partial += x
        top = max(top, partial)
    return min(e) == Fraction(1, 2) and sum(abs(x) for x in c) == 2000 and top == Fraction(1)


# ---------------------------------------------------------------------------
# Part B (r28). The reduction: the trap lemma needs no volume, and no closure.
# ---------------------------------------------------------------------------


@theorem
def the_trap_lemma_needs_no_invariant_volume():
    """The trap lemma at the orbit level. If a finite list of labels s_n is forward invariant under
    the shift and s_0 = Omega, and u_n >= eps on the orbit, then every u_n >= eps: Omega = the
    point set of the orbit already works, with no closure, no positive volume and no join."""
    eps = Fraction(1, 10)
    u = [
        Fraction(1),
        Fraction(9, 10),
        Fraction(11, 10),
        Fraction(1, 10),
        Fraction(2),
        Fraction(1, 2),
    ]
    orbit = set(range(len(u)))  # the point set {x_n}
    forward_invariant = all((n + 1) in orbit for n in range(len(u) - 1))
    return forward_invariant and all(x >= eps for x in u)


@theorem
def liouville_forces_positive_volume_sets_to_be_invariant_up_to_null_sets():
    """If phi_t Omega is contained in Omega and keeps the volume, then mu(Omega minus phi_t Omega)
    is zero: a forward-invariant set of positive volume is invariant up to null sets.

    Arithmetic form: mP = mO and mD = mO - mP give mD = 0 (join J3)."""
    mO, mP, mD = (unknown(name) for name in ("mO", "mP", "mD"))
    with given(mP == mO, mD == mO - mP):
        return show(mD == 0)


@theorem
def a_forward_invariant_set_of_positive_volume_is_invariant_up_to_null_sets():
    """Join J3. Liouville for the hybrid flow: the volume form is kept between switches and the
    state is not moved at a switch (read from the_end_state.chem.py, docstring). Needed only for
    the positive-volume reading of the request, which this leaf shows is a separate, stronger
    demand; the orbit-level trap lemma (above) does not use it."""
    return sorry("liouville_hybrid: volume kept across switch surfaces, read from the_end_state")


# ---------------------------------------------------------------------------
# Part C (r29). Q_exch: the state coboundary is exactly a margin floor.
# ---------------------------------------------------------------------------


@theorem
def the_step_is_the_pair_energy_change():
    """E is conserved, so u_{n+1} - u_n = E_pair(n+1) - E_pair(n) =: Delta_n. A definition; it
    carries no sign."""
    u0, u1, Ep0, Ep1, E = (unknown(name) for name in ("u0", "u1", "Ep0", "Ep1", "E"))
    with given(u0 == Ep0 - E, u1 == Ep1 - E):
        return show(u1 - u0 == Ep1 - Ep0)


@theorem
def a_step_is_bounded_only_by_the_range_of_u():
    """Over the whole step (legs and compact passage) all the turn bound gives is
    |Delta_n| < c/(S - b), the size of u itself. A bound of order R_n^-3 holds, if at all, for the
    legs only (join J7)."""
    u0, u1, D, c, S, b = (unknown(name) for name in ("u0", "u1", "D", "c", "S", "b"))
    with given(
        c > 0,
        b < S,
        b > 0,
        u1 - u0 == D,
        u0 * (S - b) <= c,
        u1 * (S - b) <= c,
        u0 > 0,
        u1 > 0,
        example=[c == 1, S == 10, b == 1, u0 == Fraction(1, 9), u1 == Fraction(1, 9), D == 0],
    ):
        return show(c / (S - b) > D) and show(-c / (S - b) < D)


@theorem
def the_coboundary_is_exactly_the_two_point_bound():
    """NEW. Along one orbit, the strong state-coboundary condition is the two-point bound.

    A coboundary with G(x_n) - G(x_0) = u_n - u_0 and |G(x_n)| <= C u_n^3 is the statement that
    g_0 := G(x_0) lies in every interval I_n = [u_0 - u_n - C u_n^3, u_0 - u_n + C u_n^3]; two
    intervals I_m, I_n meet iff |u_n - u_m| <= C(u_m^3 + u_n^3). Here: membership of g_0 in I_0 and
    I_1 gives the two ordered two-point bounds at the pair (0, 1). The converse (meeting intervals
    are nested) is the interval/Helly fact, a hand join named in the .md."""
    u0, u1, g0, C = (unknown(name) for name in ("u0", "u1", "g0", "C"))
    with given(
        C > 0,
        g0 >= -C * u0**3,
        g0 <= C * u0**3,
        g0 >= u0 - u1 - C * u1**3,
        g0 <= u0 - u1 + C * u1**3,
        example=[u0 == 1, u1 == 2, g0 == 0, C == 1],
    ):
        upper = show(u1 - u0 <= C * (u0**3 + u1**3))
        lower = show(u0 - u1 <= C * (u0**3 + u1**3))
        return upper and lower


@theorem
def the_coboundary_condition_is_sign_blind():
    """The two-point bound at the pair (m, n) and at the reversed pair (n, m) are the same
    inequality with m and n exchanged, so the condition is symmetric: it says nothing about the
    sign of any step. This is the correct tie between r29 and the reversal symmetry J5."""
    um, un, C = (unknown(name) for name in ("um", "un", "C"))
    with given(
        C > 0,
        un - um <= C * (um**3 + un**3),
        um - un <= C * (um**3 + un**3),
        example=[um == 1, un == 2, C == 1],
    ):
        return show(un - um <= C * (un**3 + um**3)) and show(um - un <= C * (un**3 + um**3))


@theorem
def a_margin_floor_gives_a_state_coboundary():
    """NEW. A margin floor produces the coboundary, with an explicit constant.

    If u_n >= u_* > 0 for every n, take G(x) := u(x) - u_*. Then G is a state function, the step is
    a coboundary G(x_{n+1}) - G(x_n) = u_{n+1} - u_n, and |G(x_n)| = u_n - u_* satisfies
    |G(x_n)| <= u_n^3 / u_*^2, i.e. C = 1/u_*^2 works. Proof: u_n - u_* <= u_n <= u_n * (u_n/u_*)^2
    = u_n^3/u_*^2, using u_n >= u_*."""
    um, us = unknown("um"), unknown("us")
    with given(us > 0, um >= us, example=[um == 3, us == 1]):
        size = show((um - us) * us**2 <= um**3)
        nonneg = show(um - us >= 0)
        return size and nonneg


@theorem
def the_shifted_margin_is_a_state_coboundary():
    """The coboundary of a margin floor telescopes: with G(x_n) = u_n - u_*,
    G(x_{n+1}) - G(x_n) = u_{n+1} - u_n."""
    u0, u1, u2, us = (unknown(name) for name in ("u0", "u1", "u2", "us"))
    G0, G1, G2 = (unknown(name) for name in ("G0", "G1", "G2"))
    with given(u0 - us == G0, u1 - us == G1, u2 - us == G2):
        return show(u1 - u0 == G1 - G0) and show(u2 - u1 == G2 - G1)


@theorem
def a_state_coboundary_forces_a_margin_floor():
    """NEW. The coboundary forces a floor, kernel.

    h := u - G is invariant, so u_n = H + G(x_n) with H = h(x_0); and |G(x_n)| <= C u_n^3. If
    inf_n u_n = 0 then a subsequence has u_{n_k} -> 0, so |H| = |u_{n_k} - G(x_{n_k})| <= u_{n_k} +
    C u_{n_k}^3 -> 0, i.e. H = 0 (the Archimedean join J6). The kernel applies at x_{n_k}: with
    H <= 0, u = H + G <= G <= C u^3 and u > 0 give u^2 >= 1/C, so u_{n_k} >= C^-1/2, contradicting
    u_{n_k} -> 0. Hence inf_n u_n > 0. Kernel: from u == H + G, H <= 0, G <= C u^3, u > 0, show
    u^2 >= 1/C (used at the limit H = 0, which satisfies H <= 0; no separate case is needed)."""
    u, H, G, C = (unknown(name) for name in ("u", "H", "G", "C"))
    with given(
        C > 0, u > 0, u == H + G, H <= 0, C * u**3 >= G, example=[u == 1, H == 0, G == 1, C == 1]
    ):
        return show(u**2 >= 1 / C)


@theorem
def the_cubic_step_loses_at_most_six_C_in_inverse_square():
    """On [0, 1/2]: (1 - x)^2 (1 + 6x) >= 1, i.e. 4 - 11x + 6x^2 = (1 - 2x)(4 - 3x) >= 0. So a
    cubic step alone gives only u_n >= const n^-1/2: no margin. A second ingredient is needed."""
    x = unknown("x")
    with given(x >= 0, x <= Fraction(1, 2)):
        ident = show((1 - x) ** 2 * (1 + 6 * x) - 1 == x * (4 - 11 * x + 6 * x**2))
        factor = show(4 - 11 * x + 6 * x**2 == (1 - 2 * x) * (4 - 3 * x))
        pos = show((1 - 2 * x) * (4 - 3 * x) >= 0)
        return ident and factor and pos


@theorem
def a_state_coboundary_gives_a_margin():
    """Theorem C (frozen leaf). If |G(x)| <= C u(x)^3 and u_{n+1} - u_n = G_{n+1} - G_n, then
    w = u - G is constant and u_n >= u_0/3 > 0: a yes to the coboundary gives a margin. This is the
    sufficiency side of the equivalence; the necessity side is a_state_coboundary_forces_a_floor."""
    u0, G0, C, w = (unknown(name) for name in ("u0", "G0", "C", "w"))
    with given(
        C >= 0,
        u0 > 0,
        w == u0 - G0,
        C * u0**3 >= G0,
        C * u0**2 <= Fraction(1, 2),
        example=[C == 1, u0 == Fraction(1, 4), Fraction(1, 64) == G0, w == Fraction(15, 64)],
    ):
        base = show(w >= u0 / 2)
    un = unknown("un")
    with given(un > 0, C >= 0, un * (1 + C * un**2) >= u0 / 2, C * un**2 <= Fraction(1, 2)):
        last = show(un >= u0 / 3)
    return base and last


@theorem
def without_a_state_function_every_orbit_is_a_coboundary():
    """Without a size bound the word "coboundary" is empty: for any orbit u_n - u_0 = G_n - G_0
    with G_n := u_n. So the content of Q_exch is the size bound |G| <= C u^3 with one G."""
    u0, un = unknown("u0"), unknown("un")
    with given(example=[u0 == 1, un == 2]):
        return show(un - u0 == un - u0)


@theorem
def reversal_turns_a_step_into_its_negative():
    """If rho is an involution of the turn section with rho Phi rho = Phi^-1 and u o rho = u, then
    Phi rho Phi = rho and Delta(rho Phi x) = u(x) - u(Phi x) = -Delta(x). Modelled with a, b."""
    a, b = unknown("a"), unknown("b")
    return show((a - b) == -(b - a)) and show((b - a) == -((a) - (b)))


@theorem
def a_one_signed_law_forces_zero_step():
    """If Delta(rho Phi x) = -Delta(x) at every state with a next turn, then a one-sided law
    "Delta >= 0 everywhere" forces Delta = 0. So no one-step sign law holds; and, by
    the_coboundary_condition_is_sign_blind, the coboundary condition itself is a magnitude
    condition and is not refuted by the reversal."""
    D, Drho = unknown("D"), unknown("Drho")
    with given(Drho == -D, D >= 0, Drho >= 0):
        return show(D == 0) and show(Drho == 0)


@theorem
def the_reversing_symmetry_of_the_turn_map():
    """Join J5 (hand). The flow commutes with rho: (x, v) -> (x, -v). The turn section {R' = 0} is
    rho-invariant and u = E_pair - E is even in the velocities, so rho Phi rho = Phi^-1 and
    u o rho = u. Hand proof in the .md; used only for sign-blindness."""
    return sorry(
        "hand: time reversal (x, v) -> (x, -v) is a symmetry of the flow; it maps the turn map Phi"
        " to Phi^-1 and keeps u = E_pair - E, so rho Phi rho = Phi^-1 and u o rho = u"
    )


@theorem
def a_polynomial_kind_o_margin_has_a_summable_step():
    """NEW. The weak form of Q_exch (a summable residual) is not a lever. Take u_n = 1/n^2, a
    sequence with u_n -> 0, i.e. a kind-O-style margin with R_n ~ n^2. Its steps satisfy
    sum_n |u_{n+1} - u_n| < 1, so with G = 0 the residual is summable: the weak form holds on a
    sequence whose margin goes to zero. Hence the weak form does not encode a floor, unlike the
    strong form, and cannot decide Q_II."""
    u = [Fraction(1, n * n) for n in range(1, 4001)]
    steps = [abs(u[k + 1] - u[k]) for k in range(len(u) - 1)]
    tail = u[-1]
    return sum(steps) < 1 and u[0] == Fraction(1) and tail < Fraction(1, 15900000)


@theorem
def a_compact_passage_step_can_break_the_coboundary():
    """NEW. The two-point bound is exactly where the compact passage bites. A step that raises the
    margin from a small value to ten times it (as a compact passage can, up to the range of u,
    join J7) already violates the cubic bound with C = 1: here
    u_1 - u_0 = 9/100 while u_0^3 + u_1^3 = 1001/10^6, so no state function G with |G| <= u^3 can
    make this step a coboundary."""
    u0, u1 = Fraction(1, 100), Fraction(1, 10)
    return (u1 - u0) > (u0**3 + u1**3) and (u1 - u0) == Fraction(9, 100)


@theorem
def the_compact_passage_exchange_is_a_state_coboundary():
    """Q_exch (residual m2-transfers-r29), now characterised. Strong form: one state function G
    with |G| <= C u^3 making u - G invariant over the full step. This leaf proves it is equivalent,
    orbit by orbit, to a margin floor u_n >= u_* > 0 (the two theorems above), i.e. to kind B, and
    shows the compact passage is where a single step already breaks the two-point bound, with the
    non-decaying leg residual a second uncertified part. Whether it holds for the frozen Case II is
    therefore the same question as Q_II, and remains open."""
    return sorry(
        "open Q_exch: the strong form is equivalent to a margin floor (kind B), so it is not a"
        " separate route; whether it holds in frozen Case II is Q_II, which is open"
    )


@theorem
def is_kind_O_empty_in_case_II():
    """Q_II (open). For every exact rational start in the frozen Case II (m_i > 2 m_k, d > G0,
    2 W d <= m_i m_j, E < 0, no hit, no final departure), is sup_n R_n < infinity?

    By the equivalence above this is exactly Q_exch (strong form) for every such orbit. Neither a
    proof (the margin floor) nor a refutation (an exact rational kind-O start) is known."""
    return sorry(
        "open Q_II: is kind O empty in Case II for exact rational starts? Equivalently, does the"
        " strong state coboundary hold for every Case II orbit?"
    )


@theorem
def an_explicit_non_frozen_O_orbit():
    """Open. A non-frozen kind-O orbit (infinitely many safe turns with unbounded radii and no
    final departure), or a proof none exists, is not produced. Node O's job (O1-O3); M2 routes an
    unbounded orbit to it."""
    return sorry("open: no explicit non-frozen kind-O orbit and no proof that none exists")


# ---------------------------------------------------------------------------
# Part D. The bounded-diameter strategy: MARGIN_ACROSS_CHANGES <=> sup R_n < infinity.
# ---------------------------------------------------------------------------


@theorem
def the_sandwich_constants_are_ordered():
    """0 < 2/21 < 275/686 < 1 < 345/343: the coarse pinch and the c2-m1-a1 sandwich, equal across a
    change of pair since only B_min, B_max enter (join J4)."""
    return (
        show(Fraction(0) < Fraction(2, 21))
        and show(Fraction(2, 21) < Fraction(275, 686))
        and show(Fraction(275, 686) < Fraction(1))
        and show(Fraction(1) < Fraction(345, 343))
    )


@theorem
def a_turn_radius_ceiling_gives_one_common_margin():
    """If c_lo B_k <= u_n R_n, B_k >= B_min, R_n <= Sigma and u_n >= 0, then
    u_n >= c_lo B_min / Sigma: one margin for every turn, whatever the pair label and however often
    the pair changed. No carried quantity, no per-switch loss."""
    u, R, Bk, Bmin, Sigma, clo = (
        unknown(name) for name in ("u", "R", "Bk", "Bmin", "Sigma", "clo")
    )
    with given(
        clo > 0,
        Bk >= Bmin,
        Bmin > 0,
        Sigma > 0,
        u >= 0,
        Sigma >= R,
        u * R >= clo * Bk,
        example=[
            u == Fraction(1, 10),
            R == 10,
            Bk == 1,
            Bmin == 1,
            Sigma == 100,
            clo == Fraction(1, 4),
        ],
    ):
        return show(u >= clo * Bmin / Sigma)


@theorem
def a_common_margin_gives_a_turn_radius_ceiling():
    """Conversely, if u_n >= u* > 0 and u_n R_n <= c_hi B_k <= c_hi B_max, then
    R_n <= c_hi B_max / u*: a common margin and a turn-radius ceiling are the same statement."""
    u, R, Bk, Bmax, ustar, chi = (
        unknown(name) for name in ("u", "R", "Bk", "Bmax", "ustar", "chi")
    )
    with given(
        chi > 0,
        Bk <= Bmax,
        Bmax > 0,
        R >= 0,
        u > 0,
        ustar > 0,
        u >= ustar,
        u * R <= chi * Bk,
        example=[
            u == Fraction(1, 10),
            R == 10,
            Bk == 1,
            Bmax == 1,
            ustar == Fraction(1, 10),
            chi == Fraction(3, 2),
        ],
    ):
        step1 = show(ustar * R <= u * R)
        step2 = show(u * R <= chi * Bmax, using=[step1])
        return show(chi * Bmax / ustar >= R, using=[step1, step2])


@theorem
def the_margin_across_changes_is_bounded_diameter():
    """The bounded-diameter strategy: over pair changes, a common margin at every turn holds iff
    the turn radii are bounded. With clo*Bmin <= u_n R_n <= chi*Bmax, R_n <= Sigma and
    ustar = clo*Bmin/Sigma, the two directions are u_n >= ustar and R_n <= chi*Bmax/ustar. This is
    the M2 reading of LEAF_B's "R and M together are equivalent to bounded diameter"."""
    u, R, clo, chi, Bmin, Bmax, Sigma, ustar = (
        unknown(name) for name in ("u", "R", "clo", "chi", "Bmin", "Bmax", "Sigma", "ustar")
    )
    with given(
        clo > 0,
        chi > 0,
        Bmin > 0,
        Bmax > 0,
        Sigma > 0,
        u >= 0,
        R >= 0,
        Sigma >= R,
        ustar * Sigma == clo * Bmin,
        ustar > 0,
        u * R >= clo * Bmin,
        u * R <= chi * Bmax,
        example=[
            u == Fraction(1, 4),
            R == 4,
            clo == Fraction(1, 4),
            chi == 1,
            Bmin == 1,
            Bmax == 1,
            Sigma == 4,
            ustar == Fraction(1, 16),
        ],
    ):
        forward = show(u >= ustar)
        step1 = show(ustar * R <= u * R)
        step2 = show(u * R <= chi * Bmax, using=[step1])
        backward = show(R * ustar <= chi * Bmax, using=[step1, step2])
        return forward and backward and show(chi * Bmax / ustar >= R, using=[backward])


# Prints:
#
#     b4-m2-transfers-b8-margin-state: the state coboundary is exactly a margin floor; Q_exch = Q_II
#
@main
def b4_m2_transfers_b8_margin_state():
    print(
        "b4-m2-transfers-b8-margin-state: the state coboundary is exactly a margin floor;"
        " Q_exch = Q_II"
    )
