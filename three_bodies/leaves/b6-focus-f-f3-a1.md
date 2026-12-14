# b6-focus-f-f3-a1: exact child f3 of parent F, independent attempt 1

Exact child **f3** of parent **F** of [LEAF_B.md](../../LEAF_B.md): on rational zero-energy starts
that are not already a hit and not a positive-speed escape, decide clearance. Parent F routes every
exact start to a finite witness or a settled energy sign; f3 is its zero-energy classification and
clearance step.

Program: [b6-focus-f-f3-a1.chem.py](b6-focus-f-f3-a1.chem.py) (14 theorems, **no `sorry`**; run
results in section 11). This file is an independent attempt; it does not edit any existing proof.

**Status: `reduced`, not proved. `strict_closed = false`.** The central per-start clearance decision
is **not** proved and is **not** reducible to the upstream existence question. It is cut into two
strictly smaller, precisely stated **per-start** open inputs, and the reduction of the prior leaves
to the existence question r38/O1 is **refuted** (section 6). The classification report and the
boundedness join are supplied (sections 7-8). The spin floor is shown to be an escape-branch object,
not a child-f3 datum (section 9). The one obstruction to a full proof is named exactly: the effective
whole-future gap comparison `m(x) > d` (sections 4-6).

## Sources, and whether they were read

| Source | Read? | Used for |
| --- | --- | --- |
| `LEAF_B.md` (F, F3, D-to-Q) | read | the child obligation |
| `general_theorem.chem.py` (top, hit convention, `what_is_left_is_open`) | read | the parent, the `d` convention |
| `fact_what_is_left.chem.py` (F-a, F-b, F-c and docstrings) | read | classification and boundedness (called) |
| `b4-x-integration-f3-node.md` / `.chem.py` | read | the node assembly, the four sorries |
| `b4-x-integration-fix-f3-node.md` | read | the corrected verdict layer, Theorem E' context |
| `b4-f-foundations-f3-clearance-of-parabolic-orbits.md` / `.chem.py` | read | Theorem P, Theorem R, attainment |
| `b4-f-foundations-rational-cp-and-pericentre.md` | read (sections 2d, 2e, 2f, 3e, 3f) | Theorem T, Lemma M, Theorem E', r37, r38 |
| `b4-f-foundations-three-kinds-and-search-joins.md` | read | the model-to-code reading boundary |
| `b4-x-integration-effective-f1.md` | read | the exact-sign route of parent F |
| `f3-verdict-semantics-cp.md`, `f3-cp-structure.md` | read in part | CP set, report, verdict |
| Moulton, McGehee, Chazy, Marchal-Saari, GMPS, Fejoz | **not read** | none; nothing rests on them |

No float is used. Every number in the program is exact.

## 1. The child, restated exactly

Fix an exact valid start `x` with rational masses, places, velocities, `G > 0`, and `E = 0`. Fix the
hit distance `d > 0` of `general_theorem.chem.py`. Write `r_ij(t)` for the pair gaps and

    m(x) = inf over t >= 0 of g(t),   g(t) = min over pairs r_ij(t).

- **HIT(d):** some gap `<= d` at a finite time. **CLEAR(d):** every gap `> d` at every finite time
  (its negation). A collision is HIT(0).
- **noCOLL:** no gap ever reaches `0`.
- **ESC:** no collision, and one body leaves a bounded pair with positive limit speed.
- **ALLPART = CP:** no collision and every gap tends to infinity.
- **STAY:** the motion exists for all time and stays bounded.

The child is: for every exact rational `E = 0` start with all gaps `> d` at `t = 0` and not ESC,
decide CLEAR(d).

## 2. The per-start verdict, on an attained minimum (Lemma V)

**Lemma V.** On an `E = 0` start with `noCOLL` and not ESC (hence, by F-b, CP):

    CLEAR(d)  <=>  m(x) > d.

*Proof.* (<=) If `m > d` then every gap `>= m > d`, so CLEAR. (=>) Suppose CLEAR and CP. By Lemma M
(section 3) `m` is attained at a finite time `t*`. If `m <= d` then `g(t*) = m <= d`, a gap at most
`d` at a finite time, which is HIT(d), contradicting CLEAR. So `m > d`. On a start that collides,
`m = 0 <= d` and CLEAR fails. QED.

The two implications are checked (`a_gap_at_least_the_minimum_clears_the_distance`,
`the_attained_minimum_at_most_the_distance_is_a_hit`). The exact minimiser `m = d` is the boundary:
CLEAR is strict (`gap > d`), HIT is closed (`gap <= d`), so `m = d` attained is a HIT and `m = d`
not attained is a tail tie. Lemma M rules the tail tie off the CP branch.

**Trichotomy.** Off the tie, exactly one strict side holds. If `m >= d` and `m <= d` then `m = d`
(`the_tie_is_the_only_case_the_two_strict_sides_leave_out`). So the two finite, open, certifiable
sides `m < d` (a strict dip) and `m > d` (clearance with margin) are exhaustive away from `m = d`.

## 3. Attainment on the CP branch (Lemma M, hand proof)

**Lemma M.** Let `x` be CP (no collision, all `r_ij -> infinity`). Then `g(t) = min_ij r_ij(t)` is
continuous on `[0, infinity)`, tends to infinity, and its infimum `m(x)` is attained at a finite
time with `m(x) > 0`.

*Proof.* No collision keeps the three-body flow smooth on `[0, infinity)`, so `g` is continuous. All
pairs tend to infinity, so `g(t) -> infinity`; choose `T` with `g(t) > g(0) + 1` for `t > T`. Then

    inf_{t>=0} g = min( min_{[0,T]} g , inf_{t>T} g ),

and `inf_{t>T} g >= g(0) + 1 > g(0) >= min_{[0,T]} g` (as `0` is in `[0,T]`). So the infimum equals
`min_{[0,T]} g`, attained on the compact interval; it is `> 0` because `g > 0` everywhere. QED.

This is the only real-analysis step. It is complete as written and is not machine-checked: chemlean
has no topology, no continuity and no compactness. It is **not** a `sorry` here; the program simply
does not restate it. The same step is in `b4-f-foundations-rational-cp-and-pericentre` Lemma M and in
`b4-f-foundations-f3-clearance-of-parabolic-orbits` Theorem P.

## 4. What is decided exactly, without any limit

1. **The homothetic sub-family is decided exactly.** The outward expanding Euler homothetic orbit at
   masses `1, 1, 1`, places `-10, 0, 10`, speeds `-1/2, 0, +1/2` has `T = U = 1/4`, so `E = 0`
   (`both_homothetic_directions_have_energy_zero`); its gaps are `10, 10, 20`, every gap rises, and
   each gap equals its initial value times a rising scale, so `m = 10` at `t = 0` and it clears
   `d = 9` (`the_outward_homothetic_start_clears_nine`). It is CP and not ESC, so it is on the
   child's branch.
2. **The inward homothetic member is decided exactly the other way.** Same masses and places, speeds
   `+1/2, 0, -1/2`: `E = 0` (T uses squares), and the scale obeys `(3T/2)^2 (5/2) = 10^3`, solved by
   `T = 40/3` (`the_inward_homothetic_start_hits_at_forty_thirds`). Its minimum gap is `0`: it hits
   `d = 9`, and `0 <= 9`. It is rational, `E = 0`, has initial gaps above `d`, and is not a
   positive-speed escape (it collapses), so it is on the child's branch and its clearance is **false**
   with a finite witness.
3. **Whether a start is CP is not settled by a finite horizon (the HIT side is semi-decidable; no
   uniform bound exists).** The set `{some gap < d}` is open in phase space; up to the first crossing
   the flow is smooth, so a validated enclosure with strict `r < d` finds a dip. This is a
   semi-decision of the `m < d` side. But there is no data-only horizon: the inward homothetic scaling
   family `a = 10 mu^2`, `v = 1/(2 mu)` has initial gaps `10 mu^2` and first hit at `40 mu^3 / 3`. For
   any horizon `H` and any `d`, choosing `mu` with `mu^2 > d/10` and `mu^3 > 3H/40` gives an exact
   `E = 0` start that is above `d` at `t = 0` yet hits after `H`
   (`no_uniform_horizon_certifies_clearance`). So "simulate to a horizon, no hit found, therefore
   clear" is unsound for every horizon.

What is **not** decided exactly is the `m > d` side of a **non-homothetic** CP start: it needs a
finite certificate that the whole future stays above `d`. That is the obstruction.

## 5. The obstruction, stated exactly

The child demands a per-start decision. By Lemma V this is the comparison `m(x)` vs `d`, with `m`
attained. Two things block a finite exact decision.

**(a) The attainment is not effective.** Lemma M's horizon `T` is chosen from the motion (`g(t) >
g(0) + 1` for `t > T`); it is not a function of the rational data. So the attainment proves the
*number* `m(x)` exists, not that it can be *computed*. `m(x)` is at best a computable real obtained by
following the flow; comparing a computable real to the rational `d` is not decidable at equality.
Beyond the homothetic closed form, no finite exact certificate for `m(x) > d` is known: an escape
certificate bounds a pair's *energy*, not its *clearance*, and the strict speed test cannot certify
all limiting speeds zero (LEAF_B, F3). This is the per-start residual **CLEAR_CERT**.

**(b) The tie `m(x) = d` admits no open certificate.** Theorem T of
`b4-f-foundations-rational-cp-and-pericentre` (section 2d, read): at a start with `m(x) = d > 0`, no
finite object whose soundness proves the verdict on a relatively open set containing `x` decides
CLEAR or HIT, because the rational scaling ray `x_lam` passes through `m = lam^2 d` on both sides.
The tie is a codimension-one condition on the start (in the homothetic case a rational-square
condition; in general a transcendental condition on the limiting pericentre). This is the per-start
residual **TIE**.

Off `TIE`, the `m < d` side is semi-decidable (a strict dip, section 4, item 3); the `m > d` side needs
`CLEAR_CERT`. So a decision procedure exists off the tie **iff** the CLEAR starts are recursively
enumerable, and no such enumeration is known. On the tie neither side halts. This is the precise
blocker: **two per-start limit conditions, `CLEAR_CERT` and `TIE`, not an existence question.**

## 6. Existence is not the per-start question: the prior reduction is refuted

The prior leaves
([b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
section 8, [b4-x-integration-f3-node](b4-x-integration-f3-node.md) section 7b) wrote the residual as
"reduce to **r38/O1** (is there a rational `E = 0` start on `W^s(N) \ N`?) together with **r37**".
Read as *existence*, r38/O1 is the wrong object for a per-start decision, and the task forbids using
it. The correction is exact and is checked by an instance.

Let `P(x)` be "the start `x` is CP", a predicate of a single start. The existence statement
`E = exists rational x, P(x)` and a given start's predicate `P(x0)` are different propositions. In
this very data both answers are forced:

- `E` is **true**: the outward homothetic start at `-10, 0, 10`, speeds `-1/2, 0, +1/2`, is rational,
  `E = 0`, CP, with `m = 10 > 0` (`existence_is_settled_by_the_outward_member`).
- `P(x0)` is **false** for the inward homothetic start `x0` at `-10, 0, 10`, speeds `+1/2, 0, -1/2`:
  it is rational, `E = 0`, above `d` at `t = 0`, not ESC, and hits at `t = 40/3`
  (`the_inward_member_is_rational_and_hits`).

So knowing `E = true` does not decide `x0`; the existence answer and the per-start answer point
opposite ways on the same rational data. A reduction of the per-start decision to `E` is therefore
invalid. The correct residual is the per-start comparison `m(x0)` vs `d` (section 5), which is what
`CLEAR_CERT` and `TIE` name. This is the "do not replace the per-start decision with upstream
existence questions" correction, made concrete.

A second, independent reason the old reduction is invalid even when `r38/O1` is read as a *decider for
the sign of `m`*: the sign `m > 0` does not give the value of `m`, so it cannot decide the comparison
`m` vs the fixed `d`. Deciding `m > 0` and then "comparing `m` with `d`" still requires the
uncomputed `m`.

## 7. Residual: the conditional report, with `not ESC` restored (supplied)

The report is: if NOHIT (no collision) and not ESC, then ALLPART and all limiting speeds are `0`.
Its mathematical content is exactly two repository theorems with no `sorry`:

- **F-b**, `fact_what_is_left.what_is_left_at_zero_energy`: `E = 0`, no hit, no one leaving with
  speed to spare, give each distance tending to infinity (ALLPART). Called and checked
  (`the_classification_report_is_f_b`).
- **F-c**, `at_zero_energy_all_speeds_shrink_with_the_distances`: the speeds shrink with the
  distances. Called and checked (`the_report_speeds_are_f_c`).

The `not ESC` is F-b's own hypothesis and must be carried. It is needed because **ESC and ALLPART
are incompatible by definition**: ESC says one body leaves a pair that stays within a fixed size
`B` for all time, while ALLPART says every gap tends to infinity, in particular that pair's gap does
(`gap -> infinity` contradicts `gap <= B` forever). So on a NOHIT start that is ESC the conclusion
ALLPART fails, and a report without `not ESC` is false. (`E = 0` does not rule ESC out: F-a to F-c do
not exclude it, and the sibling's pair-energy ceiling shows an `E = 0` escape leaves a *bound* pair.)
**Remaining join:** that the report's prose names (NOHIT, ESC, ALLPART, speeds) are F-b/F-c's own — a
definitional/model-to-code join that no chemlean program can check, the same boundary recorded in
[b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md)
section 6. It is not a missing mathematical step.

## 8. Residual: no bounded orbit at zero energy (supplied)

**Claim.** At `E = 0`, STAY is false for every exact start. *Proof.* Split on collision. If some gap
reaches `0`, the classical motion stops there, so there is no all-time solution, so not STAY. If
noCOLL, F-a (`at_zero_energy_the_size_grows_for_ever`, no `sorry`, called as
`the_size_grows_without_bound_when_there_is_no_collision`) makes the largest distance pass every
bound, so the motion is unbounded, so not STAY. `HIT(0)`-or-noCOLL covers every start (not noCOLL
means some gap reaches `0`). QED. The collision half is the checked
`a_collision_leaves_no_all_time_motion`. `STAY` is read as all-time-and-bounded (the repository
convention). **Remaining join:** the case split and the STAY reading — plain logic plus a definition,
not a sorry. The physics content (F-a) is called and no-`sorry`.

## 9. Residual: the positive limiting spin floor (branch separation)

The floor `c_inf > 0` is a property of a **bound pair** that survives on the **positive-speed escape**
branch: the escape at `E = 0` forces the remaining pair below a negative pair-energy ceiling
(`escape_forces_a_negative_pair_energy`, checked in the sibling), and the clearance of that bound
pair against `d` is a comparison against the pair's limiting spin
`c_inf^2 > 2 h_inf d^2 + 2 g d`. The total angular momentum splits exactly,
`L_tot = c + mu_R (R x R')`, so `c_inf = L_tot - mu_R b_inf` is a **scattering datum** (the impact
parameter `b_inf` is free) and not a function of the conserved quantities. This is checked on an exact
rational instance (masses `1, 1, 1`; `L_tot = 5`, `c = 1`, `mu_R R x R' = 4`;
`the_angular_momentum_splits_on_an_exact_instance`).

**On the child's branch this floor does not occur.** The child excludes ESC. With noCOLL and not ESC,
F-b gives ALLPART: every distance tends to infinity, so there is no bound pair, and F-c makes all
speeds tend to `0`, so no body leaves with positive speed. The spin floor is therefore **not a
clearance datum of child f3**; it belongs to parent F's escape route (F2). If the workflow wants it
anyway, its status is unchanged from the node: a per-start scattering limit (the threshold comparison
above), open, and tie-limited by the same Theorem T — not an existence question. Calling it a child-f3
requirement would mix two branches that the `E = 0` classification keeps disjoint (CP has all speeds
`0`; ESC has a positive one).

## 10. Joins made by reading (no program checks them)

- **J1 (F-b/F-c/F-a names).** That `what_is_left_at_zero_energy` etc. are about the same NOHIT, ESC,
  ALLPART, speeds and size as the report and STAY is a definitional/model-to-code join (section 7).
  Same boundary as `b4-f-foundations-three-kinds-and-search-joins` section 6.
- **J2 (convention).** HIT is `gap <= d` and CLEAR is `gap > d`; STAY is all-time-and-bounded; read
  from `general_theorem.chem.py` top and `f3-verdict-semantics-cp`.
- **J3 (homothetic ansatz).** That `x_i = s(t) a_i` solves Newton for a central configuration, and
  the scaling law `x -> mu^2 x`, `v -> v/mu`, `t -> mu^3 t`, are read from
  `f3-exact-homothetic-clearance` and its Euler splice; the program checks the arithmetic those give,
  not the closure.
- **J4 (Theorem T, Lemma M).** Read from
  `b4-f-foundations-rational-cp-and-pericentre` sections 2d and 2e. Lemma M is restated and proved in
  section 3; Theorem T is quoted, not re-proved.
- **J5 (semi-decision of a strict dip).** That a validated enclosure finds `gap < d` while the flow
  is smooth is argued (section 4, item 3), not machine-checked; the timeout refutation is.

## 11. Program and exact run results

```sh
uv run chemlean           three_bodies/leaves/b6-focus-f-f3-a1.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-f-f3-a1.chem.py
uv run ruff check         three_bodies/leaves/b6-focus-f-f3-a1.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-f-f3-a1.chem.py
```

Recorded exactly:

- `chemlean`: `ok (14 theorems; resting 8 on assumptions)`; prints
  `child f3 attempt 1: per-start verdict checked; existence does not decide a start; F-a, F-b, F-c
  called; core obstruction CLEAR_CERT and TIE carried open`.
- `chemlean --sorries`: no `to show:` line. The program and the three repository theorems it calls
  have **no `sorry`**. The 8 "on assumptions" are the `given`s of the conditional theorems, as in the
  sibling leaves — hypotheses, not gaps.
- `ruff check`: `All checks passed!`; `ruff format --check`: already formatted.

## 12. What this attempt establishes, and what it does not

**Established.** (1) Lemma V: on an attained minimum, the per-start verdict is `m(x) > d`, and the
tie `m = d` is the only boundary (checked). (2) The homothetic sub-family is decided exactly, both
ways, on the same rational data. (3) The existence question is settled (`E = true`) yet does not
decide a specific start; the prior reduction of the per-start decision to r38/O1 is refuted by an
instance. (4) No uniform horizon certifies clearance (checked). (5) The report with `not ESC` restored
and the boundedness join are supplied from the no-`sorry` repository facts (modulo the disclosed
naming join). (6) The spin floor is an escape-branch object and its structural content (the angular
momentum split) is checked.

**Not established (the blocker).** A finite exact per-start decision of `m(x) > d` for a
**non-homothetic** CP rational start. It is exactly two per-start inputs:

- **CLEAR_CERT** — a whole-future certificate that a non-homothetic CP start stays above `d`
  (equivalently, an effective attained comparison `m(x) > d`). Open. No such certificate is known;
  the attainment is not effective, and no horizon suffices uniformly.
- **TIE** — the per-start equality `m(x) = d`. Open. No open certificate decides it (Theorem T); it
  is a codimension-one transcendental condition.

These are **per-start limit conditions, not existence questions**. The child as a total decision is
**not proved**; `strict_closed = false`. A full proof would need either a finite certificate of
clearance for a non-homothetic parabolic start (new mathematics) or a proof that no such start clears
(which would require deciding the limit `m > d` for it, equally new). Neither is supplied here, and
neither is replaced by an existence claim.

## 13. Residual map

| Input | State after this attempt |
| --- | --- |
| per-start verdict `m(x) > d` on an attained min | **proved** (Lemma V, checked) |
| exact homothetic clearance, both directions | **proved** (checked) |
| existence `E = true` / per-start `P(x0) = false` | **proved** (checked); old reduction **refuted** |
| no uniform horizon | **proved** (checked) |
| `CLEAR_CERT` (non-homothetic `m > d`) | **open**, per-start limit; precise blocker |
| `TIE` (`m(x) = d`) | **open**, per-start limit; no open certificate (Theorem T) |
| `conditional_report_is_sound` (with `not ESC`) | **supplied** from F-b, F-c (no `sorry`); naming join disclosed |
| `no_bounded_orbit_at_zero_energy` | **supplied** from F-a plus the collision case; reading join disclosed |
| positive spin floor `c_inf > 0` | **escape-branch** object, not a child-f3 datum; structural split checked; open there |
