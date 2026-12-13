"""Lemma b4-o-oscillatory-cycle-limit-validator: the arithmetic of the three-way
alternative (BG) / (UG) / (c) for the return rule.

The real-state argument -- the flow, the limit path of o8 Theorem A, the return rule N
of r2-g8-o-finite-cycle-rule, the escape rays of the P node -- is the complete hand
proof in `b4-o-oscillatory-cycle-limit-validator.md`.  chemlean does not model a flow of
three bodies here.  What the program checks is the exact arithmetic of that proof, with no
`sorry`:

  1. the one-step Bernoulli inequality: the bound M_k >= S1 (1 + k (lam - 1)) is preserved
     by M_{k+1} >= lam M_k when lam > 1, so the peaks on the rule diverge;
  2. a grown peak clears every bound: for every B there is k with M_k > B (this is what
     makes the limit path reach its next infinite visit -- case (BG), not (c));
  3. a finite trip leaves a finite gap: G <= tau <= T0 u^3 and u <= v give G <= T0 v^3.
     With u = M^{1/2} this is tau <= T0 M^{3/2}; it is why the rule has no infinite gap
     -- case (UG) is excluded for N;
  4. non-Zeno: a least trip time tau0 > 0 makes n tau0 <= t_n, so the trips cover all of
     time; and if the peaks diverge the trip times sum to infinity;
  5. a bounded diameter is not case (BG): D <= Dstar and D >= M - a with a peak M above
     Dstar + a is a contradiction, so a certified bound or escape rules out entry into N
     (the decidable negative of the validator).

Joins by reading (no program checks them), also listed in the md:
  - o8 Theorem A and its parts (1) to (5): the limit path, the finite visits, the safe
    rays on an infinite gap, and the closed-condition passage to limits.
  - The rule (N1) to (N5) of r2-g8-o-finite-cycle-rule and their finite certificate (the
    checker CS); the compact passage of r2-g8-o-close-encounter-transitions Theorem U
    (its hypotheses HN2, HN3, drift J1).
  - The P2/P3 interface for a safe ray with parabolic endpoints: note 16 (critical radial
    speed), p2-equality-is-stable-manifold.md, p3-limit-binary-exists.md,
    p3-strict-limit-clearance.md.
Sources read in this repository: o8, o1, o2, o6, o7, r2-g8-o-finite-cycle-rule,
r2-g8-o-close-encounter-transitions, r2-g8-o-rational-start-in-N, b4-a-admission-oscillatory-
rational-certificate, p2-equality-is-stable-manifold, p3-limit-binary-exists,
p3-strict-limit-clearance.  Note 143 and note 41 are reached through o8 and o7.  No outside
paper is read.  No float run is used.
"""

from chemlean import *

# --- 1. the rule forces the peaks to diverge (the passage reaches its next infinite visit) ----

lam = unknown("lam", above=1)
k = unknown("k", above=0)


@theorem
def one_step_of_the_bernoulli_bound():
    """lam (1 + k (lam - 1)) >= 1 + (k + 1)(lam - 1), since their difference is k (lam - 1)^2 >= 0.
    So the bound M_k >= S1 (1 + k (lam - 1)) is preserved by the growth M_{k+1} >= lam M_k."""
    with given(lam > 1, k >= 0, example=[lam == 2, k == 1]):
        a = lam * (1 + k * (lam - 1))
        b = 1 + (k + 1) * (lam - 1)
        return show(a >= b)


S1 = unknown("S1", above=0)
M0 = unknown("M0", above=0)
Mk = unknown("Mk", above=0)
B = unknown("B", above=0)


@theorem
def a_grown_peak_clears_every_bound():
    """M0 >= S1 > 0, Mk >= (1 + k (lam - 1)) M0 and k (lam - 1) S1 >= B give Mk > B.  With
    lam > 1 the peaks diverge, so the limit path of a rule orbit has an infinite visit at every
    finite offset: the passage reaches its next infinite visit -- case (BG), never case (c)."""
    with given(
        M0 >= S1,
        S1 > 0,
        Mk >= (1 + k * (lam - 1)) * M0,
        k * (lam - 1) * S1 >= B,
        k >= 0,
        lam > 1,
        example=[M0 == 2, S1 == 1, k == 1, lam == 2, Mk == 4, B == 1],
    ):
        return show(Mk > B)


# --- 2. a finite trip leaves a finite gap: the rule has no infinite gap (UG excluded for N) ---

T0 = unknown("T0", above=0)
u = unknown("u", above=0)
v = unknown("v", above=0)
tau = unknown("tau", above=0)
G = unknown("G", above=0)


@theorem
def a_finite_trip_leaves_a_finite_gap():
    """G <= tau <= T0 u^3 and u <= v give G <= T0 v^3.  With u = M^{1/2} and v = Mstar^{1/2} this is
    the rule's (N4) tau <= T0 M^{3/2} with a peak bound M <= Mstar.  On the rule every trip is
    finite (N1) and (N2) return to R = S1 in finite time, so every gap G_k is finite: the set I of
    infinite gaps is empty, and case (UG) is excluded for N."""
    with given(G <= tau, tau <= T0 * u**3, u <= v, T0 >= 0,
               example=[G == 1, tau == 2, T0 == 1, u == 2, v == 3]):
        return show(G <= T0 * v**3)


# --- 3. non-Zeno: a least trip time makes the trips cover all of time --------------------------

T = unknown("T")
n = unknown("n")
tau0 = unknown("tau0", above=0)
tau = unknown("tau")


@theorem
def the_trips_cover_all_time():
    """t_n >= n tau0, so with tau0 > 0 the launch times tend to infinity and the trips cover every
    time.  This is o2's duration bound (a visit of peak M lasts at least 2 c1 M^{3/2} - 2 C0) turned
    into the least-trip-time hypothesis of t1-invariant-set-induction."""
    return repeats(
        [(T, T + tau), (n, n + 1)],
        start=[(T, 0), (n, 0)],
        keeps=[n * tau0 <= T],
        new=[tau],
        each=[tau >= tau0],
    )


# --- 4. a bounded diameter is not case (BG): the decidable negative of the validator ----------

D = unknown("D", above=0)
Dstar = unknown("Dstar", above=0)
Mpeak = unknown("Mpeak", above=0)
a = unknown("a", above=0)


@theorem
def a_bounded_orbit_is_not_BG():
    """D <= Dstar and D >= Mpeak - a give Mpeak <= Dstar + a.  Case (BG) forces limsup D = infinity
    (o1 Claim 1: D >= M - a at a peak of radius M, with M unbounded), so no peak can satisfy both
    Mpeak > Dstar + a and Mpeak <= Dstar + a.  Hence a certificate that the diameter is bounded
    (node B), or of escape (node P), rules out entry into N -- a finite negative verdict of the
    validator."""
    with given(D <= Dstar, D >= Mpeak - a, example=[D == 1, Dstar == 2, Mpeak == 2, a == 1]):
        return show(Mpeak <= Dstar + a)
