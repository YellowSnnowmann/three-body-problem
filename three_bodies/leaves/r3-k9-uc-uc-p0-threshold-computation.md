# r3-k9-uc-uc-p0-threshold-computation: the threshold P0 between U_c-near and U_c-mid

Leaf `r3-k9-uc-uc-p0-threshold-computation` (serves k9-uc, kind computation).
Program: [r3-k9-uc-uc-p0-threshold-computation.chem.py](r3-k9-uc-uc-p0-threshold-computation.chem.py)
(6 theorems, 3 `sorry`).

**Status: reduced.** No certified (interval or Taylor-model) integration was done. Every
number for P0 below is a **float** number (scipy DOP853), evidence and not proof. What
the leaf does show: (1) the task as worded is ill-posed in two places, (2) P0 is not a
universal constant but a function of the floor margin of the inner orbit, and the sup over
orbits satisfying the floor is probably infinite, (3) for the leaf's witness the float
value is P0 about 12.4 for prograde launch, about 5 for retrograde, and it drifts up
slowly with S. The earlier guess "7 < P0 < 9" is too low for this witness.

## Joins made by reading (no program checks them)

1. Units and symbols of note 95 sec 1 (G(m1+m2) = 1, hit size one, K = 1+gamma), and the
   Kepler facts t1 = pi K S^(3/2)/(2K-T)^(3/2), r_p = S T/(2K-T), P = S T/K, as in
   r2-g6b-low-spin-plunge-Uc sec 1 (shown there in the Kepler model, read here).
2. The equations of motion I integrate are plain Newton with G = 1 and masses
   (3/4, 1/4, 1) in Jacobi coordinates (inner relative q, outer Y from the pair centre).
   That this is the model of note 95 is by reading, not checked.
3. "NOHIT" is read as: no pair distance reaches 1 on [0, t1 + inner period]. The
   original leaf has the same reading (join 3 there).
4. The slow-flyby theory (power-law secular tide, exponentially small energy exchange)
   is textbook (Heggie 1975, Roy and Haddow 2003). **Not read; nothing rests on it.**

**Sources and read status.** Read in full: r2-g6b-low-spin-plunge-Uc.md (sec 1 to 9) and
its .chem.py parts 1, 3, 4, 5. Quoted only: ROUND2.md line on U_c. Not read: notes 95,
183 to 187 directly. Interval or Taylor-model ODE methods: textbook, not read, and not used.

## 1. What was asked, and two problems with the wording

Define, for masses (m1, m2, m3) with K = 2, inner orbit with e = 5/32 and eccentric anomaly
phi, launch at apocentre S with Y.V = 0, P = S T/K. Pmin(S, phi) = least P for which the
first plunge (time t1) and one more inner period give min pair distance > 1 and
eps > -1/4 - slack. P0 = sup of Pmin over S >= S_*, phi, and a bounded set of inner orbits.

**Problem A: the energy test is wrong as written.** The witness has eps = -37/96 at launch
and -37/96 = -1/4 - 13/96 (`launch_energy_violates_the_stated_criterion`). So
"eps > -1/4 - slack" fails at launch for every slack < 13/96, and it cannot be a test that
the pass left the binary alone. The tests I used instead:

* (H) hit-free: no pair distance reaches 1 on [0, t1 + 2 pi a_in^(3/2)]. This is the floor.
* (E) the inner osculating energy at the end differs from eps_launch by less than 0.05
  (reported, never the binding one for P >= 12).

**Problem B: Pmin is not monotone in P.** The pass set in P is not an interval. In the
prograde scan the number of passing phases goes 0 1 0 0 1 3 2 3 4 8 (S = 200, P = 3 to 12):
it goes down at P = 5, 9 and 10. So "least P with a pass" is not the right object (it
would give a P near 4 for S = 200). I use P_fail(S, phi) = the **largest scanned P that
fails**, and read P0 as P_fail maximised over phi. Above it every scanned P passes.

## 2. Method (float, not certified)

Script not kept (scratch only; the method is exact enough to redo).

* State (q, qdot, Y, Ydot), G = 1, r1 = -m2 q/m12, r2 = m1 q/m12, r3 = Y,
  masses m1 = 3/4, m2 = 1/4, m3 = 1, K = 2.
* Inner: a = 48/37, e = 5/32 (the witness of the parent leaf, periapsis 81/74), eccentric
  anomaly phi at launch, apsidal angle omega rotating the ellipse. Launch Y = (S, 0),
  Ydot = (0, +-v), v^2 = T/S, T = K P/S. Sign + is **prograde** (same sense as the inner orbit).
* Integrate to t1 + inner period with DOP853, rtol 1e-11 (atol 1e-14), terminal events at
  each pair distance = 1. Minimum pair distance over the last 250 time units sampled from the
  dense output, 6000 points.
* Check: rtol 1e-12 on the grid 4 values of S times 13 values of P times 8 phases times
  2 signs (832 runs) gives the same hit/no-hit answer in all 832 runs.
* Cross-check with the point mass: at S = 100, P = 8 the closest approach is 4.17 against
  r_p = 4.167, and the hit time is within 1 percent of t1 (parent leaf had 0.01 percent at S = 300).

None of this is an enclosure. A hit at distance 1.000 or a pass at 1.002 can flip under
a rigorous bound. The run that decides a cell would need a validated integration over
time about S^(3/2) (a few times 10^4 at S = 800, with an inner period near 9), which
is where the wrapping effect makes naive interval arithmetic useless. I did not
attempt it. That is the sorry `float_scan_is_a_certified_enclosure`.

## 3. Results

**Retrograde (Ydot sign minus), S = 100, 200, 400, 800, P = 3 to 16, 8 phases, omega = 0.**
Largest failing P over phases: 5 at every S. All passes above P = 5 (8 of 8 at P >= 6).

**Prograde (sign plus), same grid.** Passes out of 8 (P = 3, 4, ... 16):

| S | passes at P = 3..16 |
|---|---|
| 100 | 0 0 1 1 2 2 2 3 5 8 8 8 8 (P=3..14,16) |
| 200 | 0 1 0 0 1 3 2 3 4 8 8 8 8 |
| 400 | 0 0 0 0 1 3 3 2 4 7 8 8 8 |
| 800 | 0 0 1 0 1 4 2 3 4 5 8 8 8 |

(Column order: P = 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16.)
Largest failing P over phases: 11 (S=100), 11 (200), 12 (400), 12 (800).

**Refined, prograde, P = 9 to 32, S = 100 to 1600, 8 phases, hits out of 8:**

| P | S=100 | 200 | 400 | 800 | 1600 |
|---|---|---|---|---|---|
| 9 | 6 | 6 | 5 | 6 | 6 |
| 10 | 5 | 5 | 6 | 5 | 5 |
| 11 | 3 | 4 | 4 | 4 | 4 |
| 12 | 0 | 0 | 1 | 3 | 2 |
| 13 and up | 0 | 0 | 0 | 0 | 0 |

**Fine scan near the edge, 36 inner states (6 phases times 6 omegas), P = 12 to 13.5:**

* S = 200: no hit for P >= 12; least distance 1.0026 at P = 12 (phi 2.09, omega 0).
* S = 800: hits at P = 12.0 (2 of 36) and 12.2 (1 of 36); none from 12.4. Least distance
  1.0046 at P = 12.4. In both, the worst state has omega = 0.

So for the witness, **prograde, P0(S) about 11.9 at S = 200, about 12.1 at S = 400, about
12.3 at S = 800**, and between 12 and 13 at S = 1600 (hits at P = 12, none at 13; the fine scan was not run at
S = 1600). The increments shrink
with each doubling of S. A limit as S grows is plausible and I would guess 12.4 to 12.8.
Grid in omega is coarse (60 degrees), so these are lower estimates of the sup.

## 4. Is P0 independent of S?

Not at S <= 1600: the fail edge moves from about 11 to about 12.4 between S = 100 and
S = 800, and the least pass distance at P = 16 moves 1.067, 1.063, 1.061, 1.059, 1.059
(S = 100 to 1600). It is slowly convergent, not constant. I cannot say how fast. The
difference is the first-fall error in the Kepler picture, of order 1/S in position
(`fall_tracks_kepler_to_first_pericentre` in the parent), and could be as slow as S^(-1/2)
in the data. A proof of the limit is the sorry `pmin_converges_as_S_grows`.

## 5. P0 is not a constant: it depends on the floor margin

Look at what stops the pass. Over P = 12 to 32 the energy change is tiny (max |deps| 0.004
at P = 12, 0.0005 at P = 32; the energy exchange is exponentially small as the parent
leaf says). Yet hits happen. They come from the **inner periapsis moving**:
the unperturbed periapsis is 81/74 = 1.0946 and the least distance during the pass is
lower by a deficit delta(P):

| P | 14 | 16 | 20 | 24 | 28 | 32 |
|---|---|---|---|---|---|---|
| delta, S=1600 | 0.056 | 0.036 | 0.020 | 0.013 | 0.0095 | 0.0073 |

The fit gives delta ~ P^(-2.4) from P = 14 to 32 at S = 1600 and ~P^(-2.6) at S = 100. Local
slopes range from -3.6 to -1.9, so it is not a clean power law. A power or a slow
exponential cannot be told apart on this range. What is clear is that it does not drop
like exp(-c P^(3/2)) (that would be a factor 10^3 between P = 14 and 32).

A pass needs delta(P) < mu, the floor margin mu = periapsis - 1 = 7/74 = 0.0946
(`witness_margin_over_the_floor`). Hence **P0 = P0(mu)**, solving delta(P0) = mu. For this
orbit it gives P0 about 12.4. For a different inner orbit that still satisfies the floor
(periapsis >= 1), mu is different. If delta(P) decays only like a power (as the floats
suggest, and as secular quadrupole theory predicts; textbook, not read), then
P0(mu) -> infinity as mu -> 0, and **the sup in the task over a bounded set of inner orbits
satisfying the floor is +infinity**. This is the sorry
`pmin_threshold_is_unbounded_over_inner_orbits_with_floor`. It is not shown. It conflicts
with the picture in the parent leaf (sec 3) that the near regime ends at a fixed P0 and the
mid regime is controlled by exp(-c P^(3/2)): in the mid regime the hit/no-hit
dividing line is set by a **power-law tidal change of e**, not by the exponential energy kick.
The exponential matters for the outer binding B, the power law for the floor.

**Corrected statement.** For each inner orbit with floor margin mu > 0, define
P0(mu, S) as the largest P at which some inner phase hits on the first plunge.
The claim that is supported (float, one orbit, S up to 1600):
P0(7/74, S) is between 11.9 and 12.8 for prograde launch, and at most 5 for retrograde.
No uniform constant over all admissible inner orbits exists unless the floor is
strengthened to a margin mu >= mu_* > 0, and then P0 <= P0(mu_*).

## 6. What this does for the split of U_c and for D

* The split near / mid must carry the margin mu and the sense (prograde, retrograde) of
  the launch. A sense-blind P0 is the prograde one, which is the larger.
* Near (P <= P0): the exact finite test, hit or no hit by integration to t1 + O(1), is
  decided case by case: for the witness at S <= 1600 every prograde P <= 5 has no passing
  phase at S = 100, 400, 800 (one at P = 5 for S = 100 and 800), while P from 6 to 11 has
  some passing phases and some hitting ones (at P = 8 and S = 100, 6 of 8 hit and 2 pass). So "near" contains passing launches. They are not removed by NOHIT.
* Mid (P > P0(mu)): the first pass has no hit for the witness (float). That does not settle
  the later fate. The parent's U1 remains open.

## 7. Named sorries (3, listed by `uv run chemlean --sorries`)

1. `float_scan_is_a_certified_enclosure`: validated integration per cell.
2. `pmin_threshold_is_unbounded_over_inner_orbits_with_floor`: power-law tail of the
   periapsis change, lower bound.
3. `pmin_converges_as_S_grows`: the limit in S.

## 8. Reproduce

Float script, about 40 lines (scipy DOP853, Jacobi coordinates as in sec 2), not committed.
The scan takes about 8 minutes on a 90-core box for the 1600 column, a few minutes without it.
All pass/fail counts above come from three scans: grid1 (S 100 to 800, P 3 to 16, 8 phases,
two senses, 832 runs, rerun at rtol 1e-12 with identical hit flags), grid2 (prograde, S 100 to
1600, P 9 to 32), grid3 (36 inner states, S 200 and 800, P 12 to 13.5).
