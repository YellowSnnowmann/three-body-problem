"""Scalar checks for the shared join h7-shared-3-h-j-band-a2.

Independent attempt 2 for the join H-J-BAND: on the band the outer eccentricity

    e := |A_ecc|,      A_ecc = X f + Y1 g,      e^2 = X^2 + Y1^2,

lies in a fixed interval [d, 1-d] with 0 < d < 1/2.

The previous leaf (h6-shared-join-33) introduced the window as a J-source: it took the
eccentricity domain B(d, V) of r3-k4-cnew-rows section 1 as a definition and proved only
its ordered-field consequences.  This leaf takes a different route.  It derives the
window from note 183 section 1's *quantitative* band on the outer Kepler energy

    0 < b0 <= -B/p^2 <= b1 < K/2,

together with the Kepler ellipse invariant

    e^2 = 1 + 2 B H^2 / K^2            (note 95 section 2, line 112; KI of h6-shared-join-8)

and the angular-momentum asymptotic H = sqrt(K)/p + O(1) of note 183 section 1.  Writing
B = -c p^2 with c in [b0, b1] and H^2 = K/p^2 + r with |r| <= C_H/p, the invariant gives

    e^2 = 1 - 2 c / K + eps,      |eps| <= eta,

where eta is any positive number below (1/2) min(1 - 2 b1/K, 2 b0/K), for p small enough
that the absorbed O(p) correction is below eta.  Then

    0 < L := 1 - 2 b1/K - eta  <=  e^2  <=  1 - 2 b0/K + eta =: U < 1.

Choosing any d with 0 < d < 1/2, d^2 <= L and (1-d)^2 >= U gives d <= e <= 1-d, with d a
function of the fixed band constants b0, b1, K and eta only, independent of p.

The program checks the exact ordered-field steps: the band margins are positive, the
Kepler bound produces L > 0 and U < 1, the square inequalities give containment, the
strict hypotheses b0 > 0 and b1 < K/2 are load-bearing, and an exact rational sample
satisfies every condition.  There is no sqrt in the program: the window is carried as
an inequality on e^2, and d is chosen by the hand step "d^2 <= L, (1-d)^2 >= U".  No
sorry, no float.
"""

from chemlean import *


@theorem
def the_band_margins_are_positive():
    """For a band with 0 < b0 <= b1 < K/2 and K > 0, both ends of the corrected
    eccentricity window have positive room: 1 - 2 b1/K > 0 and 2 b0/K > 0.  These are
    the margins that let the O(p) Kepler correction be absorbed by a fixed eta."""
    K = unknown("K", above=0)
    b0 = unknown("b0", above=0)
    b1 = unknown("b1", above=0)
    with given(
        b0 <= b1,
        b1 < K / 2,
        example=[K == 1, b0 == exact("1/4"), b1 == exact("2/5")],
    ):
        return show(1 - 2 * b1 / K > 0) and show(2 * b0 / K > 0)


@theorem
def a_correction_budget_below_both_margins_is_admissible():
    """Take eta > 0 with eta <= (1 - 2 b1/K)/2 and eta <= b0/K.  Then the corrected
    window ends

        L = 1 - 2 b1/K - eta,      U = 1 - 2 b0/K + eta

    satisfy 0 < L <= U < 1.  So the Kepler correction budget is compatible with a
    genuine fixed window strictly inside (0, 1)."""
    K = unknown("K", above=0)
    b0 = unknown("b0", above=0)
    b1 = unknown("b1", above=0)
    eta = unknown("eta", above=0)
    L = 1 - 2 * b1 / K - eta
    U = 1 - 2 * b0 / K + eta
    with given(
        b0 <= b1,
        b1 < K / 2,
        eta <= (1 - 2 * b1 / K) / 2,
        eta <= b0 / K,
        example=[K == 1, b0 == exact("1/4"), b1 == exact("2/5"), eta == exact("1/10")],
    ):
        return show(L > 0) and show(U < 1) and show(L <= U)


@theorem
def the_kepler_invariant_puts_squared_eccentricity_in_the_window():
    """Write B = -c p^2 with b0 <= c <= b1, and let eps be the absorbed correction of
    the Kepler invariant e^2 = 1 + 2 B H^2/K^2 with H = sqrt(K)/p + O(1), so that
    e^2 = 1 - 2 c/K + eps with |eps| <= eta.  Then

        1 - 2 b1/K - eta <= e^2 <= 1 - 2 b0/K + eta,

    i.e. e^2 lies in [L, U].  The two ends are attained as bounds at c = b1 with
    eps = -eta and c = b0 with eps = +eta."""
    K = unknown("K", above=0)
    b0 = unknown("b0", above=0)
    b1 = unknown("b1", above=0)
    c = unknown("c")
    eps = unknown("eps")
    eta = unknown("eta", above=0)
    e2 = 1 - 2 * c / K + eps
    with given(
        b0 <= c,
        c <= b1,
        eps >= -eta,
        eps <= eta,
        b0 <= b1,
        b1 < K / 2,
        eta <= (1 - 2 * b1 / K) / 2,
        eta <= b0 / K,
        example=[
            K == 1,
            b0 == exact("1/4"),
            b1 == exact("2/5"),
            c == exact("1/3"),
            eps == 0,
            eta == exact("1/10"),
        ],
    ):
        return show(e2 >= 1 - 2 * b1 / K - eta) and show(e2 <= 1 - 2 * b0 / K + eta)


@theorem
def the_squared_window_gives_the_containment():
    """Let 0 < d < 1/2 and e >= 0 with d^2 <= L <= e^2 <= U <= (1-d)^2.  Then
    d <= e <= 1-d.  The two square roots are not taken: each side is read off the
    ordered field from d^2 <= e^2 and e^2 <= (1-d)^2 with nonnegative bases."""
    d = unknown("d")
    e = unknown("e")
    with given(
        d > 0,
        d < 1,
        e >= 0,
        1 - d >= 0,
        d**2 <= e**2,
        e**2 <= (1 - d) ** 2,
        example=[d == exact("1/8"), e == exact("1/2")],
    ):
        return show(d <= e) and show(e <= 1 - d)


@theorem
def the_window_is_fixed_and_has_positive_length():
    """0 < d < 1/2 gives d < 1 - d and 1 - 2 d > 0.  Combined with the containment,
    the eccentricity lies in the fixed interval [d, 1-d], a nonempty interval of fixed
    positive length 1 - 2 d that does not depend on p."""
    d = unknown("d")
    with given(d > 0, d < 1 / 2, example=[d == exact("1/8")]):
        return show(d < 1 - d) and show(1 - 2 * d > 0)


@theorem
def the_strong_hypotheses_are_load_bearing():
    """The strict band ends are needed.  If b1 = K/2 the lower window end is
    L = 1 - 2 b1/K - eta = -eta < 0, so the eccentricity could approach zero; if
    b0 = 0 the upper end is U = 1 - 2 b0/K + eta = 1 + eta > 1, so it could approach
    one.  The band's b0 > 0 and b1 < K/2 are exactly what exclude both degeneracies."""
    K = unknown("K", above=0)
    eta = unknown("eta", above=0)
    return (
        show(1 - 2 * (K / 2) / K - eta == -eta)
        and show(-eta < 0)
        and show(1 - 2 * 0 / K + eta == 1 + eta)
        and show(1 + eta > 1)
    )


@theorem
def the_window_at_an_exact_sample():
    """Exact sample: K = 1, b0 = 1/4, b1 = 2/5, eta = 1/10.  Then
    L = 1 - 4/5 - 1/10 = 1/10 and U = 1 - 1/2 + 1/10 = 3/5, both in (0, 1).
    With d = 1/8: d^2 = 1/64 <= 1/10 = L and (1-d)^2 = 49/64 >= 3/5 = U.  Hence the
    window is [1/8, 7/8], and any e with e^2 in [1/10, 3/5] lies in it."""
    K = exact(1)
    b0 = exact("1/4")
    b1 = exact("2/5")
    eta = exact("1/10")
    L = 1 - 2 * b1 / K - eta
    U = 1 - 2 * b0 / K + eta
    d = exact("1/8")
    return (
        show(exact("1/10") == L)
        and show(exact("3/5") == U)
        and show(L > 0)
        and show(U < 1)
        and show(L <= U)
        and show(d > 0)
        and show(d < 1 / 2)
        and show(d**2 <= L)
        and show((1 - d) ** 2 >= U)
        and show(d < 1 - d)
    )
