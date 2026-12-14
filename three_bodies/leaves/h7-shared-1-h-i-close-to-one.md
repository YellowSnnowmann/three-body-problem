# h7-shared-1-h-i-close-to-one: both actions are `1 + O(p^2)` and within `1/20` of one

Shared join **H-I-close-to-one** of the H cluster. Type **J-source (asymptotic)**. This is the
synthesized sound attempt over the three independent attempts [a1](h7-shared-1-h-i-close-to-one-a1.md),
[a2](h7-shared-1-h-i-close-to-one-a2.md), [a3](h7-shared-1-h-i-close-to-one-a3.md) and the prior
independent review recorded in [SHARED-JOIN-AUDIT.md](SHARED-JOIN-AUDIT.md). It supplies, once, the
two bounds that [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md)
takes as hypotheses in `the_factor_is_within_a_quarter_of_one`:

    On the near-binary-circle regime  I = 1 + O(p^2)  and  I_inf = 1 + O(p^2);
    in particular  |I - 1|, |I_inf - 1| <= 1/20.

Program: [h7-shared-1-h-i-close-to-one.chem.py](h7-shared-1-h-i-close-to-one.chem.py).

**Joins made by reading (no program checks these).**

1. Note 95 section 1, **definitions only**: `eps = |u|^2/2 - 1/r`, `B = |V|^2/2 - K/R`,
   `E = eps + rho B - Psi`, `Psi = lam[alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R]`, the units,
   `alpha + beta = 1`, `lambda`, `rho`, `K`. Used as definitions of the physical variables, not as
   theorems, and only in the physical cross-check.
2. Note 183 section 1 and note 185 sections 1-2, **the normal-form asymptotic**: the regime
   `E = -1/2 + O(p^2)`, the fixed band `0 < b0 <= -B/p^2 <= b1`, `I = 1 + O(p^2)`, the normal form
   `E = -1/(2I^2) + rho B - <Psi> + p^12 D + O(p^n)` with `n = 4`, and the changed-action identity
   of note 185 (1) with `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)`. These are the
   J-source premises `(N1)`-`(N3)` below, not claims of another leaf.
3. Note 185 section 1, **the definition** `I_inf = (-2E)^(-1/2)`, `t = (I - I_inf)/p^2`, and the
   sentence that its `I` is "the inner Kepler action after a single change of coordinates".
4. Note 184 section 1: the counterexample's `E + 1/2 = o(p^2)`, normalized to `|E + 1/2| <= eta p^2`.
5. In the **physical cross-check only**, the vector geometry: `|Y + beta q|`, `|Y - alpha q|` are at
   least `R/2` when `r <= R/2`, and the difference-of-squares bound on `|R - |Y + beta q||`. These
   are hand inequalities; the normal-form route, which is the consumer's route, uses none of them.
6. The independent second-agent check of [H-CLOSURE](H-CLOSURE.md) is external to this pass.

Nothing else is read. No claim of another leaf is used, no outside paper, no float run.

**Status: proved-conditional; `strict_closed = false`.** The implication from the stated packages
to both `1/20` bounds and both `O(p^2)` forms is proved for every case, with explicit positive
thresholds free of the band width `d`, and checked by the companion program (13 theorems, no
`sorry`, no open reduction, no missing case). Two residuals keep it from strict closure. (1) The
changed action `I` of the consumer is note 185 (1)'s action; the identity `(N3)` relating it to
`E` is the note 183/185 normal-form asymptotic, which is the J-source premise. It is read from the
named source, its averaging derivation (note 52's periodic primitive) is not re-proved in-tree, and
the earlier repair that used it was independently returned `sound-with-fixes, strict_closed=false`.
(2) H-CLOSURE's independent second-agent check of this pass is not performed here. The
**physical-action** half is strict on its own terms: it uses the exact note 95 identity and exact
tide algebra, with no normal form and no source asymptotic.

## The shared statement

Use note 95 section 1 units: floor one, inner gravitational parameter one, mass fractions
`alpha, beta > 0` with `alpha + beta = 1`, third mass `gamma`, `K = 1 + gamma`, `nu = alpha beta`,
`lambda = gamma/nu`, `rho = lambda/K`, and `p = rho sqrt(K)/|L|` with `L = s + rho h` the conserved
total spin. Write `q, u, Y, V` for physical Jacobi data, `r = |q|`, `R = |Y|`,

    eps = |u|^2/2 - 1/r,     B = |V|^2/2 - K/R,
    Psi = lambda [alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R],
    E   = eps + rho B - Psi.

Fix constants `eta > 0`, `b1 >= 0`, `lambda > 0`, `c > 0`, `rmax > 0`, `dM >= 0`, `cn >= 0`,
`X > 0`, `c_F >= 0`, all free of `p` and of any band width `d`.

**Normal-form package `(N)`** (the consumer's route). In the changed coordinates of note 185 (1) /
note 183 (1), let `B_n` be the outer energy, `<Psi_n>` the inner-longitude mean of the tide, `D`
the `p^12` coefficient, and `R4` the remainder. Suppose, uniformly on the safe prefix,

    (N1)  |E + 1/2| <= eta p^2,
    (N2)  |B_n| <= b1 p^2,
    (N3)  E = -1/(2 I^2) + rho B_n - <Psi_n> + p^12 D + R4,   I > 0,
          |<Psi_n>| <= Lambda_n p^2,   |D| <= dM,   |R4| <= cn p^4.

`(N1)` is note 183's `E = -1/2 + O(p^2)`; `(N2)` is its fixed band; `(N3)` is note 185 (1) after
absorbing `U`'s `O(p^12 xi^3)` into `p^12 D` and `F`'s exponential into `R4` (see section G). The
action `I` of `(N3)` is exactly the changed-coordinate action that note 185 section 1 names and the
consumer uses; no physical action is put in its place.

**Physical package `(P)`** (the exact cross-check). Let `I_phys = sqrt(a)` be the physical inner
action, `eps = -1/(2 I_phys^2)` exactly, `B_p = |V|^2/2 - K/R` the physical outer energy, `Psi_p`
the physical tide. Suppose

    (P1)  |E + 1/2| <= eta p^2,
    (P2)  |B_p| <= b1 p^2,
    (P3)  r <= rmax,   R p^2 >= c,   p^2 <= c/(2 rmax)   (hence r <= R/2).

**Infinity package `(I)`.** `I_inf = (-2E)^(-1/2)` with `|E + 1/2| <= eta p^2`.

Put `Lambda_n >= 0` fixed,
`K_n = eta + rho b1 + Lambda_n + dM + cn`,
`Lambda_p = 18 alpha beta lambda rmax / c^2`,
`K_phys = eta + rho b1 + Lambda_p`, and the thresholds

    p_I    = min(1/(1 + 80 K_n), p_F),    p_phys = 1/(1 + 80 K_phys),    p_inf = 1/(1 + 80 eta),

where `p_F > 0` is any positive number with `exp(-b0/p^3) <= p^4` for `0 < p <= p_F` (section G;
it is needed only when `(N3)` is read from note 185 (1), and may be dropped when `(N3)` is read
directly from note 183 (1), whose remainder is already `O(p^4)`). All thresholds are positive and
at most one; `p0 = min(p_I, p_phys, p_inf)` is free of `d`.

**SJ-HI.**

1. **(Changed reciprocal bound.)** Under `(N)`: `|1/(2 I^2) - 1/2| <= K_n p^2`.
2. **(Changed action, `O(p^2)` and `1/20`.)** Under `(N)`, for `0 < p <= p_I`:
   `|I - 1| <= 4 K_n p^2` and `|I - 1| <= 1/39 < 1/20`.
3. **(Infinity.)** Under `(I)`: `|1/(2 I_inf^2) - 1/2| = |E + 1/2| <= eta p^2`; for `0 < p <= p_inf`,
   `|I_inf - 1| <= 4 eta p^2` and `|I_inf - 1| <= 1/39 < 1/20`, and `E < 0` so `I_inf` is the
   positive real `(-2E)^(-1/2)`.
4. **(Physical action, exact route.)** Under `(P)`: `|1/(2 I_phys^2) - 1/2| <= K_phys p^2`; for
   `0 < p <= p_phys`, `|I_phys - 1| <= 4 K_phys p^2` and `|I_phys - 1| <= 1/39 < 1/20`.
5. **(Thresholds and `d`.)** `p_I, p_inf, p_phys > 0`; `K_n p_I^2 <= 1/80`,
   `K_phys p_phys^2 <= 1/80`, `eta p_inf^2 <= 1/80`; every conclusion holds for `0 < p <= p0` in the
   corresponding package, on every safe prefix, with no inequality linking `p` to a band width `d`.

SJ-HI(1)-(2) and (3) are the exact shared statement for the consumer's `I` and `I_inf`. SJ-HI(4)
is a second, independent proof for the physical action; it is not used to prove SJ-HI(1)-(2).

## A. The normal-form reciprocal bound

Rearrange `(N3)` exactly (program theorem `the_changed_reciprocal_bound` and
`the_normal_form_remainders_are_at_most_p_squared`):

    1/(2 I^2) - 1/2 = -(E + 1/2) + rho B_n - <Psi_n> + p^12 D + R4.               (A1)

By `(N1)`, `|E + 1/2| <= eta p^2`; by `(N2)`, `|rho B_n| <= rho b1 p^2`; by `(N3)`,
`|<Psi_n>| <= Lambda_n p^2`, `|p^12 D| <= dM p^12 <= dM p^2` and `|R4| <= cn p^4 <= cn p^2` for
`0 < p <= 1`. Adding the five one-sided bounds in (A1),

    |1/(2 I^2) - 1/2| <= (eta + rho b1 + Lambda_n + dM + cn) p^2 = K_n p^2.       (A2)

This is SJ-HI(1). Every step is scalar algebra; the program checks both signs of (A1) and of the
remainder bounds.

## B. The scalar step, every case

Let `y > 0`, `eps0 >= 0`, and `|1/(2 y^2) - 1/2| <= eps0`. With `z = 1/y^2`,
`|z - 1| <= 2 eps0`, so

    1/(1 + 2 eps0) <= y^2 <= 1/(1 - 2 eps0),     |y^2 - 1| <= 2 eps0/(1 - 2 eps0).

For `y > 0`, `|y - 1| = |y^2 - 1|/(y + 1) <= |y^2 - 1|`.

* If `eps0 <= 1/80`, then `2 eps0/(1 - 2 eps0) <= (1/40)/(39/40) = 1/39 < 1/20`.
* If `eps0 <= 1/4`, then `1 - 2 eps0 >= 1/2` and `2 eps0/(1 - 2 eps0) <= 4 eps0`.

The program proves both for every `y > 0` and every allowed `eps0`
(`the_action_is_within_one_twentieth`, `the_action_is_one_plus_O_p_squared`,
`the_threshold_is_positive`).

For `0 < p <= p_I <= 1/(1 + 80 K_n)` one has `K_n p^2 <= K_n/(1 + 80 K_n)^2 <= 1/80`, since
`80 K_n <= (1 + 80 K_n)^2` is `0 <= 1 + 80 K_n + 6400 K_n^2`. Hence with `y = I`,
`eps0 = K_n p^2`, (A2) gives `|I - 1| <= 1/39 < 1/20` and, using `K_n p^2 <= 1/80 <= 1/4`,
`|I - 1| <= 4 K_n p^2`. This is SJ-HI(2). The same argument with `K_phys` and `p_phys` is
SJ-HI(4), and with `eta` and `p_inf` is SJ-HI(3) below.

## C. The action at infinity

By definition `I_inf = (-2E)^(-1/2)`, so `I_inf^2 = -1/(2E)` and `1/(2 I_inf^2) = -E`. Hence

    1/(2 I_inf^2) - 1/2 = -(E + 1/2),     |1/(2 I_inf^2) - 1/2| = |E + 1/2| <= eta p^2.

The program's `the_infinity_action_is_within_one_twentieth` and
`the_infinity_action_is_one_plus_O_p_squared` prove the two bounds from this identity alone. For
`0 < p <= p_inf` we have `eta p^2 <= 1/80`, so `E <= -1/2 + 1/80 < 0`; hence `-2E > 0` and `I_inf`
is the positive real `(-2E)^(-1/2)` (program `the_total_energy_is_negative`). No band, no normal
form and no `d` enters. This is SJ-HI(3).

## D. The physical action, exact route

For the physical inner ellipse the Kepler energy is `eps = |u|^2/2 - 1/r = -1/(2 a)` and the action
is `I_phys = sqrt(a)`, so `eps = -1/(2 I_phys^2)` exactly (program
`the_inner_energy_is_minus_one_over_two_action_squared`). Note 95 section 1 gives
`E = eps + rho B_p - Psi_p` exactly, hence

    E = -1/(2 I_phys^2) + rho B_p - Psi_p,
    1/(2 I_phys^2) - 1/2 = -(E + 1/2) + rho B_p - Psi_p.                          (D1)

This route uses no normal form, no `D`, no `R4` and no coordinate change. It needs only the exact
note 95 identity and a bound on `Psi_p`.

## E. The physical tide, by exact algebra

This section is used only by the physical cross-check, never by the normal-form route. Write
`r = |q|`, `R = |Y|`, `A = |Y + beta q|`, `B = |Y - alpha q|`. When `r <= R/2`, every point of the
segment from `Y` to `Y + beta q` has modulus at least `R - r >= R/2`, so `A >= R/2`, and likewise
`B >= R/2`. From `|Y.q| <= R r` and the difference of squares,

    R^2 - A^2 = -2 beta (Y.q) - beta^2 r^2,     |R^2 - A^2| <= 2 beta R r + beta^2 r^2,
    |R - A| = |R^2 - A^2|/(R + A) <= (2 beta R r + beta^2 r^2)/(3R/2)
            <= (4 beta + beta^2) r / 3,

where `r/R <= 1/2` and `R + A >= 3R/2` were used. The same holds with `alpha` and `B`. Therefore

    |1/A - 1/R| = |R - A|/(A R) <= [(4 beta + beta^2) r/3] / (R^2/2)
               <= (8 beta + 2 beta^2) r/(3 R^2) <= (8 beta + 2 beta^2) r/R^2,

and likewise `|1/B - 1/R| <= (8 alpha + 2 alpha^2) r/R^2`. Since `alpha + beta = 1`,

    |alpha/A + beta/B - 1/R|
      <= alpha (8 beta + 2 beta^2) r/R^2 + beta (8 alpha + 2 alpha^2) r/R^2
       = [16 alpha beta + 2 alpha beta(alpha + beta)] r/R^2
       = 18 alpha beta r/R^2.

With `r <= rmax` and `R p^2 >= c`, `r/R^2 <= rmax p^4/c^2`; hence

    |Psi_p| <= lambda * 18 alpha beta rmax p^4/c^2 = Lambda_p p^4 <= Lambda_p p^2   (0 < p <= 1).

This is exact algebra: the first-order terms cancel between the two denominators, and no Taylor
formula, derivative or analysis base enters. The program checks the cancellation
(`the_first_order_tide_terms_cancel`), the inverse-distance step
(`the_inverse_distance_difference_is_small`) and the whole scalar assembly
(`the_tide_is_at_most_Lambda_p_squared`). The two vector facts `A, B >= R/2` and the
difference-of-squares bound are hand inequalities, listed as join 5 above.

Under `(P)`, (D1) and this bound give

    |1/(2 I_phys^2) - 1/2| <= |E + 1/2| + rho|B_p| + |Psi_p|
                            <= (eta + rho b1 + Lambda_p) p^2 = K_phys p^2,

which is the first half of SJ-HI(4); the scalar step of section B then gives the `1/20` and
`O(p^2)` forms (`the_physical_reciprocal_bound`). The geometry `r <= R/2` follows from `(P3)`:
`r/R <= rmax p^2/c <= 1/2` because `p^2 <= c/(2 rmax)` (`the_inner_separation_is_at_most_half_the_outer_radius`);
it is derived, not added as a hidden hypothesis.

## F. The two routes are not mixed

SJ-HI(1)-(3) concern the changed action `I` and `I_inf` of note 185 (1), with the normal-form
`B_n`, `<Psi_n>`, `D`, `R4` and the normal-form mean-tide size. No physical estimate is applied to
a normal-form term: `(N3)` carries `|<Psi_n>| <= Lambda_n p^2` as its own hypothesis, so the
vector tide bound of section E is never used there. Conversely, SJ-HI(4) concerns the physical
action `I_phys` with the physical `B_p`, `Psi_p`, and never uses `(N3)`. In particular the physical
`B_p` and the normal-form `B_n` are never identified, which was the first defect of the prior
review. The changed-action bound is not obtained by transferring an estimate from the physical
action through the `O(p^6)` canonical change; it is proved directly from `(N3)`, so no unstated
change constant enters.

The prior review's second defect was the geometric condition `r <= R/2` assumed without its
small-`p` threshold. Here the physical route derives it from `p^2 <= c/(2 rmax)` and includes the
threshold in `p_phys`; the normal-form route does not need it at all. The third defect was
identifying the consumer's quantitative `E-identity` with the exact normal-form rearrangement. Here
they are kept distinct: the consumer's `E-identity` is its own estimate `(E)`, and this leaf
neither proves nor discharges it. It uses only `(N3)`, which is the normal form at the level of
the changed coordinates.

## G. Absorbing the source remainders into `(N3)`

Note 185 (1) reads `E = -1/(2 I^2) + rho B + U + F` with `U = -<Psi> + O(p^12 xi^3)` and
`F = O(exp(-b0/p^3) xi^3)`, `xi = 1/(p^2 R) <= X` on the compact band. Write `|O(p^12 xi^3)| <=
c_U X^3 p^12` and set `dM = c_U X^3`; then `U = -<Psi> + p^12 D` with `|D| <= dM`. Write
`|F| <= c_F X^3 exp(-b0/p^3)`; since `exp(-b0/p^3) <= p^4` for all sufficiently small positive
`p` (an exponential beats every power), set `cn = c_F X^3` and restrict to `0 < p <= p_F`, where
`p_F > 0` depends only on `b0`. Then `|F| <= cn p^4`. This converts note 185 (1) into `(N3)`.
The elementary limit `exp(-b0/p^3)/p^4 -> 0` is the only real-analysis fact used, and it supplies
a threshold, not any dynamics. Note 183 (1) already displays `p^12 D + O(p^n)` with `n = 4`, and
its `O(p^6)` inner canonical change is not used as an estimate here.

## H. Every case, and why no counterexample exists

The statement is asserted only on the near-binary-circle regime. Inside it, for `0 < p <= p0`:

* `(N1)` and `(N2)` place `E` within `eta p^2` of `-1/2` and `B_n` within `b1 p^2` of zero; `(A2)`
  bounds the reciprocal defect by `K_n p^2`, and section B converts it to `|I - 1| <= 1/39 < 1/20`.
* `I_inf` is bounded by `(I)` alone; `E < 0` follows from `eta p^2 <= 1/80`, so the square root is
  on its stated real branch.
* The physical route is bounded by exact algebra, with `r <= R/2` derived from `(P3)`.

There is no case split on the band width `d`: every constant and threshold is built from
`eta, b1, lambda, rmax, c, dM, cn, X`, none of which depends on `d`, and no step assumes an
inequality between `p` and `d`. A would-be counterexample with `|I - 1| > 1/20` would need
either `|1/(2 I^2) - 1/2| > K_n p^2`, contradicting `(A2)` and the five displayed bounds, or
`K_n p^2 > 1/80` at `p <= p_I`, contradicting `K_n p_I^2 <= 1/80`. Outside the regime the leaf
makes no claim. The scalar step was also checked adversarially: its worst case is the endpoint
`eps0 = 1/80`, which gives `|I - 1| <= 1/39`, strictly inside `1/20`.

## Consumer, checked

Only one consumer is listed.

* **h4-k4-cnew-traverse-end-energy-tests** ([markdown](h4-k4-cnew-traverse-end-energy-tests.md),
  [program](h4-k4-cnew-traverse-end-energy-tests.chem.py)). **Read in full** this pass. Its
  section 1 states: "For `|I - 1|, |I_inf - 1| <= 1/20`, `g` lies in `[3/4, 5/4]`
  (`the_factor_is_within_a_quarter_of_one`) ... `I = 1 + O(p^2)` by note 183 (read)." Its program
  `centred_D_is_t_times_g` uses `t = (I - I_inf)/P` and `E = -1/(2 I_inf^2)`, and
  `the_factor_is_within_a_quarter_of_one` evaluates `g` at the corners of `[1 - 1/20, 1 + 1/20]^2`.

  Its `I` is the changed-coordinate action of note 185 section 1, i.e. the `I` of `(N3)`; its
  `I_inf` is `(-2E)^(-1/2)`; its `P` is `p^2`; its `E` is the same total energy. SJ-HI(2) and
  SJ-HI(3) give `|I - 1| <= 1/20` and `|I_inf - 1| <= 1/20` verbatim, and SJ-HI(2)-(3) give the
  `O(p^2)` forms the consumer quotes. No consumer statement is weakened, no hypothesis is added,
  and no case is dropped. The consumer's `E-identity`, `J-far`, `J-traverse` and `J-conj` remain
  its own obligations; this leaf removes only its note-183 read `I = 1 + O(p^2)`.

## Sources actually read

* [Note 95](../notes/95-b-forced-pair.md) section 1. **Read.** Definitions of `eps`, `B`, `E`,
  `Psi`, the units, `lambda`, `rho`, `K`; nothing proved there is used.
* [Note 183](../notes/183-b-polar-torque.md) sections 1 and 2. **Read in full.** Units, `L`, `p`,
  `I = sqrt(a)`, `E = -1/2 + O(p^2)`, the band, `I = 1 + O(p^2)`, the normal form (1), the
  `O(p^6)` inner change (not used as an estimate), and the sentence "All coordinates henceforth
  refer to (1)" that fixes the meaning of the changed action. Section 2 read, not used.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 and 2. **Read.** `I_inf =
  (-2E)^(-1/2)`, `t = (I - I_inf)/p^2`, "I is the inner Kepler action after a single change of
  coordinates", the identity (1) with its `U` and `F` sizes, the compact-band geometry
  `r, |s| = O(1)`, `R >= const p^-2`, `xi <= X`.
* [Note 184](../notes/184-b-polar-band.md) section 1. **Read.** `E + 1/2 = o(p^2)`, normalized to
  `(N1)`/`(P1)`.
* [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md) and its program.
  **Read in full.** See "Consumer, checked".
* [H-CLOSURE](H-CLOSURE.md) sections 1, 5 and 6. **Read**, for the strict-closure and second-agent
  rules.
* [SHARED-JOIN-AUDIT.md](SHARED-JOIN-AUDIT.md). **Read.** It records the prior independent
  `sound-with-fixes, strict_closed=false` verdict and the H8 repair's same verdict.
* The three attempts and their programs: **read in full / checked**. Their fixes are incorporated:
  a1/a2's exact physical route, a2's explicit remainder and transfer thresholds, a3's separation
  of packages and its direct use of the note 185 changed action.
* [Note 52](../notes/52-b-averaging.md). **Not read this pass.** Note 183 cites it for the
  averaging recursion behind (1); nothing here rests on it, because (1) is taken as the explicit
  hypothesis `(N3)`.
* Chemlean's `docs/specs/language.md` and `docs/specs/every-case.md`. **Read**, before writing the
  program.

No outside paper. No float run.

## What is joined by reading, and the precise blocker

* **The changed-action identity `(N3)`.** It is note 185 (1) / note 183 (1) with its remainder and
  mean-tide sizes, read from the named source. This is the J-source premise and the one
  load-bearing read. Its averaging derivation would need note 52's periodic primitive and the
  exponential change of note 185 section 2, neither of which is re-proved in-tree. Making it
  strict would mean re-proving note 183's averaging recursion and its error estimates inside the
  tree, which is the source's own content, not this leaf's implication.
* **The name identification.** The consumer's `I` is the changed-coordinate action of note 185
  section 1; matching it to the `I` of `(N3)` is the source's own definition, but it is still a
  hand name join, not a program step.
* **The physical vector geometry.** `A, B >= R/2` and the difference-of-squares bound in section E
  are hand inequalities. They affect only the auxiliary physical route; the normal-form route does
  not use them.
* **No `sorry`.** `--sorries` lists nothing.
* **No open reduction.** Nothing is reduced to another obligation.
* **No missing case.** Every conclusion carries an explicit positive threshold and is checked for
  both signs; the scalar step is proved for every `y > 0` and every allowed `eps0`.
* **The exact blockers to `strict_closed = true`.** (1) `(N3)` is the unproved note 183/185
  asymptotic (and the H8 repair using it was independently returned non-strict). (2) The
  independent second-agent check required by H-CLOSURE is external to this author pass. The
  physical-action half is strict on its own terms, conditional only on the regime `(P)` and the
  exact note 95 definitions, but it is not the action the consumer uses.

## Checks and run results

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h7-shared-1-h-i-close-to-one.chem.py
    uv run chemlean --sorries three_bodies/leaves/h7-shared-1-h-i-close-to-one.chem.py
    uv run ruff check three_bodies/leaves/h7-shared-1-h-i-close-to-one.chem.py
    uv run ruff format --check three_bodies/leaves/h7-shared-1-h-i-close-to-one.chem.py

Exact outputs:

    both actions are 1 + O(p^2) and within 1/20 of one for small p
    three_bodies/leaves/h7-shared-1-h-i-close-to-one.chem.py: ok (13 theorems; resting 13 on assumptions)
    All checks passed!
    1 file already formatted

The first line is printed by both `chemlean` and `chemlean --sorries`, each exit `0`; `--sorries`
lists no sorry. The 13 "resting on assumptions" are the `with given(...)` antecedents: the exact
energy identities, the tide cancellation and inverse-distance inequalities, the normal-form
remainder bounds, the two reciprocal bounds, the scalar hypotheses, the threshold, and the
infinity identities. No theorem is vacuous and none checks an `0 == 0` identity. The program uses
exact rationals only; no float appears.

`uv run chemlean --sorries three_bodies/general_theorem.chem.py` was **not** run: this leaf edits
no file that program imports, and the full-repo check belongs to the final judge. Only this
markdown and its program were written; no other file was edited, no commit was made, and chemlean
was not touched.
