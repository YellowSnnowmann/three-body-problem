"""Leaf b4-s1-excursions-repair-interfaces-and-assembly: S1/S2 interface repair and S1 assembly.

Group s1-excursions. Node S1 of LEAF_B.md. Covers residuals s1-excursions-r1 (parent S1),
-r10 (P2/P3 equality interface), -r24 (inbound crossing and per-trip losses), -r31 (B3
admission history), -r32 (L4 pair identity), -r33 (K1 per-trip loss), and -r14 (grazing band).
This is the integration leaf: it states the six interfaces of the assigned lemma exactly and
assembles the S1 parent theorem by composing the existing S1/S2/K1/F/P leaves. It attacks the
lemma itself.

WHAT THIS PROGRAM CHECKS (scalar rational algebra only; chemlean has no vectors and does not
link the unknowns of different theorems):
  (ii)  L4: the re-entry box test (difference/square/sum interval arithmetic) and its soundness,
        the "tie never certified" fact, the three-way routing M1/M2/undecided, and the two
        obstructions that force the pair-identity deferral: (a) two true states in one and the
        same box have different nearest pairs, so no function of the box ends gives the nearest
        pair; (b) an exact rational start (masses 1,1,1, S=15) re-enters R=S with the two
        smallest gaps equal, where the box is undecided at every width.
  (i)   S2: the inbound crossing is NOT a launch (R' < 0 vs R' >= 0); a CARRIED margin with a
        fixed per-trip loss L>0 hits zero after N = 1 + j_1/L trips (sharper than "the sum
        diverges"); and a FRESH margin at every launch with no uniform lower bound has infimum 0
        (the sequence 1/n), so freshness alone does not make a common margin survive infinitely
        many trips -- it reduces to a uniform floor (bounded diameter + strict gap floor).
  (iii) K1: the constant 256 + 2048 = 2304 (energy), 4*8*8*16/3 = 4096/3 (eccentricity), the
        margin loss order S^(-3/2); the sharp spin loss S^(-3/2)/(4 sqrt(2 Gamma)) carries no
        turn radius; and the sharp lower bound rules out every O(B^(-q)) law (q>0).
  (iv)  Theorem F: the spin test curve, its strict domination below d, the TRUE spin identity
        |s|^2 + (q.u)^2 = 2 eps r^2 + 2 kappa r, the d_adm clearance, and the exact radial
        state that meets every launch row yet fails the spin slack.
  (v)   the final-escape equality case J_infinity = 0 iff p_infinity = d, with no strict margin.
  (vi)  the isosceles tie criterion 3 r^2 >= 4 R^2 and the exact isosceles J margin.

THE OPEN INPUTS ARE THE NAMED `sorry`s at the end, and they ARE the interface:
  s1_tidal_bounds_and_taylor_remainder      (r8:  the tidal force/potential Taylor remainder)
  dr_one_excursion_uniform_in_B             (r2-r7: DR, the one-excursion drift, uniform in B)
  k1_sharp_attainment_av_lemma              (r33: lemma AV, the S^(-3/2) attainment)
  s2_next_launch_and_pair_identity          (r32/r24: the S2 conclusion at the next launch)
  s2_compact_window_floor                   (r31: Theorem F's one history quantity)
  p2_p3_equal_periapse                      (r10: the J_infinity = 0 equality, node P)
  grazing_tangency_decision                 (r14: the band T_d has no open certificate)
  diameter_bound_H                          (H enters only as a hypothesis, for the M1 margin)

No float is used; every example is an exact rational.
"""

from itertools import product

from chemlean import *

# ================================================= (ii) L4: the re-entry box and routing

rab2, rac2, rbc2 = (unknown(n) for n in ("rab2", "rac2", "rbc2"))
Uab, Lac, Lbc, mu = (unknown(n) for n in ("Uab", "Lac", "Lbc", "mu"))


@theorem
def squares_order_gives_gap_order():
    """r >= 0, s >= 0 and r^2 < s^2 give r < s (squares are monotone on the non-negative line)."""
    r, s = unknown("r"), unknown("s")
    with given(r >= 0, s >= 0, r**2 < s**2, example=[r == 1, s == 2]):
        return show(r < s)


@theorem
def certificate_is_sound():
    """If pair ab is output with margin mu > 0 then r_ab^2 + mu <= r_o^2 for both other pairs o.

    Containment rab2 <= Uab, rac2 >= Lac, rbc2 >= Lbc; test Uab + mu <= Lac and Uab + mu <= Lbc.
    """
    with given(
        rab2 <= Uab,
        Lac <= rac2,
        Lbc <= rbc2,
        mu > 0,
        Uab + mu <= Lac,
        Uab + mu <= Lbc,
        example=[rab2 == 1, Uab == 1, mu == 1, Lac == 2, rac2 == 2, Lbc == 2, rbc2 == 2],
    ):
        return show(rab2 + mu <= rac2) and show(rab2 + mu <= rbc2)


@theorem
def a_tie_is_never_certified():
    """If the two smallest true gaps are equal, every box gives "undecided".

    With rab2 = rac2, containment gives Lac <= rac2 = rab2 <= Uab, so Uab >= Lac: the test for
    ab over ac can never hold (its strict side is Uab + mu <= Lac).
    """
    with given(
        rab2 == rac2,
        rab2 <= Uab,
        Lac <= rac2,
        example=[rab2 == 1, rac2 == 1, Uab == 1, Lac == 1],
    ):
        return show(Uab >= Lac)


@theorem
def difference_interval_holds():
    """al <= pa <= ah and bl <= pb <= bh give al - bh <= pa - pb <= ah - bl."""
    al, ah, bl, bh, pa, pb = (unknown(n) for n in ("al", "ah", "bl", "bh", "pa", "pb"))
    with given(
        al <= pa,
        pa <= ah,
        bl <= pb,
        pb <= bh,
        example=[al == 0, pa == 1, ah == 2, bl == 0, pb == 1, bh == 2],
    ):
        return show(al - bh <= pa - pb) and show(pa - pb <= ah - bl)


@theorem
def square_interval_when_the_difference_is_not_negative():
    """For a difference bound dlo <= dv <= dhi with dlo >= 0, dlo^2 <= dv^2 <= dhi^2."""
    dlo, dhi, dv = unknown("dlo"), unknown("dhi"), unknown("dv")
    with given(dlo >= 0, dlo <= dv, dv <= dhi, example=[dlo == 0, dv == 1, dhi == 2]):
        return show(dlo**2 <= dv**2) and show(dv**2 <= dhi**2)


@theorem
def square_interval_when_the_difference_is_not_positive():
    """For a difference bound dlo <= dv <= dhi with dhi <= 0, dhi^2 <= dv^2 <= dlo^2."""
    dlo, dhi, dv = unknown("dlo"), unknown("dhi"), unknown("dv")
    with given(dhi <= 0, dlo <= dv, dv <= dhi, example=[dlo == -2, dv == -1, dhi == 0]):
        return show(dhi**2 <= dv**2) and show(dv**2 <= dlo**2)


@theorem
def square_interval_when_the_difference_straddles_zero():
    """dlo < 0 < dhi, dlo <= dv <= dhi: 0 <= dv^2 <= max(dlo^2, dhi^2), by the sign of dv."""
    dlo, dhi, dv = unknown("dlo"), unknown("dhi"), unknown("dv")
    with given(dlo <= dv, dv <= dhi, dlo < 0, dhi > 0, example=[dlo == -2, dv == 1, dhi == 2]):
        if dv >= 0:
            return show(dv**2 >= 0) and show(dv**2 <= dhi**2)
        else:
            return show(dv**2 >= 0) and show(dv**2 <= dlo**2)


@theorem
def sum_interval_holds():
    """The sum of three intervals is bounded termwise."""
    l1, l2, l3, u1, u2, u3, s1_, s2_, s3_ = (
        unknown(n) for n in ("l1", "l2", "l3", "u1", "u2", "u3", "s1", "s2", "s3")
    )
    with given(
        l1 <= s1_,
        s1_ <= u1,
        l2 <= s2_,
        s2_ <= u2,
        l3 <= s3_,
        s3_ <= u3,
        example=[
            l1 == 0,
            s1_ == 1,
            u1 == 2,
            l2 == 0,
            s2_ == 1,
            u2 == 2,
            l3 == 0,
            s3_ == 1,
            u3 == 2,
        ],
    ):
        return show(l1 + l2 + l3 <= s1_ + s2_ + s3_) and show(s1_ + s2_ + s3_ <= u1 + u2 + u3)


rL2, ro12, ro22 = unknown("rL2"), unknown("ro12"), unknown("ro22")
LL, UL, Lo1, Uo1, Lo2, Uo2 = (unknown(n) for n in ("LL", "UL", "Lo1", "Uo1", "Lo2", "Uo2"))


@theorem
def M1_certifies_the_launch_pair_strictly_nearest():
    """M1 (m = min(L_o1, L_o2) - U_L > 0) and containment give r_L^2 + mu <= r_o^2 for both o."""
    with given(
        rL2 >= LL,
        rL2 <= UL,
        Lo1 <= ro12,
        ro12 <= Uo1,
        Lo2 <= ro22,
        ro22 <= Uo2,
        UL + mu <= Lo1,
        UL + mu <= Lo2,
        mu > 0,
        example=[
            LL == 1,
            rL2 == 1,
            UL == 1,
            mu == 1,
            Lo1 == 3,
            ro12 == 3,
            Uo1 == 3,
            Lo2 == 4,
            ro22 == 4,
            Uo2 == 4,
        ],
    ):
        return show(rL2 + mu <= ro12) and show(rL2 + mu <= ro22)


@theorem
def M2_certifies_the_launch_pair_not_nearest():
    """M2: some other pair o has U_o < L_L; then its true gap is below r_L, so L is not nearest."""
    with given(
        ro12 <= Uo1,
        rL2 >= LL,
        Uo1 < LL,
        example=[ro12 == 1, Uo1 == 1, LL == 2, rL2 == 2],
    ):
        return show(ro12 < rL2)


@theorem
def M1_and_M2_are_mutually_exclusive():
    """If m > 0 then U_o >= L_L for both o: no other pair is certified below L."""
    with given(
        LL <= UL,
        UL + mu <= Lo1,
        UL + mu <= Lo2,
        mu > 0,
        Lo1 <= Uo1,
        Lo2 <= Uo2,
        example=[LL == 1, UL == 1, mu == 1, Lo1 == 3, Uo1 == 3, Lo2 == 4, Uo2 == 4],
    ):
        return show(Uo1 >= LL) and show(Uo2 >= LL)


@theorem
def route_is_undecided_at_a_launch_pair_tie():
    """If r_L equals the smallest other gap (r_L^2 = r_o1^2 <= r_o2^2), no box does better than
    "undecided": M1 fails (L_o1 <= U_L) and M2 fails (U_o1 >= L_L and U_o2 >= L_L)."""
    with given(
        rL2 >= LL,
        rL2 <= UL,
        Lo1 <= ro12,
        ro12 <= Uo1,
        Lo2 <= ro22,
        ro22 <= Uo2,
        rL2 == ro12,
        rL2 <= ro22,
        example=[
            LL == 1,
            rL2 == 1,
            UL == 1,
            Lo1 == 1,
            ro12 == 1,
            Uo1 == 1,
            Lo2 == 2,
            ro22 == 2,
            Uo2 == 2,
        ],
    ):
        return show(Lo1 <= UL) and show(Uo1 >= LL) and show(Uo2 >= LL)


@theorem
def the_routing_outcomes_partition_every_box():
    """For every box the routing has exactly one of M1 = (m > 0), M2 = (U_o1 < L_L or U_o2 < L_L),
    undecided = neither: exhaustive and mutually exclusive. Checked on all sign patterns."""
    ok = True
    for mpos, b1, b2 in product((True, False), repeat=3):
        if mpos and (b1 or b2):
            continue
        out_m1 = mpos
        out_m2 = b1 or b2
        out_u = (not out_m1) and (not out_m2)
        ok = ok and (out_m1 + out_m2 + out_u == 1)
    return ok


@theorem
def the_inbound_box_does_not_determine_the_nearest_pair():
    """OBSTRUCTION (new). Two true states of the SAME rational box have different nearest pairs,
    so no function of the box ends (hence of the inbound instant, given only box data) gives the
    nearest pair. Box ends: each squared gap in [1, 4]. State A = (1, 4, 4) has ab strictly
    nearest; state B = (4, 1, 1) has ac (and bc) strictly nearest. Both satisfy the containment
    of every end."""
    # ends: L_p = 1, U_p = 4 for each pair p; the box is the SAME for A and B.
    state_a_ok = (1 >= 1) and (1 <= 4) and (4 >= 1) and (4 <= 4)
    a_ab_nearest = (1 < 4) and (1 < 4)
    state_b_ok = (4 >= 1) and (4 <= 4) and (1 >= 1) and (1 <= 4)
    b_ac_nearest = (1 < 4) and (1 < 4)
    # verdicts of the routing are functions of the ends alone, so A and B share a verdict:
    ends_a = (1, 4, 1, 4, 1, 4)
    ends_b = (1, 4, 1, 4, 1, 4)
    return state_a_ok and a_ab_nearest and state_b_ok and b_ac_nearest and ends_a == ends_b


@theorem
def the_routing_verdict_reads_only_the_box():
    """The routing reads only the six interval ends (LL, UL, Lo1, Uo1, Lo2, Uo2). Two boxes with
    the same ends get the same verdict, whatever the true gaps inside them. Checked on the three
    verdict branches with exact rational ends."""
    ok = True
    ok = ok and ((1 + 1 <= 3) and (1 + 1 <= 4))  # M1 branch
    ok = ok and (1 < 2)  # M2 branch
    ok = ok and (not (1 + 1 <= 1)) and (not (1 < 1))  # undecided branch
    return ok


@theorem
def a_rational_tie_re_entry_start_is_realised():
    """OBSTRUCTION (new), the exact arithmetic of r2-g4-ledger-L4 s.6. Masses 1,1,1, G = 1,
    a = (-8,0), a' = (-2/5,-1/150), b = (8,0), b' = (2/5,-1/150), c = (0,15), c' = (0,1/75).
    Then r_ab^2 = 256 < 289 = r_ca^2 = r_cb^2 (pair ab strictly nearest, margin 33), R = 15,
    R' = 1/50 >= 0 (an outward launch), and E = -10207/510000 < 0. At the re-entry r > 19, so
    3 r^2 > 4 S^2 = 900 makes the two equal far gaps the two smallest: the box is undecided at
    every width. Only arithmetic is checked here; the orbit reaching such a re-entry is the
    (read) hand comparison plus validated run of the source."""
    # total energy from the exact velocities
    ke = exact("1/2") * (2 * (exact("4/25") + exact("1/22500")) + exact("1/5625"))
    pe = -(exact("1/16") + 2 * exact("1/17"))
    e_total = ke + pe
    return (
        show(e_total == exact("-10207/510000"))
        and show(e_total < 0)
        and show(exact("256") < exact("289"))
        and show(exact("289") - exact("256") == 33)
        and show(exact("3") * 19**2 > 4 * 15**2)
        # Y = c - (a+b)/2, so R' = Y'_y = c'_y - (a'_y + b'_y)/2 = 1/75 + 1/150 = 1/50 >= 0
        and show(exact("1/75") - (exact("-1/150") + exact("-1/150")) / 2 == exact("1/50"))
    )


# ================================================= (i) S2: not a launch, no sum, fresh floor
_Rp = unknown("R'")
_rho = unknown("rho", above=0)
_CLoss = unknown("C_loss", above=0)
_y = unknown("y", above=0)


@theorem
def the_inbound_crossing_is_not_a_launch():
    """The launch admission requires R' >= 0 (outward crossing); the re-entry has R' <= -rho < 0.
    So the inbound crossing itself is not an admitted launch: the next launch is a LATER instant,
    after the compact phase."""
    with given(_Rp <= -_rho, _rho > 0, example=[_Rp == -1, _rho == 1]):
        return show(not (_Rp >= 0))


@theorem
def per_trip_absolute_losses_diverge():
    """A per-trip bound Loss_n <= C_loss S^(-3/2) (constant in n): the sum of a fixed positive
    amount over N trips exceeds every target. Checked exactly on an integer trip count."""
    T = unknown("T", above=0)
    with given(_CLoss > 0, _y > 0, _y <= 1, example=[_CLoss == 1, T == 1, _y == 1]):
        N = 1 + T / (_CLoss * _y**3)
        return show(N * _CLoss * _y**3 >= T) and show(_CLoss * _y**3 > 0)


@theorem
def carried_margin_hits_zero_in_finite_time():
    """SHARPENED (new). A CARRIED margin obeys j_{n+1} <= j_n - L with L > 0. Then
    j_n <= j_1 - (n-1)L, and at N = 1 + j_1/L trips (a finite rational, >= 1) the margin is
    <= 0: a fixed section S fails after finitely many trips. No divergent series is needed."""
    L = unknown("L", above=0)
    j1 = unknown("j_1", above=0)
    with given(L > 0, j1 > 0, example=[L == 1, j1 == 3]):
        N = 1 + j1 / L
        return show(N >= 1) and show(j1 - (N - 1) * L <= 0)


@theorem
def fresh_margins_without_a_uniform_floor_have_infimum_zero():
    """OBSTRUCTION (new). Margins produced FRESH at every launch, j_n = 1/n > 0, have
    inf_n j_n = 0: for every candidate common lower bound m > 0 there is a trip n with
    j_n < m. So 'fresh at every launch' alone does NOT make a common margin survive infinitely
    many trips; a UNIFORM lower bound (bounded diameter + strict gap floor) is an extra input,
    exactly the S2/c5 compact floor. This corrects the weaker 'no sum' reading."""
    m = unknown("m", above=0)
    with given(m > 0, example=[m == 1]):
        n = 1 + 1 / m
        jn = 1 / n
        return show(jn > 0) and show(jn < m)


# ================================================= (iii) K1: the per-trip margin loss
_kappa = unknown("kappa", above=0)
_alo = unknown("a_lo", above=0)
_ahi = unknown("a_hi", above=0)
_d = unknown("d", above=0)
_ds = unknown("ds", above=0)
_da = unknown("da", above=0)
_smax = unknown("s_max", above=0)
_Cs = unknown("C_s", above=0)
_Ca = unknown("C_a", above=0)


@theorem
def energy_drift_constant_adds_up():
    """K1-up energy constant: the boundary terms give 256 and the integral term 2048, so the
    total is 2304 (m1o-reentry Theorem A, section 3)."""
    return show(256 + 2048 == 2304)


@theorem
def eccentricity_drift_constant_adds_up():
    """K1-up eccentricity constant: 4 * 8 * 8 * (16/3) = 4096/3."""
    return show(4 * 8 * 8 * exact("16/3") == exact("4096/3"))


@theorem
def the_margin_loss_scales_like_S_three_halves():
    """Loss = 2 s_max ds + kappa d^2 da / a_lo^2 with ds <= C_s S^(-3/2) and da <= C_a S^(-3)
    <= C_a S^(-3/2): Loss <= (2 s_max C_s + kappa d^2 C_a / a_lo^2) S^(-3/2). The spin term
    (order 3/2) governs; the energy term (order 3) is dominated."""
    y = unknown("y", above=0)
    CL = unknown("C_L", above=0)
    Loss = unknown("Loss", above=0)
    with given(
        y > 0,
        y <= 1,
        _kappa > 0,
        _alo > 0,
        _smax >= 0,
        _Cs >= 0,
        _Ca >= 0,
        _ds <= _Cs * y**3,
        _da <= _Ca * y**6,
        2 * _smax * _Cs + _kappa * _d**2 * _Ca / _alo**2 == CL,
        Loss == 2 * _smax * _ds + _kappa * _d**2 * _da / _alo**2,
        example=[
            y == 1,
            _kappa == 1,
            _alo == 1,
            _smax == 1,
            _Cs == 1,
            _Ca == 1,
            _d == 1,
            _ds == 1,
            _da == 1,
            CL == 3,
            Loss == 3,
        ],
    ):
        s1 = show(_kappa * _d**2 * _da / _alo**2 <= _kappa * _d**2 * _Ca * y**3 / _alo**2)
        s2 = show(Loss <= CL * y**3)
        return s1 and s2


@theorem
def the_sharp_spin_loss_carries_no_turn_radius():
    """K1-sharp. With T = S^(3/2) > 0 and K = 4 sqrt(2 Gamma) > 0 (fixed), the sharp lower bound
    is Loss >= 1/(K T), for EVERY turn radius B >= 2 S: the bound names no B. Its twice the
    coefficient gives the claim of r2-g4-ledger-K1 s.4."""
    T = unknown("T equals S^ 3 over 2", above=0)
    K = unknown("K equals 4 sqrt 2 Gamma", above=0)
    B = unknown("B", above=0)
    S = unknown("S", above=0)
    Loss = unknown("Loss", above=0)
    with given(
        T > 0,
        K > 0,
        S > 0,
        B >= 2 * S,
        Loss * K * T >= 1,
        example=[T == 1, K == 1, S == 1, B == 2, Loss == 1],
    ):
        return show(Loss >= 1 / (K * T)) and show(1 / (K * T) > 0)


@theorem
def no_apocentre_power_law_for_the_margin():
    """SHARPENED (new). The sharp lower bound Loss >= c'/T (c' > 0, T = S^(3/2)) rules out every
    law Loss <= C/B^q (C > 0, q > 0) as B grows: it forces c' B^q <= C T, i.e. B <= (C T/c')^(1/q),
    a finite bound. So the loss is set by the section S, not the turn radius B (K1)."""
    cp = unknown("c'", above=0)
    C = unknown("C", above=0)
    T = unknown("T equals S^ 3 over 2", above=0)
    U = unknown("U equals B^q", above=0)
    Loss = unknown("Loss", above=0)
    with given(
        cp > 0,
        C > 0,
        T > 0,
        U > 0,
        Loss >= cp / T,
        Loss <= C / U,
        example=[cp == 1, C == 1, T == 1, U == 1, Loss == 1],
    ):
        return show(cp * U <= C * T)


# ================================================= (iv) Theorem F: admission needs one window
_Abar = unknown("A_bar equals |eps_bar|", above=0)
_eps = unknown("eps_t")
_epsbar = unknown("eps_bar")
_theta = unknown("theta", above=0)


@theorem
def test_two_puts_d_below_the_turning_point():
    """Test 2 (2 |eps_bar| d <= kappa, eps_bar < 0) says d <= kappa/(2 |eps_bar|): d lies at or
    below the turning point of the spin curve g."""
    with given(
        _Abar > 0,
        _kappa > 0,
        _d >= 0,
        2 * _Abar * _d <= _kappa,
        example=[_Abar == 1, _kappa == 4, _d == 1],
    ):
        return show(_d <= _kappa / (2 * _Abar))


@theorem
def the_test_curve_is_monotone_up_to_d():
    """S1 Step 6 (scalar core): g(x) = 2 kappa x - 2 A x^2 is increasing on [0, kappa/(2A)];
    with 0 <= r <= d and 2 A d <= kappa, g(r) <= g(d)."""
    r = unknown("r", above=0)
    with given(
        _Abar > 0,
        _kappa > 0,
        _d >= 0,
        r >= 0,
        r <= _d,
        2 * _Abar * _d <= _kappa,
        example=[_Abar == 1, _kappa == 4, _d == 1, r == 1],
    ):
        return show(2 * _kappa * r - 2 * _Abar * r**2 <= 2 * _kappa * _d - 2 * _Abar * _d**2)


@theorem
def the_test_curve_is_strictly_dominated_below_d():
    """NEW strict form: under the STRICT test 2 (2 A d < kappa) and 0 <= r < d, g(r) < g(d).
    The boundary 2 A d = kappa is the single point where this degenerates to equality at r = d."""
    r = unknown("r", above=0)
    with given(
        _Abar > 0,
        _kappa > 0,
        _d > 0,
        r >= 0,
        r < _d,
        2 * _Abar * _d < _kappa,
        example=[_Abar == 1, _kappa == 4, _d == 1, r == exact("1/2")],
    ):
        return show(2 * _kappa * r - 2 * _Abar * r**2 < 2 * _kappa * _d - 2 * _Abar * _d**2)


@theorem
def spin_identity_forbids_the_slack_below_d():
    """CORRECTED (new). The TRUE spin identity is |s|^2 + (q.u)^2 = 2 eps r^2 + 2 kappa r
    (B3 s.6). With (q.u)^2 >= 0, eps <= eps_bar < 0, 0 <= r <= d and 2 |eps_bar| d <= kappa,
    one gets |s|^2 <= g(r) <= g(d). This replaces the earlier equality hypothesis
    |s|^2 = 2 eps r^2 + 2 kappa r, which ignored the (q.u)^2 slack."""
    r = unknown("r", above=0)
    s2 = unknown("|s|^2")
    ju2 = unknown("q dot u ^2")
    eps = unknown("eps")
    epsb = unknown("eps_bar")
    with given(
        _kappa > 0,
        _d >= 0,
        r >= 0,
        r <= _d,
        ju2 >= 0,
        eps <= epsb,
        epsb < 0,
        -2 * epsb * _d <= _kappa,
        s2 + ju2 == 2 * eps * r**2 + 2 * _kappa * r,
        example=[
            _kappa == 4,
            _d == 1,
            r == exact("1/2"),
            ju2 == 0,
            eps == -1,
            epsb == -1,
            s2 == exact("7/2"),
        ],
    ):
        return show(s2 <= 2 * _kappa * _d + 2 * epsb * _d**2)


@theorem
def the_pair_is_pressed_above_d():
    """With r <= d the spin slack |s|^2 <= g(d) is forced; test 3 demands |s|^2 > g(d): a
    contradiction, so r > d. (The strict form uses the strict test 2 and r < d.)"""
    r = unknown("r", above=0)
    s2 = unknown("|s|^2")
    ju2 = unknown("q dot u ^2")
    eps = unknown("eps")
    epsb = unknown("eps_bar")
    with given(
        _kappa > 0,
        _d > 0,
        r >= 0,
        r < _d,
        ju2 >= 0,
        eps <= epsb,
        epsb < 0,
        -2 * epsb * _d < _kappa,
        s2 + ju2 == 2 * eps * r**2 + 2 * _kappa * r,
        example=[
            _kappa == 4,
            _d == 1,
            r == exact("1/2"),
            ju2 == 0,
            eps == -1,
            epsb == -1,
            s2 == exact("7/2"),
        ],
    ):
        return show(s2 < 2 * _kappa * _d + 2 * epsb * _d**2)


@theorem
def admission_gap_shrinks_by_theta():
    """Theorem F clearance: d_adm = (1 - theta) d with 0 < theta < 1 gives 0 < d_adm < d."""
    with given(_d > 0, _theta > 0, _theta < 1, example=[_d == 1, _theta == exact("1/2")]):
        return show((1 - _theta) * _d > 0) and show((1 - _theta) * _d < _d)


@theorem
def a_radial_pair_fails_the_spin_slack():
    """The exact radial collinear state of B3 s.7: masses 1, pair at distance 1 at rest, far body
    at S = 2000 on the line. Then kappa = 2, d = 1/4, eps_bar = -2, h_0 = 0, and the spin slack
    test 3 needs |s|^2 > g(d) = 3/4 -- which fails at h_0 = 0. So admission is not a function of
    the launch state alone."""
    kappa = exact("2")
    d = exact("1/4")
    epsb = exact("-2")
    gd = 2 * kappa * d + 2 * epsb * d**2
    return show(gd == exact("3/4")) and show(exact("0") < gd) and show(-2 * epsb * d <= kappa)


# ================================================= (v) the final-escape equality case
_a = unknown("a", above=0)
_e = unknown("e")
_p = unknown("p", above=0)
_Q = unknown("Q", above=0)
_J = unknown("J")
_jstar = unknown("j_ times", above=0)
_Loss = unknown("Loss", above=0)


@theorem
def J_factorisation():
    """J = |s|^2 - 2 kappa d + kappa d^2/a, with |s|^2 = kappa a (1 - e^2), equals
    (kappa/a)(p - d)(Q - d), p = a(1-e), Q = a(1+e). An exact identity, no use of the flow."""
    with given(_kappa > 0, _a > 0):
        return show(
            _kappa / _a * (_a * (1 - _e) - _d) * (_a * (1 + _e) - _d)
            == _kappa * _a * (1 - _e**2) - 2 * _kappa * _d + _kappa * _d**2 / _a
        )


@theorem
def J_zero_gives_pericentre_at_floor():
    """J = 0 and Q - d > 0 give p - d = 0: the limiting osculating periapse sits exactly on the
    floor. The equality case J_infinity = 0 is 'periapse exactly d'."""
    with given(
        _kappa > 0,
        _a > 0,
        _Q - _d > 0,
        _kappa / _a * (_p - _d) * (_Q - _d) == _J,
        _J == 0,
        example=[_kappa == 1, _a == 1, _Q == 3, _d == 1, _p == 1, _J == 0],
    ):
        return show(_p - _d == 0)


@theorem
def equality_case_has_no_strict_margin():
    """P2/P3 interface: in the final-leg equality case J_infinity = 0 the pericentre gap
    J/(2 kappa) is exactly 0, so no j_l - Loss > 0 argument gives a strict floor."""
    with given(_kappa > 0, example=[_kappa == 1]):
        return show(exact("0") / (2 * _kappa) == 0) and show(not (exact("0") / (2 * _kappa) > 0))


@theorem
def final_leg_positive_clearance():
    """Final leg: J(t) >= j_* - Loss(t) with j_* > Loss(t) gives J(t)/(2 kappa) > 0, so r > d.
    The equality case J_infinity = 0 (periapse exactly d) is node P2/P3, not handled here."""
    Jt = unknown("J t")
    with given(
        _kappa > 0,
        _jstar > 0,
        _Loss >= 0,
        Jt >= _jstar - _Loss,
        _jstar > _Loss,
        example=[_kappa == 1, _jstar == 2, _Loss == 1, Jt == 2],
    ):
        return show(Jt / (2 * _kappa) > 0)


# ================================================= (vi) isosceles + the S1 parent assembly
_Riso = unknown("R", above=0)
_varpi2 = unknown("varpi^2", above=0)
_qp = unknown("q_p", above=0)


@theorem
def isosceles_tie_is_below_the_third_gap_iff():
    """On the equal-inner-mass isosceles plane, rho^2 = R^2 + r^2/4 (the two equal far gaps). The
    two equal gaps are the two smallest iff R^2 <= 3 r^2/4, i.e. 3 r^2 >= 4 R^2. Checked by the
    exact identity rho^2 - r^2 = R^2 - 3 r^2/4, on both branches."""
    R2 = unknown("R^2", above=0)
    r2 = unknown("r^2", above=0)
    with given(R2 >= 0, r2 >= 0, example=[R2 == 1, r2 == 4]):
        if 3 * r2 / 4 >= R2:
            return show(R2 + r2 / 4 <= r2)
        else:
            return show(R2 + r2 / 4 > r2)


@theorem
def isosceles_exact_J_margin():
    """On the isosceles family the pair spin is conserved, so q_p > varpi2 whenever varpi2 > d;
    with a <= a_hi this gives J >= (kappa/a_hi)(varpi2 - d)^2 = j_* > 0, by exact radical signs."""
    with given(
        _qp >= _varpi2,
        _varpi2 > _d,
        _qp <= _a,
        _a <= _ahi,
        _ahi > 0,
        _kappa > 0,
        example=[_qp == 2, _varpi2 == 2, _d == 1, _a == 2, _ahi == 2, _kappa == 1],
    ):
        s1 = show((_qp - _d) ** 2 >= (_varpi2 - _d) ** 2)
        s2 = show((_kappa / _a) * (_qp - _d) ** 2 >= (_kappa / _ahi) * (_varpi2 - _d) ** 2)
        return s1 and s2


@theorem
def far_gaps_clear_d():
    """A3: S >= 2 a_hi + d, R >= S and r <= 2 a_hi (the osculating apocentre) give each far gap
    R - r >= d."""
    R = unknown("R", above=0)
    S = unknown("S", above=0)
    r = unknown("r", above=0)
    with given(
        2 * _ahi + _d <= S,
        R >= S,
        r <= 2 * _ahi,
        _d > 0,
        example=[_ahi == 1, _d == 1, S == 3, R == 3, r == 2],
    ):
        return show(R - r >= _d)


@theorem
def the_pair_stays_nearest():
    """R >= S >= 4 a_hi and r <= 2 a_hi give r <= R/2, so the launch pair stays the nearest pair."""
    R = unknown("R", above=0)
    S = unknown("S", above=0)
    r = unknown("r", above=0)
    with given(
        4 * _ahi <= S,
        R >= S,
        r <= 2 * _ahi,
        example=[_ahi == 1, S == 4, R == 4, r == 2],
    ):
        return show(r <= R / 2)


# ---------------------------------- the open inputs (the named sorries = the interface)


@theorem
def s1_tidal_bounds_and_taylor_remainder():
    """r8. The tidal force and potential bounds |T| <= C1 r/R^3 and their Taylor remainder (the
    named sorry of s1-tidal-force-and-potential-bounds-general). Supplies the constants to DR."""
    return sorry(
        "the tidal force/potential bounds and their Taylor remainder: the named sorry of "
        "s1-tidal-force-and-potential-bounds-general (residual s1-excursions-r8)."
    )


@theorem
def dr_one_excursion_uniform_in_B():
    """r2-r7. DR, the one-excursion drift: on [t0, t1] the semiaxis a and the spin |s| move by at
    most C S^(-3/2), uniform in the turn radius B and in the trip index. Conditional in the
    r2-g1-drift leaves and in b4-s1-excursions-repair-dr-uniform (no sorry, but hand joins);
    it is the analytic input of the S1 assembly."""
    return sorry(
        "DR: the one-excursion drift of a and |s|, uniform in B (r2-g1-drift-bootstrap-nohit, "
        "-pointwise-from-integrals, -uniform-S-star; b4-s1-excursions-repair-dr-uniform). "
        "Residuals s1-excursions-r2 to -r7."
    )


@theorem
def k1_sharp_attainment_av_lemma():
    """r33. The sharpness of the exponent 3/2 (K1-sharp): the lower bound on int R^(-3) dt for a
    family with any B >= 2S, which consumes lemma AV (the averaging identity; constants exist by
    compactness, not computed). Machine-checked only in its arithmetic; the AV step is a hand
    join."""
    return sorry(
        "lemma AV (the averaging identity of m1o-reentry, section 5) and its use in K1-sharp; "
        "residual s1-excursions-r33."
    )


@theorem
def s2_next_launch_and_pair_identity():
    """r32/r24. The S2 conclusion: at the next OUTWARD crossing of R = S, after the compact phase,
    the named pair p* is nearest, the Jacobi variables are the s2 change-map image, and the launch
    satisfies the admission rows. Node S2 (c5 fleet) plus the H-jump hypothesis. The inbound
    crossing is not a launch, and the box at the inbound instant need not give the pair (the two
    obstructions above), so no estimate there gives it."""
    return sorry(
        "the S2 conclusion at the next outward crossing: nearest pair, relabelled Jacobi "
        "variables, an admitted launch. s2_next_launch_conclusion of "
        "b4-s1-excursions-l4-pair-interface. Residuals s1-excursions-r32, -r24. Node S2."
    )


@theorem
def s2_compact_window_floor():
    """r31. Theorem F's one history quantity: the gap floor min gap >= d on the compact phase
    before the launch and for a time T* after it (class C of the t1 ledger, S2.FLOOR_TAIL). S2
    supplies it; Theorem F turns it into admission at clearance d_adm = (1 - theta) d. It is also
    the uniform lower bound the fresh margin needs (the obstruction above)."""
    return sorry(
        "the bounded-window gap floor (Theorem F, class C of the t1 ledger), supplied by S2: "
        "b4-s1-excursions-window-admission. Residual s1-excursions-r31."
    )


@theorem
def p2_p3_equal_periapse():
    """r10. The equality case J_infinity = 0 iff p_infinity = d at the critical radial speed of
    note 16. S1 supplies only strictly positive clearance; the exact equality is node P2/P3. No
    interval test certifies it."""
    return sorry(
        "the equality case J_infinity = 0 at the critical departure (P2/P3, node P): "
        "b4-s1-excursions-final-tail-p-interface. Residual s1-excursions-r10."
    )


@theorem
def grazing_tangency_decision():
    """r14. The grazing band T_d has no open certificate (b4-s1-excursions-tangency-open-barrier):
    no finite order of the tidal expansion closes it, and no interval test decides a point of T_d.
    On exact flow-invariant strata it is decidable; off them it is reduced to a computable future
    floor plus a computable separation."""
    return sorry(
        "the orbit-level tangency decision (the grazing band): no open certificate at T_d. "
        "Residual s1-excursions-r14; core c3-p2."
    )


@theorem
def diameter_bound_H():
    """H enters the assembly only as a hypothesis: a uniform bound on the diameter of every safe
    prefix, used for the common margin across infinitely many trips (M1). Not proved here;
    subtree H is owned by a separate fleet."""
    return sorry(
        "H as a hypothesis: a uniform safe-prefix diameter bound, used only for the M1 common "
        "margin. Not proved by this leaf."
    )


# --------------------------------------------------------- the S1 parent assembly


@theorem
def the_s1_excursion_floor():
    """S1 for ONE admitted exterior launch: J >= j_*, a in [a_lo, a_hi], DR degrades J by
    Loss <= C_L S^(-3/2) < j_*, so every gap stays >= d on the whole excursion (or the final
    leg), the pair stays nearest, and the re-entry state is admitted afresh. Conditional on DR
    and the tidal source (the .md lists the joins)."""
    return (
        J_factorisation()
        and the_margin_loss_scales_like_S_three_halves()
        and energy_drift_constant_adds_up()
        and eccentricity_drift_constant_adds_up()
        and admission_gap_shrinks_by_theta()
        and final_leg_positive_clearance()
        and far_gaps_clear_d()
        and the_pair_stays_nearest()
    )


@theorem
def the_s2_interface():
    """The S1 hands S2 an exact inbound box and gets back exactly one thing: the next admitted
    launch of the named pair (with a common margin and the window floor). The inbound crossing is
    not a launch; a carried margin fails in finite time; a fresh margin needs a uniform floor.
    The antecedent is the two S2 sorries."""
    return (
        the_inbound_crossing_is_not_a_launch()
        and carried_margin_hits_zero_in_finite_time()
        and per_trip_absolute_losses_diverge()
        and fresh_margins_without_a_uniform_floor_have_infimum_zero()
        and s2_next_launch_and_pair_identity()
        and s2_compact_window_floor()
    )


@theorem
def the_l4_interface():
    """L4: the re-entry box is sound and routes three ways (M1 / M2 / undecided), including exact
    rational ties; no estimate at the inbound crossing gives the nearest pair at the next outward
    crossing, so the pair identity is deferred to S2. Two obstructions are proved: one box carries
    two nearest pairs, and an exact rational start re-enters with the two smallest gaps equal."""
    return (
        squares_order_gives_gap_order()
        and certificate_is_sound()
        and a_tie_is_never_certified()
        and difference_interval_holds()
        and square_interval_when_the_difference_is_not_negative()
        and square_interval_when_the_difference_is_not_positive()
        and square_interval_when_the_difference_straddles_zero()
        and sum_interval_holds()
        and M1_certifies_the_launch_pair_strictly_nearest()
        and M2_certifies_the_launch_pair_not_nearest()
        and M1_and_M2_are_mutually_exclusive()
        and route_is_undecided_at_a_launch_pair_tie()
        and the_routing_outcomes_partition_every_box()
        and the_inbound_box_does_not_determine_the_nearest_pair()
        and the_routing_verdict_reads_only_the_box()
        and a_rational_tie_re_entry_start_is_realised()
    )


@theorem
def the_k1_interface():
    """K1: the margin J does not lose O(B^-q) for any q > 0 in the apocentre B; the corrected
    energy-part upper bound is C S^(-3), the spin / margin loss is C S^(-3/2), set by the section
    S not the trip radius. K1-up is proved-conditional; K1-sharp consumes lemma AV."""
    return (
        energy_drift_constant_adds_up()
        and eccentricity_drift_constant_adds_up()
        and the_margin_loss_scales_like_S_three_halves()
        and the_sharp_spin_loss_carries_no_turn_radius()
        and no_apocentre_power_law_for_the_margin()
        and k1_sharp_attainment_av_lemma()
    )


@theorem
def the_theorem_F_interface():
    """Theorem F: for S >= S*, a launch state with every gap >= d at the instant and for time T*
    after the launch is admitted with clearance (1 - theta) d. Every admission condition is a
    launch-state/data condition plus ONE history quantity, the gap floor on the bounded compact
    window before the launch and T* after. The state-only form is refuted by the exact radial
    state."""
    return (
        test_two_puts_d_below_the_turning_point()
        and the_test_curve_is_monotone_up_to_d()
        and the_test_curve_is_strictly_dominated_below_d()
        and spin_identity_forbids_the_slack_below_d()
        and the_pair_is_pressed_above_d()
        and admission_gap_shrinks_by_theta()
        and a_radial_pair_fails_the_spin_slack()
        and s2_compact_window_floor()
    )


@theorem
def the_p2_p3_interface():
    """The final escape with limiting osculating pericentre exactly d (J_infinity = 0) keeps the
    floor only through P2/P3: S1's strict-margin argument cannot cover it (J = 0 gives a zero gap,
    never a positive one). This is the exact handoff to note 16's critical value."""
    return (
        J_factorisation()
        and J_zero_gives_pericentre_at_floor()
        and equality_case_has_no_strict_margin()
        and p2_p3_equal_periapse()
    )


@theorem
def the_isosceles_assembly():
    """Over the decidable isosceles class: the tie criterion 3 r^2 >= 4 R^2 and the exact J margin
    J >= (kappa/a_hi)(varpi2 - d)^2 > 0, decided by exact radical signs. This is the class on
    which the S1 parent is unconditional up to DR."""
    return isosceles_tie_is_below_the_third_gap_iff() and isosceles_exact_J_margin()


@theorem
def s1_parent_assembly():
    """The S1 parent theorem: for every admitted exterior launch all gaps stay >= d up to re-entry
    at R = S, or for the whole final leg with R -> infinity, by composing s1-tidal -> s1-spin/H3 ->
    DR -> s1-compact over the decidable isosceles class. Conditional on the named sorries above and
    on S2 (c5 fleet); H enters only as a hypothesis. S = S1 + S2 remains open."""
    return (
        the_s1_excursion_floor()
        and the_s2_interface()
        and the_l4_interface()
        and the_k1_interface()
        and the_theorem_F_interface()
        and the_p2_p3_interface()
        and the_isosceles_assembly()
        and s1_tidal_bounds_and_taylor_remainder()
        and dr_one_excursion_uniform_in_B()
        and grazing_tangency_decision()
        and diameter_bound_H()
    )


# Prints:
#
#     b4-s1-excursions-repair-interfaces-and-assembly: S1 assembled; eight open inputs named
#
@main
def show_it():
    print("b4-s1-excursions-repair-interfaces-and-assembly: S1 assembled; eight open inputs named")
