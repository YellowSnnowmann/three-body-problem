# b4-p-parabolic-a2: soundness of the validated prefix

Serves node **P1** of [LEAF_B.md](../../LEAF_B.md) (locate the last outward leg, and the finite
prefix `[0, T]`). Covers inventory residuals **p-parabolic-r3**, **p-parabolic-r5** and
**p-parabolic-r6** of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8: three of the four named
`sorry`s of [p1-certified-prefix.md](p1-certified-prefix.md) section 7. The fourth (`r4`,
enclosure width) and `CERT` completeness (`r7`) are
[b4-p-parabolic-a3-prefix-completeness.md](b4-p-parabolic-a3-prefix-completeness.md).

Kind: textbook ODE and interval analysis. Status: **proved-conditional**, modulo exactly **one**
named textbook fact -- the **completeness of the real numbers** -- and the joins by reading of
section 9. **No H16 dependency and no open reduction.** r5 is fully machine-checked. r3 and r6
reduce to a checked scalar core and to IVT, MVT and Banach, and section 7 **derives** those three
from the single completeness fact, written out in full. Section 8 gives the **precise
obstruction**: those three facts are not totum claims and are not derivable from what totum
has, so this single fact is the irreducible input and the reduction cannot be pushed further
without a new totum rule. Strict closure is **not** claimed: the program still names that one
fact as a `sorry`, the derivation is a hand step, and totum has no rule for a supremum.

Companion program:
[b4-p-parabolic-a2-validated-prefix-soundness.totum.py](b4-p-parabolic-a2-validated-prefix-soundness.totum.py)
(no float run). Since 2026-12-17 its r6 is the shared copy of the interval Newton step: it calls
`interval_newton_isolates_the_crossing_time` of
[p1-certified-prefix-crossing-time](p1-certified-prefix-crossing-time.totum.py), which is
section 3 of [b4-f-foundations-validated-tracking](b4-f-foundations-validated-tracking.md) with
that program's named textbook steps J2, J4 and J5. So r6 rests on J2, J4, J5 there, and r3 on
(P) here. This program is not in the proof tree; J2, J4 and J5 are tree steps of F1 already.

## What this pass changes

The earlier pass named **three** `sorry`s: `banach_fixed_point_theorem` (r3) and
`mean_value_theorem`, `intermediate_value_theorem` (r6). This pass:

1. **Names the one fact behind all three.** All three classical proofs already used the
   supremum: the written-out IVT proof takes `t* = sup S`; the MVT proof uses the extreme value
   theorem (a supremum of a compact image, attained); the Banach proof uses the completeness of
   `C([0,h],B)` (a uniform limit of paths). The program now names that single fact,
   `completeness_of_the_real_numbers`, as the only `sorry`, and proves IVT (7.1), MVT (7.2) and
   Banach (7.3) **from it**, written out in full. The named gaps fall from three to **one**, and
   the three theorem names are kept, each now derived rather than bare. This changes the labels,
   not the strength, and makes the single assumed fact visible.
2. **Proves the missing steps cannot be removed** (section 8): the three facts are not
   quantifier-free comparisons of polynomial terms (IVT, MVT are existential; Banach needs a
   limit of paths), and each **fails** over the ordered field `Q`, so none follows from the
   algebraic fragment totum has. The completeness of `R` is therefore exactly the irreducible
   input.
3. **Keeps the honest correction** from the earlier pass: the reduction of `|v|^2` to `4 |u'|^2 / r` and the energy
   integral are false for this `L` and are not claimed (section 3).

Nothing else is carried over unchanged: the setting, the scalar cores, the KS algebra and the
interval-Newton scalar steps are the earlier pass's, and are re-run here.

## 1. Setting

State `x = (q_i, v_i)`, `18` numbers in 3D, centre of mass removed exactly; the field
`f(x)_i = sum_j G m_j (x_j - x_i) / r_ij^3`, Lipschitz and real analytic on the floor region
`Omega_d = {all gaps r_ij > d}`. A validated step from a box `X_n` of the state at `t_n` picks
`h > 0` and a box `B ⊇ X_n`, tests `X_n + [0, h] f(B) ⊆ B` and `r_ij(B) > d`, and sets
`X_{n+1} ⊇ Phi_h(X_n)`. The three facts below are what makes the step sound. They are
independent of the section family and of H16.

## 2. r3. Picard-Lindelof box inclusion (residual r3)

**Theorem.** Let `B ⊂ R^n` be a closed convex box, `f: B → R^n` continuous and Lipschitz with
constant `L` (`|f(y) - f(z)| <= L |y - z|`, sup norm). Let `X ⊆ B` and `h > 0` with
`X + [0, h] f(B) ⊆ B`, i.e. `x + s f(y) ∈ B` for all `x ∈ X`, `y ∈ B`, `s ∈ [0, h]`. Then for
every `x_0 ∈ X` there is exactly one solution `x: [0, h] → B` of `x' = f(x)`, `x(0) = x_0`, and
it stays in `B`.

*Proof.* Let `C = C([0, h], B)` with the sup norm. Fix `x_0 ∈ X`. The Picard map is
`(T phi)(t) = x_0 + int_0^t f(phi(s)) ds`.

*T maps `C` into `C`.* `f ∘ phi` is continuous, so `T phi` is `C^1`, hence continuous. For each
`t ∈ (0, h]`, `int_0^t f(phi(s)) ds = t m_t` where `m_t = (1/t) int_0^t f(phi(s)) ds` is a limit
of Riemann sums, each a convex combination of values in `f(B)`; `f(B)` is compact (continuous
image of a compact box), so its convex hull is compact and closed, and `m_t ∈ conv f(B)`. Write
`m_t = sum_k lambda_k f(y_k)`, `lambda_k >= 0`, `sum lambda_k = 1`, `y_k ∈ B`. Then
`T phi(t) = x_0 + t m_t = sum_k lambda_k (x_0 + t f(y_k))`. Each `x_0 + t f(y_k) ∈ B` by the
hypothesis (`t ∈ [0, h]`), and `B` is convex, so `T phi(t) ∈ B`. At `t = 0`, `T phi(0) = x_0 ∈ B`.

*T is a contraction in a weighted norm.* Choose `K > L`, set `||phi||_w = sup_{[0,h]}
e^{-K t} |phi(t)|`. For `phi, psi ∈ C` and `t ∈ [0, h]`,
`|(T phi - T psi)(t)| <= int_0^t |f(phi) - f(psi)| ds <= L int_0^t |phi - psi| ds
<= L int_0^t e^{K s} ||phi - psi||_w ds = (L/K)(e^{K t} - 1) ||phi - psi||_w`.
Hence `e^{-K t} |(T phi - T psi)(t)| <= (L/K)(1 - e^{-K t}) ||phi - psi||_w
<= (L/K) ||phi - psi||_w`, so `||T phi - T psi||_w <= (L/K) ||phi - psi||_w`, factor `L/K < 1`.
Programs `picard_contraction_factor_is_below_one`,
`picard_contraction_factor_is_at_most_L_over_K` (with `emKt` standing for `e^{-K t}`, given
`0 < emKt <= 1`). The norm `||·||_w` is equivalent to the sup norm (`e^{-K h} <= e^{-K t} <= 1`),
so `(C, ||·||_w)` is complete.

*Completeness of `C`.* `C([0,h],B)` is complete in the sup norm: from the derivation of section
7.3, which uses the completeness of `R`. Within this proof the two facts used are that a sup
metric Cauchy sequence of continuous `B`-valued maps has a continuous `B`-valued limit (a
uniform limit of continuous functions), and that `B` is closed.

*Fixed point.* By Banach's fixed point theorem (`banach_fixed_point_theorem`, derived from
completeness in section 7.3), `T` has exactly one fixed point `phi* ∈ C`.

*It solves the ODE.* `phi*(t) = x_0 + int_0^t f(phi*(s)) ds`; `s -> f(phi*(s))` is continuous,
so by the fundamental theorem of calculus `phi*` is differentiable with
`(phi*)'(t) = f(phi*(t))` and `phi*(0) = x_0`. It lies in `B` by construction.

*Uniqueness.* Any solution `psi` on `[0, h]` in `B` is continuous, hence in `C`, and satisfies
`psi = T psi`; by uniqueness in Banach, `psi = phi*`. QED.

*The box test.* `X + [0, h] f(B) ⊆ B` holds as soon as the component radii obey `eps + h F <=
rho`, `F` a bound of `|f|` on `B`, `eps`/`rho` the radii of `X_n`/`B` (program
`picard_box_inclusion_scalar`). The floor `r_ij(B) > d` keeps the true gap above `d` on the step
(`a_gap_that_enclosure_leaves_above_d_is_a_real_gap_above_d`, r3's sibling). Banach, the scalar
factor and the box test are the only inputs; the completeness of `R` enters once, through the
completeness of `C`.

## 3. r5. The spatial Kustaanheimo-Stiefel identities (residual r5)

**Theorem.** With `u = (u1,u2,u3,u4)` and the Stiefel-Scheifele matrix

    L(u) = [[ u1, -u2, -u3,  u4],
            [ u2,  u1, -u4, -u3],
            [ u3,  u4,  u1,  u2],
            [ u4, -u3,  u2, -u1]],

put `q = L(u) u` and `r = |u|^2`. Then (1) `q = (u1^2 - u2^2 - u3^2 + u4^2, 2(u1u2 - u3u4),
2(u1u3 + u2u4), 0)` (the fourth component is the KS constraint, zero); (2) `|q|^2 = r^2`, so
`r = |q| = |u|^2`; (3) `L(u)^T L(u) = r I`, so `|L(u) w|^2 = r |w|^2`; (4) `(L(u) w)_i =
(L(w) u)_i` for `i = 1,2,3` and the fourth components are opposite; (5) with `dt = r dtau`,
`d/dtau (L(u)u)_i = 2 (L(u) u')_i` for `i = 1,2,3` and the fourth derivative is zero.

Every part is machine-checked: `spatial_kustaanheimo_stiefel_identities` is fully proved, no
`sorry`, no `given`. The seven checks are `ks_position_components`, `ks_constraint_vanishes`,
`ks_radius_identity`, `ks_matrix_is_conformal` (all sixteen entries of `L^T L`),
`ks_isometry`, `ks_symmetry`, `ks_position_derivative`.

**Scope: what is not claimed.** The reduction of `|v|^2` to `4 |u'|^2 / r`, and the energy integral `r E = 2 |u'|^2 - K`, do **not**
follow from (1) to (5). They need the extra KS gauge `(L(u)u')_4 = 0`, which is not automatic:
`u = (1,1,0,0)`, `u' = (0,0,0,1)` gives `(L(u)u')_4 = -1`. r5 asks only for `q = L(u)u` and
`dt = r dtau`; the velocity and energy identities are **not asserted**. The only role of the
algebra for the prefix is `r = |u|^2`, which removes the `r^3` singularity; that the regularised
field is polynomial is the chart's content (p1-certified-prefix section 3, a3), not a KS
identity.

## 4. r6. The interval Newton operator (residual r6)

**Setting.** `g: [a, b] → R` is `C^1`, `g' >= m > 0` on `[a, b]`, `g(a) < 0 < g(b)`. Let `t*` be
its root. For `X = [x1, x2] ⊆ [a, b]` with `t* ∈ X`, `c = m(X) = (x1 + x2)/2`, and an interval
`G'(X) = [lo, hi]` with `g'(X) ⊆ [lo, hi]` and `lo >= m > 0`, the interval Newton operator is
`N(X) = c - g(c)/G'(X)`, equal to `[c - g(c)/lo, c - g(c)/hi]` when `g(c) > 0`, the two ends
swapped when `g(c) < 0`, and `{c}` when `g(c) = 0`.

**Root, unique and transversal.** By the intermediate value theorem (`intermediate_value_theorem`,
derived in 7.1) there is `t* ∈ (a, b)` with `g(t*) = 0`. For `u < v` in `[a, b]`, the mean value
theorem (`mean_value_theorem`, derived in 7.2) gives `g(v) - g(u) = g'(xi)(v - u) >= m (v - u) >
0`; so `g` is strictly increasing, `t*` is unique, and `g < 0` on `[a, t*)`, `g > 0` on `(t*, b]`
(program `a_strictly_increasing_function_has_at_most_one_root`).

**Containment (T1).** Put `d = c - t*`. By the mean value theorem there is `xi` between `c` and
`t*` with `g(c) - g(t*) = g'(xi) d`, i.e. `g(c) = s d` with `s = g'(xi) ∈ g'(X) ⊆ [lo, hi]`. If
`d > 0`: `g(c) = s d > 0`, and `c - g(c)/lo = c - s d/lo <= c - d = t*` (as `s >= lo`), while
`t* = c - d <= c - s d/hi = c - g(c)/hi` (as `s <= hi`). So `t* ∈ N(X)`. If `d < 0` the same two
inequalities hold with the ends swapped; if `d = 0` then `t* = c ∈ N(X)`. Programs
`newton_contains_the_root_right`, `newton_contains_the_root_left`.

**Halving (T2).** If `g(c) > 0`, every point `c - g(c)/s` with `s > 0` is `< c`, so `N(X) ⊆
(-inf, c)` and `N(X) ∩ X ⊆ [x1, c]`, of width `<= w/2` (`w = x2 - x1`). If `g(c) < 0` it lies in
`[c, x2]`; if `g(c) = 0` it is `{c}`. Program `newton_intersection_halves`.

**Quadratic contraction (T3).** For `g(c) != 0`, `width(N(X)) = |g(c)| (hi - lo)/(lo hi)`. The
mean value theorem gives `|g(c)| = |s d| <= hi |d| <= hi w/2` (as `t* ∈ X` gives `|d| <= w/2`).
So `width(N(X)) <= w (hi - lo)/(2 lo)`; with `hi - lo <= L' w` this is `<= L' w^2/(2 m)`.
Program `newton_width_contraction`.

**The Moore test (certification).** If `N(X) ⊆ int X`, then `t* ∈ N(X) ⊆ int X`, so `t*` is
interior and, by strict monotonicity, is the only root in `X`. Iterating `X_{k+1} = N(X_k) ∩ X_k`
from `X_0 = [a, b]` keeps `t*` in every `X_k`, nests them, and halves the width each step, so
`width(X_k) <= (b - a)/2^k -> 0`: the crossing time is enclosed to any precision.

**Transversal outward crossing.** In the prefix, `g(t) = R_k(t)^2 - S0^2`, `g'(t) = 2 R_k R_k'`.
On a step with `g' >= m > 0`, `R_k > 0` and `R_k' > 0`, i.e. `R_k` is increasing through `S0`:
an **outward** crossing. The enclosure of the crossing state is a3's.

**What is checked and what is not.** The program checks the interval containment (T1), the
halving (T2), the quadratic width bound (T3) and the uniqueness. It derives the mean value and
intermediate value theorems from completeness (section 7); those derivations are hand steps.
Since 2026-12-17, r6 calls the shared copy instead of these two derived theorems:
validated-tracking section 3 (containment, halving, width to 0, checked), its J4 (the mean value
theorem), J5 (the intermediate value theorem) and J2 (the enclosure `g'(X) ⊆ [lo, hi]`), and
p1-certified-prefix's checked uniqueness, through p1-certified-prefix-crossing-time. J4 and J5
state what 7.2 and 7.1 derive; they are named textbook `sorry`s there.

## 5. The one primitive: completeness of the real numbers

**(P).** Every nonempty subset `S ⊆ R` that is bounded above has a least upper bound `sup S ∈ R`.

This is the only non-algebraic input. The program names it `completeness_of_the_real_numbers` and
nothing else. Section 7 derives IVT, MVT and Banach from it. Section 8 shows they cannot be
derived from less, and cannot be stated in totum at all.

**Why it is not a totum claim.** A `@theorem`'s claim is a comparison of two
polynomial/rational expressions in the named unknowns (with roots), and `show` proves it by
exhibiting a certificate: a sum of products of given nonnegative facts and of squares
(`prover.py`, `_shown`, `_found`, `_adds_up`; [every-case.md](../../../totum/docs/specs/every-case.md),
"What the search finds"). That fragment is *quantifier-free and universal*. (P) quantifies over
subsets of `R` and asserts the existence of a specific real; it is not such a comparison.
totum's only rule that needs completeness is `settles`, and it gives the limit of a **one-way
scalar motion**, not a supremum of a set
([ADR 25](../../../totum/docs/adr/0025-prove-that-something-settles.md)). So (P) is named, not
proved, and no totum reduction of r3 or r6 can remove it.

## 6. What this discharges

- **r3** `validated_step_existence_and_inclusion`: a theorem resting on the checked scalar core
  and `banach_fixed_point_theorem` (from (P)).
- **r5** `spatial_kustaanheimo_stiefel_identities`: **fully proved**, no `sorry`.
- **r6** `interval_newton_isolates_the_crossing_time`: a theorem resting on the checked scalar
  core and, since 2026-12-17, on the shared copy in p1-certified-prefix-crossing-time
  (validated-tracking J2, J4, J5). Before, it rested on `mean_value_theorem` and
  `intermediate_value_theorem` here (both from (P)); those two theorems are kept.

With a3 (r4, r7), the four named `sorry`s of p1-certified-prefix are all accounted for: r5 is
fully checked here; r3 and r6 are traced here to the single primitive (P); and r4 and r7 are
a3's, resting on a3's **own** named textbook facts (interval analysis and the Taylor-remainder
bounds -- see
[b4-p-parabolic-a3-prefix-completeness.md](b4-p-parabolic-a3-prefix-completeness.md)), **not** on
(P). So this leaf's r3, r5 and r6 are proved-conditional modulo (P) only, but the P1 node as a
whole is **not** modulo (P) alone: a3 carries its own named facts beside (P). P1 does **not**
depend on H16. P2 equality and P3 clearance are untouched ([CORE-c3-p2.md](CORE-c3-p2.md):
equality needs a stable-manifold or separation argument, not an interval test).

**Exact interface to the H fleet.** None. No H16 clause, no note-15 or note-16 bound, no section
family. The H16 interface of P1 is in
[b4-p-parabolic-a1-hypothesis-a-from-h16.md](b4-p-parabolic-a1-hypothesis-a-from-h16.md).

## 7. The three facts derived from (P), written out in full

### 7.1 (P) implies IVT

If `g: [a, b] → R` is continuous and `g(a) < 0 < g(b)`, there is `t* ∈ (a, b)` with `g(t*) = 0`.

Let `S = {t ∈ [a, b] : g(s) < 0 for every s ∈ [a, t]}`. `S` is nonempty (`a ∈ S`) and bounded
above by `b`, so `t* = sup S` exists by (P), and `t* ∈ [a, b]`. For every `s < t*`, some point of
`S` exceeds `s`, so `g(s) < 0`; letting `s → t*` by continuity, `g(t*) <= 0`. If `g(t*) < 0`,
continuity gives `delta > 0` with `g < 0` on `[t*, t* + delta] ∩ [a, b]`, and since `g < 0`
already on `[a, t*]`, this puts `t* + delta/2 ∈ S`, contradicting `t* = sup S`. Hence
`g(t*) = 0`. Finally `t* > a` (as `g(a) < 0` and continuity keeps `g < 0` near `a`) and `t* < b`
(as `g(b) > 0`). QED.

### 7.2 (P) implies MVT

Two lemmas first.

**Nested intervals.** A decreasing sequence of closed intervals `[a_n, b_n]` with `b_n - a_n → 0`
has a common point. *Proof.* The set `{a_n}` is nonempty and bounded above by `b_0`, so
`x = sup {a_n}` exists by (P); each `b_m` is an upper bound (as `a_n <= b_n <= b_m` for `n >= m`),
so `x <= b_m` for every `m`; and `a_m <= x` for every `m`. Hence `x ∈ [a_m, b_m]` for every `m`.
QED.

**Extreme value theorem.** If `g: [a, b] → R` is continuous, `g` attains a greatest value.
*Proof.* `g([a, b])` is nonempty and bounded above (continuity on a compact interval gives a
bound), so `M = sup g([a, b])` exists by (P). For each `n` pick `t_n ∈ [a, b]` with `g(t_n) >=
M - 1/n` (possible since `M` is the least upper bound). Bisect `[a, b]` repeatedly, always
keeping a half that contains `t_n` for infinitely many `n`; the halves are nested closed intervals
of lengths `(b - a)/2^k`, so by the lemma they meet in a point `t*`. Along that subsequence
`t_{n_k} → t*`, and continuity gives `g(t*) = M`. QED.

**Rolle.** If `h: [a, b] → R` is continuous on `[a, b]`, differentiable on `(a, b)`, and
`h(a) = h(b)`, then `h'(xi) = 0` for some `xi ∈ (a, b)`. *Proof.* By the extreme value theorem
`h` attains a maximum and a minimum. If both are at the endpoints, `h` is constant (as
`h(a) = h(b)` is both the max and the min), so `h' = 0` everywhere. Otherwise one is at an
interior point `xi`, and at an interior extremum the derivative is zero: `(h(xi + t) -
h(xi))/t` has one sign for `t > 0` and the other for `t < 0`, so the two-sided limit is `0`.
QED.

**MVT.** Apply Rolle to `h(t) = g(t) - g(a) - ((g(b) - g(a))/(b - a))(t - a)`, which satisfies
`h(a) = h(b) = 0`; the point `xi` gives `g'(xi) = (g(b) - g(a))/(b - a)`, i.e.
`g(b) - g(a) = g'(xi)(b - a)`. The same statement with `(c, t*)` in place of `(a, b)` is what
section 4 uses. QED.

### 7.3 (P) implies Banach, through the completeness of `C([0, h], B)`

**Completeness of `C([0, h], B)`.** Let `(phi_n)` be Cauchy in the sup norm on `[0, h]` with
values in the closed box `B ⊆ R^n`. For each fixed `t`, `(phi_n(t))` is Cauchy in `B`, so it
converges, by (P) applied coordinatewise, to some `phi(t) ∈ R^n`; since `B` is closed,
`phi(t) ∈ B`. Given `eps > 0`, Cauchy-ness gives `N` with `sup_t |phi_m(t) - phi_n(t)| <= eps`
for `m, n >= N`; fixing `t` and letting `m → infinity`, `|phi(t) - phi_n(t)| <= eps` for
`n >= N`, uniformly in `t`. So `phi_n → phi` uniformly. A uniform limit of continuous functions
is continuous: given `eps`, choose `n` with `sup |phi_n - phi| <= eps/3`, then about `t` use the
continuity of `phi_n` (an `eps/3` argument); so `phi ∈ C([0, h], B)`. Hence `C([0, h], B)` is
complete.

**Banach's fixed point theorem.** Let `(X, d)` be complete and `T: X → X` with
`d(T x, T y) <= c d(x, y)`, `0 <= c < 1`. Then `T` has exactly one fixed point. *Uniqueness.* If
`Tx = x`, `Ty = y` then `d(x, y) = d(Tx, Ty) <= c d(x, y)`, so `d(x, y) = 0`. *Existence.* Fix
`x_0` and put `x_{n+1} = T x_n`. Then `d(x_{n+1}, x_n) <= c^n d(x_1, x_0)`, and for `m > n` the
triangle inequality gives `d(x_m, x_n) <= c^n d(x_1, x_0)/(1 - c) → 0`, so `(x_n)` is Cauchy.
Completeness of `X` gives `x_n → x* ∈ X`, and continuity of `T` gives `T x* = x*`. QED. For `X =
C([0, h], B)` this is the fixed point of section 2.

So (P) yields IVT, MVT and Banach. Section 2 and section 4 use them only through these
statements.

## 8. The precise obstruction: (P) is irreducible

Two independent reasons, one about what totum can **state**, one about what the three facts
**imply**.

**(O1) Not totum claims.**
- *IVT and MVT are existential.* IVT says "there exists `t*` with `g(t*) = 0`"; MVT says "there
  exists `xi` with `g(b) - g(a) = g'(xi)(b - a)`". A totum `@theorem` asserts a
  quantifier-free comparison of polynomial/rational terms in the *named* unknowns, and `show`
  proves it by a certificate (section 5). totum has no rule that introduces a witness. So the
  program can only name these facts (`sorry`), never prove them: there is no term `xi` to
  exhibit, and `xi` is not one of the program's unknowns.
- *Banach needs a limit of paths.* Its proof needs the completeness of `C([0, h], B)` (7.3): a
  row of paths with a path as its limit.
  [ADR 25](../../../totum/docs/adr/0025-prove-that-something-settles.md), "What it does not
  do, and what that would take", states that the language has **no words** for a path as a value,
  a row of paths, the integral of a path, one margin for all times, or a limit path shown to obey
  its rates, and that "there is none" -- no such rule.
  [every-case.md](../../../totum/docs/specs/every-case.md), "Limits", says it "cannot show ...
  that a row of paths has a path as its limit". So Banach is not provable in totum either.

**(O2) They are false over `Q`, so they need completeness.** Each fails in the ordered field of
rationals, so none follows from the ordered-field arithmetic (order and squares) that totum's
`show` performs.
- *IVT.* `g(t) = t^2 - 2` on `[1, 2]`: `g(1) = -1 < 0 < 2 = g(2)`, but no rational `t` has
  `t^2 = 2`. So "sign change gives a zero" is false in `Q`.
- *MVT.* `g(t) = t^3` on `[0, 1]`: `(g(1) - g(0))/(1 - 0) = 1`, and `g'(xi) = 3 xi^2 = 1` needs
  `xi = 1/sqrt 3`, not rational. So MVT is false in `Q` for this polynomial.
- *Banach.* `X = [1, 2] ∩ Q` is not complete. `T(x) = (x + 2/x)/2` has `|T'| <= 1/2` on `[1, 2]`
  and `T([1, 2]) = [sqrt 2, 3/2] ⊂ [1, 2]`, but its only fixed point is `x^2 = 2`, i.e.
  `x = sqrt 2 ∉ Q`. So a contraction of an incomplete, nonempty, closed-in-`Q` set need not have
  a fixed point.

Together, (O1) and (O2) say the three facts lie outside every rule totum has: they are not
statable (O1), and any statement implying them fails in a model of the algebraic rules (O2). The
supremum (P) is the single mathematical fact that supplies all three, and it is exactly what
totum lacks. **Hence no totum-only rewriting of r3 or r6 can remove the `sorry`; only a new
totum proof rule (a completeness or fixed-point rule, a totum pull request) could. This is
the precise obstruction, and it is why this leaf stops at `proved-conditional modulo (P)`, not at
`proved`.**

**Caveat, stated plainly.** (O1) is a claim about a *piece of software and its specification*. It
is as rigorous as the specification is faithful: the evidence is the prover (`prover.py`, read),
[every-case.md](../../../totum/docs/specs/every-case.md) (read), and
[ADR 25](../../../totum/docs/adr/0025-prove-that-something-settles.md) (read). It is **not** a
claim that the three theorems are hard or unprovable in ordinary mathematics -- they are standard
and proved above. (O2) is a mathematical statement, checked by the three witnesses, and needs no
software claim.

## 9. Joins made by reading (no program checks them)

1. **J-derive.** The derivation of IVT (7.1), MVT (7.2) and Banach (7.3) from (P). Hand steps;
   totum does not check them.
2. **J-banach.** The vector Picard map on `C([0,h],B)`, its completeness, and Banach's theorem.
   Only the scalar contraction arithmetic is checked.
3. **J-calculus.** The mean value theorem and the intermediate value theorem. Only the scalar
   containment arithmetic is checked.
4. **J-KS-chart.** `L(u)` is the Stiefel-Scheifele KS matrix of the chart of p1-certified-prefix
   and a3. The algebra of `L` is checked; that this `L` is the chart's is a reading join.
5. **J-KS-gauge.** The reduction of `|v|^2` to `4 |u'|^2 / r` and the energy integral `rE = 2|u'|^2 - K` need the gauge
   `(L(u)u')_4 = 0`, not assumed and not part of r5 (section 3).
6. **J-transversal.** `g = R_k^2 - S0^2`, `g' = 2 R_k R_k'`, so `g' > 0` on the step is an
   outward crossing with `R_k > 0`. Program-scalar; the identification is a reading join.
7. **J-rounding.** An implementation computes with outward rounding or exact rationals; no
   program here checks that.
8. **J-shared-newton** (2026-12-17). r6's `g`, `g'`, `lo`, `hi`, `c` and `t*` are the letters of
   p1-certified-prefix-crossing-time's theorem, which states the same claim (a transversal
   crossing with `g' >= lo > 0` on the step has one root, every Newton box contains it, and the
   boxes `N(X) ∩ X` halve and shrink to it); validated-tracking's J4 and J5 are the mean value and
   intermediate value theorems of section 4, word for word.

## 10. Sources, and whether they were read

Read in full: [p1-certified-prefix.md](p1-certified-prefix.md) and `.totum.py`;
[b4-p-parabolic-a3-prefix-completeness.md](b4-p-parabolic-a3-prefix-completeness.md);
[r2-g10-textbook-interval-newton-crossing.md](r2-g10-textbook-interval-newton-crossing.md);
[CORE-c3-p2.md](CORE-c3-p2.md); B-NONH-AUDIT.md section 8; LEAF_B.md rows P1 to P3; CONTINUE.md;
totum `docs/specs/language.md`, `docs/specs/every-case.md`, `docs/specs/sorry.md`,
`docs/adr/0025-prove-that-something-settles.md`, and `src/totum/prover.py` (the prover).

**Quoted, not read:** Moore, *Interval Analysis*; Lohner, AWA; Neumaier, *Interval Methods*;
Banach (1922); Picard (1890) and Lindelof (1894); Kustaanheimo and Stiefel (1965); Levi-Civita
(1920). All are textbook or classical and **nothing here rests on any of them**: the proofs of
sections 2 to 4 are self-contained from (P), and the identity of section 3 is checked exactly. No
float run is used; no number here is an estimate.

## 11. What this does not do

- It does not prove (P): totum has no rule for a supremum (section 8). Strict closure is not
  reached; the status is `proved-conditional`.
- It does not prove P2 equality or P3 clearance, and it cannot: a box enclosure brackets the
  crossing state, it never names it exactly.
- It does not make the constants `L`, `F`, `m` effective; a3 and p1-certified-prefix section 4.4
  give them from `(m, d, delta, E)` with no numerical value.
- It does not implement the enclosure; outward rounding is assumed, not checked (join 7).

## 12. Checks run

```
uv run totum three_bodies/leaves/b4-p-parabolic-a2-validated-prefix-soundness.totum.py
  -> not finished (22 theorems; resting 6 on sorry, 10 on assumptions)

uv run totum --sorries ...same file...
  -> exactly ONE named gap, no error:
     completeness_of_the_real_numbers
       (waiting for it: banach_fixed_point_theorem,
                        validated_step_existence_and_inclusion,
                        mean_value_theorem, intermediate_value_theorem,
                        interval_newton_isolates_the_crossing_time)
```

Since 2026-12-17 (r6 calls the shared copy), totum 0.6.0 gives `not finished (22 theorems;
resting 6 on sorry, 10 on assumptions)`, and `--sorries` lists completeness (for r3, and the two
derived theorems that r6 no longer calls) and validated-tracking's J2, J4 and J5 (for r6).

The named gaps fell from the earlier pass's three (Banach, MVT, IVT) to **one** (completeness).
The six on `sorry` are that one fact and the five theorems that use it (directly or through the
derived facts); the ten on assumptions are the `with given` hypotheses of the Picard and Newton
scalar lemmas, which is how totum reports a conditional implication. The eight fully checked
are the seven KS checks and `spatial_kustaanheimo_stiefel_identities`. No false theorem was
reported. `ruff check` and `ruff format --check` pass on the program. Not run: pytest and
`general_theorem.totum.py --sorries` (deferred to the final judge).
