# b4-t-termination-flow-chazy-escape: the three-body flow layer under T3 (hardened)

Serves node **T3** of [LEAF_B.md](../../LEAF_B.md) and core problem **c4** of
[CORE-c4-t3.md](CORE-c4-t3.md), the integration residual ids **t-termination-r14** (Chazy partition),
**r15** (flow computable), **r16** (the two-quantifier escape), **r28** (a running-time modulus),
**r29** (the two textbook Chazy sorries) and **r30** (the escape refinement) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10. Kind: textbook, with a computation. Program:
[b4-t-termination-flow-chazy-escape.chem.py](b4-t-termination-flow-chazy-escape.chem.py)
(38 theorems; 11 rest on a named `sorry`, 16 on the assumptions of a case proof).

This is the second pass on the same lemma. It attacks the same statement, not a weaker one, and it does
**not** repeat the first pass's reduction. What is new is stated in section 0.

## 0. Status and what changed

**reduced. `strict_closed = false`.** Three changes over the first pass:

1. **One sorry eliminated (`r29`).** The first pass carried the hand identification
   `the_jacobi_split_of_the_energy_identifies_the_unknowns` (J-D) as a `sorry`. It is not a step. The
   split `E = E_pair + h - c` is now the **composition of two machine-checked bridges**: the halved
   kinetic vector identity `the_total_kinetic_energy_splits_as_K_pair_plus_h` and the potential naming
   `the_potential_splits_as_q12_plus_c`, together with the definitions `E = T - U` and
   `E_pair = K_pair - q12`. Both bridges are checked by the prover (section 2). The program's named
   `sorry` count drops from 12 to 11 (resting 13 to 12 on `sorry`, the assembly included).
2. **J-B proved by hand, without connectedness (`r14`).** The first pass and its sources proved "the
   close pair is fixed" by citing that the half line is connected. Section 2 replaces this with a
   complete elementary real-order argument (the close pair is locally constant, so its level set is
   both closed and open; the inf of the complement then gives a contradiction). It is carried as a
   named `sorry` in the program only because chemlean has no formalisation of the real order and its
   topology. The step now hides nothing: the full proof is in this file.
3. **The `r30` obstruction is hardened (`r30`).** The first pass asserted that zero-speed escape "is
   exactly node P2 and is not `Σ₁`". Section 5 now **proves (A)** that no positive-margin region of the
   §5 shape is ever entered on a zero-speed escape: entering it would force `G ≥ δ > 0` forever, hence
   `Φ_∞ ≥ δ > 0`, contradicting `Φ_∞ = 0`. This directly blocks the task's request to refine the `Π₁`
   matrix "including zero-speed escape where the outer energy margin vanishes". Section 5 also **reduces
   (B)** — that the zero-speed escapes are not `Σ₁` at all — to one named dynamical join (`E⁺` dense in
   `E`) plus the standard fact that `Σ₁` sets are open. The first pass's assertion becomes (A) proved and
   (B) conditional on a named join.

**Unchanged.** J1 (`r15`/`r28`: one flow program `F(x,t,n)` with an explicit running-time modulus, the
lift now checked in DIM = 3) and J2 (`r16`: `size → ∞` iff a fixed pair stays close and the leaver
stays far; hence `P` is `Σ₂` and `O` is `Π₂` relative to `X`). The layers stay proved-conditional on the
same named steps.

**What is shown, and what is not.** The layers are assembled (section 6), each conditional on named
steps. What remains for strict closure is exactly: (i) the external Painleve existence (read-only),
(ii) six textbook ODE/analysis steps that chemlean cannot state, (iii) the real-order fact J-B, (iv) the
read far-body facts, and (v) the open hard core P2/T3. **Strict closure of this leaf inside "proofs stay
in Python chemlean" is not attainable without new chemlean proof rules** (a separate PR), because the
residual steps are topology and real analysis, not polynomial identities. This is the precise
obstruction; section 6 lists it step by step.

## 1. The setting and the promise set

A start `x` is a tuple of rationals: masses `m₁, m₂, m₃ > 0`, gravity `G = 1`, positions, velocities,
and a hit distance `d > 0`. `size(x, t) = max(r₁₂, r₁₃, r₂₃)` is the largest pair distance. The
promise set is

    X = { x : E < 0, NOHIT(d) for all t ≥ 0, no escape with positive limit speed }.

For `x ∈ X`, `r_ij(t) ≥ d` for all pairs and `t ≥ 0`, so by Painleve (three bodies: the only finite-time
singularities are collisions) the solution exists on `[0, ∞)`. Painleve is a **read-only** join
(`painleve_only_collisions_are_singularities`); it is not used numerically.

## 2. J3: the Chazy partition and the shape of P (r14, r29)

**Cover and disjointness.** `limsup size` and `liminf size` lie in `[0, ∞]` with `liminf ≤ limsup`. The
three cases — `limsup` finite (**B**), `limsup` infinite and `liminf` finite (**O**), `liminf` infinite
(**P**) — are disjoint and exhaust. This is logic on the continuous function `size`, checked by
`the_cover_is_the_case_split` in [r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md). No dynamics is
used.

**Some pair is close, and at most one.** `E = T - U`, `U = G Σ m_i m_j / r_ij ≥ 0`, so `U = T + |E| ≥
|E|`. With `P0 = m₁m₂ + m₁m₃ + m₂m₃` and `a = G P0 / |E|`, if all `r_ij > a` then `U < |E|`, a
contradiction; so some pair is `≤ a` at every time (checked, `cover_some_pair_is_within_a`). If two pairs
are `≤ a` the third is `≤ 2a` by the triangle inequality, so `size ≤ 2a` (checked,
`two_pairs_within_a_bound_the_size`). Hence when `size > 2a`, exactly one pair has `r_ij ≤ a`.

**J-B, proved by hand (this replaces the connectedness appeal).** Suppose `r₁₂, r₁₃, r₂₃` are continuous
on `[T, ∞)`, `size > 2a` throughout, and at each `t ≥ T` some pair is `≤ a`. Then one pair is `≤ a` for
**all** `t ≥ T`.

*Proof.* By the paragraph above, at each `t ≥ T` there is a unique pair `κ(t)` with `r_{κ(t)} ≤ a`. So
`κ` is a well-defined map `[T, ∞) → {12, 13, 23}`.

*`κ` is locally constant.* Fix `t₀`, say `κ(t₀) = {1,2}`. Then `r₁₂(t₀) ≤ a` and, since `size(t₀) > 2a`
and the third pair is the max, `r₁₃(t₀) > 2a` and `r₂₃(t₀) > 2a`. By continuity there is `ε > 0` with
`r₁₃ > 3a/2` and `r₂₃ > 3a/2` on `(t₀-ε, t₀+ε) ∩ [T, ∞)`. On that set only the pair `{1,2}` can be
`≤ a` (the other two exceed `3a/2 > a`), so `κ = {1,2}` there.

*The level set is closed.* Let `A = { t ≥ T : κ(t) = κ(T) } = { t ≥ T : r_{pq}(t) ≤ a }` for the pair
`pq = κ(T)`. `A` is closed (preimage of `(-∞, a]` under the continuous `r_{pq}`), and `T ∈ A`.

*Conclusion.* Suppose `A ≠ [T, ∞)`. Then `[T, ∞) ∖ A` is nonempty and closed, so its infimum `s` lies in
it (a closed subset of `ℝ` contains the infimum of any nonempty subset bounded below), and `κ(s) ≠
κ(T)`. If `s = T` then `κ(T) ≠ κ(T)`, false; so `s > T`. Every point of `[T, s)` lies in `A`, so
`κ = κ(T)` there. By local constancy at `s` there is `δ > 0` with `κ` constant on `(s-δ, s+δ) ∩ [T, ∞)`,
which is connected by points of `[T, s)`; so `κ(s) = κ(T)` after all — contradiction. Hence `A = [T, ∞)`
and the pair `pq` has `r_{pq}(t) ≤ a` for all `t ≥ T`. ∎

The argument uses only: continuity, the strict margin `2a`, `κ` locally constant, and that the infimum
of a closed subset of `ℝ` lies in it. It does **not** use that `[T, ∞)` is connected; it is the
order-density argument for "a locally constant function on an interval is constant" written out. In the
program the step is `a_connected_half_line_has_one_close_pair`, still a named `sorry` because chemlean
cannot state it; the proof above is the content.

So when `size → ∞` there is `T` with `size > 2a` on `[T, ∞)`, and one pair, say `{1,2}`, has `r₁₂ ≤ a`
for all `t ≥ T`, while `r₁₃, r₂₃ → ∞`.

**The pair is bound, and the split is checked (r29).** With `r = x₁ - x₂`,
`R_vec = x₃ - (m₁x₁ + m₂x₂)/(m₁+m₂)`, `mu = m₁m₂/(m₁+m₂)`, `nu = m₃(m₁+m₂)/M`, the kinetic energy splits
in the centre-of-mass frame as `T = (mu/2)|r'|² + (nu/2)|R_vec'|²` (the checked vector identity
`the_jacobi_split_of_the_kinetic_energy`, DIM = 3, using `Σ m_i v_i = 0`; halved, it is
`the_total_kinetic_energy_splits_as_K_pair_plus_h`). The potential is named `U = G m₁m₂ s₁₂ + c` with
`c = G m₃(m₁ s₁₃ + m₂ s₂₃)` and `s_ij = 1/r_ij` (checked: `the_potential_splits_as_q12_plus_c`). With
the definitions `E = T - U` and `E_pair = K_pair - G m₁m₂ s₁₂`, the linear identity
`the_jacobi_split_of_the_energy` gives

    E = E_pair + h - c,    E_pair = (mu/2)|r'|² - G m₁m₂/r₁₂,    h = (nu/2)|R_vec'|² ≥ 0,    c ≥ 0.

**Every ingredient of this identity is now checked**: the kinetic split (vector identity, DIM = 3), the
potential naming, and the linear algebra. There is no separate "identification of unknowns" to assume —
that is what the first pass's `sorry` `…identifies_the_unknowns` stood for, and it is removed. Since
`r₁₃, r₂₃ → ∞` gives `c → 0`, for large `t`, `E_pair ≤ E + c ≤ E/2 < 0`: the pair is bound (checked in
`r2-g9-t3-chazy-partition.chem.py`, `the_pair_is_bound_once_the_far_body_is_far`).

**The far body and the d-free spin bound (J-F).** Once `size` is above an explicit `L₁`, the four facts
of `fact_what_is_left.chem.py` hold: (i) `R'' ≤ -K/(2R²) < 0` (`K = GM`); (ii) `R'' + K/R² ≤ C/R³`; (iii)
pulled as by one mass; (iv) out or turns back. The repo's spin bound uses `d > 0` through `T ≤ G P0/d`;
**no collision** does not give a fixed `d`, so the leaf uses the **d-free** bound: from `E_pair < 0` on
`t ≥ t₀`, `(mu/2)|r'|² ≤ G m₁m₂/r₁₂`, so `|L_p|² = mu² r₁₂² |r'|² ≤ 2 mu G m₁m₂ r₁₂ ≤ 2 mu G m₁m₂ a`; the
total spin `L` is conserved and `|L_f| ≤ |L| + |L_p|`, so `j = L_f/(reduced mass of 3)` is bounded. This
is a hand join, read from the repo for the rest (`the_far_body_facts_of_the_repo`); the repo's own
inequalities (i)–(ii) are machine-checked there (`the_far_body_is_pulled_between_two_bounds…`,
`the_far_body_is_pulled_as_by_one_mass`).

**The limit speed and P's shape.** With (i) and `R ≥ L₁`, `R' ≥ 0` from some time on (else `R'` is
strictly decreasing and `R` falls below `L₁` in finite time). Put `Φ = R'²/2 - K/R + C/(2R²)`;
`Φ' = R'(R'' + K/R² - C/R³) ≤ 0`, and `Φ ≥ -K/R` is bounded below, so `Φ → Φ_∞ ≥ 0`. Then `R' → l =
sqrt(2Φ_∞)` and the full relative speed also tends to `l`. If `l > 0`, body 3 leaves with positive limit
speed and the other two stay within `a` — the escape the promise excludes. So `l = 0`, and `h → 0`,
`c → 0` give `E_pair → E` (checked:
`with_limit_speed_zero_the_pair_energy_tends_to_E`). Hence, on `X`:

> **P is exactly**: one fixed leaver `k` and one fixed bound pair `{i,j}` with `r_ij ≤ a` and `R ≥ b` for
> all large `t`, the relative speed tending to `0`, and `E_pair → E < 0`.

`b = 4a + 10 H/M` is the explicit constant of section 3. Chazy's names are **not** used.

## 3. J2: escape is two quantifiers, and P is Σ₂ (r16)

Fix `x ∈ X`, `e` rational with `0 < e ≤ |E|`, `a = P0/e`, and for a pair `{i,j}` with third body `k` put
`h = (|L| + sqrt(2 mu a P0))/nu` and `b = 4a + 10 H/M` with `H ≥ h²` rational. The program checks all
the algebra: the tidal pull `R_vec''·R_hat ≤ -(48/125)M/R²` for `R ≥ 4a` (`tidal_pull_for_R_at_least_4a`,
`tidal_pull_decreases_with_the_offset`); the pair's share of angular momentum `l² ≤ H` and the
absorption `R'' ≤ -M/(4R²)` for `R ≥ 10H/M` (`pair_share…`, `centrifugal_is_absorbed`,
`the_constants_fit`); and that `R'' ≤ -κ < 0` on a ray makes `R' < 0` later
(`radial_speed_cannot_stay_nonnegative`).

**Theorem (escape).** For `x ∈ X`: `size(x,t) → ∞` **iff** there are a pair `{i,j}` and a time `T ≥ 0`
with `r_ij(t) ≤ a` and `R(t) ≥ b` for all real `t ≥ T`. The pair is unique, and "for all real `t ≥ T`"
is the same as "for all rational `t ≥ T`" by continuity.

*Proof.* (⇒) is section 2. (⇐): the tidal pull and the absorbed centrifugal term give `R'' ≤ -M/(4R²)`,
so `R` is concave and positive, hence nondecreasing; if bounded it is eventually below `b` or `R' < 0`,
a contradiction, so `R → ∞` and `size ≥ r_ik ≥ R - a → ∞`. ∎

**Classification.** With `size` a computable real (section 4), "`size ≤ R` for all rational `t ≥ T`" is
`Π₁`, so escape is `Σ₂` relative to `X` (one `Σ₁` witness for `e` and `T`, then `Π₁`). `B` is `Σ₂`, and
`O = X ∖ (B ∪ escape)` is `Π₂`. This matches note 5's table; the program checks the constants, not the
classes.

## 4. J1: the flow program and its running-time modulus (r15, r28)

**The program.** `F(x, t, n)` enumerates, in shortlex, every finite rational data blob
`W = (B, p, m, steps)`, checks the first `j`, and for the first `W` the trusted `verify_chain` accepts
whose read-out has width `≤ 2^(1-n)`, returns the midpoint. The verifier is sound (`S'`, every `x` with
positive pair distances at `0`), and by the flow leaf's Theorem A it halts on every `x ∈ X` (the
universal enumeration contains an accepted chain, since the lifted orbit exists on `[0,t]` by flow
Lemma 0 and Painleve). This is the flow leaf's statement; the new content is the modulus and DIM = 3.

**DIM = 3.** The old program ran the verifier only for `DIM = 2`, though the lift is proved for
`DIM = 1, 2, 3`. This program sets `DIM = 3`, checks the lift pair identity and the energy identity in
three directions, and runs the search on a genuinely three-dimensional start (`r₁₂ = 3`, `r₁₃ = √18`,
`r₂₃ = √21`). It halts at round 1 with a certified interval of width `4.8e-14` at `n = 40` (section 7).

**The running-time modulus.** A computable `Mod(x, t, n)` bounds the number of exact rational operations
`F(x,t,n)` performs. All constants are computable from `(x, t, d)`.

1. *Orbit box.* `T(t) ≤ E₀ + G P0/d` on `[0,t]` (since `U ≤ G P0/d`), so `|v_i(t)|² ≤ 2 G P0/(d m_min)`,
   giving a speed bound `V`; `s_ij ≤ 1/d`; `|x_i(t)| ≤ Bx + tV` with `Bx = max_i |x_i(0)|`. Checked:
   `the_speed_bound_from_the_energy`.
2. *Tube radius.* Theorem 2' keeps the finder's boxes within distance `2` of the orbit, so all
   coordinates lie in a box of radius `Rmax = max(Bx + tV, V, 1/d) + 2`, a computable rational.
3. *Polynomial size.* On that box the lifted field has `|P_j(z)| ≤ M := max_j Σ |coeff| Rmax^deg`. The
   velocity rate `s³(x_j - x_i)` has degree 4 and the `s` rate `s³(q·v)` degree 5 (checked,
   `the_polynomial_field_bound`).
4. *Lipschitz constants (textbook, named).* Over the compact tube the Taylor coefficient maps have
   widths linear in the input width, constant `C`, and the top coefficient is bounded by `D`; explicit
   functions of the field's coefficients and `Rmax` (the natural extension is Lipschitz). Named with the
   flow leaf's sorries.
5. *Width recursion (J5).* `w_{i+1} ≤ (1 + 2Ch) w_i + D h^{N+1} + 2^{1-B}`; with `N = 1`, `h = t/m`,
   `w_i ≤ e^{2Ct}(2^{-B} + tD h + m 2^{1-B})` (checked core: `the_modulus_step_count_is_finite`).
6. *Choose the parameters.* With `eps = 2^{-(n+3)}`, take `m = ceil(3 e^{2Ct} t² D / eps)` and
   `B = ceil(log₂(3 e^{2Ct}(1 + 2m)/eps)) + 1`; then an accepted chain `W*` with these parameters exists
   (Theorem 2'), so `F` returns by then.
7. *Enumeration index.* `W*` has `O(m)` rationals of bit size `O(B + log m)`, so its shortlex rank is an
   explicit elementary function `Idx(m, B, NV)`; the work to reach and check it is at most `Idx · (cost
   of one check)`. Set `Mod(x,t,n) =` that product.

So `F` has an explicit modulus. What is **not** shown: a modulus depending only on `(n, t, |x|)`,
uniform in the start. `C, D, M` depend on the orbit's compact tube, hence on `x`. The modulus is
computable in `x`, which is all `r15`/`r28` ask. (Two of the helper theorems — `the_position_box_is_explicit`
and `the_modulus_step_count_is_finite` — are near-tautological pointwise statements; they fix the shape
of the bound, and the content rests on the flow leaf's Theorem 2'. This is a weakness of the first pass
that this pass records rather than repairs.)

## 5. The refinement: escape with speed to spare is Σ₁; zero-speed escape admits no such certificate (r30)

The matrix of section 3, `M(x,T) = "∀ real t ≥ T : r_ij(t) ≤ a and R(t) ≥ b"`, is `Π₁`. Refine it per
pair `{i,j}` (third body `k`, `m = m_i+m_j`, `K = GM`, `nu = m m_k/M`). Put

    G(t) = R'(t)²/2 - K/R(t) - C/(2R(t)²),     Φ(t) = R'(t)²/2 - K/R(t) + C/(2R(t)²) = G(t) + C/R(t)²,

where `C ≥ 0` is the constant in `R'' + K/R² ∈ [-C/R³, C/R³]` for `R ≥ b` (textbook J-R: upper side is
fact (ii), lower side the matching bound).

**Lemma (positive-speed region).** Fix rationals `R0 ≥ b`, `δ > 0` with `δ ≥ 2K/R0 + C/R0²`. Then

    S = { r_ij ≤ a,  R ≥ R0,  R' ≥ 0,  G ≥ δ }

is forward-invariant, and every orbit in `S` has `R(t) ≥ R0 + (t - T)·sqrt(2δ) → ∞`.

*Proof.* In `S`, `R' ≥ 0` so `R ≥ R0` persists. From `G ≥ δ` and `R ≥ R0`, `2K/R + C/R² ≤ 2K/R0 + C/R0²
≤ δ`, so `R'² = 2G + 2K/R + C/R² ≥ 2δ > 0`, hence `R' ≥ sqrt(2δ)` and `R` increases. The two-sided
bound gives `G' = R'(R'' + K/R² + C/R³) ≥ 0`, so `G ≥ δ` persists. The close pair `r_ij ≤ a` persists
(J-B). ∎ The pointwise core and the threshold step are checked
(`the_escape_region_forces_the_outward_speed`, `the_escape_region_threshold_is_below_the_search_box`);
the calculus is the named `the_forward_invariant_region_is_invariant` (J-R).

**Membership is finite.** Entering `S` at `T` needs `R(T) > R0 ≥ b`, `R'(T) > 0`, `G(T) > δ`, each
certifiable in finitely many exact operations from the computable-real oracle (the flow program gives
`R` to any precision; `R'`, `G` are fixed rational functions of the state and one square root). The
close-pair clause is supplied by J-B plus the energy bound. Both directions hold: if the checks hold,
`S` is invariant and `R → ∞` (escape with limit speed `≥ sqrt(2δ) > 0`); conversely, if the limit speed
is `l > 0` then `Φ_∞ = l²/2 > 0`, so `G → Φ_∞ > 0`, and for large `T` the checks hold with
`R0 ≥ max(b, 2K/δ, sqrt(2C/δ))`. So

> **escape with speed to spare** `= { x ∈ X : ∃ pair ∃ T ∃ δ, R0 ∈ Q_{>0} : R(T) > R0 ≥ b, R'(T) > 0,
> G(T) > δ, and δ ≥ 2K/R0 + C/R0² }`, which is `Σ₁` relative to `X`.

**Obstruction (r30): no positive-margin region is entered on a zero-speed escape.** The remaining case
is `l = 0`, i.e. `Φ_∞ = 0`, which forces `G → 0` and the surplus `2K/R + C/R² → 0`. Two statements, the
first proved and the second reduced to named joins.

*(A) The §5 certificate cannot be entered (proved).* Suppose a zero-speed escape `x` admitted the checks
of §5: some `δ > 0`, `R0 ≥ b` with `δ ≥ 2K/R0 + C/R0²`, `R(T) > R0`, `R'(T) > 0`, `G(T) > δ`. Then the
region `S` is forward-invariant and the orbit lies in it for `t ≥ T`, so `G(t) ≥ δ > 0` for all
`t ≥ T`, and `G' ≥ 0` makes `G` nondecreasing, so `G → G_∞ ≥ δ > 0`. But `Φ = G + C/R²` and `R → ∞`, so
`Φ → G_∞ ≥ δ > 0`, contradicting `Φ_∞ = 0`. Hence **no `(T, δ, R0)` whatsoever admits the checks for a
zero-speed escape**; and the threshold `2K/R0 + C/R0²` is strictly positive (checked,
`the_positive_margin_region_excludes_the_zero_speed_case`), so `δ` cannot be relaxed to `0` either. This
is the precise reason the refinement the task asks for ("including zero-speed escape where the outer
energy margin vanishes") fails: the margin the certificate needs is exactly the quantity that vanishes.

*(B) Sharper form (two dynamical joins).* Write `E⁺ = { x ∈ E : l > 0 }`, `E⁰ = { x ∈ E : l = 0 }` for
the escape starts `E ⊂ X`. Then `E⁰` is not `Σ₁`, unless `E⁰ = ∅`, whenever:
1. **`Σ₁` implies open.** A semidecision procedure that halts on `x` reads only finitely many data of
   `x`, so every point agreeing on those data forms a basic open neighbourhood contained in the accepted
   set; thus the set is open. (This is the meaning of `Σ₁` used throughout the `t3-*` leaves and note 5:
   `Σ₁` = r.e.-open over the computable metric space of starts.)
2. **`E⁺` is dense in `E`, i.e. `E⁰` has empty interior.** Near any `x ∈ E⁰`, an arbitrarily small
   outward perturbation of the far body's energy gives `Φ_∞ > 0`, hence a start in `E⁺` (by the region
   lemma). So every neighbourhood of `x` meets `E ∖ E⁰`.
3. **`l` is continuous on `E`** (so `E⁰ = {l = 0}` is closed), but this is not needed for the
   empty-interior conclusion.

With (1) and (2): a nonempty open set has interior, `E⁰` has none, so `E⁰` is not `Σ₁`. Joins (1) and (2)
are named and unproved here. Join (2) is a dynamical fact — it says parabolic infinity of the far body's
effective one-body motion is the boundary of its hyperbolic set, i.e. that the zero-speed escapes are
limits of positive-speed ones. The first pass **asserted** `E⁰` is not `Σ₁`; this pass **proves** part
(A) outright and reduces (B) to join (2). ∎

The equality `Φ_∞ = 0` at the heart of both is node **P2** (`p2-equality-is-stable-manifold`,
[CORE-c3-p2](CORE-c3-p2.md)). Part (A) is what pins the obstruction to that node for *this* refinement;
part (B) is the sharper complexity statement, conditional on join (2).

**Consequence for `X`.** By section 2 the promise excludes positive-speed escape, so the escape inside
`X` is always zero-speed (`P` is parabolic-elliptic). Hence the refinement does **not** make the `P`
branch `Σ₁` on `X`: the `Π₁` matrix is genuine, `P` stays `Σ₂` relative to `X`, and coverage (`T3`) is
not advanced. This is `r16`'s `Σ₂`/`Π₂` with the positive-speed row sharpened to `Σ₁`, the zero-speed
row proved to admit no positive-margin certificate (section 5(A)), and the full "not `Σ₁`" reduced to one
named dynamical join (section 5(B)).

## 6. What is shown, what is not, and the precise obstruction

**Shown and checked by the program.** The lift pair identity and energy identity in DIM = 3; the Jacobi
kinetic split **and its two composition bridges** in DIM = 3; the escape-constant algebra (tidal pull,
absorption, the constants, the cover, the size bound); the forward-invariant pointwise core, the
threshold step, and the positivity of the margin; the start-box square-root bracket; the DIM = 3 search
halting with the asked width; tampered chains refused; the orbit-box and modulus arithmetic.

**Named steps still carried (11 sorries).** J-B (real-order fact, proved by hand in section 2); Painleve
(J-E, read-only); the far-body facts (J-F, read); the flow layer's Taylor recurrence, Picard containment,
interval enclosure, width recursion, blow-up alternative and linear uniqueness (six textbook ODE/analysis
steps); the refinement's calculus (the forward-invariant region, J-R); and the zero-speed = P2 reduction.

**The precise obstruction to strict closure.** The 11 steps are not of the algebraic kind chemlean's
prover can check:
- **J-B** is a point-set/order fact about a continuous real map (`sorry`
  `a_connected_half_line_has_one_close_pair`); proved here, unformalised.
- **Painleve** is an external theorem (1897), unread here — a read-only join.
- The **six flow steps** (Cauchy/Taylor recurrence, Picard-Lindelof, the interval-arithmetic range
  theorem, the width Lipschitz recursion, the blow-up alternative, Gronwall) are real-analysis facts
  about solution curves, which the prover cannot state: chemlean has no reals, no continuity, no limits.
- The **far-body facts** are read from `fact_what_is_left.chem.py` (their inequalities are checked there
  as `given`/`show` theorems).
- The **zero-speed case** is the open hard core P2/T3: section 5(A) proves no §5 certificate is entered
  for it, and 5(B) reduces "not `Σ₁`" to the density join.

So `r14`, `r15`, `r16`, `r28` are covered (conditional on the named steps); `r29` is reduced by one
sorry — the split is now fully checked; `r30`'s positive-speed row is proved `Σ₁`, its zero-speed row is
proved to admit no positive-margin certificate, and "not `Σ₁`" is conditional on one named join. Strict
closure (`status = proved`, `strict_closed = true`) is **not** attained, and
cannot be inside the "proofs stay in Python chemlean" rule without new proof rules for real analysis and
topology — which is a separate chemlean PR, not a mathematical gap here. `T3` coverage itself remains
open on the hard core (`H0(M_c)`, reduced Herman, `L5'`, and the P2 equality); no rational start is
decided.

**No refuted leaf is used as a premise.** The corrections carried (d-free spin bound; the `Σ₂`/`Π₂`
classes not `Σ₁`; the zero-measure sentence for open sets) are inputs to *why* the open pieces are open.

## 7. Joins made by reading, and sources

Hand joins, checked by no program here:

* **J3.** The cover and the `P` shape are [r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md), whose
  two `sorry`s were J-B and J-C. Here J-C is **eliminated** (the split's two halves are checked and
  composed); J-B is **proved by hand** in section 2. Chazy's list of seven final motions is not used.
* **J1.** The lift identity and the energy identity are the checked identities of this program; the
  Taylor/Picard/enclosure/blow-up/Gronwall steps are the flow leaf's joins
  ([r2-g9-t3-flow-computable](r2-g9-t3-flow-computable.md), J1–J7), carried as named `sorry`s.
* **J2.** The escape equivalence and its joins are
  [r2-g9-t3-escape-two-quantifier](r2-g9-t3-escape-two-quantifier.md); this leaf re-derives the constants'
  algebra (checked) and carries J1–J4 there.
* **Refinement.** The two-sided radial bound `R'' + K/R² ∈ [-C/R³, C/R³]` for `R ≥ b` is J-R (textbook).
  The forward-invariant region is proved by hand in section 5. Its zero-speed obstruction has a proved
  half, 5(A) (no positive-margin region is entered: `G ≥ δ > 0` forever would force `Φ_∞ ≥ δ`), and a
  conditional half, 5(B), which rests on the **density join** (`E⁺` dense in `E`) and on **`Σ₁ ⟹ open`**.
* **J-P2.** Zero-speed escape = node P2 is [CORE-c3-p2](CORE-c3-p2.md) and
  [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md), read as the named open statement.

| Source | Read status |
| --- | --- |
| `r2-g9-t3-chazy-partition`, `r2-g9-t3-flow-computable`, `r2-g9-t3-escape-two-quantifier` (`.md`/`.chem.py`) | read |
| `t2-finite-checkability-of-witnesses`, `t2-dovetail-semidecision`, `t3-necessary-semidecidability` | read |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `B-NONH-AUDIT.md` (section 10), `CORE-c4-t3.md`, `CORE-c3-p2.md` | read |
| `three_bodies/fact_what_is_left.chem.py` (the far-body theorem bodies), `three_bodies/general_theorem.chem.py` (statements) | read |
| `notes/5-is-there-a-method-for-every-start.md` (section 4) | read |
| Chazy 1922, Painleve 1897, McGehee, Marchal-Saari 1976 | **quoted, not read.** Nothing rests on them |

No float run is used as proof. The one float print in the program is the interval midpoint shown for
reading; every claim is exact `Fraction` arithmetic. `general_theorem.chem.py` is only run, never edited.

## 8. Checks

```sh
cd -- "<worktree>" && uv run chemlean three_bodies/leaves/b4-t-termination-flow-chazy-escape.chem.py
cd -- "<worktree>" && uv run chemlean --sorries three_bodies/leaves/b4-t-termination-flow-chazy-escape.chem.py
cd -- "<worktree>" && uv run ruff check three_bodies/leaves/b4-t-termination-flow-chazy-escape.chem.py
```

Results on this worktree. `chemlean`: `not finished (38 theorems; resting 12 on sorry, 16 on
assumptions)`. `--sorries` lists **eleven** named `sorry`s — down from twelve: the removed
`the_jacobi_split_of_the_energy_identifies_the_unknowns` is gone, and the three added theorems
(`the_total_kinetic_energy_splits_as_K_pair_plus_h`, `the_potential_splits_as_q12_plus_c`,
`the_positive_margin_region_excludes_the_zero_speed_case`) are checked — plus the assembly
`the_flow_layer_assembled`. `ruff check` and `ruff format --check` pass. `@main` prints `DIM = 3`, then
for the three-dimensional start at `t = 1/4`: `n = 10` width `3.14e-06`, `n = 40` width `4.77e-14`, and
the fine run `(round 1, 1677025 operations)`. The values are exact `Fraction` midpoints printed as
floats for reading; no claim rests on a float. Full `ruff`/`pytest` and the second-agent sound check
belong to the final judge.
