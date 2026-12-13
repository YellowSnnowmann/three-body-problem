# r2-g6-r-note179-sec3-4-constant-point-powers: audit of note 179, sections 3 and 4

**Status: proved-conditional.** Sections 3 and 4 of
[note 179](../notes/179-b-axis-trace.md) are correct as written, for equal
inner masses, in the plane and in space, for any direction of the outgoing leg.
I re-derived every coefficient. No term of section 3 or 4 is divided by
m1 - m2. The proof is conditional on five inputs that I did not prove (below).
Two small repairs: the task's phrase "even multipole terms vanish" is the wrong
parity (section 1 below), and "applies to every choice of pair" needs one
sentence about fixed masses (section 8).

Files: this note and `r2-g6-r-note179-sec3-4-constant-point-powers.chem.py`.
`uv run chemlean` on the program: 19 theorems, five named `sorry` (one per input).
Float runs: none. Every number is exact. Mutating a coefficient of (4), the
determinant, or the radial rate makes the program fail (I tried three).

## Joins by reading, and sources

Joins that no program checks:

- **J1.** Formula (1) of note 179 is the exact residue at order 2p+2+3j at any
  point (Y, V). It is formula (1) of note 127, whose derivation (127 sections
  1 to 5, with S_0 + S_2 = (1+3x^2)/2) I read and did not re-derive.
- **J2.** At order 2p+3+3j and at the radial constant point, the only source left
  is the logarithmic term (2). The parity half is checked here. The
  excess-one half is note 177 section 3, read, not re-derived.
- **J3.** The constant point is radial (d0 = 0 at t = 0). That is note 179
  section 2 and note 128. It is the leaf
  [r2-g6-r-note179-sec1-2-two-residues](r2-g6-r-note179-sec1-2-two-residues.md).
- **J4.** The first-order expansion in (B, rho) of the exact central motion is
  the first-order part of a solution of a linear ODE that is analytic in a small
  parameter. Standard. The truncated ODE and its data are checked here.
- **J5.** Section 1 of note 179 (no two residues S, S' fixed at all large
  degree-one primes), and the reduction at every degree-one prime. Same leaf.
  Quoted theorems there: Hasse, Frobenius on torsion, Chebotarev, unread.

| Source | Status |
| --- | --- |
| Note 179, all of it | read, line by line |
| Note 177 | read in full |
| Note 127 | read in full (formula, sections 1 to 5) |
| Note 128 | read sections 1 and 2 |
| Note 178 | read in full (only to see what it says about 179) |
| Notes 124, 126 | not read for this lemma. Only as quoted by 127, 128, 177 |
| Note 132 | not read by me. Nothing here rests on it |
| Outside papers | none used |

## 1. What is being audited

Note 179 sections 3 and 4. Setting: inner masses m1 = m2 = m/2, third mass c,
K = m + c, A = m, f = m c/K. An algebraic arc over a number field k containing
i, with m1 = m2 identically (the masses may be series in t; for fixed rational
masses they are constants). Reduction at degree-one primes p = 1 mod 4. The
arc has the tie J = 0, s = t^b.

The section 2 conclusion that the constant point is radial (d0 = 0) is taken
from the other leaf (J3). Here: e unit radial direction, z = w e + d, d0 = d,
rho = d.d, B_sigma = a_sigma.d, xi_sigma = a_sigma.e, a_sigma^2 = 1,
W^2 = 2K, W(0) = w(0), x = R^(-1/2).

**Correction to the task text.** It says "even multipole terms vanish". The
terms that vanish for equal masses are the **odd** moments. With
M_l = m1 A1^l + m2 A2^l, A1 = -m2/m, A2 = m1/m:

- M_l = (m/2) 2^-l (1 + (-1)^l): zero for odd l, m 2^-l for even l.
- In general M_3 m^2 = m1 m2 (m1 - m2), M_5 m^4 = m1 m2 (m1^2 + m2^2)(m1 - m2).
  Each odd moment carries the factor m1 - m2. That is what the proofs of 132
  and 178 divide by. The hexadecapole l = 4 survives (see
  [m1o-equal-mass-octupole-vanishing](m1o-equal-mass-octupole-vanishing.md)).

The program checks both (theorems on moments, l = 1 .. 15, and mod p for 12
primes). Note 127 states M_l = m 2^-l (even), 0 (odd), in section 4.

## 2. Where the masses enter in sections 3 and 4

Every symbol in (1) to (4) of note 179, with its dependence on the masses:

| Symbol | Mass dependence | Divided by? |
| --- | --- | --- |
| m (also A = m) | m1 + m2 | yes, in S' = .../(2m) and in the log term. Nonzero by hypothesis |
| K = m + c | m, c | 3K xi^2/m in (3). 4K - m != 0 is a hypothesis |
| W, W^2 = 2K | K | yes. W(0) = w(0) is a unit |
| S(xi), S'(xi) | none (functions of xi mod p) | no |
| moments M_l | m 2^-l, zero for odd l | no |
| M_(p-1) = m mod p | Fermat: 2^-(p-1) = 1 | no |
| M_(p-2) | zero (odd) | no. This is why the residue starts at 2p+2 |
| h_sigma, a_sigma | geometry only | h_sigma units (h+ h- != 0) |
| f = m c/K, n = m/4 | only in the common prefactor -4cm(-A)^j/(fm) | prefactor is removed, unit |

The denominators actually met in sections 3 and 4 are: W, m, xi (nonzero by
(3)), 2, 4, i, sigma, (W/2)^j i^-j, K, c, f, and primes p <= 29 (the
determinant, section 5). **None is m1 - m2.** In the (1) of 177 the odd-row
equations used M_(p-2) and the factor m1 - m2 appears there. In 179 that
residue is absent for equal masses and nothing replaces it by a division.
The term "-3 Delta_b sigma i (a.V)/(2m)" of note 128 (3) has Delta_b = 0
because m1 = m2 identically. So note 179 sections 3 and 4 do not divide by
m1 - m2. The hypotheses "(r-A)^2 + D^2 >= R^-alpha" and "|m1 - m2| >= R^-alpha"
of 177 become, for the arc, h+ h- != 0 and the other units of section 2.

## 3. What the constant point forces: equation (3)

At the radial point Y = e, V = W x e, B = rho = 0, a_sigma.Y/R = xi, a_sigma.V = W xi x
(x = 1 at T = 0). So Q_sigma = -m S(xi) x^2 + (3/2) W^2 xi^2 x^2 =
x^2 (3K xi^2 - m S(xi)). Checked (theorem on coefficients, zeroth order).

Rows j = 1, 2 of (1): sum over sigma of sigma^j h_sigma C_sigma [X^2]_j = 0, with
C_sigma = 3K xi^2 - m S(xi_sigma). For X^2 = (1 + 3WT/2)^(-2/3),
[X^2]_1 = -W and [X^2]_2 = 5 W^2/2. Write c_sigma = h_sigma C_sigma. Then
5 W^3 c_- and 5 W^3 c_+ are combinations of the two rows. So c_sigma = 0 for
p != 5, W a unit. Since h_sigma is a unit, **m S(xi) = 3K xi^2** at every large
degree-one prime. That is (3). Checked (theorem on the two signs).

Exclusions, all correct:

- xi = 0: S(0) = 1/2, so (3) says m/2 = 0. No.
- xi^2 = 1: F(1) = binom(2d, d) = 1 and F'(1) = -F(1)/4 (the ODE at y = 1), so
  S(+-1) = 3/4, and (3) says m = 4K. Excluded by 4K - m != 0. Checked for 12 primes.

So section 1 applies to each sign (xi^2 not 0, 1). Equal masses: nothing here
involves the pair difference.

## 4. The expansion (4)

Let B = eps b, rho = eps r. The outer motion is parabolic up to O(s^2) (J = 0
starts at s^2 (z^2/2 - K)). The radial rate is
R' = x sqrt(W^2 - rho x^2). This follows from R'^2 + rho/R^2 - 2K/R =
x^2 (W^2 - 2K) = 0 (checked). At x = 1 it gives w^2 = W^2 - rho. So the note is
right to put W, not w, in all formulas, and the shift W - w = rho/(2W) is first
order and is accounted for (it is the term -xi rho/(2W) in a.V at x = 1).

**First-order arguments.** The vector Y solves Y'' = -K Y/R^3. So u = a.Y solves
u'' = -K x^6 u, with x' = -(x^4/2) sqrt(W^2 - rho x^2) =
-(W/2) x^4 + eps r x^6/(4W) + O(eps^2). The note's expression

    a.Y/R = xi + 2B(1-x)/W - 2 xi rho (1-x)^2/W^2

gives u = x^-2 f. The program checks, exactly in W > 0, xi, b, r, to order eps^1:
(i) u'' + K x^6 u = 0; (ii) u(1) = xi, u'(1) = xi W + B - xi rho/(2W) = xi w + B;
(iii) u' equals the note's a.V = W xi x + B(2x - x^2) - xi rho (2x - 2x^2 + x^3/2)/W.
By uniqueness for the linear ODE (J4) these are the first-order parts.
The note's angle formula theta = 2(arcsin(sqrt(rho)/W) - arcsin(x sqrt(rho)/W))
is the integral of d(phi)/dx = -2 sqrt(rho)/sqrt(W^2 - rho x^2). I re-derived it.
The expansions use only B = a.d and rho = d.d, so they hold for any direction of
d and for complex entries (power series in the even functions cos theta,
sin theta/sqrt(rho)).

**Omitted terms.** They are O((B, rho)^2) = O(t^(2 nu)) and O(s^2) = O(t^(2b)).
At degree nu <= b both exceed nu. This is why "first degree" is enough.

**Q to first order.** Q = -m S(xi + delta) x^2 + (3/2)(a.V)^2 with
S(xi + delta) = S + S' delta + O(delta^2). Collect (the program checks it as an
exact identity of Laurent polynomials in x):

    x^2:  2 (rho xi - B W)(m S' - 3 W^2 xi)/W^2          (the note: "varies freely")
    x^3:  B (2 m S'/W - 3 W xi) + rho (-4 m xi S'/W^2 + 6 xi^2)
    x^4:  rho (2 m xi S'/W^2 - 3 xi^2/2)

These are exactly (4) of the note. No other power of x occurs. The coefficients
factor: x^4 = rho xi (4 m S' - 3 W^2 xi)/(2 W^2). At rho = 0, x^3 =
B (2 m S' - 3 W^2 xi)/W. So a zero of the x^4 line with rho != 0, xi != 0 means
**S' = 3K xi/(2m)**; a zero of the x^3 line with rho = 0, B != 0 means
**S' = 3K xi/m**. Using (3), these read xi S' = S/2 and xi S' = S. Both are fixed
elements of k, built from t = 0 data. Section 1 forbids them together with (3).

## 5. Separation of the powers (section 4 of the note)

The derivative at T = 0 of X^k = (1 + 3WT/2)^(-k/3) is
(-1)^j (W/2)^j prod_(l<j)(k + 3l). Checked against the binomial series up to j = 8.
After dividing the jth row by (W/2)^j the entries are integers, independent of
the prime. So the same rows work at all large primes.

**Finite rank, directly.** Take rows j = 1 .. 6 and columns (sigma, k) for
sigma = +-1, k = 2, 3, 4, entries sigma^j (-1)^j prod(k + 3l). The determinant is

    276406566912000 = 2^18 3^7 5^3 7 19 29,

nonzero modulo every p > 29 (checked exactly). So the six germs are independent
for the finite rows, with no appeal to the singularity argument of the note
(which is also correct: the leading power at a branch point cannot be cancelled
by the regular other branch; three exponents -2/3, -1, -4/3 are distinct). The
rows used by the note therefore need only p > 29 and the usual "p large for j <= 6".

**Induction on degree.** Let nu be the least order among B_+, B_-, rho.

- Degrees k < nu: only x^2 terms. By rows 1, 2 each sign's coefficient
  vanishes. Corrections from the t-dependence of x(T), W, xi multiply these
  zeros. That is the note's "justifies using X at the constant point". Correct.
- Degree nu: x^3 and x^4 coefficients vanish separately, six germs. Two cases:
  rho_nu != 0 gives S' = 3K xi/(2m) from the x^4 line; or rho_nu = 0 and some
  B_(sigma,nu) != 0 gives S' = 3K xi/m from the x^3 line. Either contradicts
  section 1 with (3). Nonzero in k means nonzero mod p for large p. Hence
  rho, B_+, B_- are O(s). Correct.
- Degree b: the log term (2) adds -A W/(4 sigma i) to the x^3 coefficient only.
  Still nothing in x^4, so rho_b = 0. The x^3 line reads
  B_(sigma,b)(2 m S'/W - 3 W xi) = A W/(4 sigma i). The right side is not zero
  (A = m, W, sigma, i units). So B_(sigma,b) != 0, and S' =
  (W/(2m))(3 W xi + m W/(4 sigma i B)) is a fixed element of k. Checked as an
  exact identity. This contradicts section 1. The arc is excluded.

The sign and exact constant of (2) do not matter, only that it is nonzero. I
re-derived the normalisation: the log term of 177 (3), times -A/(sigma i), divided
by the 127 prefactor 4cm times the common one, is -A W/(4 sigma i) (a factor
c m cancels). For equal masses M_(p-1) = m 2^-(p-1) = m mod p (checked), which
is the "m" in 177 (3).

## 6. Equal-mass bookkeeping at order N+1 (J2, the part I checked)

For the source at order 2p+2+k (k = 0 for N, k = 1 for N+1) the inner degree
satisfies D0 = p + delta, delta in {0, 1} (frequency p needs D0 >= p; excess
>= 0 needs D0 <= p+1). The note-177 bookkeeping gives total tide index
S = D0 - 1 - O - d0 and excess d0 + 2h + 2I + O = 2 + k - 2 delta. Then **S is
odd exactly when delta + k is odd**, whatever the split. Checked for 12 primes
and all splits.

- Order 2p+2 (k = 0): delta = 0 survives (S even). This is the source of (1).
  delta = 1 is the static l = p, odd, zero. Matches 127.
- Order 2p+3 (k = 1): delta = 0 has odd S and so contains an odd tide,
  with moment zero. It vanishes **for every direction**. delta = 1 (excess one)
  survives as exactly two classes: (d0 = 1, O = 0) and (d0 = 0, O = 1), h = I = 0.
  Those are the two cases 177 section 3 treats.

This is the real use of the equal-mass degeneracy in section 2 of 179 and in the
"only the log term is left" claim. For unequal masses 177 used a reflection
about the pole. That needs the inner plane perpendicular to e, i.e. xi = 0. In
179, (3) shows xi != 0, so that reflection is not available, and the parity
argument takes its place. The note's phrase "for every direction" is right
for the odd part. The excess-one part is by P_(p-1) = 1 mod p (a Legendre
identity: binom(p-1+k, k) = 0 mod p for k >= 1) and by "static tides have zero
outer bracket". The latter, and the treatment of Z_2 with a tide, I did not
re-derive (J2).

## 7. Plane and space, any direction

Cases at t = 0 (from 179 section 2, other leaf): rho != 0 (note 128 excludes
it, equal masses allowed since Delta_b = 0), rho = 0 with d0 != 0 isotropic
(179 section 2, only in space; in the plane e-perp is a nondegenerate line, so
d0^2 = 0 gives d0 = 0), rho = 0 and d0 = 0 (radial: this note). In the radial
case sections 3 and 4 use d0 only through B_sigma = a_sigma.d0 and rho = d0.d0,
for complex d0 as well. The plane of the outer motion is spanned by e and d0;
a_sigma may leave it, but only its two components in that plane enter a.Y, a.V.
So there is no direction restriction in sections 3 and 4.

## 8. What is true about "every choice of pair"

Fix three positive rational masses and an inner pair. Either its masses are
equal (note 179, sections 1 to 5) or unequal and fixed, so |m1 - m2| >= const
and 177 applies (its allowance R^-alpha is then trivially met). That covers
all three choices of the inner pair, given the first-leg hypotheses.
It does not cover masses that approach equality, which 179 states itself.
The conclusion concerns the first leg only (as 178, 179 say).

## 9. Verdict by statement

| Statement | Result |
| --- | --- |
| (3), m S(xi) = 3K xi^2 | proved given (1) at a point (J1) and J3 |
| xi != 0, xi^2 != 1 | proved (needs 4K - m != 0) |
| first-order arguments a.Y/R, a.V | proved (ODE check), J4 |
| coefficients (4) | proved, exact identity, checked |
| six germs independent for the rows used | proved, determinant, p > 29 |
| induction below degree b | proved given section 1 (J5) |
| degree b: log term contradiction | proved given J2, J5 |
| no division by m1 - m2 in 3 or 4 | proved by the table in section 2 |
| "even multipole terms vanish" | wrong parity: odd moments vanish |
| 179 section 3-4 as a whole | proved-conditional on J1 to J5 |

## 10. Smaller statements left

1. J2 (excess-one terms at the constant point, equal masses): prove
   "single shifted tide l = p-1 and outer bracket of two static tides vanish,
   and Z_2 with a tide cannot reach order 2p+3" without the pole reflection.
2. J1: re-derive (1) of 127 at a point with xi != 0 (the appendix of 177 checks
   it only at a radial pole).
3. J3 and J5: the other leaf (reduction at every degree-one prime, quoted theorems).
4. Minor wording in 179 section 3: "since w is a unit" justifies W != 0, not z^2 = 2K
   (that is the leading energy). Harmless.
5. Check the sign of the log term in 177 (3). Not load-bearing.
