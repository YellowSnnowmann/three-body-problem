# h6-shared-join-12-h-kepler-global-flow: bounded negative-energy surfaces and the global real Kepler flow

Shared join **12** of the H cluster: the real-time global existence and the compactness of the flow
image that the consumer invokes as a standard fact. The task's source is
[h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md) section 4, line 166-168,

> On the real set `K` the Kepler flow is defined for all real time, so its two-sided image
> `K_* = Phi_{[-T_*,T_*]}(K)` is compact and disjoint from `{q = 0}` (each point lies on an orbit of
> `K`, so the section-1 estimates apply),

with the section-1 collision floor supplying the "`q != 0`" and "stays a positive distance from
`{q = 0}`" halves. The consumer's own program checks only the scalar algebra of this floor
(`the_energy_caps_the_radius`, `the_collision_floor_is_positive_with_mu_squared`); it checks no ODE,
no continuation, no compactness and no continuity. This file proves the whole statement once, for
the real inner Kepler problem in every dimension `n = 2` or `3`.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is shown
below. There is no `sorry`, no join made only by reading, no open reduction and no missing case. The
base is the standard ODE theory, elementary calculus and point-set topology of section B, stated
precisely. Chemlean cannot check a solution of a differential equation on an interval of real times,
a compactness argument, or a continuity argument, so by [H-CLOSURE](H-CLOSURE.md) the node is barred
from strict closure exactly as the consumer already records for its own section-10 inputs. The join
itself is no longer a read join: it is a theorem with a written proof.

## The shared statement

Let `n in {2,3}`. The real inner Kepler phase space is `U = {(q,p) in R^n x R^n : q != 0}`, with fixed
`mu > 0` and the real-analytic vector field

    q' = p/mu,        p' = -mu q/|q|^3,        X(q,p) = (p/mu, -mu q/|q|^3),

the Hamiltonian field of `H(q,p) = |p|^2/(2 mu) - mu/|q|`. Write `E = H(q,p)`,
`J = q x p` and `L = |J|` (`J` is the scalar `q_1 p_2 - q_2 p_1` for `n = 2`, the cross product for
`n = 3`; `|.|` is the Euclidean norm on `R^n`). Let `(q,p): (t_-,t_+) -> U` be the maximal solution
of the ODE through a real state `(q_0,p_0)` with `E_0 = H(q_0,p_0) < 0` and `L_0 = |q_0 x p_0| > 0`.

**K-GLOB (bounded surface and global flow).**

1. **Invariants.** `H(q(t),p(t)) = E_0` and `|q(t) x p(t)| = L_0` for every `t in (t_-,t_+)`.
2. **Trap and surface bound.** Put `A = -E_0 > 0`, `D = mu^2 - 2 A L_0^2/mu` (so `0 <= D < mu^2`)
   and `r_pm = (mu +- sqrt D)/(2 A)`. Then, with `r(t) = |q(t)|`,

       0 < r_- = L_0^2 / (mu (mu + sqrt D))  <=  r(t)  <=  r_+ = (mu + sqrt D)/(2 A)  <=  mu/A = -mu/E_0 = 2 a,

   where `a = -mu/(2 E_0)` is the semimajor axis. In particular `r_- >= L_0^2/(2 mu^2) > 0`: the
   negative-energy surface is contained in `{|q| <= -mu/E_0}`, and on the nonradial part
   `L_0 > 0` it is collision-free.
3. **Global existence.** `(t_-,t_+) = R`: the maximal real solution is defined for all real time.

**K-COMPACT (compact flow image).** Let `-inf < E_- <= E_+ < 0` and `l_0 > 0`. Let `K subset U` be
compact with `E(z) in [E_-,E_+]` and `L(z) >= l_0` for every `z in K`. For every finite
`T_* in (0,inf)`,

    K_* := { Phi_tau(z) : z in K, |tau| <= T_* }

is compact and disjoint from `{q = 0}`; in fact `K_*` lies in the closed box
`r_box <= |q| <= -mu/E_+`, `|p|^2 <= 2 mu (E_+ + mu/r_box)`, with `r_box = l_0^2/(2 mu^2) > 0`.

**The differential and integral readings.** A "solution" is a `C^1` map satisfying the ODE. The
integral form `(q,p)(t) = (q_0,p_0) + int_{t_0}^t X((q,p)(s)) ds` is equivalent by the fundamental
theorem of calculus. The continuations of clause 3 and of K-COMPACT are the maximal ones, so the
conclusions do not depend on a choice of local branch.

**Why this is not a weakened statement.** The claim holds for every energy below `0` and every
nonzero angular momentum, with no smallness, no bound on `T_*`, no restriction to planar motion and
no assumption that `K` is a union of full orbits. The constants `r_pm` and `r_box` are explicit and
depend only on `mu, E_0, L_0` (respectively `mu, E_+, l_0`). Sharpness in section D shows that
`E < 0` and `L > 0` are each used where the proof uses them.

## Consumer

Only one consumer is listed in the task.

* **[h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md)**, section 4, line 166-168
  (quoted above), with the section-1 collision floor. The instance is checked in section E. In that
  consumer, `K` is a compact set of nonradial inner Kepler ellipses with `H_inner(K) subset
  [E_-,E_+] subset (-inf,0)` and `|q x p| >= l_0 > 0` (Statement and sections 1-2), `T_* =
  4 pi/omega_min + 1` is finite, and `Phi_tau` is the inner Kepler flow. K-GLOB supplies "defined
  for all real time"; K-COMPACT supplies "`K_*` compact and disjoint from `{q = 0}`"; and clause 1
  supplies the later sentence of Lemma 4.1 that each point of `K_*` "keeps `H_inner` in
  `[E_-,E_+]`, its angular momentum nonzero and `q != 0`".

The task lists no other consumer, and only that instance is checked here. The statement is generic
in `n`, `mu`, `E_0`, `L_0` and `K`, so it would serve any other leaf that quotes the same fact.

## Sources actually read

* [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md): the header and Statement,
  section 1 (the ellipse invariant and the collision floor) in full, section 2 (the fixed complex
  domain), section 4 (the quoted sentence and Lemma 4.1) in full, and sections 10 and 11. Sections
  3 and 5-9 were not read in full; the only passage this file serves is the section-4 sentence and
  its section-1 inputs, both read.
* [h6-shared-join-7-h-ode-uniqueness](h6-shared-join-7-h-ode-uniqueness.md): read in full. It is the
  companion shared-join file in the same series and supplies the consumer's **T-uniqueness**, which
  makes the flow map single-valued. It is a proved theorem of this tree, not a read join, and is used
  here only in that role (see "Joins made by reading").
* [H-CLOSURE](H-CLOSURE.md): read for the strict-closure rule and the existing analysis-base bar.
* [h6-shared-join-13-h-symplectic-pullback-field](h6-shared-join-13-h-symplectic-pullback-field.md):
  the header only, read for the series' status and analysis-base conventions. Not a premise.
* The companion program [h6-shared-join-12-h-kepler-global-flow.chem.py]
  (h6-shared-join-12-h-kepler-global-flow.chem.py): read in full.
* No note of this tree and no external paper is used. The standard ODE theory, calculus and topology
  of section B are recalled and stated, not read from any source. No float run is made.

## Joins made by reading (none)

No assertion of a note, a leaf or a paper is a premise. The only inputs are the base facts B1-B5 of
section B, which are general analysis and general topology, stated precisely. The uniqueness half of
B1 is proved in full in [h6-shared-join-7-h-ode-uniqueness](h6-shared-join-7-h-ode-uniqueness.md);
citing it only keeps this file from repeating that proof, and it is a theorem, not a read join. The
consumer already carries that same theorem as **T-uniqueness**.

## A. The proof

### A.1 The two first integrals

**Lemma A.1.** Along any `C^1` solution, `dH/dt = 0` and `dJ/dt = 0`.

*Proof.* By the chain rule and the ODE,

    dH/dt = (mu q/|q|^3) . q' + (p/mu) . p'
          = (mu q/|q|^3) . (p/mu) + (p/mu) . (-mu q/|q|^3) = 0.

For `J`: with `q' = p/mu` and `p' = -mu q/|q|^3`, the product rule gives, in `n = 3`,
`dJ/dt = q' x p + q x p' = (p/mu) x p + q x (-mu q/|q|^3) = 0 + 0 = 0`, since a vector is parallel
to itself in a cross product. In `n = 2`, the same computation on the scalar
`J = q_1 p_2 - q_2 p_1` gives `q_1' p_2 + q_1 p_2' - q_2' p_1 - q_2 p_1' = (p_1/mu) p_2 +
q_1(-mu q_2/|q|^3) - (p_2/mu) p_1 - q_2(-mu q_1/|q|^3) = 0`. Since `dJ/dt = 0`, `J` is constant
along the solution, so `L = |J| = L_0` is constant on its interval. QED

Thus `E(t) = E_0` and `L(t) = L_0` for every `t in (t_-,t_+)`.

### A.2 The radial decomposition

**Lemma A.2.** For every `(q,p) in U`, writing `r = |q|` and `L = |q x p|`, one has
`|p|^2 >= L^2/r^2`.

*Proof.* In `n = 3`, decompose `p = p_par + p_perp` with `p_par` parallel to `q` and `p_perp`
orthogonal to it. Then `p_par . p_perp = 0`, so `|p|^2 = |p_par|^2 + |p_perp|^2 >= |p_perp|^2`, and
`|q x p| = |q x p_perp| = r |p_perp|`, so `|p_perp|^2 = L^2/r^2`. In `n = 2`, the same identity
holds with `p_perp = ((q_1 p_2 - q_2 p_1)/r) q^perp`; the two components `(p . q)/r` and
`(q_1 p_2 - q_2 p_1)/r` are orthogonal, so `|p|^2` is their sum of squares and the second is `L^2/r^2`.
QED

### A.3 The energy-angular-momentum quadratic

**Lemma A.3.** On the solution, with `A = -E_0 > 0`, `L = L_0 > 0` and `r = r(t) > 0`, the number
`r` satisfies

    A r^2 - mu r + L^2/(2 mu) <= 0.                                   (Q)

*Proof.* By `E_0 = |p|^2/(2 mu) - mu/r`, Lemma A.2 gives
`E_0 >= L^2/(2 mu r^2) - mu/r`. Multiply by `r^2 > 0` and substitute `E_0 = -A`:
`-A r^2 >= L^2/(2 mu) - mu r`, which is (Q). QED

### A.4 The roots of the quadratic

**Lemma A.4.** Let `A > 0`, `L > 0` and suppose there is a real state with `H(q,p) = -A` and
`|q x p| = L`. Put `D = mu^2 - 2 A L^2/mu`. Then `0 <= D < mu^2`, the roots

    r_- = (mu - sqrt D)/(2 A),     r_+ = (mu + sqrt D)/(2 A)

are real and satisfy `0 < r_- < r_+`, `A (r - r_-)(r - r_+) = A r^2 - mu r + L^2/(2 mu)`, and

    r_- = L^2/(mu (mu + sqrt D)) >= L^2/(2 mu^2),       r_+ <= mu/A.   (R)

*Proof.* If there is a real state with energy `-A` and angular momentum `L`, Lemma A.3 gives (Q) at
its radius `r > 0`. A quadratic `A x^2 - mu x + L^2/(2 mu)` with `A > 0` that is `<= 0` at some real
`x` has discriminant `mu^2 - 4 A . L^2/(2 mu) = D >= 0`. And `D < mu^2` because `-2 A L^2/mu < 0`.
Hence `0 <= sqrt D < mu`, so both `r_pm` are positive and `r_- < r_+`. The factorisation follows by
comparing coefficients; the sum is `mu/A` and the product is `L^2/(2 mu A)`. Rationalising,
`(mu - sqrt D)(mu + sqrt D) = mu^2 - D = 2 A L^2/mu`, so
`r_- = (2 A L^2/mu)/(2 A (mu + sqrt D)) = L^2/(mu (mu + sqrt D))`. Since `sqrt D >= 0`,
`mu + sqrt D <= 2 mu`, giving `r_- >= L^2/(2 mu^2)`; and `sqrt D <= mu` gives
`r_+ = (mu + sqrt D)/(2 A) <= 2 mu/(2 A) = mu/A`. QED

**Corollary A.5 (the trap).** On the solution, `r_- <= r(t) <= r_+` for all `t in (t_-,t_+)`.

*Proof.* By Lemma A.3, `r(t)` satisfies (Q); by Lemma A.4 the quadratic is `A (r - r_-)(r - r_+)`
with `A > 0`, so (Q) holds exactly on the closed interval `[r_-,r_+]`. QED

*The companion program checks this scalar algebra exactly:* the cap `r <= -mu/E`
(`the_energy_caps_the_radius`), the inequality (Q) from the energy
(`the_quadratic_comes_from_energy_and_angular_momentum`), the factorisation
(`the_quadratic_factors_through_its_roots`), the Vieta sum and product
(`vieta_sum_and_product_of_the_roots`), the rationalisation and the floor `L^2/(2 mu^2)`
(`the_lower_root_is_rationalized`, `the_lower_root_is_at_least_l_squared_over_two_mu_squared`), the
strict positivity (`the_lower_root_is_positive_when_l_is_positive`), the cap `r_+ <= mu/A`
(`the_upper_root_is_at_most_mu_over_a_minus_e`), and the eccentric sample `a = 5, e = 3/5` with
turning points `2` and `8` (`an_eccentric_sample_has_the_expected_turning_points`). The proof above
supplies the ODE, which the program does not check.

### A.5 A velocity bound and the compact trap

**Lemma A.6.** On the solution, `|p(t)|^2 = 2 mu (E_0 + mu/r(t)) <= 2 mu (E_0 + mu/r_-)`, a finite
constant depending only on `E_0, L_0, mu`.

*Proof.* `|p|^2/(2 mu) = E_0 + mu/r` from the definition of `H`, and `r >= r_-`. The right side is
finite because `r_- > 0`. QED

Consequently the whole trajectory lies in the set

    A_box := { (q,p) in U : r_- <= |q| <= r_+,  |p| <= (2 mu (E_0 + mu/r_-))^{1/2} },

which is closed and bounded, hence compact, and is contained in `U` because `r_- > 0` (B5). It does
not depend on `t`.

### A.6 Global existence (clause 3)

**Lemma A.7.** `t_+ = +inf` and `t_- = -inf`.

*Proof.* Suppose `t_+ < inf`. The maximality of the solution and the continuation theorem (B3) say
that `(q(t),p(t))` leaves every compact subset of `U` as `t` approaches `t_+`. But by Corollary A.5
and Lemma A.6 the trajectory lies in the compact `A_box subset U` for every `t in (t_-,t_+)`, so it
cannot leave it. Contradiction; hence `t_+ = +inf`. Applying the same argument to the reversed
equation `s = -t` (whose solution is the same curve traversed backward, B3) gives `t_- = -inf`. QED

This proves clause 3 for every initial state with `E_0 < 0` and `L_0 > 0`. Note the argument uses
only that the trajectory is trapped in a compact subset of `U`: boundedness (`r <= r_+`) and
collision-freeness (`r >= r_-`, from `L_0 > 0`).

### A.7 The compact flow image (K-COMPACT)

**Lemma A.8.** Let `K` be compact in `U`, `T_* in (0,inf)`, and `Phi` the flow, defined at all real
times on the orbit of every `z in K` by A.6. Then `K_* = Phi(K x [-T_*,T_*])` is compact and
disjoint from `{q = 0}`.

*Proof.* Each `z in K` has `E(z) < 0` and `L(z) >= l_0 > 0`, so by A.6 the flow is defined at all
real times on the orbit of `z`. The flow map `Phi` is continuous (B2), and `K x [-T_*,T_*]` is compact
(B4), so its image `K_*` is compact (B4). For disjointness, fix `(z,tau)` and write
`r = |q(Phi_tau z)|`. Lemma A.1 gives `L(Phi_tau z) = L(z) >= l_0`, and Corollary A.5 gives
`r >= r_-(z) >= l_0^2/(2 mu^2) =: r_box > 0`. Hence `|q| >= r_box > 0` on all of `K_*`, so
`K_* cap {q = 0} = empty`. The same bounds give the box: `r <= r_+(z) <= -mu/E(z) <= -mu/E_+` and
`|p|^2 = 2 mu (E(z) + mu/r) <= 2 mu (E_+ + mu/r_box)`. QED

## B. The analysis base (not read, stated)

The proof uses five textbook facts. They are the analysis base, not joins made by reading a source
of this tree.

* **B1 (local existence, uniqueness, smooth dependence).** `X` is real-analytic on the open set `U`
  (a rational field with denominator `|q|^3 > 0`), hence locally Lipschitz. The Cauchy-Lipschitz /
  Picard-Lindeloef theorem gives, through each `(q_0,p_0) in U`, a unique maximal `C^1` solution on
  an open interval `(t_-,t_+)`, and a flow map `Phi(t,z)` that is `C^1`, hence continuous, jointly in
  `(t,z)` where defined. The uniqueness half is proved in full in
  [h6-shared-join-7-h-ode-uniqueness](h6-shared-join-7-h-ode-uniqueness.md); the existence, the open
  interval and the smooth dependence are the standard companion statements. B1 is what makes
  `Phi_tau(z)` a single-valued function and `K_*` a well-defined image.
* **B2 (flow continuity).** The flow map of a locally Lipschitz field is continuous in `(t,z)` on
  its domain (a restatement of the smooth dependence in B1; no new content).
* **B3 (continuation / escape).** If the maximal solution `x: (t_-,t_+) -> U` has `t_+ < inf`, then
  for every compact `C subset U` there is `t in (t_-,t_+)` with `x(t) not in C`; equivalently a
  solution that stays in a compact subset of `U` cannot have a finite maximal time. The same holds
  backward, and the time reversal `s = -t` carries solutions of `x' = X(x)` to solutions of
  `d x/d s = -X(x)`, i.e. the same curves traversed backward.
* **B4 (topology of `R^N`).** Closed and bounded subsets of `R^N` are compact (Heine-Borel); the
  continuous image of a compact set is compact; a compact subset of an open set has positive distance
  from its complement; `[a,b] x K` is compact when `K` is.
* **B5 (elementary calculus).** The product and chain rules; `1/|q|` has gradient `-q/|q|^3` on
  `U = {q != 0}`; the fundamental theorem of calculus; the sign rule for a quadratic with positive
  leading coefficient and nonnegative discriminant; and `sqrt D <= mu` when `0 <= D <= mu^2`.

B5 also contains the algebraic rationalisation used in A.4. Nothing in B1-B5 is a claim about the
three-body problem; the whole Kepler content is A.1-A.7.

## C. What is not needed: the ellipse invariant

The consumer proves the collision floor in section 1 through the ellipse eccentricity,
`1 - e^2 = L^2/(mu^2 a)`, and gets `r_0 = a_min c_0/2`. This file gets positivity from the radial
decomposition alone: `r >= L^2/(2 mu^2)`. The two lower bounds are different positive functions of
`(mu, E_+, l_0)`; no equality is claimed and neither is used to prove the other. The join needs only
that the floor is positive and uniform on `K`, which `r_box` supplies. Using the raw angular momentum
rather than the ellipse makes the proof independent of the eccentricity bookkeeping and valid in both
`n = 2` and `n = 3`.

## D. Sharpness: the hypotheses that cannot be dropped

1. **`L > 0` is essential.** At `L = 0` the quadratic of A.3 has `D = mu^2`, `sqrt D = mu`, so
   `r_- = 0` (`the_lower_bound_degenerates_when_l_is_zero`) and A.5 gives no collision floor. The
   radial orbit is a degenerate Kepler ellipse: with `E_0 = -A < 0`, `r_+ = mu/A`, and the radial
   energy `p_r^2/(2 mu) - mu/r = -A` (with `p_r = mu r'`) gives `r'^2 = 2/r - 2 A/mu`. Falling
   from `r_+` (where `r' = 0`), the time to reach `r = 0` is

        t_fall = int_0^{r_+} dr / sqrt(2/r - 2 A/mu),

   whose integrand is asymptotic to `sqrt(r/2)` as `r -> 0`, hence integrable: `t_fall < inf`.
   So the maximal solution ends at finite forward time, the collision `q = 0` is reached, and the
   classical flow is not defined past it. The hypothesis `L > 0` cannot be dropped.
2. **`E < 0` is essential for the bound and the compact image.** If `E_0 >= 0` the quadratic (Q) has
   `A <= 0`, so it is not an upward parabola and supplies no upper root `r_+`; the surface is not
   bounded by `-mu/E_0` and `K_*` need not be relatively compact. The clause "`r <= -mu/E_0 = 2a`"
   is exactly the `E < 0` content. (Continuation in time alone would not need the sign of `E`; it is
   the boundedness and the compactness of `K_*` that the consumer uses, and those do need `E < 0`.)
3. **A uniform `L`-floor and compactness of `K` are essential for K-COMPACT.** Per-state global
   existence (K-GLOB clause 3) needs only `E(z) < 0` and `L(z) > 0` pointwise. The uniform positive
   `r_box` and the uniform energy cap that make `K_*` compact need `l_0 > 0` and the compact box
   `[E_-,E_+]`; dropping either destroys the uniform constants. This is why the consumer states `K`
   compact with `[E_-,E_+]` and `l_0 > 0`.
4. **Finiteness of `T_*` is essential for compactness.** `K_*` is the image of the compact
   `K x [-T_*,T_*]`; for `T_* = inf` the image of `K x R` may fail to be compact even when every
   orbit is bounded (an orbit can wind densely without leaving the annulus). The consumer's
   `T_* = 4 pi/omega_min + 1` is finite, so it is inside the claim.

## E. The consumer's instance

Take the setting of [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md).

1. **The state space.** `n = 2` or `3`; `(q,p)` is a real inner Jacobi relative state; `mu` is the
   fixed inner reduced mass; `H_inner(q,p) = |p|^2/(2 mu) - mu/|q|` and
   `X_{H_inner} = (p/mu, -mu q/|q|^3)`, exactly `H` and `X` of this file (consumer sections 1-2).
   The complex tube `T` of the consumer is a separate holomorphic continuation; this join covers the
   real flow on which the complex construction is rested.
2. **The hypotheses on `K`.** `K` is compact, `H_inner(K) subset [E_-,E_+] subset (-inf,0)` and
   `|q x p| >= l_0 > 0` (Statement; section 1 also derives `e <= e_max < 1`). Thus `E_- <= E_+ < 0`
   and `l_0 > 0`, the hypotheses of K-COMPACT.
3. **The source sentence.** K-GLOB clause 3 gives "the Kepler flow is defined for all real time".
   K-COMPACT gives "`K_* = Phi_{[-T_*,T_*]}(K)` is compact and disjoint from `{q = 0}`", including
   the box bounds. The consumer's `T_* = 4 pi/omega_min + 1` is finite, so it is inside the claim.
4. **The later Lemma 4.1 use.** The consumer writes that each point of `K_*` "is itself a real
   Kepler state lying on an orbit of `K`: its energy stays in `[E_-,E_+]` (the flow conserves
   `H_inner`), its angular momentum stays nonzero and it keeps `q != 0`". Clause 1 of K-GLOB gives
   the conserved energy and nonzero angular momentum, and A.7 gives `|q| >= r_box > 0`. So
   `K_* + B(0,eta) subset D` is justified exactly as the consumer needs, with `D` built from the
   fixed compact `K_*` (section 2's construction, performed on `K_*`).
5. **What is not assumed.** No `p`- or `d`-dependence enters: `mu`, `E_+, l_0`, `r_box` and
   `T_*` are all functions of the inner masses and `K`. The constants stay `p,d`-free, as the
   consumer's Lemma 4.1 requires.

## F. What is proved, and the exact blocker to strict closure

* **Proved, every step shown modulo B1-B5:** K-GLOB (invariants A.1, radial decomposition A.2,
  quadratic A.3, roots A.4 and trap A.5, velocity bound A.6, global existence A.7) and K-COMPACT
  (A.8). No case is dropped: `n = 2` and `n = 3` are both handled, `E_0 < 0` and `L_0 > 0` are the
  only hypotheses, and the continuation is two-sided.
* **No `sorry`:** the companion program has none, and `--sorries` lists none (section G).
* **No join made by reading:** no note, leaf or paper is a premise. B1-B5 are general analysis and
  topology, stated. The uniqueness half of B1 is a proved theorem of this tree
  ([h6-shared-join-7-h-ode-uniqueness](h6-shared-join-7-h-ode-uniqueness.md)), cited, not read.
* **No open reduction:** the proof is not reduced to another open obligation.
* **The exact blocker to `strict_closed`:** B1-B5 are analytic and topological and are not checked by
  chemlean. Chemlean works with exact arithmetic and finite algebraic identities; it has no rule for a
  continuous interval of real times, a derivative, an integral, a limit, a maximal existence interval,
  the continuation theorem, or the compactness of a continuous image. This is the same "bar from an
  unshown analysis base" that [H-CLOSURE](H-CLOSURE.md) applies to the k7 clock family and that the
  consumer records for its own section-10 inputs. No new chemlean rule is *essential* for this task:
  the route chosen is the standard boundedness-plus-continuation proof, and it closes the read join.
  For completeness, a kernel-checked version would require a genuinely new chemlean rule (a
  differential-equation continuation principle with its part in `certificates.py`, its tests and an
  ADR); that would be a separate chemlean pull request and is neither proposed nor needed here. This
  file does not edit chemlean.
* **Status:** `proved`, `strict_closed = false`, residual B1-B5 and the absent independent
  second-agent check in this pass.

## G. The companion program and checks

The companion program
[h6-shared-join-12-h-kepler-global-flow.chem.py](h6-shared-join-12-h-kepler-global-flow.chem.py)
checks only the finite exact scalar algebra of the proof: the radius cap `r <= -mu/E`; the inequality
(Q); the factorisation and Vieta sum/product of the quadratic; the rationalised lower root, its floor
`L^2/(2 mu^2)`, its strict positivity and the upper-root cap `mu/A`; the uniform floor and velocity
cap on `K`; the degenerate `L = 0` root `r_- = 0`; and the eccentric sample. It proves no ODE,
compactness or continuity statement; the hand proof above is the proof. There is no named sorry and
no float run.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-12-h-kepler-global-flow.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-12-h-kepler-global-flow.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-12-h-kepler-global-flow.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-12-h-kepler-global-flow.chem.py

Results:

    chemlean:          ok (12 theorems; resting 10 on assumptions)
    chemlean --sorries: ok (12 theorems; resting 10 on assumptions)   [no sorry listed]
    ruff check:        All checks passed!
    ruff format --check: 1 file already formatted
