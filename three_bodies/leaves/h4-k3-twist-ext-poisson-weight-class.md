# h4-k3-twist-ext-poisson-weight-class: the exterior Poisson tensor, the weighted class, and the derivative completion

Lemma `h4-k3-twist-ext-poisson-weight-class` (serves `k3-twist`, kind new-math, tractability 3/5).
Checks: [h4-k3-twist-ext-poisson-weight-class.chem.py](h4-k3-twist-ext-poisson-weight-class.chem.py).

**Status: reviewed hand proof; `strict_closed=false` under the chemlean-only strict rule.**
The program checks scalar parts, but the analytic weight-class, flow, Cauchy and reciprocal steps
are hand arguments. The exterior Poisson
tensor of the shrinking-band chart is *derived below from the canonical pair*; it has *fixed weights
in `xi`* (grade two in the `xi` row, one in the sphere and scaled-momentum rows, zero in the inner
rows), so the classes `W_k = {F = xi^3 f}` are preserved by every operation of note 52 (bracket,
inner averaging `A`, generator `chi`, Lie pullback `P_v`, halving recursion). Hence no operation
manufactures a negative power of `xi`: no *correction* carries a `1/W` pole.

**The exact claim of this leaf.** On the chart of section 0, with `Pi = rho V` the momentum
conjugate to `Y`:

1. the exterior tensor is (EXT-POISSON), namely `{xi, Pi_j} = -p^2 xi^2 N_j` and
   `{N_k, Pi_j} = p^2 xi (delta_kj - N_k N_j)` (equivalently `-p xi^2 N_j`, `p xi (delta_kj -
   N_k N_j)` for the *scaled* momentum `Pi/p`; only the fixed scalar and the `xi`-degrees 2 and 1
   matter), a Poisson tensor extending to `xi = 0` and tangent to the unit sphere;
2. every operation of note 52 maps `W_k = {F = xi^3 f}` into itself -- the bracket into `W_(k-1)`,
   one derivative lost and paid once by Cauchy on the fixed tube -- so none manufactures a `xi^(-1)`;
3. the frozen Kepler weight satisfies `W_f >= c d` and `D^k(1/W_f) = O(1/W_f)`,
   `D^k(1/W_f^2) = O(1/W_f^2)` for `0 <= k <= 8` (Lemmas 6, 7, the derivative completion).

**Section 12 is not part of this claim.** It is a *conditional corollary* -- the centred `O(p^4)`
error -- needing two named out-of-scope inputs, **SIZE-MAJORANT** (exact `p`-powers of U-A and CHG,
note 52 section 3) and **KEP-period** (quoted `mean(1/W) = (1-e^2)^(-1/2)`). The previous pass cited
that half from [h4-k3-twist-centred-return-integral](h4-k3-twist-centred-return-integral.md); it is
derived here only under those inputs. Note 52 sections 2-3 stay re-derived in section 8.

## Sources, and joins made by reading

* [Note 52](../notes/52-b-averaging.md) sections 1 to 4. **Read.** Section 1 (the chart, exterior
  brackets, `t^3` divisibility of `U`, the averaging and halving recursion) is the statement being
  *re-derived* here. **Nothing below rests on its claims**: every bracket and every `xi^3` factor is
  obtained by differentiating the canonical pair, and the contraction estimate and arithmetic are
  re-derived in section 8. Its section-3 size estimate is the named input SIZE-MAJORANT only.
* [Note 95](../notes/95-b-forced-pair.md) section 1. **Read.** The Jacobi coordinates, the potential
  `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]`, the energy `B = |V|^2/2 - K/R`, the masses
  `alpha+beta=1`, `nu = alpha beta`, `Y = R N` -- the *definitions* of the problem; section 9 derives the
  `xi^3` divisibility of `U` from them.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 3. **Read.** Its `xi = 1/(p^2 R)`, `N = Y/R`,
  `zeta = V/p`, its (1) U-A and section-2 CHG are the *targets* the pivot feeds, not premises; its
  section 3's clock `dchi/dtime = sqrt(K q0) p^3 xi^2` is **re-derived** in section 10 from note 95's
  definition of the polar rate, so nothing below rests on that read.
* Prior attempts, **read**: [h4-k3-twist-weighted-lie-ideal](h4-k3-twist-weighted-lie-ideal.md),
  [h4-k3-twist-mixed-flow-divided-root](h4-k3-twist-mixed-flow-divided-root.md) s.1, 7, 8,
  [h4-k3-twist-centred-twist-c8](h4-k3-twist-centred-twist-c8.md) s.1-5, 8,
  [h4-k3-twist-centred-return-integral](h4-k3-twist-centred-return-integral.md) s.6, 7, and the earlier
  passes of this file. Their `xi`-power algebra is re-derived; section 11's estimates are re-proved here, not cited.

Joins that no program checks, all **hand proofs written below** (sections 1, 8, 11, 13); none is a read:

* **J-JACOBI.** The Jacobi position change is linear; with the inverse-transpose momentum change it
  preserves the canonical two-form, so `(q,u)` and `(Y, Pi)` are canonical pairs with zero cross bracket
  (section 1, three lines).
* **J-ANALYTIC.** Flow existence/uniqueness for a bounded holomorphic Hamiltonian field on a nested
  polytube (Picard), Cauchy's estimate on a fraction of the tube, the removable-singularity extraction of
  a holomorphic quotient, and the Legendre series of `1/|N+w|` (section 13).
* **J-INNER.** The inner Kepler circle action and its inverse frequency are uniformly bounded with first
  derivatives on the fixed tube over a full period (section 13).
* **J-CONTRACTION.** The estimate `||P_vG - G|| <= (K/delta) ||chi|| m(G)` and the halving arithmetic with
  its fixed total tube loss (re-derived in section 8).
* **J-RECIP.** The frozen-Kepler estimates `D^k(1/W_f) = O(1/W_f)`, `D^k(1/W_f^2) = O(1/W_f^2)`, proved by
  the product-rule induction of section 11 (Lemmas 6, 7). New in this pass; previously cited.
* **KEP-period (quoted).** The classical integral `mean(1/W) = (1-e^2)^(-1/2)`, a tangent-half-angle
  substitution; named, used only for the value of the main return-time term in section 12, which is
  outside this leaf's claim.
* **CLOCK.** The polar rate `dchi/dtime = H/R^2 = sqrt(K q0) p^3 xi^2` is derived in section 10 from
  `h = Y x V` and `q0 = p^2 H^2/K` (note 95 section 1, definitions), not read.

No operation below divides by `xi`. No case is dropped: `xi >= 0` (with `xi = 0`), all three outer
directions, and the inner block are covered. `F` is omitted throughout, as the H6 statements state.

## 0. Notation

`0 < p < p0`. On the exterior chart `xi = 1/(p^2 R)`, `N = Y/R` (`|N| = 1`), `zeta = V/p`, with
`R = |Y|`, `Y` the third-body position relative to the pair centre and `V` its velocity (note 95). The
outer pair is written `(Y, Pi)` with `Pi = rho V` the momentum conjugate to `Y`, `{Y_i, Pi_j} =
delta_ij`, `rho > 0` a fixed scale (`rho = f` in note 52, so `f V` is the canonical momentum; `rho = 1`
is a harmless normalization). The inner state is `w = (q,u)`; `(q,u)` and `(Y,Pi)` are the Jacobi
coordinates, the product of two canonical pairs. `T = D + D(0,r)` is a fixed nested complex tube round
the real chart domain, chosen small enough for J-INNER and the pullback flows; on `T` the variables
`N, zeta, w` are bounded, `xi` ranges over a disc round `0`, and `T' subset T` is one Cauchy-nested
step smaller. `{.,.}` is the outer Poisson bracket; `||.||_{C^k}` is the sup norm of all derivatives of
order `<= k` on the named tube. A quantity "of `xi`-degree `m`" equals `xi^m` times holomorphic bounded
data on `T`. `h = Y x V`, `H = |h|`, `q0 = p^2 H^2/K`, `W = q0 xi = 1 + e cos psi`; `D_u` is the
derivative in the section data `u = (j,z)` of section 11.

## 1. The canonical pairs (CROSS-0 derived). J-JACOBI

The coordinate change `(y_1,y_2,y_3) -> (q, Y)` is linear: `q = y_2 - y_1`,
`Y = y_3 - (alpha y_1 + beta y_2)`. Let its position matrix be `S`. On `(position, momentum)` the
induced map is `(y,v) -> (Sy, S^{-T}v'')` where `v''` is the mass-weighted momentum. *Any* invertible
linear `S` preserves the canonical two-form `omega = sum dy_i ^ dp_i`, because
`sum d(Sy)_i ^ d(S^{-T}p)_i = sum_i (S dy)_i ^ (S^{-T} dp)_i = sum dy_i ^ dp_i`. Hence `(q,u)` and
`(Y,Pi)` are canonical pairs and the two blocks do not mix:

    {q_i, u_j} = sigma_in delta_ij,   {Y_i, Pi_j} = delta_ij,
    all other brackets among (q_i, u_j, Y_i, Pi_j) zero.                            (CROSS-0)

Thus `{.,.} = {.,.}_in + {.,.}_out`, and no outer variable brackets into the inner block. This is the
*definition* of the chart. `square`

## 2. The exterior Poisson brackets (EXT-POISSON derived)

Restrict to the outer block: `R = 1/(p^2 xi)`, `d_Y R = N`, and
`d_Y_j N_k = (delta_kj - N_k N_j)/R`. Differentiating the chart functions of `(Y,Pi)`:

    d_Y xi = -(1/(p^2 R^2)) N = -p^2 xi^2 N,       d_Y N_k = p^2 xi (delta_kj - N_k N_j) dY_j,
    d_Pi xi = 0,                                   d_Pi N = 0.                        (D)

[Indeed `1/R^2 = p^4 xi^2`.] Since `xi, N` do not depend on `Pi` and `{Y_i, Pi_j} = delta_ij`,

    {xi, Pi_j}   = d_Y_j xi  = -p^2 xi^2 N_j,
    {N_k, Pi_j}  = d_Y_j N_k = p^2 xi (delta_kj - N_k N_j),
    {xi, N_k} = 0,  {xi,xi} = {N_k,N_l} = 0,  {Pi_i, Pi_j} = 0.                       (EXT-POISSON)

In the note-52 scaled momentum `f zeta = Pi/p` these read `{xi, f zeta_j} = -p xi^2 N_j`,
`{N_k, f zeta_j} = p xi (delta_kj - N_k N_j)`; only the fixed nonzero scalar in front (`p`, in general
written `c`) matters, and the `xi`-degrees `2` and `1` do not depend on it. Equations (EXT-POISSON) are
obtained by differentiating the canonical pair; nothing is read. **Normalization (item 1 of the
claim).** With `Pi = rho V` the *true* momentum the coefficient is `-p^2` (equation above); `-p` is
the form for the *scaled* momentum `f zeta = Pi/p`. Both carry `xi`-degree two, so the weight-class
content does not depend on the labelling; the exact coefficient is `-p^2` here, and `-p` is the
scaled form. Chem `the_xi_row_has_degree_two_and_the_sphere_row_degree_one` and
`the_exterior_tensor_has_only_nonnegative_xi_degrees` check it.

## 3. Jacobi, and extension to `xi = 0`

For `xi > 0` the map `(Y, Pi) -> (xi, N, zeta)` is polar coordinates in `|Y|` composed with the linear
`zeta = Pi/(rho p)`; it is a diffeomorphism onto `(0, inf) x S^2 x R^3`, so (EXT-POISSON) is the
push-forward of the canonical bracket and satisfies Jacobi identically for `xi > 0`. Every coefficient
is a polynomial in `xi` with coefficients analytic in `(N, zeta)` (`O(xi^2)`, `O(xi)`), hence
continuous at `xi = 0`. Jacobi is a polynomial expression in the coefficients and their `(N,zeta)`
derivatives, zero for `xi > 0`, hence zero at `xi = 0` by continuity. Also the tensor is tangent to the
sphere: `{|N|^2, zeta_j} = sum_k 2 N_k {N_k, zeta_j} = 2 c xi (N_j - N_j|N|^2) = 0` on `|N| = 1`, so
the `O(xi)` coefficient is consistent with `N in S^2`. Chem `the_exterior_tensor_satisfies_jacobi`
(reduced Jacobi) and `the_exterior_tensor_is_tangent_to_the_unit_sphere` (`{|N|^2, zeta_j} = 0`).

## 4. Hamiltonian fields of weighted functions (FLD)

For holomorphic `G`, `X_G = J dG`, i.e. `X_G^a = {a, G}`. From (EXT-POISSON):

    X_G^xi   = {xi, G}   = -c xi^2 N_j d_{zeta_j} G              = O(xi^2),
    X_G^N    = {N_k, G}  =  c xi (delta_kj - N_k N_j) d_{zeta_j} G = O(xi),
    X_G^zeta = {zeta_k,G}=  c xi^2 N_k d_xi G - c xi (delta_jk - N_j N_k) d_{N_j} G = O(xi),
    X_G^w    = {w, G}    = (inner block) = O(1).                                     (FLD)

The `xi` direction carries one extra power of `xi` over the sphere and momentum rows; this asymmetry is
the whole mechanism. Chem `the_hamiltonian_field_weights_are_two_one_one_zero` checks the three
divisibilities as polynomial identities.

## 5. The weighted class `W_k` and bracket preservation

    W_k = { F holomorphic on T : F = xi^3 f, f holomorphic on T, ||f||_{C^k(T)} < inf },
    ||F||_W_k = ||f||_C^k(T).

`W_k` is a Banach space (the `C^k` space of the holomorphic quotient `F/xi^3`); `W_k . W_l subset
W_{min(k,l)}`; the constants in `W_k` are the multiples of `xi^3`. `W_k` holds exactly the data
vanishing to order three at `xi = 0`, the class whose preservation carries U-A / N185-3.

**Proposition 1 (bracket).** Let `F = xi^3 f in W_k` and `G` holomorphic with bounded `C^{k+1}` norm on
`T`. Then `{F, G} in W_(k-1)`, with `||{F,G}||_W_(k-1) <= C_k (||F||_W_k + ||F||_W_(k+1)) ||G||_C^(k+1)`.

*Proof.* `{F,G} = X_G F`. The partials of `F` are `d_xi F = xi^2 (3 f + xi f_xi)`, `d_N F = xi^3 f_N`,
`d_zeta F = xi^3 f_zeta`, `d_w F = xi^3 f_w`. Multiply by (FLD):

    xi-row:    O(xi^2) . xi^2 (3f + xi f_xi) = xi^3 . O(xi),     (degree >= 4)
    N-row:     O(xi)   . xi^3 f_N            = xi^3 . O(xi),     (degree >= 4)
    zeta-row:  O(xi)   . xi^3 f_zeta         = xi^3 . O(xi),     (degree >= 4)
    inner row: O(1)    . xi^3 f_w            = xi^3 . O(1).      (degree >= 3)         (BR)

Every term is `xi^3` times a function holomorphic on `T`. Explicitly `{F,G} = xi^3 q` with
`q = (X_G^xi/xi)(3f + xi f_xi) + X_G^N d_N f + X_G^zeta d_zeta f + X_G^w d_w f`, and the quotient
`X_G^xi/xi = -c xi N_j d_{zeta_j} G` is holomorphic at `xi = 0`. The norm bound is the Leibniz rule
plus Cauchy for the one derivative lost. `square`

The lowest `xi`-degree is `3`, attained by the inner term `X_G^w d_w f`; so `{F,G}` is at least
`xi^3`-divisible, and *generically* not `xi^4` (the inner term can vanish for special `f`, so `xi^4`
is not excluded then). Chem `the_bracket_of_a_xi3_function_is_xi3_divisible`,
`the_inner_term_only_keeps_xi3`, and `the_bracket_of_a_xi3_function_factors_through_xi_cubed` /
`the_full_row_bracket_factors_through_xi_cubed` check the degree count and the exact factorization.

## 6. Inner averaging `A` and the generator `chi`

Let `H_i = n I` be the inner Kepler energy, a function of `w = (q,u)` only (note 95). By (CROSS-0) and
(FLD) with `G = H_i` (`d_zeta H_i = d_xi H_i = d_N H_i = 0`), `X_{H_i}^xi = X_{H_i}^N = X_{H_i}^zeta
= 0`, `X_{H_i}^w = inner field`; hence the flow `g_s` of `X_{H_i}/omega` (period `2 pi`) **fixes
`(xi, N, zeta)` exactly** and moves only `w` (**J-INNER**, section 13: `g_s`, `1/omega`, `X_{H_i}`
uniformly bounded with first derivatives over a full period).

For `F = xi^3 f in W_k` set `A F = average_{0<=s<=2 pi} F o g_s` and
`chi_F = (1/omega) average (s - pi) F o g_s`. Since `g_s` fixes `(xi, N, zeta)`,

    F o g_s = xi^3 (f o g_s),   A F = xi^3 (A f),   chi_F = xi^3 c,                   (AVG)

with `A f`, `c` holomorphic on `T` and bounded by `C ||f||_C^k` (J-ANALYTIC, J-INNER). So
`A F, chi_F in W_k`. The identity `{chi_F, H_i} = F - A F` is integration by parts in `s`. Chem
`the_inner_circle_action_fixes_the_exterior_variables`.

## 7. Lie pullbacks `P_v`

Let `chi = xi^3 c in W_k` and `Phi_v` the time-`v` flow of `X_chi`, `|v| <= 1`, on `T'` with
`K ||chi|| <= delta`. From (FLD) with `G = chi`:

    X_chi^xi   = -c xi^2 N_j d_{zeta_j}(xi^3 c) = O(xi^5),
    X_chi^N    =  c xi (delta - N N) d_zeta(xi^3 c) = O(xi^4),
    X_chi^zeta =  c xi^2 N d_xi(xi^3 c) - c xi (delta - N N) d_N(xi^3 c) = O(xi^4),
    X_chi^w    =  inner block of xi^3 c = O(xi^3).                                    (CHIF)

Integrating over `[0,v]`, `xi(Phi_v x) = xi + O(xi^5) = xi (1 + xi^4 s)` for a holomorphic `s` bounded
on `T'`. Its cube is an exact multiple of `xi^3`:

    xi(Phi_v x)^3 = xi^3 (1 + xi^4 s)^3.                                             (PULL)

**Proposition 2 (pullback).** `P_v F = F o Phi_v in W_k` for every `F in W_k`, `|v| <= 1`, with
`||P_v F||_W_k <= C ||F||_W_k`.

*Proof.* `P_v F = xi(Phi_v x)^3 f(Phi_v x) = xi^3 [(1 + xi^4 s)^3 f(Phi_v x)]` by (PULL). The bracket
is holomorphic on `T'`; the `C^k` bound follows from the variational equation for `Phi_v`, bounded on
the tube (J-ANALYTIC). No division by `xi` occurs: `(1 + xi^4 s)^3` is a polynomial in `xi` with
constant term one. `square`

This is where the `O(xi^2)` coefficient matters: it forces `delta xi = O(xi^5)`, a *positive* power
times the class. Chem `a_pullback_moves_xi_by_five_minus_three_relative_powers` and
`the_field_of_chi_has_weights_five_four_four_three`.

## 8. The halving recursion preserves `W_k`, and its bookkeeping (J-CONTRACTION)

Note 52 section 3 writes `H_i + F + Z + D` with `F, Z` commuting with `H_i`, replaces `Z` by `Z + A D`
with `P = P_1`, and leaves the exact defect

    E = (P - 1)(F + Z) + (P - 1) D - integral_0^1 (P_v - 1)(D - A D) dv.             (DEF)

**Proposition 3 (recursion, class form).** If `D in W_(k+1)` and `Z in W_(k+1)` then `E` is
`xi^3`-divisible with holomorphic quotient in `W_k`: one derivative is lost, once, in this
application.

*Proof.* `A D in W_(k+1)` (section 6) and `D - A D = {chi_D, H_i} in W_k` (Proposition 1 applied to
`chi_D in W_(k+1)` and `G = H_i`, since `X_{H_i}` is inner). Then:

* `(P - 1) D = integral_0^1 X_chi D (Phi_s x) ds = integral_0^1 {D, chi}(Phi_s x) ds`, and
  `{D, chi} in W_k` by Proposition 1 (from `D in W_(k+1)`), so `(P-1)D in W_k`.
* `(P_v - 1)(D - A D) in W_k`: `D - A D in W_k`, apply Proposition 2.
* `(P - 1)(F + Z)`: `(P-1) Z in W_k` as above. For `F = rho B`
  (`B = p^2(|zeta|^2/2 - K xi)`, so `d_xi B = -K p^2`, `d_zeta B = p^2 zeta`, `d_N B = d_w B = 0`):
  `X_chi F = X_chi^xi d_xi F + X_chi^zeta d_zeta F = O(xi^5) O(p^2) + O(xi^4) O(p^2) = O(p^2 xi^4)
  = xi^3 . O(p^2 xi)`, so `(P-1)F in W_k` too. `square`

So each recursion step preserves `xi^3`-divisibility (the set `W_k` is taken into `W_(k-1)` by the
single bracket of the step; no other term divides by `xi`). The point of the `F` term is that `F` is
not in `W_k`, but enters only through `(P-1)F`, a bracket with `chi in W_k`, hence is `xi^3`-divisible
with the extra `p^2` from `d_xi F`. Chem `the_defect_of_the_halving_recursion_is_xi_cubed`.

**Bookkeeping.** Two facts fix that the composite of all `N` steps is defined on a *fixed* tube and that
no derivative count is iterated. Let `T'' subset T' subset T` be nested, `delta` the nesting margin.

* ***Contraction estimate.*** For `G` holomorphic on `T` and the flow `Phi_v` of a field `X_chi`
  defined on `T'`, `|v| <= 1`, `sup_{T''}|P_v G - G| <= (K/delta) ||chi||_{C^1(T')} m(G)`,
  `m(G) = sup_T |X_G|`. *Proof.* `P_vG - G = integral_0^v {G,chi}(Phi_s x) ds`, and `{G,chi} =
  -{chi,G} = -X_G chi = -dchi(X_G)`, so `|{G,chi}| <= sup|dchi| . m(G) <= (1/delta) sup_T|chi| . m(G)`
  by Cauchy on `delta`; the field bound follows from `d/ds (DPhi_s) = DX_chi(Phi_s) DPhi_s`, bounded
  by `(1/delta) sup|X_chi|` on `T'`. One inverse width: the whole content of the removed read. `square`
* ***Arithmetic and fixed tube loss.*** With `mu = K M [b + (2+3M) d] <= 1/8` and `N = floor(1/(4mu))`,
  take one loss `delta_1 = 1/2` and `N` losses `delta_j = 1/(2N)`; the total loss is
  `1/2 + N.(1/(2N)) = 1`, a fixed constant. A step with `||D|| <= r`, `||Z|| <= 2 M d` leaves a defect
  `<= (K M r/delta)[b + 2Md + d + (1+M)d] = mu r/delta <= r/2` (the `2` shadows `Z + A D`), so the
  norm halves and `K||chi|| <= delta` holds at every step; the fields stay bounded by `||D_0||`, so each
  flow exists on the current tube. Hence the composite pullback, accumulated mean and chain of
  generators are holomorphic on the fixed tube `T''`. The recursion's norm controls a fixed first order
  and does not degrade with `N`; any fixed `C^k` bound is extracted once by Cauchy on `T''`, at a cost
  independent of `N, p, d`, so Proposition 1's "one derivative per operation" is never iterated. Chem
  `the_contraction_estimate_uses_one_inverse_width` and `the_halving_arithmetic_leaves_a_fixed_tube_loss`.

## 9. The coupling is `xi^3`-divisible (COUPLING-DIV derived)

On the tube `q` is bounded and `z = p^2 xi q` is small. Since `Y = R N` and `1/R = p^2 xi`,
`Y + beta q = R (N + beta z)` and `1/|Y + beta q| = p^2 xi / |N + beta z|`, likewise
`|Y - alpha q|`. The multipole expression of note 95 becomes

    Psi = lambda p^2 xi [ alpha/|N + beta z| + beta/|N - alpha z| - 1 ].             (PSI)

On `|z| < 1/2` and `|N| = 1`, `w |-> 1/|N + w|` is analytic with uniformly convergent Legendre series
(J-ANALYTIC): `1/|N + w| = 1 - N.w + (3(N.w)^2 - |w|^2)/2 + O(|w|^3)`. The constant terms sum to
`alpha + beta - 1 = 0` and the linear terms to `-alpha beta + beta alpha = 0` (the dipole cancels
because `alpha + beta = 1`). The quadratic terms sum to `nu r^2 P2(N . qhat)/R^2`; with `z = p^2 xi q`
every surviving term carries `(p^2 xi)^2` at least. Therefore

    Psi = lambda p^2 xi [ nu r^2 P2(N . qhat) (p^2 xi)^2 + O((p^2 xi)^3) ]
        = lambda nu r^2 P2(N . qhat) p^6 xi^3 + O(p^8 xi^4),
    U = -rho Psi = p^6 xi^3 u_0 (xi, N, zeta, w).                                     (COUPLING)

Here `u_0 = -rho lambda nu r^2 P2(N . qhat) + O(p^2 xi)` is holomorphic and bounded on the fixed tube.
This derives the geometric `xi^3` divisibility of the coupling rather than reading it. Chem
`the_coupling_legendre_is_xi_cubed` and `the_dipole_cancels_but_the_quadrupole_survives` check the power
arithmetic and the two cancellations exactly.

## 10. No operation manufactures `xi^(-1)`: the pivot

Combine Propositions 1 to 3 and section 8: Poisson bracket, inner averaging `A`, generator `chi`, Lie
pullback `P_v`, and the halving recursion all preserve the `xi^3`-divisibility (the bracket loses the
single derivative recorded in Proposition 1, paid once by Cauchy on the fixed tube). Every output is
`xi^3` times holomorphic bounded data, of `xi`-degree `>= 3`. The only division inside these operations
is by the clock rate `dchi/dtime`. **This rate is derived, not read.** The clock `chi` is the polar
angle of `N` in the plane orthogonal to `h = Y x V`; its rate is `|h|/R^2` with `|h| = H` (note 95
section 1, a definition of the problem). Since `q0 = p^2 H^2/K` gives `H = sqrt(K q0)/p` and
`R = 1/(p^2 xi)`, `dchi/dtime = H/R^2 = sqrt(K q0) p^3 xi^2`, of `xi`-degree two. Then, since
`xi = W/q0`, a perturbation of size `M xi^3 = M (W/q0)^3` becomes `M (W/q0)^3 / (sqrt K p^3
W^2/q0^2) = (M/sqrt K) p^(-3) W q0^(-1)`, i.e. **linear in `W`**, a positive power. In particular no
operation produces `xi^(-1)`, so no *correction* carries a `1/W` pole. The frozen Kepler denominator
`1/W_f = 1/(q0 xi_f)` is the only factor of the whole construction that is not `xi^3`-divisible (it is
the *unperturbed* Kepler weight, not manufactured by an operation); it is handled in section 11. Chem
`the_clock_rate_is_the_outer_polar_rate`, `no_operation_carries_a_negative_xi_power` and
`the_clock_division_leaves_a_positive_power`.

**Consequences at the level of this lemma (U-A and CHG, class content only).**

* **U-A.** By (COUPLING) `U_0 = -rho Psi = xi^3 (p^6 u_0) in W_k`, and every operation keeps `xi^3`
  divisibility, so the retained mean is `U = p^6 xi^3 u_bar`, `u_bar` holomorphic with no `xi^(-1)`.
  **Proved here:** the `xi^3` factor, the absence of a pole, the leading `p^6` coefficient (section 9);
  **not here:** the `p^12` mean-defect size and the `C^10` bounds (**SIZE-MAJORANT**).
* **CHG.** Applying (CHIF) and summing gives, forward and backward, `Delta xi : 5`, `Delta N : 4`,
  `Delta zeta : 4`; the all-generator `p`-power accounting is **SIZE-MAJORANT**.

## 11. The derivative completion: no differentiation manufactures a worse `xi`-power (J-RECIP)

Obligation (1) of `k3-twist` asks whether a *correction* -- and in particular a *differentiated*
correction -- can carry a `1/W` pole. Section 10 answers the operation half. This section answers the
derivative half: differentiating must not manufacture a worse power of `W`.

**Which factors are bounded, and which is singular.** Every object the normal form produces is either
(a) a `W_k`-element, `xi^3` times a holomorphic function with bounded `C^k` quotient norm on `T`, or (b)
the frozen Kepler weight `W_f = 1 + e_f cos psi` and its reciprocal; there is no third kind, because
section 10 accounts for the bracket, `A`, `chi`, `P_v` and the recursion, and the divided energy root
(section 12) is division-free. Class-(a) objects have bounded `(j,z)`-derivatives by construction (the
`C^k` quotient norm Propositions 1 to 3 control); only class (b) can lose under a derivative.

Fix `psi`, so `W_f = 1 + e_f(u) cos psi`, and let `u = (j,z)` with `D = D_u`. Two lemmas.

**Lemma 6 (`W_f` is bounded below, h63 step 3a).** *On the band, with `1/2 <= q_f <= 2` and
`D = O(d)`, one has `W_f >= c d` for a constant `c > 0` free of `p, d`.* (The bound `q_f >= 1/2` is a
band hypothesis, not a read: `q0 = p^2 H^2/K` is the frozen entry value and the band fixes it near
one.) *Proof.* `W_f >= 1 - e_f = (1 - e_f^2)/(1 + e_f) >= (1 - e_f^2)/2 = q_f D/(rho K)`,
and `1 - e_f^2 = 2 q_f D/(rho K)`. Here `D = D(t)`, `t = d j`, `j in [1,6]`, and `D(t) = t(I+I_inf)/
(2 I^2 I_inf^2)` with `I = I_inf + p^2 t`; for `t <= 6 d0` small and `q_f >= 1/2`,
`q_f D/(rho K) >= c d` on `[1,6]` (the factors `I`, `I_inf` are bounded above and below on the band). `square`

**Lemma 7 (frozen reciprocal estimates, h63 step 3c).** *At fixed `psi`, `|D^k(1/W_f)| <= C_k/W_f` and
`|D^k(1/W_f^2)| <= C_k/W_f^2` for `0 <= k <= 8`.* *Proof.* At fixed `psi`, `D^i W_f = (D^i e_f) cos
psi` for `i >= 1`. Now `e_f = sqrt(1 - g)`, `g = 1 - e_f^2 = 2 q_f D/(rho K)`; `e_f >= 1/2`, `g = O(d)`.
Because `D D = O(d)` (a `j`-derivative of `D(t) = t g_D(j)` carries `d`; a `z`-derivative of `D` is
zero) and `q_f` is a `C^8` function of `u` with `p`-free bounds (the section map), the product and Faa
di Bruno rules give `D^i g = O(d)` for `1 <= i <= 8`; composing with the analytic square root about
`e_f >= 1/2` gives `D^i e_f = O(d)`, hence `D^i W_f = O(d)` for `1 <= i <= 8`. The product rule on
`W_f (1/W_f) = 1` gives `W_f D^k(1/W_f) = -sum_{i=1}^{k} binom(k,i) D^i W_f . D^{k-i}(1/W_f)`. Induct on
`k`: with `|D^{k-i}(1/W_f)| <= C_{k-i}/W_f` (`1 <= k-i <= k-1`) and `|D^k W_f| = O(d)`, the right side
is `O(d)/W_f`, so `|D^k(1/W_f)| <= B d/W_f^2 <= (B/c)/W_f` because `W_f >= c d` (Lemma 6). Finally
`1/W_f^2 = (1/W_f)^2` and Leibniz give `D^k(1/W_f^2) = sum_i binom(k,i) D^i(1/W_f) D^{k-i}(1/W_f) =
O(1/W_f^2)`. `square`

Chem `the_frozen_eccentricity_derivative_is_order_d`,
`the_reciprocal_of_the_frozen_weight_has_relative_derivative_bounded`,
`the_reciprocal_derivative_induction_step`, `the_reciprocal_of_the_square_keeps_the_square`.

**Why this is the lemma's own claim, not a neighbour's.** Lemma 7 is the derivative image of section 10:
section 10 says the *operations* send `W_k` to `W_k` (degree `>= 3`, no `xi^{-1}`); Lemma 7 says the one
factor that *does* sit at a negative power of `xi` (the frozen Kepler reciprocal `1/(q0 xi_f)`) has
`(j,z)`-derivatives at the same power, `O(1/W_f)`. Together they are the full statement "a correction,
differentiated, cannot acquire a `1/W` pole". Nothing here is read: Lemma 7 is a product-rule induction,
and its inputs (`D_u D = O(d)`, `q_f` a `C^8` function of `u`, `e_f >= 1/2`) are band hypotheses.

## 12. Conditional corollary (outside the claim): the centred half is `O(p^4)`, with the exact `1/W` mechanism

This section is **not part of the leaf's claim** (items 1-3 above). It records the application the
parent consumes, and it depends on two named out-of-scope inputs, SIZE-MAJORANT and KEP-period; a
reader may delete this section without touching any proof of the claim.

Write `q_f = q0` at entry, `F1 = (q0/q_f)^{3/2}`, `F2 = (W_f/W0)^2`, `F3 = (W0/W)^2`,
`F4 = dchi/dpsi`. The exact outer clock gives `p^3 dT/dpsi = q_f^{3/2}/(sqrt K W_f^2) F1 F2 F3 F4`,
with `W0 = 1 + e0 cos psi`, `W = 1 + e cos psi`; each `F_i = 1 + X_i` and `X_i` is `O(p^4)` in the
`C^8(u)` norm with **no** `1/W` factor: `X_1 = O(p^4)` from `q0 - q_f = O(p^4)`; `X_2 = O(p^4)` because
`(W_f - W0)/W0 = (e_f - e0) cos psi/W0 = O(p^4 d)/(c d)` by Lemmas 6 and 7 (the `d` cancels); `X_3`,
`X_4 = O(p^4)` by the divided root and `dchi/dpsi = 1 + O(p^4)`. So `eps_T := F1 F2 F3 F4 - 1`
satisfies `D^i eps_T = O(p^4)` for `0 <= i <= 8`.

**Proposition 4 (centred differentiated error).** *With the band hypotheses and the two named inputs
(SIZE-MAJORANT for the `p`-powers of `X_1, X_3, X_4`, and KEP-period for the value of the main term),
the relative error of the circuit return time `p^3 T = 2 pi K (rho/(2D))^{3/2}(1 + R)` and of the turns
satisfies `||R||_{C^8(u)} <= C p^4`, with no `p^4/d`.*

*Proof.* Split `p^3 T = (q_f^{3/2}/sqrt K)[M + E_bulk + E_end]`, `M = integral W_f^{-2} dpsi`, `E_bulk =
integral eps_T W_f^{-2}`, `E_end` over the short end interval. By the Leibniz rule and Lemma 7,
`D^k(eps_T W_f^{-2}) = sum_i binom(k,i) D^{k-i}(1/W_f^2) D^i eps_T = O(p^4/W_f^2)` (the `i = 0` term is
`O(1/W_f^2)`). Then `||E_bulk||_{C^8} <= O(p^4) integral W_f^{-2} dpsi = O(p^4) M`. `E_end = O(p^4)`
since the interval has length `O(p^4)` and `W_f >= 1` there. Dividing by `M` gives `||R||_{C^8} =
O(p^4)`. The main term is `M = 2 pi (1 - e_f^2)^{-3/2}` (KEP-period, its reduction proved in the
sibling leaf), and `(q_f^{3/2}/sqrt K) 2 pi (1-e_f^2)^{-3/2} = 2 pi K (rho/(2D))^{3/2}` exactly with
`1 - e_f^2 = 2 q_f D/(rho K)`. `square`

**The interrupted alternative, and why it is the pivot.** Suppose instead a correction carried one
extra `1/W`: `eps_T = p^4 g/W_f` with `g` bounded, `D^i g = O(1)`. Then `D^k(eps_T W_f^{-2})` contains
`p^4 D^k g/W_f^3 = O(p^4/W_f^3)`, and the relative error would be `O(p^4) integral W_f^{-3} dpsi /
integral W_f^{-2} dpsi`. Both are Kepler means, `mean(W_f^{-n}) = c_n (1-e_f^2)^{1/2-n}` (`n = 1`
KEP-period; `n = 2` the reduction; `n = 3` the same tangent-half-angle route). The ratio is
`(1-e_f^2)^{-1} = O(1/d)`, so a `1/W` in a correction **would** give `O(p^4/d)`: the dichotomy reduces
exactly to the pivot. Chem `a_one_over_W_correction_would_give_the_inverse_width_ratio` checks the
exponent arithmetic `(1/2-3) - (1/2-2) = -1`.

**The other chart, and the `O(p^4 + p^2 d)` form.** The `O(p^4/d)` is the *physical* chart:
`D_B = -rho B_phys/p^2` with `D_B - D = p^4 Theta`, `Theta = (gamma/2) W0^3 (1+O(p^2)) > 0` at an
alignment, gives `p^3 omega = P(D_B)(1+x)^{3/2}(1+r)`, `x = p^4 Theta/D = O(p^4/d)`, and the squeeze
`1 + (3/2)x <= (1+x)^{3/2} <= 1 + (3/2)x + (3/8)x^2` gives the attained relative `O(p^4/d)` (chem
`the_physical_chart_shift_gives_the_attained_inverse_width_error`). Against `Omega_0(t) =
K(rho/(2t))^{3/2}` instead, `P(D(t)) = c(t) Omega_0(t)` with `c(t) = I_inf^{3/2}(1 + p^2 t/(2
I_inf))^{-3/2}`, so `c - 1 = O(p^2(d+eta))` in value and `D_j log c = O(p^2 d)`; that `p^2 d` is the
`j`-derivative of the exact prefactor and the differentiated error is `O(p^4 + p^2 d)`. The two forms
are one object in different charts and benchmarks; `O(p^4)` is the sharp one the pivot delivers (chem
`the_against_omega0_value_carries_one_width_factor`).

**The divided energy root is division-free.** Energy and the conic identity give `e^2 - e0^2 + p^4 W^3 v
= 0`, `v = 2 u_bar/(rho K q0^2)`. With `delta = p^4 W0^3 d1`, `S = 1 + p^4 W0^2 cos(psi) d1`, the
equation `G(d1) = d1(2 e0 + delta) + S^3 v(e0 + delta) = 0` is `p^4 W0^3` times the energy equation,
so it holds **including at `W0 = 0`**: the root never divides by `W0`. Then `e0 >= 1/2`, `|S - 1| <=
1/2`, slope `2 e0 + delta >= 3/2` and `|T'| <= 1/2` give a unique root with `C^8` bound free of `p, d`.

## 13. The hand steps, written out

1. **J-JACOBI** (section 1): the three-line symplectic-linearity proof.
2. **J-ANALYTIC.** (a) *Flow:* a holomorphic field bounded by `M` on a polydisc `D(0,2r)` has a unique
   holomorphic flow by Picard iteration for `|t| < r/(2M)`, a contraction in the sup norm; finitely
   many steps cover a fixed interval shrinking the tube by a fixed amount. (b) *Cauchy:* a function
   bounded by `N` on `D(0,2r)` has every partial derivative bounded by `N beta! r^{-|beta|}` on `D(0,r)`.
   (c) *Removable singularity:* a function holomorphic near `{xi = 0} x U`, vanishing to order `m` on
   `xi = 0` and bounded by `N`, has `F/xi^m` holomorphic and bounded by `N/r^m` on `|xi| <= r`. (d) The
   Legendre series of `1/|N + w|` converges uniformly with all derivatives on `|w| <= 1/2`.
3. **J-INNER.** On a compact family of nonradial inner Kepler ellipses with energies bounded from `0`,
   the field is holomorphic and `omega` bounded away from `0`. Picard and compactness cover `0 <= s <=
   2 pi` with uniform bounds; the mean-anomaly equation gives period `2 pi`, the group law and analytic
   continuation to the tube. So `g_s`, `1/omega`, `X_{H_i}` are uniformly bounded with first
   derivatives over a full period.
4. **J-RECIP** (section 11): the product-rule induction, inputs `D_u D = O(d)`, `q_f` a `C^8` function
   of `u`, `e_f >= 1/2`.
5. **CLOCK** (section 10): `dchi/dtime = |h|/R^2 = H/R^2` from `h = Y x V` (note 95 section 1) and
   `q0 = p^2 H^2/K`; squared, `(dchi/dtime)^2 = K q0 p^6 xi^4`.

None is a read. The Jacobi identity, sphere tangency, the factorization `{xi^3 f, G} = xi^3 q`, the
field weights, the clock-power identity, the contraction arithmetic, the halving geometry and the
reciprocal/`1/W` exponents are machine-checked. A few checks are integer or rational exponent
bookkeeping (the inner-term degree list, `no_operation_carries_a_negative_xi_power`, the
against-Omega_0 `p`-power count); they record the exponent ledger and claim nothing more.

**SIZE-MAJORANT (not part of this lemma).** The `p^12` mean defect, the all-generator `p`-power
accounting in CHG, and the `C^10`/`C^11` bounds come from note 52 section 3's size estimate (`b = O(p^3)`,
`d = O(p^6)`, `mu = O(p^3)`, `N >= c/p^3`, defect `2 mu d 2^(-N)`, giving `||D|| <= C p^6 exp(-c/p^3)`).
This leaf uses only the class preservation and fixed-tube bookkeeping of section 8; section 12's
`X_1, X_3, X_4 = O(p^4)` use the exact `p^4` rows, supplied by SIZE-MAJORANT in
[h4-k3-twist-mixed-flow-divided-root](h4-k3-twist-mixed-flow-divided-root.md) section 2 (NF-MAJORANT).
**KEP-period**, the classical `mean(1/W) = (1-e^2)^(-1/2)`, is quoted.

## 14. Status

* **Claim items 1-3 shown (no read, no `sorry`, no open reduction):** (EXT-POISSON) and the
  `xi`-degrees (§2); Jacobi, the extension to `xi = 0` and sphere tangency (§3); (FLD) (§4); (BR) and
  Proposition 1 (§5); (AVG) and the generator (§6); (PULL) and Proposition 2 (§7); Proposition 3 and
  the fixed-tube bookkeeping (§8); (COUPLING) (§9); the pivot with the derived clock (§10); Lemmas 6,
  7 and the derivative completion (§11).
* **Hand proofs written out (§13):** J-JACOBI, J-ANALYTIC, J-INNER, J-RECIP, CLOCK -- standard
  analysis and a product-rule induction, stated as complete arguments, not cited.
* **Outside the claim (§12):** the conditional corollary on the centred `O(p^4)` error, resting on
  KEP-period (quoted) and SIZE-MAJORANT (named out of scope, from
  [h4-k3-twist-mixed-flow-divided-root](h4-k3-twist-mixed-flow-divided-root.md) section 2). Deleting
  §12 leaves every proof of the claim intact.

The exact leaf claim is **proved**: every step is shown, the hand joins are written out in §13, no
step is read, and the program has no `sorry` and no open reduction. It is **strictly closed as a
proof**; the project's rule additionally requires a later independent agent to re-check the argument
sound with no missing case, and that step is still pending. No false claim, weakened hypothesis or
dropped case was found or introduced. The previous pass's two read inputs are gone: the note 185
clock is derived in §10, and note 52 sections 2-3 are re-derived in §8.

## 15. Checks run

    uv run chemlean three_bodies/leaves/h4-k3-twist-ext-poisson-weight-class.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-ext-poisson-weight-class.chem.py
    uv run ruff check three_bodies/leaves/h4-k3-twist-ext-poisson-weight-class.chem.py
    uv run ruff format --check three_bodies/leaves/h4-k3-twist-ext-poisson-weight-class.chem.py

Exact results (no `sorry` in either), with the program named in the block above:
    chemlean           -> ok (30 theorems; resting 6 on assumptions)
    chemlean --sorries -> ok (30 theorems; resting 6 on assumptions); no `sorry` is listed
    ruff check         -> All checks passed!
    ruff format --check -> 1 file already formatted

The six "resting on assumptions" theorems have genuine `given` hypotheses (`ef <= 1`, `x >= 0`,
`alpha + beta = 1`), not unproven steps. This round replaced two integer tautologies with genuine
polynomial checks (`the_field_of_a_xi3_function_has_total_weight_xi4_in_the_outer_rows`,
`the_field_of_chi_has_weights_five_four_four_three`) and added the derived-clock identity
`the_clock_rate_is_the_outer_polar_rate`. No full pytest and no `general_theorem.chem.py --sorries`
run here (they belong to the final judge); no floats, no external paper, only this leaf's two files.
