# c3-p2-s1-l3. The Liouville gap ladder on the final leg

Serves hard core c3-p2 (exact equality in P2), strategy S1. Kind: new-math.
Status: **reduced.** The lemma as posed is ill-posed (wrong index, a cone that is empty, an
unsupported sign clause). The corrected statement has three parts. All three are proved, given
the expansion of l1 (sorry EXPANSION, which is l1's NF_N and CHART) and Liouville (textbook, hand
proof here). The new idea is a **descent** (section 3). On the set Theorem D cannot touch, the
ladder needs no arithmetic of S at all. One rung, at the first nonzero coefficient, bounds S. It
needs only Liouville for that one number d_N(x'). The ladder does not decide whether a rational
parabolic escape exists. It cuts the question down to three named open pieces (section 5).
Program: [the checks](c3-p2-s1-l3-liouville-gap-ladder.totum.py)
(16 theorems, 3 resting on named sorries: EXPANSION, LIOUVILLE, OPEN).

## Joins by reading, and sources

- [c3-p2-s1-l1](c3-p2-s1-l1-critical-energy-expansion.md): **read in full.** Its corrected L1 is
  the expansion used here. It also fixes the index (sum from k = 4 is right for S F(0), not for
  F(0)), the sign (+3/64), the closed form of d_4, d_5 = 0, and the ring
  Q(m)[sqrt(2K), 1/nu]. Its remainder bound rests on its sorry NF_N.
- [c3-p2-s1-l2](c3-p2-s1-l2-coefficients-are-small-height-algebraic.md): **read in full.** L2a
  (d_4 in Q(r0), degree at most 2, worked irrational example), L2b (d_k in a tower of degree at
  most 16 up to the second Lie level, about k <= 18, by hand), OBS3 (later d_k may hold
  arctan of an algebraic number). Used only to make thresholds effective.
- [p2-rational-start-diophantine](p2-rational-start-diophantine.md): **read**, sections 0 to 5.
  Proposition W, Theorem D, the F = 0 exceptions (N2).
- [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md): **read**, sections 0 to 2
  and the table. Theorem A: on H16, Delta = v - v*(d; S), negative exactly for turns, positive
  exactly for fast escapes. So {Delta = 0} is the graph of v*.
- [c3-p2-s1-l4](c3-p2-s1-l4-exceptional-variety-codimension.md) sections 5 to 9 and
  [c3-p2-s1-l5](c3-p2-s1-l5-beyond-all-orders-remainder.md) sections 0, 8, 9: **read.** Used only in
  section 5, for what is left. Nothing proved here rests on them.
- The previous attempt at this leaf (the file this one replaces): read. Its Theorem L3 and its
  non-square computation are superseded by section 3.
- The Liouville inequality: **textbook, not looked up.** Hand proof in section 1.
- No paper was searched for or quoted. No float run is used.
- Hand joins that no program checks:
  - (J-EXP) the expansion of l1, restated as the sorry EXPANSION (section 1);
  - (J-A) Theorem A of the stable-manifold leaf, with dD/dv = 2 S v > 0 at fixed (x', S);
  - (J-W) Proposition W and Theorem D (i) of the diophantine leaf;
  - (J-ALG) l2's L2a and L2b, for the effective form only;
  - (J-LIOU) the norm proof of Liouville (section 1).

## 0. What is wrong with the lemma as posed

1. **The index.** The lemma writes F(0) = R'^2 + |h|^2/R^2 - 2K/R and starts the sum at k = 4. By
   l1 (section 0, item 1), F(0) = O(S^-3), so the sum for F(0) starts at k = 6. The sum from k = 4
   is right for **D := S F(0) = S w - 2K**, the "F" of Theorem D. I use D throughout.
2. **The cone is empty.** H(x) is at least the height of S, which is at least S. A Liouville
   exponent beta_N for P_N is at least about N/2, because d_k S^(-k/2) has denominator about
   S^(k/2). So S^((N+1)/2) <= C_N H^(beta_N) holds for every state, and the region
   {S^((N+1)/2) > C_N H^(beta_N)} selects nothing (program:
   `the_height_of_the_state_is_at_least_S_so_a_cone_in_H_alone_is_empty`). The height of S has to
   be kept apart from the height of the rest. Then the S-powers can be compared, as in section 2.
3. **The sign clause is unproved as posed, but it holds once Theorem A is read.** The sign of
   Delta is the sign of D - Phi, where Phi(x', S) is the critical value of D (section 1). P_N
   decides it whenever |P_N| exceeds the remainder bound. So the clause needs no new sorry beyond
   EXPANSION (section 2, item 4). The previous attempt left it as the sorry SIGN. That is closed here.
4. **"Every algebraic order" is the wrong aim.** Rungs with S-dependent denominators gain at most
   S^(1/2) each, and odd rungs gain nothing (section 2). The useful form is not a long ladder in
   S. It is the descent of section 3, which uses one rung per state.
5. **It is not a certificate of equality.** No step can certify P_N = 0 for all N, and that is what a
   rational point of Sigma would need. Every certificate here is a certificate that x is **not**
   in Sigma.

## 1. Setting, the expansion, and Liouville

The section state is x = (x', S, w). Here x' = (y, e, b), the inner state, the outer direction
and the transverse data, all rational. S is rational, and w = |V|^2 is rational. D = S w - 2K is
rational with denominator g. By Theorem A, at fixed (x', S) there is one critical speed v*. Let
Phi(x', S) be the value of D there. Since dD/dv = 2 S v > 0 at fixed (x', S, b),

    x in Sigma  iff  D = Phi(x', S),     sign(Delta) = sign(D - Phi(x', S)).     (J-A)

**EXPANSION (sorry, read from l1).** For (x', S) in the compact family of H16 with S >= S0, and
each N >= 4, there are d_4(x'), ..., d_N(x'), independent of S, with d_5 = 0, and C_N, with

    Phi(x', S) = Phi_N + rho_N,   Phi_N = sum_{k=4}^N d_k(x') S^(-k/2),   |rho_N| <= C_N S^(-(N+1)/2).

This is l1's corrected L1. In l1, v is eliminated on the critical shot, so this is an expansion of
the graph Phi. It is not only a bound for orbits on Sigma. That is why a remainder bound off
Sigma comes for free. l1 rests on its sorries NF_N and CHART. Put P_N := D - Phi_N.

**Liouville, norm form (hand proof, J-LIOU).** Let alpha != 0 be algebraic of degree e, let c be a
positive integer with c alpha an algebraic integer, and let |sigma alpha| <= h for the e - 1 other
conjugates (h >= 1). The norm of c alpha is a nonzero rational integer, so

    1 <= c^e |alpha| prod_{sigma != id} |sigma alpha|,   hence   |alpha| >= c^(-e) h^(-(e-1)).

For e = 1 this is |alpha| >= 1/c (program:
`a_nonzero_rational_with_denominator_c_has_size_at_least_one_over_c`). For e = 2 it is
|alpha| >= |Norm| / |alpha'| (program: `liouville_for_a_quadratic_number_through_its_norm`).
General degree is the sorry LIOUVILLE in the program.

## 2. The rung test, and what it is worth off D = 0

**Proposition R (rung N; proved on EXPANSION and J-A).** Let x be rational and N >= 4. Suppose
P_N != 0, P_N is algebraic of degree e, c P_N is integral, and its other conjugates are at most h
in size. If

    c^(-e) h^(-(e-1)) > C_N S^(-(N+1)/2),                                          (R_N)

then x is not in Sigma, and sign(Delta) = sign(P_N).

*Proof.* Liouville gives |P_N| >= c^(-e) h^(-(e-1)) > C_N S^(-(N+1)/2) >= |rho_N|. Then
D - Phi = P_N - rho_N is nonzero and has the sign of P_N (program:
`the_sign_of_P_N_is_the_sign_of_D_minus_Phi_beyond_the_remainder`). Conclude by J-A. QED.

This is the lemma's first and last sentences, in honest form. The "explicit beta_N" is whatever
(c, e, h) are for P_N. What (R_N) is worth depends on where the S-power sits.

1. **Rational d_k, even N, S = s^2 with s whole.** A priori c <= g B^N s^N (B^k d_k integral). So
   (R_N) holds when s > C_N g B^N. Theorem D (rung 3) needs only s^4 > C_F g. Once
   s^3 >= C_F / (C_N B^N), the rung condition implies Theorem D's (program, N = 4:
   `an_even_rung_with_a_priori_denominators_certifies_only_inside_theorem_D`). **So with a priori
   denominators, a higher rung excludes nothing that Theorem D does not already exclude.**
2. **Rational d_k, odd N, S = u whole.** The odd terms put u^((N+1)/2) into c. Against the
   remainder u^(-(N+1)/2), (R_N) reads G C_N < 1, with no S in it (program:
   `an_odd_rung_with_a_priori_denominators_gains_no_power_of_S`). An odd rung never improves as S
   grows.
3. **Exact denominators.** If the actual denominator of P_N is much smaller than the a priori one,
   (R_N) can hold where Theorem D fails. That is the case D = Phi_N + p/c with S^2 << c <
   S^((N+1)/2)/C_N. Such a state is certified off Sigma by rung N. But then the test is just
   "|D - Phi_N| > C_N S^(-(N+1)/2)", an interval test. Liouville adds only that the test is sure
   to succeed when P_N != 0 and the denominator is small. It does not reach states whose D has
   a large denominator with no structure.
4. **The sign clause.** It is Proposition R. It needs no SIGN sorry: J-A gives the sign rule
   exactly (not only at leading order), and EXPANSION bounds Phi - Phi_N for the graph itself.

**Conclusion of section 2.** Off D = 0, the ladder adds nothing uniform to Theorem D. The previous
attempt's finding "the non-square gap falls below the remainder from N about 5" is true for
Liouville applied to P_N with S in its denominator. It is beside the point, because of section 3.

## 3. The descent on D = 0: one rung, no arithmetic of S

Theorem D leaves, among states with S^2 > C_F g, exactly the states with D = 0 (2KS a rational
square, w = 2K/S; its section 4 and the sorry N2). Here the ladder works, and works better than
posed.

**Definition.** For x' outside V_inf := {x' : d_k(x') = 0 for every k >= 4}, let N*(x') be the
least k >= 4 with d_k(x') != 0. (N* != 5, since d_5 = 0.)

**Theorem L3 (proved on EXPANSION and J-A).** Let x be a section state with S >= S0 and D = 0, and
x' not in V_inf. If

    S^(1/2) > C_{N*} / |d_{N*}(x')|,

then x is not in Sigma. Moreover sign(Delta) = -sign(d_{N*}(x')).

*Proof.* D = 0, so x in Sigma iff Phi(x', S) = 0. By the choice of N*, Phi_{N*} = d_{N*} S^(-N*/2)
exactly. If Phi = 0, then |d_{N*}| S^(-N*/2) = |rho_{N*}| <= C_{N*} S^(-(N*+1)/2), so
|d_{N*}| <= C_{N*} S^(-1/2) (program: `one_rung_suffices_once_the_lower_coefficients_vanish`, and
the same at order 8). That contradicts the hypothesis (program:
`the_threshold_is_free_of_the_arithmetic_of_S`). For the sign: D - Phi = -Phi = -d_{N*} S^(-N*/2)
- rho_{N*}, and the first term is larger in size. Conclude by J-A. QED.

**Corollary L3-eff (on J-ALG and LIOUVILLE).** If d_{N*}(x') is algebraic of degree e, with
c d_{N*} integral and conjugates at most h, then the threshold is explicit:

    S^(1/2) > C_{N*} c^e h^(e-1)   excludes x from Sigma.

By l2, e <= 2 for N* = 4 (d_4 in Q(r0)), and e <= 16 for N* <= 18 (L2b, by hand). The threshold
depends on x' only, through its height. It does not depend on S, on whether S is a square, or on
the field of sqrt(S).

**Examples (exact, program).**
- Circular 1:3 binary (masses 1, 3, 2), outer direction in its plane: d_4 = 9/16 (program:
  `circular_one_three_binary_in_its_plane_has_d4_nine_sixteenths`). D = 0 points of Sigma have
  S <= (16 C_4 / 9)^2. Seen from the pole, d_4 = -9/8: S <= (8 C_4 / 9)^2.
- l2's worked start with irrational r0: d_4 = 210573/76880 + (4113/19220) sqrt 2. Its norm is
  45577161/6150400 (program). Its conjugate is below 210573/76880, so d_4 > 5/2 (program:
  `worked_irrational_d4_is_at_least_two_and_a_half`). Then S < (2 C_4 / 5)^2. Here D = 0 forces
  nothing about Q(r0): an irrational d_4 is no obstacle, unlike in section 2.

**Why this is the missing idea.** The lemma (and the previous attempt) applied Liouville to the
whole truncated defect P_N, whose denominator grows like S^(N/2). On D = 0, all lower rungs
vanish identically in S, not just at the state. So P_{N*} is a single monomial, and the
arithmetic moves from P_N (height depending on S) to d_{N*}(x') (height depending on x' only).
The two-adjacent-rungs corollary of the previous attempt is the special case S = s^2 with
rational d_k. It needed neither restriction.

**What it does not reach.**
- **No uniformity in x'.** T(x') = (C_{N*}/|d_{N*}|)^2 blows up as x' nears V_{N*} = {d_4 = ...
  = d_{N*} = 0}. A uniform bound on a compact set K exists only for the order N: if
  K and V_N = {d_4 = ... = d_N = 0} are disjoint, then N* <= N on K (V_N closed, decreasing in N).
  But |d_{N*}| has no lower bound on K. For rational x' of height at most H, Corollary L3-eff
  gives T polynomial in H, if l2's height bounds (its sorries HEIGHT, DEG-k) hold.
- **Effectivity beyond the second Lie level.** If N*(x') >= 19 and the inner orbit is eccentric,
  d_{N*} may involve arctan of an algebraic number (l2, OBS3). Theorem L3 still holds, because it
  needs only d_{N*} != 0. Corollary L3-eff then needs a Baker-type bound in place of Liouville. It is
  not given.
- **The bounded window** S0 <= S <= T(x') on D = 0, and the set V_inf. See section 5.

## 4. Corrected statement

**L3 (corrected).** Assume EXPANSION (l1's L1, on NF_N and CHART), Theorem A and Proposition W
(on H16). Let x be a rational section state, the first outward crossing, S >= S0, with D = S w - 2K
having denominator g.

(a) **Rung test.** For each N >= 4 with P_N != 0: if (R_N) holds, then x is not in Sigma and
sign(Delta) = sign(P_N). This is a finite certificate for TURN or FAST that needs no integration,
only the d_k(x') and C_N.

(b) **Theorem D** (rung 3, read). If D != 0 and S^2 > C_F g, then x is not in Sigma. With a priori
denominators, (a) at N >= 4 excludes no further state (section 2).

(c) **Descent.** If D = 0, x' is not in V_inf, and S > T(x') := (C_{N*}/|d_{N*}(x')|)^2, then x is not
in Sigma, and sign(Delta) = -sign(d_{N*}). T(x') is explicit in the height of x' when d_{N*} is
algebraic (k <= 18 by l2).

Hence

    Z_sec(Q) ∩ {S >= S0}  is contained in  {D != 0, S^2 <= C_F g}
                                     ∪ {D = 0, S0 <= S <= T(x')}
                                     ∪ {D = 0, x' in V_inf}.

The lemma's "Z_sec ∩ cone ⊂ V_N(Q)" is replaced by this. Its V_N = {P_N = 0} is the wrong set,
because it moves with S. The right sets are V_N = {x' : d_4 = ... = d_N = 0}, which do not.

## 5. What is left, and what it means for c3-p2

The existence of a rational parabolic final escape is **not decided.** On first crossings with
S >= S0 it is reduced to three precise open statements (the sorry OPEN in the program):

- **(A) Large denominators.** No rational state with D != 0 and den(D) >= S^2/C_F lies on Sigma.
  This is the generic case: w*(x', S) is a specific real number, and the question is whether it
  is rational. No finite-order algebraic test reaches it (section 2, item 3, and shape (ii) of
  p2-no-algebraic-certificate). It is a transcendence question about Phi.
- **(B) The bounded window.** For x' not in V_inf, Phi(x', .) has no zero at a rational S in
  [S0, T(x')] with 2KS a rational square. For each x' this is a question about finitely many
  zeros of one function of S (finitely many if Phi(x', .) is real analytic and not identically 0,
  which is c3-p2-s3-l1's subject, not checked here). The asymptotics say nothing there.
- **(C) V_inf.** V_inf has no rational point (or is empty). l4 shows, on its sorries, that for
  unequal inner masses the rational points of {d_4 = d_5 = d_6 = 0} are the circular magic angle,
  and that a_8 != 0 there (Q_4 = -7/48). If l4's a_8 is the full coefficient of S^-4 in D (I did
  not check that it includes the transverse and speed-shift terms that l1's order table puts at
  k = 8), then N* <= 8 for every rational x' with unequal inner masses and rational A, s. For equal
  masses l4 has a float run only. l5's model says V_inf, if it had rational points, would lie in
  Sigma. So (C) cannot be dodged.

Not addressed at all: later outward legs after a return (GL). The ladder needs exact rational
data at the crossing, which a later crossing does not have.

## 6. Sublemmas, strictly smaller

1. **EXPANSION** = l1's NF_N and CHART (remainder bound for the graph Phi, uniform on the compact
   family). Sorry.
2. **LIOUVILLE**, general degree. Textbook; hand proof in section 1. Sorry in the program.
3. **(A), (B), (C)** of section 5. Open. (C) for unequal masses reduces, on l4's sorries, to
   checking that l4's a_8 is the full d_8.
4. **Effectivity**: l2's HEIGHT and DEG-k for T(x') polynomial in H(x'), and OBS3 (and Baker) for
   N* >= 19 on eccentric orbits.

## 7. Checks run

`uv run totum three_bodies/leaves/c3-p2-s1-l3-liouville-gap-ladder.totum.py`: 16 theorems, none
false, 3 resting on sorry, 9 on assumptions. It prints the threshold factor 16/9 for the circular
1:3 binary. `--sorries` lists exactly: EXPANSION
(`the_critical_value_has_the_expansion_of_l1_with_a_uniform_remainder`), LIOUVILLE
(`liouville_for_algebraic_numbers_of_any_degree`), and OPEN
(`a_rational_first_crossing_on_sigma_with_large_S_is_decided`, which is (A), (B), (C), not a step
of Theorem L3). Not run, as instructed: ruff, pytest, `general_theorem.totum.py --sorries`.
