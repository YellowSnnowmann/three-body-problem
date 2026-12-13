# b4-o-oscillatory-cycle-rational-entry: the exact-entry step for O1-O3

Group o-oscillatory, lemma **b4-o-oscillatory-cycle-rational-entry**. It serves nodes
O1, O2, O3 of `LEAF_B.md` (the "exact start and infinite itinerary" step of the O
group). Status: **reduced**, with the assembly proved and one sub-claim refuted. The
lemma as stated is **not** proved and **not** refuted; the one open core is named in
section 6. The program `b4-o-oscillatory-cycle-rational-entry.chem.py` holds the exact
arithmetic of sections 3, 4 and 2. `uv run chemlean` on it reports
`ok (7 theorems; resting 7 on assumptions)` and `--sorries` prints nothing: the program
holds no `sorry`. It proves no dynamics.

Residual IDs covered (inventory group o-oscillatory): **r1**, **r2**, **r13**, **r21**,
**r22**, **r44** (the coverage list of `B-NONH-AUDIT.md` section 9).

## Sources and joins

| Source | Status |
| --- | --- |
| `r2-g8-o-finite-cycle-rule.md` | **read, whole.** Used: the rule (N1)-(N5), Theorem 1 and its items 1-6, Propositions 2-3, the binding-contraction route (section 6). Proofs not rechecked. |
| `r2-g8-o-rational-start-in-N.md` | **read, whole.** Used: Theorem 1 (a growth rule set with FIN, MEAS, INJ is null), Corollary 1.1 (no interior), and section 6 (iii), (iv). |
| `o1-rational-peak-obstruction.md` | **read, whole.** Used: Claim 1 (`abs(D-R) <= r < a`), Theorem A (trichotomy), Lemma B (peaks and limsup). |
| `o2-visit-peak-time-lower-bound.md` | **read, whole.** Used: the two-sided visit-duration bounds. |
| `o7-rational-start-on-the-infinite-orbit.md` | **read, whole.** Used: the corrected questions Q-O and Q-Omega, Lemma 1 (measure is blind to rational points), Lemma 2 (membership is Pi-2), the three reduced statements W1-W3. |
| `b4-o-oscillatory-cycle-calculus.md` | **read, whole.** Used: the visit estimate (2), the peak/binding sandwich, the non-Zeno time estimate. |
| `a1-sqrt-independence.md`, `a6-parametric-family-qe.md`, `a7-section-propagation.md` | **read, headers and statements.** Used: the independence of square roots (a1), the QE for a semialgebraic membership (a6), and the validated-flow route and its named sorry `validated_enclosure_converges` (a7). Not re-proved. |
| `a2-radical-sign-sound.md`, `a3-multiquad-reduction.md`, `a4-sign-tower.md` | **not opened.** Named by the README/ROUND2 index only, as the sign tower for multiquadratic numbers. Nothing here rests on them beyond "the sign test a1 starts is finished there". |
| Note 143 (`143-b-infinite-matches.md`) | **read, whole.** Used: hypotheses and conclusion of section 1, the box recursion of sections 3-4, the diagonal limit, and the closing paragraphs of sections 6-7 ("does not place a fraction on the infinite orbit"; "the new infinite orbit need not be that orbit"). |
| Note 182 (`182-b-small-spin-transition.md`) | **read, whole.** Used in section 5: its threshold `R^(-1/2-delta)`, the ineffectiveness of its `delta`, and its section 3 remark that it does not cover the exactly circular parabolic end. |
| Note 41 (`41-b-matched-limits.md`) sections 1, 3 | **read** (through o1, o2, the cycle calculus). Used: the visit definition and the smallness `H^2/S + C/S^2 < 1/2`. Not reopened. |
| Chazy, Alekseev, Sitnikov, Moser | **quoted from memory, not read** (through o3). Nothing here rests on them. |

Joins no program checks, named:

* **J-assembly.** Theorem 1 of `r2-g8-o-finite-cycle-rule` (its items 1-6), read and
  applied. The proof is that leaf's; it is not re-derived here.
* **J-force / H / J-pi / J-flow / CS.** The joins of `r2-g8-o-finite-cycle-rule`: the
  visit estimate on `R''` (note 41 section 1), the constant carrying, the flow group law,
  and the checker soundness. All are that leaf's, taken as its hypotheses.
* **J-null.** Theorem 1 of `r2-g8-o-rational-start-in-N` (FIN, MEAS, INJ give
  `mu(N) = 0`). Read, not re-proved.
* **J-level.** Items 3 and 4 of the program plus a1. That the sign test at the
  multiquadratic level is decidable is a1's independence (read) plus the finished sign
  tower a2-a4 (named, not opened).
* **J-182.** Note 182, read. Section 5 uses only its statement and its own ineffectiveness.
* A float run is used nowhere. All constants are rational.

## 1. The lemma, made precise

Fix rational masses, `G`, and `d > 0`. Let `X = Q^n` be the exact rational starts
(positions and velocities), centre of mass at rest. Write `phi_t` for the three-body flow,
defined while every gap is positive. For a start `x` let `E(x)` be its energy and `L(x)`
its angular momentum.

Define `Osc(x)`: all three gaps are at least `d` for all `t >= 0`, the diameter has
`limsup` infinity, and the orbit returns to the section `{R = S1}` infinitely often
(this is the O branch of `LEAF_B.md`; o7 section 2). The questions are

* **Q-O.** Is there `x0` in `X` with `Osc(x0)`? (o7; residuals r1, r44.)
* **Q-Omega.** Is there a note-143 prescription `P` and `x0` in `X` with `x0` in
  `Omega(P)`? (o7; the task's phrasing.)

O1, O2, O3 need Q-O. The task's lemma asks for the *certificate* of one such `x0`. The
repo's finite form of a certificate is the **first-return rule** `Rl` of
`r2-g8-o-finite-cycle-rule` section 2: a quadruple `(x0, S1, d, lambda, T0)` together with
a set `N` in the section and finite certificates that (N1)-(N5) hold, where (N2') is
enforced (`tau` is the first return to `N`). Made precise:

> **(E)** Exhibit exact rational `x0`, rational `S1 >= 1`, `d > 0`, `lambda > 1`, `T0 >= 3/2`,
> a set `N` in the section `{R = S1, R' > 0}` defined by rational polynomial inequalities,
> and finite rational certificates proving (N1)-(N5) **of the first-return form** and the
> entry `x0 in N` (or `phi_{t*}(x0) in N` at an exactly certified `t* >= 0`).

(E) implies Q-O by `r2-g8-o-finite-cycle-rule` Theorem 1, and gives O1, O2 and O3 with
explicit witnesses (section 4). The task is (E). The rest of this file decides what part of
(E) is available and what is not.

## 2. Corrections to the task statement

**(C1) The level is `x0`'s own; W2 is dissolved.** The task says "prove the required
rational level or an exact level equality, not merely density". In the finite-certificate
form (E) there is no externally prescribed level to hit: the level is `(E(x0), L(x0))` by
construction. The rule's inequalities are evaluated *at `x0`'s own level*, and `N` sits
inside that level set. So residual r2 (W2, "a rational level") is not an obstruction here:
it was an obstruction only for the older phrasing that aimed at note 143's fixed rational
level. What remains, the sign test `x0 in N`, is arithmetic at `x0`'s own level, and
section 3 shows it is finite.

**(C2) The boxes cannot be full dimensional (refuted sub-claim).** The task's strategy
says "a finite collection of rational boxes proves the real-state implications (N1)-(N5)".
Read as nondegenerate boxes, this is **false**. By J-null (`r2-g8-o-rational-start-in-N`
Theorem 1, on FIN, MEAS, INJ) a growth rule set `N` is null in the flux measure of the
section; a nondegenerate box has positive flux measure (J-meas there); a finite union of
such boxes has positive measure. Hence

> **No certificate for (N1)-(N5) can take `N` to be a finite union of full-dimensional
> boxes.** `N` is contained in finitely many semialgebraic pieces of codimension at least
> one (level and binding equalities), or the certificate uses one-sided flow images.

The counting step is program item 5. This is the correction the task needs: the "boxes" of
the strategy are the *enclosures* that verify inclusions on `N`, not `N` itself, and `N`
lives on lower-dimensional strata. It matches the repo's own correction list (CONTINUE.md).
It does not refute (E): (E) is silent on the dimension of `N`.

**(C3) First return is required.** The task says "first-return rule set", correctly. The
nullness of C2 uses INJ, and INJ holds only when `tau` is the first return
(`r2-g8-o-rational-start-in-N` section 5). So (E) must state (N2') and the certificate must
prove it. Without it the bookkeeping example of that leaf satisfies (N3) and fails INJ.

## 3. The level of a rational start (Lemma L)

**Lemma L.** Let `x0` be an exact rational state. Then

1. `L(x0)` is rational;
2. `E(x0)` lies in the multiquadratic field `Q(root(s_1), ..., root(s_k))`, `k <= 3`, with
   `s_i` the square-free parts of the pairwise squared distances; in particular `E(x0)` is
   not rational in general;
3. the test "`x0 in N`" for `N` defined by rational polynomial inequalities at the level
   `(E(x0), L(x0))` is a finite sign test of numbers of `Q(root(s_1), ..., root(s_k))`, and
   is decidable.

*Proof.* (1) `L = sum_i m_i (x_i v_i^y - y_i v_i^x)` is a bilinear form in rational data,
hence rational; the two-coordinate identity `x v_y - y v_x = (p_1 q_2 - p_2 q_1)/(q_1 q_2)`
for `x = p_1/q_1`, `y = p_2/q_1`, `v_x = q_2' / ...` is program item 3. (2) Write each
pair distance `r_ij = |q_i - q_j| = root(q_ij)` with `q_ij` a positive rational (a sum of
squares of rationals). The kinetic term is rational and the potential term is
`sum G m_i m_j / r_ij = sum (G m_i m_j / q_ij) root(q_ij)`, a rational combination of the
roots `root(q_ij)`: program item 4, with the cleared form `(1/r)^2 = 1/q` in item 4's
second theorem. Distinct square-free parts are linearly independent over `Q` (a1), so
equality with a rational value holds only under a Diophantine condition; generically `E` is
irrational. (3) A polynomial with coefficients in the multiquadratic field, evaluated at
rational coordinates, is a finite `Q`-combination of `root(s_i)` products; its sign is
decided by the sign tower whose base is a1 (a2-a4, named not opened). The membership
`x0 in N` is a finite conjunction of such signs. QED

*Remark.* Lemma L is exactly the "work over the actual multiquadratic field" step of the
task, and it is the *only* arithmetic the entry test needs. It removes W2 (C1) and reduces
the "exact test" of the task to a1-a4.

## 4. Assembly: a rule and rational entry give O1, O2, O3 (Theorem A)

**Theorem A.** Assume (E) of section 1: a first-return rule `Rl` with (N1)-(N5), H,
`lambda > 1`, `T0 >= 3/2`, and entry `x0 in N`. Then for the orbit of `x0`:

1. **(O1, returns)** there are times `s_0 < s_1 < ... -> infinity` with `R = S1` at each,
   so the section is returned to infinitely often, and every gap is `>= d` for all
   `t >= 0`;
2. **(O2, divergent peaks)** there are turn times `p_j -> infinity` with peak radii
   `M_j >= S1 (1 + j (lambda - 1))` and diameter peaks
   `D(p_j) >= M_j - a >= L_j`, where
   `L_j = S1 (1 + j (lambda - 1)) - a`;
   `L_j -> infinity` for every target `B`, with the index
   `j >= (B + a) / (S1 (lambda - 1))`;
3. **(O3, transitions)** the itinerary of `x0` is the `F`-orbit `x0, F x0, F^2 x0, ...`;
   each leg is a visit with fixed strictly nearest pair and all gaps `>= d`, and each trip
   `F` returns to `N` with the same clearance `d`; a change of nearest pair is carried by
   the reparametrisation of each leg (only one leg needs a fixed pair, `r2-g8-o-finite-cycle-rule`
   section 7);
4. **(effective)** `t_k = t* + sum_{i<k} tau_i` satisfies
   `t_k >= t* + (s/2)(k^2 - k) - c k` with `s = (3/2) S1 (lambda - 1)` and `c = 5 S1^2`,
   so `t_k -> infinity` (no Zeno).

*Proof.* Items 1-3 are `r2-g8-o-finite-cycle-rule` Theorem 1 items 1-5 and 6, read and
applied to `x0`; O1 is its item 3, O2 its items 4-5, O3 its items 2 and 6 (the clearance on
every trip is (N2), and section 7 of that leaf states that only one leg needs a fixed
strictly nearest pair). The explicit form of `L_j` is item 1 of the program:
`S1 >= 1`, `lambda > 1`, `a >= 0` and `S1 (lambda - 1) j >= B + a` give
`S1 (1 + (lambda - 1) j) - a > B`, so `L_j` passes any target. The explicit form of `t_k`
is item 2 of the program: `s > 0`, `c >= 0`, `k >= 1` and `s (k - 1) >= 2 (c + 1)` give
`(s/2)(k^2 - k) - c k >= k`. QED

Theorem A is the *positive content* of the lemma: it turns the task's "output return times
`t_j` and rational peak bounds `L_j`" into two exact inequalities, both checked. What it
does **not** do is produce `x0` or `N`.

## 5. Note 182 read: what it excludes, and why it is not a computable test

Note 182 (read in full) improves note 178 away from the pole. Take a fixed pair with any
positive rational masses and replace the required eccentricity lower bound `eta` at a
record crossing by `R^(-1/2-delta)`, `delta in (0, 1/2)`. Then algebraic starts of bounded
degree and polynomial height whose limiting binary is near circular (transverse spin
`H < s^(1+gamma)`) cannot be the crossing record. The hypotheses (note 182 sections 1, 4):
fixed masses; in space `|Proj e| >= eta`; the family of note 180; the reconstruction of
note 178 / note 132 in the plane; bounded outer angular momentum (removed in section 4).

**Proposition N.** Note 182 yields no finite entry test for `x0`.

*Proof.* (i) Its conclusion is an **exclusion**: it says such a start is not a record. It
never admits a start, so it cannot certify `x0 in N`. (ii) Its `delta` is **ineffective**
(note 182, section 1: "The value of `delta` is ineffective and may depend on the height and
degree bounds"). A finite certificate must be effective (T2, T3 of `LEAF_B.md`; the
effective-threshold obligation). An ineffective threshold is not a decision procedure.
(iii) It does not cover the exactly circular parabolic regime (note 182, section 3: "The
new threshold still does not cover that regime"). QED

So the task's either/or is answered: the **first** branch (verify note 182 hypotheses to
exclude the near-circular algebraic subset) gives only an ineffective exclusion, not a test;
the **second** branch (computable exact rational crossing enclosures for `x0`) is exactly
the validated-flow route, i.e. a7's `validated_enclosure_converges`, which is a named open
sorry, plus the checker soundness CS. Neither is available. This confirms
`r2-g8-o-rational-start-in-N` section 6 (iv): nothing in (N1)-(N5) forces the limiting
binary near circular, so note 182 is silent on generic membership. Residual r21 (note-182
approximations) is closed as a *negative* result: note 182 cannot appear in the certificate.

## 6. What is open, precisely (the remainder of (E))

* **r1 / r44 (rational `x0` in `Osc`, i.e. in `Omega(P)`).** OPEN. Exhibit one rational
  `x0` and a first-return rule `N` with `x0 in N` and (N1)-(N5). No rational start is
  decided anywhere in the repo (o7; `r2-g8-o-rational-start-in-N` section 6). This is the
  single open core of (E). It is not refuted: by o7 Lemma 1, measure and dimension arguments
  (including the nullness of C2) cannot separate `Q^n` from a null set, so no obstruction
  from C2 or J-null is available.
* **r2 (W2 rational level).** DISSOLVED by C1 and Lemma L: the level is `x0`'s own, in the
  multiquadratic field, and the sign test is finite. Not an obstruction in form (E).
* **r13 (note 143).** READ and confirmed against the whole note: note 143 gives, for every
  finite prefix, a real orbit (and rational approximants of it), but "does not place a
  fraction on the infinite orbit", and its orbit is one element of a set, not a point. So it
  supplies neither r44 nor the uniqueness W1 of o7. Nothing here rests on it beyond the
  hypothesis list of its section 1.
* **r21 (note 182 ineffectiveness).** CLOSED as a negative result, Proposition N.
* **r22 (computable peak sequence).** GIVEN (E), supplied by Theorem A item 2 / program
  item 1: the computable witness is `L_j = S1 (1 + j (lambda - 1)) - a`. Conditional only
  on r44.
* **Interface to H (kept out).** H supplies the visit estimate on each leg (the read join
  **H** = note 41 section 1). Nothing here depends on the H subtree beyond that join; the
  H fleet owns H1-H7 and H771-H774.

The exact remaining statement, for the H/other fleets: **(E) minus (N1)-(N5) soundness is
r44**: one rational `x0` with a first-return null semialgebraic invariant set carrying a
binding contraction of ratio `mu > 4/3`.

## 7. What is shown, and what is not

Shown:

* Theorem A (O1, O2, O3 from (E)), with the explicit return-time lower bound and rational
  peak bounds `L_j` (section 4; program items 1-2).
* Lemma L: `L(x0) in Q`, `E(x0)` in a multiquadratic field, and the entry test is a finite
  sign test (section 3; program items 3-4).
* Correction C2, with proof from J-null: no full-dimensional box certificate (program
  item 5), and correction C1 (W2 dissolved).
* Proposition N: note 182 gives no computable entry test (section 5).

Not shown:

* That any rational `x0` lies in `Osc` or in `Omega(P)` (r44, r1). Open, repo-wide.
* The checker soundness CS, the visit estimate H as a proof (read join), and a7's
  `validated_enclosure_converges`. All are other leaves'.
* Existence of `N` for a given `x0`, even lower-dimensional. Open.

`--sorries` on the program lists nothing (no `sorry`). `--sorries` on
`general_theorem.chem.py` is unchanged and was not run here (the task defers full checks).

## 8. Status

**reduced.** The lemma is cut into: the assembly (Theorem A, proved conditional on the rule
of `r2-g8-o-finite-cycle-rule`), the level arithmetic (Lemma L, proved), two corrections
(C1, C2, the second a refutation of the full-dimensional-box reading), the note-182
negative result (Proposition N, proved), and the one open core r44 (a rational start with a
first-return contracting rule set, or a proof none exists). Because r44 is open, the lemma
is not proved; because no obstruction excludes r44 (o7 Lemma 1, J-null on a null set), it is
not refuted. `strict_closed = false`: there is an open reduction (r44) and read-only joins
(J-assembly, J-force/H, J-null, J-182).
