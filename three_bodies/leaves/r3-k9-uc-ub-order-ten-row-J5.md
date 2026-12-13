# r3: the order-ten single-tide row on U_b (J5), third pass

Program: [r3-k9-uc-ub-order-ten-row-J5.chem.py](r3-k9-uc-ub-order-ten-row-J5.chem.py)
(32 theorems, 7 asserts, 4 named `sorry`). Serves k9-uc, kind computation.

**Status: reduced.** The row is now derived from the series by hand (it was a sorry in the
second pass). Its scalar is fixed and nonzero, its pole pair is `Q10 = -4 n^4 N1` on U_b, and
its R^-9 coefficient is `105 c M_(p+4) n^4 N1`. This pass also found three things the earlier
passes got wrong:

1. **The order-ten row is not alone at the top power of p.** Its order N(j)+4 equals
   N(j+1)+1. There, the terms with j+1 net divisions give an equation one power of p higher.
   That equation is the order-seven equation for j+1. The Q10 equation (power p^j) exists
   only after the scalars of the order-seven rows are shown to vanish mod p one by one.
2. **A missed order-seven row, O7.** Rule V1 ("L < p dies at a = 0") needs every remaining
   tide to be even in the eccentricity. The mean octupole Z3 is odd (computed in section 5).
   So two tides of multipole (p-1)/2 each, with an eccentricity jet of degree one and one Z3
   bracket, give a row at Delta 7, with pole 5 at u = ±i. That is one more than R7c's pole 4.
3. **Two Delta-10 rows of the second pass are dead.** (2,1,0,0,0,1,0,0,0) is dead because the
   inner part of a mean-quadrupole bracket carries a factor p at k = 0. (1,1,0,0,0,1,0,0,2) is
   dead because Z3 vanishes on e = 0. One bound is sharper: (3,0,0,0,0,0,1,1,0) has exact shape
   R^-5, not the count 7.

With these changes every other a = 0 row at Delta 10 has pole at most 8, octupole rows
included. Two of these bounds are shown at two points only. What stays open is listed in
section 9.

## Joins made by reading (no program checks them)

* **J1.** Note 129 sec 2 to 5 and 7 (**read in full**): the budget (2); the Neumann series
  `chi = delta^-1[(1-M)H1 + {Z0, chi}]`; that each f B bracket acts by -B0 and each exceptional
  division is by σip; the ideal rule of sec 3; the weight-saturation shapes of sec 4 and sec 7.
* **J2.** Note 187 sec 2 and 4 (**read**, through the parent leaf and in the second pass): the
  chart `Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`, `Y3 = n(1-u^2)+2lu`, `aT = u + u^3/3`, weights
  `A = (N1 - iN2)/2`, `C = (N1 + iN2)/2`. Nobody has checked the phase convention.
* **J3.** The tide of multipole L is `-c M_L |q|^L P_L(Y.q/(|q|R)) / R^(L+1)`, up to a factor
  common to all L. I checked this only against `D = 3c M_(p+2)/4` of note 129 (theorem
  `the_tide_normalisation_gives_d_of_note_129`). I did not re-derive it from note 74.
* **J4 (by hand, section 5).** The inner Poisson structure at the reference circle. The inner
  slow variables are Λ, λ, the eccentricity vector e and the plane normal n. At e = 0 the only
  pairs with a nonzero bracket are (Λ, λ), (e, e), (n, n) and (n, λ). This is standard
  Delaunay/Poincaré structure. I did not take it from a read source.
* **J5.** A remaining tide of multipole l costs 2l + 2 in (2), as the quadrupole costs 6
  there. This is my reading of the order count of 129 sec 2. 129 needs only l = 2.
* **J6 (by hand, section 7).** A row with one Z0 bracket X inserted among the f B brackets
  has the time function given by Duhamel's formula. That is the first-order variation of the
  flow of B + εZ, as in the second pass (its J4).

Sources. Read: note 129; the leaves `r2-g6b-ub-seventh-pole-nonvanishing` (sec 4 and J5),
`r2-g6b-order-seven-row` (sec 1, 2, 5.1, 6), and the second pass of this leaf. Quoted only,
nothing rests on them: notes 74, 126, 127, 128, 130. Fermat's little theorem, the generating
function of Legendre polynomials, Frobenius in characteristic p, the first-order Kepler
expansion and Duhamel's formula are textbook. Each is proved or used by hand here. No float
run anywhere. The Laurent computation of section 8 is exact.

## 1. Lucas for P_(p+4) (unchanged, full proof)

For a prime p >= 5 and 0 <= m < p, `P_(p+m)(X) = X^p P_m(X) mod p`. Write
`W = 1 - 2Xt + t^2`. Then `sum P_n t^n = W^((p-1)/2) W^(-p/2)`, and `W^p = 1 - 2X^p t^p + t^(2p)
mod p`. So `W^(-p/2) = sum_k P_k(X^p) t^(pk) mod p`, since `(1+pz)^(-1/2) = 1 mod p` (binomial
series coefficients are p-integral). The first factor has degree p-1 in t, so it equals
`sum_(n<p) P_n t^n`. The coefficient of `t^(p+m)` gets only k = 1, and that is `X^p P_m(X)`.
QED. The program checks m = 4 for 11 <= p <= 23 as a test.

## 2. Frobenius and the circle mean (unchanged)

On the inner circle at zero eccentricity and tilt, `Y.q = G+ z + G- z^-1`, `z = e^(iλ)`,
`G+ G- = (R^2 - Y3^2)/4`. In characteristic p, `X^p = (G+/R)^p z^p + (G-/R)^p z^-p`. So the z^p
part of `X^p P_4(X)` is `(G+/R)^p` times the mean of P_4 over the circle (P_4 has frequencies
<= 4 < 2p). With `c = Y3/R` and `g = (1-c^2)/4`, the means of X^2 and X^4 are 2g and 6g^2, and

    mean P_4 = (35*6g^2 - 30*2g + 3)/8 = (9 - 90c^2 + 105c^4)/64 = P_4(0) P_4(c).

Program: `mean_of_p4_over_the_circle`, `mean_of_p4_is_p4_of_zero_times_p4_of_c`, and the whole
step in `F_p[g1, g2, z^±1]` for p = 11, 13, 17.

## 3. The row in the series, and the level it lives at

**3.1 Derivation (this was J5 of the parent leaf).** Expand the Neumann series of J1:

    chi = sum_(m>=1) (delta^-1 ad_Z0)^(m-1) delta^-1 (1-M) H1,   f J ⊃ -{Z0, chi}.

Take the term whose initial component is the σp part of the (p+4)-tide at e = 0 and zero tilt
(r = 1, k = 0, a = 0). Put f B in every Z0 slot. Then ad_(fB) = -f B0 acts only on outer
variables. It commutes with delta, and on frequency σp, delta^-1 is division by σip (the inner
mean motion is 1 on the reference circle). With m = J0 = j brackets:

    p^j J ⊃ -f^(j-1) (-1/(σ i))^j B0^j H1_σ.

This is the same prefactor as for (4) of note 129, which also suppresses the common factor
-f^(j-1). By J3, Lucas and section 2, mod p:

    H1_σ = -c M_(p+4) G_σ^p R^(-2p) F,   F = (9R^4 - 90Y3^2R^2 + 105Y3^4)/(64 R^9).

Next, `B0^j(G_σ^p R^-2p F) = G_σ^p R^-2p B0^j F mod p`, because `B0(G R^-2)^p = p(...)`. In time
form the same fact reads `(G R^-2)(T)^p = (G R^-2)(0)^p mod (p, T^p)`. That is Frobenius on
power series (`a_pth_power_is_constant_in_time_below_degree_p`). Evaluating at Y = e, V = z,
R = 1 gives

    Σ_σ (-1/(σ i))^j (e.g_σ)^p [B0^j F10](e, z),   F10 = -c M_(p+4) F,

which is exactly the shape of (4). The same steps with P_2 give `-c M_(p+2) R^-3 (1/4 -
3Y3^2/(4R^2)) = C/R^3 + D Y3^2/R^5` with `D = 3cM_(p+2)/4`. That matches 129 and fixes the
sign convention (`the_tide_normalisation_gives_d_of_note_129`). Nothing else has this initial
component at this order. Another f B bracket costs 3, a quadrupole bracket costs 3 more than
an f B bracket, and k >= 1 needs a bracket that differentiates the jet. Cost:
`2(p+4) + 2 + 3j = N(j) + 4` (program). So the row is derived from J1 and J3 by hand, as (4)
is in note 129. Nobody has run the series by machine, and neither do I.

**3.2 The level (new).** `N(j) + 4 = N(j+1) + 1`. At this order the most divided terms have
j+1 net divisions, and they are the Delta 7 rows relative to j+1 (no term has j+2: Delta 4 is
empty). So at t-degree l(N(j)+4) the first equation is the one for `p^(j+1) J`. That is the
order-seven equation for j+1. The single tide has only j divisions, so it is 0 there. It
enters the next equation, for `p^j J`. That equation is p-integral only if every p^-(j+1)
term is 0 mod p. With the order-seven rows `c_i Φ_i`, this needs `c_i = 0 mod p` **one by
one**. A mere relation `Σ c_i Φ_i = 0 mod p` would leave `(Σ c_i Φ_i)/p` in the p^j equation,
and that brings in the next p-adic digits of the functions (of Lucas, of B0 on G^p) with no
controlled shape. When each `c_i = p c_i'`, the p^j equation gets `c_i' Φ_i'`, where Φ_i' is
Φ_i with one more d/dT (the j-index is shifted by one). This is how the rows with x = 1
"exceptional" enter at Delta 10. The Delta 7 rows are R7c (pole 4) and O7 (pole 5,
section 7). The sorry `the_level_j_plus_one_vanishes_first` names this step. The second pass
treated all Delta 10 rows as if they lay at one level. That is not right.

## 4. The scalar, the excluded primes, the pole pair (unchanged)

`M_(p+4) = α(-γ)^(p+4) + γα^(p+4) = αγ(α^2-γ^2)(α^2+γ^2) mod p`, by Fermat. With `α = a/m`,
`γ = g/m`, `a + g = m` it is `a g (a-g)(a^2+g^2)/m^5`. It is a nonzero element of F_p exactly
when p does not divide `m a g (a-g)(a^2+g^2)`. Since α != γ, this excludes finitely many
primes. Primes dividing `a^2+g^2` are 2 or 1 mod 4. Further exclusions: p | numerator or
denominator of c, and p <= 7 (the 1/64 and the 105). Examples in the program: α = 1/3 excludes
p = 5 (M_9 = 0 mod 5); α = 2/5 excludes p = 13 (M_17 = 0 mod 13). All other primes
11 <= p < 200 give a nonzero value equal to the formula.

At u = +i, R = 0 and `Y3(u) = 2w`, `Y3(-u) = 2w̄`, `w = n + il`. The R^-9 coefficient of
`A F10(u) + C F10(-u)` is `-c M_(p+4) (105/4) Q10+`, where `Q10± = N1 Re w^4 ± N2 Im w^4`
(`pole_pair_real_form`). On U_b (`n^2 = l^2`, `N2 = 0`), `Re w^4 = -4n^4`, so

    Q10+ = Q10- = -4 n^4 N1,   R^-9 coefficient = 105 c M_(p+4) n^4 N1 != 0,

since `n^2 >= mu > 0` and `N1^2 >= n^2` on U_b. The pole has order 9 at u = +i and at u = -i.
So the statement of the task is right as a statement about this row. The unit is
`-(105/4) c M_(p+4)`, valid off the excluded primes.

## 5. Two facts about brackets with mean tides at the reference circle

**5.1 The inner part of a mean-quadrupole bracket dies mod p (k <= 1, a = 0).** Take
`{Z2, F}`, F a row function at frequency σp, at e = 0, zero tilt, a = 1. By J4 its inner part
is a sum of four kinds of terms.

* (Λ, λ) and (n, λ): they contain `∂_λ F = σip F`. That is one more factor p than the count
  allows, and every row is at its exact budget. So they are dead. (`∂_λ Z2 = 0`, since Z2 is a
  mean.)
* (e, e): they contain `∂_e Z2`, which is 0 at e = 0 because Z2 is even in e (129 sec 3).
* (n, n), the tilt part: it needs the tilt jet of F (k = 1). Mod p,
  `F(n) = G_σ(n)^p H(Y, Y.n)` by rotation equivariance and section 3. The derivative of
  `G_σ(n)^p` is p times something, and a phase `e^(iσpφ(n))` gives the same. So only
  `∂_n H ∥ Y_⊥` survives, and `∂_n Z2 ∥ Y_⊥` as well. The bracket on the sphere of normals is
  `L.(∇f × ∇g)/|L|^2 = 0` (`the_tilt_bracket_of_two_functions_of_y_dot_n_vanishes`). At L = p,
  H does not depend on n at all (saturation), and the tilt part is 0 even after any number
  of B0.

Consequences. A b = 1 row at a = 0 lives only through the outer part of its Z2 bracket
(d = 1). So (2,1,0,0,0,1,0,0,0) (d = 0, k = 0) is **dead**. Its "tilt part", left open in the
second pass, belongs to k = 1, and that is dead at L = p. The second pass's rule V6 ("k >= 1
dies") killed the tilt rows for a wrong reason (it spoke of eccentricity only). At Delta 10
its conclusion is right, by this lemma. One caveat: after one B0, H depends on V.n too, and
`n.(Y × V) != 0`. So a tilt row with L = p+2 and the tilt jet taken after a B0 is **not**
killed. Such a row exists at Delta 9, (1, Z2, L = p+2, k = 1), with a fixed scalar. It is a
lower row (sorry `arc_variations_of_lower_rows_add_no_pole_nine`).

**5.2 The mean octupole is odd in e.** On the Kepler ellipse to first order,
`q = (cos E - e, sin E)` and `dM = (1 - e cos E) dE`. With `Y = (A, B, Y3)` in the inner frame
(A along the periapsis):

    d/de at e = 0 of mean(|q|^3 R^3 P_3) = (15/16) A (5 Y3^2 - R^2).

Proof: both sides are polynomials of degree <= 3 in each of A, B, Y3. The program checks
equality on the grid {0,1,2,3}^3 by exact Fourier arithmetic. That determines the polynomial
(`the_mean_octupole_is_odd_in_the_eccentricity`). So `Z3 = -c M_3 (15/16) e A (5Y3^2 - R^2)
/R^7 + O(e^3)`. Z3 vanishes on e = 0 for every Y, Λ and plane, so a Z3 bracket at e = 0 acts
only through `∂_e Z3`, on an eccentricity jet of F. That kills (1,1,0,0,0,1,0,0,2), the
octupole row with k = 0 (the second pass listed it as "M_p/p = 0"; that sorry is no longer
needed). But Z3 breaks the ideal rule. With k_e = 1 the rows with L = p-1 and odd L-p come
back. Section 7 lists them.

## 6. The even rows at Delta 10 (relative to j, at level p^j)

The enumeration of the second pass, rules V1 to V6, nine rows (r, b, a, L-p, k, loss, x, d, e).
Pole order is at u = ±i, after the factor (e.g_σ)^p is removed.

| row | content | pole | how |
|---|---|---|---|
| (1,0,0,4,0,0,0,0,0) | single tide L = p+4 | **9** | exact, fixed scalar |
| (1,1,0,0,0,1,0,0,2) | L = p, loss 1, remaining tide Z3, k = 0 | dead | 5.2 |
| (1,1,0,2,0,0,0,1,0) | L = p+2, outer part of Z2 | <= 8 | Laurent, two points (sec 8) |
| (2,0,0,0,0,1,1,0,0) | R7c with one more f B | <= 6 | below |
| (2,1,0,0,0,1,0,0,0) | R7c, inner part of Z2 | dead | 5.1 |
| (3,0,0,0,0,0,1,1,0) | three tides, f B and outer bracket in H1 | **5** | exact shape, below |
| (3,0,0,2,0,0,0,0,0) | three tides L = p+2 | 7 | exact shape |
| (3,1,0,0,0,0,0,1,0) | three tides, outer part of Z2 | <= 6 | Laurent, two points |
| (5,0,0,0,0,0,0,0,0) | five tides L = p | 5 | exact shape |

**Shape rows.** Note 129 sec 4 gives the weight argument. The σp part of r tides with total
multipole L is `G_σ^p (G+G-)^m R^-(p+2m+L+r)` with `2m <= L-p`. After `G^p R^-2p` it has pole
`2(L-p)+r`, because `G+G- -> -Y3^2/4 != 0` at R = 0 on U_b.

**(3,0,0,0,0,0,1,1,0), sharper than the second pass.** The outer bracket must be inside H1
(there is no Z2), and by V4 it needs an f B inside H1. So x = 1 is an inner, non-exceptional
bracket, and the row is at level p^j. Count degrees in Y. Three tides give -(p+3). The inner
B0 gives -1 and one V. The outer bracket `{T_A, B0 T_B} = ±∇T_A.∇T_B` gives -1 and removes
the V. The result is static of degree -(p+5). Its numerator pairs Y only with in-plane inner
vectors (G factors, at most L = p of them) or with Y (giving R^2). Weight p then forces
`c G_σ^p R^-(2p+5)` (program, degree count). Stripped: R^-5, pole 5. The second pass counted 7.

**(2,0,0,0,0,1,1,0,0).** Two readings. (i) The extra f B follows an exceptional division.
Then this is R7c at level j+1 (3.2). Its next digit enters level p^j with the function
`d^2/dT^2 R^-2`, pole 6. (ii) The f B is inside H1. Then F/p mod p is
`c1 G^p (Y.V) R^-(2p+4) + c2 G^(p-1)(V.g_σ) R^-(2p+2)` (V enters only as V.q or Y.V). In time
form `G^(p-1) = G0^p/G` mod (p, T^p). So the stripped time function is
`c1 (Y.V)/R^4 + c2 G'/(G R^2)`, with `Y.V = R dR/dT = 2u` regular in the chart, so pole <= 4.
The level-p^j copy has one more d/dT, so pole <= 6.

## 7. The octupole rows (new)

By 5.2, a Z3 bracket at e = 0 must meet an eccentricity jet of degree k_e = 1. Parity then
wants L + 1 = p mod 2, so L ∈ {p-1, p+1, p+3}. Its cost by (2) is 2r + 3 + 2(L-p) + 3 loss +
d + 3x, plus the surcharge 2 (J5). Rules: r = 1, L = p-1 needs loss 1 (P_(p-1) = P_0 mod p, so
frequency <= 1). For r = 2, L = p-1 the split ((p-1)/2, (p-1)/2) has no Legendre drop, so
loss 0 stays. An outer bracket inside H1 needs an f B there (d <= x, V4), and d <= r-1. A
second remaining tide (Z2, outer) costs too much at Delta <= 10. The enumeration
(`octupole_rows`):

| Delta | rows (r, L-p, loss, x, d) |
|---|---|
| <= 6 | none (so note 129's orders are untouched) |
| 7 | **O7 = (2, -1, 0, 0, 0)** |
| 8 | (1, -1, 1, 0, 0): M_(p-1)-tide, cofactor of p |
| 9 | (1, +1, 0, 0, 0) with fixed scalar M_(p+1) = αγ; (3, -1, 0, 0, 0) |
| 10 | (2, -1, 0, 1, 0) and (2, -1, 1, 0, 0) |

**O7 by Duhamel (J6).** The initial component is saturated (L + k = p), so by 129 sec 7 it is
`ε_σ c G_σ^(p-1) R^-(2p)`, ε_σ the eccentricity component of weight σ. Stripped:
`h = ε_σ/G_σ`. The Z3 bracket replaces ε_σ by `W_σ = ∂Z3/∂ε_(-σ) {ε_(-σ), ε_σ}`, which is a
constant times `G_σ (5Y3^2 - R^2) R^-7` by 5.2. The j brackets are `Σ_(s+t=j-1) B0^s X B0^t h`.
Their generating function in T is

    (1/G_σ)(T) · ∫_0^T W_σ(s) ds.

Now `dT = R du`. At u = ±i, `W R` has pole 6, so the integral has pole 5. A residue would only
add a log, not a higher pole. `1/G_σ` is regular and nonzero there (`G+G- = -Y3^2/4`). So O7
has **pole 5**, with an unknown p-dependent scalar. Its leading coefficient is proportional
to `Y3(±i)^2` times that scalar. The two Delta 10 octupole rows: the next digit of O7 (loss 1)
is d/dT of this, pole 7. The row with an inner f B has `h = c1 (Y.V)/(G R^2) + c2 G'/G^2`
(pole <= 2) times the same integral, pole <= 7. Both are <= 8.

What O7 changes elsewhere. The order-seven leaf says that at Delta 7 only R7c (pole 4)
survives, and that on U_b it forces `c7/p = 0`. With O7 the top pole at Delta 7 is 5, from O7.
On U_b the order-six D row's arc variation of pole 5 vanishes (E' = 0, that leaf sec 5.1). So
O7's scalar is the first thing forced, then R7c's, provided their functions are independent.
I have not checked that. I have not changed that leaf; this is a note for it.

## 8. The b = 1, d = 1 rows: exact Laurent computation (unchanged, two points)

By J6, row (1,1,0,2,0,0,0,1,0) is the first-order variation of `g = R^-3(1/4 - 3Y3^2/(4R^2))`
under the flow of B + εZ2, through the outer part of the bracket. A naive count gives
`∇g` (pole 7) times the orbit variation (pole 3), which is 10. The program solves

    y'' + 2[y/R^3 - 3Y(Y.y)/R^5] = -∇g(Y)

as a Laurent series in x = u - i over Q(i, √7). It does this at a U_b point (`n = l = 3/5`,
`N = (4/5,0,3/5)`, `P = (-9/20, √7/4, 3/5)`) and at a generic point (`P = (-3/13,12/13,4/13)`).
At both points: the system is consistent through x^-5, y has pole exactly 3, homogeneous
solutions have pole <= 1, and `∇g.y` has **no terms at x^-12 .. x^-9** (Y.Y = R^2 cancels two
orders). The x^-8 coefficient at the U_b point is -729/160000. So the pole is <= 8. For R^-3
(row (3,1,0,0,0,0,0,1,0)) the terms x^-12 .. x^-7 vanish, so the pole is <= 6. This is shown
at two points only. The parameters enter only through `w = n + il` and the third component of
N × P (rotation about the third axis), so a symbolic run in those two numbers would settle
every point. I did not do it (sorry `the_variation_rows_cancel_at_every_point`).

## 9. What is shown and what is not

**Shown in chemlean:** Lucas for P_(p+4), p <= 23 (test of the hand proof); Frobenius and the
circle mean (identity, and p <= 17); the M_(p+4) reduction, its integer form and two
excluded-prime examples; the pole pair and its value on U_b; the row's order and both levels;
the tide normalisation against D; frozen p-th powers (p <= 11); the even enumeration (nine rows
at Delta 10, R7c alone at Delta 7); the octupole enumeration (O7 at Delta 7, two rows at
Delta 10); Z3 odd in e (identity by interpolation); the vanishing tilt bracket and its
failure after a B0; the degree count of (3,0,0,0,0,0,1,1,0); all pole bounds <= 8 except the
single tide; the Laurent computation at two points.

**By hand:** Lucas, Frobenius and the mean for all p; the derivation 3.1 (from J1, J3); the
level argument 3.2; lemma 5.1 (on J4); the shapes in sections 6 and 7; Duhamel (J6).

**Not shown** (named sorries; `uv run chemlean --sorries` lists exactly these four):

1. `the_level_j_plus_one_vanishes_first`. At t-degree l(N(j)+4), the p^(j+1) equation
   (order seven for j+1) must force the scalars of R7c and O7 to vanish mod p one by one.
2. `the_variation_rows_cancel_at_every_point`. The b = 1, d = 1 bounds 8 and 6 at every
   point, not just two.
3. `rows_with_a_positive_are_not_treated`. The a > 0 rows at Delta 10.
4. `arc_variations_of_lower_rows_add_no_pole_nine`. Gap G2 and the assembly in (t, T). The
   lower rows include two Delta-9 rows with fixed scalars: the Z2-tilt row (5.1) and the
   octupole row (1, Z3, L = p+1).

The second pass's sorry `m_p_over_p_vanishes_at_the_selected_primes` is gone: its only use
was a row that is dead by 5.2. Its sorry on the bracket rows is gone too: (2,1,0,0,0,1,0,0,0)
is dead by 5.1, and (3,0,0,0,0,0,1,1,0) is bounded exactly.

**Corrected statement.** At every selected prime off the excluded set of section 4, assume
the p^(j+1) equation at t-degree l(N(j)+4) forces the Delta-7 scalars to 0 one by one.
Then the p^j equation there contains the single tide row with fixed scalar -c M_(p+4). Its
R^-9 coefficient at u = ±i is `105 c M_(p+4) n^4 N1 != 0` on U_b. No other a = 0 row reaches
R^-9 (two bounds at two points). The task's claim "Q10 = -4 n^4 N1 replaces the dead
order-seven pole" is right about this row. It is wrong to call order seven dead: R7c and O7
live there, and they sit one level above Q10.

**For other leaves (not edited).** The parent leaf `r2-g6b-ub-seventh-pole-nonvanishing` uses
the old V2 (Delta 7 is not empty: R7c), and it lacks O7. Leaf `r2-g6b-order-seven-row` lacks
O7 (pole 5 > R7c's 4) and the Delta 9 rows of 5.1 and section 7.

I ran `uv run chemlean` and `--sorries` on this file only. I did not run the test suite, ruff,
or `--sorries` on `general_theorem.chem.py`. No other file was edited.
