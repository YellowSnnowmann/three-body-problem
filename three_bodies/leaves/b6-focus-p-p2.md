# b6-focus-p-p2: P2 at the actual crossing state -- verdict, strongest route, blockers

Serves the exact child **P2** of node **P** in [LEAF_B.md](../../LEAF_B.md): *at the actual
crossing state prove `Delta = v - v* = 0`, or prove zero-speed departure another way.* The
residual named with the task is a computable separation of `Delta` plus decider / rational-point
and Post-theorem joins; an open enclosure or a narrow bracket must not certify equality.

**Status: reduced, not closed. `strict_closed = false`.** This leaf judges the three attempts
`b6-focus-p-p2-a1`, `-a2`, `-a3` and keeps the strongest sound content: the exact identity, the
equivalence of the child's two readings at an admissible crossing, the exact reduction of the
child to a computable-separation question (with the rational-point existence question kept
separate), the exact bracket obstruction, and the quantitative partial results. The child itself is **neither proved nor refuted**: it is the
open `c3-p2` core, and no attempt closes it. The exact claim is unchanged; nothing below widens
it, weakens a bound, or drops a case.

Program: [the checks](b6-focus-p-p2.chem.py). It proves 26 exact scalar facts with no `sorry`,
and names six open inputs (H16, B1, B2, B3, B4, P1(b')) as `sorry`; it proves no dynamical
statement. `uv run chemlean FILE` prints
`b6-focus-p-p2: the P2 child is NOT closed. ... 6 named sorries: H16, B1, B2, B3, B4, P1(b')`
and `not finished (32 theorems; resting 6 on sorry, 16 on assumptions)`.

## 0. The exact child, made precise

Positive rational masses, `G = 1`, `E < 0`, NOHIT with floor `d`, and NOPOS (no positive-speed
escape). Fix the far body `k`, the inner pair `p`, `R = R_k`, `v = R'`, and the note-16 section
`R = S >= S0` with compact inner family `K`. At an **admissible** crossing the inner state is in
`K` and `r_p <= a`; there the critical speed `v*(d; S)` is unique (H16) and

    Delta = v - v*,      Sigma = {Delta = 0},      Z_glob = { (x0, k) : Delta_k(x0) = 0 }.

**"At the actual crossing state."** For a rational start `x0`, the `k`-th outward crossing
`x_k = (d_k, v_k)` is the image of `x0` under the time-`t_k` flow, `t_k` solving `R_k(t) = S`.
It is a **computable real** point, and it is generically irrational. The rational section family
`D_sec` of `c3-p2-s2-l1` is a decidable surrogate, not the actual crossing. So the child is the
**global** form on `D_glob`, and a rational-arithmetic certificate cannot be evaluated at `x_k`
directly.

**The child is a per-start decision, not a universal identity.** On the `v`-line `Delta = v - v*`
is zero exactly at `v = v*` and nonzero otherwise (checked:
`delta_is_zero_exactly_when_the_speed_is_the_critical_speed`). A crossing whose shot turns has
`Delta < 0`; a crossing with speed to spare has `Delta > 0`; the child asks which case the actual
start realizes. "Prove `Delta = 0`" is exactly "prove `v = v*`"; there is no third identity.

## 1. Judgment of the three attempts

| Attempt | Strongest sound content | Limit found |
| --- | --- | --- |
| **a1** | Corrects the false identity `Delta = D - Phi` to `Delta = (D - Phi)/(S(v+v*))`; the whole-numerator floor on rational section states; the implication equivalence at admissible crossings (Lemmas 1, 2); the four-blocker framing. Zero `sorry` because every dynamical step is a hand join. | Lemma 1 **assumes** the orbit is of kind P, so it proves only the implication reading; it cannot recognise a start. Its four blockers are correct, but B4-IVa (the crossing is not yet a certified object) and IVb (H16's strict margins) are scope facts, not a proof of non-closure. |
| **a2** | Independent re-derivation of the exact identity; the `D = 0` **power-law** gap `|Delta| >= (|d4|/(2M)) S^(-5/2)` (`9/224` for the circular 1:3 binary); the `V_8` ninth-power exclusion; `h^2 = 49/3456` is not a rational square; the product ansatz has a nonzero tidal term; `E < 0` admits both asymptotic speeds. | One coarse `sorry` for the whole child. Its elimination of "exact constructions" (homographic, product ansatz, restricted limit, symmetry, time reversal) is honest but does not prove non-existence; the product ansatz kills one ansatz, not all P orbits. |
| **a3** | Sharpest reduction: the two clauses of the child are one statement (Theorem 2, from P1(a) and P1(b')); the child at the actual crossing is decidable **iff** a computable separation exists (Theorem 3, re-deriving Theorem S at the child); the exact **bracket obstruction** at every radius; no finite ladder, no uniform or `S`-only separation (given `Sigma` inside the closure of the region; corrected in Step 4); equality is `Pi^0_1`, not `Sigma^0_1`. | Five named sorries (B1-B4 and P1(b')); Theorem 2/3 are hand joins on H16 and Post. Its scalar `on_the_zero_D_stratum_delta_is_minus_Phi` uses the loose `Delta = D - Phi`, false as an identity: on the stratum the correct form is `Delta = -Phi/(S(v+v*))`. The sign and the degeneration conclusion survive, because `S(v+v*) > 0`, but the equation must be read with the denominator. |

**Verdict on the three.** a3 is the strongest and is the base kept here; a2 supplies the
quantitative `D = 0` gap and the `V_8` / `l5` arithmetic; a1 supplies the identity correction and
the clean statement of the four blockers. No attempt contains an error that would close or refute
the child, and none proves it. The a3 sloppy identity is corrected below rather than inherited.

## 2. The strongest sound route

### Step 1. The exact identity

With `D(v) = S(v^2 + |b|^2/S^2) - 2K` and `Phi = D(v*)`,

    D(v) - Phi = S(v^2 - v*^2) = S(v - v*)(v + v*),

so, since `S > 0` and `v + v* > 0`,

    Delta = (D - Phi) / (S (v + v*)),     {Delta = 0} = {D = Phi},     sign(Delta) = sign(D - Phi).

This is exact for every state (checked: `delta_is_the_state_defect_over_S_v_plus_vstar`,
`the_state_defect_factors_through_the_speed_gap`). It is J-ID of
`b4-a-admission-p2-diophantine-exact`, which states it and corrects the loose
`Delta = D - Phi`. On the locus `D = 0` it gives
`Delta = -Phi/(S(v+v*))`, so `Delta = 0` iff `Phi = 0` (checked:
`on_the_zero_defect_locus_equality_is_exactly_phi_zero`). The critical defect `Phi` is a flow
limit, `Phi = S F(0) = (2S/mu_out)(E_in(inf) - E_in(0) - W(0))` (K1, section 2 of
`c3-p2-s1-l1`), so the child is exactly:
*the rational state defect equals a value that carries the whole flow to infinity.*

### Step 2. The two readings are one statement at an admissible crossing

**Theorem 2 (on H16 and P1(a), P1(b')).** Let the last outward crossing of `R = S1`, `S1 >= S0`,
be admissible. Then

    (E)  Delta = 0 at that crossing
    (Z)  R_k(t) -> infinity and R_k'(t) -> 0

are equivalent. `(E) => (Z)` is P1(a): the critical shot is unresolved forever, with `R -> inf`,
`R' -> 0`. `(Z) => (E)` is P1(b'): NOPOS, hypothesis A and `R -> inf` give `R' -> 0`, and
uniqueness of `v*` gives `v* = R'`. So "prove departure another way" proves `Delta = 0` at the
last crossing and cannot evade it. The program checks the scalar content (`Delta = 0` iff
`v = v*`) and names the limit reading as the sorry `the_last_crossing_reading_needs_nopos_and_
hypothesis_a`. This is not a recognition procedure: `R -> inf` and NOPOS are the conclusions
sought.

### Step 3. The child is exactly a computable separation

**Theorem 3 (on J6 and Theorem S of `c3-p2-s2-l1`).** On the promise `D_glob`, assume `Delta_k`
is a computable real. Then the following are equivalent:

1. the actual crossing equality `Delta_k = 0` is decidable;
2. a computable `phi(x0, k) > 0` exists with `Delta_k != 0 => |Delta_k| >= phi`;
3. a sound-and-complete computable certificate scheme for `Z_glob` exists.

`(2) => (1)`: compute `A` with `|Delta_k - A| <= phi/3` and answer "zero" iff `|A| < phi/2`.
Both signs and the exact zero are checked (`the_threshold_test_decides_a_positive_gap`,
`..._a_negative_gap`, `an_exact_zero_keeps_the_approximation_inside_half_phi`); the error
constant must stay below `1/2` (`the_error_constant_must_stay_below_half_the_separation`).
`(1) => (2)`: on "not zero" search for `|A_n| > 2^-n` and set `phi = |A_n| - 2^-n > 0`
(`the_search_value_is_positive_and_below_delta`). `(1) <=> (3)` is the certificate-scheme
equivalence of Theorem S. This is an equivalence of existence: neither side is asserted.

### Step 4. Nothing finite and enclosure-shaped can supply the missing input

**The bracket obstruction (exact).** A total rule that reads only a rational bracket
`[lo, hi]` with `lo <= 0 <= hi` is unsound at one of two values the bracket allows: if it
answers "zero" it is wrong at a nonzero `g` in the bracket; if it answers "not zero" it is wrong
at the zero value. At every radius `e > 0`, `e/2` is a nonzero value inside the bracket
(checked: `a_bracket_that_straddles_zero_holds_a_zero_and_a_nonzero`,
`no_rule_that_reads_only_that_bracket_is_sound_at_both_values`,
`every_bracket_around_a_zero_holds_a_nonzero_value`). The same obstruction applies to a limit
speed: a positive limit `c` is above `c/2 > 0` at every scale
(`a_positive_limit_speed_is_above_half_itself_at_every_scale`). So no finite enclosure, however
narrow, certifies equality. This is the exact form of the task's "narrow brackets do not prove
equality", and it is a theorem, not a slogan.

**Other impossibilities.** No open or robust predicate is sound at a point of `Sigma`
(`Delta` is affine in `v` with slope one, so every neighbourhood holds both signs). No finite
ladder certifies equality: each rung proves only `D != d_{N} S^{-N/2}`, i.e. `x not in Sigma`; an
even rung gains only `S^(1/2)` over its a-priori denominator and an odd rung gains nothing
(`an_even_rung_gains_half_a_power_and_no_more`); `{d4 = 0}` is nonempty and the `l5` point
cancels to order 8, so no uniform order `<= 8` exists and the beyond-all-orders remainder is
open. No uniform or `S`-only separation exists **provided `Sigma` meets the closure of the
admissible region**: on `D = 0` the gap is a power law that degenerates as `d4 -> 0` at fixed
large `S`, so nonzero `Delta` approaches `0`. If `Sigma` stayed out of that closure, `Delta`
would be bounded away from `0` and a uniform floor would exist, so the condition is essential.
Equality is `Pi^0_1`, not `Sigma^0_1`, so no search supplies it.

### Step 5. The quantitative partial results (what is actually excluded)

- **Rational section states.** `D` is rational with an explicit denominator: if `D != 0` then
  `|D| >= 1/(b2 d q)`; above the threshold `S^2 > C_F b2 d q` this beats the work bound
  `|Phi| <= C_F/S^2` (`C_F = 32 sqrt(2) K a^2`, Theorem 2(v) of
  `r2-g5-p2-equality-as-exact-energy-integral`) and gives `Delta != 0` with its sign. This is a
  sound semi-decision of **non-equality** only.
- **The `D = 0` locus.** With `d4 != 0` and `S > 2C5/|d4|`, FR1 gives
  `|Delta| >= (|d4|/(2M)) S^(-5/2)`, where `M = sqrt(2K)+3`; for the circular 1:3 binary this is
  `|Delta| >= (9/224) S^(-5/2)`. So the natural rational-square candidates are **provably off**
  `Sigma` by a power law (`the_zero_defect_locus_is_a_power_law_gap_away_from_sigma`,
  `the_circular_one_three_gap_has_the_rational_lower_bound_nine_over_224`).
- **The first rung.** `|Phi - d4 S^-2| <= C5 S^-3`; with `d4 != 0` it excludes `S > C5/|d4|`
  and fixes the sign (`a_cubic_remainder_gives_a_linear_threshold`,
  `a_positive_leading_coefficient_beats_a_smaller_remainder`). `d4` takes the values `9/16`,
  `0`, `-9/8` on the circular 1:3 binary, so `{d4 = 0}` is nonempty
  (`the_first_rung_coefficient_has_a_nonempty_zero_set`).
- **The degenerate `V_8` locus.** With `Phi = O(S^(-9/2))` and a nonzero rational defect of
  size `>= 1/(b2 d q)`, the state is off `Sigma` above `S^(9/2) > C b2 d q`
  (`a_nonzero_defect_on_v8_is_excluded_above_the_ninth_power_threshold`). The `l5` cancelling
  point has `h^2 = 49/3456` (section 4 of `c3-p2-s1-l5`), not a rational square, so it is not a
  rational section state (`the_l5_cancelling_spin_is_irrational`).

## 3. The exact blockers

The child remains open. Closing it requires exactly the following, and no attempt supplies any
of them.

- **B1 (computability).** `Delta_k` is a computable real at the actual, generically irrational
  crossing: H16(a,c,e,f), `J6` (a computable modulus of `v*` in `d`, open in `c3-p2-s2-l1`
  section 5), and `a7` (a computable crossing state). Conditional on note 16, a hand proof under
  review. The canonical program names this `delta_is_computable_at_the_actual_crossing`.
- **B2 (separation, the hard core).** A computable `phi > 0` valid on the whole family with
  `Delta_k != 0 => |Delta_k| >= phi`; equivalently a quantitative gap on the complement of
  `Sigma`. Open. No uniform `phi` and no `S`-only `phi` exists **provided `Sigma` meets the
  closure of the admissible region** (both shown above under that condition). If `Sigma` is
  disjoint from that closure, `Delta` is bounded away from `0` and a uniform `phi` would exist,
  so the condition cannot be dropped.
- **B3 (rational point / emptiness).** Exhibit a rational start in `Z_Q`, or prove `Z_Q` empty.
  Open in both directions: no rational `Sigma` point is known and none is excluded. This is not
  B2 and neither implies the other. A rational point gives only a **sound point verifier**
  (`accept x iff x = z`, Proposition E): it certifies that one rational point, is not robust,
  gives no verifier for the rest of the family, and does not by itself give a decider through
  Post. Emptiness makes the child vacuous on rational starts; it does not give a constant
  separation `phi = 1`, because a nonzero `Delta` at an actual (irrational) crossing can still be
  arbitrarily small.
- **B4 (Post).** A set and its complement both c.e. is decidable. Textbook; not formalised. It
  does no analytic work.
- **B0 (H16 and the scope of admissibility).** H16's compact family `K` requires inner energy
  `<= -e0 < 0` and spin `>= s_min > 0`; the LEAF_B kind-P definition imposes neither at the
  crossing (`the_family_margins_are_strict`). So the child's scope is *admissible* crossings, and
  the boundary strata (inner energy tending to 0, spin tending to 0) are outside H16 entirely.
  This is a scoping hypothesis, not a counterexample: no orbit on such a stratum is exhibited.
- **The crossing is not yet a certified object.** `p1-certified-prefix` has status **gap**
  (soundness conditional on textbook theorems and correct directed rounding; completeness only
  a hand sketch), and `p1-effective-section` is proved-conditional with seven `sorry`s and an
  effective `S0` above `10^780`. A proof at "the actual crossing state" must inherit or supply
  that location step.
- **Later crossings.** A rational start can reach `Sigma` only at its *last* outward crossing,
  which may be a later crossing with no known height. The global form additionally needs GL
  (the return-map pull-backs `P^-k(Sigma)`) and an effective height bound. `Z_Q` is
  `Sigma^0_2`, not `Sigma^0_1` (Proposition L1 of `b4-a-admission-global-p2-separation`).

## 4. Why no route in the corpus closes it

By the p-node and `CORE-c3-p2`, a proof must supply one of:

1. **Emptiness:** prove `Z = W cap Q^n` empty (no rational start of kind P). Then P is vacuous
   on rational starts, but this is not the whole-family separation `phi = 1`: the actual
   crossings are generically irrational, and a nonzero `Delta` there can still be arbitrarily
   small.
2. **A rational point:** exhibit a rational start on `Sigma` with an exact certificate. This
   gives only the sound point verifier at that point (Proposition E); it is not complete for the
   family and does not on its own give a decider through Post.
3. **A separation:** a computable `phi` valid on the whole family, i.e. a quantitative
   transcendence / height statement about `v*` off `Sigma`.

None is reached. The generic case `D != 0` is a transcendence question about the analytic
function `Phi`; algebraic-invariant certificates are proved impossible on the GMPS channel
region and open outside it (`c3-p2-s2-l5`, quoted); Pila-Wilkie gives at most sparsity, never
emptiness. A finite expansion, a narrow enclosure or any number of ladder rungs cannot do it
(Step 4).

The child's two clauses are equivalent under the node's hypotheses (Step 2), so "prove
departure another way" is not a route around the equality. The exact child is unchanged and
still open.

## 5. What the canonical program checks

`uv run chemlean three_bodies/leaves/b6-focus-p-p2.chem.py`:

```text
b6-focus-p-p2: the P2 child is NOT closed. Reduced exactly to a computable separation / rational
point; the exact bracket obstruction is checked. 6 named sorries: H16, B1, B2, B3, B4, P1(b').
three_bodies/leaves/b6-focus-p-p2.chem.py: not finished (32 theorems; resting 6 on sorry, 16 on assumptions)
```

- The 26 non-`sorry` theorems are exact: the identity and its zero/sign forms; the threshold
  test on both signs, at zero, and its sharpness; the search value; the four bracket facts; the
  `D = 0` power-law gap and `9/224`; the first-rung threshold and the `d4` values; the `V_8`
  exclusion; `49/3456` not a rational square; the product-ansatz tidal term; `E < 0` with both
  speeds; the ladder exponent gain; the strict family margins.
- `--sorries` lists exactly six: `h16_critical_speed_graph_and_trichotomy`,
  `delta_is_computable_at_the_actual_crossing` (B1),
  `a_computable_separation_for_delta_exists` (B2),
  `a_rational_point_on_the_zero_set_exists_or_not` (B3),
  `post_joins_the_two_semi_decisions` (B4), and
  `the_last_crossing_reading_needs_nopos_and_hypothesis_a`.
- `ruff check` and `ruff format --check` pass at file level. No float is used; every number is
  an exact `Fraction`, an exact integer check, or an identity on unknowns.
- `general_theorem.chem.py --sorries` was not changed, so it was not run here.

## 6. Sources, read status, and joins

| Source | Read status |
| --- | --- |
| `b6-focus-p-p2-a1`, `-a2`, `-a3` (markdown and programs) | read in full |
| `b4-x-integration-p-node`, `b4-x-integration-fix-poq-assembly`, `b4-a-admission-p2-separation-certificate`, `b4-a-admission-p3-limit-clearance-total` | read in full |
| `p1-zero-speed-iff-gap-zero`, `p2-equality-is-stable-manifold`, `p2-no-algebraic-certificate`, `c3-p2-s2-l1`, `b4-a-admission-global-p2-separation` | read in full |
| `b4-a-admission-p2-diophantine-exact` (the exact Diophantine identity J-ID) | read (sections 0 to 5: the identity, Theorem D, the work bound, the `F = 0` locus) |
| `c3-p2-s1-l1-critical-energy-expansion` (J-K1 and the `d4` closed form) | read (header and sections 0 to 2) |
| `c3-p2-s1-l5-beyond-all-orders-remainder` (the `l5` point, `h^2 = 49/3456`) | read (section 4) |
| `b4-x-integration-p2-equality` | read (header, FR1, descent, item 18) |
| `p2-rational-start-diophantine`, `r2-g5-p2-equality-as-exact-energy-integral` | read (key sections) |
| `p1-certified-prefix`, `p1-effective-section` | read (statement and status) |
| `c3-p2-s2-l6-honest-D-prime` (Proposition E, the point verifier) | read (section 3b) |
| `c3-p2-s2-l5-algebraic-certificate-exhaustion` | quoted, not read directly; used through `b4-a-admission-p2-separation-certificate` |
| note 16; notes 15, 132, 182 | **not read**; used only as the cited leaves state them |
| GMPS, BFM, Pila-Wilkie, van der Hoeven, McGehee, Chazy | **quoted, not read**; nothing here rests on them |

**Joins made by reading, no program checks them.** J-ID (the identity, re-derived from the
state defect); J-H16 (the graph, trichotomy and `R -> inf, R' -> 0` tail); J-P1 (P1(a) and
P1(b') with hypothesis A); J-FR1 (`|Phi - d4 S^-2| <= C5 S^-3`, proved on AD-1); J-K1 (the
critical defect as `E_in(inf)`); J-S (Theorem S / Post); J-N (no open, ladder or `S`-only
certificate); J-GL (the return-map pull-backs); and the reading that the actual crossing is a
flow image and not a rational section state.

## 7. Verdict

- The exact child P2 is **not proved and not refuted**. No rational start is shown to escape at
  zero speed and none is excluded.
- The strongest sound route is the a3 reduction, corrected: the child at an admissible crossing
  is exactly a computable-separation decision (with the rational-point existence question
  separate), with the bracket obstruction and the no-ladder / no-uniform-separation
  impossibilities proved, and the a2 quantitative `D = 0` gap as the only partial exclusion.
- The exact blockers are B1 (computability at the real crossing), B2 (a whole-family computable
  separation), and the separate B3 existence question (a rational zero, or emptiness of the
  rational zero set), on top of H16, the admissible-crossing / boundary scope gap, the
  certified-prefix inputs, and B4 (Post). `strict_closed = false`.
- Nothing in the corpus closes the child; the three routes of section 4 remain the only ones.
  The claim is not weakened to make any of them look nearer.

No sibling leaf and no existing proof was edited; this correction pass commits only this leaf
and its program.
