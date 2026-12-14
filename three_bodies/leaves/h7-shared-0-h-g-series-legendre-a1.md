# h7-shared-0-h-g-series-legendre-a1: the Legendre bound, the geometric tail, and the mass factor

Shared join **G-series** (join 29) of the H cluster. Independent Sonnet attempt 1/3.
Files: this note and [h7-shared-0-h-g-series-legendre-a1.chem.py](h7-shared-0-h-g-series-legendre-a1.chem.py).

It closes the three facts recorded as the single sorry `the_multipole_series_is_by_hand` (G-series)
of [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md), sections 4 and 9:

* the all-order Legendre bound `|P_n(x)| <= 1` for `|x| <= 1`;
* the geometric tail `sum_{n>=2} w^{n-2} = 1/(1-w) <= 2` for `0 <= w <= 1/2`;
* the mass factor `m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu`;

and hence that the `n >= 2` multipole tail of the inner tide is at most `2 mu r^2 / R^3`.

**Status: `proved-conditional`, `strict_closed = false`.** The claim is proved. The exact
algebraic and finite content is machine-checked in the program beside this note (7 theorems, no
`sorry`, no float). The condition is the classical real-analysis base: Laplace's integral
representation, term-by-term integration of a uniformly convergent power series, and the sum of a
nonnegative series as the supremum of its partial sums. Those steps are proved here from
elementary calculus, not quoted, but chemlean checks exact algebra and cannot express them. There
is no `sorry`, no join made only by reading, no open reduction and no missing case in the
argument; the tree's rule in [H-CLOSURE](H-CLOSURE.md) still withholds strict closure until a
second agent checks it.

I read the previous attempt [h6-shared-join-29-h-g-series-legendre](h6-shared-join-29-h-g-series-legendre.md)
in full. Its mathematics is sound and I found no error in it. The thing I take care not to repeat
is a bookkeeping one: it labels the join `proved` while resting on analysis chemlean cannot check
and without any machine-checked core. This attempt keeps the same claim and the same analysis, and
adds the exact chemlean core that the previous one lacked, so that the uncheckable base is reduced
to the genuinely analytic steps (section 7).

## The shared statement

Let `m1, m2 > 0`, `M = m1 + m2`, `alpha = m1/M`, `beta = m2/M`, `mu = m1 m2/M`. Let `P_n` be the
Legendre polynomials, defined by the generating function

    (1 - 2 x t + t^2)^(-1/2) = sum_{n>=0} P_n(x) t^n,     |t| < 1,  |x| <= 1.      (G)

Let `r >= 0`, `R > 0`, `w = r/R`.

**SS.**

1. **(Legendre.)** For every integer `n >= 0` and every real `x` with `|x| <= 1`,
   `|P_n(x)| <= 1`.
2. **(Geometric tail.)** For `0 <= w <= 1/2`, `sum_{n>=2} w^{n-2} = sum_{k>=0} w^k = 1/(1-w) <= 2`.
3. **(Mass factor.)** For every integer `n >= 2`,
   `m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu`.
4. **(Multipole tail.)** Let `P` be a nonzero vector in `R^3`, `R = |P|`, `N = P/R`, let `u` be a
   unit vector, and put `eta_1 = beta r u`, `eta_2 = -alpha r u`, `a_i = |P - eta_i|`,
   `S = m1/a1 + m2/a2 - M/R`. If `r <= R/2`, then `S = sum_{n>=2} T_n` with
   `|T_n| <= (mu r^2/R^3) w^{n-2}`, and `|S| <= 2 mu r^2/R^3`.

The hypothesis `0 <= w <= 1/2` in item 2 and `r <= R/2` in item 4 are the consumer's own. With
`w = r/R >= 0` and `r <= R/2`, item 2 applies to item 4.

## 1. Setting and the consumer

The consumer is [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md), read in full, and
its program, read in full. Its section 4 expands the inverse distance in Legendre polynomials and
writes

    S = sum_i m_i sum_{n>=1} P_n(sig_i) |eta_i|^n / R^{n+1},
    m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu,
    |S| <= (mu r^2/R^3) sum_{n>=2} w^{n-2} = (mu r^2/R^3)/(1-w) <= 2 mu r^2/R^3,

with `alpha = m1/M`, `beta = m2/M`, `w = r/R`, `|P_n| <= 1` and `w <= 1/2`. Its section 9 records
that the all-order bound, the closed form of the sum, and the mass factor are the sorry
`the_multipole_series_is_by_hand` (G-series). Its section 8 records that no paper was read for
them; they are standard.

The consumer's program already machine-checks four polynomial pieces of the same chain:
`the_quadrupole_angular_factor_is_bounded` (the `n = 2` case of item 1),
`the_quadrupole_term_is_bounded`, `the_multipole_ratio_is_at_most_a_half` (the quotient
`1/(1-w) <= 2` for real `1-w >= 1/2`), and `the_multipole_tail_stays_below_two` (the finite partial
sums `sum_{k=0}^{j} w^k <= 2` for every `j` by the budget invariant). I restate two of them in this
note's program so that it stands alone. What no existing program checks is the all-order Legendre
bound, the passage from the finite partial sums to the infinite series, and the mass factor for
general `n`. The program beside this note supplies the mass factor for all `n` and an independent
scaled finite-tail bound; the two remaining steps are analysis (section 7).

## 2. Item 1: the all-order Legendre bound

The generating function (G) is the definition used by the consumer: "`1/a_i` is the generating
function of the Legendre polynomials". We prove the bound for these coefficients, and use no
orthogonality, Rodrigues formula or addition theorem.

### 2.1 Two elementary integrals

For `a > 0` and `a + b > 0`,

    I(a,b) := int_0^pi dphi / (a + b cos^2 phi) = pi / sqrt(a (a+b)).        (2.1)

Proof. `phi -> pi - phi` leaves `cos^2 phi` unchanged, so `I = 2 int_0^{pi/2}`. With `u = tan phi`,
`cos^2 phi = 1/(1+u^2)` and `dphi = du/(1+u^2)`, so

    int_0^{pi/2} dphi/(a + b cos^2 phi)
      = int_0^infty du / (a(1+u^2) + b) = int_0^infty du / ((a+b) + a u^2)
      = pi / (2 sqrt(a(a+b))),

using `int_0^infty du/(c + d u^2) = pi/(2 sqrt(cd))` for `c, d > 0`, with `c = a+b`, `d = a`.
Doubling gives (2.1).

For `a > 0`,

    J(a,b) := int_0^pi cos phi / (a + b cos^2 phi) dphi = 0.                 (2.2)

Proof. `phi -> pi - phi` sends `cos phi` to `-cos phi` and leaves the denominator unchanged, so
the integral equals its own negative.

### 2.2 The generating function as an average

Fix real `x` with `|x| <= 1` and put `s = sqrt(1 - x^2) >= 0`. Fix real `t` with `|t| < 1`, and set
`A = 1 - t x`, `B = t s`, so `A >= 1 - |t| > 0`. For each `phi`,

    1 / (1 - t (x + i s cos phi)) = 1 / (A - i B cos phi)
      = (A + i B cos phi) / (A^2 + B^2 cos^2 phi).

Integrating over `0 <= phi <= pi` and using (2.2) to kill the imaginary part,

    int_0^pi dphi / (1 - t (x + i s cos phi))
      = A int_0^pi dphi/(A^2 + B^2 cos^2 phi)
      = A * pi / sqrt(A^2 (A^2 + B^2))
      = pi / sqrt(A^2 + B^2),

where (2.1) is used with `a = A^2 > 0`, `b = B^2 >= 0`, `a + b = A^2 + B^2 > 0`. Finally

    A^2 + B^2 = (1 - t x)^2 + t^2 s^2 = 1 - 2 x t + t^2.

So

    (1/pi) int_0^pi dphi / (1 - t (x + i s cos phi)) = (1 - 2 x t + t^2)^(-1/2).   (2.3)

### 2.3 Coefficient extraction (Laplace's formula)

For `|t| < 1` and every `phi`, with `z_phi = x + i s cos phi`,

    |z_phi|^2 = x^2 + (1 - x^2) cos^2 phi = cos^2 phi + x^2 sin^2 phi <= cos^2 phi + sin^2 phi = 1.

Hence `|t z_phi| <= |t| < 1`, and the geometric series

    1 / (1 - t z_phi) = sum_{n>=0} t^n z_phi^n

converges uniformly in `phi` for each fixed `t`. Integrating term by term,

    (1/pi) int_0^pi dphi / (1 - t z_phi) = sum_{n>=0} t^n (1/pi) int_0^pi z_phi^n dphi.   (2.4)

The left side is `(1 - 2 x t + t^2)^(-1/2)` by (2.3), which is `sum_{n>=0} P_n(x) t^n` by (G).
Two power series in `t` that agree for all real `|t| < 1` have equal coefficients. Therefore

    P_n(x) = (1/pi) int_0^pi (x + i s cos phi)^n dphi.                        (2.5)

This is Laplace's integral representation, derived here and not quoted.

### 2.4 The bound

For `|x| <= 1` and every `phi`, `|z_phi| <= 1` by section 2.3. Taking absolute values in (2.5),

    |P_n(x)| <= (1/pi) int_0^pi |z_phi|^n dphi <= (1/pi) int_0^pi 1 dphi = 1.

This is item 1, for every `n >= 0` and every `|x| <= 1`, with the endpoints `x = +-1` included:
there `s = 0`, `z_phi = +-1`, (2.5) gives `P_n(+-1) = (+-1)^n`, and the bound is attained. No case
is dropped. The finite instances `P_0, P_1, P_2, P_3` are machine-checked in the program
(`the_first_legendre_polynomials_are_bounded`).

## 3. Item 2: the geometric tail

Let `0 <= w <= 1/2`. The partial sums are

    S_N = sum_{k=0}^N w^k = (1 - w^{N+1})/(1 - w),     N >= 0,

the identity following by `(1-w) S_N = 1 - w^{N+1}`. Since `w^{N+1} >= 0` and `1 - w >= 1/2 > 0`,

    0 <= S_N <= 1/(1 - w) <= 2.

`S_N` is increasing in `N` (each `w^k >= 0` is added) and bounded above by `2`, so it converges;
and `w^{N+1} <= 2^{-(N+1)} -> 0`, so its limit is `1/(1-w)`. Hence

    sum_{n>=2} w^{n-2} = sum_{k>=0} w^k = 1/(1-w) <= 2.

At `w = 1/2` the value is `2` exactly; at `w = 0` it is `1`. This is item 2.

Machine-checked: the program's `the_geometric_partial_sums_are_at_most_two` proves `S_N <= 2` for
every number of terms `N` with the budget invariant `(1-w) S_N + w^{N+1} = 1`, independently of the
consumer's `the_multipole_tail_stays_below_two`, which proves the same finite bound. The *limit*
`S_N -> 1/(1-w)`, and hence the equality `sum = 1/(1-w)`, is analysis; only the inequality `<= 2`
for each `N` is exact. The inequality is all item 4 uses.

## 4. Item 3: the mass factor

Since `m1, m2 > 0` and `M = m1 + m2`,

    alpha = m1/M,  beta = m2/M,  alpha > 0,  beta > 0,  alpha + beta = 1,
    mu = m1 m2/M > 0.

First, `mu = m1 beta` and `mu = m2 alpha`, because `m1 beta = m1 m2/M = mu` and
`m2 alpha = m2 m1/M = mu`. This is machine-checked in
`the_reduced_mass_is_each_mass_times_the_other_share`, together with `0 < alpha, beta < 1` and
`alpha + beta = 1` in `the_mass_shares_are_positive_and_add_to_one`.

For `n >= 2`, with `b = beta^{n-1}` and `a = alpha^{n-1}`,

    mu (b + a) = (m1 beta) b + (m2 alpha) a = m1 beta^n + m2 alpha^n.

This is the equality in item 3. It is termwise and does not depend on `n` beyond `b` and `a` being
the two powers; the program checks it for arbitrary `b, a` in
`the_mass_factor_identity_holds_for_every_power`, which is exactly the statement for the `n`-th
powers.

For the inequality, `0 < alpha, beta < 1` and `n - 1 >= 1`, so `t^{n-1} <= t` at `t = alpha` and
at `t = beta`. Hence

    beta^{n-1} + alpha^{n-1} <= beta + alpha = 1,

and multiplying by `mu > 0` gives `m1 beta^n + m2 alpha^n = mu(beta^{n-1} + alpha^{n-1}) <= mu`.
This is item 3. Equivalently and without the exponent `n-1`, `beta^n <= beta^2` and
`alpha^n <= alpha^2` for `n >= 2`, so

    m1 beta^n + m2 alpha^n <= m1 beta^2 + m2 alpha^2
      = (m1 beta) beta + (m2 alpha) alpha = mu beta + mu alpha = mu,

the middle equality using `m1 beta^2 = mu beta` and `m2 alpha^2 = mu alpha`, both from
`mu = m1 beta = m2 alpha`.

Machine-checked for every `n >= 2`: `the_mass_factor_is_at_most_mu` inducts on the exponent from
`n = 2`, where `m1 beta^2 + m2 alpha^2 = mu`, and keeps `m1 beta^n + m2 alpha^n <= mu` because
each step multiplies the two powers by `beta <= 1` and `alpha <= 1`. This is the general-`n` step
the consumer's program leaves open.

## 5. Item 4: the multipole tail

With `t_i = |eta_i|` and `x_i = N . eta_i / t_i` (when `t_i > 0`), the distance is

    |P - eta_i| = |R N - eta_i| = sqrt(R^2 - 2 R t_i x_i + t_i^2)
      = R sqrt(1 - 2 x_i (t_i/R) + (t_i/R)^2).

Because `|x_i| <= 1` (Cauchy-Schwarz: `|N . eta_i| <= |N| |eta_i| = t_i`) and
`0 <= t_i/R <= w <= 1/2 < 1`, (G) applies with `x = x_i` and `t = t_i/R`, giving

    1/a_i = (1/R) sum_{n>=0} P_n(x_i) (t_i/R)^n.                             (5.1)

Item 4 is a statement about vectors in `R^3` and does not use the consumer's physical
identification (its join G-geom). In the consumer's symbols `x_1 = sig` and its own
`unit_vectors_give_the_cosine_bound` gives `|sig| <= 1`.

For `eta_1 = beta r u`, `t_1 = beta r`, `x_1 = N . u =: sig` (if `r > 0`); for
`eta_2 = -alpha r u`, `t_2 = alpha r`, `x_2 = -sig`. Multiply (5.1) by `m_i`, sum over `i = 1, 2`,
and subtract `M/R`:

    S = m1/a1 + m2/a2 - M/R
      = sum_{n>=1} T_n,     T_n = (1/R^{n+1}) ( m1 P_n(x_1) t_1^n + m2 P_n(x_2) t_2^n ).

The `n = 0` term is `(m1 + m2)/R - M/R = 0`. The `n = 1` term vanishes because `P_1(x) = x`
(coefficient of `t` in (G), or (2.5) at `n = 1`):

    m1 x_1 t_1 + m2 x_2 t_2 = m1 (sig)(beta r) + m2 (-sig)(alpha r)
      = sig r (m1 beta - m2 alpha) = 0,

using `m1 beta = m2 alpha = mu`. For `n >= 2`, use `|P_n(x_i)| <= 1` (item 1), `t_1 = beta r`,
`t_2 = alpha r`:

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

The finite part is machine-checked. `the_finite_multipole_tail_is_at_most_two_budget` proves, for
every number of terms `N`, that `budget (1 + w + ... + w^N) <= 2 budget` with
`budget = mu r^2/R^3 >= 0` and `0 <= w <= 1/2`, using the same budget invariant as item 2. The
consumer's `the_multipole_tail_stays_below_two` is the unscaled version. The one remaining step,
`|S| <= sup_N sum_{n=2}^{N} |T_n|`, is the definition of the sum of a nonnegative series; it is
analysis (section 7).

## 6. The consumer instance

Only one consumer is listed: [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md).

* Its section 4 writes exactly the chain of item 4 with `sig_i = x_i`, `|eta_1| = beta r`,
  `|eta_2| = alpha r`, `alpha = m1/M`, `beta = m2/M`, `w = r/R`, and `w <= 1/2`.
* Its section 2's finite route (the two-term split with the exact square correction) proves the
  same pointwise bound `|S| <= 2 mu r^2/R^3` without any series. The multipole reading is its
  cross-check on the constant, and its section 4 says it "is not needed for the bound".
* Its section 9 names the three facts of items 1, 2 and 3 as the sorry
  `the_multipole_series_is_by_hand`; items 1, 2 and 3 are precisely those facts, and item 4 is its
  displayed chain.

So closing G-series removes `the_multipole_series_is_by_hand` from the multipole reading. It does
not close the consumer, whose other two sorries (`the_geometric_setup_is_by_hand`,
`the_mean_is_bounded_by_the_supremum_is_by_hand`) and read input (`r-plus`) remain, and whose
strict closure still needs a second agent.

No other leaf references `the_multipole_series_is_by_hand` (grep over `three_bodies/`); the task
lists no other consumer.

## 7. What is machine-checked, and the exact analysis base

`uv run chemlean three_bodies/leaves/h7-shared-0-h-g-series-legendre-a1.chem.py` reports
`ok (7 theorems; resting 7 on assumptions)`. The seven, each resting only on its `given`
hypotheses and definitions:

| Theorem | What it checks |
| --- | --- |
| `the_mass_shares_are_positive_and_add_to_one` | `0 < alpha, beta < 1`, `alpha + beta = 1` |
| `the_reduced_mass_is_each_mass_times_the_other_share` | `mu = m1 beta = m2 alpha` |
| `the_mass_factor_identity_holds_for_every_power` | `mu (b + a) = m1 beta b + m2 alpha a` for arbitrary `b, a` (item 3, equality) |
| `the_mass_factor_is_at_most_mu` | `m1 beta^n + m2 alpha^n <= mu` for every `n >= 2`, by induction (item 3, inequality) |
| `the_geometric_partial_sums_are_at_most_two` | `sum_{k=0}^{N} w^k <= 2` for every `N`, `0 <= w <= 1/2` |
| `the_finite_multipole_tail_is_at_most_two_budget` | `budget (1 + ... + w^N) <= 2 budget` for every `N` |
| `the_first_legendre_polynomials_are_bounded` | `|P_0|, |P_1|, |P_2|, |P_3| <= 1` on `|x| <= 1` |

No `sorry`, no `read`, no open reduction. The inductions were checked to be non-vacuous: the same
program with the mass bound `<= mu` replaced by `<= mu/2` is rejected at the start, since at
`n = 2` the sum is exactly `mu`; and the geometric induction with the bound `<= 1` in place of
`<= 2` is rejected at the step, since `w = 1/2` makes the sum reach `2`. So the prover checks both
the start and the preservation, and is not skipping a step.

The uncheckable base, stated exactly:

* **(A1)** the derivation of (2.3)-(2.5): the two elementary integrals (2.1), (2.2), integration
  of a continuous complex-valued function, uniform convergence of the geometric series in `phi`,
  and term-by-term integration;
* **(A2)** the limit `sum_{k>=0} w^k = 1/(1-w)` of the bounded increasing partial sums;
* **(A3)** the identification of `sum_{n>=2} |T_n|` with `sup_N sum_{n=2}^{N} |T_n|`, the sum of a
  nonnegative series.

These are classical real analysis, proved in sections 2-5 and not assumed as hypotheses. They are
not exact polynomial identities, so chemlean cannot express them. No new chemlean rule is needed
or proposed.

## 8. Relation to the previous attempt

[h6-shared-join-29-h-g-series-legendre](h6-shared-join-29-h-g-series-legendre.md), read in full.
It proves the same statement by the same route (Laplace representation for item 1, the budget
identity for item 2, termwise algebra for item 3, the generating-function expansion for item 4).
I checked its equations independently and found no mathematical error: the integral (1.1) and its
symmetry (1.2), the identity `A^2 + B^2 = 1 - 2xt + t^2`, `|z_phi| <= 1`, the coefficient
comparison, the dipole cancellation, and the `|T_n|` bound all hold.

What differs:

* That file writes no program. Its algebraic core (the mass factor for general `n`, the finite
  partial sums, the low-degree Legendre cases) is asserted in the text, not checked. This file
  machine-checks that core, so the analysis base is smaller: only (A1)-(A3) remain.
* That file's status `proved, strict_closed = false` is honest, but `proved` alongside a
  `strict_closed = false` caused only by the analysis base can read as a formality. I state the
  base as three named analytic steps and mark the claim `proved-conditional`, because no program
  checks them.

I do not claim an error in the previous file where I found none; I claim a stronger verification
of the same claim.

## 9. Sources actually read

* [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md): **read in full**, sections 1, 2, 4,
  8, 9 and 10 in particular. The G-series sorry is quoted from section 9.
* [h4-k4-cnew-mean-tide-bound.chem.py](h4-k4-cnew-mean-tide-bound.chem.py): **read in full**,
  including `the_quadrupole_angular_factor_is_bounded`, `the_quadrupole_term_is_bounded`,
  `the_multipole_ratio_is_at_most_a_half`, `the_multipole_tail_stays_below_two`, and the sorry
  `the_multipole_series_is_by_hand`.
* [h6-shared-join-29-h-g-series-legendre](h6-shared-join-29-h-g-series-legendre.md): **read in
  full**, as the previous attempt (section 8).
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure rule and section 1, for the
  second-agent convention.
* chemlean's `docs/specs/language.md` and `docs/specs/every-case.md` (the editable checkout named
  by `pyproject.toml`): **read**, for `unknown`, `given`, `show`, `repeats`, and the rule that a
  proof for every case is an induction. `examples/bounces_add_up.chem.py`: **read**, the geometric
  budget invariant that the induction here mirrors.
* The Legendre generating function and Laplace's representation are **derived in section 2**; no
  paper was read and nothing rests on an unread source.

## 10. Checks

    uv run chemlean three_bodies/leaves/h7-shared-0-h-g-series-legendre-a1.chem.py
      -> ok (7 theorems; resting 7 on assumptions)
    uv run chemlean --sorries three_bodies/leaves/h7-shared-0-h-g-series-legendre-a1.chem.py
      -> ok (7 theorems; resting 7 on assumptions); no sorry listed
    uv run ruff check three_bodies/leaves/h7-shared-0-h-g-series-legendre-a1.chem.py
      -> All checks passed!
    uv run ruff format --check three_bodies/leaves/h7-shared-0-h-g-series-legendre-a1.chem.py
      -> 1 file already formatted

The consumer was run only to confirm the current state, not because this file changes it:

    uv run chemlean --sorries three_bodies/leaves/h4-k4-cnew-mean-tide-bound.chem.py
      -> not finished (19 theorems; resting 3 on sorry, 16 on assumptions)
      -> lists the_multipole_series_is_by_hand among the three named sorries.

A float scan (a **guess, not a proof**) over 200000 random mass pairs and directions with
`r <= R/2` found no violation of `|S| <= 2 mu r^2/R^3` and a worst ratio `0.978`; it also
confirmed the mass-factor equality and inequality up to `n = 40`. It is recorded only as a
sanity check and nothing in the proof rests on it.

This leaf is a markdown proof and one chemlean program; it changes no chemlean source, no other
leaf, and no shared file.

## 11. What is not claimed

* This file does not close the consumer. It removes only the sorry `the_multipole_series_is_by_hand`;
  G-geom, H-mean, r-plus and the second-agent checks remain.
* It does not claim strict closure: (A1)-(A3) are analysis chemlean cannot check, and the tree's
  second-agent rule is not satisfied by one attempt.
* It does not prove the consumer's finite route (sections 2-3 of its leaf) or any dynamical
  statement; items 1-4 are the exact joined facts and their consequence.
* No new chemlean proof rule is needed and none is proposed; the claim was not weakened, no case
  was dropped, and no hypothesis was added beyond the consumer's own `r <= R/2` and
  `0 <= w <= 1/2`.
