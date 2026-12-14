# h6-shared-join-19-h-t-continuity: `t` is smooth along the image orbit

Shared join **H-T-SMOOTH** (an analytic rule, not a chemlean rule). It closes, once, the read
join the consumer states as: *continuity of `t` along the image orbit on the whole safe prefix
(`Phi` a diffeomorphism on its chart, note 185 section 2)*. The statement proved here is the
stronger regularity claim:

> Let `x` be a motion in the exterior-chart setting of note 185 section 2 on a safe prefix `J`.
> Let `z = Phi^-1(x)` be its image orbit in the new coordinates and let
> `t = (I - I_inf)/p^2`. Then `s |-> t(z(s))` is `C^omega` on `J`, hence continuous.

The consumer uses only continuity, through the intermediate value theorem (its Claim T). The
statement is strictly stronger, and it is not weakened: it holds on the whole safe prefix, not on
a sub-band.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is
shown below. There is no `sorry`, no open reduction, and no *new* read join. The one base is
standard analysis (B1 to B3 below): composition of `C^k` maps is `C^k`, and an analytic vector
field has an analytic local flow whose time-one map is a local diffeomorphism. Chemlean cannot
check either statement, exactly as it cannot check the analysis base of the other shared joins.
The only tree statements used are the *setting* of the cluster: the source's uniform chart bounds
(note 185 section 2) and the definition of the object `Phi` (J-xi's J-object). The regularity
formerly read is derived, not assumed.

## The shared statement

**H-T-SMOOTH.** Let `k` be `0`, a positive integer, `infinity`, or `omega`. Let `U` and `V` be
open subsets of `R^N`, let `F : U -> V` be a `C^k` diffeomorphism, let `h : V -> R` be `C^k`,
and let `gamma : J -> U` be `C^k` on an interval `J`. Then `s |-> h(F(gamma(s)))` is `C^k` on
`J`.

*Proof.* `F o gamma` is `C^k` because `F` and `gamma` are. Then `h o (F o gamma)` is `C^k`
because `h` is. For `k = 0` this is the composition of continuous maps; for `k >= 1` it is the
chain rule. This is B1 in section F. `[]`

The instance below is already written in coordinates, so the `R^N` form is enough. A smooth
manifold version is the same statement read in charts; it is not needed.

**What must be shown for the instance.** Three things.

1. The physical orbit `gamma` is `C^omega` on the safe prefix (Lemma O).
2. The change `F = Phi^-1` is a `C^omega` diffeomorphism on the chart, and the whole safe prefix
   lies inside its domain (Lemma D and section C).
3. `t` is `C^omega` on the new chart (Lemma T).

Then H-T-SMOOTH with `gamma` the orbit in the exterior chart, `F` the change, and `h = t` gives
the result.

## Consumers

Only one consumer is listed in the task.

* **[h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md)**. Section 6,
  Claim T, and the bullet "Continuity of `t` along the image orbit on the whole prefix" in its
  "Joins made by reading". Its Claim T takes the minimum of the closed set
  `S = {s in [s_0,s_1] : t(s) <= 2d}` and the maximum of `S' = {s : t(s) >= 5d}`, and uses
  `t(s*) = 2d`, `t(s') = 5d`. That argument is valid when `t` is continuous on `[s_0,s_1]`. The
  instance match is checked in section E.

The same statement is read, in the same form, at four other places. They are not task consumers;
they are additional users of the one theorem, and the statement below covers each. I read the
named section of each.

* [h4-k4-cnew-transfer-two-ends](h4-k4-cnew-transfer-two-ends.md), section 4: "`t` is continuous
  along the image orbit (J-xi)"; the image orbit is `z(t) = Phi^-1(x(t))`.
* [h4-k4-cnew-map-h4-two-ends](h4-k4-cnew-map-h4-two-ends.md), sections 1 and 2: the image orbit
  `z(t) = Phi_phys^-1(x(t))`, an exact orbit of the transformed Hamiltonian.
* [h16-action-coordinate-identity](h16-action-coordinate-identity.md), J5: "the orbit stays in the
  domain of the change, and `t` is continuous along it. Hand."
* [h313-traverse-extraction](h313-traverse-extraction.md), section 5: `t` continuous on
  `[t_1,t_2]`, then the intermediate value lemma.

Each is one instance: `t` composed with the inverse chart map along an exact orbit.

## Sources actually read

* [Note 185](../notes/185-b-shrinking-band.md) sections 1, 2, 3 and 5 to 7. **Read.** Section 2:
  the exterior chart `xi = 1/(p^2 R)`, `N = Y/R`, `zeta = V/p`; the uniform bounds on a safe
  prefix (`r, |s| = O(1)`, `H = sqrt(K)/p + O(1)`, `R >= const p^-2`, `|V| = O(p)`,
  `|b| = O(p^2)`); the sentence "Choose fixed domains covering these bounds with room"; the
  normal form (1) and the size identity (2); "The inverse changes of inner entries are
  `O(p^6 xi^3)`." Section 6 uses the same continuity ("By section 5 and continuity `t` stays above
  `2d` on both sides of the turn").
* [Note 52](../notes/52-b-averaging.md) sections 1 to 3. **Read.** Section 1: the exterior chart,
  its analytic Poisson tensor, `B = eps^2 J`, analytic `U`. Section 2: the averaging maps
  `P_v = exp(X_chi)`, `|v| <= 1`, on nested tubes with a fixed margin, and the pullback estimate
  (1). Section 3: the finite halving, `N = floor(1/(4 mu))`, and the composite pullback
  `P = P_N o ... o P_1`.
* [Note 34](../notes/34-b-no-polynomial-region.md) head. **Read.** A set is safe if its closure is
  compact and contains no collision.
* [h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md) (**J-xi**). **Read in
  full.** Its J-object (the change is the note-52 composition), section 1 (the exterior chart and
  exact Poisson brackets), section 3 (`Phi = Phi_m o ... o Phi_1`, `Phi_j = exp(X_{G_j})`),
  section 8 (the inverse change is the composition of the time-one flows of `-G_m, ..., -G_1` in
  reverse order). Its A-flow is the same standard flow theorem used here; it is not a premise of
  this leaf, it is the analysis base B2.
* [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md). **Read in
  full.**
* [h4-k4-cnew-transfer-two-ends](h4-k4-cnew-transfer-two-ends.md) section 4,
  [h4-k4-cnew-map-h4-two-ends](h4-k4-cnew-map-h4-two-ends.md) sections 1 and 2,
  [h16-action-coordinate-identity](h16-action-coordinate-identity.md) the J-list and J5, and
  [h313-traverse-extraction](h313-traverse-extraction.md) section 5. **Read** for the form of the
  same statement.
* [H-CLOSURE](H-CLOSURE.md) section 1 and the strict closure rule. **Read.**
* The chemlean language spec [language.md](../../../chemlean/docs/specs/language.md) and
  [every-case.md](../../../chemlean/docs/specs/every-case.md). **Read**, to write the program.
* No outside paper. No float run.

## Joins made by reading

The proof uses exactly two statements of its sources, and no other tree statement.

* **The chart bounds on a safe prefix.** Note 185 section 2, read: the uniform bounds above hold
  on every safe prefix, and the fixed chart domains cover them with room. This is the *setting* in
  which the consumer states the claim; its section 6 already cites it. It is a hypothesis of the
  instance, not a new join.
* **The construction of `Phi`.** J-xi's J-object, read: `Phi` is the note-52 finite composition of
  averaging maps. This is the *definition* of the object, not a claim about its regularity. The
  regularity is proved in section A.

No other leaf or note is a premise. The regularity statements that were read in the consumer are
derived below from B1 to B3, which are standard analysis stated in section F, not read from any
source of this tree.

## A. `Phi` is a `C^omega` diffeomorphism on its chart (Lemma D)

Fix the masses and `p in (0,p_0]`. Work in the exterior chart of note 185 section 2, which is the
chart of note 52 section 1. Its coordinates are the inner triple `(I, lambda, b)` of the inner
pair and the outer triple `(xi, N, zeta)`, with `xi = 1/(p^2 R)`, `N = Y/R`, `zeta = V/p`.

**Lemma D.** Write `B_p` for the chart image of the region defined by the bounds of note 185
section 2. There is an open tube `U_p` containing `B_p` with room, such that the normal-form
change `Phi = Phi_m o ... o Phi_1` is a `C^omega` diffeomorphism from `U_p` onto an open set
`V_p = Phi(U_p)`, that image `V_p` also contains `B_p` with room, and `Phi^-1 : V_p -> U_p` is
`C^omega`. Here the exterior chart and the new chart are two copies of the same coordinate space;
`Phi` is a near-identity map of it, so `U_p` and `V_p` are two tubes around one bounded set.

*Proof.*

**(a) The chart is a `C^omega` diffeomorphism.** The inner Kepler action-angle coordinates are
real analytic where the inner pair has negative energy, nonzero angular momentum, and no
collision. On the safe prefix `r, |s| = O(1)` and `|b| = O(p^2)`, so the inner pair is a fixed
near-circular, nonradial Kepler pair: these coordinates exist and are analytic, with analytic
inverse ([note 183](../notes/183-b-polar-torque.md) section 1, as used by note 185 section 2). The
outer formulas
`xi = 1/(p^2 R)`, `N = Y/R`, `zeta = V/p` are analytic for `R > 0`, and their inverse
`R = 1/(p^2 xi)`, `Y = N/(p^2 xi)`, `V = p zeta` is analytic for `xi > 0`; `N` lies in a finite
chart atlas of the unit sphere with fixed margins (note 52 section 1, J-xi section 1). The inner
and outer factors are independent canonical factors, so the chart map is a product of analytic
diffeomorphisms. Call it `Theta`, with analytic inverse.

**(b) Each averaging step is a `C^omega` diffeomorphism.** By definition (J-xi's J-object; note 52
sections 2 and 3),
`Phi = Phi_m o ... o Phi_1` with `Phi_j = exp(X_{G_j})`, and `G_j = xi^3 g_j` is a holomorphic,
hence real-analytic, function on a fixed tube `T_j` around the real chart set (J-xi section 3).
The Poisson tensor is analytic (note 52 section 1), so `X_{G_j}` is an analytic vector field.
The construction is holomorphic on a complex tube; restricting to its real slice gives a
real-analytic vector field, to which B2 applies.

By B2 the local flow `Theta_j(v, z) = exp(v X_{G_j})(z)` is analytic in `(v,z)`. Note 52 section 2
provides the fixed margin `delta_0` and `|v| <= 1` on a tube `T'_j`, so `Phi_j = Theta_j(1, .)` is
defined on `T'_j`, maps it into the next tube, and its inverse is `Theta_j(-1, .)`, defined on the
image. Hence `Phi_j` is a `C^omega` diffeomorphism of `T'_j` onto its image. The tubes are nested
so that the image of one step lies in the domain of the next (note 52 section 3).

**(c) The finite composite.** The step count `m = m(p)` is finite for the fixed `p`: note 52
section 3 gives `N = floor(1/(4 mu(p)))`, and note 185 section 2 fixes "a predetermined number of
steps from uniform majorants for each `p`" (J-xi section 5 re-derives the same finite sum). A
finite composition of `C^omega` diffeomorphisms onto images is a `C^omega` diffeomorphism onto its
image, with inverse the reverse composition of the inverses. So `Phi` is a `C^omega`
diffeomorphism from its initial tube onto its image, and `Phi^-1` is `C^omega` (J-xi section 8
gives the explicit reverse composition of the flows of `-G_j`). Choose the initial tube `U_p` so
that it and its image `V_p = Phi(U_p)` both contain `B_p` with room. This is possible because the
displacement of `Phi` is `O(p^6 xi^3)` while the tube margins are fixed and `B_p` is bounded; then
`U_p` is open and nonempty and `Phi^-1 : V_p -> U_p` is a `C^omega` diffeomorphism. `[]`

**The phrase "on `R >= const p^-2`".** This is exactly the outer part of `B_p` and `U_p`:
`R >= c p^-2` gives `xi = 1/(p^2 R) <= 1/c`, and on a safe prefix `R` is also bounded above (the
prefix is relatively compact), so `xi` stays in a compact subinterval of `(0, infinity)` and the
chart with its inverse is defined. No endpoint `xi = 0` is reached on the prefix.

## B. `t` is `C^omega` on the new chart (Lemma T)

**Lemma T.** On `U_p`, `t = (I - I_inf)/p^2` is `C^omega`.

*Proof.* In the new coordinates `I` is the inner Kepler action, one of the coordinate functions of
the chart, hence `C^omega` on the chart. The number `p` is a fixed positive constant (`p = rho
sqrt(K)/|L|`, with `L` conserved; note 185 section 1). Along a fixed orbit the total energy `E` is
constant, so `I_inf = (-2E)^(-1/2)` is a constant; then `t` is an affine function of the coordinate
`I`, with slope `1/p^2`, and is `C^omega`. Without freezing the orbit, `I_inf(E)` is `C^omega` for
`E < 0` (the branch of the theorem has `E + 1/2 = O(p^2)`), so the same conclusion holds. `[]`

The program checks the finite shadow: the difference quotient of `t` in `I` is exactly `1/p^2`,
`t` is affine in `I`, and `1/p^2 != 0` for `p > 0`
(`t_is_affine_in_the_inner_action`, `a_positive_square_has_a_nonzero_reciprocal`). It also checks
`d I_inf/dE = I_inf^3` under `2 E I_inf^2 = -1`
(`the_centering_energy_is_smooth_in_the_energy`). No derivative or limit is checked; those are the
hand step above.

## C. The physical orbit is `C^omega` and lies in the chart (Lemma O)

**Lemma O.** Let `J` be a safe prefix of a physical motion. Then the motion is `C^omega` on `J`,
and its exterior-chart image lies in `B_p`, hence in the open tube `U_p` of Lemma D.

*Proof.* The three-body Hamiltonian is
`H = sum_i |v_i|^2/(2 m_i) - sum_{i<j} G m_i m_j/|q_i - q_j|`, a real-analytic function on the
open collision-free phase space (an open subset of `R^12`, or `R^8` in the planar case). By B3 its
solutions are `C^omega` in time where they exist. A safe prefix has closure compact and
collision-free (note 34), so it stays a positive distance from the collision set and lies in the
analytic domain. Hence the motion is `C^omega` on `J` (take the closure of the time interval; the
motion extends a little beyond each endpoint inside the analytic domain). The uniform bounds of
note 185 section 2 hold on the prefix, and the fixed domains "cover these bounds with room", so
the exterior-chart image lies in `B_p`. `[]`

The near-identity part is also harmless. `Phi` and `Phi^-1` displace the chart coordinates by
`O(p^6 xi^3)` on the inner entries and `O(p^7 xi^4)` on `N, zeta`, `O(p^7 xi^5)` on `xi` (J-xi
sections 4 and 8). These displacements tend to zero as `p -> 0`, so they are smaller than the
fixed room of `U_p`; the image orbit also lies in `U_p`. The constants are free of the band width,
so the placement does not depend on `d`.

## D. The conclusion

Let `x : J -> P` be the physical motion, `Theta` the exterior chart of section A, and
`gamma = Theta o x`. By Lemma O, `gamma` is `C^omega` and takes values in `B_p`, hence in
`U_p cap V_p`. The image orbit is `z = Phi^-1 o gamma`, the composition of the `C^omega`
diffeomorphism `Phi^-1 : V_p -> U_p` with `gamma` (J-xi section 8; note 185 section 2). By
H-T-SMOOTH with `F = Phi^-1` and `h = t`, the function `s |-> t(z(s))` is `C^omega` on `J`. In
particular it is continuous. `[]`

Both orientations of the change give the same conclusion: `Phi` and `Phi^-1` are both `C^omega`
diffeomorphisms, so whichever one the note calls the image orbit, the composite is `C^omega`.

## E. The consumer's instance, checked

Take the consumer's setting of
[h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md).

1. **The orbit and the prefix.** `x(s)` is the physical motion; `J = [s_0,s_1]` is the safe
   prefix on which the two-end tests are read. It is safe in the sense of note 34. Lemma O gives
   `C^omega`.
2. **The image orbit.** The consumer's `z(s) = Phi^-1(x(s))`, with `Phi` the normal-form change of
   note 185 section 2. Lemma D gives the `C^omega` diffeomorphism, and section C gives the domain
   placement on the whole prefix.
3. **`t`.** The consumer's `t = (I - I_inf)/p^2`, with `I` the inner action in the new
   coordinates, is `C^omega` by Lemma T.
4. **Conclusion.** `t(z(.))` is `C^omega`, hence continuous, on `[s_0,s_1]`. Claim T's minimum and
   maximum of the closed sets `S` and `S'` exist, and the endpoint values `t(s*) = 2d`,
   `t(s') = 5d` follow from continuity. This is exactly the input the consumer reads in its
   section 6 and lists in its "Joins made by reading".

The other four readers in section "Consumers" are the same instance: an exact orbit `x`, the
inverse chart map `Phi^-1`, and `t` as the affine function of the inner action. The `[d,6d]` band
condition in [h16-action-coordinate-identity](h16-action-coordinate-identity.md) J5 only selects a
subinterval of the safe prefix; it is not needed for the regularity.

## F. The analysis base (not read, stated)

The proof uses exactly three textbook facts. They are stated, not read from a source of this tree.

* **B1 (composition).** If `F` is `C^k` and `gamma` is `C^k`, then `F o gamma` is `C^k`; if `h` is
  `C^k`, then `h o (F o gamma)` is `C^k`. For `k = 0` this is continuity of a composition; for
  `k >= 1` it is the chain rule. This is the standard multivariable calculus of `C^k` maps.
* **B2 (analytic flow).** Let `X` be an analytic vector field on an open subset of `R^N`. The
  local flow `(v,z) |-> Theta(v,z)` is analytic in `(v,z)` near each `(0,z_0)`. On a tube with a
  fixed margin and `|v| <= 1` it is defined and stays in a slightly larger tube. The time-one map
  is an analytic diffeomorphism onto its image, with inverse the time `-1` map, by the group
  property. This is Picard-Lindelöf plus analytic dependence on the initial condition.
* **B3 (analytic solutions).** An analytic vector field has analytic local solutions. In
  particular the three-body vector field, analytic off collision, has `C^omega` solutions.

B2 is the same standard flow theorem that J-xi records as A-flow; it is an analysis fact, not a
claim of any leaf. No Cauchy estimate is used here.

## G. What is proved, and the exact blocker to strict closure

* **Proved, every step shown modulo B1 to B3:** H-T-SMOOTH, and its instance: `t` is `C^omega`,
  hence continuous, along the image orbit on the whole safe prefix.
* **No `sorry`:** the program has no `sorry`; `--sorries` lists nothing.
* **No new read join:** the only tree statements used are the source's setting (note 185 section 2
  bounds, the consumer's own hypothesis) and the definition of `Phi` (J-xi's J-object). No leaf
  or note is a premise for the regularity being proved.
* **No open reduction:** the proof is not reduced to another open obligation.
* **The exact blocker to strict closure:** B1 to B3 are analytic facts. Chemlean's rules (exact
  arithmetic, `given`/`show`, the estimate rules) cannot state "composition of `C^k` maps is
  `C^k`" or "an analytic vector field has an analytic flow". This is the same analysis-base bar
  that [H-CLOSURE](H-CLOSURE.md) applies to the k7 clock family and that the companion shared
  joins 5, 6 and 7 record for their own base. No chemlean rule is proposed: a rule for analytic
  functions or flows would belong in chemlean, with its part in `certificates.py`, its tests and
  an ADR, and is a separate change outside this leaf.

The residual is not a mathematical gap in the statement. It is the tree's rule that an unshown
analysis base bars strict closure.

## H. Checks

The companion program
[h6-shared-join-19-h-t-continuity.chem.py](h6-shared-join-19-h-t-continuity.chem.py) checks only
finite exact algebra: the exterior radial derivative and injectivity, the affine `t`, `1/p^2 != 0`
for `p > 0`, the implicit derivative of `I_inf`, the near-identity expansion, the chain-rule
shadow, and the determinant and scaling shadows of the composite. It proves no continuity or flow
statement; those are the hand proof above. No float is used.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-19-h-t-continuity.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-19-h-t-continuity.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-19-h-t-continuity.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-19-h-t-continuity.chem.py

Results (this pass):

    h6-shared-join-19-h-t-continuity.chem.py: ok (9 theorems; resting 6 on assumptions)
    h6-shared-join-19-h-t-continuity.chem.py: ok (9 theorems; resting 6 on assumptions)   [--sorries]
    All checks passed!                       [ruff check]
    1 file already formatted                 [ruff format --check]

`--sorries` lists no `sorry`. The six theorems "resting on assumptions" are the ones with `given`
hypotheses; those are the hypotheses of the algebraic shadows, not unproven steps. `--sorries` on
`general_theorem.chem.py` was not run: this leaf edits no file that program imports.
