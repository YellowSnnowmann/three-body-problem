# c2: source check of the GMPS obligations U and LS

This note checks whether Guardia–Martín–Paradela–Seara (GMPS) discharge the two joins `U` and
`LS` that `c2-m1-a2`, `a3`, `a4`, `c4`, `c5-s2tail-A1` (J-G), `b4-m1-margin-b1` and `b3` rest on.
It edits no other file. Every claim below is from reading the paper; no float run decides anything.
Verdicts are at the end of each part and in section 6.

## 0. The paper, and where it is

- **Guardia, Martín, Paradela, Seara, "Hyperbolic dynamics and oscillatory motions in the 3 Body
  Problem", arXiv:2207.14351v1 [math.DS], 28 Jul 2022, 107 pages.**
- Local copy read: `three_bodies/leaves/sources/gmps/2207.14351v1.pdf`, sha256
  `bc0df8b3a54a2ff26c5f8f3addae967ef5950b28d6a8f33bc6fdf943a8105262`, and its `pdftotext -layout`
  companion `2207.14351v1.txt`. Page numbers below are article pages of the PDF.
- Sections read in full for this note: 1.1, 2.1–2.4, 3.1–3.2, 4.1, 4.2, 4.3, 5.1–5.2, 6.1–6.2,
  7.1–7.5, 9.1, 9.2 (opening), 10.1–10.3, 11, 12.1, 12.2, 12.3–12.4 (opening). The reading table
  is section 5.
- The file `c2-m1-a6-gmps-uniform-control-and-symbol-size.md` does **not** exist in this worktree.
  The lemma statement is taken from `CORE-c2-m1.md` §6, which is the same text. The two working
  leaves are `b4-m1-margin-b1` (U) and `b4-m1-margin-b2` (LS); both were read.
- Internal sources GMPS cites: [LS80a], [GMS16], [GK12], [Wig90], [BFdlLM07]. Not read here.
  Nothing below rests on them beyond GMPS resting on them.

## 1. The dictionary, once, with page numbers

GMPS scales the Jacobi variables (p.14, after (6)): with `1/µ1 = 1/m0 + 1/m1` and
`1/µ2 = 1/(m0+m1) + 1/m2`,

    ρ = (1/(µ1 m0 m1)) ρ̃,   r = (1/(µ2 m2 (m0+m1))) r̃,
    ν = µ1 m0 m1 / (µ2 m2 (m0+m1)),   κ := µ2 m2 (m0+m1) = µ2^2 M.

So `ρ = |Q1|` is the physical pair distance, `r = |Q2|` the physical far distance, and
`ρ̃ = µ1 m0 m1 ρ`, `r̃ = κ r`. GMPS fix `E = −ν/(2L0²) < 0`, `L0 ∈ [1/2,2]` (p.14–16),
`G0 = Θ − L0 + η0 ξ0` (p.32, (72)). Poincaré variables `η = √(L−Γ)e^{iφ}`, `ξ = η̄` (p.15, (15));
`e² = 1 − Γ²/L²` (p.14, (10)); `ρ̃ = L²(1 − e cos E)` (p.15, (11)); `e² = N(2L−N)/L²`, `N=|η|²`
(p.16). The far Kepler Hamiltonian is `ỹ²/2 + G²/(2r̃²) − 1/r̃` (p.15, (14)); the coupling is
`W̃ = O(ρ̃²/r̃³)` (p.15, §3.2). The set `X` is the invariant set of Theorem 1.4 (p.4), built from
the return map `P^M`; on the section it is `X ⊂ Q²_δ` in the coordinates `(p,τ,φ,J)` of (65) with
`(φ,J) ∈ R` (51) (p.24, p.29–31). The symbol is `ω = h(x)`, `h∘F = σ∘h` (Theorem 6.1, p.31).
Units: `G = 1`, planar, `m0 ≠ m1`. Equal inner masses are not covered by any theorem used here.

## 2. The obligation U, exactly

From `CORE-c2-m1.md` §6 and `b4-m1-margin-b1` §1:

> **(U).** Let `m0 ≠ m1`, `m2 > 0`, `L0 ∈ [1/2,2]`, and `X` be the set of Theorem 1.4. There are
> `0 < c1 ≤ c2` and `Θ_U`, depending only on the masses and `L0`, such that for **every orbit of
> `X` and all real `t`**:
> `c1 L0² ≤ |q0(t) − q1(t)| ≤ c2 L0²` and `|Q(t)| ≥ 2 |q0(t) − q1(t)|`,
> where `Q = q2 − (m0 q0 + m1 q1)/(m0+m1)`, `q = q1 − q0`.
> In scaled units: `c1 L0² ≤ ρ̃(t) ≤ c2 L0²` and `r̃(t) ≥ 2κ ρ̃(t)/(µ1 m0 m1)`.

### 2.1 What GMPS give toward U

1. **The pair variables stay bounded.** The scattering maps are defined on
   `D̃ = D_{ρΘ^{−3/2}}(0,0) \ D_{ρΘ^{−2}}(η_bad,η_bad)` (44), p.22. Theorem 4.7 (p.24) gives the
   change `Υ` and the rectangle `R` (51), compact in `(φ,J)`. On a local passage, Theorem 5.4(1)
   (p.27) gives `|z1−z0| ≤ 2^{-N} a^{N(1+Ca)} q^{N(1−3Ca)}`, and on a global passage the
   z-variable changes by the scattering map `Ŝ_i`, which fixes the ball of radius `ρΘ^{−3/2}`
   (Prop. 4.6 (49), p.24; (62), p.29). So at returns and along the legs `|η|,|ξ| = O(Θ^{−3/2})`.
   With (10),(15) this gives `e ≤ 1/4` for `Θ ≥ Θ_e`.
2. **The pair action is slaved on the local chart.** Section 5.1 (p.25) restricts to the energy
   level and obtains exactly
   `L = L0 + (x²−y²)/(2ν) + O2(x²,y²)`, with `(x,y)` the McGehee variables. Theorem 5.2 (p.26)
   gives `x = q + p + O2(q,p)`. On the local passage Lemma 11.1 (203)–(204) (p.77) gives
   `q ≤ a`, `p ≤ a`; on `Σ2 = {q=a}` one has `p ∈ (0,δ)`. Hence `x,y = O(a+δ)` and
   `L = L0 + O((a+δ)²)` **on the local passage**.
3. **Pair size from action and eccentricity.** (11) gives `L²(1−e) ≤ ρ̃ ≤ L²(1+e)` (p.15).
4. **Far distance on the invariant manifolds.** Lemma 4.1 (p.17), (23)–(24), and the change of
   variables (30) (p.18), (71) (p.32), give on the unperturbed homoclinic, and on the graph
   parametrized invariant manifolds wherever (30) applies,
   `r̃ = G0² r̂_h(u)`, `r̂_h(u) = r0(τ(u)) = (τ²+1)/2 ≥ 1/2`.
   So `r̃ ≥ G0²/2 ≈ Θ²/2` on those manifolds, with `u = 0` the unperturbed pericentre.

### 2.2 Why (U) is not licensed

Steps 1–3 give the pair half **only on the local passage**, and step 4 gives the far floor **only
where (30) applies**. Neither reaches the actual orbit on the global leg at the pericentre.

- **The real graph domain excludes a fixed interval around `u=0`.** The graph parameterizations
  (80) are obtained on `D^s_{κ,δ}×T` (81), p.34, and extended in §7.5 to the common domain
  `D_{κ,δ}` (115), p.44. For real `v`, (115) is the bounded interval

      ((1/6−δ)/tan β2,  (1/3−κG0^{−3})/tan β1),

  with `δ ∈ (0,1/12)`, so its lower endpoint is a positive constant **independent of `G0`**. It
  excludes a whole fixed neighbourhood of `v=0`, not merely the point. GMPS say so explicitly:
  §7.2, p.34: "The graph parameterizations (80) are not defined in a neighborhood of `u = 0`
  since the symplectic transformation (71) is not well defined at `u = 0`." §7.5, p.43: "it is
  not possible to extend these parameterizations to a common domain containing a real interval
  (see (71))." And §4.2, p.20–21: "They fail to exist at `u = 0`."
- **The unprotected region is exactly the closest approach.** Since `r̃ = G0² r̂_h(u)` and
  `r̂_h` has its unique minimum `1/2` at `u=0`, the excluded `u`-interval is a fixed relative
  neighbourhood of the far body's unperturbed pericentre. The perturbed orbit can leave the
  region covered by (30) precisely there. No estimate in sections 5, 7, 9, 10, 11 or 12 controls
  the perturbed far distance on that interval.
- **The only orbit-level sentence is an upper bound.** After Theorem 6.3, p.31–32, GMPS say a
  bounded symbol sequence gives "the orbit keeps visiting for all forward and backward times a
  fixed neighborhood of the homoclinic channel (which is 'uniformly far' from infinity)". This
  bounds `r̃` **above** (the channel is far from the infinity manifold); it does not bound `r̃`
  below, i.e. it does not keep the far body away from the pair.
- **The global map controls endpoints, not the trajectory.** `Ψ_{glob,i}` is defined by the flow
  between `Σ2` and `Σ1` along the channel and its expression (62), p.29, gives the image
  coordinates `(q1,σ1,z1) = (τν1^i(z)(1+O(p,τ)), pν2^i(z)(1+O(p,τ)), Ŝ_i(z)+O(p,τ))`. It does
  not give a lower bound on `r̃` along the intermediate trajectory. The same is true of the
  differential estimates of §12.1 and the cone-field estimates of §12.4.

**The precise missing statement.** A sufficient hypothesis is `b4-m1-margin-b1`'s (J-CA) /
`b4-s2-tail-b4-algebraic-gmps-complete-source`'s (J-PAR): there is `c > 0`, depending only on the
masses and `L0`, such that for every orbit of `X` and all real `t`, `r̃(t) ≥ c Θ²`; equivalently
the far body's monopole energy obeys `|h_o(t)| ≤ C/Θ²`. Sufficiency: at the pericentre the outer
eccentricity satisfies `e_o² = 1 + 2h_oG²` (GMPS (20), (28)), so `|2h_oG²| ≤ 8` gives
`r_p = G²/(1+e_o) ≥ G²/4 ≥ Θ²/16`. The paper prints neither the hypothesis nor any weaker floor
(any `r̃ ≥ cL0²` uniform in the orbit would already give the nearest-pair half; none is printed).
Without it both halves of U remain citations conditional on an unproved estimate.

**Endpoint and exceptional cases.**

- `u=0` and the fixed `u`-gap around it: the exceptional case, and the gap.
- `u → ±∞`: the far distance is unbounded there; harmless for a lower bound.
- `L0 = 1/2` and `L0 = 2`: allowed by every GMPS theorem used; only the existential `Θ*`
  depends on `L0`. No endpoint issue.
- `Θ = Θ_U`: all thresholds (`Θ*`, `ρ*`, `%`, `κ̃_0`, `κ̃`, `δ`, `a`, `ρ`, `M`) are existential;
  U holds for `Θ ≥ Θ_U`. No numeric threshold is printed (`c2-m1-a5`).
- The excluded ball `D_{ρΘ^{−2}}(η_bad,η_bad)` (44), p.22: `X` lies in the complement; U/LS are
  stated for `X`, so this is consistent. It is not an exceptional orbit of `X`.
- `m0 = m1`: not covered by Theorem 1.3, 1.4 or 4.5. U as stated has `m0 ≠ m1`; nothing here
  covers equal inner masses.
- `m2 > 0` arbitrary: `ν,κ,Θ*` depend on `m2`; existential only.
- `t ∈ R`: GMPS state the construction at returns on the section; passing to all real `t` is a
  continuity/compactness step that is sound on the controlled legs and is exactly what is missing
  on the uncontrolled pericentre leg.

### 2.3 Verdict U

**U is NOT discharged by GMPS.** The paper gives a compact pair at returns and a far floor on the
graph-parametrized invariant manifolds, but the perturbative control of the perturbed invariant
manifolds stops on a fixed real `u`-interval around the far body's unperturbed pericentre
(`D_{κ,δ}` (115), p.44; §7.2 p.34; §7.5 p.43), and the only orbit-level statement (p.31–32) bounds
`r̃` above. The sufficient missing estimate is (J-CA): `r̃(t) ≥ cΘ²` for all `t` and all orbits of
`X` (equivalently `|h_o| ≤ C/Θ²`). Nothing is weakened by recording U as conditional on (J-CA).
`b4-m1-margin-b1`'s corrected reading is right; `a2`, `a3`, `a4`, `c4` and `c5-s2tail-A1` (J-G) as
written over-claim when they treat U as a GMPS join.

## 3. The obligation LS, exactly

From `CORE-c2-m1.md` §6 and `b4-m1-margin-b2` §2:

> **(LS).** There are increasing functions `r_−, r_+ : N → (0,∞)` with `r_−(w) → ∞` such that the
> far-body apocentre on the `k`-th return of an orbit of `X` with symbol sequence `ω` lies in
> `[r_−(ω_k), r_+(ω_k)]`.

**What "apocentre" must mean.** Under GMPS, the far body also recedes asymptotically to infinity
along the invariant manifolds (`r̃ = G0² r̂_h(u) → ∞` as `u → ±∞`, Lemma 4.1 (24), p.17). The
maximum of `r̃` over a whole return would therefore be `+∞` and LS would be false. The only
faithful reading is `b4-m1-margin-b2`'s definition: `A_k = max R` on the **last local passage**
`I_k` that ends at `F^k(x)`, `R = r̃/κ`. On that passage `r̃ = 2/x²` has a finite maximum. LS is
checked below for this reading only.

### 3.1 The GMPS statement that discharges the lower half

Fix `N > 10` in (55) and `0 < a ≤ ρ`, `δ ∈ (0,a/2)`, with `Cρ < 3/5` (Theorem 5.4, p.27);
`Λ^− = {p=a, 0<q<δ}`, `Λ^+ = {q=a, 0<p<δ^{1−Ca}}` (57), p.27.

**Lemma 11.1 (p.76–77).** In the time `s` with `dt/ds = (q+p)^{−3}`:

- (203)–(204): `q0 e^{(1−Cρ)s} ≤ q(s) ≤ q0 e^{(1+Cρ)s}` and
  `a e^{−(1+Cρ)s} ≤ p(s) ≤ a e^{−(1−Cρ)s}`.
- (209): exit time to `q=a` satisfies `log(a/q0)/(1+Ca) ≤ s* ≤ log(a/q0)/(1−Ca)`.
- (202): `q0^{1+Ca} ≤ p_1 ≤ q0^{1−Ca}`.

Let `q0` be the entry on `Σ1` and `p_1 = p_k` the exit on `Σ2`. On `I_k`, `x = q+p+O2(q,p)`
(Theorem 5.2, p.26) and `r̃ = 2/x²` (§5.1, p.25). By AM–GM `x² ≥ 4qp`, and at the dip `q=p`
(which occurs because `q0 < a = p0` and `a = q_exit > p_1`) `x² = 4qp`. Bounds on `qp` from
(203)–(204) and (209) give, with `β = 2Cρ/(1−Ca)` and `c_a = Ca`,

    (1/(2a q0)) (q0/a)^β  ≤  A_k/κ  ≤  (1/(2a q0)) (a/q0)^β,

up to the `O2` factors, which fold into the two constants. Choosing `ρ` so small that `β < 1`
is legitimate: `ρ` is existentially chosen in Theorem 5.4 ("there exists `0 < ρ < 1`"), the
relative error is `Cρ`, and `Cρ < 1/3` already gives `β < 1`; the printed `Cρ < 3/5` alone would
not. This is a choice of the free small parameter, not a new hypothesis on the orbit.

Combining with (202), `q0 ∈ [p_k^{1/(1−Ca)}, p_k^{1/(1+Ca)}]`, so both halves are powers of `p_k`.
Then `p_k ∈ [h^−_{1,ω_k}, h^+_{1,ω_k}]` by the definition of the strip `H_{ω_k}` (Prop. 6.4,
p.31; Theorem 6.1, p.31; `F^k(x) ∈ H_{ω_k}`). Therefore, for explicit `c_± > 0` and `θ_± > 0`,

    κ c_− q0^{−θ_−} ≤ A_k ≤ κ c_+ q0^{−θ_+},
    r_−(w) := κ c_− (h^+_{1,w})^{−θ_−},   r_+(w) := κ c_+ (h^−_{1,w})^{−θ_+}.

`r_−(w) → ∞` because Prop. 6.4 states `h^+_{1,n} → 0` uniformly as `n → ∞`. Replacing `r_−` by
`w ↦ inf_{m≥n} r_−(m)` makes it increasing; this is elementary. This is the content LS needs.

**Correction to an earlier reading.** The symbol–`τ` relation (243), p.88,
`T̃(τ,z1) ≳ τ^{−3/2+Ca}`, is **not** needed for LS. Prop. 6.4 already states directly that the
strip edges `h^±_{1,n}` tend to zero; the symbol *is* the strip index `n`. (243) is only a lead
for an explicit rate in `n`, which GMPS do not state.

### 3.2 Caveats, endpoints, and the upper half

1. **The upper bound `r_+` is not licensed.** Prop. 6.4 prints `h^±_{1,n} → 0` and calls the `H_n`
   horizontal rectangles, so for each fixed `n` and each base point `(τ,φ)` one has
   `h^−_{1,n}(τ,φ) > 0`; but it does **not** print a uniform positive lower bound
   `inf_{τ,φ} h^−_{1,n}(τ,φ) > 0` over the strip base. If some strip met `{p=0}`, then
   `r_+(w) = +∞` for that `w`. Hence LS as literally stated (finite `r_+ : N → (0,∞)`) is not
   fully discharged. The lower bound `r_− → ∞`, which is what `c2-m1-a2`'s `(c′)` uses, is
   unaffected. State `r_+` as possibly `+∞`; do not claim a finite two-sided bound.
2. **`β < 1` is a choice of `ρ`.** See §3.1. It is the one place `b2` uses more smallness than
   the printed `Cρ < 3/5`; it is legitimate because `ρ` is free.
3. **`r_∓` depend on the symbol `w`, not on `n`.** Prop. 6.4's proof gives `O(δ)`, `O(κ̃)`,
   `O(1)` bounds independent of `n`; LS needs only `r_−(w) → ∞` as `w → ∞`, not an `n`-rate.
4. **Endpoint: bounded symbols.** A bounded symbol sequence gives a bounded orbit; the
   corresponding `r_−(w)` is finite. LS asserts the two-sided bound for the given `w`, which is
   fine. The apocentre `A_k` is finite for every finite `k` because the local passage is finite.
5. **Endpoint: the dip.** It exists because `0<q0<δ<a/2` and `0<p_1<δ^{1−Ca}<a`, so `q−p` changes
   sign. No degenerate passage occurs for points of `X`.
6. **Equal inner masses.** GMPS require `m0 ≠ m1`. LS as stated also has `m0 ≠ m1`; nothing here
   covers `m0 = m1`.
7. **Turn identification.** `A_k` is the apocentre of the near-infinity local passage. That this
   is the repo's turn (`R'=0`, `R''<0`) is a hand join supplied by `c2-m1-a1`/`a2`, not by GMPS.

### 3.3 Verdict LS

**The lower half of LS (`r_− → ∞`) is discharged by GMPS**: Lemma 11.1 (202)–(204),(209), p.77,
and Proposition 6.4, p.31, with Theorem 6.1, p.31, give the two-sided power law and the strip
edges; `β < 1` is a free choice of `ρ`. **The literal upper half (finite `r_+`) is OPEN**: the
uniform positivity of `h^−_{1,n}` is not printed, so `r_+` may have to be `+∞`. This confirms
`b4-m1-margin-b2`/`b3` for the content they use.

## 4. Which leaves state U or LS, and what follows

- `c2-m1-a2` (lines 46–56): U and LS as joins. U needs (J-CA); LS's lower half licensed, upper
  half should be recorded as possibly `+∞`.
- `c2-m1-a3` (joins 2–3): `gmps_uniform_control` open conditional on (J-CA);
  `gmps_symbol_size` licensed for `r_− → ∞`.
- `c2-m1-a4` (J-sym, J-G): J-sym is the qualitative "symbol steers the excursion"; LS sharpens it.
  J-G is U and is not licensed.
- `c2-m1-c4` (J-a4): rests on a4, hence on U; not licensed.
- `c2-m1-b5` (T4 = J-G) and `c2-m1-a1` use the same U. Unchanged.
- `c5-s2tail-A1` (J-G, line 33): identical to U; not licensed.
- `b4-m1-margin-b1`: states U and names (J-CA). Correct; this note confirms it.
- `b4-m1-margin-b2`: states LS and extracts it from Lemma 11.1/Prop. 6.4. Correct for `r_−→`∞;
  its §9 already records the `h^−` caveat.
- `b4-m1-margin-b3`: cites U via b1 and LS via b2; consistent.

Equal inner masses: GMPS require `m0 ≠ m1` (Theorems 1.3, 1.4, 4.5). U and LS as stated cover
`m0 ≠ m1` only. Nothing in this note covers `m0 = m1`.

## 5. What was actually read

| Source | Status |
| --- | --- |
| GMPS §1.1 (Thms 1.3, 1.4, p.3–4) | read, all |
| GMPS §2.1–2.4 (Moser scheme, local/global maps, p.7–11) | read, all |
| GMPS §3.1–3.2 (scaling (5)–(8), p.13–15; Delaunay/Poincaré (9)–(20), p.14–16) | read, all |
| GMPS §4.1 (Lemma 4.1 and proof (23)–(29), p.17–18) | read, all |
| GMPS §4.2 (Prop 4.2, Thm 4.3 (30)–(41), Remark 4.4, p.18–21) | read, all |
| GMPS §4.3 (Thm 4.5 (44)–(48), Prop 4.6 (49)–(50), Thm 4.7 (51), p.22–25) | read, all |
| GMPS §5.1–5.2 (McGehee, (52)–(55), p.25–26; Thm 5.2, p.26; Thm 5.4, p.27–28) | read, all |
| GMPS §6.1–6.2 (return map (59)–(67), p.28–30; Prop 6.4, 6.5, Thm 6.1, 6.3, p.30–32) | read, all |
| GMPS §7.1–7.5 ((71)–(116), the `u=0` and non-extendability remarks, p.32–46) | read, all |
| GMPS §9.1 (scattering maps (152)–(161), p.62–65) | read, all |
| GMPS §9.2 (isolating block, p.65–68) | read, opening and block construction |
| GMPS §10.1–10.3 (Lemmas 10.1–10.5, (176)–(199), p.69–75) | read, all |
| GMPS §11 (Lemma 11.1, (200)–(209), p.76–77; Prop 11.2, Lemmas 11.3–11.5, p.78–83) | read, all |
| GMPS §12.1 (Lemma 12.1 (228)–(232), p.84–86) | read, all |
| GMPS §12.2 (Lemma 12.2, (240)–(253), Prop 6.4 proof, p.87–91) | read, all |
| GMPS §12.3–12.4 (Prop 12.4, cone fields, p.91–96) | read, opening and statements |
| `CORE-c2-m1`, `c2-gmps-u-ls-source-check`, `c2-m1-a2`, `b4-m1-margin-b1`, `b4-m1-margin-b2`, `b4-m1-margin-b3`, `c5-s2tail-A1` | read, relevant parts |
| [LS80a], [GMS16], [GK12], [Wig90], [BFdlLM07] (inside GMPS) | quoted, not read; nothing here rests on them beyond GMPS |

No float run decides any claim.

## 6. Verdicts in one line each

- **U: OPEN.** GMPS control the pair and the far body at the section and on the graph-parametrized
  invariant manifolds, but the real graph domain `D_{κ,δ}` (115), p.44, excludes a fixed interval
  around `u=0` (§7.2 p.34; §7.5 p.43), which is the unperturbed pericentre. The only orbit-level
  sentence (p.31–32) bounds `r̃` above. The missing statement is (J-CA):
  `r̃(t) ≥ cΘ²` for all orbits of `X` and all `t` (equivalently `|h_o| ≤ C/Θ²`).
- **LS: lower half DISCHARGED, upper half OPEN.** `r_−(w) → ∞` follows from Lemma 11.1 (p.77)
  and Proposition 6.4 (p.31), with `Cρ < 1/3` a free choice. A finite `r_+` needs a uniform
  positive lower bound on `h^−_{1,n}`, which the paper does not print; `r_+ = +∞` must be allowed.
- Overall: **OPEN**, because the U obligation and the literal two-sided LS are not fully
  justified by the paper. No `c2-gmps-u-ls-discharged` file is written: there is no full
  discharge to record, and LS's used lower half is already `b4-m1-margin-b2`'s program.
