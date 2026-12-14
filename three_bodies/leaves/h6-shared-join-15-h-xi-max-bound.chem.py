"""Scalar checks for the shared join h6-shared-join-15-h-xi-max-bound (see the .md beside it).

The join is the geometric lower bound on the pocket of the exterior chart of note 185 section 2:

    R >= const p^-2,        r = O(1),        hence xi = 1/(p^2 R) <= X = O(1),

with X independent of the window width d.  The consumer
[h4-k4-cnew-traverse-end-energy-tests] uses it only as a hypothesis: it is what makes the two
small-p conditions of the pullback free of d.

This program checks the finite exact algebra of the proof in the .md; it proves no estimate and no
limit.  In a planar symbolic model (q = (a, 0), u = (p1, p2), Y = (x, y), V = (v1, v2), R^2 = x^2 +
y^2, h = x v2 - y v1) it checks

  * the conic identity      |A|^2 = 1 + 2 B |h|^2 / K^2,
  * the radial identity     1/R = K (1 + A.N) / |h|^2,
  * B < 0 gives |A|^2 < 1;

and it checks the scalar chain

  * the linear tide term cancels (alpha (-beta) + beta alpha = 0) and the quadrupole coefficient is
    alpha beta, so the weighted tide is O(r^2/R^3);
  * the angular factor |3 c^2 - 1| <= 4;
  * a bound r <= Cr and |u| <= Cu on the inner pair gives |s| <= Cr Cu;
  * the inner ellipse s^2 = a (1 - e^2) <= a, and eps <= -1/4 gives a = -1/(2 eps) <= 2;
  * L = s + rho h and the speed bound R >= (rho sqrt(K)/p - Cs)/(rho Cv);
  * the upper band -B <= b1 p^2 caps -rho B;
  * sqrt(K)/p - C with sqrt(K)/p >= 2 C gives H >= sqrt(K)/(2 p) and H^2 >= K/(4 p^2);
  * R >= H^2/(2 K) and H^2 >= K/(4 p^2) give R >= 1/(8 p^2) and xi <= 8.

The two identities are checked in the plane, which is a faithful scalar model of the general
vector identities: the .md expands them once in any dimension.  The convexity of x -> 1/|x|, the
second-order Taylor remainder for the tide, the Kepler relations a = -1/(2 eps) and
s^2 = a (1 - e^2), and all limits are the hand proof; chemlean cannot check them.  There is no
named sorry and no float run.
"""

from chemlean import *

# ---------------------------------------------------------------- the two exact outer identities


@theorem
def the_conic_identity_in_the_plane():
    """In the plane, with h = x v2 - y v1, R^2 = x^2 + y^2 and A = V x h/K - N, N = Y/R, the
    outer eccentricity obeys |A|^2 = 1 + 2 B |h|^2/K^2 with B = |V|^2/2 - K/R.  This is the exact
    conic identity of the Kepler problem; no dynamics is used."""
    x, y, R, v1, v2, K, h = (unknown(n) for n in ("x", "y", "R", "v1", "v2", "K", "h"))
    ex = [x == 3, y == 4, R == 5, v1 == 0, v2 == 1, K == 1, h == 3]
    with given(K > 0, R > 0, x**2 + y**2 == R**2, h == x * v2 - y * v1, example=ex):
        A2 = (v2 * h / K - x / R) ** 2 + (-v1 * h / K - y / R) ** 2
        B = (v1**2 + v2**2) / 2 - K / R
        return show(1 + 2 * B * h**2 / K**2 == A2)


@theorem
def the_radial_identity_in_the_plane():
    """In the same planar model, 1/R = K (1 + A.N)/|h|^2 with N = Y/R.  This is the second exact
    conic identity; the consumer reads 1/R and B from it.  It needs h != 0."""
    x, y, R, v1, v2, K, h = (unknown(n) for n in ("x", "y", "R", "v1", "v2", "K", "h"))
    ex = [x == 3, y == 4, R == 5, v1 == 0, v2 == 1, K == 1, h == 3]
    with given(K > 0, R > 0, x**2 + y**2 == R**2, h == x * v2 - y * v1, h != 0, example=ex):
        AN = (v2 * h / K - x / R) * (x / R) + (-v1 * h / K - y / R) * (y / R)
        return show(K * (1 + AN) / h**2 == 1 / R)


@theorem
def a_negative_outer_energy_puts_the_eccentricity_below_one():
    """From |A|^2 = 1 + 2 B H^2/K^2 and B < 0, H > 0, K > 0, the outer eccentricity obeys
    |A|^2 < 1.  This is what turns B < 0 (the pocket band) into 1 + A.N <= 1 + |A| <= 2."""
    B, H, K, A2 = (unknown(n) for n in ("B", "H", "K", "A2"))
    ex = [B == -1, H == 1, K == 2, exact("1/2") == A2]
    with given(K > 0, H > 0, example=ex):  # noqa: SIM117
        with given(B < 0, A2 == 1 + 2 * B * H**2 / K**2, example=ex):
            return show(A2 < 1)


# ---------------------------------------------------------------- the tide is O(r^2/R^3)


@theorem
def the_weighted_linear_tide_term_cancels():
    """Expanding alpha/|Y+beta q| + beta/|Y-alpha q| to first order in q/R, the coefficient of the
    linear term is alpha (-beta) + beta (alpha) = 0.  This cancellation is why the tide starts at
    the quadrupole, O(r^2/R^3), not at the dipole O(r/R^2)."""
    a, b = unknown("alpha"), unknown("beta")
    ex = [a == exact("1/2"), b == exact("1/2")]
    with given(a > 0, b > 0, a + b == 1, example=ex):
        return show(a * (-b) + b * a == 0)


@theorem
def the_quadrupole_coefficient_is_alpha_beta():
    """The second-order coefficient of the weighted sum is alpha beta^2 + beta alpha^2 = alpha beta
    by alpha + beta = 1.  This is the fixed coefficient of O(r^2/R^3)."""
    a, b = unknown("alpha"), unknown("beta")
    ex = [a == exact("1/2"), b == exact("1/2")]
    with given(a > 0, b > 0, a + b == 1, example=ex):
        return show(a * b**2 + b * a**2 == a * b)


@theorem
def the_quadrupole_angle_factor_is_at_most_four():
    """For a unit direction c, the angular factor (3 c^2 - 1)/2 of the quadrupole is at most 2 in
    modulus: |3 c^2 - 1| <= 4.  Hence |tide| <= 2 alpha beta r^2/R^3 times lambda, a fixed
    multiple of r^2/R^3."""
    c = unknown("c")
    ex = [c == 0]
    with given(c >= -1, c <= 1, example=ex):
        return show(3 * c**2 - 1 <= 4) and show(-(3 * c**2 - 1) <= 4)


# ---------------------------------------------------------------- the inner pair and the spin


@theorem
def the_inner_spin_is_bounded_by_the_radius_and_the_speed():
    """s = q x u, so |s| <= r |u|.  With r <= Cr and |u| <= Cu on the safe prefix, |s| <= Cr Cu is
    a fixed bound.  This is the only use of the radius bound Cr in the angular-momentum step."""
    r, u, s, Cr, Cu = (unknown(n) for n in ("r", "u", "s", "Cr", "Cu"))
    ex = [r == 1, u == 1, s == 1, Cr == 2, Cu == 2]
    with given(r >= 0, u >= 0, s >= 0, Cr >= 0, Cu >= 0, example=ex):  # noqa: SIM117
        with given(r <= Cr, u <= Cu, s <= r * u, example=ex):
            return show(s <= Cr * Cu)


@theorem
def the_inner_spin_is_at_most_the_semimajor_axis():
    """For the inner Kepler ellipse s^2 = a (1 - e^2) with 0 <= e <= 1, so s^2 <= a.  With
    a <= 2 this gives s^2 <= 2 and |s| <= sqrt(2), a fixed number."""
    a, e2, s2 = (unknown(n) for n in ("a", "e2", "s2"))
    ex = [a == 1, e2 == 0, s2 == 1]
    with given(a >= 0, e2 >= 0, e2 <= 1, example=ex):  # noqa: SIM117
        with given(s2 == a * (1 - e2), a <= 2, example=ex):
            return show(s2 <= 2)


@theorem
def a_small_inner_energy_caps_the_semimajor_axis():
    """With eps = |u|^2/2 - 1/r < 0 and a = -1/(2 eps) (the Kepler semimajor axis), eps <= -1/4
    gives a <= 2.  The .md proves eps <= -1/2 + O(p^2) from the energy, the band and the tide."""
    eps, a = unknown("eps"), unknown("a")
    ex = [eps == -1, a == exact("1/2")]
    with given(a > 0, example=ex):  # noqa: SIM117
        with given(eps < 0, 2 * a * eps == -1, eps <= -1 / 4, example=ex):
            return show(a <= 2)


# ---------------------------------------------------------------- the two radius steps


@theorem
def the_crude_radius_from_angular_momentum():
    """L = s + rho h with |L| = rho sqrt(K)/p, |s| <= Cs and |h| = |Y x V| <= R Cv.  Then
    rho sqrt(K)/p <= Cs + rho R Cv, so R >= (rho sqrt(K)/p - Cs)/(rho Cv): a fixed constant over
    p.  This is note 185 section 2's starting point R >= const/p."""
    rho, q, p, s, h, R, Cs, Cv = (unknown(n) for n in ("rho", "q", "p", "s", "h", "R", "Cs", "Cv"))
    ex = [rho == 1, q == 1, p == 1, s == 1, h == 2, R == 10, Cs == 1, Cv == 1]
    with given(rho > 0, q > 0, p > 0, s >= 0, h >= 0, R > 0, Cs >= 0, Cv > 0, example=ex):  # noqa: SIM117
        with given(s <= Cs, h <= R * Cv, rho * q / p <= s + rho * h, example=ex):
            return show((rho * q / p - Cs) / (rho * Cv) <= R)


@theorem
def the_upper_band_caps_minus_rho_B():
    """The pocket band 0 < -B <= b1 p^2 gives -rho B <= rho b1 p^2 = O(p^2).  The lower end of the
    band is not used; only B < 0 and an upper bound on -B/p^2 enter."""
    B, p, b1, rho = (unknown(n) for n in ("B", "p", "b1", "rho"))
    ex = [B == -1, p == 1, b1 == 2, rho == 1]
    with given(p > 0, b1 > 0, rho > 0, example=ex):  # noqa: SIM117
        with given(-B > 0, b1 * p**2 >= -B, example=ex):
            return show(-rho * B <= rho * b1 * p**2)


@theorem
def a_lower_bound_on_the_outer_angular_momentum():
    """|L| <= |s| + rho |h| and |L| = rho sqrt(K)/p, |s| <= Cs give H = |h| >= sqrt(K)/p - C
    with C = Cs/rho.  If sqrt(K)/p >= 2 C, then H >= sqrt(K)/(2 p) and H^2 >= K/(4 p^2)."""
    q, K, C, p, H = (unknown(n) for n in ("q", "K", "C", "p", "H"))
    ex = [q == 2, K == 4, C == 1, p == 1, H == 3]
    with given(q > 0, K > 0, q**2 == K, C > 0, p > 0, H > 0, example=ex):  # noqa: SIM117
        with given(q / p - C <= H, q / p >= 2 * C, example=ex):
            return show(q / (2 * p) <= H) and show(K / (4 * p**2) <= H**2)


@theorem
def the_radius_floor_and_the_xi_cap():
    """R >= H^2/(2 K) follows from 1/R = K(1 + A.N)/H^2 and 1 + A.N <= 2 (that is, |A| < 1).  With
    H^2 >= K/(4 p^2) this gives R >= 1/(8 p^2), and then xi = 1/(p^2 R) <= 8.  The number 8 is a
    convenient fixed choice; only its existence and its independence of d matter."""
    K, p, H, R, xi = (unknown(n) for n in ("K", "p", "H", "R", "xi"))
    ex = [K == 4, p == 1, H == 2, R == 10, xi == exact("1/10")]
    with given(K > 0, p > 0, H > 0, R > 0, xi * p**2 * R == 1, example=ex):  # noqa: SIM117
        with given(R >= H**2 / (2 * K), K / (4 * p**2) <= H**2, example=ex):
            return show(1 / (8 * p**2) <= R) and show(xi <= 8)


@theorem
def the_xi_cap_is_free_of_the_window():
    """The three constants used above are Cs/rho, the factor 2 in 1 + A.N <= 2, and 8; none contains
    d.  The claim recorded here is the exact arithmetic: R >= H^2/(2K) with H^2 >= K/(4 p^2) forces
    p^2 R >= 1/8 independently of any parameter other than p, so a bound fixed in d."""
    p, R = unknown("p"), unknown("R")
    ex = [p == 1, exact("1/8") == R]
    with given(p > 0, R > 0, example=ex):  # noqa: SIM117
        with given(1 / (8 * p**2) <= R, example=ex):
            return show(p**2 * R >= 1 / 8)
