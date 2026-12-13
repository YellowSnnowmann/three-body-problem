# H772: disjoint zero-pole comparison

Leaf `r2-g6b-h772-disjoint-zero-pole-comparison` (serves G6b-apsidal, H772; kind computation).
Program: [r2-g6b-h772-disjoint-zero-pole-comparison.chem.py](r2-g6b-h772-disjoint-zero-pole-comparison.chem.py).

**Status: proved-conditional.** The hand proof below is complete. The program shows every
identity it uses (18 theorems, 4 resting on assumptions) but leaves two elementary steps as
named sorries (S1, S2, below). `uv run chemlean --sorries` lists exactly those two.

## Joins by reading, and sources

Joins that no program checks:

1. **Evaluation at a zero.** Identities in the program are polynomial identities in unknowns.
   Their value at a zero z of G is read from them (G(z) = 0 kills the terms that contain G).
2. **Cleared form (S1).** S = 0 in K(u) gives P = S R^3 G^3 F^3 = 0 in K[u]. From G Q = 0 and
   G a nonzero polynomial, Q = 0 (K[u] is a domain).
3. **Degree bound (S2).** The degrees of the cleared numerators are read from the displayed
   factors. A polynomial of degree at most 18 with Taylor coefficients 0..18 zero is zero.
4. **Zeros exist.** G has degree 2 since A is not zero, so it has a zero z in an algebraic
   closure of K. Same for F.
5. **Fields.** x != 0 and x y = 0 give y = 0. The quotient rule (R/G)' = (R'G - RG')/G^2 and
   the chart rule du/dT = a/R are used as in the h771 leaf.
6. **From the real data to the hypotheses.** Section 5 uses the Fourier vectors of
   note 129 as the h771 leaf does (join 1 there). That the arc of note 187 gives the five
   functions with these exact scalar multipliers is note 187, read, not re-derived.

Sources. Note 187 sections 2 and 3: **read**. The h771 pole-order table (leaf): **read**
(its md; its program was not re-run). Notes 128, 129, 130, 181, 186: **not read** here.
Nothing rests on them in this lemma. No outside paper is used. The CAS check in section 6
is a float-free exact rational run (sympy) and is evidence only, not part of the proof.

## 1. What note 187 section 3 says, and what is true

Note 187 says: the active functions have cubic then double poles at the zeros of G, then F,
then at u = +-i, so they are independent modulo constants; hence a finite full-rank matrix
of Taylor derivatives at u = 0; rank persists at large primes.

That is true, with these corrections.

* **The needed hypothesis is A^2+J^2 != 0 and C^2+D^2 != 0.** The note states "none at
  u = +-i" and gives the discriminants. Indeed G(i) G(-i) = 4(A^2+J^2). Nothing about J
  alone is needed (G(i) = 2A + 2iJ).
* **Disjointness uses k = AD+JC != 0 and A != 0.** AF - CG = -2ku. A common zero gives
  u = 0, then G(0) = A = 0.
* **The common radial function must be fixed.** "At most cubic pole at +-i" is not enough:
  the function may have no pole at all. The lemma uses f0 = -2au/R^3 (it is
  a d(1/R)/du / R) whose pole at i is exactly cubic. For a general f0 = p/R^3, it is enough
  that p(i) != 0 or p(-i) != 0 and deg p <= 6 (the bound 18 below is unchanged).
* **The finite Taylor order is 18, and the field is the field of A, J, C, D, a.** The large
  prime statement needs no number-theory argument beyond p > 18. See section 4.

## 2. The lemma

Let K be a field of characteristic 0 or a prime p > 18 (so also p != 2), a, A, C nonzero in K,
J, D in K, with

* (H1) A^2+J^2 != 0 and C^2+D^2 != 0,
* (H2) k = AD+JC != 0.

Put R = 1+u^2, G = A(1-u^2)+2Ju, F = C(1-u^2)-2Du, and in K(u)

    f0 = -2au/R^3,   f1 = (a/R)(R/G)',   f2 = -(a/R)(R/F)',
    f3 = R^2/G^3,    f4 = R^2/F^3.

**Lemma.** (a) 1, f0, f1, f2, f3, f4 are linearly independent over K.
(b) Every f_i is regular at 0, and the 18 x 5 matrix M with M[m,i] = f_i^(m)(0), m = 1..18,
has rank 5. Equivalently the Taylor derivatives of positive order, up to 18, of the five
functions are independent: the span has a full-rank finite matrix modulo constants.

## 3. Proof of (a)

**Step 0, the facts at zeros.** Let z be a zero of G (in the closure of K).

* z != +-i, since R(z) != 0: Bezout, 2(A^2+J^2) = R (2J^2 - A(Ju-A)) - (Ju-A) G.
* The zero is simple: G'^2 + 4AG = 4(A^2+J^2), so G'(z)^2 = 4(A^2+J^2) != 0.
* F(z) != 0: 2ku = CG - AF and k(1-u^2) = DG + JF. If F(z) = 0 then kz = 0, so z = 0 by (H2),
  then k = k(1-z^2) = 0, a contradiction. (Same as: G(0) = A is not zero.)

The same for a zero w of F: R(w) != 0 from 2(C^2+D^2) = (C+Du)(F+CR) + 2D^2 R, F'(w)^2 =
4(C^2+D^2) != 0, G(w) != 0. All in the program.

**Step 1, clear denominators.** Let c, c0..c4 in K with c + sum c_i f_i = 0. Multiply by
R^3 G^3 F^3. With W_G = R'G - RG' = 2Ju^2 + 4Au - 2J and W_F = R'F - RF' = -2Du^2 + 4Cu + 2D
(program), this is the polynomial identity P = 0:

    P = c R^3G^3F^3 + c0(-2au)G^3F^3 + c1 a W_G R^2 G F^3 - c2 a W_F R^2 F G^3
        + c3 R^5 F^3 + c4 R^5 G^3.

**Step 2, cubic pole at G.** Exactly, P = c3 R^5 F^3 + G Q3 (program: `step_G_split_of_P`).
At z, P(z) = 0 gives c3 R(z)^5 F(z)^3 = 0, so c3 = 0.

**Step 3, double pole at G.** Now P = G Q3 = 0, so Q3 = 0 as a polynomial (join 2).
Exactly Q3 = c1 a W_G R^2 F^3 + G^2(...) (program). At z, W_G = 2zG - RG' = -R G'(z), so
0 = Q3(z) = -c1 a R(z)^3 G'(z) F(z)^3. All factors but c1 are nonzero, so c1 = 0.

**Step 4, F.** With c3 = c1 = 0: P = c4 R^5 G^3 + F Q4 exactly. At a zero w of F, c4 = 0.
Then Q4 = 0 and Q4 = -c2 a W_F R^2 G^3 + F^2(...); at w, W_F = -R F'(w), so
0 = c2 a R(w)^3 F'(w) G(w)^3, so c2 = 0.

**Step 5, the poles at +-i and the constant.** Now P = G^3 F^3 (c R^3 - 2a c0 u), so
c R^3 = 2 a c0 u as polynomials. At u = 0: c = 0. At u = 1: 8c - 2a c0 = 0, so c0 = 0
(a != 0, char != 2). (At u = i this is the cubic pole of f0; the evaluation at 0 and 1 avoids
the complex number.) QED (a).

Each step used only: nonzero values read in Step 0, and field cancellation. Nothing uses
characteristic 0 other than 2 != 0 and the fact that the zeros exist in the closure.

## 4. Proof of (b): the Taylor order and the field

Regularity: R(0) = 1, G(0) = A, F(0) = C, all nonzero, so the f_i are power series in K[[u]].

**Degree bound.** D = R^3G^3F^3 has degree 18. The cleared numerators have degree
13 (f0, since -2au G^3F^3 has degree 1+12), 14 (f1: W_G has degree 2 since the u^3 terms of
2uG and RG' cancel; the product has degree at most 2+4+2+6 = 14, checked with sympy), 14 (f2), 16 (f3: R^5 F^3), 16
(f4), 18 (the constant). So for any c, c_i, the polynomial P (defined as in step 1) has degree
at most 18 (join 3).

**Kernel.** Suppose sum_i c_i f_i^(m)(0) = 0 for m = 1..18. Put c = -sum c_i f_i(0). Then the
series S = c + sum c_i f_i has all Taylor coefficients 0..18 equal to zero (the coefficient is
f^(m)(0)/m!, and m! is a unit for m <= 18 < p). Then P = S D has degree at most 18 and is
divisible by u^19, so P = 0, so S = 0 in K(u). By (a), all c_i = 0. So M has trivial kernel,
rank 5. QED (b).

**Field and large primes.** Let L be the field generated over Q by A, J, C, D, a (algebraic
numbers in the application). The entries of M lie in L, since f_i^(m)(0) is a polynomial in
A, J, C, D, a, 1/A, 1/C. Rank 5 holds over L (and over any characteristic 0 field where the
hypotheses hold). For a prime ideal q of the ring generated by A, J, C, D, a, 1/(aACk(A^2+J^2)
(C^2+D^2)) over Z[1/2], the same hypotheses hold in the residue field; if the residue
characteristic is p > 18, the lemma gives rank 5 there as well, with no "rank persists
because a minor is a unit" argument needed. If the ring is an order in a number field (the application: A, J, C, D, a algebraic), all but finitely many primes q satisfy this. For a ring of higher dimension that count is false, but the condition p > 18 and the six nonvanishing conditions still suffice.
So the rank persists at all sufficiently large primes, in fact at all q over p > 18 where
a, A, C, k, A^2+J^2, C^2+D^2 do not vanish mod q.

## 5. The real instance of note 187 (join 6)

Let N, P be real orthonormal, k the unit normal, n = k.N, l = k.P, with A = (N1 - iN2)/2,
J = (P1 - iP2)/2, C = conj A, D = conj J (the vectors g = (1, -+i, 0)/2 in the binary frame).
Then, under nl != 0 (program in h771; re-derived by hand here):

* AD+JC = (N1P1 + N2P2)/2 = -nl/2 (from N.P = 0): H2.
* l != 0 gives n^2 < 1 so (N1, N2) != 0 and A != 0, C = conj A != 0.
* A^2+J^2 = 0 would force N1 - iN2 = +-i(P1 - iP2), so N1 = e P2, N2 = -e P1 (e = +-1) and then
  N.P = N3 P3 = nl = 0. So H1 holds under nl != 0. The same for C^2+D^2 (conjugate).

So the hypotheses of the lemma are exactly the geometric hypotheses nl != 0 on the launch.
n^2 - l^2 is not used in H772 (it enters H773).

## 6. Evidence (not proof)

Exact rational run with sympy at four random rational parameter tuples (A,J,C,D,a), orders
1..18: rank 5 each time, and the first five orders (m = 1..5) already gave a nonsingular 5 x 5
matrix at each. So the bound 18 is not sharp for a generic point. A generic 5 x 5 minor on
orders 1..5 may still vanish on a proper subvariety of the allowed parameters, and was not
studied. Do not use order 5 without that. The script is not kept in the repo.

## 7. What is left for the note 187 argument

The lemma settles only the algebra in section 3 of note 187. Left open and by hand there:

1. That the lifted row equations of note 181 section 5 give exactly the five functions with
   an unknown constant (and the merged radial column), and that "at least one of the first
   two rows occurs with a scalar that is nonzero at large primes". The lemma then says all
   scalars of rows one and two vanish (c1..c4 = 0), contradicting this.
2. The sign of the F row is a convention (as in h771); the lemma holds for either sign
   (replace c2 by -c2).
3. The combination of the two signed radial columns into one (the h771 `c+ - c-` point) is
   assumed in the lemma, not proved.

## 8. Program notes

`uv run chemlean r2-g6b-h772-disjoint-zero-pole-comparison.chem.py`: 18 theorems, resting
2 on sorry, 4 on assumptions. The "assumptions" are `given(...)` blocks with examples.
`--sorries` lists S1 (clearing and polynomial cancellation) and S2 (degree bound and Taylor
kernel). Both are in the hand proof above (steps 1 and 4). I did not run ruff or the full tests.
