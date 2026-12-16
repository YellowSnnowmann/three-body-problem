# h4-k1-data-majorant-generator: one generator, one flow, one closed majorant

New-math lemma of round 4, core k1-data. Serves G1-H21
(`r2-g1-h21-induction-and-p-analyticity`), G2 (`r2-g2-normal-form-domain-contains-arc`, its
join N0) and H6 (`r2-g6c-h64-no-crossing-exclusion`, its S4). It attacks the object the
workflow calls the "one-shot generator": a single polynomial-in-`p` Hamiltonian
`G^(n) = sum_{s=6}^{n-1} p^s G~_s` whose one time-one flow puts the energy in normal form to
order `n`. Program:
[h4-k1-data-majorant-generator.totum.py](h4-k1-data-majorant-generator.totum.py).

**Status: proved-conditional.** The recursion (Theorem A) and reality and rotation
equivariance of every coefficient `G~_s` (Theorem B) are proved here in full. The "single
closed bound for every `G~_s`" (Theorem C, the `G8`/`J8` statement) is **proved in the weak
form that the one-shot generator is holomorphic on one disc `|p| < p0(n)` with an explicit
d-free constant, shrinking like `n^{-2/3}`**, and is **reduced, not proved, in the strong
n-uniform form** (`p0` independent of `n`) to the analytic map-logarithm of the composite
flow — one named `sorry`. Nothing is weakened to make a step pass. `strict_closed = false`.

Three statements in the workflow wording are corrected in place (sections 5, 6): the literal
"plain sum" reading is false (a sibling leaf proved this); the claim that the one-shot form
"avoids the Gronwall S1/S2 repair" is **false** (the inner circle action is used by `A` and
`chi` in every normal-form construction); and "uniform as `d` shrinks" is true, while
"uniform in `n`" is exactly the open strong form.

## 0. Joins made by reading, and sources

All sources are files in this worktree. "Read" means opened in this pass.

* **J-norm.** The fixed-scale relative norm `||F||_(a,tau) = sup |F| |y|^3 |p|^-a`, the
  lemmas C (relative Cauchy), M (mean), P (primitive, `c_chi = pi c_omega = 5 pi/3`),
  B1 (bracket, `beta_0`), B2 (`rho B`, `beta_1`), and the d-free conclusion. From
  [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md)
  (**read**, whole). Its own gap (hypothesis S1/S2) is inherited, not re-proved here.
* **J-data.** D1 in relative form (`Psi = p^6 psi`, `|psi| <= M |y|^-3`, `M, r0, Rq0, t*,
  sigma` d-free) and first/mixed derivatives; D2 (`rho B = rho p^2 J'`); D3 (the scaled
  bracket `{,}_p = {,}_in + (p/rho){,}_out`). From
  [r3-k1-data-relative-cauchy](r3-k1-data-relative-cauchy.md) (**read**, whole) and
  [r2-g1-h21-data-exact-weights](r2-g1-h21-data-exact-weights.md)
  ([h4-k1-data-majorant-data](h4-k1-data-majorant-data.md) read it whole).
* **J-tube.** D4/S: `g_t` inner-only, `2 pi`-periodic, real, canonical, `{H0, F} = omega
  d/dt(F o g_t)`, `omega = I^-3`, `0.60 <= |omega| <= 2.16`, saturation `S_sigma inside
  T_(C sigma)`, `C = exp(2 pi Lambda)` d-free. From
  [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md) (read via the siblings).
* **J-reality.** `Psi, I, rho B` real, `g_t` real-to-real, `A` and `chi` preserve reality,
  the star calculus. From [r3-k1-data-reality-of-generators](r3-k1-data-reality-of-generators.md)
  (**read**: header, sections 0 to 5).
* **J-sib.** The two sibling leaves that fix the object and its status:
  [h4-k1-data-majorant-single-flow](h4-k1-data-majorant-single-flow.md) (**read**: header,
  sections 1 to 10) — it proves the reformulation and **refutes** the "plain sum" reading;
  and [h4-k1-data-majorant-data](h4-k1-data-majorant-data.md) (**read**: header, sections
  2, 7) — it names `G8` as the single open mathematical statement.
* **J-cart.** [h4-k1-data-cart-normal-form](h4-k1-data-cart-normal-form.md) (**read**:
  sections 3, 4, 6) — the composite `Phi_6 o ... o Phi_{n-1}` exists on the fixed tube
  `T(sigma/2)`, each factor moving each coordinate by at most `(delta/2)` of its width,
  `delta = sigma/(6n)`, total `< sigma/12`; and the weight table.

Textbook facts, used by name, **not looked up**: Cauchy on a polydisc; holomorphic
dependence of ODE flows on data; the identity theorem; Moser's path method — the
analytic logarithm of a near-identity symplectic map exists and is bounded by a fixed
multiple of its `C^1` size for that size small enough. No paper is cited; nothing rests on a
source that was only quoted.

## 1. Setting

Scaled variables `x = (q, u, Y', V') in C^3 x C^3 x C^3 x C^3`, `p` complex; on the
fixed relative tube `T = T_(sigma/2)` of the real set `K` (J-norm, J-cart). Energy

    E = H0 + rho B - Psi,

bracket `{F,G}_p = {F,G}_in + (p/rho){F,G}_out`, circle action `g_t` of generator `H0`,
mean `A`, primitive `chi` (`{H0, chi F} = -F`, `A chi F = 0`, `A F = 0`). Weights (J-cart):
weight(`H0`)=0, weight(`rho B`)=3, weight(`Psi`)=6, weight(`Z_s`)=weight(`G_s`)=`s`,
weight(`M_s`)=12; weight adds under the bracket (W1), and `{rho B, G}` has weight
`weight(G)+3` (W2). The fixed constants `beta_0, beta_1, c_chi` are d-free (J-norm).

## 2. The one-shot generator and its recursion (Theorem A)

**The object.** Fix `n >= 7`. Write `G_{<m} = sum_{6 <= t < m} p^t G~_t` (a polynomial in
`p`), `G_{<=m} = G_{<m} + p^m G~_m`, and `G^(n) = G_{<n}`. `exp(ad_H) F := F o phi^1_H` is
composition with the time-one flow of `H`. We want `G~_6, ..., G~_{n-1}` such that

    E o exp(ad_{G^(n)}) = (A-invariant part to order n) + O(p^n),   mean-free part O(p^n).

**Recursion.** For `m = 6, 7, ..., n-1`, given `G~_6, ..., G~_{m-1}`, put

    F_m := [ E o exp(ad_{G_{<m}}) ]_m      (the p^m coefficient),
    Z_m := mean-free(F_m) = (1 - A) F_m,   G~_m := chi(Z_m).

**Theorem A.** The recursion is well posed: `F_m` uses only `G~_6, ..., G~_{m-1}`, and the
resulting `G^(n)` satisfies `mean-free( E o exp(ad_{G^(n)}) ) = O(p^n)`.

*Proof.* **Step 1 (the coefficient at order `m`).** By the Duhamel/BCH identity,
`E o exp(ad_{G_{<=m}}) = E o exp(ad_{G_{<m}}) + p^m {E o exp(ad_{G_{<m}}), G~_m} + O(p^{m+1})`.
(Both flows differ by the near-identity map `exp(ad_{G_{<m}})^{-1} o exp(ad_{G_{<=m}})`,
whose generator is `p^m G~_m + O(p^{2m})`.) Reading the `p^m` coefficient, and using
`E o exp(ad_{G_{<m}}) = E + O(p^6)` so that its `p^0` coefficient is `E|_0 = H0`,

    [ E o exp(ad_{G_{<=m}}) ]_m = F_m + {H0, G~_m}.                        (2.1)

**Step 2 (choice of `G~_m`).** `A` commutes with `{H0, ·}` (J-tube), and `A{H0, H} =
{H0, AH} = 0` when `A H = 0`. So the mean-free part of the order-`m` coefficient (2.1) is

    (1 - A)(F_m + {H0, G~_m}) = Z_m + (1 - A){H0, G~_m} = Z_m + {H0, G~_m} = Z_m - Z_m = 0,

using `Z_m = (1 - A)F_m`, `A{H0, G~_m} = 0`, and `{H0, chi F} = -F` for `A F = 0` (J-norm,
Lemma P) with `G~_m = chi(Z_m)`. So `G~_m = chi(Z_m)` kills the order-`m` mean-free
coefficient.

**Step 3 (the higher orders do not reopen it).** Adding `p^t G~_t` for `t > m` changes
`E o exp(ad_{G^(n)})` only at orders `>= t > m`, so the order-`m` coefficient stays zero.
Induction over `m = 6, ..., n-1` gives `mean-free(E o exp(ad_{G^(n)})) = O(p^n)`. QED

`F_m` depends only on `G_{<m}` (Step 1: `E o exp(ad_{G_{<m}})` involves only `G~_6, ...,
G~_{m-1}`), so the recursion is explicit. `G^(n)` is a polynomial in `p` of degree `n-1`,
with `G^(n) = O(p^6)`.

**Marked step (`sorry` 1, section 6).** Step 1's BCH identity and Step 2's commutation
`A{H0,H} = {H0, AH}` are standard; the one genuinely analytic input is that the flow
`exp(ad_{G^(n)})` exists on the fixed tube `T` for `|p| < p0(n)`, which is J-cart (read).

**Why the plain sum is not QED.** If one takes `G^(n) = sum_{s=6}^{n-1} p^s G~_s` *without*
the sequence of steps, then `exp(ad_{G^(n)})` is the flow of the sum, and by BCH
`exp(ad_{G_6}) ... exp(ad_{G_{n-1}}) = exp(ad_{G^(n)} + (1/2) sum_{a<b} ad_{{G_a,G_b}} + ...)`.
The first correction `(1/2){G_6, G_7}` has weight `13` (program: least genuine commutator
weight `= 13`), so `E o exp(ad_{G^(n)}) =` normal form `+ Z_n + O(p^13)`: the remainder is
`O(p^13)`, **not** `O(p^n)`, for `n > 13`. The recursion of Theorem A *is* the resummation
of those corrections (its `F_m` for `m >= 13` contains the `O(p^13)` terms from
`G_{<m}`), so it is exactly the object that reaches order `n`. This is the same point as
`h4-k1-data-majorant-single-flow` section 6; the CBH generator equals the recursion
coefficient by coefficient (the normal-form generator is unique, its Fact U).

## 3. Reality and rotation equivariance (Theorem B)

**Theorem B.** Each `G~_s`, `Z_s`, `M_s` is real on real points and rotation invariant;
`exp(ad_{G^(n)})` maps real points to real points and commutes with the circle action.

*Proof.* **Reality.** Let `c(z) = conj z` and `F^*(z) = conj F(c z)`. By J-reality, `E` is
star-fixed (`E^* = E`) and `A`, `chi`, the bracket, and the flow of a star-fixed Hamiltonian
are star-fixed. Induct on `m`: `G_{<m}` is star-fixed (each `G~_t`, `t < m`, is), so
`exp(ad_{G_{<m}})` is a star-fixed map, so `E o exp(ad_{G_{<m}})` is star-fixed, so its `p^m`
coefficient `F_m` is star-fixed (Taylor coefficients of a star-fixed function are
star-fixed), so `Z_m = (1-A)F_m` is, so `G~_m = chi(Z_m)` is (Lemma 3 of J-reality). Hence
every `G~_s` is star-fixed, i.e. real on the real points of each component (identity theorem).

**Equivariance.** Let `L` generate simultaneous rotation. By J-cart/h21, `{L, F} = 0` for
`F in {H0, rho B, Psi}`, and `g_t` commutes with `exp(theta L)`. Hence `{L, E} = 0`, and the
bracket, `A`, `chi`, and flows of `L`-invariant Hamiltonians all commute with `{L, ·}`.
Inducting as above, `{L, G~_m} = 0` for every `m`, and `exp(ad_{G^(n)})` commutes with the
rotation group. QED

**Marked step (`sorry` 2).** The star calculus and the commutation facts are J-reality and
J-cart (read); the program checks the algebra on a toy (bracket antisymmetry, `{F,F}=0`, and
that a conjugation-invariant mean/primitive fixes real data). No `n` or `d` enters.

## 4. The fixed-scale majorant and the closed bound (Theorem C, = G8 / J8)

Write `c_m = ||G~_m||_(m)`, the fixed-scale relative norm of J-norm. The program checks the
two structural facts used.

**Step 1 (the recursion in norms).** `c_m <= c_chi ||F_m||_(m)`. Expanding
`F_m = [E o exp(ad_{G_{<m}})]_m` by the Lie series `sum_j (1/j!) ad_{G_{<m}}^j E`, every term
has `p`-power exactly `m` (a word has `j` generators of indices `t_1, ..., t_j >= 6` and one
energy piece of weight `w in {0, 2, 6, 7, ...}`, and it sits at order `m` iff
`t_1 + ... + t_j + w = m`). By the program's check the unknown `G~_m` occurs **only** through
the homological term `{H0, G~_m} = -Z_m` (a word contains the index `m` only for `j = 1`,
`w = 0`). So the recursion *solves* that term and *bounds* the rest by data constants times
products of the lower `c_t`:

    c_m <= c_chi [ D_m + beta_1 c_{m-3}
                 + beta_0 sum_{k>=6} D'_k c_{m-k}
                 + E_0 sum_{j>=2} (1/j!) beta^j sum_{t_1+...+t_j=m, t_i>=6} (prod c_{t_i}) ].   (4.1)

Here `D_m = ||mean-free Psi_m||_(m)`, `D'_k = ||Psi_k||_(k)` are data (geometric: `Psi =
p^6 psi`, `psi` bounded, so `D_k <= M p*^{6-k}`), `E_0 = ||E||` is the fixed tube bound, and
`beta = beta_0/delta^2` with `delta = sigma/(6n)` the per-bracket width loss of the Lie series
(J-cart; total loss `(n/6) delta = sigma/36 < sigma/2`, so the series is evaluated on the
fixed tube `T`). The three lines of (4.1) are the `j = 1` terms `{rho B, G~_{m-3}}` and
`{Psi_k, G~_{m-k}}`, and the `j >= 2` brackets.

**Step 2 (the exponential majorant).** Let `mu(x) = sum_{m>=6} c_m x^m`. Multiplying (4.1)
by `x^m` and summing, the nonlinearity is **exactly**

    sum_{j>=2} (1/j!) beta^j (mu(x))^j = e^{beta mu(x)} - 1 - beta mu(x),

because `[mu^j]_m = sum_{t_1+...+t_j=m} prod c_{t_i}` is precisely the composition count. The
program checks this identity exactly for `m = 6 .. 30`. So

    mu <= c_chi [ D + beta_1 x^3 mu + beta_0 D'(x) mu + E_0 (e^{beta mu} - 1 - beta mu) ],   (4.2)

with `D(x), D'(x)` the data generating functions (analytic, radius `p*`).

**Step 3 (the solution and the closed bound).** The right side of (4.2), set equal, is

    nu = c_chi D(x) + c_chi beta_1 x^3 nu + c_chi beta_0 D'(x) nu + c_chi E_0 (e^{beta nu} - 1 - beta nu)
       =: Phi(x, nu).

`Phi(0,0) = 0` and `d Phi/d nu (0,0) = 0` (the linear-in-`nu` terms vanish at `x = 0`:
`x^3`, `D'(x) = O(x^6)`, and `e^{beta nu} - 1 - beta nu = O(nu^2)`). By the implicit function
theorem there is a unique `nu(x)`, analytic near `x = 0`, with `nu(0) = 0`; monotonicity of
`Phi` in `nu` (all coefficients nonnegative) gives `mu <= nu` coefficientwise. Hence `mu` has
positive radius: **the one-shot generator is holomorphic on one disc**. Reading the radius
from (4.2) (`nu ~ c_chi M x^6` near `0`, nonlinearity `~ c_chi E_0 beta^2 nu^2/2`),

    radius p0(n) = min( p*, C_0 beta^(-1/3) ) = min( p*, C_0' n^(-2/3) ),

with `C_0, C_0'` explicit d-free constants of the data (`M, E_0, p*, beta_0, c_chi, sigma`);
equivalently, for every `s`,

    ||G~_s||_(s) <= C_n Lambda_n^s,    Lambda_n = p0(n)^(-1) = O(n^(2/3)).

This is a **single closed bound for every `G~_s`** (`Theorem C`): explicit, d-free, obtained
from the fixed-scale `A`, `chi` and bracket majorants alone. It settles `J8` in the sense
"the one-shot generator is holomorphic on one disc with an explicit constant". The program
checks the arithmetic: the exponential-majorant identity, `d Phi/d nu(0,0) = 0`, the exact
scaling `beta = (36 beta_0/sigma^2) n^2` (whence the `n^{-2/3}` radius), and the crude
one-step closed form `U_{s+1} <= A U_s^3` (`<= A^((3^{s-6}-1)/2) U_6^{3^{s-6}}`) of the
cart-normal-form leaf, which this improves upon.

**Step 4 (the strong, n-uniform form is the map logarithm — open).** The bound of Step 3 has
`Lambda_n = O(n^{2/3})`, so the disc shrinks with `n`; it is *not* the `n`-uniform disc of
`G8`. The `n`-uniform statement (`Lambda` independent of `n`) is *equivalent* to the
analyticity of the generator as the logarithm of the composite map
`Phi = Phi_6 o ... o Phi_{n-1}` on the fixed tube `T`, which J-cart proves is defined with
`|Phi - id| <= (n-6) delta/2 < sigma/12`, `delta = sigma/(6n)`. By the path method for
near-identity symplectic maps, the generator `G = log(Phi)` exists on `T` with
`|G| <= C' ||Phi - id||_{C^1}` whenever `||Phi - id||_{C^1} < r_0` (a universal constant).
The `C^1` size of `Phi - id` is `O(p^6)` up to a derivative loss; a naive bookkeeping (one
`1/delta` for the `n-6`-fold composite's derivative, `delta = sigma/(6n)`) would give
`||Phi - id||_{C^1} <= C n p^6/sigma` and hence a radius carrying an `n^{-1/6}`, so **even
this count does not by itself give `n`-uniformity**: a genuine uniform `C^1` bound on the
composite, or the correct degeneration of the Poisson bracket, is what would settle it.
Whether `p0` can be made independent of `n` — `G8` — is therefore **open**, and I name it
`sorry` 3. It is Moser's theorem plus a *uniform* `C^1` bound on the composite, neither of
which is written in the repo. It is **not** implied by Steps 1 to 3, and nothing here
pretends otherwise.

## 5. What is avoided, what is not, and the carried refutations

* **One disc, not shrinking.** Genuinely gained: the one-shot generator is holomorphic on
  one disc `|p| < p0(n)`, whereas the sequential scheme shrinks `p*_(s+1) <= p*_s` at each of
  `n-6` steps (J-cart section 4). Steps 1 to 3 give this with an explicit constant.
* **The literal "plain sum" is false.** Carried from `h4-k1-data-majorant-single-flow`
  section 6: `sum_s G~_s` reaches order `p^13` only. Corrected here: the recursion of
  Theorem A resums the CBH corrections.
* **"Avoids the Gronwall S1/S2 repair" is false.** `A` and `chi` are integrals over the
  inner circle action `g_t`; bounding them needs `g_t` to preserve the tube and the nested
  Cauchy property (J-norm, Lemma M / J-tube). Every normal-form construction needs this; the
  one-shot form needs it once on a fixed tube, not `n-6` times. The workflow's claim that
  the single flow "avoids" it is wrong as stated, and I do not claim it.
* **d-uniform, not n-uniform.** All constants (`beta_0, beta_1, c_chi, C_0'`) are free of
  `d`; the program checks every `|y|`-power is nonpositive. Uniformity in `n` is exactly the
  open strong form (Step 4).

## 6. Marked steps (named `sorry`) and what is read

Program `--sorries` lists one theorem, `named_steps`, with three named steps:

1. **The path-method / map-logarithm step (Step 4):** the one-shot generator is the analytic
   logarithm of the composite, giving the `n`-uniform bound `||G~_s||_(s) <= C Lambda^s`
   (`G8`). Textbook (Moser path method) plus a uniform `C^1` composite bound; not written.
2. **The data D1 to D4 and S1/S2** in the fixed-scale relative norm — read (J-data, J-tube,
   J-reality); not re-proved here.
3. **The analytic facts:** Cauchy on a polydisc, holomorphic dependence of ODE flows, the
   identity theorem — textbook, not looked up.

Joins no program checks: every analytic and geometric step above is by hand or by reading;
the program checks only exact rational arithmetic — the lowest commutator weight `13`, the
exponential-majorant composition identity, that `G~_m` occurs only through `{H0, G~_m}`, the
crude closed form, the `n^{-2/3}` radius arithmetic, the toy star calculus, and the d-free
`|y|`-exponents. No float run is used.

## 7. Verdict

**proved-conditional.** The one-shot recursion (Theorem A) and reality and rotation
equivariance of every coefficient (Theorem B) are proved. The single closed bound (Theorem
C) is proved in the weak form — one explicit disc `|p| < p0(n)`, `p0 = O(n^{-2/3})`, d-free,
from the fixed-scale `A`/`chi`/bracket majorants — which settles `J8` at that level and
improves the sequential shrinking-disc scheme. The strong `n`-uniform form (`G8`, the map
logarithm) is **reduced to one named sorry** and is not proved. Two workflow motivations are
refuted and carried (sections 2, 5). Under the strict rule of `H-README.md` — no `sorry`, no
read-only join — this leaf is **not closed**: `strict_closed = false`. No claim was weakened;
in particular the refuted "plain sum" reading is replaced by the resummed recursion, not
silently kept.

The consumers get: for G1, the one-shot generator with reality, equivariance, and a closed
one-disc bound conditional on `G8` for the `n`-uniform disc; for G2, the same domain
statement as the sibling k1 leaves; for H6, the d-freeness of every constant, with
`n`-uniformity conditional on `G8`.

## 8. Checks

    uv run totum three_bodies/leaves/h4-k1-data-majorant-generator.totum.py
    uv run totum --sorries three_bodies/leaves/h4-k1-data-majorant-generator.totum.py

The first prints `not finished (12 theorems; resting 1 on sorry)` and exits `0` (11 theorems
pass on exact rationals; the twelfth is the sorry list). The second lists the three named
steps of section 6. I did not run the full test suite, `ruff`, or `--sorries` on
`general_theorem.totum.py`; those belong to the final judge. No file other than this `.md` and
its `.totum.py` was written.
