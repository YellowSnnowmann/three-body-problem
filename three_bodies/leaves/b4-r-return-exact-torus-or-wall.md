# b4-r-return-exact-torus-or-wall: an exact invariant torus or a separating wall for a compact-tail start

Serves nodes **R** and **M0** of [LEAF_B.md](../../LEAF_B.md) (residual **r-return-r20**).
Kind: new math. Program: [b4-r-return-exact-torus-or-wall.chem.py](b4-r-return-exact-torus-or-wall.chem.py)
(`uv run chemlean FILE`, then `--sorries`; 14 theorems, 5 rest on a named `sorry`).

**Status: reduced, with the reduction and two exact no-gos proved.** The lemma asks, for a
prescribed exact rational compact-tail start `x0`, for one of:

* **(torus)** an **a posteriori invariant torus** through `x0`, proved by exact algebra, with all
  Diophantine, non-degeneracy and three-degree-of-freedom estimates; **or**
* **(wall)** a **compact invariant hypersurface** of the level `M` inside `{gmin >= d'}` that
  separates the relevant level component, with `x0` on the confined side;

and, if neither exists for the given start, a proof of **nonexistence** plus the **exact
orbit-closure certificate**. The lemma also forbids the false inference "positive-measure KAM
gives a torus through a rational point".

This leaf proves the exact logical reduction to three outcomes (section 2), the two exact no-gos
that the reduction survives — **tori cannot separate the R-node section** (section 4.1) and the
**algebraic wall is empty** (section 4.2) — and that the **orbit closure is the canonical exact
certificate** (section 5). It does **not** decide any rational start, and it does **not** prove
either constructive branch: those are two named open statements (sections 3.3, 4.3). It is
**not** `proved` and `strict_closed` is **false**: three read-only joins (`J1`, `J2`, `J3` below),
two quoted facts (`J4` Bruns/Poincaré, `J5` subharmonicity), and the five `sorry`s remain.

Nothing here weakens a theorem, widens a bound, or drops a case. No source is used that was only
quoted except where a `sorry` says so.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| `LEAF_B.md` (nodes R, M0, B, Q, the D-to-Q and B-to-encounter sections) | read |
| [b4-r-return-no-zeno-turns](b4-r-return-no-zeno-turns.md) (whole) | **read.** Its exclusive dichotomy (Theorem C: cases (I), (IIa), (IIb)) is the R/M0 setting used here; taken as proved, not re-derived. |
| [b4-r-return-tail-calculus](b4-r-return-tail-calculus.md) (whole) | **read.** (T2) `R'' <= -K/(2R^2) < 0` beyond `S1`; the spin floor (T5); the L/Q package. Used to fix the section and the floor. |
| [s2-tail-sufficient-invariant](s2-tail-sufficient-invariant.md) (whole) | **read.** Propositions 6, 7; Theorem 2 (no strict barrier); the remarkable corollary (a compact forward-invariant set with interior is invariant both ways, so strictness is never available); sections 4 and 5 (Q-wall, Q-torus). J1 (Liouville volume on a regular level) is reused. |
| [b4-s2-tail-b4-analytic-rational-anchored-tori](b4-s2-tail-b4-analytic-rational-anchored-tori.md) (whole) | **read.** The anchored-certificate class, Theorem A (reversibility anchors no non-collinear start with distinct masses), the grid-plus-Lipschitz floor/diameter bound (its Reductions 1, 2). The torus branch of this leaf is that leaf transported to the R section; not re-proved. |
| [b4-s2-tail-b4-analytic-herman-wall-dichotomy](b4-s2-tail-b4-analytic-herman-wall-dichotomy.md) (whole) | **read.** The dichotomy `FatFl <=> not H_M`, Corollary 2.3 (Q-wall <=> `int R != ∅`), Lemma 2.6 (`H_M => CK-fat`). The wall branch of this leaf is that leaf transported to the R section. |
| [c1-c3-invariant-tori-cannot-trap-in-the-4D-section](c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md) (whole) | **read.** Theorem C3: a closed set of dimension at most `n-2` in the `n = 4` launch section does not separate; and a zero-dimensional family of invariant 2-tori has dimension at most 2. Section 9 (R1, R2, R3) is the exact list of objects still possible. |
| [c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set](c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md) | **read via the two b4-s2-tail leaves.** Theorem D: `f = h + U - c^2/(2I)` is strictly subharmonic in the plane, so the fibre has no non-empty compact open-and-closed part. Quoted, not re-derived (J5). |
| [c5-s2tail-C4-class-K-certificates-force-a-classical-family](c5-s2tail-C4-class-K-certificates-force-a-classical-family.md) | **read via the herman-wall leaf.** Class K (K1–K3), C3*, Theorems 1, 2, Corollaries 3, 4. The class-K completeness of the wall branch. |
| Herman, ICM 1998, section 7 | **quoted** by note 9 and the C-leaves; **not read.** Names the open wall statement. Nothing proved rests on it. |
| Hurewicz–Wallman, Engelking (dimension theory) | **quoted only** (as in c1-c3). Named `sorry` where used (J2). |
| Bruns / Poincaré (no first integral beyond `E`, `L`, centre of mass) | **quoted, not read** (J4). |
| Note 180, note 41, note 132, note 178, note 179, note 182 | **not read** here; they are the classical later-crossing hypotheses, named only. Nothing here rests on them. |

**Hand joins, no program checks them.**

* **J1.** Liouville volume on a regular level of `(E, L)` is finite on compacts and positive on
  open sets (the `J1` of `s2-tail-sufficient-invariant`).
* **J2.** A closed subset of `R^n` of covering dimension at most `n-2` does not separate `R^n`
  (Hurewicz–Wallman / Engelking, quoted), and the reduced planar launch section is a smooth
  4-manifold whose components are non-compact (the J-HW, J-SEC of c1-c3). Used only in the
  dimension count of section 4.1.
* **J3.** Reversibility: every anti-symplectic involution of the planar flow is
  `(q, v) -> (pi sigma q, -pi sigma v)` with `sigma` orthogonal and `pi` a mass-preserving
  relabelling (Theorem A of the anchored-tori leaf, its J-SYM). Used in section 3.3.

No float run is used. The program is exact rational arithmetic and finite boolean logic.

## 1. Setting

Planar, `G = 1`, positive rational masses, exact rational start, `E = -W < 0`, angular momentum
`L`, centre of mass and momentum zero. Following [b4-r-return-no-zeno-turns](b4-r-return-no-zeno-turns.md),
fix the exterior size `S1`, let `R(t)` be the distance of the far body from the centre of the
nearest pair, let `U = {t : R(t) > S1}`, and let `N` be the number of turns (`R' = 0` with
`R > S1`). Its Theorem C gives exactly one of:

* **(I)** `N = infinity`: turns tend to `+infinity`, every trip is bounded, `R = S1` infinitely
  often;
* **(IIa)** `N < infinity` and a last trip is unbounded: `R(t) -> infinity` (node R's "last
  outward leg with no return", case P);
* **(IIb)** `N < infinity` and every trip is bounded: `R(t) <= S1` for all large `t` (case M0).

Here **NOHIT(d')** means every pair gap stays `>= d' > 0` for all `t >= 0`, so the motion never
collides and lasts for ever. A **compact-tail start** is a `x0` with `NOHIT(d')` and a finite
diameter bound `diam <= S1` for all forward time; equivalently (case (I) or (IIb)) the forward
orbit closure is compact in the collision-free phase space. Write

    M = {E = E0, L = L0}   (a regular planar negative fibre, dim 6 off collisions),
    Fl = {x in M : gmin(x) >= d', diam(x) <= S1}   (closed, compact),
    R(d', S1) = {x in M : phi_t(x) in Fl for all t >= 0}   (the floored set; closed,
                                                            forward invariant, compact).

`R` is exactly the set of compact-tail starts in `M` at floor `d'` and diameter `S1`
(`s2-tail-sufficient-invariant` Proposition 6; a floor plus a diameter bound makes the orbit
closure compact inside the non-collision space, and conversely). The R-node section is the
reduced `Sigma = {R = S1}`; modulo the rotation reduction it is a 4-manifold (J2), and the return
map `F : Sigma -> Sigma` is injective, open and flux preserving (the J-SEC of c1-c3).

## 2. The lemma, and the exact reduction to three outcomes

**Lemma (r-return-r20).** For the prescribed exact rational compact-tail start `x0`, at least one
of the following holds.

* **(torus)** There is a true invariant torus `T` of the flow on `M`, with `x0 in T`, produced by
  an a posteriori KAM argument whose constants are checked exactly; the floor `d'` and the
  diameter `S1` are then read off `T` by a finite computation (the grid-plus-Lipschitz bound).
* **(wall)** There is a compact invariant hypersurface `Sigma_w` of `M` inside `{gmin >= d'}`
  that separates the level component of `x0`, with `x0` on the confined side.
* **(closure)** The orbit closure `K0 = closure{phi_t(x0) : t >= 0}` is compact in `M`, lies in
  `{gmin >= d'}`, and is the exact certificate of the `Pi_1` tail statement; its description as a
  finite algebraic object is the remaining obligation.

**Theorem 2.1 (exhaustive and sound).** The three outcomes are exhaustive for the certificate
question, and each implies the compact-tail conclusion for `x0`.

*Proof.* (Soundness.) Each outcome exhibits a compact forward-invariant set `C ∋ x0` inside
`{gmin >= d', diam <= S1}`: for (torus) `C = T`; for (wall) `C` = the confined component of `M`
minus `Sigma_w` that contains `x0`; for (closure) `C = K0`. A compact forward-invariant set has a
positive `gmin` (a continuous positive function on a compact set inside the collision-free region)
and a finite diameter, and `x0` stays in it for all forward time. That is the compact-tail
conclusion. (Exhaustiveness.) The three outcomes are exactly the certificate objects the lemma
names; the program checks the finite truth table that the disjunction holds and that each holder
implies the conclusion (`the_reduction_has_exactly_three_outcomes_and_supplies_the_parent`). **[]**

**Theorem 2.2 (the closure certificate is minimal).** If `C` is any closed forward-invariant set
with `x0 in C`, then `K0` is contained in `C`. Hence the orbit closure is the smallest closed
forward-invariant set through `x0`, and every other certificate contains it.

*Proof.* Forward invariance gives `phi_t(x0) in C` for all `t >= 0`; `C` is closed, so it contains
the closure of the set of these points, which is `K0`. **[]** (Program:
`the_orbit_closure_is_the_smallest_forward_invariant_set_containing_the_start`, a finite toy of
the same containment.)

So the certificate question is: can `x0` be placed **exactly** on a compact forward-invariant set
that is smaller or more structured than its own orbit closure — a torus or a wall? Sections 3 and
4 attack the two constructive branches; section 5 is the closure.

## 3. The torus branch

### 3.1 The certificate class

An **anchored invariant torus** for `x0` is a tuple `C = (K, omega, theta0, rho, gamma, tau, eta)`:
`K : T^3 -> M` an analytic embedding (the approximate torus), `omega` Diophantine
(`|k . omega| >= gamma / |k|^tau` for all `k in Z^3 \ {0}`), `rho` a strip width, `eta` the
certified distance to the true torus, and `theta0` a rational anchor phase with `K(theta0) = x0`
**exactly**. It is **valid** when the a posteriori inequality holds for `(K, omega, rho)`, so a
true invariant torus `T = range(K_inf)` exists within `eta`, the flow on `T` is conjugate to
`theta -> theta + omega t`, and `x0 in T`. This is exactly Definition 3.1 of
[b4-s2-tail-b4-analytic-rational-anchored-tori](b4-s2-tail-b4-analytic-rational-anchored-tori.md),
whose Reduction 1 (valid certificate `=>` the tail floor) and Reduction 2 (grid-plus-Lipschitz
cap on `min gmin` and `max diam`) apply verbatim with `d = d'`, `S1 = S1`. I do not re-prove them.

### 3.2 What is exact

The Diophantine condition and the non-degeneracy are arithmetic and are stated exactly in the
program.

* **Rational frequencies are excluded.** If `omega in Q^3` is nonzero then some `k in Z^3 \ {0}`
  has `k . omega = 0`, so no rational frequency vector is Diophantine for any `gamma > 0`. Hence a
  torus carrying the flow of the three-body problem cannot have a rational frequency
  (`a_rational_frequency_vector_is_never_diophantine`: the identity `(b, -a, 0) . (a, b, c) = 0`).
  This is the arithmetic reason a "coordinate torus" cannot carry an irrational rotation and still
  have the prescribed rational point stable: the frequency is forced irrational.
* **The worst Diophantine vector is the golden one.** The continued-fraction denominators of the
  golden ratio are the Fibonacci numbers with all partial quotients `1`
  (`the_partial_quotients_of_the_golden_frequency_are_all_one`), and Cassini's identity
  `F(n-1) F(n+1) - F(n)^2 = (-1)^n` (`the_golden_frequency_is_the_worst_approximable_cassini`)
  is the exact arithmetic that fixes the exponent `tau = 1` and, by Hurwitz (quoted), the constant
  `gamma = 1/sqrt(5)`. Any three-body torus must meet this bound or be excluded.
* **Dimension of the section.** In the reduced 4-manifold section `Sigma`, an invariant Lagrangian
  torus, or a zero-dimensional family of them, has dimension at most `2 = n - 2` and **cannot
  separate** `Sigma` (Theorem C3 of c1-c3, J2). This is what distinguishes the planar three-body
  case from two degrees of freedom, where an invariant circle **does** bound a disk.

### 3.3 What is open

* **The a posteriori KAM theorem in the three-angle flow form, with checked constants.** The repo
  has only the `n = 1` map form (note 9); Figueras–Haro–Luque and Fejoz were read only in part.
  `sorry` `an_a_posteriori_kam_theorem_for_the_flow_with_three_angles`.
* **The anchor.** The a posteriori inequality gives a true torus *near* `K` at an uncontrolled
  phase; placing `x0` on it is a separate exact condition. Positive-measure KAM does **not** give
  it — a positive-measure Cantor-like set can miss every rational point. The one standard exact
  mechanism, reversibility, is blocked: by Theorem A of the anchored-tori leaf, with pairwise
  distinct masses and `x0` non-collinear, `x0` is fixed by no anti-symplectic involution, so no
  reversible torus passes through it. `sorry`
  `the_prescribed_rational_point_lies_on_a_true_invariant_torus`.

The certificate class is therefore not complete for a non-symmetric rational start, and no
mechanism is known to anchor one. The lemma's warning is the exact statement 3.3.

## 4. The wall branch

The wall is a compact invariant hypersurface of `M` inside `{gmin >= d'}` separating the level
component, with `x0` on the confined side. Equivalently (`s2-tail-sufficient-invariant` section 4,
and Corollary 2.3 of the herman-wall leaf) it is the frontier of a compact forward-invariant set
`A` inside `Fl` with non-empty interior, and a wall exists **iff** `int_M R(d', S1) != ∅`. Two
exact results kill the two algebraic routes.

### 4.1 Tori cannot separate the section (proved)

**Theorem 4.1.** In the reduced planar section `Sigma` (dimension 4), a closed union of invariant
2-tori indexed by a set of dimension `0` has covering dimension at most `2 = n - 2`, so it does not
separate any connected open set of `Sigma`. Hence no union of invariant tori of the flow bounds a
confined region in the R-node section; a separating compact invariant hypersurface there must have
dimension `3 = n - 1`.

*Proof.* A zero-dimensional index set times `T^2` has covering dimension at most `2` (c1-c3
Proposition 1); a subset has dimension at most that of the space; a closed set of dimension at most
`n-2` does not separate `R^n` (J2), and the statement passes to the manifold `Sigma`. The
integer count `tori separate Sigma iff k <= 2` is checked exactly for `k = 1..4`
(`tori_separate_the_section_only_in_two_degrees_of_freedom`). **[]**

So the "wall" cannot be assembled from tori: in three degrees of freedom an invariant wall is a
genuinely codimension-one object (dimension 3 in the 4-section, or 5 in `M`), not a torus
lamination. This is the sharp form of the remark in `s2-tail-sufficient-invariant` section 4.

### 4.2 The algebraic wall is empty (quoted no-go)

**Theorem 4.2.** The collision-free fibre `M_{E0,L0}` has no non-empty compact open-and-closed
subset; equivalently no algebraic invariant hypersurface bounds a compact floored region inside it.

*Proof.* With `I` the moment of inertia and `U` the force function, the identity
`T_rad = E0 + U - L0^2 / (2I)` holds, and `f = E0 + U - L0^2/(2I)` is strictly subharmonic in the
planar configuration variables (C2, Theorem D, J5). A strictly subharmonic function on a connected
manifold has no non-empty compact open-and-closed sublevel, and the fibre is connected off
collisions. Independently, a separating invariant hypersurface of dimension `3` in the section is
a first integral beyond `E`, `L` and the centre of mass, contradicting Bruns–Poincaré (J4). Both
routes are closed. `sorry` `the_fibre_has_no_compact_open_and_closed_part` and `sorry`
`no_first_integral_lies_beyond_the_classical_ones`. **[]**

### 4.3 What is open

The **analytic** (non-algebraic) wall — a compact invariant hypersurface that is not a level set of
a polynomial — is exactly Herman's question for the floored set, and is open. `sorry`
`the_floored_component_contains_a_separating_compact_invariant_hypersurface`. By Corollary 2.3 of
the herman-wall leaf, this is precisely the negation of slice-Herman (`int_M R = ∅`), so it is not
merely related to but **equal to** a named open problem. The task's dichotomy "torus vs wall" is
therefore (torus) vs (analytic wall) vs (closure), and the two constructive branches are open.

## 5. The closure certificate (the fallback)

When neither constructive branch is available, the exact certificate is `K0 = closure{phi_t(x0)}`.
By Theorem 2.2 it is the smallest closed forward-invariant set through `x0`, and for a compact-tail
start it is compact in the collision-free space (a floor and a diameter bound bound the velocities,
so `K0` is compact and `gmin` has a positive minimum on it). Its exactness question is:

* **Obligation (C1).** Exhibit `K0` (or a semialgebraic/algebraic set equal to it) by a finite
  description, i.e. decide the `Pi_1` statement `NB(d', S1)(x0)`. This is the same `Pi_1`
  obligation as `s2-tail-sufficient-invariant` Proposition 6 and T2/T3, transported to the R
  node. It is **not** discharged here. It is not a `sorry` in the program because it is a
  statement about the parent's interface, not a sub-lemma of this reduction; it is recorded as an
  open obligation.

What the reduction does show: the closure certificate is the **only** certificate that is always
available, it is canonical and minimal, and the constructive branches are strict strengthenings of
it (a torus or a wall would be a compact forward-invariant set through `x0`, hence contains and is
contained by nothing smaller than `K0` only when equal to it).

## 6. Interface to H

Where the prescribed start lies in the polar band (subtree H of `LEAF_B.md`), the invariant-circle
construction for the binding-crossing exclusion is owned by the H fleet. The exact interface this
leaf leaves to H:

* the wall branch, restricted to the band, is the invariant surface H41 to H44 build, whose
  separating invariant circle on the surface H43 supplies (Z4);
* this leaf does **not** use H, and H does **not** supply S, T2 or T3 (`LEAF_B.md`);
* the torus branch in the band is Herman's theorem as a single `sorry` in H
  (`CONTINUE.md`, item 7).

No dependency on H is assumed or proved here; the interface is stated so the parent assembly can
join the two fleets without double-counting.

## 7. Sub-lemmas

Checked exactly by `chemlean` (the program):

1. `the_prescribed_start_is_a_rational_triangle_with_a_positive_floor` — `q1 = (0,0)`,
   `q2 = (2,0)`, `q3 = (0,3/2)`: distances `2, 3/2, 5/2` all rational, area `3/2 != 0`,
   `gmin = 3/2`.
2. `a_rational_frequency_vector_is_never_diophantine` — the identity `(b,-a,0).(a,b,c) = 0`.
3. `the_golden_frequency_is_the_worst_approximable_cassini` — Cassini for `n = 1..12`.
4. `the_partial_quotients_of_the_golden_frequency_are_all_one` — Fibonacci denominators.
5. `a_sum_of_two_squares_is_never_three_mod_four` — all 16 residue pairs.
6. `the_circle_of_squared_radius_three_has_no_rational_point` — `x^2 + y^2 = 3` misses `Q^2`,
   while `x^2 + y^2 = 2` contains `(1,1)`.
7. `the_orbit_closure_is_the_smallest_forward_invariant_set_containing_the_start` — finite toy.
8. `tori_separate_the_section_only_in_two_degrees_of_freedom` — dimension count `k = 1..4`.
9. `the_reduction_has_exactly_three_outcomes_and_supplies_the_parent` — finite truth table.

Named `sorry` (what `--sorries` lists):

1. `an_a_posteriori_kam_theorem_for_the_flow_with_three_angles`.
2. `the_prescribed_rational_point_lies_on_a_true_invariant_torus`.
3. `the_floored_component_contains_a_separating_compact_invariant_hypersurface`.
4. `the_fibre_has_no_compact_open_and_closed_part` (C2 Theorem D, quoted).
5. `no_first_integral_lies_beyond_the_classical_ones` (Bruns/Poincaré, quoted).

Hand joins: **J1** (Liouville volume), **J2** (dimension non-separation; the section facts),
**J3** (reversibility form). Theorems 2.1, 2.2, 4.1, 4.2 and the reduction are proved by hand
above, with J1–J3 and the quoted J4, J5.

## 8. What is proved, and what is not

Shown (hand and program, exact):

* the exact reduction of the lemma to three exhaustive outcomes (Theorem 2.1), and the minimality
  of the closure certificate (Theorem 2.2);
* tori cannot separate the R-node section; a wall must have dimension `n-1` (Theorem 4.1);
* rational frequencies are never Diophantine; the golden frequency is the worst (exact arithmetic);
* the rational-point question is arithmetic, not topological (the `x^2 + y^2 = 3` witness, and the
  `x^2 + y^2 = 2` contrast).

Not shown, and not claimed:

* neither constructive branch for `x0`: the three-degree-of-freedom a posteriori KAM theorem, the
  exact anchor, and the analytic wall (Herman) are all open;
* the algebraic no-gos rest on quoted facts (C2 Theorem D via J5; Bruns/Poincaré via J4);
* the closure obligation (C1) is undecided; no rational start is decided either way;
* no float run is used as proof.

`status`: **reduced**. `strict_closed`: **false** — read-only joins J1–J3, quoted facts J4, J5, and
the five `sorry`s remain. Conditional progress is not closure.

## 9. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-r-return-exact-torus-or-wall.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-exact-torus-or-wall.chem.py
```

Recorded exactly: `not finished (14 theorems; resting 5 on sorry)` for both; the program prints its
three status lines and `--sorries` lists the five named `sorry`s of section 7. The full test suite,
`ruff` and `--sorries` on `general_theorem.chem.py` were not run (they belong to the final judge).
No other file was edited; nothing was committed; subtree H was not touched.
