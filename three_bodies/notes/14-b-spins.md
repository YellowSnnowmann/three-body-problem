# 14. Leaf B for the starts of "three spins"

**The question.** `leaves_a_and_c` proved A and C for J3 ("three spins") and left B: the motion
must carry, from turn to turn of the far body beyond S1, the floor "the pair that the far body left
has s^2 W >= (1 + share) F", F = n (G m m')^2 / 2. Only the total spin is kept, not the spin of a
pair. 23 of the 195 starts are in this case: no pair is held by Hill's test, and each of the three
pairs has its spin over its bound now. This note cuts B for them into smaller claims, and says which
route to each is closed. Code: [`b_spins.totum.py`](../b_spins.totum.py) (the tree, as theorems) and
[`b_spins_map.py`](../b_spins_map.py) (exact numbers of the starts, and what the runs saw).

**Verdict.**

- **B is not closed, and no start is shown to stay.** It is cut to two open claims. The core is
  B2d: for the one far body beyond S1, the *signed* sum of the torques that it puts on the near pair,
  over all trips, never takes more than s_0 - s_floor from the pair's spin.
- **Proved here (P):** the torque of the third body on a pair (B1), the floor from the total spin and
  where it stops (B2a), no hit between the turns from the floor (B4), the closure by `repeats`
  (B5), and that a handover of the far body needs the size to fall to 20 rho0 (B3).
- **Run, with exact bounds (R):** for all 23 starts and all three pairs, the total spin promises a floor
  only up to R* <= 7.4, and B asks nothing below 16 rho0 >= 15.9. So the total spin alone is empty
  where B is asked (B2b).
- **A route that fails (N):** adding the worst-case torque of each trip cannot carry the floor for
  ever (B2c). It gives finitely many trips, and a start that stays has no end of trips.

Tags: **proved** (the prover, up to what the theorem names as given), **run** (exact fractions from
the stepper of `settled_by`), **float** (a guess), **mine** (my argument in words).

## 1. The 23 starts

All are drawn by `any_start_map.draw("litmas", n)`, G = 1, E < 0, with no symmetry. `v` is
s^2 / s*^2 - 1 of the pair without body k, at x0: above 0 for all three pairs (checked exactly by
`spin_holds`). 12 are open after the longest runs (`data/any_start_longer.csv`: late or waiting), 8
leave, 3 hit. Only 1505 is planar. "Nested" is the class of `kam_for_the_195.csv`: two Kepler
ellipses, one inside the other, now. `python b_spins_map.py` prints this table with the three spins
and bounds (v for k = 0, 1, 2), and R* of each pair.

```text
number fate    plane  nested     masses                    v0 / v1 / v2 (v for the pair without k)
   100 open    space  no         1/96, 1/48, 31/32          0.457 / 1.255 / 15956.6
   101 open    space  yes        4/105, 82/105, 19/105      0.920 / 63.40 / 0.138
   460 open    space  yes        3/673, 23/673, 647/673     0.392 / 1.023 / 37935.6
   646 open    space  yes        13/187, 173/187, 1/187     0.178 / 529.3 / 0.006
   663 open    space  no         43/44, 1/110, 3/220        6105.0 / 0.998 / 0.430
   837 open    space  no         880/883, 2/883, 1/883      31115.2 / 2.293 / 0.372
  1126 open    space  yes        1/354, 19/236, 11/12       0.103 / 5.639 / 428.2
  1306 open    space  no         1/428, 5/856, 849/856      0.224 / 1.027 / 24529.6
  1452 open    space  no         1/251, 9/502, 491/502      0.220 / 1.870 / 1959.2
  1492 open    space  no         268/271, 1/271, 2/271      3578.8 / 0.393 / 1.135
  1505 open    planar yes        1/107, 296/321, 22/321     0.337 / 49327.7 / 0.666
  1680 open    space  no         98/99, 2/297, 1/297        4502.3 / 0.026 / 0.887
   280 leaves  space  no         10/47, 14/47, 23/47        0.668 / 1.479 / 3.314
   599 leaves  space  no         3/776, 191/194, 9/776      0.128 / 9472.3 / 2.134
   963 leaves  space  yes        11/646, 7/323, 621/646     1.553 / 0.166 / 496.2
  1029 leaves  space  no         160/183, 4/61, 11/183      2.183 / 0.475 / 1.060
  1238 leaves  space  no         2/31, 1/31, 28/31          0.355 / 0.579 / 264.5
  1242 leaves  space  yes        53/57, 7/456, 25/456       617.3 / 0.445 / 0.412
  1252 leaves  space  yes        17/121, 91/121, 13/121     0.288 / 21.15 / 2.810
  1593 leaves  space  no         5/204, 49/51, 1/68         0.518 / 4670.2 / 0.145
   510 hit     space  yes        145/323, 111/323, 67/323   0.212 / 10.81 / 2.729
  1880 hit     space  no         2/9, 2/3, 1/9              0.004 / 15.78 / 1.662
  1893 hit     space  yes        44/117, 734/1287, 23/429   0.751 / 0.168 / 0.484
```

Ten of the 23 are nested now (101, 460, 646, 1126, 1505 open; 963, 1242, 1252 leave; 510 and 1893
hit). The other 13 are two Kepler ellipses that cross, or no split at all.

## 2. The tree

```text
B for J3: the floor v >= h of the pair that the far body left, at each turn beyond S1
|- B1  torque of the third on the pair, in one trip                         P
|  |- B1a   tide <= G m r (a + b) / (a^2 b^2) <= 2 G m r / D^3              P
|  `- B1b   a trip moves s by at most rate * time                           P
|- B2  the floor at turn n + 1, from turn n
|  |- B2a   by the total spin: s >= L - l, l^2 <= mu^2 G M R / 2            P
|  |- B2b   R* below 16 rho0 for all 23 starts and 3 pairs                  R
|  |- B2c   by the sum of worst cases: runs out after finitely many trips   P, N
|  `- B2d   by the signed sum of torques: never below s_0 - s_floor         O
|- B3  the far body changes between trips only when the size is <= 20 rho0  P
|  `- B3b   the floor of the new pair, which B1 does not bound              O
|- B4  no hit between turns, from the floor and the drift                   P
`- B5  closure by `repeats` over the trips, given the budget                P
```

**B1a, the tide (proved).** The far body k is at a and b from the two bodies of the pair, the pair is
c apart, and p is the product of the two vectors. The pair feels the *difference* of two pulls.
Its square over (G m_k)^2 is 1/a^4 + 1/b^4 - 2p / (a^3 b^3). With c^2 = a^2 + b^2 - 2p and the
triangle inequality (a - b)^2 <= c^2, the times a^4 b^4 is (a - b)^2 (a^2 + a b + b^2) + a b c^2, which
is at most c^2 (a + b)^2. So the tide is at most G m_k c (a + b) / (a^2 b^2), and at most 2 G m_k c / D^3
if a, b >= D. The map `what_could_be_kept_map` used the sum of the pulls, G m_k (1/a^2 + 1/b^2),
which is larger by about D / r. (The prover has this as one theorem with no Hessian and no
unit vectors in it.)

**B1b, the trip (proved).** The pair's spin turns by n r x f, so |s'| <= n r |f| <= 2 G m_k n r^2 / D^3,
and a bound on the slope bounds the change (`lasts`, the mean value theorem). For a trip it takes r
and D over the whole trip. A run knows them at the turns only (see section 4).

**B2a and B2b, the total spin.** The total spin L about the centre is the spin of the pair plus the
spin l of the far body about the pair's middle (Jacobi's split). So |s| >= L - l, with no motion between
the turns used. At a turn, R' is across R and its motion is T <= mu G M / (4 R)
(`a_far_body_has_little_motion_at_a_turn`, beyond S1), so l^2 = 2 mu R^2 T <= mu^2 G M R / 2. Then the pair
is over its bound if R <= R* = 2 (L - s*)^2 / (mu^2 G M). This is proved. The run (B2b) puts R* from
above with intervals: the largest is 7.37 (start 101, pair 0), the next 7.19 (1126). The least size at
which B asks anything is 16 rho0 (S1 = max(8 rho, 2C/K), rho = 2 rho0), and its least value over the 23
starts is 15.9 (1593). So **the conservation of L gives no floor at any turn that B asks about,
for any start of the case**: the whole content of B2 is in the motion between the turns.
Mine: R* is of the size at which a circular far orbit would hold all of L - s*, which is why it is
about the size of rho0 and not of S1.

**B2c, the sum of worst cases (proved, and a route that fails).** If every trip may take c > 0 from the
spin, the floor is kept for at most (s_0 - s_floor) / c trips (`repeats`). A start that stays has a pair
at least d wide at the turns (`a_pair_over_its_bound_keeps_this_far_apart`) and a far body within 2 S, so the
bound of B1b is at least 2 G m_k n d^2 tau / (2 S)^3 for each trip of length tau: positive, and
the trips never end. So the sum of the bounds grows as the motion goes on, and this route reaches a
finite horizon and not staying. In floats (`b_spins_map.py --guess`; a **guess**, as the trip's r
and D are taken from its two turns, and 26 trips, on 8 of the 23 starts, show a bound below the change that
was seen, so the guess is too narrow there) the bound carries the floor for 1 to 13 trips (86 and 113 for
1680 and 663, which have only 21 and 9 same-pair trips) and, over the 12 open starts, has a median
of 0.6 to 290 times the change that the run saw (about 4 to 130 on all but 663). The torque is large, and it
cancels, as it must if any start of the case stays.

**B2d, the core (open).** For the one far body k beyond S1 and every n, the sum over the first n trips of
the *signed* change of the pair's spin is at least -(s_0 - s_floor). Neither route above reaches it: absolute
values diverge (B2c), and L is empty (B2b). It needs the torque to change sign from trip to trip, which
is the averaging of the textbook secular theory (a far body on a ring does not turn a coplanar pair
on average at the lowest order). I did not find a statement of that theory with numbers for masses
as large as these (mu >= 3/880), so I do not claim it. In the plane (1505) the spin vector has one number,
so B2d is one real number per trip; in space it is the length of a vector, which is not a sum of signs.

**B3, the handover.** `far_body_cannot_change`: while the size is at least 20 rho0 the near pair is
the same, so the far body is. Beyond S1 it changes only on a trip that comes down to 20 rho0. The pair
that is then the near pair had its third body (one of the two near ones) at its own size during that
trip, so B1 does not bound its spin. **B3b (open)**: the floor of that pair at the next turn. In the
runs the handover is the rule on some starts and absent on others: 251 of 327 trips on 100, 149 of 192
on 837, 101 of 155 on 1492, 188 of 209 on 1680, and 0 on 101, 460, 646, 1126 and 1505 (theorem
`the_far_body_changes_often_where_the_three_are_close`).

**B4, no hit between the turns (proved).** C2 of `leaves_a_and_c` gives a distance at turns. Between the
turns, if E_pair <= 0 and the spin is at least s_n - delta > 0 (delta the drift so far, B1b), then at
every time r >= (s_n - delta)^2 / (2 n k), from `a_pair_with_spin_does_not_hit`. So B4 is B2 with
delta in place of 0, and holds at all times. E_pair <= 0 along the trip is `beyond_s1_the_pair_has_energy_below_0`
and needs the far body at D with W D > B all along: it fails on a trip that is a handover (B3b).

**B5, the closure (proved, as a form).** `repeats` carries "room >= 0" from trip to trip if each drop is
at most the room that is left. That is B2d said as a step. It shows that A, B2, and C join, and no more.

## 3. What the runs say of the floor (exact bounds, 3000 s of motion or 1500 s on the clock)

`what_could_be_kept_map.py` follows each start with the steps of `settled_by` and writes one row for each
turn of the far body that it can place: bounds on u, v, R, r. The 12 open starts (6 were run for note 8,
6 now; the 11 settled starts were run now too, on 2026-12-12 at a load of about 150). **No run has a turn with R
surely at least 16 rho0 on an open start** (the two settled starts 510 and 1880 have one each), so these
are turns inside S1, where B asks nothing. They say which floors fail where the three are close.

The pair that the far body left has v < 0 surely (spin below its bound, exact bounds) at a turn:

```text
start  trip  time (s)  pair  R     v (least, most)         turns  handovers
  100    38    287.7    12   3.55  -0.0673 .. -0.0497       328    251
  460    26    407.7    02   2.45  -0.0208 .. -0.0158       128      0
  646     7    125.6    12   2.88  -0.1602 .. -0.0107       178      0
  663    32    154.5    01   2.04  -0.0932 .. -0.0191       134    124
 1452    67   1035.8    12   4.01  -0.0037 .. -0.0002       163     93
 1492   105   2306.3    01   3.79  -0.2313 .. -0.1852       156    101
 1680     3     17.4    02   2.23  -0.0724 .. -0.0511       210    188
```

So **7 of the 12 open starts lose a spin floor, at the trip and value above**. The other 5 do not in
the turns that were placed: 101 (72 turns), 837 (193), 1126 (170), 1306 (78), 1505 (30). This does not
refute B for the 7: the loss is at R 2 to 4, inside S1. It does refute "the pair that the far body left
keeps v > 0 at every turn" as an invariant, and so J3 cannot be the floor "at every turn" and must say
"beyond S1". It does not show that the 5 keep it: 101, 1126 and 1505 are the starts where v stayed
above 0 at every turn (101: 0.24 to 1.13; 1126: -16.8 to 27.8 with wide bounds; 1505: 0.58 to 0.68), and none of them has a
turn beyond S1.

Of the 11 settled starts, 7 of the 8 that leave and the 3 that hit have such a turn (280 at trip 8, 599
at 293, 963 at 3, 1029 at 3, 1238 at 2, 1252 at 7, 1593 at 14; 510 at 1, 1880 at 3, 1893 at 10). 1242 was followed for
297 s only. **A start with A (three spins over their bounds at x0) can lose the floor and leave**: 8 of
the 23 do, which is the reason that B is not implied by A.

For each start the finite horizon, as followed: turns, handovers, widest R, and the first v < 0 are in
`python b_spins_map.py --turns`. The widest R of an open start is 13.1 (1452) in up to 3000 s, and 2.3 to 8.9 for the other
eleven, to be compared with 16 rho0 from 19.9 to 86.

## 4. What is the same as in other cases, and what is not

- **B5, B4 and the closure by `repeats`** are the same statement as in the other cases: the form of the
  carrying and the lemma r >= s^2 / (2 n k). They differ only in the quantity that is carried.
- **B1a and B1b** (the torque of the third on a pair) are the same for "one spin" (Hill holds a pair,
  one far body) and for the nested starts of any case: they say nothing of the case. A start in "one
  spin" has B2d with one pair and no handover.
- **B3, and B3b**, are the same as "any pair" (`one energy, of any pair`): the far body may change.
  The same handover claim is needed with u in place of v. `spin_to_spare_is_energy_to_spare` gives
  u >= d / (1 + d) from v >= d, so B2d for v is stronger than for u.
- **B2a, the total spin**: the same split of L holds for one energy, with the same R*, but the
  floor for u is the energy and not the spin, so R* would be made from E_pair; not done.
- **Planar** (1505): L is one number and the identity s = L - l is one equation of numbers with signs,
  so B2a is exact and the sign of s is kept. B2d is one real number per trip. For the other 22,
  the vector sum has to be followed.
- **Nested** (10 of 23): B1 is as sharp as it can be (a, b of the same size as R) and the secular
  averaging is the natural way to B2d. Not shown for any.
- **Comparable masses:** all 23 have mu >= 3/880, so no KAM number covers them (note 9).

## 5. What is left

One core claim for this case: **B2d**, the signed sum of the torques on the near pair over the trips
beyond S1, bounded below by -(s_0 - s_floor). With it and **B3b** (or the fact that the far body does not
change beyond S1, as on 101, 460, 646, 1126, 1505 in the runs), B for J3 is closed by B4 and B5. Nothing
here makes B2d easier than B was, and none of the 12 open starts has a turn beyond S1 in the runs, so
no exact check of B2d at B's own turns exists for any of them.
