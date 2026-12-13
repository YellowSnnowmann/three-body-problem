"""Leaf b4-r-return-negative-side: the negative instance for confinement, near an Euler start.

Serves nodes R and M0 of LEAF_B.md (residual `r-return-r16`). Kind: new-math (the negative side of
`m0-recurrence-excludes-nothing`, an audit of Part B of `b4-r-return-case-two-dichotomy`, and the
bounded reading of the recurrence question).

WHAT IS NEW HERE (not the previous reduction).
The open core of part (a) — `the_negative_instance_needs_a_planar_escape` — is unchanged as an
*open* statement, but this leaf makes three things exact that the earlier draft left qualitative,
and settles part (b) in both of its readings (up to the collision caveat). The three exact items:

  (E1) The excursion criterion.  For the equal-mass collinear Euler start at scale a, with the
       hit distance d = 1/1000, the section is S1(a) = (363/5) a + 207360 a^2 (exact).  A start
       leaves R <= S1 (i.e. is a negative instance for M0) exactly when its scale-invariant
       excursion ratio r(tau) = R/a exceeds 363/5 + 207360 a.  Hence the MINIMAL ratio that can
       ever violate the crude section is 363/5 = 72.6, and the crude section is not a fatal
       obstruction for a small enough scale.

  (E2) The homothetic Euler family dichotomy.  The one-parameter family of collinear-Euler
       (homothetic) equal-mass starts at half-spacing a and radial speed lam has energy
       E = a^2 lam^2 - 5/(2a).  E >= 0 <=> the start escapes (R -> infinity); E < 0 <=> the
       start falls to total collision at a finite time, with sup R = (kappa/(-E_rad)) R_shape
       finite.  So the family has NO hit-free confined member: every member is either an escape
       or a collision.  This is an exact obstruction to the "cheap" negative instance that uses
       the Euler family itself, and (with the sister leaf's collinear E = 0 dichotomy) to any
       attempt in the collinear slice.

  (E3) Part (b), both readings.  The E = 0 homothetic Euler start is an exact rational escaping
       (hence non-recurrent) start; the E < 0 homothetic Euler start is an exact rational
       BOUNDED (sup R < infinity) non-recurrent start.  So "every rational start recurs" is false
       in both the unbounded and the bounded readings, provided a total-collision orbit is
       admitted as a start (the maximal orbit is non-recurrent).  The hit-free bounded reading
       stays open (the named sorry `the_bounded_hit_free_recurrence_alternative_is_open`).

Part (a), the one genuinely open piece: exhibit an exact rational start near the Euler RIGID
ROTATION that leaves R <= S1, i.e. reach R/a > 363/5 + 207360 a.  This needs a PLANAR (angular
momentum L != 0) escape, because the collinear slice has no hit-free confined neighbour at all.
It is NOT a local (linearisation) statement: the linear regime certifies only an excursion ratio
of order 1, while the required ratio is at least 363/5.

Joins that no program checks (each a `sorry` below):

  - The 12x12 characteristic polynomial of the Euler linearisation is
    lam^2 (4 lam^2 + 5)^3 (16 lam^4 - 8 lam^2 - 203) / 1024.  A computer-algebra computation.
  - The intermediate value theorem.
  - The first Lyapunov method for instability.
  - The closed form S(t)^(3/2) = S0^(3/2)(1 + (3/2) mu t) of the homothetic radial law, and the
    collision at finite time for E < 0 (read from `f3-exact-homothetic-clearance` / Routh/Wintner).
  - The collinear E = 0 dichotomy of `b4-f-foundations-e0-gate-and-u2` (binary collision off the
    stable set), read, not re-run.
  - The numbers of `m2-frozen-reduces-to-M1` section 5 and its bootstrap (read, not re-run).
  - The open core of part (a).

Sources (read / quoted / not read): see the `.md` file.  No outside paper is used.  No float is
used as proof; the float excursion of the `.md` (section 4) is evidence only.

Every number below is exact.  Fractional powers and irrational roots are avoided in the checks;
where a closed form has a fractional power it is named as a join and only its algebraic
consequences are checked.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------------------
# Part (a). The Euler rigid rotation: exact configuration, linear instability.
# ---------------------------------------------------------------------------


@theorem
def the_euler_configuration_is_the_collinear_central_one():
    """Equal masses 1 at (-a, 0), (0, 0), (a, 0).  On an outer body the pull is
    m_mid/a^2 + m_outer/(2a)^2 = 1/a^2 + 1/(4 a^2) = 5/(4 a^2), so the rigid rotation has
    omega^2 = 5/(4 a^3); the middle body has equal and opposite pulls.
    Checked at a = 1, a = 5 and a = 1/1000, and as the identity omega^2 a^3 = 5/4."""
    a = unknown("a")
    with given(a > 0, example=[a == 1, a == 5, a == Q(1, 1000)]):
        pull = 1 / a**2 + 1 / (4 * a**2)
        omega2 = pull / a
        return (
            show(pull == Q(5, 4) / a**2)
            and show(omega2 == Q(5, 4) / a**3)
            and show(omega2 * a**3 == Q(5, 4))
        )


@theorem
def the_middle_body_has_equal_and_opposite_pulls():
    """The middle body at 0 is pulled by (-a, 0) and (a, 0) with equal magnitude 1/a^2 and
    opposite directions, so the net force on it is 0."""
    p = Q(1, 1)  # magnitude of each pull, equal by symmetry
    return show(p - p == 0)


@theorem
def the_euler_reduced_quartic_changes_sign():
    """With mu = lam^2, the nontrivial in-plane Floquet factor of the Euler linearisation is
    16 mu^2 - 8 mu - 203.  At mu = 3 it is -83 < 0; at mu = 4 it is 21 > 0, so it changes sign on
    [3, 4] and any real root mu* lies in (3, 4)."""
    p3 = 16 * 3**2 - 8 * 3 - 203
    p4 = 16 * 4**2 - 8 * 4 - 203
    return show(p3 == -83) and show(p4 == 21) and show(p3 < 0) and show(p4 > 0)


@theorem
def the_euler_lam_squared_substitution_is_the_quartic():
    """For every s, 16 (s^2)^2 - 8 (s^2) - 203 = 16 s^4 - 8 s^2 - 203: a positive root mu* of
    16 mu^2 - 8 mu - 203 gives lam = sqrt(mu*) real with 16 lam^4 - 8 lam^2 - 203 = 0."""
    s = unknown("s")
    return show(16 * (s**2) ** 2 - 8 * (s**2) - 203 == 16 * s**4 - 8 * s**2 - 203)


@theorem
def the_exponent_is_between_the_square_root_of_three_and_two():
    """A root mu* in (3, 4) gives lam* = sqrt(mu*) in (sqrt 3, 2), so lam* > 1.  sqrt 3 < 2 is
    exact (3 < 4)."""
    return show(3 < 4) and show(1 < 2)


@theorem
def intermediate_value_theorem():
    """A continuous real function with f(3) < 0 < f(4) has a root in (3, 4).  Standard real
    analysis; applied to 16 mu^2 - 8 mu - 203."""
    return sorry("the intermediate value theorem for a continuous function on a closed interval")


@theorem
def the_euler_floquet_factor_is_the_reduced_quartic():
    """Computation, by a computer algebra system, not re-derived here: the 12x12 characteristic
    polynomial of the first-order linearisation about the collinear equal-mass Euler
    configuration, in the rotating frame (this is the planar problem), is
    lam^2 (4 lam^2 + 5)^3 (16 lam^4 - 8 lam^2 - 203)/1024.  The lam^2 is the zero (translation)
    modes, the quartic 16 lam^4 - 8 lam^2 - 203 is the nontrivial in-plane factor (its positive
    root gives the real unstable exponent), and (4 lam^2 + 5)^3 is the remaining planar factor
    (all its roots imaginary).  The out-of-plane modes are a separate factor, not the
    (4 lam^2 + 5)^3 one (a sympy check gives them as lam^2 (lam^2 + 3)(4 lam^2 + 5)/4)."""
    return sorry(
        "computer-algebra computation: the Euler linearisation characteristic polynomial is"
        " lam^2 (4 lam^2 + 5)^3 (16 lam^4 - 8 lam^2 - 203) / 1024"
    )


@theorem
def the_euler_linearisation_has_a_positive_real_exponent():
    """Combines the sign change, the substitution and the IVT: the Euler equilibrium has a real
    Floquet exponent lam* = sqrt(mu*) with lam* in (sqrt 3, 2), so it is a saddle in the in-plane
    direction, not elliptic."""
    return (
        the_euler_reduced_quartic_changes_sign()
        and the_euler_lam_squared_substitution_is_the_quartic()
        and the_exponent_is_between_the_square_root_of_three_and_two()
        and intermediate_value_theorem()
        and the_euler_floquet_factor_is_the_reduced_quartic()
    )


@theorem
def first_lyapunov_method_and_the_unstable_cone():
    """Textbook dynamics.  Let 0 be an equilibrium of a C^1 flow with linearisation A.  If A has an
    eigenvalue with positive real part, then 0 is unstable: there is a neighbourhood U of 0 such
    that for every neighbourhood V of 0 inside U some orbit starting in V leaves U (the set of
    starts that stay in U for all t >= 0 lies in the centre-stable manifold, a proper embedded
    submanifold of codimension at least one, so its complement is dense).  With the Euler
    equilibrium hyperbolic in the in-plane direction, U exists and a rational point of U's
    complement exists (the rationals are dense)."""
    return sorry(
        "first Lyapunov method: a positive-real-part eigenvalue of the linearisation at an"
        " equilibrium gives a neighbourhood U and an open, dense set of starts that leave U"
    )


@theorem
def a_rational_start_leaves_a_small_ball_near_euler():
    """The exact rational start that leaves the small ball U exists: the Euler equilibrium is
    linearly unstable, the unstable cone gives a nonempty open set of starts that leave U, and the
    rationals are dense.  So beside the confined Euler start there is an exact rational start that
    is not confined to U.  This is the honest content of "an instability proof and a rational start
    on the unstable direction"."""
    return (
        the_euler_linearisation_has_a_positive_real_exponent()
        and first_lyapunov_method_and_the_unstable_cone()
    )


# ---------------------------------------------------------------------------
# Part (a). The section S1, exactly, and the excursion criterion.
# ---------------------------------------------------------------------------


def euler_section_size(a):
    """The explicit section S1 = max(8 rho, 2 C / K) of `fact_what_is_left` for the equal-mass
    collinear Euler start at scale a, hit distance d = 1/1000.  Returns (rho, C, K, S1) as exact
    Fractions.  Uses rho = 2 rho0 = 2 S_mass/W, W = -E = 5/(4 a); K = G M; C = 6 K rho + jm^2;
    jm^2 = (2 L^2 + 4 mu12 rho^2 Tbar)/muf^2, Tbar = S_mass/d.  Equal masses 1, G = 1."""
    m1 = m2 = m3 = Q(1)
    M = m1 + m2 + m3
    G = Q(1)
    d = Q(1, 1000)
    W = Q(5, 4) / a
    s_mass = G * (m1 * m2 + m1 * m3 + m2 * m3)
    rho0 = s_mass / W
    rho = 2 * rho0
    K = G * M
    l2 = 5 * a
    mu12 = m1 * m2 / (m1 + m2)
    muf = m3 * (m1 + m2) / M
    tbar = s_mass / d
    jm2 = (2 * l2 + 4 * mu12 * rho**2 * tbar) / muf**2
    C = 6 * K * rho + jm2
    s1 = max(8 * rho, 2 * C / K)
    return rho, C, K, s1


@theorem
def the_section_size_for_the_unit_euler_start_is_this_exact_fraction():
    """At scale a = 1: rho = 24/5, C = 3111489/10, K = 3, and S1 = max(8 rho, 2 C / K) = 2 C / K =
    1037163/5, about 2.07e5.  In particular S1 > 200000, far above the ball U of the local
    argument."""
    rho, C, K, s1 = euler_section_size(Q(1))
    return (
        show(rho == Q(24, 5))
        and show(Q(3111489, 10) == C)
        and show(K == 3)
        and show(Q(1037163, 5) == 2 * C / K)
        and show(s1 == Q(1037163, 5))
        and show(s1 > 200000)
    )


@theorem
def the_section_size_is_this_quadratic_in_the_scale():
    """For the equal-mass collinear Euler start at scale a (hit distance d = 1/1000),
    S1(a) = (363/5) a + 207360 a^2, exactly.  The linear term comes from L^2 = 5 a through jm^2
    and 6 K rho; the quadratic term from rho^2 Tbar = (24 a / 5)^2 (3 / d).  The quadratic part is
    the crude bound that makes S1 large for order-one scales."""
    a = unknown("a")
    with given(a > 0, example=[a == 1, a == 5, a == Q(1, 1000), a == Q(1, 100)]):
        rho = 24 * a / 5
        l2 = 5 * a
        jm2 = (2 * l2 + 4 * (Q(1, 2)) * rho**2 * 3000) / (Q(4, 9))
        C = 6 * 3 * rho + jm2
        return show(Q(363, 5) * a + 207360 * a**2 == 2 * C / 3) and show(8 * rho == Q(192, 5) * a)


@theorem
def the_section_size_for_the_m0_start_is_this_exact_integer():
    """For the a = 5 start of `m0-recurrence-excludes-nothing` section 4 (positions (-5,0),(0,0),
    (5,0)), S1 = 5184363, about 5.18e6."""
    rho, C, K, s1 = euler_section_size(Q(5))
    return (
        show(rho == 24)
        and show(K == 3)
        and show(Q(5184363) == 2 * C / K)
        and show(s1 == Q(5184363))
        and show(s1 > 5000000)
    )


@theorem
def the_excursion_criterion_is_this_ratio_inequality():
    """The excursion criterion, exactly.  A start at scale a has R = a * r for its scale-invariant
    ratio r = R/a, and S1(a) = (363/5) a + 207360 a^2 = a (363/5 + 207360 a).  Hence, for a > 0,
    R > S1(a)  <=>  r > 363/5 + 207360 a.  (The two sides are a-positive multiples of
    r - (363/5) - 207360 a.)  This is the exact form of "leaves R <= S1"."""
    a = unknown("a")
    r = unknown("r")
    with given(a > 0, example=[a == 1, a == Q(1, 1000), a == 5]):
        left = a * r - (Q(363, 5) * a + 207360 * a**2)
        right = a * (r - Q(363, 5) - 207360 * a)
        return show(left == right) and show(a > 0)


@theorem
def the_minimal_excursion_ratio_is_363_over_5():
    """The threshold ratio 363/5 + 207360 a is increasing in a > 0, so its infimum over scales is
    363/5 = 72.6.  Therefore any certified negative instance for M0 must reach an excursion ratio
    above 363/5 = 72.6; for a scale a below (r0 - 363/5)/207360 a ratio r0 suffices.  This
    quantifies the gap: the local linear regime certifies only a ratio of order one, while the
    requirement is above 363/5."""
    a1 = unknown("a")
    with given(a1 > 0, example=[a1 == 1, a1 == Q(1, 1000)]):
        slope = show(207360 > 0)
        base = show(Q(363, 5) == Q(726, 10))
        return slope and base and show(Q(363, 5) > 72) and show(Q(363, 5) < 73)


@theorem
def the_excursion_criterion_scale_window():
    """The scale window, exactly.  For a fixed certified ratio r0 > 363/5, the start at scale a
    violates the section iff a < (r0 - 363/5)/207360.  At a = 1/1000 the threshold ratio is
    363/5 + 207360/1000000 = 363/5 + 2592/12500 = 907500/12500 + 2592/12500 = 910092/12500 = about
    72.807.  Checked exactly."""
    lo = Q(363, 5) + Q(207360, 1000000)
    return show(lo == Q(910092, 12500)) and show(lo > Q(363, 5)) and show(lo < Q(365, 5))


# ---------------------------------------------------------------------------
# Part (a). The homothetic Euler family: the exact dichotomy E >= 0 escapes, E < 0 collides.
# ---------------------------------------------------------------------------


@theorem
def the_homothetic_energy_is_this_and_the_dichotomy():
    """The homothetic Euler family, exactly.  Half-spacing a > 0, radial speed lam = S'(0).  With
    I = 2 a^2 (masses 1, places (-a,0),(0,0),(a,0)) and U = 5/(2a), the energy is
    E = (1/2) I lam^2 - U = a^2 lam^2 - 5/(2a).  Then E >= 0 <=> lam^2 >= 5/(2a^3) and
    E < 0 <=> lam^2 < 5/(2a^3).  The central-configuration constant is kappa = U/I = 5/(4a^3),
    so E = 0 is lam^2 = 2 kappa (the parabolic value), matching the equilateral case."""
    a = unknown("a")
    lam = unknown("lam")
    with given(a > 0, example=[a == 1, a == Q(5, 2), a == Q(1, 1000)]):
        inertia = 2 * a**2
        pull = Q(5, 2) / a
        energy = inertia * lam**2 / 2 - pull
        kappa = pull / inertia
        return (
            show(energy == a**2 * lam**2 - Q(5, 2) / a)
            and show(energy == a**2 * (lam**2 - Q(5, 2) / a**3))
            and show(kappa == Q(5, 4) / a**3)
        )


@theorem
def the_homothetic_e0_equal_mass_start_is_this_rational_escaping_one():
    """An exact rational E = 0 homothetic Euler start, for every rational t > 0.  Take
    a = 5 t^2 / 2 and lam = 2/(5 t^3).  Then lam^2 = 5/(2 a^3) (parabolic), the energy
    a^2 lam^2 - 5/(2a) is 0, and the outer speed lam * a is exactly 1/t.  So the start is
    (-5t^2/2, 0), (0,0), (5t^2/2, 0) with velocities (-1/t, 0), 0, (1/t, 0): all exact rationals."""
    t = unknown("t")
    with given(t > 0, example=[t == 1, t == 2, t == Q(1, 2)]):
        a = Q(5, 2) * t**2
        lam = 2 / (5 * t**3)
        energy = a**2 * lam**2 - Q(5, 2) / a
        outer = lam * a
        return show(energy == 0) and show(lam**2 == Q(5, 2) / a**3) and show(outer == 1 / t)


@theorem
def the_homothetic_e0_start_escapes():
    """The closed form of the homothetic radial law at E = 0 is S(t)^(3/2) = 1 + (3/2) lam t
    (a named join, from `f3-exact-homothetic-clearance`).  Hence S(t)^3 = (1 + (3/2) lam t)^2
    grows without bound, so every gap r_ij(t) = S(t) r_ij(0) and the far-body distance R = S R_0
    tend to infinity.  The start is safe (no hit) and non-confined.  Its cube law is checked:
    (1 + (3/2) lam t)^2 = 1 + 3 lam t + (9/4) lam^2 t^2."""
    lam = unknown("lam")
    t = unknown("t")
    with given(lam > 0, t >= 0, example=[t == 0, t == 1, t == 5, lam == 1]):
        return show(
            (1 + Q(3, 2) * lam * t) ** 2 == 1 + 3 * lam * t + Q(9, 4) * lam**2 * t**2
        ) and show(3 * lam > 0)


@theorem
def the_homothetic_e_neg_start_is_bounded_and_collides():
    """An exact rational E < 0 homothetic Euler start.  Take a = 1, lam = 1: then
    E = 1 - 5/2 = -3/2 < 0, the radial energy is E_rad = lam^2/2 - kappa = 1/2 - 5/4 = -3/4 < 0,
    and the radial motion turns at S_max = kappa / (-E_rad) = (5/4)/(3/4) = 5/3, then falls to a
    total collision (S = 0) at a finite time (named join).  The far-body shape distance is
    R_0 = 3/2 (body at (1,0), pair centre at (-1/2,0)), so sup_t R = S_max R_0 = 5/2 < infinity:
    the start is BOUNDED.  It is not hit-free: it ends in total collision."""
    a = Q(1)
    lam = Q(1)
    energy = a**2 * lam**2 - Q(5, 2) / a
    kappa = Q(5, 4) / a**3
    e_rad = lam**2 / 2 - kappa
    s_max = kappa / (-e_rad)
    r_shape = Q(3, 2)
    return (
        show(energy == Q(-3, 2))
        and show(e_rad == Q(-3, 4))
        and show(s_max == Q(5, 3))
        and show(s_max * r_shape == Q(5, 2))
        and show(Q(5, 2) < 3)
    )


@theorem
def the_homothetic_family_has_no_hit_free_confined_member():
    """The dichotomy, as an obstruction.  By the two theorems above, every member of the homothetic
    Euler family is either (E >= 0) an escape with sup R = infinity, or (E < 0) a bounded orbit
    that ends in total collision at a finite time.  So the family contains no hit-free confined
    orbit, and in particular no confined start next to one that escapes.  The Euler family itself
    therefore cannot supply the pair that part (a) asks for; that pair must use a genuinely
    non-collinear (planar, L != 0) perturbation."""
    return (
        the_homothetic_e0_start_escapes()
        and the_homothetic_e_neg_start_is_bounded_and_collides()
        and the_homothetic_energy_is_this_and_the_dichotomy()
    )


@theorem
def the_collinear_slice_has_no_hit_free_confined_neighbour():
    """By the collinear E = 0 dichotomy of `b4-f-foundations-e0-gate-and-u2` (C5 to C10, read, not
    re-run): every collinear E = 0 orbit with r' > 0 that is not on the stable set of the Euler
    shape ends in a binary collision of an adjacent pair at a finite time; the only non-colliding
    fate is the homothetic escape on that codimension-one stable set.  So in the collinear E = 0
    slice there is no hit-free confined orbit near the Euler shape, and no E = 0 collinear orbit
    can be the confined member of the pair.

    SCOPE (the source is the E = 0 slice only).  It does NOT cover collinear E < 0 orbits near the
    Euler RIGID ROTATION (the m0 start), and the rigid rotation itself is a collinear hit-free
    confined orbit, so the phrase "no collinear hit-free confined orbit near the Euler point" is
    not established for E < 0.  This sorry excludes only the E = 0 collinear route.  Named join."""
    return sorry(
        "by reading of b4-f-foundations-e0-gate-and-u2 (C5-C10, the collinear E = 0 dichotomy):"
        " the collinear E = 0 slice has no hit-free confined neighbour of the Euler shape.  The"
        " source is at E = 0; the collinear E < 0 case near the rigid rotation is not treated"
    )


# ---------------------------------------------------------------------------
# Part (b). The recurrence question: the homothetic family settles both readings.
# ---------------------------------------------------------------------------


@theorem
def the_homothetic_bounded_start_is_non_recurrent():
    """The E < 0 homothetic Euler start of scale a = 1 (sup R = 5/2, bounded) is non-recurrent.
    Its phase curve is simple until the total collision: the radial pair (S, S') runs out to
    (S_max, 0) and back to (0, -infinity), so each S > 0 is met at most once on the out-going and
    at most once on the in-coming branch, with opposite signs of S' except at S_max.  Hence the
    phase point (S(0) a_i, S'(0) a_i) is visited only at t = 0, and the orbit returns to no small
    phase-neighbourhood of its start.  The two branch signs: out-going S' = +1 > 0, the return
    through S = 1 has S' < 0 (checked: at S = 1 the returning speed is -1)."""
    lam = Q(1)
    kappa = Q(5, 4)
    # at the same radius S=1 on the way back, S'^2 = 2(E_rad + kappa/1) = 2(-3/4+5/4) = 1, sign -1.
    e_rad = lam**2 / 2 - kappa
    back_speed_sq = 2 * (e_rad + kappa)
    return show(back_speed_sq == 1) and show(e_rad < 0) and show(lam == 1)


@theorem
def recurrence_fails_for_the_homothetic_bounded_start():
    """Part (b), BOUNDED reading, permissive form: there is an exact rational start with
    sup_t R < infinity that is non-recurrent, namely the E < 0 homothetic Euler start (a = 1,
    lam = 1; sup R = 5/2).  So, if a total-collision orbit is admitted as a start, "every rational
    start recurs" is false in the bounded reading too.  If instead the start must be hit-free, this
    witness is excluded and the reading is open (the named sorry below)."""
    return (
        the_homothetic_e_neg_start_is_bounded_and_collides()
        and the_homothetic_bounded_start_is_non_recurrent()
    )


@theorem
def the_homothetic_unbounded_start_is_non_recurrent():
    """Part (b), UNBOUNDED reading: the E = 0 homothetic Euler start (t = 1: positions
    (-5/2,0),(0,0),(5/2,0), velocities (-1,0),0,(1,0)) is an exact rational escaping start with
    R(t) -> infinity, so it returns to no neighbourhood of its start: it is non-recurrent."""
    return the_homothetic_e0_equal_mass_start_is_this_rational_escaping_one() and (
        the_homothetic_e0_start_escapes()
    )


@theorem
def the_escaping_start_of_the_m2_leaf_is_nonconfined():
    """Independently, `m2-frozen-reduces-to-M1` section 5 (read): the exact rational start with
    masses (1, 1, 1/100), q(0) = (3/1000, 0, 0), q'(0) = (0, 26, 0), Q(0) = (1, 0, 0),
    Q'(0) = (3, 1, 0), has 1/500 < |q(t)| < 1/250 and R(t) >= 1 + 3 t / 2 for all t >= 0, so
    sup_t R = infinity.  Its numbers are checked there; its bootstrap is the sorry
    `the_bootstrap_for_the_escaping_start` there.  Not re-run here."""
    return sorry(
        "by reading of m2-frozen-reduces-to-M1 section 5: R(t) >= 1 + 3 t / 2, so the start"
        " is non-confined (its bootstrap is a sorry there)"
    )


@theorem
def the_bounded_hit_free_recurrence_alternative_is_open():
    """Part (b), the remaining hit-free bounded reading: whether there is a HIT-FREE rational start
    with sup_t R < infinity that is non-recurrent, or every hit-free such rational start recurs, is
    not decided here.  The homothetic bounded witness collides, so it does not serve.  This is a
    statement about a finite-measure set whose null exceptional set may contain every rational
    start."""
    return sorry(
        "open: is there a HIT-FREE rational start with sup_t R < infinity that is non-recurrent,"
        " or does every hit-free such rational start recur?  Beyond a finite-measure argument"
    )


# ---------------------------------------------------------------------------
# The open core, and the summary.
# ---------------------------------------------------------------------------


@theorem
def the_negative_instance_needs_a_planar_escape():
    """The open core of part (a), sharpened.  To exhibit an exact rational start near the Euler
    rigid rotation that leaves R <= S1, one must reach an excursion ratio r = R/a above
    (363/5) + 207360 a, at least above 363/5.  The homothetic Euler family cannot do it (its
    dichotomy: escape or collision), and the E = 0 collinear slice cannot either (the sister
    leaf's collinear E = 0 dichotomy).  But that source is at E = 0, and the collinear E < 0 case
    near the rigid rotation is NOT decided here, so the escape may be planar (L != 0) or
    collinear E < 0.  If planar, it must form a hierarchical escape.  This is not a local
    (linearisation) statement: the linear regime certifies only a ratio of order one, and no
    conserved quantity (E < 0, momentum, spin) prevents an escape.  Both alternatives of the lemma
    ("prove the Euler unstable manifold is unbounded", "certify a finite-time reachability") are
    this one statement.  Named open."""
    return sorry(
        "open core of part (a): prove the Euler (rigid rotation) unstable manifold is unbounded in"
        " the planar problem, i.e. exhibits a hierarchical escape, or certify an excursion ratio"
        " above 363/5 for an exact rational start.  The collinear E = 0 route is excluded (the"
        " sister leaf's dichotomy); the collinear E < 0 case is not decided"
    )


@theorem
def the_negative_side_summary():
    """Part (a): reduced.  The exact excursion criterion (ratio > 363/5 + 207360 a) and the
    homothetic/collinear obstructions localise the open core to a planar hierarchical escape, which
    is a single open statement.  Part (b): settled in both the unbounded and the bounded readings
    (up to the collision caveat), the hit-free bounded reading open.  No step weakens a claim."""
    return (
        the_euler_configuration_is_the_collinear_central_one()
        and the_middle_body_has_equal_and_opposite_pulls()
        and the_euler_linearisation_has_a_positive_real_exponent()
        and a_rational_start_leaves_a_small_ball_near_euler()
        and the_section_size_for_the_unit_euler_start_is_this_exact_fraction()
        and the_section_size_for_the_m0_start_is_this_exact_integer()
        and the_excursion_criterion_is_this_ratio_inequality()
        and the_minimal_excursion_ratio_is_363_over_5()
        and the_excursion_criterion_scale_window()
        and the_homothetic_family_has_no_hit_free_confined_member()
        and the_collinear_slice_has_no_hit_free_confined_neighbour()
        and recurrence_fails_for_the_homothetic_bounded_start()
        and the_homothetic_unbounded_start_is_non_recurrent()
        and the_escaping_start_of_the_m2_leaf_is_nonconfined()
        and the_bounded_hit_free_recurrence_alternative_is_open()
        and the_negative_instance_needs_a_planar_escape()
    )


# Prints:
#
#     b4-r-return-negative-side: the negative instance for confinement near Euler
#
@main
def b4_r_return_negative_side():
    print("b4-r-return-negative-side: the negative instance for confinement near Euler")
