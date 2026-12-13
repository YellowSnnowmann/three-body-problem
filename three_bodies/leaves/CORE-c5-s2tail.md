# Core c5-s2tail: the all-time part of S2

Judgement of round 3 on hard core 5 of `ROUND2.md`. It covers the fifteen leaves
`c5-s2tail-A1` to `-A5`, `-B1` to `-B5` and `-C1` to `-C5`. I read B5 and C4 in full, the
heads of B3 and C5, and the status, summary and review lines of every leaf. I re-ran no
program. The program counts below are the ones the leaves and their reviewers report.

## 1. The core statement

Setting: `G = 1`, exact rational masses, an exact rational start, `E = -W < 0`, the fixed hit
distance `d` of `general_theorem.chem.py`, and the section `S1` of `the_end_state`. Where a gate
width `b` is used, the section is raised to `S = max(S1, 6b)`. A hit means a gap below `d`. It
does not mean a collision.

S2 receives `y`, which is an admitted inward crossing or the initial compact state. It must return
a finite certificate, checkable in finitely many exact operations, of one of two things:

* (a) every gap stays `>= d` until the next launch, and the launch state is admitted;
* (b) there is no later launch, and every gap stays `>= d` for all `t >= t0`. This is the
  `Pi_1` statement `NB(d, S1)(y)`: for all `t`, `gmin >= d` and `R <= S1`.

The certificate has to exist for every rational `y` with that fate (T2/T3). Three pieces were
open after round 2:

* **(T) The infinite compact tail.** Prove NB for `y`, or find a hit or a launch. By
  `r2-g3-s2-tail-floor-invariant` this is a spin floor `|ell_P(t)| >= sigma_0 > 0` for all time.
  Sorry `spin_floor_for_all_time`.
* **(Q_II) Kind O in Case II.** Pair `{i,j}` frozen by the note-107 gate, `d > G0`,
  `2Wd <= m_i m_j`. Does every rational start with no hit and no final departure have
  `sup R < infinity`? Sorry `is_kind_O_empty_in_case_II`.
* **(Sw) The 183 ungated levels.** On each one an exact switch state has `u_Q < 0`, so a margin
  after a switch is never a function of the switch state.

## 2. Strategies and how far each got

### A. Refute the universal forms over the reals (5 leaves)

Goal: show that "kind O is empty in Case II" and "a spin floor for all time" are false for real
starts. Then any proof for rational starts has to use the arithmetic of the start.

* **A1** (proved-conditional; review: gap). It shows exactly in chemlean that the GMPS regime
  (Guardia, Martin, Paradela, Seara, arXiv 2207.14351) can be put inside the Case II gate. The
  window is the one L1 forces: `m_k < m_i/2` is necessary and sufficient. A threshold on `L^2`
  gives `d > G0` and both gate inequalities. An exact instance with masses `(2, 1, 1/2)` passes
  every check at `L = 4`. The dynamic step, that the GMPS orbits keep every gap `>= d` for all
  time, is a sorry (`gmps_regime_and_uniform_control`). Propositions 6.4 and 6.5 of GMPS were
  not read.
* **A2** (proved-conditional; gap). If A1 holds, Q_II is false over the reals. Exact datum:
  masses `(1, 1/2, 1/100)`, `W = 1`, `d = 1/8`, in the frozen Case II for every `L >= 1`. So no
  proof that uses only (masses, `W`, `L`, `d`, the gate, the flow) can show Q_II. The GMPS input
  is the author's reading of the paper's outline. The reviewer could not confirm it.
* **A3** (proved-conditional; sound with fixes). Zhao (CPAM, spatial; Theorem 1.1 and the proof
  outline read from the arXiv text) gives a positive-measure set of bounded collisionless orbits
  with `liminf gmin = 0` on each negative level. So no floor function `c(E, L, m, S, h)` exists,
  and the spin of the kept pair can tend to 0. Limits: the result is spatial, and the planar case
  rests on Fejoz, read only in excerpts. The class is hierarchical, so `S|E|` must be large. It
  reaches no rational start.
* **A4** (proved-conditional; gap). `F_d(S1)` is closed and has positive measure for some data,
  if Fejoz 2002 Theorem 3.3 gives positive measure for each fixed mass vector. The reviewer found
  that the abstract states positive measure in phase space times parameter space. Then Fubini
  gives a positive-measure set of masses, which can miss every rational mass. So "for some
  rational masses" is not shown. Exact and unconditional: an Euler rigid rotation, masses
  `(28, 42, 28)`, lies in `F_1(2)` with `E = -1372`. It has measure zero.
* **A5** (reduced; escalated). This is only a check against subtree H. The GMPS regime does not
  meet H's family once `eta` is small. The separating hypothesis is H's energy interval, not the
  polar band. So there is no contradiction with H. It rests on two joins: note 100 (J-100) and
  A1's floor (J-G).

Net: the evidence that both universal forms are false over the reals is now strong. It is still
conditional on literature joins that no one has read in full. Nothing here reaches a rational
start.

### B. Margins at turns, not at switches (5 leaves)

Goal: take the switch out of S2's interface.

* **B1** (proved; sound with fixes). `gmin <= mu_s/W` at all times, from `U >= W`. Beyond `3 b0`
  the nearest pair is unique and `k` is the far body. `R` must be read from the pair centre or
  as the largest gap. Program clean, no sorry.
* **B2** (proved-conditional; sound with fixes). At every turn with `R > S >= 6 b0`:
  `(2/21) c_k/R <= u_P <= c_k/(R - b0)`, and `u_P R -> c_k` along turns with `R -> infinity`. No
  gate and no switch history are used. It corrects the old bound on the pair's angular momentum,
  which used a gap floor that is not available. Three hand joins are left (J2, J5, J8).
* **B3** (proved-conditional for a corrected statement; sound with fixes). The posed statement
  is false. An exact radial collinear state at `S = 2000` meets every launch row, fails the spin
  slack and collides. The corrected Theorem F: there are explicit `T*` and `S*` such that, for
  `S >= S*`, a launch state that keeps every gap `>= d` for time `T*` after the launch is admitted
  with clearance `(1 - theta) d`. So the spin slack, the axis rows and `H_{n+1}` all reduce to one
  history quantity: the gap floor on a bounded window. The four-phase sign walk of `J = r r'` is
  one hand sorry (J7).
* **B4** (proved-conditional; sound with fixes). The trichotomy extends to orbits with pair
  changes. Take turns as local maxima of `Rmax` beyond `S = max(S1, 6 b0, 2 b0/delta)`. Then
  either `sup R_n < infinity` and there is a common margin `(2/21) c_min/sup R_n`, or kind O
  with `inf u_n = 0`. Joins J1 to J5 are by hand.
* **B5** (proved-conditional, claim corrected; sound with fixes). Beyond `S1 = 8P/e` the nearest
  pair is strict and locally constant, so no maximum of `R` sits on a switch. This closes the
  kink case that K3 left out. Under NOHIT and NFD: margin `<=>` bounded turn radii `<=>` bounded
  diameter. In kind O, `u_n R_n` stays between `104 B_min/441` and `B_max`.
  `per_switch_loss_c` and (Sw) are retired as inputs to the margin that D needs. B5 is explicit
  that this is a relabelling and not a smaller problem: to know the margin you must already know
  `sup R_n`.

Net: (Sw) is gone from the interface. The margin core is one dichotomy, the same for frozen
pairs and for pair changes. Admission reduces to a gap floor on one bounded window. B5 names
two items that are still left besides NB: **ID** (which pair is nearest at the next launch, L4)
and whether the S1 drift leaves can use the turn margin in place of a carried launch margin.
That second item is unchecked.

### C. Which finite certificates can exist (5 leaves)

Goal: an impossibility theorem for one natural certificate class K: semialgebraic sets in
`(q, v, 1/r)`, plus a validated finite flow, plus exact membership.

* **C1** (proved-conditional; sound with fixes; escalated). The general form is false. A Duffing
  double well gives a compact, forward-invariant semialgebraic set with interior that is not
  invariant backwards (exact rational point). For the three-body flow, the regular part
  `cl int A` is invariant both ways. Its frontier is a non-empty union of whole orbits of
  dimension 5, and the Zariski closure of the frontier is invariant. The rest needs C3*.
* **C2** (reduced; escalated). The wording is ill-posed. The corrected Q-C2 is still open. New
  and unconditional: Theorem D. For all masses and every `h, c`, the collision-free fibre
  `M_{h,c}` has no non-empty compact open-and-closed subset. The reason is that
  `f = h + U - c^2/(2I)` is strictly subharmonic. This closes the old join J4 more simply than
  step 6 of `s2-tail-sufficient-invariant`. It also gives a reduction of Q-C2 to two open
  statements, M and G (a Morales-Ramis-type Galois condition on the Lagrange orbit).
* **C3** (reduced; escalated). False as written, because the slice `L = c` is an invariant set
  of dimension 6. The corrected C3* (every invariant algebraic subset of the fibre with dimension
  at most 5 lies in the collinear, mirror-isosceles and homographic families) is open. It contains
  Moeckel's no-partially-rigid-motion conjecture for unequal masses. That conjecture is only
  quoted in the leaf.
* **C4** (proved-conditional; sound with fixes). Under C3*, for `L0 != 0`, a class-K
  certificate exists **iff** the start is homographic. The "if" direction needs no open input.
  For `L0 != 0` the classical families reduce to the homographic ones. Rational homographic starts
  are Euler with a rational ratio. For masses `(1, 2, 3)` there are none (exact check). An exact
  Euler start, masses `(19, 38, 230)`, has three different masses and no symmetry, keeps every gap
  `>= 225/226` for all time, and has an exact class-K certificate with `T = 0`. So the word must
  be "non-homographic", not "asymmetric". C4 for all starts is equivalent to CK = CK-fat and
  CK-thin. Both are open.
* **C5** (reduced; escalated). Rational points are dense in the planar level, up to Meyer's
  theorem (textbook, from memory). So if `R(d, S1)` has interior, it contains rational starts. An
  explicit hierarchical rational start `x0` off the families has the floor and size bound at
  `t = 0`. Its all-time floor is a `Pi_1` statement. A float run to `t = 10^5` stays inside; that
  is a guess. If `R` has empty interior (as Herman's conjecture predicts; quoted, not read), the
  question becomes whether a closed nowhere dense set meets `Q^n`. The Cantor lemma shows that no
  soft property decides this.

Net: semialgebraic certificates are not enough. If C3* holds, they cover only homographic
starts. A rational non-homographic start whose orbit has the floor for all time would need a
certificate outside class K, such as an analytic invariant torus through an exact rational point.
No mechanism for that is known.

## 3. Refutations (claims of the task shown false as worded)

1. B3: "admission follows from the turn or launch state with B1 and B2". Shown false by an exact
   colliding state that meets every other row.
2. C1: the general Liouville and semialgebraic barrier claim. Shown false by the exact Duffing
   double well.
3. C3: "every positive-codimension invariant semialgebraic set lies in the families". The slice
   `L = c` is a counterexample.
4. C4: "no asymmetric rational start in F_d has a class-K certificate", with asymmetric read as
   "no symmetry". The exact Euler start with masses `(19, 38, 230)` is a counterexample.
5. C2: the claim as worded is ill-posed, for four reasons. It is restated as Q-C2.
6. B5: "only NB(d, S1) is left of S2 outside O and M1". This is not shown. ID and the S1 margin
   feed are also left.
7. B1: `R` was undefined. Reading C (`R` measured from the total mass centre) is not proved.
8. A4: "for some rational masses" does not follow from a positive measure in mass-times-phase
   space.

These add to the twelve refutations of round 2 and the routes ruled out in the plan.

## 4. Did the core move?

Strictly: **none of the three open sorries is closed.** `spin_floor_for_all_time` (T) is open,
and so is `is_kind_O_empty_in_case_II` (Q_II) for rational starts. No leaf proves NB(d, S1) for
any rational start that is not homographic. No leaf finds a hit or launch procedure that decides
the tail.

What did change:

* **(Sw) is out of the interface** (B2, B4, B5). This is real, but it is a change of route, not a
  closing. The 183 levels remain true facts about switch states. They are no longer on D's path,
  provided the S1 drift leaves can use the turn margin. That proviso is unchecked.
* **Admission is one history quantity** (B3, Theorem F). It is the gap floor on a bounded
  window, which is a finite check. This simplifies case (a). It does not touch case (b).
* **The margin core is one dichotomy for all pair histories** (B4, B5), with a two-sided pinch
  `u_n R_n ~ const` in kind O. That pinch is also why no inequality on `u` alone can rule out
  kind O. This is a sharper no-go, not progress on Q_II.
* **Over the reals, both universal forms are very likely false** (A1 to A3). This is conditional
  on unread parts of GMPS, Zhao and Fejoz. If it is confirmed, any proof of (T) or Q_II for
  rational starts must use arithmetic. That matches round 2's prediction. It does not change the
  status of any rational start.
* **A barrier for class K** (C4): conditional on C3*, semialgebraic certificates decide exactly
  the homographic starts. This is the clearest new structural fact. It says that S2(b), as
  required by T2/T3, cannot be met by any semialgebraic method unless C3* fails, or every rational
  start with an all-time floor is homographic.
* **Side results that hold without conditions:** Theorem D of C2 (a fibre has no compact
  open-and-closed part, by subharmonicity), the exact `(19, 38, 230)` Euler certificate, the
  exact `(28, 42, 28)` element of `F_1(2)`, and the absence of rational Euler states for `(1, 2, 3)`.

Verdict: **the core did not move toward a proof.** It moved in understanding. The interface is
smaller (one floor window, one dichotomy, no switch), and the obstruction is now located
precisely. The open part of S2 is now one question: is a `Pi_1` statement, `NB(d, S1)` for a
rational non-homographic start, certifiable at all? The tools available give no certificate
class for it.

## 5. Most promising next step

C4's Theorem 2 and Corollary 3 show that the core now turns on one arithmetic-dynamical question.
If every rational start with an all-time floor is homographic, class K is complete for S2(b):
the homographic set of the start's central configuration is an exact certificate, and every other
rational start in the tail eventually hits or launches, so a finite search decides it. If one
rational non-homographic start has the floor, then T2/T3 needs a certificate class beyond
semialgebraic sets.

**Statement P (pivot).** Fix rational masses, a regular level `E0 < 0`, `L0 != 0`, and rational
`d`, `S1`. Let `R(d, S1)` be the set of states in the planar fibre whose forward orbit keeps
every gap `>= d` and the diameter `<= S1`, and let `H` be the homographic set. Decide whether
`R(d, S1) ∩ Q^8 ⊆ H`.

Concrete first target: the explicit rational start `x0` of C5, section 4, with its regime
(floor `1/2`, size `30`). Do one of these:

* (refute P) prove `x0 ∈ R(1/2, 30)`. This needs an analytic certificate, for example an
  a posteriori validated invariant torus that passes exactly through `x0`, or a proof that the
  orbit of `x0` stays in a validated stable set. Then write the certificate class that S2 must
  admit, and state the T3 obligation for it;
* (support P) find, by exact or validated integration, a time at which `x0` hits or leaves.
  The float run to `t = 10^5` stays inside, so this is a long shot. Then attack P as a
  statement about the arithmetic of the set `R`.

Before either, write the reduction as a checked leaf: **"Under C3\*, S2(b) has class-K
certificates for every rational start of its fate iff P holds for that data."** C4 Theorem 2 and
Corollary 4 contain both directions. Only the T2/T3 bookkeeping is missing. This turns the
remainder of the core into one named sorry, `P`, in place of three.

Second priority, cheap and useful: read GMPS Propositions 6.4 and 6.5 and the Fejoz 2002
parametrisation in full. That would turn A1 to A4 from "proved-conditional" into firm refutations
of the universal forms over the reals, or show where they fail.

## 6. Open items, by name

* `spin_floor_for_all_time` (T): open. Equivalent to NB on the tail.
* `is_kind_O_empty_in_case_II` (Q_II): open for rational starts. Very likely false over the reals
  (A2, conditional).
* `NB_the_floor_on_the_compact_tail`, `ID_pair_identity_at_the_next_launch` (B5): open.
* S1 drift leaves fed by the turn margin `u*` (B5 section 7): unchecked join.
* C3*, CK-fat, CK-thin, Q-C2, M, G (C-leaves): open. The curve case of CK-thin asks whether a
  periodic orbit with a semialgebraic phase curve, `E0 < 0`, `L0 != 0` and a floor must be
  homographic. Its status is unknown.
* Literature joins: J-G (GMPS uniform floor), Fejoz planar (A3), Fejoz per-mass measure (A4),
  J-100 (A5), Meyer's theorem (C5). None has been read in full.
* Hand joins inside B2 (J2, J5, J8), B3 (J7 phase walk) and B4 (J1 to J5).

No program was run for this note. No other file was edited. Nothing was committed.
