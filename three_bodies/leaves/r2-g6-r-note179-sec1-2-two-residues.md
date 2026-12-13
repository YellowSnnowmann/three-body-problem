# r2-g6-r-note179-sec1-2-two-residues: audit of note 179, sections 1 and 2

**Status: proved-conditional.** Section 1 is correct as a statement, with two
repairs (below). Its proof is complete except for three quoted theorems
(Hasse, Frobenius on torsion, Chebotarev), whose proofs were not read.
Section 2 is correct where I could check it by hand; it rests on notes 127,
128, 177 (read only for the lines used) and on one join that note 124 does not
state (section 6 below). Files: this note and
`r2-g6-r-note179-sec1-2-two-residues.chem.py`.

## Joins by reading, and sources

Joins no program checks:

- J1. The character sum equals the coefficient of u^(p-1) (shown here, by hand).
- J2. Hasse, Frobenius on E[l], Chebotarev: quoted, named `sorry` in the program.
- J3. The density-zero count (shown here by hand, not in the program).
- J4. Equations (1), (2) and the identity (5) come from notes 127, 177, 128. I
  re-derived their normalisation (section 7), not their content.
- J5. span(a_+, a_-) is the inner plane (note 177 section 1). Read.
- J6. "The reduction works at every degree-one prime outside a finite set" is
  not in note 124, which gives only "infinitely many". Section 6.

Sources and status:

| Source | Status |
| --- | --- |
| Note 179 sections 1 and 2 | read, line by line |
| Note 127 formulas (1), (2) | read, header and section 1 only |
| Note 128 sections 1 to 5 | read, including the monodromy argument |
| Note 177 sections 1 to 3 | read for the lines on (1), (3) and g_sigma |
| Note 124 reduction paragraph | read |
| Sutherland 18.783 notes 8, thm 8.3 (Hasse) | statement read, proof unread |
| Sutherland 18.786 notes 22, cor 22.2 | statement read, proof unread |
| Sutherland 18.785 notes 28, thm 28.9 (Chebotarev) | statement read, proof unread |

I fetched the three PDFs and read the theorem statements. Thm 28.9 is for the
Dirichlet density, d(S) = #C/#G. Cor 22.2 says Frob_p in GL2(Z/m) is conjugate
to the Frobenius matrix, which has trace a and determinant q mod m (lecture 22,
text above thm 22.1).

Float runs: none. Every number below is exact integer arithmetic.

## 1. What is claimed

Let k be a number field with i in k. For a prime p of k of residue degree 1
(norm p), d = (p-1)/2, F(y) = sum_j binom(d,j)^2 y^j in F_p[y], A0 = F + 2yF',
S(xi) = 1 - A0(xi^2)/2, with xi in k and xi^2 not 0 or 1. Claim: for no two
fixed s0, s1 in k do S(xi) = s0 and S'(xi) = s1 hold (as reductions) at all
degree-one primes outside a finite set.

## 2. The elementary half, fully shown

**(a) binom(d,j) reduces as stated.** For j <= d < p, d = -1/2 mod p, so
binom(d,j) = (-1/2)(-3/2)...(-(2j-1)/2)/j! = (-1)^j binom(2j,j)/4^j. Hence F is
the F_p of note 127. Checked for p = 5..53 in the program.

**(b) F satisfies y(1-y)F'' + (1-2y)F' - F/4 = 0 over F_p.** The coefficient of
y^k is (k+1)^2 f_{k+1} - (k+1/2)^2 f_k. With f_k = binom(d,k)^2 the ratio is
f_{k+1}/f_k = ((d-k)/(k+1))^2 = ((k+1/2)/(k+1))^2 since d = -1/2. At k = d the
right side has (d+1/2)^2 = (p/2)^2 = 0 and f_{d+1} = 0, so the recurrence holds
for every k. Checked in the program.

**(c) The two identities of note 179.** Put A1 = A0' = 3F' + 2yF''. By (b)

    (1-y)A1 = 3(1-y)F' - 2(1-2y)F' + F/2 = (1+y)F' + F/2.

Then (1+y)A0 - 2y(1-y)A1 = (1+y)F + 2y(1+y)F' - 2y(1+y)F' - yF = F. Both
are exact (the program also proves them for unknowns). In terms of S:
S' = -xi A0'(xi^2), so

    F(xi^2) = 2(1+xi^2)(1-S) + 2 xi (1-xi^2) S'.        (R)

This is a polynomial formula. It needs **no division by xi**. The note's
remark "since xi != 0" is true but not needed for (R). xi != 0 is needed only
so that the curve below is non-singular. (Checked at every xi, p = 5..53.)

**(d) F(lambda) is the trace.** Let E: v^2 = u(u-1)(u-lambda), lambda = xi^2, not
0 or 1, over F_p, p odd. Then #E = p + 1 + sum_u chi(g(u)), g = u(u-1)(u-lambda),
so a = p + 1 - #E = -sum_u chi(g(u)). By Euler's criterion chi(g) = g^d mod p
(including g = 0, since d >= 1). Expand g^d = u^d ((u-1)(u-lambda))^d. Its
degrees run from d to 3d < 2(p-1) = 4d. The power sum sum_{u in F_p} u^k is -1 if
(p-1) | k and k > 0, and 0 otherwise (k = 0 does not occur). So only k = p-1 =
2d survives and sum chi(g) = -[u^{2d}] g^d. Now
[u^{2d}] g^d = [u^d] (u-1)^d (u-lambda)^d. The coefficient of u^a in (u-1)^d is
binom(d,a)(-1)^{d-a}. The coefficient of u^{d-a} in (u-lambda)^d is
binom(d,a)(-lambda)^a. Their product is (-1)^d binom(d,a)^2 lambda^a. Summing gives
(-1)^d F(lambda). Hence

    a = (-1)^d F(lambda) mod p, and d is even when p = 1 mod 4, so a = F(lambda).

Checked by counting points for all lambda, p = 5, 13, 17, 29, 37, 41, 53.
The note says "subtract from p+1 and reduce the negative sum": this matches.

## 3. The arithmetic half, shown up to the three quoted theorems

Suppose S(xi) = s0 and S'(xi) = s1 at all degree-one primes p outside a
finite set Z. By (R), F(xi^2) reduces to alpha = 2(1+xi^2)(1-s0) +
2 xi (1-xi^2) s1 in k at all those primes, so

    a_p = alpha mod p      (as elements of O_k/p = F_p).

Let P in Z[x] be the primitive minimal polynomial of alpha. If alpha is
p-integral then P(alpha) = 0 reduces to P(a_p) = 0 mod p. So p divides the
integer P(a_p).

**Exceptional set.** Call p exceptional if P(a_p) != 0. By Hasse, |a_p| <= 2
sqrt(p), so for p in (X, 2X] there are O(sqrt X) integers a. Each a with
P(a) != 0 has |P(a)| <= C X^{deg P/2}, hence O(log X) prime divisors. At most
[k:Q] primes of k lie over each p. So the number of exceptional primes of norm
in (X, 2X] is O(sqrt X log X), and the sum of 1/N(p) over them is
O(sum_n n 2^{-n/2}) < infinity. The exceptional set has Dirichlet and natural
density zero.

**Consequence.** Outside a density-zero set (and Z), P(a_p) = 0. If P has no
integral root, every p is exceptional, which contradicts density 1 of
degree-one primes (primes of degree at least 2 have sum 1/N(p) < infinity).
Else P = x - a0 and a_p = a0 for all but a density-zero set of primes.

**Chebotarev.** Fix an odd prime l. Let K_l = k(E[l]) and G = Gal(K_l / k)
inside GL2(F_l). K_l/k is unramified outside l and the bad primes. For each
conjugacy class C of G, thm 28.9 gives a set of density #C/#G > 0 of primes
with Frob in C. Remove the density-zero exceptional set, Z, and the primes of
degree at least 2. A prime remains. By cor 22.2 its Frobenius M in C has trace
a_p = a0 and determinant N(p) mod l. So every element of G has trace a0 mod l.

- The identity has trace 2, so a0 = 2 mod l. (As l is arbitrary odd, a0 = 2,
  but this is not needed.)
- M and M^2 both lie in G, so tr M = tr M^2 = 2. From
  tr(M^2) = tr(M)^2 - 2 det M this gives 2 = 4 - 2 det M, so det M = 1 mod l
  (l odd). The program proves this identity step for unknown matrix entries.
- Fix one good prime p0 of k, of norm N, and let l be an odd prime larger than N, so
  l does not divide N. Its Frobenius is in G and has det = N mod l, so
  N = 1 mod l. But 0 < N - 1 < l. Contradiction. (Checked for N < 3000 and
  trivial in general.)

This argument does not use that E has no complex multiplication.

## 4. Repairs to section 1

**Repair A (primes over 2).** The note says "so p = 1 mod 4". This is false for
the prime of k above 2 when i in k. That prime has residue degree one and p = 2.
Exclude all primes above 2. (The Legendre form also has bad reduction at 2:
discriminant 16 lambda^2 (lambda-1)^2.) The statement stays true.

**Repair B (the finite set).** The finite set Z of excluded primes is exactly
the primes p of k with one of:

1. p divides 2;
2. xi is not p-integral, or p divides xi, xi - 1 or xi + 1 (so that
   lambda = xi^2 is a p-unit not congruent to 1: good reduction of E);
3. s0 or s1 is not p-integral (the fixed targets must reduce).

It depends on xi through (2) and on the targets s0, s1 through (3). It does
not depend on l, on p, or on the Galois groups. The leading coefficient of P
need not be excluded (P(alpha) = 0 reduces whenever alpha is p-integral, and
alpha is a polynomial in xi, s0, s1 with no denominators other than theirs, by (R)).
Example: k = Q(i), xi = 1 + i, lambda = 2i, lambda - 1 = i(2+i). Excluded: (1+i)
and (2+i). The program finds p = 5 with i = 3 (that is (2+i)) the only
excluded pair among p = 5, 13, 17, 29, 37. The other prime over 5 (i = 2) is fine.

**Remark (stronger form).** The proof needs the hypothesis only outside a set
of Dirichlet density zero, not cofinitely. It cannot do with a set of
infinitely many primes only (the count and Chebotarev both need density).

## 5. Section 2, the isotropic case at zero

Setting: e^2 = 1, z = w e + d0, rho = d0^2, e . d0 = 0 (e . z = w).
Then rho = z^2 - w^2 = 2K - w^2. So rho = 0 at zero is the radial case, as the
note says. Isotropic means d0 != 0, d0^2 = 0.

**The central solution is exact.** R = X^-2, X = (1 + 3WT/2)^(-1/3), W^2 = 2K,
Y = R e + (2/W)(R - sqrt R) d0, V = W X e + (2X - X^2) d0. I checked:

- Y^2 = R^2 since e . d0 = 0 and d0^2 = 0.
- X' = -(W/2) X^4, so R' = W X and the speed squared over 2 minus K/R is 0.
- Y' = V: the d0 coefficient (2/W)(R' - R'/(2 sqrt R)) = (2/W)(WX - WX^2/2) = 2X - X^2.
- V' = -K Y / R^3: e part W X' = -K X^4. The d0 part (2-2X) X' = -(2K/W) X^4 (1-X).

The program proves the scalar identities; a sympy run confirmed the vector
equations with e = (1,0,0), d0 = (0,1,i), all T (not a proof, a check).

**Arguments.** With B = a . d0 and xi = a . e: a.Y/R = xi + 2B(1-X)/W and a.V = W xi X
+ B(2X - X^2). Both match the formulas of section 3 of the note at rho = 0.
The X^4 coefficient of (3/2)(a.V)^2 is 3B^2/2 (proved in the program).

**B_sigma != 0 for some sign.** By note 177 section 1, g_+ and g_- span the inner
plane Pi (as q - C = (A/r)q - D u, with r a unit), and a_sigma = g_sigma/h_sigma
with h_+ h_- != 0, so span(a_+, a_-) = Pi, which has unit Gram determinant.
Suppose B_+ = B_- = 0. Then d0 is orthogonal to Pi. In the plane Pi^perp = 0, so
d0 = 0. In space Pi^perp is a line k n. As the ambient form and Pi are
nondegenerate, n^2 != 0, so d0 = c n has d0^2 = c^2 n^2 = 0 only if c = 0.
Either way d0 = 0, a contradiction. (The plane case has also another reason:
e is non-isotropic, and e^perp is a non-degenerate line.) Verified.

**The elliptic parts.** Each x_sigma = xi + 2B(1-X)/W is a degree one polynomial
in X, so y = x^2 is a rational function of X and T = (2/(3W))(X^-3 - 1) is
rational in X. Thus the loop-lifting of note 128 section 4 applies: two
nonconstant arguments are covered by the "sum has no fixed vector" argument.
I re-read that argument: local monodromy of the hypergeometric equation at 0
and at 1 is a nonidentity unipotent (second solution f integral dy / (y(1-y)f^2) has
a simple pole of residue 1 or -1), the fixed lines differ since the series at 0
is unbounded at 1 (k b_k^2 increases from 1/4), so no line is invariant; the
image under F -> (F + 2yF')/R is irreducible of dimension 2 (its kernel is 0, since
y^(-1/2) does not solve the equation: the residual is y^(-3/2)/4). Hence the
sum of the two images has no nonzero fixed vector, and the elliptic part of (5)
is zero. This was read, not machine-checked.

**The singularity.** The remaining summand is a polynomial in X(sigma T) of
degree at most 4, with X^4 coefficient 3 h_sigma B_sigma^2/2 != 0. At
1 + 3 W sigma T/2 = 0 the branch sigma has X -> infinity, the other branch is
regular (X(-T) -> 2^(-1/3)). The singularity does not cancel, contradicting (5).
So d0(0) = 0. Where B_sigma = 0, S is a free constant (note: a constant
argument, by 128 section 2, has x = 0 and S(0) = 1/2; here constant xi != 0 is
possible, "one free constant" is right and harmless).

A point the note leaves unsaid: if xi_sigma^2 is 0 or 1 at zero with B_sigma != 0, the
argument starts at a singular point of the equation. Note 128 section 2 handles
this by using the analytic solution at 0 (resp. 1), and the monodromy argument
still holds since the continued germ generates the full solution space
(it is not invariant under the loop at the other singular point). Read.

## 6. The load-bearing join J6

Section 1 needs the equations "S(xi) = 3K xi^2/m" and the derivative equation
at **all** degree-one primes outside a finite set (or a density-one set).
Note 124 reduces constants to the prime field "for infinitely many p" by an
elementary root-existence argument. That gives an infinite set of primes,
not a set of positive density. Note 179 says "the same reduction works at
every degree-one prime outside a finite set".

I believe this is right. The computation is a statement about ring
homomorphisms from O_k[1/M] to F_p for a fixed finite M. Any degree-one prime
p not dividing M gives one, and the bound "p sufficiently large compared with j"
is the only other condition. But 124 does not say it, so this is a join by
reading. Section 1's proof does not extend to arbitrary infinite sets of primes
(it uses density). I mark this as `the_reduction_holds_at_every_degree_one_prime_not_only_infinitely_many`
in the program. It is the one place where I could not turn "believe" into
"read".

## 7. The two residues (1) and (2): normalisation

**(1).** Note 127 (1) has the prefactor -4cm(-A)^j/(fm) and the weight
(sigma i)^(-j). Writing (sigma i)^(-j) = sigma^j i^(-j) (sigma = +-1) and removing
-(-A)^j i^(-j) 4cm/(fm) gives the weight sigma^j h^p of note 179. The summand is
Q_sigma = -m S(x)/R + 3(a.V)^2/2: identical to note 127. With p = 1 mod 4, (-1)^d = 1 so
the factor in S of 127 is 1. As h_sigma is in F_p, h^p = h. Matches.

**(2).** Note 177 (3) is c m h^p (d/dT)^(j+1) log R, multiplied by the weight
(sigma i)^(-j) and by -A/(sigma i). At the radial point R = X^-2 gives
(d/dT) log R = R'/R = W X^3 (program). So (d/dT)^(j+1) log R = W [X^3]_j.
Removing the same prefactor gives, per sigma, sigma^j h^p (-A W/(4 sigma i)) [X^3]_j. This
matches (2) in form and weights. I did not recheck the sign of "-A/(sigma i)" in
note 177; the later argument uses only that the right side A W/(4 sigma i) is
nonzero (A = m, W^2 = 2K, K > 0, and [X^3]_j enters only the nonzero sum).

The conditions in the note that make the constant point fit note 128 section 1
(h_+ h_- != 0, Gram != 0, w(K+w^2) != 0) come from note 177 section 1. The note
adds 2K - w^2 != 0 for the nonradial case: this is rho != 0, shown above.
The case d0 = 0 at zero uses note 177 section 2 and 3 for the
vanishing of H_{2p+3}; I did not recheck that (J4).

## 8. Verdict by statement

| Statement | Result |
| --- | --- |
| trace of E at p = F(xi^2) for p = 1 mod 4 | proved (section 2d), tested at 7 primes |
| F from (S, S') without dividing by xi | proved, simpler than the note |
| no fixed (s0, s1) at all large degree-one primes | proved given Hasse, torsion action, Chebotarev |
| p = 1 mod 4 for every degree-one prime | false at the prime over 2; exclude it |
| finite excluded set | primes over 2, xi or lambda - 1 non-unit, denominators of s0, s1 |
| residue (1) | agrees with note 127 (1) after renormalising |
| residue (2) | agrees with note 177 (3), sign not rechecked |
| isotropic central solution | exact, checked |
| isotropic case at zero gives contradiction | proved given note 128 sections 4, 5 (read) |
| reduction at every degree-one prime | not in note 124; marked sorry |

## 9. Independent exact check

For p = 5, 13, 17, 29, 37 (and 41, 53), all lambda in F_p minus {0, 1}: points
counted by direct enumeration of v^2 = g(u) (squares table, no Euler
criterion), a = p + 1 - #E, then a = F(lambda) mod p with F built from binom(d,j)^2
by exact integers, |a| <= 2 sqrt p. All pass. For p > 16 the trace is
unique given a mod p (4 sqrt p < p), so F(lambda) mod p determines a_p there
(not so for p = 5, 13). For xi = 1 + i, p = 5, 13, 17, 29, 37, both
square roots of -1: traces a = -2, -2, -2, -6, 2, -2, -2, 6, -2 (in order of
p, i). The prime p = 5, i = 3 is excluded because lambda = 2i = 1. For
the curve with lambda = 4 over primes p = 1 mod 4 below 1500, the trace takes 28 distinct
values, so no constant integer, as the theorem says. Test file
`tests/test_b_axis_trace.py` already did the F_p part; the new data are the point
counts by squares table and the recovery formula (R).

Run: `uv run chemlean` on the program passes with 19 theorems; `--sorries`
lists six named gaps (seven theorems rest on them, counting the main one): Hasse; Frobenius on torsion; Chebotarev;
the dyadic count; reduction at every degree-one prime; and note 128 sections
4 and 5 (the last also hand-argued above).

## 10. Smaller statements left

1. Prove Hasse, cor 22.2, thm 28.9 (quoted; nothing rests on proofs I have not read except these).
2. Write the join J6 into note 124 (or here): the residue computation holds at
   every degree-one prime with p large for the fixed list of j.
3. Machine-check note 128 section 4 for the isotropic arguments (hypergeometric monodromy).
4. Recheck the sign of the log term of note 177 (3). It is not load-bearing.
