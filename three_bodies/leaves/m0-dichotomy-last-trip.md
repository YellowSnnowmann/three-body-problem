# Leaf m0-dichotomy-last-trip: the last trip, and M0 as an infinite compact tail

**Status: proved-conditional.** The case split and the margin are shown. They rest on the
named joins below. One part of the task text is ill-posed and is corrected in section 5.
Program: `m0-dichotomy-last-trip.totum.py` (runs; no `sorry` of its own since 2026-12-18:
`the_trip_facts` rests on the named sorries J4 and J5 of b4-f-foundations-validated-tracking, the
mean value and intermediate value theorems, and on checked steps; `--sorries` lists those two).

## Joins made by reading, and sources

- Sources, all read (docstrings and statements, not every proof):
  `the_end_state.totum.py` (`staying_is_the_margin_at_every_turn`),
  `fact_what_is_left.totum.py` (`a_far_body_goes_out_or_turns_back`,
  `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size`,
  `a_far_body_in_a_bounded_stretch_turns_back`, `a_far_body_that_has_turned_back_comes_below_S1`),
  `what_staying_rests_on.totum.py` (`at_a_turn_the_pair_keeps_back`),
  `leaves/m0-confinement-bound.md` (read). No paper is used.
- J1. Beyond S1, R is C^2 with R'' <= -K / (2 R^2) < 0. This is the proved theorem named above.
  The join: that R of the nearest pair is that function. Reading.
- J2. R is continuous across R = S1. Since 2026-12-18 (join J-c of the program): at a tie of
  the two least gaps, of size g <= rho0, the far body is within 2 g of the pair's centre, below
  S1 / 2 (checked, with h11-diameter-from-spin's triangle, tie and pair-centre steps and
  `fact_what_is_left`'s rho0 and S1). So near a time with R >= S1 / 2 the nearest pair has no
  tie, and by the intermediate value theorem (J5 of b4-f-foundations-validated-tracking, a named
  sorry) it does not change; R is then the far distance of one pair, continuous as the motion is
  (the reading of h11's J3).
- J3. Rolle's theorem and the falling slope: the mean value theorem (J4 there, a named sorry) at
  g = R and at g = R', with two checked steps (joins J-a, J-b of the program).
- J4. The turn count in the end state is the count of times with R' = 0 and R > S1. A turn is
  not defined in the file beyond that line. Reading.
- J5. Case (iii) uses `m0-confinement-bound`: g < a for every orbit, and R <= S1 gives diameter
  < S1 + a. Its status there is "proved, joins by reading".
- J6. `a_far_body_that_has_turned_back_comes_below_S1` is stated there "if the size stays out of
  reach". F3 uses it on a trip with R > S1 and the same nearest pair throughout (J1, J2). I did
  not check that this hypothesis is exactly what a trip gives. Reading.
- J7. S1 and C there depend on the start (spin L, energy, d of NOHIT) and not on later history,
  as `the_spin_of_the_far_body_is_bounded` uses L and T bar = P / d. So S1 is one fixed number
  for the orbit. This answers the open check in `m0-confinement-bound`. Reading.
- Nothing from a float run is used.

## 1. Setting

E < 0, NOHIT(d) on [0, infinity), so the motion lasts for ever. Fix S1 as in
`fact_what_is_left`. Let U = { t >= 0 : R(t) > S1 }. R is the far-body distance of the nearest
pair. A **trip** is a maximal interval of U. A **turn** is a time in U with R'(t) = 0.

## 2. Facts about one trip

Let T be a trip. On T, R'' < 0 (J1).

- **F1. T has at most one turn.** R is strictly concave on T, so R' is strictly falling and
  has at most one zero.
- **F2. If T is bounded above, with right end b > 0, then R(b) = S1** (J2). If also T has
  left end a > 0, then R(a) = S1, and by Rolle (J3) R' = 0 at some point of T. So **T has a
  turn**.
- **F3. If T is not bounded above, T has no turn, and R goes to infinity.** If R' < 0 at some
  time in T, then R falls to S1 by `a_far_body_that_has_turned_back_comes_below_S1`. That
  would end T. So R' >= 0 on T. A zero of R' would be followed by R' < 0 (R'' < 0). So R' > 0
  on T. If R stayed at most some B, R' would fall below 0 by
  `a_far_body_in_a_bounded_stretch_turns_back`. So R goes above every B. R' > 0 gives R
  rising, so R tends to infinity.
- **F4. The only trip with no turn that is bounded above is one that starts at t = 0 with
  R(0) > S1 and R'(0) < 0** (F2 gives a turn for left end a > 0; a left end 0 with R'(0) >= 0
  turns by the same Rolle-free argument: R must come down to S1, so R' < 0 later, and R' is
  continuous, so R' = 0 once). Call it the **opening leg**. At most one trip is an opening leg.

## 3. The dichotomy

Let N be the number of turns.

- **(i) N is infinite.** This is M's other leaves.
- **(ii) N is finite and some trip is not bounded above.** By F3 it is the last trip and it
  has no turn. After it, R > S1 for ever and R tends to infinity.
- **(iii) N is finite and every trip is bounded above.** By F1, F2 and F4, each trip is the
  opening leg or has a turn. So there are at most N + 1 trips. Let T0 be the largest right end
  (T0 = 0 if there is no trip). Then R(t) <= S1 for all t >= T0.

**Exhaustive.** N is finite or not. If finite, some trip is unbounded above or none is.

**Exclusive.** (i) has N infinite, (ii) and (iii) N finite. (ii) has an unbounded trip, (iii)
has none.

**What each case says.**
- (ii) refutes STAY. One body is at R from the middle of the other two, and R tends to
  infinity, so some gap is at least R. This is case P, outside M.
- (iii) is M0. "After the last re-entry to R <= S1" is time T0, and R <= S1 for all t >= T0.

**A remark, not used for the split, but needed for the reading of (i) as lying in M.** In (i), the turn times go to infinity. If they gathered at a finite
time tau, R - S1 would have zeros gathering at tau and would be zero there. This is excluded by
analyticity of a collision-free motion, which is a textbook join I did not prove. So under that
join, in (i) R is at most S1 infinitely often, and (i) and (ii) cannot overlap by a late
unbounded trip. The split above needs none of this: it counts turns. Without the join, an orbit with infinitely
many turns before a final unbounded trip would be sorted into (i) by the count, though it goes out;
so "(i) is in M's other leaves" rests on analyticity (hand join, not proved here).

## 4. In case (iii): margin and confinement

**Margin.** The turns are N many, each at a finite R_n. Let S = max R_n (S = S1 if N = 0, and then there is no turn and no margin to meet).
`at_a_turn_the_pair_keeps_back` gives E_pair(n) >= E + B_n / (4 R_n) >= E + B / (4 S), where B_n
is G m_far (m1 + m2) for the body that is far at turn n (it may change from trip to trip) and B is
the least of the three possible values, as in `the_end_state`. So e = B / (4 S) > 0 works. The program checks the step from R_n to S (`finitely_many_turns_give_a_margin`).
This e depends on the orbit. That is enough, as STAY only asks for an e. It is a number that no one
can read off at the start, which is why the margin is no help to a prover.

**Confinement.** For t >= T0, R <= S1 (case). By `m0-confinement-bound`, with a > P / (-E),
the diameter is below S1 + a. So the tail lies in
X0 = { gaps >= d, diameter < S1 + a }, on the level E, which is a compact set.
On [0, T0] the orbit is continuous on a compact interval, so the diameter is bounded there.
So the orbit has a size bound S* = max(sup over [0, T0], S1 + a). **STAY holds in case (iii)**,
given NOHIT.

## 5. The statement as given is loosely put: corrected

The task says "STAY holds iff NOHIT is proved on [t0, infinity) inside X0". Three corrections.

1. NOHIT(d) on [0, infinity) is an **assumption** of the lemma. With it, STAY in case (iii)
   follows, as shown in section 4. So the right claim is: in case (iii), the pair
   (STAY and NOHIT) is **equivalent to NOHIT alone**. There is nothing else to prove.
2. NOHIT on [0, infinity) splits in two. On [0, T0] it is a finite-time claim. On [T0, infinity)
   it is the infinite compact tail of S2. The first is not the "infinite" part, but it is not
   free: it is a claim for a time interval whose end T0 is not known at the start.
3. **Case (iii) is not a thing a prover can assume.** The dichotomy sorts orbits. It does not
   say which orbit is which. To prove M0 for a given start one must show R <= S1 for all later
   times, or a forward-invariant set inside X0 that contains the state at T0, **and** NOHIT
   there. Confinement is the case hypothesis, not a free consequence. This agrees with the
   LEAF_B row for M0 ("prove confinement for all later times and still prove S2"). So M0
   needs no margin, and it needs a forward-invariance proof in its place.

Also: the opening leg (F4) is a trip with no turn that does not go out. The end-state phrase
"every trip beyond S1 ends in a turn" must count it as an exception, or start the count at the
first launch. This does not change STAY, since an opening leg ends at S1. It is a wording gap
in `the_end_state.totum.py`, not an error of a theorem.

## 6. What remains (smaller statements)

1. M0-tail: for an exact start, a forward-invariant set Y inside X0 with R <= S1 on Y,
   containing the state at T0, and NOHIT on Y for all time. This is S2's compact tail and is
   open. It is not made smaller here.
2. J2: shown since 2026-12-18 from J5 and checked steps (see J2 above); what is left of it is
   the intermediate value theorem, a named sorry of b4-f-foundations-validated-tracking.
3. Analyticity remark of section 3 (not needed for the dichotomy).
