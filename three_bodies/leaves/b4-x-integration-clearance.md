# b4-x-integration-clearance: clearance C, its exact content, and its branch obstruction

Serves the **x-integration** group of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11, inventory
residual **x-integration-r11** (clearance C). Program:
[b4-x-integration-clearance.chem.py](b4-x-integration-clearance.chem.py) (`uv run chemlean`: "not
finished (23 theorems; resting 1 on sorry)", no error; `--sorries` lists one step; 22 of the 23
rest on nothing but their own numbers). Nodes S1, S2, R, M0, P3 and T1 of [LEAF_B.md](../../LEAF_B.md).
This file **supersedes** the earlier `b4-x-integration-clearance.{md,chem.py}`.

**Status: reduced, as a precise obstruction.** `strict_closed = false`. This is *not* the earlier
one-way reduction (four open leaves imply `C`). What is new here:

1. It **corrects** the claim "the minimal certificate is infinite, nothing finite works". A finite
   *description* of an infinite forward-invariant floored set is a valid clearance certificate, and
   on every finite model one exists whenever `NOHIT` holds (section 2). The obstruction is
   *expressibility*, not finiteness.
2. It **exhibits a discharged case**: the homographic Euler start of `c5-s2tail-C4` has an exact
   finite (semialgebraic) certificate and `NOHIT` for all `t`, so `C` is *met* for at least one
   rational start of the compact tail (section 2).
3. It **sharpens the reconciliation**: `C` is the soundness half of T1 and is *vacuous without a
   totality (T3) requirement* (the reject-all verifier satisfies `S+`); so "`C` reduces to four
   leaves" is correct only as the joint content of `C` and T3 for the *specified* verifiers
   (section 3). Machine-checked on a finite verifier model.
4. It **states the precise obstruction** for the compact-tail row: under `C3*`, restricted to the
   repo's certificate class K, clearance holds exactly on the homographic starts; on the
   non-homographic part it is *equivalent to* Statement P and admits no class-K certificate
   (section 5). `C` is therefore not a smaller obligation than the hard core; on that branch it
   *is* the hard core.
5. It **proves `C` for the P3 row** in the elliptic limit binary, as an explicit all-time floor,
   conditional on the three hypotheses of `p3-strict-limit-clearance` (section 6).

`C` itself is still not proved: three of the four obligations remain open and the fourth reduces to
Statement P. Nothing is weakened, no bound is widened, and no case is dropped.

## Joins made by reading, and sources

Joins that no program checks (each is named in the program's header):

* **J1. The row statuses.** The 40-row ledger (program section 8) is copied from
  [t1-hypothesis-ledger](t1-hypothesis-ledger.md) section 5; each status is a reading of
  `LEAF_B.md` and the sibling leaves, not a theorem. The program checks only the shape.
* **J2. `NOHIT`.** `NOHIT(x, d)` means `r12, r13, r23 >= d` for all `t >= 0`: the text of
  `the_end_state.chem.py` line 11 and `negative_energy_tree.chem.py` line 9, read. It is itself an
  all-time floor, so the five rows are clearance, not a hypothesis.
* **J3. Class K and `C3*`.** The class-K certificate (K1 closed semialgebraic in `(q,v,rho)` and
  inside `Fl`; K2 forward invariant; K3 reached by a validated flow) and the open hypothesis `C3*`
  (every flow-invariant irreducible real algebraic set of dimension `<= 5` lies in the classical
  families) are read from `c5-s2tail-C3` and `c5-s2tail-C4` sections 1 and 5. The pivot
  `Cert_K = R n H` and `Dec_K <=> P` is `c5-s2tail-C4` Theorems 1-2 (conditional on `C3*`), read.
* **J4. The homographic example.** The Euler start of `c5-s2tail-C4` section 4 (masses
  `(19,38,230)`, separations `1,2,3`, `e = 25/2 - 451/18 < 0`, `l = 5`, apsis roots `1` and
  `225/226`, gaps in `[225/226, 3]` for all `t`, certificate `A` = the homographic set) is read;
  the program re-checks its arithmetic.
* **J5. `S2.FLOOR_TAIL = M0.FLOOR_TAIL`.** "The same tail", read from
  [t1-hypothesis-ledger](t1-hypothesis-ledger.md) section 6. This is what collapses the five rows
  to four obligations.
* **J6. The Euler motion (of section 4).** The homothetic solution `x_i(t) = rho(t) x_i(0)` and the
  fall-time integral are by hand (from `t1`); the program checks the pull, the energy and the
  arithmetic `8/5 < 4`.
* **J7. The P3 hypotheses.** `H_conv`, `H_R`, `H_prefix` and the vector step are read from
  [p3-strict-limit-clearance](p3-strict-limit-clearance.md) sections 1-4; the program checks the
  scalar arithmetic. The `rho_inf = d` non-certifiability is read from
  [p3-limit-periapse-equality](p3-limit-periapse-equality.md) section 8.
* **J8. Verifier structure.** That `V_B = A,S1,S2,R,M0,M1,M2` and `V_P = P1,P2,P3` accept by
  integrating their rows is read from `LEAF_B.md` and
  [b4-x-integration-verifier-ledger](b4-x-integration-verifier-ledger.md) section 2; the program
  checks only the component-to-verifier split.

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` section 11 | **read** |
| `t1-hypothesis-ledger.{md,chem.py}` | **read in full** (the ledger, Lemma U, Lemma 4, section 6) |
| `b4-x-integration-verifier-ledger.md`, `b4-x-integration-spine.md`, `b4-x-integration-compact-tail.md` | **read** |
| `c5-s2tail-C4-...md` sections 1-8, `c5-s2tail-C5-...md` (status) | **read** (class K, `C3*`, the Euler example, the pivot) |
| `p3-strict-limit-clearance.md`, `p3-limit-periapse-equality.md` | **read** |
| `b4-s1-excursions-dr-uniform.md` | **read** (DR; its own sorry H3) |
| `the_end_state.chem.py` line 11, `negative_energy_tree.chem.py` line 9 | **read** |
| GMPS, Chazy, Herman, Fejoz, Zhao, Moeckel, Meyer, BCR | **quoted, not read.** Nothing here rests on them; where a leaf leans on one it is that leaf's named sorry |

No float run is used as proof. Every number in the program is an exact fraction.

## 1. The lemma, stated precisely

Fix an exact start `x` (rational masses, places, velocities), `G`, hit distance `d > 0`, energy
`E(x)`. Let `g(t) = min(r12, r13, r23)(t)`. Then

    NOHIT(x, d):   g(t) >= d   for all t >= 0.

The composites are `V_B` (answer STAY) and `V_P` (answer PARTING). With the promise set
`D0 = {E < 0, NOHIT, no positive-speed escape}`:

* `S(V)`: for every `x in D0` and every witness `w`, `V(x, w) = accept(k)` implies kind `k`. (The
  task's promise reading.)
* `C(V)`: for every exact `x` with `E < 0` and every `w`, `V(x, w) = accept(k)` implies `x in D0`.
  Equivalently, `accept` implies `NOHIT(x, d)`.
* `S+(V) = S(V) and C(V)`.

`t1-hypothesis-ledger` section 6 states `C` as one obligation on the five rows
`{S1.TRUE_ORBIT, S2.FLOOR_TAIL, R.FLOOR_UNIFORM, M0.FLOOR_TAIL, P3.FLOOR_TAIL}`.

## 2. What a clearance certificate is; finiteness is not the obstruction

**The covering form (proved).** A verifier tiles `[0, inf)` with segments and checks `g >= d` on
each. The program checks the set logic on a finite time model:
`a_cover_of_the_time_set_by_floored_segments_certifies_nohit` (over all 1023 nonempty interval
collections and 16 floor sets, no covering collection leaves a time outside `F`), and
`a_cover_that_stops_leaves_the_rest_uncertified` (a finite cover certifies a bounded prefix only).

**The barrier form (proved).** `nohit_is_exactly_a_forward_invariant_floor_on_every_finite_model`:
on every finite model, `NOHIT(x)` holds **iff** there is a set `K` with `x in K`, `f(K) <= K` and
`K <= P`. So a clearance certificate is a forward-invariant floored set.

**The correction.** The earlier file said "the minimal `K` is the orbit itself, which is infinite;
nothing finite works". That conflates "`K` is infinite" with "no finite certificate".
`the_minimal_certificate_is_a_finite_object_on_every_finite_model` checks, over all `4^4` maps, all
`16` floor sets and all starts: whenever `NOHIT(x)` holds, the orbit closure `K = _reach(f, x)` is
itself forward-invariant, floored, contains `x`, and is a *finite object* (at most as many states as
the model has). A finite *description* of an infinite invariant floored set is a valid certificate.
What can fail is whether the description language can *name* `K` — on the real flow, whether `K` is
semialgebraic in class K. The obstruction is expressibility, not finiteness.

**The discharged case (J4).** `a_homographic_start_has_an_all_time_floor_and_a_finite_certificate`
re-checks the arithmetic of the `c5-s2tail-C4` section 4 example: the Euler start of masses
`(19, 38, 230)` has `e = 25/2 - 451/18 < 0`, `l = 5`, and the apsis quadratic `e r^2 + lambda r -
l^2/2` has roots `1` and `225/226`; so `225/226 <= |z(t)| <= 1` for all `t` and every gap is in
`[225/226, 3]` for all time. The homographic set `A` of the central configuration is a closed
semialgebraic forward-invariant set inside the floored region — a finite certificate. So `C` is
*met* for this rational start of the compact tail. The earlier blanket claim that each row supplies
"no all-time floor" is about the objects the sibling leaves stop at today, not about existence.

## 3. The reconciliation: C is the soundness half of T1, vacuous without totality

A finite verifier model (program section 3). Start space `{0,1,2}`: state `0` is a promise start
(`E < 0`, `NOHIT`, kind B); state `1` is an `E < 0` start that hits (outside the promise); state `2`
has `E >= 0`. A verifier is a tuple `V` of length 3, `V[i]` in `(None, "B", "P", "O")`.

* `_promise_sound(V)` = `S(V)`: on the promise start an answer is the true kind.
* `_cleared(V)` = `C(V)`: no `E < 0` start outside the promise is answered.
* `_total(V)` = T3 for this verifier: every promise start is answered.

Checked facts (all over the 125 verifiers):

* `a_reject_all_verifier_satisfies_the_total_reading`: `V_none = (None,None,None)` has `S(V_none)`
  and `C(V_none)` true (both vacuous) and `-_total(V_none)`. **So `C` alone is satisfiable and, on
  its own, carries no requirement on the flow.**
* `clearance_is_not_implied_by_the_promise_statement`: there is `V` with `S(V)` true and `C(V)`
  false (the finite-model `V_BAD`: it answers the hitting start). This is `t1` Lemma 4.
* `totality_alone_does_not_give_clearance_and_clearance_alone_does_not_give_totality`: the two
  clauses are independent (`("B","B",None)` is total, not cleared; `V_none` is cleared, not total).
* `the_total_verifier_is_exactly_one_that_answers_the_promise_and_refuses_every_hit`: the verifiers
  with `S and C and total` are exactly those with `V[0] = "B"` and `V[1] = None`. So the *joint*
  content of `C` and T3 is: accept the NOHIT-fated start, refuse every hitting start — a certificate
  that is NOHIT-sound. That is what the four open leaves supply; `C` alone (`V_none`) does not.

**The DOM conflict resolved (J2).** `t1` Lemma U is that `NOHIT` is itself an all-time floor, so
under the promise reading every floor row is DOM: node S "has nothing to do". But `LEAF_B.md` keeps
node S ("keep the distance floor at every time") as an obligation. The two readings are reconciled
by saying which is which: under `S(V)` the floor is in the domain (a promise problem, Lemma U);
under `S+(V)` it must be *certified*, and its certification is `C`. The program checks
(`the_five_clearance_rows_are_exactly_the_promise_silent_total_open_rows`,
`the_two_readings_change_only_the_clearance_floor_and_domain_rows`) that the two readings differ on
exactly the five clearance rows plus the four floor/domain rows `A.DOM, S1.FLOOR_LEG,
S2.FLOOR_FINITE, S2.LAUNCH_IN`. `C` is *not hidden*: it is exactly T1's soundness on the total
reading, which the promise reading moved into the domain.

## 4. Why the floor at turns is not enough (proved)

`no_number_of_sampled_turns_decides_nohit`: for each `m = 1..6`, two systems on `0..m` agree on the
`m` floor samples at `t = 0..m-1` yet one is `NOHIT` and the other is not. No finite number of gap
samples decides `NOHIT`.

`the_euler_samples_...`, `the_euler_start_is_central_...`, `every_promise_sound_verifier_...`: the
Euler start (masses `1,1,1` at `-1,0,1`, at rest, `d = 1/1000`) has squared gaps `1,4,1` (samples
`1,2,1 > d`), energy `-5/2`, acceleration `-(5/4)` times the place; it is homothetic with
`rho'' = -(5/4)/rho^2`, and falls through `d` before `t = 2` since `4/(2 (5/4)) = 8/5 < 4`. `V_BAD`
accepts it. So a promise-sound verifier accepts a start that hits: `S(V)` does not imply `C(V)`.

## 5. The precise obstruction: clearance on the compact tail is homographic-or-P

Class K and the pivot (J3, `c5-s2tail-C4` Theorems 1-2, conditional on `C3*`): a start has a class-K
certificate iff it lies in `R` (the floored, bounded region) and is homographic; `Cert_K = R n H`.

`the_pivot_holds_on_every_finite_model` checks the set algebra over all subsets of a 4-set: if
`Cert = R n H` then `Cert = R` iff `R <= H`, and if `R` is not in `H` there is a point of `R` with
no certificate. `clearance_on_the_compact_tail_is_homographic_or_statement_P` checks the Boolean
identity: for every point of `R`, certified iff homographic.

**Consequence (the obstruction).** For the compact-tail row (`S2.FLOOR_TAIL = M0.FLOOR_TAIL`,
`J5`), under `C3*`:

* on a homographic start, `C` is met by the explicit finite certificate of section 2;
* on a non-homographic start, `C` is exactly Statement P — whether a certificate *outside* class K
  exists — and no class-K certificate exists.

So `C` for the compact-tail row is *not* a theorem separable from the hard core: it is exactly
"the start is homographic, or Statement P", and `P` is open (`c5-s2tail-C4` Corollary 4,
`c5-s2tail-C5`). This is the sharpening: the earlier file reduced `C` one way to `c5-s2tail`; here
`C` on the non-homographic branch is *equivalent to* the open pivot.

## 6. C for the P3 row: the elliptic limit binary has an explicit all-time floor

For `V_P`, the tail floor is the P3 row. Read from `p3-strict-limit-clearance` (J7): with
`H_conv` (the osculating pair is bound for `t >= T0`, `a(t) <= a_hi`, `|rho(t) - rho_inf| <= K/t`),
`H_R` (`R(t) >= S0 >= d + 2 a_hi` for `t >= t_c`), `H_prefix` (the floor on `[0, T_tail]`), and
`delta` with `0 < delta <= rho_inf - d`, put `T_tail = max(T0, 2K/delta)`. The program checks the
scalar arithmetic:

* `a_kepler_distance_is_at_least_its_osculating_ellipse_periapse`: `r(t) >= rho(t) = a(1-e)` at
  every time (`r (1 + e cos f) = a(1-e^2)` and `1 + e cos f <= 1 + e`), at exact itinera;
* `the_tail_time_makes_the_periapse_rate_half_the_margin_and_the_floor_clears_d`:
  `K/(2K/delta) = delta/2`, so `rho(t) >= rho_inf - delta/2 >= d + delta/2 > d` for `t >= T_tail`;
* `the_far_body_clears_d_once_the_binding_exceeds_d_plus_twice_the_pair_width`: `|x_k - x_i| >=
  R - r > S0 - 2 a_hi >= d`.

So `C_P` holds on the tail, conditional on `H_conv, H_R, H_prefix`. **Obstruction at the knife
edge:** `rho_inf = d` is one real equation on the limit and is *not* certifiable from any finite
enclosure (`p3-limit-periapse-equality` section 8, read); the `G != 0` sign rule decides the
grazing/hit side but the equality itself is not a finite test.

## 7. What is shown, and what is not

| Piece | Status |
| --- | --- |
| Covering form, barrier form (finite models) | **proved** (program) |
| Finiteness is not the obstruction; the orbit closure is a finite certificate | **proved** (program) |
| The homographic start has an exact finite certificate and `NOHIT` for all `t` | **proved** (program + J4) |
| `C` is satisfiable; vacuous without totality; `C and T3` pins the certificate | **proved** (program, finite verifier model) |
| `S(V)` does not imply `C(V)`; samples never decide `NOHIT`; the Euler witness | **proved** (program) |
| The compact-tail row is homographic-or-P under `C3*` (the obstruction) | **checked**; the pivot is `c5-s2tail-C4` (read) |
| The P3 row: an explicit all-time floor for the elliptic limit binary | **proved** (program), conditional on `H_conv, H_R, H_prefix` (read) |
| The five rows split 4 to `V_B`, 1 to `V_P`; collapse 5 to 4 | **checked** (program) |
| `C` itself: S1 excursion floor, R final-leg floor, compact-tail (non-homographic), `rho_inf = d` | **open**, named |

`status = reduced`, `strict_closed = false`. The one `sorry` is
`clearance_c_is_not_discharged_by_the_four_open_leaves`, whose text names the open obligations.

## 8. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-x-integration-clearance.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-clearance.chem.py
uv run chemlean --evidence three_bodies/leaves/b4-x-integration-clearance.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-clearance.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-clearance.chem.py
```

Recorded exactly:

* `uv run chemlean`: `not finished (23 theorems; resting 1 on sorry)`, exit 0, no error.
* `--sorries`: lists exactly one step,
  `clearance_c_is_not_discharged_by_the_four_open_leaves` (line 685), naming the open obligations.
* `--evidence`: 22 of the 23 rest on nothing but their own numbers; 1 rests on `sorry`. No float
  literal appears anywhere.
* `ruff check`: all checks passed. `ruff format --check`: already formatted.

Not run (as instructed): `pytest`, and `--sorries` on `general_theorem.chem.py` (no file there was
changed). No chemlean file and no old leaf was edited; only the two files of this stem were written.
Nothing is committed.

## 9. Not done here

* `C` is not proved. Three obligations reduce to `b4-s1-excursions-dr-uniform` (S1; its own sorry is
  the averaging remainder H3), `b4-r-return-all-time-encounter-floor` (R), and the class outside K
  for the compact tail; the fourth (P3, elliptic) is proved conditional on `p3`'s hypotheses.
* `C3*`, `CK`, Statement P and the non-class-K certificate class `C'` are open.
* The finite models (covering, barrier, verifier vacuity, pivot) are finite; the real-flow transfer
  is a hand join.
* `LEAF_B.md` and the indexes are not edited.
