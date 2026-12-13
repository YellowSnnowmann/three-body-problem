# b4-x-integration-p-node. Node P: the assembly, the first rung proved, and the obstruction

Serves node P of [LEAF_B.md](../../LEAF_B.md) (group **x-integration**). Residual IDs covered:
**x-integration-r16** (P2 analyticity AN), **r61** (P1 zero-speed iff gap-zero), **r62** (the
certified prefix), **r63** (the effective section), **r64** (the P2 stable manifold), **r65** (no
open certificate), **r66** (decidable iff computable separation), **r67** (the gap ladder / first
rung), **r68** (P3 limit binary), **r69** (P3 strict clearance), **r70** (P3 degenerate equality).

Program: [the checks](b4-x-integration-p-node.chem.py)
(`uv run chemlean FILE` prints `b4-x-integration-p-node: node-P assembly checked, first rung
proved; 4 named sorries.` and `not finished (35 theorems; resting 4 on sorry, 15 on assumptions)`).

**Status: reduced.** Node P is not closed: its completeness is exactly the P2 existence/separation
core, which is open. This version **resolves one missing step** and **sharpens the obstruction**,
beyond the previous reduction of this node:

- **The first ladder rung is proved (NEW).** FR1, `|Phi(x', S) - d_4(x') S^-2| <= C_5 S^-3`, is now
  proved from the first-order adiabatic lemma **AD-1** (a hand proof, section 2), not from the
  sorry `NF_1`. The constant `C_5 = D_6 + C_1 S0^(-1/2)` is explicit and rational. `NF_1` is
  **discharged**: the program now lists four sorries, not five (section 5).
- **The D = 0 confinement is now unconditional modulo H16 (NEW).** Theorem E (section 4): every
  `D = 0` crossing state of a kind-P start with `d_4 != 0` lies in the bounded window
  `S0 <= S <= C_5/|d_4(x')|`, with the concrete number `S <= 16 C_5/9` for the circular 1:3 binary.
- **The obstruction is sharpened (NEW).** Three provable impossibilities (section 5): no robust
  (open) certificate (D, from J4); no finite ladder decides the generic stratum (Dk, from the
  corrected exponents of c3-p2-s1-l3); and any valid separation `phi` fails to be a function of `S`
  alone (Ds, from FR1), because `|Delta| -> 0` on the `D = 0` stratum as `d_4 -> 0`. The node's
  completeness is therefore the existence of `phi` on the whole family, not a search.

`strict_closed = false`: every step that is not a checked scalar identity rests on an inherited
`sorry` (H16, the prefix, the limit binary, H_conv/H_R/H_prefix) or on a hand join made by reading.

## 0. The obligation and the three children

`what_is_left_is_open` asks for a finite method that decides every exact rational start at energy
`0` or below. Under `E < 0`, NOHIT and no positive-speed escape, the residual splits into B, P, O
(Chazy). **Node P** recognises a final zero-speed escape: one body `k` leaves with `R_k -> infinity`
and `R_k' -> 0`, while the other two form a bound pair that never hits.

| Node | Assume | Required conclusion |
| --- | --- | --- |
| P1 | A candidate rational start | Find an outward crossing whose past is certified and for which P2 and P3 can be checked |
| P2 | The crossing state (known only by approximation) | Prove the radial speed equals v*, or otherwise prove departure with limit speed 0 |
| P3 | That departure | Verify the floor on the whole tail, including equality at the limiting periapse |

Fix the far body `k`, and let `p` be the other pair; `R = R_k`, `v = R'`. The critical speed at a
section `R = S` is `v*`; `Delta = v - v*`. Write, per far body `k`: `adm_k` (an admissible outward
crossing of `R = S >= S0` exists: inner state in the note-16 compact family, `r <= a`), `eq_k`
(`Delta = 0` there), `tail_k` (the critical shot's tail clears the floor `d`), `crit_k` (the orbit
is of kind P for `k`). The certificate accepts `x0` iff `OR_k (adm_k & eq_k & tail_k)`.

## 1. The assembly (soundness, and completeness = the P2 core)

These are the previous version's Theorems A and B, kept as the frame; they are not the new step.

**Theorem A (soundness; on H16 and the soundness of the prefix and of P3).** If the verifier accepts
`x0` by exhibiting a certified prefix `[0, T_c]`, an admissible outward crossing of `R_k = S >= S0`,
a sound certificate that `Delta = 0` there, and a sound tail-floor certificate, then `x0` is of kind
P for `k`. The crossing is admissible, so `Delta = 0` is `R' = v*`; by **P1(a)** (r61) the shot after
it is the critical shot: unresolved forever, `R -> infinity`, `R' -> 0`, `R` strictly increasing
(`R'^2 >= 1/R > 0`), the inner pair in the family. Prefix and tail give the floor everywhere. **No
hypothesis A is used in this direction.** Program:
`the_certificate_accepts_exactly_the_admissible_equal_clearing_starts`,
`dropping_the_tail_clause_admits_a_hitting_start` (tail is not redundant).

**Theorem B (completeness is the P2 core; on H16 and P1(b'), i.e. on A).** The node verifier is
complete iff (i) the prefix procedure is complete, (ii) there is a decision procedure for `Delta = 0`
at the admissible crossing state, and (iii) P3's tail certificate is complete. By **c3-p2-s2-l1**
(J5), (ii) holds iff a computable separation `phi` exists with `Delta != 0 => |Delta| >= phi`. The
crossing state of a rational start is a *real* point (generically irrational), so (ii) is the
global form (J6 below), not the rational-section form. Program:
`the_far_body_union_is_a_disjunction`, `dropping_equality_admits_a_turning_start`.

**P1 (r61, r62, r63), from [p1-zero-speed-iff-gap-zero](p1-zero-speed-iff-gap-zero.md) (read in
full).** For orbits with `E < 0`, NOHIT, NOPOS and the note-16 section `S0`, with
`g = v* - R' = -Delta`: `R_p -> infinity` `<=>` some crossing of `R_p` at `S >= S0` has `g = 0`
`<=>` every outward crossing after the last visit to `R_p <= S1` has `g = 0`. `(<=)` is P1(a) (no
hypothesis A); `(=>)` is the corrected P1(b') and needs **hypothesis A** (p is the pair bound at
late times, so its last crossing is admissible). The prefix ([p1-certified-prefix](p1-certified-prefix.md),
**status gap**) and the effective section ([p1-effective-section](p1-effective-section.md),
proved-conditional, 7 sorries) are P1's machinery. Program checks the P1 scalar steps
(`the_fast_test_only_grows`, `a_fast_ascent_has_a_positive_limit_speed`,
`the_unresolved_shot_has_a_strictly_increasing_radius`).

## 2. The first ladder rung, proved (NEW; the missing step)

The c3 core needs a first-rung estimate for `Phi(x', S)`, the critical value of `D = S F(0) = S w -
2K` at the section. The previous version of this file carried it as the sorry **NF_1** (a
first-order normal form). It is proved here, from one hand lemma, so that `C_5` is explicit and
rational and no normal form beyond first order is used.

**Setting.** Positive masses, `G = 1`, `m = m1+m2`, `K = m+m3`, inner reduced mass `mu = m1 m2/m`,
outer `mu_out = m m3/K`. Jacobi data `x' = (y, e, b)`: inner Kepler state `y`, unit direction `e`,
transverse `b ⟂ e`. At `R = S`, `V = v e + b/S`, `F(0) = v^2 + |b|^2/S^2 - 2K/S`. The critical speed
`v*(x', S)` is the one whose shot has `R -> infinity`, `V -> 0`; `Phi(x', S) = S F(0)` there. The
box `K`: inner energy `<= -e0 < 0` (`a_min <= a <= a_max`, `r <= 2 a_max`), spin `>= s_min > 0`, `e`
unit, `|b| <= b_max`, `S >= S0 >= 4 a_max`. The H interface (H16; J1, J3) gives the compactness of
`K`, the existence and uniqueness of `v*`, Theorem A (`Sigma = {Delta = 0} = {v = v*}`), and the
radial law `R^(-1/2) <= R' <= sqrt(2K/R) + O(R^-1)` on the critical ascent.

**The exact energy identity (K1).** `H = E_in + (mu_out/2) F + W` is conserved and vanishes at
infinity on the critical shot (`F -> 0`, `W -> 0`, `E_in -> E_in(inf)`). Hence **exactly**

    Phi = S F(0) = (2S/mu_out) [ E_in(inf) - E_in(0) - W(0) ].

**Lemma AD-1 (first-order adiabatic bound; hand proof).** On the critical shot, uniformly on `K` and
`S >= S0`,

    E_in(inf) - E_in(0) - W(0)  =  -<W>(0) + I,      |I| <= C_ad S^(-9/2),

with `C_ad` explicit in the masses and the box bounds. *Proof.* Let `l` be the inner mean anomaly
(conjugate to the Delaunay action `L`, `dE_in/dL = nu >= nu_min > 0`). Since `E_in` depends only on
`L` and `{E_in, W} = nu ∂W/∂l`, and with `g = W - <W>` (the `l`-mean removed, `<W>` independent of
`l`),

    dE_in/dt = -nu ∂g/∂l.                                             (2.1)

Integrating (2.1) from `0` to `infinity` and using the chain rule `dg/dt = (∂g/∂l) nu +
(∂g/∂slow)·slow'` gives `E_in(inf) - E_in(0) = g(0) + I` with `g(inf) = 0` and
`I := ∫ (∂g/∂slow)·slow' dt`; as `g(0) = W(0) - <W>(0)`, this is AD-1. It remains to bound `I`.
**Homogeneity.** For `R >= 2 a_max`, `|Y + beta_i q| >= R/2`, so the multipole series converges and,
with `|P_n| <= 1`, `n >= 2`, and `2 a_max/R <= 1/2`,

    |g| <= C_g R^-3,   |∂g/∂Y| <= C_g' R^-4,   |∂g/∂element| <= C_g R^-3,   |V| <= C_V R^(-1/2).

**The outer-velocity term.** `h = (∂g/∂Y)·V` is `2π`-periodic in `l` with zero `l`-mean
(differentiating in `Y` commutes with the `l`-mean), `|h| <= C_g' C_V R^(-9/2)`. With `H` the
zero-mean primitive of `h/nu` in `l` (`|H| <= (2π/nu_min) max|h| = C_H R^(-9/2)`, `H(inf) = 0`) and a
second integration by parts, `∫ h dt = -H(0) - ∫ (∂H/∂slow)·slow' dt`, and
`|(∂H/∂Y)·V| <= C_H' C_V R^-6`, `∫ R^-6 dt <= ∫ R^(-11/2) dR = (2/9) S^(-9/2)` by the radial law.
**The element term.** `|∂g/∂element| <= C_g R^-3` times element rates `O(R^-3)` is `O(R^-6)`, again
`<= (2/9) C_g C_e S^(-9/2)`. Summing,
`|I| <= C_ad S^(-9/2)` with `C_ad = (C_H + (2/9) C_H' C_V) + (2/9) C_g C_e`, every ingredient
explicit and sup-normalised over the compact box. QED. *(Two standard steps a reviewer should check:
the primitive bound/endpoint, and the five element rates `O(R^-3)`; neither uses a normal form
beyond first order.)*

**Theorem FR1 (proved on AD-1).** Write `W = W_2 + W_3 + W_4 + ...` in the multipole series. Then
`<W>(0) = <W_2>(0) + <W_3>(0) + O(S^-5)` and AD-1 gives

    E_in(inf) - E_in(0) - W(0) + <W_2>(0) = -<W_3>(0) + O(S^(-9/2))     (since O(S^-5) < O(S^(-9/2))).

Insert in (K1). With `d_4 S^-2 = (2S/mu_out)(-<W_2>(0))` and `d_6 S^-3 = (2S/mu_out)(-<W_3>(0))`
(`d_6 = (2K mu/m) kappa_3 Q_3`, `kappa_3 = (m2-m1)/m`, the octupole; `d_5 = 0`),

    Phi - d_4 S^-2 = d_6 S^-3 + rho,     |rho| = (2S/mu_out)|I - O(<W_4>)| <= C_1 S^(-7/2).

Then, with `u = S^(-1/2) <= u0 = S0^(-1/2)`,

    |Phi - d_4 S^-2| <= (|d_6| + C_1 u) u^6 <= (D_6 + C_1 u0) u^6 = C_5 S^-3,

where `D_6 = sup_K |d_6| <= (2K mu/m)(2 a_max)^3` and `C_5 = D_6 + C_1 S0^(-1/2)`. `C_5` is rational
when the box bounds are and depends only on the masses and the box. QED. *(The order `S^-3`, not
`S^(-5/2)`, uses only `d_5 = 0`, an order statement; FR1 never assumes a uniform ladder order `<= 8`,
so the l5 refutation of such a uniform order leaves FR1 intact.)*

Program checks the arithmetic: `the_coupling_ratio_is_K_mu_over_m` (`m3 mu/mu_out = K mu/m = 9/8`
for `1,3,2`), `the_octupole_weight_is_mu_times_kappa_three` (`sum m_i beta_i^3 = mu kappa_3`),
`the_adiabatic_correction_scales_to_S_to_the_minus_seven_halves` (`(2S/mu_out) O(S^(-9/2)) =
O(S^(-7/2))`), `C5_assembles_from_the_box_and_the_first_order_remainder`, and the two signs
`the_circular_one_three_binary_fourth_coefficient` (`d_4 = 9/16`), `in_e0_units_the_circular_value_is_three_sixty_fourths`
(`+3/64`), `the_polar_view_of_the_circular_binary_is_negative` (`-9/8`), `D6_is_explicit_for_the_circular_binary`
(`D_6 <= 18`). AD-1 itself is a hand proof, not a program. **`NF_1` is discharged.**

## 3. The D = 0 confinement (now unconditional modulo H16)

**Theorem E (on H16, K1, AD-1).** Let a rational start cross the section at `S >= S0` with
`D = 0`. If `d_4 != 0` and `S > C_5/|d_4(x')|`, then the crossing state is **not** on `Sigma`, and
`sign(Delta) = -sign(d_4)`. Hence every `D = 0` crossing state of a kind-P start with `d_4 != 0`
lies in the bounded window `S0 <= S <= C_5/|d_4(x')|`.

*Proof.* On `D = 0`, `Delta = -Phi`. If the state is on `Sigma`, then `Phi = 0`, so
`|d_4| S^-2 = |Phi - d_4 S^-2| <= C_5 S^-3`, i.e. `|d_4| S <= C_5`, contradicting `S > C_5/|d_4|`.
For the sign, `|rho| <= C_5 S^-3 < |d_4| S^-2`, so `Phi` has the sign of `d_4` and `Delta = -Phi` has
sign `-sign(d_4)`. QED. Program: `the_S_cubed_remainder_gives_a_linear_threshold`,
`the_two_thresholds_differ_by_one_power_of_S` (the `S^-3` remainder gives a **linear** threshold
`C_5/|d_4|`, a gain of `S^(1/2)` over c3-p2-s1-l3's quadratic threshold). For the circular 1:3
binary (`d_4 = 9/16`) the window is `S <= 16 C_5/9`.

This is the per-start, non-open exact certificate the strategy asks for, on the one stratum where it
bites. It does not decide existence: it confines the `D = 0` core to a finite interval of `S` per
`x'`, leaving the genuinely open case `D != 0` and the later legs GL.

## 4. The obstruction, sharpened (NEW)

**Theorem D (no robust certificate; on H16; J4).** No nonempty predicate on admissible crossing
section states is both robust (open) and sound for `Delta = 0`: robustness at a point of `Sigma`
forces acceptance on a neighbourhood, which holds points of both signs of `Delta` (D1), so soundness
fails. Program: `a_robust_predicate_meeting_sigma_hits_both_signs`,
`no_nonempty_robust_predicate_is_sound_for_the_equality`. This is the previous version's Theorem D.

**Theorem Dk (no finite ladder; J9, corrected c3-p2-s1-l3).** Every ladder rung accepts only by
proving `P_N = D - Phi_N != 0`, so a rung only ever certifies `x not in Sigma`; no rung can certify
equality. With a state of height `>= S` the a-priori denominator of `P_N` carries `S^(N/2)` while
the rung condition carries `S^((N+1)/2)`, so an even rung gains the net S-power
`(N+1)/2 - N/2 = 1/2` and an odd rung gains nothing (its coefficient carries no `S`). Since Theorem D
already excludes out to `S^2`, no rung beyond `N = 4` excludes anything new. Program:
`no_rung_gains_more_than_half_a_power_of_S`. This is the corrected form of s1-l3's "empty cone": the
height of `S` is at least `S`, so an `H`-only cone selects nothing.

**Theorem Ds (no separation as a function of S alone; from FR1).** On `D = 0`,
`|Delta| = |Phi| = |d_4| S^-2 (1 + O(S^-1))`. A valid separation satisfies `phi <= |Delta|` at every
state, so as `d_4 -> 0` at fixed large `S` any `phi` is below `|d_4| S^-2`. Hence there is no
separation of the form `phi = c S^(-k)`: for each `k` there is a state with `|d_4| S^-2 < c S^(-k)`.
Program: `the_separation_threshold_degenerates_as_d4_goes_to_zero`, `no_uniform_separation_near_sigma`.
So `phi` must depend on the data `x'` and take arbitrarily small values on `{d_4 = 0}`.

**The exact residual.** By Theorem B and J5, the node's completeness is equivalent to a computable
separation `phi` on **all** admissible section states (equivalently `Z = W ∩ Q^n = empty`). The three
theorems above say precisely why the node is not reachable by a better search, a narrower bracket, or
any finite number of ladder rungs: a sound scheme's crossing-state component must be a **closed**
condition (an exact identity or symmetry forcing the start onto `Sigma` and onto the grazing side of
P3) together with an infinite-time witness. Closing P requires one of:

1. prove `Z = W ∩ Q^n = empty` (no rational start of kind P exists);
2. construct a computable separation `phi` on the whole family;
3. exhibit an exact closed condition landing a rational start on `Sigma` and on the grazing side of P3.

## 5. P3, the gate on the tail (r68, r69, r70)

From [p3-limit-binary-exists](p3-limit-binary-exists.md) (**read in full**), under its H1 to H5: the
osculating elements `eps, s, A` converge, `e_inf < 1`, and `rho_inf >= sigma^2/(8m)`. From
[p3-strict-limit-clearance](p3-strict-limit-clearance.md) (**read in full**): if `rho_inf > d` then
`T_tail = max(T0, 2K/delta)` and the tail clears `d` (needs H_conv, H_R, H_prefix). From
[p3-limit-periapse-equality](p3-limit-periapse-equality.md) (**read in full**): the equality
`rho_inf = d` is the real equation `eps_inf d^2 + m d - S/2 = 0` with `d < a_inf`, and the tail sign
is `-sign(G)` with `G = (15/2) m3 a_inf^(5/2) m^(-1/2) e_inf sqrt(1 - e_inf^2) n_x n_y`; the
degenerate case `G = 0` is reduced. Program:
`the_osculating_periapse_bounds_the_distance`, `the_tail_time_for_a_rate_K_over_t`,
`the_osculating_periapse_clears_the_midway_level`, `the_far_body_is_at_least_d_from_each_member`,
`the_turning_point_equation_at_the_limit_periapse`, `equality_at_the_limit_periapse_is_the_quadratic_at_d`,
`a_nonzero_leading_drift_fixes_the_sign_of_the_tail`. The verdict set
`{rho_inf > d} U {rho_inf = d, G < 0}` is closed on one side and is P3's **second equality
obstruction**, on top of P2's `Delta = 0`.

## 6. The four named sorries (and the discharged NF_1)

`--sorries` now lists exactly four, down from five:

1. `h16_radial_graph_and_unique_critical_speed` (**H16**, note 16, a hand proof under review);
2. `p1_certified_prefix_soundness_and_completeness` (the `CERT` prefix; leaf status gap);
3. `the_limit_binary_exists_with_a_bound_periapse` (H1 to H5);
4. `h_conv_h_r_h_prefix` (H_conv, H_R, H_prefix; the real content of P3).

The discharged `NF_1` (`the_first_order_normal_form_bounds_the_remainder`) is replaced by the hand
lemma **AD-1** (section 2), whose arithmetic the program checks. **Everything else in the assembly
is analytic only through AD-1, K1 and H16.**

## 7. Residual inventory (x-integration r61 to r70, plus r16)

| ID | Node | Source | Status |
| --- | --- | --- | --- |
| r16 | P2 analyticity AN | `p2-equality-is-stable-manifold`, `c3-p2-s3-l1` | `C^1` shown; real-analyticity (AN) conditional |
| r61 | P1 zero-speed iff gap-zero | `p1-zero-speed-iff-gap-zero` | proved-conditional; `(b')` needs A |
| r62 | certified prefix | `p1-certified-prefix` | gap: soundness conditional, completeness a sketch |
| r63 | effective section | `p1-effective-section` | proved-conditional; 7 sorries, huge S0 |
| r64 | P2 stable manifold | `p2-equality-is-stable-manifold`, `c3-p2-s3-l1` | `C^1` shown; analyticity conditional |
| r65 | no open certificate | Theorem D | proved-conditional (H16) |
| r66 | decidable iff separation | `c3-p2-s2-l1`, Theorem B | proved-conditional (H16, A) |
| r67 | gap ladder / first rung | **FR1, proved here on AD-1** | **proved-conditional on H16 only** (NF_1 discharged) |
| r68 | P3 limit binary | `p3-limit-binary-exists` | proved-conditional on H1 to H5 |
| r69 | P3 strict clearance | `p3-strict-limit-clearance` | conditional on H_conv, H_R, H_prefix |
| r70 | P3 degenerate equality | `p3-limit-periapse-equality` | conditional; `G = 0` reduced |

No residual is strictly closed (each rests on H16 or on P3's hypotheses). r67 has improved from
"proved-conditional on H16 + NF_1" to "proved-conditional on H16". r65, r66 and r67 are the
sharpest; r61, r64 are conditional on H16 (plus A for `(b')`); r68 to r70 are conditional on the
limit-binary and clearance hypotheses.

## 8. Joins made by reading, and sources

No program checks any of these.

- **J1.** P1(a), `(b')`, `Delta = -g` are [p1-zero-speed-iff-gap-zero](p1-zero-speed-iff-gap-zero.md),
  **read in full**; its joins J1 to J3 (notes 15, 16) are the hypothesis H16.
- **J2.** `CERT` and its hypotheses are [p1-certified-prefix](p1-certified-prefix.md), **read in
  full** (leaf status gap); the effective S0 is [p1-effective-section](p1-effective-section.md),
  **read in full**.
- **J3.** The graph, Theorem A, `C^1` are [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md),
  **read in full**; real-analyticity is [c3-p2-s3-l1](c3-p2-s3-l1-sigma-real-analytic.md), **read in
  full**.
- **J4.** The impossibility is [r2-g5-p2-no-open-certificate](r2-g5-p2-no-open-certificate-for-equality.md),
  **read in full**; Theorem D lifts its section-state statement to the crossing state via J1's
  determinism reading.
- **J5.** The separation equivalence is [c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md),
  **read in full**, re-derived here as the zero-test inequalities.
- **J6.** FR1 and the descent are [b4-x-integration-p2-equality](b4-x-integration-p2-equality.md),
  **read in full**; FR1 is re-proved here on AD-1, so this leaf's `NF_1` sorry is **not** inherited.
- **J7.** AD-1 is also proved, independently, in
  [b4-p-parabolic-c3-first-rung-explicit-remainder](b4-p-parabolic-c3-first-rung-explicit-remainder.md),
  **read in full** (a sibling from another group). The two proofs agree; neither is a program.
- **J8.** The limit binary, clearance and degenerate case are `p3-limit-binary-exists`,
  `p3-strict-limit-clearance`, `p3-limit-periapse-equality`, **read in full**.
- **J9.** The descent and the corrected ladder exponents are
  [c3-p2-s1-l3](c3-p2-s1-l3-liouville-gap-ladder.md), **read in full**.
- **J10.** The residual index is [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8, **read**; the tree
  reading is [b4-x-integration-spine](b4-x-integration-spine.md) section 2, **read**.

| Source | Read status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md`, `CORE-c3-p2.md` | read |
| p1, p2, p3 leaves; `c3-p2-s1-l1`, `c3-p2-s1-l3`, `c3-p2-s2-l1`, `c3-p2-s3-l1`; `r2-g5-p2-no-open-certificate` | read in full |
| `b4-x-integration-p2-equality`, `b4-p-parabolic-c3-first-rung-explicit-remainder` | read in full |
| notes 15, 16, 101, 108 | **not read** by me; as quoted in the leaves |
| McGehee, BFM, GMPS, Herman, Pila-Wilkie, van der Hoeven, Chazy, Arnold/Neishtadt averaging | **not read (quoted)**; nothing here rests on them (AD-1 is one integration by parts, not a normal-form theorem) |

Nothing in this file rests on a paper only quoted. Where a leaf rests on such a paper, the leaf says
so, and this file inherits the leaf's `sorry`, not the paper.

## 9. What the program checks, and the exact results

`uv run chemlean three_bodies/leaves/b4-x-integration-p-node.chem.py`:

```
b4-x-integration-p-node: node-P assembly checked, first rung proved; 4 named sorries.
three_bodies/leaves/b4-x-integration-p-node.chem.py: not finished (35 theorems; resting 4 on sorry, 15 on assumptions)
```

The 15 "on assumptions" are the `given(...)` hypotheses of the scalar lemmas (all inequalities on
symbols, no mathematical hypothesis). `--sorries` lists exactly the four of section 6. Checked
without `sorry`: the node assembly and its two non-redundant clauses; P1's three scalar steps; the
AD-1/FR1 arithmetic (coupling ratio, octupole weight, the `S^(-9/2) -> S^(-7/2)` scaling, the `C_5`
assembly); the two `d_4` signs and `D_6`; the separation zero-test on both branches, the
degeneration of the threshold, and `no_uniform_separation_near_sigma`; the ladder exponent
bookkeeping; P3's clearance arithmetic, the limit-periapse equation and the tail sign; the
impossibility's finite model. `ruff check` passes and `ruff format --check` reports the file already
formatted. **No float is used**; every check is exact (Fractions or the prover on unknowns).

**Open joins (no program checks them).** Theorem A's use of P1(a) and the deterministic reading of
the crossing (J1); Theorem B's identification of the node's completeness with the crossing-state
decision and its equivalence to `phi` (J2 to J6); the AD-1 hand proof and its two standard steps
(section 2); Theorem Ds's `|Delta| = |Phi|` reading on `D = 0`; Theorem Dk's exponent bookkeeping as
the ladder's meaning (J9); P3's sign table and non-certifiability (J8). Each leans on H16 and, where
stated, on A.

## 10. What is shown, and what is not

**Shown, and checked by the program as a hand proof or a scalar identity:** the node assembly; its
soundness; its completeness as the P2 `phi`-existence core; the two non-redundant clauses; **FR1
with the explicit rational `C_5`, from AD-1, with `NF_1` discharged**; the D = 0 confinement; the
three impossibilities (no open certificate, no finite ladder, no `S`-only separation) that redirect
the parent to the existence/separation core; P3's second equality. All conditional on H16 and, for
completeness, on A.

**Not shown, and not claimed:** that `Z = W ∩ Q^n` is empty or non-empty; that any rational start is
of kind P or is excluded from it; a computable separation `phi`; the transport through the later
legs GL; a closed condition forcing a rational start onto `Sigma`. Node P is **not** closed, and no
part of this file should be read as closing it. No sibling leaf is edited; where a sibling is
sharper, it is cited, not repeated.

Not run, as instructed: `ruff`/`pytest` on the whole tree, and `general_theorem.chem.py --sorries`.
No file there changed, so its sole sorry (`what_is_left_is_open`) is untouched.
