# b4-m1-margin-positive-07-spatial-decision

Serves node M1 of [LEAF_B.md](../../LEAF_B.md) outside subtree H, through node D; group `m1-margin`,
inventory residual **m1-margin-r35** (the spatial integrability of the real 4D return map). Kind:
new-mathematics, reduced. Program:
[b4-m1-margin-positive-07-spatial-decision.chem.py](b4-m1-margin-positive-07-spatial-decision.chem.py)
(22 theorems, 9 resting on a named `sorry`, 2 on `assumptions`).

**Status: reduced.** The lemma asks to *decide* one of three outcomes for the real spatial 4D return
map. **No outcome is decided for any start**, rational or real. What is new and proved here is the
reduction package the decision needs, and an honest division of the decision into three named open
statements:

* **(A) The free SO(3) action and the reduction are proved** (up to the textbook Marsden-Weinstein
  theorem, `J-MW`): the momentum map is `SO(3)`-equivariant, `|J|` is a Casimir, the reduced space is
  8-dimensional, the launch section 6-dimensional, the slow space 4-dimensional. The bracket and the
  equivariance are mechanized; the counts are mechanized (sections 1, 2).
* **(B) The apse-turn and its twist.** The apse-turn `Dphi(K)` is computed exactly for the
  frozen-axis (hierarchical) leg, and its twist is proved strictly one-signed on the box (mechanized
  monotonicity identity). The **compact-phase** apse-turn `Delta_c(K)` is a definite integral of the
  real flow — well posed, but **not computed anywhere**; it is node S2 (`J-S2`, section 3).
* **(C) Non-separation.** Invariant 2-tori cannot separate the 4D slow space; so torus/KAM
  confinement is the wrong closure for the spatial case (section 4). This removes outcome (1) only in
  its torus form; an exact first integral (a 3D separating level set) is not excluded.
* **(D) The decision is not made.** It reduces to `Q-SI` (an exact second integral through the
  rational data), `Q-INV` (a finitely-given compact invariant set through the start), or `Q-DIF` (a
  real-map diffusion mechanism). No leaf decides any of the three (section 5).

Nothing here decides M1, in either direction, for any start. Nothing was committed; no other file was
edited. `strict_closed = false` (there are read-only joins and open reductions).

## Joins made by reading, and sources

Joins that no program checks (each is a named `sorry` in the program, or a hand step below):

| Join | Name in the program | Statement |
| --- | --- | --- |
| J-MW | `marsden_weinstein_reduction_spatial` | At a regular nonzero momentum the reduced space is a symplectic 8-manifold carrying the reduced form, symplectomorphic to the orbit-reduced space. Textbook; the count is mechanized, the theorem is quoted. |
| J-PC | `poincare_return_map_preserves_the_section_form` | The first return map between two transversal sections of one energy level preserves the restricted form. Textbook (Arnold ch. 8); three-line proof in section 2. |
| J-S2 | `the_actual_compact_phase_apse_turn_is_not_computed` | The compact-phase apse-turn `beta_n = Delta_c(K)` is unbounded in the repo; node S2. |
| J-LEG/J-NI | `the_frozen_axis_leg_integral_is_conserved_only_to_order_s_to_the_minus_five_halves` | Over one leg `j.N_eff` is kept only to `O(S^-5/2)` (equal masses); the near-integrable model `psi' = psi + Delta(K) + O(tau)` is a hypothesis. |
| J-GMPS | `the_gmps_real_starts_are_conditional_and_reach_no_rational_start` | Real unequal-pair oscillatory starts exist (GMPS, quoted); no rational start, equal-pair case conditional. |
| J-HW | cited (section 4) | A closed set of dimension at most `n-2` does not separate an `n`-manifold. Textbook (Hurewicz-Wallman / Engelking); the count is mechanized, the theorem quoted. |
| J-TRI | hand (section 5) | The `(limsup, liminf)` truth table and the mechanism-to-fate implications. |
| J-REV | hand (section 2) | The spatial reversing symmetry `rho = (Mq,-Mu,MY,-MY')`, `M` a plane reflection, is anti-symplectic and reverses time, so `rho F rho = F^{-1}`. Read from `r2-g2-m1-planar-slow-reduction` section 4 in its spatial form; used only to note that reversibility does not confine in 4D. |
| J-RET | hand (section 2) | The section `R = S` is transversal, and the return exists whenever the orbit re-crosses; the existence of a turn is node R (not claimed). |

Sources.

| Source | Status |
| --- | --- |
| [r2-g2-m1-spatial-obstruction.md](r2-g2-m1-spatial-obstruction.md) (all) | **read.** The 4D slow space, `H = J.N`, the two approximate integrals, model NI, the count. |
| [r2-g2-m1-planar-slow-reduction.md](r2-g2-m1-planar-slow-reduction.md) (all) | **read.** The SO(2) reduction, the section form, F1 (the 4D section), the excursion/return split. |
| [r2-g2-m1-twist-nondegeneracy.md](r2-g2-m1-twist-nondegeneracy.md) (sections 1, 2, 7, 9) | **read.** The spatial twist at fixed `h`, the planar swept-angle closed form `Dphi(ell)`, the monotonicity numerator. |
| [c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md](c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md) (Prop. 1, 2, N', section 9) | **read.** The non-separation by dimension and the remaining objects R1/R2/R3. |
| [b4-m1-margin-local-03-geometry-symmetry.md](b4-m1-margin-local-03-geometry-symmetry.md) (sections 2, 3) | **read.** The `SO(3)` bracket, the reduction count `J2`, the four 2-dimensional invariant families. |
| [b4-m1-margin-positive-01-compact-trichotomy.md](b4-m1-margin-positive-01-compact-trichotomy.md) (sections 1 to 6) | **read.** The H-free margin equivalence and the per-start bounded/oscillatory/escaping split. |
| [CORE-c2-m1.md](CORE-c2-m1.md), [CORE-c1-drift.md](CORE-c1-drift.md) | read. The verdicts on the cores this leaf touches ("no node closes"). |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [leaves/README.md](README.md), [ROUND2.md](ROUND2.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) | read. |
| Marsden-Weinstein, Meyer-Marsden-Hall, Arnold ch. 8 (Poincaré section, reduction) | recalled, **NOT read.** Used only as the named `J-MW`, `J-PC`. |
| Hurewicz-Wallman, Engelking, *Dimension Theory* | **quoted only**, by name; not read. The `J-HW` count is mechanized, the theorem is not. |
| GMPS (arXiv:2207.14351), Lidov-Kozai, Neishtadt, Herman, Melnikov | recalled, **NOT read.** Used only to locate the open items; nothing rests on them. |

No float is used in any claim. There is no numerical evidence for any statement.

## 0. The verdict, in detail

1. **The reduction is exact and free.** The three-body phase space in Jacobi variables is 12-dimensional.
   `SO(3)` acts by simultaneous rotation, freely off the collinear set; the momentum map `J = q x p +
   Y x P` is equivariant (a vector under `SO(3)`, a pseudo-vector under `O(3)`). Marsden-Weinstein gives
   the reduced space `M_c` (at `|J| = c`), of dimension `8`. Fixing `E` and cutting `R = S` gives the
   6-dimensional launch section; removing the fast pair `(L, l)` gives the **4-dimensional slow space**
   carrying the real 4D return map. The momentum orbits are the 2-spheres `|J| = c`, and their
   `SO(2)` stabiliser is what the count `12 - 3 - 1` uses.
2. **The apse-turn is computed only for the leg.** `K = |ell| = |J - G|` is the outer angular momentum
   and `psi` the apse angle. Over one frozen-axis leg the turn is `Dphi(ell) = 2 arccos W`,
   `W = (1 - b y)/sqrt(1 - d y)`; its twist `dDphi/dell` is strictly one-signed on the hierarchical box
   (mechanized). Across the **compact phase** the turn `Delta_c(K)` is a definite integral of the exact
   flow and is **not** computed; it is the open object S2.
3. **No KAM-type confinement in 4D.** A closed union of invariant 2-tori with zero-dimensional index
   set has dimension at most 2, and a set of dimension at most `n-2 = 2` cannot separate a 4-manifold.
   So "trap between invariant tori" — the only route that works in the planar 2D map — is unavailable
   in the spatial slow space. Outcome (1) survives only as a genuine exact first integral.
4. **The two natural integrals differ, and neither is exact.** The leg integral `H = J.N_eff` and the
   averaged integral `K = |ell|` are different functions: a quarter turn of the axis about `ell`
   changes `H` by order one while `K` is unchanged (mechanized model). `H` is kept only to
   `O(S^-5/2)` per leg; `K` is an integral only of the double-averaged model. So outcome (1) is not
   delivered by either.
5. **The decision.** Not made. Reduces to `Q-SI`, `Q-INV`, `Q-DIF` (section 5). Because the lemma
   asks to *decide*, and nothing is decided, the status is **reduced**, not refuted and not conditional.

## 1. The free SO(3) action and the reduction

**Coordinates.** Jacobi: `q = x_2 - x_1`, `Y = x_3 - (m_1 x_1 + m_2 x_2)/(m_1 + m_2)`, conjugate
momenta `p = m_red q'`, `P = mu_o Y'`, `m_red = m_1 m_2/(m_1+m_2)`, `mu_o = (m_1+m_2) m_3/M`, `M = m_1+m_2+m_3`.
The centre of mass is at rest, so the phase space is `T*(R^3_q x R^3_Y)`, dimension 12.

**Action and momentum map.** `SO(3)` acts by `(q, Y, p, P) -> (Rq, RY, Rp, RP)`. The momentum map is
`J = q x p + Y x P`, the total angular momentum. Equivariance `J(Rq, Rp) = R J(q,p)` is the vector
identity `(Rq) x (Rp) = R (q x p)` for `R in SO(3)`; under `R` with `det R = -1` the right side is
`-R(q x p)`, so `J` is a pseudo-vector and the reduction uses `SO(3)`, not `O(3)`. Both are checked
exactly on rational rotation and reflection matrices
(`angular_momentum_is_a_vector_under_SO3`, `angular_momentum_is_a_pseudovector_under_a_reflection`).
The action is free on the open dense set of non-collinear configurations; on the collinear set the
stabiliser is `SO(2)`.

**Bracket and Casimir.** On `g* = R^3`, with structure constants `eps(i,j,k) = (j-i)(k-i)(k-j)/2`,
the bracket is `{f,g} = sum eps(i,m,k) J_m df_i dg_k`. `eps` is a Lie bracket (antisymmetry and
Jacobi checked exhaustively, `the_structure_constants_are_a_lie_bracket`) and `J.J` is a Casimir
(`{J.J, J_m} = 0` for every `m`, checked componentwise, `j_squared_is_a_casimir_of_the_so3_bracket`).
So `|J| = c` is exactly invariant on the reduced space.

**Reduction count (mechanized).** The action is free off the collinear set, so at a regular value
`mu != 0` the momentum map is submersive: `rank dJ = dim SO(3) = 3`, and `J^{-1}(mu)` has dimension
`12 - 3 = 9`. The stabiliser `SO(2)` acts freely on it, giving `9 - 1 = 8`. Equivalently the
orbit-reduced space `J^{-1}(O_c)/SO(3)` (one constraint `|J| = c`, then quotient by `SO(3)`) has
dimension `12 - 1 - 3 = 8`. Both give
`dim M_c = dim P - dim SO(3) - dim SO(2) = 12 - 3 - 1 = 8`
(`the_free_action_count_gives_the_spatial_reduced_dimension_eight`). Fixing `E` gives `7`, the section
`R = S` gives `6`, and removing the fast pair `(L, l)` gives `4`
(`the_spatial_counts_are_8_6_and_4`). The planar count `8 -> 6 -> 4` is F1 of
`r2-g2-m1-planar-slow-reduction` (`the_planar_counts_match_the_planar_slow_reduction`). This matches
`r2-g2-m1-spatial-obstruction` section 2. The Marsden-Weinstein theorem itself is `J-MW`.

## 2. The launch section, the return map, and the symplectic joins

**Section and form.** `R = S` is a regular level of the smooth function `R`, transverse to the flow
off the tangency set `R' = 0`; near a crossing with `R' != 0` it is a smooth submanifold of the reduced
energy level, of dimension `8 - 1 - 1 = 6`. The restricted form `omega_c|_Sigma` is the pullback of the
reduced form. The **first return map** `F: Sigma -> Sigma` is exact symplectic and reversible:

* *Symplectic* (J-PC). On the energy level, `X_H` lies in the kernel of `omega`; the flow preserves
  `omega`, so a map transporting points along the flow between two transversal sections preserves the
  restriction (`poincare_return_map_preserves_the_section_form`; the three-line proof is
  `L_{X_H} omega = d(i_{X_H} omega) = -d d H = 0`). This is H-free.
* *Reversible* (from `r2-g2-m1-planar-slow-reduction` section 4, spatial form). The map `rho(q,u,Y,Y')
  = (Mq,-Mu,MY,-MY')`, `M = diag(1,-1,1)`, is anti-symplectic and reverses time; `rho F rho = F^{-1}`,
  and `F` is a product of two anti-symplectic involutions. Reversibility does not by itself confine in
  4D (it gives only a pairing of orbits).

**The 4D slow map.** The exact `F` is a 6-dimensional map; it is not reducible to 4 dimensions exactly,
because the fast pair `(L, l)` is eliminated only to finite order. The normal-form (Lie-series)
reduction of `r2-g2-m1-planar-slow-reduction` section 6, carried to the spatial variables `(G, g, H, h)`
of `r2-g2-m1-spatial-obstruction` section 2, gives a **4-dimensional** map, exact at each order and
within `O(S^{-3(N+1)/2})` of the true `F`. **All symplectic joins of the 4D map are through this
truncated normal form**: the reduced form is `dG ^ dg + dH ^ dh` and the truncated map preserves it.
The exact map does not.

**What the joins do and do not give.** They give: `|J|` and `E` are exact integrals; the reduced space
and the section are as counted; the truncated 4D map is symplectic and reversible. They do not give: an
invariant circle or torus in the slow space (none separates it, section 4), or a mesh with the true map
beyond `O(S^{-3(N+1)/2})`.

## 3. The apse-turn Delta(K) and its twist

**The slow angle and its conjugate action.** On the slow space let `K = |ell| = |J - G|`, the outer
angular momentum, and let `psi` be the apse angle of the outer orbit (the slow phase conjugate to `K`
in the truncated normal form). The near-integrable model NI of `r2-g2-m1-spatial-obstruction` section 5
is
> `psi' = psi + Delta(K) + O(tau)`, `(G, g, K)` kicked by `tau F(psi, G, g, K)`, `tau = c_* S^{-3/2}`.

`Delta(K)` is the apse-turn per trip. The model is J-NI: a hypothesis about the real map, not a theorem.

**Frozen-axis leg (computed).** Over one outer Kepler leg with semi-major axis `a`, gravity `M0` and
outer angular momentum `ell`, put `b = 1/(M0 S)`, `d = -2 eps_o/M0^2`, `y = ell^2`,
`W = (1 - b y)/sqrt(1 - d y)`. The apse-turn is the swept angle
> `Dphi(ell) = 2 arccos W`,

exact (`r2-g2-m1-twist-nondegeneracy` section 7, re-derived). With `c0 = 2 eps_o S + 2 M0`, clearing
the denominators gives
> `M0^3 S^2 d(W^2)/dy = -(M0 S c0 - y (2 M0 - c0))`

(`swept_angle_monotonicity_numerator`, mechanized). On the hierarchical box `0 < c0 < M0`,
`ell^2 < S c0 / 2`, the right side is negative, so `Dphi` is strictly increasing in `ell`; with
`ell = (J - G)/mu_o` the **twist** `dDphi/dG = (1/mu_o) dDphi/dell` is strictly one-signed and nonzero
(`the_frozen_axis_twist_is_strictly_one_signed_in_the_hierarchical_box`, mechanized). This is the ONLY
place the twist is actually computed, and it is computed for the hierarchical leg, not the compact
phase.

**Compact phase (not computed).** Across the compact phase (inward crossing to next launch) the real
third body passes close to the pair, `H` is not a small perturbation, and the outer "apse" is a
scattering angle of the exact three-body flow:
> `Delta_c(K) = integral over the compact segment of (the slow phase rate conjugate to K) dt`.

This is well posed — it is a definite integral of the exact flow — but **no leaf computes or bounds
it**, and it is node S2 (`the_actual_compact_phase_apse_turn_is_not_computed`). The task's "compute the
actual apse-turn `Delta(K)`" is therefore achieved exactly for the frozen-axis leg and **reduced** for
the compact phase. Whether `Delta_c` is `0 mod pi` (then `H` is the invariant) or an irrational
multiple of `pi` (then `K` is the invariant) is exactly the choice between the two regimes of
section 4 — and it is open.

**Leg conservation.** Over a leg the frozen-axis integral `H = j.N_eff` is kept only to `O(S^-5/2)`
(equal masses), read from `r2-g2-m1-leg-is-secular-flow` where it is conditional; this is `J-LEG`.

## 4. The two approximate integrals differ, and neither is exact

Per leg the tide is axisymmetric about `N`, so `H = J.N` (= `j.N` at the crossing, since the outer spin
is perpendicular to `Y`) is the leg integral. After averaging over the apse angle the tide is
axisymmetric about `ell`, and `K = |ell| = |J - G|` is the integral of the double-averaged model. They
are different functions of the same state:

**Model (mechanized).** With the tide off, `J = (0,0,Jz)`, the outer spin along `u = (0,3/5,4/5)`, and
the axis `N_0 = (1,0,0)`: rotating `N_0` a quarter turn about `ell` (Rodrigues at `90` degrees,
`N' = u x N + u (u.N)`) gives `N_1 = (0,4/5,-3/5)`. Then `J.N_0 = 0` while `J.N_1 = -(3/5) Jz`, of
order one, while `J.ell` and `|ell|` are unchanged (`ell` is the rotation axis). Checked exactly
(`a_quarter_turn_of_the_axis_changes_the_frozen_axis_integral_by_order_one`). This is
`r2-g2-m1-spatial-obstruction` section 4, re-derived.

So outcome (1) — an exact second integral — is not delivered by either natural candidate: `H` is only
approximately conserved per leg, `K` only after a double average whose remainder is not controlled, and
the two agree only in the degenerate regimes `Delta_c = 0 mod pi`.

## 5. Non-separation, the three outcomes, and the reduced decision

**Non-separation (mechanized count).** A closed set of dimension at most `n - 2` does not separate a
connected open `n`-manifold (J-HW). For `k` degrees of freedom the reduced section has dimension
`n = 2k - 2` and a Lagrangian torus section dimension `k - 1`, so separation by tori happens exactly
for `k - 1 >= n - 1 = 2k - 3`, i.e. `k <= 2`
(`separation_by_dimension_happens_exactly_for_k_at_most_two`, checked for `k = 1..12`). The 4D slow
space has `k = 3`; a closed union of invariant 2-tori with a zero-dimensional index set has dimension
at most 2 (`c1-c3` Prop. 1), and `2 < 3`, so such a union separates nothing
(`invariant_two_tori_do_not_separate_the_four_dimensional_launch_section`). **Consequence:** the
planar trapping route (invariant circles between which orbits are confined) has no spatial analogue.
Outcome (1) survives only as a genuine exact first integral, i.e. a 3-dimensional separating level set.

**The dichotomy (hand).** With `ls = limsup_t R(t)`, `li = liminf_t R(t)` in the extended reals and
`li <= ls`, the cases "`ls` finite" and "`ls` infinite" are exhaustive and exclusive; the table over
`(ls finite?, li finite?)` cut by `li <= ls` has exactly three rows
(`the_forward_orbit_split_is_exclusive_and_exhaustive`).

**The three outcomes (hand, J-TRI).**

* **(1) Exact separating integral.** An exact second integral of the 4D map, with a regular compact
  connected level set through `x_0`, confines `x_0`: `sup_t R(t) < infinity`
  (`outcome_one_implies_bounded_motion`). By `b4-m1-margin-positive-01` (the H-free direction) this
  gives a common turn margin `u_* = c B_min/D`, `c = 275/686`.
* **(2) Exact compact invariant set through the start.** An exact periodic orbit, or an invariant torus
  with exact frequencies, through `x_0`, of dimension at most 2, confines `x_0`: `sup_t R(t) < infinity`
  (`outcome_two_implies_bounded_motion`). Same margin.
* **(3) Diffusion / unbounded orbit.** `sup_t R(t) = infinity`; exclusive of (1) and (2)
  (`outcome_three_is_the_only_unbounded_one`).

**The reduced decision.** The lemma asks to decide **which** of (1), (2), (3) holds for a real rational
start of the 4D map. It is not decided. The decision reduces to exactly three open statements
(`the_decision_is_reduced_to_three_named_open_statements`):

* **Q-SI.** An exact second integral of the 4D map (or a compact separating level set), through the
  rational data of `x_0`, verified by a finite exact test. Not available: `r2-g2-m1-spatial-obstruction`
  finds none, and Bruns/Poincaré (quoted, not read) rule out analytic/algebraic integrals only for the
  full flow, not for this reduced, approximate map.
* **Q-INV.** A finitely-given compact invariant set `J` through `x_0` (a periodic orbit of the 4D map
  with exact data, or an invariant torus with exact frequencies), verified by a finite test. Not
  available: it is exactly node A / R2 of `c1-c3`, and no rational start on such a set is known.
* **Q-DIF.** A diffusion mechanism for the REAL map (an exact unbounded orbit, or a Nekhoroshev/KAM
  statement about the real system, not the model J-NI). Not available: the only real-start evidence is
  GMPS (`J-GMPS`), unequal-pair and conditional, and reaches no rational start.

The **signed H interface** (the polar band) is not touched: the polar isosceles reduction appears only
as the signed subcase excluded here, and is left to the H fleet.

## 6. What is proved and what is not

**Proved (mechanized, exact):** the `so(3)` structure constants are a Lie bracket; `J.J` is a Casimir;
the angular momentum is a vector under `SO(3)` and a pseudo-vector under `O(3)`; the reduction counts
`12 -> 8 -> 6 -> 4` (spatial) and `8 -> 6 -> 4` (planar); the swept-angle monotonicity identity and its
regime, so the frozen-axis twist is one-signed on the hierarchical box; the non-separation count; the
quarter-turn model separating `H` from `K`; the bounded/unbounded table.

**Named `sorry` (9, all quoted or hand):** `J-MW` (Marsden-Weinstein), `J-PC` (Poincaré form), `J-S2`
(the compact-phase apse-turn), `J-LEG`/`J-NI` (the leg integral and the model), the three
outcome-implication steps (1)/(2)/(3) (elementary), the reduced-decision statement, and `J-GMPS`.

**Not decided:** M1 for any start; the three outcomes for any start; whether the frozen-axis twist sign
survives to the true map; whether `Delta_c` is `0 mod pi` or irrational. `strict_closed = false`:
`J-MW`, `J-PC`, `J-HW` are read-only joins, and `Q-SI/Q-INV/Q-DIF` are open reductions.

## 7. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m1-margin-positive-07-spatial-decision.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-positive-07-spatial-decision.chem.py
```

Exact result. The first prints the `@main` line and
`not finished (22 theorems; resting 9 on sorry, 2 on assumptions)`. No theorem is false. The second
lists exactly the nine named sorries: `marsden_weinstein_reduction_spatial`,
`poincare_return_map_preserves_the_section_form`, `the_actual_compact_phase_apse_turn_is_not_computed`,
`the_frozen_axis_leg_integral_is_conserved_only_to_order_s_to_the_minus_five_halves`,
`outcome_one_implies_bounded_motion`, `outcome_two_implies_bounded_motion`,
`outcome_three_is_the_only_unbounded_one`, `the_decision_is_reduced_to_three_named_open_statements`,
`the_gmps_real_starts_are_conditional_and_reach_no_rational_start`. The `2 on assumptions` are the two
`given` blocks (the twist regime; the quarter-turn model). No float is used in any claim. Full checks
(`ruff`, `pytest`, `--sorries` on `general_theorem.chem.py`) are the final judge's; no file there
changed. No other file was edited; nothing was committed.
