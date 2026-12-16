# r2-g10-textbook-interval-newton-crossing

Status: **proved, in a corrected form.** The stated lemma has three wrong
claims (see "What was wrong"). The corrected statement below is shown by
hand, with the algebra steps run in the `.totum.py`. Two textbook facts
(mean value theorem, intermediate value theorem) are named `sorry`s.

Serves `g10-textbook`. It can replace the sorries
`transversal_first_crossing_enclosure` (a7) and
`exit_time_enclosure_by_interval_newton` (s2) only with the extra
hypothesis H3 below, which those leaves must supply.

## Joins and sources

Joins made by reading, not checked by a program:

1. MVT and IVT are used as textbook facts (`sorry` in the program).
2. The `.totum.py` checks one sample point: `s` stands for `g'(xi)`.
   That `g(c) = s (c - t*)` with `s` in `G'(X)` is the MVT join.
3. Interval division by a positive interval is the textbook rule
   `c - g/[lo,hi]`, with ends `c - g/lo` and `c - g/hi` when `g > 0`
   and the two swapped when `g < 0`. Not run.
4. The case `d < 0` is checked for Part 1 and Part 2 in the program.
   The mirror `d < 0` in Part 3 and Part 4 is by `t -> -t`, by hand.
5. That the enclosure `G'(X)` of the true `g'` is sound (`g'(X)` lies
   inside it) is an input. How it is made (flow map, Taylor model) is
   not here.

Sources: Moore, Kearfott, Cloud, *Introduction to Interval Analysis*,
and Neumaier, *Interval Methods for Systems of Equations*, are
**recalled, not read**. Nothing here rests on them. The proofs below are
self-contained apart from MVT and IVT (textbook, not looked up).
No float run is used.

## Setting

`g : [a,b] -> R` is C^1. Hypotheses:

* H1. `g(a) < 0 < g(b)`.
* H2. `g'(t) >= m > 0` for all `t` in `[a,b]`.
* H3 (first crossing). `[a,b]` is the whole window in which "first" is
  asked. The earlier part is inside it: `a` is the start time.

For an interval `X = [x1,x2]` inside `[a,b]` with width `w = x2 - x1`
and midpoint `c`, a **derivative enclosure** is an interval
`G'(X) = [lo, hi]` with `g'(X)` inside it and `lo >= m`. This holds if the
enclosure is inclusion-monotone and `G'([a,b])` has left end `m`. Then
`0 < m <= lo <= hi < infinity`. The interval Newton operator is

    N(X) = c - g(c) / G'(X).

## Theorem (corrected)

(T0) `g` has exactly one zero `t*` in `[a,b]`, and `g < 0` on `[a,t*)`
before it, `g > 0` on `(t*,b]` after it.

(T1) For every `X` inside `[a,b]` with `t*` in `X`:
`t*` lies in `N(X)`. So `t*` lies in `N(X) cap X`, which is a non-empty
interval.

(T2) `N(X)` need not be inside `X`. The claim "N(X) maps X into itself"
is **false**. But `N(X) cap X` lies in one half of `X`, so

    width(N(X) cap X) <= width(X) / 2.

(T3) `width(N(X)) <= width(G'(X)) * width(X) / (2 lo)`. If
`width(G'(X)) <= L * width(X)` (a Lipschitz-type enclosure) then
`width(N(X)) <= (L / (2 m)) * width(X)^2`. This is quadratic.

(T4) (sharper constant, optional) with `r = hi/lo`,

    width(N(X) cap X) <= width(X) * r (r - 1) / (2 (r^2 - r + 1)) < width(X)/2.

(T5) Let `X_0 = [a,b]` and `X_{k+1} = N(X_k) cap X_k`. Then `t*` is in
every `X_k`, `X_{k+1}` is inside `X_k`, and `width(X_k) <= (b-a) / 2^k`.
So `X_k` converges to `{t*}`. Also `width(X_{k+1}) <= (L/(2m)) width(X_k)^2`
when the Lipschitz-type bound holds.

(T6) (crossing time from a function enclosure) Let `Ghat(t)` be an
interval with `g(t)` in `Ghat(t)` and `width(Ghat(t)) <= w` for each
`t` in `[a,b]`. Let `T = {t : 0 in Ghat(t)}`. Then `t*` is in `T`, and
every `t` in `T` has `|t - t*| <= w/m`. So `hull(T)` has width at most
`2w/m`. Only H2 is used, not `M`.

## Proofs

**T0.** By H1 and IVT (`sorry intermediate_value_theorem`) a zero
exists. If `u < v` in `[a,b]`, MVT gives `g(v) - g(u) = g'(xi)(v - u) >=
m (v-u) > 0`. So `g` is strictly increasing. So the zero is unique,
`g < 0` before it, `g > 0` after it. Note: this uses H2 on all of
`[a,b]`. That is what makes "first".

**T1.** Let `d = c - t*`. By MVT (`sorry mean_value_theorem`) there is
`xi` between `c` and `t*` (so in `X`) with `g(c) = g(c) - g(t*) =
g'(xi) d`. Put `s = g'(xi)`. Then `s` is in `g'(X)` inside `[lo,hi]`.

* `d = 0`: `g(c) = 0`, `N(X) = {c} = {t*}`.
* `d > 0`: `g(c) = s d > 0`. `N(X) = [c - g(c)/lo, c - g(c)/hi]`.
  Low end `- t* = d - s d / lo = d (1 - s/lo) <= 0` since `s >= lo`.
  High end `- t* = d - s d / hi = d (1 - s/hi) >= 0` since `s <= hi`.
  So `t*` is in `N(X)`. (Program:
  `newton_interval_contains_the_zero_right_of_it`.)
* `d < 0`: `g(c) = s d < 0`. `N(X) = [c - g(c)/hi, c - g(c)/lo]`, and the
  same two inequalities hold with the signs of `d` and `g` reversed.
  (Program: `newton_interval_contains_the_zero_left_of_it`.)

Since `t*` is in `X` and in `N(X)`, it is in the intersection.

**T2, the false claim.** Counterexample, exact (program
`newton_image_can_leave_x`). `g(t) = t + 9 t^3`, `g' = 1 + 27 t^2 >= 1`.
`X = [-1, 2]`, `t* = 0`, `c = 1/2`, `G'(X) = [1, 109]` (true range of
`g'` on `X` is exactly that). `g(c) = 13/8`. `N(X) = [1/2 - 13/8, 1/2
- 13/872] = [-9/8, ...]`, and `-9/8 < -1`. So `N(X)` is not inside `X`.
This is why the Moore existence test `N(X)` inside `X` is a *test*, not
an automatic fact; we use the intersection.

Halving: if `g(c) > 0` every point of `N(X)` is `c - g(c)/s` with
`s > 0`, so it is below `c` (program
`intersection_lies_left_of_the_midpoint_when_g_positive`). So
`N(X) cap X` is inside `[x1, c]`, which has width `w/2`. If `g(c) < 0`
it is inside `[c, x2]` (mirror theorem in the program). If `g(c) = 0`
it is the point `c`. In each case width at most `w/2`. This needs no
bound on `M`. (It is the same as bisection at the midpoint, but the
interval we keep is chosen by the sign of `g(c)`, and `N` can shrink
more.)

**T3.** `N(X)` has width `|g(c)| (1/lo - 1/hi) = |g(c)| (hi - lo)/(lo hi)`
(program `width_of_quotient_identity`). By MVT as in T1,
`|g(c)| = s |d| <= hi |d| <= hi w / 2`, because `t*` in `X` gives
`|d| <= w/2`. So the width is at most `(hi w/2)(hi - lo)/(lo hi) =
w (hi - lo)/(2 lo)` (program
`width_of_n_is_at_most_width_of_g_prime_times_w_over_two_lo`).
With `hi - lo <= L w` and `lo >= m`: at most `L w^2 / (2 m)` (program
`quadratic_step_from_lipschitz_enclosure`).

**T4.** Case `d > 0` (the other is the mirror). Two bounds hold on the
width of `N(X) cap X`. (i) Its upper end is `c - g(c)/hi <= c - lo d / hi
= c - d/r`, because `g(c) >= lo d`; its lower end is at least `x1`. So the
width is at most `c - d/r - x1 = w/2 - d/r`. (ii) It is at most the width
of `N(X)`, which is `<= d (r - 1)` since `g(c) <= hi d`. The first falls
and the second rises in `d`, so the larger of the two minima is where
they meet, `d = w r / (2 (r^2 - r + 1))`, with value `w r (r-1) / (2 (r^2 -
r + 1))`. The program checks only the last step, that this factor is
below `1/2` (`refined_factor_is_below_one_half`). The rest is hand. T4 is
not needed for T5.

**T5.** Induction. `t*` in `X_0`. If `t*` in `X_k` then `t*` in `N(X_k)`
(T1) and so in `X_{k+1}`. `X_{k+1}` is inside `X_k` by definition and
has width at most half (T2). So `width(X_k) <= (b-a)/2^k`. The nested
intervals all contain `t*`, so they converge to it. The quadratic bound
follows from T3 since `X_{k+1}` is inside `N(X_k)`.

**T6.** `t*` is in `T` because `0 = g(t*)` is in `Ghat(t*)`. For `t` in
`T`, both `g(t)` and `0` are in `Ghat(t)` which has width `<= w`, so
`|g(t)| <= w`. MVT gives `g(t) = s (t - t*)` with `s >= m`, so
`m |t - t*| <= |g(t)| <= w` (program
`small_residual_means_close_to_the_zero`). Hence `|t - t*| <= w/m`.

## What was wrong in the stated lemma

1. "N(X) maps any X containing t* into itself": false. Counterexample
   above. Correct: `t*` is in `N(X) cap X`.
2. "width(N(X)) <= width(X) (1 - m/M)": false for `N(X)` alone in general
   (`N(X)` can be wider than `X`; the example has `M = 109 m`. No threshold
   such as `M > 3 m` is shown here). Program
   `width_of_n_alone_can_exceed_width_of_x`: `g = t + 9 t^3`, `X = [0,2]`,
   `t* = 0`, `c = 1`, `G'(X) = [1,109]`: `width N(X) = 1080/109`, but
   `w (1 - 1/109) = 216/109`. For the intersection a linear contraction
   holds, in fact with factor `1/2` (T2), independent of `m/M`.
   The quadratic form (T3) is stated with `width(G'(X))`, not as the
   garbled expression in the request.
3. "first crossing follows": not implied by local transversality.
   Program `local_transversality_does_not_give_first_crossing`:
   `g = (t-1)(t-2)(t-3)` on `[0,4]` has `g(0) = -6 < 0 < g(4) = 6` and
   `g'(3) = 2 > 0`, but `g(1) = 0` with `1 < 3`. Interval Newton on
   `[5/2, 7/2]` finds `3`, not the first crossing. The hypothesis H2
   fails on `[0,4]` (`g'(3/2) = -1/4`). So first-crossing needs
   `g' >= m > 0` on the whole `[a, t*]` (or `g < 0` on `[a, t*)` shown
   otherwise). This is H2 here, an input that the a7 and s2 leaves must
   certify on the whole window, for example by an enclosure of `g'`
   over the whole time interval. A test at `t*` alone is not enough.

## Consequences for the two sorries

* Both reduce to: certify H1 and H2 on the whole window, then T5 gives
  an enclosure of width `(b-a)/2^k` after `k` steps, and T6 gives the
  effect of an enclosure width `w` of the flow map: crossing time within
  `w/m`.
* Not shown here: that the validated-flow enclosure `Ghat` and `G'`
  exist and are sound. That is `validated_enclosure_width_tends_to_zero`
  of s2, separate.
* Exact arithmetic on the endpoints is assumed. With outward rounding
  the same proofs hold with `lo` rounded down and `hi` rounded up and
  `c - g(c)/G'` computed with outward rounding; the intersection with
  `X` still contains `t*`. Rounding is not modelled here (hand join).

## Checks

`uv run totum three_bodies/leaves/r2-g10-textbook-interval-newton-crossing.totum.py`
runs 14 theorems; two rest on `sorry` (MVT, IVT) and nine on the given
assumptions. `--sorries` lists exactly `mean_value_theorem` and
`intermediate_value_theorem`.
