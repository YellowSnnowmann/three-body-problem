# 13. What a J must carry so that no two bodies ever hit

**The question.** `leaves_a_and_c.totum.py` closes A and C for each J, but its C speaks of the turns
of the far body. NOHIT is for all t, and a hit between two turns is excluded by nothing at the
turns (its claim B2, also C2 for J2). What would a J have to carry for NOHIT, and which of three
ingredients is the best part of one: a floor on each pair's spin, a floor on its distance, or a
bound e <= 1 - delta on its eccentricity? Program: `j_nohit.totum.py`. Runs: `j_nohit_map.py`.
Tables: `data/j_nohit/`, written by `j_nohit_table.py`.

**Verdict, short.**

- **The spin floor is the most promising ingredient.** It is the only one of the three that is an
  implication to NOHIT (`a_spin_floor_keeps_a_bound_pair_apart`, proved), it moves slowly (the
  tide gives an exact rate), and on the exact runs it fell to half of its start value on 2 of the
  28 undecided starts that were followed (350 and 1126), against 26 for the distance and 6 for
  1 - e (counts below).
- **The floor that NOHIT needs is tiny, and it is not the one of note 8.** A hit at d = 1/1000 m
  needs the pair's spin to go under s_hit = sqrt(2 n k d). The spin that note 8 calls v > 0 is
  s* = sqrt(n k^2 / (2 W)), far higher. Start 179 loses v > 0 (v = -0.0062: s is 0.997 s*) and its
  pair is 345 times over the hit floor in s^2 (certified over 1953 s of motion). So "the spin floor
  fails on 179" is true of s* and false of s_hit. s* keeps the margin. s_hit keeps the distance.
- **Nothing here proves a start to stay or not to hit for all t.** B, for the spin floor, is open
  and is now one claim (`b_must_add_the_spin_over_every_trip`, a `sorry`).

Tags as before: **proved** (by the program), **run** (exact bounds from the solver of
`settled_by`, only as far as the clock let it), **mine** (my own step in words), **textbook** (not
read here).

## 1. The spin under the tide, exactly

Pair (1, 2) of reduced mass n, with the third body at distances a, b from the two ends, size r,
and R the distance of the third body from the middle of the pair. The spin about the pair's own
centre is s = n |r x v|. Its rate is the torque of the difference of the two pulls on the ends:

    ds/dt = n G m3 r x (g(a-vector) - g(b-vector)),    g(x) = x / |x|^3.

**Mine, exact.** The vectors from the ends to the third body are R -+ r/2, so r x a = r x b = r x R,
and the size of the torque is

    tau = n G m3 |r x R| |1/a^3 - 1/b^3|.

**Proved, with exact checks.** From this and elementary steps (no calculus):

1. `the_difference_of_two_pulls_is_this_small` (Lemma T): |g(a) - g(b)| <= c (a + b) / (a^2 b^2),
   c = |a - b|. So |tau| <= n G m3 r^2 (a + b) / (a^2 b^2).
2. `the_spin_changes_by_the_tide`: with q = R^2 - r^2/4 above 0, tau * 2 R q^3 <= n G m3 R^2 r^2 * 3
   (R^2 + r^2/4). That is |tau| <= (3/2) n G m3 r^2 / R^3 * (1 + e/4) / (1 - e/4)^3, e = r^2 / R^2.
   The first factor is the textbook quadrupole torque, and it is reached at sin 2 theta = 1. The
   remainder factor is 1.016 at r = R / 8.

`main` checks the identity, Lemma T, and both bounds on 6006 pairs of integer vectors with whole
lengths (the sharp form on the 2832 that have r < 2R), with fractions. The bounds are squares of
rationals, as the lengths are whole. The tightest ratio of bound to torque, squared, was 1.226 for
Lemma T and 1.283 for the sharp form (so neither is sharp on those vectors: the extreme
needs sin 2 theta = 1 with r << R).

The rate that `what_could_be_kept_map.py` used for s^2, n r G m3 (1 / a^2 + 1 / b^2) for s, is
larger than this one by a factor of R / r. `j_nohit_map.py` uses the new one, and the old one stays
in its note.

**In one trip.** |Delta s| <= Theta * tau_max, with tau_max at the least R and greatest r of the trip
(`a_trip_that_leaves_room_keeps_the_pair_apart`: if s >= s_hit + Theta tau_max at the start of a trip
then s >= s_hit all along it). For scale, start 179, pair (0, 1) (n = 0.0110, third mass 0.0410,
size at most 1.26, third body about 30 or more away for most of the run): tau_max <= 4.0e-8, and
over 1950 s at most 7.7e-5, against s = 0.0092. **This is an illustration for the far part of the
run, not a theorem for it**: R >= 30 is not proved for the whole run, and the early part (R 2 to
10) moved s from 0.00918 to 0.00967.

**What B has to add.** The sum of the trip bounds does not converge for a far body that stays: the
trips repeat, each with a bound of the same size. So a floor for all t is not a consequence of any
bound on one trip. It needs the torque to cancel from trip to trip. **Textbook, not read here:** in
the planar problem the quadrupole term, averaged over both orbits, keeps the pair's spin, so the
change is of higher order (octupole, needs unequal masses). That is the sort of statement that B
would have to turn into a proof: it is about the whole motion, and a finite run cannot show it.

## 2. The implication

`the_pair_energy_has_a_ceiling`: if the third body is D or more from both, E_pair <= -W + B / D, so
E_pair < 0 if W D > B. `a_pair_has_a_least_size_from_its_spin`: s^2 <= 2 n k r + 2 n r^2 E_pair.
Then:

> **X implies NOHIT.** If at every time the pair has E_pair <= 0 and s^2 >= 2 n k d, then r >= d.
> (`a_spin_floor_keeps_a_bound_pair_apart`.)

For a pair with E_pair > 0 at a moment (a flyby, or the far pair), r >= s^2 / (2 n (k + r E_pair)).
That is the form `j_nohit_map.py` measures (column "spin forces r at least").

What a J has to carry for NOHIT: (i) for the pair that is near, E_pair <= 0 where its size is below
the size at which the third body is at least D away, and (ii) s >= s_hit all the time. (i) is a
statement about the far body; (ii) is the new part. The J3 of `leaves_a_and_c` carries a higher
floor, s^2 >= (1 + share) s*^2, and gets r >= (1 + share) k / (4 W) at every time that it holds.
Here the floor is far lower, and it is more likely to be kept, but it is also a claim about
every time.

**The three are one for a Kepler pair.** `the_three_floors_meet_in_p_over_1_plus_e`: with p =
s^2 / (n k), the nearest the pair comes in its own orbit is p / (1 + e), between p / 2 and p. So
at one moment the spin floor and a bound on e are the same claim to a factor 2, and what differs
is how the tide moves each. The distance itself is not an ingredient: r oscillates.

## 3. What the spins are at the start (all 195 starts)

`data/j_nohit/spins.csv`: for each start and pair, s0^2 exact, s_hit^2 = 2 n k d, their ratio.

- The spin alone excludes a hit at the start for every pair of 194 of the 195 starts. Under 1:
  1171 (0.59, it leaves). Least ratios: 98 (1.19), 1292 (1.36, leaves), 1101 (2.48), 422 (4.45).
  **So for 98, 1101, 422, the spin at the start has little room, and the spin floor cannot be
  plausible there without a further reason.** All other starts have at least 5 times the hit floor
  in s^2.
- This is the start only. It says nothing of later times.

## 4. The three ingredients on exact motions

37 starts followed (`data/j_nohit/runs/<start>.json`, `runs.csv`, `near.csv`, `ingredients.csv`):
20 undecided starts of note 8 (71, 89, 98, 100, 101, 124, 179, 192, 220, 237, 341, 376, 460, 646,
1102, 1126, 1505, 1544, 1947, 1987), 8 more undecided (262, 292, 300, 306, 317, 350, 379, 380),
the three that leave (1334, 1400, 1777), five that hit (314, 394, 489, 497, 510)
and the `mirror` control. Each ran for at most 720 s on the clock under a load of 300 on 95
cores, so how far it got in motion is in the table (from 7.5 s on 98 to 3000 s on 300 and 306;
most were between 100 and 2300 s). **Run** bounds: after each step, bounds on s, E, e^2 of each
pair that hold at every moment of the step, from the torque bound above. The least over the run is
then in [certified, reached]: certified is a lower bound that holds all along, and reached is a
value that the true motion has at the end of a step.

**The distance.** The least certified size of the near pair (`near.csv`): 98: 0.0012 (at 7.5 s of
motion; d = 0.001), 71: 0.0092, 1987: 0.0126, 376: 0.0177, 317: 0.0205, 1544: 0.0214, 89: 0.0252,
1126: 0.0371, 1947: 0.0375, 292: 0.0414, 646: 0.0415, and at least 0.06 on the rest of the undecided
starts. Of the hit starts the run saw 314 at 0.0075 and 497 at 0.0015 before the hit, and 510 at
0.0017. None of the undecided came within d. 98 is the closest of the undecided starts, and its run is
only 7.5 s long because its steps are tiny.

**The spin.** On the pairs that are surely bound at every step (52 on 35 starts), the least spin
over its value at the start (an upper bound on the true ratio) was between 0.6 and 1.0 on most, and under
a half on five starts: 350, pair (0, 2): 0.315; 1126, pair (0, 2): 0.413; and 489 (0.33) and 510
(0.119), which hit, and 1400 pair (0, 2) (0.027), which leaves. On the undecided ones the spin
stays above 7.6 times the hit floor (in s^2, certified; 1126 pair (0, 2) is the least), except 98
(0.80 at 7.5 s). So a halving of the spin is the mark of a hit or a leave in 3 of 5 cases, and it
is the least of the undecided in the other two: **350 and 1126 are the starts to watch.**

**The size.** The instantaneous size of a bound pair fell to half its start value on 33 of 35
starts, since the pair is on an ellipse. It is not a floor that anything carries.

**The eccentricity.** delta = 1 - e. The least over the run, for the pairs that are bound at every
step, lies between a certified lower and a reached upper bound. Reached values under 0.05:
71, pair (0, 1): in [0.0236, 0.0242]; 350 pair (0, 2): [0.0229, 0.0374]; 1126 pair (0, 2):
[0.0067, 0.0502]; and on the hit 510: [0, 0.0054]. delta fell to half on 11 starts, among the
undecided on 101, 179, 292, 350, 460, 1126. So **a bound e <= 1 - delta has to allow delta of
0.02 or less on 71 and 1126**, and 71 is not near a hit by that measure alone: r >= 0.0092.

**What the spin forced in the run.** For the near pair (the nearest at each step where the bounds
say which), the size that the spin alone forces, certified, was above 0 on 21 of 37 starts, for
example 179: 0.345 against a size of at least 0.507; 341: 0.088 against 0.119. It was 0 where the
bounds were too wide to certify a spin (a pair that is not surely bound at some step, or the three
close together): 16 starts, among them 89, 100, 101, 124, 220, 237, 300, 306, 350, 379, 1126. **That
is a limit of the bounds, not a fail of the spin.** The forced size is never above the true size,
which agrees (a check that `main` runs on every row where the pair is bound).

**Controls.** The four hits: for 510 the spin falls to under 0.12 of its start and the size to 0.0017
(by 162 s), as a hit needs. For 489 the spin falls to 0.33. On 314 and 394 the runs were too short
to reach the hit (the size fell to 0.0075 and 0.10). The `mirror`, which stays and never hits (spin
exactly kept by symmetry, note 8), has bounds too wide to show it: its pair (0, 1) is surely bound
at only part of the steps, the certified spin is 2.06 times the hit floor, and 1 - e is certified
only to 0.0001. That is the width of the bounds, and says nothing against the mirror.

## 5. What a J could now include

1. **The spin of the near pair, over s_hit, as a member of J.** It is a claim about every time,
   with an exact rate (section 1) and a proved implication to NOHIT (section 2). Candidates for
   which it is plausible: all undecided starts followed except 98 (spin room 0.80), with 350 and
   1126 the ones where the spin was seen to fall to a half. Not plausible without more: 98, 1101,
   422 (start spin under 5 times the hit floor).
2. **E_pair <= 0 for the near pair** wherever the far body is D away with W D > B.
3. Neither the distance nor e <= 1 - delta adds anything: the first oscillates, the second is the
   spin floor at fixed energy to a factor 2, and has to allow delta of 0.02.
4. **Open, and B's part:** that s >= s_hit survives every trip. The tide gives a bound per trip and
   no sum. A proof needs the cancellation between trips, a statement about the whole motion.

## What was not done

- Runs are short. The longest is 3000 s of motion, and most under 1500. No run reached a turn
  beyond S1, as in note 8. So no ingredient was tested on J's own turns.
- Starts 98, 100, 237 and 1334 had few steps (7.5 s to 237 s of motion). Their rows say little.
- The floors in "fell to half" are a way to compare the three, chosen by me, and nothing else.
- No run is a proof of anything for all time. The tables give bounds, and a "never" is only "not
  within the run".
