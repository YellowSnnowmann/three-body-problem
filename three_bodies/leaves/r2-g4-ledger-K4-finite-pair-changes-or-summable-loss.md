# r2-g4-ledger-K4: finite pair changes, or a summable loss at the changes

Serves g4-ledger (row K4, `M2.FINITE_CHANGES`). Kind: new-math. Program:
`r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.chem.py` (11 theorems; `--sorries` lists 3).

**Status: reduced.** Case (A) as asked, a bound N_ch computable from x for every x with E<0 and
NOHIT, is **false for real data** (figure-eight, section 4; the proof of that orbit is quoted, not
read). It is proved, on one hand join, for 7 of the 195 levels. For the other 188 levels it is
open. Case (B) is cut into one proved part (dwell time and rate) and one open part (the loss sum),
stated exactly in section 6. Nothing is proved for the 183 ungated levels.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `LEAF_B.md`, node M2 and the node table | read |
| `leaves/s2-hysteresis-dwell-time.md` | read in full (the dwell proof is restated in section 2) |
| `leaves/s2-switch-certificate-carry.md` | read in full (Theorem A, Corollary B, C1 to C3) |
| `leaves/s2-switch-gate-all-levels.md` | read, lines 1 to 90 (table of the 12 gated levels, count 183) |
| `leaves/m2-infinite-switches-time.md` | read in full (Theorem 1, GATE) |
| `leaves/r2-g4-ledger-K3-margin-from-diameter-bound.md` | read, first 80 lines (setting, join 3 on kinks) |
| `leaves/m2-gate-exact-decision.md` | read, lines 1 to 90 |
| `notes/107-b-handover-gate.md` | **not read here.** Used only through the leaves above. |
| Chenciner and Montgomery, Annals of Math. 152 (2000), figure-eight | **quoted from memory, not read.** Only the existence of the periodic orbit. |
| Initial data of the figure-eight (Simo's numbers, 8 digits) | **quoted from memory.** The float run below reproduces a period of 6.3259, so it works as data. |

Joins that no program checks:

- **H1.** The gate: in the band `max(r_ij, r_ik) <= hg min(r_ij, r_ik)` one has `y = r_jk/min < t < 1`
  (note 107 sections 1 and 2, through the leaves). It is the sorry `the_gate_itself_is_note_107`.
- **H2.** The table of the 12 gated levels is quoted from `s2-switch-gate-all-levels`. I did not
  recompute it.
- **H3.** The hysteresis rule is the one of the dwell leaf: change from P when `g_P = h gmin`, to a
  pair Q with `g_Q = gmin`. The proof of section 3 uses that Q is minimal against all three pairs.
- **H4.** The analysis of sections 2 and 3 (Lipschitz gaps, intermediate value step) is by hand.
  The program checks the arithmetic only.
- **H5.** The figure-eight is a counterexample to the universal statement only through the
  quoted theorem, and the float run is evidence, not proof.

## 0. Setting, and what the task asks

G = 1, masses > 0, E = -W < 0, NOHIT(x, d): all gaps >= d > 0 on [0, infinity). Fix h > 1.
S = m1m2 + m1m3 + m2m3, mu_min the least pair reduced mass, V^2 = 2S/(d mu_min),
tau = (h-1) d / (2V).

Two things can be called "the nearest binary changes".

- **Hysteresis changes**, the rule H3. This is what the carry of the margin follows (S2 leaves).
- **True changes**: a time where two gaps are equal and minimal and the nearest pair passes from one
  to the other. A true change is not always a hysteresis change, and the true changes have no dwell
  bound in this repository.

K4 is stated for hysteresis changes. Where the true flow is meant it is said.

The dichotomy "finite or infinite" is trivial. The content asked for is: a bound N_ch computable
from x in case (A); a summable loss and a margin above its sum in case (B).

## 1. Result in one table

| Claim | Status |
| --- | --- |
| Dwell time and count: t_n >= (n-1) tau, N(T) <= 1 + T/tau | **proved**, hand + program |
| Infinitely many changes give t_n -> infinity at least linearly | **proved** (same) |
| (A) on a fully gated level (7 levels): true nearest pair never changes; hysteresis changes only at t = 0 | **proved-conditional** on H1, H2 |
| (A) on a one-gated level (5 levels): no change between the two pairs of the gated body | **proved-conditional** on H1, H2; changes through the third pair stay open |
| (A) on the 183 ungated levels | **open** |
| (A) for all real x with E<0, NOHIT | **false** (figure-eight; quoted theorem and float run) |
| (B) summable loss, margin above its sum | **open**; cut into sub-statements in section 6 |

## 2. The dwell time and the count (proved)

Hypotheses of section 0. The proof is that of `s2-hysteresis-dwell-time`, restated.

1. *Speed.* In the centre frame T = sum m_a|u_a|^2/2 >= mu_ab |v_a - v_b|^2/2 (Lagrange
   identity, `the_pair_kinetic_energy_splits_with_the_reduced_mass` in the dwell leaf). E < 0 gives
   T < U <= S/d. So |v_a - v_b| <= V, and each gap is C^1 with |g'| <= V.
2. *After a change P to Q at t1.* g_Q(t1) = gmin(t1) and g_P(t1) = h g_Q(t1) (or >= at t1 = 0).
   Since h > 1, g_Q(t1) < h gmin(t1): the switch condition for Q fails strictly. So the next change
   time t2 is > t1, and g_Q(t2) = h g_X(t2) for the new minimal pair X.
3. *Gap difference.* f = g_Q - g_X has f(t1) <= 0 (Q was minimal) and f(t2) = (h-1) g_X(t2) >= (h-1)d.
   |f'| <= 2V. So t2 - t1 >= tau.
4. *Count.* t_N >= t_1 + (N-1) tau, so (N-1) tau <= T and N <= 1 + T/tau
   (`n_changes_in_time_T_need_T_at_least_n_minus_one_dwell_times`,
   `the_count_bound_is_one_plus_T_over_tau`). For T = infinity, t_n >= (n-1) tau.

So **N_ch(T) <= 1 + 2VT/((h-1)d)** for every x: a computable bound, but a bound that grows with T.
It is not a bound on the total. The statement "infinitely many changes imply infinite time, with a
rate" is exactly this: the n-th change is not before (n-1) tau. It is a lower bound for the time of
the n-th change. No upper bound is claimed. Changes can be as sparse as one likes, so this gives no
density, and none is claimed (compare Theorem 3 of `m2-infinite-switches-time`, which needs DENS).

## 3. Case (A) on gated levels (proved-conditional)

**Theorem A (restated from `s2-switch-certificate-carry`).** Let the level have the gate for the
body i with some hg >= h. Then no hysteresis change between ij and ik (either way) happens at any
t > 0.

*Proof.* At such a change r_ij = h r_ik, r_jk >= r_ik (Q is minimal against all three pairs, H3).
With p = r_ik the state is in the gate band, since h <= hg. H1 gives r_jk < t p < p. But r_jk >= p.
Contradiction (`a_gated_shared_body_forbids_a_change_between_its_two_pairs`). []

**Same argument for the true flow.** A true change from P to Q at time s needs g_P = g_Q = min and
the third gap >= min. The two pairs share a body i. If i is gated for h = 1, the state is in the
band at h = 1, and H1 gives third gap < min. So no true change between ij and ik occurs, at any
time including t = 0 (hand, H1).

**Consequence (N_ch).** On a level where all three bodies are gated, every pair of pairs shares a
gated body. So:

- the true nearest pair never changes (N_ch = 0 for the true flow),
- the hysteresis pair changes at most once, at t = 0, and not at all if the initial pair satisfies
  g_P0(0) < h gmin(0): **N_ch <= 1, computable from x.**

By H2 the fully gated levels are 314, 341, 376, 1102, 1544, 1947, 1987 (7 levels), with
h in (1, 1.002]. That closes `M2.FINITE_CHANGES` on these 7 levels, conditional on H1 and H2. The
loss ledger is empty there: there is nothing to carry across a change. This agrees with Corollary B
of the carry leaf. It adds only the statement for the true flow.

**One gated body (5 levels: 101, 551, 1059, 1320, 1561).** Only ij and ik, for the gated i, are
excluded. Every change then goes from jk to ij or ik, or back. The sequence of pairs alternates
between "jk" and "not jk". Whether it is finite is not decided by the gate. The H1 gate for the
other two bodies does not hold (H2).

**Why the gate cannot do more.** The gate bounds E_jk from above and gives y < t. It says nothing
at a state where jk is not the pair that is compact. At a change jk to ij we have r_jk = h r_ij and
r_ik >= r_ij, and nothing above r_ik. The band of body i needs max(r_ij, r_ik) <= hg r_ij, and r_ik
is not bounded that way. So the gate hypothesis of H1 is not met at the state.

## 4. The ungated levels, and why (A) is not a theorem of the hypotheses

The task asks that every change at an ungated level be covered by the 183 ungated levels of
`s2-switch-certificate-carry`. That is true by definition: the gated list (section 3) is the
complement. A change at an ungated level, or at a one-gated level between jk and a gated pair, is not
excluded by anything. So the claim "(A) holds" for the ungated levels is exactly the open
statement F below.

**F (finite changes, per level).** For each rational start x of an ungated level, the hysteresis
pair, on the orbit of x with E<0 and NOHIT, changes finitely often.

F cannot be proved from the hypotheses "E<0, NOHIT(x,d), positive masses" alone.

**Counterexample to the universal form (H5).** Equal masses 1, G = 1. The figure-eight orbit of
Chenciner and Montgomery is a periodic planar orbit with E<0 and no collision, so NOHIT holds with
some d > 0. At each collinear moment the middle body passes from being nearer one body to being
nearer the other, and the middle body changes six times a period. So the nearest pair changes six
times a period and so infinitely often. L = 0 there, so K = 2 W M L^2 = 0 and the gate fails:
consistent with section 3.

Float run (evidence only, not proof; `scipy` DOP853, rtol and atol 1e-12, 20 periods, initial data
as in the sources table, run in the scratchpad, not stored in the repo):

| Quantity | Value |
| --- | --- |
| minimum gap | 0.6905 |
| maximum gap | 2.0000 |
| true nearest-pair changes in 20 periods | 120 (6 per period) |
| hysteresis changes, h = 1.002, 1.5 and 2.0 | 120 each |
| least time between two changes seen | 1.0539 |
| proved dwell bound tau at d = 0.6905 | 1.66e-4 (h = 1.002), 0.0414 (h = 1.5), 0.0828 (h = 2) |

The dwell bound holds with a large margin, as it must.

So **no argument that uses only E<0, NOHIT, positive masses and the dwell time can give (A).** Any
proof of F must use the rational data or the gate. The figure-eight has irrational data, and it is
not shown here that a nearby rational start keeps infinitely many changes (that would use the
stability of the orbit, which I did not read and do not use). So F is **open for the 183 levels**,
not refuted for them. What is refuted is the universal reading of (A).

**Corrected statement of (A).** There is a map x -> N_ch(x), computable, with N_ch <= 1, on the 7
fully gated levels and hysteresis h in (1, 1.002]. It is conditional on H1, H2. For the rest, F.

## 5. Case (B): what is proved

Hypothesis: infinitely many hysteresis changes t_1 < t_2 < ... on [0, infinity).

**B1 (proved, section 2).** t_n >= (n-1) tau. Infinitely many changes occupy infinite time, and at
most 1 + T/tau of them lie in [0, T].

**B2 (proved-conditional, `m2-infinite-switches-time`, GATE).** If a gate holds for some body i and
the infinitely many changes are outside-band switches, there are infinitely many disjoint intervals of
length >= (h-1)d/V on which E_jk < -eta W. This needs a gate. It gives nothing on the 183 ungated
levels.

**B3 (proved, arithmetic).** Suppose a loss eps_i is charged at the i-th change with
sum_i eps_i <= s < u_0, and the margin obeys u_i >= u_{i-1} - eps_i. Then u_i >= u_0 - s > 0 for
all i (`one_step_of_a_summable_loss_keeps_the_running_bound`,
`a_summable_loss_below_the_margin_leaves_a_positive_margin`). If instead eps_i >= c > 0, the margin
is used up after u_0/c changes (`a_loss_that_does_not_shrink_uses_up_the_margin`). So
the summable form is the only form that survives infinitely many changes. This repeats section 4
of the carry leaf, as a theorem about sequences.

## 6. Case (B): what is not proved, in exact pieces

Write the pair energy E_P = n_P |q_P'|^2/2 - m_a m_b / g_P, and the margin of the held pair
m_P(t) = E_P(t) - E (so u at a turn is m_P).

**B4 (proved, arithmetic): a jump is bounded, not small.** On a NOHIT orbit -S/d < E_P < S/d for each
pair (kinetic energy of the pair < T < S/d; potential in (0, S/d]). At the i-th change from P to Q
the margin jumps by J_i = E_P(t_i) - E_Q(t_i), and |J_i| < 2S/d
(`a_pair_energy_lies_between_minus_and_plus_S_over_d`,
`the_jump_between_two_pair_energies_is_below_two_S_over_d`). Nothing makes J_i tend to 0, and the
Figure-eight shows the changes recur with the same size: with the same geometry at each change in a
periodic orbit, J_i is periodic and nonzero in general (not computed; the float run does not
record it).

**B5 (open): the loss between changes.** Between t_i and t_{i+1} the margin m_{P_i}(t) drifts by the
tidal power. It is Lipschitz with a constant C_E depending on (S, d, V, masses). So the drift is at
most C_E (t_{i+1} - t_i). This is **not summable**: the sum of the elapsed times is infinite. This
is the confusion named in item (ii) of section 3 of the carry leaf (the dwell time is a lower bound,
not an upper bound). A summable bound needs the drift to decay along the orbit, which is not shown.

**B6 (open, the named gap C2/C3).** The precise statement: there exist eps_i >= 0, with
eps_i >= max(0, J_i) + (drift of m_{P_i} over [t_i, t_{i+1}] on the part where the certificate is
used), with sum eps_i < u_0, where u_0 = m_{P_0}(0) is the margin at the first use. It is a statement
about the orbit, not about (e, eta, t, h, m, E, L). The sorry is
`a_summable_loss_over_the_changes_of_an_ungated_pair`.

**B7 (alternative route, from K3).** If the diameter bound H of the tree holds, the K3 leaf gives a
margin j > 0 at every turn in a smooth stretch with no use of changes. K3 excludes a turn that sits
on a kink of the nearest-pair choice (its join 3). So B reduces on that route to the kinks: turns at a
change time. That is a strictly smaller statement:

> **K4-kink.** Under H, at a time t_i where the held pair changes, the function R of the new pair
> has no local maximum of R, or if it does, u >= j there.

I did not prove it. It is not needed if the changes are finite (case A).

## 7. Corrected statement of K4

**(A) (closes M2.FINITE_CHANGES where it holds).** For hysteresis h in (1, 1.002] and every start of
the 7 fully gated levels (314, 341, 376, 1102, 1544, 1947, 1987), the true nearest pair is
constant for all t, and the hysteresis pair changes only at t = 0. N_ch <= 1. Conditional on H1, H2.
It is false that a computable finite N_ch exists from E<0, NOHIT and masses alone (figure-eight,
H5). For the other 188 levels the statement F is open.

**(B) (conditional upgrade).** Let the changes be infinite. Then t_n >= (n-1) tau (proved). The
margin survives all changes iff a loss sequence as in B6 exists with sum below u_0. B1, B3, B4 are
proved. B5 and B6 are open. On a level with the gate for some body, B2 gives the time of the
bound intervals; it needs the gate.

## 8. Checks

~~~sh
uv run chemlean three_bodies/leaves/r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.chem.py
uv run chemlean --sorries three_bodies/leaves/r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.chem.py
~~~

Result: 11 theorems, 8 resting on assumptions, 3 on sorry. The sorries are
`the_gate_itself_is_note_107` (H1), `a_summable_loss_over_the_changes_of_an_ungated_pair` (B6),
`finite_changes_on_a_ungated_level_with_rational_start` (F). Full tests and ruff were not run, by
instruction. The only float run is the figure-eight table of section 4.
