# r2: phase convention, N1 and N2, and the pole coefficients (G6b)

Status: **proved-conditional**. Every algebraic step is shown, and
[the program](r2-g6b-phase-convention-N1-N2.chem.py) checks the
polynomial parts (10 theorems, no `sorry`). What is left are the
three read joins below. The statement as given is well posed, with
two small corrections in section 6.

## Joins made by reading, and sources

Nothing here is checked by a program.

1. **Axes and phase.** The binary axes at launch are e1 = q,
   e2 = u, e3 = k = e1 x e2, with q = (1,0,0) and u = (0,1,0) at
   launch (note 130, eq (1), and the parabolic chart of note 128).
   So the launch phase is zero. Note 130 section 2 fixes
   g_sigma = (1, -sigma i, 0)/2 and the position r(theta) =
   (cos theta, sin theta, 0) = g_+ e^(i theta) + g_- e^(-i theta).
   Read: note 130 sections 1 to 2 only skimmed. Nothing here rests on
   the rest of 130.
2. **Outer curve.** In the parabolic chart, Y(u) = N(1-u^2) + 2uP,
   with |Y| = R = 1+u^2. Note 187 sec 2 says the two signs of time
   are the parameters u and -u, so G(u) = Y(u).g_+ and
   F(u) = Y(-u).g_- = C(1-u^2) - 2uD (not Y(u).g_-, which would
   have +2uD and break AF - CG = nl u; the lemma uses F as stated in
   note 187). Also the
   unperturbed term of note 129 eq (4) uses Y_3 = n(1-u^2)+2lu,
   weights e.g_sigma with e = N at launch. Read: note 187
   sections 2 and 4 (read), note 129 eq (4) (quoted from 187 and
   the lines near it, not re-derived), note 128 eq (6) (not opened).
3. **Frame facts.** N and P are real unit vectors, N.P = 0 (this is
   Y.V = 0 at launch), n = k.N, l = k.P, and the dot product
   is the plain bilinear one, with no conjugation, as note 187 uses
   (A = N.g_+).

Given these three, sections 1 to 5 are a full proof.

## 1. Setup

Components in the axes e1, e2, e3: N = (N1, N2, n), P = (P1, P2, l),
all real. Put

    A = N.g_+ = (N1 - i N2)/2,    C = N.g_- = (N1 + i N2)/2,
    J = P.g_+ = (P1 - i P2)/2,    D = P.g_- = (P1 + i P2)/2.

The first claim is immediate: A = (N1 - i N2)/2 and
C = (N1 + i N2)/2. Since N1, N2 are real, **C = conj(A)** and
**D = conj(J)**. Also N1^2 + N2^2 = 1 - n^2 and
P1^2 + P2^2 = 1 - l^2.

## 2. AD + JC = -nl/2

    A D = [(N1 - i N2)(P1 + i P2)]/4
        = [N1P1 + N2P2 + i(N1P2 - N2P1)]/4,
    J C = [(P1 - i P2)(N1 + i N2)]/4
        = [N1P1 + N2P2 - i(N1P2 - N2P1)]/4.

The imaginary parts cancel, so

    AD + JC = (N1P1 + N2P2)/2.

From N.P = N1P1 + N2P2 + nl = 0 we get N1P1 + N2P2 = -nl, so
**AD + JC = -nl/2**, with the stated normalisation (the factor 1/2
in each g_sigma enters the product as 1/4, and the sum of the two
equal real parts gives 2/4). Program: `cross_term_is_minus_nl_over_two`.

## 3. AF - CG = nl u, and no common zero

    G = A(1-u^2) + 2Ju,    F = C(1-u^2) - 2Du.

Expand: AF = AC(1-u^2) - 2ADu and CG = AC(1-u^2) + 2CJu. The
terms in AC(1-u^2) cancel, so

    AF - CG = -2u(AD + JC) = nl u.

This is a polynomial identity, with no relation used before the last
step (`cross_multiplication_identity`, then
`cross_multiplication_gives_nl_u`).

The same expansion gives DG + JF = (AD+JC)(1-u^2) = -nl(1-u^2)/2
(`common_zero_equations_are_nl_times_u_and_one_minus_u_squared`).
If G(u) = F(u) = 0 for some complex u, then nl u = 0 and
nl(1-u^2) = 0. With nl nonzero, u = 0 and u^2 = 1. These
contradict each other. So G and F have **no common zero**, as note 187
says. (Also G, F do not both vanish identically in the pair
(1-u^2, u), since the 2 x 2 determinant of that linear system is
-2(AD + JC) = nl.)

## 4. Roots of G and F, and the points u = +-i

G = -A u^2 + 2J u + A, so its discriminant is 4(A^2 + J^2).
F = -C u^2 - 2D u + C has discriminant 4(C^2 + D^2). Note 187
says these are "nonzero by the squared sum of the projections". That
phrase is loose. The exact statement is below.

Let s = N1P2 - N2P1 = (N x P).k. Then

    4|A + iJ|^2 = (N1 + P2)^2 + (P1 - N2)^2 = (1+s)^2,
    4|A - iJ|^2 = (N1 - P2)^2 + (P1 + N2)^2 = (1-s)^2.

Proof of the first: expanding gives (N1^2+N2^2) + (P1^2+P2^2) + 2s
= (1-n^2) + (1-l^2) + 2s. The Lagrange identity
s^2 + (N1P1+N2P2)^2 = (N1^2+N2^2)(P1^2+P2^2) gives
s^2 = (1-n^2)(1-l^2) - n^2 l^2 = 1 - n^2 - l^2. So the sum is
1 + s^2 + 2s = (1+s)^2. The second is the same with s -> -s
(`discriminant_modulus_squared_is_n2_plus_l2`).

Hence |A^2 + J^2| = |A+iJ| |A-iJ| = (1-s^2)/4 = (n^2+l^2)/4. So the
discriminant of G has modulus n^2 + l^2, and the same for F (use
C = conj A, D = conj J, so C + iD = conj(A - iJ)). Both are
nonzero when (n,l) != (0,0), which holds under the lower bound on
|nl|. The two zeros of each quadratic are simple.

Values at the points: G(i) = 2(A + iJ), G(-i) = 2(A - iJ),
F(i) = 2(C - iD) = 2 conj(A + iJ), F(-i) = 2 conj(A - iJ). By the above
these vanish only if s = -+1, that is n = l = 0. So **G and F have no
zero at u = +-i** under the hypothesis. A, C are nonzero because
|A|^2 = (N1^2+N2^2)/4 = (1-n^2)/4 > 0, as l^2 <= 1-n^2 and l != 0.

## 5. The pole coefficients

The fixed term of note 129 (4) in note 187 section 4 is

    [A p(u)^2 + C m(u)^2] / R^5,
    p = n(1-u^2) + 2lu,   m = n(1-u^2) - 2lu.

At u = i: 1-u^2 = 2, so p = 2(n + il) and m = 2(n - il). Then

    A p^2 + C m^2 = 4[(n+il)^2 A + (n-il)^2 C].

At u = -i: 1-u^2 = 2, p = 2(n - il), m = 2(n + il), so

    A p^2 + C m^2 = 4[(n-il)^2 A + (n+il)^2 C].

(The program checks both with u = e i, e = +-1, as real and
imaginary parts: `pole_numerator_at_plus_or_minus_i`.) R^5 has a
pole of order five at each point, so these are the leading
coefficients.

**Determinant.** The coefficient matrix on (A, C) is
[[a^2, abar^2],[abar^2, a^2]] with a = n + il. Its determinant is
a^4 - abar^4 = (a^2 - abar^2)(a^2 + abar^2) = (4inl)(2(n^2 - l^2))
= **8i nl (n^2 - l^2)** (`determinant_of_the_pole_system`). Nonzero by
the hypothesis, so A = C = 0 is the only common solution. And
A = C = 0 is excluded since A != 0.

**A sharper form using C = conj(A).** Because n, l are real,
(n - il)^2 = conj((n+il)^2). So

    (n+il)^2 A + (n-il)^2 C = 2 Re[(n+il)^2 A]    (real),
    (n-il)^2 A + (n+il)^2 C = 2 Re[(n-il)^2 A]    (real).

Write A = a + ib, x = n^2 - l^2, y = 2nl. The two coefficients are
2(xa - yb) and 2(xa + yb). Both vanish iff xa = 0 and yb = 0
(`both_pole_coefficients_vanish_only_at_zero...`, hypotheses x != 0, y != 0), that is
a = b = 0 when x and y are nonzero. So the condition "avoid the
fifth-order pole at both points" is a pair of real linear
conditions on the vector (N1, N2), which has only the zero
solution. Each single condition alone is a real line in the (N1,N2)
plane, that is codimension one in the direction of the horizontal
part of N, and requires arg A to take one of two fixed values mod pi.
Only the pair is empty. I did not see the definition of U_b, so I do
not claim which set it is; the algebra says each single pole condition is a
real line in the (N1,N2) plane and the pair is empty while
nl(n^2 - l^2) != 0. If that determinant vanishes, the pair has a real
solution line.

## 6. Convention sensitivity, and corrections

- **Sign of sigma in g_sigma.** If g_sigma = (1, +sigma i, 0)/2 were
  used, A <-> C and J <-> D swap, AD + JC is unchanged, and the two
  pole equations of section 5 swap. The set of conditions is
  unchanged.
- **Sign of P (time direction).** l -> -l swaps (n+il) and (n-il),
  so again the two pole equations swap. u -> -u in Y(u) gives the same.
- **Sign of N.** n -> -n and A, C -> -A, -C turn each pole coefficient
  into minus the other, so the set of vanishing conditions is the same.
- **Rotating the axes by phi** (launch phase not zero): N1 + iN2
  -> e^(-i phi)(N1 + iN2), so A -> e^(i phi)A and C -> e^(-i phi)C,
  with n, l unchanged. The two pole coefficients change only through
  arg A. |A|, |C|, n, l, s, the determinant and AD + JC do not change.
  So nonvanishing of the pair does not depend on the phase. Only
  the single-coefficient line of section 5 moves with phi.
- **Correction 1.** In note 187 section 2 the nonvanishing of the
  discriminants is credited to "the squared sum of the projections".
  The correct reason is section 4: |disc| = n^2 + l^2 times constant,
  which uses N.P = 0. It is the same hypothesis, not a stronger one.
- **Correction 2.** "Pole coefficients ... are 4[(n+il)^2 A + (n-il)^2 C]"
  holds for the unperturbed term as written in note 187 section 4
  with weights A, C. Whether that term with Y_3 = n(1-u^2)+2lu is
  exactly note 129 (4) is join 2 (not re-derived here).

## 7. What is shown, what is not

Shown (from joins 1 to 3): C = conj A with A = (N1 - iN2)/2;
AD + JC = -nl/2; AF - CG = nl u; no common zero of G, F; simple
zeros and none at +-i; the two pole coefficients; their determinant
8i nl(n^2 - l^2); invariance under sign and phase conventions.

Not shown: that the axes and g_sigma of join 1 are the ones in note
130 section 2 beyond a skim; that Y(u) of join 2 is the right outer
curve and that the weights are A, C (note 187 reading); the dynamics.
No float run was used.

Checks: `uv run chemlean three_bodies/leaves/r2-g6b-phase-convention-N1-N2.chem.py`
and `--sorries` on it both pass, with no `sorry`.
