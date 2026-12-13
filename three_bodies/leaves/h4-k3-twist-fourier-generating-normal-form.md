# h4-k3-twist-fourier-generating-normal-form

Lemma `h4-k3-twist-fourier-generating-normal-form` (serves `k3-twist`, kind: new-math).
Checks: [h4-k3-twist-fourier-generating-normal-form.chem.py](h4-k3-twist-fourier-generating-normal-form.chem.py).

**Status: proved-conditional.** The averaging is rebuilt as an explicit Fourier solution of the
homological equation `{chi, H_inner} = D - <D>`, with analytic majorants in place of the flow
computation of [note 52](../notes/52-b-averaging.md) section 2. Every step of the construction is
written out here, and its scalar algebra is checked. Five facts are read, not rederived: **CHART**,
**KEPLER**, **SAWTOOTH**, **U-A**, **CHG** (section 7). They are named `sorry` steps in the
program. The construction is *not* closed under the strict rule: the five joins are only read.

The construction is independent of the Lie-series proof: it never differentiates the long-period
orbit integral of note 49, and it never estimates a flow. The return action and the longitude
increment come from the generating function and its first variation only. This is the route the
task calls the Hamilton-Jacobi route, made explicit.

## Sources, and joins made by reading

* [Note 52](../notes/52-b-averaging.md) sections 1 to 4. **Read** in this pass. Its exterior
  chart, its Poisson tensor, its averaging estimate and its `t^3` divisibility are the inputs
  CHART and KEPLER.
* [Note 185](../notes/185-b-shrinking-band.md) sections 2 and 3, equations (1) to (4). **Read**
  in this pass. Its weight table (the changes of `N, zeta, xi`) is the input CHG; its (1) is U-A;
  its "the first error starts at twelve" is the picture of section 6.
* [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md), sections 0 to 1 and 5, and
  [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md), section 1. **Read.** Used only to fix the
  target form of U-A and the meaning of the weight table. Their own proofs are not used.
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md), section 0.
  **Read.** Notation only.
* Complex Fourier series, the Cauchy estimate for its coefficients, the maximum principle, the
  contraction mapping principle and the geometric series are textbook. **No paper is used.** The
  Fourier solution of the inner Kepler homological equation is standard background; no outside
  text was consulted in this pass, and nothing rests on a quotation.

Joins that no program checks (each is a named `sorry` in the program):

* **CHART (read).** In the exterior chart of note 52 section 1 (`eps = p`, `t = xi = 1/(p^2 R)`,
  `e = N = Y/R`, momentum `f zeta` with `zeta = V/p`) the Poisson tensor is
  `{t, f zeta_j} = -eps t^2 e_j`, `{e_k, f zeta_j} = eps t (delta_kj - e_k e_j)`, an analytic
  tensor up to `t = 0`. `U` is analytic on a fixed complex tube, `U = O(eps^6 t^3)` and `U` is
  divisible by `t^3`; the field of `f B` is `O(eps^3)`. Read from note 52 sections 1 and 4.
* **KEPLER (read).** `H_inner = H_i(I)` depends only on the inner action; its frequency
  `omega = H_i'(I)` is a function of `H_i` alone; `1/omega` and the field of its primitive are
  uniformly bounded on the fixed tube; the flow of `X_{H_i}/omega` is a `2 pi`-periodic circle
  action. Read from note 52 section 2.
* **SAWTOOTH (by hand).** The real primitive `(s - pi)` on `[0, 2 pi]` has Fourier coefficient
  `i/k` in mode `k != 0`. Hence the averaged generator `(1/omega) <(s - pi) D(g_s)>` has
  coefficient `D_k/(k omega)`. Hand calculus; the algebra around it is checked.
* **U-A (read).** The first inner average is `-<Psi> = p^6 xi^3 u`, with `u` free of the inner
  longitude, smooth with `p`- and `d`-free bounds on the fixed tube, and `-<Psi>` has no outer
  velocity. The next mean defect is `O(p^12 xi^3)`. Read from note 185 (1) and section 2.
* **CHG (read).** The chart changes are: inner entries `O(p^6 xi^3)`, and `N`, `zeta`, `xi`
  respectively `O(p^7 xi^4)`, `O(p^7 xi^4)`, `O(p^7 xi^5)`. Read from note 185 section 2.

`F` is set to zero, as in note 185. That is the scope of the lemma, not a gap. No float run is
made.

## 1. What the lemma states

Fix `p in (0, p0)` and the exterior tube `T`: `|xi| <= r0`, `N` on the unit sphere, `zeta` in a
fixed ball, and the slow data in a fixed complex neighbourhood, all as in note 52 section 2. The
lemma asserts:

1. **Fourier primitive.** The homological equation `{chi, H_inner} = D - <D>` has the explicit
   solution `chi = sum_{k != 0} D_k/(i k omega) e^{i k lambda}`, with `|chi| <= C M_D/omega` on
   `T`, no domain loss and no derivative in `p`.
2. **xi^3 ideal.** `U`, `chi`, every transformed coordinate and every remainder are divisible by
   `xi^3` on `T`, and the division `a = G/xi^3` costs the fixed constant `r0^{-3}`.
3. **U-A.** The averaged Hamiltonian is `H_i + rho B + <U> + (defect)`, with `<U> = p^6 xi^3 u`
   and the mean defect `O(p^12 xi^3)`, matching U-A of note 185.
4. **Weight table.** The transformed coordinates change by `Delta N = O(p^7 xi^4)`,
   `Delta zeta = O(p^7 xi^4)`, `Delta xi = O(p^7 xi^5)`, `Delta(inner) = O(p^6 xi^3)`, matching
   CHG of note 185.
5. **Recursion certificate.** A finite number of steps `N`, fixed by the uniform majorants and
   free of the orbit and of `d`, halves the defect to `2 mu d 2^{-N}`; the width threshold
   `d >= exp(-a/p^3)` absorbs the rest, giving the rate `b0 > 0`.

## 2. The homological equation and its Fourier solution

Write the fast angle `lambda` (the inner Kepler mean anomaly) and the slow state `sigma`, with
`{lambda, I} = 1`. The inner energy is `H_i = H_i(I)`, so for any function `chi(lambda, sigma)`

    {chi, H_inner} = d H_i/d I . d chi/d lambda = omega . d chi/d lambda,

since only the `(lambda, I)` pair contributes. Expand the perturbation in Fourier modes,
`D = sum_k D_k e^{i k lambda}`, and let `<D> = D_0` be the inner mean.

**Lemma (Fourier solution).** The function `chi = sum_{k != 0} (D_k/(i k omega)) e^{i k lambda}`
solves `{chi, H_inner} = D - <D>`.

**Proof.** Term by term, `omega . d/dlambda (D_k e^{iklambda}/(ikomega)) = D_k e^{iklambda}`. The
`k = 0` mode is absent from `chi`, so it contributes nothing to `{chi, H_inner}` and the removal is
exactly `D - D_0`. Dividing by `i k omega` is the whole content: no orbit integral appears, and no
derivative of one is taken. The mode-matching `a_k = -omega k B_k`, `b_k = omega k A_k` for
`chi = sum (A_k sin k lambda + B_k cos k lambda)` is checked in chemlean
(`a_single_mode_is_solved_by_division_by_its_frequency`, `the_mean_mode_is_killed_exactly`).

Equivalently, with `g_s` the flow of `X_{H_i}/omega` (a `2 pi`-periodic circle action by KEPLER,
shifting `lambda` to `lambda + s`),

    chi = (1/omega) <(s - pi) D(g_s)>,       <...> = (1/2 pi) integral_0^{2 pi} ... ds.

This is the form in note 52 section 2. The two agree because the primitive `(s - pi)` has Fourier
coefficient `i/k` (SAWTOOTH), so its product against `D(g_s)` has coefficient `D_k/(k omega)`,
which is `D_k/(i k omega)` up to the convention sign. This is the only place a Fourier coefficient
of the primitive is used, and it is elementary.

## 3. Analytic majorants, with no domain loss

Suppose `D` is analytic on the tube `|Im lambda| <= rho` together with a fixed complex
neighbourhood of the slow state, with `sup |D| = M_D`.

**Lemma (coefficient decay).** `|D_k| <= M_D e^{-rho |k|}`.

**Proof.** `D_k(sigma) = (1/2 pi) integral_0^{2 pi} D(lambda, sigma) e^{-i k lambda} d lambda`.
Shift the contour to `Im lambda = sign(k) rho`; the integrand is unchanged on `e^{i k lambda}`
because `k lambda` shifts by an integer multiple of `2 pi i` when `lambda` moves by `rho` along the
imaginary direction and `k` is an integer. The integrand is then `D e^{rho|k|}` in modulus, so
`|D_k| <= M_D e^{-rho |k|}`.

**Lemma (majorant bound).** With `q = e^{-rho}`,

    |chi| <= (M_D/omega) sum_{k != 0} q^{|k|}/|k| = (2 M_D/omega) sum_{k >= 1} q^k/k
          <= (2 M_D/omega) q/(1 - q) <= C M_D/omega,

with `C = C(rho_0)` for `rho >= rho_0`, and `C <= 2` once `q <= 1/2`.

**Proof.** Use `|D_k| <= M_D q^{|k|}` and `|i k omega| = |k| omega`. The sum is two-sided, hence
`2 sum_{k >= 1} q^k/k`. Since `q^k/k <= q^k`, the sum is at most `sum_{k >= 1} q^k = q/(1-q)`, and
`q/(1-q) <= 1` for `q <= 1/2`. The scalar steps are checked
(`the_harmonic_majorant_is_at_most_a_geometric_ratio`,
`a_two_sided_tube_bounds_the_primitive_by_the_defect`, `the_tube_rate_is_a_fixed_number_times_the_defect`).

The same estimate with the same constant holds for every slow derivative of `chi`, by Cauchy on the
fixed slow neighbourhood, since `omega` and `D_k` are analytic there with `p`- and `d`-free bounds
(this is KEPLER). **`chi` is analytic on the same strip `|Im lambda| < rho`**: the sum
`sum q^k/k` converges for every `q < 1`, so no thickness is lost in the fast direction, and on a
closed substrip the geometric majorant `q/(1-q)` is finite. In particular the primitive is no
larger than the defect up to the fixed constant `C`.

## 4. The averaging recursion and the halving

Follow note 52 section 3. Keep `H = H_i + rho B + Z + D`, with `rho B` and `Z` independent of
`lambda` (so `{H_i, Z} = 0`). Let `P_v` be pullback by the flow of `X_chi` for time `v`, `|v| <= 1`.
Then

    P_1 H = H_i + rho B + Z + <D> + D',

    D' = (P_1 - 1)(rho B + Z + D) - integral_0^1 (P_v - 1)(D - <D>) dv.        (R)

**Proof of (R).** `P_1 H_i = H_i - integral_0^1 (D - <D>)(P_v) dv`, because
`d/dv (H_i . P_v) = {H_i, chi} . P_v = -(D - <D>) . P_v`. Split that integral as
`(D - <D>) + integral_0^1 [(D - <D>)(P_v) - (D - <D>)] dv = (D - <D>) + integral (P_v - 1)(D - <D>)`.
Add `P_1(rho B + Z + D) = (rho B + Z + D) + (P_1 - 1)(rho B + Z + D)` and cancel `+D - <D>`
against the `D` of the last group. The result is `H_i + rho B + Z + <D> + D'` with `D'` as
written. The rearrangement is checked (`the_first_step_leaves_at_most_two_mu_d`).

Since `<D>` is `lambda`-free, `{H_i, <D>} = 0`, so the new commuting part is `Z + <D>` and the new
defect is exactly `D'`.

**Lemma (quadratic contraction).** Let `r = ||D||` and `b = m(rho B + Z)`. On a domain loss
`delta` with `K ||chi|| <= delta` for a fixed `K`,

    ||D'|| <= C (b + r) r / (omega delta) <= mu r,     mu = K M [b + (2 + 3 M) d],

once `r <= d` and `mu <= 1/2`.

**Proof.** Each term of `D'` is a bracket of two of the entries against `chi`, integrated in `v`.
By section 3 the slow derivatives of `chi` cost `C/omega`, and the flow `P_v` is bounded and
preserves the tube. So `|(P_1 - 1)(rho B + Z)| <= C b r/(omega delta)` and
`|(P_1 - 1) D| <= C r^2/(omega delta)`, and the integral term is the same order. Collecting gives
the display. The halving `mu <= 1/2` and the budget `b + 2Md + d + (1+M)d` reproduce the arithmetic
of note 52 section 3. Checked (`a_quadratic_defect_halves_under_the_flow`).

The point of the recursion is that the defect contracts **quadratically**: the first step leaves at
most `2 mu d`, and each later step at least halves the norm, so after `N` steps the defect is at
most `2 mu d 2^{-N}` and the total coordinate displacement is a geometric sum bounded by `4 M d`
(`the_geometric_tail_of_the_defect_is_two_mu_d_times_two_to_the_minus_n`,
`the_total_coordinate_displacement_is_a_geometric_sum`). This is note 52's (2), with the Fourier
majorant in place of the flow estimate.

## 5. The xi^3 ideal on the fixed tube

An element of the ideal is a function divisible by `xi^3`: analytic and vanishing to order three at
`xi = 0`. By CHART, `U` is divisible by `xi^3` (it is `O(eps^6 t^3)`). The claim is that the ideal
survives the whole construction.

**(a) The primitive stays in the ideal.** The Fourier coefficients `D_k(xi, sigma)` are each
divisible by `xi^3`, and `omega = H_i'(I)` does not depend on `xi` (KEPLER). So
`chi = sum D_k/(i k omega) e^{i k lambda}` is divisible by `xi^3`.

**(b) Bracketing preserves the ideal.** Let `G = xi^3 a`. In the exterior tensor the coefficient
on `d/d xi` is `O(xi^2)` (the entry `{t, f zeta_j} = -eps t^2 e_j`), and the coefficient on
`d/d zeta` is `O(1)`, on `d/d N` is `O(eps t)`. Then

    {G, F} = (d G/d xi)(O(xi^2)) + (d G / d N)(O(eps xi)) + (d G/d zeta)(O(1)) + ... ,

and `d G/d xi = xi^2 (3a + xi d a/d xi)`, `d G/d N = xi^3 d a/d N`, `d G/d zeta = xi^3 d a/d zeta`.
Every term carries at least `xi^3`: the `d/d xi` term is `xi^2 . xi^2 = xi^4`, the others `xi^3`.
So `{G, F}` is divisible by `xi^3` (checked as the exponent count
`bracketing_with_an_ideal_element_returns_an_ideal_element`).

**(c) The flow of `X_chi` preserves `xi = 0`.** With `chi = xi^3 a`, `d xi/dv = {xi, chi}`. The
`d/d zeta` part of `{xi, chi}` is `{xi, zeta}. d chi/d zeta = O(xi^2) . xi^3 = O(xi^5)`, and the
`d/d N`, `d/d xi` parts are smaller. So `xi` maps to `xi (1 + O(xi^4))`, an analytic factor: the
flow fixes `xi = 0` and preserves the ideal. This is note 52 section 4 ("the flows preserve `t = 0`
and take `t` to `t` times an analytic factor"), now read off the Fourier form.

**(d) Extraction at fixed cost.** If `G` is analytic on `|xi| <= r` with `G = xi^3 a`, then `a` is
analytic and, on `|xi| = r`, `|a| = |G|/r^3 <= sup|G|/r^3`; by the maximum principle `|a| <=
sup|G|/r^3` on the disc. The extraction costs the fixed constant `r^{-3}`, and by Cauchy
`|G'''(0)/6| <= sup|G|/r^3` (`the_max_principle_extracts_xi_cubed_at_a_fixed_cost`). So the
amplitude `a = U/(p^6 xi^3)` is bounded on the fixed tube, and **no correction develops a `1/xi`**.
This is the no-pole pivot addressed.
By induction over the recursion (a) to (d), every Fourier primitive, generating function,
transformed coordinate and remainder lies in the ideal `xi^3` on the fixed exterior tube.

## 6. The weight table

The displacement of a coordinate `x` under the generating flow of `chi = p^6 xi^3 u` is
`integral {x, chi} dv`. With `d chi/d zeta = O(p^6 xi^3)`, `d chi/d N = O(p^6 xi^3)`,
`d chi/d xi = O(p^6 xi^2)`, and the tensor of CHART (`eps = p`, `t = xi`):

| Coordinate `x` | `{x, chi}` pieces | size |
| --- | --- | --- |
| inner `I, lambda` | `-d chi/d lambda`, `d chi/d I` | `O(p^6 xi^3)` |
| `N` | `{N, zeta} = p xi (delta - N N)`, times `d chi/d zeta` | `p xi . p^6 xi^3 = p^7 xi^4` |
| `zeta` | `{zeta, N} = -p xi (delta - N N)` times `d chi/d N`, and `{zeta, xi} = -N p xi^2` times `d chi/d xi` | `p^7 xi^4` and `p xi^2 . p^6 xi^2 = p^7 xi^4` |
| `xi` | `{xi, zeta} = -p xi^2 N`, times `d chi/d zeta` | `p xi^2 . p^6 xi^3 = p^7 xi^5` |

The exponent counts are checked (`the_inner_entries_move_at_p6_xi_cubed`,
`the_outer_position_moves_at_p7_xi_fourth`, `the_outer_momentum_moves_at_p7_xi_fourth`,
`the_scaled_radius_moves_at_p7_xi_fifth`). This is exactly the CHG table of note 185 section 2:
inner `O(p^6 xi^3)`, and `N, zeta, xi` at `O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5)`. Every entry
carries `xi^3` or more, so each transformed coordinate lies in the ideal of section 5
(`the_ideal_weights_are_the_smallest_possible`). The composite over the recursion is dominated by
its first term, with the same weights, by the geometric tail of section 4.

## 7. The mean defect, U-A and the p^12

The first average is `A_i U = <U> = -<Psi>`. By U-A this is `p^6 xi^3 u`, independent of the inner
longitude, with `u` smooth and bounded on the tube. The **first commutator** in the recursion is
`{rho B, chi_1}` with `chi_1` the generator removing `rho B`. Here `rho B` is independent of the
fast angle and `chi_1` has zero inner mean, so every term of `{rho B, chi_1}` is a `lambda`-free
coefficient times a slow derivative of `chi_1`, and the mean of each such derivative is
`d<chi_1>/d sigma = 0`. Hence `<{rho B, chi_1}> = 0` (checked
`the_commutator_with_a_slow_function_has_zero_inner_mean`). So the first operation adds nothing to
the mean, and the leading contribution to the mean of the defect is the next commutator,
`{U, chi} = O(p^6 xi^3 . p^6 xi^3) = O(p^12 xi^3)`
(`the_mean_defect_starts_at_p_twelfth`). This is note 185 section 2's "the first error starts at
twelve", derived here from the Fourier form rather than from the two-operation bookkeeping. It
agrees with note 52 section 3, which bounds the mean at `O(eps^9)`; the improvement to `p^12` is
the zero-mean observation (read as U-A).

So the averaged Hamiltonian is `H_i + rho B + <U> + D`, with `<U> = p^6 xi^3 u` and the mean of
`D` at `O(p^12 xi^3)`. That is U-A of note 185 (1).

## 8. The recursion certificate: N and b0

Fix the uniform majorants: `b >= m(rho B)` (of size `O(p^3)`), `d >= ||D_initial||` (of size
`O(p^6)`), the tube thickness `rho >= rho_0`, and the constants `K, M` of section 4. Put

    mu = K M [b + (2 + 3 M) d],     N = floor(1/(4 mu)).

For `mu <= 1/8` the number of steps `N` is a finite integer, determined by the majorants alone, with
no dependence on the orbit, the segment length or `d` (`the_recursion_count_is_finite_for_each_p`).
After `N` steps the defect is at most `2 mu d 2^{-N}` and the displacement at most `4 M d`
(section 4). No derivative in `p` is taken anywhere: the construction is a fixed finite number of
Fourier primitives and majorants, and the integer `N` may jump with `p` without harm (note 185
section 2, "smooth dependence on `p` of that integer is never needed").

The final defect is absorbed against the width threshold `d >= exp(-a/p^3)`. With the exponential
size `exp(-b0/p^3)` of note 52 (3), the condition `a (B - 3/2) < b0` (or note 185's
`a (B + J + 10) < b0`) makes the residual smaller than any fixed power of `p`, with a positive
exponential rate (`the_exponential_rate_is_positive_and_free_of_d`). The rate `b0 > 0` exists, but
its value is not computed here: it depends on the unspecified constants `C, M, K` of the majorants,
which are bounded but not evaluated. This is the honest content of "a finite recursion certificate
for the number of steps and `b0`".

## 9. Relation to the twist dichotomy

The construction supplies U-A and CHG without the Lie-series proof, so the centred twist bound of
[r3-k3-twist-chart-split](r3-k3-twist-chart-split.md) — the differentiated error `O(p^4)` in the
centred chart — does not have to import them as extra premises. More to the point, the no-pole
pivot is settled structurally here: because `a = U/(p^6 xi^3)` is bounded on the fixed tube
(section 5d), every correction is a positive power of `xi`, and no correction can carry a `1/xi`
(`1/W`) pole. So the centred twist error is `O(p^4)` and not `O(p^4/d)`, in agreement with note 185
section 3 and with the chart split. This is consistency, not a re-derivation of the twist bound
itself; that bound remains the statement of N185-3 and N185-4.

## 10. What is open

* **The five read joins** CHART, KEPLER, SAWTOOTH, U-A, CHG. CHART and KEPLER are hand arguments of
  note 52 sections 1 to 2, read and not rederived. SAWTOOTH is elementary but is hand calculus, not
  checked. U-A and CHG are read from note 185. Nothing here re-derives them.
* **The value of `b0`** and the constants of note 52 (3). Only their existence and positivity are
  shown.
* **The improvement `O(eps^9)` to `O(p^12)`** rests on the zero-mean observation of section 7; the
  two-operation bookkeeping of note 185 section 2 is read, not redone line by line.
* **The strict rule.** No second agent has checked this whole argument, and the five joins are only
  read. By the repository rule this leaf is **not strictly closed**.

## 11. Checks run

```
uv run chemlean three_bodies/leaves/h4-k3-twist-fourier-generating-normal-form.chem.py
```
prints `not finished (21 theorems; resting 1 on sorry, 14 on assumptions)`.

```
uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-fourier-generating-normal-form.chem.py
```
lists exactly the five joins of section 0: CHART, KEPLER, SAWTOOTH, U-A, CHG. No theorem failed.
`uv run ruff check` and `uv run ruff format --check` pass on this file. No float run was made, and
the full test suite and `--sorries` on `general_theorem.chem.py` were not run (they belong to the
final judge).
