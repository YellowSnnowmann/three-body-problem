# h7-shared-3-h-j-band-a1: the outer eccentricity on the band lies in `[d, 1-d]`

Shared join **H-J-BAND** (type **J-source, domain**). It closes once the read step that
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)
carries in its header (lines 27 to 29) and in section 4: on the band the outer eccentricity
`e = |A_ecc|` lies in the fixed interval `[d, 1 - d]` with `0 < d < 1/2`. The statement is the
eccentricity range of the domain `B(d, V)` in
[r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 1, not a dynamical claim. No consumer statement
changes, no bound is widened, and no case is dropped.

This is independent attempt 1 of 3: an independent agent's pass, not a blind one. The earlier
[h6-shared-join-33-h-j-band](h6-shared-join-33-h-j-band.md) proof and program were read before
writing; this leaf re-derives the statement and every algebraic consequence, agrees with that
leaf on all of them, and records one difference in verdict under "Strictness" below.

**Status: proved; not strictly closed.** Every exact consequence is ordered-field arithmetic
checked by the companion program for free reals. There is no `sorry`, no open reduction, no
missing case, no analysis base in the proof of record and no float run. The window is the
J-source this leaf introduces: it is the definition of the band domain, and taking an introduced
domain hypothesis as the premise is the content of a J-source, not a join made by reading a
proved claim elsewhere. The only remaining bar to `strict_closed = true` is the independent
second-agent check required by [H-CLOSURE](H-CLOSURE.md), which a first attempt cannot supply
for itself.

Program: [h7-shared-3-h-j-band-a1.chem.py](h7-shared-3-h-j-band-a1.chem.py).

## The shared statement

Use the coordinates of note 183 (1) and (2). The **outer eccentricity vector** is

    A_ecc = X f + Y1 g,      e := |A_ecc| = sqrt(X^2 + Y1^2),      W = 1 + X x + Y1 y,

with `f, g` the orthonormal outer frame of note 183 section 2 and `x = cos theta`,
`y = sin theta`. Thus also `W = 1 + e cos(theta - theta_0)` with `X = e cos theta_0`,
`Y1 = e sin theta_0`. Note 183 writes the vector `A`; this leaf and the consumer write `A_ecc`
to keep it distinct from the advance `A = lam_1 - lam_0`.

Take the domain `B(d, V)` of [r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 1: for `0 < d < 1/2`
and `V > 0`, the entries satisfy `0 < b0 <= -B/p^2 <= b1 < K/2`, `|u| <= K`, `|v_new| <= V`,
`0 < p <= p0(d, V)`, and

    d <= |A| <= 1 - d.                                                        (HJB window)

Here `d` is a constant of the band, chosen once; it does not depend on `p`, on `V` or on the slow
data. This is the eccentricity clause of the domain, and `A` in it is `A_ecc`.

**HJB.** For every state of `B(d, V)`:

1. **(Nonempty window.)** `d < 1 - d` and `1 - 2d > 0`.
2. **(Inside note 183's band.)** `0 < d <= e <= 1 - d < 1`, hence `0 < e < 1`. Thus note 183
   section 1's hypothesis `0 < |A| < 1` holds on `B(d, V)`: the uniform window is a sub-band of
   note 183's compact band, not a change of it.
3. **(Squared bounds and reciprocal.)** `d^2 <= e^2 <= (1 - d)^2` and `e^2 > 0`. With
   `e^2 = X^2 + Y1^2 = |A_ecc|^2`, also `1/e^2 <= 1/d^2`. This is the bound behind the division
   by `|A|^2` in row 3 of r3-k4-cnew-rows.
4. **(Kepler base.)** `1 - e^2 >= 1 - (1 - d)^2 = d(2 - d) > 0`. The ellipse factor
   `(1 - e^2)^(-3/2)` is defined on the window and bounded above by `(d(2 - d))^(-3/2)`,
   uniformly in the band.
5. **(Weight.)** For every `t = cos(theta - theta_0)` with `-1 <= t <= 1`, and `W = 1 + e t`,

       d <= 1 - e <= W <= 1 + e <= 2 - d,      in particular W >= d > 0.

   So the outer radius `R = Q/W` of note 183 section 2 is regular on the window.
6. **(Endpoint bases.)** At `e = d` the Kepler base is `1 - d^2`; at `e = 1 - d` it is
   `1 - (1 - d)^2 = d(2 - d)`. For `0 < d < 1/2`,

       0 < d(2 - d) < 1 - d^2,      because (1 - d^2) - d(2 - d) = 1 - 2d > 0.

   This is the exact base order behind the positive spread of the Kepler period factor across
   the window. The monotonicity of `u -> u^(-3/2)` that converts the base order into a spread is
   the consumer's own elementary step and is not re-proved here.

Every item is ordered-field arithmetic in the free reals `d, e, t`. No square root is taken:
`e^2` is the primitive object. Items 1 to 6 hold for every `0 < d < 1/2` and every `e` in the
window, including both endpoints. No mass ratio, no `p` and no sign of a slow variable enters.

## Where the window comes from

Two readings must be kept apart, because the consumer cites note 183 (1) and rows section 1
together.

* **As the domain clause (HJB window).** `B(d, V)` is defined by the inequality
  `d <= |A| <= 1 - d`. For a state of `B(d, V)`, the statement is an unpacking of the definition:
  `e = |A_ecc| = |A|`, so `d <= e <= 1 - d`, and `d` is fixed because it is a parameter of the
  domain. The proof of record is exactly this unpacking plus items 1 to 6. Nothing is read from
  another leaf.
* **As a consequence of note 183's compact band.** Note 183 section 1 assumes `0 < |A| < 1` on a
  fixed compact band. If `|A|` is continuous on that compact set, it attains a minimum `m > 0`
  and a maximum `M < 1`, and the supplementary algebra at the end of the program builds a fixed
  `d` with `0 < d < 1/2` and `d <= |A| <= 1 - d`. This derivation uses the extreme value theorem,
  a standard analysis base that chemlean cannot check. It is recorded so a reader sees that the
  uniform window is consistent with note 183's hypotheses, not that the proof of record needs it.

The consumer's stronger phrase that `e` **runs over** the interval is a different obligation.
It is the range reading used by [h6-shared-join-34-h-j-spread](h6-shared-join-34-h-j-spread.md)
and [h6-shared-join-35-h-j-ivt](h6-shared-join-35-h-j-ivt.md), not by this containment join. This
leaf proves containment and does not claim a dynamical attainment theorem.

## Consumer

One consumer is listed in the task.

* **h4-k4-cnew-physical-per-circuit-impossible** (read at the header, in section 4 and in section
  5, with the band and advance lines inspected directly). Its header (lines 27 to
  29) writes "`A = 2 pi / (p^3 sqrt(K) (1 - e^2)^(3/2)) (1 + O(p^2))` with `e = |A_ecc|`,
  `A_ecc = X f + Y1 g` ... on the band `e` runs over the fixed interval `[d, 1-d]`". Section 4
  writes "The band constrains `e = |A_ecc|` to the fixed interval `[d, 1 - d]` (note 183 (1),
  rows section 1)." That is HJB items 1 to 2 with the same `A_ecc` and the same `d`.

  Section 4 and (4.1) use:

  * `W = 1 + e cos(theta - theta_0)` and `int dtheta / W^2`: item 5 gives `W >= d > 0`, so the
    integrand is regular on the window;
  * the factor `(1 - e^2)^(-3/2)`: item 4 gives the positive floor `d(2 - d)` for the base,
    hence an upper bound on the factor;
  * the spread: item 6 gives `0 < d(2 - d) < 1 - d^2`, the exact base order. The consumer's
    sentence "smooth and strictly increasing in `e` on `[d, 1-d]`" is its own calculus step,
    supplied in join 34.

  Its program `the_kepler_period_spread_makes_the_advance_spread_exceed_pi` takes `c0 > 0` and
  `p^3 (2 pi) <= c0` as hypotheses and checks the arithmetic `c0 / p^3 >= pi`. The positive `c0`
  is `c(d)` of section 4, whose base data are items 3, 4 and 6. The program's hypothesis is
  exactly the resulting positive constant. Nothing in the consumer is weakened, no hypothesis is
  added, and no case is dropped.

## Sources actually read

* [Note 183](../notes/183-b-polar-torque.md): **read in full this pass** (sections 1 to 4).
  Used: section 1's compact band and `0 < |A| < 1`; section 2's definitions
  `A = X f + Y1 g`, `N = x f + y g`, `W = 1 + X x + Y1 y`, `R = Q/W`, `Q = H^2/K` and the
  section `theta = 0 mod 2 pi`; the Kepler limit of section 1. Sections 3 and 4 were read; nothing
  here rests on them.
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md): the statement and section 1 **read in full this pass**;
  sections 3 and 4 for the constant dependence. Used: the domain `B(d, V)` with `0 < d < 1/2` and
  `d <= |A| <= 1 - d`; the sentence "Note 183 assumes `0 < |A| < 1` on a compact band, so this is
  a precision, not a change"; the dependence of the `O`-constants on `d`.
* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read at the header, in section 4 and in section 5**, and its program read at the header and at
  the band/advance section.
* [H-CLOSURE](H-CLOSURE.md): **read** for the strict-closure rule.
* [h6-shared-join-24-h-start-energy-band](h6-shared-join-24-h-start-energy-band.md): **read**
  for the precedent on an introduced band hypothesis (see "Strictness").
* [h6-shared-join-33-h-j-band](h6-shared-join-33-h-j-band.md) and its program: **read after
  writing this leaf**, for comparison only; nothing here rests on it.
* Chemlean's `docs/specs/language.md` (editable checkout at `/home/ubuntu/work/chemlean`): **read**
  before writing the program.
* No outside paper or textbook. No float run.

## What is definition and what is not

1. **`A_ecc = X f + Y1 g`, `e = |A_ecc|`, `e^2 = X^2 + Y1^2` and `W = 1 + X x + Y1 y`** are
   definitions from note 183 section 2. The identity `W = 1 + e cos(theta - theta_0)` is the
   definition of `theta_0`.
2. **`0 < |A| < 1`** is note 183 section 1's fringe hypothesis on its fixed compact band. HJB
   item 2 checks that the uniform window lies inside it; the window is a sub-band, not a
   weakening.
3. **The window `d <= |A| <= 1 - d`** is the eccentricity clause of the domain `B(d, V)`. This is
   the J-source. The leaf does not derive the band and does not claim a state exists; it proves
   the implication from the window, exactly as join 24 proves the implication from an introduced
   initial-condition band.
4. **The extreme-value remark** is supplementary. If adopted, it adds the standard analysis base
   "a continuous function on a compact set attains its bounds"; it is not part of the proof of
   record, which takes the domain clause as premise.

## Joins made by reading

**None.** The window is the introduced domain hypothesis; taking it as the premise is the
content of a J-source. The identification of note 183's `A` with the consumer's `A_ecc` is a
renaming, not a mathematical step. Every algebraic consequence is checked by the companion
program.

## Strictness and the earlier leaf

[H-CLOSURE](H-CLOSURE.md) bars a "join made only by reading a proved claim elsewhere". An
introduced domain or initial-condition hypothesis is not such a join. The independently strict
join [h6-shared-join-24-h-start-energy-band](h6-shared-join-24-h-start-energy-band.md) is exactly
this shape: its fixed band "is the counterexample's initial-condition hypothesis (a J-source)",
its joins section says "None", and its independent review returned `strict_closed = true`. This
leaf follows that precedent.

The earlier [h6-shared-join-33-h-j-band](h6-shared-join-33-h-j-band.md) proved the same statement
and the same consequences, but recorded the J-source itself as a second blocker to strict
closure. Under the join-24 precedent that second blocker does not hold. The earlier leaf also
spent a section on the range reading; that belongs to joins 34 and 35, which prove the spread and
the intermediate value step. Neither difference changes any claim or bound.

**Exact blocker to `strict_closed`.** The independent second-agent check. Attempt 1 of 3 is a
single-agent pass and cannot certify itself. There is no `sorry`, no open reduction, no read
join to a proved claim and no missing case.

## Proof by theorem

The companion program checks items 1 to 6 for free reals and the two supplementary cases.

* **Item 1** is `the_window_has_positive_length`: `d > 0` and `d < 1/2` give `2d < 1`, hence
  `d < 1 - d` and `1 - 2d > 0`.
* **Item 2** is `the_window_lies_inside_the_note_183_band`: `e >= d > 0` gives `e > 0`, and
  `e <= 1 - d < 1` gives `e < 1`.
* **Item 3** is `the_squared_eccentricity_is_bounded_away_from_zero`: squaring preserves the two
  nonnegative bounds, and `e > 0` makes `1/e^2 <= 1/d^2`.
* **Item 4** is `the_kepler_base_has_the_uniform_floor_d_two_minus_d`:
  `1 - e^2 >= 1 - (1 - d)^2 = 2d - d^2 = d(2 - d) > 0`.
* **Item 5** is `the_weight_stays_between_d_and_two_minus_d`: `e t >= -e` and `e t <= e` give
  `1 - e <= W <= 1 + e`; `e <= 1 - d` gives `d <= 1 - e` and `1 + e <= 2 - d`.
* **Item 6** is `the_endpoint_kepler_bases_are_strictly_ordered`:
  `(1 - d^2) - d(2 - d) = 1 - 2d > 0`.
* **Supplementary algebra** is `attained_bounds_give_a_fixed_window_lower_case` and
  `..._upper_case`: the cases `m <= 1 - M` and `m >= 1 - M` cover every pair, and each supplies a
  fixed `d` (`m/2` or `(1 - M)/2`) with `0 < d < 1/2` and `d <= x <= 1 - d`.
* **Exact sample** is `the_band_at_an_exact_sample`: `d = 1/4`, `e = 3/4`, `t = -1`, where
  `1 - e^2 = 7/16 = d(2 - d)`, `1 - d^2 = 15/16` and `W = d`.

## Checks and run results

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h7-shared-3-h-j-band-a1.chem.py
    uv run chemlean --sorries three_bodies/leaves/h7-shared-3-h-j-band-a1.chem.py
    uv run ruff check three_bodies/leaves/h7-shared-3-h-j-band-a1.chem.py
    uv run ruff format --check three_bodies/leaves/h7-shared-3-h-j-band-a1.chem.py

Exact outputs:

    h7-shared-3-h-j-band-a1.chem.py: ok (9 theorems; resting 8 on assumptions)
    h7-shared-3-h-j-band-a1.chem.py: ok (9 theorems; resting 8 on assumptions)
    All checks passed!
    1 file already formatted

Both chemlean lines exit `0`; `--sorries` lists no sorry. The eight "resting on assumptions" are
the `with given(...)` hypotheses of the eight implication theorems (the window bounds are the
antecedent of each); the exact-sample theorem rests on nothing. `pytest` and `--sorries` on
`general_theorem.chem.py` were not run: this leaf imports nothing and edits no file that program
uses. No other file was edited, chemlean was not touched, and no commit was made.
