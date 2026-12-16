# G5-P2. No open certificate proves equality at the threshold

Serves node P2 of `LEAF_B.md`, gap 5 of the round 1 index. Kind: impossibility.
Status: **proved-conditional.** The topological core is shown by hand in full. It
rests on H16 (d), (e) and on Theorem A of
[p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md), which rest on
note 16 (hand proof, needs review). One clause of the statement as given is ill-posed
for the global reading and is corrected in section 0.
Exact toy checks: [the program](r2-g5-p2-no-open-certificate-for-equality.totum.py)
(7 theorems, 4 checked, 3 named sorries).

## Joins by reading, and sources

- **Sources.** No outside source. Not read: any ODE text. Continuous dependence of
  the finite-time flow is the textbook theorem, used by name, not read in repo form.
  Read: `p2-equality-is-stable-manifold.md` sections 0 to 4 (H16 and Theorem A).
- **J1.** H16 (d), (e): v* exists, is continuous, and lies in
  `[1/sqrt(S), 3/sqrt(S))`. Hand proof of note 16, needs review. Not checked.
- **J2.** Theorem A: Delta < 0 turns and falls back to R = S in finite time, Delta > 0
  is a fast escape with R' tending to a positive limit, and the only orbit with
  R >= S for all time and R' to 0 is v = v*. Conditional on H16. Not rerun.
- **J3.** Continuous dependence of the flow, section 3. Textbook. Named sorry.
- **J4.** That a given validated computation is an instance of a predicate of the
  form in section 3 (a theorem "inequalities on the flow imply the property" plus an
  enclosure that contains the true flow). Hand join, depends on the tool.
- The toy checks in the program use a made-up graph. They illustrate, they prove
  nothing about the real v*.

## 0. The statement, made precise, and one correction

**Setting.** The section has coordinates x = (d, v): data d in a set D (a subset of
R^(n-1), the compact family of H16), speed v in [0, vmax], vmax = 3/sqrt(S). Open
means open in the section. Sigma = { (d, v*(d)) }, the graph of v* (H16 (e)).

**Property P.** P(x) holds when the orbit from x has R >= S for all t >= 0, R to
infinity and R' to 0. This is membership in W^s_loc(N). By Theorem A (J2),
P(x) holds exactly when x is in Sigma.

**Correction (ill-posed clause).** The statement says the property is "R tends to
infinity and R' tends to 0" with no condition R >= S. Read globally, a point with
Delta < 0 returns to R = S but could leave again and later have R to infinity and R'
to 0 (a later preimage of Delta = 0). Whether such points exist is the global
question GL of the round 1 index, not settled. So the sentence "U contains points
with Delta < 0 (which return), so the property fails there" is true for the local
property P above and **not shown** for the global reading. The theorem below is
stated for P. For the global reading see section 5.

**Robust.** A predicate C on the section is robust when: C(x0) implies there is an
open U with x0 in U and C(x) for all x in U.

**Sound for P.** C is sound for P when C(x) implies P(x) for every x in the section.

## 1. Theorem

**Theorem.** Assume J1 and J2. Let n >= 1 (the statement says n >= 2; that is not
needed). Let C be robust.

- (a) If C holds at some point x0, then C holds at some point x1 not in Sigma. If
  x0 is in Sigma, x1 can be taken with Delta(x1) < 0, and another with Delta > 0.
- (b) So C is not sound for P unless C is empty. Equivalently: no robust sound
  certificate holds at any point. In particular none proves P, or Delta = 0, at a
  point of Sigma.
- (c) Also: every open set U that meets Sigma contains points of both signs of Delta.

This is a statement about the set where C holds, not about any one run. A robust
C can prove Delta < 0 (return) or Delta > 0 (escape with speed to spare) at points
off Sigma. It cannot touch Sigma.

## 2. Proof

**Step 1. Sigma has empty interior; more exactly, (c).** Let U be open and
(d0, v0) in U with v0 = v*(d0). Section U is open, so there is w > 0 with
(d0, v) in U for all |v - v0| < w and v in the speed range. By J1,
`v0 >= 1/sqrt(S) > 0` and `v0 < 3/sqrt(S) = vmax`. So both
`v0 - w'` and `v0 + w'` are in [0, vmax] for small w' > 0, w' < w, and are in U.
Their Delta values are `-w'` and `+w'` (Delta = v - v*(d0) at fixed d0). So they
are not on Sigma, with Delta < 0 and Delta > 0. This is (c).
(Needs J1 only for the two inequalities on v0, which keep the points in the section.
If v0 sat on the end of the speed range one of the two signs could be missing.)

**Step 2. (a).** C(x0) gives U open, x0 in U, C on U. If x0 is off Sigma, take x1 = x0.
If x0 is in Sigma, Step 1 gives points of U off Sigma of both signs, and C holds on U.

**Step 3. (b).** Suppose C is sound for P and C(x0) for some x0. By Step 2, C(x1)
with x1 off Sigma. Soundness gives P(x1). By J2, P(x1) means x1 in Sigma. Contradiction.
So C is empty. QED

The proof of (b) uses from J2 only that P holds exactly on Sigma, and from J1 only that
v* is a function of d with values strictly inside the speed range. Continuity of v* is
not used here; it matters for the graph being closed (H16 (e)), not for this theorem.

## 3. Which certificates are robust

**Claim.** Let T > 0 and let g_1, ..., g_m be continuous functions of the finite-time
state. Let C(x) hold when the flow from x exists on [0, T] without collision and
g_i(Phi_T(x)) > 0 for each i. Then C is robust.

*Proof.* The set where the flow exists on [0, T] is open and Phi_T is continuous
on it (continuous dependence, textbook, J3). The set of x with all g_i(Phi_T(x)) > 0
is the preimage of an open set under a continuous map, so open. QED

Cases that fall under this:

- **Interval or bracket computations.** A validated enclosure E(B) of Phi_T(B) over a
  box B, with a test "all of E(B) is inside the set where g_i > 0" proves
  g_i(Phi_T(x)) > 0 for every x in B. Taking B to be an open box, or the interior
  of a closed one, gives an open set where C holds. A degenerate box (one point,
  as with an exact rational start) gives C(x0) with strict inequalities on the true
  flow, which by the claim still holds on a neighbourhood. Narrow brackets are not
  special: width does not change the topology (Step 1 gives both signs at every
  width; the program checks widths down to 2^-40 on the toy).
- **A different T chosen by the certificate, and unions over finitely or countably
  many T.** A union of open sets is open. Still robust.
- **Quantifier "for all t in [0, T]".** The condition `g(Phi_t(x)) > 0` for all t in the
  compact [0, T] is open too (minimum over a compact set of a continuous function of
  (t, x) is continuous in x). Still robust.

**Not robust (these escape the theorem).**

- Equalities: `g(Phi_T(x)) = 0`, e.g. `R'(T) = 0` or an exact algebraic identity.
- Non-strict inequalities `g >= 0`, because they do not stay true under small change.
  A bound `g >= 0` that is true only at a boundary point is of this kind.
- Statements about infinite time, such as "R to infinity". They are not a condition on
  Phi_T for any finite T and need not be open. (Convergence to W^s_loc is itself the
  non-open property Sigma.)
- Predicates that hold on a single point for a reason no open condition captures,
  such as "x0 is the rational point q". That is a closed condition. It is not
  evidence about the flow, so it proves P only if P is proved at q by another route.

## 4. What this fixes for any valid P2 certificate

A certificate that proves Delta = 0 (or P) at a point must be built from:

1. a **closed condition** that is an exact identity or symmetry forcing the start
   onto Sigma (for example an exact conservation or reversal symmetry of the flow that
   maps Sigma to itself and fixes the start), or
2. an **infinite-time argument**: a stable manifold, invariant cone or Lyapunov
   argument that holds for all t >= 0, and whose conclusion is itself a closed
   condition on x0.

and **cannot** be: any number of finite-time interval or bracket checks, however
narrow. Brackets can still do two honest jobs: prove Delta < 0 or Delta > 0 on open
sets (so exclude regions near Sigma), and locate v* to a width (an enclosure of v*
given by two open certificates Delta < 0 at a and Delta > 0 at b). Neither is an
equality proof.

Float runs fall in the same class, with extra error: a float run is evidence.

Link to the arithmetic gap (T3): a rational start can lie on Sigma. This theorem
says a finite-time computation cannot show it, not that none does.

## 5. The global reading (GL), not shown

Let P_glob(x) hold when R to infinity and R' to 0 along the orbit from x (no R >= S
condition). Sigma is contained in {P_glob}. The converse and the interior of
{P_glob} are not shown here. If {P_glob} has empty interior in the section, the
theorem holds verbatim for P_glob. A way to see it: P_glob at a point with Delta < 0
needs a later crossing with Delta' = 0 at a later section, a codimension one
condition again. That is the claim GL ("is any later preimage of Delta = 0
non-empty") and is not proved here. So for P_glob the status is **reduced**:

> **Open sublemma (GL-int).** The set {x : P_glob(x)} has empty interior in the
> section.

Note: the proved local version already covers the use that P2 has, since P2
asks about the first departure from the section (see p2-equality-is-stable-manifold,
section 4).

## 6. Check against the earlier round 1 claim

The index says "No exact test is possible by bracketing". That was a remark. The
precise form is this: any sound certificate that is a predicate of the form of
section 3 is empty at every point. The weakest hypothesis used is robustness; no use
is made of how narrow the bracket is.

## 7. What the program checks

Toy section d in [-1, 1], v in [0, 4], graph v* = 1 + d^2 (made up).

1. Boxes of half-width 10^-k, k = 0..6, around five graph points contain points of both
   signs of Delta, inside the section.
2. Brackets of width 2^-k around v* at d = 1/3, k up to 40, always straddle and
   contain non-graph rational points.
3. A toy robust predicate |Delta| < 1/1000 holds at graph points and at off-graph points.
4. The closed condition Delta = 0 is false at every offset tried.

Sorries (the program lists them with `--sorries`): continuous dependence (J3),
empty interior of the real graph (needs J1), and the sign dichotomy (J2).

## 8. Verdict

**proved-conditional** for the local property P. Conditional on H16 (d), (e) through
J1 and J2, and on textbook continuous dependence for section 3. The conclusion
"no robust certificate can hold at a point of Sigma" is shown by hand. The claim
about the global property P_glob is reduced to GL-int and is not proved.
