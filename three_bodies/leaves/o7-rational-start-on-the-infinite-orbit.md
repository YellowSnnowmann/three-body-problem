# O3 leaf: a rational start on the infinite orbit

Lemma o7-rational-start-on-the-infinite-orbit. Serves node O3 of `LEAF_B.md` (kind: new-math).
Status: **reduced, and the statement is corrected.** Not proved, not refuted. The open core is
named in section 6. The program `o7-rational-start-on-the-infinite-orbit.chem.py` holds only the
arithmetic piece of section 5. `uv run chemlean` on it reports "not finished" with one named
sorry (integrality of a whole number). It is not a proof of anything about the orbit.

## Joins made by reading, and sources

* J1. **Note 143, read whole** (in `three_bodies/notes/`). I use: the hypotheses of section 1; the
  fixed point and diagonal limit of sections 3, 4 and 7; the last paragraph of section 7 ("does
  not place a fraction on the infinite orbit"); the last paragraph of section 6 ("the new infinite
  orbit need not be that orbit"). Their proofs are note 143's, not rechecked.
* J2. `LEAF_B.md`, T3 row and O3 row. **Read.**
* J3. `r7-soft-exclusion-impossible.md`, sections 1 and 2. **Read** (the statement 2 there, that
  rational data do not give rational E, is used here). The null-set lemma is reproved in section 3
  in one line, so nothing rests on r7.
* J4. Note 182. **Not read** in this leaf. The task text says its intro and section 1 give an
  exponent `R^(-1/2-delta)` that is ineffective. I take that as a quote. Nothing rests on it.
  Section 5 gives a different, self-contained test.
* J5. Chazy and Alekseev on the measure of the oscillatory set. **Named only, not read.** Nothing
  rests on them.
* J6. Hand joins in sections 2 to 5 are marked "(hand)". No program checks them.
* A float run is used nowhere.

## 1. What is wrong with the statement as given

The task says: let (E, L, masses, d, S) be rational, and find a rational start x0 with that E and
L whose forward orbit is the orbit of note 143. Three things are off.

1. **Rational data do not give rational E.** A start of `what_is_left_is_open` is rational
   positions and velocities. Then E contains `1/|q_ij|` with `|q_ij|` the square root of a
   rational, so E lies in a multiquadratic field of degree at most 8 over Q (three independent
   square roots). E is rational only if a Diophantine condition holds. Note 143 section 7 itself
   says of its rational approximants: "The energy of the fractions can vary." So even for a
   **finite prefix**, note 143 gives no rational start at a given rational E. The statement asks
   for more than the note supplies at every finite stage. (hand, J1)
2. **"The orbit of note 143" is not one orbit.** Note 143 proves that for each choice of
   tolerances and targets a real orbit exists. The recursion chooses integers `m_i` and boxes,
   and the diagonal limit is taken along a subsequence. Uniqueness of the limit for a given
   choice is **not** proved there. So "the" orbit is an element of a set Omega, not a point.
3. **The level is not free.** Note 143 works at one fixed (E, L). A rational start has its own
   E(x0), L(x0). The hypotheses of section 1 (strict clearance, transverse passages, nonzero
   derivative) are open at each stage, but infinitely many of them are needed. Nothing in the note
   says they hold for a whole interval of levels.

## 2. The corrected statement

Fix rational masses, G, d, S. Let X = Q^n be the rational starts (positions and velocities).

* `Osc(x)` for x in X: all gaps are at least d for all t >= 0, the diameter has limsup infinity,
  and the orbit returns to the section S infinitely often. This is the O branch of `LEAF_B.md`.
* For a prescription P = (edges p_i, q_i, passages, tolerances eps_i -> 0, targets) of note 143
  section 1, `Omega(P)` is the set of real starts, at the level (E, L) of P, that follow it. Let
  `U_k(P)` be the set of starts that follow the first k trips within tolerance. Then
  `Omega(P)` is the intersection of the `U_k(P)`.

**Q-O (the corrected question).** Is there x0 in X with `Osc(x0)`?
**Q-Omega (the question as posed, weakened to rational data).** Is there a prescription P that
satisfies note 143 and an x0 in X with x0 in `Omega(P)`?

Q-Omega yes implies Q-O yes (Omega(P) is inside Osc: unbounded diameter by the maxima exceeding
the targets, returns to S by section 1). The converse is not claimed. Q-O is what O1 to O3 need.
Q-Omega is only one way to get it. Neither is answered here.

If Q-O has the answer **no**, the O branch is empty on rational input and needs no certificate,
but a proof of that is a statement about every rational orbit and is as hard as T3. If **yes**,
a certificate of infinitely many returns is still needed (section 4).

## 3. Part (a): measure and dimension cannot decide it (proved)

**Lemma 1.** Whether a set K in R^n meets Q^n is not determined by the Lebesgue measure or the
Hausdorff dimension of K.

*Proof.* Take K a compact null set (a Cantor set) that contains the point 0 of Q^n. Its translate
`K + t` for t in R^n has the same measure and dimension. `K + t` meets Q^n exactly when `t` lies in `Q^n - K`, a
countable union of translates of K, hence a null set (a countable union of null sets is null:
cover the n-th by measure eps / 2^n). So for almost every t the translate misses Q^n, while for
t = 0 it meets Q^n. All translates have the same measure and dimension. ∎

This is the content of `LEAF_B.md` T3 ("exceptional sets of zero measure can contain every
rational point"). So (a) can give neither an inclusion nor an exclusion. It can only say that the
**real** Omega is non-empty (note 143) and probably null. I did not prove null: that is the
Chazy and Alekseev question of J5, not read.

## 4. What a rational point in Omega would need

Fix a rational x0 and a prescription P.

**Lemma 2 (complexity of membership, hand).** Suppose each `U_k(P)` is open and its membership
can be decided by a finite exact computation (validated integration to the k-th trip, as in
a7). Then "x0 is in `Omega(P)`" is a countable intersection of semi-decidable conditions: it is
**Pi-2 over x0**, not semi-decidable. A finite computation can confirm any one trip. It cannot
confirm all trips. (If the tolerances are closed, then it is co-semi-decidable instead.)

*Proof.* "x0 in U_k" is semi-decided by running to the end of trip k, as in the leaf a7 and
`s2-validated-segment-floor`. The conjunction over all k is a universal statement over
semi-decidable ones. ∎ (hand: the decidability of each U_k is the unproved a7 statement.)

*Consequence.* Even if Omega(P) contains a rational x0, no enumeration of rational starts and
finite integrations finds a **certificate** for it. A proof that x0 is in Omega must use a
structure that covers all trips at once: an invariant set (`t1-invariant-set-induction`), or a
renormalising symmetry such as the isometry in note 143 section 6, or a closed form. Note 143
section 6 gives such a symmetry only for the cycle up to isometry, where the heights are *not*
constant (bindings tend to zero), so it is not a fixed point of a single map.

**Lemma 3 (the nested box recursion cannot be aimed, hand).** Note 143's recursion chooses the
trial bindings from the **inside**: each `beta_i` lies in an interval `I_i` chosen after the
previous box. The limit is an output of the fixed point. To aim at a given rational x0 one would
need to choose boxes around x0. But the recursion defines the boxes by the passage maps, which
depend on the unknown tail. So the construction in (c) ("choose the boxes to contain a rational
point at every stage and let the points converge to a rational limit") is circular: it asks that
the limit be a prescribed number, but the recursion produces the limit by compactness only.
This is not an impossibility proof. It says that section 4's method does not extend, and a new
argument is needed. (hand, from J1)

## 5. Part (b): an arithmetic test that is correct but does not close it

Note 143 section 7 gives, for every k, a rational start `x_k` that follows the first k trips
within tolerance. Let `x*` be a real point of Omega(P) that the limit gives. **Only if the limit point is unique
(W1 below, not shown)** does x_k tend to x*. Without uniqueness the x_k have limit points in
Omega(P), and the argument below is about those limit points.

**Lemma 4 (denominators, program part).** Let a/b and p/q be rationals, b and q positive, and
a/b different from p/q. Then `|a/b - p/q| >= 1/(b q)`.

*Proof.* `a q - b p` is a nonzero whole number, so its absolute value is at least 1 (this is
the named sorry `nonzero_integer_is_at_least_one`). Divide by b q. The program shows the cleared
form: if `(a q - b p)^2 >= 1` then `((a/b - p/q) (b q))^2 >= 1`. ∎ (the integrality join is not
in the program)

For vectors in Q^n use a common denominator for each side and apply Lemma 4 to a coordinate where
they differ.

**Corollary 5 (a sufficient test for irrationality, hand).** Suppose x* is in Omega(P), and there
are rationals `x_k` with common denominators `q_k` tending to infinity, `x_k != x*` for infinitely
many k, and `|x* - x_k| < 1/(c q_k)` for every c and all large k, in some coordinate. Then x* is
not rational. *Proof.* If x* had denominator b, Lemma 4 gives `|x* - x_k| >= 1/(b q_k)` for each k
with `x_k` different from x*. For large k this contradicts the assumption. ∎

This is the classical Liouville argument. It has two limits.

* It excludes only **one point**, x*, and only when the approximation rate is known. It says
  nothing about the rest of Omega(P), nor about other prescriptions.
* The rate needed is a rational approximation of **the unknown x\*** with controlled denominator.
  Note 143 gives no bound on `q_k`: the precision "can grow with the prefix". So Corollary 5 does
  not apply to the construction as it stands.

**Transfer of the note 182 style (not done).** The task suggests an algebraic-approximation
exclusion in the style of note 182. I did not read note 182 (J4). An argument of this kind would
have to show that a rational (or algebraic of height at most H) start cannot stay in all boxes
`B_k`. By Lemma 4 the only lever is a lower bound for the distance from a fixed rational to a box
**boundary**, which is irrelevant: a fixed x0 lies *inside* every box if it lies in the limit
set. A Liouville exclusion therefore needs the limit point to be approximable much better than
its own denominator, which is a transcendence-type input about x*. I know no way to supply it.
So (b) in this form is **not available**, not shown to be false.

## 6. Reduction: strictly smaller open statements

The statement splits into three, each precise.

* **W1 (uniqueness and countability of the fibre).** For a prescription P, show the map from
  admissible integer sequences `(m_i)` to points of Omega(P) is well defined and injective, with
  Omega(P) of cardinality continuum. Needs: the intervals `I_i(m)` for different m disjoint, and a
  contraction of the unstable directions. Hand sketch only. This shows rational points are rare
  among Omega but cannot decide.
* **W2 (a rational level).** Show a rational x0 with E(x0), L(x0) exactly equal to a level at
  which a prescription P exists, or show P survives on an interval of levels. Without this, the
  rational start is on a different level from every constructed orbit, so Q-Omega fails
  trivially (not by an arithmetic obstruction). Item 1 and item 3 of section 1 make this the first thing
  to settle.
* **W3 (a certificate).** For a rational x0 in `Osc`, give a finite invariant set that proves
  every trip (Lemma 2). A rule giving such a set for **some** rational x0 is exactly what
  `t1-invariant-set-induction` asks for. W3 is O1 itself, and it is still open.

Of the three, W2 is the only one I see a plan for: shrink the question to a variety statement.
Write `r_ij = |q_i - q_j|` as extra variables with `r_ij^2` equal to a rational quadratic, so the
rational starts with given E lie on the rational points of a variety V_e over Q. Whether `V_e(Q)`
is dense in `V_e(R)` is a rational-points question (weak approximation), not shown here.

## 7. Verdict on the three routes of the task

* **(a) Measure or dimension count: no.** It cannot give an inclusion or exclusion (Lemma 1).
* **(b) Arithmetic obstruction: not available.** Corollary 5 is correct but needs a rate that
  note 143 does not give. A true exclusion would need a transcendence-type fact about x* that is
  unknown. Not shown false, either: a rational point may lie in Omega.
* **(c) Rational points at every stage converging to a rational limit: circular as stated**
  (Lemma 3). The only usable form is "choose the rational point first, then show that it follows
  the itinerary", which is the certificate problem W3.

The statement is not proved and not refuted. The question O3 asks, "identify the prescribed
rational start", **has no answer in the repository**, and the three smaller statements above are
its precise remainder.

## 8. What is shown, and what is not

Shown (by hand, joins marked): Q-Omega and Q-O are the right questions, and the one in the task
(rational E and L) asks for more than note 143 gives even for a finite prefix; measure and
dimension are blind to rational points (Lemma 1); membership of a rational start in Omega is
Pi-2, so a certificate needs an invariant (Lemma 2); the boxes cannot be aimed (Lemma 3); the
Liouville test with its denominator bound (Lemma 4, Corollary 5).

Not shown: that Omega(P) is null, that it is a single point per integer sequence, that any
rational start lies in it or in Osc, that the hypotheses of note 143 persist off the level.
Sorries listed by `--sorries` on the program: `nonzero_integer_is_at_least_one` (textbook).
`--sorries` on `general_theorem.chem.py` was not run (deferred by the task).
