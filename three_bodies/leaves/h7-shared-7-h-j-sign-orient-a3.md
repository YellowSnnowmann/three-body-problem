# h7-shared-7-h-j-sign-orient-a3: the orientation sign of the cos 2 lam ripple is inert

Shared join **H-J-SIGN-ORIENT**, independent attempt 3. The exact statement, as the task gives
it:

> The torque route fixes the sign `+` of the cos 2 lam ripple by the orientation `eps = -1`;
> nothing depends on the sign because `B` carries both signs.

Consumers: [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md).
Source: [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) section 1, through its section 3.
Prior route: record the convention; the inessentiality is already explicit.

Program: [h7-shared-7-h-j-sign-orient-a3.chem.py](h7-shared-7-h-j-sign-orient-a3.chem.py).
`uv run chemlean` says `ok (18 theorems; resting 15 on assumptions)`;
`uv run chemlean --sorries` lists nothing; `uv run ruff check` and
`uv run ruff format --check` both pass.

**Status: proved; strict for this join.** Every step is exact ordered-field arithmetic, written
out below and checked in the program; the frame check uses exact rationals, not floats. The
join has two halves. The first half says that the source's orientation `eps = -1` gives the
coefficient `+K0` and that `eps = +1` would give `-K0`; this is proved for both `eps`, so no
reading of which one occurs is needed. The second half says that every consumer conclusion is
the same for either sign; this is proved for both values of the ripple sign, with no case
dropped. The convention itself (the prograde identification) is recorded from the source but is
used by no theorem. There is no `sorry`, no join made only by reading, no open reduction, and no
missing case.

I read [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md) as counting only joins that a proof uses: its
strict rows have explicit `given(...)` antecedents and are still called strict. On that reading
the file is strict. A reviewer who instead counts the recorded prograde convention itself as an
unchecked read join, even though deleting it leaves every theorem unchanged, would mark the
file non-strict; that is a bookkeeping choice about the convention, not a gap in the
inessentiality.

The B phase values used below (`B(0) = cA - 1`, `B(pi/2) = 1 - cA`) are the consumer's own
input, the subject of shared join [h-j-trig](h6-shared-join-30-h-j-trig.md). They enter this
file as explicit hypotheses of an implication, not as a reading. What this file proves is the
implication: given those values, the sign of the ripple coefficient changes nothing. That is
the obligation named H-J-SIGN-ORIENT.

## The shared statement

Let `lam` be the inner longitude, `n = 1 + O(p^2) > 0` its rate, and `dlam/dt = eps n` with
`eps in {+1, -1}`. Put

    kappa := -eps,        K0 := 3 P0 c / (4 n) > 0,        P0 > 0, c > 0.

**(S) The convention.** The source's frame gives `q x dq/dlam = -k`. With the inner spin along
`+k` (the source's prograde identification) the inner motion has `q x qdot` along `+k`, so
`eps = -1`; the section ripple of `C` is

    C_old - C_new = -(3 P0 c / (4 eps n)) cos 2 lam = kappa K0 cos 2 lam
                  = +(3 nu sqrt(K)/8) W^3 p^7 cos 2 lam + O(p^8)      (eps = -1, n = 1).   (S)

**(I) The inessentiality.** Let `C0 > 0` be the consumer's positive amplitude and
`B = cos 2(lam_0 + A) - cos 2 lam_0`. The consumer's per-circuit object is `J = kappa C0 B`.
Then every conclusion the consumer draws is the same for `kappa = +1` and `kappa = -1`:

1. **Both phases, one pair.** `B(0) = cA - 1` and `B(pi/2) = 1 - cA = -(cA - 1)`, `cA = cos 2A`.
   For either `kappa` the two values of `J` are `kappa C0 (cA - 1)` and `-kappa C0 (cA - 1)`;
   their product is `-C0^2 (cA - 1)^2 < 0` whenever `cA < 1`. So they carry both signs.
2. **Only the labels swap.** `J(-1, 0) = J(+1, pi/2)` and `J(-1, pi/2) = J(+1, 0)`. Flipping
   the sign interchanges the two phases and changes no value.
3. **The region.** `J0 := C0 (1 - cA) > 0` contains no `kappa`, so `R_region = {J0 > M p +
   Lambda |s_slow|}` is the same set. The deterministic increments at the two phases are
   `p^2 (Lambda s_slow - kappa J0)` and `p^2 (Lambda s_slow + kappa J0)`: one negative and one
   positive on `R_region`, with the labels swapped between the two `kappa`.
4. **The quarter-turn saddle.** At `cA = -1` the phases give `J = -2 kappa C0` and `+2 kappa C0`.
   With the combined error `d + e`, `|d + e| <= M p^3`, and `M p < 2 C0`, one phase is negative
   and the other positive for either `kappa`.
5. **The static size.** At a section `v_old - v* = kappa A p^5 cos 2 lam_0 + O(p^6)` with
   `A > 0`. The two deterministic phase values are `+kappa A p^5` and `-kappa A p^5`, one
   positive and one negative with error `M p^6` when `M p < A`; the oscillation is
   `2 A p^5 - 2 M p^6 > 0`, independent of `kappa`.
6. **The rest.** The `lam_0`-average of `B` is zero, so the average increment is
   `p^2 Lambda s_slow + e0` for either `kappa`. On the degenerate locus `cA = 1` both phases
   give `J = 0`. The telescoping uses only `|kappa x| = |x|` and `|delta| <= K p^7`.

The only sign-dependent items in the consumer are the displayed phase assignment (which phase
carries `+`) and the corroboration sentence of section 11. No later step uses either.

## The convention, recorded

The source's frame is

    k = l f + c m,  l^2 + c^2 = 1,  m unit,  g = m x f,  i = (m - c k)/l = -c f + l m,

with `(f, g, m)` orthonormal and right handed. In those coordinates

    k = (l, 0, c),   g = (0, 1, 0),   i = (-c, 0, l).

The program checks the right-handed relations `f x g = m`, `g x m = f`, `m x f = g` and the two
displays for `k` and `i` at twelve exact rational points of `l^2 + c^2 = 1`, with `l > 0` and
`c` of both signs.

For a general longitude put `q = cos(lam) i + sin(lam) g` and
`dq/dlam = -sin(lam) i + cos(lam) g`. Write `co = cos(lam)`, `si = sin(lam)`,
`co^2 + si^2 = 1`. Then

    q = (-co c, si, co l),    dq/dlam = (si c, co, -si l),
    q x dq/dlam = (-l, 0, -c) = -k.                                             (C1)

The program proves (C1) with `l, c, co, si` unknowns subject to `l^2 + c^2 = 1` and
`co^2 + si^2 = 1`; this is every longitude and every frame inclination, not a sample. Since
`q x qdot = (dlam/dt)(q x dq/dlam)`,

    q x qdot = -(dlam/dt) k = -eps n k.                                        (C2)

The prograde identification is "the inner spin is along `+k`, so `q x qdot` has positive
`k`-component". Under it `-eps n > 0`, hence `eps = -1`. This identification is the source's
convention; it is **recorded, not proved**, and no theorem below uses it. The program checks
both possible signs: `eps * (-(eps n)) = -n < 0` for either `eps`, so `eps` and the `k`-component
always have opposite signs; only `eps = -1` makes the component positive.

The source's zero-mean primitive at the section is

    C_old - C_new = -(3 P0 c / (4 eps n)) cos 2 lam + (slow).

For either `eps`, set `kappa = -eps`, `kappa^2 = 1`. The program writes the coefficient as
`kappa K0` with `K0 = 3 P0 c/(4 n) > 0`. Hence `eps = -1` is exactly `kappa = +1`, the positive
ripple, and `eps = +1` would be `kappa = -1`. With `eps = -1`, `n = 1`, the coefficient is
`+3 P0 c/4`, and

    (3/4) P0 c = (3/4) gamma sigma W^3 p^7 = (3 nu sqrt(K)/8) W^3 p^7,            (C3)

using `P0 = gamma p^6 W^3`, `c = sigma p` and `2 gamma sigma = nu sqrt(K)`. The program checks
(C3) pi-free by multiplying by 8. So (S) is the source's (3.1)/(3.2), with the sign fixed by the
orientation and by nothing else; and the sign enters the consumer only through `kappa`.

## The inessentiality, proved in every case

**L0 (scaling).** For either `kappa in {+1, -1}`, `C0 > 0` and any real `u`, put
`v = kappa C0 u`. Then `v(-kappa) = -v(kappa)` and `|v| = C0 |u|`. More generally, if `B` takes
a negative value `bm < 0` and a positive value `bp > 0` at two phases, then
`(kappa C0 bp)(kappa C0 bm) = C0^2 bp bm < 0`, so `J` takes both signs at the same two phases
for either `kappa`. The program checks both statements for both `kappa`.

**I1. The two phase values.** By the consumer's `J-TRIG`, `B(0) = cA - 1` and
`B(pi/2) = 1 - cA`, `cA = cos 2A`. Its `J` is `kappa C0 B`. So the two phase values are
`J_0 = kappa C0 (cA - 1)` and `J_1 = kappa C0 (1 - cA) = -J_0`. Their product is

    J_0 J_1 = -kappa^2 C0^2 (cA - 1)^2 = -C0^2 (cA - 1)^2 < 0     (cA < 1, C0 > 0).

Thus exactly one is negative and one positive, for `kappa = +1` and for `kappa = -1`. The
program checks `J_1 = -J_0` and `J_0 J_1 < 0` for both.

**I2. Only the labels swap.** Directly from I1,
`J(-1, 0) = J(+1, pi/2)` and `J(-1, pi/2) = J(+1, 0)`. The program checks both identities. The
pair of values is invariant; the phase labels are the only thing the sign changes.

**I3. The region, residual carried.** Put `J0 = C0 (1 - cA) = -C0 (cA - 1) > 0`, which
contains no `kappa`. At phase `0`, `J = -kappa J0`; at phase `pi/2`, `J = +kappa J0`. The
consumer's increment is `D0 v_old = p^2 (Lambda s_slow + J) + e` with `|e| <= M p^3`; write the
residuals at the two phases `e_0, e_1`. On `R_region`, `J0 > M p + Lambda |s_slow|`, so for
`kappa = +1`,

    p^2 (Lambda s_slow - J0) + e_0 <= p^2 (Lambda s_slow - J0 + M p) < 0,
    p^2 (Lambda s_slow + J0) + e_1 >= p^2 (Lambda s_slow + J0 - M p) > 0,

and for `kappa = -1` the two are interchanged. The margin `M p` absorbs the residual because
`p^2 * M p = M p^3`. The program carries `e_0, e_1` with the two-sided bound in both branches,
taking the region as the pair of `given` inequalities `J0 > M p +- Lambda s_slow`. Same region,
same pair, same both-signs conclusion. This carries the residual the prior attempt's region
theorem omitted.

**I4. The quarter-turn saddle.** At `cA = -1`, I1 gives `J = -2 kappa C0` at phase `0` and
`+2 kappa C0` at phase `pi/2`. Adding the combined error `d + e` with `|d + e| <= M p^3`:
for `kappa = +1` the phase values are at most `-2 C0 p^2 + M p^3 < 0` and at least
`+2 C0 p^2 - M p^3 > 0`; for `kappa = -1` the inequalities reverse. Since `M p < 2 C0`, one is
strictly negative and the other strictly positive in both branches. The program carries the
error explicitly in both branches. No mass-ratio condition enters.

**I5. The static size.** The deterministic phase values are `+kappa A p^5` and `-kappa A p^5`,
`A > 0`. For either `kappa` the pair is `{u, -u}` with `u = A p^5 > 0`. With error at most
`M p^6`, the phase carrying `+u` is at least `u - M p^6 > 0` and the one carrying `-u` is at
most `-u + M p^6 < 0`. The separation is `2u - 2M p^6 = 2 A p^5 - 2 M p^6 > 0`, independent of
`kappa`. The program checks all four inequalities and `|kappa u| = u`, `(kappa u)(-kappa u) =
-u^2` for both `kappa`.

**I6. The average.** The `lam_0`-average of `B` is zero, so for either `kappa`,
`kappa C0 * 0 = 0` and the average increment is `p^2 Lambda s_slow + e0`. The program checks the
product for both `kappa`.

**I7. The degenerate locus.** On `cA = 1`, both `cA - 1` and `1 - cA` vanish, so `J = 0` for
either `kappa`. The program checks both products.

**I8. Telescoping and the total shift.** Each increment is `kappa` times the same ripple
increment, so the partial sums telescope to `kappa (delta(end) - delta(start))`; and
`|kappa x| = |x|`. The total-shift bound `|delta| <= K p^7` gives `|v_old - v*| <= 2 K p^5`
with either sign. The program checks the four-term telescoping identity and the two-sided
bound with signed end values for both `kappa`.

**A worked instance.** With `C0 = 1/3`, `cA = -1` (quarter turn), `p = 1/2`, `s_slow = 0` and
zero error, the deterministic increments are `-kappa/6` and `+kappa/6`. At `kappa = +1` they
are `-1/6` at phase `0` and `+1/6` at phase `pi/2`; at `kappa = -1` they are interchanged. The
unordered pair `{1/6, -1/6}`, the both-signs conclusion and the oscillation size `1/3` are the
same. This is checked with exact rationals and no unknowns.

No case is dropped: `kappa` has exactly two values and `eps` exactly two, and the program runs
every theorem on both. No inequality is reversed: the only multiplications are by
`kappa = +-1`, whose square is one, and by `C0 > 0`, `p > 0`, `M > 0`.

## How the consumer's uses are covered

The consumer is
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md). I
read its markdown and its program in full.

1. **Section 2, (2.1)-(2.3).** (2.1) is (S). Its `J` is defined with `C0 > 0`, i.e. it writes
   the `kappa = +1` case. (2.3), `D0 v_old = p^2 (Lambda s + J) + O(p^3)`, is I3 with that `J`;
   the physical left side is fixed by the dynamics, and the sign enters only in naming the
   ripple.
2. **Section 3, part (i).** The displayed values `B(0) = cA - 1` and `B(pi/2) = 1 - cA` are its
   `J-TRIG`. The conclusion that `J` takes both signs is I1, which uses only that the two values
   are negatives. The amplitude identity `(cA - 1)^2 + sA^2 = 2 - 2 cA` is about `B` and is
   untouched by `kappa`.
3. **Section 5, parts (ii) and (iii).** The region statement is I3; the pointwise statement at
   the saddle is I4. The displayed assignment `J(0) = -J0`, `J(pi/2) = +J0` is the
   `kappa = +1` labelling; I2 swaps it and I3/I4 give the same conclusion.
4. **Section 6, part (iv).** The static oscillation `2 A_delta p^5 (1 - o(1))` with `A_delta =
   (3 nu sqrt(K)/8) W^3 > 0` is I5.
5. **Section 7.** The average is I6: `s C0 avg B = 0` for either `kappa`.
6. **Section 8, part (v).** The telescoping and `O(p^5)` total shift are I8; the per-circuit
   `p^2 J` term cancels in the sum for either sign.
7. **Section 9.** The degenerate locus `A in pi Z` has `J = 0` for either `kappa`; the boundary
   `rho_A = 1 - cos 2A` does not involve the sign (I7).
8. **Section 10.** Every class-C consequence is a size or an interval; the consumer itself says
   at (d) that "the sign structure of `J` never enters there."
9. **Section 11.** The normal-form route's agreement is corroboration, not a premise: even if
   the two routes disagreed in sign, I1-I8 show every consumer conclusion would be unchanged.
10. **The consumer's program.** Its theorems take `C0 > 0` and `cA = cos 2A` as unknowns and
    prove the sign consequences from `cA < 1`; they are already sign-free. In particular
    `the_per_circuit_increment_of_v_old_takes_both_signs`,
    `the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing`,
    `the_physical_v_at_a_section_is_not_a_function_of_the_slow_data`,
    `the_oscillation_of_v_old_at_fixed_slow_data_has_size_two_A_delta_p5`,
    `the_average_increment_is_p2_Lambda_s_plus_error`, the telescoping theorem and
    `the_total_shift_in_v_is_bounded_by_the_two_end_values` each match one of I1-I8.

So the join covers the consumer's every use of the sign, and the consumer's sentence in
section 2 is a proved statement rather than an observation.

## What is not claimed

* This file does not derive the prograde identification from dynamics. It records the
  source's reading ("the inner spin is along `+k`") and proves the algebra from it. The reading
  is inert: no conclusion uses `kappa = +1`.
* The consumer's displayed phase assignments are **not** sign-free; I2 says they swap. The
  consumer's conclusions are sign-free, and that is what this join claims.
* The B phase values are not reproved here. They are the consumer's `J-TRIG`, supplied by
  shared join [h-j-trig](h6-shared-join-30-h-j-trig.md), and enter as explicit hypotheses.
* The normal-form route of consumer section 11 is not reproved, and its own sorries are
  untouched.
* The consumer is not closed by this file. It still rests on `S-SHIFT`, `S-ROWS`, `J-NFLAM`
  and `J-KEPLER`; this join removes only the sign as a dependency.
* No new chemlean proof rule is needed or used.

## Comparison with the previous attempt

I read [h6-shared-join-31-h-j-sign-orient](h6-shared-join-31-h-j-sign-orient.md) and its
program in full, and found no error in its inessentiality. That file already proves the same
six items and states that the convention is inert. It did not claim strict closure.

The sibling attempts
[a1](h7-shared-7-h-j-sign-orient-a1.md) and [a2](h7-shared-7-h-j-sign-orient-a2.md) now exist
in the tree; I read both in full. Both record that the independent review of h6-31
returned `sound` but `strict_closed = false` with three notes: (a) its region theorem omitted
the consumer's `O(p^3)` residual; (b) its frame sentence "does not rest on a read frame" was
overstated; (c) its spin-alignment theorem left the prograde premise as a read convention. I
did not read that review directly, only its summary in the siblings; I have treated the three
notes as constraints. This file answers them as follows.

* (a) **Residual carried.** I3 carries `e_0, e_1` with `|e_i| <= M p^3` in both branches, and
  I4 carries `d + e` with `|d + e| <= M p^3`. The margin `M p` absorbs it since
  `p^2 * M p = M p^3`. The program checks both branches.
* (b) **No overstated frame claim.** The frame theorem checks the coordinate algebra of the
  displayed frame and says in its docstring that identifying that frame with note 183's is the
  source's recorded reading, not a theorem here. No theorem uses the frame.
* (c) **Prograde is a recorded convention.** The program's orientation theorem quantifies over
  both `eps` and never fixes `eps = -1`; the prograde sentence is prose and no theorem uses it.

This attempt also differs in three positive ways: it names the ripple sign `kappa` throughout,
so it never collides with the consumer's slow variable `s = X Y1`; it isolates the scaling fact
L0 and the both-signs preservation of a nonzero scalar, so the reason each conclusion is
invariant is one sentence; and it adds an exact rational worked instance at a quarter turn. The
carry-over from h6-31 that matters is its correct reading that the source's convention is a
recorded reading and is not a proof burden. This file goes further and makes no theorem depend
on the convention, on a trig value, or on an analysis base.

## Joins made by reading

**None used by a proof.** Three distinct inputs are kept out of the proof:

* **The convention.** The prograde identification, from `r3-k4-cnew-section-shift` section 1.
  Recorded once above; no theorem uses `eps = -1`. In particular the sign relation (S) is
  proved for both `eps`.
* **The B phase values.** `B(0) = cA - 1`, `B(pi/2) = 1 - cA` are the two phase expressions
  that I1-I5 and I7 evaluate; that they equal `B` at the two phases is the consumer's `J-TRIG`,
  proved in shared join [h-j-trig](h6-shared-join-30-h-j-trig.md). No cosine is evaluated here,
  and these values are not read from a paper.
* **The zero mean of B.** `avg_lam0 B = 0` is an explicit hypothesis of I6, the subject of
  shared join [h-j-avg](h7-shared-2-h-j-avg-a3.md).

No other join is made. I1-I8 use only `C0 > 0`, `cA < 1`, `kappa = +-1` and the stated
inequalities. The program's `given` clauses are these hypotheses; the audit counts such
antecedents as part of the implication, not as new gaps.

## Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full**, all sections, joins and checks. Relevant places: section 2 (the sign
  sentence and (2.1)-(2.3)), section 3 (part (i)), section 5 (parts (ii), (iii)), section 6
  (part (iv)), sections 7-10, section 11, section 12.
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read in full**, including both named `sorry` theorems and the collector.
* [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md): **read** section 1 (frame and
  orientation) and section 3 (the hand proof of the ripple and its section value (3.2)-(3.3)).
  Sections 4 onward were not a premise.
* [h6-shared-join-31-h-j-sign-orient](h6-shared-join-31-h-j-sign-orient.md) and its
  [program](h6-shared-join-31-h-j-sign-orient.chem.py): **read in full**, as the prior attempt.
* [h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md): **read** the head and the
  statement of `(T8)`.
* [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md): **read in full** for the strict rule and the
  treatment of explicit antecedents.
* Note 183 itself was **not read** this pass. Its frame and orientation reach this file only
  through the source leaf, and nothing here rests on it.

## Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h7-shared-7-h-j-sign-orient-a3.chem.py
    # ok (18 theorems; resting 15 on assumptions), exit 0

    uv run chemlean --sorries three_bodies/leaves/h7-shared-7-h-j-sign-orient-a3.chem.py
    # ok (18 theorems; resting 15 on assumptions), exit 0; no sorry listed

    uv run ruff check three_bodies/leaves/h7-shared-7-h-j-sign-orient-a3.chem.py
    # All checks passed!, exit 0

    uv run ruff format --check three_bodies/leaves/h7-shared-7-h-j-sign-orient-a3.chem.py
    # 1 file already formatted, exit 0

The fifteen "resting on assumptions" are the `with given` proofs, each with an exact
`example`. Three theorems rest on nothing: the twelve-point frame check, the four-term
telescoping identity, and the exact rational quarter-turn instance. The full pytest suite and
`general_theorem.chem.py --sorries` were not run: this leaf edits nothing that either program
imports. No file other than the two owned ones was written; nothing was committed.
