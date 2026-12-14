# h7-shared-0-h-g-series-legendre: the Legendre bound, the geometric tail, and the mass factor

Shared join **H-G-series-legendre** (also called join **G-series**), an **analytic / citation
rule** (not a chemlean rule). It is the single sorry `the_multipole_series_is_by_hand` of
[h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md), sections 4 and 9. This file
synthesises the three new attempts [a1](h7-shared-0-h-g-series-legendre-a1.md),
[a2](h7-shared-0-h-g-series-legendre-a2.md), [a3](h7-shared-0-h-g-series-legendre-a3.md) and
the prior proof [h6-shared-join-29](h6-shared-join-29-h-g-series-legendre.md), all read in full.

**Status: proved, `strict_closed = false`.** The exact statement is proved below for every case:
no `sorry`, no join made only by reading, no open reduction, no missing case. The reason strict
closure is not claimed is the analysis-base rule of [H-CLOSURE](H-CLOSURE.md): the all-order
Legendre bound and the infinite geometric limit use classical real analysis (a binomial series, a
monotone limit) that chemlean cannot express. Those steps are proved here from first principles,
not quoted and not assumed. A second agent's independent recheck is also owed by the tree.

**Joins made only by reading: none.** Every step is written. The only non-machine base is the
classical analysis B1-B3 named in section 6; it is a written proof base, not a paper read.

## The shared statement

Let `m1, m2 > 0`, `M = m1 + m2`, `alpha = m1/M`, `beta = m2/M`, `mu = m1 m2/M`. Let `P_n` be the
Legendre polynomials, defined for the consumer by the generating function

    (1 - 2 x t + t^2)^(-1/2) = sum_{n>=0} P_n(x) t^n,     |t| < 1,   |x| <= 1.        (G)

Let `r >= 0`, `R > 0`, `w = r/R`.

**SS.**

1. **(Legendre bound.)** For every integer `n >= 0` and every real `|x| <= 1`, `|P_n(x)| <= 1`.
2. **(Geometric tail.)** For `0 <= w <= 1/2`,
   `sum_{n>=2} w^{n-2} = sum_{k>=0} w^k = 1/(1-w) <= 2`.
3. **(Mass factor.)** For every integer `n >= 2`,
   `m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu`.
4. **(Multipole tail.)** Let `P` be a nonzero vector in `R^3`, `R = |P|`, `N = P/R`, let `u` be a
   unit vector, and put `eta_1 = beta r u`, `eta_2 = -alpha r u`, `a_i = |P - eta_i|`,
   `S = m1/a1 + m2/a2 - M/R`. If `r <= R/2`, then

       S = sum_{n>=2} T_n,     |T_n| <= (mu r^2/R^3) w^{n-2},
       |S| <= 2 mu r^2 / R^3.

   The `n = 0` term cancels against `-M/R`; the `n = 1` (dipole) term vanishes.

The hypotheses `0 <= w <= 1/2` and `r <= R/2` are the consumer's own; `w = r/R` makes them the
same. Item 4 includes `r = 0`.

## 1. The all-order Legendre bound

Three independent proofs of item 1 are now on file: the Laplace-integral representation (h6-29
and a1), the ODE identity `A_n' = 2 x (P_n')^2` (a2), and the binomial-coefficient form (a3). I
checked each; all three are sound and agree. The binomial proof is given here because it is the
shortest and uses the least analysis.

### 1.1 The binomial coefficients

For `|z| < 1`,

    (1 - z)^(-1/2) = sum_{k>=0} c_k z^k,     c_k = binom(2k,k) / 4^k > 0.             (1.1)

This is the binomial series at exponent `-1/2`. Its ratio is
`c_{k+1}/c_k = (2k+1)/(2k+2) -> 1`, so it converges absolutely for `|z| < 1`; every `c_k > 0`.
The identity and the ratio test are part of the analysis base B1 (section 6).

### 1.2 Factor the quadratic

Fix `x` with `|x| <= 1` and choose `theta in [0, pi]` with `x = cos theta`. Then for every `t`,

    1 - 2 x t + t^2 = 1 - (e^{i theta} + e^{-i theta}) t + t^2
                    = (1 - e^{i theta} t)(1 - e^{-i theta} t).                        (1.2)

Both roots of the quadratic are `e^{+- i theta}`, on the unit circle.

### 1.3 Expand, multiply, read the coefficient

Fix real `t` with `|t| < 1`. Then `|e^{+- i theta} t| = |t| < 1`, so (1.1) applies with
`z = e^{+- i theta} t`:

    (1 - e^{i theta} t)^(-1/2) (1 - e^{-i theta} t)^(-1/2)
      = ( sum_{j>=0} c_j e^{i j theta} t^j ) ( sum_{k>=0} c_k e^{-i k theta} t^k ).

Both series converge absolutely, so their product converges absolutely and may be rearranged by
total degree (B2). With `n = j + k`, the coefficient of `t^n` is

    sum_{k=0}^{n} c_k c_{n-k} e^{i (2k-n) theta}.                                     (1.3)

By (1.2) the left side is `(1 - 2 x t + t^2)^(-1/2)`, which is `sum_n P_n(x) t^n` by (G). Two
power series that agree for all real `|t| < 1` have the same coefficients, so

    P_n(x) = sum_{k=0}^{n} c_k c_{n-k} e^{i (2k-n) theta}.                           (1.4)

### 1.4 Bound

Take absolute values in (1.4), using `|e^{i (2k-n) theta}| = 1`:

    |P_n(x)| <= sum_{k=0}^{n} c_k c_{n-k}.                                           (1.5)

The right side is the coefficient of `t^n` in
`(sum_j c_j t^j)(sum_k c_k t^k) = (1-t)^(-1/2)(1-t)^(-1/2) = (1-t)^(-1) = sum_n t^n`, by (1.1)
twice. That coefficient is `1`. Therefore

    |P_n(x)| <= 1.                                                                   (1.6)

Every `n >= 0` and every `|x| <= 1` is covered, endpoints included:

* `x = 1` gives `theta = 0`, `P_n(1) = sum_k c_k c_{n-k} = 1`: the bound is attained.
* `x = -1` gives `theta = pi`, `e^{i(2k-n)pi} = (-1)^n`, so `P_n(-1) = (-1)^n`, of modulus `1`.
* `n = 0` gives `P_0 = c_0^2 = 1`; `x = 0` (`theta = pi/2`) is included with the rest.

This is item 1. The finite instances `P_0, ..., P_3` are machine-checked in the companion program
(`low_degree_legendre_bounds`); the all-order statement is what chemlean cannot express.

## 2. The geometric tail

Let `0 <= w <= 1/2`. For `N >= 0` put `S_N = sum_{k=0}^{N} w^k`. Then

    (1 - w) S_N = 1 - w^{N+1},     so     S_N = (1 - w^{N+1}) / (1 - w).

Because `w^{N+1} >= 0` and `1 - w >= 1/2 > 0`,

    0 <= S_N <= 1/(1-w) <= 2.                                                        (2.1)

The finite inequality (2.1) is machine-checked for every `N`
(`finite_geometric_partial_sums_are_at_most_two`). Next, `S_N` increases with `N` (each added
`w^k` is nonnegative) and is bounded above by `2`, so it has a limit (B3, bounded monotone
sequence). And `0 <= w^{N+1} <= 2^{-(N+1)} -> 0`, so `(1-w) S_N -> 1` and the limit is
`1/(1-w)`. Therefore

    sum_{n>=2} w^{n-2} = sum_{k>=0} w^k = 1/(1-w) <= 2.                              (2.2)

At `w = 0` the sum is `1`; at `w = 1/2` it is exactly `2`. Both endpoints and the whole interval
are covered. This is item 2.

## 3. The mass factor

Since `m1, m2 > 0` and `M = m1 + m2`, `alpha, beta > 0`, `alpha + beta = 1`, `mu > 0`. Also

    mu beta = (m1 m2/M)(m2/M) = m1 beta^2,      mu alpha = (m1 m2/M)(m1/M) = m2 alpha^2,

so `mu = m1 beta = m2 alpha`. Multiplying the first identity by `beta^{n-2}` and the second by
`alpha^{n-2}` for `n >= 2` gives `mu beta^{n-1} = m1 beta^n` and `mu alpha^{n-1} = m2 alpha^n`.
Adding,

    m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}).                           (3.1)

For the inequality, `0 < alpha, beta < 1` and `n - 1 >= 1`, so `t^{n-1} <= t` at `t = alpha` and
`t = beta`; hence `beta^{n-1} + alpha^{n-1} <= beta + alpha = 1`. Multiplying by `mu > 0`,

    m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu.                    (3.2)

This is item 3, every `n >= 2`, with equality at `n = 2`.

**Machine check, every `n`, not cases.** The companion program proves (3.1) and (3.2) for every
`n` with chemlean's induction rule `repeats`: `mass_factor_equality_for_every_order` carries
`r1 = m1 beta^n`, `s1 = mu beta^{n-1}`, the alpha pair, and the sums `t, u`, keeping `r1 = s1`,
`r2 = s2`, `t = u`; `mass_factor_is_at_most_mu_for_every_order` carries `m1 beta^n` and
`m2 alpha^n` from `n = 2`, where the sum is exactly `mu`, and each step multiplies by
`beta, alpha <= 1`. The line `mass_factor_identity_holds_for_arbitrary_powers` states (3.1)
termwise for arbitrary powers, which is independent of `n`.

## 4. The multipole tail

Let `P != 0`, `R = |P|`, `N = P/R`, `u` a unit vector, `eta_1 = beta r u`,
`eta_2 = -alpha r u`, `a_i = |P - eta_i|`, `S = m1/a_1 + m2/a_2 - M/R`, and `w = r/R <= 1/2`.

**Distances.** With `t_i = |eta_i|` and, when `t_i > 0`, `x_i = N . eta_i / t_i`,

    |P - eta_i|^2 = |R N - eta_i|^2 = R^2 - 2 R (N . eta_i) + t_i^2
                  = R^2 ( 1 - 2 x_i (t_i/R) + (t_i/R)^2 ).

By Cauchy-Schwarz, `|x_i| = |N . eta_i|/t_i <= |N| |eta_i|/t_i = 1`. Also `t_1 = beta r <= r`,
`t_2 = alpha r <= r` because `0 < alpha, beta < 1`; so `0 <= t_i/R <= w <= 1/2 < 1`. Therefore
(G) applies with `x = x_i`, `t = t_i/R`:

    1/a_i = (1/R) sum_{n>=0} P_n(x_i) (t_i/R)^n,                                     (4.1)

an absolutely convergent series because `t_i/R <= w < 1` and `|P_n(x_i)| <= 1` by item 1.

**Sum the pair.** Multiply (4.1) by `m_i`, add over `i = 1, 2`, and subtract `M/R`:

    S = sum_{n>=1} T_n,    T_n = R^{-(n+1)} ( m1 P_n(x_1) t_1^n + m2 P_n(x_2) t_2^n ).  (4.2)

The `n = 0` term is `(m1 + m2)/R - M/R = 0`. The `n = 1` term vanishes: `P_1(x) = x` (put
`n = 1` in (1.4)), and with `sig := N . u`,

    m1 x_1 t_1 + m2 x_2 t_2 = m1 (sig)(beta r) + m2 (-sig)(alpha r)
                            = r sig (m1 m2/M - m2 m1/M) = 0.

For `n >= 2`, use `|P_n(x_i)| <= 1` from item 1, `t_1 = beta r`, `t_2 = alpha r`:

    |T_n| <= R^{-(n+1)} ( m1 (beta r)^n + m2 (alpha r)^n )
           = (r^n / R^{n+1}) ( m1 beta^n + m2 alpha^n )
           <= (r^n / R^{n+1}) mu                          [item 3]
           = (mu r^2 / R^3) (r/R)^{n-2}
           = (mu r^2 / R^3) w^{n-2}.                                              (4.3)

The tail is therefore absolutely summable, and

    |S| = | sum_{n>=2} T_n | <= sum_{n>=2} |T_n|
        <= (mu r^2 / R^3) sum_{n>=2} w^{n-2}
        <= 2 mu r^2 / R^3.                             [item 2]                    (4.4)

This is item 4. The case `r = 0` is included: then `eta_1 = eta_2 = 0`, `a_1 = a_2 = R`, so
`S = 0` and the right side `2 mu r^2/R^3` is `0`; every inequality in (4.3)-(4.4) reads
`0 <= 0`. For `r > 0`, `t_i > 0` because `alpha, beta > 0`, so no division by zero occurs. The
endpoint `w = 1/2` is admitted: item 2 reaches equality, item 4 is an inequality, and (4.3)
holds at `t_i/R = w`. The parity relation `P_n(-x) = (-1)^n P_n(x)` is not needed: each body
uses only `|P_n| <= 1` and the triangle inequality.

**Machine check, every `N`.** `finite_weighted_multipole_tail_is_at_most_two_mu` proves, for every
number of terms `N >= 2`,
`sum_{n=2}^{N} (m1 beta^n + m2 alpha^n) w^{n-2} <= 2 mu`, carrying the actual mass weights and
the ratio `w` together through the budget `(1-w) S + g <= mu`, `g = mu w^{n-2}`. This is stronger
than the consumer's unweighted finite check. The one remaining step,
`|S| <= sup_N sum_{n=2}^{N} |T_n| = sum_{n>=2} |T_n|`, is the sum of a nonnegative series (B3).

## 5. The consumer, and that the statement covers its instance

Only one consumer is listed: [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md),
**read in full**, and its program [h4-k4-cnew-mean-tide-bound.chem.py](h4-k4-cnew-mean-tide-bound.chem.py),
**read in full**. Its section 4 writes exactly

    S = sum_i m_i sum_{n>=1} P_n(sig_i) |eta_i|^n / R^{n+1},
    m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu,
    |S| <= (mu r^2/R^3) sum_{n>=2} w^{n-2} = (mu r^2/R^3)/(1-w) <= 2 mu r^2/R^3,

with `alpha = m1/M`, `beta = m2/M`, `w = r/R`, `|P_n| <= 1` and `w <= 1/2`. Its section 9 names
the missing facts: "the all-order Legendre bound `|P_n| <= 1`, the closed form
`sum w^{n-2} = 1/(1-w)`, and the mass factor are the sorry `the_multipole_series_is_by_hand`
(G-series)". Items 1, 2, 3 are exactly those facts; item 4 rewrites the consumer's chain with its
own symbols. The consumer's `sig_1 = sig`, `sig_2 = -sig`, `|eta_1| = beta r`, `|eta_2| = alpha r`
are item 4's `x_1, x_2, t_1, t_2`.

The consumer's program already checks the finite polynomial pieces this file does not repeat:
`the_quadrupole_angular_factor_is_bounded` (`|P_2| <= 1`), `the_quadrupole_term_is_bounded`,
`the_multipole_ratio_is_at_most_a_half` (`w <= 1/2`, `1/(1-w) <= 2`), and
`the_multipole_tail_stays_below_two` (finite partial sums). What it cannot check is the all-order
Legendre bound, the infinite limit, and the mass factor for general `n`; items 1-3 supply them.

The consumer's section 4 says the multipole reading "is not needed for the bound; the finite
route avoids it entirely". So closing G-series removes the `the_multipole_series_is_by_hand`
sorry from the multipole reading; it does not by itself close the consumer, whose other two
sorries (`the_geometric_setup_is_by_hand`, `the_mean_is_bounded_by_the_supremum_is_by_hand`) and
read input (`r-plus`) remain, and whose strict closure still needs a second agent.

No other leaf references `the_multipole_series_is_by_hand` (grep over `three_bodies/`); the only
other mention is the file-reference line in
[h6-shared-join-39-h-j-coeff](h6-shared-join-39-h-j-coeff.md), which does not depend on it.

## 6. What is machine-checked, and the exact analysis base

**Program** [h7-shared-0-h-g-series-legendre.chem.py](h7-shared-0-h-g-series-legendre.chem.py),
7 theorems, no `sorry`, no float, no case split:

| theorem | what it checks |
|---|---|
| `mass_shares_are_in_the_unit_interval` | `0 < alpha, beta < 1`, `alpha + beta = 1`, `mu = m1 beta = m2 alpha` |
| `mass_factor_identity_holds_for_arbitrary_powers` | (3.1) termwise for arbitrary powers |
| `mass_factor_equality_for_every_order` | (3.1) for every `n >= 2`, by `repeats` |
| `mass_factor_is_at_most_mu_for_every_order` | (3.2) for every `n >= 2`, by `repeats` |
| `finite_geometric_partial_sums_are_at_most_two` | `1 + w + ... + w^N <= 2` for every `N` |
| `finite_weighted_multipole_tail_is_at_most_two_mu` | the finite **weighted** tail `<= 2 mu` for every `N` |
| `low_degree_legendre_bounds` | `|P_0|, |P_1|, |P_2|, |P_3| <= 1` on `|x| <= 1` (spot checks) |

The theorems rest on the mass and ratio definitions as `given` hypotheses (positive masses,
`M = m1 + m2`, `alpha = m1/M`, `beta = m2/M`); those are hypotheses, not sorries. No `read`, no
open reduction.

**The analysis base, stated exactly.** B1: the binomial series `(1-z)^(-1/2) = sum c_k z^k` on
`|z| < 1` with `c_k > 0`, and its absolute convergence (ratio test). B2: an absolutely convergent
power-series product converges absolutely with Cauchy-product coefficients, and two power series
agreeing on an interval have equal coefficients. B3: a bounded increasing sequence has a limit,
and `w^{N+1} -> 0` for `0 <= w < 1`, giving the closed form of the geometric sum and the supremum
form of a nonnegative series. B1-B3 are textbook real analysis, proved here as steps, not assumed
as hypotheses; chemlean has no rule for an infinite series, a limit, or a symbolic exponent, so it
cannot check them. They are not a `sorry`, not a read join, not an open reduction; under H-CLOSURE
they still bar strict closure, exactly as they barred
[h6-shared-join-29](h6-shared-join-29-h-g-series-legendre.md) and
[h6-shared-join-5-h-cauchy-estimate](h6-shared-join-5-h-cauchy-estimate.md).

**Improvement over the prior attempts.** h6-29 left all three facts as hand steps. This file
machine-checks the full algebraic core for every `n` (the mass factor equality and inequality, the
finite geometric sums, and the weighted finite multipole tail) and states the analysis base as
exactly B1-B3, touching only item 1 and item 2's limit. It does not make the join strict: no
finite-algebra program can prove an all-order Legendre bound or an infinite-sum limit.

## 7. Sources actually read

* [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md): **read in full**, all sections,
  especially 4 (the multipole reading), 8 (sources) and 9 (the joins).
* [h4-k4-cnew-mean-tide-bound.chem.py](h4-k4-cnew-mean-tide-bound.chem.py): **read in full**,
  notably the four checked polynomial pieces and the sorry `the_multipole_series_is_by_hand`.
* [h6-shared-join-29-h-g-series-legendre](h6-shared-join-29-h-g-series-legendre.md): **read in
  full**, the prior proof by Laplace's integral representation. No error found; its statement
  agrees with SS.
* [h7-shared-0-h-g-series-legendre-a1](h7-shared-0-h-g-series-legendre-a1.md) and its program:
  **read in full; ran**, `ok (7 theorems)`. Laplace route; no error found.
* [h7-shared-0-h-g-series-legendre-a2](h7-shared-0-h-g-series-legendre-a2.md) and its program:
  **read in full; ran**, `ok (6 theorems)`. ODE-identity route; no error found.
* [h7-shared-0-h-g-series-legendre-a3](h7-shared-0-h-g-series-legendre-a3.md) and its program:
  **read in full; ran**, `ok (5 theorems)`. Binomial route; no error found. (a2's note says this
  program's equality induction is refused; rerunning it here, it passes, so that remark is stale.)
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure rule and section 1. Used only for the
  status convention and the analysis-base precedent.
* [h6-shared-join-5-h-cauchy-estimate](h6-shared-join-5-h-cauchy-estimate.md): **read** the status
  paragraph, for the precedent that a complete analytic hand proof is `proved` but not strictly
  closed.
* chemlean's `docs/specs/language.md`, `every-case.md`, `each-n.md` (the editable checkout named
  by `pyproject.toml`): **read**, for `repeats`, `given`, `show`, `unknown`, and what the prover
  can and cannot express.

The generating function (G) is the consumer's own definition of `P_n`; the binomial series and the
limit are labelled B1-B3 and are **not** quoted from a paper. No paper was read and nothing rests
on an unread source. No float is used anywhere in this file.

## 8. Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
uv run chemlean            three_bodies/leaves/h7-shared-0-h-g-series-legendre.chem.py
  -> ok (7 theorems; resting 7 on assumptions), exit 0
uv run chemlean --sorries  three_bodies/leaves/h7-shared-0-h-g-series-legendre.chem.py
  -> same; 7 theorems, resting 7 on assumptions, and NO named sorry, exit 0
uv run ruff check          three_bodies/leaves/h7-shared-0-h-g-series-legendre.chem.py
  -> All checks passed!
uv run ruff format --check three_bodies/leaves/h7-shared-0-h-g-series-legendre.chem.py
  -> 1 file already formatted
```

The "resting on assumptions" count is the `given` mass and ratio hypotheses, not a sorry. The
consumer's own state is unchanged by this leaf:

```
uv run chemlean --sorries  three_bodies/leaves/h4-k4-cnew-mean-tide-bound.chem.py
  -> not finished (19 theorems; resting 3 on sorry, 16 on assumptions), exit 0
     the three named sorries still include the_multipole_series_is_by_hand;
     this leaf supplies its proof but does not edit the consumer.
```

The full-tree checks were also run:

```
uv run pytest
  -> 852 passed in 658.89s, exit 0
uv run chemlean --sorries  three_bodies/general_theorem.chem.py
  -> not finished (10 theorems; resting 1 on sorry, 9 on assumptions), exit 0
     the one listed sorry is the open problem 'what_is_left_is_open', unchanged by this leaf.
```

Repo-wide `uv run ruff check .` (11514 errors) and `uv run ruff format --check .` (475 files)
fail on pre-existing findings unrelated to this leaf, as H-CLOSURE already records; the two new
files pass both ruff checks as shown above. No check was weakened.

This leaf changes no chemlean file and no other leaf. It does not claim the consumer is closed.

## 9. What is not claimed, and what still blocks strict closure

* Items 1 and 2's infinite limit are proved by hand on the analysis base B1-B3. That base is the
  only reason `strict_closed = false`. It is not a `sorry`, not a join made only by reading, not
  an open reduction, and no case is missing.
* This file does not prove the consumer's finite route, G-geom, H-mean, or r-plus, and does not
  reclassify the consumer. It supplies only G-series.
* No new chemlean proof rule is proposed and chemlean is not modified. The mass factor and the
  finite geometric and weighted tails are checked with the existing `repeats` rule; the genuinely
  analytic facts are written out, not smuggled in as an axiom.
* For strict closure, the tree still needs a second agent's independent check of this file and a
  decision on whether a named classical analysis base (B1-B3) may ever count as closed. Under
  H-CLOSURE as written, it may not, so this shared join is at best `proved`, as recorded here.
* No claim was weakened, no case was dropped, and no hypothesis was added beyond the consumer's own
  `r <= R/2` and `0 <= w <= 1/2`.
