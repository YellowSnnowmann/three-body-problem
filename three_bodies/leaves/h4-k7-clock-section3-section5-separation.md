# h4-k7-clock-section3-section5-separation

**Lemma (scope of the (3)/(b') core).** Note 89 statement (2) — the small-floor sufficient
condition, with its hypothesis `d <= 1/2`, the lifted-angle clock of note 89 section 3
(`X = 1 - rho r`, `Z = sqrt(rho) y`, `theta' < 14 lambda`), and its conclusion `e > 1 - rho d >
.49` — and note 89 section 5's **general** claim, that for any fixed negative energy respecting
`d` forever with a strictly nearest binary far from the third body `a` stays between positive
bounds, are used by **no leaf** of the (3)/(b') chain. That chain uses note 89 condition (1),
the section-2 control, statement (3), and section 5's *displayed* inequality — which is exactly
(3) multiplied by `a` (K5), algebra from (3), not the general bound. Hence closing the (3)/(b')
core does not close note 89 statement (2) or section 5's general bound, and "close note 89" must
be read as (3)+(b') only, or those are separate obligations.

Status: **proved-conditional.** The scope claim is a complete reading audit plus a
machine-checked algebraic kernel; the audit is a join made only by reading (sections 3, 3.5), so
the leaf is not strictly closed, and cannot be (section 8). No mathematical step of this leaf is a
`sorry`. No second agent has repeated the audit.

## What this pass adds to the previous attempt

The earlier attempt established the scope, the kernel, and the obstruction. This pass does not
repeat that reduction; it (1) **extends the audit from the (3)/(b') chain to every note-89
consumer in the tree** (section 3.5), so the honest claim is "no note-89 consumer", not "no chain
leaf" (section 5 names the one exception: Strategy 2's lifted branch re-uses section 3's method);
(2) adds the **decisive machine-checked separation theorem G** — the two
sufficient conditions are strictly incomparable (one direction needs positive tide, the converse
holds at zero tide), so a proof of the core genuinely cannot
substitute for a proof of (2), and the separation is substantive rather than a relabelling
(section 4); (3) **sharpens the obstruction to a metatheorem with one named irreducible read**
R0', in the style of [h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md) (section 8);
(4) states the two halves of the claim as different logical types and says exactly which is
condition-dependent and which is boundary-blocked (section 7).

## Joins by reading, and sources

Every item is **read**, not machine-checked, unless marked.

* **Note 89** [89-b-binary-clock.md](../notes/89-b-binary-clock.md), sections 1 to 5: **read in
  full.** Section 1 gives the two separate sufficient conditions (2) and (3) and condition (1);
  section 2 is the control common to both; section 3 proves (2); section 4 proves (3); section 5
  gives the displayed physical inequalities and the general `a`-bound.
* **The twenty-one chain leaves** (section 2): **read** — each one's statement, source/joins
  list, and note-89 use. Read in full: [r2-g6a-clock-lemma](r2-g6a-clock-lemma.md),
  [r2-g6a-hit-test-contrapositive](r2-g6a-hit-test-contrapositive.md),
  [r2-g6a-hypothesis-check](r2-g6a-hypothesis-check.md),
  [r2-g6a-constants-rational-check](r2-g6a-constants-rational-check.md),
  [r3-k7-clock-anchor-hit-test](r3-k7-clock-anchor-hit-test.md),
  [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md), and
  [r2-g6a-units-dictionary](r2-g6a-units-dictionary.md).
* **This run's direct family** (the core's actual route, section 2.5): the six
  `h4-k7-clock-direct-*` leaves, **read**;
  [h4-k7-clock-direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md) in full. Its
  section 10 states the non-use directly.
* **The consumer set of note 89** (section 3.5): the leaves that cite note 89 — found by
  searching `three_bodies/leaves/` for its path **and** for the phrase "note 89" — each **read**
  at the point where it cites note 89.
* **H-ROUND3.md k7**, **[CORE-H-k7-clock](CORE-H-k7-clock.md)**, **[H-README.md](H-README.md)**:
  **read**.
* **The Strategy-2 lifted leaves** [h4-k7-clock-lifted-hit](h4-k7-clock-lifted-hit.md),
  [h4-k7-clock-lifted-periapsis](h4-k7-clock-lifted-periapsis.md), the assembly
  [h4-k7-clock-two-clock-cover](h4-k7-clock-two-clock-cover.md), and the element tube
  [h4-k7-clock-element-tube](h4-k7-clock-element-tube.md): **read** (section 5).
* **chemlean's language**: `chemlean/docs/specs/language.md`, `certificates.md`, and the atom
  analysis in [h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md): **read**, for the
  obstruction.
* No outside paper. No float is used. Nothing here rests on a quoted source.

## 1. Note 89's five parts, and its two regimes

Note 89 section 1 gives two **separate sufficient conditions** for a gap below the hit distance
`d` by time 7: (2) and (3). Section 2 is the control (bootstrap) common to both. The rest splits:

| Note 89 | What it is | The clock, or argument | Uses `d <= 1/2`? |
|---|---|---|---|
| s.1 (3) | the d-free hit test | none: `1 - sqrt(1-\|s0\|^2) + 157 lambda < d` | **no** |
| s.1 (2) | the small-floor hit test | needs the section-3 clock | **yes** |
| s.3 | the proof of (2) | lifted angle `(X,Z)`, `theta' < 14 lambda`, majorant `/.94` | **yes**: `e > 1 - rho d > .49` |
| s.4 | the proof of (3) | regularised ODE `dtau/dt = 1/r`, `r_tautau + r = 1 + f`, Duhamel | **no** |
| s.5 (a) | general `a`-bound | energy, `r >= d`: `a >= d/2`, energy bounds `a` above | no (different hypotheses) |
| s.5 (b,c) | `D = R/(2a)`; displayed inequalities | (3) multiplied by `a` | no |

Note 89 itself says the code "uses (2) for small floors and (3) elsewhere" (lines 46-47). The two
clocks are different objects: section 3 differentiates the lifted angle `theta`; section 4 uses
`tau(t) = int_0^t ds/r(s)` and the linear oscillator.

## 2. The (3)/(b') chain, defined

The chain is the set of leaves that establish note 89 (3) and h12's inner floor (b'), with their
antecedents, as indexed by H-ROUND3 k7 together with the G6a antecedents in H-ROUND2. Its root is
the contrapositive of (3), `a(1-e) >= d_phys - 2512 gamma a^4/R^3`
([r2-g6a-hit-test-contrapositive](r2-g6a-hit-test-contrapositive.md),
[r2-g6a-inner-floor-from-periapsis](r2-g6a-inner-floor-from-periapsis.md)), together with (b')
`eps(t) >= -1/2 - C' p^2`. Its leaves are the twenty-one

* **r2-g6a (10)**: kepler-identities, tide-bound, bootstrap, constants-rational-check,
  units-dictionary, clock-lemma, hit-test-contrapositive, hypothesis-check, window-geometry,
  inner-floor-from-periapsis;
* **r3-k7-clock (11)**: duhamel, integrated-twice, turn-integrals, regularised-ode,
  tide-field-bound, energy-drift, continuation, anchor-hit-test, eccentricity-window,
  apoapsis-counterexample, inner-floor-assembly.

Leaves that only **consume** the chain (h12, h14, h311, h15, h323, h774) are outside it.

**Units and `d`.** The chain works in note 95 units (inner parameter 1, floor 1); in note 89 axis
units the hit distance is `d = 1/a95`
([r2-g6a-units-dictionary](r2-g6a-units-dictionary.md) section 4).

## 2.5 This run's direct family is the same chain, re-derived

The core as it now stands ([CORE-H-k7-clock](CORE-H-k7-clock.md)) uses the six
`h4-k7-clock-direct-*` leaves, which re-derive the chain's read joins from condition (1) and the
Sundman/tau clock (note 89 section 4). They are the *same (3)/(b') content*.
[h4-k7-clock-direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md) section 10: "Not
note 89 (2), its section 3 lifted-angle clock, or its section 5 general `a`-bound. 'Close note 89'
is read here as delivering the periapsis floor, the energy floor and the physical periapsis and
spin inequalities … which is exactly the anchor conversion"; line 193: "`d <= 1/2` (needed by note
89 (2)) is never used." `direct-input-packet` line 319: "The proofs of note 89 sections 2 to 4
are not used" (they are re-derived). So the direct route uses only (1) and (3).

## 3. Audit: the chain's and the tree's note-89 inputs

The rule: a leaf "uses" a clause only if the clause is a hypothesis or a derivation step of that
leaf's conclusion. Reading a section for a consistency check, or quoting and declining it, does
not count.

| Leaf | Note 89 use | (2)? | s.3 clock? | s.5 general? |
|---|---|---|---|---|
| kepler-identities | s.2 identities, by algebra | no | no | no |
| tide-bound | s.2 (`\|T\| <= lambda r`), redone | no | no | no |
| bootstrap | s.2 (first-exit control) | no | no | no |
| constants-rational-check | arithmetic of s.2-5 (consistency check) | numbers only | numbers only | numbers only |
| units-dictionary | s.1,s.2 symbols; flags (2)'s range (s.6 item 3) | no | no | no |
| clock-lemma | **s.4**; "its section 3 is not used" | no | no | no |
| hit-test-contrapositive | **s.1,2,4**; "section 3 … is not used" | no | no | no |
| hypothesis-check | s.1 (condition (1)); s.5 read | no | no | **declines it** |
| window-geometry | s.1 window length | no | no | no |
| inner-floor-from-periapsis | uses the (3) contrapositive | no | no | no |
| duhamel, integrated-twice, turn-integrals | **s.4** calculus | no | no | no |
| regularised-ode | **s.4** (note 95 units) | no | no | no |
| tide-field-bound, energy-drift | s.2, redone | no | no | no |
| continuation | assembles **s.4** | no | no | no |
| anchor-hit-test | (3*) in note 95 units; s.6: "(2), `d <= 1/2` are not used" | **no** | no | no |
| eccentricity-window | (3) forward/backward; window clause | no | no | no |
| apoapsis-counterexample | drift (s.2); refutes the unconditional `e` bound | no | no | no |
| inner-floor-assembly | (b') from hit test and drift | no | no | no |

Five quotes make the chain audit exact:

**(i)** [r2-g6a-hit-test-contrapositive](r2-g6a-hit-test-contrapositive.md): "Section 3 (the
clock used for (2)) is not used."

**(ii)** [r3-k7-clock-anchor-hit-test](r3-k7-clock-anchor-hit-test.md): "Note 89's other
conditions (its (2), `d <= 1/2`) are not used."

**(iii)** [r2-g6a-clock-lemma](r2-g6a-clock-lemma.md): "Its section 3 is not used."

**(iv)** [r2-g6a-constants-rational-check](r2-g6a-constants-rational-check.md): "The derivations
of note 89 are not checked here"; only the section-4 constants (`39.2, 157, 6.53`) and the
section-5 scaling (`2512 = 157*16`) are consumed.

**(v)** [r2-g6a-hypothesis-check](r2-g6a-hypothesis-check.md): "Its other claim, that `a` is
bounded between positive constants in the general setting, is not needed and is not proved here."

## 3.5 The audit extended: every consumer of note 89

The earlier attempt scoped the non-use to the chain. The **consumer set** is the .md leaves that
cite note 89 — found by searching `three_bodies/leaves/` for the note's path **and** for the
phrase "note 89" (several leaves cite it by name). The k7 family and the judge's file are covered
in §2, §2.5 and §5: no k7 leaf outside the chain that cites note 89 takes (2), the section-3
clock or section 5's general bound as a premise; each such leaf takes condition (1), re-derives
or quotes statement (3) with its section-4 clock, or uses section 3's clock as Strategy 2's
lifted clock
([calculus-base-one-place](h4-k7-clock-calculus-base-one-place.md) section 10 states this
directly). The consumers that do anything beyond quoting statement (3) — each read at the point of
citation — are:

| Consumer | Where it cites note 89 | (2)? | s.3 clock? | s.5 general? |
|---|---|---|---|---|
| [h12](h12-nearest-pair-trapped.md) | (3), quoted only (H-README item 8) | no | no | no |
| [h14](h14-inner-eccentricity-band.md) J1 | (3) contrapositive at `D = R/(2a)` | no | no | no |
| [h311](h311-floor-small-eccentricity.md) J1 | (3) and its section-5 *display*; derives (1) itself | no | no | no |
| [h774](h774-apsidal-angle-contradiction.md) J5 | needs note 89 (3) (H-README item 7) | no | no | no |
| [h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md) | (3) "quoted only, not read … not used here" | no | no | no |
| [h41-section-chart-uniform](h41-section-chart-uniform.md) | "only quoted, through notes 183 and 184" | no | no | no |
| [s1-escape-and-return-endpoint-hypotheses](s1-escape-and-return-endpoint-hypotheses.md) | reads s.5; **declines** it ("a state bound, not a bound on change") | no | no | **declines it** |
| [s1-far-gaps-and-pair-identity](s1-far-gaps-and-pair-identity.md) | **checks** a step of s.5 (`near_miss_bound_note_89`) | no | no | no (audits it) |
| [h4-k7-clock-lifted-hit](h4-k7-clock-lifted-hit.md), [h4-k7-clock-lifted-periapsis](h4-k7-clock-lifted-periapsis.md) | note 89 section 3's lifted-angle clock, **as method** (§5) | no | **method only** | no |
| [s2-validated-segment-floor](s2-validated-segment-floor.md), [a5-kepler-state-table](a5-kepler-state-table.md) | cite note 89 only to say it was **not read**; nothing rests on it | no | no | no |

Two readings sharpen the picture without changing it:

* `s1-far-gaps-and-pair-identity` **audits** note 89 section 5's use of the periapsis test
  (proves the valid direction `p >= d - delta => J >= -2 kappa delta`), but it does not **use**
  the general `a`-bound; it verifies a step of the note's own argument. This is a *check*, like
  `constants-rational-check` checking the note's numbers.
* `s1-escape-and-return-endpoint-hypotheses` reads section 5 and **declines** it as insufficient
  for its own need (it wants a drift bound DR, "not a bound on change along the excursion"). So
  it too neither uses nor implies the general bound.

The remaining consumers likewise take nothing outside the allowed inputs. **Statement (3) only**,
quoted or marked unread: [h314-slow-drift-per-revolution](h314-slow-drift-per-revolution.md),
[h322-limit-secular-equations](h322-limit-secular-equations.md),
[h323-diagonal-neighborhood](h323-diagonal-neighborhood.md),
[h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md),
[h4-k6-herman-geometric-exactness](h4-k6-herman-geometric-exactness.md),
[r2-g3-slice-not-parallel-to-L-along-segments](r2-g3-slice-not-parallel-to-L-along-segments.md),
[r2-g4-exactness-period-join](r2-g4-exactness-period-join.md),
[r2-g6c-h61-centred-action-identity](r2-g6c-h61-centred-action-identity.md),
[r2-g6c-h61-prefix-bounds](r2-g6c-h61-prefix-bounds.md) (which quotes only section 5's
*displayed* inequality), [r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md),
[h13-slow-binding-rate](h13-slow-binding-rate.md); reads note 89 only through the lifted branch,
not (2): [h5-mech-k7-i13](h5-mech-k7-i13.md). **Note 89 not used:**
[h11-diameter-from-spin](h11-diameter-from-spin.md). **Not read:**
[m0-pair-floor-from-spin](m0-pair-floor-from-spin.md). **Sections 3-4 read and not used:**
[s1-averaging-remainder-many-revolutions](s1-averaging-remainder-many-revolutions.md). None of
these takes (2), the section-3 clock, or section 5's general bound as a hypothesis or a derivation
step.

**Conclusion of the extended audit.** Statement (2) and
section 5's general `a`-bound are used by **no leaf anywhere in the tree**, not only by no chain
leaf; the section-3 lifted-angle clock is used only by Strategy 2's lifted branch, and only as a
method (§5). The only note-89 inputs used anywhere by the core are condition (1), statement (3)
(with its section-4 clock), and section 5's displayed inequality — the last being (3)·`a`.

## 4. The machine-checked kernel

Checked by [h4-k7-clock-section3-section5-separation.chem.py](h4-k7-clock-section3-section5-separation.chem.py)
(13 theorems, no `sorry`).

**(K1) Co-regionality at zero tide.** Note 89 (2)'s conclusion is `(|s0| + 29 lambda)^2 < d (2 -
(1+15 lambda) d)`; (3)'s is `1 - sqrt(1 - |s0|^2) + 157 lambda < d`. At `lambda = 0` both reduce
to the **same** inequality `s0^2 < d (2 - d)`, because `d (2 - d) = 1 - (1 - d)^2` (program
`two_and_three_cut_at_the_same_place`; `1 - sqrt(1-s0^2) < d` is `s0^2 < d(2-d)` for `0 < d <= 1`
by monotonicity of `u -> u^2`).

**(K2) Inapplicability on the chain.** [r2-g6a-hypothesis-check](r2-g6a-hypothesis-check.md) step
(a) gives `1/2 <= a <= 2` on the h12 prefix; with `d = 1/a`, `d <= 1/2` holds iff `a = 2`
(programs `chain_floor_is_inverse_axis`, `floor_half_meets_the_chain_only_at_axis_two`). At
`a = 3/2`, `d = 2/3 > 1/2` (`chain_floor_at_three_halves`). So (2)'s hypothesis holds at exactly
one slice of the chain, `a = 2`.

**(K3) The floor is the only obstruction.** At `lambda = 0`, `d = 3/4`, `s0 = 3/5`, (2)'s
conclusion **holds** (`9/25 < 15/16`) while its hypothesis **fails** (`3/4 > 1/2`), and (3)
certifies the same data (`1/5 < 3/4`) (programs
`the_floor_is_the_only_obstruction_at_three_quarters`, `section_three_holds_beyond_half_floor`).
At the meeting slice `a = 2`, `d = 1/2`, `s0 = 0`, both certify (`both_tests_apply_at_the_meeting_axis`).

**(K4) Section 3's step needs the floor.** `e > 1 - rho d > .49` at `rho = 1.015` is `.4925` at
`d = 1/2` but `.23875` at `d = 3/4`, so the section-3 clock cannot be reused when `d > 1/2`
(program `section_three_needs_half_floor`).

**(K5) Section 5's displayed inequality is (3) times `a`.** With `lambda = 16 gamma a^3/R^3`,
`a (1 - e0 + 157 lambda) = a (1 - e0) + 2512 gamma a^4/R^3` (program
`section_five_inequality_is_section_three_times_a`; `157*16 = 2512`, `8*2512*16 = 321536`). It is
algebra from (3).

**(G) The two tests are strictly incomparable — the decisive fact (one direction needs positive
tide, the converse already fails at zero tide).**
`157 > 29` (`the_three_side_constant_exceeds_the_two_side_constant`), and at `d = 1/2`, `s0 =
4/5`, `lambda = 1/1000`, (2) certifies a hit, `(829/1000)^2 = 687241/1000000 < 597/800`, while (3)
**fails**, `1 - 3/5 + 157/1000 = 557/1000 >= 1/2 = d`
(`two_certifies_where_three_fails_at_half_floor`). Combined with K3 (where (3) certifies and (2)
is inapplicable), **neither sufficient condition implies the other.** So the separation is not a
relabelling: there are admissible inputs, inside (2)'s own floor range, that (2) certifies and
(3) does not. A proof of the core — which delivers (3), never (2) — therefore has nothing to say
about those inputs, which is exactly why closing the core does not close statement (2).

## 4.5 The content half is machine-checked too

Beyond the kernel, the chain's *content* is derived **from (3\*)** and the h12 data alone:

* [r3-k7-clock-anchor-hit-test](r3-k7-clock-anchor-hit-test.md) proves in one theorem
  `the_anchor_hit_test_in_95_units` that (1) `1/2 <= a <= 2`, (2) `a(1-e) >= 1 - theta`, (3)
  `eps(t0) >= -1/2 - C0 p^3` follow from the h12 data with the output of (3\*); its one named
  sorry is (3\*) itself.
* [h4-k7-clock-two-clock-cover](h4-k7-clock-two-clock-cover.md) proves (b') `eps(t) >= -1/2 - C'
  p^2` from (PERI) and the energy-drift leaf.

So the chain's content uses (3) and the h12 data and nothing of (2)/section 3/section 5-general;
the derivation is machine-checked modulo the single named sorry (3\*). This is the **mathematical**
half of the separation: it says the core's conclusion is derivable from a hypothesis list that
**excludes** (2), the lifted clock, and the general bound.

## 5. Boundary note: the lifted branch uses section 3's method, but not the core

"No leaf of the core uses note 89 section 3" is true of the (3)/(b') chain (section 3). One nearby
family uses section 3, and the scope must name it. Strategy 2 adds a second route to (3\*):
[h4-k7-clock-lifted-hit](h4-k7-clock-lifted-hit.md) and
[h4-k7-clock-lifted-periapsis](h4-k7-clock-lifted-periapsis.md) are "by the lifted-angle clock of
note 89 section 3", in the regime `|s0| <= 1/2` (`e0 >= sqrt(3)/2`).

* **The assembly does not use them.** [h4-k7-clock-two-clock-cover](h4-k7-clock-two-clock-cover.md)
  shows "the single Sundman/tau clock … gives, for every spin and with no branch, a time `t_m <=
  6.53`"; its theorem `the_hit_needs_no_spin_branch` "rests on the one clock, not on the lifted
  and Binet branch leaves". (This is the correction [CORE-H-k7-clock](CORE-H-k7-clock.md) section
  5 records.)
* **They do not use (2)'s hypothesis.** The lifted branch gets `e > .49` from the **small-spin**
  hypothesis `|s0| <= 1/2`, not from the small floor.

Sharpened, the honest separation is:

* **(2)'s hypothesis `d <= 1/2`** is used by no leaf of any route.
* **Section 3's clock (its method)** is used by Strategy 2's lifted branch, which the core does
  not need; not by the (3)/(b') chain.
* **Section 5's general `a`-bound** is used by no leaf of any route; only the displayed
  inequality (K5) is.

## 6. Section 5: the displayed inequality is not the general bound

* **(c) the displayed periapsis inequality** `p >= d_phys - 2512 gamma a^4/R^3` is **used**, and it
  is (3) multiplied by `a` (K5): algebra from (3).
* **(b) `D = R/(2a)` at every time** is supplied by the chain's own condition (1) at each time
  (hypothesis-check step (b)), not by section 5's general argument.
* **(a) the general `a`-bound** is **not used and not proved** in the chain. Its hypotheses are
  *not* the chain's: section 5 assumes a **fixed negative total energy**, a motion that **respects
  `d` forever**, and a **strictly nearest binary sufficiently far** from the third body. The core
  assumes condition (1), a **safe prefix `[0,T]`**, and h12's data, and it *proves* the floor
  within the prefix rather than assuming it forever. Neither hypothesis set contains the other, so
  the general claim is neither a premise nor a consequence of the core; and the core's own
  `a in [1/2,2]` comes from the same-instant floor `r >= 1`
  ([r2-g6a-hypothesis-check](r2-g6a-hypothesis-check.md) step (a)), not from section 5's argument.

## 7. Two halves of different logical type, and the consequence for "close note 89"

The lemma has two halves:

* **(M) the mathematical half.** "The core's conclusion is derivable from (1)+(3)+(h12) alone,
  with an explicit hypothesis list excluding (2), the lifted clock, and the general bound." This
  **is** a proposition, and it is machine-checked (§4.5) modulo the single named sorry (3\*),
  which in turn rests on the shared analysis base of the whole k7 core
  ([h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md) K1-K8).
* **(P) the provenance half.** "No leaf uses (2) or the general bound, and no leaf uses the lifted
  clock *as a clause* (the lifted branch re-uses its method, §5)." This
  is a claim about a set of documents, established by reading (§3, §3.5), and it is not a
  proposition of any theory this repo formalises (§8).

So "close note 89" must be read as (3)+(b'), and the parts outside are:

1. **Statement (2).** A distinct sufficient condition at `d <= 1/2`, meeting the chain's range
   `d = 1/a in [1/2, 2]` only at `a = 2`. By (G) it is not a consequence of (3); no leaf of any
   route uses or implies it. Genuine separate obligation.
2. **Section 5's general `a`-bound.** The core proves only the h12-specific pointwise bound,
   under different hypotheses (§6). Genuine separate obligation.
3. **Note 89 section 3 as a whole.** Partly discharged by Strategy 2's lifted branch (§5), for
   `|s0| <= 1/2`, redundantly; not by the (3)/(b') chain.

Downstream consumers do not change this: h14 J1 and h311 J1 use **statement (3)**; h774 J5 and
h12 quote **(3)**. The apoapsis counterexample
[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) refutes the
unconditional `e <= C p^2` and forces the one-sided **window clause** in h14 and h311; that is a
section-4/(3) feature, carried to those parents by
[h4-k7-clock-counterexample-propagation](h4-k7-clock-counterexample-propagation.md). It does not
bear on the (2)/section-5 separation; it confirms h14/h311 rest on (3), not (2).

## 8. Obstruction: the provenance half cannot be closed

The reading half (P) has the form: *for every leaf `l` in a set `S`, the clause `C` does not occur
among `l`'s hypotheses or derivation steps.* To be a chemlean theorem this needs (i) objects for
leaves and clauses, (ii) a predicate "occurs among the hypotheses of", and (iii) a quantifier over
`S`. Chemlean's language has none of the three: its atoms are numbers (an `unknown`, a `root`, an
`inverse`), its formulas are polynomials in them, its theorems are about numbers and their motion,
and `use` imports a program's *definitions*, not a hypothesis-provenance relation
([h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md) sections 2-3; the atom table of
`certificates.py` has only `unknown`, `root`, `inverse`). Passing to the informal theory of the
reals does not help: "leaf" and "uses" are syntactic objects of a document format, not reals.
Therefore:

* the non-use claim is **not a formula** of either theory; a program can at best restate its
  algebraic consequences (the kernel of §4) or search the leaf text for the clause's distinctive
  constants (`b_binary_clock.py:74` is the only place in the repo the (2) formula occurs) — a
  search, not a proof;
* the only complete verification is a reading (§3, §3.5), or a transcription of every leaf into a
  program whose `given` list names note-89 clauses, which still requires reading the transcription;
* the subject `S` is a **convention**: "the chain" is the twenty-one leaves indexed by H-ROUND3 k7;
  the direct family (§2.5) is the same content re-derived, and Strategy 2 (§5) is a redundant
  route. A claim whose subject is a chosen document list is not a mathematical fact about the
  three-body problem.

The one irreducible read, in the style of `no-integral-rule`'s R0:

> **R0'.** The set `S` is the document list section 2 fixes; each document's hypotheses and
> derivation steps are what its text says; and "uses" means "is a hypothesis or a derivation step
> of".

R0' is a statement about the repo's documents. A program cannot prove a fact about its own input
documents' grammar, because the language has no type of document, leaf or citation (§8, first
bullet). So strict closure of this leaf is **impossible**, final and not provisional: the residual
is a boundary of the tool (of the same kind as the missing calculus rule), not a gap in the
argument. The mathematical half (M) is separately blocked only by the analysis base that blocks
every k7 leaf.

## 9. Machine checks

`uv run chemlean three_bodies/leaves/h4-k7-clock-section3-section5-separation.chem.py`:
`ok (13 theorems; resting 3 on assumptions)`, exit 0. `uv run chemlean --sorries …`: the same, no
`sorry` listed. The three "resting on assumptions" are the three theorems with `given` hypotheses
(`a > 0, a <= 2`; `a > 0, a <= 2, a*d = 1, d <= 1/2`; `a > 0, R > 0`). `uv run ruff check` and
`uv run ruff format --check` on the program: clean. No float; every number is an exact rational or
a polynomial identity.

**Negative controls** (run on copies under `/tmp`, outside the repo; each refused, exit non-zero).
Dropping `d <= 1/2` makes `floor_half_meets_the_chain_only_at_axis_two` fail (`'- 2 + a == 0' …
fails for a = 1/100, d = 100`); dropping `a <= 2` fails it (`a = 10, d = 1/10`); replacing
`1-(1-d)^2` by `1-(1-d)^3` fails `two_and_three_cut_at_the_same_place`; flipping the witness (G)'s
last conjunct from `(3) fails` to `(3) holds` makes
`two_certifies_where_three_fails_at_half_floor` "false"; writing `29` for `157` inside that
theorem (keeping its stated value) also makes it "false". So the theorems are non-vacuous, and the
(G) witness is a genuine disagreement of the two tests.

## 10. What is shown, what is open, named sorries

* **Shown by program:** K1-K5 and (G) (§4); the content derivation of §4.5 (in the sibling
  leaves, modulo (3\*)).
* **Shown by reading (§3, §3.5):** no leaf in the chain, and no note-89 consumer, uses (2) or
  section 5's general bound; the section-3 lifted-angle clock is used only by the lifted branch,
  and only as a method (§5).
* **Shown by reading (§5):** Strategy 2's lifted branch uses section 3's method.
* **Shown by argument (§8):** the provenance half is unstatable in chemlean; strict closure is
  impossible.
* **Not proved here:** (3) and (b') themselves — the k7 leaves' own proved-conditional/reduced
  results (H-ROUND3 k7: "no core is closed"). This leaf fixes their scope; it does not close them.
* **Named sorries:** none. No mathematical step of this leaf is a `sorry`.
* **Joins made only by reading:** note 89 (§1); the twenty-one chain leaves (§3); the consumer
  set (§3.5); the Strategy-2 leaves (§5); chemlean's language (§8). A second agent repeating the
  audit is not done.

## Checks run

`uv run chemlean` and `uv run chemlean --sorries` on
`three_bodies/leaves/h4-k7-clock-section3-section5-separation.chem.py`:
`ok (13 theorems; resting 3 on assumptions)`, no sorries. `uv run ruff check` /
`uv run ruff format --check` on the program: clean. The full suite and `--sorries` on
`general_theorem.chem.py` belong to the final judge and were not run, by instruction. This file
and its program are the only files written; no other worktree or leaf was touched.
