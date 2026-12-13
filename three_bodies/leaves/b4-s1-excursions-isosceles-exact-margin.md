# b4-s1-excursions-isosceles-exact-margin

Node **S1** of [`LEAF_B.md`](../../../LEAF_B.md), group `s1-excursions`, residual
`s1-excursions-r29`. Kind: exact algebra (computation). Program:
`b4-s1-excursions-isosceles-exact-margin.chem.py`.

Status: **proved-conditional, with a reported vacuity.** The exact certificate
(items i to v below) and the launch `J`-margin are shown for all data, and the
proposed `j_* = (kappa/a_hi)(varpi^2 - d)^2` is verified exactly, so c1-b2's
"(J_n not shown)" clause is now closed. The **non-vacuity clause is not
satisfied**: on the stated class `E < E*(L)` the third-pair distance `R` is
bounded (c1-b4 Theorem A), so for c1's section `S_0` the class contains **no
launch at all**, hence no M1 orbit. I report the vacuity rather than assert
membership. Two `sorry`s (continuation, radical-sign soundness) and two reading
joins (`J1`, `J2`) remain, so this is **not** a strict closure and it does not
close S1.

## Joins made by reading, and sources

Read for this leaf:

| Source | Status |
| --- | --- |
| [`c1-b2`](c1-b2-isosceles-exact-gap-floor-from-integrals.md) | read (all sections). Same family, Hill floor and two-sign test. This leaf re-derives its (i) to (v) in symbols, adds the `J_n` clause, and checks non-vacuity. |
| [`c1-b1`](c1-b1-isosceles-subspace-invariant-and-rational.md) | read (header, sections 6, 7, 8). Prop 6.1 (floor) and Prop 6.3 (diameter bound). |
| [`c1-b4`](c1-b4-isosceles-section-map-and-twist-near-escape.md) | read (sections 0 to 4). Its Theorem A (`u >= u_min > 0`, `rho <= 2 alpha/u_min`) is the confinement used in section 4. |
| [`b4-s1-excursions-isosceles-flow`](b4-s1-excursions-isosceles-flow.md) (r30) | read. Same flow and floor in symbols, with `h <= 0` kept. This leaf uses its conventions. |
| [`c1-a1`](c1-a1-launch-J-from-strict-gap-floor.md) (sections 1, 3), [`r2-g1-drift-uniform-S-star`](r2-g1-drift-uniform-S-star.md) (section 1) | read. The definition `J = \|s\|^2 - 2 kappa d + kappa d^2/a` and its factorisation. |
| [`CORE-c1-drift.md`](CORE-c1-drift.md) sections 2 (strategy B) and 4.3 to 4.5 | read. Section 4.5 is the unchecked sketch this leaf proves and then tests for vacuity. |
| Newton's law, Kepler's osculating elements, Picard-Lindelof | textbook, used without proof (named `sorry`s). No paper was opened. |

Joins that no program checks (also at the top of the program):

* **J1.** The substitution of the symmetric ansatz into `T`, `V`, `L_z` (section 1). The program checks its algebra, not Newton's law.
* **J2.** The energy split at a launch, `E = H_b + (m/kappa_c) z'^2 - 2 m M / d3` (section 3). Hand.
* **J3.** Kepler's osculating relations `q_p = a(1-e)`, `Q = a(1+e)`, `|s|^2 = kappa a(1-e^2)`, and `e < 1` for a bound pair.
* **J4.** `radical_sign` is sound for sums of rational multiples of square roots (leaves a1, a2). Not rechecked (`sorry`).
* **J5.** Global existence (continuation) once the gaps are floored (section 2e). Textbook (`sorry`).
* **J6.** No float is used anywhere. Every verdict below is an exact sign.

## 0. The claim, and the verdict

The task asks for the exact finite certificate on the isosceles family with `L != 0`, plus the
missing `J_n` clause and a non-vacuity check. In c1-b2 units (`G = 1`, equal pair masses `m`,
third mass `M`, `alpha = m/M`, pair separation `r`, spin `L = varpi`, `a_iso = m^2 + 4 m M`,
`b = L^2/m`, `q(r) = E r^2 + a_iso r - b`, `r_min` the smaller positive root of `q`):

* **(i)** the pair spin equals `L` for all time; **(ii)** `r(t) >= r_min`; **(iii)** every gap
  `>= r_min/2`, sharp; **(iv)** `r_min` is attained, so `(E, L)` cannot certify more than
  `r_min/2`; **(v)** `NOHIT(d)` on the whole `{E, L}` level iff `q(2d) < 0` and `q'(2d) > 0`.
* **Global existence.** With the gap floor, the solution is defined for all time.
* **`J_n` clause (new here).** At every launch `R = S`, the pair energy is negative,
  `H_b <= E + 2 m M / S < 0` for `S > 2 m M / |E|`, and
  `J_n = (kappa/a)(q_p - d)(Q - d) >= (kappa/a_hi)(varpi^2 - d)^2 =: j_* > 0` whenever `varpi^2 > d`.
  Here `kappa = 2 m`, `|s|^2 = kappa p = kappa a(1-e^2)`, `q_p = a(1-e)`, `Q = a(1+e)`.
* **Non-vacuity (reported, not proved).** For `E < E*(L) = -m^5/(4 L^2)` the distance
  `R` is bounded: `R <= 2 m M / u_min` with `u_min = |E| - m^5/(4 L^2) > 0`. So for `S` above
  that bound there is **no** launch, and the class contains no M1 orbit. The positive instance of
  `CORE-c1-drift` section 4.5 is VACUOUS.

## 1. The family and its integrals

Axis: the `z` axis. Body 1 at `(rho cos t, rho sin t, h)`, body 2 at `(-rho cos t, -rho sin t, h)`,
each mass `m`; body 3, mass `M`, at `(0, 0, -2 m h/M)` (centre of mass at the origin and at rest).
Put `kappa_c = 1 + 2 m/M`, `z = kappa_c h` the height of the pair above body 3, and `r = 2 rho`.
The gaps are `r` (pair) and `d3 = d13 = d23` twice, with `d3^2 = r^2/4 + z^2`, and `R := |z|` is
the third-to-pair-centre distance.

The rigid rotation by `pi` about the axis composed with the swap of bodies 1, 2 leaves the data
fixed for `m1 = m2`, so by uniqueness the motion stays in the family (c1-b1 Claim 2.1 and 2.2;
re-proved in symbols in r30). The kinetic energy, potential, and axial spin are

    T = (m/4)(r'^2 + r^2 t'^2) + (m/kappa_c) z'^2,   V = -m^2/r - 2 m M/d3,   L_z = (m/2) r^2 t'.

`L := L_z` is conserved and is the whole angular momentum, so the pair spin equals `L` exactly:
the third body's torque about the axis is zero by the symmetry. Hence the angular kinetic term is
`(m/4) r^2 t'^2 = L^2/(m r^2) = b/r^2` (`the_angular_term_is_L_squared_over_m_r_squared`).
This is **(i)**. The substitution is join **J1**.

## 2. The exact certificate

**(a) Hill quadratic.** From `2 d3 >= r` (`every_gap_is_at_least_half_the_pair_separation`) we
get `1/d3 <= 2/r`, so `V >= -(m^2 + 4 m M)/r = -a_iso/r`
(`the_potential_is_bounded_below_by_minus_a_iso_over_r`). The other terms of `T` are `>= 0`, and
the angular term is `b/r^2`. So at every time

    E = T + V >= b/r^2 - a_iso/r,   hence   q(r) = E r^2 + a_iso r - b >= 0.      (H')

The clearing is `the_hill_quadratic_is_nonnegative`.

**(b) The floor (ii).** `q(0) = -b < 0` (`b > 0` since `L != 0`). The set `{r > 0 : q(r) >= 0}`
is nonempty (it contains `r(0)`). If `E > 0`, `q` is increasing, one positive root, the set is
`[r_*, infinity)`; if `E = 0`, it is `[b/a_iso, infinity)`; if `E < 0`, `q` is concave with
`q(0) < 0`, so two real roots `0 < r_- <= r_+` and the set is `[r_-, r_+]`. In every case
`r(t) >= r_min`, the smaller positive root,
`r_min = 2 b/(a_iso + sqrt(a_iso^2 + 4 E b))` (`the_root_formula_solves_the_hill_quadratic`; the
denominator is `2E < 0` for `E < 0`, so this is the smaller root).

**(c) Gap floor (iii) and sharpness (iv).** Gaps are `r, d3, d3` with `d3 >= r/2 >= r_min/2`, so
every gap is `>= r_min/2`. Sharpness: the state `z = 0, z' = 0, r = r_min, r' = 0` has
`T = b/r_min^2`, `V = -a_iso/r_min`, `T + V = E` because `q(r_min) = 0`
(`the_turning_state_attains_the_floor`). The plane `z = 0` is invariant (`V` depends on `z^2`
only), the motion turns at `r = r_min`, and the minimum gap there is `r_min/2`. So `(E, L)`
cannot certify more than `r_min/2`; both `(E, L)` bounds are tight.

**(d) The decision test (v).** Let `D > 0`. Then `r_min > D` iff `q(D) < 0` and `q'(D) > 0`.
If `E >= 0`, `q' > 0` on `r > 0`, `q` increasing, `q(D) < 0` iff `D < r_min`. If `E < 0`, `q`
rises then falls, with vertex `a_iso/(2|E|)`, and `r_min` is at or below the vertex; `q(D) < 0`
with `q'(D) > 0` forces `D` below the vertex and below `r_min`, and conversely. Take `D = 2d`:
`q(2d) = 4 E d^2 + 2 a_iso d - b = -(b - 2 d (a_iso + 2 E d))` and `q'(2d) = a_iso + 4 E d`
(`the_two_sign_test_algebra`). Both are single signs of an element of the field of `E`; for
rational data `E` lies in a multiquadratic field, so the signs are decided exactly by
`radical_sign`. NOHIT is the strict inequality: a hit is a gap `<= d`, and at the boundary
`q(2d) = 0` the floor `r_min = 2d` gives a gap exactly `d`.

**(e) Global existence.** On the maximal interval the gaps are `>= r_min/2 > 0`, so the field is
smooth; `V >= -a_iso/r_min` bounds `T = E - V`, and `t' = L/((m/2) r^2)` is bounded by the floor,
so velocities are bounded and the solution continues to all times. This is join **J5** (`sorry`).

## 3. The launch `J`-margin (the missing clause)

Fix a launch time `t0` at which `R = |z| = S` (an outward crossing of the outer section; the
launch only enters through `R = S`). The energy splits as `E = H_b + (m/kappa_c) z'^2 - 2 m M/d3`,
where `H_b = (m/4)(r'^2 + r^2 t'^2) - m^2/r` is the pair energy (join **J2**). At the launch
`d3^2 = r^2/4 + z^2 >= z^2 = S^2`, so `1/d3 <= 1/S` and

    H_b = E - (m/kappa_c) z'^2 + 2 m M/d3 <= E + 2 m M / S  =: Ubar.

This is `the_launch_energy_bound`. It is the **negative pair-energy bound**: if `S > 2 m M/|E|`
then `Ubar < 0`, so `H_b <= Ubar < 0` and the pair is bound, `e < 1`
(`the_pair_is_bound_when_the_launch_energy_is_negative`).

Let `a` be the osculating semi-major axis of the pair's relative Kepler orbit, so `H_b = -m^2/(2a)`
for `H_b < 0`, i.e. `a = m^2/(2|H_b|)`. Since `H_b <= Ubar < 0`, `|H_b| >= |Ubar|`, so

    a <= a_hi := m^2 / (2 |Ubar|) = m^2 / (2 (|E| - 2 m M/S)).

The launch margin of `c1-a1` is `J = |s|^2 - 2 kappa d + kappa d^2/a` with `kappa = 2 m` and
`|s|^2 = kappa p = kappa a(1-e^2)`, `p = a(1-e^2)` the semi-latus rectum. Clearing `a > 0`,

    J = (kappa/a)(q_p - d)(Q - d),   q_p = a(1-e),  Q = a(1+e)

(`the_J_factorisation`). The pair spin is conserved, so `p` is fixed: `h_rel = |q x qdot| = 2L/m`
and `p = h_rel^2/kappa = 2 L^2/m^3`. A bound pair has `e < 1`, so
`q_p = p/(1+e) > p/2 = L^2/m^3`  (`the_pair_pericentre_beats_half_the_latus_rectum`); in the
normalisation `m = 1` (so `varpi = L`) this reads `q_p > varpi^2`, the task's form. Hence,
whenever `varpi^2 > d`,

    J >= (kappa/a_hi)(q_p - d)^2 >= (kappa/a_hi)(varpi^2 - d)^2 = j_* > 0

(`the_margin_factor_beats_the_spin_floor`, `the_J_margin_is_the_proposed_j_star`). This proves the
proposed form. The three ingredients are exactly the two named in the task: the **conserved spin**
(fixing `p = 2 varpi^2`, hence `q_p > varpi^2`) and the **launch axis bound** (`H_b <= Ubar < 0`,
hence `a <= a_hi`).

Three remarks. First, `j_*` as written depends on `(masses, d, E, L, S)`: `a_hi` carries `E` and `S`.
This confirms c1-b2's observation that `j_*` must see `L` (through `varpi^2 - d`) and cannot be a
function of `(masses, d, E)` alone. Second, the strict floor `q_p > varpi^2` uses only `e < 1`;
no eccentricity floor `e <= 1 - delta` is needed, so the gap c1-b2 section 6 flagged is not a
blocker for the `J`-margin (it `is` a blocker for a `q_p - d >= delta` form, which this is not).
Third, the constant `a_hi`. In c1-a1's convention (`kappa = m_i + m_j = 2m`, `a` the osculating
semi-major axis, `|s|^2 = kappa a(1-e^2)`) the sharp bound is `a_hi = m^2/(2|Ubar|)`, which is what
the algebra gives. The sketch in `CORE-c1-drift` section 4.5 writes `a_hi = 1/(|E| - 2 alpha/S)`,
which in these units is `1/|Ubar| = 2 a_hi`: that is a valid but **weaker** bound (`a <= 2 a_hi`),
so its `j_*` is half the sharp one. Either way the form `(kappa/a_hi)(varpi^2 - d)^2` holds and its
positivity is the same condition `varpi^2 > d`.

## 4. Non-vacuity: the verdict

M1 requires **infinitely many** launches: outward crossings of `R = S_0` at the fixed pair `{1,2}`.
At large `S` the pair identity is automatic (`3 r^2 < kappa_c^2 z^2`, c1-b1 section 7). So the
question is only whether `R` reaches `S_0` infinitely often. On the class `E < E*(L)` it does not
reach it even once, for c1's `S_0`:

**Confinement (c1-b4 Theorem A, re-derived).** Complete the square in `s = 1/r`:
`b s^2 - m^2 s = b (s - m^2/(2b))^2 - m^4/(4b)`, and `m^4/(4b) = m^5/(4 L^2)`. So
`H_b >= -m^5/(4 L^2)` for all time (`the_pair_energy_is_bounded_below_by_minus_m5_over_four_L2`).
Also `E = H_b + (m/kappa_c) z'^2 - 2 m M/d3 >= H_b - 2 m M/R`, so `u := H_b - E <= 2 m M/R`
(`the_third_body_distance_is_bounded_by_the_margin`). With `u >= u_min := |E| - m^5/(4 L^2) > 0`
(`E < E*` is exactly `u_min > 0`),

    R <= 2 m M / u_min.

So `R` is bounded, and for `S > 2 m M/u_min` there is no launch
(`a_confined_orbit_has_no_launch_at_a_larger_radius`). c1's `S_0` (c1-a1: `S_0 >= 12 a_hi` and
`S_0 >= (2 C_T/eps)^{1/3}`) exceeds this bound in the bulk of the class.

**Verdict.** The `J`-margin `j_*` is exact at every actual launch, but the class `E < E*(L)` that
makes `a_hi` explicit is **vacuous for M1**: at most a thin band
`m^5/(4 L^2) < |E| <= m^5/(4 L^2) + 2 m M/S_0` can have a launch at `R = S_0`, and even there M1
needs the pair excitation `H_b - E*` to stay small at infinitely many launches — a trapping
statement (this is exactly `CORE-c1-drift` section 4.5's own caveat, and section 6's proposed
`c1-b7`). I do **not** assert membership; I report the vacuity.

This is the honest state: the isosceles certificate is complete and exact, and its only
non-trivial positive class in the integrals-only regime is empty of M1 orbits. A non-vacuous
instance must come from regime B (`E > E*`), where launches exist but the integrals give no
uniform floor and the pair may be unbound at launch — a genuinely open case.

## 5. An exact instance

c1-b2 section 8: `m = 1`, `M = 2` (`alpha = 1/2`), `L = 1`, `a_iso = 9`, `b = 1`,
`E = 5/32 - (1/8) sqrt 8 - (4/3) sqrt 3` (in `Q(sqrt 2, sqrt 3)`). Every sign is exact:

| `d` | sign `q(2d)` | sign `q'(2d)` | NOHIT for all time on the whole level |
| --- | --- | --- | --- |
| `1/100` | `-1` | `+1` | yes |
| `1/40` | `-1` | `+1` | yes |
| `1/20` | `-1` | `+1` | yes |
| `1/10` | `+1` | `+1` | no |
| `1/5` | `+1` | `+1` | no |

Vacuity, exact (`the_instance_reports_vacuity`): `radical_sign` gives `E + 1/4 < 0`,
`E + 5/2 < 0`, `E + 11/4 > 0`, so `|E|` lies in `(5/2, 11/4)`; then
`u_min = |E| - 1/4` lies in `(9/4, 5/2)` and `R <= 2 m M/u_min = 4/u_min < 16/9`. So this start has
**no** launch at any `S >= 16/9`, in particular none at any c1 section. The formula
`j_* = (kappa/a_hi)(varpi^2 - d)^2` is positive as algebra
(`the_proposed_j_star_is_positive_on_the_instance`), but there is no launch to apply it to. This
is the vacuity in one exact example.

## 6. What remains

1. **Continuation** (section 2e) and **radical-sign soundness** (`J4`): two named `sorry`s.
2. **Non-vacuity for M1.** The open case: a regime-B isosceles start with infinitely many
   launches at `S_0` and `H_b < 0` at each. `CORE-c1-drift` section 6 (`c1-b7`) proposes a
   nearby-circular trap; nothing here shows it exists.
3. **Unequal inner masses and `L = 0`.** Out of this class; the certificate says nothing.
4. The far-gap and pair-identity corrections (`s1-far-gaps-and-pair-identity`: the true direction
   is `d <= a`, not `d <= 2a`) and the re-entry loss `S^{-3/2}` (`m1o-reentry-same-pair-gap-floor`)
   are other S1 leaves; only the pair identity is used here (at large `S`).

## 7. Checks

    uv run chemlean three_bodies/leaves/b4-s1-excursions-isosceles-exact-margin.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-isosceles-exact-margin.chem.py

The first reports 21 theorems, resting 2 on `sorry` and 14 on the stated `given` hypotheses, and
prints the table above. The second lists `continuation_once_the_gaps_are_floored` and
`radical_sign_is_sound_for_the_exact_signs`. No float is used; every verdict is an exact sign of
an element of a multiquadratic field.
