# b4-p-parabolic-c8-pila-wilkie-sparsity

Node P of [LEAF_B.md](../../LEAF_B.md) (parabolic escape), core problem c3-p2, strategy C, part
(iv): the **corrected Pila-Wilkie sparsity count** for `Sigma`, and the reduction of the arc
inputs. This leaf covers inventory residuals `p-parabolic-r83` (the five arc sorries of
[c3-p2-s3-l3](c3-p2-s3-l3-no-semialgebraic-arcs.md)) and `p-parabolic-r84` (the Pila-Wilkie
stack of [c3-p2-s3-l4](c3-p2-s3-l4-pila-wilkie-sparsity.md)) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8.

**Status: reduced.** The lemma as posed (an unreduced count `c H^eps` of rational points of
`Sigma`) is **false in general**: by Theorem 1, as soon as `Sigma` has one rational start it has
at least `H/(256 P)` rational points of height at most `H`, which no `c H^eps` with `eps < 1`
bounds; if `Sigma` has no rational start the unreduced bound holds vacuously and decides nothing
(Section 9.3). The corrected count is Pila-Wilkie once definability and an empty
algebraic part hold; the per-box version needs only `TRANSVERSE_CONE` (with Theorem O), and one
constant over all `S` needs `SUM-DEF`. **No emptiness follows.** What is proved here:

1. **The unreduced count is false (Section 1).** `Sigma` has at least `H/(256 P)` rational points
   of height at most `H` once one rational start exists, so no `c H^eps` with `eps < 1` holds.
   The quotient by `G` is forced.
2. **The corrected count (Section 4).** Per compact box `C`: at most `c(eps, C) h^eps`
   `G`-orbits of rational starts in `Sigma_C` whose `pi`-image has height at most `h`
   (equivalently `c(eps, C) h^(72 eps)` for starts of height at most `h`), given `L1-AN`,
   `OMIN`, `H-ARC` and `PW`. On the cone, one constant `c(eps)` for all `S`, given `SUM-DEF` in
   addition.
3. **No emptiness (Section 5).** An upper bound `c h^eps` with `c > 0` is consistent with an
   empty set and with a non-empty set; it decides neither. `c3-p2` stays undecided.
4. **The trichotomy and the reduction of `H-ARC` (Sections 6 and 7).** A positive-dimensional
   semialgebraic subset of the conical `Sigma` contains a semialgebraic arc, which is an orbit
   arc, an arc to infinity, or a bounded transverse arc. On a **bounded box** the orbit case is
   Theorem O of s3-l3, so `H-ARC` reduces to `TRANSVERSE_CONE`. On the **unbounded cone** the
   arc-to-infinity case needs Theorem I of s3-l3 plus `DIV` as well.
5. **One constant over all `S` needs `SUM-DEF` (Section 8).** Per-box constants are unrelated
   (`PW` is ineffective); with `c_k = 2^k` the dyadic sum grows like `h^(1+eps)`, not `O(h^eps)`.

What is **not** done: `TRANSVERSE_CONE`, `DIV` and `SUM-DEF` are open and are not proved here;
no rational start of `Sigma` is shown to exist or not to exist; the constant is not made
effective (`S-PF`); later legs (`GL`) are not reached. `status=proved` and `strict_closed=true`
would need every step shown with no `sorry`, no read-only join and no open reduction; that is
false here and is reported false.

Program: [the program](b4-p-parabolic-c8-pila-wilkie-sparsity.chem.py) (34 theorems; 26 checked,
13 of them under stated hypotheses, 8 named sorries).

## Joins by reading, and sources

Hand joins that no program checks:

- **(J1) PW.** Pila-Wilkie as stated in the BJST introduction. **Read by c3-p2-s3-l4, not by me**;
  I did not open BJST or the original PW paper. Nothing here rests on a paper I read.
- **(J2) `Sigma` is invariant under rotations and the Kepler scaling** (Newtonian symmetry).
  Read from s3-l3 section 1 and s3-l4 section 2.
- **(J3) L1-AN.** The corrected analyticity of s3-l1: `v*` is real analytic on
  `int(D) x (S0', infinity)`. Proved-conditional there on H16 and BFM. A read join.
- **(J4) OMIN.** Textbook o-minimality: a restricted analytic function is definable in `R_an`;
  images of definable sets by polynomial maps are definable; a definable set has finitely many
  connected components. Not looked up.
- **(J5) Theorem O and Theorem I of s3-l3.** Proved by hand there (O on H16; I on H16, `NF_N`,
  `CHART`). Read joins.
- **(J6) The quotient facts of s3-l2.** `pi` is polynomial over `Q`, injective on `Sigma/G`, and
  `height(pi(x)) <= c height(x)^72`. Proved-conditional there.
- **(J7) ODE uniqueness.** A `C^1` arc tangent to a `C^1` vector field everywhere is a piece of
  one integral curve; transversality to a `C^1` field is open along a `C^1` arc. Standard.
- **(J8) Cell decomposition.** A connected semialgebraic set of dimension at least 1 contains a
  semialgebraic arc; a semialgebraic function of one variable is piecewise monotone with finitely
  many pieces. Standard, quoted.

| Source | Status | Used for |
| --- | --- | --- |
| [c3-p2-s3-l4](c3-p2-s3-l4-pila-wilkie-sparsity.md) (+ program) | **read in full** | The corrected count, the unreduced refutation, the `S`-box / `SUM-DEF` split, the no-emptiness caveat, the seven-sorry stack. |
| [c3-p2-s3-l3](c3-p2-s3-l3-no-semialgebraic-arcs.md) (+ program) | **read in full** | Theorem O, Theorem I, the five arc sorries, the cone reduction, the tangent/transverse split. |
| [CORE-c3-p2.md](CORE-c3-p2.md) | **read in full** | The core statement, the S3 row, the residual list (section 5), the verdict. |
| [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8 | **read** | The residual index `r83`, `r84` and the p-parabolic obligation list. |
| [c3-p2-s3-l1](c3-p2-s3-l1-sigma-real-analytic.md) header, section 0 | **read** | `L1-AN` and its inputs (H16, BFM). |
| [c3-p2-s3-l2](c3-p2-s3-l2-symmetry-reduction-over-Q.md) header | **read** | The quotient `pi` and the height power `72`. |
| [b4-x-integration-p2-equality](b4-x-integration-p2-equality.md) head | **read** | The first-rung context (`FR1`), which is a sibling leaf, not used here. |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [README.md](README.md), [ROUND2.md](ROUND2.md) section g5-p2 | **read** | The tree, the status words, the P2 row. |
| BJST arXiv 2301.09883; Pila-Wilkie 2006; BFM; van den Dries-Speissegger; Rolin-Sanz-Schafke; Baldoma-Fontich-Martin | **quoted through the source leaves, not read by me** | Named as where the questions live. Nothing here rests on a paper I read. |
| o-minimality, cell decomposition, ODE uniqueness | **textbook, not looked up** | Joins J4, J7, J8. |

No float run is used. Every number in the program is an exact `Fraction` or an exact identity
over unknowns.

## 0. The lemma, and what it is not

Setting of [general_theorem.chem.py](../../three_bodies/general_theorem.chem.py): positive
rational masses, `G = 1`, `E < 0`, NOHIT on the whole future, any far body. On the section
`R = S`, `W` meets the compact family in `Sigma = {Delta = 0}`, the graph `v = v*(d; S)`. Let
`Z = W cap Q^n`.

The lemma, as posed, is the **unreduced** count: `Sigma` has at most `c(eps) H^eps` rational
points of height at most `H`. Section 1 shows it is false. The corrected object is the count of
`G`-orbits (rotations and the Kepler scaling), through the quotient `pi` of s3-l2.

This leaf is the **counting** part of strategy C(iv). It is not the first rung (`FR1`, the
sibling [b4-x-integration-p2-equality](b4-x-integration-p2-equality.md)), not the rational
quotient (s3-l2), and not the parabolic-manifold dimension window or the two-quantifier
classification (other leaves). It attacks the count and the arc inputs.

## 1. The unreduced count is false

**Theorem 1.** Assume J2. Let `x0` be a rational planar start in `Sigma`, centre of mass at rest
at the origin, not all position and velocity vectors zero. Let `P >= 1` bound the numerators and
the common denominator `D` of its coordinates. Then for `H >= 36 P`, `Sigma` has at least
`H/(256 P)` rational points of height at most `H`. So no bound `c(eps) H^eps` holds for any
`eps < 1`.

**Proof.** For coprime integers `1 <= b < a`, put `n = a^2 + b^2`, `cos t = (a^2 - b^2)/n`,
`sin t = 2ab/n`; this is an exact rotation (`pythagorean_rotation_is_exact`), and distinct
fractions `b/a` give distinct angles in `(0, pi/2)`. A rotation by a nonzero angle less than
`pi` moves every nonzero vector, and distinct rotations differ by one, so the images of `x0` are
distinct points of `Sigma` (J2). A rotated coordinate is
`((a^2 - b^2) p - 2ab p')/(n D)`. Its numerator is at most `((a^2 - b^2) + 2ab) P <= 2 n P`
(`a_rotated_coordinate_is_at_most_twice_n_times_P`), its denominator at most `n P`, so its
height is at most `2 n P` (`the_rotated_point_has_height_at_most_H`).

Count pairs. With `M = H/(2P)` and `L = floor(sqrt(M/2))`, `a, b <= L` gives `n <= 2 L^2 <= M`
and height `<= H`. Among the `L^2` ordered pairs in `[1, L]^2`, those with a common prime `p`
number at most `(L/p)^2`, and `sum over primes of 1/p^2 <= 1/4 + sum_{n >= 3} 1/(n(n-1)) = 3/4`
(`telescoping_term`), so at least `L^2/4` pairs are coprime. Only `(1,1)` is coprime on the
diagonal and the rest split evenly by `b < a`, so at least `(L^2/4 - 1)/2 >= L^2/16` pairs have
`b < a` for `L >= 3` (`coprime_pairs_below_the_diagonal_are_many`). With `L^2 >= M/8`, the count
is at least `M/128 = H/(256 P)` (`the_unreduced_count_is_linear_in_H`). For `eps < 1`, `c H`
beats `c' H^eps` for large `H` (`a_linear_count_beats_every_power_below_one`). QED

The program also checks a concrete instance (`a_concrete_unreduced_count`): `H = 10^4`, `P = 2`
gives `L = 35` and at least `1225/16 > 19` points. A linear lower bound is enough; the Kepler
scaling by rational `mu` gives more.

**Consequence.** The count must be of `G`-orbits. This is the corrected object of Section 2.

## 2. The quotient and the height bookkeeping

**Lemma 2.** Assume J6. Let `pi` be the quotient map of s3-l2. Then `pi` is polynomial over `Q`,
injective on `Sigma/G`, and `height(pi(x)) <= c height(x)^72`. Hence:

(a) the number of `G`-orbits of rational starts in `Sigma_C` equals the number of distinct
`pi`-images of rational starts in `Sigma_C` (`an_injective_quotient_counts_orbits`);

(b) a start of height at most `h` has `pi`-image of height at most `c h^72`, so a `PW` count at
height `c h^72` is a count at height `h` with the exponent renamed
(`a_fixed_height_power_composes`, `the_count_exponent_is_renamed_eps`).

**Proof.** (a) `pi` is injective on `Sigma/G`, so distinct orbits give distinct images; the
orbit count is at most the image count, and every image of a rational start is rational (`pi` is
over `Q`). (b) `height(pi(x)) <= c h^72`; `PW` at height `H = c h^72` gives `c' H^eps =
c' c^eps h^(72 eps)`, and `72 eps` is an arbitrary positive exponent. QED

## 3. Definability: compact box and cone

**Lemma 3.** Assume J4 (OMIN).

(a) **Compact box.** Let `C` be a compact subset of `D° x (S0', infinity)`. By J3 (`L1-AN`),
`v*` is analytic on a neighbourhood of `C`, so `v*|_C` is a restricted analytic function. The
state-to-data map is analytic on a neighbourhood of the compact set of states over `C`. Hence
`Sigma_C = {v = v*(d, S)}` is definable in `R_an`, and `pi(Sigma_C)` is definable.

(b) **Cone.** Let `D'` be a compact subset of `D°` and `x = S^(-1/2)`. Assume `SUM-DEF`: the
function `(d, x) -> y*(d, x)` on `D' x (0, x1]` is definable in some o-minimal expansion `R*` of
`R_an`. Then `Sigma_{D', cone}` is definable in `R*`, and so is its `pi`-image.

**Proof.** (a) Cover `C` by finitely many closed boxes inside the domain of `v*`; on each,
`v*` is a restricted analytic function, definable in `R_an`. The state coordinates are the
inner Kepler data and phase (analytic), `S = |Y|`, `v = Y.V/|Y|`, `b = Y x V`, all definable;
`Sigma_C` is defined by `v = v*(d, S)`. Images by the polynomial `pi` of definable sets are
definable. (b) On `D' x [S1', S2]`, `L1-AN` gives analyticity; on `x in (0, x1]`, `SUM-DEF`
gives definability; the state-to-data map is definable (the outer data are semialgebraic in the
state together with `x`). QED

This is s3-l4's Theorem 2, restated. It removes the "leaf pile-up" obstacle for `Sigma` in the
H16 family: H16 (c) gives one critical speed per base point, so `Sigma_C` is a single graph.

## 4. The corrected count

**Theorem 4a (per box).** Assume Lemma 3(a), `H-ARC` for `C` (`pi(Sigma_C)` has no connected
infinite semialgebraic subset) and `PW`. Then for every `eps > 0` there is `c(eps, C)` such that
the number of `G`-orbits of rational starts in `Sigma_C` whose `pi`-image has height at most `h`
is at most `c(eps, C) h^eps`.

**Proof.** By Lemma 3(a), `X = pi(Sigma_C)` is definable. By `H-ARC`, `X^alg` is empty, so
`X^tr = X`. Apply `PW` at height `h`: `#X^tr(Q, h) <= c' h^eps`. By Lemma 2(a) the orbit count
is at most this. QED

**Corollary 4a' (start height).** Under the same hypotheses, the number of `G`-orbits of
rational starts in `Sigma_C` of height at most `h` is at most `c(eps, C) h^(72 eps)`.

**Proof.** A start of height at most `h` has `pi`-image of height at most `c h^72` (Lemma 2(b));
apply Theorem 4a with `h` replaced by `c h^72` and rename `72 eps` as `eps`. QED

This is the corrected statement of s3-l4's Theorem 3 (which states the `h^(72 eps)` form).

**Theorem 4b (one constant over all `S`).** Assume Lemma 3(b), `H-ARC` for the cone and `PW`.
Then for every `eps > 0` there is one `c(eps)`, with no condition on `S`, such that the number of
`G`-orbits of rational starts with data in `D'`, `S >= S1`, on `Sigma`, of height at most `h`, is
at most `c(eps) h^(72 eps)`.

**Proof.** `Sigma_{D', cone}` is one definable set (Lemma 3(b)); its `pi`-image is definable and
(unbounded) has empty algebraic part by `H-ARC`. `PW` applies to it as an unbounded set, giving
one constant. QED

Theorem 4b is s3-l4's Theorem 4, in the `h^(72 eps)` (start-height) form; the `h^eps`
(image-height) form is the same statement with `h` rescaled.

## 5. No emptiness follows

**Theorem 5.** The count theorems 4a and 4b are **upper** bounds. They decide neither that `Z`
is empty nor that it is non-empty.

**Proof.** The bound has the form `N <= c h^eps` with `c > 0`. The value `N = 0` satisfies it
(`an_upper_bound_allows_zero_points`), and `N = 1` satisfies it once `c h^eps >= 1`
(`an_upper_bound_allows_one_point`); the two disagree on emptiness
(`an_upper_bound_decides_neither_emptiness_nor_nonemptiness`). `PW` gives only the *existence* of
a finite constant, never a value or a lower bound, so the constant is not known to be `0` and the
bound never forces `N = 0` (`a_positive_bound_does_not_force_zero`). QED

So a set with `c h^eps` rational points can be empty or infinite. `c3-p2` stays undecided, as
s3-l4 section 8 says. This is the "no-emptiness caveat" of `r84`.

## 6. The trichotomy of a semialgebraic arc

**Theorem 6.** Let `A` be a connected infinite semialgebraic subset of the conical reduced
`Sigma`. Then `A` contains a semialgebraic arc `gamma`, and `gamma` is one of:

(i) an **orbit arc** — tangent to the flow everywhere, hence (J7) a piece of one orbit;
(ii) an **arc to infinity** — `S -> infinity` along it;
(iii) a **bounded transverse arc** — `S` bounded, and `gamma` transverse to the flow somewhere.

**Proof.** `A` is semialgebraic of dimension at least 1, so by cell decomposition (J8) it
contains a semialgebraic arc `gamma`. At each regular point of `gamma` where the flow vector is
nonzero, the tangent is parallel to the flow (tangent) or not (transverse); there is no third
case (`a_regular_arc_point_is_tangent_or_transverse`). If `gamma` is not transverse at any point,
it is tangent everywhere (`an_arc_not_transverse_anywhere_is_tangent_everywhere`), hence (J7) a
piece of one orbit: case (i). If `gamma` is transverse somewhere, then by openness of
transversality (J7) it is transverse on an open subarc `gamma_0` of `gamma`; the classification
below applies to `gamma_0`, and the exclusions of Section 7 are stated so that a bounded
transverse `gamma_0` is forbidden wherever the rest of `gamma` goes. If `S` is bounded on
`gamma_0`, case (iii); if `S -> infinity` along `gamma_0`, case (ii). A tangency at isolated
points only leaves transverse open subarcs between them, so it still falls in case (iii) or (ii).
QED

The case list covers every arc (`the_three_arc_types_cover_every_arc`).

## 7. `H-ARC` reduces to `TRANSVERSE_CONE` (and `DIV` on the cone)

**Theorem 7a (bounded box).** Assume Theorem O of s3-l3 (J5) and `TRANSVERSE_CONE`. Then
`H-ARC` holds on a compact box `C` of bounded `S`: `pi(Sigma_C)` has no connected infinite
semialgebraic subset.

**Proof.** Suppose `A` is one. By Theorem 6 it contains an arc `gamma`. On a bounded box `S` is
bounded, so case (ii) cannot occur. Case (i) is an orbit arc, excluded by Theorem O. Case (iii)
is a bounded transverse arc, excluded by `TRANSVERSE_CONE`. All cases are excluded. QED

**Theorem 7b (unbounded cone).** Assume Theorem O, Theorem I of s3-l3 (J5), `DIV` and
`TRANSVERSE_CONE`. Then `H-ARC` holds on the cone.

**Proof.** Same as 7a, except case (ii): an arc to infinity with inner-data limit `d_inf` in the
chart interior is excluded by Theorem I (the ladder series is algebraic along it) together with
`DIV` (it is not). QED

**Caveat on 7b.** Theorem I needs `d_inf` in the chart interior (the `ecc > 0` chart). An arc to
infinity whose inner data tend to the boundary (zero eccentricity) is not covered by the current
`DIV` statement; it is a small open sub-case of the to-infinity exclusion. On a fixed compact box
`C` the eccentricity is bounded below, so 7a has no such caveat. This is why the **per-box** count
4a needs only `TRANSVERSE_CONE` (with O), while the **global** count 4b also needs `DIV` and the
boundary caveat.

**On the summary's "`H-ARC` (= l3's `TRANSVERSE` cone)".** This is accurate for a bounded box
(given Theorem O, which is proved): `H-ARC` = `TRANSVERSE_CONE` + O there. For the unbounded cone
it is not the whole story: `H-ARC` = `TRANSVERSE_CONE` + O + (I with `DIV`). The program checks
the Boolean assembly (`H_ARC_follows_from_the_three_exclusions`,
`an_orbit_arc_is_excluded_by_ODE_uniqueness_and_theorem_O`).

## 8. One constant over all `S` needs `SUM-DEF`

**Theorem 8.** Per-box constants `c(eps, C_k)` from Theorem 4a do **not** give a bound
`c(eps) h^eps` uniform over all `S`. One constant over all `S` needs `SUM-DEF` (or a uniform
bound on the constants, which `PW` does not give).

**Proof.** Cover the cone by dyadic boxes `C_k` with `S in [2^k, 2^(k+1)]`. A rational start of
height at most `h` has `S <= c h` (`S_is_bounded_by_a_multiple_of_the_height`), so at most
`K(h) = O(log h)` boxes hold one. The total is at most `sum_{k <= K(h)} c_k h^eps`. `PW` gives
no relation between the `c_k` (each is ineffective). If `c_k = 2^k`, the sum is at least
`2^K h^eps` with `2^K = h` (`the_dyadic_lower_bound_grows_like_two_to_the_K`), i.e. `h^(1+eps)`,
which exceeds `C h^eps` for every fixed `C` once `h > C`
(`dyadic_box_constants_are_not_uniform`). So no global constant follows from the per-box ones.
`SUM-DEF` gives one definable set, hence one application of `PW` and one constant
(`one_definable_set_gives_one_constant`). QED

## 9. Corrections to the summary

1. **"`H-ARC` (= l3's `TRANSVERSE` cone)".** Accurate for a bounded box (given Theorem O);
   incomplete for the unbounded cone, where the arc-to-infinity case adds Theorem I and `DIV`
   (Section 7).
2. **"the proposed proof's main input (no semialgebraic arcs) is false in the first-order
   model".** The false-in-the-model input is the **nonzero beyond-all-orders amplitude**, not the
   no-arc statement. s3-l3 section 4 and s1-l5 C1 show that in the first-order model the
   one-sided defect is the Borel sum of its own series, with no Stokes constant; that closes the
   proposed route to non-algebraicity. The no-arc statement itself is **not** refuted: it is
   reduced to `TRANSVERSE_CONE`, `DIV`, `DEF_INF` (Sections 6 and 7). The corrected replacement
   for the beyond-all-orders input is `DIV`, a statement about the whole divergent series.
3. **"the unreduced count (>= H/(256P)) is false".** Precisely: `Sigma` has at least `H/(256 P)`
   rational points once one rational start exists, so the unreduced sparsity bound is false
   (Theorem 1). The lower bound is what is true; the upper bound is what fails.

## 10. Residual ledger

**`r83` — the five arc sorries of s3-l3.** `--sorries` on s3-l3 lists exactly AN, TRANSPORT,
TRANSVERSE_CONE, DIV, DEF_INF.

| Sorry | Disposition |
| --- | --- |
| `AN` | = `L1-AN`, proved-conditional in s3-l1 (on H16, BFM). An input, not an obstacle. |
| `TRANSPORT` | Needed only for starts that reach `Sigma` after a flow (outside the cone). In the cone, not needed (s3-l3 I3). Open outside the cone. |
| `TRANSVERSE_CONE` | **Open.** Genuine residual. No route known (s3-l3 section 7). |
| `DIV` | **Open.** Genuine residual; needed only for the unbounded cone. Evidence only (s1-l5 section 5, model). |
| `DEF_INF` | = `SUM-DEF`. **Open.** Needed only for one constant over all `S` (Section 8). |

**`r84` — the Pila-Wilkie stack of s3-l4.** `--sorries` on s3-l4 lists exactly PW, L1-AN, OMIN,
H-ARC, SUM-DEF, FLOW-T, S-PF.

| Sorry | Disposition |
| --- | --- |
| `PW` | Quoted (BJST introduction, read by s3-l4). An input. |
| `L1-AN` | = `AN` above. Proved-conditional input. |
| `OMIN` | Textbook. An input. |
| `H-ARC` | **Reduced** to `TRANSVERSE_CONE` + O (bounded box) / + I + `DIV` (cone). Theorem 7. |
| `SUM-DEF` | **Open.** Needed only for one constant over all `S`. Theorem 8. |
| `FLOW-T` | Needed only for P2 proper (orbits reaching `Sigma` later), per `T`. Not here. |
| `S-PF` | Needed only for an effective constant (BJST Theorem 1.1). Not here. |

So `r83` and `r84` are **resolved to named inputs**: the count is Pila-Wilkie; the genuine open
mathematics is `TRANSVERSE_CONE`, `DIV` and `SUM-DEF`, plus the base inputs `L1-AN` (on H16,
BFM), `PW` and `OMIN`.

## 11. Verdict

- **As posed (unreduced): false.** Theorem 1.
- **Corrected, per box `C`: Theorem 4a.** Holds under `L1-AN`, `OMIN`, `H-ARC`, `PW`. By
  Theorem 7a, `H-ARC` on a bounded box needs only `TRANSVERSE_CONE` (with Theorem O).
- **Over all `S`: Theorem 4b,** under `SUM-DEF` in addition. `SUM-DEF` is a real
  quasi-analyticity question (s3-l4 section 5), split into SUM-1 and SUM-2; neither shown.
- **No emptiness.** Theorem 5. `c3-p2` stays undecided.
- The residual open mathematics is exactly `TRANSVERSE_CONE`, `DIV` and `SUM-DEF` (with the
  boundary sub-case of 7b), on top of the base inputs `L1-AN`, `PW`, `OMIN`.

This is sparsity, not emptiness. It is the existence-side arithmetic obstruction S3 promised,
restricted to where S1 needs it.

## 12. What the program checks

```sh
uv run chemlean three_bodies/leaves/b4-p-parabolic-c8-pila-wilkie-sparsity.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-p-parabolic-c8-pila-wilkie-sparsity.chem.py
```

Result, recorded exactly:

- `uv run chemlean`: `not finished (34 theorems; resting 8 on sorry, 13 on assumptions)`. No
  false claim. The 13 "assumptions" are the stated hypotheses of the arithmetic theorems
  (`given(...)`), as elsewhere in the leaves.
- `--sorries` lists exactly the 8 named interfaces: `pila_wilkie_PW`,
  `l1_an_sigma_is_a_real_analytic_graph`, `omin_restricted_analytic_sets_are_definable`,
  `theorem_O_no_semialgebraic_orbit_arc`, `theorem_I_arc_to_infinity_forces_algebraicity`,
  `transverse_cone`, `div_ladder_not_algebraic`, `sum_def_sigma_definable_up_to_infinity`. No
  other step rests on one.
- `uv run ruff check` and `uv run ruff format --check` pass on the program.
- No float run is used. `general_theorem.chem.py --sorries` was not run: no file there changed.

The leaf was not independently checked by a second agent. Under the strict rule it is **not
closed**: `TRANSVERSE_CONE`, `DIV`, `SUM-DEF`, `L1-AN` (H16, BFM), `PW` and `OMIN` are open or
read-only, so `strict_closed=false`.
