# T2: finite checkability of witnesses

Serves node T2 of [LEAF_B.md](../../LEAF_B.md), kind computation. Program:
[t2-finite-checkability-of-witnesses.totum.py](t2-finite-checkability-of-witnesses.totum.py).

## Status

**reduced, with the checking half proved-conditional.** This is the second pass. The first
pass gave items 1 and 2 and a warning about P and O. This pass sharpens the warning into
theorems (items 3 to 5) and fixes one error in the O format.

1. A validated Taylor step with rational interval boxes is checked in finitely many exact
   rational operations, and an accepted chain encloses the true flow (Theorem 1). For any finite
   horizon on which the orbit exists, accepted chains of arbitrarily small width exist
   (Theorem 2). Both rest on three textbook facts, named as sorries.
2. Four ways to turn an infinite-time claim into a finite check are proved: exact first
   integrals, Darboux identities, a vector barrier with an exact sum-of-squares identity
   (Theorem 3), and a closed graph of boxes (Theorem 4).
3. **Box-and-variety dichotomy (Theorem 5).** For any verifier built from these checks, an
   accepted start x with answer a lies in a set Y ∩ V contained in the answer set A_a, where Y is a
   full box and V is a real algebraic invariant variety (V may be the whole space). This holds
   for every format of this kind, not only the ones listed.
4. **The P branch (Theorems 7, 8).** Given two quoted theorems about parabolic infinity
   (Q_P, Q_T, not read), the set of kind P has empty interior, and no invariant hypersurface
   carries an open piece of it. So a P witness needs an invariant algebraic variety of
   codimension at least 2 that lies, near x, inside the stable manifold of parabolic infinity.
   Whether one exists through a rational start is the open sublemma L5'.
5. **The O branch (Theorem 9, Proposition 4.1).** A finite closed graph bounds the diameter, so
   it never certifies O. The first pass listed it as an O format. That was wrong and is removed.
   A robust O witness (a contracting family of full boxes) would show that the set of kind O
   has an interior, hence positive measure. That is a known open question (quoted, not read).

What is not shown: that witnesses of the formats below exist for any given rational start.

## Joins made by reading, and sources

Hand joins (no program checks them):

* J1. The three-body field becomes polynomial with new variables s_ij = 1/r_ij. Then
  q_ij' = v_ij, v_i' = sum_j m_j s_ij^3 (x_j - x_i), s_ij' = -s_ij^3 (q_ij . v_ij). I checked the
  planar two-body case by program (the Darboux identity below). The three-body case is the same
  computation, by reading.
* J2. The Taylor recurrence gives the derivatives of the flow (named sorry, proof in section 1).
* J3. Picard-Lindelof local existence (Theorem 1's step): since 2026-12-18 the validated step of
  p1-certified-prefix, a named sorry there (J-P1: f = P, Lipschitz on the box; P(Yhat) holds the range, J4).
* J4. Interval arithmetic: shown per operation in the program; the build induction is read (J-IA).
* J5. Sum-of-squares certificates over Q are checked by exact LDL^T. Standard linear algebra,
  by reading.
* J6. That the repo's integrator is an instance of the scheme in section 1 is **not shown**.
  Section 2 uses note 3 only for its step count, as quoted.
* J7. The definitions of B, P and O are taken from LEAF_B.md and the t1, t3 leaves, not from
  `general_theorem.totum.py`. In particular: P is forward parabolic-elliptic final motion, the
  far body leaves with radial speed tending to 0; O is limsup diameter infinite and liminf finite.
* J8. Q_P and Q_T (section 5) are quoted theorems about parabolic infinity. **Not read.**
  Theorems 7 and 8 rest on them and say so.
* J9. Two facts of real geometry used in Theorem 7, by reading: the singular set of a real
  algebraic hypersurface has dimension at most n-2; an analytic function on a connected
  analytic manifold that vanishes on an open subset vanishes everywhere.

Sources and read status.

| Source | Status |
| --- | --- |
| LEAF_B.md (tree, T2 row, B to encounter, P and O tables) | read |
| notes/3-what-it-costs.md (step cost 0.307 bits, step count) | proof sections read, not re-audited. Only the quoted bounds are used. |
| three_body_fates.totum.py header, three_body_ellipsoid.totum.py | header of the first read. The second **not read**. Nothing rests on it. |
| b_clock_trip.py, b_clock_interval.py (first 100 lines), note 131 (first 50 lines) | read in part. Used only to see that the exterior test is a finite interval comparison with a strict gap `low > error` or `high < -error`. |
| b_return_code.py header, note 27 first 60 lines | read in part. Used for the shape "finite symbols plus finite word". Not checked. |
| leaves/t1-sign-and-equality-verifier.md header, t1-invariant-set-induction.md header, t3-necessary-semidecidability.md header, s2-validated-segment-floor.md header, f3-no-open-clearance-near-euler-cp.md lines 100 to 130 | headers or a few lines read. Their statements are quoted, not rechecked. |
| Moore, *Interval Analysis*; Lohner (AWA); Neumaier on interval methods; Prajna and Jadbabaie on barrier certificates | **named, not read.** Nothing rests on them. Each fact used is proved here or is a named sorry. |
| McGehee 1973 (parabolic infinity, restricted problem); Robinson 1984 (planar three-body problem); Baldoma, Fontich, Martin (stable manifolds of parabolic points) | **quoted, not read.** Q_P is attributed to them. Theorems 7 and 8 are conditional on Q_P. |
| Moeckel 2007 (symbolic dynamics, planar three-body problem); Guardia, Martin, Paradela, Seara 2022 (hyperbolic dynamics and oscillatory motions) | **quoted, not read.** Q_T is attributed to them, in the regimes they treat. |
| Alekseev; Gorodetski and Kaloshin 2012 (oscillatory motions, the measure question of Kolmogorov) | **quoted, not read.** Used only to say that Theorem 9's alternative is an open question. Nothing rests on it. |

A float run is not used for any claim. The program prints widths as floats for display only.
Every theorem in the program is exact Fraction arithmetic or the totum prover.

## 0. The statement, corrected

Three corrections. (a) B, P, O are nodes of a proof tree, not fixed verifiers, so I specify a
**format** and do not claim a witness exists for a given x (that is T3). (b) Interval chains give
strict inequalities only, so the equality in P2 needs an exact part. (c) Exact or interval
checks give soundness, not coverage: section 5 says what they can accept at all.

Corrected statement. For W of format F_B, F_P or F_O, V(x,W) halts within explicit bounds (Thm 6). If V accepts, the answer is true of x, given J2 to J4
and J7. Each infinite-time part is discharged by one of D1 to D4'. And (Theorem 5) V accepts x
only if x is in the relative interior of A_a inside an invariant variety through x.

## 1. One validated Taylor step

Setting. A polynomial field y' = P(y) on R^n with rational coefficients, degree at most p
(J1: the lift of the three-body field, n = 3 pairs times dim, plus velocities, plus three s_ij).
A box is a product of rational intervals. Interval operations use exact Fractions, or outward
rounding to B bits.

**Coefficients.** For a point or box y0, set a_0 = y0 and

    a_{k+1} = (1/(k+1)) [P(a)]_k,

where [.]_k is the coefficient of degree k of the Cauchy product of the truncated series
a = sum a_j t^j. Each a_k is a polynomial in y0 with rational coefficients, so it has an
interval extension a_k(Y).

**Claim 1.1 (J2).** For a point y0, a_k(y0) = y^(k)(0)/k!, where y solves y' = P(y), y(0) = y0.
Proof. Induction on k. y is C^infinity because P is polynomial. Differentiate y' = P(y) k times
at 0. The k-th derivative of P(y(t)) at 0 over k! is the coefficient of degree k of P applied to the Taylor
polynomial of y of degree k, by the Cauchy product rule and the chain rule (Faa di Bruno).
That coefficient uses only y^(j)(0), j <= k, so the recurrence closes. QED (written as a sorry in the
program because totum has no induction over series.)

The program checks the claim exactly for the circular orbit (x, y, u, w, s) = (1, 0, 0, 1, 1) up
to order 12: the coefficients are those of cos and sin
(`the_recurrence_gives_the_cosine_and_sine_series`).

**Lemma 1.2 (Lagrange remainder).** If y exists on [0,h], then for each component v and
each t in [0,h] there is tau in [0,t] with

    y_v(t) = sum_{k<=N} a_k^v(y0) t^k + t^(N+1) a_{N+1}^v(y(tau)).

Proof. Scalar Taylor theorem with the Lagrange remainder for the C^(N+1) function y_v, and
Claim 1.1 applied at the point y(tau). QED.

**Theorem 1 (a finite check of one step is sound).** Let Y0 be a box, h > 0 rational,
N >= 1, Yhat a box (the a priori box), Y1 a box. Suppose V checks

    (P) for every component v:  Y0_v + [0,h] P_v(Yhat)  lies in the interior of Yhat_v;
    (E) for every component v:  sum_{k<=N} h^k a_k^v(Y0) + h^(N+1) a_{N+1}^v(Yhat)  lies in Y1_v.

Then for every y0 in Y0, the solution exists on [0,h], stays in Yhat on [0,h], and y(h) is in Y1.
The same holds for y(t), t in [0,h], with [0,h]^k in place of h^k.

Proof. Let y0 be in Y0. P is locally Lipschitz, so the maximal solution exists. Let
T = sup of the t <= h such that the solution exists and is in Yhat on [0,s] for all s <= t.
y0 is in Y0, and Y0 is in Y0 + [0,h] P(Yhat) (take 0 in [0,h]) which is in the interior
of Yhat, so T > 0. Suppose T < h, or the solution leaves at T. On [0,T] the solution is in
Yhat, hence bounded, so it exists at T. By integration, y(T) = y0 + int_0^T P(y) ds. The mean of P(y(s))
over s lies in the hull of P(Yhat) (J4, the interval value contains the range), so
y(T) is in y0 + [0,T] P(Yhat), which is in y0 + [0,h] P(Yhat), which is in the **interior** of Yhat.
So y stays in Yhat a bit past T, by continuity. This contradicts the choice of T. So the
solution exists on [0,h] and is in Yhat. By Lemma 1.2, y(h) = Taylor part + h^(N+1) a_{N+1}(y(tau)).
The Taylor part is in the interval value by J4 (inclusion). The remainder is in h^(N+1) a_{N+1}(Yhat)
because y(tau) is in Yhat and a_{N+1} is a polynomial (J4 again). The sum is in the box of (E). QED.

Cost of V on one step. Condition (P) needs one interval evaluation of P on Yhat. Condition (E)
needs a_0..a_{N+1} on Y0 and on Yhat. If P has m monomials of degree at most p in n variables,
computing a_{k+1} takes at most m p (k+1)^2 interval products by the naive Cauchy product, so the
whole step takes at most n m p (N+2)^3 interval operations (a bound). In the program one step (n = 5, m = 6, p = 5, N = 10)
used 20474 interval operations, counted by the program, and the count does not depend on the
box values (`a_longer_horizon_needs_proportionally_more_steps_and_ops`).

**Chains.** A witness chain is a list (h_i, N_i, Yhat_i, Y1_i), i = 1..n. V checks step i from
the box Y1_{i-1} given **in the witness**, not from its own previous output, with Y1_0 containing the
start. So the bit size of every number V handles is bounded by deg(a_N) times the bit size
of the witness boxes, and does not accumulate over steps. By induction on i and Theorem 1,
every real start in Y0 has its orbit in the tube of the chain on [0, sum h_i], and in Y1_n at the end.

Where the witness comes from does not matter. The program's `find_yhat` and `propose_chain`
(the finder) are untrusted. Only `verify_step` is trusted. The program checks that the finder's 8-step chain (h = 1/8, order 10, 60 bits) is accepted, that
its last box contains (cos 1, sin 1, -sin 1, cos 1, 1) (rational enclosures of cos 1, sin 1), and
that a too small Yhat, a shrunken output box and a broken link are each rejected.

## 2. A finite enclosure for any finite horizon

**Theorem 2 (existence of tight finite enclosures).** Let y(t), 0 <= t <= T, be the solution
from a start y0 with s_ij(0) = 1/|q_ij(0)|, and assume it exists on [0,T] with all gaps >= q > 0 (no
hit). Fix N >= 1. For every eps > 0 there are rational h = T/n, a start box Y0 containing y0 and
chain boxes (Yhat_i, Y1_i) such that V accepts the chain and the width of Y1_n is below eps.

Proof. Take the compact tube K = {z : |z - y(t)|_inf <= rho for some t in [0,T]}. Choose rho so that K
lies in the region s_ij > 0 and all gaps >= q/2. K is compact and the field is polynomial. So these
constants exist.

* M: a bound for the interval value of every P_v on any box inside K.
* C: a constant with width(a_k(Y)) <= C width(Y) for k = 1..N, for every box Y inside K
  of width at most rho. This holds because a_k is a polynomial, and the width of the natural interval
  extension of a polynomial on a bounded set is at most a constant times the width of its
  argument (each product of intervals has width at most |A| width B + |B| width A).
* D: a bound for the width of a_{N+1}(Yhat) for every box Yhat inside K.

Take h <= min(1, rho/(4M)). Suppose box Y_i around y(t_i) has width w_i <= rho/2 and contains
y(t_i). Put Yhat = ball of radius rho around y(t_i), rounded outward. Then
Y_i + [0,h] P(Yhat) lies in ball(y(t_i), w_i + hM), and w_i + hM <= rho/2 + rho/4 < rho. So (P) holds.
For (E), the computed box has width at most

    w_{i+1} <= (1 + C h) w_i + D h^(N+1),    (the sum of h^k C w for k >= 1 is at most C h w, as h <= 1)

and outward rounding to B bits adds at most 2 2^-B n. So w_i <= e^{C T}(w_0 + D T h^N + n 2^-B).
It is at most eps, and at most rho/2 (so the induction continues), once w_0, h, 2^-B are small
enough. The box contains y(t_{i+1}) by Theorem 1. QED. The program leaves the width recursion as a
named sorry (`validated_chains_exist_with_width_tending_to_zero`).

**The start box.** The true s_ij(0) is a square root of a rational. V checks a candidate
interval [a,b] by the exact test a^2 rho <= 1 <= b^2 rho, with rho = |q_ij|^2 rational, a, b >= 0
rational. This is finite. The box also holds states with s^2 rho != 1; that does not matter.

**Step count.** Theorem 2 gives n = T/h with h of order rho/M. M grows like q^(-3) in the
lifted field, so n is of order T/q^3 at worst for this scheme. For the repo's integrator note 3
states (quoted, proof read, not re-audited, J6) n <= 1 + 1.1 C t sqrt(GM)/d^(3/2) and about 0.307 bits
lost per step. Either way **for a fixed horizon and gap floor the chain is finite.** Nothing here
bounds the horizon needed for a given x. That is T3.

## 3. Four ways to discharge an infinite-time claim by a finite check

**D1. Finite horizon.** The claim is about [0,T]. Use a chain. Sections 1 and 2.

**D2. Exact first integrals and Darboux identities.** A polynomial g is a *first integral* if
L g = 0 identically, where L is the Lie derivative of the lifted field. It is a *Darboux
polynomial* if L g = kappa g with kappa polynomial. Both are finite checks by expanding polynomials
over Q. If g(y0) = 0 then g(y(t)) = 0 for all t on the existence interval, because g(y(t)) solves a
linear equation u' = kappa(y(t)) u with u(0) = 0, and its only solution is 0.
The program proves by the totum prover, for all x, y, u, w, s:

* `the_energy_is_a_first_integral_of_the_lifted_field`: E = (u^2 + w^2)/2 - s has L E = 0.
* `the_angular_momentum_is_a_first_integral_of_the_lifted_field`.
* `the_distance_constraint_is_a_darboux_polynomial`: g = s^2 (x^2 + y^2) - 1 has
  L g = -2 s^2 (x u + y w) g. So the lift keeps s = 1/|q| for all time.

This covers equality claims for all time with one identity. It is the tool for P2 (section 5).

**D2'. Energy-interval inequality.** With E and l exact rationals, a floor follows from a
rational comparison. In the two-body model, 2 E rho + 2 s rho - l^2 = (x u + y w)^2 identically
(`the_energy_interval_floor_identity`), so with s rho = r, the quadratic q(r) = 2 E r^2 + 2 r - l^2 is >= 0
at every time. For E < 0 it is concave, so q >= 0 only between its roots. A rational r_lo with
q(r_lo) <= 0 and r_lo <= -1/(2E) satisfies r >= r_lo at every time. The program checks
E = -1/2, l^2 = 3/4, r_lo = 1/2 exactly (`a_rational_floor_certificate_for_all_time`) and proves the
last step for every r (`the_quadratic_gives_the_floor_for_every_radius`). This is the template for
a pair-energy floor in S. The three-body version needs the tidal terms and is **not shown**.

**D3. A vector barrier (Theorem 3).** Let g_1..g_m be rational polynomials. Suppose V
finds polynomials kappa_i and polynomials mu_ij, sigma_i with

    L g_i = -kappa_i g_i + sum_{j != i} mu_ij g_j + sigma_i    (identity over Q),

where every mu_ij (i != j) and every sigma_i is **certified non-negative on all of R^n**:
a sum of squares with a rational Gram matrix, checked by an exact LDL^T with non-negative diagonal.
If g_i(y0) >= 0 for all i (exact evaluation at x), then g_i(y(t)) >= 0 for all i and all t >= 0 for which
the solution exists. If the set {g >= 0} is bounded, the solution exists for all t >= 0.

Proof. Along the solution put u_i(t) = g_i(y(t)). Then u' = A(t) u + sigma(t) with A_ii = -kappa_i(y(t)),
A_ij = mu_ij(y(t)) >= 0, sigma >= 0, all continuous. On [0,T'] pick c with c >= |A_ii| for all i. Put
v = e^(ct) u. Then v' = B(t) v + e^(ct) sigma, with B = A + c I entrywise >= 0. Picard iteration
v^(0) = v(0) >= 0, v^(k+1)(t) = v(0) + int (B v^(k) + e^(cs) sigma) ds keeps every iterate >= 0
(integral of a non-negative function of non-negative things). The iteration converges
uniformly on [0,T'] to the unique solution of this linear system, which is v. So v >= 0. If {g >= 0} is
bounded the orbit stays in a compact set, so it does not blow up. QED.

This is the "Lyapunov-type monotone quantity" of the task, in its barrier form. The proof is
by hand. It is the named sorry `metzler_comparison_gives_forward_invariance_of_a_vector_barrier`.
Not shown: that a barrier exists for any of the sets S, R, M needs. The strict inequality form of a
distance floor g = r^2 - d^2 would also need g_i(y0) > 0 only for the start.

**D4. A closed graph of boxes (Theorem 4).** Let Z_1..Z_m be rational boxes, tau > 0 rational.
Suppose that for each j a validated chain (Theorem 1) of total time tau_j >= tau starts in Z_j,
its tube has r_ij^2 >= d^2 and diameter at most R_max (interval values, strict), and its end box
lies in the union of the Z_k (a finite check by sorting endpoints). Then for every real start y0
in the first box, the orbit exists for all t >= 0, has all gaps >= d, and has diameter <= R_max.

Proof. Induction on k. At time t_k = sum of the first k durations the orbit is in some Z_j. The
chain from Z_j puts the orbit in the tube until t_{k+1}, where it is in some Z_{j'}. Each duration is
at least tau, so t_k goes to infinity. QED. This is the induction of the t1 invariant-set leaf, with
the finite check made explicit. The chain for each edge is bounded in length because each edge
duration is a finite rational.

**D4'. A contracting rule for an infinite itinerary.** One rational polynomial inequality
can carry infinitely many returns. Toy model: bindings obey b' = b/2 + b^2/4. On 0 < b <= 1 we
have b' <= 3b/4 (`a_contracting_rule_is_one_polynomial_inequality`, proved by the prover for all b). So
b_k <= (3/4)^k b_0 and the peaks 1/b_k go to infinity. The program also runs ten steps exactly and checks
(4/3)^50 > 10^6. This is a **model of the format**. It is not a three-body return map. For O the
format is: a family Z(b), 0 < b <= b_0, of boxes with rational-function bounds in b, a validated
chain whose estimates are polynomial in b with exact coefficients, and one univariate polynomial
inequality on (0, b_0] (decided exactly by Sturm sequences) that gives Pi(Z(b)) in Z(phi(b)) with
phi(b) <= lambda b, lambda < 1. Uniform estimates as b -> 0 are the content of O1 and O3. They
are **not shown** here.

## 4. Witness formats

A witness is a finite list of rational data. V always halts (Theorem 6).

**F_B (safe and bounded).** Fields: (1) a family label from a finite list, naming the
polynomial family and sections; (2) the start box Y_0 containing x, with the exact test A
(a membership test by exact rational evaluation, or the radical-tower sign test of the t1 leaf for
the energy sign); (3) either one closed graph (D4) with its boxes, chains and floor and diameter
checks, or a barrier (D3) with its polynomials and Gram matrices on the compact cells, or both
(chains for finite excursions, a barrier on an infinite compact tail). Checks: A; each chain by
Theorem 1; each strict floor and diameter inequality on interval values; each box inclusion; each
polynomial identity; each LDL^T. Infinite claims met: floor for all t (S), bounded diameter (R and M),
by D3 and D4. Soundness is Theorem 3 or 4.

**F_P (final zero-speed escape).** Fields: (1) a finite chain P1 from x to a tube that covers an
outward crossing, with the past certified (floor on every tube; this is the p1-certified-prefix
format); (2) the exact part P2, one of: (a) a Darboux or first-integral certificate (D2) that an
exact polynomial equality, "radial speed equals the critical value", holds for the whole orbit on an
invariant variety V, with x in V by exact evaluation; (b) the crossing state is x itself and equality is
checked by exact arithmetic; (3) a tail certificate P3: a region Omega_out given by polynomial
inequalities containing the exit tube, with a D3 barrier for Omega_out and a rational inequality
that bounds the far body's radial speed by an explicit quantity going to 0 and the radius to infinity
(for instance R'' <= -1/(2R^2) from note 15, which is a **join by reading**, J7), and a floor for the
remaining pair on Omega_out. The limit itself is not a finite object. What is finite is the
inequality on Omega_out that implies it.

**F_O (swinging out for ever).** Fields: (1) a finite chain from x to the first return section;
(2) the itinerary rule: a parametric family with a contracting rule (D4'); (3) a floor check on
every tube of the family (strict, with bounds polynomial in b), and the Jacobi change-of-pair
map checked on each transition that changes the nearest pair (this is O3, the format of the
s2-jacobi-change-map leaf, read in part); (4) for divergence of the peaks: a rational inequality
on the peak radius along the rule (for instance the relation peak = 1/beta - ... of the o6 leaf,
a join by reading, quoted and not rechecked), and the rule's contraction of beta. Soundness:
induction over the family.

**Proposition 4.1 (correction of the first pass).** A finite closed graph of boxes (D4), with or
without cycles, never certifies O. Proof. Theorem 4 bounds the diameter of every accepted orbit
by R_max, the largest diameter over finitely many tubes. An orbit of kind O has unbounded
diameter. QED. The first pass offered "a closed graph with a cycle" as an O format. It accepts
no start of kind O and is removed. The only finite O format left is an infinite family with a
finite description, as in D4' (`a_finite_list_of_boxes_has_a_largest_peak` checks the toy case).

**What V computes.** In all three formats V is a finite sequence of: rational comparisons, interval
products, polynomial identity checks, exact LDL^T, and box inclusion. No limit is ever evaluated.

## 5. What any check of this kind can accept, and what it means for P and O

**Setting.** Fix the energy level M of x (E is exact and rational on the lift, so M is a real
algebraic set of dimension n-1 in the lifted coordinates). A_a is the set of starts in M with
answer a. A_a is **flow invariant**: the answer depends on the orbit only. The flow map Phi_t
is a homeomorphism between open subsets of M where it is defined.

**Theorem 5 (box-and-variety dichotomy).** Let V accept x with answer a. Suppose every
infinite-time part of W is discharged by D1 to D4' (section 3), each stated for **every point**
of a set T = Y ∩ V0, where Y is a rational box and V0 is either all of M or a real algebraic
variety given by Darboux identities checked in W, and Phi_t(x) is in T for some checked time t.
Then (a) Phi_t^{-1}(T) is contained in A_a, and (b) if Y is a full box with Phi_t(x) in its
interior, then x is in the interior of A_a relative to the invariant variety V0 (the whole level
if V0 = M).

Proof. (a) Theorems 1, 3, 4 and D2 are stated for every point of their box or variety, and the
data of W do not depend on which point is used. So every y in T has answer a on its future after
t, so Phi_t^{-1}(y) has answer a by flow invariance. (b) V0 is invariant,
so Phi_t maps V0 to V0 near x, and Phi_t^{-1}(int Y ∩ V0) is open in V0 and contains x. QED.

This covers every check in the list, Darboux ones included. An exact test at x alone (x = the
crossing state, a radical tower) does not escape it: the future of x is still known only through
a box, or a box cut by an invariant variety.

**Corollary 5.1.** If A_a has empty interior in M, then any accepted witness for a uses a proper
invariant variety V0 through x, and A_a contains a nonempty set open in V0 (near x when
Phi_t(x) is interior to Y). Proof: with V0 = M, (a) puts a full box inside A_a.

### 5.1 The P branch

Two quoted theorems, **not read** (J8):

* **Q_P.** Every orbit of kind P in M eventually enters W_loc, the local stable set of
  parabolic infinity in M. W_loc is a connected, embedded, real analytic hypersurface of M.
  Its forward image stays in W_loc.
* **Q_T.** For the masses and energy of x, the unstable and stable manifolds of parabolic
  infinity meet transversally. By a lambda lemma, W^s = union over t of Phi_{-t}(W_loc) has
  infinitely many pairwise disjoint sheets that converge in C^1 to a disk D in W_loc.

Q_T is known only in some regimes of masses and angular momentum (quoted). It is not known for
the exact data of `what_is_left_is_open`.

**Theorem 8 (H_P from Q_P).** Under Q_P, A_P has empty interior in M, and A_P is a countable
union of closed nowhere dense sets.

Proof. W_loc is a countable union of compact disks K_j (it is a second countable manifold).
Each K_j is a compact embedded hypersurface piece, so it is closed and nowhere dense in M. By Q_P,
A_P is contained in the union over j and integers k >= 0 of Phi_{-k}(K_j ∩ dom Phi_k). Phi_{-k} is a
homeomorphism between open sets, so each of these is nowhere dense, and closed in its open
domain. A countable union of nowhere dense closed sets has empty interior (Baire, M is locally
compact). QED.

So H_P of the first pass is now a theorem conditional on Q_P. With Theorem 5, every robust part of
F_P (the barrier on Omega_out in P3, robust exit tubes) accepts nothing alone. P needs V0.

**Theorem 7 (no invariant hypersurface for P).** Assume Q_P and Q_T. Let V0 be a real algebraic
invariant variety in M whose real points near some point have dimension n-2 (a hypersurface of
M). Then no subset of V0 that is open in V0 and of dimension n-2 lies in A_P.

Proof. Suppose U, open in V0 and of dimension n-2, lies in A_P. The singular set of V0 has dimension at most n-3 (J9), so
shrink U to a connected open set of smooth points, a hypersurface of M. By Theorem 8's
decomposition, U is a countable union of the closed sets U ∩ Phi_{-k}(K_j). By Baire on U, one of them
contains an open subset U' of U. U' is a hypersurface inside the hypersurface Phi_{-k}(W_loc), so by
invariance of domain U' is open in Phi_{-k}(W_loc). Apply Phi_k: Phi_k(U') is open in W_loc and lies in V0,
since V0 is invariant.

Now V0 = {g_1 = ... = g_r = 0} with g_i polynomial. Each g_i is analytic on W_loc and vanishes on the open set
Phi_k(U'). W_loc is connected and analytic (Q_P), so g_i vanishes on W_loc (J9). So W_loc lies in V0, and by
invariance so does W^s. By Q_T, sheets S_m of W^s, disjoint from D, converge to the disk D in
W_loc. D is a hypersurface of M inside V0, and Sing(V0) has dimension at most n-3, so D has a point p
that is a smooth point of V0. Near p, V0 is a single smooth hypersurface, so V0 equals D near p.
Points of S_m close to p lie in V0 near p, hence in D. But S_m is disjoint from D. Contradiction. QED.

**What is left for P.** By Corollary 5.1 and Theorems 7, 8, an accepted P witness needs an
invariant algebraic variety V0 through x of dimension at most n-3 (codimension at least 2 in M),
with an open piece of V0 near x inside A_P, so inside W^s. This is a strictly smaller and precise
question:

* **L5'.** Is there a rational start x of kind P and a real algebraic invariant variety V0
  through x, of codimension at least 2 in M, such that V0 near x lies in W^s?

If V0 has its own parabolic infinity with Q_P and Q_T inside V0, the proofs of Theorems 7 and 8 run
inside V0 and rule V0 out too. So L5' asks for an invariant variety whose own dynamics has no
transverse homoclinic to infinity, or on which every nearby orbit escapes parabolically. The
known invariant varieties at negative energy (planar, collinear, isosceles for equal masses,
homographic) do not obviously give one: homographic solutions at negative energy are bounded
or collide, and the collinear and isosceles problems are themselves chaotic (quoted, not read).
This is a heuristic remark, not a proof. Also note the gap between "x lies on V0" and "the
witness can name V0": V0 must be given by finitely many rational polynomials with Darboux
identities, so it is defined over Q.

The equality P2 alone. The first pass asked whether a radical tower can certify the critical
speed at a crossing (L5). By Theorem 5 that is not enough: equality at one state is a statement
about the whole future, and that future is known only through T. L5 is absorbed into L5'.

### 5.2 The O branch

**Theorem 9.** Suppose an F_O witness is accepted whose family boxes Z(b) are full boxes in the
section, and the chain from x enters the interior of Z(b_0). Then A_O has nonempty interior in M,
so positive Liouville measure.

Proof. Theorem 5(b) with V0 = M. Liouville measure gives positive mass to open sets. QED.

So under H_O (empty interior of A_O, open, named sorry) the robust F_O format accepts nothing,
and O needs an invariant variety V0 as P does. Whether A_O has positive measure is an open
question attributed to Kolmogorov and Alekseev (quoted, not read). One accepted robust O witness
would settle it. That is not a proof that none exists.

Theorem 7 has no O analogue here: A_O has no known manifold structure like Q_P.

**Volume does not forbid D4'.** The return map preserves the flux measure, which in outer Delaunay
variables has a factor dL, L^2 = 1/(2b) (join by reading). Along b_{k+1} = (3/4) b_k, L grows, so the
shells carry growing measure and disjoint images of equal measure fit
(`the_outer_action_grows_from_one_return_to_the_next_under_a_contracting_rule`).

## 6. V is total and runs in bounded time (Theorem 6)

**Theorem 6.** For each format, V(x, W) halts on every pair (x, W), where W is any finite string,
and its number of rational operations is at most F(|x|, |W|) with F explicit.

Proof. First V parses W. A string that does not parse is rejected. Then it executes the listed
checks. Each check has a fixed finite operation count: one step costs at most n m p (N+2)^3 interval
operations (section 1); a polynomial identity of degree at most D in n variables costs at most the
number of its monomials, at most C(n + D, D), times a bounded cost; an LDL^T of size r costs O(r^3)
rational operations; a box inclusion in a union of k boxes costs O(k log k) comparisons per
coordinate by sorting. The sizes N, n, m, p, D, r, k are read from W. The bit size of every
intermediate number is at most (3N + 4) times the largest bit size in W, because each interval
operation applies to numbers read from W (section 1, chains), so there is no accumulation.
The product of these bounds is F. QED.

This supplies the hand join 1 of the t2-dovetail leaf: the step-bounded test is not needed, V
itself is total with an explicit bound, so "accepted within s steps" is a computable
predicate, and the dovetailer only enumerates strings W by length.

An accepted witness is checked, not found. Enumeration needs only a computable list of
all finite strings, which is clear. For the repo's F-nodes the finder `fate` is an
instance of this split.

## 7. Summary of what V_j(x,w) is, per node

| Node | Witness data over Q | Infinite-time part | Discharged by | Status |
| --- | --- | --- | --- | --- |
| A | start box, family label, exact tests | none | rational evaluation, radical sign test (t1 leaf) | by reading |
| S1, S2 | chains, floors on tubes, next launch box | floor up to re-entry, compact tail | D1, D3, D4 | format given |
| R, M | closed graph of boxes with one margin | all trips | D4 | format given, existence open (T3) |
| P1 | chain to crossing tube | none | D1 | proved (Theorems 1, 2) |
| P2, P3 | invariant variety V0 of codim >= 2 in W^s, chains relative to V0 | whole future | D2 with D1, D3 inside V0 | robust part empty under Q_P (Thm 8); hypersurface V0 empty under Q_P, Q_T (Thm 7); rest is L5' |
| O1, O2 | parametric contracting family (not a finite graph, Prop. 4.1) | infinitely many returns, peaks diverge | D4' | robust form accepts only if A_O has interior (Thm 9) |
| O3 | change-of-pair maps on transitions | all transitions | chain per transition | format given |

## 8. Status and the sublemmas that remain

Shown (modulo J2 to J4, named sorries): Theorems 1, 2 (a validated step is a finite, sound check
and exists with arbitrary tightness for any finite collision-free horizon), 3 (vector barrier),
4 (closed graph), 5 (box-and-variety dichotomy), 6 (V is total with a bound), Proposition 4.1.
Conditional on quoted Q_P: Theorem 8 (H_P). On Q_P and Q_T: Theorem 7. Theorem 9 is unconditional.

Not shown. Each is a precise smaller statement.

* **L1 (J2, J3).** Claim 1.1 and Picard-Lindelof. Textbook. (J4 is now shown, up to J-IA.)
* **L2.** Theorem 2 constants in the three-body lift: uniform M, C, D on K.
* **L3.** A barrier or closed graph of the formats exists for the sets that S, R, M need (T3).
* **Q_P, Q_T.** Quoted, not read. Q_T is not known for the exact data of the target.
* **H_O.** A_O has empty interior. Open. If false, A_O has positive measure.
* **L5'.** A rational start of kind P on a real algebraic invariant variety of codimension at
  least 2 that lies in W^s near it. Open. Under Q_P and Q_T, without it the P branch of T2
  accepts nothing, and T3 fails for P for every format of the kind in Theorem 5.
* **L6.** Uniform estimates as b -> 0 for the O-format family. O1 and O3.
* **L7.** Whether the repo's integrator is an instance of the scheme of section 1 (J6).

**What the second pass changes.** It turns the first pass's hypothesis H_P into a theorem from
Q_P. It replaces L5 by L5', which is about invariant varieties and not about one equality. It
removes the finite-graph O format, which was wrong. It shows the robust O format is at least as
hard as the measure question for oscillatory motions. The statement of the task is **false as
stated** for P if Q_P, Q_T hold and L5' fails: then no finite witness of this kind exists for a
rational start of kind P. The corrected statement is Theorem 5 plus Theorem 6: V is total, and
it accepts only starts in the relative interior of A_a inside an invariant variety.

`--sorries` (totum 0.6.0, 2026-12-18): 34 theorems, 9 rest on sorry (J2, J3 in p1, the width
recursion, the Metzler positivity, Q_P, Q_T, H_O, L5', L3; J4 is shown), 11 on `given`. The full
test suite, ruff and the general theorem check were not run, as instructed.
