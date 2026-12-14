# m1-extract-s2-switch-certificate-carry: micro-ledger for s2-switch-certificate-carry under S2

Read-only extraction. This file writes no proof program and edits no existing file. It splits
the exact remaining claim of child `s2-switch-certificate-carry` under node **S2** (M2) of
[`LEAF_B.md`](../../LEAF_B.md) into elementary obligations with one proof step each, and names
every excluded piece and why. It claims no strict closure.

## Sources read

- [`s2-switch-certificate-carry.md`](s2-switch-certificate-carry.md) and
  [`s2-switch-certificate-carry.chem.py`](s2-switch-certificate-carry.chem.py), the whole child.
- The directly linked dependency ledger it rests on: [`s2-hysteresis-dwell-time.md`](s2-hysteresis-dwell-time.md)
  (the rule, the dwell time, the band statement) and
  [`s2-switch-gate-all-levels.md`](s2-switch-gate-all-levels.md) (the gate table, quoted).
  Their `.chem.py` files were read for the algebra already checked.
- [`LEAF_B.md`](../../LEAF_B.md), row S2 and M2.
- `notes/107-b-handover-gate.md` is cited by the child but **not opened here**; the gate is
  treated as the read-only join the child says it is. No outside paper is used.
- chemlean's `docs/specs/language.md` and `examples/bounces_add_up.chem.py`, to decide what the
  current prover can show. Every row marked *proposed route* below was checked with
  `uv run chemlean` during this extraction; all passed in a scratch directory that was then
  removed.

## The exact remaining claim

The child's statement **as given is ill-posed**; it records a corrected statement that is
proved-conditional on note 107. The remaining claim has four parts:

1. **Theorem A.** On a level where the gate of note 107 holds for the body `i` shared by pairs
   `ij` and `ik` (with `hg >= h`), no change between `ij` and `ik` occurs at any `t1 > 0`.
   The proof uses, at the switch, `r_ij = h r_ik`, `r_jk >= r_ik`, the gate `y = r_jk/p < t < 1`
   with `p = min(r_ij, r_ik) = r_ik`, and the band `max(r_ij, r_ik) <= hg p`.
2. **Corollary B.** On levels where all three bodies are gated, no change ever occurs; on
   one-body-gated levels only the pairs sharing that body are excluded; on the other 183 levels
   Theorem A says nothing.
3. **Section 3 defects.** (i) the margin identity `E_pair - E = U - T` and the missing bound on
   `T`; (ii) the dwell time `tau_h = (h-1)d/(2V)` and its use; (iii) node B.
4. **Section 4 additive loss.** After `N` changes each losing `>= c`, the margin is at most
   `e - Nc`, which is not positive once `Nc >= e`; a summable loss leaves a positive margin.

Eligible below are only self-contained finite algebra, order, substitution and finite-induction
steps over exact rationals/reals that current chemlean proves. The gate, the level table, the
global-minimum rule, the missing `T` bound, node B, summability, the open sub-lemmas C1-C3 and
all numerical evidence are DROPPED unweakened in the last section.

## Case coverage

| Case of the child | Eligible rows | Dropped pieces |
|---|---|---|
| Theorem A, switch state lies in the band | S2C-01, S2C-02 | D-GATE, D-RULE |
| Theorem A, gate gives strict nearest | S2C-03, S2C-04, S2C-05, S2C-06 | D-GATE |
| Theorem A, contradiction / no switch, both directions | S2C-07, S2C-08, S2C-09 | D-RULE, D-SHARE |
| Corollary B, seven all-gated levels | none | D-GATE, D-TABLE, D-COMBO |
| Corollary B, one-body-gated levels | none | D-TABLE, D-OPEN |
| Corollary B, 183 no-gate levels | none | D-TABLE |
| `h` choice in `(1, hg]`, dwell positive | S2C-01, S2C-13 | D-TABLE (that `hg=1.002` is available) |
| Section 3(i), margin identity | S2C-10, S2C-11 | D-STATE, D-DEFECT |
| Section 3(ii), dwell time algebra | S2C-12, S2C-13 | D-UPPER |
| Section 3(iii), node B | none | D-NODEB |
| Section 4, `e - Nc` after `N` losses | S2C-14, S2C-15 | D-LOSSPREM |
| Section 4, `Nc >= e` leaves no margin | S2C-16, S2C-17 | D-INF, D-NFIN |
| Section 4, summable loss leaves a margin | S2C-18 | D-SUM, D-MULT, D-N93 |
| Section 5, C1-C3 | none | D-C1, D-C2, D-C3 |

Every clause is either a row or a named dropped piece. No row states the conclusion as a
hypothesis: the switch rule `l >= p` in S2C-07/S2C-09 is the *negation* of "no switch", and the
exact per-step loss in S2C-15 is an induction antecedent, not the "loss at least `c`" claim.

## Eligible obligations (dependency order)

All symbols are exact reals/rationals. Route is the proposed chemlean theorem; each was checked
with the current prover. "Supplies" names the part of the claim the row feeds.

| id | exact hypotheses | exact conclusion | one proof step | supplies | route |
|---|---|---|---|---|---|
| S2C-01 | `h <= hg`, `g > 0` | `h*g <= hg*g` | multiply `h <= hg` by `g > 0` | band `max <= hg p`, and `h in (1,hg]` | `a_switch_state_is_in_the_gate_band_when_h_is_at_most_the_gate_h` |
| S2C-02 | `h >= 1`, `g > 0` | `g <= h*g` | multiply `1 <= h` by `g > 0` | `p = min(r_ij,r_ik) = r_ik` | `the_minimal_gap_is_the_smaller_gap` (proposed) |
| S2C-03 | `l == y*p`, `y < t`, `p > 0` | `l < t*p` | substitute `l = y*p`, then multiply `y < t` by `p > 0` | gate ratio to a product | `a_ratio_below_one_scales_the_gap` (proposed) |
| S2C-04 | `t < 1`, `p > 0` | `t*p < p` | multiply `t < 1` by `p > 0` | `t p < p` | `a_factor_below_one_shrinks_the_product` (proposed) |
| S2C-05 | `a < b`, `b < c` | `a < c` | transitivity of `<` | chain `l < t p < p` | `a_chain_of_strict_orders_is_strict` (proposed) |
| S2C-06 | `l == y*p`, `y < t`, `t < 1`, `p > 0` | `l < p` | S2C-03, then S2C-04, then S2C-05 | gate gives strict nearest, `r_jk < p` | `under_the_gate_the_third_pair_is_strictly_nearest` |
| S2C-07 | `p > 0`, `l == y*p`, `l >= p` | `y >= 1` | divide `l >= p` by `p > 0`, substitute `l = y*p` | switch rule forces `y >= 1` | `a_switch_rule_forces_the_ratio_at_least_one` (proposed) |
| S2C-08 | `y < t`, `t < 1` | `y < 1` | transitivity of `<` | gate forces `y < 1` | `a_ratio_below_t_below_one_is_below_one` (proposed) |
| S2C-09 | `p > 0`, `l == y*p`, `y < t`, `t < 1`, `l >= p` | not satisfiable: no such `l` (S2C-06 gives `l < p`, S2C-07 gives `y >= 1`) | contradiction of `l < p` with `l >= p` (equivalently `y < 1` with `y >= 1`) | Theorem A conclusion, direction `ij->ik` | `under_the_gate_a_switch_through_the_shared_body_cannot_happen` (proposed) |
| S2C-10 | `E == Ep + T - U` | `Ep - E == U - T` | move `Ep` and `E` across the identity | margin identity | `the_margin_is_the_far_pull_minus_the_far_motion` |
| S2C-11 | `Ep - E == U - T`, `U > T` | `Ep - E > 0` | substitute `Ep - E = U - T`; `U - T > 0` | positive defect when `T < U` | `a_positive_pull_minus_motion_gives_a_positive_margin` (proposed) |
| S2C-12 | `V > 0`, `tau == (h - 1)*d/(2*V)` | `tau*(2*V) == (h - 1)*d` | multiply the definition by `2*V != 0` | dwell-time algebra | `the_dwell_time_is_the_gap_change_over_twice_the_speed` |
| S2C-13 | `V > 0`, `h > 1`, `d > 0` | `(h - 1)*d/(2*V) > 0` | `h-1 > 0`, `d > 0`, `V > 0`, product and quotient of positives | dwell time positive | `the_dwell_time_is_positive` (proposed) |
| S2C-14 | `m1 <= m0 - c`, `m0 <= e - c*n` | `m1 <= e - c*(n + 1)` | substitute `m0`'s bound and combine `-c*n - c = -c*(n+1)` | one switch of the additive loss | `a_loss_step_keeps_the_linear_budget` (proposed) |
| S2C-15 | `c > 0`, start `(m,n) = (e,0)`, each step `(m,n) -> (m-c, n+1)` | after any number of steps, `m <= e - c*n` | finite induction (`repeats`) with invariant `m <= e - c*n` | margin `<= e - Nc` | `a_fixed_loss_reduces_the_margin_by_a_fixed_amount` (proposed, `repeats`) |
| S2C-16 | `c > 0`, `N*c >= e` | `e - N*c <= 0` | subtract and use `N*c >= e` | no positive margin left | `a_fixed_loss_per_switch_uses_up_any_margin` |
| S2C-17 | `c > 0`, `N*c > e` | `e - N*c < 0` | subtract and use `N*c > e` | strictly negative past `e/c` switches | `a_fixed_loss_past_the_margin_turns_it_negative` (proposed) |
| S2C-18 | `S <= e - einf`, `einf > 0` | `e - S > 0` | `e - S >= einf > 0` | summable loss leaves a positive margin | `a_summable_loss_leaves_a_positive_margin` (proposed) |

Direction `ik->ij` uses the same rows with `j` and `k` exchanged; the band and the ratio are
symmetric in those two labels, so no separate algebra is needed.

## DROPPED (ineligible, with reason)

**D-GATE.** The gate of note 107, `y = r_jk/p < t < 1` throughout the band (H1, named sorry
`the_gate_itself_is_note_107`). Reason: an unproved read-only join and a cited source, not
derived here. S2C-03 and S2C-06 take the conclusion `y < t < 1` as an explicit antecedent; that
a real level supplies it is dropped.

**D-RULE.** The global-minimum switch rule, `r_jk >= r_ik` at a change to the nearest pair (H3),
read from the dwell-time leaf. Reason: unproved read-only join. S2C-07 and S2C-09 carry `l >= p`
as an explicit antecedent; the dynamics supplying it is dropped. Its absence is exactly what the
child says would break Theorem A.

**D-SHARE.** That a change `(ij;k)->(ik;j)` has the two exchanged pairs sharing the body `i`.
Reason: a finite combinatorial fact about the three labels, not scalar algebra; chemlean has no
finite sets or index enumeration. S2C-01/S2C-02 use the resulting scalar band `max <= hg p`, not
the sharing itself.

**D-TABLE.** The 195-level gate table, the count of gated levels, and that `hg = 1.002` is
available (H2). Reason: numerical evidence plus a read-only join quoted from
`s2-switch-gate-all-levels`, which itself rests on H3 and a rounded-down `W`. Corollary B's
level lists are wholly ineligible.

**D-COMBO.** "Any two pairs of three bodies share one body, so if all three bodies are gated no
change occurs." Reason: finite combinatorics outside chemlean's scalar language, and its use in
Corollary B additionally rests on D-TABLE and D-GATE.

**D-OPEN.** The one-body-gated levels: changes between `ij` and `jk`, or `ik` and `jk`, are not
excluded because `j` or `k` is not gated. Reason: open; the child leaves them unproved, and no
scalar row can close them.

**D-STATE.** That the far body `j` at a switch is "not far", so no stated hypothesis bounds `T`.
Reason: external analysis of the configuration, a meta-argument about missing hypotheses, not a
finite implication; S2C-11 only takes `T < U` as an antecedent.

**D-DEFECT.** A lower bound on `E_ik - E` depending only on `(e, eta, t, h, m, E, L)` from the
state at `t1`. Reason: open (C2); the child shows the hypotheses do not imply it, and no finite
algebra gives it.

**D-UPPER.** "Spin drift `Lip * tau_h`" as a bound on the drift since the floor was last
established. Reason: a lower bound on dwell time used as an upper bound; correcting it needs an
upper bound on elapsed time, which is external analysis (C1), not a scalar step.

**D-NODEB.** Node B, named sorry `the_margin_across_a_compact_segment_with_switches`. Reason:
open obligation M2; not a finite algebra step.

**D-LOSSPREM.** "Each change carries a loss of at least `c > 0`", from re-expressing the state in
new Jacobi variables with a Lipschitz constant times a dwell-time step. Reason: unproved
read-only join / external analysis. S2C-14/S2C-15 take an exact per-step loss `c` as an
antecedent; the "at least `c`" dynamical claim is dropped.

**D-INF.** "Infinitely many changes, or more than `e/c`, use up any margin; no bound on `N` is
known in general." Reason: external analysis; the failure of additive loss over infinitely many
switches needs an unbounded count, which is D-NFIN and D-C1, not arithmetic.

**D-NFIN.** Local finiteness of changes in time and their possible infiniteness over an infinite
tail. Reason: the dwell-time leaf's counting argument, an unproved read-only join from a sibling
leaf.

**D-SUM.** "The loss is summable, `sum loss_n <= e - e_inf` with `e_inf > 0`." Reason: a
condition on the orbit, external analysis; S2C-18 only checks its arithmetic consequence.

**D-MULT.** The multiplicative rule `e_n = e_0 prod (1 - c_n)` and the finiteness of `sum c_n`.
Reason: external analysis over an infinite product; not a finite scalar step.

**D-N93.** The independent-error bound of note 93. Reason: cited source, read in header only;
the child does not rely on it, and nothing here does either.

**D-C1, D-C2, D-C3.** The three minimal sub-lemmas of section 5: an upper bound on the time
between changes (or finiteness of `N`), a lower bound on `E_Q - E` from the history, and
summability of those losses. Reason: all three are open; the child states none is shown.

## Hypothesis audit

No desired conclusion is placed among the hypotheses. S2C-09's `l >= p` is the switch rule, the
negation of the conclusion "no switch"; S2C-15's exact per-step loss `c` is the induction
antecedent, and the stronger "at least `c`" claim is D-LOSSPREM. S2C-10's identity is the
definition of the margin, not the positive-defect conclusion (which is S2C-11 and assumes
`T < U` separately). Nothing assumes the gate, the table, the switch rule, summability, or
finiteness of `N`.

## Status

The eligible rows are the mechanical core the child's own `.chem.py` already checks or that
follow from it by one substitution, order or finite-induction step; all were rechecked. They do
**not** prove the child: Theorem A still needs D-GATE and D-RULE, Corollary B needs D-TABLE, and
the certificate carry across a change of binary is exactly the open C1-C3. No self-declared
strict closure; `strict_closed = false`.
