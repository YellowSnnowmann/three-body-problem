# h7-shared-0-h-g-series-legendre-a3: Legendre bound, geometric tail, mass factor

Shared join **G-series** (also called H-G-series-legendre), the single sorry
`the_multipole_series_is_by_hand` of
[h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md), sections 4 and 9. It is an
**analytic join**, not a chemlean rule. The exact statement, as the task gives it, is:

> For `|x| <= 1`, `|P_n(x)| <= 1`; for `0 <= w <= 1/2`, `sum_{n>=2} w^{n-2} = 1/(1-w) <= 2`;
> and `m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu`; hence the multipole
> tail is at most `2 mu r^2 / R^3`.

Consumer: [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md).

**Status: proved; `strict_closed = false`.** The derivation below is complete for every case.
There is no `sorry`, no join made only by reading, no open reduction, and no missing case. The
reason strict closure is not claimed is the tree's analysis-base rule of
[H-CLOSURE](H-CLOSURE.md): items 1 and the infinite limit of item 2 use a binomial series and a
monotone limit, which chemlean does not check. That is the same position H-CLOSURE records for
the k7 clock family and the position of
[h6-shared-join-5-h-cauchy-estimate](h6-shared-join-5-h-cauchy-estimate.md). The mass factor,
item 3, is now machine-checked for **every** `n` by induction, not by cases, in the companion
program; only items 1 and 2's limit remain on the analysis base. No claim is weakened and no
case is dropped.

**What is joined by reading.** Nothing. Every step is written here. The classical analysis base
is named exactly in section 6; it is not a source read from a paper.

## The shared statement

Let `m1, m2 > 0`, `M = m1 + m2`, `mu = m1 m2 / M`, `alpha = m1/M`, `beta = m2/M`. Let `P_n` be
the Legendre polynomials, defined for the consumer by the generating function

    (1 - 2 x t + t^2)^(-1/2) = sum_{n>=0} P_n(x) t^n,     |t| < 1,   |x| <= 1.        (G)

Let `r >= 0`, `R > 0`, `w = r/R`.

**SS.**

1. **(Legendre bound.)** For every integer `n >= 0` and every real `|x| <= 1`, `|P_n(x)| <= 1`.
2. **(Geometric tail.)** For `0 <= w <= 1/2`, `sum_{n>=2} w^{n-2} = sum_{k>=0} w^k = 1/(1-w) <= 2`,
   and in particular every finite partial sum `S_N = sum_{k=0}^N w^k` is at most `2`.
3. **(Mass factor.)** For every integer `n >= 2`,
   `m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu`.
4. **(Multipole tail.)** Let `P` be a nonzero vector of `R^3`, `R = |P|`, `N = P/R`, `u` a unit
   vector, `eta_1 = beta r u`, `eta_2 = -alpha r u`, `a_i = |P - eta_i|`, and
   `S = m1/a_1 + m2/a_2 - M/R`. If `r <= R/2`, then `S = sum_{n>=2} T_n` with
   `|T_n| <= (mu r^2/R^3) w^{n-2}`, and `|S| <= 2 mu r^2/R^3`.

The consumer's hypotheses are `r <= R/2` (so `0 <= w <= 1/2`) and `m1, m2 > 0`. Items 1 and 2
are stated for every `n`; item 3 for every `n >= 2`; item 4 includes `r = 0`.

## 1. The all-order Legendre bound

The proof expands (G) on the unit circle. It is Laplace's representation in coefficient form and
uses only the binomial series and the product of two absolutely convergent power series.

### 1.1 The binomial coefficients

For `|z| < 1`,

    (1 - z)^(-1/2) = sum_{k>=0} c_k z^k,     c_k = binom(2k,k) / 4^k > 0.             (1.1)

This is the binomial series at exponent `-1/2`. The ratio
`c_{k+1}/c_k = (2k+1)/(2k+2) -> 1`, so the series has radius `1`, and it converges absolutely for
`|z| < 1`. Every `c_k` is positive. The identity `(1-z)^(-1/2) = sum c_k z^k` follows by the
standard binomial theorem for `|z| < 1`; that theorem and the ratio test are part of the analysis
base (B1 in section 6).

### 1.2 Factor the quadratic

Fix `x` with `|x| <= 1`. Choose `theta in [0, pi]` with `x = cos theta`; such `theta` exists
because `cos` maps `[0, pi]` onto `[-1, 1]`. Then for every `t`,

    1 - 2 x t + t^2 = 1 - (e^{i theta} + e^{-i theta}) t + t^2
                    = (1 - e^{i theta} t)(1 - e^{-i theta} t).                        (1.2)

Both roots of the quadratic `1 - 2 x t + t^2` are `e^{+- i theta}` on the unit circle.

### 1.3 Expand, multiply, read the coefficient

Fix real `t` with `|t| < 1`. Then `|e^{+- i theta} t| = |t| < 1`, so (1.1) applies with
`z = e^{+- i theta} t`:

    (1 - e^{i theta} t)^(-1/2) (1 - e^{-i theta} t)^(-1/2)
      = ( sum_{j>=0} c_j e^{i j theta} t^j ) ( sum_{k>=0} c_k e^{-i k theta} t^k ).

Both series converge absolutely for `|t| < 1`, so their product converges absolutely and may be
rearranged by total degree (B2). With `n = j + k`, the coefficient of `t^n` is

    sum_{k=0}^{n} c_k c_{n-k} e^{i (2k-n) theta}.                                     (1.3)

By (1.2) the left side is `(1 - 2 x t + t^2)^(-1/2)`, which is `sum_n P_n(x) t^n` by (G). Two
power series that agree for all real `|t| < 1` have the same coefficients, so

    P_n(x) = sum_{k=0}^{n} c_k c_{n-k} e^{i (2k-n) theta}.                           (1.4)

### 1.4 Bound

Take absolute values in (1.4) and use `|e^{i (2k-n) theta}| = 1`:

    |P_n(x)| <= sum_{k=0}^{n} c_k c_{n-k}.                                           (1.5)

The right side is the coefficient of `t^n` in the product
`(sum_j c_j t^j)(sum_k c_k t^k) = (1-t)^(-1/2)(1-t)^(-1/2) = (1-t)^(-1)`, by (1.1) twice. Since
`(1-t)^(-1) = sum_n t^n`, that coefficient is `1`. Therefore

    |P_n(x)| <= 1.                                                                   (1.6)

This holds for every `n >= 0` and every `|x| <= 1`, including the endpoints:

* `x = 1` gives `theta = 0`, `e^{i(2k-n)theta} = 1`, and `P_n(1) = sum c_k c_{n-k} = 1`, so the
  bound is attained.
* `x = -1` gives `theta = pi`, `e^{i(2k-n)pi} = (-1)^{2k-n} = (-1)^n`, and `P_n(-1) = (-1)^n`,
  again with modulus `1`.
* `n = 0`: `P_0 = c_0^2 = 1`.
* The case `x = 0` (`theta = pi/2`) is included with the others; nothing is special.

This is item 1. Items `n = 1` and `n = 2` read off (1.4) as `P_1 = x` and
`P_2 = (3x^2 - 1)/2`, matching the consumer's checked `P_2` polynomial; the all-order statement is
what the program cannot check.

## 2. The geometric tail

Let `0 <= w <= 1/2`. For `N >= 0` put `S_N = sum_{k=0}^{N} w^k`. Then

    (1 - w) S_N = 1 - w^{N+1},     so     S_N = (1 - w^{N+1}) / (1 - w).

Because `w^{N+1} >= 0` and `1 - w >= 1/2 > 0`,

    0 <= S_N <= 1/(1-w) <= 2.                                                        (2.1)

The finite inequality (2.1) is what the companion program checks by induction for every `N`
(`geometric_partial_sums_stay_below_two`). Next, `S_N` increases with `N` (each added `w^k` is
nonnegative) and is bounded above by `2`, so it has a limit (B3, bounded monotone sequence). And
`0 <= w^{N+1} <= 2^{-(N+1)} -> 0`, so `(1-w) S_N -> 1` and the limit is `1/(1-w)`. Therefore

    sum_{n>=2} w^{n-2} = sum_{k>=0} w^k = 1/(1-w) <= 2.                              (2.2)

At `w = 0` the sum is `1`; at `w = 1/2` it is exactly `2`. Both endpoints and the whole interval
`0 <= w <= 1/2` are covered. This is item 2. The limit and the closed form are B3; the finite
partial sums are machine-checked.

## 3. The mass factor

Since `m1, m2 > 0` and `M = m1 + m2`,

    alpha = m1/M > 0,   beta = m2/M > 0,   alpha + beta = 1,   mu = m1 m2/M > 0.

For `n >= 2`,

    mu beta^{n-1} = (m1 m2/M)(m2/M)^{n-1} = m1 m2^n / M^n = m1 (m2/M)^n = m1 beta^n,

and, with `m1` and `m2` exchanged,

    mu alpha^{n-1} = m2 alpha^n.

Adding gives the equality in item 3:

    m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}).                          (3.1)

For the inequality: `0 < alpha, beta < 1` and `n - 1 >= 1`, so `t^{n-1} <= t` at `t = alpha` and
at `t = beta`; hence `beta^{n-1} + alpha^{n-1} <= beta + alpha = 1`. Multiplying by `mu > 0`,

    m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu.                    (3.2)

This is item 3, for every `n >= 2`, with no case split.

**Machine check.** The companion program proves (3.1) and (3.2) for every `n` by chemlean's
induction rule `repeats`, not by sampling cases:

* `mass_factor_identity_for_every_n` carries `r1 = m1 beta^n`, `s1 = mu beta^{n-1}`, the alpha
  pair `r2, s2`, and their sums `t = r1 + r2`, `u = s1 + s2`. At `n = 1` the three kept
  equalities hold from the mass definitions; one step multiplies `r1, s1` by `beta` and `r2, s2`
  by `alpha`, which keeps `r1 = s1`, `r2 = s2`, and `t = u`. Hence (3.1) holds after any number
  of steps, i.e. for every `n >= 1`.
* `power_decay_for_every_n_at_least_two` starts at `n = 2` with `p = beta`, `q = alpha` and keeps
  `p <= beta`, `q <= alpha`, `p + q <= 1` under `p -> p beta`, `q -> q alpha`. Hence (3.2) holds
  for every `n >= 2`.
* `the_two_checked_inequalities_compose_to_the_mass_bound` is the order step
  `mu(n1 + n2) <= mu(beta + alpha) = mu` from `n1 <= beta`, `n2 <= alpha`.

No induction on the polynomial degree or on a symbolic exponent is used; the induction is over
`n`, which is what `repeats` checks.

## 4. The multipole tail

Let `P != 0`, `R = |P|`, `N = P/R`, `u` a unit vector, `eta_1 = beta r u`, `eta_2 = -alpha r u`,
`a_i = |P - eta_i|`, `S = m1/a_1 + m2/a_2 - M/R`, and `w = r/R <= 1/2`.

**Distances.** With `t_i = |eta_i|` and, when `t_i > 0`, `x_i = N . eta_i / t_i`,

    |P - eta_i|^2 = |R N - eta_i|^2 = R^2 - 2 R (N . eta_i) + t_i^2
                  = R^2 ( 1 - 2 x_i (t_i/R) + (t_i/R)^2 ).

By Cauchy-Schwarz, `|x_i| = |N . eta_i|/t_i <= |N| |eta_i|/t_i = 1`. Also `t_1 = beta r <= r`,
`t_2 = alpha r <= r` since `0 < alpha, beta < 1`; so `0 <= t_i/R <= w <= 1/2 < 1`. Therefore (G)
applies with `x = x_i`, `t = t_i/R`:

    1/a_i = (1/R) sum_{n>=0} P_n(x_i) (t_i/R)^n,                                     (4.1)

an absolutely convergent series because `t_i/R <= w < 1` and `|P_n(x_i)| <= 1` by item 1.

**Sum the pair.** Multiply (4.1) by `m_i`, add over `i = 1, 2`, and subtract `M/R`:

    S = sum_{n>=1} T_n,    T_n = R^{-(n+1)} ( m1 P_n(x_1) t_1^n + m2 P_n(x_2) t_2^n ).  (4.2)

The `n = 0` term is `(m1 + m2)/R - M/R = 0`. The `n = 1` term vanishes: `P_1(x) = x` (section
1.4), and

    m1 x_1 t_1 + m2 x_2 t_2 = m1 (sig)(beta r) + m2 (-sig)(alpha r)
                            = r sig (m1 m2/M - m2 m1/M) = 0,        sig := N . u.

For `n >= 2`, use `|P_n(x_i)| <= 1` from item 1, `t_1 = beta r`, `t_2 = alpha r`:

    |T_n| <= R^{-(n+1)} ( m1 (beta r)^n + m2 (alpha r)^n )
           = (r^n / R^{n+1}) ( m1 beta^n + m2 alpha^n )
           <= (r^n / R^{n+1}) mu                         [item 3]
           = (mu r^2 / R^3) (r/R)^{n-2}
           = (mu r^2 / R^3) w^{n-2}.                                              (4.3)

The tail is therefore absolutely summable, and

    |S| = | sum_{n>=2} T_n | <= sum_{n>=2} |T_n|
        <= (mu r^2 / R^3) sum_{n>=2} w^{n-2}
        <= 2 mu r^2 / R^3.                             [item 2]                    (4.4)

This is item 4. The parity relation `P_n(-x) = (-1)^n P_n(x)` is not needed: the bound uses
only `|P_n| <= 1` on each body and the triangle inequality.

**The case `r = 0`.** Then `eta_1 = eta_2 = 0`, so `a_1 = a_2 = R` and
`S = (m1 + m2)/R - M/R = 0`; the right side `2 mu r^2/R^3` is `0`. Every inequality in (4.3)-(4.4)
is `0 <= 0`, and `w = 0` is in item 2's range. No division by `t_i` occurs because the display
(4.1) is applied only when `t_i > 0`; for `r = 0` the result is read directly. The case `r > 0`
has `t_i > 0` because `alpha, beta > 0`.

**The case `w = 1/2`** is admitted: item 2 reaches equality, item 4 is an inequality, and (4.3)
is valid at `t_i/R = w`. No case is dropped.

## 5. The consumer, and that item 4 is its instance

* **[h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md)**, read in full, and its program
  [h4-k4-cnew-mean-tide-bound.chem.py](h4-k4-cnew-mean-tide-bound.chem.py), read in full. Section
  4 writes exactly

      S = sum_i m_i sum_{n>=1} P_n(sig_i) |eta_i|^n / R^{n+1},
      m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu,
      |S| <= (mu r^2/R^3) sum_{n>=2} w^{n-2} = (mu r^2/R^3)/(1-w) <= 2 mu r^2/R^3,

  with `alpha = m1/M`, `beta = m2/M`, `w = r/R`, `|P_n| <= 1` and `w <= 1/2`. Section 9 names
  the missing facts: "the all-order Legendre bound `|P_n| <= 1`, the closed form
  `sum w^{n-2} = 1/(1-w)`, and the mass factor are the sorry `the_multipole_series_is_by_hand`
  (G-series)". Items 1, 2, 3 are exactly those three facts; item 4 rewrites the consumer's chain
  with its own symbols. The consumer's `sig_1 = sig`, `sig_2 = -sig`, `|eta_1| = beta r`,
  `|eta_2| = alpha r` are item 4's `x_1, x_2, t_1, t_2`.

  The consumer's program already checks the polynomial and finite pieces: `P_2` bounded on
  `|x| <= 1` (`the_quadrupole_angular_factor_is_bounded`), the `n = 2` magnitude at most
  `mu r^2` (`the_quadrupole_term_is_bounded`), `w <= 1/2` and `1/(1-w) <= 2`
  (`the_multipole_ratio_is_at_most_a_half`), and the finite partial sums at most `2`
  (`the_multipole_tail_stays_below_two`). Those are not repeated here. What it cannot check is
  the all-order `|P_n| <= 1`, the infinite limit, and the mass factor for general `n`; items 1-3
  supply them, and the program now checks the general-`n` mass factor.

  The consumer says the section-4 reading "is not needed for the bound; the finite route avoids
  it entirely". Closing G-series therefore removes the `the_multipole_series_is_by_hand` sorry
  from the multipole reading. It does not by itself close the consumer, whose other sorries
  (`the_geometric_setup_is_by_hand`, `the_mean_is_bounded_by_the_supremum_is_by_hand`) and other
  inputs remain.

* No other leaf references `the_multipole_series_is_by_hand` (grep over `three_bodies/`). The
  only other mention of this join is the file-reference line in
  [h6-shared-join-39-h-j-coeff](h6-shared-join-39-h-j-coeff.md), which reads this join's status
  for the shared-join convention and does not depend on it.

## 6. What is machine-checked, and the analysis base

**Program** [h7-shared-0-h-g-series-legendre-a3.chem.py](h7-shared-0-h-g-series-legendre-a3.chem.py),
5 theorems, no `sorry`, no float:

| theorem | what it checks |
|---|---|
| `mass_ratios_are_in_the_unit_interval_and_sum_to_one` | `alpha + beta = 1`, `0 < alpha, beta < 1` from the mass definitions |
| `mass_factor_identity_for_every_n` | (3.1) for every `n >= 1`, by `repeats` |
| `power_decay_for_every_n_at_least_two` | (3.2)'s decay for every `n >= 2`, by `repeats` |
| `geometric_partial_sums_stay_below_two` | `S_N <= 2` for every `N`, by `repeats` |
| `the_two_checked_inequalities_compose_to_the_mass_bound` | the order step `mu(n1+n2) <= mu` |

The theorems rest on the mass and ratio definitions as `given` hypotheses (positive masses,
`M = m1 + m2`, `alpha = m1/M`, `beta = m2/M`); those are hypotheses, not sorries. The program
does **not** check items 1 and 2:

* **B1.** The binomial series `(1-z)^(-1/2) = sum_k c_k z^k` on `|z| < 1`, with `c_k > 0`, and
  its absolute convergence (ratio test). Used in (1.1).
* **B2.** The product of two absolutely convergent power series converges absolutely and its
  coefficients are the Cauchy product; two power series agreeing on an interval have equal
  coefficients. Used in (1.3)-(1.5).
* **B3.** A bounded increasing sequence of reals has a limit (least-upper-bound / monotone
  convergence), and `w^{N+1} -> 0` for `0 <= w < 1`. Used in section 2 for the closed form and
  the infinite sum.

B1-B3 are textbook real analysis. Chemlean checks exact ordered-field algebra and finite
induction; it has no rule for an infinite series, a limit, or a symbolic exponent. Its
`for_each_n` is an asymptotic "for each n, and an n large enough" rule, not an induction over `n`
with varying coefficients; its `repeats` is finite-step induction, which is exactly what the
mass-factor and partial-sum checks use. So B1-B3 are a written analysis base, not a `sorry`, not
a read join, and not an open reduction. Under H-CLOSURE they still bar strict closure, as they
barred [h6-shared-join-29-h-g-series-legendre](h6-shared-join-29-h-g-series-legendre.md) and
[h6-shared-join-5-h-cauchy-estimate](h6-shared-join-5-h-cauchy-estimate.md).

**Improvement over the prior attempt.** The prior h6-29 file left all three facts as hand steps.
Here the mass factor (item 3) and the finite geometric sums are machine-checked for every `n`,
so the analysis base is reduced to exactly B1-B3, which touch only items 1 and 2's limit. This
does not make the join strict: no finite-algebra program can prove an all-order Legendre bound or
an infinite-sum limit. It does mean the join's algebraic content is now checked, not assumed.

## 7. Sources actually read

* [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md): **read in full**, all sections,
  especially 4 (the multipole reading), 8 (sources) and 9 (the joins). The G-series sorry is
  quoted from section 9.
* [h4-k4-cnew-mean-tide-bound.chem.py](h4-k4-cnew-mean-tide-bound.chem.py): **read in full**,
  notably `the_quadrupole_angular_factor_is_bounded`, `the_quadrupole_term_is_bounded`,
  `the_multipole_ratio_is_at_most_a_half`, `the_multipole_tail_stays_below_two`, and the sorry
  `the_multipole_series_is_by_hand`.
* [h6-shared-join-29-h-g-series-legendre](h6-shared-join-29-h-g-series-legendre.md): **read in
  full**, the previous attempt on this join. It proves the same three facts through Laplace's
  integral representation and marks itself `proved`, `strict_closed = false`. This file reaches
  the same conclusion by a different proof (the binomial coefficient form), and adds the
  machine-checked general-`n` mass factor. Its analysis-base reasoning is used, not repeated as
  a known error: no error was found in it.
* The concurrent attempts [h7-shared-0-h-g-series-legendre-a1](h7-shared-0-h-g-series-legendre-a1.md)
  and [h7-shared-0-h-g-series-legendre-a2](h7-shared-0-h-g-series-legendre-a2.md): **read** their
  status paragraphs and their program heads (they appeared in this worktree while this file was
  being written). Both reach the same verdict by other proofs: a1 uses Laplace's integral
  representation, a2 the Legendre ODE identity `A_n' = 2 x (P_n')^2`, and both mark
  `strict_closed = false` (a1 `proved-conditional`, a2 `proved`). Their claims agree with this
  file; I found no error in what I read. This file's Legendre proof is a third route, the
  binomial coefficient form (1.4).
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure rule and section 1. Used only for the
  status line and the analysis-base precedent.
* [h6-shared-join-5-h-cauchy-estimate](h6-shared-join-5-h-cauchy-estimate.md): **read** the
  status paragraph, for the precedent that a complete analytic hand proof is `proved` but not
  strictly closed.
* chemlean's `docs/specs/language.md`, `docs/specs/every-case.md` and `docs/specs/each-n.md`
  (the editable checkout named by `pyproject.toml`): **read**, for `repeats`, `for_each_n`,
  `unknown`, `given`, and `exact`. Used to state exactly what the program checks and what the
  prover cannot express.

The generating function (G) is the consumer's own definition of `P_n`; the binomial series and
the limit are labelled B1-B3 above and are **not** quoted from a paper. No paper was read and
nothing rests on an unread source. No float is used anywhere.

## 8. Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
uv run chemlean          three_bodies/leaves/h7-shared-0-h-g-series-legendre-a3.chem.py
  -> G-series exact checks: ... ; ok (5 theorems; resting 5 on assumptions), exit 0
uv run chemlean --sorries three_bodies/leaves/h7-shared-0-h-g-series-legendre-a3.chem.py
  -> same; 5 theorems, resting 5 on assumptions, and NO named sorry
uv run ruff check        three_bodies/leaves/h7-shared-0-h-g-series-legendre-a3.chem.py
  -> All checks passed!
uv run ruff format --check three_bodies/leaves/h7-shared-0-h-g-series-legendre-a3.chem.py
  -> 1 file already formatted
```

The "resting on assumptions" count is the `given` mass and ratio hypotheses of the theorems, not
a sorry. The consumer's own state is unchanged by this leaf:

```
uv run chemlean --sorries three_bodies/leaves/h4-k4-cnew-mean-tide-bound.chem.py
  -> not finished (19 theorems; resting 3 on sorry, 16 on assumptions), exit 0
     the three named sorries still include the_multipole_series_is_by_hand;
     this leaf supplies its proof but does not edit the consumer.
```

This leaf changes no chemlean file and no other leaf. It does not claim the consumer is closed.

## 9. What is not claimed, and what still blocks strict closure

* Items 1 and 2's infinite limit are proved by hand on the analysis base B1-B3. That base is the
  only reason `strict_closed = false`. It is not a `sorry`, not a join made only by reading, not
  an open reduction, and no case is missing.
* This file does not prove the consumer's finite route, G-geom, H-mean, or r-plus, and does not
  reclassify the consumer.
* No new chemlean proof rule is proposed and chemlean is not modified. The mass factor and the
  finite geometric sums are checked with the existing `repeats` rule; the genuinely analytic
  facts are written out, not smuggled in as an axiom.
* For strict closure, the tree still needs a second agent's check of this file and a decision on
  whether a named classical analysis base (B1-B3) may ever count as closed. Under H-CLOSURE as
  written, it may not, so this shared join can be at best `proved`, as recorded here.
