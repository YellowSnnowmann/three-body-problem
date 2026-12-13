# c2: source check of the GMPS obligations U and LS

This note checks whether Guardia–Martín–Paradela–Seara (GMPS) discharge the two joins `U` and
`LS` that `c2-m1-a2`, `a3`, `a4`, `c4`, `c5-s2tail-A1` (J-G), `b4-m1-margin-b1` and `b3` rest on.
It edits no other file. It runs no program: every claim below is from reading the paper. Verdicts
are stated in the last line of each part and collected in section 6.

## 0. The paper, and where it is

- **Guardia, Martín, Paradela, Seara, "Hyperbolic dynamics and oscillatory motions in the 3 Body
  Problem", arXiv:2207.14351v1 [math.DS], 28 Jul 2022, 107 pages.** This is the paper the leaves
  call GMPS.
- Public URL: `https://arxiv.org/abs/2207.14351` (PDF: `https://arxiv.org/pdf/2207.14351v1`).
- The copy read is local and was already on the box. It is stored now at
  `three_bodies/leaves/sources/gmps/2207.14351v1.pdf`, sha256
  `bc0df8b3a54a2ff26c5f8f3addae967ef5950b28d6a8f33bc6fdf943a8105262`, with a `pdftotext -layout`
  companion `2207.14351v1.txt`.
- Sections read in full for this note: 1.1, 3.1–3.2, 4.1, 4.2, 4.3, 5.1–5.2, 6.1–6.2, 7.1–7.5,
  9.1–9.2, 10.1–10.3, 11 (through Lemma 11.4), 12.1 (opening), 12.2, 12.4 (opening). Page numbers
  below are article pages of the 107-page PDF.
- Internal sources GMPS cites: [LS80a], [GMS16], [GK12], [Wig90], [BFdlLM07]. Not read here. Nothing
  in U or LS rests on them beyond GMPS resting on them, except the Wig90 cone-field theorems that
  give `X`; those enter only through GMPS Theorem 6.1.
- No external source was needed. None could not be obtained.

## 1. The dictionary, once, with page numbers

GMPS scales the Jacobi variables (p.14, after (6)): with `1/µ1 = 1/m0 + 1/m1` and
`1/µ2 = 1/(m0+m1) + 1/m2`,

    ρ = (1/(µ1 m0 m1)) ρ̃,   r = (1/(µ2 m2 (m0+m1))) r̃,
    ν = µ1 m0 m1 / (µ2 m2 (m0+m1)),   κ := µ2 m2 (m0+m1) = µ2^2 M.

So `ρ = |Q1|` is the physical pair distance, `r = |Q2|` the physical far distance, and the scaled
radii are `ρ̃ = µ1 m0 m1 ρ` and `r̃ = κ r`. GMPS fix `E = −ν/(2L0^2) < 0`, `L0 ∈ [1/2,2]`, and
`Θ ≫ 1` (p.15, p.16). `G0 = Θ − L0 + η0 ξ0` (p.17). Poincaré variables `η = √(L−Γ) e^{iφ}`,
`ξ = η̄` (p.15, (15)); `e² = 1 − Γ²/L²` (p.14, (10)); `ρ̃ = L²(1 − e cos E)` (p.15, (11));
`e² = N(2L−N)/L²`, `N=|η|²` (p.16). Far-body angular momentum `G = Θ − L + ηξ`; the far Kepler
Hamiltonian is `ỹ²/2 + G²/(2r̃²) − 1/r̃` (p.15, (14)).

The set `X` is the invariant set of Theorem 1.4 (p.4), built from the return map `P^M`; on the
section it is `X ⊂ Q²_δ` in the coordinates `(p,τ,φ,J)` of (65) with `(φ,J) ∈ R` (51)
(p.29–31, p.24). `B`/`OS` and the "larger symbol ⇒ closer to infinity" paragraph are p.30–31.
Units: GMPS use `G = 1`, planar, `m0 ≠ m1`; `X` lies on the fixed negative energy level.

## 2. The obligation U, exactly

From `CORE-c2-m1.md` §6 and `c2-m1-a2` (lines 46–52), `b4-m1-margin-b1` §1:

> **(U).** Let `m0 ≠ m1`, `m2 > 0`, `L0 ∈ [1/2,2]`, and `X` be the set of Theorem 1.4. There are
> `0 < c1 ≤ c2` and `Θ_U`, depending only on the masses and `L0`, such that for **every orbit of
> `X` and all real `t`**:
> `c1 L0² ≤ |q0(t) − q1(t)| ≤ c2 L0²` and `|Q(t)| ≥ 2 |q0(t) − q1(t)|`,
> where `Q = q2 − (m0 q0 + m1 q1)/(m0+m1)`, `q = q1 − q0`.
> In scaled units: `c1 L0² ≤ ρ̃(t) ≤ c2 L0²` and `r̃(t) ≥ 2κ ρ̃(t)/(µ1 m0 m1)`.

`a2` states the equivalent components: `|η|,|ξ| ≤ ρ⋆ Θ^{−3/2} + C Θ^{−3} ln Θ`, `|L−L0| ≤ ε L0`,
and `r̃ ≥ G²/4`.

### 2.1 What GMPS give toward U

1. **Pair variables stay in a compact set at every return.** The scattering maps are defined on
   `D̃ = D_{%Θ^{−3/2}}(0,0) \ D_{%Θ^{−2}}(η_bad,η_bad)` (44), p.22. Theorem 4.7 (p.24) puts the
   dynamics in `(φ,J) ∈ R` (51), a compact rectangle, via a symplectic change `Υ`. Theorem 6.1 and
   6.3 (p.30–31) give `X`. The local map changes `z=(η,ξ)` by `O(a^N q^N)` (Theorem 5.4(1), (202),
   p.27, p.77; with `N>10`). So at returns `|η|,|ξ| ≤ C Θ^{−3/2}`. By (10),(11),(15) this gives
   `e ≤ 1/4` and, with `L` near `L0`, the pair sandwich.
2. **Pair action at a return.** §5.1 (p.25) gives `L = L0 + (x²−y²)/(2ν) + O₂(x²,y²)` and
   `dL/dλ = O(x⁶)`. Theorem 5.2 (p.26) gives `x = q + p + O₂(q,p)`. At `Σ2 = {q=a}` one has
   `p ∈ (0, δ^{1−Ca})`, so `L = L0 + O((a+δ)²)`.
3. **Pair size from action and eccentricity.** (11) gives `L²(1−e) ≤ ρ̃ ≤ L²(1+e)` (p.15).
4. **Far-body geometry.** Lemma 4.1 (p.17): on the unperturbed homoclinic `r̃ = G0² r̂_h(u)`,
   `r̂_h(u) = (τ²+1)/2 ≥ 1/2`, so `r̃ ≥ G0²/2` wherever `u` is real.

### 2.2 Why (U) is not licensed

Steps 1–3 give the pair half of U **only if `L` stays within a fixed factor of `L0` for all `t`.**
Between two returns `L` drifts. On the local (near-infinity) leg `dL/dλ = O(x⁶)` is small. On the
**global leg** (the excursion down from infinity through the far pericentre and back) the tidal
coupling is `W̃ = O(ρ̃²/r̃³)` (p.15, (14); §5.1 p.25). Over a leg of time `O(Θ³)` the work is
`O(ρ̃² Θ³ / r̃³)`. This is small only when `r̃ ≥ c Θ²` on the leg. That bound is **not** in GMPS.

The far-body floor itself is also not printed. Lemma 4.1 is the unperturbed homoclinic. The only
quantitative perturbative control of `r̃` is the graph parameterization of the invariant manifolds
in terms of `(u,γ)`. GMPS say, twice, that these parameterizations do **not** exist at `u = 0`:

- §7.2, p.34: "The graph parameterizations (80) are not defined in a neighborhood of `u = 0`
  since the symplectic transformation (71) is not well defined at `u = 0`."
- §4.2, p.20–21: "They fail to exist at `u = 0` since at this point … the unperturbed invariant
  manifold is not a graph over the variables `r̃, λ`."
- §7.5, p.43–44: "it is not possible to extend these parameterizations to a common domain
  containing a real interval (see (71))." The comparison domain `D_{κ,δ}` (115) meets the real
  axis only in a bounded interval `((1/6−δ)/tan β2, 1/(3 tan β1))`, i.e. `Re v > 0`, which excludes
  `v = 0`.

But `u = 0` is exactly the far-body pericentre: `τ(0)=0`, `r̂_h(0)=1/2`, so
`r̃ = G0²/2 ≈ Θ²/2` there (Lemma 4.1 p.17; `G0 = Θ−L0+η0ξ0`). The real orbit passes through the
pericentre between the incoming and outgoing branches. So the one place where a lower bound on `r̃`
is needed is the one place the graph parameterization does not reach. No other statement in
sections 5, 7, 9, 10, 11, 12 bounds `r̃` from below during the excursion; Theorem 5.4 and Lemma 11.1
concern only the near-infinity passage (`r̃` large), and Proposition 6.4 concerns the section.

**Precise missing hypothesis (J-CA / J-PAR).** There is `c > 0`, depending only on masses and
`L0`, such that for every orbit of `X` and all real `t`, `r̃(t) ≥ c Θ²` — equivalently the far
body's own energy obeys `|h_o(t)| ≤ C/Θ²`. This is `b4-m1-margin-b1`'s (J-CA) and
`b4-s2-tail-b4-algebraic-gmps-complete-source`'s (J-PAR). It is used twice: (a) to make the
pericentre floor large enough that `R ≥ 2|q0−q1|` (the far-body half of U); (b) to bound the tidal
work on the global leg so `L` stays within `L0/4` of `L0` (the pair half of U). Without it, both
halves are open.

**Endpoint / exceptional cases.** The floor `r̃ ≥ G0²/2` holds on the real `u` chart by
construction. If the perturbed far-body energy is slightly positive, `r̃` dips slightly below
`G0²/2`; then `τ` is imaginary, `u` is off the real axis, and the point leaves every real graph
domain. GMPS never rule this out quantitatively. That is the exceptional case, and it is exactly
the pericentre. Also, U's quantifier "for all real `t`" is stronger than Theorem 1.4, which is a
statement about `P^M` on the section; the passage to all `t` is a compactness/continuity step that
is sound on the local leg and is precisely what fails at the pericentre.

**Verdict U: NOT discharged by GMPS.** `b4-m1-margin-b1`'s corrected reading is right: U is true
conditional on GMPS's statements plus (J-CA), and (J-CA) is a genuine open estimate at `u = 0`.
`a2`, `a3`, `a4`, `c4` and `c5-s2tail-A1` (J-G) as written treat U as a GMPS join; that is an
over-claim. Nothing is weakened by recording U as conditional on (J-CA).

## 3. The obligation LS, exactly

From `CORE-c2-m1.md` §6 and `c2-m1-a2` (lines 53–56), `b4-m1-margin-b2` §2:

> **(LS).** There are increasing functions `r_−, r_+ : N → (0,∞)` with `r_−(w) → ∞` such that the
> far-body apocentre on the `k`-th return of an orbit of `X` with symbol sequence `ω` lies in
> `[r_−(ω_k), r_+(ω_k)]`.

Here `ω = h(x)`, `h∘F = σ∘h` (Theorem 6.1, p.30–31); `ω_k` indexes the strip `H_{ω_k}` containing
`F^k(x)`; `F = Ψ̃` is the return map (66)–(67), p.29–30; and the apocentre attached to `ω_k` is
`A_k = max` of `R = r̃/κ` on the last local passage that ends at `F^k(x)`.

### 3.1 The GMPS statement that discharges it

**Lemma 11.1 (p.77)** with (203),(204),(209),(202), together with **Proposition 6.4 (p.31)** and
the symbol–τ relation **(243) (p.88)**; and `r̃ = 2/x²`, `x = q + p + O₂(q,p)` from §5.1 and
Theorem 5.2 (p.25–26, also §10.2 p.71). Line by line:

- Fix `N > 10` in (55); fix `0 < a ≤ ρ` and `δ ∈ (0, a/2)`; `Cρ < 3/5` (Theorem 5.4, p.27).
  `Λ^− = {p=a, 0<q<δ}`, `Λ^+ = {q=a, 0<p<δ^{1−Ca}}` (57), p.27.
- On the local passage, in the time `s` with `dt/ds = (q+p)^{−3}`, (203)–(204) give
  `q0 e^{(1−Cρ)s} ≤ q(s) ≤ q0 e^{(1+Cρ)s}` and `a e^{−(1+Cρ)s} ≤ p(s) ≤ a e^{−(1−Cρ)s}`.
- Exit time to `q=a` obeys (209): `log(a/q0)/(1+Ca) ≤ s* ≤ log(a/q0)/(1−Ca)`.
- Exit law (202): `q0^{1+Ca} ≤ p_1 ≤ q0^{1−Ca}`. With `p_1 = p_k` this is the symbol data.
- `r̃ = 2/x²`, `x = q+p+O₂`; `A_k = 2/(min_{I_k}(q+p))²`. AM–GM `(q+p)² ≥ 4qp`, with equality at
  the dip `q=p`, gives, for `β = 2Cρ/(1−Ca) < 1`,
  `c_− q0^{−θ_−} ≤ A_k/κ ≤ c_+ q0^{−θ_+}` for explicit `θ_± > 0`, and then, passing `p_k` to the
  strip edges `p_k ∈ [h^−_{1,ω_k}, h^+_{1,ω_k}]` of Proposition 6.4 (p.31, `h^±_{1,n} → 0`
  uniformly), the monotone functions `r_−(w) = κ c_−(h^+_{1,w})^{−θ_−}` and
  `r_+(w) = κ c_+(h^−_{1,w})^{−θ_+}`.
- `r_−(w) → ∞` because `h^+_{1,w} → 0`. The symbol index relates to `τ` by (243), p.88:
  `T̃(τ,z1) ≳ τ^{−3/2+Ca}` and `T̃ ∈ [n, n+δ]`, so large `n` means small `τ`, small `p`.

This is `b4-m1-margin-b2`'s extraction. Read independently, it is correct: the two-sided power law
is the content of Lemma 11.1, and Proposition 6.4 supplies the `p → 0` edge.

### 3.2 Caveats and endpoints

These do not weaken LS's content (`r_− → ∞`, i.e. large symbol ⇒ far apocentre). They bound what
may be claimed.

1. **The upper bound `r_+` is only partly licensed.** Proposition 6.4 prints
   `h^±_{1,n} → 0` but does not print `h^−_{1,n} > 0` uniformly. If some strip met `{p=0}` then
   `r_+(w) = +∞` for that `w`. The lower bound, which is what a2's (c′) uses, is unaffected.
   State `r_+` as possibly `+∞`; do not claim a two-sided finite bound that GMPS do not print.
2. **`β = 2Cρ/(1−Ca) < 1` is a choice of `ρ`, not a new hypothesis.** Theorem 5.4 states only
   `Cρ < 3/5`, which alone permits `β ≥ 1`. But `ρ` is existentially chosen ("there exists
   `0 < ρ < 1`", p.27) and the relative error is `Cρ`, so `ρ` can be taken smaller. This is the
   one place `b2` uses more smallness than the printed `3/5`; it is a legitimate choice.
3. **`r_∓` depend on the symbol `w`, not on `n`.** Proposition 6.4's proof gives only `O(δ)`,
   `O(κ̃)`, `O(1)` bounds independent of `n`. So LS gives `r_−(w) → ∞` as `w → ∞`, but no explicit
   `n`-rate. That is all LS needs; an effective per-start test would need more, which GMPS do not
   state.
4. **Endpoint: bounded symbols.** A bounded symbol sequence gives a bounded orbit; such a `w` may
   have `r_−(w)` finite (not large). LS only asserts the two-sided bound for the given `w`, which
   is fine.
5. **The turn identification is a hand join.** `A_k` is the apocentre of the near-infinity passage.
   That this is the repo's turn (`R' = 0`, `R'' < 0` of the outer Jacobi distance) is supplied by
   `c2-m1-a1`/`a2`, not by LS.

**Verdict LS: discharged by GMPS** for the content `r_− → ∞` (Lemma 11.1 + Proposition 6.4, both
read in full), with the five caveats above. This confirms `b4-m1-margin-b2` / `b3`.

## 4. Which leaves state U or LS, and what follows

- `c2-m1-a2` (lines 46–56): states U and LS as joins. U over-claims GMPS (not licensed; needs
  J-CA). LS is licensed.
- `c2-m1-a3` (joins 2–3): `gmps_uniform_control` and `gmps_symbol_size` both "not read". After
  this check: U conditional on J-CA; LS licensed.
- `c2-m1-a4` (J-sym, J-G): J-sym is the qualitative "symbol steers the excursion"; LS sharpens it.
  J-G is the same obligation as U and is not licensed.
- `c2-m1-c4` (J-a4): rests on a4, hence on U; not licensed.
- `c2-m1-b5` (T4 = J-G) and `c2-m1-a1` use the same U. Unchanged.
- `c5-s2tail-A1` (J-G, its line 33): the one big join; identical to U; not licensed.
- `b4-m1-margin-b1`: states U and names (J-CA) as the missing step. Correct; this note confirms it.
- `b4-m1-margin-b2`: states LS and extracts it from Lemma 11.1/Prop 6.4. Correct; confirmed.
- `b4-m1-margin-b3`: cites U via b1 and LS via b2; consistent with the above.

Equal inner masses: GMPS require `m0 ≠ m1` (Theorems 1.3, 1.4, 4.5; abstract). U and LS as stated
here cover `m0 ≠ m1` only. Nothing in this note covers `m0 = m1`.

## 5. What was actually read

| Source | Status |
| --- | --- |
| GMPS arXiv:2207.14351v1, §1.1 (Thms 1.3, 1.4, p.3–4) | read |
| GMPS §3.1–3.2 (scaling (5)–(8), p.13–15; Delaunay/Poincaré (9)–(20), p.14–16) | read |
| GMPS §4.1 (Lemma 4.1, (23)–(29), p.17) | read, all |
| GMPS §4.2 (Remark after (30), p.20–21) | read |
| GMPS §4.3 (Thm 4.5 (44)–(48), p.22–23; Prop 4.6, p.23; Thm 4.7 (51), p.24) | read, all |
| GMPS §5.1–5.2 (McGehee, (52)–(55), p.25–26; Thm 5.2, p.26; Thm 5.4, p.27) | read, all |
| GMPS §6.1–6.2 (return map (59)–(67), p.28–30; Prop 6.4, p.31; Thm 6.1, 6.3, p.30–31) | read, all |
| GMPS §7.1–7.5 ((71)–(115), the `u=0` and non-extendability remarks, p.32–46) | read, all |
| GMPS §9.1–9.2 (scattering maps (152)–(161), p.62–65; isolating block, p.65–68) | read, all |
| GMPS §10.1–10.3 (Lemmas 10.1–10.5, (176)–(199), p.69–75) | read, all |
| GMPS §11 (Lemma 11.1, (200)–(209), p.76–77; Prop 11.2, Lemma 11.3–11.4, p.78–80) | read, all |
| GMPS §12.1 opening (Lemma 12.1, (228)–(229), p.84) | read, opening |
| GMPS §12.2 (Lemma 12.2, (243)–(253), Prop 6.4 proof, p.87–91) | read, all |
| GMPS §12.4 opening (cone fields, (265), p.95–96) | read, opening |
| Leaves `CORE-c2-m1`, `c2-m1-a2`, `a3`, `a4`, `c2-m1-b5`, `b4-m1-margin-b1`, `b2`, `b3`, `c5-s2tail-A1` | read (relevant parts) |
| [LS80a], [GMS16], [GK12], [Wig90], [BFdlLM07] (inside GMPS) | quoted, not read; nothing here rests on them beyond GMPS |

No float run decides any claim.

## 6. Verdicts in one line each

- **U: not discharged.** GMPS bound the pair variables and action at the section and the far body
  only where the graph parameterization exists, i.e. away from `u = 0`. The far pericentre is
  `u = 0`. Both halves of U reduce to the missing floor (J-CA/J-PAR): `r̃(t) ≥ c Θ²` for all `t`.
- **LS: discharged** for `r_− → ∞` by Lemma 11.1 (p.77) and Proposition 6.4 (p.31); `r_+` is only
  conventional (`+∞` allowed) because `h^−_{1,n} > 0` is not printed.
