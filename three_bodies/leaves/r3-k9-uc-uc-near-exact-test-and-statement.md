# r3-k9-uc-uc-near-exact-test-and-statement: the exact test and the interface for U_c

Leaf `r3-k9-uc-uc-near-exact-test-and-statement` (serves k9-uc, kind reduction).
Program: [r3-k9-uc-uc-near-exact-test-and-statement.chem.py](r3-k9-uc-uc-near-exact-test-and-statement.chem.py)
(30 theorems, 5 `sorry`, listed in sec 8).

**Status: reduced.** This is a second pass. It is sharper than the first in three ways.

1. **Decidability no longer rests on a textbook integrator or on the fall tracking.** The window is a
   rational horizon N, computed from (S, T, K) alone (sec 2). The test runs a certified Euler polygon
   whose error bound is proved in the program, Gronwall included (sec 3). So "HIT1 is decided off the
   grazing set" is proved, with two hand joins (the differential inequality and the bootstrap).
   The textbook integrator is used only for the *cost* claim "polynomial in S".
2. **The fall tracking is moved out of the decision.** It now only says what HIT1 *means*: that the
   window holds the first pericentre pass (sorry `first_pericentre_pass_lies_inside_the_horizon`).
3. **The test and the return map are one computation.** Since N covers a full Kepler period, the run that
   decides HIT1 also finds the first return to the apocentre section and its exit data, which is the
   input of the return-map problem KM (sec 5, 6).

What the task asks, and the verdict:

* (a) "HIT1 is decidable, in time polynomial in S": **false as worded** at grazing launches (least distance
  exactly one), and "polynomial in S" alone is **ill-posed** (the cost also grows with log(1/margin) and
  the input length). The window "t1 + W, W = O(1)" is **ill-posed** with t1 the Kepler time (sec 1).
  The corrected (a) is Theorem A: proved, off the exceptional set, with the cost polynomial on a
  textbook join.
* (b) "no hit in the window gives S1 or S2 of D": **false as worded** (sec 5). It is replaced by an
  interface, Theorem B, and the decision problem KM, which is named and not solved.

## Joins made by reading (no program checks them)

1. Units and symbols of note 95 sec 1, as read in [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md):
   K = 1 + gamma, B = |V|^2/2 - K/R, P = S T/K, |Y x V|^2 = S T. Not re-derived.
2. The point-mass facts of r2-g6b sec 1 (half period t1, t1^2 = pi^2 K^2 S^3/(2K - T)^3, the bounds
   pi^2 S^3/(8K) <= t1^2 <= pi^2 S^3/K for 0 < T <= K). Proved there in chemlean; used here.
3. **The differential inequality (sec 3.2).** From the Lipschitz bound and Cauchy-Schwarz, the squared gap g
   between the true state and the polygon has g' <= 2 L g + 2 sqrt(g) delta. The program then shows
   g' <= (2L + 1) g + delta^2 and runs Gronwall on it. The first step is by hand.
4. **The bootstrap (sec 3.3).** Every gap stays >= 1/2 along both paths while the error is small. Hand.
5. pi < 22/7 (Archimedes). Textbook, not read. It enters only as a hypothesis of one theorem.
6. NOHIT means no pair distance below one. Whether the floor is "< 1" or "<= 1" I did not settle; sec 3.5
   treats both, and only the side that carries the grazing case changes.
7. The tree names O3 ("verify the transitions through close encounters") and T3. KM is the part of
   them about the returns of one outer orbit. Named, not solved.
8. Whether H7 (h77, note 186, the "rational returns" height descent H73) applies after a return. I did
   not read H73. Sec 6 only flags it.

**Sources and read status.**
Read: r2-g6b-low-spin-plunge-Uc.md in full (sec 4, 6, 9 as asked; sec 9 routes P <= P0 to "integration
to t1, then S1, S2", which sec 5 here corrects); the head of [r3-k9-uc-uc-fall-tracks-kepler](r3-k9-uc-uc-fall-tracks-kepler.md)
(sec 0: the fall tracking is proved-conditional for P >= P0 and does not hold for P < P0);
chemlean `docs/specs/language.md`, `every-case.md` (part) and `growth.md` (the `gronwall` rule);
the headers of `three_bodies/fact_a_motion_exists.chem.py` (Euler polygons converge to the motion) and
`fact_the_motion_depends_on_its_start.chem.py` (I copied its pattern for Gronwall over spans).
Quoted only, nothing rests on them: notes 183 to 187, h77 (through r2-g6b), LEAF_B.md section H (through
the round 2 leaves). Textbook, not read: verified Taylor integration; exact arithmetic of real algebraic
numbers; Sitnikov and Alekseev oscillatory motions (named in sec 5 as a known kind, nothing rests on it);
the Kepler map. No outside source was read.

## 0. Setting

Rational masses m1, m2, m3 (M = sum), rational Jacobi data: (q, u) for the pair, (Y, V) for the third body
about the pair centre. Y.V = 0, S = |Y|, |Y x V|^2 = S T, so |V|^2 = T/S, P = S T/K. The class is

    Lambda = { such launches with all gaps >= 1 at t = 0, T <= K/2, and phi'(0) < 0 },

where phi(t) = Y(t).V(t) = R R'. phi'(0) < 0 says the third body starts at an apocentre and falls.
phi'(0) = |V|^2 + Y.A, with A the acceleration of the third body about the pair centre. It is an
algebraic number in the rational data (square roots of rational distances). Its sign is decidable by exact
algebraic arithmetic (textbook, not read), so membership in Lambda is decidable.

The apocentre section is Sigma = { Y.V = 0, d(Y.V)/dt < 0 }. Lambda lies in Sigma.

## 1. What is wrong with the task's wording

1. **Grazing.** If the least pair distance over the window is exactly one, no finite certified computation
   tells "< 1" from "= 1" (`a_grazing_distance_has_no_certificate`: every enclosure of radius eps leaves
   both sides open). So "decidable" fails at such launches. This is the usual line between an open and a
   closed condition. Do such launches exist? If a path of launches joins one that hits to one that stays
   clear, the least distance is continuous along it and takes the value one: a grazing launch lies on the
   path. The float runs of r2-g6b sec 8 (hit at P = 3, 5, 7; clear at P = 9, 12, with S = 200) make that
   likely. That is a float run: evidence, not proof. Whether a *rational* launch grazes is not known
   (sorry `rational_launches_avoid_the_exceptional_set`; it may be false).
2. **The window.** A relative error eps in the Kepler time t1 shifts the true pericentre by eps t1, and
   eps t1 >= 1 once eps^2 S^3 >= 8K/9 (`relative_error_in_t1_gives_an_unbounded_shift`). The fall
   tracking gives eps = O(P^-2) at best, which shifts by >= 1 whenever P^4 <= S^2
   (`relative_error_P_minus_two_shifts_by_more_than_one`). On U_c, P is a power of ln S. So
   "[0, t1 + W] with W = O(1)" does not contain the pass in general. For P < P0 the fall tracking is not
   even proved (r3 fall-tracks leaf, sec 0).
3. **"Polynomial in S".** The cost of a certificate grows like log(1/mu), mu the margin of the least
   distance from one. mu is not bounded below in terms of S, and it goes to 0 near grazing. Also a
   rational input has a length of its own. The correct form is polynomial in S, log(1/mu) and the length.
4. **(b).** See sec 5.

## 2. The corrected window: a rational horizon

Fix rational W > 0 (W = 18 covers an inner period 2 pi a^(3/2) for a <= 2). Let N0 be the least whole
number with

    N0^2 (2K - T)^3 >= 4 (22/7)^2 K^2 S^3,

and N = N0 + W. N is computed exactly from the rational data (a comparison of rationals for each
candidate, and N0 is found by bisection).

* `horizon_covers_the_full_kepler_period`: N0 > 2 t1, the full Kepler period from apocentre to apocentre
  (with pi < 22/7, join 5).
* `least_horizon_is_order_S_three_halves`: with T <= K/2, (N0 - 1)^2 < (32/27)(22/7)^2 S^3/K. So
  N = O(S^(3/2)/sqrt(K)).

**Definition.** HIT(H) for rational H: some d_ij(t) < 1 at some t in [0, H].
**HIT1(S, launch) := HIT(N).** It is a predicate of the rational data alone. It does not use the orbit to
pick its window, so it has no "first turning time" in its definition (the first pass of this leaf did,
and its decision needed the fall tracking to end).

**What HIT1 means.** If the first pericentre pass, plus W, ends before N, then every hit "in the first
plunge" is a hit of HIT1. That is the sorry `first_pericentre_pass_lies_inside_the_horizon`. It needs the
time part of the fall tracking: true pass time <= 2 t1 - W, a relative error below about 1, far weaker
than O(P^-2). For P >= P0 it should follow from the r3 fall-tracks leaf (not checked here); for P < P0
it needs the arrival time when the hierarchy fails, which no leaf has. HIT1 also catches hits on the way
out (the inner pair may be pumped and hit later in the same outer period). That is right for D: any hit
removes the launch.

## 3. Theorem A (the corrected (a)) and its proof

**Theorem A.** Let the launch be rational and in Lambda, and H = N.

* (A1) If HIT(H), a finite computation certifies it.
* (A2) If no pair distance on [0, H] is <= 1, a finite computation certifies CLEAR(H).
* (A3) So HIT(H) is decided, by running both searches, for every launch off the exceptional set
  X = { min over [0, H] of min d_ij = 1 }. On X neither search ends (sec 1, item 1).
* (A4) The procedure also reports the first return to Sigma before H, with its exit state enclosed to any
  precision, unless Y.V has a double zero before it (a second exceptional set X').
* (A5) Cost: with the polygon of sec 3.1, finite but exponential in L H. With a high-order Taylor method
  (sorry `high_order_integrator_cost_is_polynomial`, textbook), polynomial in H = O(S^(3/2)), in
  log(1/mu) and in the input length.

Nothing in (A1) to (A4) uses the fall tracking or a textbook integrator.

### 3.1 The polygon

Write z = (x, v) for the positions and velocities of the three bodies, z' = F(z), with the norm
|z| = max over bodies of max(|x_i|, |v_i|). A rounded Euler polygon with step h is: z_0 = a dyadic
rounding of the rational start, and z_(k+1) = a dyadic rounding of z_k + h F~(z_k), where F~ is F with
its square roots replaced by dyadic enclosures. The polygon z~ is the straight line between nodes, with
slope s_k = (z_(k+1) - z_k)/h. Every quantity is rational and computed exactly. (This is Euler's polygon
of `fact_a_motion_exists.chem.py`, with rounding added. That file proves that exact polygons converge to
the motion; I do not use its theorems, only its idea.)

### 3.2 The a posteriori bound

*Lipschitz.* Where every gap is >= 1/2, the field is Lipschitz with L = max(1, 32 M). The acceleration
block for a pair, m_k (I - 3 n n^T)/d^3, has eigenvalues m_k/d^3 (twice) and -2 m_k/d^3, so norm
<= 2 m_k/d^3. Row i of the acceleration part sums to 4 (M - m_i)/d^3 (`block_row_sum_of_the_acceleration_jacobian`),
at most 32 M for d >= 1/2 (`lipschitz_constant_at_gaps_one_half`). The row of x' = v adds 1.

*Defect.* On step k, at time t_k + tau, the defect |z~' - F(z~)| = |s_k - F(z~)| is at most
r_k + L h |s_k| (`euler_step_defect`), where r_k >= |s_k - F(z_k)| is the rounding and root error. r_k is
computed with rational interval arithmetic, so delta = max_k (r_k + L h |s_k|) is a computed rational.

*Gronwall.* Let g be the squared gap between z and z~ (a sum of squares, so it is differentiable where
the max-norm is not). Join 3: g' <= 2 L g + 2 sqrt(g) delta. Then g' <= (2L + 1) g + delta^2
(`defect_enters_the_squared_gap_as_a_constant`, from 2 q delta <= q^2 + delta^2). With Kg = 2L + 1 and
c = delta^2, chemlean's `gronwall` rule gives g < a E + W with E' = Kg E, W' = c E
(`the_squared_gap_obeys_gronwall`). Over a span of length 1/(2 Kg), E <= 2 and W <= 2 c t, so g goes from
below a to below 2a + c/Kg (`over_one_span_the_gap_is_at_most_twice_plus_c_over_Kg`, by `joined`). After n
spans g + c/Kg <= 2^n (a + c/Kg) (`over_n_spans_the_gap_is_at_most_2_to_the_n_times_a_plus_c_over_Kg`, by
`repeats`). With n = ceil(2 Kg H) spans to reach H, the bound on [0, H] is 2^n (a + c/Kg). If that is at
most eps^2 (`bits_needed_for_a_clear_or_hit_certificate`), every true state is within eps of the polygon.
These are the program's proofs; the step from them to the motion is joins 3 and 4.

### 3.3 The bootstrap (join 4)

The Lipschitz bound needs gaps >= 1/2 along both paths and the segment between them. Check, on the
computed polygon, that every gap is >= 1/2 + 2 eps on each segment (a quadratic minimum on a line, exact),
with eps <= 1/16. While the true error is < eps, every point between the two paths is within eps of the
polygon, so its gaps are >= 1/2. In (A1) the true gaps up to t' are >= 3/4, so the computed ones are
>= 3/4 - 2 eps >= 1/2 + 2 eps and the check passes there. The error bound holds while this is so; it gives error < eps; and the true distances are
continuous. So there is no first time at which it fails (the same argument as join 3 of
`fact_the_motion_depends_on_its_start.chem.py`, which I read). The true motion exists on [0, H] while the
gaps stay >= 1/2 (`fact_the_motion_goes_on.chem.py`, header read).

### 3.4 The two certificates

Let dt be a computed distance on a polygon segment and eps the bound of 3.2. The true distance d has
|d - dt| <= 2 eps (`clear_and_hit_certificates`).

* **HIT.** Some time on a segment where the computed distance dt has dt + 2 eps < 1. Then d < 1 there.
* **CLEAR.** On every segment of [0, H], the least computed distance minus 2 eps is > 1.

*Why each search ends when it should.* (A1) If the true motion hits, let dmin < 1 be a value it reaches
and v = max(3/4, (1 + dmin)/2). Then 3/4 <= v < 1 (`a_hit_has_a_margin_before_any_collision`). Up to the
first time t' at which some distance equals v, all gaps are >= v, and 1 - v > 0 is a margin. On [0, t'] the
true |F| is bounded (gaps >= 3/4 and the energy bound `speed_bound_from_energy_when_gaps_are_at_least_three_quarters`).
Take h = 2^-j and the rounding 2^-2j. As j grows, |s_k| stays bounded (by |F| on the true path plus L eps)
and delta -> 0, so 2^n (a + c/Kg) -> 0 at fixed n. For large j, eps < (1 - v)/4, and at t' the computed distance is
<= v + 2 eps, so dt + 2 eps <= v + 4 eps < 1: the HIT test passes at t'. (The run is stopped at the first
HIT, so it never has to follow the motion past t' into a collision.) (A2) If every distance on [0, H] is > 1, the least one, mu + 1, is attained on the
compact interval, so mu > 0. The same limit makes eps < mu/4, and CLEAR passes. Running j = 1, 2, 3, ...
gives both searches; at most one can succeed, because both certificates are sound.

### 3.5 The exceptional set, and the "<= 1" convention

If min d = 1 exactly, neither test ever passes (`a_grazing_distance_has_no_certificate`). Under "< 1" such a
launch is CLEAR but never certified; under "<= 1" it is HIT but never certified. Either way the run does not
end on X. Nothing else blocks it. At t = 0 a contact is algebraic and decided exactly (sec 0). At an interior
time it is the value of an ODE solution, and no zero test for that is known to me.

### 3.6 Cost

Spans: n = ceil(2 (2L + 1) H). The polygon needs h with 2^n L h sup|s| <= eps^2, so the number of steps is
about 2^n sup|s| H / eps^2: exponential in L H = O(M S^(3/2)). This is finite, which is all (A3) needs.
A Taylor method of order q = O(b) with b = O(L H + log(1/mu)) bits and O(L H) steps costs a polynomial in
H, log(1/mu) and the input length: polynomial in S for a fixed margin. That rests on the sorry
`high_order_integrator_cost_is_polynomial` (textbook, not read). The count itself is a hand estimate.

### 3.7 (A4): the return

phi = Y.V is a polynomial in the state. Along the polygon its enclosure is computed with the state. The run
certifies phi > 0 at some node (past pericentre), then the first later node with phi < 0, and, on the
segment between, phi' < 0 (so one simple zero). Bisection on that segment encloses the return time and the
exit state z_1 to any precision. That needs phi' != 0 at the zero, which is the definition of Sigma. If Y.V
has a double zero first (a tangent touch of the section), the sign test does not end: that is X'. If no
return is found before H and the run is CLEAR, the procedure reports CLEAR-NO-RETURN; by the sorry
`first_pericentre_pass_lies_inside_the_horizon` and N >= 2 t1 this should not happen often, but it is
a possible output and is not excluded.

**Outputs of the test.** HIT; or CLEAR with a return z_1 in Sigma (enclosed); or CLEAR-NO-RETURN; and
on X or X' it runs for ever. This is the exact rational test that r2-g6b sec 4 asked for.

## 4. What the test does for D, by case of P

* **P <= P0 (U_c-near).** The test is all that is available. After HIT the launch leaves the family. After
  CLEAR with a return, the new state is generally not hierarchical in the inner pair, and nothing
  perturbative applies to the next pass either. The float runs of r2-g6b sec 8 (S = 200: P = 3, 5, 7 hit
  within about 60 time units after pericentre; P = 9, 12 did not) are evidence, not proof, that CLEAR is
  rare there.
* **P0 < P <= C0 (ln S)^(2/3)/K (U_c-mid).** The test normally says CLEAR with a return, and z_1 is the
  input of the return map.

## 5. (b) as worded is false

(b) says: each launch with no hit in the window satisfies S1 or S2 of D (compact motion, or positive-speed
escape). Three reasons it cannot be claimed.

1. S1 and S2 are certificates D must *produce* (LEAF_B tree), not consequences of a finite window. A finite
   window says nothing about later times; a launch CLEAR on [0, N] can hit at the next pericentre.
2. The dichotomy is not exhaustive. Unbounded orbits that come back again and again (limsup R = infinity,
   liminf R finite) are neither compact nor escapes. Such oscillatory motions are known in some three-body
   problems (Sitnikov, Alekseev; textbook, not read, nothing rests on it). In U_c, r2-g6b sec 5 gives the
   mechanism conditionally: a kick that changes sign in the inner phase gives returns with apocentres as
   large as you like.
3. The state at time N is in general not at an apocentre, so no "S1" can be read from it.

So (b) becomes an interface (Theorem B) plus a decision problem (KM).

## 6. Theorem B: the return map on apocentre data

Let Phi be the first-return map to Sigma: from x in Sigma, follow the orbit to the next point of Sigma,
if there is no hit before it. (Its domain is where that happens.)

**Facts (in the program).**

1. **The new apocentre.** At an apse, 2 B R^2 + 2 K R = h^2. With B < 0 and w^2 = K^2 + 2 B h^2, the roots
   are (K +- w)/(-2B) (`apse_equation_is_solved_by_the_two_roots`); a maximum of R needs B < 0
   (`apocentre_exists_iff_outer_binding_is_negative_at_the_return`); the apocentre is the larger root
   (`the_new_apocentre_is_the_larger_root`) and is <= K/(-B) (`a_larger_binding_gives_a_larger_apocentre_bound`).
   At the launch this gives w = K - T and apocentre S (`the_launch_is_the_apocentre_and_data_return_S`).
   So from the exit state the new data are S1 = (K + sqrt(K^2 + 2 B1 h1^2))/(-2 B1) with the osculating B1,
   h1 of z_1. *Caveat:* the true section point is a zero of Y.V, where R' = 0 exactly; the osculating
   apocentre formula and the true R(z_1) differ by the tidal part of the energy (r3 fall-tracks leaf sec 0:
   osculating B moves by up to order P^-3 at pericentre). At the return, far out, the true S1 = |Y(z_1)| is
   what is computed, and the formula is a cross-check, not a definition.
2. **(S, T) and (S, B) carry the same data on Sigma:** T = 2 S B + 2 K
   (`apocentre_section_data_S1_T1_equal_S1_B1`). So "(S1, B1 = B + delta(B))" of the task is the outer part
   of Phi(x), with delta(B) := B1 - B. The inner part (q, u) at z_1 is also an output.
3. **Time.** The outer half period is pi K/(-2B)^(3/2) (`half_period_squared_in_terms_of_B`). The Kepler
   map phi_(n+1) = phi_n + omega T_out(B_(n+1)), B_(n+1) = B_n + delta(B_n, phi_n), is a *model* of Phi, not
   Phi.
4. **Computable, not rational.** Phi(x) is a computable real point, enclosed to any precision (A4). It is
   not rational in general, so the next step of D starts from computable data. Theorem A applies to such
   starts too, with "rational" replaced by "enclosed to any precision": the polygon starts from a dyadic
   point within a known a of the start, and a is a term of 3.2. Only the exact sign tests at t = 0 (sec 0)
   are lost, and at a return they are not needed: z_1 is in Sigma with phi' < 0 certified. What may be lost
   is H7's rational height descent (H73), which I did not read (join 8).

**Theorem B (proved, modulo joins 3, 4).** For x in Lambda, or a computable point of Sigma with all gaps > 1,
off X and X': the test of sec 3 outputs HIT, or CLEAR-NO-RETURN, or Phi(x) with enclosures as small as asked;
and in the last case (S1, B1, h1, inner state) are computable from it by fact 1. If B1 >= 0 at the return
point, there is no next apocentre along the Kepler model, and an escape certificate is needed (sorry
`escape_certificate_from_the_apocentre_section_state`).

**KM (named, not solved; sorry `kepler_map_decision_problem_O3`).** Given x in Sigma, decide which holds:
(i) some Phi^n(x) is undefined by a hit; (ii) escape is certified at some step; (iii) the motion is compact
(S2); (iv) none of these, which includes the oscillatory orbits of sec 5. The task of D is to rule out (iv)
on the launches it must cover, or to cover them another way. This is the part of O3 and T3 about one outer
orbit's returns.

## 7. What G6b may say

**"U_c is not covered by any bound on R. It is handled by the exact test HIT1 = HIT(N) with N a rational
horizon of order S^(3/2) (Theorem A: decided off the exceptional set X; polynomial cost on a textbook join),
by the return map Phi it computes (Theorem B), and by the decision problem KM on the returns, which is
open."**

G6b may not say: that HIT1 is decidable for every rational launch (open: X may hold one), that CLEAR implies
S1 or S2, that D is complete on U_c, or that R <= S^c for all time.

## 8. The sorries

`uv run chemlean --sorries` lists five (30 theorems; the run ends "not finished" because of them):

1. `high_order_integrator_cost_is_polynomial`: textbook, not read. Only the cost of (A5) uses it.
2. `first_pericentre_pass_lies_inside_the_horizon`: the time part of the fall tracking, needed only for the
   meaning of HIT1 (P >= P0: likely from the r3 fall-tracks leaf, not checked; P < P0: open).
3. `rational_launches_avoid_the_exceptional_set`: open, and may be false. With it, HIT1 is decidable on all
   rational launches.
4. `escape_certificate_from_the_apocentre_section_state`: F2 from an exit state.
5. `kepler_map_decision_problem_O3`: KM, open.

Compared with the first pass: the textbook Taylor bound no longer carries decidability, and the
first-turning-time sorry no longer carries termination.

## 9. Float evidence

None run here. The only float numbers are the quoted runs of r2-g6b sec 8, marked as evidence there.
