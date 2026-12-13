# b4-t-termination-bounded-thin-arithmetic

Serves node **T3** of [LEAF_B.md](../../LEAF_B.md) ("coverage of every remaining rational
input": the bounded class and the arithmetic of thin sets). Kind: new math. Program:
[b4-t-termination-bounded-thin-arithmetic.chem.py](b4-t-termination-bounded-thin-arithmetic.chem.py).

Inventory residuals covered: **t-termination-r25** (S3 to S6, the bounded-class and hardness
alternatives), **t-termination-r26** (the corrected zero-measure / thin-set sentence),
**t-termination-r34** (thin-set S1, S2, S3, S3'), **t-termination-r37** (K1 to K5). This is
the second pass of this file; it supersedes the first pass's Prop B4 and corrects it.

## Status

**reduced.** The cluster is not settled: S3, S4, S5, S6, K1 to K5, and the thin-set questions
`W`, `O`, `omega(x)`, S1, S2, S3, S3' stay **open**. No parent claim closes; `strict_closed =
false`. What the second pass adds, and what it corrects:

* **Refutation R1 (corrects the first pass).** The first pass's Prop B4(a), "for `W in R^N`,
  `Z(W) = R^N` iff `W ∩ Q^N` is Zariski dense in `R^N`", and its use, "the empty / finite /
  dense trichotomy of `W ∩ Q^N` is decided by `Z(W)`", are **false for a general `W`**. The
  counterexample is `W = R^N \ Q^N`: `Z(W) = R^N` yet `W ∩ Q^N` is empty. So the trichotomy is
  **not** a function of `Z(W)`. The right object is `Z(W ∩ Q^N)`, the Zariski closure of the
  rational points. The finite model of the failure is program part A.
* **Prop C3 (corrected trichotomy).** The first pass's claim IS true when `W` is semialgebraic:
  `Z(W) = R^N` iff `W` has nonempty interior iff `W ∩ Q^N` is Zariski dense. For a general `W`
  only the implication "`W ∩ Q^N` Zariski dense implies `Z(W) = R^N`" survives. For a Q-curve
  the empty / finite / dense trichotomy holds (Faltings for genus >= 2). The relevant `W`
  (`Delta = 0`) is **not known** semialgebraic, so part (b) does not reach it.
* **Prop C1 (new).** On a level `M_c` the classical first integrals and the lift constraints are
  constant, so every slab built from them is all of `M_c` or empty, and `M_c` is non-compact.
  Hence **no compact core for S3(ii) comes from the first integrals**. This sharpens S3(ii) to:
  does the lifted field have a Darboux polynomial, with nonzero cofactor, whose sign region in
  `M_c` is bounded? (The collision units are exactly such nonzero-cofactor Darboux polynomials,
  c4-t3-s2-l5; their sign regions are unbounded.)
* **Prop C2 (S3(i) sharpened).** Exact slice box equality needs the time-`T` map to have no
  dense orbit; with one, a closed invariant slice set is the whole slice or has empty interior.
* **Prop C4 (assembly, corrected hypothesis).** `S3 ^ S3'` alone implies T3-rat; the first pass's
  extra hypotheses `S1`, `S2` are not needed for that implication (they place the exceptionals,
  they do not accept them).
* **Prop C5** (K4 sharpness) and **Prop C6** (the S4 / S5 / S6 triptych) are carried unchanged
  from the first pass; they were correct.

Every open piece is a named `sorry` in the program, not a proved claim. The program proves 14
finite / exact facts; 6 named joins, 11 open pieces, and one aggregator rest on `sorry` (18
theorems in all).

## 1. Sources, read and quoted

Opened and **read** for this leaf: `three_bodies/leaves/CORE-c4-t3.md`;
`r2-g9-t3-rational-points-on-thin-sets.md`; `t3-bounded-class-coverage-obstruction.md`;
`r2-g9-t3-bounded-certificate-boundary.md`; `t3-negative-energy-zero-measure-exceptional-set.md`;
`b4-f-foundations-t3-coverage-obstructions.md`; `b4-t-termination-zero-measure-thin.md`;
`c4-t3-s2-l5-low-degree-darboux-search.md` (head and section 1); `LEAF_B.md` (T3 row and tree);
`CONTINUE.md`; `three_bodies/leaves/README.md` in part.

Named and **not read**; each reaches this leaf at most through a named `sorry` in the program:
the induced Liouville measure on a regular energy level; semialgebraic cell decomposition and
dimension; Hasse-Minkowski / Meyer (Serre ch. IV); Faltings; Pila-Wilkie; the t2 Theorem-5
formats (taken from the r2-g9 reading, not re-audited). Bruns and Poincare (no new algebraic
integral), Chazy, Herman, Khinchin, Gorodetski-Kaloshin, Moore-Smale-Gerver-Cubitt (undecidability
in dynamics) are named only; nothing here rests on their wording. No float run is used; the
program is exact.

Joins made by reading (no program checks them), named `sorry` in the program:

* **J1** `liouville_measure_on_regular_energy_level` (textbook, not read). For Prop C2 / B1.
* **J2** `semialgebraic_cell_decomposition` (real algebraic geometry, not read). For Prop C3(b).
* **J3** `hasse_minkowski` (quoted, not read). For S2's spatial case.
* **J4** `faltings` (quoted, not read). For the curve case of Prop C3.
* **J5** `pila_wilkie` (quoted, not read). Used only in a remark; nothing rests on it.
* **J6** `box_and_variety_scheme_frame` (inherited reading of t2 Theorem 5 / r2-g9 part A).

## 2. Setting

Fix rational masses, `G = 1`, hit distance `d > 0`. Work in the lift of t2 section 5,
`y = (q, v, s)` with `s_ij r_ij = 1`, a polynomial field with rational coefficients. `M_c` is
the lifted joint level of the classical integrals at rational `c`; a rational start is a rational
point of the lift. `X` is the promise set (`E < 0`, NOHIT(`d`) for all `t >= 0`, no escape with
positive limit speed). The Chazy split `X = B u P u O` is inherited. A **box-and-variety
scheme** (J6) is a countable family of triples `(t, Y, V)`, `t` rational, `Y` a closed rational
box with non-empty interior (axiom OC), `V` a proper real algebraic invariant Q-set or `V = M_c`,
sound: `Phi_t^{-1}(Y ∩ V)` lies in one answer set. T3 asks for a decidable verifier list that is
sound on `X` and complete on each of `B, P, O`.

## 3. S3: the bounded-class obstruction

### Prop C1 (no compact core from the first integrals)

Let `A_0` be the R-algebra generated by the classical first integrals and the lift constraints
in the lift: `E - e`, the components `L_x - l_x, L_y - l_y, L_z - l_z`, and `s_ij^2 r_ij^2 - 1`.
Each generator is constant on its own level `M_c`, hence so is every `h in A_0` (with value
`c(h)`).

**Prop C1.** For `h in A_0`, the slab `{h >= 0} ∩ M_c` is `M_c` when `c(h) >= 0` and empty when
`c(h) < 0`; never a proper nonempty set. A finite intersection of such slabs is `M_c` or empty.
`M_c` is **non-compact**: the escaping family of program part F keeps `E`, `L` at the binary's
values while the third body goes to arbitrarily large radius, so `M_c` is unbounded. Hence no
finite intersection of `A_0`-slabs is a compact set with interior in `M_c`. So **no compact core
for S3(ii) comes from the classical first integrals.**

Program parts F1, F2 check the two ingredients exactly: a generator constant on the level gives
only the whole level or nothing, and the escaping family realises the level at arbitrarily large
radius (the identity `(1/2)u^2 - M/R = 0` at `R = 2M/u^2`, and angular momentum `0`).

**What this leaves.** By Bruns and Poincare (quoted, not read) the only algebraic first integrals
are the classical ones, so the `kappa = 0` Darboux polynomials are essentially `A_0`, and Prop C1
kills them. A compact core must use a Darboux polynomial with a **nonzero cofactor**. Such
polynomials exist: the collision units `a, b, c` of the collinear field (c4-t3-s2-l5, whose
`L(a) = va . a` has a nonzero cofactor), and their powers `a^n1 b^n2 c^n3`. Their sign regions in
`M_c` are unbounded (their zero sets are the collision strata). Whether any nonzero-cofactor
Darboux polynomial has a **bounded** sign region in `M_c` is not known to me. That is the exact
content of S3(ii).

> **S3(ii).** Is there a compact `K` with interior in `M_c`, bounded by finitely many semialgebraic
> invariant (Darboux) hypersurfaces, containing a given rational orbit, other than the Hill-type
> sets from `E` and `L`? **Open** (`sorry` `s3ii_compact_darboux_core`).

### Prop C2 (S3(i) needs no dense orbit)

**Prop C2.** Let `P` be a compact subset of a regular energy level `Sigma`, the closure of its
relative interior, with nonempty relative interior, and suppose `phi_T(P) = P` exactly. Then no
nonempty relatively open part of `Sigma \ P` is thin: `P` is a genuine closed invariant set. If
in addition the time-`T` map on `Sigma` has a dense orbit, then `P = Sigma` or `int_Sigma P` is
empty.

*Proof.* The first part is b4-f Proposition 4 (`phi_T(P)` inside `int_Sigma P` is impossible, by
Liouville, J1); only exact equality survives. The second is b4-f Proposition 5 (a dense orbit's
tail lies in any nonempty closed invariant set, so that set is everything; else the orbit misses
it and the set has empty interior). QED.

Program part D checks an integrable instance of exact equality: the quarter turn maps the centred
square onto itself. So S3(i) is a real question only with a non-integrability premise; combined
with Prop C2, an exact `phi_T(P) = P` with `P` proper forces the time-`T` map to have **no** dense
orbit.

> **S3(i).** Is there `T` and a finite union of boxes `P` in an energy-momentum slice with
> `phi_T(P) = P` exactly, certified by a finite computation, for a set containing a
> non-integrable orbit? **Open** (`sorry` `s3i_exact_slice_box_equality`).

## 4. Thin sets: the trichotomy, corrected

### Refutation R1

The first pass's Prop B4(a) is false as stated for a general `W in R^N`. Let `Z(W)` be the zero
set of all real polynomials vanishing on `W`.

**Refutation R1.** Take `W = R^N \ Q^N`. A polynomial vanishing on `W` vanishes on `W`, which is
dense (a nonzero polynomial has a nonempty open complement meeting `W`), so it is zero; hence
`Z(W) = R^N`. But `W ∩ Q^N = empty`, which is not Zariski dense. So `Z(W) = R^N` does **not**
imply `W ∩ Q^N` Zariski dense, and the empty / finite / dense trichotomy is **not decided by
`Z(W)`**: `W_1 = R ∖ Q` (`Z = R`, `W_1 ∩ Q = empty`) and `W_2 = R` (`Z = R`, `W_2 ∩ Q = Q`
Zariski dense) share `Z` but disagree. Program part A is the finite closure-system model of this
non-injectivity: two sets with the same closure, one with dense rationals, one without.

### Prop C3 (corrected trichotomy)

**Prop C3.** With `Z(S)` the real Zariski closure:

(a) For **any** `W`: `Z(W ∩ Q^N) ⊆ Z(W)`, and `Z(W) = R^N` iff `W` lies in no proper real
algebraic set. If `W ∩ Q^N` is Zariski dense then `Z(W) = R^N`; the converse can fail (R1).
(b) For **semialgebraic** `W`: `Z(W) = R^N` iff `W` has nonempty (Euclidean) interior iff
`W ∩ Q^N` is Zariski dense in `R^N`.
(c) For a Q-**curve** `W`: `W ∩ Q^N` is finite or Zariski dense in `W`, i.e. the empty / finite /
dense trichotomy holds.

*Proof.* (a) `Z` is monotone, so `Z(W ∩ Q^N) ⊆ Z(W)`; `Z(W)` is the smallest real algebraic set
containing `W`, so `Z(W) = R^N` iff no proper variety contains `W`. If `W ∩ Q^N` is Zariski dense
then `Z(W) ⊇ Z(W ∩ Q^N) = R^N`. R1 is the failure of the converse. (b) A semialgebraic set has
Zariski closure `R^N` iff its dimension is `N` iff it has nonempty interior (J2). If `W` has
nonempty interior `U`, then `U ∩ Q^N` is dense in `U`, so `Z(W ∩ Q^N) ⊇ Z(U ∩ Q^N) = R^N` (a
nonempty open set has Zariski closure `R^N`). Conversely `W ∩ Q^N` dense gives `Z(W) = R^N`. (c)
A Q-curve has genus `0, 1, >= 2`. Genus `0` with a rational point is `P^1`, rationally
parametrised, so its rational points are dense if infinite. Genus `1` with infinitely many
rational points has positive rank, so the points are dense (the group law); genus `>= 2` has
finitely many (Faltings, J4). Genus `0` with no rational point has none. QED (b on J2, c on J4).

Program part B checks the grid lemma (a nonzero polynomial of degree `<= d` has at most `d`
roots), part C an instance of (b) (six rational points of the disk `x^2 + y^2 < 4` have an
invertible degree-`<= 2` evaluation matrix). The sibling leaf
[b4-t-termination-zero-measure-thin](b4-t-termination-zero-measure-thin.md) carries the same
correction via an elliptic-curve example (`E x P^1`, infinite but not Zariski dense); R1 is the
sharper form, since it shows the `Z(W) = R^N` half itself fails.

### The corrected thin-set questions

* **`W` (`Delta = 0` of p2).** Is `W` (a component of) a real algebraic hypersurface, or even
  semialgebraic? **Open** (`sorry` `w_delta_zero_is_algebraic`). W is defined by an infinite-time
  limit (the stable set of parabolic infinity); nothing shows it algebraic. Because `W` is not
  known semialgebraic, Prop C3(b) does not reach it, and the first pass's application of
  Prop B4(b) to it was unjustified.
* **`W ∩ Q^N`.** Empty, finite, or Zariski dense? **Open** (`sorry` `w_meets_rationals`), and by
  R1 **not decided by `Z(W)`**. The right object is `Z(W ∩ Q^N)`. If it were a curve, Prop C3(c)
  would decide the shape; `W` is expected of codimension one in a high-dimensional level, not a
  curve. Pila-Wilkie (J5) does not apply: the infinite-time `W` is not known definable.
* **`O` nowhere dense.** **Open** (`sorry` `o_is_nowhere_dense`). ND_O is used by
  t3-negative-energy-zero-measure-exceptional-set and is not proved there.
* **`omega(x)` Diophantine.** **Open** (`sorry` `omega_of_x_is_diophantine`). `omega(x)` is a
  Fourier sum of the invariant circle through `x`, not known algebraic; the frequency-line
  theorem (b4-f Theorem D) is about the frequency space, not the data space.

## 5. S1, S2, S3, S3' and the assembly

With `M = M_c`, `A_a = {answer = a}`, `F = M \ union_a int(A_a)`:

* **S1 (dynamical).** Is `union_a int(A_a)` dense in `M`? **Open.**
* **S2 (arithmetic).** Are rational-distance rational starts at the exact rational energy dense
  in `M`? The **spatial** case reduces to Hasse-Minkowski (J3, six velocity variables) and two
  hand joins (rational rotations dense in `SO(3)`; the rational points of a quadric with a
  rational point are dense). The **planar** case is **not claimed**: with `L` fixed the velocity
  set is a **ternary** quadric, where Hasse-Minkowski gives no automatic point. Program part G
  checks the exact obstruction `x^2 + y^2 + z^2 = 7` has no rational solution (no solution mod 8)
  while `7 = 2^2 + 1^2 + 1^2 + 1^2` is a sum of four squares, fixing the boundary at four
  variables.
* **S3 (coverage of interiors).** For every rational `x in int(A_a)` some certificate of the
  format accepts `x`. **Open.**
* **S3' (coverage of the boundary).** For every rational `x in F` some `V in V` has `x in
  int_V(A_a ∩ V)` with the answer locally constant, and a finite certificate. **Open.** This is
  `H0(M_c)` of CORE-c4-t3.

### Prop C4 (assembly, with the correct hypothesis)

**Prop C4.** Assume `S3 ∧ S3'`. Then every rational start of `M` is accepted by a finite
certificate: T3-rat holds.

*Proof.* Let `x in M ∩ Q^N`. By definition of `F`, either `x in int(A_a)` for some `a`, or
`x in F`. In the first case S3 accepts `x`; in the second S3' accepts `x`. QED.

**Correction of the first pass.** The first pass listed `S1` and `S2` as additional hypotheses
of this implication. They are not: the case split is by the definition of `F`. `S1` and `S2` are
needed only if one wants `F` closed nowhere dense with dense rational starts of an open piece
(r2-g9 Theorem B); they "place the exceptional rationals in `F`", they do not accept them.

**Necessity.** By Theorem A of r2-g9, acceptance of `x` through a box with `V = M` forces `x in
int(A_a)`; so S3 is necessary whenever `F ∩ Q^N` is nonempty and no `V` in `V` passes through
those points, and S3' is the residue.

**Correction carried.** `LEAF_B.md`, T3 row, says "exceptional sets of zero measure can contain
every rational point". This is false for the complement of an open semialgebraic accepted set: a
null exceptional set cannot hold every rational start of an **open** piece (r2-g9 Theorem B). It
can hold a Zariski-dense set of rational starts of a closed nowhere dense invariant set `F`
(r2-g9 Theorem C). The row should read as in b4-t-termination-zero-measure-thin section 2.

## 6. K1 to K5, and K4 as the sharp form

* **K1.** `N = int_M B` minus the good part is empty. **Open.**
* **K2.** `int_M B` is nonempty for rational-data shells. **Open.**
* **K3.** At an interior point the gap margin `delta > 0`. **Open.**
* **K5.** A good-part point has a core `S'` whose boundary a closed graph or a barrier can have.
  **Open**; the barrier half needs a compact Darboux core, S3(ii).
* **K4.** A rational `x in B` with `x` not in the interior of `B` relative to its algebraic hull
  `V_x`. **Open** (`sorry` `k4_rational_edge_start_with_zariski_dense_orbit`).

**Prop C5 (K4 sharpness).** If K4 holds at `x`, then no witness of any t2 Theorem-5 format
accepts `x`. Hence T3 (coverage of all rational `B` starts) fails for `B` for the whole
Theorem-5 format class.

*Proof.* By b4-f Proposition 3 and r2-g9 Corollary 3.1, if a Theorem-5 witness accepts `x` then
`x` lies in the relative interior of `B` inside the algebraic hull `V_x`. If `x in B` and not in
that relative interior, no such witness accepts it. QED. So a yes to K4 is the exact certificate
that T3 fails for `B`, for every Theorem-5 format. A no to K4 would be a strong rational-point
theorem. Neither is proved.

## 7. S4, S5, S6

* **S4 (negative side).** Is `B` `Pi_1`-hard or `Sigma_2`-hard relative to `X`? A total
  computable map `e -> x_e` from machine codes to rational starts in `X` with `x_e in B` iff
  machine `e` runs forever. **Open** (`sorry` `s4_B_hard_relative_to_X`). b4-f Propositions 6 to
  8 reduce it to (EX) and (TAIL), with (BND) the opposing route; (RED) and its negation are both
  open, and by b4-f Corollary 9 (RED) and T3 refute each other.
* **S5 (dynamical).** Is there a rational `x in B` outside `int B_R`? **Open** (`sorry`
  `s5_rational_b_start_outside_interior`).
* **S6 (positive side).** Is `int B_R ∩ Q^N` r.e.? **Open** (`sorry`
  `s6_interior_rationals_recursively_enumerable`).

**Prop C6.** (a) A yes to S5 makes every open-type scheme incomplete: by b4-f Theorem 3 an
open-type scheme certifies only the interior of `B_R`. (b) S6 is the best an open-type scheme
could give, the positive side of T3 for `B`. (c) A yes to S4 makes T3 impossible outright. (d) S5
and S4 are independent: S5 is about one rational point, S4 about a computable family.

*Proof.* (a) b4-f Theorem 3 (hand proof there, cited). (b, c, d) reading of the definitions. QED.

## 8. Interface with H, and what blocks the parent

**Interface with H (not a dependency used here).** Subtree H (polar band) would supply all-time
diameter bounds for the M1 sub-case and hence a *sufficient* `B`-certificate family (b4-f
section 6). H does not cover `P`, `O`, the box or Darboux classes, or K4; nothing in this leaf
assumes H, and this leaf contacts none of the H files.

**What blocks the parent.** T3 coverage is equivalent (r2-g9 Theorem A) to `B, P, O` each r.e.
relative to `X`. The bounded half is the sharp pair `{S3(i), S3(ii)}` on the certificate class,
`{K4}` as the sharp coverage-or-failure point, `{S4}` as the sharp impossibility route, `{S5, S6}`
the two halves of the positive `B` side. The thin-set half is S1, S2, S3, S3' with the corrected
trichotomy (Prop C3). This leaf proves the mechanical parts (Prop C1, C2, C3, C4, C5, C6) and
leaves every genuine obstruction open. **`what_is_left_is_open` stays a `sorry`; T3 and D are not
decided.**

## 9. Checks run

* `uv run chemlean three_bodies/leaves/b4-t-termination-bounded-thin-arithmetic.chem.py`:
  `not finished (32 theorems; resting 18 on sorry)`, exit 0, no theorem reported false. The 14
  non-`sorry` theorems are exact: the closure-system model of R1 (3), the grid lemma and the
  open-region Zariski instance (2), the quarter turn (1), the Euler start (3), the constant-slab
  and escaping-family facts (2), the ternary obstruction and the four-squares instance (2), the
  single-cycle model (1).
* `uv run chemlean --sorries` on the same file lists the 18: the 6 joins (`J1` to `J6`) and the
  11 open pieces (`s3i_exact_slice_box_equality`, `s3ii_compact_darboux_core`,
  `s4_B_hard_relative_to_X`, `s5_rational_b_start_outside_interior`,
  `s6_interior_rationals_recursively_enumerable`, `k1_k2_k3_k5_uniform_bound_and_core`,
  `k4_rational_edge_start_with_zariski_dense_orbit`, `w_delta_zero_is_algebraic`,
  `w_meets_rationals`, `o_is_nowhere_dense`, `omega_of_x_is_diophantine`), plus the aggregator
  `the_bounded_and_thin_cluster_is_open` that waits on all 11.
* `uv run ruff check` and `uv run ruff format --check` on the program: both pass.
* Not run here (deferred to the final judge): repo-wide `ruff` and `pytest`, and `--sorries` on
  `general_theorem.chem.py`. This leaf writes only its own two files, so the general theorem's
  sorry list is unchanged.
