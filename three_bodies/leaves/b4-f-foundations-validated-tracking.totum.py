"""Leaf b4-f-foundations-validated-tracking: a validated finite-tracking theorem,
and the boundary decision it cannot supply.

Serves node F1 (the finite-tracking half: "exact sign and finite tracking") of
`LEAF_B.md`, residual `f-foundations-r7` (the a7 validated enclosure). Kind:
computation / new math. Tractable at 4/5.

The assigned lemma, verbatim:

    (E) A validated interval/Taylor enclosure of the flow from a rational start
        converges with width -> 0 as precision grows, and
    (B) boundary equality for transcendental images is soundly decided.

This program is the machine-checked core of the leaf's two halves.

(E) is the finite-tracking theorem. Its discrete core is checked here:
  1. the Gronwall core: two trajectories of one field drift apart by at most the
     exponential factor, the additive term the local error (`gronwall`, checked);
  2. the geometric width recursion `w_{k+1} = A w_k + b` has the closed form
     `(A-1) w_k <= (A-1) w_0 A^k + b (A^k - 1)` (a `repeats` induction);
  3. the plain interval factor `(1 + L h)^N` is at least `1 + L T` (Bernoulli,
     checked), so a plain box can never be driven to zero width -- the reason the
     preconditioning is necessary, not merely convenient;
  4. under the guard `w_n <= rho` the preconditioned recursion
     `w_{n+1} = (1 + K h w_n) w_n + b` is dominated by the geometric one with
     `A = 1 + K h rho` (checked), and the guarded induction of the width bound is
     the r2-g10 `guarded_gronwall_up_to_n` shape, re-proved here;
  5. interval Newton: the operator `N(X) = c - g(c)/G'(X)` contains the root
     (checked by the MVT algebra); every point of `N(X)` lies on the side of `c`
     that the root is on (checked sign/side algebra), so `N(X) cap X` lies in one
     half of `X`; the width then halves at every step (`repeats`) and tends to
     zero (`for_each_n`, Archimedes). That `X` is symmetric about `c` is the
     reading, join H3;
  6. the Levi-Civita / Kustaanheimo-Stiefel radius identity `|x| = |u|^2` and the
     orthogonality `L^T L = |u|^2 I`, so the fictitious-time factor `dt/ds = r` is
     regular at a binary collision, and the chart is Lipschitz on a compact ball;
     and the regularized equations themselves (J6, checked since 2026-12-16): in
     each chart the rates of `(u, w, h)` are polynomials, and off a collision they
     give Newton's equation of the pair with its tide, where the constraints hold.

(B) is refuted as a total decision on unrestricted inputs. Only its scalar
enclosure-rule core is checked here: a positive-width box around a boundary point
has both signs (no enclosure rule certifies equality); a box strictly on one side
decides non-equality; a box at distance more than its half-width from the boundary
keeps its side (the positive `interior / complement` half). An integral boundary
face is one exact comparison at the rational start. The undecidability transfer
itself is NOT checked here: it is J7 (read, `p2` N1/N3), it relies on joins H5/H6,
and it inherits `p2`'s H16. On the rational starts Leaf B uses, (B)'s second half
is the open `Z_Q`, not refuted.

JOINS MADE BY READING (no program checks them; each is a named sorry below):
  J1. Picard-Lindelof local existence and uniqueness for a locally Lipschitz
      field (textbook; quoted, NOT read).
  J2. The interval inclusion theorem: the interval value contains the range
      (textbook interval analysis; quoted, NOT read).
  J3. Taylor's theorem with integral (Lagrange) remainder (textbook; quoted,
      NOT read).
  J4. The mean value theorem for a C^1 crossing (textbook; quoted, NOT read).
  J5. The intermediate value theorem for a continuous crossing (textbook;
      quoted, NOT read).
  J6. Levi-Civita (1920) and Kustaanheimo-Stiefel (1965) regularize a binary
      collision: the two-body field becomes analytic in the regularized chart
      with `dt/ds = r`. The papers are quoted, NOT read. Since 2026-12-16 J6 is
      no longer a sorry: its algebra is checked (section 4 here for the plane,
      `spatial_kustaanheimo_stiefel_identities` of p1-certified-prefix for
      space), and it calls J1 for "Picard-Lindelof applies there". Still read
      for J6: a field whose entries are polynomials is analytic, so locally
      Lipschitz; a rate in t is the rate in s divided by r (dt/ds = r > 0, the
      chain rule); a rate 0 keeps a value; the tide is not differentiated; and
      the letters of the charts are the pair's.
  J7. Equality is Pi^0_1-complete on computable inputs and no enclosure rule
      decides equality (p2-no-algebraic-certificate N1 and N3, READ). This
      inherits p2's H16 (note 16, a hand proof under review), which this leaf
      does not re-derive. The recursion-theory half is that leaf's own sorry;
      N1 is the checked scalar core of section 5. The rational-input existence
      question is the open Z_Q.
No outside paper was read in full. No float run is used: every number is exact.
"""

from totum import *

_p1_prefix = use("p1-certified-prefix")

# ---------------------------------------------------------------------------
# 0. The named textbook inputs (joins by reading).
# ---------------------------------------------------------------------------


@theorem
def picard_lindelof_local_existence_and_uniqueness():
    """J1. For a locally Lipschitz field f on an open D, each x0 in D has a unique
    maximal solution on [0, T*(x0)); for a finite horizon T with the orbit in a
    compact subset of D, T*(x0) > T. Textbook (Coddington-Levinson, Hartman);
    quoted, NOT read."""
    return sorry(
        "J1 Picard-Lindelof (textbook, quoted not read): local existence and"
        " uniqueness for a locally Lipschitz field"
    )


@theorem
def the_interval_value_contains_the_range():
    """J2. For a continuous expression on a compact box, its natural interval
    extension contains the range. Textbook interval analysis (Moore, Neumaier);
    quoted, NOT read."""
    return sorry(
        "J2 interval inclusion theorem (textbook, quoted not read):"
        " the interval value contains the range"
    )


@theorem
def taylor_remainder_with_integral_form():
    """J3. Taylor's theorem with integral remainder for a C^{p+1} curve; the
    remainder lies in the hull of the (p+1)-st coefficient times h^{p+1}.
    Textbook; quoted, NOT read."""
    return sorry(
        "J3 Taylor remainder (textbook, quoted not read): integral form,"
        " remainder in the hull of the next coefficient"
    )


@theorem
def mean_value_theorem_for_a_C1_crossing():
    """J4. For g in C^1 on an interval and points u, v in it, g(v) - g(u) = g'(xi) (v - u) for
    some xi between u and v. Textbook; quoted, NOT read. Used for the interval-Newton step of
    section 3 (the containment, and with J2 the uniqueness), through a7-section-propagation and
    p1-certified-prefix-crossing-time; and by the Kepler step of b4-r-return-boundary-families
    (J-kepler) and by m0-dichotomy-last-trip (Rolle and the falling slope, its J-a and J-b)."""
    return sorry(
        "J4 mean value theorem (textbook, quoted not read): g(v) - g(u) ="
        " g'(xi) (v - u) with xi between"
    )


@theorem
def intermediate_value_theorem_for_a_continuous_crossing():
    """J5. A continuous g with g(a) < 0 < g(b) has a zero in (a, b). Textbook; quoted, NOT read.
    Used to know a crossing exists before it is isolated (section 3, through
    p1-certified-prefix-crossing-time, and in a7-section-propagation), by leaf h11's J3 (a tie of
    the nearest gaps), which h312 and h311 call, and by m0-dichotomy-last-trip's J-c (the
    nearest pair of a trip changes only through a tie)."""
    return sorry(
        "J5 intermediate value theorem (textbook, quoted not read): a sign change"
        " of a continuous g gives a zero"
    )


# ---------------------------------------------------------------------------
# 1. (E), step 1: the Gronwall core of the width bound.
# ---------------------------------------------------------------------------
# Linear test field that carries the exact structure: x' = x, y' = y + d. Then
# g = (x-y)^2 has g' = 2(x-y)((x) - (y+d)) = 2g - 2 d (x-y) <= 3 g + d^2,
# because 3g + d^2 - g' = (x-y+d)^2 >= 0. So K = 3 and c = d^2.

xg, yg, dg = unknown("xg"), unknown("yg"), unknown("dg")
g0, gE, gW = unknown("g0"), unknown("gE"), unknown("gW")


@theorem
def two_trajectories_drift_by_at_most_the_gronwall_factor():
    """Gronwall (1919): if g < g0 at the start and g' <= K g + c with K, c fixed,
    then g < g0 E + W at every later time. Here g = (x-y)^2 for the linear field;
    the additive term d^2 makes the inequality exact, and the difference
    (x-y+d)^2 >= 0 is the square the prover uses. Machine-checked, not assumed."""
    return gronwall(
        (xg - yg) ** 2,
        [(xg, xg), (yg, yg + dg)],
        grows_by=3,
        adds=dg**2,
        starts_below=g0,
        growth=gE,
        total=gW,
        using=[(xg - yg + dg) ** 2 >= 0],
    )


# ---------------------------------------------------------------------------
# 2. (E), step 2: the width recursions, plain and preconditioned.
# ---------------------------------------------------------------------------
# The interval step gives w_{k+1} <= A w_k + b. Cleared of division, its closed
# form is an induction. This is the single recursion both the plain and the
# preconditioned bounds reduce to.

rw, rz = unknown("rw"), unknown("rz")
rw0, rb, rA = unknown("rw0"), unknown("rb"), unknown("rA")


@theorem
def the_width_recursion_has_the_geometric_closed_form():
    """From w_{k+1} = A w_k + b and z_{k+1} = A z_k, z_0 = 1, the keeps
    `(A-1) w_k <= (A-1) w_0 A^k + b (A^k - 1)` is kept: multiply by A > 1 and
    use b(A(z-1) + (A-1)) = b(Az - 1). With w_0 = 0 this is w_k <= b(A^k-1)/(A-1)."""
    with given(rA > 1, rb >= 0, rw0 >= 0):
        return repeats(
            [(rw, rA * rw + rb), (rz, rA * rz)],
            start=[(rw, rw0), (rz, 1)],
            keeps=[(rA - 1) * rw <= (rA - 1) * rw0 * rz + rb * (rz - 1)],
        )


# The plain interval factor (1 + L h)^N is Bernoulli's (1 + L h)^N >= 1 + N L h
# = 1 + L T. It is bounded below by 1, so a plain box is never narrow.

bpP, bpn, bpa = unknown("bpP"), unknown("bpn"), unknown("bpa")


@theorem
def the_plain_interval_factor_is_never_below_the_linear_growth():
    """(1 + a)^n >= 1 + n a for a >= 0, n >= 0 (Bernoulli, by induction). With
    a = L h and n = N = T/h this is (1 + L h)^N >= 1 + L T: the plain interval
    factor is at least 1, so a plain box never converges to zero width. This is
    the correction the preconditioning is needed for."""
    with given(bpa >= 0):
        return repeats(
            [(bpP, bpP * (1 + bpa)), (bpn, bpn + 1)],
            start=[(bpP, 1), (bpn, 0)],
            keeps=[bpn >= 0, bpP >= 1 + bpn * bpa],
        )


# Under the guard w_n <= rho, K h w_n <= K h rho, so the preconditioned
# recursion w_{n+1} = (1 + K h w_n) w_n + b is dominated by A = 1 + K h rho.

gw, gK, gh, grho, gb = unknown("gw"), unknown("gK"), unknown("gh"), unknown("grho"), unknown("gb")


@theorem
def the_guard_makes_the_preconditioned_recursion_geometric():
    """0 <= w <= rho and K, h, b >= 0 give (1 + K h w) w + b <= (1 + K h rho) w + b.
    So the preconditioned (Lohner / mean-value) recursion meets the geometric
    recursion of section 2 with A = 1 + K h rho and b, and its closed form is
    the one already checked. The wrapping term `K h w` is exactly what a plain
    box leaves uncontrolled."""
    with given(gK >= 0, gh >= 0, gw >= 0, gw <= grho, gb >= 0):
        return show((1 + gK * gh * gw) * gw + gb <= (1 + gK * gh * grho) * gw + gb)


# The guarded induction: the width at step k is at most E^k (w_0 + k b), where E
# is the growth factor, and the guard w_k <= rho follows from QN (w_0 + N b) <=
# rho. This is r2-g10's `guarded_gronwall_up_to_n`, re-proved here so the leaf
# does not rest on a read theorem for the induction order.

ww, ww0, wwb, wwrho = [unknown(x) for x in ("ww", "ww0", "wwb", "wwrho")]
wQ, wR, wR1, wQN, wn, wN, wsl, wG, wE = [
    unknown(x) for x in ("wQ", "wR", "wR1", "wQN", "wn", "wN", "wsl", "wG", "wE")
]


@theorem
def the_guarded_induction_gives_the_preconditioned_width_bound():
    """w' = G w + b - sl with 0 <= G <= E, 0 <= sl <= G w + b, for k < N:
    w_k <= Q_k (w_0 + k b), Q_k = E^k, Q_k R_k = E^N = QN, Q_k <= QN. The keeps
    at step k (wQ <= wQN and ww <= wQ (ww0 + wn wwb)) give the guard w_k <= rho,
    so it is not assumed: the induction order the previous pass left as a hand
    join is carried here. The per-step relation is the `each`; that the real
    width recursion meets it is join H1 of the leaf, not checked here."""
    with given(
        wwb >= 0,
        ww0 >= 0,
        wwrho >= 0,
        wE >= 1,
        wQN >= 1,
        wN >= 0,
        wQN * (ww0 + wN * wwb) <= wwrho,
    ):
        return repeats(
            [(ww, wG * ww + wwb - wsl), (wQ, wE * wQ), (wR, wR1), (wn, wn + 1)],
            start=[(ww, ww0), (wQ, 1), (wR, wQN), (wn, 0)],
            keeps=[
                ww >= 0,
                wQ >= 1,
                wR >= 1,
                wQ * wR == wQN,
                wn >= 0,
                wn <= wN,
                wQ <= wQN,
                ww <= wQ * (ww0 + wn * wwb),
            ],
            new=[wsl, wR1, wG],
            each=[
                wG >= 0,
                wG <= wE,
                wsl >= 0,
                wsl <= wG * ww + wwb,
                wn + 1 <= wN,
                wR1 >= 1,
                wE * wR1 == wR,
            ],
            example=[
                wwb == 0,
                ww0 == 0,
                wwrho == 0,
                wE == 1,
                wQN == 1,
                wN == 1,
                ww == 0,
                wQ == 1,
                wR == 1,
                wn == 0,
                wsl == 0,
                wR1 == 1,
                wG == 1,
            ],
        )


# ---------------------------------------------------------------------------
# 3. (E), step 3: interval Newton isolates the crossing time.
# ---------------------------------------------------------------------------
# r2-g10-textbook-interval-newton-crossing T1: with g(c) = s (c - t*), s in
# [lo, hi], lo > 0, the operator N(X) = c - g(c)/G'(X) contains t*. The algebra
# is checked; the mean value theorem that produces s is J4.

nc, nts, nlo, nhi, nd, ns = [unknown(x) for x in ("nc", "nts", "nlo", "nhi", "nd", "ns")]


@theorem
def the_interval_newton_operator_contains_the_root_right():
    """d = c - t* > 0: the low end c - g/lo is at most t*, and the high end
    c - g/hi is at least t*. So t* lies in N(X)."""
    with given(nlo > 0, ns >= nlo, ns <= nhi, nd > 0):
        gc = ns * nd
        t = nc - nd
        return show(nc - gc / nlo <= t) and show(nc - gc / nhi >= t)


@theorem
def the_interval_newton_operator_contains_the_root_left():
    """d = c - t* < 0 (c left of t*): g(c) = s d < 0, and the ends swap; again
    t* lies in N(X)."""
    with given(nlo > 0, ns >= nlo, ns <= nhi, nd < 0):
        gc = ns * nd
        t = nc - nd
        return show(nc - gc / nhi <= t) and show(nc - gc / nlo >= t)


@theorem
def the_interval_newton_intersection_lies_in_one_half():
    """g(c) = s (c - t*) with s > 0, so sign(g(c)) = sign(c - t*), and the Newton
    image of a positive derivative bound q is c - g(c)/q. Write X = [c - w, c + w]
    (c its midpoint) and let p = c - g(c)/q lie in N(X) cap X.

    If g(c) >= 0 then t* is at or left of c and every Newton image is at or left
    of c: the point p in N(X) cap X has c - w <= p <= c, i.e. it lies in the
    lower half [c - w, c]. If g(c) <= 0 the point lies in the upper half
    [c, c + w]. So N(X) cap X lies in one half of X, of width w = half of X's
    width 2w: the halving of T2. The sign link g(c) = s (c - t*) is the MVT join
    (J4, H3); that X is symmetric about c and so the half has width w is the
    same reading. The sign/side algebra is checked here."""
    hc, hw, hg, hq = unknown("hc"), unknown("hw"), unknown("hg"), unknown("hq")
    if hg >= 0:
        with given(hq > 0), given(hw >= 0, hc - hw <= hc - hg / hq):
            return show(hc - hw <= hc - hg / hq) and show(hc - hg / hq <= hc)
    with given(hq > 0), given(hw >= 0, hc - hg / hq <= hc + hw):
        return show(hc - hg / hq >= hc) and show(hc + hw >= hc - hg / hq)


nw, ncn = unknown("nw"), unknown("ncn")


@theorem
def the_interval_newton_width_halves_at_every_step():
    """w := w/2 and cn := 2 cn keep w * cn <= W, so after k steps w <= W/2^k.
    Only the intersection N(X) cap X halves; N(X) alone can leave X (r2-g10 T2,
    counterexample g = t + 9 t^3)."""
    return repeats(
        [(nw, nw / 2), (ncn, 2 * ncn)],
        start=[(nw, 1), (ncn, 1)],
        keeps=[nw * ncn <= 1],
    )


neps = unknown("neps")


@theorem
def the_interval_newton_width_tends_to_zero():
    """For each eps > 0 there is k with w <= eps, from w cn <= 1 and cn = 2^k
    above every bound (Archimedes)."""
    with given(neps > 0, nw >= 0):
        return for_each_n(
            ncn,
            nw <= neps,
            each=[nw * ncn <= 1],
            large=[neps * ncn - 1 >= 0],
            example=[ncn == 2, nw == 1 / 2, neps == 1],
        )


# ---------------------------------------------------------------------------
# 4. (E), step 4: close approaches need the LC/KS chart.
# ---------------------------------------------------------------------------


@theorem
def the_levi_civita_squared_map_preserves_the_radius_squared():
    """Planar LC: with x = u^2 - v^2 and y = 2 u v, r^2 = x^2 + y^2 = (u^2+v^2)^2.
    So r = |u|^2 and the fictitious time dt/ds = r = |u|^2 is smooth at u = 0."""
    lcu, lcv = unknown("lcu"), unknown("lcv")
    lcx = lcu * lcu - lcv * lcv
    lcy = 2 * lcu * lcv
    return show(lcx * lcx + lcy * lcy == (lcu * lcu + lcv * lcv) ** 2)


@theorem
def the_ks_matrix_rows_have_the_same_squared_norm():
    """Each of the four KS rows has squared norm u1^2+u2^2+u3^2+u4^2."""
    a1, a2, a3, a4 = (unknown(n) for n in ("a1", "a2", "a3", "a4"))
    n = a1 * a1 + a2 * a2 + a3 * a3 + a4 * a4
    r1 = (a1, -a2, -a3, a4)
    r2 = (a2, a1, -a4, -a3)
    r3 = (a3, a4, a1, a2)
    r4 = (a4, -a3, a2, -a1)

    def dot(r, s):
        return r[0] * s[0] + r[1] * s[1] + r[2] * s[2] + r[3] * s[3]

    return (
        show(dot(r1, r1) == n)
        and show(dot(r2, r2) == n)
        and show(dot(r3, r3) == n)
        and show(dot(r4, r4) == n)
    )


@theorem
def the_ks_matrix_rows_are_pairwise_orthogonal():
    """All six pairwise inner products of the KS rows vanish."""
    a1, a2, a3, a4 = (unknown(n) for n in ("b1", "b2", "b3", "b4"))
    r1 = (a1, -a2, -a3, a4)
    r2 = (a2, a1, -a4, -a3)
    r3 = (a3, a4, a1, a2)
    r4 = (a4, -a3, a2, -a1)

    def dot(r, s):
        return r[0] * s[0] + r[1] * s[1] + r[2] * s[2] + r[3] * s[3]

    return (
        show(dot(r1, r2) == 0)
        and show(dot(r1, r3) == 0)
        and show(dot(r1, r4) == 0)
        and show(dot(r2, r3) == 0)
        and show(dot(r2, r4) == 0)
        and show(dot(r3, r4) == 0)
    )


@theorem
def the_ks_map_preserves_the_squared_length():
    """x = L(u) u. From L^T L = |u|^2 I, |x|^2 = |u|^2 |u|^2 = |u|^4, so the
    physical radius is |x| = |u|^2: the regularized chart has no 1/r singularity
    in the radius."""
    a1, a2, a3, a4 = (unknown(n) for n in ("c1", "c2", "c3", "c4"))
    n = a1 * a1 + a2 * a2 + a3 * a3 + a4 * a4
    u = (a1, a2, a3, a4)
    r1 = (a1, -a2, -a3, a4)
    r2 = (a2, a1, -a4, -a3)
    r3 = (a3, a4, a1, a2)
    r4 = (a4, -a3, a2, -a1)

    def dot(r, s):
        return r[0] * s[0] + r[1] * s[1] + r[2] * s[2] + r[3] * s[3]

    x = (dot(r1, u), dot(r2, u), dot(r3, u), dot(r4, u))
    return show(dot(x, x) == n * n)


@theorem
def the_squared_modulus_of_a_difference_of_squares_factorizes():
    """|z^2 - w^2|^2 = |z - w|^2 |z + w|^2 for z = u + i v, w = p + i q, in real
    components. Exact polynomial identity: the Lipschitz constant of the LC map."""
    u, v, p, q = (unknown(n) for n in ("lu", "lv", "lp", "lq"))
    zx, zy = u * u - v * v, 2 * u * v
    wx, wy = p * p - q * q, 2 * p * q
    dx, dy = zx - wx, zy - wy
    ex, ey = u + p, v + q
    fx, fy = u - p, v - q
    return show(dx * dx + dy * dy == (fx * fx + fy * fy) * (ex * ex + ey * ey))


@theorem
def the_sum_of_two_vectors_in_a_ball_stays_in_double_the_ball():
    """If |u|^2 <= R^2 and |p|^2 <= R^2 then |u + p|^2 <= 4 R^2 (Cauchy-Schwarz,
    twice). R >= 0. With the identity above, |LC(u) - LC(p)| <= 2R |u - p|."""
    u, v, p, q, R = (unknown(n) for n in ("su", "sv", "sp", "sq", "SR"))
    with given(
        u * u + v * v <= R * R,
        p * p + q * q <= R * R,
        R >= 0,
    ):
        return show((u + p) ** 2 + (v + q) ** 2 <= 4 * R * R)


# The planar Levi-Civita equations with the tide P of the third body, written as rates in the
# fictitious time s (dt = r ds, w = du/ds), and checked by `change`: x = L(u) u = (u1^2 - u2^2,
# 2 u1 u2), u' = w, w' = (h/2) u + (r/2) L(u)^T P, h' = 2 (L(u) w) . P. This is the KS system of
# p1-certified-prefix with u3 = u4 = 0, and the one of s2-validated-segment-floor in real entries.

_lc_u = vector(unknown("lc_u1"), unknown("lc_u2"))
_lc_w = vector(unknown("lc_w1"), unknown("lc_w2"))
_lc_tide = vector(unknown("lc_P1"), unknown("lc_P2"))
_lc_h, _lc_kappa = unknown("lc_h"), unknown("lc_kappa")
_lc_L = matrix([_lc_u[0], -_lc_u[1]], [_lc_u[1], _lc_u[0]])
_lc_x = _lc_L @ _lc_u
_lc_r = norm_squared(_lc_u)
_lc_w_rate = _lc_u * (_lc_h / 2) + (transpose(_lc_L) @ _lc_tide) * (_lc_r / 2)
_lc_rates = (
    [(_lc_u[n], _lc_w[n]) for n in range(2)]
    + [(_lc_w[n], _lc_w_rate[n]) for n in range(2)]
    + [(_lc_h, 2 * dot(_lc_L @ _lc_w, _lc_tide))]
)
_lc_c0 = _lc_h * _lc_r - 2 * norm_squared(_lc_w) + _lc_kappa


@theorem
def the_levi_civita_equation_gives_newton_with_the_tide():
    """Planar LC: dx/ds = 2 L(u) w, c0 = h r - 2 |w|^2 + kappa does not change, and off a
    collision (r > 0), with v = (dx/ds) / r and a = (dv/ds) / r, a = -kappa x / r^3 + P +
    c0 x / r^3. So where c0 = 0, x'' = -kappa x / |x|^3 + P: the pair's equation with its tide."""
    moves = all(show(change(_lc_x[m], _lc_rates) == 2 * (_lc_L @ _lc_w)[m]) for m in range(2))
    kept = show(change(_lc_c0, _lc_rates) == 0)
    with given(_lc_r > 0):
        newton = True
        for m in range(2):
            v = change(_lc_x[m], _lc_rates) / _lc_r
            a = change(v, _lc_rates) / _lc_r
            rest = _lc_c0 * _lc_x[m] / _lc_r**3
            newton = newton and show(a == -_lc_kappa * _lc_x[m] / _lc_r**3 + _lc_tide[m] + rest)
    return moves and kept and newton


@theorem
def levi_civita_and_ks_regularize_a_binary_collision():
    """J6. In the Levi-Civita (planar) and Kustaanheimo-Stiefel (spatial) charts,
    x = L(u) u, r = |x| = |u|^2, dt/ds = r, the two-body Newtonian field becomes
    analytic at u = 0 (a binary collision), so Picard-Lindelof applies there.

    Checked: |x| = |u|^2 in both charts; in both, the rates of (u, w, h) are
    polynomials in u, w, h and the tide P (P = 0 for the two-body field, which
    gives u' = w, w' = (h/2) u, h' = 0), and off a collision they give
    x'' = -kappa x / |x|^3 + P where the constraints hold (c0 = 0, and ell = 0 in
    space), which both keep; any pair vector off 0 and any velocity have a KS
    point with ell = 0 (`spatial_kustaanheimo_stiefel_identities`). Read: a
    polynomial field is analytic, so locally Lipschitz, and J1 then applies
    (called here); and the reading joins listed at the top of this file and of
    p1-certified-prefix. Levi-Civita 1920, Kustaanheimo-Stiefel 1965,
    Stiefel-Scheifele; quoted, NOT read, and nothing rests on them."""
    return (
        the_levi_civita_squared_map_preserves_the_radius_squared()
        and the_levi_civita_equation_gives_newton_with_the_tide()
        and the_ks_map_preserves_the_squared_length()
        and _p1_prefix.spatial_kustaanheimo_stiefel_identities()
        and picard_lindelof_local_existence_and_uniqueness()
    )


# ---------------------------------------------------------------------------
# 5. (B): the boundary dichotomy, and its open core.
# ---------------------------------------------------------------------------
# The scalar core of p2-N1. A boundary is a level set {g = 0}; the image Phi(x0)
# is known only through a box of positive width.

bss, btl, bth = unknown("bss"), unknown("btl"), unknown("bth")


@theorem
def a_positive_width_box_around_a_boundary_point_has_both_signs():
    """For an affine boundary g(t) = ss (t - t*) with slope ss > 0, any box
    [tl, th] with tl < t* < th contains a point with g < 0 and a point with
    g > 0. So a box that holds the crossing point never shows g = 0."""
    with given(bss > 0, btl < 0, bth > 0):
        return show(bss * btl < 0) and show(bss * bth > 0)


bpar, blo, bhi = unknown("bpar"), unknown("blo"), unknown("bhi")


@theorem
def a_box_strictly_on_one_side_decides_non_equality():
    """A box [lo, hi] with lo > t* lies in {t - t* > 0}: equality is excluded.
    This is the sound one-sided test that survives for a transcendental
    boundary."""
    with given(blo > bpar):
        return show(blo - bpar > 0)


@theorem
def a_box_containing_the_boundary_does_not_decide_equality():
    """With lo < t* < hi both signs occur in the box [lo, hi], so the box neither
    proves g = 0 nor proves g != 0. No refinement of a box that contains the
    equality settles it by enclosure."""
    with given(blo < bpar, bpar < bhi):
        return show(blo - bpar < 0) and show(bhi - bpar > 0)


bmc, bmdl, bmdelta = unknown("bmc"), unknown("bmdl"), unknown("bmdelta")


@theorem
def a_box_at_a_margin_from_the_boundary_keeps_its_side():
    """If g(c) is at least delta > 0 from the boundary and the half-width dl is
    below delta/2, the whole box stays on g > 0. This is the positive half: the
    interior / complement decision is made once the margin exceeds the width."""
    with given(bmdelta > 0, bmc >= bmdelta, bmdl >= 0, 2 * bmdl < bmdelta):
        return show(bmc - bmdl > 0)


@theorem
def an_integral_boundary_face_is_decided_at_the_rational_start():
    """Planar-Kepler toy (Gm = 1): L = x w - y u, so |L|^2 = (x w - y u)^2 is a
    square of the exact input numbers. Two things are checked: |L|^2 >= 0, and
    the sign of |L|^2 - c is decided by exact arithmetic (the two cases below,
    exhaustive). So the face {|L|^2 = c} is the single exact comparison
    |L|^2 vs c, with no enclosure used. The program's numbers are exact
    rationals, so the square is rational by closure; that the flow conserves L
    (I(Phi(y0)) = I(y0)) and that the start is rational are joins (H5), not
    checked here. Only the integral faces are reached this way."""
    x, y, u, w = (unknown(n) for n in ("kx", "ky", "ku", "kw"))
    c = unknown("kc")
    ll = (x * w - y * u) ** 2
    if ll > c:
        return show(ll > c) and show(ll >= 0)
    return show(ll <= c) and show(ll >= 0)


# ---------------------------------------------------------------------------
# 6. (B) is false as a total decision: the named drawing-together of the checked
#    dichotomy with the p2 recursion-theory input.
# ---------------------------------------------------------------------------


@theorem
def no_enclosure_rule_decides_a_transcendental_boundary_equality():
    """J7 = p2-no-algebraic-certificate N1 (READ) with its N3. An enclosure rule
    with positive width cannot conclude equality (the checked dichotomy above);
    the exact a1-a4 arithmetic reaches only algebraic values, while a
    transcendental image is not algebraic. Hence 'boundary equality for
    transcendental images is soundly decided' is FALSE as a total decision on
    unrestricted inputs: only non-equality is semi-decided. On computable inputs
    equality is Pi^0_1-complete. This step is READ, not checked here: the
    Pi^0_1 transfer is that leaf's own sorry, it relies on joins H5/H6, and it
    inherits p2's H16 (note 16, a hand proof under review). The existence
    question Z_Q is open for rational starts, so on those inputs (B)'s second
    half is open, not refuted."""
    return sorry(
        "J7 p2 N1/N3 (read, inherits H16): no enclosure rule decides equality;"
        " equality is Pi^0_1-complete on computable inputs. Z_Q open for"
        " rational starts"
    )
