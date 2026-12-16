# b4-m2-transfers-orbit-level-carry: the margin carry at the level of one orbit

Serves node M2 of [LEAF_B.md](../../LEAF_B.md), residual ids **m2-transfers-r12** (orbit carry) and
**m2-transfers-r13** (level-uniform psi). Kind: new math (orbit-level reduction). Program:
[b4-m2-transfers-orbit-level-carry.totum.py](b4-m2-transfers-orbit-level-carry.totum.py)
(11 theorems, 4 named `sorry`s, 6 resting on `given` assumptions; `--sorries` lists the four).

**Status: proved-conditional.** The orbit-level reduction is proved, in exact arithmetic, from the
pointwise turn sandwich of
[b4-m2-transfers-uniform-turn-sandwich](b4-m2-transfers-uniform-turn-sandwich.totum.py) (E1, E2). It
rests on that leaf's two named calculus `sorry`s and on the turn hypotheses `R >= 8 r`,
`R >= 2 h^2/(G M)` beyond S1. Two further steps are hand: the signed-exchange identity and the
absence of a summable per-switch loss. The one genuinely open input is the **uniform radius ceiling
over a level** (nodes R and O), named `S4`. No node closes.

Three things are shown.

* **(A) The bounded branch carries.** For one fixed orbit, a single radius ceiling `Sigma` with
  `R_n <= Sigma` at every turn gives the single margin floor `psi_orbit = (275/686) B_min / Sigma > 0`
  at every turn, uniform over compact stretches and independent of switch labels (section 4).
* **(B) The unbounded branch oscillates.** If the turn radii are unbounded, the margins have
  `inf_n u_n = 0`; the correct output is the oscillatory alternative, not a margin (section 5).
* **(C) The level-uniform equivalence, and its quantifier.** A level-uniform `psi(e) > 0` exists iff
  the level has a **uniform** turn-radius ceiling. Per-orbit exclusion of unbounded returns is
  strictly weaker and does not give a level-uniform `psi` (section 6). The construction of `psi`
  reads the radius, not the margin, so it is not circular (section 7).

## Joins made by reading, and sources

Joins that no program checks:

* **J-sand.** At every turn beyond S1: `(275/686) B_k <= u_n R_n <= (345/343) B_k`. This is E1 and E2
  of [b4-m2-transfers-uniform-turn-sandwich](b4-m2-transfers-uniform-turn-sandwich.totum.py). That
  leaf checks the algebra and leaves two named calculus `sorry`s (the Taylor remainder `C1`, the
  mean-value inequality `C2`). Named here as `S3`. Not re-proved.
* **J-hyp.** `R >= 8 r` and `R >= 2 h^2/(G M)` at every turn beyond S1. Quoted from
  `fact_what_is_left` through the sandwich leaf's `J-hyp`. Not re-read.
* **J-turn.** A turn is an apocentre of the far body, `R' = 0`, `R'' <= 0` (`J-def` of the sandwich
  leaf, matching `LEAF_B.md` and ledger K6).
* **J-label.** A change of the nearest pair happens between turns. The turn sandwich is evaluated at
  a turn, so it does not see which pair was inner at the previous turn.
* **J-seq.** The step from the pointwise sandwich to `sup`, `inf`, `liminf`, `limsup` over the turn
  sequence, including the empty and finite sequences (section 8).
* **J-exchange.** `u_{n+1} - u_n = integral of q'.tau over [t_n, t_{n+1}]` (the fundamental theorem
  of calculus plus the Jacobi pair-energy rate). Named `S1`.
* **J-nosum.** The absolute exchange `sum_n |u_{n+1} - u_n|` has no finite bound. Named `S2`.

Sources:

| Source | Status |
| --- | --- |
| [m2-band-transfer.md](m2-band-transfer.md) | read in full (the state identity (X), the state refutation, the C3/C4 reduction) |
| [b4-m2-transfers-uniform-turn-sandwich.totum.py](b4-m2-transfers-uniform-turn-sandwich.totum.py) | read in full (A1 to G, E1, E2, F1, F2) |
| [b4-m2-transfers-section-and-kink-repair.totum.py](b4-m2-transfers-section-and-kink-repair.totum.py) | read in full (the section S, the far set, the per-pair constants) |
| [m2-turn-margin-formula.md](m2-turn-margin-formula.md) | read in full (the exact formula (F), the sandwich (S), section 4) |
| [m2-frozen-reduces-to-M1.md](m2-frozen-reduces-to-M1.md) | read in full (the pair-energy rate `e' = q'.tau`, section 5) |
| [m2-gate-exact-decision.md](m2-gate-exact-decision.md) | read in full (the gate test, the 183 open starts) |
| [CORE-c2-m1.md](CORE-c2-m1.md) | read in full (the per-start trichotomy, (P) and (N)) |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) | read (node M2, the residual index) |
| [README.md](README.md), [ROUND2.md](ROUND2.md) | read in part (the M2 rows) |
| totum `docs/specs/language.md` | read in full |

Quoted, not read: notes 107, 108, 92, 180, 41, 37; GMPS (arXiv:2207.14351); Herman's theorem. The
sandwich leaf quotes the first two; nothing here rests on any of them beyond what that leaf states.
No outside paper is used. No float is used in any claim.

## 1. The statement, and the setup

Fix `G = 1`, masses `m_1, m_2, m_3 > 0`, `M = m_1 + m_2 + m_3`, and the three far-body constants

    B_k = G m_k (M - m_k),   B_min = min_k B_k,   B_max = max_k B_k.

Each `B_k > 0` (T1), so `B_min > 0`. Fix one exact orbit beyond S1 with NOHIT and the turn
hypotheses J-hyp. Let `t_1 < t_2 < ...` be its turns (J-turn), possibly finitely many or none. At
turn `n` let `k_n` be the far body, `R_n = |Y_{k_n}(t_n)|` the turn radius, and

    u_n = E_pair(t_n) - E

the turn margin (the Kepler energy of the inner pair minus the total energy; `m2-turn-margin-formula`
(F)). The task is to carry a margin from turn to turn across changes of the inner pair.

## 2. The state identity does not become an orbit carry by itself

At a crossing `r_ij = r_ik = p` the two margins differ by (X) of
[m2-band-transfer](m2-band-transfer.md):

    u_ij - u_ik = (m_k - m_j) m_i / p - (T_k - T_j).

This is a statement about **one state**. It cannot be an orbit-level carry, for two reasons.

1. The term `T_k - T_j` is the difference of the two far kinetic energies; nothing in the gate or
   the section bounds it. `m2-band-transfer` section 3 gives an exact state with the gate and
   `r_ij = r_ik` and `u_ik < 0 < u_ij`. So no function of the state alone carries the margin.
2. The crossing is not a turn. At a crossing in the band the pair `jk` is strictly the nearest
   (`m2-band-transfer` fault 1), and the next excursion of the new pair starts later, at an outward
   crossing of S1, after a compact stretch. The margin the next trip needs is `u` at a **turn** of
   that excursion, not at the crossing.

So the orbit-level statement is not "carry (X) forward". It is about the margins at consecutive
turns, and its content is the pointwise sandwich at each turn. The signed exchange between turns is

    u_{n+1} - u_n = integral over [t_n, t_{n+1}] of q'(t) . tau(t) dt,                    (E)

the work of the tide on the inner pair (S1). The exchange has no definite sign, and
`sum_n |u_{n+1} - u_n|` has no finite bound (S2, from `s2-switch-certificate-carry` section 4 and
`m1o-reentry`). So a carry cannot be a sum of per-switch losses. The sandwich avoids the sum: it
pins `u_n R_n` at each turn directly.

## 3. The orbit-level statement

**Pointwise sandwich, independent of the switch label.** At every turn (J-sand),

    (275/686) B_{k_n} <= u_n R_n <= (345/343) B_{k_n}.

Since `B_{k_n}` lies in `[B_min, B_max]`, the label `k_n` enters only through these two numbers, and

    c B_min <= u_n R_n <= C B_max,   c = 275/686,   C = 345/343,                        (P)

at every turn, whatever the sequence of far bodies. This is T2, checked for all values. The two
numbers `c B_min` and `C B_max` are fixed by the masses alone.

## 4. The bounded branch: a radius ceiling gives a margin floor

**Theorem (bounded carry).** If `Sigma := sup_n R_n < infinity`, then at every turn

    u_n = (u_n R_n) / R_n >= c B_min / R_n >= c B_min / Sigma =: psi_orbit > 0.

*Proof.* `u_n R_n >= c B_min` by (P); `R_n <= Sigma`; divide. `[]` Checked (T3): from
`u_n R_n >= c B_min`, `R_n <= Sigma`, `u_n >= 0`, the program shows `u_n Sigma >= c B_min`.

**Uniform over compact stretches.** For any `Sigma0 > 0`, on the set of turns with `R_n <= Sigma0`
the margin is `>= c B_min / Sigma0`. This depends only on `Sigma0` and the masses, not on how many
turns the stretch holds, nor on the switch labels. So a compact stretch of the orbit (a stretch in
which the far body stays within radius `Sigma0`) carries a uniform margin.

**Effective `Sigma`.** `Sigma = sup_n R_n` is finite on this branch and is determined by the orbit.
Producing it for a given start needs the validated enclosure of L1 and L2 (leaves `r2-g4-ledger-L1`,
`L2`, read only as titles in `m2-band-transfer`); that is a finite list of turns for one start, not
this lemma. This lemma produces the floor **from** a given `Sigma`.

## 5. The unbounded branch: the oscillatory alternative

**Theorem (unbounded returns).** If `sup_n R_n = infinity`, then `inf_n u_n = 0`.

*Proof.* Take a subsequence with `R_{n_j} -> infinity`. By (P), `u_{n_j} R_{n_j} <= C B_max`, so
`u_{n_j} <= C B_max / R_{n_j} -> 0`. Hence `inf_n u_n = 0`. `[]` Checked (T6): from
`u_n R_n <= C B_max`, `R_n >= N`, `u_n >= 0`, the program shows `u_n N <= C B_max`.

So on this branch there is no positive margin to carry, and the correct output is the oscillatory
alternative: the margins come arbitrarily close to zero along the turns with large radius. This is
node O (`LEAF_B.md`), and it is what `m2-band-transfer` section 6 calls `(C-orbit, open)`. The
lemma does not claim such orbits exist; it says that **if** the radii are unbounded, the margin
floor fails, and the failure is certified by the radius.

## 6. The level-uniform equivalence, and its quantifier

Fix a level: masses, `E`, `L`, `d`. For `e > 0` let `O_e` be the set of safe orbits of the level
with at least one turn beyond S1 of margin `>= e`. Define two statements.

* **(UB)(e).** There is `Sigma < infinity` with `R_n <= Sigma` for **every** turn of **every** orbit
  in `O_e`. (A uniform turn-radius ceiling.)
* **(UP)(e).** There is `psi > 0` with `u_n >= psi` for **every** turn of **every** orbit in `O_e`.
  (A level-uniform margin floor.)

**Theorem (equivalence).** `(UB)(e) <=> (UP)(e)`.

*Proof.* `(UB) => (UP)`: take `psi = c B_min / Sigma`; section 4 gives `u_n >= psi` at every turn of
every orbit. `(UP) => (UB)`: take `Sigma = C B_max / psi`; section 5's inequality reversed (T4) gives
`R_n <= Sigma` at every turn. Both directions are checked (T3, T4). `[]`

**The quantifier, and the correction (m2-transfers-r13).** The naive reading of "the level has no
unbounded return" is **per orbit**: for every orbit in `O_e`, `sup_n R_n < infinity`. This is
strictly weaker than `(UB)(e)`. Per-orbit boundedness gives, for each orbit, its own
`psi(orbit) = c B_min / Sigma(orbit) > 0`, but the infimum over orbits can be `0`: if the level holds
orbits with `Sigma(orbit) = m` for `m = 1, 2, 3, ...`, then each orbit has bounded returns and no
positive `psi` is uniform over the level. So the correct equivalence is between a level-uniform
`psi` and the **uniform** radius ceiling `(UB)(e)`, not between `psi` and per-orbit boundedness.
Whether a level can hold such a family is open; it is part of nodes R and O. This is the exact
content of residual `m2-transfers-r13`, and it is the same point as `m2-band-transfer` section 4
(C3, C4): a uniform `psi` is the bounded-diameter claim for that level.

## 7. Non-circularity: the floor is built from the radius, not the margin

The construction of section 4 is `psi = c B_min / Sigma`, and it reads **only** `Sigma`, a radius
bound. It does not presuppose a margin floor, so it is not circular in the sense of assuming the
conclusion `(UP)`. What it does assume is the radius ceiling `(UB)`, which is node R's statement (no
last outward leg with no return; equivalently, from `LEAF_B.md`, "R and M together are equivalent to
bounded diameter"). Node R is a different node, proved (if at all) by the return argument, not by
the margin. So the lemma does not close node B; it shows that node B's **M**-part (the margin on all
turns, across pair changes) reduces to its **R**-part (the radius ceiling), with the constants
`c B_min` and `C B_max` of the sandwich. The open input is `S4`, the uniform radius ceiling over a
level. This matches `m2-band-transfer` section 4 and the per-start trichotomy of
[CORE-c2-m1](CORE-c2-m1.md) section 4 (bounded diameter, or node O, or nodes R and P).

## 8. Edge cases: empty, finite, ties, grazing, handover gates

* **Empty turn set.** No turns. `(UP)` and `(UB)` hold vacuously for any `psi`, `Sigma`; the floor is
  `+infinity`. Trivially on the bounded branch.
* **Finite turn set.** `R_n <= max_m R_m =: S < infinity` (each `R_n` is finite on the orbit), so the
  floor `c B_min / S > 0` holds at every turn. Checked for two turns (T7); the general finite case is
  the same maximum taken once, by induction. So a finite itinerary is always on the bounded branch.
* **Ties (`r_ij = r_ik`).** The state identity (X) holds at a tie, but a tie is not a turn (section
  2). The sandwich is evaluated at turns, so ties do not enter it. The carry is turn-to-turn.
* **Grazing (`R'' = 0`).** A grazing turn is still an apocentre (`R' = 0`, `R'' = 0 <= 0`), so both
  halves of the sandwich apply. The upper bound E2 of the sandwich leaf holds at every far time,
  apocentre or not; the lower bound E1 needs the apocentre condition, which grazing satisfies.
* **Handover gate.** The gate of note 107 freezes the order of `r_ij`, `r_ik`; a change of the
  nearest pair happens between turns (J-label). The sandwich at turn `n` does not see the label
  history, so the carry is independent of the gate outcome. On the 12 starts where the gate holds
  (`m2-gate-exact-decision`), and on the 183 where it does not, the same two numbers `c B_min` and
  `C B_max` bound every turn.

## 9. What is hand and what is checked

* **Checked exactly by totum** (linear arithmetic from the pointwise sandwich): T1 the `B_k` are
  positive; T2 the pointwise sandwich is label-independent; T3 the radius ceiling gives the margin
  floor; T4 the margin floor gives the radius ceiling (T3 and T4 are the two halves of the
  equivalence); T5 the constants are ordered `0 < 275/686 < 1 < 345/343`; T6 a large radius forces a
  small margin; T7 the finite turn set.
* **Hand**: the signed-exchange identity (E) (S1); the absence of a summable per-switch loss (S2);
  the reading of sections 5 to 8; the quantifier correction of section 6.
* **Named `sorry`s in the program**: S1 the signed exchange; S2 no summable loss; S3 the pointwise
  turn sandwich (J-sand, quoted); S4 the uniform radius ceiling over a level (nodes R and O).

## Verdict

The orbit-level carry is proved on the bounded branch and refuted-as-a-carry on the unbounded branch,
both from the pointwise turn sandwich, in exact arithmetic. The level-uniform `psi` is equivalent to
a **uniform** radius ceiling, not to per-orbit boundedness; the construction of `psi` reads the
radius, so it is not circular, and the open input is the uniform radius ceiling (nodes R and O). No
node closes. The state identity (X) is a state statement and does not carry; the carry is the
sandwich at turns, with constants `c B_min = (275/686) B_min` and `C B_max = (345/343) B_max`.
