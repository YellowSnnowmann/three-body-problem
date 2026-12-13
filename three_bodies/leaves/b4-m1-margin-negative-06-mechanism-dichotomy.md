# b4-m1-margin-negative-06: no per-trip bound is a mechanism, and the three mechanisms collapse

Node M1 outside H; residual **m1-margin-r25** ("sign coupling") of `B-NONH-AUDIT.md`
section 6; serves hard cores c1 (`CORE-c1-drift.md`) and c2 (`CORE-c2-m1.md`). Kind:
impossibility. Program:
[b4-m1-margin-negative-06-mechanism-dichotomy.chem.py](b4-m1-margin-negative-06-mechanism-dichotomy.chem.py).

**Status: proved-conditional.** The two substantive theorems are proved here. **Theorem A**
(no per-trip exponent bound yields a uniform margin, *for every real q*) is pure
arithmetic/logic about sequences and is checked exactly. **Theorem B** (the three mechanisms
are exhaustive *only because each reduces to an a priori radius bound*, and the margin is
equivalent to that bound) is the turn-sandwich arithmetic, checked exactly. **Theorem C**
(the negative realisation on a real fixed-pair orbit: all three mechanisms fail and
`liminf u_n = 0`) rests on two named `sorry`s: the turn sandwich and the GMPS large-symbol
orbit. `strict_closed = false`: Theorem C is conditional, and no rational start is decided.

## What was asked

The lemma. For the real trip map, prove that no inequality `|d_n| <= K u_n^q`, for any `q`,
yields a uniform positive margin without an additional global mechanism. Make the mechanism
exhaustive: either prove M-i (an exactly conserved `J` with `u >= g(J) > 0`), M-ii (a
corrected adiabatic invariant whose non-summable remainder is globally controlled), or M-iii
(an a priori bound on `R_n`); or prove all three fail on a specified real fixed-pair orbit
and conclude `liminf u_n = 0`.

Why it is needed. `r2-g4-ledger-K2` reduces the parent M1 margin to "some mechanism beyond
per-trip error control". Its reduction leaves the parent unresolved and is stated only for
the abstract class. This lemma supplies the sharp negative for **every** exponent, and shows
exactly why the three mechanisms are the only routes: they all must produce a bound on `R_n`,
which is the margin itself. It also makes the negative branch carry its parent consequence
(`liminf u_n = 0` on a real orbit), so a "no sign coupling helps" observation cannot be
mistaken for closure.

## Sources, read status, and joins

| Source | Status |
| --- | --- |
| [r2-g4-ledger-K2-sign-coupling-monotone-trip-map.md](r2-g4-ledger-K2-sign-coupling-monotone-trip-map.md) | **read in full.** Theorem P (positivity+rate), Theorem Q (sharp example), section 6 (the three mechanisms), section 7 (corrected statement). |
| [m1o-no-summable-shortcut.md](m1o-no-summable-shortcut.md) | **read in full.** The abstract class `A`, the divergent members, the sign-free framing. Its examples bound abstract error classes only; it is **not** a premise about the real flow. |
| [b4-m1-margin-negative-05-real-nonsummability.md](b4-m1-margin-negative-05-real-nonsummability.md) | **read in full.** The real work integral `W(S)`, the dichotomy `margin <=> sup R_n < inf`, Corollary 6.1 (the GMPS realisation). Reused here for Theorem C. |
| [b4-m1-margin-positive-01-compact-trichotomy.md](b4-m1-margin-positive-01-compact-trichotomy.md) | **read in full.** The H-free turn sandwich `c B_min <= u R <= C B_max`, `c = 275/686`, `C = 345/343`, and the margin/diameter equivalence. |
| [b4-m1-margin-positive-08-global-turn-m2.md](b4-m1-margin-positive-08-global-turn-m2.md) | **read in full.** The pinch and the collapse of `u R` between two positive constants (so **no** inequality on `u` alone separates B from O). |
| [CORE-c1-drift.md](CORE-c1-drift.md), [CORE-c2-m1.md](CORE-c2-m1.md) | **read in full.** Both verdicts are "no node closes"; c1 is the margin, c2 is the structural statement. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` (group 6) | read. |
| GMPS (arXiv:2207.14351); Herman, KAM, Moser, Chazy | **quoted, not read.** Named for orientation; nothing here rests on their wording. |

Joins that no program checks (each named below and, where open, a `sorry`):

* **J-sand.** The turn sandwich `c B_min <= u_n R_n <= C B_max` at every far turn. This is
  `b4-m1-margin-positive-01` `S1`/`S2`; handed to Theorem C as the named `sorry`
  `the_turn_sandwich`. It is H-free.
* **J-JC.** The real per-trip drift obeys `|d_n| <= K u_n^q` for some `q, K > 0` (K2 J-C:
  `|d_n| <= C R_n^{-3}` with `R_n >= k1/u_n` gives `q = 3`). Read from K2; **not** rechecked.
  Theorem A is relative to this hypothesis, which is exactly how the lemma is stated.
* **J-limit.** A monotone positive sequence with `u_{n+1} = u_n - K u_n^q` has limit `0`
  (section 2). Hand real analysis; chemlean has no limits. Held as the named `sorry`
  `the_monotone_decay_has_limit_zero`.
* **J-GMPS.** The large-symbol real orbit of GMPS has `sup R_n = infinity` (Theorem C). Quoted
  via `b4-m1-margin-negative-05` Corollary 6.1; named `sorry`
  `gmps_large_symbol_orbit_has_unbounded_returns`.
* **J-compact.** The per-trip drift is created across the compact segment (S2), not the
  exterior excursion (section 5). Hand; used only as a **test** of M-ii, not as a premise.

No float is used as proof. Every number in the program is an exact `Fraction`.

## 1. Setting and the two questions

`G = 1`. Fixed inner pair `{i,j}`, far body `k`, masses `m_i, m_j, m_k > 0`, total energy
`E < 0`, hit distance `d > 0`, `NOHIT(d)`. At turn `n` the far-body radius is `R_n >= S1` and
the margin is `u_n = E_pair(t_n) - E > 0`, where `E_pair = |q'|^2/2 - (m_i+m_j)/|q|` is the
pair's Kepler energy. The per-trip drift is `d_n = u_{n+1} - u_n`. Write `B_k = m_k(m_i+m_j)`,
`B_min = min_k B_k`, `B_max = max_k B_k`.

The real trip map supplies, from the tide, a **per-trip bound**

    |d_n|  <=  K u_n^q      (q = 3 for the sharp tide estimate; K = C/k1^3),            (JC)

and the turn geometry supplies the **sandwich** (J-sand)

    c B_min  <=  u_n R_n  <=  C B_max,      c = 275/686,  C = 345/343.                 (SW)

Two questions.

* **(A) Is (JC) enough?** For any real `q` and any `K > 0`, does (JC) force a uniform margin
  `u_* > 0`, independent of `n`? Answer: **no** (Theorem A).
* **(B) If (JC) is not enough, what is?** Exactly one of three mechanisms must supply a bound
  on `R_n`, and the three named ones are exhaustive because each reduces to that bound
  (Theorem B). The negative branch is realised on a real orbit (Theorem C).

## 2. Theorem A: no exponent bound yields a uniform margin

Fix `K > 0` and a real `q`. Let `E(q,K)` be the class of positive sequences with `u_0 <= 1`
and `|u_{n+1} - u_n| <= K u_n^q` for every `n`.

> **Theorem A.** For **every** real `q`, the class `E(q,K)` contains a sequence with
> `inf_n u_n = 0`. Hence no inequality of the form (JC), for any exponent `q` and any
> constant `K`, implies a uniform positive margin `u_* > 0` on its own.

*Proof.* Cases on `q`.

**(i) `q <= 3`.** Take the cubic extremal orbit `u_{n+1} = u_n - K u_n^3`, started at
`u_0 <= min(1, u_1)`, `u_1 = 1/(2 sqrt K)`. This is Theorem Q of K2: `u_n > 0` for all `n`,
`u_n` is non-increasing, `u_n <= u_0 <= 1`, and `u_n -> 0`. Since `0 < u_n <= 1` and `q <= 3`,
`u_n^3 <= u_n^q`, so `|d_n| = K u_n^3 <= K u_n^q`. Hence the orbit lies in `E(q,K)`. The
comparison `u_n^3 <= u_n^q` is exact: `u_n^{3-q} <= 1` for `3 - q >= 0` and `u_n <= 1`.
Program: `the_cubic_orbit_satisfies_the_bound_for_every_q_at_most_three` checks `q` in
`{3, 2, 1, 0, -1}` symbolically; `the_cubic_orbit_stays_positive_and_decreasing`
checks the exact iterates at `K = 1`, `u_0 = 1/4` (a rounded-down dyadic orbit, a rigorous
lower bound); `the_cubic_orbit_rate_beats_every_threshold`
gives the rate `u_n^{-2} >= u_0^{-2} + 2 K n` (K2 Theorem Q) and shows it crosses `1/1000`.
So the *same* orbit serves every `q <= 3`: this is the extremal orbit of Theorem Q used as
the test the task asks for.

**(ii) `q = 1`.** Covered by (i): `K u_n^3 <= K u_n` for `u_n <= 1`. The geometric orbit
`u_n = (1-K)^n u_0` (`0 < K < 1`) is the degenerate case and also has `inf u_n = 0`.

**(iii) `q < 1`.** Covered by (i): for `u_n <= 1`, `u_n^3 <= u_n^q` since `3 > q`. (The direct
model `u_{n+1} = u_n - K u_n^q` reaches `0` in finite time, since `int du/u^q` converges at
`0` for `q < 1`; but the cubic orbit already suffices.)

**(iv) `q > 3`.** Take `u_{n+1} = u_n - K u_n^q` started at `u_0 <= min(1, (1/(2K))^{1/(q-1)})`, so
`K u_n^{q-1} <= 1/2` for all `n` (the sequence is non-increasing; prove by induction:
`u_{n+1} = u_n(1 - K u_n^{q-1})` lies in `[u_n/2, u_n]`). Then `u_n` is non-increasing and
positive, and `|d_n| = K u_n^q`, so the orbit lies in `E(q,K)`. Let `L = lim u_n >= 0`. If
`L > 0`, then for all large `n`, `u_{n+1} - u_n = -K u_n^q <= -K (L/2)^q < 0`, so the partial
sums tend to `-infinity` and `u_n` would become negative — contradiction. Hence `L = 0`.
Program: `the_quartic_step_stays_in_the_upper_half` and
`the_quintic_step_stays_in_the_upper_half` (the induction step for `q = 4, 5`;
symbolically `K u^{q-1} <= 1/2` gives `u/2 <= u - K u^q <= u`) and
`the_higher_power_orbits_stay_positive_and_decreasing`.
The limit step is J-limit, the named `sorry` `the_monotone_decay_has_limit_zero`.

Cases (i) and (iv) cover every real `q`. In each case the constructed orbit lies in `E(q,K)`
and has `inf_n u_n = 0`. So (JC) alone forces no positive uniform margin. []

**Why q = 3 is not special.** The exponent changes only the *rate* at which a margin (if any)
decays, never the possibility of decay. For `q <= 3` one orbit (the extremal cubic) works for
all of them; for `q > 3` the rate slows (`u_n ~ (c n)^{-1/(q-1)}`) but `u_n -> 0` still. So
"raise the exponent" is not a mechanism. This is K2 section 4 ("the exponent only changes the
rate") made exact for all `q`.

## 3. Theorem B: the three mechanisms are exhaustive, and all collapse to a radius bound

The three names from K2 section 6:

* **M-i.** A quantity `J` exactly conserved by the trip map with `u_n >= g(J) > 0` on its
  level sets.
* **M-ii.** A corrected adiabatic invariant whose remainder is summable with total
  `W < u_0` on the admitted set, so `u_n >= u_0 - W > 0`.
* **M-iii.** An a priori bound `R_n <= D < infinity`.

> **Theorem B.** Under the turn sandwich (SW), for a fixed-pair orbit:
> **(a)** a uniform turn margin `u_* > 0` holds **iff** M-iii holds (`R_n` bounded);
> **(b)** M-i implies a uniform margin, hence implies M-iii;
> **(c)** M-ii implies a uniform margin, hence implies M-iii;
> **(d)** the per-trip bound (JC) implies none of M-i, M-ii, M-iii (Theorem A).
> Hence the three mechanisms are exhaustive as routes to a margin **only because each must
> produce a bound on `R_n`**, and the margin is exactly that bound.

*Proof.* **(a)** If `R_n <= D`, then by the lower side of (SW), `u_n >= c B_min/R_n >=
c B_min/D =: u_* > 0`. Conversely, if `u_n >= u_* > 0`, then by the upper side of (SW),
`R_n <= C B_max/u_n <= C B_max/u_* =: D`. Program: `a_radius_bound_gives_a_margin` and
`a_margin_gives_a_radius_bound` (exact rational bounds).

**(b)** M-i gives `u_n >= g(J) > 0`, a uniform margin. By (a) conversely, `R_n <=
C B_max/g(J)`. Program: `a_conserved_floor_bounds_the_radius`.

**(c)** M-ii gives `u_n >= u_0 - W > 0`, a uniform margin. By (a) conversely, `R_n <=
C B_max/(u_0 - W)`. Program: `an_adiabatic_remainder_below_u_zero_bounds_the_radius`.

**(d)** Theorem A exhibits, for each `q, K`, a sequence in `E(q,K)` with `inf u_n = 0`. Such a
sequence has no uniform margin, so by (a) it has `sup R_n = infinity`, contradicting M-iii; and
by (b), (c) it admits neither M-i nor M-ii (each would force a uniform margin). Program:
`the_per_trip_bound_implies_none_of_the_three_mechanisms` (the logical assembly). []

**The collapse.** Parts (b), (c) show M-i and M-ii are *sufficient* conditions that both
*reduce to* M-iii. Part (a) shows M-iii is *equivalent* to the margin. So the mechanism
trichotomy is not three independent mechanisms: it is the statement that **the margin problem
is the radius-bound problem**, and M-i, M-ii are two structural routes to the radius bound
(the other route being a direct estimate). This is the sense in which the listing is
exhaustive — and it is also why no sign-coupling or exponent argument (part (d)) can replace
it. This matches K2 section 6 ("M-iii is the original goal, and a sign-coupling lemma cannot
replace it") and the margin/diameter equivalence of `b4-m1-margin-positive-01`.

## 4. Theorem C: all three mechanisms fail on a real fixed-pair orbit

Take the GMPS large-symbol orbit (J-GMPS, quoted via `b4-m1-margin-negative-05` Corollary 6.1,
which rests on `c2-m1-a3` and GMPS `U`, `LS`): a real planar start, `E < 0`, `NOHIT(d)`, the
same nearest pair `{i,j}` at every turn (M1), with turn radii `R_k >= r_-(omega_k) ->
infinity`, so `sup_n R_n = infinity` and `liminf u_n = 0`.

> **Theorem C.** On this orbit, M-iii fails, and (by Theorem B) M-i and M-ii fail; and
> `liminf_n u_n = 0`.

*Proof.* M-iii is `sup_n R_n < infinity`; here `sup_n R_n = infinity`, so M-iii fails. If M-i
held, part (b) would bound `R_n`, contradiction; so M-i fails. If M-ii held, part (c) would
bound `R_n`, contradiction; so M-ii fails. Finally `liminf u_n = 0` is the upper side of (SW)
along the subsequence `R_n -> infinity`: `u_n <= C B_max/R_n -> 0` while `u_n > 0`. Program:
`all_three_mechanisms_fail_on_an_unbounded_return_orbit` (the logical assembly) and
`an_unbounded_return_orbit_has_liminf_margin_zero`. []

So the negative branch of M1 is realised: a concrete real fixed-pair orbit on which the
per-trip bound (JC) holds, none of M-i/M-ii/M-iii holds, and the margin has `liminf 0`. No
uniform margin exists on it. Conditional on J-sand and J-GMPS; no rational start is decided
(the orbit is real).

## 5. The extremal orbit and the compact phase as tests

The task asks that the extremal orbit of Theorem Q and the compact-phase analysis be used as
**tests, not assumptions**. Two tests.

* **T-Q (the extremal orbit).** The cubic orbit `u_{n+1} = u_n - K u_n^3` (K2 Theorem Q) is a
  member of `E(q,K)` for **every** `q <= 3` (Theorem A(i)). It is the test that the per-trip
  bound, at the real exponent `q = 3` and below, does not pin a margin. It is *not* assumed to
  be realised by the true flow; it only shows that (JC) cannot exclude `inf u_n = 0`.
* **T-compact (the compact phase).** The per-trip drift `d_n` is *created* across the compact
  segment between two excursions (S2, next-launch admission), not on the exterior Kepler arc:
  on the exterior arc the first-order change is a coboundary and the remainder is `O(R^{-6})`
  (K2 section 5.3), so a remainder-only argument would make (JC) look summably small, while
  the actual per-trip loss is a fixed `eta(S) > 0` (`b4-m1-margin-negative-05` section 4). The
  test: **M-ii must control the compact segment, not just the exterior arc.** An "adiabatic
  invariant" proved only for the exterior leg does not discharge M-ii. Program:
  `the_compact_segment_is_where_the_per_trip_drift_is_created` records the split as a model
  statement; the identification itself is J-compact (hand), listed and not used as a premise.

Both tests *support* the negative content and are consistent with the mechanism collapse; they
are not used to prove Theorem A or B.

## 6. What is shown, and what is not

**Shown by hand, arithmetic checked in the program:** Theorem A for every real `q` (cases
`q <= 3` and `q > 3`), the collapse of Theorem B (parts (a)-(d)), and the conditional
Theorem C.

**Named `sorry`s (from the program):**

1. `the_monotone_decay_has_limit_zero` — J-limit: a monotone positive sequence with
   `u_{n+1} = u_n - K u_n^q` has limit `0`. Hand real analysis; chemlean has no limits.
2. `the_turn_sandwich` — J-sand: `c B_min <= u_n R_n <= C B_max` at every far turn, from
   `b4-m1-margin-positive-01` (its own six quoted inputs stand).
3. `gmps_large_symbol_orbit_has_unbounded_returns` — J-GMPS: the GMPS large-symbol real orbit
   has `sup R_n = infinity`; quoted via `b4-m1-margin-negative-05` Corollary 6.1 (GMPS `U`,
   `LS`; the paper was not read).

**Not shown.**

* Any statement about a **rational** start (both the positive and the negative branch). The
  orbit of Theorem C is real.
* A proof of M-i, M-ii, or M-iii for any start — that is the core, open (c1, c2). Theorem B
  says what each must deliver; Theorem C says the negative branch is non-empty.
* The identification of the compact segment as the drift source (J-compact) is hand; it is a
  test, not a premise.

## 7. Checks

~~~sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m1-margin-negative-06-mechanism-dichotomy.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-negative-06-mechanism-dichotomy.chem.py
~~~

Both report: `not finished (22 theorems; resting 7 on sorry, 13 on assumptions)` (the seven
are the three named sorries plus the four assemblies that transitively call them).
`--sorries` lists exactly `the_monotone_decay_has_limit_zero`, `the_turn_sandwich`,
`gmps_large_symbol_orbit_has_unbounded_returns`. No float literal appears. Nothing here
modifies `general_theorem.chem.py`, any other leaf, or chemlean.
