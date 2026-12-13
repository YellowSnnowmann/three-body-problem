# r2-g4-ledger-L4: pair identity at re-entry and the handoff

Serves g4-ledger. Kind: reduction. Program:
[r2-g4-ledger-L4-reentry-pair-identity-handoff.chem.py](r2-g4-ledger-L4-reentry-pair-identity-handoff.chem.py)
(`uv run chemlean`: 8 assertions, 33 theorems, 1 named `sorry`, about 20 s).

**Status: reduced.** One part of the lemma is ill-posed (section 1). The corrected
pieces are proved, relative to the hand joins listed below. One piece is not shown:
the pair at the next launch. That is S2, held as one named `sorry`.

**New in this round** (the earlier attempt left four items open):

* The box test is now proved sound in the program. The textbook `sorry` is gone (section 2).
* The routing is now three-way. When the launch pair loses, it is certified to lose
  even when the new pair is tied. Both tied pairs then go to the M2 gate (section 3).
* The open question is settled. An **exact rational start with E < 0** launches the
  pair {a,b} and re-enters `R = S = 15` at a time in `(4.33, 5.54)`. At that re-entry
  the two smallest gaps are equal, so the state is undecided for every enclosure
  (section 6). This is proved by hand comparison and, independently, by a validated
  `reaches` run of the full planar three-body equations.
* A persistent tie at re-entry needs a wide binary. For the isosceles case the exact
  condition is `3 r^2 >= 4 S^2`. So it never follows a launch of Theorem A type
  (section 5).
* The completeness width is explicit in the Theorem A regime (section 4).

## Joins by reading, and sources

Joins that no program checks:

1. **Vectors from components.** The scalar theorems are about components. That they
   are the gaps and Jacobi vectors of the lemma is read.
2. **Code against theorems.** `decide` and `route` compute the intervals whose
   containment is proved (`difference_interval_holds`, `square_interval_*`,
   `sum_interval_holds`). I read the code against the cases. No program checks that
   it matches.
3. **Pull-back to starts (section 7).** The re-entry map is a submersion near a
   transversal crossing, by the implicit function theorem. By hand.
4. **Isosceles invariance (section 5).** The program checks that the Newton field is
   tangent to the mirror plane. That tangency gives invariance (uniqueness of
   solutions) is by hand.
5. **Comparison (section 6).** Integrating `R'' <= -A` and the like twice, and the
   bootstrap that keeps the orbit in the box, are by hand. Every number they use is
   checked in the program.
6. **First return (section 6).** `reaches` shows that some moment in `(4, 6)` meets the
   goal, but not that it is the first. The concavity argument of section 6 gives that.
   By hand.
7. **Relabelling (section 8).** The s2 change map covers all three cases of a new pair
   by renaming bodies. By hand.

Sources:

| Source | Status |
| --- | --- |
| `s1-far-gaps-and-pair-identity.md` | read (statement and proof of part (a)) |
| `m1o-reentry-same-pair-gap-floor.md` | read (sections 1, 3 Theorem A, 8; the summary) |
| `m2-gate-exact-decision.md` | read (sections 1 and the join list) |
| `s2-jacobi-change-map.md` | read (norm statements) |
| the previous version of this leaf | read in full; sections 1, 4 and 8 are kept from it |
| chemlean `language.md`, `orbits.md` | read |
| `LEAF_B.md`, `leaves/README.md` | read |
| Notes 105, 107, 108 | **not read.** Nothing here rests on them. |

No outside paper. No float run. The one integration is `reaches`, which writes a
certificate that chemlean's checker accepts. That is a proof, not a float guess.

## 1. What is wrong with the statement

The task says: from an enclosure B of the state at the **inward re-entry crossing**,
decide the nearest pair **at the next launch**. These are two different instants.
The next launch is an **outward** crossing of `R = S`, after the compact phase.
In between, the pair can change. That is node S2 (m1o section 8 says the same). No
finite step on B alone gives the pair at the next launch, because that step would be
the whole compact phase. So the lemma splits in two:

* **(I)** The nearest pair **at the re-entry crossing** is decided from B, with a
  certificate, or the answer is "undecided". This is proved here.
* **(II)** The nearest pair **at the next outward crossing** is the conclusion of S2.
  It is the `sorry` `next_launch_pair_is_the_s2_conclusion`.

## 2. The decision at re-entry (proved, with joins 1 and 2)

B is a box of rational intervals for the three positions. An enclosure in Jacobi
variables is first mapped to positions by the exact rational map of s2.

For a pair p, each coordinate difference lies in `[lo, hi]`, with
`lo = (lower end of a) - (upper end of b)`
(`difference_interval_holds`). Its square lies in:

* `[lo^2, hi^2]` if `lo >= 0`;
* `[hi^2, lo^2]` if `hi <= 0`;
* `[0, max(lo^2, hi^2)]` otherwise.

These are `square_interval_*`, all three proved. Sum over the coordinates
(`sum_interval_holds`). The result is a pair of rationals with
`L_p <= r_p^2 <= U_p`, and no square root is taken. **This is now proved for every box.**
It was a `sorry` before.

**Test.** For each pair, put `mu_p = min over the other pairs o of L_o, minus U_p`. If
`mu_p > 0`, output p with margin `mu_p`. Otherwise output "undecided". At most one pair
passes.

* **Sound** (`certificate_is_sound`, `squares_order_gives_gap_order`). If the true state
  is in B and p is output, then `r_p^2 + mu_p <= r_o^2` for both other pairs.
* **Complete for a strict minimum**
  (`a_strict_minimum_is_certified_when_the_enclosure_is_thin`). Let the squared slack
  be `delta = min over o of (r_o^2 - r_p^2) > 0`. If every interval has width `w` with
  `2w < delta`, then p is certified.
* **Width is linear in the box** (`square_interval_width_is_linear_in_the_box`). With
  half-width `eps` and `e = 2 eps`, `w <= 4e(|d1|+|d2|+|d3|) + 6e^2`.
* **A tie is never certified** (`a_tie_is_never_certified`). If the two smallest gaps
  are equal, every box gives "undecided". No sound test can do better, since the two
  answers differ.

## 3. Three-way routing (new; proved, with join 2)

The handoff does not need the nearest pair. It needs to know whether the **launch pair
L** is still nearest. `route(B, L)` in the program outputs one of three things:

* **M1** with margin `m`, if L is certified strictly nearest. This is the test of
  section 2 for L.
* **M2** with a list of candidates, if some other pair o has `U_o < L_L`. That is sound
  (`launch_pair_certified_not_nearest_is_sound`: then `r_o < r_L`). The candidates are
  the pairs p with `L_p <= min U`, that is, the pairs B cannot exclude from the
  minimum. Each candidate is passed to the M2 gate. The m2 gate already runs for
  every choice of middle body, so no choice between tied candidates is needed.
* **undecided**, otherwise.

`route` is complete except when, at the true state, `r_L` is equal to the smallest
other gap. That is a finer condition than a tie of the two smallest gaps. Example in
the program: the state `(0,0,0), (1,0,0), (0,1,0)` with launch pair 12. Here `decide`
says "undecided", but `route` says M2 with candidates 01 and 02.

**A persistent tie never involves the launch pair.** At the launch, L was certified
strictly nearest. So no relation `r_L = r_o` holds at all times. In particular the tie
forced by a mirror symmetry (section 5) is always between two pairs other than L, and
`route` routes it to M2. A tie that holds only at the re-entry instant and involves L
lies on a codimension-1 set (section 7). Whether a rational start can hit it exactly is
not known. It is listed in section 9.

## 4. Exterior regime: no decision is needed (proved)

Let L = (i,j), with Jacobi vectors q, Y, `r = |q|`, `R = |Y|`, and
`c = max(m_i, m_j)/(m_i + m_j) < 1`. By s1-far-gaps (a), both far gaps are at least
`R - c r`.

* **(E1)** If `(1 + c) r < R`, L is nearest. `2r < R` is enough
  (`exterior_condition_is_met_by_the_launch_box`).
* **(E2)** In the Theorem A regime of m1o (`S >= 8 a0`, and `r < 4 a0` on the whole trip),
  the re-entry has `r < g` (`exterior_re_entry_pair_is_the_launch_pair`).
* **(E3, new)** In the same regime, the squared slack is explicit:
  `delta = g^2 - r^2 > 4 (1 - c) a0 S`
  (`theorem_a_regime_gives_an_explicit_squared_slack`). Proof:
  `g^2 - r^2 >= (S - (1+c) r)(S + (1-c) r) >= (S - (1+c) r) S`, and
  `S - (1+c) r > 8 a0 - 4(1+c) a0 = 4(1-c) a0`.
  So **every box with interval width `w < 2(1-c) a0 S` certifies L.** This gives sublemma 3
  of the earlier version in this regime, with an explicit `w_0`.

So after a Theorem A trip, the answer is M1, the pair-differs branch cannot occur, and
the floor is m1o's corrected `d - C S^-3/2`. The ledger carries the **gap floor** `d'`.
The decision margin says only which pair owns the floor. One must not be used for the
other.

## 5. The isosceles plane (proved, with join 4)

Equal masses `m_a = m_b = m`, `m_c = mu`. Positions `a = (-x, y_a)`, `b = (x, y_a)`,
`c = (0, y_c)`, with mirrored velocities. Put `r = 2x = r_ab`, `R = y_c - y_a = |Y|`,
and `rho = r_ca = r_cb = sqrt(R^2 + r^2/4)`.

* **Tangent field** (`the_mirror_field_is_tangent_to_the_isosceles_plane`). Newton's
  accelerations satisfy `a''_x = -b''_x`, `a''_y = b''_y` and `c''_x = 0`. So by
  uniqueness the plane is invariant (join 4), and `r_ca = r_cb` **at all times**.
* **Two equations** (`the_isosceles_motion_has_two_equations`):
  `r'' = -2m/r^2 - mu r/rho^3` and `R'' = -(2m + mu) R/rho^3`.
  Both are negative. So r and R are concave in time while `R > 0`.
* **Tie criterion** (`isosceles_tie_is_below_the_third_gap_iff_three_r2_ge_four_R2`).
  The equal gaps are the two smallest iff `4 R^2 <= 3 r^2`.

The consequences follow.

* In this plane the only pair that can be strictly nearest is {a,b}. So every launch of
  such an orbit is a launch of {a,b}.
* At a crossing `R = S`, a persistent undecided state means `r >= 2S/sqrt 3`. The binary
  is then wider than the sphere. By (E1) with `c = 1/2`, that cannot happen while
  `r < 2S/3`. In the Theorem A regime it never happens.

## 6. A rational start that re-enters with a tie (proved, joins 4 to 6)

Masses 1, 1, 1 and G = 1. The plane is z = 0, which is invariant.

    a = (-8, 0),   a' = (-2/5, -1/150)
    b = ( 8, 0),   b' = ( 2/5, -1/150)
    c = ( 0, 15),  c' = ( 0,    1/75)

Total momentum is 0. Then `r = 16`, `r' = 4/5`, `R = 15`, `R' = 1/50`, and `rho = 17`
(8, 15, 17). Take `S = 15`.

**The start is an outward launch of {a,b} with E < 0**
(`the_start_is_an_outward_launch_of_ab_with_negative_energy`). `r_ab^2 = 256 < 289`, so
{a,b} is strictly nearest with squared margin 33. `R' > 0`. And
`E = 4/25 + 1/7500 - 1/16 - 2/17 = -10207/510000 < 0`.

**The leg.** Let `s0` be the first time after 0 with `R = S`. Put `T = 6`. On
`[0, min(s0, T)]` the following hold.

1. `R >= S` there by the definition of `s0`. So `R'' < 0`, `R' <= 1/50`, and
   `R <= 15 + 6/50`.
2. `r'' < 0` always, so `r' <= 4/5` and `r <= 104/5`.
3. Bootstrap: `r >= 16`. While `r >= 16` and `rho >= 17`,
   `|r''| <= B_HI = 2/256 + (104/5)/17^3` (`the_pull_on_r_is_at_most_B_HI`). So
   `r' >= 4/5 - B_HI s > 0` on `[0, 6]` (`r_keeps_growing_on_the_window`). Hence r
   increases from 16, and continuity closes the bootstrap (join 5).
4. From 1 to 3, `17 <= rho <= 92/5` (`rho_is_between_17_and_92_fifths_on_the_box`).
   Then `A_LO <= |R''| <= A_HI`, with `A_HI = 3(15 + 6/50)/17^3` and
   `A_LO = 45/(92/5)^3` (`the_pull_on_R_is_between_A_LO_and_A_HI`).

**Return window.** By comparison (join 5),
`S + s/50 - A_HI s^2/2 <= R(s) <= S + s/50 - A_LO s^2/2`.

* The left side is above S for `0 < s < s_LO = (2/50)/A_HI` (`R_stays_above_S_before_s_LO`).
  So `s0 >= s_LO > 4.33`.
* The right side equals S at `s_HI = (2/50)/A_LO < 5.6 < 6`. So `s0 <= s_HI`. If not,
  then `R >= S` on `[0, s_HI]` and `R(s_HI) <= S`, which makes `s_HI` a return
  (`the_return_time_is_between_s_LO_and_s_HI_and_before_T`).

**At the re-entry `s0`:**

* `r >= 16 + (4/5) s0 - B_HI s0^2/2 > 19`. So `3 r^2 > 4 S^2` and
  `r_ab^2 - r_ca^2 > 45` (`at_the_return_the_tie_is_below_the_third_gap`). The two
  smallest gaps are `r_ca = r_cb`, exactly, by section 5.
* `R'(s0) <= 1/50 - A_LO s0 < -1/100` (`the_return_is_transversal`). The crossing is
  inward and transversal.
* On the leg every gap is at least 16, since `r >= 16` and `rho >= 17`. So the lemma's
  hypothesis "all gaps >= d on the preceding leg" holds for any `d <= 16`.

**Independent check.** `the_full_planar_orbit_reaches_a_tied_re_entry_between_4_and_6`
runs `reaches` on all twelve planar three-body equations, with no use of the symmetry
reduction. It shows a moment `t` in `(4, 6)` with `|Y|^2 = 225`, `Y.Y' < 0`,
`3 r_ab^2 > 1000`, and `r_ca, r_cb < r_ab`. By the concavity of item 1 there is only one
inward crossing of `R = S` in `(0, 6)`, so this moment is `s0` (join 6). A test goal
of `r > 25` is refused by the checker, as it should be.

**Conclusion.** For this exact rational start, every enclosure B of the re-entry state
gives "undecided" from `decide`. `route` gives M2 with candidates {c,a} and {c,b}.
The launch was **not** of Theorem A type, since `r = 16 > S/2`. This is the only way
to get such a state (section 5).

## 7. Quantifiers (algebra proved; joins 3 and 4)

Let Sigma be the states on `{R = S, R' < 0}` with all gaps positive. Let `Und` be the
states with a tie between the two smallest gaps.

1. **Tie sets are nonzero polynomial hypersurfaces.** For the two far gaps,
   `|Y + al q|^2 - |Y - be q|^2 = 2 Y.q + (al - be)|q|^2`
   (`tie_of_the_two_far_gaps_is_one_quadric`). It is not identically zero
   (`that_quadric_is_not_identically_zero`). For the inner gap against a far gap the
   value at `Y = 0` is `(1 - al^2)|q|^2 > 0`
   (`tie_of_inner_gap_and_a_far_gap_is_not_identically_zero`). The gradient is nonzero
   off collisions. So `Und` is closed, nowhere dense and of codimension 1. It is closed
   because it is the zero set of the continuous function "second smallest gap minus
   smallest gap".
2. **Open dense avoidance.** `Sigma \ Und` is open and dense, and each of its states is
   decided by every thin enough box (section 2). The width needed is not uniform. It
   tends to 0 near `Und`. In the Theorem A regime it is uniform (E3).
3. **Starts (join 3).** Near a start whose re-entry is transversal, the map
   start -> re-entry state is a submersion onto Sigma. Preimages of closed nowhere
   dense sets are closed and nowhere dense. So the decided starts are open and dense
   in the open set of starts with a transversal re-entry.
4. **Persistent undecidability is realized by a rational start, as a hypersurface.**
   At the re-entry state of section 6, `Und` is locally `{r_ca^2 = r_cb^2}`, since
   `r_ab^2` exceeds both by more than 45. Moving c along the x-axis is tangent to Sigma
   there, because `Y` is perpendicular to the x-axis. It changes `r_ca^2 - r_cb^2` at
   rate `2 r_ab != 0`. So `Und` is a smooth hypersurface of Sigma near that state.
   Its preimage is a smooth hypersurface of starts through the rational start of
   section 6 (join 3, with `R'(s0) < -1/100`). That start lies in it.

| Statement | Quantifiers |
| --- | --- |
| Sound | for every box that contains the true state |
| Complete | for every state outside `Und` there is `w_0 > 0`; every box narrower than that is decided |
| Uniform width | only in a regime with a slack bound, such as Theorem A: `w_0 = 2(1-c) a0 S` |
| Avoidable | on an open dense set of re-entry states, and of starts with a transversal re-entry |
| Persistent | exactly on `Und`, for every width; a rational E < 0 start re-enters in it (section 6) |
| Routable | `route` decides M1 or M2 except where `r_L` ties the smallest other gap |

For T3 this means: "undecided" is a real outcome on rational inputs. A verifier that
waits for the pair at re-entry to be decided does not stop on the start of section 6.
The ledger must use `route`, or carry only the gap floor through the tie.

## 8. The handoff (reduction)

* **M1 (L still nearest).** Apply `m1o-reentry-same-pair-gap-floor` with the corrected
  floor `d - C S^-3/2`, **not** `d - C S^-2`, which m1o Theorem B refutes. This lemma
  adds nothing to that rule.
* **M2 (L not nearest), for each candidate p = {s,n} with shared body s.** Name the other
  old body o. The s2 map is
  `q' = Y + (m_o/kappa) q` and `Y' = (m_s M/(kappa kappa')) q - (m_n/kappa') Y`,
  with `kappa = m_s + m_o` and `kappa' = m_s + m_n`. The two cases differ by the swap
  `i <-> j` (join 7). Euclidean width grows by at most the golden ratio phi. The weighted
  width does not grow (s2).
* **What the M2 gate reads.** By m2, the gate is
  `K > max((A+B)^3, (A/2+B)^2 (4A+B))`, with `K = 2 W M L^2`. Its inputs are the masses,
  an interval for `W = -E`, and `L^2`. These are first integrals, fixed by the start.
  **The gate does not read B or its width.** The task's "with the enclosure's width as
  input" is wrong for this gate. The width enters only through the routing (`2w < delta`)
  and through the `phi w` from which S2 propagates.
* **Admission.** The next launch is admitted only through the gate (m2: sufficient, not
  necessary; 12 of 195 levels gated). If it fails, the case stays open. I did not read
  note 107, on which the gate rests.
* **Tie (section 6 type).** `route` gives M2 with two candidates. Both are gated. If
  either gate fails, the case is open, as for one candidate.

## 9. What is not shown

1. `next_launch_pair_is_the_s2_conclusion` (`sorry`): the nearest pair at the next
   outward crossing. It needs S2 and the H-jump hypothesis of
   `s2-transversal-exit-section`. It is not reducible to B.
2. Hand joins 1 to 7.
3. Whether a rational start can re-enter with `r_L` exactly equal to the smallest other
   gap. Such a tie is not forced by any symmetry (section 3). It would be an exact
   coincidence on a codimension-1 set. Not shown, not refuted. This is the only case
   in which `route` fails for every box.
4. A uniform `w_0` outside regimes like Theorem A. None exists near `Und` (section 7).
   The sharp question for T3 is a lower bound on the slack `delta` along orbits that
   stay away from `Und`.

## 10. Corrected statement

> Let B be a rational box that contains the true state at an inward crossing of `R = S`,
> after a launch of pair L.
>
> 1. In finitely many exact rational steps, `decide` outputs the unique nearest pair with
>    a rational squared margin, or "undecided". `route` outputs M1 (L nearest, with a
>    margin), M2 (L certified not nearest, with the candidates for the minimum), or
>    "undecided". Both are sound for every B.
> 2. If the true state has a strict nearest pair, every thin enough box is decided. In
>    the Theorem A regime "thin enough" means `w < 2(1-c) a0 S`, and the answer is M1.
> 3. If the two smallest gaps tie, `decide` is "undecided" for every box. The tie set is
>    closed, of codimension 1, and nowhere dense. An exact rational start with E < 0
>    re-enters inside it after a launch with all gaps at least 16 (section 6). Near that
>    start, such starts form a smooth hypersurface. For that start `route` still answers
>    M2.
> 4. M1 uses the floor `d - C S^-3/2`. M2 passes the masses, each candidate pair and the
>    s2 map to the m2 gate. The gate reads W and `L^2`, not B.
> 5. The pair at the next outward crossing is a conclusion of S2, not of B.
