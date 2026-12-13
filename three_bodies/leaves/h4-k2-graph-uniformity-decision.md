# h4-k2-graph-uniformity-decision

Leaf `h4-k2-graph-uniformity-decision`, kind impossibility / decision. It serves the
core k2-graph (half (I), the invariant graph) of [LEAF_B.md](../../LEAF_B.md) section
H, on the shrinking band `exp(-a/p^3) <= d <= d0` of notes 184 and 185. Program:
[h4-k2-graph-uniformity-decision.chem.py](h4-k2-graph-uniformity-decision.chem.py).
Round 5: a rewrite of the round-4 decision, fixing what the round-4 check found.

**Verdict: proved-conditional. Strictly closed: no.** The decision is **(A)**: the
h41 constants `C, kappa, N` are free of `d` (up to fixed powers of `1/eps`), so the
invariant graph `M` exists with d-free bounds and the graph half of `S4`/`EXCL`
holds. It is conditional on two read inputs: ROWS (the divided return rows of note
183) and **the d-free restoration rate** (the exact-minus-averaged remainder is
`O(exp(-b0/p^3))` with `b0 > 0` a mass constant). The task's second branch, a
genuine `d^(-N(d))` loss with `N(d) -> infinity`, is **impossible** (Theorem 1).
The third outcome (C) (a fixed power of `1/d` the exponential fails to beat) is what
a degenerate clock produces; it is not the route taken.

## 0. What this pass decides, and what changed from the previous version

1. **The task's dichotomy is not exhaustive.** "`C, kappa, N` free of `d`" (A) and
   "`d^(-N(d))` with `N(d) -> infinity`" (B) do not exhaust the cases. The negation
   of (A) is a **fixed** power of `1/d` the exponential fails to beat — outcome (C).
   The trichotomy (A)/(B)/(C) is stated in section 1.

2. **(B) is empty, now as a theorem with a proved closure lemma.** The previous
   version proved this by a "degree bound" that rested on an informal induction and
   mis-stated the role of the exponential when `b0` is `d`-dependent (its Theorem 3
   said "the exponential contributes nothing to `beta`", true only if `b0` is
   `d`-free). Theorem 1 replaces it with an explicit closure lemma on the class
   `C p^alpha d^beta exp(-gamma/p^3)`: the exponential is simply dropped
   (`exp <= 1`), so `beta` is a fixed number whatever `b0(d)` does. This is the
   impossibility half and it uses neither ROWS nor CH-lambda.

3. **The decision is exactly "`b0 > 0` and free of `d`".** The previous version
   wrote the decision as the margin `b0 > (B + 25/2) a` and called it "iff". That is
   a condition on the **pair** `(a, b0)`, and the H6 cutoff `a` is free; so it is
   satisfied by taking `a` small whenever `b0 > 0` (Theorem 3). The honest statement
   is the scalar condition "`b0` is bounded below by a mass constant", which is what
   [r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md) section
   4(ii) really asks ("I do not know whether (ii) can be made uniform in `d`").

4. **The decision does not hinge on CH-lambda alone.** The deciding input — the
   d-free restoration rate — has **two independent conditional proofs**: the
   `xi^3`-weighted analytic seed (section 5, R1; [h4-k2-graph-centered-twist](h4-k2-graph-centered-twist.md)
   sections 1.1-1.3, conditional on ROWS) and the d-free lambda-clock tube (section
   5, R2; [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md),
   conditional on CHART and IC). The previous version made CH-lambda the linchpin;
   it is one of two.

5. **Corrections carried.** (i) The stale "iff / exactly as hard as CH-lambda"
   phrasing once attributed to
   [h4-k2-graph-hyperbolicity-d-free](h4-k2-graph-hyperbolicity-d-free.md) section 5
   is **withdrawn** by that leaf's own round-5 rewrite (its line 30) and is not used
   here. (ii) The chart ledger is unified on the derived masters (2) and (3) below.
   (iii) The two sibling programs that a naive "graph half is closed" reading would
   need both **fail** and are named: `h4-k2-graph-graph-transform.chem.py` line 127
   and `h4-k2-graph-centered-twist.chem.py` lines 463 and 603 (section 8).

## 1. The statement, the range, and the exact trichotomy

Band `t in [2d, 5d]`, `j = t/d in [2, 5]`, `eps = p d`, and write `d = u^2` so every
half-integer power of `d` is an integer power of `u` (`d^(3/2) = u^3`). The map is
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
of `1/eps`**"). A **growing** power is what (B) forbids, and it is excluded below.

**Lemma.** The task's two-care split "(A) or (B) with `N(d) -> infinity`" is not
exhaustive: (C) is a third outcome and it is the one the non-uniform clock produces.

*Proof.* Theorem 1 shows (B) is empty (no growing exponent). Section 5 shows the
degenerate chi clock is (C) (`b0 = 0`, so the fixed power survives and grows at the
floor). `(A)`, `(C)` are the two cases left once (B) is removed. QED.

## 2. The impossibility half: branch (B) is empty (Theorem 1)

Fix `y = 1/p^3`. Define the class `CC` of majorants

    B(p,d)  <=  C p^alpha d^beta exp(-gamma/p^3),   C > 0, alpha, beta in R, gamma in [0, inf),

for all `p in (0, p0]` and all `d in [exp(-a/p^3), d0]`, with `C, alpha, beta, gamma`
**fixed numbers** (independent of `d` and `p`).

**Theorem 1 (closure, and a fixed exponent).** `CC` is closed under the operations
that build the h41 / note-185 construction, and under each operation `beta` changes by
a **fixed** amount. Hence every bound in the construction lies in `CC`, and its
`d`-exponent `beta` is a fixed number. Consequently no bound carries `d^(-N(d))` with
`N(d)` unbounded: **branch (B) is empty.**

*Proof.* Read the field of the construction as built from the chart functions, the
field, and the seed by the following operations.

| operation | effect on `(alpha, beta, gamma)` |
|---|---|
| sum `B1 + B2` | `alpha, beta, gamma := min` of the two (using `p < 1, d <= 1`) |
| product `B1 B2` | `alpha1+alpha2, beta1+beta2, gamma1+gamma2` |
| composition with a fixed analytic function (Faa di Bruno) | fixed finite sum of products: fixed amounts |
| one chart derivative `d/dT` | `alpha -= (p-exponent of L)`, `beta -= (d-exponent of L)`, both fixed |
| Cauchy estimate at a fixed radius | `k!`, no change |
| `lambda`-average `| <B> | <= sup B` | no change |
| geometric fixed point limit `B_0 / (kappa p^5)` | `alpha -= 5` (fixed) |
| one averaging step remainder `Theta^N`, `N = floor(c/p^3)` | `gamma += c ln(1/Theta)` (fixed) |

Each row changes `beta` by a fixed number (or not at all). Sums take a minimum of
fixed numbers, which is fixed. The exponential is handled by **dropping it**:
`exp(-gamma/p^3) <= 1`, and `gamma >= 0`; so the factor never *increases* `beta`, and
it does not need to be `d`-free. This is the one fix over the previous version, whose
Theorem 3 asserted the exponential "contributes nothing to `beta`" only for `d`-free
`b0`. The only way a **growing** exponent could appear is a step count that grows like
`1/d`: a count `M = q/d` of steps, each raising a fixed `d`-power `u^(-beta0)`, would
give the total exponent `beta0 M = beta0 q / d -> infinity`. No such count occurs:
the averaging count is `n = floor(c/p^3)` (note 52; note 185 section 5), free of `d`;
the graph iteration is geometric (every iterate has the same `d`-power, so the
`sup` and the limit inherit it); the normal-form order is one fixed integer; the
halving count is `floor(1/(4 mu))` with `mu = O(p^3)`, free of `d`; the return-time
root is one step; the Cauchy radii are fixed. So `beta` is fixed. QED.

The program checks the arithmetic: products add and sums take the minimum of fixed
`d`-exponents (`the_class_of_bounds_is_closed_under_products...`,
`..._sums...`), the exponential adds none
(`the_exponential_factor_contributes_no_d_exponent`), the escape would grow
(`a_step_count_growing_like_one_over_d...`), and no count here grows
(`no_step_count_in_the_construction_grows_like_one_over_d`,
`the_halving_count_is_free_of_d`), and a fixed exponent is bounded
(`a_fixed_d_exponent_cannot_tend_to_infinity`, `branch_B_is_empty`).

**Corollary.** `S4`/`EXCL` must **not** be restated with *growing* powers of `1/eps`.
The correct form is note 185 section 5's: fixed powers of `1/eps`, beaten by
`exp(-b0/p^3)` under a fixed scalar condition.

## 3. A2 and A3 are d-free in a fine chart; only A5 is in doubt (Theorem 2)

**Master (2).** In the chart `T = t/L` the `(lambda, T)` entry of `D(F - id)` is
`L omega_t`, where the twist is `omega_t = p^-3 Omega_0'(t)` with
`|Omega_0'(t)| ~ t^(-5/2) ~ d^(-5/2)` on the band (note 184 section 3). So

    A2 constant  =  L omega_t / p^9  =  L p^-12 d^(-5/2).                          (2)

Hence A2 holds with a `d`-free, `p`-free constant exactly when
`L <= C0 p^12 d^(5/2)`. The four charts (program names in brackets):

| chart | `L` | A2 constant | verdict |
|---|---|---|---|
| literal `j = t/d` | `u^2` | `p^-12 u^-3 >= p^-12` | fails for every `0 < d <= 1`, small `p` |
| h41, `T = t/p^12` | `p^12` | `u^-5 >= 1` | fails below a fixed `d`-threshold |
| note 185, `T = j/eps^12` | `p^12 u^26` | `u^21 <= 1` | admissible, finer than needed |
| p0-ledger, `T = t/ell` | `C0 p^12 u^5` | `C0` (mass) | admissible, at the A2 threshold |

The first row is the reason "the old shear chart is refuted for small `d`": its A2
constant `p^-12 d^(-3/2)` is unbounded as `p -> 0` for **every** `0 < d <= 1`. This is
the derivation of [h4-k2-graph-j-chart-transform](h4-k2-graph-j-chart-transform.md)
section 2 (that leaf is **refuted** for the literal chart). A2 with a fixed constant is
therefore *possible* on the H6 range, in a chart fine enough. The program checks (2),
the four rows, and the admissibility bound
(`the_A2_constant_of_a_chart_T_equals_t_over_L...`, `the_literal_j_chart_fails_A2...`,
`the_h41_chart...`, `the_eps12_chart_passes_A2`, `the_p0_ledger_chart...`,
`the_admissible_charts_are_exactly...`).

**`kappa` (A3's rate).** The slow eigenvalue gap is `G e(t) p^5` with
`G = 2 pi a0 sqrt(Lambda) > 0` mass-only and `e(t)^2 = 1 - 2t/(rho K)`. Choose
`d0 <= rho K/20`; then `2t/(rho K) <= 10 d0/(rho K) <= 1/2`, so `e(t)^2 >= 1/2` and
`e(t) >= 1/2` independently of `d`. Hence `kappa := G/2 > 0` is a mass constant. This
matches [H-ROUND2](H-ROUND2.md) line 108 ("the quantity of size `d` is `1 - e` ...
`a3 = 0`, `kappa` is mass-only"). The program checks `e^2 >= 1/2`, `e >= 1/2`, the gap
and `kappa`
(`e_squared_is_at_least_a_half_on_the_band`, `e_is_at_least_a_half_when_its_square_is`,
`the_slow_gap_is_at_least_kappa_p_fifth`, `the_slow_rate_is_d_free`). A3's *derivative*
bound and A4's `C^7` bound are also d-free in a chart this fine (each chart derivative
costs one factor of `L`, and `L <= C0 p^12 d^(5/2)`): see
[h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) sections 2-3, read.

**Theorem 2.** In the chart `T = t/L` with `L <= C0 p^12 d^(5/2)` the constants `C`
(of A2, A3, A4) and `kappa` are `d`-free. The only constant left in doubt is `N`
(A5), the forcing exponent.

## 4. The decision: (A) if and only if the restoration rate is a positive mass constant (Theorem 3)

**Master (3).** Five `t`-derivatives cost `L^-5` (since `t = L T`), and h41 section 6
supplies a `p^-5` (five derivatives of the graph size against the margin `kappa p^5`),
so with `E` the A5 forcing,

    ||z - z_*||_{C^5(lambda,t)}  <=  (2/kappa) E L^-5 p^-5.                        (3)

At the h41 chart `L = p^12` and `E = C p^N`, this is `(2C/kappa) p^(N-65)`: h41's own
`J = N-65`. The program checks this
(`the_C5_conversion_at_the_h41_chart_is_p_to_the_minus_65`,
`the_h41_chart_reproduces_h41_J_equals_N_minus_65`) and the fixed chart powers at the
threshold chart and note 185's chart (see section 6 of the previous version for the
bookkeeping; the constants there are `B + 25/2` and `B + 65`).

**The restoration error, named.** The exact-minus-averaged remainder of the section
return map is `O(exp(-b0/p^3))` in `C^8(j,z)`, with the positive rate `b0` **free of
`d`** (the deciding input; section 5). Write `E <= C eps^(-B) exp(-b0/p^3)` with `B`
fixed. Then A5 (`r(x,0) = O(eps^(N_av))`, equivalently `= O(p^N)`, for a prescribed
target `N`) holds once the exponential beats the fixed `1/eps` power:

    eps^(-B) exp(-b0/p^3) <= C eps^(N_av)   <=>   a (N_av + B + c) < b0,           (4)

where `c` is a fixed bookkeeping integer and `d = exp(-a/p^3)`; the factor `d^{N_av}`
of `eps^(N_av)` is what pays the five `d^-1` of the `t`-derivatives in (3).

**Theorem 3 (decision).** Given the restoration error of the previous paragraph with
`b0 > 0` free of `d`, the constants `C, kappa, N` are `d`-free and `M` exists with
d-free bounds: **(A)**.

*Proof.* `C` and `kappa` are `d`-free (Theorem 2). For `N`: pick any fixed target
exponent `Q`, and pick the H6 cutoff `a = b0/(2 (Q + B + c))`; then the condition (4)
holds for `N_av = Q` (Theorem 3's margin), and it holds because `a` is **free** in H6.
The program checks this
(`the_margin_is_met_for_any_positive_rate_because_the_cutoff_a_is_free`,
`the_floor_turns_a_fixed_d_power_into_a_fixed_exponential`,
`the_decision_is_b0_positive_and_free_of_d`). Then (3) reads
`||z - z_*||_{C^5(lambda,t)} <= C' p^(Q-65)` with `C'` mass-only: a fixed `p`-power,
free of `d`. So A5's `N` is the fixed integer `Q` and all three of `C, kappa, N` are
`d`-free. QED.

**Converse (the honest other branch).** If the rate is **not** bounded below by a
positive mass constant — `b0(d) -> 0`, the degenerate clock of section 5 — then the
fixed `1/eps` power is not beaten, the `(lambda,t)` error carries the fixed power
`d^(-(B+25/2))` (the threshold chart) or `d^(-(B+65))` (note 185's chart), and `M`
exists only with that fixed `d`-power in its bounds: outcome **(C)**. It is still not
(B): the exponent is fixed. So the decision is exactly:

> **(A)  <=>  the restoration rate `b0` is bounded below by a positive mass constant.**

**Correction to the previous version's "iff".** The previous version wrote the
decision as `b0 > (B + 25/2) a`. By (4) this is a condition on the **pair** `(a, b0)`;
with `a` free it is met for any `b0 > 0`. The two statements agree as a decision, but
the honest form is the scalar condition on `b0` above, and the margin's coefficient
(the `25/2` vs the `B + c`-form of (4)) is chart bookkeeping that does not change it.
The sibling [h4-k2-graph-hyperbolicity-d-free](h4-k2-graph-hyperbolicity-d-free.md)
round-5 rewrite (its line 30) makes the same correction ("the obstruction was
overstated as `iff` ... only the all-`d` statement is as hard as CH-lambda").

## 5. The deciding input: the d-free restoration rate, by two routes

The decision reduces to a single statement, which the program lists as a named
`sorry` (`the_d_free_restoration_rate`):

> **(R)** the exact-minus-averaged remainder is `O(exp(-b0/p^3))` in `C^8(j,z)` with
> `b0 > 0` a mass constant, uniformly for `0 < d <= d0`.

Two independent conditional proofs exist.

**R1 (the `xi^3`-weighted analytic seed).** By the Legendre expansion of the coupling
on a fixed compact inner set the leading tide is
`U_initial = -f Psi = xi^3 U_3`, where `xi = S/R = 1/(p^2 R)` and `U_3` is holomorphic
and bounded on a **fixed** complex tube (order 0 cancels the constant, order 1 cancels
by `alpha beta = beta alpha`, order `n >= 2` carries `R^(-n-1) = S^(-n-1) xi^(n+1)`
with `S = p^-2`). Brackets preserve the class `xi^3 (bounded holomorphic)` on that
tube (the outer bracket terms raise the `xi`-degree to four, the inner term keeps
three), and the halving recursion runs `n = floor(1/(4 mu))` steps with `mu = O(p^3)`,
giving remainder `2^-n <= exp(-(c/p^3))` with `c` mass-only, so `b0 = c ln 2`. The
tube is d-free and the count is d-free, so `b0` is. This is
[h4-k2-graph-centered-twist](h4-k2-graph-centered-twist.md) sections 1.1-1.3,
**conditional on ROWS**. Its program **fails** (section 8), so this is a hand/read
join. The program here checks the class arithmetic
(`the_tide_is_xi_cubed_times_a_bounded_holomorphic_factor`,
`the_bracket_class_xi_cubed_is_preserved`, `the_xi3_seed_rate_is_a_mass_constant`).

**R2 (the d-free lambda-clock tube).** `CH-lambda`
([r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md)
section 2) asks for a complex tube of mass-only width on which the lambda-clock field
is holomorphic and bounded for every `d`, giving `b0 = 3 sigma0/(6400 (m+1) C_M)`, a
ratio of mass-only constants. [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md)
proves the whole of it: `1/R = K u/H^2` is exact, so every reduced rate is `R^-2`
times a holomorphic factor and the `f = K^2 u^2/(H^3 n(a))` factor removes the `u^-2`
pole of the chi clock, giving a d-free tube — **conditional on CHART** (the chart is
a list of explicit rational functions with denominators bounded below) and IC (the
coordinate identification). R2 does **not** use ROWS.

**R1 and R2 are independent** (R1 needs ROWS and the `xi^3` class; R2 needs the chart
tameness CHART). Either one gives (R), hence (A) by Theorem 3. This is the main
change over the previous version, which named CH-lambda as the single linchpin.

## 6. The clock dichotomy; `t = 0`

**(a) The chi clock is (C).** In the chi clock the fast frequency is
`lambda' = 1/f + g1` with `f = K^2 u^2/(H^3 n(a))`, `u = 1 + e cos(theta - phi)`, and
the averaging step is `delta = M/sigma` with tube width `sigma0 d` (the `u^-2` pole of
the chi-clock field is at complex distance `~(1 - e)^(1/2) ~ d^(1/2)`). The rate is
`b0_chi = c d^(3/2) -> 0`: on the floor `c exp(-3a/(2 p^3))`, so for small `p` the
number of usable steps is below one. This is outcome (C), and it is the case
[r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md) section 4(ii)
flags as "the one place where the lower limit `exp(-a/p^3)` really matters". Program:
`the_chi_clock_rate_degenerates`.

**(b) The lambda clock is d-free.** Divide the field by `lambda'`; then
`lambda' = 1` exactly and the slow field is `x' = f Ghat` with `|f| <= C_f p^3`,
`|Ghat| <= g0`, mass constants; the tube has width `sigma0` (no `d`). This is R2.
[H-ROUND2](H-ROUND2.md) line 109 states exactly this ("A lambda clock ... gives
`b1 = 0` for the remainder"). Program: `the_lambda_clock_rate_is_a_mass_constant`.

**(c) `t = 0`.** CH-lambda needs a tube of width `sigma0` around every real point of
`t in [2d, 5d]`; for `d < sigma0` such a disc reaches `t < 0`. The only candidate
singularity there is the outer apocentre at infinity (`R = infinity`, `psi = pi`),
which is the `u = 0` pole of the chi-clock field. The lambda-clock factor `f` is
proportional to `u^2` and the `xi^3` weight (R1) is proportional to `u^3`; both vanish
at `u = 0`, so the field is analytic across `t = 0` (note 185 section 3: the slow
equations "extend ... through `t = 0`", the root is "smooth ... even at `t = 0`,
`psi = pi`"). Program: `the_pole_of_the_chi_clock_field_cancels_in_the_lambda_clock`.
The residual is therefore not a `t = 0` singularity of the field but the chart
tameness CHART of R2.

## 7. Consequences for the parent

* **`S4`/`EXCL` keeps its fixed-power form.** Since (B) is empty (Theorem 1), `S4` must
  **not** be restated with growing powers of `1/eps`. The correct form is note 185
  section 5's: fixed powers of `1/eps`, beaten by `exp(-b0/p^3)` under the fixed
  condition (4).
* **The graph half of `S4`/`EXCL` holds, conditional on ROWS + the restoration rate
  (R1 or R2) + J-ITER.** The h41 constants `C, kappa, N` are `d`-free (Theorems 2, 3),
  so `M` exists with d-free bounds for `exp(-a/p^3) <= d <= d0`.
* **The old shear chart is a different half.** Half (II) (the `(lambda, r)` shear chart
  for Herman's input) is refuted as posed for small `d` and replaced by the flux route
  ([CORE-H-k2-graph](CORE-H-k2-graph.md) sections 3.1, 3.3). It is outside this lemma.
* **The obligation sits in the right place.** [H-ROUND3](H-ROUND3.md) obligation (5)
  asks for "the invariant graph h41/J5, `N >= max(M+7, J+65)`, d-uniform"; (7) asks to
  "prove S4(EXCL) ... this is not proved". This leaf decides the first (given R) and
  names R as what the second needs.

## 8. The precise remaining obstruction, and the sibling programs that fail

**The obstruction to full closure.** The decision is (A) **conditional on (R)**. (R)
is not derived here; both its proofs are themselves conditional (R1 on ROWS, R2 on
CHART+IC). If both fail, the honest outcome is **(C)**, not (B): the graph exists for
each `d` with a **fixed** power of `1/d` in its bounds, and the threshold in that
failure case is ineffective (`b0` would not be given) — the obstruction h64 section
4(ii) flags.

**Two sibling programs fail, and the reader must not take their text as checked.**
In `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

* `h4-k2-graph-graph-transform.chem.py` line 127 — `cannot show 'p^65 - p^65 d^65 >= 0'`
  (true for `0 < d < 1`; a chemlean step the program omits). This is the program that
  would verify A1 to A6 in note 185's chart, i.e. Theorem 2's chart rows.
* `h4-k2-graph-centered-twist.chem.py` line 463 — the theorem
  `the_two_fast_divided_rows_have_rates_two_three_and_the_octupole_shift` is **false**;
  and line 603 — the four slow-circle means check fails. This is the program behind
  R1's `xi^3` seed.

So R1's backing program is broken, and the A2-A6 chart rows of graph-transform are
written but not machine-checked. That is why this leaf is **proved-conditional**.

## 9. Sources and read status

* [Note 184](../notes/184-b-polar-band.md), sections 1 and 3: **read in full.** The band
  `2d <= t <= 5d`; `e(t)^2 = 1 - 2t/(rho K)`; the chart `T = t/p^12`; the map and A1 to
  A6 with the constant written `O_d(p^9)`; the eigenvalues; the graph iteration; the
  conversion `J = N-65`; "only the exact error changes `t`". Source of master (2).
* [Note 185](../notes/185-b-shrinking-band.md), sections 1 to 5 and (1) to (6): **read in
  full.** The floor `exp(-a/p^3)`; the `eps^12` base rescaling; the restoration
  `C eps^-B exp(-b0/p^3)` with fixed `B`; the cutoff `a(B+J+10) < b0`; the extension of
  the slow equations through `t = 0`.
* [Note 52](../notes/52-b-averaging.md), sections 1 to 3: **read in part** (the halving
  recursion and the step count). Source of `n = floor(c/p^3)`.
* [h41-graph-transform-gap](h41-graph-transform-gap.md), section 1 and section 6:
  **read.** A1 to A6, `||h_inf||_{C^5} <= (2C/kappa) p^(N-5)`, `J = N-65`, Lemmas A and B.
* [r2-g2-graph-transform-d-dependent-constants](r2-g2-graph-transform-d-dependent-constants.md),
  sections 1, 2, 5: **read.** The honest d-dependent ledger: A2' `C d^(-b2) p^9`,
  `kp = kappa d^(a3) p^5`, `||h_inf||_{C^5} <= (4C/kappa) d^(-(a3+b5)) p^(N-5)`, the
  distance `C' d^(-(a3+b5+c0+5)) p^(N-65)`, and the uniformity set
  `d >= (p/c)^(1/e0)`, `e0 = max{(a3+b2)/4, (a3+b3)/7, (a3+b4)/7, (a3+b5)/2}`. This is
  the sharp form of the decision: uniformity on the H6 range forces `e0 = 0`, i.e.
  `a3 = b2 = b3 = b4 = b5 = 0`, which the fine chart supplies.
* [h4-k2-graph-j-chart-transform](h4-k2-graph-j-chart-transform.md), sections 2, 3, 5:
  **read.** The literal `j = t/d` chart is **refuted** for A2; the threshold chart
  `L = C0 p^12 d^(5/2)` is scale-optimal. Used for section 3.
* [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md), sections 1 to 4:
  **read.** A1 to A6 in note 185's `eps^12` chart with d-free constants; D1 to D4;
  conditional on ROWS. Its program fails (section 8).
* [h4-k2-graph-centered-twist](h4-k2-graph-centered-twist.md), sections 0 to 3: **read.**
  The `xi^3`-weighted analytic seed and the restoration estimate; conditional on ROWS.
  Its program fails (section 8).
* [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md), sections 3
  to 10: **read.** R2: the exact conic identity `1/R = K u/H^2`, the `R^-2` structure of
  every reduced rate, the d-free tube, `|Ghat| <= 2`; conditional on CHART and IC. Its
  program runs.
* [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md),
  sections 1 to 5, 7: **read.** Theorem A (the lambda clock) and Corollary C (the
  relative drift); `b0` free of `d`.
* [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md), sections 0 to
  5: **read.** `Z_osc` has `b_k = 0` on a d-free strip; CH_strip, CH_rates,
  CH_p_analytic are its open sorries (the residual of R2).
* [r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md), sections 4
  and 6: **read.** Item (ii) (the graph constants) is the one place the floor matters;
  `S4` is open; "up to powers of `1/eps`".
* [h4-k2-graph-hyperbolicity-d-free](h4-k2-graph-hyperbolicity-d-free.md): **read.** The
  sibling rate lemma; its line 30 makes the "iff" correction quoted in section 4.
* [H-ROUND2](H-ROUND2.md) line 108 (kappa mass-only, `a3 = 0`) and line 109 (the ell
  chart, the lambda clock `b1 = 0`); [H-ROUND3](H-ROUND3.md) line 108 (Route A,
  `beta = c0 - 17a/2`, `a < 2c0/29`) and lines 113-115 (obligations 5 and 7):
  **read.**
* [CORE-H-k2-graph](CORE-H-k2-graph.md) sections 3.4 and 4, [H-README.md](H-README.md),
  [LEAF_B.md](../../LEAF_B.md) sections H6/H7: **read.**
* Hirsch-Pugh-Shub, Fenichel, Neishtadt, Arnold-Kozlov-Neishtadt:
  **not read, not used.** Faa di Bruno, Arzela-Ascoli, the inverse function theorem,
  Cauchy estimates, `exp <= 1`, and `exp` beats every power are textbook, named in the
  program.

## 10. Joins and named sorries

Joins that no program checks:

* **J-ROWS.** The leading divided return rows of note 183,
  `(2 u2 + w Y1/4, 3 u1, v, Lambda X Y1)`, with their differentiated corrections,
  giving the d-free `C^8(j,z)` normal-form data D1 to D4 through the centred-twist
  leaf. Read, not re-derived.
* **J-RATE (the linchpin).** The d-free restoration rate (R), by R1 or R2 (section 5).
  R1: read from centered-twist sections 1.1-1.3, whose program fails. R2: read from
  chlambda sections 3-10, conditional on CHART and IC.
* **J-ITER.** h41 Lemmas A and B, the `C^0` contraction, the `C^5` limit, and the
  extension A1. Hand functional analysis.
* **J-CLOSURE (Theorem 1).** The operation table of section 2 is a hand induction over
  the construction; the program checks the exponent arithmetic on representative
  operations, not the induction.
* **J-CHART (Theorem 2).** Master (2) and the four chart rows, read from the siblings
  and note 184; the A3/A4 derivative rows, read from graph-transform (whose program
  fails).

Named sorries in the program: `ROWS_the_divided_return_rows_of_note_183`,
`the_d_free_restoration_rate`, `the_h41_contraction_and_c5_limit`; the decision theorem
`the_decision` waits on all three.

## 11. Strict closure

* J-ROWS, J-RATE, J-ITER, J-CLOSURE, J-CHART are read or hand arguments, not machine
  checked. J-RATE is the decision: (A) holds iff it does, and (B) is absent regardless.
* Theorem 1 (branch (B) empty) is the one result that needs neither ROWS nor the
  restoration rate; it is a hand induction (J-CLOSURE) whose arithmetic the program
  checks. Theorem 2 (`C, kappa` d-free) is unconditional given Master (2) and the
  notes' eigenvalue and twist formulas.
* The decision (A) is **conditional** on J-ROWS + J-RATE + J-ITER. No second agent has
  checked this leaf. So the node is `proved-conditional`, not `proved`, and
  `strict_closed` is false.
* No float run is used; no number here is a sample.

## 12. Run

    uv run chemlean three_bodies/leaves/h4-k2-graph-uniformity-decision.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-uniformity-decision.chem.py
    uv run ruff check three_bodies/leaves/h4-k2-graph-uniformity-decision.chem.py
    uv run ruff format --check three_bodies/leaves/h4-k2-graph-uniformity-decision.chem.py

Exact outputs:

    not finished (37 theorems; resting 4 on sorry, 32 on assumptions)

`--sorries` lists `ROWS_the_divided_return_rows_of_note_183`,
`the_d_free_restoration_rate`, `the_h41_contraction_and_c5_limit`, each "waiting for
it: theorem 'the_decision'". The 32 "on assumptions" are the `with given(...)`
theorems; they check identities and inequalities, not the dynamics. `ruff check`
reports "All checks passed!" and `ruff format --check` reports the file already
formatted. No float run is used.
