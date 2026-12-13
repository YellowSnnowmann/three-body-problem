# G5-P2. A witness path with both signs at the second outward crossing

Serves g5-p2 (GL of [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md)).
Kind: computation. Status: **reduced.** No witness is produced. The statement
as posed cannot be proved from what is in the repo, and the task's "previous
lemma" is not there. This file cuts it to four named pieces, proves the exact
glue between them, and records a float scan as evidence only.

## Joins by reading, and sources

- [r2-g5-p2-ivt-criterion-for-later-preimages](r2-g5-p2-ivt-criterion-for-later-preimages.md),
  sections 1 to 5 and 9: **read.** The criterion (c) there is the only use of
  the witness: a continuous gamma in D0* with Delta(P(gamma(0))) < 0 < Delta(P(gamma(1))).
- [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md), sections
  0 to 3 (H16, Theorems A and B): **read.** All sign claims are relative to H16
  (note 16, hand proof, needs review) and J1 to J9.
- [s2-validated-segment-floor](s2-validated-segment-floor.md), head and Part A:
  **read.** It gives a polynomial field (add rho = 1/r) for Cartesian interval
  integration, with Gronwall and interval Newton held as `sorry`s there.
- [r2-g5-p2-open-searches-halt-off-sigma](r2-g5-p2-open-searches-halt-off-sigma.md):
  only its program header was read (f = R'^2 - 4/R monotone on ascent).
- Levi-Civita regularisation, continuity of the flow through binary collision:
  **not read, quoted from memory.** Used only in remark 4.3.
- Hand joins in this file, not checked by any program: (J1) in section 3, the
  float scan is not a proof; (J2) a turn certificate means Delta < 0 and a fast
  certificate means Delta > 0, which is Theorem A (needs H16); (J3) the
  proxy in section 5 is not Delta.
- Float run: made once, section 5, **evidence only**. No number there is a proof.

## 1. What was asked, and what is missing

Asked: for the family K and the section radius S of "the previous lemma", give a
path gamma in D0* (data d in K, speed v in (0, v*(d))) with validated certificates
of the two end signs, and a certified cover showing the path stays in D0* with a
transversal crossing. Then P^-1(Sigma) is non-empty by the IVT criterion.

Faults found.

1. **No concrete S0, no family.** No file in the repo fixes K and S0. H16 says
   "there is S0", with constants depending on masses and the compact family,
   uncomputed ("C is a constant", p2 file, joins). A validated certificate needs
   exact masses, an exact S, and a proof that H16 holds there. None exists. Without
   it a TURN or FAST enclosure has no meaning for Delta.
2. **Delta is not computable from a finite run.** Delta = v - v*(d;S), and v* is
   the speed of an orbit that runs for all time (Theorem A). So "validated
   Delta(P(gamma(0))) < 0" can only mean: a finite enclosure proves a strict
   turn or a strict fast escape of the orbit from P(gamma(s)), and Theorem A
   (under H16) turns that into the sign. That is how it is read below (J2).
3. **"Whole path stays in D0*" is a statement for a continuum.** D0* needs
   collision-freedom on [0, T], no graze, and P(x) in Fam, for every s. A finite
   cover by parameter boxes is the only way, and it must hold through the compact
   passage, where the flow is chaotic. See section 4.
4. **Endpoint certificates are not the hard part.** Each is one finite
   validated integration of one box, an open condition. The hard part is the
   connection between them.

## 2. The reduction (what is true, shown)

Let Fam, Sigma, D0*, P as in the IVT file. Write the pieces.

- **W1 (turn end).** An exact s0 and an enclosure showing: collision-free on
  [0, T(s0)], one downward and one upward crossing of R = S, transversal at the
  upward crossing, P(gamma(s0)) in Fam, and from P(gamma(s0)) the orbit reaches
  R' < 0 with R >= S while the H16 family bounds hold. Then Delta*P(s0) < 0 (J2).
- **W2 (fast end).** The same at s1, ending with a certified R'^2 R >= 4(1+eps)
  at the second crossing and the family bounds on the ascent. Then
  Delta*P(s1) > 0 (J2). Program: such a margin gives R'^2 - 4/R >= 4 eps/R > 0.
- **W3 (connection).** A finite chain of boxes B_k = [a_k, b_k] with a_{k+1} < b_k,
  a_0 <= 0, b_n >= 1, and for each box an enclosure of the orbit for all s in B_k
  showing the D0* conditions. The chain covers [0,1] (program).
- **W4 (hypotheses).** H16 at the concrete S, and a concrete (K, S0).

**Proposition R.** W1, W2, W3, W4 together give P^-1(Sigma) non-empty, and a point
x = gamma(s) with Delta(x) < 0 whose orbit turns, returns, and leaves parabolically
(IVT criterion (c), Theorem B). *Proof.* gamma is continuous (parameters enter the
data continuously), W3 puts it in D0*, W1 and W2 give strict opposite signs, the
program checks the strict signs survive the enclosures (hi0 < 0 < lo1), and
criterion (b) gives a zero. No equality test is used. Conditional on H16, J1 to J9.

So the witness is **reduced to W1 to W4 as strictly smaller statements.** Only
the glue is shown. None of W1 to W4 is shown.

## 3. Why no enclosure is produced here

The repo has no validated integrator. [s2-validated-segment-floor](s2-validated-segment-floor.md)
proves existence of one on a single collision-free segment, conditional on its
own `sorry`s, and writes no code. Writing and trusting a rigorous
integrator (rational masses, interval Taylor, wrapping control, a-priori
enclosure) is a project, and its soundness would be a new rule of proof that
belongs in its own reviewed pull request. A float integrator is not a substitute
(J1). So W1 to W3 are named, not run.

## 4. What the evidence suggests about W3

4.1 **Collisions are common between samples.** In the scan (section 5), the
integration was stopped by a gap below 0.01 on about half of the sampled speeds.
Binary collisions in the plane form a set of codimension one in the data (two
position conditions, one time parameter). So a one-parameter path generically
meets collision walls, not rarely. D0* as defined (collision-free) is then cut
into pieces, and gamma must lie in one piece. Two endpoints of opposite sign in
different pieces give no zero. This is the same obstruction as the graze wall of
the IVT file, section 4 item 1, but for collisions.

4.2 **Width growth.** Across a compact passage, boxes widen like e^(lambda t)
with a large lambda near close approaches. A validated chain may need many tiny
boxes, or fail. No cost bound exists in the repo.

4.3 **A possible weakening (not used).** For binary collisions only, the
regularised flow is continuous in the data (Levi-Civita; quoted, not read).
Then P could be extended across binary-collision walls and D0* enlarged.
That needs a changed definition, a regularised validated flow (the spatial
form is not even written in s2-validated-segment-floor), and its own proof that Delta*P stays
continuous. This is a proposed corrected statement for a later lemma, not claimed.

4.4 **The statement is well posed but its cheap reading is false.** "Both signs on
a connected set" can fail even if both signs occur on D0*, because they may sit in
different components (IVT file, section 5). A witness must therefore certify
connectedness, not only two sample points.

## 5. Float scan (evidence only, J1)

Planar, three equal masses (1, 1, 1), G = 1, inner pair on a circle of radius 1,
third body at R = S = 12 on the line of the inner centre, outward radial speed
v at the start, DOP853 with rtol 1e-10. Stops at a gap below 0.01.
Proxy of the sign of Delta: the outer energy 1/2 |V|^2 - M/R at an outward
crossing of R = S (M = 3). This is **not Delta** (J3): v* carries tidal terms, S
is not asymptotic, and V is not radial after the passage. It is only a hint.

Second outward crossing, runs that reached it (v: proxy, approximate):

| v | 0.15 | 0.1667 | 0.2 | 0.3667 | 0.3833 | 0.40 | 0.4833 | 0.5167 | 0.55 | 0.65 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| proxy | -0.19 | +1.69 | +2.06 | +0.28 | +1.16 | +5.95 | -0.08 | -0.05 | -0.15 | +0.78 |

(Speeds 0.05 to 0.13 and about half the others hit a near-collision before a
second crossing, or show none within T = 1500. The 0.55 entry is a crossing
reached before the run stopped on a close approach.)

Reading, as evidence only: both signs of the proxy occur at second crossings
among starts that turn, which is what the witness needs. But between v = 0.15
and 0.1667 the scan has no information on collision walls, and the larger
speeds are separated by stopped runs. The scan shows nothing about connectedness
of one sign class. It does **not** show that the sign of Delta*P changes on a
connected path in D0*, and it does not show the opposite.

## 6. Verdict

| Piece | Verdict |
| --- | --- |
| Opposite-sign witness gives P^-1(Sigma) non-empty (no equality test) | Proved by glue plus IVT criterion, conditional on H16 and J1 to J9 |
| Strict end-sign enclosures are open conditions, chain covers [0,1] | Checked in the program |
| The task's family and S0 from "the previous lemma" | **Not available.** Needs W4 |
| Validated enclosures of the excursion (W1, W2) | Not produced, no validated integrator in repo |
| Whole path in D0* (W3) | Not produced. Evidence suggests collision walls cut the path (4.1) |
| Float sign of the proxy takes both signs at second crossings | Evidence only, section 5 |
| Statement true or false | Open. Not refuted: no reason found that a witness is impossible |

## 7. Corrected statement for the next attempt

Fix exact rational masses, an exact S, and a one-parameter family of data
gamma(s), with H16 proved or assumed named at that (K, S). Prove: (W1) a validated
turn at s0, (W2) a validated fast escape at s1, (W3) a finite chain of boxes with
collision-free, graze-free, transversal-crossing enclosures covering [s0, s1], or the
same with binary collisions regularised (4.3) and the definition of D0*
enlarged to match. Then GL has the answer yes by Proposition R.

## 8. Program

`uv run chemlean three_bodies/leaves/r2-g5-p2-return-both-signs-witness.chem.py`:
8 theorems, 4 checked (under `given`), 4 resting on named `sorry`s, which
`--sorries` lists: the previous lemma's family and S0 (W4), the validated
enclosure over parameter boxes (W1 to W3), H16 at the concrete S, and path
freedom from grazes and collisions (W3). Not run: ruff, pytest,
`general_theorem.chem.py --sorries`. The scan script was kept outside the repo.
