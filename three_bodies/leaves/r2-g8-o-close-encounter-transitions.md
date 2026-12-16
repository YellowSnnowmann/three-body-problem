# r2-g8-o-close-encounter-transitions: the passage between returns, uniform in the peak

Serves `g8-o` (node O3). Kind: new-math. Program:
`r2-g8-o-close-encounter-transitions.totum.py`.

**Status: gap (round 2 adversarial check). Items 1, 2, 3, 5 (excursion, labels, re-entry set, peak uniformity) are proved by hand modulo the drift lemma J1. Item 4 (compact passage, all gaps > d) is only assumed through HN2, and HN2 may be unsatisfiable (section 7). The statement needs three corrections (section 1).**
The excursion part is shown by hand for every peak, with constants free of the peak.
The compact part is a hypothesis (a finite certificate on a set that the excursion fixes).
The closure `F(N) in N` is not shown. It is named, and it is the one real open core.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `leaves/r2-g1-drift-bootstrap-nohit.md` (statement, sections 1 to 4) | **read.** Used as a black box: its conclusions (i) to (v), the rates, `int R^-3 dt <= c3 S^-3/2`, `R'' <= -mt/(2R^2)`. Named sorry `drift_lemma_uniform_in_B` (its own tidal input is a sorry there). |
| `leaves/o4-derivative-or-sign-test-checkable.md` sections 1 to 5 | **read.** T1 to T6, the rotation lemma, the pair-change remark. |
| `leaves/r2-g8-o-validated-flow.md` | **read.** Theorem S. Named sorry `validated_flow_is_sound`. |
| `leaves/s2-switch-gate-all-levels.md`, `s2-switch-certificate-carry.md` | **read.** Theorem A of the second is reused with `h = 1`. The gate itself is note 107, quoted (sorry `note_107_gate`). |
| `leaves/s2-jacobi-change-map.md` | **read** (statement and section 1, 2). Norm at most the golden ratio is quoted. |
| `leaves/s1-far-gaps-and-pair-identity.md` part (a) | **read.** |
| `leaves/r2-g1-drift-uniform-S-star.md` sections 3 and 4 | **read.** Source of the "no chaining" point. |
| `leaves/r2-g8-o-finite-cycle-rule.md` | **read.** The rule data, (N1) to (N5), P1. |
| `leaves/s1-spin-and-energy-drift-whole-excursion.md` | **not re-read.** Only what the drift leaves quote. Nothing here rests on it directly. |
| `notes/143-b-infinite-matches.md` sections 1, 2 | **read** (first 120 lines). |
| `notes/108-b-tail-work.md` | **headers only.** Nothing rests on it. |
| `notes/107` | **not read.** Reached through the s2 leaves. |

Hand joins (no program checks them):

* **J1.** The drift lemma, as above. Everything in section 3 rests on it.
* **J2.** The vector forms. The program checks the planar scalar identities. The step to
  vectors is by reading. The planar case is what the program shows. For space the same
  vector identity holds (BAC-CAB), not rechecked.
* **J3.** Kepler: `|u|^2 = kappa(2/r - 1/a)`, `r <= a(1+e)`, `|s|^2 = kappa a (1-e^2)`.
  Textbook, not looked up.
* **J4.** The rotation lemma of o4 section 4 (read, not rechecked) and the group law of the flow.
* **J5.** The inertial-frame reading of "the direction changes by at most theta" (section 4).
* **J6.** The dimension count of section 7. Corrected in the round 2 check: the earlier "codimension 2, so a circle misses it" count was wrong (see section 7). HN2 may be unsatisfiable.

No float run is used. A float run is a guess. None was made.

## 1. What the statement gets wrong

1. **The passage is not one certified finite flow.** Between two returns the orbit makes an
   excursion of duration about `M^(3/2)` (o2). No validated flow of o4 can cover it for all `M`:
   the tube is a finite chain of boxes, one per step, and the number of steps grows with `M`. The
   passage is two pieces. (E) The excursion from `R = S1` out to the peak and back to `R = S1`.
   It is controlled by the drift lemma, by hand, for every peak at once. (C) The compact passage from
   re-entry to the next launch. Only (C) is a validated flow. "Uses only encounters certified by
   `r2-g8-o-validated-flow`" is true of (C) and false of (E).
2. **"For every `x` in `N`" must be read over a phase-saturated set.** The inner phase at re-entry
   is the launch phase plus `n T`, where `T >= (3/2) M^(3/2) - 5 S1^(3/2)` (o2, as read in the finite
   cycle rule) and no estimate of this lemma fixes it. So the finite certificate has to hold for the whole
   phase circle over each slow datum. That is hypothesis (HN2) below. The o4 certificate, which fixes
   the match `P(q) = R p`, does not give this. It gives one phase.
3. **The pericentre bound of o4 T5 is at `beta = 0`.** It is about the limit binary. For a finite
   peak the pair is at the launch radius `S1`. The two pericentres differ by the same drift bound
   (section 5). T5 is used through that relation, with its margin.

Nothing is weakened. The `beta = 0` limit is not a passage and is not claimed to be.

## 2. Setting and hypotheses on N

Masses `m1, m2, m3`, `kappa = m1 + m2` (pair `(1,2)` after relabelling), `mt = m1 + m2 + m3`,
`G = 1`. Notation of the drift leaf: `q, u` inner, `Y, V` outer, `r, R, N = Y/R`, `h = Y x V`,
`s = q x u`, `eps`, `a`, `e`, and the eccentricity vector `b = (u x s)/kappa - q/r` (`|b| = e`).

**Constants (all fixed by the rule once, none depends on `x` or the peak).**
`a_hi > a_lo > 0`, `da`, `eta in (0,1)`, `h_max > 0`, `d > 0` the hit distance,
`S1 >= S*` with `S*` of the drift lemma. `r_min = eta a_lo / 4`.

**(HN1) Slow range.** Every `x` in `N` has `R = S1`, `R' >= 0`, the pair `(1,2)` strictly nearest,
`a in [a_lo + da, a_hi - da]`, `e <= 1 - eta`, `|h| <= h_max`, and a finite first return to
`R = S1` (a finite peak `B`). The same constants for all `x`. In particular they do not depend on `B`.
Also `d < r_min` and the launch pericentre `q0 = a(1-e)` satisfies `q0 > d + mu0` for a margin
`mu0 > 0` common to `N`.

**(HN2) Saturation.** Let `A` be the set of slow data of `N`: `(eps, s, b, h)` and the outer
direction `N`. Let `Q` be the set of states `y` with `R(y) = S1`, `R'(y) <= 0`, with

* slow data `(eps, s, b, h)` within `(d_eps, d_s, d_b, d_h)` of some point of `A`, constants of section 4;
* direction `N(y)` within angle `theta_S` of the direction of the same point of `A`;
* `R'(y)^2` within `d_R` of `R'(x)^2` for the same point;
* **inner phase (mean anomaly) arbitrary in the whole circle**;
* the launch speed ranges over the closure, that is, up to and including the parabolic value.

Then there is a finite certificate T1 to T5 of o4 (validated flow, section hit, strict
gaps `> d`, transversal exit) for the compact passage from every state of `Q`. The exit is the first
time with `R = S1`, `R' > 0`. The certificate is a finite union of boxes covering `Q`.

**(HN3) Closure.** The exit state is in `N`. (This is `F(N) in N` of the finite cycle rule, N2.)
It is **not used** by the gap statement below. It is used to say "for every trip".

## 3. The statement

**Theorem U (uniform passage).** Assume (HN1), (HN2). Let `x` be in `N` with peak `B in (S1, infinity)`.
The orbit exists from `x` to the exit state and:

1. **(Excursion floor.)** On the whole excursion every gap is `> d`:
   pair gap `r >= q(t) >= q0 - L_S`, and the other two gaps `>= 10 a_hi`, with `L_S` of section 5.
2. **(Labels.)** The pair `(1,2)` is strictly nearest on the whole excursion. So the nearest pair
   at launch and at re-entry is the same.
3. **(Re-entry set.)** The re-entry state lies in `Q`. The constants of `Q` are functions of
   `S1` and the masses only, not of `B`.
4. **(Compact passage.)** All three gaps stay `> d` on the compact passage, a strict floor given by the
   certificate. So the whole passage `F(x)` has all gaps `> d`.
5. **(Peak uniformity.)** Items 1 to 4 hold with the same constants for every peak `B`, and for the
   limit `B -> infinity` (the closure in (HN2)). No constant degrades as `B` grows.
6. **(Pair change at exit.)** The nearest pair at exit may differ from `(1,2)`. If it does, the exit state
   is written in the new Jacobi variables by the change map of `s2-jacobi-change-map`. This costs one
   factor (the norm bound) in the **description** of the exit box. It is not applied again on the next trip
   (section 6). On a gated level for body `i`, a tie between the two pairs through `i` does not
   occur at all (section 6).

Item 4 uses (HN2) and J1 only through the certificate. Items 1, 2, 3, 5 are proved below.
**What is not proved:** that (HN2) is satisfiable for any real data, and (HN3).

## 4. The excursion: slow data and outer data, uniform in B

Fix `x` in `N` and its excursion `[t0, t1]` (first return to `R = S1`; `t1` may be infinity in the
limit). By the drift lemma every time of it is good: `R >= S1`, `r >= r_min`,
`r <= 2 a_hi`, `|h| <= 2 h_max`, and `R'' <= -mt/(2R^2) < 0`, with the rates

    |eps'| <= K_eps/R^3,   |s'| <= K_s/R^3,   |h'| <= K_h/R^3,   int R^-3 dt <= c3 S1^(-3/2).

Integrating the rates gives, for every `t` on the excursion (and the same on the infinite
leg, since the bound on the integral holds for `t1 = infinity`):

    |eps(t) - eps(t0)| <= d_eps := K_eps c3 S1^(-3/2),
    |s(t) - s(t0)|     <= d_s   := K_s c3 S1^(-3/2),
    |h(t) - h(t0)|     <= d_h   := K_h c3 S1^(-3/2).

None contains `B`. This is the content of the drift lemma. Two more integrals are new here.

### 4.1 The eccentricity vector (apsidal direction)

The drift lemma bounds `a` and `|s|`. The pericentre also depends on `e`, and the *direction* of the
ellipse matters for the compact passage. With `q'' = -kappa q/r^3 + T` the unforced part of
`b' = 0` cancels (checked: `kepler_part_of_the_eccentricity_vector_cancels`), and

    kappa b' = T x s + u x (q x T) = T x s + q (u.T) - T (u.q)

(checked in the plane: `tide_part_..._double_cross_product`). Hence

    kappa |b'| <= |T||s| + r|u.T| + |T||u.q| <= 3 r |u| |T|

(`three_terms_are_at_most_three_r_u_T`). By J3, `(r|u|)^2 <= 2 kappa r <= 4 kappa a_hi`
(`r_times_speed_is_bounded_by_the_apsidal_size`), and `|T| <= 16 m3 r/R^3 <= 32 m3 a_hi/R^3`. So

    |b'| <= K_b / R^3,  K_b = 192 m3 a_hi^(3/2) / sqrt(kappa)
    (the_eccentricity_vector_rate_constant: 96 w_max m3 a_hi/kappa with w_max = 2 sqrt(kappa a_hi)),

    |b(t) - b(t0)| <= d_b := K_b c3 S1^(-3/2).

So both the eccentricity and the direction of periapsis move by `O(S1^(-3/2))`, uniformly in `B`.
This extends DR to the vector `b`. It is the one new ingredient on the inner side.

### 4.2 The outer direction and the radial speed

`N' = (h x N)/R^2` (J2), so `|N'| = |h|/R^2` and the angle swept is at most `int |h|/R^2 dt`.
Now `R'' <= -mt/(2R^2)` and `R'(t0) >= 0`, so `R` is strictly concave. It rises to the peak `B`
(or forever) and returns once. On either branch, with `rho` the radius,

    R'^2/2 = int_R^B (-R'') d rho >= (mt/2)(1/R - 1/B),   so   R'^2 >= mt (1/R - 1/B).

Then (outbound leg, the inbound leg is the same)

    int dt/R^2 = int_S^B dR / (R^2 |R'|) <= (1/sqrt(mt)) int_S^B dR / (R^2 sqrt(1/R - 1/B)).

Put `R = B x`. The integral is `B^(-1/2) int_(S/B)^1 x^(-3/2)(1-x)^(-1/2) dx = 2 B^(-1/2) sqrt((B-S)/S)`,
since `d/dx[-2 sqrt((1-x)/x)] = x^(-3/2)(1-x)^(-1/2)` (squares checked:
`the_antiderivative_for_the_angular_integral`). Its square is `4(B-S)/(B S) < 4/S`
(`the_angular_integral_is_below_the_B_free_value`). So `int dt/R^2 <= 4/sqrt(mt S1)` over both legs, for
every `B`, and the bound is the same at `B = infinity`. With `|h| <= 2 h_max`:

    swept angle <= theta_S := 8 h_max / sqrt(mt S1)       (the_swept_angle_bound)

The re-entry direction is within `theta_S` of the launch direction. This decays like `S1^(-1/2)` and has
no `B`. Note the rate: it is the slowest constant here. It sets the size of the `Q` box.

For the radial speed: on the good interval `Lambda <= 3/2`, so `R'^2 <= 3 mt/R`, and with `|h| <= 2 h_max`,
`R >= 16 h_max^2/mt` we get `|V|^2 <= 4 mt/R` (`the_outer_speed_square_is_at_most_four_mt_over_R`).
`d(|V|^2/2 - mt/R)/dt = V.U` with `|U| <= 12 mt r^2/R^4 <= 48 mt a_hi^2/R^4`. Since `R` is the same at both
ends, `||V_re|^2 - |V_0|^2| <= 2 int |V||U| dt <= 192 mt^(3/2) a_hi^2 c3 S1^(-3)`
(`the_outer_energy_drift_is_of_order_S_to_the_minus_3`, with `R^(-9/2) <= S1^(-3/2) R^(-3)`). Then
`R'^2 = |V|^2 - h^2/R^2` moves by at most `d_R := 192 mt^(3/2) a_hi^2 c3 S1^(-3) + 4 h_max d_h / S1^2`.
Again no `B`.

## 5. Proof of Theorem U, items 1, 2, 3, 5

**Item 2 (labels).** Conclusion (v) of the drift lemma: the other two gaps are `>= R - 2 a_hi >= 10 a_hi`
and the pair gap is `r < 2 a_hi`. (Far-gaps part (a): `|x3 - xi| >= R - c r`, `c < 1`.) So the pair `(1,2)`
is strictly nearest for all times of the excursion. It is the nearest at launch (HN1) and at re-entry.

**Item 1 (floor).** `r(t) >= a(t)(1 - e(t)) =: q(t)` (J3, `eps < 0` by `a >= a_lo`). Write
`q = a(1-e)`. From section 4: `|a(t) - a0| <= da_exc` where `da_exc = 2 a_hi^2 d_eps/kappa`
(`the_axis_changes_at_most_in_proportion_to_the_energy`), and `|e(t) - e0| <= |b(t) - b(t0)| <= d_b`.
Since `q2 - q1 = (a2 - a1)(1 - e2) + a1 (e1 - e2)` (`pericentre_difference_splits`) and `0 <= 1 - e2 <= 1`,

    q(t) >= q0 - L_S,    L_S := 2 a_hi^2 d_eps/kappa + a_hi d_b = C_q S1^(-3/2)

(`the_pericentre_loss_is_small`). Take `S1` so large that `L_S < mu0`. Then `r >= q > d`. A second,
independent form: `q = s^2/(kappa(1+e)) >= s^2/(2 kappa)` (`pericentre_from_the_spin_alone`), which needs
only the spin drift `d_s`. Either gives `r > d`. The far gaps are `>= 10 a_hi >= 10 d` since `d < r_min <= a_hi`
(`the_excursion_keeps_every_gap_above_d`). All gaps are strictly `> d` on the excursion.

**Item 3 (re-entry set).** At `t1`, `R = S1` and `R' <= 0` (strictly, by concavity). Section 4 gives the slow data, the
direction and `R'^2`, all within the stated distances of those at launch, with constants in `S1` and the masses.
The inner phase has no bound. So `y(t1)` is in `Q`. By definition `Q` is the union over `A`, so it contains
the re-entry state of every `x` in `N` and every peak at once. `B` appears nowhere.

**Item 5 (uniform in the peak).** Every constant of sections 4 and 5 is `C S1^(-3/2)` or `C S1^(-1/2)` or
`C S1^(-3)` with `C` in the masses and in `(a_lo, a_hi, eta, h_max)`. They do not contain `B`,
`R'(t0)` or the sign of the outer energy (the drift lemma says the same). So the sets
`Q(B)` are all inside one set `Q`, and `Q` is compact and contains the parabolic limit (the speed
closure in (HN2)). A larger `S1` only improves every constant (`the_constants_only_improve_when_S_grows`).
That is the whole of the uniformity. The statement "as peak -> infinity the constants do not degrade" is:
the excursion contributes a **peak-free** perturbation of the launch data, and the compact passage sees
only the re-entry state, so it sees the peak through `Q` and nothing else.

**Item 4** is HN2 and Theorem S (`validated_flow_is_sound`): every state of `Q` is in a certified box, the true
flow stays in the a-priori boxes, the lower bound of every gap on each box is `> d` (T2), and the
exit section is crossed once and transversally (T3). QED, given J1, J2, J3 and the sorries named.

## 6. Pair change in the compact passage

The certificate T2 is **label-free**: it bounds all three gaps on every box. It never uses which pair is
nearest. So a change of the nearest pair inside the compact passage does not touch items 1 to 4.
The label only enters where the section `R = S1` and the Jacobi variables are defined, that is, at the
exit. Three facts.

* **Coordinates, once.** If the strictly nearest pair at exit is `(1,3)` (far body 2), the exit
  state is written by the map `(q, Y) -> (q', Y')` of `s2-jacobi-change-map`. Its norm (weighted forms
  on the two sides) is at most the golden ratio (read). The exit box is widened by at most that factor,
  **once**. It is then compared with the stored box `N_(13;2)`, which is a fixed set of the rule
  (`N` is the union over labels). The widened box is not carried to the next trip, so factors do not
  multiply (`the_jacobi_change_is_a_one_time_factor`). Under HN3 the next trip starts from a point of
  `N`, with the fresh constants of HN1.
* **No additive loss.** The additive loss of `s2-switch-certificate-carry` section 4 and the inherited
  margin of `r2-g1-drift-uniform-S-star` section 4a come from carrying a margin from the previous
  re-entry state. Here nothing is carried: the margin of the next launch is the margin of `N` (HN1), and
  the passage is shown to land in `N` (HN3). That is where the difficulty goes. It is not removed.
* **Gate.** On a level gated for body `i` (12 of 195 levels, 26 level-body pairs, h = 1 and
  h = 1.002 alike, quoted), a change of the nearest pair between `ij` and `ik` passes through a tie
  `r_ij = r_ik = p` with `r_jk >= p`. The tie is inside the band with `hg >= 1`. The gate says
  `r_jk < t p`, `t < 1`, but `r_jk >= p > t p` (`a_gated_tie_is_impossible`). So on those levels the two pairs
  through the gated body never exchange nearest status. The changes `ij -> jk` and `ik -> jk` stay.
  On 183 levels the gate says nothing. There the certificate is label-free and the argument above is all
  there is. Join: the gate (`note_107_gate`), and that the nearest pair is continuous in time (a change needs a tie).

## 7. Is (HN2) satisfiable? What it asks

(HN2) asks for a finite certificate over a set that includes a full circle of phases for each slow
datum. Two points.

* **Adversarial correction (round 2 check).** An earlier version argued here that a collision of body 3
  with body 1 or 2 is codimension 2, so a one-parameter phase circle generically misses it. That count is
  wrong. It forgets time. The set of states whose orbit later collides is codimension 1 on the section
  `R = S1` (codimension 2 in position, plus one parameter for the time of the collision). A phase circle is
  one-dimensional, so it generically meets that set in isolated points, and the set projects onto an open
  set of slow data. Also, if along the circle body 3 passes body 1 on one side for some phases and on the
  other side for others, the signed miss distance changes sign, and by the intermediate value theorem some
  phase collides. `Q` is open (the delta boxes have positive width), so HN2 as stated is **false for any
  `Q` that contains a colliding orbit, whatever `d` is**, and it may be unsatisfiable for deep encounters.
  So HN2 is not a mild restriction. It is a strong hypothesis that has to be checked for the explicit
  rule, and for the deep passages it probably fails. Nothing in this leaf shows it can hold. (A hand count,
  not a proof either way.) Item 4 of Theorem U is therefore only as good as HN2, and may be vacuous.
* The o4 certificate treats one phase (the match). So (HN2) is a different, larger finite check. It
  needs a cover of `Q` by boxes. By compactness of `Q` and continuity of the flow, a finite cover exists
  **if** every state of `Q` has a floor `> d` and a transversal exit. The existence of a state-wise
  floor is the whole content and is not shown. Named sorry `compact_certificate_on_saturated_set`.

The near-parabolic end of `Q` is not singular: the compact passage starts at `R = S1` and is analytic in the
launch speed across the parabolic value. All the singular behaviour (peak at infinity) is in (E), where
the bounds are `B`-free.

## 8. The pericentre of T5

T5 certifies the pericentre `q_lim > d` of the limit binary at `beta = 0`. The exact parabolic leg from
`S1` to infinity is an excursion with `B = infinity`: the drift lemma applies (it allows `t1 = infinity`),
so the limit elements exist (the integrals converge) and differ from the elements at `R = S1` by at most
`d_eps, d_s, d_b`. So `|q_lim - q0| <= L_S` by the same chain as in item 1. Hence a T5 margin `mu_5`
and `L_S <= mu_5/2` give `q0 >= d + mu_5/2`, which is HN1 with `mu0 = mu_5/2`. Conversely HN1 with
`mu0 > L_S` gives `q_lim > d`. T5 and the launch pericentre are the same statement up to `L_S`.

## 9. Verdict and what is left

**proved-conditional.** Shown by hand (and by scalar checks in the program):

* items 1, 2, 3, 5: the excursion keeps all gaps `> d`, the pair label, and puts the re-entry
  state in a set `Q` with constants free of the peak, including `B = infinity`;
* the vector extension of DR to the eccentricity vector (section 4.1);
* the uniform bound `int dt/R^2 <= 4/sqrt(mt S1)` (section 4.2), hence the swept angle;
* the use of the Jacobi change and the gate (section 6): one factor in the description, no chain.

The program: `uv run totum` says 25 theorems, 6 resting on sorry, 17 on assumptions
(not "finished"). `--sorries` lists exactly: `drift_lemma_uniform_in_B`, `validated_flow_is_sound`,
`compact_certificate_on_saturated_set`, `note_107_gate`, `closure_of_the_passage_map`. (The sixth theorem
resting on sorry is the assembly.) `general_theorem.totum.py` was not touched and its `--sorries` was not run.

Strictly smaller statements left:

1. **`closure_of_the_passage_map` (HN3).** The exit state is in `N` again, the launch margin `J >= j_*` is
   restored (O1 to O4 of the uniform-S-star leaf), and peaks grow (N3). The open core. Not a gap
   in this lemma only: it is M1.
2. **`compact_certificate_on_saturated_set` (HN2).** A state-wise floor on `Q` and a finite cover. Needs an
   explicit rule `N`.
3. **The drift lemma's tidal input** (sorry in `s1-tidal-force-...`) and its vector forms (J2).
4. **Validated flow** (J1 to J4 of `r2-g8-o-validated-flow`), the code that computes the checks.
5. **The gate** (note 107) and the table.
6. **Explicit values** `S*`, `C_q`, `theta_S` for a given level. Not computed.
7. **The inertial reading** (J5): the compact passage depends on the direction relative to the inner orbit.
   The rotation lemma of o4 moves the whole state, so the box `Q` may be taken modulo rotation. The
   relative angle changes by at most `theta_S + d_b`. Hand.

Not done: tests, ruff, `--sorries` on `general_theorem.totum.py` (told not to).
