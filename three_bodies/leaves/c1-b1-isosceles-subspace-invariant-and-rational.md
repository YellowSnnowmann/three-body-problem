# c1-b1-isosceles-subspace-invariant-and-rational

Serves core c1-drift, strategy B (exact invariant objects in a 2-degree-of-freedom subproblem).
Status: **proved-conditional, with two corrections to the statement.** Every step is shown by
hand below. The program checks the arithmetic at exact points. It does not prove the identities
for all data, and ODE uniqueness is used as a textbook theorem. This is a partial class of
rational starts (measure zero). It is not a proof of D.

## Sources and joins by reading

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `leaves/README.md`, `leaves/ROUND2.md` (headers, c1 ranking) | read |
| Hu, Liu, Ou, Salomao, Yu, JEMS 2023 (doi 10.4171/jems/1678), form (1.1) | The abstract was read. The search tool also returned long extracts of the body (sections 1 to 3, Moeckel's Prop 3.1, Theorems 2.3 to 2.11). I did **not** open the paper itself. The derivation below was done first, from Newton's law, without the extract. I compared after: the third body at height `-2 alpha z`, `alpha = m/m3`, and the factor `(1+2 alpha)` agree. Their scaling of lengths (by the square root of `2m`) is not the one used here. Their Prop 3.1 (Hill region empty, point, sphere-like, unbounded) is **quoted only**. Nothing rests on it. |
| Corbera and Llibre, SIAM J. Math. Anal. 35 (2004) | abstract and search extract only, **quoted only**. Not used. |
| `r2-g4-ledger-K1-per-trip-margin-loss-true-flow.chem.py` (the reflection check) | read. Its md section 5 was **not** read in full. |
| Repo definition of "launch" and "far body" (notes 89, 107) | **not re-read**. Section 7 gives an exact inequality instead. |
| Picard-Lindelof uniqueness and continuation | textbook, used without proof |

Joins that no program checks:

1. Uniqueness of solutions of the three-body ODE off collisions, and continuation of a solution
   that stays in a compact set of the collision-free domain (sections 2 and 6).
2. The derivation of the reduced equations (sections 3 and 4) is a hand computation. The
   program checks the final formulas at exact points where every distance is rational.
3. The Hill-barrier algebra (section 6) is checked on one exact instance only.
4. The reading of "launch pair" (section 7).

Program: `c1-b1-isosceles-subspace-invariant-and-rational.chem.py`. `uv run chemlean` reports
17 theorems, 3 resting on `sorry`. They are listed in section 9.

## 1. The statement, and what is wrong with it

As given: for rational `m1 = m2 = m` and `m3`, centre of mass at 0, axis `L` the z-axis,
`R = R_pi` the rotation by pi about `L`: take `x2 = R x1`, `v2 = R v1`, `x3, v3` on `L`, all
rational. Then (a) the subspace is invariant, (b) the motion is the 2-degree-of-freedom
Hamiltonian (1.1) after an explicit rational change of scale, (c) `alpha`, `varpi` are exact
functions of the data and `varpi^2` is rational, (d) the three gaps are exact in `(r, z)`, and
(e) at every launch the pair is `{1,2}`.

Two parts are wrong or loose as written, and one needs a reading.

* **Correction 1: the change of scale is not rational in `z`.** The vertical kinetic term has
  mass `kappa = 1 + 2 alpha`. To bring it to the form of (1.1) one sets `q = sqrt(kappa) z`.
  That is irrational unless `kappa` is a rational square. The corrected statement: the flow is
  the Hamiltonian (1.1) in the coordinate `q`, and **in the original `z` it is the rational
  Hamiltonian with a vertical mass `kappa`** (section 4). The time scale `c^2 = G m / 4` is rational;
  `c` itself need not be. Rescaling time by `c` does not change orbits, only time stamps.
* **Correction 2: only part of the data is rational in the reduced variables.**
  `varpi^2` and `alpha` are rational. `r = sqrt(x^2 + y^2)` is **not** rational in general, and the
  energy `h` contains `1/r` and `1/s`, so it lies in a quadratic or biquadratic extension. What is
  rational is the phase point in the canonical coordinates `u = r^2`, `pi = p_r / (2r)`, `z`, `p_z`
  (section 4). Gap **squares** are rational. A start with rational `r` and `s` (Pythagorean data)
  makes `h` rational too.
* **Reading of "centre of mass at 0".** I take the centre at rest at the origin: position
  `m x1 + m x2 + m3 x3 = 0` and total momentum 0. Then `x3 = (0,0,w)` with `w = -2 alpha z`,
  `alpha = m/m3`, and `v3 = (0,0,-2 alpha vz)`. These are rational and forced, not free data.
  The free rational data are `(x, y, z, vx, vy, vz)` of body 1.
* **Reading of "pair is {1,2}"** (section 7): a *unique* nearest pair is always `{1,2}`. It is
  not true that `{1,2}` is the closest pair at every time; at `3 r^2 > kappa^2 z^2` the gap
  `d12` is larger than `d13 = d23`.

## 2. Invariance (part a)

Let `a(x)` be the Newton acceleration triple, `a_i(x) = G sum_{j != i} m_j (x_j - x_i)/|x_j - x_i|^3`.
Define the linear map `Sigma(x1, x2, x3) = (R x2, R x1, R x3)`. `R` is an orthogonal
involution that fixes `L` pointwise and `R = -1` on the horizontal plane.

**Claim 2.1.** If `m1 = m2`, then `a(Sigma x) = Sigma a(x)` on every collision-free `x`.

Proof. `a_1(Sigma x) = G m2 (R x1 - R x2)/|R x1 - R x2|^3 + G m3 (R x3 - R x2)/|R x3 - R x2|^3`.
`R` is linear and an isometry, so this is `R [G m2 (x1 - x2)/|x1-x2|^3 + G m3 (x3 - x2)/|x3-x2|^3]`.
With `m2 = m1` the bracket is `a_2(x)`. So `a_1(Sigma x) = R a_2(x)`, the first slot of `Sigma a(x)`.
The second slot is the same with 1 and 2 swapped (uses `m1 = m2` again). The third:
`a_3(Sigma x) = G m1 (R x2 - R x3)/.. + G m2 (R x1 - R x3)/.. = R a_3(x)`, since the sum
over the two bodies is symmetric. QED.

**Claim 2.2 (invariance).** Let `x(t)` be the maximal solution with data `x(0)`, `v(0)` fixed by
`Sigma` (that is `x2 = R x1`, `x3 = R x3`, same for velocities). Then `x(t)` is fixed by `Sigma`
for all `t` in its interval of existence.

Proof. `y(t) = Sigma x(t)` satisfies `y'' = Sigma x'' = Sigma a(x) = a(Sigma x) = a(y)` by 2.1, with
`y(0) = x(0)` and `y'(0) = x'(0)`. The field `a` is real-analytic off collisions, so the solution is
unique (Picard-Lindelof). `Sigma` is an isometry of the collision set to itself, so `y` has the same
interval of existence. Hence `y = x`. `x3 = R x3` means `x3 in L`, since `R` fixes exactly `L`. QED.

Checked in the program (exact, at points with rational distances): `a2 = R a1`, `a3` vertical, and the
centre of mass does not accelerate (`the_force_commutes_with_the_symmetry_sigma`); the identity
`a(Sigma x) = Sigma a(x)` at a point that is not symmetric
(`..._at_a_generic_nonsymmetric_point`); and that it **fails** for `m1 != m2`
(`unequal_pair_masses_break_the_symmetry`). So the hypothesis `m1 = m2` is needed.

**Corollary 2.3.** Zero total momentum is conserved, so with the data of section 1 the centre of mass
stays at 0 and `x3(t) = (0, 0, -2 alpha z(t))` for all `t`. Proof: `sum m_i x_i` has zero second
derivative; its value and derivative at 0 are zero. Then `x3 = (0,0,w)` and the third coordinate gives `w`.

The solution may end only in a collision: `d12 = 0`, or `d13 = 0 = d23`. Each needs `r = 0`
(section 3). For `ell = x vy - y vx != 0` it never ends (section 6). For `ell = 0` it can.

## 3. The reduced motion in physical units (part b, rational form)

Write body 1 as `(rho cos th, rho sin th, z)` with `rho = r`, body 2 as `(-rho cos th, -rho sin th, z)`,
body 3 as `(0, 0, w)`, `w = -2 alpha z`. Put `kappa = 1 + 2 alpha = 1 + 2m/m3`, so `w - z = -kappa z` and

* `d12 = 2 rho`,
* `d13 = d23 = s := sqrt(rho^2 + kappa^2 z^2)`.

**Equations.** Newton on body 1: the pull of body 2 is `G m (x2 - x1)/(2 rho)^3` with `x2 - x1 = -2 rho e_rho`, so
`-G m/(4 rho^2) e_rho`. The pull of body 3 is `G m3 (x3 - x1)/s^3 = G m3 (-rho e_rho - kappa z e_z)/s^3`.
In cylindrical components the acceleration of body 1 is
`(rho'' - rho th'^2) e_rho + (2 rho' th' + rho th'') e_th + z'' e_z`. Hence:

* tangential: `2 rho' th' + rho th'' = 0`, so `ell := rho^2 th' = x vy - y vx` is constant (rational);
* radial: `rho'' = ell^2/rho^3 - G m/(4 rho^2) - G m3 rho/s^3`;
* vertical: `z'' = -G m3 kappa z/s^3`.

Body 3: `w'' = -2 alpha z'' = 2 G m kappa z / s^3`, and Newton on body 3 gives
`G m [(x1 - x3) + (x2 - x3)]_z / s^3 = 2 G m kappa z/s^3`. The two agree, and body 2 is the image of body 1.
Conversely any solution `(rho, z)` of the two equations with `rho > 0`, `rho^2 th' = ell`, lifts to a
solution of the full problem, which by uniqueness is the one of section 2.

This is the **rational form**: the coefficients `G m`, `G m3`, `kappa`, `ell^2` are rational and no scale
is applied. The program checks the three formulas against the true accelerations at exact points, for
three values of `ell` (`the_reduced_equations_match_the_true_accelerations`).

## 4. The Hamiltonian, and the dictionary to form (1.1) (parts b and c)

The kinetic energy is `T = m(rho'^2 + rho^2 th'^2) + m kappa z'^2`. Check of the vertical part: bodies 1 and 2 give
`m z'^2`, body 3 gives `(m3/2)(2 alpha z')^2 = 2 m alpha z'^2` (as `m3 alpha = m`), and `m + 2 m alpha = m kappa`. The
potential is `U = -G [ m^2/(2 rho) + 2 m m3/s ]`. Divide by `2m`:

```text
K = p_rho^2/2 + p_z^2/(2 kappa) + ell^2/(2 rho^2) - (G m/4) [ 1/rho + 4 alpha^-1 / s ],
p_rho = rho',  p_z = kappa z',  s = sqrt(rho^2 + kappa^2 z^2),  K = E/(2m).
```

`K` is the energy per `2m` of the 2-degree-of-freedom system `(rho, p_rho, z, p_z)`; `ell` is a parameter.
(I used `m3/m = alpha^-1`: `2 G m m3/s / (2m) = G m alpha^-1 / s = (G m/4)(4 alpha^-1/s)`.)

**Scaling.** Put `c^2 = G m / 4`, `tau = c t`, `p~ = p / c`, `H~ = K / c^2`. Hamilton's equations for
`H~` in time `tau` are those for `K` in time `t` (check: `d rho/d tau = p/c = dH~/dp~`;
`d p~/d tau = p'/c^2 = -dH~/d rho`). Then

```text
H~ = (p~_r^2)/2 + (p~_z^2)/(2 kappa) + varpi^2/(2 r^2) - 1/r - 4 alpha^-1 (r^2 + kappa^2 z^2)^(-1/2)

alpha   = m / m3
kappa   = 1 + 2 alpha
varpi^2 = ell^2 / c^2 = 4 (x vy - y vx)^2 / (G m)          rational
h       = E / (2 m c^2) = 2 E / (G m^2)                    in general irrational
r       = rho                                              not rescaled
```

**Form (1.1).** Set `q = sqrt(kappa) z`, `p_q = p~_z / sqrt(kappa)`. This is canonical
(`dp_q ^ dq = dp~_z ^ dz`), the vertical kinetic term becomes `p_q^2/2`, and
`kappa^2 z^2 = kappa q^2 = (1 + 2 alpha) q^2`. So `H~` is exactly (1.1) in `(r, p_r, q, p_q)`. This is
Correction 1: `q` is irrational when `kappa` is not a rational square. Choosing `m3 = 2m/(n^2 - 1)`
for rational `n > 1` gives `kappa = n^2` and a rational `q = n z`.

**Rational phase point (Correction 2).** `u = r^2` and `pi = p_r/(2 r)` are canonical
(`d pi ^ du = d p_r ^ d r`). For the data, `u = x^2 + y^2` and `pi = (x vx + y vy)/(2u)` are rational
(`p_r = (x vx + y vy)/r`). So the start is a rational point `(u, pi, z, p_z)`, with `p_z = kappa vz`.
The program checks this on an example with `x = y = 1`, where `r` is not rational, and checks that `E` is not rational there.

**Scale invariance (so only two numbers matter).** Put `r = L r'`, `z = L z'`, `p = L^(-1/2) p'`, `varpi = L^(1/2) varpi'`
for a constant `L > 0`. Every term of `H~` then scales as `L^-1` (`p^2`, `varpi^2/r^2`, `1/r`, `1/s` each do), so
`H~ = L^-1 H~'` with the same form, and orbits correspond with time `t = L^(3/2) t'`. Thus `h' = L h`, and the
dynamics depends on `alpha` and on the product `2 varpi^2 |h| = 16 ell^2 |E| / (G^2 m^3)` only. I derived this
here; the HLOSY extract says the same, and nothing rests on it.

## 5. The three gaps (part d)

```text
d12 = 2 r
d13 = d23 = sqrt(r^2 + kappa^2 z^2) = sqrt(r^2 + (1 + 2 alpha) q^2) = s
```

`d13 = d23` holds at all times (section 2). Squares: `d12^2 = 4u`, `d13^2 = u + kappa^2 z^2`, both rational for
rational data. The program checks all three at exact points, including `d13 = d23`.

## 6. The barrier: gap floors and a diameter bound from `E` and `ell` (supplies the J-margin side)

This is exact, uses no drift argument, and holds for all time. Let `ell != 0`, so `varpi != 0`.
Write `A = 1 + 4/alpha = 1 + 4 m3/m` and `V(r, z)` for the potential of `H~`.

**Proposition 6.1 (floor).** Along a solution with `H~ = h`, for all `t`,
`r(t) >= r_-(h) := varpi^2 / (A + sqrt(A^2 + 2 h varpi^2))`, and `r_- >= varpi^2 / (2A)` **only when `h <= 0`** (for `h > 0` the root is smaller than `varpi^2/(2A)`).
Hence `d12 >= 2 r_-` and `d13 = d23 >= r_-`. In physical units
`varpi^2 / (2A) = 2 ell^2 / (G (m + 4 m3))`.

Proof. `s >= r` gives `V >= f(r) := varpi^2/(2 r^2) - A/r`. Kinetic energy is `>= 0`, so `f(r) <= V <= h`.
`f(r) <= h` is `varpi^2/2 <= A r + h r^2` for `r > 0`. For `h <= 0` the quadratic `h r^2 + A r - varpi^2/2`
is `>= 0` exactly between its roots, and the smaller root is `varpi^2/(A + sqrt(A^2 + 2 h varpi^2))`
(rationalise `(A - sqrt)/(2|h|)`). When `h <= 0` the root is at least `varpi^2/(2A)` because
`sqrt(A^2 + 2 h varpi^2) <= A`. For `h > 0` the inequality gives `r >= ` the positive root, which is the same formula. QED.

The nonempty condition is `h >= -A^2/(2 varpi^2)` (the minimum of `f`, at `r = varpi^2/A`):
this is the statement `2 varpi^2 |h| <= A^2`. The program checks the algebra on `A = 5`, `varpi^2 = 2`,
`h = -6`: roots `1/2` and `1/3`, formula gives `1/3`, floor `1/5`.

**Proposition 6.2 (global existence).** For `ell != 0` the maximal solution is defined for all `t in R`,
and no collision occurs.

Proof. `V >= f >= -A^2/(2 varpi^2)`, so `p_r^2 + p_z^2/kappa <= 2 (h + A^2/(2 varpi^2))`: momenta are bounded.
Then `r` and `z` grow at most linearly, so on a finite time interval the solution stays in a compact set
of `{r >= r_-, z bounded}`, inside the collision-free domain by 6.1. A solution that stays in a compact set
of the domain on a bounded interval can be continued (Picard-Lindelof continuation). `th' = ell/r^2 <= ell/r_-^2`, so `th`
is finite too. QED. Collisions need `r = 0`, which 6.1 excludes. (`ell = 0` is different: `r` can reach 0.)

**Proposition 6.3 (diameter bound, sufficient).** If `h < -1/(2 varpi^2)`, then for all `t`,
`s(t) <= 4 / (alpha delta)` with `delta = |h| - 1/(2 varpi^2) > 0`. So all three gaps are
bounded above: `d12 = 2r <= 2s` and `d13 = d23 = s`. In physical units `delta = 2|E|/(G m^2) - G m/(8 ell^2)`, and the condition is
`16 ell^2 |E| > G^2 m^3`.

Proof. `V(r, z) = V0(r) - 4/(alpha s)` with `V0(r) = varpi^2/(2r^2) - 1/r >= -1/(2 varpi^2)` (minimum at `r = varpi^2`). From
`V <= h` we get `-1/(2 varpi^2) - 4/(alpha s) <= h`, i.e. `4/(alpha s) >= delta`. QED.

Note the sign: 6.3 is for `h < 0`. For `h >= 0` it gives nothing (the bound `delta` is negative). For `h < 0` with `2 varpi^2 |h| <= 1` the Hill region reaches `|z| = infinity` (the limit `V0` has minimum `-1/(2 varpi^2) <= h`). That the orbit
**does** leave then is **not** shown here.

What 6.1 to 6.3 give for strategy B: floors for all gaps and (for `h < 0` with `2 varpi^2 |h| > 1`) a diameter bound,
from `E` and `ell` alone, for all time, **for every start in this class** with `ell != 0`. The
"u-margin" (inner energy minus total energy at a turn) is a different object. Nothing here bounds it
from below uniformly in the trip index. That needs the invariant circle of the strategy, or K3 of round 2
(a margin from a diameter bound), which is a separate leaf and was not re-checked here.

## 7. At every launch the pair is {1,2} (part e)

The gaps are `(d12, s, s)`. Two gaps are always equal.

* If a closest pair is unique, it is `{1,2}`: the pairs `{1,3}` and `{2,3}` have the same gap, so neither
  of them can be the strict minimum.
* A far body that leaves a close pair: body 1 far needs `d12` and `d13` both large and `d23` small; but `d13 = d23`.
  Body 2 far likewise. So only body 3 can be the far body, and the near pair is `{1,2}`.
* Exact criterion: `d12 < s` iff `4 r^2 < r^2 + kappa^2 z^2` iff `3 r^2 < kappa^2 z^2`. Equivalently
  `3 u < kappa^2 z^2`, a rational inequality on the rational phase point. The program checks it at two points.
  When `3 u > kappa^2 z^2`, the gaps `{1,3}` and `{2,3}` tie for the minimum and no launch of the kind in `LEAF_B.md` has that pair.

I did not re-read the repo's definition of launch (notes 89 and 107). The statement above is about gaps only.
Any definition that needs an isolated pair, or one body far from the other two, reduces to `3 u < kappa^2 z^2` plus
its own size conditions. That reading is a join.

## 8. What the class is, and is not

* **Measure zero.** It is the fixed set of `Sigma` in phase space. The full problem has 6 degrees of freedom after
  removing the centre of mass; this class has 3 (`rho, th, z`), and 2 after removing the angle. It contains no open set of starts.
* **2D section.** The reduced flow is 2 degrees of freedom on a 3-dimensional level set of `H~`, with `ell` fixed. A section
  such as `{z = 0, p_z > 0}` is 2-dimensional, with `p_z` solved from `h`, `r`, `p_r`. That a return map is defined on the
  start, or an open set, is **not shown**. HLOSY report global sections for a sphere-like range of parameters
  (`1 < 2 varpi^2 |h| < A^2`, in their normalisation, quoted only). I do not use them.
* **The pair's plane is horizontal and body 3 is on its axis.** The relative position `2 (x, y, 0)` and relative velocity
  `2 (vx, vy, 0)` are horizontal, and body 3 is on the vertical axis through the pair's centre. This is the **polar** configuration of
  subtree H (notes 183, 184), not a generic one. Where the two meet is not examined here. Subtree H is handled elsewhere.
* **Reflection `z -> -z`.** Not part of this lemma. It gives a second symmetry class (the K1 reflection is of the same kind) and the
  Euler homographic motion at `z = 0`; not used.

## 9. What is shown, and what is not

Shown by hand, and checked at exact points by the program:

1. Claim 2.1 (equivariance, needs `m1 = m2`), Claim 2.2 (invariance), Corollary 2.3 (`x3` on the axis, `w = -2 alpha z`).
2. The reduced equations (section 3), the Hamiltonian and the dictionary (section 4), with the two corrections.
3. The three gaps (section 5) and the unique-nearest-pair statement (section 7).
4. The barrier (6.1), global existence (6.2), the diameter bound (6.3) by hand.

Named sorries in the program (`--sorries`):

* `picard_lindelof_uniqueness_for_the_three_body_ode`: textbook, used by hand in sections 2 and 6.
* `the_lift_of_a_reduced_solution_is_a_three_body_solution_for_all_time`: the continuation argument of 6.2.
* `the_machine_checks_instances_not_the_identities`: the program tests the formulas at exact points. The all-data identities are the hand proofs of
  sections 2 to 4.

Not shown: that a return map on a section exists, that an invariant circle encloses a given start (the KAM step), that the
`u`-margin is uniform in the trip index, that orbits with `2 varpi^2 |h| <= 1` do escape, and anything for starts outside the class.

## 10. The statement, corrected

For rational `m1 = m2 = m`, `m3`, `G`, and rational `(x, y, z, vx, vy, vz)` for body 1 with `x^2 + y^2 > 0`:
body 2 is `(-x, -y, z)` with velocity `(-vx, -vy, vz)`, body 3 is `(0, 0, -2 (m/m3) z)` with velocity `(0, 0, -2 (m/m3) vz)`.
All are rational. The centre of mass is at rest at 0. The motion stays in this class as long as it exists, and for
`ell = x vy - y vx != 0` for all time without collision. The reduced motion is the 2-degree-of-freedom Hamiltonian `H~` of section 4,
with `alpha = m/m3`, `varpi^2 = 4 ell^2/(G m)` (rational), `kappa = 1 + 2 alpha`, vertical mass `kappa` in the rational coordinate `z`
(form (1.1) in `q = sqrt(kappa) z`). Its phase point `(u, pi, z, p_z)` is rational; `r` and `h` need not be.
The gaps are `d12 = 2 r` and `d13 = d23 = sqrt(r^2 + kappa^2 z^2)`.
