# h4: the fixed second p-adic digit at order N(j+1)

Lemma `h4-k9-uc-second-digit-fixed-part` (serves k9-uc). Kind: computation.

Program: [h4-k9-uc-second-digit-fixed-part.chem.py](h4-k9-uc-second-digit-fixed-part.chem.py).
`uv run chemlean` gives 25 theorems, 4 assertions, resting 7 on `sorry` and 2 on
assumptions (the `given` examples). `--sorries` lists four named steps; see section 9.
I ran both on this file only. I did not run ruff, pytest, or `--sorries` on
`general_theorem.chem.py`.

**Status: proved-conditional.** The Bell identity is proved for every `m >= 1`, the fixed
valuation `-j` part is extracted over every `n`, and its generating function is `L_sigma`.
The order-nine obstruction at `a = 0` follows. The leaf also **refutes** one clause read as
an identity: `M_p/p = 0 mod p` is false as an identity and survives only as the consequence
`J = 0 => M_p/p = 0` of note 129 section 5 (section 2). The `a > 0` rows of note 129 section
7 are **not** covered: they branch at the zero of `G` with unknown coefficients, so the fixed
logarithm is isolated only at `a = 0` (section 8). The argument uses neither the order-ten
pole nor the rows `O7`, `R7c`, nor V4: it runs at `N(j+1)`, one p-adic digit down, and the
vanishing of those rows is not assumed.

## Joins made by reading or by hand (no program checks them)

* **R1.** Note 129 section 4 (read): at order `N(n) = 2p+6+3n`, `n = j+1`, the leading rows
  are `(-1/(sigma i))^n B0^n [G_sigma^p R^(-2p) H_sigma]` at the launch, with
  `H_sigma = C_sigma R^-3 + Dbar Y3^2 R^-5`; at order `N(n)-1` the row (3) carries `M_p/p`.
* **R2.** Note 129 section 5 (read, re-derived in section 2): at the constant point the
  degree `l(N-1)` equations are (3); `j = 1, 2` force `M_p/p = 0 mod p`.
* **R3 (K2).** Note 129 section 5 (read): the `n`-th equation is the `n`-th derivative in
  signed time at the launch point, so the family over `n` is one function of `T`.
* **R4 (K3).** Note 187 section 2 (read): chart `Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`,
  `aT = u + u^3/3`, `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du`, `A = N.g+`, `C = N.g-`,
  `J = P.g+`, `D = P.g-`.
* **R5.** Note 129 section 5 (read): the first-digit equations (4), for every `j >= 1`, are
  linear in the same two unknowns `C_+, C_-` and are consistent over the number field `K`
  (finite lists solvable at infinitely many primes, then compactness).
* **H1 (section 5; named `sorry` `first_digit_recursion_stays_rational_at_a_zero`).** At
  `a = 0` every valuation `-j` term other than the p-parts of the leading rows lies in the
  class `C` of section 5 (rational in `u` with poles only at `R = 0`, plus logs at `u = +-i`).
  The closure of `C` under `B0`, the outer/tilt brackets, the inner mean `M`, the inner
  `delta^-1` (a constant), the outer `delta^-1` (the zero-energy Kepler time integral, whose
  critical points are `u = +-i`), and the arc variations is written out as six closure lemmas
  in section 5; the bookkeeping induction over the recursion
  `chi = delta^-1[(1-M)H1 + {Z0,chi}]` is the named step.
* **H2 (by hand, section 6).** A zero `u0` of `G` is simple, is not a zero of `F`, and is not
  `+-i`; a loop about it changes `log G` by `2 pi i`.

## Sources

| Source | Status |
| --- | --- |
| Note 129 sections 1 to 7 | **read in full** |
| Note 187 sections 1 to 5 | **read in full** |
| Leaf `r3-k9-uc-ub-order-eight-nine-rows` (md and chem) | **read in full** |
| Leaf `r2-g6b-ub-seventh-pole-nonvanishing` (md) | **read in full** |
| Leaf `r2-g6b-cplus-minus-nonzero-A-a-B1` (relevant sections) | read in part |
| Leaf `r3-k5-tie-wieferich-per-prime-audit` (relevant sections) | read in part |
| `H-README.md`, `H-ROUND2.md` (G6b), `H-ROUND3.md` (k9), `LEAF_B.md` (H, H6, H7) | read |
| Note 186 sections 1, 4, 8 | read in part |
| Notes 74, 126, 127, 128, 130, 181, 185 | **quoted only**, through 129, 187 and the leaves |
| Wieferich primes, Dirichlet/Chebotarev | textbook; the audit leaf and the program use them |

Nothing in the proof rests on a paper or note that was only quoted. The two quoted-only
places that matter elsewhere (`note 74` in `r2-g6b-ub-seventh-pole-nonvanishing`, note 127
in its Lucas drop) are not used here: this leaf uses only notes 129 and 187, both read.

## 1. Setting

Use note 129's units with `G = 1`, rational masses `alpha != gamma`, `alpha+gamma = 1`,
`c > 0`, `K = 1+c`. Work on an algebraic arc with `J = 0`, in the band with `q = (1,0,0)+s^5Q`,
`u = (0,1,0)+s^5U`. By note 129 section 3, the budget (2) forces `a = 0` in this band. Let
`n = j+1 >= 1`, `N(n) = 2p+6+3n`. On the circle let `g_sigma = (1,-sigma i,0)/2`, so
`G_sigma = Y.g_sigma`, `G_+ = G`, `G_- = F` in the chart R4. Put

```
g_sigma(u) = G_sigma(u)^p R(u)^(-2p),     ell_sigma(u) = log(G_sigma(u)/R(u)^2),
H_sigma(u) = C_sigma R^-3 + Dbar Y3^2 R^-5,   Dbar = 3 c alpha gamma (alpha^2-gamma^2)/4.
```

`Dbar != 0` because `alpha != gamma`. On `U_b` (`n^2 = l^2`, `N2 = 0`) we have `nl = +-n^2`,
`A = C = N1/2`, `A != 0` for `0 < n^2 < 1/2`, and `nl != 0`. The row at index `n` is

```
Row_n^sigma = (-1/(sigma i))^n B0^n [ g_sigma H_sigma ](0).                   (1)
```

`B0` is `d/dT` along the signed-time flow (after `a = 1`); by R3 this is the `n`-th
signed-time derivative at the launch point. The minus sign of the f B bracket and the common
`-1/f` of note 129 section 4 are absorbed into the common factor, as there.

## 2. The Fermat quotient `M_p/p`: identity refuted, conditional statement proved

**Proposition 1 (Fermat).** For odd `p` not dividing `alpha gamma`,
`M_p = alpha(-gamma)^p + gamma alpha^p` is divisible by `p`, so `M_p/p` is a p-adic integer.

Proof. `(-gamma)^p = -gamma^p` and `alpha^p = alpha` in `F_p`; so
`M_p = alpha gamma(alpha^{p-1} - gamma^{p-1}) = 0`. QED.

**Proposition 2 (the identity reading is false).** `M_p/p = 0 mod p` is not an identity in
`p`. Counterexample: `alpha = 1/3`, `gamma = 2/3`, `p = 5`. Then
`M_5 = (1/3)(-2/3)^5 + (2/3)(1/3)^5 = -10/243`, `M_5/5 = -2/243`, and
`(M_5/5) 3^5 = -2 != 0 mod 5`. The equality holds exactly at the Wieferich primes of the
mass ratio; for `alpha = 1/3` these are `1093` and `3511` up to `10007`. The program checks
both directions at `5, 7, 11, 13, 23, 101, 1009, 1093, 3511`.

**Proposition 3 (`J = 0` forces it; re-derivation of J2).** Under note 129's hypotheses,
if `J = 0` on the arc then `M_p/p = 0 mod p`.

Proof. This is note 129 section 5, re-derived. At the constant point `e, z`, and for each
`j >= 1`, the coefficient of degree `l(N(j)-1)` of `J` is zero. By R1, R2 only row (3)
contributes there:

```
-c (M_p/p) sum_sigma (-1/(sigma i))^(j+1) (e.g_sigma)^p (B0^(j+1) R^-1)(e,z) = 0.       (2)
```

At the constant point `B0^2 R^-1 = 3w^2 - K` and `B0^3 R^-1 = 5w(2K-3w^2)`, both nonzero by
note 129's hypotheses `w(3w^2-K)(2K-3w^2)(3K-w^2) != 0`. Use `j = 1` and `j = 2`. In `F_p`,
`(e.g_sigma)^p = e.g_sigma`, and the sign sums are `-e_1` and `-e_2` (checked in
`sign_sums_are_e1_and_e2`: the map is real-linear, checked on the two basis vectors). So the
two equations are `M_p/p e_1 (3w^2-K) = 0` and `M_p/p e_2 5w(2K-3w^2) = 0`. Since
`e_1^2 + e_2^2 > 0` by note 129 (1), at least one of `e_1, e_2` is nonzero, and the
corresponding derivative is nonzero. Hence `M_p/p = 0 mod p`, provided the primes are selected
so that `i`, the reciprocals, and `3w^2-K`, `2K-3w^2` reduce nonzero. QED.

The equivalence reported by the earlier leaf is
`M_p/p = 0 mod p <=> alpha^{p-1} = gamma^{p-1} mod p^2`, i.e. a Wieferich condition of the
mass ratio; it is not a congruence identity. **Consequence for the parent.** The parent uses
`M_p/p = 0` only inside the hypothesis `J = 0` (J2 of
`r3-k9-uc-ub-order-eight-nine-rows`), e.g. to kill the `Delta = 8` rows. That use is sound.
Any statement that `M_p/p = 0` holds before `J = 0` is assumed must be withdrawn; it is false
at `p = 5`. The parent's "zero (J2)" entries are unaffected because the whole computation is
conditional on `J = 0`. The clause "prove `M_p/p = 0 mod p`" of the assigned lemma is
therefore true only in the conditional reading; the unconditional reading is refuted.

## 3. The Bell identity for every `m >= 1`

**Proposition 4.** For every `m >= 1`,

```
B0^m (G^p R^(-2p)) = p G^p R^(-2p) B0^m(log(G/R^2))   (mod p^2).                 (3)
```

Proof. Write `g = exp(p ell)`, `ell = log(G/R^2)`; then `B0 g = p g B0 ell` exactly, which is
the chain rule. Claim by induction: for each `m >= 1` there is a rational `b_m` with
`B0^m g = p g B0^m ell + p^2 b_m`. The base `m = 1` has `b_1 = 0`. If the form holds at `m`,
then

```
B0^(m+1) g = p (B0 g)(B0^m ell) + p g B0^(m+1) ell + p^2 B0 b_m
           = p g B0^(m+1) ell + p^2 ( g (B0 ell)(B0^m ell) + B0 b_m ),
```

using `B0 g = p g B0 ell`. So `b_(m+1) = g (B0 ell)(B0^m ell) + B0 b_m`, which is the
explicit recursion for the correction terms. QED.

The program checks `m = 2, 3, 4` as polynomial identities after clearing `G^(p-m)` (each
difference is `p^2` times a polynomial in `p, G, G_1, ..., G_m`), and checks the induction
step as a universal algebraic identity in `g, a, b, ell1, B0a, B0b`. The `R^(-2p)` factor is a
unit with the same log-derivative; it is included by replacing `G` with `G/R^2` and using
`B0 log R = (B0 R)/R`.

## 4. Leibniz and the fixed part over all `n`

**Proposition 5.** For every `n >= 1` and smooth `H`,

```
B0^n(g H) = g B0^n H + p g sum_{k=1}^n C(n,k) (B0^k ell)(B0^(n-k) H)   (mod p^2).   (4)
```

Proof. Leibniz and Proposition 4 with `B0^k g = p g B0^k ell mod p^2` for `k >= 1`. QED.

The p-part is `p g` times `sum_{k=1}^n C(n,k)(B0^k ell)(B0^(n-k)H)`. The n-th derivative of
`(ell - ell(0)) H` is `sum_{k=0}^n C(n,k)(B0^k ell)(B0^(n-k)H) - ell(0) B0^n H`, and the
`k = 0` term is exactly `ell(0) B0^n H`; so that sum is the n-th Taylor coefficient of
`(ell - ell(0)) H` at `T = 0`. Thus, with `rho_sigma = -1/(sigma i)` a unit and the flow time
`u(rho_sigma T)`,

```
L_sigma(T) := g_sigma(0) ( ell_sigma(u(rho_sigma T)) - ell_sigma(0) ) H_sigma(u(rho_sigma T))   (5)
```

is the exponential generating function in `n` of the row's p-part, up to the unit
`rho_sigma`. This is "over `n`", not selected `n`: the identity of generating functions is
the Taylor-series statement of (4) for every `n` at once. The parent's `ell_sigma(sigma T)`
is (5) after absorbing `rho_sigma` into the signed time; the unit does not change the
monodromy in `u`, which is what section 6 uses.

The program checks the binomial coefficient identity for `n = 1, 2, 3` and the induction form.

## 5. The entire fixed valuation `-j` part at `N(j+1)`, and H1

At order `N(j+1)`, after multiplying `J` by `p^(j+1)`, the terms of valuation `-j` are those
that survive mod `p` in the second digit. They are of four kinds (the parent leaf's section
6.3, made precise):

1. **p-parts of the leading rows.** The `n = j+1` rows (1), whose p-parts are `p L_sigma` by
   section 4. Their scalars are `C_sigma` (unknown first digit, a solution of R5) and `Dbar`
   (fixed, nonzero). The Dbar part is row F1 of the enumeration, `(1,0,0,2,0,0,1,0,0)`.
2. **Second digits of the leading scalars.** If `C_sigma = C_sigma^(0) + p C_sigma^(1)`, the
   `p C_sigma^(1)` term multiplies `B0^n(g H) = g B0^n H + O(p)`, i.e. `g` times a rational
   function of `u`. The fixed second digit of `Dbar` likewise multiplies `g B0^n(Y3^2 R^-5)`.
   Both are rational in `u` after the unit `g` is stripped.
3. **Rows of valuation `-j` at order `N(j+1)`.** These are F2, F3, the `r = 3` rows with
   `b = 1`, and the loss rows (the parent's section 6.3). Only their *first* digits count
   here; their p-parts are one p-adic digit lower. At `a = 0` a first digit is a mod-`p`
   object. Mod `p`, `G_sigma^p R^(-2p) = G_sigma R^-2` (Frobenius), and `B0` of it is
   `p G_sigma R^-2 B0(log(G_sigma/R^2)) = 0`, so every `B0`-tower on the common factor
   reduces to `G_sigma R^-2` times a rational function of `u`: single-valued, with a zero at
   `u0` but no log. What remains is built from `Y, V = Y'/R, R` and fixed inner data, acted
   on by `B0`, outer/tilt brackets, and outer-time convolutions. `B0` and the brackets keep
   rational functions; a time convolution integrates a rational function with poles only at
   `R = 0` against `R du`, whose antiderivative is rational plus `log(u -+ i)`. So the only
   logarithms are at `u = +-i`. F2 also dies mod `p` by the uncounted factor `sigma p`
   (the parent's hand step); that vanishing is not needed for the monodromy conclusion,
   because F2 lies in this single-valued class either way.
4. **Arc variations**, i.e. the `t`-derivatives of lower orders `N(j), N(j)+1, N(j)+2`, and
   the index-`(j+1)` row (3) at order `N(j+1)-1`.
   * A data derivative of `g = exp(p ell)` is `p g (data derivative of ell)`, one p-adic digit
     down, so it is not a valuation `-j` term.
   * A data derivative of `B0^n H` is `B0^n(data derivative of H)`: the chart
     `Y(u) = (1-u^2)N + 2uP`, `aT = u+u^3/3` makes `Y`, `V` and `T = (u+u^3/3)/a` rational
     in `u`, so data derivatives of the zero-energy Kepler flow are rational in `u` near
     `u0` (`R(u0) != 0`), hence meromorphic there.
   * Data derivatives of time convolutions stay convolutions of rational functions, with logs
     at `u = +-i`.
   * The row (3) at index `j+1` and order `N(j+1)-1` carries `M_p`; by Proposition 3,
     `M_p/p = 0`, so it vanishes (its own logarithm is one digit down).

**Proposition 6 (H1, at `a = 0`).** Let `C` be the class of functions of `u` that are rational
with poles only at `R = 0` (that is, at `u = +-i`), together with `C`-linear combinations of
`log(u - i)` and `log(u + i)` with rational-in-`u` coefficients. At `a = 0`, every
valuation `-j` term at order `N(j+1)` other than the p-parts of the leading rows lies in `C`;
in particular it is single-valued in a neighbourhood of any zero of `G` or `F`.

Proof (as a list of closure lemmas). Cases 2, 3, 4 of the enumeration. The bookkeeping step is
the induction over note 126 section 1's recursion `chi = delta^-1[(1-M)H1 + {Z0,chi}]`, where
`delta = {., G0}` (note 124 section 1) is the homological operator, `M` the frequency-zero
projection and `Z0` the normal-form remainder. The class `C` is closed under each operation
that occurs, as follows.

* **B0.** `B0 = R^-1 d/du` (chart R4). It maps rational functions to rational functions and
  raises the pole order at `R = 0` by at most one; it is a derivation, so it preserves `C`.
* **Outer and tilt brackets.** `{Z0, .}` with `Z0 = Z0(Y, V, inner data)`: at `a = 0` the
  outer data `Y(u)`, `V(u)` are rational in `u` (chart R4), and a Poisson bracket of rational
  functions of the outer data is rational (`Y3`, `V` and `R` are the only `u`-dependent
  entries). So brackets preserve `C`.
* **Inner mean `M`.** The mean over the fast inner angle of a rational function of `u` times
  inner data is again rational in `u`; `M` preserves `C`.
* **Inner `delta^-1`.** Division by the inner frequency `sigma i p` (note 126 section 1) is
  multiplication by a constant; it preserves `C`.
* **Outer `delta^-1` (the single analytic input).** The outer homological inverse is the
  zero-mean time integral along the zero-energy Kepler flow. By chart R4 the flow time
  `T = (u + u^3/3)/a` is a polynomial in `u` and `dT = R du / a`; its critical points are
  `dT/du = R/a = 0`, that is `u = +-i` (note 128 section 3, note 187 section 2). A rational
  function with poles only at `u = +-i` therefore has an antiderivative that is rational
  except for residue multiples of `log(u - i)` and `log(u + i)` (partial fractions). So the
  outer `delta^-1` maps `C` into `C`.
* **Arc variations.** A data derivative of a zero-energy Kepler datum is rational in `u`
  (`dT/du = R/a`), so it preserves `C`; a data derivative of `G_sigma^p R^(-2p)` is one p-adic
  digit down, hence not a valuation `-j` term.

The one step not written out formally is the bookkeeping induction that the recursion
terminates in finitely many of these operations at each order — that is the named `sorry`
`first_digit_recursion_stays_rational_at_a_zero`. Every closure lemma above is elementary, but
the induction over the recursion is what the program does not check. QED modulo it.

The program enumerates the rows: at `Delta = 9` there are `10` survivors, `3` with fixed
scalar, namely F1 `(1,0,0,2,0,0,1,0,0)`, F2 `(1,1,0,2,0,0,0,0,0)`, F3
`(1,1,0,2,1,0,0,0,0)`, and `2` vanishing (`M_p/p`). This is the **entire** fixed part:
F1 is the log `L_sigma`; F2 dies; F3 is a convolution, single-valued at `u0`. There is no
other fixed-scalar row.

## 6. The monodromy module at a zero of `G` (H2)

Let `u0` be a zero of `G = A(1-u^2)+2Ju`. It is simple: the discriminant is
`4(A^2+J^2) != 0`, since `|A^2+J^2| = (n^2+l^2)/4` (program
`discriminant_of_g_is_four_a_squared_plus_j_squared`, `cross_term_is_minus_n_l_over_two`).
`u0` is not a zero of `F`: `C G - A F = 2u(CJ+AD)`, and a common zero would force
`u0(CJ+AD) = 0`; `u0 != 0` because `G(0) = A != 0`, and `AD+JC = -nl/2 != 0`. `u0 != +-i`:
`2A +- 2iJ = (N1 +- P2) +- i P1` on `U_b`, and `P1 = -nl/N1 != 0`. So `R(u0) != 0` and
`dT/du = R/a` is nonzero there; the chart is a local coordinate and `log G` is single-valued
away from `u0`.

A small positive loop about `u0` sends `ell_+ = log(G/R^2)` to `ell_+ + 2 pi i` (simple zero);
`ell_- = log(F/R^2)` is regular at `u0` (zeros of `F` are disjoint). By Proposition 6, no
other valuation `-j` term branches at `u0`. Therefore the generating function `L_+` of (5)
has monodromy

```
L_+  ->  L_+ + 2 pi i g_+(0) H_+(u),     g_+(0) = G(0)^p = A^p,
```

for every base point `u` near `u0`. The second-digit equation over all `n` is an identity of
single-valued generating functions (the lift of section 7), so the total monodromy must
vanish:

```
A^p H_+(u) = 0   for all u near u0.                                             (6)
```

Now `H_+ R^5 = C_+ R^2 + Dbar Y3^2`. Its coefficient of `u` is `4 Dbar n l`, independent of
`C_+` (program `u_coefficient_of_h_plus_numerator_is_four_n_l_dbar`). Since `Dbar != 0`
and `nl != 0`, this coefficient is nonzero, so `H_+` is not the zero function for any value
of `C_+`. Also `A^p != 0` (`A = N1/2 != 0` on `U_b`). So (6) is impossible. We conclude:

**Theorem 7 (order-nine obstruction at `a = 0`).** At `a = 0`, on every launch with
`alpha != gamma`, `A != 0`, `C != 0`, `nl != 0` (so on all of `U_b` with `0 < n^2 < 1/2`),
`J = 0` fails at order `N(j+1)` in the second p-adic digit. The obstruction is at `Delta = 9`,
below the order-ten pole. It rests on R1 to R5 (read), H1 (case analysis plus the named
induction `sorry`) and H2 (hand).

**Remarks.** (a) The Dbar part alone, `g Dbar (ell - ell(0)) Y3^2 R^-5`, need not have
nonzero monodromy at a particular `u0` (`Y3(u0)` can vanish); the contradiction uses the
whole function `H_+`, which is nonzero for every `C_+` because of its `u`-coefficient. This
is why "fixed scalar" and "nonzero function" must be kept apart. (b) Both signs' fixed parts
exist; only the plus sign branches at `u0`, because the zeros of `G` and `F` are disjoint.
(c) The factor `A^p` is `A` mod `p` at a selected prime; either way it is nonzero.

## 7. The second-digit linear system and the explicit recursion

Let `U = (C_+, C_-)` be the first-digit unknowns at index `n` (the `r = 3` coefficient is
absorbed into `C_sigma`, as note 129 section 4 says). The first-digit equations at index `n`
are

```
F_n(U) := sum_sigma (-1/(sigma i))^n g_sigma(0) B0^n H_sigma(U)(0)  =  0  (mod p).   (7)
```

By R5 they have a common exact solution `U_0` over `K` for all `n`; the program marks this as
the read join. Set `U = U_0 + p V`. The second-digit equation at index `n` is

```
G_n(V) := sum_sigma (-1/(sigma i))^n g_sigma(0) sum_{k=1}^n C(n,k) (B0^k ell_sigma)(B0^(n-k) H_sigma(U_0))(0)
          + sum_a V_a R_{a,n}(0) + (fixed second digit of Dbar)  =  0  (mod p).       (8)
```

The first sum is fixed once `U_0` is chosen; its generating function is `L_sigma` with
`H_sigma(U_0)`. The `V_a` are: the second digits of `C_+, C_-`, and the first digits of the
finitely many valuation `-j` rows (F2, F3, the `r = 3` rows with `b = 1`, the loss rows).
The coefficients `R_{a,n}(0)` are reductions of fixed elements of `K`, independent of `n` in
the unknown set. **The explicit recursion for every unknown second digit** is:

* `a_1 = B0 ell`, `a_(m+1) = B0 a_m`; equivalently the complete-Bell recursion
  `Y_(m+1)(x_1,...,x_(m+1)) = sum_{k=0}^m C(m,k) Y_(m-k)(x_1,...,x_(m-k)) x_(k+1)`.
* `B0^m H` by the same recursion, and the correction terms `b_(m+1) = g (B0 ell)(B0^m ell) + B0 b_m`
  of Proposition 4.
* Assemble `G_n` from these; each `V_a` occurs with the known `n`-dependent coefficient
  `R_{a,n}(0)`, which the recursion computes in finitely many steps for every `n`.

**Proposition 8 (lift over all `n`).** If (8) is solvable mod `p` for every `n` in a finite
list, then it has a common solution `V_0` over `K` for all `n` at once.

Proof. For each finite list `L` of `n`, the solution set `S_L` of (8) is an affine subspace of
`K^N`, with `N` the number of unknowns, independent of `L`. Consistency mod `p` at infinitely
many selected primes for every finite `L` implies `S_L != empty` over `K`: if a linear system
over `K` has no solution, some fixed linear combination of its equations reads `1 = 0`, which
is detected mod `p` outside a finite bad set. The `S_L` are nested and their dimensions are
nonincreasing nonnegative integers, so the chain stabilises; the stable nonempty `S_L` lies
in every `S_L`. Hence `intersection_L S_L != empty`. QED.

This is the parent's K5, written as finite linear algebra plus a descending chain. The
program lists it as the named step `second_digit_system_lifts_over_all_n`.

## 8. The `a > 0` rows are not covered (open)

In note 129 section 7 the wider band `s^3` has rows with `a > 0` and functions
`R/G_sigma`, `1/G_sigma`, `R^2/G_sigma^2`. A time convolution of `1/G_sigma` against
`R du` has a simple pole at `u0` and integrates to `log(u - u0)` with coefficient the
residue, multiplied by the row's scalar. Those scalars are unknown (`E_sigma` for row two,
and row one carries a division by `p`, a loss via section 3, not necessarily `M_p/p`). So at
`a > 0` the monodromy module at `u0` contains unknown-coefficient logarithms, and `L_sigma`
is no longer the unique log. Whether
these can cancel the fixed `A^p H_+(u)` is a linear-dependence question between `H_+(u)` and
the residue functions; it is not decided here. The program marks it
`positive_taylor_degree_is_open`.

**Consequence for the parent.** The parent leaf says its order-nine argument is at `a = 0`
and that `a > 0` is not covered. That is correct and must be carried: the order-nine
exclusion of `U_b` is proved in the `s^5` band, where note 129 section 3 forces `a = 0`. It
is **not** proved in the `s^3` band of note 129 section 7. If the H7 arc produced by the
height descent can lie in the `s^3` band, the `U_b` exclusion at `Delta = 9` is open there,
and the parent's claim must be read as conditional on the `s^5` band. The same warning
applies to the parent's sentence "This argument does not use `U_b`; it applies wherever 129
sec 4 applies with `nl != 0`": section 4 is the `s^5` band.

## 9. What is proved, what is not, and checks

**Proved, conditional on R1 to R5 (read) and H1, H2 (hand).**

* Proposition 3: `J = 0 => M_p/p = 0 mod p`, and the sign sums of note 129 (3).
* Proposition 4: `B0^m(G^p R^(-2p)) = p G^p R^(-2p) B0^m(log(G/R^2)) mod p^2` for every `m >= 1`.
* Proposition 5 and (5): the fixed part over all `n` has generating function `L_sigma`.
* Proposition 6: no non-leading valuation `-j` term branches at a zero of `G` at `a = 0`.
* Theorem 7: the order-nine obstruction at `a = 0`.

**Refuted.** `M_p/p = 0 mod p` as an identity (Proposition 2, `p = 5`). The parent's use of
`M_p/p` inside `J = 0` is unaffected; an unconditional use is not licensed.

**Not proved.** The formal induction over the recursion in H1 (named `sorry`). The `a > 0`
case (section 8). The second-agent check of the whole argument (strict closure). R1 to R5
themselves are read from notes 129 and 187, not re-derived.

**Named `sorry` steps** (`--sorries` output, exact):

1. `note_129_equation_three_at_the_constant_point`: row (3) at the constant point and the
   values `B0^2 R^-1 = 3w^2-K`, `B0^3 R^-1 = 5w(2K-3w^2)`; read from note 129 section 5.
2. `first_digit_recursion_stays_rational_at_a_zero`: the bookkeeping induction over the
   recursion `chi = delta^-1[(1-M)H1 + {Z0,chi}]` for H1; the six closure lemmas it rests on
   (section 5) are elementary and written out.
3. `second_digit_system_lifts_over_all_n`: the descending-chain lift, Proposition 8.
4. `positive_taylor_degree_is_open`: the `a > 0` case, section 8.

**Program results.** `uv run chemlean ...` prints

```
Delta = 9 rows: 10, fixed: 3, zero: 2
M_p/p at p=5: nonzero; at p=1093,3511: zero
...: not finished (4 assertions, 25 theorems; resting 7 on sorry, 2 on assumptions)
```

`uv run chemlean --sorries ...` lists the four steps above and names
`order_nine_obstruction_at_a_zero` as waiting on steps 1, 2 and 3. The 4 assertions are the
`Delta = 9` fixed-row list (two), the `M_p/p` prime table (one) and the `p = 5` counterexample
(one).

**Strict closure: no.** There is no second-agent check of the whole argument, and the read
joins R1 to R5 remain (note 129 sections 4-5 and note 187 section 2). The `a > 0` case is
open. Under the strict rule of `H-README.md` this leaf is not closed, and it does not by
itself close k9. It does make the `a = 0` second-digit obstruction a proved statement
instead of the parent's hand join `K4`/`K5`, and it removes one false unconditional reading
of `M_p/p = 0`.