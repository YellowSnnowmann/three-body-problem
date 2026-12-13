# c3-p2-s3-l4. Pila-Wilkie sparsity of rational points on Sigma

Serves core problem c3-p2 (node P2), strategy S3, lemma l4. Kind: correction and reduction.

Status: **reduced, with a corrected statement.** The lemma as posed (unreduced count) is
**false**. The reduced count is a direct use of Pila-Wilkie once two inputs hold:
definability and no semialgebraic arc. This round narrows the first input a lot, and
locates the obstacle more exactly. Nothing is proved about the real system without
hypotheses. No emptiness follows.

Program: [the program](c3-p2-s3-l4-pila-wilkie-sparsity.chem.py) (16 theorems: 9 checked,
2 of them under stated assumptions, and 7 named sorries).

## Joins by reading, and sources

| Source | Status | Used for |
| --- | --- | --- |
| Binyamini, Jones, Schmidt, Thomas, arXiv 2301.09883 (JEMS), abstract and introduction to Theorem 1.1 | **read** for this note (arXiv text) | The statement (PW) of Pila-Wilkie. It is stated for any definable `X` in `R^n`, with no boundedness. Theorem 1.1 (sub-Pfaffian, effective). |
| Pila, Wilkie, Duke 2006 | **not read** | Only through the BJST text. |
| Binyamini, Novikov, Zak, Annals 2024 | **quoted** (named in BJST) | Nothing rests on it. |
| Baldoma, Fontich, Martin, arXiv 1702.05961 (DCDS 2017), "Gevrey estimates for one dimensional parabolic invariant manifolds" | **abstract and the excerpt of section 4.3 read** (search result text) | Section 5: the parabolic manifolds of infinity in the Sitnikov problem and in the restricted planar problem are at least 1/3-Gevrey (Corollary 4.4), conjectured exactly 1/3-Gevrey (Conjecture 4.5). One-dimensional manifolds only. Nothing is proved from it here. |
| van den Dries, Speissegger, Proc. LMS 81 (2000), "The field of reals with multisummable series and the exponential function" | **abstract read** | Section 5: `R_G` (multisummable series) is o-minimal. I did not read which functions of several variables it contains. |
| Rolin, Sanz, Schafke, Proc. LMS 2007 (arXiv math/0505073), "Quasi-analytic solutions of analytic ODEs and o-minimal structures" | **abstract and the statements of Theorems 2.2 to 2.5 read** (arXiv text) | Section 5: a strongly quasi-analytic solution generates an o-minimal structure; and a non-oscillating analytic trajectory in `R^5` exists that is **not definable in any o-minimal expansion of R**. |
| Rolin, Servi, Speissegger, Canad. J. Math. 2023, multisummability for generalized power series | **abstract read** | Named only, in section 5. |
| [c3-p2-s3-l1](c3-p2-s3-l1-sigma-real-analytic.md) | **read** in full | Its corrected AN: `v*` is real analytic on `D° x (S0', infinity)`, one graph. |
| [c3-p2-s3-l2](c3-p2-s3-l2-symmetry-reduction-over-Q.md) | **read** in full | The quotient map `pi` over Q, heights `<= c h^72`, `pi` injective on `Sigma/G`. |
| [c3-p2-s3-l3](c3-p2-s3-l3-no-semialgebraic-arcs.md) | **read** in full | Theorem O (no semialgebraic arc along an orbit). TRANSVERSE stays open. |
| [r2-g5-p2-rational-points-on-sigma](r2-g5-p2-rational-points-on-sigma.md) section 1 | **read** | Rational start versus section data; P2 needs orbits that reach Sigma (its correction 1). |
| [c3-p2-s1-l3](c3-p2-s1-l3-liouville-gap-ladder.md), header | **read** (header only) | It is reduced and conditional; the "S below `C H^beta`" input is not available as a theorem. |
| o-minimality basics (restricted analytic functions are definable in `R_an`; images by definable maps are definable; a definable set has finitely many connected components; definable families) | **textbook, not looked up** | Sorry OMIN. |

Hand joins that no program checks:

- (J1) PW as quoted from BJST (sorry PW).
- (J2) `Sigma` is invariant under rotations and the Kepler scaling (Newtonian symmetry).
- (J3) The corrected AN of l1, with all its own conditions: H16, the BFM corollary (proof not
  read there), its J2 to J4 (sorry L1-AN).
- (J4) Textbook o-minimality (sorry OMIN).
- (J5) Theorem O of l3, used in section 6 for a set slightly larger than l3's.
- (J6) The prime-sum bound for coprime pairs in section 2 (the arithmetic is checked).

No float run is used.

## 0. What is new against the last attempt

The last attempt found: (1) the unreduced count fails; (2) the reduced count is PW under
H-def and H-arc; (3) local analyticity (AN) does not give H-def, because leaves can pile up;
(4) a bounded-time version. It named S-leaf (finitely many leaves) as the central open point.

This round reads l1, l2, l3, which now exist, and the literature on summability. Findings:

- **N1.** The unreduced count is at least `c H`, not only `c sqrt(H)`. So the unreduced
  lemma fails for every `eps < 1` (section 2).
- **N2. S-leaf is not an obstacle for Sigma itself.** Inside the H16 family, l1 shows that
  `Sigma` is **one** analytic graph `v = v*(d; S)`. H16 (c) gives one critical speed per base
  point. So no pile-up of leaves can happen there. On each compact box of that region,
  H-def follows from l1 and textbook o-minimality (section 3, Theorem 2). The pile-up
  problem belongs to a different set: the saturation `W` of `Sigma` by the flow. That is the
  set P2 really needs (section 6).
- **N3. Boxes in S are not needed for PW.** PW holds for unbounded definable sets. So the
  "box cover" point S-box reduces to one question at `S = infinity`: is `v*` definable up
  to `x = S^(-1/2) = 0`? This is a quasi-analyticity question (SUM-DEF), and the
  literature says it is real: analytic leaves exist that are definable in **no** o-minimal
  structure (section 5).
- **N4. For P2 proper** (orbits of rational starts that reach Sigma), the bounded-time
  version holds per `T`, Theorem O of l3 carries over to it, and a bound uniform in `T`
  **cannot** come from PW on `W` if `W` has infinitely many components in a box (section 6).

## 1. Pila-Wilkie, as used

(PW) Let `X` in `R^n` be definable in an o-minimal expansion of the real field. Let
`X^alg` be the union of all connected infinite semialgebraic subsets of `X`, and
`X^tr = X \ X^alg`. For each `eps > 0` there is `c = c(X, eps)` such that `X^tr` has at most
`c H^eps` rational points of height at most `H`. Height of `a/b` (coprime) is
`max(|a|, |b|)`; of a point, the max over the coordinates.

This is the text of the BJST introduction, which I read. It puts no boundedness on `X`.
(Also, `t -> 1/t` keeps heights, so an unbounded set reduces to bounded pieces; the program
checks the trivial core `(a/b)(b/a) = 1` in `inversion_keeps_height`.) Two points:

- Points on an infinite semialgebraic arc in `X` are not counted. An arc voids the bound
  near it.
- `c` depends on `X`. It is ineffective in general.

## 2. The unreduced statement is false

**Theorem 1.** Assume J2. Let `x0` be a rational planar start in `Sigma`, centre of mass at
rest at the origin, not all of its position and velocity vectors zero (always true on
Sigma). Let `P >= 1` bound the numerators and the common denominator `D` of its
coordinates. Then for `H >= 36 P`, `Sigma` has at least `H / (256 P)` rational points
of height at most `H`. So no bound `c(eps) H^eps` holds for any `eps < 1`.

**Proof.** For coprime integers `1 <= b < a`, put `n = a^2 + b^2`, `cos t = (a^2 - b^2)/n`,
`sin t = 2ab/n`. This is an exact rotation (`pythagorean_rotation_is_exact`). Its angle has
`tan(t/2) = b/a`, so distinct fractions `b/a` give distinct angles in `(0, pi/2)`. A
rotation by a nonzero angle less than `pi` moves every nonzero vector, and two distinct
such rotations differ by one, so the images of `x0` are distinct points. They lie on
`Sigma` by J2. A rotated coordinate is
`((a^2 - b^2) p - 2ab p') / (n D)`. Both entries are at most `n` in size
(`cosine_..._at_most_the_denominator`, `sine_..._at_most_the_denominator`), so the
numerator is at most `2 n P` and the denominator `n D <= n P`. The height is at most `2nP`.

Count pairs. Let `M = H/(2P)` and `L = floor(sqrt(M/2))`, so `a, b <= L` gives
`n <= 2 L^2 <= M` and height `<= H`. Among the `L^2` ordered pairs in `[1, L]^2`, those with
a common prime `p` number at most `(L/p)^2`. And `sum over primes of 1/p^2 <= 1/4 +
sum_{n >= 3} 1/(n(n-1)) = 1/4 + 1/2` (`telescoping_term`). So at least `L^2/4` pairs are
coprime. Only `(1, 1)` is coprime on the diagonal, and the rest split evenly by `b < a` and
`b > a`. So at least `(L^2/4 - 1)/2 >= L^2/16` pairs have `b < a`, for `L >= 3` (true once `M >= 18`, that is `H >= 36 P`)
(`coprime_pairs_below_the_diagonal_are_many`). With `L^2 >= M/8` (true for `M >= 8`, since
`L >= sqrt(M/2) - 1 >= sqrt(M/2)/2` when `M >= 8`), the count is at least
`M/128 = H/(256 P)` (`the_unreduced_count_is_linear_in_H`). For `eps < 1`, `c H` beats
`c' H^eps` for large `H`. QED

The Kepler scaling by rational `mu` gives more points still. A linear lower bound is enough.

**Consequence.** The count must be of orbits of the symmetry group `G` (rotations and
scaling), through the quotient map `pi` of l2: a polynomial map over Q with fibres the
`G`-orbits up to time reversal. On `Sigma`, time reversal is excluded by the sign of
`Y.V > 0`, so `pi` is injective on `Sigma/G` (l2, section 3). A rational state of height
`h` goes to a rational point of height `<= c h^72` (l2, section 5). l2 also shows: two
rational states in one orbit differ by a rational element of `G`. So counting the images
counts orbits, not states. That is the corrected object:

> `N_red(H)` = the number of points `pi(x)`, `x` a rational start in the region, `pi(x)` of
> height at most `H`.

## 3. Inside the H16 family: definability is not the obstacle

This replaces section 4 of the last attempt, which treated `Sigma` as a possibly infinite
union of leaves.

**Theorem 2 (conditional on L1-AN and OMIN).** Let `C` be a compact subset of
`D° x (S0', infinity)`, the region where l1 shows `v*` analytic. Let `Sigma_C` be the set of
planar states whose base data `(d, S)` lie in `C` and whose radial speed is `v*(d; S)`.
Then `Sigma_C` is definable in `R_an`, and so is `pi(Sigma_C)`.

**Proof.** By l1, `v*` is real analytic on an open set that contains `C`. So `v*`
restricted to `C` is a restricted analytic function (cover `C` by finitely many closed
boxes inside the domain), definable in `R_an`. The map from a state to its base data is
analytic on a neighbourhood of the compact set of states over `C`. That set is compact:
`S` is bounded on `C`, the inner state ranges in a compact family, the direction of `Y`
in a circle, `|b|` and `v` are bounded. The coordinates are: the inner Kepler data
`(s, A)` (polynomial), the inner phase `theta` (analytic, from the analytic circle action of
l1 section 2; use finitely many local sections, or `(cos theta, sin theta)`), `S = |Y|`,
`v = Y.V/|Y|`, `b = Y x V`. So `Sigma_C = {x : v(x) = v*(d(x), S(x))}` is defined by
restricted analytic functions, hence definable. `pi` is polynomial, so `pi(Sigma_C)` is
definable. QED

**Why this removes S-leaf here.** H16 (c) gives **one** critical speed for each base point
of the family, and l1 shows it is analytic. So `Sigma_C` is a single graph over a compact
base. It has finitely many components because `C` does. The pile-up of leaves of the last
attempt cannot occur inside the H16 family. Theorem 3 of the last attempt (a countable
union of analytic curves through every rational point) is still a correct toy, but `Sigma`
in this family is not of that shape.

**Theorem 3 (corrected l4, on a box; conditional on L1-AN, OMIN, PW, H-ARC).** Assume in
addition H-ARC for `C`: `pi(Sigma_C)` contains no connected infinite semialgebraic set.
Then for every `eps > 0` there is `c(eps, C)` with: the number of `G`-orbits of rational
starts in `Sigma_C`, whose `pi`-image has height at most `h`, is at most `c h^(72 eps)`.

**Proof.** Theorem 2 and H-ARC give `X = pi(Sigma_C)` definable with `X^alg` empty. Apply
PW with height `c h^72` (l2). Rename `72 eps` as `eps`. QED

What H-ARC still needs. l3 proves the orbit direction (Theorem O): no semialgebraic arc of
`Sigma` lies along an orbit of a final escape. `Sigma_C` is forward invariant inside the
family, so it contains orbit arcs. Theorem O shows they do not spoil `X^alg`. Arcs across the
flow (TRANSVERSE) are open. I add one remark: the Kepler limit `v*^2 = 2K/S - h^2/S^2` is
algebraic (l3, item 4). It sits at `S = infinity`, outside every compact `C`, so it does not
put an arc in `Sigma_C`. But it shows why no "generic transcendence" argument can be
cheap: the leading term of `v*` is algebraic and the corrections are not known.

## 4. The constant depends on the box

`c(eps, C)` depends on `C`, hence on the range of `S`. A rational start has `S^2` rational
and `S` unbounded over the starts. So Theorem 3 covers all rational starts only if one box
covers all `S >= S0'`. The last attempt named this S-box. Two routes:

- **Dyadic boxes.** `C_k` with `S` in `[2^k, 2^(k+1)]`. Then `N_red(h) <= sum_k c_k h^eps`
  over the boxes that hold a rational start of height `<= h`. Since `S^2` is a rational of
  height `<= c h^2`, `S <= c h`, so `k <= log2(c h)`. This needs a bound on `c_k`. PW gives
  none: the `c_k` are ineffective and unrelated.
- **One set up to infinity.** PW holds for unbounded definable sets (section 1). So if
  `Sigma` over `D' x [S1, infinity)` is definable, one constant works for all `S`. Here
  the obstacle is at `S = infinity` only. Section 5.

So S-box is replaced by a single and sharper question, SUM-DEF.

## 5. The cone S to infinity: definability at x = 0 (SUM-DEF)

Write `x = S^(-1/2)`, as in l1. The section is `x` in `(0, x1]`. l1 writes `v* = x y*`,
where `y*` comes from the BFM parametrisation `K(x', t, lambda)` by an analytic inversion
(l1, Lemma 4.1). `K` is analytic for `x'` in a complex sector with vertex `0`, not at `0`.
`x` is a semialgebraic function of the state (`x^4 = 1/|Y|^2`).

**Theorem 4 (conditional on SUM-DEF, OMIN, PW, H-ARC on the cone).** Let `D'` be a compact
subset of `D°`. Assume:

- (SUM-DEF) the function `(d, x) -> y*(d, x)` on `D' x (0, x1]` is definable in some
  o-minimal expansion `R*` of `R_an`;
- (H-ARC, cone) `pi(Sigma_{D', cone})` contains no connected infinite semialgebraic set.

Then for every `eps` there is one `c(eps)`, with no condition on `S`, such that the number of
`G`-orbits of rational starts with data in `D'`, `S >= S1`, on `Sigma`, of height `<= h`,
is at most `c h^eps`.

**Proof.** On `D' x [S1', S2]` (any compact range) l1 gives analyticity; on `x` in
`(0, x1]` SUM-DEF gives definability. The state-to-data map is definable (section 3; on
the cone the inner state is still in a compact set and the outer data are semialgebraic in
the state together with `x`). So the set is definable in `R*` (OMIN). Its `pi`-image is
definable. PW applies to it as an unbounded set. QED

**What is known about SUM-DEF.** I make no claim. The pieces I found:

- BFM 2017 (abstract and section 4.3 read): for the restricted three-body problems
  (Sitnikov, restricted planar), the parabolic manifolds of infinity are at least
  1/3-Gevrey in the McGehee variable; the field there has `N = M = 4`, as in l1. They
  conjecture "exactly 1/3-Gevrey", so these series diverge. Their result is for
  **one-dimensional** manifolds of a map. The manifold of l1 has 6 slow directions and
  parameters. **Not shown for our manifold.**
- Gevrey type is not enough. Divergent Gevrey series do not by themselves give a
  definable function. A sufficient route is **multisummability in the positive real
  direction**: then the one-variable function generates an o-minimal structure
  (`R_G` of van den Dries-Speissegger, abstract read; and RSS 2007 Theorem 2.2 with the
  remark after it, read). Even when the series is not summable along `R+` (a Stokes line on
  it), RSS Theorem 2.5 still gives o-minimality for solutions of certain irregular ODEs, under
  eigenvalue conditions I have not checked here.
- **A warning, from RSS 2007 (abstract read): there is a non-oscillating trajectory of a
  real analytic vector field in `R^5` that is not definable in any o-minimal expansion of
  `R`.** So "analytic for `x > 0`, smooth up to `x = 0`" does not give definability. SUM-DEF
  is a true extra input, not a formality.
- The parameters `(t, lambda)` matter. What is needed is a summability statement for `K`
  in `x'`, **uniform and analytic in `(t, lambda)`** on a compact set, and an o-minimal
  structure that contains such parametrised sums. I did not read whether `R_G` contains
  functions of several variables of this shape. This is open for me.

So SUM-DEF splits into two precise steps:

- (SUM-1) The formal expansion of `K(x', t, lambda)` in `x'` is multisummable (or
  `k`-summable, e.g. in `x'^3`) in the direction `R+`, with coefficients analytic in
  `(t, lambda)`, uniformly on a compact set of parameters.
- (SUM-2) Functions with the property of SUM-1 lie in one o-minimal expansion of `R_an`.

Neither is shown. If the Borel singularities lie off `R+` (one expects them on the
imaginary directions set by the inner frequency, as for time-periodic forcing), SUM-1 is
plausible. That is a guess, not a result.

## 6. P2 proper: orbits that reach Sigma

P2 asks whether the **orbit** of a rational start reaches `Sigma`, not whether the start
lies on it (r2-g5, correction 1). The relevant set is the saturation
`W = union over T >= 0 of W_T`, `W_T = {x : phi_t(x) in Sigma for some t in [0, T]}`.

**Proposition 5 (bounded time; conditional on FLOW-T, L1-AN, OMIN, PW).** Fix `T` and a
compact box `B` of starts. Assume FLOW-T: the flow `(t, x) -> phi_t(x)` is analytic and
collision free on a neighbourhood of `[0, T] x closure(B)`, and every hit `phi_t(x)` in
`Sigma` for `x` in `B`, `t <= T` lies in a compact `C` as in Theorem 2. Then:

1. `W_T ∩ B` is definable in `R_an`.
2. No semialgebraic arc of `W_T ∩ B` lies along an orbit.
3. If also `pi(W_T ∩ B)` has no transverse semialgebraic arc, then its rational points of
   height `<= H` number at most `c(eps, T, B) H^eps`.
4. If (3) holds at `T0`, it holds with the same constant for all `T <= T0`.

**Proof.** (1) `W_T ∩ B` is the projection to `x` of
`{(t, x) in [0, T] x B : phi_t(x) in Sigma_C}`. That set is defined by restricted analytic
functions and Theorem 2. A projection of a definable set is definable. (2) Let an arc `a`
lie along one orbit in `W_T`. The orbit reaches `Sigma_C` and is then a final zero-speed
escape inside the H16 family, without collisions. The proof of l3 Theorem O applies to the
whole forward orbit: analytic continuation in `t` puts it in one algebraic curve, and the
bounded, non-convergent inner motion gives a contradiction (J5). (3) PW. (4) For
`T <= T0`, `W_T ⊆ W_{T0}`. With `(W_{T0})^alg` empty, every rational point of `W_T` is
one of `W_{T0}^tr`. QED

Item (4) needs the empty algebraic part at `T0`. Without it, `X^tr` is not monotone in `X`.

**Proposition 6 (the limit of PW for P2; conditional on OMIN only).** If `W ∩ B` has
infinitely many connected components, then `W ∩ B` is not definable in any o-minimal
structure, and PW cannot be applied to `W ∩ B` itself.

**Proof.** A definable set in an o-minimal structure has finitely many components (OMIN). QED

This is a fact about the method, not about the problem. Whether `W ∩ B` has infinitely
many components is expected where orbits return many times before escaping (homoclinic
tangles), and is not shown. Then a bound over all `T` must come from elsewhere: for
example from the large-S cone (Theorem 4) together with a separate bound on how many times
an orbit can return. No such bound is in the repository.

## 7. The effective version

BJST Theorem 1.1 (read): a sub-Pfaffian `X` of format `<= k` and degree `<= d` has
`#X^tr(Q, H) <= c d^gamma H^eps`, with `c, gamma` effective from `k, eps`. To use it one
needs `Sigma_C` (or `W_T ∩ B`) sub-Pfaffian with explicit format and degree. The flow of
the Newton equations in the initial data is not a triangular Pfaffian chain as in BJST
(1.1): the variational equations couple all components. The BFM parametrisation is not
known to be Pfaffian either. This is sorry S-PF, open. The polylogarithmic (Wilkie)
bounds of Binyamini-Novikov-Zak are for restricted Pfaffian sets and `R_exp` (quoted only).
They do not apply without S-PF.

## 8. Verdict

- **As posed (unreduced): false.** Theorem 1: at least `H/(256 P)` points once there is one
  rational start, so no `c H^eps` with `eps < 1`.
- **Corrected (reduced, per box `C` in the H16 family): Theorem 3.** It holds under L1-AN
  (l1, itself conditional on H16 and BFM), H-ARC (l3's TRANSVERSE) and PW. Definability is
  no longer a separate open point inside the family (Theorem 2).
- **Over all `S` in the family: Theorem 4,** under SUM-DEF in addition. SUM-DEF is a
  real quasi-analyticity question (RSS counterexample), split into SUM-1 and SUM-2.
- **For P2 proper: Proposition 5** per `T`, with `T`-dependent constants. Proposition 6
  shows a `T`-free bound cannot come from PW on `W` if `W` piles up.
- **No emptiness.** A set with `c H^eps` rational points can be infinite, or empty. c3-p2
  stays undecided.
- The phrase "combined with S1-l3, at most `H^eps` candidates with `S <= C H^beta`" does not
  stand: S1-l3 is reduced and conditional (its header). In any case section 4 gives
  `S <= c h` for free from the height, so a cutoff in `S` adds nothing unless the constants
  `c_k` are controlled. Theorem 4 is the version that makes the cutoff unnecessary.

## 9. Smaller statements that remain

Each is precise and strictly smaller than the lemma.

- **L1-AN.** The corrected AN of l1 (rests on H16, the BFM proof, l1's J2 to J4).
- **H-ARC (TRANSVERSE).** `pi(Sigma_C)` has no connected infinite semialgebraic set off the
  flow direction. (Along the flow: done, l3 Theorem O.)
- **SUM-1, SUM-2** (section 5). Needed only for one constant over all `S`.
- **FLOW-T.** Per box and per `T`. Only for orbits that reach `Sigma` later.
- **S-PF.** Only for an effective constant.
- **PW, OMIN.** Read or textbook, not proved here.

Dropped from the last list: S-leaf (not needed for `Sigma` in the family, Theorem 2; for
`W` it is a limit of the method, Proposition 6), S-cont (contained in L1-AN on compact
`C`, as l1 gives analyticity on an open set around `C`), S-box (replaced by SUM-DEF).

## 10. What the program checks

`uv run chemlean three_bodies/leaves/c3-p2-s3-l4-pila-wilkie-sparsity.chem.py` ends
"not finished (16 theorems; resting 7 on sorry, 2 on assumptions)". Checked:

- `pythagorean_rotation_is_exact`, `cosine_numerator_is_at_most_the_denominator`,
  `sine_numerator_is_at_most_the_denominator` (heights of rotated points);
- `telescoping_term` (the bound `sum 1/p^2 <= 3/4`);
- `coprime_pairs_below_the_diagonal_are_many` (given `L >= 3`),
  `the_unreduced_count_is_linear_in_H` (given `L^2 >= M/8`);
- `a_linear_count_beats_every_power_below_one`, `scaling_keeps_the_energy_sign`,
  `inversion_keeps_height`.

`--sorries` lists 7: PW, L1-AN, OMIN, H-ARC, SUM-DEF, FLOW-T, S-PF. This file is not
`general_theorem.chem.py` and does not change its sorries; I did not run that check.
