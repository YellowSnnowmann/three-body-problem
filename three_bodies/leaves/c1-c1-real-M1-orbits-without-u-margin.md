# c1-c1: real M1 orbits without a common u-margin

Serves core problem c1-drift, strategy C (impossibility and the counterexample side). Program:
[c1-c1-real-M1-orbits-without-u-margin.totum.py](c1-c1-real-M1-orbits-without-u-margin.totum.py)
(11 theorems: 8 algebra checks, 2 named sorries, 1 combining theorem that rests on them; `--sorries` lists two).

**Status: proved-conditional.** Everything is shown except two named sorries.

1. `gmps_theorem_1_3_with_the_regime`. GMPS Theorem 1.3 as quoted, **plus a regime that the theorem does
   not state** (the pair stays in a fixed annulus for all forward time). This is the real hole. Section 3.
2. `repo_far_body_lemmas`. Lemmas of other repo files, joined by reference (K6 Theorem S upper side, the
   jacobi split, the tide bound, the nearest-distance bound, concavity beyond S1).

What the lemma says, in plain words. Take masses with `m0 != m1`. If GMPS gives a real planar orbit with
`E < 0`, oscillatory in the future, whose pair `{0,1}` stays in a fixed annulus, then:

* the pair `{0,1}` is the nearest pair at every launch (every outward crossing of `R = S1`), and the far body
  is body 2 throughout;
* there are infinitely many trips, with turn radii `R_n` whose limsup is infinity;
* `u_n <= 1.006 B / R_n` at every such turn, so `u_n -> 0` along a subsequence, so **no `u_* > 0`
  bounds `u_n` from below over all trips**.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| GMPS, arXiv:2207.14351 v1 (Guardia, Martin, Paradela, Seara): abstract, Theorem 1.1, Theorems 1.3 and 1.4, the remarks after them | **statements read, in the fetched text of the arXiv page. Proofs not read.** Treated as **quoted**: nothing rests on the paper beyond the one named sorry. |
| GMPS sections 3 to 12 | **not read in this task.** `c2-m1-a2-gmps-dictionary.md` says it read more of the paper. I did not check that. Nothing here uses it. |
| `r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member.md` and `.totum.py` | read: the header, section 2 (Theorem S), the chem checks of the sandwich. Its three textbook sorries are inherited, not re-proved. |
| `m2-turn-margin-formula.md` (first 60 lines) | read: the definition `u = E_pair - E` and formula (F). |
| `three_bodies/fact_what_is_left.totum.py` (docstring, lines 355 to 400) | read: items 1 and 2, the `R''` sandwich beyond `S1`. Not re-derived. |
| `LEAF_B.md` (head, M1, H) | read. `ROUND2.md`: only the hard-core list (by search). |
| `c2-m1-a2-gmps-dictionary.md` | read in full. It argues the same facts (c') under a larger join `U`. Used for comparison and for the NOHIT pointer only. |
| `notes/183`, `notes/184` (H's notes) | **not read.** The H pointer in section 7 comes from `LEAF_B.md` and from a2. |

Joins that no program checks:

* **J-G.** Section 3: that GMPS Theorem 1.3 gives an orbit in the annulus regime. Sorry.
* **J-repo.** Section 4: the repo and K6 lemmas. Sorry.
* **J-logic.** The trip structure and the subsequence argument of section 5 are hand logic around the
  checked algebra. Each algebra step is a chem theorem, named there.
* **J-def.** The words launch, trip, turn, `u` are as in `LEAF_B.md` and `m2-turn-margin-formula`. A turn is
  an apocentre of `R`.

## 1. Setting and notation

Far body 2, pair `{0,1}`. `q = q1 - q0`, `r = |q|`. `Y = q2 - (m0 q0 + m1 q1)/(m0 + m1)`, `R = |Y|`. `D(t)`
is the largest of the three mutual distances. `B = G m2 (m0 + m1)`. The repo's `rho0 = G (sum m_i m_j)/|E|`,
`rho = 2 rho0`, `S1 = max(8 rho, 2C/K)`. A **launch** is an outward crossing of `R = S1`. A **trip** is a
maximal open time interval on which `R > S1`. A **turn** is a time in a trip with `R' = 0`, `R'' <= 0`.
The margin at a turn is `u = E_pair - E`.

## 2. The statement, and what is wrong with its wording

The assigned wording: "a real start whose pair stays nearly circular and is the nearest pair at every launch
through a suitable section S, and whose turn radii have limsup infinity."

Three corrections.

1. **"A suitable section S" is the repo's `S1`.** I do not use a GMPS section. The GMPS section sits at a
   radius of order `Theta^2` that the paper does not compare to the repo's `S1` (a2, section 4.3, named
   `SEC` there). It is not needed: section 5, step 2 shows that an oscillatory orbit crosses the repo's `S1`
   outward infinitely often with unbounded apocentres, from concavity alone.
2. **"Nearly circular" is not what the proof uses.** What is used is `c <= r(t) <= P <= 2c` for all `t >= 0`.
   That is a regime. Theorem 1.3, as I read it, says only that `|q0 - q1|` is "approximately constant".
3. **The conclusion "no `u_*`" is the same as "unbounded turn radii".** K6 (Corollary E) says a common margin is
   equivalent to bounded turn radii. So the lemma has no content beyond: a real M1-regime orbit with
   unbounded turn radii exists. The content is the existence, which is GMPS's.

## 3. The one real join: what GMPS gives

**Quoted (statements read).** Planar problem, masses `m0, m1, m2 > 0`, `m0 != m1`. Theorem 1.3:
`X^- cap Y^+` is not empty for `X, Y` in `{OS, B, PE3, HE3}`. The motions have negative energy. "The bodies of
masses m0 and m1 perform (approximately) circular motions. That is, `|q0 - q1|` is approximately constant."
Oscillatory (OS) means `limsup sup |q_i - q_j| = infinity` and `liminf < infinity`. Theorem 1.4 puts these
orbits in a hyperbolic invariant set `X` of a Poincare map, conjugate to a shift on `N^Z x T`.

**What I take from it (named sorry `gmps_theorem_1_3_with_the_regime`).** An orbit with:

* `E < 0`, planar, `m0 != m1`;
* forward OS: `limsup D = infinity` and `liminf D < infinity` as `t -> +infinity`;
* constants `0 < c <= P <= 2c` with `c <= |q0 - q1| <= P` for all `t >= 0`.

The first two lines are Theorem 1.3 with `X = anything`, `Y = OS`. **The third line is not a statement of
the theorem.** "Approximately constant" is a word, not a bound, and the paper's "uniform control for all
time" is in the proofs I did not read. a2 holds the same join under the name `U`. The factor 2 in `P <= 2c` is my choice and it matters. Check 4 turns it into `S1 >= 8P`
(`rho = 2 rho0 >= 2c >= P`). A larger ratio `P/c` would give only `S1 >= 8 rho >= 16c`, which may be below
`8P`, and the repo fixes the factor 8 in `S1`. For a near circular orbit the ratio is close to 1, far
below 2, but that is the regime join, not shown.

**Consistency of the regime (adversarial check).** Step 2 of section 5 shows that the regime forces `R <= S1`
at arbitrarily late times (liminf `R` is finite and `R` is concave above `S1`). So the orbit must bring body 2
back to the scale of the repo's `S1` (at least `16c`, possibly much more, since `S1 = max(8 rho, 2C/K)` and `C/K`
is not bounded here) while the pair stays in the annulus. GMPS's closest-approach scale for body 2 against the
pair is not compared to `S1` here (not read). So the regime could in principle be empty. That is part of J-G, not
a separate join, and nothing is claimed about it.

If the regime join fails, the lemma is not shown for GMPS orbits. It would still hold for any orbit with the
three bullets. Nothing else here depends on the paper.

## 4. The checked algebra (chem)

1. `the_sandwich_constant_is_below_1006_thousandths`: `343 u <= 345 w` gives `1000 u <= 1006 w`
   (`343 * 1006 = 345058 > 345000`).
2. `a_far_turn_with_a_large_radius_has_a_small_margin`: `1000 u <= 1006 w`, `w R = B`, `R >= N` give
   `1000 u N <= 1006 B`.
3. `a_common_margin_bounds_every_turn_radius`: `u_n >= u_*` and `1000 u_n R_n <= 1006 B` give
   `1000 u_* R_n <= 1006 B`.
4. `S1_is_at_least_eight_times_the_pair_bound_P`: `rho = 2 rho0`, `rho0 >= r(t*) >= c`, `P <= 2c`,
   `S1 >= 8 rho` give `S1 >= 8P`. Here `t*` is any time with `R(t*) > 2P`, where `{0,1}` is nearest (check 5),
   and the repo's "nearest distance `<= rho0`" gives `rho0 >= r(t*)`.
5. `the_pair_is_nearest_when_the_far_body_is_more_than_twice_the_pair_size_away`: `R > 2r` gives both other
   distances above `r`. They are `|Y + s0 q|` and `|Y - s1 q|`, at least `R - s r`, `0 < s < 1`.
6. `the_far_radius_and_the_largest_distance_differ_by_at_most_P`: `|D - R| <= P`.
7. `a_turn_beyond_a_large_radius_has_R_at_least_eight_times_the_pair_distance`: `R >= 8P`, `r <= P` give
   `R >= 8r`.
8. `a_concave_far_radius_that_falls_once_reaches_zero`: if `R(t0) = R0 > 0`, `R'(t0) = -v < 0`, `R'' <= 0`,
   then `R(t0 + R0/v) <= 0`.

**Named sorry `repo_far_body_lemmas`** (inherited, not re-proved here):

* (i) at every time the nearest distance is at most `rho0` (`fact_what_is_left`, item 1 of its docstring);
* (ii) for `R >= S1`: `-3K/(2R^2) <= R'' <= -K/(2R^2)`, so `R` is strictly concave there (item 2);
* (iii) K6 Theorem S, upper side: at any turn with `R' = 0` and `R >= 8r`, `u <= (345/343) B/R`. Its proof
  needs `u = B/R - f h^2/(2R^2) + tau` (formula F), `|tau| <= 2B/(343 R)` (bound T1 for `R >= 8r`), and
  motion term `>= 0`. F and T1 are sorries in K6 and in `m2-turn-margin-formula`, with hand proofs there.

The apocentre condition is **not** needed for the upper side. Only `R' = 0`.

## 5. The proof

Assume the orbit of section 3.

**Step 1. `R` is unbounded, and `liminf R` is finite.** By check 6, `R - P <= D <= R + P`. So
`limsup R = infinity` and `liminf R < infinity`. (`D` is the largest of three distances; `R - P <= D` because
body 2 is at distance `>= R - P` from body 0, and `D <= R + P` because every distance is at most `R + r`.)

**Step 2. The orbit crosses `S1` outward infinitely often.** First, `R <= S1` at arbitrarily late times.
Suppose `R > S1` on `[T, infinity)`. By (ii), `R` is concave there. If `R'(t0) < 0` at some `t0 >= T`, check 8
(with `R' <= R'(t0)` after `t0`) gives a time where `R <= 0`: impossible. So `R' >= 0`, and `R` is
non-decreasing. A non-decreasing function with finite `liminf` is bounded. This contradicts `limsup R = infinity`.

Now let `B_0` be any number. Pick a dip time `t_d` with `R(t_d) <= S1`, then `t* > t_d` with
`R(t*) > max(B_0, S1)` (Step 1). Let `a = sup {t < t*: R(t) <= S1}` and `b = inf {t > t*: R(t) <= S1}`. Both
exist, since dips occur at arbitrarily late times. Then `(a, b)` is one trip. At `a` the orbit crosses `S1`
outward: **a launch**. By (ii) `R` is strictly concave on `[a, b]`, with `R(a) = R(b) = S1`. So it has exactly
one critical point `t_n`, its maximum, with `R'(t_n) = 0`, `R''(t_n) < 0`, and `R_n := R(t_n) >= R(t*) > B_0`.
That is a **turn**. So there are trips with `R_n` above every `B_0`: `limsup R_n = infinity`.

**Step 3. Same pair at every launch (and on every trip).** On the pair `{0,1}`: `r <= P`. By check 4,
`S1 >= 8P`. On a trip `R > S1 >= 8P >= 8r`, so by check 5 the pair `{0,1}` is nearest at every time of the
trip, in particular at the launch (`R = S1`, where `R >= 8r > 2r`) and at the turn. The far body is body 2 in
every trip. So these orbits are **M1 in the repo's sense for launch, trip and turn**: same pair on consecutive
trips, far body 2.

**Step 4. The margin.** At the turn `t_n` of a trip of Step 2 with `R_n >= 8P`: `R' = 0` and
`R_n >= 8P >= 8r`, so (iii) gives `u_n <= (345/343) B/R_n <= 1.006 B/R_n` (check 1). Also `u_n > 0` here, because a turn of Step 2 is an apocentre and K6 Theorem S gives `u > 0.484 B/R` (check 2 uses `u >= 0`; for `u < 0` it is trivial). By check 2, `u_n <= 1.006 B/N`
whenever `R_n >= N`. Choose turns with `R_n -> infinity` (Step 2). Then `u_n -> 0`: `liminf u_n = 0`. By check 3,
if `u_* > 0` bounded `u_n` below, then `1000 u_* R_n <= 1006 B` for all these `n`, which fails once
`R_n > 1006 B/(1000 u_*)`. **So no `u_* > 0` exists.** []

## 6. What this does not show

* **Not a rational start.** The orbits are real, in a Cantor-type set times a circle. A rational start in `O`
  is the target of any counterexample. That is hard core 4 (T3 coverage) and node `O` of `LEAF_B.md`.
  Nothing here says one exists, or that none does.
* **Not equal inner masses.** GMPS need `m0 != m1`. If all masses differ, any pair would do; if two are equal,
  use another pair (a2, section 2). If all three are equal, nothing.
* **Not NOHIT(d).** The repo's safe-prefix hypotheses need all gaps `>= d > 0` between launches (node S2,
  the dips). Steps 2 to 4 use none of it. a2 gets it (b) under `U`, with proofs not read. Not claimed here.
* **Not the whole of c1.** The statement is about **real** orbits in the regime. It does not rule out a
  uniform margin for bounded orbits, or for orbits in the polar band. For bounded orbits the margin is
  automatic (K6 Corollary E: bounded turn radii give a common margin). The drift problem there is whether
  they stay bounded: node `B`/`R`.
* **Not a proof that margins cannot be certified.** It shows that "pair identity on consecutive trips" does
  not imply a common margin. It does not show that any certificate class fails. That is the next step of
  strategy C (rules that read finitely many trips, robust enclosures, invariant tori). Those would use this
  as their source of real counterexamples.

## 7. Does the family meet subtree H? (a pointer for H's owner only)

Not claimed beyond this. I did not read notes 183 and 184, so the statement of H's family is from `LEAF_B.md`
and from a2.

* The orbits are **planar**: `cos i = +-1`. H works in the polar band `Z_delta`, `h^2 = (1 - e^2) cos^2 i <= delta^2`
  (a2, section 2, items d3 and d4). For a planar orbit `h^2 = 1 - e^2 > 0.99` at small `e`, so it is outside
  every band below a right angle. **No overlap with the polar band as defined.**
* The tree label for H is "High angular momentum, unequal pair". GMPS orbits have `Theta` large and unequal
  inner masses (a2: `Theta >= Theta*`, and `m0 != m1` is the hypothesis). So by the label alone they would be
  in H. By the derivation under `H` in `LEAF_B.md` they are not, since H bounds the diameter of **safe prefixes
  in the stated family** and says it does not supply S, T2 or T3 "outside the band".
* For H's owner: if any claim of H is phrased as "unequal pair and high angular momentum give a diameter bound"
  without the band, these orbits (unbounded `D`) contradict it. If it is phrased with the band, they are out
  of scope. Check which.

## 8. Where this leaves c1

The lemma pins the target. A counterexample to uniform margin (a start with `liminf u_n = 0` on the same
pair) needs only `limsup R_n = infinity` along trips (K6 Corollary E). Over the reals this is realised, in the
regime, by GMPS (conditional on J-G). So the question "can no uniform margin occur for some start" is
**answered yes over the reals** and moves to the rational question: is there a rational start in `O`
(arbitrarily large returns) on the same pair. That is hard core 4/O. A margin proof on `M1` must then use
the exact data (rationality, certified orbit), not only the dynamics near the pair.

## 9. Rerun

```sh
uv run totum three_bodies/leaves/c1-c1-real-M1-orbits-without-u-margin.totum.py
uv run totum --sorries three_bodies/leaves/c1-c1-real-M1-orbits-without-u-margin.totum.py
```

Output: "not finished (11 theorems; resting 3 on sorry, 9 on assumptions)". `--sorries` lists two:
`gmps_theorem_1_3_with_the_regime` and `repo_far_body_lemmas`.
