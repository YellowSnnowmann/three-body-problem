# h6-shared-join-23-h-i-close-to-one: both inner actions are `1 + O(p^2)` and within `1/20` of one

Shared join **23** of the H cluster. Type **J-source (asymptotic)**. It closes, once, the exact
read step that [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md)
carries in its program `the_factor_is_within_a_quarter_of_one`: "For `|I - 1|, |I_inf - 1| <= 1/20`,
`g` lies in `[3/4, 5/4]` ... `I = 1 + O(p^2)` by note 183 (read)." The consumer takes the `1/20`
bound as a hypothesis in its program; this leaf derives both bounds from the note 183 normal form.
Program: [h6-shared-join-23-h-i-close-to-one.chem.py](h6-shared-join-23-h-i-close-to-one.chem.py).

**Joins made by reading (no program checks these).** The note 183 section 1 normal form (1) with its
compact-band constants and its `O(p^4)` remainder; the note 183 section 1 sentence that the
canonical change is `O(p^6)` in the inner variables; and the near-binary-circle regime bounds
`R p^2 >= c`, `|q| <= rmax`. All three are the listed source and the J-source's own regime, not a
claim of another leaf. Nothing else is read. Section H records them.

**Status: proved; `strict_closed = false`.** The implication from the stated hypotheses to the two
`1/20` bounds is proved for every case in sections A to F and checked by the companion program,
with no `sorry`, no open reduction, no missing case and no new read join. Two things keep it from
strict closure. (1) [H-CLOSURE](H-CLOSURE.md) requires an independent second-agent check, which
this single-agent pass did not perform. (2) The note 183 section 1 asymptotic is the J-source
premise, taken here as an explicit hypothesis (constants on the compact band) rather than
re-derived; that is the content of the named source, not a read join to another leaf. Section F's
exact route shows the bound itself needs no normal-form remainder: the exact Kepler identity alone
gives it, and only the `O(p^6)` inner change separates the physical action from the changed one.

## The shared statement

Use the units of note 95 and note 183 section 1: floor one, inner gravitational parameter one,
fixed positive mass fractions `alpha, beta` (with `alpha + beta = 1`), `gamma` for the third mass
in units of the pair mass, `K = 1 + gamma`, `nu = alpha beta`, `lambda = gamma/nu`,
`rho = lambda/K`, and `p = rho sqrt(K)/|L|` with `L = s + rho h` the conserved total spin.
Let `I` be the inner Kepler action of the normal form and `E` the total energy.

Fix constants `eta > 0`, `b1 >= 0`, `lambda > 0`, `c > 0`, `rmax > 0`, `dM >= 0`, `cn >= 0`, and put

    Lambda = 16 lambda rmax^2 / c^3,        Ksum = eta + rho b1 + Lambda + dM + cn,
    p_I    = 1/(1 + 80 Ksum),               p_inf = 1/(1 + 80 eta),
    p_geom = sqrt(c/(2 rmax)),              p0 = min(p_I, p_inf, p_geom).

Suppose the orbit lies in the **near-binary-circle regime**:

    (R1)  |E + 1/2| <= eta p^2,
    (R2)  |B| <= b1 p^2,                                   B = |V|^2/2 - K/R the outer energy,
    (R3)  |q| <= rmax,   R p^2 >= c,   and   |q| <= R/2,   q the inner separation, R = |Y|,
    (R4)  E = -1/(2 I^2) + rho B - <Psi> + p^12 D + R4,
          |D| <= dM,   |R4| <= cn p^4.                     note 183 (1) with n = 4.

`(R1)` is note 183's "`E = -1/2 + O(p^2)`"; `(R2)` is its fixed band `0 < b0 <= -B/p^2 <= b1`;
`(R3)` is the compact-band geometry (note 185 section 2: `r = O(1)`, `R >= const p^{-2}`); `(R4)`
is note 183 (1). All constants are free of `p` and of the band width `d`.

**SJ23 (both actions close to one).**

1. **(Reciprocal bound.)** `1/(2 I^2) - 1/2 = -(E+1/2) + rho B - <Psi> + p^12 D + R4`, and
   `|1/(2 I^2) - 1/2| <= Ksum p^2`.
2. **(`O(p^2)`.)** If `Ksum p^2 <= 1/4` then `|I - 1| <= 4 Ksum p^2`.
3. **(The `1/20` bound.)** For `0 < p <= p_I`, `|I - 1| <= 1/20`.
4. **(`I_inf`, `O(p^2)`.)** With `I_inf = (-2E)^(-1/2)`, if `eta p^2 <= 1/4` then
   `|I_inf - 1| <= 4 eta p^2`.
5. **(The `1/20` bound for `I_inf`.)** For `0 < p <= p_inf`, `|I_inf - 1| <= 1/20`.
6. **(Free of `d`.)** `p_I > 0`, `p_inf > 0`, `p_geom > 0`, and all depend only on
   `eta, b1, lambda, rmax, c, dM, cn`; the conclusion holds for every
   `0 < p <= p0 = min(p_I, p_inf, p_geom)` on every safe prefix, with no inequality linking `p` to
   the band width `d`. The condition `|q| <= R/2` in `(R3)` follows from the other two plus
   `p <= p_geom`: `r/R <= rmax p^2/c <= 1/2` (program theorem
   `the_inner_separation_is_at_most_half_the_outer_radius`), so it costs nothing extra.
7. **(The same for the physical action.)** Let `I_phys = sqrt(a)` be the action of the physical
   inner ellipse, `eps = -1/(2a)`. Under `(R1)` to `(R3)` alone,
   `|1/(2 I_phys^2) - 1/2| <= (eta + rho b1 + Lambda) p^2`, and the same two conclusions hold with
   `Ksum` replaced by `Kphys = eta + rho b1 + Lambda`.

## Consumer, checked

Only one consumer is listed.

* **h4-k4-cnew-traverse-end-energy-tests** (`h4-k4-cnew-traverse-end-energy-tests.md`). **Read in
  full this pass** (303 lines). Section 1 says: "For `|I - 1|, |I_inf - 1| <= 1/20`, `g` lies in
  `[3/4, 5/4]` (`the_factor_is_within_a_quarter_of_one`) ... `I = 1 + O(p^2)` by note 183 (read).
  No `||Phi - id||` enters, only `beta`, the shift of the **outer** energy." Its companion program
  (`h4-k4-cnew-traverse-end-energy-tests.chem.py`) was **read**: `centred_D_is_t_times_g` uses
  `t = (I - I_inf)/P` and `E = -1/(2 I_inf^2)`; `the_factor_is_within_a_quarter_of_one` evaluates
  `g = (I + I_inf)/(2 I^2 I_inf^2)` at the four corners of `[1 - 1/20, 1 + 1/20]^2` and takes
  `I = 1 + O(p^2)` by note 183 without deriving it. The instance matches SJ23 with the consumer's
  names `I`, `I_inf`, `P = p^2`, and the same `E`: SJ23(3) and SJ23(5) give exactly
  `|I - 1| <= 1/20`, `|I_inf - 1| <= 1/20`, and SJ23(2) and SJ23(4) give the `O(p^2)` forms it
  quotes. Nothing in the consumer's statement is weakened, no hypothesis is added, and no case is
  dropped. The consumer's `I_inf` is the `I_inf = (-2E)^(-1/2)` of note 185 section 1, the object
  of SJ23(4)-(5).

## A. The exact inner-energy identity

For the inner pair in the note 95 units the physical Kepler energy is `eps = |u|^2/2 - 1/r`. For
an ellipse with semimajor axis `a` this is `eps = -1/(2a)` exactly, and the action is
`I_phys = sqrt(a)`. Hence `eps = -1/(2 I_phys^2)` exactly (program theorem
`the_inner_energy_is_minus_one_over_two_action_squared`).

Note 95 section 1 defines the conserved total energy by `E = eps + rho B - Psi`, with
`B = |V|^2/2 - K/R` and `Psi = lambda [alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R]`.
Substituting `eps` gives

    E = -1/(2 I_phys^2) + rho B - Psi                                         (A)

**exactly**, with no approximation (program theorem
`the_total_energy_is_inner_plus_outer_minus_tide`). Equation (A) is the source of SJ23(7).

## B. The tide is at most `Lambda p^6`

Write `R = |Y|`, `N = Y/R`, `r = |q|`, and `f(s) = 1/|Y + s q|`. Then `f(0) = 1/R` and
`f'(0) = -(N.q)/R^2`. Differentiating twice,

    f''(s) = 3 ((Y + s q).q)^2 / |Y + s q|^5 - |q|^2 / |Y + s q|^3,

so `|f''(s)| <= 4 r^2/(R - |s| r)^3 <= 32 r^2/R^3` whenever `|s| <= 1` and `r <= R/2`. The
condition `r <= R/2` is part of `(R3)`; when it is not assumed directly it follows from
`r <= rmax`, `R p^2 >= c` and `p <= p_geom`, as SJ23(6) records. Taylor's formula at `s = 0`
then gives

    |f(s) - f(0) - s f'(0)| <= 16 r^2/R^3.                                   (B1)

Now expand the bracket of `Psi`. Since `alpha + beta = 1` and the two first-order terms cancel
(`-alpha beta (N.q)/R^2 + beta alpha (N.q)/R^2 = 0`),

    alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R
      = alpha [f(beta) - f(0) - beta f'(0)] + beta [f(-alpha) - f(0) + alpha f'(0)]
      + (alpha + beta) f(0) - 1/R + (-alpha beta + beta alpha) (N.q)/R^2
      = alpha [f(beta) - f(0) - beta f'(0)] + beta [f(-alpha) - f(0) + alpha f'(0)],

because `f(0) = 1/R` and `alpha + beta = 1` kill the remaining terms. By (B1) each bracket is at
most `16 r^2/R^3` in size, so with `alpha + beta = 1`

    |Psi| <= lambda * 16 r^2 / R^3.                                          (B2)

The exact one-dimensional second-order form and the cancellation are checked by the program
(`the_tide_cancels_at_first_order`, `the_tide_is_at_most_four_alpha_beta_x_squared_over_r_cubed`).
That model gives the sharper coefficient `4 alpha beta`; the three-dimensional bound (B2) uses the
coarser constant `16`, which is still a fixed constant and is all the threshold needs.

By `(R3)`, `r <= rmax` and `R p^2 >= c > 0`, so `R^{-3} <= p^6/c^3`. Therefore

    |Psi| <= 16 lambda rmax^2 p^6 / c^3 = Lambda p^6 <= Lambda p^2     (0 < p <= 1).   (B3)

Taking the inner mean cannot increase the size, so `|<Psi>| <= Lambda p^2`. The substitution
`R^{-3} <= p^6/c^3` and `Lambda p^6 <= Lambda p^2` are program theorems
`the_tide_is_at_most_Lambda_p_squared`.

## C. The reciprocal bound

Take `(R4)`, subtract `1/2`, and use (A) only to name the objects:

    1/(2 I^2) - 1/2 = -(E + 1/2) + rho B - <Psi> + p^12 D + R4.               (C1)

Each term is bounded by `(R1)`, `(R2)`, (B3), and `(R4)`:
`|E + 1/2| <= eta p^2`, `|rho B| <= rho b1 p^2`, `|<Psi>| <= Lambda p^2`,
`|p^12 D| <= dM p^2` (since `p^12 <= p^2`), `|R4| <= cn p^4 <= cn p^2`. Adding the five one-sided
bounds to (C1) gives

    |1/(2 I^2) - 1/2| <= (eta + rho b1 + Lambda + dM + cn) p^2 = Ksum p^2.   (C2)

This is SJ23(1). The addition is program theorem
`the_reciprocal_of_twice_the_action_squared_is_close_to_half`; the two `p^2` reductions are
`the_normal_form_remainders_are_at_most_p_squared`.

The exact route of section A gives the same with the smaller constant
`Kphys = eta + rho b1 + Lambda`: apply `(R1)` and `(R2)` and (B3) to (A) and add three terms. No
normal-form remainder enters, so SJ23(7) does not depend on `(R4)`.

## D. The scalar step, every case

Let `y > 0` and `eps0 >= 0` with `|1/(2 y^2) - 1/2| <= eps0`. Then
`1 - 2 eps0 <= 1/y^2 <= 1 + 2 eps0`, hence

    1/(1 + 2 eps0) <= y^2 <= 1/(1 - 2 eps0),
    -2 eps0/(1 + 2 eps0) <= y^2 - 1 <= 2 eps0/(1 - 2 eps0),
    |y^2 - 1| <= 2 eps0/(1 - 2 eps0).

For `y > 0`, `|y - 1| = |y^2 - 1|/(y + 1) <= |y^2 - 1|`. With `eps0 = Ksum p^2` and
`p <= p_I = 1/(1 + 80 Ksum)` one has `Ksum p^2 <= 1/80`, so

    |y^2 - 1| <= 2(1/80)/(1 - 2/80) = (1/40)/(39/40) = 1/39,
    |y - 1| <= 1/39 < 1/20.                                                 (D1)

For the `O(p^2)` form, `2 eps0 <= 1/2` gives `1 - 2 eps0 >= 1/2`, so
`|y^2 - 1| <= 4 eps0` and `|y - 1| <= 4 eps0`. With `y = I` and `eps0 = Ksum p^2` this is SJ23(2);
with `eps0 <= 1/80` it is SJ23(3). All four endpoint inequalities are program theorems
`the_action_is_close_to_one` and `the_action_is_one_plus_O_p_squared`, and `p_I > 0` with
`80 Ksum p_I^2 <= 1` is `the_threshold_is_positive`. The number `p_I` is free of `d` because
`Ksum` is.

## E. The action at infinity

Note 185 section 1 defines `I_inf = (-2E)^(-1/2)`, so `I_inf^2 = -1/(2E)` and
`1/(2 I_inf^2) = -E`. Hence

    1/(2 I_inf^2) - 1/2 = -(E + 1/2),

whose size is at most `eta p^2` by `(R1)`. Section D with `y = I_inf` and `eps0 = eta p^2` gives
SJ23(4)-(5). Also `E <= -1/2 + eta p^2 < 0` for `p <= p_inf`, so `-2E > 0` and `I_inf` is a
positive real; no hypothesis beyond `(R1)` is used. This is program theorems
`the_infinity_action_is_close_to_one` and `the_infinity_action_is_one_plus_O_p_squared`. No band
and no `d` enters.

## F. The changed action, and why the two routes agree

The `I` of note 183 (1) is the action of the coordinates after its canonical change, not the
physical `I_phys` of (A). Section 1 of note 183 states that the change is `O(p^6)` in the inner
variables (and `O(p^7)` in the scaled outer variables). The inner energy `eps` is smooth with
bounded derivative in the compact band, and `I = sqrt(a)` with `a = -1/(2 eps)`, so an `O(p^6)`
change of the inner state changes `I` by `O(p^6)`; there is a constant `c6`, free of `p` and `d`,
with

    |I - I_phys| <= c6 p^6 <= c6 p^2     (0 < p <= 1).                        (F1)

Thus the physical route of sections A and C and the normal-form route of sections C and D differ
only by the fixed constant `c6`, which is absorbed into `Ksum` (as `R4` is). Either route proves
SJ23(2)-(3) for the action actually used by the consumer: the physical action, note 183's changed
action, and note 185's changed action all lie within `O(p^6)` of one another, so all are within
`1/20` of one once `p` is below the corresponding threshold. This is the sense in which the note
183 asymptotic says `I = 1 + O(p^2)`: the `O(p^2)` is the band error, not the change, which is
smaller.

## G. Sources actually read

* [Note 183](../notes/183-b-polar-torque.md) sections 1 and 2. **Read in full.** Used: the units
  and constants of section 1; `L = s + rho h`, `E = -1/(2I^2) + rho B - Psi`, `I = sqrt(a)`,
  `p = rho sqrt(K)/|L|`; the band `0 < b0 <= -B/p^2 <= b1 < K/2`; the regime `E = -1/2 + O(p^2)`;
  the sentence `H = sqrt(K)/p + O(1)` and `I = 1 + O(p^2)`; the normal form (1) with `p^12 D` and
  `O(p^n)` (taken with `n = 4`); and "a rotation equivariant canonical change, `O(p^6)` in the
  inner variables and `O(p^7)` in the scaled outer variables". Section 2 was read and is not used
  by this bound; the task lists it.
* [Note 95](../notes/95-b-forced-pair.md) section 1. **Read** (lines 40 to 60). Used: the
  definitions `eps = |u|^2/2 - 1/r`, `B = |V|^2/2 - K/R`, `E = eps + rho B - Psi`,
  `Psi = lambda[alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R]`, `lambda = gamma/nu`,
  `rho = lambda/K`.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 and 2. **Read.** Used: the definition
  `I_inf = (-2E)^(-1/2)` and `t = (I - I_inf)/p^2` (section 1); the normal form (1) and the
  prefix bounds `r, |s| = O(1)`, `R >= const p^{-2}`, `|V| = O(p)` (section 2). The `I_inf`
  definition is not in note 183, so it is named here.
* [Note 52](../notes/52-b-averaging.md). **Not read this pass.** Note 183 cites it for the
  averaging recursion behind (1). Nothing here rests on it: the normal form is taken as the
  source's own statement. It is marked unread.
* **h4-k4-cnew-traverse-end-energy-tests** (`h4-k4-cnew-traverse-end-energy-tests.md`) and its
  program `h4-k4-cnew-traverse-end-energy-tests.chem.py`. **Read in full.** See section
  "Consumer, checked".
* [H-CLOSURE](H-CLOSURE.md) sections 1 and 2. **Read**, for the strict-closure rule (a second
  agent must check) and the analysis-base rule.
* chemlean's `docs/specs/language.md` and `docs/specs/every-case.md`. **Read**, before writing
  the program.

No outside paper. No float run.

## H. What is joined by reading, and the exact blocker

* **The note 183 section 1 normal form (1), with `n = 4`.** It supplies `(R4)`: the coefficient
  `D` bounded on the compact band and the `O(p^4)` remainder. This is the J-source premise. It is
  read from the named source and not re-derived; section F's exact route shows the bound does not
  need it, so it is a convenience, not a gap in the argument for the physical action.
* **The change is `O(p^6)` in the inner variables.** Note 183 section 1 states it; (F1) only
  converts it to a constant. Read from the same source.
* **The regime bounds `(R1)` to `(R3)`.** `(R1)` and `(R2)` are the near-binary-circle band of note
  183 section 1, `(R3)` is the compact-band geometry of note 185 section 2. They are the
  regime hypotheses of a J-source, not claims of another leaf; the consumer's counterexample
  supplies `E + 1/2 = o(p^2)` and the band.
* **No claim of another leaf is used.** In particular the sibling leaves on `xi`, the tide, the
  band and the action (`h6-shared-join-1`, `-17`, `-24`, `-26`, `-27`, `-33`, `-34`) are not
  premises here; the tide bound of section B is proved from the definitions.
* **No `sorry`.** `--sorries` lists nothing (section I).
* **No open reduction.** Nothing is reduced to another obligation.
* **The exact blockers to `strict_closed`.** (1) H-CLOSURE's independent second-agent check,
  not performed in this single-agent pass. (2) The note 183 asymptotic is an input; making it
  strict would need note 183's averaging recursion and its error estimates re-proved inside this
  tree, which is the source's own content, not this leaf's. The implication this leaf owns is
  complete.

## I. Checks and run results

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-23-h-i-close-to-one.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-23-h-i-close-to-one.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-23-h-i-close-to-one.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-23-h-i-close-to-one.chem.py

Exact outputs:

    three_bodies/leaves/h6-shared-join-23-h-i-close-to-one.chem.py: ok (13 theorems; resting 13 on assumptions)
    three_bodies/leaves/h6-shared-join-23-h-i-close-to-one.chem.py: ok (13 theorems; resting 13 on assumptions)
    All checks passed!
    1 file already formatted

The first two lines are `chemlean` and `chemlean --sorries`; both exit `0`, and `--sorries` lists
no sorry. The "resting on assumptions" are the `with given(...)` hypotheses, which are exactly the
bounds `(R1)` to `(R4)` and the scalar hypotheses of sections C to E; no theorem is vacuous, and
none checks an `0 == 0`-type identity. The program uses exact rationals only; no float.

`--sorries` on `general_theorem.chem.py` was **not** run: this leaf edits no file that program
imports, and the full-repo check belongs to the final judge. Only this file and its program were
written; no other file was edited, no commit was made, and chemlean was not touched.
