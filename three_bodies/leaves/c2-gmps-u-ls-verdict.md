# c2: verdict on the GMPS obligations U and LS

**Verdict: OPEN.** The paper does not fully discharge either obligation as literally stated. U is
not discharged. LS's lower half (`r_− → ∞`) is discharged; its literal upper half (a finite
`r_+`) is not. This is one-agent work: it is not independent strict closure.

Paper read: Guardia–Martín–Paradela–Seara, arXiv:2207.14351v1, 107 pages, local copy at
`three_bodies/leaves/sources/gmps/2207.14351v1.pdf` and its `pdftotext -layout` companion. Page
numbers are article pages. The lemma file `c2-m1-a6-gmps-uniform-control-and-symbol-size.md` does
not exist in this worktree; the statement was taken from `CORE-c2-m1.md` §6.

## U: not discharged

**Obligation.** For every orbit of the GMPS set `X` (Theorem 1.4, p.4) and all real `t`,
`c1 L0² ≤ |q0−q1| ≤ c2 L0²` and `|Q| ≥ 2|q0−q1|`, with `c1,c2,Θ_U` depending only on the masses
and `L0`. Equivalently `c1 L0² ≤ ρ̃ ≤ c2 L0²` and `r̃ ≥ 2κρ̃/(µ1 m0 m1)`.

**What the paper gives.**

- The pair variables stay in the scattering domain: Theorem 4.5 (44), p.22; Theorem 4.7 (51),
  p.24; Theorem 5.4(1), p.27; Prop. 4.6 (49), p.24. This gives `|η|,|ξ| = O(Θ^{−3/2})` and
  `e ≤ 1/4` on the controlled legs.
- The pair action is slaved on the local McGehee chart: §5.1, p.25,
  `L = L0 + (x²−y²)/(2ν) + O2`, with `x = q+p+O2` (Theorem 5.2, p.26). Lemma 11.1 (203)–(204),
  p.77, gives `q,p ≤ a` on the local passage, so `L = L0 + O((a+δ)²)` there.
- The far distance on the graph-parametrized invariant manifolds is
  `r̃ = G0² r̂_h(u)`, `r̂_h(u) = (τ²+1)/2 ≥ 1/2` (Lemma 4.1 (23)–(24), p.17; (30), p.18; (71),
  p.32). So on those manifolds `r̃ ≥ G0²/2 ≈ Θ²/2`.

**The page-level gap.** The perturbative control stops on a fixed real `u`-interval around the
far body's unperturbed pericentre.

- The graph parameterizations (80) are defined on `D^s_{κ,δ}` (81), p.34, and extended in §7.5 to
  the common domain `D_{κ,δ}` (115), p.44. For real `v`, (115) is
  `((1/6−δ)/tan β2, (1/3−κG0^{−3})/tan β1)` with `δ ∈ (0,1/12)`: a bounded interval whose lower
  endpoint is a positive constant **independent of `G0`**. It excludes a whole fixed neighbourhood
  of `u=0`, not just the point.
- GMPS state the failure: §7.2, p.34 ("The graph parameterizations (80) are not defined in a
  neighborhood of `u = 0` since the symplectic transformation (71) is not well defined at
  `u = 0`"); §7.5, p.43 ("it is not possible to extend these parameterizations to a common domain
  containing a real interval (see (71))"); §4.2, p.20–21 ("They fail to exist at `u = 0`").
- Since `r̂_h` is minimal at `u=0`, the excluded interval is a fixed relative neighbourhood of the
  closest approach. No estimate in sections 5, 7, 9, 10, 11 or 12 controls the perturbed far
  distance there. The global map (62), p.29, controls the endpoint coordinates only; §12.1 and
  §12.4 control differentials and cones, not `r̃` along the trajectory.
- The only orbit-level sentence, after Theorem 6.3, p.31–32, bounds `r̃` **above**: the orbit stays
  in a fixed neighbourhood of the homoclinic channel, "uniformly far from infinity". It gives no
  lower bound, i.e. it does not keep the far body away from the pair.

**Sufficient missing statement (J-CA / J-PAR).** There is `c > 0`, depending only on the masses
and `L0`, such that for every orbit of `X` and all real `t`, `r̃(t) ≥ cΘ²`; equivalently the far
body's monopole energy obeys `|h_o(t)| ≤ C/Θ²`. This is enough: at pericentre the outer
eccentricity satisfies `e_o² = 1+2h_oG²` (GMPS (20), (28)), so `|2h_oG²| ≤ 8` gives
`r_p = G²/(1+e_o) ≥ G²/4 ≥ Θ²/16`. A weaker uniform floor `r̃ ≥ cL0²` would already give the
nearest-pair half; the paper prints neither. This confirms `b4-m1-margin-b1`'s corrected reading;
`a2`, `a3`, `a4`, `c4`, `c5-s2tail-A1` (J-G) over-claim if they treat U as a GMPS join.

**Endpoint, exceptional and equal-mass cases.** (i) `u=0` is the exceptional case and the gap; the
excluded interval is fixed in `u`, not shrinking with `Θ`. (ii) `u → ±∞` gives `r̃ → ∞`,
harmless. (iii) `L0 = 1/2` and `L0 = 2` are allowed; only the existential `Θ*` depends on `L0`.
(iv) `Θ = Θ_U` is existential; no numeric threshold is printed. (v) The removed ball
`D_{ρΘ^{−2}}(η_bad,η_bad)` (44), p.22, is excluded from `X`, so it is not an orbit of `X`.
(vi) `m0 = m1` is excluded by Theorems 1.3, 1.4 and 4.5; nothing here covers it. (vii) `m2 > 0` is
arbitrary but the thresholds depend on it. (viii) The passage from "at returns" to "all real `t`"
is exactly what fails at the uncontrolled pericentre.

## LS: lower half discharged, upper half open

**Obligation.** Increasing `r_−, r_+ : N → (0,∞)` with `r_−(w) → ∞`, such that the far-body
apocentre on the `k`-th return lies in `[r_−(ω_k), r_+(ω_k)]`.

**Definitional check.** The maximum of `r̃` over a whole return is `+∞`, because the far body
recedes asymptotically to infinity along the invariant manifolds (`r̃ = G0² r̂_h(u) → ∞` as
`u → ±∞`, Lemma 4.1 (24), p.17). LS is true only for the local-passage maximum
`A_k = max R` on the piece `I_k` ending at `F^k(x)` (`b4-m1-margin-b2` §2). The repo's use is
that reading.

**Lower half, discharged.** Fix `N > 10`, `0 < a ≤ ρ`, `δ ∈ (0,a/2)`, `Cρ < 3/5` (Theorem 5.4,
p.27). Lemma 11.1, p.76–77, gives for the passage from `(q0,a)` to `(a,p_1)`:

- (204): `q0 e^{(1−Cρ)s} ≤ q(s) ≤ q0 e^{(1+Cρ)s}`,
  `a e^{−(1+Cρ)s} ≤ p(s) ≤ a e^{−(1−Cρ)s}`;
- (209): `log(a/q0)/(1+Ca) ≤ s* ≤ log(a/q0)/(1−Ca)`;
- (202): `q0^{1+Ca} ≤ p_1 ≤ q0^{1−Ca}`.

With `r̃ = 2/x²`, `x = q+p+O2` (Theorem 5.2, p.26; §5.1, p.25), AM–GM `x² ≥ 4qp` and the dip
`q=p`, one gets with `β = 2Cρ/(1−Ca)`:

    1/(2a q0) (q0/a)^β ≤ A_k/κ ≤ 1/(2a q0) (a/q0)^β,

up to constants. Taking `ρ` small enough that `β < 1` is legitimate: `ρ` is existentially chosen
("there exists `0 < ρ < 1`", Theorem 5.4, p.27), the relative error is `Cρ`, and `Cρ < 1/3`
suffices; the printed `3/5` alone would not. Combining with (202) and with
`p_k = p_1 ∈ [h^−_{1,ω_k}, h^+_{1,ω_k}]` (Prop. 6.4, p.31; Theorem 6.1, p.31) gives explicit
`c_± > 0`, `θ_± > 0` with

    κ c_− q0^{−θ_−} ≤ A_k ≤ κ c_+ q0^{−θ_+},
    r_−(w) = κ c_− (h^+_{1,w})^{−θ_−} → ∞,   r_+(w) = κ c_+ (h^−_{1,w})^{−θ_+}.

`r_−(w) → ∞` because Prop. 6.4 states `h^+_{1,n} → 0` uniformly. This is the content LS needs.
The symbol–`τ` relation (243), p.88, is not needed; the symbol is the strip index and Prop. 6.4
already gives the edge convergence. This settles the lower half and confirms `b4-m1-margin-b2`/`b3`.

**Upper half, open.** Prop. 6.4 prints `h^±_{1,n} → 0` but not a uniform positive lower bound on
`h^−_{1,n}` over the strip base. If a strip met `{p=0}`, then `r_+(w) = +∞` for that `w`. So LS as
literally stated (finite `r_+ : N → (0,∞)`) is not fully discharged. Record `r_+` as possibly
`+∞`. The repo's use (`c2-m1-a2` `(c′)` and `a4`) needs only `r_− → ∞`, so nothing downstream
weakens.

**Endpoint and equal-mass cases.** (i) Bounded symbols: `r_−(w)` is finite; the bound is still
two-sided for that `w`. (ii) The dip exists because `0<q0<δ<a/2` and `p_1<δ^{1−Ca}<a`. (iii)
`r_±` depend on the symbol, not on `n`; no `n`-rate is printed. (iv) `m0 = m1` is excluded by
GMPS; nothing here covers it. (v) `c2-m1-a1`/`a2` supply the identification of `A_k` with the
repo's outer turn; that is a hand join, not GMPS.

## What was personally read

I read, not skimmed through summaries: GMPS §1.1 (Thm 1.3, 1.4); §2.1–2.4; §3.1–3.2 (scaling
(5)–(20)); §4.1 (Lemma 4.1 and proof); §4.2 (Prop. 4.2, Thm 4.3 (30)–(41), Remark 4.4); §4.3
(Thm 4.5, Prop. 4.6, Thm 4.7); §5.1–5.2 (Thm 5.2, Thm 5.4); §6.1–6.2 (return map (59)–(67),
Thm 6.1, 6.3, Prop. 6.4, 6.5, and the paragraph after); §7.1–7.5 ((71)–(116), including the three
`u=0` remarks); §9.1 (scattering maps (152)–(161)); §9.2 (isolating-block construction); §10.1–
10.3 (Lemmas 10.1–10.5); §11 (Lemma 11.1 and proof (200)–(209), Prop. 11.2, Lemmas 11.3–11.5);
§12.1 (Lemma 12.1); §12.2 (Lemma 12.2 and the proof of Prop. 6.4); §12.3–12.4 (Prop. 12.4 and
cone fields, statements). I also read the relevant parts of `CORE-c2-m1`,
`c2-gmps-u-ls-source-check`, `c2-m1-a2`, `b4-m1-margin-b1`, `b4-m1-margin-b2`,
`b4-m1-margin-b3` and `c5-s2tail-A1`. [LS80a], [GMS16], [GK12], [Wig90], [BFdlLM07] were not
read; nothing above rests on them beyond GMPS.

No float run decides any claim. No other file was edited and nothing was committed.

## One-line answers

- **U: OPEN.** Exact gap: no printed lower bound on `r̃` on the fixed real `u`-interval around
  `u=0` excluded by `D_{κ,δ}` (115), p.44 (§7.2 p.34; §7.5 p.43), and no uniform closeness of the
  returned orbit to the invariant manifolds there. Sufficient missing estimate: (J-CA)
  `r̃(t) ≥ cΘ²` (equivalently `|h_o| ≤ C/Θ²`).
- **LS: lower half DISCHARGED** by Lemma 11.1, p.77, and Prop. 6.4, p.31; upper half OPEN because
  a uniform positive `h^−_{1,n}` is not printed, so `r_+` may be `+∞`.
- **Overall: OPEN.** No `c2-gmps-u-ls-discharged` file was written: there is no full discharge to
  record, and LS's used lower half is already `b4-m1-margin-b2`'s program.
