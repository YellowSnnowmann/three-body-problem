# 13. Could an orbit-averaged quantity be the j of Leaf B?

**The question.** Leaf B of [`the_end_state.totum.py`](../the_end_state.totum.py) asks for a number
j (or a set J) that the motion carries from each turn of the far body to the next, with j >= e at
the first turn. In a hierarchical triple, an inner pair and a far body, the motion averaged over
both Kepler orbits keeps more than the full motion does: the Kepler actions, and at quadrupole
order the Kozai constant and an averaged energy. Could one of those be j? How far does the true
motion keep them? What would "kept up to an error" have to become for B?

**Verdict.**

- **Nothing here shows that any start stays.** B is as open as before.
- **The averaged numbers are kept well by the true motion on some starts, and badly on others,
  and the hierarchy of the start does not tell which.** Of the 89 open starts, 22 are nested,
  with at least 10 inner orbits per outer one and a small octupole parameter (tier 3 below). On
  those with 20 turns or more, the margin u of Leaf B stays within 10% of its size in 11 of 14,
  and on 376, 1320, 1502, 1641 it moves by under 1% over 40 to 200 turns. On 341 and 1557 it
  moves by over 50%, and on 707 by 29% (a float guess; for 341 exact bounds say the same,
  section 4).
- **Refuted, with named starts:** "u within a band of 10%" (341, 707, 1557, 89, 101, 1185, 1206,
  1505); "the Kozai constant K^2 within a band of 10%" (341, 1102, 1149, 1772, ...; also 1641,
  at eps 0.009); "the quadrupole energy Q within 10% of its largest size" on 17 of the 25
  starts of tier 2 or 3 with enough turns. **The Kozai constant and Q are worse than u itself**,
  also where the octupole parameter is tiny: they are kept by the *double averaged quadrupole*
  problem, and the true motion is not that problem on any start here.
- **What is not refuted:** u >= e (not a band, only a floor): on 24 of the 25 starts of tier 2 or
  3 with enough turns, u never fell under half its first value at a turn of the run (float
  guess; 1557 is the exception).
- **Proved (prover, in [`j_secular.totum.py`](../j_secular.totum.py)):** a drop of at most eps per
  trip keeps j >= e for N trips only if j0 >= e + N eps; a drop that sums to a finite amount
  keeps it for **every** trip; a constant drop, **taken as a bound**, cannot give "for ever", as
  the sequence j0 - n eps is allowed by it; and a kept average with a bounded wobble round the true
  j keeps j >= e. What none of these gives is the bound itself, and that is the open step.

Tags as in notes 7 to 12: **proved** (by a program here, up to what it says it rests on),
**mine** (my own step in words, checked by nobody else), **textbook**, **float** (a calculation in
floats, with no bound; a guess).

## 1. The quantities

G = 1. For the pairing (i, j | k): r and v are the place and velocity of j to i, R and V those of k
to the middle of the pair; Min = mi + mj, M = mi + mj + mk, n = mi mj / Min, N = mk Min / M.
`j_secular_map.py` writes each as bounds (exact fractions, with outward-rounded roots).

| Name | What it is |
| --- | --- |
| E_in, E_out | n v^2 / 2 - mi mj / r, and N V^2 / 2 - mk Min / R: the Kepler energies |
| a_in, a_out | mi mj / (2 abs(E_in)) and mk Min / (2 abs(E_out)): a Kepler action (Delaunay L) is kept when its a is |
| e_in, e_out | abs of (v x h) / Min - r / abs(r), with h = r x v; the same for the far body, with M and H = R x V |
| K^2 | (1 - e_in^2) cos^2 i = (h . H)^2 / (abs(H)^2 Min a_in): the Kozai constant, squared |
| Q | the double averaged quadrupole energy, written with K and e . H: see the docstring of `j_secular_map.py` |
| eps | (a_in / a_out) e_out / (1 - e_out^2) abs(mi - mj) / Min: the octupole parameter |
| (P_out / P_in)^2 | (a_out / a_in)^3 Min / M, from Kepler's third law |
| u | 1 + E_in / W, W = -E: the number of Leaf B, with E_in the energy of the pair that the far body left |

**Sources, and how each was read.** The formulas of K, Q, eps, and the statements of what is kept
are textbook, and **I did not read any paper in this session; I wrote them from what I know**:
Lidov, Planet. Space Sci. 9 (1962) 719 and Kozai, Astron. J. 67 (1962) 591 for the quadrupole
problem; Ford, Kozinsky, and Rasio, ApJ 535 (2000) 385, and Naoz's review (arXiv:1601.07175) for
the octupole term and eps. The rewriting of the quadrupole term by K and e . H / abs(H) is mine. It
was checked for a plane only, by `planar_quadrupole_bracket`. The numbers below are what check the
formulas against the true motion: on 376 (a plane, eps 0.008), K^2 = 1 - e_in^2 and Q are kept to
about 1% over 68 turns. That is a check that I got them right, and no proof.

## 2. How hierarchical the 195 are

From the table `data/j_secular/table.csv` (bounds at the start, best pairing as in note 9):

```text
tier 3: nested, (P_out / P_in)^2 >= 100 surely, eps <= 1/10 surely     26 of 195   22 of 89 open
tier 2: nested, (P_out / P_in)^2 >= 100 surely, eps larger             16 of 195   11 of 89
tier 1: nested, fewer than 10 inner orbits per outer one               23 of 195   12 of 89
tier 0: the two Kepler ellipses may cross, or no pairing is bound     130 of 195   44 of 89
```

So 42 of the 195 (33 of the 89 open) are hierarchical enough for the averaged problem to be
meaningful at all. For the others, no averaged model applies *at the start*. And a pairing that
splits at the start does not stay split: of the 195 float runs, 118 ended with "pair lost" (the
chosen pair or the far body no longer on bound Kepler orbits), 85 of them before 20 turns.

## 3. What the true motion does (float guess, 195 starts)

`j_secular_map.py --float-all` follows each start in floats (Dormand and Prince, the rule of
`who_leaves_nearby_map.py`) for 600 s on the clock, and writes the elements at each turn of the far
body, the step where R . V goes from above 0 to below 0. 91 starts had 20 turns or more, 58 had 80
or more. A float run leaves the true motion after some turns, so this is a guess about what the
true motion is like, and not about any one of its turns.

Held within a band of 10% of its own size (K^2 in units of 1; Q in units of its largest value):

```text
                  all 91      nested, open (30)   tier 3 (14)   tier 2 or 3 (25)
u                 31 of 91    20 of 30            11 of 14      16 of 25
E_in              43 of 91    24 of 30            14 of 14      20 of 25
a_out             30 of 91    20 of 30            11 of 14      16 of 25
K^2               31 of 91    12 of 30             8 of 14      12 of 25
Q                  8 of 91     6 of 30             6 of 14       8 of 25
```

**E_in is kept better than u, and that is not a gain.** u = 1 + E_in / W is an affine function of
E_in, and the energy that moves between the pair and the far body is the same in both. E_in is
large (about 1), the margin u is small (0.065 on 376), so the same absolute change is 1% of E_in
and a lot of u. B asks for a floor on u. A band measured against E_in says little about it.

**The wobble is bigger than the textbook size.** The band of E_in at the turns, over
(mk / Min)(a_in / a_out)^3 at the start, the size of the tidal wobble, is from 0.65 to 9e4 over the
40 nested starts, median 60. It is not near 1. Part of that is the factors that the scale leaves
out (eccentricity, the far body's distance at the turn), and part is that the start is not on the
averaged problem. I did not separate them, so I cannot say that the wobble has the size that the
averaging theory gives.

**Growth.** On 58 starts with 80 turns or more, the band over all turns is above twice that of the
first quarter in 30 for u. A random wobble has a band that grows with the number of turns, so that
count does not say "drift". On the nested open starts it is 9 of 17.

**The floor u >= e, not a band.** On the 25 starts of tier 2 or 3 with 20 turns or more, u falls
under half its first value in 1 (1557). So where the hierarchy is clean, a float run does not show
the margin going away in 20 to 385 turns.

## 4. Exact bounds, on a few starts

`j_secular_map.py --exact N` follows the start with the exact steps of `settled_by`
(`data/j_secular/exact_N.csv`). A row holds bounds on each element at the end of the first step
after a turn. It holds for the true motion at that time, within one step of the turn, and says
nothing of the next turn. 25 minutes on the clock gave few turns, as one outer orbit is thousands
of steps:

```text
start  fate     tier  turns   u band    E_in band   K^2 band   Q band
  376  late     3        6     0.1%       0.0%        0.3%      0.2%
 1098  late     3       10     0.0%       0.0%       12.1%      2.5%
 1101  late     3        2     0.0%       0.0%        0.0%      0.0%
 1987  waiting  3        2     1.0%       0.0%        0.1%      1.5%
  341  late     3       16    66.2%       8.3%       13.9%    113.7%
   89  late     2        6    29.5%       2.6%       18.8%     53.6%
  101  late     2       32    24.6%      20.0%       35.5%     99.3%
 1614  late     3        1   (the pair was lost at 481 s)
```

On 341, 89, and 101 the bounds **surely** show a change of the band's size: those are refutations
of "u within 10%" for those starts, with no float in them. 341 is in a plane, nested, with
eps <= 0.066 and (P_out / P_in)^2 >= 964, and K^2 = 1 - e_in^2 there moves by 14%, u by 66%
(from 0.112 at the first turn to 0.065 at the eighth). The exact run of 376 and the float run agree (u = 0.06540 at the
first turn, 0.06534 at the second).

**What each exact run proves about N.** From the bounds of the worst trip so far, a constant error
gives, by `a_drop_of_at_most_eps_per_trip_keeps_the_margin_for_n_trips`, u >= u0 / 2 for N trips: 519 on 376, 86,805 on
1098, 43,261 on 1101, 52 on 1987, 4 on 101, 2 on 89 and 341. This holds only if the worst trip
that was seen is the worst trip there will be. It is a count of what a bound would give, not a
bound.

## 5. What an averaged j would give, and what is missing

Write j_n for j at turn n and e for the margin. All four statements are theorems of
[`j_secular.totum.py`](../j_secular.totum.py), proved for every n by the prover.

1. **Constant error, finite time.** If each trip lowers j by at most eps, and j0 >= e + N eps,
   then j_n >= e + (N - n) eps for every n, so j_n >= e for n <= N.
2. **Summable error, for ever.** If tail_0 = j0 - e, tail_(n+1) = r tail_n with 0 < r < 1, and
   trip n lowers j by at most (1 - r) tail_n, then j_n >= e + tail_n >= e for every n. That is
   the geometric case of sum eps_n < j0 - e.
3. **A constant error is not for ever.** j0 - n eps < e for n = (j0 - e) / eps + 1, and j_n =
   j0 - n eps obeys the bound of 1. So a bound that does not shrink with n gives finite time and
   nothing else. Averaging, with one error per trip, is of this kind.
4. **An average with a wobble.** If j_bar >= e + delta and abs(j - j_bar) <= delta, then j >= e.
   With j_bar lowered by at most rho per trip, the same as 1 holds for j_bar, so j >= e for N
   trips, N = (j_bar0 - e - delta) / rho.

Besides these, `a_pericentre_from_the_kozai_constant` shows that if e_in^2 <= 1 - K^2 then
1 - e_in >= K^2 / 2: a kept K^2 and a kept a_in give a pericentre of at least a_in K^2 / 2 for the
osculating inner orbit. **That would feed leaf C** (no hit), if osculating were true. It is not:
the true distance differs from the osculating pericentre by a term of order alpha, with no
explicit constant here.

**What is missing, to turn "approximately kept" into "kept for ever with a checkable bound".**

- (a) An explicit bound delta on abs(j - j_bar), where j_bar is the averaged number that is
  kept, for the *whole* motion, not for an orbit-averaged model. This is a bound on a
  near-identity change of variables. The theorems exist in the literature (Neishtadt 1984,
  Nekhoroshev 1977; Arnold, Kozlov, and Neishtadt, ch. 5 and 6, **not read here**), with
  constants that nobody has computed for three bodies.
- (b) A bound rho_n on the drift of j_bar per trip, with a finite sum below j_bar0 - e - delta.
  The theorems give rho of order exp(-1 / eps) for a time of order exp(1 / eps): finitely many
  trips. Where a time is allowed, `settled_by` gives a bound by running. A proof for every trip
  needs more than averaging: it needs the KAM or the Nekhoroshev structure of note 9, or a
  structure that nobody has named.
- (c) That both bounds hold *from the start*: the start has to be in the region where the
  transformation exists, and no bound of the 195 is known to be.
- (d) The pair that is left has to be named at each turn. In 118 of 195 float runs the chosen
  pairing is lost, and the far body can change.

`the_averaged_motion_leaves_a_sum_that_may_not_be_finite` in the program is a `sorry` for (a) to (c).

## 6. What a J could now include

- **The floor u >= e as a set made of whole motions**, with the averaged constants as *coordinates*
  for J: a_in, a_out, and, where the eccentricities allow, K^2. A set J = {(a_in, a_out, K^2)
  within a box} is not a set of whole motions, and by Liouville cannot be J alone. But a box in
  these numbers *with a bound delta* could be one ingredient: the averaged numbers at the first
  turn name a region, and (a) to (b) would have to carry it from turn to turn.
- **Not** E_in, a_in, or K^2 alone, within a fixed band: 341, 89, 101 are exact witnesses for u
  and K^2; 707 and 1557 are float ones.
- **Where it would be cleanest to try:** the nested open starts whose float band stays under 1%:
  376, 1320, 1502, 1641 for u, and 376 and 1320 for K^2 and Q too. 376 is also the best start of
  note 9. There the next step is not another run but an exact bound on the near-identity change
  of variables: (a).

## 7. What this does not do

- The float runs are a guess. After 100 turns a float run is not the true motion. The runs say what
  motions of this kind do, not what the true motion of a start does.
- A turn is the step where R . V goes from above 0 to below 0, and the elements are those at the
  end of that step. The exact rows say the same within one step.
- The band of 10% is my choice. It is not tied to any theorem, and a different choice moves the
  counts. u >= u0 / 2 is not either.
- The tiers use the osculating numbers at the start, as note 9 does.
- Only the pairing that is best at the start is followed. When the far body changes, the run ends.
- The sources were not read in this session. Where this note says "textbook", it means from
  memory.

Files: [`j_secular_map.py`](../j_secular_map.py) (the numbers),
[`j_secular.totum.py`](../j_secular.totum.py) (the proofs and the judging),
`data/j_secular/` (`table.csv`, `float_summary.csv`, `float_N.csv`, `exact_N.csv`).
