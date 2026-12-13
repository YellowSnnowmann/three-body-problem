# Round 3, K1: the saturated tube of the circle action

Lemma `r3-k1-data-saturated-tube`, kind textbook. Serves
`r2-g1-h21-induction-and-p-analyticity` (the join caveat in D4).
Program: [r3-k1-data-saturated-tube.chem.py](r3-k1-data-saturated-tube.chem.py).
`uv run chemlean` on it passes. `--sorries` says "not finished (11 theorems; resting 1 on
sorry)" and lists three named gaps (section 7).

**Status: proved-conditional.** Every step is shown by hand or by exact rational arithmetic,
except the textbook facts named as `sorry` and the hand joins J2 to J5. The statement is true
with two corrections of wording (section 6). Nothing was weakened. The constant `C` that the
proof gives is huge (`exp(2 pi Lambda)`, `Lambda <= 900`). A float run suggests the true
constant is near 12. That is a guess and nothing rests on it.

## Joins by reading, and sources

* J1. **Closed form and domain of `g_s`.** From
  [r2-g1-h21-circle-action-complex-tube](r2-g1-h21-circle-action-complex-tube.md) (**read**,
  sections 1 to 4 and 7). I use from it only: `X_I = w^3 (u, -q/r^3)`, `w = a^(1/2)`;
  `g_s` is the flow of `X_I`; the real period is `2 pi` in `s`; `K_in` is saturated. The
  closed form itself is **not used** in the proof below. The Gronwall estimate replaces it.
* J2. **The real set.** `K_in = {(q,u) real : a in [7/10, 13/10], e <= 3/10}`. The data `a`,
  `e = |b|`, `b = u x s - q/r`, `s = q x u`, `1/a = 2/r - |u|^2`, and the full set `K` with
  `|c| <= 3/4`, `c = k.m`, `k = s/|s|`, `m = Y' x V'/|Y' x V'|`, `|Y'| >= 1/16`,
  `tau in [d/4, 8d]`, are from
  [r3-k1-data-real-set-constants](r3-k1-data-real-set-constants.md) section 1 (**read**) and
  `r2-g2-normal-form-domain-contains-arc` section 2 (K at line 106, **read** there).
  Units: `mu = 1` for the inner pair. So no mass enters the inner problem. **Hand join**: that
  "the real inner set with `e <= 3/10` (from K)" in the task is this `K_in`.
* J3. **D1.** The hypothesis H and the half tube `U'` are from
  [r3-k1-data-relative-cauchy](r3-k1-data-relative-cauchy.md) (**read**, sections 1 to 3).
  **Hand join**: the set of real centres `(q_r, y)` of D1 is the `(q, Y')`-projection of `K`, or
  any set containing it that is invariant under the inner flow. I did not open the branch
  lemma that fixes it.
* J4. **Real period `2 pi`.** `g_{2 pi} = id` at real points of `K_in`: read in J1's leaf
  (section 2, by the closed form), and Kepler's third law (textbook, **not looked up**).
* J5. **Kepler parametrisation.** `(a, e, R, E) -> (q, u)` is a smooth (indeed analytic) map,
  with `R` in `SO(3)`, `E` the eccentric anomaly, onto the real orbits with `a > 0`,
  `e in [0, 1)`. Textbook, **not looked up**. Used only to see that `K_in` is the closure of its
  interior (step 4).
* Textbook, **not looked up**: (T1) for a holomorphic field on an open set of `C^n` the flow
  domain is open and the flow is holomorphic in the initial data, a maximal solution that stays
  in a compact subset of the domain exists for all times, and `g_{t+s} = g_t g_s` (uniqueness);
  (T2) the identity theorem for holomorphic functions on a ball; (T3) Gronwall's inequality.
* A float run is used once, in section 5, for the size of `C`. It is evidence, not proof.
* No other source. Nothing rests on a source that was only quoted.

## 1. The statement, as proved

Norm: the Hermitian norm on `C^6 = C^3 x C^3` for `(q, u)`. `T_sigma = {z : dist(z, K_in) < sigma}`.
`g_t` is the flow of `X_I(q,u) = w^3 (u, -q/r^3)`, `r = (q.q)^(1/2)` (principal root, bilinear
dot product), `eps = u.u/2 - 1/r`, `a = -1/(2 eps)`, `w^3 = a^(3/2)`. Let
`delta0 = 1/100`, `Lambda <= 900` (section 3) and

    C = exp(2 pi Lambda),      sigma_1 = delta0 / C   (also sigma_1 <= 1/310, see (iv)).

**Claim.** For `0 < sigma <= sigma_1`:

* (i) `X_I` is holomorphic on the open set `W = union_{z0 in K_in} B(z0, delta0)`. For every `z`
  in `T_sigma` the solution through `z` exists for all real time. Write it `g_t(z)`. It is
  holomorphic in `z`, and `g_{t + 2 pi} = g_t`.
* (ii) `S_sigma := union_{t real} g_t(T_sigma)` lies in `T_{C sigma}`, and
  `|g_t(z) - g_t(z0)| < C sigma` for `z` in `B(z0, sigma)`, `z0` in `K_in`.
* (iii) `a` and `eps` are constant along `g_t`. So `omega = I^-3 = a^(-3/2)` satisfies
  `omega(g_t z) = omega(z)`.
* (iv) On `S_sigma`, for `sigma <= 1/310`: `3/5 <= |a| <= 7/5`, `|arg a| < 1/4`, so
  `(5/7)^(3/2) <= |omega| <= (5/3)^(3/2)`, that is `0.60 <= |omega| <= 2.16`, and
  `Re omega > 0`.
* (v) Corollary for D1 (section 4).

`C` and `sigma_1` depend on `delta0` and on `K_in` (through `a in [7/10, 13/10]`, `e <= 3/10`)
only. There is no `d`, no `p`, and no outer variable in them. `g_t` does not act on outer
variables, and the inner field has no `p`.

The task says `g_t` is defined on `{eps < 0, q x u != 0}`. That is the `e < 1` domain of the
leaf in J1 (its correction 1). This lemma never leaves `e <= 3/10 + O(delta0)`, so the
point is moot here. `L^2 = a (1 - e^2) >= (7/10)(91/100) > 0` on `K_in` (program).

## 2. Step 1: the first integrals, so `K_in` is invariant

Let `rho = 1/r`. Along `X_I`, up to the common factor `w^3`: `q' = u`, `u' = -rho^3 q`,
`rho' = -rho^3 (q.u)` (as `rho = (q.q)^(-1/2)`).

* `eps' = u.(-rho^3 q) + rho^3 (q.u) = 0`. The program shows this as a polynomial identity.
* `s' = u x u + q x (-rho^3 q) = 0`. Polynomial identity in the program.
* `b' = rho u (rho^2 q.q - 1)`: the program computes `D b_i` and shows it equals
  `rho u_i (rho^2 q.q - 1)` exactly. This is zero on `rho^2 q.q = 1`, which holds along the
  flow. (By hand: `q x s = q (q.u) - u (q.q)`.)
* So `a`, `e = |b|`, `s`, `k = s/|s|` are constant. In `K`, `c = k.m` has `k` constant and `m`
  outer, so `c` is constant, and `Y', V', tau` are untouched. So **the full real set `K` and
  `K_in` are invariant under `g_t` (times the identity on outer variables)**. The control
  with the wrong sign `u' = +rho^3 q` fails both identities (program).

At a real point of `K_in` the orbit stays in `K_in`. It stays in the compact set
`{r in [49/100, 169/100], |u| <= 183/100}` of the real domain, because `r in [a(1-e), a(1+e)]`
(shown in J2's leaf) and `|u|^2 = 2/r - 1/a`. So by T1 the real solution is defined for all
times. That is the `K_in`-orbit in (ii).

The same computation, with the chain rule, holds at complex points: along a holomorphic
solution `eps(g_s z)` has derivative `0` as a function of `s`, with the same branches
(`r^2 = q.q`, so `d/ds (q.q)^(-1/2) = -(q.q)^(-3/2) q.u`). This gives (iii).

## 3. Step 2: the bounds on the ball `B(z0, delta0)`

Let `z0 = (q0, u0)` be a real point of `K_in`, `r0 = |q0|`, and `|z - z0| <= delta0 = 1/100`.
All numbers are checked in exact rationals by the program.

* Real data: `r0 in [49/100, 169/100]`, `|u0|^2 = 2/r0 - 1/a <= 200/49 - 10/13 <= (183/100)^2`.
* `q.q`: `|q.q - r0^2| = |(q - q0).(q + q0)| <= delta0 (2 r0 + delta0)`. So
  `q.q = r0^2 (1 + eta)` with `|eta| <= delta0 (2/r0 + delta0/r0^2) <= 21/500` (worst case
  `r0 = 49/100`). So `q.q` lies in the right half plane, the principal root `r` is holomorphic
  there, and `Re r >= 0`.
* `r - r0 = (r^2 - r0^2)/(r + r0)`, and `|r + r0| >= r0` since `Re r >= 0`. So
  `|r - r0| <= (21/500) r0`, and `|r| >= (97/100) r0` because
  `(97/100)^2 <= 1 - 21/500`. Also `|q| <= r0 + delta0`.
* `eps`: `|u.u - u0.u0| <= delta0 (2|u0| + delta0)`, and
  `|1/r - 1/r0| = |r0 - r|/(|r| r0) <= (21/500)/((97/100) r0)`. So `|eps - eps0| <= DE`, with
  `DE = 0.1068 < 5/13 <= |eps0|` (`|eps0| = 1/(2a0) >= 5/13`). So `eps` stays in a disc about
  the negative number `eps0` that does not contain `0`. So `Re eps < 0`, `Re a > 0`, the
  principal power `a^(3/2)` is holomorphic, and `|a| <= 1/(2(5/13 - DE)) = 1.80 <= 9/5`.
* So `X_I` is holomorphic on `W`. Its derivative: with `h = (hq, hu)`,
  `delta eps = u.hu + (q.hq)/r^3`, `delta(w^3) = 3 a^(5/2) delta eps`,
  `delta X_q = w^3 hu + u delta(w^3)`,
  `delta X_u = -w^3 hq/r^3 + 3 w^3 q (q.hq)/r^5 - (q/r^3) delta(w^3)`.
  Put `E = |u| + |q|/|r|^3`, so `|delta eps| <= E |h|`. Then

      |DX| <= Lambda := |a|^(3/2) (1 + 1/|r|^3 + 3|q|^2/|r|^5) + 3 |a|^(5/2) E^2.

  Every term is decreasing in `r0`, so `r0 = 49/100` is the worst case. Numbers: `1/|r|^3 <=
  9.3`, `|q|^2/|r|^5 <= 10.31`, `|q|/|r|^3 <= 4.66`, `E <= 6.50`, and with `|a| <= 9/5`,
  both powers of `|a|` increase, so put `|a| = 9/5` (at least 1); then `|a|^(3/2) <= (9/5)^2` and
  `|a|^(5/2) <= (9/5)^3`. Result: `Lambda <= 872.02 <= 900`.

## 4. Step 3: Gronwall, the constant `C`, and the saturation

**(ii), for `t` in `[0, 2 pi]`.** Let `z0` in `K_in`, `z` in `B(z0, sigma)`, `sigma <= sigma_1`.
Let `z0(s) = g_s(z0)`: real, in `K_in` for all `s` (step 1). Let `z(s)` be the maximal solution
through `z`, and `Delta(s) = |z(s) - z0(s)|`. As long as `Delta < delta0`, the segment from
`z0(s)` to `z(s)` lies in `B(z0(s), delta0)`, which is convex and lies in the region of
section 3 (its centre is a real point of `K_in`). So
`z(s) - z0(s)` has derivative `int_0^1 DX(z0(s) + tau (z(s) - z0(s))) dtau (z(s) - z0(s))`, and

    Delta' <= Lambda Delta    (upper right Dini derivative),  so  Delta(s) <= Delta(0) e^(Lambda s)   (T3).

Since `Delta(0) < sigma <= delta0 e^(-2 pi Lambda)`, we get `Delta(s) < delta0` for `s <= 2 pi`
by continuity (the first time `Delta = delta0` would contradict the estimate). So the solution
stays in the compact set `closure(W)` and exists on `[0, 2 pi]` (T1), and
`|g_s(z) - g_s(z0)| < e^(2 pi Lambda) sigma = C sigma`. As `g_s(z0)` is in `K_in`,
`dist(g_s(z), K_in) < C sigma`.

**Periodicity, so all real `t`.** For `z` in `T_sigma`, pick `z0` with `|z - z0| < sigma` and let
`B = B(z0, sigma_1)`. By the above, `g_{2 pi}` is defined and holomorphic on `B` (T1). On the real
set `B cap R^6 cap K_in`, `g_{2 pi} = id` (J4).

*`K_in` is the closure of its interior in `R^6`.* The set
`O = {a in (7/10, 13/10), e < 3/10}` is open in `R^6`, because `a` and `e = |b|` are continuous.
Every point of `K_in` is `Phi(a0, e0, R, E)` for the Kepler map `Phi` (J5) with
`a0 in [7/10, 13/10]`, `e0 in [0, 3/10]`. Moving `(a0, e0)` into the open ranges gives points of
`O` as near as we like. So `z0` is a limit of points of `O`, and `B` contains a nonempty open
subset `V` of `R^6` on which `g_{2 pi} = id` (here `V` is also in the real domain where J4 applies).

A holomorphic function `F` on a ball that vanishes on a nonempty open subset `V` of `R^6` vanishes
on the whole ball: at a point of `V` every complex partial derivative equals the real partial
derivative, hence is `0`, so the Taylor series is `0`; the ball is connected (T2). So
`g_{2 pi} = id` on `B`, hence on `T_sigma`. By the group law (T1), the solution through `z` is
`2 pi`-periodic, hence global, and `g_t(z) = g_{t mod 2 pi}(z)`. So
`union_{t real} g_t(T_sigma) = union_{t in [0,2pi)} g_t(T_sigma) subset T_{C sigma}`. This is
(i) and (ii). (The leaf of J1 gets `g_{2 pi} = id` at complex points from the closed form
without the identity theorem. Here we use the identity theorem instead, so the closed form and
its contraction constants are not needed. The two routes agree where both apply.)

**(iii), (iv).** By (iii), `a(g_t z) = a(z)`, so it is enough to bound `a` on `T_sigma` itself.
For `z` in `B(z0, sigma)`, the section 3 bound gives `|d eps| <= E` on the ball, so
`|eps - eps0| <= E sigma`. Also `a - a0 = 2 a a0 (eps - eps0)`. So
`|a - a0| <= 2 (9/5)(13/10) E sigma = 4.68 E sigma`, which is `<= 1/10` once
`sigma <= 1/(10 * 4.68 * E) = 0.003289 > 1/310`. So for `sigma <= 1/310`, `|a - a0| <= 1/10`,
`a0 in [7/10, 13/10]`: `|a| in [3/5, 7/5]`, `sin(arg a) <= (1/10)/(7/10) = 1/7`, so
`|arg a| <= (pi/2)(1/7) < 1/4`. `omega = a^(-3/2)`, so `|arg omega| < 3/8 < pi/2` and
`|omega| in [(7/5)^(-3/2), (3/5)^(-3/2)]`. By (iii), the same holds on `S_sigma`. Here **`omega`
needs no constant `C`**: it is constant along `g_t`.

**(v), consequence for D1.** The hypothesis of D1 is H on `U`, with centres `(q_r, y)`
(J3). Take the joint tube
`T^K_sigma = {(z, w) : exists (z0, w0) in K, |z - z0| < sigma, (w near w0 as in the
induction leaf)}`. The map `g_t x id` sends `(z, w)` to `(g_t z, w)`. The point
`(g_t z0, w0)` is in `K` (invariance, step 1), and
`|g_t z - g_t z0| < C sigma`. So the image lies in the tube of the same kind with inner width
`C sigma` and the same outer part. In particular, the `q`-part satisfies
`|q(g_t z) - q(g_t z0)| < C sigma` about a real centre `(q(g_t z0), y)` which is a centre of D1
(J3, hand join). Therefore:

> If `C sigma <= sigma_D Rq0 / 2` (with `sigma_D = 1/24`, `Rq0 = 169/100`, the numbers of
> D1) and the outer width is at most that of `U'`, then the whole saturated tube lies in `U'`,
> and the estimates (i) and (ii) of D1 hold on it with the same constants `n! kappa^n`,
> `10 M`, which are free of `d` and `p`.

This is "D1 holds on the saturated tube after replacing `sigma` by `C sigma`", with the outer
variables untouched. Note that D1's `Psi` has no `u`: so only the `q`-projection of the
saturated tube enters, and `|q - q_r| <= |(q,u) - (q_r,u_r)|`.

## 5. The size of `C`: what is proved and what is a guess

* **Proved:** `C = exp(2 pi Lambda)` with `Lambda <= 900` works. That is about `e^5655`, and
  `sigma_1 = delta0/C` is about `10^-2456`. It is a valid explicit value and nothing more. The
  Gronwall estimate ignores that `g_s` is integrable (the flow of the action `I`: no shear in
  `s`-time).
* **Guess (float run, not a proof).** I integrated the real flow (RK4, 300 steps) and formed
  the Jacobian by central differences at `a in {0.7, 1, 1.3}`, `e in {0, 0.15, 0.3}`, four
  anomalies and `s` in multiples of `pi/6`. The largest operator norm of `D g_s` was
  `11.3` (at `a = 1.3`, `e = 0.3`, `s = 5 pi / 6`). The Jacobian at real points equals the
  complex derivative, and its operator norm is the same on `C^6` and on `R^6`. So the true
  `sup |D g_s|` over real `s` and `K_in` is likely near `12` to `20`, a few times more on a
  `delta`-neighbourhood. Nothing in this lemma uses that number. A first run with the
  coefficient `w^3` frozen gave `154` and was wrong: `w^3` depends on the state, and freezing it
  creates a spurious shear.
* A sharp `C` needs the closed form and its Cauchy estimates, which is the route of the leaf in J1
  (its `sorry` 2 and 3). It is not needed downstream: the induction leaf only asks that `C` be
  a constant free of `d` and `p`.

## 6. Corrections to the statement

1. **Domain.** `{eps < 0, q x u != 0}` is right on the real side, but the proof works on the
   compact `K_in` and its `delta0`-neighbourhood only. Complete flow on all of `Sigma`
   is not claimed.
2. **"`sigma <= sigma_1` (explicit)".** The explicit `sigma_1 = delta0 exp(-2 pi Lambda)` is
   astronomically small. It is a correct explicit value. Any larger value needs the sharper
   constant of section 5.
3. **`omega` needs no `C`.** The task has `omega` bounded on the saturation "for all
   `sigma <= sigma_1`". It holds for `sigma <= 1/310`, independently of `C`, because
   `omega` is a first integral.
4. The statement for D1 needs the hand join J3 (the real centres of D1 are `g`-invariant).
   If the centre set of D1 is smaller than the projection of `K`, D1 must be re-read.

## 7. Hand joins left open, and the named `sorry`

Program `--sorries` lists three (all textbook or already read):

1. ODE theory (T1): open flow domain, holomorphic dependence on the data, continuation, group
   law. Used in steps 2 and 3.
2. Identity theorem on a ball (T2) with the vanishing on the real open set `V`.
3. The real period `2 pi` (J4, read in the leaf of J1) and `K_in = closure of O` (J5).

Hand joins, not checked by any program:

* H1 (J2). That the task's real inner set is `K_in` above.
* H2 (J3). That D1's centre set is `g`-invariant.
* H3. The inequality chain of section 3 is written by hand. The program checks every
  numerical step in exact rationals, but not the derivative formulas of `X_I`. These are
  one-line chain-rule computations: `delta(a^(3/2)) = (3/2) a^(1/2) 2 a^2 delta eps`.
* H4. Gronwall with the Dini derivative (T3): `Delta` is Lipschitz, so the differential
  inequality is legitimate. Textbook, not looked up.
* H5. The float run of section 5 is evidence only.

## 8. Verdict

True, with the corrections above. **proved-conditional**: on three textbook gaps (ODE theory,
identity theorem, Kepler parametrisation and period), and the hand joins H1 and H2. The
saturation lies in `T_{C sigma}`, and `omega` is bounded on it between `0.60` and `2.16`. D1
holds on it with `sigma` replaced by `C sigma`. The constant is explicit but crude.
