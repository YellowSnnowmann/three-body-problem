# G5-P2. An intermediate value criterion for later preimages

Serves g5-p2 (the sorry GL of [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md)).
Kind: textbook. Status: **reduced, with a corrected statement proved
(conditional on H16).** The statement as posed is false in one detail
(section 1). The corrected criterion is proved (section 3). It does not
answer GL: it turns GL into the existence of two signs on one connected set,
and that existence is not shown (section 5).

## Joins by reading, and sources

- p2-equality-is-stable-manifold.md, sections 0, 1, 2, 3, 8 (H16, Theorems A
  and B, Proposition E): **read.** Everything here is relative to H16, which is
  note 16, a hand proof that needs review. Theorem B is also conditional on J1
  to J9 of that file.
- Intermediate value theorem; continuous dependence of ODE solutions on initial
  data (Picard-Lindelof): textbook, **not looked up, quoted from memory.** Held as
  named `sorry`s in the program.
- Hand joins in this file (no program checks them):
  - (J1) the flow is continuous in (t, state) away from collisions, and the
    states of D0 have collision-free orbits on [0, T];
  - (J2) H16 (a) gives R'' < 0 at a section state with 0 <= v < v*, read at
    time 0 (section 3, step 1);
  - (J3) the passage from "Delta(P(x)) = 0" to "the orbit of P(x) escapes
    parabolically" is Theorem B of the p2 file.
- The program checks only small exact identities (local models). It does not
  check the topology.

## 1. The statement as posed, and what is wrong

As posed: D0 is the open set of section states of the family with Delta < 0
whose orbit has a next outward crossing of R = S, all crossings in the family;
P is the first-return map; P is continuous on D0 because every outward
crossing is transversal (R' > 0).

Three faults.

1. **"Next outward crossing" is not continuous at a graze.** Take a state x0
   whose orbit, after the initial leg, touches R = S from below at a time tg
   with R' = 0 and R < S on both sides (a maximum equal to S), and later
   crosses outward at T0. The touch is not an outward crossing (R' = 0), so
   it is not counted and x0 is in D0 with return time T0. Nearby states whose
   maximum is slightly above S cross outward near tg with small R' > 0
   (program: height 0, slope 2 sqrt(e)). Their first outward crossing is near
   tg, not near T0. So P is discontinuous at x0. The transversality of the
   crossing that is found does not help, because the first crossing can
   change to one that is not close.
2. **A sign change across such a jump needs no zero.** At the near crossing
   the radial speed v is small and positive, so Delta = v - v* < 0 (v* is
   bounded below on the compact family, H16 (e)). On the other side the
   return is at T0 and Delta there may be positive. So Delta*P jumps from
   negative to positive with no zero. Hence the lemma as posed has no proof
   and no reason to be true when D0 meets a graze wall. This is a failure of
   the hypotheses, not of the intermediate value theorem.
3. **Openness of D0.** D0 is open in the section only if the family is open,
   or if P(x0) is interior to it. A compact family has a boundary. The
   criterion does not need openness (section 3), so this is a remark. Both signs
   are relatively open in D0 (Delta*P is continuous), not open in the section.

It is also worth saying that the lemma does not need a path. A connected set is
enough (section 3 (b)).

## 2. Corrected statement

Write Sec for the section {R = S, R' >= 0} with the subspace topology, Fam for
the family of H16 inside it, and Sigma = {Delta = 0} in Fam.

**Definition.** D0* is the set of x in Sec with Delta(x) < 0 such that:

- (i) the orbit of x is collision-free on [0, T], where T = T(x) is the least
  t > 0 with R(t) = S and R'(t) > 0 (the next outward crossing exists);
- (ii) **no graze:** R'(t) != 0 at every t in (0, T) with R(t) = S;
- (iii) P(x) = the state at time T lies in Fam.

P(x) is the state at time T. By (iii) Delta is defined at P(x).

**Lemma (corrected).** Assume H16 and (J1), (J2).

(a) P : D0* -> Fam is continuous, and so is Delta*P : D0* -> R.

(b) Let C be a connected subset of D0* (for instance the image of a path).
    Then P^-1(Sigma) meets C if and only if Delta*P takes both signs on C or
    takes the value 0 on C. Equivalently: if Delta*P takes a value < 0 and a
    value > 0 on C, there is x in C with Delta(P(x)) = 0. And if Delta*P has no
    zero on C, it has one strict sign on C.

(c) In particular, if gamma : [0,1] -> D0* is continuous with
    Delta(P(gamma(0))) < 0 < Delta(P(gamma(1))), there is s in (0,1) with
    gamma(s) in P^-1(Sigma). Any such x = gamma(s) has Delta(x) < 0 and
    P(x) in Sigma. By Theorem B (J3) the orbit of P(x) escapes parabolically.
    So x turns, returns, and later leaves parabolically. This is an affirmative
    instance of GL.

(d) The conclusion of (c) is conditional: it is a statement about the
    existence of gamma, which this file does not provide.

## 3. Proof

**(a) Continuity of P.** Let x0 in D0*, T0 = T(x0), and let phi(t, x) be the
flow, jointly continuous (J1), with R(t, x) and R'(t, x) = d/dt R continuous
in (t, x) away from collisions, and R'' continuous too. The vector field is C^1
there, so these exist.

*Step 1: the start leg.* Delta(x0) < 0 means x0 turns (Theorem A), so the first
ascent is unresolved: R' >= 0 and R'^2 <= 4/R (this holds at t = 0 because
0 <= v < v* <= 2/sqrt(S); the section range is v < 3/sqrt(S) and v* is
about sqrt(2K/S) by Proposition D with K = 1, which is below 2/sqrt(S) for S
large. This is a read-out of the p2 file, not rechecked.) H16 (a) gives
R''(0, x0) <= -1/(2 S^2) < 0 (J2). By continuity there are delta > 0 and a
neighbourhood U of x0 in Sec with R'' < 0 on [0, delta] x U. For x in U with
v(x) >= 0 and R(t) - S = v t + (1/2) c t^2 with c < 0 as the local model
(program), R - S is strictly concave on [0, delta]. So on (0, delta] it has at
most one zero tau(x); if v > 0 it is a zero with R' < 0 (program: R'(tau) =
-v); if v = 0 there is none. We may take delta with R(delta, x0) != S. If
v0 > 0 and tau0 < delta, then R(delta, x0) < S, and by continuity
R(delta, x) < S for x near x0, which is consistent with the one zero in
(0, delta).

*Step 2: the rest.* On [delta, T0] the function R(., x0) - S has finitely many
zeros: each is a zero with R' != 0, by (ii), or is T0 itself, where R' > 0 by
definition. A function whose zeros all have nonzero derivative has isolated
zeros, so finitely many on a compact set. Zeros in (delta, T0) have R' < 0
(by (ii) and the sign: a zero with R' > 0 before T0 contradicts the
definition of T0). A downward zero needs R > S just before, hence an upward
zero before that, with R' > 0 and earlier than T0; the only upward zero is
T0, so there are no zeros in (delta, T0) other than one downward zero tau0 if
tau0 >= delta (the end of the start leg). Around each of these finitely many
zeros t_j choose eta so small that |R'| >= m > 0 on [t_j - eta, t_j + eta]
for x0; by joint continuity this holds for x in a smaller neighbourhood U'.
So for x in U' each interval [t_j - eta, t_j + eta] has exactly one zero of
R(., x) - S (strict monotonicity, and the sign change at the end points
persists), of the same direction, and it is a continuous function of x:
|t_j(x) - t_j| is at most |R(t_j, x) - S| / m, which tends to 0 (program:
the linear model has zero T0 - a / r). Off the intervals, |R - S| >= c > 0 for
x0 on the compact remainder, hence for x in a neighbourhood U''. So for
x in U'' there are no further zeros in [delta, T0 + eta], and the zero
near T0 is the first upward zero. Thus T(x) is defined for x in U'' and
|T(x) - T0| -> 0 as x -> x0. Then P(x) = phi(T(x), x) -> phi(T0, x0)
= P(x0) by joint continuity of the flow. For x in U'' that are also in D0*
the point P(x) is in Fam by (iii), so P : D0* -> Fam is continuous.

The use of transversality is exactly this: R' > 0 at the found crossing gives a
sign change, a unique zero nearby, and a continuous zero. This is the implicit
function theorem for R(t, x) - S = 0 in t, done by hand because only continuity
is needed. Condition (ii) is what makes the argument true also for the
crossings that are not found: it says no other crossing can appear.

*Step 3: Delta.* Delta = v - v*(d; S) is continuous on Fam because v* is
(H16 (e)) and v is a coordinate. A composition of continuous maps is
continuous. So Delta*P is continuous on D0*.

**(b)** Let C be connected in D0*. The function f = Delta*P is continuous on C
by (a). If f(x1) < 0 < f(x2) for x1, x2 in C, then f(C) is a connected
subset of R (continuous image of a connected set) containing a negative and a
positive number, hence an interval containing 0, so some x in C has f(x) = 0.
Conversely, if f has no zero on C then f(C) is a connected subset of
R\{0}, hence inside (-inf, 0) or (0, inf). "Connectedness plus both signs
is the whole content" is exactly this.

**(c)** gamma([0,1]) is connected. Apply (b) with x1 = gamma(0), x2 = gamma(1).
The zero is at some x = gamma(s). It cannot be s = 0 or 1, because the values
there are nonzero. For the consequence, Delta(x) < 0 since x in D0*, and
P(x) in Sigma = {Delta = 0}. Theorem B (J3) says Delta = 0 at a section state of
Fam iff its orbit lies in W^s_loc: it stays in R >= S, R -> infinity,
R' -> 0. So the orbit of x makes an outward crossing, a turn (Delta(x) < 0),
returns to R = S at T, and then escapes parabolically. This is an orbit that
turns, comes back and later leaves parabolically. QED.

## 4. What is gained, and what is not

Gained:

- GL is equivalent, up to the stable manifold identification, to the
  non-emptiness of P^-1(Sigma) in D0*. (Equivalence in the other
  direction: x in D0* with P(x) in Sigma is by definition an instance. The
  criterion gives a way to prove non-emptiness without ever solving
  Delta(P(x)) = 0.)
- No equality test: both signs are strict inequalities, open conditions in D0*
  (relative to D0*). A finite search with enclosures can show Delta(P(x1)) < 0
  and Delta(P(x2)) > 0, provided it also certifies the other hypotheses
  below.
- The converse: on a connected C where Delta*P has no zero, P^-1(Sigma) misses
  C. This is a way to prove emptiness, over a connected region.

Lost, or must be checked by whoever applies it:

1. **x1, x2 must lie in one connected subset of D0*.** The graze wall
   (the set of x with a tangential touch of R = S on the way) is a closed
   set of codimension one in the states with a return, and D0* excludes it. It
   can disconnect the set. Two states of opposite sign on different sides of
   a graze wall give no zero. So a certificate needs a path inside D0*, or a
   proof that the path does not meet a graze. For a path gamma given by a
   formula this is a check on min over the middle part of the orbit: on the
   inside segment the orbit R(t, gamma(s)) - S must never have a zero with
   R' = 0. A sufficient test: max of R over (tau, T) is < S, and that max is
   > S in only the upward crossing at T, with enclosures, uniformly in s
   (compactness). That is a finite check (J1), a hand join.
2. **P(gamma(s)) must be in Fam for all s**, including the middle of the path.
   If the path leaves Fam, the crossing state may lie where Delta is not
   defined (H16 does not cover exchange or close approach, Proposition E).
3. **Collision-freedom** on [0, T(gamma(s))] for all s (J1).
4. The sign condition Delta(P(gamma(0))) < 0 needs P(gamma(0)) in Fam with
   v* known to enclose: a statement about the stable manifold of the next
   crossing, certified by the finite searches of the first lemma. This lemma
   does not supply them.

## 5. Why this is not a proof of GL

Both signs on a connected set is a real statement, not a formality.

- Delta*P < 0 somewhere: an orbit that turns, returns and turns again.
  Plausible (an orbit of a bound, long-period excursion). Not shown here.
- Delta*P > 0 somewhere in the same component: the first return state has
  radial speed above the critical v*. Between the two the path must keep every
  crossing in Fam and avoid every graze. Not shown. The set
  {Delta*P > 0} might be empty on D0* (if no return ever has a fast
  outward crossing), and then the criterion gives only emptiness of P^-1(Sigma)
  on components that are all negative. That is not excluded by anything here.
- Both signs can occur on different components, with no zero.

So GL stays a `sorry` in the p2 file. This file's sorry
`two_states_of_opposite_sign_on_a_connected_set_exist` is the exact residue.

## 6. The first-return map is not a diffeomorphism on D0*

Proposition E says P is a local C^1 diffeomorphism where defined. This is not
used. Only continuity is used here, so the criterion is correct without that
claim (which also would need the flow to be C^1 and the section to be a
manifold, and at v = 0 the section has a boundary).

## 7. Verdict

| Piece | Verdict |
| --- | --- |
| P continuous on D0 as posed, from transversality | **False as posed** (graze, section 1). True on D0* (no graze), step 2 |
| Delta continuous on the family (H16 (e)) | True, hypothesis, used in step 3 |
| IVT gives s with Delta(P(gamma(s))) = 0 | Proved on D0*, any connected C, no path needed |
| Hence P^-1(Sigma) non-empty | Proved from the path hypothesis. Then GL answered **yes** only through Theorem B (conditional on H16, J1 to J9 of p2) |
| Converse (one sign on connected D0') | Proved, trivial, needs only connectedness |
| Existence of the path, or of a connected set with both signs | **Not shown.** The residue, a named sorry |
| D0 open | Only relatively, and only if Fam is open or P(x0) interior (remark) |

## 8. What the program checks, and the sorries

`uv run chemlean three_bodies/leaves/r2-g5-p2-ivt-criterion-for-later-preimages.chem.py`:
9 theorems, 5 checked (under `given`), 4 resting on sorry. `--sorries` lists:

- the continuous image of a connected set has one sign without a zero (textbook);
- the intermediate value theorem (textbook);
- continuous dependence of the flow (textbook);
- two states of opposite sign on a connected set exist (this is GL, not shown).

Checked exactly: the start-leg model has one more zero and it is inward; a start
with v = 0 has none; the crossing time of a transversal crossing is a
continuous function of the offset; a grazing model has height 0 and slope
2 sqrt(e) at the first outward zero; Delta < 0 for 0 <= v < v*.
Not run: ruff, pytest, `general_theorem.chem.py --sorries`.

## 9. What is left

1. Name the exact connected set to use: a family of orbits (for instance a
   one-parameter family of launch data at one outward crossing) inside D0*.
2. Certify Delta*P < 0 at one end and > 0 at the other with enclosures, and
   graze-freedom and collision-freedom along the whole family (section 4).
3. Review of H16 (a) at t = 0 for v = 0 (J2).
