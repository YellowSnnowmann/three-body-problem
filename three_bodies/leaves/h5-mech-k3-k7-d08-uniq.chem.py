"""K7-D08-uniq: the zero-data solution of w'' + w = 0 is the zero solution.

This closes the step that K7-D08 left PARTIAL.  K7-D08 checked only the derivative
`E' = 0` for `E = (w')^2 + w^2`; the step from `E' = 0` to `E` constant, and so from
`E(0) = 0` to `E = 0`, was recorded as the mean-value certificate K7-A11/A12.  That
general MVT is not expressible in chemlean (see h5-mech-k7-a11.md).  This leaf shows
that the *particular* obligation it feeds -- uniqueness of the zero solution of the
oscillator -- does not need the general MVT: it is the no-first-exit rule `lasts` at
declared rate zero.

The obligation, exactly:

    if w is C^2 on [0, T], w'' + w = 0, and w(0) = w'(0) = 0,
    then w(t) = 0 and w'(t) = 0 for every t in [0, T].

Read as a motion of the declared rates `w' = v`, `v' = -w` (so `v = w'` and
`v' = w'' = -w`), with the clock `t' = 1`:

  * `E = v^2 + w^2` has `E' = 2v(-w) + 2wv = 0` under those rates (K7-D08, re-checked);
  * `E >= 0` always, and `E <= 0` forces `w = v = 0`;
  * from `w(0) = v(0) = 0`, both `E >= 0` and `-E >= 0` hold at the start;
  * `lasts` carries both forward on `[0, T]` (its rule 1: a quantity whose declared
    change is at least zero never falls below its start), so `E = 0` at every moment,
    hence `w = 0` and `v = w' = 0` at every moment.

Every number is exact.  No float appears.  No `sorry`, no new rule, no claim weakened.

Joins by reading (stated in h5-mech-k3-k7-d08-uniq.md, not hidden here):
  * The given `C^2` function `w` and its derivative `w'` are the unknowns `w` and `v`
    of a motion with rates `w' = v`, `v' = -w`.  chemlean has no function type, so the
    identification of a `C^2` solution with a motion of these declared rates is the one
    join the language cannot check.  The rates are exactly the ODE.
  * `lasts` is the prover's no-first-exit rule for declared rates, documented in
    `docs/specs/every-case.md` and `src/chemlean/prover.py`; it is not the general MVT
    of K7-A11, and no new rule is added.  The interval `[0, T]` is carried as the
    `throughout` bound on the clock.
  * `lasts` records what must hold at the start (`at the start: 'w^2 + v^2 >= 0'` and
    `at the start: '- w^2 - v^2 >= 0'`) as assumptions of its conclusion.  The program
    shows exactly those propositions from the initial data, in `start_nonneg` and
    `start_nonpos`, but `lasts` has no argument that takes shown claims as its start
    facts, so the reader matches the two shown propositions to the two it records.  The
    match is elementary -- they are the same propositions -- but it is read, not
    machine-wired.
"""

from chemlean import *

# --------------------------------------------------- the rates are the oscillator


@theorem
def the_rates_give_w_double_prime_plus_w_zero():
    """`w' = v`, `v' = -w` give `w' = v` and `w'' + w = 0`, exactly.

    This is the ODE `w'' + w = 0` written as the declared rates.
    """
    w, v = unknown("w"), unknown("v")
    rates = [(w, v), (v, -w)]
    wp = change(w, rates)
    wpp = change(wp, rates)
    return show(wp == v) and show(wpp + w == 0)


# ------------------------------------------------ the energy: rate, sign, zero


@theorem
def the_oscillator_energy_has_zero_rate():
    """`E = v^2 + w^2` with `w' = v`, `v' = -w` has `E' = 2v(-w) + 2wv = 0` (K7-D08)."""
    w, v = unknown("w"), unknown("v")
    return show(change(v * v + w * w, [(w, v), (v, -w)]) == 0)


@theorem
def the_energy_is_a_sum_of_squares():
    """`E = w^2 + v^2 >= 0` for real `w, v`."""
    w, v = unknown("w"), unknown("v")
    return show(w * w + v * v >= 0)


@theorem
def zero_energy_forces_w_and_v_zero():
    """`w^2 + v^2 <= 0` forces `w = 0` and `v = 0` over the reals.

    A sum of squares that is at most zero is zero, and each square is then zero.
    """
    w, v = unknown("w"), unknown("v")
    with given(w * w + v * v <= 0):
        return show(w == 0) and show(v == 0)


# ------------------------------------- the zero solution is unique on [0, T]


@theorem
def zero_solution_is_unique_on_the_interval():
    """On `[0, T]`: `w' = v`, `v' = -w`, `w(0) = v(0) = 0` give `w = 0` and `v = 0`.

    The energy `E = w^2 + v^2` has rate `0`, so `E >= 0` and `-E >= 0` both last from
    the start by `lasts` (rule 1 of its docstring: a quantity whose change is at least
    zero never falls below its value at the start).  At the start both hold because
    `w = v = 0` gives `E = 0`, and that is shown here from the initial data, not
    assumed.  `lasts` records those two start facts as what it needs at the start; the
    two `show`s prove the same propositions, but matching them to the recorded start
    facts is read, not machine-wired (see the module docstring).  Hence `E = 0` at every
    moment in `[0, T]`, and `zero_energy_forces_w_and_v_zero` turns that into `w = 0`
    and `v = 0`.

    The clock `t' = 1` runs forward from `t = 0`; `throughout=[t >= 0, t <= T]` is what
    restricts the conclusion to the stated interval.  `T` is fixed by the problem.
    """
    w, v, t, T = unknown("w"), unknown("v"), unknown("t"), unknown("T")
    with given(w == 0, v == 0, T >= 0):
        start_nonneg = show(w * w + v * v >= 0)
        start_nonpos = show(-(w * w + v * v) >= 0)
        return (
            start_nonneg
            and start_nonpos
            and lasts(
                [(w, v), (v, -w), (t, 1)],
                always=[],
                never_falls=[w * w + v * v >= 0, -(w * w + v * v) >= 0],
                throughout=[t >= 0, t <= T],
                so=[w == 0, v == 0],
            )
        )


# Prints:
#
#     h5-mech-k3-k7-d08-uniq: the zero solution of w'' + w = 0 is unique, checked
#
@main
def main():
    print("h5-mech-k3-k7-d08-uniq: the zero solution of w'' + w = 0 is unique, checked")
