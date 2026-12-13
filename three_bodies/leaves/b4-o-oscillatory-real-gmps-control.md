# b4-o-oscillatory-real-gmps-control: U and LS from GMPS, with the constants named

Group **o-oscillatory** (serves O1, O2, O3 and the cross-node assembly). Residual IDs covered:
**o-oscillatory-r49**, **o-oscillatory-r52**. Program:
[b4-o-oscillatory-real-gmps-control.chem.py](b4-o-oscillatory-real-gmps-control.chem.py)
(21 theorems; 5 named `sorry`s; the rest exact).

**Status: proved-conditional, on four named joins.** U (the pair-size sandwich and the far gap
`|Q| >= 2|q0-q1|`) is derived from the paper's own statements with the constants named. LS (symbol
to apocentre) is derived as an *existence* statement; its rate is **not** in the paper, and that is
the one named failure of the task's demand for a constant. Strict closure: **no** — the four joins
are read-only joins and the LS rate is open.

## 0. What the task asked, and what this leaf did

The lemma asked: from GMPS sections 5, 7 and 9 to 12 and Propositions 6.4 and 6.5, derive U and LS
with named constants; verify Theorem 1.4, the trip/turn dictionary and the scaling; then prove A1
(a real GMPS oscillatory orbit meets the frozen Case II gate with all gaps above the prescribed `d`).
"If a constant is not uniform, the lemma must name the exact failing step rather than continue to
quote GMPS."

I read the paper (Section 1). The planner had not. This turned the two sorries
`gmps_uniform_control` and `gmps_symbol_size` of the earlier leaves (c2-m1-a3, c5-s2tail-A1) from
"unread" into statements pinned to named equations, and it locates the one constant the paper does
not give.

## 1. Sources, and what was read

| Source | Status |
| --- | --- |
| GMPS = M. Guardia, P. Martin, J. Paradela, T. M. Seara, *Hyperbolic dynamics and oscillatory motions in the 3 Body Problem*, arXiv:2207.14351v1 (28 Jul 2022), 107 pp. | **Read.** The full PDF was converted with `pdftotext` and the ar5iv HTML was read. The sections and equations used are listed in the program header and in Section 2 below. |
| GMPS Thm 1.3, Thm 1.4 (Section 1.1) | read (statements and the paragraph on "|q0 − q1| approximately constant"). |
| GMPS Section 3 (Jacobi, Delaunay, Poincare; eqs (5)–(21)) | read. |
| GMPS Section 4 (manifold at infinity; Thm 4.3, Thm 4.5, Thm 4.7) | read (statements (36), (44), (51) and the surrounding text). Proofs of Sections 7, 8 not audited. |
| GMPS Section 5 (McGehee; Thm 5.2, Thm 5.4) | read (statements and eq (54), the `L = L0 + (x^2−y^2)/(2ν)` line). Proof in Section 11 not audited. |
| GMPS Section 6 (return map; Prop 6.4, Prop 6.5, Thm 6.1, Thm 6.3) | read (statements and the discussion after Thm 6.3). Proof of Prop 6.4 is Section 12.2; skimmed, not audited. |
| `three_bodies/leaves/c2-m1-a3-fixed-pair-oscillatory-orbit-exists.md`, `c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.md`, `three_bodies/leaves/CORE-c2-m1.md`, `CORE-c5-s2tail.md` | **read.** Sibling leaves; their joins are the ones this leaf re-derives. |
| `three_bodies/leaves/b4-o-oscillatory-cycle-calculus.chem.py`, `o6-peaks-diverge-along-cycle.md`, `o2-visit-peak-time-lower-bound.md`, notes 38, 39, 41, 142, 143 | read (the binding/peak identity reused in Section 5). |
| Fejoz 2002, Zhao CPAM, Herman's question | **not read here.** Nothing in this leaf rests on them. |

No float run is used. Every join a program does not check is a named `sorry` (Section 8).

## 2. The GMPS setting, in the repo's notation, with the equations read

Planar, `G = 1`, masses `m0, m1, m2 > 0`, `m0 != m1`. Jacobi coordinates (Section 3.1):
`Q1 = q1 − q0`, `Q2 = q2 − (m0 q0 + m1 q1)/(m0 + m1)`. The pair `{0,1}` is the inner pair and
body 2 the far one.

* **Delaunay.** Actions are `L` (squared semimajor axis) and `Γ`; eccentricity is (eq (10))
  `e_c = sqrt(1 − Γ²/L²)`. The inner separation is (eq (11)) `ρ̃ = L² (1 − e_c cos E)`.
  The regime is `r̃ ≫ ρ̃`, `G ≫ Γ`, where `r̃` is the far distance and `G` its angular momentum.
* **Poincare.** (eq (15)) `η = sqrt(L−Γ) e^{iφ}`, `ξ = sqrt(L−Γ) e^{−iφ}`, so
  `η ξ = L − Γ` and `e_c = (1/L) sqrt(ξη) sqrt(2L − ηξ)`. The Hamiltonian is `K̃` (eqs (16)–(18));
  the equations of motion are (eq (20)).
* **Energy.** For an orbit of the oscillatory set the energy is fixed:
  `K̃ = −ν/(2 L0²)` with `L0 ∈ [1/2, 2]` and total angular momentum `Θ ≫ 1`. The restricted
  infinity manifold is (eq (21)) `E∞ = {L = L0, r̃ = +∞, ỹ = 0, (η,ξ) ∈ U, λ ∈ T}`.
* **Thm 4.3.** On the domain `|η0| Θ^{3/2} ≤ %*`, `|δη| Θ³ ≤ %*`, the invariant manifolds of
  `P_{η0,ξ0}` are graph parameterizations with `|Y*| ≤ Θ^{-3}`, `|Λ*| ≤ C Θ^{-6}`,
  `|α*| ≤ Θ^{-3}`, `|β*| ≤ C Θ^{-3} ln Θ` (eqs (36)–(41)). In particular the Poincare coordinates
  are `O(Θ^{−3/2})` small on the graph pieces.
* **Thm 4.5 / Thm 4.7.** Scattering maps `S^j` on `T × [1/2,1] × D̃`, `D̃ = D_{%Θ^{−3/2}}(0,0)
  \ D_{%Θ^{−2}}(η_bad,η_bad)` (eq (44)); the change `Υ` and the isolating block rectangle `R`
  (eq (51)) with expansion `λ_S ≳ κ̃^{−1}`.
* **Section 5.1.** McGehee `r̃ = 2/x²`. On the energy level, exactly (not integrated),
  `L = L0 + (x² − y²)/(2ν) + O₂(x², y²)`. The system is (54) with `ẋ = −K0 x³ y (1 + …)`, so
  `ẋ = 0` iff `y = 0`: a **turn** of the far radial coordinate is `y = 0`.
* **Thm 5.2 / Thm 5.4.** Normal form `q̇ = q((q+p)³ + O₄)`, `ṗ = −p((q+p)³ + O₄)`, with
  `W^s(E∞) = {q = 0}`, `W^u(E∞) = {p = 0}`, and the local-map bounds `q^{1+Ca} ≤ p₁ ≤ q^{1−Ca}`.
* **Section 6.** Sections `Λ±_{a,δ}` (eq (57)), blocks `Q^i_δ = {0 < p < δ, 0 < τ < δ, z ∈ R}`
  (eq (65)), return map `Ψ` (eqs (66)–(67)). **Prop 6.4**: horizontal rectangles `H_n` with
  half-widths `h_{1,n}^± → 0` uniformly in `n`, `H_n → {p = 0}`; vertical rectangles `V_n` with
  `v_{1,n}^± → 0`. **Prop 6.5**: the cone field (H2). **Thm 6.1/6.3**: `X ⊂ Q²_δ` with
  `h ∘ F|_X = σ ∘ h`.
* **After Thm 6.3** (quoted): "the symbol in N keeps track of the proximity of the corresponding
  strip … to the invariant manifolds of infinity. That is, the larger the symbol the closer the
  strip is to the invariant manifolds. This implies that these points get closer to infinity."

## 3. U, the pair-size sandwich, with the constants named

**U1.** On every orbit of `X` and for **all** real `t`, `c1 L0² ≤ |q0 − q1| ≤ c2 L0²` in the
scaled `ρ̃` units, hence `c1' L0² ≤ |q0 − q1| ≤ c2' L0²` in the original units (the two constants
differ by the fixed factor `μ1 m0 m1` of eq (8)).

The constants and where they come from:

* `L = L0 + (x² − y²)/(2ν) + O₂(x², y²)` is a **pointwise** identity on the energy level
  (Section 5.1), so `|L − L0| ≤ L0 d` with `d = O((x_max² + y_max²)/L0)`, where `x_max, y_max`
  are bounded on the compact block of Thm 4.7 (eq (51)) and the local map of Thm 5.4. This is
  uniform in `t` precisely because the relation is functional, not accumulated drift.
* `e_c = O(Θ^{−3/2})` on the domain (`|η|, |ξ| ≤ %* Θ^{−3/2}`, Thm 4.3; in the block, `J ≤ κ̃`
  and `e_c = O(κ̃^{1/2})`, Thm 4.7). Write `e_c ≤ ε` with `ε = O(κ̃^{1/2})`.
* GMPS eq (11): `ρ̃ = L² (1 − e_c cos E)`, with `|cos E| ≤ 1`.

Then, **checked exactly** (`the_pair_size_sandwich`), for `L0(1−d) ≤ L ≤ L0(1+d)`, `0 ≤ e_c ≤ ε`,
`|cos E| ≤ 1`:

    L0² (1−d)² (1−ε)  ≤  ρ̃  ≤  L0² (1+d)² (1+ε).

So `c1 = (1−d)²(1−ε)`, `c2 = (1+d)²(1+ε)`, and both tend to `1` as `Θ → ∞`
(`the_pair_size_window_shrinks_to_one` shows `c2 < 4` for `d, ε ≤ 1/2`; `c1 > 0`). The constants
depend only on `d, ε`, hence on `Θ`, and not on time or on the symbol.

**U2.** On every orbit of `X` and for all `t`, `|Q| ≥ 2 |q0 − q1|` (indeed `|Q| ≳ Θ²`).

* The far body is near-parabolic with mass parameter `μ = μ2 m2 (m0+m1)` (eq (8)) and angular
  momentum `G = Θ − L + ηξ` (eq (16)), so `G ≈ Θ − L0 ~ Θ`.
* The periapsis of a near-parabolic Kepler orbit is `r_p = G²/(2μ)`; **checked**
  (`the_parabolic_periapsis_is_G_squared_over_two_mu`): `G² ≥ 4 μ c2 L0²` gives `r_p ≥ 2 c2 L0²`.
* `Θ` exceeds the explicit threshold `g0 + L0(1+d)` with `g0² = 4 μ c2 L0²`
  (`a_threshold_on_G_gives_the_far_gap`).

So `r̃ ≥ 2 ρ̃ ≥ 2 |q0−q1|` once `Θ` is large. The pointwise lower bound on the periapsis along a
whole `X`-orbit (not only on the graph pieces) is join **U2** below.

## 4. LS, symbol to apocentre — and the exact failing step

**LS.** There are increasing functions `r_-, r_+ : N → (0, ∞)` with `r_-(w) → ∞` such that the
far-body apocentre on the `k`-th return of an orbit of `X` with symbol sequence `ω` lies in
`[r_-(ω_k), r_+(ω_k)]`.

Derivation read off the paper:

* The symbol `ω_k ∈ N` indexes the strip `H_n`. By **Prop 6.4**, `sup_{H_n} p = h_{1,n}^+ → 0`
  uniformly, and `H_n → {p = 0}`; by **Thm 5.2**, `W^u(E∞) = {p = 0}`, and `p=0` is the manifold
  along which the trajectory reaches infinity. So the symbol size is a **proximity coordinate to
  `W^u(E∞)`**: smaller `p` means the return runs closer to the infinity manifold.
* The apocentre of the excursion, `R_max`, is a strictly decreasing function `Φ` of that
  proximity `p` with `Φ(p) → ∞` as `p → 0+`. **Checked** (`a_shrinking_strip_increases_the_apocentre`,
  `a_strip_below_the_threshold_exceeds_any_target`): `h_{n+1} ≤ h_n` and `Φ` decreasing give
  `Φ(h_{n+1}) ≥ Φ(h_n)`; and for every target `T`, `Φ(p_T) > T` and `h ≤ p_T` give `Φ(h) > T`. So
  `r_-(n) := Φ(h_{1,n}^+)` is increasing and `r_-(n) → ∞`, and `r_+(n) := Φ(h_{1,n}^−)` bounds from
  above.
* The dictionary is the one after Thm 6.3: one shift step = one return = one excursion = one turn
  beyond `S1`; a bounded symbol sequence gives a bounded orbit; a sequence unbounded on one side
  gives OS on that side.

**The exact failing step (named).** Prop 6.4 fixes **no rate** for `h_{1,n}^+ → 0`. Its proof
(Section 12.2) builds the strips by iterating the return map `Ψ` with Lipschitz bounds and no
explicit `n`-dependence. Hence `r_-(n)` **exists but is not explicit**: the task's demand for a
named constant is met for U and **not met for LS by the published paper**. This is the honest
finding: one should not claim `r_-(n) = c n^a` for any `a` from GMPS. A rate would need either an
explicit estimate in the Section 12.2 construction or a separate lower bound on the excursion
length in terms of the strip index, which the paper does not give.

## 5. The trip/turn dictionary and the scaling

**Scaling (checked exactly).** `x → s x`, `t → s^{3/2} t` maps Newtonian solutions to solutions
with `G = 1`, masses fixed. Consequently:

* a length scales by `s`; the pair Kepler axis `a = m_i m_j/(2W)` scales by `s`
  (`the_pair_axis_scales_like_a_length`);
* an action scales by `s^{1/2}`, so `L → s^{1/2} L` (`the_action_scales_like_a_square_root`);
* `K = 2 W M L²` is **invariant** (`K_is_scale_invariant`), so the whole gate, being a condition
  on `K`, is scale free;
* `E → E/s` keeps the sign (`the_scale_keeps_the_energy_negative`), so `E < 0` and NOHIT survive.

Hence "`d` small relative to the binary" is no loss: for every `d > 0` there is a scale with
NOHIT(`d`). This is join J-S of c5-s2tail-A1, now checked as arithmetic.

**Turn.** By Section 5.1, `ẋ = 0 ⟺ y = 0`: a turn of the far coordinate. At a turn the binding is
`β = 1/M − j/(2M²)` (`the_binding_at_a_turn`, the peak identity of
`b4-o-oscillatory-cycle-calculus`), and the peak sandwich `3/4 ≤ β M ≤ 1` gives: a small symbol
binding `β < b0 = 3/(4T)` forces a turn above `T` (`a_small_binding_gives_a_high_turn`). This is
the exact turnover used by O2/O6: LS feeds the symbol to `β`, and `β` bounds the turn height.

## 6. A1: the frozen Case II gate

A1 is the dynamic statement that for masses `m0 != m1` with `m_k < m_i/2` and `d` in the window
`2 a m_k/m_i < d < a(1 − e_max) − η` of note 107, every OS orbit of `X` keeps all gaps `≥ d` for
all time. The **algebra** is checked (part 6 of the program):

* `2 m_k < m_i (1 − e)` is forced by the window, so the far-mass hypothesis is **necessary**
  (`the_gate_window_needs_a_far_mass_below_half`);
* `d W > A` and `2 W d ≤ m_i m_j` (with `A = m_j m_k`) force `2 m_k < m_i`
  (`the_A1_alterations_are_arithmetic`), the L1 of `m2-frozen-reduces-to-M1`.

The **dynamic** step (gaps `≥ d` for all `t` on `X`, and Theorem T giving kind O) is join **A1**,
identical to `gmps_regime_and_uniform_control` of c5-s2tail-A1; it is not re-proved here. With U1
(pair size) and U2 (far gap) in hand, A1 reduces to: the three gaps along a whole `X`-orbit are the
inner separation `ρ̃` (bounded below by U1) and the two `k`-gaps (bounded below by U2), and the
isolating block keeps the orbit in the perturbative regime for all time. That is exactly the content
of the paper's horseshoe; it is a read-only join.

## 7. The program and its output

```
$ uv run chemlean three_bodies/leaves/b4-o-oscillatory-real-gmps-control.chem.py
three_bodies/leaves/b4-o-oscillatory-real-gmps-control.chem.py: not finished
  (21 theorems; resting 6 on sorry, 16 on assumptions)

$ uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-real-gmps-control.chem.py
  ... lists exactly the five theorems below.
```

`--sorries` lists: `gmps_setup_and_domains`, `gmps_pair_size_for_all_time`,
`gmps_far_distance_for_all_time`, `gmps_symbol_to_apocentre`, `gmps_orbits_meet_the_case_II_gate`.
"Resting 6 on sorry" counts the final assembly theorem as well.

## 8. Joins no program checks (the named `sorry`s)

| Sorry | Statement | Read? |
| --- | --- | --- |
| **U1** `gmps_pair_size_for_all_time` | `c1 L0² ≤ ρ̃ ≤ c2 L0²` for all `t` on `X`, with `c1 = (1−d)²(1−ε)`, `c2 = (1+d)²(1+ε)`. | **Read** (eq (11), Section 5.1 `L = L0 + (x²−y²)/(2ν)`, Thm 4.3 (36)). Not a single quoted theorem; the assembly over the block and the local map is the join. |
| **U2** `gmps_far_distance_for_all_time` | `r̃ ≥ c Θ² ≥ 2 ρ̃`, i.e. `|Q| ≥ 2|q0−q1|`, for all `t` on `X`. | **Read** (Section 3.1 regime, Thm 4.5, Thm 5.4). The all-`t` periapsis floor along a whole orbit is the join. |
| **LS** `gmps_symbol_to_apocentre` | increasing `r_- ≤ r_+`, `r_-(n) → ∞`, apocentre on the `n`-th return in `[r_-(n), r_+(n)]`. | **Read** (Prop 6.4, Thm 5.2, the discussion after Thm 6.3). **No rate for `h_{1,n}^+ → 0`** — the named failing step. |
| **A1** `gmps_orbits_meet_the_case_II_gate` | the OS orbit of `X` keeps all gaps `≥ d` and is a frozen Case II orbit of kind O. | **Read** via c5-s2tail-A1; the isolating-block uniformity is the join. |
| `gmps_setup_and_domains` | the setting of Thms 1.3, 1.4 and Sections 3–4. | **Read.** |

Everything else in the program is exact: the scaling arithmetic, the U pair-size sandwich, the
parabolic-periapsis bookkeeping, the LS monotonicity, the binding/turn step, and the A1 gate window.

## 9. What this does for O1, O2, O3, and what remains

* **O1 (infinitely many returns).** The GMPS `X` supplies an orbit with infinitely many returns;
  the scaling (checked) makes its NOHIT(`d`) hold for the repo's `d`; U1/U2 give the gaps. The
  remaining gap to O1's exact-rational demand is unchanged from `c5-s2tail-A1`: `X` is a Cantor set
  times a circle, and nothing here shows it contains a rational point (that is O2/T3 territory).
* **O2 (peaks diverge).** LS is the symbol-to-size map O2 needs; this leaf shows it exists but gives
  no rate (Section 4), so O2's "for every bound some peak exceeds it" is met only as existence, not
  constructively. O6's binding/peak step (Section 5) converts a symbol to a peak once a binding
  bound is known.
* **O3 (compact transitions).** The dictionary (one shift = one return = one excursion = one turn)
  is the transition rule; validating the transitions is the content of the isolating block
  (Thm 4.7, Prop 6.4/6.5) plus the local map (Thm 5.4), which this leaf reads but does not audit.
* **Still open.** (i) an explicit rate for LS; (ii) a rational point of `X` or of a related
  hyperbolic set; (iii) auditing the Section 7 and 12 proofs that U1, U2, A1 rest on; (iv) same-pair
  behaviour when the inner pair has equal masses (GMPS needs `m0 != m1`). None of these is closure.
