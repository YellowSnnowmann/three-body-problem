# 13. A J that holds for N trips: what a box proves, how fast it is lost, and the gap to for ever

**The question.** Leaf B of [`the_end_state.totum.py`](../the_end_state.totum.py) asks for a set J of
states, with the start x0 in it, that the motion carries from turn to turn of the far body, for
ever. A J that is carried inside itself for only N trips is a finite, exact check. How far does it
go, and what would turn "N trips" into "for ever"? The program is
[`j_horizon.totum.py`](../j_horizon.totum.py), the runs are
[`j_horizon_map.py`](../j_horizon_map.py), and the tables are in [`data/j_horizon/`](../data/j_horizon).

**Verdict.**

- **Proved, for any box that `follow_box` gets through:** every state of the box has no two bodies
  within 1/1000 m, and all three distances stay between two exact numbers, for all t up to an exact
  time. That is STAY_N(x0, delta, S) below. Example: for every state within 2^-128 of the length of the
  run round start 1955, for 449.95 s (163 turns of the far body), the distances stay between
  0.05804 and 3.1458 m (`runs.csv`).
- **Not proved, and not near:** that any start stays for ever. A box of any width is lost in the end:
  the longest run here is 476 turns, and none reached the end of what the motion can do. What a
  box gives is a time, and a time that falls only with the logarithm of the box in the cases that
  are steady (below).
- **Proved, as a condition:** a box stays for ever if what each trip adds to its width shrinks by a
  share (`a_widening_that_shrinks_by_a_share_never_leaves_the_allowance`). A steady shear does not
  meet it, even on a torus where everything stays (`a_steady_shear_leaves_every_box`). So even a
  regular start needs a J that is not a ball: one with its long direction wrapped.
- **Measured:** 54 open starts could be followed for 20 turns or more. They gain between 0.03 and
  3.0 bits of error for each turn. **Four gain under 0.05, as much as the regular control of
  three planets does, and are the ones to chase: 1955, 1126, 1532, 1522.** Ten more are under
  0.17. Starts that provably leave gain 0.6 to 3.3, so the rate is a weak sign and not a test.

Tags as in notes 7 to 12: **proved** (by a program here, up to what it says it rests on), **mine**
(my own step, in words), **float** (a number made only to be written down), **measured**.

## 1. What is followed, and what is proved

`follow_box(rows, size, k)` follows every state with each of the two arrows of the start, and the
two velocities, within 2^-k of the length of the run, and of its length over its time. Its engine
is the ellipsoid of [`three_body_ellipsoid.totum.py`](../three_body_ellipsoid.totum.py) and the steps
of [`settled_by.totum.py`](../settled_by.totum.py). Both keep an ellipsoid round the error of the
true motion from the one they follow, and push it along by the linear part of the motion. They
began it at the rounding of the start, 2^-bits. Here it begins at the box. That is one line, `_widen`.

**The claim.** For `reason` of `horizon`, which means that the budget of steps was used up and that
nothing went wrong:

> STAY_N(x0, delta, S): from every state within delta of x0, for all t up to `time`, no two
> bodies come within `size`, and every distance is at most S = `most`.

`least` and `most` are exact fractions, kept over the whole of each step and not only at its ends.
`_one` bounds each arrow by the polynomial of the step, off by under 1/256 of its length, and
`longest` bounds the polynomial. `trips` is only a label: the number of times that the largest
distance of the run's own centre falls by a tenth from a peak.

**What is not shown by any second program.** The ellipsoid is argued in its own docstrings, and
`certificates.py` does not check it. The new line is tested, and not proved, by
`the_corners_of_the_box_stay_in_its_bounds`: 16 corners of a box are followed alone, each ends inside.

**What stops a box (`reason`).** `wide`: the error has grown to where an arrow could be off by
1/256 of its length. In the data that is a size near 2^-12 of the length of the run in the mass
norm. `horizon`: 8,000 steps were used. A `horizon` run is **not** lost: it could go on. `clock`: the
run was killed at 900 s with no row kept (18 of the 312, all at k = 128), and says nothing.

## 2. How far a box goes

312 runs: 3 controls and 101 starts (89 open from `any_start_longer.csv`, 12 that provably leave),
each at k = 32, 64, 128 (`runs.csv`).

| k | open starts: ended wide | reached 8,000 steps | median turns when wide | median seconds when wide |
| --- | --- | --- | --- | --- |
| 32 | 89 of 89 | 0 | 1 | 15.5 |
| 64 | 50 | 38 (1 killed) | 40 | 404 |
| 128 | 10 | 62 (17 killed) | 153 | 2,110 |

At k = 32 every start is lost within 28 turns. At k = 128 most reach the budget. For 64 starts that
were lost at both 32 and 64, **the median time grew 12 times** for 32 more bits. A steady
exponential, with a fixed rate in time, would give 2.6 (the box is lost near 2^-12, so 20 and 52
bits are used). So for the open starts the loss is not a steady exponential in time. Three controls
show the three shapes:

| control | k = 32 | k = 64 | k = 128 | shape |
| --- | --- | --- | --- | --- |
| the line that turns as one (Euler's shape, stays) | 6.1 s | 18.5 s | 43.9 s | exponential: time grows by 0.29 s a bit, a loss of 3.4 bits a second |
| a mirror with spin (stays, by symmetry) | 7.5 s | 18.2 s | 40.6 s | exponential, 4.3 bits a second |
| three planets round a heavy body | 68 s, 9 turns | 5,718 s, 797 turns | killed | a shear that grows slowly: 0.04 to 0.06 bits a turn |

**Two starts that stay are lost at once.** Euler's line stays for ever (the shape is steady, and
its leaf is closed in `the_end_state`), and a mirror with spin stays too. A box round either is lost
in 6 to 44 s, at every k. So **a fast loss does not say that a start leaves.** It says that a J
round the start cannot be a ball: J has to be thin in the stretched direction, as the symmetric
set is (a set of measure 0).

**Where the loss comes from.** The error is not pushed up smoothly. For start 376 at k = 50, one
close pass of the inner pair took the error from 2^-30 to 2^-20 in a single step (read from a run
in the scratch work, not kept in `data/`). Between two such passes the error grows slowly. That
agrees with the time growing faster than the bits. The rate per turn in section 4 is measured at
the turns of the far body, so it leaves out these jumps.

## 3. What is true of a J made this way

Let d_N be the half-width of the largest box round x0 that gets through N trips. (`mine`, short.)

1. **d_N does not rise with N,** as a longer time asks more.
2. **If d_N tends to d > 0, the box of half-width d stays for ever,** each state of it passes STAY_N
   for every N. That is leaf B for the box. No finite check sees a limit, so this is the open leaf
   again, said as a limit.
3. **If a state that leaves lies within e of x0, then d_N is at most e from the trip at which it
   leaves.** So for a start with leavers arbitrarily near it, d_N tends to 0, and no ball is a J.
   `who_leaves_nearby` found leavers at delta 1/1000 and under for the starts it could do. Not
   every start has leavers nearby, and nothing here says which.
4. **A box lasts a count that grows with the logarithm of its width, if each trip stretches it by
   L > 1** (`a_widening_by_a_share_each_trip_gives_a_box_a_last_trip`). Halving the box buys
   log_L(2) trips. This is the line and the mirror. The proof needs the stretching of the true
   motion. The follower gives only an upper bound on it.
5. **A shear gives a count that grows with the box itself,** and still ends
   (`a_steady_shear_leaves_every_box`: width w0 + s n). This is the planets. On a torus all of
   it stays, and the box is lost all the same, because its long side is longer than the torus. J has
   to wrap: a tube round a closed curve, or a slab of an action number, and not a ball.
6. **Liouville says that the widening cannot all shrink.** The image of a box has the same volume.
   If all four semi-axes were under w, the volume would be under w^4, so the longest axis of the
   image is never under the volume to the power 1/4. A share below 1 cannot hold in every
   direction, and what has to be summable is the widening along the stretched direction.
7. **The sufficient condition.** If each trip may widen the box by r times what the trip before could,
   with r < 1, and w0 + c0 / (1 - r) fits in the allowance, then the width fits at every trip
   (`a_widening_that_shrinks_by_a_share_never_leaves_the_allowance`, by induction over the trips,
   the second checker's `repeats` with `using`). This needs the bound `c_n <= r^n c0` for the trips
   that were not followed. That bound is what is open.

**What would turn N trips into for ever:** (a) a bound of the shrinking kind on every trip, for
the true motion and not the followed one; or (b) a closed condition `F(J) is inside J` on a set
of whole motions, which for a ball only holds when F(J) = J; or (c) a kept number, with J a slab
of it. Nothing here supplies one.

## 4. The sort: which starts look regular, which look unstable

For each start the longest box with at least 20 turns, the first three turns left out, and the
bits of error gained for each turn (`summary.csv`, `j_horizon_map.py --summary`). The labels are
**thresholds of mine** and set after seeing the planets control (0.05); nothing is proved with them.

| | open (89) | leave (12) | controls (3) |
| --- | --- | --- | --- |
| fewer than 20 turns in all three boxes (`short`) | 35 | 2 | 2 |
| `slow`: under 0.05 bits a turn | 4 | 0 | 0 |
| `steady`: 0.05 and over, and the second half gains under 1.5 times the first | 31 | 6 | 0 |
| `quickening`: the second half gains 1.5 times the first or more | 19 | 4 | 1 |
| bits a turn: median, lowest, highest | 0.49, 0.034, 3.0 | 1.65, 0.60, 3.3 | |

**Slow, to be chased first:** 1955 (0.034), 1126 (0.036), 1522 (0.040), 1532 (0.044). All are in 3
directions with E < 0 and no symmetry. 1955, 1126, and 1532 are `nested` in
[`kam_for_the_195.csv`](../data/kam_for_the_195.csv) (two Kepler ellipses, one inside the other),
with alpha at most 0.23, 0.37, and 0.28. 1522 is `split`, with the ellipses crossing, alpha 0.46.
Next, under 0.17: 262, 785, 460, 1320, 646, 292, 1680, 1991, 192, 837. Eight of those ten are
nested. **The low rates are mostly nested starts** (11 of the 14 under 0.17 are), which is what a
regular motion near two Kepler orbits would give. That is a reading, and not a test of KAM.

**Fast, for which no J of torus type is likely:** 61, 199, 280, 35, 1790 and others gaining 2 to 3.3
bits a turn. Of those, 35, 61, 199, and 280 are known to leave. 722, 317, 1557, 1769, and 1288, at 1.7
to 2.6, are open and look like them.

**Not enough to sort:** 35 open starts end in under 20 turns at all three widths (a close pair, or a
fast loss). Start 376, the best candidate of note 9, is one of them: 8,000 steps are only 4 turns of its
far body at k = 64 and 128, as its inner pair is close and takes most of the steps.

**What this does not say.** The rate of a leaver is not always high: 421, 403, and 318 leave and gain
0.6 to 0.7, as many open starts do. A low rate is also not a proof of anything: 8,000 steps of a
slow start are 160 to 220 turns, and the pass to the end of the motion has not been followed. The
ellipsoid itself adds a floor of 2^-14 of the size at each step (`_push`), which is 0.00009 bits a
step, and 0.004 bits a turn at 49 steps a turn. For the four slow starts that is 10 to 13% of what is
measured. So the rates are not Lyapunov exponents, and are given for comparing starts only.

## 5. What a J could now include

- **For the four slow starts:** a J that is a tube or a slab of an action number, since the loss
  looks like a shear and the starts look nested. A test: find a number in `what_could_be_kept`
  whose change over a turn shrinks as the error does. Kept numbers refuted there are refuted here too.
- **For the fast ones:** nothing of torus type. J would be thin in the stretched direction, as the
  known J of a symmetric start is, or bounded by a region that energy and spin do not give. Both
  are what `what_j_has_to_be` rules out for a set with an inside.
- **For any start:** a bound of kind 7 above, for the true motion. The followed motion gives each
  `c_n` for the trips that were followed. The data shows `c_n` neither shrinking by a share nor
  steady: it is lumpy, with jumps at close passes of one pair.

## 6. What was not done

- No run to the end of a slow box: the budget was 8,000 steps, and a longer one is a matter of hours.
- No check of the followed time against `who_leaves_nearby`: its neighbours are moved in each
  number of each body, and these boxes in the arrows of the run, so they are not the same sets.
- The 18 killed runs at k = 128 have no row, and the 35 short starts are unsorted.
- The ellipsoid and the new `_widen` are not checked by `certificates.py`.
