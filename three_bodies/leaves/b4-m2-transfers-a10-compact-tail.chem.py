"""Algebra behind b4-m2-transfers-a10-compact-tail.md.

Group m2-transfers; residual ids m2-transfers-r25 (spin bootstrap),
m2-transfers-r26 (omega-limit and H_I) and m2-transfers-r27 (tail invariant,
no strict barrier).  Checks the exact algebra of the markdown:

  * the spin rate in the plane is the tide (section 2, r25);
  * the planar cross bound used for the tide torque (section 2, r25);
  * the good-time chain and the horizon identity (section 2, r25);
  * the restart fixed point and the cancellation gain (section 2, r25);
  * the dip-depth bound from the entry speed and the inertia floor it gives
    (section 3, r26);
  * the state-level failure of the entry-speed bound (section 3, r26);
  * the corrected part (b) and the Case-1 exclusion samples (section 3, r26);
  * the strict subharmonicity algebra of Theorem D (section 4, r27): the mass
    Laplacian of the potential is a positive sum of squares modulo the fibre
    relations, and the inverse moment of inertia is harmonic on the
    four-dimensional centre-of-mass space;
  * the no-barrier scalar toy and the Cantor measure count (section 4, r27).

Everything about regularisation, the time change, omega-limit sets, the
Sundman/McGehee total-collision theorem, the ODE continuation, the Liouville
volume, and the projection topology of Theorem D is by hand; the textbook or
open inputs are the named `sorry`s.  No float decides anything: every number
here is an exact rational.  The polynomial ring of section 4 is exact integer
arithmetic on the rational masses (2, 3, 5).
"""

from fractions import Fraction as Q

from chemlean import *

# --------------------------------------------------------- r25: the spin rate


@theorem
def the_spin_rate_in_the_plane_is_the_tide():
    """Planar vectors q, a, b and scalar pulls g(x) = lam_x x.  Newton:
    q'' = -Gc (mi+mj) lamq q + Gc mc (lama a - lamb b).  Then
    cross(q, q'') = Gc mc (lama cross(q,a) - lamb cross(q,b)); the central
    pull drops out because cross(q,q) = 0."""
    qx, qy, ax, ay, bx, by = (unknown(name) for name in ("qx", "qy", "ax", "ay", "bx", "by"))
    lamq, lama, lamb, Gc, mi, mj, mc = (
        unknown(name) for name in ("lamq", "lama", "lamb", "Gc", "mi", "mj", "mc")
    )
    qppx = -Gc * (mi + mj) * lamq * qx + Gc * mc * (lama * ax - lamb * bx)
    qppy = -Gc * (mi + mj) * lamq * qy + Gc * mc * (lama * ay - lamb * by)
    return show(
        qx * qppy - qy * qppx == Gc * mc * (lama * (qx * ay - qy * ax) - lamb * (qx * by - qy * bx))
    )


@theorem
def the_planar_cross_is_at_most_the_product_of_the_lengths():
    """(u x v)^2 + (u . v)^2 = |u|^2 |v|^2 in the plane."""
    ux, uy, vx, vy = (unknown(name) for name in ("ux", "uy", "vx", "vy"))
    return show(
        (ux * vy - uy * vx) ** 2 + (ux * vx + uy * vy) ** 2 == (ux**2 + uy**2) * (vx**2 + vy**2)
    )


@theorem
def the_tide_torque_is_at_most_the_radius_times_the_tide():
    """If c^2 <= r^2 B^2 with c >= 0, r > 0, B >= 0 then c <= r B.
    This is the step from the squared tide bound to the torque bound."""
    c, r, B = (unknown(name) for name in ("c", "r", "B"))
    with given(c >= 0, r > 0, B >= 0, c**2 <= r**2 * B**2):
        return show(c <= r * B)


# ------------------------------------------------- r25: the good-time chain


@theorem
def a_good_time_before_the_horizon_is_strict():
    """The chain of the spin bootstrap: if s0 - K (t - t0) >= sigma at the
    start, K Theta <= s0 - sigma and t < t0 + Theta, then the spin at t is
    strictly above sigma."""
    s0, K, t, t0, Theta, sigma = (
        unknown(name) for name in ("s0", "K", "t", "t0", "Theta", "sigma")
    )
    with given(K > 0, t0 <= t, t < t0 + Theta, K * Theta <= s0 - sigma):
        return show(s0 - K * (t - t0) > sigma)


@theorem
def the_endpoint_of_the_horizon_is_a_good_time():
    """At t = t0 + Theta the same chain gives s0 - K Theta >= sigma."""
    s0, K, Theta, sigma = (unknown(name) for name in ("s0", "K", "Theta", "sigma"))
    with given(K * Theta <= s0 - sigma):
        return show(s0 - K * Theta >= sigma)


@theorem
def a_restart_reaches_the_same_horizon():
    """N1: a restart at t1 = t0 + h from the linear loss s1 >= s0 - K h ends
    at t1 + (s0 - K h - sigma)/K = t0 + (s0 - sigma)/K, identically."""
    s0, K, h, sigma, t0 = (unknown(name) for name in ("s0", "K", "h", "sigma", "t0"))
    with given(K > 0):
        return show(t0 + h + (s0 - K * h - sigma) / K == t0 + (s0 - sigma) / K)


@theorem
def the_restart_gain_is_the_cancellation():
    """N3/N4: with the actual net loss s0 - s1 = rho K h, the restart ends at
    Theta0 + (1 - rho) h.  Only cancellation (rho < 1) extends the horizon."""
    s0, K, h, sigma, rho, Theta0 = (
        unknown(name) for name in ("s0", "K", "h", "sigma", "rho", "Theta0")
    )
    with given(K > 0, Theta0 * K == s0 - sigma):
        return show(h + (s0 - rho * K * h - sigma) / K == Theta0 + (1 - rho) * h)


# ------------------------------------------------- r26: H_I and the dip bound


@theorem
def a_uniform_entry_speed_gives_the_inertia_floor():
    """Lemma F: if the dip depth satisfies Imin (2 L2 + M^2)^2 >= I0 (2 L2)^2
    with Imin, I0, L2 > 0 and M >= 0, then Imin >= I0/(1 + M^2/(2 L2))^2 > 0.
    This is the inertia floor H_I conditional on the entry-speed bound M."""
    Imin, I0, M, L2 = (unknown(name) for name in ("Imin", "I0", "M", "L2"))
    with given(
        Imin > 0,
        I0 > 0,
        L2 > 0,
        M >= 0,
        Imin * (2 * L2 + M**2) ** 2 >= I0 * (2 * L2) ** 2,
    ):
        return show(Imin >= I0 / (1 + M**2 / (2 * L2)) ** 2)


@theorem
def the_state_level_entry_bound_fails():
    """The state-level bound |I'| <= 2 sqrt(2 I0 T) fails: a state on
    {I = I0} with a tight pair q = 1/64 and the third body carrying the
    binding energy has 2 T_out A = 2 (1 - q^2)/q > 120.  Sample, exact."""
    m1, m2, i0, n = (unknown(name) for name in ("m1", "m2", "i0", "n"))
    q = 1 / 64
    with given(m1 == 1, m2 == 1, i0 == 1, n == 1):
        return show(2 * m1 * m2 * (i0 - n * q**2) / q > 120)


@theorem
def the_outer_entry_term_is_two_outer_energy_times_the_outer_inertia():
    """With f |Y|^2 = A and 2 T_out = f |V|^2, the outer part of |I'|/2 is
    f |Y| |V| = sqrt(2 T_out A).  It grows with T_out."""
    f, y, v, t_out, a = (unknown(name) for name in ("f", "y", "v", "Tout", "A"))
    with given(f * y**2 == a, f * v**2 == 2 * t_out):
        return show((f * y * v) ** 2 == 2 * t_out * a)


@theorem
def a_bounded_pair_spin_is_impossible_at_small_gap():
    """Case 1 of the entry-speed reduction: a pair spin bounded below by
    l2 = 1 while the gap eps -> 0 contradicts the energy budget
    l^2/(2 n eps^2) <= E + mi mj/eps + U3.  Exact sample eps = 1/100."""
    e, mimj, u3, n, l2 = (unknown(name) for name in ("E", "mimj", "U3", "n", "l2"))
    eps = 1 / 100
    with given(e == -1, mimj == 1, u3 == 1, n == 1, l2 == 1):
        return show(l2 / (2 * n * eps**2) > e + mimj / eps + u3)


# --------------------------------- r27: Theorem D's subharmonicity algebra
# A minimal exact polynomial ring over q in the plane and rho_ab = 1/|q_a - q_b|.
# Variables: q1x q1y q2x q2y q3x q3y r12 r13 r23.
NV = 9
MASS = (Q(2), Q(3), Q(5))
PAIRS = ((0, 1), (0, 2), (1, 2))


def _zero():
    return {}


def _var(i):
    e = [0] * NV
    e[i] = 1
    return {tuple(e): Q(1)}


def _const(c):
    return {tuple([0] * NV): Q(c)} if c != 0 else {}


def _add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
        if out[k] == 0:
            del out[k]
    return out


def _scale(a, c):
    return {k: v * c for k, v in a.items()} if c != 0 else {}


def _sub(a, b):
    return _add(a, _scale(b, -1))


def _mul(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb, strict=True))
            out[k] = out.get(k, 0) + va * vb
    return {k: v for k, v in out.items() if v != 0}


def _diff(a, i):
    out = {}
    for k, v in a.items():
        if k[i]:
            e = list(k)
            e[i] -= 1
            out[tuple(e)] = out.get(tuple(e), 0) + v * k[i]
    return {k: v for k, v in out.items() if v != 0}


_Qv = [[_var(2 * i), _var(2 * i + 1)] for i in range(3)]
_Rv = {pr: _var(6 + n) for n, pr in enumerate(PAIRS)}


def _dot(a, b):
    return _add(_mul(a[0], b[0]), _mul(a[1], b[1]))


def _qab(a, b):
    return [_sub(_Qv[a][0], _Qv[b][0]), _sub(_Qv[a][1], _Qv[b][1])]


def _rel(a, b):
    """R_ab = rho_ab^2 |q_ab|^2 - 1, the fibre relation."""
    return _sub(_mul(_mul(_Rv[(a, b)], _Rv[(a, b)]), _dot(_qab(a, b), _qab(a, b))), _const(1))


def _potential():
    """U = sum m_a m_b rho_ab."""
    out = {}
    for a, b in PAIRS:
        out = _add(out, _scale(_Rv[(a, b)], MASS[a] * MASS[b]))
    return out


def _inertia():
    """I = (1/M) sum m_a m_b |q_a - q_b|^2 (the cm-frame moment of inertia)."""
    tot = sum(MASS)
    out = {}
    for a, b in PAIRS:
        out = _add(out, _scale(_dot(_qab(a, b), _qab(a, b)), MASS[a] * MASS[b] / tot))
    return out


def _qidx(a, c):
    return 2 * a + c


def _total_d(f, a, c):
    """Derivative in q_{a,c} along the fibre V: rho_ab depends on q through
    d rho_ab / d q_a = -rho_ab^3 (q_a - q_b)."""
    out = _diff(f, _qidx(a, c))
    for i, j in PAIRS:
        if a not in (i, j):
            continue
        df = _diff(f, 6 + PAIRS.index((i, j)))
        if not df:
            continue
        sgn = -1 if a == i else 1
        r3 = _mul(_mul(_Rv[(i, j)], _Rv[(i, j)]), _Rv[(i, j)])
        drho = _scale(_mul(r3, _sub(_Qv[i][c], _Qv[j][c])), sgn)
        out = _add(out, _mul(df, drho))
    return out


def _mass_laplacian(f):
    out = {}
    for a in range(3):
        for c in range(2):
            out = _add(out, _scale(_total_d(_total_d(f, a, c), a, c), 1 / MASS[a]))
    return out


def _mass_grad_sq(f):
    out = {}
    for a in range(3):
        for c in range(2):
            d = _total_d(f, a, c)
            out = _add(out, _scale(_mul(d, d), 1 / MASS[a]))
    return out


@theorem
def the_mass_laplacian_of_the_potential_is_a_positive_sum_of_squares_on_the_fibre():
    """Theorem D algebra (a): Lap_m U - sum_ab (m_a + m_b) rho_ab^3 is in the
    ideal (R_ab), so on V it is sum (m_a + m_b) rho_ab^3 > 0.  Exact polynomial
    identity, masses 2, 3, 5, rho free, no relation used."""
    target = {}
    for a, b in PAIRS:
        r3 = _mul(_mul(_Rv[(a, b)], _Rv[(a, b)]), _Rv[(a, b)])
        target = _add(target, _scale(_add(r3, _scale(_mul(r3, _rel(a, b)), 3)), MASS[a] + MASS[b]))
    return _mass_laplacian(_potential()) == target


@theorem
def the_inverse_moment_of_inertia_is_harmonic_in_dimension_four():
    """Theorem D algebra (b): I Lap_m I == 2 |grad_m I|^2 exactly, and
    Lap_m I == 8 = 2 * (dimension 4 of the centre-of-mass space).  So 1/I is
    harmonic on the reduced configuration space, and -c^2/(2 I) is superharmonic
    (strictly subharmonic contribution) in the plane."""
    i = _inertia()
    lap = _mass_laplacian(i)
    return _mul(i, lap) == _scale(_mass_grad_sq(i), 2) and lap == _const(8)


# ------------------------------------------------- r27: the impossibility toys


@theorem
def a_strict_inward_step_leaves_the_set_behind():
    """Step 2 of the no-barrier proof: a point with p = 0 and flow derivative
    dp > 0 leaves {p >= 0} for positive time, so such a point is in the closure
    of the interior.  Scalar toy of A = cl int A."""
    p, dp, s = (unknown(name) for name in ("p", "dp", "s"))
    with given(p == 0, dp > 0, s > 0):
        return show(p + dp * s > 0)


@theorem
def the_removed_boxes_leave_half_the_measure():
    """Theorem L count: the first ten removed boxes have total volume
    1/2 - 2^-11 < 1/2 of the cube.  A closed nowhere dense set can keep
    positive measure, so empty interior does not decide rational membership."""
    return show(
        1 / 4 + 1 / 8 + 1 / 16 + 1 / 32 + 1 / 64 + 1 / 128 + 1 / 256 + 1 / 512 + 1 / 1024 + 1 / 2048
        == 1 / 2 - 1 / 2048
    )


# ------------------------------------------------------- named sorries


@theorem
def the_continuation_of_a_solution_with_a_gap_floor():
    return sorry(
        "ODE continuation (r25): if all three gaps are >= d on a closed interval "
        "and the solution exists there, it extends across the endpoint, because "
        "U <= K_tot/d bounds the speeds by the energy and a finite-time blow-up "
        "needs a collision.  Textbook (local existence, blow-up criterion); "
        "chemlean has no rule for it.  This is what makes the good-time set A "
        "open and closed in the connected interval."
    )


@theorem
def the_product_rule_and_the_reverse_triangle_inequality():
    return sorry(
        "Calculus (r25): d/dt (q x q') = q x q'' because q' x q' = 0 (product "
        "rule), and |d|v|/dt| <= |v'| for v = q x q' != 0 (reverse triangle "
        "inequality).  The algebraic content of the spin rate is checked by "
        "the_spin_rate_in_the_plane_is_the_tide; only these two calculus facts "
        "are held here.  Textbook, not read."
    )


@theorem
def omega_limit_facts_on_a_compact_metric_space():
    return sorry(
        "Omega-limit facts (r26): for a flow on a compact metric space, the "
        "omega-limit set is nonempty, compact, invariant, and dist(x(t), Omega) "
        "-> 0.  Textbook, not read.  Applied to K = {I >= c, R <= S1} in the "
        "regularised space X, which is compact only under H_I."
    )


@theorem
def inertia_stays_away_from_zero():
    return sorry(
        "H_I (r26): for E < 0, L != 0 and a bounded hit-free orbit (R <= S1), "
        "inf_t I(t) > 0; equivalently no asymptotic total collision.  The leaf "
        "reduces it to (EB), a uniform one-sided bound on |I'| at downward "
        "entries to {I < I0}, and shows (EB) is not a state-level consequence "
        "(the_state_level_entry_bound_fails).  The honest route is the strong "
        "form of Sundman / McGehee (a total collision needs L = 0), quoted, "
        "NOT read.  NOT proved here."
    )


@theorem
def existence_for_c_prime():
    return sorry(
        "(c') (r26): an orbit with E < 0, L != 0, bounded (R <= S1), no hit, "
        "and liminf_t g(t) = 0, or a proof that none exists.  Equivalent to an "
        "omega-limit set that meets the binary-collision set Z.  Open; the "
        "restricted (Sitnikov) model realises it, the full problem does not "
        "follow from that."
    )


@theorem
def the_floored_set_has_empty_interior_in_every_level():
    return sorry(
        "Empty interior (r27): for the floored set R(d, S1) in a regular level, "
        "int R = empty.  This is Q-wall / Herman's question for the floored "
        "set; open, not claimed either way.  What is proved: if int R were "
        "nonempty, the closure of int R would be a compact forward-invariant set "
        "that is invariant both ways (Lemma T), and its frontier would be a "
        "nonempty compact invariant wall inside {g >= d} (Theorem J); no strict "
        "barrier exists (Theorem I).  Empty interior alone does not decide "
        "rational membership (the_removed_boxes_leave_half_the_measure)."
    )


# Prints:
#
#     b4-m2-transfers-a10-compact-tail: algebra checked; six inputs are sorries.
#
@main
def report():
    print("b4-m2-transfers-a10-compact-tail: algebra checked; six inputs are sorries.")
