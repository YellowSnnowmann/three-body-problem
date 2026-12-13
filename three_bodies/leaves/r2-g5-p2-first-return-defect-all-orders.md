# G5-P2. The first-return defect Theta, to all orders in 1/S

Serves g5-p2 (the sorry GL of [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md)).
Kind: new-math. Status: **reduced. The claim as posed is ill-posed and, as a claim about S, not
supported. A corrected statement is proved (conditional), and the open core is named.**
Exact algebra: [the program](r2-g5-p2-first-return-defect-all-orders.chem.py)
(15 theorems, 10 without sorry, 5 named sorries).

## Joins by reading, and sources

- `p2-equality-is-stable-manifold.md`, sections 1 to 3, 5.2, 6.1, 8 (H16, Theorems A and B, the
  averaging step, the read-out F, Proposition E): **read.** Everything here is relative to H16, which
  is note 16, a hand proof that needs review, and to J1 to J9 of the p2 file.
- `r2-g5-p2-ivt-criterion-for-later-preimages.md` (graze wall, the set D0*): **read.** Used in section 5.
- `r2-g2-m1-energy-adiabatic-defect.md`, sections 1 to 3 (identity I' = dW2/dt - grad_Y W2 . Y',
  dressed energy Ibar = I - g, Theorem 1 with residual S^-9/2): **read, not rechecked.** Its Theorem 1
  rests on its own hand joins J-LEG and J-AV. Here it is used only in section 3.
- `LEAF_B.md`, `leaves/README.md`: **read.** The README lists the compact phase (R < S) as not treated (node S2).
- Neishtadt (adiabatic invariants, exponential smallness), Heggie, Press-Teukolsky (parabolic
  tidal capture), Melnikov: **not read.** Named only as where the heuristics of section 6 live.
  Nothing here rests on them.
- Hand joins (no program checks them):
  - (J-E) total energy has the form Etot = A (I - W2 + c F), c > 0, with W2 = W - W(0, Y) and the
    monopole in K (read from the identity above and p2 6.1);
  - (J-C) the flow is continuous in the state on compact time intervals away from collisions,
    and the first inward crossing is transversal and continuous in the shot (as in the IVT leaf);
  - (J-PH) the inner phase theta (p2 5.2) obeys theta' = nu(b) + O(R^-3), so it is increasing
    and winds at a rate at least nu_min / 2 on R >= S;
  - (J-PAR) the leg theorem of the m1 leaf holds on the parabolic outgoing leg;
  - (H-conv), (H-pass) of section 5 (named hypotheses, not proved).
- The program checks: the energy identity of section 1, the factoring F - F* = (v - v*)(v + v*),
  the start defect -2 v* eps + eps^2, the telescoping of section 2, the sign bookkeeping of section 5,
  and the two scales of section 6. It does not check any dynamics.
- No float run is used. No number here is a float result.

## 0. Verdict

The claim: "Theta(d) vanishes to every algebraic order in 1/S, because the secular system conserves
inner energy and the secular tidal work cancels at the same R."

1. **Theta is an exact difference of two asymptotic inner energies** (section 1, proved). So the
   question is whether the asymptotic inner energy J of the critical continuation is the same at x
   and at the second crossing P. This is exact. No averaging is used to get it.
2. **The secular cancellation is true for the legs, and the leg residual is S^-9/2 at this level of
   proof** (section 3, conditional on the m1 leaf). So Theta equals minus the dressed inner-energy
   change across the stretch from the inward crossing E to the second outward crossing P, up to
   O(S^-9/2). That stretch lies in R < S.
3. **The claim is about the wrong stretch.** The secular argument gives nothing in R < S. The orbit
   from E to P goes through the periapse, at R_min about h^2 / (2K), which is bounded on the
   compact family and does not grow with S. There the third body meets the pair at a distance
   comparable to the inner size. The passage is not secular, and S is not its small parameter.
   Nothing in the repo treats it (node S2). So "vanishes to all algebraic orders in 1/S" is not
   supported. It is equivalent to the dressed energy being conserved to all orders through the
   passage (section 3), and that is a different and open statement.
4. **The limit defining Theta need not exist.** The phase at E winds without bound as eps goes to 0
   (section 4, proved). The return data depend on that phase. So Theta is in general a function of
   the phase, not of d alone. The correct object is a function mu(theta) on the circle (section 5).
5. **Sign changes** (section 5, proved under H-conv and H-pass). If mu takes both signs on an arc
   of the circle where the passage is clean, Delta*P(d, v* - eps) changes sign infinitely often, and
   P^-1(Sigma) meets the ray {(d, v)} at speeds accumulating at v*(d). If mu has one strict sign,
   Delta*P has that sign for small eps. With mu = centre + oscillation, both signs recur exactly when
   |centre| < amplitude. This is the form of "the theta-dependent part dominates".
6. **The exponentially small claim** is not proved and is mis-scaled. The heuristic gives two
   exponents (section 6): exp(-c S^(3/2)) for the end effects on a leg, and exp(-c R_min^(3/2)) for
   the passage. Only the first has S in it.

The first non-zero term and its sign as a function of d are **not found**. They are the passage defect
of section 3, which this leaf does not compute.

## 1. The exact identity (Proposition 1)

Notation as in the p2 file. A section state x has data d = (inner state y, direction e, spin b) and
radial speed v. Put F = R'^2 + h^2/R^2 - 2K/R. At R = S, h^2 = |b|^2 at the section, and

    F = v^2 + h^2/S^2 - 2K/S.                                   (1.1)

For a shot x = (d, v) with v < v*(d) (a turn), let E be its first inward crossing of R = S and P
its next outward crossing (assume it exists and lies in the family), with data d2 and speed v2.

**Definitions.** F*(d) := -int_0^inf F' along the critical shot of d. By p2 6.1, F tends to 0 along it,
so F*(d) = F(0) = v*(d)^2 + h^2/S^2 - 2K/S. Let J(d) := lim of I along the critical shot of d,
the inner energy at infinity. It exists: s and A converge at rate R^(-3/2) (p2 Theorem B), and I
is a function of (s, |A|).

**Proposition 1.** Assume J-E. Then for the shot (d, v*(d) - eps) with P in the family,

    c ( [F(P) - F*(d2)] - [F(x) - F*(d)] ) = J(d) - J(d2).      (1.2)

Also F(x) - F*(d) = v^2 - v*^2 = -2 v* eps + eps^2, and F(P) - F*(d2) = (v2 - v*(d2)) (v2 + v*(d2)).
Hence, with Theta_eps the bracket-difference of the task,

    Theta_eps = ( J(d) - J(d2) ) / c,
    sign Delta(P) = sign( ( J(d) - J(d2) ) / c - 2 v*(d) eps + eps^2 ).       (1.3)

*Proof.* Etot = A (I - W2 + c F) is the same at x and at P. Along the critical shot of d it is
J(d) A at the end (W2 and F tend to 0 there) and equals A (I(x) - W2(x) + c F*(d)) at its start. So
J(d) = I(x) - W2(x) + c F*(d), and J(d2) = I(P) - W2(P) + c F*(d2). Subtract the two expressions
of Etot / A and regroup (the program does this with free symbols). The two other formulas are (1.1)
and F - F* = (v - v*)(v + v*) (program), with v + v* > 0. QED

Two remarks.

- Equation (1.3) has no S-expansion in it. It is a conservation law. All the content is in how J
  changes between d and d2.
- Theta as the task defines it equals lim of F(P) - F*(d2) when the limit exists, because the
  start term tends to 0. So "Theta(d)" is 2 v* times the limit of Delta*P, when that limit exists.

## 2. Splitting J(d) - J(d2) (Proposition 2)

Let Ibar = I - g with g = W2 - <W2> (m1 leaf). Write J(d) = Ibar(x) + D(d), where D(d) is the change
of Ibar along the critical outgoing ray of d, using g -> 0 at infinity. Similarly at P. Then (program)

    c Theta_eps = [Ibar(x) - Ibar(E)] + [Ibar(E) - Ibar(P)] + D(d) - D(d2).     (2.1)

Three kinds of terms:

- leg term Ibar(x) - Ibar(E): the dressed change over the turning leg (outward then inward, all in
  R >= S);
- ray terms D(d), D(d2): the dressed change over a parabolic outgoing leg;
- **passage term Ibar(E) - Ibar(P)**: the dressed change from the inward crossing, through the
  compact region R < S, to the next outward crossing.

## 3. The true part of the claim, and the part that is not

**Proposition 3 (conditional on the m1 leaf, J-PAR).** There is C depending only on the compact
family and the masses such that for S >= S0, all eps in the range of the leg theorem,

    |Ibar(x) - Ibar(E)| <= C S^(-9/2),    |D(d)| <= C S^(-9/2),    |D(d2)| <= C S^(-9/2).

*Proof.* Theorem 1 of the m1 leaf, for the turning leg (x to E) and for the outgoing ray (a leg with
peak M going to infinity; J-PAR). Its constants are uniform in the peak (md of that leaf, section 7
remark). It needs d, d2 in the box of that leaf. This is a join by reading. QED

So **the secular cancellation is true on the legs**: the outward and inward halves cancel to
O(S^-9/2), not just to the order of the coboundary g. This agrees with the claim. In terms of the
undressed energy, I(E) - I(x) = g(E) - g(x) + O(S^-9/2), with g = O(S^-3).

**Corollary 3'.** Under Proposition 3,

    c Theta_eps = - [ Ibar(P) - Ibar(E) ] + O(S^(-9/2)).      (3.1)

Thus Theta vanishes to every algebraic order in 1/S if and only if the passage term does, and the
rest is bounded by S^(-9/2). The claim as posed is the statement "the passage term is S^-infinity".

**Why the passage term is not covered.**

1. The outer orbit is near parabolic, with spin h = |b| bounded on the compact family (p2 section 1).
   Its periapse is R_min about h^2/(2K) (program: the parabola R = p(1 + D^2)/2, p = h^2/K, has R_min = p/2).
   This is bounded in S. For S large the periapse lies deep in R < S, where nothing in H16, p2 or
   the m1 leaf applies (the README: "the compact phase is not treated").
2. At the periapse the third body is at a distance comparable to a, the inner size, whenever h^2/(2K)
   is O(a). The tidal expansion in a/R is not small. The energy exchange with the pair is O(1) in the
   units of I, in general. Such an exchange makes F(P) of size O(1) at R = S (by (1.3)), far from the
   O(S^-3) scale where Delta*P could be decided by the secular terms.
3. The size of the exchange is limited from one side. F >= -2K/S at R = S (program). If the pair
   absorbs more than about c 2K/S of outer energy, the third body has no second outward crossing. So for
   such phases P does not exist (section 5, the arc U). If the pair gives up energy, F(P) is large
   and positive, so Delta(P) > 0 by a wide margin and the shot escapes fast. Only a thin window of phases
   has Delta*P of the small size where the sign is decided by the finer terms. This is a picture, not a proof.
4. If the periapse is large against a (hierarchical passage), the secular description does extend
   through it, and the claim becomes plausible. Then the small parameter is (R_min / a)^(3/2), not S.
   See section 6.

So I cannot prove the claim and I do not believe it holds for all d in K. I also cannot refute it:
refuting it needs one orbit with a non-adiabatic passage and a computed nonzero Theta, and no
three-body encounter is computed or proved anywhere here.

## 4. The return phase winds (Proposition 4)

Let theta(t) be the continuous lift of the inner mean anomaly along the shot, theta_E(eps) its value
at E. Assume H16, J-C, J-PH.

**Proposition 4.** (a) The inward crossing time T(eps) tends to infinity as eps goes to 0.
(b) theta_E(eps) is continuous in eps and tends to +infinity.
(c) For every closed arc I of the circle and every eps0 there are eps < eps0 with theta_E(eps) in I mod 2 pi,
in fact infinitely many disjoint eps-intervals on which theta_E traverses I.

*Proof.* (a) Fix T0. The critical shot has R(T0) > S + 1 for T0 large (R tends to infinity, p2 Theorem B).
By J-C, shots with eps small are uniformly close to it on [0, T0], so R > S there. For a turn,
R'' < 0 while unresolved (H16 (a)), so R is concave and has no zero of R - S before E except E.
Hence T(eps) > T0 for small eps.
(b) By J-PH, theta' >= nu_min / 2 on R >= S, and the start phase theta(0) does not depend on eps. So
theta_E >= theta(0) + (nu_min/2) T(eps), which tends to infinity by (a). Continuity of theta_E in eps:
E depends continuously on eps because the crossing is transversal (R' < 0 at E), J-C.
(c) By (b) and the intermediate value theorem, theta_E takes every value above some threshold. QED

The winding is fast. The return time is of order |F|^(-3/2) = (2 v* eps)^(-3/2) (Kepler's third law for
the outer ellipse), so theta_E - theta(0) is of order nu (2 v* eps)^(-3/2).

## 5. Sign changes and accumulation on Sigma (Proposition 5)

Hypotheses on the passage. Write m(eps) := ( J(d) - J(d2(eps)) ) / c, so by (1.3)

    sign Delta(P) = sign( m(eps) - 2 v* eps + eps^2 ).

**H-conv.** The return state tends to a circle of inbound states. There is a continuous periodic
family gamma(theta) of inbound parabolic states with the asymptotic data of d (the time reversal of
the critical outgoing ray; it is an unstable-manifold circle of the parabolic infinity) so that
dist( d_E(eps), gamma(theta_E(eps)) ) tends to 0.

*Sketch (not a proof).* Along the outward leg the data converge to the asymptotic data of the critical ray,
since the tidal integral of R^-3 dt converges. At the far apocentre the tidal change is
of order R_max^-3 T tending to 0. The inward leg is the time reversal of the outward one. The phase is the
only quantity without a limit. This is a hand sketch and is held as a named sorry.

**H-pass.** There is an open arc set U in the circle on which the inbound state gamma(theta) has a
second outward crossing that is transversal, graze-free (condition (ii) of the IVT leaf), lies in the family,
and depends continuously on theta. Put mu(theta) := ( J(d) - J(d2(gamma(theta))) ) / c on U, where d2(gamma(theta))
is the data at P for the limiting inbound state. Then mu is continuous and 2 pi periodic on U, and
m(eps) - mu(theta_E(eps)) tends to 0 uniformly over the eps with theta_E(eps) in a compact subarc of U.

**Proposition 5.** Assume H16, J-E, J-C, J-PH, H-conv and H-pass.

(a) *Existence of the limit.* If U is the whole circle, Theta(d) = lim 2... exists if and only if mu is
constant; then Theta(d) = that constant. Otherwise the limit set of Theta_eps is mu(U), and Theta(d) does not exist.

(b) *Infinitely many sign changes.* If there are theta_- , theta_+ in one arc [a, b] of U with
mu(theta_-) < 0 < mu(theta_+), then there are eps_n decreasing to 0 with Delta(P(d, v* - eps_n)) = 0. So
the ray of shots at fixed d meets P^-1(Sigma) at speeds that accumulate at v*(d), from below. In
particular the sets P^-k(Sigma), k = 1, are non-empty, which is an affirmative instance of GL, and P^-1(Sigma)
accumulates on Sigma.

(c) *No sign changes.* If mu(U) lies in (0, inf) or (-inf, 0) and U is the whole circle, with mu bounded away
from 0, then Delta*P has that one sign for all small eps.

(d) *Dominance form.* If U is the whole circle and mu = centre + a(theta) with max |a| = A attained, then in the
strict cases: |centre| < A gives (b); |centre| > A gives (c). At |centre| = A the next order decides, and this leaf says nothing.

*Proof.* (a) By Proposition 4 and H-conv, H-pass, m(eps) is within o(1) of mu(theta_E(eps)). The limit
exists if and only if mu(theta_E(eps)) converges, and since theta_E takes every residue
for arbitrarily small eps (Proposition 4 (c)), this holds iff mu is constant. The limit set of m is then mu(U).
The subtracted term 2 v* eps - eps^2 tends to 0.

(b) Lift the arc to the real line so that a <= theta_- < theta_+ <= b, and fix k large so that
theta_E(eps1) < theta_- + 2 pi k for a fixed eps1. By Proposition 4 (b) the set {eps < eps1 : theta_E(eps) >= theta_+ + 2 pi k}
is non-empty. Let eps_a be its largest element, so theta_E(eps_a) = theta_+ + 2 pi k and theta_E < theta_+ + 2 pi k on (eps_a, eps1].
Let eps_c be the infimum of {eps > eps_a : theta_E(eps) <= theta_- + 2 pi k}; it exists since eps1 is
in the set. Then theta_E(eps_c) = theta_- + 2 pi k, and on [eps_a, eps_c] theta_E stays in [theta_- , theta_+] + 2 pi k.
So all shots on [eps_a, eps_c] have P in the clean arc. By H-pass, for k large the value Delta*P at eps_a has the sign
of mu(theta_+) > 0 and at eps_c the sign of mu(theta_-) < 0, since the corrections o(1) and 2 v* eps tend to 0
as k grows (eps_a, eps_c go to 0, because theta_E is bounded on every [eps*, eps1]). By the IVT criterion
of the IVT leaf (the interval of shots is connected, in D0*, and Delta*P is continuous there), there is a zero in (eps_a, eps_c).
Letting k tend to infinity gives a sequence of zeros tending to 0. Each such zero is a shot with
Delta(x) < 0 and P(x) in Sigma, and by Theorem B its orbit escapes parabolically after the second crossing.

(c) Eventually m - 2 v* eps + eps^2 stays within half of inf |mu| of mu(theta_E), so it has the sign of mu.
(d) Directly from (b), (c): mu takes both signs iff min mu < 0 < max mu iff |centre| < A; one sign iff |centre| > A. QED

**Remarks.**

- The set U may be a proper subset of the circle. For phases outside U the second crossing may not exist
  (captured), or may be at a graze, or outside the family (an exchange). Part (b) needs only an arc of U.
- Part (b) does not need mu to vanish anywhere on the circle; it needs a sign change inside one clean arc.
  Equivalent form: the curve of inbound parabolic states, pushed through the passage, crosses Sigma_2
  transversally, where Sigma_2 is the set {Delta = 0} after the passage. This is a Melnikov-type
  intersection of W^s (outgoing circle, the critical ray) with the image of W^u (inbound circle).
- The accumulation is from the turning side only: P^-1(Sigma) is in {Delta < 0}. The points accumulate
  at (d, v*(d)) in Sigma along each ray. Different d have different mu, so the set is
  a family of C^1 hypersurface pieces (Proposition E of the p2 file), accumulating on Sigma as
  eps goes to 0, like the sheets of a spiral. The accumulation is not shown to be uniform.

## 6. The heuristic, and the two exponents

This section is **not a proof**. It tells which statement a Melnikov estimate would have to be.

Take the leg x to E. The inner-energy exchange with the outer body is, to first order, a Fourier integral
over the leg of the tidal force with frequency nu (and multiples up to the multipole order).
After dressing to order N (repeated averaging, p2 5.2 and the m1 leaf), what is left is bounded by the integral of
the order N + 1 remainder, algebraic in 1/S, plus a non-algebraic part from the singularities of the outer
orbit R(t) in the complex t plane. Two scales matter.

1. **The leg ends, at R = S.** The time scale there is S^(3/2). Optimal truncation of the dressing gives a
   residual of order exp(-c S^(3/2)), c about nu times a constant. This is the exponent in the task.
2. **The periapse.** The parabola has R(t) = 0 at complex time t = +- (i/3) sqrt(p^3/K) (program: exact
   Gaussian rationals; the orbit's Kepler law t = (1/2) sqrt(p^3/K)(D + D^3/3), R = p(1 + D^2)/2, at D = i).
   With p = 2 R_min this is a time scale R_min^(3/2) / 3, with no S in it. The exchange across a whole
   periapse passage is then of order exp(-c' (R_min/a)^(3/2)), the known size of tidal energy transfer
   in a slow parabolic encounter (Press-Teukolsky, Heggie; **not read**).

So the two parts of the statement separate:

- **L-exp** (open, hard): Ibar_N(E) - Ibar_N(x) = O(exp(-c S^(3/2))) for the optimal N, for the turning leg, and the same
  for the outgoing ray. This is the exponentially small estimate the task asks for, restricted to the legs where
  the secular system holds. It would improve S^(-9/2) of Proposition 3 to a bound beyond all orders.
  A proof needs analytic dependence of the flow on time in a strip of width about S^(3/2) around the
  leg, with explicit control of the dressing coefficients. The repo has none of this.
- **PASS** (open, and probably the real obstruction): the passage term of (3.1). If R_min >> a, it is
  of order exp(-c' (R_min/a)^(3/2)), and Theta is then exponentially small but in R_min, not S.
  If R_min is comparable to a it is not small.

On the compact family of the p2 file, h is bounded above, so R_min is bounded above and the passage is not
adiabatic for the data with h^2/(2K) of order a. For them I expect mu nonconstant and O(1) of size up to the
bound of section 3 item 3. Then Proposition 5 (b) would apply, and P^-k(Sigma), k = 1, would accumulate on
Sigma. This is an expectation, not a result.

## 7. The corrected statements

**C1 (proved, conditional on J-E).** Theta_eps = (J(d) - J(d2)) / c, and sign Delta(P) = sign(Theta_eps - 2 v* eps + eps^2).
**C2 (conditional on the m1 leaf).** c Theta_eps = - [Ibar(P) - Ibar(E)] + O(S^(-9/2)). The legs cancel
to O(S^-9/2), not to all orders. Only the passage term is left.
**C3 (proved, conditional on H16, J-C, J-PH).** The phase at E winds without bound as eps goes to 0.
**C4 (proved, conditional on H-conv, H-pass).** Theta has a limit iff mu is constant. Both signs of mu on a clean arc
give infinitely many zeros of Delta*P with speeds tending to v*. One strict sign gives one sign of Delta*P near Sigma.
**C5 (open).** PASS: the sign structure of mu for the compact passage. It decides which case of C4 holds.
**C6 (open, hard).** L-exp: the legs, beyond all orders.

Statement with the S dependence removed (the form I would state): "On the clean arc U the function
mu is the only quantity that decides the sign of Delta*P near Sigma. Its S dependence is S^(-9/2) plus the S dependence of
the inbound data."

## 8. What each piece needs, in order of hardness

1. H-conv (section 5): a hand proof from r1-type asymptotics and the time reversal of the outgoing ray. It also needs the rate
   of convergence, to make the o(1) in Proposition 5 explicit. Medium.
2. J-PAR: the leg theorem with M = infinity. Small, but outside this leaf.
3. PASS: the compact passage. It is node S2, which the README lists as only partly done (finite time, short). This is
   where a computation, interval enclosures of a family of passages as a function of theta, could show mu changes sign:
   Proposition 5 (b) turns two strict inequalities at two phases in one clean arc into the statement P^-1(Sigma) is non-empty
   and accumulates on Sigma. That is a finite check on exact data (H-pass included: graze-free, in the family).
4. L-exp: hard, as the task says.

## 9. Sorries

`uv run chemlean three_bodies/leaves/r2-g5-p2-first-return-defect-all-orders.chem.py`: 15 theorems, 5 resting on sorry,
4 on assumptions. `--sorries` lists exactly:

- `total_energy_has_the_form_A_times_I_minus_W_plus_c_F` (J-E);
- `the_outgoing_critical_ray_defect_is_small` (J-PAR, J-LEG, J-AV of the m1 leaf);
- `the_return_state_converges_to_the_inbound_parabolic_family` (H-conv);
- `the_passage_defect_as_a_function_of_the_inbound_phase` (PASS);
- `the_leg_defect_beyond_all_orders` (L-exp).

Not run, by the task: ruff, pytest, `general_theorem.chem.py --sorries`.
