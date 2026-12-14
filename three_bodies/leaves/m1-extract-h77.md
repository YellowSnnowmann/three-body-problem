# m1-extract-h77: mechanical micro-ledger for child H77 under parent H7

Date: 2026-12-14. This is the Extract step for child `H77` of parent **H7** in
[`LEAF_B.md`](../LEAF_B.md). It is read-only: it writes no proof program and edits no existing
file. It splits the exact remaining claim of `H77` into elementary obligations with one proof step
each, covers every case of that claim, and names every excluded piece and why. **No strict closure
is claimed.**

## Sources read

- [`186-b-rational-returns.md`](../notes/186-b-rational-returns.md), the whole note, for the H7
  family, conditions (1) and (2), the apsidal boundary `w = 0`, and the statement that neither the
  apsidal launch nor the small-`T` family is covered.
- [`h77-degenerate-apsidal-cases.md`](h77-degenerate-apsidal-cases.md), the whole child: joins 1
  to 6, sections 0 to 6, Proposition A, Proposition B, Proposition C, and the open-set table in
  section 5.
- [`h77-degenerate-apsidal-cases.chem.py`](h77-degenerate-apsidal-cases.chem.py), the whole
  program: its 8 theorems and the joins it declares.
- [`LEAF_B.md`](../LEAF_B.md), the H7 and H77 rows and the H77 children H771 to H774.

I did not reopen notes 187, 185, 184, 130, 129, 181, 95 or 183 beyond the child's own quotations.
No outside paper was read. The child uses no numerical run.

## The exact remaining claim of H77

`LEAF_B.md`: **H77 -- Handle exact outer apsides for separated spin projections**, with children
H771 reflect the signed branches, H772 compare poles at distinct zeros, H773 compare the highest
poles at both shared critical points, H774 carry the power margin back to the orbit. The child leaf
`h77-degenerate-apsidal-cases` serves H774 and records the status **reduced**. Its section 5 names
exactly what is still uncovered for D, and that is the remaining claim:

> On an exact outer apsidal launch `Y.V = 0` of the H7 family (so the scaled radial speed `w = 0`,
> and the `mu <= |w|` part of condition (1) fails), with fixed positive rational masses, floor one,
> `E <= -1/4`, exact rational input, separated spin projections `rho^2 = n^2+l^2 = 1-(k.m)^2 >= mu`
> and the two spin conditions (2), decide every case of the pole/reflection argument of note 187:
>
> - **(a)** `U_a`: `nl -> 0`, including exact `kt.Y = 0` or `kt.V = 0`; the missing input is the
>   quantitative independence statement A' for two near-coincident quadratics.
> - **(Sigma)** exact `nl = 0` with symmetric inner phase; the time-reversal symmetry set.
> - **(b)** `U_b`: `|nl| >= mu`, `N2 -> 0`, `n^2 - l^2 -> 0` (exact set `n^2 = l^2`, `N2 = 0`);
>   the order-six coefficient dies and the order-seven row is not computed.
> - **(c)** `U_c`: `Y.V = 0`, `S T <= C0 (ln S)^(2/3)`; the near-radial free-fall family, plus the
>   `T` regimes `[K, 2K-eps]`, `T >= 2K+eps`, `|T-2K| <= eps`, and exact `T = 0`.

Every clause above is either an eligible row below or a dropped piece. No clause is omitted.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar, polynomial or plane-geometric hypotheses and whose one step is finite algebra,
order, substitution, or quotient/remainder, provable by current chemlean (`show`, `given`, `exact`,
`abs`, `max`, cases). No row imports a continuous integral, a trigonometric derivative, an
asymptotic series, a cited source, a read-only join, external analysis, or numerical evidence. No
row assumes its own conclusion. A bound or an identity that is a declared join appears as an
explicit antecedent, never as a produced conclusion.

Notation: `X = n^2 - l^2`, `Yl = 2 n l`, `R2 = rho^2 = n^2 + l^2`, `s = 1 - u^2`; `N1, N2` are the
real components of `N` in the binary plane; `A, C, J, D` are the quadratic coefficients of
`G = A s + 2 J u`, `F = C s - 2 D u` (the leaf's `A` here is a scalar, not the outer vector `A`).

## Coverage of the child's claim

| case | exact case | disposition |
| --- | --- | --- |
| C01 | s.0 `R2 = n^2+l^2`; the two degenerations cannot be small together unless `rho` is | H77-01 to H77-03 |
| C02 | s.1 Lemma 1 exact rational test and height composition | H77-04 to H77-06; orbit height bound DROPPED (D-HEIGHT) |
| C03 | s.2 case (b): `P+ + P- = 2 X N1`, `P+ - P- = 4 nl N2`, simultaneous vanishing | H77-07 to H77-09 |
| C04 | s.2 case (b): `max(|P+|,|P-|) = |X||N1| + 2|nl||N2|`, Prop B reduction | H77-10 to H77-12 |
| C05 | s.2 case (b): `N1, N2` not both zero; exact set `n^2 = l^2`, `N2 = 0` | H77-13 to H77-19 |
| C06 | s.2 `U_b` limit `|N2| -> 0`, `X -> 0` and `N1` away from zero | H77-20; limit/closure reading DROPPED (D-LIMIT) |
| C07 | s.3 case (a): `A F - C G = nl u`; `nl = 0` gives `F = (C/A)G` and merged poles | H77-21 to H77-27 |
| C08 | s.3 case (a): A' quantitative independence, rank drop, mixed orders | DROPPED in full (D-INDEP) |
| C09 | s.3 `Sigma`: exact `nl = 0` time-reversal symmetry set | DROPPED in full (D-SYMMETRY) |
| C10 | s.4 case (c): `w = 0` gives `T = |z|^2` | H77-28, H77-29 |
| C11 | s.4 case (c): `K D = rho T (K - T/2)`, positivity, zero only at `T = 2K` | H77-30 to H77-32 |
| C12 | s.4 case (c): `|T-2K| <= eps` gives `T >= K`, hence `mu <= T` | H77-33 to H77-35 |
| C13 | s.4 case (c): fixed sign and size on `[K,2K-eps]` and `T >= 2K+eps` | H77-36, H77-37; applying 186 s.5 DROPPED (D-SIGN) |
| C14 | s.4 Prop C: `t_launch >= c T`, barrier `R <= O(S)` | DROPPED in full (D-BARRIER) |
| C15 | s.4 `U_c`: near-radial free-fall, `S T <= C0 (ln S)^(2/3)`, exact `T = 0` | DROPPED in full (D-FREEFALL) |
| C16 | s.2/s.3 order-six and order-seven pole rows of note 187 | DROPPED (D-JOIN1, D-ORDER7, D-SERIES) |
| C17 | joins 1 to 6 of the child | DROPPED (D-JOIN1 to D-JOIN6) |
| C18 | every orbit conclusion: unbounded returns, alternatives, H774 power margin | DROPPED (D-DYNAMICS) |
| C19 | any route through A06, A15, wave-integral composition | no eligible row uses them (D-ROUTE) |
| C20 | cited sources and numerical evidence | DROPPED (D-SOURCE, D-FLOAT) |

## Eligible ledger (H77-01 to H77-37, dependency order)

### Setup: the two degenerations (child s.0)

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
| --- | --- | --- | --- | --- | --- |
| H77-01 | `X = n^2 - l^2`, `Yl = 2 n l` | `X^2 + Yl^2 = (n^2 + l^2)^2` | expand `(n^2-l^2)^2 + (2nl)^2` and collect | s.0: the degenerations are two coordinates of one circle | `the_two_degenerations_cannot_hold_together` |
| H77-02 | `R2 = n^2 + l^2`, and H77-01 | `X^2 + Yl^2 = R2^2` | substitute the definition of `R2` into H77-01 | s.0: `X, Yl` lie on a circle of radius `R2` | same theorem |
| H77-03 | `X^2 + Yl^2 = R2^2`, `d >= 0`, `abs(X) <= d`, `abs(Yl) <= d` | `R2^2 <= 2 d^2` | add `X^2 <= d^2` and `Yl^2 <= d^2` | s.0: `nl` and `n^2-l^2` are not both small unless `rho` is | order step |

### Lemma 1: the exact rational test (child s.1)

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
| --- | --- | --- | --- | --- | --- |
| H77-04 | integers `a, b`; `b > 0`; `a != 0`; `S > 0`; `c > 0`; `b <= S^c` | `abs(a/b) >= S^(-c)` | `abs(a) >= 1` and `b <= S^c`, so `abs(a/b) = abs(a)/b >= 1/b >= S^(-c)` | s.1: a nonzero rational whose height is at most `S^c` is at least `S^(-c)` | order/quotient |
| H77-05 | integers `a, b, e, f`; `b, f > 0`; `abs(a), abs(e), b, f <= H` | `abs((a/b)(e/f)) = abs(a e)/abs(b f)`, `abs(a e) <= H^2`, `abs(b f) <= H^2` | multiply numerators and denominators and bound each integer product by `H^2` | s.1: heights compose under a product | integer arithmetic |
| H77-06 | as H77-05 and `a e != 0` | `abs((a/b)(e/f)) >= H^(-2)` | apply H77-04 to numerator `a e`, denominator `b f`, `S = H^2`, `c = 1` | s.1: a nonzero product is at least the inverse of its height | quotient/order |

### Case (b): the order-six pole pair (child s.2)

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
| --- | --- | --- | --- | --- | --- |
| H77-07 | `P+ = X N1 + Yl N2`, `P- = X N1 - Yl N2` | `P+ + P- = 2 X N1`, `P+ - P- = 2 Yl N2` | add and subtract the two defining equations | s.2: the two poles split into a sum and a difference | `order_six_pole_pair_splits_into_two_real_products` |
| H77-08 | `P+ = X N1 + Yl N2`, `P- = X N1 - Yl N2`, `P+ = 0`, `P- = 0` | `X N1 = 0` and `Yl N2 = 0` | add the two zero equations, then subtract them, and divide by `2` | s.2: simultaneous pole vanishing forces the two products to vanish | `both_order_six_poles_vanish_only_on_a_codimension_two_set` |
| H77-09 | `X N1 = 0`, `Yl N2 = 0`, `P+ = X N1 + Yl N2`, `P- = X N1 - Yl N2` | `P+ = 0` and `P- = 0` | substitute the two vanishing products | s.2: the converse, so the vanishing is an equivalence | substitution |

### Case (b): the max identity and the Prop B reduction (child s.2)

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
| --- | --- | --- | --- | --- | --- |
| H77-10 | real `a, b` | `max(abs(a+b), abs(a-b)) = abs(a) + abs(b)` | take the four sign cases of `a, b`; each side reduces to `abs(a)+abs(b)` | s.2: the `max` identity behind Prop B | cases/order |
| H77-11 | `P+ = X N1 + Yl N2`, `P- = X N1 - Yl N2` | `max(abs(P+), abs(P-)) = abs(X) abs(N1) + abs(Yl) abs(N2)` | apply H77-10 with `a = X N1`, `b = Yl N2`, and `abs(uv) = abs(u) abs(v)` | s.2: Prop B's quantity | substitution |
| H77-12 | `max(abs(P+), abs(P-)) >= mu`, `mu > 0` | `abs(P+) >= mu` or `abs(P-) >= mu` | a maximum of two reals is at least `mu` only if one of them is | s.2: select the surviving nonzero pole on a subsequence | order |

### Case (b): `N1, N2` and the exact `U_b` set (child s.2, s.5)

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
| --- | --- | --- | --- | --- | --- |
| H77-13 | `N1^2 + N2^2 = 1 - n^2`, `1 - n^2 >= mu`, `mu > 0` | `N1^2 + N2^2 > 0`; not both `N1 = 0` and `N2 = 0` | substitute and compare the sum with `0` | s.2: `N1, N2` cannot both vanish | substitution/order |
| H77-14 | `Yl N2 = 0`, `Yl != 0` | `N2 = 0` | divide `Yl N2 = 0` by the nonzero `Yl` | s.2: with `|nl| >= mu` the second factor forces `N2 = 0` | quotient |
| H77-15 | `X N1 = 0`, `N1 != 0` | `X = 0` | divide `X N1 = 0` by the nonzero `N1` | s.2: the first factor forces `n^2 = l^2` | quotient |
| H77-16 | `N2 = 0`, `N1^2 + N2^2 > 0` | `N1 != 0` | substitute `N2 = 0` into the positivity | s.2: `N1` survives when `N2` vanishes | substitution/order |
| H77-17 | `X = n^2 - l^2`, `X = 0` | `n^2 = l^2` | substitute the definition of `X` | s.2: the exact set is `n^2 = l^2` | substitution |
| H77-18 | `N2 = 0`, `X = 0`, `P+ = X N1 + Yl N2`, `P- = X N1 - Yl N2` | `P+ = 0` and `P- = 0` | substitute both zeros into the defining equations | s.2: the order-six coefficient dies on the exact set | substitution |
| H77-19 | `nl != 0`, `N1^2 + N2^2 > 0`, `P+ = 0`, `P- = 0` | `N2 = 0` and `X = 0` | H77-08 gives `X N1 = 0`, `Yl N2 = 0`; H77-14 gives `N2 = 0`; H77-16 gives `N1 != 0`; H77-15 gives `X = 0` | s.2: the exact `U_b` set, codimension two | chain |
| H77-20 | `N1^2 + N2^2 >= mu`, `N2^2 < mu/2` | `N1^2 > mu/2` | subtract the second inequality from the first | s.2: on `U_b` the surviving `N1` stays away from zero | order |

### Case (a): the two quadratics (child s.3)

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
| --- | --- | --- | --- | --- | --- |
| H77-21 | `s = 1 - u^2`, `G = A s + 2 J u`, `F = C s - 2 D u`, `A D + J C = -nl/2` | `A F - C G = nl u` | expand `A F - C G`, substitute `A D + J C = -nl/2`, collect the `s` and `u` terms | s.3: the two quadratics differ by `nl u` | `quadratics_differ_by_a_multiple_of_u_times_nl` |
| H77-22 | `G = A s + 2 J u`, `F = C s - 2 D u`, `A D + J C = 0` | `A F - C G = 0` | set `nl = 0` in H77-21 | s.3: at exact `nl = 0` the quadratics are proportional | `quadratics_coincide_up_to_scale_when_nl_vanishes` |
| H77-23 | `A != 0`, `A F = C G` | `F = (C/A) G` | divide `A F = C G` by the nonzero `A` | s.3: `F` is a scalar multiple of `G` | quotient |
| H77-24 | `A != 0`, `C != 0`, `F = (C/A) G` | for every `u0`, `F(u0) = 0` if and only if `G(u0) = 0` | substitute `F` and divide by the nonzero `C/A` | s.3: same zero set when `nl = 0` | substitution |
| H77-25 | `nl != 0`, `u != 0` | `nl u != 0` | a product of two nonzero reals is nonzero | s.3: for `nl != 0` the quadratics differ at `u != 0` | field/order |
| H77-26 | `nl = 0`, `X = n^2 - l^2`, `P+ = X N1 + Yl N2`, `P- = X N1 - Yl N2`, `Yl = 2 n l` | `P+ = P- = X N1` | substitute `nl = 0`, hence `Yl = 0`, into the defining equations | s.3: at `nl = 0` the signed poles merge | substitution |
| H77-27 | `nl = 0`, `X N1 = 0`, and H77-26 | `P+ = 0` and `P- = 0` | substitute `X N1 = 0` into H77-26 | s.3: at exact `nl = 0` the poles vanish whenever `X N1 = 0` | substitution |

### Case (c): `T` at an apsidal launch (child s.4)

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
| --- | --- | --- | --- | --- | --- |
| H77-28 | `N = (N1,N2,N3)`, `z = (z1,z2,z3)`, `w = N1 z1 + N2 z2 + N3 z3`, `T = (N2 z3 - N3 z2)^2 + (N3 z1 - N1 z3)^2 + (N1 z2 - N2 z1)^2` | `T + w^2 = (N1^2+N2^2+N3^2)(z1^2+z2^2+z3^2)` | expand the three cross-product squares and `w^2`; the six mixed terms cancel | s.4: the Lagrange identity `|N x z|^2 + (N.z)^2 = |N|^2 |z|^2` | polynomial expansion |
| H77-29 | `N1^2+N2^2+N3^2 = 1`, `w = 0`, and H77-28 | `T = z1^2 + z2^2 + z3^2` | substitute `|N|^2 = 1`, `w = 0` into the Lagrange identity | s.4: an apsidal launch has `T = |z|^2` | substitution |

### Case (c): the apsidal binding (child s.4)

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
| --- | --- | --- | --- | --- | --- |
| H77-30 | `K D = rho T (K - T/2)`, `0 < T <= K`, `rho > 0`, `K > 0` | `K D >= rho K T / 2` | `T/2 <= K/2`, so `K - T/2 >= K/2`; multiply by `rho T > 0` | s.4: positive binding for `0 < T <= K` | `apsidal_binding_is_positive_when_transverse_speed_is_small` |
| H77-31 | `rho > 0`, `T > 0`, `K > 0`, `rho T (K - T/2) = 0` | `T = 2 K` | a product of positive factors is zero only if `K - T/2 = 0` | s.4: zero binding only at the parabolic speed | `apsidal_binding_vanishes_only_at_zero_or_parabolic_speed` |
| H77-32 | `0 < T <= K` | `K - T/2 >= K/2 > 0` | `T/2 <= K/2` and `K > 0` | s.4: positivity used in H77-30 | order |
| H77-33 | `abs(T - 2K) <= eps`, `0 < eps <= K` | `T >= K` | `T >= 2K - eps >= K` | s.4: the series case has `T >= K`, so `mu <= T` is automatic | order |
| H77-34 | `T >= K`, `0 < mu <= K` | `T >= mu` | chain `T >= K >= mu` | s.4: the series case verifies `mu <= T` | order |
| H77-35 | `T >= 2 K + eps`, `eps > 0`, `K D = rho T (K - T/2)`, `rho > 0`, `T > 0` | `K D <= -rho T eps/2 < 0` | `K - T/2 <= -eps/2`; multiply by `rho T > 0` | s.4: fixed negative sign and size for `T >= 2K + eps` | order |
| H77-36 | `K <= T <= 2 K - eps`, `eps > 0`, `K D = rho T (K - T/2)`, `rho > 0`, `T > 0` | `K D >= rho T eps/2 > 0` | `K - T/2 >= eps/2`; multiply by `rho T > 0` | s.4: fixed positive sign and size on `[K, 2K-eps]` | order |
| H77-37 | `0 < T <= K`, `K D = rho T (K - T/2)`, `rho > 0`, `K > 0` | `K D > 0` | H77-32 gives `K - T/2 > 0`; multiply by `rho T > 0` | s.4: the small-`T` binding never vanishes | order |

## What the rows give and do not give

- They give the finite algebra skeleton of the child: the circle identity that separates the two
  degenerations (H77-01 to H77-03), the exact rational lower bound and height composition of Lemma
  1 (H77-04 to H77-06), the pole-pair sum/difference, max identity and exact `U_b` set (H77-07 to
  H77-20), the `nl u` difference of the two quadratics and its proportional limit (H77-21 to
  H77-27), and the apsidal `T` identity with its sign regimes (H77-28 to H77-37).
- They do **not** prove H77. Every dynamical and join input is dropped: the order-six and
  order-seven pole coefficients read from note 187, the quadratic forms and `AD+JC = -nl/2`, the
  axis identification, the binding formula, the barrier dichotomy, the descent reading, the
  orbit height bound, the `U_b` limit, A', the symmetry set, Prop C, `U_c`, and every orbit
  conclusion.
- No row establishes that a launch is apsidal, that the poles split at a real orbit, that a
  reciprocal stays bounded at a constant point, or that the power margin reaches the orbit.
- **No strict closure.** `strict_closed` is not asserted; the child's **reduced** verdict stands.

## DROPPED (ineligible, with the exact reason)

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D-JOIN1 | Join 1: the order-six highest-pole coefficients at `u = +i` and `u = -i` are `4[(n+il)^2 A + (n-il)^2 C]` and `4[(n-il)^2 A + (n+il)^2 C]` (note 187 s.4). Producing `P+ = (n^2-l^2)N1 + 2nl N2` and `P- = (n^2-l^2)N1 - 2nl N2` from these. | Taken as read from note 187, not re-derived; an unproved read-only join. H77-07 to H77-19 take the `P+-,` forms as explicit antecedents and check only their algebra. |
| D-JOIN2 | Join 2: `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du` and `AD+JC = -nl/2` (note 187 s.2). | Read-only join. H77-21 to H77-27 take the forms and the identity as antecedents. |
| D-JOIN3 | Join 3: `g_sigma = (1,-sigma i,0)/2`, so `A = (N1-iN2)/2`, `C = (N1+iN2)/2`, with `N1,N2` the components of `N` along the two binary axes; the launch phase that fixes those axes; and the identification `N1^2+N2^2 = 1-n^2` with the condition (2) lower bound. | Read-only join; the phase convention was not checked by the child. H77-13 takes `N1^2+N2^2 = 1-n^2` and `1-n^2 >= mu` as explicit hypotheses. |
| D-JOIN4 | Join 4: `D(t) = -rho B_phys/p^2 + O(p^4 xi^3)` from note 185 (2), and the apsidal binding `K D = rho T(K-T/2)` with its error. | Read-only join through note 185 and note 95. H77-30 to H77-37 take the exact identity `K D = rho T(K-T/2)` as an antecedent and check only order consequences. |
| D-JOIN5 | Join 5: note 186 s.5 and note 185 s.6, `t_launch > 5h_*` gives a bound on `R`, `t_launch < -h_*` gives departure. | Read-only join resting on the open barrier H4 of note 184. Ineligible. |
| D-JOIN6 | Join 6: the descent argument of notes 125, 126, 129 s.6 used only through "adjoined quantities are bounded at the constant point of an arc", the child's reading of "subpower growth". | Read-only join and external analysis; the reading is not checked. Ineligible. |
| D-HEIGHT | Lemma 1's orbit height bound: inner data are bounded by the floor and `E <= -1/4`, so `nl^2`, `(n^2-l^2)^2`, `T` have rational height at most `S^c`; `T = |Y x V|^2/S^2`. | Uses the dynamical floor and energy bound for a real orbit and the rational representation of the launch; not a self-contained scalar implication. Only the abstract rational arithmetic is kept (H77-04 to H77-06). |
| D-LIMIT | The `U_b` statement that along sequences `|N2| -> 0` and `|n^2-l^2| -> 0`, and that the exact set is `n^2 = l^2, N2 = 0`, codimension two. | A limit/topological and codimension statement, not finite algebra. The finite exact-set implications are H77-14 to H77-19; the limit reading is dropped. |
| D-INDEP | Proposition A / A': for `phi_G = R^(2a-2)/G^a`, `phi_F = R^(2a-2)/F^a` with `F = (C/A)G + (nl/A)u`, the Taylor-derivative matrix at `u = 0` has a nonzero minor of order `|nl|^m` for explicit `m`, and the signs satisfy `c_- = -c_+ (1+O(nl))`. | Needs a Taylor/asymptotic expansion in the arc parameter, the explicit scalars of note 130 s.2, a rank-drop analysis and a mixed-order argument; a series/join statement, not an elementary implication. It is also not proved in the child. |
| D-SERIES | The pole comparison of note 187 s.3-4 for `nl != 0`: zeros apart by order `|nl|`, the derivative-matrix rank drop, the second-order resonance candidate, and the order-seven row. | Series expansion around merging poles, read-only joins, and the order-seven row was not computed. Ineligible and open. |
| D-ORDER7 | The order-seven row on `U_b`, needed after the order-six coefficient dies. | Not computed by the child; absent, so not eligible. |
| D-SYMMETRY | The set `Sigma = {Y.V=0, nl=0, inner phase symmetric (N2=0 or N1=0)}` whose reflection in the plane `(N,k)` composed with time reversal fixes the outer data, cancels the odd parts and forces the plus/minus ties. | A dynamical symmetry and time-reversal argument about real orbits; external analysis, not finite algebra. |
| D-BARRIER | Proposition C: `t_launch >= c T`, `cT/5 >= exp(-a/p^3)` because `p^(-3) = (ST/K)^(3/2)` grows faster than `ln(1/T) <= ln S`, then the barrier gives `R <= C/(p^2 d) = O(S)`. | Uses the exponential barrier, logarithms, ineffective thresholds, and H6/H4, which are open. Analytic and dynamical, ineligible. |
| D-FREEFALL | `U_c = {Y.V=0, S T <= C0 (ln S)^(2/3)}`: near-radial free fall, pericentre `ST/(2K)`, return time about `S^(3/2)`, the tidal barrier unavailable, and the exact `T = 0` radial launch. | Real-orbit dynamics: a Kepler free-fall estimate and a regime with no perturbative hierarchy. Not elementary; exact `T = 0` is outside H77-30 to H77-37, which assume `T > 0`. |
| D-SIGN | Applying note 186 s.5 directly on `[K,2K-eps]` and `T >= 2K+eps` because the sign and size are independent of `S`. | The sign algebra is H77-35 and H77-36; the step of invoking 186 s.5 is a dynamical conclusion through the read-only H7 machinery. Ineligible as a proof step. |
| D-DYNAMICS | Every orbit conclusion of H77: that exact outer apsides are handled, that the signed branches reflect into one chart, that the power margin reaches the orbit, and the H7 alternatives (bounded motion, positive-speed departure, no unbounded returns). | These are exactly H77's open dynamical claim. No eligible row proves any of them; the rows only prepare the finite algebra the claim would consume. |
| D-ROUTE | Any route through `A06` (FTC/integrals), `A15` (symbolic trigonometry), or wave-integral composition. | None is used by any eligible row. The circle parametrization by `th` and all angles are dropped; H77-01 to H77-03 use only `X, Yl, R2`. |
| D-SOURCE | Reliance on notes 187, 185, 184, 183, 181, 130, 129, 128, 95; source joins quoted by the child. | Cited sources and re-read notes were not re-derived here; nothing rests on them. The rows take their algebraic forms as explicit hypotheses. |
| D-FLOAT | Numerical evidence, float runs, or asymptotic constants. | The child uses no numerical run; no eligible row uses a float. A float run would be a guess, not a proof. |
| D-CLOSURE | Any self-declared strict closure of H77, H774, H7 or D. | Forbidden by the task and the repository rules; the child is **reduced**, and these rows do not close it. |
