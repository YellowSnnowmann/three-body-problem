# 13. Monotone, convex and virial-type functions: what they could give to J

**The question.** Leaf B (notes 8 and 12) wants a statement J on the state at each turn of the far
body, that the motion carries from turn to turn for ever, and that gives u >= e > 0. Note 8
refuted the simple candidates (u, v, R, linear mixes, bands). This note takes the classical
toolbox of three-body inequalities, and asks of each piece: is it a possible ingredient of J?

The program is [`j_monotone.totum.py`](../j_monotone.totum.py). Its numbers come from the rows of
`what_could_be_kept_map.py` (bounds on u, v, R, r at one true turn each), the masses and angular
momentum in `data/j_monotone/starts.csv` (written by `j_monotone_map.py`), and E from
`data/what_could_be_kept/starts.csv`. G = 1. Floats only print.

**Nothing here shows that any start stays.** It adds ingredients, one lemma that a J must
satisfy, and refutations.

Tags as before: **proved** (by the prover, up to named assumptions), **mine** (my step in words),
**textbook** (standard, not re-read here).

## Verdict

- **The classical convex functions bound the size from below.** Lagrange-Jacobi and Sundman say how
  small the three can get, and that a maximum of I is not small. Staying needs the opposite:
  an upper bound on the far body's reach. None of them gives one.
- **No function with a sign on its change can be J** (ingredient 8). A start that stays has its far
  body come back near where it was. A function that only rises then moves by at most the size of
  the return, so it is flat up to a wobble. A monotone function that is not flat is a Lyapunov
  function, and it proves leaving or hitting, never staying. What J needs is a quantity flat along
  the motion (a conserved quantity, a torus), up to a bounded wobble. That agrees with note 8's
  list: what survives is a wall made of whole motions.
- **u is the far body's reach** (ingredients 4 and 5). Where R >= 8 r, "u >= e at every turn" and
  "the far body's turns stay inside a fixed reach" are one statement, within a factor of 5. This
  is a clean way to say what J has to bound, and it removes R as a separate candidate: u and 1/R
  are the same number at far turns (301 rows, ratio 0.67 to 1.03).
- **Two sign candidates are refuted at far turns:** I'' of one sign (start 237), and a pair
  eccentricity that only rises or only falls (237 and 12 others).

## The ledger

| # | Ingredient | Claim | Status | Witness or reason |
| --- | --- | --- | --- | --- |
| 1 | Lagrange-Jacobi | I'' = 2 (T - W), I'' / 2 = U12 + Uint - 2 W | proved, given the virial of 1/r forces (textbook) | |
| 2 | Sundman | I I'' >= I'^2 / 4 + C^2 - 2 W I | proved (Lagrange's identity, Cauchy-Schwarz in four directions, `sundman_in_the_sum`) | |
| 3 | Size at a maximum | a maximum of I has I >= C^2 / (2 W) | proved | lower bound only |
| 4 | Outer binding | u W = Uint - Kout, exact at every moment | proved | |
| 5 | Far turn | kappa / (5 R) <= u W <= kappa / (R - r) at a maximum of R with R >= 8 r | proved, given the pull bounds named in the docstring; held on all 301 far rows | ratio u W R / kappa from 0.67 (376) to 1.03 (237, 1400) |
| 6 | I'' of one sign at far turns | refuted | refuted | 237: 14 turns surely above 0, 1 surely below; also 124, 192, 1400 |
| 7 | e_in of one direction | refuted | refuted | 237, and 101, 124, 192, 341, 460, 646, 1334, 1400, 1505, 1544, 1777, 1947 |
| 8 | Monotone and a return | F0 <= Fj <= Fk <= F0 + eta gives Fj - F0 <= eta | proved | 1505: u at turn 3 is within 0.002 of turn 1, after turn 2 was higher |
| 9 | Mardling-Aarseth line | stable if x / 2.8 >= [(1+q)(1+e)/sqrt(1-e)]^(2/5) | open: a fit, not a theorem | surely above only on 376 (22 of 22) and 1947 (9 of 46); not on 179 or 237 that ran 3000 s |
| 10 | Sum of tidal work over all trips is bounded | the missing step B | open (`sorry`) | known only by KAM and averaging, for starts on tori |

## What each ingredient adds to a J

**1 and 3, Lagrange-Jacobi and Sundman.** I'' = 2 (T - W) says I is convex exactly where the
kinetic energy T is above W = -E. Sundman says T >= ((I' / 2)^2 + C^2) / (2 I), so
I'' >= -2 W + C^2 / I + I'^2 / (4 I). **Mine:** at a maximum of I this gives I >= C^2 / (2 W).
It is a floor under the size. J asks for a ceiling on the far body's reach, so these never
contradict J and never help B. Integrating I'' over one trip gives
the sum over the trip of (T - W) equal to half the change of I', and at two turns of the far
body I' is only the pair's own d(n r^2)/dt. So over each trip the mean of T is W up to a
term of the size of the pair, not of the trip (**mine**, from 1, not run). That is a budget
that any J-motion obeys, and it is not a step from turn to turn.

**4 and 5, the far body's energy.** The kinetic energy splits into the pair's, about its own
centre, and the far body's, about the pair's centre (`the_kinetic_energy_splits`, proved). So
u W = Uint - Kout, where Uint is the far body's pull energy from the pair and Kout its motion.
At a maximum of R (R'' <= 0) with R >= 8 r, Kout <= R |F| / 2, with |F| the pull, and then
u W is between kappa / (5 R) and kappa / (R - r). The rows agree: u W R / kappa lies in
0.67 to 1.03, as 1/2 (1 + e_out) for the far orbit's eccentricity e_out. Consequences:

- Candidate 1 of note 8 (u >= h) and "R at the turns never above R_max" are one candidate.
- A J can be asked in the far body's own terms: the apocentres stay below R_max. The pair's
  energy is then Ep = E + u W, and the change of u from trip to trip is the change of -Ep / W,
  the tide's work on the pair. B is exactly a bound on the sum of that work, trip after trip
  (ingredient 10).
- It does not make B easier. It says that no extra information sits in u beyond R at far turns,
  so nothing in the pair (v, e_in) is needed to state J. It may be needed to keep J.

**8, monotone functions.** If F never falls from turn to turn and the far body returns near its
start at turn k, then F rose by at most the distance of return. By Liouville, almost every
motion in a region of finite volume returns (note 7). So on the starts that stay, a monotone F is
nearly flat. **Mine:** this does not forbid a J that is a level set of an F with a bounded
corrector, F = u + h(state) with h bounded and F nearly flat. That is what averaging and
normal forms build, and what KAM makes exact. What it does forbid is the hope of a free
inequality, a derivative with a sign and a proof by sign alone.

**6 and 7, the sign of I'' and the pair's eccentricity.** At far turns on 237, I'' / 2 is
surely above 0 at 14 of 21 turns and surely below 0 at one, so "I convex at far turns" and "I
concave at far turns" both fail. 1505 has it below 0 at 25 of 30 and never surely above, so it
would pass the second there; 192 (4 above, 41 below), 124 (1 and 8) and 1400 (2 and 1) refute it
too. The pair's e_in^2 = 1 - (1 - u)(1 + v) (for a Kepler
pair; in the rows it is never surely below 0 or above 1, over 1457 rows) rose and fell
surely between two far turns on 13 starts. On 89, 179, 1102, and 1987 it only rose at the turns
placed, on 100 and 376 it only fell: a run with few turns cannot say more.

**9, Mardling-Aarseth.** The line was fitted to many runs of hierarchical triples (Mardling and
Aarseth 2001) and is not a theorem. At far turns the program judges it with exact bounds, from
the far orbit that has energy -u W and apocentre R. It is surely above its mark on 376 and
1947 only, and surely not above on the other 16 judged, including 179 and 237 that ran
for 3000 s with nothing leaving. As a necessary condition for staying it has no support, and
as a sufficient one nothing here can test it. Not a J.

**Not tried.** Marchal and Saari (1975) and Pollard (1967) study the mean motion for E >= 0, and
Marchal-Bozis (1982) Hill stability from E C^2, which is already the "Hill holds a pair" class of
`data/what_staying_needs.csv`. Heggie's and Standish's classifications are for hyperbolic escape.
None were run here (**textbook**, not re-read). Functions of the three mutual distances at
non-turn times were not run: the rows have the turns only.

## What a J could now include

1. Its statement in the far body's terms: R at turns below R_max (ingredient 5), so that u >= e
   is the same, up to a factor of 5 that depends only on the far orbit's eccentricity.
2. A corrector: F = u + h with h bounded, not F alone (ingredient 8).
3. The floor I >= C^2 / (2 W) at maxima of I, as a check, not a bound (3).
4. A budget: the mean of T - W over a trip is small (1).
5. It cannot rest on the sign of I'', on a one-way pair eccentricity, or on the heuristic line (6, 7, 9).

## What was not done

- No new long run: all numbers are read from the rows that notes 8 and 12 used. The far turns are
  301 rows of 19 starts, from runs that stopped at the times of note 8. None is beyond S1.
- The pair's rotation sign is not in the rows, so L_out = C - s could not be used; the outer
  eccentricity comes from u and the pull at R only.
- A monotone function of (u, v, R) not tried: only I'', e_in, and the line were run.
- Ingredient 10 is open; this note does not narrow it.
