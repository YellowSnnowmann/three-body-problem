# h7-shared-7-h-j-sign-orient-a1: the ripple sign is inert for every consumer conclusion

Shared join **H-J-SIGN-ORIENT** (formerly shared join 31). This is independent attempt 1 of 3.
The exact statement, as the task gives it:

    The torque route fixes the sign + of the cos 2lam ripple by the orientation eps = -1;
    nothing depends on the sign because B carries both signs.

Source: [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) section 1. Consumer:
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md).
Program: [h7-shared-7-h-j-sign-orient-a1.chem.py](h7-shared-7-h-j-sign-orient-a1.chem.py).

`uv run chemlean` on it: `ok (16 theorems; resting 15 on assumptions)`, exit 0, where the fifteen
assumptions are the explicit `given(...)` hypotheses of fifteen implications, each with an exact
`example`. `uv run chemlean --sorries` prints no sorry line (exit 0). `uv run ruff check` and
`uv run ruff format --check` on the program: clean.

**Status: proved; `strict_closed = true`.** Every theorem is ordered-field algebra checked by
chemlean for free reals, with both signs `sigma = +1` and `sigma = -1` quantified inside each
statement. There is **no `sorry`, no join used by any theorem that was made only by reading, no
open reduction, and no missing case**. The source's convention is recorded in prose and in the
algebra of section A, but no theorem fixes `eps` or uses its value; the only external input the
consumer needs (that its bracket `B` carries both signs) enters the theorems explicitly as a
hypothesis, i.e. as the antecedent of the implication this join is asked to prove. The
independent second-agent recheck required by [H-CLOSURE](H-CLOSURE.md) is the workflow's separate
review step for attempt 1 of 3; it is not a gap in this argument and nothing below depends on it.

## The shared statement

Let `lam_0` and `lam_1 = lam_0 + A` be the inner longitudes at two consecutive sections, and

    B = cos 2 lam_1 - cos 2 lam_0,        C0 = (nu K / (4 pi gamma)) W^3 > 0,

the consumer's bracket and positive per-circuit coefficient. Write the sign of the section ripple
as `sigma in {+1, -1}`, so that the per-circuit `cos 2 lam` term is

    J(sigma) = sigma C0 B.

The source's torque route computes the coefficient of `cos 2 lam` as `-(3 P0 c / (4 eps n))`
with `P0 = gamma p^6 W^3 > 0`, `c = sigma_spin p > 0`, `n = 1 + O(p^2) > 0`; the orientation
`eps` is the sign of `dlam/dt`, and the source's frame and prograde identification give
`eps = -1`. The join's content is that the value of `sigma` is used by **no** consumer conclusion.

## Sources, with read status

**Read** means I opened the named file this session. **Quoted** means I repeat another leaf.

* [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md): **read** the header, the joins list,
  and sections 1 to 4, in particular section 1 (frame, `q = cos lam i + sin lam g`,
  `q x dq/dlam = i x g = -k`, prograde selection `eps = -1`, and its sentence "It does not change
  any size") and section 3 (3.1)-(3.3), `C_old - C_new = (3 nu sqrt K/8) W^3 p^7 cos 2 lam` at
  the section.
* [r3-k4-cnew-section-shift.chem.py](r3-k4-cnew-section-shift.chem.py): **read** the docstring
  and the theorems `the_ripple_of_C_at_the_section_has_coefficient_three_quarters_P0_c` and
  `the_derivative_of_the_ripple_matches_the_torque_for_either_sign_of_eps`. The latter says
  explicitly that it does **not** fix `eps`; the orientation comes from the read join of section 1.
* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full**, all sections, the joins and the checks. The sign is used in section 2
  ("The torque route fixes the sign `+` ... Nothing below depends on it, since the bracket `B`
  carries both signs"), in the displayed phase assignments of sections 3, 5, 6, and in the
  corroboration sentence of section 11.
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read in full**, especially `nondegenerate_advance_gives_both_signs_of_the_bracket`,
  `the_per_circuit_increment_of_v_old_takes_both_signs`,
  `the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing`,
  `the_physical_v_at_a_section_is_not_a_function_of_the_slow_data`,
  `the_oscillation_of_v_old_at_fixed_slow_data_has_size_two_A_delta_p5`,
  `the_average_increment_is_p2_Lambda_s_plus_error`, the telescoping pair, and
  `the_total_shift_in_v_is_bounded_by_the_two_end_values`.
* [h6-shared-join-31-h-j-sign-orient](h6-shared-join-31-h-j-sign-orient.md) and
  [its program](h6-shared-join-31-h-j-sign-orient.chem.py): **read in full**, the prior attempt
  and its recorded review. See "Relation to the previous attempt" below.
* [H-CLOSURE](H-CLOSURE.md): **read** the strict-closure rule and the second-agent requirement.
* [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md): **read** the rule that an explicit analysis base or
  a reading join is not counted as strict.
* Note 183 was **not read this pass**. The frame and the prograde identification are quoted
  through the source leaf; nothing here rests on them, because no theorem uses `eps`.

## Joins made by reading (none used by a theorem)

The proof of record makes **no** reading join. Precisely:

1. **The source's `eps = -1`.** It is recorded in section A as the case `sigma = +1` of an
   algebraic identity, and in the prose above. No theorem sets `eps`; every theorem quantifies
   `sigma` over both values, so deleting the sentence "`eps = -1`" from this file changes no
   theorem. This is the difference from the previous attempt (see below), which made the
   recorded convention a premise.
2. **The consumer's both-signs fact.** `B(0) < 0 < B(pi/2)` is the conclusion of the consumer's
   part (i), supplied by its own trig input `J-TRIG` (which is not machine-checked because
   chemlean's `cos` carries a bound at `pi`). This leaf neither reads nor re-proves it: it is an
   explicit hypothesis of an implication, exactly the clause "because `B` carries both signs"
   in the join's statement. The join's burden is the invariance, not the both-signs fact.
3. **The consumer's zero mean.** `average of B = 0` likewise enters as an explicit hypothesis
   `g = 0` in the average theorem; it is the consumer's own elementary integral, not read here.

## A. The convention, recorded as algebra (used by nothing)

The source's coefficient is `-(3 P0 c / (4 eps n))`. Put `sigma = -eps` and
`K0 = 3 P0 c / (4 n)`. For `eps in {+1, -1}`, `sigma^2 = 1` and

    -(3 P0 c / (4 eps n)) = sigma K0,        K0 > 0.                                (A.1)

The program checks (A.1) for both `eps`, from `P0 > 0`, `c > 0`, `n > 0`
(`the_ripple_coefficient_is_sigma_times_a_positive_constant`). With `eps = -1`, `n = 1` the
coefficient is `+3 P0 c / 4 > 0`, and with `eps = +1` it is `-3 P0 c / 4 < 0`; both are checked
(`the_source_orientation_eps_minus_one_is_the_positive_case_sigma_plus_one`). So the source's
`eps = -1` is the positive case `sigma = +1`. Finally
`(3/4) P0 c = (3 nu sqrt(K)/8) W^3 p^7`, checked pi-free from `P0 = gamma p^6 W^3`, `c` the
source's `sigma_spin p`, and `2 gamma sigma_spin = nu sqrt(K)`
(`the_section_ripple_constant_is_three_nu_sqrt_K_over_eight`). Nothing below uses any of these
values; they only identify which `sigma` the consumer's displayed `+` is.

## B. The inessentiality, for every consumer conclusion

The core is one line: at every phase,

    J(sigma) = sigma C0 B,        J(-1) = -J(+1).                                   (B.1)

So changing the sign of the ripple coefficient negates the whole per-circuit ripple term
pointwise and changes nothing else (`signing_the_coefficient_negates_the_ripple_term_at_every_phase`).
Every conclusion below is invariant under this global negation, and each is checked for both
`sigma`.

**B1 (part (i), both signs at fixed slow data).** If `B` is negative at one phase and positive at
another, at the same slow data, then `sigma C0 B` is negative at one and positive at the other for
either `sigma`; the phases exchange roles. The program checks this for both `sigma`
(`a_bracket_taking_both_signs_keeps_both_signs_for_either_coefficient_sign`). With the consumer's
two values `cA - 1` and `1 - cA`, `cA = cos 2A < 1`, the signed values are
`sigma C0 (cA - 1)` and `sigma C0 (1 - cA)`; their sum is zero and their product is negative for
either `sigma` (`the_consumer_two_phase_values_are_opposite_for_either_coefficient_sign`). The pair
at `sigma = -1` is the pair at `sigma = +1` with the phases interchanged
(`flipping_the_coefficient_sign_swaps_the_two_phases_and_nothing_else`), so only the displayed
assignment (which phase carries `-`) depends on the sign, never the both-signs conclusion.

**B2 (part (ii), the region, with the error carried).** The consumer's increment is
`D0 v_old = p^2 (Lambda s + J) + eps`, `|eps| <= M p^3`. Put `J0 = C0 (1 - cA) > 0`, which
contains no sign. On `R_region`, i.e. `J0 > M p + Lambda s` and `J0 > M p - Lambda s`, the two
phase increments are `p^2 (Lambda s - sigma J0) + e0` and `p^2 (Lambda s + sigma J0) + e1` with
`|e_i| <= M p^3`. For `sigma = +1` the first is strictly negative and the second strictly
positive; for `sigma = -1` they are interchanged. The program checks both branches with the error
`e0, e1` carried explicitly, which the consumer's own theorem omits
(`the_region_statement_is_the_same_pair_for_either_sign_with_the_error_carried`). The margin
`J0 > M p + Lambda |s|` is exactly what absorbs `p^2 * M p = M p^3`.

**B3 (part (iii), the quarter-turn saddle, with the error carried).** At `cA = -1`, `J0 = 2 C0`,
and the two phases carry `J = -2 sigma C0` and `+2 sigma C0`. With the combined error `d + e`,
`|d + e| <= M p^3`, and `M p < 2 C0`, one phase is strictly negative and the other strictly
positive for either `sigma`, only the labels swapping
(`the_quarter_turn_saddle_is_the_same_pair_for_either_sign_with_the_error_carried`). No mass-ratio
condition enters.

**B4 (part (iv), the static statement and its oscillation).** At a section
`v_old - v* = sigma A p^5 cos 2 lam_0 + error`, `A > 0`. The deterministic phase values are
`+sigma A p^5` at `lam_0 = 0` and `-sigma A p^5` at `lam_0 = pi/2`. With the error at most
`M p^6` in modulus and `M p < A`, one phase is positive and the other negative for either
`sigma`, and the oscillation between the guaranteed bounds is `2 A p^5 - 2 M p^6 > 0`,
independent of `sigma`
(`the_static_both_signs_and_oscillation_are_the_same_for_either_sign`). This is the consumer's
part (iv), with its `O(p^6)` error carried; the size `2 A p^5 (1 - o(1))` is sign-free.

**B5 (part (v), telescoping and the `O(p^5)` total shift).** Each circuit's ripple increment is
`sigma` times the same increment, so the partial sums telescope to
`sigma (delta(end) - delta(start))`; and `|sigma x| = |x|`. With `|delta| <= K p^7` the total
shift in `v` is at most `2 K p^5` for either sign and any number of circuits
(`the_telescoping_and_total_shift_use_only_the_size_not_the_sign`,
`the_total_shift_bound_is_sign_free`).

**B6 (section 7, the average; section 9, the degenerate locus).** The average increment is
`p^2 Lambda s + sigma C0 g + e0` with the consumer's zero mean `g = 0` and `|e0| <= M p^3`.
Then `sigma C0 g = 0` for either `sigma`, so on `Lambda s < -M p` the average is negative for
either sign (`a_zero_mean_bracket_gives_a_sign_free_average`). On the degenerate locus `cA = 1`
both phase values of `B` vanish, so `J = sigma C0 * 0 = 0` for either `sigma`, and the increment
`p^2 Lambda s + e` keeps the sign of `s` on `Lambda s > M p`
(`the_degenerate_locus_gives_zero_ripple_for_either_sign`).

**B7 (size statements).** A size statement is about `|J| = |sigma C0 B| = C0 |B|`, independent of
`sigma` (`the_size_of_the_ripple_term_does_not_see_the_sign`). So the class-C reading that uses
only `D0 v_old = O(p^2)` is sign-free, as the consumer says in section 10(d). The collecting
theorem `the_sign_inessentiality_collects_the_steps` restates B1-B7 in one place.

No case is dropped: the program enumerates `sigma = +1` and `sigma = -1` in every sign statement,
and the degenerate case `cA = 1` is separate. No inequality is reversed: the only multiplications
by `sigma` are by `+-1`, whose square is one.

## Where each consumer instance is covered

The consumer is
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md); I
read the whole markdown and the whole program.

| Consumer place | What depends on the sign | Covered by |
|---|---|---|
| Section 2, (2.1)-(2.3) | the displayed `+` of the coefficient | section A; the sign enters only as `sigma`, and (2.3) is B2 |
| Section 3, part (i), (3.1)-(3.2) | which phase is negative | B1; the both-signs conclusion is invariant |
| Section 3, amplitude `2 - 2 cA`, quarter turn | nothing (about `B`) | unchanged, sign-free |
| Section 5, part (ii), `R_region` | phase labels | B2, error carried |
| Section 5, part (iii), saddle | phase labels | B3, error carried |
| Section 6, part (iv), static both signs | which phase is positive | B4, oscillation size sign-free |
| Section 7, average | the `J` term averages to zero | B6 |
| Section 8, part (v), telescoping | `sigma` multiplies each increment | B5 |
| Section 9, degenerate locus | `J = 0` | B6 |
| Section 10, class-C sizes and tube | nothing (sizes and intervals) | B7 |
| Section 11, two routes agree | corroboration at `sigma = +1` | not a premise of any conclusion |

The consumer's program names `eps` only for its residual error term; its `s` is the slow
variable `X Y1`. It takes `C0 > 0` and `cA = cos 2A` as unknowns and proves every sign
consequence from `cA < 1` or `cA = -1`, so its theorems are already sign-free. That agrees with
B1-B7: the sign of the ripple coefficient never reaches a conclusion.

## What is not claimed

* The value of the sign is **not** derived here. The source's prograde identification
  (`eps = -1`) is quoted through the source leaf; note 183 was not read this pass. Section A
  checks only the algebra that identifies `eps = -1` with `sigma = +1`, and no theorem uses it.
  This is the correct scope for a J-source: the convention adds no proof burden once shown inert.
* The consumer's both-signs input is **not** re-proved. `B(0) = cA - 1` and
  `B(pi/2) = 1 - cA` rest on the consumer's `J-TRIG`; that is its own input, and this leaf takes
  it as the explicit antecedent of the inessentiality implication. Likewise the zero average is
  taken as `g = 0`.
* The consumer remains conditional on its `S-SHIFT`, `S-ROWS`, `J-NFLAM` and `J-KEPLER`; this
  join removes only the sign as a dependency.
* No new chemlean rule is needed or used; chemlean is not edited.

## Relation to the previous attempt, and its review

The earlier [h6-shared-join-31-h-j-sign-orient](h6-shared-join-31-h-j-sign-orient.md) and its
program were read in full, together with its recorded review. The review found the mathematics
sound but rejected `strict_closed = true` for three reasons, all addressed here:

1. **It depended on the recorded convention as a read join.** It fixed `eps = -1` and then proved
   the inessentiality for `s = -eps`. This leaf instead quantifies `sigma` over both values in
   every theorem; the source's `eps = -1` appears only as the algebraic case `sigma = +1` and is
   used by nothing. Deleting the convention leaves all sixteen theorems unchanged.
2. **It used `J-TRIG` as a read join to supply `B(pi/2) = -B(0)`.** This leaf does not evaluate
   any cosine and does not use `J-TRIG`. The both-signs fact enters as an explicit hypothesis
   `Bneg < 0 < Bpos` (the consumer's part (i)), so the theorem proved is the implication the
   join states: given both signs, the coefficient sign is inert.
3. **Its region theorem omitted the consumer's `O(p^3)` error.** Here B2 and B3 carry the error
   `e0, e1` explicitly through the margin `J0 > M p + Lambda |s|`, and B4 carries the `O(p^6)`
   error through `M p < A`; the bounds hold strictly.

The review's minor points are also avoided: there is no claim that the frame algebra is proved in
general (no frame algebra is used), and no claim that spin alignment proves `eps = -1` (both
`eps` values are treated symmetrically). No mathematical error was found in the previous file;
nothing here repeats a known error. This attempt differs by proving the invariance for both signs
unconditionally on the convention and by carrying every error term.

## Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h7-shared-7-h-j-sign-orient-a1.chem.py
    # H-J-SIGN-ORIENT: ... ; ok (16 theorems; resting 15 on assumptions), exit 0

    uv run chemlean --sorries three_bodies/leaves/h7-shared-7-h-j-sign-orient-a1.chem.py
    # ok (16 theorems; resting 15 on assumptions), exit 0; no sorry listed

    uv run ruff check three_bodies/leaves/h7-shared-7-h-j-sign-orient-a1.chem.py
    # All checks passed!, exit 0

    uv run ruff format --check three_bodies/leaves/h7-shared-7-h-j-sign-orient-a1.chem.py
    # 1 file already formatted, exit 0

The fifteen "resting on assumptions" are the explicit `given(...)` hypotheses of fifteen
implications, each with an exact `example`; the sixteenth theorem
(`the_telescoping_and_total_shift_use_only_the_size_not_the_sign`) rests only on its own numbers.
`--evidence` lists every antecedent. The full pytest suite and
`general_theorem.chem.py --sorries` were not run: this leaf imports nothing it edits and is not
imported by the general theorem. No file other than the two owned ones was written; nothing was
committed.
