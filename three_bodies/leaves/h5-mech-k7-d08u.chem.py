"""The k7 obligation K7-D08u: zero data for w'' + w = 0 forces w = 0 on the interval.

The proof is the markdown beside this file.  K7-D08 checked only the derivative
`E' = 0` for `E = (w')^2 + w^2`; the step from `E' = 0` to `E` constant, and so to
`w = 0`, was left as the mean-value certificate K7-A11.  This program carries that
step with chemlean's own motion rule `lasts`, which is the no-first-exit argument:
a quantity whose rate is at least zero never falls below its starting value.

What is checked here, all exact (no float, no `sorry`, no new rule):

  * the declared rates are the oscillator: `w' = v`, `v' = -w` give `w'' + w = 0`;
  * the clock: on the forward half `t' = 1`, on the backward half `t' = -1` with
    `t'' = 0`; the chain rule `w_tt = w_ss / (t')^2` then gives the same oscillator
    equation in physical time on each half.  Both `t'' = 0` and the chain-rule
    identity are themselves checked by `change` and `show`;
  * `E = v^2 + w^2` has `E' = 0` under those rates (K7-D08, re-checked);
  * `E >= 0` always, and from `E <= 0` the pair `(w, v)` is `(0, 0)`;
  * `lasts` carries `-E >= 0` forward on `[0, T]` and backward on `[-T, 0]` with
    the clock `t' = -1`.  The starting value `-E >= 0` is itself checked from
    `w = v = 0` by `show`, so the initial data is used, not assumed as an extra
    hypothesis.

The one thing that is not a formula of the language is the model: the values
`w`, `v` and the clock `t` are read as a `C^2` function `w` on an interval `I`
with `w'' + w = 0`, its derivative, and physical time.  The rates are declared,
not derived from a function symbol; chemlean has no function type.  Given the
declared rates, every derivative identity used here is checked.  The reading
itself is stated in the markdown, not hidden.
"""

from chemlean import *

# ---------------------------------------------------- the rates are the oscillator


@theorem
def forward_rates_are_the_oscillator():
    """`w' = v`, `v' = -w`, clock `t' = 1` give `w' = v` and `w_tt = w_ss = -w`.

    The clock has `t' = 1` and `t'' = 0`, so the parameter derivative is the
    physical one and `w_tt = w_ss / (t')^2 = w_ss`."""
    w, v, t = unknown("w"), unknown("v"), unknown("t")
    rates = [(w, v), (v, -w), (t, 1)]
    wp = change(w, rates)
    wss = change(wp, rates)
    tp = change(t, rates)
    tss = change(tp, rates)
    wtt = wss / (tp * tp)
    return show(wp == v) and show(tp == 1) and show(tss == 0) and show(wtt + w == 0)


@theorem
def backward_clock_gives_the_same_oscillator():
    """With clock `t' = -1` and `t'' = 0`, the chain rule gives `w_tt = -w`.

    The second derivative in parameter time is `w_ss = -w`; since `t' = -1` is
    constant, `t'' = 0` and `w_tt = w_ss / (t')^2 = -w`.  Both identities are
    checked, so the backward half carries the same oscillator equation in
    physical time."""
    w, v, t = unknown("w"), unknown("v"), unknown("t")
    rates = [(w, v), (v, -w), (t, -1)]
    wp = change(w, rates)
    wss = change(wp, rates)
    tp = change(t, rates)
    tss = change(tp, rates)
    wtt = wss / (tp * tp)
    return show(tp == -1) and show(tss == 0) and show(wtt + w == 0)


# ----------------------------------------------- the energy: derivative and sign


@theorem
def the_oscillator_energy_has_zero_rate():
    """`E = v^2 + w^2` with `w' = v`, `v' = -w` has `E' = 2v(-w) + 2wv = 0` (K7-D08)."""
    w, v = unknown("w"), unknown("v")
    return show(change(v * v + w * w, [(w, v), (v, -w)]) == 0)


@theorem
def the_energy_is_not_negative():
    """`E = w^2 + v^2 >= 0` for real `w, v`."""
    w, v = unknown("w"), unknown("v")
    return show(w * w + v * v >= 0)


@theorem
def zero_energy_forces_w_and_v_zero():
    """`w^2 + v^2 <= 0` forces `w = 0` and `v = 0` over the reals."""
    w, v = unknown("w"), unknown("v")
    with given(w * w + v * v <= 0):
        return show(w == 0) and show(v == 0)


# --------------------------------------- the no-first-exit step on each half of I


@theorem
def zero_solution_is_unique_on_the_forward_half():
    """On `[0, T]`: `w' = v`, `v' = -w`, `w(0) = v(0) = 0` give `w = v = 0`.

    `-E` has rate `0 >= 0`, so by `lasts` it never falls below its starting value
    `0`; with `E >= 0` that is `E = 0`, hence `w = v = 0` at every moment of `[0, T]`.
    """
    w, v, t, T = unknown("w"), unknown("v"), unknown("t"), unknown("T")
    with given(w == 0, v == 0, T >= 0):
        starts = show(-(w * w + v * v) >= 0)
        return starts and lasts(
            [(w, v), (v, -w), (t, 1)],
            always=[],
            never_falls=[-(w * w + v * v) >= 0],
            throughout=[t >= 0, t <= T],
            so=[w == 0, v == 0],
        )


@theorem
def zero_solution_is_unique_on_the_backward_half():
    """On `[-T, 0]`: the same motion read with the clock `t' = -1` gives `w = v = 0`.

    The parameter now runs forward while physical time runs backward, so `t <= 0`.
    The rate conditions are the oscillator's, and `-E` has rate `0 >= 0` as before.
    """
    w, v, t, T = unknown("w"), unknown("v"), unknown("t"), unknown("T")
    with given(w == 0, v == 0, T >= 0):
        starts = show(-(w * w + v * v) >= 0)
        return starts and lasts(
            [(w, v), (v, -w), (t, -1)],
            always=[],
            never_falls=[-(w * w + v * v) >= 0],
            throughout=[t <= 0, t >= -T],
            so=[w == 0, v == 0],
        )


# Prints:
#
#     h5-mech-k7-d08u: the zero solution of w'' + w = 0 is unique, checked
#
@main
def main():
    print("h5-mech-k7-d08u: the zero solution of w'' + w = 0 is unique, checked")
