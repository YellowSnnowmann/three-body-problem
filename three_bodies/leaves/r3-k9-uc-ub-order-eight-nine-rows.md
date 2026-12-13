# r3: the a = 0 rows at order eight and nine on U_b

Lemma `r3-k9-uc-ub-order-eight-nine-rows` (serves k9-uc). Kind: computation.
Program: [r3-k9-uc-ub-order-eight-nine-rows.chem.py](r3-k9-uc-ub-order-eight-nine-rows.chem.py)
(21 theorems, 11 asserts, 4 named `sorry`s, with 5 theorems resting on them; two of them, `m_p_over_p_vanishes` and
`arc_variations_are_meromorphic`, are what the main result waits on. `uv run chemlean` and
`--sorries` were run on this file only. I did not run ruff, pytest, or `--sorries` on
`general_theorem.chem.py`.)

**Status: gap (refutation not established).** Second reader's verdict: the program checks only
the finite enumeration and the polynomial identities. The refutation itself rests on K4 and K5, which are
hand joins with no written proof (K4 item 3 and the arc variations are outlines; K5 assumes the
second-digit unknowns, including the corrections to each division by sigma i p, are independent of j,
which note 129 asserts only for the first digit). The argument as written would exclude every launch
with alpha != gamma, A != 0, nl != 0 at order nine; treat that as a warning, not a result. Nothing
should rest on it until K4 and K5 are written out. Author's claim follows: The claim is false if the joins below hold. Order eight is
clean (section 2). Order nine is not. At Delta = 9 there is a term with a fixed nonzero scalar that
no other term can cancel. It is **not** the b = 1 row that the first attempt found. It is the part
of the x = 1 row in which a derivative B0 falls on G_sigma^p R^(-2p). That part lives one p-adic
digit below the leading layer. Its generating function in time has a **logarithm** with branch
points at the zeros of the quadratics G and F of note 187. Every other term is meromorphic there
(section 6). So order nine is an obstruction on U_b, and Q10 is not the leading one. The first
attempt's open item "layer -j" is settled this way. The settlement needs only that the masses
differ, that A = N.g+ != 0, and that nl != 0. It does not need U_b, the b = 1 row, J4 to J6, or V4.

## Joins made by reading or by hand (no program checks them)

* **J1.** The budget, the row list and the rules V1 to V5 come from leaf
  `r2-g6b-ub-seventh-pole-nonvanishing` (read in full, with its program). V4 is still open. The
  enumerator is copied, with `loss` from 0 to 3. Only sections 2 to 5 use the row list.
* **J2.** Note 129 sec 5 (read, not re-derived): J = 0 forces M_p/p = 0 mod p. Sorry
  `m_p_over_p_vanishes`.
* **J3.** Weights A = C = N1/2 on U_b (h77 join 3; the phase convention is not checked).
* **J4, J5, J6.** Used only for the b = 1 row F3 of section 4. J5 quotes note 74 sec 2, 4, which I
  did **not** read. The main result does not rest on them.
* **K1 (read).** Note 129 sec 4 at index j+1: at order N(j+1) = N(j) + 3, p^(j+1) J is integral.
  Its terms of valuation -(j+1) are the two rows of (4) at index j+1, namely r = 1, L = p+2 and
  r = 3, L = p. The r = 1, L = p row (3) at index j+1 sits at order N(j+1) - 1.
* **K2 (read).** Note 129 sec 5: the n-th equation is the n-th derivative in signed time at the
  launch point. So the family over n is one function of the time T. I call it the generating
  function.
* **K3 (read).** Note 187 sec 2: the chart Y(u) = (1-u^2) N + 2u P, R = 1+u^2, a T = u + u^3/3.
  The two signs of time are u and -u. Along them G_+ and G_- become the quadratics
  G = A(1-u^2) + 2Ju and F = C(1-u^2) - 2Du, with A = N.g+, C = N.g-, J = P.g+, D = P.g-.
  (Here D is 187's letter. The tide scalar is written D-bar below.)
* **K4 (by hand, sec 6.3).** Every term of valuation -j at degree l N(j+1), other than the part
  where B0 falls on G_sigma^p R^(-2p), has a generating function that is meromorphic at the zeros
  of G and F. The arc-variation part is only outlined: sorry `arc_variations_are_meromorphic`.
* **K5 (by hand, sec 6.4).** The equation of the second p-adic digit lifts to characteristic zero,
  as note 129 sec 5 does for the first digit.

Sources read: notes 129 and 187 in full, leaves `r2-g6b-ub-seventh-pole-nonvanishing` and
`r2-g6b-order-seven-row`, and `ROUND2.md`. Quoted only: notes 74, 127, 130. Nothing in section 6
rests on them. No float run. Section 6.2 has an exact check in rational arithmetic (script in
section 8).

## 1. The claim, and two corrections to its setting

Claim: at Delta = 8 and 9, every row is zero on U_b or has an unknown scalar. So no row imposes an
equation that survives, and none can cancel Q10.

* **The enumeration with loss in {0,1} is short by one row.** With loss up to 3 there are 6 rows at
  Delta = 8, not 5. The new one is r = 1, L = p, loss = 2. Its scalar M_p/p^2 is unknown.
* **Delta = 9 is the order N(j+1).** N(j+1) = N(j) + 3. So the leading layer there has valuation
  -(j+1). It is the index-(j+1) equation of note 129, and the x = 1 row is part of it. The rows of
  valuation -j (b = 1, the r = 3 rows with b = 1, the loss rows) form the **second p-adic digit**
  of the same equation. That digit also holds parts of the leading rows that the row list does not
  show. Section 6 computes the one part that matters.
* A row at a lower order cannot cancel Q10 in the same coefficient. The real question is whether a
  lower order already contradicts J = 0.

## 2. Delta = 8 (all rows, program asserts)

| row (r,b,L-p,k,loss,x,d) | scalar | on U_b |
|---|---|---|
| (1,0,0,0,1,1,0) M_p/p, one more f B | zero (J2) | 0 |
| (1,1,0,0,1,0,0) M_p/p, one quadrupole | zero (J2) | 0 |
| (1,1,0,1,1,0,0) same, k=1 | zero (J2) | 0 |
| (1,0,0,0,2,0,0) M_p/p^2 | unknown | multiple of a B0 tower on R^-1 |
| (2,0,2,0,0,0,0) two tides, L=p+2 | unknown c_+, c_- | see below |
| (4,0,0,0,0,0,0) four tides | unknown | R^-4 |

**No row has a fixed nonzero scalar** (`scalar_kind`, asserted). The two-tide row is
n^2 [c_+ (X+Yh)^2 + c_- (X-Yh)^2]/R^6 = n^2 [(c_+ + c_-) R^2 + 2 (c_+ - c_-) X Yh]/R^6
(`delta_eight_two_tide_row_has_a_pole_of_order_six_iff_scalars_differ`). The equation forces
c_+ = c_- and one linear condition on unknowns. All unknowns zero satisfies it. **Order eight gives
no contradiction** (up to J1, J2). At Delta = 8 the valuation is at most -j at every term (the
index-(j+1) row (3) has scalar M_p, with M_p/p = 0 by J2). So this is a genuine first-digit
equation. The B0-on-G^p effect of section 6 appears here only two digits down, where it does
not matter.

## 3. Delta = 9: the rows of the list

The 10 rows split as: 2 zero (M_p/p with b = 1, d = 1), 5 unknown (r = 3, and the loss rows), and
3 with fixed scalars, all built on the order-six tide D-bar = 3 c alpha gamma (alpha^2 - gamma^2)/4:

* F1 = (1,0,0,2,k0,loss0,x1): D-bar with one more f B bracket. This is the leading row (4) at
  index j+1, valuation -(j+1).
* F2 = (1,1,0,2,k0): D-bar with one mean quadrupole, jet degree 0. Valuation -j.
* F3 = (1,1,0,2,k1): the same with jet degree 1. Valuation -j.

F2 = 0 mod p by an uncounted factor sigma p (sorry `k_zero_row_dies`, hand). The leading layer
(F1 and the r = 3 row at index j+1) on U_b is the order-six equation at index j+1. It collapses to
a multiple of R^-3 and is consistent (seventh-pole leaf sec 2). In section 6 only one fact about it
is used: D-bar != 0.

## 4. The b = 1 row F3 (first attempt; not used now)

The first attempt computed, under J4 to J6, the row
S_j = sum_{a<j} B0^(j-1-a) {B0^a Psi, Psi} with the tilt bracket. It found
{B0 Psi, Psi} = -J3 Psi_s^2 (`tilt_bracket_of_one_f_b_step_is_minus_j3_times_psi_s_squared`),
J3 = 2 N1 P2 on U_b (`angular_momentum_on_the_chart_orbit`), and the even part
-9 N1 P2 n^2 / R^8 at j = 2 (`closed_form_of_the_b1_row_for_j_equal_two`,
`n1_p2_squared_on_u_b`).

**A caveat on that computation.** It reads S_j for one j as a function of u along the orbit. The
equations are not that. For each j the equation is one number at the launch point. The object to
compare is the generating function over j (K2). For F3 that function is a time convolution. Since
the tilt variables are inner and B0 acts on the outer flow, tilt derivatives commute with B0. So
the sum over the place of the bracket gives, by hand, the T-derivative of
Psi_alpha(T) times the integral from 0 to T of Psi_beta. Psi_beta is rational in u with poles only
at R = 0, and dT is a multiple of R du. So the integral is rational plus logarithms at u = +-i only.
Its pole at u = +-i was not recomputed. **Section 6 does not need F3.** The one fact about F3 it
uses is that its generating function is meromorphic at the zeros of G and F.

## 5. Where the first attempt stopped

It named three things in the valuation -j layer at order N(j+1): (1) the part of the x = 1 row in
which B0 falls on G_sigma^p; (2) second digits of D-bar, of the Legendre reduction, of
(e.g_sigma)^p and of C_sigma; (3) whether the leading layer can be removed first. Section 6
handles all three. (2) and (3) only add unknown multiples of rational shapes. (1) is a fixed
logarithm.

## 6. The second digit at order N(j+1) carries an uncancelled logarithm

### 6.1 The term

By K1 the leading rows at order N(j+1) are, for each sign sigma and with n = j+1,

    (-1/(sigma i))^n  B0^n [ G_sigma^p R^(-2p) H_sigma ](launch),
    H_sigma = C_sigma R^-3 + D-bar Y3^2 R^-5.

Note 129 uses that B0 kills G_sigma^p R^(-2p) mod p. Mod p^2 it does not. B0 is a derivation.
Write G^p R^(-2p) = exp(p ell), with ell = log(G_sigma / R^2). The m-th derivative is
exp(p ell) Y_m(p ell', ..., p ell^(m)), where Y_m is the complete Bell polynomial with integer
coefficients. Its terms with k factors carry p^k. So for m >= 1

    B0^m (G^p R^(-2p)) = p G^p R^(-2p) B0^m(ell)   mod p^2.

The program checks this for m = 2 and 3 as identities in p
(`bell_step_m_two_is_p_log_derivative_mod_p_squared`,
`bell_step_m_three_is_p_log_derivative_mod_p_squared`). For m = 1 it is the chain rule.
G_sigma is a unit at the launch point, since e.g_sigma != 0 is adjoined in note 129. With Leibniz,

    B0^n [G^p R^(-2p) H] = g [ B0^n H + p sum_{m=1}^{n} C(n,m) B0^m(ell) B0^(n-m) H ]  mod p^2,

with g = G^p R^(-2p) at the launch point. Section 8 checks this exactly, with rationals, for
p = 13, 17, 19 and n = 1..4. The p-part is not zero mod p^2 there.

Times p^(j+1), the p-part has valuation -j. **It is a valuation -j term with fixed scalar g D-bar
at its first digit.** Over n, the p-part is the n-th derivative of (ell(T) - ell(0)) H(T). By K2
its generating function is

    L_sigma(T) = g (ell_sigma(sigma T) - ell_sigma(0)) H_sigma(sigma T),

up to the rescaling of time by sigma i that note 129 absorbs into "sigma T". In the chart of K3,
ell_+ = log(G(u)/R^2) and ell_- = log(F(u)/R^2).

### 6.2 What it does at a zero of G

G is a quadratic with leading coefficient -A != 0. So it has a zero u0. By K3 the zeros of G and F
are disjoint when AD + JC != 0 (`the_two_quadratics_share_no_zero`: C G - A F = 2u(CJ + AD), and
u = 0 is not a zero since G(0) = A). Also AD + JC = -nl/2 (`cross_term_is_minus_n_l_over_two`).
On U_b, nl = +-n^2 != 0. The zeros avoid u = +-i, since G(+-i) has imaginary part +-P1 and
N1 P1 = -nl != 0 there (`the_zeros_of_g_avoid_the_collision`; 187 says so in general).

Continue the identity of section 6.3 along a small loop about u0. log G gains 2 pi i times the
multiplicity of u0. So the left side changes by 2 pi i (mult) g A H_+(u). (A is the weight of the
plus sign.) This must vanish identically in u. But H_+ = (C_+ R^2 + D-bar Y3^2)/R^5, and the
u-coefficient of Y3^2 + c R^2 is 4nl for every c (`the_log_coefficient_is_not_identically_zero`).
With D-bar != 0 (alpha != gamma), A != 0 and nl != 0, H_+ is not zero. Contradiction.

### 6.3 Nothing else branches at u0 (K4)

The second-digit equation, over all n, says (by K2, K5) that a sum of generating functions is a
polynomial in T of degree at most one. The terms of valuation -j at degree l N(j+1) are:

1. **The p-parts L_sigma** of section 6.1. These include those of the r = 3 row through C_sigma.
2. **Second digits of the leading rows.** These come from the digits of D-bar, C_sigma,
   (e.g_sigma)^p and the mod p^2 Legendre and Frobenius corrections. Each is an unknown scalar
   times a B0 tower on G_sigma^p R^(-2p) times a polynomial in G+G- = (R^2 - Y3^2)/4, Y3 and
   powers of R. (The sigma p part of a form of degree at most p+2 is G_sigma^p times such a
   polynomial, exactly.) Their own p-parts are one digit further down. So their generating
   functions are rational in u, with poles only at R = 0.
3. **The rows of valuation -j at order N(j+1).** These are F2, F3, the r = 3 rows with b = 1, and
   the loss rows. Also any row that V4 would add. Only first digits count. Mod p, B0 and the slow
   jets kill G_sigma^p R^(-2p) (J4 for tilt). What is left is built from Y(u), V(u) = Y'(u)/R, R
   and fixed inner data. It goes through B0 = R^-1 d/du, outer and tilt brackets, and time
   convolutions. The first three keep rational functions of u with poles only at R = 0. A time
   convolution integrates such a function against R du, so it adds logarithms only at u = +-i.
   This holds at a = 0. For a > 0 there are factors 1/G_sigma (note 129 sec 7), and their time
   integrals could branch at u0. That case is not covered here.
4. **Arc variations of the lower orders N(j), N(j)+1, N(j)+2 at valuation -j.** These are first
   digits of derivatives, in the launch data, of the same objects. Derivatives of G^p vanish mod p.
   The data-derivatives of the outer Kepler flow at zero energy are polynomial in u and T
   (universal variables), and dT/du = R/a. So they are meromorphic at u0. This step is the sorry
   `arc_variations_are_meromorphic`, which I outlined but did not write out. The index-(j+1) row
   (3) at order N(j+1) - 1 has scalar M_p with M_p/p = 0 (J2), so it is a valuation -j term of this
   kind. Its own logarithm is one digit down.
5. **Valuation -(j-1) and above** vanish mod p^2 after the factor p^(j+1).

So only item 1 branches at u0. Within item 1, only L_+ branches there, since the zeros of F differ.

### 6.4 The lift to characteristic zero (K5)

Fix a finite list of n. The first-digit equations (index j+1) are linear over the number field K
of the launch point. Their unknowns are C_+, C_- and the r = 3 scalars, and D-bar is fixed. Take p
outside a finite set, so that the system's rank is the same over K and mod p. Then every
mod-p solution lifts to an exact solution over the p-adic completion. Subtract that lift. The
p-adic unknowns minus their lifts are p times new unknowns (the second digits), and the carry of
the leading equations is zero. The second-digit equation is then linear mod p. Its unknowns are
the second digits, the first digits of the valuation -j rows, and the first digits C-bar_sigma that
multiply logarithms. Its fixed part is g D-bar times the Taylor coefficients of
(ell - ell(0)) Y3^2 R^-5, together with F3 and the other fixed rows. All coefficients are reductions
of fixed elements of K. If it is consistent at infinitely many selected primes, it is consistent
over K, as in note 129 sec 5. The unknowns are finitely many and do not depend on j. So the
decreasing chain of solution sets stops, and one solution serves every n. Over C the equations then
say that the sum of generating functions is a polynomial of degree at most one in T, near T = 0.
Section 6.2 continues that identity analytically in u. This is a hand join.

### 6.5 Conclusion

At a = 0, J = 0 on an algebraic arc is impossible at order N(j+1), second digit, whenever
alpha != gamma, A != 0 and nl != 0. On U_b, A = C = N1/2 != 0 and nl = +-n^2 != 0. So **U_b is
excluded at Delta = 9**, below Q10. This rests on K1 to K5, J2, and the sorry
`arc_variations_are_meromorphic`. It is the theorem
`second_digit_obstruction_at_order_n_j_plus_one`.

**Warning.** This argument does not use U_b. It applies wherever 129 sec 4 applies with nl != 0. A
second-digit obstruction this general means that a leading-order failure, as on U_b, never
matters. That is a strong conclusion, so K4 and K5 should be checked by a second reader before
anything else rests on it. The two excluded cases agree with it. Equal masses give D-bar = 0, and
coplanar launches give n = l = 0, so Y3 = 0. Both kill the logarithm's coefficient.

## 7. The corrected statement

On U_b with 0 < n^2 < 1/2, a = 0, A = C:

* (a) At Delta = 8 no row has a fixed nonzero scalar. The equation forces c_+ = c_- and one linear
  condition on unknowns. It never contradicts J = 0. (Up to J1, J2.)
* (b) At Delta = 9, the order N(j+1), the second p-adic digit contains the fixed term
  g D-bar A (log G - log G(0)) H_+. No other term branches at the zeros of G. So J = 0 fails there:
  **order nine, not order ten, is the first obstruction on U_b.** The claim "no surviving fixed row
  at Delta <= 9" is false. (Up to K1 to K5, J2 and `arc_variations_are_meromorphic`.)
* (c) F2 and F3 are not needed. Neither is the pole of Q10.

**Sublemmas left, precise.**

1. `arc_variations_are_meromorphic`: write out the data-derivatives of the outer Kepler flow at
   zero energy in the chart of note 128, and show they are polynomial in u and T.
2. K4 item 3 as a written induction over the recursion
   chi = delta^-1 [(1-M) H1 + {Z0, chi}]. Every first-digit term at a = 0 stays in the class
   "rational in u with poles at R = 0, plus logarithms at u = +-i".
3. K5 written as a lemma beside note 129 sec 5. It should cover the rank condition and the
   compactness over n.
4. J2 (inherited, read).

## 8. Exact check of the mod p^2 identity (sympy, rational arithmetic, not chemlean)

Run with `uv run --no-project --with sympy python -I check.py`. The data are
G = A(1-u^2) + 2Ju with A = 2/5, J = 3/7, Y3 = n(1-u^2) + 2lu with n = l = 3/5, H = Y3^2/R^5,
B0 = R^-1 d/du, and the point u0 = 1/3. For each p in {13, 17, 19} and n in 1..4 the script
computes B0^n(G^p R^(-2p) H)(u0) exactly. It compares this mod p^2 with
g [B0^n H + p sum C(n,m) B0^m(log(G/R^2)) B0^(n-m) H](u0). All 12 cases agree. In all 12 cases the
mod-p formula alone, g B0^n H, is wrong mod p^2. So the p-part is really there.

    for p in (13, 17, 19):
        g = G**p * R**(-2*p); lg = log(G) - 2*log(R)
        for n in 1..4:
            lhs = B0^n (g*H) at u0
            rhs = g(u0) * (B0^n H + p*sum(comb(n,m) * B0^m(lg) * B0^(n-m) H)) at u0
            assert (lhs - rhs) = 0 mod p^2  and  (lhs - g(u0) B0^n H(u0)) != 0 mod p^2
