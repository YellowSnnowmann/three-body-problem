# b4-s2-tail-b4-algebraic-c3inv-rigid: C3\*-inv on the reduced regular fibre

Serves node S2 of `LEAF_B.md`, strategy C (class-K certificates of the compact tail).
Residual **s2-tail-r50** of `B-NONH-AUDIT.md` (the entry "C3\*-inv"). Program:
`b4-s2-tail-b4-algebraic-c3inv-rigid.totum.py`.

**Status: reduced.** C3\*-inv is **not proved and not refuted.** It is at least as hard as
Moeckel's open unequal-mass partially-rigid-motion problem *and* as Q-C2 of leaf C2. The round
adds four things to leaf C3.

1. **Theorem 1 (exact reduction to the reduced fibre `N`).** C3\*-inv holds iff every
   flow-invariant algebraic subvariety of `N = M/SO(2)` of dimension at most 4 lies in the
   image of the classical families. So C3\*-inv is a classification in a 5-fold, with the
   classical images of dimensions 3, 3, 1.
2. **Theorem 2 (unconditional, new).** On a **regular** fibre there is *no* rotation-invariant
   invariant algebraic set of dimension at most 1. Proof: such a set is a relative-equilibrium
   circle, and a regular fibre has none. So C3\*-inv holds vacuously in dimensions 0 and 1; the
   whole content is in dimensions 2 to 5.
3. **Theorem 3 (the first case is exactly Moeckel).** C3\*-inv implies the no-partially-rigid
   motion statement for **all** masses, because `r_ab^2` is rotation invariant, so
   `K_{r_ab^2}` sits inside C3\*-inv. The general-mass derivative conditions are written down
   (Lemma A1) and the reduction to two unknowns is verified (Lemma A2); the elimination that
   closes the equal-mass case is what fails for unequal masses.
4. **The stratification, and the parents.** C3\*-inv is equivalent to "`K_f ∩ M ⊆ Fam` for
   every rotation-invariant polynomial `f`" (section 6). This is a statement over an infinite
   family of `f` with no degree bound, so it is not a finite certificate. No nonclassical
   component was found, so the class-K and Statement-P parents of C4 are **not** revised; the
   conditional revision is recorded in section 7.

## Sources and read status

| Source | Used for | Read? |
| --- | --- | --- |
| Moeckel, *Partially rigid motions in the planar three-body problem*, arXiv 2506.13570 (2025) | the first case `K_{r_ab^2}`: equal-mass proof, unequal-mass status | **full text read this round** (abstract, introduction, setup, the Groebner/Newton-polygon elimination, and the unequal-mass remark) via the arXiv HTML. Earlier rounds had the abstract only. |
| `c5-s2tail-C3-lower-dimensional-semialgebraic-invariant-sets.md` (whole) | setting, Lemma K, Step Z, Lemma S, C3\* = C3\*-inv ∧ C3-rot, section 4 (partially rigid inside the families) | **read** (round 1). Taken as given where cited; its one partly-quoted input is Moeckel, now read. |
| `c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md` (whole) | Q-C2, the hypersurface case, Bruns gap | **read** (round 1). |
| `c5-s2tail-C4-class-K-certificates-force-a-classical-family.md` | the class-K parent, Theorem 2 and Corollary 3 | header and statements read; used in section 7 only. |
| `B-NONH-AUDIT.md` §4 | residual numbering (r50 = C3\*-inv) | **read**. |
| Bochnak, Coste, Roy, *Real Algebraic Geometry* | J-BCR below | **not read.** Named `sorry`. |
| Euler, Lagrange, Moulton (central configurations) | regular fibre has no relative equilibrium outside the classical families | **not read**; already `sorry` J2 of `s2-tail-sufficient-invariant`. |
| Saari conjecture / Saari homographic conjecture (Moeckel 2005; FFOT 2015) | consistency check only, via `f = I`, `f = U^2 I` | **quoted**, not read. Nothing rests on them. |

No float run is used. The program's grid and rank checks are exact over `Q`; they support the
hand algebra and are not the proof.

## 1. Setting and the statement

Planar, `G = 1`, masses `m_a > 0`. Extended variables `(q, v, rho_ab = 1/r_ab)`; `X` is the
polynomial field of leaf C2. Centred frame (centre of mass and momentum zero): dimension 8.
**Fibre** `M = M_{h,c} = {E = h, L = c}`, `h < 0`, `(h, c)` a regular value (no relative
equilibrium, RE, on it): dimension 6, smooth. `SO(2)` acts on `M` freely (a nontrivial rotation
fixing a centred configuration forces the origin, a collision), so the quotient `N = M/SO(2)`
is 5-dimensional.

`Fam` is the union of the collinear states, the mirror-isosceles states (for each pair of equal
masses), and the homographic states. In `M` these have dimensions 4, 4, 2 (leaf C3 table); in
`N`, 3, 3, 1.

**C3\*-inv (the lemma of this run).** Every irreducible real algebraic subset `Z ⊆ M` that is
(a) rotation invariant (`SO(2) Z = Z`), (b) flow invariant (`X` tangent to `Z`), and (c) of
dimension at most 5, lies in `Fam`.

Item (a) is what the task calls the rotation-invariant part of C3\*; leaf C3 (section 5) proves
`C3* ⟺ C3*-inv ∧ C3-rot`, so C3\*-inv is the half of the classification that survives after the
rotation sweep. It is the half that contains Moeckel's problem.

## 2. Lemma K, rotation invariance, Step Z (joins H1, H2)

Restated from leaf C3, used here without change.

- **Lemma K.** For a polynomial `f`, `K_f = {X^k f = 0 for all k >= 1}` is an invariant real
  algebraic set. *(Proof, C3 §3: `t -> f(phi_t p)` is analytic, so constant iff all derivatives
  at 0 vanish; the ideal is finitely generated by Hilbert.)*
- **Rotation invariance.** If `f` is rotation invariant and `X` commutes with the rotation
  field `X_L` (`[X, X_L] = 0`), then every `X^k f` is rotation invariant, so `K_f` is rotation
  invariant. For `f = r_ab^2` and `f = I = sum m_a |q_a|^2`, `X_L f = 2 q . J q` terms, each
  zero since `z . J z = 0`. (Program, theorem
  `relative_vector_and_inertia_are_rotation_invariant`.)
- **Step Z.** The Zariski closure of an invariant set is invariant, of the same dimension (C3
  §2; J-BCR). Each irreducible component of an invariant algebraic set is invariant (the flow
  permutes the finitely many components and `phi_0` is the identity). *(Hand join H2.)*

## 3. Theorem 1: C3\*-inv is a classification in the reduced fibre N

**Theorem 1.** C3\*-inv holds iff every flow-invariant algebraic subvariety `W ⊆ N` of
dimension at most 4 lies in `pi(Fam)`, where `pi : M -> N` is the quotient.

*Proof.* (`=>`) Let `W ⊆ N` be invariant algebraic, `dim W <= 4`. Then `Z = pi^{-1}(W)` is
rotation invariant, algebraic (pullback of a subvariety of the quotient), and flow invariant
(the flow descends to `N`). The action is free, so `dim Z = dim W + 1 <= 5`. By C3\*-inv
`Z ⊆ Fam`; hence `W = pi(Z) ⊆ pi(Fam)`.

(`<=`) Let `Z ⊆ M` be rotation invariant, invariant, algebraic, `dim Z <= 5`. Set
`W = pi(Z)`. Because `Z = pi^{-1}(W)` (a rotation-invariant set is saturated), `W` is algebraic,
invariant, and `dim W = dim Z - 1 <= 4`. By hypothesis `W ⊆ pi(Fam)`, so
`Z = pi^{-1}(W) ⊆ pi^{-1}(pi(Fam))`. A state in `pi^{-1}(pi(Fam))` is a rotation of a state in
`Fam`, and `Fam` is rotation invariant, so `pi^{-1}(pi(Fam)) = Fam`. Hence `Z ⊆ Fam`. `QED`

*What it rests on:* the free action and `dim pi(Z) = dim Z - 1`; that `pi` of an invariant
algebraic set is algebraic (invariant theory / J-BCR); `Fam` rotation invariant (J6, by
reading, C3 §5). Hand join H4.

**Consequence.** C3\*-inv is the statement: *the reduced 5-fold `N` has no invariant algebraic
subvariety outside `pi(Fam)` (dimensions 3, 3, 1) down to dimension 4.* In particular `N` has
no invariant algebraic hypersurface (dim 4). That is the rotation-invariant part of Q-C2 of leaf
C2. So C3\*-inv contains Q-C2.

## 4. Theorem 2: dimensions at most 1 are empty (unconditional, new)

**Theorem 2.** On a regular fibre, there is no rotation-invariant invariant algebraic set of
dimension at most 1.

*Proof.* Let `Z` be such a set, and let `p` be a smooth point. `SO(2)` acts freely, so
`SO(2) p ≅ S^1` has dimension 1 and is closed in `Z`. If `dim Z = 1`, then `Z` is irreducible
of dimension 1 and contains the closed 1-dimensional `SO(2) p`, so `Z = SO(2) p`. If
`dim Z = 0`, then `Z = {p}` and `SO(2) p = {p}`, impossible for a free action on a nonempty
set, so this case is already empty; formally `Z` invariant forces `phi_t p = p`. In the
remaining case, `Z = SO(2) p` is invariant, so `phi_t(p) ∈ SO(2) p`: the forward orbit of `p`
lies in one rotation circle. Projecting to `N`, the orbit of `[p]` is the single point `[p]`,
which is therefore an equilibrium of the reduced flow. Hence `p` is a relative equilibrium. A
regular fibre has no relative equilibrium. Contradiction. `QED`

*What it rests on:* the action is free (centre of mass and momentum zero); "`[p]` fixed by the
reduced flow `<=>` `p` is a relative equilibrium" is the definition of a relative equilibrium
(a motion that is a pure rotation). Hand join H5.

This is genuine content, not vacuity: it says a rotation-invariant invariant *curve* would have
to be a circle of relative equilibria, which a regular fibre does not have. It reduces the whole
of C3\*-inv to dimensions 2 to 5.

## 5. Theorem 3: the first case is Moeckel's problem, all masses

Write `f = r_12^2`. By section 2, `K_f` is rotation invariant and invariant algebraic. By the
properness computation of leaf C3 §3 (hand; the program checks rank 4 at one point), `K_f` has
empty interior in `M`, so `K_f ∩ M` is proper and every component has dimension at most 5.

**Theorem 3.** C3\*-inv implies: no motion of the planar three-body problem, for any masses,
has a constant mutual distance on a regular fibre, unless it is a relative equilibrium.

*Proof.* By Step Z, each irreducible component `Z` of `K_{r_12^2} ∩ M` is invariant and
rotation invariant (section 2), of dimension at most 5. C3\*-inv puts `Z ⊆ Fam`. Leaf C3 §4
(hand) proves that a motion **inside** `Fam` with one constant distance is a relative
equilibrium: a homographic motion with `r_ab` fixed has `|z|` fixed, a circular Kepler orbit,
i.e. an RE; collinear and mirror-isosceles motions with a constant distance are shown to be
impossible. A regular fibre has no RE, so `K_{r_12^2} ∩ M = ∅`. Relabel for the other pairs.
`QED`

*What it rests on:* C3 §4 (hand), the properness of `K_{r_12^2}` (C3 §3, hand), J-BCR. Hand
join, combined into the program's `C3_inv_implies_no_partially_rigid_motion`.

### 5.1 The derivative conditions, general masses (Lemma A1)

`K_{r_12^2}` is the derivative ideal of `f = r_12^2`: the states where `f` and all its time
derivatives vanish to first order along the orbit... precisely, where `X^k f = 0` for all `k`.
The first two conditions are

  `X f = 2 q_12 . v_12 = 0`  (relative velocity perpendicular to the relative vector), and
  `X^2 f = 2 |v_12|^2 + 2 q_12 . a_12 = 0`,

with `q_12 = q_1 - q_2`, `v_12 = v_1 - v_2`, and `a_12 = a_1 - a_2` the difference of the
Newton accelerations. In general masses,

  `q_12 . a_12 = -(m_1 + m_2) |q_12|^2 / r_12^3
               + m_3 q_12 . [ (q_3 - q_1)/r_13^3 - (q_3 - q_2)/r_23^3 ]`.

The program (theorem `squared_distance_second_derivative_identity`) checks this identity
exactly at sample points whose three squared distances are rational squares, for masses
`(2, 3, 5)`, `(1, 1/2, 1/100)`, `(2, 2, 5)`. Normalising `r_12 = 1`, the rigidity condition
`X^2 f = 0` reads

  `|v_12|^2 = (m_1 + m_2) - m_3 q_12 . [ (q_3 - q_1)/r_13^3 - (q_3 - q_2)/r_23^3 ]`.

This is Moeckel's `f_2` with general masses. **The masses do not enter the reduction**
(section 5.2); they enter only the elimination.

### 5.2 The reduction to two unknowns is mass general (Lemma A2)

Moeckel's reduction: scale so `r_12 = 1`, use rotation to put `q_12` along a fixed axis, and
use the vanishing of `X f` to fix the velocity direction. Then the configuration is determined
by the two distances `(r_13, r_23)`. Concretely, with the base `(0, 0)` to `(1, 0)` and height
`b`, the law of cosines gives `P = r_13^2 = a^2 + b^2`, `Q = r_23^2 = (a - 1)^2 + b^2`, and
the height satisfies the Heron identity `4 b^2 = 2 P Q + 2 Q + 2 P - P^2 - Q^2 - 1`. The
program (theorem `heron_configuration_reduction`) checks this exactly. It is kinematics: no mass
appears. This is the step the task calls "reduce by the derivative ideal `K_{r_ab^2}`"; it is
valid for all masses.

### 5.3 What fails for unequal masses (Lemma S1)

Moeckel's elimination works for **equal** masses because of the interchange symmetry of bodies
1 and 2. That symmetry acts on `(r_13, r_23)`, and it forces the four rotation-invariant
polynomials `g_i(r_13, w_13, r_23, w_23)` of his setup to be **quadratic with no linear velocity
terms** (`a_i0 + a_i1 w_13^2 + a_i2 w_13 w_23 + a_i3 w_23^2`), which makes the `4 x 4`
determinant and the Newton-polygon count tractable (16854 lattice points, a tetradecagon, seven
edges).

The symmetry is exactly `m_1 = m_2`. With `U = m_1 m_2/r_12 + m_1 m_3/r_13 + m_2 m_3/r_23`,
swapping bodies 1 and 2 gives

  `U - U_swapped = m_3 (m_1 - m_2) (1/r_13 - 1/r_23)`,

checked exactly in the program (theorem `interchange_symmetry_requires_equal_masses`). For
unequal masses the symmetry is gone, linear velocity terms appear, and the elimination is no
longer the same. Moeckel states that for unequal masses "even the reduction to two unknowns was
not feasible"; the reduction (section 5.2) *is* feasible in the form above, but the elimination
is not carried out in the paper and is not carried out here.

**So the first case of C3\*-inv is open for unequal masses**, and it is a published open
problem (Moeckel 2025, read this round). C3\*-inv cannot be closed without solving it.

## 6. The full derivative-ideal stratification, and why it is not finite

The first case is one `f`; C3\*-inv needs all `f`. The exact equivalence is:

**Theorem 4.** C3\*-inv holds iff for every rotation-invariant polynomial `f` in `(q, v, rho)`
with `K_f ∩ M != M`,
  `K_f ∩ M ⊆ Fam`.

*Proof.* (`=>`) `K_f` is rotation invariant and invariant algebraic (section 2). By Step Z its
irreducible components are too; those of dimension at most 5 fall under C3\*-inv. (`<=`) Let
`Z ⊆ M` be rotation invariant, invariant, algebraic, `dim Z <= 5`. Its ideal `I(Z)` contains a
rotation-invariant polynomial `f` (average any generator over `SO(2)`, or take a sum of squares
of generators). For `p ∈ Z`, `f(phi_t p) = 0` for all `t`, so `f` is constant along the orbit
and `p ∈ K_f`. Hence `Z ⊆ K_f ∩ M ⊆ Fam`. `QED`

This covers every case the task lists — algebraic curves (`Z` of dimension 1, cut by `f`),
periodic orbits (their algebraic closures), surfaces, and hypersurfaces — uniformly: each is a
subvariety of some `K_f`. What it does **not** give is a finite statement, for two reasons:

1. **No degree bound.** The family of rotation-invariant `f` is infinite, and an invariant
   algebraic `Z` of dimension 4 admits defining `f` of unbounded degree. There is no a priori
   degree bound from the dynamics.
2. **The two known hard cases are sub-cases.** `f = r_ab^2` gives Moeckel (section 5);
   `Z` of dimension 5 gives Q-C2 (section 3). Both are open. So Theorem 4 is a genuine
   reduction that relocates the difficulty, not a solution.

The cases actually settled here: dimensions 0 and 1 (Theorem 2, empty, so in `Fam`
vacuously), and — cited from leaf C3 §4 — the motions **inside** `Fam` (no partially rigid
motion there is non-classical). Dimensions 2 to 5 are open.

## 7. The parents: class-K and Statement P

Leaf C4 (read at statement level) proves: under C3\*, for `L0 != 0` a class-K certificate
exists **iff** the start is homographic. Leaf C2's Q-C2 (no invariant algebraic hypersurface in
the floored set) is the `f`-with-a-dimension-5-`K_f` part. Statement P of `CORE-c5-s2tail.md`
asks whether `R(d, S1) ∩ Q^8 ⊆ H`.

**No nonclassical component was found.** Every irreducible component of every `K_f` that this
round classifies unconditionally (dimension at most 1) is empty on a regular fibre, hence in
`Fam`. So:

- **C3\*-inv: unchanged, open.** The parents keep their conditional status.
- **class-K (C4): unchanged.** If C3\*-inv held, class-K would decide exactly the homographic
  starts. It does not hold yet, so C4 stays conditional on C3\*-inv.
- **Statement P: unchanged.** Nothing here adds or removes a point of `R(d, S1)`.

**Conditional revision (not triggered).** If some rotation-invariant `f` had an irreducible
component `Z ⊆ K_f ∩ M` of dimension 2 to 5 off `Fam`, with defining polynomials `g_1, ..., g_k`
and the derivative ideal `I = <X^j g_i>`, then: (i) C3\*-inv would be **refuted**; (ii) C4
would acquire a class-K reachable set strictly larger than the homographic starts; (iii)
Statement P's "`R(d, S1) ∩ Q^8 ⊆ H`" would be strictly weakened, since the orbit of a rational
point of such a `Z` would keep the floor without being homographic. No such `Z` is exhibited
here. Giving its polynomials would need the elimination of section 5.3, which is the open step.

## 8. What is proved, what is joined, what is sorry

**Proved by hand, new here.** Theorem 1 (reduction to `N`); Theorem 2 (dimensions at most 1 are
empty); Theorem 3 (C3\*-inv implies no partially rigid motion, all masses); Theorem 4 (the
equivalence to the family over all `f`); Lemmas A1, A2, S1 (the general-mass derivative
conditions and the failure of the equal-mass symmetry).

**Hand joins.** H1, H2 (Lemma K and Step Z, from leaf C3); H3 (free quotient and `pi(Z)`
algebraic, uses J-BCR); H4 (Theorem 1); H5 (Theorem 2). Each is a few lines above.

**Named sorries (open).**
- `real_algebraic_dimension_facts` (J-BCR): Bochnak-Coste-Roy facts on Zariski dimension, not
  read. Textbook.
- `derivative_ideal_first_case_moeckel_unequal_open`: the first case `K_{r_ab^2}` for unequal
  masses. Moeckel 2025 solves equal masses; the rest is open.
- `C3_inv_rotation_invariant_part`: C3\*-inv itself.

**Not done.** No attempt to run the section-5.3 elimination for a specific rational unequal-mass
vector. No nonclassical component searched for beyond the low dimensions. The test suite, ruff,
and `--sorries` on `general_theorem.totum.py` were not run (the task defers full checks). Subtree
H was not touched.

## 9. Checks

`uv run totum three_bodies/leaves/b4-s2-tail-b4-algebraic-c3inv-rigid.totum.py` runs clean:

```
fibre dim 6, reduced 5; classical families in M: [4, 4, 2], in N: [3, 3, 1]
...: not finished (10 theorems; resting 5 on sorry)
```

`--sorries` lists the three named gaps above; `real_algebraic_dimension_facts` feeds
`C3_inv_assembly`, and the other two feed `C3_inv_assembly` and
`C3_inv_implies_no_partially_rigid_motion`. The exact checks that passed: the dimensions D1
(D1 and R1 and A1, A2, S1, all `True`). No float is used. The grid and sample checks support
hand algebra; they are not proofs. The hand proofs are in sections 3 to 6. Nothing was
committed; no other file was edited.
