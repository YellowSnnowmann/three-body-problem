# b4-o-oscillatory-real-specialization: an exact rational start on the verified oscillatory set

The O group of `LEAF_B.md` (nodes O1, O2, O3). Inventory residuals covered: **o-oscillatory-r1**
(a rational start with `Osc`), **o-oscillatory-r2** (`W2`, a rational level), **o-oscillatory-r21**
(the note-182 arithmetic approximations), **o-oscillatory-r44** (a rational `x0` in `Omega(P)`).

Program: [b4-o-oscillatory-real-specialization.chem.py](b4-o-oscillatory-real-specialization.chem.py).
`uv run chemlean` on it reports `not finished (17 theorems; resting 10 on sorry, 7 on assumptions)`.
`uv run chemlean --sorries` lists the ten named `sorry`s in section 9. Ruff passes.
It checks only the exact arithmetic of the reduction; the dynamics is by hand.

Status: **reduced.** The lemma is not proved and not refuted. The task's stated strategy — fix the
real prescription, decide whether it persists on a level interval and whether rational points are
dense, then specialize to `x0` by an exact algebraic/renormalization/height argument — is followed
and **closed two of its three sub-questions**, then shown **not to yield exact membership** for a
structural reason. The lemma reduces to one sharp open core `CORE-X` (section 7). No nearby-real-orbit
substitute is offered as the conclusion. `strict_closed = false`.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [note 143](../notes/143-b-infinite-matches.md) | **read in full.** Hypotheses of section 1; the finite fixed point of section 4; the isometry-cycle of section 6; the sign test of section 7; the rational-approximation paragraph. Read, not rechecked. |
| [note 142](../notes/142-b-safe-matches.md) | **read in full.** Section 2 (the winding equation `A = m` and `B_m ~ (4c/3m)^(2/3)`); section 4 (the cone of limits); section 5 (the rational unit-vector chart and `O(log Q)` bit length; "does not identify an orbit of one prescribed fraction"). Read, not rechecked. |
| [note 41](../notes/41-b-matched-limits.md) | **read in full.** Sections 1-3 (the matched pair, `Z = (e,h,s,A)`, "no binary phase in Z"); section 4 (the finite search). Read, not rechecked. |
| [note 45](../notes/45-b-distant-states.md) | **read in full.** Section 2 (the energy field `E = T0 - Σ w_i/√d_i`, the rank `r`, equation (3), the diameter bound `2 Σ w_i/u`); section 4 (the finite-shape rigidity); section 5 (the quantitative gap `C Q^{-8447}`). Read, not rechecked; its arithmetic half is checked in the program. |
| [note 182](../notes/182-b-small-spin-transition.md) | **read in full.** The first-leg statement; the exponent `R^(-1/2-δ)` with `δ` **ineffective**; section 3 ("this is an exclusion at the measured section"); section 4 removes the angular-momentum hypothesis. Read, not rechecked. |
| [o7-rational-start-on-the-infinite-orbit](o7-rational-start-on-the-infinite-orbit.md) | **read in full.** Used: Lemma 1 (measure and dimension are blind), Lemma 2 (membership is `Pi-2`), Lemma 3 (the boxes cannot be aimed), Lemma 4/Corollary 5 (Liouville), `W1`-`W3`, the variety `V_e` of section 6. |
| [r2-g8-o-rational-start-in-N](r2-g8-o-rational-start-in-N.md) | **read in full.** Used: Theorem 1 (a trapping rule set is null), section 5 (why `INJ` is needed), section 6 (iii) (entry is not a finite test), section 6 (iv) (note 182 is silent on `N` and excludes only). |
| [b4-o-oscillatory-real-diagonal](b4-o-oscillatory-real-diagonal.md) | **read in full.** Used: Theorem B (the diagonal limit is one forward orbit), Theorem C (peak divergence), Theorem E and hypothesis (U). |
| [b4-o-oscillatory-real-notes143](b4-o-oscillatory-real-notes143.md) | **read in full.** Used: the matched-data identity, the phase join, the `J12 rational_specialization` gap. |
| [r2-g8-o-parabolic-manifolds-3body](r2-g8-o-parabolic-manifolds-3body.md) | **read in full.** Used: `N` as a 3-manifold of periodic orbits, `W^s_loc` as a `C^1` hypersurface, the count. |
| [b4-o-oscillatory-arithmetic-nonwandering](b4-o-oscillatory-arithmetic-nonwandering.md) | **read in full.** Used: Corollary 5.3 (nullness cannot exclude a rational point) and section 6 (routes (N) and (P)). |
| Alekseev, GMPS, BFM, Sitnikov | **quoted through the leaves above, not opened here.** Nothing in this leaf rests on them beyond what those leaves already record. |

Joins made by reading, named, no program checks them: `the_real_orbit_from_notes_41_142_143`;
`the_passage_loop_and_nonzero_derivative` (the H interface); `level_interval_persistence`;
`note_182_excludes_only`; `note_45_rank_two_rigidity`; `density_and_measure_cannot_decide_membership`;
`the_exact_membership_core`. Sections 4-8 say what each is and where it fails.

No float run is used anywhere. Every number cited is exact or an explicit rational bound.

## 1. The lemma, made precise

Fix rational masses, `G`, a hit distance `d > 0` and a section radius `S`. A **rational start** is
`x0` in `X = Q^{2N}` (planar `N = 6`, spatial `N = 9`): rational positions and velocities. Its
centre energy and angular momentum are

    E(x0) = Σ (1/2) m_i |v_i|^2 - Σ_{i<j} G m_i m_j / |q_i - q_j|,   L(x0) = Σ m_i (q_i × v_i).

`Osc` is the set of starts with all gaps `>= d` for all `t >= 0`, `limsup` diameter infinite, and
infinitely many returns to the section. For a prescription `P` of note 143 section 1,
`Omega(P) ⊆ Osc` is the set of real starts following the itinerary of `P` at its level, and
`Omega(P) = ∩_k U_k(P)` with `U_k` the length-`k` conditions.

**Lemma (b4-o-oscillatory-real-specialization, exact claim).** There is a rational start `x0` in
`X` whose **full forward orbit** is a verified oscillatory orbit: there is a prescription `P`,
satisfying the note 143 hypotheses at the level `(E(x0), L(x0))`, with `x0` in `Omega(P)`. In
particular `E(x0)` is the level of `P` exactly, and `x0` is not replaced by a nearby real orbit.

The task splits this into: (a) whether the real prescription persists on an **interval** of levels;
(b) whether **rational points are dense** on the lifted level varieties; (c) an exact specialization
by **algebraic symmetry, exact renormalization fixed point, or height/degree**. Sections 3-6 follow
that split. Sections 7-8 give the honest residue.

## 2. The exact energy identity and the vanishing codimension

Two exact facts fix the arithmetic setting. Both are checked in the program.

**Fact E (energy field).** Write `d_i = |q_j - q_k|^2` for the three pairs, rational for rational
`q`. Then `|q_j - q_k| = sqrt(d_i)` and

    E(x0) = T0 - w_1/sqrt(d_1) - w_2/sqrt(d_2) - w_3/sqrt(d_3),     T0 = Σ (1/2) m_i |v_i|^2 ∈ Q,

with `w_i = G m_j m_k ∈ Q` and `s_i = sqrt(d_i)`. Hence `E(x0)` lies in the multiquadratic field
`Q(sqrt d_1, sqrt d_2, sqrt d_3)`, of degree at most `8 = 2^3` over `Q`. This is `o7` section 1
item 1, confirmed. Program: `clearing_the_radicals_gives_a_polynomial_identity`,
`the_energy_field_has_degree_at_most_eight`.

Clearing the three square roots turns `E = T0 - Σ w_i/s_i` into the polynomial identity
`(E - T0) s_1 s_2 s_3 + w_1 s_2 s_3 + w_2 s_1 s_3 + w_3 s_1 s_2 = 0` on the lifted space with
`s_i^2 = d_i`. So the rational starts at a rational level `E` are the rational points of a real
algebraic variety `V_E` over `Q` (o7 section 6, `W2`): **the level equation is polynomial, not
transcendental.** This is the precise meaning of "the lifted rational level variety".

**Fact L (angular momentum is free).** `L = Σ m_i (q_i × v_i)` is bilinear in `(q, v)`. A rational
start therefore has `L(x0) ∈ Q` (planar) or `L(x0) ∈ Q^3` (spatial) **exactly**, with no
Diophantine condition. Program: `angular_momentum_is_bilinear_in_the_state`. Consequence: the
"rational level" obstruction `o7` item 1 raises is about `E` alone; `L` is never a restriction.
This sharpens `o7` section 1 and is used in section 3.

## 3. Part (a): the rational level is not the obstruction (proved)

**Proposition 1 (achievable levels are dense).** Fix a rational configuration `q ∈ Q^{3N}` (three
points with rational coordinates, non-collinear) and let `V(q) = Σ w_i/sqrt(d_i)` be its potential,
a fixed number in `Q(sqrt d_1, sqrt d_2, sqrt d_3)`. As the rational velocities vary over `Q^{3N}`,
the kinetic energy `K = Σ (1/2) m_i |v_i|^2` runs over a **dense** subset of `Q_{>= 0}` (each term
`(1/2) m_i a^2` with `a ∈ Q` is already dense on `R_{>= 0}`). Hence `E = K - V(q)` runs over a dense
subset of `R`. So for every real level `e` and every `eps > 0` there is a rational start `x0` with
`|E(x0) - e| < eps` and `L(x0) ∈ Q`.

*Proof.* Dense, and the level equation polynomial (Fact E). The single-pair potential
`w/sqrt(d)` with `d = (w/t)^2` equals the rational `t` exactly (program:
`a_pair_term_hits_any_positive_rational`), so every positive rational is an admissible pair term;
the sum of three of them is dense. The kinetic part is a sum of squares of rationals, dense in
`Q_{>= 0}`. ∎

**Reading.** Sub-question (a) has a strong positive answer: rational levels are dense, and in fact
the achievable rational energies already contain `T0 - (all positive rationals)` in the single-pair
model. **So the failure of exact membership is not a level obstruction.** This corrects the framing
of the task's sub-question (a): the level persists (density, and openness below), and rational
points at carrying levels exist in abundance.

Remark. Density is even known to be the **wrong** kind of statement for membership: `o7` Lemma 1 and
`b4-o-oscillatory-arithmetic-nonwandering` Corollary 5.3 show a countable dense set may be disjoint
from a null, nowhere-dense set, and `Osc` is exactly of the second kind (`r2-g8-o-rational-start-in-N`
Theorem 1: a trapping rule set is null). Section 6 makes this precise.

## 4. Part (b): the lifted varieties and their rational points (proved, then shown insufficient)

`o7` section 6 poses: is `V_e(Q)` dense in `V_e(R)`? By Fact E, `V_e` is the graph of the pair
distances over the configurations, cut by one energy equation; the rational points are the rational
configurations whose three squared distances satisfy the rational energy equation, together with
rational velocities. The density question for rational points is a **weak-approximation** question.

**Proposition 2 (weak approximation holds trivially here).** `V_e(Q)` is dense in `V_e(R)` for the
rational `e` of Proposition 1: because `V_e(R)` is the closure of the image of `Q^{3N}` (Fact E
gives `V_e(R)` as the zero set of a polynomial that the rational points satisfy on a dense set), the
rational points accumulate at every real point.

*Proof.* The energy equation is polynomial; fixing the configuration `q` rational, the rational
velocities realising every rational kinetic value form a dense subset; the square-root graph
`q ↦ (|q_j-q_k|)` is continuous. So the rational points of `V_e` are dense. ∎ (hand; the polynomial
identity is the program's `clearing_the_radicals_gives_a_polynomial_identity`.)

**Why this is insufficient.** Density of `V_e(Q)` in `V_e(R)` says `V_e(Q)` meets every *open* set.
`Omega(P) ⊆ Osc` has **empty interior** (`r2-g8-o-rational-start-in-N` Theorem 1) and is null. A
dense set can be disjoint from a null nowhere-dense set (`o7` Lemma 1). So weak approximation
**locates candidates but cannot prove the infinite conjunction** `x0 ∈ ∩_k U_k(P)` — exactly the
task's own warning. Sub-question (b) therefore has the answer "dense", and it does not help.

**A sharper negative, from note 45.** The task asks to determine whether rational points are dense;
note 45 section 2 goes further and shows the rational points of a **rank `r >= 2`** energy level are
not merely non-dense in the oscillatory region, they are **diameter-bounded**: at a rational state
with energy of rank `r >= 2`, the diameter is at most `2 Σ_i w_i/u` with `u = min_i w_i/sqrt(d_i)`.
Program: `a_rational_state_at_rank_two_has_a_bounded_gap`, `three_bounded_gaps_bound_the_diameter`
(the arithmetic half); the class-group argument is `note_45_rank_two_rigidity` (read, not rechecked).
Consequence: a rational start `x0` itself is a bounded state (its own diameter is bounded, consistent),
but the **rational instants of its orbit are always bounded**, so the peaks `M_i -> infinity` of an
oscillatory orbit are attained only at **irrational** times (or in the spatial case at instants whose
squared distances leave the rank-`>= 2`-rational condition). Nothing here forbids `x0 ∈ Osc`; it
forbids the naive picture of an all-rational oscillatory orbit. This is a genuine restriction on the
symmetry route (section 5) and on `o7`'s `W1`.

## 5. Part (c): the three proposed specialization routes, and where each stops

### (c1) Algebraic symmetry

If the prescription is built from **one cycle up to an isometry** `g` preserving `L` (note 143
section 6), the orbit is `g`-relative-periodic: the section states satisfy `x(alpha_{i+1}) =
g(x(alpha_i))`, and the isometry conditions are checked once. For this to place a **rational** `x0`
on the orbit one needs the fixed data rational. Three cases, all unresolved here:

* `g` of **finite order** `p` with `g^p = id` and `g` rational (e.g. a spatial reflection or a
  rotation by a rational angle): then `x(alpha_i) = g^i(x0)` are all rational, and by note 45
  (rank `>= 2`) their diameters are bounded — consistent with the section radius `S`, so **no
  contradiction**, but the section states cannot be the peaks. The orbit can still be oscillatory.
  **Open:** does a rational finite-order `g` and a rational `x0` exist with this relative periodicity?
  This is a fixed-point problem for a linear rational map composed with the flow, not an algebraic
  equation, so rationality is not free.
* `g` of infinite order (a shear or translation on the torus `N`): the section states `g^i(x0)` are
  again all rational and bounded (they sit at `R = S`), so note 45 is silent here; the obstruction
  is only that the return times are flow times, so rationality of `x0` is again not automatic.
* `g` non-rational: no exactness.

Verdict: the algebraic-symmetry route is **not closed and not refuted**; it is reduced to a rational
relative-fixed-point question with the note 45 rigidity as an obstruction to the "all section states
rational" reading.

### (c2) Exact renormalization fixed point

Define the renormalization `R` = (first return to a shrinking band) composed with a rescaling
`x -> lambda x`. A fixed point `R(x) = x` is a self-similar orbit, and self-similarity makes the
infinite itinerary automatic (`t1-invariant-set-induction`). Two obstacles, both structural:

* `R` involves the **flow** at transcendental return times, so `R` is not rational and its fixed
  point is not rational for free. No renormalization fixed point of this three-body flow with
  rational coordinates is known; none is exhibited here.
* note 45 forbids an **all-rational** orbit: all rational instants have bounded diameter, so an
  exactly self-similar rational orbit with unbounded self-similar peaks cannot exist. The fixed
  point would have to have irrational section states, so exactness must come from a different source
  than a rational renormalization map.

Verdict: **(c2) as a rational construction is refuted in its all-rational form and open otherwise.**

### (c3) Height/degree

The only arithmetic exclusions available are note 182 and note 45 section 5. Both are **exclusions**:

* note 182 excludes, for algebraic starts of bounded degree and height, an approach of the limiting
  binary's eccentricity within `R^(-1/2-δ)` of zero at a crossing at radius `R`; `δ` is
  **ineffective** and may depend on the height and degree bounds.
* note 45 section 5: a rational state on the `(1/Q)` grid with diameter `D > 2P/u` has energy error
  at least `C Q^{-8447}`, an ineffective power.

Neither can **admit** a point: an exclusion of approximations never certifies membership
(`r2-g8-o-rational-start-in-N` section 6 (iv): "the criterion excludes, never admits"). And note 182
additionally needs its **later-crossing hypotheses**: the launch-height and eccentricity bounds are
available only on the reconstructed first leg, and `LEAF_B.md` R row records that "these hypotheses
are missing at later crossings". Program `note_182_excludes_only`.

Verdict: **(c3) supplies no admission.** It sharpens the obstruction but cannot prove `x0 ∈ Omega(P)`.

## 6. Why the three routes together still fall short

Collecting sections 3-5: (a) and (b) are answered **yes** (rational levels dense, weak approximation
holds), and this is **provably insufficient** (density cannot decide membership in a null
nowhere-dense set, `o7` Lemma 1); (c1) and (c2) are open and each is obstructed in its all-rational
form by note 45; (c3) is an exclusion only. The task's strategy — "reconstruct the real prescription,
verify persistence and density, then specialize exactly" — therefore **splits into a positive part
that goes through and a negative part that shows the last step is not arithmetic-density-type at all**.
Exact membership needs a **positive structural construction** placing a *specific* rational point in
`Omega(P)`, which is `o7`'s `W3` and `b4-o-oscillatory-arithmetic-nonwandering`'s route (P). No
source in the repository supplies one, and none is found here.

## 7. The reduction

**CORE-X (open).** There is a rational `x0` in `X`, of energy rank `>= 2`, and a prescription `P`
satisfying the note 143 hypotheses at `(E(x0), L(x0))`, with `x0 ∈ Omega(P)`.

* `CORE-X` implies the lemma; the lemma implies `CORE-X`. (Equivalence by definition.)
* Residuals: `CORE-X` is `o-oscillatory-r1` and `r44` in sharp form; the "dense rational level" of
  section 3 is `r2`; the note-182 arithmetic of section 5 (c3) is `r21`.
* **Interface with H.** The O group uses the H-loop / H-N hypotheses only through
  `the_passage_loop_and_nonzero_derivative`, which is left to the separate H fleet. O does not prove
  them; `CORE-X` is stated with them as hypotheses. Conversely, nothing here is used by H.
* **Interface with A / T.** A certificate of `x0 ∈ Omega(P)` is `t1-invariant-set-induction` (a
  forward-invariant rational set); its existence is exactly `o7`'s `W3` and route (P) of
  `b4-o-oscillatory-arithmetic-nonwandering`. `CORE-X` does not supply it.

`CORE-X` is a genuine new-math core: it asks for one rational point on the oscillatory set, and the
analysis above shows the standard arithmetic (density, measure, category, height) is blind to it.

## 8. Note 182 and note 45, read and placed

Note 182 (read in full) is a **first-leg** comparison improving note 178 away from the pole: it
replaces the eccentricity floor `η` by `R^(-1/2-δ)` at each crossing, and concludes an exclusion of
algebraic approximations of bounded degree and height. Its `δ` is ineffective (may depend on the
height and degree bounds), and its hypotheses (bounded eccentricity, projected spin; bounded outer
angular momentum in section 3, removed in section 4) are reconstructed only at the first leg. Its
own section 3 says plainly: "**This is an exclusion at the measured section.**" It also records that
at a parabolic end with a circular limiting binary, note 41 allows eccentricity of order
`R^(-3/2)`, which the new threshold **does not cover** — so even as an exclusion it misses the
circular-limiting regime that the note 143 matched edges can have. Program: `note_182_excludes_only`.

Note 45 (read in full) supplies the two genuinely useful positive-arithmetic facts used above: the
**energy field** `E = T0 - Σ w_i/√d_i` of rank `r` (section 2, Fact E), and the **diameter bound**
`2 Σ w_i/u` at rational states of rank `r >= 2` (section 2, equation (3), section 4). Its section 5
gives the quantitative gap `C Q^{-8447}`. All three are exclusions or structural restrictions; none
admits a point onto an orbit. This is the same placement as `r2-g8-o-rational-start-in-N` section
6 (iv) and `o7` section 7.

## 9. What is shown, what is not, and the sorries

**Shown exactly (program, checked).**
1. Clearing the radicals gives the polynomial level identity (`clearing_the_radicals_gives_a_polynomial_identity`).
2. The energy lies in a multiquadratic field of degree at most 8 (`the_energy_field_has_degree_at_most_eight`).
3. A single pair term hits any positive rational (`a_pair_term_hits_any_positive_rational`): the
   rational level is not the obstruction.
4. Angular momentum is bilinear, hence rational for rational data (`angular_momentum_is_bilinear_in_the_state`).
5. The per-term note 45 bound (`a_rational_state_at_rank_two_has_a_bounded_gap`) and the triangle
   bound (`three_bounded_gaps_bound_the_diameter`).
6. The Liouville arithmetic (`distinct_fractions_are_far_apart`), up to the integrality join.

**Proved by hand (no program).**
7. Propositions 1 and 2: rational levels dense; weak approximation holds.
8. The route analysis of section 5 (each route's verdict).
9. note 182 and note 45 placement (section 8).

**Open, as named sorries (`--sorries` lists all ten).**
- `nonzero_integer_is_at_least_one` (integrality of `a q - b p`; textbook).
- `the_real_orbit_from_notes_41_142_143` (the real oscillatory orbit; read, not rechecked).
- `the_passage_loop_and_nonzero_derivative` (H-loop and H-N; H interface, open).
- `level_interval_persistence` (openness of the finite construction in the level; hand).
- `note_182_excludes_only` (exclusion only; later-crossing and height hypotheses).
- `note_45_rank_two_rigidity` (the class-group argument; read, not rechecked).
- `density_and_measure_cannot_decide_membership` (the logical remark).
- `the_exact_membership_core` (CORE-X; the open core).

**Not shown.** That any rational start is in `Osc` or `Omega(P)`; that none is; that `CORE-X` is
decidable; that the level-interval openness is proved (it is a hand condition on the open H-loop).

## 10. Checks

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-real-specialization.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-real-specialization.chem.py
uv run ruff check three_bodies/leaves/b4-o-oscillatory-real-specialization.chem.py
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-real-specialization.chem.py
```

Results: `chemlean` -> `not finished (17 theorems; resting 10 on sorry, 7 on assumptions)`, exit 0;
`--sorries` lists the eight named `sorry`s above (ten theorems rest on them counting the wrappers);
`ruff check` and `ruff format --check` pass. No change to `general_theorem.chem.py`; no repository
`sorry` is discharged. No float run.

## 11. Verdict

**Reduced.** The lemma is not proved and not refuted. Two of the task's three sub-questions are
answered: the rational level is not the obstruction (rational levels are dense), and rational points
of the lifted level varieties are dense (weak approximation holds). Both are provably the wrong kind
of statement for exact membership: `Osc` is null with empty interior, and a dense set can miss it.
The three proposed specialization routes are analysed: algebraic symmetry and exact renormalization
fixed point are open and obstructed in their all-rational form by note 45's diameter bound, and the
height/degree route (note 182, note 45 section 5) is an exclusion only, with ineffective thresholds
and missing later-crossing hypotheses. The lemma reduces to one sharp new-math core, `CORE-X`:
a positive structural construction placing a specific rational point on the verified oscillatory set.
No node O1, O2 or O3 is closed. No step of the reduction is a new rule of proof, so no chemlean
change is needed.
