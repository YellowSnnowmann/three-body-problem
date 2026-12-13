# b4-s2-tail-b4-algebraic-gmps-complete-source: the GMPS source layer, reproduced

Node b4-s2-tail, group s2-tail (S2 compact encounters and infinite tails). Covers the s2-tail
residuals **r6** (A1 GMPS uniform control), **r7** (S-G2 closest approach `R >= c Theta^2`) and
**r12** (A5 note-100 planar bracket J-100). Program:
`b4-s2-tail-b4-algebraic-gmps-complete-source.chem.py` (runs; 25 theorems; `--sorries` lists 4).

**Status: refuted (of the source-join claim).** The claim under test is that GMPS
Propositions 6.4 and 6.5, with the return-map / isolating-block argument, yield the all-time gap
floor of A1's join J-G. It is **false**: Props 6.4 and 6.5 are theorems about the return map
`Psi-tilde` on a section (hypotheses H1 and H2, hence the hyperbolic set `X = N^Z x T` by
Theorem 6.1), and they carry **no inter-body distance estimate at all**. The floor is
`G1 and G2`; G1 is a consequence of the GMPS inner-Poincare smallness and is proved here
unconditionally (Part 2), but **G2 is not a consequence of the cited steps** and reduces to one
named open estimate, **J-PAR** (Part 3): along every orbit of `X` the outer eccentricity and
angular momentum keep the near-parabolic pericenter above `c Theta^2`. Everything the paper
states for the floor is asymptotic, and its invariant-manifold graph parameterisation fails at
`u = 0`, exactly the closest approach. The exact algebra (the d-window, `d > G0`, the Case-II
gate, the A5 energy separation, and the note-100 planar bracket J-100) is checked. The
consequences A1, A2 and A5 drew from J-G are **withdrawn to conditional on J-PAR**; the
rational-`Q_II` parent stays **open**.

## 1. Sources, and what was read

| Source | Status |
| --- | --- |
| GMPS, Guardia, Martin, Paradela, Seara, arXiv:2207.14351, "Hyperbolic dynamics and oscillatory motions in the 3 Body Problem" | **read** as arXiv HTML text (ar5iv): abstract, sections 1, 2.1-2.6, 3, 4, 5.1-5.2, 6.1-6.2, 7.1-7.2. The proofs of section 12 (12.2, 12.4) were **not** read line by line; only their statements, quoted in section 6.2, were read. |
| GMPS Theorem 1.3, 1.4 (statements) | **read**. |
| GMPS Theorem 4.3, 4.5, 5.2, 5.4, 6.1, 6.3 and Propositions 6.4, 6.5 (statements) | **read**. |
| GMPS equations (5)-(10), (13)-(16), (21), (34)-(36), (42)-(47), (51)-(55), (59)-(70) | **read**. |
| note 100 (`../notes/100-b-polar-alignment.md`), sections 1 to 6 | **read in full**. A hand proof; no program checks it. |
| note 107 (`../notes/107-b-handover-gate.md`) | **read**, via `m2-frozen-reduces-to-M1` and A1; not re-derived here. |
| `c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.md`, `c5-s2tail-A2-q2-is-false-over-the-reals.md`, `c5-s2tail-A5-consistency-check-against-subtree-H.md` | **read in full**. Superseded for their source joins. |
| `c2-m1-a5-which-repo-starts-are-in-the-gmps-regime.md` | **read**. |
| Zhao CPAM, Fejoz 2002, Herman ICM 1998, Moeckel, Lee-Peale 2003 | **quoted, not read.** Nothing here rests on them. |

No outside source beyond GMPS and note 100 is used. No float run.

## 2. The GMPS propositions, reproduced (source side)

**Setting (read, sections 3-4).** Planar, `G = 1`, masses `m0, m1, m2 > 0` with `m0 != m1`.
Jacobi coordinates `Q1 = q1 - q0`, `Q2 = q2 - (m0 q0 + m1 q1)/(m0 + m1)`. Energy fixed negative of
order one. Total angular momentum `Theta >> 1`. Poincare variables `(lambda, L, eta, xi)` with
`eta = sqrt(L-Gamma) e^{i phi}`, `xi = conj`, and the **near-circularity** hypothesis on the inner
pair `{0,1}`:

    |eta_0| Theta^{3/2} <= rho_star,     e_c = (1/L) sqrt(eta xi) sqrt(2L - eta xi),     L = L0 in [1/2, 2].

The third body is near-parabolic and far: `r_tilde >> L^2`, angular momentum `G >> Gamma`, outer
energy `y_tilde^2/2 + (Theta-L+eta xi)^2/(2 r_tilde^2) - 1/r_tilde + W_tilde = 0` to the stated
order. The restricted infinity manifold is eq. (21),
`E_inf = {(lambda,L,eta,xi,r_tilde,y_tilde): L = L0, r_tilde = +inf, y_tilde = 0, ...}`.

**The return map (read, section 6.1).** Sections `Sigma_1` (transverse to `W^s(E_inf)`) and
`Sigma_2` (transverse to `W^u(E_inf)`), eq. (59); local map `Psi_loc: Sigma_1 -> Sigma_2`
(eq. 58); global maps `Psi_{glob,i}` (eqs. 60-64). The return map is eqs. (66)-(67),

    Psi = Psi_{1,2} o Psi_{1,1}^{M-1} o Psi_{2,1},      Psi-tilde = Psi-tilde_{1,2} o Psi-tilde_{1,1}^{M-1} o Psi-tilde_{2,1},

with `M` from eq. (173), and `Psi-tilde: Q_delta^2 -> Sigma_2` with `Q_delta^2 = {0 < p < delta, 0 < tau < delta, z in R}` (eq. 65).

**Hypotheses H1 and H2 (read, section 6.2).** For a `C^1` diffeomorphism `F: Q_delta^2 -> R^4`:

* **H1.** Two families of rectangles `{H_n}` (horizontal) and `{V_n}` (vertical) in `Q_delta^2`,
  with `l_h l_v < 1`, pairwise disjoint within each family, converging in the Hausdorff sense to
  `{p = 0}` and `{tau = 0}`, and satisfying `F(V_n) = H_n` with `F^{-1}(d_v V_n) subset d_v H_n`.
* **H2.** Constants `kappa_u, kappa_s, mu > 0`, `0 < mu < 1 - kappa_u kappa_s`, with `DF`
  preserving the unstable cone on `union V_n`, `DF^{-1}` preserving the stable cone on
  `union H_n`, and the expansion inequalities `|x_u^+| >= mu^{-1}|x_u|`, `|x_s^-| >= mu^{-1}|x_s|`
  (cones eq. 70).

**Theorem 6.1 (read).** If `F` satisfies H1 and H2 then there is `X subset Q_delta^2` and a
homeomorphism `h: X -> N^Z` with `h o F|_X = sigma o h`. Remark 6.2: H2 makes `X` hyperbolic.

**Proposition 6.4 (read, section 6.2; proof in 12.2).** For `delta` small, `Psi-tilde(Q_delta^2) cap
Q_delta^2` has infinitely many connected components: a strip `H_{tau_1,tau_2}` maps onto
`union_{n in N} H_n` with `h_{1,n}^+- -> 0` uniformly and `sup_n Lip h_{2,n}^+- ≲ O(kappa~) + O(delta)`;
the dual holds for `Psi-tilde^{-1}` and vertical rectangles, giving `v_{1,n}^+- -> 0` and
`sup_n Lip v_{2,n}^+- ≲ O(1)`. **Conclusion: `Psi-tilde` satisfies H1.**

**Proposition 6.5 (read, section 6.2; proof in 12.4).** `Psi-tilde` **satisfies H2** with
`kappa_u = O(delta) + O(kappa~)`, `kappa_s = O(1)` and `mu = O(kappa~)`.

**Theorem 6.3 (read).** For `kappa~` and `delta` small, `Psi-tilde` satisfies H1 and H2; with
Theorem 6.1 this gives the hyperbolic set `X = N^Z x T` of Theorem 1.4.

**This is the whole content of the cited steps.** They are statements about `Psi-tilde` as a map
of the section coordinates `(p, tau, z)`. None mentions, bounds, or implies any Euclidean
inter-body distance.

## 3. The one statement A1 needs, and the precise failure

A1's join J-G is: for `Theta` large, **for all `t`**, `r_ij >= a(1 - e_max) - eta` and
`r_ik, r_jk >= d`, where `a = m_i m_j/(2W)`. That is the all-time floor. Split it:

### G1: the inner-pair floor (proved, unconditional on the cited steps)

Kepler: the pair separation obeys `r_01 in [rho(1 - e_c), rho(1 + e_c)]` with `rho = a`. GMPS'
domain hypothesis `|eta_0| Theta^{3/2} <= rho_star` bounds `e_c` by a fixed multiple of
`Theta^{-3/2}` (program: `inner_eccentricity_is_of_order_theta_power_minus_three_halves`,
`inner_pair_stays_above_the_axis_times_one_minus_e_max`,
`inner_pair_floor_is_positive`). So `r_01 >= a(1 - e_max)` with `e_max -> 0`, and `r_01 >= a/2`
for `Theta` large. **G1 is a consequence of the GMPS inner-Poincare control**, and it is exact
once the inner pair is a near-circular Kepler ellipse, which is GMPS' setting.

### G2: the third-body floor (reduces to J-PAR; not a consequence of Props 6.4/6.5)

Let `R = r_tilde = |Q2|` (so `r_ik, r_jk >= R - rho`). Near-parabolic Kepler gives, with outer
energy `E_o`, angular momentum `G_o`, gravitational parameter `mu = m_k(m_i+m_j)`,

    e_o = sqrt(1 + 2 E_o G_o^2 / mu^2),      r_p = G_o^2 / (mu (1 + e_o)),      R(t) >= r_p.

Window of the lemma: `G_o >= Theta/2` and `e_o <= 1/2` (near-parabolic). Then `r_p >=
Theta^2/(6 mu)` (program: `pericenter_is_g_squared_over_mu_one_plus_e`,
`outer_floor_is_c_theta_squared`, `j_par_gives_G2`), which exceeds any fixed `d` once
`Theta^2 >= 6 mu d` (`outer_floor_dominates_any_fixed_d`). **G2 is exactly the estimate J-PAR**:

> **J-PAR.** Along every orbit of `X` and for all `t`, `G_o(t) >= Theta/2` and `e_o(t) <= 1/2`.

**The precise failure.** J-PAR is *not* a consequence of Propositions 6.4 and 6.5:
1. Props 6.4 and 6.5 are the H1/H2 statements above; they constrain `Psi-tilde` as a map of the
   section, and contain no Euclidean distance. There is nothing in them to instantiate for `R`.
2. GMPS state the near-parabolic setting only *asymptotically*: the invariant-manifold graph
   parameterisations (Theorem 4.3) carry errors `|Y*| <= Theta^{-3}`, `|Λ*| <= C Theta^{-6}`,
   and the scattering-map remainders are `O(Theta^{-5})` per derivative (Theorem 4.5). These
   control the orbit **while it is near `E_inf`**, i.e. while the third body is far.
3. The paper's own remark is decisive: the graph parameterisation **fails at `u = 0`**, where the
   manifold is not a graph. `u = 0` is the middle of the heteroclinic channel, i.e. precisely the
   third body's **closest approach**. So the one place where the pericenter bound must be read off
   is the one place the paper's estimates do not apply.

Therefore J-G is a genuine open estimate, not a reading join of Props 6.4/6.5. A1's remark that
"Propositions 6.4 and 6.5 were not read" understated the gap: even read, they do not yield the
floor.

## 4. J-100: note 100's planar bracket, complete (r12)

Note 100 section 3: vanishing of `z = P b` forces, throughout the limiting interval,

    k x [ F A + (5/2)(k.A)(k - c m) ] = 0,      F = (1 - 5 c^2)/4,   c = k.m,

where `k = s/|s|` is the inner normal, `m = h/|h|` the outer normal, `A` the inner eccentricity
vector. The two components of the bracket carry the factors `(11 - 15 c^2)/4` along the rotating
projection of `k`, and `F` along the perpendicular. Note 100 section 3 argues:

* **Non-planar (`0 < |c| < 1`)**: the bracket must vanish, so both factors vanish. They cannot
  (program: `the_two_bracket_factors_cannot_both_vanish`: `c^2 = 11/15` makes the second factor
  `-2/3`). Hence `c = 0`, and then `k x A = 0` (the CONCLUSION of that branch).
* **Planar (`|c| = 1`)**: `c^2 = 1` makes `F = -1` (`planar_multiplier_is_minus_one`) and
  `k - c m = (1 - c^2) k = 0` (`planar_second_term_vanishes`), so the bracket is `-k x A`. In a
  planar state `k` is the unit normal to the plane and `A` lies in it, so `|k x A| = |A|`
  (`planar_cross_product_is_the_whole_of_A`), nonzero for a nondegenerate state. **The planar
  bracket can never vanish**, so no planar-recurrent state can satisfy note 100's forcing
  condition (`the_planar_bracket_is_nonzero`).

This is A5's planar step (P) and note 100's own "if `|c| = 1` the bracket is `-A`, impossible",
made exact. **J-100's algebra is complete.** What remains a hand proof is the dynamical part of
note 100 (the long-interval compactness, the outer-apsis turning rate `DA`, and the reduction of
the full statement to this bracket), which is the named sorry `note_100_statement_holds`.

## 5. The Case-II gate and the A5 separation, verified (exact)

Re-checked from A1/A5, exact:

* `A/W = 2 a m_k/m_i`; `d W > m_j m_k` and `2 W d <= m_i m_j` force `m_k < m_i/2` (necessity);
* `K(dW - A) > dW B^2 D` and `dW > A` give `d > G0` (explicit threshold in `K = 2WML^2`);
* `d < a(1 - e) - eta` gives `2 W d < m_i m_j` (Case II);
* A5 floor-one: `E + 1/2 = (a - d)/(2a)`, and `d <= a(1 - e) - s` gives `E + 1/2 >= e/2 + s/(2a)`,
  so A1's own instance (`a = 1, d = 7/10`) gives `E + 1/2 = 3/20`, of order one, outside H's
  window `|E + 1/2| <= eta p^2` once `eta p^2 < 3/20`;
* the review instance `m = (2, 1, 1/2)`, `W = 1`, `d = 7/10`, `L = 4` passes every gate row
  (`an_instance_with_masses_2_1_half`).

## 6. What stands, and what is withdrawn

**Stands (proved here, or read from GMPS):**
* the reproduction of Props 6.4, 6.5, H1, H2, Thm 6.1, 6.3 and the isolating block;
* **G1** (the inner-pair floor), unconditional on the cited steps;
* **J-100** (the note-100 planar bracket), complete; and its non-planar branch, exact;
* the d-window, `d > G0`, the Case-II gate, and the A5 energy separation, exact.

**Withdrawn (to conditional on J-PAR):**
* A1's conclusion that the GMPS orbits keep every gap `>= d` for all time, and hence its
  refutation of `m1_fixed_pair_diameter` "as written";
* A2's "`Q_II` is false over the reals" — its orbit class is only shown to meet the gate, not to
  keep the floor;
* A5's separation of the A1 regime from subtree H, whose only remaining join was note 100 plus
  A1's floor. The note-100 half is now complete (Part 4); the floor half rests on G2 = J-PAR.

These consequences are not false, but they are **not consequences of Props 6.4/6.5**. They hold
iff **J-PAR** holds. **The rational-`Q_II` parent is untouched and stays open:** even with a real
counterexample, no rational start is decided either way, exactly as A1 section 5 says.

## 7. Joins made by reading (no program checks them)

| Join | Content | Status |
| --- | --- | --- |
| J-GMPS | Props 6.4/6.5 give H1/H2 for `Psi-tilde`; Thm 6.1 gives `X` hyperbolic. | **read** (arXiv HTML). |
| J-G1 | GMPS' `\|eta_0\| Theta^{3/2} <= rho_star` bounds the inner eccentricity uniformly. | **read**; the algebra is checked. |
| **J-PAR** | `G_o(t) >= Theta/2`, `e_o(t) <= 1/2` along every orbit of `X` for all `t`. | **OPEN.** G2 exactly. |
| J-100 | note 100 section 1 statement (2), dynamical part. | hand proof in note 100, **read**; algebra checked. |
| J-E | at parabolic infinity the total energy is the pair Kepler energy. | Kepler fact, by hand. |
| J-107 | note 107 gate freezes the order and gives `r_ij <= b`. | **read**, via A1/`m2-frozen`. |

## 8. Residuals covered and next step

Covers **s2-tail-r6** (A1 GMPS uniform control: settled — no floor), **s2-tail-r7** (S-G2 closest
approach `R >= c Theta^2`: reduced to J-PAR), **s2-tail-r12** (A5 note-100 planar bracket J-100:
complete). The one cheap step that would upgrade J-PAR is a uniform-in-time form of the GMPS
scattering-map estimates near `u = 0`; the paper does not contain it, so it is a genuine new
estimate, not a reading.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-b4-algebraic-gmps-complete-source.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-b4-algebraic-gmps-complete-source.chem.py
```

First command prints the `@main` line and
`not finished (25 theorems; resting 5 on sorry, 19 on assumptions)`. `--sorries` lists four:
`gmps_props_6_4_6_5_give_only_the_isolating_block`, `j_par_near_parabolic_outer_pericenter`,
`note_100_statement_holds`, `gmps_regime_and_uniform_control`; the theorem waiting on them is
`the_source_route_is_conditional_on_j_par`. All numbers are exact (Fraction); no float run.
`general_theorem.chem.py` was not run (deferred to the final judge). No other file is edited;
subtree H is not touched; nothing is committed.
