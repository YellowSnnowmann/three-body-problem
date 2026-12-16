# 13. A data search for what a J could be made of: a library of 459 numbers, and what failed where

**The question.** Leaf B of `the_end_state.totum.py` asks for a set J of states at the turns of the far
body that the motion carries from turn to turn, for ever, and on which the pair that the far body left
keeps back a margin. Note 8 tried a handful of candidates (pair spin, u, v, R, linear mixes, bands).
This note does the search properly: many more numbers, runs of many starts that stay, leave, or are
still open, and tests that a finite run can judge.

**Verdict.**

- **Nothing survives, and the table of what fails where is the product.** No number of the library, and
  no mix of two, holds the turns of every start that stays and none of those of a start that leaves.
  The best number that holds half of the turns of both the mirrors (which stay, proved) and the nested
  Kepler orbits (which are only called stable) while at most 5% of held-out leaver turns lie above c
  holds 30% (31% in space). Shuffling the labels of the starts reaches 15% to 47% on the fit half.
- **What the data find again is symmetry and hierarchy, and nothing else.** The best numbers on the
  mirrors are the mirror itself: the far body has no spin about the pair, and is as far from each of
  the two. The best on the nested orbits are the adiabatic numbers of a hierarchy: the inner action,
  the far body's spin, the rule of Mardling and Aarseth. The first is reason 1a of
  `what_staying_rests_on`, which none of the 195 starts has. The second is KAM's road (note 9).
- **A hierarchy does not keep the pair from a hit, by floats.** Two open starts, 1743 (plane) and
  1102 (in space), have every far turn inside the stable region of Mardling and Aarseth, with R / r
  at least 25 and 16. In both, the pair's spin falls at every trip (by about two thirds on 1743), the
  inner orbit goes to e = 0.99, and the float run hits at t = 4597 and t = 8217. If that holds, the
  set J = {a_out (1 - e_out) / a_in >= 3.4} fails the no-hit part of leaf C. **This is a guess** of a
  float run: section 6 says what the exact stepper did with it.
- **A sharper test for a J.** A J holds no turn of a start that leaves (section 1). So a J has to
  tell the *early* turns of a start that will leave from those of one that stays. Every number here
  fails on that, at 5% of leaver turns above c, except where the controls were made to differ.
- **Nothing here says that a start stays.** B is a `sorry` for each candidate in `j_data.totum.py`.

Tags as in notes 7 to 12: **proved** (by the program, up to what it says it rests on), **mine** (my own
step in words), **textbook**, **float** (a float run, with no bound, a guess), **record** (a number in
a table of float runs, which a program reads back and nothing proves).

## 1. What a J has to do, said on turns

If J holds at a turn it holds at the next one, and the next one comes. A start that leaves has a last
turn. J cannot hold there, as no next turn comes. So J does not hold at the turn before it, which would
give it, and so on back (**mine**: a backward induction over the finitely many turns, in words;
`any_turn_on_a_start_that_leaves` of `what_could_be_kept` is the same step). So **a J = {g >= c} holds
no turn of a start that leaves or hits, and every turn of a start that stays.** That is a test on
turns. It is much stronger than "kept along one start", which a start that leaves also passes for a
long while, and it is what `j_data_score.separate` measures: c is the highest g (or its 95th
percentile) over all turns of the leavers in the fit half, the *recall* is the share of turns of the
starts that stay above c, and the *leak* is the share of held-out leaver turns above c.

## 2. The library

459 numbers of the state at each turn of the far body (`j_data_run.features`, `data/j_data/library.csv`):

- **100 base numbers.** The three pair energies (u for each pair is E of the pair - E, with E = -1), the
  three pair spins and their sum, the spin bound v of reason 7 for each pair, the Kepler elements of
  the inner and the outer orbit in Jacobi coordinates (energy, a, e, the actions, the eccentricity
  vectors and the angles between them and the far body), the mutual tilt and L_diff = |L| - |L_in| -
  |L_out|, the reach R of the far body and R / r, how fast it goes, the tide, the moment of inertia
  of Lagrange and Jacobi with its first and second rates, the stored and moving energy, and the
  virial ratio.
- **59 logs** of those that are always above 0, and **300 ratios** of 25 of them.
- Lengths are in G M^2 / W, so every number is the same for a start and its scalings. Masses and the
  far body's identity are left out, as the numbers of a start. A J may depend on them, and the
  floats pool them (section 5).

Each number was tested with its sign (g and -g), and each of the 4 within-start statistics.

## 3. The runs (all float: **guesses**)

`j_data_run.py` follows a start with an extrapolation stepper (Bulirsch and Stoer, 8 columns, error
1e-12 a step) and finds each turn of the far body (R R' goes from + to -, with the same two nearest)
and each turn of the pair, by bisection. Energy is kept to about 5e-11 on the controls.

| Class | Starts | With 6 or more far turns | What it is, and how far it is a control |
| --- | ---: | ---: | --- |
| `stay` | 100 | 95 | Mirrors: two equal bodies about an axis, the third on it, E below the floor of its pair. They stay (`tree_mirrors`: the third cannot get away). **Symmetric**: many numbers are 0 or 1 on them *because* of it |
| `closed` | 2 | 2 | The two closed motions of note 12 (masses 100, 2, 1 and 3, 4, 5), from their 18 digits. Stay, no symmetry; floats follow them to t = 400 |
| `hier` | 54 | 54 | Nested Kepler orbits, a_out / a_in from 4 to 12, e < 0.4, Mardling and Aarseth stable. 24 in a plane, 30 tilted. **Not proved to stay, and drawn from the very numbers that then separate them** |
| `leave` | 600 | 209 | `any_start` says, final, that one body leaves, within 1500 s. Most leave on the first trip, so 391 have fewer than 6 turns |
| `hit` | 60 | 14 | `any_start` says, final, that two hit |
| `open` | 89 | 86 | Undecided after two hours. Followed to t = 20000 or 500 s on the clock |

4,672 far turns of starts that leave, 250 of those that hit, 19,653 of mirrors, 2,138 of nested orbits,
44,179 of open starts. Everything from the first 400 turns of each start is judged. Half of the
starts of each class (by a hash of its name) fit c, the other half judge it.

**What the leaver class is.** It is the quickest to leave: the sample is those that `any_start` settled
within 1500 s, then those with at least 6 turns. A slow leaver, one that first looks like a stayer for
a thousand trips, is not in it unless it was settled soon, and such a start is what B is about. So
every "leak" below is at most what a fast leaver does. That is the limit of this data.

**The float runs say more about the open starts, as a hint only.** Of the 89, the floats ended 32 at
t = 20000 with the three still together, 23 on the clock, 21 with one body gone for good (R above
20 G M^2 / W and the far orbit unbound), and 13 with two within 1/1000. Those are 34 starts for the
exact stepper to settle (`data/j_data/starts.csv`, column `ended`); no float run settles anything.

## 4. Three tests, and what each found

### 4.1 Kept along one start (`singles.csv`, 458 numbers x 4 statistics)

A number is *kept* by a start if its fall below the first value never exceeds a fifth of its spread
(the 'fall'), no single trip lowers it by more (the 'step'), and the same for 'rise' and for the
spread itself ('wobble'). A start that stays has to keep any number that is a J. **Record:**

| Number | Mirrors | Nested orbits | Closed | Leaving | Hit | Open |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| u (pair energy), fall | 28% | 100% | 100% | 19% | 7% | 67% |
| u, one trip | 0% | 100% | 50% | 0% | 0% | 40% |
| L_in (pair spin), fall | 46% | 98% | 100% | 26% | 21% | 65% |
| L_in, one trip | 1% | 100% | 100% | 0% | 0% | 44% |
| v (spin to spare), fall | 49% | 92% | 100% | 31% | 21% | 54% |

So **u and the pair spin are not kept by the mirrors** (72% and 54% of them lose more than a fifth of
the spread, and 99% fall by that much in one trip), as note 8 found on named starts. Of 1,832
number-statistics, 18 are kept by 90% of the mirrors and of the nested orbits for 'fall' and 5 of those
by at most a fifth of the leavers, 20 and 15 for 'rise', 3 and 3 for one trip. All of them are the
inner action or the inner a (a_in, R / a_in, a_in / I) or far-spin ratios (L_out / Lam_in). But the
mirrors that carry them are 5 of the 95: **the inner pair of a mirror is unbound at a turn** (u above 1,
so no Kepler element), and the other 90 are left out. A J that is made of the elements of a bound inner
pair holds, at most, a sixteenth of the starts that stay for sure.

### 4.2 Turn by turn, one-sided (`separation*.csv`, `survivors.csv`)

At a leak of 5% or less on held-out leaver turns, with 3 starts or more in each class:

| What is held | Best number | Share of turns held |
| --- | --- | ---: |
| mirrors alone, c from the highest fit leaver turn | r_ik / r_jk near 1 (the far body is as far from each) | 58% |
| mirrors alone, 95th percentile | -L_out / r (the far body falls straight in) | 69% (71% in space) |
| mirrors and nested orbits, c from the highest | no number | 0.3% |
| mirrors and nested orbits, 95th percentile | -a_out / I | 30% (-R / I 31% in space) |
| nested orbits alone, c from the highest | a_out (1 - e_out) / a_in >= 3.37 | 100%, no leaver turn above, 223 starts |
| planar nested orbits alone | L_out (the far spin) >= 0.56, or a_out (1 - e_out) | 94% to 100%, 1 of 38 leaves above |

What the mirror numbers are is the symmetry: the far body has no spin and sits on the axis. They hold at
most 6% of the nested orbits (13% in space) and 24% of the open starts' turns. **That is reason 1a again
and no other J.** The nested orbits' numbers are those that made them (the rule is the stability
criterion that the controls were drawn by), and no leaver ever reached c: a fast leaver was never in
the stable region, as the rule says. They hold neither the mirror (0 of its turns, where defined) nor the
two closed motions (0%), and **a hierarchy is not a J that all starts that stay are in.**

Under shuffled labels of the fit half the best single number reached 0.15 to 0.47 (all starts) and 0.09
to 0.62 (space). The best number on both kinds of control, 0.30, is inside that.

### 4.3 Mixes of two (`pairs*.csv`, mixes of the best numbers, for three sets of starts)

The best numbers for each set (by their fit grade) were mixed at 20 angles (weights cos t, sin t of
the standardised numbers). The best with at least 3 mirrors and 3 nested orbits is the far spin ratio
plus s_wide / T, which holds 62% of the turns of the 3 mirrors where it is defined and 100% of the
nested orbits, with a leak of 3.9%. A J needs all the turns of the starts that
stay. Under shuffled labels the best mix on the fit half reached 0.23 to 0.77. **No mix is a J.**

### 4.4 What drifts before a start leaves (`precursors.csv`)

For each start, the mean of its last 3 far turns less its first 3, in units of the spread, over the
last 40 turns. The numbers that move most on starts that leave and not on the others are the ones that
show the far body going: the outer orbit widens (R, a_out rise, the action ratio falls), with an effect
size of 0.3 to 0.4 against the calm starts. There is no precursor that is not the departure itself.
**The pair energy u does not move before a leave** (median drift 0.0 to 0.1 of its spread).

### 4.5 Exact, on the harness (`exact_judgement.csv`, and `j_data.totum.py`)

The numbers that `what_could_be_kept_map.py` bounds exactly are u, v, R, r, and so R / r, u R / r,
u / (1 + v), each with its sign. A J = {g >= c} that holds all 45 turns of the mirror has c at most
the least of the upper bounds of g there. For each of those 14, a turn of a start that leaves (1334,
1400, 1777) has a lower bound of g at or above that, so it is in every such J. **Proved, with
fractions** (`no_threshold_on_the_numbers_of_the_harness_holds_the_mirror_and_none_of_the_leavers`; the
witness is turn 0, 1, 2, or 6 of start 1334). This is as strong as the harness can say, and no more:
it is a refutation of a threshold that does **not** depend on the masses and on E c^2, and the mirror
(1, 1, 1/2) has other masses than 1334. A J can depend on them.

## 5. What a J could now include, and what it cannot be

- **Cannot be:** u alone, or the pair spin alone (4.1; the mirrors lose them), a threshold on R / r
  or a threshold on the elements of a bound
  inner pair (the mirrors' inner pair is unbound at most turns).
- **Symmetry.** A J = a mirror (L_out = 0, r_ik = r_jk) is found by every test, closed for mirrors, and
  holds at most 24% of the open starts' turns (`separation*.csv`).
- **Hierarchy.** The adiabatic numbers (the inner action, a_in, and the ratio of Mardling and Aarseth)
  are held by the controls that were drawn to be hierarchical, and by no leaver that was sampled, and
  and 32 of the 86 open starts have each of their first 400 turns in J_H. This is where B would be KAM or Nekhoroshev territory, not a finite
  calculation. And two of those 16 end in a hit (4.6).
- **What this suggests and does not test.** Both failures say the same: a J has to be a number that is
  not lowered by the *slow* drift, not only by the fast swing. The averaged (secular) energy of the
  nested orbits is such a number: at the quadrupole order the planar average depends on e_in alone
  (**textbook**, not re-read here), so e_in does not move at that order, and the octupole term
  (the factor (a_in / a_out) e_out / (1 - e_out^2)) moves it. On 1743, e_in goes from 0.913 to 0.992. **This is a guess, untested here.** It would be
  the first number of the planar problem with an inside that is not made of the symmetry, if it is
  kept to higher order, and it would need what Nekhoroshev gives.

## 6. The two hits, and what the exact stepper did

**Float:** 1743 (plane, R / r from 25, ratio 4.63 to 4.79, 62 turns): L_in from 0.0396 to 0.0121,
every trip lowering it, e_in from 0.913 to 0.992, and r below 1/1000 at t = 4597. The inner pericentre goes from 0.0166 to 0.0015 in the units of the start. 1102 (in space, cos tilt between 0.99 and 1, 122
turns, ratio 5.01 to 5.78): L_in from 0.0994 to 0.0156, e_in from 0.719 to 0.994, hit at t = 8217. The
drift in L_in is smooth,
which a step error would not give, but **nothing here is a bound**.

**Exact:** not confirmed. `scratch/exact_hit.py` follows 1743 and 1102 with the exact stepper of `what_could_be_kept_map.py` (2400 s each, to t = 5000). Both were still running when this note was written and had printed nothing. So the two hits are float guesses: no exact run has shown or refuted them.

## 7. What failed where

| Candidate | Failed on | Evidence |
| --- | --- | --- |
| u >= h | the mirror (u from 0.34 to 3.56) and the three that leave | note 8; exact, 4.5 |
| pair spin v > 0, L_in >= h | mirrors lose it; 1743 and 1102 lose it by drift | 4.1; 4.6 (float) |
| u, v, R, r, R / r, mixes, with a sign | 1334 turn 0..6, for each of 14 | exact, 4.5 |
| any single number, both kinds that stay | 0.30 at best of the turns of both, 0.003 at c from the highest | 4.2 (float) |
| any mix of two, both kinds | 0.62 at best, and with 3 mirrors | 4.3 (float) |
| the stable region of Mardling and Aarseth | 1743 and 1102 hit with all turns in it | 4.6 (float), exact pending |
| mirror numbers (L_out = 0, r_ik = r_jk) | none that is a J, but they are the mirror | 4.2; reason 1a |

## 8. What was not done, and the limits

- **Every number in 4.1 to 4.4 is a float guess.** The stepper has no bound; its energy drift is small.
  A refutation here says where to look with exact bounds, and is not one.
- **The controls are few and made.** 95 mirrors that are symmetric, 2 closed motions, and 54 nested
  orbits drawn by the criterion that separates them. A start that stays without symmetry and without
  a hierarchy is not in the sample, because none is known (the closed motions are the only two).
- **The leavers are the fast ones.** 391 of 600 have fewer than 6 turns.
- **Masses and E c^2 are pooled.** J = {g >= c} with one c over all masses is what was tested; a J that
  depends on them is not refuted by it. Only 3 mass classes could be tested exactly.
- **Only the far turns and the pair's own turns were recorded** (the latter, 400 per start, were not
  judged).
- **Pairs of numbers, not triples,** and a fixed grid of angles. No nonlinear mix.
- **The secular energy was not computed.** That is the first thing to do.

## 9. Files and how to reproduce

`j_data_run.py` (stepper and the library), `j_data_score.py` (statistics), `j_data_map.py` (plan, run,
score, separate, combine, precursor, drift, witness, survivors, harness, and `all`), `j_data.totum.py`
(what is claimed), `data/j_data/` (the tables, each under 2 MB). The float runs are in
`scratch/turns/` (not kept), made by `uv run python examples/three_bodies/j_data_map.py run
--jobs 16`, and the tables by `... all`. The exact judging
is quick: `uv run totum examples/three_bodies/j_data.totum.py`.
