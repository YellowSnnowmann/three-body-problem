# 14. Leaf B for starts that are not two nested ellipses

**The question.** Leaf B of [`the_end_state.chem.py`](../the_end_state.chem.py) asks, for a start with
E < 0 and no hit, for a set J that the motion carries from one turn of the far body to the next, on
which the pair keeps back a fixed share of the energy. It is open for every start without a symmetry.
This note takes the 130 of the 195 starts that are **not two nested Kepler ellipses**
([`kam_for_the_195.csv`](../data/kam_for_the_195.csv), class other than `nested`; 127 of them are
"three comparable" in [`what_staying_needs.csv`](../data/what_staying_needs.csv)). For them there is
no small number, as the ratio of the two sizes is for the nested ones. What can still be said?

```sh
uv run chemlean examples/three_bodies/b_comparable.chem.py    # about 10 s
uv run chemlean --sorries examples/three_bodies/b_comparable.chem.py
```

[`b_comparable_map.py`](../b_comparable_map.py) made the tables `b_comparable_s1.csv` (exact) and
`b_comparable_runs.csv` (floats, **a guess, it proves nothing**).

**Verdict.**

- **Leaf B is not closed for any of the 130, and nothing here makes a start stay.** Of the 130, two
  hours of exact run settled 86 (67 leave, 19 hit). **44 are open** (34 late, 10 waiting).
- **Proved here, and new: the far regime starts much sooner than S1 says.** The size S1 of
  `fact_what_is_left` has a factor 1/d in it, from a crude bound on the spin of the near pair. With
  the far body beyond rho + G m_f (m_a + m_b) / W the pair has E_pair <= 0 (0.1), a pair like that
  has Lp^2 <= 2 mu12 G ma mb rho (0.2), and that has no d (0.3). The sharper size S1' is 39 to
  62,100 rho0 for the 130 (118 in the middle), against 1,100 to 3.7e10 times the start's reach for
  the old S1. This is joined to `fact_what_is_left` **by reading**: I read each of its theorems
  that takes S1, and each is about one moment, so each takes j^2 <= jm^2 only there. Check that first.
- **The far regime is not reached in the runs.** The far body passed S1' in 3 of the 130 float runs
  and in none of the 44 open starts. The 24 of the 44 whose run ends do so in a hit (7) or in leaving
  (17), by a guess. So for the open starts the claim is B0.3: "R <= S1' for ever", a bounded set that
  is never left. Note 8 saw almost no turn beyond S1 because S1 was too large by about rho / d.
- **Chaos, as far as a run tells.** All 20 open runs that were still bound when their budget ended
  (232 to 3,331 time units, 999 to 2,549 swings) stretch a near orbit exponentially: 0.028 to 0.455
  per time unit, 0.022 to 0.55 per swing, and the rate in the second half is 0.2 to 6.6 times that
  in the first (middle 0.85). None looks regular. **A J of torus type has no support in the runs.**
- **A float fate is not the fate.** Of 71 starts that both a float run and the two-hour exact run
  ended, the float fate is the exact one for 58 and not for 13. That is what a positive rate
  predicts: a float orbit follows the true one for a while only.

Tags: **proved** (checked by the program, up to what it says), **measured** (a float run),
**assumed** (textbook), **refuted** (a witness), **sorry** (open, stated).

## The tree

```text
Q  E < 0, no symmetry, not nested (130): STAY and NOHIT?
|- 0  The far regime starts much sooner than S1 says
|  |- 0.1 R - rho >= G m_f (m_a + m_b) / W  =>  E_pair <= 0              proved here
|  |- 0.2 E_pair <= 0  =>  Lp^2 <= 2 mu12 G ma mb rho                    proved here
|  |- 0.3 the old bound has rho / d more; S1 grows like 1 / d            proved here
|  `- 0.4 S1' for the 130, in fractions                                  proved here, read-joined
|- B0  Is the far regime reached at all?
|  |- B0.1 R <= S1' for all t  =>  STAY                                  proved here
|  |- B0.2 the runs: beyond S1' in 3 of 130, in none of the 44 open      measured
|  `- B0.3 R <= S1' for all t, for each of the 44                        SORRY
|- B1  Inside S1': comparable distances, no small number
|  |- B1.1 a J with an inside is never carried into itself               assumed: Liouville
|  |- B1.2 energy and spin alone fence no start                          proved (note 8), step in words
|  |- B1.3 a J that holds a box round x0                                 refuted for 29 of the 44
|  |- B1.4 a KAM torus from two nested ellipses                          proved (data): none of the 130
|  |- B1.5 up to T, "no two within d" and the sizes, with bounds         proved: `settled_by_proof`
|  `- B1.6 the cost of B1.5: lambda T / ln 2 more bits                   measured
|- B2  Beyond S1': the trips
|  |- B2.1 each trip turns back or goes out                              proved: `fact_what_is_left`
|  |- B2.2 STAY <=> a margin at each turn                                proved: `the_end_state`
|  |- B2.3 an increment per trip is small only beyond S1'                SORRY
|  `- B2.4 a set of entry states carried to the next entry               SORRY: this is B
|- B3  A number kept, or not?
|  |- B3.1 the 20 long open runs stretch exponentially                   measured
|  `- B3.2 a float fate is wrong for 13 of 71                            measured
`- B4  Closure
   |- B4.1 for the 24 whose run ends: more run time, not a J             measured
   `- B4.2 a closed set of whole motions, no hit, for each of the 44     SORRY
```

10 proved, 1 refuted, 1 assumed, 5 measured, 4 sorry. `b_comparable.chem.py` prints it, with the
counts below, and checks that each leaf names a theorem that exists.

## 0. What is proved, and why it matters

`the_spin_of_the_far_body_is_bounded` writes the spin of the far body as L - Lp, and bounds Lp by
`2 mu12 rho^2 T bar`, with T bar = G P / d the most that the motion can be (all of it, if two
bodies came within d). That makes S1 = max(8 rho, 2 C / K) grow like 1 / d. For d = 1/1000 m it is
1,093 to 3.7e10 times the largest distance at the start, over the 130.

The pair's energy is E_pair = E - T_far + I. I is the pull of the far body on the pair, as energy,
and is at most G m_f (m_a + m_b) / (R - rho). With E = -W, the pair has E_pair <= 0 once R - rho >=
G m_f (m_a + m_b) / W (0.1). Then T_pair <= G ma mb / r, and Lp^2 <= mu12^2 r^2 v^2 = 2 mu12 r^2
T_pair <= 2 mu12 G ma mb r (0.2). The bound has rho in it and no d. It is smaller than the old one
when d <= rho (0.3). The three theorems are checked by the prover.

S1' is the largest of 8 rho, 2 C' / K (C' with the new spin bound), rho + G m_f (m_a + m_b) / W, and
24 rho0 (the last so that the near pair is alone, as in `a_distance_is_near_or_far_and_never_
between`), over the three choices of the far body. The map computes it with fractions, W from
below, so S1' is an upper bound, and so a size that holds. The `data/b_comparable_s1.csv` has it
as a float, to print.

## B0. Which regime

Two cases, said exactly.

- **N: never beyond S1'.** R <= S1' for all t. Then every distance is at most S1' + rho (B0.1), so
  the start stays, and the claim is exactly "R <= S1' for all t". It is of the same kind as B itself:
  a claim for all t, which a run can refute (the far body passes S1') and never show. For the 44
  open starts it is open (B0.3). It is the statement
  `staying_is_to_be_in_a_bounded_set_that_is_never_left`, with the bounded set named.
- **P: beyond S1' at some time.** Then each trip beyond S1' turns back or goes out (B2.1), and STAY
  is a margin at each turn (B2.2). The far body may also never return below S1', which is leaving.

In the runs, case P holds for 3 of 130 (the far body is beyond S1' at some time; they are not open
starts), and for none of the 44. This is partly the guess that stops a run: a body that is beyond
20 rho0, going out, with more than the energy to come back, is called "leaves" and the run stops,
and 20 rho0 is below S1' (39 rho0 or more). So the table does not say that those 17 never pass S1'
if left to run. It says that no run of the 20 that stayed bound passed it either: their largest R
is 1.2 to 81 rho0 against S1' of 41 to 868 rho0.

## B1. The inside

A start in R <= S1' for all t is a bounded motion with comparable distances. What can J be?

- **Whole motions only** (B1.1). By Liouville (assumed: the motion keeps volume), no region with an
  inside is carried strictly into itself. `no_wall_is_crossed_one_way_only` has it.
- **Not energy and spin** (B1.2). They reach every size from each start (note 8, with a step in
  words).
- **Not a box** (B1.3). For 29 of the 44 an exact neighbour within 1/1000 is proved to leave or hit
  ([`who_leaves_nearby.csv`](../data/who_leaves_nearby.csv)). So no J holds the box of that
  half-width round the start. For the 15 others no neighbour was proved, and none of them is a
  regular-looking run (B3). The widest proved width is 1/1000 for 22 of the 29, 1/10^6 for 5, and 1/10^9 for 2.
- **Not a KAM torus from two nested ellipses** (B1.4). None of the 130 is nested, by definition.
  KAM for other near-integrable shapes is not known to apply (note 9 gives its reasons).
- **A finite horizon is fine** (B1.5). `settled_by` proves, for an exact start and a time T: a hit, a
  leaver, or "together at T" with bounds. The cost is bits. A rate of lambda per unit of time means
  that about lambda T / ln 2 bits are lost over T (B1.6, measured). Over the horizon of the 20 long
  open runs that is 68 to 1,142 bits, 353 in the middle. The exact runs of two hours used 100 to
  170 bits.

## B2. The trips

Beyond S1' the pull of the far body on the pair is a small perturbation, as in the nested case:
rho / R <= 1/12 there. So the increments of E_pair over a trip are small *on a trip*. What is
lost is this. A nested start is in that regime on every trip, so the first return map is
close to the identity, and a KAM theorem or an averaging argument can use that. Here the far body
comes back inside S1' (or leaves), and what it brings to the next entry is what the inside phase
did to it: a scattering of three bodies with no small number. So a bound on one trip (B2.3) does not
give a margin for every n; for that, the entry states have to be controlled (B2.4), and that is B.

## B3. Is a number kept?

The map runs each start with a neighbour at 1e-8 of the scale (in units of rho0 and
sqrt(rho0^3 / G M)), takes the neighbour back to that distance after every step, and adds the log
of the stretch (Benettin). All are floats, with Dormand-Prince 5(4), tolerance 1e-10, and a budget
of 120 s of processor time. A regular motion stretches like the number of swings, so its log
stretch is the log of the swings, up to a few; the index in `counts()` is the log stretch over the
log of 1 + the swings, which is below 4 for such a run.

- **The 20 open runs that were still bound** (124, 220, 237, 350, 470, 554, 663, 829, 837, 1147,
  1265, 1306, 1492, 1522, 1609, 1639, 1652, 1680, 1739, 1996): the index is at least 6.6, the log
  stretch is 47 to 792, and the rate is 0.028 to 0.455 per unit, 0.166 in the middle. The smallest
  rate is 1522 at 0.028, with a log stretch of 56 over 2,549 swings: slow, but growing like
  exp(0.028 t), and not like t.
- **The regular-looking runs of all 130** (a run that used its whole budget, 1,000 swings or more,
  and has index below 4): 1152 and 1394. Both are exact *leaves* in the two-hour table, so the
  regularity is that of a body drifting out. **None of the 44 open starts is regular-looking**, so
  none is a candidate for a J of torus type in this case.
- **Float fates** (B3.2): 58 of 71 equal the exact one. The 13 that differ (8 of them are a hit by
  the exact run and "leaves" in floats, and 5 the other way) are why a float fate is a guess.

This is **evidence against** a kept number, and not a proof: a positive finite-time rate over a
few thousand swings does not exclude a thin kept set (a KAM torus has no stretch, and its
neighbours stretch only by the 1/t of a shear). The runs do not show that. It is a witness for "no J
of KAM-torus type is plausible" in the sense of the task, and for nothing more.

## B4. Closure

- **For the 24 whose run ends in a hit or in leaving** (17 leave, 7 hit: 98, 100, 306, 380, 422, 882,
  1129, 1181, 1296, 1390, 1452, 1625, 1665, 1749, 1790, 1867, 1922 leave; 317, 379, 893, 1072, 1484,
  1769, 1835 hit), the right programme is more exact run time. A float run is not a proof, and 13 of
  71 float fates were wrong, so this is a plan and not a result. Of these 24, 23 have a proved
  neighbour that leaves or hits as well (`who_leaves_nearby.csv`); of the 20 that stay bound, 6 do.
- **For the 20 that stay bound in the runs**: B0.3, B2.3, and B2.4 are all one claim. There is no
  regular-looking run, so no torus; and a chaotic orbit's closure is a set of positive measure with
  no known shape. That is the question of Herman (`negative_energy_tree` 7.3).

## What remains, and what the other trees share

**The core:** B4.2. For each of the 44, a bounded, closed set of whole motions, with no hit, that
holds the start; or the proof that it leaves or hits. The 20 long runs say that, if it exists, it is
not a torus. The smallest exact statement is B2.4: a set of states at R = S1' going out, carried by
the map from one entry to the next into itself, with E_pair >= E + e on it. It is leaf B again, in the
form that the sharper S1' gives it.

Same statement as in the other cases, for the lead to merge:

| Here | The same as |
| --- | --- |
| B0.3 | `staying_is_to_be_in_a_bounded_set_that_is_never_left`, for every case |
| B1.1 | 5.4 of `negative_energy_tree` (no funnel) |
| B1.2 | 5.5 of `negative_energy_tree` (energy and spin alone) |
| B1.3 | `who_leaves_nearby`, for every case |
| B2.1, B2.2 | 5.1 of `negative_energy_tree`, for every case |
| B2.4, B4.2 | 5.3, leaf B itself: one energy of any pair (37 of the 44) and three spins (7); 3 of the 44 are planar |
| 0.1 to 0.4 | the sharper S1', which helps **every** case, nested too: it needs no d |

Different here: B0.3 as an everyday case (no run reaches S1'), the index of B3, and the absence of
a small number inside S1'.

## What this does not do

It does not show any start stays, and it does not show that a J of another kind than a torus does
not exist. S1' is read-joined, not prover-joined to the rest of `fact_what_is_left`. The runs are
floats with a step control, they follow a chaotic orbit for a time of a few Lyapunov times only,
and 17 stops of the open ones are a guess that the body leaves.
