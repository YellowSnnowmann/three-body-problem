# h4-k6-herman-read-10-3-conjugacy: Herman 144 VII.10.3, floor lowered to Schauder–Tychonoff

Serves the k6-herman core, kind textbook. Program:
[h4-k6-herman-read-10-3-conjugacy.chem.py](h4-k6-herman-read-10-3-conjugacy.chem.py).
Parent: node H4 (leaf [h43](../h43-herman-hypotheses-and-separation.md)) through the k6-herman core.
This leaf writes only its own two files.

**Verdict: proved-conditional. `status = proved-conditional`, `strict_closed = false`.**

The printed proof of Herman Asterisque 144 VII.10.3 is transcribed and checked as before (the a
priori inequality, the openness and closedness of `U` and `V`, the connectedness of `B`, the smooth
approximation, the compactness closing). The **single deep floor of the previous pass is discharged
here by a different route**. That floor was `LOCAL` (the local conjugacy near the rotation), which
the previous pass read as the Annexe of Publ. IHES 49 at its reduction to **Arnold's theorem (5.2)**,
a Nash–Moser/KAM implicit-function theorem whose ~30 printed pages of Newton scheme were not opened.

This pass proves `LOCAL` outright, by Herman's own **Schauder–Tychonoff** proof: **Asterisque
103–104 (1983), chapter IV, théorème 4.2, démonstration 4.3–4.7 (printed pp. 185–188)**, whose only
analytic input is the one–derivative loss of the linearised difference equation **3.8.1 (printed
p. 164)**. Herman names exactly this proof for 10.3: 10.3's *Remarque* 2 says "On aurait pu utiliser
le théorème du point fixe de Schauder-Tychonoff pour démontrer ce théorème (**cf. IV, 4.2**) mais
cette méthode fournit une moins bonne valeur de `c1`", and the chapter's introduction (book p. 139)
says "On pourrait utiliser le théorème du point fixe de Schauder-Tychonoff, mais nous préférons la
méthode de [V,3.4] qui fournit une meilleure constante `c1`." So 10.3 does **not** bottom out at
Nash–Moser; it bottoms out at the **standard** Schauder–Tychonoff fixed-point theorem plus the
difference-equation estimate 3.8.1.

Everything else is unchanged: the a priori inequality, the closedness of `U`, the connectedness of
`B`, the `D^{3,2}` compactness pass and uniqueness are proved by hand; `LOCAL` is now proved from
Schauder–Tychonoff. The remaining named read inputs are the shift `F_α^∞ ≅ D^∞(T,0)` (R3, hand-
proved in a sibling leaf), Rellich–Kondrachov (R4), and the standard-analysis facts the Schauder
route needs: Schauder–Tychonoff (SCH), the difference-equation one-derivative loss 3.8.1 (LDE), the
composition estimates 2.7 (CMP), Ascoli/Morrey (ASC), and Arnold's uniqueness `ρ∘R_μ = ρ ⟹ μ = 0`
([H,III.4.1.1], hand-proved in the same sibling leaf) (AUN).

## 1. Sources, and what was read

**Read this pass.**

- Herman, *Sur les courbes invariantes par les difféomorphismes de l'anneau*, vol. 1, **Asterisque
  103–104** (1983), Numdam scan `AST_1983__103-104__1_0` (file `herman103.pdf`), read in the scan's
  text layer (`pdftotext -layout`):
  - chapter introduction (book pp. 139–140): the plan, "Notre méthode, qui est très simple", and
    "Comme la perte sur l'équation linéarisée est seulement d'une unité … nous pouvons appliquer le
    théorème du point fixe de Schauder–Tychonoff, ce qui est infiniment plus simple que les méthodes
    d'itérations rapides";
  - **2.5** (approximation operators, book p. 150) and **2.6** (Littlewood–Paley blocks `Δ_k`, book
    p. 151, incl. 2.6.3, 2.6.4);
  - **2.7.2, 2.7.3** (composition and product estimates in `C^{r+β}`, book p. 153);
  - **3.7** (the multiplier bound `sup_k ||μ_k||_{L²} <= C₂ γ^{-1}`) and **3.8.1** (the difference
    equation `φ − φ∘R_α = η`: unique solution, and the loss is *exactly one* derivative; book
    p. 164);
  - **4.2** (the local conjugacy theorem), **4.3** (the convex compact set `K_{r-1+β}` and the map
    `Φ`), **4.4** (`Φ(K) ⊂ K`), **4.5** (the estimate), **4.6** (`Φ` continuous), **4.7** (the
    Schauder–Tychonoff fixed point and the conjugation), book pp. 185–188.
- Herman, Asterisque 144 (1986), VII.10 (book pp. 162–167): 10.1, 10.2 (the constants), the 10.3
  statement and its *Schéma* and proof (steps 1)–4)), and the *Remarques* 1)–6). Book pp. 162–167
  and the chapter introduction (book pp. 131–133).

**Read in the previous pass** (kept; the transcription was checked against the printed pages):
Asterisque 144 VIII.8.1–8.3; Publ. IHES 49 IX.5.1 / Cor. 5.2 and [H,II] §2 / [H,III.4] §4 (via the
sibling leaf [h4-k6-herman-read-publ-ihes-ix-ii](h4-k6-herman-read-publ-ihes-ix-ii.md)); the Annexe
statements (2.2)/(2.3)/(5.2) of Publ. IHES 49 (only to identify them; nothing rests on them now).

**Read, quoted (textbook; no proof opened).** Schauder–Tychonoff (a continuous self-map of a compact
convex subset of a locally convex space has a fixed point); Ascoli–Arzelà and the Morrey/Rellich
compactness of a Hölder ball `{||h−Id||_{C^{r-1+β}} <= 1}` in `C^{r-1}`; Parseval/Fourier in `L²(T)`;
the Green's-function bound `1/(2√3)`; the two-arc bound `1/2`; the Cauchy estimate.

**Read via a sibling leaf, not re-read here.** The rotation-number shift (R3) and Arnold's uniqueness
`ρ(R_μ∘g)=ρ(g)=α ⟹ μ=0` in the form used at the end of 4.7 are proved by hand in
[h4-k6-herman-read-publ-ihes-ix-ii](h4-k6-herman-read-publ-ihes-ix-ii.md) Part A, from [H,II] §2 and
[H,III.4] §4 (read there). This leaf uses them as joins.

**Not read; nothing rests on them.** The internal proof of the global `[H,IX]` IX.5.1; the Annexe of
Publ. IHES 49 §§3–8 (the Nash–Moser/Rüssmann Newton scheme); Publ. IHES 49 chapters I, IV–VIII,
X–XIII; Asterisque 144 chapters V, VI, VIII, XII, XIII.

## 2. The lemma, stated exactly (source-verified)

Let `α` be irrational of constant type with Markoff constant `γ = inf_{p/q∈Q} q|qα−p| > 0`. Write
`T = R/Z`, `D = d/dθ`, and `D^{r,p}(T) = {g : θ ↦ θ + ψ(θ) : ψ ∈ W^{r,p}(T)}` (the orientation-
preserving diffeos whose displacement is in `W^{r,p}`). Put, as printed in 10.2:

```
r = sin(πα)/(2||α||)          (1 <= r < π/2; Herman 8.2)
s = 16 π sqrt(3) r
k = 2 e^{-1/3}/(2 e^{-1/3} + 3 sqrt(3))   (= 0.21617...)
c1 = s k e^{-2/3}    (= r * 9.6628...)
```

**Theorem 10.3 (printed).** Let `f ∈ D^{3,2}(T)` with `ρ(f) = α` and

```
y := (1/γ) ||D² Log Df||_{L2}  <=  c1 .                               (hyp)
```

Then there is a unique `h ∈ D^{2,2}(T)` with `h(0)=0` and `f = h∘R_α∘h^{-1}`, and with
`h_0 = e^{||Log Dh||_{C^0}}` the bounds (1)–(3) of §3 hold.

**Normalisation.** The source hypothesis (book p. 163) is `y = (1/γ)||D² Log Df||_{L2} <= c1`. The
task text's `γ·||D² log Df||_{L2} < c1` is not the source's condition: it bounds `||D² Log Df||_{L2}`
by `c1/γ`, while the source's `(hyp)` bounds the same quantity by `γc1` (the two differ by the factor
`γ²`); the proof below uses the source's `(hyp)`. The source prints `<=`; §3–§4 run at `y <= c1(1−ε)` and pass
`ε → 0` to cover `y < c1`, while the boundary `y = c1` is reached through the path `g_t` of §4–§5.

## 3. Step 1: the a priori inequality (hand proof)

**3.1 The linearised equation.** Let `f ∈ D^∞(T)` with `ρ(f)=α`, and let `h ∈ D^∞(T,0)` conjugate
`f` to `R_α` (existence is supplied later by `LOCAL`, §6; the printed step 1 uses `[H,IX]`).
Differentiate `f(h(θ)) = h(θ+α)`, `DR_α = 1`: `Df(h(θ)) = Dh(θ+α)/Dh(θ)`. Taking logarithms and
`D = d/dθ` gives the identity of 10.3

```
D Log Dh ∘ R_α − D Log Dh = D( Log(Df) ∘ h ) .                        (3.1)
```

**3.2 The difference-equation estimate (Herman 8.2/8.3).** For `k >= 1`, `λ_->0`, and mean-zero
`φ_λ ∈ W_0^{k-1,2}` solving `φ_λ − λ φ_λ∘R_α = η` with mean-zero `η ∈ W_0^{k,2}`,
`sup_{λ>=λ_-}||D^{k-1}φ_λ||_{L2} <= C||D^kη||_{L2}` with `C <= 1/(4π(1+λ_-)rγ)`; at `λ=1`,
`C <= 1/(8πrγ)`. *Proof (Fourier).* `φ_n (1 − λ e^{2πinα}) = η_n`, and `|1 − λ e^{2πix}|² >=
(1+λ_-)² sin²(πx)`, `sin(π||nα||) >= 2rγ/|n|`, so `|2πn(1−λe^{2πinα})| >= 4π(1+λ_-)rγ`; Parseval gives
the bound. (This is the `k=1` case used below; the sharp version is proved in full in the sibling
leaf [h4-k6-herman-read-9-3-9-6-c1](h4-k6-herman-read-9-3-9-6-c1.md) §1.1.)

**3.3 The second-derivative chain rule.** With `w = Log Df`, `D²(w∘h) = (D²w∘h)(Dh)² +
(Dw∘h)D²h`. Substituting `φ=h(θ)` in the first term, `∫|D²w(h)|²|Dh|⁴ = ∫|D²w|²|Dh∘h^{-1}|³ <=
||Dh||_{C^0}³||D²w||_{L2}²`; the second is `<= ||D Log Df||_{C^0} h_0 ||D Log Dh||_{L2}`. Hence

```
||D²(Log(Df)∘h)||_{L2} <= ||D² Log Df||_{L2} h_0^{3/2} + ||D Log Df||_{C^0} h_0 ||D Log Dh||_{L2}.  (3.2)
```

Both terms lie in `L²` when `f` is smooth and `h ∈ W^{2,2}`. **This is why the a priori inequality is
an estimate for a conjugacy already in `W^{2,2}`: it uses `D²h ∈ L²`.**

**3.4 Two one-dimensional bounds.** (a) *Green.* For mean-zero `u ∈ L²(T)`, `||u||_{C^0} <=
(1/(2√3))||Du||_{L2}` (kernel `1/2 − {θ−t}`, `∫G² = 1/12`). Applied to `u = D Log Df`:
`||D Log Df||_{C^0} <= ||D² Log Df||_{L2}/(2√3)`. (b) *Two-arc.* If `v ∈ C^0(T)` vanishes somewhere
then `||v||_{C^0} <= (1/2)||Dv||_{L2}`. Since `∫_0^1 Dh = 1` and `Dh>0`, `Dh` attains `1`, so
`Log Dh` vanishes, and `||Log Dh||_{C^0} <= (1/2)||D Log Dh||_{L2}`.

**3.5 Combining.** Apply 3.2/8.3 (`k=1`) to (3.1) and then (3.2):

```
||D Log Dh||_{L2}(1 − h_0 y/s) <= y h_0^{3/2}/(8πr),                  (2)
```

provided `h_0 y/s < 1`. Then with `h_0 <= e^{2/3}` and `y <= c1(1−ε) = s k e^{-2/3}(1−ε)` one has
`h_0 y/s <= k(1−ε) < 1`, and (3) with `h_0^{3/2} <= e` gives

```
||Log Dh||_{C^0} <= (1/2) y h_0^{3/2}/(8πr(1−k)) = √3 e^{1/3} k/(1−k) · (1−ε) = (2/3)(1−ε),   (3.5)
```

the exact identity `√3 e^{1/3} k/(1−k) = 2/3` following from `k = 2t/(2t+3√3)`, `t = e^{-1/3}`.
So `f ∈ B` and `||Log Dh||_{C^0} < 2/3` force `||Log Dh||_{C^0} <= (2/3)(1−ε)`. Self-contained.

## 4. Steps 2–4: the clopen argument and the compactness pass

Fix `ε>0`. On `F_α^∞ = {f ∈ D^∞(T) : ρ(f)=α}` with the `C^∞` topology put

```
B = { f ∈ F_α^∞ : ||D² Log Df||_{L2} <= γ c1 (1−ε) },
U = { f ∈ F_α^∞ : ∃ h ∈ D^∞(T,0), f = h∘R_α∘h^{-1}, ||Log Dh||_{C^0} < 2/3 },
W = B ∩ U .
```

`R_α ∈ W`. By (3.5), `B ∩ U ⊆ V := {f : ||Log Dh||_{C^0} <= (2/3)(1−ε)}`.

**`W` is open in `B` (uses `LOCAL`, proved in §6).** Let `f_0 ∈ W` with conjugacy `h_0 ∈ D^∞(T,0)`,
`c_0 = ||Log Dh_0||_{C^0} < 2/3`, and let `f ∈ B` be `C^∞`-close to `f_0`. Then
`f' := h_0^{-1}∘f∘h_0 ∈ D^∞(T)` is `C^∞`-close to `R_α` and `ρ(f') = ρ(f) = α`. `LOCAL` (§6) gives
`h' ∈ C^{2+β}(T,0) ⊂ W^{2,2}(T,0)` with `f' = h' R h'^{-1}` and `||Log Dh'||_{C^0} <= η`, `η → 0` as
`f' → R_α`; since `f'` is `D^∞`, the `H`-bootstrap (§7) upgrades `h'` to `D^∞`. Set
`h = h_0∘h'`; then `h R h^{-1} = f`, `h(0)=0`, and `||Log Dh||_{C^0} <= c_0 + η < 2/3`. So `f ∈ W`.
No weaker input suffices for *this* clopen route, because it needs exactly `U` open; but the
*theorem* does not need `LOCAL`, only *a* proof of it (see §6).

**Continuity of `f ↦ h` on `W`, the printed proof's other use of `[H,IX]`.** The printed proof obtains
the openness of `U` from `f ↦ h` being continuous, quoted from `[H,IX]`. That continuity is not
needed for the clopen argument here — `W` is open in `B` by `LOCAL` above — but it holds on `W`,
where the conjugacy `h` is part of the definition of `U`, and we record it. Let
`f_m, f ∈ W` with `f_m → f` in `C^∞`, and let `h_m, h ∈ D^∞(T,0)` be their conjugacies. By
(3.5) with `y <= c1(1−ε)` the numbers `||D Log Dh_m||_{L2}` are bounded; with
`||Log Dh_m||_{C^0} <= (2/3)(1−ε)` bounding `Dh_m` above and below and `h_m(0)=0`, `(h_m)` is bounded
in `W^{2,2}(T)`. Rellich–Kondrachov (R4) gives a subsequence converging in `C^1` to some
`g ∈ W^{2,2}(T,0)`; the identity `f_m∘h_m = h_m∘R` passes to the limit, giving `f∘g = g∘R` with
`g(0)=0`, so `g = h` by uniqueness (§5). If `(h_m)` did not converge to `h` in `C^1`, a subsequence
staying at distance `>= δ > 0` would have a further `C^1`-convergent subsequence, whose limit must be
`h` by the same argument — a contradiction. Hence `h_m → h` in `C^1`, so `f ↦ h` is continuous on
`W` in the `C^1` sense. This replaces the `C^∞` continuity on `F_α^∞` quoted from `[H,IX]`; it is
proved here rather than quoted, and nothing below uses it. ∎

**`W` is closed in `B` (self-contained).** Let `f_m ∈ W`, `f_m → f` in `B`. Each `f_m = h_m R h_m^{-1}`
with `||Log Dh_m||_{C^0} < 2/3`, and (3.5) gives `||D Log Dh_m||_{L2} <= c1 e/(8πr(1−k)) =: K`
uniformly. With `||Log Dh_m||_{C^0} < 2/3` bounding `Dh_m` above and below and `h_m(0)=0`, `(h_m)` is
bounded in `W^{2,2}(T)`. Rellich–Kondrachov (R4) gives `h ∈ W^{2,2}(T,0)` and a subsequence `h_m → h`
in `C^1`, so `f = h R h^{-1}`, `h(0)=0`, `||Log Dh||_{C^0} <= (2/3)(1−ε) < 2/3`. By the *H-bootstrap*
(§7) `h ∈ D^∞`. So `f ∈ W`. ∎

**`B` is connected (uses R3).** By R3, `g ↦ R_{λ_α(g)}∘g` is a homeomorphism of `D^∞(T,0)` onto
`F_α^∞`; since `D(R_{λ_α(g)}∘g) = Dg`, it carries `A = {g : ||D² Log Dg||_{L2} <= γc1(1−ε)}` onto `B`.
`A` is path-connected: for `g ∈ A` set `Dg_t = μ_t e^{t Log Dg}`, `μ_t = (∫_0^1 e^{t Log Dg})^{-1}`,
`g_t(0)=0`; then `D² Log Dg_t = t D² Log Dg`, so `g_t ∈ A`, and `g_0 = Id`, `g_1 = g` (since
`μ_1 = (g(1)−g(0))^{-1} = 1`). So `B` is path-connected. ∎

`W = B ∩ U` is nonempty, open and closed in the connected `B`, so `W = B`: for every smooth `f` with
`ρ(f)=α` and `y <= c1(1−ε)` there is `h ∈ D^∞(T,0)`, `f = h R h^{-1}`, `||Log Dh||_{C^0} <=
(2/3)(1−ε)`, and (2) holds. This existence comes from `LOCAL` (§6) plus connectedness, **not** from
`[H,IX]`.

**Step 4 (from `D^∞` to `D^{3,2}`, self-contained).** Let `f ∈ D^{3,2}(T)` with `ρ(f)=α` and
`y < c1`. Approximate by `g_m ∈ D^∞(T)` with `g_m → f` in `D^{3,2}` and `y(g_m)<c1`; with `λ_m` the
shift (R3) set `f_m = R_{λ_m}∘g_m`, so `f_m ∈ F_α^∞`, `f_m → f` in `D^{3,2}`, `y(f_m)=y(g_m)<c1`.
By steps 1–3 each `f_m` has `h_m ∈ D^∞(T,0)` with `f_m = h_m R h_m^{-1}` and the uniform bound (2);
so `(h_m)` is bounded in `W^{2,2}(T)` and Rellich (R4) gives a `C^1`-convergent subsequence
`h_m → h ∈ W^{2,2}(T,0)` with `f = h R h^{-1}`; the inequalities pass to the limit by weak lower
semicontinuity. This is the compactness closing of p. 166.

## 5. `ε → 0`, and uniqueness of `h` (proved)

Passing `ε → 0` covers every smooth `f` with `y < c1`, and then the `D^{3,2}` case of §4. At
`y = c1` exactly the clopen argument does not apply as it stands (its set `B` is not open by the same
`LOCAL` argument); the boundary is reached instead through the path `g_t` of §4: for smooth `g` with
`y(g) = c1`, `Dg_t = μ_t e^{t Log Dg}` gives `y(g_t) = t y(g) < c1` for `t < 1`, with `g_t → g`, so
`f_m := R_{λ_α(g_{t_m})}∘g_{t_m}` (`t_m → 1`) is smooth with `f_m → g` and `y(f_m) < c1`; §4 step 4's
compactness pass then yields the conjugacy for `g` with the same bounds, and the `D^{3,2}` case of
`y = c1` follows by taking smooth `g` close to `f` first. If
`h_1, h_2 ∈ D^{2,2}(T,0)` both conjugate `f` to `R_α`, then `h_2^{-1}∘h_1` commutes with `R_α`; the
map `θ ↦ g(θ)−θ` is `R_α`-periodic, hence constant by minimality, so `g = R_β`, and `g(0)=0` gives
`β=0`: `h_1 = h_2`. ∎

## 6. `LOCAL`, proved by Schauder–Tychonoff (Asterisque 103–104, IV.4.2)

**What `LOCAL` is.** For `α` of constant type and every `η>0` there is `δ>0` such that if
`f ∈ D^∞(T)` has `ρ(f)=α` and is `C^∞`-close to `R_α`, then there is `h ∈ D^∞(T,0)` with
`f = h R_α h^{-1}` and `||Log Dh||_{C^0} < η`. This is what §4's openness step needs. It is **not**
`[H,IX]` IX.5.1 (which conjugates *every* `f` with `ρ(f)=α` of constant type) and **not** the Annexe;
it is Asterisque 103–104 **IV.4.2**.

**The linearised equation (3.8.1, p. 164), read.** Let `α` be of constant type with constant `γ`,
`r ∈ N`, `0<β<1`. There is `C_β>0`, depending only on `β` and not on `α`, such that for every
mean-zero `η ∈ C^{r+β}(T)` the equation `φ − φ∘R_α = η` has a **unique** mean-zero solution
`φ ∈ C^{r-1+β}(T)`, with `|D^{r-1}φ|_β <= C_β γ^{-1} |D^r η|_β`. The proof (read) is Fourier: with
the blocks `Δ_k` of 2.6 and the convolution kernel `μ = Σ_{n≠0} e^{2πinθ}/(2πin(1−e^{2πinα}))`, one
has `φ = μ * Dη`; by 3.7 `sup_k ||μ_k||_{L²} <= C₂ γ^{-1}`, and Young's inequality with 2.6.3 gives
`φ ∈ C^β`, `|φ|_β <= C_β γ^{-1}|Dη|_β`. **The point of the theorem is the remark in 3.8: for `α` of
constant type the loss of differentiability of `L_α = (I − ·∘R_α)^{-1}` on the spaces `C^{r+β}` is
*exactly one*.** (This is the `C^{r+β}` analogue of the `L²` estimate 8.3 used in §3; the sibling leaf
[h4-k6-herman-read-9-3-9-6-c1](h4-k6-herman-read-9-3-9-6-c1.md) §1.1 proves the `L²` form in full.)

**Theorem (4.2, p. 185), read.** There is `ε_{r+β}>0` (depending on `r, β`) such that if
`f ∈ D^{r+β}(T)` has `ρ(f)=α` and `||f − R_α||_{C^{r+β}} <= ε_{r+β} γ`, then `f = h∘R_α∘h^{-1}` with
`h ∈ D^{r-1+β}(T,0)`, and `||h − Id||_{C^{r-1+β}} <= C_{r+β} γ^{-1} ||f − R_α||_{C^{r+β}}`.

**Its proof (4.3–4.7, pp. 185–188), read and reproduced.** Fix `r >= 3`, `0<β<1`.

- *The set (4.3).* `K_{r-1+β} = { h ∈ D^{r-1+β}(T,0) : ||h − Id||_{C^{r-1+β}} <= 1 }`. For the
  `C^{r-1}` topology it is convex, compact (Ascoli/Morrey) and metrizable.
- *The constant.* `λ(f,h) = −∫_0^1 Log Df∘h dθ`, continuous in `(f,h)` for the `C^{r-1}` topology.
- *The map `Φ`.* For `h ∈ K_{r-1+β}`, `Log Df∘h ∈ C^{r-1+β}` and `Log Df∘h + λ(f,h)` is mean-zero;
  by **3.8.1** there is a unique mean-zero `φ ∈ C^{r-2+β}` with
  `Log Df∘h + λ(f,h) = φ∘R_α − φ`.  `(+)`
  Define `g` by `g(0)=0` and `Dg = (∫_0^1 e^{φ} dθ)^{-1} e^{φ}`; then `∫_0^1 Dg = 1`, `Dg>0`, so
  `g ∈ D(T,0)`, and `g` verifies `Dg∘R_α = e^{λ(f,h)} Df∘h Dg`. Set `Φ(h) = g`.
- *Lemma 1 (4.4): `Φ(K_{r-1+β}) ⊂ K_{r-1+β}`.* By 2.7.3, `||Log Df||_{C^{r-1+β}} <=
  C||f − R_α||_{C^{r+β}}`; since `h ∈ K` and by 2.7.2/2.7.3, `||Log Df∘h||_{C^{r-1+β}} <=
  C'||f − R_α||_{C^{r+β}}`; by 3.8.1 `||φ||_{C^{r-2+β}} <= C''γ^{-1}||f − R_α||_{C^{r+β}}`. Hence
  `||e^{φ} − 1||_{C^{r-2+β}}` and `||Dg − 1||_{C^{r-2+β}}` are `<= C_{r+β}γ^{-1}||f − R_α||_{C^{r+β}}`,
  and so `||g − Id||_{C^{r-1+β}} <= C_{r+β}γ^{-1}||f − R_α||_{C^{r+β}}`. For `ε_{r+β}` small this is
  `<= 1`, i.e. `g ∈ K_{r-1+β}`. **Here, and only here, the loss of *exactly one* derivative in 3.8.1
  is used**: with a larger loss `φ` would fall out of `C^{r-2+β}` and the estimate would not close.
- 4.5 sharpens the same chain to `||Φ(h) − Id||_{C^{r-1+β}} <= C_{r+β} γ^{-1}||f − R_α||_{C^{r+β}}`.
- *Lemma 2 (4.6): `Φ: K_{r-1+β} → K_{r-1+β}` is continuous (for the `C^{r-1}` topology).* Let
  `h_i → h` in `K` and `Φ(h_i) → g` (compactness of `K`). Passing to the limit in
  `Dg_i∘R_α = e^{λ(f,h_i)} Df∘h_i Dg_i` and using the uniqueness in 3.8.1, `g = Φ(h)`.
- *The fixed point (4.7).* By Schauder–Tychonoff, `Φ` has a fixed point `h ∈ K_{r-1+β}`. The
  defining relation of `g = Φ(h)` at the fixed point `g = h` reads
  `Dh∘R_α = e^{λ(f,h)} (Df∘h) Dh`. Integrating over `T`, `∫ Dh∘R_α = ∫ Dh = h(1)−h(0) = 1`, and by
  the change of variables `θ ↦ h(θ)`, `∫ (Df∘h) Dh = ∫ Df = 1`; so `1 = e^{λ(f,h)}`, i.e.
  `λ(f,h) = 0`. Then `D(h∘R_α) = Dh∘R_α = (Df∘h)Dh = D(f∘h)`, so `h∘R_α − f∘h = λ~` is
  a constant; equivalently `f = R_{−λ~}∘h∘R_α∘h^{-1}`. Since `ρ(f)=α` and `ρ(h R h^{-1}) = α`, `ρ(R_{−λ~}∘(h R h^{-1})) =
  α − λ~ = α`, so `λ~ = 0` by Arnold's uniqueness `[H,III.4.1.1]`. Hence `f = h∘R_α∘h^{-1}` (with
  `h ∈ D^{r-1+β}(T,0)`), and the inequality 4.2 follows from 4.5. ∎

**`LOCAL` follows.** Fix `r = 3` and `0<β<1`, and let `f ∈ D^∞(T)` with `ρ(f)=α` satisfy
`||f − R_α||_{C^{3+β}} <= ε_{3+β} γ`. Theorem 4.2 gives `h ∈ D^{2+β}(T,0) ⊂ W^{2,2}(T,0)`
conjugating `f` to `R_α`, with `||h − Id||_{C^{2+β}} <= C γ^{-1}||f − R_α||_{C^{3+β}}`. Since `f` is
`D^∞`, the `H`-bootstrap (§7) upgrades `h` to `D^∞(T,0)`. The estimate gives
`||h − Id||_{C^{2}} → 0` as `||f − R_α||_{C^{3+β}} → 0`, so `||Log Dh||_{C^0} < η` for `f` close
enough. That is `LOCAL`. No proximity condition at every order `r` is needed: a single `r = 3`
conjugacy lies in `W^{2,2}`, and the bootstrap supplies `D^∞` because `f` is `C^∞`. (The earlier
draft's "for all `r`" is therefore unnecessary; this matters for the openness step's uniformity.)
No Nash–Moser and no `[H,IX]` is used; the only fixed-point input is the standard Schauder–Tychonoff
theorem. (The fix `β>0` is forced, as 10.3's *Remarque* 2 and 4.4's remark note: with `β=0` the loss
in 3.8.1 exceeds one unit and the method fails.)

## 7. `H`-bootstrap (hand proof, used in §4)

If `f ∈ D^∞` with `Df>0` and `f = h R h^{-1}` with `h ∈ W^{2,2}`, then `h ∈ D^∞`. *Proof.* Let
`u = D Log Dh ∈ L²`; (3.1) reads `u∘R − u = D(Log Df∘h) = ((D Log Df)∘h)·Dh`. Claim: `h ∈ W^{s,2}`, `s>=2`, implies
`h ∈ W^{s+1,2}`: indeed `(D Log Df)∘h ∈ W^{s,2}` (its top term `(D^s Log Df)∘h (Dh)^s` is in
`L^∞`, the rest uses `D^s h ∈ L²` with bounded coefficients); 8.3 with `k=s` gives `u ∈ W^{s-1,2}`;
then `D²h = u·Dh ∈ W^{s-1,2}`, so `h ∈ W^{s+1,2}`. Iterating from `s=2` gives `h ∈ D^∞`. ∎

## 8. Refutations and corrections carried to the parent

**8.1 The workflow's licensing premise is false, but its goal is reachable from another source.**
The k6 task holds that reading Asterisque 144 VII.10.3 (pp. 162–167), VII.9.3/9.6, VII.11.8/11.9 and
Publ. IHES 49 `[H,IX]`/`[H,II-III]` makes Herman 11.3 a *read* theorem. It does not: 10.3's printed
proof invokes the *global* `[H,IX]` for existence and openness (10.1, the *Schéma*, steps 1–2), and
the sibling [h4-k6-herman-read-publ-ihes-ix-ii](h4-k6-herman-read-publ-ihes-ix-ii.md) reads IX.5.1
down to the **Annexe** `(2.2)/(2.3)/(5.2)`, a Nash–Moser/KAM theorem that is not on the list. **But**
the existence half is *not* thereby stuck: Herman supplies a self-contained Schauder–Tychonoff proof
of `LOCAL` in Asterisque 103–104 IV.4.2 (§6 above), and §4's clopen argument turns `LOCAL` into the
theorem. So the existence of `C_ψ` rests on Schauder–Tychonoff + 3.8.1, which are standard, **not** on
Arnold (5.2). This *corrects* the previous pass, which concluded the existence half "bottoms out at
Arnold (5.2)"; it bottoms out there only if one insists on the printed proof.

**8.2 The sibling's Annexe-free route (read-publ-ihes-ix-ii §D) is circular — retained.** Using
`h ∈ C^{1+ε}` from IX.5.1 step 1 and then the `W^{2,2}` a priori inequality fails: (3.2) contains
`(D Log Df∘h) h''`, in `L²` only if `h'' ∈ L²`; and applying 8.3 at `k=1` to the differentiated
equation `φ'∘R − φ' = (Dw∘h)h'` needs its `L²` right side in `W^{1,2}`, i.e. `h'' ∈ L²` again — the
conclusion sought. The Schauder route avoids this by never bootstrapping from `C^{1+ε}`: Schauder on
the compact `K_{r-1+β}` produces a genuine `C^{r-1+β}` conjugacy directly, at the price of the
proximity hypothesis `||f−R_α||_{C^{r+β}} <= ε_{r+β}γ` (weaker constant, stronger hypothesis — exactly
what Herman's *Remarque* 2 means by "une moins bonne valeur de `c1`").

**8.3 No claim about the A.2 constants.** This leaf proves the conjugacy and the bounds (1)–(3). It
says nothing about `(5.8, 0.081)`, threshold `29/80`, or the λ-free pair `(5, 0.154)`, which are
separate leaves. Source check: 10.2's `c1 = r × 9.6628...` and the golden-ratio values
`r = 1.22005...`, `c1 = 11.7891...` (10.3 *Remarque* 1) match the program's exact computation.

## 9. Named `sorry` and joins

`sorry` (steps read or taken from outside; none algebraic, none a case split):

- **`SCH`** (`schauder_tychonoff_fixed_point`). A continuous self-map of a compact convex subset of a
  locally convex space has a fixed point. Textbook. Used to close 4.7.
- **`LDE`** (`linear_difference_equation_3_8_1`, *the miracle*). `L_α = (I − ·∘R_α)^{-1}` on
  `C^{r+β}` loses exactly one derivative, with constant `C_β γ^{-1}` independent of `α`; source
  Asterisque 103–104 3.8.1, read (the `L²` analogue 8.3/9.3 is proved in the sibling
  [read-9-3-9-6-c1](h4-k6-herman-read-9-3-9-6-c1.md) §1).
- **`CMP`** (`composition_estimates_2_7`). 2.7.2/2.7.3 (product and composition estimates in
  `C^{r+β}`) and the approximation operators 2.5/2.6 with 3.7. Read; standard.
- **`ASC`** (`compactness_of_K_ascoli_morrey`). `K_{r-1+β}` is compact in `C^{r-1}`. Textbook.
- **`AUN`** (`arnold_uniqueness_rotation_shift`). `ρ(R_μ∘g) = ρ(g) = α` (α irrational) `⟹ μ = 0`.
  `[H,III.4.1.1]`; proved by hand in the sibling leaf Part A.3. Used in 4.7.
- **`R3`** (`rotation_number_shift_parametrisation`). The shift `F_α^∞ ≅ D^∞(T,0)`. Proved by hand in
  the sibling leaf Part A. Used for the connectedness of `B`.
- **`R4`** (`sobolev_compactness_rellich`). `W^{2,2}(T)` embeds compactly in `C^1(T)`. Textbook.

All analytic steps (8.2/8.3 by Fourier, the second-derivative chain rule, the Green and two-arc
bounds, the a priori chain, the `C^{r+β}` Schauder proof 4.2–4.7 of `LOCAL`, the path `g_t`, the
`D^{3,2}` compactness pass, uniqueness, the continuity of `f ↦ h` on `W` in `C^1`, and the `H`-bootstrap)
are proved by hand above; none is a join by reading.

## 10. What is NOT claimed

- **No reproof of Schauder–Tychonoff, of 3.8.1, or of the standard facts.** These are the residual
  inputs and the reason `strict_closed = false`.
- **No second agent check** of this argument; the project's strict rule requires one, so the leaf is
  `proved-conditional`, not closed.
- **No claim about 11.3** or the A.2 constants.
- **No area form, intersection property or period comparison** is used; 10.3 needs none.
- **No claim about the real three-body return map** (k1–k4, h42/h44).
- The boundary `y = c1` is covered by §5; the statement is not weakened to `y < c1`.

## 11. Checks

```
uv run chemlean three_bodies/leaves/h4-k6-herman-read-10-3-conjugacy.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-read-10-3-conjugacy.chem.py
uv run ruff check three_bodies/leaves/h4-k6-herman-read-10-3-conjugacy.chem.py
```

Exact results (this pass):

- `chemlean` exits 0 and prints the constants `k = 0.2161738021 ± 2.8e-11`,
  `c1/r = 9.662819993 ± 2.3e-10`, `r(golden) = 1.220046282 ± 8e-11`,
  `c1(golden) = 11.78908761 ± 2.9e-09`, then `not finished (20 theorems; resting 9 on sorry, 2 on
  assumptions)`.
- `--sorries` lists exactly the seven named sorries above: `schauder_tychonoff_fixed_point`,
  `linear_difference_equation_3_8_1`, `composition_estimates_2_7`, `compactness_of_K_ascoli_morrey`,
  `arnold_uniqueness_rotation_shift`, `rotation_number_shift_parametrisation`,
  `sobolev_compactness_rellich`; the two assemblies `local_conjugacy_near_the_rotation_via_schauder`
  and `local_conjugacy_10_3` rest on them (hence "9 on sorry"). The two `show` scalar checks in
  `local_conjugacy_near_the_rotation_via_schauder` (`derivative_loss_is_exactly_one`,
  `schauder_beta_range`) are proved, not sorry.
- `ruff check` passes.

No `sorry` was replaced by finitely many cases; each names the step it stands for. No float run is
used as proof. Full-repo checks (ruff, pytest, `general_theorem.chem.py --sorries`) belong to the
final judge.
