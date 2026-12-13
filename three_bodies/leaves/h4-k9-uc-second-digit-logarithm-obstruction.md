# h4: U_b is a degenerate apsis, and the second p-adic digit carries an uncancelled logarithm

Lemma `h4-k9-uc-second-digit-logarithm-obstruction` (serves k9-uc, the `U_b` core). Kind: computation
plus a hand proof. Program:
[h4-k9-uc-second-digit-logarithm-obstruction.chem.py](h4-k9-uc-second-digit-logarithm-obstruction.chem.py).
`uv run chemlean` on that file prints the six lines listed in section 12 and ends
`not finished (1 assertions, 20 theorems; resting 5 on sorry)`; `--sorries` lists the four named steps
of section 11; `ruff check` and `ruff format --check` are clean. I ran those on this file only; I did
not run pytest or `--sorries` on `general_theorem.chem.py`.

**Status: proved-conditional.** The statement below is at `a = 0` in the `s^5` band of note 129.
Everything analytic is shown, conditional on the four named steps O1 to O4 and the read joins R1 to
R5, H2. It is not the whole lemma (which asks for no `sorry` and a second-agent check), and it is not
`U_c`. `strict_closed = false`.

## What this pass adds

1. **The apsidal degeneracy of `U_b` is now derived, not asserted.** At an outer apsis (`Y.V = 0`)
   the two branches of the zero-energy Kepler chart are the turned time `u` and `-u`, so both
   branches have the same critical values `+- 2 i/(3 a)` (note 128 sec 3 with `U_0 = 0`; note 187
   sec 2). Note 129 sec 5 separates the branches by "the other branch, which is regular"; at an
   apsis that separation fails. On the general apsidal family the fifth-order pole
   `Dbar [A Y3(u)^2 + C Y3(-u)^2]/R^5` is nonzero and note 187 sec 4's determinant
   `8 i n l (n^2-l^2)` does not vanish, so the first digit already contradicts `J = 0`. On `U_b`
   (`n^2 = l^2`, `N2 = 0`) also `A = C = N1/2`, and the exact identity

   ```
   A Y3(u)^2 + A Y3(-u)^2 = 2 A n^2 R^2      (l^2 = n^2),   R = 1+u^2,
   ```

   collapses the R^-5 coefficient to a multiple of R^2. **The fifth-order pole is gone.** The
   first-digit function becomes `A (C_+ + C_- + 2 Dbar n^2)/R^3`, and `f = const` forces the single
   consistent condition `C_+ + C_- + 2 Dbar n^2 = 0`. So order six gives no contradiction on `U_b`,
   and order nine is the first obstruction. This confirms the father's "order nine, not order ten"
   and explains why the whole second-digit route exists. It also confirms note 187 sec 4's
   determinant vanishing and strengthens it: the R^-5 term does not merely cancel for special
   `A, C`, it collapses identically for every `(n, l)` with `|l| = |n|`.

2. **The census is split into its arithmetic half (proved) and its read half (R1).** The budget
   `(2)` of note 129 sec 2 is `j`- and `p`-free, so its `a = 0` integer solutions are a fixed finite
   set; the program enumerates them (`cost-6 rows at a=0: 10`, with `b = 0` members exactly the two
   leading rows `(1,0,2,0,0)`, `(3,0,0,0,0)`). The completeness of the list and the vanishing of the
   `b > 0` rows are read from note 129 sec 2-4 (R1).

3. **The second-digit log coefficient is pinned down.** `W_+ R^5 = C_+ R^2 + Dbar Y3^2` has
   `u`-coefficient `4 Dbar n l`, independent of the unknown `C_+`; with `Dbar != 0` and `n l != 0`
   it is nonzero, so `W_+` is not the zero function and not a constant for **every** `C_+`. No lift
   of the first-digit scalars is needed for this.

4. **The single crux is named exactly.** Everything reduces to O3 (the father's K5): the second-digit
   numbers `E_n` are the Taylor coefficients of one analytic `S(T)`. The leading part is proved
   (each leading row's generating function is `L_sigma`, fixed because `C_sigma, Dbar` are fixed arc
   data); the residual is that the non-leading shapes recur at each `n` with `n`-free scalars.

## Joins made by reading or by hand (no program checks them)

* **R1 (O1, read).** Note 129 sec 2-4 (read in full): the budget `(2)`; the complete row list at order
  `N`; the two leading rows `r = 1, L = p+2` and `r = 3, L = p`, both `J0 = j`; the vanishing of the
  `b > 0` rows by the mean-quadrupole ideal of sec 3. For the cost-6 rows with two static tides, rule
  V4 of `r3-k9-uc-ub-v4-outer-bracket-rule` (read; proved there conditional on its own reads).
* **R2 (read).** Note 129 sec 5: the first-digit equations are consistent; `J = 0` forces
  `M_p/p = 0 mod p` (re-derived in `h4-k9-uc-second-digit-fixed-part` sec 2, read). Used only to kill
  the order `N-1` row `(3)`.
* **R3 (read; = the assembly, O3).** Note 129 sec 5, note 126 sec 1: the `n`-th equation is the
  `n`-th signed-time derivative at the launch, so the family over `n` is one function of `T`. Read,
  not derived here; this is the load-bearing join (section 9).
* **R4 (read).** Note 187 sec 2 (read in full): chart `Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`,
  `aT = u+u^3/3`, `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du`, `A = N.g+`, `C = N.g-`, `J = P.g+`,
  `D = P.g-`. The two time signs are `u` and `-u` (an apsis), the reflected derivative `aR^-1 d/du`.
* **R5 (read).** Note 126 sec 1 (read): the recursion `chi = delta^-1[(1-M)H1 + {Z0,chi}]`; the inner
  inverse divides by the constant `sigma i p`; the outer inverse is the zero-energy Kepler time
  integral, critical points `u = +-i`.
* **O2 (section 6; named `sorry` `non_leading_terms_are_single_valued_at_u0`).** At `a = 0` every
  non-leading second-digit term has monodromy **zero** about a simple zero `u0` of `G` (class `C`).
  The closure lemmas are written; the bookkeeping induction over R5 is not.
* **O3 (section 9; named `sorry` `second_digit_assembly_over_n`).** `E_n = S^{(n)}(0)` for one fixed
  analytic `S`. Leading part proved; non-leading part open.
* **H2 (section 5, hand).** A zero `u0` of `G` is simple, is not a zero of `F`, and is not `+-i`, so
  `R(u0) != 0` and a loop about `u0` changes `log G` by `2 pi i`.

## Sources

| Source | Status |
| --- | --- |
| Note 129 sections 1 to 7 | **read in full** |
| Note 126 sections 1, 2 | **read** |
| Note 187 sections 1, 2 | **read in full** |
| Note 128 section 3 (parabolic chart) | **read** (for the critical-value structure of section 2) |
| Leaves `h4-k9-uc-second-digit-fixed-part`, `h4-k9-uc-degree-one-obstruction`, `h4-k9-uc-characteristic-zero-lift`, `h4-k9-uc-leading-log-monodromy-nonzero` | **read in full** |
| Leaf `r3-k9-uc-ub-order-eight-nine-rows`, `r3-k9-uc-ub-v4-outer-bracket-rule` | **read in full** |
| `H-README.md`, `H-ROUND2.md`, `H-ROUND3.md`, `CORE-H-k9-uc.md`, `LEAF_B.md` (H, H6, H7) | read |
| Notes 74, 122, 124, 125, 127, 130, 181, 185, 186 | **quoted only**, through 126, 129, 187 and the leaves |
| Wieferich primes, Dirichlet/Chebotarev | textbook; not used in the monodromy step |

Nothing here rests on a source that was only quoted.

## 1. Setting and statement

Use note 129's units: `G = 1`, rational masses `alpha != gamma`, `alpha+gamma = 1`, `c > 0`,
`K = 1+c`. Work on an algebraic arc with `J = 0` in the `s^5` band of note 129 sec 1, where the
budget forces `a = 0` (note 129 sec 3). On `U_b` (`n^2 = l^2`, `N2 = 0`, `0 < n^2 < 1/2`) the
weights are `A = C = N1/2 != 0` and `nl = +-n^2 != 0`.

Let `n = j+1 >= 1`, `N(n) = 2p+6+3n`. On the circle `g_sigma = (1,-sigma i,0)/2`, `G_sigma = Y.g_sigma`;
in the chart R4, `G_+ = G`, `G_- = F`. Put

```
g_sigma(u) = G_sigma(u)^p R(u)^(-2p),   ell_sigma(u) = log(G_sigma/R^2),
H_sigma(u) = C_sigma R^-3 + Dbar Y3^2 R^-5,   Dbar = 3 c alpha gamma (alpha^2-gamma^2)/4.
```

`Dbar != 0` because `alpha != gamma`. `A^p` is nonzero since `A = N1/2 != 0`.

**Theorem (order `N(n)`, second digit, `a = 0`).** At `a = 0`, for every `n >= 1` and every
sufficiently large prime `p` outside a finite bad set, `J = 0` on the arc fails in the second p-adic
digit of the coefficient of `s^{N(n)}` at the constant point. The log coefficient is `A^p W_+(u)` with
`W_+ = C_+ R^-3 + Dbar Y3^2 R^-5`, nonzero and nonconstant for every value of the unknown scalar
`C_+`. The first such order is `N(1) = 2p+9`, i.e. `Delta = 9` (`Delta = 6+3n`); the order-ten pole
(H772) is later. **Proved conditional on O1 to O3.**

**What is out of scope.** The `s^3` band of note 129 sec 7 (`a > 0`, step O4) and the descent from
an algebraic arc to a rational launch (parent). Neither is claimed here.

## 2. The apsidal degeneracy of `U_b` (new)

At an apsis `Y.V = 0` the apsidal parameter is `U_0 = 0` (note 128 sec 3: `U_0 = w/L`, `w = e.z`),
so `D(U_0) = 0` and the two branches of `aT = D(u) - D(U_0) = u + u^3/3` are `u(T)` and `u(-T) = -u(T)`
(note 187 sec 2: "the two signs of time are described by parameters `u` and `-u`"). Hence **both
branches have the same critical values** `+- 2 i/(3 a)` (note 128 sec 3). This is exactly the case
note 128 sec 3 excludes for the general apsis ("their centres could agree only if `D(U_0) = 0`").

The first-digit function of note 129 sec 5 is, with `e = N` at the launch so `e.g_+ = A`, `e.g_- = C`,

```
f(T) = A [C_+ R^-3 + Dbar Y3(u)^2 R^-5] + C [C_- R^-3 + Dbar Y3(-u)^2 R^-5],
```

as a function of `u = u(T)`. The R^-5 coefficient (times `R^5`) is `Dbar [A Y3(u)^2 + C Y3(-u)^2]`.
With `Y3(+-u) = n(1-u^2) +- 2 l u`:

* `Y3(u)^2 + Y3(-u)^2 = 2 (n^2 (1-u^2)^2 + 4 l^2 u^2)` (the even part),
* `Y3(u)^2 - Y3(-u)^2 = 8 n l u (1-u^2)` (the odd part),
* `(1-u^2)^2 + 4 u^2 = (1+u^2)^2 = R^2` (perfect square).

So, **with `A = C` and `l^2 = n^2` (both true on `U_b`)**,

```
A Y3(u)^2 + A Y3(-u)^2 = 2 A n^2 R^2,   hence   Dbar [A Y3(u)^2 + C Y3(-u)^2] / R^5 = 2 A Dbar n^2 / R^3.
```

The fifth-order pole collapses to a third-order pole. The whole first-digit function is

```
f = A (C_+ + C_-) R^-3 + 2 A Dbar n^2 R^-3 = A (C_+ + C_- + 2 Dbar n^2) / R^3.
```

`f = const` (note 129 sec 5's (5)) forces `C_+ + C_- + 2 Dbar n^2 = 0`, since `1/R^3` is a
nonconstant function. **This is one linear condition, and it is consistent.** So the first-digit
(order-six) route gives **no** contradiction on `U_b`. The general apsidal family instead has
`n^2 != l^2` and the two u=+-i conditions `A(n+l i)^2 + C(n-l i)^2 = 0`, `A(n-l i)^2 + C(n+l i)^2 = 0`
with determinant `(n+l i)^4 - (n-l i)^4 = 8 i n l (n^2-l^2) != 0` (note 187 sec 4), which is a
contradiction; that hypothesis fails on `U_b`. This is the reason the father's obstruction is at order
nine, not order six or ten.

The program checks the split identities, the perfect square, the collapse, the first-digit reduction,
and the determinant (`the_elemental_identity`, `y3_squares_split_even_odd`,
`the_apsidal_fifth_order_numerator_collapses_on_ub`,
`the_first_digit_function_reduces_to_one_condition_on_ub`,
`the_collision_conditions_have_determinant_eight_i_n_l_difference`; the last is checked with `i` a
symbol, `i^2 + 1` carried explicitly).

## 3. The Bell identity and the second-digit log coefficient

**Proposition 1 (Bell).** For every `m >= 1`,
`B0^m(G^p R^(-2p)) = p G^p R^(-2p) B0^m(log(G/R^2)) (mod p^2)`. Proof: `g = exp(p ell)`; Faà di Bruno
gives `B0^m g = exp(p ell) Y_m(p ell_1, ..., p ell_m)`, a partition with `k` blocks carrying `p^k`, so
`Y_m = p ell_m mod p^2`. (This is Proposition 4 of `h4-k9-uc-second-digit-fixed-part`, read; the
program of that leaf checks `m = 2,3,4` and the induction step. This leaf reuses it.)

**Proposition 2 (Leibniz).** For every `n` and smooth `H`,
`B0^n(g H) = g B0^n H + p g sum_{k=1}^n C(n,k)(B0^k ell)(B0^(n-k)H) (mod p^2)`, whose p-part is `g`
times the `n`-th Taylor coefficient at `T = 0` of `(ell - ell(0)) H`. Hence the p-part of the leading
row at index `n` has exponential generating function

```
L_sigma(T) = g_sigma(0) ( ell_sigma(u(rho_sigma T)) - ell_sigma(0) ) H_sigma(u(rho_sigma T)),
rho_sigma = -1/(sigma i) a unit.
```

`H_sigma = C_sigma R^-3 + Dbar Y3^2 R^-5` has `n`-free scalars (`C_sigma, Dbar` are fixed arc data,
note 129 sec 4, R1), so `L_+ + L_-` is one fixed function. **This is the proved half of O3** (the
leading-row assembly). (Proposition 5 of the parent leaf, read.)

**Proposition 3 (the log coefficient).** `W_+ R^5 = C_+ R^2 + Dbar Y3^2` has `u`-coefficient
`4 Dbar n l`, independent of the unknown `C_+` (program
`w_plus_numerator_u_coefficient_is_four_dbar_n_l`). With `Dbar != 0` (section 1) and `nl = +-n^2 != 0`
on `U_b`, this coefficient is nonzero, so `W_+` is not the zero function and not a constant for
**every** `C_+`. The `r = 3` row contributes only the even shape `R^-3`, so it cannot cancel the
`u`-linear part. (The program also checks `Y3(i)^2 = 4(n+l i)^2 = 8 n l i` on `U_b` and the `Dbar`
identity `alpha^2-gamma^2 = (alpha-gamma)(alpha+gamma)`.)

**Consequence.** No lift of the first-digit scalars, and no solution of the first-digit system, is
needed for the nonvanishing.

## 4. The collision value

Let `ell_i(phi) = lim_(u->i)(u-i)^5 phi(u)`. Since `R^3 = (u-i)^3(u+i)^3`, `(u-i)^5 R^-3 -> 0`; and
`(u-i)^5 R^-5 -> 1/(2i)^5`. Then `ell_i(H_+) = Dbar Y3(i)^2/(2i)^5 = Dbar (n l)/4 != 0` on `U_b`
(programs `y3_at_the_collision_point`, `y3_at_collision_squares_to_eight_n_l_i_on_ub`). This isolates
the `Dbar` direction at `i` (the `C_+ R^2` term vanishes there) and is the functional the sibling leaf
uses at `a > 0`.

## 5. The local monodromy (H2)

Let `u0` be a zero of `G`. By R4/H2: `u0` is simple (discriminant `4(A^2+J^2) != 0`); `u0` is not a
zero of `F` (`C G - A F = 2u(CJ+AD)`, `G(0) = A != 0`, `AD+JC = -nl/2 != 0`); and `u0 != +-i`
(`G(i)G(-i) = 4(A^2+J^2) != 0`), so `R(u0) != 0` and `dT/du = R/a != 0` at `u0`. A small positive loop
about `u0` sends `ell_+ = log(G/R^2)` to `ell_+ + 2 pi i`, so the monodromy of `L_+` about `u0` is

```
L_+  ->  L_+ + 2 pi i A^p W_+(u).                                                 (4)
```

The constant is `A^p` because `g_+(0) = G(0)^p = A^p` in the definition of `L_+`. The parent
statement and `h4-k9-uc-characteristic-zero-lift` write the same monodromy with constant `A`
(their `kappa_+ = g A`). The two differ by the factor `A^(p-1)`, which is nonzero since
`A != 0` on `U_b`, so the nonvanishing conclusion is unchanged; this is a naming/constant
mismatch, not a logical error. It is listed again in section 11.

`ell_-` is regular at `u0` (zeros of `F` are disjoint from `G`), so `Mon_(u0)(L_-) = 0`.

The reflected product used for `u0 != +-i` is the **correct** one,
`G(u)G(-u) = A^2(1-u^2)^2 - 4 J^2 u^2`, which equals `4(A^2+J^2)` only at `u^2 = -1`. The
program checks it (`g_times_g_reflected`) and its value at `u = +-i`
(`g_at_the_collision_is_four_a_squared_plus_j_squared`). The false polynomial form
`G(u)G(-u) = 4(A^2+J^2) - 4 J^2 R(u)` is not used anywhere.

## 6. The classification (step O2)

The contradiction needs: **every non-leading second-digit term has monodromy about `u0` equal to
zero.** At `a = 0` the non-leading terms live in the class

```
C = { rational in u with poles only at u = +-i }
  + { rational-in-u coefficients times log(u-i) } + { ... log(u+i) },
```

whose only algebraic singularities are at `u = +-i`; a loop about `u0 != +-i` winds around neither, so
the monodromy there is `0`. The closure lemmas: `B0 = R^-1 d/du` is a derivation preserving `C`; a
Poisson bracket `{Z0, .}` with `Z0 = Z0(Y,V,inner data)` is rational at `a = 0` (`Y(u), V(u)` rational
by R4), so preserves `C`; the inner mean `M` preserves `C`; the inner `delta^-1` is a constant; the
outer `delta^-1` is the zero-energy Kepler time integral with critical points `u = +-i`, whose
antiderivative of a function in `C` is in `C` (partial fractions); arc variations are data derivatives
of rational Kepler data (rational in `u`) or of `G_sigma^p R^(-2p)` (one p-adic digit down, hence not
a second-digit term). **The one step not written out** is the bookkeeping induction that the
recursion of R5 terminates in finitely many of these operations at each order. This is the named
`sorry` `non_leading_terms_are_single_valued_at_u0`; the census input is R1.

## 7. The census: the two leading rows are the only log carriers

Note 129 sec 2 assigns a term the order `2L+2r+6b+3J0+d+5a`, with p-adic valuation `J0+b-(j+loss)`,
under the budget

```
2r + b + 3a + 2(L-p+b+a) + 3 loss + d <= 6.                                       (2)
```

**Proposition 4 (census, O1).** At `a = 0` the cost-6 rows of (2) with `b = 0` are exactly the two
leading rows `(r=1, L-p=2)` and `(r=3, L-p=0)`. The cost-6 rows with `b > 0` vanish by the
mean-quadrupole ideal of note 129 sec 3 (R1); those with `d > 0` between two static tides vanish by V4
(R1). The unique cost-3 row is removed by note 129 sec 3's loss rule.

Proof. The program enumerates (2) at `a = 0` and checks the two `b = 0` members (`cost-6 rows at a=0:
10`, `b=0 leading rows: [(1,0,2,0,0),(3,0,0,0,0)]`) and the `j`/`p`-freeness of (2). The vanishing of
the `b > 0` and `d > 0` rows and the loss rule are read from note 129 sec 3 (R1). QED modulo R1.

By Propositions 1-2 the only second-digit terms carrying `log G` are the p-parts of the two leading
rows; the minus one is regular at `u0`, the plus one has monodromy (4). Every other second-digit term
is in `C` (O2).

## 8. The contradiction (given O3)

Assume `J = 0` on the arc. By O3 the numbers `E_n = 0` are the Taylor coefficients of one analytic
`S(T)`; hence `S` is identically zero near `T = 0` and `Mon_(u0)(S) = 0`. `u(T)` is single-valued near
`u0` (`R(u0) != 0`). By Propositions 1-4 and the classification of section 6, near `u0`

```
S(T) = L_+(u(T)) + L_-(u(T)) + (terms of zero monodromy at u0),
```

so the monodromy of `S` about `u0` is `0 = 2 pi i A^p W_+(u)` for all `u` near `u0`. But `A^p != 0`
and `W_+` is not the zero function (Proposition 3), so this is impossible. Therefore `J = 0` fails at
order `N(n)` in the second digit, for every `n >= 1`, uniformly, with no lift of the first-digit
scalars. The first order is `n = 1`, `N(1) = 2p+9`, `Delta = 9`, one order below the order-ten pole.

## 9. The assembly over `n` (step O3): the single crux

Assume `J = 0` on the arc. For each `n >= 1` the second digit `E_n` of the order-`N(n)` equation is
`0`. For the monodromy argument to start, the `E_n` must be the Taylor coefficients at `T = 0` of one
analytic `S(T)` with `n`-free scalars (R3).

* **Leading part: proved (Proposition 2).** The leading second-digit numbers are the Taylor
  coefficients of `L_+ + L_-`, because the scalars `C_sigma, Dbar` are fixed arc data.
* **Non-leading part: named (`S1b`).** The non-leading rows are a fixed finite vocabulary
  (Proposition 4; (2) is `j`-free). Their scalars are determined by the one recursion
  `chi = delta^-1[(1-M)H1 + {Z0,chi}]` from the fixed input `H1`, in which `n` does not appear, so the
  scalar on a row is a fixed number (arc data) and the row's shape is `B0^n(psi)` for a fixed `psi`.
  **What is not written is the induction over the recursion showing this for every non-leading row at
  every `n`.**

Equivalently (the father's K5, `h4-k9-uc-characteristic-zero-lift` Lemmas A-C, read): the
second-digit equations over all `n` are a linear system with finitely many unknowns that do not depend
on `n`; consistency mod `p` at infinitely many primes then lifts to one characteristic-zero solution
by the descending-chain argument. `h4-k9-uc-degree-one-obstruction` Proposition 10 proves that this is
*equivalent* to the assembly `(P1)`, and that `(P1)` is *necessary and sufficient*: without it there
is no single function `S` to take the monodromy of, even though a free amplitude per order absorbs
every finite list of orders. So O3 is a real gap, not a technicality, and it is the same statement on
both `U_b` routes.

## 10. The `a > 0` case (step O4): out of scope

Note 129 sec 7 widens the band to `s^3`; then `a > 0` is possible. The rows carry the shapes
`R^(2a-r)/G_sigma^a`. The exact factor of such a row is `G_sigma^(p-a) R^(-2p+2a-r)`, analytic at
`u0`; but its second p-adic digit is `p ell_sigma` times the shape `R^(2a-r)/G_sigma^a`, which has a
pole at `u0`. So at `a > 0` the second digit carries a log of `G` with a **function-valued** coefficient,
and the `u0`-monodromy classification does not isolate a single logarithm. In the `s^5` band note 129
sec 3 forces `a = 0`, so this does not weaken the theorem of section 1 for that band. The `a > 0` case
is addressed by the sibling `h4-k9-uc-leading-log-monodromy-nonzero` through `ell_i` at `u = i`.

## 11. Named `sorry` steps and residuals

1. `census_rows_from_note_129` (O1; R1, sections 7 and 13): the completeness of the row list and the
   vanishing of the `b > 0` rows, read from note 129 sec 2-4.
2. `non_leading_terms_are_single_valued_at_u0` (O2; section 6): the class-`C` bookkeeping induction.
3. `second_digit_assembly_over_n` (O3; section 9): the assembly / char-0 lift / `n`-freeness.
4. `a_positive_rows_are_out_of_scope` (O4; section 10): the `s^3` band.

`uv run chemlean --sorries` lists exactly these four and names
`order_n_second_digit_logarithm_obstruction_on_ub` as waiting on all four.

**Residuals (open cases, not `sorry`s).** The `s^3` band; the descent from an algebraic arc to a
rational launch (parent, notes 125/126); the boundary `n^2 = 1/2`; the phase convention of the weights
`A = (N1 - i N2)/2`, `C = (N1 + i N2)/2` (h77 join 3, unchecked); the constant-factor mismatch
`A^p` here versus `A` in the parent and `h4-k9-uc-characteristic-zero-lift` (they differ by the
nonvanishing `A^(p-1)`, so the conclusion is the same); and no second-agent check, so
strict closure is **no**.

## 12. Checks

**Program results.** `uv run chemlean
three_bodies/leaves/h4-k9-uc-second-digit-logarithm-obstruction.chem.py` prints

```
order six on U_b: first-digit R^-5 coefficient collapses (fifth-order pole gone)
first-digit condition on U_b: C_+ + C_- + 2 Dbar n^2 = 0 (one condition, consistent)
determinant of the two u=+-i conditions: 8 i n lb (n^2 - lb^2) (zero on U_b)
second-digit log coefficient u-coefficient: 4 Dbar n lb (fixed, nonzero)
collision value: Y3(i)^2 = 4 (n + lb i)^2 = 8 n lb i on U_b
cost-6 rows at a=0: 10; b=0 leading rows: [(1, 0, 2, 0, 0), (3, 0, 0, 0, 0)]
...: not finished (1 assertions, 20 theorems; resting 5 on sorry)
```

`uv run ruff check` and `uv run ruff format --check` on the file: clean.

**What the program checks.** The even/odd split of `Y3^2`; the perfect square `(1-u^2)^2+4u^2 = R^2`;
the `U_b` collapse `A Y3(u)^2 + A Y3(-u)^2 = 2 A n^2 R^2` (as `... - 2 A n^2 R^2 = 8 A (l^2-n^2) u^2`);
the first-digit reduction to `A(C_+ + C_- + 2 Dbar n^2)/R^3`; the determinant
`(n+l i)^4 - (n-l i)^4 = 8 i n l (n^2-l^2) + 8 i n l^3 (i^2+1)` (so `8 i n l (n^2-l^2)` when `i^2=-1`);
the corrected reflected product `G(u)G(-u) = A^2(1-u^2)^2 - 4 J^2 u^2` and its value
`4(A^2+J^2)` at `u = +-i`; the `u`-coefficient `4 Dbar n l` of `W_+ R^5`; the collision value
`Y3(i)^2 = 4(n+l i)^2` and its `U_b` reduction `8 n l i`; `alpha^2-gamma^2 = (alpha-gamma)(alpha+gamma)`;
the budget census at `a = 0`. It does not check the analytic monodromy argument, the read row list,
the class closure, the assembly, or the `a > 0` case.

**Float runs.** None. All checks are exact rational or polynomial identities.

## 13. What is proved, what is not

**Proved (conditional on O1 to O4 and the reads).**

* Section 2: the `U_b` apsidal collapse and the first-digit reduction to one consistent condition
  (the reason order six fails and order nine is the obstruction).
* Proposition 1: the Bell identity for every `m` (inherited, checked in the parent leaf).
* Proposition 2: the Leibniz identity and the leading-row assembly into `L_+ + L_-`.
* Proposition 3 and section 4: the log coefficient `A^p W_+` is nonzero and nonconstant for every
  `C_+`.
* Proposition 4: the census arithmetic at `a = 0` (the vanishing is R1).
* Section 8: the theorem of section 1, at `a = 0`, for every `n >= 1`, in the `s^5` band.

**Not proved.** O1 (census completeness, read), O2 (class closure), O3 (assembly over `n`, the crux),
O4 (`a > 0`), and a second-agent check.

**Consequence for the parent.** `U_b` is excluded at `Delta = 9` in the `s^5` band, conditional on
O1 to O3. The order-ten pole, V4, `O7`, `R7c` are not used. The `s^3` band, the exact-`U_b` descent
to a rational launch, and `U_c` are untouched. The parent's `K4` (arc-variation meromorphy) is folded
into O2; `K5` is O3.
