# R2-G3. Where the circle is, and why it is a graph

Round 2 leaf, serving Z4 of
[h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md).
Kind: computation. Program:
[r2-g3-circle-location-and-graph-form.chem.py](r2-g3-circle-location-and-graph-form.chem.py)
(12 theorems, one `sorry`: the intermediate value theorem, proved in words below).

**Verdict: proved-conditional, with corrections (round 2 adversarial check: the constants in (T') and the 100/3 threshold were fixed; see 4.1 and 4.2).**

- The lemma as stated (hypotheses (T) and (N) in, strip and graph out) is
  true and fully shown below, up to the textbook intermediate value
  theorem.
- Hypothesis (N) is not derived by "n integer" alone. It is derived if
  the offset `gamma_0` is a free real number. If only the integer `n` is
  free, the bound is `1/2 + 1/40`, and the strip becomes
  `|j - 7/2| <= 0.1525`. Still inside `(3.3, 3.7)`.
- The d bookkeeping is **right**. The twist in `j` is of order
  `p^-3 d^(-3/2)`, as note 185 says. The bound `|d r / d j| >= 10` follows
  from (5) for `p^3 d^(3/2)` small.
- Hypothesis (T), second half, is **not supported** by note 185 (5) over
  the whole range of `d`. See section 4. The scale-free replacement (T')
  does follow from (5), and the lemma holds under (T') with the same
  conclusion.

## Joins by reading, and sources

- **J1 (formula (5)).** `p^3 omega = (K/I^3) (rho/(2 D(t)))^(3/2) (1+O(p^4))`,
  `D = g t`, `t = d j`. Note 185 s4 (5): **read** (the statement and the
  paragraph after it). Its proof (the long derivation) was **not
  re-derived**.
- **J2 (relative error in lambda).** The relative error `O(p^4)` holds with
  its derivatives in `lambda` as well as in `j`. Note 185 says "through
  eight derivatives in j, z". Whether `z` covers `lambda` is **not
  decided by the text I read**. This is an open join.
- **J3 (degree one).** `G` is homotopic to the identity on the cylinder, so
  `lambda_+ - lambda` lifts to a continuous, one-periodic function.
  Note 184 s4: **read in part**. The lift is how `r` is defined.
- **J4 (regularity).** `r` is `C^1` on `B = [2,5] x S^1`. Needed for the
  sign of `d r / d j`. Note 185 s5 (smoothness through eight derivatives):
  **read**.
- **J5 (circle in the band).** The invariant circle of the extended map lies
  in `{|r| <= 1}`. This is the output of the Herman type theorem of note
  184 s4, **quoted**, not shown here. Nothing below proves it.
- The implicit function step is textbook (monotone function of one
  variable, intermediate value theorem). Not a source.

## 1. Setting

`S^1 = R/Z`. On `B = [2,5] x S^1` let `r(j, lambda) = lambda_+ - lambda - n - gamma_0`,
where `lambda_+(j, lambda)` is the lifted first coordinate of `G(j, lambda)` (J3).
So `r = omega(j, lambda) - n - gamma_0`, with `omega` the increment in turns.

Hypotheses of the lemma:

- **(T)** `|r_j| >= 10` and `|r_lambda| <= 1/20` on `B`.
- **(N)** `n` integer, `|r(7/2, lambda)| <= 1/2` for all `lambda`.

## 2. The strip (statement A)

Claim: if `(j, lambda)` is in `B` and `|r(j, lambda)| <= 1`, then `|j - 7/2| <= 3/20`.

Proof.

1. `r_j` is continuous on `B` and never zero (T). `B` is connected. So `r_j`
   has one sign on `B`. Say positive; the other case is `r -> -r`.
2. Fix `lambda`. Then `r(., lambda)` is increasing, and for `j' > j` we have
   `r(j') - r(j) >= 10 (j' - j)` (mean value theorem on `[j, j']`).
3. Put `h = |j - 7/2|`. By step 2, in the right sign,
   `|r(j, lambda) - r(7/2, lambda)| >= 10 h`.
4. By (N), `|r(j, lambda)| >= 10 h - 1/2`.
5. If `|r| <= 1`, then `10 h <= 3/2`, so `h <= 3/20`.

The program checks the arithmetic of 4 and 5
(`the_band_abs_r_at_most_one_has_half_width_three_twentieths`).
In words: `3.35 <= j <= 3.65` on `{|r| <= 1}`. Equivalently, `|j - 7/2| > 0.15`
in `B` gives `|r| > 1`, strictly.

**What is not claimed.** `r` is only controlled on `B`. The set
`{|r| <= 1}` inside `B` is in the strip. Nothing is said about points with
`j` outside `[2,5]`. For the extension `G~` to the whole cylinder (Z4's
other half) this lemma says nothing. It only says that the Herman circle,
if it lies in `{|r| <= 1}` and in `B`, is in the strip.

## 3. The graph (statement B)

Claim: for every continuous `rho: S^1 -> [-1, 1]`, there is a unique
continuous `c: S^1 -> (2, 5)` with `r(c(lambda), lambda) = rho(lambda)`.
Moreover `|c - 7/2| <= 3/20`, so `3.35 <= c <= 3.65`, in particular
`3.3 < c < 3.7`. If `rho` is `L`-Lipschitz, `c` is `(1/200 + L/10)`-Lipschitz.

Proof.

1. Fix `lambda`. `f(j) = r(j, lambda) - rho(lambda)` is continuous and
   strictly increasing on `[2,5]` (section 2, step 2). So at most one zero.
2. Existence. `r(5, lambda) >= r(7/2, lambda) + 15 >= 14.5`, and likewise
   `r(2, lambda) <= -14.5`. Since `|rho| <= 1 < 14.5`, `f(5) > 0 > f(2)`.
   The intermediate value theorem gives a zero `c(lambda)` in `(2,5)`.
   (This is the one `sorry`: `the_circle_graph_exists_by_the_intermediate_value_theorem`.
   The checked arithmetic is in `the_ends_of_the_box_are_outside_the_band`.)
3. Location. `10 |c - 7/2| <= |r(c, lambda) - r(7/2, lambda)| <= |rho| + 1/2 <= 3/2`
   (`the_zero_of_r_minus_rho_is_within_three_twentieths_of_the_middle`).
4. Continuity. Let `u = |c(lambda) - c(lambda')|`, `v = |lambda - lambda'|` (circle distance).
   `r(c(lambda), lambda') - rho(lambda')` equals
   `[r(c(lambda), lambda') - r(c(lambda), lambda)] + [rho(lambda) - rho(lambda')]`.
   It is also `r(c(lambda), lambda') - r(c(lambda'), lambda')`, of absolute
   value `>= 10 u` (step 2 of section 2). With (T) the bracket is `<= v/20`.
   So `10 u <= v/20 + L v`, and
   `u <= (1/200 + L/10) v` (`the_graph_function_is_lipschitz`). Without a
   Lipschitz `rho`, the same chain with the modulus of continuity of `rho`
   gives continuity of `c`.
5. Uniqueness among graphs in `B` follows from step 1.

**Which `rho`?** For the invariant circle `j = c~(lambda)`, put
`rho(lambda) = r(c~(lambda), lambda)`. It is continuous. It lies in `[-1,1]`
exactly when J5 holds. Then `c~` is the `c` above. So Z4's graph form and its
location both follow from J5, (T), (N), and nothing more.

## 4. Checking (T) and (N) against note 185 (5)

### 4.1 The d bookkeeping (good)

By (5), `omega = A (d j)^(-3/2) (1 + e)`, `A = p^-3 (K/I^3)(rho/(2g))^(3/2)`,
`e = O(p^4)`. At fixed `j`:

- `d/dt omega` is of order `d^(-5/2)` (t-twist).
- `d/dj = d d/dt`. So `d/dj omega` is of order `d * d^(-5/2) = d^(-3/2)`
  (`one_factor_of_d_turns_the_t_derivative_into_the_j_derivative`).
- Directly, `omega = A d^(-3/2) j^(-3/2)` and the `j` derivative is
  `-(3/(2j)) omega (1 + O(p^4))` (`the_j_twist_exponent_is_three_halves_at_fixed_j`).

So `|r_j| ~ (3/(2j)) A d^(-3/2) j^(-3/2)`, between `(3/10)` and `3/4` times
`omega`. This is note 185's `p^-3 d^(-3/2)`. The factor `d` is included, and
the exponent is `-3/2`, not `-1/2` and not `-5/2`. For `omega >= 34` on all of `[2,5]` (the exact slope is `(3/(2j) - q) omega >= (3/10 - 1/800) omega`; the earlier `100/3` left out the error `q` and was not enough)
(that is, `p^3 d^(3/2)` below a fixed constant `c_*` depending on
`K, I, rho, g`) we get `|r_j| >= 10` on `[2,5]`
(`the_twist_in_j_is_at_least_ten_when_the_increment_is_large`, now with the error included).
It improves, not worsens, as `d -> 0`. Hence the first half of (T) holds
for `p < p1`, `d <= d0` once J1 is granted.

### 4.2 The lambda bound (not supported over the whole d range)

(5) says the relative error is `O(p^4)`. If J2 holds, `|r_lambda| <= C p^4 omega`.
Here `omega ~ p^-3 d^(-3/2)`, so
`|r_lambda| <= C' p d^(-3/2)`. This is `<= 1/20` only when `d^(3/2) >= 20 C' p`
(`a_fixed_bound_on_lambda_derivative_needs_p_d_to_the_minus_three_halves_small`),
that is `d >= (20 C' p)^(2/3)`. But h5 uses `d` all the way down to
`exp(-a/p^3)`. For such `d` the bound `|r_lambda| <= 1/20` is not
implied, and `r(7/2, lambda)` can wind by many units. Then the oscillation bound that gives (N) with a
constant offset `gamma_0` is not available: only an upper bound on `r_lambda` is
known, so (N) is unproved there. (An earlier draft said it is false; that was
not shown, since a bound from above says nothing about a lower bound.)

So (T) is **ill-posed as stated** on the whole range. The claim still holds
under the scale-free form:

- **(T')** `|r_j| >= m >= 10` (`m` the minimum over `B`) and `|r_lambda| <= kappa m` with `kappa <= 1/200`.

By (5) with J2, `|r_lambda| <= q omega`, `q = C p^4`, and
`|r_j| >= (3/(2j) - q) omega >= (3/10 - q) omega`. So `|r_lambda| / |r_j| <= 4 q`
pointwise once `q <= 1/800` (`the_ratio_of_lambda_to_j_derivative_is_scale_free_and_small`).
This ratio does not depend on `d`.

**Correction (round 2).** (T') compares `r_lambda` with the *minimum* `m` of
`|r_j|` over `B`, not with `|r_j|` at the same point. Since `|r_j|` goes like
`j^(-5/2)`, `max/min` over `[2,5]` is `(5/2)^(5/2) = 9.88`, so take 11 with the
error. Then `|r_lambda| <= 4 q * 11 m = 44 q m`, and `kappa <= 1/200` needs
`q <= 1/10000`, not `1/800`
(`the_lambda_to_j_ratio_against_the_smallest_j_slope_needs_a_factor_eleven`).
This only shrinks `p1`. The factor 11 uses J1 (the `j^(-5/2)` shape of the
leading term), read, not re-derived.

### 4.3 The lemma under (T')

Put `m = min |r_j|` and normalize by `gamma_0` so that `r(7/2, 0) = 0`
(`gamma_0` real, free). Then `|r(7/2, lambda)| <= kappa m / 2 =: s`
(the circle has length 1, so any point is within `1/2` of `0`). The proof of
sections 2 and 3 goes through with `1/2` replaced by `s`, `1` kept as
the band level, and `10` by `m`. The half width is

    h <= (1 + s)/m = 1/m + kappa/2 <= 1/10 + 1/400 < 3/20.

(`the_band_half_width_in_general_is_one_plus_s_over_m`.) For `rho` with
`|rho| <= 1` the graph has `|c - 7/2| <= (1 + s)/m` as well, and
Lipschitz constant `kappa + L/m`. The same ends argument works:
`r(5) >= r(7/2) + 3m/2 >= 3m/2 - s > 1` when `m >= 10`, `s <= m kappa/2`.

Note that with `m` huge the band `{|r| <= 1}` is *thinner*: width `2/m`.
The location needs the offset at only one unit, so large `m` helps.

### 4.4 About "n integer"

If `gamma_0` is a prescribed number (say, fixed to meet a Diophantine
condition in the Herman theorem), only `n` is free. Choose `n` so that
`|r(7/2, 0)| <= 1/2`. Then `|r(7/2, lambda)| <= 1/2 + 1/40` under (T), the
strip is `|j - 7/2| <= 0.1525`, and `3.3 < j < 3.7` still holds. Statement
(N) with exactly `1/2` for all `lambda` is not implied. If `gamma_0` is
free, set `r(7/2, 0) = 0` and (N) holds with `1/40`.

## 5. Result

- Lemma A and B: proved, given (T) (or (T')), (N) (or the weakened form),
  J3, J4, and the intermediate value theorem (textbook, `sorry` in the
  program because chemlean has no real analysis).
- Z4's location `3.3 < c < 3.7`: follows from J5. The `|j - 7/2| <= 0.15` bound
  is sharp for (T) and (N).
- The d bookkeeping `p^-3 d^(-3/2)` in `j`: checked.
- Correction to carry into h5 (Z4 and the F-list): replace `|r_lambda| <= 1/20`
  by (T'), and say that J2 (relative error derivatives in `lambda`) is a
  join by reading. Say that `gamma_0`, not `n`, is what makes (N) work.

## Remaining joins (no program checks them)

J1 (formula (5)), J2 (lambda derivatives of the relative error), J3
(degree one lift), J4 (`C^1`), J5 (circle in `{|r| <= 1}`, Herman).
One `sorry`: intermediate value theorem, shown in words in section 3.
