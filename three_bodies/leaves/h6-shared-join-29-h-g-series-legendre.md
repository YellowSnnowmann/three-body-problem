# h6-shared-join-29-h-g-series-legendre: the Legendre bound, the geometric tail, and the mass factor

Shared join **29** of the H cluster, an **analytic / citation rule** (not a chemlean rule). It
closes once the three facts recorded as the single sorry `the_multipole_series_is_by_hand`
(G-series) of [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md), section 4 and section 9:

* the all-order Legendre bound `|P_n(x)| <= 1` for `|x| <= 1`;
* the geometric tail `sum_{n>=2} w^{n-2} = 1/(1-w) <= 2` for `0 <= w <= 1/2`;
* the mass factor `m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu`;

and hence that the `n >= 2` multipole tail of the inner tide is at most `2 mu r^2 / R^3`.

**Status: proved, `strict_closed = false`.** The proof below is complete: there is no `sorry`, no
join made only by reading, no open reduction and no missing case. The Legendre bound is not
quoted: Laplace's integral representation is derived in section 1 from elementary real-variable
integrals, and the bound follows from it. The reason strict closure is not claimed is the tree's
own analysis-base rule of [H-CLOSURE](H-CLOSURE.md): the derivation uses classical real analysis
(uniform convergence and term-by-term integration of a power series) that chemlean does not check,
and the independent second-agent recheck is owed by the tree, not by this file. That is exactly
the position H-CLOSURE records for the k7 clock family and the position of
[h6-shared-join-5-h-cauchy-estimate](h6-shared-join-5-h-cauchy-estimate.md).

## The shared statement

Let `m1, m2 > 0`, `M = m1 + m2`, `alpha = m1/M`, `beta = m2/M`, `mu = m1 m2/M`. Let `P_n` be the
Legendre polynomials, defined by the generating function

    (1 - 2 x t + t^2)^(-1/2) = sum_{n>=0} P_n(x) t^n,     |t| < 1,  |x| <= 1.      (G)

Let `r >= 0`, `R > 0`, `w = r/R`.

**SS.**

1. **(Legendre.)** For every integer `n >= 0` and every real `x` with `|x| <= 1`,

       |P_n(x)| <= 1.

2. **(Geometric tail.)** For `0 <= w <= 1/2`,

       sum_{n>=2} w^{n-2} = sum_{k>=0} w^k = 1/(1-w) <= 2.

3. **(Mass factor.)** For every integer `n >= 2`,

       m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu.

4. **(Multipole tail.)** Let `P` be a nonzero vector in `R^3`, `R = |P|`, `N = P/R`, let `u` be a
   unit vector, and put `eta_1 = beta r u`, `eta_2 = -alpha r u`, `a_i = |P - eta_i|`,
   `S = m1/a1 + m2/a2 - M/R`. If `r <= R/2`, then

       S = sum_{n>=2} T_n,     |T_n| <= (mu r^2/R^3) w^{n-2},
       |S| <= 2 mu r^2 / R^3.

   The `n = 1` (dipole) term vanishes; the `n = 0` term cancels against `-M/R`.

The hypothesis `0 <= w <= 1/2` in item 2 and `r <= R/2` in item 4 are the consumer's own
hypotheses. With `w = r/R >= 0` and `r <= R/2`, item 2 applies to item 4.

## 1. The all-order Legendre bound

The generating function (G) is the definition used by the consumer's section 4: "`1/a_i` is the
generating function of the Legendre polynomials". We prove the bound for these coefficients. No
orthogonality, Rodrigues formula or addition theorem is used.

### 1.1 Two elementary integrals

For `a > 0` and `a + b > 0`,

    I(a,b) := int_0^pi dphi / (a + b cos^2 phi) = pi / sqrt(a (a+b)).        (1.1)

Proof. The substitution `phi -> pi - phi` leaves `cos^2 phi` unchanged, so `I = 2 int_0^{pi/2}`.
With `u = tan phi`, `cos^2 phi = 1/(1+u^2)` and `dphi = du/(1+u^2)`, so

    int_0^{pi/2} dphi/(a + b cos^2 phi)
      = int_0^infty du / (a(1+u^2) + b) = int_0^infty du / ((a+b) + a u^2)
      = pi / (2 sqrt(a(a+b))).

The last is `int_0^infty du/(c + d u^2) = pi/(2 sqrt(cd))` for `c, d > 0`, with `c = a+b`,
`d = a`. Doubling gives (1.1).

Also, for `a > 0`,

    J(a,b) := int_0^pi cos phi / (a + b cos^2 phi) dphi = 0.                 (1.2)

Proof. `phi -> pi - phi` sends `cos phi` to `-cos phi` and leaves the denominator unchanged; the
integral equals its own negative.

### 1.2 The generating function as an integral

Fix `x` with `|x| <= 1` and put `s = sqrt(1 - x^2) >= 0`. Fix real `t` with `|t| < 1`, and set
`A = 1 - t x`, `B = t s`, so `A >= 1 - |t| > 0`. For each `phi`,

    1 / (1 - t (x + i s cos phi)) = 1 / (A - i B cos phi)
      = (A + i B cos phi) / (A^2 + B^2 cos^2 phi).

Integrating over `0 <= phi <= pi` and using (1.2) to kill the imaginary part,

    int_0^pi dphi / (1 - t (x + i s cos phi))
      = A int_0^pi dphi/(A^2 + B^2 cos^2 phi)
      = A * pi / sqrt(A^2 (A^2 + B^2))
      = pi / sqrt(A^2 + B^2).

In the middle step (1.1) is used with `a = A^2 > 0`, `b = B^2 >= 0`, `a + b = A^2 + B^2 > 0`.
Finally

    A^2 + B^2 = (1 - t x)^2 + t^2 s^2 = 1 - 2 t x + t^2 x^2 + t^2 (1 - x^2) = 1 - 2 x t + t^2.

Dividing by `pi`,

    (1/pi) int_0^pi dphi / (1 - t (x + i s cos phi)) = (1 - 2 x t + t^2)^(-1/2).   (1.3)

### 1.3 Coefficient extraction (Laplace's formula)

For `|t| < 1` and every `phi`, with `z_phi = x + i s cos phi`,

    |z_phi|^2 = x^2 + (1 - x^2) cos^2 phi = cos^2 phi + x^2 sin^2 phi <= cos^2 phi + sin^2 phi = 1.

Hence `|t z_phi| <= |t| < 1`, and the geometric series

    1 / (1 - t z_phi) = sum_{n>=0} t^n z_phi^n

converges uniformly in `phi` for each fixed `t`. Integrating term by term (uniform convergence
permits the interchange),

    (1/pi) int_0^pi dphi / (1 - t z_phi) = sum_{n>=0} t^n * (1/pi) int_0^pi z_phi^n dphi.   (1.4)

The left side is `(1 - 2 x t + t^2)^(-1/2)` by (1.3), which is `sum_{n>=0} P_n(x) t^n` by (G).
Two power series in `t` that agree for all real `|t| < 1` have equal coefficients. Therefore

    P_n(x) = (1/pi) int_0^pi (x + i s cos phi)^n dphi.                        (1.5)

This is Laplace's integral representation; it has been derived here, not quoted.

### 1.4 The bound

For `|x| <= 1` and every `phi`, `|z_phi| <= 1` (section 1.3). Taking absolute values in (1.5),

    |P_n(x)| <= (1/pi) int_0^pi |z_phi|^n dphi <= (1/pi) int_0^pi 1 dphi = 1.

This is item 1, for every `n >= 0` and every `|x| <= 1`, with the endpoints `x = +-1`
(`s = 0`) included: there `z_phi = +-1`, (1.5) gives `P_n(+-1) = (+-1)^n`, and the bound is
attained. No case is dropped.

## 2. The geometric tail

Let `0 <= w <= 1/2`. The partial sums are

    S_N = sum_{k=0}^N w^k = (1 - w^{N+1})/(1 - w),     N >= 0,

the identity following by `(1-w) S_N = 1 - w^{N+1}`. Since `w^{N+1} >= 0` and `1 - w >= 1/2 > 0`,

    0 <= S_N <= 1/(1 - w) <= 2.

`S_N` is increasing in `N` (each `w^k >= 0` is added) and bounded above by `2`, so it converges;
and `w^{N+1} <= 2^{-(N+1)} -> 0`, so its limit is `1/(1-w)`. Hence

    sum_{n>=2} w^{n-2} = sum_{k>=0} w^k = 1/(1-w) <= 2.

At `w = 1/2` the value is `2` exactly; at `w = 0` it is `1`. This is item 2.

## 3. The mass factor

Since `m1, m2 > 0` and `M = m1 + m2`,

    alpha = m1/M,  beta = m2/M,  alpha > 0,  beta > 0,  alpha + beta = 1,
    mu = m1 m2/M > 0.

For `n >= 2`, compute each term of `mu (beta^{n-1} + alpha^{n-1})`:

    mu beta^{n-1} = (m1 m2/M)(m2/M)^{n-1} = m1 m2^n / M^n = m1 (m2/M)^n = m1 beta^n,
    mu alpha^{n-1} = (m1 m2/M)(m1/M)^{n-1} = m2 m1^n / M^n = m2 (m1/M)^n = m2 alpha^n.

Adding gives the equality in item 3. For the inequality, `0 < alpha, beta < 1` and `n - 1 >= 1`,
so `t^{n-1} <= t` at `t = alpha` and at `t = beta`; hence

    beta^{n-1} + alpha^{n-1} <= beta + alpha = 1.

Multiplying by `mu > 0` gives `m1 beta^n + m2 alpha^n = mu(beta^{n-1} + alpha^{n-1}) <= mu`.
This is item 3.

## 4. The multipole tail

The generating function (G) is the expansion of the inverse distance. With `t_i = |eta_i|` and
`x_i = N . eta_i / t_i` (when `t_i > 0`), the distance is

    |P - eta_i| = |R N - eta_i| = sqrt(R^2 - 2 R t_i x_i + t_i^2)
      = R sqrt(1 - 2 x_i (t_i/R) + (t_i/R)^2).

Because `|x_i| <= 1` and `0 <= t_i/R < 1`, (G) applies with `x = x_i` and `t = t_i/R`, giving

    1/a_i = (1/R) sum_{n>=0} P_n(x_i) (t_i/R)^n.                             (4.1)

Here `x_i` is a genuine cosine: `|x_i| = |N . eta_i|/t_i <= |N| |eta_i|/t_i = 1` by
Cauchy-Schwarz, so item 1 applies. Convergence is absolute because `t_i/R <= w <= 1/2 < 1`.

Item 4 is a statement about vectors in `R^3`; it does not use the physical identification of the
consumer's join G-geom. In the consumer's symbols `x_1 = sig`, and `|sig| <= 1` is its own
machine-checked `unit_vectors_give_the_cosine_bound`. The only ingredient here beyond items 1-3 is
the elementary Cauchy-Schwarz bound just displayed, so no read join is introduced.

For the two bodies, `eta_1 = beta r u`, so `t_1 = beta r`, `x_1 = N . u =: sig` (if `r > 0`);
and `eta_2 = - alpha r u`, so `t_2 = alpha r`, `x_2 = -sig`. Multiply (4.1) by `m_i`, sum over
`i = 1, 2`, and subtract `M/R`:

    S = m1/a1 + m2/a2 - M/R
      = sum_{n>=1} T_n,     T_n = (1/R^{n+1}) ( m1 P_n(x_1) t_1^n + m2 P_n(x_2) t_2^n ).

The `n = 0` term is `(m1 + m2)/R - M/R = 0`. The `n = 1` term vanishes because `P_1(x) = x`
(coefficient of `t` in (G), or (1.5) at `n = 1`):

    m1 x_1 t_1 + m2 x_2 t_2 = m1 (sig)(beta r) + m2 (-sig)(alpha r)
      = m1 (m2/M) r sig - m2 (m1/M) r sig = 0.

For `n >= 2`, use `|P_n(x_i)| <= 1` from item 1, `t_1 = beta r`, `t_2 = alpha r`:

    |T_n| <= (1/R^{n+1}) ( m1 (beta r)^n + m2 (alpha r)^n )
           = (r^n / R^{n+1}) ( m1 beta^n + m2 alpha^n )
           <= (r^n / R^{n+1}) mu                           [item 3]
           = (mu r^2 / R^3) (r/R)^{n-2}
           = (mu r^2 / R^3) w^{n-2}.

Therefore the tail is absolutely summable, and

    |S| = | sum_{n>=2} T_n | <= sum_{n>=2} |T_n|
        <= (mu r^2 / R^3) sum_{n>=2} w^{n-2}
        <= 2 mu r^2 / R^3                                  [item 2].

This is item 4. The case `r = 0` is included and trivial: then `eta_1 = eta_2 = 0`, `S = 0`, and
every displayed inequality is `0 <= 0`. The parity relation `P_n(-x) = (-1)^n P_n(x)` is not
needed: the bound uses only `|P_n| <= 1` on each body separately and the triangle inequality.

## 5. The consumer, and that the statement covers its instance

Only one consumer is listed in the task.

* **[h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md)**, read in full, and its program
  [h4-k4-cnew-mean-tide-bound.chem.py](h4-k4-cnew-mean-tide-bound.chem.py), read in full. Its
  section 4 ("The multipole reading") writes exactly

      S = sum_i m_i sum_{n>=1} P_n(sig_i) |eta_i|^n / R^{n+1},
      m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu,
      |S| <= (mu r^2/R^3) sum_{n>=2} w^{n-2} = (mu r^2/R^3)/(1-w) <= 2 mu r^2/R^3,

  with `alpha = m1/M`, `beta = m2/M`, `w = r/R`, `|P_n| <= 1` and `w <= 1/2`. Sections 4 and 9
  name the missing facts precisely: "the all-order Legendre bound `|P_n| <= 1`, the closed form
  `sum w^{n-2} = 1/(1-w)`, and the mass factor are the sorry `the_multipole_series_is_by_hand`
  (G-series)". Items 1, 2 and 3 are exactly those three facts; item 4 is the consumer's displayed
  chain with its own symbols. The consumer's `sig_i` is `x_i`, and its `|eta_1| = beta r`,
  `|eta_2| = alpha r` are item 4's `t_1, t_2`.

  The consumer's program already checks the polynomial pieces this file does not repeat:
  `the_quadrupole_angular_factor_is_bounded` (the `n = 2` case of item 1),
  `the_quadrupole_term_is_bounded`, `the_multipole_ratio_is_at_most_a_half` (`w <= 1/2` and
  `1/(1-w) <= 2`), and `the_multipole_tail_stays_below_two` (the finite partial sums). What it
  cannot check is the all-order Legendre bound, the infinite limit, and the mass factor for
  general `n`; those are items 1-3, proved here.

  The consumer states that section 4 is "a consistency check on the constant" and that "this
  reading is not needed for the bound; the finite route avoids it entirely". So closing G-series
  removes the `the_multipole_series_is_by_hand` sorry from the multipole reading; it does not by
  itself close the consumer, whose other two sorries (`the_geometric_setup_is_by_hand`,
  `the_mean_is_bounded_by_the_supremum_is_by_hand`) and other inputs remain.

No other leaf in the tree references `the_multipole_series_is_by_hand` (checked with grep over
`three_bodies/`); the task lists no other consumer.

## 6. What is not claimed

* This file does not prove the finite route of the consumer (sections 2-3 of its leaf), the
  geometry join G-geom, or the mean join H-mean. It supplies only G-series.
* It does not make the consumer strictly closed, and it does not claim strict closure for itself:
  the base is classical real analysis, not chemlean-checked algebra, and the tree's independent
  second-agent recheck is still owed.
* No new chemlean proof rule is needed and none is proposed. The content is analysis (a power
  series and elementary integrals); chemlean, which checks exact polynomial identities, cannot
  express it. No program is written for that reason; the finite polynomial pieces are already
  checked in the consumer's program (section 5).
* No float is used; every constant is exact.

## 7. Sources actually read

* [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md): **read in full**, all sections
  including 4 (the multipole reading), 8 (sources) and 9 (the joins). The statement of the
  G-series sorry is quoted from section 9 and from the program.
* [h4-k4-cnew-mean-tide-bound.chem.py](h4-k4-cnew-mean-tide-bound.chem.py): **read in full**,
  in particular `the_quadrupole_angular_factor_is_bounded`,
  `the_quadrupole_term_is_bounded`, `the_multipole_ratio_is_at_most_a_half`,
  `the_multipole_tail_stays_below_two`, and the sorry `the_multipole_series_is_by_hand`.
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure rule at the top and section 1. Used
  only to state the analysis-base reason for `strict_closed = false`.
* [h6-shared-join-5-h-cauchy-estimate](h6-shared-join-5-h-cauchy-estimate.md): **read** the
  status paragraph, for the precedent that a written analytic proof with an analysis base
  chemlean cannot check is `proved` but not strictly closed.
* [h6-shared-join-21-h-xi4-le-xi3-correction](h6-shared-join-21-h-xi4-le-xi3-correction.md):
  **read**, for the shared-join file format (shared statement, consumers, what is not claimed,
  sources actually read, checks).
* The Legendre generating function and Laplace's integral representation are **derived in
  section 1**; no paper was read and nothing rests on an unread source. The two elementary
  integrals (1.1), (1.2) are proved in section 1.1 from the tangent substitution.

## 8. Checks

No new program was written: the shared statement is analytic and chemlean cannot check it, and
the finite polynomial pieces it touches are already checked in the consumer's program. Since
`ruff` and `ruff format` apply to Python files, and none was added, they have nothing to check in
this leaf.

The consumer was run only to confirm the current state, not because this file changes it:

    uv run chemlean --sorries three_bodies/leaves/h4-k4-cnew-mean-tide-bound.chem.py
    # not finished (19 theorems; resting 3 on sorry, 16 on assumptions), exit 0
    # lists the_multipole_series_is_by_hand among the three named sorries.

This leaf is a markdown proof; it changes no chemlean file and no program.
