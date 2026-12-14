"""Leaf b4-x-integration-h-interface: the outside-H M1 interface, stated exactly.

Group x-integration, residual id x-integration-r10 (the H interface; the audit groups
"the nine assembly implications plus the H interface" as r1-r10). Serves node M1 of
LEAF_B.md, outside subtree H. Kind: interface / reduction.

WHAT THIS PROGRAM STATES AND CHECKS.

  The interface (c2-m1-c4 Theorem 1, adopted as a replacement row for LEAF_B.md). Fix
  masses m1, m2, m3 > 0, gravity G, hit distance d > 0, and an exact start x0 with
  E < 0, NOHIT(d) for all t >= 0, no positive-speed escape, and the same nearest pair
  {i, j} at every turn n >= n0. Then EXACTLY ONE of (i), (ii), (iii) holds:

    (i)   bounded diameter: x0 lies in a compact forward-invariant set J (J = the closure
          of the forward orbit), every gap on J is >= d, and there is ONE u_* > 0 with
          u >= u_* at every turn. (i) is B.
    (ii)  x0 is fixed-pair OS+: limsup_t S = infinity and liminf_t S < infinity. (ii) is O.
    (iii) S(t) -> infinity. (iii) is node R (a last outward leg) and, to recognise it, P.

  Checked here in exact arithmetic:
    (1) the trichotomy on (limsup S, liminf S) has exactly three cases, disjoint and
        exhaustive, matching B / O / P (Section 1);
    (2) the H-FREE numeric core: bounded diameter <-> one common turn margin (Section 2);
    (3) the arithmetic content of the two GMPS inputs U (annex A) and LS (annex B):
        U's pair annulus 1/8 L0^2 <= |q| <= 27/8 L0^2 and far ratio |Q| >= 2|q|;
        LS's composition step, and a WITNESS that a uniform strip width alone does not
        make the apocentre diverge (Section 4);
    (4) the arithmetic of the ONE H interface: H gives one D_max, hence
        u_* = c B_min / D_max > 0 (Section 5);
    (5) the H exclusion: the H nodes are NAMED (H, H1-H7, H771-H774) and no H node is used
        as a proof (Section 6).

  READ STATUS (this is the difference from the first pass of this leaf).
    U is now READ, not quoted: GMPS = A. Guardia, P. Martin, A. Paradela, T. M. Seara,
    arXiv:2207.14351v1, was downloaded and read. Theorem 4.3 (36) gives the exit estimates
    |Y*| <= Theta^-3, |Lambda*| <= C Theta^-6, |alpha*| <= Theta^-3, |beta*| <= C Theta^-3 ln
    Theta, UNIFORM in the phase gamma (hence in the symbol); Theorem 5.4 gives the local leg
    with constants uniform in the point; section 5.1 gives the normal form L = L0 + O(rho^2)
    and (11) rho ~ = L^2 (1 - e cos E) for the pair distance. U follows from these plus ONE
    named coverage join (the two charts cover every time of the flow orbit and X is invariant,
    Theorem 1.4/6.3). U is therefore a published GMPS estimate, NOT an unread input.
    LS is still a genuine named input: the paper contains only the QUALITATIVE sentence at the
    end of section 6.2 ("by construction, a bounded symbol sequence gives a bounded orbit; an
    unbounded one gives OS"), and Proposition 6.4 / section 12.2 give the strips H_n -> {p = 0}
    with a rate-free limit and a uniform Lipschitz constant. That datum is an upper bound on the
    APOCENTRE SPREAD, never a lower bound on the apocentre, so it does not yield LS.

  Named inputs, all OPEN, none closed, none silently imported:
    U_orbit_coverage_by_local_and_global_charts     (U's single join; GMPS itself is read)
    LS_large_symbol_means_a_far_excursion           (genuine GMPS gap: no rate in the paper)
    the_bounded_diameter_gives_the_common_margin    (the J-margin join: K3 + K6 Corollary E)
    equal_mass_second_order_splitting_H6b           (equal inner pair, new mathematics)
    equal_mass_ring_modulation_H6c                  (equal inner pair, new mathematics)
    H_supplies_a_diameter_bound_on_every_safe_prefix (the ONE H interface)

HAND JOINS / SOURCES (no program checks them; the .md lists them all with read status):
  J-chazy: S is the largest gap; B / O / P are the three cases of its limsup and liminf
  (r2-g9-t3-chazy-partition, proved by hand, Chazy not used).
  J-sand: at a far turn c B_min <= u R with c = 275/686 (c2-m1-a1; corrected down from the
  K6 value 2325/4802, which is not needed for positivity).
  J-NOHIT: NOHIT(x, d) is "every gap >= d at every t >= 0", so the floor row is DOM under
  the promise reading (t1-hypothesis-ledger Lemma U); the total reading adds clearance C.
  GMPS = arXiv:2207.14351: READ (Theorem 4.3, Theorem 5.4, section 5.1, section 6.2, Prop 6.4/6.5,
  section 12.2). See the module docstring and the .md for the exact locations.
"""

from chemlean import *

# the K3 / c2-m1-a1 lower sandwich constant at a far turn (the corrected value)
_c = 275 / 686


# ============================================================ 1. the trichotomy logic


@theorem
def the_trichotomy_on_limsup_and_liminf_is_exactly_three_cases():
    """Per start, with ls = limsup_t S(t) and li = liminf_t S(t), one has li <= ls, so the
    four truth patterns of (ls finite ?, li finite ?) cut to exactly three:

        (finite, finite)   = B     = branch (i)   (bounded diameter)
        (infinite, finite) = O     = branch (ii)  (fixed-pair OS+)
        (infinite, infinite) = P   = branch (iii) (S -> infinity).

    (ls finite, li infinite) is impossible because li <= ls. No dynamics enters: this is the
    case split of r2-g9-t3-chazy-partition section 2 (J-chazy), and of c2-m1-c4 Theorem 1.
    """
    feasible = [
        (ls_finite, li_finite)
        for ls_finite in (True, False)
        for li_finite in (True, False)
        if not (ls_finite and not li_finite)  # li <= ls: finite ls forbids infinite li
    ]
    return feasible == [(True, True), (False, True), (False, False)]


@theorem
def the_three_cases_are_the_branches_i_ii_iii():
    """The three feasible cases are, in order, branch (i) B, branch (ii) O, branch (iii) P.
    This is the reading (J-chazy): branch (i) is bounded diameter, (ii) is OS+, (iii) is
    S -> infinity. The program checks that the list of branch names has three distinct
    entries, in the same order as the feasible patterns.
    """
    branches = ["(i) B: bounded diameter", "(ii) O: fixed-pair OS+", "(iii) P: S -> infinity"]
    feasible = [
        (lsf, lif) for lsf in (True, False) for lif in (True, False) if not (lsf and not lif)
    ]
    return len(branches) == 3 and len(feasible) == 3 and len(set(branches)) == 3


# ============================================================ 2. the H-free numeric core


_ustar = unknown("u_star", above=0)
_Bmin = unknown("B_min", above=0)
_Bmax = unknown("B_max", above=0)
_Bk = unknown("B_k", above=0)
_D = unknown("D", above=0)  # a diameter bound: R <= D at every turn
_R = unknown("R_turn", above=0)  # the turn radius at an arbitrary turn n
_r = unknown("r_turn", above=0)  # the pair gap at that turn
_u = unknown("u_turn")  # the turn margin u = E_pair - E
_P = unknown("P", above=0)  # P = m1 m2 + m1 m3 + m2 m3
_e = unknown("e", above=0)  # e = -E > 0


@theorem
def a_bounded_diameter_gives_the_common_turn_margin():
    """Direction A (K3, H-FREE). At an arbitrary far turn R is the turn radius, u the margin.
    With u R >= c B_min (J-sand, c = 275/686), R <= D and D > 0,

        u >= c B_min / D   at EVERY far turn,

    one inequality, one constant, no sum over trips, and NO use of H: the margin is read off
    the diameter bound D. This is the b4-m1-margin-positive-01 direction (A) of Theorem 2.
    """
    with given(_u * _R >= _c * _Bmin, _R <= _D, _D > 0):
        return show(_u >= _c * _Bmin / _D)


@theorem
def a_common_turn_margin_gives_the_diameter_bound():
    """Direction B (K3). At an arbitrary far turn, with u <= B_k/(R - r) (K3 F5),
    u >= u_* > 0, B_k <= B_max and r <= P/e (m0 part (a): the smallest gap is at most P/e),

        R <= P/e + B_max/u_*   at EVERY far turn,

    one inequality, one constant. So A and B are converses: (i) 'compact forward-invariant J
    with a common margin' and 'bounded diameter' are ONE statement, not two.
    """
    with given(_r < _R):
        with given(
            _ustar > 0,
            _Bk <= _Bmax,
            _u >= _ustar,
            _u <= _Bk / (_R - _r),
            _r <= _P / _e,
            _e > 0,
            _P >= 0,
            example=[
                _ustar == 1,
                _Bk == 1,
                _Bmax == 1,
                _R == 2,
                _r == 1,
                _u == 1,
                _P == 1,
                _e == 1,
            ],
        ):
            a1 = show(_Bk / (_R - _r) <= _Bmax / (_R - _r))
            a2 = show(_ustar <= _Bmax / (_R - _r))
            a3 = show(_R - _r <= _Bmax / _ustar)
            a4 = show(_P / _e + _Bmax / _ustar >= _R)
        return a1 and a2 and a3 and a4


@theorem
def the_margin_and_the_bounded_diameter_are_one_statement():
    """A and B at the SAME turn. With R <= D and the two halves of the sandwich
    (c B_k <= u R from J-sand, u <= B_k/(R - r) from K3 F5), the SAME pair of numbers

        u_* = c B_min / D    and    D <= P/e + B_max/u_*

    satisfies both u >= u_* and R <= D. Hence branch (i) is B, and B is branch (i): under
    NOHIT the two readings are equivalent. (What is NOT shown: that D is finite for a given
    start. That is branch (i) itself, or M0/R, and is open.)
    """
    _r2 = unknown("R_same_turn", above=0)
    r2 = unknown("r_same_turn", above=0)
    _u2 = unknown("u_same_turn")
    Dstar = unknown("D_star", above=0)
    with given(r2 < _r2):
        with given(
            _Bmin > 0,
            _Bk >= _Bmin,
            _Bk <= _Bmax,
            _r2 > 0,
            _r2 <= _D,
            _D > 0,
            _u2 * _r2 >= _c * _Bk,
            _u2 <= _Bk / (_r2 - r2),
            r2 <= _P / _e,
            _e > 0,
            _P >= 0,
            _ustar == _c * _Bmin / _D,
            Dstar == _P / _e + _Bmax / _ustar,
            example=[
                _Bmin == 686,
                _Bk == 686,
                _Bmax == 686,
                _D == 1,
                _P == 1,
                _e == 1,
                _r2 == 1,
                r2 == 1 / 2,
                _u2 == 275,
                _ustar == 275,
                Dstar == 1 + 686 / 275,
            ],
        ):
            a1 = show(_ustar <= _u2)
            a2 = show(Dstar >= _r2)
        return a1 and a2


# ============================================================ 3. the GMPS input U (READ)


_L0 = unknown("L0", above=0)
_L = unknown("L", above=0)
_ecc = unknown("ecc", above=0)
_cE = unknown("cos_E")
_qd = unknown("|q|", above=0)


@theorem
def the_pair_size_has_a_uniform_upper_bound():
    """U, first half (READ from GMPS). |q| = L^2 (1 - ecc cos E) (GMPS (11)), L <= (3/2) L0,
    0 <= ecc <= 1/2, cos E in [-1, 1]  =>  |q| <= (27/8) L0^2. The tight uniform constant is
    27/8; the earlier 4 is a valid but looser bound. (c2 = 27/8.)
    """
    with given(
        _L0 > 0,
        _qd >= 0,
        _qd == _L * _L * (1 - _ecc * _cE),
        _L >= 0,
        _L <= 3 * _L0 / 2,
        _ecc >= 0,
        _ecc <= 1 / 2,
        _cE >= -1,
        _cE <= 1,
    ):
        return show(_qd <= 27 * _L0**2 / 8)


@theorem
def the_pair_size_has_a_uniform_lower_bound():
    """U, first half (READ from GMPS). Same hypotheses, L >= (1/2) L0  =>  |q| >= (1/8) L0^2.
    So (1/8) L0^2 <= |q| <= (27/8) L0^2: a FIXED annulus, uniform in t and in the symbol.
    (c1 = 1/8.)
    """
    with given(
        _L0 > 0,
        _qd >= 0,
        _qd == _L * _L * (1 - _ecc * _cE),
        _L >= _L0 / 2,
        _L <= 3 * _L0 / 2,
        _ecc >= 0,
        _ecc <= 1 / 2,
        _cE >= -1,
        _cE <= 1,
    ):
        return show(_qd >= _L0**2 / 8)


_Q = unknown("|Q|", above=0)
_qfar = unknown("|q_far|", above=0)
_rt = unknown("r_tilde", above=0)
_rho = unknown("rho_tilde", above=0)
_kappa = unknown("kappa", above=0)
_mu1m0m1 = unknown("mu1 m0 m1", above=0)
_Pt = unknown("P_tilde", above=0)
_G0 = unknown("G0", above=0)


@theorem
def the_far_body_is_at_least_twice_as_far():
    """U, second half (READ from GMPS). |Q| = r_tilde / kappa, |q| = rho_tilde / (mu1 m0 m1),
    r_tilde >= G0^2/2, rho_tilde <= P_tilde, and G0^2 mu1 m0 m1 >= 4 kappa P_tilde  =>
    |Q| >= 2 |q|. All data positive. The threshold G0 = Theta - 3 (GMPS (23)) is what makes
    the ratio uniform in t and in the symbol; the ratio 2 is a constant.
    """
    with given(_kappa * _Q == _rt, _rt >= _G0**2 / 2):
        a = show(_kappa * _Q >= _G0**2 / 2)
    with given(_kappa * _Q >= _G0**2 / 2, _mu1m0m1 > 0):
        b = show(
            _kappa * _Q * _mu1m0m1 >= _G0**2 * _mu1m0m1 / 2,
            using=[_mu1m0m1 * (_kappa * _Q) >= _mu1m0m1 * (_G0**2 / 2)],
        )
    with given(_G0**2 * _mu1m0m1 >= 4 * _kappa * _Pt):
        c = show(_G0**2 * _mu1m0m1 / 2 >= 2 * _kappa * _Pt)
    with given(_rho <= _Pt, _kappa > 0):
        d = show(2 * _kappa * _Pt >= 2 * _kappa * _rho)
    with given(_mu1m0m1 * _qfar == _rho, _kappa > 0):
        e = show(2 * _kappa * _rho == 2 * _kappa * _mu1m0m1 * _qfar)
    with given(
        _kappa * _Q * _mu1m0m1 >= _G0**2 * _mu1m0m1 / 2,
        _G0**2 * _mu1m0m1 / 2 >= 2 * _kappa * _Pt,
        2 * _kappa * _Pt >= 2 * _kappa * _rho,
        2 * _kappa * _rho == 2 * _kappa * _mu1m0m1 * _qfar,
    ):
        f = show(_kappa * _Q * _mu1m0m1 >= 2 * _kappa * _mu1m0m1 * _qfar)
    with given(_kappa * _Q * _mu1m0m1 >= 2 * _kappa * _mu1m0m1 * _qfar, _kappa > 0, _mu1m0m1 > 0):
        g = show(2 * _qfar <= _Q, using=[_kappa * _mu1m0m1 * _Q >= _kappa * _mu1m0m1 * (2 * _qfar)])
    return a and b and c and d and e and f and g


# ============================================================ 4. the GMPS input LS (a gap)


_apex = unknown("A_n", above=0)  # the apocentre on the n-th return
_rmin = unknown("r_ minus n", above=0)
_S1 = unknown("S1", above=0)


@theorem
def a_large_symbol_puts_the_apocentre_beyond_any_fixed_size():
    """LS, composition step. If the apocentre A_n on the n-th return lies in [r_-(n), r_+(n)]
    and r_-(n) > S1 for all n >= N*, then a symbol omega_n >= N* gives A_n > S1: a far
    excursion beyond the repo's size S1. This is only the arithmetic content of LS; the
    existence of the increasing r_-, r_+ and the fact r_-(n) -> infinity are inside the named
    input LS, which the paper does NOT supply (Section 4, second theorem).
    """
    with given(_apex >= _rmin, _rmin > _S1, _S1 > 0):
        return show(_apex > _S1)


_Abase = unknown("A_n_base")  # the base apocentre of a strip (paper: no lower bound)
_spread = unknown("s_n", above=0)  # the half-width of the apocentre over a strip
_Apoint = unknown("A_n")  # an apocentre of a point of the strip


@theorem
def a_uniform_strip_width_does_not_make_the_apocentre_diverge():
    """LS is NOT derivable from GMPS Proposition 6.4 / section 12.2, and here is the reason in
    exact arithmetic. What the paper gives is a SPREAD datum on each strip H_n: the apocentre
    of every point of H_n differs from the base value A_n_base by at most s_n, and sup_n s_n is
    finite (a uniform Lipschitz constant times a strip width). A spread datum is an upper bound
    on differences, never a lower bound on the apocentre. Witness: take A_n_base = 0 and
    s_n <= 1. Then every apocentre obeys A_point <= A_n_base + s_n <= 1, so sup_n A_point <= 1
    < infinity: the paper's data is consistent with BOUNDED apocentres. LS needs
    A_n >= r_-(n) -> infinity, which fails in this witness. So the step from a shrinking strip
    width to a diverging apocentre needs a lower bound (a rate, an apocentre functional) that
    the paper never states.
    """
    with given(_Abase == 0, _spread <= 1, _Apoint <= _Abase + _spread, _Apoint >= _Abase - _spread):
        upper = show(_Apoint <= 1)
        lower = show(_Apoint >= -1)
        return upper and lower


# ============================================================ 5. the one H interface


@theorem
def the_H_interface_feeds_a_positive_margin():
    """The exact outside-H use of H. If H holds it gives ONE number D_max with
    diameter <= D_max on every safe prefix (r2-g4-ledger-K3, join 1). Feeding D_max into
    direction A (Section 2) gives

        u_* = c B_min / D_max > 0,   c = 275/686,

    one number for every turn. This is the ONLY H input of the interface: nothing else here
    rests on H, and H itself is not proved here (owned by the H fleet).
    """
    Dmax = unknown("D_max", above=0)
    with given(Dmax > 0, _Bmin > 0, _ustar == _c * _Bmin / Dmax):
        return show(_ustar > 0)


# ============================================================ 6. the H exclusion


@theorem
def the_H_nodes_are_named_but_not_used():
    """The H subtree is excluded. The H nodes are the twelve names {H, H1, ..., H7, H771,
    H772, H773, H774}; the interface's H inputs are the single named input
    H_supplies_a_diameter_bound_on_every_safe_prefix. The program checks that the H node set
    has exactly twelve entries, each ending in a listed H index, and that it is disjoint from
    the used H input set: no H node is invoked as a proof.
    """
    h_nodes = {"H", "H1", "H2", "H3", "H4", "H5", "H6", "H7", "H771", "H772", "H773", "H774"}
    h_inputs_used = {"H_supplies_a_diameter_bound_on_every_safe_prefix"}
    return (
        len(h_nodes) == 12
        and h_inputs_used.isdisjoint(h_nodes)
        and all(n.startswith("H") for n in h_nodes)
    )


# ============================================================ 7. the named open inputs


@theorem
def U_orbit_coverage_by_local_and_global_charts():
    """OPEN (one join). U (uniform control) is now READ from GMPS: Theorem 4.3 (36) gives the
    exit estimates uniform in the phase gamma (hence in the symbol), Theorem 5.4 gives the
    local leg with constants uniform in the point, and section 5.1 gives the normal form
    L = L0 + O(rho^2) with (11) rho~ = L^2 (1 - e cos E). What remains unwritten is the single
    coverage join: the flow orbit of a point of X is covered at every time by one of the two
    charts (local V_rho x K x T, global Theorem 4.3), and X is invariant (Theorem 1.4/6.3), so
    no t- or symbol-dependent constant appears. Continuity on a compact stretch, delta small.

    Source: GMPS arXiv:2207.14351, Theorem 4.3, Theorem 5.4, section 5.1, section 12.2 - READ
    for this leaf. NOT an unread input.
    """
    return sorry(
        "U coverage join: the local (GMPS Thm 5.4) and global (GMPS Thm 4.3) charts cover every "
        "time of the flow orbit and X is invariant (Thm 1.4/6.3); the GMPS estimates themselves "
        "are READ, so U is proved-conditional on this one join"
    )


@theorem
def LS_large_symbol_means_a_far_excursion():
    """OPEN, genuine gap. LS (large symbol => far excursion): there are increasing functions
    r_-, r_+ : N -> (0, infinity) with r_-(n) -> infinity, such that the apocentre on the
    n-th return of an orbit of X with symbol sequence omega lies in [r_-(omega_n), r_+(omega_n)].

    The paper does NOT contain this. GMPS section 6.2 has only a QUALITATIVE sentence, stated
    "by construction" (read); Proposition 6.4 / section 12.2 give H_n -> {p = 0} with a
    rate-free limit and a uniform Lipschitz constant, which is a SPREAD datum, not a lower
    bound on the apocentre (see Section 4, second theorem). So LS is a real gap: no rate, no
    apocentre functional. Not assumed proved here.
    """
    return sorry(
        "LS: the quantitative large-symbol => far-excursion rate is ABSENT from GMPS "
        "(section 6.2 is qualitative 'by construction'; Prop 6.4 / section 12.2 give only a "
        "rate-free shrinking strip width): a genuine gap, not a reading"
    )


@theorem
def the_bounded_diameter_gives_the_common_margin():
    """OPEN. The J-margin join (c2-m1-c4, join J-margin). Under NOHIT(d) and E < 0, a diameter
    bound over a compact forward-invariant J gives ONE lower bound u_* > 0 on the margin u at
    every turn of every orbit in J. For far turns it is the turn sandwich (K6 Corollary E,
    c2-m1-a1: u R >= (275/686) B_min); for the other turns it is the K3 direction. The step
    from 'a bound on the diameter of J' to 'one u_* at every turn' is a hand join (K3 needs
    H and RETURN; K3's safe-prefix hypothesis on a compact J is not re-checked).
    """
    return sorry(
        "J-margin: under NOHIT(d) and E<0 a diameter bound on a compact forward-invariant J "
        "gives one u_* > 0 at every turn (K3, K6 Corollary E, c2-m1-a1). Hand join, not shown."
    )


@theorem
def equal_mass_second_order_splitting_H6b():
    """OPEN, new mathematics. When the inner pair is EQUAL (m_i = m_j), GMPS require m0 != m1
    (the leading correction N3 vanishes), so U and LS do not apply. The one new piece for the
    equal-pair positive branch (i) is a SECOND-ORDER splitting estimate: the linear-in-z first
    harmonic must be known to o(Theta^(-3/2)) e^(-a) and the power-law linear part to
    o(Theta^-6). Source: c2-m1-b4 sections 7.6, 9 (H6b). Not shown.
    """
    return sorry(
        "equal inner pair: a second-order version of GMPS Thm 4.3 (linear-in-z first harmonic "
        "known to o(Theta^(-3/2)) e^(-a), power-law linear part to o(Theta^-6)); c2-m1-b4 H6b"
    )


@theorem
def equal_mass_ring_modulation_H6c():
    """OPEN, new mathematics. When m_i = m_j, whether the two Theta^-3 parts of the ring
    modulation (which scale differently in L0) sum to a nonzero value for at most one value of
    nu^2 L0. Source: c2-m1-b4 sections 7.5, 9 (H6c). Reduction, not shown. Needed only for the
    equal-pair positive branch; the unequal branch uses U and LS instead.
    """
    return sorry(
        "equal inner pair: whether the Theta^-3 ring modulation is not identically zero in "
        "nu^2 L0; c2-m1-b4 H6c (a reduction, not shown)"
    )


@theorem
def H_supplies_a_diameter_bound_on_every_safe_prefix():
    """OPEN, left to the H fleet. The ONE H interface. If H holds it gives one number D_max
    with diameter <= D_max at every time of every safe prefix (r2-g4-ledger-K3, join 1); by
    Section 5 that is u_* = c B_min/D_max > 0. H = {H1, ..., H7, H771, ..., H774} is the polar
    band, owned by the separate H fleet; it is NOT assumed proved here, and no H node is used
    as a proof (Section 6). This is the exact outside-H use of H.
    """
    return sorry(
        "H interface: H gives one D_max bounding every safe prefix (r2-g4-ledger-K3, join 1); "
        "via direction A that is u_* = c B_min/D_max. Left to the H fleet; no other step uses H."
    )


# ============================================================ 8. the interface, assembled


@theorem
def the_outside_h_m1_interface():
    """The outside-H M1 interface, stated exactly and left open where it is open.

    Under the hypotheses M1-hyp (masses > 0, G, d > 0, exact start x0, E < 0, NOHIT(d) for all
    t >= 0, no positive-speed escape, the same nearest pair {i, j} at every turn n >= n0),
    EXACTLY ONE of (i), (ii), (iii) holds (Section 1):

        (i)  bounded diameter: x0 is in a compact forward-invariant J with all gaps >= d and
             one u_* > 0 at every turn; (i) <-> B (Section 2, H-free);
        (ii) fixed-pair OS+: limsup S = inf, liminf S < inf; = node O;
        (iii) S -> inf; = node R and, to recognise it, node P.

    The positive branch (i) is certified only PER START and NON-OPEN (c2-m1-c4 Thm 2c, 3): U
    and LS are not a certificate of (i) for a general start, they are the inputs for (a) the
    bar on open certificates near cl(X) and (b) exhibiting a fixed-pair OS+ orbit (node O) in
    the unequal regime. For an unequal inner pair those inputs are U (READ from GMPS, plus the
    coverage join) and LS (ABSENT from GMPS, a genuine gap, Section 4); for m_i = m_j they are
    the equal-pair splitting H6b and modulation H6c (new mathematics); inside the polar band
    they are node H, whose interface is the single named input
    H_supplies_a_diameter_bound_on_every_safe_prefix. H is left to the H fleet; nothing is
    silently imported. No branch is closed and no rational start is decided; the positive
    branch is OPEN, obstructed at LS (unequal), H6b/H6c (equal) and H (band). This assembles
    Sections 1 to 7 on their named inputs.
    """
    return (
        the_trichotomy_on_limsup_and_liminf_is_exactly_three_cases()
        and the_three_cases_are_the_branches_i_ii_iii()
        and a_bounded_diameter_gives_the_common_turn_margin()
        and a_common_turn_margin_gives_the_diameter_bound()
        and the_margin_and_the_bounded_diameter_are_one_statement()
        and the_pair_size_has_a_uniform_upper_bound()
        and the_pair_size_has_a_uniform_lower_bound()
        and the_far_body_is_at_least_twice_as_far()
        and a_large_symbol_puts_the_apocentre_beyond_any_fixed_size()
        and a_uniform_strip_width_does_not_make_the_apocentre_diverge()
        and the_H_interface_feeds_a_positive_margin()
        and the_H_nodes_are_named_but_not_used()
        and U_orbit_coverage_by_local_and_global_charts()
        and LS_large_symbol_means_a_far_excursion()
        and the_bounded_diameter_gives_the_common_margin()
        and equal_mass_second_order_splitting_H6b()
        and equal_mass_ring_modulation_H6c()
        and H_supplies_a_diameter_bound_on_every_safe_prefix()
    )


# Prints:
#
#     outside-H M1 interface: trichotomy i/ii/iii; U read, LS absent; H left open
@main
def run():
    print("outside-H M1 interface: trichotomy i/ii/iii; U read, LS absent; H left open")
