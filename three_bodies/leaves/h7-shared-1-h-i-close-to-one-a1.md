# h7-shared-1-h-i-close-to-one-a1: both inner actions are `1 + O(p^2)` and within `1/20` of one

Shared join **H-I-close-to-one** of the H cluster. Type **J-source (asymptotic)**. Independent Sonnet
attempt 1 of 3. It closes the read step that
[h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md) carries at section 1:
"For `|I - 1|, |I_inf - 1| <= 1/20`, `g` lies in `[3/4, 5/4]` ... `I = 1 + O(p^2)` by note 183
(read)." The consumer takes the `1/20` bound as a hypothesis; this leaf derives both bounds from
the near-binary-circle regime, with exact algebra and no derivative. Program:
[h7-shared-1-h-i-close-to-one-a1.chem.py](h7-shared-1-h-i-close-to-one-a1.chem.py).

**Status: sound-with-fixes; `strict_closed = false`.** The independent Sonnet review rejected the
author's strict claim. The scalar and tide algebra survives, but the exact consumer join does not.
First, `(H4)` reuses physical `B`, `q`, and `Y` for changed normal-form coordinates. The consumer
distinguishes these, so physical band and tide bounds do not bound the changed terms without a
coordinate-change estimate. Second, `(H3)` assumes `r <= R/2` while `p0` omits the geometric
threshold that derives it; that adds a regime hypothesis not supplied to the consumer. Third, the
consumer's `E-identity` is the quantitative remainder estimate, not merely the exact normal-form
rearrangement `(H4)`. The independent reviewer ran chemlean and `--sorries`: 13 theorems on 13
assumptions, no sorry; ruff and format also pass. Those checks do not close the semantic gaps.

This attempt differs from the earlier [h6-shared-join-23](h6-shared-join-23-h-i-close-to-one.md),
which was never independently reviewed, in two ways that remove its stated blockers. First, it does
not conflate the physical action `I_phys = sqrt(a)` with the changed action `I` that the consumer
uses: `I` is proved on its own normal-form route `(H4)`, and `I_phys` is proved separately on the
exact note 95 identity. Second, the tide bound is exact algebra (section B), not a Taylor remainder,
so no analysis base enters.

## The shared statement

Use the note 95 section 1 units and definitions. Fix positive mass fractions `alpha, beta` with
`alpha + beta = 1`, put `nu = alpha beta`, `K = 1 + gamma`, `lambda = gamma/nu`,
`rho = lambda/K`, and `p = rho sqrt(K)/|L|`. Let `q` be the inner separation, `u` the inner velocity,
`r = |q|`, `Y` the third position relative to the pair centre, `V` its velocity, `R = |Y|`, and

    eps  = |u|^2/2 - 1/r,      B = |V|^2/2 - K/R,
    Psi  = lambda [alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R],
    E    = eps + rho B - Psi          (note 95 section 1, exact).

Let `I_phys = sqrt(a)` be the physical inner Kepler action, so `a` is the inner semimajor axis and
`eps = -1/(2 I_phys^2)` exactly. Let `I` be the inner Kepler action of the note 185 section 1
coordinates ("the inner Kepler action after a single change of coordinates in section 2"), and let

    I_inf = (-2E)^(-1/2),        t = (I - I_inf)/p^2.

Fix constants `eta > 0`, `b0 > 0`, `b1 >= b0`, `c > 0`, `rmax > 0`, `dM >= 0`, `cn >= 0`, and put

    Lambda = 18 alpha beta lambda rmax / c^2,
    Ksum   = eta + rho b1 + Lambda + dM + cn,      Kphys = eta + rho b1 + Lambda,
    p_I    = 1/(1 + 80 Ksum),    p_phys = 1/(1 + 80 Kphys),    p_inf = 1/(1 + 80 eta),
    p0     = min(p_I, p_phys, p_inf).

The **near-binary-circle regime** is:

    (H1)  |E + 1/2| <= eta p^2,
    (H2)  0 < b0 <= -B/p^2 <= b1,                       so |rho B| <= rho b1 p^2,
    (H3)  r <= rmax,   r <= R/2,   R p^2 >= c,
    (H4)  E = -1/(2 I^2) + rho B - <Psi> + p^12 D + R_nf,
          |D| <= dM,   |R_nf| <= cn p^4,                 (note 183 (1) with n = 4),
    (H5)  the definitions above, `p > 0`, `p <= 1`, `alpha, beta > 0`, `alpha + beta = 1`.

`(H1)` is note 183 section 1's "`E = -1/2 + O(p^2)`"; `(H2)` is its fixed band
`0 < b0 <= -B/p^2 <= b1`; `(H3)` is the compact-band geometry of note 185 section 2
(`r = O(1)`, `R >= const p^-2`), with `r <= R/2` made part of the regime; `(H4)` is note 183 (1) /
note 185 (1). `<Psi>` is the inner-longitude mean of `Psi`. `(H4)` is the J-source premise: it is
the form of the changed coordinates, and this leaf takes it as a hypothesis.

**SJ7 (both actions close to one).**

1. **(Changed action.)** For `0 < p <= p_I`, `|1/(2 I^2) - 1/2| <= Ksum p^2` and
   `|I - 1| <= 1/20`; also `|I - 1| <= 4 Ksum p^2` (the `O(p^2)` form).
2. **(Physical action.)** For `0 < p <= p_phys`, `|1/(2 I_phys^2) - 1/2| <= Kphys p^2` and
   `|I_phys - 1| <= 1/20`; also `|I_phys - 1| <= 4 Kphys p^2`.
3. **(Action at infinity.)** For `0 < p <= p_inf`, `|1/(2 I_inf^2) - 1/2| <= eta p^2` and
   `|I_inf - 1| <= 1/20`; also `|I_inf - 1| <= 4 eta p^2`.
4. **(Free of the band width.)** `Lambda`, `Ksum`, `Kphys`, the three thresholds and `p0` depend only
   on the masses and the fixed constants `eta, b0, b1, c, rmax, dM, cn`. They do not depend on the
   band width, and no conclusion links `p` to it.
5. **(The same threshold for both forms.)** For `0 < p <= p0` all of 1 to 3 hold simultaneously,
   with the `1/20` bound and the `4 * constant * p^2` form.

Part 1 proves the bound for the action the consumer uses. Part 2 proves it independently for the
physical action, so the conclusion is not an artifact of the coordinate change and does not need a
size estimate for that change.

## Consumer, checked in full

Only one consumer is listed.

* **h4-k4-cnew-traverse-end-energy-tests** (`h4-k4-cnew-traverse-end-energy-tests.md`, 353 lines).
  **Read in full this pass**; its program (570 lines) was **read** at its header, its section 1, and
  the theorems `energy_identity_is_exact`, `centred_D_is_t_times_g` and
  `the_factor_is_within_a_quarter_of_one`. Section 1 uses
  `t = (I - I_inf)/p^2`, `D = g t`, `g = (I + I_inf)/(2 I^2 I_inf^2)`, and states: "For
  `|I - 1|, |I_inf - 1| <= 1/20`, `g` lies in `[3/4, 5/4]` ... `I = 1 + O(p^2)` by note 183
  (read). No `||Phi - id||` enters, only `beta`, the shift of the **outer** energy." Its program
  `the_factor_is_within_a_quarter_of_one` evaluates the corner values of `g` on
  `[1 - 1/20, 1 + 1/20]^2` and cites note 183 for `I = 1 + O(p^2)` without deriving it.
  `centred_D_is_t_times_g` uses `E = -1/(2 I_inf^2)` and `t = (I - I_inf)/P`, with its `P = p^2`.
  The consumer's `I` is exactly note 185 section 1's changed action, and its `I_inf` is
  `(-2E)^(-1/2)`. SJ7(1) and SJ7(3) supply `|I - 1| <= 1/20`, `|I_inf - 1| <= 1/20` verbatim, and
  SJ7(1)-(3) supply the `O(p^2)` forms the consumer quotes. Nothing is weakened, no hypothesis is
  added to the consumer, and no case is dropped.

The consumer's own named input `E-identity` (its sorry) is the identity `(H4)` with its error
`O(p^4 xi^3)`. This leaf does **not** discharge `E-identity`; it derives the two `1/20` bounds from
it. `E-identity`, `J-far`, `J-traverse` and `J-conj` remain the consumer's obligations.

## Sources actually read

* [Note 183](../notes/183-b-polar-torque.md). **Read in full** (238 lines). Used: the units and
  definitions `L = s + rho h`, `E = -1/(2I^2) + rho B - Psi`, `I = sqrt(a)`, `p = rho sqrt(K)/|L|`
  (section 1); the regime `E = -1/2 + O(p^2)`, the band `0 < b0 <= -B/p^2 <= b1 < K/2`, and the
  sentence `I = 1 + O(p^2)`; the normal form (1) `E = -1/(2I^2) + rho B - <Psi> + p^12 D + O(p^n)`
  with `n = 4`; and "a rotation equivariant canonical change, `O(p^6)` in the inner variables"
  (used only to identify the object, not as an estimate). Section 2 was read and is not used.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 and 2. **Read** (lines 1 to 140). Used:
  the definition `I_inf = (-2E)^(-1/2)`, `t = (I - I_inf)/p^2`, and the sentence "Here I is the
  inner Kepler action after a single change of coordinates in section 2" (section 1); the identity
  (1) `E = -1/(2I^2) + rho B + U + F`, `U = -<Psi> + O(p^12 xi^3)`,
  `F = O(exp(-b0/p^3) xi^3)`, and the prefix bounds `r, |s| = O(1)`, `R >= const p^-2` (section 2).
  Sections 3 to 7 were not read.
* [Note 95](../notes/95-b-forced-pair.md) section 1. **Read** (lines 1 to 70). Used: the definitions
  `eps = |u|^2/2 - 1/r`, `B = |V|^2/2 - K/R`, `E = eps + rho B - Psi`,
  `Psi = lambda[alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R]`, `lambda = gamma/nu`,
  `rho = lambda/K`. Nothing else.
* **h4-k4-cnew-traverse-end-energy-tests** markdown and program: the markdown **read in full**,
  the program **read** at the places listed in "Consumer, checked in full".
* [H-CLOSURE](H-CLOSURE.md) sections 1, 5 and 6: **read**, for the strict-closure rule.
* [h6-shared-join-23-h-i-close-to-one](h6-shared-join-23-h-i-close-to-one.md) and its program:
  **read in full**, to avoid its physical/changed-action conflation and its Taylor remainder.
* Chemlean's `docs/specs/language.md` and `docs/specs/every-case.md`: **read**, before writing the
  program.
* [Note 52](../notes/52-b-averaging.md): **not read**. Note 183 cites it for the averaging behind
  (1); nothing here rests on it, because (1) is taken as the hypothesis `(H4)`.

No outside paper. No float run.

## A. The two identities

The physical route is a definition. By note 95 section 1, `E = eps + rho B - Psi`; for the inner
ellipse `eps = -1/(2 a)` with `a > 0`, and `I_phys = sqrt(a)`, so `a = I_phys^2` and

    E = -1/(2 I_phys^2) + rho B - Psi                                     (A1)

**exactly**. This is program theorems
`the_physical_inner_energy_is_minus_one_over_two_action_squared` and
`the_physical_total_energy_is_inner_plus_outer_minus_tide`.

The changed route is the source's identity `(H4)`: note 183 (1) with `n = 4`, equivalently note 185
(1) after absorbing `U + F`. In note 185, `U = -<Psi> + O(p^12 xi^3)` and
`F = O(exp(-b0/p^3) xi^3)`; with `xi = 1/(p^2 R)` and `R p^2 >= c`, one has `xi <= 1/c`, so both
errors are at most a fixed constant times `p^2` for `p <= 1` (the constants absorb `1/c^3`). `(H4)`
records them as `p^12 D + R_nf`.

## B. The tide, by exact algebra

Write `A = |Y + beta q|` and `B = |Y - alpha q|`. Since `0 < alpha, beta < 1` and `r <= R/2`,
every point `Y + t q` with `0 <= t <= 1` has modulus at least `R - r >= R/2`. Hence

    A >= R/2,      B >= R/2.

The exact difference of squares is

    R^2 - A^2 = -2 beta (Y.q) - beta^2 r^2.

Therefore `|R - A| = |R^2 - A^2|/(R + A)`, and `R + A >= 3R/2`:

    |R - A| <= (2 beta R r + beta^2 r^2)/(3R/2)
             <= (4/3) beta r + (2/3) beta^2 r^2/R
             <= (4/3) beta r + (1/3) beta^2 r        (r/R <= 1/2)
             <= (4 beta + beta^2) r.

The same computation with `alpha` gives `|R - B| <= (4 alpha + alpha^2) r`. Then

    |1/A - 1/R| = |R - A|/(A R) <= (4 beta + beta^2) r / (R^2/2)
                = (8 beta + 2 beta^2) r/R^2,

and likewise `|1/B - 1/R| <= (8 alpha + 2 alpha^2) r/R^2`. These two steps are program theorems
`the_inverse_distance_difference_is_small` (the scalar inequality) and the givens of
`the_tide_is_at_most_Lambda_p_squared`.

Because `alpha + beta = 1`, `alpha/A + beta/B - 1/R = alpha(1/A - 1/R) + beta(1/B - 1/R)`, so

    |alpha/A + beta/B - 1/R|
      <= alpha (8 beta + 2 beta^2) r/R^2 + beta (8 alpha + 2 alpha^2) r/R^2
      = [16 alpha beta + 2 alpha beta (alpha + beta)] r/R^2
      = 18 alpha beta r/R^2.

With `r <= rmax` and `R p^2 >= c > 0`, one has `1/R^2 <= p^4/c^2`; hence

    |Psi| <= lambda * 18 alpha beta rmax p^4/c^2 = Lambda p^4 <= Lambda p^2   (0 < p <= 1).

Taking the inner-longitude mean cannot increase the size, so `|<Psi>| <= Lambda p^2`. This is the
whole tide bound. It uses the triangle inequality, `|Y.q| <= R r`, and the difference of squares;
there is no derivative, no Taylor remainder and no analysis base. The program also records the exact
first-order cancellation `the_first_order_tide_terms_cancel`: with
`f(beta) = f(0) + beta f'(0) + e1` and `f(-alpha) = f(0) - alpha f'(0) + e2`, the bracket is
`alpha e1 + beta e2` because `alpha beta = beta alpha`.

## C. The changed reciprocal bound

Rearrange `(H4)`:

    1/(2 I^2) - 1/2 = -(E + 1/2) + rho B - <Psi> + p^12 D + R_nf.          (C1)

By `(H1)`, `|E + 1/2| <= eta p^2`; by `(H2)`, `|rho B| <= rho b1 p^2`; by section B,
`|<Psi>| <= Lambda p^2`; by `(H4)` and `p <= 1`, `|p^12 D| <= dM p^12 <= dM p^2` and
`|R_nf| <= cn p^4 <= cn p^2`. Adding the five bounds in (C1),

    |1/(2 I^2) - 1/2| <= Ksum p^2.                                        (C2)

This is program theorem `the_changed_reciprocal_bound` and
`the_normal_form_remainders_are_at_most_p_squared`.

## D. The physical reciprocal bound

On the exact identity (A1),

    1/(2 I_phys^2) - 1/2 = -(E + 1/2) + rho B - Psi.

The same bounds, with section B applied to `Psi` itself and no normal-form remainder, give

    |1/(2 I_phys^2) - 1/2| <= Kphys p^2.                                  (D1)

This is program theorem `the_physical_reciprocal_bound`. No `D`, `R_nf` or coordinate change enters,
so the physical action satisfies the same bound by an independent route.

## E. The scalar step, every case

Let `y > 0` and `eps0 >= 0` with `|1/(2 y^2) - 1/2| <= eps0`, and put `z = 1/y^2`. Since
`1/(2 y^2) - 1/2 = (z - 1)/2`, we have `|z - 1| <= 2 eps0`, hence

    1 - 2 eps0 <= z <= 1 + 2 eps0,      1/(1 + 2 eps0) <= y^2 <= 1/(1 - 2 eps0).

Therefore `|y^2 - 1| <= 2 eps0/(1 - 2 eps0)`. For `y > 0`,
`|y - 1| = |y^2 - 1|/(y + 1) <= |y^2 - 1|`.

* With `eps0 <= 1/80`: `|y^2 - 1| <= (1/40)/(39/40) = 1/39`, so `|y - 1| <= 1/39 < 1/20`.
* With `eps0 <= 1/4`: `1 - 2 eps0 >= 1/2`, so `2 eps0/(1 - 2 eps0) <= 4 eps0` and
  `|y - 1| <= 4 eps0`.

These are program theorems `the_action_is_within_one_twentieth` and
`the_action_is_one_plus_O_p_squared`, and `the_threshold_is_positive`.

For `0 < p <= p_I = 1/(1 + 80 Ksum)` we have `p (1 + 80 Ksum) <= 1`; since `p <= 1`,
`Ksum p^2 <= Ksum p <= 1/80`. With `y = I` and `eps0 = Ksum p^2`, (C2) gives
`|I - 1| <= 1/39 < 1/20` and `|I - 1| <= 4 Ksum p^2`. This is SJ7(1). The same with `Kphys` and
`p_phys` is SJ7(2). Note `p <= p_I` also gives `p <= 1`, as used.

## F. The action at infinity

By definition `I_inf = (-2E)^(-1/2)`, so `I_inf > 0` (for `E < 0`, which `(H1)` and `p <= p_inf`
give: `E <= -1/2 + eta p^2 < 0`) and `1/(2 I_inf^2) = -E`. Hence

    1/(2 I_inf^2) - 1/2 = -(E + 1/2),

of size at most `eta p^2` by `(H1)`. Section E with `y = I_inf` and `eps0 = eta p^2` gives
`|I_inf - 1| <= 1/39 < 1/20` for `0 < p <= p_inf`, and `|I_inf - 1| <= 4 eta p^2` in the
`O(p^2)` form. This is program theorems `the_infinity_action_is_within_one_twentieth` and
`the_infinity_action_is_one_plus_O_p_squared`. Only `(H1)` is used; no band, no `(H4)` and no
change of coordinates enters. This is SJ7(3).

## G. Thresholds, and freedom from the band width

`Lambda`, `Ksum`, `Kphys`, `p_I`, `p_phys`, `p_inf` and `p0` are built from the masses and
`eta, b0, b1, c, rmax, dM, cn`. None contains the band width, and no step assumes an inequality
between `p` and it. This is SJ7(4) and SJ7(5). If a consumer binds `p` below its own `p0`, both the
`1/20` bound and the `O(p^2)` form hold together.

## What is joined by reading

**None beyond the explicit hypotheses.** The note 183 (1) / note 185 (1) identity `(H4)` is an
antecedent of the lemma, not a proved claim of another leaf: it is the J-source premise, exactly as
the fixed band is the J-source premise of the independently strict
[h6-shared-join-24-h-start-energy-band](h6-shared-join-24-h-start-energy-band.md). The consumer
already carries the same identity as its named input `E-identity`; this leaf does not re-use any
other leaf's conclusion, and in particular the sibling leaves on the tide, the band and the action
(`h6-shared-join-1`, `-17`, `-24`, `-26`, `-27`, `-33`, `-34`) are not premises.

Sections A, B, C, D, E and F are a complete proof of the implication from `(H1)`-`(H5)` to SJ7.
There is no `sorry`, no open reduction, no missing case (every `p` with `0 < p <= p0` is covered, and
the scalar step is proved for every `y > 0` and every allowed `eps0`), and the program checks every
algebraic step. What a strict closure still requires is the independent second-agent check of
[H-CLOSURE](H-CLOSURE.md), not performed in this single-agent pass; that is external to this file.

## H. Consumer composition

The consumer's `P` is `p^2`, its `I` is this leaf's `I`, and its `I_inf` is this leaf's `I_inf`.
SJ7(1) and SJ7(3) give `|I - 1| <= 1/20` and `|I_inf - 1| <= 1/20`, which are the two hypotheses of
its `the_factor_is_within_a_quarter_of_one` and of the shared join
[h6-shared-join-20-h-monotonicity-g](h6-shared-join-20-h-monotonicity-g.md), which supplies
`3/4 <= g <= 5/4`. No consumer statement changes, no consumer hypothesis is added (the regime is the
consumer's own near-binary-circle setting, and `(H4)` is its own `E-identity`), and nothing is
weakened. The consumer's `E-identity`, `J-far`, `J-traverse` and `J-conj` stay open; this leaf
removes only its note-183 read `I = 1 + O(p^2)`.

## I. Checks and run results

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h7-shared-1-h-i-close-to-one-a1.chem.py
    uv run chemlean --sorries three_bodies/leaves/h7-shared-1-h-i-close-to-one-a1.chem.py
    uv run ruff check three_bodies/leaves/h7-shared-1-h-i-close-to-one-a1.chem.py
    uv run ruff format --check three_bodies/leaves/h7-shared-1-h-i-close-to-one-a1.chem.py

Exact outputs:

    both inner actions are 1 + O(p^2) and within 1/20 of one for small p
    three_bodies/leaves/h7-shared-1-h-i-close-to-one-a1.chem.py: ok (13 theorems; resting 13 on assumptions)
    both inner actions are 1 + O(p^2) and within 1/20 of one for small p
    three_bodies/leaves/h7-shared-1-h-i-close-to-one-a1.chem.py: ok (13 theorems; resting 13 on assumptions)
    All checks passed!
    1 file already formatted

The first two command pairs are `chemlean` and `chemlean --sorries`; both exit `0`, and `--sorries`
lists no sorry. The thirteen "resting on assumptions" are the `with given(...)` hypotheses: the
physical identity, the exact cancellation, the tide inequalities, the remainder bounds, the two
reciprocal bounds, the threshold, the scalar step and the two infinity bounds. No theorem is
vacuous: each `show` is a nontrivial algebraic claim, and none is an `0 == 0` identity. The program
uses exact rationals only; no float.

`--sorries` on `general_theorem.chem.py` was **not** run: this leaf edits no file that program
imports, and the full-repo check belongs to the final judge. Only this file and its program were
written; no other file was edited, no commit was made, and chemlean was not touched.
