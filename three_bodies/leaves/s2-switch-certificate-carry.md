# S2: carrying a certificate across a change of binary

Serves node S2 (and M2) of `LEAF_B.md`. Program: `s2-switch-certificate-carry.totum.py`
(6 theorems, 1 named sorry; `--sorries` lists the one). The gate H1 is shown since 2026-12-17
by [m2-note-107-gate](m2-note-107-gate.totum.py).

**Status: the statement as given is ill-posed in three places and is not proved.** A corrected
and stronger statement is **proved-conditional** (on note 107 as read): on a level where the gate
holds for the shared body, the switch in the claim **cannot happen at all**. For levels with no
gate the carry is open, and the additive-loss form is shown to be unusable.

## Joins by reading, and sources

| Source | Status |
| --- | --- |
| `notes/107-b-handover-gate.md` sections 1 to 3 | read in full. The gate (y < t in the band) is used as stated. H1: `the_gate_itself_is_note_107` calls `the_gate_excludes_the_band` of `m2-note-107-gate`, shown for every state; read are its joins J1, J2 and J3. |
| `leaves/s2-hysteresis-dwell-time.md` | read in full. The rule (switch when g_P = h gmin, to a pair with g_Q = gmin) is taken from it. |
| `leaves/s2-switch-gate-all-levels.md` | read in full. The table of gated levels is quoted, not recomputed (H2). |
| `leaves/s2-exit-margin-lipschitz.md`, `s2-compact-spin-bootstrap.md`, `m2-infinite-switches-time.md`, `m2-turn-margin-formula.md` | read in part (headers and set-up). Used only for the remarks in section 4. |
| `the_end_state.totum.py` | read, docstring. The margin is u = E_pair - E at a turn. |
| `notes/93-b-state-errors.md` | read, section 1 start. `notes/108-b-tail-work.md` | read, section 1 only. Neither is used beyond a remark. |
| Any outside paper | none used. |

Hand joins: H1 the gate (shown in `m2-note-107-gate`, up to its joins J1, J2, J3); H2 the gate table of the sibling leaf; H3 the
reading of the rule in section 1 (hysteresis over all three gaps, not over two). No float run.

## 1. Setting and the rule

G = 1, E = -W < 0, masses, floor d, hysteresis h > 1. The assignment (P; far body) changes from P
at time t1 > 0 when g_P(t1) = h gmin(t1), to a pair Q with g_Q(t1) = gmin(t1) (dwell-time leaf,
section 3). A change (ij;k) to (ik;j) therefore has, at t1,

    r_ij = h r_ik,    r_jk >= r_ik.                                       (S)

The pairs ij and ik share the body i. The gate of note 107 for the body i with parameter hg:
for the band max(r_ij, r_ik) <= hg p, p = min(r_ij, r_ik), one has y = r_jk / p < t < 1.

## 2. Theorem A (a gated shared body forbids the switch)

**Hypotheses.** The level has the gate for the body i with constants (t, eta, G0) at some
hg >= h. A solution on [0, T] has all gaps >= d. **Claim.** No change between ij and ik
(either direction) happens at any time t1 > 0.

**Proof.** Take (S) at t1. Then p = r_ik and max(r_ij, r_ik) = h r_ik <= hg p, so the state is in
the gate band (chem `a_switch_state_is_in_the_gate_band_when_h_is_at_most_the_gate_h`). The gate
gives r_jk < t p < p. But (S) gives r_jk >= r_ik = p. Contradiction (chem
`under_the_gate_the_third_pair_is_strictly_nearest`). The other direction is the same with j and
k exchanged. []

Dependence on H3. The step r_jk >= r_ik uses the global-minimum rule (the new pair is a
nearest of all three). If the assignment instead compared only r_ij with r_ik, ignoring r_jk,
then (S) would lack r_jk >= r_ik, and the gate (r_jk < t p) would not contradict it: Theorem A
would fail, and a change to a pair that is not the nearest would be possible in the band. The
theorem holds only for the rule of the dwell-time leaf.

Note what was not used: the margin e, the spins, the segment, G0 and eta. Only y < t < 1.

**Corollary B.** Using the sibling leaf's table (quoted), with h in (1, 1.002]:

- On levels 314, 341, 376, 1102, 1544, 1947, 1987 the gate holds for **all three** bodies. Every
  pair of pairs shares one body, so **no change of binary ever occurs after time 0**. The far
  body is fixed for the whole orbit by the initial rule. The question "carry across a switch"
  is empty there. M2 reduces to M1 (same binary) on these seven levels, conditional on H1, H2.
- On levels 101, 551, 1059, 1320, 1561 the gate holds for one body i only. Changes between ij and
  ik are excluded. Changes between ij and jk, and between ik and jk, are not (they share j or k,
  which are not gated). Those remain open.
- On the other 183 levels there is no gate and Theorem A says nothing.

Caveat on h: the hysteresis h is a free choice for the proof. Choose it in (1, hg]. The dwell
time (h-1) d/(2V) stays positive. For the four levels of note 107 hg = 1.002 is available.

## 3. What is wrong with the statement as given

1. **(i) names the wrong energy.** The gate bounds E_jk from above (E_jk < -eta W), the pair
   that is not exchanged. It gives no lower bound on the defect E_ik - E of the new pair. By the
   identity E_pair - E = U - T (U the far body's pull, T its motion; chem
   `the_margin_is_the_far_pull_minus_the_far_motion`), a lower bound needs T < U for body j. At a
   state with (S), the far body j is at distance about r_ik from i and not far at all. No
   hypothesis stated bounds T. A defect depending only on (e, eta, t, h, m, E, L) is therefore
   not available from the state at t1 alone. I did not construct a state with T >= U on a
   sampled level, so I do **not** claim it is false at those levels; I claim the hypotheses do not
   imply it.
2. **(ii) uses a lower bound as an upper bound.** The dwell time tau_h = (h-1) d/(2V) is a lower
   bound for the time between two changes. A spin drift Lip * (elapsed time) needs an **upper**
   bound on the elapsed time since the floor was last established. On a compact segment that
   time is not bounded in anything the lemma has. "Drift Lip * tau_h" is the drift over the
   shortest possible dwell, not the longest. The statement as written confuses the two.
3. **(iii) is node B in disguise.** "The next outward crossing has margin e'' >= e' - loss" is the
   step from one turn to the next across the whole compact segment. Its open status is the
   `sorry` of `the_end_state.totum.py`. A loss "explicit" in the data (e, eta, t, h, m, E, L)
   would solve B on those levels, which nobody has. Named sorry
   `the_margin_across_a_compact_segment_with_switches`.

## 4. Accumulation of loss (the second half of the request)

Suppose each change carries a loss of at least c > 0 (for instance from re-expressing the
state in the new Jacobi variables, with a Lipschitz constant times a dwell-time-sized step; the
sibling leaves give such constants). After N changes the margin is at most e - N c. For
N c >= e this is not positive (chem `a_fixed_loss_per_switch_uses_up_any_margin`). So:

- An **additive loss e' = e - c per switch fails** on any orbit with infinitely many changes,
  and on any with more than e/c changes. This is the answer the request allows.
- Changes are locally finite in time (dwell time) but may be infinite in number over an infinite
  compact tail, so no bound on N is known in general.
- The only rule that cannot diverge is a **summable** loss: loss_n with the sum of loss_n at most
  e - e_inf for a fixed e_inf > 0. This is a condition on the orbit, not on (e, ...) alone. A
  multiplicative rule e_n = e_0 prod (1 - c_n) needs the sum of c_n finite too.
- The independent-error bound of note 93 says the same for adversarial per-step errors: a sum of
  independent error radii cannot diverge on a regular level (read in header only; the remark is
  not relied on).

## 5. Corrected statement

(a) Theorem A and Corollary B above (proved-conditional on H1, H2).
(b) For pairs not excluded by A: the carry needs a **summable per-change loss**, proved from
    nothing here. Minimal sub-lemmas, none shown:

- C1. A bound, on a no-hit level, of the time between two consecutive changes from above, or a
  proof that the total number of changes is finite on orbits with a margin.
- C2. A lower bound on E_Q - E at a change (S) from the history, not the state alone.
- C3. Summability of the losses of C2 over the changes.

## 6. Not done

Full tests and ruff, by instruction. No float run. Sorries listed above. Joins H1 to H3.
