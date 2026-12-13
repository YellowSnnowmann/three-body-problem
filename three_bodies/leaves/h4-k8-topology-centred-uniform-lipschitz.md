# h4-k8-topology-centred-uniform-lipschitz: the centred-chart `d`-uniform Lipschitz bound — the one place it can fail

Leaf of core **k8-topology** (round 4), kind new-math. It serves the global route of
[r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md) section 3
step 1 (its Q1/R1), the object its section 6 flags (`ell = c p^12 d^(5/2)`), and the
`k <= 1/100` of [h4-k8-topology-banach-cylinder-homeomorphism](h4-k8-topology-banach-cylinder-homeomorphism.md).
Program: [h4-k8-topology-centred-uniform-lipschitz.chem.py](h4-k8-topology-centred-uniform-lipschitz.chem.py)
(22 theorems; 1 rests on a named `sorry`, 19 on stated assumptions, 2 on nothing).

**Status: proved-conditional, and the reduction is now a single scalar condition.** Earlier
passes of this leaf proved the `T`-row and the `T`-derivative of the `lambda`-row, then found
that the *`lambda`-derivative of the `lambda`-row* is the only row that can fail, and repaired it
with a stability lemma (GS) plus a `lambda`-smallness input (N6) and a rate condition
`b0 > (B + 3/2) a`. This pass **does not repeat that reduction**. It shows:

1. **The lemma is equivalent to one inequality.** Writing `b = f - id = (b_lambda, b_T)`, every
   entry of `Db` except `d_lambda b_lambda` is `O(p^9)` with a `d`-free constant from the already
   proved rows (sections 2 and 3), *including* both `lambda`-derivatives of the `T`-row, which need
   **no** `lambda`-smallness (section 3.4, new). So the lemma holds iff
   `|d_lambda b_lambda| <= C p^9`.
2. **The exact crux.** `d_lambda b_lambda = d_lambda Omega(x,h(x)) + d_y Omega(x,h(x)) d_lambda h(x)`,
   with `d_y Omega = p^13 d^(-3/2)` fixed by the twist input H2. Hence the lemma holds **iff the
   graph's `lambda`-response obeys `d_lambda h <= C p^-4 d^(3/2)`** (section 3.3). On the floor
   `d = exp(-a/p^3)` this is an **exponential** requirement: `d_lambda h <= C p^-4 exp(-(3/2) a/p^3)`.
3. **The refutation is sharpened.** The *trivial* graph bound `d_lambda h <= rho_* = (2C/kappa) p^(N-5)`
   (the `C^6` bound of h41, power-small and `d`-free) is **not enough**: the cross term becomes
   `(2C/kappa) p^(N+8) d^(-3/2)`, which is `p^(N+8) exp((3/2) a/p^3)` at the floor and exceeds every
   fixed power of `p` for every fixed `N` (section 3.3). So the smallness must be in the graph's
   `lambda`-response, not in the graph's size.
4. **The single input.** The lemma reduces to `sigma <= (C kappa / 2) p d^(3/2)`, where `sigma`
   (the **LAM** input of section 6) is the map's own `lambda`-dependence. `sigma` of power-small form
   (H3) fails; `sigma = C eps^(-B) exp(-b0 y)`, `eps = p d` (the previous (N6)) works iff
   `b0 > (B + 3/2) a`; the base-row part of (N6) is supplyable, with loss `d^-5`, by
   [h4-k2-graph-return-comparison](h4-k2-graph-return-comparison.md) Lemma RC (rate `c0 > (13/2) a`).

Nothing here is unconditional: H1, H2, LAM and the graph input J-graph are named sorries or read
joins. `strict_closed = false` (no second agent, inputs open or read). A float run is not used and
is not a proof; nothing here is a number from a run.

## 0. Sources, and whether they were read

"Read" means I opened the file and followed the argument. No external paper was opened for this
leaf; every source is a file in this checkout.

| Source | Status | What it supplies |
|---|---|---|
| [r3-k8-topology-audit-global-extension.md](r3-k8-topology-audit-global-extension.md) sections 3, 6, 7 | **read** | The lemma as the audit's Q1/R1; the `ell = c p^12 d^(5/2)` rescaling; the open item is the `d`-uniform `Lip b < 1` bound (its section 6) |
| [h4-k8-topology-banach-cylinder-homeomorphism.md](h4-k8-topology-banach-cylinder-homeomorphism.md) | **read** | The consumer: `F = id + b` is a homeomorphism of `Z` once `b` is globally `k`-Lipschitz, `k < 1`; its `k <= 1/100` |
| [r3-k8-topology-global-barrier-endpoint.md](r3-k8-topology-global-barrier-endpoint.md) sections 0, 1, 3 | **read** | That the barrier uses `Lip b < 1` **only** through the Banach homeomorphism step; its steps 2 to 4 use connectedness, injectivity and `\|b_T\| <= B` (this is what licences the remark of section 7) |
| [h41-graph-transform-gap.md](h41-graph-transform-gap.md) sections 1 to 6 | **read** | A1 to A6; Lemma A (composition factor `1 + 300 e`), Lemma B (inverse, `\|D phi - I\| <= 2e`); the `C^0` contraction `lambda = 1 - kappa p^5/2`; the graph-size bound `\|h\|_{C^5} <= rho_* = (2C/kappa) p^(N-5)`; the `(4.1)` claim and why it is not `d`-uniform (used below) |
| [h4-k2-graph-j-chart-transform.md](h4-k2-graph-j-chart-transform.md) sections 2 to 4 | **read** | The chart-scale theorem `L <= C0 p^12 d^(5/2)`; `d_j omega_0 ~ p^-3 d^(-3/2)`; the explicit `j`-chart graph `eta kappa^-6 p^-45 d^(-15/2)`: the graph is only small in the **right** chart |
| [r3-k3-twist-chart-split.md](r3-k3-twist-chart-split.md) sections 0 to 3 | **read** | **H2**: `p^3 omega = P(D(t))(1+r)`, `\|r\|_{C^8(j,z)} <= C p^4`, `C` free of `p,d`; the centred/`p^12`/`eps^12` chart dictionary |
| [h4-k2-graph-absolute-graph-error.md](h4-k2-graph-absolute-graph-error.md) sections 1, 3, 4, 7 | **read** | **H4** (the `t`-drift bound, loss `q`, rate `c0`, `C^6` in `(lambda,j,z)`); the `1/d` unit of `j`; the `t/p^12` chart failing A2 as a `d`-uniform statement |
| [h4-k2-graph-return-comparison.md](h4-k2-graph-return-comparison.md) sections 0 to 4 | **read** | Lemma RC: the **base-row** `lambda`-dependence `\|e_1\|_{C^5} <= C p^-6 d^-5 \|R_n\| <= C p^-3 d^(-17/2) exp(-c0/p^3)`, `a < 2 c0/29`; the `lambda`-clock remainder `\|R_n\|_{C^9} <= C p^3 exp(-c0/p^3)` with constants **free of `d`**; the sole input CH-H |
| [r3-k2-graph-nf-chart-bounds-uniform-in-d.md](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) sections 1 to 6 | **read** | **H1** (CH-lambda): the `lambda`-clock normal-form chart, `lambda' = 1`, `x' = f Fhat_n(x)`, `f` free of `lambda`, all `C^9` bounds free of `d`; open there ("not proved anywhere") |
| [note 184](../notes/184-b-polar-band.md) section 3 | **read** | The extended map `x_+ = F(x,y)`, `y_+ = D(T)y + r(x,y)`; `r(x,0) = O_d(p^N)`; the `T = t/p^12` chart; the fast equilibrium `z_*(t)` is `lambda`-independent |
| [note 185](../notes/185-b-shrinking-band.md) sections 3, 4, 5 | **read** | **(N6)**: the map's `lambda`-dependence is `C eps^(-B) exp(-b0/p^3)` in `C^8`, `eps = p d`; the width cutoff `a(B+J+10) < b0` |
| chemlean `docs/specs/language.md` | **read** | The language of the program |

**Joins by reading (no program checks them).** H1, H2, H4, LAM, J-graph (section 1); the chain rule
and Leibniz, Faà di Bruno, the mean value inequality, `d < 1 => d^s` decreasing in `s`, and
`exp`-beats-power (section 8).

**Textbook facts, each proved in two lines from the definitions:** the chain rule and Leibniz; Faà di
Bruno; the mean value inequality; `d < 1 => d^s` is decreasing in `s`; `exp(z) >= z^M/M!` (section 8;
the program's one `sorry`).

## 1. The lemma, precisely, and its inputs

Coordinates. Fix the masses (inner masses unequal, floor one). Let `0 < d <= d0 < 1` and `0 < p < p0`.
Put

    ell = c p^12 d^(5/2),    T = t/ell,    j = t/d,    eps = p d,    y = 1/p^3,

with `c > 0` a mass constant (the centred twist `P(D) = c Omega_0`). The base cylinder is
`Z = S^1_lambda x R_T`; the base map is `f`, its lift `F`, and `b = f - id`.

**(The lemma).** The extended base lift has the form `F(lambda,T) = (lambda,T) + b(lambda,T)`, with
`b(lambda+1,T) = b(lambda,T)`, `sup |b| < infinity`, and

    ||D^m b|| <= C p^9   for 1 <= m <= 6,   C independent of p and d,

on the band `exp(-a/p^3) <= d <= d0`. Consequently `Lip b <= 1/100` after a `d`-free shrink of `p0`
(section 5.3), `|b_T| <= B` finite (section 5.4), and `f = G` on the band `2 <= t/d <= 5`
(section 5.5).

**The inputs.** Each is a named `sorry` or read join.

* **H1 (CH-lambda).** The `lambda`-clock normal-form chart exists on a `d`-free tube, with field
  `lambda' = 1`, `x' = f Fhat_n(x)`, `f` free of `lambda`, all `C^9` bounds free of `d` and `n`, and
  the averaging rate `c0` free of `d`. Source: r3-k2, open there.
* **H2 (centred twist).** On the band `p^3 omega = P(D(t))(1+r)`, `P(D(t)) = c Omega_0(t)`,
  `||r||_{C^8(j,z)} <= C p^4`, `C` free of `p,d`. Source: r3-k3-twist-chart-split (a), conditional on
  the four note-185 readings. Hence `d_z omega = p^-3 P(D) d_z r = O(p d^(-3/2))` in `(j,z)`, and
  `d_y Omega = p^12 d_z Omega = O(p^13 d^(-3/2))` in note 184's normal scaling; the `d`-exponent is
  `-3/2` at every normal order.
* **H3 (d-free remainder, power-small — NOT enough here).** The exact return differs from the model
  by `O(p^N)` in `C^8`, every fixed `N`, constants free of `d`. Source: the obligation "J-normal" of
  h4-k2-graph-absolute-graph-error. Used below only to refute (section 3.3).
* **H4 (drift bound).** The per-circuit change `delta_t` of `t`, as a function of `(lambda,j,z)`,
  obeys `||delta_t||_{C^6} <= K_drift p^-m d^(-(q-1)) exp(-c0 y)`, with `K_drift, m, q, c0` free of
  `d` and `c0 > (q + 3/2) a`. Source: note 185 s3 (C^0), s4 (6) (derivative-accurate, `q` = the
  `d`-power loss; `q = 17/2` at `C^5`).
* **H5 (identification).** On the band the base map `f` of the extended system is the true reduced
  return `G`; on the lift of the whole extended cylinder `b` is continuous, periodic in `lambda`, and
  bounded. Source: R1 of the k8 audit.
* **LAM (the single `lambda`-smallness input). NEW.** Let `sigma := sup` over the input ball, all
  rows, of `|d_lambda F|` and `|d_lambda r|` together with their derivatives through order 6 (the
  `C^6` size of the map's own `lambda`-dependence). This is the quantity the graph transform's
  `lambda`-response is driven by. Equivalently, `sigma` bounds `|d_lambda Omega|` and the whole
  vector `|d_lambda (F, r)|` in `C^6`.
* **J-graph.** The invariant graph `h` (the fixed point `h_inf` of h41) exists with `d`-free `C^6`
  bounds `||h||_{C^6} <= rho_* = (2C/kappa) p^(N-5)` in **h41's chart** `T_{12} = t/p^12` (h41
  proves the `C^5` bound; the `C^6` bound is taken as part of this open input). Source: note 184 s3
  and h41. The centred chart is `T = t/ell = T_{12}/(c d^(5/2))`, so `d_T = c d^(5/2) d_{T_{12}}`
  and every centred `T`-derivative of `h` is smaller by a factor `c d^(5/2)` per order:
  `|d_T^k h| <= (c d^(5/2))^k rho_*`. (The graph is small in the **centred** chart; the
  [j-chart](h4-k2-graph-j-chart-transform.md) is where it is not.)

**The one program `sorry`.** `exp`-beats-every-power (section 8): for `beta > 0`,
`p^-N exp(-beta y) -> 0` as `p -> 0`.

**The one named scalar hypothesis of the assembly** is **LAM-small**: `sigma <= (C kappa / 2) p d^(3/2)`,
where `C` is H2's twist constant and `kappa` the h41 spectral gap (section 6). It is not a restatement
of the conclusion: it is a statement about the gcd of `lambda`-dependence of the map, one line before
the graph enters.

## 2. Rows that are already `d`-free-small

Fix `1 <= m <= 6`. Write the `lambda`-row as `b_lambda = Omega(x,h(x))`, and `b_T = delta_t(x,h(x))/ell`.

### 2.1 The `T`-derivative of the `lambda`-row

Recall `b_lambda = Omega(x,h(x))`, `x = (lambda,T)`. The chain rule gives, for the first `T`-derivative,

    d_T b_lambda = d_T Omega(x,h(x)) + d_y Omega(x,h(x)) . d_T h(x).          (2.1)

**The twist term.** `Omega = omega(t,z_*(t) + normal)` has, through `t`, the derivative bounds of H2
with `d/dT = (ell/d) d/dj`:

    d_T^k Omega = c^k p^(12k-3) d^(3(k-1)/2),   p-exponent 12k-3 >= 9, d-exponent 3(k-1)/2 >= 0.

At `k = 1` this is exactly `c p^9`; the `p^12` chart gives `d^(-(3/2+k))` (the `O_d` of note 184), and
note 185's `eps^12` chart gives `d^(12k-3/2)` (over-rescaled). So `|d_T^k Omega| <= C p^9`, constant
free of `p,d`. (Program: `a_centred_lambda_row_T_derivative`, `b_the_p12_chart_loses_a_power_of_d`,
`c_note185_chart_over_rescales`, `d_first_T_derivative_is_p_nine`.)

**The graph term.** `d_y Omega = O(p^13 d^(-3/2))` (section 3.2), and by J-graph a centred
`T`-derivative of `h` gains `c d^(5/2)` per order. Hence for `k >= 1`

    |d_y Omega . d_T^k h| <= C p^13 d^(-3/2) . (c d^(5/2))^k rho_*
                           = C_k p^(N+8) d^((5k-3)/2) <= C_k p^9,

since `d <= 1`, `N >= 1`, and `(5k-3)/2 >= 1 >= 0`. The higher Faa di Bruno terms (more than one
`y`-derivative of `Omega`, or a mixed `lambda`-`T` block) are treated in section 5.2 and are no larger.
(Program: `d2_lambda_row_T_derivative_graph_term_is_d_free`.)

Combining (2.1) and the two bounds, `|d_T^k b_lambda| <= C p^9` for `1 <= k <= 6`, constant free of
`p,d`.

### 2.2 The `T`-row

`b_T = delta_t/ell`. In `(lambda,j,z)`, `d_lambda^j d_T^k b_T = ell^(k-1) d^(-k) d_lambda^j d_j^k delta_t`,
`d`-exponent `3k/2 - 3/2 - q`, worst at `k = 0`. By H4 the pure `lambda`-derivative is
`C p^(-12-m) exp(-(c0-(q+3/2)a) y) <= C p^9`. (Program: `e_t_row_direct_term_rate_threshold`,
`f_t_row_higher_T_derivatives_gain_powers`.)

### 2.3 The `T`-derivative cross terms of the `lambda`-row

A mixed term with `c >= 1` `T`-derivatives contributes `(ell/d)^c = c^c p^(12c) d^(3c/2)`, `p`-exponent
`>= 12`, `d`-exponent `>= 0`, so no `T`-term of the `lambda`-row exceeds `C p^9`. (Program:
`o_lambda_row_mixed_T_derivatives_stay_d_free`.)

## 3. The crux: the `lambda`-derivative of the `lambda`-row, and the graph term

### 3.1 The exact decomposition

`b_lambda(x) = Omega(x, h(x))`, `x = (lambda,T)`. The chain rule gives

    d_lambda b_lambda = d_lambda Omega(x, h(x)) + d_y Omega(x, h(x)) . d_lambda h(x).        (3.1)

Here `d_lambda Omega` is the map's own `lambda`-dependence of its `lambda`-row (so `|d_lambda Omega| <= sigma`,
by LAM), and `d_y Omega` is the twist's normal derivative. Both terms are exact; no approximation is made
here.

### 3.2 The size of `d_y Omega`

From H2, `omega = p^-3 P(D(t))(1+r(j,z))`, `||r||_{C^8(j,z)} <= C p^4`, so
`d_z omega = p^-3 P(D) d_z r = O(p d^(-3/2))`, and in note 184's normal scaling `y = (disp)/p^12`,

    d_y Omega = p^12 d_z Omega = O(p^13 d^(-3/2)),    d-exponent -3/2 < 0,

at every normal order. (Program: `g_the_normal_derivative_keeps_the_d_exponent_minus_three_halves`;
the A2 chart dichotomy is `s_note184_y_scaling_is_not_d_free` versus `t_note185_y_scaling_is_d_free`.)

### 3.3 The lemma is equivalent to one inequality

Combining (3.1) and 3.2, and using `|d_lambda Omega| <= sigma`:

    d_lambda b_lambda = O(sigma) + p^13 d^(-3/2) . d_lambda h.

Since `d_y Omega` has `d`-exponent `-3/2` at every normal order, the cross term is the only one that can
grow: **given LAM-small** (which makes `|d_lambda Omega| <= sigma <= C p^9` for small `p`),
`d_lambda b_lambda <= C p^9` holds **iff** `d_lambda h <= C p^-4 d^(3/2)`. On the
floor this is `d_lambda h <= C p^-4 exp(-(3/2) a/p^3)` — an **exponential** requirement. (Program:
`i_lambda_row_needs_the_graph_lambda_response`.)

**Refutation of the trivial graph bound.** J-graph gives the `d`-free, power-small bound
`d_lambda h <= rho_* = (2C/kappa) p^(N-5)`. With it the cross term is `(2C/kappa) p^(N+8) d^(-3/2)`, which
at the floor is `(2C/kappa) p^(N+8) exp((3/2) a/p^3)`: this exceeds every fixed power of `p` for every
fixed `N` (the exponential beats every power). So **the `C^6` graph bound of h41, whatever the averaging
order `N`, cannot close the `lambda`-row**: the smallness must be in the graph's `lambda`-response, not in
the graph's size. (Program: `h_trivial_graph_bound_cannot_close_the_lambda_row`.)

### 3.4 The `T`-row's `lambda`-derivative needs no such input (new)

For the `T`-row there is **no** such obstruction, and this is the structural reason the `lambda`-row is
the only one at risk. Write `b_T = delta_t(.,h(.))/ell`; its `lambda`-derivative is
`[d_lambda delta_t + d_y delta_t . d_lambda h]/ell`.

* The direct term is H4's `C^6` bound: `|d_lambda delta_t|/ell <= C p^(-12-m) d^(-(q+3/2)) exp(-c0 y)`,
  `<= C p^9` by H4's rate `c0 > (q+3/2) a`.
* The graph term: `d_y delta_t = p^12 d_z delta_t <= p^12 . ||delta_t||_{C^6}` (H4), and `d_lambda h <= rho_*`
  (J-graph, the **trivial** bound). So `|d_y delta_t . d_lambda h|/ell <= (2CK/kappa c) p^(N-5-m)
  d^(-(q+3/2)) exp(-c0 y)`, `<= C' p^9` by the **same** rate `c0 > (q+3/2) a`.

The reason: the normal derivative of the *drift*, `d_y delta_t = p^12 d_z delta_t`, is bounded by H4's own
norm (which already carries the explicit, small `p^-m d^(-(q-1)) exp(-c0 y)`), and the `1/ell = d^(-5/2) p^-12`
cancels the `p^12` from the normal scaling. So the `T`-row's graph term is `d`-free-small with the **trivial**
graph bound and H4's rate, and needs neither `sigma`-smallness nor GS. The asymmetry is exactly
`d_z delta_t <= ||delta_t||_{C^6}` (small by H4) versus `d_z Omega = p d^(-3/2)` (not small, H2). (Program:
`j_t_row_graph_term_is_d_free_with_the_trivial_graph_bound`.)

## 4. The graph `lambda`-response lemma (GR)

**GR.** Let the extended map satisfy h41's A1 to A6 with `d`-free constants, let `n_F` be its graph
transform, a `C^0` contraction of factor `lambda_n = 1 - kappa p^5/2` on the ball `B = {||h|| <= rho_*}`, and
let `h in B` be its fixed point. Let `sigma` be as in LAM (the map's `lambda`-dependence, all rows, `C^6`).
Then

    ||d_lambda h||_{C^5} <= C_5 (kappa p^5)^(-1) sigma,

with `C_5` depending only on the h41 constants (free of `p, d`).

*Proof.* **Translate algebra.** For real `delta` put `F^delta(x,y) := F(x + delta e_lambda, y) - delta e_lambda`.
Writing `F = (x + Phi_1, D y + r)` and `xi = x + delta e_lambda`,

    F^delta(x,y) = (lambda + Phi_1^lambda(xi,y), T + Phi_1^T(xi,y), D(T) y + r(xi,y)),

because `D(xi_T) = D(T)` and the `lambda`-shift is subtracted. Hence `||F^delta - F||_{C^6} <= C sigma |delta|`:
the `lambda`- and `T`-rows of `F` change by `O(sigma|delta|)` (their `lambda`-dependence is `sigma`), and the
normal row changes by `O(sigma|delta|)` because `r`'s `lambda`-dependence is `sigma` (this is why LAM must
control all rows).

**`h^delta(x) := h(x + delta e_lambda)` is an invariant graph of `F^delta`.** The base part of `F^delta` at
`(x, h^delta(x))` is `f_h(xi) - delta e_lambda`; the invariance equation of `h` at `xi`,
`h(f_h(xi)) = D(T) h(xi) + r(xi, h(xi))`, is exactly the invariance equation of `h^delta` at `x`. (No
graph-transform theorem is invoked for `F^delta`; it is the chain rule.)

**Fixed-point bound in `C^0`.** For small `|delta|`, `F^delta` again satisfies A1 to A6, so `n_{F^delta}` maps
`B` into itself and is a `C^0` contraction with factor `lambda_n` there; `h^delta in B` since
`||h^delta|| = ||h||`. Since `n_F(h) = h` and `n_{F^delta}(h^delta) = h^delta`,

    ||h^delta - h||_0 <= lambda_n ||h^delta - h||_0 + sup_B ||n_{F^delta} - n_F||_0,

so `||h^delta - h||_0 <= (1-lambda_n)^(-1) sup_B ||n_{F^delta} - n_F||_0`. Now `n_F(h) = (D h + r(.,h)) o f_h^(-1)`;
replacing `F` by `F^delta` changes `r(.,h)` by `O(sigma|delta|)` and `f_h` (hence `f_h^(-1)`, by h41 Lemma B
with a `d`-free constant) by `O(sigma|delta|)`, so `sup_B ||n_{F^delta} - n_F||_0 <= C sigma |delta|`. With
`1 - lambda_n = kappa p^5/2`,

    ||h^delta - h||_0 <= (2 C / kappa) p^(-5) sigma |delta|.

Dividing by `|delta|` and letting `delta -> 0` gives `||d_lambda h||_0 <= (2C/kappa) p^(-5) sigma`.

**`C^5`.** The same fixed-point argument carried in `C^5`: `n` is Lipschitz from `(F,h)` to `n_F(h)` in the
`C^5` norm with a constant `C_5` that is `d`-free on `B` (h41's Lemma A gives the composition control in
`C^5` from the `C^6` bounds on `F`; Lemma B the inverse), both `h` and `h^delta` have `C^5` norm `<= rho_*`
(J-graph), and the `C^0` contraction factor `lambda_n` is `d`-free. Iterating the fixed-point equation in
`C^5` gives `||h^delta - h||_{C^5} <= (1-lambda_n)^(-1) C_5 sigma |delta|`, and the limit gives the claim. QED

The factor `(1-lambda_n)^(-1) = 2/(kappa p^5)` is the whole point: the graph's `lambda`-response is the source
`sigma` amplified by the inverse spectral gap. This is the amplification the `j`-chart model of
[h4-k2-graph-j-chart-transform](h4-k2-graph-j-chart-transform.md) exhibits (`d_lambda h = O(eta/(1-D))`).

## 5. Assembly: the threshold, the conclusions

### 5.1 The `lambda`-row

With GR, `d_lambda h <= (2C/kappa) p^-5 sigma`, so (3.1) becomes

    d_lambda b_lambda <= sigma + p^13 d^(-3/2) (2C/kappa) p^-5 sigma = sigma (1 + (2C/kappa) p^8 d^(-3/2)).

For small `p` the second term dominates, so `d_lambda b_lambda <= (3C/kappa) p^8 d^(-3/2) sigma`. This is
`<= C' p^9` **iff `sigma <= (C kappa / 2) p d^(3/2)`** — the named scalar hypothesis **LAM-small** of
section 6. (Program: `k_lambda_row_threshold_on_sigma`.)

### 5.2 All mixed `lambda`-derivatives, `1 <= m <= 6`

`b_lambda = Omega(x,h(x))` where `Omega` is a function of `(x,y) = (lambda,T,y)`; by Faà di Bruno,
`D^m b_lambda` is a sum of terms `d^alpha Omega(x,h(x)) . prod_a D^(beta_a) h` with `alpha` now a
multi-index in `(lambda,T,y)` and `sum |beta_a| + |alpha| = m` (the surviving `x`-derivatives are in
`(lambda,T)`). Each term bounds d-freely as follows.

* If `alpha` contains a `lambda`-index, the factor is `|d^alpha Omega| <= sigma` (LAM), and the other
  factors are the `d`-free bounds on `h` (J-graph) and the `d`-free-small `T`-derivatives (section
  2.1); the term is `C p^9` by LAM-small.
* If `alpha` has no `lambda`-index and no `y`-index, the term is either a pure `T`-derivative of
  `b_lambda` (section 2.1, graph term included) or some `beta_a` carries a `lambda`-index; in the
  latter case that factor is `|D^(beta_a) h| <= C (kappa p^5)^(-1) sigma` (GR in `C^5`, and `h` in
  `C^6`).
* Every remaining factor is a `d`-free bound on `h`, a `T`-derivative of `h` (which by J-graph gains
  `c d^(5/2)` per order), a `d`-free-small `T`-derivative of `Omega` (`<= C p^9`, section 2.1), or a
  `y`-derivative of `Omega`: `d_y^b Omega = O(p^(12b+1) d^(-3/2))`, the same `d`-exponent `-3/2` at
  every `b >= 1` (3.2), so the worst `d`-exponent from a `y`-derivative is at `b = 1`.

The worst term carries one `y`-derivative of `Omega` and one `lambda`-block, value
`p^13 d^(-3/2) (kappa p^5)^(-1) sigma = C kappa^-1 p^8 d^(-3/2) sigma`, the bound of 5.1. Every other
term is at most this: `<= sigma` directly; a larger `b` with a smaller `p`-power at the same
`d`-exponent; a `T`-derivative of `h` with `p^13 d^(-3/2) . d^(5/2) rho_* = C p^(N+8) d <= C p^9`
(section 2.1); or a second `lambda`-block giving an extra `sigma` factor. So `||D^m b_lambda|| <= C p^9`,
`1 <= m <= 6`, `C` free of `p, d`. (Program: `k_lambda_row_threshold_on_sigma` with GR
`l_graph_response_amplification`, and `d2_lambda_row_T_derivative_graph_term_is_d_free` for the `T`-block.)

### 5.3 `Lip b <= 1/100`, `p0` free of `d`

Sections 2, 3.4, 5.2 give `||Db|| <= C p^9` with `C` free of `p,d`. Choose `p0 = (1/(100 C))^(1/9)`, a function
of `C` alone; then `C p^9 <= C p0^9 = 1/100` for `p <= p0`. So `Lip b <= 1/100`. (Program:
`n_lip_b_is_small`, `m_the_choice_of_p_zero_is_d_free`.)

### 5.4 `|b_T| <= B` finite; `sup|b| < infinity`

`|b_T| = |delta_t|/ell <= C p^(-12-m) d^(-(q+3/2)) exp(-c0 y)`, finite for each `(p,d)` on the floor; the
barrier is insensitive to `B` because `T` is unbounded. `|b_lambda| = |Omega| ~ p^-3 d^(-3/2)`, finite, so
`sup|b| < infinity`.

### 5.5 `f = G` on the band `2 <= t/d <= 5`

By H5. The band is `2 d/ell <= T <= 5 d/ell` in the centred variable.

## 6. The single input, and its sources

Everything collapses to **LAM-small**: `sigma <= (C kappa / 2) p d^(3/2)`. The sources:

| source of `sigma` | form | meets LAM-small? |
|---|---|---|
| H3 (power-small remainder) | `C p^N` (d-free) | **no** — `p^N` cannot carry `d^(3/2)`; at the floor `d^(3/2) = exp(-(3/2)a/p^3)` is exponentially small |
| (N6) (note 185 (6), read) | `C eps^(-B) exp(-b0 y)`, `eps = p d` | **iff `b0 > (B + 3/2) a`** (then `p^(8-B) exp(-(b0-(B+3/2)a)y) <= C p^9` by `exp`-beats-power) |
| Lemma RC (base rows only, read) | `C p^-3 d^(-5) exp(-c0/p^3)` | supplies the **base** part of `sigma` under `c0 > (13/2) a`; the **normal** rows' `lambda`-dependence is still needed |

So the honest minimal input is LAM-small for **all** rows. It is exactly the `b0 > (B + 3/2) a` rate of the
previous pass, expressed as one scalar inequality on `sigma`; note 185 section 5's cutoff `a(B+J+10) < b0`
(with `J >= 0`) gives it since `B + J + 10 > B + 3/2`. (Program: `r_note185_cutoff_implies_the_rate`,
`p_H3_power_small_sigma_cannot_close_the_lambda_row`, `q_RC_base_row_loss_is_d_free_small`.)

## 7. A remark: the standard-metric target `C p^9` is stronger than the barrier needs (flagged, not used)

The Banach leaf (and the barrier's input (B)) state `b` globally `k`-Lipschitz, `k < 1`, in the standard
metric, i.e. every entry of `Db` is `<= k`. The barrier uses `Lip b < 1` **only** to invoke Banach; its steps
2 to 4 use connectedness, injectivity and `|b_T| <= B`, none of which sees the metric. Re-running Banach in the
weighted metric `||(u,v)||_w = max(w|u|, |v|)` on the lift (`w > 0`; equivalent to the standard metric, hence
complete, same topology, so all the Banach leaf's steps go through), the contraction constant is
`max(alpha + w beta, gamma/w + epsilon)` with `alpha = |d_lambda b_lambda|`, `beta = |d_T b_lambda|`,
`gamma = |d_lambda b_T|`, `epsilon = |d_T b_T|`. With `beta, gamma, epsilon <= C p^9` (sections 2, 3.4) and
`w = eta/(2 beta)`, this is `< 1` as soon as `alpha < 1 - eta/2`. So the barrier needs only `alpha = O(1)`, not
`alpha <= C p^9`; the essential requirement is still that the cross term `p^13 d^(-3/2) d_lambda h` be
`O(1)`, i.e. `d_lambda h <= C p^-13 d^(3/2)` — the **same** exponential-in-`1/p^3` smallness, with a looser
`p`-power. So the weight only relaxes the `p`-budget; the exponential smallness of `sigma` (the rate condition)
is unchanged. This is recorded as a remark, **not used**: this leaf keeps the task's `C p^9` target.

## 8. What is settled, what is open, and the checks

**Settled (given H1, H2, H4, H5, LAM-small, J-graph).** The lemma: the extended base lift is `F = id + b`
with `b` periodic, bounded, `||D^m b|| <= C p^9` (`1 <= m <= 6`), `C` free of `p,d`; `Lip b <= 1/100` after a
`d`-free shrink of `p0`; a finite `T`-displacement `B`; and `f = G` on the band. **No Jordan, Schoenflies,
invariance of domain, winding number or end-preservation hypothesis is used**: the barrier's input is the global
map of the audit, and its only topology is graph separation. The three structurally new points are (i) the lemma
is **equivalent** to `d_lambda h <= C p^-4 d^(3/2)` (section 3.3); (ii) the `T`-row's `lambda`-derivative is
fine with the **trivial** graph bound and H4's rate, so the `lambda`-row is the unique point of risk
(section 3.4); and (iii) the `T`-derivative of the `lambda`-row's own graph term closes `d`-free, because the
centred chart's `T`-derivative gains `c d^(5/2)` per order over h41's (section 2.1), so it is not a second
obstruction.

**Refutations kept.** (a) The trivial graph bound `rho_*` cannot close the `lambda`-row, for any averaging
order `N` (section 3.3). (b) H1 to H5 with only H3 (power-small) do not give the lemma (section 6, first row).
Both are carried to the parent: the sixth input is LAM-small, not derivable from H1 to H5, and the previous
pass's (N6)+rate is one way to supply it.

**Not settled (named, not hidden).**

* **H1, H2, H4, LAM, J-graph are not derived here.** H1 is the open core of the k2 core ("not proved
  anywhere"); H2 is conditional on four note-185 readings; H4 and J-graph are open obligations; LAM is the map's
  `lambda`-dependence and is the genuine remaining input.
* **The exact rate constants.** LAM-small needs `b0 > (B + 3/2) a` (and the `T`-row needs `c0 > (q + 3/2) a`);
  note 185's cutoff supplies the first. `B, J, b0, q, c0` are not extracted.
* **The `1/W` pole.** Whether a correction in N185-3/4 carries a `1/W` pole is the open question of the k3
  core; if so, H2's `O(p^4)` fails and both rows lose a `d`-power. Not decided here.
* **Strict closure is not met:** no second agent has checked the argument, and H1, H2, H4, LAM, J-graph are
  open or read. `strict_closed = false`.

    uv run chemlean three_bodies/leaves/h4-k8-topology-centred-uniform-lipschitz.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k8-topology-centred-uniform-lipschitz.chem.py

The first prints the two `@main` lines and reports "not finished (22 theorems; resting 1 on sorry, 19 on
assumptions)". The second lists exactly one `sorry`:
`u_exponential_smallness_beats_every_power_of_p`, the textbook `exp(z) >= z^M/M!`, used once to turn
`p^(8-B) exp(-beta y)` into `C p^9` and once for the `T`-row rate. The 19 "on assumptions" are the
`with given(...)` theorems: they check the exponent arithmetic (the centred vs `p^12` vs note-185 chart
exponents, the `d_y Omega` exponent, the `T`-row and `T`-row-graph-term rates, the `lambda`-row's
`T`-derivative graph term `p^(N+8) d^((5k-3)/2)`, the GR amplification, the `lambda`-row threshold on
`sigma`, the refutation `p^(N+8) d^(-3/2)`, the `H3` and `RC` sources), not the real map. **The proof of
record is the hand argument of sections 2 to 6**, complete given the inputs; GR (section 4) is proved in
full.

Hand joins (no program checks them): **H1**, **H2**, **H4**, **H5**, **LAM**, **J-graph**; and the chain
rule/Leibniz, Faà di Bruno, the mean value inequality, `d < 1 => d^s` decreasing, `exp`-beats-power.

No paper is used. I read, in this worktree: LEAF_B.md H/H6/H7, H-ROUND3.md, the audit and the barrier-endpoint
sibling, the Banach sibling, h41, h4-k2-graph-absolute-graph-error, h4-k2-graph-return-comparison,
h4-k2-graph-j-chart-transform, r3-k2-graph-nf-chart-bounds-uniform-in-d, r3-k3-twist-chart-split, note 184
section 3, note 185 sections 3 to 5, and chemlean's `docs/specs/language.md`. I did **not** read Herman's
paper, notes 183/186/187, or the proofs behind the topology facts. Only this file and its program were
written; no round-1/2/3 leaf, other worktree, main checkout, or chemlean was touched; no commit was made.
