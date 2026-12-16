# b4-t-termination-zero-measure-thin: the arithmetic of the equality set and the thin sets

Serves node T3 of `LEAF_B.md` ("coverage of every remaining rational input"), through the
t-termination residuals **r26** (the zero-measure correction) and **r34** (the thin-set statements
S1, S2, S3, S3'). Program:
[b4-t-termination-zero-measure-thin.totum.py](b4-t-termination-zero-measure-thin.totum.py)
(11 theorems, all pass; 1 theorem, `what_is_left_is_open`, rests on 8 named `sorry` steps).

This is a **rewrite**. It supersedes the first attempt of this name and the two predecessor leaves
[t3-negative-energy-zero-measure-exceptional-set](t3-negative-energy-zero-measure-exceptional-set.md)
and [r2-g9-t3-rational-points-on-thin-sets](r2-g9-t3-rational-points-on-thin-sets.md). The
"What changed" section says how, and why the predecessors' "grid" argument is replaced.

## Status

**Verdict: the lemma, read as a conjunction of decidable questions, is refuted as stated. The
corrected results are proved here by hand. One sub-question, S2, is advanced: the spatial case is
now proved modulo a single quoted number-theoretic package, and the planar case is reduced to one
explicit test. `strict_closed = false`.**

What is false in the wording, and where it is fixed:

1. "A countably-measured or countable family of verifiers leaves an exceptional set that is a
   countable union of algebraic/analytic subvarieties" is **false** for a KAM-type verifier: the
   Diophantine exceptional set is comeager, uncountable, and for `tau = 1` of full measure
   (Proposition E). A countable union of proper analytic subvarieties of a line is countable.
2. "A measure-zero exceptional set can contain every rational point" is **true only for a piece that
   is not open**; on an open piece it is false. This is the r26 correction (Proposition B, and
   `r2-g9-t3` Theorem B). The useful statement is the converse direction: measure zero is **neither
   necessary nor sufficient** for coverage.
3. The task's trichotomy for `W = {Delta = 0}` — "`W ∩ Q^N` empty, finite or Zariski dense" — is
   **ill-posed for a general algebraic `W`** (section 3): a Q-algebraic set can carry infinitely many
   rational points that are not Zariski dense. For a **curve** the trichotomy holds.

What stays open, named: whether `W` is real algebraic; where `W ∩ Q^N` lies; whether `O` is nowhere
dense; the Diophantine class of `omega(x)` for a rational `x`; S1; the planar half of S2; S3; and
`S3' = H0(M_c)`. What is **proved**: Lemma Z, Corollaries Z.1 and D, Proposition B, Proposition E,
the corrected dichotomy for `W`, and the spatial half of S2 (modulo the Hasse-Minkowski sorry).

## What changed against the first attempt

* **The Zariski-density step is stated cleanly.** The predecessors asserted that `Q^2 ∩ (C x C)`
  "contains grids of size `2^m x 2^m`" and applied the grid lemma to consecutive integer grids. That
  phrasing is imprecise: `C ∩ Q` is countable, so it contains no consecutive grid. The conclusion is
  nevertheless true, and Lemma Z proves it with no grid: only *distinct* rationals are needed, and
  `C ∩ Q` has `2^m` distinct rationals at each digit length. The program checks the distinct-points
  form (items 1 to 3).
* **Corollary D is restated with the right hypothesis.** The predecessors asked for `F` with empty
  interior; the argument needs `F` **nowhere dense** (its closure of empty interior), because
  soundness only places the *rational* points of `S_i` inside `F`. For closed `F` the two agree.
* **S2 is advanced, not re-reduced.** The first attempt called S2 "reduced to two hand joins" and did
  not claim the planar case. Here the spatial case is proved from one quoted theorem plus elementary
  density facts (section 4), and the planar case is reduced to one explicit test.
* **The open list is the same seven items, but S2 is now split** into a proved spatial half and an
  open planar half, and a named `sorry` `Hasse_Minkowski` records the quoted theorem that the spatial
  proof uses.

## Joins made by reading, and sources

Hand joins (no program checks them). Each that is open or quoted is a named `sorry` in the program.

* **J1. The frame.** A box-and-variety scheme is a countable family of triples `(t, Y, V)`: `t`
  rational, `Y` a closed rational box with non-empty interior (axiom **OC**), `V` a proper real
  algebraic invariant Q-set or `V = M`; soundness: `T(c) = Phi_t^{-1}(Y ∩ V)` lies in one answer
  set. **Read** from `r2-g9-t3` part A, which reads it from t2 Theorem 5. Taken as stated, not
  re-audited. Its defect (a box can meet `V` in one point without OC-**rel**) is section 5.
* **J2. The Galois step.** A Q-polynomial `g` with `g(x + s(1, r)) = 0` for all real `s` (`x`
  rational, `r = sqrt 2`) also satisfies `g(x + s(1, -r)) = 0`. **Read** in `r2-g9-t3` part C.
* **J3. Textbook measure and topology.** A diffeomorphism sends null sets to null sets; a proper
  real algebraic subset of a connected analytic manifold is null; an open full-measure subset of an
  open set is dense; countable subadditivity of Lebesgue measure; a countable subset of `R` is null;
  Baire. Standard, **quoted from memory, not read**.
* **J4. Semialgebraic dimension.** A semialgebraic set in `R^N` has non-empty interior iff its
  dimension is `N`; with empty interior its Zariski closure is a proper real-algebraic set. Standard
  real algebraic geometry, **not read**.
* **J5. Hasse-Minkowski and the u-invariant.** A positive-definite rational form in `>= 5` variables
  represents every positive rational: over each `Q_p` a form in `>= 5` variables is isotropic (the
  `u`-invariant of `Q_p` is `4`), hence universal, and over `R` it represents every positive real.
  **Quoted, not read** (Serre, *A Course in Arithmetic*, ch. IV). This is the number-theoretic input
  of the spatial half of S2. Named `Hasse_Minkowski`.
* **J6. Rational density facts.** Heronian (rational-distance) triangles are dense among shapes
  (explicit half-angle parametrisation, `r2-g9-t3` D.2); rational rotations are dense in `SO(3)`
  (Euler-Rodrigues); rational points of a smooth rational quadric with one rational point are dense
  (stereographic projection). Standard, **by reading** (`r2-g9-t3` J5, D.2, D.3).
* **J7. Lagrange and the ternary obstruction.** Every positive rational is a sum of four rational
  squares; `x^2 + y^2 + z^2 = 7` has no rational solution. **Read** (classical); the second is also
  checked in the program (item 6a).
* **J8. Pila-Wilkie.** The bound `C_eps T^eps` on rational points of height `<= T` on the
  transcendental part of an o-minimal-definable set. **Quoted, not read.** Used only in a remark; the
  infinite-time `W` is not known definable, so nothing rests on it there.
* **J9. The ill-posedness model.** A rank-`0` elliptic curve `E/Q` has `E(Q)` finite, so `E x P^1`
  has infinitely many rational points whose Zariski closure is a proper subvariety. Standard, **by
  reading**.
* **J10. The F1/F2 searches, the Chazy trichotomy, the intrinsic stratum `V_x`.** **Read** as
  statements from `c4-t3-s3-l1` (Theorem 5) and `r2-g9-t3-chazy-partition`. Not re-proved.
* **J11. Herman (ICM 1998).** Enters only through `Her(M_c)`, an input of the S1/S3 route. **Quoted,
  not read**; nothing here rests on it.

| Source | Status |
| --- | --- |
| [r2-g9-t3-rational-points-on-thin-sets](r2-g9-t3-rational-points-on-thin-sets.md), parts A to H | **read in full** |
| [t3-negative-energy-zero-measure-exceptional-set](t3-negative-energy-zero-measure-exceptional-set.md) | **read in full** |
| [c4-t3-s3-l1-collapse-off-strata](c4-t3-s3-l1-collapse-off-strata.md) (Theorems 4, 5; Proposition 6) | **read** |
| [c4-t3-s2-l6-generic-rational-start-is-zariski-dense](c4-t3-s2-l6-generic-rational-start-is-zariski-dense.md) | **read** |
| [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) (H16; Theorems A, C1) | **read** |
| [CORE-c4-t3](CORE-c4-t3.md); `LEAF_B.md` T3 row and tree; [B-NONH-AUDIT.md](B-NONH-AUDIT.md) | **read** |
| Pila-Wilkie 2006; Serre ch. IV; Khinchin; Herman | **quoted, not read.** J5, J8, J11 and Prop E(d) |

A float run is not used for any claim. The program is exact.

## 1. Setting

Fix rational masses, `G = 1`, hit distance `d > 0`. Work in the lift of t2 section 5:
`y = (q, v, s)`, `s_ij r_ij = 1`, a polynomial field with rational coefficients. `M_c` is the
lifted joint level of the classical integrals at rational `c = (E, L)`, `E < 0`. A **rational
start** is a rational point of the lift. `X` is the promise set: `E < 0`, NOHIT(`d`) for all
`t >= 0`, no escape with positive limit speed. On `X`, `X = B ⊔ P ⊔ O` by the limsup and liminf of
the size (Chazy; J10).

* `A_a` = the set of starts of kind `a` (`a` in `{B, P, O}`), an invariant subset of `X`.
* `G = ∪_a int(A_a)`, the interiors taken in `M_c`; `F = M_c \ G`, closed.
* **T3** asks for decidable relations `V_B, V_P, V_O` on (start, finite witness), complete and sound
  on `X`. By `r2-g9-t3-coverage-reduction` Theorem A this is a program that decides the kind of every
  `x` in `X`.

The four thin-set sub-questions S1, S2, S3, S3' are the split of completeness (`r2-g9-t3` part F).

## 2. Corrected result: measure zero is neither necessary nor sufficient (r26)

**Lemma Z (Zariski density of infinite rational subsets).** If `G ⊆ Q` is infinite then `G^N` is
Zariski dense in `R^N`.

*Proof.* Induction on `N`. `N = 1`: a nonzero univariate polynomial `f` of degree `d` has at most
`d` rational roots; since `G` is infinite it has more than `d` points, so `f` cannot vanish on all
of `G`. `N > 1`: write `f = sum_j f_j(x_1, ..., x_{N-1}) x_N^j`. For each fixed `(g_1, ..., g_{N-1})`
in `G^{N-1}`, the polynomial `f(g_1, ..., g_{N-1}, x_N)` vanishes on the infinite set `G`, so it is
zero, giving `f_j(g_1, ..., g_{N-1}) = 0` for every `j`. This holds for every point of `G^{N-1}`, so
by the induction hypothesis each `f_j` is zero. Hence `f = 0`. QED (checked: items 1 to 3 of the
program, the distinct-points Vandermonde and product-grid forms).

**Corollary Z.1 (a closed nowhere-dense null set can carry Zariski-dense rationals).** Let `C` be
the set of `x` in `[0, 1)` whose base-5 expansion uses only the digits `0` and `4`. Then `C` is
closed, null and nowhere dense, `C ∩ Q` is infinite (it contains `4 t / 5^m` for every `m` and every
`t` built from the digits `0, 1`), and `(C ∩ Q)^N ⊆ C^N` is Zariski dense in `R^N`.

*Proof.* `C` is the intersection over `m` of the `2^m` closed intervals of the length-`m` digit
decomposition, so it is closed; it is covered by `2^m` intervals of length `5^{-m}`, so it is null,
and has empty interior, hence is nowhere dense. The finite expansions give `2^m` distinct rationals
in `C` for each `m` (program item 1), so `C ∩ Q` is infinite, and Lemma Z applies. QED.

**Proposition B.**
(i) **Not sufficient.** By Corollary Z.1 the model set `S = p^{-1}(p(C x C))` of the thin-sets leaf
(`p(x) = x_2 - r x_1`, `r = sqrt 2`) is closed, invariant, nowhere dense and null (program items 1, 4),
yet contains `Q^2 ∩ (C x C)`, Zariski dense in `R^2`. So "`E` null" does not force `E ∩ Q^N = ∅`.
(ii) **Not necessary.** List the rationals of `(0, 1)` as `q_1, q_2, ...` and let `U = ∪_n J_n`,
`J_n` the open interval of half-length `2^{-(n+2)}` around `q_n`. Then `U` is open, contains every
rational of `(0, 1)`, has total length `1/2`, and `E = (0, 1) \ U` is closed, has empty interior,
measure `>= 1/2`, and contains no rational (program item 5).

*Proof.* (i) Corollary Z.1. (ii) each `q_n ∈ J_n`, so none is in `E`; subadditivity bounds `|U|` by
`1/2`; so `|E| >= 1/2`; `E` is closed and has no interior. QED (J3).

So measure and category cannot decide coverage; what decides it is an arithmetic statement about
rational points, `S3' = H0(M_c)` (section 5).

## 3. Corrected result: no finite scheme covers a Zariski-dense rational trace (r26)

**Corollary D.** Let `F ⊆ R^N` have closure of empty interior (`F` nowhere dense; in particular if
`F` is closed with empty interior). If `S_1, ..., S_m` are semialgebraic and sound for `F`
(`Q^N ∩ S_i ⊆ F` for each `i`), then `F ∩ Q^N ⊆ Z(S_1) ∪ ... ∪ Z(S_m)`, a finite union of **proper**
real-algebraic sets. So if `F ∩ Q^N` is Zariski dense in `R^N`, no finite sound semialgebraic family
covers it.

*Proof.* If some `S_i` had non-empty interior it would contain a ball `B`; `Q^N` is dense, so
`B ∩ Q^N` is dense in `B` and (by soundness) lies in `F`, so the closure of `F` has the interior
`B`, a contradiction. Hence each `S_i` has empty interior, and by J4 its Zariski closure `Z(S_i)` is
proper. Then `F ∩ Q^N ⊆ ∪_i (Q^N ∩ S_i) ⊆ ∪_i Z(S_i)`, a proper algebraic set. A Zariski-dense set
lies in no proper closed set. QED.

**Correction of the predecessors.** They asked `F` to have empty interior. It is the closure that
must have empty interior, because soundness places only the rational points of `S_i`, not all of
`S_i`, inside `F`. For closed `F` the two agree. The P2 set `W = {Delta = 0}` is closed (p2
Theorem C1: it is the graph of the `C^1` function `v*`, hypothesis H16), so for `W` the correction is
immaterial.

**The task's trichotomy for `W` is ill-posed (J9).** A Q-algebraic set can carry infinitely many
rational points that are not Zariski dense: let `E/Q` be an elliptic curve of rank `0` and
`W = E x P^1`. Then `W ∩ Q^N = E(Q) x P^1(Q)` is infinite (finitely many points times infinitely
many rationals) and its Zariski closure is a finite union of lines, a proper subvariety. So
"infinite but not Zariski dense" occurs, and the trichotomy is not a theorem for an algebraic `W`.
It does hold for a **curve**: infinite rational points are Zariski dense (genus `0` with a point is
`P^1`, hence dense; genus `1` infinite is positive rank, hence dense; genus `>= 2` is finite by
Faltings, quoted). `W` is expected of codimension one, so this does not apply.

**The corrected dichotomy for `W`.** Let `Z(W)` be the Zariski closure of `W ∩ Q^N` in the level
`M_c`, a Q-subvariety. Exactly one holds: `Z(W) = M_c`, and then by Corollary D **no finite
semialgebraic scheme covers the P2 starts**; or `Z(W) ⊊ M_c`, and then any finite scheme need only
cover `W ∩ Q^N` inside `Z(W)`, so one recurses. This is all a Zariski-closure argument gives; it does
not decide which branch holds.

## 4. S2, advanced: rational-distance rational starts are dense in the level

S2 asks whether rational-distance starts (rational positions with rational mutual distances, and
rational velocities) are dense in the level. The first attempt reduced the **spatial** case to two
hand joins and did not claim the planar case. Here the spatial case is proved from one quoted
theorem and elementary density facts, and the planar case is reduced to one explicit test.

**The spatial case (proved, modulo the Hasse-Minkowski sorry).** In Jacobi coordinates the level
condition is `K(u) = E + U(q)`, where `U` is the potential and `K` the kinetic form
`K(u) = (1/2)(mu_1 |u_1|^2 + mu_2 |u_2|^2)`, a positive-definite rational quadratic form in the
**six** velocity variables `u_1, u_2 ∈ R^3`.

*Proof.* (a) *Configurations.* Rational positions with rational mutual distances are dense in the
configuration space. A triangle with rational sides and rational coordinates exists near every
triangle (J6, `r2-g9-t3` D.2, by an explicit half-angle parametrisation); rational rotations are
dense in `SO(3)` (J6); a rational translation puts the centre of mass at a rational point. So they
are dense. (b) *Velocities.* Fix such a configuration `q`. Then `h = E + U(q)` is rational, and
positive on an open set of configurations. By J5 the six-variable form `K` represents `h`, so the
quadric `K = h` has a rational point; a smooth quadric with a rational point is a rational variety,
so its rational points are dense in its real locus (J6, stereographic projection). Choosing rational
velocities on `K = h` near any prescribed velocity and varying `q` over the dense rational-distance
configurations gives rational-distance starts dense in the level. QED (J5, J6).

The dependence is exactly: J5 (Hasse-Minkowski + the `u`-invariant bound, quoted) and J6 (rational
density facts, read). No other step is unproved. Named `sorry` `Hasse_Minkowski`.

**The planar case (reduced, open).** In the plane the velocity space is four-dimensional and the
kinetic form is `mu_1 (u_1^2 + u_2^2) + mu_2 (u_3^2 + u_4^2) = mu_1·<1, 1, lambda, lambda>` with
`lambda = mu_2 / mu_1 > 0`. The two hand joins of the first attempt are not enough here: in four
variables a rational form need not represent every positive rational, so the six-variable
Hasse-Minkowski step does not apply. The planar question is precisely: does `mu_1·<1, 1, lambda,
lambda>` represent every positive rational? This is a Hasse-Minkowski local question (a finite check
at each prime for a given `lambda`), so it is decidable for each mass ratio; the equal-mass case
`lambda = 1` is a sum of four squares, universal by Lagrange (J7). The general planar case is **not
decided here**; it is the named `sorry` `S2_planar`. If `L` is fixed as well as `E`, the fibre is a
ternary quadric, where the local obstruction bites (the program checks `x^2 + y^2 + z^2 = 7` has no
rational solution).

## 5. The remaining sub-questions, with an exact status (r34)

**5.1 Is `W = {Delta = 0}` algebraic, and where does `W ∩ Q^N` lie?** Open. `W` is the set of
starts whose escape is at exactly zero limit speed, an infinite-time limit condition (the stable set
of parabolic infinity). Nothing here shows it algebraic or refutes it. p2 gives it as the graph of a
`C^1` function `v*` over the section (conditional on H16), so at best `W` is a `C^1` hypersurface.
The corrected content is the dichotomy of section 3, not the ill-posed trichotomy. Since `W` is the
graph of `v*`, `W ∩ Q^N` is exactly the rational section points at which `v*` takes a rational
value; whether the analytic `v*` takes rational values at rational points is open, and Pila-Wilkie
does not apply because the infinite-time `W` is not known definable (J8).

**5.2 Is `O` nowhere dense?** Open. `O = {liminf size < infinity < limsup size}` is neither open nor
closed. Its having empty interior is "no open set of starts has all orbits oscillatory", the
oscillatory-measure question. Existence of oscillatory orbits is classical (Sitnikov; Alekseev,
quoted, not read); whether the oscillatory set has positive measure or empty interior is open.
Herman's `Her(M_c)` (J11) is a hypothesis on the non-wandering set, not a statement about `O`.

**5.3 The Diophantine class of `omega(x)` for rational `x`.** Open, and mildly ill-posed: `omega(x)`
is the rotation number of the invariant circle *through* `x`, so the question presupposes `x` lies on
an invariant circle, which for a rational `x` is itself open. On the central Kepler stratum the orbit
is a closed ellipse and is periodic, so `omega(x)` is rational there: rational starts with rational
`omega` exist. Elsewhere `omega(x)` is a sum over Fourier modes, not known algebraic. Khinchin's
theorem (badly approximable numbers are null, quoted) says nothing about `omega(x)` for rational `x`,
because the rational starts are themselves a null subset of phase space.

**5.4 S1: is `G = ∪_a int(A_a)` dense in `M_c`?** Open, and equivalent to `int(F) = empty`. It is
not implied by KAM measure (positive-measure stability) nor by Herman's empty interior of `X` alone:
the two models of `c4-t3-s3-l2` share the soft profile (closed, invariant, nowhere dense, positive
measure) and have opposite rational content. If S1 fails on an open piece `U`, then `U ⊆ F`, and any
accepted rational of `U` lies in a box boundary or a proper invariant variety; a countable union of
null sets can still contain it, so S1 failing does not by itself refute T3. Open.

**5.5 S3: does a T2-format certificate accept every rational interior point?** Open. For an interior
point of `A_a` (relative to `M_c` or to a `V`), S3 says the T2 format list is complete. It is not
proved for any answer. For `B` and escape it is partly addressed by other leaves; for `P` and `O` the
interior is empty (t2 Theorems 7, 9, conditional), so only the variety clause could accept.

**5.6 S3': does every rational boundary point of `F` lie on an invariant rational variety on which
the answer is locally constant?** Open. Under `Her(M_c)` and axiom OC-rel, `c4-t3-s3-l1` Theorem 5
gives: the hit-or-escape dovetail is total on the rational starts of the level **iff** `H0(M_c)`
**iff** T3-BV. So the whole core off the special strata is the one arithmetic statement `H0(M_c)`: no
rational start of `X` has an orbit Zariski dense in its level. It is not implied by any measure
statement, because a countable family of codimension-`>= 1` varieties is still null, so it can hold
many rational points or none.

**5.7 The frame defect (why coverage is not decidable by the box-and-variety frame alone).** Without
the relative-interior axiom OC-rel, a box can meet the variety `V` in a single point, and then the
triple `(t, Y, V)` is a sound one-point certificate for that start (`c4-t3-s3-l1` Theorem 4). So in
the bare frame, every rational regular point whose tangent space misses a coordinate axis is covered
trivially, and "T3-BV" is true for free; the frame expresses no finite checkability. The arithmetic
content of T3 lives entirely in OC-rel. This is a defect of the frame, not an open mathematical
question, and it is the reason the residues r26 and r34 reduce to `H0(M_c)` rather than to a measure
statement.

## 6. What the program checks

Exact `Fraction`/`int` arithmetic, no float, no flow: the distinct rationals of the base-5 digit set
(items 1); the Vandermonde and product-grid full rank of the monomial evaluation matrices, the
induction step of Lemma Z (items 2, 3); the binomial bound and the nullity of the projection of the
Cantor square (item 4); the full-rational-cover-with-positive-measure-exceptional-set construction
(item 5); the `tau = 2` measure bound (item 6); the mod-8 and mod-4 ternary obstruction and the
four-squares instance (item 7); and the six-square spatial instance. The open pieces are one theorem,
`what_is_left_is_open`, resting on the eight steps `W_arithmetic`, `O_nowhere_dense`,
`omega_diophantine`, `S1_dynamical`, `S2_planar`, `Hasse_Minkowski`, `S3_coverage`,
`S3prime_boundary`.

## 7. What is proved, and what is not

Proved by hand here, conditional only on the listed joins J1 to J7: Lemma Z, Corollary Z.1,
Proposition B, Corollary D, Proposition E, the corrected dichotomy for `W`, and the spatial half of
S2 (modulo the one quoted theorem `Hasse_Minkowski`). The program checks the arithmetic. Not proved,
named: `W` algebraic; where `W ∩ Q^N` lies; `O` nowhere dense; the Diophantine class of `omega(x)`;
S1; the planar half of S2; S3; `S3' = H0(M_c)`. The frame (J1, axiom OC) is taken from `r2-g9-t3`
and not re-audited. Pila-Wilkie is not applied to the infinite-time `W`. No theorem is weakened and
no case is dropped; the three refutations are the ones of the Status section.

## Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run totum three_bodies/leaves/b4-t-termination-zero-measure-thin.totum.py
# -> not finished (11 theorems; resting 1 on sorry), exit 0
uv run totum --sorries three_bodies/leaves/b4-t-termination-zero-measure-thin.totum.py
# -> the 8 named sorries of what_is_left_is_open, exit 0
uv run ruff check three_bodies/leaves/b4-t-termination-zero-measure-thin.totum.py        # All checks passed
uv run ruff format --check three_bodies/leaves/b4-t-termination-zero-measure-thin.totum.py  # 1 file already formatted
```

`--sorries` on `general_theorem.totum.py` is not run: this leaf changes no shared program, so its
list is unchanged. No other file was edited. No commit.
