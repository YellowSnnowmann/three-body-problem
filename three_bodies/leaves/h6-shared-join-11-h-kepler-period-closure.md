# h6-shared-join-11-h-kepler-period-closure: one Kepler period, proved once and extended

Shared join **h-kepler-period-closure** (a citation plus an analytic rule, not a chemlean rule).
It closes, once, the exact step that [h4-k3-twist-fixed-tube-majorant]
(h4-k3-twist-fixed-tube-majorant.md) states in Remark 4.2 (lines 200-205) and uses in Lemma 6.1
(lines 240-255): on the real elliptic set one Kepler period is `2 pi / omega`, so
`g_{2 pi} = Phi_{2 pi/omega} = id`; and the real-slice identity theorem extends that identity to
the complex tube `U` and its invariant sub-tube `T`.

Joins made by reading (no program checks): **none.**

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is
shown below. There is no `sorry`, no join made only by reading, no open reduction, and no case
dropped. The proof rests on two standard-analysis bases, both stated: the real Kepler ODE and its
closed-form ellipse (section B), and the power-series development behind the real-slice identity
theorem, which is itself a proved theorem of this tree (section C, citing
[h6-shared-join-6-h-real-slice-identity](h6-shared-join-6-h-real-slice-identity.md)). Chemlean
cannot check either base, so by [H-CLOSURE](H-CLOSURE.md) the node is barred from strict closure
exactly as every sibling shared-join leaf and the consumer already are. The join is no longer a read
join: Kepler periodicity is proved here, and the extension is a citation of a proved theorem.

## The shared statement

Fix the inner masses, write `mu > 0` for the inner reduced mass, and let `n = 2` or `3`. The inner
relative state is `z = (q,p)` in the real phase space `V := R^{2n}`, with

    H(z) = |p|^2/(2 mu) - mu/|q|,     q in R^n \ {0},
    X_H = (p/mu, -mu q/|q|^3),        so   qdot = p/mu,  pdot = -mu q/|q|^3,

and `Phi_t` the real flow of `X_H`. Let `L = q x p` (a vector for `n = 3`, the scalar
`q_1 p_2 - q_2 p_1` for `n = 2`), put `ell := |L|` in both cases, and set

    Sigma := { z = (q,p) in V : E(z) := H(z) < 0,  ell(z) > 0 }.

This is the **real elliptic set** of the consumer: energy strictly negative (a bound Kepler orbit)
and angular momentum nonzero (a nonradial one). It is open in `V`. Put

    a(z) := -mu/(2 E(z)) > 0,      omega(z) := a(z)^(-3/2) = (-2 E(z)/mu)^(3/2) > 0,

the semimajor axis and the mean motion, and define the reparametrised action

    g_s(z) := Phi_{s/omega(z)}(z).

**KC (Kepler closure).** For every `z in Sigma`, `Phi_{2 pi/omega(z)}(z) = z`; equivalently
`g_{2 pi}(z) = z`, i.e. `g_{2 pi} = id` on `Sigma`.

**RSC (real-slice closure).** Let `Omega` be a connected open subset of `C^{2n}` containing a
nonempty subset `Sigma'` of `Omega cap V` that is relatively open in `V` and lies in `Sigma`.
If `g_{2 pi}` is holomorphic on `Omega`, then `g_{2 pi} = id` on `Omega`.

RSC is exactly the real-slice identity theorem RSI of the sibling leaf, applied coordinatewise to
`g_{2 pi}(z) - z`; it is stated and cited in section C. Claims KC and RSC together are the shared
statement. Applied to `Omega` a connected component of the consumer's tube `U` that meets its
compact set `K`, they give `g_{2 pi} = id` on `U`, and hence on `T = T_r subset U`; that is
Remark 4.2 and the first line of Lemma 6.1.

## Consumers

The task lists one consumer.

* **[h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md).** **Read in full**,
  including section 1 (the normalisation, the ellipse invariant (E), the collision floor), Lemma
  4.1 and section 2 (the complex tube `U`), Remark 4.2, Lemma 5.1 (which uses `g_{2 pi} = id` to
  prove `g_s(T_r) = T_r`), and Lemma 6.1 (which states `g_{2 pi} = id on T`). Section E checks its
  instance against KC and RSC. Its own program's theorem
  `a_full_turn_is_the_identity_on_each_mode` checks only the mode factor `e^{2 pi i} = 1`; that is
  why this leaf supplies the period itself.

I also read the same statement, in the same form, in
[h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md) section 7.3, which repeats
"`g_s := Phi_{s/omega}` ... `g_{2 pi} = id` because it is the identity on the real elliptic set
(an open full-dimensional piece of `U`), which the identity theorem extends". It is not a task
consumer; it is an additional user, and KC plus RSC cover it unchanged.

## Sources actually read

* [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md): **read in full** (see
  above). Its normalisation, its `E < 0`, `L >= l_0 > 0` hypotheses on `K`, its ellipse invariant
  (E), and its tube `U` are the setting reproduced here.
* [h6-shared-join-6-h-real-slice-identity](h6-shared-join-6-h-real-slice-identity.md): **read in
  full**. Its theorem RSI is cited in section C. It is a *proved* theorem of this tree, not an
  unproven assertion; its own analysis base B1 is recorded there. The division of labour is exact:
  that leaf proves the identity theorem and, in its section C item 5, takes the Kepler return
  `Phi_{2 pi/omega}(z) = z` as standard theory; this leaf proves that return. Together the two
  leaves close the cluster with no unproven step except the shared analysis base.
* [h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md) section 7.3: **read** as an extra
  user of the same statement.
* Classical Kepler theory (the conic orbit, the Laplace-Runge-Lenz vector, the angular integral):
  **recalled and re-derived below, not looked up**. No paper is quoted and nothing rests on one.

## Joins made by reading (none)

No note, paper or leaf assertion is a premise. The proof of sections A.1 to A.5 derives conservation
of energy and angular momentum, the Laplace-Runge-Lenz vector, the conic equation, the eccentricity,
the angular integral and the period from the ODE and elementary calculus. Section C cites the RSI
theorem proved in the sibling leaf. The only inputs are the standard analysis bases B1 to B4 of
section B.

## A. The proof

Throughout, `r := |q|`, `q x p` is the cross product (for `n = 2`, `q` and `p` are read as vectors
in the plane `R^2 x {0} subset R^3`, so `q x p = (0,0, q_1 p_2 - q_2 p_1)`; the Kepler flow
preserves that plane). All statements are for real states.

### A.1 Energy and angular momentum are first integrals

Along a solution, with `qdot = p/mu` and `pdot = -mu q/r^3`,

    Edot = (mu q/r^3).qdot + (p/mu).pdot
         = (mu q/r^3).(p/mu) + (p/mu).(-mu q/r^3) = 0,
    Ldot = qdot x p + q x pdot
         = (p/mu) x p + q x (-mu q/r^3) = 0.

So `E` and `L` are constant, `ell` is constant, and `Sigma` is invariant under `Phi_t`.

### A.2 The real flow exists for all time and stays off collision

On `Sigma`, `E = |p|^2/(2 mu) - mu/r < 0` gives `mu/r = |p|^2/(2 mu) - E >= -E > 0`, hence

    r <= mu/(-E) = 2a < infinity.

A lower bound for `r` comes from the angular momentum. Since
`ell^2 = |q x p|^2 = r^2 |p|^2 - (q.p)^2 <= r^2 |p|^2`, we have `|p|^2 >= ell^2/r^2`, so

    E = |p|^2/(2 mu) - mu/r >= ell^2/(2 mu r^2) - mu/r.

Put `A := -E > 0` and multiply by `r^2 > 0`: `A r^2 - mu r + ell^2/(2 mu) <= 0`. The quadratic on
the left has product of roots `ell^2/(2 mu A) > 0` and sum of roots `mu/A > 0`; because it is
nonpositive at the actual `r`, its discriminant is nonnegative and both roots are positive. Writing
them `r_- <= r_+`, the orbit satisfies `r_- <= r <= r_+` with `r_- > 0` (indeed
`r_- >= ell^2/(2 mu^2) > 0`, since `ell > 0`). Also
`|p|^2 = 2 mu (E + mu/r) <= 2 mu (E + mu/r_-) < infinity`.

Thus the orbit stays in a fixed compact annulus `r_- <= r <= r_+`, away from `q = 0`, where `X_H`
is smooth, and with bounded velocity. By the standard continuation theorem for ODEs (B1),
`Phi_t(z)` exists and is unique for every real `t`.

### A.3 The orbit is planar, and the Laplace-Runge-Lenz vector is conserved

First, `q.L = q.(q x p) = 0` at the initial time, and
`d/dt (q.L) = qdot.L = (p/mu).L = (1/mu) p.(q x p) = 0`; likewise `p.L = 0`. So `q(t)` and `p(t)`
lie in the fixed plane `P` through `0` perpendicular to `L`.

Define the Laplace-Runge-Lenz vector

    A := p x L - mu^2 q/r.

Since `L` is constant,

    Adot = pdot x L - mu^2 d/dt(q/r),
    pdot x L = (-mu q/r^3) x L = -(mu/r^3) q x L,
    q x L = q x (q x p) = q (q.p) - p r^2,
    d/dt(q/r) = qdot/r - q (q.qdot)/r^3 = p/(mu r) - q (q.p)/(mu r^3).

Therefore

    pdot x L = -(mu/r^3) q (q.p) + (mu/r) p,
    -mu^2 d/dt(q/r) = -(mu/r) p + (mu/r^3) q (q.p),

and the two right-hand sides sum to `0`. Hence `A` is constant along the orbit.

**Conic equation.** Using `(p x L).q = L.(q x p) = ell^2` (a cyclic scalar triple product) and
`|q| = r`,

    A.q = (p x L).q - mu^2 r = ell^2 - mu^2 r.                             (A.1)

**Norm and eccentricity.** Since `p.L = 0`, `|p x L|^2 = |p|^2 ell^2`. Expanding `|A|^2` and using
`(p x L).q = ell^2`,

    |A|^2 = |p|^2 ell^2 - 2 mu^2 ell^2/r + mu^4.

From `E = |p|^2/(2 mu) - mu/r` we get `|p|^2 - 2 mu^2/r = 2 mu E`. Hence

    |A|^2 = mu^4 + 2 mu E ell^2.                                           (A.2)

Define the eccentricity `e := |A|/mu^2 >= 0`. Dividing (A.2) by `mu^4`,

    e^2 = 1 + 2 E ell^2/mu^3.                                              (A.3)

Because `E < 0`, `e^2 < 1`, so `0 <= e < 1`. Also, with `a := -mu/(2E) > 0`,

    1 - e^2 = -2 E ell^2/mu^3 = ell^2/(mu^2 a).                            (A.4)

**The ellipse.** If `A != 0`, let `theta` be the angle from `A` to `q` in the plane `P`, so
`A.q = |A| r cos(theta) = e mu^2 r cos(theta)`. Equation (A.1) then gives
`e mu^2 r cos(theta) = ell^2 - mu^2 r`, i.e.

    r(theta) = p_0 / (1 + e cos(theta)),     p_0 := ell^2/mu^2.           (A.5)

If `A = 0`, then (A.1) reads `0 = ell^2 - mu^2 r`, so `r = ell^2/mu^2 = p_0` is constant; this is
(A.5) with `e = 0` (the angle is then immaterial). Since `0 <= e < 1`, the denominator in (A.5)
satisfies `1 + e cos(theta) >= 1 - e > 0`, so `r(theta)` is a positive `2 pi`-periodic smooth
function: a bound elliptic orbit with focus at the origin. Finally, from (A.4),

    p_0 = ell^2/mu^2 = a (1 - e^2).                                       (A.6)

### A.4 One revolution: the physical period is `2 pi a^(3/2) = 2 pi/omega`

Orient the plane `P` so that `L` is the positive normal. The polar angle `phi` of `q` about the
origin then obeys `ell = mu r^2 phidot`, i.e.

    phidot = ell/(mu r^2) > 0.                                            (A.7)

(For `n = 3` this is the signed scalar angular momentum about the normal `L/ell`; for `n = 2` it is
the scalar `L`.) Let `theta = phi - phi_A`, where `phi_A` is the fixed direction of `A` (take
`phi_A = 0` when `A = 0`); then `thetadot = phidot > 0` by (A.7).

Hence `t |-> theta(t)` is a strictly increasing `C^1` bijection of `R` onto `R`, and the time to
advance the angle by `2 pi` is

    T := int_0^{2 pi} (dt/d theta) d theta = (mu/ell) int_0^{2 pi} r(theta)^2 d theta,   (A.8)

the substitution rule for a strictly monotone `C^1` map (B2). Insert (A.5):

    T = (mu p_0^2/ell) J(e),      J(e) := int_0^{2 pi} d theta/(1 + e cos(theta))^2.

**The angular integral.** For `0 <= e < 1`, put `alpha := 1 + e > 0` and `beta := 1 - e > 0`.
The substitution `t = tan(theta/2)` maps `(0, 2 pi)` onto `R` with `d theta = 2 dt/(1+t^2)` and
`cos(theta) = (1-t^2)/(1+t^2)`, so

    1 + e cos(theta) = (alpha + beta t^2)/(1 + t^2),
    J(e) = 2 int_R (1+t^2)/(alpha + beta t^2)^2 dt.

Because `1 + t^2 = ((alpha + beta t^2) - 2e)/beta`,

    (1+t^2)/(alpha + beta t^2)^2 = (1/beta)/(alpha + beta t^2)
                                   - (2e/beta)/(alpha + beta t^2)^2.

The two elementary integrals over `R` are (for `alpha, beta > 0`; verified by differentiating the
displayed antiderivatives, B3)

    int_R dt/(alpha + beta t^2)   = pi/sqrt(alpha beta),
    int_R dt/(alpha + beta t^2)^2 = pi/(2 alpha^(3/2) beta^(1/2)).

Therefore

    J(e) = 2 [ (1/beta) pi/sqrt(alpha beta) - (2e/beta) pi/(2 alpha^(3/2) beta^(1/2)) ]
         = (2 pi/(beta alpha^(3/2) beta^(1/2))) (alpha - e)
         = 2 pi/(alpha beta)^(3/2)
         = 2 pi/(1 - e^2)^(3/2),                                           (A.9)

where `alpha - e = 1` and `alpha beta = 1 - e^2` were used. (At `e = 0` this reads `J(0) = 2 pi`,
which is immediate.)

Now insert (A.9), (A.6) and (A.4) into (A.8):

    T = (mu p_0^2/ell) * 2 pi/(1-e^2)^(3/2)
      = (mu a^2 (1-e^2)^2/ell) * 2 pi/(1-e^2)^(3/2)
      = (2 pi mu a^2/ell) * sqrt(1-e^2)
      = (2 pi mu a^2/ell) * (ell/(mu sqrt(a)))
      = 2 pi a^(3/2).                                                      (A.10)

Since `omega = a^(-3/2)`, this is `T = 2 pi/omega`.

### A.5 The whole state returns after one period, so `g_{2 pi} = id` on `Sigma`

By (A.5), the position is `q(t) = R(theta(t))`, where

    R(theta) := r(theta) (cos(theta + phi_A), sin(theta + phi_A))

is a `C^1`, `2 pi`-periodic function of `theta` (in the plane `P`). Since `theta(t + T) = theta(t) + 2 pi`,

    q(t + T) = R(theta(t) + 2 pi) = R(theta(t)) = q(t).

Differentiating `q(t) = R(theta(t))` gives `qdot(t) = R'(theta(t)) thetadot(t)`. By (A.7) and
(A.5), `thetadot = ell/(mu r(theta)^2)` is also `2 pi`-periodic in `theta`, and `R'` is
`2 pi`-periodic, so `qdot(t + T) = qdot(t)`. With `p = mu qdot`,

    p(t + T) = p(t).

Therefore `Phi_T(z) = z` at `T = 2 pi a^(3/2) = 2 pi/omega(z)`, which is KC. Since `omega` is a
function of the conserved energy `E`, it is constant along the orbit, so
`g_{2 pi}(z) = Phi_{2 pi/omega(z)}(z) = Phi_{T(z)}(z) = z`. Hence `g_{2 pi} = id` on `Sigma`.

## B. The standard analysis base (stated, not read from any source)

* **B1 (real ODE continuation).** For a `C^1` vector field on an open set, through each point
  there is a unique maximal local solution; if a finite-time trajectory stays in a compact subset
  of the domain, it extends past that time. (Used in A.2.)
* **B2 (substitution and monotone inverse).** A strictly increasing `C^1` map `t |-> theta(t)` with
  `thetadot > 0` has a `C^1` inverse, and `int_{theta(t_1)}^{theta(t_2)} (dt/d theta) d theta =
  t_2 - t_1`. (Used in A.4.)
* **B3 (elementary integrals).** For `alpha, beta > 0`,
  `int_R dt/(alpha + beta t^2) = pi/sqrt(alpha beta)` and
  `int_R dt/(alpha + beta t^2)^2 = pi/(2 alpha^(3/2) beta^(1/2))`. The antiderivatives
  `(1/sqrt(alpha beta)) arctan(t sqrt(beta/alpha))` and
  `t/(2 alpha (alpha + beta t^2)) + (1/(2 alpha sqrt(alpha beta))) arctan(t sqrt(beta/alpha))`
  differentiate to the integrands; the limits at `+/- infinity` use `arctan(+/- infinity) =
  +/- pi/2`. (Used in A.4.)
* **B4 (chain rule and derivative of `q/r`).** Ordinary calculus in `R^n`. (Used throughout.)

These are textbook facts, recalled and stated, not looked up in a paper. They are not claims about
the three-body problem.

## C. The extension: the real-slice identity theorem (cited, proved in this tree)

The extension step is exactly the **real-slice identity theorem RSI** of
[h6-shared-join-6-h-real-slice-identity](h6-shared-join-6-h-real-slice-identity.md), whose section
A proves it and whose section C checks this consumer's instance. Stated:

**RSI.** Let `N >= 1`, `Omega` a nonempty connected open subset of `C^N`, and `V` a real form of
`C^N` (`dim_R V = N`, `V cap iV = {0}`). Let `Sigma'` be a nonempty subset of `Omega cap V` that is
relatively open in `V`. If `f : Omega -> C` is holomorphic and `f = 0` on `Sigma'`, then `f = 0`
on `Omega`.

Its proof (in the sibling leaf) is Taylor coefficient rigidity at a point of `Sigma'` followed by
connectedness; the single analytic base is the power-series development of a holomorphic function
of several variables. That is the same base the consumer already carries for its T-Identity'
(section 10). This leaf uses RSI as a proved theorem, not as an assertion to be taken on trust; it
does not reprove it.

**Application (RSC).** Take `N = 2n`, `V = R^{2n}`, and `Omega` a connected open subset of `C^{2n}`.
Suppose `Omega` contains a nonempty `Sigma' subset Omega cap V` with `Sigma' subset Sigma`, relatively
open in `V`, and `g_{2 pi}` holomorphic on `Omega`. For each coordinate `j`, set

    f_j(z) := (g_{2 pi}(z))_j - z_j.

Each `f_j` is holomorphic on `Omega`. On `Sigma'`, A.5 gives `g_{2 pi}(z) = z`, so `f_j = 0` there.
RSI gives `f_j = 0` on `Omega` for every `j`, i.e. `g_{2 pi} = id` on `Omega`. That is RSC.

## D. The consumer's instance, checked

Take the setting of [h4-k3-twist-fixed-tube-majorant]
(h4-k3-twist-fixed-tube-majorant.md).

1. **The set.** `K` is a compact set of nonradial inner Kepler states with `H_inner` in a compact
   subinterval `[E_-, E_+]` of `(-inf, 0)` and `|q x p| >= l_0 > 0`; it is a union of full inner
   Kepler orbits. Hence `K subset Sigma`. `Sigma` is open in `V` because `E` and `L` are continuous
   where `q != 0`, and `ell > 0` already forces `q != 0`.
2. **Two dimensions.** `n = 2` or `3`, so `N = 2n`; `V = R^{2n}` has `dim_R V = 2n = N` and
   `V cap iV = {0}`, a real form. This is the hypothesis of RSI, not a stronger or weaker condition.
3. **The tube.** `U` is the open neighbourhood of `K` from the consumer's Lemma 4.1, `U subset D`,
   and `T = T_r` is the invariant tube of Lemma 5.1, `T subset U`. Let `Omega` be a connected
   component of `U` meeting `K`. Then `Sigma' := Sigma cap Omega` is nonempty (it contains the
   points of `K cap Omega`, which are interior to `Omega`) and relatively open in `V`.
4. **Holomorphy of `g_{2 pi}`.** On the complex tube, `Phi_tau` is holomorphic in `(z, tau)` for
   `|tau| <= T_*` (Lemma 4.1), `omega(z) = (-2H(z)/mu)^(3/2)` is holomorphic with
   `|2 pi/omega(z)| <= 2 pi/omega_min < T_*` (section 2), and `tau(z) := 2 pi/omega(z)` is
   holomorphic. So `g_{2 pi}(z) = Phi_{tau(z)}(z)` is holomorphic on `Omega` (a composition).
5. **The vanishing.** By A.5, `g_{2 pi} = id` on `Sigma`; in particular `f_j = 0` on `Sigma'`.
6. **Conclusion.** RSC gives `g_{2 pi} = id` on `Omega`. The argument is componentwise; every
   component of `U` that meets `K` is covered, with the same constants. Since `phi(z) < r` puts `z`
   and its whole orbit within `{dist(., K) < r} subset U`, and for small `r` that set lies in the
   components of `U` meeting `K`, `g_{2 pi} = id` on `T` as well. This proves Remark 4.2 and the
   first sentence of Lemma 6.1.

The consumer's Lemma 4.1, section 2, and Lemma 5.1 supply the tube, the holomorphy and the
invariant `T`; this leaf supplies the period (KC) and the extension (RSC). Nothing in the consumer
is weakened or changed.

## E. Sharpness of the hypotheses

1. **`ell > 0` is necessary.** At `ell = 0` the orbit is radial: `q` stays on a line through `0`
   and reaches `q = 0` in finite time for `E < 0`, so there is no smooth return after `2 pi/omega`
   and no circle action on `q != 0`. The consumer's `K` is nonradial with `ell >= l_0 > 0`, so this
   case is excluded by hypothesis, not silently dropped.
2. **`E < 0` is necessary.** For `E >= 0` the orbit is parabolic or hyperbolic and unbounded; there
   is no period. The consumer has `E <= E_+ < 0` on `K`.
3. **The real-slice form is necessary.** RSI needs vanishing on a relatively open piece of a real
   form. The sibling leaf's section D shows that a complex line (real dimension `N`) is not enough;
   here `Sigma` lies in the real form `R^{2n}`, so the hypothesis holds.
4. **No case is dropped.** The proof covers `A != 0` and `A = 0` (equations (A.5) and the following
   sentence), every `0 <= e < 1`, and every connected component of the tube. The equality
   `1 + e cos(theta) >= 1 - e > 0` keeps the parametrisation regular on the whole ellipse.

## F. What is proved, and the exact blocker to strict closure

* **Proved, every step shown modulo B1 to B4 and the cited RSI:** KC (the physical period
  `T = 2 pi a^(3/2) = 2 pi/omega`, and the return of both `q` and `p`) and RSC (the extension to
  each connected component of the complex tube). The proof covers the planar and spatial cases, the
  circular and eccentric cases, and every component.
* **No `sorry`:** the companion program's `--sorries` run lists none.
* **No join made by reading:** section "Joins made by reading". The RSI theorem is proved in the
  sibling leaf; it is a theorem, not a read assertion.
* **No open reduction:** the proof is not reduced to another open obligation.
* **The exact blocker to `strict_closed`:** the argument is a hand proof over the real Kepler ODE,
  its closed-form conic solution, elementary integrals, and the power-series base of RSI. Chemlean's
  prover works in exact arithmetic on algebraic claims; it cannot quantify over a real ODE flow, a
  monotone inverse, an improper integral, or holomorphic functions of several variables. This is
  the same "bar from an unshown analysis base" that [H-CLOSURE](H-CLOSURE.md) applies to the k7
  clock family, that the consumer records for its own hand proof, and that the sibling
  [h6-shared-join-6-h-real-slice-identity](h6-shared-join-6-h-real-slice-identity.md) records for
  B1. No new chemlean proof rule is essential for the hand proof; if one were demanded for the
  identity-theorem step alone, it would need a new rule with its part in `certificates.py`, its
  tests, and an ADR, which is not proposed here. The right status is `proved` with
  `strict_closed = false`, and the residual is the analysis base B1 to B4 plus the sibling's B1.

## G. Checks

The companion program
[h6-shared-join-11-h-kepler-period-closure.chem.py](h6-shared-join-11-h-kepler-period-closure.chem.py)
checks only finite exact algebra: conservation of energy and angular momentum in components; the
Laplace-Runge-Lenz norm identity, the conic equation, and the eccentricity relation; the ellipse
invariant and `p_0 = a(1-e^2)`; the cleared period identity
`mu p_0^2 = a u ell (1-e^2) s` (with `u = a^(1/2)`, `s = sqrt(1-e^2)`, `ell = mu u s`), which is
the algebraic core of `T = (mu p_0^2/ell) 2 pi/(1-e^2)^(3/2) = 2 pi a^(3/2) = 2 pi/omega` after
cancelling the positive factors `ell`, `s`, `1-e^2`; the third-law form `omega T = 2 pi`; an exact
eccentric sample (`mu = 1`, `a = 25`, `e = 3/5`, `ell = 4`, `T/2 pi = 125 = a u`); and the mode
factor `e^{2 pi i} = 1`. It does not check the ODE flow, the monotone substitution, the improper
integral, or RSI; those are the hand proof.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-11-h-kepler-period-closure.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-11-h-kepler-period-closure.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-11-h-kepler-period-closure.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-11-h-kepler-period-closure.chem.py

Results (this pass):

    three_bodies/leaves/h6-shared-join-11-h-kepler-period-closure.chem.py: ok (14 theorems; resting 10 on assumptions)
    three_bodies/leaves/h6-shared-join-11-h-kepler-period-closure.chem.py: ok (14 theorems; resting 10 on assumptions)   [--sorries]
    All checks passed!                       [ruff check]
    1 file already formatted                 [ruff format --check]

No float run is used. `--sorries` lists no `sorry`. The 10 theorems "resting on assumptions" have
only the genuine hypotheses in their `given` (for example `e^2 < 1`, `u^2 = a`, `s^2 = 1-e^2`,
`ell = mu u s`), not unproven steps.
