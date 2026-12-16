# r2-g9-t3: is the oscillatory set O a Sigma_1 set relative to X?

Serves g9-t3 (node T3, kind new-math). Program:
[r2-g9-t3-oscillatory-sigma1.totum.py](r2-g9-t3-oscillatory-sigma1.totum.py)
(5 claims checked outright, 5 named sorries: FH, TS, HS, KOL, INV).

## Status

**reduced. The question is not decided, and as posed it is ill-posed in one place.**

What is shown (by hand, with the joins below):

1. A finite closed graph of boxes never certifies O, and a finite validated chain says
   nothing about the future beyond a box (Props A and B).
2. A witness that is a robust (open) box inside O gives a nonempty open subset of O in the energy
   level M, hence positive measure on M (Prop C).
3. Under the format hypothesis FH (the shape of t2 Theorem 5, a hand join), a scheme that
   accepts every rational O start forces one of three things (Theorem D):
   (A) O has no rational start at all (so O has nothing to certify);
   (B) O has a nonempty interior in M, so positive measure on M;
   (C) every rational O start is accepted through a set of empty interior in M: a proper
   invariant real algebraic variety defined over Q (a Sitnikov-type symmetric subfamily is the
   only kind named in the literature), or a degenerate rational box (a slice with empty interior).
4. The known regimes (Moeckel, Guardia-Martin-Paradela-Seara) give hyperbolic Cantor-type
   sets. These are nowhere dense, so they give no robust box and do not give (B). They also
   do not cover a given rational start (section 6).

Which of (A), (B), (C) holds is **open**. (B) is strictly stronger than positive measure, so
it would contradict a measure-zero answer to Kolmogorov's question (open, quoted, not read).
The corrected statement is in section 7. The claim "O is Sigma_1 relative to X" with an
arbitrary decidable V is not decided by anything here: FH is a hypothesis on the format, not
a theorem about all decidable V.

## Joins made by reading, and sources

* **FH (format hypothesis).** Every accepted witness w for a start x of kind O supplies a time
  t_w >= 0 and a set T_w = Y_w cap V_w, with Y_w a closed rational box and V_w either M or a
  real algebraic set over Q that is flow invariant, such that Phi_{t_w}(x) is in T_w and every
  point of T_w has kind O. The set of witnesses is countable (finite strings). This is the
  hypothesis of t2 Theorem 5, read as a hypothesis on the format. Hand join. Sorry
  `format_hypothesis_FH`.
* **TS.** A proper real analytic (in particular algebraic) subset of an irreducible real analytic
  manifold is closed, nowhere dense and of measure zero. Textbook (Lojasiewicz), quoted from
  memory, no text opened. Sorry `proper_algebraic_subsets_are_null_and_nowhere_dense`.
* **HS.** The orbit sets of Moeckel 2007 and of Guardia, Martin, Paradela, Seara 2022 are
  hyperbolic sets conjugate to shifts, hence nowhere dense. **Quoted, not read.** I do not
  assert their hypotheses. Sorry `moeckel_and_gmps_orbit_sets_are_hyperbolic_cantor_sets`.
* **KOL.** The measure of O (Kolmogorov, Alekseev). **Quoted, not read.** I do not rely on
  which direction is conjectured. Sorry `oscillatory_set_has_positive_measure`.
* **INV.** Equal masses with mirror data, and collinear data, give invariant linear subspaces
  (symmetry and uniqueness of solutions). Textbook. Sorry
  `symmetric_data_give_invariant_linear_subspaces`.
* **E.** The energy level through the start is the level set of H on the collision-free
  phase space, with H the sum of the kinetic and potential terms. It is smooth because H has no
  critical point (Euler relation, checked in the program for the pair term; the sum over pairs
  is a hand step). The flow Phi_t is a homeomorphism between open subsets of M.
* **Sources read:** t2-finite-checkability-of-witnesses.md, Theorem 5, Theorem 9, Proposition 4.1
  and sections 3 to 5 (read). t3-necessary-semidecidability.md and
  r2-g9-t3-coverage-reduction.md, definitions of Sigma_1 relative to X (read).
  LEAF_B.md (read). General_theorem.totum.py, the statement of the three kinds (read).
* **Sources not read:** Alekseev; Gorodetski and Kaloshin 2012; Moeckel 2007; Guardia et al 2022
  (all quoted). o1-rational-peak-obstruction.md (head only). o3-sitnikov-prototype-model.md
  (not read). Nothing below rests on any paper: they are used only in section 6 and only as
  named quoted facts.
* No float run is used.

## 1. Setting

Fix the masses, G and the energy E < 0 of the start. M is the energy level of the lifted
collision-free phase space. O is the set of starts in X with no hit whose orbit has
limsup of the diameter equal to infinity and liminf of the diameter finite. O is flow
invariant and invariant under shifting time: x is in O iff Phi_t(x) is in O.

Z is the set of rational starts in O. A scheme for O is a decidable V(x, w); A = {x : exists w V(x, w)}.
"Sigma_1 relative to X" means O = X cap A (section 1 of r2-g9-t3-coverage-reduction).

**Two readings.** (i) *Arbitrary V.* Then "O is Sigma_1 relative to X" says only that the
rational points of O are recursively enumerable on X. Nothing about measure follows, because V
may read the exact digits of x. (ii) *Format FH.* Then V is built from validated finite checks, as in t2.
This is the reading in which the task's claims (a) to (c) are true. Everything below is about (ii).
On reals, "semi-decided from finite approximations of x" is an open condition: that is the
mechanism of Prop C. A rational-only verifier escapes it only by using exactness, and the only exactness
available in FH is an algebraic invariant (an exact first integral, a Darboux identity), or an exact landing.

On real starts the definition gives O as the intersection of a G_delta set (limsup infinite: for every R and T
there is t > T with diameter above R, an open condition for fixed t) with a Sigma_3 set (liminf
finite). That is the Pi_2 and Sigma_3 of the task. It shows O is never obviously open. It does
not say O has empty interior.

## 2. Prop A: a finite closed graph never certifies O

**Prop A.** Let Z_1..Z_m be rational boxes. Suppose every box has a validated chain whose tube has
diameter at most R_j, and the end box lies in the union of the Z_k (t2, D4). Then every start in the union has
diameter at most R_max = max R_j for all t >= 0. So no start in the union is of kind O.

*Proof.* This is t2 Theorem 4. By induction on k, at time t_k = sum of the first k durations the orbit
is in some Z_j. The next chain keeps it in a tube of diameter at most R_j until t_{k+1}. Each
duration is at least tau > 0, so t_k goes to infinity. Hence the diameter is at most R_max on [0, infinity). Kind O
needs the limsup to be infinite. QED. (Proposition 4.1 of t2. The program checks the finite model
`every_walk_on_a_finite_closed_graph_stays_below_the_largest_box`.)

The same proof shows that **any finite check that bounds the diameter on all later times is
useless for O**. That includes the vector barrier D3 with a bounded set {g >= 0}.

## 3. Prop B: a finite chain bounds only the past

**Prop B.** Let a validated chain on [0, T] be accepted with start box Y_0 and end box Y_T.
Then the chain says, for every y in Y_0, that Phi_T(y) is in Y_T and that the orbit stays in the
tube on [0, T]. It says nothing about kind: for any T, the kind of x is the kind of Phi_T(x), which the
chain places only inside Y_T.

*Proof.* Kind is invariant under Phi_T, so kind(x) = kind(Phi_T(x)). The chain data are the same
for every y in Y_0 (Theorem 1 of t2 is stated for every point of the box). So the only
information is Phi_T(Y_0) is inside Y_T. A conclusion "kind O" for x can follow only from a
further statement about all points of Y_T (or of T_w in FH). Then x is in the preimage of that
statement. QED. The program's `two_futures_can_share_a_long_prefix_and_differ_in_kind` shows the
shape in a finite model: two futures agree on any chosen prefix and have different kinds.

So a certificate for O is a chain plus an infinite-time statement about a set T_w. FH says T_w is a
box cut by an invariant variety. Only the choices of T_w are left.

## 4. Prop C: a robust open box inside O

**Prop C.** Suppose a witness w with V_w = M, and int_M(Y_w) cap U_{t_w} nonempty (a "robust box
witness"; U_t is the image of Phi_t, defined in the proof). Then O has a nonempty interior in M, so O has positive measure for the
Liouville measure of M.

*Proof.* By E, M is a smooth manifold and Phi_t is a homeomorphism from an open set D_t onto
an open set U_t of M. Put V = int_M(Y_w) cap U_t. It is open and contains Phi_t(x). Every point of V is in
T_w, hence of kind O (FH). So Phi_t^{-1}(V) is open in M, contains x, and is inside O (kind
invariance). A nonempty open subset of a smooth manifold has positive measure for any smooth positive density.
The Liouville density on M is smooth and positive because dH is nowhere zero (E). QED.

**Remark (phase space).** This gives positive measure on one energy level M. It gives positive Lebesgue
measure in phase space if the box Y_w is open in the full phase space. That happens if no check uses
the exact value of the energy (the checks are interval checks, and the energy is only a rational that can vary).
This is a hand join and is not checked. It is the form closest to Kolmogorov's question.

## 5. Theorem D: the trichotomy for a complete scheme

**Theorem D.** Assume FH. Assume the scheme is complete for O on the rational starts: every x in Z
has an accepted witness. Then at least one holds.

* (A) Z is empty.
* (B) O has a nonempty interior in M (and so positive measure on M).
* (C) Every accepted witness of every x in Z is of type 2 or 3 below, and so Z is contained in a
  countable union of sets S_w of empty interior in M.

Witness types, for an accepted w of x:

1. V_w = M and int_M(Y_w) cap U_{t_w} is nonempty. (Robust.)
2. V_w cap M has empty interior in M, V_w invariant, real algebraic over Q. (Variety.)
3. V_w = M and int_M(Y_w) cap U_{t_w} is empty. (Degenerate box: a slice, or an exact landing
   on a face. T_w cap U_{t_w} has empty interior in M.)

*Proof.* If some accepted w of any x in Z is of type 1, Prop C gives (B). Otherwise every
accepted witness of every x in Z is of type 2 or 3. By FH the witness set is countable. Put
S_w = Phi_{-t_w}(T_w cap U_{t_w}). It is inside O by FH and kind invariance, and Z is
contained in the union of the S_w over accepted w. For type 2, T_w cap U is inside V_w, and by
invariance S_w is inside V_w, which has empty interior in M by definition of the type. For type 3,
T_w cap U is inside Y_w cap U, which has empty interior in M, and Phi_{-t} is a homeomorphism, so S_w
has empty interior. QED. (Measure: each type 2 set V_w is null if M is irreducible, by TS, a hand
join. For type 3 a degenerate box is a coordinate slice, null for a smooth M unless M is tangent to
it. Neither null claim is needed for the trichotomy; only for the remark that (C) is a null situation.)

The converse fails: (B) does not give a scheme complete on Z. A type 1 witness certifies only the
starts inside its open set.
Positive measure never covers a single rational point (LEAF_B.md, T3 row: an exceptional set of
measure zero can hold every rational point).

**Remark on invariance (why V must be invariant).** A proper algebraic set V of M that contains x
and is used for an infinite-time claim has to contain the whole forward orbit of x. So V contains the
Zariski closure of the orbit. (C) of type 2 therefore needs the orbit of x to have a Zariski closure that is not
all of M. The classical integrals are already used in M. Known extra invariant varieties come from
symmetry only (J5): mirror data with two equal masses (the isosceles, Sitnikov-type family), and
collinear data. For masses without a pair of equals and not collinear data, no such variety is
known to me. This is not a proof that none exists.

**Type 3 is not new.** A degenerate box needs an infinite-time statement for every point of it.
By FH the induction D4 or D4' goes through boxes. After one return the image of the slice lies in a box
that is full unless the slicing is preserved, and a preserved slicing is a piece of an invariant variety (a
level set of an exact integral), so it is type 2.
If it ends in a full box, that box is a type 1 piece for a later time and (B) holds. This remark is
a hand argument and not a theorem: D4' for a degenerate family is not written in t2.
I call it the **reduction R3**, and it is the one place where Theorem D leans on how FH formats work, not on FH
only. If R3 fails, (C) must be read with types 2 and 3 both.

## 6. The known regimes, and where they stop

* **Moeckel 2007 (planar problem) and Guardia, Martin, Paradela, Seara 2022 (hyperbolic sets
  near infinity).** Quoted, not read. As I understand them they build, in a regime of masses and
  energy, a hyperbolic invariant set conjugate to a shift on infinitely many symbols with
  unbounded entries, so that orbits with prescribed unbounded excursions and returns exist.
  Such a set is **robust under perturbation of the system** (it persists), but it is **not an open
  set of initial data**. A hyperbolic set of this kind is a Cantor set, closed, nowhere dense. An orbit is in
  it only if it lies in every nested strip of its itinerary, infinitely many conditions, each cutting a fraction
  below one. The program checks the arithmetic of this shape
  (`nested_strips_keeping_a_fraction_below_one_hold_no_box`, an exact scalar claim). That the real sets have this shape
  is HS, quoted. So:
  * they give no witness of type 1, so no (B);
  * a finite check of a start proves only a finite part of its address (Prop B). The whole address
    holds only by an exact equation (the start lies on the stable lamination leaf), which is the same
    problem as P2 and L5' in t2: it needs an invariant algebraic variety through the start;
  * they do not state that a given rational start lies in the set. A countable dense set of rational
    points can miss a nowhere dense Cantor set entirely (A), or meet it in points nobody can name.
* **Sitnikov-type symmetric subfamily.** If two masses are equal and the start is mirror symmetric, the
  isosceles subspace is invariant (INV). That is the one kind of (C) with a known source. Inside it,
  the same trichotomy applies with M replaced by the subspace: a witness there is a robust box of the
  subspace, so it needs O to have nonempty interior in the subspace, which is again the open measure
  question (quoted, for the Sitnikov problem: Alekseev; Gorodetski and Kaloshin, not read). So (C)
  does not close the question; it moves it to the symmetric problem.
* **Where they stop covering rational starts.** (i) The regimes are restricted to masses and
  energies that are not claimed to contain the data of `what_is_left_is_open`. (ii) A regime gives
  existence of a set, not membership of a given rational start. (iii) The sets are nowhere dense,
  so a start near them is not in them by robustness. (iv) The symmetric family needs two equal masses
  and exactly mirror data. So the rational starts that no regime and no symmetry touches are untouched.
  Which these are is not known: for D the masses are fixed in the file and I did not check them against the regimes.

## 7. The corrected statement

The task's wording "a finite object whose acceptance forces an infinite sequence of ever larger
excursions with returns for every x in O" has no content beyond FH. The statement that can be tested is:

**T3_O under FH.** There is a scheme in format FH, complete for O on Z, and sound on X. Then
(A) Z is empty, or (B) int_M(O) is nonempty, or (C) every x in Z has an exact-structure witness (a
proper invariant variety over Q, or a degenerate box that reduces to one (R3)).

**Consequences.**

* If the answer to Kolmogorov's question is "O has measure zero on M" (open, quoted), then (B) is false and T3_O under FH
  is equivalent to: every rational O start lies in a proper invariant variety (or Z is empty).
* If O has a nonempty interior in M, T3_O under FH is still not shown: the interior does not cover
  every rational start of O. (B) is necessary for a robust witness, not sufficient for completeness.
* Whether (B) is true is at least as strong as "O has positive measure on M". Whether O has empty
  interior is a different question from Kolmogorov's (positive measure and nonempty interior differ).
  I do not decide it.

**Effect on T3.** In the format FH, T3 for O needs one of three open statements. In particular the
decision method for the half O cannot be obtained from robust finite checks unless Kolmogorov's
question has the answer yes. Without a resolution, T3 is not shown for O; it is also not refuted, because FH
is not forced on every decidable V.

## 8. What would settle it

1. **(A).** A proof that O has no rational start, or that it has one. Nothing known to me.
2. **(B).** One accepted robust O witness (a validated chain plus D4' on a full box of the section,
   with the family Z(b) of t2 Theorem 9). That is the open question of whether the return map of
   the outer Kepler orbit sends a full box into a full box with a contracting rule b -> lambda b.
   Volume does not forbid it (t2, end of section 5.2). Nothing else forbids it that I know.
3. **(C).** Zariski closure of the orbit of every rational O start is a proper subset: needs a structure
   theorem for the algebraic invariants of the flow. Bruns and Poincare show that there are no new algebraic
   integrals beyond the classical ones (quoted from memory, not read, not used). That does not exclude
   extra invariant varieties of lower dimension.
4. **R3.** Write D4' for a degenerate family, or prove it reduces to types 1 and 2.

## 9. Not done, and what rests on what

* Proved here with the joins named: Props A, B, C and Theorem D (needs FH, TS, E, R3).
* Checked by the program: the Euler relation for one pair term, the finite closed graph claim, the
  finite model of Prop B, the finite model of Theorem D, and the nested-strip arithmetic. These check
  shapes. They do not check the three-body facts.
* Not shown: FH for any real verifier, TS, HS, KOL, INV, R3, and any of (A), (B), (C).
* No change to `general_theorem.totum.py` and no `sorry` of the repository is discharged.
