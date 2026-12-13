# b4-t-termination-ledger-l: class L, the next launch is admitted

Group **t-termination**, covering inventory residual **t-termination-r3** (of the
t-termination index "r1-r9: total method; soundness S+; ledger classes L, K, Rt, Z, E, W, C", so
r3 is class L). Serves the row `L` of [t1-hypothesis-ledger](t1-hypothesis-ledger.md) section 6,
which owns the three ledger rows `S2.NEXT_LAUNCH`, `M1.REENTRY_LAUNCH`, `P1.LAUNCH`. Program:
[b4-t-termination-ledger-l.chem.py](b4-t-termination-ledger-l.chem.py).

This pass attacks class L itself again, and does not repeat the earlier reduction. It proves one
new mathematical fact about class L, **the floor-decoupling** (section 4): the earlier reading ran
the validated-enclosure engine of L1 at the promised hit distance `d`, which imported a strict gap
margin over `d` that `NOHIT` does not give; running the engine at an internal floor `f < d`
removes that input. It then gives a sharper **equivalence** for L-exist (section 5) with a
different input list from the earlier one, and a **precise obstruction** at the boundary the
equivalence leaves (section 6).

**Status: reduced. `strict_closed = false`.** L-sound (accept implies the conclusion) is proved
here by an explicit composition of the four sibling leaves, with no new `sorry` and one repair
(section 3). L-exist is the equivalence `E-engine and E3 and E-pair` (section 5), where `E-engine`
is the textbook validated-enclosure convergence, `E3` is the strict admission of the launch
(which is hypothesis (d) of the invariant-set induction), and `E-pair` is the launch-pair non-tie.
No node closes; no rational start is decided.

## Joins made by reading, and sources

Joins that no program checks (each is used once, where stated):

* **J-floor.** The validated-enclosure engine of L1 is a routine parameterised by an *internal*
  floor `f`; its step test is `Gsq >= f^2`. `f` is a parameter, not the promised `d`
  ([r2-g4-ledger-L1](r2-g4-ledger-L1-validated-return-enclosure.md), the routine, step 4). This is
  the join the floor-decoupling rests on.
* **J-L1.** L1 Theorem 2 (a success encloses the true orbit of every state in the initial box) and
  Theorem 1 (termination) are used as stated; L1 Theorem 4 with `g* > f` is the named input
  `E-engine`. Read in full.
* **J-a7.** The crossing bracket (interval Newton on the section function inside the enclosure)
  is a7's Procedure P step 1 and Theorem 2, conditional on a7's J2. Read in full.
* **J-L2.** L2 Theorem 1 (tube case) and Theorem 2 (point case) give admission from an enclosure,
  with the inflation `r = w + F(|rho(c)|+w)/tau`. Read in full.
* **J-L4.** The routing `decide`/`route` (soundness, completeness for a strict minimum, the tie
  model) is read from L4 sections 2 to 3, 6 to 7, 9 to 10. The `sorry`
  `next_launch_pair_is_the_s2_conclusion` is the *downstream* S2 handoff (L4 section 9 item 1) and
  is **not** an input to class L (section 5).
* **J-inv.** That `E3` is hypothesis (d) of [t1-invariant-set-induction](t1-invariant-set-induction.md)
  Theorem A is a reading of that leaf, section 2.
* **J-NOHIT.** `NOHIT(x, d)` is `r12, r13, r23 >= d` for all `t >= 0`
  (`the_end_state.chem.py` line 11). The promise set is the domain of class L.
* **J-H.** The H interface (section 10). Only the interface is stated; the dependency is left to
  the H fleet.

Sources, with read status:

| Source | Status |
| --- | --- |
| `LEAF_B.md` (rows T, T1 to T3); `CONTINUE.md`; `t1-hypothesis-ledger.md`; `t1-invariant-set-induction.md` | read in full |
| `b4-x-integration-verifier-ledger.md`; `CORE-c4-t3.md` | read in full |
| `r2-g4-ledger-L1`, `-L2`, `-L3`, `-L4` markdown; `a7-section-propagation.md` | read in full |
| `chemlean/docs/specs/language.md`, `sorry.md` | read |
| `p1-certified-prefix.md`, `s2-validated-segment-floor.md`, `s2-exit-margin-lipschitz.md` | headers and joins only, as cited by L1/L2 |
| Lohner, Moore, Tucker, Makino and Berz; Picard-Lindelof, Gronwall, IVT | **quoted, not read.** They sit inside L1/L2/a7 as named sorries; nothing here rests on their wording |
| notes 105, 107, 108, 125, 132, 178, 182 | **not read.** Only as quoted by the sibling leaves |

No float run is used in any claim; every number in the program is an exact `Fraction` or a finite
boolean, and every model theorem is a statement about the model joined to the flow by hand.

## 1. The lemma, stated precisely

Fix `G = 1`, exact rational masses, energy `E = -W < 0`, hit distance `d > 0`, and the outer
section `Sigma = { R = S }` in the far Jacobi variable (`S = max(gaps)`; the section function is
`rho(z) = R - S`, squared to remove a root). Let `z_in` be an **admitted inward crossing**: a
state with `rho(z_in) = 0`, `rho_dot(z_in) < 0`, every margin slot of the L2 vector
`mu(z_in) >= u > 0`, and `NOHIT(x, d)` on `[0, t_in]`. Let `X` be the true orbit through `z_in`,
and assume `X(t_in) = z_in`.

**Class L (next launch admitted).** Suppose `X` has a next outward crossing of `Sigma` at a
finite time `t_out > t_in` (`rho(X(t_out)) = 0`, `rho_dot(X(t_out)) > 0`, no outward crossing in
`(t_in, t_out)`). Then a **finite certificate** `C(z_in)` exists such that, whenever a checker
accepts `C`:

1. `X(t_out) in A_{u'}` for some `u' > 0` (the launch is admitted);
2. every gap is `>= d` on `[0, t_out]`;
3. the route decision at `X(t_out)` is defined (M1 with a margin, or M2 with the candidate list)
   and is the certificate's label.

`C` is a **validated enclosure of the true flow** `X` up to the launch, not of an approximating
orbit. The lemma has two halves:

* **L-sound.** If the checker accepts `C` from an admitted inward crossing `z_in` of the true
  orbit `X`, then the conclusion holds. This is the half T1's soundness ledger consumes
  (section 3).
* **L-exist.** For every admitted inward crossing whose orbit returns, some `C` is accepted. This
  is the half T3 and the certificate-producer's completeness need (section 5).

The three rows `S2.NEXT_LAUNCH`, `M1.REENTRY_LAUNCH`, `P1.LAUNCH` share the one certificate: they
differ only in which crossing precedes and which component consumes it, not in the object.

## 2. The certificate schema

A certificate for Class L is the tuple

    C = ( T, (Z_0..Z_K, s_0..s_K), f, (t_lo, t_hi), B_out, u', pi )

with:

1. `T > 0` a rational horizon; `0 = s_0 < ... < s_K = T` rational step ends.
2. `Z_0 .. Z_K` rational boxes, the output of the validated enclosure engine (L1) of the true
   flow from the crossing, **run at the internal floor `f`**, with the a-priori box test of L1
   Part B at every step. Each `Z_k` carries the recorded rational `lower_k` on the minimum gap.
3. `f` a rational with `0 < f < d`: the engine's internal floor. **This field is the repair of
   this pass** (section 4). The promise distance is `d`; the engine certifies gaps `>= f`, which
   is all the enclosure needs.
4. `(t_lo, t_hi) ⊆ [0, T]` rationals with `t_lo < t_hi`, bracketing the crossing: the sign facts
   `rho < 0` on `(0, t_lo]`, `rho(t_lo) < 0`, `rho(t_hi) >= 0`, and `rho_dot >= tau > 0` on
   `[t_lo, t_hi]`, certified by the interval-Newton step (a7 Procedure P step 1) inside the
   enclosure of item 2.
5. `B_out` a rational box in `Sigma` with `X(t_out) in B_out` for the unique crossing time of
   item 4.
6. `u' > 0` and the L2 admission test `mu(c) - L_j r >= u'` at the centre `c` of `B_out`, with
   `r = w + F(|rho(c)| + w)/tau` (L2 Theorem 2 part 3).
7. `pi` the route output at `B_out`: `M1` with a rational squared margin, or `M2` with the
   candidate list (L4 section 3).

The schema is finite: `K`, the decimal digits of `T`, the `s_k`, `t_lo`, `t_hi`, `f`, the box
endpoints and `u'` are finitely many rationals; `pi` is a label plus finitely many candidate
indices (at most three pairs). The program checks the schema's arity and finiteness (program
section 2).

**Why the schema must read the true flow.** Items 2 and 4 are an enclosure that **contains the
true orbit**: item 2 is L1's Theorem 2 (a success encloses the orbit of every state in `Z_0`,
hence of `X`), and item 4 is a7's sound interval-Newton bracket, sound only on an enclosure that
contains `X`. If item 2 were an interval evaluation of a numerical trajectory with no a-priori
containments, item 4 could bracket a crossing the true orbit does not have and item 6 could accept
a launch state `X` never reaches. Section 7 makes this a checked model.

## 3. L-sound: accept implies the conclusion (hand proof, all quantifiers)

**Theorem (L-sound).** Let `z_in` be an admitted inward crossing of the true orbit `X`, and let a
checker accept the certificate `C` of section 2, whose `Z_0` contains `X(t_in) = z_in`. Then the
conclusion of Class L holds.

*Proof.* Compute relative time from `t_in`, so `t_in = 0` and `X(0) = z_in`.

1. *Enclosure (item 2).* L1's engine is run with initial box `Z_0 ∋ z_in`, internal floor `f`, and
   horizon `T`. By L1 Theorem 2, a success means the true orbit of every state of `Z_0` — in
   particular `X` — exists on `[0, T]`, stays in the accepted box at every step, and keeps every
   gap `>= lower_k >= f`. This is J-L1, J-floor. So `X` is enclosed on `[0, T]`. ∎ step 1
2. *The crossing, and it is the next one (item 4).* The interval-Newton step certifies, inside the
   enclosure: `rho < 0` on `(0, t_lo]`, `rho(t_lo) < 0`, `rho(t_hi) >= 0`, and `rho_dot >= tau > 0`
   on `[t_lo, t_hi]` (a7 section 4, step 1; correctness by a7 Theorem 2, conditional on a7's J2).
   Because the enclosure contains `X` (step 1), these are facts about the true function
   `s -> rho(X(s))`. That function is negative on `(0, t_lo]` and strictly increasing on
   `[t_lo, t_hi]` (slope `>= tau > 0`), so it has exactly one zero `t* in (t_lo, t_hi]`, and
   `rho(X(s)) < 0` for `s in (0, t*)`. Hence `t*` is the **first** zero of `rho` after `0`, and
   `rho_dot(X(t*)) >= tau > 0`, so the crossing is outward. The next outward crossing of `X`
   after `0` is therefore `t*`; that is `t_out`, so `t* = t_out`. This is J-a7. ∎ step 2
3. *The launch box (item 5).* `X(t*) in B_out` because `B_out` is the enclosure of the crossing
   state, and `t*`, `X(t*)` depend continuously on the start box (implicit function theorem,
   J-a7). It gives part 2 with `[0, t*] = [0, t_out]`. ∎ step 3
4. *Admission (item 6).* `X(t*)` and the centre `c` of `B_out` both lie in the convex ball of
   radius `r` (L2 Theorem 2 part 2). By L2's box lemma (Lipschitz of `mu` with constant `L_j` on
   the ball), `mu(X(t*)) >= mu(c) - L_j r >= u' > 0` (item 6, J-L2). With `rho(X(t*)) = 0` this is
   `X(t*) in A_{u'}`: part 1. ∎ step 4
5. *Clearance (part 2).* On `[0, t_out] ⊆ [0, T]` every gap is `>= d` because `NOHIT(x, d)` holds
   on the domain; the engine's floor `f` separately gives `>= f`. Either reading gives part 2.
   ∎ step 5
6. *Label (part 3).* `pi = route(B_out)` is sound by L4 sections 2 to 3: if `pi = M1` the launch
   pair is strictly nearest at the true state (L4 `certificate_is_sound`); if `pi = M2` the
   launch pair is certified not nearest and the candidates listed. This is J-L4. ∎ step 6

Steps 1 to 6 are the sibling leaves' theorems, composed. No step is new and no `sorry` is
introduced. ∎

**Repair against the earlier reading.** The earlier leaf could prove only that `t*` was *an*
outward crossing, not the next one, because its item 3 certified `rho < 0` on `[0, t_lo]`, which
includes `t = 0` where `rho(z_in) = 0`. Item 4 above certifies `rho < 0` on `(0, t_lo]` and
`rho(t_lo) < 0`, which makes `t*` the first zero after `0` and hence `t_out`. The repair costs
nothing — the same enclosure test — and closes the earlier leaf's own open caveat.

## 4. The floor-decoupling: the strict-margin input is removable (new)

The earlier reading ran L1's engine at the internal floor `f = d`. L1 Theorem 4 (completeness)
then needs the true image to have gaps `>= g* > d = f`, i.e. a **strict gap margin over `d`**. But
`NOHIT` gives only `gaps >= d`, not `> d`. So the earlier E1 carried a strict-margin input that
the class-L antecedent does not supply.

**Theorem (floor-decoupling).** Let `f = d/2` (any rational in `(0, d)`). If `NOHIT(x, d)` holds,
then on every compact window `[0, T]` the true minimum gap is `>= d`, and `d > f` strictly. So the
completeness hypothesis `g* > f` of L1 Theorem 4 holds with `g* = d`, although `g* > d` need not.
Hence L1's engine, run at the internal floor `f < d`, succeeds for suitable parameters as soon as
`NOHIT` holds and the initial box is narrow enough — with **no strict margin over `d`**.

*Proof.* `NOHIT(x, d)` says every gap is `>= d` at every `t >= 0` (J-NOHIT), so the minimum over
the compact `[0, T]` is `>= d`. Choose `f = d/2`; then `f < d <= min gap on [0, T]`, so with
`g* = d` the strict inequality `g* > f` holds. L1 Theorem 4 now applies (its other hypothesis,
`w_0 <= eps(T)`, is met because the crossing box `Z_0` comes from an interval-Newton step whose
width can be refined below any positive `eps(T)`: a7 Theorem 2). ∎

The program checks the arithmetic: an orbit whose true gap over a step lies in `[1, 9/8]` (so
`NOHIT` at `d = 1`) is **rejected** at `f = 1` and **accepted** at `f = 1/2` on the same a-priori
box `[3/4, 9/8]` (program `the_floor_choice_...`), and the failure at `f = d` needs the a-priori
wrapping (program `without_the_a_priori_wrap_...`). So the strict-margin input is an artefact of
the floor choice, not of the orbit: **class L does not meet class E at the floor `d`.**

**What this changes.** The input list of L-exist loses one entry. It also removes a false coupling:
with `f = d`, class L's completeness would inherit the equality case `min gap = d` (class E,
undecidable by interval methods); with `f < d` it does not.

## 5. L-exist: the equivalence (new)

The certificate-producer is a dovetail. For `T = 1, 2, 3, ...`, for the internal floor `f` over a
fixed enumeration of rationals in `(0, d)`, for the engine parameters `(order p, hmax, hmin)` and
the width refinement of `Z_0`, and for the crossing bracket over a rational grid of `[0, T]`, it
builds the tuple of section 2 and checks it. Each candidate is checked in finitely many operations
(L1 Theorem 1, L2 section 9); the enumeration is countable; a valid certificate, if one exists, is
found at a finite index (program section 7).

**Theorem (L-exist, sharpened equivalence).** On the promise `X` (so `NOHIT` holds), for every
admitted inward crossing `z_in` whose true orbit has a next outward crossing at `t_out < infinity`,
a certificate `C(z_in)` of section 2 is accepted **iff** all three hold:

* **(E-engine) the validated enclosure converges.** For some `T >= t_out` and some internal floor
  `f < d`, L1's engine (Theorem 4) and the a7 event detection (J2) succeed. This is the textbook
  Taylor-model input; its constants `C, eps` are not derived (L1's named `sorry`). J-L1, J-a7.
* **(E3) the true launch is strictly admitted.** `mu(X(t_out)) > 0`. This is hypothesis (d) of
  `t1-invariant-set-induction` Theorem A (J-inv); it is the "target true" condition, not a
  consequence of the class-L antecedent (program section 4).
* **(E-pair) the launch pair is not exactly tied.** At `X(t_out)` the route is defined, i.e. the
  launch pair is not exactly equal in gap to the smallest other pair (L4 sections 3, 7; program
  section 5).

*Proof.*
* (⇐) Assume (E-engine), (E3), (E-pair). Take `f = d/2`, `T >= t_out`, and the enclosure from
  (E-engine); item 2 holds (and by section 4 `f = d/2` is admissible with no strict margin over
  `d`). Item 4 is the a7 bracket; item 5 the outward box `B_out`; its width shrinks with the
  parameters. By (E3) `mu(X(t_out)) > 0`; take `u' = mu(X(t_out))/2 > 0`. Since `mu` is `L_j`-
  Lipschitz and `|X(t_out) - c| <= r`, `mu(c) - L_j r >= mu(X(t_out)) - 2 L_j r`; so parameters
  with `2 L_j r <= mu(X(t_out))/2` make item 6's test pass (`r` shrinks with the parameters). By
  (E-pair) item 7 is M1 or M2. So the checker accepts: the `⇐`.
* (⇒) If `C` is accepted then L-sound (section 3) gives `mu(X(t_out)) >= u' > 0` ((E3)) and a route
  output ((E-pair)), and the engine in the certificate succeeded ((E-engine) with the tuple's own
  `f < d`). ∎

**What changed against the earlier input list.** The earlier leaf named four inputs `E1, E2, E3,
E4`. Here: `E1` and `E2` merge into `E-engine` (one textbook method); the strict-margin part of
`E1` is **removed** by the floor-decoupling (section 4); `E4`
(`next_launch_pair_is_the_s2_conclusion`) is **not** an input to class L at all — it is the
downstream handoff of the pair at the *next* launch after the compact phase (L4 section 9 item 1),
needed by S2, not by the certificate for the current launch, whose label is decided by `route` on
`B_out` (proved in L4). `E3` stays, and `E-pair` is new but is the same boundary L4 section 9 item
3 already isolates.

**This is the structural statement.** `E3` is exactly the invariance (d) of the S2 recursion
(`t1-invariant-set-induction`, section 2). So class L introduces **no obligation beyond** the
textbook engine and the invariance the recursion already assumes: class L is the one-step
increment of the S2 recursion. `E-pair` is removable from the core by allowing the route's third
output "undecided" to be the certificate's label (L4 gives the candidate list); it is kept here
because the ledger's handoff wants a decided pair.

## 6. The boundary: a precise obstruction

The equivalence of section 5 leaves a boundary, and it is exact.

1. **E-pair is an exact-tie boundary.** `route` certifies `M1` or `M2` only by a strict rational
   inequality on the squared-gap intervals; at an exact tie with the launch pair both strict tests
   fail and the output is "undecided". The program model (section 5 of the program) shows two
   squared intervals that share an endpoint leave both tests false, and a strict separation makes
   one true. The tie set is a codimension-1 analytic lamination (L4 section 7). No certificate of
   section 2 has a label there; a certificate with label "undecided" is sound but does not decide
   the pair.
2. **E3 = 0 is an exact-admission boundary.** At `mu(X(t_out)) = 0` the launch is on the boundary
   of `A`, not in `A_{u'}` for any `u' > 0`, so part 1 of the conclusion is false and **no** sound
   certificate can assert it. The program model (section 4 of the program) shows an orbit whose
   inward crossing is admitted (`mu = 1 > 0`) and whose floor holds throughout, but whose launch
   has `mu = -1 < 0`: admission at the crossing does not carry to the launch.

Both boundaries are **equality conditions**, so no sound interval method decides them (the same
equality obstruction as class E, `CORE-c3-p2`). Hence:

**Obstruction.** Class L as an *unconditional* statement over all admitted inward crossings is an
**open condition** on the orbit (its orbit-dependent part `E3 ∧ E-pair` is a conjunction of strict
inequalities), not a closed one. It holds on the open complement of the E-pair and E3-boundary
laminations, and it cannot be closed by any method that reads the orbit only through sound
interval enclosures. The parent T1's `S+` must carry the strictness at these boundaries, exactly
as it already carries class E. This is not a weakening: the ledger's admitted set `A` is open by
construction, and the promise reading excludes the boundary.

## 7. Why an enclosure of an approximating orbit is not enough (checked model)

The task's point is that the enclosure must be of the **true** flow. The program exhibits the
checked shadow (joined to the flow by J-L1, J-a7): a point enclosure of an approximating state
`1` passes a raw-margin test `1 >= 1/2` at a true state `0` that fails it (`0 < 1/2`); only a box
that **contains** the true state, inflated by `L_j w`, is sound (program section 6). The
section-crossing shadow (an approximating section function crossing where the true one is strictly
negative) is the same shape and is recorded in the earlier pass; it is omitted here and nothing
rests on it.

## 8. The infinite-trip case is class K, not class L

Class L produces a certificate for **one** transition (one admitted inward crossing to its next
outward launch). `S2.NEXT_LAUNCH` and `M1.REENTRY_LAUNCH` are the same one-step statement;
iterating the certificate gives each finite prefix. For an orbit with infinitely many returns
(STAY re-entries, SWINGING), **no finite** `k` covers all of them, and the infinite claim is not
a limit of the prefixes: it needs one margin and one constant set for every trip index, which is
class K (`m1o-no-summable-shortcut` refutes summing per-trip losses). So class L is exactly the
finite-transition content; the infinite part is K, and H is one route for part of K. This leaf
cuts class L into L-sound ∧ L-exist, as L3 does.

## 9. What this does for the T1 ledger

`S+(V_B)` contains the class-L rows `S2.NEXT_LAUNCH`, `M1.REENTRY_LAUNCH`; `S+(V_P)` contains
`P1.LAUNCH` (the verifier-ledger join: `S+(V_B) = L_B ∧ K ∧ Rt ∧ Z ∧ C_B`, `S+(V_P) = L_P ∧ E ∧
C_P`). This leaf supplies the **soundness** half of `L_B` and `L_P` (section 3) and sharpens the
**existence** half to `E-engine ∧ E3 ∧ E-pair` (section 5), with the strict-margin input removed
(section 4) and the S2 handoff input shown to belong to S2, not to L. So class L is discharged in
the `S+` reading **up to** `E-engine`, `E3`, `E-pair`, and not otherwise. It does not make `S(V)`
alone suffice (the `V_BAD` correction stands).

## 10. The H interface (named, not assumed)

Where class L's compact phase enters the **polar band**, the horizon `T` the dovetail must reach
is bounded by H's all-time diameter bound: H5, "exclude a crossing and convert binding to a radius
bound". **Interface I-L-H.** Given the H-fleet result `sup_n R_n < infinity` on the polar-band
family with the spin floor (H21 to H5), the transit `t_out` of an admitted inward crossing in that
regime is bounded by a computable function of the data, so the dovetail reaches it; without
I-L-H, `T` must come from the dwell bound or stay open. The existence half of class L inside the
polar band is therefore owned by the H fleet. This leaf does **not** prove, assume, edit or rest
on any `h-*`, `r3-*`, `h4-*` or `CORE-H-*` file, and does not prove I-L-H.

## 11. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-t-termination-ledger-l.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-ledger-l.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-ledger-l.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-ledger-l.chem.py
```

Recorded exactly:

* `uv run chemlean`: `not finished (14 theorems; resting 2 on sorry)`, exit 0, no false theorem,
  no error.
* `uv run chemlean --sorries`: lists exactly two, `class_L_next_launch_admitted` and
  `class_L_is_reduced_to_engine_and_strict_admission_not_closed`.
* `uv run ruff check`: `All checks passed!`; `uv run ruff format --check`: `1 file already
  formatted`.

The twelve `sorry`-free theorems are the row bookkeeping, the schema finiteness, the engine-
enclosure model, the floor-choice model and its no-wrap companion, the strict-margin-from-NOHIT
arithmetic, the Lipschitz admission model, the E3-independence model, the launch-pair-tie model,
the approximating-state model, the dovetail horizon model, and the vacuity model. Every number is
an exact `Fraction`; no float run.

`--sorries` on `general_theorem.chem.py` was **not** run: no chemlean file and no old leaf was
edited, and the full suite belongs to the final judge.

## 12. Verdict

**reduced.** Class L is cut into L-sound (proved here by composition, no new `sorry`, with the
next-crossing caveat repaired) and L-exist (the equivalence `E-engine ∧ E3 ∧ E-pair`, section 5).
The new content of this pass: (i) the **floor-decoupling** (section 4) removes the strict-margin
input the earlier reading imported, so class L does not meet class E at the floor `d`; (ii) the
input list drops from four to three, with the S2 handoff input shown to belong to S2; (iii) the
**precise obstruction** (section 6): class L is an open condition, not a closed one, and its
boundary is two equality sets no interval method decides. `E-engine` is textbook (the same `sorry`
L1 carries) and `E3` is the carried invariance of the S2 recursion; `E-pair` is the launch-pair
non-tie. No node closes, no rational start is decided, and no claim is weakened.
