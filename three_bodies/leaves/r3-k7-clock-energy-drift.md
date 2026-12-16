# r3. The inner energy drifts at the rate u.T (serves k7-clock)

Status: **proved-conditional**. Every step is written out below by hand. The program
[r3-k7-clock-energy-drift.totum.py](r3-k7-clock-energy-drift.totum.py) checks all the algebra and the
constants. It runs: "not finished (9 theorems; resting 2 on sorry, 6 on assumptions)". `--sorries`
lists one step, `hand_the_chain_rule_and_the_mean_value_inequality`: textbook one-variable
calculus. The two "resting on sorry" are that step and the summary theorem that waits on it.

## Joins by reading, and sources

* **J1. Calculus.** Chain rule and mean value inequality (section 2). Textbook. Not checked by any
  program. Nothing else is joined by reading.
* **J2. Meaning of the symbols.** "u" is the velocity q'. "T" is the tide vector; the same letter
  is the length of the time interval. Below the tide is `T(t)` and the end of the interval is `T0`.
  This is how I read the statement and the source section.
* **J3. The two bounds are hypotheses.** |u|^2 <= 2 kappa and |T| <= K p^3 are assumed. How they are
  obtained (kinetic bound; the tide bound |T| <= 2 gamma r/D^3 with 1/D^3 <= 64 p^3/c1^3) is in
  r2-g6a-inner-floor-from-periapsis section 3, not redone here. The program there checks the cube
  arithmetic; I did not recheck it.
* Sources: r2-g6a-inner-floor-from-periapsis.md section 3 and its program: **read in full**. No
  paper. No float run. Every number is exact.

## The statement, checked

> q, u are C^1 on [0,T0], u = q', r = |q| >= 1, q'' = -q/r^3 + T(t), T continuous,
> |u|^2 <= 2 kappa, |T| <= K p^3, K = 128 gamma C1/c1^3 (with K, p, kappa >= 0). Put
> eps = |u|^2/2 - 1/r. Then eps is C^1, eps' = u.T, and for 0 <= t0 <= t <= T0:
> eps(t) >= eps(t0) - (t - t0) sqrt(2 kappa) K p^3. If t - t0 <= 19.9, then
> eps(t) >= eps(t0) - (199/10) K3 p^3, K3 = 128 gamma C1 sqrt(2 kappa)/c1^3.

It is true as written, with these remarks.

1. "q, u C^1 with u = q'" makes q a C^2 map, so q'' = u' exists and is continuous. The equation
   q'' = -q/r^3 + T(t) then says T = u' + q/r^3 is continuous anyway, so that hypothesis is
   automatic once q is C^2. Nothing is lost by keeping it.
2. Only r > 0 is needed for the derivative. r >= 1 is used by nothing in this lemma; it is
   what makes the tide bound hold elsewhere.
3. The lemma works in any dimension. The program uses three components.
4. The sign convention of the Kepler term does not matter in the sense of section 1: if
   q is replaced by -q (so u by -u and T by -T) then u.T is unchanged
   (`the_sign_flip_leaves_u_dot_tide_alone`). The attractive form -q/r^3 is what cancels with
   the derivative of -1/r. With +q/r^3 the lemma would be false (eps would not be an energy).
5. The hypotheses must hold for the same p, K on the whole interval [t0, t]. They are given on
   [0,T0], which contains it.

## 1. The rate

Where r > 0, r is C^1 with r' = (q.u)/r (since r^2 = q.q gives 2 r r' = 2 q.u). Hence
(1/r)' = -r'/r^2 = -(q.u)/r^3. And (|u|^2/2)' = u.u' = u.q''. So eps is C^1 and

    eps' = u.q'' + (q.u)/r^3 = u.(-q/r^3 + T) + (q.u)/r^3 = u.T.

The Kepler terms cancel: -(u.q)/r^3 + (q.u)/r^3 = 0. The program checks this at one instant, with
c = 1/r^3 and A = q'' (`the_kepler_terms_cancel_in_the_energy_rate`).

## 2. The mean value step

Let g(s) = eps(s) on [t0, t]. g is C^1, so by the fundamental theorem of calculus

    eps(t) - eps(t0) = integral from t0 to t of u.T ds.

(Or: the mean value theorem gives a point s with eps(t) - eps(t0) = (t - t0) eps'(s).) Either
way the right side is >= -(t - t0) sup |u.T|. This is the named sorry (J1).

## 3. The bound on u.T

Put V = sqrt(2 kappa), M = K p^3, both >= 0. By hypothesis |u|^2 <= V^2 and |T|^2 <= M^2.
The Lagrange identity for three components, |u|^2|T|^2 - (u.T)^2 = sum of the three squares
(u1 T2 - u2 T1)^2 + (u2 T3 - u3 T2)^2 + (u3 T1 - u1 T3)^2 >= 0, gives (u.T)^2 <= |u|^2 |T|^2
(`lagrange_identity_for_three_components`). Multiplying the two bounds,
|u|^2|T|^2 <= V^2 M^2 (`the_squared_bounds_multiply`). So (u.T)^2 <= (V M)^2 and
u.T >= -V M (`the_rate_is_at_least_minus_speed_times_tide`). This is the Cauchy-Schwarz bound
|u.T| <= |u||T| <= V M, written without square roots of the data.

## 4. The two conclusions

From sections 1 to 3, for 0 <= t0 <= t <= T0:

    eps(t) >= eps(t0) - (t - t0) V M = eps(t0) - (t - t0) sqrt(2 kappa) K p^3.        (D)

That is the first claim. If also t - t0 <= 199/10, then (t - t0) V M <= (199/10) V M, since
V M >= 0 (`the_drift_over_at_most_nineteen_nine`). Finally V M = sqrt(2 kappa) * 128 gamma C1 p^3/c1^3
= K3 p^3: from K c1^3 = 128 gamma C1 and K3 c1^3 = 128 gamma C1 sqrt(2 kappa) with c1 > 0, K3 = sqrt(2 kappa) K (`the_drift_constant_is_k3_p_cubed`, which now concludes K3 = V K by cancelling c1^3). So

    eps(t) >= eps(t0) - (199/10) K3 p^3.

## 5. What is not shown

* **J1 only.** The chain rule for r = |q| and for 1/r, and the fundamental theorem of calculus.
  The program has no derivatives, so it cannot show them; they are written in sections 1 and 2.
  This is why the status is proved-conditional and not proved.
* The sup in (D) is a maximum on a compact interval: u and T are continuous, so |u.T| is
  continuous and attains its bound. In fact only the pointwise bound is used, so this does not
  matter.
* The two bounds of J3 are inputs. A caller must supply them with the same p, kappa on the interval.

## Checks run

`uv run totum three_bodies/leaves/r3-k7-clock-energy-drift.totum.py`: "not finished (9 theorems;
resting 2 on sorry, 6 on assumptions)". `--sorries`: the one step of section 5. The full suite
and ruff were not run, by instruction.
