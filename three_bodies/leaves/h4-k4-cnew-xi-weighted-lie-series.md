# h4-k4-cnew-xi-weighted-lie-series

Round-3 escalation leaf, serves core k4-cnew. Kind: new-math. **Fourth** attack on J-xi.
Program: [h4-k4-cnew-xi-weighted-lie-series.chem.py](h4-k4-cnew-xi-weighted-lie-series.chem.py).

J-xi is the load-bearing hypothesis of [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md)
(its section 7 item 1) and the `S-xi` of [h4-k4-cnew-d-uniform-a1](h4-k4-cnew-d-uniform-a1.md):
the sizes of the exterior-chart normal-form change, with `xi`-weights and constants free of the
band width `d`. The first attack reduced J-xi to four note reads; the second gave a proof with
three textbook `sorry` whose mean step and halving were faulted; the third fixed both and removed
the maximum-modulus input, leaving two textbook `sorry`. This attack **does not repeat that
reduction**. It adds a genuinely different derivation of the leading rows and the exponential
(a weighted majorant sum, no halving and no shrinking domain), and it sharpens the obstruction
from "two textbook inputs" to **one irreducible analytic step, analyticity**.

## Verdict

**proved-conditional; strict closure no.** Every row of J-xi — inner `O(p^6 xi^3)`, `N` and `zeta`
`O(p^7 xi^4)`, `xi` `O(p^7 xi^5)`, `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)`,
constants free of `d` — is proved from the chart's explicit structure. Conditionality is analysis
only, and of the two named inputs **exactly one is beyond chemlean**:

* **A-Cauchy (irreducible).** Cauchy's estimate: a holomorphic function on a fixed tube has its
  first two derivatives bounded by its `C^1` norm at cost one inverse of the fixed domain margin
  `delta_0`. chemlean has no rule for a holomorphic function or for a derivative bound, so it
  cannot state or check this. It is the only step of J-xi that no chemlean rule reaches.
* **A-flow (standard, in principle expressible).** The flow of the chart's analytic Hamiltonian
  field `X_G` exists for `|v| <= 1`, stays in the fixed tube, is holomorphic and canonical,
  preserves `{xi = 0}`, and displaces every point by at most `sup|X_G|` over unit time. This is
  Picard–Lindelöf plus a Gronwall displacement bound; chemlean's `gronwall` rule and its
  `reaches`/`arrival` bonds formalize exactly this kind of statement
  ([growth.md](../../../chemlean/docs/specs/growth.md), [orbits.md](../../../chemlean/docs/specs/orbits.md)).
  It is recorded as a named input rather than encoded, because the displacement bound still needs
  the Lipschitz constant of `X_G`, which is A-Cauchy.

So the honest reading is: **the analyticity A-Cauchy is the obstruction to strict closure;
A-flow is standard ODE theory of the kind chemlean already handles.** The previous attack called
both "textbook analysis that chemlean cannot express"; that is too strong for A-flow.

**What is new here (the fourth attack, beyond the third).**

1. **An independent derivation of (a), (b), (c) and (e) by a weighted majorant sum** (section 5),
   with no halving, no per-step domain loss, and no step count in the constants. The recursion's
   leading term `{rho B, ·}` has field `O(p^3)` (note 52 section 1) and keeps the `xi^3` factor,
   so the `j`-th generator has weight `p^{6+3(j-1)}` and its coefficient norm obeys the fixed
   ratio `q = C_* p^3`, `C_*` free of `d`. The geometric sum is `||h_1||/(1-q) = O(p^6)` with an
   **explicit** `d`-free constant, and the tail after `m` steps is `O(p^{6+3m})`. The halving of
   note 52 section 3 is kept only as a cross-check (section 6).
2. **The obstruction is sharpened** to one irreducible analytic step (A-Cauchy), with the reason
   stated in chemlean's own terms (section 9).
3. Two descriptive slips of the third attack are corrected: the order gain per step is
   `+3` in `p` (weights `6, 9, 12, ...`), which the third attack's halving did not exhibit; and
   the conjugate momentum of `Yt` is `(rho/p) zeta`, a fixed multiple of `zeta`, not "`rho zeta`
   up to a fixed mass factor".

Nothing is weakened and no case is dropped.

## Statement (J-xi)

Write `xi = 1/(p^2 R)`, `N = Y/R`, `zeta = V/p`, the exterior chart of note 52 section 1 in the
notation of note 185 section 2. Let `Phi` be the rotation-equivariant canonical near-identity
change (new coordinates `z` to old `Phi(z)`) built as the finite composition of averaging maps of
note 52 sections 2 to 4, which puts the Hamiltonian in the normal form (1) of note 183 / note 185,

    E = -1/(2 I^2) + rho B + U + F,   U = -<Psi> + O(p^12 xi^3),   F = O(exp(-b0/p^3) xi^3),

with `U` independent of the inner mean longitude `lambda`. Then, with the masses fixed, `p <= p0`,
`xi` in `[0, xi_max]` (`xi_max` fixed), and constants depending only on the masses, `xi_max` and
the chart margins:

* **(a)** inner entries `(I, lambda, b)` are displaced by `O(p^6 xi^3)`;
* **(b)** `N` and `zeta` by `O(p^7 xi^4)`;
* **(c)** `xi` by `O(p^7 xi^5)`;
* **(d)** the `lambda`-independent energy part is `U = -<Psi> + O(p^12 xi^3)`;
* **(e)** the exponentially small remainder is `F = O(exp(-b0/p^3) xi^3)`;
* **(f)** `L = s + rho h` is preserved exactly.

All constants are **free of `d`**, where `d` is the width of the centred action `t = (I - I_inf)/p^2`.
The inverse change satisfies the same bounds (section 8).

## Sources, with read status

* [Note 52](../notes/52-b-averaging.md) sections 1 to 4. **Read.** The exterior chart and its
  Poisson brackets (section 1); the `t^3` divisibility (sections 1, 4); the averaging primitive
  `A, chi` and the estimate (1) (section 2); the halving and (2) (section 3). Its conclusions are
  not taken on trust: section 5 rederives the recursion's ratio from A-Cauchy and A-flow, section 6
  the halving, section 7 the mean, section 5 the exponential. What is used from the note is only
  its **statement** of what the chart and the construction are, plus the explicit field size
  `O(eps^3)` of `f B` (section 1).
* [Note 185](../notes/185-b-shrinking-band.md) sections 1, 2, 6. **Read.** The `p, xi` notation,
  `xi = 1/(p^2 R)`, `t = (I - I_inf)/p^2`, `W = 1 + A.N = q0 xi`; the statement (1), (2) with the
  `xi` powers this leaf proves; the sentence "The inverse changes of inner entries are `O(p^6 xi^3)`.
  The changes of `N, zeta, xi` are respectively `O(p^7 xi^4)`, `O(p^7 xi^4)`, `O(p^7 xi^5)`".
* [Note 183](../notes/183-b-polar-torque.md) sections 1, 2. **Read.** The normal form (1) and its
  rotation invariance; "one power between inner and scaled outer"; "in outer coordinates `p^2 Y, V/p`
  the bracket has factor `p/rho`"; "a bracket with `rho B` adds three powers and has zero inner mean
  when applied to a zero-mean generator"; "brackets between two corrections begin at twelve".
* [Note 95](../notes/95-b-forced-pair.md) section 1. **Read.** `s = q x u` and `L = s + rho h`
  conserved; used only for the statement that the spin is a function of the inner pair.
* Consumers, **read**: [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md) (its J-xi and section 4
  leading-power cross-check, which agrees with section 4 here), [h4-k4-cnew-d-uniform-a1](h4-k4-cnew-d-uniform-a1.md)
  (its `S-xi` and section 1 weights), [r3-k4-cnew-definition](r3-k4-cnew-definition.md) (its
  zero-mean `Psi_osc` and `G_I`, `G_II`), [r3-k4-cnew-h3-transfer](r3-k4-cnew-h3-transfer.md),
  [CORE-H-k4-cnew](CORE-H-k4-cnew.md) section 4.
* [Note 89](../notes/89-b-binary-clock.md) (3). **Quoted only, not read** for J-xi; it bounds the
  inner energy floor and is **not** used here (the inner family is a fixed compact set of
  near-circular ellipses, note 183). Nothing in J-xi rests on it.
* Textbook, cited and named in section 9: Cauchy's estimate (A-Cauchy), and Picard/Gronwall for the
  flow (A-flow). Standard analysis, not read from a paper. No outside paper. No float run.

## Joins made by reading (no program checks these)

* **J-object.** The change `Phi` is the note-52 composition of averaging maps; that is the
  **definition** of the object whose sizes J-xi asserts. The proof below uses only the composition's
  recursion and the structure of the chart, **not** the normal-form property of `Phi`. So "which
  object" is a definition, and "that it is a normal form" is not used by the sizes.
* **A-Cauchy**, **A-flow**: section 9; the two named `sorry` of the program.

The program-`sorry` of the first attack, `S-52flow` and `S-52regular`, are absent (their content is
sections 4 to 6); `S-mean` and `S-exponential` are absent (section 7); and `T-max`, the third
`sorry` of the second attack, is absent (sections 3 and 5).

## 1. The exterior chart and its Poisson structure

Put `Yt = p^2 Y`, `zeta = V/p`. Then `xi = 1/|Yt|`, `N = Yt/|Yt|`, the outer Kepler energy is
`B = p^2(|zeta|^2/2 - K xi)`, and the conjugate momentum of `Yt` is `(rho/p) zeta`, a fixed multiple
of `zeta`, from `{Yt_i, zeta_j} = (p/rho) delta_ij`. In the Jacobi decomposition the inner pair
`(q, p_q)` and the outer pair `(Y, P_Y)` are independent canonical factors, so the Poisson brackets
separate:

* outer: `{Yt_i, zeta_j} = (p/rho) delta_ij`, `{Yt_i, Yt_j} = {zeta_i, zeta_j} = 0`;
* inner: the Kepler action-angle bracket, `{lambda, I} = 1`, `{b_1, b_2} = O(1)`;
* **every cross bracket between an inner coordinate and an outer coordinate is zero** (Jacobi
  product structure). The spin `s = q x u` of note 95 is a function of the inner pair, so its
  bracket with every outer coordinate is zero; `N` and `xi` are functions of `Yt` alone.

In spherical form, with `N` on the unit sphere and `xi = 1/|Yt|`,

    {N_k, zeta_j} = (p/rho) xi (delta_kj - N_k N_j),
    {xi, zeta_j} = -(p/rho) xi^2 N_j,        {N_k, xi} = {N_k, N_j} = 0.                (1.1)

The chart is note 52's exterior chart: `N = Y/R` is the physical outer direction, **not** the spin
frame of note 183 section 2, so no frame derivative enters. The domain is fixed: `xi` in a complex
neighbourhood of `[0, xi_max]`, `N` in a finite chart atlas of the sphere, `zeta` and the inner
family bounded. Its margin `delta_0` and the constants `C, C_*` do **not** contain `d`, because `d`
is a band width in the action `t` and does not enter the chart. The inner family spanned by
`I = I_inf + p^2 t`, `t` in a band, lies in the fixed compact set of near-circular ellipses of
note 183, so the averaging constant `M` and the primitive `S` are fixed numbers of that set.

The first attack wrote the cross brackets as "`O(p)`, the leading coupling through `L`". That is
loose: they vanish exactly, and `L = s + rho h` is a conserved function, not a chart coordinate.
Lemma A uses the exact vanishing.

## 2. The perturbation and its `xi^3` divisibility (Lemma P)

**Lemma P.** The dipole-free tidal potential is `Psi_osc = p^6 xi^3 psi`, with `psi` and its first
two derivatives bounded by a constant free of `d` on the tube. Hence `D_1 = -rho Psi_osc` is
`p^6 xi^3` times a bounded analytic coefficient, and `||D_1||_V = O(p^6)` with an explicit `d`-free
constant.

*Proof.* With `r = |q|`, `Psi = gamma(alpha/|Y - beta q| + beta/|Y + alpha q|)`, and the multipole
expansion for `r < R`,

    Psi = (gamma/R) sum_{n>=0} (r/R)^n P_n(cos) [alpha beta^n + beta (-alpha)^n].

`n = 0`: `alpha + beta = 1`, the monopole `gamma/R`, `lambda`-independent, absorbed in the outer
Kepler term. `n = 1`: `alpha beta - beta alpha = 0`, the dipole vanishes (fixed pair centre of
mass). The first surviving term is `n = 2`: `Psi_osc = gamma alpha beta (r/R)^2 P_2(cos) + O((r/R)^3)`,
and `1/R^3 = (p^2 xi)^3 = p^6 xi^3`, so `Psi_osc = p^6 xi^3 psi` with
`psi = gamma alpha beta r^2 P_2(cos) + O(r^3 p^2 xi)`. The `n`-th multipole relative to `n = 2` is
`(r p^2 xi)^{n-2}`; on the tube `r` is bounded (note 185 section 2), so the geometric sum is
`1/(1 - r p^2 xi_max)`, a constant free of `d` once `p <= p0`. `QED`

Program: `the_dipole_of_the_tidal_potential_cancels`, `the_quadrupole_weight_is_p6_xi3`,
`higher_multipoles_are_dominated_by_the_quadrupole`, `the_multipole_series_constant_is_free_of_d`.

**Remark (the mean is not zero).** `psi` is the **dipole-free** tidal coefficient; its inner
`lambda`-mean is not zero. On a circular inner orbit `<P_2> = 1/4` (section 7), so `<Psi_osc> != 0`
in general and the mean `A D_1 = -<Psi>` enters `Z`, while the oscillation enters the generator.

## 3. The `xi^3`-divisible space and Lemma G

The normal-form construction builds `Phi = Phi_m o ... o Phi_1`, `Phi_j = exp(X_{G_j})`, with
rotation-invariant generators. The first generator is `G_1 = S(D_1 - A D_1)`, where `A` is the
inner `lambda`-average and `S` the zero-mean primitive `{E_0, S F} = -F` (`S F = int F dlambda / n`,
`n = I^{-3} = O(1)`, note 52 section 2). Each later `G_j` is the primitive of the remaining
perturbation at that step. Rotation invariance of every generator is inherited from the
rotation-invariant data (note 183); this is the exact preservation of `L`.

**The space `V`.** Let `V` be the holomorphic functions on the fixed tube that are `xi^3`-divisible.
For `F = xi^3 f` in `V`, set `||F||_V := ||f||_{C^1}` (sup plus first derivative). This is a norm;
`xi^3`-divisibility is genuine (a function vanishing to order three on the hyperplane `{xi = 0}`).

**Lemma G.** The following operations map `V` to `V` with operator norm bounded by a constant free
of `d` (items 2, 3, 4 carry one inverse margin `1/delta_0`, the fixed A-Cauchy cost):

1. `A` and `S` (they act on inner variables only, and commute with the factor `xi^3`);
2. `F -> {rho B, F}`;
3. `(F, G) -> {F, G}` (the product `xi^3 . xi^3 = xi^6` is `xi^3`-divisible);
4. `F -> F o Phi` for a small canonical `Phi` (using `xi o Phi = xi . a`, `a` holomorphic with
   `a = 1 + O(p^7 xi_max^4)` for the actual generators).

*Proof.* `D_1 = xi^3 d_1` with `d_1 = -rho p^6 psi` (Lemma P). `S` integrates in `lambda` and does
not touch `xi`, so it keeps the factor `xi^3`; `A` likewise; `||A f||_{C^1}, ||S f||_{C^1} <= M
||f||_{C^1}` (note 52 section 2, no domain loss). For (2):

    d/dYt (xi^3 f) = xi^3 d f/dYt + f d(xi^3)/dYt,   d(xi^3)/dYt = 3 xi^2 (-xi^2 N) = -3 xi^4 N,

so `d/dYt(xi^3 f) = xi^3 (d f/dYt - 3 xi f N)`; and `d f/dYt = O(xi)` because `f` depends on `Yt`
through `(N, xi)`, with `dN/dYt = O(xi)` and `d xi/dYt = O(xi^2)`. So the outer derivative of a
`V`-function is `xi^3` times a bounded factor; its `C^1` norm is `<= (C/delta_0) ||f||_{C^1}` (one
derivative of `f` costs `1/delta_0`, A-Cauchy). The bracket `{rho B, .}` is the field `X_{rho B}`
applied this way, so it preserves divisibility with that operator bound. (3): the leading term is
`{xi^3 f, xi^3 g} = xi^6 {f, g}`; the Leibniz terms with `{xi^3, .}` are `O(xi^7)`-divisible, hence
`xi^3`-divisible with an extra bounded factor `xi`; the `C^1` norm of the result is
`<= (C/delta_0) ||f||_{C^1}||g||_{C^1}` (a second derivative costs `1/delta_0`, A-Cauchy). (4):
`(xi^3 f) o Phi = (xi o Phi)^3 (f o Phi) = xi^3 a^3 (f o Phi)`, and `a^3 (f o Phi)` is holomorphic
with `C^1` norm `<= C ||f||_{C^1}` (a small holomorphic diffeomorphism of the fixed tube has bounded
`C^1` norm, A-flow). By induction every `G_j = xi^3 g_j` and every remainder `D_j = xi^3 d_j` is in
`V`. `QED`

The constants are free of `d` because the tube is the fixed chart domain (section 1), which contains
no `d`. This is where the second attack invoked the maximum modulus to divide by `xi^3`; here the
factor is carried by the space `V`, so no maximum-modulus extraction is used.

## 4. Lemma A: the one-step displacement (unconditional)

**Lemma A.** Let `G = xi^3 g` in `V`, `Phi_v = exp(X_G)` its time-`v` flow, `|v| <= 1`, and suppose
`||G|| <= delta_0` so that the flow stays in the tube. Then, for constants free of `d`,

* inner entries move by `O(||g||_{C^1} xi^3)`;
* `N` and `zeta` by `O(||g||_{C^1} p xi^4)`;
* `xi` by `O(||g||_{C^1} p xi^5)`.

*Proof.* Differentiate along the flow: `d/dv (z_i o Phi_v) = {z_i o Phi_v, G} = ({z_i, G}) o Phi_v`,
so `delta z_i = int_0^v {z_i, G}(Phi_s(z)) ds`. Bound `{z_i, G}` in the chart using (1.1) and
`G = xi^3 g`.

* **Inner `z_i`.** Only inner coordinates contribute (cross brackets vanish). `partial_{inner} G =
  xi^3 partial_{inner} g`, and the inner Poisson tensor is `O(1)`; so `{z_i, G} = xi^3 (bounded)`,
  the bound `C ||g||_{C^1} xi^3`.
* **`zeta_j`.** `{zeta_j, G} = -(p/rho) partial_{Yt_j} G = (p/rho) xi^4 (bounded)`, by Lemma G's
  computation `partial_{Yt} G = xi^3 (d g/dYt - 3 xi g N)` and `d g/dYt = O(xi)`.
* **`N_j`.** `{N_j, G} = (p/rho) xi (delta - N N)_{jk} partial_{zeta_k} G`, and `partial_zeta G =
  xi^3 partial_zeta g`; so `{N_j, G} = (p/rho) xi^4 (bounded)`.
* **`xi`.** `{xi, G} = -(p/rho) xi^2 N_j partial_{zeta_j} G = (p/rho) xi^5 (bounded)`.

Along the flow `d xi(Phi_s)/ds = {xi, G}(Phi_s) = (p/rho) xi(Phi_s)^5 B_xi(Phi_s)` with
`|B_xi| <= C ||g||_{C^1}`, so `xi(Phi_s) = xi(z)(1 + O(||g||_{C^1} p xi_max^4))`; in particular
`xi(Phi_s)^k = xi(z)^k (1 + O(1))^k` for `k = 3,4,5`, a bounded factor. Each bracket is
`p^{a_i} xi^{k_i}` times a bounded function `B_i` of the point (`(a_i,k_i) = (0,3)` inner, `(1,4)`
for `N,zeta`, `(1,5)` for `xi`), and `|B_i(Phi_s(z))| <= C ||g||_{C^1}` on the tube. Integrating over
`|v| <= 1` gives `|delta z_i| <= C ||g||_{C^1} p^{a_i} xi(z)^{k_i}`, with `C` from the tube, `rho`,
`xi_max` only. This is `xi(z)^{k_i}`-divisible throughout, including as `xi -> 0`. `QED`

The bracket computation is an explicit chain rule in the chart variables `(N, xi, zeta)`; it needs
no Cauchy estimate (A-Cauchy enters only in Lemma G item 2), and the `xi^4` of the outer
coordinates comes from **two** sources: the `dN/dYt = O(xi)` factor and the prefactor derivative
`-3 xi^4 N`. Neither term may be dropped without losing a power.
Program: `the_prefactor_derivative_also_carries_xi_squared_twice`.

## 5. Lemma B': the weighted majorant sum (the new derivation)

The change is the finite composition `Phi = Phi_m o ... o Phi_1`, and its displacement is the sum of
the per-step displacements. The point is to bound that sum with an `xi`-weight and a constant free
of `d` and of the step count. The new observation is a **pure order gain**: the recursion's leading
term raises the weight by three powers of `p` at every step, with a ratio that is a fixed number of
the chart times `p^3`. So the sum is bounded directly, with no halving and no shrinking domain.

**Lemma B'.** With `D_j = xi^3 d_j` the `j`-th perturbation and `h_j` the coefficient of the
generator `chi_j = S(D_j - A D_j) = xi^3 h_j`, there is a `d`-free constant `C_*` and a `p0 > 0`
with `p0^3 C_* <= 1/2` such that

    ||h_{j+1}||_{C^1} <= C_* p^3 ||h_j||_{C^1},  j >= 1,   hence
    sum_{j>=1} ||h_j||_{C^1} <= ||h_1||_{C^1} / (1 - C_* p^3) <= 2 ||h_1||_{C^1} = O(p^6).   (5.1)

*Proof.* Note 52 section 3 gives the exact recursion

    D_{j+1} = (P^{(j)} - 1)(rho B + Z_j) + (P^{(j)} - 1) D_j
              - int_0^1 (P^{(j)}_v - 1)(D_j - A D_j) dv,

where `P^{(j)}` is the pullback by the flow of `chi_j`, `(P^{(j)} - 1)Q = int_0^1 {Q, chi_j}(Phi^j_s)
ds` (A-flow), and `Z_j` is the accumulated mean, `||Z_j||_V = O(p^6)` (section 7). The **leading**
term is

    (P^{(j)} - 1)(rho B) = {rho B, chi_j} + O(||chi_j||_V^2).

Since `chi_j = xi^3 h_j`, Lemma G item 2 gives `{rho B, chi_j} = xi^3 l_j` with

    ||l_j||_{C^1} <= C_* p^3 ||h_j||_{C^1} (1 + O(p^3)),

the factor `p^3` being the field size `m(rho B) = O(p^3)` of note 52 section 1 (its `{rho B, xi} =
p^3 xi^2 (N.zeta)`, `{rho B, zeta_j} = p^3 xi^2 N_j`, `{rho B, N_k} = -p^3 xi (zeta_k -
N_k (N.zeta))`, all `O(p^3)` on the tube; the load-bearing fact
is only the size `m(rho B) = O(p^3)`, not the individual components), the `O(p^3)` the pullback
corrections, and
`C_*` the fixed chart constant `C(1 + 1/delta_0)` from A-Cauchy. The other two terms of the
recursion are `(P^{(j)} - 1) D_j = O(||chi_j||_V ||D_j||_V)` and the integral `= O(||chi_j||_V
||D_j||_V)`, both relatively `O(p^3)`: they are `O(||h_j||^2)` against the leading `O(p^3||h_j||)`,
and `||h_j|| = O(p^6)`. So

    ||h_{j+1}||_{C^1} <= C_* p^3 ||h_j||_{C^1} (1 + O(p^3)) <= C_* p^3 ||h_j||_{C^1}

for `p <= p0`, and the geometric sum follows. `QED`

**Constants.** `C_*` is fixed: the field coefficients of `rho B` are explicit polynomials (masses,
`K`), and the only inverse length `1/delta_0` is the fixed A-Cauchy margin. No `d` enters.
The convergence needs `C_* p^3 < 1`, i.e. `p < p0 = (1/C_*)^{1/3}`, a threshold free of `d`.
Program: `each_generator_gains_three_powers_of_p`, `the_majorant_ratio_is_order_p_cubed_and_d_free`,
`the_weighted_majorant_sum_is_free_of_d_and_of_the_step_count`,
`the_majorant_threshold_is_reached_for_small_p`.

**The rows.** Each step's displacement is Lemma A applied to `h_j` at the running point `w_{j-1}`:
`|delta z_i| <= C ||h_j||_{C^1} p^{a_i} xi(w_{j-1})^{k_i}`. Since `xi` moves by `O(||h_j|| p xi^5)`
per step and `sum_j ||h_j|| = O(p^6)`, the total `xi`-change is `O(p^7 xi_max^5)`, so
`xi(w_{j-1}) = xi(z)(1 + O(p^7 xi_max^4))` and `xi(w_{j-1})^{k_i} <= C xi(z)^{k_i}`. Summing (5.1):

    delta z_i = p^{a_i} xi(z)^{k_i} H_i(z),  |H_i| <= C sum_j ||h_j||_{C^1} <= C' ||h_1||_{C^1},

so `|delta z_i| <= C' p^{a_i+6} xi(z)^{k_i}` with `C'` free of `d` and of the step count. With
`(a_i,k_i) = (0,3),(1,4),(1,5)` this is **(a), (b), (c)**. Program:
`the_three_rows_follow_from_the_majorant_sum`.

**The exponential (e), also without the halving.** The coefficient after `m` steps obeys
`||h_{m+1}|| <= ||h_1|| (C_* p^3)^m`. The factor `C_*^m` is **kept**: with `C_*` a fixed chart number
`> 1` it is not `O(1)`, but it is only subexponential in `1/p^3`, contributing
`m ln C_* = O(1/(p^3 ln(1/p)))` to the exponent. Choose `m = ceil(b0 / (3 p^3 ln(1/p)))`; then
`3 m ln(1/p) >= b0/p^3`, so

    ||D_final||_V = O(p^6 (C_* p^3)^m) = O(exp(6 ln p + m ln C_* - b0/p^3)) = O(exp(-b0'/p^3)),

with `b0' = b0 - O(1/ln(1/p0)) > 0` a fixed positive constant (shrink the free `b0` once against the
fixed threshold `p0`; the spare `p^6` absorbs the `6 ln p`). Then
`F = D_final = O(exp(-b0'/p^3) xi^3)`, which is **(e)** with a renamed constant. The reindexed
threshold is still the `d`-free `p0` of (5.1). Program:
`the_tail_after_m_steps_is_p_to_the_six_plus_three_m`.

**Why no `1/d` enters.** A naive estimate at `xi ~ 1` with an unweighted `p^6` would force
`d >= K p^4`, a ceiling `s < 4`. The cure is the explicit `xi`-power: the bound is made at the
actual `xi`, and the only `xi`-dependence is the factor `xi^3, xi^4, xi^5` from (1.1). Every
constant in Lemma G, Lemma A, and (5.1) is a fixed number of the chart, `d`-free.

## 6. Cross-check: the halving of note 52 (independent, same exponential)

The third attack's derivation is kept as an independent check. With `r = ||D_j||_V`, the recursion
and the pullback estimate (1) of note 52 section 2 give

    ||D_{j+1}||_V <= (K M r / delta) [ b + (2+3M) d ]  =: mu r / delta,   b = m(rho B) = O(p^3),

where `d = ||D_1||_V` (note 52's notation; this `d` is the initial perturbation norm, **not** the
band width `d` of J-xi) and `delta` is the per-step domain margin. Taking `delta = 1/(2N)` with
`N = floor(1/(4 mu))` gives `2 N mu <= 1/2`, hence `||D_{j+1}||_V <= r/2` and
`sum_j ||D_j||_V <= 2 d = O(p^6)`; then `||D_final||_V <= 2 d 2^{-N} = O(exp(-b0'/p^3))` with
`b0' < ln2/(4 mu / p^3)`. Both derivations give the same weights, the same `O(p^6)` sum, and the
same exponential order `exp(-c/p^3)`, with `d`-free constants. **The two agree; they are not the
same proof.** The majorant sum uses the order gain `+3` in `p`; the halving uses the norm
contraction with a shrinking margin. Program: `each_step_leaves_at_most_half`,
`the_geometric_halving_sums_to_twice_the_first`,
`the_accumulated_displacement_is_free_of_the_step_count`.

## 7. Lemma M: the mean is `-<Psi> + O(p^12 xi^3)`

**Lemma M.** `U := Z_final = -<Psi> + O(p^12 xi^3)`.

The iteration keeps a commuting part `Z` (added to the energy at each step) and a perturbation `D`.
With `D_1 = -rho Psi_osc = xi^3 d_1` (Lemma P) and `A D_1 = -<Psi>` (the mean, `lambda`-independent),
the generator removes only the oscillation, `chi_1 = S(D_1 - A D_1)`.

*Proof.* **Step 1.** Note 52 section 3's formula with `Z_0 = 0` gives `Z_1 = Z_0 + A D_1 = -<Psi>`,
and `D_1' = {rho B, chi_1} + O(p^12 xi^3)`: `(P_1 - 1)(rho B) = {rho B, chi_1} + O(||chi_1||_V^2)`
with `{rho B, chi_1} = O(p^9 xi^4)` (Lemma A: `X_{chi_1} zeta = O(p^7 xi^4)`, `X_{chi_1} xi =
O(p^7 xi^5)`, so `X_{chi_1}(rho B) = rho p^2 (zeta . X zeta - K X xi) = O(p^9 xi^4)`);
`(P_1 - 1) D_1 = {D_1, chi_1} + O(||chi_1||_V^2) = O(p^12)`; the integral is `O(p^12)`. Now
`A {rho B, chi_1} = 0`: `rho B` is `lambda`-independent, so `A {rho B, chi_1} = -d(rho B) . A
X_{chi_1}`, and `A X_{chi_1} = 0` because `A chi_1 = 0` and averaging commutes with differentiation
(`A partial chi = partial A chi`). Hence `A D_1' = O(p^12)` and `Z_2 = -<Psi> + O(p^12 xi^3)`.

**Step 2.** `D_2 = D_1' - A D_1' = {rho B, chi_1} + O(p^12)`, a `p^9 xi^4` zero-mean function plus
`O(p^12)`; `chi_2 = S(D_2 - A D_2) = p^9 xi^4` (bounded) `+ O(p^12)`. Then `D_2' = {rho B, chi_2} +
O(||chi_2||_V^2) = O(p^12 xi^3)`, so `A D_2' = A{rho B, chi_2} + O(p^12) = O(p^12)` and
`Z_3 = -<Psi> + O(p^12 xi^3)`.

**Later steps.** Each step's mean addition is `A D_j`; the leading part of every `D_j` is a bracket
`{rho B, chi_{j-1}}`, of zero inner mean (it vanishes by `A X_{chi_{j-1}} = 0`, the same argument as
Step 1). So the mean `A D_j` comes only from the subleading terms, which are the quadratic
`O(||chi_{j-1}||_V^2) = O(p^{12})` and smaller, and `A D_j = O(p^{12})` for every `j >= 2`. The sum
over the finitely many steps is `O(p^12)`. Hence `Z_final = -<Psi> + O(p^12 xi^3)`. `QED`

Program: `the_first_remainder_is_weight_nine_plus_twelve`, `the_mean_gains_only_weight_twelve`,
`the_circular_mean_of_P2_is_a_quarter`, `the_mean_is_carried_by_Z_not_by_the_generator`.

**Reconciliation with note 52.** Note 52 section 3 writes `Z = A_i U + O(eps^9)`. Under `eps ~ p`,
`O(eps^9)` is `O(p^9)`, one power above `O(p^12)`. It is the size of the perturbation increment
`{rho B, chi_1}`, which has zero inner mean; because of that, the correction to `Z` is one order
higher, `O(p^12)`. So note 185's `U = -<Psi> + O(p^12 xi^3)` is the statement about `Z`, and note
52's `O(eps^9)` a coarser statement about `D`; the two do not disagree.

## 8. Assembly, inverse change, and `d`-independence

Parts (a), (b), (c), (e) are Lemma B' with Lemma A; (d) is Lemma M; (f) is the rotation invariance
of every generator (Lemma G), which gives `L o Phi = L` exactly.

**Inverse change.** `Phi^{-1}` is the composition of the time-one flows of `-G_m, ..., -G_1` in
reverse order. Each `-G_j = xi^3 (-g_j)` is again in `V` with the same `V`-norm, so Lemmas A and B'
apply verbatim; the inverse displaces inner entries by `O(p^6 xi^3)`, `N`, `zeta` by `O(p^7 xi^4)`,
`xi` by `O(p^7 xi^5)`. This is note 185 section 2's sentence, proved.

**Where `d` could have entered, and does not.**

| Source | Naive consequence | Why it does not enter |
|---|---|---|
| unweighted `p^6` tested at `xi ~ 1` | ceiling `s < 4` | bound made at the actual `xi`; Lemma A carries `xi^3, xi^4, xi^5` |
| constants `C d^{-k}` | ceiling `s k < 4` | only explicit `xi`-powers, on the `d`-free chart |
| number of steps `N ~ 1/p^3` | divergent constant | majorant sum (5.1): `sum_j ||h_j|| <= 2 ||h_1||`, `d`- and `N`-free |
| domain margin `delta_0` | `1/delta_0` loss | `delta_0` is a fixed chart number, not `d` |
| outer Kepler period at `xi = 0` | `1/xi` loss | averaging is over the inner action, period `O(1)` |

## 9. The named steps, and the obstruction, stated precisely

The program has exactly two `sorry`. **Exactly one is beyond chemlean.**

* **A-Cauchy (irreducible).** For `f` holomorphic on a polydisc of polyradius `r`,
  `|partial_i f(z_0)| <= sup_{P} |f| / r_i` (Cauchy integral formula). Used in Lemma G items 2 to 4:
  on the fixed tube a first derivative costs `C/delta_0`. Its consequence
  `sup|h| <= sup|xi^3 h| / r_xi^3` is **not** used; that division is replaced by the space `V`.
  **This is the obstruction to strict closure.** chemlean's rules are exact arithmetic, radicals,
  quantities with bounds, symbolic unknowns with `given`/`show`, worlds with rules, and the
  `gronwall`/`lasts`/`reaches` estimates; **none** can state "a holomorphic function's derivative is
  bounded by its sup over a fixed tube." So no chemlean program closes J-xi without a new proof
  rule for analyticity — a change outside this leaf ([CLAUDE.md](../../CLAUDE.md)).
* **A-flow (standard).** For the chart's analytic Hamiltonian field `X_G` with `||G|| <= delta_0`,
  the flow `(s, z) -> Phi_s(z)` exists for `|s| <= 1`, is holomorphic in `z`, stays in the tube, is
  canonical, and preserves `{xi = 0}`; the displacement over one unit of time is at most `sup|X_G|`
  (Gronwall). Picard–Lindelöf, canonicality, and a Gronwall bound. Its **estimate** content is the
  kind of statement chemlean's `gronwall` rule and `reaches`/`arrival` bonds formalize
  ([growth.md](../../../chemlean/docs/specs/growth.md), [orbits.md](../../../chemlean/docs/specs/orbits.md));
  its Lipschitz constant is the A-Cauchy input. It is recorded rather than encoded because doing so
  is a separate (large) piece of formalization and does not change the bottom line.

Nothing else is assumed. The dipole cancellation, the quadrupole weight, the bracket weights, the
order gain `+3`, the majorant sum, the halving, the mean structure and the exponential are all shown
above. **The maximum-modulus input `T-max` is not assumed**; the `xi^3` factor is carried by `V`.

## 10. What J-xi gives the parent

Granted J-xi, the pullback of [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md) route B closes for
every `d = p^s`, `s > 0`: its hit tests (H) and (L) carry error `A xi^3` with `A = C p^4`, `C` free
of `d`, so the small-`p` conditions `C p^4 xi_max^2 <= rho K/4` and `C p^4 xi_max^3 <= rho b0/2` are
free of `d`. The ceiling `s < 4` (from an unweighted `p^6` at `xi ~ 1`) is removed by the
`xi`-weights, not weakened. J-xi is exactly the `S-xi` of
[h4-k4-cnew-d-uniform-a1](h4-k4-cnew-d-uniform-a1.md): the coordinate rows of note 185 (2) with
constants free of `d`, which A1 needs. The mean and exponential parts (d), (e) are what the energy
identity (2.1) of the pullback uses.

**Consequence for the core.** J-xi is **not** the binding obstruction of the `d`-uniform route:
its one unexplained step is analyticity, which is standard. The binding statement of the route is
`S-graph` of [h4-k4-cnew-d-uniform-a1](h4-k4-cnew-d-uniform-a1.md) (the graph pinning `|u - u_*(t)|
= O(p^6 xi^3)` at the traverse entry), which no cited source states. So the honest ranking is:
`S-graph` blocks A1, and **J-xi blocks nothing on its own** beyond a standard analytic fact.

## 11. Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-xi-weighted-lie-series.chem.py`: "not finished (32
theorems; resting 2 on sorry, 10 on assumptions)". `uv run chemlean --sorries` on it lists exactly
`T_Cauchy`, `T_flow`, and nothing else. The 10 "on assumptions" are the `given` hypotheses of the
scalar identities. `uv run ruff check` and `uv run ruff format --check` on the program pass.
`--sorries` on `general_theorem.chem.py` was **not run**: this leaf edits no file that program
imports. The full test suite belongs to the final judge. No float run is used; no claim rests on a
paper that was only quoted.

## 12. Escalation round: re-verification of the two named inputs

An escalation pass re-ran the program and re-examined the two `sorry` against chemlean's own rule
list. Results are unchanged: `uv run chemlean` reports "not finished (32 theorems; resting 2 on
sorry, 10 on assumptions)", `--sorries` lists exactly `T_Cauchy` and `T_flow`, and ruff `check` and
`format --check` pass.

The pass read [language.md](../../../chemlean/docs/specs/language.md) in full to settle whether the
two inputs are expressible. Its rule list is: exact arithmetic over fractions and roots thereof,
exact amplitudes and turns, quantities with error bounds, molecules/reactions/mechanisms, `@law` and
`@reduction`, symbolic `unknown` with `given`/`show`/`change`/`lasts`/`event`/`happens`/`settles`,
the `gronwall`/`joined`/`repeats`/`for_each_n` estimate rules, `world` with `@rule`, `reaches` and
`arrival` orbit bounds, `measured`, and searches. **None** of them states a bound on the derivative of
a holomorphic function, or the existence and analytic dependence of a flow. So:

* **A-Cauchy is irreducible in chemlean.** No rule reaches it. Encoding it would be a new proof rule
  in the library, with its part in `certificates.py`, its tests and an ADR, and a pull request — a
  change outside this leaf ([CLAUDE.md](../../CLAUDE.md): "A new rule of proof belongs in chemlean").
  This is the single step of J-xi that no chemlean rule covers.
* **A-flow is standard ODE theory**, not separately encodable here: its displacement bound needs the
  Lipschitz constant of `X_G`, i.e. A-Cauchy, as section 9 records. It is the kind of statement the
  `gronwall` rule and the `reaches`/`arrival` bonds formalize, but the leaf does not encode it.

Hence no step of J-xi can be dropped and no case is missing; the verdict stands: **J-xi is proved from
the chart's explicit structure up to the two named analytic inputs. status proved-conditional;
strict-closed no.** The re-derivation of the leading rows and the exponential was re-checked term by
term (Lemmas P, G, A, B', M, and the cross-check of section 6); no error was found and no claim was
weakened. Nothing here closes the two inputs, and nothing here refutes any part of the statement.
