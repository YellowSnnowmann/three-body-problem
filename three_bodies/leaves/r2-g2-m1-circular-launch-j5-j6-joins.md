# r2-g2-m1-circular-launch-j5-j6-joins: the two reading joins of the circular-launch leaf

Serves node g2-m1 (leaf `m1o-equal-mass-circular-launch`, section 5.2). Kind: textbook.

**Status: proved-conditional.** J5 and J6 are shown by hand, step by step, from the named reading
joins below. Two findings change the leaf:

1. Note 124 does **not** accept a prime p = 3 mod 4 as written. Its prime choice is a degree-one
   prime of a field that contains i, which forces p = 1 mod 4. The leaf's section 5.2 does not need
   that choice. It needs only a ring map to some finite field F_q. That is what I prove (section 2).
2. A third nonvanishing, the tilt e1^2 + e2^2 at the constant point, is cited in the leaf as
   "a unit by tilt condition (1)". Condition (1) is a power lower bound and does not give it. This
   is a new join, J7. I do **not** close it (section 6).

## Joins made by reading, and sources

Read in full in this task: note 124 (all of it, sections 1 to 4), note 129 sections 1 to 6 (the
parts that state the box, the nonvanishing list and the descent), and the leaf
`m1o-equal-mass-circular-launch.md` sections 1, 5 and 6.
**Not read**: note 125 (descent), note 74, note 128, note 181. Claims about them are as the leaf
and note 129 quote them.

Joins that no program checks:

* **R1 (reading, note 129 sections 5 and 6, note 125 not read).** The arc that a failure gives is a
  real algebraic power series in t over the real algebraic numbers, s = t^a, with e.e = 1. Its
  values for small t > 0 lie in the box of note 129 (a closed set). So its constant point lies in
  the closed box. I take this from the leaf's sentence "a failure gives an algebraic arc" and from
  129 section 6, where the box and z.z = 2K + o(1) keep the w factors away from zero.
* **R2 (hand, owned by the J4 lemma).** On an exactly circular arc, for p large and p = 3 mod 4,
  p^j J has coefficients in Z_(p) (times arc coefficients) through order N' = 4p + 2 + 3j, and the
  coefficient at N' reduces to the residue (5.1) of the leaf. I use this as an interface only.
* **R3 (textbook, recalled, not read).** (a) Every rational prime has a prime ideal above it in a
  number field, and residue degrees multiply in a tower. (b) There are infinitely many primes
  p = 3 mod 4. (c) Optional: Chebotarev's density theorem, used only in section 2.5.
  Eisenstein's theorem on algebraic power series is **proved** in section 1.2, not quoted.
* **R4 = J7 (open).** e1^2 + e2^2 is nonzero at the constant point of the arc.

Sources for the theorems: Eisenstein 1852 (recalled, now reproved from the recursion), Chebotarev
1925 (recalled). No outside paper is used. No float is used. A float is not a proof.

What the program checks: `r2-g2-m1-circular-launch-j5-j6-joins.totum.py` runs 13 theorems. All pass.
Three rest on named `sorry`s, one each for R3, R1 and R2.

## 0. What the leaf needs, exactly

In section 5.2 the leaf has the residue of p^j J at order N':

    (unit) * sum_{s = +-} (-1/(2 s i))^j  x_s  * D^j(1/R) |_(e, z),     x_s = (e.g_s)^(2p),

with D the Kepler derivation (the leaf's B0 up to a sign). It argues in four steps.

* (a) The arc series have coefficients in a ring R of algebraic numbers, and every reduction of an
  element of R is defined, for large p.
* (b) A ring map rho: R -> F_q, with q a power of p, exists, and the nonzero constants stay nonzero.
* (c) At j = 1 the residue is (unit) * w * (x_+ - x_-). At j = 2 it is (unit) * (3w^2 - K) * (x_+ + x_-).
  So x_+ = x_- = 0 in F_q, and then e.g_+ = e.g_- = 0.
* (d) That contradicts (e.g_+)(e.g_-) = (e1^2 + e2^2)/4, a nonzero constant.

J5 is (a) and (b), and the choice p = 3 mod 4. J6 is the nonvanishing of w and 3w^2 - K in (c).
(d) is J7.

## 1. J5, first half: the coefficient ring, with Eisenstein reproved

### 1.1 Setting

Let L be a number field. Take y(t) in Qbar[[t]] algebraic over Qbar(t). Then some nonzero
P(t, Y) in L[t, Y] has P(t, y) = 0, for a number field L (finitely many coefficients).
Take P of least Y-degree. Then P_Y = dP/dY is nonzero of smaller degree, so P_Y(t, y) is not
zero as a series. Put

    j = ord_t P_Y(t, y)   (finite),       c = [t^j] P_Y(t, y)   (nonzero).

### 1.2 Eisenstein's theorem, with the recursion (proved)

**Claim.** Put L' = L(y_0, ..., y_j) and R0 = O_(L')[1/(c * d)], where d is a common denominator of
the coefficients of P, and O is the ring of integers. Then every coefficient y_k lies in R0.

*Proof.* Fix k > j. Write y = y_<k + t^k u, where y_<k is the truncation below t^k and u is a series.
Taylor in Y, which is exact for a polynomial:

    P(t, y_<k + t^k u) = P(t, y_<k) + t^k u P_Y(t, y_<k) + t^(2k) u^2 (a series).

The left side is 0. Now y_<k and y agree below t^k, and k > j, so P_Y(t, y_<k) = c t^j + O(t^(j+1)).
Take the coefficient of t^(k+j). The middle term gives c * u_0 = c * y_k. The last term starts at
t^(2k), and 2k > k + j. So

    y_k = - [t^(k+j)] P(t, y_<k) / c.

The right side is a polynomial in the coefficients of P and in y_0, ..., y_(k-1), divided by c. By
induction on k all lie in R0, since c is a unit of R0 and y_0, ..., y_j are in R0 by definition.
End of proof. The program checks the recursion on two exact examples, one with j = 0 and one with
j = 1, over 60 coefficients. It reproduces the series and every denominator is a power of 2.

For several series (e, z, Q, U, and the entries that depend on them), take one L, one d and the
product of the c's. Add the reciprocal of every nonvanishing constant the argument needs. The
result is a ring

    R = O_F[1/N],      F a number field, i in F,      N a positive integer.

Adjoining i costs nothing: put i in L. A constant that is a nonzero algebraic number is a unit in
R after one more factor in N (section 1.3).

### 1.3 A nonzero algebraic number is a unit after inverting a finite set of primes

Let a be nonzero and algebraic, with minimal polynomial a_n x^n + ... + a_1 x + a_0 over Z, a_0 != 0.
Then

    1/a = - (a_n a^(n-1) + ... + a_1) / a_0.

So 1/a lies in Z[1/(a_0 a_n)][a]. Put a_0 a_n into N. The program checks this identity in
Q[x]/(m) on one quartic. So the reduction of a is nonzero for every prime ideal not over a finite
set of primes. Thus "nonzero algebraic number" is the right notion for J6. The word "function on
the arc" in the task means the constant coefficient, since only the constant point enters the
residue (R2).

## 2. J5, second half: the residue map and the choice of p

### 2.1 What note 124 does (read)

Section 4 of note 124 takes a number field containing all series coefficients, i, and the
reciprocals. It picks an integral primitive element with monic minimal polynomial f. It shows by
an elementary argument that f has a root modulo infinitely many primes, and reduces by sending the
primitive element to that root. So its residue field is **F_p**. Its formula (3) uses that
h_s^(p-1) = 1 in F_p. Because i is in the field, i goes to a square root of -1 in F_p.

That exists only when p = 1 mod 4 (the program checks this for all odd primes below 400).
So **note 124's reduction cannot be run at p = 3 mod 4**. The leaf's J5, "a single prime
p = 3 mod 4 with residue field F_(p^f) works in note 124's scheme", is false as a reading of 124
if "scheme" means section 4. It is true in the weaker sense below: the leaf needs only a ring map,
and note 124 never uses a prime field for the integrality count itself (section 2 of 124 counts in
Q(i), and p is inert in Q(i) when p = 3 mod 4, so valuations are the usual ones).

### 2.2 The statement the leaf needs (corrected J5)

> **J5'.** Let R = O_F[1/N] be the ring of section 1.2, with i in F. There are infinitely many
> primes p = 3 mod 4 with p not dividing N. For each, there is a maximal ideal m of R over p, a
> finite field F_q = R/m with q = p^f and f even, and a ring map rho: R -> F_q. It sends every
> unit of R to a nonzero element and every rational number with denominator prime to p to its
> reduction in F_p. It sends the series of the arc, coefficient by coefficient, to series over
> F_q.

*Proof.* Infinitely many primes p = 3 mod 4: if p_1, ..., p_r are such primes, 4 p_1 ... p_r - 1 is
3 mod 4, so has a prime factor that is 3 mod 4, and that factor is new. (R3b, in two lines.)
Take p = 3 mod 4 with p not dividing N. The ring R/pR is a nonzero finite ring since N is prime
to p, so it has a maximal ideal m, with residue field F_q, q = p^f. A unit of R is not in any
maximal ideal, so it maps to a nonzero element. Now i^2 = -1 holds in F_q, so F_q has an element
of order 4, and 4 divides q - 1 = p^f - 1. For p = 3 mod 4, p^f = (-1)^f mod 4, so f is even. The
program checks this for primes below 300 and f up to 12. No Chebotarev theorem is used. End of
proof.

The case "i in K" (K the field of the arc without i) is then not special. It is the same
argument, because I adjoined i to F in all cases. The only change from the case i not in K is that
the residue field is F_(p^2) or bigger in both. In the case i in K, a degree-one prime would have
p = 1 mod 4, so one *cannot* avoid f >= 2 there. This is the separate treatment the task asks
for: it is the same proof, with the remark that the prime-field route does not exist.

### 2.3 Why F_q is enough in the leaf

The leaf's step (c) uses three facts about F_q.

* Characteristic p: the derivation B0 kills p-th powers, so B0 hits G_s^(2p) R^(-4p) and produces
  the factor 2p or 4p that cancels one division. This holds in any ring of characteristic p.
* Frobenius is injective: x_s = (e.g_s)^(2p) = 0 gives e.g_s = 0, since a field has no nilpotents.
  The program checks that x -> x^(2p) has trivial kernel on F_p[i] for p = 3, 7, 11, 19, 23.
* The rational data are the same: M_(2p) = 2^(-2p), a_(2p) = 3/2 mod p (Lucas), in F_p inside F_q.

It never uses (e.g_s)^p = e.g_s, which is what holds in F_p and fails in F_q. The leaf says
this in section 5.2. The residue (3) of 124 and its use of h^(p-1) = 1 are **not** needed.

### 2.4 One prime is enough

J = 0 on the arc holds for every coefficient. So the contradiction at **one** prime p = 3 mod 4 with
p > p0 already refutes the arc. The threshold p0 is the least bound such that p does not divide N
and p is large for R2 and j = 1, 2. It depends on the arc, and that is allowed, since the arc is
fixed before p. So J5' gives what the leaf asked for.

### 2.5 Chebotarev, if a prime-field route is wanted

Let K be the number field of the arc without i, K' its Galois closure, M = K'(i). If i is not in K
there are primes p = 3 mod 4 that have a degree-one prime in K: choose sigma in Gal(M/K) with
sigma(i) = -i (it exists since i is not in K), and take primes whose Frobenius class is that of
sigma. Frobenius in Gal(M/K) means the prime of K has degree one. This is Chebotarev (recalled).
The condition is "i not in K", where K is the arc field itself, **not** its Galois closure. If i is
in K there is none. But this route is not needed. It would give coefficients in F_p and i outside.

## 3. J6: the constant point

### 3.1 The constants (checked)

On the Kepler flow with u = 1/R, h = Y.V: Du = -h u^3, D^2 u = -(V.V) u^3 + K u^6 (Y.Y) + 3 h^2 u^5
as polynomial identities. The leaf's program checks this. At the constant point R = 1, Y = e, V = z,
the values are -w and -z.z + K + 3w^2. With z.z = 2K these are -w and 3w^2 - K.

### 3.2 z.z = 2K at the constant point (hand, short)

J starts with s^2 (z^2/2 - K) (note 129 section 1). On the arc J = 0, so every coefficient of
t^m vanishes. The coefficient of t^(2a) is z_0.z_0/2 - K, since the terms of J above s^2 start at
t^(3a). So z_0.z_0 = 2K. The square is bilinear, valid for complex entries too.

### 3.3 The theorem

> **J6'.** Let the constant point (e_0, z_0) be real with e_0.e_0 = 1, z_0.z_0 = 2K, K = 1 + c > 0,
> and |e_0 x z_0|^2 <= 3K/32 (the closed box of 129). Then
>
>     w_0^2 = 2K - |e_0 x z_0|^2   lies in [61K/32, 2K],
>     w_0 != 0,      3 w_0^2 - K = 5K - 3 |e_0 x z_0|^2 >= 151 K/32 > 0.

*Proof.* Lagrange's identity (e.e)(z.z) - (e.z)^2 = |e x z|^2 gives w_0^2 = 2K - |e_0 x z_0|^2.
The program checks the identity on the grid {-1,0,1}^6. Both sides have degree at most 2 in each
variable, so a product grid of three points per variable proves it. Put X = |e_0 x z_0|^2 in
[0, 3K/32]. Then w_0^2 = 2K - X >= 2K - 3K/32 = 61K/32 > 0, and 3 w_0^2 - K = 5K - 3X
>= 5K - 9K/32 = 151K/32 > 0. The program checks the endpoints at K = 1. The two quantities are
affine in X and homogeneous, so the endpoints give the interval. End of proof.

The velocity condition sqrt K <= w <= sqrt(3K) of 129 then follows in the upper half too:
w_0 <= |z_0| = sqrt(2K) by Cauchy-Schwarz. The lower half is implied: 61K/32 > K.

### 3.4 From the real number to the residue

w_0 and 3 w_0^2 - K are real algebraic numbers (polynomials in the constant coefficients and K).
By J6' they are nonzero. By section 1.3, put the reciprocals into N. Then rho(w_0) != 0 and
rho(3 w_0^2 - K) != 0 for every residue map of J5'. This is the "nonzero algebraic function on the
arc" the task asks for. The weaker statement, "3 w^2 - K >= 2K as a real inequality", is exactly
enough once the constant point is real and in the box, which is R1. No claim about complex arcs
is needed or made.

### 3.5 The step (c), checked

From the residue at j = 1: (unit) * (-w) * (x_+ - x_-)/(2i) up to sign, so x_+ = x_- after
cancelling the units. At j = 2: (unit) * (3w^2 - K) * (x_+ + x_-)/(-4), so x_+ = -x_-. In odd
characteristic these give 2 x_+ = 0, so x_+ = x_- = 0. The program checks over F_p, p = 7, 11, 19,
23, that no pair (a_1, a_2) of nonzero numbers and no (x_+, x_-) != (0, 0) satisfies both
equations. The "units" are c * M_(2p) * a_(2p) and the powers of 2 and i, all nonzero in F_q. They are
the common factor from section 5.1 of the leaf. This uses R2.

### 3.6 The box is used, and sharp (checked)

If the constant point is complex, w_0 and 3w_0^2 - K can vanish. If real but outside the cross
product bound: K = 1/2, e = (1,0,0), z = (0,1,0) has z.z = 2K = 1, w = 0, and |e x z|^2 = 1 > 3K/32.
At K = 3, w^2 = 1 gives 3w^2 - K = 0 and |e x z|^2 = 5 > 3K/32. Both are outside the box. So J6'
depends on the cross-product bound of 129 (or on sqrt K <= w), and on R1. It is not a consequence of
e.e = 1 and z.z = 2K alone. The program checks the two examples.

## 4. The assembly

Given R1, R2 and R3:

1. Take the real arc. Its series have coefficients in R = O_F[1/N] (section 1.2). Put into N the
   reciprocals of w_0, 3w_0^2 - K, and the denominators of the masses and c.
2. Take p = 3 mod 4, p > p0, not dividing N, and a map rho to F_q (section 2.2).
3. J = 0 on the arc. R2 says the reduction of p^j J at order N' is the residue (5.1).
4. J6' and section 3.5 give x_+ = x_- = 0, so e_0.g_+ = e_0.g_- = 0 in F_q.
5. Then (e_0.g_+)(e_0.g_-) = (e_1^2 + e_2^2)/4 = 0 in F_q. That contradicts J7 only if
   e_1^2 + e_2^2 != 0 at the constant point. **Step 5 is not shown here.**

So steps 1 to 4 close the two joins as the task states them. Step 5 needs J7.

## 5. What this does to the leaf

* J5 as written in the leaf ("works in note 124's scheme") should read: "the argument of section
  5.2 needs only a ring map to some F_q and p = 3 mod 4. Note 124 section 4 gives a prime-field
  map, which is the wrong residue field at p = 3 mod 4; the map of J5' of this file replaces it."
* J6 closes by J6' if the arc is real and in the box (R1). The leaf's phrase "w is one of 129's
  adjoined reciprocals" is not needed: w_0^2 >= 61K/32 follows from the cross-product bound.
* The assumption p = 3 mod 4 is used by J4 only. Nothing in J5 or J6 needs it, except i not in F_p.

## 6. J7 (found, not closed): the tilt at the constant point

The leaf says (e.g_+)(e.g_-) = (e_1^2 + e_2^2)/4 is "a unit by tilt condition (1) of 129". Condition
(1) is e_1^2 + e_2^2 >= R^(-beta) for large R. On an arc with s = t^a, R = t^(-2a), so the bound reads

    e_1^2 + e_2^2 (t) >= t^(2 a beta).

An algebraic arc with e_1^2 + e_2^2 = t^m * (nonzero constant) satisfies this for all m with
0 <= m <= 2 a beta. So (1) allows m > 0. Then the constant point has e_1 = e_2 = 0 (for real e),
which is the normal axis, the circular Sitnikov direction. At such a point x_+ = x_- = 0 is
consistent, and step 5 gives no contradiction. The leaf notes that this family has exact parabolic
escapes, so it cannot be waved off.

What 129 does about it: section 5 says "Require there that the three left sides of (1) ... are
nonzero" at the constant point, and section 6 says the reciprocals have "subpower size" and are
adjoined as coordinates. I read these as: the descent of note 125 is run in a coordinate ring
where the reciprocals exist. Whether that forces them to be finite and nonzero at t = 0, or only
of size R^(beta) (which on an algebraic arc is a pole of order m <= 2 a beta), I cannot decide
without note 125, which I did not read. If the second reading is right, the arc in range (iii) may
tend to the normal axis, and the leaf must either:

* treat the arcs with e_1^2 + e_2^2 = O(t^m) by the next t-coefficients of the residue (not done), or
* get the lower bound at the constant point from an argument about the failing launches (not done).

This is stated as a smaller precise open join:

> **J7.** On the arc of range (iii), e_1(0)^2 + e_2(0)^2 != 0. Or else give the residue of p^j J
> at order N' + (m-dependent shift) on arcs with e_1^2 + e_2^2 of exact order m > 0.

## 7. Smaller precise statements that remain

* **R1.** The failure arc is real and its limit point is in the closed box. This is a statement
  about note 125's descent and about the curve selection lemma for semialgebraic sets: a
  semialgebraic set with points arbitrarily near the t = 0 end has a real Puiseux arc. Needs note
  125 read.
* **R2.** The residue (5.1) at order N' with coefficients in Z_(p). This is J4, owned by another
  lemma. J5' and J6' do not depend on which residue is computed, only on p being large and
  not dividing N. If J4 fails and p = 1 mod 4 is needed, J5' is replaced by the same proof with
  p = 1 mod 4 (also infinitely many), and the map rho still exists.
* **J7**, as in section 6.

## 8. What would refute J5' or J6'

J5': a number field F containing i, in which no prime above a p = 3 mod 4 is unramified with a
residue field of characteristic p. Impossible. Every p has a prime above it.

J6': a real arc with e.e = 1, z.z = 2K, cross-product bound, and w_0 (3w_0^2 - K) = 0. By Lagrange
this needs |e x z|^2 = 2K or 5K/3, outside the box. So none exists.
