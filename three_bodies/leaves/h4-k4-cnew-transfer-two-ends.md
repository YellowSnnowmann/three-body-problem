# h4-k4-cnew-transfer-two-ends

Lemma `h4-k4-cnew-transfer-two-ends`, core k4-cnew. Kind: reduction. This is the sixth of the six k4
lemmas (definition, section shift, all rows, covariance, per-circuit monotonicity, **both transfers**).
Program: [h4-k4-cnew-transfer-two-ends.chem.py](h4-k4-cnew-transfer-two-ends.chem.py).
`uv run chemlean` on it: "not finished (13 theorems; resting 1 on sorry, 11 on assumptions)". The 11
"on assumptions" are the `given` hypotheses of the scalar identities. `--sorries` lists exactly ten
items, J-H3avg, J-H3rem, J-H3shift, J-H3dir, J-H3j23, J-xi, J-tide, J-conj, J-far, J-A1w, and
nothing else. All ten sit in the one assembled theorem `h4_k4_cnew_transfer_two_ends`.

The lemma assembles the two transfers that k4 had left as separate reductions
([r3-k4-cnew-h3-transfer](r3-k4-cnew-h3-transfer.md) for H3, [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md)
for H4), fixes the remainder citation (`K_R` of the definition leaf, not the stale `K0`/`S-rem` of the
H3 leaf), and records the one step that the leaves do **not** deliver: the weighted A1 neighbourhood of
H44 for every admitted `d`, not merely fixed `d`.

## Verdict

**reduced. The two transfers are assembled; their conjunction is the transport content of k4. It is
conditional on ten joins, and one of them (J-A1w, the weighted A1 neighbourhood for every admitted `d`)
is an open reduction, not a read step.** Nothing is weakened and no case is dropped.

What the assembly does show, by hand and in chemlean (sections 2, 3, 6):

1. **H3.** `C1`, `C2` hold for `C*` with `M1 + eta`, `M2 + eta`; the physical `C_old` costs the extra
   `nu K (1 + A1)^3/(2 pi gamma)` in `C1`; `H33new` and `H33old` hold with the `O(p^5)` section shift.
   The remainder `R = C_new - C*` enters both rows through its power `p^12` only.
2. **H4.** `|<Psi>| <= C_Psi p^6 xi^3` and `D(t) = -rho B_phys/p^2 + O(p^4 xi^3)`; the high-end start and
   low-end remote-point tests hold for every `d` in `(0, d0]` with `p` below a bound free of `d`. So the
   exact image orbit traverses `[2d, 5d]` in the centred `t`, and the new-coordinate H41-H44/H5
   statements apply to it.
3. **No physical quantity is compared with the `p^M` tube.** The tube of H44 has radius `2 p^M`,
   `M > 12`, in the weighted normal coordinates; every physical shift in `v` is `p^4` or `p^5`, in `C`
   is `p^6` or `p^7`. Since `p^M < p^5 <= p^4 < p^6 < p^7`, no physical shift meets the tube. The
   physical orbit enters H4/H5 at the two traverse ends only, through the energy identity.

What remains open is stated exactly in section 5: the A1 neighbourhood needs the d-uniform reading of
the H3 constants (which h332 declines) and the weight/coupling product condition of H44 (which note 184
does not show). This is the blocking step for the shrinking band `exp(-a/p^3) <= d <= d0`.

## The six k4 lemmas, and what this one covers

| Lemma | Covers | Status |
|---|---|---|
| r3-k4-cnew-definition | `C*` explicit; `C_new = C* + R`, `R` weight 12 | reduced |
| r3-k4-cnew-section-shift | `C_old - C*` at sections; `C_old` refuted | conditional |
| r3-k4-cnew-rows, cov-rows34, cov-p4-table | rows 3, 4 and all-row label covariance | reduced/conditional |
| r3-k4-cnew-per-circuit-monotone | `v*` strictly per-circuit monotone | conditional |
| **h4-k4-cnew-transfer-two-ends (this)** | **H3 transfer and H4 pullback, assembled** | **reduced** |

The conjunction of the six closes the k4 **transport** obligation after independent review. It does
**not** by itself prove the invariant graph, the Herman circle, or the rest of H3/H4 (those are H41-H43,
separate obligations).

## Sources, with read status

**Read in full this session.**

- [r3-k4-cnew-h3-transfer](r3-k4-cnew-h3-transfer.md) and its program. The H33 transfer to `C*`/`C_new`;
  its five sorries S-avg, S-rem, S-shift, S-dir, J23; its fixed-`d` reading of h332's `M1, M2`.
- [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md) and its program. The two-end energy pullback; its
  four sorries J-xi, J-tide, J-conj, J-far; its refutation of the task test `d >= K'' p^4` on units.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md). `C*`, `R = C_new - C*` (4.1), `||R|| <= K_R p^12`
  (4.2) with `K_R = rho K_H(1 + O(p))`, given its sorry **S-H**. Its sorries are S-lie, S-K, S-H, S-ecc,
  S-p, S-D0. **There is no `S-rem`.** This is the citation this leaf fixes.
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md). (3.2), (3.4), (5.1), (6.1); its five sorries.
- [r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md). The all-row covariance; the checker gap on
  rows 1 and 2 (its header and checker say gap, ROUND3 said conditional: the header is right).
- [r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md). Monotonicity of `v_new`, the
  contrast for `v_old`, the correction `|A|^2` in the phase threshold.
- [r3-k4-cnew-audit-uses](r3-k4-cnew-audit-uses.md). The class A/B/C classification; its three sorries
  NF_SIZES, R1, CLASSIFICATION.
- [h331-spin-mismatch-vanishes](h331-spin-mismatch-vanishes.md). The H33 analytic step; its J1 to J3.
- [h332-section-rates](h332-section-rates.md). C1, C2 and the explicit statement that its constants are
  **not uniform in `d`** (its section 1 and 1(c)).
- [h323-diagonal-neighborhood](h323-diagonal-neighborhood.md). The unweighted neighbourhood `U(r)`; the
  quantifier order `U` (radius `r`), then `d`, then `p`; its nine joins J1 to J9.
- [h44-tube-entry-growth](h44-tube-entry-growth.md). The `p^M` tube; A1 owed to H3; the weight product
  condition of its section 5.
- [h44-shadow-and-crossing](h44-shadow-and-crossing.md). S1 to S5, R, C1, C2; the shadow and crossing.
- [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md). Z1 to Z6, P1 to P5; the radius
  conversion; its F1 to F6.
- [H-ROUND3.md](H-ROUND3.md) section k4, [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md) G6c,
  [LEAF_B.md](../../LEAF_B.md) sections H/H6/H7. The syntheses and the tree.

**Quoted, not read directly this session** (nothing new rests on them here beyond what the leaves carry;
each leaf states its own read status). Notes [183](../notes/183-b-polar-torque.md),
[184](../notes/184-b-polar-band.md), [185](../notes/185-b-shrinking-band.md). The h3-transfer and
h4-pullback leaves read them; this assembly quotes those readings. Herman, Lazzarini-Sauzin, and the
textbook facts are outside sources named only through the H41-H43 leaves. No outside paper is used. No
float run; the program checks integer powers of `p` and exact rationals only.

## Joins made by reading (no program checks these)

Each is a named `sorry` in the program. `D0` is the increment between consecutive sections divided by
`Delta = 2 pi a0 p^3`; `P = pi`, `s = sqrt K`, so `s^2 = K`.

- **J-H3avg.** h332 J1 to J5 are statements in the coordinates of the normal form (1) of note 183. So
  h332 C1, C2 hold for `C*` and `phi_new` on the sections `theta_new = 0`, with h332's own `M1, M2`.
  (h3-transfer S-avg; h332 sections 1, 3, 5.)
- **J-H3rem.** `C_new = C* + R` with `||R||_{C^k} <= K_R p^12` on the band. (Definition leaf (4.2),
  sorry **S-H**.) Fixing the citation: h3-transfer's "S-rem" does not exist; its "K0" is the definition
  leaf's `K_R = rho K_H (1 + O(p))`. Only the exponent `p^12` is used.
- **J-H3shift.** At the sections, `C_old - C_new = (3 nu sqrt K/8) W^3 p^7 cos 2 lam (1 + O(p)) + O(p^8)`.
  (Section-shift leaf (5.1); its sorries S-torque, S-ripple, S-other, S-spin, S-cross.)
- **J-H3dir.** The change of coordinates moves `c`, `|b|`, `I`, `phi` by `O_d(p^6)` at the sections.
  (Note 184 section 2, one sentence.) Only `o(1)` in `phi` and `O(p^2)` in `c` is used.
- **J-H3j23.** h331 J2 (`c = O(p)`) and J3 (alignment of `phi` within `eps` of `pi Z` on the window), in
  physical coordinates as note 184 argues them.
- **J-xi.** The exterior-chart change of note 185 (1),(2): `L` exact, inner entries `O(p^6 xi^3)`, `N`
  and `zeta` by `O(p^7 xi^4)`, `xi` by `O(p^7 xi^5)`, `U = -<Psi> + O(p^12 xi^3)`,
  `F = O(exp(-b0/p^3) xi^3)`, constants free of `d`. Quoted; the leading `xi` powers are cross-checked.
- **J-tide.** `|<Psi>| <= C_Psi p^6 xi^3` on the safe prefix. By hand (section 3).
- **J-conj.** H41 to H44 and the H5 contradiction hold for the image orbit in the new coordinates, on the
  band `[2d, 5d]` of the centred `t`, with `d = p^s`. This is H64 and G6c, not the pullback.
- **J-far.** The contradiction hypothesis supplies a physical point with `p^2 R_phys >= rho K/d`.
- **J-A1w.** The weighted A1 neighbourhood of H44 for every admitted `d`. **Open** (section 5).

## 1. The claim assembled

**Lemma T-H3 (the H3 transfer).** Assume J-H3avg, J-H3rem, J-H3shift, J-H3dir, J-H3j23. Fix `M`, `d`,
and let `M1, M2, p0(d)` be h332's constants. For every `eta > 0` there is `p1(d, eta) <= p0(d)` such
that for `p <= p1` in the setting S(M):

- **(C1new)** `|D0 C_new| <= (M1 + eta) p^4`;
- **(C2new)** `|D0 phi_new - (C_new - sigma p)| <= (M2 + eta) p^3`;
- **(C1old)** `|D0 C_old| <= (M1 + nu K (1 + A1)^3/(2 pi gamma) + eta) p^4`, at physical sections;
- **(H33new)** with `M' = M1 + eta`, `c1' = M2 + 2 eta`: if `eps + Kf p^6 <= M' lambda^2/16`,
  `p <= M' lambda/(4 c1')` and J3 holds on a window of `s`-length `>= lambda`, then at every section of
  the window `v_new^2 <= 8 M' eps + 2 M' c1' lambda p`;
- **(H33old)** at every physical section of such a window, for small `p`, `v_old^2 <= 8 M' eps +
  2 M' (c1' + eta) lambda p`.

**Lemma T-H4 (the H4 pullback).** Assume J-xi, J-tide, J-conj. Let a safe prefix start with
`-rho B_phys >= rho b0 p^2` and later reach a physical point with `p^2 R_phys >= rho K/d`. Then for
`p <= p1` (masses only) and every `d` in `(0, d0]`, `d0 = rho b0/14`, the image orbit traverses
`[2d, 5d]` in the centred `t`, and H44 with H5 exclude it; hence such a prefix does not exist, whenever
J-conj holds at that `d`. The pullback adds no condition linking `d` and `p`.

**Corollary (k4 transport).** With the definition, section-shift, rows, covariance and monotonicity
lemmas, and T-H3, T-H4: H3 and H4 see no physical `C_old`; physical information enters only through the
final pointwise/window conclusions (`v_old = v_new + O(p^5)` at sections) and the two energy endpoints
of the traverse. Conditional on the ten joins, this is the transport content of k4.

## 2. Proof of Lemma T-H3, with the citation fix

This is the content of r3-k4-cnew-h3-transfer sections 2 to 5, restated with the corrected constant.
The scalar steps are rechecked in the program.

**(C1new), (C2new).** By J-H3avg, `|D0 C*| <= M1 p^4` and `|D0 phi_new - (C* - sigma p)| <= M2 p^3`.
At two sections `|R| <= K_R p^12` (J-H3rem), so
`|D0 C_new - D0 C*| <= 2 K_R p^12/(2 pi a0 p^3) = (K_R/(pi a0)) p^9 <= eta p^4` once
`K_R p^5 <= pi a0 eta`; and `|C_new - C*| = |R| <= K_R p^12 <= eta p^3` once `K_R p^9 <= eta`. Add.
Both requirements are on the exponent `12` alone, never on the name of the constant (program
`C2_transfers_with_an_arbitrarily_small_eta`, `the_remainder_R_appears_only_as_a_power_of_p`). This is
where the H3 leaf's "S-rem"/"K0" is corrected to the definition leaf's "**S-H**"/"`K_R`".

**(C1old).** By J-H3shift, at the two physical sections bounding a circuit
`C_old - C_new = k W^3 p^7 cos 2 lam_i (1 + O(p)) + O(p^8)`, `k = 3 nu sqrt K/8`. Divide by
`Delta = 2 pi a0 p^3` and use `a0 sqrt K = 3 gamma/4`:

    D0 C_old - D0 C_new = (nu K/(4 pi gamma)) W^3 [cos 2 lam_1 - cos 2 lam_0] p^4 + O(p^5).

Its size is at most `(nu K/(2 pi gamma)) W^3 p^4 <= (nu K (1 + A1)^3/(2 pi gamma)) p^4` since
`W = 1 + X <= 1 + A1`. Add to (C1new) (program `C1_transfers_additively_with_the_named_constant`; the
identity `Kd/(pi a0) = nu K (1 + A1)^3/(2 pi gamma)` is exact).

**(H33new).** h331 sections 2 to 4 with `C = C_new`, `phi = phi_new`, `v = v_new`. Step (a) uses the
exact algebra `C = c S + (S^2 - 1)/(2 rho H)` in new coordinates (`L o Phi = L`); step (b) uses the
**size** of `D0 C_new` only to get Lipschitz `v_new` in `s` with constant `M'`; step (c) is the `phi`
slope with `c1' = M2 + eta`. The alignment moves into new coordinates at cost `Kf p^6` (J-H3dir),
absorbed into `c1' = M2 + 2 eta`. Case B is excluded by the explicit thresholds (program
`case_B_is_excluded_by_explicit_thresholds`, `final_bound_in_lambda`). No sign, no fattened row, no
`Lambda X Y1` enters.

**(H33old).** By J-H3shift, at a physical section `|v_old - v_new| <= (Kd + eta) p^5`, with `v_new` at
the partner section. From (H33new), `v_new^2 <= B`, so `|v_new| <= b0 = sqrt B`, and
`v_old^2 <= B + 2 b0 (Kd + eta) p^5 + (Kd + eta)^2 p^10 <= B + 2 M' eta lambda p` once
`p^4 (2 b0 (Kd + eta) + (Kd + eta)^2 p^5) <= 2 M' eta lambda` (program
`H33new_and_the_physical_pullback_with_the_p5_shift`). So h331's statement for the physical `v` keeps
its form, with `c1` replaced by `c1' + eta`.

(C2) for the physical pair `(C_old, phi_old)` would also need PHI_SHIFT (`phi_old - phi_new = O(p^6)` at
sections, which is `O(p^3)` in `D0`, a constant change to `M2`, not an `eta`); H33 does not need it,
because it runs in new coordinates. This is H-ROUND3 k4's "the H3 transfer is fixed-`d`": `M1, M2`
depend on `eps(d)`.

## 3. Proof of Lemma T-H4, and the two ends

This is r3-k4-cnew-h4-pullback sections 2 to 5, rechecked.

**Energy identity (shown).** Write the energy in the new coordinates as in note 185 (1):
`E = -1/(2 I^2) + rho B + U + F`, `U = -<Psi> + O(p^12 xi^3)`. The physical outer energy at the same
moment is `B_phys = B(Phi(z)) = B(z) + beta`. Put `D = [-1/(2 I^2) - E]/p^2`. Then exactly (program
`energy_identity_links_new_t_and_physical_B`)

    D = -rho B_phys/p^2 + rho beta/p^2 + <Psi>/p^2 - (O(p^12 xi^3) + F)/p^2.

With the centred action `t = (I - I_inf)/p^2`, `I_inf = (-2E)^(-1/2)`, exactly `D = g t`,
`g = (I + I_inf)/(2 I^2 I_inf^2)`, `3/4 <= g <= 5/4`. This is note 185 (2). **No `||Phi - id||`
enters, only `beta`.**

**`beta` (shown).** In the exterior chart `B = p^2 (|zeta|^2/2 - K xi)`, so
`beta/p^2 = zeta.dzeta + |dzeta|^2/2 - K dxi`, bounded by `|zeta| a + a/2 + K b` for `|dzeta| <= a`,
`|dxi| <= b`. With J-xi, `a = O(p^7 xi^4)`, `b = O(p^7 xi^5)`, so `rho beta/p^2 = O(p^7 xi^4)`.

**Error bound (shown).** Total, for `0 < p, xi <= 1` (program `the_error_in_the_link_is_at_most_A_xi3`):

    | D - (-rho B_phys/p^2) | <= A xi^3,    A = C p^4,    C from the masses only.

**J-tide (by hand).** `Psi` is the tidal potential. Its quadrupole is a fixed multiple of `r^2/R^3`
times a bounded angular factor, with `r` bounded on the safe prefix; `1/R^3 = p^6 xi^3`. Each higher
multipole has one more factor `r/R = r p^2 xi`. So `|<Psi>| <= C_Psi p^6 xi^3` and `<Psi>/p^2` has
`p^4 xi^3`. This is the largest term in the error bound.

**The two hit tests (shown for every case, given the error bound).**

- **(L) low end, at a remote point.** Take a physical point with `rho K xi_ph <= d`, `xi_ph = 1/(p^2 R_phys)`
  (J-far). There `-rho B_phys/p^2 <= rho K xi_ph <= d`; the new `xi <= 2 xi_ph`. If `A xi^2 <= rho K/4`
  (a bound on `p` free of `d`), then `A xi^3 <= d/2`, `D <= 3d/2` and `t <= 2d` (program
  `low_end_test_is_free_of_d`).
- **(H) high end, at the start.** Note 184's hypothesis is `-rho B_phys >= rho b0 p^2` at the start,
  `b0` fixed. If `A xi_max^3 <= rho b0/2` (again free of `d`) and `14 d <= rho b0` (that is, `d <= d0`),
  then `D >= 7d` and `t >= 5d` (program `high_end_test_is_free_of_d`).

So the traverse exists in `t` for every `d` in `(0, d0]` and every `p <= p1`, with `p1` from the masses
only. For `d = p^s` this is every `s > 0`; with note 185's `F` exponentially small, also every
`d >= exp(-a/p^3)`. **This is why the pullback puts no ceiling on `d`.**

## 4. The image orbit satisfies the new-coordinate H41-H44/H5 statements

Read from note 184 sections 1 and 5 and from h44. In the new coordinates the steps are: tube entry (A1
to A5, owed to H3), shadow, hit test C2 (`t_0 >= 4.9 d`, `t_n <= 2.1 d` at nodes), and the topological
contradiction. All are statements about the image orbit `z(t) = Phi^-1(x(t))`, which is an **exact**
orbit of the transformed Hamiltonian. `Phi` is canonical, so nothing is approximate, and the section
shift is not used: the sections are those of the new flow.

- **Nodes are sections of the new flow.** The traverse is chosen in `t` itself (section 3): the last
  time `t = 5d` before the first time `t = 2d`. `t` is continuous along the image orbit (J-xi). So the
  nodes need no pullback; only the two ends do, and those are (H) and (L) above.
- **H44 shadow and crossing, H5 contradiction.** h44 needs S1 to S5, R, C1, C2; h5 needs Z1 to Z6 and
  P1 to P5. Every one of these is a statement about the map and the orbit **in the new coordinates**.
  This is J-conj; it is exactly H64 and G6c, not the pullback.
- **A1.** h44's A1 (the weighted neighbourhood `m_j <= rho`) is owed to H3. Its delivery for every
  admitted `d` is J-A1w, section 5.

## 5. The blocking step: the weighted A1 neighbourhood for every admitted d

The task asks to "use the centered-band rates and drift bounds to deliver the weighted A1 neighbourhood
for every admitted `d`, not merely fixed `d`". Here is exactly how far the leaves reach.

**What is delivered for every fixed `d`.** h323 proves, for fixed `r` then `d <= d_U = min(r/200,
rho K/30, d0)` then `p < p*(d, r)`, that the central traverse lies in `U(r)` (its `|u1|, |u2|, |v| < r`,
`dist(phi, pi Z) < r`), with the constants `M1, M2` of h332 allowed to depend on `d` freely (h323 section
2, "Uniformity in d of leading coefficients is not used"). The per-circuit drift bounds are h323 J3
(`|t_{n+1} - t_n| <= C1(d) p^7`) and h332 section 3 (the variation of `Lambda` per circuit). So at each
fixed `d` the H3 input is available, and p may be taken as small as needed.

**Why a single d-uniform weighted ball is not delivered.** Two independent gaps:

1. **h332's constants are not d-uniform.** h332 section 1 states its `M1, M2` depend on `eps(d)` through
   `1/sqrt 6 <= |A| <= 1 - eps(d)`, and blow up as `|A| -> 1` (`W -> 0`). Only the leading coefficients
   are d-free (h332 section 1(c)). If `M1 >= c/W` and `W <= eps` then `M1 >= c/eps`, unbounded as
   `eps -> 0` (program `h332_constants_are_not_d_uniform`). So an A1 ball whose radius was chosen once
   for all `d` cannot be assembled from the stated h332 bounds.
2. **The weight/coupling product condition is unshown.** h44 section 5 needs a weight `w` with
   `w >= 24 b_sf/a` and `w b_fs <= a/24`, `a = kappa p^5`. Such a `w` exists exactly when
   `576 b_fs b_sf <= a^2` (program `weight_condition_is_a_product_condition`). With `b_sf` of order one
   this needs the upper-right block `b_fs = O(p^10)`. Note 184 says only "zero to leading order" and a
   *fixed* weight, so this product condition is **not** shown. h44 join J2 is exactly this gap.

**What would close it.** Either (a) a d-uniform bound on h332's `M1, M2` (equivalently, a proof that the
constants stay bounded as `|A| -> 1`, i.e. `W` bounded below on the band — note 184's `|A| < 1` is not
such a bound), or (b) a return-map statement in the unweighted norm that removes the need for the
weight altogether (h44 section 5 remark: if the map is `v' = D v + r(x,v)` in the unweighted basis with
`C^1` norm `O(p^12)`, then `b_fs b_sf = O(p^24) <= a^2/576`). Neither is proved. This is the same
obstruction as H-ROUND2 G6c's S4 ("the graph construction uniform in `d`") and H-ROUND3 k4's
"the H3 transfer is fixed-`d`".

**Honest reading.** The H3 input **is** usable on the shrinking band in the sense of h323's quantifier
order (`r`, then `d`, then `p`): for each admitted `d` and small `p` there is a neighbourhood, and the
H33 conclusion holds there with h332's `d`-dependent constants. What is not delivered is the single
weighted A1 ball that H44 wants to be supplied by H3 on the whole prefix uniformly in `d` — that needs
(a) or (b) above. The assembly therefore keeps J-A1w open and does not claim closure for the shrinking
band.

## 6. No physical quantity is compared with the p^M tube (class C)

The `p^M` tube of H44 has radius `2 p^M`, `M > 12`, in the weighted normal coordinates of note 184
section 3. A physical shift is: in `v = (C - sigma p)/p^2`, `p^5` at sections and `p^4` between
(section-shift (6.1)); in `C`, `p^7` at sections and `p^6` between. For `M > 12` and small `p`,
`p^M < p^5 <= p^4 < p^6 < p^7` (program `no_physical_shift_meets_the_pM_tube`). So **no physical shift
meets the tube**: it is smaller than every physical discrepancy. The comparison "physical data against
the `p^M` tube" is therefore impossible to close by a shift estimate, and it is never made.

Where physical data does enter, it does so only as a **conclusion**, not as an input to the tube:
`v_old = v_new + O(p^5)` at sections (section 2, H33old) is a pointwise relation carried **after** the
barrier argument, and the two energy endpoints (H), (L) are pulled back through the energy identity
(section 3), whose error is `O(p^4 xi^3)`, small **at the two ends** (xi of order `d` at the remote
point, `xi_max` at the start). This is the audit leaf's class-C rewrite: "the actual base orbit" of
h5-graph-crossing Z1, Z2 is the true orbit written in the coordinates of (1); the `p^M` tube stays in
those coordinates.

## 7. Reopening the class A/B/C consumers

The audit leaf [r3-k4-cnew-audit-uses](r3-k4-cnew-audit-uses.md) classifies every consumer. Reopening
them against the assembled transfers:

| Class | Consumers | Verdict after this assembly |
|---|---|---|
| **A** (uses `\|D0 C\| <= M p^4` or `\|D0 phi - (C - sigma p)\| <= M' p^3`, or a bound/limit of `v`) | h331, h332, h322, h64 L4/S3, r2-g2-family-constants, r2-g6c-h63-F-perturbation, d1-d3 | **Closed by T-H3**, conditional on J-H3avg/rem/shift/dir/j23. The conclusion carries to the physical `v` with `O(p^5)` (lemma T-H3, H33old). No R1 needed for class A (audit leaf section 2). |
| **B** (uses the refined row `D0 C = p^4 [Lambda X Y1 + O(p)]`, the slow pair, or the gap `kappa p^5`) | h41-averaged, h41-graph-transform, h44 both, h5 three, h24 both, r2-g6c-h62-return-rows, h63 twist Claim B, r2-g2-corrected-interface, p0-ledger, graph-transform, joint-regime, h64-width-exponent | **Label-only.** Every such leaf derives its rows from the inner-averaged `<Psi>`, i.e. in the coordinates of (1), so its rows are already rows of `C_new`. The refutation hits only the reading "`C` is the physical `C_old`". No computation changes. Conditional on the same joins plus the per-circuit-monotone and rows lemmas. |
| **C** (uses a pointwise value of `v` or the state as physical data) | h5-graph-crossing Z1, Z2; h44/h5 hit tests; h64 `N_delta0` (harmless) | **Closed by T-H4**, conditional on J-xi, J-tide, J-conj, J-far. The physical orbit enters only at the two traverse ends (section 3); the `p^M` tube is never compared with a physical shift (section 6). `N_delta0` has fixed radius, so the shifts vanish. |

No class-A, class-B or class-C consumer compares a physical quantity with the `p^M` tube. Class C is
the only one where a physical value would be wanted, and it is handled by route B (two ends only).

## 8. What remains (strictly smaller statements)

1. **J-H3avg.** Confirm h332 J1 to J5 are read in the coordinates of (1). Section 2 of h3-transfer
   shows Reading 2 contradicts the section-shift leaf, so only the J2-for-mean-potential confirmation
   remains.
2. **J-H3rem.** `||R||_{C^k} <= K_R p^12` (definition leaf, sorry S-H). Any `|R| = o(p^7)` would do.
3. **J-H3shift.** Section-shift (5.1), its five sorries. (H33old) needs only `|C_old - C_new| = o(p^3)`
   at sections; the named `p^7` is far more.
4. **J-H3dir.** `|c_new - c_old| = O(p^2)` and `|phi_new - phi_old| = o(1)` at sections. Note 184 claims
   `O_d(p^6)` without proof. (Section-shift section 4 gives the frame part.)
5. **J-H3j23.** As in h331: hand arguments of note 184.
6. **J-xi, J-tide.** The exterior-chart change and the multipole bound, in `xi`-weighted form.
7. **J-conj.** H64 and G6c, i.e. H41 to H44 and H5 in the new coordinates; the graph and circle
   existence are separate H41-H43 obligations.
8. **J-far.** A hypothesis, not a cost.
9. **J-A1w.** The weighted A1 neighbourhood for every admitted `d` (section 5). The blocking step.
10. **Bookkeeping.** Record that the definition leaf's `D0 C_new = p^4[T + pT_1 + ...]` with remainder
    `O(p^9)` should read `D0 R`; the row is `p^4[T + O(p)]`. `hamilton-rows` is a checker gap (header
    and checker), not merely conditional. The `r2-g5-label-covariance` sorry is conditional on the w-sign
    derivation given J1/J2/J3, not independently open.

## Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-transfer-two-ends.chem.py`: 13 theorems, 1 resting on
sorry (the assembled theorem, with 10 named sorries), 11 resting on assumptions. `--sorries` lists
exactly J-H3avg, J-H3rem, J-H3shift, J-H3dir, J-H3j23, J-xi, J-tide, J-conj, J-far, J-A1w. All 12
scalar theorems pass. `ruff format` was applied to this leaf's program only; the remaining ruff
findings are long lines and match the sibling `r3-k4-cnew-*.chem.py` files (the final judge runs the
full-repo checks). `--sorries` on `general_theorem.chem.py` was **not** run: this leaf edits no file
that program imports. No float run was used. The program checks integer powers of `p` and exact
rationals only. Only this file and its program were written; no other file was edited.
