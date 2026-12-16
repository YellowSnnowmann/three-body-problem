# r2-g2-m1-circular-launch-j4-order-audit: audit of J4 by an exact normal form

Serves g2-m1, kind computation. Program:
`r2-g2-m1-circular-launch-j4-order-audit.totum.py` (about 40 s; 18 theorems, 4 rest on `sorry`).

**Status: refuted (J4 as stated), with a corrected statement. Nothing about Lemma L is proved.**
Rule B of `m1o-equal-mass-circular-launch.md` is false for the series J at p = 7 and p = 11.
It is exact for a smaller family, and the residue (5.1) is right. So the range (iii) argument of
that leaf does not stand as written.

## Joins by reading, and sources

Read in this task: the leaf `m1o-equal-mass-circular-launch.md` (all), note 129 (all),
note 124 (all), note 74 (sections 1 and 2, head of 3). Not read: notes 130, 181, 127, 128.
No outside paper. No float is used as proof. A float run was made only outside the program,
to test the Kepler map numerically (see section 2); the program replaces it by an exact check.

Joins that no program checks:

1. **J-a (hand).** Planar slice. The spatial series J, on planar data, is the planar series.
   Reason: the reflection x3 -> -x3 is a symmetry of H. The zero-mean primitive is unique, so each
   generator is even. A bracket of two even series, restricted to the fixed set, is the bracket of
   the restrictions. Held as a `sorry`.
2. **J-b (hand).** The mean is the average over the flow of Hi. It does not depend on the chart.
   Poincare variables are used here; note 74 uses its own chart. Held as a `sorry`.
3. **J-c (hand, checked).** Truncation. Take order o and x, y degree d = a + b. Then o + 6d is
   non-decreasing under every bracket (section 3). So a term with o + 6d > N never reaches the circle at
   order <= N. The program shows the same J with weight 3 in place of 6 (theorem
   `truncation_by_x_y_degree_is_safe_at_p_7`).
4. **J-d (hand).** The base point gives Y and conj(Y) independent rational values, and the same for the
   two momentum combinations. A nonzero value there is a nonzero polynomial. So a pole found there is a
   pole of the polynomial, hence at generic real data.
5. **J-e.** Primes p = 7 and 11 are run in the program. p = 13 was run once outside (first pole at 38 =
   2p + 12, same modes). Nothing is shown for all p.
6. The model is the one of notes 74 and 129 as I read them: H = Hi + f B + U, J = P^-1 (f B + Z) / f,
   inner bracket scaled by 1/nu, outer by 1/f, orders 2l + 2 for a tide, 2 for f B, +1 for an outer
   bracket. Masses 1/2, 1/2, c = 4 (c = 5, 3/2, 10 give the same poles at p = 7, run outside).

## 1. What was asked, and the answer

Question: at p = 3 mod 4 (p = 7, then 11), does every term of J with denominator p^j and two exceptional
divisions have order >= 4p + 3 + 3j? Do the bracket pairing two odd-frequency generators and the
pull-back save an order?

Answer, in four lines (all exact, planar slice, equal masses):

- **For pairs of exceptional strands the count is right and tight.** With only the tides l >= p - 1
  (p = 7: l = 6, ..., 14) the first pole of valuation <= -j, outside the modes +-2p, is at exactly
  4p + 3 + 3j = 34, 37 (and 40 offline) at four base points. Neither the pairing bracket nor the
  pull-back saves an order.
- **The residue (5.1) is right at j = 1.** The tide l = 2p alone has its pole at order 33 in the modes +-14.
  In the full series the modes +-14 have no term below 33, and the p^-1 part at 33 is the same number mod p
  as for the single tide.
- **But the rule leaves out a partner.** A strand with two exceptional divisions can pair with a
  non-exceptional odd generator of low order, for example the quadrupole. That gives p^-j at order
  2p + 9 + 3j, not 4p + 3 + 3j. At p = 7: first poles at 26, 29, 32 for j = 1, 2, 3, against 34, 37, 40.
- **So the leaf's claim fails for J.** At p = 7, p J has a term of valuation -3 at order 32, which is below
  N' = 33. The claim "p^j J is integral through N' and its residue is (5.1)" is false for j = 1 (poles
  of valuation -1 at 26 and -3 at 32 below 33) and for j = 2 (valuation -3 at 32 < 36). For every
  p > 5 the early pole at 2p + 9 + 3(j+1) lies below 4p + 2 + 3j (they tie at p = 5), so the same failure is
  expected for all j at p = 7, 11, ... (shown only at p = 7, j <= 3, and p = 11, j = 1).

The word "two exceptional divisions" is not the issue. The counterexample has exactly two (orders 14 and
17, both at k = 7), denominator p^(2-1) = p, and order 26 < 34. The derivation of rule B assumed that the
partner strand is itself a frequency-p input. It is not.

**Scope of the refutation (audit note).** What is refuted is the integrality of J, summed over all modes
at the launch point (lambda = 0), with residue (5.1). The early poles sit in the modes +-(p-3), +-(p-1),
+-(p+1), not in 0 or +-2p, so rule B read literally (terms at frequency 0 or 2sp only) is not contradicted.
The leaf's section 5.2 reads J at one point without separating modes, so its argument is. If the clock
could be made to separate modes, only the modes 0 and +-2p would matter. This audit does not compute the
mode k = 0 on its own, and does not show that such a separation is impossible. Notes 130 and 181 were not read.

## 2. The program, step by step

The model is planar (see J-a), at the exact circle xi = 0, at equal masses. The tides are
U_l = -c M_l |q|^l P_l(cos psi) R^(-l-1), with M_l = 2^-l for l even and 0 for l odd. So only
l = 2, 4, ..., exist, with orders 6, 10, 14, 18, 22, 26, 30 at p = 7.

**Variables.** (Lambda, lambda) and the complex Poincare pair (x, y) = (xi, xi-bar), with
Hi = -nu / (2 Lambda^2), nu = 1/4, so the frequency is Lambda^-3. A term is a coefficient times
w^k x^a y^b Lambda^(m/2) Y^c r^n A^i B^j, with w = exp(i lambda), Y = Y1 + i Y2, r = 1/R, and A, B
the two momentum combinations i conj(V) and -i V. The structure constants of the bracket {F,G}' =
-i {F,G} are then rational. The outer dependence is kept exactly (no jets). Only x and y are cut.

**Kepler.** q is written with zeta = w exp(S), S = (x~ g zeta - y~ g zeta^-1) / 2, g = sqrt(1 - x y / (4 Lambda)),
x~ = x / sqrt(Lambda), q = Lambda^2 [ (1 - u) zeta + (y~^2 / 4) zeta^-1 - y~ g ]. Checks in the program:

- The second time derivative of q is -q / r^3 as an exact series identity through degree 5, and
  q q-bar = r^2.
- The bracket used is canonical for this chart: {q, q-bar}' = 0, {q, p}' = 0, {q, p-bar}' = -2, with
  p = nu Lambda^-3 K q. This fixes the sign of {x, y}' = 2/nu. (My first sign was wrong; a float
  finite-difference check of the map, done outside, and then this exact one, found it.)
- Jacobi holds on three sample series that use all variables.
- The Legendre coefficients satisfy the generating function up to degree 12.
- A float test of the tide series against the exact potential at one point agrees to 5e-8. This is
  evidence only, done outside the program.

**Lie series.** For m = 3, 4, ... take the oscillating part D1 of the order-m term, set chi = Lambda^3 D1 / k,
and replace H by exp(ad chi) H, where {X, Hi}' = k Lambda^-3 X. Then Hf = f B + Z. Checks: after the run
only k = 0 terms remain from order 3 up; P^-1 (Hi + Hf) - Hi returns the original H exactly; J begins with
B and its order-6 mean is -(c/16)/f r^3, the mean quadrupole at the circle.

**Reading J.** J on the circle is the part with a = b = 0 at Lambda = 1, r = 1. It is read at four rational
base points (Y, A, B). Valuations are exact p-adic valuations of Fractions.

## 3. Why the truncation is safe (J-c, hand)

Put Phi = o + 6 (a + b). Take two terms F, G with orders o_F, o_G and x, y degrees d_F, d_G.

- An (x, y) contraction in {F, G} needs d_G >= 1 and gives order o_F + o_G and degree d_F + d_G - 2. Then
  Phi(result) - Phi(F) = o_G + 6 (d_G - 1) >= 0, since every partner has o_G >= 6 (a tide, or a
  generator of one).
- A (lambda, Lambda) pair keeps all degrees. A bracket with Hi, and the division by k, keep the degree.
- An outer bracket adds one order and keeps the degrees.

By symmetry the same holds against G. So Phi never decreases along any chain of brackets. A term with
Phi > N cannot become a term with a = b = 0 at order <= N. The program also runs weight 3 (keeping many
more terms) at N = 26, tides {2, 6} and all tides, with the same J.

## 4. Results at p = 7 (planar slice, exact)

Theorems `rule_B_is_exact_...`, `single_2p_tide_...`, `full_series_has_poles_...`.

**All tides, orders <= 33.** J is p-integral below 26 at all modes (four base points). First order with
valuation <= -j outside the modes +-14:

    base (Y,A,B)   j=1  j=2  j=3     rule B says
    (2,2,1)        26   29   32      34   37   40
    (3,1,1)        26   29   -
    (5,2,3)        26   29   32
    (2,3,5)        26   32   32

(The entries vary only where a coefficient happens to vanish at that base point.) The modes at order
26 are k = +-4, +-6, +-8, that is +-(p-3), +-(p-1), +-(p+1).

**Tides l >= p - 1 only (6, 8, 10, 12, 14), orders <= 37.** Outside the modes +-14, first pole at 34 for
j = 1 and 37 for j = 2, at all four base points. A longer run to order 40 gave 40 for j = 3 at one base
point (outside, not in the program). The leaf's bound is attained with equality. So for two exceptional
strands, one order of margin is exactly what there is.

**The tide l = 14 alone.** No pole below 33; at 33, valuation -1 in the modes +-14. In the full series the
modes +-14 have no term at all below 33. At 33, the p^-1 part mod p, as a number at the base points
(3,1,1) and (5,2,3), is the same for the full series and for the single tide (this is (5.1) for j = 1).
Outside the program the same was seen at j = 2 (order 36), where the full series and the single tide agree
on the p^-2 part where it is nonzero.

**Where the early poles come from.** Take tides {2, 6} only: the same poles at order 26, same polar part
mod p as the full series. Drop the quadrupole (tides 6, 8, ...): none, as above. Drop one generator at a
time from the pull-back: only chi_6 and chi_17 are needed. Adding the tide l = 4 (order 10) gives a first
pole at order 30 (outside the program). The chain is:

- tide l = p - 1 = 6, order 14, frequency 7, linear in x: the numerator is divisible by p (loss 1). So
  chi_14 = D / 7 is integral.
- a bracket with f B gives order 17. Its numerator is not divisible by p (the angular factor is
  G^(p-1) x, not a p-th power, so B0 does not kill it). The second division gives chi_17 with p^-1.
- in J = P^-1 (f B + Z), the term {{f B, chi_6}, chi_17}: orders 2 + 6 + 1 (outer bracket) + 17 = 26. The
  contraction {x, y} joins chi_17 (linear in x, k = 7) with chi_6 (linear in y, k = -1, odd frequency).

In general: first exceptional strand at order 2p + 3, partner chi_(o_b) of order o_b, one outer bracket
with f B, so the pole sits at 2p + 6 + o_b. For the quadrupole o_b = 6. Each further f B bracket and
division adds 3 and one power of p. So p^-j appears at 2p + 9 + 3j.

## 5. The residue of the early pole (p = 7 and 11)

At order 2p + 12 (j = 1) the p^-1 part of J on the circle is a polynomial in (Y, A, B). Write
Z1 = B and Z2 = Y^2 A. The program checks, for the six modes, that the three coefficients of (c,0,2),
(c+2,1,1), (c+4,2,0) are proportional to

    k < 0:  (3, 2, -1)     that is  (Z1 + Z2)(3 Z1 - Z2)
    k > 0:  (1, -2, -3)    that is  (Z1 + Z2)(Z1 - 3 Z2)

at p = 7 (order 26, all tides) and p = 11 (order 34, tides {2, 10}, modes +-8, +-10, +-12). With V = V1 + i V2,
h = Y.V and L = Y x V (R = 1): Z1 + Z2 = 2 Y L, and 3 Z1 - Z2 = -2 i Y (2h + i L). So the residue of each
mode is L (2h + i L) for k < 0 and L (2h - i L) for k > 0, times Y^(-k + 2) times a number mod p. The
numbers differ with the mode and with p (p = 7: 5, 2, 6 for k = -8, -6, -4; p = 11: 1, 1, 5 for k = -12, -10,
-8, after dividing out the common factor). I have no formula for them.

The launch has lambda = 0 (q = (1,0,0) in note 129), so the modes are not separated: J at order 2p + 12 is the
sum over k of these residues. It is a nonzero polynomial in the data (its monomials differ), so a failing arc
would have to lie in its zero set, and then in the zero sets of the later residues too.

## 6. What this does to the leaf

- J4 as sketched (rule B for J) is false at p = 7 and p = 11. The 4p + 3 + 3j bound is right only for the
  family of two exceptional strands.
- Section 5.2 of the leaf (the contradiction from (5.1)) is not a proof: it needs p^j J to be integral
  through N' and to vanish mod p below N', and that fails at p = 7 already at j = 1.
- The leaf's "proved-conditional" for Lemma L, range (iii), should be read as **open** until a new clock is
  made to work. Ranges (i) and (ii) of that leaf do not use J4 and are not touched here.
- The residue (5.1) is still correct as the part of J in the modes +-2p. An argument that treats the
  modes one by one would still need a reason why they separate. At w = 1 they do not.

## 7. Corrected statements, and what is left

Each is precise. The first is computed; the others are `sorry`.

- **C1 (computed, exact).** p = 7, c = 4, equal masses, planar slice, orders <= 33: the first order with a
  pole of valuation <= -j in the modes |k| != 14 is 26, 29, 32 for j = 1, 2, 3 (base points (2,2,1) and
  (5,2,3)). With tides >= p - 1 only: 34, 37 for j = 1, 2. For p = 11, tides {2, 10}: p-integral below 34
  and a p^-1 pole at 34 in the six modes of section 5.
- **C2 (open, all p).** For every prime p >= 7 and j >= 1, on the planar circle at equal masses: J is
  p-integral below 2p + 12; its p^-j part at 2p + 9 + 3j is carried by the quadrupole and the tide p - 1;
  its p^-1 part has the form of section 5. Held as the `sorry` `the_pole_law_for_every_prime`. The
  smallest p where the pattern failed outside is p = 5, where the first pole is at 25 = 2p + 15 (p = 5 is
  too small for Lucas' theorem in the form 4p = (4, 0)).
- **C3 (open, 3D).** The same in the spatial series with tilt. The planar slice gives a nonzero polynomial
  (J-a), so the spatial residue is a nonzero polynomial too. Whether the zero set meets the tilt
  hypothesis (1) of note 129 is not known. This is `tilted_launch_residue_is_nonzero_and_closes_range_iii`.
- **C4 (S3 replacement).** The fallback S3 of the leaf should be: compute the residues at 2p + 9 + 3j for
  j = 1, 2, ... exactly (the quadrupole times the tide p - 1) and show that no algebraic arc kills them
  all, with the sum over k at w = 1. The data of section 5 are the first step.
- **C5 (check of J-a, J-b).** A spatial normaliser (a six-variable inner chart with inclination) at p = 7
  would test J-a directly. It is larger; not attempted.

## 8. Float runs and checks

No float run is used as proof. Outside the program: a float finite-difference test that the Poincare map
is canonical, a float test of the tide series against the exact potential, and the runs for p = 13,
j = 2 at order 36, tides with l = 4, and c = 5, 3/2, 10. Their results are reported above as evidence,
not as theorems. Per the instructions, ruff, pytest and `--sorries` on `general_theorem.totum.py` were not
run.
