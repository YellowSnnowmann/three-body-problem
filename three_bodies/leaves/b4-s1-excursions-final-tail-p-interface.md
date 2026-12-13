# b4-s1-excursions-final-tail-p-interface: the final-leg TAIL and the P2/P3 interface

Serves node S1 of `LEAF_B.md`. Kind: reduction. Residuals `s1-excursions-r9` (final-leg TAIL)
and `s1-excursions-r10` (the P2/P3 interface at `J_infinity = 0`).

**Status: proved-conditional.** On the final leg, S1's two obligations are (i) the tail integral
`T_tail(t) = int_t^infinity (|a'| + |d|s|/dt|) dt` is finite and tends to 0, with
`Loss(t0) <= C_L S^(-3/2)`, and (ii) when the surplus is positive the inner gap clears the floor by
`(j_l - Loss(t0))/(2 kappa)`. Both follow from the P1/P3 outer asymptotic plus the admitted inner
set, and every scalar step is checked by the program. Two analytic steps are **not** shown and are
named sorries: the perturbation of the true outer arc off the Kepler arc (r2-g1 section 7), and the
existence of the final leg itself (P1's job, consumed here as an input). The `J_infinity = 0`
interface is stated exactly: P2 certifies the critical departure, P3 certifies the limiting-periapse
floor, and S1 makes no strict-margin claim in that case. S1 does **not** count P2 or P3 as proved.

No node is closed. This file closes neither S1 nor D.

## Joins made by reading, and sources

Sources, with what was actually read:

| Source | Read status |
| --- | --- |
| `LEAF_B.md`, rows S1, P1, P2, P3, R, M1 | read |
| `s1-escape-and-return-endpoint-hypotheses.md` sections 3, 4, 5, 6, 7 | read (its section 5 is the TAIL hypothesis this file discharges) |
| `r2-g1-drift-hyperbolic-and-no-return.md` sections 1 to 9 | read |
| `r1-parabolic-asymptotics.md` sections 0, 3, 4, 5, 6, 7, 9 | read |
| `p3-strict-limit-clearance.md` sections 1 to 5 | read |
| `s1-spin-and-energy-drift-whole-excursion.md` sections 1 to 4 | read (Lemma I; Theorems A and B) |
| `s1-far-gaps-and-pair-identity.md` section (b) | read (the `J` factorisation) |
| `m1o-reentry-same-pair-gap-floor.md` sections 1 to 4, 6 | read (the exponent `3/2` is sharp there) |
| `CORE-c3-p2.md` sections 1, 2 (strategies S1, S2), 4 | read |
| `notes/16-b-radial-graph.md`, `notes/108-b-tail-work.md`, `notes/87-b-grazing.md`, `notes/41-b-matched-limits.md` | **not read.** Quoted only, through the leaves above. Nothing here rests on them. |
| Chazy, Alekseev, Marchal-Saari (parabolic final motion) | **not read.** Named by r1 only as where the classical statement lives. Nothing rests on them. |

Joins that no program checks:

1. The outer arc obeys `Y'' = -K Y/R^3 + W` with `|W| <= C_W / R^4` (r1 section 2, its join J1:
   `||D^2 F|| <= 6`). Read, not re-derived. This is the hypothesis `(P-arc)` below.
2. The scalar-to-vector step: `|a'|`, `|d|s|/dt|` are the magnitudes of the vector rates; the
   program works with scalars. Read, as in the sibling leaves.
3. The tail integral `int_t^infinity dt/R^3 <= c_J R(t)^(-3/2)` (r1 section 6, its join J2; and
   r2-g1 Theorem 1). Read, not re-integrated here.
4. The `J`-factorisation identity `J a = kappa (p - d)(P - d)` of `s1-far-gaps`. Restated and
   checked here as scalar algebra.
5. The `J_infinity = 0` interface (section 5): the identification of P2 with the equality `Delta = 0`
   and of P3 with the floor is a reading of the P2 and P3 rows of `LEAF_B.md` and of `CORE-c3-p2`
   section 1. No program checks the identification.
6. The limit step in section 4: `Loss(t) -> 0` as `t -> infinity` from `int_t^infinity R^-3 -> 0`.

## 1. Setting and the final-leg hypothesis

Use the notation of `s1-escape`. `G = 1`. The inner pair is `(1,2)`, the far body is `3`. `kappa =
m_1 + m_2`, `q = x_2 - x_1`, `r = |q|`, `Y = x_3 - (pair centre)`, `R = |Y|`, `N = Y/R`. The pair
osculating elements are `a` (semimajor axis), `e` (eccentricity), `p = a(1-e)`,
`P = a(1+e)`, spin `s = q x u`, energy `eps = |u|^2/2 - kappa/r = -kappa/(2a)`. Write `M_out = m_1 + m_2 + m_3`
for the total mass; r1 calls this `K`, and the inner pair mass is `M_in = kappa = m_1 + m_2`.

**Admitted inner set `(K)`.** On the leg `[t0, infinity)` the pair `(1,2)` is the nearest pair,
`a in [a_lo, a_hi]`, `0 <= e < 1`, and NOHIT holds, so `r >= d`. These are the S1 admission
conditions A1 to A3 of `s1-escape` (the pericentre threshold with `d <= a_lo`, the far-gap section
`R >= 2 a_hi + d`).

**The P1/P3 conclusion `(P-arc)`.** This is the "precise P1/P3 conclusion" the lemma asks to start
from. It is taken here as a hypothesis, and not proved:

- `R(t) -> infinity`, and `R'(t) -> v_inf >= 0` (the applicable one-sided outer asymptotic);
- the outer radial equation reads `R'' = -M_out/R^2 + h^2/R^3 + e.W` with `|W| <= C_W/R^4` and `|h|`
  bounded (r1 section 3, eq. (3.1)); equivalently the radial clock
  `dt/R^2 = dw/Lambda`, `w = -R'`, `Lambda = M_out - h^2/R - R^2 (N.W)` satisfies
  `|Lambda - M_out| <= H^2/R + C_W/R^2 -> 0` (the tidal audit's `lambda_identity_and_bound`).

r1 section 3 proves from `(P-arc)` that `R' > 0` on `[t1, infinity)` for some `t1`, and that
`3M_out/(2R) <= R'^2 <= 5M_out/(2R)` (r1 eq. (3.2) with `K = M_out`). So the pair stays outside
`R = S` for all large `t`, and `R` is a strictly increasing clock.

## 2. The true-arc growth

Two cases, from r1 part (a) and r2-g1 section 3.

- **Zero speed (`v_inf = 0`, parabolic).** r1 part (a): `R R'^2 = 2 M_out + O(1/R)`, so
  `R(t) = (9 M_out/2)^(1/3) t^(2/3) (1 + O(t^(-2/3)))`. The leading constant is
  `(9 M_out/2)^(1/3)`; the program checks the two scalar identities `(3/2)c^3 = 2 M_out` and
  `((3/2)c)^3 = 9 M_out/2` under `c^3 = 4 M_out/3`
  (`parabolic_growth_keeps_RR_prime_squared`).
- **Positive speed (`v_inf > 0`, hyperbolic).** r1 section 7 records that the same first integral
  argument gives `R' -> v_inf`, so `R(t) = v_inf t (1 + o(1))`. The outer energy tends to
  `v_inf^2/2 >= 0`. The two tails are compared in section 3.

The pair's own energy stays `eps = -kappa/(2a)` with `a in [a_lo, a_hi]`, and the inner elements
drift at the tidal rate. For the *true* arc this is the perturbation join (r2-g1 section 7),
carried as sorry `true_outer_arc_tail_join` below. For the bare Kepler arc every step is in r1 and
r2-g1.

## 3. The tail integral `T_tail`

On `(K)` and `(P-arc)`, and with the far-gap `R >= S >= 2 a_hi + d`, the tidal force on the pair is
`|F| <= C_1 r/R^3` with `r <= 2 a_hi` bounded (s1-escape; r2-g1 section 5). The inner rates follow:

    |a'| = M_in |eps'| / (2 eps^2) <= C_a / R^3,   |eps'| = |u.F| <= C R^-3,
    |d|s|/dt| <= |s'| = |q x F| <= r |F| <= C_s / R^3,

using `eps^2 >= M_in^2/(4 a_hi^2)` bounded away from 0 (r2-g1 section 5). So on `[t0, infinity)`

    T_tail(t) = int_t^infinity (|a'| + |d|s|/dt|) dt <= C_T int_t^infinity dt / R^3,   C_T = C_a + C_s.

**The clock integral.** r1 section 6, join J2, and r2-g1 Theorem 1 give, uniformly in `v_inf`, `h`
and the outer energy,

    int_t^infinity dt / R(t')^3 <= c_J R(t)^(-3/2),   c_J = (2/3) sqrt(2 / (3 M_out)),

in the parabolic case; the hyperbolic tail is `S^(-2)/(2 v_inf)`, strictly smaller. The two
exponents agree with `5/2 - 1 = 3/2` and `1/(5/2 - 1) = 2/3`
(`parabolic_tail_antiderivative`), and `S^(-3/2) >= S^(-2)` because `x^3 >= x^4` for
`x = S^(-1/2) in (0,1]` (`parabolic_tail_dominates_hyperbolic`). So the parabolic (zero-speed) tail
is the larger, and `S^(-3/2)` covers both.

Therefore

    T_tail(t) <= C_T c_J R(t)^(-3/2),      T_tail(t) -> 0,
    T_tail(t0) <= C_T c_J S^(-3/2) =: T_* .

`T_tail` is finite for every `t >= t0` and tends to 0 as `t -> infinity`. This is exactly the TAIL
hypothesis of `s1-escape` section 5, now **derived** from `(P-arc)` and `(K)` for the Kepler arc,
and reduced to the named sorry for the true arc.

## 4. The loss `Loss(t0) <= C_L S^(-3/2)` and the hand-over margin

With `T_a(t0) = int_{t0}^infinity |a'| dt`, `T_s(t0) = int_{t0}^infinity |d|s|/dt| dt`, both at
most `T_*`, and `s_max = sup |s| <= sqrt(kappa a_hi)` on `(K)`, the loss form of `s1-escape`
section 3 is

    Loss(t0) = 2 s_max T_s(t0) + kappa d^2 T_a(t0) / a_lo^2.

It is non-negative (`loss_is_nonnegative`), and with `T_a, T_s <= T_* = C_T c_J S^(-3/2)`,

    Loss(t0) <= (2 s_max + kappa d^2 / a_lo^2) C_T c_J S^(-3/2) =: C_L S^(-3/2)

(`loss_scales_by_the_tail_unit`, with `u = T_*`). The exponent `3/2` is the crude (unaveraged)
bound; it is also sharp, by `m1o-reentry-same-pair-gap-floor` Theorems A and B. No `S^(-5/2)` is
claimed for `Loss`. This matches `r2-g1` Corollary.

**Hand-over.** If `j_l > Loss(t0)` then for every `t >= t0` the inner pericentre clears the floor:

    p(t) - d >= (j_l - Loss(t0)) / (2 kappa) > 0,   so   r(t) >= p(t) > d,

and `d + (j_l - Loss(t0))/(2 kappa) > d` (`strict_margin_from_positive_surplus`,
`clearance_is_strictly_above_d`). This is the same proof as `s1-escape` sections 3 and 4 with the
excursion replaced by `[t0, infinity)`. If `j_l <= Loss(t0)` there is **no** strictly positive
margin (`no_strict_margin_when_surplus_nonpositive`); that is the case of section 5.

## 5. The interface at `J_infinity = 0`

Let `J(t) = |s(t)|^2 - kappa d(2 - d/a(t))`. `s1-far-gaps` section (b) gives the exact
factorisation

    J(t) a(t) = kappa (p(t) - d)(P(t) - d).

Since `P(t) = a(t)(1+e(t)) > d` on `(K)` (`apocentre_stays_above_the_floor`), the sign of `J` is
the sign of `p - d`. So `J_infinity = 0` says **exactly** `p_infinity = d`: the limiting osculating
periapse sits on the floor (`J_zero_gives_pericentre_at_floor`,
`pericentre_at_floor_gives_J_zero`). This is the parabolic final escape; by r1 part (b) the
elements `s`, `A` converge at rate `R^(-3/2)`, so `p_infinity` exists.

The exact input-output of the two nodes, stated and verified (not proved here):

- **P2 certifies the critical departure.** At an outward crossing `R = S`, P2 shows the radial
  speed equals the critical value `v*(d; S)` of note 16, that is `Delta = S F(0) = 0`
  (`LEAF_B.md` row P2; `CORE-c3-p2` section 1). This is an **exact equality**, not a strict
  inequality. No interval or bracket test can certify it (`r2-g5-p2-no-open-certificate`, quoted).
  S1 consumes the equality as an input; S1 does not prove it.
- **P3 certifies the limiting-periapse floor.** P3 shows `r(t) >= d` for all `t >= T_tail`, with
  `T_tail` finite: `r(t) >= rho(t) >= d + delta/2` for every rational `delta <= rho_inf - d`, and
  at `delta -> 0` this is `r(t) >= d` (`p3-strict-limit-clearance` section 2; its `H_conv`, `H_R`,
  `H_prefix` are its own hypotheses). Again S1 consumes this floor as an input.

**S1 makes no strict-margin claim when `J_infinity = 0`.** S1's only output is
`r(t) - d >= (j_l - Loss(t0))/(2 kappa)`. A *strict* margin needs the surplus `j_l - Loss(t0)` to be
positive, and the true `J(t) >= j_l - Loss(t0)` for all `t >= t0`. But `J(t) -> J_infinity = 0`, so
`j_l - Loss(t0) <= 0`: the surplus is non-positive and the margin is at most 0
(`surplus_nonpositive_from_the_tail_limit`). Hence at `J_infinity = 0`:

    S1's claim is at most   r(t) >= d   (weak),   and it is not strictly positive.

This is not a defect: at the limiting periapse exactly `d`, no positive uniform margin can exist,
and P3's floor is the correct tool. The two sub-cases split exactly:

| Case | S1 output | Supplied by |
| --- | --- | --- |
| `J_infinity > 0` | `r - d >= (j_l - Loss(t0))/(2 kappa) > 0` | S1 (this file, sections 3, 4) |
| `J_infinity = 0` | `r >= d` only; no strict margin | P2 (critical departure), P3 (floor) |

S1 **does not count P2 or P3 as proved.** It states their exact interface and makes the final-leg
statement conditional on them. Nothing here decides whether a rational start of kind P exists (that
is `c3-p2`), and nothing here reaches later legs (`GL`).

## 6. What is shown and what is left

Shown (program, assumptions only, no sorry):

1. `Loss` is non-negative, scales as `S^(-3/2)` when the tail integrals do, and vanishes with them
   (`loss_is_nonnegative`, `loss_scales_by_the_tail_unit`, `loss_vanishes_with_the_tail_unit`).
2. The strict-margin sign: `j_l > Loss` iff the margin is positive; `j_l <= Loss` gives no strict
   margin (`strict_margin_from_positive_surplus`, `clearance_is_strictly_above_d`,
   `no_strict_margin_when_surplus_nonpositive`).
3. The tail exponents and their comparison (`parabolic_tail_antiderivative`,
   `parabolic_tail_dominates_hyperbolic`).
4. The two outer growth constants (`parabolic_growth_keeps_RR_prime_squared`).
5. The `J`-factorisation and `J_infinity = 0` iff `p_infinity = d`
   (`J_factorisation`, `J_zero_gives_pericentre_at_floor`, `pericentre_at_floor_gives_J_zero`,
   `apocentre_stays_above_the_floor`).
6. The limit step of section 5 (`surplus_nonpositive_from_the_tail_limit`).

Left, as named sorries:

- `true_outer_arc_tail_join`: the true perturbed arc has the r1/r2-g1 clock integrals and the
  asymptotic, uniformly in `v_inf`, `h`, `E` (r2-g1 section 7; a bootstrap that may need
  `E >= c S^-2`).
- `final_leg_exists_with_the_P_asymptotic`: the existence of the final leg with the P1 asymptotic
  (node P1, not S1).

Left, as inputs from other nodes (not proved here, not sorries of S1):

- The Laplace/asymptotic convergence rate `R^(-3/2)` of r1 part (b) (read).
- P2's critical-departure equality and P3's floor (section 5).
- The uniform launch margin `j_*`, `a_lo`, `a_hi` over all trips: obligations of S2, R and M1, not
  of this lemma (`s1-escape` section 6, item 4).

## 7. Program and checks

`three_bodies/leaves/b4-s1-excursions-final-tail-p-interface.chem.py`.

`uv run chemlean` on it: "not finished", **17 theorems**, resting 3 on sorry, 14 on assumptions.
`--sorries` lists exactly two:

- `true_outer_arc_tail_join` (r2-g1 section 7);
- `final_leg_exists_with_the_P_asymptotic` (node P1).

The other 15 theorems rest only on their `given` assumptions (the admitted set, the outer data, and
the sign hypotheses). The perturbation, the limit step, and the P2/P3 identification are the joins
listed at the top. No float run was made; no number here is a numerical claim. This file uses only
chemlean; no rule of proof was added, and none was weakened.
