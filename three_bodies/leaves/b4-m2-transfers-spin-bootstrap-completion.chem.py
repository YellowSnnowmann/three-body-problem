"""Leaf b4-m2-transfers-spin-bootstrap-completion: the spin-rate identity, the continuation,
and the honest next step after Theta*.

Group m2-transfers, residual id m2-transfers-r25. Serves node M2 (changes of the nearest pair)
and the compact half of node S2. It re-works `s2-compact-spin-bootstrap.chem.py`, which left two
steps as bare `sorry`s (J1 the spin rate, J3 the continuation).

Run:

    uv run chemlean three_bodies/leaves/b4-m2-transfers-spin-bootstrap-completion.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-spin-bootstrap-completion.chem.py

WHAT THIS PROGRAM CHECKS (exact, for every value of the unknowns):

  V1  the cross product of a vector with itself is zero (antisymmetry), componentwise;
  V2  the cross product is bilinear over the reals, componentwise;
  V3  a pull parallel to the radius gives no torque: g = lam q  =>  q x g = 0;
  V4  THE SPIN-RATE IDENTITY WITH EXACT VECTORS.  From Newton's equations, with q = x_i - x_j,
      a = x_c - x_i, b = x_c - x_j, g(x) = x/|x|^3,

          q'' = -G (m_i + m_j) g(q) + G m_c (g(a) - g(b)),      (EOM)
          q x q'' = G m_c ( q x g(a) - q x g(b) ).               (SR)

      V4 checks (SR) exactly.  The pair term -G(m_i+m_j) g(q) is parallel to q, so V3 kills it.
  N1  NON-ITERABILITY.  With s0 >= sigma >= 0 and K > 0, a restart whose start value obeys the
      linear loss s1 >= s0 - K h ends no later: h + (s1-sigma)/K <= (s0-sigma)/K.
  N2  two restarts compose with no gain: h1 + h2 + (s2-sigma)/K <= (s0-sigma)/K.
  N3  a signed exchange recovers a fraction: net loss s0 - s1 <= K h rho gives
      h + (s1-sigma)/K >= (s0-sigma)/K + (1-rho) h.
  N4  a net loss strictly below the absolute loss (rho < 1, h > 0) extends the horizon strictly.
  R1  a validated state at t1 (s(t1) >= sigma + delta) restarts the bootstrap over [t1, t1+delta/K].
  R2  a spin floor s(t) >= sigma for all t yields the gap floor r(t) >= d for all t.
  R3  a low spin only PERMITS a hit: Ecap <= 0 and s^2 <= 2 n r (k + r Ecap) give s^2 <= 2 n k r.

WHAT THIS PROGRAM DOES NOT CHECK (named `sorry` and joins by reading, hand proofs in the .md):

  * `the_calculus_of_the_spin_rate` (SORRY): the product rule d/dt (q x q') = q x q'' (because
    q' x q' = 0), and the reverse triangle inequality |d|v|/dt| <= |v'|. chemlean is an exact
    real-algebraic prover; it has no rule for a derivative or for a norm inequality.
  * `the_set_of_good_times_is_open_and_closed` (SORRY): the open-and-closed continuation in time.
    It is a textbook ODE fact (continuity of the flow, local existence, the blow-up criterion),
    not an algebraic identity; see md section 4.
  * the transfer of the floor across a change of nearest pair (md section 5): the exact Jacobi map
    of `s2-jacobi-change-map.chem.py`, cited and not re-proved here.

Nothing here is a statement for all time about a real orbit. The spin rate is exact; the
continuation is a named sorry; the iteration limitation is exact. No float is used anywhere.
"""

from fractions import Fraction

from chemlean import *

# ------------------------------------------------------------------ exact vector helpers


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def add(*vs):
    return [sum(c) for c in zip(*vs, strict=True)]


def mul(c, a):
    return [c * x for x in a]


def vec(name):
    return [unknown(f"{name}1"), unknown(f"{name}2"), unknown(f"{name}3")]


# ==================================================================================================
# V1-V5.  The spin rate, exact vectors.
# ==================================================================================================


@theorem
def V1_cross_of_a_vector_with_itself_is_zero():
    """q x q = 0, componentwise (antisymmetry of the cross product)."""
    q = vec("q")
    c = cross(q, q)
    return show(c[0] == 0) and show(c[1] == 0) and show(c[2] == 0)


@theorem
def V2_cross_is_bilinear():
    """q x (al u + be v) = al (q x u) + be (q x v), componentwise."""
    q, u, v = vec("q"), vec("u"), vec("v")
    al = unknown("al")
    be = unknown("be")
    lhs = cross(q, add(mul(al, u), mul(be, v)))
    rhs = add(mul(al, cross(q, u)), mul(be, cross(q, v)))
    return show(lhs[0] == rhs[0]) and show(lhs[1] == rhs[1]) and show(lhs[2] == rhs[2])


@theorem
def V3_a_pull_parallel_to_the_radius_has_no_torque():
    """g = lam q with lam a scalar gives q x g = 0, componentwise."""
    q = vec("q")
    lam = unknown("lam")
    g = mul(lam, q)
    c = cross(q, g)
    return show(c[0] == 0) and show(c[1] == 0) and show(c[2] == 0)


@theorem
def V4_the_spin_rate_identity_exact_vectors():
    """Given (EOM): q'' = -G (mi+mj) g(q) + G mc (g(a) - g(b)), with g(q) = lamq q, g(a) = lama a,
    g(b) = lamb b (the pulls are their vectors over the cubed lengths). Then (SR):

        q x q'' = G mc ( q x g(a) - q x g(b) ).

    The pair term is parallel to q, so V3 kills it; the rest is V2. Checked componentwise."""
    G = unknown("G", above=0)
    mi = unknown("mi", above=0)
    mj = unknown("mj", above=0)
    mc = unknown("mc", above=0)
    q, a, b = vec("q"), vec("a"), vec("b")
    lamq = unknown("lamq", above=0)
    lama = unknown("lama", above=0)
    lamb = unknown("lamb", above=0)
    gq, ga, gb = mul(lamq, q), mul(lama, a), mul(lamb, b)
    acc = add(mul(-G * (mi + mj), gq), mul(G * mc, add(ga, mul(-1, gb))))
    lhs = cross(q, acc)
    rhs = mul(G * mc, add(cross(q, ga), mul(-1, cross(q, gb))))
    return (
        V1_cross_of_a_vector_with_itself_is_zero()
        and V3_a_pull_parallel_to_the_radius_has_no_torque()
        and V2_cross_is_bilinear()
        and show(lhs[0] == rhs[0])
        and show(lhs[1] == rhs[1])
        and show(lhs[2] == rhs[2])
    )


@theorem
def V5_the_calculus_of_the_spin_rate():
    """d/dt (q x q') = q x q'' (as q' x q' = 0), and |d|v|/dt| <= |v'| for v = q x q'.  Hence
    |d s_ij / dt| <= G m_c |q| |g(a) - g(b)|, which the tide bound turns into K_ij.

    Textbook calculus. chemlean has no rule for a derivative or for the reverse triangle
    inequality, so this stays a named sorry; the hand proof is md section 3."""
    return sorry("product rule d/dt(q x q') = q x q'' and reverse triangle |d|v|/dt| <= |v'|")


# ==================================================================================================
# N1-N4.  The iteration question.
# ==================================================================================================

_s0 = unknown("s0", above=0)
_sig = unknown("sigma", above=0)
_K = unknown("K", above=0)
_h = unknown("h", above=0)
_s1 = unknown("s1")
_rho = unknown("rho", above=0)


@theorem
def N1_a_restart_reproduces_the_original_horizon():
    """A restart at t1 = t0 + h starts only from the linear loss s1 >= s0 - K h, so the largest
    start value it can use is s0 - K h. The restarted certified interval then ends at
    t1 + (s0 - K h - sigma)/K, which equals t0 + (s0 - sigma)/K identically: no gain. On the
    overlap the restarted bound (s0 - K h) - K (t - t1) equals the original bound s0 - K (t - t0),
    so the restart proves only a restriction of the first run."""
    t = unknown("t")
    horizon = show(_h + (_s0 - _K * _h - _sig) / _K == (_s0 - _sig) / _K)
    bound = show((_s0 - _K * _h) - _K * (t - _h) == _s0 - _K * t)
    return horizon and bound


@theorem
def N2_two_restarts_compose_without_gain():
    """Two restarts at t1 = t0 + h1 and t2 = t1 + h2, each using only the linear loss, end at
    t0 + h1 + h2 + (s0 - K (h1+h2) - sigma)/K = t0 + (s0 - sigma)/K: the two together reach
    exactly the original horizon.  Telescoping: k restarts give the same."""
    h2 = unknown("h2", above=0)
    with given():
        return show(_h + h2 + (_s0 - _K * (_h + h2) - _sig) / _K == (_s0 - _sig) / _K)


@theorem
def N3_a_signed_exchange_recovers_a_fraction_of_the_elapsed_time():
    """Net loss s0 - s1 <= K h rho with rho in [0, 1]. Then the restarted interval reaches
    h + (s1 - sigma)/K >= (s0 - sigma)/K + (1 - rho) h.  rho is the net loss over the absolute
    loss K h; rho = 1 is the worst case (no cancellation) and is N1."""
    with given(_s0 - _s1 <= _K * _h * _rho, _rho <= 1, _rho >= 0, _K > 0, _s0 >= _sig, _h >= 0):
        return show(_h + (_s1 - _sig) / _K >= (_s0 - _sig) / _K + (1 - _rho) * _h)


@theorem
def N4_a_net_loss_below_the_absolute_loss_extends_the_horizon():
    """rho < 1 and h > 0 give h + (s1 - sigma)/K > (s0 - sigma)/K: the restarted interval ends
    strictly later than the first.  This is the only way a restart can help -- genuine
    cancellation, net loss strictly below the absolute loss."""
    with given(_s0 - _s1 <= _K * _h * _rho, _rho < 1, _rho >= 0, _K > 0, _s0 >= _sig, _h > 0):
        return show(_h + (_s1 - _sig) / _K > (_s0 - _sig) / _K)


# ==================================================================================================
# R1-R3.  The three branches.
# ==================================================================================================


@theorem
def R1_a_validated_state_restarts_the_bootstrap():
    """A validated state at t1 with s(t1) = s1 >= sigma + delta (delta >= 0) restarts the
    bootstrap: on [t1, t1 + delta/K] the spin obeys s(t) >= s1 - K (t - t1) >= sigma, so
    s(t)^2 >= sigma^2.  This is the "restart from a validated state" branch."""
    s = unknown("s")
    t = unknown("t", above=0)
    delta = unknown("delta", above=0)
    s1 = unknown("s1")
    with given(s1 >= _sig + delta, s >= s1 - _K * t, t <= delta / _K, _K > 0):
        return show(s >= _sig) and show(s**2 >= _sig**2)


@theorem
def R2_a_spin_floor_for_all_time_yields_the_gap_floor():
    """For all t let s(t)^2 <= 2 n r(t) (k + r(t) Ecap) and s(t) >= sigma, with
    sigma^2 = 2 n d (k + d Ecap), n > 0, k > 0, Ecap >= 0. Then r(t) >= d for all t: the
    "invariant tail" branch, a spin floor for all time, is exactly the gap floor."""
    n = unknown("n", above=0)
    k = unknown("k", above=0)
    r = unknown("r", above=0)
    d = unknown("d", above=0)
    ec = unknown("Ecap", above=0)
    s = unknown("s", above=0)
    sig = unknown("sigma", above=0)
    with given(
        s**2 <= 2 * n * r * (k + r * ec),
        s >= sig,
        sig**2 == 2 * n * d * (k + d * ec),
        n > 0,
        k > 0,
    ):
        return show(r >= d)


@theorem
def R3_a_low_spin_only_permits_a_hit():
    """Ecap <= 0 and s^2 <= 2 n r (k + r Ecap) give s^2 <= 2 n k r: for a bound pair the spin can
    be small only because r is small.  Nothing here forces r < d; a spin below the threshold
    PERMITS a hit but does not produce one.  So the third branch must exhibit an actual gap < d."""
    n = unknown("n", above=0)
    k = unknown("k", above=0)
    r = unknown("r", above=0)
    s = unknown("s", above=0)
    ec = unknown("Ecap")
    with given(s**2 <= 2 * n * r * (k + r * ec), ec <= 0, n >= 0, k >= 0, r >= 0):
        return show(s**2 <= 2 * n * k * r)


# ==================================================================================================
# C.  The continuation, as a named sorry.
# ==================================================================================================


@theorem
def C_the_set_of_good_times_is_open_and_closed():
    """Let A = {t in I : all three gaps >= d on [t0, t], and the solution exists there}. A holds
    t0, is closed in I (gaps are continuous), and is open in I at each t < t0 + Theta (the chain
    gives all gaps strictly above d, and a solution with gaps >= d extends, since gaps >= d bound
    U above and hence the speeds by the energy). So A = I. Textbook ODE continuation; hand proof
    in md section 4, sub-facts U1-U3."""
    return sorry(
        "open-and-closed continuation in time; continuity, local existence, blow-up criterion"
    )


# ==================================================================================================
# Exact arithmetic instance: masses 1, 1, 1, d = 1/10, S1 = 4, E = -1, sigma = 0, s0 = 1, K = 800.
# ==================================================================================================
_M = 1
_D = Fraction(1, 10)
_S1 = 4
_E = -1
_ECAP = max(0, _E + 2 / _D)  # = 19
_SIG2 = 2 * Fraction(1, 2) * _D * (_M + _D * _ECAP)  # sigma^2 = (1/10)(29/10) = 29/100
_K_SHARP = 4 * Fraction(1, 2) * _S1 / _D**2  # 800
assert _ECAP == 19
assert Fraction(29, 100) == _SIG2
assert _K_SHARP == 800

# Non-iterability, with sigma = 0 for a clean rational instance: s0 = 1, K = 800, Theta0 = 1/800.
_s0x, _Kx = Fraction(1), 800
_theta0 = _s0x / _Kx  # 1/800
_hx = Fraction(1, 1600)
_s1x = _s0x - _Kx * _hx  # 1/2, the linear restart value
assert _hx + _s1x / _Kx == _theta0  # exactly, no gain
# With genuine cancellation rho = 1/2 the net loss is K h rho = 1/4, s1 = 3/4, and the restart
# reaches h + s1/K = 1/1600 + 3/3200 = 1/640 > 1/800.
_rho_x = Fraction(1, 2)
_s1c = _s0x - _Kx * _hx * _rho_x  # 3/4
assert _s1c == Fraction(3, 4)
assert _hx + _s1c / _Kx > _theta0
assert _hx + _s1c / _Kx == Fraction(1, 640)


# Prints:
#
#     b4-m2-transfers-spin-bootstrap-completion: V4 exact; N1-N4 exact; 2 named sorries.
#
@main
def run():
    print("b4-m2-transfers-spin-bootstrap-completion: V4 exact; N1-N4 exact; 2 named sorries.")
