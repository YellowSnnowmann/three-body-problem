# h5-mech-k3-k7-d08-uniq: the zero-data solution of `w'' + w = 0` is the zero solution

Leaf of [LEAF_B.md](../../LEAF_B.md), mechanical pass on the K3/K7 clock chain. It closes
the uniqueness step that [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md) row **K7-D08** left
PARTIAL, and that K7-A11/A12 were recorded as blocking. Companion program:
[h5-mech-k3-k7-d08-uniq.chem.py](h5-mech-k3-k7-d08-uniq.chem.py).

**Status: proved.** Every step is shown below, up to the joins the leaf lists: two that
come from the language's lack of a function type (M1, M2) and one small composition the
reader makes between what is shown and what `lasts` records at the start (M3). The program
has 5 theorems, **no `sorry`**, and uses no float and no new rule; `--sorries` lists
nothing. It rests only on the theorem's own hypotheses (`w(0) = 0`, `w'(0) = 0`,
`T >= 0`) and the interval bound. Strict closure in the sense of [H-README](H-README.md)
also needs an independent second reader, which this pass did not perform, so
`strict_closed` is false.

## 1. The obligation

Let `w` be `C^2` on `[0, T]`, with `w'' + w = 0` and `w(0) = w'(0) = 0`. Then

    w(t) = 0   and   w'(t) = 0   for every t in [0, T].

This is the ODE-uniqueness application behind the uniqueness of the Duhamel representation
`delta(tau) = int_0^tau f(z) sin(tau - z) dz`: two solutions of `delta'' + delta = f` with
zero data differ by a solution of `w'' + w = 0` with zero data, which must be zero.

The old status read: the derivative `E' = 0` for `E = (w')^2 + w^2` is checked by
`d08_oscillator_energy_has_zero_derivative` in
[h5-k7-direct-derivative-identities.chem.py](h5-k7-direct-derivative-identities.chem.py),
but "a zero derivative on an interval is constant" and `E(0) = 0 => E = 0` were left as
the mean-value certificate K7-A11/A12. [h5-mech-k7-a11.md](h5-mech-k7-a11.md) showed that
the *general* MVT cannot be stated in chemlean. That remains true. This leaf shows the
specific instance does not need it.

## 2. The one join, stated

chemlean has no type of real function, no continuity predicate and no derivative of an
arbitrary function. So the hypothesis "`w` is `C^2` on `[0, T]` with `w'' + w = 0`" cannot
be written literally. It is read as a **motion of declared rates**:

    w' = v,    v' = -w,    t' = 1,     T fixed.

Here `v` is the name of `w'`. The second rate `v' = -w` is exactly `w'' + w = 0`. The
clock rate `t' = 1` says the motion parameter is the physical time `t`, so `t` runs from
its start value toward larger values. The interval `[0, T]` enters as
`throughout=[t >= 0, t <= T]`.

Three things are joined by reading here, and no program checks them:

* **M1.** A `C^2` solution `w` of `w'' + w = 0` on `[0, T]` is a motion of these rates,
  with `v = w'`, and its motion parameter is `t`. This is the chain rule and the definition
  of `v`; it is not an extra hypothesis and it uses nothing about the three-body problem.
* **M2.** A motion of a declared rate is taken to change without a jump (the model `lasts`
  uses for every motion). For a `C^2` solution this is continuity, which it has.
* **M3.** The two start facts `E >= 0` and `-E >= 0` are shown from the initial data in
  the theorem (`start_nonneg`, `start_nonpos`), but `lasts` has no argument that takes
  shown claims as its start facts: it records `at the start: 'w^2 + v^2 >= 0'` and
  `at the start: '- w^2 - v^2 >= 0'` as assumptions of its conclusion (see
  `--evidence`). Matching the two shown propositions to those two recorded assumptions
  is done by the reader, not machine-wired. It is elementary — they are literally the
  same propositions, proved from `w(0) = v(0) = 0` — but it is a read step, and it is
  listed here so it is not hidden.

These three lines are the only steps that are read rather than derived. They are why the
leaf is `proved`, not `closed` under the H-README strict rule.

## 3. Why `lasts` can carry this instance, and `change` cannot be avoided

[h5-mech-k7-a11.md](h5-mech-k7-a11.md) is right that the general MVT is outside the
language: it needs a function term, a derivative term `F'(c)` for an arbitrary `C^1` `F`, a
supremum, and an existential witness in `(a, b)`. None of these exists.

The oscillator uniqueness needs none of them. Its derivative is the **declared** rate of
two unknowns, and the only analytic fact used is a one-sided one:

> a quantity whose declared rate is at least zero never falls below its value at the start.

That is precisely rule 1 of `lasts` (`docs/specs/every-case.md`, and the docstring of
`lasts` in `src/chemlean/prover.py`). It is a Darboux-inequality / no-first-exit rule of
the prover, proved there by taking the first moment a claim fails. It is **not** the
general mean value theorem, and this leaf adds no rule to the checker. The specific claim
"`E' = 0` on `[0, T]` and `E(0) = 0`" is expressible because `E` is a formula in the moving
unknowns `w, v` and its rate `0` is computed by `change`.

The earlier file [h5-mech-k7-d08u.chem.py](h5-mech-k7-d08u.chem.py) already used this
route. This leaf states it for the interval `[0, T]` of the obligation, carries both
`E >= 0` and `-E >= 0` explicitly, and separates the derivative identity, the sign facts,
and the no-first-exit step into named theorems.

## 4. The proof

Let `E = v^2 + w^2`.

**4.1 The rates are the oscillator.** With `w' = v` and `v' = -w`, the chain rule in
`change` gives

    w' = v,        w'' = (v)' = -w,

so `w'' + w = 0`, exactly (theorem `the_rates_give_w_double_prime_plus_w_zero`).

**4.2 The energy has rate zero.** Differentiating `E` along the rates,

    E' = 2 v v' + 2 w w' = 2 v (-w) + 2 w v = 0

(theorem `the_oscillator_energy_has_zero_rate`, the K7-D08 derivative, re-checked).

**4.3 The energy is a sum of squares.** Over the reals `w^2 + v^2 >= 0` (theorem
`the_energy_is_a_sum_of_squares`). If `w^2 + v^2 <= 0`, then both squares are zero, so
`w = 0` and `v = 0` (theorem `zero_energy_forces_w_and_v_zero`).

**4.4 The no-first-exit step on `[0, T]`.** Assume `w(0) = 0`, `v(0) = 0` and `T >= 0`.
Then `E(0) = 0`, so at the start

    E >= 0    and    -E >= 0.

Both are shown from the initial data inside the theorem, not assumed as hypotheses of
the theorem (`start_nonneg`, `start_nonpos`). `lasts` records the same two propositions
as what must hold at the start; it has no argument that takes the shown claims, so
matching the shown propositions to its recorded start facts is the read composition M3
of section 2. The rate of each is `change(E) = 0` and `change(-E) = 0`, both at least
zero. `lasts` then carries both forward: at every moment of the motion,

    E >= 0    and    E <= 0,

so `E = 0`. By 4.3, `w = 0` and `v = 0` at every moment. The clock `t' = 1` starts at
`t = 0`, and `throughout=[t >= 0, t <= T]` restricts the conclusion to `[0, T]`. This is
theorem `zero_solution_is_unique_on_the_interval`.

Composing 4.1 to 4.4 gives the obligation: on `[0, T]`, `w = 0` and `w' = v = 0`.

The proof is not a reduction. It does not weaken the claim to a finite set of times, does
not assume a constant energy, does not assume the conclusion, and does not invoke the
general MVT. The start values `E >= 0` and `-E >= 0` are derived from `w(0) = v(0) = 0`
inside the theorem, and are the same propositions `lasts` asks for at the start; the
initial data is used, not added as a hypothesis. Only the matching of the shown
propositions to `lasts`'s recorded start assumptions is read (M3).

## 5. What the program checks and what it does not

Checked, exactly and with no float:

* `the_rates_give_w_double_prime_plus_w_zero` — the rates are the ODE;
* `the_oscillator_energy_has_zero_rate` — K7-D08's derivative `E' = 0`;
* `the_energy_is_a_sum_of_squares` — `E >= 0`;
* `zero_energy_forces_w_and_v_zero` — `E <= 0` forces `w = v = 0`;
* `zero_solution_is_unique_on_the_interval` — the `lasts` step and the `so=[w == 0, v == 0]`
  conclusion on `[0, T]`.

Not checked, and named above: M1 and M2, the reading of a `C^2` function as a motion of the
declared rates, and M3, the reader's match between the shown start facts and the start
facts `lasts` records. The `lasts` rule itself is the prover's documented no-first-exit
rule, not reproved in this leaf; like `change` and `show`, it is used as a rule of the
language, and no rule is added or made laxer.

The run reports `ok (5 theorems; resting 2 on assumptions)`. The two are
`zero_energy_forces_w_and_v_zero`, whose only `given` is `E <= 0`, and
`zero_solution_is_unique_on_the_interval`, whose `given`s are the obligation's hypotheses
`w = 0`, `v = 0`, `T >= 0`. `--evidence` also shows that `lasts` records the two start
facts `at the start: 'w^2 + v^2 >= 0'` and `at the start: '- w^2 - v^2 >= 0'` as
assumptions of the conclusion; the theorem shows both propositions from those hypotheses
just before the call (`start_nonneg`, `start_nonpos`), and M3 is the read match between
the two. The `given`s are the theorem's stated hypotheses, not extra axioms.

## 6. Sources

Read:

* `docs/specs/language.md`, `every-case.md`, `growth.md`, and `sorry.md` in the chemlean
  checkout — for the words `change`, `lasts`, `given`, `show`, `unknown`, and `sorry`.
* `src/chemlean/prover.py`, the docstring and body of `lasts` / `_lasts` — to confirm that
  rule 1 is the declared-rate no-first-exit inequality and that `so` is shown from the
  claims true at every moment.
* [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md) rows K7-D08, K7-A11, K7-A12, K7-I15.
* [MECHANICAL-PROGRESS.md](MECHANICAL-PROGRESS.md) sections on D08 and the MVT certificate.
* [h5-mech-k7-a11.md](h5-mech-k7-a11.md) and [h5-mech-k7-a11.chem.py](h5-mech-k7-a11.chem.py)
  — the earlier conclusion that the general MVT is inexpressible.
* [h5-mech-k7-d08u.chem.py](h5-mech-k7-d08u.chem.py) — the earlier `lasts` attempt.
* [h5-k7-direct-derivative-identities.chem.py](h5-k7-direct-derivative-identities.chem.py),
  theorem `d08_oscillator_energy_has_zero_derivative` — the checked derivative dependency.
* [h4-k7-clock-direct-sundman-oscillator.md](h4-k7-clock-direct-sundman-oscillator.md),
  section 7 and section 12 — the use of the uniqueness step in the clock and its named
  `sorry_zero_derivative_means_constant`.

No paper was read, and nothing rests on one. No float run is used.

## 7. What closes and what stays

* **Closed (machine-checked).** The derivative identity, the sign facts, and the no-first-
  exit step that turns `E(0) = 0` and `E' = 0` into `E = 0` on `[0, T]`, hence the
  uniqueness of the zero solution of `w'' + w = 0` on `[0, T]`, with no `sorry`.
* **Read, not machine-checked.** M1 and M2 of section 2: a `C^2` solution is a motion of
  the declared rates, changing without a jump; and M3: the shown start facts are matched
  to the start facts `lasts` records. These are expression limits of the language and one
  elementary un-wired match, not analytic gaps.
* **Still outside the language.** The general mean value theorem, K7-A11/A12, as
  [h5-mech-k7-a11.md](h5-mech-k7-a11.md) states. This leaf does not claim it and does not
  need it.
* **Not done here.** The independent second-reader check required for strict closure by
  [H-README](H-README.md).

## 8. Checks run

```sh
uv run chemlean three_bodies/leaves/h5-mech-k3-k7-d08-uniq.chem.py
uv run chemlean --sorries three_bodies/leaves/h5-mech-k3-k7-d08-uniq.chem.py
uv run ruff check three_bodies/leaves/h5-mech-k3-k7-d08-uniq.chem.py
uv run ruff format --check three_bodies/leaves/h5-mech-k3-k7-d08-uniq.chem.py
```

`chemlean`: `ok (5 theorems; resting 2 on assumptions)`. `--sorries`: lists nothing (no
`sorry`). `ruff check` and `ruff format --check`: pass.
