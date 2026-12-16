# r3-k2-graph-exp-small-drift-in-nf-chart. The drift of the return map in the normal-form chart

Round 3 leaf, kind new-math. It serves `r3-k2-graph-decision-relative-hypothesis`. Program:
[r3-k2-graph-exp-small-drift-in-nf-chart.totum.py](r3-k2-graph-exp-small-drift-in-nf-chart.totum.py)
(12 theorems, 3 `sorry`: E1, E2, E3).

**Verdict: reduced. Not proved.** The statement is not false, but it is mis-shaped in three places
(section 1), and it is not a theorem I can show. It follows from three named statements (E1, E2, E3,
section 2) by exponent arithmetic that is checked (section 3). One of the three, E2, is not a
technicality: without it the lemma is false in a model that area preservation allows (section 4).

## Joins by reading, and sources

- **r2-g6c-h64-no-crossing-exclusion.md**, sections 3 to 6 (S4, S5). **Read.** S5 is the drift
  `s_c <= Cs p^-5 exp(-(b0 - a)/p^3)` per circuit, "source: note 185 (6)". It is a *named open
  statement* there, not shown.
- **r2-g2-joint-regime-d-equals-p-to-s.md**, sections 0, 4, 5, 6, 8, 9. **Read.** Gives E1 and E3 as
  conditional results, resting on CH, AVG, MOD-est, CMP-k, CHART-centering, NF-ham. I did not
  re-check them. Everything below is conditional on them.
- **r3-k2-graph-decision-relative-hypothesis.md**, sections 3, 4, 6. **Read.** Source of Lemma S
  (`M N <= 1/12`, `N` the C^1 norm of `(e1, e2)`), the constant-drift model, the area-preservation bound.
- **r3-k2-graph-exp-threshold-arithmetic.md**, sections 1 to 3. **Read.** The arithmetic of
  `a < 2 b0/5` is taken from there and not redone, except in section 3 below with new constants.
- **Note 185** (1), (6): **quoted via the r2 leaves, not re-read.** **Note 52, Neishtadt 1984: not read.**
  Nothing rests on them.
- **Hand joins of this leaf:** (J-units) `j = t/d` costs one factor `d^-1` and `d` per `j`-derivative
  in favour; (J-loss) every row of the C^5 comparison error, in particular the `j` row, loses at most
  `d^(-5/2-5)`, the worst loss r2-g2 section 6 states for the lambda row. (J-flux) the return map of the
  Hamiltonian flow on the section is exact for the form `j dlambda`. None is shown.

## 1. What is wrong with the statement as posed

1. **"`b0` independent of `d`" is fine, but `b0` is not "the" `b0`.** The rate that the averaging
   gives is a number `c0` (r2-g2 section 4: `exp(-c0/p^3)`, free of `d`). The lemma's `b0` and the
   cutoff `a` are linked: `b0 = c0 - (q - 1) a - eps` (section 3). So `b0` depends on `a`, and the
   lemma cannot fix `b0` first and choose `a` after. In H6 the cutoff is `a = (rate)/(B+J+11)`
   with the rate `c0`; the `b0` of the lemma is smaller than that rate. The two uses of the symbol
   `b0` must be told apart.
2. **The `-a` in `b0 - a` is the factor `d^-1` of the `j` unit** (`t/d`), by (J-units). That answers
   the question the arithmetic leaf left open (its S1). It is a reading, not a proof.
3. **"`C^5` in lambda" is not enough.** Lemma S needs the `j`-derivative of `e2` too (`N` is the C^1
   norm in both variables). A `j`-derivative differentiates the lambda-orbit along the arc, and that
   brings the twist, `M ~ p^-3 d^(-3/2)`, times the remainder. So the honest norm is the full `C^5`,
   and its loss is a power of `d`, not "none". The lemma as written, with no `d` in `Cs p^-5`, is
   obtained only after the power loss is absorbed into the exponent (section 3). It is true in that
   form if E1, E2, E3 hold, and it is not what the mechanism gives literally.
4. **It speaks of `e2` only.** Lemma S needs `N = max(e1, e2)` in C^1. `e1` is the lambda row, which has
   the larger loss (`d^(-5/2-k)` in C^k). Section 3 checks that the same `a` also covers `e1`.

## 2. The three statements it reduces to

Notation: `y = p^-3`, `q = 17/2`, `exp(-a y) <= d <= d0`, `0 < p < p1`.

> **E1 (exponential remainder, d-free rate).** In the normal-form chart of the lambda clock, the
> remainder of the slow field after `n ~ p^-3` Newton steps is `|R| <= C p^3 exp(-c0 y)`, on a strip
> of mass-only width, with `c0 > 0` independent of `d`.

Source: r2-g2 section 4, given CH and AVG. Conditional there. A `sorry` here.

> **E2 (no drift in the normal form).** The normal-form field has no `j` component: the return map
> of the normal form is `(lambda + omega0(j), j)`.

Source: NF-ham of r2-g2 section 9. There it is **open**: the Newton scheme there gives *some*
lambda-free drift `Fhat_n`. A `sorry`. Section 4 shows why it cannot be dropped. An alternative
route is (J-flux), section 5.

> **E3 (comparison, power loss only).** The return map of the real field and that of the normal field
> differ, in the `C^5` norm in `(lambda, j)` and in `j` units, by at most `C p^-m d^(-q)` times the
> remainder, `m` fixed.

Source: r2-g2 section 6 (CMP-k with MOD-est: loss `d^(-5/2-k)` per `C^k`, no loss growing with `n`).
Without the module property (MOD-est) the Gronwall factor is `exp(C n p^3 d^(-5/2))`, a double exponential at
`d = exp(-a y)` (r2-g2 section 8, item 2). So **E3 is exactly where the module property is
needed**. A `sorry`. The value `q = 17/2 = 1 + (5/2 + 5)` is by (J-units) and (J-loss).

## 3. The reduction. Shown, given E1 to E3

**Claim.** Assume E1, E2, E3 with `c0`, `m`, `q = 17/2`. Let `0 < a < 3 c0/40`. Put
`b0 = 3 c0/4 - 15 a/2`. Then `b0 > 0`, `a < 2 b0/5`, and there is `Cs` with, for all `d` in the range,

    ||e2||_{C^5} <= Cs p^-5 exp(-(b0 - a)/p^3),    M ||e2||_{C^5} <= 1/12 for small p.

**Proof.**

1. By E1, E2, E3, `||e2|| <= C p^(3-m) d^(-q) exp(-c0 y)`.
2. `d >= exp(-a y)` gives `-q log d <= q a y`, so `d^(-q) <= exp(q a y)`
   (`the_floor_in_d_turns_the_power_loss_into_an_exponent`; `exp` monotone, textbook).
3. So `||e2|| <= C p^(3-m) exp(-(c0 - 17a/2) y)`.
4. The prefactor `p^(3-m) = y^((m-3)/3)` is at most `C_eps exp(eps y)` (series of exp, textbook, as in
   the arithmetic leaf). Take `eps = c0/4`. Then `||e2|| <= C' exp(-(c0 - 17a/2 - c0/4) y)`.
5. `c0 - 17a/2 - c0/4 = b0 - a` for `b0 = 3 c0/4 - 15 a/2` (`the_chosen_b0_gives_the_right_rate`).
   Since `p < 1`, `p^-5 >= 1`, so `Cs = C'` works.
6. `a < 3 c0/40` is exactly `a < 2 b0/5` with this `b0`, and it implies `b0 > 0`
   (`a_below_three_fortieths_of_c0_gives_a_below_two_fifths_of_b0`, and the converse
   `the_condition_is_exactly_a_below_three_fortieths_of_c0`).
7. The twist: `M <= C0 p^-3 d^(-3/2) <= C0 p^-3 exp(3a y/2)`. The net exponent is
   `(b0 - a) - 3a/2 = 3 c0/4 - 10 a > 0` (`the_twist_times_the_drift_has_net_exponent...`). The last step
   (a positive net exponent beats `p^-8`) is the textbook step of the arithmetic leaf (its `sorry`). QED.

**The same `a` covers `e1` at C^1.** The lambda row loses `d^(-5/2-1) = d^(-7/2)` in C^1, so `M N` carries
`d^(-5)` and needs `c0 > 5a` (`the_e1_row_at_c1_needs_only_c0_above_five_a`), which `a < 3c0/40` gives.

**Compatibility with the H6 cutoff.** If `a = c0/N` with `N = B + J + 11`, then `a < 3c0/40` holds when
`N >= 14` (`the_h6_cutoff_a_equals_c0_over_N_is_admissible_when_N_is_at_least_14`). Since `B + J >= 3`
(indeed `J > k + 6`), it does. The cutoff of H6 is not in the way. The binding reading is that `a`
is small against `c0`, a *fixed* number, which is what H6 already does.

**The C^4 route (Lemma D (iv), `M^32`)** is not covered: it needs `c0` above about `49 a + q a`, i.e.
a smaller `a`. Not worked out here.

## 4. E2 cannot be dropped. Shown (algebra, and the model of the decision leaf)

Suppose the normal-form return map is `(lambda + omega0(j), j + c(j))`, lambda-free, area preserving.
Its Jacobian is `[[1, omega0'], [0, 1 + c']]`, determinant `1 + c'`
(`a_lambda_free_area_preserving_map_has_a_constant_drift`). So area preservation forces `c' = 0`,
that is `c` is a **constant**. It does **not** force `c = 0`.

By the decision leaf, section 3 (N1): a constant drift `s` with `m s > 1/4` breaks claim (c) of the shear
chart, and `M` is as large as `exp(3a y/2)`. So if `c` is only `O(p^k)`, the lemma is false.
So E1 plus area preservation does **not** give the lemma. The oscillating part of `e2` is small
(E1, E3). The *mean* drift is a separate input, E2. This is the point the task text calls "the
substance of the gap", and it is sharper than the task says: it is not only an averaging estimate.

## 5. Two routes to E2, neither shown

* **(NF-ham).** Build the normal form with a Lie (Hamiltonian) scheme for the lambda-clock
  Hamiltonian `K = (H - E) f/(1 + delta_l/n)` on `{K = 0}`. Then `j' = -dK_nf/dlambda = 0`, since `K_nf`
  is lambda-free. The module identity for this scheme is the Poisson one of r2-g2 section 5. The
  estimates are not written (r2-g2 section 9).
* **(J-flux).** If the real return map is exact for `alpha = j dlambda` (zero flux), then along
  `j = j0` the integrand of `G^* alpha - alpha` is `e2 + j0 e1_lambda + e2 e1_lambda`
  (`the_flux_integrand_of_the_return_map_expands_as_...`). Its lambda-mean is zero, and `e1_lambda` has mean zero
  (periodic), so `mean_lambda e2 = -mean_lambda (e2 e1_lambda)`, **quadratic in `N`**. A non-exact
  chart that preserves area and the ends of the cylinder does not change the flux. This route gives
  the mean of `e2` as `O(N^2)`, with `N` including `e1`. It is then small as `N`, which E1 and E3
  make exponentially small, but with the loss `d^(-7/2)` of `e1`: fine in the arithmetic of section
  3 (`c0 > 5a` was shown) provided that the oscillation, not only the mean, is handled by E1 to E3.
  Whether (J-flux) holds for the section `theta = pi` patched with `theta = 0` is not checked.

So E2 is either NF-ham (open in r2-g2) or J-flux (a hand join, not examined). One of them is needed.

## 6. The patching of the two sections

The statement says "the section `theta = pi` patched with `theta = 0`". In r2-g2 section 6 the change
of section costs "d-free factors plus the same lambda-row powers", and the rate of crossing is
`1 + O(p^3)`. I take that as part of E3 and did not examine it. If the section `theta = pi` is crossed
where the arc field has the other branch (`u` large, not small), nothing worse than at `theta = 0`
is expected, but that is not shown. It is a join of E3.

## 7. What is shown, what is not

**Shown (program, linear arithmetic):** the exponent bookkeeping of section 3: `a < 2 b0/5` iff
`a < 3 c0/40` for `b0 = 3 c0/4 - 15 a/2`; the net exponent `3 c0/4 - 10 a`; the cutoff `N >= 14`; the
`e1` row at C^1; the determinant of the lambda-free map and the flux integrand.

**Not shown (named `sorry`, `--sorries`):**

- **E1** exponentially small remainder, rate `c0` free of `d` (needs CH, AVG of r2-g2).
- **E2** no `j` drift in the normal form (NF-ham or J-flux).
- **E3** the comparison with power loss only (MOD-est, CMP-k, patching).

Also not shown: the textbook `exp(y) >= y^N/N!` used in steps 4 and 7 (a `sorry` in the arithmetic
leaf, not repeated here), the exponent `q = 17/2` (J-units, J-loss), and the sharp `d`-power of the
`j`-derivative of the real return map (the twist `d^(-3/2)` per derivative may be more favourable than
the `d^(-5/2-k)` I used; nothing here needs it).

## 8. Corrected statement

> **Lemma (corrected).** Assume E1 (rate `c0`), E2, E3 (`q = 17/2`). Let `0 < a < 3 c0/40`,
> `b0 = 3c0/4 - 15a/2`. Then there are `p1 > 0` and `Cs` independent of `d` with
> `||e2||_{C^5} <= Cs p^-5 exp(-(b0 - a)/p^3)` for `0 < p < p1`, `exp(-a/p^3) <= d <= d0`, and
> `M ||e2||_{C^5} <= 1/12`.

It is not an independent theorem. It is E1 + E2 + E3 plus arithmetic. For the parent leaf the open
statement `the_real_return_map_satisfies_the_relative_hypothesis` is thereby replaced by E1, E2, E3,
of which E1 and E3 are the r2-g2 statements CH/AVG and MOD-est/CMP-k, and E2 is NF-ham.

Run: `uv run totum three_bodies/leaves/r3-k2-graph-exp-small-drift-in-nf-chart.totum.py` prints
"not finished (12 theorems; resting 3 on sorry, 5 on assumptions)". `--sorries` lists E1, E2, E3.
No test suite and no ruff were run, as instructed.
