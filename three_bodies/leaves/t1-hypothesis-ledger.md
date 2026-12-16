# T1: the hypothesis ledger

Serves node T1 of `LEAF_B.md`. Kind: reduction. Program:
`t1-hypothesis-ledger.totum.py` (16 theorems, 2 resting on sorry, 3 on
`given` assumptions inside every-case proofs).

## Status

**reduced**, more sharply than the first attempt. Three new results:

1. **Lemma U is proved, and it was never open.** In this repo NOHIT is
   itself the floor: `NOHIT(x, d)` says every gap is at least d at every
   t >= 0. So the infimum of the gaps is at least d > 0. The first attempt
   read "no hit" as "no collision". Under the task's domain, every floor
   row is DOM.
2. **The task's soundness statement S(V) is too weak for D (Lemma 4,
   refuted as a sufficient condition).** An exact verifier V_BAD is sound
   in the sense of S(V), yet a method that dovetails it answers STAY for a
   start that hits. The counterexample is an exact rational start, checked
   by the program up to one hand step.
3. **The ledger, read both ways.** With the task's S(V) (a promise
   problem), 15 rows are OPEN. With the statement D needs, S+(V), 20 rows
   are OPEN: the same 15 plus 5 clearance rows. The 20 rows fall into
   seven obligations (section 6), and the statement "no row is only
   assumed" is equivalent to their conjunction.

So the statement as given is **ill-posed** (section 1) and, in either
corrected form, **false today**: it fails at the OPEN rows. Nothing here
closes an OPEN row.

## Joins by reading, and sources

Joins made by reading, not checked by any program:

* J1. Each status in the ledger (section 5) is my reading of the repo. The
  program checks only the shape: the ids, the IMP links, the OPEN lists,
  and that the classes of section 6 partition the OPEN rows.
* J2. Sibling leaves marked LEAF were read by headers, statements and
  status lines only. A LEAF row is a claim of that leaf, not a result here.
* J3. NOHIT(x, d) means r12, r13, r23 >= d for every t >= 0. Read in
  `the_end_state.totum.py` line 11 and `negative_energy_tree.totum.py`
  line 9. Lemma U rests on this text and nothing else.
* J4. The Euler start of section 3 moves homothetically until its first
  hit: the motion exists and is unique while the gaps stay at least d > 0
  (`fact_a_motion_exists`, by name only, not re-read). By hand.
* J5. Every collinear start with E < 0 collides:
  `for_ever_cases.on_a_line_with_energy_below_zero_they_collide`. I read
  its docstring and the list of steps it calls, not their proofs. Its own
  docstring says the step "on a line for ever" is by hand. Lemma 4 needs
  this only for the claim that S(V_BAD) holds for every accepted start;
  for the single Euler start the hit is shown here directly.
* J6. "Kind k excludes a positive-speed escape": for STAY and SWINGING
  this is the definition; for PARTING it is
  `negative_energy_tree` 4.3 (a found escape is HE, never PE or OS), read
  in its tree and table only.
* J7. Which OPEN rows state one obligation (section 6) is a reading.

Sources.

| Source | Status |
| --- | --- |
| `LEAF_B.md`, all of it | read |
| `general_theorem.totum.py` lines 1 to 40 and 200 to 360 | read |
| `the_end_state.totum.py` lines 1 to 40 | read |
| `negative_energy_tree.totum.py` lines 1 to 100, leaf list 430 to 456 | read |
| `any_start.totum.py`, the verdict table (lines 1 to 20, 135 to 145) | read |
| `for_ever_cases.totum.py`, `on_a_line_with_energy_below_zero_they_collide` | docstring read, proof not |
| `b_anypair.totum.py` | grep only (B4: "no two within d") |
| `leaves/t1-invariant-set-induction.md` header | read in part; it uses the same NOHIT convention |
| sibling leaves of A, S1, S2, R, M0, M2, O2 (headers, statements, status) | read in part, by the first attempt; not re-read |
| notes 89, 108, 131, 132, 178, 182, 41, 143 | **not read.** Only as quoted in `LEAF_B.md`. Nothing here rests on them. |
| Chazy 1922, Herman 1998 | **not read**, only quoted by the repo. Nothing here rests on them. |

## 1. What is ill-posed

**(a) A to O3 are components, not verifiers.** There are three outputs, so
three verifiers: V_STAY runs A, S1, S2, R, M0, M1, M2. V_PARTING runs
P1, P2, P3 (with the S and R data for its past). V_SWINGING runs O1, O2,
O3. The ledger has one row per hypothesis of a component. A hypothesis is
discharged if an earlier component of the same composite checks it.

**(b) "Assumed" has honest meanings.** DOM: true on the domain of the
soundness statement. CON: the hypothesis of a proof by contradiction (R
assumes a last outward leg). IMP: implied by an earlier row that is not
OPEN, CON or DROP. DROP: no soundness proof uses it under that reading.
"Only assumed" means none of these and not checked: OPEN.

**(c) The domain of S(V) contains NOHIT.** That makes the task a promise
problem. But the repo's verdicts are not promise verdicts. The verdict
`stay` of `any_start` reads "No two are ever within `size`". The target
of `the_end_state` is "STAY and NOHIT". The decision table of
`negative_energy_tree` lists "hit" as a final motion beside B, PE and OS.
And `LEAF_B.md` keeps node S, "keep the distance floor at every time",
as an obligation. Under the task's S(V), node S has nothing to do
(Lemma U). So the task and `LEAF_B.md` disagree. Lemma 4 shows that the
task's reading is not enough for D.

**Corrected statement.** Let D0 = {E < 0, NOHIT, no positive-speed
escape}. Define

* S(V): for every x in D0 and every w, V(x, w) = accept(k) implies kind k.
  (The task's statement. The promise reading.)
* C(V): for every exact x with E < 0 and every w, V(x, w) = accept(k)
  implies x in D0. (Clearance.)
* S+(V) = S(V) and C(V). (What D needs.)

The ledger statement is then: for each composite V, every hypothesis of
the proof of S+(V) is CHK, LEAF, IMP, DOM (with DOM = {E < 0} only) or CON.

## 2. Lemma U (proved)

**Lemma U.** If NOHIT(x, d) with d > 0, then inf over t >= 0 of
min(r12, r13, r23) is at least d, and so positive.

*Proof.* By J3, every gap at every t >= 0 is at least d. So d is a lower
bound of the set, and the infimum is at least d > 0. QED.

The program shows the pointwise step with unknowns
(`a_gap_that_is_not_a_hit_is_at_least_the_hit_distance_and_above_zero`).
The step to the infimum is the definition of an infimum.

*Consequence.* The first attempt's open sublemma ("do E < 0 and pointwise
no hit force a positive infimum?") is closed. It came from reading "hit"
as "collision", that is d = 0. With d = 0 the question is a real one
(a non-collision orbit whose gaps have infimum 0), but it is not this
repo's question: here d is a fixed positive rational in x.

Under the promise, every floor row is therefore DOM: A.FLOOR0 (also CHK),
S1.FLOOR_LEG, S2.FLOOR_FINITE, S2.FLOOR_TAIL, R.FLOOR_UNIFORM,
M0.FLOOR_TAIL, P3.FLOOR_TAIL. S1.TRUE_ORBIT becomes DROP: in `LEAF_B.md`
the only job of S1 is the floor up to re-entry ("Keep all gaps >= d up to
re-entry, or for the entire final leg"), and that is now DOM. S2.LAUNCH_IN
then points at S1.LAUNCH instead of S1.FLOOR_LEG.

## 3. Lemma 4: S(V) does not make a dovetailing method right

**V_BAD.** On an exact start x with E(x) < 0, V_BAD(x, w) = accept(STAY)
iff every place and every velocity lies on the line through the first
two places. It ignores w. It is an exact rational test (cross products
equal zero). It is in the program as `v_bad`.

**S(V_BAD) holds.** Every start V_BAD accepts is collinear with E < 0, so
two of its bodies collide (J5), so the gap passes below d > 0, so NOHIT
fails and x is not in D0. S(V_BAD) speaks only of x in D0. So it holds
with nothing to show.

**The Euler start.** Masses 1, 1, 1 at -1, 0, 1 on one axis, at rest,
G = 1, d = 1/1000. Checked exactly by the program:

* The gaps are 1, 2, 1 (squares 1, 4, 1), all above d. The centre is at
  the origin and at rest.
* E = 0 - (1 + 1/2 + 1) = -5/2 < 0.
* Each acceleration equals -(5/4) times the place. So it is a central
  configuration with pull lambda = 5/4.
* V_BAD accepts it.

By hand (J4): the motion is x_i(t) = rho(t) x_i(0) with
rho'' = -lambda / rho^2, rho(0) = 1, rho'(0) = 0. Energy of rho gives
rho'^2 = 2 lambda (1/rho - 1). For 0 < rho <= 1 this is at least
2 lambda (1 - rho) (the inequality is shown by the program). And rho
falls from t = 0 on, since rho'' < 0. So the time to fall from 1 to any
r in (0, 1) is at most the integral of 1/sqrt(2 lambda (1 - rho)) over
[0, 1], which is 2/sqrt(2 lambda). Its square is 8/5 < 4 (checked). So
the smallest gap rho(t) passes d before t = 2. The Euler start hits.

**Lemma 4.** There is a verifier V with S(V) true, and an exact start x
with E < 0, such that a method that runs every verifier with the empty
witness before it has searched for hits up to t = 2 answers STAY on x,
while x hits. So "S(V_j) for every j" does not give a right decision
procedure. C(V_j) is needed as well. Conversely, if S+(V_j) holds for
every j, and the hit search and the escape search are sound, then every
answer a dovetailer gives is true, whatever the order of its stages
(each answer comes from a sound search or from an accepted pair). So
S+(V_j) for every j is exactly what T1 must supply for D.

*Remark.* A dovetailer could give hit search priority at each stage. That
does not save it: V_BAD's empty witness is accepted at stage 0, and no
hit search sees the hit at stage 0, since all gaps are at least 1 at t = 0.

*Remark.* C(V) is mostly NOHIT. If V proves NOHIT and kind k from it,
then no positive-speed escape follows (J6). So for each composite,
C(V) reduces to "accept implies NOHIT", once S is proved on the larger
set {E < 0, NOHIT}. Whether any soundness proof uses "no positive-speed
escape" as a premise I did not find in `LEAF_B.md`. R's contradiction
uses zero-speed departure, which is CON.

## 4. The reduction (proved, from the first attempt, kept)

**Lemma 1.** T1 holds iff S+(V_j) holds for each composite V_j. (Lemma 4
for the "only if" against S; for the "if", T1 quantifies over every
accepted pair.)

**Lemma 2 (checked closure).** If the proof of S+(V) uses hypotheses
h_1, ..., h_m in order, each CHK on x, DOM, CON inside a valid proof by
contradiction, or IMP from earlier ones, then S+(V) follows. Induction on
i. This is what auditing the ledger means.

**Lemma 3 (program).** In both readings every IMP row points to an
earlier row that is not OPEN, CON or DROP.

## 5. The ledger

Columns: status under the promise (task's S) and under the total reading
(S+). Key as in 1(b); CHK: a check on this exact x is in the repo; LEAF:
a sibling leaf claims it.

| Row | Promise | Total | Where the check is, and why it is about this x |
| --- | --- | --- | --- |
| A.DOM | DOM | CHK | Under S+ the domain is E < 0 alone, decided exactly (a1 to a4). |
| A.ENERGY | CHK | CHK | `a1` to `a4`, `t1-sign-and-equality-verifier`. |
| A.FAM | CHK | CHK | Exact membership (`a5`, `a6`). That a family exists is T3. |
| A.FLOOR0 | CHK | CHK | Squared gaps at t = 0 are rational. |
| S1.LAUNCH | IMP:A.FAM | IMP:A.FAM | First launch from A. |
| S1.TRIP | IMP:S1.LAUNCH | IMP:S1.LAUNCH | Trip 1. Later trips come through L. |
| S1.FLOOR_LEG | DOM | LEAF | Lemma U. Total: `s1-far-gaps`, `s1-tidal`. |
| S1.TRUE_ORBIT | DROP | OPEN | Total: the S1 bounds are for the osculating ellipse. No bound to the true flow. |
| S2.LAUNCH_IN | IMP:S1.LAUNCH | IMP:S1.FLOOR_LEG | Admitted by S1's exit. |
| S2.JACOBI | LEAF | LEAF | `s2-jacobi-change-map`. |
| S2.FLOOR_FINITE | DOM | LEAF | Lemma U. Total: `s2-validated-segment-floor`, to its endpoint only. |
| S2.FLOOR_TAIL | DOM | OPEN | Lemma U. Total: an infinite compact tail has no check. |
| S2.NEXT_LAUNCH | OPEN | OPEN | Class L. |
| S2.MARGIN_EXIT | LEAF | LEAF | `s2-exit-margin-lipschitz`. |
| R.NO_LAST_LEG | CON | CON | The contradiction hypothesis. |
| R.ZERO_SPEED_EINF | CON | CON | Conclusions of r1 inside the contradiction. |
| R.FLOOR_UNIFORM | DOM | OPEN | Lemma U. Total: it is class C on the final leg. |
| R.TRIP | OPEN | OPEN | Class Rt. |
| R.NOTES_132_178_182 | LEAF | LEAF | `r2` at one crossing, proved-conditional. |
| R.SPACE_EQUAL_MASS | OPEN | OPEN | Class Rt; `r2` leaves it open. |
| M0.CONF | LEAF | LEAF | `m0-confinement-bound`. |
| M0.RADIUS_ALL_TIME | OPEN | OPEN | Class Z. A silent event search proves nothing. |
| M0.FLOOR_TAIL | DOM | OPEN | Lemma U. Total: class C, the same tail as S2.FLOOR_TAIL. |
| M1.PAIR | LEAF | LEAF | `s1-far-gaps-and-pair-identity`. |
| M1.MARGIN_COMMON | OPEN | OPEN | Class K (H is one route, owned elsewhere). |
| M1.TRIP | OPEN | OPEN | Class K. |
| M1.REENTRY_LAUNCH | OPEN | OPEN | Class L. |
| M2.MARGIN_ACROSS_CHANGES | LEAF | LEAF | `m2-turn-margin-formula`, `m2-gate-exact-decision`. |
| M2.FINITE_CHANGES | OPEN | OPEN | Class K. |
| M2.FROZEN | LEAF | LEAF | `m2-frozen-reduces-to-M1`. |
| P1.PAST | LEAF | LEAF | A finite leg, validated segment. |
| P1.LAUNCH | OPEN | OPEN | Class L. |
| P2.EQUALITY | OPEN | OPEN | Class E. Brackets do not prove equality. |
| P2.EXACT_STATE | OPEN | OPEN | Class E. |
| P3.FLOOR_TAIL | DOM | OPEN | Lemma U. Total: class C on the binary left behind. |
| O1.ITINERARY | OPEN | OPEN | Class W. |
| O1.RETURNS | OPEN | OPEN | Class W. |
| O1.TIMES_TO_INFINITY | LEAF | LEAF | `o2-visit-peak-time-lower-bound`, hand. |
| O2.PEAKS_UNBOUNDED | OPEN | OPEN | Class W. |
| O3.TRANSITIONS | OPEN | OPEN | Class W. |

Counts (program): 40 rows. Promise: 15 OPEN, and A, S1, P3 own none.
Total: 20 OPEN, the 15 and the 5 clearance rows. The two columns differ
only in A.DOM, the floor rows and S2.LAUNCH_IN
(`the_two_readings_differ_only_in_floor_rows_and_the_domain_row`).

## 6. The smaller statements

The OPEN rows fall into seven obligations (J7; the program checks that the
classes partition the 20 rows). The ledger statement holds, in the
promise reading, iff L, K, Rt, Z, E and W hold. In the total reading it
needs C too.

* **L (next launch admitted).** S2.NEXT_LAUNCH, M1.REENTRY_LAUNCH,
  P1.LAUNCH. From an admitted inward crossing of the true orbit of x,
  produce in finitely many exact steps a certificate that the next
  outward launch lies in the admitted set. A float or an enclosure of an
  approximating orbit does not count unless it is a validated enclosure
  of the true flow up to that launch.
* **K (one margin for every trip).** M1.MARGIN_COMMON, M1.TRIP,
  M2.FINITE_CHANGES. One u > 0 and one set of constants that bound every
  turn, for every trip index, across pair changes. Sums of independent
  per-trip bounds do not suffice (`m1o-no-summable-shortcut`). H is one
  route for part of it and is owned elsewhere.
* **Rt (R at every crossing).** R.TRIP, R.SPACE_EQUAL_MASS. The
  hypotheses of notes 132/178/182 (quoted, not read) at every later
  crossing with constants that do not drift, and the equal-mass space case.
* **Z (no more excursions).** M0.RADIUS_ALL_TIME. A finite check that no
  later passage beyond S1 happens. Under the promise this is all of M0.
* **E (zero-speed departure).** P2.EQUALITY, P2.EXACT_STATE. An exact
  test of equality at the critical speed, or another finite proof that
  one body departs with speed tending to 0. (`t1-sign-and-equality-
  verifier` says the critical speed has no algebraic form there.)
* **W (an exact infinite itinerary).** O1.ITINERARY, O1.RETURNS,
  O2.PEAKS_UNBOUNDED, O3.TRANSITIONS. A finite rule, checked on the
  rational x, that forces infinitely many returns with unbounded peaks.
* **C (clearance; total reading only).** S1.TRUE_ORBIT, S2.FLOOR_TAIL,
  R.FLOOR_UNIFORM, M0.FLOOR_TAIL, P3.FLOOR_TAIL. Inside each accepting V,
  a proof that NOHIT(x, d) holds for all t >= 0. M0.FLOOR_TAIL and
  S2.FLOOR_TAIL are the same tail. R.FLOOR_UNIFORM is C on the final leg.
  P3.FLOOR_TAIL is C for the binary left by a zero-speed leaver, including
  the case where its limiting periapse equals d.

*What changed against the first attempt.* U is gone (proved). The four
floor rows it left open are DOM in the task's reading, and in the
reading D needs they are not about a floor that might fail to exist: they
are C, the requirement that V certify NOHIT. C cannot be dropped
(Lemma 4). So C is a real, separate obligation of T1 that the task's S(V)
hides.

## 7. What is shown, what is not

Shown: Lemma U; the exact part of Lemma 4 (the Euler start: valid,
E = -5/2, central with pull 5/4, accepted by V_BAD, the fall inequality
and 8/5 < 4); the ledger's shape in both readings (Lemma 3, the counts,
the partition into classes).

By hand: the infimum step of U; the homothetic motion and the fall-time
integral (J4); that every collinear E < 0 start collides (J5, read);
Lemmas 1 and 2; every status in the ledger (J1, J2, J7).

Not shown: any of L, K, Rt, Z, E, W, C. The two named sorries of the
program are the ledger statement in each reading.

## 8. Floats

No float run was made. Every number in the program is an exact fraction.
