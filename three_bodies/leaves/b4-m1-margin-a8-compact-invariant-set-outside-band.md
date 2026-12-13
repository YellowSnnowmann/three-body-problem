# b4-m1-margin-a8: a compact invariant set outside the polar band, and its separation clause

Group `m1-margin`, node M1 outside subtree H, hard cores c1 and c2. Inventory residual covered:
**m1-margin-r19** (OS1/OS2), in the specific form of the lemma. Kind: obstruction / integration.
Program: [b4-m1-margin-a8-compact-invariant-set-outside-band.chem.py](b4-m1-margin-a8-compact-invariant-set-outside-band.chem.py)
(`uv run chemlean FILE`: 25 theorems, 9 resting on a named `sorry`; `--sorries` lists the nine).

> **OS1.** Exhibit a compact `T`-invariant `K*` in the section `L`, disjoint from the polar band
> `Z_delta`, with `V >= u_min - m` on `K*` and a "neighbourhood or separation" property.
> **OS2.** Give an exact test that a given rational start `x0` lies on `K*`. Or prove none exists.

**Status: reduced.** This version does **not** repeat the earlier topological reduction (which
turned OS1 into a dimension count resting on J-HW). It changes the object of attack and adds six
precise facts, each new relative to the earlier attempt:

1. **T-A. Band–margin orthogonality (new, exact).** The polar-band coordinate `Theta` and the
   margin `u = I_pair - E_tot` are logically independent functionals of the osculating turn datum;
   all four sign pairs occur, with exact rational witnesses. So "outside the band" neither implies
   nor is implied by "has a margin". This upgrades `m1o` item 3 from a remark to a theorem and
   **kills a whole family of would-be proofs of OS1** (any argument that derives the margin from
   the band condition).
2. **T-B. The "neighbourhood" reading is not a separate object.** A relative-interior piece with a
   uniform floor *is* `Cert` (a compact flow-forward-invariant set with a gap floor and a diameter
   bound), and by `c2-m1-c1` that forces an open set of non-wandering points. So the neighbourhood
   disjunct does not need a new `K*`; it reduces to a named open conjecture.
3. **T-C. The topological split is four-way, not three-way (a partition, not a theorem).**
   "Empty interior and separating" splits by the *definition* of "crossing" into *trapping* (an
   invariant region on one side) and *crossing* (none); the trapping part **collapses back into
   the neighbourhood branch**, so only the *crossing* codimension-one barrier is not already
   reduced. The truth tables check label bookkeeping only; the inputs "a trap separates" and the
   collapse `T_C2` are assumed (the latter quotes `c1-c3` (E) as a named `sorry`).
4. **T-D. Correction of the earlier version.** A positive-dimensional-index family of invariant
   2-tori would have dimension `2 + 2 = 4 = dim L`, i.e. **non-empty interior**, so it would fall in
   the *neighbourhood* branch, not the non-separating branch. The non-separation of the KAM class
   therefore needs `c1-c3`'s zero-dimensional-index fact (its J-PAR, a named `sorry`), which the
   earlier version cited as if proved.
5. **T-E. Transversality correction.** On the launch section (`R = S1`, `R' > 0`) the flow is
   transversal with no sign condition on `R''`; the earlier version's use of `c2-m1-c1` Prop. 4.1
   (which wants `R'' < 0`) is a needless weakening on the launch reading.
6. **T-F. OS2 is a zero-width equality.** For an empty-interior `K*`, no positive-width test decides
   membership; so OS2 must be an exact equality, for the *general* thin class, not only for KAM
   graphs.

**The honest residue (unchanged in kind, sharpened in shape).** Under the two hand readings
(J-top, and the `A6` identification discussed in section 3), OS1-outside-band is *contained in*
{M1 outside the band with a thin certificate}, which is one of exactly two open objects:
**(I)** a neighbourhood/trapping certificate, which is a **Herman-local negative**, or
**(II)** the *crossing* codimension-one invariant barrier, which positive-06 calls `A6`. That
containment is a **reading of positive-06 through the topological branches**, not an
independent proof that no other mechanism separates; positive-06 leaves its mechanisms 7.1-7.4
all open.
**No `K*` is exhibited, none is proved impossible, no rational start is decided.
`strict_closed = false`.**

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [m1o-outside-band-lyapunov.md](m1o-outside-band-lyapunov.md) | **read in full.** Theorem A, Proposition B, OS1, OS2, and the item-3 remark ("a margin and distance from the band are different conditions; neither is shown to imply the other") that T-A upgrades. |
| [b4-m1-margin-positive-02-exact-invariant.md](b4-m1-margin-positive-02-exact-invariant.md) | **read in full.** Theorem E (`K*` exists iff bounded), the relative-equilibrium refutation, Theorem 4.1 (the positive-width obstruction). |
| [c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md](c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md) | **read in full.** Theorem C3 (A) non-separation, (B) tori, (E) frontier `dim >= 3`; Prop. 1 (`dim(C x T^2) <= 2`) and Prop. 3 (the KAM frequency index is zero-dimensional, its J-PAR); Prop. N' step 1 (finite-bijection content of T-B). |
| [c2-m1-c1-certifying-set-with-interior-is-nonwandering.md](c2-m1-c1-certifying-set-with-interior-is-nonwandering.md) | **read in full.** The Lemma, Prop. 3.1, Prop. 4.1 (the `R'' < 0` flow box of T-E), Cor. 5.1. |
| [c2-m1-c2-two-dimensional-invariant-subsystems.md](c2-m1-c2-two-dimensional-invariant-subsystems.md) | **read** (header, sections 0, 2, 6). Four 2D subsystems, all `Theta = 0`; the cone inequality. |
| [b4-m1-margin-positive-01-compact-trichotomy.md](b4-m1-margin-positive-01-compact-trichotomy.md) | **read in full.** The H-free margin equivalence: a strict turn margin with `RET` bounds the diameter (direction B). |
| [b4-m1-margin-positive-06-planar-a6.md](b4-m1-margin-positive-06-planar-a6.md) | **read in full.** Section 7.1: `A6` is the only structure that separates the 4D section; open. |
| [b4-m1-margin-positive-10-polar-interface.md](b4-m1-margin-positive-10-polar-interface.md) | **read in full.** The isosceles family is polar; every strategy-B positive result is H's domain. |
| [b4-m1-margin-a6-robust-enclosure-impossibility.md](b4-m1-margin-a6-robust-enclosure-impossibility.md) | **read** (header, Theorem A, Lemma C, Prop. S). The compact enclosure always carries an exact invariant core; a robust enclosure is impossible. |
| [b4-m1-margin-a7-thin-set-rational-membership.md](b4-m1-margin-a7-thin-set-rational-membership.md) | **read** (header, sections 0, 5). The sibling on OS2: rational membership in a thin set, and the equality test TD. |
| [b4-m1-margin-a5-jhw-jsec-textbook.chem.py](b4-m1-margin-a5-jhw-jsec-textbook.chem.py) | **read** (header and the J-HW/J-SEC theorems). The mechanical discharge of J-HW and J-SEC; no `.md` exists yet. |
| [CORE-c1-drift.md](CORE-c1-drift.md), [CORE-c2-m1.md](CORE-c2-m1.md) | **read in full.** The c1/c2 verdicts; the polarity observation (4.3); U and LS. |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6 | read. |
| Hurewicz-Wallman, Engelking (dimension theory) | **quoted only** (via c1-c3 J-HW). |
| GMPS arXiv:2207.14351; Herman, ICM 1998, 7.3; Bruns-Poincare; FHL arXiv:1601.00084 | **quoted, not read.** Each is a named `sorry` where load-bearing; nothing rests on the wording. |

No float run is used. Every number in the program is an exact `Fraction` or `int`.

## Joins made by reading (no program checks them)

* **J-top.** The lemma's "neighbourhood property" is read as "`K*` has a relative-interior piece in
  the section with a uniform floor", and its "separation property" as "`L \ K*` is disconnected".
  The lemma defines neither; the theorems below are stated for these readings.
* **J-sec.** `L` is the planar reduced launch section, a smooth 4-manifold, and the first-return
  map `F` is injective, open and flux preserving, with noncompact components. c1-c3 J-SEC; a5.
* **J-hw.** A closed subset of an `n`-manifold of dimension `<= n-2` separates no connected open
  set. c1-c3 J-HW (Hurewicz-Wallman, quoted); a5.
* **J-band.** `Z_delta = {Theta <= delta^2}`, `Theta = (1-e^2) cos^2 i`, is the polar band of
  notes 183/184. c2-m1-c2 J4.
* **J-osc.** The osculating map from section states onto the turn datum (inner pair, outer normal,
  total energy) is a local diffeomorphism onto an open set, so the exact rational data of T-A2 to
  T-A5 occur at section states. Standard osculating-element theory; T-A uses it as a hypothesis.
* **J-flow.** A `T`-invariant `K*` with a relative-interior piece plus the margin gives a compact
  flow-forward-invariant set with a gap floor (`Cert`), c2-m1-c1 Prop. 3.1.

## 0. The lemma, and what is actually new

Fix masses `m_i > 0`, `G = 1`, `E < 0`, hit distance `d > 0`, and the M1 regime: `NOHIT(d)`, the same
inner pair at every turn, no positive-speed escape. `T` is the return map on the reduced planar
section `L` (dim 4, J-sec). The margin is `u = I_pair - E`. Three faults, kept from the sibling
leaves:

1. **The margin clause is M1.** `positive-02` Theorem E: a compact forward-invariant `K*` through
   `x0` with a gap floor and `u >= u_0 > 0` exists **iff** `x0` is bounded. So OS1's margin clause
   is the whole difficulty of M1.
2. **`m1o`'s eta clause is false in the bounded-return case.** An absolute per-trip loss `C R^-p` is
   `>= C B^-p > 0` on a bounded trip, so the partial sums exhaust any budget (`m1o` Theorem A).
3. **"Margin" and "distance from the band" are different conditions** (`m1o` item 3). The earlier
   attempt quoted this; **this leaf proves it** (T-A).

The earlier attempt's content was the *topological* clause: it proved separation forces `dim >= 3`,
that an interior piece forces Herman-local negative, and that empty interior blocks robust tests.
Those are correct but every step is a dimension count resting on J-HW, and none attacks the object
of the lemma. The six new facts below attack the object.

## 1. T-A. Band and margin are orthogonal (new, exact)

The polar-band coordinate `Theta = (1-e_in^2) cos^2 i` depends only on the inner pair's eccentricity
`e_in` and the alignment `cos^2 i = (jhat . Nrm)^2` of the pair spin with the outer orbit normal.
The margin `u = I_pair - E_tot` depends on the inner pair's Kepler energy `I_pair` and the **total**
energy `E_tot`, which the band coordinate does not see. With `G = 1` and inner mass `M = m1 + m2`,
the inner Kepler energy is `I_pair = |u_rel|^2/2 - M/|q|` and `e_in^2 = 1 + 2 I_pair |q x u_rel|^2 /
(G M)^2` (standard osculating elements; J-osc).

**Theorem T-A (band–margin orthogonality).** With `delta^2 = 1/4` and `u_* = 1/10`, all four sign
pairs `(Theta >= delta^2, u >= u_*)` occur on **non-degenerate** elliptic osculating turn data
(`e_in < 1`, pair spin `jhat = q x u_rel / |q x u_rel|` well defined), with exact rational
witnesses:

| Witness | Data | `Theta` | `u` |
| --- | --- | --- | --- |
| `T_A1`/`T_A2` | `q=(1,0,0)`, `u_rel=(0,1,0)`, `M=2`, `E=-31/20`, `Nrm=(0,0,1)` | `3/4` (out) | `1/20 < u_*` |
| `T_A1`/`T_A3` | as above, `E=-5/2` | `3/4` (out) | `1 >= u_*` |
| `T_A4` | as `T_A1` (`e_in^2=1/4`), `Nrm=(1,0,0)` (`cos^2 i = 0`), `E=-2` | `0` (in) | `1/2` |
| `T_A5` | as `T_A4`, `E=-3/2 - 1/100` | `0` (in) | `1/100 < u_*` |

*Proof.* `T_A1` computes `e_in^2 = 1/4`, hence `Theta = 3/4 >= 1/4` (out of band). `T_A2`, `T_A3`
keep that inner datum and vary `E_tot` only, giving `u = -3/2 - E_tot = 1/20` and `1`. `T_A4`
keeps the same non-degenerate pair (`e_in^2 = 1/4 < 1`, spin `(0,0,1)`) and takes the outer
normal perpendicular to the spin, `cos^2 i = 0`, so `Theta = (3/4) * 0 = 0 <= 1/4` (in band),
with `u = 1/2`. `T_A5` keeps that data and sets `E_tot` so `u = 1/100`. `T_A6` checks that the
four sign pairs exhaust the truth table `{(T,F),(T,T),(F,T),(F,F)}` on these non-degenerate data.
All arithmetic is exact; the program checks `T_A1` to `T_A7`. (J-osc lets these data occur at
section states.) []

*The radial boundary case is excluded.* The earlier rows used a radial pair
`q=(1,0,0)`, `u_rel=(1/2,0,0)`, where `|q x u_rel| = 0`: then `e_in^2 = 1`, the pair spin
`jhat` is **undefined**, and `Theta = (1-e_in^2) cos^2 i` is `0` times an undefined factor. That
is the band boundary locus `{e_in = 1}`, not admissible data (c2-m1-c2 section 6: the osculating
elements are singular there). `T_A7` records exactly this (`h2 = 0`, `e_in^2 = 1`) so the radial
shape is kept and explicitly **not** used as a witness. The in-band side is met instead by
`T_A4`/`T_A5`, which have `e_in^2 = 1/4 < 1` and a well-defined perpendicular spin. This does
not weaken the theorem: the independence conclusion holds on admissible data alone.

**Consequence (an obstruction).** The band condition gives **no** lower bound on the margin, and the
margin gives no information about the band. In particular no proof of OS1 of the form "outside the
band, therefore the margin is bounded below" can work: `T_A2` is a counterexample at the level of
the turn datum. This is `m1o` item 3, now proved. It also shows OS1 is a genuine **conjunction** of
two independent constraints, not a single condition in disguise.

## 2. T-B. The "neighbourhood" reading is Cert, not a new object

**Theorem T-B.** If `K*` has a relative-interior piece `W` in `L` with a uniform floor and the
margin `u >= u_* > 0`, then the flow saturation `K := cl(phi_t K*)` is a compact
flow-forward-invariant set with `gap >= d` and `diam <= S`, and if `R' != 0` on some open piece
then the non-wandering set has non-empty interior. (`R' != 0` is automatic on the launch
section `L = {R = S1}`, where `R' > 0`; the earlier version's `R'' != 0` is unnecessary there,
by T-E.) So the neighbourhood disjunct of OS1 forces a negative answer to Herman-local.

*Proof.* Under the margin and `RET`, `positive-01` direction (B) bounds the turn radii,
`R <= P/e + B_max/u_*`, hence the diameter; so the orbit (and its saturation) lies in the compact
floor set `C_{S,d}` (J-flow, c2-m1-c1 Prop. 3.1). A relative-interior piece with a floor is `Cert`;
`c2-m1-c1` Cor. 5.1 (Liouville, Poincare recurrence, Baire) makes its points non-wandering. The
finite models `T_B1` (an injective self-map of a finite set keeps every point: c1-c3 Prop. N' step 1)
and `T_B2` (a finite measure-preserving rotation recurs) check the two structural steps on exact
finite data. []

This is the earlier A8.2, re-derived and slightly *strengthened* in T-E. It is the precise sense in
which the neighbourhood reading is **too strong**: it cannot be met without settling an open
conjecture, and Herman's expected answer (a nowhere dense `Omega`) makes it empty. **No new `K*` is
needed for this disjunct.**

## 3. T-C. The split is four-way; the trapping part collapses

**Partition T-C (definitional, not a theorem).** A compact `T`-invariant `K*` in `L` falls in
exactly one of these classes—the first three clauses are mutually exclusive and exhaustive *by
the definition of crossing*:

* **(i) interior.** `int K* != empty`; then T-B gives an open set of non-wandering points.
* **(ii-a) empty interior, separating, trapping.** There is an open region `O` of `L` with
  `F(O) ⊆ O` and `K* = Fr(O)`-type. Then (c1-c3 (E)) `K*` separates its component and `int O` is a
  forward-invariant open set, so `K*` **is** the neighbourhood branch: T-B applies.
* **(ii-b) empty interior, separating, crossing.** No invariant region; `K*` is a codimension-one
  barrier that the orbit crosses. "Crossing" is defined as "separating and not trapping".
* **(iii) empty interior, non-separating.** The separation clause of OS1 fails.

*Proof status.* The four classes are the consistent assignments of
`(interior, separates, trapping)` once "a trap must separate" is granted; `T_C1` checks only
that bookkeeping for every assignment. The collapse of (ii-a) is c1-c3 (E) plus J-flow: a
trapping barrier is `Fr(int I)` for a compact forward-invariant `I` with `int I` open and
forward-invariant, which is exactly the object of T-B. That collapse is a named `sorry`
(`T_C2`, since it cites c1-c3 (E)); `T_C3` checks only the label identification of the
survivor. **Two substantive inputs are assumed, not proved: (a) a trap separates, (b) the
collapse `T_C2`.** With them, the four classes are exhaustive and exclusive by construction;
without them, "trapping but not separating" would be an extra case.

*On what is definitional.* The (ii-a)/(ii-b) split is the definition of *crossing*; with that
reading the four cases are exhaustive and exclusive by construction, and `T_C1` checks only the
label bookkeeping. Nothing here is a new separation theorem: the `dim >= 3` and non-separation
content is c1-c3's, not this leaf's.

**The survivor.** Of the four branches, (i) and (ii-a) both give an open set of non-wandering
points (Herman-local negative), and (iii) fails OS1's separation clause. The **only** class not
already reduced is (ii-b), the *crossing* codimension-one invariant barrier. By `positive-06`
section 7.1 this is called `A6`: a second integral `L~` whose compact regular levels `T^2 x I`
trap. So, *subject to J-top and to that identification*, OS1-outside-band is contained in
**{Herman-local negative} ∪ {`A6`}**. This removes the trapping sub-case from the "new object"
count; it is not an independent proof that these are the only possibilities.

*Scope of the A6 identification.* The identification (ii-b) `=` `A6` is `positive-06` section 7.1's
statement that `A6` is "the only structure that separates the 4D section". `positive-06` section 7
also lists three further exact trapping mechanisms — commuting generators (7.2, a route *to* `A6`), an
exact symbolic/semialgebraic invariant set (7.3, `= Org-C3`), and an a priori diameter bound (7.4,
`= M1`). These are classified here only through their topology: 7.4 is the margin clause (M1), 7.2
feeds `A6`, and a 7.3 set is branch (i), (ii-a) or (ii-b) according to whether it has interior, traps,
or separates without trapping. The routing is therefore a reading of `positive-06`'s mechanisms
through the four topological branches, not an independent proof that those mechanisms are only `A6`;
`positive-06` itself leaves 7.1 to 7.4 all open.

## 4. T-D. Correction: a positive-dimensional torus index fills the section

The earlier version argued "a union of invariant 2-tori has dimension `<= 2`, so it cannot separate".
`c1-c3` corrected the *implication* ("a union of tori is `<= 2`" needs a zero-dimensional index), and
the earlier version recorded that correction, but it did **not** record the sharper consequence:

**Theorem T-D.** If a family of invariant 2-tori were indexed by a **2-dimensional** set, its union in
`L` would have dimension `2 + 2 = 4 = dim L`: **non-empty interior**. So such a degenerate KAM family
would land in branch **(i)** (Herman-local negative), **not** in branch (iii). The non-separation of
the KAM class therefore rests entirely on `c1-c3`'s fact that the frequency-index set has dimension 0
(its J-PAR, a named `sorry`; the citation is c1-c3 **Prop. 3**, not Prop. 1, which is
`dim(C x T^2) <= 2`). `T_D1` checks `2 + 2 = 4 = N` and `2 + 2 > N - 1`; `T_D2` checks that a
zero-dimensional index gives `0 + 2 = 2 = N - 2`, which cannot separate. []

**Consequence.** "A thin union of tori does not separate" is right, but for a *different reason* than
the earlier version gave: it is not that tori are thin, it is that the *index set* is zero-dimensional;
a higher-dimensional index would give interior, which is the neighbourhood branch. This is a genuine
correction.

## 5. T-E. Transversality correction: launch section vs turn section

c2-m1-c1 Prop. 4.1 turns a relative-interior piece of the **turn** section `Sigma = {R' = 0}` into an
open set of the level through the flow box, and needs `R'' < 0` (a strict apocentre) for transversality.
On the **launch** section `L = {R = S1}` the outward crossing has `R' > 0 != 0`, so the flow is
transversal with **no** sign condition on `R''`. Hence the earlier version's use of Prop. 4.1 (the
`R'' < 0` hypothesis) is a known *weakening* on the launch reading: the flow box (c2-m1-c1 J-F) needs
only `R' != 0`. `T_E1` records the two exact sign cases (`R' = 1` at a launch, `(R', R'') = (0, -1)`
at a turn). []

This does not change the conclusion of T-B (it is the same Herman-local negative); it removes an
unnecessary hypothesis and isolates where the earlier version was weakest.

## 6. T-F. OS2 shape: empty interior blocks every robust test

**Theorem T-F.** If `K*` has empty interior in `L` and `x0 in K*`, then every positive-width
neighbourhood of `x0` meets `L \ K*`, so no test of the form "the computed data lies within `eps` of
`x0`" (any interval or ball test with `eps > 0`) decides `x0 in K*`.

*Proof.* Empty interior means no ball around `x0` is contained in `K*`. `T_F1` checks the one-line
form (a positive-width interval accepts a non-member), and `T_F2` checks the cell-by-cell form
(every cell of the codimension-one slice `{x0 = a}` of the grid `{0..4}^4` has a unit-step neighbour
off the slice). []

**Corollary (OS2 shape).** Since T-C leaves only branch (ii-b) (`A6`) as the non-reduced thin object,
OS2 must be an **exact, zero-width equality test**. For a KAM graph torus `I = V(theta)` membership is
the equality `I0 = V(theta0)`, with no finite rational certificate (`positive-02` Theorem 4.1). So OS2
is open in every admitted thin class and impossible for the robust (positive-width) class. This is the
same conclusion as the earlier A8.3, reached with the general T-F rather than a KAM-specific citation.

## 7. The exact residue, the H interface, and the corrections

**The residue.** By T-B and T-C, *under the J-top and `A6` readings*, OS1-outside-band is contained
in: **a bounded outside-band M1 orbit whose `K*` is either (I) a neighbourhood/trapping certificate
— a Herman-local negative — or (II) the crossing codimension-one barrier `A6`.** Both (I) and (II)
are open, and `positive-06` Theorem N says `A6` forces the compact-phase action jump to be `O(S^-3)`,
which the M1 box does not give. So OS1 gives no route to M1 that is separate from Herman-local and
`A6`; this is a reading of positive-06, not a proof that neither object can hold.

**The H interface (hand join).** Every *separating* `K*` that the repo can name lies in the polar
band `Z_delta`, which is subtree H's domain (T-C row (ii-a), c2-m1-c2's four polar subsystems, and
`positive-10`). H must supply either the contraction factor `rho < 1` of the section return map or the
equivalent diameter bound `sup_n R_n < infinity`, with the spin floor. **This leaf touches no `h-*`,
`r3-*`, `h4-*` or `CORE-H-*` file and claims no H result.**

**The positive instance, and its sign.** `c1-b4` Theorem A (quoted via CORE-c1 and `positive-10`) gives
`u >= u_min = |E| - 1/(4 varpi^2) > 0` on the **regime-A** isosceles family (`kappa = varpi^2 |E| > 1/4`)
for all time, with no KAM. (Regime B, `0 < kappa < 1/4`, has `u_min <= 0` and an open escape set,
`positive-10` section 5, so the margin is regime-A only; this does not change the sign below.) It is a
genuine margin, but the family is polar (`Theta = 0`), so by T-A it is an **in-band** witness (the
`Theta = 0` side of the truth table; the radial isosceles shape is the boundary-locus case
`T_A7`, while the admissible in-band witnesses are `T_A4`/`T_A5`), an H-domain result, not an
outside-band `K*`.

**Refuted / corrected here.**

* `m1o` item 3 ("neither is shown to imply the other") is now **proved** for both directions (T-A).
* The earlier A8.1(2) ("a KAM union of 2-tori cannot separate") **omits** that a positive-dimensional
  torus index would give interior (T-D); the non-separation depends on the zero-dimensional index.
* The earlier A8.2's hypothesis `R'' < 0` is **unnecessary** on the launch section; only `R' != 0` is
  used (T-E).
* The earlier A8.5 blanket ("every separating `K*` is in the band") is only a **conditional
  interface**: it holds for the named symmetric separating objects, not for an arbitrary `A6` barrier.

**Not shown.** No `K*` is exhibited; no `K*` is proved impossible; no rational start is decided in
either direction; branch (ii-b) (`A6`) is neither proved nor refuted; Herman-local is not settled.

## 8. What is shown, what is open

**Shown by hand, with the exact arithmetic checked by chemlean.** T-A (band–margin orthogonality:
four exact *non-degenerate* witnesses + truth table, and the radial boundary row `T_A7` recorded as
excluded); T-B's finite models (with the launch-section hypothesis `R' != 0`); T-C's four-way label
table and the survivor label (a definitional partition; the two substantive inputs are assumed);
T-D (the two dimension checks); T-E (the two sign cases); T-F (the robust-test obstruction).

**Named `sorry`s (nine).**

1. `T_C2` the trapping branch collapses into the neighbourhood branch (c1-c3 (E); hand).
2. `S1` J-HW — the textbook separation theorem (quoted; mechanically reduced in a5).
3. `S2` J-SEC — the section is a smooth 4-manifold with an injective, open, flux-preserving return
   map (c1-c3, a5).
4. `S3` `c2-m1-c1` Cor. 5.1 — an interior piece with a floor forces an open set of non-wandering
   points (Liouville, Poincare, Baire).
5. `S4` `positive-02` Theorem E — `K*` exists iff the start is bounded (hand join J3).
6. `S5` `c1-b4` Theorem A — the in-band isosceles margin (H domain).
7. `S6` the band identity `Z_delta` and the four polar subsystems (c2-m1-c2; J4 of notes 183/184).
8. `S7` the osculating-turn-datum realisability join (J-osc).
9. `S8` GMPS — real fixed-pair OS+ orbits outside the band have `liminf u_n = 0` (U, LS unread).

**Open.** OS1-outside-band, both (I) and (II); OS2 as an exact test; rational membership in a thin
invariant set (the sibling `a7`); whether `A6` holds; Herman-local.

## 9. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m1-margin-a8-compact-invariant-set-outside-band.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-a8-compact-invariant-set-outside-band.chem.py
uv run ruff check three_bodies/leaves/b4-m1-margin-a8-compact-invariant-set-outside-band.chem.py
uv run ruff format --check three_bodies/leaves/b4-m1-margin-a8-compact-invariant-set-outside-band.chem.py
```

Exact result of the first: it prints

```
band-margin orthogonality: 4 sign pairs realised (out/in band, margin/none)
osculating witness: e_in^2 = 1/4 Theta = 3/4 (out of band); perpendicular-normal in-band witness: e_in^2 = 1/4 cos^2 i = 0 Theta = 0; radial e_in = 1 is the boundary locus
neighbourhood reading = Cert -> c2-m1-c1 (open non-wandering set); finite models ok
four-way split; the only survivor is the crossing codim-1 barrier (positive-06 A6)
correction: a 2-dim torus index gives dim 4 = dim L (interior), not the non-separating branch
launch section: R' > 0 transversal (no R'' condition); turn section needs R'' != 0
```

and then `not finished (25 theorems; resting 9 on sorry)`, exit 0. `--sorries` lists exactly the nine
named sorries of section 8 (`T_C2`, `S1` to `S8`). `ruff check` reports `All checks passed!` and
`ruff format --check` reports `1 file already formatted`. No float is used in any claim; every number
is an exact `Fraction` or `int`. `general_theorem.chem.py`, chemlean and every other leaf are
untouched, so their `--sorries` is unchanged (the final judge's check). This leaf edits only its own
two files and touches no `h-*`, `r3-*`, `h4-*`, `CORE-H-*`, the main checkout, another worktree, or
chemlean.
