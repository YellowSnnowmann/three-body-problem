# h5-mech-k7-a11: the mean value theorem, and A12/A13, at the prover's boundary

Serves **k7-clock**, the calculus gap recorded in
[K7-MICRO-LEDGER](K7-MICRO-LEDGER.md) rows **K7-A11**, **K7-A12**, **K7-A13**, and used in
[h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md) sections 3.5,
7 and 8. It is the "mean-value / mean-value-inequality certificate (scalar and vector)" of
[MECHANICAL-PROGRESS](MECHANICAL-PROGRESS.md) section 6, item 2.

**Status: open. Not expressible in chemlean; the precise missing certificate is named below.**
This leaf is not a proof of the obligation in the prover. It shows exactly where the prover
stops, states the one rule that would carry the obligation, and machine-checks every step that
is algebra once that rule is granted. The obligation is **not** replaced by a recovered case, a
float run, or a weakened claim. `strict_closed = false`.

## Joins that no program checks

* **M1. The certificate is the smallest missing rule.** That one mean-value certificate, scalar
  and vector, closes K7-A11, A12 and A13, and that nothing smaller does, is a reading of the
  ledger and of the prover's source. A reading, not a missing step.
* **M2. The prover has no function, continuity, derivative or supremum.** That `change`
  differentiates only formulas in unknowns, and `lasts`/`gronwall` propagate a *declared* rate,
  is read off `docs/specs/language.md`, `every-case.md`, `growth.md`, and
  `src/chemlean/prover.py` (`change`, `lasts`, `gronwall`). A claim about the tool.
* **M3. The `given` lines are the certificate, not an extra axiom.** That each theorem's
  hypotheses are exactly the conclusion the MVT certificate would hand it (an equality of a
  difference with a slope times a length, and a bound on that slope) is a reading of the
  theorem statements beside this file. The algebra from those hypotheses is machine-checked.
* **M4. R^3 to R^n in the vector norm step.** The program proves the norm step for an abstract
  squared norm `|w|^2` and instantiates it in R^3, where `|w|^2 = w1^2 + w2^2 + w3^2`. Passing
  to another dimension replaces that one line by a sum of `n` squares and leaves the norm step
  unchanged. That this is the only change is a reading of the two statements, not a machine
  check for every `n`.

## 1. The obligation, verbatim

From [K7-MICRO-LEDGER](K7-MICRO-LEDGER.md):

> **K7-A11.** Rolle and the mean value theorem on `[a,b]`. -- NONE: no MVT construct.
>
> **K7-A12.** A `C^1` function with zero derivative on an interval is constant. -- NONE.
>
> **K7-A13.** Mean value inequality along the pair segment:
> `|F(b) - F(a)| <= sup |F'| (b - a)`, scalar and vector. -- NONE: `lasts` propagates
> inequalities, it does not supply MVT.

Written out, the obligation is:

* **(A11, MVT)** If `F` is continuous on `[a,b]` and `C^1` on `(a,b)`, there is `c` in `(a,b)`
  with `F'(c) = (F(b) - F(a)) / (b - a)`.
* **(A12)** If `F` is `C^1` on an interval and `F' = 0` there, then `F` is constant there.
* **(A13)** If `F` is `C^1` on `[a,b]` and `sup |F'| <= M` there, then
  `|F(b) - F(a)| <= M (b - a)`, both for scalar `F` and for vector `F`.

They are one obligation because A12 and A13 are consequences of A11: the equation `F' = 0` is
read at the witness `c`, and the bound on `sup |F'|` is read at the witness `c`. The only
analytic input is A11.

## 2. Why the prover cannot state it

The language of [docs/specs/language.md](../../../chemlean/docs/specs/language.md) is exact
numbers, quantities, amplitudes, and formulas in unknowns. Its "for every case" layer
([every-case.md](../../../chemlean/docs/specs/every-case.md)) proves comparisons between such
formulas. The pieces MVT needs are all absent:

* **No function of a real variable.** There is no term former for `F : R -> R` (or `R -> R^n`)
  that is not a polynomial in unknowns. `unknown("F")` is one number, not a function; `F(b)` has
  no meaning.
* **No continuity and no differentiability.** There is no predicate `continuous_on(F, a, b)` or
  `C1_on(F, a, b)`, so the hypotheses of A11 cannot be written.
* **No derivative of an arbitrary function.** `change(formula, rates)` is the chain rule for a
  *formula* in unknowns whose relevant unknowns carry declared rates. It cannot say `F'(c)` for
  an `F` given only as a `C^1` function.
* **No supremum over an interval.** `sup |F'|` has no term former.
* **No existential witness in `(a,b)`.** `exists c in (a,b)` is not a claim the prover searches.

So MVT cannot be stated, and the whole obligation is carried in the companion program as one
named `sorry`, `mean_value_theorem_is_the_open_obligation`, which `--sorries` lists. A `sorry`
is the repo's mark for a step that is not shown, not an axiom and not a case; it stands here for
A11 to A13 exactly, and for nothing smaller. This agrees with the ledger rows, which mark all
three BLOCKER with "NONE: no MVT construct".

`lasts` and `gronwall` are not a substitute. They take a *declared* rate `(g, r)` and propagate
a bound `r <= M` given `throughout`; they prove "the change over a step is at most `M L`" from
the *rate bound*, never that a `C^1` function has a mean value, and never that a zero derivative
makes a function constant. [h4-k7-clock-calculus-base](h4-k7-clock-calculus-base.md) uses them
for exactly the propagated inequality; the equality and the constancy stay in its named base.

## 3. The precise missing certificate

One rule would carry A11 to A13. To state it the language first needs three term formers, and
then one certificate:

**Syntax the rule presupposes** (a language extension, not a proof rule):

1. a function term `fun(F, a, b)` for a real-valued (or `R^n`-valued) `C^1` function on `[a,b]`;
2. a derivative term `F'` and an evaluation `F'(c)`;
3. the predicates `continuous_on(F, a, b)`, `differentiable_on(F, a, b)`, and a bounded-supremum
   term `M` with `sup_abs_derivative(F, a, b) <= M`.

**The certificate (scalar and vector).** Given `continuous_on(F,a,b)`, `differentiable_on(F,a,b)`,
and `a < b`, it produces a witness `c` with `a < c < b` and the equality
`F'(c) (b - a) = F(b) - F(a)`. The vector form produces the same witness applied along the
displacement direction and yields `|F(b) - F(a)| <= M (b - a)` with `M = sup |F'|`. These are
one rule, stated once, in `certificates.py` with its tests and an ADR, as the repo's rule
requires for a new rule of proof.

**What is then machine algebra, not a new rule.** From the witness and `|F'(c)| <= M`, the two
consequences follow by linear algebra alone. That algebra is checked here, in the companion
program, under the equality as an explicit `given`. So no second certificate is needed for A12
or A13: they are consequences of the one MVT rule.

The certificate is a true theorem. The classical derivation below shows what it rests on. It is
a hand proof, not a chemlean proof, and nothing in the program depends on the sketch; it is here
so that the rule is known sound and so that its hypotheses are the minimal ones.

## 4. The classical proof of the certificate (hand, not machine-checked)

This is the standard soundness argument for the rule of section 3. It is written out so the
reader can see that the missing certificate is not assumed on faith. It is **not** part of what
chemlean checks.

**Fermat.** If `g` has a local maximum or minimum at an interior point `c` of its domain and
`g'(c)` exists, then `g'(c) = 0`. For a maximum, `(g(c+h) - g(c))/h <= 0` for `h > 0` and
`>= 0` for `h < 0`; both one-sided limits exist and equal `g'(c)`, so `g'(c) <= 0` and
`g'(c) >= 0`.

**Extreme value.** A continuous real function on a closed bounded interval attains a maximum and
a minimum (the extreme value theorem). This is the other analytic primitive; a prover that adds
MVT as a single rule does not need it separately, because MVT is the rule.

**Rolle.** Let `g` be continuous on `[a,b]`, differentiable on `(a,b)`, with `g(a) = g(b)`. By
the extreme value theorem, `g` attains a maximum `Mx` and a minimum `mn`. If `Mx = mn`, then `g`
is constant and `g'(c) = 0` for every `c` in `(a,b)`. Otherwise one of `Mx, mn` differs from the
common endpoint value, so it is attained at some `c` in `(a,b)`; by Fermat, `g'(c) = 0`.

**MVT.** Let `F` be continuous on `[a,b]` and differentiable on `(a,b)`, with `a < b`. Put
`L = (F(b) - F(a))/(b - a)` and `g(x) = F(x) - F(a) - L (x - a)`. Then `g` is continuous on
`[a,b]`, differentiable on `(a,b)`, and `g(a) = 0 = g(b)`. Rolle gives `c` in `(a,b)` with
`g'(c) = 0`, i.e. `F'(c) = L = (F(b) - F(a))/(b - a)`. This is A11, and it is the certificate.

**A12.** Let `F` be `C^1` on an interval `I` and `F' = 0` on `I`. For any `x < y` in `I`, apply
MVT on `[x,y]`: there is `c` in `(x,y)` with `F(y) - F(x) = F'(c)(y - x) = 0`. Since every pair
of points has equal values, `F` is constant on `I`.

**A13, scalar.** Let `F` be `C^1` on `[a,b]`, `a < b`, and `sup_{[a,b]} |F'| <= M`. For any
`x < y` in `[a,b]`, MVT gives `c` with `F(y) - F(x) = F'(c)(y - x)`, so
`|F(y) - F(x)| = |F'(c)| (y - x) <= M (y - x)`. With `x = a`, `y = b` this is A13. (`M >= 0`
since it bounds `|F'|` from above on a nonempty interval.)

**A13, vector.** Let `F = (F_1, ..., F_n)` be `C^1` on `[a,b]` with Euclidean norm `|.|`, and
`sup |F'| <= M` where `|F'|` is the Euclidean norm of the derivative. Let `w = F(b) - F(a)`. If
`w = 0` the claim is `0 <= M (b - a)`, true for `M >= 0`, `b > a`. Otherwise put
`u = w / |w|`, a unit vector, and apply the scalar MVT to `t -> u . F(t)`: there is `c` with
`u . (F(b) - F(a)) = (u . F)'(c) (b - a) = u . F'(c) (b - a)`. By Cauchy-Schwarz,
`u . F'(c) <= |u| |F'(c)| = |F'(c)| <= M`. Also `u . w = |w| >= 0`. Hence
`|w| = u . w <= M (b - a)`, which is the vector A13. This uses only the scalar certificate, one
more reason the two forms are one rule.

## 5. What the companion program checks

[h5-mech-k7-a11.chem.py](h5-mech-k7-a11.chem.py) has ten theorems, all exact, and `--sorries`
lists exactly one of them. The open obligation is carried by:

* `mean_value_theorem_is_the_open_obligation` -- the named `sorry` for A11 to A13. This is the
  whole obligation, not a reduction and not a special case.
* `there_is_no_function_or_derivative_name_to_call` -- machine-witnesses that no surface name
  denotes a derivative, continuity, a supremum or a function type.
* `change_echoes_a_declared_rate_and_derives_no_mean_value` -- `change(F, [(F, d)]) == d`, the
  circular step: declaring `F' = d` is assuming the slope the certificate would supply.

Each of the seven remaining theorems takes the certificate's conclusion -- the MVT equality, or
its slope bound or rate form -- as an explicit `given`:

* `zero_slope_gives_equal_values` -- A12 per pair: `F(b) - F(a) = d (b - a)` and `d = 0` give
  `F(b) = F(a)`.
* `zero_slope_gives_constant` -- A12 at two arbitrary pairs, each pair with its own witness
  slope `d1`, `d2`; both set to zero give `F(b) = F(a)` and `F(y) = F(x)`. The two slopes are
  not forced equal, because the certificate's witness differs from pair to pair.
* `scalar_mean_value_inequality` -- A13 scalar, both signs, i.e. `|F(b) - F(a)| <= M (b - a)`
  from `|d| <= M` and `b > a`.
* `mean_value_inequality_of_a_declared_rate` -- the same algebra in the `(rate, bound, length)`
  shape the clock's `lasts`/`gronwall` steps consume, proved without them so the inequality is
  not hidden in a rate rule.
* `vector_mean_value_inequality_norm_step` -- A13 vector, the norm step, with the dimension left
  abstract: from `sq = s^2`, `s >= 0`, `s <= M L` and `M, L >= 0`, get `sq <= (M L)^2`. No
  coordinate appears, so this step is the same for every dimension.
* `vector_mean_value_inequality_in_three_dimensions` -- the norm step with its two abstract
  numbers filled in for R^3: `|w|^2 = w1^2 + w2^2 + w3^2` and `s = u . w` along the unit
  displacement. R^3 is the three-body dimension; the change to another `n` is join M4.
* `zero_vector_slope_gives_zero_displacement` -- A12 for a vector `F`: a zero squared norm of
  the displacement forces every component to zero, which with the scalar A12 on each component
  makes the vector displacement zero. The proved direction is the one the conclusion needs, not
  the trivial converse. This is R^3; another `n` is join M4.

These are conditionals. The prover reports them as "resting on assumptions", and the assumption
is the MVT certificate. They do not prove MVT; they show that, once MVT is a rule, A12 and A13
follow with no further analysis. The obligation of section 1 therefore remains **open**.

## 6. Sources, read or not

* [K7-MICRO-LEDGER](K7-MICRO-LEDGER.md) rows K7-A11, A12, A13, and
  [MECHANICAL-PROGRESS](MECHANICAL-PROGRESS.md) section 6 item 2: **read**; the obligation and
  the certificate name come from there.
* [h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md) sections
  3.5, 7, 8: **read**; these are the uses of A12 and A13 in the clock.
* [h4-k7-clock-calculus-base](h4-k7-clock-calculus-base.md): **read**; it shows the propagated
  inequality is a `gronwall`/`lasts` step while the equality and constancy stay in its base.
* `docs/specs/language.md`, `every-case.md`, `growth.md`, and the source of `change`, `lasts`,
  `gronwall` in `src/chemlean/prover.py`: **read**, to confirm the absence of a function type,
  continuity, derivative of an arbitrary function, and supremum.
* No paper was read, and nothing rests on one. No float run is used.

## 7. What closes, and what stays open

* **Closed (machine-checked, conditional on the certificate).** All the algebra from the MVT
  equality to A12 and A13, scalar and vector, including the vector norm step and the rate-shape
  used by the clock. The norm step itself is dimension-free; its instantiation is R^3, and the
  step to another `n` is join M4. These seven theorems carry no `sorry`; the program's one
  `sorry` is the obligation itself.
* **Open (the obligation).** The mean value theorem itself. It is not expressible in chemlean,
  so it is not proved, refuted, or reduced in the prover. The precise missing rule is the single
  scalar-and-vector MVT certificate of section 3, which needs the function/derivative/continuity
  syntax first. Adding it belongs to chemlean, with tests and an ADR, not to this leaf.

## 8. Checks run

```sh
uv run chemlean three_bodies/leaves/h5-mech-k7-a11.chem.py
uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-a11.chem.py
uv run ruff check three_bodies/leaves/h5-mech-k7-a11.chem.py
uv run ruff format --check three_bodies/leaves/h5-mech-k7-a11.chem.py
```

`chemlean`: `not finished (10 theorems; resting 1 on sorry, 7 on assumptions)`. `--sorries`
lists one theorem, `mean_value_theorem_is_the_open_obligation`, with the text of the obligation.
`ruff check` and `ruff format --check`: pass. The "assumptions" are the MVT equality supplied as
`given`; they are not extra axioms of the prover, and they are the open obligation. The one
`sorry` is A11 to A13 itself.
