# r2-g4-threshold-float-sanity: is the Herman threshold absurd?

Round 2 leaf, serves [h43 hypotheses and separation](h43-herman-hypotheses-and-separation.md).
Kind: computation. Program: [r2-g4-threshold-float-sanity.chem.py](r2-g4-threshold-float-sanity.chem.py)
(10 theorems, all pass; 1 `sorry`).

**Everything numeric marked "float" is a float run: a guess, not a proof.** The exact steps
are in the program or done by hand below, and are marked so.

**Verdict: reduced.** The family in the task is ill-posed: it is not area preserving. With the
corrected family the threshold is consistent and not contradicted. This round goes further than
round 1 in three ways:

1. The stated constants are tested at their **sharpest** point, the bound (3.55) on the Sobolev
   norm, not only at the threshold. The threshold is loose by a factor near 275. The bound (3.55)
   is loose by a factor between 4.2 and 10. Still not contradicted.
2. The embedding step (3.56) is **proved** here, not quoted: its constant 12 sqrt 210 is exactly
   the Cauchy-Schwarz constant, and "psi vanishes somewhere" has a two-line proof by rotation
   number. Herman 1979 is no longer needed for it.
3. For this family, Herman's periodic weights of 11.11 A.1 hold, so the pair (14, 0.097) is
   licensed here by the printed table. So this is a fair test of that pair.

## Sources and joins

**Sources.**

- Constants c1 = 14, C2 = 0.097, Gamma, (3.53) to (3.56): from the h43 leaf and
  [r2-g4-herman-statement-read](r2-g4-herman-statement-read.md), which read
  Lazzarini-Marco-Sauzin arXiv:1507.02050 sec 3.6. **Not re-read here.**
- The pairs 5.8 / 0.081 (A.2), 5.04 / 0.153 (A.4), the weights u = (1/4, 1/32, 1/192) of A.1, and
  the definition of the C^m seminorms (orders 1 to m): from
  [r2-g4-herman-second-source](r2-g4-herman-second-source.md), which read Herman, Asterisque 144,
  VII 11.1 and 11.11. **Not re-read here.**
- The W^{3,2} norm (|mean psi|^2 + ||D^3 psi||_L2^2)^(1/2) and the inequality
  ||psi - mean||_C0 <= ||D^3 psi||_L2 / (12 sqrt 210): from r2-g4-herman-statement-read (LMS
  comment 2, read there). The inequality is **reproved** here (section 5).
- Greene 1979 (break-up K_c about 0.9716): **not read.** The float run below reproduces it, so
  nothing rests on the quote. Greene's residue criterion is itself not a theorem.
- zeta(6) = pi^6 / 945 (Euler): textbook, **not looked up.**
- Herman's theorem itself: not read, not used. It stays the sorry S of the h43 leaf.

**Joins no program checks.**

- **J1.** The constants above are copied correctly from the two leaves named.
- **J2.** zeta(6) = pi^6 / 945.
- **J3.** The corrected family has the intersection property (it is conjugate by an exact shear
  to the standard map, which is exact symplectic on the cylinder; textbook).
- **J4 (the one sorry).** The golden circle psi_k of the test family satisfies
  psi_k = k psi1 + O(k^2) in W^{3,2}. Float-checked only. It is needed only for the
  *necessary* lower bound on C2 in section 6, not for "not contradicted".
- **J5.** |e(x) - 1| = 2 |sin pi x| with e(x) = exp(2 pi i x). Textbook.

## 1. The family in the task is not exact symplectic

F(theta, r) = (theta + gamma0 + r, r + (k/2pi) sin 2pi theta). Its Jacobian is
[[1, 1], [k cos 2pi theta, 1]], so det = 1 - k cos 2pi theta. At theta = 0 it is 1 - k, not 1
for k > 0 (program: `the_literal_family_is_not_area_preserving`). So the claimed exact symplectic
property is false, and the intersection property is not given. Nothing here decides it either
way. The family cannot serve as the test.

## 2. The corrected family

Take the standard map in (theta, rho): rho' = rho + g(theta), theta' = theta + rho',
with g(theta) = (k/2pi) sin 2pi theta. Put rho = gamma0 + p and r = p + g(theta), the exact
shear (theta, p) -> (theta, p + g(theta)) (g dtheta is exact). Then

  theta' = theta + gamma0 + r,   r' = r + phi(theta, r),
  phi(theta, r) = (k/2pi) sin 2pi (theta + gamma0 + r).

Hand check: r' = p' + g(theta') = p + g(theta) + g(theta') = r + g(theta + gamma0 + r).
So r = rho' - gamma0, the momentum after the kick, and F_k has Herman's form exactly. Join J3
for the intersection property. F_k is defined on the whole cylinder; take delta = 1, so
delta / Gamma = 4 >= 0.123.

## 3. K4(k), exact, and Herman's weights

Each derivative of phi of order m = i + j has sup norm (k/2pi)(2pi)^m = k (2pi)^(m-1). So

  K4(k) = k (2pi)^3 = 248.05 k.

(The task wrote "(2pi)^3 k/(2pi)"; that is off by a factor 2pi.)

**New in this round.** The seminorm of orders 1 to m is k (2pi)^(m-1). So
||phi||_{C^3} = ||phi||_{C^4} / (2pi), ||phi||_{C^2} = ||phi||_{C^4} / (2pi)^2,
||phi||_{C^1} = ||phi||_{C^4} / (2pi)^3. Since 2pi >= 4, (2pi)^2 >= 32, (2pi)^3 >= 192
(program: `the_test_family_has_hermans_periodic_weights`), the weights u = (1/4, 1/32, 1/192)
of Herman 11.11 A.1 hold. The second-source leaf found that LMS used (14, 0.097) for a phi
that is not periodic in r, where A.1 is not licensed. **Here phi is periodic in r, so (14, 0.097)
is the right pair** (by J1), and this family tests it fairly.

**Thresholds in k** (program: `threshold_in_k_for_the_lms_constant`,
`thresholds_in_k_for_the_other_constants`; bounded pi, exact otherwise):

| pair, Gamma | c Gamma^2 | k up to |
|---|---|---|
| A.1 (14), Gamma = 1/4 | 7/8 | 0.003528 |
| A.2 (5.8), Gamma = 1/4 | 29/80 | 0.00146 |
| A.4 (5.04), Gamma = 1/4 | 63/200 | 0.00127 |
| A.1 (14), true golden constant (3 - sqrt 5)/2 | 2.043 | 0.00824 |

All are below 0.9716 / 100.

## 4. Float evidence: break-up and the circle

Scripts were run in the scratchpad (numpy), not kept in the repo. Rerun in this round.

**Greene residues** R = (2 - trace)/4 of the two symmetric orbits (x_0 = 0 and x_0 = 1/2) of
the standard map at P/Q = F(n-1)/F(n), Q = 3 to 233, found by Newton on the Lagrangian
x_{n+1} - 2 x_n + x_{n-1} = g(x_n). Float.

| k | |R| along Q = 3, 5, ..., 233 | reading |
|---|---|---|
| 0.003528 | 1.2e-8, 1.5e-13, then round-off (1e-13 or less) | circle, far inside |
| 0.00824 | 1.6e-7, 1e-11, then round-off | circle |
| 0.5 | 3.5e-2, 8.6e-3, 1.2e-3, 4e-5, 2e-7, then round-off | circle |
| 0.9 | 0.21, 0.17, 0.14, 0.09, 0.05, 0.017, 3.3e-3, 2.2e-4, 2.9e-6, 2.5e-9 | circle |
| 0.9716 | all between 0.242 and 0.266 | critical (1/4) |
| 0.99 | 0.28 growing to 4.5 (Q = 144) and 38 (Q = 233) | no circle |

So the float break-up is at 0.9716. Every threshold of section 3 is below it by a factor 118
(true-constant A.1) to 765 (A.4). A quote error would show as a threshold above break-up. None does.

**The circle itself.** I solved for the golden circle by Newton on its conjugacy:
theta_n = t + n gamma0 + u(t + n gamma0), with
u(t + gamma0) - 2 u(t) + u(t - gamma0) = g(t + u(t)) and mean u = 0, on 256 Fourier nodes
(1024 for k >= 0.5). Residual below 2e-16; the top quarter of Fourier modes is below 1e-16. Then
psi(t + u(t)) = u(t + gamma0) - u(t) gives the invariant graph r = psi(theta) in Herman's
coordinates, sampled on a uniform theta grid by inverting t + u(t). Float.

| k | sup psi | mean psi | D3 = norm of D^3 psi in L2 | W32 / K4 |
|---|---|---|---|---|
| 0.00127 | 1.085e-4 | -7e-9 | 0.01902 | 0.0604 |
| 0.00146 | 1.248e-4 | -1e-8 | 0.02189 | 0.0604 |
| 0.003528 | 3.014e-4 | -5.5e-8 | 0.05283 | 0.0604 |
| 0.01 | 8.55e-4 | -4.5e-7 | 0.1498 | 0.0604 |
| 0.1 | 8.70e-3 | -4.4e-5 | 1.517 | 0.0612 |
| 0.3 | 2.69e-2 | -3.9e-4 | 5.18 | 0.0696 |
| 0.5 | 4.58e-2 | -1.1e-3 | 11.92 | 0.0961 |
| 0.7 | 6.47e-2 | -2.0e-3 | 28.6 | 0.165 |
| 0.9 | 8.26e-2 | -3.3e-3 | 144.0 | 0.645 |

Here W32 = (mean^2 + D3^2)^(1/2), the norm of LMS comment 2.

**Correction to round 1.** Round 1 gave the first-order sup norm as 0.0837 k. The right value is
k / (4 pi sin pi gamma0), in (0.0853, 0.0854) times k (program:
`linear_ratio_of_sobolev_norm_to_k4`). The float sup 3.014e-4 at k = 0.003528 is 0.0854 k. Round 1's
float sup (about 3.0e-4) was right; only its printed linear formula was off.

## 5. The embedding (3.56), proved

Claim (LMS comment 2, now shown): if psi in W^{3,2}(T) and psi vanishes somewhere, then
||psi||_C0 <= ||psi||_{W^{3,2}} / (6 sqrt 210).

*Step 1 (Cauchy-Schwarz; hand, arithmetic in the program).* Let psi have mean m and Fourier
coefficients c_n. Then for every x,
|psi(x) - m| <= sum over n != 0 of |c_n| = sum |c_n| (2 pi |n|)^3 (2 pi |n|)^(-3)
<= ||D^3 psi||_L2 (sum over n != 0 of (2 pi n)^(-6))^(1/2).
The last sum is 2 zeta(6) / (2 pi)^6 = 2 / (945 * 64) = 1/30240 (J2). And
(12 sqrt 210)^2 = 144 * 210 = 30240. So
||psi - m||_C0 <= ||D^3 psi||_L2 / (12 sqrt 210), and the constant is sharp: equality at x = 0
for c_n = |n|^(-6). (Program: `the_embedding_constant_twelve_sqrt_210_is_the_cauchy_schwarz_constant`.)
For one Fourier mode the ratio is 12 sqrt 210 / ((2pi)^3 / sqrt 2) = 0.9915; the float circle gives
0.992 for small k, so it nearly saturates the inequality, as it must.

*Step 2 (psi vanishes; hand, replaces the quote of Herman 1979).* In Herman's conclusion the base
map is f(theta) = theta + gamma + psi(theta) (first component of F on the graph), with rotation
number gamma. If psi > 0 everywhere, then psi >= e > 0 by compactness, so the lift has
f^n(x) - x >= n (gamma + e), and the rotation number is at least gamma + e. Contradiction. The
same with psi < 0. So psi, which is continuous, vanishes somewhere.

*Step 3.* Then |m| = |m - psi(x0)| <= ||psi - m||_C0, so
||psi||_C0 <= 2 ||D^3 psi|| / (12 sqrt 210) = ||D^3 psi|| / (6 sqrt 210) <= ||psi||_W32 / (6 sqrt 210)
(program: `mean_plus_oscillation_gives_six_sqrt_210`). Float: on the circle the ratio
sup psi / (W32 / (6 sqrt 210)) is 0.496 for small k, below 1.

So (3.56) no longer rests on any quoted theorem, only on J2.

## 6. The bound (3.55) tested directly

(3.55) says ||psi||_W32 <= (C2 / Gamma) K4. This is where the constants are tightest.

*First order (hand).* With eps = k/2pi, the graph equation psi(f(theta)) = psi(theta) +
phi(theta, psi(theta)) gives, to first order, psi1(theta + gamma0) - psi1(theta) =
sin 2pi(theta + gamma0). Write psi1 = Im[c e(theta)]: c (e(gamma0) - 1) = e(gamma0), so
|c| = 1 / (2 sin pi gamma0) (J5). So psi ~ eps |c| sin(2 pi theta + const), and

  ||D^3 psi1||_L2 / K4 = (eps |c| (2pi)^3 / sqrt 2) / (eps (2pi)^4) = 1 / (4 sqrt 2 pi sin pi gamma0),

in (0.0603, 0.0604) (program). The float table gives 0.0604 for k up to 0.01, and the mean is
of order k^2, so W32 / K4 tends to this value. Float and hand agree.

*The printed C2 / Gamma* (program: `hermans_c2_over_gamma_exceeds_the_linear_ratio`):

| pair | C2 / Gamma | over 0.0604 |
|---|---|---|
| 0.097, Gamma = 1/4 (LMS as used in h43) | 0.388 | 6.4 |
| 0.097, true golden constant 0.382 | 0.254 | 4.2 |
| 0.081, Gamma = 1/4 (A.2) | 0.324 | 5.4 |
| 0.153, Gamma = 1/4 (A.4) | 0.612 | 10.1 |

Every entry exceeds 4 times 0.0604. So (3.55) holds on the float circle in the whole range below
the thresholds, with a margin of at least 4. W32 / K4 is at most 0.0606 at the sampled k <= 0.05, so the
margin is not eaten by the k^2 terms there. (Float.) Note that W32 / K4 passes 0.254 only between
k = 0.7 and k = 0.9, well above every threshold, where the theorem claims nothing.

*A necessary lower bound on C2 (new; rests on the sorry J4).* For this family, any C2 that makes
(3.55) true for all small k with Gamma = (3 - sqrt 5)/2 must satisfy
C2 >= Gamma / (4 sqrt 2 pi sin pi gamma0), which lies in (0.023, 0.0231)
(program: `any_valid_c2_for_golden_gamma_is_at_least_0_023`). Herman's 0.097 (A.1) is 4.2 times
this. So the printed constant is neither absurd nor far from what this example forces: it is
within one order of magnitude of a necessary value. This is a sharper statement than "the
threshold is 275 times below break-up", because the threshold has no matching lower bound (it
only says when the theorem may be used).

## 7. The sup norm in the strip

LMS bound C2 c1 Gamma / (6 sqrt 210) with (0.097, 14, 1/4) lies in (0.0039, 0.00391) (program).
At the threshold the first-order sup is below 0.0854 * 0.003529 < 3.02e-4, and the float sup
is 3.014e-4: 12.9 times below the bound. The whole circle sits in |r| <= 3.1e-4, far inside
delta = 1. (Program: `bound_on_sup_at_the_lms_threshold`; the comparison uses the first-order
value, and the float run says first order is accurate to 0.1 percent there.)

## 8. Conclusion

- The task's family is not area preserving (shown). The corrected family has the same K4,
  phi periodic in r, and so Herman's A.1 weights hold for it (shown).
- K4(k) = (2pi)^3 k (shown). Thresholds k <= 0.00127 to 0.00824 depending on the pair
  (shown with bounded pi), all below the float break-up 0.9716 by a factor 118 or more (float).
- (3.56) is proved here, apart from Euler's zeta(6) (J2). Its constant is sharp.
- (3.55) holds on the float circle with margin 4.2 or more, for every printed pair. To first
  order in k, any valid C2 must be at least 0.023 (hand, with the sorry J4); 0.097 is 4.2 times that.
- Not contradicted. This is still evidence: it says nothing about maps other than this one, and
  Herman's theorem remains the sorry S of the h43 leaf.

## Corrections to carry

1. The task's family is not area preserving; use section 2.
2. K4(k) = (2pi)^3 k, not (2pi)^3 k / (2pi).
3. The first-order sup of the golden circle is k / (4 pi sin pi gamma0) = 0.0854 k, not 0.0837 k.
4. For h43 and statement-read: (3.56) needs no quote of Herman 1979; section 5 proves it.

## Sorry listing

`uv run chemlean --sorries` on the program lists one:
`any_valid_c2_for_golden_gamma_is_at_least_0_023`, "psi_k = k psi1 + O(k^2) in W^{3,2} for the
golden circle of the test family". It stands for the first-order expansion for every small k.
No other claim of this leaf rests on it.
