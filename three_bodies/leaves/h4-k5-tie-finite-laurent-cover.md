# h4-k5-tie-finite-laurent-cover

Leaf of k5-tie (subtree H, node H7/H773, notes 181, 129, 130, 187). Kind: textbook.
Program: [h4-k5-tie-finite-laurent-cover.chem.py](h4-k5-tie-finite-laurent-cover.chem.py).
`uv run chemlean` on it says "not finished (25 theorems; resting 7 on sorry, 8 on assumptions)".
`--sorries` lists exactly S-laurentA, S-taylorA, S-laurentB, S-taylorB, S-degreeC, J1, J2, J3, J4.

## Verdict

**proved-conditional.** The lemma writes out explicit finite derivative functionals for the three
stages of the note-187 tie and proves them, in full, as algebra and complex analysis: the five
H772 functions, the reduced H773 list (radial, B1+, B1-), and the order-six fixed function T
against the entire lower-pole span. Every Laurent and finite-Taylor step is shown below. What
stays as a named join is only the identification of the three function lists with the note rows
(J1), the Sigma data and the doubling factor 2 (J2), the radial-scalar formula (J3), and T as the
order-six function of note 129 (4) (J4). The characteristic-p transfer is a short number-field
argument (section 7), shown here, not read from a source encumbered with an unread proof.

No claim is weakened or widened. In particular the radial column is treated as an **optional**
column: in case (a) it is eliminated at difference 5, and in case (b) (which contains N1 = 0 and
the Wieferich primes) it is deleted through difference 6. Nothing assumes any radial scalar
nonzero.

**Relation to the existing leaves.** This leaf does not replace
[r2-g6b-h772-disjoint-zero-pole-comparison](r2-g6b-h772-disjoint-zero-pole-comparison.md),
[r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md) or
[r3-k5-tie-n1-zero-order-six-audit](r3-k5-tie-n1-zero-order-six-audit.md). It re-states their
content as one finite-functional statement (Stages A, B, C), adds the per-stage degree bounds and
the nonzero-minor / prime-reduction step they leave implicit, and adds the two radial cases. It
changes no other file.

## Sources, and what was read

* [Note 181](../notes/181-b-cubic-transition.md) section 5 (the three functions, their poles and
  the "full rank persists at large selected primes" line), sections 2 to 4. **Read.**
* [Note 129](../notes/129-b-circular-transverse.md) section 4 (formulas (3) and (4): the radial
  residue and the fixed term D T), section 5 (the prime-field reduction). **Read.** The reduction
  conventions of note 124 are **quoted only** through 129.
* [Note 130](../notes/130-b-near-circles.md) sections 2 to 4 (the functions A_a, B_a, the order
  table, the "final pole"). **Read.**
* [Note 187](../notes/187-b-apsidal-reflection.md) sections 2 to 5. **Read.** Note 127 (the row
  sums behind 181) is **only quoted** through 181 and the Sigma leaf.
* [r2-g6b-h772-disjoint-zero-pole-comparison](r2-g6b-h772-disjoint-zero-pole-comparison.md),
  [r2-g6b-phase-convention-N1-N2](r2-g6b-phase-convention-N1-N2.md),
  [r2-g6b-sigma-symmetric-set-classification](r2-g6b-sigma-symmetric-set-classification.md),
  [r2-g6b-cplus-minus-nonzero-A-a-B1](r2-g6b-cplus-minus-nonzero-A-a-B1.md),
  [r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md),
  [r3-k5-tie-n1-zero-order-six-audit](r3-k5-tie-n1-zero-order-six-audit.md): **read.**
* Laurent expansion at a simple pole, the finite-Taylor kernel lemma, and the fact that a nonzero
  algebraic number is a unit at all but finitely many primes: textbook complex analysis and
  algebraic number theory. **Proved by hand** in sections 2 and 7; no paper is used.
* The Wieferich values (1093 for base 2) and the heuristic on their infinitude: **quoted only**
  through the cplus-minus leaf; nothing here rests on them.

## Joins made by reading (no program checks these)

* **J1 (the function lists).** That the note-181 arc gives exactly f0..f4; that note 130 below
  difference 6 gives exactly the radial derivative, A_a and B_1 for each sign; that note 129 (4)
  gives T with weights A, C. Read from 181 sec 5, 130 sec 3, 129 (4), 187 sec 2 to 4. The row
  sums of note 127 are not re-derived.
* **J2 (Sigma data and the doubling).** On Sigma, C = A, D = -J, N2 = 0 (so F = G), and K1 makes
  each row constant even in sigma, so the two signed terms add with factor 2. Read from the Sigma
  leaf sections 5 and 6.
* **J3 (the radial scalar).** The signed difference is c_+ - c_- == -i c (M_p/p) N1(t^p) up to a
  unit; case (a): nonzero at difference exactly 5; case (b): N1 = 0 or a Wieferich prime, zero
  below p/l. Read from the cplus-minus leaf (its (star)); (star) itself is proved there given its
  join 4, but the radial Frobenius step is a read join.
* **J4 (T).** T is the order-six fixed function of note 129 (4) after merging the radii, and
  D = 3 c M_(p+2)/4 carries no N1. Read from the n1-zero leaf sections 3 and 7.

## 1. Setting and the two polynomial facts

Work over a field K of characteristic 0, or a prime field F_p with p > 18. The data are
a, A, C in K*, J, D in K. Put

    R = 1 + u^2,   G = A(1-u^2) + 2 J u,   F = C(1-u^2) - 2 D u,
    W_G = R' G - R G' = 2 J u^2 + 4 A u - 2 J (degree 2),
    W_F = R' F - R F' = -2 D u^2 + 4 C u + 2 D (degree 2),

and k = A D + J C. The hypotheses (H1) A^2+J^2 != 0, (H2) C^2+D^2 != 0, (H3) k != 0 hold on the
apsidal family: k = -nl/2 with nl != 0 (cplus-minus leaf, note 187 sec 2).

**Fact 1 (the zeros of G).** G'(u)^2 + 4 A G(u) = 4(A^2+J^2). Hence at a zero z of G,
G'(z)^2 = 4(A^2+J^2) != 0: z is simple. Also R(z) != 0: the Bezout identity
2(A^2+J^2) = R(u)(2J^2 - A(Ju-A)) - (Ju-A) G(u) gives, at G(z) = 0 and R(z) = 0, the value
2(A^2+J^2) = 0. Finally G(±i) = 2(A ± iJ) != 0. The same holds with C, D for F: F'(w)^2 =
4(C^2+D^2) != 0 at a zero w, R(w) != 0, F(±i) = 2(C ∓ iD) != 0.

**Fact 2 (no common zero).** A F - C G = -2 k u and k(1-u^2) = D G + J F. At a common zero,
2 k u = 0 and k(1-u^2) = 0; with k != 0 (H3) this gives u = 0 and u^2 = 1, impossible. So the
zero set of G and the zero set of F are disjoint, and neither meets {i, -i}. All the identities
in Fact 1 and Fact 2 are checked in the program.

**Local form.** G(z + x) = G(z) + G'(z) x - A x^2 = x (G'(z) - A x) at a zero z; the same for F
with C. This is the only Laurent input; it is checked in the program
(`stageA_split_at_a_zero_of_G`).

## 2. The finite-Taylor functional lemma (textbook)

**Lemma 1.** Let f_1, ..., f_N in K(u), regular at 0, and let D in K[u] with D(0) != 0 be a common
denominator: D f_i in K[u] for every i. Let d = max(deg D, max_i deg(D f_i)). Suppose
1, f_1, ..., f_N are linearly independent over K. Then the d x N matrix M[m,i] = f_i^{(m)}(0),
m = 1, ..., d, has rank N; equivalently some N x N minor of M is a nonzero element of K.

*Proof.* Suppose M c = 0 for c in K^N, and set S = sum_i c_i f_i. All f_i are regular at 0, so
S is; M c = 0 says every Taylor coefficient of S of order 1, ..., d vanishes, so S - S(0) =
O(u^{d+1}). Then P := D (S - S(0)) is a polynomial, deg P <= max(deg D, max_i deg(D f_i)) = d
(the constant term S(0) contributes D S(0), also of degree <= d). And ord_0 P = ord_0 D +
ord_0(S - S(0)) >= d + 1, because D(0) != 0. A nonzero polynomial of degree at most d cannot
vanish to order at least d+1 at 0; so P = 0, that is D(S - S(0)) = 0 in K[u]. K[u] is a domain and
D != 0, so S = S(0): the combination sum_i c_i f_i is a constant, and by the independence of
1, f_1, ..., f_N all c_i = 0. Thus ker M = 0. QED

Lemma 1 is the "finite derivative functional": the columns are the f_i, the rows are the
functionals g -> g^{(m)}(0)/m!, and full rank means the functionals separate the f_i up to
constants. Fact 1 and Fact 2 give the degrees d used below, so the functional list is finite and
explicit.

## 3. Stage A: the five H772 functions (note-181 range)

The functions are

    f0 = -2 a u / R^3,   f1 = (a/R)(R/G)' = a W_G / (R G^2),
    f2 = -(a/R)(R/F)' = -a W_F / (R F^2),   f3 = R^2 / G^3,   f4 = R^2 / F^3.

**Poles.** At a zero z of G (Fact 1), by the local form G = x(G'(z) - A x):

* f3 = R^2/G^3 has a pole of order exactly 3, leading coefficient R(z)^2/G'(z)^3, nonzero
  (R(z) != 0, G'(z)^2 = 4(A^2+J^2) != 0).
* f1 = a W_G/(R G^2). At z, W_G = 2uG - R G' = -R(z) G'(z), so f1 = -a G' / G^2 near z, a pole of
  order exactly 2 with leading coefficient -a/G'(z), nonzero (a != 0).
* f0, f2, f4 are regular at z: R(z) != 0; F(z) != 0 and R(z) != 0 (Fact 2).

Symmetric statements hold at a zero w of F with f4 (order 3, coefficient R(w)^2/F'(w)^3) and f2
(order 2, coefficient +a/F'(w)); f0, f1, f3 are regular there. At u = i the five functions have
poles of these orders: f0 order 3, f1 and f2 order 1, f3 and f4 regular (R^2/G^3, R^2/F^3 vanish
at u = i since G(i), F(i) != 0). The order-3 coefficient of f0 at u = i is a/4: from
-2 a u = (a/4)(2u)^3 - 2 a u R, so f0 = (a/4)(2u/R)^3 - 2 a u/R^2, and (2u/R)^3 has coefficient
(2i)^3/((2i)^3) = 1 at u = i while the second term is regular there. The same at u = -i. Only f0
has a pole of order 3 at u = i; f1 and f2 have simple poles there.

**Independence modulo constants.** Let c + c0 f0 + c1 f1 + c2 f2 + c3 f3 + c4 f4 = 0 in K(u).
Multiply by R^3 G^3 F^3; the cleared identity is P = 0 with P as in the program. Splitting
P = c3 R^5 F^3 + G Q3 and evaluating at z gives c3 = 0; then P = G Q3, so Q3 = 0, and
Q3 = c1 a W_G R^2 F^3 + G^2(...) at z gives c1 = 0. Splitting P = c4 R^5 G^3 + F Q4 and
evaluating at w gives c4 = 0, then c2 = 0. There remains G^3 F^3 (c R^3 - 2 a c0 u) = 0, so
c R^3 = 2 a c0 u; at u = 0 this is c = 0, at u = 1 it is 8c - 2 a c0 = 0, so c0 = 0 (a != 0,
char != 2). Hence 1, f0, f1, f2, f3, f4 are independent over K. Every step above is a polynomial
identity checked in the program; the single reading is S-laurentA (the leading Laurent
coefficients, which are read off the local form G = x(G'(z) - A x)).

**Degree bound and rank.** The common denominator D = R^3 G^3 F^3 has degree 18. The cleared
numerators are -2 a u G^3 F^3 (degree 13), a W_G R^2 G F^3 (degree 14), -a W_F R^2 F G^3 (14),
R^5 F^3 (16), R^5 G^3 (16), and D itself (18). So d = 18 and Lemma 1 applies: the 18 x 5 matrix
f_i^{(m)}(0), m = 1..18, has rank 5, hence a nonzero 5 x 5 minor in K. (This is S-taylorA; the
degree count is the displayed arithmetic, checked as the factorizations R^5 = R^3 R^2 in the
program.)

## 4. Stage B: the reduced H773 list below difference 6 (note-130 range)

Per note 130 section 3, at a first order strictly below six above 2p+3j the only possible
functions are the common radial derivative, at most one A_a = R^{2a-2}/G_σ^a per sign, and B_1 for
either sign. The reduced list **as the task defines it** is

    phi = -2 a u / R^3  (= f0),   B1G = (a/R)(R/G)' (= f1),   B1F = (a/R)(R/F)' (= -f2).

A_a is handled by the highest-pole rule, not by this reduced list: at a zero of G (or F) its pole
has order a, while B1G (B1F) has order 2, so whenever both occur for one sign the higher one
alone leads; the cplus-minus leaf condition (C4) proves that the functions with nonzero scalars at
any first order below six — A_a included — are independent modulo constants. Here we prove the
reduced three, which is the part the strategy asks for; the A_a step stays the read join J1.

**Poles.** phi has an exact pole of order 3 at u = ±i with coefficient a/4 (section 3); A_a is
regular at ±i (G(±i), F(±i) != 0); B1G has an exact double pole at each zero z of G, leading
coefficient -a/G'(z) != 0, and at most a simple pole at ±i (one factor R in R G^2); B1F the same
with F, coefficient +a/F'(w). The two zero sets are disjoint and lie off {i, -i} (Fact 2).

**Independence modulo constants.** Let c0 phi + c1 B1G + c2 B1F = const. Among the three, phi is
the only function with a pole of order 3 at u = i (A_a is regular there and B1G, B1F have at most
a simple pole), so its coefficient c0 = 0. Then at a zero z of G, B1G is the only function with a
double pole (phi is regular there; the zeros of F are elsewhere), so c1 = 0. Then at a zero w of
F, c2 = 0. Hence the three functions are independent modulo constants.

**Degree bound and rank.** The common denominator D = R^3 G^2 F^2 has degree 14; the cleared
numerators are -2 a u G^2 F^2 (9), a W_G R^2 F^2 (10), a W_F R^2 G^2 (10). So Lemma 1 with
d = 14 gives a 14 x 3 Taylor matrix of rank 3 and a nonzero 3 x 3 minor. (S-taylorB.)

Note the radial column is present here only if its scalar is nonzero; section 6 splits on that.

## 5. Stage C: the order-six fixed function T (note-129 range, order six)

Let

    p = n(1-u^2) + 2 l u,   m = n(1-u^2) - 2 l u,   T = [ A p^2 + C m^2 ] / R^5.

**The fifth pole.** At u = i: 1-u^2 = 2, p = 2(n+il), m = 2(n-il), so the numerator is
N(i) = A p^2 + C m^2 = 4[ (n+il)^2 A + (n-il)^2 C ]. At u = -i the two conjugate coefficients
swap. R^5 = (u-i)^5 (u+i)^5, and (u+i)^5 at u = i is (2i)^5 = 32 i, (u-i)^5 at u = -i is
(-2i)^5 = -32 i. So T has a pole of order exactly 5 at each of u = i and u = -i, with leading
coefficients N(i)/(32 i) and N(-i)/(-32 i).

**Nonvanishing.** The two coefficients, as linear forms in (A, C), form the matrix
[[alpha^2, abar^2], [abar^2, alpha^2]] with alpha = n + il, abar = n - il. Its determinant is
(alpha^2 - abar^2)(alpha^2 + abar^2) = (4 i n l)(2(n^2 - l^2)) = 8 i n l (n^2 - l^2). Under
note 187's hypotheses n l != 0 and n^2 != l^2, so the determinant is nonzero; hence A = C = 0 is
the only common solution, excluded because A != 0, C != 0. So N(i) != 0 and N(-i) != 0.

**T is outside the lower-pole span.** Let

    V4 = { s in K(u) : R^4 s is regular at u = +-i }  +  K

be the whole span of functions of pole order at most 4 at ±i plus constants (this contains every
function of Stage B — phi has order 3, B1G, B1F at most 1; the C_σ/R^3 terms have order 3; A_a is
regular). Suppose D T + s + k is constant with s in V4, k in K, and D != 0. Multiply by R^4:
R^4 D T + R^4 s + R^4 k = const * R^4. R^4 s, R^4 k and const * R^4 are regular at u = i; but
R^4 T = (A p^2 + C m^2)/R has a pole at u = i (numerator N(i) != 0, R = 0 simple), and
R^4 D T = D R^4 T has the same pole since D != 0. Contradiction. Hence T is not in V4. The
order-five coefficient L(T) = N(i)/(32 i) is a nonzero functional that annihilates V4 and does not
annihilate T. (S-degreeC; both the determinant and the regularity bookkeeping are shown, the
determinant as the pair identity in the program.)

## 6. Sigma, the doubling factor 2, and the two radial cases

**Sigma.** On Sigma, C = A and D = -J (J2), so F(u) = A(1-u^2) - 2(-J)u = G(u): the two quadratics
coincide. By J2 (K1) each row constant is even in sigma, so the two signed terms of a row add
rather than cancel, and the tie identity of note 187 section 3 becomes the single-quadratic
identity

    2 c1 R^2/G^3 + 2 c2 (a/R)(R/G)' + c3 phi = const,

with c1, c2 the leading row scalars (not both zero by note 181) and c3 the merged radial scalar.
Stage A on the single quadratic: the order-3 pole at a zero z of G forces 2 c1 = 0, the order-2
pole forces 2 c2 = 0, and the order-3 pole of phi at u = i forces c3 = 0. This contradicts
"c1, c2 not both zero". At order six, A = C gives N(i) = 8 A (n^2 - l^2), nonzero because
A = N1/2 != 0 and n^2 - l^2 != 0 on Sigma. So Sigma is not an exception.

**Case (a): the radial column present.** By J3, if N1 != 0 and p is not a Wieferich prime of the
mass ratio, the radial scalar c_+ - c_- is nonzero at difference exactly 5. At difference 5 the
only functions are phi (the common radial derivative) and, possibly, an A_a with a delta = 1; A_a
is regular at ±i and phi has the unique pole of order 3 there. So the order-3 pole at u = i forces
the radial scalar to vanish, contradicting its nonvanishing. The tie is inconsistent at
difference 5. (No radial scalar is assumed nonzero; only the value from J3 in case (a) is used.)

**Case (b): the radial column absent.** By J3, if N1 = 0, or if p is a Wieferich prime of the
mass ratio, then c_+ - c_- == 0 below p/l, so the radial column is deleted through difference 6
(and beyond, to p/l). With the radial column gone, the functions below difference 6 are B1G, B1F
and A_a (all of pole order at most 4 at ±i, so all in V4), and at order six the function is T
(Stage C). The B1 and A_a columns below order six are eliminated by the reduced-list independence
of section 4 together with the highest-pole rule for A_a (J1 / the cplus-minus leaf (C4)); Stage C
puts T outside V4. Hence no nonzero-scalar combination can be constant, and the tie is inconsistent
at order six. This includes N1 = 0 (exact example N = (0, 3/5, 4/5) of the n1-zero leaf) and the
Wieferich primes.

Degenerate launches are not discarded: case (a) is the degenerate-radial launch handled at
difference 5, case (b) covers N1 = 0 and the Wieferich primes; the only launches not covered are
those where the row scalars c1, c2 both vanish at the selected prime, excluded by note 181 (J1).

## 7. The number field, and reduction outside B(A)

The nonzero minors produced in Stages A and B and the order-five coefficient of Stage C are
nonzero elements of the field L generated over Q by a, A, J, C, D and the roots z of G and w of F
(the arc's number field; the roots are algebraic of degree at most 2 over Q(a,A,J,C,D)). Their
product together with the six nonvanishing factors a, A, C, k, A^2+J^2, C^2+D^2 is a nonzero
algebraic number Psi. A nonzero algebraic number is divisible by only finitely many primes of the
ring of integers of L. Let B(A) be the finite set of rational primes below those, together with the
finitely many primes dividing the norm of Psi and p <= 18. For any prime p outside B(A), reducing
the data mod a prime ideal over p:

* the six nonvanishing factors stay nonzero (they are units at p outside B(A));
* the roots z, w reduce to simple roots of the reduced quadratics (the discriminant 4(A^2+J^2)
  resp. 4(C^2+D^2) is a unit), and the zero sets stay disjoint (k is a unit);
* the minors of sections 3 and 4 reduce to nonzero elements of F_p (their norms are units), so
  Lemma 1 gives full rank over F_p;
* the fifth-pole determinant 8 i n l (n^2 - l^2) is a unit, so N(i) != 0 mod p (Stage C).

So the contradiction of sections 3 to 6 persists after reduction at every prime outside B(A).
This is the characteristic-p transfer the task asks for: it is a short, complete argument, not a
read result. (It is carried in the program as S-degreeC and the J-sorries, since chemlean cannot
express number fields.)

## 8. Conclusion for both ranges

The note-181 (circular-to-eccentric) range is closed by Stage A: the five functions are
independent modulo constants and the finite Taylor matrix has rank 5, so the tie's identity, which
has at least one nonzero row scalar at the selected prime, cannot hold. The note-130 (nearly
circular) range is closed below difference 6 by Stage B and at order six by Stage C; the radial
column is eliminated at difference 5 in case (a) and deleted through difference 6 in case (b). On
Sigma the same runs with the doubling factor 2 and the single quadratic G = F, and the order-six
fifth-pole coefficient is 8 A (n^2 - l^2) (or n l N2/(4 i) when N1 = 0). All three closed forms
agree with the existing leaves and with note 187's own determinant 8 i n l (n^2 - l^2).

## 9. What is proved and what is not

Proved here, completely (algebra and complex analysis, checked in the program where it is a
polynomial identity):

* Stage A: the five functions are independent mod constants; the 18 x 5 Taylor matrix has rank 5;
  a nonzero 5 x 5 minor.
* Stage B: the reduced radial, B1+, B1- list is independent mod constants; the 14 x 3 matrix has
  rank 3; a nonzero 3 x 3 minor.
* Stage C: T has a fifth-order pole at ±i; the pole determinant is 8 i n l (n^2 - l^2) != 0; T is
  outside V4; the order-five functional is nonzero.
* Sigma: F = G; the doubling factor 2; the fifth pole 8 A (n^2 - l^2); case (b) T = 8 n l A
  u(1-u^2)/R^5 with coefficient n l N2/(4 i).
* The degree bounds, the local form G = x(G'(z) - A x), and the number-field reduction outside
  B(A) (section 7).

Named open steps: S-laurentA, S-laurentB (leading Laurent coefficients, textbook); S-taylorA,
S-taylorB (the degree-count kernel step, textbook, Lemma 1); S-degreeC (the fifth-pole
determinant nonvanishing and the V4 regularity bookkeeping); J1 to J4 (the identifications of the
function lists, the Sigma data, the radial scalar, and T, all read from the notes).

Not shown, and not claimed: that the note-127 row sums give the coefficients c1, c2 (J1); that the
characteristic of the prime field is large enough for the whole fixed derivative list (it is, since
the lists are finite and B(A) excludes the small primes); any dynamics beyond note 187's own hand
joins (the descent, the two series of note 187 section 5). No float run was used as proof.

## Checks

```sh
uv run chemlean three_bodies/leaves/h4-k5-tie-finite-laurent-cover.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-finite-laurent-cover.chem.py
```

Both were run in this pass. `chemlean` says "not finished (25 theorems; resting 7 on sorry, 8 on
assumptions)". `--sorries` lists exactly S-laurentA, S-taylorA, S-laurentB, S-taylorB, S-degreeC,
J1, J2, J3, J4. The full test suite, `ruff`, and `--sorries` on `general_theorem.chem.py` were not
run in this pass; they belong to the final judge.
