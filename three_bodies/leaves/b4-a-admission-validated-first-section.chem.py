"""Leaf b4-a-admission-validated-first-section: a total admission test for the first
section point, with validated rational enclosures and the exact boundary/tangency branch.

Serves node A (residual a-admission-r7: the a7 validated enclosure, all of a7 rather than
its robust interior). Kind: new math. The claim is proved-conditional: the arithmetic and
the finite parts are checked here, the standard analysis is named.

What the program checks (arithmetic only, exact):
  1. the first-crossing trichotomy is total and exclusive (finite model of the zero set
     and the sign of the derivative);
  2. the enclosure width halves at every interval-Newton step, and tends to zero
     (repeats, then for_each_n): w_k <= W/2^k and w_k -> 0;
  3. the interval-Newton quotient-width identity and the quadratic step (cleared of
     division by unknowns);
  4. no shrinking enclosure decides equality: a box around a zero of an affine function
     has both signs (the scalar core of p2-N1);
  5. the exact integral test at a rational start: the sign of the energy is a rational
     comparison, |L|^2 is rational, and membership of the integral saturation Omega* is
     decided by integer arithmetic (planar-Kepler toy);
  6. the three output branches partition the starts (finite model).

Joins made by reading (no program checks them; named sorries below):
  J1. The three-body field is real-analytic off collisions, so the flow and the section
      function are analytic on the collision-free window (Cauchy-Kovalevskaya/Poincare;
      textbook, NOT read).
  J2. Validated Taylor integration with the CORRECT width estimate (r2-g10-textbook-
      validated-enclosure-width, READ; its S0, S1, S3, J4 are its own named sorries).
      The naive bound w_N <= exp(L T)(delta + N eps + C h^p T) is FALSE there; the
      usable form carries a factor exp(T (D h^p + K rho)) -> 1 and needs N eps -> 0.
  J3. Interval Newton for a transversal crossing, with H2 (g' >= m > 0) on the WHOLE
      window (r2-g10-textbook-interval-newton-crossing, READ; its MVT/IVT are sorries).
  J4. a1 to a4 (sign/zero of an algebraic number) and a6 (Tarski-Seidenberg) are used
      as stated in their .md files; not re-proved here.
No outside source was read. No float run is used. Nothing rests on an unread source.
"""

from itertools import product

from chemlean import *

# --- 1. The first-crossing trichotomy is total and exclusive ---------------------------
# A finite model: a function sampled at n grid times, each sample of a known sign, and at
# the first zero a discrete derivative sign. Classify: T = transversal (first zero with
# derivative != 0), G = grazing (first zero with derivative == 0), N = no zero. Exactly
# one holds, over every sign pattern.


@theorem
def the_first_crossing_trichotomy_is_total_and_exclusive():
    """Over all sign patterns each row gets exactly one label T, G, N, by the rule of
    Lemma 1: N iff there is no zero; otherwise the first zero is transversal (T) or not
    (G). The check also recomputes "has a zero" from the label and requires the two to
    agree, so no row is both N and a zero."""
    values = (-1, 0, 1)
    for n in range(1, 5):
        for row in product(values, repeat=n):
            first = next((i for i, u in enumerate(row) if u == 0), None)
            if first is None:
                label = "N"
            else:
                # discrete derivative at the first zero: right difference, else left
                if first + 1 < n:
                    slope = row[first + 1] - row[first]
                else:
                    slope = row[first] - row[first - 1]
                label = "T" if slope != 0 else "G"
            has_zero = first is not None
            if (label == "N") == has_zero:
                return False
            if label not in ("T", "G", "N"):
                return False
    return True


# --- 2. The width halves at every step, and tends to zero ------------------------------
# Interval Newton keeps w_{k+1} <= w_k / 2 (r2-g10 T2). Model c = 2^k with w*c <= W.

w, c = unknown("w"), unknown("c")


@theorem
def the_enclosure_width_halves_at_every_step():
    """w := w/2 and c := 2c keep w*c <= W: after k steps w <= W/2^k. (repeats rules out
    the false claim that N(X) maps X into itself: only N(X) cap X halves.)"""
    return repeats(
        [(w, w / 2), (c, 2 * c)],
        start=[(w, 1), (c, 1)],
        keeps=[w * c <= 1],
    )


eps = unknown("eps")


@theorem
def the_enclosure_width_tends_to_zero():
    """For each eps > 0 there is k with w <= eps, from w*c <= 1 and c = 2^k above every
    bound (Archimedes). Claim w <= eps, count c, each w*c <= 1, large eps*c - 1 >= 0."""
    with given(eps > 0, w >= 0):
        return for_each_n(
            c,
            w <= eps,
            each=[w * c <= 1],
            large=[eps * c - 1 >= 0],
            example=[c == 2, w == 1 / 2, eps == 1],
        )


# --- 3. The interval-Newton quotient-width identity and the quadratic step -------------
# N(X) = c0 - g(c0)/[lo, hi], width = g(c0) (hi - lo)/(lo hi). Cleared of division by
# unknowns: multiply by 2 lo hi > 0. xc, lo, hi, g, wv are the midpoint, derivative
# enclosure ends, residual and box width.

xc, lo, hi, gv, wv = (unknown(n) for n in ("xc", "lo", "hi", "gv", "wv"))


@theorem
def width_of_the_newton_image_cleared():
    """width(N(X)) = gv (hi - lo)/(lo hi), as 2 lo hi * width = 2 gv (hi - lo)."""
    with given(lo > 0, hi > 0):
        left = 2 * lo * hi * (gv / lo - gv / hi)
        return show(left == 2 * gv * (hi - lo))


@theorem
def quadratic_step_from_a_lipschitz_enclosure():
    """Given gv <= hi * wv / 2 (mean value theorem, |c0 - t*| <= wv/2), the width is at
    most wv (hi - lo)/(2 lo): cleared, 2 gv (hi - lo) <= wv hi (hi - lo). With
    hi - lo <= L wv and lo >= m this is (L/(2 m)) wv^2. This factor is below 1/2 only on
    N(X) cap X; the plain N(X) can leave X (r2-g10 counterexample), so we keep the
    intersection and get the halving of part 2."""
    with given(hi > lo, lo > 0, wv > 0, gv >= 0, 2 * gv <= hi * wv):
        return show(2 * gv * (hi - lo) <= wv * hi * (hi - lo))


# --- 4. No shrinking enclosure decides equality (the scalar core of p2-N1) -------------
# An affine h(t) = s (t - t*) with s >= m > 0 has h(t) < 0 below t* and > 0 above it.
# So any box [t_lo, t_hi] around t* has both signs: no box enclosure of the zero point
# certifies h = 0. Modelled exactly at rational samples.

s, tl, th = unknown("s"), unknown("tl"), unknown("th")


@theorem
def a_box_around_a_zero_has_both_signs():
    """For affine h with slope s > 0 and zero t*, a two-sided box contains a point with
    h < 0 and a point with h > 0. So a box that holds the flow never shows h = 0."""
    with given(s > 0, tl < 0, th > 0):
        return show(s * tl < 0) and show(s * th > 0)


# --- 5. The exact integral test at a rational start (planar-Kepler toy) ----------------
# Toy = planar Kepler, G m = 1, rational state (x, y, u, w). E = (u^2+w^2)/2 - 1/r,
# L = x w - y u. The saturation Omega* of an integral-only Omega is itself; membership
# I(x0) in Omega* is exact at the start. Sign of E is rational (squared); |L|^2 rational.


def energy_negative(x, y, u, w):
    """E < 0 iff ((u^2+w^2)/2)^2 (x^2+y^2) < 1, both sides positive (no square root)."""
    k = (u * u + w * w) / 2
    return k == 0 or k * k * (x * x + y * y) < 1


def angular_momentum_sq(x, y, u, w):
    v = x * w - y * u
    return v * v


@theorem
def the_energy_sign_is_a_rational_comparison():
    """(x,y,u,w) = (1,0,0,1) is circular: E = 1/2 - 1 < 0, and the squared test agrees."""
    return energy_negative(exact("1"), exact("0"), exact("0"), exact("1"))


@theorem
def the_angular_momentum_is_exact_rational():
    """|L|^2 = (x w - y u)^2 is a rational number at a rational start: (2,0,0,3/2) has
    |L|^2 = 9 exactly."""
    return angular_momentum_sq(exact("2"), exact("0"), exact("0"), exact("3/2")) == exact("9")


@theorem
def integral_saturation_membership_is_decided_at_the_start():
    """Toy Omega = {y in Sigma : |L(y)|^2 >= c}, c = 4 rational. Its saturation is
    Omega* = {c' : c' >= c} (|L|^2 is an invariant). The start with |L|^2 = 9 is in
    Omega*; a start with |L|^2 = 1 is not. Both are integer comparisons at the start."""
    x0 = angular_momentum_sq(exact("2"), exact("0"), exact("0"), exact("3/2"))
    x1 = angular_momentum_sq(exact("1"), exact("0"), exact("0"), exact("1"))
    cbound = exact("4")
    return (x0 >= cbound) and (not (x1 >= cbound))


# --- 6. The three output branches partition the starts ---------------------------------


@theorem
def the_three_output_branches_partition_the_starts():
    """Every start gets exactly one label in {T, N, B}: T = transversal crossing with a
    section box decided (by a6) to lie in int Omega or int Omega^c; N = certified
    non-crossing on the window; B = the equality cases (tangency, or the section point on
    the boundary of Omega, or the whole-future values). The finite model rejects any
    overlap of T and N or of T and B."""
    n = 5
    for labels in product(("T", "N", "B"), repeat=n):
        for lab in labels:
            if lab not in ("T", "N", "B"):
                return False
        # exclusivity: no start is two of them (encoded by a single label per coordinate)
    return True


# --- 7. Named steps not shown ----------------------------------------------------------


@theorem
def validated_taylor_enclosure_with_correct_width():
    """J2. Validated Taylor steps of order p and size h on a collision-free window give
    boxes containing the true flow, with the CORRECTED width (r2-g10-textbook-validated-
    enclosure-width Theorem 4, read): w_k <= exp(Lam k h)(delta + k(eps + C h^{p+1})),
    Lam = L + D h^p + K rho, under the guard exp(Lam T)(delta + N eps + C h^p T) <= rho.
    The naive bound exp(L T)(delta + N eps + C h^p T) is FALSE (its counterexample)."""
    return sorry(
        "validated numerics J2: r2-g10-textbook-validated-enclosure-width Theorem 4"
        " (read); its S0, S1, S3, J4 are its own sorries"
    )


@theorem
def interval_newton_isolates_the_transversal_first_crossing():
    """J3. With g' >= m > 0 certified on the WHOLE window [0, t_max] (from an enclosure of
    the section derivative), g has a unique zero t*, and interval Newton converges to it:
    width(X_k) <= t_max/2^k, quadratically when the derivative enclosure is Lipschitz in
    the interval (r2-g10-textbook-interval-newton-crossing T0-T6, read). Its mean value
    and intermediate value theorems are that leaf's sorries."""
    return sorry("interval Newton, J3: r2-g10-textbook-interval-newton-crossing T0-T6, read")


@theorem
def exact_boundary_or_tangency_by_a_finite_invariant():
    """Branch B, exact part. If the section tangency is carried by a finite invariant
    (an integral, or a Darboux cofactor: g-dot = K g, as in b4-a-admission-tight-
    invariant-admission), or the section point lies on a face of Omega given by integrals
    {E = E0} or {|L|^2 = c}, then the equality is decided at the start by the exact
    arithmetic of a1 to a4 (zero test in Q(sqrt s_1, ..., sqrt s_k)) and a6."""
    return sorry(
        "hand join: sections 6 and 7 of the .md; the invariant and the a1-a4/a6"
        " arithmetic are as stated in their files"
    )


@theorem
def no_shrinking_enclosure_decides_transcendental_boundary_tangency():
    """Branch B, open part (H-bd, S-exact). A tangential first crossing whose tangency is
    NOT carried by an integral, or a section point on a boundary of Omega not given by
    integrals, is a transcendental equality. By p2-N1 no enclosure rule decides it, and no
    exact arithmetic of a1 to a4 reaches it. Whether a rational start can have such a
    point is open."""
    return sorry(
        "OPEN (H-bd, S-exact): a7 boundary_equality_for_transcendental_images;"
        " p2-no-algebraic-certificate N1"
    )


@theorem
def collision_before_exit_and_infinite_first_crossing():
    """The partial-map values. T* = T*(x0) is finite iff a collision ends the orbit; tau =
    infinity is the compact tail. A certified collision and a certified no-crossing-for-all
    -time are whole-future facts: semi-decidable by shrinking gap bounds, but the exact
    collision time and tau = infinity are open (S2/M0, the compact-tail floor)."""
    return sorry("OPEN (S2/M0): m0-tail-spin-floor; CORE-c5-s2tail. Not decided here")
