# b4-m2-transfers-a6-b2-gatefree-margin: the gate-free turn margin for any innermost pair

Group **m2-transfers** (M2, changes of the nearest pair), residual id **m2-transfers-r10** ("B2
margins"). Serves node M2 and the mechanical-sandwich strategy. Program:
[b4-m2-transfers-a6-b2-gatefree-margin.chem.py](b4-m2-transfers-a6-b2-gatefree-margin.chem.py)
(27 theorems; `--sorries` lists nothing).

**Status: proved**, up to the hand joins J1 to J6 below. **No `sorry`.** Every algebraic step is
checked for all masses and every pair. The two sides of (1) are assembled by three checked
theorems (section 6), so the final theorem is not a bare conjunction of unconnected pieces: it
contains the combination `u_P = Phi - K`, `Phi <= c_k/(R - b0)`, `K >= 0` giving the upper side,
and the combination giving the lower side, each as its own theorem (`K >= 0` included).

**Provenance note.** An earlier draft of this leaf is described in notes as having rested on two
step-level `sorry`s (`the_radial_second_derivative_at_a_turn`,
`the_innermost_pair_is_locally_constant_above_three_b0`). No earlier version of this file survives
in the repository (the `leaves/` directory is untracked), so that history cannot be verified from
the tree and is recorded here as workflow history only. What is verifiable is the current program:
it has no `sorry`, the radial identity is a checked theorem, and J8 is not used. The claim is
unchanged: the same two-sided bound (1) and the same limit, with the pair-dependence of `c_k` made
explicit (section 2).

## 0. What this revision changes

Notes describe an earlier draft of this leaf that rested on two named `sorry`s
(`the_radial_second_derivative_at_a_turn`, `the_innermost_pair_is_locally_constant_above_three_b0`).
No earlier version of the file survives in the repository, so that history is not verified here;
it is workflow history. The current program carries neither as a `sorry`:

1. **Mechanises the turn calculus.** `change` is chemlean's chain rule. The program carries
   `R`, `R'` and `R''` as the *computed* derivatives of `sqrt(Q.Q)` and checks, for all values of
   the unknowns, the radial identity
   `R R'' == |Q'|^2 - R'^2 + Q.Q''` (`the_radial_identity_from_the_chain_rule`), the turn step
   `R' = 0, R'' <= 0 => |Q'|^2 <= -Q.Q''` (`the_turn_gives_a_bound_on_the_outer_speed`), the first
   chain rule `R' = 0 => Q.Q' = 0` (`at_a_turn_the_radial_velocity_vanishes`), and the angular
   form `Q.Q' = 0 => |Q x Q'|^2 = |Q|^2 |Q'|^2`. The real-analysis step is gone as a `sorry`.
2. **Removes J8.** The pointwise bound at a turn uses no neighbourhood and no continuity of the
   gap functions. Section 7.
3. **Mechanises the geometry.** Cauchy-Schwarz and the triangle inequality behind the force-dot
   bound are sums of squares and one rational inequality
   (`the_cauchy_schwarz_bound_is_a_sum_of_squares`,
   `the_force_component_is_at_most_the_radius_over_the_squared_distance`,
   `the_force_component_bound_divides_by_the_cube_of_the_distance`).
4. **Mechanises the assembly.** The upper and lower sides of (1) are no longer hand combinations
   made inside the final theorem: `K >= 0`
   (`the_outer_kinetic_energy_is_nonnegative`), the upper side
   (`the_upper_bound_is_the_interaction_minus_a_nonnegative_kinetic_energy`), and the lower side
   (`the_uniform_lower_bound_combines_the_interaction_and_the_kinetic_bound`) are checked
   theorems. Section 6.

## 1. Statement

`G = 1`, centre of mass at rest, energy `E = -W < 0`. Put

    Sig = m1 m2 + m1 m3 + m2 m3,   b0 = Sig / W.

Fix a pair `P = {i, j}` and let `k` be the third body. Put

    mu = m_i + m_j,   M = mu + m_k,   nu = mu m_k / M,   c_k = m_k mu = m_k (M - m_k),
    q = x_j - x_i,   Q = x_k - (m_i x_i + m_j x_j)/mu,   R = |Q|,
    mr = m_i m_j / mu,   E_P = (mr/2)|q'|^2 - m_i m_j/|q|,   u_P = E_P - E.

A **turn of P** is a regular time at which `P` is the innermost pair, `R' = 0`, `R'' <= 0`, and
`R > S >= 6 b0`; here `R = |Q|` and the primes are the derivatives of the trajectory (section 5).

**Lemma.** At every turn of `P`,

    (2/21) c_k / R  <=  u_P  <=  c_k / (R - b0).                                  (1)

There is a constant `Lam`, depending only on the masses, `W` and `|L|`, with

    c_k - (c_k b0 + Lam^2/(2 nu)) / R  <=  u_P R  <=  c_k + 2 c_k b0 / R.          (2)

Hence `u_P R -> c_k` along turns of `P` with `R -> infinity`. No gate and no history of switches
is used.

## 2. Sources, and whether they were read

| Source | Status |
| --- | --- |
| `three_bodies/leaves/c5-s2tail-B2-turn-margin-for-any-innermost-pair.md` / `.chem.py` | read in full. The algebra is re-derived here, not quoted. Its three `sorry`s (J2, J5, J8) are the model; J5 is mechanised and J2 is now mechanised too. |
| `three_bodies/leaves/c5-s2tail-B1-gap-bound-from-energy.md` / `.chem.py` | read in full. The gap bound `gmin <= b0` is re-derived (section 3, Step 1). |
| `three_bodies/leaves/b4-m2-transfers-uniform-turn-sandwich.md` / `.chem.py` | read in full. Its A1 kinetic identity and A2 acceleration algebra are the model for the checked J5/J2 algebra. |
| `three_bodies/leaves/b4-m2-transfers-a2-pairchange-sandwich.md` / `.chem.py` | read in full. Its convention of entering hand-proved calculus as explicit `given`s, rather than a `sorry`, is the model. The earlier-draft `sorry`s named above are workflow history, not read from this file. |
| `src/chemlean/prover.py`, `Unknown.change` | read. This is the chain rule the program uses; it is chemlean's own, not a leaf assumption. `docs/specs/every-case.md` (the `change` row) and `docs/specs/certificates.md` (the certificate atoms and rules) read to confirm there is no other derivative rule. |
| `three_bodies/leaves/CORE-c5-s2tail.md` | read. Its B2 verdict is the audit this leaf answers. |
| `README.md`, `LEAF_B.md`, `CONTINUE.md`, `B-NONH-AUDIT.md` | read. |
| `r2-g3-s2-caseII-restated-trichotomy.md` | **not re-read**; the task names it as the source of the form. Nothing here rests on it. |
| Note 107 (handover gate), note 41, note 108 | **quoted, not read.** The lemma uses no gate and no switch history, so nothing rests on them. |
| Any outside paper | **none used or read.** |

## 3. Joins that no program checks

The program checks every algebraic and differential step. The joins below are the standing physical
model and standard identifications; each is hand-shown, and none is `sorry`.

* **J1 (Newtonian model).** The three bodies solve Newton's law with `G = 1`: positions are `C^2`
  in `t`, velocities are their derivatives, accelerations are `m_a x_a'' = sum_b F_ab`. This is the
  standing model of the whole tree, not a step of this leaf. The program takes the far-body
  acceleration `Q'' = -(M/mu)(m_i F_1 + m_j F_2)` through the algebra of `the_far_body_acceleration_in_jacobi_coordinates`.
* **J2 (a turn is a smooth two-sided apocentre).** `Q_P(t)` is `C^2` and `Q_P != 0` at the turn, so
  `R_P = |Q_P|` is `C^2` there and its first two derivatives are the ordinary ones; an interior
  local maximum of `R_P` has `R_P' = 0` and `R_P'' <= 0`. Section 7. (Standard calculus on a curve
  of class `C^2`.)
* **J3 (centre-of-mass frame).** `E` and `E_P` are the centre-of-mass-frame energies and the
  centre of mass is at rest, giving `T = (mr/2)|q'|^2 + (nu/2)|Q'|^2`. Standard Jacobi.
* **J4 (components).** The one-component identities of section 4 are summed over the three
  Cartesian components; the angular identity is checked in the plane and holds componentwise.
* **J5 (triangle).** `|L_o| <= |L| + |L_p|` and `|(z.v)| <= |z||v|`. Standard.
* **J6 (limit).** `|u_P R - c_k| <= max(c_k b0 + Lam^2/(2 nu), 2 c_k b0)/R -> 0` along turns with
  `R -> infinity`, from (2).

The assembly of (1) from its ingredients is not a join: `K >= 0` and the upper and lower
combinations are checked theorems (section 6).

## 4. J5: the Jacobi split (written out, and mechanised)

**Kinetic (checked, `the_kinetic_energy_splits_in_jacobi_variables`).** With `V` the centre-of-mass
velocity, the one-component identity

    M mu (m_i v_i^2 + m_j v_j^2 + m_k v_k^2)
      = mu (m_i v_i + m_j v_j + m_k v_k)^2 + m_i m_j M (v_j - v_i)^2
        + m_k (mu v_k - m_i v_i - m_j v_j)^2

is a polynomial identity. Dividing by `M mu` and summing over components,

    T = (M/2)|V|^2 + (mr/2)|q'|^2 + (nu/2)|Q'|^2.

With `V = 0` (J3), `T = (mr/2)|q'|^2 + (nu/2)|Q'|^2`.

**Energy split (checked, `the_energy_split_in_jacobi_variables`).** `U = m_i m_j/|q| + Phi`, so
`E = E_P + K - Phi` with `K := (nu/2)|Q'|^2`, hence

    u_P = E_P - E = Phi - K.                                                      (3)

**Angular momentum (checked, `the_angular_momentum_splits_in_the_plane`).** With the centre of mass
at rest, the total angular momentum equals `mr (q x q') + nu (Q x Q')`; writing `L_p = mr (q x q')`
and `L_o = nu (Q x Q')`, `L = L_p + L_o`. The plane identity is checked; the spatial statement is
J4.

## 5. The radial identity, mechanised by chemlean's own chain rule

chemlean's `change(formula, [(x, v), ...])` is the chain rule: it returns the rate of a formula when
each named quantity changes at the given rate, and a root changes by its square over twice the root.
So the time derivatives of `R = |Q| = sqrt(Q1^2 + Q2^2 + Q3^2)` are *computed*, not assumed.

With `Q' = V`, `Q'' = A`, and `R = (Q1^2 + Q2^2 + Q3^2).square_root()` (needs `Q != 0`, i.e.
`R > 0`), the program sets `Rdot = change(R, [(Q_i, V_i)])` and
`Rddot = change(Rdot, [(Q_i, V_i), (V_i, A_i)])`, and shows (checked, sum of squares)

    R Rddot - ( |V|^2 - Rdot^2 + Q.A ) == 0,        i.e.   R R'' = |Q'|^2 - R'^2 + Q.Q''.   (rad)

This is `the_radial_identity_from_the_chain_rule`. The hand treatment is now only the identification
J2: that the actual trajectory's `R''` is this computed `Rddot`. The identity (rad) is the step a
draft of this leaf recorded as a hand step named `the_radial_second_derivative_at_a_turn`; no such
earlier file survives in the tree, so the name is quoted as workflow history, not as a repository
source. The identity itself is now a theorem of the program.

The first derivative is the same rule: `change(R, [(Q_i, V_i)]) = (Q.V)/R`, so at a turn

    R' = 0  <=>  Q.Q' = 0.                                                        (first)

Both directions are the checked algebra of `at_a_turn_the_radial_velocity_vanishes`.

## 6. The turn step and the two sides of (1)

**The turn step (checked, `the_turn_gives_a_bound_on_the_outer_speed`).** At a turn `R' = 0` and `R'' <= 0`. By (rad), with `R > 0`,

    |Q'|^2 + Q.Q'' = R R'' <= 0,      so       |Q'|^2 <= -Q.Q''.                     (turnstep)

This is mechanised: the program computes `Rdot` and `Rddot` by `change`, takes `Rdot = 0` and
`Rddot <= 0` as the only `given`, and shows `q2 <= mq` for `q2 = |Q'|^2`, `mq = -Q.Q''`
(`the_turn_gives_a_bound_on_the_outer_speed`). The earlier leaf named this a `sorry`.

**Far-body geometry (checked, Steps 1 to 3).**

*Step 1 (checked, `the_innermost_gap_is_at_most_the_energy_scale`).* `K >= 0` and `E = K - U = -W`
give `U >= W`, with `U = sum m_a m_b / r_ab`. Every gap is at least the smallest gap `g > 0`, so
`U <= Sig/g`, hence `g <= Sig/W = b0`. This holds at every regular time and needs no gate.

*Step 2 (checked, `beyond_three_b0_...`).* With `a_i = m_i/mu`, `a_j = m_j/mu` in `(0, 1]`,
`x_k - x_i = Q + a_j q` and `x_k - x_j = Q - a_i q`, so by the triangle inequality
`R - a_j g <= r_ik <= R + a_j g` and `R - a_i g <= r_jk <= R + a_i g` (mechanised, `the_triangle_puts_the_outer_gaps_within_the_gap_of_the_jacobi_radius`). If
`R > 3 b0` and `g <= b0` then `r_ik, r_jk >= R - b0 > 2 b0 > b0 >= g`: `P` is the unique innermost
pair.

*Step 3 (checked, `the_interaction_is_between_two_bounds`).* With `Phi = m_k (m_i/r_ik + m_j/r_jk)`
and `r_ik, r_jk` in `[R - b0, R + b0]`,

    c_k/(R + b0) <= Phi <= c_k/(R - b0),   c_k = m_k mu.                           (4)

**Force-dot bound (checked, `the_force_dot_bound_on_the_outer_acceleration`).** `Q'' = -(M/mu)(m_i F_1 + m_j F_2)` with
`F_1 = F(Q + a_j q)`, `F_2 = F(Q - a_i q)`, `F(x) = x/|x|^3` (`the_far_body_acceleration_in_jacobi_coordinates`). For `x = Q + a_j q`,
`|x| = r_ik >= R - b0`, and `F(x).Q <= |x||Q|/|x|^3 = R/|x|^2 <= R/(R - b0)^2`; the same for `F_2`.
The bound `F(x).Q <= R/(R - b0)^2` is mechanised: `x.Q <= |x||Q|` is the sum of squares of `the_cauchy_schwarz_bound_is_a_sum_of_squares`,
and `(R - b0)^2 <= |x|^2` is the rational step of `the_force_component_is_at_most_the_radius_over_the_squared_distance`
and `the_force_component_bound_divides_by_the_cube_of_the_distance`. Summing the two components,
with `mq = -Q.Q''`,

    mq (R - b0)^2 <= M R.                                                          (5)

**Upper bound of (1).** `K >= 0` and (3) give `u_P = Phi - K <= Phi <= c_k/(R - b0)`. This side
uses no turn condition: it holds at *every* time with `P` innermost and `R > 3 b0`. The two
combination steps are checked: `K >= 0` is `the_outer_kinetic_energy_is_nonnegative`
(`K = nu |Q'|^2/2`, `nu > 0`, `|Q'|^2 >= 0`), and the combination is
`the_upper_bound_is_the_interaction_minus_a_nonnegative_kinetic_energy` (`u = Phi - K`,
`Phi <= c/(R - b)`, `K >= 0` give `u <= c/(R - b)`).

**Lower bound of (1).** (turnstep) and (5) give `|Q'|^2 <= M R/(R - b0)^2`. With
`K = nu |Q'|^2/2` and `nu M = mu m_k = c_k` (`at_a_turn_the_outer_kinetic_energy_is_at_most_c_k_R_over_two_R_minus_b0_squared`),

    K <= c_k R / (2 (R - b0)^2).                                                   (6)

Then (3) and (4) give `u_P >= c_k/(R + b0) - c_k R/(2 (R - b0)^2)`. For `R >= 6 b0`, with
`x = b0/R <= 1/6`, the bracket `1/(1+x) - 1/(2(1-x)^2)` is decreasing in `x` and at least `24/175 >
2/21` (checked, `the_margin_at_a_turn_is_positive_from_six_b0`), so

    u_P >= (2/21) c_k / R > 0.                                                     (7)

The whole lower side is one checked theorem,
`the_uniform_lower_bound_combines_the_interaction_and_the_kinetic_bound`: from `u_P = Phi - K`,
`Phi (R + b0) >= c_k`, `2 K (R - b0)^2 <= c_k R`, and `R >= 6 b0 > 0`, it proves
`u_P >= (2/21) c_k/R > 0` directly. So the assembly of (7) from (4) and (6) is machine-checked, not
a hand step of the final theorem. This proves (1), and `u_P > 0` at every turn. Its *lower* side is
the only place the second derivative is used.

## 7. Why J8 is not needed

The earlier leaf called J8: "if `R_P > 3 b0` and `gap_P <= b0`, then `P` is the unique innermost pair
in a neighbourhood of `t0` and `R = R_P` is smooth there." Two points.

**(a) Smoothness is automatic.** `Q_P = x_k - (m_i x_i + m_j x_j)/mu` is a linear combination of
`C^2` functions of `t` (J1), so it is `C^2`. At a turn `R = R_P = |Q_P| >= 6 b0 > 0`, so `|Q_P|` is
`C^2` in a neighbourhood of `t0` *because `Q_P != 0` there*, and its two derivatives are the
ordinary ones. This needs no continuity of the gap functions and no uniqueness of the pair in a
neighbourhood. The chain rule of section 5 applies directly to this `R`.

**(b) The claim is pointwise.** Every step of sections 5 and 6 is evaluated at the single time `t0`:
the energy bound `g <= b0`, the far-body geometry, the interaction bounds, the identity (rad), the
turn step, the force bound, the kinetic bound, and (1) itself. `P` is innermost *at `t0`* by the
hypothesis; the proof never asks whether `P` is innermost nearby, and never needs `R(t)` to be
continuous across a change of pair. So the local-constancy conclusion of J8 is not consumed.

`J8` did appear in the earlier version's trichotomy remark (a global `R(t)` that is continuous
across pair changes). That remark is not part of this lemma, and it is not used here; the sibling
[b4-m2-transfers-b3-trichotomy](b4-m2-transfers-b3-trichotomy.md) carries its own local-constancy
step (`J3`) for that purpose. This leaf supplies only the pointwise margin the pair-change sandwich
and the trichotomy consume.

## 8. The angular refinement and the sharp form (2)

**Pair angular momentum with no gap floor (checked).** The pair energy is
`E_P = (mr/2)|q'|^2 - m_i m_j/g`, `g = |q| <= b0`. Since `u_P = E_P + W`,
`mr|q'|^2/2 = (u_P - W) + m_i m_j/g`. Multiplying by `g` and using `u_P >= 0`, `W > 0`, `g <= b0`,

    mr |q x q'|^2 <= mr g^2 |q'|^2 <= 2 u_P b0^2 + 2 m_i m_j b0,
    hence with (1), u_P <= c_k/(5 b0):   |L_p| <= lp(P) := sqrt(2 mr b0 (c_k/5 + m_i m_j)).

The Lagrange identity (`the_cross_product_is_bounded_by_the_gap_times_the_speed`) gives
`|q x q'|^2 <= g^2 |q'|^2`. No lower bound `d` on the gaps and no bound on the pair speed is used.
This is the correction c5-B2 makes to the earlier pair-angular-momentum bound.

**`Lam` (checked).** `L_o = L - L_p`, so `|L_o| <= |L| + lp(P)` (J5). Take
`Lam = |L| + max over the three pairs of lp(P)`, which depends only on the masses, `W` and `|L|`.

**Angular kinetic bound (checked).** The angular form (`at_a_turn_the_cross_product_squares_to_the_radius_squared_times_the_speed`) is `Q.Q' = 0 => |Q x Q'|^2 =
|Q|^2 |Q'|^2`; it rests on the *first* chain rule (first), not the second. At a turn
`|Q x Q'| = R |Q'|`, so `K = nu |Q'|^2/2 = L_o^2/(2 nu R^2) <= Lam^2/(2 nu R^2)`.

**Sharp form (checked, `u_times_R_is_trapped_around_c_k`).** With `u_P = Phi - K`, (4) and the
angular kinetic bound give, for `R >= 2 b0`,

    c_k - (c_k b0 + Lam^2/(2 nu))/R <= u_P R <= c_k + 2 c_k b0/R.                  (2)

Both ends tend to `c_k`, so `u_P R -> c_k` along turns of `P` with `R -> infinity` (J6).

**How much calculus each form uses.** The *upper* sides of (1) and (2) use no chain rule at all.
The *lower* side of (2) uses only the **first** chain rule (first): `R' = 0` becomes `Q.Q' = 0`,
then the Lagrange identity. The *lower* side of (1) — the uniform `(2/21)` constant — uses the
**second** chain rule (rad), through (turnstep); this is exactly the step that produces a constant
free of `|L|`. Both chain rules are now mechanised (section 5).

## 9. What the lemma does and does not give

* It gives the pointwise two-sided `1/R` law for whichever pair is innermost, on every level, gated
  or not, and the limit `u_P R -> c_k` for a fixed pair. This is the input the pair-change sandwich
  (A2) and the trichotomy (B3) consume.
* It does **not** give a common margin: `u_P` tends to `0` as `R` grows. A common margin needs
  `sup R` over the turns to be finite, which is node M2's open core and is not addressed here.
* It says nothing about turns with `R <= 6 b0` (the compact phase).
* It does not exclude kind O (`R -> infinity` along turns). The static bounds are consistent with
  it. It never calls H proved.
* `b0 = Sig/W` may exceed the note-107 gate width; the lemma uses `b0` and no gate.

## 10. Check against the existing leaves

* `c5-s2tail-B2` states the same bound with the same three joins. This leaf re-derives it, mechanises
  the algebraic content of J5 **and** the calculus of its J2 (via `change`), and removes its J8. Its
  `--sorries` has three entries; this program has none. The statement is unchanged.
* `b4-m2-transfers-uniform-turn-sandwich` covers r10 too (its section 7). Its two calculus `sorry`s
  (Taylor remainder, mean-value inequality) are a *different* pair of facts (the sharp tide/push
  bounds); this leaf does not use them. Its J-rad is mechanised here.
* `b4-m2-transfers-a2-pairchange-sandwich` is the model for putting hand calculus in `given`s; this
  leaf goes further and mechanises the calculus itself.

## 11. Checks

~~~sh
uv run chemlean three_bodies/leaves/b4-m2-transfers-a6-b2-gatefree-margin.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-a6-b2-gatefree-margin.chem.py
uv run ruff check three_bodies/leaves/b4-m2-transfers-a6-b2-gatefree-margin.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-a6-b2-gatefree-margin.chem.py
~~~

Results:

    ok (27 theorems; resting 24 on assumptions)
    ok (27 theorems; resting 24 on assumptions)      # --sorries lists nothing
    All checks passed!
    1 file already formatted

No float is used in any claim; there is no float run. `strict_closed = false`: no independent
second agent has run the soundness check the closure rule requires.
