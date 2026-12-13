"""Scalar checks for h4-k7-clock-binet-timing (see the markdown beside it).

Core k7-clock (note 89), the spin-bounded-below branch |s0| >= 1/2.  The leaf asks
whether a genuine periapsis (a radial turning point, y = q.u = 0, with X = +e) occurs
by time 6.53.  This program carries the scalar content:

(T) TIMING (read join J9 to the Sundman leaf, scalar arithmetic checked here).  int r^2/h d phi
    = int r dtau over one radial period, and the tau-clock time of one period is
    t(2 pi) <= 2 pi (1 + 39.2 lambda) < 6.53.  Two things are read, not re-derived: the
    integrated-twice identity int_0^{2 pi} delta = int_0^{2 pi} f(1 - cos) (giving
    int delta <= 2 pi M) and T* > 2 pi (so t(2 pi) is defined and the window [0, 2 pi]
    lies in the domain).  Both are (d) and (e) of h4-k7-clock-direct-sundman-oscillator.
    Only the final rational comparison is checked in this program.

(CV) CONVEXITY => GENUINE PERIAPSIS OUTSIDE ONE PHASE WINDOW (proved).  On the arc
    J = {|tau - tau_m| <= pi/3} the tau-clock radius has r_tautau = f - e0 cos(tau-a)
    - delta >= e0/2 - 5 M lambda > 0 for e0 > 392 lambda: r is strictly convex, r_tau
    has a unique - to + crossing, a strict local min with X = + e.  Covers every phase
    a with tau_m in [pi/3, 5 pi/3], i.e. a outside (2 pi/3, pi).

(C1) THE PREVIOUS OBSTRUCTION IS INADMISSIBLE (new, proved).  f = (1-rho) r + r B and
    rho(0) = 1 give f(0) = r0 B(0), so |f(0)| <= lambda r0^3 <= (2.04)^3 lambda =
    8.489664 lambda < 39.2 lambda = M lambda.  A resonant forcing with |f(0)| = M lambda
    (the earlier (W) witness) violates the leaf's own bounds at tau = 0.

(N1)/(N2) THE WINDOW NARROWS TO e0 sin a <= 76 lambda (new, proved).  For every
    admissible forcing (g = 1-rho with g(0)=0, |g| <= 15 lambda, |g'| <= 2.016 lambda,
    |B| <= lambda r^2), the resonant component obeys int_0^{2 pi} f cos tau dtau >=
    -76 lambda (by-parts on the slow g).  Hence y(2 pi) = e0 sin a + int f cos tau
    >= e0 sin a - 76 lambda > 0 when e0 sin a > 76 lambda; with y(0) > 0 and
    y(a + pi/2) < 0 (e0 > 4 M lambda) there is a genuine periapsis in (a + pi/2, 2 pi),
    by t < 6.53.  The window shrinks from e0 sin a <= 156.8 lambda to e0 sin a <= 76 lambda.

chemlean has no derivative or integral, so the analytic steps are hand proofs in the
.md; the named sorries stand for textbook calculus and for the section-7 float evidence.
Every number below is exact rational; no float, no measurement.

  J1  Newton in units G(m1+m2)=1: q'' = -q/r^3 + T, |T| <= lambda r,
      rho = 2/r - |u|^2, rho' = -2 u.T, B = q.T, |B| <= lambda r^2.  (prose)
  J2  first-exit bounds on [0,7]: |rho-1| < 15 lambda, |rho'| <= 2.016 lambda,
      r < 2.04, |s-s0| <= 29 lambda, |e-e0| <= 29 lambda.            (prose)
  J3  int_0^{2 pi}|sin| = int_0^{2 pi}|cos| = 4, int_0^{2 pi}(1-cos) = 2 pi,
      int_0^{2 pi}|sin(2 tau - a)| d tau = 4.                        (sorry)
  J4  IVT on the continuous y = r_tau, and the local min has X = +e.  (sorry)
  J5  f = (1-rho) r + r B with rho(0) = 1, so f(0) = r0 B(0), |f(0)| <= lambda r0^3. (checked)
  J6  by-parts: int g cos tau = -int g' sin tau (g sin has zero boundary); likewise
      int g cos(2 tau - a) = -(1/2) int g' sin(2 tau - a).            (checked scalars)
  J7  |g(tau)| <= 2.016 lambda tau from g(0) = 0, |g'| <= 2.016 lambda. (prose)
  J8  the section-7 numeric residual (ramp and random search).        (sorry, evidence)
  J9  T* > 2 pi, and the integrated-twice identity
      int_0^T delta = int_0^T f(s)(1 - cos(T - s)) ds (so |int delta| <= 2 pi M).  Both
      are read from h4-k7-clock-direct-sundman-oscillator (e), (d).            (prose)
"""

from chemlean import *

LAM = exact("1/1000")
TARGET = exact("653/100")  # 6.53
PI_LO = exact("31415/10000")  # pi > 3.1415
PI_UP = exact("31416/10000")  # pi < 3.1416
M = exact("392/10")  # 39.2
FOUR_M = 4 * M  # 156.8
RMAX = exact("51/25")  # 2.04
RATE = exact("252/125")  # 2.016, the |rho'| bound
E0_MAX = exact("867/1000")  # e0 <= sqrt(3)/2 < 0.867
WINDOW_OLD = FOUR_M * LAM  # 156.8 lambda, the previous window
WINDOW_NEW = exact("76") * LAM  # 76 lambda, the narrowed window


# ---------------------------------------------------------------- element tube


@theorem
def tube_is_positive():
    """|s| >= |s0| - 29 lambda >= 1/2 - 29/1000 = 471/1000 > 0, so phi_dot = |s|/r^2
    is a positive clock and r is bounded away from zero on [0,7]."""
    return exact("1/2") - 29 * LAM == exact("471/1000") and exact("471/1000") > 0


# ---------------------------------------------------------------- forcing bound


@theorem
def forcing_coefficient():
    """|f| <= (15 * 2.04 + 2.04^3) lambda.  15*2.04 = 30.6, 2.04^3 = 8.489664,
    sum = 39.089664 < 39.2."""
    return (
        exact("15") * RMAX + RMAX**3 == exact("39089664/1000000") and exact("39089664/1000000") < M
    )


@theorem
def rmax_cubed():
    """(2.04)^3 = 132651/15625 = 8.489664."""
    return exact("8489664/1000000") == RMAX**3 and exact("132651/15625") == RMAX**3


# -------------------------------------------------------------------- time bound


@theorem
def time_of_one_turn():
    """(T) scalar arithmetic only: with lambda <= 1/1000 and pi < 3.1416,
    2 * 3.1416 * (1 + 392/10000) < 6.53.  Exact rationals.  The inequality
    t(2 pi) <= 2 pi (1 + M lambda) and T* > 2 pi are read from J9 (Sundman (d), (e))."""
    return exact("2") * PI_UP * (1 + M * LAM) < TARGET


@theorem
def angular_action_equals_tau_time():
    """The angular action int r^2/h d phi equals the tau-clock time int r dtau with the
    substitution d phi = (h/r) dtau: (r^2/h) * (h/r) = r.  Exact identity (r > 0, h > 0)."""
    r, h = unknown("r"), unknown("h")
    with given(r > 0, h > 0, example=[r == 1, h == exact("1/2")]):
        return show((r * r / h) * (h / r) == r, using=[h])


# ------------------------------------------------------- the convexity threshold


@theorem
def convexity_threshold():
    """(CV): on the arc cos(tau-a) <= -1/2, r_tautau >= e0/2 - (M + 4M) lambda > 0 when
    e0 > 2(M + 4M) lambda = 10 M lambda = 392 lambda.  Arithmetic: M + 4M = 5M = 196,
    2 * 196 = 392."""
    return M + FOUR_M == 5 * M and exact("392/1000") == 2 * (M + FOUR_M) * LAM


@theorem
def min_is_plus_e():
    """At a strict local min of r inside [0, 2 pi], r_tau = 0 and r_tautau = X + r B >= 0,
    giving X >= -lambda r^3 >= -(2.04^3) lambda = -8.489664 lambda.  If X = -e then
    e <= 8.489664 lambda; but e >= e0 - 29 lambda and e0 > 392 lambda give
    e > 363 lambda > 8.489664 lambda.  Hence X = + e: a genuine periapsis."""
    return (
        exact("8489664/1000000") == RMAX**3
        and exact("363/1000") == exact("392/1000") - 29 * LAM
        and exact("363/1000") > RMAX**3 * LAM
    )


# ----------------------------------------------------- (C1) f(0) is not M lambda


@theorem
def f0_bound_is_below_M():
    """(C1): f = (1-rho) r + r B with rho(0) = 1 gives f(0) = r0 B(0) and
    |f(0)| <= r0 * lambda r0^2 = lambda r0^3 <= (2.04)^3 lambda = 8.489664 lambda.
    A forcing with |f(0)| = M lambda = 39.2 lambda is inadmissible.
    Check: 8.489664 < 39.2, and RMAX^3 = 8.489664."""
    return exact("8489664/1000000") == RMAX**3 and RMAX**3 < M


# ------------------------------------------- (N1)/(N2) the narrowed resonant bound


@theorem
def by_parts_pieces():
    """(N1), the scalar pieces (all times lambda).  g(0) = 0, |g| <= 15 lambda,
    |g'| <= 2.016 lambda.
      int g cos tau          <= |g'| * int|sin|        = 2.016 * 4          = 8.064;
      int g cos(2 tau - a)   <= (1/2)|g'| * int|sin|   = (1/2)*2.016*4      = 4.032;
      int g dtau             <= |g'| * (2 pi)^2/2     = 2.016 * 2 pi^2      < 39.7944;
      int g delta cos tau    <= 15 * 2 pi * 4 M        = 15*2*pi*156.8       < 14.78 / lambda;
      int r B cos tau        <= (2.04)^3 * 4           = 33.958656.
    Check the exact rational identities 2.016*4 = 8.064, (1/2)*2.016*4 = 4.032,
    4*(2.04)^3 = 33.958656, and 2.016*2*(31416/10000)^2 < 39.7944."""
    return (
        exact("8064/1000") == RATE * 4
        and exact("1/2") * RATE * 4 == exact("4032/1000")
        and exact("33958656/1000000") == 4 * RMAX**3
        and exact("397945/10000") > 2 * RATE * PI_UP**2
        and exact("15") * 2 * PI_UP * FOUR_M * LAM < exact("14779/1000")
    )


@theorem
def resonant_component_bound():
    """(N1): int_0^{2 pi} f cos tau dtau >= -76 lambda.  Sum of the pieces:
      8.064  +  e0*(1/2)*(39.7944 + 4.032)  +  14.78  +  33.958656
    with e0 <= 867/1000 gives
      8.064 + (867/1000)*21.9132 + 14.78 + 33.958656 < 76.
    Exact rational arithmetic; the three-pieces 14.78 is the ceil of 14.778086/1."""
    e0_term = E0_MAX * (exact("1/2") * (exact("397945/10000") + exact("4032/1000")))
    total = exact("8064/1000") + e0_term + exact("14778/1000") + exact("33958656/1000000")
    return total < 76


@theorem
def window_narrowed():
    """The narrowed window e0 sin a <= 76 lambda is strictly inside the previous window
    e0 sin a <= 4 M lambda = 156.8 lambda: 76 < 156.8.  And the (N2) hypothesis
    e0 > 4 M lambda = 156.8 lambda is compatible with the residual e0 sin a <= 76 lambda."""
    return exact("76") < FOUR_M and WINDOW_NEW < WINDOW_OLD and exact("1568/10") == FOUR_M


@theorem
def y_endpoint_signs():
    """(N2): with e0 > 4 M lambda, at tau = a + pi/2 (in (0, 2 pi) for a in (0, pi)) the
    comparison gives y = -e0 + delta_tau <= -e0 + 4 M lambda < 0; and y(2 pi) =
    e0 sin a + int f cos tau >= e0 sin a - 76 lambda > 0 when e0 sin a > 76 lambda.
    Symbolic: if A > B >= 0 and |d| <= B then -A + d < 0; and e0 sin a - 76 lambda > 0."""
    A, B, d = unknown("A"), unknown("B"), unknown("d")
    with given(
        A > B,
        B >= 0,
        d <= B,
        d >= -B,
        example=[A == 1, exact("1/2") == B, d == 0],
    ):
        return show(-A + d < 0, using=[A, d])


# ------------------------------------------------------------- named hand steps


@theorem
def sorry_turn_integral_abs_cos():
    """int_0^{2 pi}|sin| = int_0^{2 pi}|cos| = 4, int_0^{2 pi}(1 - cos) = 2 pi, and
    int_0^{2 pi}|sin(2 tau - a)| d tau = 4: textbook FTC, stated by hand in the .md.
    Named sorry (no integral in chemlean)."""
    return sorry("int |sin|,|cos| = 4, int(1-cos) = 2 pi, int|sin(2tau-a)| = 4 (FTC)")


@theorem
def sorry_crossing_and_min_is_plus_e():
    """IVT on the continuous y = r_tau between its three signs (+ at 0, - at a+pi/2,
    + at 2 pi) gives a - to + crossing in (a+pi/2, 2 pi), a strict local min of r; at it
    r_tautau >= 0 and X = r_tautau - rB >= -8.49 lambda, forcing X = + e.  Textbook
    analysis (IVT, a one-line sign split), stated by hand.  Named sorry (no derivative)."""
    return sorry("IVT on r_tau; local min has X = +e (IVT + one-line sign split)")


@theorem
def sorry_numeric_residual():
    """The section-7 residual (e0 sin a <= 76 lambda): the maximal admissible ramp
    g = min(2.016 lambda tau, 15 lambda), B = 0 gives the first genuine periapsis at
    t <= 6.343 < 6.53 for every window phase, and a random search over slowly-varying g
    gives worst t = 6.31.  Float runs (closed form and RK4 agree): evidence, not proof.
    Named sorry."""
    return sorry("residual float runs: ramp and random search give t <= 6.35 < 6.53 (evidence)")


# Prints:
#
#     h4-k7-clock-binet-timing: window narrowed to e0 sin a <= 76 lambda; (W) inadmissible
#
@main
def main():
    print("h4-k7-clock-binet-timing: window narrowed to e0 sin a <= 76 lambda; (W) inadmissible")
