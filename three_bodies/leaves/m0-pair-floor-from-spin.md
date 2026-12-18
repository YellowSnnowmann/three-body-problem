# m0-pair-floor-from-spin

Status: proved-conditional. The inequality is proved. The strict form as stated is false
at one boundary case, so the corrected statement is below. The tide step rests on note 41.

## Joins made by reading, and sources

- J1. Lagrange identity: |q x u|^2 + (q.u)^2 = r^2 |u|^2, so s^2 <= r^2 |u|^2. By hand, in the
  proof below. Not checked by a program (totum has no vectors here).
- J2. The tide step |s'| <= r|U| and |U| <= 16a/R^3, with r < a, so |s'| <= 16a^2/R^3.
  Source: `three_bodies/notes/41-b-matched-limits.md` sections 1 and 2. Read.
- J3. A bound M on 16a^2/R^3 (or on its integral) over the excursion is supplied by the caller.
  Note 41 gives R > S on a visit, so M = 16a^2/S^3 works.
- J4. In the totum file, "eps <= 0 for r > 0" is turned into u2 r <= 2 kappa by the
  multiplication step `r (w - u2/2) >= 0` with w = kappa/r. That is shown there.
- Textbook Kepler problem (Goldstein; Whittaker): not read. Nothing rests on it.
- Note 89 (binary clock): not read.

## Statement as given, and what is wrong with it

Given: relative position q, velocity u, r = |q| > 0, kappa > 0, s = q x u,
eps = |u|^2/2 - kappa/r.

Claim as written: if eps <= 0 then r > s^2/(2 kappa). This is **false at eps = 0**.
Take u perpendicular to q and |u|^2 = 2 kappa / r (parabolic at pericentre). Then
s^2 = r^2 |u|^2 = 2 kappa r, so r = s^2/(2 kappa) exactly. The task text also says
"equality only at eps = 0", which contradicts the strict ">".

## Corrected lemma

(a) If eps <= 0 then r >= s^2/(2 kappa), that is 2 kappa r >= s^2.
(b) If eps < 0 then r > s^2/(2 kappa) strictly.
(c) Equality in (a) holds iff eps = 0 and q . u = 0.
(s != 0 is not needed. For s = 0 the claim is r >= 0.)

Proof. By J1, s^2 <= r^2 |u|^2. From eps <= 0 and r > 0, multiply by 2r:
|u|^2 r <= 2 kappa. Then s^2 <= r (r|u|^2) <= r * 2 kappa. For (b) the second step is
strict. For (c) both steps must be equalities. The first is equality iff q.u = 0. The
second iff eps = 0. QED.

Checked in totum: `floor_non_strict`, `energy_sign_times_r`, `floor_strict_when_bound`,
`equality_attained_at_parabolic_pericentre`.

## Spin floor from the tide

Let the pair be nearest on [t0, t0+T], with R > S there. By J2, |s'| <= M with
M = 16 a^2/S^3, so |s(t)| >= |s0| - M T, where s0 = s(t0). (Reverse triangle inequality for
the integral of s'. By hand.)

If |s0| > M T and eps <= 0 on the interval, then at every time on it

    r(t) >= (|s0| - M T)^2 / (2 kappa).

Checked in totum: `spin_lower_bound_gives_distance_floor`, with the squaring step
(sn - a)(sn + a) >= 0 given as a named step, where a = s0 - M T > 0.

Direction note. The wording "bounds |s| from below on an excursion by a quantity depending
on the elapsed time" is right only when |s0| is already known and large against M T.
The tide cannot create a spin floor from s0 = 0. Then the lemma says nothing, and that is
correct: a radial plunge has s = 0 and no floor.

## The exact test

For rational data d (the floor), kappa, and a spin floor sigma = |s0| - M T > 0:
the pair cannot be below sigma^2/(2 kappa). The test d < sigma^2/(2 kappa), with eps <= 0
on the interval, is a contradiction, so the pair cannot hold the distance d there. It is exact
in rationals. Example in the file: d = 1/10, kappa = 1, sigma = 1/5 gives floor 1/50.

## What is not shown

- That eps <= 0 holds. This is a hypothesis (the pair's two-body energy), not derived.
  In the three-body orbit eps drifts. Note 41 gives |e'| <= H/R^2 for the third-body
  energy only. A bound on eps' for the pair is not in this leaf. If the caller needs eps <= 0
  over time, that is a separate statement. Since 2026-12-18 node_m's leaf for it
  (`leaf_m0_pair_floor_from_spin_eps_sign`) calls `the_open_core` of m0-tail-spin-floor, whose
  open step states eps <= 0 at every near-encounter of the tail, where M0 uses the floor.
- No `sorry` in the totum file. `--sorries` lists none.
- J1 to J3 are hand joins.
