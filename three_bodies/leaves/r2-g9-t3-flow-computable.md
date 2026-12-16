# r2-g9-t3: the size of the orbit is a computable real, uniformly in the start

Serves g9-t3 (node T3, join J1 of
[t3-necessary-semidecidability](t3-necessary-semidecidability.md), sorry `flow_computable_on_X`).
Kind: computation. Program:
[r2-g9-t3-flow-computable.totum.py](r2-g9-t3-flow-computable.totum.py).

## Status

**proved-conditional.** The statement is true as stated, with one correction of reading (section 0).
Every step is shown on paper. Six steps are held as named `sorry`s in the program. Five are textbook
(Taylor recurrence, Picard containment, interval enclosure, blow-up alternative, linear uniqueness).
One is my own hand proof (Theorem 2', the width recursion), written out in section 4 but not
machine checked. Nothing here is open. `--sorries` lists exactly those six, all under `flow_computable_on_X`.

## Joins made by reading, and sources

Hand joins (no program checks them):

* J1. The Newtonian orbit lifted by s_ij = 1/r_ij solves the lifted field
  q_ij' = v_ij, u_i' = G sum_j m_j s_ij^3 (x_j - x_i), s_ij' = -s_ij^3 (q_ij . v_ij). The last line is the
  one derivative d/dt (1/r) = -(q . v)/r^3. By reading. The program shows two identities of the lift
  (the pair constraint and the energy) for all states in three directions.
* J2, J3, J4. Taylor recurrence, Picard containment, interval enclosure. As in t2 (J2 to J4 there).
  Sorries `taylor_recurrence_is_the_derivative_of_the_flow`, `picard_inclusion_gives_existence_and_containment`,
  `interval_extension_encloses_the_range`.
* J5. Theorem 2' (section 4). Sorry `validated_chains_in_the_finder_form_exist_with_width_tending_to_zero`.
* J6. Blow-up alternative for a polynomial field: a solution that stays bounded on a finite maximal
  interval cannot exist. Sorry `a_polynomial_orbit_that_stays_bounded_exists_for_all_time`.
* J7. g' = kappa g, g(0) = 0 gives g = 0. Sorry `a_linear_equation_with_zero_start_has_only_the_zero_solution`.
* J8. What "x in X" and "hit" mean is read from t3 section 1 and the top of `general_theorem.totum.py`:
  x is exact rational masses (above 0), gravity, positions, velocities, and a hit distance d > 0 that is
  part of the problem, and "hit" is some pair distance at most d. I use only: the orbit has all pair
  distances above d on the whole interval where it exists (section 0 says what to do if hit means r = 0).
* J9. The program runs the plane (DIM = 2). The prover identities are in three directions. The
  verifier code is written for general DIM but was run only for DIM = 2. The paper argument is for DIM 1, 2, 3.

Sources and read status.

| Source | Status |
| --- | --- |
| t2-finite-checkability-of-witnesses.md, sections 0 to 2 (Theorems 1 and 2, step cost) | read in full for those sections. Theorem 1 is used as written. Theorem 2 is re-proved in a finder form (section 4), and its sum bound is corrected (section 4, remark). |
| t3-necessary-semidecidability.md, header, sections 1 and 7, J1 | read. |
| three_bodies/general_theorem.totum.py, top docstring | read. Used only for what a start and a hit are. |
| Moore, Interval Analysis; Lohner (Taylor enclosures) | named, **not read**. Nothing rests on them: the facts used are J2 to J4, which are textbook. |
| Painlevé (finite-time singularities are collisions for n = 3) | named, **not read**. Not used: Lemma 0 replaces it by an energy bound when the hit distance is positive. |

Evidence, not proof: `report` in the program prints a float RK4 run (4.408539000464542) next to the
certified value for the test start at t = 1/4 (4.408539000464552, width 7e-14). They agree. This is a
sanity check of the code. No claim rests on it.

## 0. The statement, corrected

**Claim.** There is one program F such that, for every exact start x in X, every rational t >= 0 and every
whole number n, F(x, t, n) halts and returns a rational within 2^-n of size(x, t), where size is the largest
pair distance at time t.

Three corrections of reading.

(a) **The gap floor is not used.** The task says the floor q(x,t) > 0 is not known a priori, so the
program must search. The program does search, but the floor never enters a bound. It enters only through
one fact: the lifted orbit exists on [0,t]. Under J8 the floor is known a priori, q >= d, but I do not use that
either, except in Lemma 0 to get existence. If "hit" meant only r = 0, the floor would be unknown and the
proof would be the same, with existence on [0,t] taken as part of x in X (Painlevé would give it, not read).

(b) **The program halts on more than X, and its answers are sound everywhere.** Soundness (Theorem S) holds
for every x with positive pair distances at time 0, and every answer it returns is within 2^-n of the
truth. It halts exactly when the lifted orbit exists on [0,t] (Theorem A, and the remark after it).
So the promise X is used for one thing: existence on [0,t].

(c) **"Uniformly in x" means one program, not one running time.** No bound on the running time as a function
of (n, t, size of x) is shown. A bound would need explicit constants C and D of section 4. With d > 0 the
energy gives explicit speed and distance bounds, so an explicit bound is plausible. **Not shown**, and not
needed for g9-t3, which uses only the Pi_1 and Sigma_1 forms of section 7.

## 1. Setting

Bodies i = 0, 1, 2, masses m_i > 0 rational, gravity G > 0 rational, positions x_i in Q^DIM (DIM 1, 2 or 3),
velocities v_i. Pairs P = {01, 02, 12}. q_ij = x_i - x_j, v_ij = v_i - v_j, r_ij = |q_ij|, rho_ij = r_ij^2.
size(x,t) = max over pairs of r_ij(t).

**Lifted field.** State y = (x_0..x_2, v_0..v_2, s_01, s_02, s_12), in R^n with n = 2 DIM 3 + 3.

    x_i' = v_i,  v_i' = G sum_{j != i} m_j s_ij^3 (x_j - x_i),  s_ij' = -s_ij^3 (q_ij . v_ij).

This is a polynomial field with rational coefficients, degree 4 or 5 (J1). Write it y' = P(y).
Lifted start of x: positions and velocities of x, and s_ij(0) = rho_ij(0)^(-1/2), rho_ij(0) rational and > 0.

**Box, interval, verifier.** As in t2 section 1: a box is a product of rational intervals. `verify_step`,
`verify_chain` are those of t2 (program, section 4), with P the lifted three-body field.

## 2. Lemma 0 (existence on [0,t]) and Lemma 1 (the lift keeps s = 1/r)

**Lemma 1.** Let y be the lifted solution from the lifted start on its maximal interval [0, T*). Then for all
t < T*, s_ij(t) = 1/r_ij(t) > 0, and (x, v) solves Newton's equations.

Proof. For one pair put g = s^2 |q|^2 - 1. The program proves, as a polynomial identity in all variables
(three directions, three pairs, all masses and G), g' = -2 s^2 (q . v) g
(`the_lift_keeps_the_pair_distance_for_each_pair_in_three_directions`). Along the solution g
solves the linear equation g' = kappa(t) g with kappa = -2 s^2 (q . v) continuous, and g(0) = 0 by the choice of
s(0). So g = 0 (J7). Hence s^2 r^2 = 1 for all t < T*, so s never vanishes, and s(0) > 0 gives s > 0
by continuity, so s = 1/r. Substitute s = 1/r into the velocity rates to get Newton. QED

**Lemma 0.** Let x be a start with positive hit distance d and let its orbit have r_ij > d for all pairs on
all of [0, T*). Then T* = infinity.

Proof. The program proves E = sum m_i |v_i|^2 / 2 - G sum m_i m_j s_ij has E' = 0 identically in the lifted
field (`the_lifted_field_keeps_the_energy_exactly`; no use of s = 1/r). So E = E_0 on [0,T*). By Lemma 1, s_ij < 1/d.
Hence sum m_i |v_i|^2 / 2 <= E_0 + G sum m_i m_j / d, so |v_i| <= V for a constant V. If T* < infinity, then
|x_i(t)| <= |x_i(0)| + T* V, and the s_ij are below 1/d, so y stays bounded on [0,T*). This contradicts the
blow-up alternative (J6). QED

So for x in X (J8) and any t, the lifted solution exists on [0,t]. This is the only use of X below.

## 3. The start box: the three-body analogue of the square-root step

In t2 the two-body start box asks an interval [a,b] with a^2 rho <= 1 <= b^2 rho, with rho = |q|^2 rational. Here
there are three such tests, one per pair, with rho_ij = |x_i - x_j|^2 = sum over directions of rational
squares: rational, and above 0 because r_ij(0) > d > 0 (or merely because the start has no overlapping bodies).

**Lemma 3 (shown).** For rational rho > 0 and a whole number k >= 0, put m = floor(4^k / rho),
r = isqrt(m) (the integer part of the square root of m), a = r / 2^k, b = (r+1) / 2^k. Then a >= 0,
a^2 rho <= 1 <= b^2 rho and b - a = 2^-k.

Proof. r^2 <= m <= 4^k / rho, so a^2 rho = r^2 rho / 4^k <= 1. Next (r+1)^2 > m by the definition of the integer
square root, so (r+1)^2 >= m + 1 > 4^k / rho (as m + 1 > floor of a number >= that number's floor plus 1, i.e. m+1 > 4^k/rho).
So b^2 rho = (r+1)^2 rho / 4^k > 1. QED

The test a >= 0 and a^2 rho <= 1 <= b^2 rho is exact rational arithmetic. It says exactly that
rho^(-1/2) lies in [a,b]: both sides are monotone in a >= 0. The program spot-checks Lemma 3 on 32 values of rho
and 5 values of k, and shows that `verify_start` refuses an s interval off 1/r and a moved position. These are
spot checks of a statement proved above.

The start box has degenerate intervals for positions and velocities and width 2^-B for each s_ij.
The box is not on the constraint s^2 rho = 1 (it contains points off it). That does not matter:
Theorem 1 of t2 is about every real point of the box, in particular the lifted start.

## 4. Soundness and existence of accepted chains

**Theorem S (soundness).** Let the start box Y_0 pass `verify_start`, let a chain pass `verify_chain` with total time t
(the h_i add up to exactly t), with last box Y_m, and let p >= 0. Let [lo, hi] = `size_interval(Y_m, p)`. Then
the lifted solution from the lifted start of x exists on [0,t], and lo <= size(x,t) <= hi.

Proof. The lifted start lies in Y_0 (section 3). By Theorem 1 of t2 applied step by step (the next step
starts from the witness box, and the solution is in it), the lifted solution exists on [0,t] and is in Y_m at t.
By Lemma 1 it carries the Newtonian orbit, in fact existence of the lifted solution on [0,t] gives s > 0 and
so r > 0 on [0,t]. For one pair, q_ij(t) lies in the box B of differences, a product of intervals.
Let nearest and farthest be the points of B closest to and farthest from 0. Then |nearest| <= r_ij(t)
<= |farthest|. In each direction the nearest component is 0 if the difference interval contains 0, else its endpoint of
least absolute value, the farthest component is the endpoint of largest absolute value. `pair_distance_interval`
computes the squares near2, far2 exactly. `sqrt_down`, `sqrt_up` give rationals a, b with a^2 <= near2 and
far2 <= b^2 and each within 2^-p of the true square root (integer square roots). So r_ij is in [a_ij, b_ij].
The maximum of three numbers lies in [max of lows, max of highs]. QED

**Width of the read-out.** The width of [lo, hi] is at most 4 w + 2^(1-p), with w the largest component width of Y_m
(DIM <= 3). Proof: for each pair, |farthest| - |nearest| <= |farthest - nearest| (triangle inequality)
<= the diameter of B <= sqrt(DIM) 2 w <= 4 w. Add the two roundings. The max of intervals has width at most the largest width.

**Theorem 2' (accepted chains of small width exist; J5).** Suppose the lifted orbit y exists on [0,t].
Let eps > 0. Then there are m, N, B so that the chain below is accepted and its last box has component width below eps.
The chain: h = t/m, order N at every step, Y_0 = start box with s width 2^-B, and for i = 0..m-1

    Yhat_i = Y_i + [-rho, rho] in every component,   Y_{i+1} = round_out(computed box of step i, B bits).

Proof. Fix rho = 1. Let K = {z : max-norm distance from z to y([0,t]) <= 2}, compact. Constants, all for boxes
inside K:

* M: |P_v(Z)| <= M for every component v and every box Z in K (the natural interval value is bounded
  since P is a polynomial and K is bounded).
* C: for k = 1..N, every component of a_k(Y) has width at most C times the largest component width of Y.
* D: every component of a_{N+1}(Z) has width at most D.

C and D exist. The width of the sum of intervals is the sum of widths. For a product, the width is at most
|A| w(B) + |B| w(A) (for a, a' in A and b, b' in B, |ab - a'b'| <= |a||b - b'| + |b'||a - a'|), where |A| is the largest absolute value in A.
The a_k are built from the field by sums, products and multiples by 1/k (the recurrence), starting from boxes in
K, so all magnitudes are bounded by constants of K and N, and the width is linear in the width of the input box by
induction on the operations. This is the standard Lipschitz property of the natural extension.

Take h = t/m with h <= min(1/2, 1/(2M)). Suppose y(t_i) lies in Y_i and w_i <= 1 (w_i the largest component width).
Then Y_i lies in the ball of radius w_i around y(t_i), so Yhat_i lies in the ball of radius w_i + 1 <= 2 and so inside K.

* (P): Y_i + [0,h] P(Yhat_i) lies in Y_i + [-hM, hM], which lies in the interior of Y_i + [-1, 1] = Yhat_i since hM <= 1/2 < 1.
* (E): the computed box is the sum over k <= N of h^k a_k(Y_i) plus h^(N+1) a_{N+1}(Yhat_i). Its width is at most
  w_i + (sum over k = 1..N of h^k) C w_i + h^(N+1) D <= (1 + 2 C h) w_i + D h^(N+1), using sum h^k <= 2h for h <= 1/2.
  Outward rounding adds 2 * 2^-B in a component. So

      w_{i+1} <= (1 + 2 C h) w_i + D h^(N+1) + 2^(1-B).

Iterating, with (1 + 2Ch)^i <= e^(2Ct) for i <= m, and w_0 = 2^-B,

      w_i <= e^(2Ct) (2^-B + t D h^N + m 2^(1-B)).

The right side is non-decreasing in i. Choose N = 1, then m large so that e^(2Ct) t D h^N <= min(1, eps)/3 (and h small as asked above),
then B large so that e^(2Ct)(2^-B + m 2^(1-B)) <= min(1, eps)/3. Then w_i <= min(1, eps) for all i by induction,
so the hypothesis w_i <= 1 holds at every step, the step is accepted (P and E hold, Y_{i+1} contains the computed box), and
y(t_{i+1}) lies in Y_{i+1} by Theorem 1 of t2. QED

(One caveat: C, D, M depend on N. I fixed N = 1 in the proof, so the dependence is harmless. The chain with N = 1 is Euler-like
and needs a huge m. The existence statement does not care.)

Remark (correction of t2). In t2, Theorem 2, the bound "the sum of h^k for k >= 1 is at most C h w" is off by a factor.
The sum is at most 2h for h <= 1/2, which gives 2C. The conclusion there is unchanged.

## 5. The program F and Theorem A (it halts)

F(x, t, n):

1. Compute rho_ij and the lifted field P (rational coefficients G m_j and signs).
2. **Universal search.** Enumerate all finite data W = (B, p, m, list of (h_i, N_i, Yhat_i, Y_{i+1})) of rationals
   in a fixed computable order, and for j = 1, 2, 3, ... check the first j of them (dovetailing; each check
   terminates, and checks are independent).
3. For each W: build Y_0 with s widths from Lemma 3 at B bits and the exact positions and velocities. Run
   `verify_start`, then `verify_chain` with total t (an empty chain if t = 0). If it accepts, compute
   [lo, hi] = `size_interval(Y_m, p)`. If hi - lo <= 2^(1-n), return (lo + hi)/2.

Each check is a finite number of exact rational operations (t2 section 1 cost).

**Theorem S'.** Whatever F returns is within 2^-n of size(x,t), for every x with positive pair distances at 0
(Theorem S: the interval contains size, so the midpoint of an interval of width <= 2^(1-n) is within 2^-n).

**Theorem A.** If the lifted orbit from x exists on [0,t], then F(x,t,n) halts. In particular it halts for every x in X (Lemma 0).

Proof. By Theorem 2' with eps small and p = n + 3 there is an accepted chain W of rationals of the form above
(Yhat, Y_i are rational by construction and rounding). Its last box has width w < eps with 4 w + 2^(1-p) <= 2^(1-n)
when eps = 2^-(n+3). So W passes step 3 and appears in the enumeration at some finite position. F returns at the latest then. QED

What the program runs is a **finder** inside this scheme, not the universal enumeration: round j tries j equal steps,
order 3 + j, 24 + 12 j bits, and `find_yhat` (a Picard iteration that pads the box) for each Yhat. I do **not** claim
that this diagonal family contains an accepted chain for every x (that needs the constants of Theorem 2' to behave
along the diagonal, **not shown**). The claim for F is the universal enumeration. The program shows the diagonal finder
working on one start: at t = 1/4 with n = 40 it halts at round 4, after widths 4e-6, 7e-9, 2e-11, 7e-14, and its
certified interval has width 7e-14 (exact Fractions; the widths are printed as floats for display).

**Remark (the floor).** The accepted chain also gives a certified lower bound on every pair distance on [0,t]: the near2 values
of the Yhat boxes. It is a lower bound on the true floor q(x,t), not shown to be tight, and the program does not use it. So the
statement "q(x,t) is not known a priori" is true for the search and harmless: F never needs q.

**Remark (outside X).** If a pair collides before t, no chain can be accepted (a chain accepted would
by Theorem S give a lifted solution on [0,t], and at a collision s blows up), so F does not halt there. This is allowed:
X is a promise.

## 6. What the statement does not say

* Nothing about the running time (section 0 c).
* Nothing about t real. For a real t the same program gives size at rational t, and size is continuous in t
  (the orbit is continuous), which is all that section 7 needs.
* Nothing about E < 0 or about the kind (B, P, O). The program needs only existence on [0,t].
* Mass ratios, G and positions are rational by the definition of x. With irrational data the lifted start would
  not be a box with exact rational positions, and the statement would be a different one.

## 7. Use for t3

Let a_n(x,t) = F(x,t,n). Then for rational R and rational t:

* size(x,t) <= R iff for all n, a_n <= R + 2^-n. (If size <= R then a_n <= size + 2^-n. If the right side
  holds for all n then size <= a_n + 2^-n <= R + 2^(1-n) for all n, so size <= R.) This is Pi_1 in x, uniformly.
* size(x,t) > R iff for some n, a_n > R + 2^-n. (If a_n > R + 2^-n then size > R. If size > R, take n with 2^(1-n) < size - R.) This is Sigma_1.
* Since size is continuous in t, "size(x,t) <= R for all real t >= 0" is the same as "for all rational t >= 0".

These are the facts used in t3 sections 3 to 5 for the classes of B, P, O (J1 there). With them J1 of t3 is
discharged, conditional on the textbook sorries above, on Theorem 2' (section 4, hand proof), and on the reading J1
of section "Joins" (the lift). Nothing in t3 that depends on J2 and J3 there is changed.

## 8. Smaller obligations left

None is open. In decreasing order of how much I would audit:

1. Theorem 2' (hand proof; width Lipschitz of the recurrence). Move into a program only with induction over series, which totum lacks.
2. The lift equations J1 for DIM = 3 (the prover shows two identities, not the field itself).
3. The explicit running-time bound (section 0 c), which t3 does not need.
