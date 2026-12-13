# b4-p-parabolic-b9-monotonicity-and-algebraic-exhaustion

Group p-parabolic (node P, node P2, core c3-p2, strategy S2). Kind: synthesis of two S2 tools,
re-derived and sharpened, with three new pieces. Residuals covered: `p-parabolic-r64` (s2-l3
parameter monotonicity, sign corrected, and the exact rate question), `p-parabolic-r69` (s2-l5
fibre saturation), `p-parabolic-r70` (GMPS channel region, quoted sorries J13/J14/J16, HC),
`p-parabolic-r71` (the joins J1, J4/J5, L5' Thm 1, r2-g5 Thm 2, J10, IVW, NI-axial, the Lambda
lemma). Files: this note and
[`b4-p-parabolic-b9-monotonicity-and-algebraic-exhaustion.chem.py`](b4-p-parabolic-b9-monotonicity-and-algebraic-exhaustion.chem.py).

**Status: proved-conditional, with the rate question reduced and three results sharpened.** Both S2
tools are proved here conditional on named inputs, and the algebra is re-checked in exact
fractions. New against the first pass: (i) the rate is *equivalent* to a one-sided bound on the
eps-derivative of the tidal response, a strictly weaker condition than `C1-eps`, so the earlier
`C1-eps` sorry is stronger than needed (rate ladder, section 2); (ii) the decoupled refutation is
made exact — the polynomial zero set `{g = 0}` is *exactly* the parabolic set, with no spurious
real branch (section 4); (iii) NI-axial is reduced to the restricted Sitnikov problem, where the
axial slice *does* carry a parabolic start, so it is a genuine gap and not closable by the planar
slice mechanism (section 5). It is **not** `proved`: the inputs still include named sorries
(`TIDAL-ID`, `RATE-Theta`, `C1-eps`, J9 and J11 to J16, the review of notes 15 and 16) and read-only
joins, and IVW is reduced to `HC`. `strict_closed` is **false**.

## Joins by reading, and sources

| Source | Status |
| --- | --- |
| [c3-p2-s2-l3](c3-p2-s2-l3-parameter-monotonicity-of-vstar.md) and its program | **read** in full. Source for Part I. |
| [c3-p2-s2-l5](c3-p2-s2-l5-algebraic-certificate-exhaustion.md) and its program | **read** in full. Source for Part II. |
| [notes 15](../notes/15-b-excursion.md) and [16](../notes/16-b-radial-graph.md) (constants a, H, W, B, H16) | **read**. Hand proofs needing review; Part I's (A) and (B) rest on them. |
| [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) (Thm A, J1 to J9) | **read**, sections 0 to 3. |
| [r2-g9-t3-parabolic-witness-L5prime](r2-g9-t3-parabolic-witness-L5prime.md) (L5' Thm 1, 5) | **read** in full. |
| [r2-g5-p2-no-extra-integral-for-structural-equality](r2-g5-p2-no-extra-integral-for-structural-equality.md) (Thm 2, J10) | **read** in full. |
| Chazy 1922; BFM20; GMPS22 (arXiv 2207.14351); BCR; Sitnikov 1960 and Alekseev 1968 | **quoted, not read.** J11, J12, J13, J14, J15, J16 and the Sitnikov channel rest on them. |
| Bruns 1887, Painleve 1897 | **not read, not found.** Nothing here rests on them. |
| No float run. No web search. | |

Hand joins, no program checks them:

- **(K-H)** the notes-15/16 re-run with the push lists every place the push enters; the program
  checks each margin, not that the list is complete.
- **(K-C)** the continuity step and the reading of "unresolved" follow note 16 sections 2 to 4.
- **(K1)** the push acts on the outer Jacobi coordinate only.
- **(K-ID)** the exact identity of section 2 is p2's (Prop. D and the bootstrap); the program
  names it `TIDAL-ID` and computes no part of it.
- **(J-label, J-rank)** the label map `Lambda` is `C^1`, constant on orbits, with fibres in the
  sigma circle (s2-l5 sections 6, 7).
- **(J-t2)** t2 Theorems 7 and 8, and L5' Theorems 1 and 5, used as written.
- **(J-ax)** the reduced axial Hamiltonian of section 5 is the restricted Sitnikov equation.

## 0. The statement, made exact

Setting of `general_theorem.chem.py`: positive rational masses, `G = 1`, `E < 0`, NOHIT. On a
section `R = S >= S0`, `W` meets the compact family of note 16 in
`Sigma = {Delta = 0} = {v = v*(d; S)}` (H16, J1). `Delta < 0` a turn, `Delta > 0` a
positive-speed escape, `Delta = 0` the local stable set.

The lemma is a conjunction of two S2 tools:

- **Tool I (monotonicity, r64).** For the pushed field `Newton - eps grad U(|Y|)`,
  `U = c (1+R^2)^-2`, the map `eps -> v*_eps(d)` is strictly monotone, with the sign of `-c`.
- **Tool II (algebraic exhaustion, r69, r70).** No real algebraic invariant variety of dimension
  `2` to `4` in the fibre `M` carries an open piece of `W`, on the GMPS channel region; and the
  lemma is false without the coupling.

The two tools are **independent**: Tool I uses notes 15 and 16 and K-H, K-C, K1; Tool II uses J1,
J9, J11, J12, J15, L5' Thm 1 and, for the GMPS corollary, J13, J14, J16. They meet only in the S2
strategy, where Tool I supplies axiom A3 of the relativization barrier (s2-l4) and Tool II the
algebraic route of the witness question (L5', t2).

## 1. Part I: strict monotonicity of eps -> v*_eps (r64)

### 1.1 The pushed field, the corrected statement, and (A)

Fix masses, the compact family of note 16, and `c != 0`. Let `U0(R) = (1+R^2)^-2`, `U = c U0`.
The pushed field is `Y'' = Newton - eps grad U(|Y|)`, the inner pair unchanged. Write
`Phi(S) = c U0(S)`. Let `S0' = max(S0, (1024 eps0 |c|)^(1/3), (4 f eps0 |c| / W)^(1/4))`, with
`S0` from notes 15/16 computed with `a + 4B/W` in place of `a + 2B/W`, `W <= -E`.

**Theorem L3.** For `S >= S0'` and every `d` in the family:

- **(A)** For every `|eps| <= eps0`, H16 (a) to (e) hold for the pushed field with the **same
  constants**; so `v*_eps(d)` exists, is unique, and is continuous in `(d, eps)`.
- **(B)** If `eps2 c > eps1 c` then `v*_eps2(d) < v*_eps1(d)`.
- **(C)** (Conditional on `C1-eps`.) `v*_eps(d)` is `C^1` in `eps` with slope `-Phi(S)/v*`.

The task's claim `dv*/deps >= c > 0` is **false in sign**: an outward push (`c > 0`) lowers `v*`.

**Proof of (A) (K-H).** The push acceleration `a_p = 4 eps c rho(R) l`, `l = Y/R`,
`rho = R(1+R^2)^-3 <= R^-5`, has Jacobian `4 eps c (1+R^2)^-3 (I - 6x l l^T)`, `x = R^2/(1+R^2)`,
of norm `<= 20|eps c| R^-6` (program: `push_jacobian_eigenvalues_lie_in_minus_five_one`). It is
central in `Y`, so angular momentum, spin and energy are conserved and the inner pair is
untouched (K1). Standing condition `|eps c| S^-3 <= 1/1024` (P). The four margins of the
notes-15/16 re-run are re-checked: **M1**, `-2/R^2 <= R'' <= -1/(2R^2)` with the same constants
(program: `margin_M1_...`); **M2**, `E_pair <= -W/2` (program: `margin_M2_...`); **M3**, the
inner-response coefficients fit `C = 64 J B^2` and the energy term obeys `D <= z/1000` (program:
`margin_M3_...`, `bootstrap_...`); **M4**, the section-4 error budget is `<= z/16`, so
`z'' >= 31 beta z/16` and `|p''| <= z''/5` (program: `section_four_...`, `transverse_...`). So H16
(a) to (e) hold with the same constants; continuity is note 16's argument with `eps` as one more
datum. H16 (f) is not re-derived and not used.

**Proof of (B).** Take `eps1 < eps2` with `c > 0`; `v1 = v*_eps1(d)`. Shot 1 (field 1, speed
`v1`) is critical, so unresolved forever with `R1'^2 >= 1/R1`. Shot 2 (field 2, same data, speed
`v1`). The two-shot comparison gives `R2' - R1' >= (7/10) w > 0` at the first exit of the common
unresolved prefix (program: `the_pushed_shot_...`), so shot 2 leaves by `R'^2 > 4/R`, a fast
escape; a linearly growing gap cannot fit two unresolved shots (program:
`a_linearly_growing_gap_...`). Hence in field 2 the critical speed is below `v1`, i.e.
`v*_eps2 < v*_eps1` (program: `the_two_shot_comparison_gives_escape_set_monotonicity`). Since H16
and p2 Theorem A make the escape set the half-line `(v*_eps, infinity)`, this says the escape set
grows with `eps`. That is the form the barrier's axiom A3 needs. It uses no variation equation.

### 1.2 The rate: what C1-eps is really for (new)

The exact identity (p2 Prop. D and the bootstrap; named sorry `TIDAL-ID`, join K-ID) reads

    v*_eps^2 = 2K/S - |b|^2/S^2 - 2 eps Phi(S) - Theta(eps),     Theta = O(S^-3),      (*)

`Theta` the integral of the tidal part of the radial power along the critical shot. Differentiate
in `eps`: `d(v*^2)/deps = -2 Phi(S) - Theta'(eps)`. So **every** monotonicity/rate question about
`eps -> v*_eps` is a question about the eps-derivative of the tidal response `Theta`. Three
thresholds, increasingly strong:

- **Sign.** For `c > 0` (`Phi > 0`), `v*` decreasing needs `Theta' > -2 Phi`. This is **proved**
  by the comparison of section 1.1, which uses no `Theta'` bound at all.
- **Rate `c0 = |c| S^(-7/2)/2`.** `|dv*/deps| = |2 Phi + Theta'| / (2 v*)`. A one-sided bound
  `Theta' >= -(1/2) Phi` gives `2 Phi + Theta' >= (3/2) Phi` (program:
  `the_rate_needs_only_half_of_phi_not_the_full_c1_eps`), and with `sqrt(2K) <= 3/2` in the units
  `K = 1` (program: `the_sqrt_constant_fits_under_three_halves`) the rate holds. This input is the
  named sorry `RATE-Theta`.
- **`C1-eps`.** The two-sided `|Theta'| <= C S^-2 |Phi|` does `C^1` and the slope. For large `S`,
  `C S^-2 <= 1/2`, so `C1-eps` implies `RATE-Theta`, not conversely.

So the rate needs a strictly weaker statement than `C1-eps` (program:
`the_roughness_ladder_sign_then_rate_then_c1_eps`, `the_rate_one_sided_bound_is_weaker_than_c1_eps`).
`C1-eps` as stated is stronger than the parent needs. What is genuinely open is `RATE-Theta`
itself, and it is a uniform first-variation estimate on the critical shot, not a new idea.

### 1.3 The exactly solvable model

Drop the inner pair: a test particle in `-K/R` plus `eps c R^-4`. The energy
`E = R'^2/2 + h^2/(2R^2) - K/R + eps c R^-4` is conserved (program:
`pushed_radial_energy_is_conserved`). At `R = S` the parabolic orbit has `E = 0`, so

    v*^2 = 2K/S - h^2/S^2 - 2 eps c S^-4,     dv*/deps = -c/(S^4 v*)   (program),

with `|dv*/deps| >= |c| S^(-7/2)/sqrt(2K)`. The sign agrees with (B): outward push lowers `v*`
(program: `outward_push_lowers_the_critical_speed`), inward raises it
(`inward_push_raises_the_critical_speed`). No hypothesis is used.

## 2. Part II: fibre saturation (r69)

Planar, `E < 0`, fibre `M` of all classical integrals, `dim M = 6` (program:
`the_fibre_has_dimension_six_...`). Jacobi `q` (binary), `Q` (far body). By J11 a `W`-orbit has a
limit: the binary tends to a Kepler ellipse, `Q/|Q| -> theta_inf`; `c = (c_in, omega, theta_inf)`
is the **label**. Parabolic infinity `P_inf` meets `M` in dimension 4 (3 labels + binary phase),
foliated by periodic orbits `gamma_c`; `W = W^s(P_inf)` has dimension 5; its orbits form a
4-dimensional set `(labels) x (sigma circle)`, and `W^s(gamma_c)` is 2-dimensional (program:
`the_label_counts`). Replace `Q` by `(e, s) = (Q/|Q|, 1/|Q|)`; `{s = 0}` is infinity (J-label).

**Theorem A.** Assume J1, J9, J11, J12, J15, L5' Thm 1. Let `V` be a real algebraic invariant set,
`U` open, `V meet U` nonempty and inside `W`. For `x` in `V meet U`, `d = dim V_x`, there is a `C^1`
submanifold `C` of labels with `dim C = d - 2` such that `W^s(gamma_c)` is inside `V_x` for every
`c` in `C`; in particular `d >= 2`. Also `d <= 5`: the label bound `r <= 3` below rules out
`d = 6`, which would need `r >= d - 2 = 4`.

*Proof.* `V_x` is inside `V` (L5' Thm 1(c)) and `V_x meet U` is inside `W`. Let `N` be a connected
`d`-dimensional analytic piece (the top-dimensional part of `V_x` near `x` with the singular set
removed, J9). The label map `Lambda` on `N` has rank `r <= d - 1`; its fibres in
the orbit space of `W` lie in the sigma circle (dim `<= 1`, J-rank), so `d - 1 - r <= 1`, i.e.
`r in {d-1, d-2}`. If `r = d - 1`, the omega-limit loops over a `(d-1)`-parameter label family fill
a `d`-dimensional `C^1` set inside `Z0 meet {s = 0}`, of dimension `<= d - 1` (J15), impossible. So
`r = d - 2`; the fibres are open pieces of `W^s(gamma_c)` (2-dimensional analytic, J12), and a
polynomial vanishing on `V_x` vanishes on them by the identity theorem. For `d = 1`, `r = 0 = d-1`,
excluded; for `d = 6`, `r` would have to be `d - 2 = 4`, above the label bound `r <= 3`. The case
table is checked (program: `fibre_saturation_case_analysis`): `d = 1` to `6` give only `r = d - 2`
for `d = 2` to `5`, none for `d = 1` and none for `d = 6`. QED.

**Corollary.** `d in {2, 3, 4}` (program: `the_dimension_window_is_two_to_four`): `d = 5` by t2
Thm 7 (no hypersurface) and `d <= 1` by Theorem A; `d = 6` is already impossible by the rank bound
of Theorem A, and also by t2 Thm 8 (empty interior). This re-proves `d >= 2` (L5' Thm 5) without
Bezout. In the plane no invariant algebraic hypersurface of `M`, and no algebraic curve, carries a
piece of `W`.

## 3. Part III: the GMPS channel region (r70)

A **homoclinic channel** is a piece `Gamma` of `W^s(P_inf) meet W^u(P_inf)` along which the two
meet transversally and the forward label map is a local diffeomorphism (J13); in the orbit space,
`Gamma` is locally a graph `sigma = sigma_h(c)` over an open label set `R_h`.

**Theorem B.** Assume Theorem A and J14. If some `c` in `C` lies in `R_h`, then `V meet U` inside
`W` is impossible.

*Proof.* `D = W^s(F)` near a channel point `h` (label `c`) is a `d`-manifold inside `V_x`. `D` is
transverse to `W^u`: both contain the flow, and in the 4-dimensional orbit space `D = C x (sigma
circle)` and the channel graph spans the rest — the sigma direction and the three graph vectors
span `R^4` whatever the slopes (program: `a_saturated_family_crosses_every_channel_graph`, `det =
+-1`). By J14, backward images `D_m = phi_{-t_m}(D)` converge `C^1` to a `d`-piece `L` of
`W^s_loc(P_inf)`, with `L` inside `V_x` (closed) but the `D_m` missing `L`. The regular-point
argument of t2 Thm 7 gives the contradiction. QED. (Without Theorem A a family can be tangent to a
channel: program `an_unsaturated_family_can_be_tangent_to_a_channel`, `det = (a1-b1)^2`.)

**Corollary C.** Assume J1, J9, J11 to J16. In the GMPS22 regime (unequal binary masses, large
angular momentum, nearly circular binary), no point of `V meet U` has its label in `R_h`. If every
point has its label there, `V meet U` is empty: the lemma holds on that region (program:
`the_lemma_holds_over_the_gmps_channel_region`).

**What is left (HC).** IVW follows from

> **HC.** For each `x` in `W`, some label of the family `C` of Theorem A lies in `R_h`.

For `d = 2`, `C = {c_x}`, and HC asks for a channel over `x`'s own asymptotic state. HC is
**open** outside the GMPS regime (eccentric or equal-mass binaries, small or moderate angular
momentum); it is a splitting question about the parabolic manifolds, needing no algebra.

## 4. Part IV: the decoupled refutation, made exact (new)

In the decoupled model (outer body Kepler about the binary, no tide) the outer energy
`h_out = |P|^2/2 - mu/|Q|` is kept (program: `decoupled_outer_kepler_energy_is_kept`). The first
pass showed the factorization `g = |P|^4 |Q|^2/4 - mu^2 = R^2 h_out (h_out + 2 mu/R)`. That leaves
a possible second real branch `h_out = -2 mu/R`; here it is **empty**. With `R > 0`, `mu > 0`,
`|P|^2 >= 0`, the factor `R^2 (|P|^2/2 + mu/R)` is strictly positive (program:
`decoupled_zero_set_is_exactly_the_parabolic_set`). So

    {g = 0} = {h_out = 0}   exactly,

the parabolic set itself. Hence `V = {g = 0}` is an invariant real algebraic hypersurface **equal**
to the parabolic set, and `V meet U` is inside `W` and nonempty: **the lemma is false without the
coupling.** (There `W^s(P_inf) = W^u(P_inf)` and no channel is transversal.)

Consequences. Any proof must use the tide, at a point where it splits the manifolds. GMPS22 find
the splitting exponentially small in the angular momentum, while the averaging removes the tide to
every power: no finite-order perturbative computation proves the lemma even in the GMPS regime.
This is the same "beyond all orders" wall as S1-l5, and is in the spirit of S2-l4 (relativization),
though it is an analogy, not a case of that leaf.

## 5. Part V: the axial slice, and NI-axial (new)

The planar symmetry slices are closed (r2-g5 Thm 2, J10): collinear, isosceles, central and
homographic proper planar slices carry no Sigma, checked by hand and program
(`planar_isosceles_slice_...`, `planar_inversion_slice_...`,
`homographic_orbits_are_bounded_...`). The spatial axial slice is the last.

The axial slice (rotation by `pi` about the axis with the swap of equal masses `m1 = m2 = m`) is
the **Sitnikov configuration**: `q1 = (x,y,z)`, `q2 = (-x,-y,z)`, `q3 = (0,0,z3)` with
`z3 = -2m z/m3` (centre of mass). Reduce by the axial rotation (a cyclic coordinate, axial angular
momentum `ell`). The pair half-separation `rho` and the axial separation `Lambda` carry

    H = m rho'^2 + ell^2/(4 m rho^2) + (m m3/(m3+2m)) Lambda'^2 + U(rho, Lambda),
    U = -G m^2/(2 rho) - 2 G m m3 / sqrt(rho^2 + Lambda^2).

In the restricted model (third body of zero mass, pair circular, half-separation `rho_c`) the axial
motion is one degree of freedom with the kept energy `E3 = Ldot^2/2 - 2 G m / sqrt(rho_c^2 + L^2)`.
Its zero is the parabolic escape: with `w = sqrt(rho_c^2 + L^2)`, `E3 = 0` at `v^2 = 4 G m / w`
(program: `restricted_axial_slice_carries_a_parabolic_escape`,
`axial_slice_escape_threshold_is_positive`). So the restricted axial slice **does meet Sigma**: it
carries a kind-P start. The finite-`m3` slice is the same reduction with the pair perturbed; that
it still carries Sigma is the two-open-outcome connectedness argument of note 16, conditional on
the pair staying bound. Either way the planar-slice mechanism (the slice is disjoint from `W`)
does **not** extend to the axial slice, and NI-axial is a genuine gap.

What the axial slice is closed by is now the same channel test as everywhere else: since the slice
is a Sitnikov configuration, its labels are the labels of the classical Sitnikov homoclinic tangle
(Alekseev 1968, quoted, not read). That is exactly `HC` over the slice's labels, and it is the
named sorry `NI-axial`. So NI-axial is not a separate obstruction: it is `HC` restricted to the
one symmetry slice the planar theorem does not cover.

## 6. The join ledger (r71)

| Join | Statement | Status |
| --- | --- | --- |
| **J1** | `Sigma meet M` is the stable set `A_P`; `W^s` is inside kind P | hand join (named sorry in s2-l5) |
| **J4/J5** | L5' J4 (limit Kepler binary, eccentricity below 1) and J5 (Bezout) | named sorries in L5'; J4 is leaf `r1`/`p3` |
| **J9** | the singular set of a real algebraic set has smaller dimension (real geometry, as in t2) | quoted, not re-derived (`real_algebraic_dimension_facts`, with J15) |
| **L5' Thm 1** | `V_x` is `Q`-defined for rational `x`, irreducible, flow invariant, contained in every invariant algebraic set through `x` | re-read, not re-derived (`minimal_invariant_variety_...`) |
| **r2-g5 Thm 2** | proper planar symmetry slices carry no Sigma | hand + program in r2-g5; list J10 unchecked |
| **J10** | the finite-order isometries-with-permutations list | hand (`planar_proper_symmetry_slices_hold_no_sigma`) |
| **IVW** | no invariant algebraic variety of dim 2 to 4 carries an open piece of `W` | **open**; B gives one direction, HC the rest |
| **NI-axial** | the axial slice | **open**, now = HC over the Sitnikov labels (section 5) |
| **Lambda lemma** | GMPS22 parabolic Lambda lemma, run backward | quoted, not read (J14) |

## 7. Status, residuals, what is left

| Claim | Status |
| --- | --- |
| (A) H16 for the pushed field, same constants | proved-conditional (notes 15, 16; K-H) |
| (B) strict monotonicity (escape-set form), sign `-c` | proved-conditional (notes 15, 16; K-C, K1) |
| rate `c0 = |c|S^(-7/2)/2` | **open**: needs only `RATE-Theta`, weaker than `C1-eps` |
| `C1-eps` (smoothness in eps) | **sorry**; stronger than the parent needs |
| Theorem A (fibre saturation), window `{2,3,4}` | proved-conditional (J1, J9, J11, J12, J15, L5' Thm 1) |
| Theorem B (homoclinic exclusion) | proved-conditional (Theorem A, J9, J14) |
| Corollary C (lemma on the GMPS channel region) | proved-conditional (Theorem B, J13, J16) |
| decoupled model: the lemma is false; `{g=0}={h_out=0}` | proved (program) |
| axial slice carries Sigma; NI-axial = HC there | proved-conditional (restricted model; Sitnikov quoted) |
| IVW (full exhaustion) | **open**: reduced to HC |
| HC (a channel outside the GMPS regime) | **open** |

Residuals. `p-parabolic-r64` is resolved to (A) and (B) (sign corrected) with the rate pinned to
`RATE-Theta` instead of `C1-eps`; `p-parabolic-r69` to Theorem A and the window; `p-parabolic-r70`
to Theorem B, Corollary C and HC; `p-parabolic-r71` to the ledger of section 6, with NI-axial now
identified with HC over the Sitnikov labels. None closes node P2.

What is left, most useful first: (1) review notes 15 and 16, on which Part I's (A) and (B) rest,
as P2 does; (2) **HC**, the exact gap of IVW; (3) **NI-axial** = HC over the Sitnikov labels; (4)
`RATE-Theta` (weaker than `C1-eps`; the relativization barrier needs neither).

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-p-parabolic-b9-monotonicity-and-algebraic-exhaustion.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-p-parabolic-b9-monotonicity-and-algebraic-exhaustion.chem.py
```

Result, recorded exactly:

- `uv run chemlean`: `not finished (49 theorems; resting 16 on sorry, 21 on assumptions)`, exit 0.
  No false claim. The 21 "on assumptions" are the `given` hypotheses of the inequality lemmas,
  each shown for all reals satisfying them.
- `--sorries` lists exactly ten named sorries: `TIDAL-ID` (the p2 critical-speed identity),
  `RATE-Theta` (the one-sided Theta'-bound), `C1-eps`,
  `J11, J12` (Chazy, BFM), `J9, J15` (BCR real-algebraic dimension theory, including the
  singular set of smaller dimension), `L5' Theorem 1`,
  `J13, J14, J16` (GMPS22 channels and Lambda lemma), `HC`,
  `NI-axial` (HC over the Sitnikov labels), and `J10` (the planar isometry list).
- No float run. `general_theorem.chem.py --sorries` was not run: no file there changed.

This leaf was not independently checked by a second agent, so under the strict rule it is **not
closed**: `RATE-Theta`, `C1-eps`, HC, NI-axial, the review of notes 15 and 16, and the quoted facts
J11 to J16 are open, so `strict_closed = false`. It supersedes the first pass of this same file; it
edits neither s2-l3 nor s2-l5.
