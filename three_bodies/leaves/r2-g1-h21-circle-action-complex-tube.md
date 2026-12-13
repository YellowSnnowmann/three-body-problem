# R2 G1-H21. The circle action of I in closed form, and an invariant complex tube

Kind: textbook. Program:
[r2-g1-h21-circle-action-complex-tube.chem.py](r2-g1-h21-circle-action-complex-tube.chem.py).
Serves W3 of [h21-equivariant-normal-form](h21-equivariant-normal-form.md).
This is the second attack. It replaces the first write-up of this leaf.

**Status: proved-conditional, for a corrected statement.** The claim as written is
ill-posed in one place and needs care in a second (section 1). The corrected claim is
proved here. The missing idea is a **closed form** for `g_s`: Lagrange's `f` and `g`
coefficients with the Kepler equation in difference form. It is regular at the
circular orbit, it continues to complex points as one explicit formula, and it makes
`g_{2 pi} = id` an algebraic identity at every complex point. So the identity theorem
and general analytic ODE dependence are no longer needed. The program proves all the
algebra as exact polynomial identities, and the constants of the complex Kepler step
in exact rationals. What is left are four textbook facts, named as `sorry`:
uniqueness of ODE solutions, Weierstrass plus Cauchy estimates, a uniform-continuity
radius, and that Hamiltonian flows are symplectic.

## Joins by reading, and sources

* J1. **Setting.** `H0 = eps = u.u/2 - 1/|q|` on `(q,u)` in `R^3 x R^3`, parameter 1,
  `a = -1/(2 eps)`, `I = sqrt(a) = (-2 eps)^(-1/2)`. From the task text and leaf h21 J1.
* J2. **Note 52 section 2.** Read (lines 63 to 125). It builds its tubes from "a
  compact real set invariant under the actions". It proves holomorphic extension by
  Picard iteration and the group law "by analyticity". This leaf gives a closed form
  instead. Nothing here rests on note 52.
* J3. **`K_in`.** Read in
  [r2-g1-h21-data-exact-weights](r2-g1-h21-data-exact-weights.md) section 1 and 5.
  There `K_in` enters only through `a <= 1+c0`, `e <= 1/2`, and
  `|q| in [(1-c0)/2, 3(1+c0)/2]`. I take
  `K_in = {(q,u) real : 1 - c0 <= a <= 1 + c0, e <= 1/2}` with `0 < c0 < 1`. **Hand
  join**: that leaf does not write the set out as a formula. If the real `K_in` is
  smaller (for example also cut in the angle), replace it by its saturation, see
  section 1.
* J4. **Lagrange's f and g, and the Kepler equation in difference form.** The formulas
  are classical (Danby, *Fundamentals of Celestial Mechanics*; Battin): **not read,
  only recalled**. Nothing rests on the source. The program proves, as polynomial
  identities, that the formulas solve the ODE. So the formula is checked, not cited.
* J5. **Textbook analysis, not looked up.** (i) Uniqueness of solutions of an ODE with
  a locally Lipschitz field (Picard-Lindelof). (ii) A locally uniform limit of
  holomorphic functions is holomorphic (Weierstrass). (iii) Cauchy estimates on a
  polydisc. (iv) A Hamiltonian flow preserves the symplectic form. (v) The Banach
  fixed point theorem. Each is used by name. (i) to (iv) are the four `sorry`; (v) is
  used in its plain form with the contraction checked.
* Arnold-Kozlov-Neishtadt: **not read**. Nothing rests on it.
* No float run is used. All numbers in the program are exact rationals.

## 1. What is wrong with the claim as written

**Correction 1 (domain).** On `{eps<0, q != 0}` the flow of `I` is not complete.
`X_I = I^3 X_{H0}`. A point with `L = q x u = 0` lies on a radial orbit, `e = 1`, which
reaches `q = 0` in finite time. In the closed form this is visible: the radius is
`r = a Phi'(x)` and `Phi'(x) = 1 - e cos(x + E0)`, which vanishes at `x = -E0` when
`e = 1`. So `g_{2 pi} = id` makes sense only on `Sigma = {eps<0, L != 0}`, the set
`e < 1`. On `Sigma` the circular orbit (`e = 0`) is a regular point.

**Correction 2 (tube).** `T~_sigma = union_{s in [0,2pi]} g_s(T_sigma)` lies in
`T_{C sigma}(K)` only if `K` is `g`-invariant. If a point `z0` of `K` has `g_pi(z0)` at
distance `d > 0` from `K`, then for `sigma < d/(1 + C)` the tube `T~_sigma` contains
`g_pi(z0)`, which is not in `T_{C sigma}(K)`. Fix: use the saturation
`K~ = union_{s in [0,2pi]} g_s(K)`. **For the real `K_in` of J3 nothing changes**: `a`
and `e` are conserved by `g_s`, so `K_in` is already saturated. It is also `SO(3)`
invariant, and it lies in `Sigma`, since `e <= 1/2` gives
`L^2 = a(1 - e^2) >= (3/4)(1 - c0) > 0`. So for this `K_in` both corrections are
harmless, and the claim holds as written with `{eps<0, q != 0}` read as `Sigma`.

`K_in` is compact. On it `|q|` lies in `[a(1-e), a(1+e)]`, inside
`[(1-c0)/2, 3(1+c0)/2]`. Also `u.u = 2/|q| - 1/a <= 4/(1-c0)`, and
`eps <= -1/(2(1+c0)) < 0`. So it is closed and bounded in `R^6`, away from `q = 0` and
from `eps = 0`.

## 2. The closed form

For `z = (q,u)` in `C^6` put (bilinear dot products, principal roots)

    r0 = (q.q)^(1/2),  sg = q.u,  eps = u.u/2 - 1/r0,  a = -1/(2 eps),  w = a^(1/2),
    A = 1 - r0/a,      B = sg / w,

and, for the complex time `s`, let `x` solve the Kepler equation in difference form

    Phi(x) := x - A sin x + B (1 - cos x) = s.                          (K)

With `c = cos x`, `sn = sin x`:

    r  = a + (r0 - a) c + w sg sn          ( = a Phi'(x) )
    f  = 1 - (a/r0)(1 - c)                  G  = w r0 sn + a sg (1 - c)
    F  = -w sn / (r r0)                     Gd = 1 - (a/r)(1 - c)
    g_s(q, u) = ( f q + G u ,  F q + Gd u ).                             (L)

At real points of `Sigma`: `A = e cos E0`, `B = e sin E0` (`E0` the eccentric anomaly),
`A^2 + B^2 = e^2` (program, identity E), and `x` is the change of eccentric anomaly
while the mean anomaly moves by `s`. `G = w^3 (s - x + sin x)` on (K) (identity K1).
Here `w^3 s` is the physical time `s I^3`.

**Why (L) is the flow of `X_I`.** Here `X_I = I^3 X_{H0}` (section 4 (a)), that is
`dq/ds = w^3 u`, `du/ds = -w^3 q / (q.q)^(3/2)`. Differentiate (K): `Phi'(x) x' = 1`.
Since `a Phi'(x) = r` (identity K0), `x' = a/r`. The program proves, as polynomial
identities modulo `c^2 + sn^2 = 1`, using only `q.q = r0^2`, `q.u = sg` and
`u.u = 2/r0 - 1/a` at the start:

* L1. `q(s).q(s) = r^2`.
* L2. `u(s).u(s) = 2/r - 1/a`. So `eps` and with it `a` and `w` are the same at
  `g_s(z)` as at `z`, once `(q(s).q(s))^(1/2) = r`, that is once `Re r > 0`.
* L3 to L6. `df/ds = w^3 F`, `dG/ds = w^3 Gd`, `dF/ds = -w^3 f/r^3`,
  `dGd/ds = -w^3 G/r^3`. (The program checks the `x`-derivative forms; the chain
  factor is `x' = a/r`. The four reductions are written in its docstring.)

Then `dq/ds = f' q + G' u = w^3 (F q + Gd u) = w^3 u(s)` and
`du/ds = F' q + Gd' u = -w^3 (f q + G u)/r^3 = -w^3 q(s)/r^3`. With L1 and `Re r > 0`,
`r^3 = (q(s).q(s))^(3/2)`, so this is `X_I`. At `s = 0`, `x = 0`, and (L) gives
`(f, G, F, Gd) = (1, 0, 0, 1)`: the identity (program). By uniqueness of solutions
(J5 (i), `sorry` 1) the curve `s -> g_s(z)` of (L) is the flow of `X_I` through `z`.

**Why `g_{2 pi} = id` and `g_{s + 2 pi} = g_s`.** `Phi(x + 2 pi) = Phi(x) + 2 pi`.
If `x(s)` is the root of (K) (unique in a strip, section 3), then `x(s) + 2 pi` is the
root for `s + 2 pi`. Every coefficient in (L) depends on `x` only through `cos x` and
`sin x`. So `g_{s+2pi}(z) = g_s(z)`. Also `x(0) = 0`, so `x(2 pi) = 2 pi`, and
`g_{2pi}(z) = g_0(z) = z`. This holds at every complex point where section 3 applies.
No identity theorem is used.

## 3. The Kepler equation at complex points (explicit constants)

**Real case (any point of `Sigma`).** `Phi'(x) = 1 - e cos(x + E0) >= 1 - e > 0` and
`Phi(x + 2pi) = Phi(x) + 2pi`. So `Phi` is an increasing bijection of `R`, and (K) has a
unique real root `x(s)` for every real `s`. With `r = a Phi'(x) >= a(1 - e) > 0`, the
flow (L) is defined for all real `s`. **So `g_s` is complete on `Sigma`.**

**Complex case.** Fix `e1 = 1/2`, `h = 1/2`, `h' = 1/20`, `delta' = 1/20`. Let
`P` be the set of `(A,B)` in `C^2` with `|A - A_r|, |B - B_r| <= delta'` for some real
`(A_r, B_r)` with `A_r^2 + B_r^2 <= e1^2`. Let `S_h = {|Im x| <= h}`. Write
`psi(x) = -A sin x + B(1 - cos x)`, so (K) is `x = s - psi(x)`.

* For `x` in `S_h`: `|sin x|, |cos x| <= cosh(Im x) <= cosh h`. The real part
  `-A_r cos x + B_r sin x = -e cos(x + E0)` has modulus `<= e1 cosh h`. So
  `|psi'(x)| <= (e1 + 2 delta') cosh h =: Lip`.
* `psi_r(x) = e sin E0 - e sin(x + E0)` has `|Im psi_r(x)| <= e1 sinh h`, and the
  perturbation has modulus `<= delta' (1 + 2 cosh h)`.
* Program (exact rationals, with `cosh(1/2) <= 1.12763`, `sinh(1/2) <= 0.52110` from
  Taylor sums and a remainder bound): `Lip < 0.68 < 1`, and
  `h' + e1 sinh h + delta' (1 + 2 cosh h) <= h`.

So for `|Im s| <= h'` and `(A,B)` in `P`, the map `x -> s - psi(x)` sends `S_h` into
itself (imaginary parts) and is a contraction there (mean value along segments; `S_h`
is convex). `S_h` is closed in `C`, so complete. Banach (J5 (v)) gives a unique root
`x(s, A, B)` in `S_h`. The iterates `x_0 = s`, `x_{n+1} = s - psi(x_n)` are holomorphic
in `(s, A, B)` and converge uniformly, at rate `Lip^n`. So `x` is holomorphic (J5 (ii),
`sorry` 2). For real `s` and real `(A,B)` the map keeps `R`, so `x` is the real root.
Uniqueness in `S_h` gives `x(s + 2pi) = x(s) + 2pi` and `x(0) = 0` (as `psi(0) = 0`).

**The radius.** `Phi'(x) = 1 + psi'(x)` with `|psi'| <= Lip`. If `a = a_r (1 + eta)`
with `a_r > 0` and `|eta| <= 1/10`, then
`Re(r)/a_r = Re((1+eta)(1+psi')) >= 1 - 1/10 - Lip (1 + 1/10) > 0` (program). So
`Re r > 0`, `r != 0`, `(r^2)^(1/2) = r`, and `q(s).q(s) = r^2` is off `(-inf, 0]`.
The field `X_I` is holomorphic all along the curve: `eps` is unchanged (L2), so it stays
off `[0, inf)`, and `q.q` stays off `(-inf, 0]`.

**The neighbourhood.** On the open set `W = {q.q not in (-inf,0], eps not in [0,inf)}`
the functions `r0, sg, eps, a, w, A, B` are holomorphic, and at real points they are
the real ones. `K_in` is a compact subset of `W`. So they are uniformly continuous on
a compact neighbourhood. There is `delta > 0` such that, for every `z` with
`|z - z_r| <= 2 delta` for some `z_r` in `K_in`: `z` is in `W`,
`|A(z) - A(z_r)|, |B(z) - B(z_r)| <= 1/20`, and `|a(z) - a(z_r)| <= a(z_r)/10`
(`sorry` 3, an elementary step). Since `e(z_r) <= 1/2`, `(A,B)(z)` lies in `P`. Put
`N_rho = {z : dist(z, K_in) < rho}`. On `N_{2 delta}`, for `|Im s| < 1/20`, (L) is
defined and holomorphic in `(s, z)`. It is the flow of `X_I` and is `2 pi`-periodic
in `s`.

**Any compact `K` in `Sigma`.** If `e <= e1 < 1` on `K`, take `h` small with
`e1 cosh h < 1` and `e1 sinh h < h` (possible since `sinh h / h -> 1`). Then take
`delta'`, `h'`, `eta` small. Everything above goes through with other constants. This
gives (c) for any compact `K` in `Sigma`, after correction 2.

## 4. The corrected statement, and its proof

Let `K` be compact in `Sigma` and `g`-invariant (for example `K_in` of J3, or the
saturation of any compact subset of `Sigma`).

* **(a)** `X_{H0} = I^(-3) X_I`. Proof: `H0 = phi(I)` with `phi(I) = -1/(2 I^2)` and
  `phi'(I) = I^(-3)` (program, by an exact difference-quotient identity). So
  `d H0 = I^(-3) dI` and `X_{H0} = I^(-3) X_I`. As `I` is constant along both fields,
  the `H0`-flow for time `t` is `g_{t / I^3}`. For `t = 2 pi I^3` it is `g_{2 pi}`.
* **(b)** On `Sigma`, `g_s` is complete (section 3, real case), real-analytic (it is (L),
  a composition of analytic functions, with `x` analytic by the implicit function
  theorem as `Phi' >= 1 - e > 0`; or by section 3 near each compact set). It satisfies
  `g_{2 pi} = id` (section 2). It is symplectic (J5 (iv), `sorry` 4). It commutes with
  `SO(3)`: the coefficients `f, G, F, Gd` depend only on `q.q, q.u, u.u`, and (L) is
  linear in `(q,u)` with these coefficients. In fact it commutes with `SO(3, C)`. It
  fixes the outer variables, since `I` does not depend on them. The circular orbit is
  a regular point: (L) has no `1/e`, and no angle is defined from the perihelion.
* **(c)** With `delta` from section 3, put `N = N_delta`. Then:
  1. `(s, z) -> g_s(z)` is holomorphic on `{|Im s| < 1/20} x N_{2 delta}`. This set
     contains `[-2pi-1, 2pi+1] x N`, and in fact every real `s`. `M = sup |g_s(z)|`
     over `s` real and `z` in the closure of `N_{3 delta/2}` is finite: by periodicity
     only `s` in `[0, 2pi]` matters, and the set is compact. Cauchy estimates on
     polydiscs of radius `delta/(2 sqrt 6)` (J5 (iii), `sorry` 2) bound every
     derivative in `z` of order `<= m` on `N` by `m! M (2 sqrt 6 / delta)^m`,
     uniformly in real `s`.
  2. `g_{2 pi} = id` and `g_{s + 2pi} = g_s` on `N_{2 delta}` (section 2).
  3. Let `C = max(1, sup |D g_s|)` over real `s` and `N`. Let `sigma <= sigma0` with
     `C sigma0 < delta`. Then `T_sigma subset T~_sigma subset T_{C sigma}`, and
     `g_t(T~_sigma) = T~_sigma` for all real `t`.

**Proof of (c3).** `T_sigma subset T~_sigma`: take `s = 0`. For `z` in `T_sigma` pick
`z0` in `K` with `|z - z0| < sigma`. The segment from `z0` to `z` lies in the ball
`B(z0, delta)`, which lies in `N`. So
`|g_s(z) - g_s(z0)| <= C |z - z0| < C sigma`. Also `g_s(z0)` is in `K`, since `K` is
invariant. So `dist(g_s z, K) < C sigma`. That is `T~_sigma subset T_{C sigma}`, and
`T_{C sigma} subset N`. Invariance: let `y = g_s(z)` with `z` in `T_sigma`. Then `y` is
in `N`, so `g_t(y)` is given by (L). The curves `t -> g_t(g_s z)` and
`t -> g_{t+s}(z)` both solve the ODE with the same start. By uniqueness (`sorry` 1)
they agree. With periodicity, `g_t(y) = g_{(t+s) mod 2pi}(z)`, which is in `T~_sigma`.
So `g_t(T~_sigma) subset T~_sigma`. Apply this with `-t` to get equality. `C` and
`sigma0` depend only on `K` (through `delta` and `M`). The inner problem has no `p`,
so they do not depend on `p`.

An equivalent tube, as in note 52: `T'_tau = {z in N : dist(g_s z, K) < tau` for all
`s` in `[0, 2pi]}`. It is invariant by periodicity, and `T_{tau/C} subset T'_tau
subset T_tau`. Either one serves W3.

## 5. What this gives for W3

On the invariant tube `T = T~_sigma` put `A F = (1/2pi) int_0^{2pi} F o g_s ds`.

* `|A F|_T <= |F|_T`, because `g_s(T) = T`. `D(F o g_s) = DF(g_s) D g_s` gives
  `|D A F|_T <= C |DF|_T`. The domain of `A F` is the same `T`. **No loss of width.**
* Primitive: for `A Y = 0` put `chi = -(1/2pi) int_0^{2pi} s (Y o g_s) ds`. Then
  `chi o g_t = -(1/2pi) int_t^{t+2pi} (r - t) Y o g_r dr`. Differentiating, and using
  `Y o g_{r + 2pi} = Y o g_r`, gives `d/dt (chi o g_t) = -Y o g_t + A Y o g_t = -Y o g_t`.
  So `{chi, I} = -Y` in the convention `X_I chi = d/ds (chi o g_s)`. For the leaf's
  equation with `H0`, use `Y = I^3 Z`. This has mean zero when `A Z = 0`, because `I`
  is invariant. Bounds: `|chi|_T <= pi |Y|_T` and `|D chi|_T <= pi C |DY|_T`, on the
  same `T`. On a Fourier mode the primitive is `1/(ik)` (program). The weight `s - pi`
  of note 52 differs by a multiple of `A Y = 0`.
* If `Y` commutes with `SO(3)`, so do `A Y` and `chi`.

The only width spent is the one-time factor `C` between `T_sigma` and `T~_sigma`.
It is spent once, at the start, not at each step.

## 6. What the program checks, and what it leaves

`uv run chemlean` on the program: passes, and prints the line of its `@main`.
`--sorries`: "not finished (12 theorems; resting 1 on sorry)". The one theorem is
`circle_action_complex_tube`, with four named gaps:

1. uniqueness of ODE solutions (Picard-Lindelof), for the identification with the
   flow and the group law;
2. Weierstrass (holomorphy of the root `x`), and Cauchy estimates for derivatives of
   order `<= m`;
3. existence of the radius `delta` by uniform continuity (elementary, written above);
4. Hamiltonian flows are symplectic.

Checked in exact arithmetic, with no float:

* L1, L2, L3 to L6, K0, K1, E as polynomial identities in `Q[c, sn, w, r0, sg]` modulo
  `c^2 + sn^2 - 1`. The reduction `sn^2 -> 1 - c^2` gives a normal form, and the
  generator is monic in `sn`, so normal form zero is exactly membership in the ideal.
  This is a proof of the identity, not a sample.
* A control: a sign error in `G`, or dropping the energy relation, makes L1 fail. So
  the checker is not vacuous.
* The values at `x = 0` and at `x = 2 pi`.
* The constants of section 3: Taylor bounds for `cosh 1/2` and `sinh 1/2` with a valid
  tail bound, `Lip < 1`, the strip-invariance inequality, and `Re r > 0`.
* (a), and the Fourier-mode primitive.

## 7. Hand joins left open

* H1. J3: the real `K_in` is taken to be the set defined by `a` in `[1-c0, 1+c0]` and
  `e <= 1/2`. If it is cut further, use its saturation (correction 2). The weight
  bounds of the data leaf then hold on it, since that leaf uses only bounds on `a`,
  `e` and `|q|`, which are invariant (`|q|` through its range `[a(1-e), a(1+e)]`).
* H2. The chain-rule step from the `x`-derivative identities L3 to L6 to the
  `s`-derivatives (`x' = a/r`). It is written in the program's docstring and in
  section 2, and checked by hand only.
* H3. The constants of section 3 are checked for `e1 = 1/2`. For general compact sets
  in `Sigma` only the existence of constants is argued.
* H4. Real-analyticity of (L) on all of `Sigma` (not only near compact sets with
  `e <= 1/2`) uses the implicit function theorem at real points. This is textbook and
  not in the program.

## 8. Verdict

The claim is **ill-posed on collision orbits** (correction 1), and its tube inclusion
needs a **saturated** core (correction 2). For the real `K_in`, which is defined by
conserved quantities, the second correction is empty. With these readings the claim
is **true**. The closed form (L) settles the circular orbit (it is regular). It gives
`g_{2pi} = id` at complex points by algebra, not by the identity theorem. It gives a
holomorphic flow on an explicit strip of complex times. Status:
**proved-conditional** on the four named textbook facts and the hand join H1.
