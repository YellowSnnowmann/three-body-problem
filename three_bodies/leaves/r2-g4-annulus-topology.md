# r2-g4-annulus-topology: the topological join T, stated precisely

Round 2 leaf for gap G4, serving [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
(step (e), items 1, 3 and 6). Kind: textbook. Program: [r2-g4-annulus-topology.chem.py](r2-g4-annulus-topology.chem.py).

**Verdict: reduced, to strictly smaller statements than the first attempt.** The statement is true, with
two corrections to the wording (section 1). Neither weakens it. The first attempt rested on six theorems,
two of them Jordan-Schoenflies (topological and smooth). This attempt removes both Schoenflies theorems
and the disc-complement fact DC. What is left is the Jordan curve theorem (separation only), and some
basic tools: arcs in open sets, the degree of loops, the inverse function theorem, smooth approximation
with Sard, compact 1-manifolds, and Stokes. The collar of a smooth curve is built by hand. Connectedness
of the middle region is proved by a clopen argument, not read off a disc.

The **missing idea** of round 1 was this. h43 never uses the word "annulus". It needs only that R is a
compact, connected, oriented smooth surface with boundary exactly C' and D, and with interior. That
needs neither Schoenflies nor the classification. The classification CL is still quoted for the word
"annulus" in T(ii)(b), but it is now off the path h43 uses.

The sign is settled as before. The two boundary curves get **opposite** signs, so exactness gives 0 and
never 2 I. It now comes from a direct side rule as well as from Stokes, and the two agree.

## Joins by reading, and sources

Sources: none read in this round. Each item below is a textbook statement, quoted and **not read**,
and is a named sorry in the program.

- **JCT**: Jordan curve theorem in S^2. The complement of a Jordan curve J has exactly two components,
  and J is the boundary of each. (Weaker than Schoenflies, which round 1 used.)
- **ARC**: two points of a connected open subset of a surface are joined by an embedded arc inside it.
- **COV**: loops in T x R are freely homotopic iff they have the same degree. The degree is k when
  the lift of the loop runs from p to p + (k, 0). For a smooth loop it is the integral of d lambda.
  (Covering spaces. Round 1 used this without listing it.)
- **IFT**: the inverse function theorem.
- **WS**: smooth uniform approximation of a continuous function; Sard (regular values are dense); the
  regular value theorem: for a regular value c, {g = c} is a closed smooth curve and {g <= c} is a smooth
  surface with boundary {g = c}.
- **C1M**: a compact smooth 1-manifold without boundary is a finite disjoint union of circles.
- **ST**: Stokes on a compact oriented smooth surface with boundary, with the outward normal first.
- **CL** (for the word "annulus" only): a compact, connected, orientable smooth surface with two
  boundary circles, in whose interior every smoothly embedded circle separates, is S^1 x [0,1].
- Epstein 1966 and Hirsch's *Differential Topology*, named in the task, are **not used** now.

Joins that no program checks: the eight statements above, and the point-set arguments of sections A
to G. Those are written out here in full, and the program checks only their integers and inequalities.
One elementary fact is used without a sorry: removing finitely many points from a connected open
surface leaves it connected (used in G only).

## 0. Notation

Z = T x R, with T = R/Z and coordinates (lambda, r), and the product metric. Z is oriented by
omega = d lambda ^ d r, so omega(u, v) = u_lambda v_r - u_r v_lambda. The boundary orientation puts the
outward normal first. H_L = {r = L}, oriented by growing lambda. pi : R^2 -> Z is the covering, with
lambda~ the lift of lambda. tau_j is translation by (j, 0). J(a, b) = (-b, a) is rotation by a quarter
turn. Z is flat, so J acts on tangent vectors at every point.

A **Jordan curve** in Z is a continuous injective loop; its degree is as in COV. A curve is **essential**
when it is not null-homotopic, that is (COV) when its degree is non-zero. A smooth curve is **oriented by
growing lambda** when its degree is +1. Section B shows this orientation exists.

## 1. The statement, corrected

**T(i) Smoothing.** Let C be a Jordan curve in T x [-1,1] that is homotopic in Z to H_0, and let e > 0.
Then some smoothly embedded circle C' lies in the open e-neighbourhood of C and is homotopic to H_0.

**T(ii) Region.** Let C', D be disjoint smooth essential simple closed curves in Z, both oriented by
growing lambda. Then:

- (a) Z minus (C' u D) has exactly three components: Dn(C'), M and Up(D), named as in section C.
  Exactly one curve lies above the other. Say D lies above C' (D is in Up(C')); otherwise swap names.
- (b') The closure R of M equals M u C' u D. It is a compact, connected, oriented smooth surface with
  boundary exactly C' u D, and its interior M is non-empty. **This is all h43 uses.**
- (b) R is diffeomorphic to S^1 x [0,1]. (This needs CL.)
- (c) **Signs.** Orient Z by omega. Let e_C', e_D be +1 or -1 according to whether the boundary
  orientation of R agrees with growing lambda on C', respectively on D. Then
  **e_C' = +1 and e_D = -1**, and for every smooth 1-form alpha near R

      integral over dR of alpha  =  I(C') - I(D),     I(X) = integral of alpha over X, by growing lambda.

  With the other orientation dr ^ d lambda both signs flip and one gets I(D) - I(C'). The formula in
  the task is this case. In every convention there is s = +1 or -1 with integral over dR of alpha =
  s (I(D) - I(C')). Equal integrals give 0, never 2 I.

**T(iii) Position.** If both curves lie in |r| <= 2, then R lies in |r| <= 2. The task asks for C' in
|r| <= 3/2 and D in |r| <= 2. That is a special case, so the 3/2 is not needed for this step. (h43 needs
the 3/2 elsewhere.)

**Remark on the use in h43.** There D = F(C'), with the push-forward orientation, which has degree +1
(h43 step 2). So T(ii) applies to it.

## A. Separation of the ends (from JCT, ARC, COV)

**Lemma A.** Let C be a Jordan curve in Z of degree k, not 0, with C in |r| <= L. Then the connected sets
{r > L} and {r < -L} lie in different components of Z minus C.

*Proof.* Replacing C by its reverse, take k >= 1. Suppose both sets lie in one component W, which is
open and connected.

1. *A line through W.* By ARC there is an embedded arc alpha : [0,1] -> W from a = (0, L+1) to
   b = (0, -L-1). Let rho+ = {(0, r) : r >= L+1} and rho- = {(0, r) : r <= -L-1}. Both lie in W. Let s1 be
   the last time that alpha is in rho+, and s2 the first time after s1 that alpha is in rho-. Write
   alpha(s1) = (0, r1) and alpha(s2) = (0, r2). Let gamma be the upward ray from (0, r1), then
   alpha on [s1, s2], then the downward ray from (0, r2). By the choice of s1 and s2 these three pieces
   meet only at their ends, so gamma is a properly embedded line in Z. It misses C. Let L* be 1 plus the
   largest |r| on alpha. Then gamma meets {|r| > L*} only in the vertical line lambda = 0.
2. *Lifts.* Let g0 be a lift of gamma to R^2, and gn = tau_n(g0). On g0, lambda~ lies in [-K, K] for some
   K, because the middle piece is compact and the rays are vertical. The lines gn are pairwise
   disjoint, because gamma is embedded. Each is proper, so gn plus the point at infinity is a Jordan
   curve in S^2. No gn meets pi^{-1}(C).
3. *Left and right.* Let Left_n be the component of R^2 minus gn holding the half plane
   lambda~ < n - K, and Right_n the one holding lambda~ > n + K. **They differ.** Suppose not. Then the
   connected sets {r > L*, lambda~ > n}, {r > L*, lambda~ < n} and the two like them below all miss gn,
   and each meets a far half plane. So by JCT the other component lies in the bounded box
   |lambda~ - n| <= K, |r| <= L*. But its boundary is all of gn plus infinity, which is unbounded.
   Contradiction. By JCT, R^2 minus gn = Left_n u Right_n, and tau_1 maps Left_n and Right_n to
   Left_(n+1) and Right_(n+1).
4. *Nesting.* The points (n, r) with r > L* lie in {lambda~ < n+1, r > L*}. That set is connected, misses
   g(n+1), and meets lambda~ < n+1-K. So g_n lies in Left_(n+1). Then Right_(n+1) is connected, misses
   g_n, and contains far-right points of Right_n. Hence **Right_(n+1) is inside Right_n**.
5. *The contradiction.* Take p on a lift of C, with lambda~(p) = x. Then p is in Left_n for
   n > x + K and in Right_n for n < x - K (program
   `a_point_is_left_of_far_translates_and_right_of_far_back_ones`). By the nesting, the n with p in
   Right_n form a set that is non-empty and bounded above. Let m be its largest element. Then p is in
   Left_(m+1). The lift of the loop C that starts at p ends at p + (k, 0), which is in Right_(m+k), and
   that set is inside Right_(m+1) because k >= 1 (program
   `the_translate_of_p_by_the_degree_is_right_of_gamma_m_plus_one`). This lifted path misses g(m+1)
   (step 2), yet it joins Left_(m+1) to Right_(m+1). Contradiction. QED.

Write U_N(C) and U_S(C) for the components holding {r > L} and {r < -L}.

## Collar (by hand from IFT)

**Lemma K.** Let C be a smoothly embedded circle in Z, with unit tangent tau(p) for some orientation, and
let n(p) = J tau(p). Then for small eps > 0 the map Phi(p, s) = p + s n(p) is a diffeomorphism from
C x (-eps, eps) onto an open set U. It is within distance eps of C.

*Proof.* At s = 0 the differential sends the two basis directions to (tau, n). That frame is positive,
since omega(tau, n) = 1 (program `the_rotated_tangent_is_a_positive_normal`). So by IFT, Phi is a local
diffeomorphism near C x {0}, and by compactness near C x [-eps0, eps0]. Suppose Phi is injective on no
C x (-eps, eps). Then there are pairs (p_j, s_j) and (q_j, t_j), different but with the same image, and
s_j, t_j -> 0. Take a convergent subsequence, with limits p and q. Then p = Phi(p, 0) = Phi(q, 0) = q,
and Phi is injective near (p, 0). Contradiction. An injective local diffeomorphism is a diffeomorphism
onto its image, which is open. QED.

The two sides A+ = Phi(C x (0, eps)) and A- = Phi(C x (-eps, 0)) are connected, and each meets every
neighbourhood of every point of C.

**Corollary K'.** If C is smooth and essential, then Z minus C has exactly two components, U_N(C) and
U_S(C), and one side of C lies in each. *Proof.* Each component V of Z minus C is open. It is not closed,
since Z is connected, so its boundary is a non-empty subset of C. Then V meets the collar, and so it
contains a whole side, which is connected and misses C. There are two sides, so there are at most two
components, and by Lemma A at least two. QED. The closure of each component is that component together
with C.

**Side rule.** Let X be a boundary curve of a compact smooth region R, with R near X equal to
Phi(X x [0, eps)) (R on the +n side). Then the outward normal is -n, and omega(-n, tau) = +1, so the
sign of X is +1. If R is on the -n side, the sign is -1 (program
`a_region_on_the_plus_normal_side_gives_sign_plus`).

## C. The three components and the region (T(ii) a, b')

Let C', D be disjoint smooth essential curves. Take collars U' of C' and U_D of D, small enough that
they are disjoint from each other and from the other curve. Write Up = U_N and Dn = U_S.

1. D is connected and misses C', so it lies in Up(C') or in Dn(C'). Say Up(C').
2. Dn(C') is connected and misses D. It contains {r < -L}, which is in Dn(D). So **Dn(C') lies in Dn(D)**.
3. C' lies in the closure of Dn(C'), so it lies in Dn(D) u D, and it misses D. So **C' lies in Dn(D)**.
   Hence C' is not in Up(D): exactly one curve is above the other.
4. Up(D) is connected, misses C', and contains {r > L}. So **Up(D) lies in Up(C')**.
5. With M = Up(C') cap Dn(D), the set Z minus (C' u D) is the disjoint union of the open sets Dn(C'),
   M and Up(D). Each component of M is therefore a component of Z minus (C' u D).
6. *Sides in M.* Let A' be the side of C' in Up(C'). It is connected and misses D. Its closure meets
   C', which lies in the open set Dn(D), so A' lies in Dn(D) and hence in M. In the same way the side B
   of D in Dn(D) lies in M.
7. **M is connected.** Let V be a component of M. Its boundary is non-empty, as Z is connected, and it
   lies in C' u D (step 5). If it meets C', then V meets U' minus C' and so meets A'. The other side
   lies in Dn(C'), which is disjoint from M. Since A' is connected, A' lies in V. Likewise, if the
   boundary meets D, then B lies in V. Let V1 be the component holding A'. Suppose B is not in V1, and
   let V2 = M minus V1. Put X1 = Dn(C') u C' u V1 and X2 = V2 u D u Up(D). These sets partition Z. X1 is
   open: at a point of C' the whole collar U' (A' together with C' and the other side) lies in X1. X2
   is open: at a point of D the collar U_D (B together with D and the side in Up(D)) lies in X2, as B is
   in V2. Both are non-empty, so Z is disconnected. Contradiction. So B lies in V1. Every component
   contains A' or B, so every component equals V1, and M = V1 is connected. It is non-empty, since it
   contains A'.
8. **The region.** The closure R of M lies in M u C' u D (step 7). It contains C' and D, because A' and B
   approach every point of them. Inside U', R is C' together with A', that is Phi(C' x [0, eps)) or
   Phi(C' x (-eps, 0]); the same holds in U_D. So R is a smooth surface with boundary C' u D. It is
   connected (the closure of a connected set), and oriented by omega. It lies in |r| <= L, because
   {r > L} is in Up(D) and {r < -L} is in Dn(C'), so it is compact. This proves (a) and (b').

The only tools used here are Lemma A, Lemma K and point-set topology. There is no Schoenflies theorem,
no Euler characteristic and no classification.

## B. Degree plus or minus one, and the side rule for degree 1 (ST, COV)

Let C be smooth and essential, in |r| < L. Then H_L is in U_N(C), and section C, applied to the pair
(C, H_L), gives a compact region R_cap. Its boundary is C (below) and H_L (above).

- *The cap's sign is -1.* At r = L the outward normal is (0, 1). For a tangent (a, 0) we get
  omega = -a, so as a boundary H_L runs against growing lambda (program
  `the_horizontal_top_cap_has_sign_minus`).
- *Degree.* Orient C in some way, and let k be the integral of d lambda over it and e its boundary sign
  in R_cap. Stokes (ST) for the closed form d lambda gives e k - 1 = 0. So k = e = +1 or -1 (program
  `the_degree_of_an_essential_smooth_simple_curve_is_plus_or_minus_one`). By COV, **every smooth essential
  simple closed curve has degree +1 or -1, and is homotopic to H_0 or to its reverse.**
- *Side rule for degree 1.* With k = 1 we get e = +1 (program
  `a_curve_of_degree_one_has_sign_plus_below_the_cap`). By the side rule, R_cap lies on the +n side of C,
  where n = J tau and tau points along growing lambda. Near C, R_cap lies in U_N(C). So **the +n side of
  a degree-1 curve is the one in Up(C)**.

## D. The signs (T(ii) c)

Orient C' and D by growing lambda. Near C', R lies in Up(C'), which is the +n side by B. So
**e_C' = +1**. Near D, R lies in Dn(D), which is the -n side. So **e_D = -1**. Stokes for d lambda gives
e_C' + e_D = 0 independently, and the side rule agrees with it (programs
`the_two_boundary_signs_are_opposite`, `the_side_rule_and_stokes_agree`). Equal signs would give 2e, which
is not 0 (program `the_two_signs_cannot_be_equal`). Hence

    integral over dR of alpha  =  I(C') - I(D)      (omega = d lambda ^ d r, D above C').

*Check on horizontal circles* r = a < b: d(r d lambda) = -omega, and the boundary integral of r d lambda
is a - b = -Area(R) (program `the_area_identity_has_the_stated_sign_on_two_horizontal_circles`).
Reversing the orientation of Z flips every sign, giving I(D) - I(C'), which is the task's form (program
`the_formula_of_the_task_differs_by_one_global_sign`).

**Use in h43 step 6.** Exactness gives I(C') = I(D), so the boundary integral is I - I = 0 (program
`exactness_gives_zero_with_opposite_signs`). By ST the integral of d alpha over R is then 0. But d alpha
= a omega, with a of one sign and |a| >= m on |r| <= 2, and R has the non-empty open interior M. So the
integral is not 0. This is the contradiction. It does not matter which curve is above, or which
orientation of Z is used, because s only multiplies.

## E. Position (T(iii))

Both curves lie in |r| <= 2. The sets {r > 2} and {r < -2} are connected and miss both curves. By
Lemma A they lie in Up(D), which is inside Up(C'), and in Dn(C'), which is inside Dn(D). So
M = Up(C') cap Dn(D) misses both sets, and R = M u C' u D lies in |r| <= 2 (program
`margins_of_the_chart_statement` records that 3/2 <= 2).

## F. Smoothing (T(i)): from Lemma A, WS, C1M, ST, B and COV

Let C be a Jordan curve in |r| <= 1 of degree 1, and e > 0. Put delta = min(e, 1/2).

1. *A signed distance.* Let f(x) = dist(x, C) for x in U_N(C), and f(x) = -dist(x, C) otherwise. Then f is
   continuous. Off C, components are open, so locally f is plus or minus a continuous function. At C,
   |f| = dist(., C) tends to 0. On {r > 2}, f >= r - 1 > 1. On {r < -2}, which is not in U_N(C) by
   Lemma A, f <= -1.
2. *A smooth level set.* By WS choose a smooth g with |g - f| < delta/3, and a regular value c with
   |c| < delta/3. Then g > c on {r > 2} and g < c on {r < -2} (programs
   `the_smooth_function_is_above_the_level_at_the_top_end`, `..._below_the_level_at_the_bottom_end`).
   Let Sigma = {g = c}. On Sigma, |f| < 2 delta/3 < e (program
   `the_level_set_lies_within_two_thirds_delta_of_the_curve`). So Sigma lies in the e-neighbourhood of
   C, and inside the compact set {dist(., C) <= delta}, which is closed and bounded in the proper space Z.
   So Sigma is a compact smooth curve. By C1M it is a finite union of circles Sigma_1, ..., Sigma_q.
3. *Some circle is essential.* Let R- = {g <= c, r >= -3}. It lies in -3 <= r <= 2. Near Sigma (inside
   |r| < 2) it is a regular sublevel set (WS). Near H_(-3), where g < c, it is {r >= -3}. So R- is a
   compact smooth surface with boundary Sigma u H_(-3). The bottom circle has sign +1 (outward normal
   (0, -1), omega = a; program `the_horizontal_bottom_cap_has_sign_plus`). Stokes for d lambda gives
   (sum of the integrals over the Sigma_i, with boundary orientation) + 1 = 0. So the sum is -1, and some
   Sigma_i has non-zero integral of d lambda, so non-zero degree (program
   `the_level_set_has_total_degree_minus_one`). By COV it is essential. Call it C'.
4. *Class.* By B, C' has degree +1 or -1. Oriented by growing lambda it has degree 1, so by COV it is
   homotopic to H_0. It lies in the e-neighbourhood of C. QED.

If e <= 1/2, then C' lies in |r| < 3/2, which is the case h43 uses. Round 1 used JS0, the discs bounded
by inessential circles (JS1) and DC here. Lemma A and one Stokes count replace all three.

## G. The word "annulus" (T(ii) b): CL, plus JCT

R has genus 0 in this sense: every smoothly embedded circle c in the interior M separates R. *Proof.*
By JCT, S^2 minus c has two components. Removing N and S keeps each connected, so Z minus c has at
least two. Each contains a side of the collar of c (as in K'), so there are exactly two, with one side
in each. If R minus c were connected, a path in R minus c (which lies inside Z minus c) would join the
two sides, and that is impossible. So R is compact, connected and oriented, has two boundary circles,
and has every interior circle separating. By CL, R is S^1 x [0, 1]. h43 does not need this section.

## 2. What is false or ill-posed in the task as written

- "Homotopic to {r = 0}" is read as free homotopy of oriented loops. By B, "essential" is enough up to
  orientation.
- T(ii) needs "essential". Two disjoint small circles side by side make it fail, because then there is
  no compact "middle". In h43, essential comes from step 2.
- T(iii) holds with both curves in |r| <= 2, so the 3/2 is a redundant hypothesis there.
- The orientation sign: "one +1, the other -1" is true. The written form I(D) - I(C') is right for
  dr ^ d lambda, or for D below C'. With d lambda ^ d r and D above, it is minus ours. Either way the
  boundary integral is 0 under exactness.

## 3. Ledger

| Step | Shown by | Sorries it rests on |
| --- | --- | --- |
| Essential Jordan curve separates the ends (A) | lifts, nesting, by hand | JCT, ARC, COV |
| Collar of a smooth curve (K) | by hand | IFT |
| Three components, M connected, R a compact surface with boundary C' u D (C) | clopen argument, by hand | via A, K |
| Degree +-1, and which side is up (B) | Stokes count, program | ST, COV |
| Signs e_C' = +1, e_D = -1, so exactness gives 0 (D) | side rule and Stokes, program | ST |
| R in |r| <= 2 (E) | connectedness, by hand | via A |
| Smoothing (F) | signed distance, level set, Stokes count | WS, C1M, ST, COV |
| R is S^1 x [0, 1] (G, not used by h43) | genus-0 argument | CL, JCT |

`uv run chemlean three_bodies/leaves/r2-g4-annulus-topology.chem.py` gives "not finished (28 theorems;
resting 8 on sorry, 16 on assumptions)" and no errors. `--sorries` lists the eight: JCT, ARC, COV, IFT,
WS, C1M, ST and CL. Of these, h43's chain T(i), T(ii)(a, b', c) and T(iii) rests on seven: all but CL.

## 4. Compared with round 1

- JS0 (topological Schoenflies) is replaced by JCT, which is strictly weaker, and ARC.
- JS1 (smooth Schoenflies) is replaced by the hand-built collar (IFT) and the clopen argument.
- DC is gone. Lemma A and a Stokes count replace it.
- CL is no longer on h43's path. Only the word "annulus" needs it.
- COV, which round 1 used without listing, is now named.
- C1M and IFT are named, but are smaller than what they replace.

What could still be shown here: ARC and C1M have short proofs that could be written out. JCT, WS and ST
are the real textbook load.

## 5. What to change in h43

- In step (e), items 1, 3 and 6, replace "T (textbook)" with "T(i), T(ii)(a, b', c) and T(iii) of
  r2-g4-annulus-topology, resting on JCT, ARC, COV, IFT, WS, C1M and ST".
- In step 6, replace "R is a compact annulus" with "R is a compact connected oriented surface with boundary
  C' u F(C') and non-empty interior (T(ii) b')". Also say that the boundary signs are opposite, so the
  boundary integral is s (I(F(C')) - I(C')) = 0.
- In step 3, use the weaker hypothesis of T(iii): both curves in |r| <= 2.
