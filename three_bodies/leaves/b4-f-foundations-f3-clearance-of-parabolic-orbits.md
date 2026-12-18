# b4-f-foundations-f3-clearance-of-parabolic-orbits

Node **F3** of [`LEAF_B.md`](../../LEAF_B.md) (zero-energy classification and clearance). Covers
inventory residual **`f-foundations-r27`** ("verdict semantics" of the F3 body) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 1. Program:
[`b4-f-foundations-f3-clearance-of-parabolic-orbits.totum.py`](b4-f-foundations-f3-clearance-of-parabolic-orbits.totum.py).

This leaf supersedes the earlier `b4-f-foundations-f3-clearance-of-parabolic-orbits` for the
clearance clause. The earlier pass read "clearance of parabolic orbits" as *decide the fate of every
residual start* and carried it open as one opaque `sorry`. That conflated two different statements.
This leaf separates them:

- **The literal claim is TRUE and is now proved.** A completely parabolic orbit has an attained
  positive minimum gap `m(x)`, and it clears distance `d` exactly when `m(x) > d`. This is the
  clearance of *parabolic orbits* (Theorem P).
- **The `d`-comparison is the whole verdict.** On the entire `E = 0`, not-`ESC` branch the verdict
  is the single comparison `m(x)` vs `d`; there is nothing else to decide (Theorem R).
- **The effective (decidable) verdict is OPEN, and its obstruction is exact.** Deciding `m(x) > d`
  for a rational start is precisely the hard-core question: r38/O1 (decide whether a rational start
  is completely parabolic, `m(x) > 0`) together with r37 (the boundary tie `m(x) = d`). Neither is
  decided by any known method.

## Status

**proved-conditional** on the read joins below, **plus the refutation of two readings** and
**one open residual, precisely characterised**. `strict_closed = false`. `status = proved` is not
claimed: the one new step (Theorem P's attainment) is real analysis the prover cannot check. The
program had five named `sorry`s. Since 2026-12-17 the three read joins are calls to the
zero-energy theorems of `fact_what_is_left` (no `sorry` there), so two are left:

| step | kind | what it stands for |
| --- | --- | --- |
| `the_parabolic_minimum_gap_is_attained` | `sorry`, hand analysis | Theorem P's attainment; fully shown in section 3, not machine-checked |
| `conditional_report_is_sound` | call | F-b and F-c, with a spin bound that needs no floor (section 9) |
| `no_bounded_orbit_at_zero_energy` | call | F-a, and the `HIT(0)`/`noCOLL` case split |
| `clearance_on_the_residual_branch_is_the_gap_comparison` | call | F-b on a `CLEAR(d)` start, the attainment, section 8's comparison |
| `effective_clearance_on_the_residual_branch` | `sorry`, **open** | decide `m(x) > d` for every rational residual start; r38/O1 plus r37 |

## 1. The lemma, and its two readings

The F3 lemma says, in part, "clearance of parabolic orbits holds". This has two readings.

- **Strong reading (FALSE).** "Every completely parabolic orbit clears the fixed hit distance `d`."
  Refuted: the expanding Euler homothetic orbit scaled so its smallest gap is below `d` is completely
  parabolic and hits (section 4).
- **Correct reading (TRUE, Theorem P).** "A completely parabolic orbit has a positive minimum gap
  `m(x)`, and it clears exactly the distances below it." This is proved here and checked.

The earlier pass took neither reading; it read the clause as "give a finite certificate of
`NOHIT`-or-hit for every residual start", which is a *decidability* statement, strictly stronger than
the literal claim and open. Theorem R shows the literal claim and the decidability statement are the
same comparison, `m(x)` vs `d`; Theorem P proves the first half and section 8 pins the second.

## 2. Words

Fix an exact valid start `x`: masses and `G > 0`, places distinct, rational data, total energy
`E = T - U`, with `U = G sum_{i<j} m_i m_j / r_ij > 0`. Write `r_ij` for the pair gaps.

- **noCOLL**: every gap stays above `0` for all time (no collision).
- **HIT(`d`)**: some gap is at most `d` at a finite time; this is the repository's convention ("any
  size `d` at which two bodies hit", `general_theorem.totum.py` top). A collision is `HIT(0)`.
  **CLEAR(`d`)** is its negation: every gap is `> d` for all time.
- **CP** (completely parabolic): `noCOLL` and all `r_ij -> infinity`.
- **ESC**: `noCOLL` and one body leaves with a positive limit speed ("speed to spare").
- **ALLPART**: `noCOLL` and all `r_ij -> infinity` — the same as CP.
- **STAY**: the motion exists for all time and all gaps stay below a fixed size (repository
  convention, read from [f3-verdict-semantics-cp](f3-verdict-semantics-cp.md) section 3).
- **`m(x)`**: `inf` over `t >= 0` of `min_{i<j} r_ij(t)`, the minimum gap. Its definition needs no
  theorem; Theorem P below shows it is attained on a parabolic start.

## 3. Theorem P: clearance of a parabolic orbit

**Theorem P.** Let `x` be an exact `E = 0` start whose motion is a classical solution on
`[0, infinity)` with all `r_ij -> infinity` (completely parabolic). Then

1. the minimum gap `m(x)` is attained at a finite time and `m(x) > 0`;
2. for every `d > 0`, `x` is CLEAR(`d`) if and only if `m(x) > d`.

*Proof.* For each pair `(i,j)`, `r_ij: [0, infinity) -> (0, infinity)` is continuous (the motion has
no collision, so the flow is smooth on `[0, infinity)`) and `r_ij(t) -> infinity`. Choose `T_ij` with
`r_ij(t) > r_ij(0) + 1` for all `t > T_ij`, which exists because `r_ij -> infinity`. Then

    inf_{t >= 0} r_ij(t) = min_{0 <= t <= T_ij} r_ij(t),

because for `t > T_ij` one has `r_ij(t) > r_ij(0) + 1 > r_ij(0) >= min_{0<=t<=T_ij} r_ij(t)`. The
interval `[0, T_ij]` is compact and `r_ij` is continuous, so the minimum is attained; call it `m_ij`.
It is `> 0` because `r_ij > 0` everywhere. Let `m(x) = min_{i<j} m_ij`, attained by one pair at one
time `t* >= 0`. This is item 1. For item 2: if `m(x) > d`, every gap is `>= m(x) > d` at every time,
so CLEAR(`d`); if `m(x) <= d`, then the gap attaining `m(x)` equals `m(x) <= d` at the finite time
`t*`, so HIT(`d`). QED, with the attainment (Theorem P item 1) the one step the prover does not take;
the comparison is checked (section 8).

Two remarks pin the convention. The repository's `HIT` is "within `d`", so at the exact boundary
`m(x) = d` the verdict is HIT (a gap equals `d` at a finite time), not CLEAR. And `m(x)` is attained
for a parabolic start, so there is no "tail tie" on the parabolic set — the boundary is a genuine
finite-time hit. (A tail tie, `inf = d` not attained, lies off the parabolic set; see
[b4-f-foundations-rational-cp-and-pericentre](b4-f-foundations-rational-cp-and-pericentre.md)
Lemma M, which proves the same attainment. It is restated here because it is the load-bearing step of
the literal claim, and the two leaves agree.)

## 4. The strong reading is false

The claim "every parabolic orbit clears the fixed `d`" is false. Witness: masses `1, 1, 1`, places
`-1, 0, 1`, outward radial speeds `(-lambda, 0, lambda)` with `lambda^2 = 2 kappa = 5/2`. This is the
expanding Euler homothetic orbit: `E = 0` (`T = U = 5/2`), `noCOLL`, every gap `= s(t) r_ij(0)` with
`s >= 1` rising, so all gaps `-> infinity` — it is parabolic. Its gaps are `1, 1, 2`, so `m(x) = 1`.
For `d = 10 > 1`, the gap `1` at `t = 0` is below `d`: the orbit HITs. So a parabolic orbit need not
clear. Checked (`the_small_homothetic_parabolic_orbit_hits_distance_ten`).

The clearest instance of the TRUE reading is the same orbit at scale `10`: gaps `10, 10, 20`, so
`m(x) = 10`, and it clears every `d < 10` — for example `d = 9`
(`the_clearing_homothetic_start_has_minimum_gap_ten`). The clearance of this homothetic family,
including its Euler collinear member with the exact central-configuration constant, is
[b4-f-foundations-euler-cc-and-homothetic-clearance](b4-f-foundations-euler-cc-and-homothetic-clearance.md)
(read); it is the decidable base case, and Theorem P is its general form.

## 5. Theorem R: the verdict on the whole not-ESC branch is the gap comparison

**Theorem R.** Let `x` be an exact `E = 0` start with not `ESC`. Then `x` is CLEAR(`d`) if and only
if `m(x) > d`.

*Proof.* If `m(x) > d`, every gap is at least `m(x) > d` at every time, so CLEAR(`d`). If CLEAR(`d`),
every gap stays above `d`: that is the floor that `F-b` (`fact_what_is_left.what_is_left_at_zero_energy`)
takes, so `F-b` gives `ALLPART`, `x` is CP, and Theorem P gives a gap equal to `m(x)` at a finite
time; it is above `d`, so `m(x) > d`. QED. Since 2026-12-17 this is a call
(`clearance_on_the_residual_branch_is_the_gap_comparison` calls `F-b`, the attainment, and the two
comparison theorems). (The earlier text split on `noCOLL`; with the floor of `CLEAR(d)` it needs no
split.)

So on the residual branch the clearance question is *exactly* "is the minimum gap `m(x)` above `d`".
There is no second fate to inspect and no escape test to run: by `F-b` a non-colliding residual start
has all three bodies parting, and Theorem P turns that into clearance. This sharpens the earlier
leaf's "decide `NOHIT`-or-hit": the object to decide is the single real number `m(x)`.

## 6. Clause (iii) refuted: escape and timeout are not NOHIT certificates

The clause (iii) of the earlier statement said `NOHIT` at `E = 0` may come from "loose-pair escape
with positive speed (open set, found in finite time) or an exact homothetic orbit". Three parts are
wrong as a sufficiency list.

1. **A positive-speed escape is not a `NOHIT` certificate.** The repository's leaver test
   `leaves_a_loose_pair` concludes "one leaves for good, **unless two of them hit**"
   (`for_ever_parting.totum.py` top, read); the theorem that produces the leaver,
   `fact_zero_one_leaves.if_P_passes_every_bound_one_leaves_with_speed_to_spare`, *assumes* no hit.
   Using it to output `NOHIT` is circular. At `E = 0` escape forces the remaining pair's energy below
   a negative ceiling (`escape_forces_a_negative_pair_energy`, checked), so the pair is *bound*; but a
   bound pair with small spin still comes within any `d` (Claim K of
   [f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md), read). An escape
   certificate bounds a pair's energy, not its clearance.
2. **A timeout cannot certify `NOHIT`.** The collapsing Euler homothetic orbit, masses `1, 1, 1`,
   places `-10, 0, 10`, inward speeds `(1/2, 0, -1/2)`, has `E = 0` and hits at `t = 40/3`; its
   `L = mu^2` scaling family (`a = 10 mu^2`, `v = 1/(2 mu)`) has hit time `(40/3) mu^3`, unbounded in
   `mu` (checked: `the_collapsing_start_is_parabolic_and_hits_at_forty_thirds`,
   `the_scaling_family_hits_after_any_horizon`). So for every finite horizon there is an exact `E = 0` start
   that hits after it: "no hit found to the horizon, therefore `NOHIT`" is unsound.
3. **An exact homothetic orbit clears only on the outward branch.** The inward member is the same
   family with `lambda < 0` and collapses to a total collision (item 2). So "an exact homothetic
   orbit" is not a `NOHIT` certificate by itself; the outward member becomes one after the closed
   sign check `lambda > 0` (read from
   [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md)).

This is the same conclusion as the earlier leaf, restated against Theorem R: the only sound `NOHIT`
certificates are whole-future ones, and Theorem R says the whole-future object is `m(x) > d`.

## 7. The boundedness clause: no orbit stays bounded at `E = 0`

**Claim (from the earlier pass, kept).** At `E = 0`, `STAY` is false for every exact start.

*Proof.* Cases. If `HIT(0)` (a collision), the motion has no all-time solution, so not `STAY`. If
`noCOLL`, `F-a`
(`fact_what_is_left.at_zero_energy_the_size_grows_for_ever`) makes the largest gap pass every bound,
so the motion is not bounded, so not `STAY`. `HIT(0)`-or-`noCOLL` covers every start (not `noCOLL`
means some gap reaches `0`). QED. Since 2026-12-17 a call to `F-a`. `F-a` takes no floor on the
gaps (no theorem it calls is given anything about `d`, as `--evidence` shows); it needs `E = 0` and a
motion that goes on for all time, which `STAY` gives.
This is clause (ii)'s positive half and the earlier pass's Claim 2; kept here for completeness.

## 8. The residual reduction and the precise obstruction

Theorem R turns the whole residual into one question.

> **`f3_clearance_of_parabolic_orbits` (corrected).** For every exact rational `E = 0` start with not
> `ESC`, decide `m(x) > d`.

**This is open, and it meets two known open questions.**

- **(r38/O1) decide `m(x) > 0`.** A start with `m(x) = 0` (a collision) has `m(x) <= d`, so the
  residual's only non-trivial case is `m(x) > 0`, a completely parabolic start; deciding that is
  r38/O1: "is there a rational `E = 0` start on a stable manifold `W^s(N) \ N`?" (`f3-cp-structure`
  section 6, [CORE-c3-p2](CORE-c3-p2.md),
  [b4-f-foundations-rational-cp-and-pericentre](b4-f-foundations-rational-cp-and-pericentre.md)
  section 3f). The CP set is a countable union of codimension-`1` or `-2` immersed submanifolds, hence
  Lebesgue-null; rationals are countable and dense; a rational point of `W^s(N) \ N` is neither found
  nor excluded.
- **(r37) decide `m(x)` vs `d` given `m(x) > 0`.** This is the boundary tie `m(x) = d`: since `m(x)`
  is attained on the parabolic set, the tie is a codimension-one arithmetic condition on the start
  (equal, in the homothetic case, to a rational-square condition; in general a transcendental
  condition on the limiting periapse). Open
  ([b4-f-foundations-rational-cp-and-pericentre](b4-f-foundations-rational-cp-and-pericentre.md)
  r37; for the `E < 0` analogue, [b4-f-foundations-limit-binary-and-asymptotics](b4-f-foundations-limit-binary-and-asymptotics.md)
  part (b), the equality `rho_inf = d`).

A procedure deciding `m(x) > 0` (r38/O1) and then comparing `m(x)` with `d` (r37) decides the
residual: if `m(x) = 0` then `m(x) < d`, and otherwise the comparison settles it. So the residual
**reduces to** `(r38/O1 decidable)` together with `(r37 decidable)`. Both are open after this leaf,
and neither is decided for a general rational start. (The reduction runs one way only: deciding
`m(x) > d` does not decide `m(x) > 0`, since a start with `0 < m(x) <= d` gives the same output as a
collision.)

**Why no known certificate family closes it.** Each route that exists meets one of these walls:

- *Open tests* fail at the point: at a parabolic (CP) state no relatively open set is certified
  (`f3-no-open-clearance-near-euler-cp` and its U1/U2 reduction;
  [b4-f-foundations-euler-clearance-and-u1](b4-f-foundations-euler-clearance-and-u1.md), which needs
  neither), and at the tie `m(x) = d` no open certificate decides the verdict (Theorem T of
  [b4-f-foundations-rational-cp-and-pericentre](b4-f-foundations-rational-cp-and-pericentre.md)
  section 2d).
- *Speed tests* fail: `all_part` returns none at **every** central configuration, with room by a
  factor `2` ([f3-allpart-fails-at-any-central-config](f3-allpart-fails-at-any-central-config.md)),
  and along a CP orbit `u = rho' -> 0`, so no positive speed margin ever appears (`f3-cp-structure`
  A3).
- The *homothetic family* is decidable (thin, exact: section 4), but it is a base case, not a cover.

**Interface.** The residual is carried, not closed. The honest statement for the parent is:

> Node T1 carries `HYP-F3`: on the residual branch the program returns the report and `UNKNOWN` for
> clearance, and never `NOHIT` without a whole-future certificate `m(x) > d`. The report is sound
> (section 9); the clearance is the comparison `m(x)` vs `d` (Theorem R) and is not decided for
> general rational starts.

`what_is_left_is_open` does **not** cover this: that parent `sorry` asks about the three kinds below
`E = 0` (stay, leave with no speed to spare, swing out for ever) and says nothing about the
`m(x)`-comparison at `E = 0`. The `E = 0` residual is smaller in scope but genuinely separate.

## 9. The conditional report is sound (clause (i))

**Claim.** For every exact `E = 0` start, the report `CP(x)`: "if `noCOLL` and not `ESC`, then
`ALLPART` and all limiting speeds are `0`", is a true implication.

*Proof.* `F-b` gives `ALLPART` from the hypotheses; `F-c`
(`at_zero_energy_all_speeds_shrink_with_the_distances`) adds that the speeds tend to `0`. No fact
about `x` beyond `E = 0` is used. QED. Since 2026-12-17 a call to `F-b` and `F-c`.

**A floor (found 2026-12-17).** `F-b` is stated for motions whose gaps stay at least some `d > 0`
(the setting of `fact_what_is_left`: no two bodies are ever within `d`). `noCOLL` gives no such
floor: the gaps could come near 0 without a collision. The docstring of `F-b` says that the floor is
used only for the spin of the far body in its second case (`P` passes every bound), through
`T <= G (m1 m2 + m1 m3 + m2 m3) / d`. There the pair is bound (`fact_zero_one_leaves`, item 7), so
`mu12 v^2 <= 2 G m1 m2 / r`, and then `Lp^2 <= mu12^2 r^2 v^2 <= 2 mu12 G m1 m2 rho` with no floor.
This is checked here (`a_bound_pair_bounds_the_spin_of_the_far_body_with_no_floor`), and the
far-body theorems that come after it take any bound on that spin. So `F-b` holds with `noCOLL`
in place of the floor. That this swap is all that changes is read (section 10, J2). A report printing `CP(x)` is sound whatever the
program did: a timeout or a found hit cannot falsify it (if `x` hits, the hypothesis fails and the
implication is empty), and `CP(x)` is not a claim of `noCOLL`. Careful on the hypothesis match:
`F-c`'s theorem gives only the speeds; the combined
`at_zero_energy_all_three_part_and_the_speeds_tend_to_0` has the docstring "`E = 0`: all three part,
and all speeds from the common centre tend to 0", which omits "not `ESC`"; `F-b` states it, and both
hypotheses are needed (`ESC` at `E = 0` is not excluded by `F-a` to `F-c`). This is the same as
[f3-verdict-semantics-cp](f3-verdict-semantics-cp.md) section 2.

## 10. Joins made by reading, and sources

No program checks the following. Each is named where used.

- **J1 (F-a, F-b, F-c).** Read from `fact_what_is_left.totum.py` (statements and docstrings) and
  [f3-verdict-semantics-cp](f3-verdict-semantics-cp.md) section 1, which read the two `fact_zero_*`
  carriers. All three are `.totum.py` theorems with no `sorry`. I did not re-run their proofs. Used in
  sections 5, 7, 9.
- **J2 (hypothesis matching).** That the report's hypotheses and Theorem R's hypotheses are those of
  `F-b`/`F-c` is read, not checked. Since 2026-12-17 the steps are calls, and three readings are
  added: `F-b` uses its floor `d` only for the far body's spin, which the checked no-floor bound
  replaces where the pair is bound (section 9), so `noCOLL` (read as a motion for all `t >= 0` with no
  gap at 0) is enough; `F-a` takes no floor; and `CLEAR(d)` is the floor `F-b` takes.
- **J3 (the homothetic ansatz).** That `x_i = s(t) a_i` solves Newton for a central configuration
  `a`, and the scaling law `x -> mu^2 x`, `v -> v/mu`, `t -> mu^3 t`, are read from
  [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md) and its Euler splice
  [b4-f-foundations-euler-cc-and-homothetic-clearance](b4-f-foundations-euler-cc-and-homothetic-clearance.md);
  the program in section 4 checks the arithmetic those give, not the closure.
- **J4 (STAY convention).** `STAY = (exists for all time and bounded)`, read from
  [f3-verdict-semantics-cp](f3-verdict-semantics-cp.md) section 3. Load-bearing: a homothetic collapse
  is bounded on `[0, 40/3)`, so under the maximal-interval reading Claim 7 would be false.
- **J5 (leaver tests).** The table ("unless two of them hit") is read from
  `for_ever_parting.totum.py` top; the circularity of `fact_zero_one_leaves` from its statement; the
  Kepler pericentre `q <= c^2/mu` from [f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md)
  Claim K.
- **J6 (the residuals r37, r38/O1).** Read from
  [b4-f-foundations-rational-cp-and-pericentre](b4-f-foundations-rational-cp-and-pericentre.md) and
  [f3-cp-structure](f3-cp-structure.md); nothing here decides them.

**Sources, with read status.**

- Read, in full or in the cited sections: `fact_what_is_left.totum.py` (zero-energy theorems and
  docstrings); `general_theorem.totum.py` (top, the parent `sorry`, the hit convention);
  `for_ever_parting.totum.py` (top docstring); `LEAF_B.md` (F3, T1); `CONTINUE.md`; `B-NONH-AUDIT.md`
  section 1; `ROUND2.md` (g7-f3); the F3 leaves named above: `f3-verdict-semantics-cp`,
  `f3-exact-homothetic-clearance`, `f3-cp-structure`, `f3-no-open-clearance-near-euler-cp`,
  `f3-allpart-fails-at-any-central-config`, and the siblings
  `b4-f-foundations-cp-structure-and-pair-tails`, `b4-f-foundations-rational-cp-and-pericentre`,
  `b4-f-foundations-euler-clearance-and-u1`, `b4-f-foundations-euler-cc-and-homothetic-clearance`,
  `b4-f-foundations-limit-binary-and-asymptotics`.
- **Quoted, NOT read:** Marchal and Saari 1976 (named in `general_theorem.totum.py` and
  `fact_zero_all_part`). Chazy 1922, McGehee 1974, Fenichel, Saari 1971 (H4), Hirsch-Pugh-Shub (H1),
  Moulton: quoted through the leaves above. **Nothing here rests on any of them.**
- No float is used. The program is exact.

## 11. Program results (exact)

```sh
uv run totum           three_bodies/leaves/b4-f-foundations-f3-clearance-of-parabolic-orbits.totum.py
uv run totum --sorries three_bodies/leaves/b4-f-foundations-f3-clearance-of-parabolic-orbits.totum.py
uv run totum --evidence three_bodies/leaves/b4-f-foundations-f3-clearance-of-parabolic-orbits.totum.py
uv run ruff check         three_bodies/leaves/b4-f-foundations-f3-clearance-of-parabolic-orbits.totum.py
```

Recorded exactly:

- 2026-12-17, totum 0.6.0: `not finished (14 theorems; resting 3 on sorry, 7 on assumptions)`.
  Prints `parabolic clearance: verdict is the gap comparison; 2 named sorries`. `--sorries` lists
  the attainment and `effective_clearance_on_the_residual_branch`; the gap comparison rests on the
  attainment. The check takes about 11 s, most of it `fact_what_is_left`, which it now uses.
- Before: `totum`: passes, `not finished (13 theorems; resting 5 on sorry, 3 on assumptions)`. Prints
  `parabolic clearance: verdict is the gap comparison; 5 named sorries`. No false claim.
- `--sorries` listed exactly the five steps in section "Status", at lines 166, 177, 190, 203, 216.
- `--evidence`: the five exact theorems rest on nothing but their own numbers
  (`the_small_homothetic_parabolic_orbit_hits_distance_ten`,
  `the_clearing_homothetic_start_has_minimum_gap_ten`, `both_homothetic_directions_have_energy_zero`,
  `the_collapsing_start_is_parabolic_and_hits_at_forty_thirds`,
  `the_scaling_family_hits_after_any_horizon`); the two comparison theorems and
  `escape_forces_a_negative_pair_energy` rest on their `given` hypotheses; the five named `sorry`s
  rest on sorry.
- `ruff check` and `ruff format --check`: pass.

Not run here: `pytest`, and `--sorries` on `general_theorem.totum.py`. I changed neither that file nor
any `h-*`, `r3-*`, `h4-*`, `CORE-H-*` file. The full check belongs to the final judge.

## 12. What stays open

1. **`effective_clearance_on_the_residual_branch`.** Decide `m(x) > d` for every rational `E = 0`
   start with not `ESC`. Reduces to r38/O1 plus r37 (section 8); carried, not closed.
2. **r38/O1.** A rational completely parabolic `E = 0` start (`m(x) > 0`), or a proof none exists.
3. **r37.** The boundary tie `m(x) = d` for a rational start (`m(x) > 0`), equivalently the rational
   limit-binary periapse equality (`rho_inf = d`) at `E < 0`.
4. **Read joins J1 to J6.** None is machine-checked (since 2026-12-17 the joins to `F-a`, `F-b`
   and `F-c` are calls; what they read is J2).

Theorem P and its consequences are *proved* (up to the named attainment step and the read joins); the
*decidable* verdict is open and reduced to r38/O1 and r37. `status = proved-conditional`, one open
residual, two readings refuted. Strict closure is false.
