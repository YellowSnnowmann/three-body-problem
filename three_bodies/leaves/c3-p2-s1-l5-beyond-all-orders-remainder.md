# C3-P2, S1, L5. The remainder beyond all orders of the gap ladder (round 2)

Serves strategy S1 (gap ladder on the final leg) of core problem c3-p2 (exact equality in P2).
Kind: new-math. Status: **reduced.** As posed, the lemma is ill-posed, and its last inequality
points the wrong way. Round 2 corrects one step of round 1, proves a new non-degeneracy result,
refutes a uniform order 8, and narrows "is V_inf empty?" to a statement about finitely many
phases on each fibre.
Program: [the checks](c3-p2-s1-l5-beyond-all-orders-remainder.chem.py). It has 19 theorems.
5 rest on named sorries and 3 on assumptions. They are listed in section 8.

## Joins by reading, and sources

- `c3-p2-s1-l1-critical-energy-expansion.md`, sections 0 to 4: **read.** This gives the ladder
  variable (D = S F(0) in powers of S^(-1/2) at fixed section data d = (y, e, b)), d_7 and NF_N.
- `c3-p2-s1-l4-exceptional-variety-codimension.md`, all of it: **read.** It gives Q_2, Q_3,
  kappa_l, C_circ and C_ap, and the section-7 sketch that Prop. S below now proves.
- Round 1 of this leaf (same file names, now overwritten): **read.** Its sections 2, 6, 7 and 8
  are kept in short form in section 7 below.
- `p2-equality-is-stable-manifold.md` and `r2-g5-p2-first-return-defect-all-orders.md`:
  **not re-opened** this round. I know them only through l1, l4 and round 1.
- GMPS arXiv 2207.14351: **not read.** Neishtadt, Press and Teukolsky, Heggie: **named only.**
  Nothing rests on them.
- Watson's uniqueness theorem and Nevanlinna-Sokal (Borel summability) are **stated from
  memory and not re-read.** They are used only to explain why BS-S is open.
- Lindemann-Weierstrass is **from memory.** It is used only in the round-1 conditional,
  section 7.
- Float runs: none in this round. I started a float check of the first boundary term (section 2)
  but it did not finish within the time limit, so no number here comes from it.

Hand joins that no program checks:

- (H-MOD) The first-order model: a rigid inner Kepler orbit, outer motion on the monopole
  parabola through the section, first order in the tide. The nonlinear problem is not treated.
- (H-IBP) The oscillatory part of the model defect has the boundary-term expansion of section 2.
  It has a finite order and a remainder of the next order, and every term is linear in zero-mean
  phase primitives of the tide. This is the model case of NF_N in l1. Sorry.
- (H-ORD) The step sizes of the order table (section 2), worked out by hand. The program only
  enumerates them.
- (H-RA) Real analyticity of a parameter integral, and the log lower bound near a crossing
  (section 3). Standard. Sorry.
- (H-SEC) In the model the secular part of the defect is exactly -2/mu_out times the averaged
  tidal potential at the section. The work of a frozen-orbit potential is a potential difference.

## 0. Verdict

The lemma: on V_inf, Delta = A exp(-c (S/a)^(3/2)) (1 + o(1)) with A a Melnikov amplitude. If A
has no rational zero, the ladder excludes S/a >= C (log H)^(2/3).

1. **The last implication is backwards.** This is proved and kept from round 1:
   |A| exp(-c L) > C H^-beta forces L < (log|A| - log C + beta log H)/c. That is an upper bound
   on S/a.
2. **Correction to round 1.** Round 1 said "A = 0 on V_inf". That was proved for a different
   series: the expansion in 1/nu at a fixed section, with the secular part left out. The
   lemma's V_inf belongs to the expansion in S^(-1/2) at fixed d. There each coefficient a_k
   mixes several powers of 1/nu with the secular term. Since nu^2 = m/a^3 is rational, those
   pieces can cancel arithmetically. So round 1 proved "A = 0" only on a smaller "graded" set,
   V_inf^gr. On V_inf itself, whether the remainder is zero or of e^(-z) type is open (BS-S,
   section 6).
3. **New, proved (Prop. S, modulo standard real analysis).** For every bound inner orbit,
   positive inner masses and direction N, some secular coefficient kappa_l Q_l (l >= 2) is
   non-zero. This closes the sorry of l4 section 7. As a corollary, V_inf^gr is empty in the
   model.
4. **New, refutation.** l4 section 7 says "the circular magic angle dies at a_8". That is false
   when the outer angular momentum h is not zero. The S^-4 coefficient also carries a tangential
   (torque) boundary term of the quadrupole, of relative size h/(nu S^2). There is an exact point
   with a_4 = a_5 = a_6 = a_7 = a_8 = 0 (section 4). So no uniform ladder order of 8 or less exists.
5. **New, proved in the model (Prop. F, modulo H-IBP).** Fix all section data except the inner
   phase. Then V_inf meets that phase circle in a finite set, with at most as many points as the
   zeros of a_(2 l0) on the circle. So V_inf has empty interior along every phase circle.
6. **Reduced.** "V_inf is empty in the model" becomes V-PH: none of the finitely many phase
   roots of a_(2 l0) on a fibre makes every later a_k vanish. This is open. No point of V_inf
   and no uniform order is known.

## 1. Setting and the two expansions

Section state x = (d, S) on an outward leg. Here d = (inner state y, direction N at the section,
outer angular momentum b with |b| = h, masses), as in l1. Write F_p2 = S F(0), and a_k(d) for the
coefficient of S^(-k/2). The ladder: P_N(x) = sum_(k <= N) a_k(d) S^(-k/2). The Liouville step
forces P_N(x) = 0 when S is large against the height. So V_N = {a_k(d) = 0 for k <= N}, and V_inf
is the intersection of all the V_N. This is a condition on d alone.

Round 1 instead fixed the section and expanded the oscillatory part in 1/lambda, with
lambda = nu T_S. That series is graded by powers of 1/nu, and its coefficients do not hold the
secular part. Its "all coefficients vanish" condition, V_inf^gr, says that the secular part
and every 1/nu-order of the oscillatory part vanish separately. Clearly V_inf^gr is a subset of
V_inf, and the reverse inclusion is not known.

## 2. The order table, and the torque term at k = 8

Model defect: F(0) = (2/mu_out) int_0^inf V.grad_Y W dt. W is the tidal potential, and F' = 2 V.T.
Split W = <W> + W^osc, where < > is the mean over the inner mean anomaly M.

- **Secular part (H-SEC).** int V.grad<W> dt = -<W>(Y0). With
  <W_l> = -m3 mu kappa_l <|q|^l P_l(q^.N)> / R^(l+1), this term in F_p2 is
  (2 m3 mu / mu_out) sum_l kappa_l Q_l S^(-l). That is k = 2l, and it is exact in S.
- **Oscillatory part.** Let W^ be the zero-mean M-primitive of W^osc. Then
  d/dt (V.grad W^) = V'.grad W^ + V.(grad grad W^).V + nu V.grad W^osc. So

      int_0^inf V.grad W^osc dt = -(1/nu) V0.grad W^(Y0, M0) + (next boundary terms).       (2.1)

  Split V0 = R' N + U, with U perpendicular to N and |U| = h/S. The radial piece
  R' d_R W^ ~ S^(-1/2) S^(-l-2) moves k up by 3. The tangential piece U.grad W^ ~ h S^(-l-3)
  moves k up by 4, since its size relative to the secular term is h/(nu S^2). Each later step
  moves k up by 3 (R', R'', V' or V V), by 4 (the turning of N, at rate h/R^2), or by 2 (the
  expansion of v = sqrt(2K/S - h^2/S^2), and h^2/R in R''). (H-ORD.)
- **Parity.** A +3 step changes the number of R' factors by one. The +4 and +2 steps keep it.
  So k is odd exactly when the term has an odd power of v. Those terms carry sqrt(2K).

The program enumerates this table (theorems `orders_4_5_6...`, `order_7...`, `order_8...`,
`odd_orders...`, `even_orders...`):

| k | pieces |
| --- | --- |
| 4 | secular quadrupole only (Q_2) |
| 5 | nothing (a_5 = 0) |
| 6 | secular octupole only (lambda Q_3) |
| 7 | radial first boundary term of the quadrupole only (l1's d_7) |
| 8 | secular hexadecapole (kappa_4 Q_4) **and** the tangential first boundary term of the quadrupole |
| odd | oscillatory only |
| even >= 8 | secular and oscillatory together |

**Correction to l4 (section 2 there).** l4 writes a_8 = C (1 - 3 nu) a^4 Q_4. That leaves out the
torque term. l4's own join J-AV controls only up to an energy residual of S^(-9/2), which is k = 7
in F_p2 units. So the formula went beyond what l4 had shown. With the torque term,

    a_8 = (2 m3 mu / mu_out) [ kappa_4 Q_4 + (1/nu) * (tangential boundary factor, linear in b) ].   (2.2)

Section 4 gives the explicit form on circular orbits.

## 3. Prop. S: the secular coefficients never all vanish

**Proposition S.** Take any inner Kepler orbit O with 0 <= e < 1, masses m1, m2 > 0 and a unit
vector N. Then kappa_l Q_l(O, N) != 0 for some l >= 2.

*Proof.* Put beta_1 = m2/m and beta_2 = -m1/m, and

    Phi(R) = sum_i m_i < 1 / |R N + beta_i q| > - m / R,    R > 0.

By the Legendre expansion, sum_i m_i (-beta_i)^l is m for l = 0, 0 for l = 1, and mu kappa_l for
l >= 2 (program, l = 0, 1, 2, 4). So, for R above R_c = max|beta_i| a (1 + e),

    Phi(R) = mu sum_(l >= 2) kappa_l Q_l R^(-l-1)        (convergent).

Suppose every kappa_l Q_l is 0. Then Phi = 0 on (R_c, inf).

Let Xi be the set of R > 0 with R N on one of the curves O_i = -beta_i O. Each O_i is a scaled
ellipse, and the origin (the focus) lies inside it. If N is not in the orbit plane, the ray meets
the plane only at 0, so Xi is empty. If N is in the plane, a ray from an inside point meets each
convex curve once, so Xi has at most two points. Off Xi, Phi is real analytic. The integrand is
holomorphic in R near any compact interval that avoids Xi, uniformly over the orbit, and so is
its time average (H-RA).

- *Xi empty.* Phi is analytic on (0, inf) and zero near infinity, so it is zero everywhere. But
  as R -> 0+, the averages tend to sum_i m_i <1/|beta_i q|>. That limit is finite, since
  |q| >= a(1 - e) > 0. Meanwhile m/R -> inf, so Phi -> -inf. Contradiction.
- *Xi non-empty.* Let R* = max Xi. Phi is analytic on (R*, inf), so it is zero there. Let x(t) be
  the orbit curve through R* N at time t*, with speed at most w. Then
  |R N - x(t)| <= (R - R*) + w |t - t*|, so the average of 1/|R N - x| is at least
  (2/(P w)) log(1 + w tau/(R - R*)), which tends to inf. The other terms are positive and m/R* is
  finite, so Phi -> +inf as R -> R*+. Contradiction. QED

The proof covers e = 0 and equal masses (where the odd kappa_l vanish), and does not use
transversality. **It is not uniform.** l0(d) = min{l : kappa_l Q_l != 0} has no bound: for equal
masses l4 reports, from a float run (evidence, not proof), a real point with Q_2 = Q_4 = Q_6 = 0.

**Corollary.** V_inf^gr is empty in the model. Every point of V_inf^gr would need the secular
part to vanish identically, and Prop. S rules that out.

## 4. Refutation: the circular magic angle survives a_8

Circular inner orbit of radius r in the plane (u1, u2), with phase theta and mean motion nu.
Write N1 = N.u1, N2 = N.u2, rho^2 = N1^2 + N2^2 = 1 - cos^2 i, and
g = Im[ e^(2 i theta) (N1 - i N2)^2 ]. The program checks the identity

    P_2(q^.N) - <P_2> = (3/8) dg/dtheta,

so W^_2 = -m3 mu r^2 (3/8) g(N) / R^3.

- a_4 = 0 at cos^2 i = 1/3 (Q_2 = (1 - 3Z)/4). a_5 = 0. a_6 = 0 because Q_3 = e Np G = 0 at
  e = 0, for any masses.
- a_7 is proportional to R' d_R W^_2, which is proportional to g. So a_7 = 0 iff g = 0, that is
  theta - psi = 0 or pi/2 (mod pi), where N1 - i N2 = rho e^(-i psi).
- By (2.1), the torque term in F_p2 at S^-4 is (2 m3 mu/mu_out)(3 r^2 h / (8 nu)) U^.grad_N g, where
  U^ is the unit tangential direction. Write A = e^(i theta)(N1 - i N2) = a1 + i a2 and
  B = e^(i theta)(U1 - i U2) = b1 + i b2. Then g = 2 a1 a2 and U^.grad_N g = 2 (a1 b2 + a2 b1).
  On the branch a2 = 0 this is 2 a1 b2, with |a1| = rho. It is non-zero unless b2 = 0 (program).
- The hexadecapole mean is <P_4> = P_4(0) P_4(1/sqrt 3) = -7/48 (program, from Wallis means).
  With X = (1/2) U^.grad_N g,

      a_8 = (2 m3 mu / mu_out) [ kappa_4 r^4 (-7/48) + (3 r^2 h / (4 nu)) X ].

  This vanishes iff h X = (7/36) kappa_4 r^2 nu.

**Exact point (program).** Take r = 1, m = 4 (so nu = 2), equal masses (kappa_4 = 1/4),
N = (rho, 0, N3) in the frame (u1, u2, n) with rho^2 = 2/3 and N3^2 = 1/3, theta0 = 0, and
U^ = (0, -1, 0). Then a2 = 0, b2 = 1 and X = rho, and a_8 = 0 needs h rho = 7/72, that is
h^2 = 49/3456. At this point a_4 = a_5 = a_6 = a_7 = a_8 = 0. Any S >= S0 with
v^2 = 2K/S - h^2/S^2 > 0 gives a section state. The masses are fixed, so m3 is free.

Notes.

- For every mass ratio, the cancelling h is at least (7/144) sqrt(3/2) r^2 nu. That is small
  next to the outer scale, so the outer periapse p/2 = h^2/(2K) sits deep inside the binary.
  This does not matter for the one-sided ladder, which only uses R >= S. It does put these
  orbits outside any family whose periapse stays outside the binary, as in H16, if the ladder
  is used there.
- Rational points are **not** settled. In the example h is irrational but h^2 is rational, which
  is possible for rational Y and V. But the direction of U, the phase condition and h together
  give a Diophantine system like l4's C_ap curve. I did not solve it.
- What this changes. l4 says that on the rational points of {a_4 = a_5 = a_6 = 0} with
  lambda != 0, which are exactly C_circ, the ladder ends at a_8. That holds only when the torque
  term vanishes (h = 0, or b2 = 0). In general the ladder must go to k >= 9.

## 5. Prop. F: finitely many phases on each fibre

Write dbar for d without the inner phase M0: the orbit elements, N, b and the masses.

**Proposition F (model; H-MOD, H-IBP).** a_k(dbar, M0) = u_k(dbar) + o_k(dbar, M0), where u_k is
the secular coefficient (zero unless k is even) and o_k has zero mean in M0. So for k0 = 2 l0(dbar),
a_k0(dbar, .) is not identically zero, and V_inf meets {dbar} x circle in at most
#{zeros of a_k0(dbar, .)} points. That number is finite.

*Proof.* By H-IBP, each oscillatory boundary term is linear in a zero-mean M-primitive of the
tide, or in its Y-derivatives, taken at (Y0, M0). So it has M0-mean 0, and the mean of a_k is u_k.
By Prop. S, u_k0 != 0, so a_k0 is not identically zero. It is real analytic in M0, because Kepler
motion is analytic in M for e < 1. A real-analytic function on the circle that is not identically
zero has finitely many zeros. QED

The secular part depends only on dbar. So "average the ladder over the phase" is an exact way
to read off u_k. For e > 0, a_k0 is a rational function of (cos E0, sin E0) (round 1, Prop. 5,
closure by hand). The zeros of a_k0 on a fibre are then roots of a polynomial of bounded degree,
so their number is bounded uniformly in dbar once k0 is fixed.

## 6. What stays open, stated exactly

- **V-PH (decides L5.8).** For every dbar, and each of the finitely many M0 with
  a_k0(dbar, M0) = 0, some a_k(dbar, M0) with k > k0 is non-zero. Section 4 shows this needs
  k >= 9 in some cases. The free data are dbar (about 8 real dimensions after scaling) and
  M0 (one). After Prop. F, each new order is one more analytic condition on a set of dimension
  at most dim(dbar). So V_inf is expected to be empty, but nothing proves the conditions
  independent. A counterexample would need a point where every order cancels. None is known.
- **BS-S (the remainder on V_inf).** If V_inf is not empty, is F1(d, S) identically 0 for large S,
  or of e^(-z) type with z of order nu S^(3/2)? Round 1's Laplace argument does not settle this:
  it works at fixed S in 1/nu. Hand computation: in the one-sided endpoint integral, continued in
  D_S (S = p (1 + D_S^2)/2), the saddle and pole at D = +-i cross the Borel ray exactly on
  arg D_S = -+pi/6. That is an opening of exactly pi in z = nu c (D_S + D_S^3/3). This is the
  borderline case of Watson's theorem (stated from memory), so Gevrey asymptotics alone do not
  give uniqueness. The lemma's form exp(-c (S/a)^(3/2)) is the natural size of such a remainder.
  But no mechanism that produces one is known, and no argument excludes one.
- **HG (from round 1).** The height growth of a_k. It decides the ladder budget.

## 7. Kept from round 1 (short form)

- Branch points of the parabolic time law at D = +-i, t = +-(2/3) i c from periapse (program).
  The closed first quadrant of complex time from the section has no singularity.
- The two-sided (Melnikov) amplitude, the splitting of the outgoing and inbound parabolic rays,
  has exponent nu tau_* with tau_* = p^(3/2)/(3 sqrt K). S enters it only through a phase. In a
  Kepler-phase model it has no zero at algebraic data off {gamma = 0} (Lindemann-Weierstrass,
  conditional on MEL). This belongs to the return defect Theta, not to Delta.
- The ladder budget: Lambda = nu T_S must exceed a power of H, not a power of log H (heuristic,
  given HG).

Round 1's Proposition 1 ("A = 0 on V_inf") is withdrawn as a statement about V_inf. It stands
for V_inf^gr, which section 3 shows is empty.

## 8. Corrected statements and sorries

- **C1 (proved, elementary).** The lemma's inequality |A| exp(-c L) > C H^-beta bounds L from
  above. It cannot exclude large S/a.
- **C2 (proved, modulo H-RA).** Prop. S. As a consequence, V_inf^gr is empty in the model.
- **C3 (proved in the model, modulo H-IBP and H-ORD).** The order table. The coefficients a_4, a_6
  are secular, a_5 = 0, and the odd a_k are oscillatory. a_8 = hexadecapole + torque term.
- **C4 (refutation, exact given C3).** On C_circ there are real points with
  a_4 = ... = a_8 = 0, for example h^2 = 49/3456 in section 4. The statement "the circular magic
  angle dies at a_8" (l4 section 7) is false when h != 0.
- **C5 (proved in the model, modulo H-IBP).** Prop. F: on each phase circle V_inf is finite.
- **Open:** V-PH (whether V_inf is empty), BS-S (the remainder on V_inf), HG, MEL+LW.

`uv run chemlean three_bodies/leaves/c3-p2-s1-l5-beyond-all-orders-remainder.chem.py` reports
19 theorems, 5 resting on sorry and 3 on assumptions. `--sorries` lists exactly:

- `the_secular_coefficients_never_all_vanish` (H-RA, the analytic half of Prop. S);
- `a_nonconstant_analytic_function_on_the_phase_circle_has_finitely_many_zeros` (H-IBP);
- `v_inf_is_empty_in_the_model` (V-PH, open);
- `the_remainder_on_v_inf_is_zero_or_beyond_all_orders` (BS-S, open);
- `the_two_sided_amplitude_has_no_zero_at_algebraic_data_off_gamma_zero` (MEL+LW, from round 1).

Checked without sorry: the Legendre weights (l = 0, 1, 2, 4) and kappa_4 >= 1/4; the order table
up to k = 30; the circular quadrupole primitive identity; <P_4> = -7/48; the torque factor on the
branch where a_7 = 0; the exact point with a_4 to a_8 zero; the branch points; and the direction
of the lemma's inequality.

**Next leaf.** Push the circular magic-angle family to k = 9 and k = 10. a_9 holds the radial
octupole boundary term (zero at e = 0) and the v-corrected radial quadrupole term. a_10 holds the
second boundary step. On the 1-parameter real family of section 4, test whether a_9 and a_10
can vanish too. If they can, there is a real point of V_10. That would be strong evidence
against a uniform order, and the obvious start for a search for a point of V_inf.
