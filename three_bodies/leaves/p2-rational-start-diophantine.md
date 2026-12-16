# P2. Rational starts and the exact exclusion of equality, for any rational masses

Serves node P2 of `LEAF_B.md`. Kind: new-math.
Status: **reduced, with one corrected and proved-conditional theorem.**
The statement as posed is ill-posed in two places (section 0). The corrected
theorem (section 3) is proved from hypothesis H16 and the hand joins below. The
second-order case (F = 0) and later crossings are named sorries.
Program: [the checks](p2-rational-start-diophantine.totum.py)
(12 theorems, 3 named sorries: W, N2, LATER).

## Joins by reading, and sources

- Note 16 sections 1, 2 and 8: **read.** Section 2 gives the exterior bounds
  (inner family compact, r <= a, |Y x V| <= H, -2/R^2 <= R'' <= -1/(2R^2)), and on
  the critical shot R'^2 >= 1/R. These are hypothesis **H16** of the leaf
  p2-equality-is-stable-manifold. Section 8 is the example generalised here.
- `b_shot_orbit.py` and `b_shoot.py`: **read.** They fix the example: masses
  1, 3 (inner) and 2 (outer), K = 6, e0 = S v^2/12 - 1, and the correction
  -3/64 S^-2 for the circular inner orbit (`planar_phase`).
- Notes 132 and 182: **read in part** (132 in full, 182 its first section). Only
  used in section 5, for what they do not give.
- Joins by hand, no program checks them:
  - (J1) the Jacobi form of the outer acceleration (section 2);
  - (J2) |D^2 g(x)| <= 12/|x|^4 for g(x) = x/|x|^3 (a direct calculation);
  - (J3) H16 holds on the whole critical ascent for the data used;
  - (J4) the 3-adic argument that a number is not a square (section 3, short and complete).
- The program checks the scalar identities: dipole cancellation, the leading
  coefficient K, the identity eps = S E/K, the floor identity, the inequality
  a C q^2 < S^2, the constant 27 of note 16, the F = 0 example. It does not
  check the dynamics.
- No float run is used.

## 0. What is wrong with the statement as posed

The statement asks for K_m and a nonzero F such that **Delta = 0 forces F = 0**.

1. **Delta = 0 does not force F = 0.** F is the leading-order energy, and the
   critical speed v* is not where F vanishes. It is where F is of size S^-2 (the
   program's `-3/64 S^-2` is an example). What Delta = 0 forces is a bound,
   |F| <= c/S^2 (section 2). The exclusion in note 16 section 8 uses exactly this:
   the integer S p^2 - 12 q^2 is nonzero, so it is at least 1 in size, which
   is too big. It never claims the integer is zero at v*.
2. **"F != 0 for every rational start" is false.** If 2K S is a rational square,
   F = 0 has rational solutions (section 4). The exclusion works exactly when
   2K S is not a rational square.
3. **The field is not needed.** F is rational. The field Q(sqrt(2K)) enters only
   to say when F can vanish: when 2K S is a square, sqrt(2K S) is rational.
   Nothing like an algebraic number field of higher degree is needed here.
4. **"At a crossing that is not the first"** is a different problem (section 5).

## 1. Setting

Positive rational masses m1, m2 (inner pair), m3 (outer), G = 1, K = m1 + m2 + m3,
m = m1 + m2. Jacobi coordinates as in note 16: inner q, outer Y with R = |Y|,
V = Y'. The crossing is at R = S (S rational, S >= S0 as in H16), V rational
vector with squared speed w = |V|^2 = v^2 + |b|^2/S^2, rational.
(Writing "speed rational" means u = |V| is rational, so w = u^2. The theorem
below needs only w rational. The nonvanishing statement needs u rational.)

Define the leading outer energy and its scaled form

    E = w/2 - K/S,        F = S w - 2K,        eps = F/(2K) = S E/K.

(The last identity is checked in the program.) For the radial example of
note 16 section 8: masses 1, 3, 2, K = 6, F = S v^2 - 12, eps = e0.

## 2. Proposition W: Delta = 0 forces |F| <= C/S^2

**Hypothesis H16** on the ascent from the crossing (J3): r <= a, |h| <= H,
R'' < 0 with R' > 0 on the critical ascent, and R'^2 >= 1/R on it.

**Claim.** If the shot from the crossing is the critical one (R tends to
infinity and V to 0), then |E| <= C_E/S^3 and so |F| <= C_F/S^2, where C_E
depends only on the masses, a and H.

*Proof.* Acceleration of the outer coordinate (J1). Write d_i for the vector from
inner body i to body 3. Then

    V' = -(1 + m3/m) * sum_i m_i g(d_i),   g(x) = x/|x|^3,

with d_i = Y + beta_i q, beta_1 = m2/m, beta_2 = -m1/m. The sum
m1 beta_1 + m2 beta_2 is 0 and (1 + m3/m) m = K (both checked). So
V' = -K g(Y) + T with

    T = -(1 + m3/m) * sum_i m_i [g(Y + beta_i q) - g(Y) - Dg(Y) beta_i q].

The linear terms cancel. The bracket is at most (1/2) sup |D^2 g| beta_i^2 a^2
along the segment. Since |Y + t beta_i q| >= R - a >= R/2 for R >= 2a and by (J2),

    |T| <= (1 + m3/m) * m * (1/2) * 12 * 16 * beta^2 a^2 / R^4 = 96 K beta^2 a^2 / R^4,

with beta^2 = max beta_i^2 (the sum of m_i/m times beta_i^2 is at most beta^2).

Now d/dt (V^2/2 - K/R) = V . T. On the critical shot R' > 0 for all time (R'' < 0
and R' tends to 0), so dt = dR/R'. Also |V| <= R' + H/R. Hence

    |V . T| dt <= |T| (1 + H/(R R')) dR <= (96 K beta^2 a^2)(1 + H R^(-1/2)) R^-4 dR,

using R' >= R^(-1/2). Integrate from S to infinity. The outer energy tends to 0
at infinity, so

    |E| <= 96 K beta^2 a^2 (1/(3 S^3) + 2H/(7 S^(7/2))) <= C_E / S^3.

Then |F| = 2K|eps| = 2 S |E| <= 2 C_E/S^2. QED, given H16, J1, J2.

In the program this is the named sorry `W`, because the dynamical joins are not
checked. The scalar parts (cancellation, K, eps = S E/K) are checked.
For the example of note 16, C_F/(2K) is the constant 17/6 (60/13)^2 there, from
a sharper first-leg estimate. The two need not agree and neither is used for the
other.

## 3. Theorem D (corrected): the exact exclusion

**Setup.** Write 2K = a2/b2 in lowest terms (so a2 is the numerator). Let
S = n/d, and w = p/q, all in lowest terms.

**Theorem D (conditional on W).** Let N = b2 n p - a2 d q. This is an integer, and
F = N/(b2 d q) (checked, `a_nonzero_numerator_gives_a_floor`).

(i) If N != 0, then |F| >= 1/(b2 d q).
(ii) If N != 0 and C_F b2 d q < S^2, then |F| > C_F/S^2, so by W the shot from
the crossing is not critical: Delta != 0. (The sign of Delta is not given by W.
It is given by the sign test of note 16 section 8, with F > 0 fast escape and
F < 0 return, which is read there, not re-proved here.)
(iii) For w = u^2 with u rational: N != 0 iff F != 0 iff 2K S is not the square of
a rational number. This holds for every such start when S is a rational
square and 2K is not a rational square.
(iv) For integer S (d = 1), (ii) reads b2 C_F q < S^2. With S >= k q this holds
when b2 C_F < k^2 (scalar form: `the_floor_beats_the_work_bound_when_S_is_large_against_q`).

*Proof of (iii).* F = 0 iff S w = 2K iff S u^2 = 2K iff (u)^2 = 2K/S iff 2K S is
the square of the rational number S u. So F != 0 iff 2K S is not a rational
square. Proof that "12 is not a rational square" (J4): if x^2 = 12 y^2 with
y != 0 in lowest terms, the 3-adic valuation of the left is even and of the right
is odd, a contradiction. In general: 2K S a square iff every prime has an even
valuation in it.

**The grid.** "Denominators bounded by Q": take integer S >= S0, w = p/q with
q <= Q. If 2K S is not a rational square, F != 0, and N != 0 for every such grid
point. The gap |F| >= 1/(b2 q) beats C_F/S^2 once S^2 > C_F b2 Q. So Delta != 0
for all such starts with S above that threshold. For the example (masses 1, 3, 2,
b2 = 1, 2K = 12, C = 17/6 (60/13)^2), 12 C < 27^2, which is the condition 27 q <= S
of note 16 (program: `the_note_16_example_constant_27`).

**Field K_m.** K_m = Q(sqrt(2K S)). It is Q exactly when F can vanish at a
rational start, and a real quadratic field otherwise. F itself is always in Q.
No field of higher degree is needed here: the equation is S u^2 = 2K, one
square root.

## 4. The exceptions are real

If 2K S is a rational square, there are rational starts with F = 0: take
w = 2K/S. Example in the program: masses (1/2, 1/2, 1), K = 2, 2K = 4, S = 4,
w = 1, F = 0, and speed 1 is rational. For these the arithmetic cannot help.

Then Delta = 0 requires eps = c2(d)/S^2 + (smaller) to vanish at order S^-2.
That second-order term is the orbit-averaged quadrupole of the inner binary
(the source of the -3/64 in `planar_phase` for the circular 1,3 binary).
Whether c2(d) != 0 depends on the inner data. It can vanish on a codimension one
subfamily, by the usual magic-angle-type cancellation (not derived here). So
there is no uniform exclusion at F = 0: the exact answer in that case needs the
next terms and the inner data. This is the named sorry N2. A rational start has
inner data that are rational, so c2 is an explicit algebraic number there. Its
zero set and the interplay with rational points is open.

## 5. Later crossings

The question: can Delta = 0 occur at a crossing that is not the first?

- **Analytic side.** W holds at any later outward crossing for which H16 holds
  on its ascent. So |F| <= C_F/S'^2 there too (S' the crossing radius).
- **Arithmetic side.** The first crossing is a rational start, so F is rational
  with a known denominator. A later crossing is the image under the flow. Its
  coordinates are not rational, not known to be algebraic, and F there has no
  known height. Theorem D(i) uses the denominator bound. With no height bound
  there is no floor. Note 132 shows, conditional on its first-leg results,
  that at **integer** radii of returns with large peaks, the 4-tuple of the state
  is far from every real algebraic tuple of bounded degree and height up to R^H
  (by R^-C). It says nothing about whether F vanishes. It means there is no
  small-height exact record there, so Theorem D cannot be run at later crossings
  by finding exact algebraic data. It does not say Delta = 0 is impossible.
  Note 182 was read only for its first section. It restricts approximation at
  crossings in the same way and gives no exact vanishing statement.
- **Is the condition attainable?** For real (non-rational) starts there is no
  reason to exclude it: the set where the orbit lands exactly on the stable
  set is a codimension one set in the phase space, and a continuous path of
  starts can cross it if the sign of Delta at the later crossing changes
  along the path. That sign change is not shown here. For rational starts it
  is the question whether a countable set of rational points meets a codimension
  one set. Nothing here proves it does or does not. This is the named sorry LATER.

Reduction of LATER to two smaller statements, neither shown:

  L1. (analytic) For some rational start of a given mass vector, Delta at the k-th
      outward crossing (k >= 2) is zero. Equivalent: the start lies on the
      pull-back of W^s_loc by the return map. The pull-back is nonempty
      for real starts: **unknown**, needs a backward-in-time return of an orbit
      of W^s_loc to the start family (it is not covered by H16).
  L2. (arithmetic) An effective upper bound for the height of the F-value at the
      k-th crossing, in terms of k and the start. With it the floor argument of
      Theorem D(i) applies as long as F != 0 and F is algebraic. It is not
      even known that F is algebraic there. Without it nothing excludes F
      being within C/S^2 of 0 for a rational start by accident.

## 6. What is proved, what is not

- Proved given H16 and hand joins J1 to J4: Proposition W (section 2); Theorem D
  (section 3), including the grid statement, the example constant 27, and the
  exact criterion: the arithmetic excludes Delta = 0 exactly when 2K S is not a
  rational square (and N != 0), with the stated threshold on S.
- Corrected: the statement as posed ("forces F = 0", "for every rational
  start") is false or ill-posed (section 0, section 4).
- Not shown: N2 (second order at F = 0), LATER, and H16 itself.
- Not claimed: any statement for transverse velocity in which |V|^2 is rational
  but |V| is not (then F = 0 is possible at rational data, see section 3 (iii)).

## 7. Corrected statement

For positive rational masses with K = m1 + m2 + m3 and H16 on the family:
if Delta = 0 at the crossing R = S then |S|V|^2 - 2K| <= C/S^2. Consequently
a rational start with S and |V|^2 of height-bounded denominators, for which
2K S is not a rational square (in particular S a perfect square and 2K not a
rational square), has Delta != 0 as soon as S^2 > C b2 d q. For 2K S a square the
starts with F = 0 are not excluded, and need the second-order term.
