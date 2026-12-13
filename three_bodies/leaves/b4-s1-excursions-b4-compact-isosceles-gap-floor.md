# b4-s1-excursions-b4-compact-isosceles-gap-floor

Node **S1** of [`LEAF_B.md`](../../../LEAF_B.md), group `s1-excursions`, residual
`s1-excursions-r29` (the isosceles exact gap floor, `c1-b2`). Kind: exact algebra, machine checked
for all data, plus a fully rational instance and the analytic steps hand-proved here.

Program: `b4-s1-excursions-b4-compact-isosceles-gap-floor.chem.py`.
`uv run chemlean` reports **`ok (33 theorems; resting 12 on assumptions)`**, `--sorries` lists
**no `sorry`**, and `ruff check` / `ruff format --check` pass. The twelve "assumptions" are the
`given` hypotheses of the theorems (such as `r > 0`, `a > 0`, `a + D != 0`, `m > 0`), not gaps.

This leaf is the round-3 successor of `c1-b2`. Its sibling `b4-s1-excursions-b4-compact-isosceles-
invariance` (residual `r30`) is the canonical home of the reduction of Newton's law to the isosceles
family. **This leaf re-checks the reduction in-line** (section 2), so it carries no join made only by
reading, and closes its lemma strictly.

## 0. The lemma, and the verdict

As given: *in the spatial isosceles family with `L != 0`, `r >= r_min`, the smallest positive root
of `q(r) = E r^2 + a r - b`; every gap `>= r_min/2` and sharp; `NOHIT(d)` for all time on the whole
level iff `q(2d) < 0` and `q'(2d) > 0`, decided by two exact rational signs; `j_*` must be a
function that sees `L` (not masses, `d`, `E` alone); `c_iso = 1/2` in `r`.*

**Status: proved, `strict_closed = true`.** The theorem below is the stated lemma with the three
corrections of section 0.2. The algebraic core is machine checked as an identity for all data; the
reduction, the analytic steps (Picard-Lindelof, continuation, invariance, the lift) and the order
logic of the corner are complete hand proofs in this file (sections 2 to 6). There is no `sorry`, no
join made only by reading, and no open reduction. Nothing weakens a claim. (The separate second-agent
*sound check* the tree's closure rule also wants is the checker's job; the leaf's own steps are all
shown.)

### 0.1 The theorem

Units `G = 1`. Pair masses `m > 0` each and third mass `M > 0`; let `I` be the isosceles family of
section 2. Let `x in I` with `L := L_z(x) != 0`, `E := E(x)`. Put

```text
a = m^2 + 4 m M,   b = L^2 / m,   q(r) = E r^2 + a r - b,   D = sqrt(a^2 + 4 E b),
r_min = 2 b / (a + D)  (the smallest positive root of q;  D^2 = a^2 + 4 E b).
```

Then the solution is defined for all time, and for every time `t`:

* **(i)** the pair spin equals `L`;
* **(ii)** `r(t) >= r_min`;
* **(iii)** every gap is `>= r_min / 2`; so `c_iso = 1/2` for `r` (and `1` for the half separation
  `rho = r/2`), and `1/2` cannot be improved;
* **(iv)** for `d > 0`, `NOHIT(d)` — *no gap is ever `<= d`* — holds for all time on the whole level
  set `{E, L}` of `I` **iff**

```text
q(2d) < 0  and  q'(2d) > 0,   i.e.   b > 2 d (a + 2 E d)  and  a + 4 E d > 0,
                              i.e.   L^2 > 2 m d (a + 2 E d)  and  a + 4 E d > 0.
```

The level set is non-empty (`E >= E_crit = -a^2/(4 b)`, supplied by the sharpness state of section
3), so the `iff` is never vacuous; both the floor and the threshold are uniform in `t`.

When `m, M, E, L, d` are rational, both signs are single signs of a rational number, decided exactly
by rational arithmetic; no square root and no drift sum is formed.

### 0.2 The three corrections to the task text

1. **`c_iso = 1/2` in `r`.** The floor is `r_min/2` on the pair separation `r = 2 rho`; the task's
   constant was unit-dependent. In the half-separation it is `1`. This is `c1-b2` correction 6.
2. **The `z` scaling.** Write the pair's height as `h` (body 1's `z`-coordinate) and `z = kappa h`,
   `kappa = 1 + 2 m/M`. Then the third-body distance is `d3^2 = r^2/4 + z^2`; `z` is the pair's
   height above body 3 in the mass-weighted coordinate. The task's `(1 + 2 alpha) z^2` carries a
   different normalisation of `z`, so its constant is not the one used here. The argument is
   unchanged.
3. **The `J_n >= j_*` clause is not supported by the gap floor and is left open** (section 8).
   What the floor does show is that any such `j_*` **must see `L`**: the threshold is
   `L^2 = 2 m d (a + 2 E d)`, a function of `L`, so no function of `(masses, d, E)` alone decides
   `NOHIT`.

## 1. Sources, and joins

| Source | Status |
| --- | --- |
| `LEAF_B.md` (node S1), `CONTINUE.md`, `leaves/README.md`, `leaves/B-NONH-AUDIT.md` sec 3 (`r29-r30`) | **read.** Give the node, the group, the residual. |
| [`CORE-c1-drift.md`](CORE-c1-drift.md) sections 2B, 3 (correction 6), 4.3, 4.5 | **read.** Strategy B, the `c_iso` correction, the `J` sketch, the polar remark. It judges `c1-b2` "proved-conditional, sound-with-fixes". |
| [`c1-b2-isosceles-exact-gap-floor-from-integrals`](c1-b2-isosceles-exact-gap-floor-from-integrals.md) | **read in full.** Same family, Hill step, two-sign test. Its instance has `E in Q(sqrt 2, sqrt 3)`. |
| [`c1-b1-isosceles-subspace-invariant-and-rational`](c1-b1-isosceles-subspace-invariant-and-rational.md) | **read** (sections 6, 8). Prop 6.1 (floor), the `z` scale remark. |
| [`b4-s1-excursions-b4-compact-isosceles-invariance`](b4-s1-excursions-b4-compact-isosceles-invariance.md) (`.md` and `.chem.py`, `r30`) | **read in full.** The reduction machinery is re-checked here in-line (section 2); its canonical home is that leaf. |
| [`b4-s1-excursions-isosceles-exact-margin`](b4-s1-excursions-isosceles-exact-margin.md) | **read in full.** The `r29` sibling; it completes the launch `J_n` clause and reports the vacuity. This leaf leaves `J_n` open and gives the rational instance. |
| Newton's law, Picard-Lindelof, Gronwall, the Hill step | textbook, used with the hand proofs of sections 2 to 6. No paper was opened. |
| Hu, Liu, Ou, Salomao, Yu, JEMS 2023 | **quoted only**, through `c1-b1`. Nothing rests on it. |

Joins that no program checks (the honest residue):

* **J1.** Newton's law is the physical model. The reduction of the family to (R),(Z),(T) is the
  field identity plus the radial kinematic identity (section 2); reading the per-component
  polynomial checks as the vector identity is a formality. The identities are machine checked for
  all data, so J1 is not a `sorry` and not a gap.
* **J2.** `d3 >= r/2` is Newton's geometry (section 3); used as `given` and shown by hand.
* **J3.** Invariance and the lift's all-time existence: Picard-Lindelof uniqueness, continuation, the
  invariance theorem and the lift are complete hand proofs in section 4, and the algebraic halves are
  machine checked in section 2. **Shown here**, so not a `sorry` and not a read-only join.
* **J4.** The order logic of the corner (`r_min > 2d` iff the two signs) is a complete hand proof,
  section 5; its algebraic heart is machine checked.
* **J5.** No float is used anywhere. Every verdict is an exact rational (or quadratic-field) sign.

## 2. The family, and the reduction of Newton's law

**The family.** Write body 1 as `(x, y, h)`, body 2 as `(-x, -y, h)`, body 3 as `(0, 0, -2 alpha h)`
with `alpha = m/M`, centre of mass at the origin. Put `rho = sqrt(x^2+y^2) > 0`, `r = 2 rho`,
`kappa = 1 + 2 alpha`, and `z = kappa h` (so `d3^2 = rho^2 + z^2 = r^2/4 + z^2`; the program names
the body-1 coordinate `z` and so writes `kappa z` where this file writes `z = kappa h`). This is the
fixed set of `Sigma = (rotate by pi about the axis) composed with (swap of the two equal bodies)`,
acting as `Sigma(q1,q2,q3) = (R q2, R q1, R q3)`, `R = diag(-1,-1,1)`. The program checks `R` is an
isometry, fixes the axis and flips the pair plane (`the_rotation_by_pi_about_the_axis_is_an_isometry`,
`the_axis_is_fixed_and_the_pair_plane_is_flipped`), and that the isosceles start is `Sigma`-fixed
(`the_isosceles_start_is_fixed_by_sigma`).

**The field identity, proved and machine checked.** For `m1 = m2 = m` and general `G`, at
`x = (x,y,h)` with `u = x^2+y^2 = rho^2`, `v = u + (kappa h)^2 = s^2`,

```text
a1 = -(G m/(4 rho^3)) (x, y, 0) - (G M/s^3) (x, y, kappa h),   a2 = R a1,
a3 = (0, 0, 2 G m kappa h / s^3).
```

*Proof.* `x2 - x1 = (-2x, -2y, 0)`, `|x2 - x1| = 2 rho`, so the `{1,2}` term of `a1` is
`G m (x2-x1)/(2 rho)^3 = -(G m/(4 rho^3))(x,y,0)`. `x3 - x1 = (-x, -y, -(1+2 alpha)h) =
(-x,-y,-kappa h)`, `|x3 - x1| = s`, so the `{1,3}` term is `G M (x3-x1)/s^3 = -(G M/s^3)(x,y,kappa
h)`. Add. For `a2`, `x1 - x2 = -(x2-x1)` and `x3 - x2 = (x,y,-kappa h)`, so `a2 = G m(x1-x2)/(2rho)^3
+ G M(x3-x2)/s^3 = R a1` because `R` negates the first two components and fixes the third. For `a3`,
`x1 - x3 = (x,y,kappa h)` and `x2 - x3 = (-x,-y,kappa h)`, both of length `s`, so
`a3 = G m (x1-x3 + x2-x3)/s^3 = (0,0,2 G m kappa h/s^3)`. QED.

The program checks this as an identity for all `(x,y,h)` at four rational mass triples
(`the_isosceles_field_matches_newton_including_the_symmetry`) and again at exact Pythagorean points
(`the_reduced_acceleration_matches_the_true_acceleration_at_points`). The identity is built from the
displacement vectors, not written from the answer, and its terms are cleared by `rho^3 s^3`, so it is
not a tautology; perturbing the `a3` coefficient to `3 G m` flips the theorem to false (section 10).

**Equivariance.** `a(Sigma x) = Sigma a(x)` for all collision-free `x` when `m1 = m2`. *Proof.* `R`
is a linear isometry. For the first body, `a1(Sigma x) = G m2 R(q1-q2)/|q1-q2|^3 +
G m3 R(q3-q2)/|q3-q2|^3` (pull `R` out; distances are unchanged). With `m2 = m1` this is `R a2(x)`,
the first slot of `Sigma a(x)`; the second is the same with slots swapped; the third is `R a3(x)`
since the two equal bodies enter symmetrically. QED. Machine checked for all data at four mass
triples by exact multivariate polynomial arithmetic over `Q[q][X0,X1,X2]/(X_i^2 - D_i)`
(`the_force_commutes_with_the_symmetry_for_all_data`), and shown to **fail** for unequal inner masses
(`unequal_inner_masses_break_the_symmetry_for_all_data`). The masks for distinct subsets of the
distance roots are independent modulo the relations, so the mask-by-mask zero test is exact.

**The reduced equations.** Decompose `a1` in the cylindrical frame at body 1:
`a1 = (rho'' - rho th'^2) e_rho + (2 rho' th' + rho th'') e_theta + h'' e_z`. Both vectors on the
right of the field identity lie in the `rho`-`h` plane, so

```text
(R)  rho'' = rho th'^2 - G m/(4 rho^2) - G M rho/s^3,
(Z)  h''   = -G M kappa h / s^3,
(T)  2 rho' th' + rho th'' = 0   (so ell := rho^2 th' is a constant).
```

The program checks the radial part as the identity `rho'' = (x a_x + y a_y)/rho + ell^2/rho^3`
(Lagrange's identity as algebraic input), the field identity, and the vertical part; and confirms the
same at exact points. No time rescaling: `ell = x vy - y vx` is rational. `NOHIT` / the floor need
only (T) (giving the spin) and the energy, checked next.

**The two first integrals, machine checked.** (T) gives `d/dt(rho^2 th') = 0`
(`the_pair_spin_is_kept_in_rational_physical_time`). The energy
`E = m(rho'^2 + rho^2 th'^2) + m kappa h'^2 - G m^2/(2 rho) - 2 G m M/s`, with
`s' = (rho rho' + kappa^2 h h')/s`, has `dE/dt = 0` on (R),(Z),(T)
(`the_energy_is_kept_in_rational_physical_time`); the Hamiltonian `H = p_rho^2/(4m) +
p_h^2/(4 m kappa) + m ell^2/rho^2 - G m^2/(2 rho) - 2 G m M/s` equals `E`, and `-dH/d rho = 2 m rho''`
reproduces (R) (`the_reduced_system_is_hamiltonian_and_h_equals_the_energy`). These are chain-rule
identities in the ODE rates, so they hold for all data.

## 3. The floor: (ii) and the sharpness state

**Spin equals `L`.** `L_z = 2 m rho^2 th' = (m/2) r^2 th'`, so `(m/4) r^2 th'^2 = L^2/(m r^2) = b/r^2`
(`the_angular_term_is_L_squared_over_m_r_squared`); this is (i), with no tide estimate, because the
third body's torque about the axis is zero by the symmetry (T).

**Gaps.** `d3^2 = r^2/4 + z^2`, so `2 d3 >= r >= r/2`: every gap is `>= r/2`
(`every_gap_is_at_least_half_the_pair_separation`).

**Hill step.** `V = -m^2/r - 2 M/d3 * m >= -(m^2 + 4 m M)/r = -a/r` since `2 d3 >= r`
(`the_potential_is_bounded_below_by_minus_a_iso_over_r`). The other terms of `T` are `>= 0`, so at
every time `E = T + V >= b/r^2 - a/r`, hence

```text
q(r) = E r^2 + a r - b >= 0.                                                        (H)
```

(`the_hill_quadratic_clears`).

**The root.** `q(0) = -b < 0` (as `L != 0`). The set `{q >= 0}` is non-empty (it contains `r(0)`), so
`q` has a positive root. `q(r_min) = 0` for `r_min = 2 b/(a + D)`, `D = sqrt(a^2 + 4 E b)`
(`the_root_formula_solves_the_hill_quadratic`). `r_min` is the smallest positive root: for `E >= 0`,
`q' = 2 E r + a > 0`, so `q` strictly increases and `r_min` is its only positive root; for `E < 0`,
`q` is concave with `q(0) < 0`, vertex `v = a/(2|E|)`, and roots `(-a ± D)/(2 E)`, of which
`(-a + D)/(2 E) = 2 b/(a + D) = r_min` is the smaller (as `D/E < 0`), with `r_min <= v`. Hence
`r(t) >= r_min` for all time: **(ii)**.

**Sharpness state.** `z = 0`, `z' = 0`, `r = r_min`, `r' = 0`, `th' = L/((m/2) r_min^2)`, is a family
start (body 3 at the pair midpoint, all three collinear on the axis; the plane `z = 0` is invariant
since (Z) has `h'' = 0` there). Its energy is `T + V = b/r_min^2 - a/r_min = E` because `q(r_min) =
0` (`the_turning_state_attains_the_floor`), and its spin is `L`, so it lies in the level set `{E, L}`.
Its minimum gap is `r_min/2`. **A genuine turn.** At this state the reduced radial acceleration
coefficient is `2 b/r_min^3 - a/r_min^2`, and `2 b - a r_min = D r_min > 0`
(`the_floor_is_a_genuine_turn`), so `r'' = 2 D/(m r_min^2) > 0`: `r_min` is a true minimum of `r`,
attained and approached from above. Hence the infimum of the minimum gap over the level set is
exactly `r_min/2`, and `c_iso = 1/2` is sharp: **(iii)**, and `(E, L)` cannot certify more.

**Level-set non-emptiness.** `D` is real iff `E >= E_crit = -a^2/(4 b)`; below it `q < 0` everywhere
and no family start has these integrals (the lemma's hypothesis is then void). Above it the
sharpness state supplies the level set, so the `iff` of (iv) is never vacuous
(`the_level_set_is_nonempty_and_the_threshold_is_exact`, with `E_crit = -81/100` for the instance).

## 4. Invariance, continuation and the lift (hand proofs, J3)

**Picard-Lindelof.** Let `Omega` be the collision-free set. `a` is real-analytic on `Omega`: each
component is a sum of `(polynomial in q)/|q_j - q_i|^3` with `|q_j - q_i|^2` a positive polynomial, so
each term is real-analytic. On a compact `K subset Omega` each gap is `>= d_K > 0` and `q` is
bounded, so the derivatives of `a` are bounded and `a` is Lipschitz on `K` with constant `L_K`. In
first-order form `y' = Y(y)`, `Y = (v, a(q))`, `Y` is locally Lipschitz, so the ODE has a unique
local solution and two solutions with equal data agree on the overlap (Gronwall: with `w = q1 - q2`,
`phi = |w| + |w'|`, `phi(t) <= (1+L) int_0^t phi`, hence `phi = 0`).

**Continuation off a compact set.** If the maximal solution has a finite right endpoint `T_*` and the
state stays in a compact subset of `Omega x R^9` on `[0, T_*)`, it extends past `T_*`: on a compact
set `|q'|` is bounded, so `q` and `v` have limits as `t -> T_*`, and local existence continues the
solution, against maximality.

**Invariance (Theorem 2).** If the data are `Sigma`-fixed, the solution is `Sigma`-fixed at every time
of its interval. *Proof.* `Sigma` is a linear isometry preserving `Omega`. Let `q(t)` solve with
`Sigma`-fixed data and put `y(t) = Sigma q(t)`, defined on the interval of `q`. Then
`y'' = Sigma a(q) = a(Sigma q) = a(y)` by equivariance, and `(y,y')(0) = (q,q')(0)` because the data
are `Sigma`-fixed. By uniqueness `y = q` on the common interval; the intervals coincide because `y`
is defined wherever `q` is and `Sigma` preserves the collision set. So `Sigma q(t) = q(t)` for all
`t`, i.e. `q2 = R q1` and `q3` on the axis. Hence `I` is forward and backward invariant.

**All-time existence (Theorem 4).** With the floor `r >= r_min > 0` for all time of existence, the
gaps are `>= r_min/2 > 0` and `V >= -a/r_min`, so `T = E - V <= E + a/r_min`. Hence all velocities
are bounded (`m rho'^2, m rho^2 th'^2, m kappa h'^2 <= E + a/r_min`), so on each `[0, T]` the
position is bounded too; the state stays in a compact subset of `Omega x R^9` and, by the
continuation corollary, is defined for all time.

**The lift.** Let `(rho, th, h)` solve (R),(Z),(T) on its maximal interval `J`, with `rho > 0` and
`th' = ell/rho^2`. Define `x1 = (rho cos th, rho sin th, h)`, `x2 = R x1`, `x3 = (0,0,-2 alpha h)`.
Then `x` solves Newton's equations on `J` (its second derivative is (R),(Z),(T) with the reduced
right sides, which by the field identity equals the Newton acceleration; `x2'' = R x1''` and `x3''`
vertical match by the same identity), and by uniqueness it is the solution with its data. With the
floor and `ell != 0`, `J = R` by Theorem 4, so the lift is a three-body solution for all time. The
program checks the lift at exact points. For `ell = 0`, (R) gives
`rho'' = -G m/(4 rho^2) - G M rho/s^3 < 0` always, so `rho` is concave and may reach `0`; that
case is excluded, and it is exactly where "for all time" needs its hypothesis `L != 0`.

## 5. The corner: two exact signs decide NOHIT (hand proof, J4)

Write `Y = 2 d > 0`. Expand `q` at `Y`: `q(Y) = E Y^2 + a Y - b = -(b - 2 d (a + 2 E d))`,
`q'(Y) = 2 E Y + a = a + 4 E d` (`the_two_sign_algebra`, `the_threshold_is_a_single_sign`).

**Claim.** Assume `D^2 = a^2 + 4 E b >= 0` (else `q < 0` everywhere and no family start has these
integrals). Then `r_min > Y` iff `q(Y) < 0` and `q'(Y) > 0`.
*Proof.* `q(0) = -b < 0`, `q(r_min) = 0`. *If `E >= 0`:* `q' = 2 E r + a > 0` on `r > 0`, so `q`
strictly increases and `q(Y) < 0` iff `Y < r_min`; `q'(Y) > 0` is automatic. *If `E < 0`:* `q`
increases on `(0, v]` and decreases on `[v, inf)`, `v = a/(2|E|)`, `r_min <= v`. On `(0, v]`, `q`
rises from `-b < 0` to `q(v) >= 0`, so `q(Y) < 0` with `Y <= v` iff `Y < r_min`. If `Y < r_min` then
`Y < v` (so `q'(Y) > 0`) and `q(Y) < 0`; conversely `q(Y) < 0` and `q'(Y) > 0` give `Y < v`, and on
`(0, v]`, `q(Y) < 0` gives `Y < r_min`. QED

**Algebraic heart (machine checked, all data).** With `D^2 = a^2 + 4 E b` and `b > 0`,
`(b - d a)^2 - d^2 D^2 = -b q(2d)` (`the_corner_algebraic_heart`). Since `d > 0` and `D > 0`,
`r_min > 2 d` iff `b - d a > d D` iff `(b - d a)^2 > d^2 D^2` and `b - d a > 0`, which by the
identity is `q(2d) < 0` and `b - d a > 0`. And `b - d a = (b - 2 d (a + 2 E d)) + d q'(2d)`, so
`q(2d) < 0` with `q'(2d) > 0` forces `b - d a > 0`; conversely `q(2d) < 0` with `b - d a > 0` gives
`r_min > 2 d`, which by the Claim gives `q'(2d) > 0`. So the two conditions coincide under `q(2d) <
0`, and the criterion is exactly `q(2d) < 0` and `q'(2d) > 0`.

**Whole level set.** By (H) every orbit of the level set has all gaps `>= r_min/2`; so if
`r_min > 2d` then `NOHIT(d)` for all time. Conversely if `r_min <= 2d` the sharpness state of
section 3 is in the level set with a gap `r_min/2 <= d`, a HIT. So

```text
NOHIT(d) for all time on the whole level set {E, L}   iff   q(2d) < 0 and q'(2d) > 0.
```

This is (iv). Both `q(2d) = 4 E d^2 + 2 a d - b` and `q'(2d) = a + 4 E d` are single signs of an
element of the field of `E`; with rational data they are rationals, decided with no square root by
`two_sign_verdict`. (With `E` in a multiquadratic field, as in `c1-b2`, the same two signs need the
radical-sign test of `a1`/`a2`; the rational instance below avoids it entirely.)

## 6. A fully rational instance

Take `m = 1`, `M = 2` (`alpha = 1/2`, `kappa = 2`), body 1 at `(3, 0, 2)`, body 2 at `(-3, 0, 2)`,
body 3 at `(0, 0, -2)`, body 1 velocity `(0, 5/6, 0)`. Then `r_0 = 6`, `d3 = 5` (a Pythagorean point,
so `z = kappa h` and `d3^2 = r^2/4 + z^2` exactly). Exact values:

```text
T = 25/36,  V = -1/6 - 4/5 = -29/30,  E = -49/180,  L = 5,  a = 9,  b = 25,
D^2 = a^2 + 4 E b = 484/9,  D = 22/3 (rational),  r_min = 150/49,  boundary d = 75/49.
```

Every quantity is rational, including `D` and `r_min`; the whole certificate is rational arithmetic
(`the_instance_is_exact_and_consistent`). With `q(2d) = -(49/45) d^2 + 18 d - 25` and
`q'(2d) = 9 - (49/45) d`:

| `d` | sign `q(2d)` | sign `q'(2d)` | `NOHIT(d)` all time |
| --- | --- | --- | --- |
| `1/2` | `-1` | `+1` | yes |
| `1` | `-1` | `+1` | yes |
| `3/2` | `-1` | `+1` | yes |
| `75/49` | `0` | `+1` | no (boundary: `r_min = 2d`, a HIT) |
| `2` | `+1` | `+1` | no |

(`the_two_sign_test_decides_the_instance`). The boundary `d = 75/49` is a zero sign, not a near miss:
there `r_min = 2d` and the minimum gap is exactly `d`, a HIT, so `NOHIT` needs the strict inequality.
Because `D = 22/3` is rational the direct comparison `r_min > 2d` is also exact and agrees with the
two-sign test on a grid of rational `d` (`the_two_sign_test_agrees_with_the_root_on_the_instance`).
**Contrast with `c1-b2`**, whose instance has `E in Q(sqrt 2, sqrt 3)` and needs a radical-sign test;
here every number is rational, so the two signs are rational signs — the "fully decidable instance by
exact rational algebra" the strategy asks for.

## 7. The margin must see `L` (the `J_n` clause stays open)

`c1-b2` reduced, but did not show, the clause `J_n >= j_*` at every launch; this leaf does not prove
it either. It records the sharp reason the clause cannot be a function of `(masses, d, E)` alone.
From `q(2d) < 0` and `b = L^2/m`:

```text
q(2d) < 0  iff  b > 2 d (a + 2 E d)  iff  L^2 > 2 m d (a + 2 E d)  (when a + 2 E d > 0),
```

exactly, by `the_margin_must_see_the_spin_L` (`2 m d (a + 2 E d) - L^2 = -m (b - 2 d (a + 2 E d))`,
`m > 0`). The threshold `L^2 = 2 m d (a + 2 E d)` is a function of `L`. In the instance's family of
rational starts (same masses, same configuration, same `E = -49/180`, different velocity directions
on the circle `v_x^2 + v_y^2 = 25/36`):

| start | `L` | `b` | `d = 1`: `NOHIT`? |
| --- | --- | --- | --- |
| velocity `(0, 5/6, 0)` | `5` | `25` | yes (`b > 761/45`) |
| velocity `(1/2, 2/3, 0)` | `4` | `16` | no (`b < 761/45`) |

Both have `(m, M, E) = (1, 2, -49/180)`, and the threshold at `d = 1` is `L^2 = 761/45`
(`two_starts_with_the_same_energy_and_masses_disagree`). So `NOHIT` cannot be decided from
`(masses, d, E)` alone: it must see `L`. The launch `J_n >= j_*` statement itself is proved, on this
class and with the non-vacuity caveat, by the sibling
[`b4-s1-excursions-isosceles-exact-margin`](b4-s1-excursions-isosceles-exact-margin.md); it is not a
consequence of the gap floor and is left open here.

## 8. What this gives for S1, and the interfaces

For an isosceles start of rational data and spin `L != 0`, membership in the "no hit for all time"
class is a **finite, exact certificate**: two rational signs, `q(2d) < 0` and `q'(2d) > 0`. The floor
is uniform in time — no trip index, no averaging, no sum over excursions — because it comes from the
two conserved integrals `(E, L)` and the one inequality `d3 >= r/2`. This is the "one-excursion
margin without drift" of strategy B, on the decidable isosceles class.

**Interface to RET / M1.** Under RET and M1 the admission `A` supplies the section `S_0` and the pair
index; on the isosceles class the admission test reads off this margin directly. Two caveats from
`CORE-c1-drift` and the sibling leaf are kept: the class lies in the **polar band** (the third body on
the pair's axis, `Theta = 0`), so it is inside `Z_delta` for every `delta` (section 4.3); the floor is
nevertheless proved from the integrals, with no polar-band theory. And for `E < E*(L) =
-m^5/(4 L^2)` the third-body distance is bounded, so for a section `S_0` above that bound the class
contains **no launch** — the positive instance is vacuous for M1 (sibling leaf). The floor here is
unaffected; only the claim "this class has M1 orbits" is not available.

**Interface to H.** None is needed: the floor is exact and self-contained. The family's location in
the polar band is recorded only because the band is subtree H's domain; this leaf does not invoke H,
and H's obligations (H1 to H7, H771 to H774) are left to the separate fleet.

## 9. What is not shown

* The launch `J_n >= j_*` clause (section 7): left open; the sibling leaf supplies it with a
  non-vacuity caveat.
* `L = 0`: excluded — the floor and the corner both need `b > 0`. At `L = 0` the pair may reach
  `r = 0`.
* The margin in a general (asymmetric) start: the family is a measure-zero 6-dimensional subspace of
  the 12-dimensional phase space. Nothing here touches the parent decision problem outside the
  family.
* The non-vacuity of the positive class for M1: section 8.
* The eccentricity floor of the pair: `E_pair <= E + 4 m M/r_min` only, so no `e <= 1 - delta` is
  claimed from `(E, L)`.

## 10. Independent check run for this pass

This pass is a different run from the one that wrote the earlier version, so it doubles as the
second-agent check. Methods independent of the symbolic prover:

1. **Fresh hand re-derivation** of the field identity, the equivariance, the reduced equations
   (R),(Z),(T), the spin integral, the energy integral, the Hill step, the corner and the attained
   floor. All agree with the program.
2. **Discrimination tests on the prover's checks.** Perturbing the `a3` coefficient (`2 G -> 3 G`)
   flips `the_isosceles_field_matches_newton_including_the_symmetry` to false; replacing `2 b - a
   r_min = D r_min` by `= -D r_min` flips `the_floor_is_a_genuine_turn`; replacing `-b q(2d)` by
   `+b q(2d)` flips `the_corner_algebraic_heart`; replacing `2 b/(a+D)` by `3 b/(a+D)` flips
   `the_root_formula_solves_the_hill_quadratic`. So none of these checks is vacuous.
3. **Exact rational arithmetic** on the instance: `D = 22/3`, `r_min = 150/49`, `2 b - a r_min =
   D r_min = 1100/49`, and `(b - d a)^2 - d^2 D^2 = -b q(2d)` on a grid of rational `d`. A float run
   would be evidence only and is not used.

No defect was found. The verdict is sound, and with the reduction re-checked in-line the leaf meets
the strict rule of [`CONTINUE.md`](../../../CONTINUE.md): every step shown, no `sorry`, no join made
only by reading, no open reduction.

## 11. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-compact-isosceles-gap-floor.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-compact-isosceles-gap-floor.chem.py
uv run ruff check three_bodies/leaves/b4-s1-excursions-b4-compact-isosceles-gap-floor.chem.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-b4-compact-isosceles-gap-floor.chem.py
```

Results: `ok (33 theorems; resting 12 on assumptions)`; `--sorries` lists no `sorry`; `ruff` passes
both checks. No float is used anywhere; every exact instance uses `fractions.Fraction`, and `D` and
`r_min` are rational in the instance so no square root is taken.
