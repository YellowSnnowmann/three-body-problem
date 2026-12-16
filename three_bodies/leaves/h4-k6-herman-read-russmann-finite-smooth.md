# h4-k6-herman-read-russmann-finite-smooth: the finite-smoothness twist theorem

Round 4 leaf, serves the `k6-herman` core, kind textbook. Program:
[h4-k6-herman-read-russmann-finite-smooth.totum.py](h4-k6-herman-read-russmann-finite-smooth.totum.py).
Parent: node H4 (leaf [h43-herman-normal-form](../h43-herman-normal-form.md)) of
[LEAF_B.md](../../../LEAF_B.md), through `k6-herman`. This leaf writes only its own two files.

**Verdict: reduced, strict closure = no.** The assigned reading (Rüssmann 1970, Rüssmann LNM 1007
1983) is **blocked**: both are behind a paywall with no obtainable full text, so the proofs are
still not read. This pass does not repeat the prior reduction; it does three new things:

1. **It builds the inventory of obtainable engines and rules each out, one by one**, by
   reading the sources first-hand (§5). The prior pass named Rüssmann, Herman and Levi–Moser. This
   pass adds three it missed (Massetti 2018, Delshams–Ortega 2026, Zhuang–Piao–Niu 2023) and shows
   exactly why none covers the `h43` input: Massetti 2018 and Levi–Moser 2001 are **analytic**;
   Delshams–Ortega 2026 and Zhuang–Piao–Niu 2023 give finite-smoothness curves but only for
   **skew-product** (rigid-rotation or reversible) maps, which the `h43` twist map is not. That the
   list is exhaustive is a survey join, not certified (§5, §12).
2. **It proves the category gap instead of asserting it** (Lemma W, §6): a bound on finitely many
   derivatives gives **no** bound on the analytic (strip) norm. The prior pass said "`C^5` is not
   analytic"; that is a statement about classes. Lemma W is the quantitative fact that matters —
   small `C^4` norm does **not** bound any strip norm — and it is machine-checked. Consequence: the
   obtainable independent engines are unreachable from the `h43` interface, and the "upgrade the
   interface" route needs genuinely new bounds on **all** derivatives, not a re-reading of the `C^4`
   estimates.
3. **It states the two exact obligations** that would close the lemma, and the minimal sufficient
   statement of each (§8).

So the lemma stays open, and its *independence* purpose (a finite-smoothness engine, read, with no
Herman) is not met. The honest residual is: obtain Rüssmann, or upgrade the `h43` interface to
analytic-norm bounds.

`strict_closed = false`: the reductions rest on read theorems and named `sorry`, and §6 leaves the
one obtainable independent engine unusable from the interface as built.

## 1. The lemma, exactly as assigned

> Obtain and read Russmann 1970 and Russmann-Herman 1983, transcribing a complete proof of the
> finite-smoothness twist theorem: for `F` exact area-preserving with twist `tau0 <= Omega' <= M0`
> and `alpha` Diophantine, a displacement `delta` small in `C^{r+beta}` implies an essential
> `C^{r-1+beta}` invariant graph of rotation number `alpha`.

There is no joint Rüssmann–Herman paper. The two 1983 papers are Rüssmann, LNM 1007 and Herman,
Astérisque 103–104. The printed cases are `r = 4` (`C^{4+β}` in, `C^{3+β}` out) and `r = 3`
(`C^{3+β}` in, `C^{2+β}` out), for `α` of constant type. Reading a proof is itself a read join under
the strict rule, so even a successful reading would not close the node; it would remove one `sorry`.

## 2. Sources, and whether they were read

"Read first-hand" = the text was opened and followed this pass. "read (prior)" = the previous
round-4 pass reports reading it.

| Source | Status | Where it stands |
|---|---|---|
| **Massetti, Anal. PDE 11 (2018) 149–170; arXiv:1608.03500** | **READ FIRST-HAND (this pass)** | Her theorem generalizes Rüssmann's translated-curve theorem. **Analytic category** ("While Rüssmann and Herman consider smooth or finite differentiable diffeomorphisms, we focus here on the analytic category"). Does not accept a `C^4` input. |
| **Delshams & Ortega, arXiv:2603.26912 (2026)** | **READ FIRST-HAND (this pass)** | Existence of translated curves for **skew-product** maps `r₁=r+εF(r,θ;ε)`, `θ₁=θ+2πα`, `F∈C^m`, `m≥3`, `α` of constant type. Rigid rotation in `θ`: does not cover a map with `θ₁=θ+α+r`. |
| **Zhuang–Piao–Niu, arXiv:2310.00690** | **READ FIRST-HAND (this pass)** | Finite-smoothness invariant curves for **quasi-periodic reversible** maps via a reversible ODE. Reversible class; not the `h43` map. |
| **Liu & Wang, arXiv:2502.10969v3; Guo–Liu–Wang, arXiv:2510.21098** | **READ FIRST-HAND (this pass)** | Provenance chain: Moser `C^{333}` → Rüssmann 1970 `C^{4+ε}` → Rüssmann 1983 / Herman 1983 `C^{3+ε}`; Rüssmann 1983 "circles merely continuous", Herman `C^{2+ε}`; Herman 1986 optimal `C^3`. Their own theorem is for the special class `G_n = ½(x−x′)² + q_n^{−(4+ε)}V(q_n x′)`. |
| **Schließauf, thesis, KUPS (2022)** | **READ FIRST-HAND (this pass)** | Cites the chain ("`C^333` → `C^5` by Rüssmann → `C^{3,β}`"). Topic is adiabatic invariants and non-periodic maps; it contains **no** finite-smoothness KAM proof. |
| Herman, Astérisque 103–104 (1983) | obtainable (Numdam); statement read (prior) | Special-form theorem IV.5.4/5.6, Schauder proof; the general Scolie 5.3. Herman. |
| Herman, Astérisque 144 (1986) | obtainable (Numdam); statement read (prior) | `C^4` form VII.11.3, optimal `C^3`. Herman. |
| Moser, Nachr. Göttingen II (1962), 1–20 | read (prior, in translation) | Theorem 1, `l = 3+11ν`, `ν = 6(σ+1)`: `l = 333` at `σ=4`. Far above `C^5`. |
| Levi & Moser, Proc. Symp. Pure Math. 69 (2001) 733–746 | read (prior) | Complete independent Lagrangian proof, **general** twist map, **real analytic**. |
| Katznelson & Ornstein, J. Anal. Math. 60 (1993) 157–208 | zbMATH review read (prior) | Persistence/fill given a `C^{2+ε}` curve; not an existence engine. |
| **Rüssmann, "Kleine Nenner I", Nachr. Göttingen II (1970) 67–105** | **NOT obtained, NOT read** | See §3. |
| **Rüssmann, "Kleine Nenner II", Nachr. Göttingen (1972)** | **NOT obtained, NOT read** | Newton method; same digitisation gap. Named in Rüssmann 1976. |
| **Rüssmann, LNM 1007 (1983) 677–718** | **NOT obtained, NOT read** | Springer paywall, DOI 10.1007/BFb0061441. |
| **Rüssmann, Celestial Mech. 14 (1976) 19–31** | **NOT obtained, NOT read** | "On a new proof of Moser's twist mapping theorem"; DOI 10.1007/BF01247128. Herman's ref [3]. |

## 3. The obtainability record (search done this pass)

- **GDZ (Göttinger Digitalisierungszentrum).** The digitised *Nachrichten* are the series
  "Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Math.-Phys. Kl.", 1894–1933
  (the volume list ends at 1908 in one view; mathdoc's list ends at 1933). The post-1957
  "Nachrichten der Akademie der Wissenschaften in Göttingen II" — Rüssmann 1970 and 1972 — are **not
  in GDZ**.
- **HathiTrust.** The catalog record for the Göttingen *Nachrichten* shows `1970–1971` as
  "Limited (search only)": not full view.
- **Springer.** LNM 1007 (DOI 10.1007/BFb0061441) and Celestial Mechanics 14 (DOI
  10.1007/BF01247128, Rüssmann 1976) are paywalled; the chapter landing page exposes references
  only.
- **ULB Düsseldorf** holds Rüssmann 1970 in print (Nachr. 1970,5, 67–105) — an ILL target, not a
  download.
- **Consequence.** The two assigned sources stay unread. The theorem is instead transcribed in the
  special form (Herman, read) and in the general *analytic* form (Levi–Moser, read); the general
  finite-smoothness form is precisely what is unavailable.

## 4. What is proved, and by whom

**4.1 The finite-smoothness landscape (read this pass, Liu–Wang / Guo–Liu–Wang).** For an exact
area-preserving twist map with a constant-type rotation number: Moser 1962 needs `C^{333}`; Rüssmann
1970 gives `C^{4+ε}`; Rüssmann 1983 (LNM 1007, circles merely continuous) and Herman 1983
(Astérisque 103–104, circles `C^{2+ε}`) give `C^{3+ε}`, proved independently; Herman 1986 is optimal
`C^3`. So the *only* independent finite-smoothness ≤ `C^5` engine is Rüssmann's, and it is the
unobtainable one.

**4.2 The special form.** Herman 5.4 is the translated-curve theorem for
`F(θ,r) = (θ + r + α, r + φ(θ,r))`: twist exactly 1, first component exactly `θ + r + α`. The `h43`
return map `F_p(θ,r) = (θ + γ₀ + r, r + φ_p(θ,r))` is of this form. **The core needs only 5.4/5.6**,
which is read (§7). The general reduction (`Φ_1`-elimination) is needed only for the assigned general
lemma, not for `h43`.

**4.3 The general form, analytic.** Levi–Moser (read) proves the invariant-curve theorem for a
*general* exact symplectic twist map via the Lagrangian second-difference equation
`E(u)(θ) = h₁(u(θ−w),u(θ)) + h₂(u(θ),u(θ+w)) = 0`. No intersection property, no `Φ_1` step. But it
is the **real-analytic** category (§6).

## 5. The inventory of obtainable engines, and why each fails for `h43`

The `h43` interface supplies `‖φ_p‖_{C^4} ≤ C p^{K-3}` (and, with one `sorry`, `C^5`); see
[r3-k6-herman-c4-estimates-explicit](r3-k6-herman-c4-estimates-explicit.md) and
[r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md). An engine is *usable for
the core* if it (a) proves existence of an invariant graph of rotation number `γ₀`, (b) accepts a
`C^4`/`C^5` displacement, and (c) is independent of Herman.

| Engine | Author independent of Herman? | Smoothness accepted | Covers `h43`? |
|---|---|---|---|
| Herman, Ast. 103–104 IV.5.4/5.6 | no (Herman) | `C^{k+β}`, `k ≥ 4` | yes (special form) |
| Herman, Ast. 144 VII.11.3 | no (Herman) | `C^4` | yes |
| Rüssmann 1970 (`C^{4+ε}`) | **yes** | `C^{4+ε}` | would cover — **unobtainable** |
| Rüssmann 1983 LNM 1007 (`C^{3+ε}`) | **yes** | `C^{3+ε}` | would cover — **unobtainable** |
| Levi–Moser 2001 | **yes** | real **analytic** | no — category |
| Massetti 2018 | **yes** | real **analytic** | no — category |
| Delshams–Ortega 2026 | **yes** | `C^m`, `m ≥ 3` | no — skew, `θ₁=θ+2πα` |
| Zhuang–Piao–Niu 2023 | **yes** | `C^{2m+1+μ}` | no — reversible/quasi-periodic |
| Katznelson–Ornstein 1993 | yes | `C^{3+γ}` | no — persistence, not existence |
| Mather 1991 / Aubry–Mather | yes | `C^2`-ish variational | not an existence engine as stated; the `α`-Mather set is a circle only given the KAM estimate |

**Finding.** The independent candidates split into two groups. The analytic ones (Levi–Moser,
Massetti) are complete and obtainable, but the `h43` interface is not analytic (§6). The
finite-smoothness ones that are non-Herman are either unobtainable (both Rüssmann) or for a strictly
narrower class of maps (skew-product, reversible). So **no obtainable independent engine found here
covers the general finite-smoothness twist map, hence none covers `h43` through the current
interface.**

**Scope of this finding.** Each row above was checked first-hand against the source. That the list
**exhausts** the obtainable literature is a different claim: it is a survey remark, not proved and
not certified here. It is the leaf's crux, and it is recorded as a join by reading in §12. The
obstruction that is *proved* is Lemma W (§6), which shows the analytic engines cannot be driven from
a `C^4`/`C^5` interface; the exhaustiveness of the non-analytic list is what stays open.

## 6. Lemma W: finitely many derivatives do not bound the analytic norm (proved, checked)

The prior pass's category gap was "`C^5` is not contained in the analytic class". That is a statement
about classes; it does not say that a `C^5` **bound** fails to control the complex extension, which
is what an analytic engine needs. Lemma W supplies that quantitative fact.

**Lemma W.** Let `‖·‖_{C^k}` be the recursive norm `sup|f| + Σ_{i} ‖∂_i f‖_{C^{k-1}}` (the convention
of the sibling leaves, J1 there). For every `k ≥ 1`, `ρ > 0` and `K > 0` there is a real-analytic
`1`-periodic `f` with `‖f‖_{C^k} ≤ K` and `sup_{|Im θ| ≤ ρ} |f(θ)| > K`. Hence **no bound on
finitely many derivatives bounds the analytic (strip) norm.**

*Proof.* Fix `N` and put `b = K/(2(2πN)^{k})`, `f(θ) = b sin(2πNθ)`. For `0 ≤ j ≤ k`,
`sup|f^{(j)}| = b (2πN)^{j}`, so `‖f‖_{C^k} = b Σ_{j=0}^{k}(2πN)^{j}
= (K/2) Σ_{l=0}^{k}(2πN)^{−l} ≤ (K/2)/(1 − 1/(2πN)) ≤ K` for `N ≥ 1`. On the strip `|Im θ| ≤ ρ` the
factor `sin(2πNθ)` has sup at least `sinh(2πNρ) ≥ e^{2πNρ}/2`, so
`sup_{|Im θ|≤ρ}|f| ≥ b e^{2πNρ}/2 = K e^{2πNρ}/(4(2πN)^{k})`, which exceeds `K` for `N` large. Thus
`f` has `C^k` norm `≤ K` and strip norm `> K`. QED.

The clean numerical instance the program checks: `k = 4`, `ρ = 1`, `K = 2`, `b = 1/14⁴`,
`f(θ) = (1/14⁴) sin(14θ)` on the circle of circumference `2π` (frequency `2πN = 14`; this is the
`2π` normalisation, in which the numbers below are read). On the chart's `T = R/Z` the same instance
is instead `f(x) = b sin(2πN x)` with integer `N` and the same `b = K/(2(2πN)^{k})`, with the identical
inequality; rescaling the circle multiplies the `C^k` norm by powers of `2π` and so is **not** the same
comparison, which is why the numbers must be read in the normalisation in which they are computed.
- `sup|f^{(j)}| = 14^{j−4}`, so the recursive `C^4` norm is
  `1 + 1/14 + 1/14² + 1/14³ + 1/14⁴ = 41371/38416 < 2 = K`. (Program:
  `the_c4_norm_of_the_wall_example_is_below_two`.)
- `|f(i)| = sinh(14)/14⁴ > 4 > K`, since the partial sum
  `14 + 14³/6 + 14⁵/120 + 14⁷/5040 + 14⁹/362880 + 14¹¹/39916800 > 4·14⁴`. (Program:
  `the_strip_norm_of_the_wall_example_is_above_four`; every term of `sinh`'s series is positive, so
  any partial sum is a lower bound.)

So a function of `C^4` norm below `2` has strip norm above `4`. The gap is not a small-`N` artefact:
with `N` in place of `14` the `C^k` norm stays `≤ K` while the strip norm grows like `e^{2πNρ}/N^k`.

**Consequence for `h43`.** The interface outputs only `‖φ_p‖_{C^4}` small. By Lemma W that does not
give `‖φ_p‖_{analytic, ρ}` small on any strip for any `ρ`. Therefore:
- the analytic engines (Levi–Moser, Massetti) **cannot be driven** from the interface as built; and
- the **only** way to use them is to prove *new* bounds on **all** derivatives of `φ_p` (equivalently,
  an analytic-norm bound), which is strictly more than the `C^4`/`C^5` estimates the tree has. This
  is a genuine new obligation, not a re-reading of the existing ones (§8, obligation 2).

This is the precise sense in which the strategy is obstructed, and it does **not** contradict the
mathematics: the actual `φ_p` is built from an analytic Kepler flow, so it *is* analytic — the point
is that the interface has never bounded its analytic norm.

## 7. The readable Herman route, and the general reduction (kept, unchanged)

Herman's special-form theorem (5.4, printed p. 198; proof 5.5 pp. 199–204) is an 18-step
Schauder–Tychonoff fixed point on `K = {f = Id+α+ψ : ρ(f)=α, |D^{k−1}ψ|_β ≤ εγ}`, losing one
derivative (`C^{k+β} → C^{k−1+β}`). Theorem 5.6 is `k = 3`. This is read (prior); it rests on
Herman's internal chapter II–III lemmas, all named `sorry`. The general statement Scolie 5.3(b)
removes a general twist `t(r)` and a first-component perturbation `Φ_1`; steps (a) (conjugate by
`H(θ,r)=(θ,t(r))`) and (b) (transfer the intersection property) are carried exactly, step (c)
(eliminate `Φ_1`) is a cohomological/small-divisor step Herman defers to Rüssmann [3] 1976, and step
(d) upgrades a translated graph to an invariant one by the intersection property (`μ = 0`). The
`h43` map is already in the special form (`Φ_1 = 0`), so §7's reduction is not needed for the core.

## 8. The two exact obligations, and the minimal sufficient statement of each

**Obligation 1 (the assigned one).** Obtain a complete, non-Herman finite-smoothness proof of the
general twist theorem at `≤ C^5`. Minimal sufficient statements, both named and precise:
- Rüssmann, "Kleine Nenner I", Nachr. Göttingen II **1970**, 67–105: `r = 4`, `δ` small in
  `C^{4+β}` ⇒ essential `C^{3+β}` graph, `α` of constant type. *Source unobtainable here (§3).*
- Rüssmann, LNM **1007** (1983), 677–718: `r = 3` case, circles continuous. *Source unobtainable.*
The only other non-Herman sources (§5) are analytic or for narrower classes; neither is a substitute.

**Obligation 2 (the alternative, and the one this pass identifies as the real bottleneck).**
Prove an **analytic-norm** bound for `φ_p` on a fixed strip: there are `ρ > 0` and
`‖φ_p‖_{a,ρ} := sup_{|Im θ|≤ρ, |Im r|≤ρ} |φ_p| ≤ C p^{c}` with `c > 0`. Minimal sufficient
statement: `W = p³ ω̃`, `τ` and the graph `h` are real-analytic on the strip, with analytic norms
bounded by `p`-powers, uniformly in `p` and `d`; then the chart inverse and `φ_p` are analytic with a
`p`-power bound, and Levi–Moser (read) gives the graph. **Why this is not a formality:** by Lemma W
the existing `C^4`/`C^5` bounds give *nothing* here, so this needs the H2/H43 estimates re-run in
analytic norms — a multi-leaf parent task, not a step in this leaf. It is plausible (the Kepler
averages are analytic on a fixed complex domain) but **not established, and not assumed here.**

A third route (`Φ_1`-elimination) closes neither the core (which does not need it) nor independence.

## 9. Dependency chain (residual obligations), all named `sorry`

1. **Rüssmann 1970** (`C^{4+ε}`) and **Rüssmann LNM 1007** (`C^{3+ε}`): sources not obtained. Also
   **Rüssmann 1976** (Celestial Mech.) and **Rüssmann 1972** (Kleine Nenner II): not obtained.
2. **Herman 103–104**: IV.5.4/5.6 proof (read; rests on the internal lemmas); IV.5.3(a),(b)
   statement + esquisse (read); IV.4.2, IV.4.10, IV.4.11 (proofs read prior); IV.3.8/3.10/3.14/3.17
   and II.2.9/2.4.2/2.7.2–2.7.3 (statements only).
3. **Levi–Moser** Lagrangian proof (read prior; real analytic). **Massetti 2018**, **Delshams–Ortega
   2026**, **Zhuang–Piao–Niu 2023** (read this pass; not applicable to `h43`).
4. **Schauder–Tychonoff** (name only); **Birkhoff intersection property** (name only, via
   Chenciner); `Φ_1`-elimination (join); **Lemma W** (proved and checked here).
5. `constant type ⇔ Diophantine bound` (Legendre); `exactness ⇒ generating function`.

## 10. What this leaf gives the core, and what it does not

**Gives.** The inventory of obtainable independent engines with a per-source verdict, each checked
first-hand (§5; exhaustiveness a survey join, not certified); a **proof** of the category obstruction
(Lemma W, checked) replacing the prior assertion; the exact two obligations; the readable
special-form theorem (Herman, read) that already covers the `h43` shape; and a corrected, first-hand
provenance chain.

**Does not give.** (1) Rüssmann's proof of either finite-smoothness case. (2) Any non-Herman engine
at `C^4`/`C^5`. (3) Coverage of the `h43` input by any obtainable independent source. (4) Herman's
internal lemmas, Schauder–Tychonoff, the Birkhoff intersection property, or the `Φ_1`-elimination.

## 11. Checks

Run in this worktree (branch `h-polar-leaves`) on the leaf program:

```
uv run totum three_bodies/leaves/h4-k6-herman-read-russmann-finite-smooth.totum.py
uv run totum --sorries three_bodies/leaves/h4-k6-herman-read-russmann-finite-smooth.totum.py
```

Both exit 0; no false theorem. `uv run ruff check` on this file reports only `E501` docstring
line-length findings (the class already present throughout `three_bodies/leaves/`); no other ruff
code. Full-repo `ruff`, `pytest` and `--sorries` on `general_theorem.totum.py` belong to the final
judge (no existing file changed). No file other than this `.md` and its `.totum.py` was edited; no
round-1/2/3 leaf was touched; no commit was made. A float run is evidence, never proof; no float
literal is used as proof here.

## 12. Named `sorry` and joins by reading

**Named `sorry`:** `an_area_preserving_twist_map_has_the_intersection_property`,
`conjugation_preserves_the_intersection_property`, `removing_the_first_component_perturbation`,
`ruessmann_1970_kleine_nenner_proof`, `ruessmann_1972_kleine_nenner_ii`, `ruessmann_lmn1007_proof`,
`ruessmann_1976_new_proof_of_moser`, `herman_103_104_iv_5_4_proof`,
`herman_103_104_iv_5_3_general_twist`, `herman_iv_4_2_linearization`, `herman_iv_4_10_proposition`,
`herman_iv_4_11_proposition`, `herman_ii_2_9_and_composition_bounds`,
`herman_iv_3_cohomological_estimates`, `schauder_tychonoff_fixed_point`,
`constant_type_implies_a_diophantine_bound`, `exactness_gives_a_generating_function`,
`levi_moser_lagrangian_proof`, `massetti_2018_analytic_translated_torus`,
`delshams_ortega_2026_skew_product`, `zhuang_piao_niu_2023_reversible`,
`katznelson_ornstein_is_not_an_existence_engine`, `analytic_engine_does_not_cover_a_c5_input`.
(23 named, plus the collecting theorem.)

**Joins made by reading (no program check):** `herman_103_104_iv_5_4_is_true_as_printed`; the general
reduction of §7 ((a),(b) carried; (d) only given (c)); `translated_plus_intersection_gives_invariant`
(one line of algebra, re-checked in the program); `order5_smallness_of_phi` and
`intersection_property_of_the_return_map` (the siblings'); the source statuses of §2–§3; and the
**exhaustiveness of the §5 inventory** — that no obtainable independent finite-smoothness engine was
missed — which is the leaf's crux and is a literature-survey join, not proved or certified.

**Proved and checked in the program (not `sorry`):** the regularity embeddings, the derivative
counts, the golden Markoff constant arithmetic, the threshold positivity, the
translated-graph→invariant step, the mean-value twist-removal bound, **Lemma W's two inequalities**,
and the abstract sufficiency implication of the analytic engine's hypothesis.
