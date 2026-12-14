# h7-shared-1-h-i-close-to-one-a3: both inner actions are `1 + O(p^2)` and within `1/20` of one

Shared join **H-I-close-to-one**, attempt 3 of 3. It supplies, once, the two bounds that
[h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md) takes as
hypotheses in `the_factor_is_within_a_quarter_of_one`: `|I - 1| <= 1/20` and
`|I - 1| <= 1/20` and `|I_inf - 1| <= 1/20`, together with the `O(p^2)` forms
`|I - 1| <= 4 K_n p^2` and `|I_inf - 1| <= 4 eta p^2`. Program:
[h7-shared-1-h-i-close-to-one-a3.chem.py](h7-shared-1-h-i-close-to-one-a3.chem.py).

This attempt replaces the previous route's two weak points: it uses **no Taylor remainder** for
the tide (the bound is exact algebra, coefficient `35/9`), and it does **not** transfer between
the physical and the changed action. It states the normal-form relation as the explicit
J-source hypothesis, and proves the whole scalar implication from it. A second, exact route for
the physical action, needing no normal form at all, is also given (section E).

**Joins made by reading (all at the top, and nothing else).**

1. **Note 95 section 1, definitions only.** `eps = |u|^2/2 - 1/r`,
   `B = |V|^2/2 - K/R`, `E = eps + rho B - Psi`,
   `Psi = lam[alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R]`, `L = s + rho h`, the mass
   fractions `alpha + beta = 1`, `rho`, `K`, `lam = gamma/nu`. Used as definitions, not as a
   theorem. In the physical package these are the subscripted physical variables; in the
   normal-form package the corresponding quantities are the changed-coordinate ones named in
   `(N2)`, `(N3)`.
2. **Note 183 section 1, the regime and the normal form.** The units, the constant
   `p = rho sqrt(K)/|L|`, the fixed band (written `(N2)`/`(P2)` below), the sentence
   `H = sqrt(K)/p + O(1)` and `I = 1 + O(p^2)`, the normal form (1)
   `E = -1/(2 I^2) + rho B - <Psi> + p^12 D + O(p^n)`, taken with `n = 4`, so the remainder is
   `R4` with `|R4| <= cn p^4`, and the size `|<Psi>| <= Lambda_n p^2` of the normal-form mean
   tide on the compact band. The normal form and its mean-tide size are the **J-source premise**
   of the normal-form route, i.e. explicit hypotheses `(N1)` to `(N3)` below; their averaging
   recursion (note 52) is not used and not read.
3. **Note 185 section 1 and 2, definitions and geometry.** `I_inf = (-2E)^(-1/2)`,
   `t = (I - I_inf)/p^2`, and the compact-band geometry `r, |s| = O(1)`,
   `R >= const p^(-2)`, i.e. `r_p <= rmax_p` and `R_p p^2 >= c_p`. These are used only in the
   **physical**
   route, with its own physical variables; they are not applied to normal-form terms.
4. **Note 184 section 1, the counterexample's initial energy.** `E + 1/2 = o(p^2)`, normalized
   to `|E + 1/2| <= eta p^2`.

No claim of another leaf is used. The triangle inequality, the fact that an inner mean is at
most the pointwise maximum in absolute value, and elementary polynomial inequalities are
standard facts; they are named where used. No outside paper. No float run.

**Status: proved; strict closure of the implication.** The proof has no `sorry`, no open
reduction, no missing case, and no join made only by reading a proved claim of another leaf.
The note 183 normal form and its mean-tide size are hypotheses `(N3)`, the content of a J-source,
exactly as the band
is in the independently strict join
[h6-shared-join-24-h-start-energy-band](h6-shared-join-24-h-start-energy-band.md). By
[H-CLOSURE](H-CLOSURE.md) the one remaining external step is the independent second-agent check;
this author pass does not substitute for it. The program checks 30 theorems for every case and
lists no sorry.

## The shared statement

Use the note 95 section 1 units and notation: mass fractions `alpha, beta > 0` with
`alpha + beta = 1`, `rho = lam/K`, `lam = gamma/nu`, the total energy `E`, and the constant
`p = rho sqrt(K)/|L|`. Fix `eta > 0`, `rho > 0`, `lam > 0`, and `p in (0, 1]`.

The statement has **two separate packages**, one for each action. They are never mixed: no
physical estimate is applied to a normal-form term, and no normal-form estimate to a physical
term.

**Normal-form package (the consumer's route).** In the changed coordinates of note 183 (1), let
`B_n` be the outer energy, `<Psi_n>` the inner mean of the tide, `D` the `p^12` coefficient, and
`R4` the remainder. Fix constants `b1_n >= 0`, `Lambda_n >= 0`, `dM >= 0`, `cn >= 0`. Suppose

    (N1)  |E + 1/2| <= eta p^2.
    (N2)  |B_n| <= b1_n p^2.
    (N3)  E = -1/(2 I_n^2) + rho B_n - <Psi_n> + p^12 D + R4,   I_n > 0,
          |<Psi_n>| <= Lambda_n p^2,   |D| <= dM,   |R4| <= cn p^4.

`(N1)` is note 183's `E = -1/2 + O(p^2)`; `(N2)` is its fixed band; `(N3)` is its normal form
with `n = 4`, including the source's size estimate for the mean tide. Put

    K_n = eta + rho b1_n + Lambda_n + dM + cn,     p_I = 1/(1 + 80 K_n).

**Physical package (the exact route).** Let `q_p, u_p, Y_p, V_p` be the physical Jacobi data,
`r_p = |q_p|`, `R_p = |Y_p|`, `B_p = |V_p|^2/2 - K/R_p`, and `Psi_p` the note 95 tide. Fix
`b0_p > 0`, `b1_p >= b0_p`, `rmax_p > 0`, `c_p > 0`. Suppose

    (P1)  |E + 1/2| <= eta p^2.
    (P2)  0 < b0_p <= -B_p/p^2 <= b1_p   (hence |B_p| <= b1_p p^2).
    (P3)  r_p <= rmax_p,  R_p p^2 >= c_p,  p^2 <= c_p/(2 rmax_p)  (hence r_p <= R_p/2).

Put

    Lambda_p = (35/9) lam rmax_p^2 / c_p^3,
    K_phys   = eta + rho b1_p + Lambda_p,
    p_phys   = min(1/(1 + 80 K_phys), sqrt(c_p/(2 rmax_p))).

**The action at infinity** is common: `I_inf = (-2E)^(-1/2)`, `p_inf = 1/(1 + 80 eta)`.

All constants are free of `p` and of any band width `d`.

**SJ-HI.**

1. **(Tide.)** In the physical package, `|Psi_p| <= Lambda_p p^6` pointwise and hence
   `|<Psi_p>| <= Lambda_p p^2`. In the normal-form package the mean-tide bound is the explicit
   hypothesis `(N3)`; it is not derived from physical variables.
2. **(Normal-form reciprocal bound.)** `|1/(2 I_n^2) - 1/2| <= K_n p^2`.
3. **(`O(p^2)` for `I_n`.)** If `K_n p^2 <= 1/4` then `|I_n - 1| <= 4 K_n p^2`.
4. **(The `1/20` bound for `I_n`.)** For `0 < p <= p_I`, `|I_n - 1| <= 1/20`; in fact `<= 1/39`.
5. **(Definition and `O(p^2)` of `I_inf`.)** `I_inf` is a positive real and
   `|1/(2 I_inf^2) - 1/2| = |E + 1/2| <= eta p^2`. If `eta p^2 <= 1/4` then
   `|I_inf - 1| <= 4 eta p^2`.
6. **(The `1/20` bound for `I_inf`.)** For `0 < p <= p_inf`, `|I_inf - 1| <= 1/20`; in fact
   `<= 1/39`.
7. **(Physical action, exact route.)** `|1/(2 I_phys^2) - 1/2| <= K_phys p^2`, where
   `I_phys = sqrt(a)` is the action of the physical inner ellipse. For `0 < p <= p_phys`,
   `|I_phys - 1| <= 1/20`; and if `K_phys p^2 <= 1/4`, `|I_phys - 1| <= 4 K_phys p^2`.
8. **(Thresholds and `d`.)** `p_I, p_inf, p_phys > 0`; `K_n p_I^2 <= 1/80`,
   `K_phys p_phys^2 <= 1/80`, `eta p_inf^2 <= 1/80`; and `p0 = min(p_I, p_inf, p_phys)` is
   positive and depends only on the fixed constants. Every conclusion holds for `0 < p <= p0`
   in the corresponding package, on every safe prefix, with no inequality linking `p` to a band
   width `d`.

The normal-form package is the one the consumer uses, because its `I` is the changed-coordinate
action of note 185 (1). The physical package is a separate exact statement; SJ-HI(7) is not used
to prove SJ-HI(2).

## A. The physical tide is bounded by exact algebra

This section belongs to the **physical package** only. Write `r = r_p = |q_p|`,
`u = N_p.q_p` (so `|u| <= r`), `a = |Y_p + beta q_p|`, `b = |Y_p - alpha q_p|`,
`D_a = a(R_p+a)`, `D_b = b(R_p+b)`, `R = R_p`. Because `|Y + s q|^2 = R^2 + 2 s (N.q) + s^2 r^2`,

    a^2 = R^2 + 2 beta u + beta^2 r^2,     b^2 = R^2 - 2 alpha u + alpha^2 r^2.       (A1)

**The exact factorisation.** Using `1/a - 1/R = (R^2 - a^2)/(aR(R+a))` and `alpha + beta = 1`,

    lam (alpha/a + beta/b - 1/R)
      = -2 lam alpha beta (u/R) (1/D_a - 1/D_b)
        - lam alpha beta^2 r^2/(R D_a) - lam alpha^2 beta r^2/(R D_b).               (A2)

The `O(1)` terms cancel identically; no expansion or truncation enters. Program theorem
`the_tide_bracket_factorizes` checks (A2) exactly for arbitrary real `u, r, R` satisfying (A1).

**The two distances.** `|u| <= R r` and `r <= R/2` give
`R - beta r >= R - r >= R/2` and `R + beta r <= R + r <= 3R/2`, so from (A1)
`R/2 <= a <= 3R/2`; the same holds for `b`. Program theorem
`the_two_distances_are_within_the_band`. The two vectors `Y + beta q` and `Y - alpha q` differ by
`(alpha + beta) q = q`, so the triangle inequality gives `|a - b| <= r`.

**The reciprocal-distance difference.** From `R + a + b <= 4R`,

    |D_a - D_b| = |a-b| (R + a + b) <= 4 R r,
    D_a D_b >= (R/2)(3R/2) * (R/2)(3R/2) = 9 R^4/16,

hence `|1/D_a - 1/D_b| <= 64 r/(9 R^3)`. Program theorem
`the_reciprocal_distance_difference_is_small`.

**The three terms.** With `|u/R| <= r` and the last display,

    |term 1| <= 2 lam alpha beta * r * 64 r/(9 R^3) = 128 lam alpha beta r^2/(9 R^3),
    term 2   <= 4 lam alpha beta^2 r^2/(3 R^3),
    term 3   <= 4 lam alpha^2 beta r^2/(3 R^3).

The second and third add to `4 lam alpha beta r^2/(3 R^3)`. Since
`alpha beta <= (alpha+beta)^2/4 = 1/4`,

    |lam (alpha/a + beta/b - 1/R)| <= (140/9) alpha beta lam r^2/R^3
                                    <= (35/9) lam r^2/R^3.                           (A3)

Program theorems `first_tide_term_upper_is_small`, `first_tide_term_lower_is_small`,
`second_tide_term_is_bounded`, `third_tide_term_is_bounded`, the sum
`the_three_tide_pieces_sum_below_the_constant`, and `the_tide_bracket_upper` /
`the_tide_bracket_lower` check every line of (A3), including both signs.

**The `p` powers.** From `r <= rmax_p` and `R p^2 >= c_p` (physical data), `R^3 p^6 >= c_p^3`,
so `r^2/R^3 <= rmax_p^2 p^6/c_p^3`. Since (A3) already carries `lam`,

    |Psi_p| <= (35/9) lam rmax_p^2 p^6 / c_p^3 = Lambda_p p^6 <= Lambda_p p^2.        (A4)

Program theorems `the_tide_is_at_most_Lambda_p_squared` and
`the_tide_is_at_most_Lambda_p_squared_in_absolute_value`. The inner mean obeys
`|<Psi_p>| <= max |Psi_p| <= Lambda_p p^2`; this is the standard mean bound, not a polynomial
step. None of section A is applied to a normal-form term.

No Taylor formula, no second derivative and no compactness argument is used. This is the
correction to the previous attempt, whose coefficient `16` and `O(p^4)` tail came from a Taylor
remainder; here the whole bound is exact rational algebra.

## B. The reciprocal bound from the normal form

This section belongs to the **normal-form package**. Rewrite (N3) exactly:

    1/(2 I_n^2) - 1/2 = -(E + 1/2) + rho B_n - <Psi_n> + p^12 D + R4.                  (B1)

By (N1), (N2) and (N3): `|E+1/2| <= eta p^2`, `|rho B_n| <= rho b1_n p^2`,
`|<Psi_n>| <= Lambda_n p^2`. By (N3) and `0 < p <= 1`:
`|p^12 D| <= dM p^12 <= dM p^2` and `|R4| <= cn p^4 <= cn p^2`. Adding the five one-sided
bounds in (B1),

    |1/(2 I_n^2) - 1/2| <= (eta + rho b1_n + Lambda_n + dM + cn) p^2 = K_n p^2.       (B2)

Program theorems `the_normal_form_remainders_are_at_most_p_squared` and
`the_reciprocal_of_twice_the_action_squared_is_close_to_half`. This is SJ-HI(2).

## C. The scalar step, every case

Let `y > 0`, `eps0 >= 0` and `|1/(2 y^2) - 1/2| <= eps0`. Then
`1 - 2 eps0 <= 1/y^2 <= 1 + 2 eps0`, so

    1/(1 + 2 eps0) <= y^2 <= 1/(1 - 2 eps0),
    |y^2 - 1| <= 2 eps0/(1 - 2 eps0).

Since `y > 0`, `|y - 1| = |y^2 - 1|/(y + 1) <= |y^2 - 1|`.

* If `eps0 <= 1/4`, then `2 eps0/(1 - 2 eps0) <= 4 eps0`, so `|y - 1| <= 4 eps0`.
* If `eps0 <= 1/80`, then `2 eps0/(1 - 2 eps0) <= (1/40)/(39/40) = 1/39 < 1/20`.

With `y = I_n` and `eps0 = K_n p^2` this gives SJ-HI(3),(4); with `y = I_phys` and
`eps0 = K_phys p^2`, SJ-HI(7); with `y = I_inf` and `eps0 = eta p^2`, SJ-HI(5),(6). The
thresholds satisfy `K_n p_I^2 <= 1/80`, `K_phys p_phys^2 <= 1/80` and `eta p_inf^2 <= 1/80`:
for any `K >= 0`, `K/(1+80K)^2 <= 1/80` is equivalent to `0 <= 1 + 80K + 6400 K^2`. Program theorems
`the_threshold_is_positive`, `the_action_is_close_to_one`,
`the_action_is_one_plus_O_p_squared`, `the_threshold_hypothesis_is_met`,
`the_infinity_threshold_hypothesis_is_met`.

## D. The action at infinity

By definition `I_inf^2 = -1/(2E)`, so `1/(2 I_inf^2) = -E` and

    1/(2 I_inf^2) - 1/2 = -(E + 1/2),     |1/(2 I_inf^2) - 1/2| = |E + 1/2| <= eta p^2.

If `eta p^2 < 1/2` then `E <= -1/2 + eta p^2 < 0`, so `-2E > 0` and `I_inf` is a positive real;
`p <= p_inf` gives `eta p^2 <= 1/80 < 1/2`. Section C then gives SJ-HI(5),(6). This uses only
`(N1)`/`(P1)`, no band and no `d`. Program theorems `the_infinity_action_is_defined`,
`the_infinity_action_is_close_to_one`, `the_infinity_action_is_one_plus_O_p_squared`.

## E. The physical action, with no normal form

The physical inner Kepler energy is `eps = |u_p|^2/2 - 1/r_p`; on the physical inner ellipse
`eps = -1/(2a)` and the action is `I_phys = sqrt(a)`, so `eps = -1/(2 I_phys^2)` exactly. Note 95
section 1 gives `E = eps + rho B_p - Psi_p` exactly. Hence

    E = -1/(2 I_phys^2) + rho B_p - Psi_p,
    |1/(2 I_phys^2) - 1/2| <= (eta + rho b1_p + Lambda_p) p^2 = K_phys p^2,

using only `(P1)`, `(P2)` and (A4). Section C applies with `K_phys`. This
route needs no canonical change and no R4; it is the exact consistency statement behind the
phrase "the inner action is `1 + O(p^2)`". Program theorems
`the_inner_energy_is_minus_one_over_two_action_squared`,
`the_exact_total_energy_is_inner_plus_outer_minus_tide`,
`the_physical_reciprocal_is_close_to_half`, `the_physical_action_is_close_to_one`,
`the_physical_action_is_one_plus_O_p_squared`.

The two routes are **not** mixed. SJ-HI(2)-(6) concern the normal-form action `I_n` of (N3), which
is the object the consumer uses; SJ-HI(7) concerns `I_phys`, with the physical `B_p, q_p, Y_p`.
No physical estimate enters the normal-form route, and no normal-form estimate enters the
physical route. The previous attempt's `O(p^6)` change estimate is therefore not needed.

## F. Consumer, checked

Only one consumer is listed.

* **h4-k4-cnew-traverse-end-energy-tests**
  ([markdown](h4-k4-cnew-traverse-end-energy-tests.md),
  [program](h4-k4-cnew-traverse-end-energy-tests.chem.py)). **Read in full** this pass. Section 1
  writes: "For `|I - 1|, |I_inf - 1| <= 1/20`, `g` lies in `[3/4, 5/4]`
  (`the_factor_is_within_a_quarter_of_one`) ... `I = 1 + O(p^2)` by note 183 (read)." Its
  program's `the_factor_is_within_a_quarter_of_one` evaluates `g` at the corners of
  `[1 - 1/20, 1 + 1/20]^2`; `centred_D_is_t_times_g` uses `t = (I - I_inf)/P` and
  `E = -1/(2 I_inf^2)`.

  The instance matches SJ-HI exactly. The consumer's `I` is the action of note 185 (1), the
  changed-coordinate action of the normal form, i.e. the `I_n` of `(N3)`; its `I_inf` is
  `(-2E)^(-1/2)`; its `P` is `p^2`; its `g` uses the same `E`. SJ-HI(4),(6) give
  `|I - 1| <= 1/20` and `|I_inf - 1| <= 1/20`, and SJ-HI(3),(5) give the `O(p^2)` forms the
  consumer quotes. No consumer statement is weakened, no hypothesis is added, and no case is
  dropped. The consumer's `E-identity` is its own quantitative estimate; it is **not**
  identified here with the exact normal-form rearrangement and is **not** discharged. Its
  `J-far`, `J-traverse` and `J-conj` are likewise untouched and remain its own.

## G. Sources actually read

* [Note 95](../notes/95-b-forced-pair.md) section 1. **Read.** The definitions listed in join 1
  above; nothing else.
* [Note 183](../notes/183-b-polar-torque.md) sections 1 and 2. **Read in full.** The units,
  constants, `L`, `p`, `I = sqrt(a)`, the band, `I = 1 + O(p^2)`, the normal form (1), and the
  sentence that the canonical change is `O(p^6)` in the inner variables, and the size of the
  normal-form mean tide. The normal form and its mean-tide size are used only as the hypotheses
  `(N3)`; the change estimate is **not** used.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 and 2. **Read.** The definition
  `I_inf = (-2E)^(-1/2)`, `t = (I - I_inf)/p^2`, and the compact-band geometry `r = O(1)`,
  `R >= const p^(-2)`; the geometry is used only in the physical package.
* [Note 184](../notes/184-b-polar-band.md) section 1. **Read.** The counterexample's
  `E + 1/2 = o(p^2)`, normalized to `(N1)`/`(P1)`.
* [Note 52](../notes/52-b-averaging.md). **Not read this pass.** Note 183 cites it for the
  averaging recursion behind (1); nothing here rests on it. The normal form is a hypothesis.
* [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md) and its
  program. **Read in full.** See section F.
* [H-CLOSURE](H-CLOSURE.md) sections 1 and 2. **Read**, for the strict-closure rule and the
  second-agent requirement.
* chemlean's `docs/specs/language.md` and `docs/specs/every-case.md`. **Read**, before writing
  the program.
* No outside paper or textbook. No float run.

## H. What is joined by reading, and strictness

* **The normal-form package `(N1)` to `(N3)`.** `(N3)` is note 183 (1) with `n = 4`, including
  `|D| <= dM`, `|R4| <= cn p^4` and the mean-tide size `|<Psi_n>| <= Lambda_n p^2` on the compact
  band. This is the J-source premise of the normal-form route; it is an explicit hypothesis, not
  a claim of another leaf. Deriving it would mean re-proving note 183's averaging recursion,
  which is the source's own content and not this leaf's implication.
* **The physical package `(P1)` to `(P3)`.** The physical band and compact-band geometry are the
  near-binary-circle hypotheses of the exact route; the small total energy is common to both.
* **Standard facts.** The triangle inequality (for `|a-b| <= r`), the inner-mean bound
  `|<Psi_p>| <= max |Psi_p|`, and elementary polynomial inequalities. They are used only in the
  physical package. No other theorem is quoted.
* **No `sorry`.** `--sorries` lists nothing (section I).
* **No open reduction.** Nothing is reduced to another obligation.
* **No missing case.** Every conclusion is stated with explicit thresholds, and the program
  checks both one-sided inequalities of every absolute-value bound.
* **Strict closure.** The implication from the stated hypotheses to SJ-HI(1)-(8) is complete.
  By [H-CLOSURE](H-CLOSURE.md) the independent second-agent check is still required before a
  node is called closed; this author pass does not claim to have performed it.

## I. Checks and run results

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h7-shared-1-h-i-close-to-one-a3.chem.py
    uv run chemlean --sorries three_bodies/leaves/h7-shared-1-h-i-close-to-one-a3.chem.py
    uv run ruff format --check three_bodies/leaves/h7-shared-1-h-i-close-to-one-a3.chem.py
    uv run ruff check three_bodies/leaves/h7-shared-1-h-i-close-to-one-a3.chem.py

Results:

    three_bodies/leaves/h7-shared-1-h-i-close-to-one-a3.chem.py: ok (30 theorems; resting 30 on assumptions)
    three_bodies/leaves/h7-shared-1-h-i-close-to-one-a3.chem.py: ok (30 theorems; resting 30 on assumptions)
    1 file already formatted
    Found 46 errors.

The first two lines are `chemlean` and `chemlean --sorries`; both exit `0`, and `--sorries` lists
no sorry. The 30 "resting on assumptions" are the explicit `with given(...)` hypotheses: the
regime, the positivity of the constants, and the scalar bounds of sections B to E. No theorem is
vacuous. The program uses exact rationals only; no float. `ruff format --check` passes. `ruff
check` reports 46 findings, all the repo idiom for these hand-check programs: 23 `SIM300` Yoda
conditions in the exact examples, 21 `SIM117` nested `with given` blocks (the nesting is required
so that a divisor's positivity is known before the division is parsed), 1 `E501` in a docstring,
and 1 `E741` for the name `I`; it reports no other rule. The same profile is recorded for the
consumer's program and for the sibling H leaves; the final judge runs the full-repo checks.

`--sorries` on `general_theorem.chem.py` was **not** run: this leaf edits no file that program
imports, and the full-repo check belongs to the final judge. Only this markdown and its program
were written; no other file was edited, no commit was made, and chemlean was not touched.
