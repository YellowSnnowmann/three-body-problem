# R3-K1. The data is real on real points, with a reflection symmetry

Lemma `r3-k1-data-real-identification`, kind textbook. Serves
[r2-g1-h21-data-exact-weights](r2-g1-h21-data-exact-weights.md) (its fourth sorry) and the
data half of "reality of generators".
Program: [r3-k1-data-real-identification.totum.py](r3-k1-data-real-identification.totum.py).

**Status: proved-conditional, with one correction to the statement (section 1).**
Every step is shown below by hand. The program checks only exact sample facts and names the
three analytic steps as `sorry`. With the correction the claim is true.

## Joins by reading, and sources

* J1. **The formulas.** `Psi = lambda [alpha/|Y+beta q| + beta/|Y-alpha q| - 1/|Y|]`, `alpha + beta = 1`
  (note 95 lines 48 and 49), and the closed form `Psi = lambda p^2 (Y'.Y')^(-1/2) F`, with `F`,
  `Q_c`, `w_c`, the domain `U` and the constants `r0, R0, Rq, sigma0, t*` are taken from
  [r2-g1-h21-data-exact-weights](r2-g1-h21-data-exact-weights.md) sections 1, 3, 4.
  Note 95 lines 48 and 49: **read** in that leaf, only quoted here. The leaf was read in full.
* J2. **`F(0) = F'(0) = 0` for all `(q, Y')`**, so `G = F/t^2` is holomorphic: shown by the
  program of the weights leaf in exact arithmetic (read, not redone here).
* J3. **Standard complex analysis**, used by name: the identity theorem in several complex
  variables (a holomorphic function that vanishes on a real ball vanishes on the connected
  component), Schwarz reflection (not needed, see 3), Taylor coefficients by Cauchy's formula.
  **Textbook, not looked up, nothing was read.**
* Floats: none. The program is exact rational arithmetic on pairs `(re, im)`.

## 1. The statement, and what is wrong with it

As given: for real `p` in `(0, p*]`, real `q`, real `Y'` with `|Y'| >= r0`, the physical `Psi`
equals the holomorphic formula `lambda p^2 (Y'.Y')^(-1/2) F`.

**It is ill-posed as written.** `q` is not bounded. For real `q` with `Y' + c t q = 0` (for example
`q = -Y'/(c t)`) the physical `Psi` has a pole, `|Y + c q| = 0`. The formula is also
not holomorphic there. `t* <= r0^2 / (16 Rq (R0 + sigma0 + Rq))` only protects `|q| <= Rq`.

**Corrected statement.** Let `U`, `Rq`, `r0`, `R0`, `sigma0`, `t*` be as in the weights leaf. Let `p` real
with `0 < t = p^2 <= t*`, `q` real with `|q| <= Rq`, `Y'` real with `r0 <= |Y'| <= R0`. Then:

* (i) `Psi_phys(q, Y = Y'/p^2) = lambda p^2 (Y'.Y')^(-1/2) F(t; q, Y')` where every root is the
  principal root, and equals the positive root. (The upper bound `R0` is only used to stay in `U`;
  positivity (i) alone needs just `Y' + c t q != 0`.)
* (ii) `psi := lambda (Y'.Y')^(-1/2) G` is real at every real point `(q, Y', t)` of `U` with
  `t` in `[0, t*]`, and `psi(conj q, conj Y', conj t) = conj psi(q, Y', t)` on all of `U`.
* (iii) The same for every Taylor coefficient `psi_k(q, Y')` of `psi` in `t`, in particular
  `psi_0 = lambda alpha beta (3 (Y'.q)^2 - |q|^2 |Y'|^2) / (2 |Y'|^5)`.

Nothing in the weights lemma is lost: its constants already put `K_in` inside `|q| <= Rq0 < Rq`.

## 2. Part (i)

Take real `p`, `q`, `Y'` as above, `c` in `{beta, -alpha}`, `t = p^2`.

1. `Y'.Y' = |Y'|^2 > 0`. The bilinear product `z.w = sum z_i w_i` is the real dot product on real
   vectors. So `(Y'.Y')^(-1/2)` (principal) is the positive root `1/|Y'|`: a principal root of a
   positive real is the positive root (the principal branch is `exp(-(1/2) Log x)` with `Log x`
   real for `x > 0`).
2. `Q_c = Y'.Y' + 2 c t Y'.q + c^2 t^2 q.q = (Y' + c t q).(Y' + c t q) = |Y' + c t q|^2`
   (expand the square; this is the scaling identity of the weights leaf section 3). Now
   `|c| <= 1`, `t <= t* <= 1`, `|q| <= Rq`, so `|c t q| <= t* Rq <= r0^2/(16 (R0 + sigma0 + Rq)) < r0/16`
   (as `R0 >= r0`). Hence `|Y' + c t q| >= r0 - r0/16 > 0` and `Q_c > 0`.
   (Program: `Q_is_the_squared_distance_and_positive_on_real_points`, exact at six sample
   combinations.)
3. `Y + c q = (Y' + c t q)/t` since `Y = Y'/t`. So `|Y + c q| = t^(-1) |Y' + c t q| = p^(-2) Q_c^(1/2)`,
   with the positive root, and `1/|Y + c q| = p^2 Q_c^(-1/2)`. Likewise `1/|Y| = p^2 (Y'.Y')^(-1/2)`.
4. `Q_c = (Y'.Y')(1 + w_c)` with `1 + w_c = Q_c/(Y'.Y') > 0` real. (The program checks that this
   ratio is positive at sample points; the proof is items 1 and 2.) On `U`, `|w_c| <= 1/7`, so the
   principal root `(1+w_c)^(-1/2)` is the positive root, and
   `Q_c^(-1/2) = (Y'.Y')^(-1/2) (1+w_c)^(-1/2)` as a product of two positive reals.
5. Insert in note 95:
   `Psi = lambda p^2 [alpha Q_beta^(-1/2) + beta Q_(-alpha)^(-1/2) - (Y'.Y')^(-1/2)]
   = lambda p^2 (Y'.Y')^(-1/2) [alpha f_beta + beta f_(-alpha) - 1] = lambda p^2 (Y'.Y')^(-1/2) F`.

Also, `p^2 * t^2 = p^6`, so for `t > 0`, `Psi = p^6 psi` with `psi = lambda (Y'.Y')^(-1/2) F/t^2`.
At `t = 0`, `psi` is the holomorphic extension `G(0)`, not a physical value.

## 3. Part (ii)

**Reality on real points.** For real `(q, Y')` with `|q| <= Rq`, `r0 <= |Y'| <= R0`, and real
`t` in `(0, t*]`: `F` is real by items 1 to 4 (a real linear combination of positive reals), so
`G = F/t^2` is real, so `psi = lambda (Y'.Y')^(-1/2) G` is real, with `lambda` real. At `t = 0`:
`G(0) = alpha beta (3 s^2 - m)/2` is real for real `(q, Y')` (a rational function with real
coefficients). Note `U` contains complex points around these real ones, and the reality
statement is about the real points of `U`. The real points of `U` are exactly real `(q, Y', t)` with `q` within
`sigma0` of a real `q_r`, etc.; these are not all inside the `|q| <= Rq`, `|Y'|` window of
part (i) in the sense that they might have `|Y'| > R0` by up to `sigma0`. For them step 4 holds anyway:
`|w_c| <= 1/7` on all of `U` (weights leaf, step A), so `1 + w_c > 0` real, and the argument is the
same. So reality of `psi` holds on **all** real points of `U`.

**Reflection symmetry.** Define on `U` the function `psi^#(z) = conj( psi( conj z ) )`, where
`conj z` conjugates all coordinates `(q, Y', t)`.

* `U` is invariant under conjugation: it is defined by `|q - q_r| <= sigma0` with `q_r` real,
  `Y' = y + eta` with `y` real, `|eta| <= sigma0`, and `|t| <= t*`. Conjugation fixes `q_r`, `y`
  and `|t|`, and `|conj eta| = |eta|`, so `conj z` in `U` when `z` in `U`.
* `psi^#` is holomorphic: if `h` is holomorphic then `z -> conj h(conj z)` has the same
  convergent power series with conjugated coefficients.
* `psi^# = psi` on the real points of `U` because `psi` is real there.
* `U` (its interior) is not claimed connected. Each point `z` of the interior is joined to the real point
  `w0 = (q_r, y, 0)` of `U` by the straight segment: the `q`-factor is a ball, the `Y'`-factor is
  a ball about `y` (so `y + s eta`, `0 <= s <= 1`, stays in it), and the `t`-factor is a disc, all
  convex, and the segment has all three coordinates between the point and its real centre. So
  every component of the interior of `U` contains a real point `w0` and, because the three
  factors are open balls (or discs) about it, a real ball about `w0` in `R^3 x R^3 x R`.
  `psi` and `psi^#` are holomorphic and agree on that real ball, so they agree on a
  complex neighbourhood of `w0` (all derivatives agree at `w0`, so the power series agree), so
  by the identity theorem on the whole component. That is `psi^# = psi` on the interior.
  On the boundary, `psi` is continuous (it is holomorphic on a slightly larger set: the weights leaf
  has slack: `sigma = sigma0/2`), so the identity extends by continuity.

This is the identity theorem (equivalently the Schwarz reflection principle). **An independent
direct check.** `Q_c` is a polynomial with real coefficients in `(q, Y', t)`, so
`conj Q_c(z) = Q_c(conj z)` (program, `Q_commutes_with_conjugation`, exact at complex samples).
`(Y'.Y')^(-1/2) (1+w_c)^(-1/2)` is the principal root of `Y'.Y'` times that of `1 + w_c`, both in the
right half plane, and conjugation commutes with the principal branch off the negative axis.
So `F(conj z) = conj F(z)` directly. The identity theorem route does not need this fact and is the
one used; the direct check is a consistency test. `G = F/t^2` and `(Y'.Y')^(-1/2)` also
commute with conjugation, so `psi` does.

**Corollary.** `Psi_p := p^6 psi(q, Y', p^2)` satisfies `Psi_{conj p}(conj q, conj Y') = conj Psi_p(q, Y')`
on `|p| <= p*`, since `conj(p^6) = (conj p)^6` and `conj(p^2) = (conj p)^2`. So the continuation
to complex `p` is real on real `p`, and the reflection symmetry survives to complex `p`.

## 4. Part (iii)

`psi(q, Y', t) = sum_k psi_k(q, Y') t^k` on `|t| <= t*`, with
`psi_k(q, Y') = (1/2 pi i) integral_(|t| = t*) psi(q, Y', t) t^(-k-1) dt` (Cauchy).
Substitute `t = t* e^(i theta)` and use `psi(conj z) = conj psi(z)`:
`conj psi_k(q, Y') = (1/2 pi) integral conj( psi(q, Y', t* e^(i theta)) ) t*^(-k) e^(ik theta) d theta
= (1/2 pi) integral psi(conj q, conj Y', t* e^(-i theta)) t*^(-k) e^(ik theta) d theta
= psi_k(conj q, conj Y')`
(change of variable `theta -> -theta`). So each `psi_k` is reflection symmetric and real on real
`(q, Y')`. Hence `psi_k` is real at real points of the `(q, Y')` projection of `U`.
For `k = 0`: `psi_0 = lambda (Y'.Y')^(-1/2) alpha beta (3 s^2 - m)/2`, `s = Y'.q/(Y'.Y')`, `m = q.q/(Y'.Y')`.
The coefficient `alpha beta (3 s^2 - m)/2` has real coefficients in `(Y'.q, q.q, Y'.Y')`, so
it commutes with conjugation; the program
`quadratic_coefficient_is_real_and_symmetric` checks that exactly at two complex sample points
and that `alpha beta^2 + beta alpha^2 = alpha beta` for `alpha + beta = 1`.
The same argument gives all higher `psi_k`, whose coefficients are polynomial in `alpha, s, m`
with rational coefficients (the binomial series of the weights leaf).

## 5. What this does and does not give

* It closes the fourth sorry of the weights lemma: the holomorphic formula is the physical `Psi`
  at real `p` (on the domain of the correction in section 1), and `psi` is real at real points.
* It gives the first link of the induction that all Lie generators are real: the data `Psi_p` is
  real for real `p` with the reflection symmetry
  `Psi_{conj p}(conj z) = conj Psi_p(z)` for complex `p`. The induction step (that the Lie
  transform generated by a real generator is real, and that the construction commutes with
  conjugation) is **not shown here**.
* Not shown: the same facts after the change to action-angle variables (J3, J4 of the h21 leaf).
  The Kepler circle action is not real-analytic in the same way in the `u` coordinate; this lemma
  is about the Cartesian `(q, Y')` data only.
* The conjugation commuting with the principal branch is textbook (the branch is
  `exp(-(1/2) Log)` and `Log` of the conjugate is the conjugate of `Log` off the negative axis).
  It is used only in the direct check, not in the proof of (ii). The identity theorem in
  several variables (J3) is the one external fact the proof uses.
