# h4-k2-graph-uniformity-decision

Leaf `h4-k2-graph-uniformity-decision`, kind impossibility / decision. It serves the
core k2-graph (half (I), the invariant graph) of [LEAF_B.md](../../LEAF_B.md) section
H, on the shrinking band `exp(-a/p^3) <= d <= d0` of notes 184 and 185. Program:
[h4-k2-graph-uniformity-decision.chem.py](h4-k2-graph-uniformity-decision.chem.py).
Round 6: a rewrite of the round-5 decision. The impossibility half is a single
explicit-exponent computation whose scalar arithmetic the program checks (the
exponent identity itself is the hand join J-EXPONENT); the decision is an
equivalence stated **within the h41 chart ledger**, whose completeness is the open
join J-CHART.

**Verdict: proved-conditional. Strictly closed: no.** The decision is **(A)**: the
h41 constants `C, kappa, N` are free of `d` (up to fixed powers of `1/eps`), so the
invariant graph `M` exists with d-free bounds and the graph half of `S4`/`EXCL`
holds. It is conditional on the **d-free tube** (`CH-lambda`) and on **J-ITER**. The
task's second branch, a genuine `d^(-N(d))` loss with `N(d) -> infinity`, is
**impossible** (Theorem 1, with an explicit bounded exponent). The third outcome (C)
(a fixed power of `1/d` the exponential fails to beat) is what a degenerate clock
produces; it is not the route taken.

## 0. What this pass decides, and what changed from round 5

1. **The task's dichotomy is not exhaustive, and (B) is empty.** Round 5 already said
   this; here the impossibility half is a single lemma with an explicit exponent
   (Theorem 1): the graph-error `d`-exponent is `N - 25/2`, where `N` is the
   averaging order, and A5 forces `(N + B) a <= b0`, with `B` the fixed `eps`-power
   of the forcing prefactor. So the exponent lies in
   `[-25/2, b0/a - B - 25/2]`, and no growing exponent `N(d) -> infinity` can occur.
   Precisely, no *negative* exponent whose magnitude grows can occur, since that is
   the direction (B) forbids. The lower end `-25/2` uses only `N >= 0`; the upper
   end `b0/a - B - 25/2` is a fixed number only when `b0` is `d`-free, which is the
   deciding input CH-lambda. (B) rests on the lower end alone, so it is empty
   whether or not `b0` is `d`-free (section 2). Round 5 argued this through a
   "closure class" induction; the exponent computation is sharper, but it is a hand
   computation (J-EXPONENT) and it assumes the chart and forcing powers are fixed
   (J-CHART).

2. **The decision is an equivalence with one primitive, within the chart ledger.**
   Round 5 wrote the decision
   as "`b0 > 0` free of `d`" and named two conditional routes (`R1`, `R2`). Here the
   decision is stated as

   > **(A)  <=>  the lambda-clock tube is d-free (CH-lambda).**

   `R2` (`CH-lambda`) is the primitive; `R1` (`ROWS`) is a second, independent route
   to the same rate. The exact margin `b0 > a Q` with `Q` the total fixed loss
   (`Q = B + 25/2`: the chart loss `25/2` plus the forcing prefactor `B`) is stated
   in Theorem 3; since the H6
   cutoff `a` is existential, the margin is met for any `b0 > 0`. Both equivalences
   here are scoped to the h41 chart ledger; section 4 states the scope.

3. **The loss bookkeeping is made precise.** Round 5's prose said "five `d^-1`"; the
   honest loss on the scale-optimal chart `L = C0 p^12 d^(5/2)` is
   `L^-5 = C0^-5 p^-60 d^(-25/2)`, five factors of `d^(-5/2)`. Round 5's section 4
   and program already carry the `25/2`; the prose is corrected here. The constant is
   chart-dependent (`25/2` threshold, `65` note 185 `eps^12`, `70` in
   [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) eq (17)); the
   decision does not depend on it.

4. **Corrections carried.** (i) The task's proposed strategy — run h41 in the
   **literal** `j = t/d` chart — is **refuted**: A2 is a hypothesis on the base map
   `F`, whose `(lambda,j)` shear derivative is `Omega_0'(j) ~ p^-3 d^(-3/2)`, not
   `o(p^9)`. This is
   [h4-k2-graph-j-chart-transform](h4-k2-graph-j-chart-transform.md), read, and is
   not re-derived here; the correct chart is note 185 section 5's `eps^12` rescaling
   or the scale-optimal threshold chart. (ii) The stale "iff / exactly as hard as
   CH-lambda" phrasing once attributed to
   [h4-k2-graph-hyperbolicity-d-free](h4-k2-graph-hyperbolicity-d-free.md) is
   **withdrawn** by that leaf's own round-5 rewrite (its section 0, item 3); only the
   *all-`d`* statement is as hard as CH-lambda, and it is not used here.

## 1. The statement, the range, and the exact trichotomy

Band `t in [2d, 5d]`, `j = t/d in [2, 5]`, `eps = p d`, and write `d = u^2` so every
half-integer power of `d` is an integer power of `u` (`d^(5/2) = u^5`). The map is
`x+ = F(x,y)`, `y+ = D(T) y + r(x,y)`, `x = (lambda, T)`, in a base chart `T = t/L`
(`L = dt/dT > 0`), `y` two stable and two unstable components. The h41 hypotheses A1
to A6 are as in [h41-graph-transform-gap](h41-graph-transform-gap.md) section 1, with
the constants `C` (A2, A3, A4), `kappa` (A3), `N` (A5):

* **(A2)** `F - id_x` has derivatives of orders 1 to 6 of norm at most `C p^9`;
* **(A3)** `D` diagonal; stable entries at most `1 - kappa p^5`, unstable at least
  the reciprocal; derivatives of `D` of orders 1 to 6 at most `C p^12`;
* **(A4)** `r` has `C^7` norm at most `C p^12` on `|y| <= 1`;
* **(A5)** `r(x,0)` has `C^6` norm at most `C p^N`;
* **(A6)** `p <= p0`, `p0` depending only on `C, kappa`, the orders, `M`, `N`.

**The trichotomy.** On `exp(-a/p^3) <= d <= d0`:

> **(A)** `C, kappa, N` can be chosen so the physical graph error
> `||z - z_*||_{C^5(lambda,t)}` is at most `C p^K` for fixed `C, K` **free of `d`**,
> so `M` exists with d-free bounds and the graph half of `S4`/`EXCL` holds.
>
> **(B)** there is a sequence `d_n -> 0` and an exponent `N(d_n) -> infinity` such that
> the graph error carries `d_n^(-N(d_n))` times a `p`-power.
>
> **(C)** neither: the graph error is bounded by `C p^K d^(-Q)` for a **fixed** `Q > 0`
> (so not (A)), and `Q` does not grow (so not (B)).

**The exact sense of "d-free".** A fixed power of `1/eps` is allowed: the graph
constant may be `C p^alpha eps^(-B)` with `B` fixed. This is the sense in which
[r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md) section 4(ii)
and its `S4` state the requirement ("independent of `d` in that range **up to powers
of `1/eps`**"). A **growing** power is what (B) forbids, and it is excluded in
Theorem 1.

**(A) is physical, not chart-level.** The chart-level graph size has exponent `N`
(A5's order); the `C^5(lambda,t)` norm in (A) is taken after the `L^-5` conversion
of Theorem 1, which adds the fixed chart loss `25/2`. So (A) needs
`b0 > a(N + B + 25/2)`, not merely `b0 > a(N + B)`: with `N >= 0` the physical
margin is `b0 > a(B + 25/2)`, the `Q = B + 25/2` of Theorem 3. A5 alone (forcing
majorized by `eps^N`) would need only `b0 > a(N + B)`, which is weaker than (A).

**Lemma (the task's dichotomy is not exhaustive).** "(A) or (B) with `N(d) ->
infinity`" is not exhaustive: (C) is a third outcome and it is the one the non-uniform
clock produces.

*Proof.* Theorem 1 shows (B) is empty (the exponent is bounded). Section 6 shows the
degenerate chi clock is (C) (`b0 = 0`, so the fixed power survives and grows at the
floor). So once (B) is removed, (A) and (C) are the two cases. QED.

## 2. The impossibility half: branch (B) is empty (Theorem 1)

The whole impossibility is one computation. In **any** chart the h41 graph transfer
does three things to the `d`-exponent: it multiplies by the forcing power, divides by
the contraction margin (a `p`-power only, `kappa p^5` with `kappa` mass-only), and
then the `C^5` conversion multiplies by `L^-5`, five `t`-derivatives on the chart
scale `L`.

**Theorem 1 (bounded exponent).** In the chart `T = t/L` the physical graph error is
at most

    ||z - z_*||_{C^5(lambda,t)}  <=  C p^(N-5) d^N · L^-5 · p^-5,                  (1)

where `N` is the averaging order. On the scale-optimal chart `L = C0 p^12 d^(5/2)`
this is `C p^(N-65) d^(N-25/2)`, whose `d`-exponent is `N - 25/2`. A5 (`r(x,0) =
O(eps^N)`, `eps = p d`) forces `(N + B) a <= b0` at the floor, where `B` is the
fixed `eps`-power of the forcing prefactor. Hence the `d`-exponent lies
in the interval

    N - 25/2  in  [ -25/2,  b0/a - B - 25/2 ].                                      (2)

Consequently no bound in the construction carries `d^(-N(d))` with `N(d) ->
infinity`: **branch (B) is empty.**

*Proof.* The iteration of h41 (section 5 of that leaf) gives the invariant ball radius
`rho_* = (2C/kappa) p^(N-5)` from the forcing `r(x,0) = O(p^N)` (its A5), the `p^-5`
being `1/(kappa p^5/2)`. When the forcing is stated in `eps`-units, `r(x,0) = O(eps^N)
= O(p^N d^N)`, so `rho_* = (2C/kappa) p^(N-5) d^N`. The conversion to original
`(lambda,t)` coordinates (h41 section 6) is the composition with `T = t/L`, so five
`t`-derivatives cost `L^-5`; no `y`-scaling gain is taken. This is (1).

On `L = C0 p^12 d^(5/2) = C0 p^12 u^5`, `L^-5 = C0^-5 p^-60 u^-25`, so (1) reads
`C p^(N-5-60) u^(2N-25) = C p^(N-65) u^(2N-25)`, i.e. `d`-exponent `N - 25/2`
(program: `five_t_derivatives_on_the_threshold_chart_cost_u_to_the_minus_25`,
`the_graph_error_exponent_is_the_forcing_exponent_N_minus_25_halves`).

**The order `N` is bounded.** A5 says `r(x,0) = O(eps^N)`. The forcing is the
restoration error `C eps^-B exp(-b0/p^3)`. On the floor `d = exp(-a/p^3)`,
`eps^N = p^N d^N = exp(-N ln(1/p) - N a/p^3)`, so `eps^N >= eps^-B exp(-b0/p^3)` iff
`(N + B) a <= b0` for small `p` (the `p^3 ln(1/p)` term is lower order). Thus
`N <= b0/a - B`
(program: `the_exponent_is_bounded_above_by_b0_over_a`). With `N >= 0`, (2) follows
(program: `the_exponent_is_bounded_below_by_minus_25_halves`,
`a_fixed_interval_cannot_contain_a_sequence_tending_to_infinity`).

**What is fixed, and what (B) uses.** The exclusion of (B) uses only the lower end
`N - 25/2 >= -25/2`, from `N >= 0` alone; it does not need `b0` to be `d`-free. The
upper end `b0/a - B - 25/2` is fixed only if `b0` is `d`-free (CH-lambda, section 5);
a `d`-dependent `b0` moves it, changing the rate (A) but not the lower bound. A
growing negative power could otherwise enter only through a `d`-dependent forcing
prefactor `d^(-B1)` (the paragraph below), whose `B1` the CH-tube fixes. That the
chart and forcing powers are fixed is J-CHART, and its completeness is what the
converse in section 4 also needs.

**Why the exponent cannot grow.** A growing exponent `N(d) -> infinity` would need
either (i) a chart whose own `d`-exponent grows — impossible, the chart is a fixed
choice `L = C0 p^12 d^(5/2)`; or (ii) an averaging count `M = q/d = q u^-2` growing
like `1/d`, each step raising a fixed `d`-power `u^(-beta0)`, giving total exponent
`beta0 M = beta0 q u^-2 -> infinity` (program:
`a_count_growing_like_one_over_d_would_make_the_exponent_grow`). No count in the
construction grows like `1/d`: the lambda-clock averaging count is `n = floor(c/p^3)`
with `c = sigma0/(6400 (m+1) C_M)` a ratio of mass constants (program:
`the_lambda_clock_count_is_free_of_d`); the graph iteration is geometric (every
iterate has the same `d`-power, so the `sup` and the limit inherit it); the
normal-form order is one fixed integer; the halving count is `floor(1/(4 mu))` with
`mu = O(p^3)` (program: `no_count_in_the_construction_grows_like_one_over_d`); the
return-time root is one step; the Cauchy radii are fixed. So (ii) never occurs and
the exponent is bounded.

The remaining possibility — a field fed to averaging that is **not** d-free, i.e.
`|f Ghat| <= C d^(-B1) p^3` with `B1 != 0` (CH-lambda failing) — does **not** evade
this. Then `delta = M/sigma0 = C' d^(-B1) p^3` and `n <= c d^(B1)/p^3`. If `B1 > 0`
the count is `c d^(B1)/p^3 < 1` for small `p`: **no averaging step** is possible, the
remainder is the un-averaged oscillatory field `O(p^3 d^(-B1))`, and the graph error
is `C p^-62 d^(-(B1 + 25/2))`, a **fixed** power (C). If `B1 < 0` the count grows,
but then the remainder `32^(-n)` with `n ~ c exp(|B1| a/p^3)/p^3` is far smaller than
`exp(-b0/p^3)`: outcome (A) with a better rate. Either way the exponent is a fixed
number. This is exactly why h64 section 4(ii) frames the loss as "powers of `1/d`",
a fixed power, and not as a growing one. QED.

The program checks the exponent arithmetic on representative operations
(`the_graph_error_d_exponent_equals_N_minus_25_halves`, `branch_B_is_empty`): products
add fixed exponents, sums take a minimum of fixed exponents, and the exponential
factor is dropped (`exp <= 1`) so it adds none.

**Corollary.** `S4`/`EXCL` must **not** be restated with *growing* powers of `1/eps`.
The correct form is note 185 section 5's: fixed powers of `1/eps`, beaten by
`exp(-b0/p^3)` under the fixed scalar condition of Theorem 3.

## 3. The chart half: A2 and A3 are d-free in a fine chart (Theorem 2)

**Master relation.** In the chart `T = t/L` the `(lambda, T)` entry of `D(F - id)` is
`L omega_t`, where the twist is `omega_t = p^-3 Omega_0'(t)` with
`|Omega_0'(t)| ~ d^(-5/2)` on the band (note 184 section 3; note 185 section 4). So

    A2 constant  =  L omega_t / p^9  =  L p^-12 d^(-5/2) = L p^-12 u^-5.           (3)

Hence A2 holds with a `d`-free, `p`-free constant exactly when
`L <= C0 p^12 d^(5/2)`. The four charts (program names in brackets):

| chart | `L` | A2 constant | verdict |
|---|---|---|---|
| literal `j = t/d` | `u^2` | `p^-12 u^-3 >= p^-12` | fails for every `0 < d <= 1`, small `p` |
| h41, `T = t/p^12` | `p^12` | `u^-5 >= 1` | fails below a fixed `d`-threshold |
| p0-ledger, `T = t/ell`, `ell = C0 p^12 u^5` | `C0 p^12 u^5` | `C0` (mass) | admissible, at the A2 threshold |
| note 185, `T = j/eps^12` | `p^12 u^26` | `u^21 <= 1` | admissible, finer than needed |

The first row is the reason "the old shear chart is refuted for small `d`": its A2
constant `p^-12 d^(-3/2)` is unbounded as `p -> 0` for **every** `0 < d <= 1`. A2
with a fixed constant is therefore *possible* on the H6 range, in a chart fine
enough, and the threshold chart is scale-optimal. The program checks (3), the four
rows, and the admissibility bound
(`the_A2_constant_of_a_chart_T_equals_t_over_L_is_L_p_minus_12_u_minus_5`,
`the_literal_j_chart_fails_A2_for_every_d`, `the_h41_chart_t_over_p12_fails_A2_below_a_fixed_threshold`,
`the_threshold_chart_passes_A2_exactly_at_C0`, `the_eps12_chart_is_finer_than_the_threshold`,
`the_admissible_charts_are_exactly_L_at_most_C0_p12_d_pow_5_halves`). This is the
content of [h4-k2-graph-j-chart-transform](h4-k2-graph-j-chart-transform.md) sections
2-3, read, not re-derived.

**`kappa` (A3's rate).** The slow eigenvalue gap is `G e(t) p^5` with
`G = pi a0 sqrt(Lambda) > 0` mass-only and `e(t)^2 = 1 - 2t/(rho K)`. Choose
`d0 <= rho K/20`; then `2t/(rho K) <= 10 d0/(rho K) <= 1/2`, so `e(t)^2 >= 1/2` and
`e(t) >= 1/2` independently of `d`. Hence `kappa := G/2 > 0` is a mass constant. The
`d`-small quantity is `1 - e`, not `e`; this is the corrected reading of note 184
([H-ROUND2](H-ROUND2.md) line 108, "the quantity of size `d` is `1 - e` ... `a3 = 0`,
`kappa` is mass-only"). The program checks `e^2 >= 1/2`, `e >= 1/2`, the gap and
`kappa` (`e_squared_is_at_least_a_half_on_the_band`,
`e_is_at_least_a_half_when_its_square_is`,
`the_slow_gap_is_at_least_kappa_p_fifth`, `the_slow_rate_is_d_free`). A3's
*derivative* bound and A4's `C^7` bound are d-free in a chart this fine (each chart
derivative costs one factor of `L`, and `L <= C0 p^12 d^(5/2)`); see
[h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) sections 2-3, read.

**Theorem 2.** In the chart `T = t/L` with `L <= C0 p^12 d^(5/2)` the constants `C`
(of A2, A3, A4) and `kappa` are `d`-free. The only constant left in doubt is `N`
(A5), the forcing exponent.

## 4. The decision: (A) holds iff the restoration rate is a positive mass constant, within the chart ledger (Theorem 3)

The restoration error is the exact-minus-averaged remainder of the section return map.
It is `O(exp(-b0/p^3))` in `C^8(j,z)` with a positive rate `b0` **free of `d`**
(the deciding input; section 5). Write the forcing as `E <= C eps^-B exp(-b0/p^3)`
with `B` fixed.

**Theorem 3 (decision).** Suppose the restoration error is `O(eps^-B exp(-b0/p^3))`
with `b0 > 0` free of `d`. Then the constants `C, kappa, N` are `d`-free and `M`
exists with d-free bounds: **(A)**. Conversely, if `b0 = 0`, the outcome is **(C)**.

*Proof.* `C` and `kappa` are `d`-free (Theorem 2). For `N`: by Theorem 1 the graph
error is `C p^(N-65) d^(N-25/2)`. Choose the averaging order `N = 25/2` (any fixed
`N >= 25/2` does). A5 at this `N` needs `(N + B) a <= b0`, i.e.
`a <= 2b0/(25 + 2B)`. Since `a`
is **existential** in H6/H64 ("there exist `a, d0, eta, p0 > 0` ..."), it is free:
take `a = b0/(2(B + 25/2))`, giving `(B + 25/2) a = b0/2 < b0` (program:
`the_margin_is_met_for_any_positive_rate_because_the_cutoff_a_is_free`,
`the_decision_is_b0_positive_and_free_of_d`). Then

    d^(N-25/2) = d^0 = 1,   ||z - z_*||_{C^5(lambda,t)} <= C p^(25/2 - 65) = C p^(-105/2),

a fixed `p`-power with `C` mass-only, free of `d`. So A5's `N` is the fixed number
`25/2` and all three of `C, kappa, N` are `d`-free. QED.

**Converse.** If `b0 = 0`, then `(N + B) a <= 0` forces `N = B = 0`, the graph error is
`C p^-65 d^(-25/2)`, a **fixed** power of `1/d` the exponential does not beat: outcome
**(C)** (program: `if_b0_vanishes_the_error_carries_a_fixed_power_of_one_over_d`). It
is still not (B): the exponent is fixed. So, within the chart ledger, the decision
is:

> **(A)  <=>  the restoration rate `b0` is bounded below by a positive mass constant.**

**Why `a` may be taken free.** The margin `(B + 25/2) a < b0` is a condition on the pair
`(a, b0)`, not on `b0` alone. H6's floor is `exp(-a/p^3)` with `a` a parameter the
theorem may choose; the smaller `a`, the wider the `d`-range. So for any `b0 > 0` a
valid `a` exists, and the honest decision is the scalar condition "`b0 > 0`". This is
the correction round 5 made and this pass keeps.

**The scope of the equivalence.** Both directions are proved for the h41 transfer in
a chart `T = t/L` of the ledger (3): if `b0 > 0` is `d`-free, Theorem 3 gives (A); if
`b0 = 0`, the fixed chart loss `d^(-25/2)` is un-beaten and the outcome is (C). The
equivalence does **not** claim that no other chart family, and no other reduction,
gives a d-free graph when `b0 = 0`. That completeness — that (3) and `L^-5` are the
only route — is asserted, not proved, and is the open join J-CHART (section 9). A
`for all strategies` reading of the decision still needs it.

## 5. The deciding input: the d-free tube, and two routes to it

The decision reduces to a single statement, which the program lists as a named
`sorry` (`the_d_free_tube_CH_lambda`):

> **(R)** the lambda-clock phase field `f = K^2 u^2/(H^3 n(a))` and
> `Ghat = X_x/(1 + delta_l/n(a))` are holomorphic, `f` lambda-free, and bounded by
> mass constants on a complex tube of mass-only widths `(sigma0, tau0)` around the
> real band, for **every** `d in (0, d0]`.

Two independent conditional proofs exist.

**R2 (the d-free lambda-clock tube) — the primitive.** The lambda clock divides the
chi-clock field by `lambda' = 1/f + g1`; then `lambda' = 1` **exactly** (an integer
frequency, hence **no small divisor**) and the slow field is `x' = f Ghat`. The
averaging count `n = floor(c/p^3)` is d-free; the remainder is `4·32^(-n) <=
exp(-b0/p^3)` with `b0 = 3 sigma0/(6400 (m+1) C_M)`, a ratio of mass constants.
[h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md) proves the
whole of (R): the domain (`1 - e^2 = 2 t H^2 p^2/(rho K^2)` linear in `t`, so the
polydisc reaches `Re t <= 8d + sigma0`), the exact conic identity `1/R = K u/H^2`,
the `R^-2` rate structure **derived from Newton's equations**, `|Ghat| <= 11/9 < 2`,
and that the `u = 0` locus is inside the polydisc (so the cancellation of every
`1/u` is load-bearing, not a convenience). Its program runs. Its **one** primitive is
`OSC-CHART` (the osculating-element chart of notes 95/183/184, read): the state is an
explicit holomorphic function of the elements with denominators bounded below. R2 does
**not** use ROWS. The program here checks the class arithmetic and the rate
(`the_lambda_clock_rate_is_a_mass_constant`,
`the_pole_of_the_chi_clock_field_cancels_in_the_lambda_clock`,
`a_d_free_tube_gives_a_mass_rate_a_d_thin_tube_gives_none`).

**R1 (the `xi^3`-weighted analytic seed).** The tide is `U_initial = -f Psi =
xi^3 U_3`, `xi = 1/(p^2 R)`, with `U_3` holomorphic and bounded on a **fixed** tube
(order 0 and order 1 in the Legendre expansion cancel). Brackets preserve the class
`xi^3 (bounded holomorphic)`, and the halving recursion runs `n = floor(1/(4 mu))`
steps with `mu = O(p^3)`, giving `2^-n <= exp(-(c/p^3))`, so `b0 = c ln 2`, mass-only.
This is [h4-k2-graph-centered-twist](h4-k2-graph-centered-twist.md) sections 1.1-1.3,
**conditional on ROWS**. Its program **fails** (section 7), so this is a hand/read
join.

**R1 and R2 are independent** (R1 needs ROWS and the `xi^3` class; R2 needs
`OSC-CHART`). Either one gives (R), hence (A) by Theorem 3. R2 is the sharper: its
single primitive `OSC-CHART` is nearly the definition of the osculating chart, whereas
R1 still needs the physical input ROWS.

## 6. Consequences for the parent

* **`S4`/`EXCL` keeps its fixed-power form.** Since (B) is empty (Theorem 1), `S4`
  must **not** be restated with growing powers of `1/eps`. The correct form is note
  185 section 5's: fixed powers of `1/eps`, beaten by `exp(-b0/p^3)` under the fixed
  condition `b0 > a Q`, `Q = B + 25/2` (threshold chart).
* **The graph half of `S4`/`EXCL` holds, conditional on the d-free tube (R) + J-ITER.**
  The h41 constants `C, kappa, N` are `d`-free (Theorems 2, 3), so `M` exists with
  d-free bounds for `exp(-a/p^3) <= d <= d0`. ROWS is an independent second route to
  the same rate.
* **The old shear chart is a different half.** Half (II) (the `(lambda, r)` shear chart
  for Herman's input) is refuted as posed for small `d` and replaced by the flux route
  ([CORE-H-k2-graph](CORE-H-k2-graph.md) sections 3.1, 3.3). It is outside this lemma.
* **The obligation sits in the right place.** [H-ROUND3](H-ROUND3.md) obligation (5)
  asks for "the invariant graph h41/J5, `N >= max(M+7, J+65)`, d-uniform"; (7) asks to
  "prove S4(EXCL) ... this is not proved". This leaf decides the first (given (R)) and
  names (R) as what the second needs.

## 7. The precise remaining obstruction, and the sibling programs that fail

**The obstruction to full closure.** The decision is (A) **conditional on (R)**. (R)
is not derived here; its proofs are themselves conditional (R2 on `OSC-CHART`, R1 on
ROWS). If both fail, the honest outcome is **(C)**, not (B): the graph exists for each
`d` with a **fixed** power of `1/d` in its bounds, and the threshold in that failure
case is ineffective (`b0` would not be given) — the obstruction h64 section 4(ii)
flags as "the one place where the lower limit `exp(-a/p^3)` really matters". Note that
h64's own framing ("the losses are powers of `1/d` ... and one must beat them by
`exp(-b0/p^3)`") is a **fixed**-power loss, i.e. (C), consistent with Theorem 1; the
task's anticipated growing-exponent witness does not exist.

**Two sibling programs fail, and the reader must not take their text as checked.**
In `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

* `h4-k2-graph-graph-transform.chem.py` line 127 — `cannot show 'p^65 - p^65 d^65 >=
  0'` (true for `0 < d < 1`; a chemlean step the program omits). This is the program
  that would verify A1 to A6 in note 185's `eps^12` chart, i.e. Theorem 2's chart rows.
* `h4-k2-graph-centered-twist.chem.py` line 463 — the theorem
  `the_two_fast_divided_rows_have_rates_two_three_and_the_octupole_shift` is **false**;
  and line 603 — the four slow-circle means check fails. This is the program behind
  R1's `xi^3` seed.

So R1's backing program is broken, and the A2-A6 chart rows of graph-transform are
written but not machine-checked. That is why this leaf is **proved-conditional**.

## 8. Sources and read status

* [Note 184](../notes/184-b-polar-band.md), sections 1 and 3: **read in full.** The
  band `2d <= t <= 5d`; `e(t)^2 = 1 - 2t/(rho K)`; the chart `T = t/p^12`; the map and
  A1 to A6; the eigenvalues; the graph iteration; the conversion `J = N-65`. Source of
  (3).
* [Note 185](../notes/185-b-shrinking-band.md), sections 1 to 5 and (1) to (6): **read
  in full.** The floor `exp(-a/p^3)`; the `eps^12` base rescaling; the restoration
  `C eps^-B exp(-b0/p^3)` with fixed `B`; the cutoff `a(B+J+10) < b0`; the extension of
  the slow equations through `t = 0`. Source of (1).
* [Note 52](../notes/52-b-averaging.md), sections 1 to 3: **read in part** (the halving
  recursion and the step count).
* [h41-graph-transform-gap](h41-graph-transform-gap.md), sections 1 and 6: **read.**
  A1 to A6, `||h_inf||_{C^5} <= (2C/kappa) p^(N-5)`, `J = N-65`, Lemmas A and B.
* [r2-g2-graph-transform-d-dependent-constants](r2-g2-graph-transform-d-dependent-constants.md),
  sections 1, 2, 5, 6: **read.** The honest d-dependent ledger `b5 = b5(N)`, `e0`,
  `d >= (p/c)^(1/e0)`; the recipe; the note that `kappa` is mass-only only in the
  corrected reading. Source of the caution in section 5.
* [h4-k2-graph-j-chart-transform](h4-k2-graph-j-chart-transform.md), sections 2, 3, 5:
  **read.** The literal `j = t/d` chart is **refuted** for A2; the threshold chart
  `L = C0 p^12 d^(5/2)` is scale-optimal. Used for section 3.
* [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md), sections 1 to 5:
  **read.** A1 to A6 in note 185's `eps^12` chart with d-free constants; the `(lambda,t)`
  exponent `N_av - 70` (its eq (17)); conditional on ROWS. Its program fails (section 7).
* [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md), sections 1
  to 13: **read.** R2: the domain, the exact conic identity `1/R = K u/H^2`, the `R^-2`
  rate structure, the d-free tube, `|Ghat| <= 2`; conditional on `OSC-CHART`. Its
  program runs.
* [h4-k2-graph-centered-twist](h4-k2-graph-centered-twist.md), sections 0 to 3: **read.**
  The `xi^3`-weighted analytic seed and the restoration estimate; conditional on ROWS.
  Its program fails (section 7).
* [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md),
  sections 2, 5, 7: **read.** Theorem A (the lambda clock) and Corollary C (the
  relative drift); `b0` free of `d`; the width-`d^k` failure (its section 7).
* [r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md), sections 4
  and 6: **read.** Item (ii) (the graph constants) is the one place the floor matters;
  `S4` is open; "up to powers of `1/eps`".
* [h4-k2-graph-hyperbolicity-d-free](h4-k2-graph-hyperbolicity-d-free.md): **read.**
  The sibling rate lemma; its section 0, item 3, makes the "iff" correction quoted in
  section 0.
* [H-ROUND2](H-ROUND2.md) line 108 (kappa mass-only, `a3 = 0`) and line 109 (the ell
  chart, the lambda clock); [H-ROUND3](H-ROUND3.md) obligation (5) and (7);
  [CORE-H-k2-graph](CORE-H-k2-graph.md) sections 3.4 and 4; [H-README.md](H-README.md);
  [LEAF_B.md](../../LEAF_B.md) sections H6/H7: **read.**
* Hirsch-Pugh-Shub, Fenichel, Neishtadt, Arnold-Kozlov-Neishtadt: **not read, not
  used.** Faa di Bruno, Arzela-Ascoli, the inverse function theorem, Cauchy estimates,
  `exp <= 1`, and `exp` beats every power are textbook, named in the program.

## 9. Joins and named sorries

Joins that no program checks:

* **J-TUBE (the linchpin).** The d-free tube (R), by R2 (section 5). Read from
  chlambda sections 1-13, conditional on `OSC-CHART`. This is the decision.
* **J-ROWS.** The leading divided return rows of note 183,
  `(2 u2 + w Y1/4, 3 u1, v, Lambda X Y1)`, with their differentiated corrections; the
  independent route R1. Read, not re-derived.
* **J-ITER.** h41 Lemmas A and B, the `C^0` contraction, the `C^5` limit, and the
  extension A1. Hand functional analysis.
* **J-CHART.** The master relation (3) and the four chart rows, read from note 184,
  note 185 and j-chart-transform. Also the **completeness of the ledger** — that no
  chart outside the family `T = t/L` and no reduction other than the h41 graph
  transfer gives a d-free graph when `b0 = 0` — which the converse in section 4
  needs and which is asserted, not proved.
* **J-EXPONENT.** The exponent identity (1) and the bound `(N + B) <= b0/a`; a hand
  computation, whose arithmetic the program checks. Includes the claims that no
  count grows like `1/d`, that the chart and forcing powers are fixed, and the use of
  the lower end `-25/2` (from `N >= 0` alone) to exclude (B).

Named sorries in the program: `the_d_free_tube_CH_lambda`,
`ROWS_the_divided_return_rows_of_note_183`, `the_h41_contraction_and_c5_limit`; the
decision theorem `the_decision` waits on the first and third (and the second as an
alternative).

## 10. Strict closure

* Theorem 1 (branch (B) empty) needs neither `OSC-CHART` nor ROWS. It excludes (B)
  through the lower end `N - 25/2 >= -25/2`, which uses only `N >= 0`; the upper end
  `b0/a - B - 25/2` (used for the rate, not for (B)) is fixed only when `b0` is
  `d`-free. The exponent computation is J-EXPONENT and the fixedness of the chart and
  forcing powers is J-CHART, so Theorem 1 is a hand computation with two fixedness
  inputs, not an unconditional machine result. Its arithmetic the program checks.
* Theorem 2 (`C, kappa` d-free) is unconditional given the master relation (3) and the
  notes' eigenvalue and twist formulas (read).
* The decision (A) is **conditional** on the d-free tube (R) and J-ITER, and the
  converse direction additionally on J-CHART's completeness. ROWS is an independent
  second route. No second agent has checked this leaf.
* The node is `proved-conditional`, not `proved`, and `strict_closed` is false.
* No float run is used; no number here is a sample.

## 11. Run

    uv run chemlean three_bodies/leaves/h4-k2-graph-uniformity-decision.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-uniformity-decision.chem.py
    uv run ruff check three_bodies/leaves/h4-k2-graph-uniformity-decision.chem.py
    uv run ruff format --check three_bodies/leaves/h4-k2-graph-uniformity-decision.chem.py

Exact outputs:

    not finished (35 theorems; resting 4 on sorry, 29 on assumptions)

`--sorries` lists `the_d_free_tube_CH_lambda`, `ROWS_the_divided_return_rows_of_note_183`,
`the_h41_contraction_and_c5_limit`, the first and third "waiting for it: theorem
'the_decision'". The 29 "on assumptions" are the `with given(...)` theorems; they check
identities and inequalities, not the dynamics. `ruff check` reports "All checks passed!"
and `ruff format --check` reports the file already formatted. No float run is used.
