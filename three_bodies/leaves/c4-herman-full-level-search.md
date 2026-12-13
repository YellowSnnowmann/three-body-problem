# c4-herman-full-level-search: one rational start dense in its level

Serves core problem c4-t3 (T3), the existence question of `CORE-c4-t3.md` section 6 (the proposed
lemma `c4-t3-s2-l7-an-explicit-zariski-dense-rational-start`). The file `c4-t3-s2-l7.md` does not
exist in this worktree; the question below is reconstructed from the core note and the leaves it
cites. No program was run for this note. This note changes no program.

What I read for this note:

- `CORE-c4-t3.md` (all), `c4-t3-s2-l6` (all), `c4-t3-s3-l1` (all), `c4-t3-s2-l3` (sections 1 to 6),
  `c4-t3-s1-l3` (status and sections 0 to 2), `c4-t3-s1-l4` (sections 1, 2, 7),
  `c4-t3-s3-l4` (status and joins), `LEAF_B.md` (T3 row).
- Outside sources: the table in section 1. Each is marked read, read in part, or quoted only.

Joins made by reading (no program checks them):

- **J1.** The `CORE-c4-t3` "reduced Herman on `M_full`" (Ω of the flow on the joint integral level has
  empty interior) is **not** Herman's quoted energy-level question, for the reason in the core note
  section 4.3 item 2. I re-checked the reason: `M_full` is codimension 2 in the energy surface, so an
  open set of `M_full` is a null set of the energy surface and "Ω nowhere dense in the energy surface"
  says nothing about Ω inside `M_full`.
- **J2.** A topologically dense orbit of the flow on `M_full` (one whose closure in `M_full` is all of
  it) is non-wandering at every point it returns near, so its existence refutes reduced Herman on
  `M_full`. It does **not** refute Herman's energy-level Q (J1).
- **J3.** Zariski density of an orbit is strictly weaker than topological density. A Zariski-dense
  orbit can be an escape orbit whose topological closure is far from the whole level (the S3 leaves
  say this; `c4-t3-s2-l6` section 7). So "V_x = M_full" and "the orbit fills its level" are different
  targets; the task names both and they must not be conflated.
- **J4.** At a rational start of the lifted field (field defined over Q, all `r_ij`, `q`, `v`
  rational), the real orbit ideal is spanned by Q-polynomials (`c4-t3-s2-l6` Theorem 2,
  `c4-t3-s3-l1` Lemma 2.1 remark). So for a lifted-rational start, "Zariski dense" has one meaning and
  the Q-closure and R-closure agree. For a start in `Q^N` with irrational `r_ij` this fails: the
  Q-closure is a union of Galois conjugates (`c4-t3-s2-l4` correction 1). The proposed l7 fixes
  lifted-rational starts, so this note does too.
- **J5.** The "integral manifold" of Birkhoff/Albouy (energy level plus angular-momentum level) is the
  same object as the core note's `M_full(c0)` for the planar problem. I checked the definitions match:
  both fix the energy and the angular momentum after removing the centre of mass and linear momentum,
  and both exclude the collision set. This is the load-bearing join that makes Problem 7 (section 1)
  the right full-level question.
- **J6.** A proper Darboux polynomial (invariant algebraic hypersurface with nonzero cofactor) gives an
  invariant algebraic hypersurface, but its zero set is not the level set of a first integral. So
  Bruns' theorem on first integrals does not by itself exclude invariant algebraic hypersurfaces
  (section 3.1). The Darboux theory of integrability needs many such hypersurfaces to force a first
  integral; one does not.

## 1. Sources, and whether they were read

| Source | Status in this note |
| --- | --- |
| M. Herman, *Some open problems in dynamical systems*, Documenta Math., Extra Volume ICM 1998, II, 797–808 | **read in part.** Sections 7.1 to 7.3 and the next two paragraphs, verbatim, from a document extract. The PDF was not opened. Sections 1 to 6 not read. |
| A. Albouy, H. E. Cabral, A. A. Santos, *Some problems on the classical n-body problem*, Celest. Mech. Dyn. Astron. 113(4) (2012) 369–375, DOI 10.1007/s10569-012-9431-1, arXiv:1305.3191 | **read** (Problems 3 and 7 and their comments, full text of the arXiv HTML). |
| A. Chenciner, *Three body problem*, Scholarpedia 2(10):2111 (2007) | **read** (the "oldest open question" and "periodic solutions" sections). |
| A. Clarke, J. Féjoz, M. Guàrdia, *Why are inner planets not inclined?*, Publ. Math. IHÉS (2024), DOI 10.1007/s10240-024-00151-z | **read in part** (abstract and the two conjectures; from the arXiv/UPCommons extract). |
| M. Guàrdia, J. Paradela, *Partially hyperbolic dynamics in the 3-body problem*, arXiv:2512.02133 (2025) | **read in part** (abstract and section 1; the statements of Theorems C and D). Not the proofs. |
| A. J. Maciejewski, M. Przybylska, T. Combot, *Non-integrability of the n-body problem*, J. Eur. Math. Soc. (2025), DOI 10.4171/jems/1717, arXiv:2502.01426 | **read in part** (abstract and the statement of Theorem 1.1, and the author's talk slides). Not the proof. |
| T. Combot, *Non integrability of the n body problem with non zero angular momentum*, arXiv:1112.1889 (2011) | **read in part** (abstract and Theorem 2). |
| E. Julliard-Tosel, *Bruns' theorem: the proof and some generalizations*, Celest. Mech. Dyn. Astron. 76 (2000) 241–281 | **read in part** (the abstract and the theorem statement as quoted in two secondary sources). The paper itself not opened. |
| A. J. Maciejewski, M. Przybylska, *Darboux polynomials and first integrals of natural polynomial Hamiltonian systems*, Phys. Lett. A 326 (2004) 219–226, arXiv:math/0404366 | **read** (full text of the arXiv version, Theorems 1 and 2 and their hypotheses). |
| A. Albouy, *Integral manifolds of the n-body problem*, Invent. Math. 114 (1993) 463–488 | **read in part** (introduction and the description of the integral manifolds). |
| A. Tsygvintsev, meromorphic non-integrability papers (CMDA 2003; CMDA 2006) | **quoted only** (abstracts). Not used for any conclusion. |
| Cheng Chongqing, *Some open problems in the study of Hamiltonian dynamics*, Sci. Sin. Math. (2024), DOI 10.1360/ssm-2024-0193 | **read in part** (Problem 2.1, the quasi-ergodic conjecture, and the paragraph before it). |
| Herman 1978 ICM; Birkhoff, *Dynamical Systems* p. 290; Kolmogorov ICM 54; Alexeyev ICM 70 | **quoted only**, through Herman and Albouy. Not read. Nothing rests on them. |

No float is used. No numerical orbit was computed.

## 2. The exact question, without ambiguity

Fix masses `(1,1,1)`, `G = 1`. Work in the lifted coordinates `y = (q, v, s)` of `c4-t3-s2-l6`
section 0, with `s_ij r_ij = 1`, where the field `D` is polynomial and defined over Q. This is the same
lift Maciejewski-Przybylska-Combot use (their variables `r, p, d` with `d = 1/r`).

**The level.** For a rational `c0 = (E0, J0)` with `E0 < 0`, `J0 != 0`, and `E0 J0^2` not a
relative-equilibrium (Lagrange or Euler) value, let

    M_full(c0) = {H = E0, J = J0, centre of mass 0, linear momentum 0} in the lift,

the joint level of all classical integrals (planar problem: energy and the one angular-momentum
component). This is the "integral manifold" of Birkhoff/Herman and of Albouy's Inventiones paper
(J5). The non-relative-equilibrium condition keeps it a smooth manifold; the Lagrange critical level
`E J^2 = -9/2` for equal masses is excluded (`c4-t3-s1-l3` item 3 gives a rational start exactly on
it).

**The target.** An explicit lifted-rational start `x0` in `M_full(c0)` with `V_x0 = M_full(c0)`, i.e.
the real (equivalently Q-) Zariski closure of the orbit is the whole level. Equivalently: for every
Q-polynomial `f` not vanishing on `M_full(c0)`, some Lie derivative `(L^k f)(x0)` is nonzero.

**Five distinctions the question needs.**

1. **Topological density versus Zariski density.** Topological: the closure of `{Phi_t x0}` in
   `M_full` is `M_full`. Zariski: the algebraic closure is all of `M_full`. The second is weaker (J3).
   The core target `V_x0 = M_full` is the Zariski statement. The task's words "fills its whole level
   set" name the topological statement, which is strictly stronger.
2. **One orbit versus all integral curves.** "All integral curves" density means the union of the
   orbits in a class is dense. Problem 7 (section 3) asks exactly this for the escaping class
   (`I -> +infinity`). A single dense orbit is a much stronger, different assertion, and no source
   states it for the three-body problem.
3. **The precise level.** Energy alone is not enough: the angular momentum is a polynomial integral
   and is not constant on the energy surface, so `V_x` never equals the energy surface (`c4-t3-s1-l3`
   F3, `c4-t3-s3-l4` Correction 1). The right level is the joint energy-plus-angular-momentum level,
   `M_full`. For the spatial problem the angular momentum is a 3-vector, so `M_full` fixes four
   scalars; for the planar problem it fixes two.
4. **Rational versus merely real.** Problems 3 and 7 below are about real solutions and algebraic
   subvarieties and say nothing about rational initial data. The proposed l7 wants a lifted-rational
   start. By J4 that is the clean case. A start with rational positions but irrational `r_ij` is a
   different object and is not handled here.
5. **Three different "Herman" statements.** (i) Herman's ICM Question 7.3: the non-wandering set of
   the *reparametrised* flow on the energy surface is nowhere dense for every `e` (section 3).
   (ii) The Birkhoff-Herman density question, Problem 7: do escaping solutions fill the integral
   manifold densely (section 3). (iii) The core note's "reduced Herman on `M_full`": Ω of the flow
   restricted to the joint level has empty interior. (i) does not imply (iii) (J1); (iii) is refuted
   by a single dense orbit on `M_full` (J2), but (i) is not. This note keeps them apart.

## 3. Herman's original question, and the density reformulation

**Herman's Question (ICM 1998, section 7.3), verbatim** (read in part):

> Following G. D. Birkhoff [B3] (who only considers the case n = 3 and the angular momentum != 0)
> (see also A. N. Kolmogorov [ICM 54]), we ask: Question. Is for every e the non wandering set of the
> Hamiltonian flow of H_e on H_e^{-1}(0) nowhere dense in H_e^{-1}(0)? In particular, this would imply
> that the bounded orbits are nowhere dense and no topological stability occurs.

The setting is stated just before: the n-body problem in space, n >= 3, centre of mass fixed, the
flow C-infinity reparametrised by `phi_e` so that it is complete and goes to collisions in infinite
time.

**Status of Herman's Question: wide open, no published answer.** Clarke-Féjoz-Guàrdia 2024 (read in
part) call it "wide open, and we are still at the stage of looking for non-recurrent orbits having
negative energy" (their footnote adds the Lagrange-Jacobi constraint that non-wandering needs `e < 0`).
Paradela's 2023 thesis and Lamas-Guàrdia-Seara 2025 repeat "largely out of reach". Herman himself
records only that wandering sets exist for `e < 0` (Birkhoff, Chazy). Chenciner's Scholarpedia notes
that an affirmative answer contradicts Poincaré's hoped-for density of periodic orbits. No source I
read answers it.

**The density reformulation, Problem 7 of Albouy-Cabral-Santos (read, first-hand):**

> **Problem 7 (G. D. Birkhoff, M. Herman).** Let `M` be an integral manifold of the 3-body problem.
> Do solutions for which `I -> +infinity` as `t -> +infinity` fill up `M` densely?

with the comment (extract): "An integral manifold is the intersection of a level of the energy and a
level of the angular momentum. Birkhoff (1927) asks this question in the difficult and natural case
where the angular momentum is non-zero, the energy is negative and the dimension is 3. But even the
case with a zero angular momentum and thus a planar solution is unsolved. Note that if the energy is
non-negative the answer is yes. Herman (1998) insisted on this question and reformulated it."

This is the closest published statement to the c4 target, and it sharpens three things:

- The level is the integral manifold (J5), i.e. the joint energy-plus-angular-momentum level, not the
  energy surface. This is `M_full`, not Herman's energy surface `H_e^{-1}(0)`. So Problem 7 is a
  *different* question from Herman's Question 7.3; both are open.
- Problem 7 is about the union of all escaping orbits (`I -> +infinity`), not one orbit, and not
  Zariski density.
- It is open even in the planar zero-angular-momentum case; the planar equal-mass, `J != 0` case the
  core wants is a fortiori open.

So the literature contains **no example of a single orbit dense (topologically or in Zariski
topology) in `M_full`, and no proof that none exists.** What it contains is: a named open conjecture
that a whole class of orbits is topologically dense (Problem 7), and a named open problem that no
unknown algebraic invariant subvariety exists (Problem 3, section 4), which is the algebraic half.

## 4. Route (a): does a Zariski-dense rational orbit exist?

**4.1 The exact algebraic question is Chenciner's Problem 3.** Albouy-Cabral-Santos, Problem 3
(unattributed in their list), read first-hand:

> **Problem 3.** In the three-body problem with given masses, is there an algebraic invariant
> subvariety in the phase space besides the known ones?

Comment (extract): "The known ones are obtained by fixing the energy and/or the angular momentum
and/or by restricting to an isosceles problem and/or by restricting to the set of homographic
solutions with a given central configuration and/or by restricting to some lower dimensional 3-body
problem. If answered negatively then Bruns' theorem ... is reproved."

This is exactly the algebraic half of the c4 target. `V_x0 = M_full` holds **iff** `x0` lies on no
proper invariant algebraic subvariety of `M_full`. A "no" to Problem 3 (only the known subvarieties
exist) makes `V_x0 = M_full` for any rational start off the known strata, since the known strata are
all proper in `M_full` at a generic `(E0, J0)`. A "yes" (an unknown invariant subvariety) would trap
every orbit that meets it and could keep `V_x` proper. Problem 3 is open. No source answers it. It is
the literature form of the pair (a)+(b) of the proposed l7.

**4.2 The planar equal-mass rational start is easy to exhibit; the proof is what is missing.** An
explicit lifted-rational start with rational mutual distances is immediate: take masses `(1,1,1)`,
positions forming a scalene rational triangle, e.g. a `3-4-5` right triangle with vertices
`(0,0)`, `(3,0)`, `(0,4)` shifted so the centre of mass is at the origin (all coordinates and all
three side lengths `3,4,5` rational, so `s_ij = 1/r_ij` rational), and rational velocities chosen so
the total momentum vanishes and `E0 < 0, J0 != 0`. A scalene, non-degenerate triangle is off the
collinear and isosceles strata by construction. A finite exact check certifies the arithmetic
(`E0, J0` rational, `E0 J0^2` not `-9/2`). This is not done here (no program run). The difficulty is
not existence of a rational start; it is the proof that it lies on **no** invariant subvariety, which
is Problem 3 and is open.

**4.3 Zariski density does not come from non-integrability alone.** Maciejewski-Przybylska-Combot,
Theorem 1.1 (read in part): if `(h,c) != (0,0)`, then the planar n-body problem, positive masses,
`n > 2`, restricted to `M_{h,c}`, is not integrable (their rational restricted-integrability
definition). Combot 2011 gives the meromorphic version for equal masses on `C^2 H = alpha != 0`,
`H = 0`, `C = 0`. This says the integral manifold carries no foliation by commuting rational first
integrals. It is a *positive* indicator for Zariski density, not a proof of it: `c4-t3-s2-l3` Theorem A
(the sixth Painleve equation) is an explicit D-variety with no rational first integral and infinitely
many invariant curves (orphans) not lying in any invariant surface. So "no rational first integral"
does not give "no invariant subvariety". This is exactly the codimension-two gap of `c4-t3-s2-l3`
(O_3b), and it is the reason Problem 3 is not settled by non-integrability.

**4.4 The only known orbit with a density property fills a submanifold, not the level.**
Guàrdia-Paradela, Theorem D (read in part): there is an orbit of the (symplectically reduced) planar
3-body problem whose projection to a suitable centre subspace, of codimension two in the reduced
five-dimensional phase space, is locally dense; geometrically, an orbit whose forward and backward
closures each contain an open subset of a three-dimensional normally-parabolic invariant manifold
`E_8` that is foliated by periodic orbits. Hypotheses: at least two masses distinct. This is the
strongest published density-type result for the planar problem, and it is not the c4 target: the
orbit fills a codimension-two invariant submanifold `E_8`, not `M_full` (which contains `E_8` but is
strictly larger); the orbit is oscillatory, not a rational start; and the result is a local statement.
It does show that dense-type behaviour is realizable in the three-body problem, which weakens any hope
that the flow is uniformly non-recurrent.

**4.5 Topological density of one orbit is the quasi-ergodic conjecture.** Cheng (read in part),
Problem 2.1: for generic Hamiltonian systems, there is an orbit dense on the energy surface,
`closure{Phi_t z0} = H^{-1}(E)`. It is posed as an open problem, to be attacked after Arnold
diffusion. This is precisely the single-orbit topological-density statement, and it is named open.

## 5. Route (b): could an impossibility result rule the example out?

None of the results I read proves no dense or Zariski-dense orbit exists. The candidates and why each
falls short:

**5.1 Bruns / Julliard-Tosel: no extra algebraic first integrals.** Bruns (1887), completed by
Julliard-Tosel (2000): every first integral algebraic in positions, momenta and time is an algebraic
function of the classical integrals. For the planar problem on `M_full` the classical integrals are
constant, so every algebraic first integral is constant on `M_full`. This rules out an invariant
hypersurface that is the level set of an algebraic integral. It does **not** rule out a proper
Darboux hypersurface (J6) or a codimension-two orphan. So it settles neither the codim-one nor the
codim-two part of Problem 3.

**5.2 Darboux polynomials: the available theorem does not apply.** Maciejewski-Przybylska (2004),
Theorems 1 and 2 (read): for a natural polynomial Hamiltonian `H = 1/2 sum mu_i p_i^2 + V(q)` with
polynomial `V` of degree `> 2`, a proper Darboux polynomial forces an additional polynomial first
integral (even degree), and every Darboux polynomial is a first integral (odd degree). Combined with
Bruns this would exclude proper Darboux hypersurfaces. But the hypothesis `deg V > 2` excludes the
three-body potential: in position variables `V = -sum m_i m_j / r_ij` is homogeneous of degree `-1`,
and in the lift it is degree `1` in `s`. So this theorem does **not** apply to the three-body field.
A Darboux search for the lifted field is a finite computation at each degree (`c4-t3-s2-l5` did degree
`<= 3`, collinear only), but a degree bound is not known. This is a concrete, finite, but open sub-gap.

**5.3 KAM tori and invariant circles do not forbid Zariski density.** Arnold's theorem gives positive
Lebesgue measure of bounded quasi-periodic motions, and these lie on invariant tori. An orbit on a
torus is topologically non-dense in `M_full` (its closure is the torus, of lower dimension). This
shows the phase space contains many non-dense orbits, so a dense orbit would be exceptional, but it
does not rule one out. For the *Zariski* target it is weaker still: the Zariski closure of a
real-analytic torus can be all of `M_full`, so an orbit on a KAM torus is not excluded from being
Zariski dense by its non-topological-density. Invariant circles are not an obstruction to the Zariski
statement.

**5.4 Exceptional strata are avoided, not obstructions.** The known invariant algebraic subvarieties
(collinear, isosceles, homographic Lagrange/Euler, and the total-collision set, which is outside the
lift) are all proper in `M_full` at a generic `(E0, J0)`. A start off them is possible; the question is
whether there are further, unknown ones. This is Problem 3 again.

Conclusion of section 5: there is **no impossibility lead**. The known results bound where density can
happen (off the known strata, off KAM tori if topological density is wanted) and rule out the
first-integral obstruction, but none excludes a Zariski-dense orbit. The literature's own conjecture
(Problem 3) points the other way: only the known subvarieties exist.

## 6. Strongest lead and the exact remaining gap

**Strongest lead: the algebraic route through Problem 3 is the sharp form of the c4 existence
question, and it is open in the literature at exactly the codimension-two step the core already
isolated.** Precisely:

- If Problem 3 is answered "no" (the only invariant algebraic subvarieties of the three-body phase
  space are the energy/angular-momentum levels, the isosceles strata, the homographic solutions and
  lower-dimensional sub-problems), then for any lifted-rational start off those strata
  `V_x0 = M_full(c0)`. This would settle part (a) of the proposed l7 for the planar equal-mass
  problem, and it is compatible with the explicit `3-4-5` start of section 4.2.
- The literature reduces Problem 3 to the same wall as `c4-t3-s2-l3`: non-integrability
  (Maciejewski-Przybylska-Combot 2025) and Bruns/Julliard remove the first-integral (codimension-one,
  level-set) obstruction, but the sixth-Painleve counterexample (`c4-t3-s2-l3` Theorem A) shows that
  "no rational first integral" does not give "no invariant subvariety", so the codimension-two and
  higher orphans must be excluded by three-body-specific structure. No published theorem does this.

**Exact remaining gap.** To prove `V_x0 = M_full(c0)` for an explicit lifted-rational `x0`, one must
show, and the literature does not supply:

1. **Codimension one.** `x0` lies on no proper invariant algebraic hypersurface of `M_full(c0)`. The
   first-integral case is closed by Bruns/Julliard. The proper-Darboux case is open: the only general
   Darboux theorem read (Maciejewski-Przybylska 2004) requires `deg V > 2` and does not cover the
   inverse-distance potential. A finite-degree Darboux computation for the planar lifted field on
   `M_full(c0)` (degrees `3` to `4`, modulo the ideal of the level), with an exact check that no
   survivor vanishes at `x0`, would make this concrete and is the smallest finite step. Not done here.
2. **Codimension two and more.** `x0` lies on no orphan (= O_3b of `c4-t3-s2-l3`). This is the real
   gap. It is Chenciner's Problem 3 restricted to `M_full(c0)`, and it cannot follow from the general
   theory of D-varieties (`c4-t3-s2-l3`, BLLM/Picard). It needs a property of the three-body field
   that the Picard field lacks; `c4-t3-s2-l3` names the sub-questions Q1 (no dominant rational factor)
   and R (rigidity) but proves neither.
3. **Even granting 1 and 2**, the conversion to the *task's* words "orbit fills its whole level set"
   needs the topological statement, which is strictly stronger (J3) and is not implied. The nearest
   published topological statement is Problem 7 (all escaping orbits dense, open even planar zero
   angular momentum) and the quasi-ergodic conjecture (single dense orbit, open). Neither is proved.

**What this changes in the core.** The existence statement the core flags as the single gate common to
S1 and S3 is not a gap the literature can close; it is a currently open problem in celestial mechanics
(Chenciner Problem 3, codimension two part). The codimension-one part is a finite computation away and
is the only part that can produce checked evidence now. The "whole level topologically" version is
strictly harder and should be dropped from the c4 target in favour of the Zariski form `V_x0 =
M_full`, which is what the S1/S3 obstruction actually uses (`c4-t3-s3-l4` Theorem 4 needs only that
`V_x = W`, the algebraic closure, not topological density).

**One-line answer.** No exact dense orbit is known; no impossibility is known; the sharp literature
form of the existence question is Chenciner's Problem 3 (only known algebraic invariant subvarieties?),
which is open, and it splits into a finite codimension-one Darboux check (close to done) and the
codimension-two orphan question O_3b (the actual wall). Herman's original question and its
Birkhoff-Herman density reformulation are both open and are *different* questions from the c4 target:
they are about the energy surface / the union of escaping orbits, not a single rational start whose
Zariski closure is the joint energy-angular-momentum level.

## 7. Second pass: the exact quotes re-read, and three new sources

This pass re-read the two primary statements and added three sources. Nothing in the first six
sections is withdrawn.

**Problem 3 and Problem 7, re-read.** From the ar5iv full text of arXiv:1305.3191, the exact text
is:

> **Problem 3.** In the three-body problem with given masses, is there an algebraic invariant
> subvariety in the phase space besides the known ones?

> **Problem 7.** Let `M` be an integral manifold of the 3-body problem. Do solutions for which
> `I -> +infinity` as `t -> +infinity` fill up `M` densely?

The comments read the same as in section 3 and section 4.1: the known subvarieties are the
energy/angular-momentum levels, the isosceles problem, the homographic solutions with a given
central configuration, and lower-dimensional sub-problems; Problem 7 is open even in the planar
zero-angular-momentum case. So the two exact literature forms of the c4 target stay as stated.

**Attribution correction.** Problem 3 is listed without an author in Albouy-Cabral-Santos; it is
not Chenciner's. Chenciner co-authors Problem 5 (with Venturelli). Sections 4.1 and 6 above call it
"Chenciner's Problem 3"; read that as "Problem 3 of Albouy-Cabral-Santos". Nothing else changes.

**New source 1: non-integrability, abstract read.** Maciejewski-Przybylska-Combot, arXiv:2502.01426:
the planar n-body problem restricted to a common energy-angular-momentum level is not integrable
except when both integrals are zero (differential Galois theory). This confirms, from the primary
abstract, the statement used in section 4.3: no rational first integral on the generic level. It is
not a density result and does not settle Problem 3.

**New source 2: the nearest impossibility theorem, abstract read.** arXiv:2211.02122, "A
differential analogue of the wild automorphism conjecture": a *projective* variety over an
algebraically closed field of characteristic zero that carries a global algebraic vector field with
*no* proper invariant subvarieties must be an abelian variety. It does not apply to the c4 target:
`M_full` is affine, not projective; the hypothesis is "no proper invariant subvarieties at all",
which is stronger than "one orbit Zariski dense"; and the conclusion would not forbid a single dense
orbit. It is recorded because it is the closest impossibility-type statement found.

**New source 3: the Zariski dense orbit conjecture, search summaries only.** The Medvedev-Scanlon
conjecture and its partial proofs (Xie for surfaces; Bell-Ghioca-Reichstein-Satriano for
threefolds) concern dominant *self-maps*, not flows. No vector-field analogue in this setting was
found. Nothing here rests on these summaries. The relevant point is negative: there is no theorem
"a polynomial vector field of this shape has a discriminant-dense orbit" to invoke, and even such a
theorem would give a generic point, not a rational one.

**Correction to the level, and why it matters.** Section 2 defined the level by `s_ij r_ij = 1`.
That equation is not polynomial in `q`: `r_ij = |q_i - q_j|`. The polynomial equation satisfied by
the physical states is `s_ij^2 r_ij^2 = 1`, which is what the companion program's rank check uses.
The physical sheet `s_ij > 0` is not an algebraic set. The honest Zariski target is therefore the
irreducible component through `x0` of the polynomial level. If that level is reducible over R, no
orbit can be Zariski dense in all of it. The first pass's `M_full` should be read as that component.
This does not change any conclusion of sections 1 to 6; it makes the target well posed.

## 8. Checks

No program was run for this search note itself, and it adds no theorem to any `.chem.py`. The
second-pass arithmetic claims in the companion analysis are checked by
`c4-herman-full-level-analysis.chem.py` (`uv run chemlean`: 12 theorems; `--sorries`: none).
`general_theorem.chem.py --sorries`: not finished (10 theorems; 1 resting on a sorry, 9 on
assumptions); the sorry is line 328, theorem `what_is_left_is_open`. Its list is unchanged by these
notes. `ruff` and `pytest` are not claimed for this note.
