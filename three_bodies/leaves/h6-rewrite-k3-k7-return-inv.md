# h6-rewrite-k3-k7-return-inv: the exact reciprocal form of the lifted-angle rate

Rewrite of the screener-flagged row **K7-RETURN-INV**, formerly
[h5-mech-k3-k7-return-inv](h5-mech-k3-k7-return-inv.md). It proves the hand step between
equations (10) and (12) of [h4-k7-clock-lifted-hit](h4-k7-clock-lifted-hit.md) section 6.1:

    1/theta' <= r/(l - 8 lam r) = u/(l^3 - 8 lam u)  and  d <= u/(l^3 - 8 lam u),

with `d = dt/dtheta`, `u = rho r`, `l^2 = rho > 0`, and `l^3 = rho^{3/2}` exactly. This is the
pointwise majorant that the change-of-variables row [h5-mech-k3-k7-i13](h5-mech-k3-k7-i13.md)
(K7-I13) consumes. That row says the pointwise majorant is sufficient (not necessary) input for
its integral bound. The integral/substitution/periodicity half is a separate open obligation and
is **not** claimed here.

**Status: independently strict.** Every step is one `show` in chemlean's own prover, for arbitrary reals, with
exact rational numbers. There is no `sorry`, no float used as proof, no integral, no FTC, no
trigonometry, no square-root monotonicity rule, and no new prover rule. The program reports
`resting 17 on assumptions` because each theorem takes its hypotheses as `given`; those are the
universal quantifier's antecedent (the parent's equation (5), the remainder bound, and the
definitional identities), not new axioms. The exact statement is a universally quantified
implication and is proved as one.

## Joins made by reading (no program checks these)

1. **Equation (10).** `theta' = l/r + rem` is the parent's exact rate, equation (10) of
   [h4-k7-clock-lifted-hit](h4-k7-clock-lifted-hit.md) section 4. Here it is a hypothesis of
   every theorem: `th == l/r + rem`. The program does not re-derive (10).
2. **The positive-root interface.** `l = sqrt(rho)` because `l > 0` and `l^2 = rho`, hence
   `l^3 = rho^{3/2}`. The program proves `l^3 = rho l` (`l_cubed_is_rho_times_l`); writing that
   as `rho^{3/2}` is the definition of the positive power, not a new inequality. No square root
   of an unknown is taken.
3. **The clock derivative.** `d = dt/dtheta = 1/theta'` when `theta' > 0`. The program proves
   `d = 1/th` from `d th = 1` and `th > 0` (`dtdtheta_is_the_reciprocal_rate`) and uses only
   that identity.
4. **The parent's definitions.** `u = rho r` and `rho = l^2` are hypotheses, exactly as the
   parent defines `u` and `l`.

The remainder bound `rem >= -8 lam` is an input, not a join: the parent's section 5 proves
`|rem| <= 8 lam` (`cauchy_gives_remainder_below_8_lam`). Only the lower half is used. Likewise
the three `[0,7]` bounds below are the parent's equation (5), checked in its section 2
(`drift_constant_is_14_112`, `r_and_ru_bounds`); they are hypotheses here, not new assumptions.

## 1. The exact statement, with quantifiers

For all reals `l, r, lam, rho, u, rem, th, d` with

    l > 0,  r > 0,  lam > 0,  lam <= 1/1000,  rho > 0,
    l^2 = rho,  rho >= 1 - 14.112 lam,  r <= 2.04,
    u = rho r,  rem >= -8 lam,  th = l/r + rem,  th > 0,
    d > 0,  d th = 1,

the conclusion is

    1/th <= r/(l - 8 lam r)   and   1/th <= u/(l^3 - 8 lam u)
    and  d <= u/(l^3 - 8 lam u)
    and  l - 8 lam r >= 99/100 - 1632/100000 = 97368/100000 > 0.

This is theorem `pointwise_return_inv_exact` in the companion program. It is the exact statement
of the row: no case is dropped and no bound is widened. The hypotheses `rho >= 1 - 14.112 lam`,
`r <= 2.04`, `lam <= 1/1000` are the parent's own equation (5); `rem >= -8 lam` is its section 5.
The other theorems in the program isolate each step and check the `r`/`u` equivalence.

The theorem is pointwise in the state variables. The parent's (5) holds at every time in
`[0,7]` (its section 2), so the bound applies at every point of `[0,7]`, not only at an endpoint.
No time index and no interval enters the algebra: the `[0,7]` content is entirely in (5).

## 2. Why the rewrite: the literal wording without `r <= 2.04` is false

With `r` unrestricted, `theta' > 0` does **not** make the lower bound `(l - 8 lam r)/r` positive:
a positive number may sit above a negative lower bound. The exact counterexample is theorem
`literal_wording_is_false_without_the_r_bound`:

    l = 1,  r = 1000,  lam = 1/1000,  rem = 0,  rho = l^2 = 1,  u = rho r = 1000,
    th = 1/1000,  d = 1000.

Every hypothesis of section 1 holds **except** `r <= 2.04`, and

    l - 8 lam r = 1 - 8 = -7 < 0,
    1/th = 1000 > -1000/7 = r/(l - 8 lam r) = u/(l^3 - 8 lam u),
    d = 1000 > -1000/7.

The program checks all of this as exact rational arithmetic, including that `th > 0`,
`rem >= -8 lam`, `d th = 1`, and `lam <= 1/1000` still hold. It is not a float run. So the
literal implication is false, and the parent's `r <= 2.04` supplies the needed bound.
The parent uses the bound only on `[0,7]`, where (5) holds, so the repaired statement is the
parent's intended obligation. Nothing is weakened: the counterexample shows a bound on `r` is
necessary, not that the repaired claim is a special case of a true stronger one.

## 3. The arithmetic of the `[0,7]` constants

From (5), with `lam > 0` and `lam <= 1/1000`:

    rho >= 1 - 14.112/1000 = 985888/1000000 = 0.985888,
    (99/100)^2 = 9801/10000 = 0.980100,      985888/1000000 > 9801/10000,
    l > 0 and l^2 >= (99/100)^2  =>  l >= 99/100,
    8 lam r <= 8 * (1/1000) * (204/100) = 1632/100000 = 0.01632,
    l - 8 lam r >= 99/100 - 1632/100000 = 97368/100000 = 0.97368 > 0.

The program checks the constant equalities as plain assertions at the top and proves
`l >= 99/100` (`l_is_at_least_99_over_100`) and the floor `l - 8 lam r >= 97368/100000`
(`denominator_floor`). The step `l^2 >= (99/100)^2`, `l > 0` therefore `l >= 99/100` is the
positive-root order on squares; it is the only place a square is used, and it is exact order
algebra. No square root of an unknown, and no monotonicity of `sqrt`, is used.

## 4. The proof, step by step, with the theorem names

### 4.1 The reciprocal step is exact (`reciprocal_reverses_on_positives`, `reciprocal_reversal_is_exact`)

For `0 < a <= x`, `1/x <= 1/a`: cross-multiplying by the positive `a x` leaves `a - x <= 0`.
The converse `reciprocal_reversal_is_exact` proves that `1/x <= 1/a` with `x > 0, a > 0` gives
`a <= x`, so the reciprocal reversal is an equivalence on positives, not a lossy bound.

### 4.2 The rate lower bound (`rate_is_at_least_l_minus_8_lam_over_r`)

`(l - 8 lam r)/r = l/r - 8 lam <= l/r + rem = th`, using `rem >= -8 lam` and `r > 0`.

### 4.3 The denominator floor and positivity (`denominator_floor`, `denominator_is_positive`)

Section 3: `l - 8 lam r >= 97368/100000 > 0`. This uses `lam <= 1/1000`, `r <= 2.04`, and
`rho >= 1 - 14.112 lam`, all the parent's (5). The exact floor is strictly above zero, so the
denominator is positive.

### 4.4 The `r` form (`return_bound_r_form`)

By 4.2 and 4.3, `(l - 8 lam r)/r > 0` and `th >= (l - 8 lam r)/r`. Apply 4.1 with
`a = (l - 8 lam r)/r` and `x = th`:

    1/th <= 1/((l - 8 lam r)/r) = r/(l - 8 lam r).

`theta' > 0` is also derived from the same bounds (`theta_rate_is_positive_on_the_window`), so it
is not an extra assumption in the parent's setting; the exact statement still carries it,
matching the row's wording.

### 4.5 The `u` form and the `r`/`u` equivalence (`l_cubed_is_rho_times_l`, `two_forms_cross_multiplied`, `the_two_forms_agree`, `u_denominator_is_positive`, `return_bound_u_form`)

`l > 0` and `l^2 = rho` give `l^3 = rho l = rho^{3/2}`. The cross-multiplied identity

    r (l^3 - 8 lam u) = u (l - 8 lam r),        u = rho r,

is checked without any division. With `l - 8 lam r > 0`,

    r/(l - 8 lam r) = (l^2 r)/(l^3 - 8 lam l^2 r) = u/(l^3 - 8 lam u),

and the `u`-denominator is positive: `l^3 - 8 lam u = l^2 (l - 8 lam r) > 0`. So the `r` form
and the `u` form are the same number, and `1/th <= u/(l^3 - 8 lam u)` follows.

### 4.6 The clock derivative (`dtdtheta_is_the_reciprocal_rate`, `dtdtheta_bound_u_form`)

`d th = 1` and `th > 0` give `d = 1/th`; with 4.5, `d <= u/(l^3 - 8 lam u)`. This is equation
(12) with `d = dt/dtheta` and `rho^{3/2}` written `l^3`.

### 4.7 The exact statement in one place (`pointwise_return_inv_exact`)

The program proves all four conclusions together from the hypotheses of section 1, as one
universally quantified theorem. It does not replace the pointwise step by a paraphrase: the
`r` form, the `u` form, the `d` form, and the exact floor are each shown, in both variables.

## 5. The consumer interface

Equation (12) of [h4-k7-clock-lifted-hit](h4-k7-clock-lifted-hit.md) section 6.1 is

    dt/dtheta <= u/(rho^{3/2} - 8 lam u),     u = rho r.

The program's `dtdtheta_bound_u_form` and `pointwise_return_inv_exact` prove exactly this, with
`rho^{3/2}` written `l^3` and `l^3 = rho l` checked. The next steps of the parent use the
pointwise bound to build the periodic majorant (13)/(14) of section 6.2 and the sharp window
bound (16) of section 6.3. The row [h5-mech-k3-k7-i13](h5-mech-k3-k7-i13.md) (K7-I13) consumes
this pointwise majorant and states that it is sufficient, not necessary, for the integral bound.

**Not claimed.** K7-I13's change of variables, its substitution into the integral, its
periodicity comparison, and every other integral/FTC step (K7-I06..I11) remain open. They are
different rows and require analytic rules chemlean does not have; this leaf does not state them,
does not assume them, and does not use an integral. The separate integral half is not weakened or
quietly dropped: it is outside this row's exact statement.

## 6. Sources, and whether they were read

* [h5-mech-k3-k7-return-inv](h5-mech-k3-k7-return-inv.md) and
  [h5-mech-k3-k7-return-inv.chem.py](h5-mech-k3-k7-return-inv.chem.py): **read in full**. This
  rewrite keeps its honest counterexample and exact arithmetic, and makes the exact quantitative
  floor and the combined consumer statement explicit.
* [h4-k7-clock-lifted-hit](h4-k7-clock-lifted-hit.md): **read** in sections 2, 5, 6.1, 6.2 and
  6.3. Equation (10), the remainder bound `|rem| <= 8 lam`, the `[0,7]` estimates (5), and
  equation (12) are its.
* [h5-mech-k3-k7-i13](h5-mech-k3-k7-i13.md): **read** for the consumer's exact use of the
  pointwise majorant and for its statement that the majorant is sufficient, not necessary.
* [h5-mech-k3-f2-unsquared](h5-mech-k3-f2-unsquared.md): **read** for the positive-root/squared
  interface device that avoids a square-root monotonicity rule.
* `docs/specs/language.md`, `docs/specs/every-case.md`, `docs/specs/cases.md`,
  `docs/specs/certificates.md`: **read** (the `unknown`/`given`/`show` fragment, what `using`
  does, and what the prover certifies).
* No paper is quoted and nothing rests on an unread source.

## 7. Honest boundary

This leaf closes the reciprocal step (12) exactly, in both the `r` and `u` forms and in the
`dt/dtheta` form, under the parent's own `[0,7]` hypotheses and remainder bound. It does not
re-derive the parent's `(5)`, its remainder bound, or equation (10); those are the stated inputs
(dependency rows), and they are not new assumptions of this leaf. It does not close K7-I13 or any
integral/FTC row. The proof is exact rational order algebra; no float is used as proof, and no
`exact` number is a measurement.

## 8. Checks run

In `worktrees/h-polar-leaves`:

```sh
uv run chemlean three_bodies/leaves/h6-rewrite-k3-k7-return-inv.chem.py
uv run chemlean --sorries three_bodies/leaves/h6-rewrite-k3-k7-return-inv.chem.py
uv run ruff check three_bodies/leaves/h6-rewrite-k3-k7-return-inv.chem.py
uv run ruff format --check three_bodies/leaves/h6-rewrite-k3-k7-return-inv.chem.py
```

Results:

```text
h6-rewrite-k3-k7-return-inv: 1/theta' <= r/(l - 8 lam r) = u/(rho^{3/2} - 8 lam u), with
l - 8 lam r >= 97368/100000; false without r <= 2.04
three_bodies/leaves/h6-rewrite-k3-k7-return-inv.chem.py: ok (6 assertions, 18 theorems;
resting 17 on assumptions)
```

`--sorries` prints the same `ok` line and lists no sorry. `ruff check` passes and
`ruff format --check` reports the file already formatted. The 17 "resting on assumptions" are the
`given` antecedents of the theorems, not axioms; each `given` block carries an exact `example`
so the hypotheses are consistent and not vacuous.
