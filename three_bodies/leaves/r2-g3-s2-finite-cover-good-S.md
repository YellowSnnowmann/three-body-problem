# r2-g3-s2-finite-cover-good-S: a finite list of (box, S) pairs

Serves `g3-s2`. Status: **proved on the textbook joins below, for a
corrected statement.** Two parts of the statement as given are changed:
the endpoint values must be excluded from S (which also removes the
need for a per-box T), and nothing is said about what happens after the
window. The program is `r2-g3-s2-finite-cover-good-S.totum.py`.

## Joins made by reading, and sources

- Sources read: `s2-transversal-exit-section.md` D1, D2 (read).
- Not read, from memory, textbook: analytic dependence of the flow on
  initial data (J1); a non-zero analytic function of one variable has
  finitely many zeros on a compact interval (J2); the implicit function
  theorem, the intermediate value theorem, finite subcover (J3).
  Guillemin-Pollack on stability of transversality: not read. The proof
  below does not quote it. It re-proves the one case it needs.
- The leaf `r2-g3-s2-inertia-section` is in this tree (read in part:
  its part (a) and setting). Its I is the polar moment of inertia
  I = sum m_i |x_i|^2, a polynomial in the positions, analytic by J1,
  positive off triple collision, with no label (J4). This leaf uses only
  that I is real analytic on Omega. So (H-lab), (H-jump) and (H-simple)
  of the older leaf are not needed. A different, labelled I would need
  its own check.
- Float runs: none.
- Program: checks two small inequalities. J1 to J3 are two named
  `sorry`s. `--sorries` lists exactly those two.

## Setting

Omega is the open set of states with negative energy and no collision.
Phi(t, y) is the flow. Its domain D in R x Omega is open, and Phi is
analytic on D (J1). T*(y) is the end of the orbit of y. K in Omega is
compact, with each orbit defined on [0, T*(y)).

**Window.** T*(y) is lower semicontinuous, because D is open: the set
{y : T*(y) > T} is open for each T. A lower semicontinuous function
reaches its infimum on a compact set. So inf_K T* = min_K T* > 0, and
the sup of admissible T is positive. Fix T with 0 < T < min_K T*. Then
the compact set [0,T] x K is inside D, and so is a neighbourhood of it.
(How large T can be taken is not given here. It needs a quantitative
floor for T*, which is the leaf `s2-validated-segment-floor`.)

**Section.** f(t, y) = I(Phi(t, y)) is analytic on D. For a level S put
g_S = f - S. An S-crossing of y in the window is a zero t of g_S(., y)
in [0, T].

## The bad set of one orbit is finite

For y0 in K define

    B(y0) = { f(t, y0) : t in [0,T], d_t f(t, y0) = 0 } union { f(0, y0), f(T, y0) }.

**Lemma 1.** B(y0) is finite.

Proof. If f(., y0) is constant, then B(y0) is one value. Otherwise
d_t f(., y0) is analytic and not identically zero, so it has finitely
many zeros in [0,T] (J2). Its values f are finitely many. Add two end
values. QED.

So for every y0 there are uncountably many S in [S1, 2 S1] outside
B(y0). (The older leaf had a countable set for the whole orbit. On a
window it is finite, and this is what makes the cover easy.)

## Openness: the main step

**Lemma 2 (good S is open in y).** Let y0 in K and S not in B(y0). Then
there is an open neighbourhood N of y0 in Omega, and numbers m >= 0,
eps > 0, and real analytic functions tau_1 < ... < tau_m on N, with the
following. For every y in N:

1. [0,T] is in the domain of the orbit of y.
2. The S-crossings of y in [0,T] are exactly tau_1(y), ..., tau_m(y),
   all in the open interval (0,T), and each is a simple zero.
3. |d_t f(tau_k(y), y)| >= eps for every k.
4. The sign of d_t f(tau_k(y), y) is the sign at y0, and so is the sign
   of g_S(0, y). In particular the count m and the in/out pattern
   (signs alternate, since the zeros are simple) are the same as at y0.

Proof. Write g = g_S.

*Step 1, the zeros of y0.* S is not f(t, y0) for any t with d_t f = 0,
so every zero of g(., y0) in [0,T] is simple. S is not f(0,y0) or
f(T,y0), so every zero is in (0,T). If g(., y0) had infinitely many
zeros it would be identically zero (J2), then f(.,y0) is constant, and
S = f(0,y0) is in B. So the zeros are finitely many: t_1 < ... < t_m
(m = 0 allowed).

*Step 2, small intervals.* Pick delta > 0 so small that the intervals
J_k = [t_k - delta, t_k + delta] are disjoint, lie in (0,T), and
|d_t g(t, y0)| >= 2 eps on J_k for some eps > 0 (continuity, and
d_t g(t_k, y0) != 0). Then g(., y0) is strictly monotone on J_k, with
g(t_k - delta, y0) and g(t_k + delta, y0) non-zero and of opposite
sign, each of size at least 2 eta1 for some eta1 > 0.

*Step 3, the rest.* C = [0,T] minus the union of the interiors of the
J_k is compact, and g(., y0) has no zero on it. So |g| >= 2 eta2 > 0 on
C at y0.

*Step 4, the neighbourhood.* g and d_t g are continuous on a
neighbourhood of [0,T] x {y0} inside D (J1). A continuous function on a
compact set times a point is uniformly continuous in y: there is an
open N, with y in N giving |g(t,y) - g(t,y0)| <= eta for all t in
[0,T], and |d_t g(t,y) - d_t g(t,y0)| <= eps on every J_k, where
eta = min(eta1, eta2). Then for y in N:

- On C, |g(t,y)| >= eta > 0: no zero there.
- At the ends of J_k, g(t_k -+ delta, y) keeps its sign (this is the
  inequality in the program: `a_simple_crossing_keeps_a_negative_left_end`
  and `a_simple_crossing_keeps_a_positive_right_end`). By the
  intermediate value theorem (J3) g(., y) has a zero in J_k.
- On J_k, |d_t g(t,y)| >= eps and has the sign of d_t g(t_k,y0), so
  g(., y) is strictly monotone there and the zero is unique. Call it
  tau_k(y).

This gives items 1 to 4, except analyticity. At (tau_k(y0), y0) = (t_k,
y0) we have g = 0 and d_t g != 0, so the analytic implicit function
theorem (J3) gives an analytic function near y0 whose graph is the zero
set in a small box. By uniqueness in J_k it equals tau_k. Shrink N so
that this holds for every k. QED.

The same N serves the tail alternative (m = 0): g has no zero on
[0,T], is continuous, and [0,T] is connected, so g(., y) has one fixed
sign for all y in N.

## The cover

**Theorem.** K is covered by finitely many open boxes N_1, ..., N_p
(open subsets of Omega), and there are S_1, ..., S_p in [S1, 2 S1] such
that on each N_b the conclusions of Lemma 2 hold with S = S_b, with
counts m_b and bounds eps_b. Then eps = min_b eps_b > 0 is a lower
bound for |I'| at every S_b-crossing in the window of every y in K
(relative to its own box's S_b).

Proof. For each y in K choose S(y) in [S1, 2 S1] minus B(y) (Lemma 1)
and the N(y, S(y)) of Lemma 2. They are open and cover K. K is compact,
so finitely many cover it (J3). Take the minimum of finitely many
positive numbers. QED.

Consequence. For every y in N_b, the exit map is the analytic function
tau_k with k fixed by the sign pattern. This is a certificate for the
window and for the set of launches in N_b, and it is a finite list of
(box, S) pairs, as the task says.

## What is not shown, and the failure modes

1. **Window end (the stated failure mode).** If S = f(T, y0), then
   even a transversal crossing at t = T is not stable: the count
   changes. Example (checked in the program,
   `a_crossing_at_the_window_end_leaves_the_window_when_pushed`): the
   model g(t, y) = t + y - T. At y0 = 0 it has one crossing at t = T
   with slope 1. For y < 0 and t <= T, g < 0, and no crossing is left in
   the window. So "same count and sign pattern" is false without
   excluding f(T, y0) (and f(0, y0)) from S. A grazing zero at the end,
   d_t f(T, y0) = 0, is a critical value, so it is excluded too.
   The statement's remedy "choose T per box" is not needed: it is
   enough to choose S per box outside the finite set B(y0). If S is
   forced (for example a prescribed rational), a per-box T_b helps only
   at the window end: pick T_b < min T* with f(T_b, y0) != S. It does
   NOT remove an interior grazing (S a critical value of f(., y0) at some
   t < T_b), nor S = f(0, y0), nor f(., y0) constant equal to S. For
   those, S itself must change, or the window must be cut below the
   grazing time. So the claim "T per box does the same job" holds only
   for the window-end failure. Either way, each box needs
   T_b < min over closure(N_b) of T*, which holds for the common T.
2. **Tail.** If m_b = 0 and g < 0 (I < S) on the window, the orbit has
   not left by time T. Nothing is known after T. The residual window
   starts from the compact set Phi(T, closure N_b). A certificate for
   all time is an infinite chain of such windows. This leaf proves only
   the one-window step. It does not show the chain stops, nor that it
   reaches an exit. If instead g > 0 throughout, the orbit is outside
   the section on the window. Both signs are kept apart in the list.
3. **Launch on the section.** If a launch state y has I(y) = S_b, the
   t = 0 crossing is excluded by B(y). So S_b is not chosen equal to
   I(y_b) for the centre of its box. The box then has all its states
   with I away from S_b, or all on one side (by Lemma 2 item 4, the sign
   of g(0, y) is constant). A launch on the section needs its own
   box with a different S_b. No hypothesis is added.
4. **No quantity.** The size of N_b, the numbers eps_b and p come from
   an existence argument. They are not computable from it. The
   uniform bound is only "positive". The quantitative step (explicit eps
   and box size from a Lipschitz constant of I' along the flow) is the
   next leaf. This leaf turns the unshown "uniform transversality bound"
   into a finite number of pairs, not into numbers.
5. **Constant I.** If I is constant along the orbit of y0 (for example
   a circular Lagrange orbit with the polar moment), B(y0) is that one
   value, the orbit has no crossing for other S, and Lemma 2 still holds.
6. **Collision.** Orbits of K with T*(y) < infinity are fine as long as
   T < min_K T*. The collision alternative of the older leaf (Case 3 of
   Part B) is beyond the window and is not seen here.

## Why D2 of the older leaf is not contradicted

D2 says no single S is good for a neighbourhood. That stays true, and the
proof here avoids it: the box shrinks as S is fixed. The neighbourhood
N(y, S) may be small, and it shrinks when y0 approaches a fold of f
(where S would be a critical value of a nearby orbit). Compactness only
needs finitely many such boxes, and each has its own S.

## Hand joins and sorries

Hand joins (no program checks them): J1 to J4 above; that "exit map"
means the k-th crossing, k fixed by the sign pattern; that each box and
S_b is the one handed to the downstream launch rule.

Sorries in the program: `analytic_flow_and_finiteness_of_zeros` (J1,
J2) and `implicit_function_and_compactness_for_the_cover` (J3). Both are
textbook and unread.

## Verdict

**Proved**, on J1 to J4, for the corrected statement:

- Statement (fixed window T < min_K T*): for each y0 and each S outside
  the finite set B(y0), which includes the critical values and the two
  window-end values, transversality of all S-crossings persists on a
  neighbourhood with the same count, sign pattern, a uniform |I'| bound,
  and analytic crossing times. K has a finite cover by such boxes.
- Corrected: "countable bad set" becomes "finite bad set on a window,
  with the two endpoint values added". The per-box T is optional.
- Open: the chain over windows (tail), and every number.
