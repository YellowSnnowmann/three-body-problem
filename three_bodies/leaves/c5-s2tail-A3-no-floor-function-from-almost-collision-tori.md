# c5-s2tail-A3: no floor function from almost-collision tori

Serves node S2 of `LEAF_B.md` (strategy A, counterexample). Program:
`c5-s2tail-A3-no-floor-function-from-almost-collision-tori.chem.py`
(`uv run chemlean FILE`: no errors. `--sorries`: 12 theorems, 7 rest on a named `sorry`).

**Status: proved-conditional, on the literature, with two corrections to the task. Adversarial check: the Zhao quote for the far-gap bound was misattributed and is fixed in section 3; the masses-arbitrary and codim-3 statements were confirmed against the arXiv text.**

* **Proved (conditional on Zhao for the spatial problem, on Fejoz for the planar one).**
  Claim N2 of `r2-g3-s2-tail-floor-invariant.md` holds. For every mass triple there are
  real starts with E < 0, bounded diameter, no collision on [0, oo), and
  liminf gmin = 0. They form a set of positive measure. So no function
  c(E, L, masses, S, h), positive at every (E, L), is a lower bound for
  inf gmin on that class. The best constant c* is 0 on a set of (E, L) of positive
  outer measure.
* **Correction 1. The refutation is for real starts and for a hierarchical class.**
  It does not reach rational starts (section 5), and it needs S |E| large (section 4).
  It does **not** refute the leaf `m1_fixed_pair_diameter` for rational starts.
  It refutes the universal form of it, over real starts, for large S.
* **Correction 2. "F1's finite search decides it" is wrong.** The search for
  gmin < d only semi-decides (section 6).
* The `sorry` `a_small_gap_phase_point_lies_on_a_bounded_collision_free_orbit` of the
  earlier file is **not discharged as written**: the explicit points of its section 3 are not
  shown to lie on such orbits (section 4). What is discharged is its purpose, the
  existence statement N2.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| L. Zhao, *Quasi-periodic almost-collision orbits in the spatial three-body problem*, CPAM 68 (2015), arXiv 1308.2484 v1 | **read**: abstract, introduction, sections 2 to 7 (Theorem 1.1, the K.S. regularisation of 3.2, the region of 4.2, the KAM corollary 6.1, transversality 7.1, Lemma 7.4), start of appendix A. Appendix B (torsion) and the rest of appendix A **not read**. The proofs are read, **not rechecked**. |
| J. Fejoz, *Averaging the planar three-body problem in the neighborhood of double inner collisions*, JDE 175 (2001), Theorem 4.1 | statement **read in a search excerpt**. Proof **not read**. Only the planar case rests on it. |
| J. Fejoz, *Quasiperiodic motions in the planar three-body problem*, JDE 183 (2002), Theorem 3.5 | statement **read in a search excerpt**. Proof **not read**. Same. |
| A. Chenciner, J. Llibre, ETDS 8 (1988) | **quoted through Zhao and Fejoz only.** Restricted problem (a massless body), so it is not used. Nothing rests on it. |
| C. Marchal's prediction | quoted through Zhao. Nothing rests on it. |
| `r2-g3-s2-tail-floor-invariant.md` (whole) | read. Lemma 2, Corollary 3, N1, N2 and the hysteresis rule are taken from it. I re-checked the one-line proof of Lemma 2 by hand (section 2). |
| `s2-tail-sufficient-invariant.md` (first 60 lines) | read. It says the S2 setting is planar. |
| `LEAF_B.md` D to Q, F1 paragraph | read. |
| **J3** (hand). On an ergodic subtorus every forward half-orbit of the linear flow is dense (Kronecker). Physical time t = integral of \|Q1\| dtau tends to infinity with tau, because the time average of \|Q1\| on the minimal torus is positive. | hand join, named `sorry` |
| **J4** (hand, textbook). (E, L) has rank 2 off a null analytic set. The preimage of a null set under a submersion is null. | hand join, named `sorry` |
| **J5.** The passage in Zhao 7.1 from the integrable approximation to the true KAM tori (one sentence: the transversality is open, so it survives the small deformation) | **read, taken as written, not rechecked.** |
| **J6b.** The orbits lie in Zhao's region P* for all time (tori lie in P*); read, taken as written, not rechecked. | hand join |
| **J6.** Compactness of each KAM torus in the regularised space gives bounded positions | hand, one line (section 3, step 2). |
| Hysteresis rule and the Jacobi split J1 | taken from `r2-g3-s2-tail-floor-invariant.md`. Not rechecked. |

No float run is used. The program is algebra over all positive values of its unknowns.

## 1. What is asked, stated exactly

Let B(E, L, m, S) be the set of real starts in the three-body problem (G = 1) with
energy E < 0, angular momentum L, diameter I(t) < S for all t >= 0, and no collision
on [0, oo). Put

    c*(E, L, m, S) = inf over x0 in B of ( inf over t >= 0 of gmin(t) ).

A floor function is a c(E, L, m, S, h) with 0 <= c <= c* everywhere. It is useful only if
c > 0 where B is non-empty.

**Theorem A3 (conditional).** For every mass triple m there is a finite kappa(m) and a
set Lambda of (E, L) of positive outer Lebesgue measure with c*(E, L, m, S) = 0
for all (E, L) in Lambda and all S with S |E| >= kappa(m). The same holds in the plane
(with the planar B). The hysteresis factor h plays no role: gmin does not depend on h.

So any c that is positive at every (E, L) fails. In particular claim N2 holds in this
form: for some (E, L) with E < 0 there are orbits with I < S, no collision, and
liminf gmin = 0.

## 2. The reduction to the spin, checked

By Corollary 3 of the earlier file, a gap floor is equivalent to a spin floor of the kept
pair. The converse direction used here is Lemma 2: for the kept pair
ell^2 <= 2 mu K g, with K = kappa + m_k (m_i + m_j) h.

Hand check of Lemma 2. From E = (1/2) mu \|v\|^2 - kappa / r + K_out + U_int with
K_out >= 0 and U_int < 0: (1/2) mu \|v\|^2 <= E + kappa / r + \|U_int\|. The third
body is at least gmin >= g / h from each of the pair, so
\|U_int\| <= m_k (m_i + m_j) h / g, and E < 0 gives (1/2) mu \|v\|^2 <= K / g.
Then ell^2 = mu^2 \|q x v\|^2 <= mu^2 g^2 \|v\|^2 <= 2 mu K g. This is the same
proof as before. It is correct.

Program: `a_pair_spin_that_is_capped_by_the_gap_tends_to_zero_with_it` shows, for all
mu, K, g, eps: ell^2 <= 2 mu K g and g <= eps^2 / (2 mu K) give ell^2 <= eps^2.

Consequence. On an almost-collision orbit the inner gap g12 -> 0 along a sequence of
times. At those times the kept pair is {1, 2}: a kept pair P satisfies g_P <= h gmin, and
the far gaps are of the order of the outer orbit, so a kept pair with a far gap would
force gmin to be large. Hence the spin of the kept pair tends to 0 along the same
times. So the **spin floor `spin_floor_for_all_time` is also false on those orbits**,
not only the gap floor. The universal form of the open core of the earlier file
is refuted for real starts.

## 3. The orbits (Zhao, read)

**Zhao, Theorem 1.1** (statement as read). In the spatial three-body problem there is
a set of positive measure of quasi-periodic almost-collision orbits on each negative
energy surface. An almost-collision orbit is collisionless, has lower limit of the
distance of two bodies equal to 0, and has upper limit positive. Section 4.2 fixes
the masses arbitrarily, takes alpha = a1 / a2 below
alpha_cap = min{(1 - e2)/80, (1 - e2)/(2 sigma0), (1 - e2)/(2 sigma1)}, and an
outer eccentricity e2 in a fixed interval below e2cap < 1.

**How the proof goes (read, not rechecked).**

1. Regularise the inner double collision by the Kustaanheimo-Stiefel map and the time
   change dt = \|Q1\| dtau, on the energy surface F = -f.
2. Average to a secular system; its quadrupolar part is integrable (Lidov and Ziglin).
3. An iso-energetic KAM theorem (Corollary 6.1) gives a set of Diophantine invariant tori
   of positive measure on the regularised zero-energy level.
4. These tori meet the collision set transversally, in codimension 3 inside the
   5-tori (section 7.1). By Lemma 7.4 almost all orbits of the linear flow on a torus miss
   a submanifold of codimension 2 or more. The flow is irrational, so those orbits get
   arbitrarily near the collision set.

**What this gives for our class (steps, each a join or a program fact).**

1. *Collisionless.* The inner gap is never 0 for almost every orbit (Lemma 7.4).
2. *Bounded.* Each torus is compact in the regularised phase space, where Q2 is not 0
   (J6). So \|Q2\| is bounded above and below on it, and \|Q1\| is bounded. The
   diameter is bounded.
3. *The far gaps stay open.* Correction after re-reading the arXiv text: the bound is not
   the statement of Lemma A.2 (that says \|F_pert\| <= Cst alpha^3). It is a line inside the
   proof of Lemma A.2: in the s-neighbourhood of P*, by continuity,
   \|Q1\| / \|Q2\| <= 4 \|alpha\| / (1 - e2^), where e2^ is the fixed upper cap of e2, not the
   orbit's own e2. With alpha <= (1 - e2^)/80 this gives \|Q1\| / \|Q2\| <= 1/20. The program
   writes e2cap for e2^. The orbit must stay inside P* (hand join J6b: the KAM tori of 6.2
   lie in P*, taken from Zhao as written, not rechecked); alpha is a ratio of osculating
   semi-axes and is only controlled there. The distances of the third body from the pair are
   \|Q2 - sigma0 Q1\| and \|Q2 + sigma1 Q1\| with sigma0 + sigma1 = 1. Program:
   `the_hierarchical_ratio_keeps_the_far_gaps_open` shows they are at least
   19/20 \|Q2\| > 0, for all values.
   `the_alpha_cap_is_always_the_eighty_branch` shows that the first entry
   (1 - e2)/80 of alpha_cap is the least one for **every** mass, so only the 80 matters.
4. *liminf gmin = 0.* Forward half-orbits on an ergodic subtorus are dense (J3), and
   physical time tends to infinity (J3). The torus meets the collision set, so the
   inner gap comes arbitrarily near 0 at arbitrarily late physical times. Since
   gmin <= g12, liminf gmin = 0. (Zhao's own words are "lower limit of the distance
   is zero".)
5. *Positive measure of (E, L).* In the spatial problem L is a vector; here L means |L|
   (analytic off L = 0, a null set), so the map is (E, |L|) to the plane. Rank 2 of it is part
   of J4, not shown.
    The set A of such starts has positive measure. The
   map (E, L) is analytic and has rank 2 at a point with p = 0 off the central
   configurations (there dL = q x dp and dE = grad U . dq), hence off a null
   analytic set. If the image of A were in a Borel null set N, then A minus the
   critical set would lie in a preimage of N under a submersion, which is null. That is
   a contradiction. So the image has positive outer measure (J4). Zhao says each energy,
   which is stronger and not needed.
6. *Scale.* `the_floor_problem_depends_on_two_scale_free_numbers` checks that
   S |E| and L^2 |E| are unchanged by the similarity x lam, v / sqrt(lam). So
   the existence for one E is carried to all E, and c* has the form S f(S |E|, L^2 |E|, m).

The theorem is `no_floor_function_in_the_spatial_hierarchical_class`. It rests on three
named `sorry`s: Zhao's Theorem 1.1 itself, J3, J4.

## 4. Planar, the explicit points, and the size of S

**Planar.** The repo's S2 is planar (`s2-tail-sufficient-invariant.md`). A planar start has
measure 0 in the spatial phase space, so Zhao does not give the planar class. Remark 7.1 of
Zhao speaks of near-coplanar orbits, not planar ones. The planar result is Fejoz:
Theorem 4.1 of JDE 175 (2001), statement: for any given set of masses there is a
transversally Cantor set of positive Liouville measure of Diophantine quasi-periodic
punctured tori along which the two inner bodies get arbitrarily close to one another
infinitely often. I saw this statement in excerpts. **I did not read the proof, and
nothing planar rests on more than this statement.** The planar theorem
`no_floor_function_in_the_planar_hierarchical_class` is the same chain with
`fejoz_planar_existence` as its named `sorry`. It is conditional on a source that is
only quoted, so it is weaker than the spatial one.

**The size of S.** The class that Zhao and Fejoz reach is hierarchical: a1 / a2 <
(1 - e2)/80. Program: `the_class_has_a_diameter_far_above_the_inner_size` shows
a2 (1 - e2) > 80 a1. At the Kepler level the outer body is at least a2 (1 - e2)
from the pair centre, so the diameter is above about 80 a1, and a1 is of the order
of m^2 / \|E\| (energy of the inner pair dominates). So S \|E\| in these orbits is of
order 40 times a mass factor or more. The Kepler-level bound and the order of a1 are a
heuristic, not proved here; the constants of Zhao were not tracked. **What is true is
only that kappa(m) is finite.** For S \|E\| below kappa(m), where the
three bodies are all comparable (the genuinely compact case), **nothing here shows a
floor fails.** The refutation is silent there. Whether the S2 tail of the end state is
in the hierarchical regime is not decided here.

**The explicit points of N1.** The points of section 3 of the earlier file have
r12 -> 0 and r13 = r23 = 1/2, with pair energy of order 1. So a1 and a2 are of the same
order and alpha is not small. They are outside Zhao's region. They are not shown on any
bounded collision-free orbit, and this leaf does not show it.

## 5. What does not follow: rational starts

The set A is a positive-measure Cantor-like union of KAM tori. A countable dense set
(the rational starts) can miss it entirely; a set of positive measure need not contain
a rational point. So A3 does **not** show that a rational start with liminf gmin = 0
exists. The statement of S2 for rational starts is therefore not refuted. This is
the open statement:

* **R.** There is a rational start (with E < 0, bounded, collisionless) with
  liminf gmin = 0. (Program: `rational_starts_are_not_reached`, a bare `sorry`.)

What A3 gives for the strategy: **any floor proof for rational starts cannot be a
statement about the data (E, L, m, S) and the closed dynamics alone.** It either uses
the arithmetic of the start to dodge the tori, or it proves R is false, which would be
a theorem about a Cantor set and the rationals. Both are outside what dynamics alone
can give. The residue of S2 moves to the arithmetic of the start, as the strategy
said. This is a statement about method. It is not a proof that the arithmetic route
works.

Also note: even for real starts the refutation is of the universal "for every start
in the class". It leaves a floor on subclasses open (starts outside the hierarchical
region, or starts on a certified invariant set), where `d = d(x0)` is allowed.

## 6. Logical form: Pi_1 and F1

Let Fl_d = {x0 : gmin(t) >= d for all t >= 0}, with x0 in B. It is closed.
"x0 not in Fl_d" is the open condition "gmin(t) < d for some t", which is a search that
halts (with validated integration) exactly when it is true. So Fl_d is a Pi_1 set.
The union over d of the Fl_d is the set of starts with a floor.

* **Proved above (conditional).** The set B of bounded collision-free starts is
  **strictly larger** than the union of the Fl_d. The difference contains A.
* **Corrected F1 sentence.** For x0 in A and any fixed d > 0 the finite search halts.
  But the search for gmin < d is a **semi-decision**: for a start that never gets within
  d it never halts. It "decides" nothing about membership in B. The statement
  "F1's finite search decides it" holds only for starts already known to be in A.
* **What this means for S2.** A spin floor is a per-start claim about the closed set
  Fl_d. No universal theorem proves it (this leaf), and no finite search proves it
  (Pi_1). A per-start proof is a certificate of the kind of Proposition 5 of the earlier
  file, and for a start on a KAM torus of A there is no such certificate near it
  (A has no interior, and the orbits come back to gap 0).

## 7. Sub-lemmas

| Name | Status |
| --- | --- |
| `the_alpha_cap_is_always_the_eighty_branch` | program, all masses |
| `the_hierarchical_ratio_keeps_the_far_gaps_open` | program, all values |
| `the_class_has_a_diameter_far_above_the_inner_size` | program, algebra only |
| `a_pair_spin_that_is_capped_by_the_gap_tends_to_zero_with_it` | program |
| `the_floor_problem_depends_on_two_scale_free_numbers` | program |
| `zhao_spatial_existence` | named `sorry`: Zhao Theorem 1.1 (read, not rechecked) |
| `fejoz_planar_existence` | named `sorry`: Fejoz (statement read in excerpt, proof not read) |
| `those_orbits_are_bounded_collisionfree_and_have_liminf_gap_zero` | named `sorry`: J3 |
| `positive_measure_of_starts_gives_positive_outer_measure_of_E_L_values` | named `sorry`: J4 |
| `rational_starts_are_not_reached` | bare `sorry`: statement R, open |

## 8. Verdict

* Spatial, real starts, hierarchical (S |E| >= kappa(m)): **no floor function exists.**
  Conditional on Zhao's Theorem 1.1 and the hand joins J3, J4, J5, J6.
* Planar, same: conditional on Fejoz's Theorem 4.1, which is **quoted, not read**.
* Not shown: any statement for rational starts; any statement for small S |E|;
  that the N1 points lie on bounded orbits.
* The universal spin floor (`spin_floor_for_all_time`) is false for real starts in the
  hierarchical class, on the same orbits (section 2).
* The task text is corrected in two places: the explicit-points `sorry` is not discharged
  (section 4), and F1's search semi-decides only (section 6).
