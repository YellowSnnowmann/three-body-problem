# c2-m1-a3: a fixed-pair oscillatory orbit with NOHIT(d) exists

Serves c2-m1, node M1 of `LEAF_B.md`. Program:
[c2-m1-a3-fixed-pair-oscillatory-orbit-exists.totum.py](c2-m1-a3-fixed-pair-oscillatory-orbit-exists.totum.py)
(6 theorems checked outright, 5 named sorries, and one final theorem resting on them; `--sorries` lists them).

## Status

**proved-conditional, with corrections to the statement (section 2).** The orbit exists, for real
starts, if the cited theorem of Guardia, Martin, Paradela, Seara (GMPS) says what its
statement says and three of its uniform properties hold. Those are named sorries. Nothing
here proves the paper. M1 over the reals is false on this reading. Whether M1 fails at a
**rational** start is not touched (section 6).

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| GMPS, arXiv:2207.14351 v1, abstract, Thm 1.1 (Chazy), Thm 1.3, Thm 1.4, section 1.1 | **statements read** (full text of the first 14000 characters fetched). **Proofs not read.** |
| `the_end_state.totum.py`, the reduction and the turns | read |
| `what_staying_rests_on.totum.py`, `at_a_turn_the_pair_keeps_back` | docstring read, not re-proved |
| `r2-g3-s2-caseII-restated-trichotomy.md`, header and Case I result | read (header only) |
| `m2-frozen-reduces-to-M1.md`, section 1 | read |
| `c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.totum.py` | read; it makes the same uniform-control join |
| lemmas c2-m1-a1 and a2 | **not in this worktree. Not read. Nothing rests on them.** |

Joins no program checks (the sorries):

1. `gmps_theorem_1_4_shift`: Thms 1.3, 1.4 as quoted in section 1.
2. `gmps_uniform_control`: for all t >= 0 on the set X, the pair {0,1} keeps its width near
   its Kepler axis, and all three gaps stay above one d0 > 0. **Not read.** Plausible because
   the paper says the pair is "approximately circular" and the third body stays far, but it is
   not shown here.
3. `gmps_symbol_size`: symbols to excursion sizes. **Not read.**
4. `trip_and_turn_structure`: the trips and turns of `the_end_state`. Hand join.
5. `scaling_symmetry`: by hand (section 3).

## 1. What GMPS states (read)

Planar problem, masses m0, m1, m2 > 0. **Thm 1.3.** If m0 != m1 then X^- cap Y^+ is not empty
for X, Y in {OS, B, PE3, HE3}. The motions have negative energy. Bodies 0 and 1 move
"approximately circularly" and the third body does what the labels say. OS is
liminf and limsup of the largest distance finite and infinite; B is bounded.
**Thm 1.4.** If m0 != m1, a section Pi, a number M and a set X exist so that P^M on X is
topologically conjugate to (omega, theta) -> (shift omega, theta + f(omega)) on N^Z x T, with f
continuous; X is hyperbolic after reduction. The abstract also says "not all masses equal".
Thm 1.3 is "a consequence of" Thm 1.4 and its orbits lie in X.

## 2. The statement, corrected

The task's wording: for rational m_i != m_j, m_k > 0, small d, there is a planar start with
E < 0, NOHIT(d), the same pair at every turn, limsup R_n = infinity, liminf R_n < infinity,
hence liminf u_n = 0, and a B+ start in each neighbourhood.

Corrections.

* **The pair that must differ is the circular pair, and any unequal pair will do.** If the
  masses are not all equal, some pair has unequal masses; call it {i,j} and the other body k.
  So the case m_i = m_j != m_k is covered too: use the pair {i,k}. Only all three masses equal
  is outside GMPS. So "M1 fails for every unequal inner pair" holds, but "M1 fails for equal
  inner masses" holds only when the **orbit's inner pair** is another, unequal pair. The case
  where the fixed inner pair itself has equal masses is not settled here.
* **liminf R_n < infinity is not needed** for the failure of M1 and rests on join 3. It is
  kept as a claim under join 3 only (section 4).
* **d.** "d small relative to the binary" is no loss at all: by scaling (section 3), NOHIT(d)
  holds for every d > 0. The quantifiers are: for every d > 0 there is such a start.
* **Real, not rational.** The start is a point of X, a real point. See section 6.

## 3. The proof, with joins marked

Fix masses not all equal, label {i,j} unequal, k the third, and call them 0, 1, 2 for GMPS.

**Step 1 (join 1).** Take y in X with y in OS^+ (Thm 1.3 with Y = OS). Energy is negative.

**Step 2 (join 2).** On X all gaps are at least some d0 > 0 for all t >= 0, and the pair {0,1}
has width within a fixed factor of a = m0 m1 / (2W). So NOHIT(d0) holds, the far body
at any time beyond a few widths is body 2, and the nearest pair is {0,1} whenever the third body is
beyond 2 widths (F2 of the m2 leaf, section 3). Orbit y has no hit.

**Step 3 (scaling, join 5).** x -> s x, t -> s^(3/2) t, masses and G fixed, maps solutions to
solutions; gaps scale by s, W by 1/s, so E < 0 is kept. Checked: `a_large_scale_lifts_...`,
`the_scale_keeps_the_energy_negative`. With s >= d / d0 the start s.y has NOHIT(d). The
protocol of OS and B is scale free (liminf and limsup of the diameter scale by s).

**Step 4 (join 4).** An OS^+ orbit has the diameter below some C infinitely often and above any
bound infinitely often. Take S1 above C (the size S1 is explicit and scales with s as a length;
a length at one scale is a length at another, so this is the same S1 relative to the pair). Then
there are infinitely many trips beyond S1. None goes out for ever, since liminf is finite, so
each ends in a turn (R' = 0 at R > S1). R is largest at a turn, so limsup R_n = infinity.
Each turn has the far body 2 and the pair {0,1} (Step 2). So the pair is the same at every
turn. **That is M1's hypothesis.**

**Step 5 (checked).** At a turn R_n u_n <= B (the converse form of `at_a_turn_the_pair_keeps_back`,
joined by reading). Checked: `a_large_turn_radius_forces_a_small_margin`: R_n >= N implies
u_n N <= B. So liminf u_n = 0. And `no_common_margin_when_the_radii_are_unbounded`: no e > 0 is a
margin. `a_margin_bounds_the_turn_radius`: a margin would bound R_n by B/e. So the margin that
M1 asks for fails, and so does STAY, on this orbit (`staying_is_the_margin_at_every_turn`,
read through the repo).

**Step 6 (B+ nearby, joins 1 and 3).** Let y have symbol sequence omega, and let V be a
neighbourhood of y in the phase space. Since the conjugacy is a homeomorphism, V cap X contains a
cylinder: the symbols omega_n for |n| <= N are fixed and the rest are free (a point not on the section is
the image of one on the section under the flow, which is continuous). Replace omega_n for n > N
by a fixed symbol c. That orbit has bounded forward symbols, so by join 3 a bounded forward
diameter, so it is B^+, with the same pair and NOHIT(d) (join 2, scaled). It is in V.
The same cylinder argument with symbols tending to infinity gives OS^+ in V. So
**every open set meeting X contains starts of both fates.** (This is the sentence a Lyapunov
function or an invariant J with interior in X would have to survive, and cannot.)

## 4. liminf R_n finite (join 3)

Choose omega with symbols tending to infinity along one subsequence
of times and equal to a fixed symbol c* (chosen so that its excursion passes S1) along another.
Then the turn radii include R(c*) infinitely often, so liminf R_n <= R(c*) < infinity. This needs
that some bounded symbol has an excursion beyond S1 (else its trip is no turn, and the claim reads
liminf R_n over the turns that exist, still finite if c* is large enough). Join 3 is what makes this
a statement. It is not used for M1's failure.

## 5. What this does for M1, and what it does not

* **M1 as a lemma over real starts is false** for every masses not all equal, given the joins. A
  hypothesis on the data that does not exclude X cannot give the margin.
* **No continuous Lyapunov function and no interval test near X** (Step 6): near any point of X
  there are starts of both fates, with the same pair. A certificate that is an open box
  containing a point of X would have to certify both a bounded and an oscillatory orbit.
  This is the same as `r2-g9-t3-oscillatory-sigma1`, prop C, now with a fixed-pair content.
* **It does not say the lemma fails for the repo's D**, which is about exact rational starts.
  X is nowhere dense and need not contain a rational point. Rational points of the
  open neighbourhoods are in the basin of the B+ starts or of other fates, and nothing is shown
  about them. That is the gap between this lemma and "no certificate exists".
* **It is consistent with the rest of the repo.** Case I (2Wd > m_i m_j) has a margin; the
  checked `the_floor_below_the_axis_is_case_II_not_case_I` shows a near circular pair with the
  gap floor below the axis is Case II. The gate d > G0 is not claimed (that is c5-s2tail A1,
  which needs m_k < m_i / 2).

## 6. Open, and smaller statements

* (a) Read the proof of Thm 1.4 and extract the uniform pair width and gap floor on X (join 2).
* (b) Extract the symbol-to-size correspondence (join 3).
* (c) Same-pair M1 when the fixed pair has equal masses: not covered.
* (d) Does X, or a hyperbolic set like it, contain a rational start? Nothing here decides it.
