# b4-f-foundations-staying-branch-kam

Residual **f-foundations-r13** (group f-foundations, node F2, D parent). The parent theorem is
`some_livelier_motions_stay_too` in
[`for_ever_staying.chem.py`](../for_ever_staying.chem.py) (lines 1309 to 1327), the "fenced in
by a torus" branch, Theorem B2 of [note 4](../notes/4-can-staying-together-be-proved.md). That
file has five named `sorry`s. This leaf states each as a precise lemma, proves the arithmetic and
logical assembly that is in reach, corrects one stated hypothesis, and pins the one missing
machine-checked input.

Program: `b4-f-foundations-staying-branch-kam.chem.py`.

**Status: reduced.** The five gaps are split into lemmas with exact hypotheses, and the parent is
assembled from them. New this round: the *arithmetic* of the KAM inequality and of the
start-inside step is proved in the program, on the repo's own exact stored numbers for B2; the
file's stated rotation number is corrected; and the one missing machine-checked input is named
precisely. The deep analytic input itself is still not in a chemlean program.
`strict_closed = false`.

## Sources, and whether read

| Source | Status |
| --- | --- |
| `three_bodies/for_ever_staying.chem.py` | **read in full** (last round and this) |
| `three_bodies/two_come_back.py`, `kam_b2_taylor.py` | header and the parts `two_come_back` uses; **not** line by line |
| `three_bodies/for_ever_fence_kam.chem.py` | **read**: the FHL statement, `KamNumbers`, `what_the_kam_theorem_asks` |
| `three_bodies/for_ever_fence_named.chem.py` | **read**: the mechanized sibling proof, `_rest`, `_farthest_miss`, `_second_number`, `_asked`, `the_start_is_inside` |
| `three_bodies/kam_b2_map.py` | **read**; `--rotation` **re-run this round** (float evidence) |
| `three_bodies/b2_inside.chem.py`, `b2_section.chem.py`, `b2_iteration.chem.py` | **read**; **run this round**, all pass |
| `three_bodies/data/kam_b2_answer.json`, `data/kam_b2_curve.json` | **read**: the exact stored numbers used below |
| `notes/4`, `notes/9`, `notes/22` | **read in full** |
| Figueras, Haro, Luque, arXiv:1601.00084, Theorem 2.5 | **read** (statement, H1-H5, (23), Remark 2.7, section 5.6, (108)-(109)) |
| Munkres, *Topology*, 2nd ed., sections 62 and 63 | **quoted, not looked up.** Named `sorry`s. |

No float is used as proof. The rotation measurement is marked as evidence; the stored KAM numbers
are used as *data* (see section 4), and the program says so.

## 0. Verdict

1. **The five named `sorry`s are split as G1 to G5** (section 2), with exact hypotheses, the step
   each supplies, and its dependencies. G1 is independent of the fence; G2 to G5 are the four the
   parent needs.
2. **The parent assembly is shown** (section 6): given G2 to G5 and the `two_come_back` region,
   `some_livelier_motions_stay_too` follows. The energy, pair-gap and height arithmetic is proved
   in the program.
3. **G2 and G3 are wrongly keyed.** The file says P turns by `w = (405 - sqrt(5))/1390 = 0.28976`.
   That is not the rotation number of P on its curve (section 3). The corrected witness is the
   golden share `(5 + sqrt(5))/10 = 0.7236`.
4. **The KAM inequality's arithmetic is now proved, on the repo's own numbers** (section 4): fed
   the exact stored `KamNumbers` for B2, equation (108)-(109) gives `asked = 0.2306 < 1` with
   `dist = 0.0134 > 0`. The start-inside arithmetic is proved too: `J0 = 0.8202 < 9/10`.
5. **The one missing machine-checked input is pinned** (section 4): a bound on the return map over
   complex discs. The sibling start `for_ever_fence_named` gets this from `_tube`, mechanized; for
   B2 `_tube` fails at the size, and the bound lives only in research scripts.
6. No node is closed. `strict_closed = false`.

## 1. Setting

`G = 1`, masses `1, 1, 1/10`; the pair at `(1/2, 0, 0)` and `(-1/2, 0, 0)` with velocities
`(0, 11/10, 0)` and `(0, -11/10, 0)`; the third at their middle moving up the axis at `1/2`. The
pair spin is `c = 11/10` and the energy is `E = -187/1050`, so `4 E c^2 = -22627/26250 > -1`: the
energy-and-spin test does not apply, and a fence is needed. The section is "the two are nearest";
`P` is the first return. The two section coordinates are the third's height `h` and speed `h'`.

What the old file supplies without a `sorry`:

- `the_start_has_energy_enough_to_part` (energy value, `E < 0`, `4 E c^2 > -1`, pair-gap bound);
- `the_two_come_back_each_time` (P defined, one to one, no jumps on `|h| <= 1/5`, `|h'| <= 13/20`,
  return time 29 to 30, `|h| < 5/4` on the way) from `two_come_back.py` and `kam_b2_taylor.py`,
  with joins by reading;
- `the_clock_of_the_pair_is_right`, `one_nearest_moment_for_each_point`, and the Diophantine
  theorems `no_fraction_is_the_root_of_5`, `two_factors_have_a_large_product`,
  `the_share_is_far_from_fractions`.

## 2. The five `sorry`s, split

| Gap | File line | Lemma | Step it supplies | Depends on |
| --- | ---: | --- | --- | --- |
| G1 | 1003 | `two_light_ones_stay_with_a_heavy_one` | a separate rational start stays | nothing |
| G2 | 1258 | L2a + L2b: near-closing curve | an explicit approximate invariant curve | none |
| G3 | 1271 | L3a + L3b: KAM theorem + inputs | a true invariant curve near K | G2, H5 |
| G4 | 1282 | L4: start inside | the start lies inside K and so inside K_inf | G2, G3 |
| G5 | 1300 | L5a + L5b + L5c: fence | the inside is mapped to itself | textbook |

### G1. The two-light start (line 1003)

**Exact claim.** `G = 1`; masses `1, 1/1000, 1/1000` at `(0,0,0)`, `(1,0,0)`, `(-3,0,0)` with
velocities `(0,0,0)`, `(0,1,0)`, `(0,-577/1000,0)`. No mutual distance is unbounded and the motion
exists for all time.

**Status: open, no method.** The file itself says "open, and we know no method". This gap is
**not used by the parent**. It is stated here only so the five are covered.

### G2. The near-closing curve (line 1258)

**L2a (data).** There are rational Fourier coefficients such that `K(a) = (h, h')(a)`, `0 <= a < 1`,
with odd waves in `h` and even waves in `h'`, is a simple closed curve in `|h| <= 1/5`,
`|h'| <= 13/20`, is a graph in its chart, meets `h = 0` near `h' = +-0.54`, and goes round once in
`a`. The repo's `data/kam_b2_curve.json` holds such a list (24 waves), from `kam_b2_curve.py`.

**L2b (interval check).** For that `K` and `P`, with `w = (5 + sqrt(5))/10`,
`|P(K(a)) - K(a + w)| <= 1.15e-23` on a complex strip of width `1/125`, and the first two
derivatives of `P` are bounded there by the `KamNumbers` the theorem asks for.

**Status: open, script data.** Note 9 section 6 ran the computation for B2 and stored the exact
output in `data/kam_b2_answer.json` (`miss = 1.8428...e-23`). The scripts are research code and no
chemlean program reruns them. **The `w` the old file states (0.28976) is wrong (section 3).**

### G3. The KAM theorem and its inputs (line 1271)

**L3a (external, read).** Figueras, Haro, Luque, Theorem 2.5, with `n = 1`, `tau = 1`. Let `P` be
an exact symplectic map of a 2-dimensional annulus `A`, analytic and bounded with its first two
derivatives on a complex strip `B` (H1); let `K` be analytic on `T^1_rho`, inside `B` with room,
with bounded rate (H2); let a frame `N0` and the twist matrix `T` be bounded with
`|<T>^-1| < sigma_T` (H3, H4); let `w` be `(gamma, tau)`-Diophantine, `|k w - l| >= gamma / k` for
all whole `k > 0`, `l` (H5). If `C1 ||E||_rho / (gamma^4 rho^4) < 1`, where
`E(t) = P(K(t)) - K(t + w)`, then there is a `P`-invariant embedding `K_inf` with frequency `w`,
analytic on a narrower strip, and `||K_inf - K|| <= C2 ||E||_rho / (gamma^2 rho^2)`. `C1`, `C2`
are (72), (73), with the constants of section 5.6 in (108), (109). Statement read; the theorem is
not re-proved and the constants are not transcribed (the program uses the form
`what_the_kam_theorem_asks`, matching `for_ever_fence_kam`).

**L3b (inputs).** `P` and `K` satisfy H1 to H5 with the `KamNumbers` bounds, and (23) is below 1.
H5 is `the_golden_share_is_diophantine` with `gamma = 1/4`, `tau = 1` (proved in the program).
**The arithmetic of (23), on the exact stored numbers, is proved in the program this round**
(`the_stored_b2_kam_numbers_clear_the_inequality`: `dist > 0`, `asked = 0.2306 < 1`). What is not
in a chemlean program is the bound on `P` over complex discs, H1's `c_DF`, `c_D2F` (section 4).

### G4. The start is inside (line 1282)

**Exact claim.** At the section the start is `(h, h') = (0, 1/2)`. In the (angle, `J`) chart the
curve is a graph `J = v(a)` winding once, so its inside is `{J < v(a)}`. The start has
`J0 = ((11/20)/S)^2/(2A) = 0.8202 < 9/10`, and the stored curve has `v(0) >= 1` and
`sum_{j>=1}|v_j| <= 4719/100000`, so `min v >= 0.95281 > 9/10`. Hence `J0 < 9/10 < min v`: the
start is inside `K`, and so inside `K_inf`.

**Status: the arithmetic is proved this round** (`the_b2_start_lies_inside_the_curve`). The two
curve floors are script data from `data/kam_b2_curve.json`. The file's stronger demand (a planar
separation of over `1/20`) is not needed; the `J`-margins suffice.

### G5. The fence is never crossed (line 1300)

**L5a (Jordan, textbook).** A simple closed curve in the plane has a bounded connected inside `A`
and an unbounded connected outside `B`; both are connected and the curve is the boundary of each.
Munkres, section 63. **Quoted, not read.**

**L5b (Brouwer, textbook).** An injective continuous map from an open subset of `R^2` to `R^2` is
open, hence a homeomorphism onto its image, and maps boundaries to boundaries. Munkres, section 62.
**Quoted, not read.**

**L5c (the fence).** Let `P` be continuous and one to one on an open set containing the closed
inside `A` of a simple closed curve `K`, with `P(K) = K`. Then `P(A)` is open and connected; its
boundary is `P(partial A) = K`; by L5a it is `A` or `B`; it is bounded (the image of a bounded set),
so it is `A`. Hence `P^n(A)` is in `A` for every `n >= 0`, and a start inside stays inside for
ever. **Status: reduced to L5a and L5b plus one hand argument** (same as
`for_ever_fence_named.one_start_never_parts`, in words there).

## 3. The rotation number is wrong: a correction

The old file says `P` turns by `w = (405 - sqrt(5))/1390 = 0.28976`, and proves
`|k w - l| >= 1/(6 k)` for it. The arithmetic is correct. The number is not the rotation number of
`P` on its curve:

- `kam_b2_map.py --rotation`, **re-run this round**, measures the share of a turn per return of
  this exact map as `0.73646` at radius `0.163` and `0.72497` at `0.18` (floats, 2000 RK steps a
  turn; the start is at radius `0.16113`). This is evidence, not proof.
- Note 9 section 3 and `for_ever_fence_kam` use `w = (5 + sqrt(5))/10 = 0.7236` for this same
  start, and note 9 section 6 got the KAM number `0.231` for it.
- Rotation number is invariant under a change of coordinates that conjugates the maps. The two
  numbers differ by more than `2/5` (proved: `the_two_proposed_rotation_numbers_differ`). So they
  cannot both be the rotation number of one invariant curve.

The maps match. `kam_b2_map`'s `_rates` are `(dw, 1 + (1/20) q - w, dy, -y + y (1 - q)/w)` with
`q = (1/4 + y^2)^{-3/2}`, i.e. `W'' = 1 + 1/(20 D^3) - W`, `y'' = -y + y(1 - D^{-3})/W`, the same
equations as `for_ever_fence_named` and note 22, run at B2's energy (not the named start's: note 9
gives `H = -0.8620` for B2 against `-0.9173` for the named start). The chart is a diagonal linear
rescale of `(h, h')`, a conjugacy. So `for_ever_staying`'s `P` has rotation `~0.72` too.

Consequence. The file's `a_curve_nearly_closes` describes a curve that encloses the start, so at
radius above `0.161`; note 9 section 3 fixes the corrected curve at radius about `0.18`. At that
radius the float evidence puts the map's rotation at about `0.72`. A curve there turning by `0.29`
would be inconsistent with the dynamics; the specific G2 statement is at best unsupported, and the
float evidence says it is false. The corrected rotation is the golden share, already used by
`for_ever_fence_kam`; its Diophantine bound `gamma = 1/4` is proved in the program.

This corrects a stale claim. It does not refute the parent: the parent says the start stays, and
the fence can still work with the golden share. It refutes the particular certificate the file
states.

## 4. The precise obstruction (new this round)

The repo already closes a **sibling** start the same way `for_ever_staying` tries to.
`for_ever_fence_named.one_start_never_parts` is a mechanized proof for the start whose third moves
at `1/10` (a different energy, `H = -0.9173` against B2's `-0.8620`). Its single shown-except-cited
step is the FHL theorem; every other number is computed inside a chemlean program (`_rest`,
`_farthest_miss`, `_second_number`, `_asked`), resting on the Gronwall bound `_tube` in `_tube`'s
own file. **For B2 that bound fails.** Note 9 section 4 records that `_tube` stops at about a tenth
of B2's size: the nonlinear pull is quadratic (`~6 eps^2`), while the Gronwall bound lets it grow,
so it runs off before a turn at B2's radius. Note 9 section 6 replaced `_tube` with Taylor models
over 20 complex discs and got the numbers now stored in `data/kam_b2_answer.json` -- but those are
research scripts (`kam_b2_taylor.py`, `kam_b2_fence.py`, `kam_b2_curve.py`), and no chemlean
program reruns them.

So the missing machine-checked input, relative to the sibling's status, is **a bound on the return
map `P` over complex discs near `K`** (H1's `c_DF`, `c_D2F`); with it the miss follows by the
sibling's `_farthest_miss` machinery. Everything else in this leaf is proved or cited. What the
program *does* prove on the stored data is that the arithmetic is not the obstacle: the inequality
`(23) < 1` holds with room (`asked = 0.2306`), so if the bounds are as the scripts say, the FHL
theorem gives the invariant curve.

## 5. The alternative route (note 22)

[Note 22](../notes/22-b2-barrier.md) proves `121/280 < every mutual distance < 242/35` for B2 by a
Newton correction of the trial curve, with **no KAM theorem as a premise**, and a topology
argument that the resulting invariant torus separates. Its iteration is given in full (sections 4
and 5), and the scalar parts are mechanized in `b2_section.chem.py`, `b2_iteration.chem.py`,
`b2_inside.chem.py` (all **run this round**, all pass; `b2_inside` proves `J0 < 9/10`). The
integrator and enclosure parts are scripts (`b2_barrier.py`, `kam_b2_taylor.py`), and note 22 says
"there is no independent proof checker for the whole argument". It is the closest thing to a
closure of this branch and is recorded as an alternative, not used.

## 6. Assembly, and coverage of the parent

The parent returns the conjunction:

```text
the_start_has_energy_enough_to_part()    no sorry
and the_two_come_back_each_time()        computations + joins by reading
and a_true_curve_is_near()               = G2 + G3 + Diophantine
and the_start_is_inside()                = G4
and a_closed_fence_is_never_crossed()    = G5
```

The program's `the_staying_branch_is_fenced` conjoins:

- the energy and pair-gap arithmetic (`the_b2_start_can_part`,
  `the_pair_gap_is_below_787_over_100`), all proved;
- the two proposed rotation numbers differ (proved) and the golden share is Diophantine (proved);
- the rotation correction (float evidence, named `sorry`);
- the `two_come_back` region (read join, named `sorry`);
- L2a, L2b, L3a, L3b, G4, G5 (named `sorry`s);
- the pair-gap and third-to-pair arithmetic `the_third_stays_within_four_and_a_sixth_of_the_pair`
  (proved).

The pair is within `1470/187 < 7.87`; the third is within `5/4` of their middle, so its distance to
either pair body is at most `sqrt((r/2)^2 + h^2) < 4.14`. The pair distance `7.87` is the larger, so
every mutual distance is below `7.87 < 8`. The returns take
29 to 30 units and repeat for ever, so the three stay together, with energy enough to part. That is
the parent, conditional on the named inputs.

**Coverage.** The parent's claim is exactly the conjunction of its five inputs. G1 is not among
them; G2 to G5 cover the four that are. Each case of "the start stays" is: the start is inside
(G4); every return stays inside (G5, from the invariant curve of G3 built on G2); between returns
the motion is bounded (the `two_come_back` region and the diameter arithmetic). There is no
unlisted case.

## 7. What is proved, cited, open

**Proved in the program, no sorry.** `the_b2_start_can_part`; `the_share_is_diophantine` (the old
`w`, `gamma = 1/6`, correct arithmetic but the wrong number); `the_golden_share_is_diophantine`
(the corrected `w`, `gamma = 1/4`); `the_two_proposed_rotation_numbers_differ`;
`the_pair_gap_is_below_787_over_100`;
`the_third_stays_within_four_and_a_sixth_of_the_pair`; **new**:
`the_constant_of_russmann`, `the_stored_b2_kam_numbers_clear_the_inequality` (the KAM inequality's
arithmetic on the stored data), `the_b2_start_lies_inside_the_curve` (the start-inside arithmetic).

**Cited and read.** FHL Theorem 2.5, H1 to H5, (23), Remark 2.7, (108)-(109).

**Quoted, not read.** Munkres sections 62 and 63 (Jordan and Brouwer).

**Open.** G1 (independent). L2a and L2b (script data, not in a chemlean program). L3b (the
complex-disc bound on `P`, the pinned obstruction). The stored curve floors for G4. The
`two_come_back` joins. The FHL theorem and the two textbook facts.

## 8. The program and its checks

`uv run chemlean three_bodies/leaves/b4-f-foundations-staying-branch-kam.chem.py` reports:

```text
not finished (24 theorems; resting 13 on sorry, 6 on assumptions)
```

and prints, from the stored B2 numbers:

```text
G3 on the stored B2 numbers: K is 0.01342095618 from the edge of the region;
the number that has to be below 1 is 0.2305676759;
the true curve is within 3.360515355e-14 of K,
and J at the B2 start is 0.8202196876, below 9/10.
```

`--sorries` lists ten named gaps (the same ten names as the previous pass, but the arithmetic of
L3b and G4 is no longer among them):

```text
the_rotation_number_of_the_curve_is_the_golden_share   (float evidence)
two_light_ones_stay_with_a_heavy_one                   (G1)
a_near_closing_curve_exists                            (L2a)
the_near_closing_certificate_checks                    (L2b)
the_kam_theorem_of_figueras_haro_luque                 (L3a)
the_kam_inputs_hold_for_this_map_and_curve             (L3b: the complex-disc bound only)
the_start_is_inside                                    (G4: the curve floors only)
the_jordan_curve_theorem                               (L5a)
brouwer_invariance_of_domain                           (L5b)
the_two_come_back_region_is_the_section_map            (read join)
```

`--evidence` shows `the_stored_b2_kam_numbers_clear_the_inequality` and
`the_b2_start_lies_inside_the_curve` rest on nothing but their own numbers. `ruff check` and
`ruff format --check` pass. Full checks (repo ruff, pytest, `--sorries` on
`general_theorem.chem.py`) belong to the final judge.

The program is self-contained. It uses no other program, no float, and does not touch
`for_ever_staying.chem.py`.

## 9. Residual f-foundations-r13 after this leaf

- The five sorries are precise lemmas with exact hypotheses and dependencies.
- The KAM inequality's arithmetic and the start-inside arithmetic are proved, on the repo's exact
  stored numbers for B2.
- The file's stated rotation number is corrected to the golden share; its Diophantine constant
  `1/4` is proved.
- The single missing machine-checked input is pinned: the complex-disc bound on `P` (the analogue
  of `_tube`), which `_tube` gives for the sibling start and cannot for B2.
- Still open: that bound in a chemlean program, the two textbook topology facts, the
  `two_come_back` joins, and G1 (independent).
- Note 22's Newton route is the nearest alternative and should be checked independently before it
  is used to close the branch.
