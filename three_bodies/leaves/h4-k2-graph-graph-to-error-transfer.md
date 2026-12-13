# h4-k2-graph-graph-to-error-transfer. The graph-to-error transfer: exact decomposition, the no-go, and the conditional transfer

Lemma `h4-k2-graph-graph-to-error-transfer`, kind reduction. It serves core **k2-graph** of
[LEAF_B.md](../../LEAF_B.md) section H, on the H6 range `exp(-a/p^3) <= d <= d0`.
Program: [h4-k2-graph-graph-to-error-transfer.chem.py](h4-k2-graph-graph-to-error-transfer.chem.py).

**Verdict.** The assigned implication — "the `C^5` graph error `h_inf` passes to the chart error
`e = (e1, e2)`, giving `||e||_C1 <= C p^(N-65)` and `||e||_C5 <= C p^(N-65-k)` uniformly in `d`" —
is **false as an implication from the graph-transform data `A1` to `A6` alone** (Theorem 3, a
no-go over the whole affine family, not one witness). It is **true, and proved here, as a
conditional statement** from the restoration estimate `(ERR)` (Theorem 4). The exact decomposition
(Theorem 1) shows what `h_inf` controls and nothing more: the **frequency part** `e_freq`
(Theorem 2, which satisfies the assigned bound on the nose), while the **restoration part**
`e_rest` is the map's own `x`-row at `y = 0`, which `A1` to `A6` and `h_inf` do not determine.
Theorem 5 makes this an **equivalence** (sufficiency and necessity): the obstruction is exactly
the `x`-row restoration, and no smaller statement can remove it.

**Status: the assigned form is refuted; the corrected form is proved-conditional on `(ERR)`, with
no second-agent check.** `strict_closed = false`.

## 0. What this pass adds over the previous one

1. **The transfer is proved as an exact identity, not an estimate (Theorem 1).** `e` splits
   *identically* as `e = e_freq + e_rest`, with `e_freq` the normal-form frequency evaluated on the
   displaced graph and `e_rest` the map's `x`-row remainder at `y = 0` plus a term bounded by
   `||D_y Φ|| · ||h_inf||`. The previous pass wrote the same split but buried the second-order piece
   in `o(1)`; here it is an explicit, controlled term.
2. **The obstruction is an equivalence, not a one-way refutation (Theorem 5).** The previous pass
   exhibited a family with the same graph data and different `e`; here it is shown that the graph
   data fixes `e_freq` and *only* `e_freq`, and that `e` is small iff both parts are. So the
   `x`-row restoration is not merely *a* missing input — it is *the* missing input.
3. **The frequency part meets the assigned bound (Theorem 2).** With the `j`-chart gain the
   frequency part is `||e_freq||_{C^5} <= C p^(N_av-56) <= C p^(N_av-65)`, i.e. the assigned
   `C^5` bound *with `k = 0`*, and `||e_freq||_{C^1} <= C p^(N_av+4)`. So the only failure of the
   assigned bound is in the restoration part.
4. **The dependency picture is nested, not two independent inputs (section 6).** The graph
   transform needs `A5`, which for the real map is `(ERR)`'s `y`-row; the transfer additionally
   needs `(ERR)`'s `x`-row. Hence the node needs the single input `(ERR)` (over the hyperbolicity
   `A2`, `A3`) — the previous pass's "`(GRAPH)` and `(ERR)` independent" is corrected to "`(GRAPH)`
   is a consumer of `(ERR)`'s `y`-row".

## 1. The exact decomposition of the chart error

**Chart.** `U = S^1 x I0`, `I0 = {|j - 7/2| <= 2/5}`, `j = t/d`, `eps = p d`, `ell = eps^12`,
`T = j/ell = t/(d ell)`, base `x = (lambda, T)`, normal `y` in `R^4` (two stable, two unstable
components). The exact section return is

    x+ = F(x,y),        y+ = D(T) y + r(x,y).                                         (1)

The normal form is `M_NF(x,y) = (lambda + omega_NF(j, z_*(j) + ell y), T, D(T) y)`: its `x`-row is
the normal-form frequency `omega_NF`, its `T`-row is `T` (zero `j`-drift), its `y`-row is the same
linear `D(T) y`; the graph `y = 0` is invariant for `M_NF` because `M_NF(x,0) = (lambda +
omega_NF(j, z_*(j)), T, 0)`. Write the **exact remainder** `Phi = (Phi_x, r)` by
`F = F_NF + Phi_x`, i.e. with `Phi_x = F - (lambda + omega_NF(j, z_*(j) + ell y), T)`. The
**model twist** is `omega_0(j) = omega_NF(j, z_*(j)) = M_NF`'s frequency at `y = 0`.

**The graph.** The direct graph transform of
[h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) (the abstract iteration of
[h41-graph-transform-gap](h41-graph-transform-gap.md), hypotheses `A1` to `A6`) gives the exact map
(1) a `C^5` invariant graph

    Gamma = { y = h_inf(x) },     ||h_inf||_{C^5(lambda,T)} <= rho_* = (4C/kappa) eps^(N_av-5),  (2)

with `N_av` the `A5` exponent (`r(x,0) <= C p^(N_av)`). In `(lambda, j)` coordinates
`||h_inf||_{C^5(lambda,j)} <= ell^-5 rho_* = eps^(N_av-65)` (five `j`-derivatives cost `ell^-5`).

**The chart error.** Parametrise `Gamma` by `(lambda, j)`. The exact restricted return is
`G(lambda, j) = (F_1(x, h_inf(x)), ell F_2(x, h_inf(x)))`, and (eq. (19) of
[h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md))

    G(lambda, j) = (lambda + omega_0(j) + e1, j + e2),     e = (e1, e2).              (3)

**Theorem 1 (exact decomposition).** With the notation above, identically

    e1 = e_freq + e_rest,        e2 = ell R_2,                                          (4)
    e_freq(x)  = omega_NF(j, z_*(j) + ell h_inf(x)) - omega_NF(j, z_*(j)),            (4a)
    e_rest(x)  = Phi_{x,1}(x, 0) + Delta_Phi(x),                                       (4b)
    R_2(x)     = Phi_{x,2}(x, 0) + Delta_2(x),                                         (4c)

where `Delta_Phi = Phi_{x,1}(x, h_inf(x)) - Phi_{x,1}(x, 0)` and `Delta_2` likewise, both
controlled by

    |Delta_Phi| + |Delta_2| <= ||D_y Phi_x||_{C^0} . |h_inf|_0  (<= C eps^12 . rho_*).  (5)

*Proof.* Immediate from (1), (3) and `F = F_NF + Phi_x`:
`e1 = F_1(x,h_inf(x)) - (lambda + omega_0(j)) = [omega_NF(j, z_*+ell h_inf) - omega_NF(j,z_*)]
+ Phi_{x,1}(x, h_inf(x))`; split the last term at `y = 0`. For the second row, `F_2 = T +
Phi_{x,2}`, so `e2 = ell F_2 - j = ell(T + Phi_{x,2}) - ell T = ell Phi_{x,2}(x, h_inf(x))`;
split at `y = 0`. The bound (5) is the mean value theorem with `|h_inf|_0 <= 1` and `A2`
(`||D_y Phi_x|| <= ||D(F-id)|| <= C p^9 <= C eps^12` for `p` small — `p^9 <= (pd)^9 = p^9 d^9`,
so `C p^9 <= C eps^9 <= C eps^12` since `eps <= 1`). QED

Theorem 1 is the point: `e_freq` depends on `h_inf` (through `ell h_inf`), while `e_rest` carries
the term `Phi_{x,1}(x, 0)`, the map's `x`-row remainder **at the zero graph**, which (1) and `A1`
to `A6` do **not** constrain.

## 2. What `h_inf` controls: the frequency part

**Theorem 2 (frequency bound, d-free).** Under `A1` to `A6` and (2),

    ||e_freq||_{C^0(lambda,j)} <= C p^(N_av+4) d^(N_av+11/2) <= C p^(N_av+4),          (6)
    ||e_freq||_{C^5(lambda,j)} <= C p^(N_av-56) d^(N_av-109/2) <= C p^(N_av-56)        (7)

for `N_av >= 55`; both are at most the assigned bounds `C p^(N-65)` (for `C^0`) and
`C p^(N-65-k)` with `k = 0` (for `C^5`); the margins are `69` and `9`.

*Proof.* Write `e_freq = int_0^1 d_z omega_NF(j, z_*(j) + s ell h_inf) ds . ell h_inf`. By `D2` of
[h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md), `||d_z omega_NF||_{C^0} <=
C p^-3 d^(-3/2)`, `d`-free up to the displayed power. Then
`||e_freq||_{C^5(lambda,j)} <= C p^-3 d^(-3/2) . ell . ||h_inf||_{C^5(lambda,j)} <= C p^-3
d^(-3/2) . eps^12 . eps^(N_av-65) = C p^(N_av-56) d^(N_av-109/2)`, and `d^(N_av-109/2) <= 1` for
`N_av >= 55` (`d <= 1` and the exponent is positive). The `C^0` case is the same with the `C^0`
bound `||h_inf||_{C^0} <= rho_*`: `C p^-3 d^(-3/2) . eps^12 . eps^(N_av-5) = C p^(N_av+4)
d^(N_av+11/2)`. The margins: `(N_av+4)-(N_av-65) = 69`, `(N_av-56)-(N_av-65) = 9`. QED

So `e_freq` — the only part of `e` the graph transform sees — already satisfies the assigned
`p`-power bound, and is `d`-free (the `j`-chart gain `d_j = d d_t`, `d <= 1`, with no `1/d`). The
previous pass's exponent arithmetic is confirmed and the `d^(N_av-109/2)` factor is exhibited.

## 3. The no-go: `A1` to `A6` and `h_inf` do not determine `e_rest`

The graph transform uses `F` only through (i) the **derivatives** of `F - id` (`A2`, orders 1 to
6) and the **finiteness** of `F - id` (`A1`), and (ii) the `y`-row forcing `r` (`A4`, `A5`). It
constrains the `x`-row's **values** not at all beyond `A1`'s finiteness. The following family makes
this into a no-go.

**Theorem 3 (no-go, affine family).** Let `(D, r, F_0)` satisfy `A1` to `A6` with `r(x,0) = 0`.
For `c = (c_1, c_2)` in `R^2` put `F_c = F_0 + c`. Then:

1. **(same data.)** `(D, r, F_c)` satisfies `A1` to `A6` with the **same** constants `C, kappa,
   N_av, p0`. Indeed `D^k(F_c - id) = D^k(F_0 - id)` for `1 <= k <= 6` (a constant has zero
   derivatives, so `A2` is unchanged), `sup|F_c - (lambda-shift)| = sup|F_0 - (lambda-shift)| +
   |c| < infinity` (`A1` unchanged), and `D, r` are literally the same (`A3` to `A5` unchanged).
2. **(same fixed graph.)** If `r(.,0) = 0` then `h = 0` is a fixed point of the graph map for every
   `c`: `n_s(0) = (D_s 0 + r_s(.,0)) o f_0^-1 = 0` and `n_u(0) = D_u^-1 (0 - r_u(.,0)) = 0`. The
   `C^0` contraction of h41 (`|n(h1)-n(h2)|_0 <= (1-kappa p^5/2)|h1-h2|_0`, which depends on `A2`
   only through `D(F-id)`) holds with the same constant, so by uniqueness `h_inf = 0` exactly.
3. **(arbitrary chart error.)** The restricted return on `Gamma = {y=0}` is `G_c = G_0 + c` in the
   `x`-coordinate, hence `e1 = c_1` and `e2 = ell c_2`, and `||e||_{C^0} = max(|c_1|, ell|c_2|)` is
   as large as we like.

**Consequence.** `A1` to `A6` together with `h_inf` do not determine `e`: two maps with *identical*
`D, r` and identical derivatives of `F - id`, hence the same graph-transform data, have different
`e`. (The transform does use `F`'s values — its finiteness `A1` and the `y`-row `r` — but not the
`x`-row value at `y = 0` on which `e` depends.) Hence **no** estimate proved from `A1` to `A6` and
`h_inf` can bound `||e||`, and (T) is false. The obstruction is structural, not a size effect.

**The clean witness.** `r = 0`, the sibling's `D` (`A3`), `F_0(lambda,T,y) = (lambda +
omega_0(j), T)`. Then `h_inf = 0` and `G = (lambda + omega_0(j) + c_1, j)`, so `e = (c_1, 0)`; at
`c_1 = 1/4`, `||e||_{C^0} = 1/4 > 1/420` (the chart threshold of
[h4-k2-graph-absolute-error-c1](h4-k2-graph-absolute-error-c1.md)) while `h_inf = 0`. The
`1/4 > 1/420` comparison is the airtight evidence; the assigned bound `C p^(N-65)` falls below
`1/4` for small `p` only when `N > 65`, which is the intended regime (`N_av >= J_gr + 65`).

**Why `F_c` is a legitimate member of the class.** The constant `x`-row shift is exactly the
time-one map of a Hamiltonian flow: the λ-shift with `c_2 = 0` is the flow of `H = c_1 T` (so it is
symplectic), and the `T`-shift is the flow of `-c_2 lambda` locally. So `F_c` is not excluded by
area preservation, exactness, zero flux or bounded twist ratio — the same conclusion reached
independently, and by a different model, in
[h4-k2-graph-absolute-error-c1](h4-k2-graph-absolute-error-c1.md) section 4 and
[h4-k2-graph-absolute-graph-error](h4-k2-graph-absolute-graph-error.md) section 1.

**What is machine-checked.** The scalar core: the cancellation in part 1 (`(g_1+c)-(g_2+c) =
g_1-g_2`), the fixed point in part 2, `e1 = c_1` and `1/4 > 1/420` in part 3. The derivative-
invariance of `A2` and the contraction-uniqueness of part 2 are the named `sorry`
`the_constant_shift_preserves_A1_to_A6` (the same step as the previous pass, kept).

## 4. The corrected transfer, given the restoration estimate

The obstruction of section 3 is exactly the term `Phi_{x,1}(x, 0)` of (4b). For the **real** map
that term is not free: it is the `x`-row of the exact-minus-normal-form remainder, which is
exponentially small (D4 of [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md)).

> **(ERR).** The exact remainder `Phi = (Phi_x, r)` has `C^8(x,y)` norm at most
> `C eps^-B exp(-b0/p^3)`, with `B, b0` fixed and free of `d`.

This is the same input the chart half already carries as `(CMP-q)` and `(ERR)`; it is **read**, not
derived here (see section 5). It is the sharpest sibling value: `q = 5/2` of
[h4-k2-graph-exponential-assembly](h4-k2-graph-exponential-assembly.md) (against `17/2` of
[h4-k2-graph-return-comparison](h4-k2-graph-return-comparison.md) and `q = B` of note 185 §4(6)).

**Theorem 4 (conditional transfer).** Assume `(ERR)` and `A1` to `A6`. Fix `Q`. After enlarging
`Q` finitely and choosing `a` small with `a(B + Q + 1) < b0`, the chart error of (3) satisfies,
uniformly in `d` on `exp(-a/p^3) <= d <= d0`,

    ||e||_{C^5(lambda,j)} <= C_Q p^-m exp(-(b0 - (B + m) a)/p^3) <= C p^-m exp(-beta/p^3),  (8)

with `beta = b0 - (B + m) a > 0`; hence `||e||_{C^5} <= C p^(N-65-k)` for small `p` and every fixed
`N, k`.

*Proof.* By `(ERR)` the forcing `r(x,0)` and the remainder `Phi_x(x,0)` are `o(eps^Q)`. Take `A5`
at exponent `N_av = Q`. Then (2) gives `||h_inf||_{C^5(lambda,j)} <= eps^(Q-65)`, and Theorem 2
gives `||e_freq||_{C^5} <= C p^(Q-56)`, which is below any fixed power once `Q` is large. The
restoration part is `|e_rest|_C^5 <= ||Phi_x(.,0)||_{C^5} + C eps^12 rho_* <= C eps^-B exp(-b0/p^3)`
(the second term is smaller than the first by `(ERR)` and `eps <= 1`). On the floor
`d^-B <= exp(B a/p^3)`, so `||e_rest||_{C^5(lambda,j)} <= C exp(-(b0 - B a)/p^3)`; the `C^5` and
coordinate factors contribute at most `p^-m d^-m <= p^-m exp(m a/p^3)`, giving (8). QED

The conclusion (8) is exactly the chart half's input `(CMP-q)` (up to renaming `beta`), which is
what [h4-k2-graph-absolute-error-c1](h4-k2-graph-absolute-error-c1.md) reduces to
`N <= 1/420` and what [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) states as its
(20). No `d`-power survives the rate: the graph conversion (7) is `d`-free, and the fixed integer
`B` of `(ERR)` is absorbed by `c0 > (B+m) a`. **No `d^(-N(d))` loss appears.**

## 5. Sharpness: the obstruction is exactly the `x`-row restoration

**Theorem 5 (equivalence).** For maps of the form (1) with `A1` to `A6`, on the H6 range:

1. **(sufficiency.)** If `(ERR)` holds then `e` is exponentially small, `d`-free (Theorem 4).
2. **(necessity.)** If `e` is exponentially small and `d`-free on the floor, then both (a) `A5` for
   the real map is exponential (equivalently `h_inf` is beyond every power, so `e_freq` is
   exponentially small), and (b) the `x`-row remainder `Phi_{x,1}(.,0)` is exponentially small.
   For (a): `e_freq` is a nonzero multiple of `h_inf` wherever `d_z omega_NF != 0` (`D2` shows
   `d_z omega_NF` is `p^-3 d^(-3/2)` times a nonvanishing rate), so `h_inf` small forces `e_freq`
   small and conversely `h_inf` is recovered from `e_freq` up to the O(`h_inf^2`) term. For (b):
   `e_rest = Phi_{x,1}(.,0) + O(eps^12 rho_*)` by (4b), (5), and the second term is smaller.

*Proof.* Part 1 is Theorem 4. Part 2(b): from (4b) `Phi_{x,1}(.,0) = e_rest - Delta_Phi`, and
`|Delta_Phi| <= C eps^12 rho_* <= C eps^12` while, if `e` is exponentially small, `e_rest` is too;
so `Phi_{x,1}(.,0)` is exponentially small. Part 2(a): `e_freq` is a function of `h_inf` alone
(Theorem 1), and by `D2` it is `d_z omega_NF(x) . ell h_inf + O((ell h_inf)^2)`, with the leading
coefficient nonvanishing; so `h_inf` is small iff `e_freq` is. QED

**Consequence (the graph data fixes exactly `e_freq`).** Theorem 3 gives the other direction of
"only": `A1` to `A6` together with `h_inf` determine `e_freq` and leave `e_rest` free. So
the class of maps with given graph-transform data is exactly parametrised (to the extent `e`
matters) by `e_rest`, and the map does not determine `e_rest` from its graph. The obstruction is
*tight*: there is no smaller missing input.

## 6. Consequences for the parent, and the honest dependency picture

1. **`(GRAPH)` does not imply `(ERR)`, but is not independent of it either.** The graph transform
   needs `A5`; for the real map, `r(x,0) <= C p^N` for every `N` holds **because** the forcing is
   `(ERR)`'s `y`-row. So `(GRAPH) subset (A2, A3 gaps) + (ERR)'s y-row`. The transfer additionally
   needs `(ERR)`'s `x`-row. The node therefore needs the single input `(ERR)` (together with the
   hyperbolicity `A2`, `A3` from the normal-form data `D1`, `D3`). This corrects the previous pass's
   "`(GRAPH)` and `(ERR)` are independent inputs": the honest picture is nested, and no *new* gap
   is created.
2. **`S4(EXCL)`/`H6` is not closed by the graph transform** (as
   [H-ROUND3](H-ROUND3.md) k2 and [CORE-H-k2-graph](CORE-H-k2-graph.md) already record). The
   absolute `C^1` route ([h4-k2-graph-absolute-error-c1](h4-k2-graph-absolute-error-c1.md)) takes
   `(CMP-q)` as its input; that input is `(ERR)` and is open (its analytic primitives are
   `CH-lambda`, `P-HAM`, `ROWS`).
3. **No `d^(-N(d))` loss, so the task's fallback does not apply.** The graph conversion (7) is
   `d`-free (the `j`-chart gain), and the only `d`-loss is the fixed integer `B` of `(ERR)`,
   absorbed by the strict rate `b0 > (B+m) a`, which the H6 cutoff `a = b0/N_H`, `N_H = B + J + 11`
   meets. This agrees with the only-mechanism lemma of
   [h4-k2-graph-uniformity-decision](h4-k2-graph-uniformity-decision.md) section 4. So `S4` keeps
   its fixed-power form; the floor's role is the rate condition.
4. **The obstruction is a scale obstruction, not a `d`-power.** Every component of `e` is small;
   the question is only whether it is small at the exponential scale the floor twist forces. The
   graph gives `e_freq` at whatever scale `A5` supplies; `e_rest` is a free `O(1)` for a general
   `A1` to `A6` map. The lemma is not repairable by a better graph estimate; it is repairable only
   by adding `(ERR)`, which Theorem 4 already assumes.

## 7. What is not shown

* The direct graph transform (2) and its contraction constants: hand functional analysis in
  [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md); only the exponent arithmetic is
  checked here.
* The no-go's `A1` to `A6` invariance (`the_constant_shift_preserves_A1_to_A6`) and the fixed-point
  computation: a hand proof in section 3; a named `sorry` in the program.
* `(ERR)`, `D2`, `A5`-as-`D4` (`J-ERR`, `J-D2`, `J-A5`): read from the siblings, not re-derived.
  The conditional transfer (Theorem 4) is conditional on them. In particular [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md)'s
  own program exits 1 at line 127 (`cannot show p^65 - p^65 d^65 >= 0`), a chemlean step; I did not
  edit it.
* A second-agent check of this whole argument. Under the strict rule, that alone prevents closure.

## 8. Sources and read status

Read in this worktree:

* [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7; [H-README.md](H-README.md) all;
  [H-ROUND2.md](H-ROUND2.md) k2 and G2/G3; [H-ROUND3.md](H-ROUND3.md) k2;
  [CORE-H-k2-graph.md](CORE-H-k2-graph.md) all. **Read.**
* [h41-graph-transform-gap.md](h41-graph-transform-gap.md) all and its program. **Read.** Its
  abstract iteration, hypotheses `A1` to `A6`, Lemmas A and B, and its section 6 exponent `N-65`.
* [h4-k2-graph-graph-transform.md](h4-k2-graph-graph-transform.md) all and its program. **Read.**
  §1 data `D1` to `D4`, §2 `A1` to `A6` in the `eps^12` chart, §4 (15) to (17), §5 the
  identification (19)-(20).
* [h4-k2-graph-absolute-error-c1.md](h4-k2-graph-absolute-error-c1.md) all and its program.
  **Read.** Lemma A (the cutoff `N_H > q`), Lemma U (the power is useless), Lemma O (the exact
  obstruction model). Its own §4 model is an independent confirmation of Theorem 3.
* [h4-k2-graph-absolute-graph-error.md](h4-k2-graph-absolute-graph-error.md) header and §1.
  **Read in part.** Its refutation "avoid exponential smallness is false as posed" (the `j = t/d`
  unit loss) matches section 4.
* [r3-k2-graph-hyperbolic-m-ends-d-range-check.md](r3-k2-graph-hyperbolic-m-ends-d-range-check.md)
  all and its program. **Read.** Requirement R (`||e||_C5 <= K exp(-beta/p^3)`, `beta > 6a`) and
  the `j`-chart gain (its §3, item 2).
* [h4-k2-graph-j-chart-transform.md](h4-k2-graph-j-chart-transform.md) all. **Read.** The refutation
  of the literal `j` chart (A2 fails) and the corrected-route discussion; used for the chart
  conventions (J2).
* [h4-k2-graph-uniformity-decision.md](h4-k2-graph-uniformity-decision.md) header, §0, §1.
  **Read in part.** The trichotomy (A)/(B)/(C), branch (A), and the impossibility of branch (B).
* [h4-k2-graph-centered-twist.md](h4-k2-graph-centered-twist.md) header and §0. **Read in part.**
  The source of `D1` to `D4` and of `ROWS` = J1.

Quoted, not read: notes 183, 184, 185, 186, 187 — read *through* the leaves above, not re-read
from the notes. No paper is used; Neishtadt, Arnold-Kozlov-Neishtadt, Hirsch-Pugh-Shub and
Fenichel are **not read and not cited as proof**.

## 9. Joins that no program checks

* **J-decomp.** Theorem 1's identity and the bound (5): hand chain rule and mean value theorem.
* **J-D2.** `d_z omega_NF = O(p^-3 d^(-3/2))`, read from `D2` of the graph-transform leaf; used
  only for `e_freq`.
* **J-graph.** The direct graph transform has a `C^5` invariant graph with `||h_inf||_{C^5} <=
  rho_* = (4C/kappa) eps^(N_av-5)`; hand functional analysis in the sibling.
* **J-no-go.** The `A1` to `A6` invariance and the fixed-point computation of Theorem 3; a hand
  proof in section 3, a named `sorry` in the program.
* **J-ERR.** The restoration estimate `(ERR)` (both rows), read from the siblings, open there.
* **J-A5.** For the real map, `A5` at arbitrary order is `D4`'s `y`-row forcing
  `r(x,0) <= C eps^-B exp(-b0/p^3)`; so the graph half consumes the exponential rather than
  supplying it (section 6). Read, not re-derived.
* **J-flux.** Area preservation and zero flux do not exclude `F_c` (section 3); a hand argument from
  the Hamiltonian `H = c_1 T`.
* **J-textbook.** Faa di Bruno, the inverse function theorem, the mean value theorem,
  Arzela-Ascoli, and "exp beats every fixed power", from memory.

## 10. Checks

    uv run chemlean three_bodies/leaves/h4-k2-graph-graph-to-error-transfer.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-graph-to-error-transfer.chem.py
    uv run ruff check three_bodies/leaves/h4-k2-graph-graph-to-error-transfer.chem.py
    uv run ruff format --check three_bodies/leaves/h4-k2-graph-graph-to-error-transfer.chem.py

The exact outputs are recorded with this revision.

* `uv run chemlean <file>` -> `three_bodies/leaves/h4-k2-graph-graph-to-error-transfer.chem.py:
  not finished (30 theorems; resting 6 on sorry, 12 on assumptions)`, exit 0.
* `uv run chemlean --sorries <file>` -> the same summary line, then the four named `sorry`
  theorems and their dependents: `the_constant_shift_preserves_A1_to_A6` (waiting for
  `the_graph_error_does_not_bound_the_chart_error`), and `the_normal_form_z_derivative_is_D2`,
  `the_restoration_estimate_is_ERR`, `the_graph_transform_gives_only_the_graph_displacement`
  (all waiting for `the_corrected_transfer_holds_given_the_named_inputs`). Exit 0.
* `uv run ruff check <file>` -> `All checks passed!`; `uv run ruff format --check <file>` ->
  `1 file already formatted`.

The program checks the `j`-chart gain, the
`eps^12` conversion, the frequency exponents (`N+4`, `N-56`, `N-65`, the d-exponents, the margins
`69` and `9`); the no-go's cancellation, the fixed graph, `e1 = c_1` and `1/4 > 1/420`; the
restoration term of Theorem 1 and the smallness of `Delta_Phi`; the transfer's rate condition
`beta > 0` iff `N_H > q`, and Lemma U's "power is useless". It does not check derivatives,
functional analysis or dynamics. No float run is used as proof. Full-repository `ruff`, `pytest`
and `general_theorem --sorries` belong to the final judge.
