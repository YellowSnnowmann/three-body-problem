# b4-m2-transfers-m2-bounded-or-oscillatory-verdict: the M2 parent trichotomy

Group `m2-transfers`, residual id **m2-transfers-r1** (the M2 node). Serves node M2 of
[`LEAF_B.md`](../../LEAF_B.md) in its **parent-trichotomy form**. Kind: new math (a verdict, up to
named hand joins). Program:
[b4-m2-transfers-m2-bounded-or-oscillatory-verdict.totum.py](b4-m2-transfers-m2-bounded-or-oscillatory-verdict.totum.py).

**Status: proved-conditional. `strict_closed = false`.** The verdict is a theorem given the per-turn
turn-sandwich (a named `sorry` resting on two calculus lemmas) and the Jacobi split (a hand join). It
does **not** decide any single orbit: no rational start is shown to be in the bounded changing-pair
branch or in kind O. That open decision is the same one B4 and B5 name (Q_II / `sup R_n`).

## 0. The claim, and how it splits

The task asks: for every exact start covered by M2, one of three **exhaustive** outcomes.

> **(F) Eventually fixed.** The nearest pair changes only finitely often. Past the last change the
> orbit is a same-pair orbit, so the M2 transfer problem is empty and the orbit is handed to M1 (the
> fixed-pair result, including the polar band H).
>
> **(B) Bounded changing pair.** The nearest pair changes infinitely often, and the turn radii have a
> finite ceiling `Sigma = sup_n R_n < infinity`. Then **one common margin** `u* = c_lo B_min / Sigma > 0`
> holds at every turn, across every change, with no carried quantity and no sum of per-change losses.
> This is a success of M2: the orbit is in node B.
>
> **(O) Kind O.** The turn radii are unbounded (`Sigma = infinity`). Then no positive common margin
> exists (`inf_n u_n = 0`), and the parent fate question is routed to node O, with a validated infinite
> itinerary, rather than to B.

The three are separated by two yes/no tests, applied in order: *(i)* is `Sigma < infinity`? *(ii)* if
so, does the pair change finitely often? The split is exhaustive and mutually exclusive (section 1).
The bounded-diameter branch is **refuted** for kind-O orbits, correctly: an O certificate is a decision
of the original fate question (node O), not a failure of the method.

The lemma is attacked as stated. It does not assume all orbits are bounded and it does not treat kind O
as an unfinished boundedness proof.

## 1. Setting, notation, and the exhaustiveness of the split

`G = 1`, masses `m_1, m_2, m_3 > 0`, energy `E = -W < 0`, a fixed hit distance `d`, and the section
`S = max(S1, 6 b0, 2 b0/delta)` of B4 / `b4-m2-transfers-section-and-kink-repair`, with
`b0 = Sigma_2/W` (write `Sigma_2 = m_1 m_2 + m_1 m_3 + m_2 m_3`) and `delta` the mass ratio. An M2
start has: no hit at `d` (every gap `>= d` for all time), and no final departure (NFD,
`liminf diam < infinity`). These make the motion global and analytic.

For a pair `{i,j}` with third body `k`: `Mu = m_i + m_j`, `q = x_j - x_i`, `r = |q|`,
`Q = x_k - (m_i x_i + m_j x_j)/Mu`, `R_k = |Q|`, `c_k = m_k Mu`, and the **margin**
`u = E_pair(i,j) - E` (the Kepler energy of the pair minus the total energy). Write
`B_k = c_k = m_k (M - m_k)` (`M = m_1+m_2+m_3`), `B_min = min_k B_k`, `B_max = max_k B_k`.

**Turn.** `Rmax(t) = max_k R_k(t)`. A **turn** is a time `t_n` with `Rmax(t_n) > S` that is a local
maximum of `Rmax`; `R_n = Rmax(t_n)`, `u_n` the margin of the far body at `t_n`. Beyond `S` the
nearest pair is strict and locally constant (`b4-m2-transfers-section-and-kink-repair`, Lemma 4.3 and
5.1), so at a turn the far body `k_n` and its pair `P_n` are well defined. Let `fch = 1` if the
sequence `P_n` changes only finitely often, and `bdd = 1` if `Sigma := sup_n R_n < infinity`.

**Proposition 1.1 (exhaustive, exclusive).** The three outcomes, encoded as
`isO = 1 - bdd`, `isF = bdd * fch`, `isB = bdd * (1 - fch)`, satisfy `isO + isF + isB = 1` and every
pairwise product is `0`. So for every orbit exactly one of (F), (B), (O) holds.

*Proof.* `fch, bdd in {0,1}`. Then `isO + isF + isB = (1-bdd) + bdd*fch + bdd*(1-fch) = 1 - bdd +
bdd = 1`, an exact polynomial identity; and each product is `0` because a factor is `0` (e.g.
`isO*isF = (1-bdd)*bdd*fch = 0` since `bdd^2 = bdd`). Program: `V7_the_verdict_cells_are_exhaustive_and_exclusive`.
QED

The four cells `(fch, bdd)` map to: `(1,1) -> (F)`; `(0,1) -> (B)`; `(1,0),(0,0) -> (O)`. A
frozen-pair orbit with unbounded returns is therefore cell `(1,0)`, i.e. outcome **(O)**, not (F):
"eventually fixed" in (F) carries the conclusion of boundedness, which is the content of the fixed-pair
result (section 5).

## 2. The per-turn inputs (J-sand, J-jac, J-hyp)

Everything below is the algebra of one turn. The inputs are three, none new here.

* **The turn sandwich (J-sand).** At every turn beyond `S`,
  `c_lo B_k <= u_n R_n <= c_hi B_k`, with `c_lo = 275/686`, `c_hi = 345/343`. From
  [`b4-m2-transfers-uniform-turn-sandwich`](b4-m2-transfers-uniform-turn-sandwich.md) (E1, E2, section 5),
  which rests on two named calculus `sorry`s (the Taylor second-order remainder `C1` and the mean-value
  inequality `C2`) and the turn hypotheses `R >= 8 r`, `R >= 2 h^2/(G M)`.
* **The pinch (equivalent form).** At every turn with `R >= 6 b0`, `u >= (2/21) c_k / R >=
  (2/21) c_min / R`. From B4 section 5 / `b4-m2-transfers-section-and-kink-repair` (`the_margin_at_a_far_turn_is_positive`).
  Program: `V3_the_two_over_twenty_one_pinch` checks `c/(R+b) - cR/(2(R-b)^2) >= (2/21)c/R > 0` for
  `R >= 6 b`.
* **The Jacobi split (J-jac).** `u = E_pair - E`, and at a turn `R R'' = |Q'|^2 + Q.Q''`. Hand
  calculus (B4 J1, J2); used through the sandwich.

The constants are ordered `0 < 2/21 < 275/686 < 1 < 345/343` (program
`V1_the_sandwich_constants_are_ordered`), and `B_k = G m_k (M - m_k) > 0` for every far body, so
`B_min > 0` (program `V2_the_far_body_constants_are_positive`).

## 3. Outcome (B): one common margin and the explicit radius ceiling

Fix an orbit with `bdd = 1`: `Sigma = sup_n R_n < infinity`.

**Theorem 3.1 (one common margin).** At every turn `n`, `u_n >= u* := c_lo B_min / Sigma > 0`. The
constant `u*` depends only on the masses and on `Sigma`; it does not depend on the far body `k_n`, on
the pair `P_n`, on how many times the pair changed, or on the times of the changes.

*Proof.* At turn `n`, `c_lo B_k <= u_n R_n` (J-sand) and `B_k >= B_min`, so `u_n R_n >= c_lo B_min`.
Also `R_n <= Sigma` and `u_n >= 0`, so `u_n Sigma >= u_n R_n >= c_lo B_min`, i.e. `u_n >= c_lo B_min /
Sigma`. `c_lo > 0`, `B_min > 0`, `Sigma > 0` give `u* > 0`. Program:
`V4_a_turn_radius_ceiling_gives_one_common_margin`. QED

**The orbit-level compact-stretch carry.** Between turn `n` and turn `n+1` the nearest pair may change;
the change happens inside the compact stretch `Rmax <= S` or just above it. What carries is **not a
quantity**: at turn `n+1` the margin `u_{n+1} = E_{P_{n+1}}(t_{n+1}) - E` is recomputed from the turn
state, and Theorem 3.1 applies at `n+1` with the same `u*`, because `R_{n+1} <= Sigma`. So the lower
bound is regenerated at every turn and is uniform over every stretch:

    for every n:  u_n >= u* = c_lo B_min / Sigma,   whatever P_n is and however often P changed.  (C)

This is the sense in which M2 needs **no summation and no finiteness of the changes**: the radius
certificate `Sigma` alone decides the margin. The additive form `e - N c` and the per-switch loss
`c(masses, E, L, d, gate)` of `r2-g3-s2-finite-segment-switch-budget` are **not** used — they are
refuted in the data reading by `b4-m2-transfers-exact-compact-switch-carry` (A2, exact state) and are
retired as inputs to the margin by B5 (section 6).

**Theorem 3.2 (explicit radius ceiling).** Conversely, a common margin `u_n >= u* > 0` at every turn
bounds every turn radius: `R_n <= c_hi B_max / u*`.

*Proof.* At turn `n`, `u_n R_n <= c_hi B_k <= c_hi B_max` (J-sand), and `u_n >= u* > 0`, so
`u* R_n <= u_n R_n <= c_hi B_max`, i.e. `R_n <= c_hi B_max / u*`. Program:
`V5_a_common_margin_gives_a_turn_radius_ceiling`. QED

So for an orbit, "one common margin" and "bounded turn radii" are **the same statement**, with the
interconversion `Sigma <-> u*` of Theorems 3.1 and 3.2. This is B4's equivalence `MG <=> BR` with the
turn-sandwich constants; it is the M2 reading of "R and M together are equivalent to bounded diameter"
(`LEAF_B.md`). It is a re-labelling of the bounded half of the trichotomy, not a smaller problem: to
know `u*` one must already know `Sigma`.

## 4. Outcome (O): unbounded radii, and the routing to node O

Fix an orbit with `bdd = 0`: `Sigma = infinity`, so the turns have `R_n -> infinity` along a
subsequence.

**Theorem 4.1 (no positive common margin).** If `R_n >= N` at a turn then `u_n <= c_hi B_max / N`.
Along a subsequence with `R_{n_j} -> infinity`, `u_{n_j} <= c_hi B_max / R_{n_j} -> 0`; and every turn
has `u_n > 0` (the pinch), so `inf_n u_n = 0`. No `e > 0` is a common margin.

*Proof.* `u_n R_n <= c_hi B_max` (J-sand) and `R_n >= N > 0` give `u_n N <= c_hi B_max`. Taking
`N = R_{n_j}` and `j -> infinity` gives the limit. Positivity of `u_n` is B4 (2) /
`b4-m2-transfers-section-and-kink-repair` (`the_margin_at_a_far_turn_is_positive`). Program:
`V6_an_unbounded_turn_radius_forces_a_vanishing_margin`. QED

**The pinch both ways.** In kind O the margins obey `104 B_min/441 <= u_n R_n <= B_max` (B5 Corollary
5.1; `b4-m2-transfers-section-and-kink-repair`). So `u_n` is of exact order `1/R_n` from both sides:
**no inequality on `u` alone** can distinguish `Sigma < infinity` from `Sigma = infinity`. This is why
the verdict must be stated as a trichotomy on the radii, and why kind O is not a "missing bound" but a
genuine third branch.

**Routing (interface, not proved here).** An orbit in outcome (O) is decided by node O: it needs a
**validated infinite itinerary** (O1: every chosen excursion returns safely, the intervening times tend
to infinity) with **unbounded peaks** (O2: for every bound some return peak exceeds it). M2 only routes
to this certificate; building it is O1-O3. This is the named `sorry`
`S_O_the_oscillatory_itinerary_certificate`. The route matches the task's retrofit: "unbounded turn
radii, so no common margin exists and the parent is routed to O rather than B."

## 5. Outcome (F): the pair is eventually fixed, and the hand-off to M1

Fix an orbit with `fch = 1`: the pair `P_n` changes only finitely often. Let `N_ch < infinity` be the
index of the last change; for all `n > N_ch`, `P_n = P_*` is a fixed pair `{i,j}` with a fixed far body
`k`.

**Proposition 5.1 (M2 is empty on the tail).** For `n > N_ch` the M2 obligation (carry a margin across
a change, or rule the changes out) is **vacuous**: there are no further changes. The margin question on
the tail is exactly the **M1** question for the fixed pair `P_*`.

*Proof.* By definition of `N_ch`. The state is a same-pair orbit of the three-body problem beyond `S`;
that is the input of M1 (`LEAF_B.md`, M1 row; `m2-frozen-reduces-to-M1`). QED

What M1 supplies, as an interface (not proved here; the fixed-pair result is its own open obligation,
and inside H the polar band is owned by the H fleet):

* **M1 (fixed pair, bounded).** A common margin for the same pair `{i,j}` on consecutive trips, i.e.
  `sup_n R_n < infinity` for the fixed pair. When this holds, Theorem 3.1 gives the same `u*` (with
  `B_k = B_{k*}` fixed), so outcome (F) is consistent with (B) restricted to one pair.
* **M1 (fixed pair, unbounded).** If the fixed pair has unbounded returns, the orbit is in cell
  `(fch=1, bdd=0)`, i.e. outcome **(O)** by Proposition 1.1. The fixed-pair unbounded case and the
  changing-pair unbounded case are the **same** node-O problem.

The escaping Case-II start of `m2-frozen-reduces-to-M1` section 5 (an exact rational start with
`d > G0`, `2 W d <= m_i m_j`, where the far body leaves at positive speed) is **not** an orbit covered
by M2 here: it has a final departure, so NFD fails. It is decided by F2 (positive speed) or P (zero
speed), outside M2. This is the "frozen Case-II exchange as a distinct deep subproblem" of the strategy:
M2 with NFD is silent on it, and the escaping orbits go to F2/P.

## 6. The verdict, collected

**Theorem 6.1 (M2 verdict).** For every exact start covered by M2 (no hit at `d`, `E < 0`, NFD, pair
changes allowed, no gate assumed), exactly one of (F), (B), (O) holds, and:

1. **(F)** `fch = 1`, `bdd = 1`: the pair is eventually fixed and bounded; M2 hands off to M1; if M1
   holds, Theorem 3.1 gives `u* = c_lo B_min / Sigma`.
2. **(B)** `fch = 0`, `bdd = 1`: the pair changes infinitely often with `Sigma < infinity`; the single
   margin `u* = c_lo B_min / Sigma` holds at every turn across every change, with no summation and no
   finiteness of the changes (equation C).
3. **(O)** `bdd = 0`: the turn radii are unbounded, `inf_n u_n = 0`, and the orbit is routed to node O
   for a validated infinite itinerary with unbounded peaks.

*Proof.* Proposition 1.1 (exhaustive, exclusive). Cases 1 and 2 are `bdd = 1` split by `fch`
(Theorem 3.1 for the margin in both). Case 3 is `bdd = 0` (Theorem 4.1). QED

The gate, the switch (`Sw`), and the 183 ungated levels are **not on the path**: the verdict uses only
the turn state and the orbit-global ceiling `Sigma`. This agrees with B4 ("the gate is not needed") and
B5 ("the margin core is one dichotomy"). The two open items B5 names beyond NB — `ID` (the pair at the
next launch) and whether the S1 drift leaves can use the turn margin `u*` — are **not** part of the
verdict; the verdict is silent on `ID` and does not supply a launch margin to S1.

## 7. What is proved, what is open, and the honest status

**Shown (program, exact arithmetic, no float):** the constants (V1, V2); the (2/21) pinch (V3); the
bounded-branch common margin `u* = c_lo B_min / Sigma` and its label- and history-freeness (V4); the
converse radius ceiling (V5); the unbounded-branch vanishing margin (V6); the 0/1 exhaustiveness and
exclusivity of the three outcomes (V7). Proposition 1.1 and Theorem 3.1-4.1/6.1 are those checks plus
the two-sided pinch.

**Hand joins (no program checks them):**

* **J-sand.** The per-turn sandwich `c_lo B_k <= u_n R_n <= c_hi B_k` at every turn beyond `S`,
  quoted from `b4-m2-transfers-uniform-turn-sandwich` (E1, E2), itself resting on the two calculus
  `sorry`s and the turn hypotheses. Named `sorry` `S_turn_the_per_turn_sandwich`.
* **J-jac.** The Jacobi split `u = E_pair - E` and the turn radial identity `R R'' = |Q'|^2 + Q.Q''`.
  Named `sorry` `S_jac_the_jacobi_split_and_turn_identity`.
* **J-hyp.** `R >= 8 r` and `R >= 2 h^2/(G M)` at every turn beyond `S1` (from `fact_what_is_left`),
  read through the sandwich leaf.
* **J-turn.** A turn is an apocentre of the far body; a local maximum of `Rmax` above `S` is a smooth
  apocentre of one pair (`b4-m2-transfers-section-and-kink-repair`, Lemma 5.3).
* **J-label.** A change of the nearest pair happens between turns; the turn sandwich does not see it
  (B4 section 3).
* **J-seq.** The step from the pointwise sandwich to `sup`, `inf`, `liminf`, `limsup` over the turn
  sequence, including the empty and finite ones (`b4-m2-transfers-uniform-turn-sandwich` section 6).
* **J-exists.** That a turn occurs when the orbit recedes and returns. This is node R / M0. If no turn
  occurs the orbit has a compact tail; that is the S2 obligation `NB(d, S1)`.
  Named `sorry` `S_turn_exists_turns_occur_or_the_tail_is_compact`.
* **J-O.** The O itinerary certificate (nodes O1, O2). Named `sorry`
  `S_O_the_oscillatory_itinerary_certificate`.
* **J-M1.** The fixed-pair (M1) result, including the polar band H. Named `sorry`
  `S_M1_the_fixed_pair_result`; the H dependency is left to the H fleet, as instructed.

**Open (the verdict does not decide any orbit).** Whether a given exact rational start is in (B) or
(O) is exactly `sup_n R_n < infinity`, i.e. `Q_II` / the bounded half of the trichotomy — B4 "does not
prove (B); kind O is not shown empty", B5 "the margin core is not smaller". No rational start is
shown in (B) here. The instruction to "derive the orbit-level compact-stretch carry and the explicit
radius ceiling from Sigma" is discharged by Theorem 3.1 and equation (C), conditional on any orbit
already known to have `Sigma < infinity`.

**`strict_closed = false`.** There is no second-agent sound check; there are five named `sorry`s and
nine hand joins above; and the verdict is a conditional statement (its inputs are the sandwich and the
M1/O/R interfaces). This is conditional progress, not closure.

## 8. Sources, and whether they were read

| Source | Status |
| --- | --- |
| [`LEAF_B.md`](../../LEAF_B.md) (M2 row, B/M nodes) | **read** |
| [`CONTINUE.md`](../../CONTINUE.md), [`README.md`](README.md), [`ROUND2.md`](ROUND2.md) | **read** |
| [`CORE-c5-s2tail.md`](CORE-c5-s2tail.md) | **read in full**. Names `spin_floor_for_all_time`, `is_kind_O_empty_in_case_II`, and that the margin core is one dichotomy. |
| [`m2-band-transfer.md`](m2-band-transfer.md) | **read in full**. (X), the state refutation, margin-floor-equals-radius-ceiling. |
| [`m2-frozen-reduces-to-M1.md`](m2-frozen-reduces-to-M1.md) | **read in full**. Case I/II, the escaping Case-II start, M2 vacuous at section `max(S1,3b)`. |
| [`c5-s2tail-B4-trichotomy-with-pair-changes.md`](c5-s2tail-B4-trichotomy-with-pair-changes.md) | **read in full**. Lemma B4 and Prop. B4'; the two branches; `S = max(S1, 6 b0, 2 b0/delta)`. |
| [`c5-s2tail-B5-what-is-left-of-the-margin-core.md`](c5-s2tail-B5-what-is-left-of-the-margin-core.md) | **read in full**. The equivalence `MG <=> BR <=> bounded diameter`; Corollary 5.1 pinch; open `ID`, `NB`. |
| [`b4-m2-transfers-uniform-turn-sandwich.md`](b4-m2-transfers-uniform-turn-sandwich.md) | **read in full**. E1, E2; the two calculus `sorry`s; the sequence step. |
| [`b4-m2-transfers-section-and-kink-repair.md`](b4-m2-transfers-section-and-kink-repair.md) | **read in full**. Section `S`, far-set lemmas, the (2/21) pinch. |
| [`b4-m2-transfers-exact-compact-switch-carry.md`](b4-m2-transfers-exact-compact-switch-carry.md) | **read in full**. The refuted data-`c`; the signed carry; routing. |
| `b4-m2-transfers-orbit-level-carry.totum.py` | **read in full**. T1-T7; sorries S1-S4. |
| [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md), group 7 | **read**. Fixes residual id r1 = "M2 node". |
| `notes/107-b-handover-gate.md` | **quoted only** (through the leaves above). The verdict does **not** use the gate; nothing rests on it. |
| `notes/183`, `notes/184` (subtree H) | **not read, not touched**. |
| GMPS (arXiv 2207.14351), Zhao, Fejoz, Herman | **not read, not used**. Nothing here rests on them. |

No outside paper is used. No float is used in any claim; the program is exact rational arithmetic.

## 9. Residual id and checks

* **m2-transfers-r1** ("M2 node"): covered — the M2 obligation is stated and proved as the exhaustive
  trichotomy (F)/(B)/(O), with the bounded branch's common margin and radius ceiling and the O branch's
  routing and vanishing margin.

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run totum three_bodies/leaves/b4-m2-transfers-m2-bounded-or-oscillatory-verdict.totum.py
uv run totum --sorries three_bodies/leaves/b4-m2-transfers-m2-bounded-or-oscillatory-verdict.totum.py
```

Both report:

    three_bodies/leaves/b4-m2-transfers-m2-bounded-or-oscillatory-verdict.totum.py: not finished
    (12 theorems; resting 5 on sorry, 6 on assumptions)

The five `sorry`s are `S_turn_the_per_turn_sandwich`, `S_jac_the_jacobi_split_and_turn_identity`,
`S_turn_exists_turns_occur_or_the_tail_is_compact`, `S_O_the_oscillatory_itinerary_certificate`,
`S_M1_the_fixed_pair_result`. No false claim is reported. Full checks (ruff, pytest, `--sorries` on
`general_theorem.totum.py`) were not run: no file there changed.
