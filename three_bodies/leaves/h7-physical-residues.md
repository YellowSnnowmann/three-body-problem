# H7 physical prime residues

Serves P-RES1 and P-RES2 of `h7-complex-no-arc.md`, only for the physical CNA.
**Result: the requested residues have non-strict hand proofs below.** In particular the
first perturbative `B_1` multiplier is exactly `1/2 mod p` after the extraction of note
130. No false step was found in that assertion. The normal-form denominator premise is
kept explicit rather than hidden in a coefficient calculation.

`strict_closed = false`. Everything here is a hand proof. There is no chemlean
certificate for the normal form, the all-prime congruences, or the residue table. Independent
review confirmed P-RES2 and the NF-conditional residue derivations as sound hand proofs; NF remains
open.

## Joins made by reading (no program checks these)

1. **NF (normal form and integrality).** Notes 74, 126 and 129 give the finite Lie
   normal form. Below the cutoff only divisions by frequencies `+-p` matter. If `H_1`
   is the unnormalized high part and `Z_0` the low mean part, the high generator obeys

       chi = delta^(-1)[(1-M)H_1 + {Z_0,chi}],

   and the contribution to `fJ` before undoing low steps is
   `Z_0+MH_1-{Z_0,chi}`. A bracket with `fB` costs three orders and acts by `-B_0` on
   the outer variables. An inner bracket with the quadratic mean cancels a frequency
   division. The factorial, chart and frequency bounds make every other operation
   `p`-integral. This file uses that premise, including its inverse steps, but does not
   rederive the Kepler-chart Jacobian estimates.
2. A multipole tide is

       U_l = -c M_l R^(-l-1) |q|^l P_l(e.q/|q|),
       M_l = alpha(-gamma)^l + gamma alpha^l,

   with `e=Y/R`. Its order is `2l+2`. The order and angular-frequency rules are those
   of notes 74 and 129. Differentiation by `B_0` precedes evaluation at `Y=e,V=z,R=1`.
3. The finite eccentric-anomaly chart of note 74 is used at the exact Taylor degree
   required by the order count. `E_sigma` is its signed linear eccentricity variation.
   No real arc, example, positivity, or bounded subfamily is used.
4. The optional two-tide sharpening in section 6 additionally uses the second-order Lie
   decomposition and the complex Poincare chart stated there. It is not needed for the
   nonzero `B_1` multiplier or for the fifth-order pole.

## Sources actually read

* Notes 124, 126, 129 and 130 in full; notes 74 and 127 in full for the chart,
  Legendre, frequency and bracket computations.
* `tests/test_b_circular_orders.py`, `three_bodies/b_circular_derivatives.chem.py`,
  `tests/test_b_prime_orders.py`, and `three_bodies/b_prime_harmonic.py`. These are
  finite enumerations or scalar checks, not all-prime proofs.
* `r2-g6b-cplus-minus-nonzero-A-a-B1.md` and its `.chem.py`, including its independent
  derivation of the `B_1` product.
* `r3-k5-tie-a-a-b1-leading-scalars.md` and the symbolic part of its `.chem.py`, for
  the optional two-tide identity in section 6.
* `r3-k9-uc-ub-lucas-drop-J3-proof.md`, sections 3 to 5, for the all-prime Legendre
  generating-function argument.
* No outside paper was opened. Exact integer checks at `p=5,7,11,13,101` were used only
  as arithmetic cross-checks. No float run is used.

## 1. Elementary all-prime identities

Put

    A_X(t)=1-2Xt+t^2,       sum_(l>=0) P_l(X)t^l=A_X(t)^(-1/2).

In characteristic `p`, the binomial coefficients of exponent `-1/2` agree through
degree `p-1` with those of `d=(p-1)/2`. Since `A_X(t)^d` is reciprocal,

    P_(p-1-l)(X)=P_l(X) mod p,       0<=l<=p-1.                 (Drop)

Also, in formal power series over the prime field,

    A_X(t)^p=1-2X^p t^p+t^(2p),
    A_X(t)^(-1/2)=A_X(t)^d (A_X(t)^p)^(-1/2).

For fixed `0<=m<p`, taking the coefficient of `t^(p+m)` therefore gives

    P_(p+m)(X)=X^p P_m(X) mod p.                               (Lucas)

In particular

    P_p(X)=X^p,       P_(p+2)(X)=X^p P_2(X),
    P_(p-1)(X)=1,     P_(p-2)(X)=X                    mod p.    (PL)

These are polynomial identities, not evaluations at sample points.

The mass moments needed below reduce by Fermat to

    M_(p-1)=1,
    M_(p+2)=alpha gamma (alpha^2-gamma^2)             mod p.    (Mass)

The latter is nonzero for large `p`, since the masses are fixed, rational and unequal.
The moment `M_p` is divisible by `p`, but `M_p/p` is allowed to vanish; no non-Wieferich
assumption is made.

## 2. P-RES1: exact order budget

Fix `j>=1` and `N_j=2p+6+3j`. For an initial frequency-`sigma p` component, let

* `r` be its number of tides, `L` their multipole sum, and `k` its small-coordinate
  degree;
* `b` be the number of remaining tides, `a` the final Taylor degree, and `J_0` the
  number of brackets with `fB`;
* `d_1` count outer brackets between terms both containing tides;
* `loss=1` if the input has an extra factor `p`, and zero otherwise.

Frequency and order give

    k<=b+a,       L>=p-k,       J_0+b>=j+loss,
    2L+2r+6b+3J_0+d_1+(2+lambda)a <= 2p+6+3j.

Subtracting three times the denominator inequality and using `L>=p-b-a` yields the
exact budget

    2r+b+lambda a+2(L-p+b+a)+3 loss+d_1 <= 6.                   (Budget)

Every term in parentheses is nonnegative. The finite program in
`test_b_circular_orders.py` checks only the integer analogue at three primes; the
inequality itself proves the following all-prime classification.

### 2.1 Unperturbed rows

For `a=0`, the divisibility rules are `loss=1` for `r=1,L<=p`, and for the two-tide
`L=p,k=0` component. A single tide with `L<p` has angular degree at most `p-1-L` after
(Drop), too small to retain frequency `p`. At `L=p` its moment supplies the loss. The
two-tide `L=p` loss follows by applying (Drop) to its multipole of degree above
`(p-1)/2` and then using rotation weight.

Rows with `b>0` reduce to the three configurations listed in note 129 section 3. Each
contains an outside mean quadrupole. The initial component belongs to the ideal of
functions vanishing at zero eccentricity, at every choice of binary plane. The mean
quadrupole, primitives and `fB` brackets preserve that ideal. Hence those rows vanish.
Only

    (r,L,J_0)=(1,p,j+1), (1,p+2,j), (3,p,j)                   (Rows01)

remain, at respective orders `N_j-1,N_j,N_j`. An internal outer bracket has `d_1=0`;
two static tides have zero outer bracket. Every `fB` bracket is needed after an
exceptional division. There is no denominator worse than `p^j` after the stated losses.

### 2.2 Fractional perturbative rows

For `a>=1`, the same budget and mean-quadrupole argument leave only

| `r` | `b` | `k` | `L` | `J_0` | loss | difference from `2p+3j` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | `a` | `p-a` | `j+1` | 1 | `5+a lambda` |
| 2 | 0 | `a` | `p-a` | `j` | 0 | `4+a lambda` |

Indeed `r>=3` already costs more than six. A single tide with `L>p` is too expensive;
with `L<=p` it pays `loss=1`. For two tides the `b=1` alternative contains the same
vanishing mean-quadrupole bracket, and an outer bracket inside the initial pair is zero.
The displayed differences follow immediately from

    2L+2r+3J_0+(2+lambda)a-(2p+3j).

This is the complete fractional row list before scalar evaluation.

## 3. P-RES1: exact unperturbed residues

On the circle write

    q(theta)=sum_sigma g_sigma exp(sigma i theta),
    g_sigma=(1,-sigma i,0)/2,       G_sigma=Y.g_sigma.

A tide of degree `L` has radial factor `R^(-L-1)`. Extract `G_sigma^p R^(-2p)` before
the outer derivatives. This factor is killed by `B_0 mod p`.

At `N_j-1`, (PL) turns the degree-`p` tide into the top angular monomial. Its radial
remainder is `R^-1`. There are `j+1` outer brackets and primitive divisions, giving
`(-1/(sigma i))^(j+1)`. Thus, after removing the common `-1/f`, the residue is exactly

    -c(M_p/p) sum_sigma (-1/(sigma i))^(j+1) (e.g_sigma)^p
      B_0^(j+1)(R^-1).                                         (P0)

At `N_j`, the degree-`p+2` tide has angular factor `X^pP_2(X)`. At frequency `sigma p`
the first factor supplies `G_sigma^p`, and the circular mean of the second is

    <P_2> = 3G_+G_-/R^2-1/2
          = 1/4-3Y_3^2/(4R^2),

using `4G_+G_-=R^2-Y_3^2`. Including the tide sign and radial power therefore gives

    -cM_(p+2) [R^-3/4-3Y_3^2 R^-5/4].

The three-tide row can only add an unknown `p`-integral multiple of `R^-3`: its angular
degree and weight are both `p`, and it has no outer derivative before the common
`B_0^j`. Consequently (P1) holds with the more precise statement

    C_sigma = -cM_(p+2)/4 + C_(3,sigma)(p),
    D = 3cM_(p+2)/4,                                           (CD)

where `C_(3,sigma)` is `p`-integral and independent of `j`. In the prime field

    D = 3c alpha gamma(alpha^2-gamma^2)/4 != 0.                 (Dunit)

At a critical point with `R=v(1+v/(2u_0))`, the coefficient of `v^-5` in the signed
summand, before any fixed chart-time factor, is exactly

    D (e.g_sigma) Y_3(u_0)^2.                                  (Pole5)

The `C_sigma/R^3` term cannot contribute to this coefficient. This is the explicit
nonzero residue required by the fifth-order-pole contradiction.

## 4. P-RES1: the fractional functions and scalars

At Taylor degree `a`, saturated rotation weight forces every one of the `a` linear
eccentricity factors to have weight `-sigma`. Below degree `a` there is no frequency
`sigma p` at any inclination, semimajor axis or longitude shift. At degree `a` no Taylor
degree remains for those other slow variables. The inner factor is therefore a fixed
chart scalar times `E_sigma^a`, and the outer angular factor is
`(G_sigma/R)^(p-a)`.

For the one-tide row, the remaining static radial factor is

    R^(-(p-a)-1) R^(-(p-a)) / R^(-2p)
      * G_sigma^(p-a)/G_sigma^p = R^(2a-1)/G_sigma^a.

For the two-tide row the exponent `1` becomes `2`. Hence, after the same extraction as
above, the rows are respectively

    B_0^j B_a,   B_a=B_0(R^(2a-1)/G_sigma^a),
      at difference 5+a lambda,
    B_0^j A_a,   A_a=R^(2a-2)/G_sigma^a,
      at difference 4+a lambda.                                (P2)

Their scalar series have the form

    S_(r,a,sigma)(p) (e.g_sigma)^p E_sigma^a,

where `S_(r,a,sigma)(p)` is `p`-integral and independent of `j`. The input component is
fixed before the `j` later outer brackets; only the fixed powers of `-1/(sigma i)` and
`-B_0` depend on `j`. This proves the table part of P-RES1 under NF.

## 5. P-RES2: the exact first perturbative multiplier

Take `r=1,a=1`, hence `L=p-1`. The top coefficient of `P_(p-1)` is

    b_(p-1)=binom(2p-2,p-1)/2^(p-1).

No lower Legendre term can contribute at frequency `sigma p`. In the term with `k>=1`
radial factors there are only `p-1-2k` angular factors. Even after one eccentricity
variation their angular frequency is at most `p-2k`; the radial factors cannot repair
the top-weight requirement. Thus `k=0` is forced.

In `(e.q)^(p-1)`, obtaining frequency `sigma p` and degree one in eccentricity requires
`p-2` circular factors of frequency `sigma` and one factor of frequency `2 sigma`.
There are `p-1` choices. The frequency-`2 sigma` position variation is exactly

    q_(2 sigma)=g_sigma E_sigma/2.                              (E2)

For a direct check, with scalar eccentricity `e` and mean anomaly `M`, Kepler's equation
`u=M+e sin M+O(e^2)` gives

    x=cos M+e cos(2M)/2-3e/2+O(e^2),
    y=sin M+e sin(2M)/2+O(e^2).

Rotating the eccentricity vector and separating the two signs gives (E2). The complete
top-weight inner coefficient is therefore

    (p-1) G_sigma^(p-2) (g_sigma E_sigma/2)
      =(p-1)/2 * G_sigma^(p-1) E_sigma,

which leaves exactly `R/G_sigma` after extracting `G_sigma^p R^(-2p)`.

After cancelling the single exceptional factor `p`, define the stripped multiplier by

    mu_p = M_(p-1) [b_(p-1)/p] (p-1)/2.                         (Mu)

Its full `B_1` scalar is a fixed nonzero chart and normalization unit times

    mu_p (e.g_sigma)^p E_sigma.

The remaining arithmetic is exact. Since

    b_(p-1)/p
      = [product_(k=1)^(p-2)(p+k)]/(p-1)! * 2^(-(p-1)),

I get

    b_(p-1)/p = (p-2)!/(p-1)! = 1/(p-1) = -1 mod p.             (Cofactor)

This also proves `v_p(b_(p-1))=1`: the denominator is `p`-integral and the cofactor is
a unit. Combining (Mass), (Cofactor), `2^(p-1)=1 mod p`, and `(p-1)/2=-1/2 mod p`
gives

    mu_p = 1*(-1)*(-1/2) = 1/2 mod p.                           (B1unit)

There is no second top-weight contribution: the combinatorial argument above exhausts
all terms of the single multipole and all degree-one chart variations. If `E_sigma` has
finite leading order and `e.g_sigma` is nonzero, preservation of those nonzero leading
coefficients under the selected reduction makes the entire `B_1` scalar nonzero modulo
`p` for every sufficiently large selected prime. This is exactly P-RES2.

## 6. Optional exact sharpening: the raw `A_a` scalar vanishes

This section is not needed for P-RES2, but it locates a further cancellation in P-RES1.
Assume the second-order Lie decomposition and top-weight chart joins stated at the top.
For a split `l_1+l_2=p-a`, only the top Legendre and holomorphic planar factors can
supply the required outer weight. Each initial two-tide component is a fixed-rational
sum of brackets `{z^l_1,delta^(-1)z^l_2}`.

In the complex Poincare chart, let `W` solve

    W=y exp(xW),       y=exp(i lambda),      x=epsilon_bar/2.

The exact symbolic top-weight bracket identity computed in the cited source is

    {z^l_1,delta^(-1)z^l_2}_(top)
      = K_0(l_1,l_2)/N * y d/dy(W^N),
    N=l_1+l_2,
    K_0=-3l_1/[l_2(l_2^2-1)].                                 (Bracket)

The coefficients of `W` through `x^a` are `p`-integral for `a<p`, by recursion from its
implicit equation. Also `N` and the denominator of `K_0` are prime to `p`. Hence

    [x^a y^p] (K_0/N)y d/dy(W^N)
      = K_0 (p/N) [x^a y^p]W^N

is divisible by `p`. In fact Lagrange inversion gives the fully explicit value

    [x^a y^(N+a)]W^N=N p^(a-1)/a!,
    [x^a y^p] (K_0/N)y d/dy(W^N)
      = K_0 p^a/a!.                                           (Lagrange)

Summing over splits preserves divisibility. Thus the raw two-tide scalar in section 4
is zero modulo `p` for every `a>=1`. It acquires `loss=1`; a surviving contribution at
the same denominator level needs one more three-order outer bracket and cannot occur
before difference `7+a lambda`. In particular no raw `A_a` row survives through
difference six. This sharpens, and does not contradict, the table in
`h7-complex-no-arc.md`; that table did not assert that the `A_a` scalar was nonzero.
The bracket decomposition and chart reduction remain hand joins here.

## 7. Status and remaining blocker

* **P-RES1:** the order/frequency enumeration, (P0), (P1), (CD), (Dunit), (Pole5), and
  (P2) are derived above for every sufficiently large prime, conditional only on the
  explicitly stated normal-form/integrality premise NF. No omitted residue calculation
  remains within that premise.
* **P-RES2:** proved non-strictly. Its stripped multiplier is `1/2 mod p`, with no
  competing top-weight term.
* **Not proved here:** a new derivation of NF from the Hamiltonian recurrence, or any
  chemlean certificate. Section 6 also retains its separately named Lie/chart joins.
  These are the precise remaining dependencies; the nonzero `B_1` multiplier is no
  longer one of them.
* The pole comparison and arc transport are not reworked. This file supplies only the
  physical residues used by the parent. CNA-P, B1 and H7 are not declared closed here.

`strict_closed=false`.
