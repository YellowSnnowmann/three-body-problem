# h5-mech-k3-k7-return-inv: the reciprocal form of the lifted-angle rate

Serves **k7-clock**, ledger row **K7-RETURN-INV**. It is the hand step between equation (10) and
equation (12) of [h4-k7-clock-lifted-hit](h4-k7-clock-lifted-hit.md) section 6.1: from
`theta' = l/r + rem` with `rem >= -8 lam`, derive the reciprocal bound

    1/theta' <= r/(l - 8 lam r) = u/(rho^{3/2} - 8 lam u),    u = rho r,

so that `dt/dtheta <= u/(rho^{3/2} - 8 lam u)`. The parent states the resulting
`sup dt/dtheta <= 2.077206` but never derives this step; the old gap was the whole implication.

**Status: proved-conditional, with a correction to the wording.** The implication is *not* true
from the hypotheses exactly as the row words them. `theta' > 0` alone does not make the
denominator `l - 8 lam r` positive, and the counterexample is exact (section 2). The parent's
section 2 supplies three bounds that the hand step silently used, and with them the implication
is true. This leaf proves the exact implication with those parent bounds as explicit hypotheses
(`given`), in both the `r` form and the `u` form, with no `sorry` and every number an exact
rational. It does not re-derive the parent's bounds; they are the supplied dependency. It does
not weaken the claim the parent uses: section 6.1 applies the bound only on `[0,7]`, where the
three bounds hold.

## 1. The obligation, and where it sits

The parent (section 4) derives the lifted-angle rate

    theta' = l/r + [ X (l'y + l B) + Z rho' r ] / e^2 =: l/r + rem,                       (10)

with `l = sqrt(rho) > 0`, `rho = 2/r - |u|^2`, `r = |q| > 0`, and the remainder bounded by
`|rem| <= 8 lam` (section 5 of the parent, `cauchy_gives_remainder_below_8_lam`). Section 6.1
then writes `theta' >= l/r - 8 lam = (l - 8 lam r)/r` and concludes

    dt/dtheta <= u/(rho^{3/2} - 8 lam u),    u = rho r.                                   (12)

The step claimed is:

    l > 0,  l^2 = rho > 0,  r > 0,  u = rho r,  theta' = l/r + rem,  rem >= -8 lam,
    theta' > 0   =>   1/theta' <= r/(l - 8 lam r).

(Only the lower half `rem >= -8 lam` of the parent's absolute bound is needed; it is supplied
here as a given, not re-derived.)

## 2. The wording is missing a hypothesis, and here is the exact counterexample

`theta' > 0` and `theta' >= (l - 8 lam r)/r` do **not** make `(l - 8 lam r)/r` positive. A
positive number can sit above a negative lower bound. Take

    l = 1,  r = 1000,  lam = 1/1000,  rem = 0.

Then `l > 0`, `rho = l^2 = 1 > 0`, `u = rho r = 1000`, `rem = 0 >= -8/1000 = -8 lam` (and also
`|rem| <= 8 lam`, so this meets the full two-sided bound as well), and

    theta' = l/r + rem = 1/1000 + 0 = 1/1000 > 0.

But `l - 8 lam r = 1 - 8 = -7 < 0`, so

    1/theta' = 1000 > -1000/7 = r/(l - 8 lam r).

So the literal implication is false: the reciprocal reverses the order only when the lower bound
is positive. The parent's section 6.1 proves that positivity by its own numbers — its sentence
"Both numerator and denominator are positive on `[0,7]`" cites `rho^{3/2} >= 1 - A_MAX` and
`8 lam u <= 16 lam` — and the hand step between (10) and (12) is valid only there. Re-deriving
the step without those bounds would be stating a false theorem, which the project forbids.

## 3. The bounds the parent supplies, and the repaired claim

On `[0,7]` the parent's section 2, equation (5), gives

    |rho - 1| <= 14.112 lam,   r < 2.04,   and hypothesis (H1) gives   lam <= 1/1000.     (5')

These are taken here as `given`. From them:

* `l > 0` and `l^2 = rho >= 1 - 14.112 lam >= 1 - 0.014112 > 0.9801 = (99/100)^2`, so
  `l >= 99/100`.
* `8 lam r <= 8 * (1/1000) * (204/100) = 1632/100000`.

Hence `l - 8 lam r >= 99/100 - 1632/100000 = 97368/100000 > 0`. This is
`denominator_is_positive` in the
program, an exact rational check with `using=[l - 99/100]`.

The repaired exact claim, proved in the program:

    l > 0, l^2 = rho > 0, r > 0, u = rho r, rho >= 1 - 14.112 lam, r <= 2.04,
    lam <= 1/1000, rem >= -8 lam, theta' = l/r + rem, theta' > 0
      =>  1/theta' <= r/(l - 8 lam r)  and  1/theta' <= u/(l^3 - 8 lam u),

where `l^3` is `rho^{3/2}` exactly (section 4.5). This is the statement section 6.1 uses.

## 4. The proof, step by step, with the program's names

### 4.1 The rate is at least `(l - 8 lam r)/r` (`rate_is_at_least_l_minus_8_lam_over_r`)

`(l - 8 lam r)/r = l/r - 8 lam <= l/r + rem = theta'`, using `rem >= -8 lam` and `r > 0`
(division by a positive). Pure algebra; `show` checks it with the definition of `theta'` given.

### 4.2 The denominator is positive (`denominator_is_positive`)

As in section 3: `l >= 99/100`, `8 lam r <= 1632/100000`, so
`l - 8 lam r >= 99/100 - 1632/100000 > 0`. Exact arithmetic, no float.

### 4.3 Reciprocals reverse the order on positives (`reciprocal_reverses_on_positives`)

For `0 < a <= x`, `1/x <= 1/a`. Cross-multiplying by the positive `a x` leaves `a - x <= 0`.
This is the one analytic fact of the step; `show(..., using=[x - a])` proves it for arbitrary
unknowns.

### 4.4 The `r` form (`return_bound_r_form`)

By 4.1 and 4.2, `(l - 8 lam r)/r > 0` and `theta' >= (l - 8 lam r)/r`. Apply 4.3 with
`a = (l - 8 lam r)/r` and `x = theta'`:

    1/theta' <= 1/((l - 8 lam r)/r) = r/(l - 8 lam r).

The `show` call uses the hint `using=[l - 99/100]`, the square that lets the prover see
`l - 8 lam r > 0`; the gap it fills is exactly 4.2.

### 4.5 The `u` form, and why `l^3 = rho^{3/2}` (`return_bound_u_form`, `the_two_forms_agree`)

Because `l > 0` and `l^2 = rho`, `l = sqrt(rho)` and `l^3 = rho^{3/2}`. Multiply numerator and
denominator of `r/(l - 8 lam r)` by `l^2 = rho`:

    r/(l - 8 lam r) = (l^2 r)/(l^3 - 8 lam l^2 r) = u/(l^3 - 8 lam u),   u = rho r.

`the_two_forms_agree` checks this identity with `using=[rho - l^2, u - rho r]`; the program then
states the bound directly in the `u` form. The notation `rho^{3/2}` is written `l^3` because
chemlean has no exact symbolic power `3/2` of an unknown; the identity above is the translation.

### 4.6 `dt/dtheta` (`dtdtheta_bound_u_form`)

`theta' > 0`, so `d = dt/dtheta = 1/theta'` is the reciprocal. The program introduces `d` with
`d * theta' = 1` and `d > 0` and proves `d <= u/(l^3 - 8 lam u)`. That is the parent's (12).

## 5. What is checked, what is supplied, and the joins

The program checks, for symbolic unknowns with exact rational coefficients:

* `reciprocal_reverses_on_positives`: the order reversal;
* `rate_is_at_least_l_minus_8_lam_over_r`: `theta' >= (l - 8 lam r)/r`;
* `denominator_is_positive`: `l - 8 lam r > 0` from the parent's bounds;
* `return_bound_r_form` and `return_bound_u_form`: the two forms of the bound;
* `the_two_forms_agree`: the `r`/`u` identity;
* `dtdtheta_bound_u_form`: the `dt/dtheta` form, with `d theta' = 1`;
* `literal_wording_needs_a_bound_on_r`: the exact counterexample of section 2.

All of these are `show` steps in chemlean's own prover; every number is `exact`. There is no
`sorry`, and `--sorries` lists nothing.

**Supplied as given (the stated dependency), not proved here:**

* the remainder bound `rem >= -8 lam` (the parent's `cauchy_gives_remainder_below_8_lam`);
* the parent's `[0,7]` bounds `rho >= 1 - 14.112 lam`, `r <= 2.04`, `lam <= 1/1000`.

**Joins made by reading** (no program checks them; each is a definition, not a theorem about the
motion):

* `theta' = l/r + rem` is the parent's equation (10); the program takes it as the definition of
  `theta'` (cross-multiplied or nested as `given`). It does not re-derive (10).
* `l = sqrt(rho)` for `l > 0`, `l^2 = rho`, hence `l^3 = rho^{3/2}`. This is the standard
  positive root, used only to translate notation (section 4.5).
* `dt/dtheta = 1/theta'` when `theta' > 0`; encoded as `d * theta' = 1`.
* `u = rho r` and `rho = l^2` are the parent's definitions.

No paper was read and nothing rests on one. No float is used as proof.

## 6. Sources, and whether they were read

* [h4-k7-clock-lifted-hit](h4-k7-clock-lifted-hit.md): **read** in full. The rate (10), the
  remainder bound of section 5, the `[0,7]` estimates (5), and the step from (10) to (12) of
  section 6.1 are its. The step is the obligation here.
* `docs/specs/language.md`, `docs/specs/every-case.md`, `docs/specs/certificates.md`: **read**
  (the `show`/`given`/`using` fragment and what it can certify).
* Nothing else. No paper is quoted.

## 7. Honest boundary

This leaf discharges the algebraic step between (10) and (12) **in the parent's setting**, and
shows by an exact counterexample that the step is false without the parent's bound on `r`. It
does not re-derive the parent's `[0,7]` bounds or the remainder bound; those remain the parent's
obligations. It is therefore **proved-conditional**: conditional on the supplied remainder bound
and the parent's section-2 estimates, the implication is proved exactly, with no `sorry`, no open
reduction, and no float. Because it takes three numeric hypotheses that the parent's section 2
supplies, the program reports the theorems as resting on assumptions; that is the condition.

## 8. Checks run

In `worktrees/h-polar-leaves`:

```sh
uv run chemlean three_bodies/leaves/h5-mech-k3-k7-return-inv.chem.py
uv run chemlean --sorries three_bodies/leaves/h5-mech-k3-k7-return-inv.chem.py
uv run ruff check three_bodies/leaves/h5-mech-k3-k7-return-inv.chem.py
uv run ruff format --check three_bodies/leaves/h5-mech-k3-k7-return-inv.chem.py
```

`chemlean` prints `h5-mech-k3-k7-return-inv: 1/theta' <= u/(rho^{3/2} - 8 lam u) in the [0,7]
setting; the literal wording without r <= 2.04 is refuted by an exact counterexample` and
`ok (8 theorems; resting 7 on assumptions)`. `--sorries` lists no sorry. `ruff` and format pass.
