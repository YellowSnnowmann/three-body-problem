# b4-x-integration-oscillatory-itinerary: the O node as one per-start itinerary certificate

Cross-node integration leaf for node **O** of `LEAF_B.md` (O1 infinitely many returns, O2 divergent
peaks, O3 every compact transition). Kind: assembly of `o1`-`o8` and the `r2-g8-o-*` machinery.
Covers the `x-integration` residuals `x-integration-r17` and `x-integration-r71` to `r80`.

Status: **reduced.** The assembly is proved (Theorem 1, Theorem 2); the certificate it needs is
**open** for every rational start. No rational O start is decided; no node is closed. The program
`b4-x-integration-oscillatory-itinerary.chem.py` checks the arithmetic and the two logical steps;
`--sorries` on it lists six named steps, of which three are joins by reading and three are open.

## Sources and joins

Read in full for this leaf: `o1-rational-peak-obstruction`, `o2-visit-peak-time-lower-bound`,
`o4-derivative-or-sign-test-checkable`, `o5-symmetric-self-return-edge`, `o6-peaks-diverge-along-cycle`,
`o7-rational-start-on-the-infinite-orbit`, `o8-long-gap-and-tangent-histories`,
`r2-g8-o-finite-cycle-rule`, `r2-g8-o-rational-start-in-N`, `r2-g8-o-close-encounter-transitions`,
`r2-g8-o-autonomous-shift`, `r2-g8-o-n39-explicit-const`; and notes 38, 39, 41, 142, 143. Read in
part: `o3-sitnikov-prototype-model`, `r2-g8-o-sitnikov-statement`, `r2-g8-o-transversality-m3pos`,
`r2-g8-o-parabolic-manifolds-3body`, `r2-g8-o-lam-boxes`, `r2-g8-o-validated-flow`,
`CORE-c2-m1`, `CORE-c5-s2tail`. **Quoted, not read:** Sitnikov 1960;
Alekseev 1968-69; Moser 1973 Ch. 3; McGehee 1973; Chazy 1922; GMPS arXiv:2207.14351. Nothing here
rests on a quoted source except where a named `sorry` says so.

Joins made by reading, checked by no program (all named in the program):

* **H0 (note 41 section 1).** On a visit, `|W| <= C/R^4`, `|h| <= H`, and the single smallness
  `H^2/R + C/R^2 <= 1/2`. This is note 41's own force estimate. It is the input to Theorem 1 (§3).
* **J-beta (note 38/39).** `beta = 1/M - j/(2 M^2)` is the outer Kepler energy at the turn with its
  sign flipped; the scaling to note 39's scaled binding is a hand algebra step.
* **J-phase (note 39 section 4).** `alpha_+ = alpha_-` modulo one has exactly one solution, so the
  actual re-entry phase is a function of the state. This is what makes the pointwise HN2' of §5 work.

No float run is used. All constants below are rational.

## 1. The O obligation, and the target

`O1` asks for an exact start and an infinite itinerary: every chosen excursion returns safely and the
intervening times tend to infinity. `O2` asks that the return peaks diverge. `O3` asks that every
compact transition between returns, including changes of the nearest pair, be validated.

The target of the O fleet was: **a finite, exact O verifier, or a proof that no rational O start
exists.** The result here is that O is exactly one per-start certificate (§2), that this certificate
cannot be open or semialgebraic (§7), and that its existence for a rational start is open (§8). So the
target is **not met**: O is reduced to the certificate.

## 2. The itinerary certificate (the O-rule), and the assembly

An **O-rule** for a rational state `x0` is the data of `r2-g8-o-finite-cycle-rule` section 2: rational
`S1 >= 1`, `d > 0`, `lambda > 1`, `T0 > 0`; a set `N` in the section `Sigma = {R = S1, R' > 0}`
defined by a finite list of rational polynomial inequalities; a map `F(y) = phi_{tau(y)}(y)`; and
finite certificates for

* **(N1) leg:** each `y` in `N` climbs from `S1` to a peak `M(y) = max R` on its first leg, with H0;
* **(N2) trip:** `F(y)` in `N`, the flow existing to `tau(y)`, all pair gaps `>= d` on `[0, tau(y)]`;
* **(N3) growth:** `M(F y) >= lambda M(y)`;
* **(N4) time:** `tau(y) <= T0 M(y)^{3/2}`;
* **(N5) entry:** some `t* >= 0` has `phi_{t*}(x0)` in `N`, with all gaps `>= d` on `[0, t*]`.

`Accept(O-rule)` is the finite checker (`r2-g8-o-finite-cycle-rule`, `CS`).

**Theorem 1 (assembly; proved).** If `Accept(O-rule)` holds for `x0`, then the forward orbit of `x0`

1. exists for all `t >= 0`, with every pair gap `>= d`;
2. returns to the section `R = S1` at times `s_k -> infinity` (this is `Ret(S1)`);
3. has peaks `M_k -> infinity`, with `M_k >= S1 (1 + k (lambda - 1))`;
4. has `limsup D = infinity` and `liminf D <= S1 + a`, i.e. is in case **(W)** of `o1` Theorem A.

So `O1` and `O2` hold for `x0`. This is `r2-g8-o-finite-cycle-rule` Theorem 1; §4 checks its
arithmetic and §7 (semiconjugacy) is what `O3` needs for the itinerary reading.

*Proof.* Items 1-3 are the induction of `r2-g8-o-finite-cycle-rule` section 4: (N5) starts it, (N2)
carries `N` forward and gives the gap floor, (N3) gives the Bernoulli bound on peaks, and H0 via `o2`
gives a least trip time so the `s_k` do not accumulate. Item 4 is `o1` Claim 1 (`|D - R| <= r < a`)
with `Ret(S1)`. QED.

**Where `O3` enters.** `O3` validates the passage rule: that `F` is a genuine real transition and
that gaps stay above `d`. This is (N2), and it is the certificate's job. §5 fixes its honest form.

## 3. Note 41's radial bounds, re-derived (program, no join)

Note 41 section 1 asserts `-2/R^2 <= R'' <= -1/(2 R^2)` on a visit. It uses these as a hypothesis. The
program **re-derives** both ends from the same section's force estimates, so the window is a
consequence of H0 rather than an extra axiom. Radial equation at radius `R`, with `Wc = e·W` the
radial part of the tide and `hh2 = |h|^2`:

    R'' = -1/R^2 + hh2/R^3 + Wc,   |Wc| <= |W| <= C/R^4.

* Upper (`R'' <= -1/(2R^2)`): multiply by `R^2`; it says `hh2/R + Wc R^2 <= 1/2`, and the left side is
  at most `H2/R + C/R^2 <= 1/2` by H0. (program: `..._at_most_minus_one_over_twice_R_squared`)
* Lower (`R'' >= -2/R^2`): `hh2 >= 0` and `Wc >= -C/R^4 >= -1/(2R^2)` by H0. (program:
  `..._at_least_minus_two_over_R_squared`)

Both are checked in exact fractions. This closes the `o2`/`o6` dependence on the R'' window *given
H0*; H0 itself is the named join (the force estimate), not re-derived.

## 4. Peak arithmetic (o6) and the rule ratio

The program re-checks `o6`'s sandwich and its corollary, and the rule ratio:

* `the_binding_is_at_most_one_over_the_peak`: from `2 b M^2 = 2M - j`, `j >= 0`, `b M <= 1`.
* `the_binding_is_at_least_three_quarters_over_the_peak`: with `j <= H2b < S/2 <= M/2`, `b M >= 3/4`.
* `a_small_binding_bound_forces_a_high_peak`: `b0 = 3/(4T)` forces `M > T`.
* `binding_contraction_gives_peak_growth`: `b1 M1 <= 1`, `4 b2 M2 >= 3`, `mu b2 <= b1` give
  `M2 >= (3 mu/4) M1`, so the rule ratio is `lambda = 3 mu/4`, and `lambda > 1` iff `mu > 4/3`.

So **(N3) follows from a binding contraction `b(F y) <= b(y)/mu` with `mu > 4/3`** — a per-start,
non-open statement about the actual orbit, not about a box. The joins here are `o6`'s J1 (the binding
is the flipped outer energy) and J2 (`o6`'s visit bounds); the program takes them as `given`.

## 5. HN2 is unsatisfiable as posed; the replacement HN2'

O3's transition hypothesis in `r2-g8-o-close-encounter-transitions` is **(HN2)**: a finite box
certificate that the compact passage keeps all gaps `> d`, for **every** state of a phase-saturated set
`Q` (a full inner-phase circle over each slow datum).

**Proposition (HN2 fails on any `Q` that meets a hit).** `Q` is open (the delta-boxes have width) and
its phase circle is one-dimensional. The set of states whose orbit later reaches a gap `<= d`
(collision with body 1 or 2) is codimension one on the section `R = S1` and projects onto an open set
of slow data; a phase circle meets it in isolated points; and if body 3 passes body 1 on opposite
sides for two phases, the signed miss distance changes sign, so some phase collides (IVT). Hence `Q`
contains a state `y*` with a passage reaching gap `<= d`, where the floor `> d` fails. No finite cover
by boxes with floor `> d` exists. **So item 4 of `Theorem U` is vacuous as posed** — HN2 is not a mild
restriction.

The program checks the refusal logic: a cover whose every box clears `d = 1` is accepted
(`a_cover_that_clears_the_floor_is_accepted`); a cover containing one box with lower bound `<= d` is
refused (`a_cover_that_can_reach_a_hit_is_refused`), for every floor `d >= 1`
(`the_refusal_survives_any_floor`). This is the trivial direction of HN2's failure once the hit state
is in `Q`.

**Replacement HN2' (pointwise, satisfiable).** Drop the phase circle: require, for the **actual**
re-entry state of `x` (a single phase), that the compact passage keep all gaps `> d` with constants
free of the peak. J-phase (note 39 section 4) says the re-entry phase is a function of the state, so
this is a statement about one real trajectory per `x`, not a circle. A validated enclosure of that one
trajectory certifies it. HN2' covers exactly what O3 needs (the transitions of the proposed rule) and
is per-start. **This is the honest form of O3's transition hypothesis**, and it is why O3 is a
per-start problem, not a robust one.

Item (E) of `Theorem U` (the excursion floor, items 1, 2, 3, 5 of that leaf) is proved there for every
peak, by hand, with constants free of the peak; the drift lemma it rests on has its own tidal `sorry`.
The compact part is HN2', open. In the program: `the_excursion_clearance_is_uniform_in_the_peak`.

## 6. Semiconjugacy, not the false one-sided conjugacy; closure F(N) in N

**(a) Conjugacy is impossible; the correct object is a semiconjugacy.** A return map of a flow is
injective; the one-sided shift `(n_0,n_1,...) -> (n_1,...)` is not. The program gives a finite witness
(`the_one_sided_shift_is_not_injective`). So O1/O3 use

    pi : Lambda -> sequences,   pi o F = shift o pi   (a semiconjugacy),

or, weaker and sufficient for O1/O2, forward existence of one orbit per sequence
(`r2-g8-o-autonomous-shift` section 2a, `o3` section 5 item 7). Uniqueness of the itinerary is **not**
claimed; it needs a hyperbolic base map, which is not known (`J-hyp`).

**(b) Closure `F(N) in N` is (N2).** This is `HN3` of `r2-g8-o-close-encounter-transitions`, and that
leaf states it correctly: it is *M1 itself* for the fixed pair (the carried launch margin is restored
and peaks grow). It is **not** proved here and must not be replaced by `M1 = HN3`. It is part of the
certificate (N2); with it (Theorem 1) O closes, without it the induction does not run.

## 7. No open or semialgebraic O certificate can exist

**Theorem 2 (no robust O verifier).** For every O-rule set `N` with finite flux measure (`FIN`),
measurability (`MEAS`) and injectivity of `F` (`INJ`, automatic for a first-return `tau`), `N` has
section-Lebesgue measure zero in `Sigma`; the entry set into `N` has Liouville measure zero in the
shell. Hence no relatively open `N`, no continuous Lyapunov function, and no semialgebraic certificate
of the class `K` of `CORE-c5-s2tail` accepts a rational O start. This is `r2-g8-o-rational-start-in-N`
Theorem 1 and `CORE-c5-s2tail` C4.

Consequences.

* The certificate of §2 must be **non-open and per-start**: an exact periodic/parabolic orbit, an
  explicit bounded part of a hyperbolic set, an analytic torus through the exact rational point, or a
  semiconjugacy orbit. This is why the task's "non-open certificates avoiding every robustness barrier"
  is the right shape.
* Measure and dimension cannot decide rational membership (`o7` Lemma 1): a null Cantor set can
  contain `0` and miss almost every translate. So nullness of `N` does **not** exclude a rational start
  in `N`.

## 8. Why no rational O start is decided (the honest core)

The certificate of §2 requires (N1)-(N5) plus HN2' for the orbit of `x0`. `o7` splits the existence
question into three named open statements:

* **W1** uniqueness and fibre structure of the limit orbit; hand sketch only.
* **W2** a rational start on a level where a rule exists. Rational data do not give rational energy
  (`o7` item 1, `r7` section 1): `E` lies in a multiquadratic field unless a Diophantine condition
  holds. This is the first thing to settle.
* **W3** a finite invariant set proving every trip — this is O1 itself, and it is open.

**Three routes, and what each gives.**

1. *Measure/dimension:* blind to rational points (`o7` Lemma 1). No inclusion, no exclusion.
2. *Arithmetic (Liouville):* correct (`o7` Lemma 4: `|a/b - p/q| >= 1/(bq)`) but needs a rational
   approximation rate of the unknown limit point with controlled denominator, which note 143 does not
   give ("the precision can grow with the prefix"; "this approximation does not place a fraction on the
   infinite orbit").
3. *Boxes around a rational target:* circular (`o7` Lemma 3): note 143's recursion chooses its boxes
   from the inside, as outputs of the fixed point.

**Verdict.** No rational O start is shown oscillatory, and none is shown non-oscillatory. O coverage
(T3 for O) is **not** closed. It is vacuous only under a theorem "N contains no rational start", which
no leaf proves. The single most promising next step is W2: exhibit a rational start on a level where a
rule exists, or show no rational point reaches the rule's entry set.

## 9. The remaining O leaves, side by side

* **o3 (Sitnikov prototype):** the model, excursion size law `(peak)^3 = 8 n^2`, and dimension count
  are proved; the shift theorem `T` and its hypotheses H1-H4 are quoted from unread literature
  (`sitnikov_shift`, `melnikov_simple_zeros`, `parabolic_infinity_manifolds`). Nothing in the full
  problem follows from it. `o3` item 7 is the same point as §7: chaos gives no rational point.
* **o4 (derivative/sign test):** reduces clearance, transversality, pericentre and the note-143
  derivative to finite exact interval operations **plus `Lam`** (an explicit-constant box for `d(beta)`).
  `Lam` is the single non-finite input.
* **o5 (`E*`):** the self-matching symmetric edge. `E*` (a safe symmetric parabolic orbit with `Z`
  fixed by `S_*`) is open; two candidate sources (mirror-isosceles, collinear) are **refuted**
  (spin zero, unsafe). No proved return mechanism replaces it. It remains a named open step.
* **o6 (peaks on a cycle):** proved-conditional on J1, J2; its diagonal limit is fine **given** the
  single orbit of note 143 (W1).
* **o7 (rational start):** §8.
* **o8 (long gaps, tangency):** the limit-block structure theorem is proved; "an infinite passage
  splits into parabolic edges" is **false** (case (b): a bounded safe ray); the lossless O3 hypothesis
  keeps the (UG) alternative; the wrong-side tangency (sign test necessity) is open (W2 of o8).
* **r2-g8-o-close-encounter-transitions:** §5-6; items 1,2,3,5 proved, item 4 = HN2' open, HN3 = M1.
* **r2-g8-o-rational-start-in-N:** §7; `N` is null, no open certificate; entry is Pi-2.
* **r2-g8-o-autonomous-shift:** §6; the full shift is reduced to five open statements, the semiconjugacy
  form adopted.
* **r2-g8-o-n39-explicit-const:** see below.

**Note 39 `Lam` constants.** The task asks for *usable* note-39 constants. They are **not available**:
`r2-g8-o-n39-explicit-const` gives a computable `C` for `|d(beta) - d(1 - x^2/2)| <= C S^{-1/2}`,
but the constant contains `2^171` and rests on eight named `sorry`s (the largest is the finite
Kepler-flow derivative constants on a compact set). The honest statement is **computability, not
usability** (program: `note_39_lam_constants_are_usable`). This is a finding, not a closure.

## 10. Verdict

**Reduced.** Shown, by hand and checked in exact rational chemlean:

* the assembly Theorem 1 (O-rule gives O1 and O2), with Ret(S1), the Bernoulli peak bound, the o2
  least-trip-time, and the case-(W) conclusion;
* note 41's radial window re-derived from H0 (§3, program section 1);
* the o6 sandwich and the rule ratio `lambda = 3 mu/4` from a binding contraction (§4);
* HN2 unsatisfiable as posed, and the pointwise replacement HN2' (§5);
* the semiconjugacy correction and the finite witness of shift non-injectivity (§6);
* Theorem 2: no open/semialgebraic O certificate (§7).

**Not shown:** existence of an O-rule for any rational start (W2, W3); HN2' for the actual rule;
closure `F(N) in N` (HN3 = M1); usable `Lam` constants; the wrong-side tangency; the `E*` edge.

**No node closed.** O remains open. The program is clean (`uv run chemlean` reports 22 theorems, 6
resting on `sorry`, 12 on assumptions); `--sorries` lists exactly the six named steps in section 11.

## 11. The six named steps in the program

Joins by reading:

1. `note_41_section_1_gives_the_smallness_hypothesis` (H0).
2. `the_binding_is_the_flipped_outer_energy` (J-beta, notes 38/39).
3. `the_reentry_phase_is_fixed_by_the_state` (J-phase, note 39 section 4).

Open:

4. `a_rational_start_admits_an_itinerary_certificate` (the O core; W2, W3).
5. `the_excursion_clearance_is_uniform_in_the_peak` (O3 transition; HN2').
6. `note_39_lam_constants_are_usable` (open, and false as "usable").
