# b4-t-termination-ledger-c (v2): class C, attacked

Group **t-termination**, strategy "T1 soundness ledger and clearance". Covers inventory residual
**t-termination-r9** (the `r1-r9` line of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10: "total
method; soundness S+; ledger classes L, K, Rt, Z, E, W, C"). Class C is the clearance obligation
the total reading adds: inside each accepting verifier `V`, `NOHIT(x, d)` for all `t >= 0`. The
five rows are `S1.TRUE_ORBIT`, `S2.FLOOR_TAIL`, `R.FLOOR_UNIFORM`, `M0.FLOOR_TAIL`, `P3.FLOOR_TAIL`
of [t1-hypothesis-ledger](t1-hypothesis-ledger.md) section 6. Program:
[b4-t-termination-ledger-c.chem.py](b4-t-termination-ledger-c.chem.py).

**Status: reduced. `strict_closed = false`.** This **v2 supersedes v1** of these two files and does
**not** repeat its reduction. v1 cut the five rows into "three analytic inputs" and called the tail
one "the compact-tail spin floor `NB(d, S1)`". v2 attacks that and reaches the repo's named open
statements:

* **R1.** The tail "reduction to a spin floor" is an **equivalence, not a reduction.** At a passage
  the true gap **is** the osculating periapse `rho = s^2 / (kappa (1 + e))`, a function of the pair
  spin `s` alone; so the gap floor **is** a statement about `s`, and any constant spin floor differs
  from the exact threshold by at most `sqrt 2`. A change of variable on the same scalar is not a
  smaller obligation. (Program proves both directions and a finite sandwich model.)
* **R2.** Class C's **tail is the class-Z row**, one engine. `S2.FLOOR_TAIL`, `M0.FLOOR_TAIL`,
  `R.FLOOR_UNIFORM` are the `gmin >= d` half and `M0.RADIUS_ALL_TIME` (class Z) the `R <= S1` half
  of the **same** S2(b) totality statement `NB(d, S1)`. So class C's tail adds no input separate
  from class Z; by the repo's pivot leaf the totality of that one row is **Statement P**.
* **R3.** v1's "C is an all-time `Pi_1` obligation that no finite prefix decides" merges two
  readings. C's **soundness** (`accept => NOHIT`) is the finite certificate implication (proved
  here on a model); only the **existence** of an all-time certificate is open, and that existence
  is the row of R2.

Kept from v1, unchanged in substance: the class-C data and split; that C cannot be dropped (the
Euler start, `V_BAD`); the `NOHIT` convention and the grazing floor at the limiting periapse `= d`;
the S1 true-orbit bridge; the P3 equality-face obstruction (the P2 obstruction transferred).

It **does not** prove `NOHIT` for any non-homographic rational start. No row closes, no rational
start is decided either way. It explicitly does **not** repeat v1's reading that `S(V)` alone
suffices.

## Joins made by reading, and sources

Joins no program checks (each used once, where stated):

* **J-C-ROW.** The five rows, their classes and the four-to-`V_B`/one-to-`V_P`/zero-to-`V_O` split
  are my reading of `t1-hypothesis-ledger.md` sections 5-6 and of
  [b4-x-integration-verifier-ledger](b4-x-integration-verifier-ledger.md) sections 2-4. The program
  re-checks the shape only.
* **J-C-NOHIT.** `NOHIT(x, d)` is `r12, r13, r23 >= d` for all `t >= 0` (`the_end_state.chem.py`
  line 11, read through `t1-hypothesis-ledger` J3). Equality at `d` is allowed; only a strict dip
  below `d` is a hit.
* **J-C-APSE.** At a passage (a minimum of the inner gap) the true distance equals the osculating
  periapse `rho = a(1 - e) = s^2 / (kappa (1 + e))`, `kappa = G (m_i + m_j)`
  (`p3-limit-periapse-equality` Lemma 1, read). Section 3 rests on it; the program proves only the
  scalar consequences.
* **J-C-TAIL.** `S2.FLOOR_TAIL = M0.FLOOR_TAIL = NB(d, S1)`, and `M0.RADIUS_ALL_TIME` (class Z) is
  the other half of that same `NB(d, S1)` (`b4-t-termination-ledger-z` section 5;
  `b4-s2-tail-b4-finite-m0-ledger-join` section 5). Section 4 re-checks the shape.
* **J-C-P.** The totality of the S2(b) row `NB(d, S1)` is Statement P: `Dec_K <=> P`, and under
  C3* a rational non-homographic member of the floored-bounded set `R(d, S1)` has no class-K
  certificate (`b4-s2-tail-b4-algebraic-statement-p-pivot` Theorems 2.1, 4.1 and Corollary 7.1,
  read). Quoted, not re-proved.
* **J-C-P3.** The P3 clearance verdict (the sign of the first non-vanishing averaged coefficient of
  `rho(t) - d`) and the equality-face separation are `b4-a-admission-p3-limit-clearance-total`
  (III.1-III.5, J-G) and `p3-limit-periapse-equality`. The program checks the exact scalar
  arithmetic only.
* **J-C-FLOW.** The true orbit is a curve; the osculating periapse `rho(t) <= r(t)` at every time
  (the smaller apsis). The far-body reverse triangle is `s1-far-gaps-and-pair-identity` (read).
* **J-C-H.** The H interface (section 10). Only the interface is stated; the dependency is left to
  the separate H fleet, and no H result is assumed.

Sources, with read status:

| Source | Status |
| --- | --- |
| `LEAF_B.md`; `CONTINUE.md`; `B-NONH-AUDIT.md` section 10 | read in full |
| `t1-hypothesis-ledger.md` (section 6 class C); `b4-x-integration-verifier-ledger.md` | read in full |
| `CORE-c4-t3.md`; `CORE-c5-s2tail.md` | read in full |
| `b4-t-termination-ledger-z.md`; `b4-t-termination-ledger-z.chem.py` | read in full |
| `b4-s2-tail-b4-algebraic-statement-p-pivot.md` (Theorems 2.1, 3.1-4.1, Cor 7.1) | read in full |
| `b4-a-admission-p3-limit-clearance-total.md`; `p3-limit-periapse-equality.md` | read in full |
| `m0-tail-spin-floor.md`; `s1-far-gaps-and-pair-identity.md`; `m0-pair-floor-from-spin` (via the above) | read |
| v1 of this file (`b4-t-termination-ledger-c.md`) | read; superseded and its framing corrected here |
| C3*, J1-J7 of the pivot (Liouville, BCR, Moeckel, Herman, Fejoz); notes 41, 101, 132, 178, 182; GMPS, Zhao | **quoted, not read**; they sit inside the carrying leaves as named `sorry`s. Nothing here rests on their wording |
| the 16 `c4-t3-*` leaves | **headers/status only** (section 11); they concern T3 coverage, a separate node |

No float run is used. Every number in the program is an exact `Fraction` or an integer.

## 1. The lemma, and what v1 claimed

Fix `G = 1`, exact rational masses, an exact rational start `x`, hit distance `d > 0`, energy
`E(x) < 0`. Write `gmin(t)` for the least of the three gaps. Two readings of the ledger
(`t1-hypothesis-ledger` section 1):

* `S(V)`: for every `x` in the promise `X_0 = {E < 0, NOHIT(d), no positive-speed escape}` and
  every witness `w`, `V(x, w) = accept(k)` implies kind `k`.
* `C(V)`: for every exact `x` with `E < 0` and every `w`, `V(x, w) = accept(k)` implies `x in X_0`,
  i.e. `gmin(t) >= d` for all `t >= 0` and no positive-speed escape. `S+(V) = S(V) and C(V)`.

**Class C (clearance, total reading).** For each composite verifier `V`, prove `C(V)`. The five
composite-lossless rows split `V_B` / `V_P` / `V_O` as four / one / zero (J-C-ROW). v1's claim was
that the five rows reduce to three analytic inputs, the tail one being "the compact-tail spin floor
`NB(d, S1)`". Sections 3 to 5 refute that framing.

## 2. The class-C data (kept from v1)

The program re-derives: class C is exactly the five rows; they are exactly the rows OPEN under the
total reading but not under the promise reading, splitting into four promise-DOM rows plus the one
promise-DROP row `S1.TRUE_ORBIT`; the split over `V_B/V_P/V_O` is four / one / zero; the thirteen
components partition the 40 rows (`class_C_owns_exactly_the_five_clearance_rows...`,
`the_clearance_rows_split_four_to_v_b_one_to_v_p_and_none_to_v_o`).

**No positive-speed escape for `V_P`.** For `V_B` (`STAY`) and `V_O` (`SWINGING`) the exclusion of
a positive-speed escape is part of the kind definition. For `V_P` (`PARTING`) it is node P2's
content (`negative_energy_tree` 4.3), carried by class E, not by C. So `C(V_P)` as class C is the
floor row `P3.FLOOR_TAIL`; the escape-exclusion is inherited from E.

## 3. R1: the tail "reduction to a spin floor" is an equivalence, not a reduction

v1 (J-C-TAIL) reduced the three tail clearance rows to a **pair spin floor** `|ell_P(t)| >= sigma_0`.
But by J-C-APSE the gap at a passage **is**

    rho = s^2 / (kappa (1 + e)),   kappa = G (m_i + m_j),   s = pair specific angular momentum,

so `gap >= d` at a passage is *identically* `s^2 >= d kappa (1 + e)` — a statement about the same
scalar `s`. Replacing the gap floor by a spin floor changes the variable, not the quantity.

**Theorem 3.1 (sandwich), proved by the program.** For a bound pair (`0 <= e <= 1`, `kappa > 0`),

    s^2 / (2 kappa)  <=  rho = s^2 / (kappa (1 + e))  <=  s^2 / kappa.

**Theorem 3.2 (spin floor `=>` gap floor), proved by the program.**
`0 <= e <= 1` and `s^2 >= 2 d kappa` give `rho = s^2/(kappa(1+e)) >= d`. So `|s| >= sqrt(2 d kappa)`
certifies `NOHIT` on the tail — v1's reduction, one direction.

**Theorem 3.3 (gap floor `=>` spin floor), proved by the program.** If a passage has gap
`rho >= d` and (J-C-APSE) `rho = s^2/(kappa(1+e))`, then `s^2 = rho kappa (1+e) >= d kappa`, i.e.
`|s| >= sqrt(d kappa)`.

So the tail gap floor and the tail spin floor are the **same scalar condition at two constants
within a factor `sqrt 2`** (`sqrt(d kappa)` and `sqrt(2 d kappa)`). The program's finite sandwich
model (grid of `(s^2, e)`, `kappa = d = 1`) checks that the upper spin threshold implies the gap
floor, the gap floor implies the lower spin threshold, and each pass threshold `d kappa (1+e)` sits
in `[d kappa, 2 d kappa]` (`the_tail_spin_floor_and_the_tail_gap_floor_are_the_same_condition`).

**Conclusion (refutes v1's framing).** v1's tail step is **refuted as a reduction**. It restates the
row up to a factor two in the floor constant; it introduces no certificate class, no smaller object
and no new tool. This is the same shape as the sibling leaf's refutation of its own v1
(`b4-t-termination-ledger-z` section 2: a "reduction" to a statement that holds for every confined
orbit and fails for every other).

## 4. R2: class C's tail is the class-Z row, one engine `NB(d, S1)`

The S2(b) engine (no later launch) must deliver, for all `t >= t0`, `gmin >= d` **and** `R <= S1`.
That is the single statement

    NB(d, S1):   gmin >= d  and  R <= S1   for all t >= t0.

Its two halves are ledger rows: the `gmin >= d` half is the floor rows `S2.FLOOR_TAIL`,
`M0.FLOOR_TAIL`, `R.FLOOR_UNIFORM` (class C); the `R <= S1` half is `M0.RADIUS_ALL_TIME` (class Z).

**Theorem 4.1 (one engine), proved by the program.** The four rows partition into those two halves
(`the_three_tail_clearance_rows_and_the_class_z_row_are_the_two_halves_of_one_engine`). So class C's
tail and class Z are **not two inputs**; they are the floor and the confinement halves of the one
S2(b) engine statement.

**Consequence (J-C-P, quoted).** The repo's pivot leaf proves `Dec_K <=> P` under C3*, i.e. the
totality of the S2(b) row `NB(d, S1)` is **Statement P** (`R(d, S1) ∩ Q^8 ⊆ H`: every rational
floored-and-bounded start is homographic), and (Corollary 7.1) under C3* a rational non-homographic
member of `R(d, S1)` has **no** class-K certificate. So class C's tail cannot be closed without
settling P, and R1 shows the "spin floor" restatement does not touch it. This is the honest reading:
class C's tail is exactly the repo's single named open S2(b) core.

## 5. R3: soundness is provable; existence is the open core

v1's section 2 argued "C is an all-time `Pi_1` obligation; a finite prefix cannot decide it". That
is a statement about the **existence** of an all-time certificate, not about C's soundness.

* **Soundness half (provable).** If `V` accepts only after checking a forward-invariant floored set
  `A` (`K1`/`K2`/`K3` of the pivot leaf), then `accept => NOHIT` is the certificate implication:
  `A` floored, `f(A) ⊆ A`, `x0 in A` `=>` the orbit of `x0` stays floored. **Theorem 5.1**, proved
  by the program on a finite model (four states, every map, every subset): the implication holds
  exhaustively (`a_forward_invariant_floored_set_certifies_nohit_so_the_soundness_half_of_C_is_finite`).
* **Existence half (open).** For the specific `V` whose components do **not** yet supply such a
  certificate, `C(V)` is not discharged; and by section 4 the missing object is the certificate
  whose existence is Statement P.

**Theorem 5.2 (finite-read obstruction), proved by the program.** Two gap models agree at all 33
exact samples `k/4` on `[0, 8]` and separate after (`1/2 < d`), so a certificate whose soundness
rests on finitely many exact reads is not both sound and complete
(`no_finite_prefix_read_decides_the_tail_row_an_existence_obstruction`). This is an obstruction to
**supplying** an all-time certificate (existence, T3), exactly as in class Z.

**Conclusion (corrects v1).** v1's section-2 theorem is real but is an **existence** obstruction;
it does not show C's soundness is open, and it does not show C needs a *new* analytic input. C's
soundness is finite (5.1); C's open content is the existence row of section 4.

## 6. C cannot be dropped: `S(V)` alone is not enough (kept from v1, Lemma 4)

**Theorem 6.1, proved by the program.** The Euler start: masses `1, 1, 1` at `-1, 0, 1`, at rest,
`G = 1`, `d = 1/1000`. Squared gaps `1, 4, 1` (all above `d^2`); centre `0`, at rest; `E = -5/2 <
0`; each acceleration `-(5/4)` times the place (pull `lambda = 5/4`). So it is exact, rational,
collinear, central with `E < 0`.

**Theorem 6.2, proved by the program.** `V_BAD` accepts `STAY` iff every place and velocity is
collinear with the first two places; the Euler start qualifies, so `V_BAD` accepts it. `S(V_BAD)`
holds vacuously (every start it accepts is collinear with `E < 0`, hence collides). By hand
(J-C-FLOW): `rho` falls from `1` with `rho'^2 = 2 lambda (1/rho - 1) >= 2 lambda (1 - rho)`, so the
fall time from `1` to any `r in (0,1)` has square `2/lambda = 8/5 < 4`; the smallest gap passes `d`
before `t = 2`. So the Euler start hits. Hence `accept` does not imply `NOHIT`: C is a separate
obligation that S(V) hides. Conversely, with `S+(V_j)` for every `j` and sound hit/escape searches,
every answer a dovetailer gives is true, so `S+(V_j) = S(V_j) and C(V_j)` is exactly what T1
supplies. The five floor rows are **not** DOM: reclassifying them as domain facts makes C vacuous
and readmits `V_BAD` (`b4-x-integration-verifier-ledger` section 5).

## 7. The `NOHIT` convention and the grazing floor (kept from v1)

**Theorem 7.1, proved by the program.** `NOHIT = gaps >= d`: a sequence reaching `d - 1/(k+1)` is a
hit; a sequence identically `d` is `NOHIT`; a sequence at `d + 1/(k+1)` is `NOHIT` and strictly
above. So equality at `d` is allowed and a hit needs a strict dip below it (J-C-NOHIT).

**Theorem 7.2, proved by the program.** The grazing model `g_k = 1 + 1/(k+1)`: every gap is
strictly above `d = 1`, the gaps fall to `d`, and the infimum is `d`, not attained. This is the
exact shape of the P3 case: **the binary left by a zero-speed leaver when its limiting periapse
equals `d`**. It is a genuine floor, not a gap; the case needs an exact verdict on which side the
limit sits (section 9), not a wider floor.

## 8. The S1.TRUE_ORBIT bridge (kept from v1)

**Theorem 8.1, proved by the program.** At every time the osculating distance equals the true inner
distance `r(t)`, and the osculating periapse `rho(t)` is the smaller apsis, so `rho(t) <= r(t)`.
Hence if the S1 analysis bounds `rho(t) >= d`, the true inner gap is `r(t) = rho(t) + slack >= d`.
This is the one step `S1.TRUE_ORBIT` adds over the osculating floor; its input is a bound `r_max` on
the inner separation over the leg (`s1-far-gaps-and-pair-identity`, "What remains"), a
**bounded-window** quantity. So S1 is the one clearance row that is **not** committed to the
all-time tail core of section 4; it is a T2-type (finite-window) input, not part of the P core.

## 9. The P3.FLOOR_TAIL obstruction (kept and sharpened)

**Theorem 9.1, proved by the program.** At `rho_inf = d` the limit ellipse has `d` as its near
turning point: `eps_inf d^2 + m d - S_inf/2 = 0` and `d < a_inf` (J-C-P3). At the exact datum
`(m, d, eps_inf, a_inf, S_inf) = (2, 1/2, -1/2, 2, 7/4)` this is `0`, and `1/2 < 2 = a_inf`.

**Theorem 9.2, proved by the program.** Off the face the verdict is the sign of the first
non-vanishing averaged coefficient (a strictly-below model is a hit, a grazing model is a floor);
**on** the face, `|s_inf|^2 = m d (2 - d/a_inf)` is one scalar equation on a computable real, so by
the same argument as P2 (`c3-p2-s2-l1`) the face is decidable by a robust method **iff a computable
separation exists** (J-C-P3, `b4-a-admission-p3-limit-clearance-total` III.5). So `P3.FLOOR_TAIL`
is not a new obstruction: it is the **P2 separation obstruction transferred** to the scalar
`S_inf`. Off the face the verdict is decided; the face is the residual.

## 10. The join, and the H interface

**Join into the total ledger.** v1's join is kept: `C(V_B)` is the conjunction of its four clearance
rows, `C(V_P)` is `P3.FLOOR_TAIL`, `C(V_O)` is empty; with `b4-x-integration-verifier-ledger`
section 4, `S+(V_B) = L_B ∧ K ∧ Rt ∧ Z ∧ C_B`. Sections 3 to 5 sharpen this: `C_B`'s three tail
rows are the class-Z row (one engine `NB(d, S1)`), and its fourth row `S1.TRUE_ORBIT` is a
finite-window input. So

    C  <=  (S1: the bounded-window inner-separation bound r_max)
        ∧  (S2/M0/R AND class Z: the one row NB(d, S1), whose totality is Statement P)
        ∧  (P3: a computable separation at the equality face rho_inf = d, the P2 obstruction).

**H interface (named, not assumed).** Where the tail floor inside the **polar band** (the H family)
is what H's invariant circle would supply: H43/H5, "obtain a separating invariant circle; exclude a
crossing and convert binding to a radius bound". **Interface I-C-H.** Given the H-fleet result that
the polar-band family has a forward-invariant set inside `{gaps >= d, R <= S1}`, the tail floor
`NB(d, S1)` holds there; without it, the band stays open. This leaf states the interface and leaves
the dependency to the H fleet; it proves no part of H.

## 11. What is shown, and what is not

Shown by the program (19 theorems; 3 named sorries; 4 on `given`; no float):

* the class-C data: the five rows, the promise-vs-total flip, the 4/1/0 split, the partition
  (section 2);
* **R1**: the sandwich `s^2/(2 kappa) <= rho <= s^2/kappa`; both floor directions; the finite
  sandwich model (section 3);
* **R2**: the four tail rows partition into the two halves of `NB(d, S1)` (section 4);
* **R3**: the certificate implication on a finite model; the finite-read obstruction (section 5);
* kept: the Euler start; `V_BAD`; the `NOHIT` convention; the grazing floor; the S1 bridge; the P3
  turning-point equation and the P3/P2 obstruction shape (sections 6-9).

By hand, the joins J-C-ROW, J-C-NOHIT, J-C-APSE, J-C-TAIL, J-C-P, J-C-P3, J-C-FLOW, J-C-H: the
readings of the sibling leaves; the join of each model to the flow; the fall integral of section 6.

**Not shown.** `NOHIT` for any non-homographic rational start. The tail core `NB(d, S1)` (Statement
P under C3*) is not proved; the P3 equality-face separation is not proved; the S1 inner-separation
bound `r_max` is not derived here. No node closes, and no rational start is decided either way. The
16 `c4-t3-*` leaves, read by header only, concern T3 **coverage** (existence of a certificate for
each input), a separate node; class C is the **soundness** side, and R3 shows the two nest rather
than coincide: C's soundness is finite, its existence is T3.

## 12. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-t-termination-ledger-c.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-ledger-c.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-ledger-c.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-ledger-c.chem.py
```

Results, recorded exactly:

* `uv run chemlean`: exit 0, prints the `@main` lines, and
  `not finished (19 theorems; resting 3 on sorry, 4 on assumptions)`; no false theorem, no error.
* `uv run chemlean --sorries`: lists exactly three,
  `the_class_c_tail_is_the_repo_open_core_NB_d_S1_with_the_class_K_obstruction`,
  `the_p3_equality_face_separation_is_the_other_open_input`, and
  `class_C_is_reframed_and_pinned_this_leaf_is_not_a_closure`.
* `uv run chemlean --evidence`: 11 theorems rest on nothing but their own numbers.
* `uv run ruff check`: `All checks passed!`; `uv run ruff format --check`: already formatted.

`--sorries` on `general_theorem.chem.py` was **not** run: no chemlean file and no old leaf was
edited, and the full suite belongs to the final judge. No file outside this stem was written;
nothing was committed.

## 13. Verdict

**reduced.** Class C (the five clearance rows) is one all-time `Pi_1` obligation, `NOHIT` for the
true flow, that the promise reading `S(V)` hides and that `V_BAD` shows cannot be dropped. v2
attacks v1's framing three ways: **R1** shows the "reduction to a spin floor" is an equivalence (the
gap at a passage *is* a function of the pair spin), not a reduction; **R2** shows class C's tail is
the class-Z row, one engine `NB(d, S1)` whose totality is the named open Statement P; **R3**
separates C's provable soundness (a finite certificate implication) from its open existence (the
row = T3, the finite-read obstruction). The remaining content is the single S2(b) tail core
(Statement P under C3*) plus the P3 equality-face separation (the P2 obstruction transferred); the
S1 row is a bounded-window input. No node closes; `strict_closed = false`.
