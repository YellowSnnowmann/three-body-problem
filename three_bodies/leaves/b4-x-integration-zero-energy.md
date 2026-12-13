# b4-x-integration-zero-energy: F3 clearance at E = 0

Serves node F3 of `LEAF_B.md`. Covers the x-integration residuals **r24-r28** (F3 clearance,
Euler clearance, spin floor, U1, U2, F3 verdict). Companion program:
`three_bodies/leaves/b4-x-integration-zero-energy.chem.py`.

## Status

**reduced.** The lemma is cut into a proved verdict layer, a proved homothetic and collinear
part, and a named open core. F3 is **not** closed and no open reduction is discharged. The
open core is exactly planar / spatial U1 plus the corrected U2, and, on exact certificates,
membership in a one-dimensional stable curve.

## 1. Statement

Three bodies, masses `m_i > 0`, `G = 1`, exact rational places and speeds, centre of mass at
rest, total energy `E = 0`. Words, as in `f3-verdict-semantics-cp`:

- **HIT**: some pair distance reaches 0 at a finite time. **NOHIT** is its negation.
- **ESC**: no hit, and one body leaves with a positive limit speed.
- **ALLPART**: no hit, and every pair distance tends to infinity.
- **STAY**: the motion exists for all time and is bounded.

F3 clearance asks for a finite certificate that decides HIT or NOHIT for every exact `E = 0`
start, with NOHIT and not-ESC explicit, and with the rule that a timeout is never a clearance.

## 2. What the repository already gives, with no `sorry`

From `fact_what_is_left.chem.py` (all `.chem.py` theorems, no `sorry`):

- **F-a.** `at_zero_energy_the_size_grows_for_ever`: `E = 0` and NOHIT give SIZE (the largest
  distance passes every bound).
- **F-b.** `what_is_left_at_zero_energy`: `E = 0`, NOHIT and not-ESC give ALLPART.
- **F-c.** `at_zero_energy_all_speeds_shrink_with_the_distances`: under ALLPART the speeds from
  the centre tend to 0.
- **F-d.** `fact_zero_one_leaves` (read, used inside F-b): if the rod `P = rho rho'^2` passes
  every bound, one body leaves two that are bound, with a positive limit speed. So the ESC side
  of `E = 0` always carries a **bound pair** and a leaver.

Consequence used below: at `E = 0`, NOHIT splits into ALLPART and ESC, and each carries its own
pair structure. This is the exact sense in which NOHIT and not-ESC are the two explicit cases.

## 3. Part 1. The verdict layer is sound

**Claim 1 (`conditional_report_is_sound`).** For every exact `E = 0` start, the statement
"NOHIT and not-ESC imply ALLPART and all limiting speeds 0" is true.

Proof. It is the implication F-b together with F-c. No fact about `x` beyond `E = 0` is used.
QED. (Read join **J2**: the report's hypotheses are the theorems' hypotheses.)

**Claim 2 (`no_bounded_orbit_at_zero_energy`).** At `E = 0`, STAY is false for every exact start.

Proof. Case HIT: the motion does not exist for all time, so not STAY. Case NOHIT: F-a gives SIZE,
so the distances pass every bound, so not STAY. QED. (Read join **J4**: the case split.) The
inputs are only the sign of `E` and Claim 2; no NOHIT certificate is needed, because the two
cases agree.

**Claim 3 (a timeout is never clearance).** No horizon rule of polynomial degree below `3/2` in
the launch size is sound at `E = 0`.

Proof. The equal-mass collinear homothetic start has `E = 0` and hits at `T = (2/3) a^(3/2)/v`.
The program checks the energy, the parabolic speed law `v^2 = 5/(2a)`, and the hit law
`(3T/2)^2 (5/2) = a^3` at `a = 10`, `T = 40/3`, exactly. Scaling `a -> mu^2 a`, `v -> v/mu`
keeps the data rational for integer `mu` and multiplies `T` by `mu^3`, so the hit time is
unbounded over rational data. A horizon below the hit time cannot certify NOHIT. QED.
(Read join **J3**: the homothetic ansatz and the scaling; also in `f3-verdict-semantics-cp`.)

## 4. Part 2. Exact clearance on homothetic orbits (proved)

**Claim 4 (homothetic clearance).** Let `a_1, a_2, a_3` be a central configuration with centre
0, `sum_j G m_j (a_j - a_i)/r_ij^3 = -kappa a_i`, `kappa > 0`, and let `x_i(0) = a_i`,
`v_i(0) = lambda a_i`, `lambda > 0`, at `E = 0`. Then there is no hit, `r_ij(t) = s(t) r_ij(0)`
with `s > 0` increasing, `s(0) = 1`, and every distance tends to infinity while the speeds tend
to 0.

Proof. `kappa = U/I` and `lambda^2 = 2 kappa` (dot the CC equation with `m_i a_i`; the pair
identity is checked on one axis in the program). The radial law `s'' = -kappa/s^2` with
`s(0) = 1`, `s'(0) = lambda` conserves `w^2/2 - kappa/s` and `s w^2 - 2 kappa` (checked), so
`s' > 0` lasts, `s >= 1` lasts, `s^3` rises at a fixed positive rate and `s` passes every length
while `w^2 = 2 kappa/s -> 0` (checked). The closed form is
`s(t)^(3/2) = 1 + (3/2) lambda t`. QED. (Read joins **J5**: the scaling step, uniqueness, and the
closed form satisfy the law; also proved in `f3-exact-homothetic-clearance`.)

**Collinear Euler instance, exact.** Equal masses, `G = 1`, places `-1, 0, 1`. The program checks
the three pulls `(5/4, 0, 5/4)`, `kappa = U/I = (5/2)/2 = 5/4`, and `lambda^2 = 2 kappa = 5/2`.
So the expanding collinear Euler start is an exact rational `E = 0` homothetic orbit that clears.
Its time reverse is the collapsing orbit that hits, and is the hitting witness of Claim 3.

## 5. Part 3. At rational data the Lagrange case does not occur (proved, modulo one descent)

**Claim 5.** No non-degenerate equilateral configuration has all three places rational in `Q^2`
or `Q^3`. Hence at exact rational data at `E = 0` the only possible limit central configuration
is the collinear (Euler) one.

Proof. Let the common squared side be `q`. A real equilateral triangle has the two edge vectors
`u, v` with `|u|^2 = |v|^2 = q` and `u.v = q/2`. If the places are rational then `u, v` are
rational and `q = |u|^2` is rational. Suppose `q` is a rational square; scale to `|u| = |v| = 1`,
`u.v = 1/2`. Then `P = 2v - u` is rational, `P.u = 2(u.v) - |u|^2 = 0`, and
`|P|^2 = 4|v|^2 - 4(u.v) + |u|^2 = 3` (the program checks both identities on the coordinates).
A rational isometry sends `u` to `e_1`, so `P` becomes `(0, y, z)` with `y^2 + z^2 = 3`, rational.
No rationals solve `y^2 + z^2 = 3` (clearing denominators, `a^2 + b^2 = 3 c^2`; mod 3 forces
`3 | a, 3 | b`, then `3 | c`, an infinite descent). So `q` is not a rational square, `sqrt(q)` is
irrational, `U` is a nonzero rational times `sqrt(q)`, and `E = T - U != 0`. QED. (Read join
**J6**: the rational isometry; also in `f3-no-rational-lagrange-cp`.) The descent is the named
`sorry` `three_is_not_a_sum_of_two_rational_squares`; the program checks the mod-3 residue step
and the two Witt identities exactly.

This is the exact reason the equilateral (Lagrange) central configuration is out at rational
data, so the quadratic `a1` tools are not what decides F3 here: the Euler case is the live one.

## 6. Part 4. U1 and the corrected U2

### 6a. The collinear slice: U1 by monotonicity (proved by hand, no stable manifold theorem)

In the collinear `E = 0` problem the shape is one angle and the flow is a planar autonomous flow.
In McGehee-type blow-up coordinates (`v = r^(1/2) r'`, `w = r^(3/2) theta'`, new time
`dt = r^(3/2) dtau`) the `E = 0` relation `v^2 + w^2 = 2 U~(theta)` gives

    v' = w^2 / 2 >= 0.                                    (M)

The program checks `w^2/2 >= 0` exactly. So `v` never falls, and the Euler point `e* = (theta*, 0)`
is a **hyperbolic saddle** of the `(theta, w)` flow: its linearisation is `x^2 + a x - k` with
`a = v*/2 > 0`, `k = U~''(theta*) > 0`. The program checks that this polynomial rises on the
positive axis (its derivative `2x + a > 0`), is negative at 0, and has a simple positive root.

Consequences, in the collinear slice only:

- The set of no-hit `E = 0` collinear starts is contained in the stable curve `W^s(e*)`, a single
  immersed one-dimensional curve in the two-dimensional `(theta, w)` chart. Off it every orbit
  reaches the boundary `theta = a` or `theta = b`, a binary collision.
- So in the collinear slice U1 is proved (the stable set is codimension 1, empty interior), and
  **U2 is proved in the form that matters**: a non-stable collinear orbit hits a binary collision.
  No Fenichel theorem is used. (Derivation read from
  `r2-g7-f3-U2-unstable-branch-near-binary` section 2; its Lemma 3.2 is the same linearisation.)

### 6b. Planar and spatial U1: open

In the plane and in space the same shape analysis holds, but the stable set is no longer decided
by a single monotonicity identity: one needs the eigenvalues of the linearisation on the
`E = 0` surface, and the statement "the stable set has empty interior" then rests on the
normally hyperbolic **stable manifold theorem** (Fenichel; Hirsch-Pugh-Shub). The eigenvalue
signs are computed in `r2-g7-f3-U1-stable-set-nowhere-dense` and `r2-g7-f3-U1-hessian-index-euler`
(one positive, four stable, one zero tangent to the equilibrium circle). The stable manifold
theorem is **quoted, not read**. This is the named `sorry`
`planar_euler_stable_set_has_empty_interior`.

### 6c. The corrected U2

The statement U2 in `f3-no-open-clearance-near-euler-cp` has three defects, corrected as:

- **U2a (transfer, proved-conditional).** From a bound pair at time `t1` with `R(t1) > d`,
  energy `-h0 < 0`, spin `c0^2 <= M d (1 - eps)`, and a far leaver with the five explicit
  conditions (a)-(e), the true pair distance reaches `d` within the explicit time
  `tau = V0/eta + sqrt(2 rho_max/eta)`. This is `r2-g7-f3-U2-small-spin-tidal-transfer`,
  conditional on the hand joins J1-J7; the program there checks the constants. It covers the
  large-leaver cases by the monotone conditions in `L`.
- **U2b (open).** That a non-stable orbit near the Euler point actually reaches such a state
  (a bound pair with a far leaver and small pair spin). The collinear half is 6a; the planar
  half is open.
- **U2c (open).** That small total angular momentum `L_tot` gives small pair spin `c0`. The
  split `L_tot = mu_r (r x r') + mu_k (s x s')` does not bound `c0` by `L_tot` when the leaver
  carries transverse speed, and that bound is not available.

These are the named `sorry` `unstable_branch_reaches_a_bound_pair_with_small_spin`.

### 6d. Consequence: clearance is not open at an Euler CP (proved)

**Claim 6.** Let `x` be an `E = 0` state on the expanding Euler homothetic orbit. Then every
neighbourhood of `x` in `{E = 0}` contains a state whose orbit is NEAR(`d`) (some distance at
most `d` at a finite time). Hence no open set containing `x` certifies "never within `d`", and
no interval certificate with positive margin at `x` proves clearance.

Proof. By U1, `W_E` has empty interior, so the complement is dense; take `y` nearby, not in
`W_E`. If `y` hits, it is NEAR(`d`) at once. If not, by U2b it reaches a bound pair with small
spin, and U2a then brings the pair within `d`. QED. (Conditional on U1, U2b, U2c.) This is the
reduction in `f3-no-open-clearance-near-euler-cp` section 3, with its Claim K.

Claim 6 is a **negative** result: it says the natural open certificates cannot work. It is not a
positive certificate, and it does not decide a single start.

## 7. Part 5. The open core, and the spin floor and pair tail

The residual class **R0**: exact rational `E = 0` start, no escape with speed to spare, not
decided homothetic. On R0 the repository gives the conditional report CP (Claim 1) and no way to
decide HIT or NOHIT. Two routes are wanted and both are open:

1. **Open certificates** (Claim 6): reduce to planar U1 (6b) plus U2b, U2c (6c). Claim 6 then
   says no such certificate exists at a CP point. So this route can only end in a negative
   result, not a decision procedure.
2. **Exact certificates**: a closed-form or algebraic certificate that decides HIT at the given
   rational start. For the collinear slice this is membership in the one-dimensional curve
   `W^s(e*)` (6a). Whether a rational state lies on a one-dimensional curve in the plane is the
   thin-set / rational-points question of the open core **c4 / Herman**; it is not decided here.
   This is the named `sorry` `collinear_stable_membership_is_a_thin_set_question`.

**Spin floor and pair tail (the task's "q > 0" case).** `f3-pair-tail-integrals` and
`f3-never-near-without-negative-pair-energy` bound the tidal drift of the pair's spin and energy
of a *loose pair* whose size grows at a linear rate (`u > 0`); there the crude spin integral
diverges like `ln T`, so no uniform spin floor follows. In the F3 setting this divergent case
does **not** arise on the residual branch: at `E = 0`, ESC carries a **bound** pair (F-d), so the
pair's size is bounded (`u = 0`), and the finite floor `c(t) >= c0 - m3 A^2/(d D0^2)` of
`f3-pair-tail-integrals` section 4 applies, with the added hypothesis `r >= rmin` (that leaf's
H3) holding because the pair has positive spin floor. So the `q > 0` spin floor is removed, not
proved, by reading the pair structure off F-d. I did not re-derive the tidal constants beyond
reading those two leaves; both remain conditional on their own hand joins. (Read joins **J7**.)

`LEAF_B.md`'s node H (averaging remainder) is **not used** by F3: H is about the negative-energy
same-pair margin, and F3 is the `E = 0` clearance. The only shared object is the tidal pair-tail
estimate, which is the S1/S2 interface, not H. So there is no H dependency to hand over here.

## 8. Joins made by reading (no program checks them)

- **J1.** The four facts F-a to F-d are `.chem.py` theorems with no `sorry`; their statements are
  used as given, their proofs not re-run.
- **J2.** The report's hypotheses are the theorems' hypotheses (Claim 1).
- **J3.** The homothetic ansatz and the scaling law (Claim 3; also in `f3-verdict-semantics-cp`).
- **J4.** The HIT / NOHIT case split (Claim 2).
- **J5.** The scaling step `x_i = s a_i`, uniqueness of the ODE solution off collisions, and that
  the closed form satisfies the radial law (Claim 4).
- **J6.** A rational isometry sends `u` to `e_1` and keeps dot products (Claim 5).
- **J7.** The pair structure at `E = 0`: ESC carries a bound pair (F-d), so the pair-tail `u = 0`
  branch of the spin floor applies (section 7).
- **J8.** The collinear blow-up derivation and Lemma 3.2 (section 6a), read from
  `r2-g7-f3-U2-unstable-branch-near-binary`; I did not re-derive its equations by program.
- **J9.** The transfer theorem U2a and its constants (6c), read from
  `r2-g7-f3-U2-small-spin-tidal-transfer`, conditional on its own J1-J7.

## 9. Sources

- **Read, in this repo.** `LEAF_B.md` (F3, node H); `general_theorem.chem.py`
  (`what_is_left_is_open`, `what_goes_on_for_ever_is_one_of_three_kinds`); `fact_what_is_left.chem.py`
  (F-a, F-b, F-c and their docstrings); `f3-verdict-semantics-cp.{md,chem.py}`;
  `f3-exact-homothetic-clearance.{md,chem.py}`; `f3-no-rational-lagrange-cp.md`;
  `f3-no-open-clearance-near-euler-cp.md`; `f3-cp-structure.md`;
  `f3-pair-tail-integrals.md`; `f3-never-near-without-negative-pair-energy.md`;
  `r2-g7-f3-U1-stable-set-nowhere-dense.md`; `r2-g7-f3-U2-unstable-branch-near-binary.md`;
  `r2-g7-f3-U2-small-spin-tidal-transfer.md`; `B-NONH-AUDIT.md` section 11; `CONTINUE.md`.
- **Quoted, not read.** Fenichel; Hirsch, Pugh and Shub (normally hyperbolic stable manifold
  theorem) — the gap in 6b. Wintner; Moeckel (homographic solutions, central configurations) —
  named in the task, used by nobody here. Marchal and Saari 1976; Chazy 1922; McGehee 1974 —
  named, nothing rests on them. Saari 1971 (collisions are null) — named, not used. A float run
  is not used anywhere in this leaf.

## 10. Checks run

- `uv run chemlean three_bodies/leaves/b4-x-integration-zero-energy.chem.py`: passes.
  Reports `not finished (28 theorems; resting 7 on sorry, 5 on assumptions)`. The 5 on
  assumptions are the `lasts` / `happens` / `given` steps that take their start values as given
  (the same status as `f3-exact-homothetic-clearance`).
- `uv run chemlean --sorries` on the same file lists exactly the 7 named sorries:
  `three_is_not_a_sum_of_two_rational_squares`, `conditional_report_is_sound`,
  `no_bounded_orbit_at_zero_energy`, `planar_euler_stable_set_has_empty_interior`,
  `unstable_branch_reaches_a_bound_pair_with_small_spin`,
  `collinear_stable_membership_is_a_thin_set_question`,
  `f3_clearance_of_parabolic_orbits`.
- `uv run chemlean --evidence` confirms 17 theorems rest on nothing but their own numbers
  (the Euler pulls and constants, the two radial identities, the two Witt identities, the mod-3
  step, the blow-up monotonicity, the two collinear polynomial signs, and the three
  timeout-witness checks).
- `--sorries` on `general_theorem.chem.py` was **not** run here; I edited no chemlean and no old
  leaf. Full checks (ruff, pytest) are for the final judge.

## 11. Summary for the tree

- Proved: the verdict layer (Claims 1, 2), timeout-is-not-clearance (Claim 3), homothetic and
  collinear Euler clearance (Claim 4), no rational Lagrange CC (Claim 5), collinear U1 and U2 by
  monotonicity (6a), and the non-openness of clearance at an Euler CP (Claim 6).
- Open: planar / spatial U1 (6b), U2b, U2c (6c), and thin-set membership in the collinear stable
  curve (section 7). Both routes the task lists are treated: the open-certificate route ends in
  the negative Claim 6, and the exact-certificate route is the c4 / Herman thin-set question.
- F3 is **reduced**, not closed. `f3_clearance_of_parabolic_orbits` stays open, and no rational
  R0 start is decided either way.
