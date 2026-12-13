# h4-k3-twist-regularized-differentiation

Leaf of k3-twist (kind: new-math), under H4/H41 through the H6 chain. It answers the task's
"every d-dependent derivative" clause of the core k3-twist question, and it settles the exact
form of the differentiated twist/return-time error: `O(p^4 + p^2 d)` against the physical-Kepler
normalisation `Omega_0(t)`, `O(p^4)` against the exact centred prefactor `Omega_0(D(t))`, and
`O(p^4/d)` only in the physical `t_B` chart. Checks:
[h4-k3-twist-regularized-differentiation.chem.py](h4-k3-twist-regularized-differentiation.chem.py).

**Status: proved-conditional.** The regularized differentiation is proved by hand and checked
scalarly (24 theorems, none false; 5 named sorries, the rest on stated hypotheses). This pass
**read note 185 at its source** (section 2 to section 4), where the earlier pass saw it only
through other leaves, and it **removes three earlier read steps by proof**: the `1/W_f` derivative
count (h63 step 3c), the `O(d)` count for the derivatives of `e_f` (h63 step 3b), and the
`O(p^4)` size of the correction `eps` (reduced to the four factors `F1..F4`). What is not proved
here is the dynamics of the four named reads `EPS_C8`, `U_KAPPA`, `PSI_DEF`, `FRAME` plus textbook
`LEIBNIZ` (now hand-proved in section 9). No second agent has checked the whole argument, so this
is **not** strict closure.

## 0. Statement

Setting of note 185 section 4: `F` omitted, `0 < p < p0`, `|E + 1/2| <= eta p^2`, band
`d <= t <= 6d`, `j = t/d in [1,6]`, `0 < d <= d0`, section data `(j,z)` with `z` the slow state at
`theta = theta_s`. Let `psi` be the true anomaly, `q_f` the value of `q0 = p^2 H^2/K` at the
section, `e_f` the frozen eccentricity, `u := 1 - e_f^2`, `W_f := 1 + e_f cos psi`,
`D(t) = t (I + I_inf)/(2 I^2 I_inf^2)` as in note 185 (1), and `R := p^3 T` the `p^3`-scaled return
time of one section circuit. Write the exact centred Kepler prefactor

    R_main := 2 pi Omega_0(D(t)),    Omega_0(s) := K (rho/(2 s))^(3/2),
    r := (R - R_main)/R_main,

and the conversion defect and the second normalisation

    rho_D := (t/D(t))^(3/2) - 1,     Omega_0(D(t)) = Omega_0(t) (t/D)^(3/2),
    r_0 := (R - 2 pi Omega_0(t))/(2 pi Omega_0(t)).

`I_inf = (-2E)^(-1/2)`, `I = I_inf + p^2 t`. All `C^8` norms are in `(j,z)` at fixed `psi` or
fixed `E`.

**Lemma (regularized differentiation).**

* **(RD0) Exact regularization.** With the eccentric anomaly `E` defined by
  `W_f = u/(1 - e_f cos E)`, equivalently `1/W_f = (1 - e_f cos E)/u`, and `dpsi/dE = W_f/u^{1/2}`,
  the return time is, exactly and for every `d in (0,d0]`,
  ```
  R = (q_f^{3/2}/sqrt K) Int_{E_0}^{E_end} (1 + eps(E;j,z)) (1 - e_f cos E) u^{-3/2} dE,
  ```
  with `E_0 = E(psi_0)`, `E_end - E_0 = 2 pi + delta_E`, `E` a monotone function of `psi`.
* **(RD1) `O(p^4)` against `Omega_0(D)`, no `1/d`.** There is a decomposition `R = R_main + R_err`
  with `c d^{-3/2} <= R_main <= C d^{-3/2}` and
  ```
  || d^alpha_{(j,z)} R_err || <= C_alpha p^4 d^{-3/2},   || d^alpha_{(j,z)} R_main || <= C_alpha d^{-3/2},
  ```
  for every multi-index `|alpha| <= 8`. Hence `|| d^alpha_{(j,z)} r || <= C p^4`: the differentiated
  relative error against the exact centred prefactor is `O(p^4)`, **no factor `1/d`**. Constants
  free of `p` and `d`, valid for every `d in (0,d0]`.
* **(RD-N) `O(p^4 + p^2 d)` against `Omega_0(t)`, differentiated.** `r_0 = rho_D + r (1 + rho_D)`
  exactly. The conversion defect obeys `rho_D = O(p^2(d + eta))` in value and `|| d^alpha rho_D ||
  <= C p^2 d` for every `|alpha| >= 1`; `|| d^alpha r || <= C p^4` for `|alpha| <= 8`. Hence
  ```
  || r_0 ||_{C^0} <= C (p^4 + p^2(d + eta)),   || d^alpha_{(j,z)} r_0 || <= C (p^4 + p^2 d)  (|alpha| >= 1).
  ```
  This is the task's first candidate form, and it still has **no** `1/d`. The `p^2 d` is the
  `j`-derivative of the exact prefactor conversion, not a pole; the `p^2 eta` is the value only
  (the `eta` of note 185's `|E + 1/2| <= eta p^2`, which is `j`-independent and so contributes to
  no derivative).
* **(RD3) The one `d^{-1/2}`.** The section-frame term is `slope(nu_sec) (apsidal defect)` with
  `slope = u2^{3/2}/W_sec^2`; at an apocentric section it is `O(p^4 d^{-1/2})` in `C^8` and
  `O(p^5 d^{-1/2})` at `C^0`, both `<= p^4/d`. In the H6 band the section is near periapsis, where
  it is `O(p^4 d^{3/2})`.

## 1. The question, and how the two candidate forms resolve

The core k3-twist question asks for "the exact differentiated twist/return-time error:
`O(p^4+p^2 d)` versus `O(p^4/d)`". Round 3 ([H-ROUND3](H-ROUND3.md) core k3) recorded a **chart
dichotomy**: `O(p^4)` in the centred chart and `O(p^4/d)` in the physical `t_B = D_B` chart, the
second only for `d >= C0 p^4`, conditional on the **pole question** ("whether a correction in
N185-3, N185-4 or ETA_SMOOTH can carry a `1/W` pole", H-ROUND3 lines 144 to 146).

The two candidates are both about the **differentiated** error, in two normalisations of the
**centred** chart, and the resolution is this.

| normalisation of the centred chart | differentiated relative error | `1/d`? |
|---|---|---|
| exact centred prefactor `Omega_0(D(t))` | `O(p^4)`  (RD1) | no |
| physical-Kepler prefactor `Omega_0(t)` | `O(p^4 + p^2 d)`  (RD-N; differentiated) | no |
| physical chart `t_B = D_B` (only `d >= C0 p^4`) | `O(p^4/d)`, attained | yes, a chart effect |

(The **value** against `Omega_0(t)` is `O(p^4 + p^2(d + eta))`, not `O(p^4 + p^2 d)`: the extra
`p^2 eta` is `I_inf^3 - 1` and is `j`-independent, so it contributes to no derivative.)

So `O(p^4 + p^2 d)` is the centred answer read against `Omega_0(t)`, and `O(p^4/d)` is the
physical-chart answer; neither contradicts `O(p^4)` against the exact prefactor. The `p^2 d` is
the exact `j`-derivative of a smooth conversion factor (`RD-N`); it is **not** the round-2 `1/W`
pole that round 3 could not exclude. The pole is decided in the physical variable by moving to
`E` (section 6): it is absent.

**C1 (the `(1-e^2)^{-k/2}` counting).** The task says each `(j,z)`-derivative "keeps each
`(1-e^2)^{-k/2}` factor matched by the `d^k` supplied by `partial_j = d partial_t`". The mechanism
is right; the exponent is loose. The precise statement is (RD2, section 3): the size is `u^{-3/2}`
with `u = kappa d`, so the explicit power is `d^{-3/2} kappa^{-3/2}` and the `k` derivative-factors
each supply a `d` that cancels the `u^{-k}` they sit over. This neither strengthens nor weakens the
claim; it books the powers the clean way.

**C2 (the section-frame term).** The task's `O(p^5 d^{-1/2})` at `C^0` and `O(p^4 d^{-1/2})` in
`C^8` are for an **apocentric** section, the worst case. In the H6 band note 185 puts the section
near **periapsis**, where the term is `O(p^4 d^{3/2})`. Both are below `p^4/d` (section 7).

## 2. RD0: the Kepler change of variable is exact (chem `the_kepler_weight_*`, `the_measure_*`)

`cos psi = (cos E - e_f)/(1 - e_f cos E)` is the real eccentric anomaly of a `0 < e_f < 1` Kepler
ellipse. Multiplying out gives the polynomial identity

    W_f (1 - e_f cos E) = 1 - e_f^2 = u,     so     1/W_f = (1 - e_f cos E)/u.

Hence `1/W_f` is a trigonometric polynomial over `u`, entire in `E`: at the apocentre `E = pi`,
`cos E = -1`, `W_f = u/(1 + e_f) = 1 - e_f > 0`, no pole. And `dpsi/dE = W_f/sqrt u = W_f/u^{1/2}`
(differentiate `tan(psi/2) = ((1+e_f)/(1-e_f))^{1/2} tan(E/2)`). Therefore

    1/W_f^2 * dpsi = 1/(W_f sqrt u) dE = (1 - e_f cos E)/u^{3/2} dE.

The F-omitted return-time rate is `p^3 dT/dpsi = (q_f^{3/2}/sqrt K)(1/W_f^2)(1 + eps)`
(note 185 section 4; `eps` is the integrand correction of section 3). Multiplying by `dpsi/dE`
gives **(RD0)**. `E` is monotone in `psi` because `dpsi/dE = W_f/sqrt u > 0` (section 3, `W_f > 0`
on the circuit); the circuit `[psi_0, psi_0 + 2 pi + delta]` becomes `[E_0, E_end]` with
`E_end - E_0 = 2 pi + delta_E`.

Two exact consequences. (i) `Int_0^{2 pi} (1 - e_f cos E) dE = 2 pi` (the circle mean of `cos E` is
`0`, chem `the_circle_mean_...`), so with `u rho K = 2 q_f D` the full-period integral is

    R_main = (q_f^{3/2}/sqrt K) 2 pi u^{-3/2} = 2 pi K (rho/(2 D))^{3/2} = 2 pi Omega_0(D),

**exactly**, the same main term as h63 Claim A, with no action `I` in it (chem
`the_main_term_is_the_centred_kepler_period`). (ii) the frozen mean is exactly
`mean(1/W_f^2) = (1 - e_f^2)^{-3/2}` (chem `the_frozen_mean_of_one_over_W_squared_...`).

## 3. RD2: the no-`1/d` counting (Lemma A), with the auxiliaries proved

Read input **(U_KAPPA)**. The frozen eccentricity obeys `u = 1 - e_f^2 = kappa(j,z) d`, where
`kappa = 2 q_f j g(j)/(rho K)` (with `D = d j g(j)`) is smooth in `(j,z)`, bounded above and below
by positive constants free of `d`, with `C^8` norm bounded free of `d`; and `e_f in [1/2, 1)`,
`W_f >= c d` on the circuit. This is note 185 (3), (4) and section 4 ("`1 + e_f cos psi` is
comparable to `d + 1 + cos psi`, and each positive order `j,z` derivative is `O(d)`"), whose
source I read this pass. `kappa = u/d = 2 q_f j g(j)/(rho K)` is a smooth function of `(j,z)` whose
`C^8` norm is bounded by `d`-free constants: its only `d`-dependence is through
`g(j) = (I + I_inf)/(2 I^2 I_inf^2)` with `I = I_inf + p^2 d j`, and each `j`-derivative of that
contributes `p^2 d`, so every `(j,z)`-derivative of `kappa` is `O(1)` uniformly in `d` (the bound is
`d`-free; `kappa` itself is not literally constant in `d`).

**Lemma A.** For every `|alpha| <= 8`, `|| d^alpha_{(j,z)} g ||_{C^0_E} <= C_alpha d^{-3/2}`, with
`g(E;j,z) = (1 - e_f cos E) u^{-3/2}`.

*Proof.* `u^{-3/2} = kappa^{-3/2} d^{-3/2}`, and `d^{-3/2}` is constant in `(E,j,z)`. So
`d^alpha u^{-3/2} = d^{-3/2} d^alpha kappa^{-3/2}` is `O(d^{-3/2})` for every `alpha`, with the
d-free bound `||kappa^{-3/2}||_{C^8}`. For the factor `1 - e_f cos E`: `e_f = sqrt(1 - u)`, and
since `e_f >= 1/2` the square root is smooth there; `d e_f = -d u/(2 e_f)`, so `|d e_f| <= A d`.
This is now **proved**, not a read: with `u = kappa d` and `e_f >= 1/2`, `|d u| <= A d` gives
`|d e_f| <= A d` (chem `a_positive_order_derivative_of_e_f_is_order_d`). By induction every
positive-order `(j,z)`-derivative of `e_f` is `O(d)`. Hence `d^beta(1 - e_f cos E) = O(d)` for
`beta != 0` and `= O(1)` for `beta = 0`, uniformly in `E`. Leibniz on the product
`u^{-3/2} (1 - e_f cos E)`: the term with `(1 - e_f cos E)` undifferentiated is
`O(d^{-3/2}) O(1)`, and every other term carries one positive-order derivative,
`O(d^{-3/2}) O(d) = O(d^{-1/2})`. The sum is `O(d^{-3/2})`. QED.

The count over `k = |alpha|` derivatives, from Faa di Bruno, is exactly the task's "matching": a
`k`-th derivative of `u^{-3/2}` is a sum of terms `u^{-3/2-m} Prod_i d^{a_i} u` with `a_i >= 1`,
`Sum a_i = k`, `m <= k`. Each `d^{a_i} u = d^{a_i}(kappa d) = O(d)`, so the term is
`u^{-3/2-m} O(d^m) = (kappa d)^{-3/2-m} d^m = kappa^{-3/2-m} d^{-3/2}`, of the same order
`d^{-3/2}`. The `m` derivative-factors each supply a `d`; they sit over `u^m ~ d^m`; the two
cancel. This is the precise form of "each `(1-e^2)^{-k/2}` factor matched by the `d^k`". Chem
checks the identity for `m = 1, 2, 4, 8` (`a_derivative_factor_of_d_over_u_is_bounded`) and the
two derivative sizes.

**The correction `eps` is `O(p^4)` in `C^8` (this is the size half of `EPS_C8`, now derived).**
From [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md) section 3.4 (read)
the time integrand correction splits into four factors,

    F1 = (q0/q_f)^{3/2},   F2 = (W_f/W0)^2,   F3 = (W0/W)^2,   F4 = dchi/dpsi,   eps = F1F2F3F4 - 1,

with `W0 = 1 + e0 cos psi`, `W = 1 + e cos psi` (the actual outer eccentricity), `e0` the anchored
value. Each is `1 + O(p^4)` in `C^8`, with no pole:

* `F1`, `F4` have **no `W`**: `F1 = 1 + O(p^4)` because `q0 - q_f = O(p^4)` in `C^8` (N185-3 (b));
  `F4 = 1 + O(p^4)` because `dpsi/dchi = 1 + O(p^4)` (N185-3 (c)), so `dchi/dpsi = 1 + O(p^4)`.
* `F3 = (1 + p^4 W0^2 k)^{-2} = 1 + O(p^4)` by N185-4 (`W = W0(1 + p^4 W0^2 k)`, `W0 <= 2`): **no
  denominator**; smaller still near the apocentre where `W0 ~ d`.
* `F2 = (W_f/W0)^2`. Here `e0 - e_f = O(p^4 d)` (see below), so `W0 - W_f = (e0 - e_f) cos psi =
  O(p^4 d)` and, with `W_f >= c d`, `(W0 - W_f)/W_f = O(p^4)`. For **every** derivative: `W_f` has
  `C^8` size `O(1)` and, by the product rule applied to `W_f (1/W_f) = 1`, every derivative of
  `1/W_f` through order eight is `O(1/W_f)` — this is now **proved**, not a read: `d(1/W_f) =
  -(dW_f/W_f)(1/W_f)` and `dW_f = O(d) = O(W_f)` (chem
  `the_product_rule_keeps_one_over_W_f_order_one_over_W_f`); by induction the same holds to order
  eight. With `d(e0 - e_f) = O(p^4 d)` and `1/W_f = O(1/d)` the `d` cancels: `F2 = 1 + O(p^4)` in
  `C^8`, pole-free.

The product of four factors each `1 + O(p^4)` is `1 + O(p^4)`: for `||F_i - 1|| <= K p^4 <= 1/8`,
`||eps|| <= (1 + K p^4)^4 - 1 <= 8 K p^4` (chem `the_four_factor_correction_is_order_p4`). So
`eps = O(p^4)` in `C^8`. `e0 - e_f = O(p^4 d)` is itself derived: `e0^2 - e_f^2 = 2(q_f - q0)D/(rho
K) = O(p^4) O(d)` and `e0 + e_f >= 1`, so `e0 - e_f = O(p^4 d)`.

**The change to fixed `E` keeps the bound.** `eps` is in fact `C^8` in `(psi,j,z)` (the factors are
`C^8` in `psi`: the `W`'s are trig polynomials and `F4 = 1/(1 - a + kappa)`). At fixed `E` the map
`psi(E;j,z)` obeys `dpsi/de_f = sin E/(u^{1/2}(1 - e_f cos E))`; the maximum of
`sin E/(1 - e_f cos E)` over `E` is `u^{-1/2}` (at `cos E = e_f`), so `dpsi/de_f <= 1/u`. With
`d^alpha_{(j,z)} e_f = O(d)` this gives `d^alpha_{(j,z)} psi|_E = O(1)`, hence
`d^alpha_{(j,z)} eps|_{fixed E} = O(p^4)` as well. So the `O(p^4)` bound with eight derivatives is
the same at fixed `E`, which is what (RD0) and (RD1) use.

**Consequence.** In the `psi` variable the pointwise integrand `1/W_f^2 ~ d^{-2}` near `psi = pi`;
a naive pointwise bound on a `k`-th derivative would give `~ d^{-2-k}` and lose `d^{-1/2}` per
factor. Lemma A shows the truth is `d^{-3/2}` with no loss. The `d^{-3/2}` is the integral
`2 pi u^{-3/2}`; the pointwise `d^{-2}` is `d^{-1/2}` larger, which is why the `psi` variable alone
is delicate and the `E` variable removes the delicacy.

## 4. RD1: differentiating under the integral sign

Write `E_end = E_0 + 2 pi + delta_E`, split `Int_{E_0}^{E_end} = Int_{E_0}^{E_0+2 pi} +
Int_{E_0+2 pi}^{E_end}`, let `h := (1 + eps) g` and `c_0 := q_f^{3/2}/sqrt K = O(1)` (bounded,
d-free, bounded derivatives; CHART).

**(a) Main and bulk.** `R_main = c_0 Int_0^{2 pi} g dE = c_0 2 pi u^{-3/2}`, so
`c d^{-3/2} <= R_main <= C d^{-3/2}` and `||d^alpha R_main|| <= C d^{-3/2}` (its only
`(j,z)`-dependence is `c_0 u^{-3/2} = c_0 kappa^{-3/2} d^{-3/2}`). Since `g` is `2 pi`-periodic in
`E` (its only `E`-dependence is `cos E`), `Int_0^{2 pi} g dE = Int_{E_0}^{E_0+2 pi} g dE`, so the
**bulk error** is

    R_bulk = c_0 Int_{E_0}^{E_0+2 pi} eps g dE,

an integral over a **fixed-length** interval. Then `d^alpha R_bulk = c_0 Int_{E_0}^{E_0+2 pi}
d^alpha[eps g] dE + c_0[(eps g)(E_0+2 pi) d^alpha E_0 - (eps g)(E_0) d^alpha E_0] + ...`. By
Leibniz with EPS_C8 and Lemma A, `|d^alpha[eps g]| <= C p^4 d^{-3/2}`, so the interior term is
`<= 2 pi C p^4 d^{-3/2}`. Each boundary term is `|(eps g)(E_0)| |d^alpha E_0| <= C p^4 d^{-1/2}
C = C p^4 d^{-1/2} <= C p^4 d^{-3/2}` (as `d <= 1`), using `g = u/(W_f) u^{-3/2} = 1/(W_f u^{1/2}) <=
d^{-1/2}` at the section (`W_f >= 1`) and `|d^alpha E_0| <= C` (bounded: the `psi_0`-part of `dE_0`
is `dE/dpsi = u^{1/2}/W_f <= d^{1/2}`, and the `e_f`-part is `dE/de_f = sin E/u = O(1/d)` times
`d^alpha e_f = O(d)`, so `d^alpha E_0 = O(1)`; it is **not** `O(d^{1/2})`, but the weaker relevant
`d^{-1/2}` follows from `d <= 1`).
So `||d^alpha R_bulk|| <= C p^4 d^{-3/2}`. Note this uses only that `eps` and its derivatives are
`O(p^4)`: it does **not** need `eps` to be `2 pi`-periodic in `E` (only `g`'s periodicity, to move
`Int_0^{2 pi}` to `Int_{E_0}^{E_0+2 pi}`). The periodicity in EPS_C8 is part of note 185's `psi`
argument and is not needed here.

**(b) Endpoint.** Since `h` is `2 pi`-periodic, `R_end = c_0 Int_{E_0+2 pi}^{E_end} h dE =
c_0 Int_0^{delta_E} h(E_0 + s) ds` — an integral over `[0, delta_E]`, the small defect. By
**(PSI_DEF)** `||delta||_{C^8} <= C p^4`; near the endpoints `W_f >= 1` (U_KAPPA), so
`dE/dpsi = u^{1/2}/W_f <= u^{1/2}` and `|delta_E| <= u^{1/2}|delta| <= C p^4 d^{1/2}`. On that
interval `|h| = |(1+eps)g| <= 2 |g| <= 2 (1-e_f cos E) u^{-3/2}`; there `1 - e_f cos E = u/W_f <=
u` (as `W_f >= 1`), so `|h| <= 2 u^{-1/2}`. So `|R_end| <= C p^4 d^{1/2} d^{-1/2} = C p^4`. For the
derivatives use **(LEIBNIZ)** (section 9): the interior term is `<= C p^4 d^{1/2} d^{-3/2} = C p^4
d^{-1}` and each boundary term is `|d^beta h| |d^gamma delta_E| <= C d^{-3/2} C p^4 d^{1/2} = C p^4
d^{-1}`; the extra `d^gamma E_0` hitting `h'` is `<= C d^{-3/2} |delta_E| |d^gamma E_0| <=
C d^{-3/2} p^4 d^{1/2} = C p^4 d^{-1} <= C p^4 d^{-3/2}` (as `|d^gamma E_0| <= C`, bounded). So
`||d^alpha R_end|| <= C p^4 d^{-1} <= C p^4 d^{-3/2}`.

**(c) Assemble.** `R_err = R_bulk + R_end`, so `||d^alpha R_err|| <= C p^4 d^{-3/2}` (`d^{-3/2} >=
d^{-1}`). With `R_main >= c d^{-3/2}` this gives `|d^alpha R_err| <= C p^4 R_main`, and the quotient
rule (chem `the_differentiated_relative_error_is_order_p4_with_no_inverse_d`) gives
`||d^alpha r|| <= C p^4` for `|alpha| <= 8`. **This is (RD1)**. The constants are free of `d`
because `d` enters only through `j = t/d` and through the relative `u^{-3/2} = kappa^{-3/2}
d^{-3/2}`, both used in relative form. It holds for **every** `d in (0,d0]`.

## 5. RD-N: the differentiated error against `Omega_0(t)` is `O(p^4 + p^2 d)` (new)

`Omega_0(D) = Omega_0(t)(t/D)^{3/2}` is **exact**, so `R = R_main(1+r) = 2 pi Omega_0(t)(1+rho_D)
(1+r)` and hence

    r_0 = rho_D + r (1 + rho_D)

exactly (chem `the_centred_error_against_omega_zero_of_t_...`). Now `rho_D = c^{3/2} - 1`,
`c := t/D = 2 I^2 I_inf^2/(I + I_inf) = I_inf^3 (1 + O(p^2 d))` with `I = I_inf + p^2 d j`; so
`c - 1 = O(p^2 d + eta p^2)` (the `eta p^2` is `I_inf^3 - 1`, the `p^2 d` is the `I`-dependence).
Therefore `rho_D = O(p^2(d + eta))` in **value**, and, since `d(t/D)/dt = 2 I_inf^2 p^2 I(I +
2 I_inf)/(I + I_inf)^2 = O(p^2)` and `d(t/D)/dj = d * d(t/D)/dt = O(p^2 d)`,
`d^alpha rho_D = O(p^2 d)` for every `|alpha| >= 1` (chem
`the_conversion_defect_has_j_derivative_order_p2_d`). Combining with `||d^alpha r|| <= C p^4`,

    || d^alpha_{(j,z)} r_0 || <= C (p^4 + p^2 d),     |alpha| >= 1,

and for the value (`|alpha| = 0`) `r_0 = rho_D + r(1 + rho_D)` gives
`|| r_0 ||_{C^0} <= C (p^4 + p^2(d + eta))`: the `p^2 eta` is `I_inf^3 - 1`, present in the value
only. This is the task's `O(p^4 + p^2 d)` (differentiated), with the two pieces identified: `p^4`
is the dynamics (RD1), `p^2 d` is the `j`-derivative of the exact conversion `Omega_0(t) ->
Omega_0(D)`. It has **no** `1/d`. The `p^2 eta` part of the **value** is not a derivative effect;
with the stronger `|E + 1/2| <= d p^2` of the contract the value is `O(p^2 d)` too (chart-split C1).

## 6. The pole question (I2), decided

The round-3 worry was whether a correction `eps` carries a `1/W_f` pole, which would make the
centred error `O(p^4/d)`. In the `E` variable this is decided by the four-factor list of section 3:
`F1`, `F4` have no `W`; `F3 = (1 + p^4 W0^2 k)^{-2}` has no denominator; `F2 = (W_f/W0)^2` is a
ratio of two comparable `W`'s, and `(W0 - W_f)/W_f = O(p^4)` **with all derivatives**, because
`e0 - e_f = O(p^4 d)` and `1/W_f = O(1/d)` (section 3). So **no factor carries a negative power of
`W_f`**: `eps = O(p^4)` in `C^8`, so the centred differentiated error is `O(p^4)` and **not**
`O(p^4/d)`. This settles obligation (1) of H-ROUND3 (line 150) in the physical variable. The
`O(p^4/d)` that round 3 could not rule out is a property of the physical `t_B` chart only (the
`x = p^4 Theta/D` shift of chart-split), not of the dynamics.

## 7. RD3: the section-frame term, the only `d^{-1/2}`

Read input **(FRAME)**. The return time decomposes (r3-k3-twist-frame-term section 1(C)) as
`n0 T - 2 pi = [M(nu0 - Delta phi, e1) - M(nu0, e0)] + Isa - Ie - In`, and the bracket is the
**section-frame term** `slope(nu_sec) (-Delta phi) + (eccentricity part)`, with
`slope = dM/dnu = u2^{3/2}/W_sec^2`, `u2 = 1 - e^2`. The apsidal defect `Delta phi = -delta` is
`O(p^5)` at `C^0` (the lock, h22 (L)) and `O(p^4)` in `C^8` (PSI_DEF).

* **Apocentric section** (`W_sec = 1 - e`): `slope = (1+e)^{3/2}/(1-e)^{1/2}` has size `d^{-1/2}`
  (chem `the_apocentric_section_slope_is_d_to_the_minus_one_half`). The frame term is
  `O(p^4 d^{-1/2})` in `C^8` and `O(p^5 d^{-1/2})` at `C^0`; with `s = sqrt d`, `p^4/s <= p^4/d`
  and `p^5/s <= p^4/d` (chem `..._at_C8`, `..._at_C0`). So the frame term is **below `p^4/d`**, and
  it is the **only** `d^{-1/2}` in the problem.
* **Periapsal section** (`W_sec >= 1`): `slope <= u2^{3/2} = O(d^{3/2})`, and the frame term is
  `O(p^4 d^{3/2})`, far below `p^4/d` (chem `the_periapsal_section_frame_term_is_even_smaller`).
  This is the H6 band, where note 185 puts the section.
* **Where it sits.** The frame term is the `R_end` endpoint integral of section 4(b). Its size
  `O(p^4 d^{-1/2})` (apocentre) is the same object, and it lies inside the `O(p^4 d^{-3/2})` bulk
  bound; relative to `R_main` it is `O(p^4 d)`, negligible. The frame term never contributes an
  order-`p^3` term in the band: the candidate `p^3 d^{-1/2}` of the contract's (C0) is the crude
  `|Omega| <= C_Omega p^3` bound, not a term of the motion (r3-k3-twist-frame-term section 2;
  N185-3 section 8).

## 8. Sharpness (conditional, not proved here)

The bounds are `O(p^4)`, and the question "is `O(p^4)` sharp?" is open in the tree:
r3-k3-twist-chart-split section 6 records "not claimed: that the `O(p^4)` of (a) is sharp". A
candidate leading term exists in [r3-k3-twist-shift-order-p4](r3-k3-twist-shift-order-p4.md): in
the `e0`-centred chart the osculating term `A` cancels and leaves `nu p^4 I_c` with `I_c =
-(3 pi/2) K/((1+u) u^3)`, whose relative value `nu p^4 I_c / J_2(e0) -> -(3/4)(1 + cos phi)^2 nu
p^4` is **nonzero** for `phi != pi`. If that leaf's joins hold, the centred differentiated error is
`Theta(p^4)`, not `o(p^4)`. I do **not** prove this here (it rests on shift-order's J-sym
closed form, checked by quadrature only), so I claim only the upper bound `O(p^4)`.

## 9. LEIBNIZ: differentiation under the integral sign (hand proof)

**Lemma.** Let `a, b: D -> R` be `C^8` on a domain `D subset R^m` with `a < b`, and let
`f = f(x, s)` be `C^8` on `D x [a_min, b_max]`. Then `F(x) = Int_{a(x)}^{b(x)} f(x, s) ds` is
`C^8` on `D`, and for every multi-index `alpha`

    d^alpha F = Int_{a(x)}^{b(x)} d^alpha_x f ds + sum_{beta + gamma = alpha, gamma != 0} binom(alpha, beta) [ d^beta_x f(x, b(x)) d^gamma b - d^beta_x f(x, a(x)) d^gamma a ].

*Proof.* `C^8` of `F` follows from the dominated-convergence/DCT form of differentiating under the
integral, applied inductively: write `F(x) = Phi(x, a(x), b(x))` with
`Phi(x, p, q) = Int_p^q f(x,s) ds`; `Phi` is `C^8` (`d Phi/d q = f(x,q)`, `d Phi/dp = -f(x,p)`,
`d Phi/dx` is the interior integral, all continuous by uniform continuity on the compact
`D x [a_min, b_max]`), and `x -> (x, a(x), b(x))` is `C^8`, so `F` is `C^8`; the chain rule and Faa
di Bruno give exactly the displayed sum (each `d^gamma` for `gamma != 0` hits one endpoint).
QED.

Applied in section 4(b) with `x = (j,z)`, `f = h(E_0(x) + s; x)` (or `h` directly on the periodic
interval): the integrand is `C^8` by EPS_C8 and Lemma A, the endpoints `a = 0`, `b = delta_E` are
`C^8` with `|d^gamma delta_E| <= C p^4 d^{1/2}` (PSI_DEF plus `W_f >= 1`), and `E_0` is `C^8` with
`|d^gamma E_0| <= C` (bounded; see section 4(a)). Since the integrals are over compact intervals and all bounds are
uniform in `d`, the same bound holds for each `d` in `(0,d0]`.

## 10. Sources, and whether read

Read **at source** this pass:

* [note 185](../notes/185-b-shrinking-band.md) sections 2 to 4 (**read** this pass). Source of
  EPS_C8 (its section 4, "the relative error has the same bound through eight derivatives in
  `j,z`"), U_KAPPA (its (3), (4) and "`1 + e_f cos psi` is comparable to `d + 1 + cos psi`, and
  each positive order `j,z` derivative is `O(d)`"), PSI_DEF ("its range differs from a whole turn
  by `O(p^4)` at the terminal endpoint"), and the `1/W_f` derivative count ("every derivative of
  `1/W_f` through order eight is `O(1/W_f)`"). The note is a hand argument; I read it, I did not
  recheck its equations (1) to (4).

Read through leaves (not the notes directly, except 185):

* [r2-g6c-h63-long-period-twist](r2-g6c-h63-long-period-twist.md) steps 3a to 3f, section 2 (the
  mean identity), section 6 (the pole caveat, whose I1 this leaf is). Source of the frozen mean and
  the pole worry.
* [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md) sections 3.2 to 3.5
  (the `F1..F4` list, the `E_bulk`/`E_end` split, SLOW). Its `F1..F4` are section 3.
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md) (b), (c), (e) and
  section 8 (the `delta = -Delta phi`, the `q0 - q_f` and `dpsi/dchi` bounds, the frame-term size).
* [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md) (P) `W = W0(1 + p^4 W0^2 h)`.
* [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md) (the centred/physical dichotomy, the
  `D_B - D = p^4 Theta` shift, the `O(p^4 + p^2(d+eta))` against `Omega_0(t)`).
* [r3-k3-twist-frame-term](r3-k3-twist-frame-term.md) sections 1 to 3 (`FRAME`: the section slope
  and the lock).
* [r3-k3-twist-shift-order-p4](r3-k3-twist-shift-order-p4.md) sections 3 to 5 (the `I_c` candidate
  leading term).
* [H-ROUND3.md](H-ROUND3.md) core k3; [LEAF_B.md](../../LEAF_B.md) H6/H64/H7;
  [r3-k3-twist-leaf-edit-list](r3-k3-twist-leaf-edit-list.md).

Quoted through the leaves, not opened: notes 52, 183, 184, 95, h62, h22. Textbook, not looked up:
Gronwall, Faa di Bruno, the implicit function theorem. **No paper is used; no paper was only
quoted. No float run is used anywhere here.** (The shift-order leaf's mpmath table is cited as its
evidence, not relied on.)

## 11. What is not shown

* `EPS_C8`, `U_KAPPA`, `PSI_DEF`, `FRAME` are reads of note 185 and its leaves, not derived here.
  If any fails, (RD1) or (RD3) fails with it. They are the same four inputs as before, but now I
  read `EPS_C8` and `U_KAPPA` at the source. `EPS_C8`'s size is derived here from `F1..F4`; its
  `C^8`-at-fixed-`psi` and periodicity remain the note's statement.
* `LEIBNIZ` is hand-proved in section 9 but not machine-checked: chemlean has no derivatives or
  integrals.
* The **section re-basing** the task asks for (H41 (B), contract C0, the p0 ledger, h64) is
  *described* (the centred forms are sections 4 to 6) but the parent leaves are **not edited**:
  this file writes only its own two files.
* Sharpness (`Theta(p^4)`) is not proved (section 8).
* No completeness claim: this lemma assumes the setting and inputs above and proves nothing about
  `F`, S, T2 or T3.

## 12. Verdict

**Proved-conditional.** The regularized differentiation (RD0), the counting with the proved
auxiliaries (RD2), the differentiation under the integral (RD1), the second normalisation (RD-N)
and the frame term (RD3) are complete as hand mathematics given `EPS_C8`, `U_KAPPA`, `PSI_DEF`,
`FRAME` and textbook `LEIBNIZ`, and their scalar steps pass chemlean with no false statement. The
exact differentiated twist/return-time error is settled: `O(p^4 + p^2 d)` against `Omega_0(t)`,
`O(p^4)` against the exact prefactor `Omega_0(D)`, both with **no** `1/d` for every `(j,z)`-
derivative through order eight and every `d in (0,d0]`; the `p^2 d` term is the exact derivative of
the prefactor conversion; `O(p^4/d)` is the physical `t_B` chart, valid only for `d >= C0 p^4`. The
only `d^{-1/2}` is the section-frame term, below `p^4/d`. Under the strict closure rule this is
**not** closure: the four inputs are reads, and no second agent has checked the whole argument.

## 13. Checks run

```
uv run chemlean      three_bodies/leaves/h4-k3-twist-regularized-differentiation.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-regularized-differentiation.chem.py
```

Both print: `not finished (24 theorems; resting 5 on sorry, 19 on assumptions)`. No theorem is
false; the 19 rest on their stated hypotheses and the 5 sorries are exactly `EPS_C8`, `U_KAPPA`,
`PSI_DEF`, `FRAME`, `LEIBNIZ`. No float run was made. No file other than the two named was written.

**Second repair round (after the independent verdict).** The two listed repairs are in place and
were re-checked: line 34 carries the corrected `Omega_0(D(t)) = Omega_0(t) (t/D)^(3/2)`, and
sections 4(a), 4(b) and 9 carry the bounded `|d^alpha E_0| <= C` with the boundary chains
`C p^4 d^{-1/2} <= C p^4 d^{-3/2}`. A re-audit of RD0, RD1, RD-N, RD3 and the `F1..F4` reduction
found no further defect. Re-ran `chemlean` and `--sorries`: output unchanged. `uv run ruff check`
on this program reports 25 style-only findings (`E501`, `SIM300`, `I001`) and
`uv run ruff format --check` would reformat it; the sibling `r3-k3` leaves carry the same class of
findings and the repo-wide `ruff` check is not clean, so no formatting was applied to the proof
text.
