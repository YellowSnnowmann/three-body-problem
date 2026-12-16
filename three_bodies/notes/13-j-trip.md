# 13. What one trip does to the pair's energy

**The question.** Leaf B in its plainest form says: what one trip of the far body adds to the
margin j = E_pair - E is at least 0, or at least -d(n) with the d(n) adding up to little. Can that
be shown from the size of the change across one trip, in the far field beyond S1? What would it
need?

**Verdict.**

- **A bound on each change cannot close B, and neither can a bound on the sum of their sizes.** In
  every far-field run that was followed (6 hierarchical triples, 22 to 600 turns each), the change of
  u from turn to turn is of the order of the tide and does not die away, while u itself stays in a
  band that does not widen. Their sizes add up to 26 to 2,300 times what they net (below). So the
  statement "the sum of |change| is at most e/2" is false for motions that do stay. What a proof
  needs is a bound on the **partial sums**, which is B again (`the_rises_add_up_to_the_change`).
- **What is exact is a decomposition.** E_pair, the energy E_far of the far body about the pair,
  and the tide Phi add up to E. At a turn the margin is the far body's binding energy less the
  tide (proved). The tide at a turn is at most G m3 mu r^2 / rho^3 (Taylor, with the first order
  cancelling; checked on every turn below). So in the far field E_pair(n) is the far body's own
  Kepler energy to within a bounded, explicit, *oscillating* term, and the open claim is about the
  far body's orbit: it must not leak.
- **Where the smallness would come from** is averaging, and it is not a bound on one trip. For a
  hierarchical pair the secular part of E_pair does not change at the order of the tide (recalled,
  not re-read: the double average of the quadrupole keeps the semi-major axis). What is left is
  small by a power of the ratio of the periods, or exponentially small for a circular pair
  (Heggie and Rasio 1996, recalled, not re-read). A proof of "this stays small for ever" is
  KAM-type or Nekhoroshev-type. The first is ruled out for the 195 by note 9, and the second holds
  only for an exponentially long time, not for ever.
- **No class of starts is closed.** `the_far_orbit_does_not_leak` stays a `sorry`. The plausible
  estimate, and its hypothesis, are under "What would close B".

Tags as in note 7: **proved** (by the program), **mine** (my own step in words), **recalled**
(standard, from memory, not re-read), **measured** (floats, a guess).

## What is proved (`j_trip.totum.py`)

1. **Energy is shared** (proved). E_pair(n+1) - E_pair(n) = -(E_far(n+1) - E_far(n)) -
   (Phi(n+1) - Phi(n)). With E_pair, E_far and Phi defined from the pair's X, the far body's Y
   (from the middle of the pair), and Phi := E - E_pair - E_far, the identity is one line. Its
   content is the exact form Phi = -G m3 [m1 / |Y + l2 X| + m2 / |Y - l1 X| - M / |Y|], with
   l1 = m1 / M and l2 = m2 / M, and the exact rate E_pair' = -(dPhi/dX) . X'.
2. **The margin is the far body's binding less the tide** (proved): E_pair - E = -E_far - Phi.
   And if -E_far >= e W + T and |Phi| <= T, then E_pair - E >= e W
   (`a_far_orbit_that_binds_enough_gives_the_margin`). That is leaf C in the far body's numbers.
   At a turn R' = 0, so -E_far is a function of R and of the far body's angular momentum.
3. **The tide has no first-order term** (proved): m1 l2 = m2 l1 and m1 l2^2 + m2 l1^2 = mu, so
   Phi = O(G m3 mu r^2 / rho^3). The bound |Phi| <= G m3 mu r^2 / rho^3, with rho the distance of
   the third from the segment between the pair, is Taylor's formula with |f''| <= 2 |X|^2 / rho^3
   (**mine**, in words). It was checked on every turn that was followed: the largest |Phi| over its
   bound is 0.85 to 0.95 on the triples (so the bound is nearly sharp when the third lines up).
4. **A rate bound, and what it costs** (**mine**): |E_pair'| <= 2 G m3 mu |X| |X'| / rho^3 at
   every moment. Integrated over a trip it gives a bound that is 190 to 12,000 times the change
   that is measured on the triples (`median wander / median |change|` in `data/j_trip/summary.csv`). The rate is
   not small; the integral cancels. A theorem has to use the cancellation.
5. **Induction** (proved, `repeats`). With a budget: if j0 - c0 >= e, c0 >= 0, and each trip
   adds at least minus `loss`, with `loss` in [0, c], then j - c >= e and c >= 0 at every turn
   (`a_trip_within_its_allowance_keeps_the_margin`). And j - (the sum of what the trips added) = j0
   at every turn (`the_rises_add_up_to_the_change`): so B is exactly "the partial sums stay above
   e - j0". **The increment bound that closes B** is therefore: *the sum over n >= 0 of the
   trips' losses is at most j0 - e*, where the loss of trip n is max(0, -(change)).

## What was measured

Floats, to guess (`j_trip_map.py`; tables in `data/j_trip/`). Nothing here is a bound.

**Exact bounds on the open starts** (`data/j_trip/open_starts.csv`, read from the tables of note 8).
For consecutive turns with the same pair, the change of u is surely positive, surely negative, or
not told. Of the 18 open starts that had turns, **16 had a trip that surely lowered u**, and 13
had a trip that surely raised it (the mirror, which stays, has both: 19 and 20). A start that
leaves has both too (1334, 1400). So "no trip lowers j" with j = u is refuted for these,
with a named trip, as note 8 had it, and now with the sign of each change. Starts 376 and 1947
have only changes that the bounds cannot sign (all within 1e-3).

**Far-field runs** (the integrator is the symplectic composition of Yoshida, order 8, step 1/128
of the pair's period; energy drift below 7e-11 of |E| on the triples):

```text
  run turns   Rmax   range u   rms du  sum|du|  net du
   h1   600   10.4  0.000894  0.000339    0.173  -0.000112
   h2   600   15.6   0.00027  8.84e-05   0.0464  -1.99e-05
   h3   600     26  5.95e-05  2.18e-06  0.00117   4.41e-05
   h4   600   15.6  0.000185  0.000108   0.0584  -0.000134
   h6   600   8.03   0.00141  0.000386    0.183   0.000215
   h8    60     12  0.000724  0.000331   0.0166  -7.58e-05
```

All six have u of 0.05 to 0.12, so a margin e of about half the least u is there, and the range of
u over 600 trips is 1.3% or less of u. The range over the first half is within 5% of the range over the
whole (h8 has 60 turns only), so u does not diffuse over this span. The changes are of the order of
the tide: rms of the change over the median |Phi| / W is 2.2, 1.9, 0.2, 1.9, 0.5. The lag-1
correlation of the changes is -0.43, -0.16, 0.98, -0.36, -0.33: negative for four, as for a number
that wobbles about a mean; h3 is smooth (u is a slow wave over the trips). The mean change over its
standard error is within 0.1 of 0 for five of six (0.82 on h3). **Summable? No: sum|du| is 26 to
2,300 times |net du|, and grows with the number of trips. Alternating or bounded: yes. Biased: not
in these.**

Real starts (`real_192`, `real_460`): floats on a fixed step drift where the pair is eccentric and
close, so only the turns before the exact tables contradict the float run are kept (22 and 27
turns of one pair). On those, the changes are of the order of 1e-3 and 1.7e-4, the net is 4e-4
and 2e-4. Too few turns to say more. `real_101` and `real_646` broke at once (energy drift
2.6e2 and 0.75) and are not used. Cases h5 and h7 (inner eccentricity 0.6 and 0.4, tilt 70 and
100 degrees) broke too, at 512 steps per period: they are Kozai-prone, and a fixed step is not
the tool for them. None of this is a result about those starts.

**Where a bias would break a J of this form.** The exact tables show it near the pair swaps,
not in the far field: 237 has a net fall of u of 0.135 over the 34 turns of its longest run, 101
falls 0.046 over its 72, and 1400 (which leaves) reaches u of 0.0031. These are not beyond S1, so they refute no J that is asked for only beyond S1. They say
that the changes are biased in the near field, and that a far-field estimate cannot be carried
to a start that is not yet far.

**Beyond S1 was not reached.** S1 is explicit and large (R >= 16 rho0, with rho0 about 3 to 6 on
these): the triples above have R/r from 8 to 26 and are not beyond S1, as no exact run of note 8
was. The far-field regime here is "R >= 8 r", where the tide bound holds well. A far-field
estimate that is proved beyond S1 is stronger than what was measured, and nothing here measures it.

## What would close B

The plausible statement, in words (**mine**, not shown): for a hierarchical start with a pair that
keeps its identity, the secular energy of the pair E_ad(n) := E_pair(n) + Phi_2(n) (the pair's
energy with its quadrupole tide put back) satisfies **E_ad(n) - E_ad(0) >= -(e W) / 2 for all n**.
With |Phi| <= T at every turn, that gives E_pair(n) - E >= j0 W - e W / 2 - 2 T. Its hypothesis is
not an inequality on one trip. It is one of these:

- *the start is on a KAM torus of the planetary or lunar problem* (recalled: Fejoz 2004, Chierchia
  and Pinzari 2011, for a positive-measure set in the hierarchical regime). Then E_ad is within the
  torus width for ever. Note 9 shows no start of the 195 is near one with any finite proof.
- *or a Nekhoroshev bound*, which gives the estimate for a time that is exponentially long in the
  period ratio, and not for ever.
- *or a proved kept number other than energy, momentum, and spin* on the far orbit (an adiabatic
  invariant of the secular system, with its error summable). None is known.

So the answer to "is there a plausible increment estimate that would close B for some class?" is:
**yes for hierarchical starts on a torus (the hypothesis is the torus), and no for any estimate
that bounds one trip at a time.** For the starts that are left it is neither known nor refuted.

## What a J could now include

- the far body's binding energy -E_far at the turn, a function of R and of its angular momentum
  about the pair, with the tide bound T = G m3 mu r^2 / rho^3 allowed for (C is closed from these);
- the margin as a budget of cumulative losses, not of sizes: the partial sums of the changes;
- E_ad, the pair's energy with the quadrupole tide put back, as the number that a kept quantity
  would be about. It is the smooth part of u: the oscillation of u about it is the tide.

and what a J should not include: "each change is small", "the changes are summable", or "each
trip adds at least 0". All three fail on a motion that stays, in the near field (the mirror) and
in the far field (the triples).

## Where each file is

- [`j_trip.totum.py`](../j_trip.totum.py): the identities, the inductions, the open claim, and the
  tables above. `uv run totum examples/three_bodies/j_trip.totum.py`, a few seconds. It ends in
  a `sorry`, as it should.
- [`j_trip_map.py`](../j_trip_map.py): the integrator and the three commands. The runs took 5 to 50
  minutes each on a loaded box, 600 trips each. [`test_j_trip_map.py`](../test_j_trip_map.py) checks its order.
- [`data/j_trip/`](../data/j_trip/): `hierarchical_*.csv` and `real_*.csv` (one row per turn),
  `summary.csv`, `open_starts.csv`.

## What a reader has to check

That the integrator's step is small enough: the order test, the energy drift, and the check that
|Phi| is below its bound on every turn are all there, and halving the step moved u by about 5e-9 on h1.
That the exact table's turns are what note 8 says they are. That the tide bound's Taylor step is
right (it is in words here). Floats guessed every number in the measured tables.
