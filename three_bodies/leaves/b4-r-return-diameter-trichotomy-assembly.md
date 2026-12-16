# b4-r-return-diameter-trichotomy-assembly: the bounded-diameter equivalence, the kink case, and the per-start B/O/P trichotomy

Serves nodes R and M0 of `LEAF_B.md`, and the assembly of the per-start trichotomy. Kind:
integration (a theorem, up to named hand joins). Covers residual IDs **r-return-r21** (the
bounded-diameter equivalence and the exclusion of a last outward leg) and **r-return-r27** (the
per-start B/O/P assembly and J-margin). Files: this note and
[`b4-r-return-diameter-trichotomy-assembly.totum.py`](b4-r-return-diameter-trichotomy-assembly.totum.py).

**Status: proved-conditional.** Sections 2, 3, 4, 5 and 6 are shown: the bounded-diameter
equivalence, with the opening leg handled and the kink case proved impossible; the per-start
B/O/P trichotomy, total and exclusive; and J-margin without any H hypothesis. Everything rests
on the hand joins listed below (the vector facts of K3 sections 1 and 2, and the smoothness
convention). Section 7 (classifying a given rational start) is **open** and is the hard core; it
is recorded as one named `sorry`. The program runs and reports: `assembly: ok`; 13 theorems,
resting 2 on `sorry`, 8 on assumptions. `--sorries` lists exactly the two named steps below.
`strict_closed` is **false**: the hand joins are not machine-checked and section 7 is open.

This file **uses no H**. It also does **not** use `c1-a2`: the equivalence is proved directly, so
its dependencies DR and J-peri are removed, not discharged. It **supersedes** the K3 join 3
restriction ("a maximum of R on a pair switch is M2") by proving that maximum impossible beyond
`S1` (section 3).

## Joins made by reading, and sources

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (nodes R, M0, M1, M2, S; the B table; D to Q), `CONTINUE.md` | read |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` (all) | **read in full.** Its sections 1 to 5 are the spine of sections 2 and 4 here; its vector facts (F1, F2, the radial equation) are joins J1 below, not re-derived. Its program was not re-run. |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` (all) | **read in full.** Lemma 3.1 to 3.3 (the strict-nearest-pair exterior estimate) and Theorem 4.1 are section 3 here. |
| `c5-s2tail-B4-trichotomy-with-pair-changes.md` (all) | **read in full.** The `Rmax` form of a turn and the pointwise sandwich (2) are used in sections 3 and 6. |
| `r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member.md` (all) | **read in full.** Theorem S (the sharp turn sandwich) and Corollary E, used as a sharpening in sections 2 and 6. |
| `c2-m1-c4-rescope-node-m1.md` (all) | **read in full.** The per-start statement of M1, joins J-margin and J-cont, is the object of sections 5, 6 and 7. |
| `m0-dichotomy-last-trip.md` (all), `m0-confinement-bound.md` (all) | **read in full.** The trip dichotomy, the opening leg (F4), and the gap bound are sections 4 and 5. |
| `b4-r-return-tail-calculus.md` (all) | **read in full.** The tail calculus on a zero-speed departure; not used as an input here (it is the calculus of the P case, node R). |
| `b4-r-return-no-zeno-turns.totum.py` (docstring only) | **read (docstring).** Its statement "turn times do not accumulate at a finite time" is quoted for section 5's `liminf diam` step; its proof was not read. |
| `general_theorem.totum.py` (`what_goes_on_for_ever_is_one_of_three_kinds`, `what_is_left_is_open`) | read (lines 300 to 346). |
| `ROUND2.md` (g3-s2, g4-ledger, g5-p2, g6-r rows), `CORE-c5-s2tail.md` (all) | read |
| GMPS (arXiv 2207.14351), Zhao (CPAM), Fejoz 2002, Herman (ICM 1998), Chazy, Sitnikov, Alekseev | **quoted, not read.** Named only where the open items live (section 7). Nothing here rests on them. |
| Textbook mechanics (Jacobi coordinates, Cauchy-Schwarz, Rolle, Taylor) | **quoted, not read in a text.** Derived or recalled below; held as joins J1 and J2. |

Joins that no program checks (the named `sorry`s and the reading joins):

1. **J1. The vector facts of a turn.** The Jacobi split of the energy (`E = E_pair + (f/2)|Y'|^2 -
   m_k(m_i/d_i + m_j/d_j)`, so `u = m_k(m_i/d_i + m_j/d_j) - (f/2)|Y'|^2`); the distance bounds
   `R - r <= d_i, d_j <= R + r` for `R > r`; and the radial equation `f R'' = f h^2/R^3 + Yhat.F_k`
   at a turn, giving `(f/2)|Y'|^2 <= B_k R/(2(R-r)^2)`. Hand, K3 sections 1 and 2; also B4
   sections 3 and 5. Named `sorry` `the_vector_facts_of_a_turn`.
2. **J2. The smoothness convention.** An interior maximum of a `C^2` function has `R' = 0`,
   `R'' <= 0`. Under NOHIT the motion is analytic, so `R` for a fixed pair is smooth wherever
   `R > 0`. Hand real analysis, named in the same `sorry`.
3. **J3. The far set.** `F = {t : some nearest pair has R > S}` is open, the nearest pair is locally
   constant on it (hence constant on a component), and a bounded component begins and ends at
   `R = S`. Continuity of the gaps together with the strict inequality (B); hand, B5 Lemmas 3.1
   and 3.2. Used only in sections 3 and 5.
4. **J4. The definitions.** `u`, `turn`, `trip`, `RETURN`, `diam`, `B`, `B_min`, `B_max`, and `S1`
   are as `LEAF_B.md` and K3 state them. Read, not re-derived.
5. **J5. Continuation (J-cont).** A solution kept in a compact collision-free set with gaps at least
   `d` exists for all `t >= 0` and the flow is continuous there. Used only in section 6 (J-margin);
   textbook, the join `J-cont` of c2-m1-c4.
6. **J6. No Zeno turns (J-nozeno).** Turn times do not accumulate at a finite time (analyticity,
   `b4-r-return-no-zeno-turns`). Used only in section 5 for the `liminf diam` step; quoted, its
   proof not read here.

No float run is used. Nothing rests on a source that was not read.

## 0. Setting and the exact statement

`G = 1`. Masses `m_1, m_2, m_3 > 0`. Centre-of-mass frame. `E = -e < 0`. **NOHIT(d):** every pair
distance is `>= d > 0` for all `t >= 0`, so the motion is global and smooth. `P = m_1 m_2 + m_1 m_3
+ m_2 m_3`, `S1 = 8 P/e`.

For a time `t`: let `{i,j}` be a nearest pair (smallest gap `g = r_ij`), `k` the third body, `c_ij`
the mass-weighted pair centre, `R = |x_k - c_ij|`, `u = E_pair(i,j) - E`,
and `B_k = m_k (m_i + m_j)`, with `B_min <= B_k <= B_max` over the three choices of `k`.

**Turn (K3).** A time with `R >= S1`, `R'(t) = 0`, `R''(t) <= 0` for the pair. Write `R_n`, `u_n`.
**Turn (B4, pair changes allowed).** A time with `Rmax(t) > S = max(S1, 6 b0, 2 b0/delta)` that is a
local maximum of `Rmax = max_k R_k`, `b0 = P/e`. Both conventions agree at a far turn (B4 section 3).

**Trip.** A maximal interval of `U = {t : R(t) > S1}` (m0-dichotomy). **RETURN** is: no trip is
unbounded above (equivalently, every trip is bounded, and by m0-dichotomy F2, F4 every trip but
the opening leg ends in a turn). **diam** is the largest of the three gaps.

> **Lemma (assembly).** Assume `E < 0`, NOHIT(d), masses positive. Then:
>
> **(1) Bounded-diameter equivalence.** `sup_t diam(t) < infinity` if and only if RETURN and
> `inf_n u_n > 0`.
> **(2) Kink case.** Beyond `S1` the nearest pair is strict and locally constant; no maximum of `R`
> sits on a switch of the nearest pair. So the equivalence needs no M2 hypothesis, and under a
> no-pair-change hypothesis the kink case is vacuous.
> **(3) Per-start trichotomy.** Exactly one of B, O, P holds for the orbit, where B is `sup diam <
> infinity`, O is `RETURN and inf_n u_n = 0`, and P is `not RETURN`. B is the bounded case.

Restated with the limit description (`LEAF_B.md`): B `= limsup diam < inf`; O `= limsup diam = inf
and liminf diam < inf`; P `= liminf diam = inf`.

## 1. Pointwise inputs

All four hold at every time, or at every turn, with no history and no pair label.

**(A) Gap bound.** `g <= P/e` at every time. `E = T - U = -e` with `T >= 0` gives `U >= e`; each of
the three potential terms is at most `m_a m_b / g`, so `U <= P/g`; hence `g e <= P`. (`m0-confinement-bound`
(a); K3 (F3).)

**(B) Strict-nearest-pair exterior estimate.** Let `R > S >= 8 P/e` at a time. By (A), `r = g <=
P/e <= R/8`, so the other two gaps are at least `R - r >= 7R/8 > r`. Thus the nearest pair is
strict, and by continuity of the gaps it stays strict nearby: it is locally constant in time.
(B5 Lemma 3.1.) Program: `a_far_time_has_a_strict_nearest_pair`.

**(C) Pointwise turn sandwich.** At a turn, J1 gives `u = pot - T_out` with `pot = m_k(m_i/d_i +
m_j/d_j)` and `T_out = (f/2)|Y'|^2`. The distances give `pot >= m_k M_p/(R + r) = B_k/(R + r) >=
8 B_k/(9R)` (from `d_i, d_j <= R + r <= 9R/8`), and the radial equation gives `T_out <= B_k R/(2(R -
r)^2) <= 32 B_k/(49R)` (from `R - r >= 7R/8`). Hence

    104 B_k / (441 R) <= u <= B_k / (R - r).                             (3)

The constant is `8/9 - 32/49 = 104/441 = 0.2358...`. (K3 section 3; B4 section 5, with `2/21` in
place of `104/441` and `b0` in place of `r`.) Program: `the_pointwise_turn_sandwich`,
`the_turn_sandwich_constant_is_what_the_md_says`. The sharpened K6 Theorem S gives `0.484 B/R <= u
<= 1.006 B/R` under `R >= 8r` and `R'' <= 0`; either constant serves below. Both sides are pointwise
in the turn state: no gate, no switch, no carried error (B3 in B5).

## 2. The bounded-diameter equivalence (direction =>)

Assume `sup_t diam(t) = D_max < infinity`. Then every turn has `R_n <= D_max`, so by (3),
`u_n >= 104 B_k/(441 R_n) >= 104 B_min/(441 D_max) =: u* > 0`. So `inf_n u_n >= u* > 0`.

RETURN: a trip that is unbounded above has `R -> infinity` on it, so `diam -> infinity`, contradicting
`D_max < infinity`. Hence no trip is unbounded, i.e. RETURN. This is direction (=>). (K3 section 3,
Claim A and section 5; B5 Theorem 4.1(a).) Programs: `a_diameter_bound_gives_the_common_margin`,
`a_far_time_has_a_strict_nearest_pair`.

The pair-change case is included: (3) is pointwise, so it holds whatever pair is nearest at the turn
(B5 section 2, fact B3).

## 3. The kink case at a pair switch (proved impossible)

K3 join 3 left out a maximum of `R` that sits on a change of the nearest pair (a kink), calling it
M2. By (B) that cannot happen beyond `S1`. Precisely:

**Lemma 3.1.** The far set `F = {t : some nearest pair has R > S}` is open, the nearest pair is
constant on each component (an interval) of `F`, and on a component `R` is smooth. If `(a,b)` is a
component with `a > 0` then `R(a) = S`; the same for `b < infinity`. (B5 Lemmas 3.1 and 3.2.)

**Lemma 3.2.** If the maximum of `R` on `[s_1, s_2]` (both ends in one component or its boundary,
with `R(0)` at `t = 0`) exceeds `max(R(s_1), R(s_2))`, it is attained at an interior time, which is a
far turn. (B5 Lemma 3.3, using J2.)

So a maximum of `R` beyond `S1` is always a smooth turn of the fixed nearest pair, never a switch.
Under the stated hypothesis "no pair change" this is vacuous a fortiori: with a fixed nearest pair
there is no switch to sit on. Hence the equivalence of section 2, and its converse below, need no M2
hypothesis. Program: `a_far_time_has_a_strict_nearest_pair` (the strict inequality `7R/8 > r`).

## 4. The equivalence (direction <=), and the opening leg

Assume RETURN and `inf_n u_n >= u* > 0`. Take a far trip. It is bounded above (RETURN). By
m0-dichotomy F2 it ends at `R = S1` if its right end is positive; by F4 the only bounded trip with no
turn starts at `t = 0` with `R(0) > S1` and `R'(0) < 0`. On every other far trip there is a turn,
with, by (3) upper side and (A),

    R_n <= r_n + B_k/u_n <= P/e + B_max/u*.                              (4)

Programs: `a_common_margin_bounds_every_turn_radius`, `a_radius_bound_gives_a_diameter_bound`.

**Opening leg.** `R'' <= -K/(2R^2) < 0` on the opening leg (J1 of `m0-dichotomy-last-trip`, from
`fact_what_is_left`), so `R` is concave and `R(t) <= R(0)` on it. Its absence of a turn does not
break RETURN (RETURN counts it as the one trip with no turn), and it is covered by the constant
`R(0)`. Program: `the_opening_leg_is_covered_by_the_radius_constant`.

**Diameter bound.** Off the far trips `R <= S1`; on them `R <= P/e + B_max/u*` or `R <= R(0)`. So with

    S = max( S1, R(0), P/e + B_max/u* ),

`R <= S` at all times. For the nearest pair at any time, `d_ij = g <= P/e` by (A) and, by the
triangle inequality, `d_ik, d_jk <= R + g <= S + P/e`. So `diam <= S + P/e < infinity`. This is
direction (<=). (K3 section 4; B5 Theorem 4.1(c).) Programs: `a_radius_bound_gives_a_diameter_bound`,
`the_opening_leg_is_covered_by_the_radius_constant`.

**Remark (why per-prefix bounds are not enough).** If the diameter on `[0,T]` is only known per
prefix, (4) is per-trip and gives `u_n > 0` for each `n` and nothing more; only a bound uniform in the
prefix gives `u*`. H, as the task states it, is exactly the uniform bound, and is the one hypothesis
that makes the equivalence useful (K3 section 5). H is not used here: the equivalence itself is
stated with the diameter bound as an explicit hypothesis.

## 5. The per-start B/O/P trichotomy

Let `diam(t)` be the largest gap, and watch `limsup diam` and `liminf diam` in `[0, infinity]`, with
`liminf <= limsup`. The four patterns that respect the order are `(finite, finite)`, `(infinite,
finite)`, `(infinite, infinite)`. Define

* **B:** `limsup diam < infinity`.
* **O:** `limsup diam = infinity` and `liminf diam < infinity`.
* **P:** `liminf diam = infinity`.

Exactly one holds for each orbit; the split is pure order logic (checked on the three patterns).
(B4 Proposition B4'; m0-dichotomy section 3; `LEAF_B.md` Q.)

Now identify the two descriptions.

* **P `<=>` not RETURN.** If `liminf diam = infinity` then eventually `R > S1` for the nearest pair
  and `R' > 0` on the last trip (m0-dichotomy F3), a final outward leg: not RETURN. Conversely a
  final outward leg is a trip unbounded above, `diam -> infinity`, so `liminf diam = infinity`.
  (m0-dichotomy F3, F4.)
* **B `<=>` RETURN and `inf_n u_n > 0`.** This is section 2 and section 4.
* **O `<=>` RETURN and `inf_n u_n = 0`.** If RETURN holds and the diameter is unbounded (not B), then
  there are infinitely many turns with `R_n -> infinity` (the unbounded trip case is excluded), so by
  (3) upper side `u_n <= B_max/(R_n - P/e) -> 0`, giving `inf_n u_n = 0`. That `liminf diam <
  infinity` (O, not P) holds in this case is m0-dichotomy section 3's remark: turn times do not
  accumulate (J6), and at each re-entry `R <= S1`, so `R <= S1 + P/e` infinitely often; hence
  `liminf diam <= S1 + P/e < infinity`. Conversely `inf_n u_n = 0` with RETURN forces unbounded
  diameters by section 4, so `limsup diam = infinity`, i.e. O.

Programs: `the_b_o_p_partition_is_total_and_exclusive`,
`return_and_margin_matches_bounded_diameter`. The trichotomy is total and exclusive; it is the same
split as `what_goes_on_for_ever_is_one_of_three_kinds` in `general_theorem.totum.py`, restricted to
`E < 0`, NOHIT and no positive-speed escape.

## 6. J-margin without the misnamed H hypothesis

c2-m1-c4 states its J-margin join as: *under NOHIT(d) and `E < 0`, a bound on the diameter over a set
gives one lower bound on `u` at every turn of every orbit in it (K3, K6 Corollary E)*, and notes
sorrowfully that "K3 is itself conditional on H and RETURN". The H dependency is spurious. Proved
here:

**Lemma 6.1.** Let `J` be a compact set of states in the centre-of-mass frame, forward invariant under
the flow, with all three gaps `>= d` on `J`. Let `D(J)` be the supremum over states of `J` of the
diameter. Then `D(J) < infinity`, and every turn of every orbit in `J` has

    u >= 104 B_min / (441 D(J)) > 0.

Proof. `J` is compact and the diameter is a continuous function of the state (it is a max of three
continuous gaps), so `D(J) < infinity`. Every turn of every orbit in `J` is a state in `J` (the orbit
lies in `J`, being forward invariant), so its `R <= D(J)`; apply (3) lower side. No H appears: the
diameter bound is supplied by compactness. No RETURN appears either, because direction (=>) of section
2 uses only the diameter bound. `QED`

Program: `on_a_compact_set_the_diameter_bound_is_free`. J-cont (join J5) is used to say the flow is
defined and continuous on `J`, so `J` really is forward invariant and orbits really run there.

This discharges c2-m1-c4's join J-margin (its open point 4: "I did not check that K3's safe-prefix
hypothesis holds uniformly over J"). The safe-prefix hypothesis is only a uniform diameter bound, and
on a compact `J` that is free. So J-margin holds with the corrected hypothesis "`J` compact, forward
invariant, gaps `>= d`", and **not** with H.

## 7. Classifying a rational start (open; the hard core)

Sections 2 to 5 turn the decision for a start into a search for one of three finite objects. None is
known to exist, and no rational start is decided.

* **A B certificate.** A compact forward-invariant `J` containing the start, with gaps `>= d`. Then
  Lemma 6.1 gives the common margin and section 4 gives the diameter bound: the start is B.
  c2-m1-c4 Theorem 3 (conditional on GMPS) shows that **no** certificate of B that is open in the
  start can exist near the GMPS set `X`, for unequal inner masses; and its Theorem 2c shows that an
  open B certificate anywhere would produce an open set of non-wandering points (Herman-local,
  quoted). So B needs a **non-open, per-start** certificate. Whether a rational start has one is
  open.
* **An exact O witness.** O1 to O3: infinitely many safe returns, a subsequence of peaks exceeding
  every bound, and validated pair changes. `CORE-c5-s2tail` finds no rational start of kind O; the
  real-start evidence (A2) is conditional on GMPS and unread parts of the paper.
* **An exact P witness.** P1 to P3: locate the last outward leg, certify equality at the escape
  threshold, and certify clearance of the remaining binary. `CORE-c3-p2` shows no open (interval)
  test can accept a P start, and the existence of a rational P start is open.

This is T3 of `LEAF_B.md` and the hard core c2/c3/c4/c5. It is the single named `sorry`
`rational_starts_are_classified_by_a_certificate_or_witness`, and it is not made smaller here. The
assembly reduces it to "exhibit one of the three finite objects for the given start" — a certificate
class question, not a routing question — and shows that the routing itself (sections 2 to 5) is
complete and exclusive. No rational start is decided either way.

**Correction carried.** c2-m1-c4's open point 4 and its join J-margin are superseded by Lemma 6.1.

## 8. Interface to H (left to the H fleet)

H is neither used nor renamed. Its exact interface to this lemma, recorded for the separate H fleet:
H, as the task states it, supplies a family of starts and a number `D_max` with `sup_t diam <= D_max`
on the family. Given that, direction (=>) of section 2 gives the two outputs H is meant to feed:

* the margin `u* = 104 B_min/(441 D_max) > 0` at every far turn (the M1.MARGIN_COMMON value), and
* RETURN on the family (an unbounded trip would exceed `D_max`).

Conversely Lemma 6.1 shows that on a compact forward-invariant `J` the diameter bound is free, so H
is not the only source of the margin. No obligation of this lemma is left open by leaving H to the H
fleet; the only open item is section 7.

## 9. What the program checks, and its sorries

`uv run totum three_bodies/leaves/b4-r-return-diameter-trichotomy-assembly.totum.py` prints

    assembly: ok
    three_bodies/leaves/b4-r-return-diameter-trichotomy-assembly.totum.py: not finished (13 theorems; resting 2 on sorry, 8 on assumptions)

It checks, exactly: the turn-sandwich constant `8/9 - 32/49 = 104/441 > 0`; the pointwise sandwich
`104 B/(441 R) <= u <= B/(R - r)`; the strict-nearest-pair inequality (`R >= 8r` gives the other gaps
`>= 7R/8 > r`); both directions of the bounded-diameter equivalence with the opening-leg constant; the
J-margin step from a compact diameter bound; and the totality and exclusivity of the B/O/P partition
on the three order patterns, plus its agreement with `RETURN and margin`.

`--sorries` on the program lists exactly two steps, both stated and both used above:

* `the_vector_facts_of_a_turn` — J1 and J2 (the Jacobi split, the distance bounds, the radial
  equation at a turn, and "an interior maximum of `R` is a turn"). Hand, K3 sections 1 and 2, B4
  sections 3 and 5. No program checks a vector or a derivative.
* `rational_starts_are_classified_by_a_certificate_or_witness` — T3, open, section 7.

## 10. Summary

* **Proved-conditional (on joins J1 to J6):** the bounded-diameter equivalence
  `sup diam < infinity <=> RETURN and inf_n u_n > 0`, with the opening leg handled (section 4) and the
  kink case proved impossible (section 3); the per-start B/O/P trichotomy, total and exclusive
  (section 5); and J-margin without H (Lemma 6.1).
* **Removed as dependencies:** H (not used; interface recorded in section 8) and `c1-a2`'s DR and
  J-peri (the direct proof uses neither).
* **Superseded:** K3 join 3 (the kink case is closed beyond `S1`); c2-m1-c4 join J-margin and open
  point 4 (replaced by Lemma 6.1).
* **Open:** the classification of a given rational start by an actual B certificate or exact O/P
  witness (section 7). No rational start is decided.
* **Residual IDs covered:** r-return-r21 (the equivalence and the no-return exclusion), r-return-r27
  (the per-start assembly and J-margin).
