# G5-P2. Two open searches decide every start off Sigma

Serves node P2 of `LEAF_B.md`. Kind: reduction.
Status: **proved-conditional.** The claim is true, in a corrected form (section 1), and false at v = 0 as posed
(section 1a, found in adversarial review).
It rests on three named sorries and on hand joins. Not "proved".
Program: [the program](r2-g5-p2-open-searches-halt-off-sigma.totum.py)
(7 theorems, 4 checked, 3 named sorries: H16(a+), J1, J3).

## Joins by reading, and sources

- [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) sections 1, 2 and 4:
  **read.** Theorem A there is the sign statement. Here it is re-proved with
  certificates, from fewer hypotheses.
- Note 16 (hypothesis H16): **not read by me.** Only as stated in that leaf's
  section 1. A hand proof that needs review. Everything below is conditional on it.
- [a7-section-propagation](a7-section-propagation.md) reading (b): **not read
  here.** Only its status line in the README is used (J3).
- Hand joins no program checks:
  - (J1) continuous dependence of a finite-time noncollision orbit on (d, v);
  - (J2) the continuation argument of section 4 (a standard "first exit time" step);
  - (J3) that a validated integrator proves any strict finite-time inequality that
    is true, on a compact noncollision stretch (section 6);
  - (J5) see section 1a; (J4) that the compact family K, and the section state, lie strictly inside the
    constants of H16(a) (this is the slack of H16(a+)).
- The program checks only the four small inequalities of section 3. No float run.
  No outside source was read.

## 0. Setting

Fix S >= S0 and a compact family K as in the P2 leaf. A start x = (d, v) has
d in K and v in [0, vmax], vmax = 3/sqrt(S). Delta = v - v*(d; S). Write
R, R', R'' for the outer radius and its derivatives along the orbit of x.

Constants: a, H are those of H16(a). "The bounds are kept on [0, t]" means:

    r <= a,  |h| <= H,  R >= S,  -2/R^2 <= R'' <= -1/(2 R^2)   on [0, t],

and the inner state is in the compact noncollision family of H16(a). The **strict
bounds** are the same with strict inequalities and the inner state in the interior.

- TURN(x): there is t with R'(t) < 0 and the bounds kept on [0, t].
- FAST(x): there is t with R'(t) > 0, R'(t)^2 > 4/R(t), and the bounds kept on [0, t].
- TURN_s and FAST_s: the same with the strict bounds. They imply TURN and FAST.
- **Unresolved on [0, t]:** R' >= 0 and R'^2 <= 4/R on [0, t], with the bounds kept.
- **Unresolved forever:** unresolved on every [0, t].

## 1. The claim, and what is wrong with it as posed

As posed, (i) to (iii) are almost right. Three points need care.

1. **Closed bounds are not an open condition.** If the bounds are checked with
   the sharp constants a, H, then a start whose orbit touches r = a is not
   stably a TURN start. Openness in v, which the topology step needs, then fails
   for the closed certificates. So the proof goes through the strict
   certificates TURN_s, FAST_s, and the closed ones are sandwiched. This
   needs a slack: H16(a+) below. Note 16 states the bounds, not the slack.
2. **"Decide" needs a search, which needs more than the existence of a finite
   certificate.** The statement "Delta < 0 iff TURN(x) is satisfiable" is a
   statement about existence. That a program finds the certificate is a second
   claim (section 6), which rests on J3.
3. **Sigma is not decided.** The searches are open semi-decisions. Neither
   halts on Sigma, and a run that has not halted says nothing about whether x
   is in Sigma. The lemma does not claim a decision at Sigma. Checking
   equality is the arithmetic problem T3, not this file.

**Hypothesis H16(a+)** (the only part of H16 used beyond (c)). There are
constants a0 < a, H0 < H and strict versions of the two R'' bounds such that:
if the orbit is unresolved on [0, t], then on [0, t] it satisfies the bounds with
a0, H0 and the strict R'' bounds, and K lies inside them at t = 0.

**Hypothesis H16(c)** (as in the leaf). Two distinct speeds (same d, S) are never
both unresolved forever.

**Corrected claim (proved here from H16(a+), H16(c), J1, J2).** For S >= S0 and
x in K x [0, vmax]:

- (i) TURN_s(x) <=> TURN(x) <=> Delta < 0.
- (ii) FAST_s(x) <=> FAST(x) <=> Delta > 0.
- (iii) Delta = 0 <=> x is unresolved forever <=> neither TURN(x) nor FAST(x).
- (iv) The sets {TURN_s} and {FAST_s} are open in x. Together with Sigma they
  cover K x [0, vmax], disjointly.
- (v) Existence of v* is not assumed. It is a consequence, as the unique
  unresolved-forever speed.

(H16(b), (d), (e) and (f) are not used. (b) is re-proved, with slack, in step 4.)
So (v) restates H16(e) existence: it follows here from (a+) and (c).

## 1a. Review correction: the section is R = S, so v = 0 is not a TURN start

The section is R = S (leaf p2-equality-is-stable-manifold, section 1). At v = 0:
R(0) = S, R'(0) = 0 and R''(0) < 0, so R < S for every t > 0. Any t with R'(t) < 0
then has R(t) < S, and "R >= S throughout" fails. So **TURN(x) is not satisfiable at
v = 0**, although Delta = -v* < 0. (i) as posed is false at that one speed. The
earlier step "v = 0 is in T" (section 5) and the program docstring were wrong, and
so was "strict R > S at t = 0", which is impossible on the section. Corrections:

- Strict bounds: R > S is required only on (0, t]; at t = 0 R = S is allowed.
  The other strict bounds are as before.
- Everything above is stated for v in (0, vmax]. At v = 0 neither certificate
  exists, though Delta < 0. (iii) and the disjointness are unaffected.
- T must be shown nonempty by a small v > 0 instead of v = 0. For v > 0 small,
  R rises to an apex with R > S, and R' < 0 just after, with R > S. That is a TURN_s
  start by the R'' <= -1/(2R^2) bound. **Hand join (J5):** this, and that R > S on
  (0, t] is stable for nearby v > 0 (R(t) - S >= v t - O(t^2) near t = 0).
- Connectedness is then used on (0, vmax], and the result is T = (0, v*),
  F = (v*, vmax]. If the intended TURN allows R < S (a return to the section),
  H16(a) must be stated on R >= S/2 or so. Note 16 does not say that.

## 2. Step 1: TURN and FAST are disjoint (no hypothesis beyond the bounds)

Suppose TURN(x) at t2 and FAST(x) at t1. The bounds are kept on [0, max(t1, t2)],
since each certificate keeps them up to its own time. Cases:

- t2 < t1. On [t2, t1], R'' <= -1/(2R^2) < 0, so R' is strictly decreasing there.
  Then R'(t1) < R'(t2) < 0. This contradicts R'(t1) > 0.
- t2 > t1. Put f = R'^2 - 4/R. Then f' = 2R'(R'' + 2/R^2) (program). Let tau be the
  first time in (t1, t2] with R' = 0; it exists since R'(t1) > 0 > R'(t2). On
  [t1, tau), R' > 0 and R'' >= -2/R^2, so f' >= 0 and f(t1) > 0 gives f > 0
  there. By continuity f(tau) >= f(t1) > 0. But at R' = 0, f = -4/R < 0
  (program). Contradiction.
- t1 = t2 is impossible: R'(t1) > 0 and R'(t1) < 0.

So TURN(x) and FAST(x) never both hold. *Hand join:* none beyond the program's
four inequalities and monotonicity of a C^1 function.

## 3. Step 2: Sigma-candidates are neither

If x is unresolved forever, then R' >= 0 at all times (so never R' < 0) and
R'^2 <= 4/R at all times (so never R'^2 > 4/R). So neither TURN(x) nor FAST(x),
whatever the bounds. This is (iii) from right to middle to right, and it
is exactly the definition, not a fact about H16(b) or (d).

## 4. Step 3: everything else has a strict certificate

Claim. If x is not unresolved forever, then TURN_s(x) or FAST_s(x).

Proof (J2). Let U(t) say: x is unresolved on [0, t]. Let t_max = sup{t : U(t)}.
First, U(0) can fail only for v > 2/sqrt(S) = sqrt(4/S). Then R'(0)^2 > 4/S = 4/R(0)
and R'(0) > 0, and the strict bounds hold at t = 0 by (a+) and J4: FAST_s.
(If v = 2/sqrt(S) exactly, R'^2 = 4/R and U(0) holds.) Now assume U(0).

Case t_max = infinity: x is unresolved forever. Excluded.

Case t_max < infinity. U(t_max) holds, since all conditions are closed (J1).
By H16(a+), the strict bounds hold on [0, t_max], with margin. By continuity there
is eps > 0 so that the strict bounds hold on [0, t_max + eps]. U fails on every
[0, t_max + delta]. So for every delta in (0, eps) there is s <= t_max + delta
with R'(s) < 0 or R'(s)^2 > 4/R(s) (the bounds themselves cannot be the first
thing to fail, they hold strictly there). If R'(s) < 0: TURN_s at s. If
R'(s) >= 0 and R'(s)^2 > 4/R(s), then R'(s) > 0: FAST_s at s. QED

## 5. Step 4: openness, the end speeds, and the partition

**Openness (J1).** TURN_s(x) says: some finite t has finitely many strict
inequalities on [0, t], which are open in x by continuous dependence and
compactness of [0, t]. Same for FAST_s. So both sets are open in x,
and in v for fixed d.

**End speeds.** (Corrected, see 1a.) v = 0 is NOT in T: R < S just after. T is
nonempty by a small v > 0 (J5), and the partition runs on (0, vmax]. v = vmax has R'^2 = 9/S >
4/S (program): FAST_s at t = 0. So T and F
are the v-sections of {TURN_s} and {FAST_s}.

**Partition.** T and F are open, disjoint (step 1), nonempty, in the connected
[0, vmax]. So the complement C = [0, vmax] minus (T union F) is nonempty. By step 3
C is exactly the unresolved-forever speeds. By H16(c), C has one point. Call it
v*. Then [0, vmax] minus {v*} = [0, v*) union (v*, vmax], two connected sets, each
covered by the disjoint open sets T, F. The first contains 0 in T, the second
vmax in F. So T = [0, v*), F = (v*, vmax]. This is (iv) and (v).

**Closed certificates.** TURN_s implies TURN. If TURN(x) held with v >= v*, then
v = v* is excluded by step 2, and v > v* means FAST_s(x); step 1 then
contradicts TURN(x). So TURN(x) forces v < v*, i.e. T = TURN-set. The same for
FAST. This gives (i) and (ii) with the closed certificates and Delta = v - v*.

## 6. Do the searches halt? (the part that is not in Theorem A)

Let x be rational data in K. Run a validated integrator on the orbit. After each
refinement, test the strict inequalities of TURN_s and FAST_s at the enclosure's
times, using exact rational interval arithmetic.

- **Soundness** (no hypothesis): an enclosure that proves the strict certificate
  proves TURN(x) or FAST(x) (a strict certificate implies the closed one). By
  step 1 at most one of the two is ever found.
- **Completeness off Sigma** (J3, and J1): if x is not in Sigma, then TURN_s(x)
  or FAST_s(x) holds at some finite t (steps 3, 4). On the compact stretch
  [0, t] the strict inequalities have positive margin, the orbit is away from
  collision (H16(a) family), so enough precision proves one. The search halts.
  This is a7 reading (b), conditional on validated-enclosure convergence.
  The two searches are run in parallel.
- **On Sigma** neither certificate exists (step 2). So the search never halts.

Hence the picture of the lemma: **off Sigma, the first of the two searches to halt
names the sign of Delta. On Sigma both run forever.** The converse does not hold
in practice: "has not halted after N steps" is not evidence for Delta = 0, because
the halting time grows without a bound as x approaches Sigma (the margins shrink).
The set where the searches take longer than N is a shrinking neighbourhood of Sigma.
No bound on that time is shown here (no cost bound, as in a7).

## 7. What changed against the lemma as stated

| Point in the statement | Verdict |
| --- | --- |
| (i), (ii): sign iff satisfiable | True, with the closed certificates. Proof goes through strict ones (open sets). Needs H16(a+) (slack) in place of H16(b). |
| (iii): neither satisfiable at Delta = 0 | True, and it is immediate from the definition of unresolved forever. H16(d) is not needed. (b) and (d) are not used. |
| "Two open semi-decisions decide every x off Sigma" | True as existence. As an algorithm it needs J3 (validated enclosures converge). |
| "Sigma is exactly where both run forever" | True. But a run that has not halted is not a test of Sigma. |
| H16(c) | Used, once, to get a single point of C. |
| H16(e) continuity and (f) Lipschitz | Not used. |

## 8. Sorries (program, `--sorries`)

`uv run totum three_bodies/leaves/r2-g5-p2-open-searches-halt-off-sigma.totum.py`:
7 theorems, 4 checked (4 under given assumptions), 3 resting on sorry:

- H16(a+): strict slack of the family bounds on an unresolved ascent;
- J1: continuous dependence of a finite-time noncollision orbit on (d, v);
- J3: convergence of validated enclosures (a7, reading b).

Not run: ruff, pytest, `general_theorem.totum.py --sorries` (the task says not to).

## 9. What is left

1. Review of H16 (note 16), with the slack form (a+) and the closed family of
   noncollision inner states. H16(c) is the load-bearing hypothesis.
2. Cost: a bound on the time to halt as a function of the distance from Sigma
   (a Lipschitz bound on v* from H16(f) gives only the margin, not the time).
3. Sigma itself: not decided here. Everything after this concerns only Sigma.
