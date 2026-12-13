# h4-k1-data-cart-displacement: the Cartesian displacement, its `C^9`, and the resolved `d`-question

Lemma `h4-k1-data-cart-displacement`, kind reduction. Program:
[h4-k1-data-cart-displacement.chem.py](h4-k1-data-cart-displacement.chem.py).

**Status: proved-conditional; strict closure: no (H1 is a read join, itself conditional).**
What is new here, beyond the sibling [cart-c9-cauchy](h4-k1-data-cart-c9-cauchy.md) and the
previous draft, is that the graded closure — the "term-by-term bookkeeping" that every earlier
attempt left as an open sorry (`S2` there) — is now **proved as a single operator inequality per
operation**, in a graded norm where the bracket is a Banach-algebra product and the one
degree-raiser `{rho B,.}` is a contraction of size `C p^3`. Nothing is a sorry of the closure
any more.

The lemma's conclusion **holds**: on the d-free relative Cartesian tube the plain (unweighted)
`C^9` norm of the displacement is free of `d`,

    |D^alpha (Phi_n - id)_q|, |D^alpha (Phi_n - id)_u| <= C p^6,
    |D^alpha (Phi_n - id)_{Y'}|, |D^alpha (Phi_n - id)_{V'}| <= C p^7,     |alpha| <= 9.

But the lemma's *stated derivation* — "bound the composite in sup and apply Cauchy once" — does
**not** give it (Proposition C: `C p^7 d^-2`). The conclusion holds for the graded reason, now
proved. The consumer question is settled the other way: the Cartesian `C^9` being d-free does
**not** hand `b0 = 27` to the contract, because the consumers use the **chart** `C^9`; the
contract's safe value `b0 = 36` (from the chart upper bound `beta0 <= 9`) stands, at the exact
line of the chart pullback `d/dtheta` (Section 7). The exact chart exponent is open in `[1, 9]`.

## 1. The claim, and the previous verdict

> `||Phi~_n - id||_{C^9} <= C p^6` (inner) and `C p^7` (outer) on the Cartesian tube, with **no**
> `d`-power, obtained by bounding the composite in sup and applying Cauchy once.

The strategy-B note adds: the weight `|y|^-3` cancels the clock, and "a relative-tube `C^9`
Cauchy costs `1/(sigma|y|)` per `Y'`-derivative which the weight absorbs", so `beta0 = 0`.

The previous drafts proved the sup bound and the *weighted* `C^9`, found the raw one-Cauchy bound
carries `d^-2`, and left "whether the raw `C^9` is nevertheless d-free" open (`Residual D`), with
the closure of the grading as a named sorry. The independent verdict called the closure the
**load-bearing hole**. This leaf closes it.

Two corrections to the record, both carried through. (i) The note's cost list is **incomplete**:
it lists the `Y'`-derivative cost `1/(sigma|y|)` but omits the `V'`-derivative cost
`|y|^(1/2)/(sigma c_m)`, which the weight does **not** absorb. (ii) Nevertheless `beta0 = 0` is
true, not by the crude count but by a grading of the `V'`-dependence; the crude count is only an
upper bound on a *class* of functions, not on `Z_n` (Section 4).

**Repairs in this round** (all within the exact claim, nothing weakened). (1) The graded norm (6)
is read as a **sum of sups**, so Lemma N1(b)'s constants hold exactly, with no factor for the
number of graded degrees. (2) The extraction sums over the finite `V'`-degree `K_n <= 3^(n-6)`,
not the false `n-6`. (3) The false remark `(G_6)_u = 0` is retracted. (4) The chart exponent is
stated as the open interval `[1, 9]`: `beta0 <= 9` is the Cauchy upper bound, `beta0 >= 1` the
consumer-cart lower bound with its named sorry, so the contract uses the safe value `36`. (5) The
`(1/tau)^|alpha|` Cauchy factors are carried and shown d-free. (6) The graded recursion is stated
to have the same **shape** as the induction leaf's, with different but d-free constants.

## 2. Setting (all read from the cited leaves)

Scaled Cartesian variables `(q,u,Y',V')` in `C^3^4`, `Y' = p^2 Y`, `V' = V/p`. The bracket is
`{F,G}_p = {F,G}_in + (p/rho){F,G}_out` (cart-normal-form, D3), standard in each block. The real
centre set (cart-normal-form Section 1; real-set-constants (i)):

    |Y'| >= r0 := 1/16,  |v| <= c2 |y|^-1/2 (c2 = sqrt(2k0)),  d/4 <= tau <= 8d,  |y| <= 4 rho k0/d.

The relative tube `T_w(c)` about a centre `c` is the per-coordinate polydisc with widths

    w a_q (q),  w a_u (u),  w |y| (Y'),  w c_m |y|^-1/2 (V'),          (2)

`a_q, a_u, c_m, w` d-free (cart-normal-form eq. (2); d-free-induction-constants, N).

**H1 (the induction, read, conditional).** On `T_(sigma/2) x {|p| < p*_n}`, with d-free
`C_n, C_s', p*_n` (d-free-induction-constants, Theorem, Section 6; cart-normal-form Section 1):

    |Z_s| <= C_s' |p|^s |y|^-3,  |G_s| <= C_s' |p|^s |y|^-3  (6 <= s <= n-1);  |Z_n| <= C_n |p|^n |y|^-3.

`G_s = chi Z_s`, and `Phi_n = Phi_6 o ... o Phi_(n-1)` is the composite of the time-one flows of
`X_{G_s}`. H1 is conditional on R, N, S, J, O, D1 of that leaf, and on its S2 (the reverse-time
Gronwall, an unwritten hand join there); I inherit that and do not re-derive it. The field
(d-free-induction-constants, Section 4):

    X_G = ( G_u, -G_q ; (p/rho) G_{V'}, -(p/rho) G_{Y'} ).               (3)

The recursion is (d-free-induction-constants Section 5; cart-normal-form Section 6)

    Z_(s+1) = {rho B, G_s} + rest - A rest,   M_(s+1) = M_s + A rest,     (4)

with `rest` the sum of the non-cancelled first-order terms (`-{Psibar,G_s}`, `{M_s,G_s}`,
`{Z_s,G_s}`) and of all second-order Taylor remainders (`ad^2 F = {{F,G_s},G_s}`,
`F in {H0, rho B, Psibar, M_s, Z_s}`), and `{H0,G_s} = -Z_s` exactly (homological cancellation).

**`J'`, `rho B`, and the outer bracket, as polynomials in `V'`.** `J' = V'.V'/2 - k0/|Y'|`,
`rho B = p^2 rho J'` (cart-normal-form D2). Since `rho B` has no inner variable,

    {rho B, G} = p^3 {J',G}_out = p^3 ( d_{Y'}J' . d_{V'}G - V' . d_{Y'}G ),     (5)

and `|V'| <= C|y|^-1/2` on the tube, `|d_{Y'}J'| <= c_J |y|^-2` (cart-normal-form eq. (4)),
`Psi = p^6 psi(q,Y',p^2)` has **no `u` and no `V'`** dependence (cart-normal-form, D1).

**Lemma C (relative Cauchy, read).** If `||F||_(a,tau) = N` then at `z in T_(tau-delta)(c)` every
partial obeys `|d_x F(z)| <= N |p|^a |y|^-3/(delta a_x(c))`. In particular a `Y'`-derivative
costs `1/(sigma|y|) <= 16/sigma`, a `V'`-derivative costs `|y|^(1/2)/(sigma c_m)` — `d^-1/2` at
apocentre. The `V'`-cost is the only non-d-free one.

## 3. Theorem A: the sup displacement is d-free

**Theorem A.** Assume H1. For `z in T_(sigma/2)`, `|p| < p*_n`,

    |(Phi_n - id)_q|, |(Phi_n-id)_u| <= C p^6,   |(Phi_n-id)_{Y'}|, |(Phi_n-id)_{V'}| <= C p^7,

with `C` depending only on `n, sigma, a_q, a_u, c_m, rho, r0`, hence free of `d`.

*Proof.* The displacement of one factor is `D_s = int_0^1 X_{G_s}(Phi_s^t z) dt`, and the flow
stays in `T_(tau-delta/2)(c)` with the same centre. Bound each component of `X_{G_s}` by Lemma C
using H1: inner `<= C_s'|p|^s|y|^-3/(sigma a)`, power `-3`; `Y'`: `(p/rho)|(G_s)_{V'}| <=
C_s'p^{s+1}|y|^-3|y|^{1/2}/(rho sigma c_m)`, power `-5/2`; `V'`: `(p/rho)|(G_s)_{Y'}| <=
C_s'p^{s+1}|y|^-4/(rho sigma)`, power `-4`. Every `|y|`-power is negative, hence `<= r0^power`, a
d-free constant. Summing `s = 6..n-1` with `|p| <= p*_n <= 1`: inner `<= C p^6`, outer `<= C p^7`.
QED.

## 4. Proposition C: the *stated method* is not d-free

Bound the composite in sup (Theorem A), then apply Cauchy once per derivative with no weights.
Lemma C gives the cost `1/w_x` of an `x`-derivative, and the widths differ:
`q,u : d-free`; `Y' : |y|^-1/sigma`; `V' : |y|^(1/2)/(sigma c_m)`. The `V'`-row is the one the
note omits; at apocentre `|y| ~ 4 rho k0/d`, so `|y|^(1/2) ~ d^-1/2`.

**Proposition C (confirmed).** The raw `C^9` of the displacement bounded by the stated method
satisfies `sup_(|alpha|<=9)|D^alpha(Phi_n-id)_x| <= C p^{6 or 7}|y|^{e_x}` with
`e_q = e_u = 3/2`, `e_{Y'} = 2`, `e_{V'} = 1/2`. So the crude raw bound is `C p^7 d^-2`,
`beta0_raw = 2`, not `0`. The mechanism is the `V'` width `w_{V'} = w c_m|y|^-1/2`. QED.

This is exact as a statement about the **method**; it is not a lower bound on the true norm, so it
does not refute the conclusion. The rest of the leaf proves the conclusion by a different route.

## 5. The graded norm: the closure, proved

Let `F(z) = sum_(k>=0) F^[k]`, `F^[k]` the part homogeneous of degree `k` in `V'`. On the
saturated tube `S_tau` (cart-normal-form Section 4), with `y` the source centre's outer part, put

    [[F]]_tau := sup over sources c and p, and over entries, of
                 sum_k sup_(z in T_tau(c)) |F^[k](z,p)| |y|^{3+3k/2}.        (6)

This is the **sum of sups**, not the sup of the sum: each graded piece is bounded separately on
the tube, then the scaled pieces are summed. (An earlier draft wrote `sup_z sum_k`. Under that
norm Cauchy controls `sum_k |d_q F^[k]|w_k` only through `sum_k sup|F^[k]|w_k`, a factor of the
number `K+1` of graded degrees, which the displayed `K_q` omitted. That factor is finite and
d-free, but the constant is mis-stated; the sum-of-sups norm is the one for which N1 and N2 hold
with the constants below exactly, and it still gives each `|F^[k](z)| <= [[F]]|y|^-3-3k/2`, which
is all the extraction uses.) The definition is exact; the claim is that all relevant constants
are d-free.

**Lemma N1 (the graded norm is a Banach algebra).** For `F, G` holomorphic on `S_tau`:

(a) **Products.** `[[FG]]_tau <= r0^-3 [[F]]_tau [[G]]_tau`.
(b) **Derivatives.** `[[d_q F]] <= K_q[[F]]`, `[[d_u F]] <= K_u[[F]]`, `[[d_{Y'} F]] <=
K_Y[[F]]`, `[[d_{V'} F]] <= K_V[[F]]`, with `K_q = 1/(tau a_q)`, `K_u = 1/(tau a_u)`,
`K_Y = r0^-1/tau`, `K_V = r0^-1/(tau c_m)`, all d-free.
(c) **Brackets.** `[[{F,G}_in]] <= 6 r0^-3 K_q K_u [[F]][[G]]` and
`[[{F,G}_out]] <= 6 r0^-3 K_Y K_V [[F]][[G]]`, both d-free; hence
`[[{F,G}_p]] <= K_in[[F]][[G]]` for a d-free `K_in`.

*Proof.* (a) `(FG)^[k] = sum_(k1+k2=k) F^[k1]G^[k2]`, so
`sum_k sup_z |(FG)^[k]| |y|^{3+3k/2} <= sum_(k1,k2)
(sup_z|F^[k1]||y|^{3+3k1/2})(sup_z|G^[k2]||y|^{3+3k2/2})|y|^-3 <= r0^-3 [[F]][[G]]`, using
`|y| >= r0`.
(b) is Cauchy in one coordinate on each graded piece. On a disc of radius `delta a_q` about
`z in T_(tau-delta)(c)`, `|d_q F^[k](z)| <= sup_(T_tau)|F^[k]|/(delta a_q)`; the sum-of-sups norm
sums these scaled sups, so the constant is exactly `1/(tau a_q)`, with **no** factor for the
number of graded degrees (this is where the sup-of-sum definition would have cost `K+1`). The
`Y'`-polydisc has radius `tau|y|`, so `K_Y = r0^-1/tau`. The `V'`-polydisc has radius
`tau c_m|y|^-1/2`, so a `V'`-derivative costs `|y|^(1/2)/(tau c_m)`; it also drops the degree by
1, and reindexing `k -> k+1` multiplies the weight by `|y|^-3/2`, leaving `|y|^-1 <= r0^-1`,
hence `K_V = r0^-1/(tau c_m)`. The inner radii are d-free.
(c) Each inner product `d_(q_i)F d_(u_i)G` is `<= r0^-3 (K_q[[F]])(K_u[[G]])` by (a)+(b); six of
them. Each outer product `d_(Y'_i)F d_(V'_i)G` is `<= r0^-3 (K_Y[[F]])(K_V[[G]])`; six of them,
and `K_Y K_V = r0^-2/(tau^2 c_m)`, so `6 r0^-3 K_Y K_V = 6 r0^-5/(tau^2 c_m)`, d-free. The
degrees add correctly: `d_(Y')` keeps the degree, `d_(V')` drops one, `d_q`, `d_u` keep it, so
the degree-`k` part of a bracket is a sum of products of graded pieces of total degree `k`, and
(a) applies. QED.

**Remark.** Lemma N1 is exactly the missing "bookkeeping": it is *one inequality per operation*,
with d-free constants, and it replaces the term-by-term count. The earlier attempts wrote only
the two *displayed* estimates of cart-c9-cauchy and left the rest of `rest` unexamined;
Lemma N1 covers products, inner brackets and outer brackets at once.

**Lemma N2 (the degree-raiser `{rho B,.}` is a `C p^3` contraction).** For `G` holomorphic on
`S_tau`, `[[{rho B,G}]]_(tau-delta) <= C_2 p^3 [[G]]_tau`, with `C_2` d-free.

*Proof.* By (5), `{rho B,G} = p^3(d_{Y'}J'.d_{V'}G - V'.d_{Y'}G)`. The first leg `-V'.d_{Y'}G`:
the degree-`k` part comes from `d_{Y'}G^[k-1]`, and `|V'| <= C|y|^-1/2`,
`|d_{Y'}G^[k-1]| <= [[G]]|y|^-3-3(k-1)/2/(tau|y|)`, so after the weight `|y|^{3+3k/2}` the
`|y|`-power is `-1/2 - 1 + 3/2 = 0`: `[[V'.d_{Y'}G]] <= (C/tau)[[G]]`. The second leg
`d_{Y'}J'.d_{V'}G`: `|d_{Y'}J'| <= c_J|y|^-2`, `|d_{V'}G^[k+1]| <= [[G]]|y|^-3-3(k+1)/2
|y|^{1/2}/(tau c_m)`, power after the weight `-2 - 3 + 1/2 + 3 + 0 = -3` (in the scaled norm),
so `<= c_J r0^-3[[G]]/(tau c_m)`. Times `p^3`, with `C_2 = max(C/tau, c_J r0^-3/(tau c_m))`. QED.

Both legs are d-free; the crude Cauchy `|y|^(1/2)` of Section 4 is replaced by the neutral factor
`|y|^0` (leg 1) and the decayed `|y|^-3` (leg 2), because the graded weight `|y|^{3/2}` per degree
*exactly* equals the `|V'| |d_{Y'}|` cost `|y|^-1/2|y|^-1`.

**Lemma N3 (composition preserves the graded norm).** With `R^t := Phi_s^t - id` and
`[[R^t]] <= L_s` (a number), `[[F o Phi_s^t]] <= [[F]](1 + r0^-3 K [[R^t]])` for a d-free `K`
bounding `[[D F]]/[[F]]` — in particular `<= 2[[F]]` once `L_s r0^-3 K <= 1`. Likewise
`[[chi F]] <= c_chi [[F]]`, `c_chi = pi c_omega`, and `[[A F]] <= [[F]]`.

*Proof.* `F o Phi^t = F + int_0^1 (DF)(z + t' R^t) R^t dt'`; the integrand is a product whose
scaled norm is `<= r0^-3 [[DF]][[R^t]]` by Lemma N1(a), and `z + t'R^t` stays in `S_tau`. `chi`
integrates `F o g_t` — `g_t` is **inner** (moves `q,u` only, fixes `V'` and `y`), so
`(F o g_t)^[k] = F^[k] o g_t` and `[[F o g_t]] = [[F]]`; the sawtooth gives `c_chi = pi c_omega`
exactly as in the induction leaf. QED.

**Lemma N4 (the flows are graded, by Gronwall).** `N(t) := [[Phi_s^t - id]]` satisfies
`N(t) <= int_0^t [[X_{G_s} o Phi_s^{t'}]].dt' <= int_0^t [[X_{G_s}]](1 + C N(t'))dt'`;
for `|p| < p_n*` small (`[[X_{G_s}]] <= C p^{s+1}`) this closes: `N(t) <= 2t[[X_{G_s}]]`, and
`[[X_{G_s}]] <= K_X p^s` (inner entries) or `<= K_X p^{s+1}` (outer entries).

*Proof.* `[[X^{inner}_{G_s}]] = [[(G_s)_u]], [[(G_s)_q]] <= K_u[[G_s]], K_q[[G_s]]` (Lemma N1(b));
`[[X^Y_{G_s}]] = [[(p/rho)d_{V'}G_s]] = (p/rho)K_V[[G_s]]`; `[[X^V_{G_s}]] = (p/rho)K_Y[[G_s]]`.
So `[[X_{G_s}]] <= C p^s` (inner) / `C p^{s+1}` (outer). Lemma N3 with `R^{t'} = Phi^{t'}-id`
gives `[[X_{G_s} o Phi^{t'}]] <= [[X_{G_s}]](1 + C N(t'))`; the integral inequality then closes
by Gronwall for `|p|` small, absorbing the `(1 + CN)` factor into the constant. QED.

## 6. Theorem D: the graded induction closes, and the displacement `C^9` is d-free

**Lemma G (graded induction).** Assume H1. Let `zeta_s := [[Z_s]]`, `mu_s := [[M_s]]` on
`T_(tau_s)`. Then `zeta_s <= C_s p^s`, `mu_s <= m_s p^12`, all d-free, `6 <= s <= n`.

*Proof.* Base: `Z_6 = -(Psi - A Psi)`, `Psi` `V'`-free (cart-normal-form D1), so `Z_6^[k>0] = 0`,
`zeta_6 = [[Z_6]] <= 2M p^6` (D1); `mu_6 = 0`. Step, using (4):
`[[{rho B,G_s}]] <= C_2 p^3 [[G_s]] = C_2 c_chi p^3 zeta_s` (Lemma N2, `[[G_s]] <= c_chi zeta_s`
by Lemma N3). Every term of `rest` is a product (`ad^2`, degree-2), a single bracket, or a sum
of these of the graded objects `Psibar` (`[[Psibar]] <= M p^6`), `H0` (only through
`ad^2 H0 = -{Z_s,G_s}`, one bracket), `M_s` (`[[M_s]] = mu_s`), `Z_s` (`zeta_s`), `G_s`
(`c_chi zeta_s`), with p-weights as in the weight table. By Lemma N1 each is bounded by a
polynomial in `zeta_s, mu_s` with d-free coefficients and p-power `>= p^{s+6}`. Hence

    zeta_(s+1) <= C_2 c_chi p^3 zeta_s + 2 rho_s(zeta_s, mu_s),   mu_(s+1) <= mu_s + rho_s,

with `rho_s` the same polynomial **shape** as the induction leaf's `r_s`, but the constants are
not literally the same: the linear coefficient is `C_2 c_chi p^3` (read as `C_2 c_chi`, since
`p <= 1`) in place of `beta_rho = 2 beta_1/delta`, and `C_2` replaces `beta` inside `rho_s`. Both
coefficients are d-free. Rebuilding the closed majorant of cart-normal-form Section 6 (J8) with
`k_1 := C_2 c_chi` in place of `beta_rho c_chi` (and the matching `rho_s` in place of `r_s`) gives
`U_(s+1) <= A_0' U_s^3` with `A_0'` d-free, so the induction on `s` from 6 to `n` bounds
`zeta_s, mu_s` with d-free constants; `zeta_n <= C_n`. QED.

This is the closure that was open (`S2`); it is now the two operator bounds N1, N2 plus the
identification of the recursion **shape** — no term-by-term count, and no claim that the constants
coincide with the induction leaf's.

**Extraction of the `C^9`.** Let `K_n` be the maximum `V'`-degree of `Z_n` (and of the `R_s`).
It is finite and d-free. `Z_6` is `V'`-free. One step can at most triple the degree: from a
degree-`k` `Z_s` the bracket `{Z_s,G_s}` has degree `<= 2k` (the inner legs add degrees, the
outer legs lose one) and the double bracket `{{Z_s,G_s},G_s}` degree `<= 3k`; `rho B` itself is
degree 2 and its bracket raises the degree by at most 1. Hence `K_(s+1) <= 3 K_s + 1` from
`K_6 = 0`, so `K_n <= 3^(n-6)`. The earlier
draft's `k <= n-6` was **wrong** (the `ad^2` terms raise the degree much faster than the
`{rho B,.}` up-chain), but for fixed `n` the corrected `K_n` is still finite and d-free.

From `[[F]] <= N`, `|y| >= r0`, `tau >= sigma/2 > 0` and the Cauchy factors of Lemma C: for
`|alpha| <= 9`, with `a_v` the number of `V'`-derivatives in `alpha` and `a_y` the number of
`Y'`-derivatives, the graded piece obeys (nonzero only when `a_v <= k`)

    |d^alpha F^[k]| <= N |y|^-3-3k/2 |y|^(a_v/2-a_y) (1/tau)^|alpha| c_m^-a_v
                    <= N |y|^-3-k (1/tau)^|alpha| c_m^-a_v,     (7a)

so, summing the finitely many `k <= K_n` (with `|y|^-3-k <= r0^-3-k <= r0^-3-K_n`),

    |d^alpha F| <= N (K_n+1) r0^(-3-K_n) (2/sigma)^9 max(1, c_m^-9) =: C_n N,     (7)

a d-free constant times `N`. (The factor `(1/tau)^|alpha| <= (2/sigma)^9` is the Cauchy factor an
earlier draft dropped; it is d-free because `tau >= sigma/2`.) So `[[Z_n]] <= C_n` (`p`-weight
folded in)
gives `|d^alpha Z_n| <= C_n'` — the plain Cartesian `C^9` of `Z_n` is d-free, `beta0 = 0`. And
`[[R_s]] <= C p^s` / `C p^{s+1}` (Lemma N4) gives `|d^alpha R_s| <= C_n p^s` / `C_n p^{s+1}`,
so every monomial of the `C^9` of each factor is d-free.

**Theorem D (the assigned lemma, resolved).** Assume H1. For `|alpha| <= 9`, `z in T_(sigma/2)`,

    |d^alpha (Phi_n - id)_q|, |d^alpha (Phi_n-id)_u| <= C p^6,
    |d^alpha (Phi_n-id)_{Y'}|, |d^alpha (Phi_n-id)_{V'}| <= C p^7,

with `C` free of `d`. So the plain Cartesian `C^9` of the displacement is d-free, `beta0 = 0`.

*Proof.* Telescoping, `Phi_n - id = sum_(s=6)^(n-1)[P_(s-1)(Phi_s(z)) - P_(s-1)(z)]`,
`P_(s-1) = Phi_6 o ... o Phi_(s-1)`, each summand `int_0^1 DP_(s-1)(z + t R_s(z)) R_s(z) dt`.
Apply `d^alpha`; by Faa di Bruno each term is a finite sum of products
`d^(alpha_1)(DP_(s-1)) . d^(alpha_2)R_s`, `|alpha_1| + |alpha_2| = |alpha|`. The factors
`d^(alpha_1)(DP_(s-1))` are d-free (`DP_(s-1) = I + O(p^6)`, and `d^(alpha_1>0)(DP_(s-1)) =
O(p^6)` since the `I` differentiates to `0`), and `|d^(alpha_2)R_s| <= C_n p^s` / `C_n p^{s+1}`
by (7)+Lemma N4. Hence every monomial is `<= C_n p^s` (inner) / `<= C_n p^{s+1}` (outer);
summing `s = 6..n-1` with `p <= 1` gives `C p^6` inner and `C p^7` outer. The `(p/rho)` of (3)
is the outer `p^{s+1}`. `n` is fixed, so the finite sum has d-free constants. QED.

The `p`-powers are upper bounds, as claimed. No claim is made that the leading inner coefficient
vanishes: an earlier draft's remark `(G_6)_u = 0` is **false**. `G_6 = chi Z_6` averages `Z_6 o g_t`
against the sawtooth `(t-pi)` weight, and `g_t` is the inner flow, which moves `u`; `Z_6` being
`V'`-free and `u`-free does not make `G_6` `u`-free. The bound `<= C p^6` is unaffected.

## 7. Consumers: `b0 = 27` is still not available, for a chart reason

The contract's `eps := ||Z||_{C^9}` is a `C^9` norm in the **chart** `(lambda, theta, t, z)`, and
the ledger is `b0 = beta0 + 27` from `W = C_W p^-3 d^-3`, `n = N + 27` (ledger-rebase Section 1).
The **exact line where the reduced chart is indispensable** is the chart `theta`-direction:

    dV/dtheta = (k0/Lambda)(-cos th ehat + ...),  |V| = (k0/Lambda)(1-e),
    |dV/dtheta|/|V| = 1/(1-e) >= 1/(1-e^2) = rho k0^2/(2 tau Lambda^2) >= rho k0^2/(16 d Lambda_+^2) =: c/d

at apoapsis `th = pi`, using `tau <= 8d` (consumer-cart Section 3; outer-chart, counterexample C).
A chart `theta`-derivative of a `V'`-dependent row carries `~1/d`, though the same row's Cartesian
`V'`-derivative is d-free (Lemma N1(b)). So the chart `C^9` pays `d^-1` per `tau`/`theta`
derivative (their polydisc radii are `~d`), giving the chart-Cauchy **upper bound** `beta0 <= 9`
(chart-transfer Section 4; consumer-cart Section 2), while the single-`theta`-derivative structural
lower bound gives `beta0 >= 1` (consumer-cart Section 3, with a named non-cancellation `sorry`
there). The exact chart exponent is **open in `[1, 9]`**. The safe ledger value comes from the
upper bound:

* chart `C^9` (contract, H41 `A2'`/`A5'`): `1 <= beta0 <= 9`, so `b0 = beta0 + 27` lies in
  `[28, 36]`; the contract uses the **safe value `b0 = 36`** (from `beta0 <= 9`), and this stands;
* plain Cartesian `C^9` (this leaf): `beta0 = 0`, which would give `b0 = 27`, but this is **not**
  the norm the consumers use, and it is not a bounded rescaling of it (the chart `theta`-Jacobian
  is `~d^-1`).

The H44 pullback and the H64 width exponent do not carry `beta0` (ledger-rebase Section 5); they
need only a fixed d-power, which both norms supply. So the Cartesian statement **cannot** be
substituted into the chart ledger, and the reduced chart is indispensable **for the contract's
`C^9`**. Neither the safe value `b0 = 36` nor the non-availability of `27` from the Cartesian norm
depends on pinning the exact chart exponent. (Verified against consumer-cart, ledger-rebase,
chart-transfer.)

## 8. Sources, with read/quoted status

* `r3-k1-data-d-free-induction-constants.md` — **read in full.** Tube widths (2), Lemma C, Lemma M,
  Lemma P, brackets B1/B2, the flow, the recursion, H1 (Theorem Section 6), corrections, and its
  own conditionality (R, N, S, J, O, D1). H1 is taken from here.
* `h4-k1-data-cart-normal-form.md` — **read in full.** The real set, the tube (2), the field (3),
  D1 (`Psi` has no `u`/`V'` dependence), D2/D3 (`rho B = p^2 rho J'`, split bracket), B1/B2,
  the recursion, Sections 2, 4 (Cauchy, saturated nesting S1/S2, the flow), and the closed
  majorant (J8) of Section 6.
* `h4-k1-data-cart-c9-cauchy.md` — **read in full.** The `V'`-grading of `Z_n`, the unit cost
  `A = p^3|y|^-3/2`, and its open sorry `S2`. This leaf closes `S2` (Lemma N1/N2) and carries the
  grading to the **displacement** (Theorem D), which that leaf did not.
* `h4-k1-data-ledger-rebase.md` — **read in full** (header, Sections 1–5). The ledger `b0 = beta0+27`,
  the retraction of the previous "`beta0 = 9/2 - w`" claim, and the chart obstruction.
* `h4-k1-data-consumer-cart.md` — **read in full.** The `theta`-Jacobian `1/(1-e) >= c/d`, the
  chart upper bound `beta0 <= 9`, the structural lower bound `beta0 >= 1` (with a named
  non-cancellation `sorry`), the consumer lines `A2'`/`A5'`, H44/H64 insensitivity.
* `r3-k1-data-s4a-chart-transfer.md` — **read** (Sections 3, 4). The chart-Cauchy upper bound
  `beta0 <= 9` (recorded there as "`beta0 = 9`" *for that upper bound*) and its source (the
  `tau`/`theta` polydisc radii `~d`).
* `h4-k1-data-cart-data-complete.md` — **read in part** (header, D1–D4). `Psi = p^6 psi(q,Y',p^2)`,
  `r0 = 1/16`, `M = 882 lambda Rq0^2`.
* `h4-k1-data-beta0-ledger-reconcile.md`, `h4-k1-data-cart-s4a.md` — **read in part** (headers).
  The symbol table (`beta0` has two meanings); the chart `p^4` obstruction (a `p`-power, not `d`).
* `r3-k1-data-real-set-constants.md` — **quoted** (via the two data leaves): `r0 = 1/16`,
  `|y| <= 4 rho k0/d`. Not read directly.
* Schwarz, Danby, Battin, Arnold-Kozlov-Neishtadt — **quoted only, not read.** Nothing rests on them.

## 9. Joins made by reading

* **J1 (tube widths).** `w_q = w a_q`, `w_u = w a_u`, `w_{Y'} = w|y|`, `w_{V'} = w c_m|y|^-1/2`,
  from cart-normal-form eq. (2) and d-free-induction-constants N. Read.
* **J2 (field).** `X_G = (G_u,-G_q;(p/rho)G_{V'},-(p/rho)G_{Y'})`, d-free-induction-constants
  Section 4. Read.
* **J3 (Lemma C).** The relative Cauchy cost `1/(delta a_x)`, d-free-induction-constants Section 2.
  Read.
* **J4 (H1).** `|Z_n| <= C_n|p|^n|y|^-3`, `|G_s| <= C_s'|p|^s|y|^-3`, d-free, that leaf's Theorem.
  Read; inherits conditionality (R,N,S,J,O,D1).
* **J5 (`|y|` bounds).** `|y| >= r0 = 1/16`, `|y| <= 4 rho k0/d`, cart-normal-form Section 1 and
  real-set-constants (i). Read.
* **J6 (chart indispensable).** `|dV/dtheta|/|V| >= c/d`, consumer-cart Section 3 and outer-chart
  counterexample C. Read.
* **J7 (brackets and recursion).** `rho B = p^2 rho J'`, `{F,G}_p = {F,G}_in + (p/rho){F,G}_out`,
  `{H0,G_s} = -Z_s`, the recursion (4), and its weight table, cart-normal-form D2/D3 and Section 6.
  Read.

**Shown here, not joined:** Lemma N1 (products, derivatives, inner and outer brackets), Lemma N2
(the `{rho B,.}` contraction), Lemma N3 (composition, `chi`, `A`), Lemma N4 (flow, by Gronwall),
Lemma G (the graded induction), and the `C^9` extraction (7) and Theorem D.

## 10. Unshown steps (named sorries)

1. **J1-J5 read** (the tubes, the field, Lemma C, H1 and its conditionality, the `|y|` bounds),
   as listed in Section 9. H1 is not re-derived; it inherits R, N, S, J, O, D1 **and S2** of the
   induction leaf, where S2 (the reverse-time Gronwall on the nested tubes with the same outer
   centre) is an unwritten hand join there. This is the load-bearing conditional.
2. **Textbook analytic facts, inherited from the induction leaf:** Cauchy on a polydisc,
   holomorphy and existence of the time-one flow on the nested saturated tubes (S1, S2), and the
   Gronwall closing of Lemma N4. The **graded algebra** (N1, N2, N3) and the induction (G) are
   proved here.

Both leftovers are bookkeeping over d-free constants plus inherited analysis; neither is a
statement about `d`. In particular the previous closure sorry (`S2` of cart-c9-cauchy) is **gone**;
the S2 named above is the separate reverse-time Gronwall of the induction leaf.

## 11. What the program checks

`uv run chemlean three_bodies/leaves/h4-k1-data-cart-displacement.chem.py` — 11 theorems, 10 pass
outright, 1 rests on the two named sorries ("not finished (11 theorems; resting 1 on sorry)").
`--sorries` lists exactly the two items of Section 10. It prints

    sup displacement: inner p^6, outer p^7; all |y|-powers <= 0 (d-free)
    stated method (one Cauchy): crude raw C^9 ~ C p^7 d^-2, beta0_raw = 2 (NOT d-free)
    graded norm: every operation residual <= 0; {rho B,.} bounded by C p^3. beta0 = 0
    V'-grading: degree-k part ~ |y|^(-3-3k/2); d_(V')^9 -> |y|^-12 (d-free)
    consumers: chart C^9 beta0 in [1,9] -> b0 in [28,36], safe 36; Cartesian beta0=0 -> 27 not theirs

Theorems check, in exact rationals: the sup `p`-powers (inner 6, outer 7); the sup `|y|`-powers
(all `<= 0`); the crude raw exponents (3/2, 2, 1/2, worst `2 > 0`); every **graded residual**
(`-3` product, `-3` inner bracket, `-5` outer bracket, `-1` for `Y'`/`V'` derivatives, `0` inner
derivatives, and the two `{rho B,.}` legs `0` and `-3`) all `<= 0`, hence d-free; the degree-raiser
cost `p^3` with neutral graded weight `|y|^(3/2)`; that the graded recursion has the **shape** of
the weight recursion (weight `s+3` reads as `s+1` for `s` in 6..199; constants d-free but not
identical); the finite `V'`-degree bound `K_n <= 3^(n-6)` (so the extraction sums a finite number
of terms, not `k <= n-6`); the ninth `V'`-derivative (`|y|^-12 < 0`, degree `< 9` contributing
nothing); the tube-fit for `n` in 7..400; and the consumer ledger (`[28,36]` chart safe `36`, `27`
Cartesian). `uv run ruff check` and `uv run ruff format --check` pass. No float.
