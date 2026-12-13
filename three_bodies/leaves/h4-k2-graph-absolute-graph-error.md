# h4-k2-graph-absolute-graph-error. Absolute smallness of the graph and the return error, uniform in `d`

Lemma `h4-k2-graph-absolute-graph-error`, new-math. It serves k2-graph and the parent H41/H6
route. Program: [h4-k2-graph-absolute-graph-error.chem.py](h4-k2-graph-absolute-graph-error.chem.py)
(18 theorems; `--sorries` lists two). Sources are named below with their read status.

**Status: reduced, with one premise of the assigned strategy refuted.** The strategy asks to
"avoid exponential smallness altogether" and to make the return error `e` absolutely small by
choosing `p` small, uniformly in `d`. That is **false as posed**. The return error in the shear
variable `j = t/d` is the `t`-drift divided by `d`, so it carries a power `1/d`; on the floor
`d >= exp(-a/p³)` this is `exp(a/p³)`, and absolute smallness of `e` needs the drift to be
exponentially small with a rate **above** `q a`, not merely power-small. The number `q` is the
`d`-power loss of the drift in the `C⁵` norm: `q = 1` from the units alone, `q = 17/2` from the
`C⁵` comparison (E3 / J-loss), and `q = B` from note 185 §4 (6). The lemma is cut into named
inputs (drift bound, CH-lambda, normal form, patch) and one route is not written (the multi-step
shear transform). **No statement about the real map is closed.**

This leaf does **not** use the invariant density or the flux; those remove the twist weight `M`
from the **chart** estimate and belong to the sibling
[r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md) (Lemma C,
Lemma D). This leaf supplies the absolute bound on `||e||_{C⁵}` that Lemma C consumes as the one
input `N`. That separation is the point of the strategy and is kept here. What is refuted is only
the claim that this absolute bound is free of exponential smallness; it is not, because of the
unit `j = t/d`.

## Sources and joins

Read for this leaf:

* [Note 184](../notes/184-b-polar-band.md), section 3: the `T = t/p¹²` chart, the fast/slow
  eigenvalues `1 ± κ p⁵`, the graph-transform iteration, the `O_d(p^N)` remainder, and the
  sentence "Only the exact error changes `t`". **Read.** Its constants are `O_d`; the task says
  they are not sufficient, and section 1 of note 184 ("require `C(d) p^r < d`") confirms the
  `d`-dependence is real.
* [Note 185](../notes/185-b-shrinking-band.md), section 3: "a circuit or any part of it changes
  `t` by `O(p⁻⁵ exp(−b₀/p³))` from the sole term `F`", and (1) `F = O(exp(−b₀/p³) ξ³)`. **Read.**
  This is the `C⁰` statement; its constant is not made `d`-free.
* [Note 185](../notes/185-b-shrinking-band.md), section 4, formula (6): "In `j,z` coordinates and
  lifted `λ` the difference from the map without `F` is bounded in `C⁸` by `C ε⁻ᴮ exp(−b₀/p³)`",
  with `ε = p d`. **Read in the note.** This is the derivative-accurate form and it carries the
  `d`-power loss `ε⁻ᴮ = (p d)⁻ᴮ`, i.e. a `d`-loss `d⁻ᴮ`. Section 5's cutoff `a(B+J+10) < b₀`
  absorbs it. This is the correction the first draft missed.
* [Note 185](../notes/185-b-shrinking-band.md), formula (5), and the centred-chart reading in
  [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md) section 1: `p³ω = P(D(t))(1+r)`,
  `||r||_{C⁸(j,z)} <= C p⁴` with `C` free of `p,d`; and "the absolute twist in `j` is comparable
  to `p⁻³ d^(−3/2)`". **Read through the r3 leaf, not re-read in the note.**
* [r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md), sections
  1 to 6: the target shape `||e₂||_{C⁵} <= Cs p⁻⁵ exp(−(b₀−a)/p³)`, reached from E1 (rate `c0`,
  `d`-free), E2 (no `j`-drift in the normal form), E3 (comparison with `d`-loss `d^(−17/2)`), with
  `b₀ = 3c₀/4 − 15a/2` and `a < 3c₀/40`. **Read.** Its J-units/J-loss joins are exactly the `q`
  used here.
* [r3-k2-graph-obstruction-d-below-exp-threshold](r3-k2-graph-obstruction-d-below-exp-threshold.md),
  sections 1 to 4: `M ~ p⁻³ d^(−3/2)`; the relative threshold `a < 2b₀/5` on the `t` reading; the
  note that the `j` reading would be `2b₀/3`. **Read.** Its (L) is an unproved, source-less lower
  bound; nothing here rests on it.
* [r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md),
  sections 1 to 9: the shear chart `(λ,r)`; Lemma C and Lemma D; the absolute input
  `N <= 1/(60κ+60)`; `κ <= 6`. **Read.** It supplies the downstream consumer of this leaf.
* [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md),
  sections 1 to 5: the averaging rate `c0` is free of `d` given CH-lambda (open there). **Read.**
* [r3-k2-graph-shear-chart-relative-c1](r3-k2-graph-shear-chart-relative-c1.md), sections 1 to 5:
  the shear chart `(λ, r)`, `M = max|ω₀^(k)|`, `κ = M/min|ω₀'|`. **Read.**
* [h41-graph-transform-gap](h41-graph-transform-gap.md), sections 1 to 6: the direct graph
  transform and its hypotheses (A1) to (A6), including (A2) `||D^k(F−id)|| <= C p⁹` with `C` free
  of `d`. **Read.**

Quoted, not read / not used as proof:

* Hirsch–Pugh–Shub, Fenichel: **not read, not used**. The graph transform here is the direct one
  of note 184.
* Faa di Bruno, Leibniz, the chain rule, the inverse function theorem, `exp(z) >= z^m/m!`:
  **textbook, from memory**. `exp`-beats-power is a named `sorry` in the program.
* The existence theorem for the invariant graph as a *manifold* (normal hyperbolicity): **not
  used**; only existence of a `C⁵` graph with a stated size.

Joins that no program checks (in addition to the two program `sorry`):

* **J-drift.** The `t`-drift of one circuit, in `C⁶(λ,j,z)`, with the `d`-power loss `q` and rate
  `c0` free of `d`. `C⁰` is note 185 §3; the derivative-accurate form is note 185 §4 (6)
  (`q = B`) and E3 of the exp-small-drift leaf (`q = 17/2`). Section 3 converts the chart
  derivatives to `(λ,j,z)`; the loss `q` itself is not derived here and is the open join.
* **J-CH.** CH-lambda of the nf-chart leaf, hence `c0` free of `d`. Open there.
* **J-normal.** The fast pair has eigenvalues `1 ± κ p⁵`, and the nonlinear remainder has `C⁷`
  norm `p¹²`, with constants free of `d`, in any fixed chart of the band. Read from note 184 §3
  (stated there with `O_d`; the `d`-free form is the obligation).
* **J-patch.** The two sections `θ = 0` and `θ = π` patch with a `d`-free factor. From the
  exp-small-drift leaf §6, read; not checked.
* **J-rate.** `exp` beats every fixed power (program `sorry`).
* **J-chart.** Note 185 §5's rescaling: `T = t/p¹²` is replaced by `T' = j/ε¹²`, `ε = p d`. Read
  in the note; used in section 4.

## 1. The statement

Fix masses (inner masses unequal, floor one) and the constant `p`. Let `d ∈ (0, d₀]`, `y = 1/p³`,
and let `0 < a` be the floor parameter: `exp(−a y) <= d <= d₀`. Use the section and chart of note
184: coordinates `(λ, t, z)` on `S¹ × [2d, 5d] × R⁴`, `z = (u₁,u₂,φ,v)`, and the band
`j = t/d ∈ [2, 5]`, with the chart interval `I₀ = {|j − 7/2| <= 2/5} ⊂ [2,5]`.

The return map on the section, in the shear variables `(λ, j)`, is

    G(λ, j) = ( λ + ω₀(j) + e₁ , j + e₂ ),        e = (e₁, e₂) periodic in λ.

`ω₀` is the model twist. On the band, in the centred chart, `p³ω = P(D(t))(1+r)` with
`||r||_{C⁸(j,z)} <= C p⁴`, `D(t) = t(I+I∞)/(2I²I∞²)`, so

    ω₀(j) = p⁻³ A (d j)^{−3/2} (1 + O(p⁴)),     ω₀^{(k)}(j) = O(p⁻³ d^{−3/2}),   k = 1..5,

with constants free of `p` and `d` (each `j`-derivative is `d` times a `t`-derivative, and `t`
enters only through `D(t)`; section 3). Hence `M = max_k sup|ω₀^{(k)}| ~ p⁻³ d^{−3/2}`, but the
twist **ratio** `κ = M / min|ω₀'|` is a ratio of derivatives of one smooth function of `j`, so it
is mass-only and bounded (`κ <= 6`, decision leaf §7).

**Lemma.** For every `ε₀ > 0` there is `p₀(ε₀, masses)`, independent of `d`, such that for
`0 < p < p₀` and every `d ∈ [exp(−a/p³), d₀]`:

1. the direct graph transform has a `C⁵` invariant graph `M` for the exact return map of the
   band;
2. the patched return `G` on `M` has `||e||_{C⁵} <= ε₀` and `|e₁| <= 1/100` mod 1.

## 2. What the strategy asks, and what fails

The assigned strategy says: *avoid exponential smallness altogether; use absolute smallness of
`e` and the bounded twist ratio.* The twist ratio does cancel (sibling leaf). But the absolute
smallness of `e` itself is **not** exponential-free. The reason is the unit: the shear variable is
`j = t/d`, so the `j`-row error is

    e₂ = δj = δt / d,

where `δt` is the change of `t` over one circuit. On the floor `d = exp(−a y)` the factor `1/d`
is `exp(a y)`, which grows faster than any power of `p`. Hence an **absolute** (`d`-free) power
bound on `e₂` is impossible, and even a `d`-free exponential bound `exp(−b y)` is not enough
unless its rate `b` beats the loss. Section 3 states the exact bookkeeping. This is the correction
this leaf carries; it agrees with note 185 §5 (`a(B+J+10) < b₀`) and with E3 of the
exp-small-drift leaf (`q = 17/2`).

Two further points. (i) The direct graph transform in the `T = t/p¹²` chart of note 184 is **not**
`d`-uniform: hypothesis (A2) of [h41](h41-graph-transform-gap.md) (a `d`-free `C p⁹` on the
derivatives of `F − id`) fails at every order `1..6` (section 4, Prop. 2). Note 185 §5 fixes this
by rescaling the base (`T' = j/ε¹²`, `ε = pd`), which makes the twist derivative `d`-uniform
(section 4, Prop. 3); the remaining `d`-uniformity input is then the **drift**, i.e. §3. (ii) The
task's phrase "the direct graph transform" must be read as one of two routes: the `T`-chart with
the twist split and an exponential rate (route i, written in h41), or a multi-step transform in
the shear chart where the cross term is the fixed one (route ii, not written).

## 3. The return error: one factor of `d`, and the rate `> q a`

**Lemma U (units).** Let `f(λ, t, z)` be `C⁶` on the band, and suppose its `λ`-, `I`- and
`z`-derivatives through order 6 are bounded by `K` (mass-only), where `I = I∞ + p²t`. Then in the
variables `(λ, j, z)`, `j = t/d`, the `C⁶` norm is at most `K'`, a `d`-free constant.

*Proof.* `∂/∂j = (dt/dj) ∂/∂t = d p² ∂/∂I`, and `|d p²| <= 1`. So each `j`-derivative is bounded
by the corresponding `I`-derivative. `λ`- and `z`-derivatives are unchanged. Leibniz for products
gives `K' = C₆ K`. QED (chain rule, textbook; join J-unit inside J-drift).

**H-drift (named input).** The per-circuit change `δt` of `t` of the exact return map, as a
function of `(λ, j, z)`, satisfies

    ||δt||_{C⁶(λ,j,z)} <= K_drift p^{−m} d^{−(q−1)} exp(−c0 y),     K_drift, m, q, c0 free of d.

*Source and honest status.* The `C⁰` case is note 185 §3: `δt = O(p⁻⁵ exp(−b₀/p³))` with constant
not made `d`-free. The derivative-accurate case is note 185 §4 (6), which bounds the `j,z`
difference in `C⁸` by `C ε⁻ᴮ exp(−b₀/p³)`, `ε = pd`; reading `δt = d · δj` turns the `d⁻ᴮ` of the
`j`-row into `d^{−(B−1)}` on `δt`, i.e. `q − 1 = B − 1`. E3 of the exp-small-drift leaf instead
uses `q = 17/2` at `C⁵` (`1 + 15/2`). So `q` is at least `1` and the exact value is not fixed; the
`C⁵` statement above is J-drift. `c0` free of `d` is J-CH.

**Proposition 1 (the units factor, and the rate threshold).**
On the band `e₂ = δj = δt / d`, so `δj` carries the extra factor `1/d = exp(a y)`. Hence

    ||e₂||_{C⁵} <= K_drift p^{−m} d^{−q} exp(−c0 y)
                <= K_drift p^{−m} exp(−(c0 − q a) y)      on d >= exp(−a y),

and `||e₂||_{C⁵} → 0` uniformly in `d` **iff** `c0 > q a`. The `λ`-row `e₁` is an angle and is
**not** divided by `d` by the unit, but its `C⁵` norm loses a `d`-power from the chain rule
(`d^{−(3/2+k)}` at order `k`, so `d^{−13/2}` at `k = 5`); its threshold `c0 > 13a/2` is dominated
by the `e₂` threshold `c0 > 17a/2`. Consequently:

(i) `c0 > q a` gives `||e||_{C⁵} → 0` as `p → 0`, uniformly in `d`, and `|e₁| <= 1/100` for small
`p`;
(ii) **no `d`-free bound, power or exponential, makes `e₂` small when the rate does not beat the
loss.** A `d`-free power bound `||δt|| <= K p^N` gives `||e₂|| <= K p^N / d = K p^N exp(a y)`,
which **grows** without bound for every fixed `N` (program
`b_no_d_free_power_of_p_bounds_the_drift_exponent`). Even a `d`-free exponential bound
`K p^{-m} exp(−b y)` gives `||e₂|| <= K p^{−m} exp((a − b) y)`, small iff `b > a`; that is the
`q = 1` reading, i.e. the `C⁰` units bound and **not** the `C⁵` bound, which needs `b > q a` with
`q = 17/2` (`a_the_c5_reading_q_equal_seventeen_halves`).

*Proof.* `j = t/d` gives `e₂ = δt/d`; `1/d <= exp(a y)` on the floor. The `λ`-row is the
`λ`-component of the same change, divided by nothing; its derivative loss is the chain rule of the
chart `(λ, r) → (λ, j)` in Prop. 3. For (ii): `p^N exp(a/p³) >= (a^{N+1}/(N+1)!) p^{N−3(N+1)}` by
`exp(z) >= z^{N+1}/(N+1)!` at `z = a/p³`, and `N − 3(N+1) = −2N−3 < 0` for every `N >= 0`. QED
(join J-rate for the `exp` bound).

**Consequence carried to the parent.** The absolute route's demand `||e|| <= ε₀` is **not** a
weaker kind of smallness than the exponential route; it is the same exponential smallness with the
twist weight removed. The exact thresholds (all three checked in the program):

| route | exponent to beat | threshold |
|---|---|---|
| absolute, `C⁰` units only (`q = 1`) | `a` | `c0 > a` |
| absolute, `C⁵` (`q = 17/2`) | `17a/2` | `a < 2c0/17` |
| relative, twist `M ~ d^{−3/2}` on top of `C⁵` | `(17/2 + 3/2)a = 10a` | `a < c0/10` |
| relative, twist on top of `C⁰` (`q = 1`) | `(3/2 + 1)a = 5a/2` | `a < 2c0/5` |

The last row is the number `2b₀/5` of the obstruction leaf (`b₀` there is `c0` here, on the `t`
reading). So the absolute route lowers the twist factor `5a/2` to `0`, giving `c0 > q a`; with the
`C⁵` loss `q = 17/2` this is `a < 2c0/17`, versus `a < 2c0/5` for the old relative route on the
`C⁰` reading. The H6 cutoff `a = c0/N`, `N = B+J+10`, covers the `C⁵` loss once `N > 17/2`, i.e.
`B + J > −3/2`, which holds (`B, J >= 2`; program `a_the_h6_cutoff_covers_the_c5_loss`). This
matches H-ROUND3's Route A (`a < 2c0/29` for the `C⁴`/Herman step, which is `q = 17/2` plus the
`C⁴` `6a`: `c0 > 17a/2 + 6a = 29a/2`).

## 4. The graph transform: two charts

Note 184 and h41 put `x = (λ, T)`, `T = t/p¹²`, and ask (A2) that `F − id` have derivatives of
orders 1 to 6 of norm at most `C p⁹` with `C` free of `d`. The `λ`-component of `F` contains the
twist `ω₀(T)`.

**Proposition 2 (the `t/p¹²` chart is not `d`-uniform).** With `ω₀ = p⁻³ A (d j)^{−3/2}` and
`T = dj/p¹²`,

    ω₀(T) = A p^{−21} T^{−3/2},       dᵏ/dTᵏ ω₀ = O( p^{12k−3} d^{−(3/2+k)} ).

At `k = 1` this is `p⁹ d^{−5/2}`; in general `12k − 3 = 9 + 12(k−1) >= 9` and the `d`-exponent
`−(3/2+k)` is negative. Since `d <= 1`, `d^{−(3/2+k)} >= 1`, so the order-`k` derivative is at
least `c p⁹ d^{−(3/2+k)}`. At `d = exp(−a y)` it is at least `c p⁹ exp((3/2+k) a y)`, which
exceeds `C p⁹` for **every** `d`-free `C` once `p` is small. So (A2) is false as a `d`-uniform
hypothesis. The `O_d` of note 184 is exactly this `d^{−(3/2+k)}`, not slack.
(Program: `c_the_t_chart_cross_term_exponent_at_order_k`,
`c_the_t_chart_cross_term_beats_p9_at_every_order`.)

**Proposition 3 (note 185's rescaled chart is `d`-uniform; the shear chart removes the cross
term).** Note 185 §5 rescales the base by `ε^{−12}`, `T' = j/ε¹²`, `ε = p d`. Then

    dᵏ/dT'ᵏ ω₀ = ε^{12k} dᵏ/djᵏ ω₀ = O( p^{12k−3} d^{11k−3/2} ) = O(ε^{12k} p^{−3} d^{−3/2−k}),

whose `d`-exponent `11k − 3/2` is positive for every `k >= 1` (at `k = 1` it is `19/2`). So in
note 185's chart the twist derivative is `O(p⁹ d^{19/2}) = O(ε⁹)`, uniformly in `d`, and (A2)
holds there. (Program: `c_the_note185_chart_makes_the_twist_derivative_d_uniform`.)

In the `(λ, r)` shear chart of the decision leaf, `r = λ₊ − λ − n − γ₀` is a chart on the ambient
section, and by its definition `λ₊ = λ + n + γ₀ + r` **exactly**, so `∂λ₊/∂r = 1`, independent of
`d` (program: `d_the_shear_chart_cross_term_is_one`). The base map is the fixed shear
`(λ, r) ↦ (λ + γ₀ + r, r)` plus the shear error `φ`, and the chart change `(λ,t,z) → (λ,r,z)` has

    ||Dᵐ j|| <= p^{3(m−1)} d^{(3/2)(m−1)} <= 1,     ||Dᵐ t(r)|| <= p^{3(m−1)} d^{(5/2)(m−1)} <= 1,

for every `m >= 1`, uniformly in `d` (program: `d_the_chart_change_derivatives_are_bounded`). So
the "coordinate losses" in this chart are `d`-free and at most one. **This is the route that makes
the graph transform `d`-uniform without an exponential twist rate**: the cross term is the fixed
`1`, so the only input is that `φ` be absolutely small (which the sibling Lemma C supplies from
absolute `e` plus zero flux and area).

**What is not written.** In the `(λ,r)` chart the base map is a *fixed shear*, not close to the
identity. h41's one-step Lemmas A/B (which need `||Dφ − I||` small) do not apply as stated. A
one-step ball invariance fails because `||D f_h⁻¹|| ≈ 2` at the shear. The standard repair is a
multi-step transform: after `N ~ 1/(κ p⁵)` steps the fast contraction `(1−κp⁵)^N ≈ e⁻¹` beats
the polynomial growth `Nᵏ` of the shear for `k <= 6`. That argument is **not written** here and is
**not** in h41. It is the substantive open piece of route (ii).

## 5. Assembly, conditional on the named inputs

Assume H-drift (with loss `q`), J-CH, J-normal, J-patch, and **either** (route i) the `T'`-chart of
Prop. 3 with `b₀ = c0` and `a(B+J+10) < c0`, **or** (route ii) the multi-step shear-chart transform
with `φ` absolutely small (sibling Lemma C, needing J-area and J-flux on `|r| <= 2`).

*Return error.* By Prop. 1, `||e₂||_{C⁵} <= K p^{−m} exp(−(c0 − q a)y)` and
`||e₁||_{C⁵} <= K' p^{−m} exp(−(c0 − 13a/2)y)`, so `||e||_{C⁵} <= K p^{−m} exp(−(c0 − 17a/2)y)`
and `|e₁| <= 1/100` for small `p`, provided `c0 > 17a/2`. Given `ε₀`, choose `p₀` with the bound
below `ε₀` (program `g_the_error_is_below_epsilon_for_small_p`, the `exp`-beats-power step). `p₀`
depends on `ε₀, K, m, c0 − 17a/2`, the masses, and not on `d`, because the bound carries no `d`
after the loss `17/2` is put into the exponent.

*Graph.* Route (i): note 185's rescaled chart (Prop. 3), with `a = c0/N`, `N = B+J+10 > 17/2`
  (program `a_the_h6_cutoff_covers_the_c5_loss`), so the drift error is `o(ε^J)`. Route (ii): the
  shear transform, with the chart-change derivatives `<= 1` (Prop. 3).

*Conclusion.* The lemma follows **conditionally**. But every step rests on a named input or an
unwritten proof: H-drift (with `q`) and J-CH for `e`; J-normal and route (i)/route (ii) for `M`;
J-patch for the patched return. **No step of the lemma is strictly closed**, and the assigned
strategy's exponential-free claim is false.

## 6. Consequences for the parent

* The `d`-uniform graph construction `S4(EXCL)` of H6 needs, in note 185's rescaled chart, the
  drift error `δj` to be `o(ε^J)`. With the `C⁵` loss `q = 17/2` this is `a = c0/N`,
  `N = B+J+10 > 17/2`, and it holds. The obstruction is **not** the twist (Prop. 3 makes it
  `d`-uniform) but the drift loss. H-ROUND3 records the same: Route A needs `a < 2c0/29` for the
  `C⁴`/Herman step; the `C¹` `C⁵` step needs `a < 2c0/17`.
* The absolute route's genuine gain is exactly the twist factor `3a/2`: it lowers the exponent to
  beat from `(q + 3/2)a` to `q a`, and no more. The old relative route's numbers `2b0/5`, `b0/49`
  describe the `C⁰` reading (`q = 1`) with and without the crude `C⁴` power; they are not the
  `C⁵` numbers (`2c0/17`, `b0/48`).
* The claim "exponential smallness altogether is avoidable" is **withdrawn**. The statement that
  does survive: the twist weight `M ~ p⁻³ d^{−3/2}` cancels from the `C¹` and `C⁴` chart
  conclusions (sibling Lemma C and the open `C⁴` sublemma), so the smallness condition is on `e`
  alone; but `e` is exponentially small with a `d`-power loss, so its rate must beat `q·a`.

## 7. What is not shown

* **H-drift, and the value of `q`.** The `C⁵` `d`-power loss `q` in the drift. `C⁰` is note 185
  §3; note 185 §4 (6) gives `q = B`; E3 gives `q = 17/2`. The three must be reconciled; nothing
  here decides the value (`1 <= q <= B`, and `q = 17/2` is the working value at `C⁵`).
* **CH-lambda, hence `c0` free of `d`.** Open in the nf-chart leaf (J-CH).
* **The graph transform, either route.** Route (i) is written in h41 but its hypotheses (A1) to
  (A6) are note-level; the `T'` rescaling is read from note 185 §5 (J-chart). Route (ii) needs the
  multi-step shear-chart transform, which is not written. The fast/slow eigenvalue statement
  `1 ± κp⁵` with `d`-free constants is J-normal (read, `O_d` in the note).
* **The patch.** J-patch, read only.
* **The `C⁴` sublemma.** Open in the decision leaf; used only for the downstream `C⁴` conclusion,
  not for `||e||_{C⁵}`.
* **Uniqueness / smoothness of the invariant manifold.** Not claimed; only existence of one `C⁵`
  graph.
* The numbers `q`, `K_drift`, `C`, `ε₀`-thresholds: not computed, not claimed sharp.

## 8. Run

    uv run chemlean three_bodies/leaves/h4-k2-graph-absolute-graph-error.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-absolute-graph-error.chem.py

Both print: `not finished (18 theorems; resting 2 on sorry, 15 on assumptions)`. `--sorries`
lists `b_exp_beats_every_fixed_power` and `g_the_error_is_below_epsilon_for_small_p`. The 15 "on
assumptions" are the `with given(...)` theorems; they check identities and inequalities, not the
real map. No float is used. No program checks the analysis; the hand proofs of sections 3 and 4
are the content, and they are complete given the named inputs (the loss `q` is J-drift).
