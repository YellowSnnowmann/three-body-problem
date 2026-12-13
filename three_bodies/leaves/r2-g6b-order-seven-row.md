# R2 G6b: the order-seven row of the apsidal arc family (second pass)

Leaf `r2-g6b-order-seven-row` (serves G6b-apsidal / U_b, kind computation).
Program: [r2-g6b-order-seven-row.chem.py](r2-g6b-order-seven-row.chem.py)
(17 theorems, 7 asserts; 4 named `sorry`; 3 theorems rest on their `given`).

**Status: reduced.** This pass replaces the first one. The first pass got the row list
wrong: its two rows R7a and R7b vanish, and it threw out the one row that is live.
Here the order-seven row is computed up to one unknown scalar. That gives a sharper
reduction of U_b (section 5). Exact U_b stays open.

## Joins made by reading (no program checks them)

1. **Note 129** sec 2 (budget (2)), sec 3 (rules for vanishing rows), sec 4 (rows (3)
   and (4)), sec 5 (lifting from F_p to C), sec 7 (rows along an arc). **Read in full
   for this pass.**
2. **Note 130** sec 1 (the a > 0 list), sec 2 (weight argument, shapes A_a, B_a),
   sec 3 and 4 (delta_sigma >= 1). **Read in full.**
3. **Note 187** sec 2 and 4: chart X = 1-u^2, Yh = 2u, R = 1+u^2, a T = u+u^3/3, and
   the fixed function [A Y3(u)^2 + C Y3(-u)^2]/R^5 with Y3 = nX + lYh. **Read in full.**
4. A = (N1 - i N2)/2, C = (N1 + i N2)/2 (h77 join 3). The phase convention behind it
   is not checked (see leaf r2-g6b-phase-convention-N1-N2).
5. **Frozen weights** (my reading of 129 sec 5, "use (e.g_sigma)^p = e.g_sigma"): along
   an arc, in F_p[[t]], (e(t).g_sigma)^p equals (e0.g_sigma)^p plus terms of t-degree
   at least p. At selected primes this is e0.g_sigma. So up to t-degree p the weights
   are the constants A0, C0 of the constant point.
6. **Assembly** (sorry `the_rows_assemble_into_one_analytic_identity`): the equations
   at t-degrees l N(j) + kappa, for all j, lift to one identity of functions in (t, T).
   This is the pattern of 129 sec 5 and sec 7, "using for each row its own
   N = 2p+6+3j". I did not check it beyond reading.
7. **Rule V4** (an outer bracket needs a velocity): 129 sec 7, "the two static tides
   cannot have a nonzero outer bracket before any f B bracket", and 130 sec 1, "an
   outer bracket within the initial two tides would be a bracket of static terms,
   hence zero". This closes gap G3 of the first pass by reading.

Sources. Read: notes 129, 130, 187 in full; leaf h77-degenerate-apsidal-cases in full;
the first pass of this leaf. Quoted only, nothing rests on them: notes 74, 126, 127,
128 (cited inside 129/130 for the Legendre reduction mod p, B0 and the chart). The
remark on Fermat quotients (section 4.3) is general knowledge, not a read source, and
nothing rests on it. No float run anywhere.

## 1. The answer in one paragraph

The task's form "a finite sum c_j R^(-m_j) q_j(u)" is right for the s-order-seven row
at a = 0, but with one unknown scalar, not with explicit c_j(n,l,N1,N2). Exactly **one**
row survives at difference 7 from 2p+3j: R7c, two tides of multipole sum p, no jet,
one extra factor p. Assembled over j, on the apsidal family, its time function is

    Phi7(u) = (c7/p) * i (A0 + C0) * B0(R^-2) = -4 i a (c7/p) N1 * u / R^4 .     (7)

c7/p is the residue mod p of the two-tide frequency-p coefficient divided by p. No note
computes it. The pole order at u = +i and at u = -i is exactly 4, with leading
coefficients a N1 c7/(4p) and -a N1 c7/(4p) (when c7/p != 0). The order-six row's own
arc variation at that t-degree is written out in section 3.

## 2. Corrections to the first pass

### 2.1 R7a vanishes (parity)

R7a was r = 1, L = p+1, b = 1, k = 1. On a circular binary in **any** plane, a tide
of multipole L has only frequencies congruent to L mod 2. Inclination and semimajor
axis do not change this. Each power of eccentricity shifts the parity by one. So the
frequency-p part of the (p+1)-tide vanishes on the whole circular locus. It lies in
the ideal of functions vanishing at zero eccentricity. The mean quadrupole bracket,
the f B brackets and the primitives keep that ideal (129 sec 3, read). With a = 0 we
evaluate at the circle and get zero. This is the argument of 129 sec 3, with parity
in place of "L < p".

### 2.2 R7b vanishes mod p

R7b was r = 2, L = p, b = 1, k = 1. By 129 sec 3 ("use loss = 1 for r = 2, L = p,
k = 0"), one multipole lies strictly between (p-1)/2 and p, its angular degree drops
mod p, and the total angular degree is at most p-2. That holds at every plane. So the
initial component is, mod p, in the ideal again, and in fact vanishes to eccentricity
order 2. With a = 0 the row is zero mod p. The cofactor of p (loss = 1) costs 3 more
and lands at difference 10.

### 2.3 The live row R7c was thrown out

129 sec 3 says that for r = 2, L = p, k = 0 one must **use loss = 1**. That means the
row exists, with loss 1. The first pass's rule V2 removed it for both values of loss.
With loss = 1 the cost is 2*0 + 2*2 + 3 = 7. So it is exactly the order-seven row.
This is the analogue of row (3) of note 129 (r = 1, L = p, loss 1, difference 5).

### 2.4 The weights do not move along the arc

The first pass used the variation dO = d(2 n l N2) along the arc. By join 5 the
weights are frozen at A0, C0, so N2 does not vary at all up to t-degree p. Only
n(t), l(t) and the energy vary, through the functions. On U_b we have A0 = C0 = N1/2.

## 3. The order-six row along an arc through a U_b point

Let the constant point have n0^2 = l0^2, N2 = 0, so A0 = C0 = N1/2 with N1 != 0
(h77: N1^2 = 1 - n^2 >= l^2 = n^2 > 0). On the arc, w = 0 is imposed (187 sec 2), so
each arc point has an apsidal Kepler orbit with coordinates X (even in time) and Yh
(odd in time), R^2 = X^2 + Yh^2, at its own energy. By the theorem
`frozen_equal_weights_leave_only_the_radial_and_the_even_shape`, the order-six fixed
part on that orbit is, for **any** arc values n(t), l(t),

    A0 [K(t) R^-3 + D E'(t) (X^2 - Yh^2) R^-5],                                  (8)
    E'(t) = n(t)^2 - l(t)^2,     K(t) = (C_+ + C_-) + D (n(t)^2 + l(t)^2).

There is no X Yh term on the whole arc. At t = 0, E'(0) = 0, and (5) of note 129 forces
K(0) = 0 (R^-3 is not constant). So the order-six row starts with t-order
kappa_0 = ord_t E'(t) in its non-radial part.

On the parabolic chart of the constant point (theorem
`parabolic_chart_square_difference_and_product`),

    D E'_k (X^2 - Yh^2)/R^5 = D E'_k [4 R^-5 - 4 R^-4 + R^-3],

whose pole at u = +-i has order exactly 5, coefficient 4 D E'_k
(`parabolic_collision_value_of_the_even_shape`: X^2 - Yh^2 = 8 at u = +-i).

## 4. The new tool: compare poles in a moving chart

### 4.1 Why the first pass had gap G2

Expanding (8) in t at a fixed time T, the energy variation moves the complex collision
time. Then d/dh of R^-3 has a higher pole at the fixed point u = +-i. Products of such
variations with lower scalar series looked able to make poles of order 4 or 5.

### 4.2 The fix (hand proof, on join 6)

By join 6, after lifting, there are polynomials c_i(t) over C with

    Phi(t, T) := sum_i c_i(t) F_i(t; T) = const(t)   mod t^(kappa+1),

where F_i(t; .) is the i-th row function on the Kepler orbit of the arc point, both
signs of time included. The arc is algebraic, so everything is analytic in (t, T) for
small t on a fixed domain of T. Write Phi - const = t^(kappa+1) Psi with Psi analytic
on that domain (all Taylor coefficients in T are divisible by t^(kappa+1)).

For each small t the orbit has a complex collision T_+(t), analytic in t, where R has a
simple zero in a local coordinate x_t (eccentric anomaly minus its value there; R has a
simple zero because the angular momentum is nonzero near the constant point). The
reflected branch is singular at the same point, as R is even in T (187 sec 2). The
Laurent coefficients in x_t of each F_i are analytic in t. They are contour integrals on
a small circle inside the domain, so those of Phi - const are t^(kappa+1) times analytic
functions.

So **at each t-order up to kappa, compare Laurent coefficients at the moving collision,
not Taylor coefficients at fixed u.** In the moving chart a function's pole order is the
same at every energy. No energy cross term can raise it. This removes G2 of the first
pass completely, given join 6.

### 4.3 Pole orders of every row below difference 8 (moving chart)

| row | difference | time function | pole at the collision |
|---|---|---|---|
| (3) of 129, N-1 | 5 | B0(R^-1), signed sum | 3 |
| r = 3, L = p (C_sigma) | 6 | R^-3 | 3 |
| r = 1, L = p+2 (D) | 6 | Y3^2 R^-5, by (8): K R^-3 + D E' (X^2-Yh^2) R^-5 | 5, coefficient prop. to E' |
| A_a (130) | 4 + a delta | R^(2a-2)/G^a | 0 |
| B_a (130) | 5 + a delta | B0(R^(2a-1)/G^a) | <= 1 |
| a = 1, budget 6: (1,0,1,+1), (3,0,1,-1) | 6 + delta | G/R^3, Y3^2/(G R^3), 1/(G R) | <= 3 (hand, sorry) |
| **R7c** | **7** | **B0(R^-2) = -4 a u R^-4** | **4** |

G does not vanish at the collision near the constant point (187 sec 2: no zero of G, F
at u = +-i). delta_sigma >= 1 or infinite (130 sec 4). So an a > 0 row reaches
difference < 8 only with integer budget <= 6, and budget 6 needs a = 1. The program
lists them (asserts on `positive_a`).

### 4.4 R7c

By the weight argument of 129 sec 4 (degree p, weight p, no outer derivative), the
two-tide initial component at frequency sigma p is c7 G_sigma^p R^(-2p-2), with c7
integral and c7 = 0 mod p. After j+1 divisions and f B brackets, removing
G_sigma^p R^(-2p) (killed by B0 mod p), the residue is

    (c7/p) sum_sigma (-1/(sigma i))^(j+1) (e.g_sigma)^p (B0^(j+1) R^-2)(e, z),

the exact analogue of (3). Against row (4) the extra factor is -1/(sigma i) = sigma i.
B0(R^-2) is odd in T. So the signed sum is i (A0 + C0) B0(R^-2)
(`signed_sum_of_an_odd_function_with_equal_signs`). In the chart B0 = (a/R) d/du and
B0(R^-2) = -4 a u R^-4 (`b0_of_r_minus_two_in_the_chart`). This is (7). Its poles at
+-i have order exactly 4 (`r7c_pole_is_exactly_four_at_both_critical_points`).

## 5. What follows for U_b

**Proposition 7 (reduction, hand, on joins 1 to 7 and the sorries of section 6).**
Take an arc of the 187 sec 4 descent whose constant point lies in U_b
(n0^2 = l0^2, N2 = 0, |nl| >= mu). Let kappa_0 = ord_t (n(t)^2 - l(t)^2). If
kappa_0 < 2l, the formal tie is impossible.

Proof. Take kappa = kappa_0 in section 4.2. Below t-order kappa_0 there is nothing to
show. At t-order kappa_0 < 2l, the rows present are those of difference < 8: the table of
4.3. Only the D row has a pole of order 5 at the moving collision. Its x^-5 coefficient
at t-order kappa_0 is D A0 E'_(kappa_0) times the value of 2 X^2 / (r1)^5 at t = 0
(r1 the first Taylor coefficient of R in x, X != 0 there by
`the_even_shape_is_twice_x_squared_at_a_complex_collision`). The terms below kappa_0
contribute nothing, as E' vanishes to that order. D != 0, A0 = N1/2 != 0. So the x^-5
coefficient is nonzero, but it must be zero. QED.

At t-order exactly l, R7c enters with pole 4. Then the x^-5 comparison still forces
E'_l = 0, and the x^-4 comparison forces **c7/p = 0** mod p (the D row's x^-4 term is
also a multiple of E'_l). That is a consistency condition, not a contradiction.

**Sequence form.** Fix rational 0 <= theta < 2 and mu > 0. Add to the hypotheses of
h77 Proposition B the band

    |n^2 - l^2| >= mu * R^(-theta/2)          (that is, >= mu s^theta).          (B7)

Adjoin s^(1/d) (as in 130 sec 4) and the reciprocal of (n^2 - l^2) s^(-theta), which is
bounded by 1/mu. On the arc then n^2 - l^2 = s^theta / q(t) with q analytic, so
kappa_0 <= l theta < 2l. Proposition 7 applies. Hence, conditionally, the U_b sequences
with |n^2 - l^2| >= mu S^(-theta/2) for a fixed theta < 2 are excluded. Since theta can
be any number below 2, what is left of U_b is

    U_b' = { N2 -> 0, and n^2 - l^2 = o(S^(-1+eps)) for every eps > 0 }.

In the first pass, U_b was "n^2 - l^2 -> 0 at any rate". Now n^2 - l^2 has to be about
1/S or smaller. The condition on N2 is unchanged, as N2 is frozen.

### 5.1 Exact U_b (n^2 = l^2 on the whole arc)

Here E' = 0 identically. By (8) the order-six row is purely radial at every order in t.
Through difference 7 the only pole of order >= 4 is R7c's, and it only forces
c7/p = 0. So **orders six and seven give no contradiction on exact U_b.** The first
place left is difference 8. The program finds exactly four a = 0 rows there:

| row (r,b,a,L-p,loss,x,d) | content | shape after G^p R^-2p | pole |
|---|---|---|---|
| (1,0,0,0,1,1,0) | M_p/p, one extra f B bracket | B0^2 R^-1 | 5 |
| (1,1,0,0,1,0,0) | M_p/p, one mean quadrupole | integral form, not derived | ? |
| (2,0,0,+2,0,0,0) | two tides, L = p+2 | (Y3^2, R^2) R^-6 per sign | 6 or 4 |
| (4,0,0,0,0,0,0) | four tides, L = p | R^-4 | 4 |

The first two carry M_p/p. In 187 sec 4 the order-three pole of the N-1 radial term
forces its scalar to vanish. On U_b, N1 != 0, so M_p/p = 0 and both rows vanish (hand,
on 187 sec 4). The third row is the key: with per-sign scalars c_+, c_-, on
n^2 = l^2 it is n^2 [c_+(X+Yh)^2 + c_-(X-Yh)^2]/R^6 =
n^2 [(c_+ + c_-) R^2 + 2(c_+ - c_-) X Yh]/R^6 (`sign_dependent_scalars_break_the_collapse`).
So it has a pole of order 6 iff c_+ != c_-. Its scalars are not computed.

Why exact U_b is not a symmetry set. A time reversal composed with a reflection or a
half turn, fixing launch data with Y.V = 0, N2 = 0, needs l = 0 (I checked the two
cases by hand: the mirror must be perpendicular to P and to the binary velocity, which
forces P parallel to that velocity, so k.P = 0). So unlike Sigma of h77, there is no
symmetry that forces every order to tie. Also, equal weights collapse Y3^2 but not
Y3^4 (`quartic_shapes_are_not_radial_on_the_degenerate_set`). So higher rows can break
the tie in principle. Neither remark is a proof.

On c7/p: it is a residue of a sum of products of moments M_L1 M_L2 (L1+L2 = p) and
Legendre data, divided by p, like M_p/p. That is a Fermat-quotient-type number. Showing
it nonzero for infinitely many selected primes looks as hard as known open questions on
Wieferich primes (general knowledge, not a read source; nothing rests on it). That is
why I do not propose R7c as a route to a contradiction.

## 6. Gaps, as named sorries and hand steps

* **S1** `the_rows_assemble_into_one_analytic_identity` (join 6). The lift to one
  analytic identity in (t, T) for t-orders below 2l.
* **S2** `the_a_positive_rows_have_poles_of_order_at_most_three`. Shapes of the a = 1,
  budget-6 rows by the weight argument of 130 sec 2.
* **S3** `the_scalar_of_r7c_modulo_p`. c7/p mod p is unknown. Not needed for Prop. 7.
* **S4** `the_order_eight_rows_on_the_exact_degenerate_set`. The scalars c_+, c_- of the
  (2,0,0,+2) row, the shape of the (1,1,0,0,1,0,0) row, and the scalar of the
  (4,0,0,0) row. Exact U_b needs these.
* **H1** (hand) The moving-chart argument of 4.2: analyticity in (t, T) on a fixed
  domain, and the simple zero of R at the collision for nearby energies.
* **H2** (hand) The vanishing rules 2.1 and 2.2 rest on the ideal argument of 129 sec 3
  and the Legendre reduction mod p. These are read, not re-derived.
* **H3** (hand) M_p/p = 0 on U_b from 187 sec 4 (used only for difference 8).

## 7. What the program checks

* Polynomial identities: the orbit form of the order-six numerator; its frozen-weight
  form (8) with no X Yh term; the chart identities; X^2 - Yh^2 = 2 X^2 at a complex
  collision; X^2 - Yh^2 = 8 at u = +-i (as divisibility by 1+u^2); the signed sum for
  R7c; B0(R^-2) = -4 a u R^-4 by the product rule; (2u)^4 = 16 at u^2 = -1; the two
  collapse-breaking identities; the budget identity.
* The enumeration with the corrected rules. As checks against the notes it reproduces
  129 sec 4 (difference 5: one row, difference 6: two rows) and 130 sec 1 (a > 0,
  integer budgets 4 and 5: r = 2, L = p-a and r = 1, L = p-a with loss 1). New: at
  difference 7 exactly R7c; at difference 8 the four rows above; the a = 1, budget-6
  rows.
* The first pass's validation against the a > 0 table of 129 sec 7 (cost 3) is not
  redone here, as 187 uses the counting of 130 (cost 2 + lambda).

`uv run chemlean` reports "not finished (7 assertions, 17 theorems; resting 4 on sorry,
3 on assumptions)". `--sorries` lists S1 to S4. The three "assumptions" are the
`given` blocks (u-chart relation R = 1+u^2, the collision condition, the budget
definitions). I did not run ruff, pytest or `general_theorem.chem.py`.

## 8. Not claimed

* No contradiction on exact U_b, and no counterexample.
* Proposition 7 is a hand argument on joins 1 to 7 and on S1, S2.
* The sequence form needs the descent of 129 sec 6 to accept the extra adjoined
  reciprocal and s^(1/d). I read that it does (130 sec 4), but did not check it.
