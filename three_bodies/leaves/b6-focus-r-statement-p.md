# b6-focus-r-statement-p: the sub-threshold circular first-leg separator (canonical verdict)

Parent R of [LEAF_B.md](../../LEAF_B.md) (row R), child **Statement P**: *the sub-threshold
circular first-leg separator.* Exact residual: **prove the exact circular first-leg separator with
a computable decision, not only an enclosure.**

Program: [b6-focus-r-statement-p.chem.py](b6-focus-r-statement-p.chem.py). `uv run chemlean`
prints `ok (27 theorems; resting 8 on assumptions)`; `--sorries` lists **no sorry**. The eight
assumptions are the `given(...)` hypotheses of the conditional steps (sign stability, the
uniform-margin implications, the vanishing-margin step, the ring-average no-common-zero, the
order-nine harmonic, the exponent gap); they are implications, not missing steps.

**Status: reduced. Not closed. `strict_closed = false`.** The three independent attempts a1, a2,
a3 are judged below, and their sound content is synthesised. None proves the child. What is
established exactly: the separator is the sign of one functional `B_inf`; off the tidal boundary
layer its sign is decided by exact rational comparison, never an enclosure; on a compact family a
uniform fixed-order decision is **equivalent** to `inf |B_inf| > 0`, i.e. the family missing the
zero set `Sigma = {B_inf = 0}`; the note-125 velocity box always meets `Sigma`, so P is false as a
box-universal statement and its real content is the record family's avoidance of `Sigma`; and the
corpus's order-nine coefficient is **incomplete** (a same-order drift term is missing). The core
`inf_F |B_inf| > 0` is not proved and not refuted. No statement is weakened, no bound widened, no
case dropped.

## 0. Judgment of the three attempts

| Attempt | Own status | What it contributes to the canonical verdict | Its gap |
| --- | --- | --- | --- |
| [a1](b6-focus-r-statement-p-a1.md) | reduced, no sorry | the **exact one-launch decision** by sign stability (its Thm 1); the **equivalence** "uniform fixed order iff `inf_K|B_inf| > 0`" (Thm 3); the box-straddle refutation (Thm 4) | treats the order-nine coefficient as a constant (its `S_9`); the equivalence is stated with a uniform vanishing remainder, which silently excludes a flat launch |
| [a2](b6-focus-r-statement-p-a2.md) | stuck, one `sorry` | the clean **decider vs fixed-clock-order** distinction (Thm D: decidable iff `B_inf != 0`; Thm F: fixed order iff no flat launch); the **product-ansatz** failure; the scope correction | records the child as a `sorry`; its fixed-order/decider distinction needs the flat launch it never constructs |
| [a3](b6-focus-r-statement-p-a3.md) | reduced, no sorry | the **ring-average cascade is never flat** at frozen `e3`; the **drift correction**: the order-nine coefficient is not `Psi` alone; the enclosure/decision arithmetic | does not recompute the complete `c_9`; does not close the bounded-order statement |

**Route selected.** The canonical statement is the **synthesis**, not one attempt. It keeps a1's
exact decision and equivalence, a2's decider/fixed-order wording and product-ansatz failure, and
a3's order-nine drift correction. a3's correction is the one substantive thing the other two miss:
it shows that the finite cascade of the corpus is not pinned even at the first non-trivial tie
set, so no attempt's order-nine step can be taken as proved. None of the three weakens P; a1 and
a2 correct only its **quantifier** (box-universal is false; node-R set is the claim), which is not
a weakening of the node-R statement but a correction of what it says.

## 1. The exact object, and what the corpus supplies

Setting of the sibling [b4-r-return-statement-p-radial-circular](b4-r-return-statement-p-radial-circular.md):
`G = 1`, masses `m1,m2,m3 > 0`, `m = m1+m2`, `mu = m1m2/m`, `mu3 = m m3/(m+m3)`, `K = m+m3`;
outer `Y, V`, `R = |Y|`, `e = Y/R`, `h = Y x V`, `s = R^(-1/2)`, `z = V/s`, `w = e.z`, inner
direction component `e3`. The outer energy per `mu3` is `B = R'^2/2 - K/R + h^2/(2R^2) = V^2/2 -
K/R`, and `B_inf = lim_{R->inf} B` along the outgoing leg.

**Fate trichotomy (exact reading, checked arithmetic).** `B_inf > 0`: `R'^2 -> 2B_inf > 0`, fast
escape. `B_inf < 0`: `R'^2 < 0` for large `R`, a turn at the larger Kepler root, re-entry.
`B_inf = 0`: the zero-speed (parabolic) departure. So the **exact separator** is `Sep(x) =
sign(B_inf(x))`, and Statement P says `Sep` never takes `0` on the record launch family and is
decided by one fixed finite clock order for all large `R`.

**What is exact in the corpus.** At a section, `B_s = (z^2/2 - K)/R` exactly (program
`launch_energy_is_z_squared_over_two_minus_K_over_R`); `dB/dR = W` with `|W| <= C_W/R^4` gives
`B_inf = B_s + int_R^inf W dR` with `|B_inf - B_s| <= C_W/(3R^3)` (program
`the_tail_of_the_tidal_work_is_C_over_three_R_cubed`). The averaged energy reads
`B_inf = B_s + Ubar(Y_s)`, with the averaged quadrupole `b6 = -C(1-3e3^2)`,
`C = G m3 mu a^2/(4 mu3) > 0`, the oscillating quadrupole `Psi = A sin(2(phi_s-psi))`,
`A = 9C(1-e3^2) sqrt(2K)/(2n) > 0`, the averaged octupole **zero** by parity, and the averaged
hexadecapole at `R^-5`. These coefficient formulas are **cited** from the sibling leaf (join J4),
not re-derived; the program re-checks their signs and tie sets.

## 2. The exact separator, and the computable decision (a1's Theorem 1)

**Theorem 1 (exact sign decision, off the boundary layer).** Let the launch data and a section `R`
be given, and let `C_W` bound `|W|` on the leg. If `|B_s| > C_W/(3R^3)` then
`sign(B_inf) = sign(B_s)`: `B_s > C_W/(3R^3)` gives `B_inf > 0`, and `B_s < -C_W/(3R^3)` gives
`B_inf < 0`.

*Proof.* `|B_inf - B_s| <= C_W/(3R^3) < |B_s|` puts `B_inf` on the same side of zero as `B_s`.
Both directions are the symbolic steps `positive_launch_energy_above_the_tail_keeps_the_sign_of_
B_inf` and `negative_launch_energy_below_minus_the_tail_keeps_the_sign_of_B_inf`; the threshold
`B_s > C/(3R^3) iff R^3 > C/(3B_s)` is `the_positive_margin_is_R_cubed_above_C_over_three_Bs`. ∎

This is the exact separator with a **computable decision**: the test compares the exact rational
`B_s` with the exact rational `C_W/(3R^3)`, and a passed test certifies the sign of the limit, not
a bracket. It is **strictly stronger than an enclosure**: an enclosure returns `B_inf in [lo, hi]`,
whereas this returns the sign itself. The test **fails** only in the boundary layer
`|B_s| <= C_W/(3R^3)`, where the tide competes with the launch energy and only the accumulated
tide decides. So a computable decision for a **single** launch off the boundary layer is supplied;
what P needs beyond this is **uniformity over the family** (Section 3), which is the open part.

## 3. Uniformity: the exact characterisation

Let `F` be a compact launch family with a uniform bound `C_W` (join J1 on a compact set).

**Theorem 2 (uniform fixed order iff a positive lower bound).** The following are equivalent:
(a) one fixed clock order decides every launch of `F` for all large `R`, with a uniform positive
margin; (b) `inf_F |B_inf| > 0`; (c) `F` does not meet the separator `Z = {B_inf = 0}`.

*Proof.* (b)`=>`(a): `|B_s| >= |B_inf| - C_W/(3R^3) >= m - C_W/(3R^3) > C_W/(3R^3)` once
`C_W/(3R^3) < m/2` (`m = inf_F |B_inf|`), so the launch-energy order already decides with the
margin; this is `a_positive_lower_bound_on_B_inf_gives_a_uniform_margin` and its negative mirror
`a_negative_upper_bound_on_B_inf_gives_a_uniform_margin`. (a)`=>`(b): if `inf|B_inf| = 0`, pick a
launch with `|B_inf| < e/2`; a fixed order `k` with uniform margin `e` and remainder `E_k(R)->0`
would give `|S_k| <= |B_inf| + E_k(R) < e` for large `R`, a contradiction
(`a_vanishing_margin_cannot_be_certified_by_a_fixed_order`). (b)`<=>`(c): a continuous function on
a compact set is bounded away from zero exactly when it never vanishes (join J2). ∎

**a2's refinement.** The *decider* form "a sound-and-complete two-way machine" holds iff
`B_inf != 0` on `F` (a2 Theorem D). The *fixed-clock-order* form can in principle fail on a
**flat** launch (every coefficient zero but `B_inf != 0`); a2 Theorem F makes the fixed-order form
equivalent to the empty intersection of the nested tie sets `T_K = {b_2 = ... = b_K = 0}`
(Cantor's theorem, join J7). The two forms coincide when the partial-sum remainder vanishes, which
is exactly the non-flat case. Both are blocked by the same core: a proof that `F` misses `Z`, with
a margin. Theorem 2 is the sharpest form that holds under the uniform remainder reading.

**Consequence.** The residual "a computable decision, not only an enclosure" is, family-wide,
**exactly** the scalar condition `inf_F |B_inf| > 0`, equivalently `F ∩ Z = empty` with a margin.
It is not an inequality to be improved and not an interval to be narrowed: it is a nonvanishing
statement. This is the main positive result of the three attempts, and a1 (Thm 3) and a3 (Thm 4.3)
derive it independently.

## 4. The velocity box meets the separator: the scope correction

Note 125's box is `K <= w^2 <= 3K` with `q = |e x z|^2 <= K/8`, so `B_s = (w^2+q)/(2R) - K/R`.
At `w^2 = K`, `q <= K/8`: `B_s <= (K+K/8)/(2R) - K/R = -7K/(16R) < 0`. At `w^2 = 3K`:
`B_s >= 3K/(2R) - K/R = K/(2R) > 0`. The tail cannot flip either end once `R^2 > 16C_W/(21K)` and
`R^2 > 2C_W/(3K)` (program `the_box_ends_have_opposite_launch_energy`,
`the_tail_cannot_flip_either_box_end`, `the_box_ends_bracket_a_zero_of_B_inf`). With continuity of
`B_inf` in `w` (join J2), the intermediate value theorem gives a launch in the box with `B_inf = 0`.

**Reading (a1 Thm 4, a2 §2.4, a3 §1).** The literal claim "no first parabolic departure over the
velocity box" is **false** for every large `R`: the box always straddles `Sigma`. So P is false as
a statement quantified over *every* compact family in the box, and no proof may use the box alone.
The meaningful child is the **node-R record launch set** (launches reached by the same orbit at a
trip index); its avoidance of `Sigma` is the genuine input. This is a correction of the
**quantifier**, not a weakening of the node-R claim: the node-R claim is exactly "the record set
avoids `Sigma`", which is what Section 3's condition (b) says.

## 5. The cascade, and the order-nine gap (a3's correction)

In `s = R^(-1/2)` the clock coefficients are `D = z^2/2 - K` (order `s^2` generically; order `s^4`
in the boundary layer, merging with the next), the averaged quadrupole `b6` (order `s^6`, giving
`Phi = D R^2 + b6`), the oscillating quadrupole `Psi` (`s^9`), then `s^10` (averaged hexadecapole),
`s^11` (oscillating octupole). In `R`: `-3 > -9/2 > -5 > -11/2` (program
`the_multipole_orders_in_s_are_six_nine_ten_eleven`, `the_same_orders_in_R_are_decreasing`).

**The frozen-`e3` averaged cascade is never flat.** By the addition theorem the degree-`l` ring
average is `P_l(0) P_l(e3)`, giving `a_2 = (1-3u)/4` and `a_4 = (105u^2-90u+9)/64`, `u = e3^2`.
`a_2 = 0` iff `u = 1/3` (the magic angle), where `a_4 = -7/48 != 0`; so `a_2, a_4` never vanish
together (program `the_ring_averages_are_P2_and_P4_zero_times_the_legendre_of_e3`,
`at_the_magic_angle_the_averaged_hexadecapole_is_minus_seven_over_forty_eight`,
`the_two_averaged_multipoles_never_vanish_together_on_the_sphere`). Flatness cannot come from the
averaged multipoles alone.

**The first three orders are not a uniform separator.** `b6` has the exact sign of `3e3^2 - 1` and
vanishes at the magic angle (program `b6_vanishes_exactly_at_the_magic_angle`,
`the_b6_samples_match_the_cited_coefficient`); `Psi = A sin(2(phi_s-psi))` with `A > 0` is one
harmonic, zero exactly on its tie sine (program
`the_order_nine_coefficient_is_one_harmonic_and_vanishes_on_its_tie_set`). The three tie
conditions `z^2 = 2K`, `e3^2 = 1/3`, `sin(2(phi_s-psi)) = 0` are simultaneously inhabited inside
P's ranges (`K=2`, `z^2=4 in [2,6]`, `e3^2=1/3`, tie sine 0): there `D = b6 = Psi = 0` (program
`the_first_three_tie_conditions_are_simultaneously_inhabited`). Hence no fixed order in `{2,6,9}`
is the uniform separator.

**The new gap (a3).** The section coefficient `Phi(S) = D(S) S^2 + b6(e3(S))` is **not constant**.
The slow direction drifts at `e3(S) = e3_inf + O(S^(-3/2))` (join J5), so
`b6(e3(S))/S^3 = b6(e3_inf)/S^3 + b6'(e3_inf) . O(S^(-3/2))/S^3 = ... + O(S^(-9/2))`, the **same
order** as `Psi`. So the order-nine coefficient is **not** `Psi` alone: `c_9 = Psi + b6'(e3_inf).c
+ (the `D`- and `a`-drifts) + ...`, with `c` and the other variations **uncomputed** (program
`the_drift_of_the_direction_puts_the_quadrupole_at_order_nine`). The corpus's statement that
"order nine decides by `Psi`" is therefore **not established as written**: the same-order drift can
cancel or reverse `Psi`, and on the phase tie `sin(2(phi_s-psi)) = 0` (where `Psi` already vanishes)
the deciding order is this uncomputed `c_9` or later. This is a gap in the existing proof, not a
refutation of P.

## 6. Enclosure versus decision (the residual is not interval narrowing)

With `B_inf = A + Osc`, `|Osc| <= w = C s^(K+1)`, the interval `[A-w, A+w]` certifies a strict sign
iff `|A| > w`; if `|A| <= w` it contains both signs and certifies nothing, and a positive-width
enclosure can **never** certify `B_inf = 0` (program
`an_enclosure_decides_exactly_when_the_signal_exceeds_the_width`,
`a_positive_width_enclosure_at_zero_straddles_and_decides_nothing`). A bounded-order exact test
decides when the first nonzero coefficient has index `k0 <= K` and a uniform margin, because the
exponent gap `K + 1 - k0 >= 1 > 0` makes the signal dominate the tail for all small `s` (program
`a_bounded_order_exact_test_needs_a_uniform_margin`,
`the_exponent_gap_k_plus_one_minus_k0_is_positive`). Since `Sigma` is nonempty (join J6) and the
sign is discontinuous there, the residual is a genuine decision/nonvanishing problem: an enclosure
cannot substitute, and no constant can be improved to close it.

## 7. The precise blockers

**BP1 (the core).** `inf_F |B_inf| > 0` on the node-R record family, equivalently the record family
misses `Sigma = {B_inf = 0}`, equivalently no record first leg is exactly parabolic, equivalently
the deciding order is bounded over the family (no flat launch). Not proved and not refuted by the
corpus or by any attempt. By Theorem 2 this is both necessary and sufficient for the uniform
fixed-order form. This is the P2 critical-shot recognition core in energy form.

**BP2 (order-nine incompleteness; new, a3).** The complete `c_9 = Psi + b6'(e3_inf).c + ...` is not
available: the drift coefficient `c`, and the `D`/`a` variations, are uncomputed and sit at the
same order `s^9` as `Psi`. So the corpus's "order nine decides by `Psi`" is not established as
written; the finite cascade is not pinned even at its first non-trivial tie set.

**BP3 (no enclosure substitute).** `Sigma` is nonempty and the sign is discontinuous on it; a
positive-width bracket containing zero certifies nothing. P needs an exact sign or a margin, not a
narrower interval.

**BP4 (scope).** The box-universal reading is false (Section 4); the meaningful child is the
node-R record set version. This is a quantifier correction, not a weakening.

**What would close the child.** Any one of: (i) a proof of BP1 by direct positivity of `|B_inf|` on
the radial small-`H` strip; (ii) the notes' no-algebraic-arc descent (bounded deciding order, no
flat arc) carried to that strip — in the corpus this descent is itself reduced with named sorries
and is reported false in the model for the inner ladder; or (iii) the complete `c_9` (BP2) together
with a proof it is bounded away from zero on the tie set off the phase set, which would pin the
finite cascade but still needs the uniform margin beyond order nine. None is done.

## 8. Sources and read status

| Source | Read status |
| --- | --- |
| [b4-x-integration-r-node](b4-x-integration-r-node.md) (parent), [b4-r-return-statement-p-radial-circular](b4-r-return-statement-p-radial-circular.md), [b4-r-return-radial-circular-p](b4-r-return-radial-circular-p.md) | **read in full** |
| [r2-g6-r-circular-below-threshold-obstruction](r2-g6-r-circular-below-threshold-obstruction.md) (Statement P as posed, Prop D/D'), [b4-r-return-p2-boundary-interface](b4-r-return-p2-boundary-interface.md) | **read** (P as posed; `Sigma = {B_inf = 0}`) |
| the three attempts [a1](b6-focus-r-statement-p-a1.md), [a2](b6-focus-r-statement-p-a2.md), [a3](b6-focus-r-statement-p-a3.md) and their programs | **read in full** |
| `LEAF_B.md` rows R, P1-P3; `three_bodies/leaves/README.md` | read |
| `chemlean/docs/specs/language.md` and the `@theorem`/`given`/`show` rules | read |
| notes 125, 129, 130, 131, 132, 178, 180, 181, 182, 41 | **not read directly.** Used only as quoted in the leaves above; nothing here rests on their content beyond what those leaves state. |
| any paper outside the repo | none read, none used |

## 9. Joins made by reading (no program checks them)

* **J1 (model).** `Y'' = -K Y/R^3 + W`, `R'' = -K/R^2 + h^2/R^3 + e.W`, `|W| <= C_W/R^4`,
  `dB/dR = e.W`; the multipole tidal series of the circular inner pair. The standing model.
* **J2 (continuity and IVT).** `B_inf` is continuous in the launch data on a compact family (the
  flow is continuous and the improper tidal integral is uniformly small by J1); the intermediate
  value theorem.
* **J3 (tail).** `int_R^inf C_W rho^-4 d rho = C_W/(3R^3)`; the error of `B_s` against `B_inf` is
  at most this.
* **J4 (coefficients).** `b6 = -C(1-3e3^2)`, `C = G m3 mu a^2/(4mu3)`, and `Psi` are the sibling's
  formulas, cited; the program re-checks signs and tie sets only.
* **J5 (tail rate).** `e3(S) = e3_inf + O(S^(-3/2))` and `a(S) = a_inf + O(S^(-3/2))` on a
  zero-speed departure (statement-p J3 / tail calculus T4). The input to the drift correction.
* **J6 (`Sigma` nonempty).** `Sigma = {B_inf = 0}` is a nonempty parabolic-infinity set; the
  critical speed `v*` exists as the turn/fast-escape boundary. Used for the scope correction and
  the enclosure obstruction, never as a proof of P.
* **J7 (textbook).** Cantor's intersection theorem, the IVT, and a continuous function is
  sign-definite off its zero set.

No float run is used; every number in the program is an exact `Fraction`. No grid check is used.

## 10. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b6-focus-r-statement-p.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-r-statement-p.chem.py
uv run ruff check three_bodies/leaves/b6-focus-r-statement-p.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-r-statement-p.chem.py
```

Recorded exactly (run 2026-12-13 in this worktree):

```text
b6-focus-r-statement-p.chem.py: ok (27 theorems; resting 8 on assumptions)
b6-focus-r-statement-p.chem.py: ok (27 theorems; resting 8 on assumptions)
All checks passed!
1 file already formatted
```

`--sorries` lists **no sorry**. The eight assumptions are the `given(...)` hypotheses of the
conditional steps, not open steps. `general_theorem.chem.py --sorries` was not run: no file it
depends on changed. This canonical verdict edits no sibling leaf and makes no commit.

## 11. What is shown, and what is not

**Shown exactly (program).** The launch-energy identity; the tidal tail bound; sign stability (the
exact one-launch decision, both directions); the uniform-margin implications and the
vanishing-margin obstruction; the box straddle and the forced zero of `B_inf`; the non-flat frozen
ring-average cascade; the exact signs and tie sets of `D`, `b6`, `Psi`, and the inhabited
three-condition tie; the order arithmetic; the order-nine drift correction; the enclosure/decision
arithmetic; the nonzero tidal term of the product ansatz.

**Shown by hand (the .md).** The exact object `Sep = sign(B_inf)`; Theorem 1 (from the checked sign
stability); Theorem 2 (the compactness equivalence); the scope correction; the blockers BP1-BP4.

**Not shown, and not claimed.** That P holds or fails on the node-R record set; that `inf_F|B_inf| >
0` or that some record is exactly parabolic; the complete `c_9` or its sign; a flat launch; any
decision of a rational start; any closure of node R, P, or any sibling leaf. `strict_closed = false`
by design: the core `F ∩ Sigma = empty` is open.
