# Core c4-t3: coverage of every rational input, judged

This note judges round 3 on core problem c4-t3, node T3 of `LEAF_B.md` ("coverage of every remaining
rational input"). It reads the 16 leaves `c4-t3-*` in this folder and edits nothing else. No program
was run for this note, and no web search was made. Run counts and verdicts are the ones the leaves
and their reviewers report.

What I read for this note:

- `LEAF_B.md` (nodes T, T1 to T3), `ROUND2.md` section g9-t3, and `CORE-c1-drift.md` for the format.
- The plan and the per-lemma results (status, verdict, summary, sublemmas) of the round.
- In the leaves themselves: the header and status of all 16; in more depth `s1-l3` sections 0 to 8,
  `s1-l4` sections 2 and 7, `s3-l1` sections 4 to 8, `s3-l3` sections 6 to 10, `s3-l4` section 6.
- Six leaves have no independent review verdict: `s1-l3`, `s2-l2`, `s2-l3`, `s2-l5`, `s3-l3`, `s3-l5`.
  The `s2-l5` row is the Sonnet result. Its Opus retry was cancelled.
- Outside sources: none read by me. Herman (ICM 1998), Julliard-Tosel, Jouanolou-Hrushovski-Ghys,
  Bell-Moosa-Topaz, Lins Neto, Alekseev, Moser, Pila-Wilkie and the rest are as the leaves report
  them. Most were read only as abstracts or excerpts. Nothing in this note rests on their wording.

Joins made by reading in this note (no program checks them): the judgements in sections 4 and 5 are
mine. They are hand arguments, not checked.

## 1. The core statement

Data. A start `x` is a tuple of rationals: masses, positions, velocities. `G = 1`, hit distance
`d > 0`. `X` is the promise set: `E < 0`, NOHIT(d) for all `t >= 0`, no escape with positive limit
speed. By `r2-g9-t3-chazy-partition` (proved up to two textbook sorries), `X = B ⊔ P ⊔ O` by the
limsup and liminf of the size. Relative to `X`, B and P are `Sigma_2` and O is `Pi_2`.

T3 asks for decidable relations `V_B, V_P, V_O` on (start, finite witness) that are

- **complete:** every `x` in `X` of kind `K` has a `w` with `V_K(x, w)`;
- **sound on `X`:** if `x` is in `X` and `V_K(x, w)`, then `x` has kind `K`.

By `r2-g9-t3-coverage-reduction` Theorem A, this is the same as a program that halts on every `x`
in `X` and returns its kind, and the same as B, P, O each `Delta_1` relative to `X`. Completeness is
the open half.

A full answer is one of: (i) T3; (ii) an undecidable `S` and a total computable `f` into `X` with
`n in S` iff `f(n)` has kind `K`; (iii) a precise obstruction: no scheme of a named wide class is
complete on `X ∩ Q^N`, or T3 (or its negation) implies a named open problem.

Two sharpened targets. **T3-BV**: every rational `x` in `X` has a box-and-variety witness (a
rational time `t`, a rational box `Y` with interior, a flow-invariant real algebraic Q-set `V`, with
`Phi_t^-1(Y ∩ V)` inside one kind). **T3-gen**: the same for any decidable verifier.

## 2. Strategies and how far each got

### S1. Herman reduction: open witnesses need interior, recurrence forbids interior

| Leaf | Status, verdict | What it gives |
| --- | --- | --- |
| l1 bounded interior is nonwandering | proved-conditional, sound-with-fixes | An open `U` inside `B_d` lies in `Omega`, all of it, not just a piece. Pigeonhole and injectivity replace Poincaré recurrence. Works for Herman's time change. Does not reach O or P, and is false in general inside a proper invariant variety. |
| l2 oscillatory interior is nonwandering | proved-conditional, sound-with-fixes | Stronger than asked: any open `U` inside `{NOHIT(d), liminf size < inf}` lies in `Omega`. Rests on Liouville only. The suggested Halmos route is broken (translation on Z). The corollary "Herman gives `int X` empty" needs the extra premise `mu(P_d) = 0`, which is open. |
| l3 Herman forces proper varieties | reduced, no review | Corrected Theorem 2: a B or O certificate with an open part in `V0`, where `V0` carries an invariant measure finite on compacts (IM), makes Herman(`V0`) fail. IM is proved on the planar level of all integrals except at Euler levels. Theorem 3: under reduced Herman, no BV witness accepts a rational start with `V_x = M_full` (planar, non-Euler level), for B or O; for P with Q_P, Q_T. |
| l4 Herman on the standard strata | proved-conditional, sound-with-fixes | New exact theorems. The collinear stratum never meets `X`, for any masses (outer-gap concavity). The planar mirror and pair-axis isosceles strata never meet `X`. The Sitnikov-type stratum has an open floored bounded band, so Herman's analogue is false there. Central and homographic strata are Kepler and meet `X`. Planar and spatial levels: open. |
| l5 no robust hardness under Herman | proved-conditional, sound-with-fixes | Lemma R covers B and O together. Theorem 2: a reduction with all targets robust (interior to their kind in an admissible variety) refutes Herman. Computability and undecidability of `S` play no role. |

How far S1 got. The link "open certificate implies interior implies non-wandering interior" is now
proved by hand, for B and O, on the planar level of all integrals at non-Euler levels. That is the
cleanest content of the round. But the named problem it reaches is **reduced Herman** on `M_full`,
not Herman's quoted energy-level question. `s1-l3` says neither implies the other. And Theorem 3 is
empty unless a rational start with `V_x = M_full` exists (section 4.3).

### S2. Algebraic stratification: which rational starts have Zariski-dense orbits

| Leaf | Status, verdict | What it gives |
| --- | --- | --- |
| l1 lifted Bruns | proved-conditional, sound-with-fixes | No rational first integral on the **generic** fibre, on Julliard-Tosel (abstract only). Not shown at any given rational level. The centre of mass is not an autonomous integral; `P = 0` is a bad locus. |
| l2 finitely many invariant hypersurfaces | reduced, no review | At one parameter, finiteness follows from Jouanolou-Hrushovski. The relative form is false for abstract families (toy, checked) and for Lins Neto's foliations. What S2 needs is PB: a computable degree bound `D(c0) >= d*(Y)` at each rational level. Open. |
| l3 codimension-two strata | reduced, no review | **Refutes the general principle.** Painlevé VI with Picard's parameters is a D-variety over Q with no rational first integral and infinitely many invariant curves in no invariant surface. Exact identities checked in chemlean. So no general D-variety theorem gives finitely many maximal invariant subvarieties. The three-body case (O_3b) is open. |
| l4 standard strata exact | proved-conditional, sound-with-fixes | Q-equations and exact cofactor identities for the planar, collinear, isosceles and homographic strata. Euler quintic matches f3. 22 theorems, 5 named sorries. |
| l5 low-degree Darboux search | reduced, no review (Sonnet) | Done only for the **collinear** problem, four mass triples, degree `<= 3`: Darboux elements are collision units times `c0 + c1 H`. Not planar, not spatial, not on a level `M_c`. |
| l6 generic rational start is Zariski dense | proved-conditional, sound-with-fixes | Off `Z(c)` iff `V_x = M_c`, given A1 (output of l1 to l3). Membership in `V_x` is a finite exact test. Density of rational starts is known for the energy level, not for a level that also fixes `L`, and not for the planar problem. |

How far S2 got. The standard strata are exact and checked. Everything else rests on A1 (`Z_all(M_c)`
is closed and proper), and `s2-l3` shows A1 cannot come from general theory. A1 for the three-body
field is open, and so is PB.

### S3. Coincidence route: do rational starts with Zariski-dense orbits lie in X?

| Leaf | Status, verdict | What it gives |
| --- | --- | --- |
| l1 collapse off strata | proved-conditional, sound-with-fixes | With the intrinsic stratum `V_x` and `Z = Z_all`: the hit-or-escape dovetail is total on `D(W)` iff `H0(W)` (no rational start of `X` has `V_x = W`). Theorem 5: under `Her(W)` and OC-rel, (dovetail total) iff `H0(W)` iff T3-BV on `D(W)`. Theorem 4: without OC-rel, a box touching `V` at one point is a sound trivial certificate. |
| l2 positive-measure soft barrier | **proved**, sound-with-fixes | Two models with the profile of `X` (closed, invariant, nowhere dense, positive measure, Zariski-dense orbits off a stratum): one with no rational point off `Z`, one with a Zariski-dense set of them. So soft properties cannot decide `H0`. |
| l3 Sitnikov test model | reduced, no review | `e = 0` fully decided (Fermat descent). No box trap (area preserving). Hyperbolic escape has an exact complete certificate. For small `e`, T3 in the model is "`T_e ∩ Q^2` is empty, and every rational point of `int B_e` is inside a certifiable circle" (Theorem 6). Theorem 7: the `e = 0` rational parabolic points leave the branch at first order, `c` in `[7/12, 17/12]`. Core in the model: N7, is `v_0(e)` rational for some rational `e`? |
| l4 stable proof implies not Herman | proved-conditional, sound-with-fixes | Theorem 4: under Herman on the joint level `W`, at a start with `V_x = W`, every semialgebraic acceptance set has local dimension at most `dim W - 2`. This reaches past BV to any semialgebraic verifier. It does not reach analytic acceptance sets or infinitely many open conditions. |
| l5 heuristic count | reduced, no review | Theorem A: knowing the count `N_X(H)` is the same as deciding every start of height `<= H`; a count can confirm "No" and never "Yes". Toy 3: a computable frequency map with the shape of `X` where rational membership is undecidable. So the dichotomy is a trichotomy: No, Yes-tame, Yes-wild. |

How far S3 got. The core is pinned to one arithmetic statement, `H0(M_c)`: no rational start of
`X` has an orbit Zariski dense in its level. Under `Her(M_c)` and OC-rel it is equivalent to T3-BV
off `Z(c)`. It is open, and `s3-l2`, `s3-l1` Proposition 6 and `s3-l5` show the soft frame cannot
settle it.

## 3. Refutations and corrected claims

No leaf proves or refutes T3. No reduction of type (ii) was found. Corrections, by leaf:

1. **S1-l1.** "A piece with interior" too weak; all of `U` is in `Omega`. O is not covered. The relative
   form inside a proper invariant variety is false without an invariant measure.
2. **S1-l2.** Halmos first-return recurrence does not give return to a neighbourhood (translation on Z,
   checked). The corollary as written is false: with `P_d` = all NOHIT(d) states with size to infinity,
   scattering states give `mu(P_d) > 0`. Fixed inside the promise set; premise (Z) is open.
3. **S1-l3.** The posed lemma contradicts itself. "Proper" is the wrong line; the line is "carries IM"
   (toy `H = pq`). "V_x = M^E" never holds (angular momentum). Herman says nothing about P. Acceptance
   on the boundary of `Y` is not covered.
4. **S1-l4.** "Herman on all strata" is false: central, homographic and Sitnikov-type strata. Collinear
   and mirror isosceles strata never meet `X`; this drops the mass condition of `c2-m1-c2`.
5. **S1-l5.** "Herman on each invariant variety" is false (a periodic orbit). Computability and
   undecidability are idle in the hardness statement.
6. **S2-l1.** The centre of mass is not an autonomous integral. "c generic" is not a rational level.
7. **S2-l2.** The relative finiteness is false for abstract families and Lins Neto families. Q1 is the
   wrong target; PB is the right one.
8. **S2-l3.** "No rational first integral implies finitely many orphans" is false (Picard VI).
9. **S2-l4.** A rational start has irrational lift `s_ij = 1/r_ij` in general. So L5' Theorem 1's
   "rational generators" holds only over `Q(s_ij)` or for lifted-rational starts. No lifted-rational
   start lies on the Lagrange stratum. The isosceles ideal needs extra generators. Euler homographic is
   planar, not collinear.
10. **S2-l5.** The task as posed is not done; only the collinear case.
11. **S2-l6.** The density of the thin-sets leaf never fixes `L`. Theorem 4's proof had a gap, fixed.
12. **S3-l1.** A fixed list of strata does not work; `V_x` must be intrinsic. The recursion fails on
    the central stratum (a rational Kepler start is in `X`). The bare BV frame admits one-point
    certificates; OC-rel is needed. The first pass's definition of `X` made `Her` trivially true.
13. **S3-l2.** In Model S, `K1` must contain the fixed point 0.
14. **S3-l3.** Part (a) holds only for `e < e1`, `e1` not explicit. The Fermat mechanism of `e = 0` does
    not persist.
15. **S3-l4.** "V_x = M" never holds. "Every BV witness is stable" needs a strictness convention.
16. **S3-l5.** Lebesgue is the wrong reference measure. The first pass's float run had two degrees of
    freedom, where tori trap, so it does not test the Herman regime.

Against the plan.

- The plan's base fact "every rational `x` has a Q-witness for `V_x`" is wrong for rational starts
  with irrational distances (S2-l4). `S3-l1` restricts itself to lifted-rational starts (all `r_ij`
  rational). The task's `X ∩ Q^N` is larger, and those starts are not covered by the S3 equivalence.
- The plan's ambient `M` (energy level) is wrong throughout. The right one is the level of all
  integrals, and Herman there is not the quoted question.
- The plan's expectation "rational starts in X off Z exist" is neither supported nor refuted. By S3-l5
  Theorem A no count can support it.

## 4. Did the core move?

Strictly: **T3 is not decided, in either direction, for any class of asymmetric rational starts.**
No complete verifier was built. No undecidability reduction to rational starts was found. The
obstruction that was found is conditional, and it may be empty.

### 4.1 What moved

- **A conditional obstruction of type (iii), for a wide class.** For the planar problem at a
  non-Euler rational level: if reduced Herman holds on `M_full`, then no semialgebraic verifier (not
  just BV) accepts a rational start with `V_x = M_full` through an acceptance set of codimension
  `<= 1` there (S1-l3 Theorem 3 with S3-l4 Theorem 4). The measure input IM is now proved by hand at
  those levels, with an exact non-degeneracy check of the Lagrange relative equilibrium.
- **An exact equivalence.** Per stratum `W` with `Her(W)` and OC-rel: T3-BV on `D(W)` iff `H0(W)` iff
  the hit-or-escape dovetail is total there (S3-l1 Theorem 5). At the top, the whole core off the
  special strata is one arithmetic statement, `H0(M_c)`.
- **Soft routes are closed.** S3-l2, S3-l1 Proposition 6 and S3-l5 Toy 3 show that closedness,
  measure, empty interior and computability of the frequency map do not decide `H0`. Any answer must
  use the arithmetic of the three-body flow.
- **Hardness is constrained.** S1-l5: a reduction whose targets are all robust refutes Herman. So
  under Herman a hardness proof must land on thin targets: exact arithmetic coincidences.
- **New exact facts on strata.** Collinear and mirror isosceles strata never meet `X` (S1-l4). The
  standard strata have checked equations (S2-l4). These are real and reusable.
- **The algebraic route is shown to need three-body structure.** S2-l3's Picard VI refutation shows
  A1 cannot follow from any general D-variety theorem.

### 4.2 What did not move

- **Completeness.** No rational start outside the Kepler, homographic and Sitnikov-type strata has a
  certificate for B, P or O. No certified invariant circle exists anywhere (S3-l3 N5 not done).
- **Hardness.** UM (a universal machine with rational inputs) is still not supplied. S1-l5 only says
  where a hardness proof cannot land.
- **A1 and PB.** `Z_all(M_c)` closed and proper, and a computable degree bound, are both open. The
  Darboux search is collinear only.
- **The negative side for rational starts.** `H0(M_c)` (C3) is open. Its Sitnikov form N7 is a
  Mahler-type question about one analytic germ, and no tool applies.

### 4.3 Three reasons the obstruction may be empty (judge's remarks, hand)

1. **Existence.** S1-l3 item 6 and S3-l4 L-Z: no rational start with `V_x = M_full` is known. S2-l6
   gets them only from A1. If every lifted-rational start lies in `Z_all`, then Theorem 3 of S1-l3 and
   Theorem 5 of S3-l1 are true and vacuous, and the whole core moves into `Z_all`.
2. **Which Herman.** The hypothesis used is Herman on the level of all integrals (or the joint level
   `W`). An open set there is a null set of the energy level. So the quoted energy-level question does
   not give it, and the obstruction is tied to a variant, not to the named open problem itself.
3. **Which rationals.** The S3 equivalence is for lifted-rational starts. A start with rational
   positions and an irrational distance has a Q-closure that is a union of Galois conjugates. Nothing
   in the round handles it. The task's input set is mostly of this kind.

Also: the reviewers did not see six of the sixteen leaves (`s1-l3`, `s2-l2`, `s2-l3`, `s2-l5`, `s3-l3`,
`s3-l5`). S1-l3 carries the key Theorem 3 and the IM computation, and it has no review.

In one line: the core was **reframed and sharpened, not moved**. Under reduced Herman, T3 off the
special strata is the single arithmetic statement `H0(M_c)`, and only codimension-two or
non-semialgebraic proofs could accept a Zariski-dense rational start. But that frame may be empty,
it uses a variant of Herman, and it skips most rational inputs.

## 5. Open joins, collected

- **S1.** Reduced Herman on `M_full`; J1 (acceptance in the interior of `Y`); J2' (O answer sets
  return to a collision-free compact); Euler non-degeneracy and rationality of `kappa_Euler`; spatial
  IM-fin; IM on proper `V_x` (S1-L2); premise (Z) `mu(P_d) = 0`; Liouville (textbook).
- **S2.** Julliard-Tosel (abstract only); L1 at a rational level; PB; Q1, Q3; O_3b (finitely many
  orphans for the three-body field); Dens on fixed-`L` and planar levels; Darboux search beyond the
  collinear case (sorries 2 to 5 of S2-l5).
- **S3.** C3 = `H0(M_c)`; C5 = `Her(M_c)`; A1; `t2_formats_accept_in_the_relative_interior`;
  Sitnikov N0 to N8, J7, J8; S3-l4 L-W, L-fmt, L-V, L-an, L-Z; S3-l5 J-S (secular frequencies).
- **Inherited.** UM; Q_P and Q_T of t2; L5'; the two textbook sorries of the Chazy partition.

## 6. The single most promising next step

The step that decides whether S1 and S3 say anything at all is **existence**. Every conditional
result of the round is about rational starts with a Zariski-dense orbit, and none is known.

Precise statement (proposed lemma `c4-t3-s2-l7-an-explicit-zariski-dense-rational-start`):

> Planar three-body problem, `G = 1`, masses `(1, 1, 1)`. Give an explicit lifted-rational start
> `x0` (rational positions with rational mutual distances, rational velocities, centre of mass at
> rest), at a level `c0 = (E0, J0)` with `E0 < 0`, `J0 != 0`, `E0 J0^2` not a relative-equilibrium
> value. Let `M_full(c0)` be its level of all integrals, in the lifted variables of t2.
>
> Show: `V_x0 = M_full(c0)`. Equivalently, for every Q-polynomial `f` in the lifted variables that
> does not vanish on `M_full(c0)`, some Lie derivative `L^k f (x0)` is nonzero.
>
> Split it in two, and do the first part first:
> (a) **codimension one.** `x0` lies on no invariant Q-hypersurface of `M_full(c0)`. Route: PB at the
>     single level `c0` (S2-l2 Theorem 10), or, as a finite step, the exact Darboux search of S2-l5
>     carried to the planar lifted field modulo the ideal of `M_full(c0)` (S2-l5 sorries 3 and 4),
>     degree `<= 4`, with an exact check that no survivor vanishes at `x0`.
> (b) **codimension two and more.** `x0` lies on no orphan. This needs a property of the three-body
>     field that Picard VI lacks (S2-l3, O_3b). A candidate is the Q1 test of S2-l3: show that the
>     field on `M_full(c0)` has no dominant rational map onto a lower-dimensional D-variety.
>
> Or show the opposite: every lifted-rational start lies in `Z_all`. Then T3-BV off `Z` is vacuous,
> S1 and S3 are empty, and the core must be restated inside `Z_all`.

Why this step. It is the one gate common to S1-l3 Theorem 3, S3-l1 Theorem 5 and S3-l4 Theorem 4. A
yes makes the obstruction real for at least one start. A no redirects the whole core. Part (a) is
a finite exact computation for a fixed degree, so it can produce a checked result now, as evidence
for (a) and not as proof. Part (b) is open, and is where the work is. Caveats: it is one start on
one level. It does not decide whether `x0` is in `X`. It does not touch rational starts with
irrational distances. And it does not discharge reduced Herman.

The structural step to take alongside it: record in `LEAF_B.md` (not done here) that T3 now rests on
three named statements: `H0(M_c)`, reduced Herman on `M_full`, and existence of a Zariski-dense
rational start. Record also that the T3 row's "exceptional sets of zero measure can contain every
rational point" was corrected by the thin-sets leaf to "only if not open".

## 7. Checks

Not run for this note: ruff, pytest, `chemlean --sorries` on `general_theorem.chem.py`, or any leaf
program. This note changes no program, so the sorry list of `general_theorem.chem.py` is unchanged.
