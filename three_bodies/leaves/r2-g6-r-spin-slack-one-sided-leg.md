# r2-g6-r. Spin slack on a one-sided outward leg, uniform in R

Serves node R of `LEAF_B.md` (lemma g6-r). Kind: textbook estimate, by hand.
Program: [r2-g6-r-spin-slack-one-sided-leg.totum.py](r2-g6-r-spin-slack-one-sided-leg.totum.py).

## Status

**proved-conditional.** Every step of the new argument is written out. It rests
on one import, the tail facts of
[r1](r1-parabolic-asymptotics.md) (a leaf in this repo, proved by hand, whose
own hand joins J1 and J2 carry over). In the program that import is the
named `sorry` `r1_tail_imports`. A second `sorry`, `r_ode_contradiction`, is
a one-line calculus step. Nothing else is open.

The statement of the task is **well posed and true**, with two changes in
form. (1) The compactness argument is not redone. It is replaced by a direct
effective argument with no limit of orbits, so uniformity is automatic and
every constant is explicit. (2) The spin floor found is stronger than the
one in r1: the semi-latus rectum of the limit binary is at least `d`
(r1 had `kappa d^3/a^2` for `s^2`).

## Joins by reading, sources, status

| Source | Status |
| --- | --- |
| [note 132](../notes/132-b-integer-crossings.md) sections 1 and 2 (start) | read. Section 1 is the claim to redo. |
| [note 41](../notes/41-b-matched-limits.md) sections 1, start of 2 | read. Used for the shape of the tail estimates; the constants below are mine (as in r1). |
| [r1](r1-parabolic-asymptotics.md), all, and its program | read. Used in section 1 below as an import. |
| [r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md) sections 4 and open sub-lemmas | read. Its S1 is what this file closes. |
| note 126 (the "planar condition" that the spin slack feeds) | **not read.** Section 5 says exactly what is translated by hand. |
| notes 122, 125, 131 | not read. Nothing here rests on them. |

Hand joins, not checked by any program:

* **J-r1.** Facts F1 to F3 of section 1, from r1 sections 2 and 3
  (the Taylor constant 6 and the integration in R).
* **J-ode.** If `r'' <= -c < 0` for all `t >= T` then `r' <= r'(T) - c(t-T)`
  and `r < 0` later. Elementary.
* **J-3d.** The program checks `r r'' = s^2/r^2 - k/r + q.U` and the
  Lagrange identity in planar components. The same identities in three
  dimensions (`|s|^2 = r^2|u|^2 - (q.u)^2`) are the same computation.
* **J-note126.** The translation of "strict spin slack for a smaller rational
  floor" into the numbers of section 5.
* **J-leg.** The leg is defined from the true orbit (section 1). Which
  crossings of Leaf B lie on it is not shown here.

No float run is used.

## 0. Statement

Setting as in r1 section 0. `G = 1`. Masses `m1, m2, m3 > 0`, total energy
`E < 0` in the centre frame, angular momentum `L` (vector in space), no hit:
all gaps `>= d > 0` for all `t >= t0`. The pair `{1,2}` is the nearest pair
for `t >= t0`. `R = |Y|` tends to infinity and `R'` tends to 0. This is a
final zero-speed departure, so `M = infinity` in note 132.

Notation (all as in r1, with the pair mass `kappa = m = m1 + m2`):
`K = m1+m2+m3`, `n = m1 m2/m`, `f = m m3/K`, `P = m1 m2 + m1 m3 + m2 m3`,
`a = P/|E|`, `V0^2 = 2P/(d min(n,f))`, `H = (|L| + n a V0)/f`,
`C_W = 48 K a^2`, `S = max(1, 2a, 2(H^2 + C_W)/K)`,
`c_J = (2/3) sqrt(2/(3K))`, `c_s = 16 m3 a^2 c_J`,
`c_A = 32 m3 a^2 V0 c_J`. Spin per reduced mass `s = q x u`, `sigma = |s|`.
Laplace vector `A = u x s - kappa q/r`, `e = |A|/kappa`.

**Claim.** Put `kd = kappa d`. Let

    R0 = max( S,
              (512 m3 a^4 / kd)^(1/3),
              (64 c_s^2 / kd)^(1/3) ).

(Explicit: `64 c_s^2 = 131072 m3^2 a^4/(27 K)`.) Take the maximum of this over
the three choices of nearest pair if the pair is not fixed in advance; each
constant depends only on `m1, m2, m3, E, L, d`. Let the leg be
`[t_*, infinity)` with `t_* = sup{t >= t0 : R(t) <= S}` (or `t0` if the set is
empty). Then:

* **(i) Spin slack.** For every `t >= t_*` with `R(t) >= R0`:
  `sigma(t) > (4/5) sqrt(kd)`, so `sigma^2 > (16/25) kappa d`.
* **(ii) Outer spin.** `|h(t)| <= H` for all `t >= t0`, where `h = Y x V`.
* **(iii) Gaps.** All three gaps are `>= d`, and the two gaps not in the
  inner pair are `>= R/2` for `R >= 2a`. No smaller floor is needed.
* **(iv) Limit.** `sigma_inf^2 >= kappa d`, i.e. the limit binary has
  semi-latus rectum at least `d`.
* **(v) Eccentricity** (given `e_inf > 0`). For `R(t) >= R_e =
  max(R0, (2 c_A/(kappa e_inf))^(2/3))`: `e(t) >= e_inf/2`.
* **(vi) Integers.** `R` is strictly increasing on the leg, so each integer
  `rho >= R0` that the leg reaches is attained exactly once, and (i), (v)
  hold at that time. No other property of `rho` is used.

The bounds (i), (iv) and (v) contain no limit of orbits. They are the same
for every orbit of the class: only `t_*` depends on the orbit, and constants
do not.

## 1. Facts imported from r1 (J-r1)

Hypotheses as in section 0. r1 sections 1 to 3 give, for all `t >= t0`:

* **F0.** `d <= r < a`, `|s| <= a V0`, `|h| <= H` (r1 section 1). This is
  (ii) and part of (iii). The bound `r < a` is energy: `U_pot > |E|` and
  `U_pot <= P/r` when the pair is nearest.

and on the leg `[t_*, infinity)`, where `R >= S >= 2a`:

* **F1.** The inner equation `q'' = -kappa q/r^3 + U` with
  `|U| <= 16 m3 a / R^3`. (r1 (2.2). Join J1 of r1.)
* **F2.** `R'' <= -K/(2R^2) < 0`, `R' > 0`, and
  `3K/(2R) <= R'^2 <= 5K/(2R)` (r1 section 3). So `R` is strictly
  increasing on the leg and `1/R'  <= sqrt(2R/(3K))`.
* **F3.** Hence for `t >= t_*`:
  `integral_t^infinity dt'/R(t')^3 = integral_R^infinity d rho/(R' rho^3)
  <= c_J R(t)^(-3/2)`, with `c_J = (2/3) sqrt(2/(3K))` (r1 (6.1)). The
  program checks `c_J^2 = 8/(27K)`.

**Why `t_*` is the right start.** r1 proves F2 for `t >= t1`, where
`t1` is a time after which `R >= S`. The set `{t >= t0: R <= S}` is bounded
since `R -> infinity`, so `t_*` is finite. For `t > t_*`, `R > S`. At `t_*`,
`R = S` by continuity if `t_* > t0`. So `[t_*, infinity)` is a valid `t1`. The
constants `S, c_J` do not see the orbit. This is the point of uniformity.

## 2. Tail variation of the spin and the Laplace vector

The Kepler part of `s'` is zero: `s' = q x U`, so `|s'| <= a|U|`. And
`A' = U x s + u x (q x U)` (r1 section 6; the Kepler part cancels, checked by
the program in the plane). So `|A'| <= 2 a V0 |U|`, since `|s| <= r|u|`.

Fix `t >= t_*`. For `t' >= t`, `R(t') >= R(t)` (F2). By F1 and F3:

    | sigma(t') - sigma(t) | <= |s(t') - s(t)|
         <= a * 16 m3 a * integral_t^t' dt''/R^3 <= c_s R(t)^(-3/2)      (2.1)
    | A(t') - A(t) | <= c_A R(t)^(-3/2)                                  (2.2)
    | U(t') | <= 16 m3 a / R(t)^3                                         (2.3)

(2.3) is F1 with `R(t') >= R(t)`. Write `delta(t) = c_s R(t)^(-3/2)`.

(2.1) and (2.2) are tail integrals of the kind of note 41 section 2
(`|h'| <= C/R^3`, `|e'| <= H/R^2`), here for `s` and `A` with the constants
of r1. Because they hold for every `t' >= t`, they also give the limits (the
Cauchy criterion), which are `s_inf, A_inf`.

## 3. The gap equation

From `q'' = -kappa q/r^3 + U` and `r' = q.u/r`,

    r r'' = |u|^2 - r'^2 + q.q'' = sigma^2/r^2 - kappa/r + q.U,

using `|u|^2 r^2 - (q.u)^2 = sigma^2` (Lagrange). The program checks this
identity in the plane. Thus

    r'' = (sigma^2 - kappa r)/r^3 + (q.U)/r,    |(q.U)/r| <= |U|.        (3.1)

**Sign lemma (program).** If `sigma^2 < kappa d`, `d <= r < a`, then
`sigma^2 - kappa r <= sigma^2 - kappa d < 0`, and dividing by `r^3 <= a^3`:

    (sigma^2 - kappa r)/r^3 <= (sigma^2 - kappa d)/a^3 < 0.               (3.2)

(The numerator is negative, and a negative number divided by a smaller
positive denominator is smaller.) This is sharper than r1 section 6, which
used `s^2/r^3 <= s^2/d^3` and `kappa/r^2 >= kappa/a^2` and so got only
`kappa d^3/a^2`.

## 4. Proof of (i): why no compactness is needed

Fix `t >= t_*` with `R(t) >= R0`. Put `sigma = sigma(t)`, `delta = delta(t)`,
`R = R(t)`, and `g = kd - (sigma + delta)^2`.

**Claim B.** It is false that `g >= 32 m3 a^4 / R^3`.

*Proof.* Suppose `g >= 32 m3 a^4/R^3`. Then `g > 0`. For every `t' >= t`,
(2.1) gives `sigma(t') <= sigma + delta`, so `sigma(t')^2 <= kd - g < kd`. By
(3.1), (3.2), (2.3):

    r''(t') <= -g/a^3 + 16 m3 a/R^3.

The program checks: from `g R^3 >= 32 m3 a^4` follows
`16 m3 a/R^3 <= g/(2a^3)`. So `r''(t') <= -g/(2a^3) < 0` for all `t' >= t`,
with a constant that does not depend on `t'`. By J-ode, `r' <= r'(t) -
(g/(2a^3))(t' - t)` and then `r < 0` for large `t'`. That contradicts
`r >= d`. QED

So `g < 32 m3 a^4/R^3`, i.e.

    (sigma + delta)^2 > kd - 32 m3 a^4/R^3.                              (4.1)

Now use `R >= R0`:

* `R^3 >= 512 m3 a^4/kd` gives `32 m3 a^4/R^3 <= kd/16` (program).
* `R^3 >= 64 c_s^2/kd` gives `delta = c_s R^(-3/2) <= sqrt(kd)/8`.

Then `(sigma + delta)^2 > (15/16) kd`. With `w = sqrt(kd)` and
`sigma + delta > 0`, the program shows `sigma + delta > (37/40) w` (as
`(37/40)^2 = 1369/1600 < 15/16 = 1500/1600`). Then `sigma > (37/40 - 1/8) w
= (4/5) w`, and `sigma^2 > (16/25) kd`. This is (i). QED

**Why this is a one-sided argument.** The contradiction uses only `t' >= t`.
No return and no reversal appear. The leg has no return, and monotone `R` is
what makes the tail bound (2.1) hold with the *current* radius `R(t)` for all
later times. A returning visit has `R` falling after the peak, and then the
tail integral from `t` is not bounded by `R(t)^(-3/2)`; that is where
note 132 needs the reversed half and its separate argument. Not needed here.

## 5. The translation to note 132 (J-note126)

Note 132 section 1 asks: spin bounded away from zero, and "strict spin
slack" for a smaller fixed positive rational floor `d'`. The comparison
theorem is that of note 126, which I have **not read**. So I state only what
is shown and say what the translation takes.

* **Shown.** `sigma^2 > (16/25) kappa d` and `p = sigma^2/kappa > (16/25) d`
  for the semi-latus rectum `p` of the osculating binary.
* **Pericentre.** `|A|^2 = kappa^2 + 2 (E_in/n) s^2` (r1, checked). So
  `e < 1` iff `E_in < 0`. r1 (5.2) gives `E_in <= E + c3/R^2`, with
  `c3 = f (c2 + H^2)/2 + 8 m m3 a^2`, `c2 = H^2 + C_W`. For
  `R >= sqrt(2 c3/|E|)` one has `E_in < 0`, so `e < 1` and the osculating
  pericentre `r_p = p/(1+e) > p/2 > (8/25) d`.
* **Slack for a smaller floor.** For any rational `d' <= d/2`, the
  inequality `sigma^2 > (32/25) kappa d'` holds. If the planar condition of
  note 126 for floor `d'` is a lower bound on `sigma^2/kappa` by a multiple
  of `d'` no larger than `32/25`, or on `r_p` by `d'` with `d' <= 8d/25`,
  it holds with strict slack for `R >= max(R0, sqrt(2c3/|E|))`. That reading
  is the join J-note126. If note 126 asks for something else, only this
  section changes; (i) to (vi) stay.
* **The eccentricity condition (2) of note 132.** The expression
  `u x (q x u)/m - q/|q|` in (2) is `A/kappa` up to the sign convention of
  the cross product (`u x s = u x (q x u)`, and `A = u x s - kappa q/r`).
  So (2) reads `e >= eta`, and (v) gives it with `eta = e_inf/2` for
  `R >= R_e` (hand join, by comparing the two formulas).

## 6. Proof of (ii), (iii), (iv), (v), (vi)

* **(ii), (iii).** F0 and r1 section 1. The distances to the third body are
  `|Y + (m2/m) q|` and `|Y - (m1/m) q|`, both `>= R - a >= R/2` for `R >= 2a`.
* **(iv).** Apply (4.1) at times `t -> infinity`. There `R(t) -> infinity`,
  `delta(t) -> 0`, `sigma(t) -> sigma_inf`, and `32 m3 a^4/R^3 -> 0`. So
  `sigma_inf^2 >= kd`. Hence `e_inf^2 = 1 - 2|E| s_inf^2/(m1 m2 m) < 1`
  (r1), strictly, as `E < 0`.
* **(v).** By (2.2) with `t' -> infinity`, `|A_inf - A(t)| <= c_A R(t)^(-3/2)`,
  so `e(t) >= e_inf - c_A R^(-3/2)/kappa`. This is `>= e_inf/2` when
  `R^(3/2) >= 2 c_A/(kappa e_inf)`. The program checks the step
  `e >= e_inf - err, err <= e_inf/2 => e >= e_inf/2`.
* **(vi).** `R' > 0` on the leg (F2) and `R -> infinity`.

## 7. What is not shown

* **e_inf > 0 is a hypothesis** and cannot be made effective in this file.
  Nothing here bounds `e_inf` below in terms of `E, L, d, masses`. If
  `e_inf = 0` (circular limit), (i) and (iv) still hold and (v) is void.
  This is the R2 versus R5 split of r1.
* **The constant `C` and the clock order `p`** of note 132 (the exponent of
  the arithmetic gap, from notes 125, 131) are not touched. What this file
  gives them is explicit inputs: spin slack `16/25`, `eta = e_inf/2`,
  `R0`, `H`.
* **Positive-speed escapes, returning visits.** Not covered. (4.1) needs `R`
  nondecreasing from `t` on.
* **Space.** J-3d. The vector `s` and `A` are used throughout; only
  `|s|` enters (i). Nothing about the plane is used in sections 2 to 4
  except in the identities the program checks in components.
* **Does the leg reach the crossings Leaf B needs?** J-leg. A crossing of
  Leaf B that is a later crossing of a returning orbit lies on the leg only
  if no return follows. That is the meaning of node R: the case where the
  last outward leg exists.
* **Sharpness.** No lower bound on how fast `sigma(t)` approaches `sigma_inf`.
  The factor `4/5` is not optimal; any `theta < 1` works with a larger `R0`.

## 8. The program

`uv run totum three_bodies/leaves/r2-g6-r-spin-slack-one-sided-leg.totum.py`
runs 11 theorems. It reports 2 resting on `sorry`: `r1_tail_imports`
(J-r1) and `r_ode_contradiction` (J-ode). `--sorries` lists exactly these two.
The other 9 check:

1. `r r''` identity (planar components);
2. the sign lemma (3.2);
3. `(sigma+delta)^2 > 15 w^2/16 => sigma+delta > 37 w/40`;
4. `sigma > 4w/5` and `sigma^2 > 16 w^2/25`;
5. `(37/40)^2 < 15/16` and `37/40 - 1/8 = 4/5`;
6. the cube condition gives the tide budget `kd/16`;
7. the tide is at most half the spin term when `g R^3 >= 32 m3 a^4`;
8. `c_J^2 = 8/(27K)`;
9. the eccentricity step in (v).

The planar theorems say "resting on assumptions" because they use their given
hypotheses (for example `r > 0`, `r^2 = |q|^2`). That is expected.

## Verdict

Proved, effectively and uniformly on the leg, given r1's tail facts F1 to F3
(hand joins of r1). The compactness argument of note 132 section 1 is not
needed on a one-sided leg. The spin floor is `(4/5) sqrt(kappa d)` for
`R >= R0`, and `sqrt(kappa d)` at the limit.
