"""Leaf b4-o-oscillatory-a3-uniform-drift: the scalar steps of the drift bound uniform in the
peak B, the derived radial window, and the no-Zeno visit-time floor.

Serves node O (residual IDs o-oscillatory-r7 DR uniform in B, o-oscillatory-r9 no-Zeno,
o-oscillatory-r10 the radial bound H).  The analysis is in the .md beside this file; the
program checks the finite scalar algebra, one symbolic derivative identity, and one rigorous
numeric integral bound.

The program holds no `sorry`.  What it leans on is listed here, and the .md proves each.

Hand joins (no program checks them):

- J1. Tidal force and potential bounds.  |T| <= 16 m3 r/R^3 and |Y'' + mt N/R^2| <= 12 mt
  r^2/R^4 while r <= R/2.  DERIVED in the .md from the exact Taylor remainder and the two
  norm bounds |DF(z)| = 2/|z|^3 and |D^2F(z)[h,h]| <= 6 |h|^2/|z|^4.
- J2. Vector identities from q'' = -kappa q/r^3 + T and Y'' = -mt N/R^2 + U:
  eps' = u.T, s' = q x T, h' = Y x U, and R'' = |h|^2/R^3 + N.Y'' = -(mt/R^2) Lambda,
  Lambda = 1 - |h|^2/(mt R) - R^2 N.U/mt.
- J3. Kepler facts for the osculating pair (textbook, not looked up): |s|^2 = kappa a (1-e^2),
  |u|^2 = kappa (2/r - 1/a), r <= a(1+e) < 2 a_hi.
- J4. The first-failure (continuity) argument and extension of a maximal solution while the
  gaps stay bounded below.  Standard ODE facts.
- J5. The Fundamental Theorem of Calculus.  Used twice.  The theorem `leg_antiderivative_slope`
  checks that the closed form below has the integrand as its slope, and `leg_bound_algebra`
  checks the endpoint inequality; the FTC turns the two into the definite-integral bound.
- J6. The value integral_0^1 sqrt(x/(1-x)) dx = pi/2.  Complete hand proof in the .md
  (x = sin^2 theta, then 2 sin^2 = 1 - cos 2 theta).  chemlean cannot hold it: its `pi` is a
  bounded number (error about 4e-10), so no computation can give the exact value.  This is the
  precise obstruction recorded in .md section 4.  The program instead checks the RATIONAL lower
  bound integral_0^1 sqrt(x/(1-x)) dx >= 3/2 (theorem `kepler_area_is_at_least_three_halves`).
- J7. Instantiation of the scalar theorems of this file at the physical quantities is by
  reading; chemlean does not link the unknowns of different theorems.
"""

from chemlean import *

_calculus = use("calculus")
_root = _calculus.root

# ---------------------------------------------------------------------------
# r10.  The radial window R'' = -(mt/R^2) Lambda, free of the peak B.
# The two losses that define Lambda are each at most 1/4, so Lambda lies in [1/2, 2].
# ---------------------------------------------------------------------------


@theorem
def spin_term_le_quarter():
    # |h| <= 2 hm and R >= S give |h|^2/(mt R) <= 4 hm^2/(mt S) <= 1/4 once mt S >= 16 hm^2.
    T, hm = [unknown(n) for n in ("T", "hm")]
    with given(T > 0, hm >= 0, 16 * hm**2 <= T):
        return show(4 * hm**2 / T <= 1 / 4)


@theorem
def tide_term_le_quarter():
    # |R^2 N.U|/mt <= 12 r^2/R^2 <= 48 a_hi^2/S^2 <= 1/4 once S >= 14 a_hi (indeed <= 12/49).
    S, ah = [unknown(n) for n in ("S", "ah")]
    with given(S > 0, ah > 0, 14 * ah <= S):
        return show(48 * ah**2 / S**2 <= 1 / 4) and show(48 * ah**2 / S**2 <= 12 / 49)


@theorem
def radial_window():
    # Lambda = 1 - t1 - t2, with 0 <= t1 <= 1/4 (spin loss) and -1/4 <= t2 <= 12/49 (tidal loss).
    # Then 1/2 <= Lambda <= 2.
    t1, t2 = [unknown(n) for n in ("t1", "t2")]
    with given(t1 >= 0, t1 <= 1 / 4, t2 >= -1 / 4, t2 <= 12 / 49):
        Lam = 1 - t1 - t2
        return show(Lam >= 1 / 2) and show(Lam <= 2)


@theorem
def radial_window_tight():
    # The true window is tighter: Lambda in [1 - 1/4 - 12/49, 1 + 12/49] = [99/196, 61/49].
    t1, t2 = [unknown(n) for n in ("t1", "t2")]
    with given(t1 >= 0, t1 <= 1 / 4, t2 >= -12 / 49, t2 <= 12 / 49):
        Lam = 1 - t1 - t2
        return show(Lam >= 99 / 196) and show(Lam <= 61 / 49)


@theorem
def note41_window():
    # R'' = -Lambda/R^2 with Lambda in [1/2, 2] lies in note-41/o2 H: -2/R^2 <= R'' <= -1/(2 R^2).
    Lam, R = [unknown(n) for n in ("Lam", "R")]
    with given(R > 0, Lam >= 1 / 2, Lam <= 2):
        Rpp = -Lam / R**2
        return show(Rpp >= -2 / R**2) and show(Rpp <= -1 / (2 * R**2))


# ---------------------------------------------------------------------------
# r7.  The DR integral bound int R^(-3) dt <= c3 S^(-3/2), uniform in B, from the closed-form leg.
# The definite integral is int_{x0}^1 x^(-5/2)(1-x)^(-1/2) dx = A(1) - A(x0) with
# A(x) = -2 sqrt((1-x)/x) - (2/3) ((1-x)/x)^(3/2)   (Fundamental Theorem of Calculus, J5).
# The program checks the slope A'(x) = x^(-5/2)(1-x)^(-1/2) and the endpoint bound.
# ---------------------------------------------------------------------------


def _leg_antiderivative(t):
    u = (1 - t) / t
    return -2 * _root(u) - (2 / 3) * u * _root(u)


@theorem
def leg_antiderivative_slope():
    # A'(x) = x^(-5/2)(1-x)^(-1/2) for 0 < x < 1: the integrand of the leg integral.
    x = unknown("x")
    with given(x > 0, x < 1):
        slope = _calculus.slope(_leg_antiderivative, x)
        integrand = 1 / (x**2 * sqrt(x) * sqrt(1 - x))
        return agrees(slope, integrand)


@theorem
def leg_bound_algebra():
    # x0^(3/2) (A(1) - A(x0)) = 2 x0 sqrt(1-x0) + (2/3)(1-x0)^(3/2) <= 2 + 2/3 <= 9 for 0 < x0 <= 1.
    x0 = unknown("x0")
    with given(x0 > 0, x0 <= 1):
        return show(2 * x0 * sqrt(1 - x0) + (2 / 3) * (1 - x0) * sqrt(1 - x0) <= 9)


@theorem
def leg_piece_constants():
    # The split at x = 1/2 gives (2 sqrt2/3) <= 1 from the left piece and 2^(5/2) sqrt2 = 8 from
    # the right piece; 1 + 8 = 9.
    return show(2 * sqrt(2) / 3 <= 1) and show(8 + 1 == 9)


@theorem
def two_legs_give_c3():
    # An excursion is one outward leg plus one inward leg; write T = sqrt(mt) S^(3/2), so the
    # per-leg bound "L_leg <= 9 / T" is "L_leg * T <= 9".  Two legs give L * T <= 18.
    L, T = [unknown(n) for n in ("L", "T")]
    with given(L >= 0, T > 0, L * T <= 9):
        return show(2 * L * T <= 18)


# ---------------------------------------------------------------------------
# r9.  The visit time floor (pi/4) M^(3/2) - C0, its rational form, and no Zeno.
# The exact value integral_0^1 sqrt(x/(1-x)) dx = pi/2 is the hand join J6; the program checks
# the rational lower bound 3/2 for the same area, obtained from the smooth integral after the
# substitution x = sin^2 theta (J6 as a hand step).
# ---------------------------------------------------------------------------


@theorem
def archimedes_pi_sqrt2():
    # pi/4 >= 3/4 (Archimedes) and (pi sqrt2/2) <= 5/2 (Archimedes, sqrt2 < 3/2).
    return show(pi >= 3) and show(pi * sqrt(2) / 2 <= 5 / 2)


_kepler_area = _calculus.integral(
    lambda t: 2 * _calculus.sine(t) ** 2, exact(0), pi / 2, pieces=8, order=12
)


@theorem
def kepler_area_is_at_least_three_halves():
    # integral_0^(pi/2) 2 sin^2 t dt >= 3/2, with chemlean's guaranteed error bound.  Substituting
    # x = sin^2 t (hand join J6), this is integral_0^1 sqrt(x/(1-x)) dx >= 3/2.
    return show(_kepler_area >= 3 / 2) and show(_kepler_area <= 2)


@theorem
def threshold_direction_one():
    # C0 = (pi/4) (2S)^(3/2). The exact floor (pi/4) M^(3/2) - C0 is >= 0 iff M >= 2S.
    M, S = [unknown(n) for n in ("M", "S")]
    with given(M > 0, S > 0, M >= 2 * S):
        return show(M**3 >= 8 * S**3)


@theorem
def threshold_direction_two():
    M, S = [unknown(n) for n in ("M", "S")]
    with given(M > 0, S > 0, M**3 >= 8 * S**3):
        return show(M >= 2 * S)


@theorem
def floor_increasing_in_M():
    # M -> (pi/4) M^(3/2) - C0 is increasing (the pi/4 is a positive factor).
    M1, M2 = [unknown(n) for n in ("M1", "M2")]
    with given(M1 > 0, M2 >= M1):
        return show(M2**3 >= M1**3)


@theorem
def two_legs_duration():
    # A visit lasts D = T_up + T_down, each >= c1 M^(3/2) - C0, so D >= 2 c1 M^(3/2) - 2 C0.
    c1, M, C0, Tup, Tdn = [unknown(n) for n in ("c1", "M", "C0", "Tup", "Tdn")]
    with given(c1 >= 0, M >= 0, Tup >= c1 * M - C0, Tdn >= c1 * M - C0):
        return show(Tup + Tdn >= 2 * c1 * M - 2 * C0)


@theorem
def nozeno_from_positive_floor():
    # If every inter-return interval d >= delta > 0 then the return times t_n = t_0 + sum d_k
    # satisfy t_n >= t_0 + n delta, so t_n -> infinity.  Shown for n = 1, 2, 3.
    t0, d1, d2, d3, delta = [unknown(n) for n in ("t0", "d1", "d2", "d3", "delta")]
    with given(delta > 0, d1 >= delta, d2 >= delta, d3 >= delta, t0 >= 0):
        t1 = t0 + d1
        t2 = t1 + d2
        t3 = t2 + d3
        return show(t1 >= t0 + delta) and show(t2 >= t0 + 2 * delta) and show(t3 >= t0 + 3 * delta)


# ---------------------------------------------------------------------------
# Assembly (joined by reading, J7).
# ---------------------------------------------------------------------------


@theorem
def drift_bound_uniform_in_B():
    """On every excursion of the itinerary, for every S >= S*, with B = max R in [S, infinity]:

       (i)   int_{t0}^{t1} R^(-3) dt <= c3 S^(-3/2),  c3 = 18/sqrt(mt);
       (ii)  |a(t) - a0| <= C_a S^(-3/2),  | |s|(t) - s0 | <= C_s S^(-3/2),
             | |h|(t) - h0 | <= C_h S^(-3/2);
       (iii) R'' in [-2 mt/R^2, -mt/(2 R^2)]  (note-41 units: -2/R^2 <= R'' <= -1/(2R^2)),

    with C_a, C_s, C_h and c3 free of the peak B (B = infinity allowed).  Rests on J1 to J5 and
    on the scalar lemmas above.
    """
    return (
        leg_antiderivative_slope()
        and leg_bound_algebra()
        and leg_piece_constants()
        and two_legs_give_c3()
        and spin_term_le_quarter()
        and tide_term_le_quarter()
        and radial_window()
        and radial_window_tight()
        and note41_window()
        and threshold_direction_one()
        and threshold_direction_two()
        and floor_increasing_in_M()
        and two_legs_duration()
    )


@theorem
def no_zeno():
    """Each visit lasts at least (pi/4) M^(3/2) - C0, C0 = (pi sqrt2/2) S^(3/2) (hand join J6),
    and at least the rational floor (3/4) M^(3/2) - (5/2) S^(3/2) (checked here from J6 and
    `archimedes_pi_sqrt2`).  So on an itinerary whose peaks grow the return times t_n are
    strictly increasing to infinity.  Rests on J6 and on the lemmas above.
    """
    return (
        archimedes_pi_sqrt2()
        and kepler_area_is_at_least_three_halves()
        and drift_bound_uniform_in_B()
        and nozeno_from_positive_floor()
    )
