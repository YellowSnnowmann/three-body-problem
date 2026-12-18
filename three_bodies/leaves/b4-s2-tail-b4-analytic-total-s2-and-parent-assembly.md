# b4-s2-tail-b4: the total S2 decision procedure and its parent assembly

Lemma `b4-s2-tail-b4-analytic-total-s2-and-parent-assembly` (group s2-tail, integration).
Program: `b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.totum.py`.

**Status: reduced.** The routing of S2 into four outputs is written down and proved exhaustive and
exclusive (section 3), including the corner cases L0 = 0, singular levels, ties and escapes
(section 4). Each output is then reduced to a named premise (section 5), and the implication into
`what_is_left_is_open` is stated with the full premise list (section 6). The reduction does **not**
close S2: the residual is `NB(d, S1)` for rational non-homographic starts, the pair identity `ID`,
and the kind-O question `Q_II`, all open. This leaf discharges no external premise and does not
touch H. It is an integration step, not a closure.

Residual IDs covered: **s2-tail-r1** (parent D), **s2-tail-r2** (the S2 node output (a)/(b)),
**s2-tail-r60** (the D cross-node assembly).

## What is shown, and what is not

| Piece | Status |
| --- | --- |
| The four routing outputs are exhaustive and exclusive (Prop 1) | proved by hand (a tautology on three sign pairs) |
| The turn sup `sup R_n` and `sup_t Rmax` are bounded together (Prop 2) | proved by hand; arithmetic in the program |
| `sup R_n < infinity` iff a common turn margin exists (Prop 2) | proved by hand; arithmetic in the program |
| A reflection flips spin, so mirror/collinear fibres carry no L0 != 0 state (Prop 3) | proved by hand; arithmetic in the program |
| The kind-O pinch constants `104/441`, `2/21` hold without a gate (Prop 2) | proved by hand; arithmetic in the program |
| The exact (19, 38, 230) class-K certificate numbers | checked exactly in the program (C4 section 4) |
| The (1, 2, 3) no-rational-Euler check | checked exactly in the program (C4 Corollary 3) |
| The Case II datum of A2 is in the window | checked exactly in the program (A2 section 3) |
| HIT decidable by the finite engine | conditional on a7 (validated enclosure convergence), a1-a7, t1 |
| S2(a) launch admission | conditional on B3 Theorem F, joins J1-J9 |
| S2(b) certificate existence | **open**: `NB(d, S1)`; class-K (under C3\*), analytic (Q-torus/Q-wall), or homographic exact |
| EXT kind-O / kind-P certificate | **open**: `Q_II`, the pivot P, and nodes O, P |

## Sources and joins made by reading

| Source | Status |
| --- | --- |
| `CORE-c5-s2tail.md` (whole) | read |
| `c5-s2tail-A2` (Q_II over the reals), `-A1` (GMPS window), `-A3`, `-A4`, `-A5` | A2 read in full; A1, A3, A4, A5 read at status and summary. GMPS 2207.14351 read in outline by A1, not by me |
| `c5-s2tail-B1` to `-B5` | B3 and B5 read in full; B1, B2, B4 read at status, joins and the cited sections |
| `c5-s2tail-C1` to `-C5` | C4 and C5 read in full; C1, C2, C3 read at status, joins and the cited sections |
| `s2-tail-sufficient-invariant.md` | read in full. Q-robust (Thm 2), Q-torus, Q-wall |
| `s2-switch-gate-all-levels.md`, `m2-frozen-reduces-to-M1.md` | read in full |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md`, `B-NONH-AUDIT.md` | read |
| `general_theorem.totum.py` (`what_is_left_is_open`, lines 321-332) | read |
| `c5-s2tail-A2`'s GMPS A1; `c2-m1-a6` (GMPS sections 5, 7, 9-12) | **unread.** Nothing here rests on them |
| Herman ICM 1998; Meyer; Fejoz; Zhao; Moeckel; Pila-Wilkie; Bochnak-Coste-Roy | **quoted only**, through the leaves named. No source here was read beyond the repo |

Joins no program checks. Each is a `sorry` in the program unless it is a named external premise.

* **J-route.** The three sign pairs of (section 3) are a tautology; no analysis.
* **J-B3.** B3 Theorem F (launch admission reduces to the gap floor on one bounded window). Joins
  J1-J9 of B3: B1, B2, the pair calculus, the tidal bound, the speed bound, the S1 admission test,
  the hand phase walk J7, the Jacobi energy split, and collinear invariance. B3 is conditional.
* **J-B5.** B4 Lemma and B5 Theorem 4.1, Corollary 5.1 (the turn dichotomy and the pinch).
* **J-C4.** C4 Theorems 1 and 2 and Corollary 3, under C3\* and joins J1-J7.
* **J-trichotomy.** `fact_what_is_left.what_goes_on_for_ever_is_one_of_three_kinds` (no `sorry`).
* **J-finite.** The finite engine: a1-a7 (membership), t1 (sign verifier), a7 (validated enclosure
  convergence). Textbook steps held as named sorries there.
* **J-F2.** (2026-12-18) The step `the_hit_or_positive_speed_escape_is_found` is node F2's claim
  (under a hit, or a positive-speed escape, the search ends with that answer) plus a7's
  convergence, which its text names. It calls what states them: node F2's two leaves, as
  `node_f2` of `tree/node_d.totum.py` joins them (`the_motion_goes_on_for_ever_under_a_positive_floor`
  of `b4-f-foundations-three-kinds-and-search-joins`; `the_floor_arithmetic_of_the_restart_model`
  and `the_executed_search_is_the_checked_formula` of `f2-model-to-code`, whose one sorry is the
  model-to-code reading and first-event reachability), and `validated_enclosure_converges` of
  `a7-section-propagation` (VT's J1-J3). This relies on node F2's own join (its leaves are the
  tests that `any_start` runs). No `use` cycle: none of these programs loads this one.
* **J-A.** (2026-12-18) The step `the_field_sign_and_membership_are_decidable` (a1-a7, t1: the field
  sign of E, the exact roots and rational/radical membership are decidable in finitely many exact
  operations) calls what states it: node A's components as node_b's A leaves call them (a1's
  `sqrt_independence`; a2's `a_nonzero_sum_halts_and_zero_returns_zero`; a3's three theorems; a4's
  `the_decision_is_correct_for_every_tower`; a5's `the_critical_speed_is_not_in_the_table`; a6's
  `tarski_seidenberg`) and t1's `sqrt_independence_for_zero_test`. a7's part, the finite engine,
  is J-F2's; a7's crossing enclosure and boundary equality are not part of this step. This relies on node A's own join (the components are the membership test) and on
  the joins those leaves list. No `use` cycle: none of them loads this program.

## 1. Setting and the interface

`G = 1`, exact rational masses `m_1, m_2, m_3 > 0`, exact rational start `(q, v)`, energy
`E = E_0 <= 0`, angular momentum `L_0`, centre of mass at rest. Fixed rational hit distance `d > 0`
and section `S_1`. With `P = sum_{a<b} m_a m_b`, `e = -E_0 > 0`, `b_0 = P/e`, `delta = min_{a,b}
m_a/(m_a + m_b)`, put

    S = max(S_1, 6 b_0, 2 b_0/delta, 8 P/e).

A **hit** is a time with some gap `< d`. A **launch** is an outward crossing of `R = S`
(`R = S`, `R' >= 0` for the far body of the unique nearest pair). `M = M_{E_0, L_0}` is the fibre;
`R(d, S_1)` is the set of points of `M` whose forward orbit keeps every gap `>= d` and
`diam <= S_1`. `Rmax(t) = max_k R_k(t)` is the largest Jacobi distance; a **turn** is a local
maximum of `Rmax` above `S` (B4 section 1). `Rbar = sup_t Rmax`, `Rlow = liminf_t Rmax`.

**S2's input** `y`: an admitted inward crossing (`R = S`, `R' <= 0`, gaps `>= d` at `y`) or the
initial compact state at `t = 0`. **S2's output** is one finite exact-rational certificate of:

* **HIT** - some gap `< d` at a certified finite time;
* **S2(a)** - every gap stays `>= d` up to the next launch, and the launch state is admitted at `S`;
* **S2(b)** - there is no later launch, and `NB(d, S_1)`: every gap `>= d` and `R <= S_1` for all
  `t >= t_0`;
* **EXT** - a certified external branch: kind O (`Rbar = infinity`, `Rlow < infinity`) or kind P
  (`Rlow = infinity`, a final departure).

`EXT` is not a new obligation of S2: it is the hand-off certificate that the orbit belongs to node
O or node P, and it is those nodes that must then decide the orbit.

## 2. The total S2 procedure

DECIDE_S2(y), running three searches dovetailed by code length and running time (T2):

1. **Engine (hit).** Integrate the compact segment in validated exact-rational enclosures (a7),
   asking after each step for a gap `< d`. If one appears, return **HIT** with the witness
   (time, gap). [F2, a7.]
2. **Engine (launch).** Dovetail: search for an outward crossing `R = S`. If it is found at time
   `t_L`, evaluate the admission rows of B3 section 4. Every row is DATA, LOCAL, B1 or B2 except
   the floor row, which is the gap floor on the bounded window `[t_0, t_L] union [t_L, t_L + T*]`
   (B3 Theorem F). If the floor holds, return **S2(a)** (admitted at `S`, clearance
   `d_adm = (1 - theta) d`). If the floor fails, a gap `< d` occurred, and step 1 already returns
   **HIT**. [F2, B3.]
3. **Tail certificates.** If neither a hit nor a launch is found within any bound, dovetail:
   * search for an exact-rational **class-K certificate** `(A, T)` (C4 section 1): a closed
     semialgebraic forward-invariant `A` inside `Fl(d, S_1)`. If found, return **S2(b)**. [C4
     Theorem 2: a homographic start has one with `T = 0` and no open input.]
   * search for an **analytic tail certificate**: an analytic invariant set (a torus through an
     exact rational point, or a separating invariant hypersurface) inside `Fl(d, S_1)`, with exact
     rational anchored membership. If found, return **S2(b)**. [`s2-tail-sufficient-invariant`
     Q-torus, Q-wall.]
   * otherwise, run the **trichotomy certificate**: by B4/B5 the orbit is kind B, O or P according
     as `Rbar` is finite, or infinite with `Rlow` finite, or infinite with `Rlow` infinite. If it
     is O or P, return **EXT** (node O, node P), with the pinch `104 B_min/441 <= u_n R_n <= B_max`
     as the certificate. [B4, B5, J-trichotomy.]

Termination: steps 1 and 2 finish in finitely many exact operations (a hit or a first launch is a
finite event; a7's enclosures converge once the step is below the margin). Step 3 is a search for a
certificate; T2 requires only that a certificate, when produced, is checked in finitely many
operations, and that no branch waits for a failed search to terminate.

## 3. Exhaustiveness and exclusiveness (Proposition 1)

**Proposition 1.** For every exact rational `y` with `E_0 <= 0`, exactly one of HIT, S2(a), S2(b),
EXT-O, EXT-P holds.

*Proof.* `Rlow <= Rbar` always, so exactly one of (B) `Rbar < infinity`; (O) `Rbar = infinity` and
`Rlow < infinity`; (P) `Rbar = infinity` and `Rlow = infinity` holds. If a hit occurs, output HIT
(this overrides). If no hit occurs and (B) holds, then `Rmax` is bounded, so the orbit either reaches
a launch (output S2(a)) or never crosses `R = S` outward again (output S2(b)). If no hit occurs and
(O) holds, output EXT-O; if (P), output EXT-P. The five cases are pairwise disjoint: HIT is "some
gap `< d`", the others are "every gap `>= d`"; (B), (O), (P) are disjoint by the sign
pattern of `(Rbar, Rlow)`; S2(a) and S2(b) are disjoint by whether a later launch exists. Hence
exactly one. QED

Exclusiveness at the boundary between (B) and (O) is the point C4 and B5 were built for: with
`sup R_n < infinity` there is a common margin `u* = 104 B_min/(441 sup R_n) > 0` (B5 Theorem 4.1(a));
with `sup R_n = infinity` the pinch `u_n R_n` is two-sided (B5 Corollary 5.1), so no inequality on
`u` alone separates the two — the separation is by the value of `sup R_n`, not by any local margin.
The program checks the constants `104/441` and `2/21` and the pinch.

## 4. The corner cases

**(a) L0 = 0.** For `L_0 = 0` the fibre is `M_{E_0, 0}`. C4 section 7 (read; rests on C1 Theorem 2):
under C3\*, for `L_0 = 0` no start has a class-K certificate — the homographic motions are
homothetic and collide, and the collinear and mirror families fall in. So the class-K search of
step 3 always fails here, and S2(b) for `L_0 = 0` needs a certificate outside class K (analytic),
or the orbit hits or escapes. The routing (Prop 1) is unchanged: `L_0 = 0` only empties the class-K
branch. The program checks the spin flip (Prop 3): a reflection takes `L` to `-L`, so for `L_0 != 0`
the mirror and collinear families miss the fibre; for `L_0 = 0` they are the only homographic
candidates, and they do not stay.

**(b) Singular levels.** If `(E_0, L_0)` is not a regular value, the fibre has a relative
equilibrium (a rotating Lagrange triangle or Euler line). The procedure tests for that first: it is
decidable (finitely many central configurations; an exact rational test, C4 Corollary 3). If the
start is exactly on such a circle, it is homographic and has an exact class-K certificate with
`T = 0` (C4 Theorem 2), so S2(b) is certified with no open input. Otherwise the fibre is regular
and the class-K machinery (J1: a Liouville volume on a regular level) applies. `C2`'s Theorem D
(the fibre has no compact open-and-closed part, by strict subharmonicity of `h + U - c^2/(2I)`)
holds for every `h, c`, singular or not, so the no-fat-certificate step never needs regularity.

**(c) Ties.** Two kinds. (i) The nearest-pair identity at a launch: for `S >= 16 rho_0` the
nearest pair is strict (`B3` section 2, `B5` Lemma 3.1), so no tie; below `16 rho_0` an exact tie
is possible, and the pair identity is the open item `ID` (L4). The procedure routes a tie by a
fixed deterministic rule, but the pair identity must still be certified (Prop 4). (ii) The Case II
boundary `2 W d = m_i m_j`: by the B3 section 4 table this row is FLOOR (paid by Theorem F(A) at
`d_adm`), not LOCAL; the procedure handles it exactly.

**(d) Escapes.** A final departure (kind P) is a limit speed `v_inf`. If `v_inf > 0`, it is F2 (a
positive-speed escape, already a finite test). If `v_inf = 0`, it is node P (parabolic), and the
limit speed is certified by P2 (exact equality; open, c3). The routing sends both to EXT-P; the
positive-speed sub-case is decidable, the zero-speed sub-case is the open c3/P2 obligation.

## 5. Each output reduces to a named premise

**Proposition 2 (the dichotomy and the pinch).** Under `E < 0`, NOHIT(d) and `S >= 8 P/e`, the
turn radii satisfy `R_k <= diam <= R_k + b_0` (so `sup R_n < infinity` iff `sup_t Rmax < infinity`),
and `sup R_n < infinity` iff a common turn margin `u* > 0` exists; in the unbounded case
`u_n R_n` is pinched between `104 B_min/441` and `B_max`. *Proof:* B4 sections 2-6 and B5
Theorem 4.1, Corollary 5.1; the arithmetic is checked in the program. QED

**Proposition 3 (the spin flip).** A reflection takes `L` to `-L`, so a state fixed by a reflection
has `L = 0`. Hence for `L_0 != 0` the collinear and mirror (isosceles) families miss `M`. *Proof:*
one line; checked in the program (`-L != L` for `L > 0`). QED

**Proposition 4 (HIT and S2(a)).** If a hit occurs, the engine finds it in finite time; if a launch
occurs with the floor on the bounded window, the launch is admitted with clearance `d_adm`.
*Proof:* a7 (enclosure convergence) and B3 Theorem F (joins J1-J9). QED (conditional)

**Proposition 5 (S2(b) and EXT).** If S2(b) is returned, `NB(d, S_1)` holds, certified by a
class-K set (under C3\*), an analytic invariant set, or the exact homographic certificate. If EXT is
returned, the orbit is kind O or kind P, certified by the pinch (kind O) or the limit-speed test
(kind P). *Proof:* C4 Theorems 1-2 (class-K, under C3\*), `s2-tail-sufficient-invariant`
(Q-torus/Q-wall), B4/B5 (trichotomy), and nodes O, P. QED (conditional)

## 6. The parent implication into `what_is_left_is_open`

The parent `sorry` asks for a finite calculation deciding, for every exact start with energy `<= 0`,
whether the three stay within a size, or one leaves with no speed to spare, or one swings out for
ever. The checked implication, as it would read when joined into `what_is_left_is_open`, is:

> **Claim.** Assume (I) the external premises below, and (II) the S2 premises proved or reduced in
> this leaf. Then the four-way S2 procedure of section 2, composed with the case split of
> `what_goes_on_for_ever_is_one_of_three_kinds`, is a finite calculation that decides the fate of
> every exact rational start with `E_0 <= 0`.

**Premises consumed (each left explicit; none is discharged here except the S2 routing).**

* **F1, F2, F3** (node F): the exact energy sign and finite tracking; a hit or positive-speed escape
  found; the zero-energy classification and clearance (`f3_clearance_of_parabolic_orbits`, open).
* **A** (admission): exact decidable membership in every family or invariant set (a1-a7, t1).
* **Q** (the negative-energy split B/P/O): `fact_what_is_left.what_goes_on_for_ever_is_one_of_three_kinds`
  (no `sorry`). Read-only interface here.
* **S1** (exterior launch): the launch keeps every gap `>= d` for the excursion (s1-\*, conditional
  on DR uniform in the launch radius). **Interface:** S2(a) supplies the admitted launch state; S1
  supplies the excursion.
* **R** (return): no final outward leg with no return (r-\*, open).
* **M1** (same pair, one margin): the common margin across trips (m1-\*, open; needs H).
* **M2** (pair changes): the margin carried across a change (m2-\*, reduced to Q_II).
* **P** (parabolic): the final zero-speed escape and clearance (p-\*, open, c3/P2).
* **O** (oscillatory): the arbitrarily large returns and peak divergence (o-\*, open).
* **T1, T2, T3**: soundness of each certificate; finite enumeration and validation; coverage of
  every rational input (t-\*, open; T3 is the hard core c4).
* **H** (polar band): the all-time diameter bound through one energy interval (H tree, open,
  separate fleet). **Interface:** S2 uses H only inside M1 for the same-pair re-entry; S2(b) does
  not consume H.

**S2 premises, proved or reduced here.**

* **S2-1** (Prop 1): the routing is exhaustive and exclusive. *Proved.*
* **S2-2** (Prop 4): HIT is decidable. *Conditional on a7.*
* **S2-3** (Prop 4): S2(a) launch admission. *Conditional on B3 Theorem F (J1-J9).*
* **S2-4** (Prop 5): S2(b) certificate existence. *Open.* This is `NB(d, S_1)` for rational
  non-homographic starts, plus C3\* and the pivot P.
* **S2-5** (Prop 5): the EXT classification certificate. *Conditional on B4/B5 and nodes O, P.*

So the implication is checked as a reduction: it consumes all eleven external nodes and the H
interface, and it discharges only S2-1, and S2-2/S2-3/S2-5 conditionally. The single residual S2
premise is S2-4 = `NB(d, S_1)` on the compact tail, which is exactly the spin floor (T) of
`CORE-c5-s2tail.md` and, for Case II, the question `Q_II`. It is left open, named, and not weakened.

## 7. Residuals and open items

* **s2-tail-r1** (parent D): `what_is_left_is_open`. The assembly reduces it to the eleven external
  nodes and S2-4. Not closed.
* **s2-tail-r2** (S2 node output): the routing into (a)/(b) is written and proved exhaustive; the
  content of (b) is `NB(d, S_1)`, open.
* **s2-tail-r60** (D cross-node assembly): the premise list of section 6 is the assembly; the
  cross-node joins (S1 feeds the excursion, M1/M2 feed the trips, P/O feed the departures) are
  stated as interfaces, not discharged.
* **Open, by name:** `NB(d, S_1)` (the compact-tail floor / spin floor T); `Q_II`
  (`is_kind_O_empty_in_case_II`); `ID` (pair identity at the next launch, L4); C3\*; the pivot P;
  the class-K/analytic certificate class beyond C3\*; the S1 drift leaves fed by the turn margin.
* **Conditional, by name:** B3 Theorem F (J1-J9); C4 Theorems 1-2 (C3\*, J1-J7); a7 and a1-a7, t1.

## 8. Checks run

```sh
uv run totum three_bodies/leaves/b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.totum.py
uv run totum --sorries three_bodies/leaves/b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.totum.py
```

Results (before 2026-12-18). The first: "not finished (22 assertions, 15 theorems; resting 10 on sorry, 6 on
assumptions)". The second lists the ten named `sorry`s: `a1_radical_sign_independence_and_t1_sign_verifier`,
`F2_and_a7_finite_engine_convergence`, `f3_clearance_of_parabolic_orbits`,
`B3_theorem_F_launch_admission`, `NB(d,S1)_the_floor_on_the_compact_tail`,
`ID_pair_identity_at_the_next_launch`, `is_kind_O_empty_in_case_II`, `C3_star`, `P_rational_kind_O_pivot`,
and the assembly theorem `the_parent_implication_over_the_stated_premises` that waits on all of
them. The 22 assertions are the exact arithmetic: the Euler quintic identity at four mass vectors,
the apsis roots `1` and `225/226`, the (1, 2, 3) rational-root evaluations (all nonzero), the spin
flip, and the Case II datum of A2. No float enters any check; no float run is used.

Not run (as instructed): full tests, ruff, and `--sorries` on `general_theorem.totum.py`. Nothing was
committed; no other file was edited.

Since 2026-12-18 (J-F2, J-A) `F2_and_a7_finite_engine_convergence` and
`a1_radical_sign_independence_and_t1_sign_verifier` are no sorries of their own: `--sorries` lists
f2-model-to-code's sorry, a7's convergence steps (VT's J1-J3) and the sorries of a1, a3, a4, a5
and a6 at their owners instead, all already open in the tree. Loading node F2's leaf makes the check slow (about 155 s on totum
0.6.0, against 0.3 s): `fact_the_motion_goes_on`, which a tree run loads once anyway.
