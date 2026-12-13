# r2-g6-r-ch-use-of-degree-and-height-tradeoff

Serves node R of `LEAF_B.md`, through the hypothesis (CH) of
[r3](r3-grid-approximation.md). Kind: new math.

Status: **refuted as posed, reduced for the rest** (adversarial check: error of (2.1) corrected to `R^-1/2`, phase-rate join restated, (d) restricted to `D = 1`). The expansion the question
assumes does not exist, because X(R) carries a fast phase that the limit data do
not contain. If it did exist, it would give approximants with error exponent
`C' = H/d_S + 1/2` for height exponent `H`. That is slope at most 1. The
exponent chain needs slope above 2. So the dynamics gives no extra
approximation of the kind (CH) needs. What is left is one precise statement
about an unknown real constant (section 6).

Files: this note and `r2-g6-r-ch-use-of-degree-and-height-tradeoff.chem.py`
(`uv run chemlean` says "not finished, 12 theorems, 5 resting on sorry"; the
five sorries are listed in section 7).

## Joins made by reading, and sources

- J1. [Note 41](../notes/41-b-matched-limits.md) section 2: **read.** I use one
  sentence: the limit Z = (e, h, s, A) exists on an unending leg and "there is
  no binary phase in Z". The bounds (2) there are read, not re-derived.
- J2. [r1](r1-parabolic-asymptotics.md): read. Used for: s, A, E_in converge at
  rate `R^-3/2`, the limit binary is an ellipse (`e_inf < 1`), `R(t) =
  (9K/2)^(1/3) t^(2/3) + O(1)`. Its hand joins J1 to J4 carry over.
- J3. [r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md)
  section "What this says about node R": read. It says no source of approximate
  low-height records is given. This leaf confirms that and says why.
- J4. [r3](r3-grid-approximation.md) (grid, (CH), corrections A to E): read.
- J5. [r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md): read. I use
  its result `C(H) > 2H + 5` (planar), `> 2H + 6` (space), for every `D >= 1`.
  That result is a hand proof with two named sorries there; it is conditional.
  Note 132 is read through those leaves.
- J6. Weil height rules, `H(alpha) <= 2^d e^(d h)`, the count of algebraic
  numbers, Fejer / van der Corput equidistribution, Borel-Cantelli: textbook,
  **quoted from memory, not read.** All five are named sorries in the program.
- J7. The phase rate `M' = n_inf + O(R^-2)` and the form of `X(R)` in section 2
  are by hand, not checked by a program.
- J8. One exact run (Python `fractions`, `R` = 101, 1009, 10007, `N` = 2..7,
  rational `a_k`, not kept in the repository): the naive height exponent of
  `S_N` was about `N - 1 + small`, error exponent `N/2`. Evidence for section 4,
  not proof.
- No float run is used.

## 1. The question, made precise

For a zero-speed departure let `X(R)` be the four numbers (1) of note 132 at the
integer radius `R`. Question: is there, for each large integer `R`, an algebraic
four-tuple of entry degree `<= D` and entry height `<= R^H` within `R^-C'` of
`X(R)` with `C' > C(H)`, where `C(H)` is the constant of note 132? If yes, then
by [r3](r3-grid-approximation.md) section 3 (with `C'` in place of the grid
exponent) the visit is impossible, and node R closes for that case.

The proposed source: an expansion `X(R) = sum_k a_k R^(-k/2)` with algebraic
`a_k`, built from the limit data `(q_inf, u_inf, s_inf)`, whose partial sums have
height `R^H` and error `R^(-(1+delta)H)`.

Two facts decide it. Section 2: no such expansion. Section 4: even if there were
one, the numbers do not work. Sections 3 and 5 say what the dynamics does give.

## 2. X(R) is a fast phase, not a power series

Setting: planar, noncircular limit (`e_inf > 0`), zero-speed departure, NOHIT.
This is the case of node R.

By r1 (b), (c) the inner elements converge: `a`, `e`, `omega` tend to limits
with error `O(R^-3/2)`. The inner mean anomaly `M` advances at the rate
`n_inf + O(R^-2)`, where `n_inf = sqrt(m / a_inf^3)` (J7, by hand: the mean
motion is a function of `E_in`, which converges at `R^-2`; direct perturbation terms
of the phase rate are not bounded here). A rate `O(1/t) = O(R^-3/2)` would only give
`M = n_inf t + O(log t)`, with no constant; the form below needs the `R^-2` rate.
So at the crossing of radius `R`,

    X(R) = Gamma(M(R)) + O(R^-1/2),                                    (2.1)

where `Gamma` is the closed curve of (q, u) on the limit Kepler orbit, written
in the limit axes. The axes `e = Y/R` converge only at `theta(R) = theta_inf + O(R^-1/2)`,
so that is the error of (2.1) (`O(R^-3/2)` only in axes rotated with `theta(R)`;
the transverse part of `V` is `O(R^-1)` by r1 (c)). Nothing below needs more than
`o(1)`. `M(R) = n_inf t(R) + const`
with

    t(R) = c R^(3/2) + c1 R^(1/2) + c2 R^(-1/2) + ... + tau,           (2.2)

the first coefficients from `dt = dR / R'` and r1 (a),(c). `tau` is a real
constant of integration: the time at which the outer leg is at `R = 0` in the
asymptotic clock.

**Claim 2.1.** `tau` is not part of the limit data. Note 41 section 2 says so
for the whole of Z: "there is no binary phase in Z". The limit of the elements
fixes `Gamma` as a curve, not the position on it.

**Claim 2.2.** `X(R)` has no limit as `R -> infinity` through integers. Reason:
`M(R+1) - M(R) ~ (3/2) n_inf c R^(1/2) -> infinity`, and `n_inf t(R)` mod `2 pi`
is equidistributed (Fejer, van der Corput; sorry `x_of_r_has_no_limit_along_integers`,
quoted, and the oscillating tidal terms of `t(R)` are not shown to keep
the hypothesis). If so, `X(R)` is dense on `Gamma`.

So the question's premise, "the asymptotic expansion of X(R) in `R^(-1/2)` with
algebraic coefficients", is **false as stated**: a convergent expansion needs
`X(R)` to converge. The corrected form is (2.1), with the phase kept as the
variable. The coefficients of the slow part are algebraic functions of the limit
data. The phase `M(R)` is not.

Remark. Even if all of `(q_inf, u_inf, s_inf)` and `tau` were algebraic, the
phase `n_inf t(R)` and the eccentric anomaly `E` of a point of `Gamma` are tied
by Kepler's equation `E - e sin E = M`. An algebraic point of `Gamma` with
`E != 0` has transcendental `E` (Hermite-Lindemann), hence transcendental `M`.
So exact algebraic records on `Gamma` need `tau` to be a very special
transcendental number. Nothing in the notes supplies it. (Standard; quoted.)

## 3. What the dynamics does give: a curve, and algebraic points on it

`Gamma` is an algebraic curve over a number field if the limit data are
algebraic: `q` lies on the ellipse, and `u` is determined by `q` through the
energy and the spin (`u_r^2 = ...`, `u_theta = s / |q|`). The ellipse has the
rational parametrisation by `t = tan(E/2)`, with `cos E = (1 - t^2)/(1 + t^2)`.
A point of `Gamma` from `t = a/b` has height about `T^2` where `T = max(|a|,b)`.

Count: height `R^H` allows `T = R^(H/2)`, about `T^2 = R^H` points of `Gamma`,
spaced `R^-H` on average. So the algebraic points **on Gamma** are no denser than
the grid points of r3: error `R^-H` at height `R^H`, slope 1. The curve gives no
gain over Dirichlet. (Hand count, not a theorem here.)

## 4. If the expansion existed, the tradeoff would still be slope at most 1

(`d_S` below is `[K(rho):Q]`, which is 1 or 2 only for `K = Q`; in general at most
`2d`, and (4.1) holds for any `d_S >= 1`.) Suppose, against section 2, that `X(R) = S_N + O(R^(-N/2))` with
`S_N = sum_{k<N} a_k R^(-k/2)` and `a_k` in a number field `K` of degree `d`.
Write `rho = sqrt R`. Then `S_N` lies in `K(rho)`, which has degree `<= 2d`.

Weil height, place by place. At a finite place `max(1, |S_N|_v) <=
max(1, max_k |a_k|_v) max(1, |rho^-1|_v)^(N-1)`. At an archimedean place the
same with a factor `N`. Summing,

    h(S_N) <= log N + h(1 : a_0 : ... : a_{N-1}) + ((N-1)/2) log R.

The constant `c0 = h(1 : a_0 : ...)` does not depend on `R`. (This is linear in
`N`. Adding term by term would give `N^2`.) So with `eta = (N-1)/2` the Weil
height exponent is `eta`, and the error is `R^-N/2 = R^-(eta + 1/2)`.

Naive height, as in notes 123 and 132: for `S_N` of degree `d_S` one has
`H(S_N) = R^(d_S eta + O(1))` up to constants (`H <= 2^d e^(d h)`, and the
reverse up to `sqrt(d+1)`). So `H = d_S eta` and

    C' = N/2 = H/d_S + 1/2.                                            (4.1)

Theorems `error_exponent_against_naive_height_exponent` and
`expansion_route_stays_below_two_h_plus_five` check (4.1) and `C' <= H + 1/2 <
2H + 5`. For `R` not a perfect square and odd terms present, `d_S = 2`, so `C' =
H/2 + 1/2`, which is **below** the grid exponent `H` when `H > 1` (theorem
`a_degree_two_expansion_is_worse_than_the_grid`). The sample run J8 agrees: the
height exponent was about `N - 1`, the error exponent `N/2`.

Using the grid on the tail `R^(N/2)(X - S_N)` does not help: a denominator `Q =
R^s` raises the height exponent by `s` and the error exponent by `s`. Slope 1
again.

**Proposition 4.2 (slope).** The needed `C' > C(H) > 2H + 5` (J5) is a slope
of at least 2 in `H`. Any tradeoff `C' = s H + c` with `s < 2` is below `C(H)`
for `H >= (c - 5)/(2 - s)` (theorem
`a_tradeoff_with_slope_below_two_cannot_beat_the_chain`). Expansion in powers of
`R^(-1/2)` has slope `1/d_S <= 1`.

So the answer to "does the expansion give approximants of height `R^H` at
distance `R^-(1+delta)H`": at best `delta = 1/(2H)`, an additive `1/2` in the
exponent, for `d_S = 1`; for `d_S = 2`, no. In neither case `C' > C(H)`.

## 5. What a phase-aware approximant needs, and why nothing forces it

Section 2 suggests the correct expansion: `X(R) = sum_{k<N} R^(-k/2)
Gamma_k(M(R)) + O(R^(-N/2))`, with `Gamma_0 = Gamma` and `Gamma_k` curves with
algebraic data. To use it at an integer `R` one would need `M(R)` itself close to
a phase at which `Gamma_k` is algebraic. That is a condition on `tau`.

**Model count (proved by hand given the named sorries).** Replace the departure
by the family `X_R(phi) = Gamma(phi + m_R)`, `phi` in the circle, where `Gamma`
is `C^1`, injective with `Gamma' != 0`, and `m_R = n_inf c R^(3/2) + ...` is the
known part of the phase. Fix `H > 0`, `D >= 1`, and `C' > (D+1) H + 1`. Then for
Lebesgue-almost every offset `phi`, only finitely many integers `R` have an
algebraic four-tuple of entry degree `<= D` and entry height `<= R^H` within
`R^-C'` of `X_R(phi)`.

Proof. Pick a coordinate `x_i` with `|x_i'| >= g0/2` on an arc (the arcs cover
the circle, since `Gamma' != 0`). Algebraic numbers of degree `<= D`, height
`<= T`: at most `D (2T+1)^(D+1)` (roots of integer polynomials). Each ball of
radius `eps` around one of them has preimage of length `<= 4 eps / g0` on the
arc. So the bad offsets for the integer `R` have measure `<= c R^((D+1)H - C')`.
This is summable exactly when `C' > (D+1) H + 1` (theorems
`borel_cantelli_exponent_for_rational_tuples` and the threshold theorem).
Borel-Cantelli finishes. QED, given sorries `count_of_low_height_algebraic_numbers`
and `borel_cantelli_for_a_translated_curve`.

For `D = 1` the threshold is `2H + 1`, and the chain gives `C(H) > 2H + 5`, a
margin of 4 in the exponent. So for rational four-tuples (allowed in every `D`)
the offsets that give even one `R` at the exponent `C(H)` form a null set, in
the model. For `D >= 2 + 4/H` the threshold `(D+1)H + 1` can exceed the chain
bound `2H + 5`, and the count does not settle it (theorem
`the_threshold_for_degree_d_is_not_below_the_chain_for_large_d`). The lower
bound on `C(H, D)` for large `D` is not in the notes (the chain leaf proves it
for the family that contains the grid, so `C(H,D) >= C(H,1)` only).

**What this does and does not say.** It is a statement about a family, not about
the one departure. The departure fixes `tau`. The model says: nothing in the
algebraic data makes `tau` land in the null set. It does not say `tau` is outside
it. This matches r2 note 2: the notes give no source of approximate low-height
records, and the dynamics gives none either.

For node R this means: (CH) is false (exponent-chain leaf) and the grid cannot
be replaced by the expansion of the true record. The route "contradiction at
every large `R` from approximants" is closed. A different route is needed, as
the exponent-chain leaf also said.

## 6. The corrected statement and what is left

**Corrected claim (proved by hand, conditional on section 7).** For a zero-speed
departure with `e_inf > 0`:

- (a) `X(R) = Gamma(M(R)) + O(R^-1/2)` with `M(R) = n_inf t(R) + const`, and
  the constant is not determined by the limit data (note 41).
- (b) The expansion in `R^(-1/2)` with `R`-independent algebraic coefficients
  does not exist; `X(R)` is dense on `Gamma` (Fejer, quoted).
- (c) A hypothetical expansion would give `C' = H/d_S + 1/2 <= H + 1/2`, not
  `C' > 2H + 5`.
- (d) In the model with a free offset, **for `D = 1` only** (for `D >= 2 + 4/H`
  section 5 does not settle it), rational approximants at exponent
  `C(H)` occur for only finitely many `R`, for almost every offset.

**Reduced to one precise statement (W).** Let `tau` be the clock constant of
(2.2) for a zero-speed departure from a rational start. For some `H`, `D`,
there is an integer `R >= R0` and an algebraic four-tuple of entry degree `<= D`
and entry height `<= R^H` within `R^-C(H,D)` of `X(R)`. By section 5, W is a
Diophantine condition on `tau` (a null set in the model). The dynamics gives no
way to decide it. This is a statement about the departure's own transcendental
data. It is not provable from the notes, and its negation is not provable
either, without knowing `tau`.

**Not claimed.** I do not show that a zero-speed departure from a rational
start exists. I do not show that `tau` is generic. W could hold for a special
departure. Then node R would have an approximant for that departure only.

## 7. Named sorries (program) and hand joins

- `weil_height_of_a_truncated_sum`: place-by-place bound and `H <= 2^d e^(d h)`.
- `the_phase_is_an_extra_real_constant`: form (2.1), (2.2), phase rate (hand).
- `x_of_r_has_no_limit_along_integers`: Fejer, van der Corput. Quoted.
- `count_of_low_height_algebraic_numbers`: roots of integer polynomials.
- `borel_cantelli_for_a_translated_curve`: inverse Lipschitz on arcs.
- Not in the program: (i) the exponent chain `C(H) > 2H + 5` is the hand result
  of its own leaf; (ii) the algebraic nature of `Gamma` (section 3) and the
  count of its low-height points; (iii) the Hermite-Lindemann remark in 2.
- The spatial case is not treated; the planar noncircular case is the one here.
  The circular limit (`e_inf = 0`) has `Gamma` a circle, `A -> 0`, and the
  rotation of `q` relative to `e` is the fast phase too; r6 covers its other
  issues.

Checks run: `uv run chemlean` and `--sorries` on the program only.
