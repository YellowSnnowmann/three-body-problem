# b4-r-return-bounded-diameter-equivalence: the two directions need different inputs

Serves nodes R and M0 of [LEAF_B.md](../../LEAF_B.md). Residual `r-return-r21` (the
bounded-diameter equivalence and the exclusion of a last outward leg). Kind: integration.
Program: [b4-r-return-bounded-diameter-equivalence.chem.py](b4-r-return-bounded-diameter-equivalence.chem.py)
(`uv run chemlean` prints `b4-r-return-bounded-diameter-equivalence: ok`; 25 theorems, resting 7 on
`sorry`, 19 on assumptions).

**Status: proved-conditional, `strict_closed = false`.** Both directions of the equivalence are
shown. The new content of this version is that the two directions are separated by their inputs:

* **Direction `<=`** (RETURN + margin `=>` bounded diameter) — the direction the tree needs — needs
  **no kinetic-energy input** (in particular no (K)). Its only non-arithmetic input is one analytic
  fact, (T): a bounded far trip attains its maximum at a time with `R' = 0`. The margin input is the
  **upper** sandwich `u <= B_k/(R - r)`, which is arithmetic (the Jacobi split plus the distance
  bounds); the other input, the gap bound (A) `g <= P/e`, is the energy identity.
* **Direction `=>`** (bounded diameter `=>` RETURN + margin) needs the **deep-turn kinetic bound**
  (K): at a deep turn the far body's motion about the pair is at most `B_k/(4 R)`. (K) is the repo's
  C1b, a **global** bound (the far body's spin is bounded, so `spin^2 <= G M R/2` at the size
  threshold); it is **not** arithmetic and **not** the local radial equation, which gives only the
  weaker `B_k R/(2(R - r)^2) <= 32 B_k/(49 R)`.

The earlier treatment of `r-return-r21` (this file's previous draft, and
[b4-r-return-diameter-trichotomy-assembly](b4-r-return-diameter-trichotomy-assembly.md) sections 1
to 4) bundled the Jacobi split, the distance bounds and the radial equation into one join (J1) and
used that bundle in **both** directions. That over-attributed: the kinetic bound (K) is used by
direction `=>` only, and (K) is not the radial equation at all (the radial equation gives the weaker
`32 B_k/(49 R)`, which is what the assembly actually used). This file corrects it (section 4) and
records the obstruction that makes (K) necessary (section 6). It supersedes the assembly and this
file's previous draft on `r-return-r21`; it does not edit them.

`strict_closed = false` because (K) and (T) are hand steps no program checks, RETURN is open for
rational starts, and the c1-a2 compact-phase clause is deferred (section 7).

## Sources, and read status

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (nodes R, M0, S, M; the B table; "R and M together are bounded diameter"), `CONTINUE.md` | read in full |
| `three_bodies/leaves/README.md` (status words, table A), `three_bodies/leaves/ROUND2.md` (g4-ledger rows) | read |
| `three_bodies/leaves/B-NONH-AUDIT.md` section 5 (the r-return residual index) | read |
| [r2-g4-ledger-K3-margin-from-diameter-bound](r2-g4-ledger-K3-margin-from-diameter-bound.md) | **read in full.** Sections 1 to 5 are the spine; its `.chem.py` was not re-run |
| [b4-r-return-diameter-trichotomy-assembly](b4-r-return-diameter-trichotomy-assembly.md) | **read in full.** The prior work on `r-return-r21`; superseded where this file differs |
| [b4-r-return-trichotomy-routing](b4-r-return-trichotomy-routing.md) | header read; covers `r-return-r27`, disjoint from this residual |
| [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md) | **read in full.** The trip dichotomy F1 to F4, the opening leg, and join J3 (Rolle) = (T) |
| [c1-a2-uniform-margin-iff-bounded-with-strict-floor](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md) | read (header, joins, sections 5 and 6). Its clause (i-c) is section 7 here |
| `what_staying_rests_on.chem.py` (`at_a_turn_the_pair_keeps_back`) | **read.** States the deep-turn margin as a hypothesis; the same (K) as here |
| `leaves_a_and_c.chem.py` (`a_far_body_has_little_motion_at_a_turn`) | **read.** The repo's accepted form of (K), given `far * pull >= 2 * spin^2` |
| `fact_what_is_left.chem.py` (the `R''` bounds, `a_far_body_goes_out_or_turns_back`) | read around lines 330 to 530. The radial equation is a `given` there too |
| `joins_vectors.chem.py` | read. The model for checking vector identities in the components |
| chemlean `docs/specs/language.md`, `every-case.md`, `cases.md`, `src/chemlean/turns.py` | read. `turns.py` is about roots of unity, not turning points |
| `m0-confinement-bound.md`, `c1-a3-failure-set-is-O-P-or-tangency.md`, `c2-m1-c4-rescope-node-m1.md` | **quoted through the assembly and c1-a2, not read here.** Nothing rests on them |
| GMPS, Chazy, McGehee, Marchal-Saari, Herman, KAM, Pila-Wilkie | **quoted, not read.** Named only where an open item lives (sections 6, 7). Nothing here rests on them |
| Textbook mechanics: Jacobi coordinates, Cauchy-Schwarz, triangle inequality, Rolle, Fermat | recalled / derived here. Held as joins (K), (T) |

No float run is used.

The two hand joins of the equivalence are (K) and (T); the rest is checked algebra or a definition:

1. **(K) the deep-turn kinetic bound.** At a turn with `R >= S1`, `T_Y = (f/2)|Y'|^2 <= B_k/(4 R)`,
   equivalently `spin^2 <= G M R/2`. The repo proves this as C1b
   (`leaves_a_and_c.a_far_body_has_little_motion_at_a_turn`) from the global spin bound
   (`fact_what_is_left.the_spin_of_the_far_body_is_bounded`: `j^2 <= jm^2`) together with the size
   threshold `R >= S1 >= 2 jm^2/(G M)`. It is a **global** (energy and angular momentum) input,
   **not** the local radial equation. The radial equation `R'' = j^2/R^3 - g` at a turn (`R'' <= 0`)
   gives only the weaker `T_Y <= B_k R/(2(R - r)^2) <= 32 B_k/(49 R)` — the bound the superseded
   assembly used, with constant `104/441`. Named `sorry` `the_deep_turn_kinetic_bound`. **Used by
   direction `=>` only.**
2. **(T) the trip maximum is a turn.** A bounded far trip `(a, b)` has `R(a) = R(b) = S1 < R` inside;
   `R` is continuous, so its maximum on the closure is attained, it is interior, and Fermat gives
   `R' = 0` there. Extreme value theorem and Fermat; the same join as m0-dichotomy J3 (Rolle).
   Named `sorry` `the_maximum_of_a_bounded_far_trip_is_a_turn`. **Used by direction `<=` only.**
3. **J-dist (checked).** `R - r <= d_i, d_j <= R + r` for `R > r`. The pair centre lies on the
   segment `[x_i, x_j]`, so each end is `Y +- w` with `|w| <= r`; the triangle inequality in the
   components (Lagrange identity, then the square comparison) gives `(R - r)^2 <= |Y - w|^2 <=
   (R + r)^2`, which with `|Y - w| >= 0` is the stated bound. F2 of K3. Program
   `the_pair_end_sits_between_R_minus_r_and_R_plus_r`. It is checked, not a hand join.
4. **J-def.** `u`, `turn`, `trip`, `RETURN`, `diam`, `B_k`, `B_min`, `B_max`, `S1` as K3 and
   `LEAF_B.md` state them. `RETURN` is read as **no trip is unbounded above** (no final outward
   leg), the opening leg counted as an exception; section 5 shows why the literal "every trip ends
   in a turn" must carry that exception.
5. **J-strict.** At a far time `R > S1` the nearest pair is strict, so `R` is continuous and the
   trip boundaries have `R = S1`. The program checks the inequality `R >= 8 r` that makes the pair
   strict; the continuity is hand (B5 Lemma 3.1).

## 0. Setting and the exact statement

`G = 1`. Masses `m_1, m_2, m_3 > 0`, centre-of-mass frame, `E = -e < 0`. **NOHIT(d):** every pair
distance is `>= d > 0` for all `t >= 0`, so the motion is global and smooth. `P = m_1 m_2 + m_1 m_3
+ m_2 m_3`, `S1 = 8 P/e`.

At a time `t`: `{i,j}` is a nearest pair (smallest gap `g = r_ij`), `k` the third body, `c_ij` the
mass-weighted pair centre, `Y = x_k - c_ij`, `R = |Y|`, `u = E_pair(i,j) - E`, and `B_k = m_k (m_i
+ m_j)`, with `B_min <= B_k <= B_max` over the three choices of `k`.

**Turn (K3).** A time with `R >= S1`, `R'(t) = 0`, `R''(t) <= 0` for the pair. Write `R_n`, `u_n`.
**Trip.** A maximal interval of `{t : R(t) > S1}` (m0-dichotomy). **`RETURN`**: no trip is unbounded
above. **`diam(t)`** is the largest of the three gaps.

> **Lemma (the bounded-diameter equivalence).** Assume `E < 0`, NOHIT(d), masses positive. Then
>
>     sup_t diam(t) < infinity   <=>   ( RETURN  and  inf_n u_n > 0 ).

No pair-change hypothesis is needed: every estimate below is pointwise in whatever pair is nearest
(section 5). The equivalence is *conditional on RETURN* read right to left: it does not prove
RETURN for any start. Node R is exactly "RETURN holds for the given rational start" and stays open.

## 1. The arithmetic core (program-checked)

**(J) The Jacobi split.** With the common centre at rest, `sum_a m_a |v_a|^2 = n|q'|^2 + f|Y'|^2`,
where `q = x_j - x_i`, `n = m_i m_j/M_p`, `f = m_k M_p/M`, `M_p = m_i + m_j`, `M = m_i + m_j + m_k`.
So `T = (n/2)|q'|^2 + (f/2)|Y'|^2 = T_pair + T_Y`. Program `the_jacobi_split_of_the_motion`
(a polynomial identity in the components, no calculus).

**(U) The energy split.** `E = E_pair + T_Y - pot` with `E_pair = T_pair - U_pair` and
`pot = m_k(m_i/d_i + m_j/d_j)`, so

    u = E_pair - E = pot - T_Y,      hence  u <= pot.                              (1)

Program `the_energy_split_gives_the_margin`. A second form, `u = e - U_pair + T_pair` (with
`e = -E`), is program `the_margin_is_the_escape_energy_less_the_pair_binding_plus_its_motion`.

**(A) Gap bound.** `g <= P/e` at every time: `E = T - U = -e` with `T >= 0` gives `U >= e`; each
potential term is at most `m_a m_b/g`, so `U <= P/g`; hence `g e <= P`. (m0-confinement-bound (a);
K3 (F3).) The program takes `g e <= P` as a `given`.

**(B) `R <= diameter`.** The mass-weighted pair centre is a convex combination of `x_i, x_j`, so
`|x_k - c| <= max(d_ik, d_jk) <= diam`. Hand convexity; m0-confinement-bound step 3.

**(C) Strict nearest pair beyond `S1`.** If `R >= S >= 8P/e` then `r = g <= P/e <= R/8`, so the other
two gaps are at least `R - r >= 7R/8 > r`: the nearest pair is strict, hence locally constant in
time. Program `the_distance_bounds_beyond_a_strict_nearest_pair` (the inequality `7R/8 > r`).

**(D) The upper sandwich, at every far time.** By (1), `u <= pot = m_k(m_i/d_i + m_j/d_j) <=
m_k(m_i + m_j)/(R - r) = B_k/(R - r)`, using `d_i, d_j >= R - r` (checked in J-dist). This needs
**no turn and no radial equation**: only (1) and the checked distance bounds. Program
`the_upper_sandwich_holds_at_every_far_time`.

**(E) The lower turn sandwich, from (K).** At a deep turn `R >= 8r` and `d_i, d_j <= R + r <= 9R/8`,
so `pot >= B_k/(R + r) >= 8B_k/(9R)`. With (K), `T_Y <= B_k/(4R)`, so

    u = pot - T_Y >= (8/9 - 1/4) B_k/R = 23 B_k/(36 R) > 0.                        (2)

Program `the_lower_turn_sandwich_from_the_deep_turn_bound` and
`the_turn_sandwich_constant_is_positive`. The only non-arithmetic input is (K).

## 2. Direction `<=`: RETURN and a margin give a diameter bound (no kinetic input)

Assume RETURN and `inf_n u_n >= u* > 0`. Take any trip.

**Bounded trips with a turn.** By RETURN every trip is bounded. By (T) a bounded far trip attains
its maximum at a turn; at that turn, by the upper sandwich (D) and (A),

    u* <= u_n <= B_k/(R_n - r_n) <= B_max/(R_n - r_n),
    so   R_n <= r_n + B_max/u* <= P/e + B_max/u*.                                  (3)

Program `a_common_margin_bounds_every_turn_radius`. **No (K) appears here.**

**The opening leg.** On the opening leg `R <= max(R(0), C)` with `C = P/e + B_max/u*`: any interior
maximum exceeding `R(0)` is a turn and obeys (3), and otherwise the maximum is `R(0)` (section 5).
No concavity is needed, only (T). Programs
`an_opening_leg_point_below_the_start_radius_is_below_S` and
`an_opening_leg_peak_at_a_turn_is_below_S`.

**Off the trips.** If `t` is not in a trip then `R(t) <= S1`.

So with `S = max(S1, R(0), P/e + B_max/u*)`, `R(t) <= S` at all times. For the nearest pair at any
time, `d_ij = g <= P/e` by (A) and, by the triangle inequality, `d_ik, d_jk <= R + g`; hence

    diam(t) <= S + P/e < infinity      for all t >= 0.

Program `a_radius_bound_gives_a_diameter_bound`. **Direction `<=` uses only the checked algebra
(J), (U), the distance bounds, (A), plus the one analytic join (T). No (K), no DR, no J-peri, no H.**

## 3. Direction `=>`: a diameter bound gives RETURN and a margin (needs (K))

Assume `sup_t diam(t) = D_max < infinity`.

**Margin.** Every turn has `R_n <= diam(t_n) <= D_max` by (B). By the lower turn sandwich (2) and
`B_k >= B_min`,

    u_n >= 23 B_k/(36 R_n) >= 23 B_min/(36 D_max) =: u* > 0      for every turn n.

Program `a_diameter_bound_gives_the_common_margin`. **This is the only step that uses (K).**

**RETURN.** If a trip were unbounded above, m0-dichotomy F3 gives `R -> infinity` on it, hence
`diam >= R -> infinity`, contradicting `D_max < infinity`. So no trip is unbounded: RETURN holds.

This is direction `=>`. The pair-change case is included: (2) is pointwise in whatever pair is
nearest at the turn. Program
`direction_forward_a_diameter_bound_gives_return_and_a_margin`.

## 4. The correction to the earlier attribution

The earlier draft of this file and the assembly both listed one join J1 = "the Jacobi split, the
distance bounds, and the radial equation", and used J1 in **both** directions. Only the first two
parts are used by direction `<=`; the kinetic bound (K) — which the assembly replaced by the weaker
radial-equation bound `32 B_k/(49 R)`, and which the repo proves from the global spin bound, not the
radial equation — is used by direction `=>` alone. The
program makes this explicit: `direction_backward_return_and_a_margin_give_a_diameter_bound` calls
(T) and the upper sandwich (D) but not (K); `direction_forward_...` calls (K). The task text's claim
that "K3's A/B directions need DR and J-peri" was already corrected in the assembly section 6; the
same correction holds here, and the kinetic bound (K) joins them as a direction-`=>`-only input.

## 5. The kink case, the opening leg, and the definitions

**Kink case (M2).** K3 defines a turn only at a smooth local maximum of `R` for a fixed pair, and
leaves out a maximum of `R` that sits on a change of the nearest pair. By (C) the nearest pair is
strict at every time with `R > S1`, so it is locally constant and a maximum of `R` beyond `S1` is a
smooth far turn, never a kink. So the equivalence needs no M2 hypothesis, and "no pair change" is a
convenience, not a need.

**Opening leg.** A **trip** is a maximal interval where `R > S1`; the **opening leg** is the trip
starting at `t = 0` when `R(0) > S1`. A bounded trip with left end `a > 0` has `R(a) = R(b) = S1`
and `R > S1` inside, so its maximum is interior and, by (T), a turn: it ends in a turn. The opening
leg may have no turn (if `R` is decreasing from the start) and is then covered by `R(0)`. So "every
trip ends in a turn" is false for a bounded opening leg; `RETURN` must mean **no trip is unbounded
above**, agreeing with K3, the assembly and `LEAF_B.md`'s "exclude a last outward leg".

## 6. The obstruction: why (K) is necessary for direction `=>`

Direction `=>` is not a consequence of the arithmetic givens. Program
`the_arithmetic_givens_do_not_force_a_margin` exhibits, for **every** `eps` in `(0, 1)`, a far-turn
state meeting every arithmetic given with margin `u = eps`:

    P = 9/8, e = 9 (so S1 = 8P/e = 1 and P/e = 1/8), R = D_max = 1, r = g = 1/8,
    B = 1, B_min = 5/8, B_max = 1, pot = 1, T_Y = 1 - eps,  u = pot - T_Y = eps.

The state is **realisable**: with `m_1 = m_2 = 1/sqrt 8` and `m_3 = sqrt 2`, `P = m_1 m_2 + m_3(m_1 +
m_2) = 1/8 + 1 = 9/8`, `B_3 = 1`, `B_1 = B_2 = 5/8`, so `B_min = 5/8 <= B = B_max = 1` and
`P - B = m_1 m_2 = 1/8 > 0` (always `P > B_k`, since `P - B_k = m_i m_j > 0`). Every arithmetic given
holds: `R >= 8r` and `R >= S1` and `r <= P/e` (all equalities), the distance bounds give `B/(R + r) =
8/9 <= pot = 1 <= 8/7 = B/(R - r)`, `R <= D_max`, `g e = 9/8 <= P = 9/8`. Yet `u = eps` can be as
small as we like. Program
`the_deep_turn_bound_fails_at_every_obstruction_state` adds that (K) **fails** at these states:
`T_Y = 1 - eps > 1/4 = B/(4R)` whenever `eps < 3/4`.

So the arithmetic givens (J), (U), J-dist, (A), (B), (C) give no positive lower bound on `u`, and
direction `=>` needs an extra input that bounds `T_Y` from above. (K) is that input: a **global**
bound (the spin bound at the size threshold), not a local one, and in particular not the radial
equation. No purely arithmetic proof of direction `=>` exists, so `strict_closed` cannot be true
for the equivalence as stated while (K) is a join.

## 7. The c1-a2 compact-phase floor clause (i-c): deferred to S2

c1-a2's `(i)_S` has three clauses: (i-a) `u >= u_*` at far turns; (i-b) the launch margin
`J >= j_*` at every launch; (i-c) every gap on every compact phase is `>= d + delta_c` with
`delta_c > 0`. Its equivalence is `(i)_S <=> (ii)`, where (ii) is a bounded diameter **with a
strict gap floor** `inf_t g = d + delta > 0`.

* The equivalence of this file is the (i-a)-and-RETURN part. It does **not** involve the floor.
* c1-a2 section 5 proves that (i-a) and (i-b) do **not** imply (i-c): the compact phase is the flow
  between re-entry and the next launch, with all three bodies within `S`, and no theorem in the repo
  controls a gap there beyond NOHIT (`gap >= d`). So the floor-augmented equivalence needs (i-c) as
  an **independent hypothesis**.
* (i-c) is exactly the S2 compact-tail problem (`LEAF_B.md`, S2 row; ROUND2 hard core 5). It is
  **deferred to S2** here, not proved and not assumed.

The task's residual "the c1-a2 compact-phase floor clause (i-c), which launch margins do not imply"
is therefore acknowledged exactly: launch margins do not imply it, and the present equivalence
neither needs it nor supplies it. The program records it as the named `sorry`
`the_compact_phase_floor_is_not_implied_by_launch_margins`.

## 8. What the program checks, and its sorries

`uv run chemlean b4-r-return-bounded-diameter-equivalence.chem.py` prints

    b4-r-return-bounded-diameter-equivalence: ok

It checks, exactly (symbolic unknowns, no floats): the Jacobi split (J); the energy split (U) and
the identity `u = e - U_pair + T_pair`; the triangle inequality giving the distance bounds and the
strict-nearest estimate (C); the upper sandwich at every far time (D); the lower turn sandwich
constant `8/9 - 1/4 = 23/36 > 0` and the sandwich (E); direction `=>` (`D_max`, `B_min`, (2) give
`u >= u*`); direction `<=` (`u*`, (D), `B_max`, `g <= P/e` give `R <= P/e + B_max/u*`, then every gap
`<= S + P/e`); the two opening-leg arithmetic cases; the obstruction family and the failure of (K)
at it; and the truth table of `bounded diam <=> (RETURN and margin)`.

`uv run chemlean --sorries b4-r-return-bounded-diameter-equivalence.chem.py` lists exactly four
named steps, with the direction that waits on each:

* `the_deep_turn_kinetic_bound` — (K). **Used by direction `=>` only.**
* `the_maximum_of_a_bounded_far_trip_is_a_turn` — (T). **Used by direction `<=` only.**
* `return_for_rational_starts_is_open` — node R. **Open**; the grid route is refuted (`r2-g6-r-ch-*`).
  Taken as a hypothesis of the equivalence; not used in the program's proofs.
* `the_compact_phase_floor_is_not_implied_by_launch_margins` — the c1-a2 clause (i-c), the S2
  compact-tail problem. **Open**; c1-a2 section 5 and this file's section 7. Not used here.

`uv run ruff check` and `uv run ruff format --check` on the program both pass.

## 9. Summary

* **Proved-conditional (on (K), (T), J-def, J-strict):** `sup_t diam < infinity <=> (RETURN and
  inf_n u_n > 0)` under NOHIT, with no pair-change hypothesis.
* **Inputs separated:** direction `<=` (the tree-relevant direction) needs only the Jacobi split
  (checked) plus (T); direction `=>` needs (K). The earlier one-join J1 treatment is corrected.
* **Obstruction:** an explicit arithmetic witness family shows the arithmetic givens give no margin,
  so (K) is necessary for direction `=>`; `strict_closed` is therefore impossible while (K) is a join.
* **Open, named, not discharged:** RETURN for a rational start (node R); the compact-phase floor
  clause (i-c) of the stronger c1-a2 equivalence (S2).
* **Residual covered:** r-return-r21 (the bounded-diameter equivalence and the no-final-leg exclusion).
* `status=proved-conditional`, `strict_closed=false`.
