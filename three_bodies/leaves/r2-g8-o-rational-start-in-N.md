# R2 leaf: can a rational start enter the set N of a finite cycle rule

Lemma r2-g8-o-rational-start-in-N. Serves g8-o (kind: impossibility). Status:
**proved-conditional, and the answer is (b), in a stronger form than asked.**
Option (a) is false for every rule set N that meets three hypotheses (INJ,
MEAS, FIN, section 2). Under them N has Lebesgue measure zero in the
section, so it has empty interior and contains no open set of starts, not
only for horseshoe-type N. Section 6 says what is and is not decided for a
rational start. The program `r2-g8-o-rational-start-in-N.chem.py` checks
the two counting steps and lists three named `sorry`s.

## Sources and joins

| Source | Status |
| --- | --- |
| [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) | **read**. Used: the rule (N1) to (N5), Theorem 1, Proposition 3. Proofs not rechecked. |
| [o1-rational-peak-obstruction](o1-rational-peak-obstruction.md) | **read** (setting and claims). Used: trichotomy, Claim 1. Not rechecked. |
| [o3-sitnikov-prototype-model](o3-sitnikov-prototype-model.md) | **read** section 5 item 7 and the dimension count (section 5 item 3). |
| [r2-g8-o-sitnikov-statement](r2-g8-o-sitnikov-statement.md) | **read** part (Q3, Q4). Used: the symbol is an integer part, no upper bound on symbols. |
| [r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) | **read**. Used: Lemmas 1, 2, the second form (class with structure). |
| [m0-recurrence-excludes-nothing](m0-recurrence-excludes-nothing.md) | **not reopened.** Cited by the task. Nothing here rests on it. |
| Note 143, sections 1 to 7 | **read**. Section 2 (the section form is nondegenerate, passage maps preserve it) is used in J-meas. Its construction is read for openness in section 4. |
| Note 182, sections 1 to 3 | **read**, not rechecked. Used in section 6 only. |
| Chazy, Sitnikov, Alekseev (oscillatory motions have measure zero) | **quoted from memory, not read.** Mentioned in section 7 as a sanity check. Nothing rests on it. |
| `a4-sign-tower`, `a5-kepler-state-table`, `a1` | named from the README index only. **Not reopened.** Section 6 uses only what the index says. |

Hand joins (no program checks them):

* **J-meas.** (i) Fix E, L, remove rotation. The section
  `Sigma = {R = S1, R' > 0}` in the shell is a C^1 manifold. In the
  planar case it has dimension 4 (o3 count, J4 there). It carries the flux
  measure `mu = i_X(Liouville)`, which is the volume form of the section
  form of note 143 section 2. (ii) A map `phi_tau(y)(y)` between sections
  with a C^1 time function `tau` preserves `mu` where it is injective
  (note 143 section 2, "event-time variations only add flow vectors"). Not
  rechecked. (iii) The peak M is a measurable function on N (implicit
  function theorem at the transversal turn). Program name:
  `peak_is_measurable`, `the_flux_measure_is_finite_and_preserved`.
* **J-flow.** Group law of the flow, and "all gaps `>= d` on a bounded
  interval continues". As in the finite cycle rule.
* **J-fub.** A C^1 map between manifolds of the same dimension sends null
  sets to null sets. Standard (Sard-type). Used in section 4.

No float run is used. All constants are rational.

## 1. What the task gets wrong, or leaves open

* **The task calls the set N a "Cantor set of horseshoe type" and asks for
  `r2-g8-o-autonomous-shift`.** There is no such leaf in this repo. The
  nearest are o3 section 5 and `r2-g8-o-sitnikov-statement`. Nothing in
  this file depends on the shift. The result below holds for **every** N
  that satisfies the rule's (N1) to (N5) plus INJ, MEAS and FIN, whether it
  is a Cantor set or not. A horseshoe-type N is one case.
* **Closed is not compact.** By P1 of the finite cycle rule N cannot be
  compact. So "nonempty interior" cannot be excluded by compactness. The
  argument below uses finite measure, which is a different thing: N is
  bounded in the section variables (gaps `>= d`), though peaks in time are
  unbounded.
* **"The finite passage maps an open set into N" is two statements.**
  (i) N has an interior. (ii) The entry map `y0 -> phi_t*(y0)` is a
  submersion at the starts. Section 4 shows (i) fails, and then the set of
  starts whose orbit enters N is null in the shell. So (ii) is moot.
* **Rational data and the (E,L) section.** A rational start has energy in a
  field of square roots, so a shell with given rational `(E,L)` may hold
  few or no rational starts (r7 section 1, item 2). The set of rational
  starts is countable. So nullness of the entry set does not exclude it
  (r7, Theorem). That is why the criterion of section 6 is about
  certificates and not about measure.

## 2. Setting, and the three hypotheses

Fix masses, G, `E < 0`, L, `a > P/(-E)`, rotation removed, as in the finite
cycle rule. `Sigma` as in J-meas. A rule gives a set `N` in `Sigma`, a map
`F(y) = phi_tau(y)(y)`, a lower bound `S1 >= 1`, `lambda > 1`, a gap floor
`d`, and (N1) to (N5). Peak `M(y) > S1` is max of R on the first leg.
(N3): `M(F y) >= lambda M(y)`.

* **FIN.** `mu(N) < infinity`. Proof sketch, from (N2): every `y` in N has
  all gaps `>= d` at time 0, so potential `U <= P/d`. With `E < 0` the
  kinetic energy is bounded, so velocities are bounded. At `R = S1` with a
  strictly nearest pair of gap `< a`, positions are bounded (o1 Claim 1,
  `D <= S1 + a`). So N lies in a bounded part of the section, whose flux
  measure is finite since `R'` is bounded there. This is J-meas (i), a hand
  join. Program name `the_flux_measure_is_finite_and_preserved`.
* **MEAS.** N is Borel, `M` is measurable, `tau` is C^1 on N. J-meas (iii).
  Program name `peak_is_measurable`. N closed (as the rule defines it by
  finite lists of inequalities) gives Borel.
* **INJ.** `F` is injective on N. This is a **hypothesis**, not a
  consequence. It holds for a **first-return** rule: `tau(y)` is the first
  time after `0` at which the orbit of y is again in N. Proof: suppose
  `F(y1) = F(y2) = z` with `y1 != y2`. Both lie on the orbit of `z` before
  `z`. They lie on one orbit, so `y2 = phi_s(y1)` with `0 < s < tau(y1)`,
  taking `y2` later. Then `y2` is a point of N in the open interval
  between `y1` and the first return `F(y1)`, contradicting first return.
  (Periodic orbits do not occur in N: the peaks grow.) Program name
  `the_rule_is_injective` (the sorry stands for INJ as a hypothesis of a
  general rule; the first-return case is the proof just given).

If a rule has `tau` that is not a first return, INJ can fail. Section 5
shows a bookkeeping pattern that satisfies (N3) and does not give measure
zero. I do not know whether geometry excludes it.

## 3. The main statement and its proof

**Theorem 1 (a trapping rule set is null).** Assume (N1) to (N5) of the
finite cycle rule for N, with `lambda > 1`, and FIN, MEAS, INJ. Then
`mu(N) = 0`. In particular N has no interior point in `Sigma`.

*Proof.* Step 0. For `B` finite put `V_B = {y in N : M(y) <= B}`. It is
measurable (MEAS) and `N = union of V_B over B = 1, 2, 3, ...`. It
suffices to show `mu(V_B) = 0` for every `B`. Fix `B`. Put
`v = mu(V_B)` and suppose `v > 0`.

Step 1 (a number K). By (N3) and induction (Bernoulli, as in the finite
cycle rule Step 2), `M(F^k y) >= (1 + k (lambda - 1)) M(y)` for `y` in N.
Choose an integer `K >= 1` with `K (lambda - 1) S1 >= B`. Then for any
`w` in N and any `k >= K`,
`M(F^k w) >= (1 + K(lambda - 1)) M(w) > K (lambda - 1) S1 >= B`,
since `M(w) > S1`. So `F^k w` is not in `V_B` for `k >= K`.
(chemlean: `a_grown_peak_clears_the_bound`.)

Step 2 (disjoint images). Put `A_j = F^(jK)(V_B)` for `j = 0, 1, 2, ...`
All lie in N (trapping, N2). Claim: they are pairwise disjoint.
Suppose `x` in `A_j` and `A_l`, `j < l`. Then `x = F^(jK)(u) = F^(lK)(w)`
with `u, w` in `V_B`. Write `F^(lK) = F^(jK) o F^((l-j)K)`. By INJ
`F^(jK)` is injective, so `u = F^((l-j)K)(w)`. By Step 1 with
`k = (l-j)K >= K`, `M(u) > B`, contradicting `u` in `V_B`. So `A_j` and
`A_l` are disjoint.

Step 3 (counting). `F` is injective and preserves `mu` on N (INJ, J-meas
(ii)), so `mu(A_j) = v` for every j. The sets are disjoint and lie in N, so
`n v <= mu(N)` for every n (FIN: `mu(N) < infinity`). Take `q` with
`mu(N) <= q v` and `n >= q + 1`. Then `n v > mu(N)`. Contradiction.
(chemlean: `too_many_disjoint_copies_overfill_the_set`.) So `v = 0`.
Hence `mu(V_B) = 0` for all B and `mu(N) = 0`. A set with an interior
point has positive section measure, so N has none. QED.

This is the Poincare recurrence argument, with the peak function as the
"escaping" quantity. Recurrence needs the finite measure of N, which comes
from the gap floor, not from compactness of the whole shell (the shell has
infinite Liouville measure near parabolic escape, so recurrence on the
shell would not help; recurrence on the section does).

**Corollary 1.1 (answer to the task).** Option (a) is false for every N of
the rule type satisfying FIN, MEAS, INJ. The hypothesis "N has an interior
in the E,L section" cannot hold. This includes horseshoe-type N, and also
any N that is not a Cantor set.

**Corollary 1.2 (entry set).** Let `Ent(N)` be the set of states in the
shell whose forward orbit meets N. Then `Ent(N)` has Liouville measure zero
in the shell. The map `(y, t) -> phi_t(y)` from `N x R` to the shell is C^1
between manifolds of the same dimension (J-meas (i)). N null makes
`N x R` null, so its image is null (J-fub). A rational start can enter N
only on this null set, and r7 says that does not decide anything for a
countable set of rational points.

## 4. Note 143 reread for openness

Note 143 builds one real motion with arbitrarily high returns. Does its
construction give an open set of such motions? No, and for a structural
reason.

* It is a **fixed point argument on a chain of boxes**: choose radii
  `r_i` and binding bounds `b_i` recursively (section 3 of the note), solve
  the finite system (1), (2) on a product of intervals `I_i`, then pass to
  a diagonal limit as `k -> infinity`. Each stage fixes bindings
  `beta_i = B_{m_i}(z_i, theta_i, psi_i)` by equation (2) with a **large
  integer `m_i`**, and phases by equation (1). The limit is one point of
  the section, found as a limit of fixed points, not an open set of them.
* The recursion has **no lower bound** on the ratios of successive small
  scales (note 143 section 7: "There is no lower bound on the ratio of
  successive small binding scales"). The bindings must go to 0 and hit
  each equation (2) exactly. So at each stage the solution set is cut down
  to one point per finite problem, by exact equations in as many unknowns.
  The infinite system has no slack to be open.
* Note 143 section 6 says outright that the criterion is silent about
  selecting a prescribed rational point, and that the new orbit need not be
  a given rational orbit. Note 143 section 7 says the same for rational
  data: it follows each finite prefix by a rational start with error as
  small as asked, with the required precision growing with the prefix.
  "This approximation does not place a fraction on the infinite orbit."

So the note gives existence, not openness, and Theorem 1 shows openness
cannot be had. What it does give is **approximate rational starts for each
finite prefix**. Those are real, with positive-measure sets of starts near
each finite prefix, and they are the content of "arbitrarily high returns
for each n" with finite n. They are not in N.

Same reading for Sitnikov (o3 section 5 item 7, and the r2-g8-o-sitnikov
statement): the set of orbits with every symbol sequence is a Cantor set in
the 2-dimensional return map, not an interval. With the symbol unbounded
the section is covered by images that shrink to a null set.

## 5. Why INJ is needed, and what goes wrong without it

Let the N-points on one orbit be `q_0, q_1, q_2, ...` in time order. Take
`S1 = 1`, `lambda = 1.01`. Let the low points `q_(2i)` have peak
`1 + 1/(i+2)` (just above `S1`, so below 2) and the high points `q_(2i+1)`
have peak `100^(i+1)`. Define `F(q_(2i)) = q_(2i+1)` and
`F(q_(2i+1)) = q_(2i+3)`. Check (N3): a high point after a low one has
peak at least `100`, more than `1.01` times `2`; a high point after a high
one has `100` times the peak. So (N3) holds. Check the image: `F(q_(2i+1))
= q_(2i+3) = F(q_(2i+2))`, so two distinct points have the same image and
`F` is not injective. Along every F-orbit the peaks go to infinity, yet
the orbit has infinitely many low points, so it returns to `{M <= 2}`
infinitely often.

This is a bookkeeping pattern. It satisfies (N3) and fails Step 2, so the
argument needs INJ. It does **not** show that a non-injective rule exists
for the actual flow. It would need a `tau` that, from a low point, waits
for the next high point, and from a high point skips the low point after
it. A hand-made `tau` can do that; I do not claim a checker would accept
one, and the natural rule is the first return. So the corrected claim is
Theorem 1 with INJ, and the INJ-free case is **open** (sorry
`the_rule_is_injective`).

A cheap way to remove the need: a **checker** can enforce INJ by
requiring `tau(y)` to be the first return to N (this is a statement about
N and `phi`, hence part of the certificate (N2)). The finite cycle rule
does not currently ask for it. So the **corrected rule** adds (N2'): `tau`
is the first return time to N. That does not change Theorem 1 of the finite
cycle rule: its proof uses only (N1) to (N5) and a first-return `tau`
satisfies them whenever any `tau` does. (If `F` obeys (N3) for some `tau`
it need not for the first return `tau'`: the first return can come
sooner at a smaller peak. So (N2') does change what N can be. I did not
check which N survive.) This is a true change of the rule, not a cosmetic
one, and I flag it.

## 6. What is decided for a rational start

Let `x0` be a rational start (exact rationals, as in
`what_is_left_is_open`).

**(i) Entry implies case (W).** If the forward orbit of `x0` meets N, then
by the finite cycle rule Theorem 1 it is in case (W) of o1: `limsup D =
infinity`, `liminf D <= S1 + a`. Contrapositive, a **certificate of
boundedness or of escape** for `x0` (leaves B and P of the tree, with the
T-leaves for how to certify them) shows `x0` does not enter N. This is a
necessary condition for entry, and it is an arithmetic criterion only in the
sense that it passes through the certificates. It does not decide entry.

**(ii) The first section point: decided by the sign tower.** If `x0` is
itself on `Sigma` (`R = S1`, `R' > 0`), whether `x0` is in N is a finite
list of rational polynomial inequalities (the definition of N by the
rule), so it is decided by a sign test in a radical tower (leaves a1, a3,
a4, taken as the README states them; not reopened). That is the case
`t* = 0` of (N5), and it is the only case that the sign tower decides by
itself. For `t* > 0` the point `phi_t*(x0)` is a value of the flow at a
non-algebraic time, so the tower does not apply. The Kepler state table
of a5 does give exact states for a limiting Kepler leg, but leaves S1 and
S2 do not show a link from a5 to the rule's N, so I do not claim one.

**(iii) Entry is a countable-quantifier statement, not a finite one.**
Write N as an intersection of cylinder sets `N_k` (the rule's finite
certificate at stage k). Then
`x0 enters N  iff  there is n with, for all k, G^n(x0) in N_k`,
where `G` is the first-return map to `Sigma`. Each `G^n(x0) in N_k` is
decided by a validated enclosure when the margin is strict. Non-entry
(for all n there is k with `G^n(x0)` not in `N_k`) has no finite certificate
of the form "one n and one k". Entry has none either (all k). So **no finite
arithmetic test of this form decides entry for a rational start.** That is a
logical remark, not a theorem about the dynamics. It is the same
obstruction as in r7 (class-of-sets arguments cannot separate Q_data from
a countable set) seen from the certificate side.

**(iv) Note 182.** Note 182 excludes, for algebraic starts of bounded
degree and height, a approach of the limiting binary's eccentricity
within `R^(-1/2-delta)` of zero at a crossing at radius R. This is a
statement about one quantity, the transverse spin of the limiting binary,
in the case where it would be near circular. For the set N of the finite
cycle rule, the defining data are: strictly nearest pair, `R = S1`,
`R' > 0`, and the binding (o6: `3/4 <= beta M <= 1`). **Nothing in (N1) to
(N5) forces the limiting binary near circular.** So note 182 is silent on
membership in N. It would apply to a subset `N_circ` of N where the binary
is near circular at the peak, and only if the exclusion's hypotheses
(r2-hypotheses-at-later-crossings) hold along the orbit. Then a rational
start cannot enter `N_circ`. I did not check this; the sorry below stands
for it. It is a candidate criterion only, and it excludes, never admits.

So the corrected statement (b), with the criterion:

> **(b')** Every rule set N with FIN, MEAS, INJ is null in `Sigma`; the
> entry set is null in the shell. A rational start enters N only if its
> orbit is in case (W), which a certificate of bounded or escaping motion
> (leaves B, P) excludes. At the first section point the test is a finite
> sign-tower decision. At later crossings, the test is not a finite one
> (6 (iii)). Note 182 excludes the part of N where the limiting binary is
> near circular at the peak, conditionally, and nothing else.

**What I did not show.**

* That any rational start enters N, or that none does. Open (r7, section
  4, item 1; same for this N).
* That an N with `mu(N) > 0` cannot be built from a non-injective `tau`
  (section 5).
* The exact set of rational starts that note 182 removes from N: needs the
  fraction of N that is near circular at the peak, and this was not
  computed.

## 7. Sanity check, and what it is not

The result matches the classical statement that the set of oscillatory
motions (limsup of the distance infinite, liminf finite) has Lebesgue
measure zero. I recall this as a consequence of Poincare recurrence
(Alekseev, Sitnikov, Chazy). I **did not read** those sources. The proof
above is self-contained given FIN, MEAS, INJ and does not rest on the
recollection. The match is only a consistency check, and the o3 item 7
remark ("chaos on a set gives no rational point of the set") is the same
point in a different language: nullness, not openness, is what a horseshoe
has, and r7's Theorem says nullness cannot exclude rational starts.

## 8. Status and sorries

**proved-conditional.** Theorem 1 and its two corollaries are proved by
hand from FIN, MEAS, INJ, J-meas and J-fub. The program checks the two
counting steps (`a_grown_peak_clears_the_bound`,
`too_many_disjoint_copies_overfill_the_set`) and lists three `sorry`s:
`the_flux_measure_is_finite_and_preserved` (J-meas (i), (ii) and FIN),
`the_rule_is_injective` (INJ), `peak_is_measurable` (MEAS and J-meas (iii)).
I did not run `--sorries` on `general_theorem.chem.py`: nothing here
touches it, so its list is unchanged.

Answer to the task: **(b) is shown**, in this form. No N from any rule of
the finite cycle type has an interior in the `E,L` section, under FIN,
MEAS, INJ. (a) is false under those hypotheses. The criterion for a rational
start is the pair of statements (i) to (iii) above, which decide the first
section point and the necessary condition of case (W), and decide nothing
else. The corrected rule asks for first return (N2'). Smaller statements
left:

1. J-meas (i), (ii), (iii) as a read of note 143 section 2 and a check of
   the section form on the reduced problem.
2. Whether (N3) can hold with a first-return `tau` on any nonempty N
   (section 5, last paragraph).
3. The near-circular part of N and note 182.
4. A rational start in N, or a proof that none exists (r7 open item).
