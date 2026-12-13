# c4-herman-full-level-analysis: the explicit start, tested against the level

Companion to `c4-herman-full-level-search.md` (first pass) and to
`c4-herman-full-level-analysis.chem.py`. It carries the existence question of `CORE-c4-t3.md`
section 6 (the proposed lemma `c4-t3-s2-l7`) one step further: it tests the strongest exact
example, the 3-4-5 lifted-rational start, against the precise level, and tests the strongest
impossibility route. It reaches a verdict in `c4-herman-full-level-verdict.md`.

## Status

**Open.** No exact example is proved. No impossibility is proved. The 3-4-5 start passes every
check that does not depend on the unknown invariant subvarieties: it is lifted-rational, lies on
the level, the level is smooth there, and it is off every *named* invariant stratum. Whether its
orbit is Zariski dense in its level is exactly Problem 3 of Albouy-Cabral-Santos at one level, and
that is open. The nearest impossibility-type theorem I found (a projective "wild vector field" theorem)
does not apply, and no theorem confines the orbit.

What was read for this note (sources in section 0):

- First hand: `c4-herman-full-level-search.md` (all), `CORE-c4-t3.md` (all),
  `c4-t3-s2-l6-generic-rational-start-is-zariski-dense.md` (all),
  `c4-t3-s2-l3-codimension-two-strata.md` (sections 1 and 2),
  `c4-t3-s2-l4-standard-strata-exact.md` (header and section references), `LEAF_B.md` T3 row,
  `CONTINUE.md` c4 row.
- The companion program was run: `uv run chemlean` gives 12 theorems, `--sorries` gives none.
- Outside sources: section 0, with the same read/not-read marks as the first pass, plus three
  new ones for this pass.

## 0. Sources, and how far each was read

| Source | Status |
| --- | --- |
| M. Herman, *Some open problems in dynamical systems*, ICM 1998, Documenta Math. Extra Volume II, 797-808 | read in part in the first pass (sections 7.1-7.3). Not reopened. Its Question 7.3 is quoted in `c4-herman-full-level-search.md` section 3. |
| A. Albouy, H. E. Cabral, A. A. Santos, *Some problems on the classical n-body problem*, CMDA 113 (2012) 369-375, arXiv:1305.3191 | **read this pass** (Problem 3 and Problem 7 and their comments, from the ar5iv full text). |
| A. J. Maciejewski, M. Przybylska, T. Combot, *Non-integrability of the n-body problem*, JEMS 2025, arXiv:2502.01426 | **abstract read this pass.** Theorem 1.1 is used only for the statement that the planar problem on a common energy-angular-momentum level is not integrable except at `(0,0)`. |
| "A differential analogue of the wild automorphism conjecture", arXiv:2211.02122 | **abstract read this pass.** Used only as the nearest impossibility-type statement, and only to say why it does not apply (section 6). |
| Artebani? no. Zariski dense orbit conjecture (Medvedev-Scanlon; Amerik-Bogomolov-Rovinsky) and its partial proofs | **search summaries only, not read.** Nothing here rests on them. They are cited only to record that the analogous vector-field statement is not available. |
| Albouy, *Integral manifolds of the n-body problem*, Invent. Math. 114 (1993); McCord-Meyer-Wang, Mem. AMS | **search summaries only.** Used only for the identification of the integral manifold with the joint energy-angular-momentum level, which is also `c4-herman-full-level-search.md` J5. |
| All other sources listed in `c4-herman-full-level-search.md` section 1 | as marked there. Nothing new rests on them. |

No float is used. The program is exact (`Fraction`). No numerical orbit was integrated.

## 1. Joins made by reading (no program checks them)

- **J1 (sign sheets and the polynomial level).** The physical lift has `s_ij = 1/r_ij > 0`, where
  `r_ij = |q_i - q_j|`. The equation `s_ij r_ij = 1` is not polynomial in `q`; the polynomial
  equation satisfied by the physical states is `s_ij^2 r_ij^2 = 1`, with `r_ij^2 = (q_ix-q_jx)^2 +
  (q_iy-q_jy)^2`. The physical sheet `s > 0` is not an algebraic set. So the honest Zariski target
  is a component of the polynomial variety cut out by the squared lift equations together with
  `H = E0`, `J = J0`, centre of mass `0`, momentum `0`. The program's rank check uses exactly these
  polynomial equations (its `level_gradients`).
- **J2 (which component).** An orbit cannot be Zariski dense in a variety larger than the
  irreducible component that contains it. If the polynomial level is reducible over R, the target
  `V_x = M_full` is impossible as stated, and the target must be the component through `x0`. The
  first pass and `c4-t3-s2-l6` section 2 already flag this; it is not checked here.
- **J3 (the sign choice is not controlled by a simple parity argument).** One might hope that a
  polynomial relation cannot distinguish `s_ij` from `-s_ij` because `r_ij` involves a square root.
  It cannot be concluded that way: the energy `H = (1/2) sum |v_i|^2 - sum s_ij` is linear in
  `s_ij`, and `H = E0` is one of the level equations. Along the orbit `s_ij = +1/r_ij`; flipping
  one sign changes `H`. So the algebraic closure need not contain the mirror sign sheets. The
  correct statement is only J1/J2: use the polynomial level, and take the component through `x0`.
- **J4 (the integral manifold is the joint level).** Same as first-pass J5. The level is energy
  plus angular momentum, after removing centre of mass and linear momentum, not the energy surface.
  This is the object of Problem 3 of Albouy-Cabral-Santos and of Birkhoff-Herman Problem 7.
- **J5 (Zariski is weaker than Euclidean, and is the core's target).** The core uses only the
  algebraic closure (`c4-t3-s3-l4` Theorem 4 needs `V_x = W`, not topological density). The
  literature's density questions (Herman Question 7.3, Problem 7, the quasi-ergodic conjecture) are
  topological. Zariski density is strictly weaker and is the right target here.
- **J6 (rationality is the whole difficulty).** Zariski density is *not* an algebraic-genericity
  statement. The set of points with a Zariski-dense orbit, when nonempty, is typically Zariski open
  dense; but the rational points of an irreducible Q-variety can all lie in a countable union of
  proper invariant Q-subvarieties. So even a theorem "the generic point has a Zariski-dense orbit"
  would not give a rational example. This is why `c4-t3-s2-l6` needs its density hypothesis Dens
  and why the core reduces to the arithmetic statement `H0(M_c)`.
- **J7 (no effective bound is known).** `V_x = M_full` is decided by the orbit ideal
  `I_x = {P : (L^k P)(x) = 0 for all k >= 0}`. This is a countable set of exact linear conditions,
  and `I_x` is finitely generated, but there is no known bound on the degree in which it is
  generated. A finite certificate therefore needs a degree bound (PB in `CORE-c4-t3` section 5),
  which is open.

## 2. The exact question, restated

Planar three-body problem, `G = 1`, masses `(1,1,1)`. Work in the lifted variables
`(q, v, s) in R^15` of the program, with the polynomial lift equations
`s_ij^2 |q_i - q_j|^2 = 1`. Let `E` be the energy and `J` the (one-component) angular momentum.
For a rational level `c0 = (E0, J0)` with `E0 < 0`, `J0 != 0`, and `E0 J0^2` not a relative-
equilibrium value, let `M_full(c0)` be the component through `x0` of

    { s_ij^2 |q_i-q_j|^2 = 1,  H = E0,  J = J0,  sum q_i = 0,  sum v_i = 0 }.

The target is an explicit lifted-rational `x0` in `M_full(c0)` with `V_x0 = M_full(c0)`
(Zariski closure), where `V_x` is the real Zariski closure of the orbit in `R^15`.

Four distinctions the question needs, kept from the first pass and sharpened here:

1. **Zariski vs topological.** `V_x0 = M_full` is the algebraic statement. "The orbit fills its
   level" is the topological statement, strictly stronger. The core needs only the algebraic one
   (J5), and this note targets only that.
2. **One orbit vs all integral curves.** Problem 7 (Birkhoff-Herman) asks whether the *union of all
   escaping orbits* fills the integral manifold densely. The c4 target is one orbit. They are
   different; Problem 7 being open says nothing directly about one orbit, though it shows the
   density phenomenon is not settled even for a whole class.
3. **The precise level.** Energy alone is not enough: `J` is a polynomial integral not constant on
   the energy surface, so the algebraic closure of any orbit is contained in a joint level and can
   never be the energy surface. The right level is `M_full(c0)` as above (J4), and, if the
   polynomial level is reducible, its component through `x0` (J2).
4. **Rational vs real.** A real start with generic coordinates is not the core's object. The core's
   inputs are rational. `x0` must be lifted-rational: rational `q`, `v`, and rational `s_ij`, i.e.
   rational mutual distances. A start with rational `q` but irrational `r_ij` has a Q-closure that
   is a union of Galois conjugates (`c4-t3-s2-l4` correction 1) and is not handled by any leaf.

## 3. The strongest example, tested

**The start.** `x0` is the 3-4-5 triangle, centre of mass and total momentum zero:

    q1 = (-1, -4/3),  q2 = (2, -4/3),  q3 = (-1, 8/3),
    v1 = (1/10, 1/7),  v2 = (1/11, -1/13),  v3 = -(v1 + v2),
    s12 = 1/3,  s13 = 1/4,  s23 = 1/5.

**What the program proves exactly** (`c4-herman-full-level-analysis.chem.py`, 12 theorems, no
sorries):

1. `D(H) = 0` and `D(J) = 0` as polynomial identities on the 15-variable lift, so `H` and `J` are
   conserved for the lifted field (not merely checked at a sample).
2. The mutual distances are `3, 4, 5`; `s_ij^2 r_ij^2 = 1` and `s_ij > 0`; centre of mass and total
   momentum vanish. So `x0` is lifted-rational and on the physical sheet.
3. `E0 = -111318551/150300150`, `J0 = 381/715`, `E0 J0^2 = -5386370727237/25612398061250`. So
   `E0 < 0`, `J0 != 0`, and `E0 J0^2` is neither `-9/2` (Lagrange) nor `-25/4` (Euler).
4. The nine level equations (2 centre of mass, 2 momentum, energy, angular momentum, 3 lift
   equations) have gradients of rank 9 at `x0` in 15 variables. So the polynomial level is smooth
   of dimension 6 at `x0`, with no collision (`s` finite forces `r != 0`).
5. `x0` is off the collinear stratum (`cross2 = 12 != 0`), off all three isosceles strata, off the
   Lagrange stratum, and off the Euler stratum, using the exact membership tests of
   `c4-t3-s2-l4`.

**What this does not prove.** `V_x0 = M_full(c0)`. Points 1-5 remove only the *named* obstructions.
An unnamed proper invariant algebraic subvariety through `x0` would still trap the orbit, and the
program cannot see it. That is exactly the gap.

**Why this is the strongest checkable example.** The start is as generic as a rational state can be
while staying on a rational level: scalene, non-collinear, non-isosceles, non-homographic, rational
distances. If any explicit rational start is Zariski dense, a start of this shape is the natural
candidate. Its arithmetic is fully checked. The only missing input is the classification of
invariant subvarieties.

**A finite next step, not taken here.** Compute the degree-`<= d` part of the orbit ideal of `x0`
modulo the level ideal, for `d = 2, 3, ...`, by exact Taylor coefficients of the orbit. If the
degree-`<= d` part equals the level ideal's for increasing `d`, that is checked evidence for
codimension one up to degree `d` (the Darboux-search route of `CORE-c4-t3` section 6(a)). It is
evidence, not proof, until a degree bound is known (J7). The first pass's section 6.1 proposed
this; it remains undone.

## 4. Homographic and special strata, and collisions

**Central configurations.** For three equal masses the central configurations are exactly the
equilateral triangle (Lagrange) and the collinear Euler configurations. Hence the homographic
solutions (relative equilibria and homothetic motions) are exactly the Lagrange and Euler strata
(up to time scaling and rotation). `x0` is off both (section 3, point 5), and off the collinear
stratum, so it is not homographic.

**Isosceles.** The three isosceles strata (one for each choice of equal side) are invariant. `x0`
is scalene with side lengths `3, 4, 5`, and the exact tests of `c4-t3-s2-l4` put it off all three,
including the velocity conditions.

**Lower-dimensional strata.** The only planar "lower-dimensional 3-body problem" with an extra
algebraic constraint is the one where one body sits at the centre of mass and the other two are
symmetric. With equal masses, `q3 = 0`, `v3 = 0` and `q1 + q2 = 0`, `v1 + v2 = 0` force the three
bodies to be collinear (the origin is the midpoint of `q1` and `q2`). So this stratum is contained
in the collinear stratum and is avoided. The Sitnikov stratum is spatial and not part of the planar
problem.

**The Lagrange/Euler critical levels.** The program excludes the critical values `E0 J0^2 = -9/2`
and `-25/4`, so `M_full(c0)` is a non-critical integral manifold and is smooth at `x0`
(point 4). This matters: on a critical level the relative-equilibrium orbit is a lower-dimensional
invariant set and the level is singular there.

**Collisions and regularization.** The lift excludes collisions: `s_ij` finite and
`s_ij^2 r_ij^2 = 1` force `r_ij > 0`. A collision sends some `s_ij -> infinity` in finite time, so
the lifted maximal integral curve can leave every compact set at finite time. This does not damage
the Zariski closure: the closure of the (possibly finite-interval, unbounded) real-analytic arc is
still a real algebraic set, and the density question is unchanged. Regularization is not needed for
the algebraic statement. The total-collision set lies outside the lift. So collisions are neither
an obstruction nor a source of extra invariant subvarieties *through* `x0`.

## 5. Route (a): is there a proved example?

**No.** What the literature contains:

- **Problem 3 of Albouy-Cabral-Santos** (read first hand, section 0): "In the three-body problem with given
  masses, is there an algebraic invariant subvariety in the phase space besides the known ones?"
  The known ones are the energy/angular-momentum levels, the isosceles problem, the homographic
  solutions with a given central configuration, and lower-dimensional sub-problems. This is the
  exact algebraic form of the c4 target at one level: `V_x0 = M_full(c0)` holds iff `x0` lies on no
  proper invariant algebraic subvariety of the level. Problem 3 is open, and no source read answers
  it at any level.
- **Problem 7** (read first hand): Birkhoff-Herman, whether escaping solutions fill the integral
  manifold densely. Open even for zero angular momentum in the plane (Albouy-Cabral-Santos comment).
  About all escaping orbits, not one orbit, and topological, not Zariski.
- **Herman's Question 7.3** (first pass, read in part): the non-wandering set on the energy surface
  is nowhere dense. Open. A different level and a different property.
- **Non-integrability.** Maciejewski-Przybylska-Combot (abstract read): the planar problem on a
  common energy-angular-momentum level is not integrable except at `(0,0)`. This rules out a
  rational first integral (codimension-one, level-set obstruction) and is *evidence for* Zariski
  density, but it is not a proof: `c4-t3-s2-l3` Theorem A gives a D-variety over Q with no rational
  first integral and infinitely many invariant curves in no invariant surface. So non-integrability
  does not give density.
- **Density-type results.** Guàrdia-Paradela (first pass, read in part) give an orbit locally dense
  in a codimension-two normally-parabolic invariant submanifold, not in the full level, for at
  least two distinct masses. This shows dense-type behaviour occurs in the three-body problem but
  does not reach the c4 target.

So route (a) gives **no proved example**. The 3-4-5 start is the strongest candidate but its
density is unproved.

## 6. Route (c): is there an impossibility theorem?

**No theorem read rules out a Zariski-dense orbit from a rational start.** The candidates and why
each fails:

1. **Bruns / Julliard-Tosel.** Every first integral algebraic in positions, momenta and time is a
   function of the classical integrals. On `M_full` the classical integrals are constant, so every
   algebraic first integral is constant. This kills an invariant hypersurface that is the level set
   of an algebraic integral. It does not kill a proper Darboux hypersurface or a codimension-two
   orphan (first-pass J6, section 5). So it does not kill Zariski density.
2. **Darboux polynomials.** The available general theorem (Maciejewski-Przybylska 2004) needs
   `deg V > 2` for the potential and does not cover the inverse-distance potential. A degree-bounded
   Darboux search is a finite computation per degree, but no degree bound is known.
3. **Generic-density / ZDO theorems.** The Medvedev-Scanlon Zariski dense orbit conjecture and its
   proved cases concern *self-maps*, not flows; the search found no vector-field analogue in the
   dimensions and setting here. More importantly, even a theorem "the generic point has a
   Zariski-dense orbit" would not give a *rational* example (J6).
4. **The projective wild-vector-field theorem** (abstract read, arXiv:2211.02122). If a *projective*
   variety over an algebraically closed field of characteristic zero carries a global algebraic
   vector field with *no* proper invariant subvarieties, then it is an abelian variety. This is the
   nearest impossibility-type statement found, and it does not apply: `M_full` is affine, the
   hypothesis is "no proper invariant subvarieties at all" (stronger than "one orbit dense"), and
   the conclusion would not forbid a single dense orbit. It cannot be used to rule out an example.
5. **Ergodicity / Hamiltonian structure.** Hamiltonian flows can have dense orbits (ergodic
   geodesic flows, the quasi-ergodic conjecture of Cheng, first pass section 4.5). There is no
   Hamiltonian obstruction to density. So route (c) cannot come from the conservative structure.
6. **Rationality could in principle force confinement.** The one genuinely open possibility on the
   impossibility side: `Z_all(c0)`, the union of proper invariant Q-subvarieties, might contain every
   rational point of the level (`H0(M_c)` is false). No theorem proves this, and the known
   non-integrability results point the other way for the generic point. It is the arithmetic
   obstruction identified in `CORE-c4-t3` section 4.3 and `c4-t3-s3-l1` Theorem 5.

**One definitional impossibility to exclude first.** If the polynomial level is reducible over R,
then `V_x != M_full` for every orbit, by J2. The program does not check irreducibility. This is not
a mathematical obstruction to the example; it says the target must be stated as the component
through `x0`.

## 7. What the test shows, and the exact remaining gap

The example passes every prerequisite and fails no check. The impossibility route has no theorem.
The gap is one statement, in its sharpest form:

> **(D)** The explicit lifted-rational point `x0` lies on no proper invariant real-algebraic
> subvariety of the irreducible component of the polynomial level through `x0`.

`(D)` is exactly `V_x0 = M_full(c0)` restated (the orbit closure is the smallest invariant
algebraic set containing the orbit's point). Its truth gives **EXAMPLE**. Its falsity says this
start fails; ruling out every rational start is the stronger statement that `Z_all(c0)` contains
every rational point of the level, which gives **IMPOSSIBLE** only if it holds at every rational
level.

`(D)` is Problem 3 of Albouy-Cabral-Santos at one level, and it is open. A *finite* certificate for `(D)` needs a
computable degree bound for invariant subvarieties at `c0` (PB in `CORE-c4-t3`), which is also
open. Without such a bound, checking more and more Lie derivatives never certifies density.

## 8. What was not done

- No proof of `(D)`, and no counterexample to it.
- No proof that the polynomial level is irreducible over R (J2).
- No orbit integration. No numerical density test. A float run would be evidence only and is not
  used.
- No Darboux search beyond the named strata; no degree bound.
- Rational starts with irrational mutual distances are not treated.

## 9. Checks

- `uv run chemlean three_bodies/leaves/c4-herman-full-level-analysis.chem.py`: ok, 12 theorems.
- `uv run chemlean --sorries` on the same program: no sorries listed.
- `uv run chemlean --sorries three_bodies/general_theorem.chem.py`: **not finished** (10 theorems;
  1 resting on a sorry, 9 on assumptions). The sorry is line 328, theorem `what_is_left_is_open`:
  "a finite calculation that tells, for every exact start with energy of 0 or below, whether the
  three stay within some size, or one leaves with no speed to spare, or one swings out for ever."
  This note changes no file that program reads.
- No other file was edited. Nothing was committed.
