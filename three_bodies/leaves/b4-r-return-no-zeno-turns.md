# Leaf b4-r-return-no-zeno-turns: exterior turns do not accumulate at a finite time

Serves nodes R and M0 of [LEAF_B.md](../../LEAF_B.md) (residual **r-return-r14**, "turn
accumulation"). Kind: analytic (textbook calculus). Program:
`b4-r-return-no-zeno-turns.totum.py` (runs; no `sorry`; 11 theorems, all resting on their stated
givens).

**Status: proved** (textbook). Every step is shown below from the two proved inputs of
`fact_what_is_left.totum.py`; the joins J1 to J4 are listed, and they are standard real analysis,
not open reductions. It does not close node R or M0 by itself: it supplies the exhaustiveness join
(no Zeno) and the exclusive dichotomy on which R and M0 rest. This supersedes the *analyticity
remark* of [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md) section 3, which left the same
exhaustiveness as a hand join. No theorem is weakened and no case is dropped.

## Joins made by reading, and sources

Joins checked by no program (hand joins):

- **J1.** Beyond S1, `R'' <= -K / (2 R^2) < 0`. This is
  `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size` of
  [fact_what_is_left](../../fact_what_is_left.totum.py) (proved there, no `sorry`). The join is that
  its `R`, `K`, `S1` are the ones here: `R` is the far body's distance from the centre of the
  nearest pair, `K = G (m1+m2+m3)`, and `S1 = max(8 rho, 2 C / K)` with `rho = 2 rho0`. Reading.
- **J2.** `R` is continuous, and the nearest pair is unique so that `R` is one `C^2` (indeed real
  analytic) function, on a neighbourhood of any time `tau` with `R(tau) = S1`. By
  `the_nearest_pair_is_at_most_this_far` the least gap is at most `rho0` at every time; the far body
  is at distance `R >= S1 >= 8 rho = 16 rho0` from the pair centre, so the two far gaps exceed the
  least gap by at least `15 rho0` and no tie is met nearby. Then `phi(t) = R''(t) + K / (2 R(t)^2)`
  is continuous there. Sources read: `fact_what_is_left.totum.py` (statements),
  [m0-confinement-bound](m0-confinement-bound.md), [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md)
  (its J1, J2).
- **J3.** Taylor's theorem for a `C^2` function: `R'(t) = R'(tau) + R''(tau)(t - tau) + e` with
  `|e| <= C |t - tau|^2`, `C = sup |R'''|` on a small interval. Textbook real analysis, quoted, not
  read in a text. The program checks the arithmetic that a strictly negative `R''(tau)` forces
  `R'(t) != 0` on each side.
- **J4.** Rolle's theorem: a function equal at two points has a critical point between them; and a
  `C^2` function with `R'' < 0` on an interval has at most one critical point, since `R'` is then
  strictly decreasing. Textbook. Used in section 5, not by the program.
- Also read: [the end state](../../the_end_state.totum.py) (statements: `R'' < 0` beyond S1, the turn
  count is the count of times with `R' = 0` and `R > S1`), [LEAF_B.md](../../LEAF_B.md). No paper
  is used; nothing rests on a source only quoted. No float run is used.

## 1. Setting

`G = 1`, masses `m1, m2, m3 > 0`, total energy `E < 0`, and `NOHIT(d)` on `[0, infinity)` for some
`d > 0`: all three gaps stay at least `d`, so the motion lasts for ever and has no collision. Write
`W = -E > 0`, `P = m1 m2 + m1 m3 + m2 m3`, `rho0 = P / W`, `rho = 2 rho0`,
`K = m1 + m2 + m3`, and fix `S1 = max(8 rho, 2 C / K)` with `C = 6 K rho + jm^2` as in
`fact_what_is_left`. `S1` is one fixed number for the orbit; it does not depend on later history
(its inputs are `L`, `E` and `d`).

`R(t)` is the distance of the far body from the centre of the nearest pair (the pair with the
smallest gap; at a tie, any choice). Call the set `U = { t >= 0 : R(t) > S1 }` the **exterior**. A
**trip** is a maximal interval of `U`. A **turn** is a time `t` in `U` with `R'(t) = 0`.

Two facts, from `fact_what_is_left` (J1) and its surroundings, are the whole input:

- **(P1)** For `R >= S1`: `-3 K / (2 R^2) <= R'' <= -K / (2 R^2) < 0`.
- **(P2)** At every time the least gap is at most `rho0`, so `rho0 << S1` and the far/near
  separation is large (J2).

## 2. What a single trip looks like

Let `T` be a trip. On `T`, `R >= S1`, so `R'' <= -K/(2 R^2) < 0` (P1): `R` is strictly concave on
`T`, so `R'` is strictly decreasing and has **at most one zero**. Hence:

- **(F1)** `T` contains at most one turn. `R` is largest on `T` at that turn.
- **(F2)** If `T = [a, b]` with `a, b` finite, then `R(a) = R(b) = S1` (continuity across the
  boundary, J2), so by Rolle (J4) `R' = 0` at some interior point and `R'` changes sign there:
  `T` contains **exactly one** turn.
- **(F3)** If `T` is unbounded above, `T = [a, infinity)`, then `R` is not eventually monotone
  increasing beyond any bound without turning; precisely (this is `a_far_body_goes_out_or_turns_back`
  of `fact_what_is_left`) `R' >= 0` on `T` for ever, `R' > 0` after the first time, and `R` tends
  to `infinity`: `T` contains **no turn**.

(F2) and (F3) are the trip facts of m0-dichotomy-last-trip; they are restated here only to fix the
language.

## 3. The opening leg

By (F2), the only way a **bounded** trip can have no turn is to have `a = 0`, i.e. to start at
`t = 0` with `R(0) > S1`. Such a trip is bounded above, so it comes down to `R = S1` and ends. If
moreover `R'(0) >= 0`: since `R'' < 0`, either `R' > 0` for a while and then `R'` falls through `0`
(a turn) or `R' > 0` for ever (an unbounded trip, (F3)); and if `R'(0) = 0` then `t = 0` is itself a
turn. So the trip has a turn unless `R'(0) < 0`. Hence:

- **(F4)** The only bounded trip with no turn is the **opening leg**: a trip that begins at `t = 0`
  with `R(0) > S1` and `R'(0) < 0`, comes down to `R = S1`, and never turns. There is at most one
  opening leg (only `t = 0` can be its left end).

By (F3), an unbounded trip has no turn and is the last trip. By (F1), every trip has at most one
turn. So with `N` turns, a bounded trip other than the opening leg has exactly one turn, and there
are at most `N + 1` bounded trips, plus at most one last unbounded trip.

## 4. Theorem A: exterior turns do not accumulate at a finite time

**Theorem A.** In the setting of section 1, let `tau` be any time. Then there is `delta > 0` such
that `R'(t) != 0` for every `t` with `0 < |t - tau| < delta`, `t >= 0`. Hence the turn times have no
finite accumulation point.

*Proof.* Suppose not: let `t_n -> tau` be turn times with `t_n != tau` and `R'(t_n) = 0`,
`R(t_n) > S1`. (If the turns have a finite accumulation point, such a sequence exists.)

**Step 1 (the limit radius).** `R` is continuous (J2), so `R(t_n) -> R(tau)`, and since
`R(t_n) > S1` we get `R(tau) >= S1`. Suppose `R(tau) > S1`. Then by continuity `R > S1` on an
interval `(tau - delta0, tau + delta0)`, which is therefore contained in a single trip. On that
interval `R'' <= -K/(2 R^2) < 0` (P1), so `R'` is strictly decreasing and has at most one zero:
there is at most one turn in `(tau - delta0, tau + delta0)`, contradicting `t_n -> tau`. So
`R(tau) = S1`.

**Step 2 (regularity at `tau`).** Since `R(tau) = S1`, J2 gives a `delta0 > 0` on which the nearest
pair is unique and constant, so `R` is `C^2` (real analytic) on `(tau - delta0, tau + delta0)`. In
particular `R'` and `R''` are continuous there.

**Step 3 (`R'(tau) = 0`).** `R'(t_n) = 0` and `t_n -> tau` with `R'` continuous give `R'(tau) = 0`.

**Step 4 (`R''(tau) < 0`).** On `(tau - delta0, tau + delta0)` define
`phi(t) = R''(t) + K / (2 R(t)^2)`. By (P1), `phi(t) <= 0` whenever `R(t) >= S1`. For all large
`n`, `R(t_n) > S1 >= S1`, so `phi(t_n) <= 0`. `phi` is continuous at `tau` (Step 2), so
`phi(tau) = lim phi(t_n) <= 0`. As `R(tau) = S1`,

    R''(tau) = phi(tau) - K / (2 S1^2) <= -K / (2 S1^2) < 0.

Write `k = -R''(tau) > 0`. (Program: `the_limit_condition_is_still_downward`.)

**Step 5 (Taylor).** `R` is `C^2` at `tau` with `R'(tau) = 0`, so by J3, for `t` near `tau`,

    R'(t) = R'(tau) + R''(tau) (t - tau) + e = -k (t - tau) + e,   |e| <= C |t - tau|^2,

with `C = sup |R'''|` finite on a small interval. For `0 < |t - tau| < min(delta0, k / C)` the linear
term dominates: `|R'(t)| >= |t - tau| (k - C |t - tau|) > 0`. Hence `R'(t) != 0` on the punctured
neighbourhood. (Program: `just_after_tau_the_radial_speed_is_negative`,
`just_before_tau_the_radial_speed_is_positive`.)

**Contradiction.** For `n` large, `t_n` lies in that punctured neighbourhood and `R'(t_n) = 0`. So
no such sequence exists. `square`

The two curvature reductions (Steps 4 and 5) and the strict concavity beyond `S1` are what the
program checks: (1) `R >= S1 > 0` and `R'' <= -K/(2R^2)` give `R'' < 0`, and on a bounded stretch
`S1 < R <= M` give one constant `R'' <= -K/(2 M^2) < 0`; (2) the limit condition in Step 4; (3) the
Taylor signs in Step 5. Steps 1 to 3 are the joins J1 (regularity and the bound), J2 (continuity and
uniqueness of the nearest pair) and the textbook fact that a strictly decreasing `R'` has at most
one zero.

## 5. Corollary B: infinitely many turns, and no final outward leg

**Corollary B.** If there are infinitely many turns, their times are unbounded and tend to
`+infinity`. Hence there is a turn after every time `T`, so no trip past `S1` is unbounded above.

*Proof.* Any set of times with no finite accumulation point (Theorem A) and infinitely many elements
is unbounded, hence has `sup = +infinity`; ordering the turn times increasingly gives `t_k -> infinity`
(`t_k >= k tau0` for a least gap `tau0 > 0` on any compact time interval; the program checks the
arithmetic `t_k >= k tau0 => t_k -> infinity`, `well_separated_turns_reach_every_time`). Now suppose
some trip is unbounded above. By (F3) it is `[a, infinity)` and contains no turn, and since it is a
maximal interval of `U` it is the **last** trip, so there is no turn at any time `>= a`. But there is
a turn after `a` (take `T = a`). Contradiction. `square`

So the two phenomena the task names are both ruled out: turns do not accumulate (Theorem A), and
there is no final outward leg after infinitely many turns (Corollary B). Equivalently: an unbounded
trip forces **finitely** many turns, and finite turn count with an unbounded trip means the unbounded
trip is the last one.

## 6. Theorem C: the exclusive dichotomy with the opening-leg exception

**Theorem C.** In the setting of section 1, let `N` be the number of turns (`N` in `{0, 1, 2, ...}`
or `N = infinity`). Exactly one of the following holds.

- **(I) `N = infinity`.** Then the turn times tend to `+infinity` (Corollary B); every trip is
  bounded, and `R = S1` at both ends of infinitely many trips, i.e. the motion re-enters `R <= S1`
  infinitely often. There is no unbounded trip. (This is the infinite-turn case of node M.)
- **(II) `N < infinity`.** Let `T_last` be the time of the last turn (`T_last = 0` if `N = 0`).
  Then there is at most one trip after `T_last`, and:
  - **(IIa)** the last trip past `S1` is **unbounded**: `R(t) > S1` for all sufficiently large `t`
    and `R(t) -> infinity`. One body departs — this is node R's alternative "a last outward leg with
    no return", and it is case **P**.
  - **(IIb)** every trip is **bounded**: the last re-entry to `R <= S1` is at a finite time `T0`,
    and `R(t) <= S1` for all `t >= T0`. This is case **M0** ("no more distant excursions").

*Proof.* `N` is finite or infinite, exclusively.

If `N = infinity`: Corollary B gives turn times `-> infinity` and no unbounded trip. Every trip is
bounded, so by (F2) each trip (after the possible opening leg) ends at `R = S1`, and there are
infinitely many turns hence infinitely many such ends; `R = S1` infinitely often. This is (I).

If `N < infinity`: consider the trips. By (F3) an unbounded trip, if one exists, is the last and has
no turn; there is at most one. If one exists, we are in (IIa): after its left end `R > S1` for ever
and `R -> infinity`. If none exists, every trip is bounded; by (F1), (F2), (F4) each trip is the
opening leg or has exactly one turn, so the turns number `N = (#bounded trips) - (#opening legs)`,
and after the last turn there is at most one more trip, ending at `R = S1` at a finite time `T0`;
thereafter `R <= S1`. This is (IIb). (IIa) and (IIb) are exclusive: one says an unbounded trip
exists, the other that none does. This is (II). `square`

**The opening-leg exception.** In (II) the count is `N = (#bounded trips) - (#opening legs)`: the
opening leg is a bounded trip with no turn (F4), so it is the one trip for which (F2)'s "exactly one
turn" fails. There is at most one opening leg, so the identity `#turns = #bounded trips - #opening
legs` has `#opening legs` in `{0, 1}` and every bounded non-opening trip has exactly one turn. The
program checks the arithmetic of this count
(`trips_are_turns_plus_the_opening_leg_and_the_last_trip`).

## 7. What this supplies, and what it does not

**Supplies.**

- The **exhaustiveness join** for the trip analysis of node R and M0: the cases "returns / turns for
  ever" and "goes out for good" do not overlap and leave no Zeno gap. This is the analyticity remark
  that [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md) section 3 left as a hand join; Theorem A
  closes it by a direct `C^2`/Taylor argument instead of quoting analyticity.
- The **exclusive dichotomy** (Theorem C), with the opening-leg exception stated.

**Interface to R (residual r-return).** Node R asks: a launch reached at any trip index either
forces a return or already has a global radius bound. Theorem C gives the split: either the launch
leads to (I)/(IIb), where `R <= S1` recurs (so the orbit keeps coming back inside `R <= S1`), or to
(IIa), a genuine departure (case P). It does **not** by itself produce a uniform bound nor a
per-trip certificate; the later-crossing hypotheses ([note 180](../../notes/180-b-moving-masses.md))
are still needed for the "force a return" direction, and this lemma does not supply them.

**Interface to M0.** M0 is case (IIb): "prove confinement for all later times and still prove S2".
Theorem C isolates (IIb) as the case where `R <= S1` eventually, but **deciding that a given start
is in (IIb)** (a forward-invariant set, and the compact-tail spin floor) is the open content of M0
and is not proved here. In particular this lemma does not decide any rational start.

**Honest limits.** No case is dropped and no bound is widened. The proof is complete given J1 to J4,
which are standard real analysis; it is not "strictly closed" in the sense of CONTINUE.md because
those joins are made by reading and no program checks Taylor's theorem or the `C^2` regularity of a
Newtonian trajectory. It uses no float run as proof, and rests on no source that was only quoted
except the textbook facts J3, J4, which are marked as such.
