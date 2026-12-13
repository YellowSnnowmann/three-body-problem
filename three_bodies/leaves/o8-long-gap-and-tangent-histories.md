# O1 leaf: long gaps between high trips, and tangent passages

Lemma o8-long-gap-and-tangent-histories. Serves node O3 (and the
transition side of O1) of LEAF_B.md. Kind: new-math. Status: **reduced,
and part of the statement refuted**. A structure theorem for limits of
blocks is proved by hand (Part A). The claim that an infinite passage
"splits into further parabolic edges" is false (Part B). What it takes to
turn a limit into a real orbit is not proved (Part D).

Program: [o8-long-gap-and-tangent-histories.chem.py](o8-long-gap-and-tangent-histories.chem.py).
It holds only the time arithmetic of Part A (two inequalities). Both
`uv run chemlean FILE` and `--sorries` on it were run and are clean.
It has no `sorry`; its two reading joins J1, J2 are `given` hypotheses
and are listed in its header.

## Sources and joins by reading

- [Note 143](../notes/143-b-infinite-matches.md). **Read in full.** Used:
  sections 1, 5, 6 and 7 as the thing to be extended. Its last
  paragraph of section 6 says the criterion is silent about long gaps
  and tangent passages. Nothing of its construction is rechecked.
- [Note 41](../notes/41-b-matched-limits.md). **Read, sections 1 to 3.**
  Used: visit definition, the bounds a, V0, H, S; the bound
  `v^2 <= 4/R` on a visit (1); `-2/R^2 <= v' <= -1/(2R^2)`; the two
  complete limiting motions with matched Z and weak clearance of the
  limit binary (section 3). Proofs not rechecked.
- [Note 92](../notes/92-b-return-graph.md). **Read, section 1 only.**
  Used: infinite excursion edge; between edges the diameter is at most
  2S + a; the time between an incoming and the next outgoing crossing of
  S is at least one. Not rechecked.
- [o1-rational-peak-obstruction.md](o1-rational-peak-obstruction.md),
  [o6-peaks-diverge-along-cycle.chem.py](o6-peaks-diverge-along-cycle.chem.py).
  **Read in part.** Used only for conventions (visit, peak, a).
- Hand joins no program checks: J-a (visit and peak facts of note 41
  listed above); J-b (every orbit with gaps >= delta > 0 exists for all
  t >= 0 and depends continuously on its state on compact time
  intervals; standard ODE); J-c (Arzela-Ascoli / diagonal extraction on
  a compact set); J-d (note 92 diameter bound and unit gap, above).
- No float run is used. Nothing outside the repository is used.

## Setting and the one strictness hypothesis

Masses, G, energy E < 0, angular momentum L, floor d > 0 fixed. Units
and constants a, V0, H, S as in note 41 (S large, S > 8(1 + a + V0 +
initial diameter) as in note 92).

Orbit x(t), t >= 0, with **(H1) strict clearance**: there is delta > d
with every gap >= delta for all t >= 0. Say H1 holds for the orbit
if inf over t of the least gap is > d. The weaker "every gap > d at each
time" does not give this: the infimum can equal d, and then limits below
may graze d. Note 143 treats grazing only with its derivative test (3)
of section 5. Under H1 every limit below has all gaps >= delta > d, so
all its clearances are strict, including the limiting binary pericentre.

**High visit.** A visit of note 41 (a pair strictly nearest, R > S) whose
peak M is at least 2S. List all high visits in time order, n = 1, 2, ...
**(H2)** there are infinitely many, each returns (O1), and the peaks
M_n are unbounded.

Why *all* high visits and not a chosen subsequence: with all of them,
the time between two consecutive high visits contains no visit of peak
at least 2S. At such times R < 2S for every nearest pair, so the
diameter is below 2S + a (note 92, J-d). Gaps measured between chosen
visits only are at least the gaps between consecutive high visits, so
"chosen gaps unbounded" does not give "high-visit gaps unbounded".
Everything below uses the consecutive high visits.

For high visit n write alpha_n and omega_n for its outward and inward
crossing of R = S, and
  D_n = omega_n - alpha_n (duration), G_n = alpha_(n+1) - omega_n (gap).
By J-d, G_n >= 1.

## Part A. The structure theorem for limits of blocks (proved by hand)

**Lemma A0 (time against peak).** Along a high visit with peak M,
the time T_up from alpha to the peak satisfies
  (M^(3/2) - S^(3/2)) / 3 <= T_up <= 4 M^2 / sqrt(S).
In particular, for M >= 2S, T_up >= M^(3/2) / 5. So the duration of a
high visit is finite in a limit exactly when its peak is.
*Proof.* Lower bound: by (1) of note 41, |R'| <= 2/sqrt(R), so
sqrt(R) dR <= 2 dt. Integrate from S to M: (2/3)(M^(3/2) - S^(3/2)) <=
2 T_up (join J1). With M >= 2S the chemlean program shows
M^(3/2) - S^(3/2) >= (3/5) M^(3/2) (theorem
`a_visit_that_reaches_the_peak_takes_at_least_a_fifth_of_M_to_the_three_halves`,
given the integral inequality). Upper bound: at S the speed is at most
2/sqrt(S) and R' falls at rate at least 1/(2 M^2), so R' = 0 within
2 M^2 * 2/sqrt(S) (join J2; the program checks only the product,
`a_visit_with_a_bounded_peak_takes_bounded_time`). The inward half is
the same in reversed time. []

**Theorem A.** Assume H1 and H2. Let n_j be indices with M_(n_j) -> infinity.
After passing to a subsequence there are, for every integer i (we use
only visits n_j + i that exist, which is all i >= -n_j + 1, so every
fixed i from some j on), limit data
- states p_i, q_i in the compact set of states with R = S, pair fixed,
  gaps >= delta, speeds bounded by V0 (the limits of x(alpha_(n_j+i)) and
  x(omega_(n_j+i)));
- numbers G_i in [1, infinity], D_i in (0, infinity], M_i in [2S, infinity]
  (limits of G, D, peaks), with D_i < infinity iff M_i < infinity (Lemma A0),
  and D_0 = M_0 = infinity;

with these properties.

1. **Finite visit** (M_i < infinity). q_i = Phi^(D_i)(p_i), an actual safe
   finite high visit with gaps >= delta throughout.
2. **Infinite visit** (M_i = infinity). The forward orbit of p_i is an
   outgoing parabolic leg (R increases to infinity, R' > 0, speeds tend to
   zero, every pair gap other than the pair's is large) and the backward
   orbit of q_i is an incoming parabolic leg. The legs have the same
   limiting Z = (e, h, s, A) of note 41 and the same binary energy E,
   the same L. The limiting binary is weakly clear: its minimum distance
   is >= delta > d. This is an infinite edge of note 92.
3. **Finite gap** (G_i < infinity). p_(i+1) = Phi^(G_i)(q_i), an actual
   safe passage with gaps >= delta throughout and diameter < 2S + a.
4. **Infinite gap** (G_i = infinity). The forward orbit of q_i exists and
   is safe (gaps >= delta) on [0, infinity), with diameter < 2S + a for
   all t >= 0. The backward orbit of p_(i+1) exists and is safe on
   (-infinity, 0], diameter < 2S + a. Nothing else links q_i and p_(i+1).
5. Every limit orbit above is a safe orbit on the same (E, L) with all
   gaps >= delta > d.

*Proof.* The states at the crossings lie in a compact set (positions
within S + a of the centre in the centre frame, speeds below V0, note 41
section 1). Finitely many pair labels. Extract by J-c, diagonally in i,
so that p, q, G, D, M converge in [0,infinity]. The inequality G >= 1 is
from note 92. (1) and (3): finite-time continuous dependence (J-b) on the
compact interval [0, D_i] or [0, G_i], where the gaps stay >= delta.
For (1) the limit lies in the closed set {R >= S, pair nearest}; it may
touch R = S only at the ends, by strict concavity as in note 92. (2) is
note 41 section 3 for the shifted sequences: the two shifts differ by
D^(j) -> infinity, so the legs are limits of the visit's two halves taken
at their own time origins; the matching and the weak clearance are note
41's, with delta in place of d. (4): for each T the segment
x([omega, omega + T]) lies in the gap once G^(j) > T, so the limit
of the shifted states on [0, T] is the orbit of q_i by J-b. Take T to
infinity. The diameter bound is that of the gap with no high visit.
Backwards the same. (5): gaps >= delta is a closed condition at each
fixed time, so it passes to limits; E and L are constants of motion. []

Remark (rate). A is a one-sided path indexed by integers. Note 143
section 6 needs the gaps in [a, b] for all i at once. Theorem A shows
only **per-index** bounds are needed to keep a finite passage:
for each fixed i, G_(n_j + i) bounded along the subsequence. No bound
uniform in i is used, since the diagonal extraction is over i. This
corrects the reading "bounded gaps" in O3 to the weaker per-index form.
It is also all that note 143 needs for finite passages (it asks for no
uniformity in i beyond each passage being finite).

## Part B. What survives when a middle passage has infinite length

Call the *passage* after an infinite visit i the orbit from q_i to the
next infinite visit i' > i (if any). It is made of finite visits and
gaps. Three cases, exhaustive by Theorem A:

- **(a) Finite passage.** All G_k and D_k, i <= k < i', are finite and
  M_k finite for i < k < i'. Then p_(i') = Phi^(sum)(q_i), and it is
  precisely the "actual finite positive-time passage" of note 143 section
  1, with strict clearance and with other excursions inside it. Lengths
  are only finite, not bounded.
- **(b) Infinite gap in the passage.** Some G_k = infinity, k the first
  such. The forward orbit of q_i is then finitely many finite visits and
  finite gaps followed by a safe ray of diameter < 2S + a. **Its diameter
  is bounded for all t >= 0 by max(2S + a, the finitely many peaks plus
  a).** It contains no further parabolic edge.
- **(c) Never reaches an infinite visit or an infinite gap.** The forward
  orbit of q_i is an infinite chain of finite visits and finite gaps. It
  may be unbounded. It is then itself an orbit with infinitely many
  safe returns (an O1-type orbit).

So the statement "the passage splits as a union of further parabolic
edges" is **false as stated**. Case (b) has no parabolic edge, and
nothing excludes it: the compactness argument cannot rule out an orbit
that sits in a bounded region for longer and longer times between high
visits. (I give no example of such an orbit of the three-body problem,
and none is claimed to exist. The claim is only that the limit argument
cannot exclude it.) The corrected statement:

**Corollary B1 (what an infinite gap leaves).** Let i be an infinite
visit with G_i = infinity (the first in its passage). Then
- the complete orbit Q_i through q_i has an incoming parabolic leg in the
  past and a safe bounded future (diameter bounded for t >= 0), all gaps
  >= delta;
- if the gap before an infinite visit i is infinite, the complete
  orbit P_i through p_i has a safe bounded past and an outgoing parabolic
  leg in the future.
- If both neighbours of i have infinite gaps, P_i and Q_i are matched
  at infinity in the sense of note 41 (same Z, E, L), but no passage
  joins the future of P_i to the past of Q_i in the limit.

These P_i are orbits of the kind node P is about: a safe orbit that
leaves with zero limiting speed (outgoing parabolic leg), clear in the
limit. The proof is Theorem A (2) and (4). Whether such a P_i with
**bounded past** exists on a given level is not decided here. It would
need P2/P3 (stable manifold) and a bounded-past condition. The
transition validator of O3 (validate every compact passage between
infinite visits) has nothing to validate in case (b): the limit holds no
finite passage.

## Part C. Does O3 lose anything by assuming bounded gaps?

**Proposition C.** Under H1 and H2 and for every sequence n_j with
M_(n_j) -> infinity one of these holds, after a subsequence (both can hold, one on each side of visit 0, if "or" is read per side).
- **(BG)** G_(n_j) is bounded, and G_(n_j - 1) is bounded.
  Then in the limit the infinite visit 0 is preceded and followed by
  finite gaps. With care on later visits, the limit chain of finite
  passages and infinite edges needs only the per-index bound (Remark).
- **(UG)** G_(n_j) -> infinity or G_(n_j - 1) -> infinity. Then
  Corollary B1 applies at the side with the infinite gap.

*Proof.* A sequence of numbers in [1, infinity) has a subsequence that is
bounded or tends to infinity; do this for G_(n_j) and G_(n_j - 1). []

Therefore **a bounded-gap hypothesis in O3 does lose cases.** The
cases it drops are exactly (UG). They are not empty by anything proved
here. They are not harmless either: they leave P_i, Q_i of Corollary B1
and no finite passage to validate. The lossless form of the O3
hypothesis is "(BG) per index, or (UG) with P_i, Q_i as in B1". A
validator for finite passages covers the first; the second is a P-type
question (nodes P2, P3). I do not show that (UG) can occur; deciding
that is open (open item W1).

## Part D. Tangent passages and the converse

Theorem A uses no derivative. Compactness gives the **limit path** for any
passages, tangent or not. Tangency matters only for the converse, the
construction of a real orbit in note 143.

- Note 143 section 1 needs a nonzero derivative of the outgoing binding in
  the incoming phase. Section 7 weakens it to: the backward binding
  function g_i(theta) takes positive values arbitrarily near the reference
  phase theta_(i+1)^0. A strict local minimum at 0 is allowed. So **a
  tangent passage with a one-sided positive sign (including a local
  minimum of g_i at zero) is covered by note 143 section 7**, with the
  finite gaps of case (a) and the strictness H1. I did not recheck that
  proof. A passage in case (b) or (c) is not covered, since section 7
  starts from finite passages between infinite edges.
- **Not covered, and not proved here:** g_i <= 0 near the reference phase
  with a strict local maximum at 0 (tangency from the wrong side). The
  limit orbits of Theorem A are consistent with it. The block orbits
  give positive binding beta_i^(j) but that does not give g_i > 0 at
  the actual phase, because g_i is evaluated at beta_(i+1) = 0 and z = z^0
  while the actual orbit has small positive beta_(i+1)^(j) and
  z^(j) near z^0, and these shift g by C^1-size terms. The
  rate comparison would be needed (as in the obstruction at the end of
  note 143 section 5). I do not claim the sign test is necessary.
- The converse also requires, in note 143, that the limit be the
  path of a *prescribed* sequence of infinite edges. Theorem A gives a
  path from the orbit but the real orbit built from it is a different
  orbit (note 143 says so in its last sentence of section 6). It need
  not be the start x0, and not rational. Theorem A does not change this.

## Open items (precise)

- **W1.** Decide whether (UG) can occur for some safe orbit (an orbit
  with infinitely many returns and unbounded gaps between high visits).
  Equivalent to the existence of a safe P_i with bounded past matched
  with a Q_i (Corollary B1).
- **W2.** Prove or refute that the sign test of note 143 section 7 is
  necessary along actual blocks (the wrong-side tangency).
- **W3.** Case (c): an infinite chain of finite visits in the limit. Relation
  to a bound on how many infinite visits can sit between them. Not
  needed for the above, not studied.
- **W4.** Write the chain/ray structure as a validator for O3: for a given
  candidate start, which of (a), (b), (c) can be excluded by a finite
  search. Note 92 graph test has the local edges of length in [1, 2]
  only and so is silent about (b) as well.

## Verdict on the statement

- "Diagonal limits ... yield a one-sided path of infinite edges and
  passages, every limit safe": **true** with the strictness H1, and
  with passages of three kinds (a), (b), (c). Proved: Theorem A.
- "The passage splits as a union of further parabolic edges": **false**.
  Corrected: it splits into finite pieces and a bounded safe ray
  (case (b)), or is an infinite chain of finite visits (case (c)).
- "Every such limit remains safe": **true** with gap >= delta > d, and
  only with strictness H1. Without it, gaps >= d only.
- "Whether O3 can be stated with bounded gaps without loss": **no**,
  Part C. The lossless statement has the extra alternative (UG).
- Tangent passages: the limit path is unaffected; the real-orbit
  converse is covered for one sign (note 143 section 7, unrechecked), open
  for the other (W2).
