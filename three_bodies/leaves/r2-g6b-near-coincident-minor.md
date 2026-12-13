# R2 G6b: the minor of two near-coincident quadratics

Leaf `r2-g6b-near-coincident-minor` (serves G6b-apsidal / A' for nl -> 0, kind computation).
Program: [r2-g6b-near-coincident-minor.chem.py](r2-g6b-near-coincident-minor.chem.py)
(8 theorems, one named `sorry`; it checks polynomial identities only).

**Status: proved-conditional.** Everything below is shown by hand or by a checked
identity, except one sympy computation (sec 5) that is needed only to remove the
hypothesis A^2+J^2 != 0. The result is `m = 3`, and a sharper fact that is the
useful one: the loss is one power of 1/nl, not three (sec 4).

## Joins made by reading, and sources

1. Note 187 sec 2: G = A(1-u^2)+2Ju, F = C(1-u^2)-2Du, AD+JC = -nl/2, A and C nonzero,
   discriminants 4(A^2+J^2) and 4(C^2+D^2) nonzero. **Read** (187 sec 2 to 4), taken as given.
2. The task fixes the function list. I take R = 1+u^2, phi_G^(a) = R^(2a-2)/G^a,
   phi_F^(a) = R^(2a-2)/F^a for a = 1,2,3, plus 1/R^3, plus constants. Note 187 sec 3
   uses slightly different rows (R^2/G^3, d(R/G)/du); I did **not** show that the span of
   the 187 rows lies in this list. This is a join by reading. Nothing else rests on it.
3. Sympy computations (outside chemlean): the 7x7 minors in sec 5. Marked as a sorry.
4. Analytic steps (a polynomial in eps, compactness) are by hand in sec 3 and sec 6.
5. h77 sec 3 (reduction A'), and the chemlean theorems
   `quadratics_differ_by_a_multiple_of_u_times_nl` and
   `quadratics_coincide_up_to_scale_when_nl_vanishes`: **read** (h77 in full; the theorems
   are restated and re-checked in this leaf's program).
6. Note 130, 129, 181: **not read** here. The relation c_- = -c_+(1+O(nl)) of A' is
   not touched.

## 0. The statement, made precise

"The first nonvanishing maximal minor" depends on the choice of rows. I use all of them.

Fix A, C, J complex, A and C nonzero, and put nl = -2(AD+JC), so
D = -(nl/2 + JC)/A. Then G depends on (A,J) only, and by the first theorem of the
program (A F = C G + nl u)

    F = kappa (G + eps u),    kappa = C/A,    eps = nl/C.

Put t = J/A and take the K x 7 matrix M(nl) whose columns are the Taylor
coefficients of order 1..K at u = 0 of

    phi_G^(1), phi_G^(2), phi_G^(3), phi_F^(1), phi_F^(2), phi_F^(3), 1/R^3.

Orders start at 1, so constants are killed. Generic rank is 7 (sec 1).

**Theorem.** Assume A, C nonzero, A^2+J^2 != 0, and K >= 20.

1. (Rank) If nl != 0 and C^2+D^2 != 0, then rank M(nl) = 7.
2. (Order) Every 7x7 minor of M(nl) is a polynomial in nl divisible by nl^3, and its
   coefficient of nl^3 is

       c_S = -6 D_S(t) / (A C)^9,

   where D_S(t) is the 7x7 minor on rows S of the matrix M0(1,t) of sec 2, a polynomial in t.
   For every t with t^2 != -1 some D_S(t) != 0. So **m = 3** exactly.
3. (Size) On the set |A|,|C| >= mu0, |A|,|C|,|J| <= M, |A^2+J^2| >= mu1, there is
   c0 = c0(mu0,M,mu1) > 0 with max_S |c_S| >= c0.
4. (Conditioning) the three-column loss is a single factor 1/|nl|; see sec 4.

The orbit hypotheses do give |A|,|J| <= 1/2 on the real family (A = N.g+, |g+|^2 = 1/2;
I did not recheck the exact bound), and A^2+J^2 != 0 is the tilt condition of 187 sec 2.
Whether it is bounded below uniformly is a hypothesis of the lemma, not shown from the orbit.
Sec 5 says it can be dropped.

## 1. Rank for nl != 0 (hand proof)

Take nl != 0 and C^2+D^2 != 0. The functions are rational with these facts:

* G has two simple zeros z1, z2 with z1 z2 = -1. (Program: z^2 G(-1/z) = -G(z), and the
  zeros are simple since the discriminant 4(A^2+J^2) != 0.)
* F likewise has two simple zeros, none at +-i (C^2+D^2 != 0).
* G and F share no zero: at a common zero A F - C G = nl u gives u = 0, but G(0) = A != 0.
* G(+-i) = 2(A +- iJ) != 0 since A^2+J^2 != 0. So no zero of G or F is +-i, and
  R != 0 at every zero.

At a zero z of G, phi_G^(a) has a pole of order exactly a (R(z) != 0, G'(z) != 0), and no
other column has a pole there (the zeros of F are elsewhere; 1/R^3 has poles at +-i).
Suppose a combination of the seven columns' functions is constant. Look at the pole of
order 3 at z1: only phi_G^(3) has one, so its scalar is 0. Then order 2 gives phi_G^(2) = 0,
then order 1 gives phi_G^(1) = 0. The same for F. The remainder is gamma/R^3 = constant,
so gamma = 0 (pole at i). Hence the seven functions are independent modulo constants.

**From functions to Taylor rows.** A kernel vector of M(nl) would make the combination
H = sum v_i phi_i satisfy H - H(0) = O(u^(K+1)). Over the common denominator G^3 F^3 R^3
of degree 18, the numerator of H - H(0) has degree at most 20. So K >= 20 makes it
identically zero, so H is constant, so v = 0. (K = 20 is a safe bound, not sharp.)

## 2. The reduction to a first-order matrix

Put E = G + eps u and psi_a = kappa^a phi_F^(a) - phi_G^(a) = R^(2a-2)(E^-a - G^-a). The
program checks E^a - G^a = eps u S_a with S_1 = 1, S_2 = E+G, S_3 = E^2+EG+G^2. So

    psi_a = -eps u R^(2a-2) S_a / (G^a E^a),

and as eps -> 0, S_a -> a G^(a-1), hence

    psi_a / eps  ->  -a u R^(2a-2) / G^(a+1)  =: -a g_a.

All Taylor coefficients at u = 0 of psi_a are polynomials in eps (G(0) = A != 0, and the
coefficient of u^k in (G+eps u)^-a is polynomial in eps of degree at most k). So
psi_a/eps = -a g_a + eps (...) with an exact finite polynomial remainder.

Columns: phi_F^(a) = kappa^-a (phi_G^(a) + psi_a). Subtracting kappa^-a times the column
phi_G^(a) leaves kappa^-a psi_a in the same place, so for rows S

    det M(nl)_S = kappa^-6 * eps^3 * det[ phi_G^(a) | psi_a/eps | 1/R^3 ]_S
                = kappa^-6 eps^3 ( (-6) det M0_S + O(eps) ),

with M0 = [ phi_G^(1..3) | g_1..g_3 | 1/R^3 ] and the factor -6 = (-1)(-2)(-3) from the
signs and weights. Since kappa^-6 eps^3 = A^6 nl^3 / C^9, and M0 scales with G:
phi_G^(a) ~ A^-a, g_a ~ A^-(a+1), det M0_S(A,J) = A^-15 D_S(J/A). The product is

    c_S = -6 A^6 C^-9 A^-15 D_S(t) = -6 D_S(t) / (A C)^9.

The exponent bookkeeping is the last theorem of the program. This is an exact formula for
the leading coefficient; the whole minor is a polynomial in nl.

Check by float-free exact arithmetic (sympy, outside chemlean): A = 1, J = 1/3, C = 2,
rows {0,1,2,3,4,5,7} of K = 10: the minor is nl^3 times a polynomial in nl of degree 16,
and its nl^3 coefficient is 34820211485/5668704, equal to -6 D_S(1/3)/2^9. Singular values
of M(nl) at nl = 1e-1..1e-4: four stay near 2472, 43, 20, 1.39, and three scale like
nl (5.5e-4, 1.4e-4, 1.6e-5 at nl = 1e-4).

## 3. M0 has full rank when t^2 != -1 (hand proof)

Same pole argument, one more pair of functions. At z1 the seven functions

    f_a = R^(2a-2)/G^a,  g_a = u R^(2a-2)/G^(a+1),  1/R^3

have pole orders a and a+1. Take a combination, with scalars alpha_a, beta_a, gamma.
At z1 the order 4 pole is only g_3 (z1 != 0 since z1 z2 = -1), so beta_3 = 0.
Order 3 comes from f_3 and g_2. Their leading coefficients at a zero z are

    R(z)^4 / G'(z)^3   and   z R(z)^2 / G'(z)^3,

whose ratio is rho(z) = z / R(z)^2. The leading equations at z1 and z2 are

    alpha_3 + beta_2 rho(z1) = 0,    alpha_3 + beta_2 rho(z2) = 0.

The program shows z1^3 (z1 R(z2)^2 - z2 R(z1)^2) = R(z1)^3 when z1 z2 = -1, which is
nonzero, so rho(z1) != rho(z2) and alpha_3 = beta_2 = 0. Order 2 is the same pair
f_2, g_1 with the same ratio rho: alpha_2 = beta_1 = 0. Order 1 leaves f_1: alpha_1 = 0.
Then gamma = 0. So the seven functions are independent mod constants, and as in sec 1,
with the common denominator G^4 R^3 of degree 14 and numerators of degree at most 16,
K >= 17 gives rank M0 = 7. Hence for t^2 != -1 some D_S(t) != 0.

(The step "leading coefficient of f_3 at z" uses that the lower terms of the Laurent
expansion do not affect the pole of order 3; the same for order 2 after order 3 is removed.)

## 4. What the minor means for a bounded reciprocal

Write M(nl) = M~(eps) B(eps), where M~ = [ phi_G^(a) | psi_a/eps | 1/R^3 ] and B maps
the old columns to the new ones: phi_G^(a) -> phi_G^(a), phi_F^(a) -> kappa^-a phi_G^(a)
+ kappa^-a eps (psi_a/eps), 1/R^3 -> itself. M~(eps) is a polynomial in eps, M~(0) = M0 (up
to the constant -a in the three columns), and M0 has rank 7. So for |eps| <= eps0 the
matrix M~ has a left inverse of norm bounded in terms of (mu0, M, mu1). Then for

    M c = y,   c = B^-1 M~^+ y,

the entries of B^-1 are kappa^a (identity part) and kappa^a / eps. Consequently

    |c_F^(a)| <= Const |y| / |nl|,    |c_G^(a) + kappa^-a c_F^(a)| <= Const |y|.

(To be exact, the second quantity is the coefficient of the old column phi_G^(a) in the new
basis; both are bounded by |y| times the norm of M~^+.) So the singular values of M are four
of order 1 and three of order |nl|; the determinant order 3 is the sum of three single
powers. The loss relative to "bounded" is **one** power of 1/|nl| on the difference
coordinates, and none on the sums c_G + kappa^-a c_F.

With Lemma 1 of h77 (nl is 0 or at least S^-c on rational launches) this is a loss of
S^c per solve, which is polynomial. The lemma does not say that this loss is harmless
for the descent, which wants the adjoined quantities bounded. That stays open and is
not touched here. What the lemma does show is that, if a loss is allowed, only the
difference coordinates carry it, and that the sums have no loss at all. This matches the
cancellation c_- = -c_+ (1+O(nl)) in h77 A': the part that is not free is c_-+c_+.

## 5. Dropping A^2+J^2 != 0 (computed, a named sorry)

For K = 10 I computed, with sympy, the matrix M0(1,t) (entries are polynomials in t,
since G(0) = 1) and all C(10,7) = 120 maximal minors D_S(t). The greatest common divisor
of the 120 polynomials is the constant 4. So there is no t in C, including t = +-i, at
which all D_S vanish: M0 has rank 7 for every complex t, A != 0. Example: rows
{0,1,2,3,4,5,6} give 128 t^3 (9600 t^10 - 12448 t^8 - 46632 t^6 + 12252 t^4 + 65403 t^2
+ 28575); rows {0,..,5,7} give -4 (2285568 t^14 - ... - 27405).

This is a computation, not a hand proof, and is listed in the program as a sorry.
It is used only to remove the hypothesis A^2+J^2 != 0 from part 2 of the theorem. The
rank of M(nl) itself at nl != 0 with t^2 = -1 would need the pole argument redone with
a double zero of G; the leading-order statement does not need it.

## 6. The bound (3) of the theorem

On the compact set {|t| <= M/mu0, |1+t^2| >= mu1/mu0^2} the polynomial vector
(D_S(t))_S is continuous and by sec 3 never zero. So max_S |D_S(t)| has a positive minimum
c1. With K = 17 rows (any K >= 17 works). Then max_S |c_S| >= 6 c1 / |AC|^9 >=
6 c1 / M^18, using |A|,|C| <= M. No explicit c1 is given. With the computation of
sec 5, the set can be taken to be all of {|t| <= M/mu0}.

Dependence on mu0: only through |t| <= M/mu0. Smaller |A| makes the zero of G near
u = 0 closer (z ~ -A/(2J)), so the radius of the Taylor expansion shrinks. That is why
the lower bounds need |A|,|C| >= mu0, and it is independent of nl.

## 7. What is and is not settled

* Settled (by hand and identities): rank 7 for nl != 0 (under C^2+D^2 != 0), m = 3,
  the exact leading coefficient -6 D_S(t)/(AC)^9, nonvanishing of some D_S for t^2 != -1,
  the one-power-of-1/nl conditioning.
* Computed only: nonvanishing for t^2 = -1 (sec 5).
* Not shown: that the 187 rows lie in this function list (join 2); the relation between
  the scalars of the plus and minus branches (the second half of A'); that a
  polynomial loss of 1/nl is acceptable to the descent; the explicit constant c1;
  the 1/R^3 column against the real orbit's use of both R and its derivatives.
* K = 20 was proven sufficient, K = 10 suffices for the sympy rank check.
