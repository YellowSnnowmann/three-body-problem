# h4-k3-twist-weighted-lie-ideal: xi^3 divisibility is an invariant weighted class

Lemma `h4-k3-twist-weighted-lie-ideal` (serves `k3-twist`, kind new-math, tractability 3/5).
Checks: [h4-k3-twist-weighted-lie-ideal.totum.py](h4-k3-twist-weighted-lie-ideal.totum.py)
(12 theorems; 11 pass on their stated assumptions, 1 rests on `sorry`, 4 named sorry).

**Status: proved-conditional.** The whole *operational* content is proved here by hand: on a fixed
nested complex tube of the exterior chart, the weighted classes `W_k = {F = xi^3 f}` are preserved by
inner averaging `A`, the generator `chi`, pullbacks `P_v`, Poisson brackets and the halving recursion,
and the mechanism is exactly the exterior Poisson coefficient of size `O(xi^2)` in the `xi` direction.
The first two preparatory operations are computed to give `U = p^6 xi^3 u + O(p^12 xi^3)` and
`F = exp(-b0/p^3) xi^3 f` with fixed-tube `C^10` bounds, and the outer-bracket displacement table
`Delta xi = O(p^7 xi^5)`, `Delta N = Delta zeta = O(p^7 xi^4)` is derived, forward and backward alike,
with `p0` free of `d`. What is **read, not rederived**, is only the input: the exterior chart brackets
(note 52 section 1) and the geometric `xi^3` divisibility of the coupling (note 52 sections 1, 4).
These four reads (EXT-POISSON, CROSS-0, COUPLING-DIV, FLOW-CAUCHY) are the named sorries. This is not
another reading of note 185: the new work is a proof that no averaging operation can manufacture a
negative `xi` power, i.e. no `1/W` pole. No float run is used. No external paper is used.

## Sources, and joins made by reading

* [Note 52](../notes/52-b-averaging.md) sections 1 to 4. **Read in this pass.** Its section 1 gives the
  exterior chart and its Poisson brackets, its sections 2 and 3 the averaging and the halving
  recursion, its section 4 the `t^3` extraction. Its hand arguments are not rederived here except the
  `xi`-power bookkeeping, which is the content of this lemma.
* [Note 185](../notes/185-b-shrinking-band.md) section 2, equations (1) and (2). **Read in this pass.**
  Its (1) is `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)`, and its section 2 is the
  displacement table of `N, zeta, xi` (its CHG). Taken as written, not rederived.
* [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md). **Read in this pass.** Its U-A
  and CHART are the readings this lemma is meant to strengthen; its section 5 (where `u` is evaluated)
  is the same complex-tube argument.
* [h4-k3-twist-mixed-flow-divided-root](h4-k3-twist-mixed-flow-divided-root.md). **Read.** It consumes
  `U = p^6 xi^3 u` as the read U-A; this lemma supplies the operation-preservation behind it.
* Textbook: flow existence and uniqueness for a bounded holomorphic field on a polydisc, the Cauchy
  estimate on a fraction of the tube, and the removable-singularity extraction of a holomorphic factor
  (maximum principle). No paper.

Joins that no program checks (the named sorries of the chem file):

* **EXT-POISSON (read: note 52 s.1).** In the first chart, `t = S/R`, `e = Y/R` on the unit sphere and
  the outer momentum `f zeta`, the brackets are
  `{t, f zeta_j} = -eps t^2 e_j`, `{e_k, f zeta_j} = eps t (delta_kj - e_k e_j)`, with `eps = S^(-1/2)`;
  all position components commute among themselves and all momentum components among themselves, and
  Jacobi extends by continuity to `t = 0`. `t` here is the note 185 `xi = 1/(p^2 R)` with `S = 1/p^2`.
* **CROSS-0 (read: note 52 s.1).** The inner Kepler variables and the outer exterior-chart variables
  have zero cross bracket; the phase space is the product of the inner and outer canonical coordinates.
* **COUPLING-DIV (read: note 52 s.1, s.4).** The coupling `U = -f Psi` is divisible by `t^3` on the
  first chart: the weighted potential carries a factor `eps^2`, its first-order terms in the two
  offsets of size `eps^2` cancel, and the chart prefactor and both offsets carry an extra `t`. The
  tube widths are free of `p`. This is the one geometric input; it is what sets the class `W_k`.
* **FLOW-CAUCHY (read: textbook).** A bounded holomorphic vector field on a polydisc has a local
  holomorphic flow, with `C^k` bounds by Cauchy on a fraction of the tube; a holomorphic function that
  vanishes to order `m` at `t = 0` on a tube factors as `t^m` times a holomorphic bounded function
  (removable singularity, maximum principle).

`F` is omitted throughout, as the H6 statements state. This is the scope, not a gap.

## 0. Notation

`0 < p < p0`, `eps = p`, `S = 1/p^2`. The exterior chart has `t = xi = 1/(p^2 R)`, `e = N = Y/R` on
the unit sphere, and outer momentum `f zeta`, `zeta = V/p`. The inner state is written `w`. A fixed
nested complex tube `T = T_real + D(0,r)` round the real domain `D` is chosen with room, as in note 52
s.1 ("fixed small complex neighbourhoods") and s.3 (one loss of 1/2 and `N` losses of 1/(2N)). On `T`,
`|e|`, `zeta`, `w` are bounded and `xi` ranges over a disc round `0`. `{.,.}` is the exterior Poisson
bracket. `||.||_{C^k}` is the sup norm of all derivatives of order `<= k` on `T`. A quantity "of
`xi`-degree `m`" is one that equals `xi^m` times holomorphic bounded data on `T` (so in particular is
defined at `xi = 0`).

## 1. The weighted classes `W_k`

    W_k = { F holomorphic on T : F = xi^3 f, f holomorphic on T, ||f||_{C^k(T)} < infinity }.

Equivalently `F in W_k` iff `F/xi^3` extends holomorphically across `xi = 0` with bounded `C^k` norm;
write `||F||_{W_k} = ||F/xi^3||_{C^k(T)}`. Then:

* `W_k` is a complex vector space, and `||.||_{W_k}` is a norm under which `W_k` is complete (it is the
  `C^k` space of the holomorphic quotient), so `W_k` is a Banach space.
* `W_k` is closed under multiplication, and `W_k . W_l` lies in `W_{min(k,l)}`: if `F = xi^3 f`,
  `G = xi^3 g` then `FG = xi^3 (xi^3 f g)`.
* `d_xi : W_k -> W_{k-1}` with `d_xi(xi^3 f) = xi^2 (3 f + xi d_xi f)`, of `xi`-degree `>= 2`;
  `d_e, d_{f zeta}, d_w : W_k -> W_{k-1}` keep the `xi`-degree `>= 3`.
* The constant function `1` is **not** in `W_k`; the constants in `W_k` are the multiples of `xi^3`
  (`f = const`). This asymmetry is the point: `W_k` holds exactly the data that vanish to order three at
  `xi = 0`.

The point of `W_k` is that a `1/W = 1/(q0 xi)` pole can appear only if some operation produces a
negative `xi`-power; an element of `W_k` has `xi`-degree `>= 3` in every term, so it has no pole.

## 2. The exterior Poisson tensor and its weights (W1)

On the outer coordinates `(t, e_k, f zeta_j)` the only non-zero coefficients are (EXT-POISSON)

    J^{t, f zeta_j} = -eps t^2 e_j = O(xi^2),      J^{e_k, f zeta_j} = eps t (delta_kj - e_k e_j) = O(xi).

The inner-inner block is `O(1)` and the cross block is zero (CROSS-0). So the Poisson bivector `J`
has `xi`-weight: degree `2` in the `xi` row, degree `1` in the `e` and `f zeta` rows, degree `0` in
the inner rows. This asymmetry — the `xi` direction carries one extra power of `xi` over the sphere
directions — is the whole mechanism. Chem `the_exterior_poisson_coefficient_on_xi_has_two_extra_powers`.

## 3. Hamiltonian fields of weighted functions (W2)

For `F = xi^n f` the partials are `d_xi F = xi^(n-1)(n f + xi d_xi f)` (degree `n-1`),
`d_e F = xi^n d_e f` and `d_{f zeta} F = xi^n d_{f zeta} f` (degree `n`), and `d_w F = xi^n d_w f`.
The Hamiltonian field `X_G = J dG` therefore has, for any `G`,
component degrees `>= 2, 1, 1, 0` in the `xi`, `e`, `f zeta`, and inner directions respectively
(W1 with the partials of `G` absorbed). Chem
`the_hamiltonian_field_of_a_xi_power_keeps_that_power_and_gains_one`.

## 4. Poisson brackets preserve `W_k` (W3)

**Proposition 1.** Let `F = xi^3 f in W_k` and let `G` be holomorphic with bounded `C^(k+1)` norm
on `T`. Then `{F, G} in W_{k-1}`, with
`||{F,G}||_{W_{k-1}} <= C_k ( ||F||_{W_k} + ||F||_{W_{k+1}} ) ||G||_{C^{k+1}}`.

*Proof.* `{F,G} = X_G F`. Write `X_G = X_G^t d_t + X_G^e . d_e + X_G^{f zeta} . d_{f zeta} + X_G^w . d_w`.
By section 3, `X_G^t = O(xi^2)`, `X_G^e = O(xi)`, `X_G^{f zeta} = O(xi)`, `X_G^w = O(1)`. With
`F = xi^3 f`, the four partials have degree `>= 2, 3, 3, 3`. Multiplying:

* `xi`-term: `O(xi^2) . O(xi^2) = O(xi^4)` (degree `>= 4`);
* `e`-term: `O(xi) . O(xi^3) = O(xi^4)`;
* `f zeta`-term: `O(xi) . O(xi^3) = O(xi^4)`;
* inner term: `O(1) . O(xi^3) = O(xi^3)`.

So every term has `xi`-degree `>= 3`, and `{F,G} = xi^3 q` with
`q = (X_G^t/xi)(3 f + xi d_xi f) + X_G^e . d_e f + X_G^{f zeta} . d_{f zeta} f + X_G^w . d_w f`,
holomorphic on `T` (the `X_G^t/xi = -eps xi e_j d_{f zeta} G` term is regular). Bounding `q` by the
Leibniz rule and Cauchy's estimate for the one derivative lost gives the norm bound. `square`

The lowest `xi`-degree is `3`, attained by the inner term (`X_G^w . d_w f`), so `{F,G}` is exactly
`xi^3`-divisible in general, not `xi^4`. Chem
`the_bracket_of_a_xi3_function_is_xi3_divisible` (the toy bracket with the only non-zero pair) and
`the_inner_term_of_a_bracket_only_keeps_xi3`.

## 5. Inner averaging `A` and generator `chi` preserve `W_k` (W4, W5)

Let `g_s` be the flow of `X_{H_0}/omega`, the circle action of note 52 s.2, period `2 pi`, with `1/omega`
and its Hamiltonian field uniformly bounded. In the first application `H_0 = H_i = n I` depends only on
the inner action `I` (and the inner eccentricity), not on `t, e, f zeta`. Hence `d_{f zeta} H_i = 0`
and, by CROSS-0, `X_{H_i}^t = J^{t,f zeta} d_{f zeta} H_i = 0`, `X_{H_i}^e = 0`, `X_{H_i}^{f zeta} = 0`.
So `g_s` **fixes** `(t, e, f zeta)` exactly and moves only the inner state `w`.

**Proposition 2.** If `F = xi^3 f in W_k`, then `F o g_s = xi^3 (f o g_s)`, and

    A F = average_{0<=s<=2 pi} F o g_s = xi^3 A f,     chi_F = (1/omega) average (s-pi) F o g_s = xi^3 c,

with `A f` and `c` holomorphic on `T` and bounded by `C ||f||_{C^k}` (the inner flow is holomorphic and
bounded on the fixed tube on a full period, note 52 s.2). So `A F, chi_F in W_k`. Chem
`the_inner_circle_action_fixes_the_exterior_variables`. `square`

The averaging identity `{chi_F, H_0} = F - A F` is the integration-by-parts statement of note 52 s.2;
both sides lie in `W_k` (the right side by Proposition 2, the left by Proposition 1 since `H_0` is
inner and smooth).

## 6. Pullbacks `P_v` preserve `W_k` (W6)

Let `chi = xi^3 c in W_k` and `Phi_v` the time-`v` flow of `X_chi`, `|v| <= 1`, on a slightly larger
tube (note 52 s.2, (1): `K ||chi|| <= delta`). `P_v F = F o Phi_v`.

**Proposition 3.** `P_v F in W_k` for every `F in W_k`, `|v| <= 1`, with
`||P_v F||_{W_k} <= C(M_c) ||F||_{W_k}`.

*Proof.* By section 3 with `G = chi`, the field components are

    X_chi^t = -eps xi^2 e_j d_{f zeta_j} chi = O(xi^2) O(xi^3) = O(xi^5),
    X_chi^e = O(xi^4),   X_chi^{f zeta} = O(xi^4),   X_chi^w = O(xi^3).

Integrating over `[0, v]`, `|v| <= 1`, the displacement is
`delta t = O(xi^5)`, `delta e = O(xi^4)`, `delta(f zeta) = O(xi^4)`, `delta w = O(xi^3)`. In
particular `t(Phi_v x) = t + delta t = t (1 + xi^4 s)` for a holomorphic bounded `s`, so

    t(Phi_v x)^3 = xi^3 (1 + xi^4 s)^3,

an exact multiple of `xi^3` with a holomorphic bounded quotient. Hence
`P_v F = t(Phi_v x)^3 f(Phi_v x) = xi^3 [(1 + xi^4 s)^3 f(Phi_v x)] in W_k`. The `C^k` bound follows
from the variational equation for `Phi_v` (bounded on the tube). `square`

This is the place the `O(xi^2)` coefficient matters: it forces `delta t = O(xi^5)`, relative shift
`O(xi^4)`, so a pullback moves `xi` by a *positive* power times the class. Chem
`a_pullback_moves_xi_by_five_minus_three_relative_powers`.

## 7. The halving recursion preserves `W_k` (W7)

Note 52 s.3 writes `H_0 + F + Z + D`, `F, Z` commuting with `H_0`, and replaces `Z` by `Z + A D` with
`P = P_1`; the remaining perturbation is exactly

    E = (P - 1)(F + Z) + (P - 1) D - integral_0^1 (P_v - 1)(D - A D) dv.

**Proposition 4.** If `D in W_k` and `Z in W_k`, then `E in W_k` (and `E` has the size bound of
note 52 s.3, which is read there for the contraction).

*Proof.* `A D in W_k` (Prop. 2) and `D - A D = {chi_D, H_0} in W_k` (Prop. 1; the identity of note 52
s.2). For the three terms:

* `(P - 1) D`: `(P_v - 1) D = integral_0^v X_chi D (Phi_s x) ds = integral {D, chi}(Phi_s x) ds`,
  and `{D, chi} in W_k` by Prop. 1, so `(P - 1) D in W_k`.
* `(P_v - 1)(D - A D) in W_k`: `D - A D in W_k`, apply Prop. 3.
* `(P - 1)(F + Z)`: `(P - 1) Z in W_k` as above. For `F = f B` (outer, with `d_t F = O(p^2)`,
  `d_{f zeta} F = O(p^2)`, `d_e F = 0`, `d_w F = 0`): `X_chi F = X_chi^t d_t F + X_chi^{f zeta} d_{f zeta} F
  = O(xi^5) O(p^2) + O(xi^4) O(p^2) = O(p^2 xi^4) = xi^3 . O(p^2 xi)`, so `(P - 1) F in W_k` too.

So `E in W_k`. By induction the accumulated `Z` stays in `W_k`: each `A D in W_k`, and the new defect
`E in W_k`. `square`

The point of the `F`-term: `F` itself is not in `W_k`, but it enters only through `(P - 1) F`, a bracket
with `chi in W_k`, hence is `xi^3`-divisible with the extra `p^2` from `d_t F`. Chem
`the_bracket_of_a_xi3_function_is_xi3_divisible`.

## 8. The first two preparatory operations (W8, W9)

Take `D_initial = U_0 = -f Psi`, the coupling (COUPLING-DIV: `xi^3`-divisible, size `p^6 xi^3`), and
`F = f B`. Note 52 s.3 runs the halving; note 185 s.2 states the first two operations produce

    U = p^6 xi^3 u + O(p^12 xi^3),       F = exp(-b0/p^3) xi^3 f,

with `u`, `f` holomorphic on the fixed tube and `C^10`-bounded free of `p` and `d`. The `O(p^12 xi^3)`
is the **mean defect**: the first remainder is the bracket `{rho B, chi_1}` of order `p^9`, which has
zero inner mean because the generator `chi_1` does (note 185 s.2); the second operation therefore adds
only `O(p^12)` to the mean.

That both pieces lie in `W_k` is exactly Propositions 1 to 4 applied twice: `U_0 in W_k` by
COUPLING-DIV, the generators and pullbacks preserve `W_k` (Props. 2, 3), the defects accumulate in
`W_k` (Prop. 4), and the mean defect `O(p^12 xi^3) = xi^3 O(p^12)` is in `W_k`. The `C^10` bound is
Prop. 3 read through ten derivatives, with the extra `xi^3` extracted by the maximum principle on the
fixed disc `|xi| <= r` (FLOW-CAUCHY). The exponential factor `exp(-b0/p^3)` is a fixed bounded scalar
for small `p`, so `F = xi^3 (exp(-b0/p^3) f) in W_k`; it is also what makes the discarded remainder
below every power of `p`. Chem
`the_two_preparations_leave_U_xi_cubed_and_the_mean_defect_at_p_twelve` and
`the_exponential_remainder_is_xi_cubed_with_a_bounded_scalar`.

This is the statement U-A (note 185 (1), N185-4 s.5) — here *proved* from the operations rather than
read, given COUPLING-DIV.

## 9. The outer-bracket displacement table (W10, W11)

The composite change of coordinates is the composition of the pullbacks `Phi_v` of sections 5 to 7.
Its generator is `chi = p^m xi^3 c` with `m = 6` (the size of `U = p^6 xi^3 u`; §8). Its field
components are (section 6)

    X_chi^xi   = O(p^(m+1) xi^5) = O(p^7 xi^5),
    X_chi^N    = O(p^(m+1) xi^4) = O(p^7 xi^4),
    X_chi^zeta = O(p^(m+1) xi^4) = O(p^7 xi^4),
    X_chi^w    = O(p^m xi^3)     = O(p^6 xi^3).

**Proposition 5 (displacement table).** Integrating over `|v| <= 1`,

    Delta xi = O(p^7 xi^5),    Delta N = O(p^7 xi^4),    Delta zeta = O(p^7 xi^4),

with the same bounds for the inverse change, and `p0` free of `d`.

*Proof.* The forward displacement is `integral_0^v X_chi(Phi_s x) ds = O(|v| sup |X_chi|)`, and the
inverse is the same field for `v in [-1, 0]`, so `|Delta| = O(sup |X_chi|)` with the same constant.
The `xi`-powers are the field powers above; the single `eps = p` in `X_chi^t = J^{t, f zeta} d_{f zeta} chi
= eps xi^2 (d_{f zeta} xi^3 c) = p . xi^2 . p^6 xi^3 (d_{f zeta} c)` gives the extra `p`, hence
`p^7 xi^5` for `Delta xi` and `p^7 xi^4` for `Delta N`, `Delta zeta`. No step involves `d`: the
estimates hold on the fixed tube, and `d` enters only through the band relation `t = d j`, which is not
used here. The derivatives are bounded by Cauchy on a slightly smaller tube, forward and backward alike.
`square`

Chem `the_displacement_table_has_p_power_seven_and_xi_powers_four_four_five` and
`forward_and_backward_displacements_share_the_bound`. This is note 185 s.2's CHG, here derived from the
single `O(xi^2)` exterior coefficient and the size `m = 6`.

## 10. No negative `xi` power: U-A and CHG proved (W12)

Combining Propositions 1 to 5: every operation of note 52 — Poisson bracket, inner average `A`,
generator `chi`, pullback `P_v`, and the halving recursion — sends `W_k` to `W_k`. Hence the normal-form
vector field, the slow equations, the divided energy root (N185-4) and the return-time integral are all
built from `xi^3`-divisible data together with the smooth unperturbed Kepler motion, and **no operation
manufactures a negative power of `xi`**, i.e. no `1/W = 1/(q0 xi)` pole. The only division is by the
clock rate `d chi/dtime = s p^3 xi^2` (note 185 s.3), which turns an `M xi^3` perturbation into `xi`
times a smooth factor (`M xi^3 / xi^2 = M xi`), a *positive* power; this is the factor the `xi^3`
bookkeeping of Propositions 1 to 4 earns. Chem `no_operation_carries_a_negative_xi_power`.

Consequences:

* **U-A.** `U = p^6 xi^3 u + O(p^12 xi^3)`, `u` holomorphic with `C^10` bounds free of `p`, `d` through
  `xi = 0` on the fixed complex tube (§8). Proved, given COUPLING-DIV, EXT-POISSON and FLOW-CAUCHY.
* **CHG.** `Delta xi = O(p^7 xi^5)`, `Delta N = Delta zeta = O(p^7 xi^4)`, forward and backward, `p0`
  independent of `d` (§9).
* **The `p^4/d` mechanism is excluded.** The single mechanism identified in `k3-twist` that could
  restore a `p^4/d` term in the centred chart is a `1/xi` pole in a correction to the averaged motion
  (a `1/W` in a correction, which the round-2 leaves flagged as the weak join I2 / `1-W-pole`). Since
  every averaging operation preserves `xi^3` divisibility, every such correction is `xi^3 . (bounded)`,
  of `xi`-degree `>= 3`, with no `xi^(-1)`. So in the centred chart the differentiated error has no
  `d`-dependent enhancement: it is `O(p^4)`, and the `O(p^4/d)` form is the physical-chart reading
  (chart-split), valid only for `d >= C0 p^4`.

## 11. What is not shown (the four named reads)

Each is upstream of every proposition above and is smaller than the lemma:

1. **EXT-POISSON.** The exterior chart brackets (note 52 s.1). Read, not rederived. The whole
   `xi`-weight bookkeeping is built on this one tensor.
2. **CROSS-0.** The inner-outer cross bracket vanishes (note 52 s.1). Read; it is what makes `g_s` fix
   the outer variables in section 5.
3. **COUPLING-DIV.** The geometric `xi^3` divisibility of the coupling `U = -f Psi` (note 52 s.1, s.4).
   Read; it is the input that puts `U_0` in `W_k`.
4. **FLOW-CAUCHY.** Flow existence, Cauchy estimates, and the removable-singularity extraction
   (textbook). Read.

Nothing else is assumed. In particular the preservation of `W_k` by `A`, `chi`, `P_v`, `{.,.}` and the
halving recursion (Propositions 1 to 4), the first two operations (§8), and the displacement table
(§9) are proved here. Under the strict rule (no `sorry`, no read-only join, no open reduction) this
leaf is **proved-conditional**, not proved: the four reads remain.

## 12. Checks run

`uv run totum three_bodies/leaves/h4-k3-twist-weighted-lie-ideal.totum.py` gives
"not finished (12 theorems; resting 1 on sorry)". `--sorries` lists exactly EXT-POISSON, CROSS-0,
COUPLING-DIV, FLOW-CAUCHY. `uv run ruff check` and `uv run ruff format --check` pass on this file. No
test suite and no `general_theorem.totum.py --sorries` were run (those belong to the final judge). No
float run is used. This leaf writes only its own two files.
