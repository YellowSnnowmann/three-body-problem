# h4-k8-topology-banach-cylinder-homeomorphism: `F = id + b` is a homeomorphism of the cylinder, proved from completeness

Leaf of core **k8-topology** (round 4), kind textbook. It serves the global
route of [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)
section 3 (its Q1, Q2), which is step 1 of the global barrier of
[r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)
and of h43 5(i): the base map `f = id + b` of the extended system is a
homeomorphism of the whole cylinder `Z = S^1 x R` with bounded `T`-displacement.
Program:
[h4-k8-topology-banach-cylinder-homeomorphism.chem.py](h4-k8-topology-banach-cylinder-homeomorphism.chem.py).

**Status: proved.** Every step of the lemma below is shown by hand, from the
completeness of the real line and the geometric estimate. No paper is used.
The two facts a scalar program cannot state — completeness of `R^2`, and the
quotient topology of `R^2 -> R^2 / Z` — are written out in sections 2 and 4 and
named as the program's two `sorry`. This removes the audit's `sorry`
"Banach existence" (its Q2): the existence is now derived, not cited.

**Strict closure: no.** The strict rule wants an independent second agent to
check the whole argument sound. No such check exists for this file. Everything
the check would need is written here; the two `sorry` name only textbook facts
whose proofs are given below (completeness; quotient topology), not open
mathematics.

## 0. Sources, and whether they were read

"Read" means I opened the file and followed the argument. No external paper was
opened for this leaf.

| Source | Status | What it supplies |
|---|---|---|
| [r3-k8-topology-audit-global-extension.md](r3-k8-topology-audit-global-extension.md) sections 3 and 7 | **read** | The statement of this lemma as its Q1, Q2; the role it plays in the global barrier (its step 1) and the end step (its step 3) |
| [h41-graph-transform-gap.md](h41-graph-transform-gap.md) section 4 | **read** | Lemma B, the same argument in `C^6`; the size `e = C'' p^9 <= 1/100`, so `k <= 1/100` |
| [h43-herman-normal-form.md](h43-herman-normal-form.md) item 5(i), via the audit | read there | That `f` is a homeomorphism of `Z` "by Banach"; this leaf is that Banach step |
| [r3-k8-topology-graph-separation.md](r3-k8-topology-graph-separation.md) | read | The neighbouring topological step (a graph separates the cylinder); not used here |

**Joins made by reading (no program checks them):**

- **R1 (consumer join, read).** On the working band the base map `f = id + b` is
  the true reduced return `G`, and on the lift of the whole extended cylinder
  `b` is continuous, periodic in `lambda`, bounded, with `Lip b <= k <= 1/100`.
  This is h41's A1/A2 as read in the audit (its R1). It is a statement about how
  the preceding lemma builds `f`; **nothing below rests on it.** The lemma below
  is proved for an arbitrary continuous globally `k`-Lipschitz `b`.

**Textbook facts used, not read from any source, each proved below:**

- **C.** Completeness of `R` (the Cauchy/least-upper-bound property), hence of
  `R^2 = R x R` (section 2). The one foundational input.
- **L.** A Lipschitz map is continuous, and a limit is unique (section 2,
  steps L1 to L3).
- **Q.** The quotient topology of `R^2 -> R^2 / Z` (section 4): a covering map
  is a quotient map, and a homeomorphism commuting with the deck action descends.

No float run is used. Nothing here is a number from a computation.

## 1. The lemma, precisely

Let `b : R^2 -> R^2` be continuous and globally `k`-Lipschitz:
`|b(x) - b(x')| <= k |x - x'|` for all `x, x'` and some real `0 <= k < 1`. Put
`F = id + b`, i.e. `F(x) = x + b(x)`. Then:

1. For every `y` the map `T_y(x) = y - b(x)` has exactly one fixed point.
2. Hence `F : R^2 -> R^2` is a bijection, and
   `|F^{-1}(y1) - F^{-1}(y2)| <= (1-k)^{-1} |y1 - y2|` for all `y1, y2`.
   So `F` is a homeomorphism of `R^2`.
3. If also `b(x + (1,0)) = b(x)` for all `x`, then `F` and `F^{-1}` descend to
   homeomorphisms `Fbar`, `Fbar^{-1}` of `S^1 x R`, inverse to each other.
4. If `|b_T| <= B`, where `b = (b_lambda, b_T)` and `T` is the second
   coordinate, then at both ends and for both maps: `T(x) > J + B` implies
   `T(F x) > J` and `T(x) < -J - B` implies `T(F x) < -J`, and the same with
   `F^{-1}` in place of `F`.
5. (Combine, section 6.) With `f = id + b` the base map of the extended system
   of h41 and `f = G` on the band (R1), `Fbar` is the required global
   homeomorphism of the cylinder agreeing with `G` on the band.

Note `b` continuous is implied by `b` `k`-Lipschitz; it is stated only to match
the audit.

## 2. Banach on the complete plane

Fix `y`. Everything is scalar and elementary; the only input is completeness.

**2.1 `T_y` is a contraction.** For all `u, v`,
`|T_y(u) - T_y(v)| = |b(u) - b(v)| <= k |u - v|`. (Program:
`the_two_one_sided_maps_have_the_same_gaps`.) So `T_y` shrinks distance by `k`.

**2.2 At most one fixed point.** If `T_y(u) = u` and `T_y(v) = v`, then
`|u - v| = |T_y(u) - T_y(v)| <= k |u - v|`, so `(1-k)|u - v| <= 0`. Since
`1 - k > 0`, `|u - v| <= 0`, so `u = v`. (Program:
`a_contraction_has_at_most_one_fixed_point`.)

**2.3 Existence, from completeness.** Choose `x_0 = y` and set
`x_{n+1} = T_y(x_n) = y - b(x_n)` for `n >= 0`.

*Geometric estimate (checked).* From 2.1, `|x_{n+1} - x_n| = |b(x_n) - b(x_{n-1})|
<= k |x_n - x_{n-1}|`. By induction on `n`, `|x_{n+1} - x_n| <= k^n |x_1 - x_0|`.
(Program: `one_step_shrinks_the_gap_by_k`; the induction is the displayed one-line
step repeated `n` times.) Write `g = |x_1 - x_0|`.

*Tail bound (checked).* For `m > n >= 0`, the triangle inequality and the
geometric estimate give

    |x_m - x_n| <= sum_{i=n}^{m-1} |x_{i+1} - x_i|
               <= g sum_{i=n}^{m-1} k^i
                = g k^n (1 - k^{m-n}) / (1 - k)
               <= g k^n / (1 - k)  =: R_n,

using `k^{m-n} >= 0` and `1 - k > 0`. The self-similar form of this bound is
`R_n = g k^n + k R_n`, i.e. `R_n <= q + k R_n` with `q = g k^n >= 0`, which is
the geometric estimate `T <= q + k T => T <= q / (1-k)` proved as
`the_geometric_tail_is_at_most_its_first_term_over_one_minus_k`.

*`R_n -> 0`.* Since `0 <= k < 1`, `k^n -> 0` (Archimedes: `k^n g / (1-k) < eps`
for all large `n`). Hence `{x_n}` is Cauchy: given `eps > 0`, choose `n` with
`R_n < eps`; then `|x_m - x_n| <= R_n < eps` for all `m > n`.

**(C) Completeness of `R^2`.** The real line `R` is complete: every Cauchy
sequence of reals converges (the least-upper-bound property, equivalently that
`R` is the completion of `Q`; this is the defining property of `R`, taken as
given). A finite product of complete metric spaces is complete: if `(u_k)` is
Cauchy in `R^2`, each coordinate sequence `(u_k^(1))`, `(u_k^(2))` is Cauchy in
`R` (since `|u_k^(i) - u_l^(i)| <= |u_k - u_l|`), so each converges, and
`u_k -> (lim u_k^(1), lim u_k^(2))`. Hence `R^2` is complete. So the Cauchy
sequence `{x_n}` converges to some `x*` in `R^2`.

**(L) `x*` is a fixed point.** `T_y` is `k`-Lipschitz by 2.1, hence continuous:
for `u -> u0`, `|T_y(u) - T_y(u0)| <= k|u - u0| -> 0`. Now

    |x* - T_y(x*)| <= |x* - x_{n+1}| + |x_{n+1} - T_y(x*)|
                   =  |x* - x_{n+1}| + |T_y(x_n) - T_y(x*)|
                   <= |x* - x_{n+1}| + k |x_n - x*|,

and both terms tend to `0` as `n -> oo` (`x_n -> x*` and `x_{n+1} -> x*`). So
`|x* - T_y(x*)| <= 0`, and `|x* - T_y(x*)| >= 0` is a distance, so
`T_y(x*) = x*`. (This is the squeeze in (L); it uses only continuity of `T_y`,
the convergence of `x_n`, and `|.| >= 0`.)

By 2.2 uniqueness, `T_y` has **exactly one** fixed point for each `y`. This
proves 1. (Program: `the_contraction_has_a_fixed_point`, a named `sorry` for the
two steps C and L, both shown above.)

## 3. `F` is a homeomorphism of the plane

**3.1 `F` is a bijection.** For fixed `y`, `F(x) = y` iff `x + b(x) = y` iff
`x = y - b(x) = T_y(x)`. So the solutions of `F(x) = y` are exactly the fixed
points of `T_y`, of which there is exactly one by section 2. Hence `F` is a
bijection `R^2 -> R^2`.

**3.2 `F` is Lipschitz.** `|F(x) - F(x')| = |(x - x') + (b(x) - b(x'))| <=
|x - x'| + |b(x) - b(x')| <= (1 + k) |x - x'|`. (Program:
`the_map_moves_points_by_at_most_one_plus_k`.) In particular `F` is continuous.

**3.3 `F^{-1}` is Lipschitz with constant `(1-k)^{-1}`.** Put `y = F(x)`,
`y' = F(x')`. Then `x - x' = (y - y') - (b(x) - b(x'))`, so
`|x - x'| <= |y - y'| + |b(x) - b(x')| <= |y - y'| + k |x - x'|`. Hence
`(1-k)|x - x'| <= |y - y'|`, and since `1 - k > 0`,

    |F^{-1}(y) - F^{-1}(y')| = |x - x'| <= (1-k)^{-1} |y - y'|.

(Program: `the_inverse_moves_points_by_at_most_one_over_one_minus_k`.) In
particular `F^{-1}` is continuous.

A bijection whose inverse is continuous is a homeomorphism, so **3.4** `F` is a
homeomorphism of `R^2` onto itself. This is statement 2. Statements 3.2 and 3.3
also show `F` and `F^{-1}` are Lipschitz, which is what a reverse-time traverse
(following the orbit backwards) needs; `F^{-1}` is no worse than `(1-k)^{-1}`
times `id` on distances.

## 4. Periodicity: descent to the cylinder

Assume `b(x + (1,0)) = b(x)` for all `x`. Write `e1 = (1,0)` and
`tau(x) = x + e1`.

**4.1 `F` commutes with `tau`.** In coordinates `x = (lambda, T)`,
`F(lambda, T) = (lambda + b_lambda(lambda,T), T + b_T(lambda,T))`. Then

    F(tau x) = F(lambda + 1, T) = (lambda + 1 + b_lambda(lambda+1,T), T + b_T(lambda+1,T))
             = (lambda + 1 + b_lambda(x), T + b_T(x)) = F(x) + e1 = tau(F(x)),

using the periodicity `b(lambda+1,T) = b(lambda,T)`. So `F tau = tau F`.
(Program: `the_lambda_component_of_F_shifts_by_one` and
`the_T_component_of_F_is_periodic`, the two component identities.)

**4.2 All integer powers.** By induction `F tau^n = tau^n F` for `n >= 0`.
Applying `F^{-1}` to both sides of `F tau = tau F` gives `tau F^{-1} = F^{-1} tau`
(namely `F^{-1} tau = F^{-1} tau F F^{-1} = F^{-1} F tau F^{-1} = tau F^{-1}`),
so by induction `F tau^n = tau^n F` for all `n in Z`.

**4.3 The quotient (Q).** The translations `{tau^n : n in Z}` form a group
`Gamma` isomorphic to `Z`, acting freely and properly discontinuously on `R^2`
by deck transformations of the covering `pi : R^2 -> R^2/Gamma`. The quotient
`R^2/Gamma` is homeomorphic to `S^1 x R` by `[(lambda, T)] |-> (lambda mod 1, T)`
(each orbit `{(lambda + n, T)}` is exactly the `T`-level circle). Call this space
the cylinder `Z`, and write `pi : R^2 -> Z` for the quotient map.

**4.4 `F` descends.** By 4.2, if `x' = tau^n x` then `F(x') = tau^n F(x)`, so
`pi(F(x')) = pi(F(x))`. Hence `Fbar([x]) := pi(F(x))` is well defined, and
`Fbar pi = pi F`. Likewise `F^{-1}` commutes with `tau` (4.2), so it descends to
`Gbar` with `Gbar pi = pi F^{-1}`.

**4.5 `Fbar` is a homeomorphism.** `pi` is a covering map (a local
homeomorphism onto, surjective), hence open, hence a quotient map. A map
`h : Z -> Z` is continuous iff `h pi` is continuous (the universal property of a
quotient map). Since `Fbar pi = pi F` is continuous (`pi` and `F` are), `Fbar`
is continuous; similarly `Gbar` is. Finally `Gbar Fbar` and `Fbar Gbar` are
`id_Z` because `pi` is surjective and `pi Gbar Fbar = pi F^{-1} F = pi =
id_Z pi`. So `Fbar` is a bijection with continuous inverse `Gbar`: a
homeomorphism of `Z = S^1 x R`. This is statement 3. (Program:
`a_translation_equivariant_homeomorphism_descends_to_the_cylinder`, a named
`sorry` for Q, shown above.)

## 5. Explicit end preservation at both ends

Write `b = (b_lambda, b_T)` in `(lambda, T)` coordinates, and assume
`|b_T(x)| <= B` for all `x`.

**5.1 For `F`.** `T(F x) = T(x) + b_T(x) >= T(x) - B`. So

- `T(x) > J + B` implies `T(F x) >= T(x) - B > J`, and
- `T(x) < -J - B` implies `T(F x) <= T(x) + B < -J`.

(Program: `a_point_high_enough_is_carried_above_J_by_F`,
`a_point_low_enough_is_carried_below_minus_J_by_F`.) So `F` maps the high end
`{T > J+B}` into `{T > J}` and the low end `{T < -J-B}` into `{T < -J}`.

**5.2 For `F^{-1}`.** Let `x = F^{-1}(y)`, so `y = x + b(x)` and
`x = y - b(x)`. Then `T(x) = T(y) - b_T(x)`, so
`|T(F^{-1}(y)) - T(y)| = |b_T(x)| <= B`. Hence the same two implications hold
with `T(y)` in place of `T(x)` and `F^{-1}` in place of `F`. (Program:
`a_point_high_enough_is_carried_above_J_by_the_inverse`,
`a_point_low_enough_is_carried_below_minus_J_by_the_inverse`.)

**5.3 On the cylinder.** `T` is a well-defined function on `Z = S^1 x R`, so
5.1 and 5.2 read verbatim for `Fbar` and `Fbar^{-1}`: `Fbar` and `Fbar^{-1}`
each preserve both ends. This is statement 4, exactly the form the audit asks
for ("`T(x) > J+B` implies `T(Fx) > J`").

This is what replaces "end preservation by a degree count" and "a step bound
`S`" of the earlier routes: no winding number, no degree, and no bound on the
number of steps is used. The bound `B = sup |b_T|` is h41's bounded
`T`-displacement.

## 6. Combining with the preceding lemma

The preceding lemma ([h41-graph-transform-gap](h41-graph-transform-gap.md),
A1/A2, and h43 5(i)) constructs the base map `f` of the extended system as
`f = id + b` on the whole cylinder `Z`, with `b` periodic in `lambda` and
`Lip b <= k <= 1/100` (its `e = C'' p^9`, `h41` section 4). Sections 2 to 5
above are the topological content of that construction: `F = id + b` is a
homeomorphism of the cylinder (4.5), its inverse is Lipschitz (3.3), and both
ends are preserved with displacement `B` (5.3). Hence `f` is a global
homeomorphism of `Z`, and the audit's `sorry` "Banach existence" (its Q2) is
discharged: existence comes from completeness (C) and the geometric estimate,
not from a citation.

By **R1** (read; h41 A1) `f = G` on the working band, where `G` is the true
reduced return. So `f = Fbar` is the required global homeomorphism agreeing
with `G` on the band, which is the object h5 Z4 and h43 (i) call `G~`. Its
bounded displacement `B` is what the barrier of the audit's section 3 step 3
uses, together with graph separation (T1 to T3) and the IVT, and no Jordan,
Schoenflies, invariance of domain or winding number. The single remaining input
of that barrier is R1 itself (the `d`-uniform bound `Lip b < 1` over the whole
`d`-range, section 6 of the audit); that is analysis, not topology, and is
outside this leaf.

## 7. Program, run, and what it rests on

    uv run chemlean three_bodies/leaves/h4-k8-topology-banach-cylinder-homeomorphism.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k8-topology-banach-cylinder-homeomorphism.chem.py

The first prints the two `@main` lines and reports "not finished (14 theorems;
resting 2 on sorry, 12 on assumptions)" and exits 0. The second lists exactly
two `sorry`, both proved by hand here:

1. `the_contraction_has_a_fixed_point` — sections 2.1 to 2.3, steps (C) and (L).
   Completeness of `R^2` is the one foundational input; the tail bound,
   convergence to the fixed point and uniqueness are all shown above.
2. `a_translation_equivariant_homeomorphism_descends_to_the_cylinder` —
   section 4, step (Q). Standard quotient/covering topology, shown above.

"Resting 12 on assumptions" counts the `given` blocks: the program takes the
Lipschitz bound, the periodicity and `|b_T| <= B` as hypotheses, exactly as the
lemma states them, and checks the inequalities they imply. The scalar identities
(`one_step_shrinks_the_gap_by_k`,
`the_geometric_tail_is_at_most_its_first_term_over_one_minus_k`,
`the_inverse_moves_points_by_at_most_one_over_one_minus_k`,
`the_map_moves_points_by_at_most_one_plus_k`, the two component shift identities,
and the four end inequalities) are checked, not `sorry`.

## 8. What is closed, and what is not

**Closed (shown here).** Statements 1 to 4 of section 1: the contraction has a
unique fixed point (section 2), `F = id + b` is a homeomorphism of `R^2` with
Lipschitz inverse `(1-k)^{-1}` (section 3), a periodic `b` makes `F` and
`F^{-1}` descend to the cylinder (section 4), and `|b_T| <= B` gives end
preservation at both ends for both maps (section 5). The audit's Q2 "Banach
existence" is no longer a citation: it is proved from completeness.

**Not closed (named, not hidden).**

- The two program `sorry` (completeness; quotient topology) are not machine
  checked. Both are textbook, both are written out above, neither is open
  mathematics.
- **R1** ("`f = G` on the band", and `Lip b < 1` uniformly over the whole
  `d`-range of the extended cylinder) is a read join from h41/h43. The `d`-range
  is the audit's open item (its section 6) and is not settled here.
- **Strict closure** also needs a second agent to check this argument; none has.

No claim in this leaf is weakened to make it pass. The hypothesis `k < 1` is
exactly h41's `e <= 1/100`, and the constants `(1-k)^{-1}`, `1+k`, and `B` are
the true ones.

## 9. Files read and checks

Read: [r3-k8-topology-audit-global-extension.md](r3-k8-topology-audit-global-extension.md)
sections 3 and 7; [h41-graph-transform-gap.md](h41-graph-transform-gap.md)
sections 1 to 4 and 7; [h43-herman-normal-form.md](h43-herman-normal-form.md)
item 5(i) as reported; [r3-k8-topology-graph-separation.md](r3-k8-topology-graph-separation.md)
in full. No paper was opened. Ran `uv run chemlean` and `--sorries` on this
leaf's program only. `general_theorem.chem.py`, the test suite and `ruff` were
not run (no file they use was changed). No round-1, round-2 or round-3 leaf was
edited. No commit was made. A float run is not used.
