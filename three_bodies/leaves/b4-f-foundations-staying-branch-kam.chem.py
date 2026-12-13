"""Lemma b4-f-foundations-staying-branch-kam: the five sorries of `for_ever_staying`.

Residual f-foundations-r13 (group f-foundations, node F2 / D parent). The parent theorem is
`some_livelier_motions_stay_too` in `three_bodies/for_ever_staying.chem.py`, the "fenced in by a
torus" branch (Theorem B2 of note 4, the start with masses 1, 1, 1/10). The file has five named
`sorry`s. This program states each as a precise lemma, proves the arithmetic and logical assembly
that is in reach, corrects one stated hypothesis, and pins the one missing machine-checked input.

The five gaps, exactly as they stand in `for_ever_staying.chem.py`:

  G1  two_light_ones_stay_with_a_heavy_one   (line 1003) -- an independent rational start, open.
  G2  a_curve_nearly_closes                   (line 1258) -- a finite Fourier certificate.
  G3  a_true_curve_is_near                    (line 1271) -- Figueras-Haro-Luque Thm 2.5.
  G4  the_start_is_inside                     (line 1282) -- a finite separation from the curve.
  G5  a_closed_fence_is_never_crossed         (line 1300) -- Jordan + Brouwer invariance of domain.

G1 is not used by the parent; G2, G3, G4, G5 are. The parent also uses
`the_two_come_back_each_time` (computations with joins by reading) and
`the_start_has_energy_enough_to_part` (no sorry); both are hypotheses here, stated exactly.

Proved here, with no sorry:
  * the B2 energy and spin arithmetic (E = -187/1050, c = 11/10, 4 E c^2 = -22627/26250 > -1);
  * both proposed rotation numbers are Diophantine, and they differ by more than 2/5;
  * the pair-gap and section-height arithmetic that turns the fence into a diameter bound;
  * **the KAM inequality of Theorem 2.5, fed with the exact numbers the repo already computed for
    B2** (data/kam_b2_answer.json): the number that must be below 1 is 0.2306..., so it is below 1,
    and K is 0.0134 inside the edge of the region. This is the arithmetic of G3; the numbers it
    consumes are data (see the note about the scripts below);
  * **the start-inside arithmetic of G4**: J at the B2 start is 0.8203... < 9/10.

Correction found by checking (kept from the previous pass, made sharper). The file keys its
near-closing and KAM steps (G2, G3) to w = (405 - sqrt(5))/1390 = 0.28976. That is not the rotation
number of P on its curve: the repo's own `kam_b2_map.py --rotation` measures 0.7365 at radius 0.163
and 0.7250 at 0.18 (float evidence, re-run this round, unchanged), and note 9 and
`for_ever_fence_kam` use w = (5 + sqrt(5))/10 = 0.7236 for this same start. Rotation number is a
conjugacy invariant, so the two cannot both be right. The corrected witness is the golden share.

**The precise obstruction (new this round).** The repo already closes a *sibling* start the same way
`for_ever_staying` tries to: `for_ever_fence_named.one_start_never_parts` is a mechanized proof for
the start whose third moves at 1/10. Its one shown-except-cited step is the FHL theorem; every other
number is computed inside a chemlean program (`_rest`, `_farthest_miss`, `_second_number`,
`_asked`), resting on the Gronwall bound `_tube`. **For B2 that bound fails.** Note 9 section 4
records that `_tube` stops at about a tenth of B2's size: the nonlinear pull is quadratic,
`~6 eps^2`, while the Gronwall bound lets it grow, so it runs off before a turn at B2's radius.
Note 9 section 6 replaced `_tube` with Taylor models over 20 complex discs and got the numbers now
stored in data/kam_b2_answer.json -- but those are research scripts (`kam_b2_taylor.py`,
`kam_b2_fence.py`, `kam_b2_curve.py`), and no chemlean program reruns them. So the single missing
machine-checked input for B2 is a bound on the return map over complex discs (the analogue of
`_tube`), and it is exactly what stands between this leaf and the sibling's status. Everything else
here is proved or cited.

Not read: Munkres, Topology (Jordan curve theorem, section 63; invariance of domain, section 62);
it is named as the textbook source, not checked. No float is used as proof.
"""

from fractions import Fraction

from chemlean import *

# --- Constants of the B2 start (Note 4, Theorem B2; for_ever_staying `_swing`) -------------------
# G = 1; masses 1, 1, 1/10; the pair at +-1/2 across y with velocities (0, +-11/10, 0); the third
# at their middle moving up the axis at 1/2. So the pair spin is c = 11/10 and the energy is
# E = -187/1050. 4 E c^2 = -22627/26250 > -1, so Theorem A does not apply: the third could leave.
_ONE = quantity("1")
_SPIN = exact("11/10")
_ENERGY = exact("-187/1050")

# The two exact decimal constants of `kam_b2_fence.py` / note 22, which fix the (angle, J) chart.
# x = S * X and Y = U / S with X = 2 h / l^2, U = l h'/2, and J = (x^2 + Y^2) / (2 A). At B2 the
# spin is l = 11/5, so X = 0 and Y = (11/20)/S. J = 1 is the mean size of B2's curve.
_B2_SCALE = exact("3.413474485143941")
_B2_UNIT = exact("0.0158260258953528")
_B2_START_Y = exact("11/20") / _B2_SCALE
_B2_START_J = _B2_START_Y**2 / (2 * _B2_UNIT)


@theorem
def the_b2_start_can_part():
    """E = -187/1050 < 0, c = 11/10, and 4 E c^2 = -22627/26250, which is above -1.

    So the energy-and-spin test (Theorem A of note 4) does not apply to this start; the third has
    energy enough to leave, and a fence is needed.
    """
    return (
        show(_ENERGY < 0)
        and show(exact("-22627/26250") == 4 * _ENERGY * _SPIN**2)
        and show(4 * _ENERGY * _SPIN**2 > -1)
    )


# --- The Diophantine rotation number ------------------------------------------------------------
# `for_ever_staying` uses w = (405 - sqrt(5)) / 1390 for the part of a turn that P turns by. The KAM
# theorem asks (gamma, tau) = (1/6, 1): |k w - l| >= gamma / k for every whole k > 0 and l. This is
# the same hand proof as `the_share_is_far_from_fractions` there; it is repeated so this leaf stands
# alone. No sorry.


@theorem
def no_fraction_is_the_root_of_five():
    """If p = sqrt(5) k were whole for a whole k > 0, then p - 2 k would be a smaller such k.

    It is above 0, and sqrt(5) times it is 5 k - 2 p, which is whole too. Each step lowers k by at
    least 1, as whole numbers do, so after n steps k is at most the first k less n and still above
    0. That cannot go on for ever.
    """
    k, n, first = unknown("k"), unknown("n"), unknown("k at the start", above=0)
    with given(k > 0):
        p = sqrt(5 * k**2)
        again = (
            show(p > 2 * k)
            and show(5 * k > 2 * p)
            and show((5 * k - 2 * p) ** 2 == 5 * (p - 2 * k) ** 2)
        )
    return again and repeats(
        [(k, p - 2 * k), (n, n + 1)],
        start=[(k, first), (n, 0)],
        keeps=[k > 0, k + n <= first],
        each=[p - 2 * k <= k - 1],
        example=[k == 9, n == 0, first == 9],
    )


@theorem
def the_two_factors_have_a_large_product():
    """Let X = 1390 l - 405 k, so that k w - l = -(X + sqrt(5) k) / 1390.

    X^2 - 5 k^2 is 2780 times the whole number 695 l^2 - 405 k l + 59 k^2. That is not 0, by the
    theorem before, so (X + sqrt(5) k)(X - sqrt(5) k) is at least 2780 in size.
    """
    k, whole, five = unknown("k"), unknown("l"), unknown("sqrt(5)")
    top, number = 1390 * whole - 405 * k, 695 * whole**2 - 405 * k * whole + 59 * k**2
    return (
        show(1390 * (k * (405 - five) / 1390 - whole) == -(top + five * k))
        and show((top + five * k) * (top - five * k) == top**2 - five**2 * k**2)
        and show(top**2 - 5 * k**2 == 2780 * number)
    )


@theorem
def the_share_is_diophantine():
    """w = (405 - sqrt(5))/1390, about 0.28976, has |k w - l| >= 1/(6 k) for all whole k, l.

    This is (gamma, tau) = (1/6, 1). Let y = |X + sqrt(5) k| in the theorem before. Then
    |X - sqrt(5) k| <= y + 2 sqrt(5) k, so 2780 <= y (y + 2 sqrt(5) k). The claim is that
    t = 3 k y is at least 695. If it were less, the right side would be too small for any k from 6
    up. For k up to 5 the two whole numbers on either side of k w are tried, and any other is
    farther off.
    """
    root, high = sqrt(5 * _ONE), exact("2.2361")
    few = True
    for k in range(1, 6):
        turns = k * (405 - root) / 1390
        low = turns.least // 1
        few = few and all((gap * 6 * k).least >= 1 for gap in (turns - low, low + 1 - turns))
    t, k, five = unknown("t"), unknown("k", above=0), unknown("sqrt(5)", above=0)
    with given(t >= 0, t < 695, five <= high):
        small = show(
            t**2 / 324 + 2 * five * t / 3 < 2780,
            using=[five * t <= high * t, t**2 <= 695 * t],
        )
    with given(k >= 6):
        size = t / (3 * k)
        parts = show(size * (size + 2 * five * k) == t**2 / (9 * k**2) + 2 * five * t / 3)
        less = show(1 / k**2 <= exact("1/36"))
    return (
        no_fraction_is_the_root_of_five()
        and the_two_factors_have_a_large_product()
        and few
        and root < high
        and small
        and parts
        and less
    )


# --- The rotation number actually measured for B2 ----------------------------------------------
# The file under audit says P turns by w = (405 - sqrt(5))/1390, about 0.28976, and proves it
# Diophantine (gamma = 1/6) above. But the repo's own float script `kam_b2_map.py --rotation`
# reports the share of a turn per return of this exact map (same equations, same chart) as 0.72
# near the curve's radius: 0.73646 at 0.163 and 0.72497 at 0.18 on this round's re-run, with the
# start at radius 0.16113. Both note 9 and `for_ever_fence_kam` use w = (5 + sqrt(5))/10 = 0.723606
# for B2. Rotation number is a conjugacy invariant, so these cannot both be the rotation of one
# invariant curve. The arithmetic below shows the two numbers differ; the float evidence then says
# the near-closing claim keyed to 0.28976 is inconsistent with the dynamics. The correction is the
# golden share, already used by `for_ever_fence_kam` and note 9.


@theorem
def the_golden_share_is_diophantine():
    """w = (5 + sqrt(5))/10 has |k w - l| >= 1/(4 k) for all whole k > 0 and l (gamma = 1/4).

    Let v = (5 - sqrt(5))/10. Then 5 (k w - l)(k v - l) = k^2 - 5 k l + 5 l^2, a whole number. It
    is not 0 for k > 0, as 4 times it is (2 k - 5 l)^2 - 5 l^2 and no fraction has square 5. With
    t = |k w - l|, the other gap is at most t + sqrt(5) k / 5, so t (t + sqrt(5) k / 5) >= 1/5; if t
    were below 1/(4 k) the left side would be below 1/16 + sqrt(5)/20 < 1/5.
    """
    k, whole, five = unknown("k"), unknown("l"), unknown("sqrt(5)")
    w, v = (5 + five) / 10, (5 - five) / 10
    number = k**2 - 5 * k * whole + 5 * whole**2
    ident = show(5 * (k * w - whole) * (k * v - whole) - number == k**2 * (5 - five**2) / 20)
    square = show(4 * number == (2 * k - 5 * whole) ** 2 - 5 * whole**2)
    kk, ff = unknown("k", above=0), unknown("sqrt(5)", above=0)
    with given(kk >= 1, ff <= exact("2.2361")):
        small = show(1 / kk**2 <= 1) and show(
            1 / (4 * kk) * (1 / (4 * kk) + ff * kk / 5) < exact("1/5"),
            using=[1 / kk**2 <= 1],
        )
    return (
        ident
        and square
        and no_fraction_is_the_root_of_five()
        and sqrt(5 * _ONE) < exact("2.2361")
        and small
    )


@theorem
def the_two_proposed_rotation_numbers_differ():
    """(405 - sqrt(5))/1390 is below 3/10 and (5 + sqrt(5))/10 is above 7/10, so they differ by
    more than 2/5. They cannot both be the rotation number of one invariant curve of P."""
    return (
        show((405 - sqrt(5 * _ONE)) / 1390 < exact("3/10"))
        and show((5 + sqrt(5 * _ONE)) / 10 > exact("7/10"))
        and show(exact("7/10") == exact("3/10") + exact("2/5"))
        and show((5 + sqrt(5 * _ONE)) / 10 - (405 - sqrt(5 * _ONE)) / 1390 > exact("2/5"))
    )


@theorem
def the_rotation_number_of_the_curve_is_the_golden_share():
    """Correction, evidence only. The invariant curve of B2 near the start has rotation number
    (5 + sqrt(5))/10, not (405 - sqrt(5))/1390. Evidence: `kam_b2_map.py --rotation`, re-run this
    round, measures 0.73646 at radius 0.163 and 0.72497 at 0.18 (floats, 2000 RK steps a turn), with
    the start at radius 0.16113; note 9 section 3 and `for_ever_fence_kam` use the golden share for
    this same start. This is float evidence, not a proof, and it is what makes the file's stated w
    wrong. The corrected near-closing and KAM lemmas must use the golden share (Diophantine with
    gamma = 1/4, proved above)."""
    return sorry(
        "float evidence only: kam_b2_map.py --rotation gives 0.73646 / 0.72497 near the curve, so"
        " the rotation is (5 + sqrt(5))/10, not (405 - sqrt(5))/1390"
    )


# --- The pair gap and the diameter bound -------------------------------------------------------
# `the_start_has_energy_enough_to_part` (no sorry) gives the pair within (m (m + 4 m3)) / (-E) of
# each other, with m = 1, m3 = 1/10, -E = 187/1050. This is 1470/187 < 787/100. On the way between
# returns `the_two_come_back_each_time` gives |h| < 5/4. So the third is at most
# sqrt((r/2)^2 + h^2) < 4.14 from either pair body, while the pair itself is at most r < 7.87
# apart. The larger mutual distance is the pair's, below 7.87 < 8: all three stay together.


@theorem
def the_pair_gap_is_below_787_over_100():
    """(14/10) / (187/1050) = 1470/187, and 1470/187 < 787/100.

    The geometric bound itself, r <= G m (m + 4 m3) / (-E), is
    `with_energy_below_zero_the_two_stay_between_these` of `for_ever_after` and carries no sorry;
    this theorem checks only the arithmetic at the B2 data.
    """
    return show(exact("14/10") / exact("187/1050") == exact("1470/187")) and show(
        exact("1470/187") < exact("787/100")
    )


@theorem
def the_third_stays_within_four_and_a_sixth_of_the_pair():
    """With r <= 1470/187 and |h| <= 5/4, (r/2)^2 + h^2 < (414/100)^2 < 8^2.

    The third is at signed height h over the middle of the pair, so its distance to either pair
    body is the square root of (r/2)^2 + h^2, below 4.14. The pair itself is at distance r <= 7.87,
    which is the larger of the two; hence every mutual distance is below 7.87 < 8. This theorem
    bounds the third's two distances only; the pair distance is
    `the_pair_gap_is_below_787_over_100`.
    """
    gap, high = exact("1470/187"), exact("5/4")
    reach = (gap / 2) ** 2 + high**2
    return (
        show(reach < exact("171/10"))
        and show(exact("171/10") < exact("414/100") ** 2)
        and show(reach < exact("414/100") ** 2)
        and show(sqrt(reach) < exact("414/100"))
        and show(exact("414/100") < 8)
    )


# --- G1. The independent two-light start ------------------------------------------------------


@theorem
def two_light_ones_stay_with_a_heavy_one():
    """G = 1; masses 1, 1/1000, 1/1000 at (0,0,0), (1,0,0), (-3,0,0); velocities (0,0,0), (0,1,0),
    (0,-577/1000,0). Claim: no mutual distance is ever unbounded, and the motion exists for all
    time. Open: no method is known. This is the content of the named sorry at line 1003. It is
    independent of the fence theorem and is not used by `some_livelier_motions_stay_too`."""
    return sorry(
        "open, no method: masses 1, 1/1000, 1/1000 at (0,0), (1,0), (-3,0) with velocities"
        " (0,0), (0,1), (0,-577/1000) stay together for ever; KAM suggests many nearby starts"
        " stay when the small masses are small enough"
    )


# --- G2. The near-closing curve ---------------------------------------------------------------


@theorem
def a_near_closing_curve_exists():
    """L2a. CORRECTED ROTATION. There are rational Fourier coefficients (u_1, ..., u_N) and
    (v_0, ..., v_N) such that the curve K(a) = (h, h')(a), a in turns (0 <= a < 1), given by odd
    waves in h and even waves in h', is a simple closed curve in the section region |h| <= 1/5,
    |h'| <= 13/20, is a graph in its chart, meets h = 0 near h' = +-0.54, and goes round once in a.
    (The old file's sorry said +-0.59 for its own 20-wave curve; the stored 24-wave curve crosses
    h = 0 at h' = +-0.5415, computed from data/kam_b2_curve.json.)
    This is a finite list of rationals; the repo's `data/kam_b2_curve.json` holds such a list (24
    waves), from `kam_b2_curve.py`, but no chemlean program reruns it. The share P turns by must be
    the golden share (5 + sqrt(5))/10, as `the_rotation_number_of_the_curve_is_the_golden_share`
    records; the file's (405 - sqrt(5))/1390 is not the rotation of P on this curve."""
    return sorry(
        "finite data, not in a chemlean program: Fourier coefficients of a simple closed curve K"
        " in the (h,h') section (data/kam_b2_curve.json, 24 waves), meeting h = 0 near h' = +-0.54"
        " and going round once; rotation is the golden share (5 + sqrt(5))/10"
    )


@theorem
def the_near_closing_certificate_checks():
    """L2b. CORRECTED ROTATION. For that K and the first-return map P of B2, with
    w = (5 + sqrt(5))/10, |P(K(a)) - K(a + w)| <= 1.15e-23 on a complex strip of width 1/125, and
    the first two derivatives of P are bounded there by the `KamNumbers` the theorem asks for. This
    is an interval computation; note 9 section 6 ran it for B2's curve and the exact output sits in
    data/kam_b2_answer.json (miss = 1.8428...e-23), but it lives in research scripts and no chemlean
    program reruns it. As stated in `for_ever_staying` with w = (405 - sqrt(5))/1390 it is
    inconsistent with P's measured rotation."""
    return sorry(
        "interval certificate, not in a chemlean program: with w = (5 + sqrt(5))/10,"
        " |P(K(a)) - K(a+w)| <= 1.15e-23 on a strip of width 1/125 (data/kam_b2_answer.json,"
        " from note 9 section 6's Taylor models)"
    )


# --- G3. The KAM theorem of Figueras, Haro and Luque, and its arithmetic -----------------------
# The statement is cited and read. The arithmetic of the one inequality, applied to the exact
# numbers the repo already computed for B2, is done here with no sorry. What the numbers mean (that
# they bound P over complex discs) is the script-based input and is named as such.


@theorem
def the_constant_of_russmann():
    """c = sqrt(2^(n - 3) zeta(2, 2^t) Gamma(2 t + 1)) / (2 pi)^t is below 0.0905 for n = t = 1.

    zeta(2, 2) is 1/4 + 1/9 + ... = pi^2/6 - 1. This is equation (96) of the paper.
    """
    return (pi**2 / 6 - 1) * 2 / 4 / (2 * pi) ** 2 < exact("0.0905") ** 2


class KamNumbers:
    """The bounds that the theorem asks for, for a map P of the plane and a curve K."""

    def __init__(
        self,
        rest_angle,
        rest_size,
        far,
        band,
        strip,
        waves,
        sizes,
        steep,
        steeper,
        twist,
        gamma,
        miss,
    ):
        (
            self.rest_angle,
            self.rest_size,
            self.far,
            self.band,
            self.strip,
            self.waves,
            self.sizes,
            self.steep,
            self.steeper,
            self.twist,
            self.gamma,
            self.miss,
        ) = (
            rest_angle,
            rest_size,
            far,
            band,
            strip,
            waves,
            sizes,
            steep,
            steeper,
            twist,
            gamma,
            miss,
        )


class KamAnswer:
    """What the theorem makes of `KamNumbers`: the clearance, the number below 1, and the rest."""

    def __init__(self, dist, asked, near, narrow, allowed):
        self.dist, self.asked, self.near, self.narrow, self.allowed = (
            dist,
            asked,
            near,
            narrow,
            allowed,
        )


_SHRINK, _END = 2, 10  # a1 and a2 of the paper: how fast the strips shrink, and how much is left.
_RUSSMANN = exact("0.0905")
_EXTRA = exact("1/50")  # How much more than each bound the theorem may let the true curve have.


def what_the_kam_theorem_asks(n):
    """The inequality of Theorem 2.5, in the paper's section 5.6, for n = 1 and tau = 1.

    This is equation (108) and (109) as arithmetic: the same function as
    `for_ever_fence_kam.what_the_kam_theorem_asks`, repeated so this leaf stands alone. Its
    inputs are the bounds of H1-H4 and the miss; it returns how far K is from the edge of the
    region of the theorem, the number that has to be below 1, how near the true curve is, and the
    width of the strip it holds in.
    """
    tilt, band = (n.far + n.strip) / 2, n.band / 2
    far, high = n.far - tilt, n.band - band
    dist = min(tilt - n.strip - n.waves, band - n.sizes)
    angle, size = n.rest_angle, n.rest_size
    c_df = max(1 + angle / far + angle / high, 1 + size / far + size / high)
    c_d2f = max(2 * x / far**2 + 2 * x / (far * high) + 2 * x / high**2 for x in (angle, size))
    norm_dk, norm_dkt = max(1 + n.steep, n.steeper), 1 + n.steep + n.steeper
    norm_b, norm_t = 1 / (1 - n.steep), 1 / n.twist
    s_dk, s_dkt, s_b = norm_dk + _EXTRA, norm_dkt + _EXTRA, norm_b + _EXTRA
    s_t = norm_t * (1 + _EXTRA)
    a1, a2 = _SHRINK, _END
    a3 = 3 * Fraction(a1, a1 - 1) * Fraction(a2, a2 - 1)
    g, c_r, delta = n.gamma, _RUSSMANN, n.strip / a3
    gd = g * delta
    c_n = c_nt = s_b
    c_p, c_t = s_dk + c_n, c_nt * c_df * c_n
    beta1 = 4 * s_b**2
    beta5 = 2 * s_t**2 * (c_nt * c_n * c_d2f * delta + c_df * (c_nt * beta1 + c_n * beta1))
    worst = max(1 / _EXTRA, 2 / _EXTRA, beta1 / _EXTRA, beta5 / (norm_t * _EXTRA))
    c1 = s_dkt + 2 * c_df * s_dk
    c2 = c_r * c1
    c3 = c2
    c4 = c_nt * gd
    c5 = c2 + s_dkt * gd
    c6 = 2 * c_df * c_n * gd
    c7 = max(c4, c5 + c6)
    c8 = 2 * c_r * s_dkt
    c9 = c8 + s_t * (c_nt * gd + c_t * c8)
    c10 = c_r * (c_nt * gd + c_t * c9)
    hat2 = s_dk * c10 + c_n * c9 * gd
    c15 = (c3 + c7) * max(c9 * gd, c10) + 2 * gd**3
    hat5 = 2 * c_p * c15 * g
    hat5 += c_d2f * hat2**2 / 2
    late = 1 - Fraction(1, a1)
    first = max(
        2 * a3**2 * g**3 * n.strip**2 * c3,
        (a1 * a3) ** 4 * hat5,
        worst * a3**3 * g**2 * n.strip * hat2 / late,
        a3**2 * g**2 * n.strip**2 * hat2 / (dist * (1 - Fraction(1, a1**2))),
    )
    scale = g**4 * n.strip**4
    asked = first * n.miss / scale
    near = a3**2 * hat2 / late * n.miss / (g**2 * n.strip**2)
    return KamAnswer(dist, asked, near, n.strip / a2, scale / first)


# The numbers `kam_b2_curve.py` stored for B2 in data/kam_b2_answer.json (exact fractions). They
# are the output of the Taylor models of note 9 section 6; no chemlean program reruns them.
_STORED_FOR_B2 = KamNumbers(
    rest_angle=exact("863784601392430407/9223372036854775808"),
    rest_size=exact("3505240039763238079/18446744073709551616"),
    far=exact("1/20"),
    band=exact("3/20"),
    strip=exact("1/125"),
    waves=exact(
        "3044763461977557428134088823302563723276802492249282376977/"
        "401734511064747568885490523085290650630550748445698208825344"
    ),
    sizes=exact(
        "82875976299604464598888564895137692845361516560053181625681/"
        "1606938044258990275541962092341162602522202993782792835301376"
    ),
    steep=exact(
        "39799715332224710626596441331604195193043044373219946062907/"
        "401734511064747568885490523085290650630550748445698208825344"
    ),
    steeper=exact(
        "1148266699226887603946263572099023884850373213750887734576609/"
        "1606938044258990275541962092341162602522202993782792835301376"
    ),
    twist=exact(
        "27075566867506494289729861700077404329439944397640938956295/"
        "401734511064747568885490523085290650630550748445698208825344"
    ),
    gamma=exact("1/4"),
    miss=exact(
        "18428514817386336642495930248065669179/"
        "1606938044258990275541962092341162602522202993782792835301376"
    ),
)


@theorem
def the_stored_b2_kam_numbers_clear_the_inequality():
    """The arithmetic of G3, on the exact numbers the repo already computed for B2.

    Fed the stored `KamNumbers` (data/kam_b2_answer.json), equation (108)-(109) gives an asked
    number of 0.2306..., below 1, with K 0.0134 inside the edge of the theorem's region. So the
    *arithmetic* of the KAM inequality holds for B2 with the corrected golden share and gamma=1/4.
    What the numbers mean (that they bound P over complex discs) is the script-based input, named in
    the next theorem; this one shows the arithmetic is not the obstruction.
    """
    answer = what_the_kam_theorem_asks(_STORED_FOR_B2)
    return (
        answer.dist > 0
        and answer.asked < 1
        and answer.asked < exact("1/4")
        and answer.near > 0
        and answer.near < exact("1e-13")
    )


@theorem
def the_kam_theorem_of_figueras_haro_luque():
    """L3a (external, read). Figueras, Haro, Luque, Found. Comput. Math. 17 (2017), Theorem 2.5,
    with n = 1 and tau = 1. Let P be an exact symplectic map of a 2-dimensional annulus A,
    analytic and bounded with its first two derivatives on a complex strip B (H1); let K be an
    analytic curve on T^1_rho, inside B with room, with a bounded rate (H2); let a frame N0 and the
    twist matrix T along K be bounded, with |<T>^-1| < sigma_T (H3, H4); and let w be
    (gamma, tau)-Diophantine, |k w - l| >= gamma / k for all whole k > 0, l (H5). If
    C1 ||E||_rho / (gamma^4 rho^4) < 1, where E(t) = P(K(t)) - K(t + w), then P has an invariant
    embedding K_inf with frequency w, analytic on a narrower strip, with
    ||K_inf - K||_rho_inf <= C2 ||E||_rho / (gamma^2 rho^2). C1 and C2 are given in (72) and (73),
    with the explicit constants of section 5.6 in (108) and (109). Statement read from
    arXiv:1601.00084; the proof is not checked and the constants are not transcribed here (the
    program uses the form `what_the_kam_theorem_asks`, matching `for_ever_fence_kam`)."""
    return the_constant_of_russmann() and sorry(
        "FHL Thm 2.5, n = 1, tau = 1: H1-H5 plus C1 ||E||_rho/(gamma^4 rho^4) < 1 give an"
        " invariant curve K_inf with ||K_inf - K|| <= C2 ||E||_rho/(gamma^2 rho^2)"
    )


@theorem
def the_kam_inputs_hold_for_this_map_and_curve():
    """L3b. THE ONE MISSING MACHINE-CHECKED INPUT. The map P and the curve K of L2 satisfy H1-H5
    with the numbers `KamNumbers` records, and the inequality (23) is below 1 -- the arithmetic of
    that is `the_stored_b2_kam_numbers_clear_the_inequality`, done with no sorry, and H5 is
    `the_golden_share_is_diophantine` (gamma = 1/4, tau = 1). What is *not* in a chemlean program is
    the bound on P over complex discs near K (H1's c_DF, c_D2F): for the sibling start
    `for_ever_fence_named` this is `_tube`, mechanized; for B2 `_tube` fails at the size (note 9
    section 4), and the bound is supplied only by the Taylor models of note 9 section 6, whose exact
    output is data/kam_b2_answer.json. Those are research scripts. This is the precise obstruction
    of this leaf. The file's own sorry used the old w and gamma = 1/6, which is not the rotation."""
    return (
        the_golden_share_is_diophantine()
        and the_stored_b2_kam_numbers_clear_the_inequality()
        and sorry(
            "the complex-disc bound on P for B2 (H1's c_DF, c_D2F): `_tube` stops at a tenth of the"
            " size (note 9 section 4), and the bound is only in research scripts (data/"
            "kam_b2_answer.json); no chemlean program reruns it"
        )
    )


# --- G4. The start is inside the curve ---------------------------------------------------------


@theorem
def the_b2_start_lies_inside_the_curve():
    """G4. The start, (h, h') = (0, 1/2), is inside K, with room.

    In the (angle, J) chart the curve K is a graph J = v(a) that winds once, so its inside is
    {J < v(a)}. The start has
        J0 = ((11/20) / S)^2 / (2 A) = 0.8203... < 9/10,
    an exact computation (this theorem). The stored curve has v(0) >= 1 and sum_{j>=1} |v_j| <=
    4719/100000 (data/kam_b2_curve.json: 1.0000000041 and 0.04619), so min_a v(a) >= 1 - 4719/100000
    = 0.95281 > 9/10. Hence J0 < 9/10 < min v, and the start is inside K, and so also inside the
    true curve K_inf, which is near K. The two data inequalities are the script-based input
    (named); the arithmetic relating them is shown here.
    """
    low_v = 1 - exact("4719/100000")
    return (
        show(exact("9/10") > _B2_START_J)
        and show(low_v > _B2_START_J)
        and show(exact("9/10") < low_v)
        and show(low_v == exact("95281/100000"))
    )


@theorem
def the_start_is_inside():
    """G4, restated as the file has it (line 1282): the start is inside that curve with room.

    The file asks for a planar separation of over 1/20; that is more than is needed. What the fence
    needs is that the start lie inside K_inf, which `the_b2_start_lies_inside_the_curve` gives from
    the J-margins. The stored-curve floors are data (data/kam_b2_curve.json)."""
    return the_b2_start_lies_inside_the_curve() and sorry(
        "the stored curve's floors v(0) >= 1 and sum_{j>=1} |v_j| <= 4719/100000 are data from"
        " data/kam_b2_curve.json (kam_b2_curve.py), not rerun by a chemlean program"
    )


# --- G5. Jordan and Brouwer: the inside cannot escape -----------------------------------------


@theorem
def the_jordan_curve_theorem():
    """L5a (textbook, not read). A simple closed curve in the plane has a bounded inside A and an
    unbounded outside B; both are connected, and the curve is the boundary of each. Munkres,
    Topology, 2nd edition, section 63."""
    return sorry(
        "Jordan curve theorem: a simple closed curve bounds a bounded connected inside and an"
        " unbounded connected outside, and is the boundary of both (Munkres sec. 63)"
    )


@theorem
def brouwer_invariance_of_domain():
    """L5b (textbook, not read). An injective continuous map from an open subset of R^2 to R^2 is
    open, hence a homeomorphism onto its image; so it maps boundaries to boundaries. Munkres,
    Topology, 2nd edition, section 62."""
    return sorry(
        "Brouwer invariance of domain: an injective continuous map of an open planar set is open"
        " and maps boundaries to boundaries (Munkres sec. 62)"
    )


@theorem
def a_closed_fence_is_never_crossed():
    """L5c. Let P be continuous and one to one on an open set containing the closed inside A of a
    simple closed curve K, with P(K) = K. Then P(A) is open and connected, its boundary is
    P(partial A) = K, so it is A or the outside; it is bounded (the image of a bounded set), so it
    is A. Hence P^n(A) is in A for every n >= 0, and a start inside stays inside for ever. This is
    the content of the sorry at line 1300; the reasoning is by hand, and the two textbook facts
    above are the only inputs."""
    return the_jordan_curve_theorem() and brouwer_invariance_of_domain()


# --- The two_come_back hypothesis (not one of the five gaps) ----------------------------------


@theorem
def the_two_come_back_region_is_the_section_map():
    """Hypothesis, not one of the five gaps. `the_two_come_back_each_time` in `for_ever_staying`
    shows, from the computations of `two_come_back.py` and `kam_b2_taylor.py` and joins by reading,
    that the return map P is defined and one to one without jumps on |h| <= 1/5, |h'| <= 13/20,
    returns in 29 to 30 units of time with r'' > 0, and has |h| < 5/4 throughout the excursion.
    Those joins are not rechecked here; they are named as this hypothesis."""
    return sorry(
        "read join: two_come_back.py plus kam_b2_taylor.py give P defined, one to one, without"
        " jumps on |h| <= 1/5, |h'| <= 13/20, return time 29..30, |h| < 5/4 on the way"
    )


# --- Assembly ---------------------------------------------------------------------------------


@theorem
def the_five_gaps_are_all_stated():
    """All five named sorries of `for_ever_staying` are covered by G1 to G5 above. G1 is
    independent; G2 to G5 are the four the fence theorem needs."""
    return (
        two_light_ones_stay_with_a_heavy_one()
        and a_near_closing_curve_exists()
        and the_near_closing_certificate_checks()
        and the_kam_theorem_of_figueras_haro_luque()
        and the_kam_inputs_hold_for_this_map_and_curve()
        and the_start_is_inside()
        and a_closed_fence_is_never_crossed()
    )


@theorem
def the_staying_branch_is_fenced():
    """Assembly of the parent, conditional on G2 to G5 and on the two_come_back hypothesis.

    The start can part (energy and spin). On the section it is inside a P-invariant Jordan curve,
    so every return is inside it. Between returns the pair is within 1470/187 and the third within
    5/4 of the middle, so the third is within 4.14 of either pair body while the pair itself is
    below 7.87 apart; every mutual distance is below 7.87. Hence the three stay together for
    ever, with energy enough to part. This is `some_livelier_motions_stay_too`, proved from its
    five inputs and the arithmetic above; it is not a strict closure, because the complex-disc
    bound (inside G3) is still not in a chemlean program (G1 is independent and not used)."""
    return (
        the_b2_start_can_part()
        and the_pair_gap_is_below_787_over_100()
        and the_two_proposed_rotation_numbers_differ()
        and the_golden_share_is_diophantine()
        and the_rotation_number_of_the_curve_is_the_golden_share()
        and the_two_come_back_region_is_the_section_map()
        and a_near_closing_curve_exists()
        and the_near_closing_certificate_checks()
        and the_kam_theorem_of_figueras_haro_luque()
        and the_kam_inputs_hold_for_this_map_and_curve()
        and the_start_is_inside()
        and a_closed_fence_is_never_crossed()
        and the_third_stays_within_four_and_a_sixth_of_the_pair()
    )


# Prints the numbers the KAM inequality takes, for the report.
#
#     G3, on data/kam_b2_answer.json: K is 0.01342095618... from the edge of the region;
#     the number that has to be below 1 is 0.2305676759...; the true curve is within
#     3.3605...e-14 of K. J at the B2 start is 0.8203..., below 9/10.
@main
def show_the_stored_b2_numbers():
    """The stored B2 KAM numbers, put through the inequality, and the start's J."""
    answer = what_the_kam_theorem_asks(_STORED_FOR_B2)
    print(f"G3 on the stored B2 numbers: K is {answer.dist * _ONE} from the edge of the region;")
    print(f"the number that has to be below 1 is {answer.asked * _ONE};")
    print(f"the true curve is within {answer.near * _ONE} of K,")
    print(f"and J at the B2 start is {_B2_START_J * _ONE}, below 9/10.")
