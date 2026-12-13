# h4-k8-topology-centred-global-lipschitz: the centred-chart, d-uniform Lipschitz bound on the extended base lift

Leaf of core **k8-topology** (round 4), kind new-math, tractability 2/5. It serves
the global route of
[r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)
section 3 step 1 (its Q1/R1), the same object as
[h4-k8-topology-banach-cylinder-homeomorphism](h4-k8-topology-banach-cylinder-homeomorphism.md)
section 6 consumes, and H41 itself (its A1, A2). Program:
[h4-k8-topology-centred-global-lipschitz.chem.py](h4-k8-topology-centred-global-lipschitz.chem.py)
(15 theorems; 1 rests on a named `sorry`, 14 on stated assumptions).

**Status: proved-conditional.** Sections 3 to 6 are a complete proof of the
lemma from the five named inputs H1 to H5 of section 1. Every step of the
assembly is shown; the exponent bookkeeping is checked in the program. The five
inputs are a named `sorry` (H1), read joins of note 185 (H2), and open
obligations of the k2/k3 audits (H3, H4, H5); **none is derived here**. Under the
repo's strict rule this is therefore **not closure**: `strict_closed = false`.
The one remaining analytic `sorry` a scalar program cannot state is
`exp`-beats-every-power (section 5).

**What the lemma settles, if H1 to H5 hold.** The centred chart `T = t/ell`,
`ell = c p^12 d^(5/2)`, turns the twist cross term into `O(p^9)` **with a d-free
constant** at every derivative order `1` to `6` (section 3), and the t-drift into
`O(p^9)` provided its rate beats the loss (section 5). So the base lift is
`F = id + b` with `Lip b <= 1/100` after a d-free shrink of `p0` (section 6).
Then the global barrier of
[h4-k8-topology-global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md)
applies with no Jordan extension and no extra end-preservation hypothesis: its
input (B) is exactly this lemma's conclusion. That is the point of the leaf.

A float run is not used and is not a proof. Nothing here is a number from a run.

## 0. Sources, and whether they were read

"Read" means I opened the file and followed the argument. No external paper was
opened for this leaf; every "source" is a file in this checkout. Herman's theorem
and its proof are **not read** and are not used here.

| Source | Status | What it supplies |
|---|---|---|
| [r3-k8-topology-audit-global-extension.md](r3-k8-topology-audit-global-extension.md) sections 3, 6, 7, 8 | **read** | The statement of this lemma as its Q1/R1; the diagnosis that the open item is the d-uniform `Lip b < 1` bound; the `ell = c p^12 d^(5/2)` rescaling it proposes |
| [h41-graph-transform-gap.md](h41-graph-transform-gap.md) sections 1, 4, 7 | **read** | A1, A2 (the form of `F`, the `C p^9` derivative bound); Lemma B (`e <= 1/100`); why `sup|b|` finite is all A1 needs |
| [r3-k2-graph-nf-chart-bounds-uniform-in-d.md](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) sections 1 to 5 | **read** | **H1** (CH-lambda): the lambda-clock normal-form chart with d-free C^9 bounds and rate `c0` free of `d`. Its own status: proved-*conditional* on CH-lambda, "not proved anywhere" |
| [r3-k3-twist-chart-split.md](r3-k3-twist-chart-split.md) sections 1 to 3 | **read** | **H2** (centred twist): `p^3 omega = P(D(t))(1+r)`, `\|\|r\|\|_{C^8(j,z)} <= C p^4`, `C` free of `p,d`; the sign and one-letter of `Omega_0'` |
| [h4-k2-graph-absolute-graph-error.md](h4-k2-graph-absolute-graph-error.md) sections 3, 4, 7 | **read** | **H3** (d-free normal-form remainder, its "J-normal"); **H4** (the t-drift "H-drift" with d-power loss `q` and rate `c0`); the exact `T = t/p^12` vs rescaled-chart exponent comparison (its Props 2, 3) |
| [r3-k2-graph-exp-small-drift-in-nf-chart.md](r3-k2-graph-exp-small-drift-in-nf-chart.md) sections 2 to 6 | **read** | H4 in its `e2 = delta_t/d` form; the "no `j`-drift" input E2; the patching of the `theta = 0` and `theta = pi` sections (its section 6) |
| [note 184](../notes/184-b-polar-band.md) section 3, and its section 1 last paragraph | **read** | The exact return `x+ = F(x,y)`, `y+ = D(T)y + r`, the `T = t/p^12` chart, the statement (with `O_d` constants) that `F - id` has derivatives `O_d(p^9)` and `r(x,0) = O_d(p^N)`; the extension outside the band |
| [note 185](../notes/185-b-shrinking-band.md) sections 3, 4, 5 (quoted through the two r3 leaves above) | **quoted, not re-read** | The centre of the twist (`(5)`, `p^3 omega = P(D)(1+r)` with `O(p^4)`), the drift `(6)` (`C p^-5 exp(-b0/p^3)` per circuit), the width cutoff `a(B+J+10) < b0`. Nothing here rests on it beyond the two read leaves |
| [h43-herman-normal-form.md](h43-herman-normal-form.md) sections 4, 6 | **read** | The `(lambda, r)` shear form and the count of section 6 ("p^-3 is paid once"), which is why the centred chart is the right rescaling |
| [h4-k8-topology-banach-cylinder-homeomorphism.md](h4-k8-topology-banach-cylinder-homeomorphism.md) | **read** | The consumer: `F = id + b` is a homeomorphism of `Z` once `Lip b < 1`; its `k <= 1/100` is this leaf's `Lip b <= 1/100` |

**Joins by reading (no program checks them).** These are H1 to H5 of section 1.

**Textbook facts used, each proved in two lines from the definitions, none quoted
from a paper:** the chain rule and Leibniz (section 3, 5); the mean value
inequality; `exp(z) >= z^m/m!` (section 5; this is the program's one `sorry`);
`d < 1 => d^s` is decreasing in the exponent `s` (section 3).

## 1. The lemma, precisely, and its inputs

Coordinates. Fix the masses (inner masses unequal, floor one). Let `d` be the band
parameter, `0 < d <= d0` with `d0 < 1`, and `0 < p < p0`. Put

    ell = c p^12 d^(5/2),      T = t / ell,      j = t / d,

with `c > 0` a fixed combination of the masses (the constant of the centred twist
`Omega_0`; `c = (3/2) K (rho/2)^(3/2) / 1` up to a fixed factor). The base
cylinder is `Z = S^1_lambda x R_T`; the base map is `f`, its lift is
`F : R^2 -> R^2`.

**(The lemma).** The extended base lift has the form

    F(lambda, T) = (lambda, T) + b(lambda, T),     b = (b_lambda, b_T),

with `b(lambda + 1, T) = b(lambda, T)` (periodicity), `sup |b| < infinity`, and

    ||D^m b|| <= C p^9   for  1 <= m <= 6,     C independent of p and d,

on the whole range `exp(-a/p^3) <= d <= d0`. Consequently `Lip b <= 1/100` after
shrinking `p0` to a value independent of `d` (section 6.1), the `T`-displacement
obeys `|b_T| <= B` for a finite `B` (section 6.2), and `f = G` on the working
band `2 <= t/d <= 5` (section 6.3).

**The five inputs.** Each is a named `sorry` or read join; the program lists them.

* **H1 (CH-lambda).** In the lambda clock the holomorphic chart exists on a
  `d`-free tube around the real band, with the field `lambda' = 1`, the slow field
  `x' = f Fhat_n(x)`, `f` free of `lambda`, `|f| <= C_f p^3`, all C^9 bounds free
  of `d` and of `n`. Source: r3-k2-graph-nf-chart-bounds-uniform-in-d, its
  Theorem A and Corollary B (open there; "not proved anywhere").
* **H2 (centred twist).** On the band, `p^3 omega = P(D(t))(1+r)` with
  `P(D(t)) = c Omega_0(t)`, `Omega_0(t) = K(rho/2t)^(3/2)`, and
  `||r||_{C^8(j,z)} <= C p^4` with `C` free of `p` and `d`. Source:
  r3-k3-twist-chart-split section 1(a), conditional on the four note-185 readings
  N185-3, N185-4, U-A, CHG.
* **H3 (d-free remainder).** The exact section return differs from the model
  `(lambda + omega(t,z), t, Z(t,z))` by `O(p^N)` in `C^8` for every fixed `N`,
  **with constants free of `d`**. Source: the obligation "J-normal" of
  h4-k2-graph-absolute-graph-error (note 184 section 3 states it with `O_d`; the
  d-free form is the obligation).
* **H4 (drift bound).** The per-circuit change `delta_t` of `t`, as a function of
  `(lambda, j, z)`, obeys `||delta_t||_{C^6(lambda,j,z)} <= K_drift p^-m d^{-(q-1)}
  exp(-c0 y)`, with `K_drift, m, q, c0` free of `d`, `y = 1/p^3`, and
  `c0 > (q + 3/2) a`. Source: note 185 section 3 (`C^0`) and section 4 (6)
  (derivative-accurate, `q` = the d-power loss); the leaf's H-drift. The value of
  `q` is not fixed there (`1 <= q <= B`, working value `q = 17/2` at `C^5`).
* **H5 (identification).** On the working band the base map `f` of the extended
  system is the true reduced return `G`; on the lift of the whole extended
  cylinder `b` is continuous, periodic in `lambda`, and bounded. Source: R1 of
  r3-k8-topology-audit-global-extension (h41 A1; h43 5(i); h44 S4).

**The one program `sorry`.** `exp`-beats-every-power (section 5): for `beta > 0`,
`p^-N exp(-beta y) -> 0` as `p -> 0`. Used once, to turn the drift bound into
`O(p^9)`.

## 2. Why the centred chart, and the two chart failures

Note 184 section 3 uses the chart `T_184 = t/p^12`. The base map's `lambda`-row
contains the twist `omega(t) ~ p^-3 Omega_0(t)`, with `Omega_0(t) ~ (t)^(-3/2)`.
On the band `t ~ d`, so `Omega_0 ~ d^(-3/2)`. In the `j = t/d` chart
`omega^(k)(j) = O(p^-3 d^(-3/2))` for every `k` (each `j`-derivative is `d` times
a `t`-derivative, and `t` enters only through `D(t)`; H2).

* **In the `p^12` chart** `d/dT_184 = (p^12/d) d/dj`, so
  `d^k/dT_184^k omega = (p^12/d)^k p^-3 d^(-3/2) = p^(12k-3) d^(-(3/2+k))`. The
  `p`-exponent is `>= 9`, but the `d`-exponent `-(3/2+k)` is **negative** for
  every `k >= 1`: the derivative grows like a power of `1/d`. At
  `d = exp(-a/p^3)` it is at least `c p^9 exp((3/2+k) a/p^3)`, which beats `C p^9`
  for every `d`-free `C`. So **A2 of h41 fails as a d-uniform statement in the
  `p^12` chart**; the `O_d` of note 184 is exactly this `d^(-(3/2+k))`, not slack.
  (Program: `b_the_physical_chart_loses_a_power_of_d`,
  `b_the_physical_chart_beats_p_nine_with_a_d_power`; the same is
  h4-k2-graph-absolute-graph-error Prop. 2.)
* **In the centred chart** `d/dT = (ell/d) d/dj` with `ell/d = c p^12 d^(3/2)`, so
  `d^k/dT^k omega = c^k p^(12k) d^(3k/2) p^-3 d^(-3/2) = c^k p^(12k-3) d^(3(k-1)/2)`.
  The `p`-exponent is `>= 9`; the `d`-exponent `3(k-1)/2` is **`>= 0`** for every
  `k >= 1`, and `= 0` exactly at `k = 1`. So every derivative is `O(p^9)` with a
  d-free constant, and the first is exactly `c p^9`. This is the "absorb the
  `d^(-5/2)` lambda-row loss rather than hide it in `C_R(d)`". (Program:
  `a_the_centred_chart_twist_exponents`,
  `a_the_centred_chart_first_derivative_is_exactly_p_nine`,
  `a_the_centred_chart_derivatives_stay_d_free`.)
* **Note 185's chart** `T' = j eps^-12`, `eps = p d`, is the other d-free choice:
  `d^k/dT'^k omega = eps^(12k) p^-3 d^(-3/2) = p^(12k-3) d^(12k-3/2)`, with
  `d`-exponent `12k - 3/2 > 0` for all `k >= 1` (program
  `c_note185_chart_is_d_free_too`). It over-rescales: at `k = 1` the result is
  `O(p^9 d^(21/2))`, far below `C p^9`. The centred chart is the *minimal* one
  (`d`-exponent `0` at `k = 1`), which is why the task proposes it. Both give the
  lemma; the centred chart keeps the constants tight.

## 3. The lambda row

Write `b_lambda = omega = omega_m(t) + omega_e(lambda, t)`, where `omega_m` is the
model twist (λ-independent, H2) and `omega_e = O(p^N)` is the exact remainder
(H3). Fix `1 <= m <= 6`.

**Pure `lambda`-derivatives, `j >= 1`.** `d_lambda^j d_T^k b_lambda = ell^k
d_lambda^j d_t^k omega_e = ell^k O(p^N)`, by H3. Since `ell^k <= 1` and `N >= 9`,
this is `<= C p^9`, `C` free of `d`. (The `lambda`-derivatives of the model
vanish, `omega_m` being `lambda`-independent.)

**Pure `T`-derivatives, `k >= 1`.** By H2 and the `j`-chart bound
`omega_m^(k)(j) = O(p^-3 d^(-3/2))`,
`d_T^k b_lambda = ell^k d_t^k omega = c^k p^(12k-3) d^(3(k-1)/2) + ell^k O(p^N)`.
The first term is `<= p^9` for `k = 1` (equality) and `<= p^(12k-3) <= p^21 <= p^9`
for `k >= 2` (as `d <= 1`); the second is `<= p^(12k+N) <= p^9`. So
`|d_T^k b_lambda| <= C p^9`, `C` free of `p, d`.

Hence all `D^m b_lambda`, `1 <= m <= 6`, are `<= C p^9`, `C` free of `p, d`.
(Program: `a_the_centred_chart_twist_exponents`,
`a_the_centred_chart_derivatives_stay_d_free`, `d_the_twist_higher_T_derivatives_are_smaller`.)

**Both section patches.** The estimate above holds at the `theta = 0` patch; at
the `theta = pi` patch the same H2 bound holds with the same `P(D(t))` and a
mass-only factor (the section factor `(k.N)^2 = l^2` is identical at alignment
and opposition; r3-k3-twist-action-interface-verification section 9). The two
patches patch with a d-free factor (J-patch of h4-k2-graph-absolute-graph-error;
exp-small-drift section 6). So `C = max(C_{theta=0}, C_{theta=pi})` is d-free and
the bound is uniform over the patch. The remainder `omega_e` is `O(p^N)` d-free on
both patches by H3.

## 4. The T row, and the rate condition

Write `b_T = delta_t / ell`, where `delta_t = tau(lambda, t)` is the per-circuit
`t`-increment (H4). Fix `j >= 0`, `k >= 0` with `1 <= j + k <= 6`.

**The chart change.** In `(lambda, j, z)` the drift is bounded in `C^6` by H4;
`j = t/d` gives `d/dj = d · d/dt`, i.e. `d_t = d^-1 d_j`; and `T = dj/ell` gives
`d/dT = (ell/d) d/dj`. So

    d_lambda^j d_T^k b_T = ell^(k-1) d^(-k) · d_lambda^j d_j^k delta_t,     (k >= 0),

with the convention `ell^(-1)` for `k = 0`. By H4,

    |d_lambda^j d_T^k b_T| <= ell^(k-1) d^(-k) K_drift p^-m d^(-(q-1)) exp(-c0 y)
                           = C_k p^(12(k-1)-m) d^(3k/2 - 3/2 - q) exp(-c0 y).

**The `d`-exponent.** `3k/2 - 3/2 - q`. For `k = 0` it is `-3/2 - q`; for
`k >= 1` it is `>= -q` (program
`e_the_t_row_higher_derivatives_gain_powers_of_ell_over_d`: `3k/2 - 3/2 >= 0`).
Since `d < 1`, a larger `d`-exponent is a smaller value, so the worst case is
`k = 0`.

**The rate.** On `d >= exp(-a y)`, `d^(-(3/2+q)) <= exp((3/2+q) a y)`. With
`k = 0`,

    |d_lambda^j b_T| <= C p^(-12-m) exp(-(c0 - (q + 3/2) a) y).

By H4, `c0 > (q + 3/2) a`, so `beta := c0 - (q + 3/2) a > 0`. By `exp`-beats-power
(the program `sorry`), `p^(-12-m) exp(-beta y) -> 0` as `p -> 0`; in particular it
is `<= C' p^9` for `p` small. So

    |d_lambda^j d_T^k b_T| <= C' p^9,     C' free of p and d,   (all j + k, 1 <= j+k <= 6).

The pure `T`-derivatives (`k >= 1`, `j = 0`) need only `c0 > q a`, which H4 gives
(`q + 3/2 > q`, the program `e_the_t_row_T_derivative_needs_the_rate_above_q`).
So the lambda-derivative threshold `c0 > (q + 3/2) a` dominates, and it is exactly
the program `e_the_t_row_lambda_derivative_needs_the_rate_above_q_plus_three_halves`.

Hence all `D^m b_T`, `1 <= m <= 6`, are `<= C p^9`, `C` free of `p, d`.

## 5. The one analytic step a scalar program cannot state

The step `p^(-12-m) exp(-beta y) <= C' p^9` for `beta > 0` is the textbook fact
`exp(z) >= z^M / M!` at `z = beta y = beta/p^3`. Taking `M = m + 21` gives
`p^-(12+m) exp(-beta y) <= (M!/beta^M) p^(3M - 12 - m) = (M!/beta^M) p^9`, so the
constant `C' = M!/beta^M` is mass-only (free of `d`, since `beta` is). This is the
program's one `sorry` (`h_exponential_smallness_beats_every_power_of_p`); it is
the same step named in h4-k2-graph-absolute-graph-error (`J-rate`). No float and
no computation is involved. H4's rate condition `c0 > (q+3/2)a` is exactly what
makes `beta > 0`; the H6 cutoff `a(B+J+10) < b0` of note 185 section 5, with
`b0 <= c0` and `B + J + 10 > q + 3/2`, is the downstream way of meeting it.

## 6. The three conclusions

### 6.1 `Lip b <= 1/100`, with `p0` free of `d`

By sections 3 and 4, `||Db|| <= C p^9` with `C` free of `p, d`. Choose
`p0 = (1/(100 C))^(1/9)`, a function of `C` alone, hence free of `d`. For
`0 < p <= p0`, `C p^9 <= C p0^9 = 1/100`. So `Lip b <= 1/100`. (Program:
`f_lip_b_is_small`, `h_the_choice_of_p_zero_from_the_lipschitz_target`.) This is
hypothesis (A2)/(A6) of h41 and the `k <= 1/100` of
[h4-k8-topology-banach-cylinder-homeomorphism](h4-k8-topology-banach-cylinder-homeomorphism.md).

### 6.2 The `T`-displacement bound `B`

`|b_T| = |delta_t| / ell <= K_drift p^-m d^(-(q-1)) exp(-c0 y) / ell
= C p^(-12-m) d^(-(q+3/2)) exp(-c0 y)`. This is finite for each `(p, d)` on the
floor, and is **not** claimed d-free: it is the finite `B = sup |b_T|` that the
barrier of
[h4-k8-topology-global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md)
uses at a test point of height `c_max + B + 1`. That barrier is insensitive to
`B` (any finite `B` works, since `T` is unbounded). So the possibly huge
`d`-dependence of `B` costs nothing. (Program: the bound is carried symbolically;
no separate theorem is needed.)

The `lambda`-displacement is `|b_lambda| = |omega| ~ p^-3`, finite, so
`sup |b| < infinity`, as A1 asks.

### 6.3 `f = G` on the band `2 <= t/d <= 5`

By H5 the base map of the extended system restricts to the true reduced return on
the band. The band `2 <= t/d <= 5` is the interval `2 d / ell <= T <= 5 d / ell`
in the centred variable (program `g_the_working_band_in_the_centred_variable`),
and `f = G` there. This is the step that lets the barrier use the global map
rather than a band extension. (H5 is a read join of h41/h43/h44; it is not
derived here.)

## 7. What this does and does not settle

**Settled (given H1 to H5).** The lemma: the extended base lift is
`F = id + b` with `b` periodic, bounded, and `||D^m b|| <= C p^9`
(`1 <= m <= 6`) with `C` free of `p, d`; `Lip b <= 1/100` after a d-free shrink
of `p0`; a finite `T`-displacement `B`; and `f = G` on the band. The rescaling
`ell = c p^12 d^(5/2)` is exactly the factor that makes the lambda row d-free
(section 2), and the rate condition `c0 > (q+3/2)a` makes the `T` row d-free
(section 4). **No Jordan extension and no end-preservation hypothesis is needed:**
with the lemma, the barrier's input (B) is the global map, and its only topology is
graph separation (section 6 of the audit).

**Not settled (named, not hidden).**

* **H1 to H5 are not derived here.** H1 is the open core of the k2 core
  ("not proved anywhere"). H2 is conditional on four note-185 readings. H3 and H4
  are open obligations of the k2 core (the d-free normal-form remainder and the
  d-power loss `q` of the drift). H5 is a read join. So the lemma is **proved
  conditional on the open core**, not proved.
* **The value of `q` and of `c0`.** H4 leaves `q` in `1 <= q <= B` (`q = 17/2`
  is the working `C^5` value); the exact rate condition depends on `q`. The H6
  cutoff `a(B+J+10) < b0` is the downstream reconciliation; it is not proved here.
* **The `1/W` pole.** Whether a correction in N185-3, N185-4 or ETA_SMOOTH carries
  a negative power of `xi = 1/(p^2 R)` is the open question of the k3 core
  (its obligation (1)). If one exists, the centred error becomes `O(p^4/d)` and
  H2's d-free `O(p^4)` fails. **Nothing here decides this**; H2 is taken as its
  r3-k3 statement.
* **Uniqueness and higher smoothness** of the invariant graph: not claimed; the
  barrier uses only existence of one `C^5` graph with the stated size.
* **Strict closure.** Needs a second agent to check the whole argument sound, with
  no `sorry` and no read-only join. H1 to H5 are read or open, so this is not met.
  `strict_closed = false`.

## 8. Sorries, joins and checks

    uv run chemlean three_bodies/leaves/h4-k8-topology-centred-global-lipschitz.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k8-topology-centred-global-lipschitz.chem.py

The first prints the two `@main` lines and reports "not finished (15 theorems;
resting 1 on sorry, 14 on assumptions)" and exits 0. The second lists exactly one
`sorry`:

1. `h_exponential_smallness_beats_every_power_of_p` — section 5, the textbook
   `exp(z) >= z^M/M!`. The only analytic step a scalar program cannot state.

The 14 "on assumptions" are the `with given(...)` theorems: they check the
exponent arithmetic (the centred vs `p^12` vs note-185 chart exponents, the
`T`-row rate condition, the `Lip` and `B` bounds, the band interval), not the real
map. **The proof of record is the hand argument of sections 3 to 6**, complete
given H1 to H5.

Hand joins (no program checks them): **H1** (CH-lambda, r3-k2, open); **H2**
(centred twist, r3-k3, conditional on N185-3/4, U-A, CHG); **H3** (d-free
normal-form remainder, the "J-normal" obligation); **H4** (drift bound with loss
`q` and rate `c0`, note 185 s3/s4); **H5** (identification `f = G` on the band,
R1); and the chain rule/Leibniz, the mean value inequality, `exp`-beats-power.

No paper is used. I read, in this worktree: LEAF_B.md sections H/H6/H7, H-README.md,
H-ROUND2.md, H-ROUND3.md, r3-k8-topology-audit-global-extension.md,
h4-k2-graph-absolute-graph-error.md, r3-k2-graph-nf-chart-bounds-uniform-in-d.md,
r3-k3-twist-chart-split.md, r3-k2-graph-exp-small-drift-in-nf-chart.md,
h4-k3-twist-action-interface-verification.md, h41-graph-transform-gap.md,
h4-k8-topology-banach-cylinder-homeomorphism.md, note 184, and chemlean's
`docs/specs/language.md`. I did **not** read Herman's paper, the proofs behind the
topology facts, or notes 183, 185, 186, 187 in full (only as the read leaves quote
them). No float run was made. Only this file and its program were written; no
round-1, round-2 or round-3 leaf was edited; no other worktree or checkout was
touched; no commit was made.
