# b4-t-termination-c4-herman-s1: the Herman reduction, sharpened

Serves core problem c4-t3 (node T3 of `LEAF_B.md`, coverage of every rational input),
strategy S1 (the Herman reduction, leaves `c4-t3-s1-l1..l5`). Program:
[b4-t-termination-c4-herman-s1.chem.py](b4-t-termination-c4-herman-s1.chem.py)
(`uv run chemlean FILE` passes with no false claim, exit 0; `--sorries`: 22 theorems, 8 rest
on a sorry, the rest are exact and pass; `ruff check` and `ruff format --check` clean).

## Status

**proved-conditional.** The reduction is a proved one-way implication whose hypotheses are
named; it is **not** closed, it does **not** decide T3, and it may be vacuous. This second
pass adds the following, and corrects three things the first pass had wrong or over-cautious.

Settled here (proved, or proved from named joins):

1. **Theorem E, the equivalence (new).** Under IM(V), the first pass's hypothesis
   `Her_Ret(V)` ("`Omega(V)` meets `Ret(V)` in empty interior") is **exactly** the statement
   "`Ret(V)` has empty interior in `V`". So the reduction's single dynamical hypothesis is a
   statement about the returning set alone, with no reference to the non-wandering set. The
   logic is checked exhaustively over finite topologies (program item 2).
2. **Theorem R'', the sharp reduction (new form).** A box-and-variety witness that accepts a
   rational start `x` of kind B or O, through an open piece of its intrinsic variety `V_x`,
   with `IM(V_x)`, forces `Herman(V_x)` to fail. Equivalently: **acceptance forces an open
   set of `V_x` to lie in `Omega(V_x)`.** The only dynamical input is `Herman(V_x)` (or its
   weakening, `Ret(V_x)` with empty interior). The engine is Lemma R, reused from `l5`.
3. **J2' is redundant (correction).** The first pass carried `J2'` ("the answer set returns
   to a collision-free compact") as a separate sorry. It is not separate: a B or O
   certificate already gives an open piece of the **kind** (`t2` Theorem 5 / Corollary 3.1,
   read as a statement), and B and O lie in `Ret` by their definitions. So the return
   property is automatic for both kinds, and the sorry is dropped.
4. **J-ADM is the wrong target (correction).** "Every level of all first integrals is
   admissible" (carries IM) is **neither necessary nor sufficient**. Not necessary: the
   reduction needs IM only on `M_full`, which is a theorem planar non-Euler. Not sufficient:
   a periodic orbit carries IM and has `Omega = V`, so `Herman` fails there (program item 7).
   The right single hypothesis is `Herman(V_x)`, equivalently `Ret(V_x)` nowhere dense.
5. **(Z) `mu(P_d) = 0` is not used; `Q_fl` is insufficient (confirmations).** The reduction
   runs through the kind, so no null-set premise on the parabolic set is needed; and `Q_fl`
   (bounded floored pieces have empty interior) bounds only bounded pieces, while the
   hypothesis is about the whole non-wandering set, so it is a strictly weaker necessary
   condition.
6. **New exact arithmetic.** For equal masses the two planar critical values are
   `kappa_Euler = 25/4` and `kappa_Lagrange = 9/2`, **distinct**, so the Euler critical level
   is genuinely an Euler level. Each critical level carries an explicit rational start: Euler
   `E = -1, c = 5/2, E c^2 = -25/4`; Lagrange `E = -121/450, c = 45/11, E c^2 = -9/2`. Both
   checked exactly.

What is **not** done: the reduction is not proved (its hypothesis `Herman(V_x)` is open), it
does not decide T3, it does not decide whether it is vacuous, and it covers only kinds B and
O, not P.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J-L.** Liouville: the flow keeps the level's Liouville measure. Textbook, recalled,
  **not read**.
* **J-B.** Baire: an open subset of a manifold is a Baire space. Textbook, **not read**.
* **J-F.** ODE facts: the flow is a local diffeomorphism, injective, and a forward solution
  staying in a compact set away from collision exists for all time. Textbook, **not read**.
* **J-S.** Speed bound on `gap >= d/2`: all speeds are at most `sqrt(2 s /(d m_min))`,
  `s = m12 + m13 + m23`. Hand (`l5` section 2).
* **J-K.** Kinds B, P, O and the promise set `X` (E < 0, no hit, no positive-speed escape),
  with `B ⊔ P ⊔ O = X`. Read (`r2-g9-t3-chazy-partition`, `c4-t3-s1-l2`).
* **J-T.** t2 Theorem 5(b) / Corollary 3.1, read as a statement and not re-audited: a
  certificate with `Phi_t(x) in int Y` gives a relatively open neighbourhood of `x`, in the
  intrinsic variety `V_x`, inside the **kind** of `x`. This is what makes J2' redundant.
* **J-M.** `Ret(V) ⊇ B ∪ O` on `NOHIT(d)`: B has bounded size, O has `liminf size < infinity`,
  and `1/gap <= 1/d`. Hand, immediate from J-K.
* **J-H.** The reparametrisation: a time change by `phi > 0` continuous on compacta keeps
  the non-wandering conclusion. Hand (section 4 of `l5`). Herman's own `phi` is **not read**;
  only `phi > 0` continuous enters.

| Source | Status |
| --- | --- |
| `c4-t3-s1-l1`, `l2`, `l3`, `l4`, `l5` (.md and programs), `CORE-c4-t3.md` | **read** |
| `t2-finite-checkability-of-witnesses.md` Theorems 5, 7, 8, Corollary 3.1 | **read** (statements) |
| `r2-g9-t3-chazy-partition.md`, `r2-g9-t3-rational-points-on-thin-sets.md` | **read** |
| Herman, ICM 1998, Doc. Math. Extra Vol. II 797-808, section 7 | **quoted, not read.** Only the name of the question is used. |
| Liouville, Baire, the escape lemma, the Morse lemma | textbook, **not read** |
| Moeckel (Euler non-degeneracy); Bruns; Julliard-Tosel | **not read**; named only. Nothing rests on them. |

No float run is used. Every number in the program is an exact `Fraction`.

## 1. Setting

Planar (and spatial) three bodies, `G = 1`, positive masses, `E < 0`, centre of mass and total
momentum removed. `P` is the collision-free phase space. `H` is the energy, `J` the angular
momentum (scalar in the plane). `M_full` is the joint level of all classical integrals
(energy, momentum, centre of mass, angular momentum). For a start `x`, `V_x` is the real
Zariski closure of its orbit (the intrinsic invariant variety, the smallest invariant real
algebraic set through `x`). `gap(y)` is the least pair distance, `size(y)` the largest.

* **Ret(V).** The `y` in `V` whose forward orbit exists for all `t >= 0` and satisfies
  `liminf_t (size + 1/gap)(Phi_t y) < infinity`. On `NOHIT(d)`, `B ∪ O ⊆ Ret` (J-M).
* **IM(V).** `V` carries a Borel measure `mu`, invariant under the flow, positive on every
  non-empty relatively open subset of a relatively open dense smooth part `V°`, and finite on
  every compact piece `C_S = {y in V : gap >= d, size <= S}`.
* **Omega(V).** The non-wandering set of the flow restricted to `V`.
* **Herman(V).** `Omega(V)` has empty interior in `V`.
* **Her_Ret(V).** `Omega(V)` meets `Ret(V)` in a set of empty interior in `V`.

## 2. The engine: an open piece of B or O is non-wandering

**Lemma R (reused from `l5` section 3, read; `l1`/`l2` prove the B and O halves separately).**
Let `V` carry IM. Let `W` be non-empty, relatively open in `V`, with `W ⊆ NOHIT(d)` and
`liminf_t (size + 1/gap)(Phi_t y) < infinity` for every `y` in `W`. Then `W ⊆ Omega(V)`.

*Proof (sketch; the full hand proof is `l5` section 3, read).* Discretise to `T = Phi_1`,
which is injective and keeps `mu`. On `gap >= d/2` the speed is bounded (J-S), so `size` is
Lipschitz and each return of a point of `W` to a compact piece gives a visit of `T^n(W)` to a
compact `C_S`. `W` is covered by the sets `A_S` of points visiting `C_S` infinitely often, so
some `A_S` has positive `mu` (IM, positive on opens). The first-return map to `C_S` is
injective, keeps `mu`, and lives on the finite-measure set `C_S`; a Poincare pigeonhole gives
returns at arbitrarily large times, so `W ⊆ Omega(V)`. The counting step (a wandering set has
bounded image multiplicity) is checked exhaustively in the program, item 1. []

**Where IM is used.** Only through (a) positive mass of open pieces, (b) finite mass of `C_S`.
Both are dropped in Theorem B below. No `E < 0` is used beyond the speed bound.

**Theorem B (IM is needed; `l5` section 4, program items 3).** Two exact counterexamples. On
the invariant line `{q = 0}` of `H = pq`, the flow is `p -> p e^{-t}`, and the bounded open
arc `(1, 2)` never returns (the halving map, exact for `n <= 200`). On the pendulum separatrix
`{p^2/2 - cos q = 1}`, an invariant real algebraic variety, the branch `p = 2 cos(q/2)` is a
bounded arc that runs to the saddle and never returns (`q' = 2 cos(q/2) > 0`). Each has a
bounded relatively open piece that is entirely wandering and carries no invariant measure
finite on compacts. So the task's first item — IM is required — is correct and sharp.

**Theorem A (first pass's form, `l5`/`l2`).** If `W` is relatively open in `V`, inside
`V° ∩ Ret(V)`, and `V` carries IM, then `W ⊆ Omega(V)`. (This is Lemma R with the hypothesis
`W ⊆ Ret` made explicit instead of `W ⊆ B ∪ O`.)

## 3. Theorem E: Her_Ret is exactly "Ret has empty interior"

**Theorem E.** Assume `IM(V)`. Then `Her_Ret(V)` holds if and only if `Ret(V)` has empty
interior in `V`.

*Proof.* (Only if.) `Omega(V) ∩ Ret(V) ⊆ Ret(V)`, so `int(Omega ∩ Ret) ⊆ int(Ret)`. Hence
`int(Ret) = ∅` implies `int(Omega ∩ Ret) = ∅`: contrapositively, if `int(Omega ∩ Ret)` is
non-empty it is a non-empty open set inside `Ret`. So `int(Ret) = ∅` gives `Her_Ret`.

(If.) Suppose `int(Ret) != ∅`: there is a non-empty open `U ⊆ Ret`. Since `V°` is dense open,
`U ∩ V°` is non-empty and open in `V°`, and lies in `Ret`. By Theorem A, `U ∩ V° ⊆ Omega(V)`.
So `U ∩ V°` is a non-empty open subset of `Omega(V) ∩ Ret(V)`, and `Her_Ret` fails. []

The logic — "every open set inside `Ret` is inside `Omega`" implies the equivalence of the two
empty-interior statements — is checked exhaustively over all topologies on three points and
all pairs of subsets (program item 2).

**Consequence.** The first pass's hypothesis `Her_Ret(M_full)` is not a statement about
`Omega` at all; it is the purely return-theoretic statement "no non-empty relatively open set
of `M_full` consists of returning states". This is the sharp minimal input, and it is strictly
weaker than `Herman` (which asks the same about `Omega`).

## 4. Theorem R'': the sharp reduction

**Theorem R''.** Planar problem, `IM(V_x)` (in particular, `M_full` at a rational non-Euler
level). Let `x` be rational, in `X`, of kind B or O, with intrinsic variety `V_x`. Suppose a
box-and-variety (BV) witness accepts `x`, giving (by J-T) a non-empty relatively open piece
`W` of `V_x` inside the kind of `x`. Then `W ⊆ Omega(V_x)`, so `Omega(V_x)` has interior in
`V_x`: `Herman(V_x)` fails.

*Proof.* By J-T, `W` is non-empty, relatively open in `V_x`, and inside the kind of `x`,
which is B or O. By J-M, the kind lies in `Ret(V_x)` and in `NOHIT(d)`. Apply Lemma R with
`V = V_x`: `W ⊆ Omega(V_x)`. So `Omega(V_x)` contains the non-empty open set `W`, and
`Herman(V_x)` fails. []

**Contrapositive, as a result for T3.** Under `Herman(V_x)` for every intrinsic variety the
scheme uses, a BV witness accepts no rational start of kind B or O through an open piece. This
holds for real starts as for rational ones: nothing in Lemma R sees rationality.

**Why this is the sharp form.** The only dynamical input is `Herman(V_x)`. If one refuses
J-T's "inside the kind" and keeps only "inside the answer set `A_a`", then one must add
`A_a ⊆ Ret(V_x)` (the first pass's J2') and Theorem A gives `W ⊆ Omega(V_x)` as before,
contradicting the weaker `Her_Ret(V_x)` instead. By Theorem E these are the same hypothesis
stated two ways. So J2' buys nothing beyond J-T and is dropped.

**Kind P is not covered.** For P, `liminf size = infinity`, so `P ∩ Ret = ∅` and Lemma R does
not apply. Herman says nothing about P (`l4` F5). P is handled separately by `Q_P`, `Q_T`
(`t2` Theorems 7, 8), which are quoted and not read here.

## 5. Corrections to the first pass

**C1. J2' is redundant.** The first pass listed `the_answer_set_returns_to_a_collision_free_
compact` as a sorry. A B or O certificate gives an open piece of the **kind** (J-T), and
`B ∪ O ⊆ Ret` (J-M). So the return property is a consequence of the certificate format, not a
separate input. The program no longer carries the sorry.

**C2. J-ADM is the wrong target.** "Every level of all first integrals is admissible" (carries
IM) is neither necessary nor sufficient for the reduction.
*Not necessary*: the reduction for a start with `V_x = M_full` uses IM only on `M_full`, which
is proved planar non-Euler (section 6).
*Not sufficient*: a periodic orbit carries the time measure (positive on opens, finite), so it
is admissible, but every point of it is non-wandering and `Omega = V`, so `Herman` fails
there (program item 7). Admissibility does not give empty interior of `Omega`.
The correct single hypothesis is `Herman(V_x)`, equivalently (Theorem E) `Ret(V_x)` with empty
interior — a statement about returns, not about measures.

**C3. (Z) `mu(P_d) = 0` is not used.** The reduction runs through the kind, and both B and O
have `liminf(size + 1/gap) < infinity`, so the parabolic set's measure is never invoked. (Z) is
a residue of the weaker `l2` corollary "`X` has empty interior", which concludes about an open
set inside `X`; the reduction concludes about an open set inside the kind and needs no null
set.

**C4. `Q_fl` is insufficient.** `Q_fl(V)` (every floored bounded forward-complete piece has
empty interior) is a consequence of `Herman(V)`, but it bounds only bounded pieces, while
`Omega(V) ∩ Ret(V)` can have interior off them. So `Q_fl` does not imply `Her_Ret(V)` and is
not the sharp hypothesis.

## 6. The class the reduction cannot exclude

Herman is a hypothesis, and it is **false** on the varieties where recurrence is all of `V`:
periodic orbits, invariant tori, integrable subsystems, symmetric subsystems of the same kind.
The program's toy (item 7) checks that a rotation of a finite circle makes every point
non-wandering, so `Omega = V`, which carries IM and has `Ret = V` with interior. The rational
Euler start of section 7 has exactly such an intrinsic variety: it is an exact rigid rotation,
so `V_x` is its rigid-rotation circle, a proper invariant real algebraic curve carrying the
time measure, with `Omega = V_x`. There `Her_Ret` and `Herman` both fail, and the reduction
says nothing. So the reduction's class is: intrinsic varieties on which `Omega` is nowhere
dense — the chaotic, Zariski-dense-orbit case, not the integrable one.

## 7. Exact arithmetic (all exact, no float)

**(a) `kappa_Euler` is rational, and the Euler level is genuine.** For equal masses on a line
at `(-d, 0, d)`: `U = 5/(2d)`, `I = 2 d^2`, and the critical value `kappa = U^2 I / 2 = 25/4`,
free of `d`. This settles the item "is `kappa_Euler(m)` ever rational": yes. For equal masses
`kappa_Lagrange = s^3/(2M) = 27/6 = 9/2`, and `25/4 != 9/2`, so the Euler critical level
`E c^2 = -25/4` is **not** a Lagrange level in disguise (program, items 5).

**(b) A rational start on each critical level.** Euler: positions `(-5/4, 0)`, `(0, 0)`,
`(5/4, 0)`, velocities `(0, -1)`, `(0, 0)`, `(0, 1)`; an exact rigid rotation with `omega =
4/5` (accelerations equal `-omega^2 q`), centre of mass and momentum zero, gaps `5/4, 5/4,
5/2`, `U = 2`, `K = 1`, `E = -1`, `c = 5/2`, `E c^2 = -25/4`. Lagrange: positions `(-1, -4/3)`,
`(2, -4/3)`, `(-1, 8/3)` (sides `3, 4, 5`), velocities `(7133/16060, -2171/9636)`,
`(3921/16060, 5371/12045)`, `(-5527/8030, -3543/16060)`; `E = -121/450`, `c = 45/11`,
`E c^2 = -9/2` (program, item 5; re-verified from `c4-t3-s1-l3` section 2(e)). So both
critical levels are non-empty of rational starts, and the Euler non-degeneracy question is not
vacuous.

**(c) IM(`M_full`), planar.** Proved at regular levels (compactness of the Leray density) and
at Lagrange levels (the exact non-degeneracy determinant `9 m12 m13 m23 > 0` plus the
`rho^(n-2)` scaling, `n = 6`; program item 6). At Euler levels it is the named sorry
`euler_relative_equilibria_are_non_degenerate`; spatial is the named sorry
`the_spatial_integral_level_has_finite_fibre_measure`. So `IM(M_full)` is a theorem planar
non-Euler and a named open otherwise.

## 8. What is left, as precise open statements

1. `herman_holds_on_the_intrinsic_variety` (`Herman(V_x)`): `Omega(V_x)` has empty interior in
   `V_x`, equivalently (Theorem E) `Ret(V_x)` has empty interior. The joint-level form of
   Herman's question, **not** his quoted energy-level question; neither implication between
   the two is proved. This is the single dynamical input of Theorem R''.
2. `existence_of_a_zariski_dense_rational_start_in_x` (the vacuity): a rational `x` in `X` of
   kind B or O with `V_x = M_full`, at a planar non-Euler level. No such start is known; if
   none exists, Theorem R'' is true and empty. Companion: `c4-t3-s2-l7`.
3. `euler_relative_equilibria_are_non_degenerate` (extends IM to Euler levels).
4. `the_spatial_integral_level_has_finite_fibre_measure` (spatial IM-fin; the singular set of
   the vector `J` at `c = 0`).
5. IM on a proper `V_x` (`l2` gap): open, and false in general (Theorem B toys).
6. `a_positive_time_change_keeps_the_non_wandering_conclusion` (J-H/J-T; hand, Herman's text
   unread).

## 9. Verdict

The reduction is a valid **one-way** implication: an open-acceptance (BV) witness for kind B
or O, at a start whose intrinsic variety carries IM, makes an open set of that variety
non-wandering, so `Herman(V_x)` fails. Its single dynamical hypothesis is `Herman(V_x)`,
equivalently `Ret(V_x)` with empty interior (Theorem E) — a statement about the returning set,
weaker than Herman. It does **not** decide T3, does **not** produce a complete verifier or an
undecidability reduction, covers only B and O (not P), and may be vacuous. The three
corrections: J2' is redundant, J-ADM is the wrong target, (Z) is unused.

## 10. Sorries, checks, and the run

`uv run chemlean three_bodies/leaves/b4-t-termination-c4-herman-s1.chem.py` passes, exit 0;
output: `Exact skeleton and equivalence checks pass; the reduction waits on 6 named opens.`
with `kappa_Euler(1,1,1) = 25/4`, `kappa_Lagrange(1,1,1) = 9/2`, distinct, and both rational
starts `True`. Final line: `not finished (22 theorems; resting 8 on sorry)`.

`--sorries` lists six direct and two chained:

1. `the_witness_gives_an_open_part_of_the_kind` (J-T).
2. `herman_holds_on_the_intrinsic_variety` (`Herman(V_x)`, open).
3. `euler_relative_equilibria_are_non_degenerate` (open).
4. `the_spatial_integral_level_has_finite_fibre_measure` (open).
5. `a_positive_time_change_keeps_the_non_wandering_conclusion` (J-H, hand).
6. `existence_of_a_zariski_dense_rational_start_in_x` (open, vacuity).
7. `finite_fibre_measure_on_planar_levels` (chained on 3).
8. `the_reduction_resolves_to_these_named_opens` (chained assembly).

The exact checks (the multiplicity engine; the equivalence logic over finite topologies; the
two IM-needed toys; the pendulum invariance; angular momentum; both critical values; both
rational starts; the Lagrange non-degeneracy; the periodic-circle toy) all pass.
`uv run ruff check` and `uv run ruff format --check` on the program are clean.
`general_theorem.chem.py --sorries` was not run: this leaf edits no other file.
