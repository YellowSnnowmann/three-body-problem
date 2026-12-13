# b4-o-oscillatory-c6-bfm-transversality: the radial square-root identity (manifold regularity), the two deep-source transversality cores, and the corrected semiconjugacy

Group `o-oscillatory` (node O, rows O1, O2, O3 of [LEAF_B.md](../../LEAF_B.md)). Inventory
residuals covered: **o-oscillatory-r41** (parabolic manifolds: BFM_FIT, PI_C1, CK, GL),
**o-oscillatory-r42** (E-sym and N), **o-oscillatory-r43** (the corrected semiconjugacy).
Kind: source discharge plus new algebra. Program:
[b4-o-oscillatory-c6-bfm-transversality.chem.py](b4-o-oscillatory-c6-bfm-transversality.chem.py).

**Status: reduced.** No O row closes. But this revision does **not** repeat the predecessor's
reduction: it proves a new exact theorem that **linearises the manifold recursion** and thereby
**decides the CK boundary question that the predecessor left open** (the radial fibre's formal
series converges). Three as-posed statements are refused (the one-sided conjugacy is proved
exactly; the direct BFM citation and the literal Melnikov integral are structural, held as named
`sorry`s); the genuinely open cores are the
transversality existence (E-sym, N), the base-side regularity, GL, and the semiconjugacy.

This leaf **supersedes** the earlier revision of this leaf on the CK /
BFM boundary (whose sorry `the_boundary_formal_series_convergence_is_open` it resolves), and
keeps its refutations and exact algebra. It also supersedes
[b4-o-oscillatory-real-parabolic-manifolds](b4-o-oscillatory-real-parabolic-manifolds.md) (r41),
[b4-o-oscillatory-cycle-symmetric-edge](b4-o-oscillatory-cycle-symmetric-edge.md) (r42) and
[b4-o-oscillatory-real-shift](b4-o-oscillatory-real-shift.md) (r43) on their three clusters.

## 0. The setting and the three residuals

Fix [r2-g8-o-parabolic-manifolds-3body](r2-g8-o-parabolic-manifolds-3body.md) section 2: planar
three bodies, positive masses, `G = 1`, centre of mass removed, `E < 0`, `L` fixed, a fixed
Jacobi decomposition (pair `ij` inside, body `k` outside), McGehee variables `x = R^(-1/2)`,
`y = R^(1/2) R'`, slow data `(s, A, h, e)`, inner phase `theta`. Then `N = {x = 0, y = sqrt(2K)}`,
`K = G m3 (m1+m2)`, and the outer radial field is

    x' = -x^4 y / 2,   y' = x^3 ( y^2/2 - K + W(x) ),   W(x) = h^2 x^2 + c x^4 + ...     (*)

`W` collects the slow (quadrupole) contributions, phase-averaged (p2 section 5.2); it is analytic
in `x` on `x >= 0` (J-A of r2-g8-o) and `W = O(x^2)`.

* **r41.** BFM_FIT, PI_C1, CK, GL (r2-g8-o section 6). *New: the radial square-root identity,
  section 2.*
* **r42.** E-sym, N, and the Melnikov statement (r2-g8-o-transversality sections 5-7), section 4.
* **r43.** The corrected semiconjugacy (r2-g8-o-autonomous-shift section 5), section 5.

## 1. Sources, read status, joins made only by reading

"Read" means the passage was opened and read on this branch. Nothing rests on a source marked
unread except through a named `sorry`.

| Source | Status |
| --- | --- |
| [r2-g8-o-parabolic-manifolds-3body](r2-g8-o-parabolic-manifolds-3body.md) | **read** in full. The four obligations, corrected Theorem M, J-A. |
| [r2-g8-o-transversality-m3pos](r2-g8-o-transversality-m3pos.md) | **read** in full. Theorems A, B, E-sym, N. |
| [r2-g8-o-autonomous-shift](r2-g8-o-autonomous-shift.md) | **read** in full. Corrected symbol, duration law, Theorem R. |
| [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) | **read.** Theorems A, B, C1, Sublemma V, Propositions D and E. |
| [r1-parabolic-asymptotics](r1-parabolic-asymptotics.md) | **read**, sections 3, 4, 6. |
| [notes/16-b-radial-graph](../notes/16-b-radial-graph.md) (H16) | **read**, sections 1-6, 9. Clause (a)'s uniformity over all later crossings is flagged open in its own section 6. |
| [notes/41-b-matched-limits](../notes/41-b-matched-limits.md), [notes/143-b-infinite-matches](../notes/143-b-infinite-matches.md) | **read**, sections 1-6. Hand proofs not re-checked. |
| Baldoma-Fontich-Martin I (arXiv 1603.02533); Fenichel (1971); Hirsch-Pugh-Shub (1977); McGehee (1973); Alekseev; Moser (1973); Cauchy's analytic ODE theorem | **NOT read here.** Enter only through named `sorry`s. |

Joins no program checks (each a named `sorry` or listed below):

* **J-A.** The field is analytic in `x` on `x >= 0` (Legendre expansion in `1/R = x^2`), and `W`
  is the phase-averaged slow potential (p2 5.2). From r2-g8-o.
* **J-saddle.** Near `(0, y*)` in the gauge `dt/ds = x^(-3)` (equivalently `ds = x^3 dt`) the
  normal block is a hyperbolic saddle (rates `-lam, +mu`, `mu = 2 lam`), so the stable manifold
  is a curve `y = g(x)` tangent to the `x`-axis. Section 2 verifies the rates; the graph
  structure is J-saddle.
* **J-H16, J-BFM, J-NH, J-143, J-rev, J-betaR, J-kernel, J-sect, J-dur.** As in the predecessor
  leaf (note 16 clauses; p2 Theorems A/B/C1; Fenichel/HPS; note 143; the reversibility and phase
  data; the duration law).

## 2. r41: the radial square-root identity (the new theorem)

### 2.1 The identity

The invariant-graph condition for a curve `y = g(x)` on `(*)` is `g'(x)·x' = y'`, i.e.

    -x g g' / 2 = g^2/2 - K + W,      equivalently     x g g' + g^2 - 2 K + 2 W = 0.      (G)

Put `v = g^2`. Since `x g g' = (1/2) x v'`, equation (G) becomes `x v' + 2 v = 4 (K - W)`, i.e.

    ( x^2 v )' = 4 x ( K - W(x) ),      v = g(x)^2.                                     (Q)

This is **linear in `v`** and is the exact rearrangement of (G) — no approximation. Integrating
from `0` (where `x^2 v -> 0`, since `v -> 2K`):

    g(x)^2 = 2 K - 4 INT_0^1 s W(s x) ds = 2 K - 2 SUM_{m>=1} w_m x^(2m)/(m+1),           (S)

for `W(x) = SUM_m w_m x^(2m)`. The program proves the equivalence of (G) and (Q) as polynomials
(`the_graph_equation_is_the_quadrature_identity`) and the closed form (S)
(`the_recursion_solution_is_the_square_root_of_the_quadrature`) for five `(mu, W)` cases, one
with four `W`-terms, to order `x^24`, in exact fractions.

### 2.2 Why this is the right statement

The predecessor leaf solved (G) order by order as a *nonlinear* recursion (`graph_P`), found
`a1 = a3 = 0`, `a2 = -h^2/(2 mu)`, and left the convergence of that series **open**. Identity (S)
says that recursion is **the Taylor series of the square root of an explicit quadrature of `W`**:
it is geometric, not factorial. The consequences are:

* **Not factorial.** For the leading model `W = h^2 x^2` the even-coefficient ratio is exactly
  `a_{2m+2}/a_{2m} = (h^2/(2K)) (m - 1/2)/(m + 1) < h^2/(2K) < infinity` for every `m`
  (`the_series_ratio_is_bounded_so_it_is_geometric_not_factorial`). A Gevrey-1 series has ratio
  `-> infinity`; this is bounded. So the "quadratic recursion => factorial divergence" heuristic
  is false, not merely inapplicable.
* **Closed form and radius.** For `W = h^2 x^2`, `g = mu (1 - (h^2/(2K)) x^2)^(1/2)`, so
  `a_{2m} = mu binom(1/2, m) (-h^2/(2K))^m` exactly
  (`the_radius_of_convergence_is_the_distance_to_the_nearest_zero`). Its radius of convergence is
  `mu/|h|`, which is **the distance from `0` to the nearest zero of the radicand** `2K - h^2 x^2`
  — the outer body's radial turning point, `y = 0`. In general the radius is the distance from
  `0` to the nearest complex zero of `2K - 4 INT_0^1 s W(sx) ds`, positive because the radicand is
  `2K > 0` at `x = 0`.
* **CK boundary, radial direction.** `g` is the square root of an analytic function that is
  `2K > 0` at `x = 0`, so the radial fibre is **analytic at the boundary** `x = 0`
  (`the_ck_boundary_series_converges`). This settles the predecessor's open sorry
  `the_boundary_formal_series_convergence_is_open`: the radial series converges. The source's
  remark "not analytic at `N` in general" (r2-g8-o section 5) is itself a hedge ("that is the
  standard picture and is not asserted for this problem"); the radial direction is now decided
  in the analytic direction, while the base directions are **not** decided here (section 2.3),
  so analyticity of the full manifold at `N` is not claimed. The one-dimensional flat model
  `x' = -x^2, y' = y` is beside the point (`the_flat_model_does_not_apply_to_this_graph`).

### 2.3 The one remaining CK step (named sorry)

Identity (S) is exact for each fixed `W`. In the real problem `W = W(x, u(x))` where `u(x)` is the
slaved base data, solving `du/dx = -2 f_u(x, y, u)/(x^4 y)` with `f_u = O(x^6)` (the source's
`(s,A,h)' = O(x^6)`, `e' = O(x^4)`). The right side is `O(x^2)/y`, analytic near `x = 0`,
`y = y* = sqrt(2K) != 0`, so by Cauchy's analytic-ODE theorem `u(x)` is analytic in `x`, hence `W`
and, by (S), the fibre. This coordination is the named sorry
`the_slow_graph_transform_is_analytic` (the function-space fixed point is not written out). It is
**strictly smaller** than the predecessor's open item: the radial obstruction is gone, and what
remains is a regular-ODE regularity statement, not a divergent formal series. So:

* CK radial fibre: **proved** (section 2.1-2.2).
* CK base dependence: **proved-conditional** on J-A + Cauchy (sorry above).

## 3. r41: BFM_FIT, PI_C1, GL, dimensions, the normal block

**Dimensions** (`the_section_and_the_manifold_have_the_stated_dimensions`): level `8-2-1 = 5`,
section `4`, `N = 3`, `W^s_loc = 4`, extras `2` in the section, in `N` and in `W^s` — the o3
count.

**The "parabolic" character is a t-time artifact** (`the_t_time_field_is_flat_at_the_boundary`,
`the_s_time_normal_block_is_a_saddle_with_rate_ratio_two`). In t-time both normal components and
every first partial vanish at `x = 0`. In the gauge `dt/ds = x^(-3)` (equivalently `ds = x^3 dt`)
the normal block linearises to `diag(-lam, +mu)`, `lam = y*/2`, `mu = y*`, so `mu = 2 lam`
exactly: a genuine saddle with rates bounded away from `0` at the boundary.

**BFM_FIT, corrected** (`bfm_fit_is_normally_hyperbolic_not_parabolic`). Because the s-time
normal block is hyperbolic and the phase is quotiented (p2 5.2), the object near `N` is a
**normally hyperbolic invariant manifold**; its stable manifold is delivered by that theory
(Fenichel 1971; Hirsch-Pugh-Shub 1977), **not** by a parabolic (Baldoma-Fontich-Martin) theorem.
A direct parabolic citation is refused on three counts
(`a_direct_baldoma_fontich_martin_citation_is_refuted`): `N` is a 3-manifold of periodic orbits
with a *state-dependent* frequency `nu(eps)`, not one parabolic periodic orbit with an external
period; and the normal block is hyperbolic, not parabolic. This discharges BFM_FIT in the
direction of "the tool was wrong"; the boundary regularity now rests on the normally-hyperbolic
theorem plus the named sorry of section 2.3, both strictly standard.

**PI_C1** (`pi_c1_from_h16_and_averaging`, sorry). `C^0` of `Pi` is r1(b) and p2 Theorem B. For
`C^1`, the naive first variation of `s_inf` has integrand `R^(-3) d theta ~ t^(-1)`, exponent
`-1`, not `< -1`: divergent. One averaging step (p2 5.2) pushes the phase to `R^(-4)`, integrand
`t^(-5/3)`, exponent `-5/3 < -1`: convergent
(`the_phase_integral_diverges_without_averaging_and_converges_with_it` checks both exponents
exactly). Conditional on H16 and p2 Sublemma V. Unchanged from the predecessor.

**GL** (`the_global_stable_set_equals_the_saturation`, sorry). By p2 Proposition E the global
stable set meets the section exactly in `U = union_{k>=0} P^(-k)({Delta = 0})`, never in
`{Delta > 0}`. So `GL <=> every P^(-k)({Delta = 0}), k >= 1, is empty`. Reduced; no route from an
exact rational start is known. Unchanged.

## 4. r42: the symmetric transversality core

**The Melnikov text is refuted as posed** (`melnikov_at_fixed_positive_masses_is_ill_posed`,
sorry). A Melnikov integral needs a small parameter and an unperturbed homoclinic loop; at fixed
`m1, m2, m3 > 0` there is neither. The honest object is the exact function `M = beta_out o P` on
`Z_in = {beta_in = 0}`.

**Parity identity** (`symmetry_forces_the_match_and_gives_the_parity_identity`). At a symmetric
passage `P(x) = R x`, J-betaR gives `M = beta_out o P = beta_in = 0` on the nose. With
`K = J' D`, `K^2 = I` and `K` anti-symplectic
(`the_reversing_linearisation_K_is_antisymplectic_and_squares_to_one`); its `+1` and `-1`
eigenspaces are Lagrangian and `Omega`-paired nondegenerately
(`the_two_eigenplanes_of_K_are_lagrangian_and_complementary`). With `a = a+ + a-`,
`a± = (a ± Ka)/2`, and `Omega(a, .) = c d beta_in` (J-kernel),

    d_psi M = d beta_out(D a) = Omega(a, K a)/c = -2 Omega(a+, a-)/c.

**The failure set, corrected.** `d_psi M` vanishes on the **codimension-one cone**
`{Omega(a+, a-) = 0}`
(`the_phase_derivative_vanishes_on_the_codim_one_cone_not_the_eigenplanes`). That cone strictly
contains the geometric-failure set `E+ ∪ E-` (where `a` is an eigenvector of `K`, so one of `a±`
is zero), which is codimension two. Nondegeneracy of `Omega` on `E+ x E-` means it has no
radical, not that it is definite, so there are `a` with `a+ != 0`, `a- != 0` and
`Omega(a+, a-) = 0` (the explicit vector `e1 + e4`). This matches the source
(`r2-g8-o-transversality-m3pos` section 4(e): the geometric-failure set is codimension two, the
strong-test failure set codimension one). So the failure set is a codimension-one cone, not
removed by symmetry (`symmetry_alone_does_not_force_a_nonzero_derivative`).

**E-sym** (`a_symmetric_safe_passage_exists`, sorry) is a global shooting statement at fixed
positive masses, neither proved nor refuted; the dimension count (4 unknowns vs 3 equations) says
nothing. **N** (`the_phase_derivative_is_nonzero_at_the_passage`, sorry) is a finite interval
computation once a witness exists. Both unchanged; no new route found.

## 5. r43: the corrected semiconjugacy

**A one-sided conjugacy is impossible** (`the_one_sided_shift_is_not_injective`): `(0,1,2,3)` and
`(9,1,2,3)` differ and share an image; a return map of a flow on a section is injective. The
correct target is a semiconjugacy (or a two-sided shift).

**The symbol is not `round(D/T_b)`** (`the_binary_period_drift_is_positive_and_sublinear`): with
`x = |h|/|E|`, `(1-x)^3(1+3x) <= 1`, i.e. `(1-x)^(-3) >= 1+3x`, so
`D/T_b(E) - D/T_b(E_b) >= (3/2) x w`, unbounded but `o(w)`. The exact identity
`1 - (1-x)^3(1+3x) = x^2(3x^2 - 8x + 6)` and positivity of the quadratic (discriminant
`64 - 72 < 0`) are the proof. The peak law `(2a)^3 = 8 a_b^3 (M/mu) w^2` is exact and the
constant `c = 2 a_b (M/mu)^(1/3)` is rational, independent of the passage
(`the_kepler_peak_law_is_rational_and_independent_of_the_passage`). Moser's floor form
`2m <= g < 2m+2 => floor(g/2) = m` with a window `2h + delta < 2` is checked
(`moser_floor_form_and_window`).

**Note 143 gives one orbit, not a shift** (`the_matched_limit_gives_one_orbit_not_a_shift`,
sorry): the windings are chosen recursively huge, so the itinerary is not prescribed. **Theorem R**
(`the_return_map_is_semiconjugate_to_the_one_sided_shift`, sorry) remains conditional on J-loop
(= E-sym), J-N, J-dur, J-cov, and J-hyp for uniqueness. Unchanged; no new route found.

## 6. What this changes, and what still blocks

| Cluster | Proved (exact algebra) | Proved-conditional | Refuted (as posed) | Open (`sorry`) |
| --- | --- | --- | --- | --- |
| r41 | the **square-root identity** (G)=(Q) and (S); series geometric not factorial; radius = nearest zero; CK radial fibre analytic; dimensions; t-time flatness; s-time saddle ratio 2; PI_C1 exponents; flat model | CK base dependence (J-A + Cauchy); PI_C1 (H16 + Sublemma V); BFM_FIT boundary (normally-hyperbolic theorem) | direct BFM citation (structural, sorry); "not analytic at N in general" (radial direction only) | slow graph transform; GL |
| r42 | parity identity; `d_psi M = 0` on the codim-one cone `{Omega(a+,a-)=0} ⊇ E+ u E-`; not a sign proof | Theorems A, B (J-sect, J-kernel, J-rev, J-betaR) | — | Melnikov as posed (structural, sorry); E-sym; N |
| r43 | one-sided shift non-injective; drift; peak law; floor form | — | one-sided conjugacy | Theorem R; J-dur; J-cov; J-hyp; matched-limit = existence only |

The change from the predecessor: **CK's radial boundary question is answered** (the series
converges; the manifold is analytic at the boundary in the radial direction), and **BFM_FIT's tool
is corrected** from parabolic to normally hyperbolic. What blocks r41 now is the base-side
regularity (a regular-ODE step) and GL; what blocks r42/r43 is unchanged (E-sym = N, and Theorem
R's five joins).

**A fence on certificates (hand).** `O1`/`O2` assert "for every bound there is a return beyond
it": a `Pi-2` statement. A finite positive certificate is a `Sigma-1` statement (finitely many
returns exhibited), so it can never prove `O1`; `O1` needs a for-all argument about the flow.
This is why the leaves of node O are existence arguments (note 143) or conditional shifts, not
finite runs. Stated as a hand remark; no program checks it.

## 7. Interface to H (left to the H fleet)

* **Uniformity in `S`.** H16 clause (a)'s uniform compact family over all later crossings (note 16
  section 6) is the only H-adjacent input to BFM_FIT/PI_C1. It is the H fleet's to close; here it
  is a flagged join.
* **Base hyperbolicity (J-hyp).** A hyperbolic base with uniform cones is a band / invariant-circle
  statement for `S o Theta` — node H's H4. Needed only for a two-sided conjugacy, not for Theorem
  R's existence form.
* No other H object is used; nothing here depends on H.

## 8. Program result

```sh
uv run chemlean      three_bodies/leaves/b4-o-oscillatory-c6-bfm-transversality.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-c6-bfm-transversality.chem.py
uv run ruff check    three_bodies/leaves/b4-o-oscillatory-c6-bfm-transversality.chem.py
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-c6-bfm-transversality.chem.py
```

Recorded exactly:

* `chemlean`: prints the `# Prints:` line then `not finished (31 theorems; resting 10 on sorry)`.
  No false theorem.
* `--sorries`: lists exactly 10: `the_slow_graph_transform_is_analytic`,
  `bfm_fit_is_normally_hyperbolic_not_parabolic`, `a_direct_baldoma_fontich_martin_citation_is_refuted`,
  `melnikov_at_fixed_positive_masses_is_ill_posed`,
  `the_matched_limit_gives_one_orbit_not_a_shift`, `pi_c1_from_h16_and_averaging`,
  `the_global_stable_set_equals_the_saturation`, `a_symmetric_safe_passage_exists`,
  `the_phase_derivative_is_nonzero_at_the_passage`,
  `the_return_map_is_semiconjugate_to_the_one_sided_shift` (`grep -c 'to show:' = 10`).
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.

No float is used for any theorem; every constant is exact rational. The matrices and phase vectors
are made up: they test the algebra and the refusals and say nothing about the real flow.

**Verdict.** `status = reduced`, `strict_closed = false`. No O row closes. The new content is the
radial square-root identity, which linearises the manifold recursion and decides the CK boundary
(radial fibre analytic; series converges with radius = distance to the nearest zero of the
radicand). The genuine open cores remain: the base-side regularity, GL, E-sym, N, and Theorem R
with its joins, each a named `sorry`.
