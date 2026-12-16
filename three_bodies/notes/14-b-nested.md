# 14. Leaf B for starts that are two nested Kepler ellipses

**The question.** Leaf B of [`the_end_state.totum.py`](../the_end_state.totum.py) is open for every start
without a symmetry. This note cuts it for one case, the one where hierarchy gives a small number:
a tight pair i, j, and a far body k going round the pair's middle, the two Kepler ellipses not
crossing. 65 of the 195 starts that are left are of this kind (`class nested` in
[`data/kam_for_the_195.csv`](../data/kam_for_the_195.csv), note 9). The program is
[`b_nested.totum.py`](../b_nested.totum.py), with [`b_nested.py`](../b_nested.py) for the numbers.

**Verdict.**

- **B is not closed here, and nothing below makes any start stay.** The hierarchy gives a small
  number, and with it a tree of leaves, of which the exact algebra is proved and the rest is
  measured, assumed, or open. The core that is left is B2 for ever: a bounded sum of the
  changes of the pair's energy over the trips (section 6).
- **The small number is exact and has a name.** With G = 1, `eps = (mk / Min) (r / R)^3`, the
  tidal term over the pair's own pull, and `eps <= (mk / Min) q^3` where q is the farthest reach of
  the pair over the nearest reach of the third. Over the 65 it runs from 4.3e-5 to 0.16
  (**proved**, with exact fractions, for t = 0).
- **A small number at the start does not decide the fate.** 20 of the 65 are settled (8 leave,
  12 hit), and two of them have `eps` below 0.01 (start 314, a hit, and start 35, which leaves).
  Whatever theorem is used, "small alpha at t = 0" cannot be all it needs.
- **The changes per trip do not shrink in the float runs.** They alternate in sign and keep their
  size, for 60 turns where that was followed. So the easy closure (B2b: a fixed shrinking factor)
  is **refuted**, as a guess, for those starts. What is left is a bounded sum, which is what a KAM
  torus or a normal form would give, and which needs the start on a torus.
- **No hypothesis of a hierarchical KAM theorem can be checked for any of the 65.** Fejoz 2002 and
  Zhao 2015 give no number for "small enough" (note 9). Niederman's explicit planetary number, 1e-13,
  is 8 orders below the smallest `eps`. Castan's 1e-85 is out of reach by far more.

Tags as in notes 7 to 9: **proved** (by a program here, up to what it says it rests on), **mine**
(my own step in words), **textbook**, **float** (a calculation in floats: a guess, no bound),
**assumed** (a theorem named, and its source; not read here if I say so).

## 1. The 65

`b_nested.totum.py` prints the table. In short, by `alpha` (the ratio of the sizes of the two
ellipses at t = 0, an upper bound):

| | count | of which open (not `leaves` or `hit` in `data/any_start_longer.csv`) |
| --- | --- | --- |
| nested | 65 | 45 |
| in a plane (3 free numbers) | 18 | 14 |
| alpha below 0.03 | 6 | 5 |
| alpha below 0.05 | 15 | 13 |
| alpha below 0.1 | 31 | 26 |
| `eps` below 0.001 | 6 | 6 |
| `eps` below 0.01 | 20 | 18 |

The most hierarchical: 1564 (alpha 0.0076, q 0.24, space), 71 (0.0077, 0.52, space), 979 (0.0101,
0.76, plane, a hit), 1101 (0.0142, q 0.15, plane), 1098 (0.023, q 0.16, plane). These are all of
very high eccentricity: e in 0.84 to 0.97, e out 0.73 to 0.97. The pair is a long thin ellipse, so
the pair's closest approach is small, which is a risk for B4. The masses are not planetary: mu is
at least 11/841 for the nested, and the far body can be heavier than the pair (1564: 1.50 times;
1098: 3.4 times).

## 2. The exact split, and the tidal term (B0, B1a, B1b)

For the pair (i, j) with relative place r and the far body's place R from the pair's middle,
n = mi mj / Min, Min = mi + mj, the two Kepler energies are E_in = n v^2 / 2 - mi mj / r and
E_out = N V^2 / 2 - mk Min / R. **Define** U = E - E_in - E_out. Then U is exactly
mk Min / R - mk mi / |rho_i| - mk mj / |rho_j|, with rho_i the place of i seen from k.
**Proved**: the program encloses E - E_in - E_out - U around 0 at t = 0 for each of the 65, with
outward-rounded bounds. This is only a check on the definition, and it is the way the formulas
were tested.

The Legendre series of the two terms of U about the pair's middle has no term with l = 1 (the
middle is the centre of mass), and for l = 2 it gives

    U_Q = -mk n (3 (r . R)^2 - r^2 R^2) / (2 R^5).

Its size is at most mk n r^2 / R^3, as |P2| <= 1 (**textbook**). With n Min = mi mj that is
at most eps times the pair's pull, which is B1a (`the_quadrupole_is_a_small_share_of_the_pairs_pull`).
From r <= a_in (1 + e_in) and R >= a_out (1 - e_out) follows r / R <= q, so
eps <= (mk / Min) q^3 (`one_over_the_far_body_is_at_most_q`).

The rest is bounded by a sum: with t = r / R times the share of the other body, the terms with
l >= 3 are at most t^3 + t^4 + ..., which is t^3 / (1 - t). The program proves the partial sums
stay below that for every number of terms, by `repeats` (`the_rest_of_the_series_is_bounded`),
and for each of the 65, at t = 0, that the interval of U - U_Q lies inside the tail's
(**proved**, exact). The bound is safe and not sharp: for start 35 the tail is 2.5e-4 and |U| is
1.1e-4.

**The refinement that matters for B.** What B needs is that the *far body* stays bound with room.
Its binding is |E_out|, and every energy that the pair gives up goes to it. So the number that
counts is `kappa = eps |E_in| / |E_out|`, the tide as a share of the far body's own binding. It
runs from 2.3e-3 (1126) to 6.7 (979). The settled starts are scattered in that order: 314, a hit,
has kappa 8.2e-3, and the starts that leave, 35 and 1206 and 1489 and others, are 0.03 to 0.8
(`smallness_at_the_start_does_not_separate_...`, **proved** for the table, not a theorem about
motion).

## 3. B3: the far body turns back, and the margin of leaf C

At a turn of the far body the pair that it left must keep E_in >= E + e. By the split,
E_in >= E + e if and only if E_out + U <= -e (**proved**, both ways:
`the_margin_is_the_outer_energy_less_the_tide`). So the margin is the room that the far body's
orbit has under 0, once the tide is counted, and if E_out <= -f and U <= f / 2 then e = f / 2
works (`an_outer_margin_gives_the_pair_a_margin`). At a turn R is at its largest, so U is small:
in the float runs |U| / |E_out| at turns is at most 5e-2, and mostly below 1e-2. That is why the
margin is exactly as hard as keeping E_out below 0, and no harder.

In the exact runs of `kam_map.py --follow`, for 376, 1098, and 1101 every block has E_in < 0,
E_out < 0, q < 1, and E_in is above E (so e > 0 for the whole stretch). That is a time and
nothing after it: **proved** for 23 turns of the outer ellipse for 376, 2 for 1098, and 1 for
1101 (the far body of the thin ones is slow: P_out / P_in is about alpha^(-3/2) = 590 for 1101).
`outer_turns_at_least` makes the count from the least |E_out| and pi < 22/7.

## 4. B1c and B1d: the change of E_in over a trip

dE_in/dt = -(dr/dt) . grad_r U exactly, and E_in + E_out + U is constant. The change over a trip
is the integral. A crude bound is the size of the force times the path: it grows with the number
of inner orbits in a trip, which is hundreds for the thin starts, so it is above 1 and says
nothing. A good bound has to use that the integral is nearly a total derivative (averaging) and
is then small, with a remainder that depends on how far from a resonance the periods are.
**I did not carry such a bound** (B1c is open). The averaged system is the business of
`three-body-j-secular`, which I did not duplicate.

**Float guess (B1d).** `b_nested.py --float` follows each start with Dormand-Prince (tolerance
1e-11, a guess) and writes the elements at each apocentre of the far body to
`data/b_nested_turns.csv`. The measured change per trip, |E_in(n+1) - E_in(n)| over |E_out(0)|,
median over the turns followed (a few of the starts with 20 or more turns):

| start | alpha | turns | median change | largest drift of E_out |
| --- | --- | --- | --- | --- |
| 726 (plane) | 0.025 | 10 | 9.8e-8 | 1.2e-6 |
| 1098 (plane) | 0.023 | 12 | 2.8e-6 | 6.8e-6 |
| 1101 (plane) | 0.014 | 6 | 5.4e-6 | 2.8e-7 |
| 1743 (plane) | 0.037 | 12 | 1.4e-4 | 3.1e-4 |
| 460 (space) | 0.226 | 30 | 2.0e-4 | 1.0e-3 |
| 262 (plane) | 0.336 | 60 | 6.3e-4 | 7.2e-3 |
| 292 (space) | 0.262 | 60 | 9.5e-3 | 6.0e-2 |
| 1206 (space) | 0.200 | 60 | 4.7e-2 | 3.5e-1 |
| 722 (space) | 0.327 | 28 | 6.0e-2 | 8.2e-1 |

The first four rows are from a second run, with 1500 s for each start (`--suffix _long`); the
far body of the thin starts takes 13 to 180 time units a trip, so the first run, at 150 s on a
loaded machine, had 0 to 7 turns for them. The largest e in seen is 0.85 to 0.98 in the seven rows I checked (726, 1098, 1101, 1743, 460, 262,
292): the pair makes close passes everywhere.

Three things follow, all guesses. First, **the change per trip falls steeply with alpha**, but
not only with alpha: 726 (alpha 0.025, a far body of mass 0.4% of the pair) moves E_in by 1e-7 of
|E_out| a trip, and 1098 (alpha 0.023, a far body 3.4 times the pair) by 3e-6. The scale is
`kappa` and the eccentricities together, not alpha. Second, the change per trip is not of the size of `eps` taken at
the apocentre: it is the kick at the pericentre of the far body, where r / R is largest, so
`eps_q`, which uses the nearest reach, is the right scale and not the apocentre ratio. Second,
the spread is wide: 1e-7 to 1e-1 of |E_out| for each trip. If that were 1e-7 for ever, with one sign (B2a), 726 would hold its margin for millions of
trips; one with 1e-1 leaves in tens. Third, the sign: in 726 every one of 9 changes is negative
and slowly changing (-1.3e-7, -1.4e-7, ..., -4e-9), in 1098 all 11 are positive and rise then fall.
That is a smooth function of a slowly turning angle (the pair's apsidal angle), summed over the
trips, and not a decay. Such a sum is bounded if the function has mean 0 and the angle turns by a
Diophantine amount, which is the same condition on one number as in note 9, part 3. In 1502 and
1743 the signs alternate trip by trip.

## 5. B2: summing the trips

B2a (**proved**): if each trip lifts E_out by at most c, then after n trips E_out <= E_out(0) + n c
(`repeats`, a counter and a sum). With E_out(0) <= -f, the margin f / 2 holds for f / (2 c)
trips. This is a time, the form that a Nekhoroshev estimate or an exact run gives. It cannot close
B, because it grows with n.

B2b (**proved**, as a hypothesis): if each change is at most rho times the last, 0 < rho < 1, then
the sum is at most c / (1 - rho) for every number of trips, and B closes with B5
(`if_the_changes_shrink_by_a_fixed_factor_the_margin_holds_for_ever`, by `repeats`).

B2c (**float**, refuted for the starts followed): the changes do not shrink geometrically. For each
start with 20 or more turns, the median of the last 10 changes is not below a quarter of the median of the
first 10, and the signs alternate (`measured_changes_do_not_shrink`). That is what a bounded
oscillation looks like, and not a decay. So B2b does not apply, and the sum must be bounded another
way.

B2d (**assumed**): a bounded sum of this kind is what an invariant torus gives, or a normal form
to high order, and the two differ in what they cost:

- *A torus.* For the planar case Fejoz 2002 gives Lagrangian 3-tori of positive measure for
  any masses in the lunar (hierarchical) region, and Zhao 2015 gives 4-tori of the reduced flow
  in space "for small enough alpha" (both as read in note 9, *in part*). The start would have
  to be **on** a torus, and for 3 or 4 free numbers that is an infinite list of conditions on one
  number that the start gives only as a limit (note 9, part 3). I know of no finite proof of it.
  **That has not changed by restricting to nested starts.**
- *A normal form (Nekhoroshev).* It gives that the actions move little for a time exponential in
  a power of 1 / eps (Nekhoroshev 1977, Niederman 1996 for planets with constants, note 9). The
  hypotheses are for planets (mass ratio 1e-13 in Niederman) and I know of no theorem with
  explicit constants for a hierarchical triple of comparable masses; I did not search beyond
  note 9. It is a time in any case, which is B2a again with a far larger n.

## 6. The statement that this case needs, and the smallness it asks

**Statement H (mine, in the form of the theorems of note 9).** There are eps* > 0 and tori such that, for a planar (or spatial) triple with
`eps <= eps*` and q < 1, the start is on a Lagrangian torus of the reduced flow, on which the
pair's energy E_in is a function of the frequencies, with `|E_in - E_in(0)| <= C eps |E_in(0)|` for
all t. Then B holds with J the torus, if C eps |E_in(0)| < the room f.

What is known of eps* is in the table above: no number for Fejoz and Zhao (read, note 9), and for
the planetary theorems a number only for masses of 1e-85 (Castan) or in the exponential-time form
1e-13 (Niederman). Against the 65 the smallest `eps_q` is 4.3e-5 (start 1641, in space) and the
smallest among the open starts in a plane is 8.8e-5 (726). So, for each of the 65, **the
hypothesis H is not violated by any number that is known, because none is known**. What can be
excluded is only "not nested now" (130 of the 195, note 9) and the 20 settled starts.

## 7. Which starts look best for a computer-assisted attack

Not a proof of anything: a ranking that uses what B would have to control. The open starts in a
plane, by kappa (section 2), from `b_nested.totum.py`:

| start | alpha | q | e in | e out | kappa | note |
| --- | --- | --- | --- | --- | --- | --- |
| 1772 | 0.063 | 0.34 | 0.56 | 0.71 | 6.7e-3 | waiting in the long runs |
| 1505 | 0.095 | 0.40 | 0.15 | 0.73 | 6.7e-3 | the least e in of the open planar ones |
| 726 | 0.025 | 0.29 | 0.98 | 0.83 | 9.3e-3 | e in near 1: a hit is near |
| 376 | 0.055 | 0.15 | 0.74 | 0.36 | 1.3e-2 | the least q, e out 0.36; 23 turns exact |
| 1098 | 0.023 | 0.16 | 0.84 | 0.73 | 1.4e-2 | |
| 1101 | 0.014 | 0.15 | 0.93 | 0.82 | 3.8e-2 | the least alpha in a plane |

The best are **376 and 1505**. 376 has the least q, the least e out of those, and it was followed
exactly for 23 turns of the far body; its float run has a median change of 5.9e-4 of |E_out| per
trip over 7 turns. 1505 is the only open planar start with a nearly round inner ellipse
(e in 0.15), so its pair does not come close and B4 is easy for a long time. The very hierarchical
ones, 1101, 1098, and 726, have e in near 0.9 to 1, so their pair makes close passes (B4c) and
their trip is hundreds of inner orbits long, which is slow and risky for an exact run. But 726,
1098, and 1101 also have by far the smallest change per trip (1e-7 to 5e-6 of |E_out|, section 4,
float), so a proof of a *time* (B2a, many trips) is cheapest in n for them and dearest per trip.
For 376 and 1505 it is within reach with the exact stepper as it is. A proof for
ever is not, by section 5.

## 8. The tree, and what it shares with the other cases

```text
B, two nested Kepler ellipses
|- B0  the split E = E_in + E_out + U                     P  (t = 0, all 65)
|- B1a eps <= (mk / Min) q^3                              P
|- B1b rest of the series <= t^3 / (1 - t)                P
|- B1c a bound on the change of E_in over a trip           O
|- B1d the change of E_in over a trip, measured            F
|- B2a each trip at most c gives f / (2 c) trips          P  (a time)
|- B2b the changes shrink by a factor: for ever           P  (hypothesis)
|- B2c they shrink                                        R  (floats, the starts followed)
|- B2d a bounded sum: a torus through the start, or a time  A  (torus: not decidable by a
|                                                              finite check, note 9)
|- B3a E_in >= E + e at a turn iff E_out + U <= -e        P
|- B4a the pair is nested and bound for the time followed P  (376, 1098, 1101)
|- B4b a pair of spin h has r >= h^2 / (2 Min)            P
|- B4c the inner spin stays away from 0 for ever          O  (secular: j-secular)
`- B5  closure by `repeats`                               P  (given B2b); needs B2d otherwise
```

**The core that remains** is B2d with B4c: a bounded sum of trip changes, and an inner
eccentricity that stays below 1, for ever.

**What is the same statement in the other cases**, for the lead to merge:

- B3a is "**one energy, of any pair**": at each turn the energy of the pair that the far body
  left is above E by one amount. It is the same claim, written as E_out + U <= -e. It is
  not special to this case.
- B2a is the finite-time form that every case has from an exact run (`settled_by`, note 9).
- B2d is the same obstruction in the **comparable** and **three alike** cases: bounded sum, or a
  torus through the start (3 or 4 free numbers: the **planar** and **space** cases differ only in
  that number).
- B4c, the pair's spin away from 0, is the **three spins** case for one pair: the claim that the
  pair's spin stays above a number (note 8) is B4b with the spin kept.
- The 18 planar nested starts (14 open) are also in the **planar** case, the same statements with
  3 free numbers.

**What this case adds.** The one small number, `eps <= (mk / Min) q^3`, and its refinement kappa,
which are not in the other cases; the exact tidal term with a tail; the finding that the per-trip
changes do not decay in floats; and the list of starts in section 7.

## 9. What this does not do

It does not prove that any start of the 65 stays, or leaves. The float runs are a guess: the
runs ended on the clock, not on a result, for most of the starts, and the loaded machine gave
few turns for the thin starts (see the runs in `data/b_nested_float.csv`). I did not read any
theorem beyond those of note 9. The Mardling and Aarseth stability criterion for hierarchical triples is
an empirical fit that I know only from memory; I did not use it. Secular quantities (the Kozai
constant, the quadrupole energy) are left to `three-body-j-secular`.
