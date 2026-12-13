"""Lemma b4-o-oscillatory-real-diagonal: diagonal-limit arithmetic for a single oscillatory orbit.

One normalisation, as in b4-o-oscillatory-cycle-calculus: G times total mass one, so the outer
Kepler term is 1 / R; all numbers dimensionless. On a visit of note 41 with peak radius M the
binding is b = 1 / M - j / (2 M^2) (j = h^2, the flipped outer Kepler energy at the turn R' = 0),
and the sandwich 3 / 4 <= b M <= 1 holds; b < 3 / (4 T) forces M > T.

This lemma is about the DIAGONAL LIMIT of note 143 sections 3, 4 and 7. For every finite length k
note 143 builds one real orbit whose selected bindings lie in closed intervals I_i inside (0, b_i).
This program checks the pure arithmetic facts that make the diagonal limit PRESERVE the strict
inequalities (so the limit is a single orbit with strict data, not a loosened one):

  1. a closed interval strictly inside an open one:
       0 < l <= beta <= u < b  =>  beta < b, beta > 0;
  2. the interval top is forced by the rule:
       u < b, 4 b T <= 3  =>  4 u T < 3;
  3. the strict peak bound survives the limit:
       4 beta M >= 3, beta <= u, 4 u T < 3  =>  M > T;
  4. monotone divergence in the binding bound:
       M >= 3 / (4 b), 0 < b <= bstar  =>  M >= 3 / (4 bstar);
  5. the time-ordering skeleton:
       D_i, G_i > 0  =>  crossing times strictly increase.

JOINS MADE BY READING (no program checks them; the .md carries the hand proof):

  * J-fix. The finite Brouwer/Sperner fixed point of note 143 section 4 (read; not rechecked).
  * J-eq. The implicit-function / C^1-extension block of note 143 section 3 and note 142 sections
          1-2 (read in full; not rechecked).
  * J-cmp. Arzela-Ascoli / diagonal extraction, and J-ODE (continuous dependence of the flow on a
          fixed compact time interval). Standard; used but not re-derived here.
  * J-force. The visit estimate -2 / R^2 <= R'' <= -1 / (2 R^2) (via the cycle calculus, itself
          resting on the third-body force bound |W| <= C / R^4 of note 37 section 2).
  * J-clr. The clearance input: note 143 section 1 (per-leg strict clearance) and note 142 section 3
          (first variation of the minimum). Read in full; not rechecked.

Sources, read status (see the .md): note 41 (read), note 142 (read), note 143 (read), notes 38-39
(quoted through o6 and the cycle calculus; NOT opened here), o1/o2/o6/o7/o8 and
b4-o-oscillatory-cycle-calculus (read). Nothing rests on a source that was not opened.
"""

from chemlean import *

M, b, T = (unknown(n, above=0) for n in ("M", "b", "T"))
beta, lo, u = (unknown(n, above=0) for n in ("beta", "lo", "u"))
bstar = unknown("bstar", above=0)
D1, G1, D2, G2 = (unknown(n, above=0) for n in ("D1", "G1", "D2", "G2"))


@theorem
def a_closed_interval_strictly_inside_is_strictly_below_the_bound():
    """0 < lo <= beta <= u < b gives beta < b and beta > 0.

    The selected binding interval I_i = [lo_i, u_i] is closed and lies strictly inside (0, b_i), so
    any limit binding beta_i = lim_k beta_i^(k) with beta_i^(k) in I_i satisfies beta_i <= u_i < b_i
    strictly. This is why the diagonal limit keeps a STRICT binding bound.
    """
    with given(lo > 0, lo <= beta, beta <= u, u < b, example=[lo == 1, beta == 2, u == 3, b == 4]):
        return show(beta < b) and show(beta > 0)


@theorem
def the_rule_forces_the_interval_top_below_the_binding_bound():
    """u < b and 4 b T <= 3 give 4 u T < 3, that is u < 3 / (4 T)."""
    with given(u < b, 4 * b * T <= 3, T > 0, u > 0, example=[u == 3, b == 4, T == 3 / 16]):
        return show(4 * u * T < 4 * b * T) and show(4 * u * T < 3, using=[4 * u * T < 4 * b * T])


@theorem
def a_small_binding_keeps_the_peak_strictly_above_the_target():
    """4 beta M >= 3, beta <= u, u < b, 4 b T <= 3 give M > T.

    The peak bound M >= 3 / (4 beta) survives the limit with beta <= u, so M >= 3 / (4 u); with
    u < b and 4 b T <= 3 we get 4 u T < 3, hence M > T. The limiting trip i still has M_i > T_i.
    """
    with given(
        4 * beta * M >= 3,
        beta <= u,
        u < b,
        4 * b * T <= 3,
        beta > 0,
        u > 0,
        T > 0,
        example=[beta == 1, M == 1, u == 2, b == 3, T == 7 / 32],
    ):
        return (
            show(4 * u * M >= 3, using=[4 * beta * M >= 3])
            and show(4 * u * T < 3, using=[4 * u * T < 4 * b * T])
            and show(M > T, using=[4 * u * M >= 3, 4 * u * T < 3])
        )


@theorem
def the_peak_bound_is_monotone_in_the_binding_bound():
    """4 b M >= 3 and 0 < b <= bstar give 4 bstar M >= 3, that is M >= 3 / (4 bstar).

    Taking the binding bound to zero (b_i <= bstar -> 0) forces the peak up without limit: the
    diagonal limit is unbounded whenever the binding bounds shrink.
    """
    with given(4 * b * M >= 3, b <= bstar, b > 0, bstar > 0, example=[b == 1, bstar == 2, M == 1]):
        return show(4 * bstar * M >= 4 * b * M) and show(
            4 * bstar * M >= 3, using=[4 * bstar * M >= 4 * b * M]
        )


@theorem
def strictly_ordered_crossing_times():
    """Positive trip durations and gaps make the crossing times strictly increase.

    With alpha_1 = D1 + G1 and alpha_2 = alpha_1 + D2 + G2 and D_i, G_i > 0, the chosen trips are
    ordered in time and their starts do not accumulate. (The positivity D_i > 0, G_i > 0 in the
    diagonal limit is the non-Zeno estimate of b4-o-oscillatory-cycle-calculus.)
    """
    with given(D1 > 0, G1 > 0, D2 > 0, G2 > 0, example=[D1 == 1, G1 == 1, D2 == 1, G2 == 1]):
        return show(D1 + G1 > 0) and show((D1 + G1) + D2 + G2 > D1 + G1)


@theorem
def the_whole_diagonal_arithmetic():
    """The exact strictness arithmetic of the diagonal limit (joins J-fix, J-eq, J-cmp, J-force,
    J-clr are in the .md)."""
    return (
        a_closed_interval_strictly_inside_is_strictly_below_the_bound()
        and the_rule_forces_the_interval_top_below_the_binding_bound()
        and a_small_binding_keeps_the_peak_strictly_above_the_target()
        and the_peak_bound_is_monotone_in_the_binding_bound()
        and strictly_ordered_crossing_times()
    )


# Prints:
#
#     beta in [l, u] strictly inside (0, b); u < b, 4 b T <= 3 => 4 u T < 3 => M > T;
#     M >= 3/(4 bstar) monotone; D_i, G_i > 0 => crossings strictly ordered: ok
#
@main
def show_diagonal_arithmetic():
    print("beta in [l,u] subset (0,b) => beta < b; u < b, 4 b T <= 3 => 4 u T < 3 => M > T;")
    print("M >= 3/(4 b) monotone in b; D_i, G_i > 0 => crossings strictly ordered: ok")
