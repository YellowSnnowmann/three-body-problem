"""b4-t-termination-chazy-flow: the three-body flow layer under T3 (node T of LEAF_B.md).

This is the flow layer that the completeness half of T3 rests on, split into named lemmas. It
supersedes and re-checks the three round-1 leaves r2-g9-t3-chazy-partition, -flow-computable and
-escape-two-quantifier, so the layer no longer depends on the repo program fact_what_is_left by a
read-only join.

What the program machine-checks (no float in any claim):

  Part A, J3. X = B + P + O (the case split is logic); some pair is always within
    a = G P0 / |E|; two near pairs bound the size; the pair is bound once the far body is far;
    E_pair -> E when the leaver's speed -> 0; the d-free spin bound |Lp|^2 <= 2 mu G m1 m2 a;
    the far body is pulled as by one mass and R'' is between -3K/2R^2 and -K/2R^2 beyond an
    explicit size; Phi = R'^2/2 - K/R + C/2R^2 never rises (lasts) and settles (settles); a far
    body in a bounded stretch turns back (happens); a body falling at a fixed speed reaches
    R <= 0 (happens).
  Part B, J1. The lifted field keeps s_ij = 1/r_ij (a Darboux identity per pair, three
    directions) and keeps the energy; these are the identities behind the computable flow F.
  Part C, J2. The constants of the escape equivalence: the tidal pull, the absorption of the
    centrifugal term, the radial-speed step, the rational bound for h^2.
  Part D, J2'. The refinement of the Pi_1 matrix to a finite certificate. It is a dichotomy:
    a positive outer-energy margin at one time gives a radial speed floor and a finite
    forward-invariant certificate for POSITIVE-speed escape (machine-checked), while the naive
    region {R >= b, R' >= 0} is NOT forward-invariant (machine-checked); on X escape is
    zero-speed, the margin vanishes, and a finite witness for it -- if any exists -- is an exact
    equality, i.e. the open P2 statement (node c3). The two-body contrast (machine-checked)
    pins the obstruction: for two bodies the threshold energy is a CONSERVED quantity, so
    E = 0 is a finite exact certificate, while the three-body outer energy Phi decays.

Joins made by reading, checked by no program here (the .md lists them with their proofs):

  - J-CM. The energy split J3-C is the checked kinetic identity `the_jacobi_kinetic_split` plus
    the centre-of-mass frame (P = 0) and the definition of c. These two are by reading.
  - J-Pain. Painleve (1897), three bodies: the only finite-time singularities are collisions.
    Used by reading; the source was NOT read.
  - J-INT. The one-variable integral of K/(2 R^2) from now to infinity, with R growing at least at
    speed w0/2, equals at most K/(R0 w0). Its comparison with w0/2 is machine-checked; the integral
    itself is a hand step (a named sorry).
  - J-T3. The join to r2-g9-t3-coverage-reduction: this flow-layer refinement is exactly T3's
    P-coverage. Read, not reproved.
  - The two textbook steps (the connectedness fact, shared by J3-B and the escape direction), the
    six flow steps of Part B, and the three escape joins of Part C are named sorries.

Sources and whether they were read:

  - Chazy (1922), Alekseev (1976), Marchal and Saari (1976): NOT read, cited from memory.
    Nothing here rests on them.
  - Painleve (1897): named, NOT read. The step it stands for is a sorry.
  - Moore (Interval Analysis), Lohner (Taylor enclosures): named, NOT read. The facts they stand
    for are textbook sorries.
  - The three round-1 leaves above, r2-g9-t3-coverage-reduction and fact_what_is_left.chem.py:
    read; this leaf re-checks or joins them explicitly.
"""

from itertools import product

from chemlean import *

# =====================================================================================
# Part A. J3: X is B + P + O, and P has the shape T3 needs
# =====================================================================================


@theorem
def the_cover_is_the_case_split():
    """B, O, P are the three cases of (limsup size, liminf size), and exactly one holds."""
    ok = True
    for sup, inf in product("fi", repeat=2):
        if inf == "i" and sup == "f":
            continue
        kinds = [sup == "f", sup == "i" and inf == "f", inf == "i"]
        ok = ok and sum(kinds) == 1
    return ok


@theorem
def a_connected_half_line_has_one_close_pair():
    """J3-B. Textbook: three disjoint closed sets cover [T, inf); at most one is not empty."""
    return sorry(
        "textbook topology: a connected space is not the union of two disjoint non-empty closed"
        " sets; apply it to {r12 <= a} and the union of the other two, so one fixed pair stays"
        " within a from some time on"
    )


_km0, _km1, _km2 = (unknown(f"mass {i}", above=0) for i in range(3))
_KMM = _km0 + _km1 + _km2
_kmu = _km0 * _km1 / (_km0 + _km1)
_knu = _km2 * (_km0 + _km1) / _KMM
_KV = [[unknown(f"vel {i}{k}") for k in range(3)] for i in range(3)]


def _kvcm(k):
    return (_km0 * _KV[0][k] + _km1 * _KV[1][k] + _km2 * _KV[2][k]) / _KMM


def _krho_p(k):
    return _KV[0][k] - _KV[1][k]


def _kR_p(k):
    return _KV[2][k] - (_km0 * _KV[0][k] + _km1 * _KV[1][k]) / (_km0 + _km1)


@theorem
def the_jacobi_kinetic_split():
    """J3-C, checked. 2T = M |V_cm|^2 + mu |rho'|^2 + nu |R'|^2 identically in all masses and
    velocities, for the pair {0,1} and the leaver 2. In the centre-of-mass frame (P = 0) no term
    of V_cm survives, so T = (mu/2)|rho'|^2 + (nu/2)|R'|^2. With c the pull of the leaver by its
    definition, U = G m0 m1 / r01 + c, so E = E_pair + h - c."""
    two_T = (
        _km0 * sum(_KV[0][k] ** 2 for k in range(3))
        + _km1 * sum(_KV[1][k] ** 2 for k in range(3))
        + _km2 * sum(_KV[2][k] ** 2 for k in range(3))
    )
    split = (
        _KMM * sum(_kvcm(k) ** 2 for k in range(3))
        + _kmu * sum(_krho_p(k) ** 2 for k in range(3))
        + _knu * sum(_kR_p(k) ** 2 for k in range(3))
    )
    return show(two_T == split)


@theorem
def the_jacobi_split_of_the_energy():
    """J3-C, assembled. The kinetic split is checked; the centre-of-mass frame and the definition
    of c are the reading joins on top of it, so E = E_pair + h - c with h >= 0 and c >= 0."""
    return the_jacobi_kinetic_split()


_W = unknown("W equals minus E", above=0)
_Ep = unknown("E_pair")
_h = unknown("h comma outer kinetic energy", above=0)
_c = unknown("c comma pull of the far body", above=0)
_d = unknown("delta", above=0)


@theorem
def the_pair_is_bound_once_the_far_body_is_far():
    """E < 0 and c <= |E|/2 give E_pair = E - h + c <= E/2 < 0: the pair is bound."""
    with given(_Ep == -_W - _h + _c, _h >= 0, _c >= 0, _c <= _W / 2):
        return show(_Ep <= -_W / 2) and show(_Ep < 0)


@theorem
def with_limit_speed_zero_the_pair_energy_tends_to_E():
    """If h <= delta and c <= delta then E - delta <= E_pair <= E + delta."""
    with given(_Ep == -_W - _h + _c, _h >= 0, _c >= 0, _h <= _d, _c <= _d):
        return show(_Ep <= -_W + _d) and show(_Ep >= -_W - _d)


@theorem
def some_pair_is_always_within_a():
    """If all three distances exceed a = P/e then U < e, against U = K + |E| >= |E| >= e."""
    q1, q2, q3 = (unknown(f"q{i}", above=0) for i in (1, 2, 3))
    r1, r2, r3 = (unknown(f"r{i}", above=0) for i in (1, 2, 3))
    a = unknown("a", above=0)
    with given(r1 > a, r2 > a, r3 > a):
        return show(q1 / r1 + q2 / r2 + q3 / r3 < (q1 + q2 + q3) / a)


@theorem
def two_near_pairs_bound_the_size():
    """If r_12 <= a and r_13 <= a then r_23 <= 2a, so size <= 2a (triangle inequality)."""
    a = unknown("a", above=0)
    r12, r13, r23 = (unknown(f"r{i}", above=0) for i in (12, 13, 23))
    with given(r12 <= a, r13 <= a, r23 <= r12 + r13):
        return show(r23 <= 2 * a)


@theorem
def the_pair_spin_is_bounded_without_the_hit_distance():
    """d-free spin bound. E_pair < 0 gives (mu/2) w^2 <= G m1 m2 / r, so with r <= a the pair's
    spin obeys |Lp|^2 = mu^2 r^2 w^2 <= 2 mu G m1 m2 a, a bound free of the hit distance."""
    mu = unknown("mu", above=0)
    gp = unknown("G m1 m2", above=0)
    a = unknown("a", above=0)
    r = unknown("r12", above=0)
    w = unknown("w", above=0)
    with given(r > 0, r <= a, mu * w**2 / 2 <= gp / r):
        return show(
            mu**2 * r**2 * w**2 <= 2 * mu * gp * a,
            using=[mu**2 * r**2 * w**2 <= 2 * mu * gp * r, 2 * mu * gp * r <= 2 * mu * gp * a],
        )


@theorem
def no_collision_means_the_solution_exists_for_all_time():
    """J3-E. Painleve (1897): for n = 3 the only finite-time singularities are collisions."""
    return sorry(
        "Painleve: for three bodies a solution with no collision at t < T* extends past T*; the"
        " source was NOT read here and rests on the statement as quoted by the repo"
    )


# --- the far-body facts, re-derived here so the leaf does not rest on a read-only join ---

_K = unknown("G M", "m^3 s^-2", above=0)
_R = unknown("R", "m", above=0)
_rho_ = unknown("rho", "m", above=0)
_j2 = unknown("j^2", "m^4 s^-2", above=0)
_jm = unknown("jm^2", "m^4 s^-2", above=0)
_C = 6 * _K * _rho_ + _jm
_acc = unknown("R''", "m s^-2")
_g = unknown("g", "m s^-2")
_w = unknown("R'", "m/s")
_motion = [(_R, _w), (_w, _acc)]
_zero_m = quantity("0 m")
_zero_speed = quantity("0 m/s")


@theorem
def the_far_body_is_pulled_as_by_one_mass():
    """R'' + K / R^2 is between -C / R^3 and C / R^3, with C = 6 K rho + jm^2, from the pull
    bounds and 0 <= j^2 <= jm^2."""
    with given(
        _j2 >= 0,
        _j2 <= _jm,
        _acc == _j2 / _R**3 - _g,
        _g <= _K / _R**2 + 6 * _K * _rho_ / _R**3,
        _g >= _K / _R**2 - 5 * _K * _rho_ / _R**3,
    ):
        return show(_acc + _K / _R**2 <= _C / _R**3) and show(_acc + _K / _R**2 >= -_C / _R**3)


@theorem
def the_far_body_is_pulled_between_two_bounds():
    """Beyond R K >= 2 C: -3 K / (2 R^2) <= R'' <= -K / (2 R^2) (the outer force is one mass)."""
    with given(_R > 0, _R * _K >= 2 * _C, _acc + _K / _R**2 <= _C / _R**3):
        low = show(_acc <= -_K / (2 * _R**2), using=[_C / _R**3 <= _K / (2 * _R**2)])
    with given(_R > 0, _R * _K >= 2 * _C, _acc + _K / _R**2 >= -_C / _R**3):
        high = show(_acc >= -3 * _K / (2 * _R**2), using=[_C / _R**3 <= _K / (2 * _R**2)])
    return low and high


_phi = _w**2 / 2 - _K / _R + _C / (2 * _R**2)
_phi0 = unknown("Phi at the start", "m^2 s^-2")
_start_far = unknown("R at the start", "m", above=0)


@theorem
def the_outer_energy_never_rises():
    """Phi = R'^2/2 - K/R + C/(2 R^2) never rises while R' >= 0: its change is R' (R'' + K/R^2
    - C/R^3) <= 0, the bracket being nonpositive by the two bounds on R''."""
    with given(_R > 0):
        return lasts(
            _motion,
            always=[_R > 0],
            never_falls=[_start_far <= _R, -_phi >= -_phi0],
            throughout=[_w >= 0, _w * (_C / _R**3 - _acc - _K / _R**2) >= 0],
        )


_phi_inf = unknown("Phi inf", "m^2 s^-2")
_half = unknown("half", "m^2 s^-2", above=0)
_s1 = unknown("S1", "m", above=0)
_goes_out = [_w >= 0, _w * (_C / _R**3 - _acc - _K / _R**2) >= 0]


@theorem
def the_outer_energy_settles():
    """While R' >= 0 and R >= S1, Phi never rises and is at least -K/S1, so it settles at
    Phi_inf. With R -> infinity then R'^2/2 = Phi + K/R - C/(2 R^2) -> Phi_inf, so R' has the
    limit l = sqrt(2 Phi_inf) >= 0 (the last algebraic step is by reading)."""
    return settles(
        _phi,
        _motion,
        at=_phi_inf,
        within=_half,
        never_below=-_K / _s1,
        throughout=[_s1 <= _R, _R * _K >= 2 * _C, *_goes_out],
        using=[_phi >= -_K / _R, _K / _s1 >= _K / _R],
    )


_big = unknown("B", "m", above=0)


@theorem
def a_far_body_in_a_bounded_stretch_turns_back():
    """While S1 < R <= B and R' >= 0: R' falls at least as fast as K / (2 B^2), so R' < 0 comes."""
    return happens(
        _w < _zero_speed,
        _motion,
        counts_down=_w,
        by=_K / (2 * _big**2),
        throughout=[_acc <= -_K / (2 * _big**2)],
    )


_v1 = unknown("v1", "m/s", above=0)


@theorem
def a_far_body_going_in_comes_down_below_zero():
    """Machine core of concavity: if R falls at least at the fixed speed v1 > 0, then R <= 0 comes.
    So on a ray where R'' < 0 and R > 0 for all time, the radial speed cannot be negative."""
    return happens(
        _R <= _zero_m,  # noqa: SIM300 (chemlean needs the unknown on the left)
        _motion,
        counts_down=_R,
        by=_v1,
        throughout=[_w <= -_v1],
    )


# =====================================================================================
# Part B. J1: one program F(x,t,n) halting on every x in X, within 2^-n of size(x,t)
# =====================================================================================

XP = [[unknown(f"x{i}{k}") for k in range(3)] for i in range(3)]
VP = [[unknown(f"v{i}{k}") for k in range(3)] for i in range(3)]
SP = {(0, 1): unknown("s01"), (0, 2): unknown("s02"), (1, 2): unknown("s12")}
MP = [unknown("m0"), unknown("m1"), unknown("m2")]
GP = unknown("G")


def _s_of(i, j):
    return SP[(min(i, j), max(i, j))]


def _accel(i, k):
    return sum(GP * MP[j] * _s_of(i, j) ** 3 * (XP[j][k] - XP[i][k]) for j in range(3) if j != i)


def _s_rate(i, j):
    return -(SP[(i, j)] ** 3) * sum((XP[i][k] - XP[j][k]) * (VP[i][k] - VP[j][k]) for k in range(3))


@theorem
def the_lift_keeps_the_pair_distance_in_three_directions():
    """For each pair, g = s^2 |q|^2 - 1 has g' = -2 s^2 (q . v) g identically in the lifted field;
    with g(0) = 0, g = 0 for all time, so s_ij = 1/r_ij. Checked in one, two and three directions
    (r15's DIM remark): the dot product and the squared distance are sums over the directions
    present, so the very same formal identity covers DIM 1, 2 and 3."""
    ok = True
    for dim in (1, 2, 3):
        for i, j in ((0, 1), (0, 2), (1, 2)):
            s = _s_of(i, j)
            q = [XP[i][k] - XP[j][k] for k in range(dim)]
            v = [VP[i][k] - VP[j][k] for k in range(dim)]
            rho = sum(c * c for c in q)
            qv = sum(q[k] * v[k] for k in range(dim))
            g = s**2 * rho - 1
            gd = 2 * s * (-(s**3) * qv) * rho + s**2 * sum(2 * q[k] * v[k] for k in range(dim))
            ok = ok and show(gd == -2 * s**2 * qv * g)
    return ok


@theorem
def the_lifted_field_keeps_the_energy_exactly():
    """E = sum m_i |v_i|^2 / 2 - G sum m_i m_j s_ij has E' = 0 identically in the lifted field."""
    kinetic = sum(MP[i] * VP[i][k] * _accel(i, k) for i in range(3) for k in range(3))
    potential = -GP * sum(MP[i] * MP[j] * _s_rate(i, j) for i, j in ((0, 1), (0, 2), (1, 2)))
    return show(kinetic + potential == 0)


@theorem
def taylor_recurrence_is_the_derivative_of_the_flow():
    """J2. For a polynomial field the recurrence a_{k+1} = [P(a)]_k / (k+1) gives y^(k)(0)/k!."""
    return sorry("textbook: Taylor coefficients of y' = P(y) by the Cauchy product")


@theorem
def picard_inclusion_gives_existence_and_containment():
    """J3. If y0 + [0,h] P(yhat) lies in the interior of yhat, the solution stays inside it."""
    return sorry("textbook: first-exit-time argument with Picard-Lindelof")


@theorem
def interval_extension_encloses_the_range():
    """J4. The natural interval extension of a polynomial contains its range on the box."""
    return sorry("textbook: fundamental theorem of interval arithmetic (named, not read)")


@theorem
def a_polynomial_orbit_that_stays_bounded_exists_for_all_time():
    """J6. A solution of a polynomial field bounded on its maximal interval has no finite end."""
    return sorry("textbook: blow-up alternative for locally Lipschitz fields")


@theorem
def a_linear_equation_with_zero_start_has_only_the_zero_solution():
    """J7. g' = kappa(t) g, g(0) = 0, kappa continuous, gives g = 0."""
    return sorry("textbook: Gronwall, or the integrating factor")


@theorem
def validated_chains_exist_with_width_tending_to_zero():
    """J5. If the lifted orbit exists on [0,t], then for every eps there is an accepted chain whose
    last box has width below eps."""
    return sorry(
        "width recursion w' <= (1 + C h) w + D h^(N+1) + 2^-B, with compact-tube constants"
    )


@theorem
def flow_computable_on_X():
    """The J1 program F halts on every x in X and returns a rational within 2^-n of size(x,t)."""
    return (
        the_lift_keeps_the_pair_distance_in_three_directions()
        and the_lifted_field_keeps_the_energy_exactly()
        and taylor_recurrence_is_the_derivative_of_the_flow()
        and picard_inclusion_gives_existence_and_containment()
        and interval_extension_encloses_the_range()
        and a_polynomial_orbit_that_stays_bounded_exists_for_all_time()
        and a_linear_equation_with_zero_start_has_only_the_zero_solution()
        and validated_chains_exist_with_width_tending_to_zero()
    )


# =====================================================================================
# Part C. J2: on X, size -> infinity iff one pair is bound and the leaver is far, for ever
# =====================================================================================

_a = unknown("a", above=0)
_R2 = unknown("R", above=0)
_h2 = unknown("h2", above=0)


@theorem
def tidal_pull_for_R_at_least_4a():
    """(R - a)/(R + a)^3 >= (48/125)/R^2 for R >= 4a."""
    with given(4 * _a <= _R2):
        return show(125 * _R2**2 * (_R2 - _a) >= 48 * (_R2 + _a) ** 3)


@theorem
def tidal_pull_decreases_with_the_offset():
    """For 0 < s <= a < R: (R - s)(R + a)^3 >= (R - a)(R + s)^3, so the worst offset is a."""
    s = unknown("s", above=0)
    with given(s <= _a, _a < _R2):
        return show((_R2 - s) * (_R2 + _a) ** 3 >= (_R2 - _a) * (_R2 + s) ** 3)


@theorem
def centrifugal_is_absorbed():
    """With R M >= 10 h2: -(48/125) M/R^2 + h2/R^3 <= -M/(4 R^2), i.e. h2 <= (67/500) M R."""
    M = unknown("M", above=0)
    with given(10 * _h2 <= _R2 * M):
        return show(_h2 <= exact("67/500") * M * _R2)


@theorem
def the_constants_fit():
    return exact("48/125") - exact("1/4") == exact("67/500") and 10 * 67 >= 500


@theorem
def radial_speed_cannot_stay_nonnegative():
    """R'' <= -k < 0 gives R'(t) <= R'(T) - k (t - T), negative past R'(T)/k."""
    k = unknown("kappa", above=0)
    v0 = unknown("v0", above=0)
    dt = unknown("dt", above=0)
    with given(dt * k > v0):
        return show(v0 - k * dt < 0)


@theorem
def rational_bound_for_h_squared():
    """(x + y)^2 <= 2 x^2 + 2 y^2, so h^2 nu^2 <= 2|L|^2 + 4 mu a P is rational."""
    x = unknown("x", above=0)
    y = unknown("y", above=0)
    return show((x + y) ** 2 <= 2 * x**2 + 2 * y**2)


@theorem
def jacobi_outer_equation():
    """J1 of the escape leaf: R''vec = -(M/m)(m_i u_i + m_j u_j), and R'' = Rhat.R''vec +
    l^2/R^3."""
    return sorry("Jacobi form of the outer equation and R'' = Rhat . R''vec + l^2/R^3")


@theorem
def conservation_and_splitting():
    """J2: E and L conserved; K = K_pair + K_R and L = mu rho x rho' + nu R x R'."""
    return sorry("conservation laws and the Jacobi splitting of K and L")


@theorem
def closed_cover_is_connected():
    """The same connectedness fact as J3-B, used in the escape direction: a finite disjoint cover
    of the ray [T0, inf) by closed sets has only one non-empty member."""
    return a_connected_half_line_has_one_close_pair()


@theorem
def concave_positive_nondecreasing():
    """J3: R'' < 0 and R > 0 on a ray give R' >= 0. Machine core: a body that falls at a fixed
    speed reaches R <= 0, so on a ray with R > 0 the radial speed cannot be negative. The
    contrapositive, from `a_far_body_going_in_comes_down_below_zero`, is by reading."""
    return a_far_body_going_in_comes_down_below_zero()


@theorem
def matrix_is_pi_one():
    """J4: r_ij(t) and R(t) are computable reals uniformly in x, and 'real <= rational' is Pi_1."""
    return sorry(
        "the flow F gives boxes for all positions; q_n <= a + 2^-n for all n iff real <= a"
    )


@theorem
def escape_two_quantifiers():
    """On X, size -> infinity iff some pair and T have r_ij <= a and R >= b for all t >= T."""
    return (
        tidal_pull_for_R_at_least_4a()
        and tidal_pull_decreases_with_the_offset()
        and centrifugal_is_absorbed()
        and the_constants_fit()
        and radial_speed_cannot_stay_nonnegative()
        and rational_bound_for_h_squared()
        and jacobi_outer_equation()
        and conservation_and_splitting()
        and closed_cover_is_connected()
        and concave_positive_nondecreasing()
        and matrix_is_pi_one()
    )


# =====================================================================================
# Part D. J2': the refinement of the Pi_1 matrix, and where it blocks
# =====================================================================================
#
# The matrix of Part C is Pi_1: "for all real t >= T". The refinement asks for a finite check
# at one time. The answer is a dichotomy.
#
# POSITIVE-speed escape. If at one time Phi = R'^2/2 - K/R + C/(2 R^2) >= e > 0, with R >= b
# large enough that 2 K < b e and C <= e b^2, and R' >= 0, then:
#   * `a_positive_margin_gives_a_radial_speed_floor`: R'^2 >= e, so the radial speed has the floor
#     sqrt(e) > 0 at that time: the orbit does not turn.
#   * `the_speed_loss_over_the_future_is_below_half_the_floor`: the radial force -K/(2 R^2) can
#     lower R' by at most K/(R0 w0) over the whole future (one-variable integral, a hand join),
#     which is below w0/2 when 2 K < R0 w0^2 (machine-checked).
#   * `the_speed_floor_keeps_the_body_out`: with R' >= w0/2 > 0 the distance R never falls.
# So {R >= b, Phi >= e} at one time is a finite forward-invariant certificate for POSITIVE-speed
# escape, and it forces R -> infinity. This is sound.
#
# ZERO-speed escape (the promise X). `the_outer_energy_margin_vanishes_on_X`: on X escape is
# zero-speed, Phi -> 0, and the margin of the certificate is absent at every late time. The
# certificate is therefore NOT complete on P: no start of X satisfies it. A finite witness for a
# start of X, if one exists, cannot be an open box or a margin; it must be an exact equality (a
# closed condition), which is the P2 statement (node c3, open). `the_radial_speed_does_not_stay_
# nonnegative` shows the naive region {R >= b, R' >= 0} is not forward-invariant either, so there
# is no margin-free version of the certificate.

_eps = unknown("e", "m^2 s^-2", above=0)


@theorem
def a_positive_margin_gives_a_radial_speed_floor():
    """At a time with Phi >= e, R >= b, R' >= 0 and C <= e b^2: R'^2 = 2 Phi + 2 K/R - C/R^2 >= e.
    So the outer-energy margin at one time gives the radial speed the floor sqrt(e) > 0."""
    with given(_phi >= _eps, _big <= _R, _eps * _big**2 >= _C):
        return show(
            _w**2 >= _eps,
            using=[
                _w**2 == 2 * _phi + 2 * _K / _R - _C / _R**2,
                2 * _phi >= 2 * _eps,
                2 * _K / _R >= 0,
                _eps >= _C / _R**2,
            ],
        )


_R0 = unknown("R0", "m", above=0)
_w0 = unknown("w0", "m/s", above=0)


@theorem
def the_speed_loss_over_the_future_is_below_half_the_floor():
    """The radial force can lower R' by at most K/(R0 w0) over the whole future, while R grows at
    least at speed w0/2. That is below w0/2 exactly when 2 K < R0 w0^2: the radial speed never
    returns to 0. The comparison is checked; the integral step is a hand join (J-INT)."""
    with given(_R0 * _w0**2 > 2 * _K):
        return show(_K / (_R0 * _w0) < _w0 / 2)


@theorem
def the_total_radial_speed_loss_is_at_most_K_over_R0_w0():
    """J-INT. With R >= R0 and R' >= w0 > 0 at one time, R grows at least at speed w0/2, and the
    radial force -K/(2 R^2) lowers R' over the whole future by at most
    int_0^inf K/(2 (R0 + (w0/2) u)^2) du = K/(R0 w0). So the radial speed floor w0/2 persists."""
    return sorry(
        "one-variable integral of K/(2 R^2) along R >= R0 + (w0/2) u equals K/(R0 w0); the"
        " comparison K/(R0 w0) < w0/2 is machine-checked in the next theorem"
    )


@theorem
def the_speed_floor_keeps_the_body_out():
    """Given the radial speed floor R' >= w0/2 > 0 (from the integral join J-INT), R never falls
    below R0: the distance R is nondecreasing."""
    with given(_R >= _R0):
        return lasts(
            _motion,
            always=[],
            never_falls=[_R >= _R0],
            throughout=[_w >= _w0 / 2, _acc <= -_K / (2 * _R**2)],
        )


_kappa = unknown("kappa", "m s^-2", above=0)


@theorem
def the_radial_speed_does_not_stay_nonnegative():
    """The naive region {R >= b, R' >= 0} is NOT forward-invariant: with R'' <= -kappa < 0
    the radial speed R' crosses zero and goes negative, so a one-state check is unsound."""
    return happens(
        _w < _zero_speed,
        _motion,
        counts_down=_w,
        by=_kappa,
        throughout=[_acc <= -_kappa],
    )


@theorem
def the_positive_margin_certificate():
    """Assembled positive-speed certificate. If at one time Phi >= e > 0, R >= b with
    2 K < b e and C <= e b^2, and R' >= 0, then R' stays above sqrt(e)/2 > 0 for all later time
    and R -> infinity. This is the finite forward-invariant certificate the refinement asks for,
    in the strictly positive outer-energy regime. It is sound."""
    return (
        a_positive_margin_gives_a_radial_speed_floor()
        and the_speed_loss_over_the_future_is_below_half_the_floor()
        and the_total_radial_speed_loss_is_at_most_K_over_R0_w0()
        and the_speed_floor_keeps_the_body_out()
    )


@theorem
def the_outer_energy_margin_vanishes_on_X():
    """J2' on X. The promise excludes positive-speed escape, so on X kind P forces the leaver's
    speed to 0 (J3 step 6) and the outer energy tends to 0: Phi_inf = 0, so the margin is absent at
    every late time. Since the certificate of `the_positive_margin_certificate` is sound (it forces
    R' >= sqrt(e)/2 > 0 for ever), no start of X satisfies it: the certificate is complete for
    positive-speed escape and incomplete on X. The refinement on X to a finite witness is exactly
    the P2 equality (node c3), open."""
    return sorry(
        "within X escape is zero-speed, Phi_inf = 0: a finite forward-invariant certificate for"
        " escape-on-X needs a uniform positive outer-energy margin, which zero-speed escape denies;"
        " the remaining finite witness is an exact equality (P2 / L5'), open"
    )


# --- the two-body contrast: why the threshold is a finite check there and not here ---

_rb = unknown("r", "m", above=0)
_wb = unknown("r'", "m/s")
_accb = unknown("r''", "m s^-2")
_gm = unknown("G m1 m2", "m^3 kg s^-2", above=0)
_mub = unknown("mu", "kg", above=0)
_kb = _gm / _mub
_Eb = _mub * (_wb**2 / 2 - _kb / _rb)


@theorem
def the_two_body_threshold_energy_is_conserved():
    """Two-body contrast. r'' = -k/r^2 (k = G m1 m2/mu) gives E = mu r'^2/2 - G m1 m2/r with
    E' = 0 identically. So the threshold E = 0 is a conserved quantity, and E = 0 is an exact
    check that certifies the parabolic escape: the finite certificate DOES exist for two bodies."""
    with given(_accb == -_kb / _rb**2):
        return show(_mub * _wb * _accb + _mub * _kb * _wb / _rb**2 == 0)


@theorem
def the_two_body_zero_energy_is_a_finite_certificate():
    """With E = 0 exactly, r'^2 = 2 k/r > 0 for r > 0, so the two-body orbit escapes at zero
    limit speed and the exact equality certifies it. In three bodies the outer energy Phi is NOT
    conserved (Part A: it decays), so Phi_inf = 0 is a limit and no finite check reads it off."""
    with given(_Eb == 0):
        return show(_wb**2 == 2 * _kb / _rb) and show(_wb**2 > 0)


@theorem
def the_finite_certificate_refines_the_matrix():
    """The refinement, assembled. Off the promise a strictly positive outer-energy margin is a
    finite certificate for escape; the naive region is not invariant; on X the margin vanishes so
    the finite witness is an exact equality; and the two-body comparison shows the obstruction is
    the non-conservation of the outer energy, not equality as such."""
    return (
        the_positive_margin_certificate()
        and the_radial_speed_does_not_stay_nonnegative()
        and the_outer_energy_margin_vanishes_on_X()
        and the_two_body_threshold_energy_is_conserved()
        and the_two_body_zero_energy_is_a_finite_certificate()
    )


@theorem
def the_refinement_is_the_P_coverage_of_T3():
    """The join to T3. By r2-g9-t3-coverage-reduction Theorem A, T3 iff B, P, O are each Sigma_1
    relative to X; 'a finite witness checked by a decidable V for kind P' is exactly 'P is
    Sigma_1 relative to X'. On X, P = escape (positive-speed escape is excluded), so this
    flow-layer refinement is exactly T3's P-coverage. Read, not reproved here."""
    return sorry(
        "join to coverage-reduction Theorem A: the flow-layer refinement of J2' is exactly T3's"
        " P-coverage, i.e. P is Sigma_1 relative to X"
    )


# =====================================================================================
# The lemma, assembled
# =====================================================================================


@theorem
def the_flow_layer():
    """b4-t-termination-chazy-flow, assembled from the three parts and the named unshown steps."""
    return (
        the_cover_is_the_case_split()
        and a_connected_half_line_has_one_close_pair()
        and the_jacobi_split_of_the_energy()
        and the_pair_is_bound_once_the_far_body_is_far()
        and with_limit_speed_zero_the_pair_energy_tends_to_E()
        and some_pair_is_always_within_a()
        and two_near_pairs_bound_the_size()
        and the_pair_spin_is_bounded_without_the_hit_distance()
        and no_collision_means_the_solution_exists_for_all_time()
        and the_far_body_is_pulled_as_by_one_mass()
        and the_far_body_is_pulled_between_two_bounds()
        and the_outer_energy_never_rises()
        and the_outer_energy_settles()
        and a_far_body_in_a_bounded_stretch_turns_back()
        and a_far_body_going_in_comes_down_below_zero()
        and flow_computable_on_X()
        and escape_two_quantifiers()
        and the_finite_certificate_refines_the_matrix()
        and the_refinement_is_the_P_coverage_of_T3()
    )


# Prints:
#
#     chazy-flow: the three-body flow layer under T3
#     part J3: X = B + P + O, the P shape, the d-free spin bound
#     part J1: the computable flow F; part J2: escape is two quantifiers
#     part J2': the certificate dichotomy; on X the margin vanishes (open P2)
#
@main
def report():
    print("chazy-flow: the three-body flow layer under T3")
    print("part J3: X = B + P + O, the P shape, the d-free spin bound")
    print("part J1: the computable flow F; part J2: escape is two quantifiers")
    print("part J2': the certificate dichotomy; on X the margin vanishes (open P2)")
