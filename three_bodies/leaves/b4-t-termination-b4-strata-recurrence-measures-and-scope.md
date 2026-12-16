# b4-t-termination-b4-strata-recurrence-measures-and-scope

Leaf for node T3 (`LEAF_B.md`), the "effective algebraic stratification" route. It stratifies every
rational orbit by its Zariski invariant hull, verifies the invariant measures used, proves the
B/O recurrence and the reparametrised-time comparison, and states on each named stratum whether
the reduced Herman assertion holds, fails, or is open. Program:
[b4-t-termination-b4-strata-recurrence-measures-and-scope.totum.py](b4-t-termination-b4-strata-recurrence-measures-and-scope.totum.py).

## Status

**proved-conditional.** Every step below is shown by hand except the named joins of the "Sorries"
section, which are the open or textbook inputs of the c4-t3 leaves. The exact checks A1 to E3 in
the program pass: 31 theorems, 13 resting on a named sorry, 3 on `given` assumptions, no false
claim, no float.

Three things this leaf does that the earlier conditional arguments did not.

1. **It separates the three questions.** "Is there an invariant measure", "does B/O return", and
   "on which stratum does Herman hold" were run together. They are answered separately here
   (sections 3, 4, 5).
2. **It names where no measure exists** (section 3.2) and where the stratum is vacuous
   (section 3.3), instead of assuming a measure everywhere.
3. **It supplies a non-vacuous rational start** in X (section 6, `x*`) and states exactly which
   part of the obstruction remains a hypothesis (`existence_of_a_zariski_dense_rational_start`).

It does **not** close T3, and no node of the tree is closed. It does not infer the joint-level
Herman question from the energy-level question; the two are kept apart (sections 5.1, 4).

## Joins made by reading, and sources

Hand joins (no program checks them). Each is a named `sorry` in the program.

* **J-L. Liouville.** The flow of a smooth Hamiltonian on a regular level is a diffeomorphism of
  its open domain onto its image and keeps the level measure (volume form)`/dH` (and `/phi` under a
  time change). Textbook, recalled, **not read**. `liouville_keeps_the_measure_of_the_level`.
* **J-IM. IM-fin on the joint level.** On `M_full` (energy, angular momentum, centre of mass), the
  Leray form is invariant and positive on opens; its fibre measure of the compact floored set
  `K(R, d)` is finite at regular and Lagrange levels. Proof by hand in `c4-t3-s1-l3` section 2
  (read); Euler levels and the spatial problem stay open.
  `the_joint_level_carries_im`, `euler_and_spatial_levels_carry_im`.
* **J-H(p)/J-H(s).** Reduced Herman on the planar level, and Herman's own question on the spatial
  energy level (ICM 1998, 7.3). **Quoted**, not read (from the c2/c4 snippets). Used only as the
  hypothesis. `herman_on_the_planar_level_is_open`, `herman_on_the_spatial_level_is_open`.
* **(Z).** The parabolic-escape class `P_d` is `mu`-null for every `d`. Open. Needed only for kind
  O. Without the promise it is false (hyperbolic escapes have gap floors on open sets). `s1-l2`
  Corollary 4.3' (read). `the_parabolic_set_is_null`.
* **C3 / H0.** A rational start with `V_x = M_full` exists. **Open**, neither proved nor refuted
  (`c4-t3-s2-l7`, `s3-l1`). `existence_of_a_zariski_dense_rational_start`.
* **C6.** Every invariant real algebraic stratum through a rational start carries an admissible
  measure (equivalently, no invariant algebraic stratum has a wandering open piece of kind B or O).
  Shown for `M_full`; open in general (`s1-l5` C6, read). `no_algebraic_stratum_has_a_wandering_open_piece`.
* **J1, J2'.** T2 Theorem 5(b) (a witness with `Phi_t(x)` in the interior of its box gives a
  relatively open piece of the kind), and every B/O answer-set state returns to a collision-free
  compact (`liminf (size + 1/gap) < infinity`). Read as statements (`s1-l3`). `the_witness_gives_an_open_part_of_the_kind`,
  `the_answer_set_returns_to_a_collision_free_compact`.
* **J-fmt, J-SA.** The acceptance set of a t2 witness is semialgebraic; semialgebraic local
  dimension and Zariski closure dimension. Textbook (`s3-l4`, read as statements).
  `acceptance_sets_of_the_t2_formats_are_semialgebraic`, `semialgebraic_local_dimension_and_zariski_closure`.

| Source | Status |
| --- | --- |
| `LEAF_B.md` (T, T1 to T3), `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` g9-t3 | read |
| `CORE-c4-t3.md` (the core verdict) | read |
| `c4-t3-s1-l1` (bounded interior non-wandering), `s1-l2` (oscillatory), `s1-l3` (Herman forces), `s1-l4` (standard strata), `s1-l5` (no robust hardness) | read |
| `c4-t3-s3-l1` (collapse off strata), `s3-l4` (codimension two) | read |
| `c4-t3-s2-l3` (Picard VI refutation), `s2-l4` (standard strata equations), `s2-l6` (Zariski density) | status, sections, and joins read |
| Herman, ICM 1998, section 7 | **quoted**, not read. Only the name of the question is used. |
| Liouville, Baire, flow-box, Bochnak-Coste-Roy, Morse lemma | textbook, recalled, **not read**. |
| Alekseev, Chazy, Marchal-Saari (parabolic measure) | **named only**, not read. Nothing rests on them beyond naming (Z). |

No float run is used. Every number in the program is exact.

## 1. The statement

Fix rational masses, `G = 1`, hit distance `d > 0`. Work in the lift of T2 section 5: `y = (q, v, s)`,
`s_ij r_ij = 1`, a polynomial field with rational coefficients. `M_c` is the lifted joint level of
the classical integrals (energy `E < 0`, angular momentum, centre of mass) at rational `c`. A
*rational start* is a rational point of the lift (all `r_ij = 1/s_ij` rational).

* `X` = starts of the level with no hit and no escape of positive limit speed. On `X`, `X = B ⊔ P ⊔ O`
  by the limsup/liminf of the size (Chazy; `c4-t3-s1-l1`, `s1-l5` J-K).
* `V_x` = the Q-Zariski closure of the forward orbit, the smallest invariant Q-variety through `x`
  (`s3-l1` Lemma 2.1).
* A stratum `W` is a Q-irreducible invariant real algebraic subvariety of `M_c`.
* `F_{d,R}(W) = { y in W : orbit exists for all t >= 0, gap >= d, diam <= R }`, compact and forward
  invariant.
* Reduced Herman on `W`, `Her(W)`: `Omega(W)`, the non-wandering set of the restriction, has empty
  interior in `W`.

The lemma to prove, read as a stratified scope statement:

> (A) For every stratum `W` used, either `W` carries an invariant measure (IM) finite on `F_{d,R}(W)`
> and positive on relatively open sets, or `F_{d,R}(W)` is empty, or no such measure exists and this
> is exhibited.
> (B) The B/O return lemma and the reparametrised-time comparison hold on every stratum that carries IM.
> (C) On each named stratum, `Her(W)` is proved, disproved, or left open with the exact missing input;
> for kind O the premise is (Z). Under `Her` on the joint level, every semialgebraic acceptance set has
> codimension at least two at a start with `V_x = M_full`.
> (D) The hypothesis class is non-vacuous, or proved empty.

## 2. The two questions that must not be merged

Herman's own question is for the **spatial energy level** `M^E = {H = E}`, on the reparametrised
flow. The right ambient set for a start's hull is the **joint level** `M_full = {H = E, L = l}` (`s1-l3`
F3, `s3-l4` Correction 1: the angular momentum is a polynomial integral, so `V_x = M^E` never holds).
An open set of `M_full` is a null set of `M^E`, so:

* `Her(M_full)` does **not** follow from Herman's `Her(M^E)`, and does not imply it. Neither
  implication is proved (`s1-l3` F3, `s1-l4` section 7).
* Every statement below is labelled with its level. The word "Herman" alone is not used.

The program checks the finite shadow of the reason (`s3-l4` items 1, 2): two states on one energy
level with different angular momentum, so the smallest invariant variety through a start lies inside
`M_full`, never equal to `M^E`. Reproduced in the c4-t3-s3-l4 program, not re-run here.

## 3. Invariant measures on the strata

### 3.1 The joint level and its singular set

Let `L` be the Liouville volume on the centre-of-mass-zero phase space, `H` and `J` the energy and
the (planar) angular momentum. At a point where `dH` and `dJ` are independent, the Leray form
`omega = L / (dH ^ dJ)` restricted to `M_c` is a smooth positive volume, and `L_X omega = 0` on the
level (`s1-l3` J3, re-proved by hand there). The criterion used:

> **IM(W).** `W` has an invariant relatively open dense subset `W°` that is a manifold with a smooth
> positive density `mu_W` kept by the flow, and `mu_W(F_{d,R}(W) ∩ W°) < infinity` for all `R, d > 0`.

**Regular levels.** `dH ^ dJ = 0` only at a relative equilibrium (where `X_H = lambda X_J`). Away
from them the level is regular, and `F_{d,R}` is compact (`C1`: on `E < 0`, `m|v|^2 <= 2U <= 2s/d`,
so speeds and momenta are bounded on `gap >= d`), so `mu_W(F_{d,R}) < infinity`.

**Singular (relative-equilibrium) levels.** These are the Euler and Lagrange critical levels. Their
values are `E c^2 = -kappa_k`, one constant per central-configuration class (`s1-l3` (b)).
* **Lagrange.** Exact: `kappa = sM^3/(2M)` with `sM = m12 + m13 + m23`, `M = m1 + m2 + m3`
  (program `the_lagrange_critical_value_is_rational_in_the_masses`), rational for rational masses.
  The amended potential `V_c(r) = -sum m_a/r_a + c^2/(2I)` is critical at the equilateral triangle
  (program `the_amended_potential_is_critical_at_the_equilateral_triangle`) with non-degenerate
  Hessian `-3 diag(m) + (4/sM) m m^T`, determinant `9 m12 m13 m23 > 0` (program
  `the_lagrange_relative_equilibrium_is_non_degenerate`). So the critical set is Morse-Bott of
  transverse rank 6; with the radial scaling lemma (`delta(Q)` over `|y| < rho` scales as `rho^{n-2}`,
  `n = 6`; program `the_sqrt_U_time_change_has_a_log_divergent_weighted_fibre_measure` for the
  contrast), the fibre measure of a tube is finite.
* **Euler levels** and the **spatial** problem (singular set of the vector `J` at `c = 0`, rectilinear
  motions) stay **open**: `euler_and_spatial_levels_carry_im`.

The critical Lagrange level is not empty of rational starts: the equal-mass 3-4-5 start has
`E = -121/450`, `c = 45/11`, `E c^2 = -9/2`, exact (program
`a_rational_start_lies_on_the_lagrange_critical_level`). So the IM computation at singular levels is
needed, not a formality.

### 3.2 Where no invariant measure exists

The relative form of the recurrence lemma is **false** without IM. Two exact toys (program B1, B3):

* `H = p q` on `R^2`, invariant line `V = {q = 0}`; on it the flow is the halving map `p -> p/2`. The
  open bounded arc `(1, 2)` never returns (program `the_dissipative_line_has_an_open_arc_that_never_returns`).
  Its point is of kind B (bounded, floored), open in `V`, and wandering. `V` carries no measure
  positive on opens and finite on compacts: `dt` along the arc is infinite near `0`.
* Translation `n -> n + 1` on `Z` keeps the counting measure (full support) yet no bounded arc
  returns (program `a_translation_keeps_a_full_support_measure_and_has_no_recurrence`). So a
  full-support invariant measure alone is not enough; returns must land in a set of **finite mass**.

**Where this bites in three bodies.** A stratum that contains a wandering open piece of kind B or O
has **no** admissible measure (its images, of equal positive mass, would not fit in a finite-measure
set). Whether an invariant *algebraic* three-body stratum can contain such a piece is open
(`no_algebraic_stratum_has_a_wandering_open_piece`, `s1-l5` C6). The stable manifold of a hyperbolic
periodic orbit is exactly such a wandering open set, and it is **not known to be algebraic**; the t2
formats use algebraic strata only. So the failure mode of section 3.2 is exhibited, but no
three-body stratum is proved to realise it. This is the sharpest hole in the measure half.

### 3.3 Vacuous strata: no measure is needed

Two standard strata never meet `X`, so their floored sets are empty and the statement is vacuous.

* **Collinear (fixed line).** Any masses, any `E < 0`: the outer gap `c = x3 - x1` is strictly
  concave, `c'' = -m2(1/a^2 + 1/b^2) - (m1+m3)/c^2 < 0` for all `a, b > 0` (program
  `the_collinear_outer_gap_is_strictly_concave`). The argument of `s1-l4` Theorem 1 (read) then gives
  a collision at finite time. So `Collinear ∩ X = empty`, `F_{d,R} = empty`, and reduced Herman
  holds there vacuously.
* **Mirror isosceles (ii) and pair-axis isosceles (iv)**, equal masses: the pair gap
  `rho'' = -2 m/rho^2 - m_k rho/s^3 < 0` (program `the_mirror_isosceles_pair_gap_is_strictly_concave`),
  and `s1-l4` Theorem 2 (read) gives a collision. Empty as above.

So among the standard strata, the measure question is live only on the planar level, the spatial
level, the Sitnikov-type stratum, the central stratum, and the homographic strata.

## 4. The B/O recurrence and the reparametrised-time comparison

**Lemma R (B and O together).** Let `W` carry IM, and let `U` be open in `W`, inside `X`, with
`liminf_t diam < infinity` along every orbit in `U` (so `U` may lie in B, or in O, or in both). Then
`U` is inside `Omega(W)`, so `Her(W)` fails.

*Proof* (shown in `s1-l5` section 3; the two counting facts are checked here).

1. **Integer times and a compact floored set.** On `gap >= d` the size is Lipschitz with constant
   `Lambda = 2 v_max` (`C1`, speed bound). A point of `U` with `liminf diam = ell` hits `K(R, d)` for
   infinitely many integer times, for some integer `R`.
2. **Positive mass.** `U` is covered by countably many `A_R = {y in U : T^n y in K(R, d) infinitely
   often}`; some `A_R` has positive measure.
3. **First-return map.** On `Lam = {z in K(R, d) : T^n z in K(R, d) infinitely often}` define `R(z) =
   T^{r(z)} z` with `r(z)` the least positive return to `K(R, d)`. Then `R` is injective on `Lam` and
   keeps `mu`. Injectivity is step 3 of `s1-l5`; the program checks it exhaustively over all 1546
   partial injections of 5 points (`the_first_return_map_is_injective`). Bounded image multiplicity
   (the counting step) is `a_wandering_set_has_bounded_multiplicity` (all partial injections of 4
   points, all `T0`).
4. **Finite Poincaré.** `mu(Lam) <= mu(K(R, d)) < infinity` by IM-fin. Iterating `Q = R^N` gives an
   overlap, hence a return to `U` at elapsed time `> T0`.

Kind B has `liminf diam` finite by definition; kind O is the case this lemma adds over `s1-l1`
(which needs a compact forward-invariant piece, which O never has). Kind P has `liminf = infinity`,
step 1 fails, and the lemma says nothing about P (`s1-l5` C5).

**Reparametrised time.** Herman's flow is `phi_e X_H` (`phi_e > 0` smooth), the same orbits run at
rate `phi_e`. On a fixed floored band the state stays in a compact `K_S`, where `phi_max = sup phi_e`
is finite. `K` visits at distinct integer times, each occupying a unit interval inside `K_S`,
contribute new time at least `1/phi_max` apiece, so total new time is at least `K/phi_max` (program
`the_reparametrised_time_comparison`: `0 < phi <= phi_max` gives `K/phi_max <= K/phi`). Hence new time
tends to infinity with `K`, and **no completeness argument is needed**. This is what `s1-l5` section 4
proves; the earlier "the new flow is complete" route is wrong and replaced.

**The floor is a real input.** With the time change `ds = sqrt(U) dt` the size has bounded rate, but
the weighted fibre measure on `M_full` near a binary collision scales with exponent `-1` (log
divergent); on the energy level alone the exponent is `-1/2` (integrable). Program
`the_sqrt_U_time_change_has_a_log_divergent_weighted_fibre_measure`. So kind O without a return to a
collision-free compact stays open (`s1-l3` Remark 3).

## 5. The scope: reduced Herman on each named stratum

### 5.1 The table

`Her(W)` at `E < 0`, floor `d` and bound `R` free, per the standard strata (`s1-l4` table, read):

| Stratum | Meets X? | `Her(W)` | Why |
| --- | --- | --- | --- |
| collinear, fixed line | **no** (3.3) | true, vacuous | outer gap concave |
| planar mirror isosceles (ii) | **no** (3.3) | true, vacuous | pair gap concave |
| pair-axis isosceles (iv) | **no** (3.3) | true, vacuous | pair gap concave |
| Sitnikov-type (iii) | yes (`x*`, section 6) | **false** | strict minimum of `H` at fixed `l` |
| central (Kepler) | yes | **false** | periodic Kepler ellipse |
| homographic (Kepler) | yes | **false** | periodic Kepler scaling |
| planar level | yes | **open** | reduced Herman; not Herman's own |
| spatial level | yes | **open** | Herman 7.3 (quoted) |

Two entries are complete theorems:

* **Central and homographic strata are Kepler.** The gaps are a fixed multiple of one scale `r(t)`
  obeying a Kepler problem (`s1-l4` Theorems 5, 6, read); at `E < 0` and angular momentum `!= 0` the
  orbit is a periodic ellipse with periapsis `> 0`, so every point is non-wandering and `Her` is false.
* **Sitnikov-type stratum.** Masses `(1,1,1)`: with `E = -1/4`, `l = 5` the reduced potential
  `U(r) = l^2/r^2 - 5/r` has a strict minimum at `r = 10` (program
  `the_sitnikov_rational_start_is_in_X_with_a_gap_floor`), so a small energy level around `x*` is
  compact, has a gap floor, and is an open set of floored bounded orbits. `Her` is false there. The
  band `l^2 in (24, 251/10)`, `E = -199/800` holds rational points (program
  `the_sitnikov_open_band_is_non_empty`). These are the strata where an open (robust) certificate can
  exist.

The **planar** and **spatial** rows are open. For the planar row this is the reduced-level statement
`Her(M_full)`, which is what section 5.2 uses. Herman's own question is the spatial energy-level row
(quoted, not read). The program records both open.

### 5.2 What Herman forbids, and the codimension-two statement

**Theorem (B/O, `s1-l3` Theorem 2, read).** Let `(t, Y, V0)` be a certificate with `V0` Q-invariant,
IM(V0), answer B or O, and `Phi_t(x) in int V0`. Then `Her(V0)` fails. So under `Her` on every
IM-carrying member of the class, an accepted B/O start is accepted only through a member **without**
IM.

**Theorem (semialgebraic acceptance, `s3-l4` Theorem 4, read).** Let `A` be flow-invariant, `Her(W)`,
and `x` a smooth point of `W` with `V_x = W`, `n = dim W`. Let `S` be semialgebraic with `x in S` and
`S ∩ W ⊆ A`. Then the local dimension of `S ∩ W` at `x` is at most `n - 2`.

*Proof sketch.* Suppose `dim = n`: `S` is open in `W` and inside `A`, contradicting `Her`. Suppose
`dim = n - 1`. Either the field is transversal to a smooth stratum `N` of `S`, and the flow-box map
`(m, t) -> Phi_t(m)` sweeps an open set of `W` (program
`a_transversal_slice_sweeps_an_open_set_in_the_rotation_toy`: Jacobian determinant `n`, nonzero), or
the field is tangent to `N` everywhere, and then the ideal of `N` is closed under the field (program
`a_tangent_hypersurface_has_an_ideal_closed_under_the_field`), so the Zariski closure is an invariant
variety of dimension `n - 1` containing `V_x = W`, a contradiction. Uses J-SA. []

Codimension two is possible, so this does not exclude all proofs: a rational point lies on many
Q-varieties of codimension two, and a countable family of such sets can cover all rational points.
What it excludes is a **robust** proof, i.e. one whose acceptance set has an open or
codimension-one piece at `x`.

### 5.3 The three exception classes

The codimension-two theorem does **not** reach:

* **Non-semialgebraic analytic acceptance sets.** An analytic hypersurface `N` can have Zariski
  closure all of `W`, so the `k = n - 1` argument fails. For kind P the local stable manifold of
  parabolic infinity `W_loc` is exactly such an invariant analytic hypersurface inside `A_P`
  (`s3-l4` section 6). So a P-witness of the exact-equality format is not barred. This is t2's open
  L5'.
* **Infinitely many open (Diophantine) conditions.** A KAM proof checks `|k . omega| >= gamma |k|^{-tau}`
  for every `k`; the intersection is not semialgebraic, has empty interior and positive measure. The
  codimension-two theorem does not touch it. Whether such a proof exists is not decided here.
* **Starts with `V_x < W`.** The analysis moves to `V_x`, and needs IM on `V_x` (section 3.2). This is
  the S1-L2 gap, open.

Beyond these, `s1-l5` Theorem 1 (read) gives the robust-hardness statement: under `Her` on a class of
admissible varieties, **no start of kind B or O is robust**; so a hardness reduction whose targets are
all robust refutes `Her`. Computability and undecidability of the reduced set are idle (`s1-l5` C3).

### 5.4 Kind O and premise (Z)

The B half of the codimension-two theorem needs only `Her` on the joint level. The O half needs, in
addition, that `P_d` is `mu`-null ((Z), `s1-l2` Corollary 4.3', read): without it, an open set could
be almost all P, and "P has empty interior" does not exclude a full-measure set of empty interior.
(Z) is open. So every O statement below is conditional on `Her` **and** (Z). Kind P needs neither
Herman nor (Z): its empty interior is t2 Theorem 8, on Q_P (quoted, not read).

## 6. Non-vacuity

The obstruction theorems are empty if no rational start has `V_x = M_full` (`s1-l3` item 6, `s3-l4`
L-Z). Two honest statements:

1. **Existence of `V_x = M_full` is open** (`existence_of_a_zariski_dense_rational_start`, C3 /
   H0(M_c)). If every rational start lies in `Z_all`, then `s1-l3` Theorem 3 and `s3-l4` Theorem 4 are
   true and vacuous. The single gate `c4-t3-s2-l7` (an explicit Zariski-dense rational start, or a
   proof none exists) is not decided here. `s3-l1` Proposition 6 (read) shows no soft argument can
   decide it: closedness, measure, empty interior and computability of the frequency map are
   consistent with both answers.
2. **The hypothesis class is non-vacuous in the stratum-relative sense.** The rational start `x*`
   (section 5.1, program `the_sitnikov_rational_start_is_in_X_with_a_gap_floor`) has `E = -1/4 < 0`,
   gaps `10, 5, 5`, is bounded with a floor, so lies in `X` of kind B, and is a strict minimum of `H`
   at fixed `l`. Its orbit lies on the Sitnikov-type stratum, a proper invariant subvariety of
   `M_full`; `Her` is **false** there, so the codimension-two theorem correctly does not apply, and an
   open certificate exists relative to the stratum. This is the non-vacuous rational start the earlier
   arguments lacked: the class of strata on which a robust B certificate exists is non-empty.

So the honest closed form of (D): the **robust, stratum-relative** hypothesis class is non-empty
(`x*`), and the **Zariski-dense** class is open. The core obstruction remains conditional on C3.

## 7. What is shown and what is not

**Shown by the program (exact, no sorry):** A1, A2 (recurrence counting); B1, B2, B3 (the no-measure
toys and the periodic-orbit failure of "Herman everywhere"); C1, C2 (speed bound; the sqrt(U)
divergence); D1 to D7 (collinear and mirror concavity; Lagrange critical value, criticality,
non-degeneracy, rational critical start; the Sitnikov rational start and its band); E1 to E3
(flow-box and tangent-ideal toys; the reparametrised-time comparison).

**Shown by hand, on the named joins:** Lemma R (section 4), the reparametrised time comparison, the
per-stratum table (section 5.1), the codimension-two theorem (section 5.2), the exception list
(section 5.3).

**Not shown (open or textbook, named as sorries):** J-L, J-IM on Euler/spatial levels, `Her(M_full)`
planar and spatial, (Z), C3 existence, C6 (no wandering algebraic piece), J1, J2', J-fmt, J-SA.

## 8. Sorries, by name

Program `--sorries` lists 12 named sorries, 13 theorems resting on them:

1. `liouville_keeps_the_measure_of_the_level` (J-L). Textbook.
2. `the_joint_level_carries_im` (J-IM, planar regular + Lagrange). Hand, `s1-l3` section 2.
3. `euler_and_spatial_levels_carry_im`. **Open.**
4. `herman_on_the_planar_level_is_open` (reduced Herman). **Open.**
5. `herman_on_the_spatial_level_is_open` (Herman 7.3, quoted). **Open.**
6. `the_parabolic_set_is_null` ((Z), kind O). **Open.**
7. `existence_of_a_zariski_dense_rational_start` (C3 / H0). **Open.**
8. `no_algebraic_stratum_has_a_wandering_open_piece` (C6). **Open.**
9. `the_witness_gives_an_open_part_of_the_kind` (J1, T2 Thm 5(b)).
10. `the_answer_set_returns_to_a_collision_free_compact` (J2').
11. `acceptance_sets_of_the_t2_formats_are_semialgebraic` (J-fmt).
12. `semialgebraic_local_dimension_and_zariski_closure` (J-SA).

Ruff and pytest were not run; only this program was run with `totum` and `--sorries`.
`general_theorem.totum.py` was not changed, so its sorry list is unchanged. No other file was edited.
No commit.
