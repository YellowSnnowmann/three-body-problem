# h7-shared-7-h-j-sign-orient: the orientation sign of the cos 2 lam ripple is inert (synthesis)

Shared join **H-J-SIGN-ORIENT** (formerly shared join 31), of type **J-source**. This file
synthesizes the strongest sound attempt from the three independent attempts
[a1](h7-shared-7-h-j-sign-orient-a1.md), [a2](h7-shared-7-h-j-sign-orient-a2.md) and
[a3](h7-shared-7-h-j-sign-orient-a3.md), and the prior [h6-shared-join-31](h6-shared-join-31-h-j-sign-orient.md)
with its review. It proves the exact statement as the task gives it:

> The torque route fixes the sign `+` of the cos 2 lam ripple by the orientation `eps = -1`;
> nothing depends on the sign because `B` carries both signs.

Source: [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) section 1 (frame and orientation),
through its section 3. Consumer: [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
section 2 (the sign sentence and (2.1)-(2.3)), section 3, section 5, section 6, sections 7-10, and
section 11.

Program: [h7-shared-7-h-j-sign-orient.chem.py](h7-shared-7-h-j-sign-orient.chem.py).
`uv run chemlean` says `ok (18 theorems; resting 17 on assumptions)`; `uv run chemlean --sorries`
lists nothing; `uv run ruff check` and `uv run ruff format --check` both pass (exit 0). The
seventeen assumptions are the explicit `given(...)` hypotheses of seventeen implications; the one
theorem resting on nothing is the four-term telescoping identity. There is no float literal.

**Status: proved; `strict_closed = false`.** The inessentiality half is proved for every consumer
conclusion, for both signs, with no `sorry`, no open reduction, no missing case, and **no cosine
evaluated and no trig identity used**: the consumer's both-signs input is taken as an explicit
antecedent, not read. The sign-fixing half is proved as exact algebra for both `eps`, so the value
of `eps` is used by no theorem; what is not proved here is the *physical* prograde identification
that selects `eps = -1`. That identification is the source's recorded reading (note 183 section 2,
through the source leaf section 1, which itself calls the orientation a join). It is the one
reason the file is not strictly closed: under [H-CLOSURE](H-CLOSURE.md) a node must have *no join
made only by reading*, and the exact statement's first clause is that reading. No claim is
weakened to fit this; the precise blocker is Section D. [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md)
lists H-J-SIGN-ORIENT among the non-strict joins, and this verdict agrees with it.

## The shared statement

Let `lam` be the inner longitude, `n = 1 + O(p^2) > 0` its rate, and `dlam/dt = eps n` with
`eps in {+1, -1}`. Put `P0 = gamma p^6 W^3 > 0`, `c = sigma_spin p > 0`, and

    K0 := 3 P0 c / (4 n) > 0,     kappa := -eps.

**(S) The sign relation.** The source's zero-mean primitive at the section is

    C_old - C_new = -(3 P0 c / (4 eps n)) cos 2 lam + (slow) = kappa K0 cos 2 lam + (slow).

So the coefficient of `cos 2 lam` is `kappa K0`, with `K0 > 0`. Hence `eps = -1` is exactly
`kappa = +1` (the positive ripple the consumer writes) and `eps = +1` would be `kappa = -1`. With
`n = 1`, `P0 = gamma p^6 W^3`, `c = sigma_spin p`, and `2 gamma sigma_spin = nu sqrt(K)`,

    K0 = (3/4) P0 c = (3 nu sqrt(K)/8) W^3 p^7.                                         (S)

The orientation enters only through `kappa = -eps`; nothing below uses which value it takes.

**(I) The inessentiality.** Let `C0 > 0` be the consumer's positive amplitude and
`B = cos 2(lam_0 + A) - cos 2 lam_0` its bracket. The consumer's per-circuit object is
`J = kappa C0 B`. Then every conclusion the consumer draws is the same for `kappa = +1` and
`kappa = -1`. Precisely:

1. **Both phases, one pair.** If `B` is negative at one phase and positive at another (at the same
   slow data), then `kappa C0 B` is negative at one and positive at the other, for either `kappa`;
   the phases exchange roles. This is the consumer's part (i); its both-signs input is its own.
2. **Only the labels swap.** `J(-1, 0) = J(+1, pi/2)` and `J(-1, pi/2) = J(+1, 0)`: the pair of
   values is invariant and only the displayed assignment (which phase carries `-`) flips.
3. **The region.** `J0 := C0 (1 - cA) > 0` contains no `kappa`, so `R_region` is the same set. The
   two phase increments, with the consumer's `O(p^3)` residual carried explicitly, are
   `p^2 (Lambda S - kappa J0) + e_0` and `p^2 (Lambda S + kappa J0) + e_1`; one is negative and
   one positive on `R_region`, for either `kappa`, labels swapped.
4. **The quarter-turn saddle.** At `cA = -1` the phases give `J = -2 kappa C0` and `+2 kappa C0`;
   with the combined residual `d + e`, `|d + e| <= M p^3` and `M p < 2 C0`, one phase is negative
   and the other positive for either `kappa`. No mass-ratio condition enters.
5. **The static size.** At a section `v_old - v* = kappa A p^5 cos 2 lam_0 + O(p^6)`, `A > 0`.
   The deterministic phase values are `+kappa A p^5` and `-kappa A p^5`, the pair `{u, -u}` with
   `u = A p^5`; with error `M p^6` and `M p < A`, the oscillation is `2 A p^5 - 2 M p^6 > 0`,
   independent of `kappa`. This is the consumer's part (iv).
6. **The rest.** The `lam_0`-average of `B` is zero, so `kappa C0 * 0 = 0` and the average
   increment is `p^2 Lambda S + e_0` for either `kappa`. On the degenerate locus `cA = 1` both
   phase values vanish, so `J = 0`. The telescoping and the total-shift bound use only
   `|kappa x| = |x|` and `|delta| <= K p^7`; a size bound uses only `|J| = C0 |B|`.

No case is dropped: `kappa` has exactly two values, both enumerated in every sign statement, and
the degenerate case `cA = 1` is separate. No inequality is reversed: the only multiplications are
by `kappa = +-1` (square one) and by the positive `C0`, `p`, `M`, `A`.

## What is joined by reading

Three distinct inputs are kept out of the proof of the inessentiality:

* **The prograde identification.** The source frame's `q x dq/dlam = -k` is checked in general
  below, but the sentence "the inner spin is along `+k`, so the orbit is prograde, so `eps = -1`"
  is the source's convention, read from note 183 section 2 through
  [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) section 1. The source leaf states that
  "the sign of `eps` rests on the orientation join of section 1 alone." It is recorded once and
  used by no theorem: every theorem holds for both `eps`. **This is the one read join in the
  statement, and the reason `strict_closed = false`.**
* **The consumer's both-signs input.** `B(0) = cA - 1` and `B(pi/2) = 1 - cA` are the consumer's
  `J-TRIG` (section 3), which chemlean cannot check because its `cos` carries a bound at `pi`.
  This file does not evaluate any cosine: the both-signs fact enters as the explicit hypothesis
  `Bneg < 0 < Bpos` of an implication, exactly the clause "because `B` carries both signs" in the
  statement. This is the consumer's own input, not new to this leaf.
* **The zero mean.** `avg B = 0` enters as the explicit hypothesis `g = 0` in the average theorem;
  it is the consumer's own elementary integral (shared join H-J-AVG), not re-proved here.

No other join is made. `S1`-`S6` use only `C0 > 0`, `cA < 1`, `kappa = +-1` and the stated
inequalities. The markdown records one corroborating view not used by the proof: since
`B(lam_0 + pi/2) = -B(lam_0)`, flipping `kappa` is exactly relabeling the free inner phase
`lam_0 -> lam_0 + pi/2` at fixed slow data (the consumer's J-NFLAM). That view needs the half-turn
trig identity, so it is stated for orientation and **not** used; the proof of record avoids trig
entirely.

## A. The sign relation, recorded as algebra (used by no conclusion)

The frame, in the orthonormal right-handed basis `(f, g, m)`, is `k = (l, 0, c)` and
`i = (-c, 0, l)` with `l^2 + c^2 = 1`. For a general longitude,
`q = cos(lam) i + sin(lam) g = (-co c, si, co l)` and
`dq/dlam = -sin(lam) i + cos(lam) g = (si c, co, -si l)`, with `co^2 + si^2 = 1`. The program
proves, for all `l, c, co, si` subject to those two circle relations (every inclination, every
longitude, not a sample),

    q x dq/dlam = (-l, 0, -c) = -k,     hence     q x qdot = -(dlam/dt) k.             (A1)

So the `k`-component of `q x qdot` is `-eps n`, and `eps * (-eps n) = -n < 0`: `eps` and the
`k`-component always have opposite signs. The prograde reading (positive `k`-component) selects
`eps = -1`; that selection is the recorded convention, and the program checks both values and
fixes neither.

The coefficient `-(3 P0 c/(4 eps n))` is `kappa K0` with `kappa = -eps`, `K0 > 0`, for either
`eps`; and `(3/4) P0 c = (3 nu sqrt(K)/8) W^3 p^7` pi-free. These are `S` and (A1), and no
consumer conclusion below uses them. The recorded `eps = -1` is the case `kappa = +1`; deleting
the sentence "`eps = -1`" from this file changes none of the eighteen theorems.

## B. The inessentiality, proved in every case

All of `S1`-`S6` are checked by the program: every statement is run for `kappa = +1` and for
`kappa = -1`. The core is one line, `J(kappa) = kappa C0 B` and `J(-1) = -J(+1)` at every phase
(`signing_the_coefficient_negates_the_ripple_term_at_every_phase`); every conclusion below is
invariant under this global negation.

**S1 (part (i)).** Given a bracket that takes both signs at the two phases at the same slow data,
`kappa C0 B` takes both signs for either `kappa`, with the labels swapped
(`a_bracket_taking_both_signs_keeps_both_signs_for_either_coefficient_sign`). For the consumer's
two values `cA - 1` and `1 - cA` (`cA < 1`), the signed values sum to zero and have negative
product for either `kappa`
(`the_consumer_two_phase_values_are_opposite_for_either_coefficient_sign`).

**S2 (labels).** `J(-1, 0) = J(+1, pi/2)` and `J(-1, pi/2) = J(+1, 0)`: the unordered pair is
invariant, only the displayed assignment flips
(`flipping_the_coefficient_sign_swaps_the_two_phases_and_nothing_else`).

**S3 (part (ii), region, residual carried).** With `J0 = C0 (1 - cA) > 0` (no `kappa`) and
`J0 > M p +- Lambda S`, the two increments `p^2 (Lambda S -+ kappa J0) + e_i` with
`|e_i| <= M p^3` are one negative and one positive for either `kappa`; the margin absorbs the
residual because `p^2 * M p = M p^3`
(`the_region_statement_is_the_same_pair_for_either_sign_with_the_error_carried`). This carries the
consumer's `O(p^3)` error that the prior h6-31 region theorem omitted (review note (a)).

**S4 (part (iii), saddle, residual carried).** At `cA = -1`, `J = -+2 kappa C0`; with the combined
error `d + e`, `|d + e| <= M p^3`, and `M p < 2 C0`, one phase is negative and the other positive
for either `kappa` (`the_quarter_turn_saddle_is_the_same_pair_for_either_sign_with_the_error_carried`).
No mass-ratio condition enters.

**S5 (part (iv), static).** The pair `{+kappa A p^5, -kappa A p^5}` is `{u, -u}` for either
`kappa`; with error `M p^6` and `M p < A`, the oscillation `2 A p^5 - 2 M p^6` is positive and
sign-free (`the_static_both_signs_and_oscillation_are_the_same_for_either_sign`).

**S6 (average, degenerate, telescoping, size).** `kappa C0 * 0 = 0` gives the sign-free average
(`a_zero_mean_bracket_gives_a_sign_free_average`); on `cA = 1` both products vanish
(`the_degenerate_locus_gives_zero_ripple_for_either_sign`); the four-term telescoping identity and
`|kappa x| = |x|` are checked for both signs
(`the_telescoping_and_total_shift_use_only_the_size_not_the_sign`); the two-sided total-shift bound
is checked with the signed end values
(`the_total_shift_bound_is_sign_free`); and `|kappa C0 B| = C0 |B|`
(`the_size_of_the_ripple_term_does_not_see_the_sign`). The collector
`the_sign_inessentiality_collects_the_steps` restates the algebra in one place.

## C. How the consumer's every use is covered

| Consumer place | Sign-dependent? | Used as a conclusion? | Covered by |
|---|---|---|---|
| Section 2, (2.1)-(2.3) | the displayed `+` | only names the ripple | §A; S3 |
| Section 3, part (i), (3.1)-(3.2) | which phase is negative | no | S1; both-signs invariant |
| Section 3, amplitude `2 - 2 cA` | nothing (about `B`) | yes | unchanged, sign-free |
| Section 5, part (ii), `R_region` | phase labels | no | S3, error carried |
| Section 5, part (iii), saddle | phase labels | no | S4, error carried |
| Section 6, part (iv), static | which phase is positive | no | S5, oscillation size sign-free |
| Section 7, average | the `J` term averages to zero | yes | S6 |
| Section 8, part (v), telescoping | `kappa` multiplies each increment | yes | S6 |
| Section 9, degenerate locus | `J = 0` | yes | S6 |
| Section 10, class-C sizes and tube | nothing (sizes and intervals) | yes | S6, `|J| = C0 |B|` |
| Section 11, two routes agree | corroboration at `kappa = +1` | not a premise | §A |

The consumer's program itself is sign-free: its `eps` is only the residual error symbol and its
`s` is the slow variable `X Y1`. Its theorems take `C0 > 0` and `cA` as unknowns and prove every
sign consequence from `cA < 1`, so they agree with S1-S6: the sign of the ripple never reaches a
conclusion. The only genuinely sign-dependent consumer items are the fixed-phase labels in
(3.1)-(3.2), section 5, and section 6, which the consumer displays but never uses as a conclusion.
That is exactly what the statement claims; it does **not** claim those labels are sign-free.

## D. The precise blocker (`strict_closed = false`)

The inessentiality S1-S6 is unconditional and adds no read join: it evaluates no cosine and uses
no trig identity, and the consumer's both-signs fact enters as an explicit antecedent rather than
a reading. The single non-strict input is the first clause of the statement:

> "The torque route fixes the sign `+` ... by the orientation `eps = -1`."

The algebra that `eps = -1` gives `+K0` is proved for both `eps`; but that the physical inner
motion is prograde (inner spin along `+k`, `q x qdot` along `+k`, hence `eps = -1`) is the
source's recorded reading of note 183 section 2, reached through
[r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) section 1, whose own verdict is
`proved-conditional` and which states the sign "rests on the orientation join of section 1 alone."
No program checks a physical spin direction. Under [H-CLOSURE](H-CLOSURE.md) ("no join made only
by reading") this keeps the join non-strict. It does not block the inessentiality, because the
value of `eps` is used by no theorem: deleting the convention leaves all eighteen theorems
unchanged. A second, smaller reading is the consumer's `J-TRIG`, which supplies the numerical
phase values `cA - 1`, `1 - cA`; it is the consumer's existing input and this file takes the
both-signs fact as a hypothesis rather than re-deriving it, so it is not a new read here.

## E. Relation to the three attempts and the prior review

The prior [h6-shared-join-31](h6-shared-join-31-h-j-sign-orient.md), read in full with its
program, already had the inessentiality right. Its review (recorded by a2 and a3 as `sound`,
`strict_closed = false`) raised three notes, all addressed here:

1. **It fixed `eps = -1` and made the convention a premise.** This file quantifies `kappa` over
   both values in every theorem and never sets `eps`; the convention is recorded only as the case
   `kappa = +1`.
2. **Its region theorem omitted the consumer's residual.** S3 and S4 carry `e_i` and `d + e`
   explicitly through the margin.
3. **Its docstring overstated the frame claim.** This file makes the frame check an explicit
   coordinate-algebra identity (A1) and states plainly which identification is the source's
   reading.

The three attempts split on strictness. a1 and a3 claim `strict_closed = true` on the ground that
the convention is inert; a2 claims `strict_closed = false` because the prograde convention and
J-TRIG are read inputs. I agree with a2's verdict as the honest one under the H-CLOSURE rule: the
exact statement's first clause is a recorded physical reading, even though no theorem uses it. The
synthesis takes a1's trig-free both-signs route as the proof of record (so the inessentiality does
not depend on J-TRIG at all), a3's exact-rational/general frame algebra (A1) for the sign relation,
and a2's `kappa` notation (which avoids the collision between a1's `s` for the sign and the
consumer's `s = X Y1` for its slow variable) and its error-carrying. It does not adopt a3's claim
that recording an unused convention makes the file strict.

## Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full**, all sections, joins and checks.
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read in full**, including the sign-related theorems.
* [h6-shared-join-31-h-j-sign-orient](h6-shared-join-31-h-j-sign-orient.md) and its
  [program](h6-shared-join-31-h-j-sign-orient.chem.py): **read in full**, and its review notes as
  recorded by the three attempt files.
* [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md): **read** the joins list, section 1
  (frame, orientation, and "the sign of `eps` rests on the orientation join of section 1 alone"),
  and section 3 (the primitive and its section value).
* [r3-k4-cnew-section-shift.chem.py](r3-k4-cnew-section-shift.chem.py): **read** the ripple and
  orientation theorems; its orientation rests on the same read join.
* [h6-shared-join-39-h-j-coeff](h6-shared-join-39-h-j-coeff.md): **read** the head, to calibrate
  strictness: that join is strict because it joins nothing by reading, only chart definitions —
  unlike this one, whose sign clause is a physical orientation.
* [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md) and [H-CLOSURE](H-CLOSURE.md): **read**, for the
  strict rule and the non-promotion of this join.
* Note 183 itself was **not read** this pass; the frame and orientation reach this file only
  through the source leaf, and nothing here rests on more than that recorded reading.

## Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h7-shared-7-h-j-sign-orient.chem.py
    # H-J-SIGN-ORIENT: ... ; ok (18 theorems; resting 17 on assumptions), exit 0

    uv run chemlean --sorries three_bodies/leaves/h7-shared-7-h-j-sign-orient.chem.py
    # ok (18 theorems; resting 17 on assumptions), exit 0; no sorry listed

    uv run ruff check three_bodies/leaves/h7-shared-7-h-j-sign-orient.chem.py
    # All checks passed!, exit 0

    uv run ruff format --check three_bodies/leaves/h7-shared-7-h-j-sign-orient.chem.py
    # 1 file already formatted, exit 0

The seventeen "resting on assumptions" are the `given(...)` implications, each with an exact
`example`; the telescoping theorem rests on nothing beyond its own numbers. `uv run chemlean
--evidence` lists every antecedent. The full pytest suite and `general_theorem.chem.py --sorries`
were not run: this leaf imports nothing it edits and is not imported by the general theorem. Only
the two owned files were written; no other file and no chemlean source was edited; nothing was
committed.
