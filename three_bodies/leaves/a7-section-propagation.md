# a7: from the start to the section point

Node A, kind new-math. **Status: reduced, with a conditional part.**
Reading (a) of the task is false in general. A weaker exact version of
(a) is proved (section 3). Reading (b) is proved conditional on one named
standard fact (section 4). The boundary case is left as a named open join.

## Joins made by reading, and sources

- J1. Whole argument is a hand proof. The `.totum.py` checks toy rational
  tests. Since 2026-12-17 it holds two named sorries of its own (the bracket of
  section 4 and H-bd); the convergence J2 and the interval-Newton step are wired to
  `b4-f-foundations-validated-tracking` (VT), section 9 below.
- J2. Validated Taylor-model integration (Lohner; Makino and Berz; Tucker).
  From memory, **not read**. Used only as the statement in section 4.
  `validated_enclosure_converges`, since 2026-12-17 the (E) half of VT (section 9).
- J3. a6 (quantifier elimination for a given semialgebraic Omega) and a1 to
  a4 (sign of algebraic numbers) are used as stated there. Read as files,
  not re-proved.
- J4. That the real B certificates are sets Omega of the shape in section 1
  is **not shown**. It is a hypothesis.
- J5. Sundman-type facts are not used. Kepler's equation and arctan are not
  used either (section 5 says why).
- Read: `LEAF_B.md` (rows A, S1, S2, M1, T2); `a5` and `a6` markdown.
  Only grepped: `notes/108-b-tail-work.md` (the line about divergent
  absolute sums). **Not read** for this leaf: `b_anypair.totum.py`,
  `b_anypair_exact.py`, note 180. Nothing rests on them.

## 1. Statement made precise

State x in R^N (all three bodies, centre-of-mass frame, G and masses
rational). Flow phi_t of the full three-body ODE, defined while all gaps
are positive. A section is Sigma = { g = 0, dg/dt > 0 } with g a
polynomial over Q (the first outward crossing of a sphere in the far
Jacobi variable, squared to remove the root). Ω is a subset of Sigma.

For a rational start x0 with g(x0) < 0 define

    tau(x0) = inf { t > 0 : g(phi_t(x0)) = 0 }     (maybe infinite)
    Phi(x0) = phi_{tau(x0)}(x0)                    (if tau is finite).

Two failures are already visible. tau can be infinite (compact tail: that
is S2 and M0, not A). And the crossing can be tangential, g-dot = 0.

## 2. (a) is false as stated

**Claim.** There is no general way to write "Phi(x0) in Ω" as "x0 in a
semialgebraic set S" for the exact three-body flow.

Reason, hand. The set S = Phi^{-1}(Ω) is a pullback by the time-tau map
of a non-integrable system. Its boundary contains the points where the
phase of the compact binary at the crossing hits a boundary of Ω. This
boundary is a level set of an analytic function (a Poincare return
coordinate) that is not algebraic. I do **not** prove non-semialgebraicity
of this one set. I prove only the sufficient reason below.

**What is proved (Theorem 1).** Let I_1, ..., I_k be exact integrals of the
flow that are polynomial in the state (for three bodies: E, the vector L,
and the centre-of-mass data). Let Ω be given. Define the saturation

    Ω* = { c in R^k : for every y in Sigma with I(y) = c, y in Ω }.

Ω* is semialgebraic by a6 (it is a "for all y" formula over Q). Then for
every rational x0 for which tau(x0) is finite:

    I(x0) in Ω*   implies   Phi(x0) in Ω.

Proof. I is constant along the flow, so I(Phi(x0)) = I(x0) = c. By the
definition of Ω*, all section points with integral value c lie in Ω.
QED. The test "I(x0) in Ω*" is exact: I(x0) is rational, and Ω* is given
by a6 quantifier elimination. This is the (a)-statement, in its only exact
form: the superset Ω' is the pullback of Ω*.

**Limit.** Ω* contains only certificates that depend on the section point
through E and L. The certificates in LEAF_B (the floor d on all gaps, the
margin u = inner pair energy minus E) use the inner pair energy, which is
**not** an exact integral. So Ω* is expected to be empty or far smaller
than Ω for them. I do not prove emptiness. It depends on J4.

## 3. The common-margin property of M1 and the saturation

Say Ω has a common margin if Ω = union over eps > 0 of Ω_eps with Ω_eps
closed and Ω_eps inside the interior of Ω_{eps/2}. For a saturation Ω*_eps
built from the Ω_eps, the same nesting holds, by monotonicity of "for all
y". So a common margin passes from Ω to Ω*. This is a one-line check and
carries no content beyond Theorem 1.

## 4. (b) An enclosure procedure, and what it decides

**Hypotheses (H).**
- (H1) tau(x0) is finite and the first crossing is transversal:
  dg/dt > 0 at time tau.
- (H2) The orbit on [0, tau] keeps all gaps at least d' > 0 for some
  d' > 0 (true on any compact time interval where the orbit avoids
  collision; the procedure must discover d' itself).
- (H3) Ω is semialgebraic over Q (as a6 requires).

**Procedure P(x0).** For N = 1, 2, 3, ... do the following in exact
rational interval arithmetic.
1. Run a validated Taylor integration of the three-body ODE from the point
   box {x0}, with N steps of order N, to a certified time interval
   [t-, t+] that contains a sign change of g with g-dot > 0 certified
   (interval Newton on g), and g < 0 certified on [0, t-] by the enclosure
   (near t = 0 use g(x0) < 0 and the enclosure of g-dot).
2. If this succeeds, the output is a rational box B in Sigma containing
   Phi(x0). Ask a6: does B lie in the interior of Ω (for all y in B, all
   strict atoms of Ω hold with their strict form)? Does B lie in the
   interior of the complement of Ω? If either, stop and answer. Else
   continue with the next N.

**Theorem 2 (conditional on J2).** Under (H1) to (H3), P(x0) halts if
Phi(x0) is in the interior of Ω or in the interior of its complement.
When it halts the answer is correct.

Proof. Correctness: the box B contains Phi(x0) because every step of the
validated integration contains the true flow (that is what validated means;
J2). The test on B is exact by a6. Halting: let delta be the distance from
Phi(x0) to the boundary of Ω, and delta > 0 by the hypothesis. By (H1) the
crossing time and the crossing point depend continuously on the start box
(implicit function theorem). By J2 (the sorry) the width of the enclosure
tends to 0 as N grows on the fixed finite horizon tau. So for large N the
width of B is below delta, and B is in the open set. QED.

**Left undecided.** Exactly the starts whose image Phi(x0) is on the
boundary of Ω, plus the starts that violate (H1) or (H2) in the limit
(tau infinite, or tangential). For those, P never halts. Three parts:

- (U1) Boundary defined by an exact integral, for example the face
  {E = E0} or {L^2 = c} of Ω. These are **decided exactly at the start**
  by Theorem 1, since I(Phi(x0)) = I(x0) is rational. So split the boundary
  of Ω into the integral part and the rest, and handle the integral part
  first. The chem file checks the rational tests for planar Kepler as a toy.
- (U2) Boundary not defined by integrals. Phi(x0) there is a transcendental
  point with an equality that no algebraic method of a1 to a4 decides.
  **Hand join H-bd (open, sorry `boundary_equality_for_transcendental_images`).**
  It is not known whether a rational x0 can have such an image. The set of
  such x0 is a countable union of null sets only if analyticity and
  non-triviality are shown. I do not show them.
- (U3) tau infinite or tangential: this is S2 and M0 (compact tail), and
  the tangential case is a degenerate section. Not A. Handled by a
  separate dovetailed search.

## 5. Is the Kepler equation needed?

No. Procedure P integrates the full three-body ODE. It does not use the
Kepler solution, so it does not need the Kepler equation or arctan, and
the far body's perturbation of the compact motion is inside the ODE. The
Kepler flow may be used only as a regularising change of variable for a
close pair; (H2) says that no regularisation is needed on the finite
interval, but it is a hypothesis that a pair stays away from collision.
Finite enclosure of turns in `b_anypair_exact.py` is the same idea:
evidence up to the certified endpoint, and proof only up to it.

## 6. What T2 needs, precisely

T2 asks for a finite certificate checkable in finitely many operations.
Under (H) the certificate for "x0 passes the section test" is the tuple:

1. the step count N, the order, and all step sizes (rationals);
2. the rational boxes after each step (so the checker replays interval
   arithmetic and confirms containment, with the same rounding);
3. the interval Newton bracket [t-, t+] and the sign facts g < 0 before,
   g-dot > 0 on the bracket;
4. the final box B and a6's finite proof that B is in the interior of
   Ω (or of the complement).

**Margin needed.** For the *interior* of Ω: all strict atoms strict on
the closed box B. Equivalently dist(B, boundary of Ω) > 0. No uniform
lower bound is needed over the starts: each start has its own delta(x0)
and its own N. Dovetailing by code length and running time (T2) then
covers every start with delta(x0) > 0. A uniform margin is required only
when the certificate is propagated through infinitely many returns
(M1). That is not claimed here. Theorem 2 gives a **single** application
of Phi.

## 7. Reduced statements (open)

- a7.1. Exhibit one real B certificate Ω from LEAF_B and decide whether
  its integral saturation Ω* is nonempty (J4). If empty, (a) is useless
  for it and (b) is the only route.
- a7.2. H-bd: for a rational start, can Phi(x0) lie on a boundary of Ω not
  given by integrals? Decide, or give an exact test.
- a7.3. Show (H1) and (H2) are implied by the S1 and S2 hypotheses, or
  separate them as two dovetailed branches.
- a7.4. J2 as a proved statement for the three-body vector field with the
  rational rounding rules used by T2's checker.

## 8. Summary of what is shown

- (a) in its literal form is false or unprovable; the exact version is
  Theorem 1 (integral saturation), proved by hand.
- (b) is Theorem 2, proved conditional on J2.
- Boundary starts: integral boundaries decided exactly; others open (H-bd).
- Equality for transcendental values is **not** decided by a1 to a4.

## 9. Wiring to validated-tracking (2026-12-17)

- `validated_enclosure_converges` (J2) calls VT's (E): its J1 (Picard-Lindelof), J2
  (interval inclusion) and J3 (Taylor remainder), named sorries there and already open in
  the tree, and its checked core (Gronwall core, closed form of the width recursion, the
  plain factor, the guard, the guarded induction of the width bound). Join J5 of the
  program: VT's md sections 1 and 2 state this claim, with VT's own H1 and H2.
- `transversal_first_crossing_enclosure` is split in three. (1) The bracket of procedure P,
  step 1: for fine enough enclosures there are rational t- < t* < t+ with g < 0 certified
  on [0, t-], g > 0 certified at t+, and the enclosure of g-dot on [t-, t+] at least some
  lo > 0. It needs the continuity of g-dot at t* and the convergence of the enclosures, and
  stays a narrower named sorry, `a_certified_bracket_of_the_first_crossing_exists`.
  (2) Interval Newton on the bracket is VT section 3: a root by VT's J5, only one by the
  checked uniqueness of `p1-certified-prefix` (with VT's J4 and J2), in every Newton box
  (checked containment) and halving to width 0 (checked). This is the window hypothesis
  that VT section 3 says a bare sign change lacks: the bracket gives it. (3) The section
  box: a coordinate with rate at most M in size moves at most M d over the Newton box
  (checked, `lasts`), so the box has width w + 2 M d, at most eps once w <= eps/2 and
  2 M d <= eps/2 (checked). Joins J6 and J7 of the program.
- Together the three cover the old sorry: every transversal first crossing gets a bracket
  (1), the root in it is t* and is isolated (2), and the section box is as narrow as asked
  (3). `s2-validated-segment-floor` calls both theorems for its Parts D and E.
- totum 0.6.0: `not finished (11 theorems; resting 4 on sorry, 4 on assumptions)`, about
  5 s (it loads VT); `--sorries` lists the bracket, H-bd, and VT's J1 to J5.
