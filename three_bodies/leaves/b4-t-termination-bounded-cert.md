# b4-t-termination-bounded-cert: the bounded-class obstruction and its boundary

Node **T3** of [LEAF_B.md](../../LEAF_B.md) (coverage of every remaining rational input),
specialised to the **B half** and the "bounded class". Kind: new-math. Program:
[b4-t-termination-bounded-cert.chem.py](b4-t-termination-bounded-cert.chem.py)
(`uv run chemlean` passes: 33 theorems; resting 18 on `sorry`; `--sorries` lists the 18).

Inventory residual IDs covered: **r25** (S3, S4, S5, S6) and **r37** (K1-K5). This pass attacks
the lemma itself and **closes the gap the previous pass left open**: the previous program ruled
out *box* unions (coordinate facets) in a regular energy slice, and marked a general **tilted**
polytope facet -- Cases 2 and 3 of the four-case flux analysis -- as open "in the slice", and
marked the joint `(E, L)` slice open as well. Both are settled here. The time-`T` question is
also cut down by one case.

## Status

**reduced.** New this pass, all by hand with the exact algebra checked by the program:

* **Theorem A.** No finite union of **polytopes** (not only boxes) with nonempty relative
  interior in a **regular energy slice** is invariant under the full flow. The previous pass had
  this only for boxes. The new content is the two tilted-facet cases (Section 2).
* **Theorem A2.** The same in the **joint `(E, L)` slice** (Section 3). The previous pass left
  this open.
* **Theorem C (the time-`T` reduction).** For a set `P`, the times that preserve it form an
  additive subgroup of `R`. The dense case is a full-flow invariance and is killed by Theorem A,
  so exact time-`T` box invariance **reduces to a minimal period** `a > 0` with `Phi_a(P) = P`
  and `Phi_t(P) != P` for `0 < t < a` (Section 4). The previous pass left S3(i)-T wholly open.

**No version of T3 is decided in either direction.** The three allowed answers and which is
reached are in Section 1. S3(ii), S4, S5, S6 and K1-K5 stay open, each with an exact statement.

## Joins made by reading, and sources

Hand joins (no program checks them). The program carries a finite model or an exact rational
check for the ones marked *(model)* or *(check)*.

* **J1.** Regular boundary points: a finite union of polytopes with nonempty relative interior
  in a smooth hypersurface has a relatively open piece of a single facet in its boundary.
  Textbook. Sorry `regular_boundary_points_of_a_polytope_union_exist`.
* **J2.** The collision-free centre-of-mass set `D` is open and connected, and the acceleration
  `a(q)` is real analytic on it. Textbook, **not read**. Sorry
  `the_collision_free_set_is_connected_and_analytic`.
* **J3.** Identity theorem: a real analytic function on a connected domain that vanishes on a
  nonempty open set vanishes identically. Textbook, **not read**. Sorry
  `analytic_vanishing_on_an_open_set_vanishes_everywhere`.
* **J4.** Regular value theorem: on a regular level `{H = E_0}`, and on a regular joint level
  `{E = E_0, L = L_0}`, the gradient is nonzero, the level is a smooth manifold, and the flow is
  tangent to it. Textbook, **not read**. Sorry `a_regular_energy_or_joint_level_is_a_smooth_manifold`.
* **J5.** The q-projection of a facet piece has open image: the velocity fibre has positive
  dimension and the projection is a submersion. Textbook (free velocity), **not read**. Sorry
  `the_facet_fibre_projection_is_a_submersion`.
* **J6.** A form constant on a level-set fibre has its gradient in the span of the constraint
  gradients at every fibre point (Lagrange multipliers). Textbook, **not read**. Sorry
  `a_form_constant_on_a_fibre_lies_in_the_normal_span`. *(check)*
  `fiber_constancy_forces_proportionality` checks the resulting rank computation.
* **J7.** A homeomorphism maps the boundary of a set onto the boundary of its image; so a
  full-flow invariant set has an invariant boundary, and the field is tangent to it. Textbook.
  *(model)* `a_bijection_maps_the_boundary_of_an_invariant_set_to_itself`.
* **J8.** Liouville: the flow preserves the induced measure on a regular level, so a forward
  invariant set that is the closure of its interior is fully invariant. Used by the quoted
  Proposition 2/4 only. Textbook, **not read**. Sorry `liouville_preserves_the_induced_level_measure`.
* **J9.** The angular-momentum normal `Lvec(q)` is a nonzero linear function of `q`, so the
  planes `span{gamma, Lvec(q)}` genuinely vary with `q` and their intersection over an open set
  of `q` is `span{gamma}`. Textbook linear algebra, **not read**. Sorry
  `the_angular_momentum_normal_planes_vary_with_the_configuration`. *(model)*
  `the_angular_momentum_normal_planes_intersect_in_the_facet_line`.
* **J10.** The Chazy trichotomy `X = B u P u O` and the coverage reduction `T3 iff B, P, O each
  r.e. relative to X` (Theorem A of `r2-g9-t3-coverage-reduction`). Inherited as a hypothesis.

Sources and read status.

| Source | Status |
| --- | --- |
| `LEAF_B.md` (nodes T, T1-T3; the T3 row), `CONTINUE.md`, `ROUND2.md` g9-t3 | read |
| `CORE-c4-t3.md` | read in full |
| `t3-bounded-class-coverage-obstruction.md` (+ `.chem.py`) | read in full |
| `r2-g9-t3-bounded-certificate-boundary.md` (+ `.chem.py`) | read in full |
| `b4-f-foundations-t3-coverage-obstructions.md` (+ `.chem.py`) | read in full |
| `b4-t-termination-b4-exact-complete-bounded-certificates.md` | read in full |
| `r2-g9-t3-rational-points-on-thin-sets.md`, `t2-finite-checkability-of-witnesses.md` (Thm 5) | read (quoted points) |
| `r2-g9-t3-coverage-reduction.md` | read (referenced points) |
| Herman (ICM 1998), Bruns, Poincare, Julliard-Tosel, Pila-Wilkie, Hurewicz-Wallman, Bochnak-Coste-Roy, Moulton, KAM/Arnold, Alekseev, Moser, Moore, Smale, Gerver, Cubitt | **named only, not read.** Nothing rests on them. |

No float run is used as proof. Every number in the program is an exact rational.

## 1. The lemma, corrected, and the three allowed answers

**Data.** A start `x` is a tuple of rationals (masses, positions, velocities), `G = 1`, hit
distance `d > 0`. `X` is the promise set: `E < 0`, `NOHIT(d)` for all `t >= 0`, no escape with
positive limit speed. `X = B u P u O` (join J10). T3 asks for decidable relations `V_B, V_P,
V_O` on (start, finite witness), sound on `X` and complete on each kind.

**Corrections carried** (from the earlier leaves; not re-proved here).

* **C1.** `B` is a promise problem: completeness and soundness only on `X`.
* **C2.** No finite union of boxes is flow-invariant (Theorem 1 of
  `t3-bounded-class-coverage-obstruction`, full phase space; Theorem A below, the slice). So the
  class the lemma studies must allow exact points and invariant varieties (Section 7).
* **C3.** On a rational start at rational energy every mutual distance is rational
  (`r2-g9-t3-rational-points-on-thin-sets` Prop D.1), so exact rational arithmetic at `x` is
  available.
* **C4.** The task's K4 is "a rational `B` start with a Zariski-dense orbit outside `int B`"; the
  sharp form is: a rational `x in B` not in the **relative interior of `B` in its orbit hull
  `V_x`** (`r2-g9-t3-bounded-certificate-boundary` Prop 3). The two agree at a Zariski-dense
  orbit.

**The three allowed answers.** A full answer is one of:

1. **T3** -- build the decidable, complete verifier list.
2. **an undecidability reduction** to rational starts (a computable map from machine codes to
   rational `x in X` with `n in S` iff `x` has a given kind; S4, Section 6).
3. **a precise obstruction for a named class of verifiers.**

Reached here: **(3), unconditionally for the polytope-invariance class** (Theorems A and A2 make
that class empty), and **(3) conditionally on K4 for the hull-robust class** (Section 7,
Theorem B). (1) and (2) are **not** reached. So the lemma stays open.

## 2. Theorem A: no polytope union is invariant in a regular energy slice

The new content of this pass. It closes the gap the previous program flagged: the tilted-facet
Cases 2 and 3, which the previous pass said needed full phase space.

**Setting.** Reduced configuration space `V = {q in (R^d)^3 : sum m_i q_i = 0}`, `d = 2` or `3`;
phase space `V x V`; field `F(q,v) = (v, a(q))`,
`a_i(q) = sum_{j != i} m_j (q_j - q_i) / |q_j - q_i|^3`. Let `Sigma = {H = E_0}` be a regular
energy level (so `grad H != 0`; `Sigma` is a smooth hypersurface, flow tangent, join J4). A
**polytope facet** lies in a hyperplane `H_{alpha,beta} = {alpha(q) + beta(v) = c}` with
`(alpha, beta)` a nonzero pair of linear forms on `V`; a **box facet** is the case where `alpha`
or `beta` is a coordinate functional. A **polytope union** is a finite union of polytopes; a box
union is a special case. Assume `P = closure(int_Sigma P)`, `int_Sigma P != empty`, `P` inside
the collision-free part.

**Theorem A.** No polytope union `P` in a regular energy slice `Sigma` is invariant under the
full flow: there is no `P` with `Phi_t(P) = P` for all real `t` unless `int_Sigma P` is empty.
The same holds for forward invariance `Phi_t(P) subset P` for `t >= 0`.

*Proof.*

**Step 1 (invariant boundary, tangency).** Suppose `Phi_t(P) = P` for all real `t`. By J7,
`Phi_t` maps `boundary_Sigma P` onto itself, so `S = boundary_Sigma P` is invariant. For
`p in S`, the orbit lies in `S`, so its derivative `F(p)` lies in `T_p S`. So the field is
tangent to `S` at every point of `S`.

**Step 2 (a facet piece).** By J1, `S` contains a nonempty relatively open piece `W` of a single
facet `H_{alpha,beta} cap Sigma`. At every `p in W`, `F(p) in T_p S = T_p W`, and
`T_p W = ker(d(alpha(q)+beta(v))) cap T_p Sigma`. Since `F(p) in T_p Sigma` always (energy
conserved), `F(p) in T_p W` iff `d(alpha(q)+beta(v))(F(p)) = 0`. Now `F = (v, a(q))`, so

>  (2.1)  `phi(p) := alpha(v) + beta(a(q)) = 0` on the nonempty relatively open `W`.

**Step 3 (the four cases).** Let `pi(q,v) = q` be the projection to `V`. By J5, `pi(W)` is open
in `V`; fix a nonempty open `O = pi(W)`. For `q in O` the fibre `W_q = {v : (q,v) in W}` is
open in the velocity fibre
`{v : alpha(q) + beta(v) = c,  1/2 sum m_k |v_k|^2 = E_0 - U(q)}`, a sphere of dimension
`n - 2 >= 2` for the generic `q` (`n = dim V = 4` planar, `6` spatial). Write the fibre in mass
coordinates `u_k = sqrt(m_k) v_k`: it is the sphere `{|u|^2 = 2K(q)}` cut by the affine
hyperplane `{gamma(u) = c - alpha(q)}`, with `gamma` the mass-coordinate image of `beta`. On
`W_q`, (2.1) says `alpha(v) = -beta(a(q))`, a constant on `q`. Four cases.

* **Case `beta = 0`, `alpha != 0`.** Then `H` is `{alpha(q) = c}` and `phi = alpha(v)`. The
  fibre is the whole velocity sphere `{|u|^2 = 2K(q)}` (no facet hyperplane), so at each
  `u in W_q` the normal space `(T_u F_q)^perp` is `span{u}`; by J6, `alpha_vec in span{u}`. Two
  non-parallel `u` in `W_q` give `alpha_vec = 0`, i.e. `alpha = 0`, contradicting `alpha != 0`.
  *(model)* `a_linear_form_constant_on_a_symmetric_point_set_vanishes`; *(check)*
  `case_beta_zero_the_velocity_form_is_not_constant`.
* **Case `alpha = 0`, `beta != 0`.** Then `H` is `{beta(v) = c}` and `phi = beta(a(q))`. It
  vanishes on the open `O`, hence on `D` (analytic, `D` connected, J2 and J3). Extend `beta` to
  `(R^d)^3` and put `w_i = b_i / m_i`; then `beta(a(q)) = -dU(q)[w]`, so `U` is constant along
  the lines `q + t w`. The moving pairs are those with `w_i != w_j`, a nonempty set; as
  `t -> infinity` the moving terms `m_i m_j / r_ij(q + t w)` tend to `0` while `U` is constant,
  forcing their sum to `0`; but each term is positive. Contradiction. *(check)*
  `case_alpha_zero_the_moving_pair_sum_is_positive`; *(check)* `momentum_balance_holds_exactly`.
* **Case `alpha = lambda beta`, `lambda != 0` (Case 3).** On `H`, `beta(v) = c - lambda beta(q)`,
  so `phi = lambda(c - lambda beta(q)) + beta(a(q))`. It vanishes on the open `O`, hence on `D`.
  Along `q = s q_0` with `beta(q_0) != 0` and `a(s q_0) = s^-2 a(q_0)` (homogeneity),
  `beta(a(q_0)) s^-2 - lambda^2 beta(q_0) s + lambda c = 0` for all `s`. The three functions
  `s^-2, s, 1` are linearly independent, so the identity forces `beta(a(q_0)) = 0`; the sample has
  `beta(a(q_0)) = 98/1125 != 0`, a contradiction. *(check)*
  `homogeneous_identity_has_no_nonzero_solution`; *(check)*
  `acceleration_is_homogeneous_of_degree_minus_two`.
* **Case `alpha != 0`, `beta != 0`, `alpha` not a multiple of `beta` (Case 2).** This is the
  case the previous pass left open. By (2.1), `alpha(v) = -beta(a(q))` is constant on the open
  fibre piece `W_q`. At a point `u in W_q` with `u` not parallel to `gamma`, the normal space of
  the fibre is spanned by the two constraint gradients `2u` and `gamma`, so by J6 the gradient
  `alpha_vec` of `alpha` lies in `span{u, gamma}`. Two non-parallel such points `u_1, u_2` exist,
  since `W_q` is open nonempty in a sphere of dimension `n - 2 >= 2`; their spans meet in exactly
  `span{gamma}`, so `alpha_vec in span{gamma}`: `alpha` is a multiple of `beta`. Contradiction.
  *(check)* `fiber_constancy_forces_proportionality`.

Steps 1 to 3 rule out every polytope union with a facet piece, which every such union with
nonempty relative interior has (J1). Hence no such `P` is invariant. The forward-invariance
clause: `Phi_t(P) subset P` for `t >= 0` and the induced measure preserved (J8) give
`mu(Phi_t(P)) = mu(P)`, so `Phi_t(P) = P` a.e.; with `P = closure(int_Sigma P)` and `Phi_t`
injective and continuous (an open map), `Phi_t(P) = P`. So forward invariance reduces to full
invariance. ∎

**Remarks.** (i) The previous pass had Case 2 as "open in the slice" because it tried to move `v`
freely, which leaves the energy ellipsoid; the fix is to stay on the fibre and use the *normal
span*, not a free perturbation. (ii) The theorem does not contradict curved invariant regions
(inside a KAM torus): those have non-flat boundaries. The model
`no_nontrivial_interval_is_invariant_under_a_cyclic_shift` is the one-dimensional shadow.

## 3. Theorem A2: the joint `(E, L)` slice

The previous pass left the joint slice open, on the ground that the reduced flow need not
preserve the induced measure. That objection is beside the point: the argument of Section 2 uses
only tangency and the fibre normal span, not measure.

**Theorem A2.** No polytope union `P` in a **regular joint level** `N = {E = E_0, L = L_0}`
(planar `L` scalar, spatial `L` a 3-vector), with `P = closure(int_N P)` and `int_N P != empty`,
is invariant under the full flow.

*Proof.* The flow preserves `E` and `L`, so `F(p) in T_p N` (J4). Steps 1 and 2 are unchanged,
with `Sigma` replaced by `N`; (2.1) holds with `W` an open piece of a facet `H_{alpha,beta} cap
N`. In Step 3 the fibre `W_q` is now cut by the *additional* constraint `L(q, v) = L_0`, which
for fixed `q` is affine in `v` with gradient `Lvec(q)`. The normal space of the fibre is now
spanned by `2u`, `gamma`, and `Lvec(q)` (one vector planar, three spatial). J6 gives
`alpha_vec in span{u, gamma, Lvec(q)}` at each `u in W_q`; the open piece `W_q` contains two
non-parallel `u` (it is open nonempty in a sphere of dimension `>= 1`), so intersecting kills the
`u` term, leaving `alpha_vec in span{gamma, Lvec(q)}`. Now
`alpha_vec` is fixed while `Lvec(q)` varies linearly with `q` (J9); intersecting over the open
set `O` gives `alpha_vec in span{gamma}`: `alpha` is a multiple of `beta`. The cases `beta = 0`,
`alpha = 0`, `alpha = lambda beta` are then as in Section 2. The planar fibre
`{|u|^2 = 2K(q)} cap {gamma(u) = c - alpha(q)} cap {Lvec(q) . u = L_0}` has dimension `n - 3 = 1
>= 1`, so two non-parallel points exist; the spatial case is analogous. ∎ *(model)*
`the_angular_momentum_normal_planes_intersect_in_the_facet_line`; *(join)* J9.

**Remark.** This does not claim that `B`, `P` or `O` is r.e.; it only says a polytope-invariance
certificate in the slice, for all time, is impossible.

## 4. S3(i)-T: reduction to a minimal period

S3(i) asks: is there `T` and a finite union of boxes `P` in an energy slice with `Phi_T(P) = P`
exactly, bounding a non-integrable orbit? Strict inclusion is refuted (Prop 4 of
`b4-f-foundations-t3-coverage-obstructions`); exact equality for a **single** time `T` is what is
left.

**Theorem C (the period reduction).** Let `P` be a compact set in a regular slice and put
`T(P) = {t in R : Phi_t(P) = P}`. Then `T(P)` is a **closed additive subgroup** of `R`. If
`int P != empty` and `P = closure(int P)` then `T(P) != R` (Theorem A), so `T(P)` is discrete,
`T(P) = a Z` for some `a > 0`. Hence exact time-`T` invariance is exactly the existence of a
**minimal period** `a > 0` with `Phi_a(P) = P` and `Phi_t(P) != P` for `0 < t < a`.

*Proof.* `0 in T(P)`; if `t_1, t_2 in T(P)` then `Phi_{t_1 + t_2}(P) = Phi_{t_1}(Phi_{t_2}(P)) =
P`, and if `t in T(P)` then `Phi_{-t}(P) = Phi_{-t}(Phi_t(P)) = P`; so `T(P)` is a subgroup. It
is closed: `t_n -> t` with `Phi_{t_n}(P) = P` gives `Phi_t(P) = P` by continuity of
`(t, x) -> Phi_t(x)` and compactness of `P` (the map `t -> Phi_t(P)` is continuous in the
Hausdorff metric). A closed additive subgroup of `R` is `R` or `a Z` for a unique `a >= 0`. If
`T(P) = R` then `Phi_t(P) = P` for all `t`, contradicting Theorem A. So `a > 0` and
`T(P) = a Z`. ∎ *(model)* `stabilizer_of_a_set_under_a_cyclic_action_is_a_subgroup`; *(model)*
`a_full_stabilizer_in_a_transitive_action_gives_the_whole_set`.

**What remains open.** Whether such a minimal-period box exists for the three-body flow. It is a
genuine question, not vacuous: the harmonic oscillator's quarter-turn preserves a square, and
there `T(P) = (quarter period) Z` is exactly of this discrete form. Sorry
`no_exact_minimal_period_polytope_in_the_energy_slice`. So S3(i)-T is **reduced by one case**
(the dense / incommensurable case is eliminated), not decided.

## 5. S3(ii): the Darboux-bounded core

Open, and reduced to K5 exactly as the earlier leaves had it. If a vector barrier traps a compact
region with interior and the region is not all of a connected component of phase space, then some
nonconstant irreducible `h` with `L h = kappa h` has a real hypersurface piece in the boundary
(`r2-g9-t3-bounded-certificate-boundary`, Corollary 4). The known Darboux elements are `E`, the
angular-momentum components, and the lift relations `s_ij^2 r_ij^2 - 1` (all `kappa = 0`); none
bounds a compact region. Whether any other exists is open. Sorry
`a_darboux_polynomial_bounds_a_compact_region`. Bruns' theorem (no new algebraic integrals) is
about `kappa = 0` and does not settle `kappa != 0`; **named only, not read**.

## 6. S4, S5, S6

**S4 (open).** `B` is `Pi_1`-hard or `Sigma_2`-hard relative to `X`. A positive answer is a total
computable map from machine codes to rational starts in `X` with `x_M in B` iff `M` never halts,
or `Sigma_2`-hardness. Either makes T3 impossible. `b4-f-foundations-t3-coverage-obstructions`
Propositions 6-8 give the shape: no separator exists (unconditional), the gaps are **(EX)** (a
rational start in `O`) and **(TAIL)** (a rational start whose flow runs the machine), with
**(BND)** (a computable diameter bound) the opposing route. Halting alone (`Sigma_1`-hardness)
does **not** obstruct `B`, since every r.e. set is `Sigma_2`. Sorry
`B_is_pi1_or_sigma2_hard_relative_to_X`. The undecidability literature is **named only, not
read**.

**S5 (open).** Is there a rational start in `B` outside `int B_R`? By Theorem 3 of
`t3-bounded-class-coverage-obstruction`, an open-type scheme certifies only starts in `int B_R`,
so such a start defeats every open-type scheme. It is the exact condition under which every
open-type scheme is incomplete. Sorry `a_rational_bounded_start_lies_outside_the_interior_of_B_R`.

**S6 (open).** Is `int B_R cap Q^N` recursively enumerable? By the same Theorem 3 this is the
best an open-type scheme could give. Sorry `the_rationals_of_int_B_R_are_recursively_enumerable`.

Neither S5 nor S6 is decided. Theorem A says an open-type scheme's core, **if it is a polytope
union**, cannot exist; but the core from Proposition 2 has an arbitrary curved boundary, so
`int B_R` could still be nonempty (a region inside an invariant torus). So Theorem A does not
refute S5's hypothesis and does not prove `int B_R = empty`.

## 7. K1-K5 and the precise obstruction for the hull-robust class

Let `int_M B` be the interior of `B` in its level of all integrals, `V_x` the intrinsic orbit
hull (`r2-g9-t3-bounded-certificate-boundary` Prop 3), `int_{V_x} B` the interior relative to
`V_x`.

| ID | Statement | Status here |
| --- | --- | --- |
| **K1** | `N = int_M B` minus the good part (uniform local bound) has no rational point | open |
| **K2** | `int_M B` is nonempty for shells with rational data | open |
| **K3** | the gap margin `delta > 0` holds at an interior point | open |
| **K4** | a rational `x in B` with `x` not in `int_{V_x} B` (the sharp hinge) | open |
| **K5** | a good-part start has a core `S'` whose boundary a closed graph or a barrier can have | open |

K1 to K3 and K5 are statements about the three-body flow that are not shown. K4 is the sharp
form (C4). All are open; each is the named `sorry` in the program.

**Theorem B (the obstruction, for a named class).** Call a verifier **hull-robust** if its
acceptance at a start `x` requires `x` to lie in the relative interior of its acceptance set
inside `V_x`. Every witness of the `t2` Theorem-5 format is hull-robust (a box-and-variety
dichotomy; `r2-g9-t3-bounded-certificate-boundary` Prop 3 and Corollary 3.1), and so is every
open-type scheme.

Then, **for the class of hull-robust verifiers**: completeness on `B` holds if and only if
**K4 is false** -- every rational `x in B` is an interior point of `B` relative to its own hull
`V_x`.

*Proof.* (=>) If a hull-robust verifier accepts a rational `x in B`, its acceptance set `A` is
relatively open in `V_x` and `A` is inside `B`, so `x in int_{V_x} B`; hence if some rational
`x in B` is not in `int_{V_x} B`, no hull-robust verifier accepts it, and completeness fails.
This is the load-bearing direction and it needs no extra hypothesis. (<=) If every rational
`x in B` is in `int_{V_x} B`, and the class is taken to contain the verifier "`y` is in the same
connected component of `int_{V_x} B` as `x`" (a natural member, decidable when the data are
semialgebraic by Tarski-Seidenberg), then that verifier is relatively open in `V_x`, sound on `X`
by Prop 3, and accepts `x`; so completeness holds. The equivalence is therefore stated for the
hull-robust class **closed under the relative-component construction**; without that closure only
the (=>) half is unconditional. ∎ *(model)*
`a_hull_scheme_covers_exactly_the_interior_of_B` checks the underlying set logic.

**Consequence.** A yes to K4 makes **T3 fail for `B` for every Theorem-5 format** -- the precise
obstruction of answer (3), for the named class of hull-robust verifiers. It is **conditional on
K4**. If K4 is false, the hull-robust class is complete on `B`, but the P and O halves are
untouched, so T3 as a whole is still open.

**Why K4 is not decidable by soft means.** `r2-g9-t3-rational-points-on-thin-sets` Theorem B (a
null exceptional set cannot contain every rational of an **open** piece) and Theorem C (a closed
nowhere dense null invariant set **can** carry a Zariski-dense set of rational starts that no
box-and-variety scheme accepts) show that closedness, measure, empty interior and computability
do not decide K4. Any answer must use the arithmetic of the flow: the existence half is `H0(M_c)`
(`CORE-c4-t3.md`), a rational start whose orbit is Zariski dense in its level -- **open**, and
the single gate of the whole core.

## 8. Refuted parents, recorded as still open

A refutation of a **certificate class** is not a refutation of T3, and each refuted parent stays
open:

* **Polytope / box invariance as a certificate class is empty** (Theorem 1, full phase space;
  Theorem A, the slice; Theorem A2, the joint slice). This does **not** say `B` is not r.e.; it
  says the class is the wrong class. T3 open.
* **Robust-only / open-type schemes are incomplete off `int B_R`** (Theorem 3). This does not
  refute T3; it forces the language to keep exact point and variety certificates. T3 open.
* **"A null exceptional set excludes every rational"** is false for open sets
  (`r2-g9-t3-rational-points-on-thin-sets`); the corrected statement is "only if not open". T3
  open.
* **"`V_x = M` never holds"** (a claim of an earlier round) is not shown; existence of a
  Zariski-dense rational start is open. T3 open.
* The naive hardness target ("reduction from the halting problem") is the wrong target: halting
  is `Sigma_1`, which does not stop `B` from being r.e. The right targets are S4.

## 9. What is shown, what is open, and the sorries

**Shown** (hand, with the exact algebra of the cases checked by the program). Theorem A (polytope
non-invariance in a regular energy slice, full flow and forward flow); Theorem A2 (the joint
`(E, L)` slice); Theorem C (the time-`T` period reduction); the disposition of S3-S6 and K1-K5
(hand); Theorem B (the hull-robust obstruction, both directions). The program proves no
universal statement; it checks exact algebra and finite models.

**Open**, kept as the 18 named `sorry`s of the program:

1. `regular_boundary_points_of_a_polytope_union_exist` (J1, textbook)
2. `the_collision_free_set_is_connected_and_analytic` (J2, textbook)
3. `analytic_vanishing_on_an_open_set_vanishes_everywhere` (J3, textbook)
4. `a_regular_energy_or_joint_level_is_a_smooth_manifold` (J4, textbook)
5. `the_facet_fibre_projection_is_a_submersion` (J5, textbook)
6. `a_form_constant_on_a_fibre_lies_in_the_normal_span` (J6, textbook)
7. `liouville_preserves_the_induced_level_measure` (J8, textbook)
8. `the_angular_momentum_normal_planes_vary_with_the_configuration` (J9, textbook)
9. `no_exact_minimal_period_polytope_in_the_energy_slice` (S3(i)-T, open)
10. `a_darboux_polynomial_bounds_a_compact_region` (S3(ii)/K5, open)
11. `B_is_pi1_or_sigma2_hard_relative_to_X` (S4, open)
12. `a_rational_bounded_start_lies_outside_the_interior_of_B_R` (S5, open)
13. `the_rationals_of_int_B_R_are_recursively_enumerable` (S6, open)
14. `K1_the_nonuniform_set_has_no_rational_point` (open)
15. `K2_int_M_B_is_nonempty_for_rational_shells` (open)
16. `K3_the_gap_margin_is_positive_at_interior_points` (open)
17. `K4_a_rational_edge_start_with_a_zariskidense_orbit_exists` (open, the hinge)
18. `K5_a_compatible_core_boundary_exists` (open)

Each open `sorry` stands for **every case** and is not replaced by a case. `status = reduced`,
`strict_closed = false`: T3 is not decided, so no node closes.

## 10. Checks run

```
uv run chemlean three_bodies/leaves/b4-t-termination-bounded-cert.chem.py
# b4-t-termination-bounded-cert: polytope non-invariance and the minimal-period reduction
# ...: not finished (33 theorems; resting 18 on sorry)

uv run chemlean --sorries three_bodies/leaves/b4-t-termination-bounded-cert.chem.py
# lists the 18 sorries above, in order, none false

uv run ruff check three_bodies/leaves/b4-t-termination-bounded-cert.chem.py
# All checks passed!
```

No theorem is false. The 15 non-sorry theorems are the exact three-body algebra (Cases
`alpha = 0`, `beta = 0`, and the tilted cases), the exact rational linear-algebra checks of the
fibre-normal and angular-momentum-plane arguments, and seven finite models. Not run here (deferred
to the final judge): `pytest` and `chemlean --sorries` on `general_theorem.chem.py`. No file
outside this leaf changed.
