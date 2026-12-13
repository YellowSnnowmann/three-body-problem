# h4-k6-herman-d-uniform-graph-s4excl: the d-uniform graph, the graph-gap loss S4, and SUP_lam

Leaf of **k6-herman** in [LEAF_B.md](../../LEAF_B.md), section H6. Kind: new-math. It is the leaf
[H-ROUND3](H-ROUND3.md) names as H6's weakest link: `S4(EXCL)`, the `d`-uniform invariant graph on
the shrinking band `exp(-a/p^3) <= d <= d0`, with the exponents `(b0, B, C_R)` of note 185 (6)
extracted and the graph-gap loss `S4` included (this is `SUP_lam` of
[r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md)). Program:
[h4-k6-herman-d-uniform-graph-s4excl.chem.py](h4-k6-herman-d-uniform-graph-s4excl.chem.py).

**Verdict: proved-conditional. Strict closure: no.** The scalar and exponent ledger is complete in
hand-prose and machine-checked; the analytic and dynamical content is **read** from `ROWS`, `CT`,
`A1-A6`, `IPOLE`, `ERR`. It is not closed because those are reads and no second agent has checked
the assembled argument. **No claim is weakened and no false step is hidden.**

## 0. What this pass changes (three things, none of them a re-run of the same reduction)

1. **The forcing ledger is repaired to the normal row `B+12+N_av`.** The previous version of this
   leaf claimed A5's forcing was a **base-row** `1/d` correction, `C eps^-(B+12) exp(-b0/p^3)/d`,
   and raised the binding integer to `B+13+N_av`. That reading is wrong on two counts and is
   withdrawn (the prior pass's `B+12+N_av` was right). A5 bounds `r(x,0)`, the **normal** row: the
   h41 map is `x+ = F(x,y)`, `y+ = D(T)y + r(x,y)`, and A5 controls the value of `r`, the normal
   displacement, not the base `T`-row (which enters only through A2's derivatives). And the D4
   restoration error is stated in `C^8(j,z,lambda)`, so it is a `j`-drift: the base drift is
   `delta T = delta j/ell`, and `delta t = d delta j` makes
   `delta T = delta t/(d ell) = delta j/ell`, the **same** size as the normal row
   `delta y = delta z/ell`. There is no extra `1/d`. The graph threshold is therefore

       b0 > a (B + 12 + N_av)            (GC)

   as the previous pass had it. It is a fixed integer, covered by note 185's free `J`
   (`J >= N_av+2` now suffices), and the conclusion is unchanged. The earlier `B+13+N_av` reading
   over-counted by one; it was a safe over-count (a larger fixed integer is still fixed), but it
   rested on a false premise and is replaced by the honest one (section 7).
2. **The `CH-lambda` disagreement is reconciled in form.** The previous version carried the sibling
   [h4-k2-graph-uniformity-decision](h4-k2-graph-uniformity-decision.md)'s "branch (A) holds iff
   `CH-lambda`" against the two leaves it reads. A **new sibling**,
   [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md), now carries a
   conditional proof of `CH-lambda` (its one primitive `CHART`), so both routes to `b0` free of `d`
   have a leaf. The disagreement is resolved in form: the conclusion is `b0` free of `d` either way;
   what was open is which route one reads (section 11).
3. **The `(ERR)` split is stated, per a second new sibling.** The sibling
   [h4-k2-graph-graph-to-error-transfer](h4-k2-graph-graph-to-error-transfer.md) proves a **no-go**:
   the graph transform does **not** supply the chart error `e`; a constant `x`-row shift changes `e`
   while leaving every A1-A6 datum fixed. So `SUP_lam` is **`(ERR)`'s lam-dependent part**, not a
   consequence of the graph alone; its transfer needs the rate `c0 > q a`. `S4(EXCL)` and `SUP_lam`
   are governed by **one** exponential, the restoration estimate, which the graph consumes rather
   than supplies (section 12).

## 1. The statement

Fix unequal inner masses and the mass data of notes 183 to 185 (floor one). Let `p` be the constant
of note 183 and put, as in the k6-herman scaled chart,

    x = t/d in [2,5],   W^(lam,x) = d^(3/2) p^3 omega~(lam,d x),  tau^(lam,x) = tau(lam,d x)/d,
    nu = p^3 d^(3/2),   eps = p d,   ell = eps^12,   j = t/d.

Let `G(lambda,t) = (lambda + omega~, t + tau)` be the band return map; write the scaled map in
`(lambda,r)`, `r = W^/nu - n - gamma0`; `W^ = a^(x) + b^(lam,x)`, `a^` the lambda-mean, `b^` the
mean-free part (the twist with the graph error included), `tau^` the scaled drift. `b0, B, C_R` are
the note-185 (6) constants.

> **S4(EXCL).** There are `a, p1, d0 > 0` and constants of the graph construction
> `(kappa, M_gr, J, C, N_av)` free of `d` such that for `0 < p < p1` and every `d` in
> `exp(-a/p^3) <= d <= d0`, the exact return map of the band has a `C^5` invariant graph whose
> `C^5` distance to the zero graph `z_*` is at most `C p^(N_av-65)`, with the graph constants and
> `kappa` independent of `d` up to the single fixed exponential budget `a(B+J+10) < b0`. This is
> [r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md) section 6, statement S4.

> **SUP_lam (the k6-herman consumer).** On the same range,
>
>     tl + be := ||d_lam tau^||_{C^3} + ||b^||_{C^5}  <=  C_R (p d)^-B exp(-b0/p^3),      (SUP_lam)
>
> with `C_R, B, b0` **free of `d`**; `b^` includes the graph error. This is note 185 (6). The
> graph-gap loss `S4` is the statement that the graph construction adds only **fixed integers** to
> the exponent and the threshold, never a `d`-power that grows as `d -> 0` (sections 6, 7).

`SUP_lam` is the only `d`-dependent demand of the lambda-free Herman route
([r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) sections 6, 8, 11). With it, the
barrier of note 185 excludes a crossing on the band; without it, only for fixed `d`.

The added hypothesis of this leaf is the window condition

    (W)   nu = p^3 d^(3/2) <= m^/16,      m^ = min |(Omega^)'| on [2,5] > 3G/112.

## 2. Sources, and whether they were read

**Read in full for this pass:** [r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) (the
consumer); [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) (A1 to A6 in note 185's
chart); [h4-k2-graph-centered-twist](h4-k2-graph-centered-twist.md) (`CT`, conditional on `ROWS`);
[h4-k2-graph-uniformity-decision](h4-k2-graph-uniformity-decision.md) (branch (A)/(B)/(C), the
fixed margins); **new:** [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md)
(the conditional proof of `CH-lambda`, its one primitive `CHART`); **new:**
[h4-k2-graph-graph-to-error-transfer](h4-k2-graph-graph-to-error-transfer.md) (the no-go that the
graph does not supply the chart error, and the transfer `(T'')`); note
[184](../notes/184-b-polar-band.md) section 3 (`T = t/p^12`, the `O_d` constants — **read**, it is
the source of the `d`-dependence this leaf removes); note
[185](../notes/185-b-shrinking-band.md) sections 1 to 5 and (1) to (6), **read in full**;
[h4-k6-herman-i2-twist-error-decision](h4-k6-herman-i2-twist-error-decision.md) (`IPOLE`);
[LEAF_B.md](../../LEAF_B.md) sections H, H6, H7.

**Read in full in an earlier round, re-read this pass only through the leaves above:**
[h41-graph-transform-gap](h41-graph-transform-gap.md) (the abstract iteration, A1 to A6);
[h4-k2-graph-hyperbolicity-d-free](h4-k2-graph-hyperbolicity-d-free.md) (`kappa`); the S4 statement
in [r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md) section 6.

**Quoted, not read, and nothing rests on them beyond a named join:** notes 183 (read only through
the leaves that quote it); notes 184's other sections; notes 52, 95, 89, 100; Neishtadt 1984;
Arnold-Kozlov-Neishtadt; Hirsch-Pugh-Shub; Fenichel. Herman's theorem is the consumer, not an input
of this leaf, and is not used.

**Named `sorries` in the program (six):** `ROWS`, `CT`, `A1-A6` (the physical half of the graph
transform; its abstract iteration is standard hand functional analysis and is re-stated in section
5), `IPOLE`, `ERR`, `EXP`. **Joins made only by reading:** all of those, plus `J-KAPPA`
(`kappa = pi a0 sqrt(Lambda)/8`). A float run is used nowhere.

## 3. The window is d-free (proved)

**Lemma W.** Take `d0 <= 1` and `p <= p_W := (3G/1792)^(1/3)`. Then (W) holds for every `d <= d0`.

*Proof.* `nu = p^3 d^(3/2)`. Since `0 < d <= 1`, `d^(3/2) <= 1`, so `nu <= p^3`. Section 2 of
[r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) gives `m^ > 3G/112`; hence
`m^/16 > 3G/1792`, and `p^3 <= 3G/1792` gives `nu <= m^/16`. QED.

`p_W` depends only on the masses. So (W) introduces no `d`-floor and no `p`-dependence beyond one
mass threshold. The program checks the linear step and the concrete instance.

## 4. The chart, and the reduction to the reads

The construction runs in note 185's own chart `T = j/ell`, `ell = eps^12`, `eps = p d`, with the
normal displacement scaled by `ell` (`y = (normal)/ell`). Note 184 section 3 uses `T = t/p^12` and
carries `O_d(p^9), O_d(p^12), O_d(p^N)` — constants depending on `d`; note 185's chart removes the
`d` by the extra scale `d^13` in the base and `d^12` in the normal. In this chart
[h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) verifies A1 to A6 with constants free
of `d`. The one chart-sensitive hypothesis is **A2** (`F - id` has derivatives of orders 1 to 6 at
most `C p^9`): for a mixed derivative with `k+l >= 1`, `D_T^k D_y^l omega_NF = ell^(k+l) p^-3
d^-3/2 = eps^9 ell^(k+l-1) d^(3/2) <= eps^9 <= p^9`, the displayed `d^(3/2)` being a **positive**
power, so there is no `d`-floor. The other hypotheses: **A1** whole cylinder (note 184's plateau in
`j`); **A3** diagonal gaps `1 - kappa p^5` (the multipliers are chart-independent; `kappa` is free of
`d` because on the band `e(t)^2 >= 1/2` so `e -> 1`, not `e -> 0`, as `d -> 0`, join `J-KAPPA`), and
`D`'s derivatives `C eps^12`; **A4** nonlinear remainder `C ell = C eps^12`; **A5** forcing at the
zero graph (section 7); **A6** `p <= p0`, `p0` mass-only. This assignment is the read `A1-A6`.

**The reduction (what this leaf actually establishes).** Assembling, `S4(EXCL) + SUP_lam` follows
from the two read inputs

        [ the physical A1-A6 hold in note 185's chart ]   (read)
    AND [ (ERR) holds with d-free B, b0 and rate c0 > q a ]   (read)

together with the **proved** ledger of sections 3, 6, 7, 8: the window is `d`-free; the graph-gap
loss adds only fixed integers; the graph threshold is a fixed-rational budget `b0 > a K`, covered by
note 185's single free-`J` cutoff; and `SUP_lam` holds with `b0, C_R` free of `d`. The two read
conjuncts are the "one place the floor matters".

## 5. The abstract graph transform (h41's iteration; the hand content, re-stated)

Given A1 to A6, the graph transform `n(h) = (n_s, n_u)` with
`n_s(h) = (D_s h_s + r_s(.,h)) o f_h^-1`, `n_u(h) = D_u^-1(h_u o f_h - r_u(.,h))`, `f_h = F(.,h)`,
works as [h41-graph-transform-gap](h41-graph-transform-gap.md) proves. The proof is hand functional
analysis and re-uses nothing of the `t/p^12` chart:

* **Lemma A.** A `C^6` map `phi` with `||D phi - I||, ||D^m phi|| <= e` (`2<=m<=6`, `e <= 1/100`),
  surjective, gives `||g o phi|| <= (1+300e)||g||` by Faa di Bruno (Bell number `<= 203`).
* **Lemma B.** `psi = id + G` with `||D^m G|| <= e` is a `C^6` diffeomorphism, `||D phi - I|| <= 2e`,
  `||D^m phi|| <= B_m e`, and `|phi_1 - phi_2|_0 <= (1/(1-e))|G_1 - G_2|_0`.
* **Iteration.** On `||h|| <= rho`,
  `||n(h)|| <= (1 - kappa p^5 + C eps^9) rho + C eps^{N_av}`, and
  `|n(h1) - n(h2)|_0 <= (1 - kappa p^5 + 3 C eps^9)|h1-h2|_0`; for `C p^4 <= kappa/2` the factors
  are `<= 1 - kappa p^5/2`. The ball `rho_* = (4C/kappa) eps^{N_av-5}` is invariant for `eps` small
  enough (source: [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) equation (13)),
  and the iteration from `0` stays in it. The margin is `kappa p^5`, a `p`-power; the `eps`-powers
  enter only through the forcing `C eps^{N_av}`. Uniform `C^6` bounds and Arzela-Ascoli give a
  `C^5` limit solving the invariance equation.

No step uses the chart beyond A2's `C p^9` and A3's `kappa p^5`; both are chart hypotheses. So the
abstract iteration is **standard**, and the only read in `A1-A6` is the **physical** verification of
A1 to A6, which is genuinely a read. In original coordinates `z - z_* = P ell h_inf(lambda, j/ell)`;
five `j`-derivatives cost `ell^-5`, so `||z-z_*||_{C^5(lambda,j)} <= C eps^{N-65}` (conservative,
discarding the favourable `ell` prefactor) — the `S4(EXCL)` graph bound.

## 6. The graph-gap loss S4 is fixed integers (proved)

Two losses sit in `S4`; both are fixed for `d`.

**(a) The Neumann/fixed-point amplification.** The fixed point satisfies
`|h_inf - h_cm|_0 <= (2/(kappa p^5))|T(h_cm) - h_cm|_0`. Write `eps = p d`. The algebraic identity is

    p^-5 eps^-(B+12) = eps^-(B+17) d^5 = p^-(B+17) d^-(B+12):

the Neumann factor adds `5` to the **`p`-power** and `0` to the **`d`-power** (the `d^5` from
`p^-5 = eps^-5 d^5` cancels the `d^-5` inside `eps^-5`). The extra `p^-5` is absorbed by the
exponential: for every integer `N`, `p^-5 exp(-b0/p^3) <= C_N p^N` (take `r >= (N+5)/3` in
`exp(b0/p^3) >= (b0/p^3)^r/r!`). So the `O(p^-5)` loss is not `d`-non-uniform. The program checks
the identity, the `d`-power bookkeeping, and the absorption.

**(b) The chart integers and the exponent tag.** In note 185's chart the graph restriction and the
return to `(lambda,t)` cost only fixed derivative integers (the five `j`-derivatives cost
`ell^-5 = eps^-60`, already inside `N_av-65`), and the coordinate change costs fixed powers absorbed
in `B`. So the exponent tag of `SUP_lam` is the note-185 (6) exponent `B` plus a fixed rational;
conservatively `B_bar <= B + J + 17/2` (the siblings' value: `J` the recentring, `17/2` the chi-clock
`C^5` comparison). Since `B, J` are integers this is a fixed **half-integer** (a rational), not an
integer; **either way a fixed rational, independent of `d`** — all `SUP_lam` needs. The program
checks the fixed value.

## 7. The A5 forcing is the normal row: no base-row 1/d (repair, proved)

This section repairs the previous version's misassigned forcing. On the invariant graph the exact
return is `G(lambda,j) = (lambda + omega0(j) + e1, j + e2)`, `tau^ = e2`, `b^` the lambda-mean-free
part of `e1`; and `b^ = d^(3/2) p^3 (mean-free part of e1) = nu * O(e1)`, `nu <= 1`, so `SUP_lam` is
bounded by the return error `||e||_{C^5(lambda,j)} <= C eps^-B exp(-b0/p^3)` (the input `ERR`,
section 12).

The h41 graph transform is written in the chart `T = j/ell` as `x = (lambda,T)`,
`x+ = F(x,y)`, `y+ = D(T)y + r(x,y)`. Hypothesis A5 bounds the **normal** row `r(x,0)`: at `y = 0`
the normal-form remainder `r_NF` vanishes, so `r(x,0)` is exactly the restoration error divided by
`ell` (the `y`-scaling of the chart). The base `T`-row is not forced through a value: `F(x,0) - x`
enters only through A2's derivative bound, and the base map's value never appears in the graph
iteration.

The D4/note-185 (6) error `C eps^-B exp` lives in `C^8(j,z,lambda)`, i.e. it is a **`j`-drift**, not
a `t`-drift. In the chart a base step of the return is `delta T = delta j/ell`, and since `delta j`
is the `j`-component of the same error while `delta t = d delta j`,

    delta T = delta j / ell = delta t /(d ell) = delta y         (no 1/d),

the last equality because the normal row is `delta y = delta z/ell` with `delta z = delta j` a
component of the same `C^8` error. So the base row and the normal row carry the **same** forcing

    r(x,0) <= C eps^-B exp(-b0/p^3) * ell^-1
            = C eps^-(B+12) exp(-b0/p^3).                                              (F)

The previous version instead divided by an extra `d`, reading the base drift as `delta t/(d ell)`
with `delta t` equal to the D4 error. But `delta t = d delta j`, so that `d` cancels, and no extra
`1/d` exists (the program records the cancellation and the over-count). Since the invariant-graph
ball has radius `eps^{M_gr}`, `M_gr = N_av-5`, in the **same** chart, A5 must hold as an `eps`-power
`o(eps^{N_av})`. At the floor `d >= exp(-a/p^3)`, with `eps = p d`,

    r(x,0)/eps^{N_av} = C p^-(B+12) exp(-(b0 - a(B+12+N_av))/p^3),

which is `o(1)` iff the net exponent is positive:

    b0 > a (B + 12 + N_av).                                                            (GC)

The program checks the normal-row `d`-power `B+12`, the cancellation
`(d delta j)/(d ell) = delta j/ell`, the fixed form `eps^-B exp/ell = p^-(B+12) d^-(B+12) exp`, and
the net exponent of (GC). This restores the previous pass's `B+12+N_av`; raising it to `B+13+N_av`
was a regression grounded in a misread of the D4 error as a `t`-drift. **It is a fixed integer**, so
nothing downstream changes, and the `B+13` value would in any case have been a safe over-count.

## 8. The budget condition, and note 185's single cutoff (proved)

**(a) The budget condition (proved; `eps^-B`, no `ell`).** `SUP_lam`'s consumer needs `tl + be <=
eps* nu`, `eps*` a `d`-free number. By `SUP_lam` it suffices that
`(p d)^-B exp(-b0/p^3) <= eps* p^3 d^(3/2)`, i.e. `exp(-b0/p^3) <= eps* p^(3+B) d^(B+3/2)`. On the
floor `d^(B+3/2) >= exp(-a(B+3/2)/p^3)`, so it suffices that

    c := b0 - a(B + 3/2) > 0.                                                        (C)

**(b) One fixed cutoff covers both, because J is free (proved).** Note 185 section 5: choose an
integer `J` larger than a finite bound and then `a > 0` with `a(B+J+10) < b0`; for
`d >= exp(-a/p^3)` this makes (6) `o(eps^J)`. `J` has **no upper bound**. Take `J >= N_av+2`; then
`B+J+10 >= B+N_av+12`, so `a(B+J+10) < b0` gives, in one line, (GC) and `b0 > a(B+N_av+12) >=
a(B+3/2)` = (C). So the single cutoff `a(B+J+10) < b0` covers both. The remaining reason (`J >= 2`
alone) misses the `N_av`; with `J` free and `>= N_av+2` the claim is correct. The program checks
(8b) and its counterexample against `J >= 2`.

**The threshold is a fixed rational `K`, not a specific value.** Section 7 derives the graph
threshold in the `T = j/ell` chart as `K = B+12+N_av`. The siblings, in their own bookkeepings, give
other fixed values of the same `K`: `B+25/2` ([h4-k2-graph-uniformity-decision](h4-k2-graph-uniformity-decision.md)
section 4, the scale-optimal chart `L = C0 p^12 d^(5/2)`), `B+65` (the same leaf in note 185's
`eps^12` chart), and `2B+N_av+13` ([h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md)
section 2, applying D4 with `Q = N_av+B+13`). All are fixed rationals, independent of `d`, differing
only by where the `p^-12` normal scaling and the `ell^-1` division are counted. The first, third and
fourth are integers; `B+25/2` is a fixed half-integer. What matters is only that each is fixed.
**The value of `K` is not load-bearing**: `S4(EXCL)` needs only that `K` be fixed, because then note
185's free-`J` cutoff covers it (`J >= K - B - 10` gives `B+J+10 >= K`, so `aK <= a(B+J+10) < b0`).
The program checks all four readings.

**Consequence.** (W), (GC), and (C) are met by **one** mass-only threshold `p0`, free of `d`, on the
whole band `exp(-a/p^3) <= d <= d0`. The band is not narrowed to a `p`-power range; the floor stays
exponential. (`a` is existential in `S4(EXCL)` and H6, so choosing it small enough for the single
cutoff is allowed; `exp(-a/p^3) <= d <= d0` is nonempty for every `a > 0`.)

## 9. The exponent extraction (honest: the forms are d-free, the numbers are not extracted)

The two routes to `D4` give the exponents in closed form, both free of `d`.

**Centred route** (this leaf's primary; `CT` sections 1 to 3). The seed is
`F = exp(-b0/p^3) xi^3 f`; the halving recursion has `N = floor(1/(4 mu))`, `mu = O(p^3)`, so
`b0 = c log 2` with `c` a fixed multiple of the halving constant, free of `d`. The restoration (D4)
then gives `B, b0` free of `d`, and `C_R` is a fixed mass-only ratio.

**Lambda-clock route** (cross-check, `J-LAMBDA-CLOCK`;
[r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md)). With `m = 8`,
`M = C_M p^3`, `n = floor(c/p^3)`, `c = sigma0/(6400(m+1)C_M)`, `Theta <= 1/32`,

    b0 = 3 c = 3 sigma0/(6400(m+1) C_M),       C_R = 2 C_f g0 e^3,

explicit mass-only ratios. **Given `CH-lambda`** (section 11).

**What is extracted, and what is not.** `b0` and `C_R` have the explicit forms above. `B` is
**not** a determined number in the sources: note 185 section 4 says only "take `B` large enough to
cover these losses", so `B` is an existential large constant, and "extracting" it requires the full
derivative bookkeeping of note 185 section 4, which the source sketches rather than fixes. So:

* the **form** `C_R (p d)^-B exp(-b0/p^3)`, `B, b0, C_R` free of `d`, is established;
* the **numbers** `B` and the tube constants are **not** computed — a named gap, not hidden.

## 10. The I2 pivot (the obstruction route is decided: does not fire)

The task attaches an obstruction: *if* the centred twist error were `O(p^4/d)` below `d ~ p^4`, the
twist hypothesis `(T)` would fail, the barrier would not reach `exp(-a/p^3)`, and H6's claim would be
false. **The decision is the contrary** (`IPOLE`). The centred twist has three correction sources,
and the one relative correction that could hide a pole, `F2 = (W_f/W0)^2`, obeys
`(W0 - W_f)/W_f = (e0-e_f) cos psi / W_f` with `e0 - e_f = O(p^4 D) = O(p^4 d)` and `W_f >= c d`, so
the `1/W_f` cancels the `d` and the error is `O(p^4)`, `d`-free. The `O(p^4/d)` is the physical
`t_B = D_B` chart, valid on H6 only for `d >= C p^4`; below the floor the physical band maps to
centred `t < 0`, disjoint from H6. A correction carries `xi^-1 = q0/W` **iff** the centred error is
`O(p^4/d)` (at apocentre `W <= C d`), so the absence of a pole is exactly the absence of the
`O(p^4/d)`. The program checks the pivot. **The obstruction route does not fire**, and the honest
`d`-range is the full exponential band.

**The genuine obstruction, and why it is vacuous.** The only way `S4(EXCL)` fails while A5 held is a
`d`-loss exponent `q(d)` that grows as `d -> 0`. At the floor a factor `d^-q` is `exp(q a/p^3)`, so
the forcing exponent becomes `(q a - b0)/p^3`, nonnegative once `q a >= b0`: the exponential is
extinguished, which is **no graph at all**, not a large one (branch (B) of
[h4-k2-graph-uniformity-decision](h4-k2-graph-uniformity-decision.md) is empty). The program checks
the exponent identity. So `S4(EXCL)` is not restated with growing powers of `1/eps`. (This is one
directional: a growing `q` kills the graph; that `q` cannot grow is the fixed-`B` read.)

## 11. `CH-lambda`: the disagreement is reconciled in form (new)

The previous version carried a cross-leaf disagreement: the sibling
[h4-k2-graph-uniformity-decision](h4-k2-graph-uniformity-decision.md) states branch (A) holds **iff**
`CH-lambda` (a `d`-free holomorphic lambda-clock tube), while the two leaves the construction reads
(`CT`, `A1-A6`) are `CH-lambda`-free and derive the same `b0`-freeness from the explicit potential.
**This pass reconciles the disagreement in form**, using two leaves:

* The **new** sibling [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md)
  carries a conditional proof of `CH-lambda` — the full polydisc `sigma0`-tube, `u = 1 + A.N` and
  `R^-1 = K u/H^2` exact (so no fractional power of `u` on the tube), `f`, `X_x`, `delta_l`
  holomorphic with `|Ghat| <= 11/9 < 2`, all widths free of `d`. Its one primitive is `CHART`, and
  its interface `IC` is inherited from the parent. So the lambda-clock route to `b0` free of `d` now
  has its own conditional leaf, not just an "open statement".
* The **centred** route (`CT`, this leaf's primary) derives `b0`-freeness from the explicit potential
  and `ROWS`, with no `CH-lambda`.

Both routes agree on the **conclusion** (`b0` free of `d`) and on the **form** of `b0` (a mass-only
ratio of the halving/clock constants). They differ only in which is the premise: the centred route
needs `ROWS` and the two physical half-proofs; the lambda-clock route needs `CH-lambda`'s `CHART`.
So the "disagreement" is not a contradiction; it is two conditional routes. This leaf takes the
centred route because `CT` and `A1-A6` are the leaves it reads, and names `CH-lambda` as the
cross-check. **The residual is only that the two routes are not shown to be the same**; it is a
join of method, not of conclusion, and it is listed in section 14.

## 12. The `(ERR)` split, and the transfer `(T'')` (new)

The **new** sibling [h4-k2-graph-graph-to-error-transfer](h4-k2-graph-graph-to-error-transfer.md)
proves a **no-go**: the graph transform constrains the map's `x`-row only through the *derivatives*
of `F - id` (A2) and its *finiteness* (A1); the `x`-row's *values* are free, so a constant shift
`F_c = F_0 + c` has the **same** A1 to A6 data and the **same** graph `h_inf = 0`, while the chart
error `e1 = c_1` ranges over `R`. Hence `||e||` is **not** a function of the A1 to A6 data, and no
estimate from `h_inf` bounds `||e||`. The graph supplies only the **frequency** part of `e1`
(`M_NF` evaluated on the graph vs at `z_*`); the **restoration** part needs the separate estimate

    (ERR)   the exact map minus the normal form, on the graph, is C p^-m d^-q exp(-c0/p^3),
            c0 free of d, q a fixed power (sharpest sibling value q = 5/2).

`SUP_lam` **is** `(ERR)`'s lam-dependent part, not a consequence of the graph alone. So the honest
dependency picture of `S4(EXCL)+SUP_lam` is: `(ERR)`'s `y`-row forces the graph (A5) and its
frequency part; `(ERR)`'s `x`-row is the restoration, which is `SUP_lam`. Both are `(ERR)`. The
transfer `(T'')` is: given `(ERR)`, `||e||_{C^5} <= C p^-m exp(-(c0 - q a)/p^3)`, small for small `p`
iff

    c0 > q a.                                                                        (R')

The H6 cutoff `a = c0/N_H` with `N_H = B+J+11 >= 18` gives `a < 2c0/5 = c0/q`, so (R') holds. The
program checks the net exponent. So `SUP_lam` adds **no** hypothesis beyond the rate `c0 > q a` that
the chart already needs — but it **does** need `(ERR)` as a separate input, which is the honest
correction of section 12 over the previous pass's implicit assumption.

## 13. Assembling the lemma, and what it carries to the parent

Assembling sections 3, 6, 7, 8, 9, 11, 12: on `exp(-a/p^3) <= d <= d0`, with the window (W), the
exact return map of the band has a `C^5` invariant graph within `C p^(N_av-65)` of `z_*`, with
`d`-free constants and `kappa = pi a0 sqrt(Lambda)/8`, and `SUP_lam` holds with `C_R, b0` free of `d`
and the single fixed cutoff `a(B+J+10) < b0` (with `J >= N_av+2`) covering both the graph threshold
`b0 > a(B+12+N_av)` and the budget condition `b0 > a(B+3/2)`. **Given `ROWS`, `CT`, `A1-A6`,
`IPOLE`, `ERR`**, this is `S4(EXCL)` and `SUP_lam`.

**Carried to the parent (H6).** With `SUP_lam`, the lambda-free Herman step of
[r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) section 6 runs at the threshold `5/16`
(the licensed pair `(5, 0.154)`; the printed `29/80` needs the unproved statement L) on the whole
band, and the barrier of note 185 excludes a crossing there. The honest `d`-range is the full
exponential band: the I2 obstruction does not fire, and the remaining breaks are the reads of
`ROWS`, `CT`, `A1-A6`, `IPOLE`, `ERR`. If `ROWS` (or `ERR`) failed, the invariant graph or `SUP_lam`
would not be obtained by this route and H6's graph step would be open — that consequence is stated,
not hidden.

## 14. What is shown, and what is not

**Proved here (hand, with the scalar and exponent arithmetic in the program):**

* the window (W) is `d`-free (section 3);
* the graph-gap Neumann factor adds `0` to the `d`-power, and the `p^-5` is absorbed (section 6a);
* **A5's forcing is the normal row `C eps^-(B+12) exp`; the D4 error is a `j`-drift and the base
  row adds no `1/d`, so the binding integer is `B+12+N_av`** (section 7; the earlier `B+13+N_av` was
  a misassigned over-count, withdrawn);
* **note 185's single cutoff `a(B+J+10) < b0`, with `J >= N_av+2`, covers both the graph threshold
  and the budget condition `b0 > a(B+3/2)`** (section 8);
* **the graph threshold is a fixed-rational budget `b0 > a K`, and one cutoff covers every sibling
  reading of `K`** (`B+12+N_av`, `B+25/2`, `B+65`, `2B+N_av+13`) (section 8);
* the tag `B_bar <= B + J + 17/2` is a fixed half-integer (a rational) (section 6b);
* the `1/W` pole and `O(p^4/d)` are the same object, so the obstruction route is decided (section
  10);
* the forms `b0 = 3 sigma0/(6400(m+1)C_M)`, `C_R = 2 C_f g0 e^3` are `d`-free (section 9);
* the transfer rate `c0 > q a` (section 12).

**Not shown (named `sorry` or join):**

* **`ROWS`**: the leading divided return field of note 183 (2), read not rederived.
* **`CT`**: `D1` to `D4` of centered-twist — a sibling hand proof, read, itself conditional on `ROWS`.
* **`A1-A6`**: the physical verification of A1 to A6 in note 185's chart — read from
  graph-transform; the abstract iteration is standard hand functional analysis (section 5), not
  machine checked.
* **`IPOLE`**: the no-pole decision — a sibling hand proof, read, itself conditional on five reads.
* **`ERR`**: the restoration estimate — read from graph-to-error-transfer, itself conditional on
  `ROWS`/`CT` and the flux input; the graph does not supply it.
* the numerical values of `B` and the tube constants (section 9);
* the two routes to `b0`-freeness (`CT` vs `CH-lambda`) are not shown to be the same (section 11);
* `exp` beats every fixed power (textbook);
* a second-agent check of this whole argument.

Under the strict rule (a second agent checks the whole argument sound, no `sorry`, no read-only
join, no open reduction, no missing case) this leaf is **not closed**. It is **proved-conditional**,
now with the misassigned base-row forcing repaired and the two new siblings reconciled.

## 15. Program

    uv run chemlean three_bodies/leaves/h4-k6-herman-d-uniform-graph-s4excl.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-d-uniform-graph-s4excl.chem.py

Exact outputs are recorded in the returned structured result. The program checks scalar identities
and exponent arithmetic only: the window; the graph-gap `d`-power identity with the `+12`; the
absorption of `p^-5`; **the normal-row forcing `eps^-B exp/ell = p^-(B+12) d^-(B+12) exp` with
`d`-power `B+12`, the base row's `j`-drift cancellation `(d delta j)/(d ell) = delta j/ell` showing
there is no extra `1/d` (with a witness for the withdrawn `d^-1` reading), and the graph threshold
`b0 > a(B+12+N_av)`**; the budget cutoff; **that
note 185's single cutoff covers both given `J >= N_av+2`, and that `J >= 2` alone does not**; **that
one cutoff covers every fixed sibling reading of `K`**; the fixed exponent ledger; the `(ERR)` rate
`c0 > q a`; the `1/W`-pole pivot; the branch-(B) exponent identity; and the `d`-freeness of `b0` and
`C_R`. It proves no analysis, no derivative estimate and no dynamics; those are the hand proofs
above or the named reads. No float run is used. No other file is edited, and no commit is made.
