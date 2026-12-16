# 14. Leaf B where Hill keeps one pair: one number at each turn

**The question.** Leaf B of [`the_end_state.totum.py`](../the_end_state.totum.py) asks for a set J
that the motion carries from turn to turn. For 7 of the 195 starts the sub-claim is *one energy*
(`data/what_staying_needs.csv`): Hill's test keeps one pair for ever, so only one body k can
leave, and it is the same body on every trip. Then B should be about one number. What is it, how
much of it can be proved, and how far do the real starts go?

**Verdict.**

- **The case is 7 starts, 1 settled and 6 open.** 314 *hit* (at 985 s, by `any_start`); 341, 376,
  1102, 1544 are *late* and 1947, 1987 are *waiting* in `data/any_start_longer.csv`. None has a
  symmetry. All 7 have nested Kepler ellipses now, 3 are planar (341, 376, 1987), masses are not
  planetary (the heaviest is 7/9, 43/54, 23/32, 43/69, ...). The rough test of Hill is not
  passed by any (K / (4 G^2 P^3 / M) is 0.34 to 0.42), so the sharp test keeps the pair.
- **B is one number: u = (E_pair - E) / W at each turn of k.** It is minus the energy of k about
  the pair, over W (B1a). STAY is the same as u >= e at every turn beyond S1, for one e > 0
  (`at_a_turn_the_pair_keeps_back`, not new).
- **What a trip can do to u is bounded, but not by enough.** The rate of the pair's energy is
  `n v . tide` (B2a, proved from the law of the library), and at most `n V G m_k (1/r_ik^2 +
  1/r_jk^2)` (B2b). Summed over the steps of the exact run, this bound is **1.3 to 2.4** between two
  turns, and u is **0.03 to 0.44**. So the bound does not carry even one trip on any start. The
  observed drops of u between turns are 0.0003 to 0.03, 40 to 4000 times smaller. The bound is
  crude: it takes the pull of k on each end at full strength and with no cancellation.
- **A sum that would be enough is stated and proved, and it is the open claim** (B2d, B2e). If the
  losses d_n of the trips add up to less than u_0 - e, then u_n >= e at every turn. That the
  losses add up is not shown, and nothing says they shrink: the worst observed drop in the
  second half of a run is about the same as in the first (314: 0.0030 and 0.0030; 341: 0.0285 and
  0.0275; 376: 0.0012 and 0.0011; 1947: 0.0005 and 0.0005), a little smaller on 1102 (0.0012 and
  0.0010) and 1987 (0.00036 and 0.00029). Runs of 2 to 50 turns show no decay, and cannot show one.
- **No followed turn is beyond S1.** R / rho0 reached 15.8 at most (1987), and S1 needs 16 rho0.
  So the runs say nothing yet about B as written. They say only that u was above 0.03 at every turn
  that was placed.
- **Nothing here says a start stays.** The one claim left is B2e. It is the same as STAY.

## The tree

Status: **proved** (by the prover, in [`b_oneenergy.totum.py`](../b_oneenergy.totum.py)), **assumed**
(textbook), **run** (exact bounds, no claim past the last turn), **open**.

```text
B   one energy: STAY and NOHIT for each of the 7 starts
|- B0  Hill keeps {i, j}; the far body k is the same on every trip                 proved, in words
|- B1  STAY <=> u_n >= e at each turn n beyond S1                                  proved elsewhere
|  |- B1a  u = - E_far / W                                                         proved
|  |- B1b  u >= e at ALL times of a trip keeps k within G m_k (m_i + m_j) / (e W)   proved
|  `- B1c  u >= e at turn n gives a next turn                                      open (part of B2e)
|- B2  u_n >= e for every n
|  |- B2a  E_pair' = n v . tide                                                    proved
|  |- B2b  |E_pair'| <= n V G m_k (1 / r_ik^2 + 1 / r_jk^2)                        proved
|  |- B2c  a trip of time t moves E_pair by at most L t                             proved
|  |- B2d  losses with a sum below u_0 - e give u_n >= e                            proved (`repeats`)
|  |- B2e  the losses of the trips have a sum below u_0                             OPEN: THE CORE
|  `- B2f  exact bounds on u at the turns a run reaches                             run
|- B3  NOHIT
|  |- B3a  a hit with k is a hit of all three, within 2 d                           proved
|  |- B3b  spin not 0 keeps a size, so no pair but Hill's comes within 1/2500 m     proved, in words
|  |- B3c  at a moment, E_pair <= 0 gives r >= s^2 / (2 n k)                        proved (`leaves_a_and_c`)
|  `- B3d  s and E_pair keep the pair apart at all times                            open
`- B4  B0 to B3 give STAY and NOHIT                                                 by reading
```

What the proofs rest on. B2a to B2c use the law of the library for gravity and Cauchy-Schwarz
(through Lagrange's identity); B2b is in three theorems that are joined by reading (the arrows a,
b of the third are the vectors from k to the two ends, and A, B are the inverse cubes of their
lengths). B2d assumes in its `each` line that the partial sums stay below D, which is B2e. B3a
is the triangle inequality with Hill's order of the distances.

## What the runs say

[`b_oneenergy_map.py`](../b_oneenergy_map.py) follows each start with the exact steps of `settled_by`
and writes, for each turn of k, bounds on u, v, R, r, and for the stretch since the turn before: the
sum of the B2b bound (as a share of W), the least R, and the least r (rigorous, at every step).
Rows are in `data/b_oneenergy/`. The runs had 1700 s of the clock on a loaded machine, so most
are shorter than the runs of note 8 (`data/what_could_be_kept/`: 341 had 30 turns to 1384 s, 1947
had 46 to 1722 s, 1544 had 16 to 2985 s). Their least u was 0.065 (341), 0.065 (376), 0.158 (1102), 0.058 (1544), 0.085 (1947), and 0.030
(1987). Only 341 is lower than here (0.065 against 0.072), at a later turn.

```text
start  answer   plane  turns  to (s)  R/rho0  least u  worst drop  B2b bound  least r
  314  hit      no        50     502    1.3    0.4422    0.0030      1.46      0.0051
  341  late     yes        6     285    7.1    0.0720    0.0285      2.43      0.1289
  376  late     yes       12      94    5.9    0.0647    0.0012      1.45      0.0177
 1102  late     no        18    1170    4.3    0.1575    0.0012      1.93      0.0525
 1544  late     no         2     288   10.6    0.0577    0.0003      1.26      0.0214
 1947  waiting  no         6     210    6.1    0.0854    0.0005      1.34      0.0338
 1987  waiting  yes        5     264   15.8    0.0302    0.0004      1.82      0.0123
```

**Reading it.**

1. *Far body.* On every row of every start the pair and the far body are the same (B0, B1 of
   note 8's table). The margin u stayed above 0.03 at every turn placed, so B2 has no witness
   against it on these turns.
2. *B2 by an increment bound fails at once.* Column "B2b bound" is the least over the stretches
   of what the trip's rate allows u to move. It is above u on all 7. A summable bound has to be
   about 50 to 4000 times better than this one.
3. *The drops do not shrink in these runs.* A drop is an upper bound (u_n most less u_{n+1} least).
   It is larger than the widest window of its start on 341, 1544, and 1987, so there the fall is
   real. On 314, 376, 1102, and 1947 it is of the size of the windows, so it may be noise of the
   bounds. A short run cannot tell a decay from none, and I claim neither.
4. *314 is the witness for B3d.* It has the largest u (0.44) of the 7 and still hits at 985 s. Its
   least r in the 502 s followed is 0.0051, a pair that comes within 1/200 of the unit. A margin
   in u says nothing about a hit (note: `leaf_c2_for_an_energy_margin`).
5. *Spin.* v < 0 (spin under the bound that holds the third by itself) at some turn on all 6, as
   in note 8. So reason 7 is not the way here.

## The core, and how it joins the other cases

**B2e:** for each of the 6 open starts, the sequence u_n of the return map P of the far body at its
turns has `inf u_n > 0`. A sufficient form is a summable bound of the one-trip fall. It needs a
better bound of the trip than B2b, using that the pull of k on the two ends nearly cancels (a
tide), so a bound that is of the order of the ratio r / R and not of 1. That is the average, and the
average is the part nobody has without a torus.

B3b was first written as "all three are never within a size that depends on c, G and the masses".
That was false ([`fact_sundman`](../fact_sundman.totum.py) has the counterexample). The floor on the
size depends on the start. It is worked out for each of the 6 open starts, and is enough for hits
within 1/2500 m, and not for every distance.

Same statement as in the general tree (so the lead can merge):

| Here | General tree |
| --- | --- |
| B1 (STAY <=> u_n >= e) | 5.1 of `negative_energy_tree`, `at_a_turn_the_pair_keeps_back` |
| B1c and B2e | B of `the_end_state`, J2 of `leaves_a_and_c` with a fixed far body |
| B2d | 5.6 of `negative_energy_tree`, a bounded number cannot fall by a fixed amount each trip |
| B3a, B3b | 3.1 of `negative_energy_tree`, Sundman; `fact_sundman` |
| B3d | `leaf_b2_no_hit_between_the_turns` of `leaves_a_and_c` |
| B2a to B2c | the rates in the docstring of `what_could_be_kept_map.py`, now proved |

For "one energy, of any pair" (165) B2e has the same form, with the far body changing between
trips: u_n is then the margin of whichever pair was left, and a jump of u across the change has to
be bounded as well. For "three spins" the number is the spin, with the same B2c as for u. The
planar and nested cases only ask for a better bound of the trip.

## What to check

That B2b's arrows are those of B2a (joined by reading), that the table is what the files in
`data/b_oneenergy/` hold (floats only print), and that the bounds of the runs are those of
`what_could_be_kept_map._rates` (the same function is called). Run:

```sh
uv run totum examples/three_bodies/b_oneenergy.totum.py     # about 5 minutes on a loaded machine
```
