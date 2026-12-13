# r3-k6-herman-intersection-property-on-band: every essential curve in A_1 meets its image

Round 3 leaf, serves k6-herman, kind reduction. Program:
[r3-k6-herman-intersection-property-on-band.chem.py](r3-k6-herman-intersection-property-on-band.chem.py)
(19 theorems, none false, 6 named `sorry`, the rest exact arithmetic on `given` hypotheses).

**Verdict: proved-conditional.** The implication "(i), (ii), (iii) give F(C) meets C for every
essential simple closed curve C in A_1" is shown, down to four textbook facts (AP, PER, ANN, J-reg).
The flux hypothesis (ii) is **not** shown. It is the join WIND of h42 (the winding of the
re-rotation angle is 0), and it is the only physical input that is still open. The task needs
four corrections (section 8). The main ones: (a) the proof does not use F*omega = omega as the
primary tool, it uses it only to make the flux independent of C (it also gives det DF > 0);
(b) the statement is about topological curves, so a smoothing step AP is needed and was missing;
(c) the density must be C^1, not only continuous, for the Stokes step as written; (d) (ii) is
equivalent to a weighted mean condition on phi along one circle (section 5), which gives a
simple necessary test.

## Joins made by reading, and sources

**Read** means I opened the text in this worktree and followed it. **Quoted** means I repeat a
claim of another file and nothing here checks it.

- [r2-g4-stokes-intersection](r2-g4-stokes-intersection.md): **read in full.** Steps 1 to 5 are
  reused in section 4. Its joins J-top, J-stokes, J-wind are textbook, not machine checked.
- [r2-g4-density-one-sign](r2-g4-density-one-sign.md): **read in full.** The density formula
  a = 2 pi p^5 (1+eta)/|W_t| rests on D (note 184 sec 4, **quoted**, not re-derived) and on R1 to R3.
- [r2-g4-exactness-period-join](r2-g4-exactness-period-join.md): **read in full.** Claims 1 to 5
  and the toy map are reused. Its joins J1, J2, J5, (B), (C) are **quoted**. The proof body of
  the slice bound (C), from r2-g3-slice-not-parallel-to-L-along-segments, is **not read**.
- [r2-g4-embedding-injective](r2-g4-embedding-injective.md): **read the head and statement.** Gives
  injectivity of F if |phi_lambda| + |phi_r| <= 1/4 (the proof works for any bound below 1).
- [h43-herman-normal-form](h43-herman-normal-form.md): **read** sections 3 to 4 (window, inverse
  chart, the split phi = P1 + P2). R1 to R3 **quoted** through it.
- [r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md): **read the head and sections 1 to 2.**
  Its open item SUP (uniformity of the C_N in d) is inherited here.
- Herman, Lazzarini-Marco-Sauzin: **not used.** Nothing here concerns Herman's theorem itself;
  this leaf only supplies one hypothesis of it.
- Textbook, from memory, not looked up: Poincare lemma and H_1 of the annulus, Green-Stokes, Jordan
  curve theorem, polygonal approximation of Jordan curves. No float run is used.

Joins that no program checks:

- **WIND (open, physical).** The circle-valued re-rotation angle has winding 0 on the loop
  {r = 0} of the band 2d <= t <= 5d. Equivalent to hypothesis (ii). Rests on (C) of G3, quoted.
- **AP.** A Jordan curve in the closed band with image disjoint from it can be replaced by a smooth
  one in the open band (section 6). Textbook, named `sorry`.
- **PER.** Periods of a closed C^1 one-form on the annulus (section 3). Textbook, named `sorry`.
- **ANN.** The region between two disjoint smooth essential curves is a compact annulus, and
  Green-Stokes holds on it. This is steps 3 and 4 of r2-g4-stokes-intersection, with J-top,
  J-stokes. Named `sorry`. The sibling leaf r3-k6-herman-topology-sources sets these against real
  texts; I did not re-read it for this file.
- **J-reg.** The density is C^1 (it is C^4). Section 2. Named `sorry`.
- **D, S, R1 to R3, (B), J1, J2, J5.** Inherited, quoted.

## 1. Setting, and the statement with all quantifiers

T = R/Z. Chart (lambda, r) of h43. Put A_1 = T x [-1,1] and Omega = T x [-2,2].

Data and hypotheses:

- **(R) Regularity of the form.** omega = a dlambda ^ dr on Omega, with a of class C^1 and a > 0
  at every point of Omega. (The task says: continuous, a >= m > 0. The uniform m is not needed;
  see section 8.)
- **(F) The map.** F : A_1 -> Omega, F(lambda, r) = (lambda + gamma0 + r, r + phi(lambda, r)),
  phi of class C^2 (in h43 it is C^4), and F injective.
- **(i)** F*omega = omega on A_1.
- **(ii)** Flux zero: c(F; C0) = 0 for C0 = {r = 0}, with c defined in section 3.
- **(iii)** |phi| <= 1/2 on A_1.

**Claim.** Under (R), (F), (i), (ii), (iii): for every simple closed curve C (continuous, not
necessarily smooth) in A_1 that is homotopic in A_1 to {r = 0}, F(C) meets C. Here F(C) may leave
A_1; it lies in |r| <= 3/2.

The injectivity in (F) holds if |phi_lambda| + |phi_r| <= eps for some eps < 1 on A_1
(r2-g4-embedding-injective, read: it states eps <= 1/4 but says the proof works for every eps < 1).
Whether Herman's smallness (threshold 29/80 of r2-g4-herman-second-source) implies this depends on
which norm that threshold is stated for. I did not check the norm convention, so injectivity is kept
as a separate hypothesis of the Claim. (An earlier draft of this leaf compared 1/4 with 29/80 as if
both bounded the same quantity and called 1/4 "stronger". That comparison was not justified and is
withdrawn.) With phi = O(p^(N-3)) in C^4 the C^1 bound holds for p small (section 7).

## 2. What (R), (F), (i) give for free

1. **F(A_1) lies in |r| <= 3/2** (from (iii)): |r + phi| <= 1 + 1/2
   (`the_image_of_the_unit_band_stays_in_the_stokes_band`). So the working band |r| <= 2 of the
   Stokes step has room 1/2 to spare. This is the only use of (iii) in the proof, besides
   the injectivity hypothesis.
2. **DF is invertible.** From (i), det DF(x) a(F x) = a(x), both a positive, so det DF > 0
   (`pullback_of_a_positive_density_has_positive_jacobian`). So F maps a C^1 immersed curve to an
   immersed curve and an embedding in the task's sense is automatic once F is injective.
3. **Winding is kept.** If C winds once, the lift of the first component of F o C is the lift of
   C plus gamma0 + r, and r is single valued along C. So F(C) winds once
   (`the_first_component_adds_a_single_valued_function_so_the_winding_is_kept`).
4. **A primitive exists and is C^1.** Put A(lambda, r) = integral from 0 to r of a(lambda, s) ds and
   alpha0 = -A dlambda. Then
   d(-A dlambda) = -A_r dr ^ dlambda - A_lambda dlambda ^ dlambda = a dlambda ^ dr. alpha0 is C^1
   because a is C^1 (A_lambda = integral of a_lambda). **This is where a in C^1 is used.** For a
   merely continuous a the one-form alpha0 is not C^1 and Green-Stokes as quoted does not apply.
   The density of the actual problem is C^4: the ambient two-form is smooth, M is a C^5 graph, the
   inverse chart T is C^5, so the restricted form has C^4 coefficients (join J-reg, read in
   r2-g4-density-one-sign sec 2, "T is C^5, T_r is C^4").

## 3. The flux, and why it does not depend on the curve or the primitive

For a C^1 simple closed curve C in the interior of A_1 of winding 1, oriented by growing lambda:

    c(F; C) = integral over F(C) of alpha0  -  integral over C of alpha0.

Put beta = F*alpha0 - alpha0. It is a C^1 one-form on A_1 (F is C^2). Then
d beta = F*omega - omega = 0 by (i). So beta is closed.

**Period lemma (PER).** Let k be the period of beta on C0. Then beta - k dlambda is closed with
period 0 on the generator of H_1 of the annulus, hence exact (Poincare lemma on discs and
homotopy invariance of the line integral). So every C^1 loop of winding 1 has period k.
Hence **c(F; C) = c(F; C0) for every such C.**

**Independence of the primitive.** Another primitive is alpha0 + kappa with kappa closed on Omega.
The flux changes by the period of kappa over F(C0) minus its period over C0. Both loops have winding 1
in Omega, so both periods are k' * 1 and the change is 0
(`flux_is_the_same_for_every_primitive`). So hypothesis (ii) may be stated with any C^1 primitive,
in particular with the section primitive theta = u dq + rho V dY of h42 restricted to M, which is
what the winding join talks about.

**Link to the winding join.** r2-g4-exactness-period-join, Claim 4, gives for the orbit-space return
c(F; C) = -2 pi |l| w(C), with w the winding of the re-rotation angle psi on C, **conditional on its
joins J1, J2, J4, J5, (B)**. The period of theta equals that of alpha0 by the previous paragraph, up
to a positive constant from the units and the orientation of the chart. So
(ii) holds iff w = 0 iff the winding join of h42 holds on the loop {r = 0}. The unit factor and the
orientation sign do not change "zero or not". The winding is zero when the slice vector keeps a
nonzero part perpendicular to L along the orbit segments from {r = 0} (Claim 5 there, from
hypothesis (C) of G3). **Neither is shown here.** (ii) is the open input WIND.

## 4. Proof of the Claim for smooth curves

Let C be a C^1 simple closed curve in the interior of A_1, winding +1 (reverse it if -1; both sides
of the flux change sign). Suppose F(C) is disjoint from C.

1. By section 2, F(C) is a simple C^1 immersed closed curve, winding +1, in |r| <= 3/2 inside Omega.
   C is in |r| <= 1. Both lie in Omega, where alpha0 is defined.
2. By section 3, c(F; C) = c(F; C0) = 0 using (ii).
3. **Annulus and Stokes (ANN).** By the Jordan curve theorem on the cylinder, one curve lies above the
   other; the region R between them is a compact annulus with nonempty interior B, boundary C union
   F(C), and R lies in |r| <= 2 (the ends {r > 2}, {r < -2} lie on one side of both curves). This is
   steps 3 of r2-g4-stokes-intersection, which I read and reuse. Green-Stokes for alpha0 gives
   I := integral over R of omega = s (integral over F(C) of alpha0 - integral over C of alpha0),
   s = +1 or -1. By step 2, I = 0 (`stokes_leaves_no_room_for_a_nonzero_area_integral`).
4. **Positivity.** a is continuous and positive on the compact R, so a >= a0 > 0 on R, and B is open and
   nonempty, so I >= a0 area(B) > 0 (`a_positive_density_on_a_nonempty_open_set_has_positive_integral`).
   This contradicts I = 0 (`the_integral_cannot_be_both_zero_and_positive`).

So F(C) meets C. This is exactly r2-g4-stokes-intersection with its hypothesis (b) proved from
(i) and (ii) in place of assumed, and with the primitive made explicit.

## 5. A direct formula for the flux, and a necessary test

Take C = C0 = {r = 0}. Then A(lambda, 0) = 0, so the integral of alpha0 over C0 is 0, and F(C0) is the
curve lambda -> (lambda + gamma0, phi(lambda, 0)). Therefore

    c(F; C0) = - integral over lambda in [0,1] of A(lambda + gamma0, phi(lambda, 0)) dlambda,
    A(lambda, y) = integral from 0 to y of a(lambda, s) ds.

This is minus the a-weighted signed area between C0 and F(C0). Consequences, all shown:

- If phi(., 0) >= eps > 0 everywhere, A >= m eps with m = min a, so c <= -m eps < 0 and (ii) fails
  (`a_one_sided_shift_on_the_zero_circle_has_nonzero_flux`). The same for phi(., 0) <= -eps.
  The toy map F = (lambda + gamma + r, r + eps) is the case a = 1.
- So (ii) **forces** phi(., 0) to vanish somewhere or change sign: F(C0) meets C0 directly. That is
  consistent with the Claim and gives a cheap sanity test: on any numerical run (a float run,
  evidence only), a sign-definite phi(., 0) on the zero circle falsifies (ii).
- (ii) does not say phi(., 0) = 0; only that its weighted mean vanishes.
- (ii) **cannot be dropped:** Claim 3 of r2-g4-exactness-period-join says that an invariant essential
  curve forces c = 0, and the toy map shows that (i), (iii) and the C^4 smallness of phi do not
  give c = 0. So derivative smallness alone does not give the intersection property (G4 item 3).

## 6. From smooth curves to topological curves (AP)

The Claim is for every simple closed curve C in A_1 homotopic to {r = 0}, as Herman's theorem needs.
Suppose C is such a curve with F(C) disjoint from C.

1. C and F(C) are compact, so delta = dist(C, F(C)) > 0. F is uniformly continuous on A_1.
2. Shrink: s_e(lambda, r) = (lambda, (1 - e) r). Then s_e(C) lies in the interior of A_1, is a simple closed
   curve homotopic to {r = 0}, and is within e of C. For e small, s_e(C) and F(s_e(C)) are disjoint
   (by 1 and uniform continuity).
3. Approximate s_e(C) uniformly, within a distance below the new positive gap, by a smooth simple closed
   curve C' in the interior of A_1 (polygonal approximation of a Jordan curve on a fine grid, then
   smoothing the corners). Close curves are homotopic. Again C' and F(C') are disjoint for fine enough
   grid. This contradicts section 4.

This is the named `sorry` AP. It was missing from the task, which spoke of "every simple closed
curve" but supplied a proof (r2-g4-stokes-intersection) for smooth curves only. The step is standard
but its quantifier order matters: the grid size depends on C, which is fine because the Claim
is a statement for each C.

## 7. The hypotheses with their constants, and d

All of this uses the notation of h43-herman-normal-form: W = p^3 omega~ = a(t) + b(lambda, t),
Omega0'(t) = -(3/2) K (rho/2)^(3/2) t^(-5/2), m_d = value at 5d, M_d = value at 2d, mu = m_d/2.

**Sign of a (part of (R)).** a = 2 pi p^5 (1+eta) / |W_t| with |W_t| >= 3 m_d/4 > 0 and |eta| <= 1/2
(r2-g4-density-one-sign, parts 1 to 3, conditional on D, S, R1 to R3). Hence

    pi p^5 / M'' <= a <= 4 pi p^5 / m_d on |r| <= 2,    M'' = M_d + m_d/4.

For the Stokes step only a > 0 and continuity matter; p^5 is a positive constant and does not enter.

**Window.** The strip |r| <= 2 lies in 3d < t < 4d if p^3 <= mu d/8 = m_d d/16 (h43 part 2). With
m_d = c5 d^(-5/2), c5 = (3/2) K (rho/2)^(3/2) 5^(-5/2), this reads

    nu := p^3 d^(3/2) <= c5/16 = (3/32) 5^(-5/2) K (rho/2)^(3/2)

(`the_window_condition_is_a_condition_on_nu_alone`). The constant is about 1.68e-3 K (rho/2)^(3/2)
(a decimal value of an exact expression). So the hypotheses (R) are a condition on nu only. That
agrees with the change of scale of r3-k6-herman-d-uniformity.

**(iii), the size of phi.** From h43 part 3, phi = P1 + P2, P1 = p^-3 tau^ Q, P2 = p^-3 [b(lambda_+, T)
- b(lambda, T)], with |Q| <= M'' <= (5/4) M_d (the points T + s tau^ stay in the band). So

    |phi| <= p^-3 ( (5/4) M_d |tau|_0 + 2 |b|_0 ).

If |tau|_0, |b|_0 <= C_N p^N (R1 and R3, N free), then |phi| <= C_N (5 M_d/4 + 2) p^(N-3), and (iii)
holds as soon as C_N (5 M_d/4 + 2) p^(N-3) <= 1/2
(`the_c0_bound_on_phi_is_below_one_half_when_tau_and_b_are_small`).

- **Fixed d:** M_d is a constant, so (iii) holds for p <= p0(d), with N = 4 enough (p^1).
- **d >= p^s:** M_d = (3/2) K (rho/2)^(3/2) (2d)^(-5/2) <= A p^(-5s/2), so (iii) needs
  p^(N - 3 - 5s/2) C_N small; N >= 4 + 5s/2 makes the exponent at least 1
  (`the_exponent_budget_for_d_at_least_p_to_the_s`). This **assumes C_N does not grow with 1/d**, which
  is the open item SUP of r3-k6-herman-d-uniformity. If C_N grows like d^-j, add j s to the
  exponent budget. Not shown here.
- The C^1 condition for injectivity, |phi_lambda| + |phi_r| <= eps < 1, follows in the same way from
  ||phi||_{C^1} <= C p^(N-3) (h43 part 3 and r3-k6-herman-c4-estimates-explicit), with the same budget.
- The hypothesis (i) F*omega = omega for the return map in the chart needs only J1, J2, J4, J5 and (B)
  (exactness leaf, Claim 4(i)). It needs no condition on d beyond (B), that is the strip lies in the
  domain U, which is the window condition above.
- **(ii) has no constant.** It is zero or not. Nothing in d or p can make a nonzero flux small
  enough: c = -2 pi |l| w, with w an integer. So the problem is not quantitative.

## 8. Corrections to the task

1. **(i) is used less than the task suggests.** The proof of section 4 needs the exactness d alpha0 = omega
   and (ii). F*omega = omega is used for three things: the closedness of beta (so the flux is the same
   for all C), det DF > 0, and nothing else. Without (i), (ii) would have to be assumed for every C
   (that is hypothesis (b) of r2-g4-stokes-intersection), not just for C0.
2. **a must be C^1, not only continuous,** for the primitive alpha0 to be C^1. The remedy is J-reg
   (a is in fact C^4). The uniform lower bound m is not needed, since a is continuous and positive on
   a compact set. But "a >= m > 0 with m depending only on d" is true (m' p^5), and gives a rate if
   wanted.
3. **The topological quantifier.** The proof is for smooth curves; the extension is AP (section 6).
4. **The task's (iii)** says "F is within p^N of a map with tau = O(p^N)". What is used is only
   |phi| <= 1/2 on A_1 plus injectivity, and |phi| = O(p^(N-3)), not O(p^N): one factor p^-3 is
   lost (h43 sec 4, same correction as in r3-k6-herman-c4-estimates-explicit sec 0 item 4).
5. **"F(C) lies in |r| <= 2" is true with room:** it lies in |r| <= 3/2.
6. **The intersection property is not enough for Herman by itself.** The Claim gives F(C) meets C for
   essential C. Herman's theorem also needs the C^4 norm of phi small, twist exactly 1 (it is: the first
   component is lambda + gamma0 + r), and the Diophantine condition on gamma0. Those are other leaves.

## 9. What is shown, and what is not

Shown by hand or by the program, from the joins at the top:

1. Sections 2 and 3: F(A_1) is in |r| <= 3/2, det DF > 0, the winding of F(C) is 1, the flux is the same for
   every C and primitive, c(F; C0) is minus a weighted signed area.
2. Section 4: (R), (F), (i), (ii), (iii) give the intersection for smooth C.
3. Section 5: a necessary test and the non-removability of (ii).
4. Section 6: the reduction from topological curves to smooth ones, modulo AP.
5. Section 7: the explicit conditions on nu = p^3 d^(3/2) and on the exponent N.

Not shown:

- **(ii), that is WIND.** The one open physical input. It rests on (C) of G3 and on J1, J2, J5, (B).
  If WIND fails, the Claim is false in general: the toy map has all of (R), (F), (i), (iii) and no
  intersection.
- AP, PER, ANN, J-reg as formal statements (textbook).
- D, S, R1 to R3, SUP (inherited).
- That the actual return map has |phi_lambda| + |phi_r| < 1 with explicit constants (see
  r3-k6-herman-c4-estimates-explicit).

## 10. Checks run

    uv run chemlean three_bodies/leaves/r3-k6-herman-intersection-property-on-band.chem.py
    uv run chemlean --sorries three_bodies/leaves/r3-k6-herman-intersection-property-on-band.chem.py

Result: "not finished (19 theorems; resting 6 on sorry, 13 on assumptions)". No false claim. The six
named `sorry` are: AP, PER, ANN, WIND, J-reg, and the final assembly that waits on them. Not run: ruff,
the full test suite, `--sorries` on `general_theorem.chem.py` (this leaf is not linked from it).
