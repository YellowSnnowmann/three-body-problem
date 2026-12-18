# m0-recurrence-excludes-nothing: recurrence and virial do not discharge M0

Serves node M0 of `LEAF_B.md`. Kind: impossibility (a statement about two tools, not about the orbit).

## Joins made by reading, and sources

- **Hand joins (no program checks them).**
  1. Section 2: countable sets are null; a "for almost every" theorem says nothing at one point.
     The null-set fact is the named sorry `countable_change_keeps_null` of
     [r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) (Lebesgue measure class),
     called since 2026-12-18. Read: the Liouville measure used here is in that class.
  2. Section 3: the Lagrange-Jacobi identity proof (two lines). The program checks it on 200 exact states.
  3. Section 4: the Euler start is confined for all time. The program checks the acceleration at
     t = 0. The step to all times (rotation equivariance of the force, then ODE uniqueness) is by hand.
  4. Section 5: the corrected statement about "nearby" starts.
  5. Section 5: the exclusion of I, I', U as carried barriers is a hand argument, not proved.
  6. The Lagrange-Jacobi check uses collinear positions only (rational gaps), a thin sample.
- **Sources.**
  - Poincare recurrence theorem: textbook. **Not read** in repo form. Used only as stated in section 2.
    Nothing rests on its proof.
  - Lagrange-Jacobi identity: textbook, **not read**. Section 3 re-derives it.
  - `three_bodies/the_end_state.totum.py`, "made of whole motions": **read**. It says J must be
    made of whole motions, and that no check of boxes carried into boxes shows B.
  - Existence of orbits with E < 0 that eject a body (Chazy, Alekseev): **quoted from memory only,
    not read**. Nothing rests on it.
- A float run is evidence, not proof. This file has none. All numbers are exact fractions.

Status: **proved-conditional** for the two negative claims (a) and (b) as corrected below.
The condition: the hand joins above. The request for a pair of "nearby confined rational
starts" is met in the weak sense (section 4). The strong sense (one confined, one not) is
**open**, and is a named sorry. See section 5.

Chem file: `m0-recurrence-excludes-nothing.totum.py`. 8 theorems, 5 shown, 3 named sorries.

## 1. The statement, and what is ill-posed in it

The task says Poincare recurrence is used on a "compact energy-level set X0". That is not right
for the three-body problem.

- The level set {E = e} with E < 0 is **not compact**. Collisions are on its closure, and the
  flow is not complete there. A body can also go far away while the pair stays bound.
- Recurrence needs a **finite invariant measure** and a flow that is defined for all time on the set.
  Neither is shown in the repo. So we state recurrence in the best case: **suppose** a set X
  of finite Liouville measure, invariant, with a complete flow. Then every claim below holds
  a fortiori for the real, worse situation.

M0 is: for an exact start, no later passage beyond S1, with a proof for all later times.
The claim to show is that two textbook tools cannot be that proof.

## 2. (a) Recurrence gives no certificate

Theorem (Poincare, as used). Let phi_t preserve a measure mu on X, mu(X) finite. For every
measurable A, almost every point of A returns to A, infinitely often.

Why it gives nothing for M0, four reasons, each enough alone.

1. **Null set.** Rational starts form a countable set. A countable set has measure zero for
   the Liouville measure of the theorem (Lebesgue measure in canonical coordinates, or a density
   in the charts of a regular level). The exceptional null set of the theorem may contain all
   of it. So "almost every" cannot be applied to a chosen exact start. This is the "every
   rational start is a null set" point. Join 1: the null-set fact is Lemma 1 of
   r7-soft-exclusion-impossible, its named sorry `countable_change_keeps_null`.
2. **What it says.** Recurrence says the orbit comes back near the start. It says nothing
   about the time in between. A return to a small box round x0 is consistent with an
   excursion beyond S1 and back. M0 asks for no passage beyond S1 at **all** later times.
3. **No bound on the time.** Recurrence gives no time. A finite float run to time T cannot
   decide that no passage happens after T. This is why finite integration plus a bound cannot
   work: the missing piece is a statement for all t >= 0, which a finite run never gives.
4. **Wrong object.** `the_end_state.totum.py` says J must be made of whole motions. Recurrence
   is a statement about measure of sets of starts. It gives no set J with the exact start inside
   and a margin e at each turn.

Corrected statement (a). Recurrence on a finite-measure invariant set X implies, for every
property P that fails on a null set only: P holds for almost every start. It implies nothing
about one given rational start, and nothing about the whole-time shape of an orbit.

Not claimed: that some rational start is **not** recurrent. That is open (sorry
`every_rational_start_is_in_a_null_set` states only the null-set fact).

## 3. (b) The virial identity gives no upper bound on I

Take G = 1. Let I = sum m_i |x_i|^2, T = sum m_i |v_i|^2 / 2, U = sum_{i<j} m_i m_j / r_ij > 0,
E = T - U.

Then I' = 2 sum m x.v, and I'' = 2 sum m |v|^2 + 2 sum m x.a = 4T + 2 sum x.F.
The force is the gradient of U, and U is homogeneous of degree -1, so sum x.F = -U.
Hence **I'' = 4T - 2U = 4E + 2U**. (Hand join 2. Checked exactly on 200 states in
`lagrange_jacobi_identity_holds_exactly`.)

What follows, and what does not.

1. **Lower bound only.** U > 0 gives I'' > 4E. For E < 0 this is a negative number, so I is
   not even convex. Integrating: I(t) >= I(0) + I'(0) t + 2 E t^2. The right side goes to
   minus infinity for E < 0. It is empty.
2. **No upper bound.** To bound I above one needs an upper bound on U along the orbit.
   U >= 1/g when a pair is at gap g. So U is large exactly when a pair is tight, and
   U is not bounded without a no-hit and margin bound. That bound is what M0 and node C
   ask to prove. The argument is circular.
3. **I'' > 0 persists when a pair is tight.** If g < 1/(-2E) then I'' >= 4E + 2/g > 0.
   `a_tight_pair_makes_i_second_derivative_positive_and_large` checks three exact gaps. A tight
   pair makes I convex, which pushes I up, which is the wrong direction for a barrier I <= S1.
4. **Only a time average.** If the orbit is already known to be confined with I' bounded, then
   the average of I'' over long times tends to 0, so the mean of U is -2E. That assumes
   confinement. It is the conclusion, not a tool.

Corrected statement (b). The Lagrange-Jacobi identity holds for every orbit, confined or not.
So it separates no confined orbit from any other orbit. A barrier argument I <= S1 for all
future times needs an upper bound on U, which is a margin statement of node C.

## 4. The explicit confined rational starts

Three equal masses 1, plane, G = 1. Put the bodies at (-a, 0), (0, 0), (a, 0), each with
velocity omega times the vector rotated by a quarter turn: v = omega (-y, x).
The outer body feels 1/a^2 + 1/(2a)^2 = 5/(4 a^2). Circular motion needs omega^2 a = that, so
omega^2 = 5 / (4 a^3).

- Take a = 5 t^2 with t rational. Then omega = 1/(10 t^3), rational.
  For t = 1: a = 5, omega = 1/10, positions (-5,0), (0,0), (5,0), velocities (0,-1/2), 0, (0,1/2).
- Centre of mass and momentum are 0. E = -1/(4 t^2) (checked), so E < 0.
- The motion is a rigid rotation (Euler collinear solution). I is constant. No pair ever gets close
  and nothing goes beyond radius a. So **every such start is confined for all time**.
  (Acceleration at t = 0 equals -omega^2 x, checked exactly; the rest is hand join 3.)
- Rotate the whole picture by a rational rotation (c, s) = ((n^2-k^2)/(n^2+k^2), 2nk/(n^2+k^2)).
  Still rational, still confined. As n/k grows the rotation tends to the identity, so these
  starts come arbitrarily near each other, by a tiny distance (checked in
  `rotations_of_the_confined_start_come_arbitrarily_near`).

So there is a two-parameter family (scale t, rotation) of rational confined starts,
dense in a continuum of confined starts. This **shows the weak claim**: a list of rational
starts can be confined and near each other. It does **not** show that confinement is stable.

These starts have a symmetry (collinear, equal masses). `the_end_state.totum.py` asks for an
exact start with no symmetry. So they do not serve as an instance of M0 for the open leaf.
They are an example of the thing M0 asks for, for the wrong kind of start.

## 5. What cannot be shown here, and the corrected version

The task asks for a pair of nearby rational starts, one confined and the other not. A proof
needs an instability result for the Euler orbit (known in the literature that it is unstable,
**not read**), and then a **rational** start in the unstable direction that provably leaves.
Neither is shown here. Named sorry: `a_rational_start_that_is_not_confined_exists_next_to_a_confined_one`.

Corrected, weaker, statement that this file proves (modulo the joins):

> There are rational starts with E < 0 that are confined for all time (section 4), so M0 is not
> empty. Neither recurrence nor the virial identity can distinguish them from any other start.
> Both tools take the same value on a confined and an unconfined orbit: recurrence is silent on
> a null set that may contain every rational start, and the identity I'' = 4E + 2U holds for all
> orbits.

Which semi-algebraic invariants are excluded. A condition of the form "R <= S1 at all later
times" is a statement about the whole orbit. A barrier from a **polynomial inequality in the
state**, such as p(x, v) <= 0 for a fixed polynomial, is carried by the flow only if p is
a kept quantity or a trapping function with p' <= 0 on its level set. The virial gives
I' and I'', neither of which has a fixed sign on the set {E = e}. So I, I' and U give no
carried semi-algebraic set **by this argument only**. That is a hand argument, not a proof: no
non-confined orbit with the same (E, I, I', U) at a point is exhibited, so a sharper set built
from them is not refuted. It is a heuristic backed by the repo's 'edge is whole motions' result
(`the_end_state.totum.py`, read), which says a never-left bounded set must have an edge of whole
motions; no such edge is shown for I, I', U. Hand join 5. Energy, momentum and spin are the known kept numbers, and
`what_j_has_to_be` says they hold no start of the needed kind. What remains is a new kept number
(KAM action) or a surface of whole motions. That is `m0-tail-spin-floor` or a restriction to a family.

## 6. What is left, as smaller statements

1. (open) A rational start near an Euler start that provably leaves R <= S1. Needs an
   instability proof, with an exact start.
2. (open) A rational start for which recurrence fails, or proof that every rational start
   recurs. Both are beyond a finite-measure argument.
3. (hand, easy) The countable-null step of section 2, and the LJ proof of section 3, can be
   moved into totum once totum has a measure term. Not needed for the conclusion.
4. Effort for M0 goes to `m0-tail-spin-floor`, or to a family where confinement is exact
   (such as the Euler starts above), not to recurrence or virial.
