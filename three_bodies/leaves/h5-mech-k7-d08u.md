# h5-mech-k7-d08u: the zero solution of `w'' + w = 0` is unique on the interval

Serves core **k7-clock**. It closes the one step K7-D08 left open: if `w` is `C^2` on an
interval `I` containing `0`, `w'' + w = 0`, and `w(0) = w'(0) = 0`, then `w = 0` on `I`.

**Status: proved.** The companion program
[h5-mech-k7-d08u.chem.py](h5-mech-k7-d08u.chem.py) checks the whole argument with chemlean's own
rules (`change`, `show`, `lasts`): 7 theorems, **no `sorry`**, `--sorries` lists nothing, and no
float is used. The energy derivative `E' = 0` (K7-D08) is re-checked here, and the step from
`E' = 0` to `E = 0` — which the ledger recorded as the mean-value certificate K7-A11 with "no MVT
construct" — is carried by `lasts`, chemlean's motion rule for the no-first-exit argument. That
rule is the zero-derivative step in motion form: a quantity whose rate is at least zero never
falls below its starting value. The initial value needed by `lasts` is itself checked by `show`
from `w(0) = w'(0) = 0`, so it is not an extra hypothesis.

One thing is not a formula of the language: the **model** of the obligation. The values `w`, `v`
and the clock `t` are read as a `C^2` function `w` on an interval `I` with `w'' + w = 0`, its
derivative, and physical time; chemlean has no function type, so the rates are declared rather than
derived from a function symbol. Given that reading, every derivative identity is checked: in
particular the chain rule from parameter time to physical time, `w_ss = w_tt (t')^2`, is an
identity the prover verifies on each half, not a step taken on trust. This is stated in section 4
and is not hidden. No paper, note or sibling leaf is a premise.

## 0. The obligation, exactly

Hypotheses.

* `I` is an interval of `R` with `0` in `I`.
* `w` is `C^2` on `I`.
* `w''(t) + w(t) = 0` for every `t` in `I`.
* `w(0) = 0` and `w'(0) = 0`.

Conclusion. `w(t) = 0` for every `t` in `I`.

Dependencies named by the task: **K7-D08** (`E' = 0` for `E = (w')^2 + w^2`, already checked) and
**K7-A11** (zero derivative on an interval gives a constant). K7-D08 is re-checked in this
program. K7-A11 is used in its motion form, which is `lasts`; section 2 says why that is the same
step.

## 1. What was open

K7-D08 checked only the derivative. Its row in the ledger ends: "the derivative is exact. That a
zero derivative makes `E` constant (and zero from zero data) is the mean-value/uniqueness step,
still a named join." The ledger's K7-A11 row reads "NONE: no MVT construct". The route recorded by
the task is: `E' = 0`, then `E` constant, then `E(0) = 0`, then `E >= 0`, then `w = 0`.

This leaf does not weaken that route or add a rule. It observes that chemlean already has a
construct exactly for "a rate of at least zero never lets a quantity fall below its start":
`lasts`. The first-exit leaf
[h4-k7-clock-first-exit-gapfree](h4-k7-clock-first-exit-gapfree.md) already uses `lasts` in place
of the hand `sup`/closed-set argument; this leaf uses the same rule in place of the
mean-value/constant step. `lasts` is an existing chemlean rule with its own documentation and
tests, not a change to the checker.

## 2. The proof

Let `v = w'` on `I`. Then `w' = v` and, from `w'' = -w`, `v' = -w`. Put

    E = v^2 + w^2 = (w')^2 + w^2.

**Derivative.** `E' = 2 v v' + 2 w w' = 2v(-w) + 2wv = 0` on `I`. This is K7-D08, re-checked.

**Sign.** `E = v^2 + w^2 >= 0` at every point, for real numbers.

**Initial value.** `w(0) = 0` and `v(0) = w'(0) = 0` give `E(0) = 0`, equivalently
`-E(0) >= 0`. This is checked by `show`; it is the only use of the initial data.

**No first exit.** The quantity `p = -E` has rate `p' = -E' = 0 >= 0`. By `lasts`, applied to the
motion `w' = v`, `v' = -w`, with `-E >= 0` as the claim in `never_falls`, `p` never falls below
its starting value `0`. Hence `-E >= 0` at every later moment. Together with `E >= 0` this gives
`E = 0`, and a sum of two real squares is zero only when both are zero, so `w = 0` and `v = 0` at
every later moment.

Why `lasts` is the mean-value step and not a new axiom. `lasts` proves: if a formula whose rate is
at least zero starts at a value, it never goes below it. That is the first-exit form of "a `C^1`
function with a nonnegative derivative on an interval does not decrease" — the mean value theorem,
applied to the formula on the motion. The rule's soundness is documented and is the one chemlean
supplies for exactly this kind of step; the ledger's "no MVT construct" meant no construct for a
*function symbol*, and `lasts` works on a motion instead.

This is **not** a proof of the general K7-A11 statement about an arbitrary `C^1` function, and the
leaf does not claim one. That statement has no function symbol in the language to be stated with.
What makes the rule apply here is that the rate is *declared*: the ODE itself gives `w' = v` and
`v' = -w`, so `E` is a formula in unknowns with known rates, and `change` computes `E' = 0`
exactly. The step that was open is an instance of the zero-derivative fact on a declared motion,
and `lasts` carries exactly that instance.

**Both halves of `I`.** `lasts` runs its parameter forward. On the forward half `I ∩ [0, ∞)` the
clock is `t` itself, with `t' = 1` and `t` in `[0, T]`. On the backward half `I ∩ (-∞, 0]` the
parameter `s` runs forward while physical time runs backward, `t' = -1`, so `t = -s` in `[-T, 0]`.
The parameters carry the oscillator `w' = v`, `v' = -w` on both halves. In the program the physical
second derivative is formed from the parameter one by the chain rule, `w_tt = w_ss / (t')^2`, and
the program checks both that `t'` is constant (`t'' = 0`, so that chain rule is exact) and that
this physical second derivative equals `-w`:
`d^2w/dt^2 = (dt/ds)^{-2} d^2w/ds^2 = d^2w/ds^2 = -w`, because `(t')^2 = 1` on each half. The
same energy `E = v^2 + w^2` has zero rate in the parameter `s`, so the same argument gives
`w = 0` on `[-T, 0]`.

## 3. The program, theorem by theorem

All seven theorems are checked; three rest on assumptions (the `given` hypotheses of their
implications and the `lasts` interval model), as recorded in section 6.

1. `forward_rates_are_the_oscillator` — with the clock `t' = 1`, `change(w) == v`,
   `change(t) == 1`, `change(t') == 0`, and `w_tt = w_ss / (t')^2` satisfies `w_tt + w == 0`.
   So the declared rates are the oscillator, and the parameter and physical derivatives agree.
2. `backward_clock_gives_the_same_oscillator` — with the clock `t' = -1`: `change(t) == -1`,
   `change(t') == 0`, and `w_tt = w_ss / (t')^2` again satisfies `w_tt + w == 0`. The chain rule
   is checked, not read.
3. `the_oscillator_energy_has_zero_rate` — `change(v^2 + w^2, rates) == 0`: K7-D08 re-checked.
4. `the_energy_is_not_negative` — `w^2 + v^2 >= 0`.
5. `zero_energy_forces_w_and_v_zero` — `w^2 + v^2 <= 0` gives `w = 0` and `v = 0`.
6. `zero_solution_is_unique_on_the_forward_half` — for `T >= 0`, on `[0, T]`: the start check
   `-E >= 0` by `show`, then `lasts` with `never_falls=[-E >= 0]`, `throughout=[t >= 0, t <= T]`,
   and `so=[w == 0, v == 0]`.
7. `zero_solution_is_unique_on_the_backward_half` — the same for `t' = -1` on `[-T, 0]`.

The conclusion `w = 0, v = 0` lives in the `so` of theorems 6 and 7, so it is derived from the
invariant `-E >= 0` by the polynomial prover, not asserted. If the invariant is weakened to
`-E >= -1`, or the target changed to `w == 1`, the prover refuses (checked while developing the
program). The chain-rule statements have their own controls: giving the clock `t' = -2` makes
`w_tt + w == 0` reduce to `3/4 w == 0`, and giving the rate `v' = +w` makes it `2 w == 0`; the
prover refuses both.

## 4. The interval and the model

chemlean has no function type and no interval type. The obligation is therefore carried by a
motion:

* the unknowns `w, v` are the values of `w` and of an auxiliary along the motion;
* the rates `w' = v`, `v' = -w` *are* the equation `w'' + w = 0`;
* the clock `t` with `t' = 1` (forward half) or `t' = -1` (backward half) is physical time;
* the bounds `0 <= t <= T` (forward) and `-T <= t <= 0` (backward) are the interval.

`T` is an unknown with `T >= 0`, so each theorem holds for every length `T`. For any point `t0` of
an arbitrary interval `I` containing `0`, take `T = |t0|`; theorem 6 gives `w(t0) = 0` if
`t0 >= 0`, theorem 7 if `t0 <= 0`. So the two theorems cover all of `I`.

The identification of a `C^2` solution on `I` with such a motion, and of `s -> w(-s)` with the
backward clock, is the **model**. It is the definition of the problem in the language, the same
kind of modelling step the first-exit leaf lists as J0 for Newton's law. It is the only step of
this leaf that no program checks. Given the identification, nothing else is left to reading:
the clock rates `t' = 1` and `t' = -1`, the constancy of each clock (`t'' = 0`), and the chain
rule `w_tt = w_ss / (t')^2` are checked in theorems 1 and 2.

## 5. Joins made by reading, and sources

* **The model of section 4.** Stated, not checked: a `C^2` function with `w'' + w = 0`, its
  derivative, and physical time are read as the values `w, v` and the clock `t` of the motion of
  the declared rates. This is the encoding of the obligation, not a mathematical claim about a
  particular `w`. It is the only join.
* **Everything else is checked.** The derivative `E' = 0` is checked by `change`. The constant/zero
  step is carried by `lasts`, whose starting value is checked by `show`. The clock rates, the
  vanishing of `t''`, and the chain rule from parameter to physical time are checked by `change`
  and `show`. The polynomial steps are checked by `show`. There is no read dependency: the source
  leaf, the ledger and the language spec were read for orientation, but no statement of theirs is
  a premise.

Sources read: [h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md)
section 7 and its program (the original hand argument and `d08_oscillator_energy_has_zero_derivative`),
[K7-MICRO-LEDGER](K7-MICRO-LEDGER.md) rows K7-A11, K7-A12 and K7-D08,
[h4-k7-clock-first-exit-gapfree](h4-k7-clock-first-exit-gapfree.md) (precedent for `lasts`), and
`chemlean/docs/specs/language.md` with `every-case.md`. No paper or note was read; nothing rests on
one. No float is used.

## 6. What the prover reports

`uv run chemlean --evidence` reports `resting 3 on assumptions`:

* `zero_energy_forces_w_and_v_zero` rests on its `given` `w^2 + v^2 <= 0`;
* theorems 6 and 7 rest on their `given` initial data and `T >= 0`, on the `lasts` start claim
  `-E >= 0`, and on the interval statements `t >= 0, t <= T` (or `t <= 0, t >= -T`) that are the
  model's bounds on the motion.

The start claim `-E >= 0` is proven by the `show` in the same theorem from `w = v = 0`; the tool
still counts it among the assumptions, as it does for every `lasts` start condition. It is not an
extra hypothesis of the obligation. The interval statements are the definition of the interval,
not hypotheses about `w`.

## 7. Checks run

`uv run chemlean three_bodies/leaves/h5-mech-k7-d08u.chem.py`:
`ok (7 theorems; resting 3 on assumptions)`. `--sorries`: the same line; it lists nothing (no
`sorry`). `uv run ruff check` and `uv run ruff format --check` on the program: pass. The chain-rule
controls of section 3 were run on copies of the program and both were refused. Repo-wide
`uv run ruff check .` still reports issues in unrelated pre-existing files (for example
`scratch-hj/check.py`); this leaf edits none of them. No independent second agent has read this
leaf, so `strict_closed` is not claimed.
