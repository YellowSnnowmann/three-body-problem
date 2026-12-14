# b6-focus-r-sorry-c-a1: sorry C, the equal-mass circular order (attempt 1/3)

Serves node R of [`LEAF_B.md`](../../LEAF_B.md) (row R, the circular `e_inf = 0` branch).
Independent attempt 1/3 at the exact child **sorry C**, the equal-mass circular order.
Files: this note and [b6-focus-r-sorry-c-a1.chem.py](b6-focus-r-sorry-c-a1.chem.py)
(`uv run chemlean FILE` prints `ok (34 theorems; resting 25 on assumptions)`; `--sorries` lists
nothing). The 25 are the theorems that rest on their `given(...)` hypotheses.

**Status: `proved-conditional` for the child's order; `reduced` for the all-orders form;
`strict_closed = false`.** The distinction is the main result of this attempt.

* The child as named, the equal-mass circular **order**, is proved in the plane by the
  finite-order route of [r2-g6-r-circular-sorryA-averaging-remainder](r2-g6-r-circular-sorryA-averaging-remainder.md)
  section 7.1 and [b4-r-return-forced-eccentricity-sorries](b4-r-return-forced-eccentricity-sorries.md)
  section 4: `E = Z0 + O(R^-9/2)`, hence `e(R) = |Z0| (1 + O(R^-3/2))`. That route does **not**
  use `N1` or `N2`; it rests on sorry A's outer inputs (O1)-(O6) and the joins J1-J6, which are
  read, not re-proved here.
* The **all-orders** form of sorry C ("the mean vector is `O(R^-M)` for every `M`") is not
  proved. Its exact blocker is `N1` for every order, and `N2`; section 6 states both precisely.
  The finite-order route is `N1` at the first sufficient order, `N = 2` (section 4).
* **A correction to the reduction's headline.** The reduction can prove the *mean* bound
  `E~ = O(R^-M)` for every `M`. It cannot prove `E = E_osc + O(R^-M)` for every `M` for the
  *whole* eccentricity vector: the next-order change of variables carries a fixed `O(R^-9/2)`
  term (`Z1`; sorry A section 7.1 gives the remainder `R^-9/2`, and its section 8 records that it is not better). The correct
  total statement is `E = E_lead + O(R^-9/2)` with `E_lead = mu3 (a/R)^3 g(phi - theta)`.
  So the all-orders effort buys no improvement in the total, only in its mean. Section 2.3.

No counterexample was found. The reduction is mathematically sound; it is not a statement
chemlean can check, and the all-orders form is stronger than every stated consequence.

## 0. The child, in exact words

The setting is r6's planar circular limit: masses `m1 = m2`, inner eccentricity vector
`E(t) -> 0` (`E_inf = 0`), inner semi-major axis `a(t) -> a_inf > 0`, outer orbit parabolic,
`R ~ c0 t^(2/3)`, `theta -> theta_inf`, `Omega = theta' = O(R^-2)` in time (sorry B (B3)). Write
`mu3 = m3/m` and `g(u) = -(1/2) e^(iu) + (9/4) e^(-iu) + (1/4) e^(3iu)`, `u = phi - theta`
(r6 (3.3)).

**The child (the order).** `e(R) = |E|` obeys

    e(R) = mu3 (a/R)^3 |g(phi - theta)| (1 + O(R^-3/2)),
    4 sqrt2/3 <= |g| <= 3.

Equivalently `e(R) = O(R^-3)` and not smaller: the quadrupole oscillation is the dominant term.

**The all-orders form (r6 section 6.1, the older sorry).** The *mean* (secular part) of `E` is
`O(R^-M)` for every `M`, so "the mean stays zero beyond every finite order". This is what the
N1/N2 reduction in
[r2-g6-r-circular-sorryC-equal-mass-all-orders](r2-g6-r-circular-sorryC-equal-mass-all-orders.md)
proves conditionally. It is stronger than the child: the child needs only `M = 9/2` (section 4).

**Not claimed.** That the mean is exactly zero; that the total `E` matches the leading
oscillation beyond `R^-9/2` (it does not, section 2.3); the spatial form (section 7); any
statement about a specific rational start; node R or M.

## 1. Reading and joins

| Source | Read status |
| --- | --- |
| [`b4-x-integration-r-node.md`](b4-x-integration-r-node.md) | read in full (the parent's statement of the three sorries) |
| [`r2-g6-r-circular-sorryC-equal-mass-all-orders.md`](r2-g6-r-circular-sorryC-equal-mass-all-orders.md) | read in full (the N1/N2 reduction) |
| [`r6-forced-eccentricity.md`](r6-forced-eccentricity.md) | read in full (sections 1, 3, 4, 5, 6.1, 7) |
| [`b4-r-return-circular-limit-sorries.md`](b4-r-return-circular-limit-sorries.md) | read in full (the `A/B` interface) |
| [`b4-r-return-forced-eccentricity-sorries.md`](b4-r-return-forced-eccentricity-sorries.md) | read in full (sections 3, 4, 6, 7) |
| [`r2-g6-r-circular-sorryA-averaging-remainder.md`](r2-g6-r-circular-sorryA-averaging-remainder.md) | read sections 0, 1, 5, 7.1, 7.2, 9; not the full sections 2-4, 6, 8 |
| [`r5-circular-limit.md`](r5-circular-limit.md) | read sections 1 and 2 and the sorry list |
| `LEAF_B.md` (row R, tree), `three_bodies/leaves/B-NONH-AUDIT.md` (the nine children) | read |
| notes 41, 42, 125, 129, 130, 132, 178, 179, 182 | **not read.** Used only as quoted inside the files above; nothing here rests on them |
| any paper outside the repo (Kozai, Lidov, Arnold, Neishtadt, Sanders-Verhulst) | **none read.** None used |

Joins made by reading, checked by no program:

* **J1.** r6's identities: the tidal force, `E' = (1/kappa)[2(v.f)q - (q.v)f - (q.f)v]`, the
  quadrupole and octupole Fourier series (3.1), (3.2), and the first-order oscillation (3.3).
* **J2.** The symmetry at `m1 = m2`: `q -> -q` with `Y` fixed is the exchange of the two equal
  masses. It sends `E -> -E`, `lambda -> lambda + pi`, and fixes `a`, `R`, `theta`. The pair
  force is odd in `q`; the force on `Y` is even. Hence every averaged normal form is odd in `E~`.
* **J3.** The reformulation in regular variables `(E, a, lambda)` plus the outer `(R, theta)`;
  standard, not rewritten here.
* **J4.** The outer inputs (O1)-(O6) and the finite-order estimates of sorry A sections 3-6:
  the integration by parts with slowly varying `R, theta, a`, the `Z1` rate, the `Z3` bound, and
  the reversed Gronwall closure. Read there; not re-proved here.
* **J5.** The parameterization: `c = cos 2u = x^2 - y^2` with `x^2 + y^2 = 1`, so every
  `c in [-1, 1]` is attained. The program checks `(1 + c)/2 >= 0`, `(1 - c)/2 >= 0`, and their
  sum is 1; the choice of the real roots is hand.
* **J6.** `R ~ c0 t^(2/3)`, so `t^-(1+N) = c0^(1+N) R^(-(3/2)(1+N))`; the constants are fixed
  by the orbit and do not affect the exponents.
* **J7.** The finite-order conclusion `E = Z0 + O(R^-9/2)` is the one stated in sorry A section
  7.1; this leaf checks its exponent arithmetic and equality cases, not its derivation.
* **J8.** `N1` and `N2` are analytic statements about limits and uniform remainders. No program
  here checks them; section 6 says exactly what they assert.

## 2. The reduction, the exponent bookkeeping, and its correction

### 2.1 The two named steps

**`N1` (all-orders equivariant averaging).** On the tail `t >= T0` there are an equivariant
near-identity change of variables `Phi_N = id + O(R^-3)` and a normal form `F_N(E~, slow)`, odd
in `E~` with `F_N(0) = 0` and `|dF_N/dE~| <= C R^-3`, such that along the orbit

    E~' = F_N(E~, slow) + r_N,     |r_N| <= C_N t^-(2+N).

The constants `C, C_N` are uniform on the tail and depend only on `N` and the compact orbit data.
The non-resonant frequencies are `n`, `n - 2 Omega`, `3n - 2 Omega`; section 7 checks that they
stay `>= n/2`.

**`N2` (composition and limit).** `E~ -> 0` (from `E_inf = 0` and `Phi_N = id + O(R^-3)`), and
`E = E~ + h_N` with `h_N = E_lead + O(R^-9/2)` for `N >= 2`, `E_lead = mu3 (a/R)^3 g(phi - theta)`.

**The implication.** Given `N1` and `N2`, for `t >= max(T0, 2C)`, the backward Gronwall gives

    |E~| <= M(t) <= 2 C_N t^-(1+N) / (1+N) = O(R^(-(3/2)(1+N))).

With `E = E_lead + O(R^-9/2) + E~`, this yields the child when `N >= 2`, and the mean bound for
every `M` when `N` is unbounded.

### 2.2 The exponent table, with the equality cases

| `N` | forcing `r_N` | mean in `t` | mean in `R` | relative to `R^-3` |
| --- | --- | --- | --- | --- |
| 0 | `t^-2` | `t^-1` | `R^-3/2` | `R^(3/2)` (worse) |
| 1 | `t^-3` | `t^-2` | `R^-3` | 1 (equal) |
| 2 | `t^-4` | `t^-3` | `R^-9/2` | `R^-3/2` |
| `N` | `t^-(2+N)` | `t^-(1+N)` | `R^(-(3/2)(1+N))` | `R^(-(3/2)(N-1))` |

`N = 0` is insufficient. `N = 1` is the degenerate equality case: the mean has the same order
`R^-3` as the oscillation, so it can change the constant. `N = 2` is the first sufficient order,
with relative exponent `3/2` exactly. The finite-order route of sorry A section 7.1 is exactly
the `N = 2` row: it removes `Z0, Z1, Z3` and gets `E = Z0 + O(R^-9/2)`.

### 2.3 The correction: mean versus total

The reduction proves `E~ = O(R^-M)`. It does **not** prove `E = E_lead + O(R^-M)`: the
change of variables has a fixed correction `h_N - E_lead = O(R^-9/2)` for `N >= 2`. In sorry A's notation
this is `Z1` (the slow variation of `Z0`), of size `R^-9/2`, and `Z3` is `R^-5`, smaller. Sorry A
sections 7.1 and 8 record that `R^-9/2` is the true size and is not better. So:

    E = E_lead + O(R^-9/2),     mean(E) = O(R^-M) for every M.

The first equation is the child's exact total content. The second is the all-orders statement.
The dependency's headline `E = E_osc + O(R^-M)` is a shorthand in which `E_osc` already carries
its `O(R^-3/2)` relative error; read literally with `E_osc` the leading term, it is not what the
proof gives. No consequence of the child uses `M > 9/2`.

## 3. The exact algebra: range and every equality case

The program checks all of this exactly. Let `z = x + i y`, `x^2 + y^2 = 1`, `c = x^2 - y^2`.

* **Identity.** `|g|^2 = (9 c^2 - 10 c + 17)/4`.
* **Completed square.** `(9 c^2 - 10 c + 17)/4 = (9/4)(c - 5/9)^2 + 32/9`.
* **Minimum.** On `c in [-1, 1]`, `|g|^2 >= 32/9`. Equality holds **exactly** at `c = 5/9`:
  the difference is a square, and `5/9` is interior. `c = 5/9` gives `X = cos^2 u = 7/9`;
  the two phases `u` modulo `pi` are real. So `min |g| = 4 sqrt2/3`, attained.
* **Maximum.** `36 - (9 c^2 - 10 c + 17) = (1 + c)(19 - 9 c)`. On `[-1, 1]`,
  `19 - 9 c >= 10 > 0`, so `|g|^2 <= 9` with equality **exactly** at `c = -1`, an endpoint
  (`X = cos^2 u = 0`, `u = pi/2` modulo `pi`). So `max |g| = 3`, attained.
* **No vanishing.** `|g|^2 >= 32/9 > 0` at every phase; the lower bound is usable everywhere.
* **The old constant.** `(3/2)^2 = 9/4 < 32/9 = (4 sqrt2/3)^2 < 9 = 3^2`: `3/2` is valid but
  not sharp.
* **Coverage.** `(1 + c)/2 >= 0`, `(1 - c)/2 >= 0`, and their sum is 1, so every
  `c in [-1, 1]` is `x^2 - y^2` for some point of the circle.

The two equality cases are the only degenerate phases: the minimum is interior and attained
twice modulo `pi`; the maximum is the endpoint `u = pi/2` (also `3 pi/2`). The sign `sigma = +-1`
of the inner motion flips the whole series (r6 section 3), so it flips `g` to `-g` and leaves
`|g|` unchanged; the constants are the same for prograde and retrograde.

## 4. The backward Gronwall, with every equality case

The program checks:

* **Closure.** `M >= 0`, `0 <= theta <= 1/2`, `M <= theta M + b` give `M <= 2 b`.
* **Sharpness.** At `theta = 1/2` and `M = 2 b` (with `b >= 0`) the hypothesis holds with
  equality, so the factor 2 is not an artefact of a strict inequality.
* **Zero share.** If `theta = 0`, then `M <= b`, stronger than `M <= 2 b`.
* **Zero forcing.** If `b = 0`, then `M >= 0` and `M <= theta M` with `theta <= 1/2` force
  `M = 0`.
* **Threshold.** The share is `C/t`; `C/t <= 1/2` holds exactly when `t >= 2 C` (for `C >= 0`,
  `t > 0`). The equality `t = 2 C` is allowed by the closure.
* **Integration.** `int_t^inf s^-(2+N) ds = t^-(1+N)/(1+N)`: the mean gains one power over the
  forcing.
* **Order.** `N = 0` gives `R^-3/2` (worse than `R^-3`); `N = 1` gives `R^-3` (the equality
  case); `N = 2` gives `R^-9/2 = R^-3 * R^-3/2` (the first sufficient order). For every `N >= 2`
  the relative exponent `(3/2)(N-1)` is at least `3/2`.

The program checks the four first orders `N = 0, 1, 2, 3`; `N` is an integer in the proof, and
the general inequality `(3/2)(N-1) >= 3/2` for `N >= 2` is checked for a real `N >= 2` in the
same theorem. The all-orders choice is `N >= 1 + 2M/3`.

## 5. The two-sided bound and the finite-order route

With `A = |E_lead|` and `m = |E~| + O(R^-9/2)`, the program checks the two elementary steps:

* **Lower.** `A >= L`, `m <= L r/2`, `L >= 0`, `0 <= r <= 1` give `A - m >= L(1 - r)`.
* **Upper.** `A <= U`, `m <= U r/2`, `U >= 0` give `A + m <= U(1 + r)`.

Taking `L = 4 sqrt2/3`, `U = 3`, and `r = c' R^-3/2`, this is
`e(R) in [L, U] mu3 (a/R)^3 (1 + O(R^-3/2))`. The program checks `32/9 < 9` and both constants
positive.

**The finite-order route.** Sorry A section 7.1 (read, not re-proved here) gives, at equal
masses in the plane,

    E = Z0 + O(R^-9/2),     Z0 = E_lead,     |Z0| in [4 sqrt2/3, 3] mu3 (a/R)^3.

This is the `N = 2` row and it proves the child's order and the sharp constant. It is a
finite-order computation: it removes `Z0, Z1, Z3`, bounds the leftover forcing by `R^-6`, and
integrates the `E`-term to `R^-9/2`. It does not build the all-orders normal form. Its open
inputs are sorry A's (O1)-(O6) and the joins J1-J6, plus the two named sorries of sorry A's
program (the numeric value of `C_A` and the spatial case), which are not used for the planar
order.

This is why the N1/N2 effort is not a step toward the child's order: the order is already
obtained at finite order, and the all-orders strengthening changes only the mean.

## 6. `N1` and `N2` exactly, and why chemlean cannot close them

**`N1` in full.** For each `N`, one must construct:

1. the homological solutions on the non-zero harmonics of the fast phase `lambda`, in the
   analytic class, with the symmetry `J2` preserved at each step;
2. the near-identity change of variables `Phi_N = id + O(R^-3)` and its inverse, with uniform
   bounds on a tail `t >= T0`;
3. the normal form `F_N` odd in `E~`, `F_N(0) = 0`, `|dF_N/dE~| <= C R^-3`;
4. the uniform remainder `|r_N| <= C_N t^-(2+N)`, with `C_N` independent of `t`.

`N2` then adds: `E~ -> 0` from `E_inf = 0`, and the composition `h_N = E_lead + O(R^-9/2)` for `N >= 2`.

**Why the program cannot check it.** chemlean proves exact polynomial and rational identities
and inequalities over the reals. It has no rule for limits at infinity, asymptotic expansions,
uniform remainder estimates, or averaging over a fast phase. Its ODE rules (`lasts`, `gronwall`)
are finite-time differential dynamic logic for polynomial or rational vector fields, not
asymptotic normal forms with trigonometric fast phases. A proof of `N1` is an analytic theorem;
adding a verified averaging rule to chemlean would be a new rule of proof, with its part in
`certificates.py`, tests, and an ADR, and would have to go there as a pull request. The repo
forbids doing that here, and this leaf does not.

**No counterexample.** The reduction is sound. The linear flow `u' = A(t) u` with `||A|| <= C t^-2`
cannot carry a nonzero solution to zero (the fundamental solution is bounded below on the tail),
so `E_inf = 0` forces the homogeneous part to vanish; the forcing `r_N` gives the stated size.
The nonlinear terms are dominated once `|u|` is small, which is what the cubic bound in section 3
records. The finite-order case `N = 2` is explicitly done.

**The precise blocker.** `N1` for every `N` (equivalently, the induction step from `N` to `N+1`
with uniform constants), and `N2` as its composition. `N = 2` is available from sorry A section
7.1; the first missing order is `N = 3`. For the all-orders mean statement, all `N` are needed.
For the child's order, none beyond `N = 2` is needed.

## 7. Degenerate cases

1. **`d = 0` is essential.** At `d != 0` the averaged octupole rate at `E = 0` is
   `-(15 i/16) d mu3 n (a/R)^4 e^(i theta)`, not zero; the program checks that a nonzero `d`
   gives a nonzero constant term. The mean is then `O(R^-5/2)` (the tail of an `R^-4` rate), not
   all-orders small. So the reduction proves exactly the equal-mass case, not more. (The unequal
   order `R^-5/2` is *larger* than `R^-3`: `5/2 < 3` in decay.)
2. **`sigma = +-1`.** The inner direction flips the quadrupole series to its negative; `|g|` and
   both constants are unchanged.
3. **`m3 = 0`.** The forcing is zero and `E` is constant; `E_inf = 0` gives `E = 0`. The bounds
   hold with `mu3 = 0`. This is the trivial degenerate case.
4. **The exactly circular orbit `E = 0`.** This is a special orbit inside the claim; it does not
   affect the lower bound, which is uniform in the phase.
5. **The minimiser and maximiser.** `c = 5/9` is interior and gives `32/9`; `c = -1` is the
   endpoint and gives `9`. Both are attained; `|g|` never vanishes.
6. **The exponent boundary.** `N = 1` is the equality case (mean `R^-3` equals the oscillation
   `R^-3`); `N = 2` is the first strict one. The all-orders statement needs all `N`.
7. **Resonance.** If `Omega` were not small, `n - 2 Omega` or `3n - 2 Omega` could vanish. The
   circular-limit rate (`Omega = O(R^-2)` in time, hence certainly `|Omega| <= n/4` for large
   `R`) rules this out; the program checks that `|Omega| <= n/4` gives `n - 2 Omega >= n/2` and
   `3n - 2 Omega >= n/2`, and that a zero `n - 2 Omega` would need `Omega = n/2`, outside the
   strip. Without this, `N1` fails; with it, the frequencies are non-resonant.
8. **Spatial case: not covered by the child.** In space the inner plane moves. The program checks
   the spatial quadratic at `a = sin^2 iota = 1`: it reduces to the planar `9X^2 - 14X + 9`. It
   also checks the degenerate spatial direction `a = 1/4`, `X = 0`, where the spatial oscillation
   is exactly zero. So the planar lower bound `4 sqrt2/3` is **not** a spatial lower bound, and
   the spatial order needs its own statement. The finite-order frame bookkeeping of
   [b4-r-return-forced-eccentricity-sorries](b4-r-return-forced-eccentricity-sorries.md) section
   3 handles the order (the frame couplings `R^-5`, `R^-6` sit below `R^-9/2`), but the
   all-orders `N1` in the moving plane is a separate analytic theorem, not covered here.
9. **The spatial lower bound is empty.** At `a = 1/4`, `X = 0` the value is 0, which is below
   `32/9`; the program checks this too. The planar sharp range is planar-only.

## 8. What is shown, and what is not

**Shown exactly by the program (34 theorems, no `sorry`; 25 on `given` assumptions):**

* the modulus identity, the completed square, the sharp minimum `32/9` with its unique
  equality, the maximum `9` with its unique equality, nonvanishing, and `9/4 < 32/9`;
* the parity arithmetic of the equivariant normal form and the cubic-smallness step;
* the backward Gronwall closure with the `theta = 0`, `theta = 1/2`, and `b = 0` cases, and the
  threshold `t >= 2C`;
* the exponent table's boundary cases `N = 0, 1, 2, 3`, the first sufficient order `N = 2`, and
  the all-orders inequality for real `N >= 2`;
* the two assembly inequalities for a small mean;
* the equal-mass necessity (the octupole constant term), the unequal order `R^-5/2`, and the
  constant `9/128`;
* the non-resonance threshold and the two spatial degeneracies.

**Shown by reading, not by the program:** the finite-order conclusion `E = Z0 + O(R^-9/2)` of
sorry A section 7.1 and its inputs (O1)-(O6); r6's identities and Fourier series; the symmetry
action; the parameterization of `c`; the time-radius conversion. These are J1-J8.

**Not shown, and not claimed:** `N1` or `N2` (the precise blocker, section 6); the mean bound
`O(R^-M)` for every `M`; the total `E = E_lead + O(R^-M)` (which is false; section 2.3); the
spatial all-orders form; the exact zero of the mean; any specific rational start; node R or M.

**The precise blocker, in one line.** `N1` for `N >= 3` (and `N2`), an all-orders equivariant
averaging theorem with a uniform remainder `t^-(2+N)` for the planar equal-mass circular limit.
`N = 2` is proved by sorry A section 7.1; the missing orders are `N >= 3`. The child's order and
sharp constant need nothing beyond `N = 2`.

## 9. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b6-focus-r-sorry-c-a1.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-r-sorry-c-a1.chem.py
uv run ruff check three_bodies/leaves/b6-focus-r-sorry-c-a1.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-r-sorry-c-a1.chem.py
```

Recorded exactly: both `chemlean` calls print the one-line `@main` output

    sorry C attempt 1: exact modulus, sharp range [4 sqrt2/3, 3] with both equality cases; parity and backward Gronwall with equality cases; minimal mean order N = 2; equal masses used; non-resonance and spatial degeneracy checked; no sorry

and then `ok (34 theorems; resting 25 on assumptions)`. `--sorries` lists nothing. `ruff check`
prints `All checks passed!`; `ruff format --check` prints `1 file already formatted`. No float
run. The general-theorem check `--sorries three_bodies/general_theorem.chem.py` was not run: no
file there changed, and the final judge owns it. No node closes.
