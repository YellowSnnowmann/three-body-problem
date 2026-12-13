# b4-s1-excursions-failure-set: the fresh-margin failure set is exactly O, P and T_d

Group s1-excursions, residual `s1-excursions-r28`. Program:
`b4-s1-excursions-failure-set.chem.py` (run `uv run chemlean FILE` and `--sorries`).

**Status: proved-conditional.** The statement is the complete case split of the fresh-margin
failure set: for the floor-augmented margin UM the failure set is exactly `O` or `P` or `T_d`;
for the turn margin `u` with a no-last-leg condition UM' it is exactly `O` or `P`; and under
NOHIT(d), `x in T_d` iff `omega(x)` is compact and meets `{gap = d}`. It rests on three
textbook facts (sequential compactness of `K_N`, the intermediate value theorem, and the
extreme value theorem together with Fermat's rule), on one cross-leaf interface (the turn
sandwich of `c2-m1-a1`), and on one block of far-body facts (of `r2-g9-t3-chazy-partition`
and `r2-g4-ledger-K3`). Section 2 states the three textbook facts and proves them; they are
the only named `sorry`s of the program, and each is proved by hand below, marking it as
recalled rather than read. The theorem is not made laxer to pass: the corrections to the
statement as usually posed are in section 7.

This file supersedes the case-split content of `c1-a3-failure-set-is-O-P-or-tangency.md`,
which is the same split written before this node was told apart; the two agree. The program
here has three `sorry`s against `c1-a3`'s five: the two cross-leaf interfaces are carried as
`given` hypotheses of the theorems that use them, not as `sorry`s, so the machine-checked gap
is exactly the three textbook facts.

## 1. Joins, sources, and what the program checks

| Source | Status |
| --- | --- |
| `LEAF_B.md` (nodes R and M, "R and M together are bounded diameter") | read |
| `c1-a3-failure-set-is-O-P-or-tangency.md` | read. The split and the omega-limit clause are the same; this file re-derives them and cuts two `sorry`s. |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.md`, section 6 (the failure set, exactly) | read |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` (turn sandwich `275/686 <= uR/B <= 345/343`) | read. Used as a black box, interface `ISW`. |
| `r2-g9-t3-chazy-partition.md`, sections 3 to 5 (`S - a <= R <= S`, `R'' <= -K/(2R^2)`, `R' >= 0` eventually) | read. Used as a black box, interface `IFB`. |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md`, F2 and F4 (`R - r <= d_i, d_j <= R + r`, `R <= diameter`) | read |
| `r2-g9-t3-chazy-partition.md`, sections 2 (B, O, P partition) | read |
| Chazy, GMPS, Arnold, Pila-Wilkie, KAM | **not read, not used.** No paper is used. Textbook facts recalled: Bolzano-Weierstrass, the intermediate value theorem, the extreme value theorem. |

Joins that no program checks (each is used at exactly the place named):

1. **J-top.** The three textbook facts of section 2: sequential compactness of a closed
   bounded subset of `R^n`, the intermediate value theorem, the extreme value theorem plus
   Fermat's rule. Machine-checked gaps: `a_closed_bounded_set_is_sequentially_compact`,
   `intermediate_value_theorem`, `continuous_function_attains_its_maximum`. Each is proved by
   hand in section 2 and marked recalled.
2. **J-flow.** State space is the centre-of-mass phase space with `g > 0`; `S` and `g` are
   continuous there, and the flow `phi_t` preserves the energy `E`, so the orbit stays in the
   level `{E}`.
3. **ISW.** The turn sandwich of `c2-m1-a1`: at every far turn, `(275/686) B <= u R <=
   (345/343) B`. Carried as a `given` in `a_margin_at_a_turn_bounds_the_radius`,
   `a_bounded_radius_gives_a_turn_margin`, and `a_peak_beats_every_turn_margin`. That leaf
   holds three calculus `sorry`s of its own; nothing here makes them lighter.
4. **IFB.** The far-body facts of `r2-g9` / K3: on an excursion with `R >= L1`,
   `R'' <= -K/(2R^2) < 0`; `S - a <= R <= S`; and `R' >= 0` from some time on. Carried as a
   `given` in `a_launch_with_no_later_turn_forces_P` and `the_peak_of_the_size_is_a_peak_of_the_radius`.
5. **J-def.** The definitions of section 3 (UM, UM', launch, turn, M1, B, O, P, T_d) are the
   reading of the task fixed there.

The program checks: the finite failure table over all four classes and both floor cases; the
scalar velocity/kinetic bounds that make `K_N` bounded; the scalar consequences of the
sandwich at one turn; the far-pull step "`R' > 0` and `R'' <= -kappa` forces a turn"; the
disjointness of `O`, `P`, `T_d`; and the definitional fact that a `T_d` orbit satisfies the
turn margin UM'. `--sorries` lists three, named in J-top.

## 2. The three textbook facts (stated, proved, marked recalled)

These are the only machine-checked gaps. Each is a standard result; the proofs below are the
usual ones, recalled from a course, not read from a source in this repo.

**T1 (sequential compactness).** A closed bounded subset `K` of `R^n` is sequentially
compact: every sequence in `K` has a convergent subsequence with limit in `K`. *Proof.*
Bounded, so each coordinate sequence is bounded; iterate Bolzano-Weierstrass over the `n`
coordinates, taking a subsequence for each coordinate in turn. The diagonal subsequence
converges in `R^n`; closed, so the limit is in `K`. []

**T2 (intermediate value).** `S : [t1, t2] -> R` continuous, `S(t1) < N < S(t2)`. Then some
`s` in `(t1, t2)` has `S(s) = N`. *Proof.* `A = {t : S(t) < N}` is non-empty, bounded above
by `t2`, so has `s = sup A`. By continuity `S(s) <= N`; if `S(s) < N` a right neighbourhood of
`s` lies in `A`, against `s = sup A`; so `S(s) = N`, and `s < t2` since `S(t2) > N`. []

**T3 (extreme value + Fermat).** `R : [alpha, beta] -> R` continuous attains its maximum; if
the maximum is attained at an interior `t*` and `R` is differentiable there, then `R'(t*) =
0`; if `R` is `C^2` then `R''(t*) <= 0`. *Proof.* EVT: a continuous function on a compact
interval attains its extrema. Fermat: at an interior maximum the one-sided difference
quotients have opposite signs, so the derivative, which exists, is `0`; and `R''(t*) =
lim_{h->0} (R'(t*+h) - R'(t*))/h = lim R'(t*+h)/h <= 0`, since `R' <= 0` just right of a
maximum and `R' >= 0` just left. []

**What the program proves instead of T1.** The *bounded* part of `K_N` is scalar and is
checked: positions are bounded by `S`, and the kinetic energy is `E + U <= U <= G P0 / d`
(`the_hit_floor_bounds_the_potential`), so every speed is bounded
(`the_hit_floor_bounds_every_speed`). Only the topological step "closed and bounded =>
sequentially compact" is T1.

## 3. Setting and definitions

Masses `m_i > 0`, `G > 0`, planar or spatial, centre-of-mass frame, `E < 0`. `g(t)` is the
least of the three distances, `S(t)` the largest, `R(t)` the Jacobi radius of the far body on
an excursion. `P0 = m1m2 + m1m3 + m2m3`, `a = G P0 / |E|`, `r <= a` on an excursion (K3 F3),
`S - a <= R <= S` (IFB). Hit distance `d > 0`.

* **NOHIT(d) on every prefix:** `g(t) > d` for all `t >= 0`, so `inf g >= d`.
* **B, O, P** (`r2-g9`, section 2): B is `limsup S < inf`; O is `limsup S = inf` and
  `liminf S < inf`; P is `S -> inf`. Exactly one holds, and this is a tautology on the
  continuous function `S` (J-flow).
* **T_d:** the starts in B with `g > d` for all time and `inf_t g(t) = d`. So `T_d` is inside
  B and disjoint from O and P, which are disjoint from B.
* **Excursion** (`S > 2a`): an interval on which exactly one pair is within `a`, and it is
  constant on the interval (`r2-g9`, Steps 1 and 2).
* **M1:** there is one pair `{i, j}` that is the close pair on every excursion whose `R`
  reaches `S1`. Then `B = G m_k (m_i + m_j)` is one number. (Three values would replace `B` by
  `B_min, B_max`; nothing else changes.)
* **S1:** a number with `S1 >= 8a` and `S1 >= L1`, so `R >= S1` gives `R >= 8 r` and the IFB
  facts.
* **Turn:** a time with `R' = 0`, `R'' <= 0`, `R >= S1`, on an excursion. **Launch:** a time
  with `R >= S1`, `R' > 0`, on an excursion (any such time, not only the crossing of `S1`).
* **u:** `E_pair - E` of the close pair, at a turn.

**Margins.** For `eps > 0`:

* (a) `g(t) >= d + eps` for all `t >= 0`;
* (b) every launch is followed by a turn (node R);
* (c) `u >= eps` at every far turn (node M).

**UM** is "(a), (b), (c) for some `eps > 0`". **UM'** is "(b) and (c) for some `eps`", the
margin of ledger K. Without (b) a P orbit has finitely many turns, so a bare turn margin says
nothing there; this is why (b) is in both.

## 4. The failure table and its five facts

**Theorem F1 (floor-augmented margin).** Under NOHIT(d), `E < 0`, M1:
UM fails iff `x in O`, `x in P`, or `x in T_d`.

**Theorem F2 (turn margin with no last leg).** UM' fails iff `x in O` or `x in P`.

Both follow from the table (checked by `the_failure_table_is_a_case_split` over all classes
and both floor cases):

| class | (a) floor | (b) | (c) | UM | UM' |
| --- | --- | --- | --- | --- | --- |
| B, `inf g > d` | yes | yes | yes | **yes** | yes |
| T_d (`inf g = d`) | **no** | yes | yes | no | **yes** |
| O | either | yes | **no** | no | no |
| P | either | **no** | either | no | no |

Each row is one fact.

**Fact 4.1. (b) holds iff `x` is not in P.** (P => not (b).) In P, `S -> inf`, so
`R >= S - a -> inf`. Let `tau` be the last time with `R <= S1` (else `tau = 0`); after it
`R > S1 >= L1`, so any time after `tau` is a launch. By IFB, `R' >= 0` on `[tau, inf)`, and
`R'' < 0` there makes `R'` strictly decreasing, so `R' > 0` on `(tau, inf)` (a zero would be
followed by `R' < 0`). At `tau`, `R'(tau) = 0` would make `tau` a local minimum with
`R'' >= 0`, against `R'' < 0`; so `R'(tau) >= 0` and a time just after `tau` is a launch with
no later turn. (not P => (b).) Let `tau` be a launch. If `R'` has a first zero `t > tau`, then
`R' > 0` before and `= 0` at `t`, so `R''(t) <= 0`: a turn. Otherwise `R' > 0` on
`(tau, inf)` and `R >= S1 >= L1`. If `R <= Rmax`, then `R'' <= -K/(2 Rmax^2) = -kappa`, so
`R'(t) <= R'(tau) - kappa (t-tau) <= 0` for `t - tau >= R'(tau)/kappa`, a contradiction
(checked: `the_far_pull_is_at_least_a_fixed_amount`, `a_launch_with_no_later_turn_forces_P`).
So `R -> inf`, and with `r <= a`, `S >= R -> inf`: P.

**Fact 4.2. In B, (c) holds with `eps = (275/686) B / Smax`, `Smax = sup S < inf`.** Every
turn has `R <= S <= Smax` and `R >= S1 >= 8 r`. The sandwich ISW gives
`u Smax >= u R >= (275/686) B` (`a_bounded_radius_gives_a_turn_margin`).

**Fact 4.3. In O, (c) fails for every `eps`.** Fix `eps > 0` and `Kc = (345/343) B / eps`.
Choose `N` with `N - a >= max(S1, Kc + 1)`. Since `limsup S = inf` and `liminf S < inf`, there
is an excursion on which `S` reaches `N`. If the excursion is bounded `(alpha, beta)`, then
`S = 2a` at the ends, so `R <= 2a` there, while at a time with `S >= N` we have
`R >= N - a > 2a`; the maximum of `R` on `[alpha, beta]` is interior and is a turn by T3. If it
is unbounded `[t0, inf)`, then `liminf R <= liminf S < inf`; pick `t2` with
`R(t2) > max(R(t0), liminf S + 1, S1)` (possible since `limsup R >= limsup S - a = inf`) and
`t3 > t2` with `S(t3) < liminf S + 1`, so `R(t3) < R(t2)`; the maximum of `R` on `[t0, t3]` is
interior, a turn, with `R >= N - a`. At that turn `R >= Kc + 1`, so `eps R > (345/343) B`
(checked: `a_peak_beats_every_turn_margin`), while `u >= eps` would give `eps R <= (345/343) B`
by ISW. Hence `u < eps` there. The turn lies on an excursion with the pair of M1, so ISW
applies.

**Fact 4.4. (b) holds in O and in B** by Fact 4.1, since neither is P. **(c) may hold or fail
in P;** it is not needed there.

**Fact 4.5. (a) in B.** `g > d` always so `inf g >= d`; in `T_d`, `inf g = d` and (a) fails
for every `eps`; in `B minus T_d`, `inf g > d`, so `eps1 = inf g - d > 0` works.

**Proof of F1.** If UM holds, then (b) gives not P (4.1), (c) gives not O (4.3), so B; and
(a) gives `inf g >= d + eps > d`, so not `T_d`. Conversely, on `B minus T_d` the number
`eps = min(eps1, (275/686) B / Smax)` works by 4.1, 4.2, 4.5 (checked:
`the_margin_is_the_lesser_of_the_floor_and_turn_margins`). So UM fails iff in O, P, or T_d.
**Proof of F2.** UM' = (b) and (c). `not UM' = not (b) or not (c)`. By 4.1 `not (b) <=> P`; by
4.2 and 4.3 `not (c) <=> O or (P and not (c))`; so `not UM' = P or O`. The same table gives
it directly. QED.

No sum over trips and no drift estimate is used. This is the point of strategy A: **a uniform
margin is a certificate of B with a strict floor**, and the floor is needed only to make the
certificate robust (section 7).

## 5. Theorem F3: the omega-limit of T_d

Let `X` be the centre-of-mass phase space with `g > 0`, and `omega(x)` the set of limits of
`x(t_n)`, `t_n -> inf`. For `N > 0` let `K_N = {y : S(y) <= N, g(y) >= d, energy E}`.

**Lemma 5.0. `K_N` is compact.** Closed, since `S`, `g` are continuous and the flow preserves
the energy `E` (J-flow); bounded, since positions are bounded by `S` and speeds are bounded
because `T = E + U < U <= G P0 / d` (checked: `the_hit_floor_bounds_the_potential`,
`the_hit_floor_bounds_every_speed`); then T1. **This is where NOHIT(d), not merely "no
collision", enters:** it is what makes `K_N` bounded and closed.

**Theorem F3.** Under `E < 0` and `g > d` for all `t >= 0`: `x in T_d` iff `omega(x)` is
compact and meets `{g = d}`.

(=>) Let `x in T_d`; then `S <= Smax`, so the orbit lies in `K_{Smax}` and `omega(x)` is a
closed subset of a compact set: compact and non-empty. Since `inf g = d` with `g > d`, there
are `t_n` with `g(t_n) -> d`. If `(t_n)` had a bounded subsequence it would have a limit point
`t*` with `g(t*) = d`, against `g > d`; so `t_n -> inf`. By 5.0 a subsequence of `x(t_n)`
converges to some `p in omega(x)`, and `g(p) = d` by continuity.

(<=) Suppose `omega(x)` is compact and meets `{g = d}` at `p`. Then `p = lim x(t_n)` with
`g(t_n) -> d`, so `inf g <= d`; with `g > d` always, `inf g = d`. It remains to show `x in B`
(the partition). Compact `omega(x)` bounds `S` on it, say by `M`. If `x in P`, then `S -> inf`,
so no `x(t_n)` converges and `omega(x)` is empty, contradicting `p in omega(x)`. If `x in O`,
let `c0 = liminf S` and take `N > max(c0, M)`. For every `T` there are `t1 > T` with
`S(t1) < N` and `t2 > t1` with `S(t2) > N`; by T2 some `s in (t1, t2)` has `S(s) = N`. So
there is `s_n -> inf` with `S(x(s_n)) = N`, and `x(s_n) in K_N`; by T1 a subsequence converges
to a point of `omega(x)` with `S = N > M`, a contradiction. So `x in B`, hence in `T_d`. QED.

Remarks. The O step is the content of "omega compact": an O orbit under a hit floor has an
unbounded omega set, because it crosses every level of `S` infinitely often inside compact
slices. Without the hit floor (only "no collision") the slices `K_N` need not be compact and
the argument fails. The clause needs NOHIT(d) on every prefix, not a hit at one time.

## 6. The false turn-margin-only formulation, and its counterexample

A natural but **false** formulation is:

> **(FALSE)** UM' fails iff `x in O`, `x in P`, or `x in T_d`.

The error is to think a bounded orbit with a floor can fail the *turn* margin. Theorem F2
proves the true statement: the UM' failure set is exactly `O or P`, with no `T_d` term. The
counterexample enters through Fact 4.2, read with Fact 4.1:

* a `T_d` orbit is in B, so it is not O and not P;
* by 4.1 (B => not P => (b)) every launch is followed by a turn;
* by 4.2 its turns have `u >= (275/686) B / Smax > 0`.

So a `T_d` orbit satisfies UM' (checked: `a_floored_orbit_satisfies_the_turn_margin`). Its only
failure is clause (a), the strict floor, which UM' does not carry. Hence `T_d` is *not* in the
UM' failure set, and (FALSE) is refuted as soon as `T_d` is non-empty. (Whether `T_d` is
non-empty for a rational start is a separate question, not decided here; `c1-a3`, section 6,
guesses yes by a torus heuristics. The refutation is conditional on non-emptiness and is the
precise sense in which (FALSE) is wrong: the two sets differ exactly by `T_d`.)

The structural content, which does not need non-emptiness: **within B the turn margin is
automatic** (4.2). So a claim of c1 "no uniform margin for this rational start" cannot be
proved by placing the start in `T_d` under the ledger definition UM'. It can be proved under
UM, which carries the floor. The task's list "O or P or T_d" is correct for UM and wrong for
UM'; both are settled here.

## 7. What is shown, and what is not

* **Shown:** F1, F2, F3, the finite table, the scalar bounds, and the counterexample of
  section 6 — modulo the three textbook facts of section 2 (T1, T2, T3) and the interfaces ISW
  and IFB. T1, T2, T3 each have a complete hand proof above, marked recalled.
* **Not shown:** the interfaces ISW and IFB themselves (other leaves' results; ISW rests on
  three calculus `sorry`s of its own). Whether `T_d` is non-empty for a rational start, and
  whether `int T_d = empty` (the "no open certificate" question, `c1-a3`, section 5, and
  `c1-a2-T`). The three-pair version of M1 (`B_min, B_max`), which changes only constants.
* **Corrections to the statement as posed:** the turn margin `u` alone is not a failure-set
  term (section 6); "uniform margin" must be defined, and the floor clause decides whether
  `T_d` is a failure (F1 vs F2); a launch is any time with `R >= S1`, `R' > 0`, not only a
  crossing of `S1`, else F1 fails on a P start beyond `S1` (Fact 4.1).
* **Float runs:** none. Nothing here is numerical evidence.

## 8. Check

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-failure-set.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-failure-set.chem.py
```

`general_theorem.chem.py` was not touched, so its `--sorries` list is unchanged (not re-run).
