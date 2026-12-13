# h4-k4-cnew-row4-v-completion

Round 4 leaf, serves core k4-cnew. Kind: computation. Third pass (second escalation). Program:
[h4-k4-cnew-row4-v-completion.chem.py](h4-k4-cnew-row4-v-completion.chem.py).
`uv run chemlean` on it says "not finished (24 theorems; resting 4 on sorry, 11 on assumptions)".
`--sorries` lists exactly `J_integrand`, `J_drift`, `J_rows`, `J_old`, and nothing else. Every
algebra theorem the program states is `True`; the 11 "assumptions" are the `with given(...)` case
proofs of the order-arithmetic and scale-factor theorems.

## Verdict

**proved-conditional. The coefficient of `p^5 v` in `D0 C*` is `Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1`,
and it is not zero. The three sources reinforce, they do not cancel.** This pass reaches the
coefficient by a **third route** and isolates the whole computation to **one scalar**: it proves the
formal-power-series reduction

    if D0 C* = p^4 Q(kappa) + p^5 R(kappa) + O(p^6) with kappa = 1 + p v/sigma,
    then the coefficient of p^5 v is exactly Q'(1)/sigma, and R contributes nothing at p^5 v,

and then computes the single scalar `Q'(1) = nu (3X/8 - 1/4) Y1`. This is sharper than the two
earlier routes (the `(kappa - 1)`-coefficient of a written `P(kappa)`; the `c`-derivative of `P`):
it separates *what the `p^4` coefficient is* (the one join) from *how the `p^5 v` coefficient follows
from it* (checked algebra), and it shows the `p^5` level cannot reach `p^5 v`.

What is new against the previous (second) pass:

1. **The reduction is proved, not assumed.** The second pass wrote `D0 C = p^4 P(kappa) + O(p^5)` and
   read off `dP/dkappa`. Here the organising identity `the_p5_v_coefficient_is_the_kappa_derivative_of_the_p4_coefficient`
   is a checked polynomial identity: with `D0 C* = p^4 Q(kappa) + p^5 R(kappa)`, `kappa = 1 + p v/sigma`,
   `D0 C*` expands to `q0 p^4 + (q1/sigma) p^5 v + ...`, so the `p^5 v` coefficient is `Q'(1)/sigma`
   and the `p^5` level `R` enters only at `p^6 v`. The coefficient therefore depends on `Q` and on
   nothing else at the `p^5 v` order.
2. **The completeness join is stated as a single scalar.** Everything reduces to `Q(kappa)` — the `p^4`
   coefficient as a function of the frame factor — being the computed polynomial. That is exactly the
   `p^4` row with its `v`-dependence (join `J_rows`), and it is *equivalent* to the `H` row and hence to
   the first-order averaging bridge of note 183 (1) (Lemma 6 of
   [cstar-section-increment](h4-k4-cnew-cstar-section-increment.md)). So the coefficient `Theta` is pinned
   **exactly** modulo that one bridge, and no separate "cancellation" question remains: a source that
   cancelled `Theta` would have to change the `kappa`-dependence of `Q`, and that dependence is
   exhausted by `Omega` (linear in `c`) and the `F, G` frame terms (J-integrand). Pinning
   `Q(1) = 5 nu X Y1/16` alone does **not** exclude a source vanishing at `kappa = 1`; the exhaustion
   of the `p^4` `kappa`-sources is what does.
3. **The task-named non-frame sources are each checked to a precise order.** The `l^2` and the
   `H`-scale-factor `v`-parts are `O(p^3) v` (`the_l2_v_part_is_p3`,
   `the_H_v_dependence_makes_the_scale_factor_v_part_p3`), giving `O(p^7) v` in `D0 C`, below `p^5 v`;
   `Omega^2` is `O(p^8)` (`the_Omega_squared_is_below_p5v`); the scale-factor within-circuit variation
   has zero mean (`the_scale_factor_variation_has_zero_mean`); and the **second-order averaging** share
   is `Gamma p^6`, a *different power* from `p^5`, so it cannot enter the `p^5 v` coefficient
   (`the_second_order_averaging_share_is_at_a_different_power`). This is the accurate disposition of the
   source the task names besides the frame factor.
4. **The boundary term and the two `O0` sources are exhibited together.** `mean F = (3/8)(1 - kappa) Y1`
   (`the_mean_F_is_the_boundary_source`); the explicit-`Omega` source is `-2 nu A = +3 nu X Y1/16`, the
   frame-drift source is `-(2 nu/3) C = +3 nu X Y1/16` (same value, they reinforce), the boundary is
   `-(nu/4) Y1` (`the_three_derivative_sources`).
5. **The integration-by-parts primitives are checked** (`the_primitives_of_the_integration_by_parts`):
   `d/dtheta[(1 - x^3)/3] = x^2 y`, `d/dtheta[y^3/3] = x y^2`, so the drift source and its boundary term
   are the note 183 section 3 forms, not a reading.

Nothing is weakened: I do not assume the convenient uniformity; I compute the coefficient and report
that it is nonzero. Strict closure is **not** reached, because the four joins below are read, not
derived, and no second agent has checked this leaf.

## Sources, with read status

- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read in full this session.** The
  normal form (1); the frame `k, m, c, l, f, g, i`; `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`,
  `v = (C - sigma p)/p^2`; the section `theta = 0`; `D_0` the increment between sections divided by
  `Delta = 2 pi a_0 p^3`; the frame rate `Omega = -2 a_0 p^3 c W x^2 + O(p^6)`, `O_0 = -3 W x^2/4`;
  the rows (2); the explicit `F, G` of section 3; the term (3) and its integration by parts; (4); the
  three means of section 4; `Lambda` and (5).
- [h332-section-rates](h332-section-rates.md), sections 1 to 7. **Read.** The exact integrand (3.1)
  `dC/dtheta = Lambda W x y`, `Lambda = -2 a0 p^3 eta^3 a^2 l^2 (1 + C/(rho H))/(1 - Omega)`; the
  identities (I1) to (I4); the fact that no bound on `v` is used in the coarse rates. Its own joins are
  J1 to J5.
- [r3-k4-cnew-rows](r3-k4-cnew-rows.md), sections 1 to 8. **Read.** Its section 7 is the object of this
  leaf; the program re-derives its coefficient by the reduction route.
- [r2-g5-source-ledger](r2-g5-source-ledger.md), sections 1 to 6. **Read.** The exhaustion (join K2),
  the tilt order (section 4), and the refutation S7b / R1.
- [r2-g5-xy-drift-remainder](r2-g5-xy-drift-remainder.md), sections 1 to 8. **Read in full.** The exact
  drift (section 3); `F_c - F_0 = O(c^2)` (section 4); `Omega = nu p^4 O0 + O(p^5)` with the visible
  `p^5` term `-2 a0 v p^5 W x^2` and the remainder `tau_rest + c g.dm` (section 5); the theorem
  `d(X,Y1)/dtheta = nu p^4(F,G) + E` and its decomposition (section 7). Its `B1` to `B5`, `S1` to `S3`
  are **quoted**, not re-derived.
- [r2-g5-second-order-averaging](r2-g5-second-order-averaging.md), sections 3 to 5. **Read.** The
  weight-12 term's share in `D0 C` is at most `Gamma p^6 + O(p^9)`.
- [h4-k4-cnew-exhaustive-circuit-rows](h4-k4-cnew-exhaustive-circuit-rows.md). **Read.** The
  independent "one exhaustion" statement of the same coefficient `Theta`, reached from the same
  integrand; it agrees.
- [h4-k4-cnew-map-circuit-rows](h4-k4-cnew-map-circuit-rows.md), section 4. **Read.** The section-map
  route to the same `p v Theta` coefficient; it agrees.
- [h4-k4-cnew-cstar-rows34](h4-k4-cnew-cstar-rows34.md), sections 3, 4, 9. **Read.** Rows 3 and 4 for
  `C*`; the residue ledger; `J_row3`.
- [r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md), [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md),
  [r3-k4-cnew-definition](r3-k4-cnew-definition.md). **Read** for Part A/B, the section-shift formula
  (5.1), and the naming `C*`/`C_new`.
- No outside paper is used. No float run is used.

Joins that no program checks:

- **J-integrand.** That `D0 C*` is the circle mean of note 183 section 3 (h332 (3.1)) along the true
  flow in the coordinates of (1), so that the only `c`-dependence of the `p^4` coefficient is through
  `Omega`, the drift's frame terms, and the scale factors. Named `sorry` `J_integrand`.
- **J-drift.** That `d(X,Y1)/dtheta = nu p^4(F,G) + E` with `F, G` the note 183 section 3 polynomials
  (frame terms `kappa O0 Y1`, `-kappa O0 X`) and the drift remainder `E`'s `v`-part `O(p^6) v`.
  Named `sorry` `J_drift`.
- **J-rows.** That `D0 C* = p^4 Q(kappa) + p^5 R(kappa) + O(p^6)` on `B(d, V)`, equivalently
  `p^4 [Q(kappa) + p R(kappa) + O(p^2)]`: the `p^4` coefficient is `Q(kappa)` and the `p^5` level is
  `R(kappa)`. The `R` term enters `p^5 v` only at `p^6 v` (section 1) and so is not needed at that
  order. Named `sorry` `J_rows`.
- **J-old.** The section-shift formula and `R1`, for `v_old`. Named `sorry` `J_old`.
- **J-scale-mean.** The scale-factor within-circuit variation has zero mean. **Checked** by the program
  for a general degree-4 polynomial (`the_scale_factor_variation_has_zero_mean`); the reading that the
  correction is proportional to the primitive of `W x y` is note 183 section 3.

## 1. The exact integrand and the organising reduction

From note 183 section 3, in the coordinates of (1), the row is the circle mean

    D0 C* = mean_theta [ I(theta) ],   I = -2 W x y (1 + C/(rho H)) a^2 l^2 (p^2 Q)^(-3/2) / (1 - Omega),

with `W = 1 + X x + Y_1 y`, `x = cos theta`, `y = sin theta`, and, to the order needed,
`Omega = -2 a_0 p^3 c W x^2 + O(p^6) = kappa nu p^4 O_0 + O(p^5)`, `kappa = c/(sigma p)`,
`O_0 = -3 W x^2/4` (`2 a_0 sigma = 3 nu/4`). This is h332 (3.1) [join J-integrand].

**The reduction.** Write the `p^4` coefficient of `D0 C*` as a function of `kappa`: `Q(kappa)`, and the
`p^5` coefficient as `R(kappa)`. Since `c = sigma p + p^2 v + O(p^3)`, `kappa - 1 = p v/sigma + O(p^2)`,
and

    D0 C* = p^4 Q(kappa) + p^5 R(kappa) + O(p^6).

Substituting `kappa = 1 + p v/sigma` and keeping only terms at `p^5 v` (theorem
`the_p5_v_coefficient_is_the_kappa_derivative_of_the_p4_coefficient`):

    p^4 Q(1 + p v/sigma) = p^4 Q(1) + p^5 (v/sigma) Q'(1) + p^6 (v^2/sigma^2) Q''(1)/2 + ...,
    p^5 R(1 + p v/sigma) = p^5 R(1) + p^6 (v/sigma) R'(1) + ... .

So the coefficient of `p^5 v` is `Q'(1)/sigma`; the `p^5` level `R` and the `O(p^6)` remainder enter only
at `p^6 v` and higher. **The whole computation is the one scalar `Q'(1)`.**

## 2. The `p^4` coefficient `Q(kappa)` and its derivative

The `p^4` coefficient has two kinds of source. Both are exact given J-integrand and J-drift.

**(a) The explicit `Omega` in `1/(1 - Omega)`.** `1/(1 - Omega) = 1 + Omega + O(p^8)`, so the leading
contribution is `-2 mean[W x y Omega] = -2 kappa nu p^4 A` with `A = mean(W x y O_0)`. (The `O(p^8)` part
of `1/(1-Omega)` is `Omega^2 ~ p^8`; `the_Omega_squared_is_below_p5v`.)

**(b) The drift of `W`.** `W(theta) - W(0) = nu p^4 (G_X x + G_Y y)`, `G_X = int_0^theta F`,
`G_Y = int_0^theta G`. Its mean against `x y` is, by the integration by parts with primitives `-x^3/3`,
`y^3/3` (`the_primitives_of_the_integration_by_parts`),

    mean(G_X x^2 y + G_Y x y^2) = (1/3) mean(x^3 F - y^3 G) - (1/3) mean F,

the `-mean F/3` being the boundary term (the primitive `int_0^theta F` of the drifting entry `X`
is not periodic when `mean F != 0`, while `y^3/3` vanishes at both ends). So the drift source is `-2 nu p^4 [(1/3) mean(x^3 F - y^3 G) - (1/3) mean F]`.

Write `F = F_out + kappa O_0 Y_1`, `G = G_out - kappa O_0 X` (frame terms scaled by `kappa`, J-drift). Then

    mean(x^3 F - y^3 G) = B + kappa C,   B = mean(x^3 F_out - y^3 G_out),   C = mean(x^3 O_0 Y_1 + y^3 O_0 X),
    mean F = (3/8)(1 - kappa) Y_1,

and the program checks (`the_means_A_B_C`, `the_mean_F_is_the_boundary_source`)

    A = -3 X Y_1/32,   C = -9 X Y_1/32,   B = 3 X Y_1/32.

Assembling, the `p^4` coefficient is (theorem `the_p4_coefficient_is_affine_in_kappa`)

    Q(kappa) = -2 nu kappa A - (2 nu/3)(B + kappa C) + (nu/4)(1 - kappa) Y_1,

**affine in `kappa`**, with the three `kappa`-linear pieces the explicit `Omega` (`-2 nu kappa A`), the
frame terms of the drift (`-(2 nu/3) kappa C`), and the boundary term (`(nu/4)(1 - kappa) Y_1`). At
`kappa = 1`, `Q(1) = -2 nu A - (2 nu/3)(B + C) = 5 nu X Y_1/16` (note 183 (4), checked).

**The derivative** (theorem `the_kappa_derivative_is_Theta_tilde`):

    Q'(1) = -2 nu A - (2 nu/3) C - (nu/4) Y_1 = nu (3 X/8 - 1/4) Y_1 =: Theta_tilde.

The three sources and their values (theorem `the_three_derivative_sources`):

| Source | value |
|---|---|
| explicit `Omega`: `-2 nu A` | `+3 nu X Y_1/16` |
| frame terms of the drift: `-(2 nu/3) C` | `+3 nu X Y_1/16` |
| boundary term: `-(nu/4) Y_1` | `-(nu/4) Y_1` |
| **sum** `Theta_tilde` | `nu (3 X/8 - 1/4) Y_1` |

The two `O_0` sources have the **same** value and reinforce; the boundary term is opposite and smaller
(it carries no `X Y_1` product). So no pair cancels.

## 3. The coefficient of `p^5 v` is `Theta`

By section 1, the coefficient of `p^5 v` is `Q'(1)/sigma`. With `nu/sigma = 2 gamma/sqrt K`
(theorem `the_p5_v_coefficient_is_Theta`):

    coefficient of p^5 v in D0 C* = (2 gamma/sqrt K)(3 X/8 - 1/4) Y_1 =: Theta.

`Theta` is not identically zero (theorem `Theta_vanishes_exactly_on_X_equals_two_thirds`): it vanishes
exactly on `X = 2/3` (or `Y_1 = 0`), and at `X = 0, Y_1 = 1/2` it is `-gamma/(4 sqrt K) < 0`. On the
band it is nonzero off the line `X = 2/3` (theorem `the_sources_reinforce_not_cancel`).

## 4. The precise obstruction: no cancellation, and why

The coefficient is `Theta` **iff** the `p^4` coefficient is exactly `Q(kappa)`. This is the whole
content of the completeness. Two consequences:

1. **A cancelling source is impossible without changing `Q`.** By section 1 the `p^5 v` coefficient is
   `Q'(1)/sigma` and nothing else at that order. A source that cancelled `Theta` would have to change
   `Q'(1)`, i.e. change the `kappa`-dependence of the `p^4` coefficient. But that `kappa`-dependence is
   forced: `Omega` is linear in `c` (exact, `Omega = -2 a_0 p^3 c W x^2 + O(p^6)`), and the frame terms
   of `F, G` are `kappa O_0 Y_1, -kappa O_0 X` (exact, J-drift). Both are fixed. So there is no room for
   a cancellation that leaves `Q` as computed.
2. **The `kappa`-dependence of the `p^4` coefficient is exhausted by the two sources of point 1.**
   At the `p^4` level the only `kappa`-dependent entries are `Omega` (linear in `c`) and the frame terms
   of `F, G`; `l^2 = 1 - c^2` is quadratic in `c` and the scale factors (through `H(C)`) depend on `c`
   only at relative `O(p^2)`, so they enter the row at `O(p^5)` or higher and are not `p^4`
   `kappa`-sources (J-integrand). With `Q(1) = 5 nu X Y_1/16` pinned (note 183 (4); machine-checked
   given the polynomials `F, G, O_0` of J-drift, so itself modulo J-integrand and J-drift),
   the `p^4` coefficient of the actual row is therefore `Q(kappa)` and `Theta` is its `kappa`-slope.
   (This completeness is join J-integrand; note that only a source vanishing at `kappa = 1` would leave
   `Q(1)` fixed, so the pinning of `Q(1)` alone does not exclude a cancelling source — the exhaustion
   of the `p^4` `kappa`-sources is what does.)

The only way `Theta` could be wrong is if `D0 C*` were *not* `p^4 Q(kappa) + p^5 R(kappa) + O(p^6)`,
i.e. if the `p^4` coefficient were not `Q(kappa)`. That statement is join `J_rows`, and by Lemma 6 of
[cstar-section-increment](h4-k4-cnew-cstar-section-increment.md) the `C*` row equals the `H` row, i.e.
the quoted first-order averaging bridge of note 183 (1). **So the coefficient `Theta` is exact modulo
that one bridge; there is no separate cancellation question.** This is the honest, precise obstruction:
the `p^5 v` coefficient cannot be pinned more finely than the `p^4` row itself, and it equals `Theta`
once the `p^4` row is granted.

## 5. The task-named non-frame sources

Besides the frame factor `kappa`, the task names the boundary term `-mean F/3` (section 2, the third
source) and the second-order averaging terms. Both are disposed of:

- **Boundary term.** `-mean F/3` is the `(nu/4)(1 - kappa) Y_1` source of `Q`; its `kappa`-slope is
  `-(nu/4) Y_1`, the third row of the table. It is included, not separate.
- **Second-order averaging.** The weight-12 remainder's share in `D0 C` is `Gamma p^6`, a *different
  power* from `p^5` (theorem `the_second_order_averaging_share_is_at_a_different_power`): a `p^6` term,
  with or without a `v`-dependence `1 + O(p v)`, contributes nothing to the coefficient of `p^5 v`. So
  it cannot cancel `Theta`.
- **`l^2`, the `H`-scale factors.** Their `v`-parts are `O(p^3) v` (`the_l2_v_part_is_p3`,
  `the_H_v_dependence_makes_the_scale_factor_v_part_p3`), giving `O(p^7) v` in `D0 C` (below `p^5 v`),
  and their within-circuit variation has zero mean (`the_scale_factor_variation_has_zero_mean`). So they
  are not sources of `Q`'s `kappa`-slope.

## 6. Row 4 on `B(d, V)`, and the failure of uniformity over `|c| <= c_bar p`

Assembling: `D0 C* = p^4 [T + p v Theta + p R_1]` where `T = Q(1) + T_mult = Lambda X Y_1` on the graph
(`T_mult` the `v`-free octupole and hexadecapole means, `Lambda = (15 - 35 nu + w^2)/32 >= 25/128`) and
`R_1` is the `v`-free part of the `p^5` coefficient.

- **On `B(d, V)`:** for `|v| <= V`, `|p v Theta| <= p V max|Theta|`, so `|D0 C* - p^4 T| <= C(d, V) p^5`
  with `C(d, V) >= V max|Theta|` (theorem `row_four_constant_is_at_least_linear_in_V`). Row 4 holds with
  a constant growing at least linearly in `V`.
- **Over `|c| <= c_bar p`:** `v = (c - sigma p)/p^2 + O(1)` can be as large as `(c_bar - sigma)/p`. Then
  `p v Theta = ((c_bar - sigma) + O(p)) Theta` is of order one, the same order as `T` (theorem
  `the_v_part_is_O_p_only_for_bounded_v`). So row 4 with `T` independent of `v` is **false** on that
  range: the constant is genuinely `V`-dependent.

This is the decision the task asked for: the coefficient is `Theta`, so no cancellation, so the
`B(d, V)` statement is the strongest true form.

## 7. Per-circuit consequence, and the summed route for the parent

- **`v_old` is not per-circuit monotone.** `D0 v_old = D0 v* + p^2 J + O(p^3)` with
  `J = +- (nu K/(4 pi gamma))(1 + X)^3 [cos 2 lam_1 - cos 2 lam_0]`; at fixed slow data `lam_0` is free,
  `lam_0 = 0` gives `-2` and `lam_0 = pi/2` gives `+2` (theorem `the_per_circuit_J_takes_both_signs`).
  So both signs of the per-circuit increment of `v_old` occur. The `J` terms telescope
  (`the_J_terms_telescope`), so the summed statement survives.
- **The parent does not need the refined row.** H3/H4 use only the *size* `|D0 C*| <= M1 p^4` (the
  `B(d, V)` statement). The refined-row uniformity question, whatever its answer, does not block k4.
- **The fallback route is carried by the siblings.** [monotonicity-obstruction](h4-k4-cnew-monotonicity-obstruction.md)
  shows `v*` has no region-wide per-circuit sign (its both-signs conclusion does not use `Theta`);
  [physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md) does the same for
  `v_old`; [summed-lipschitz-transfer](h4-k4-cnew-summed-lipschitz-transfer.md) runs H3/H4 on the summed
  (telescoping) statement, which needs only the sizes and no per-circuit sign. So the parent H3/H4 is
  covered whether the refined row holds (this leaf, section 6) or not (the siblings).

## 8. What this leaves (strictly smaller statements)

1. **J-integrand.** `D0 C*` is the circle mean of note 183 section 3 (h332 (3.1)). Read.
2. **J-drift.** `F, G` are note 183 section 3's polynomials with frame terms `kappa O0 Y1, -kappa O0 X`,
   and the drift remainder `E`'s `v`-part is `O(p^6) v`. Reduces to the drift leaf's `B1` to `B5`,
   `S1` to `S3`, and `F_c - F_0 = O(c^2)`.
3. **J-rows.** `D0 C* = p^4 Q(kappa) + p^5 R(kappa) + O(p^6)` on `B(d, V)`, equivalently
   `p^4 [Q(kappa) + p R(kappa) + O(p^2)]` (`R` reaches `p^5 v` only at `p^6 v`). Open; equals the `H`
   row (Lemma 6 of cstar-section-increment), i.e. the quoted averaging bridge. Its `v`-free part is the
   ledger of `h4-k4-cnew-cstar-rows34` (`S1_tail`, `J_row3`, `S_avg_row`, `S_disc`, `S_coords`, `B_d_V`).
4. **J-old.** The section-shift formula and `R1` for `v_old`. Hand steps, not machine-checked.
5. **The `v`-free `p^5` part `R_1`.** Not computed; only its existence and boundedness are used. A citer
   wanting the full `O(p)` constant must add its bound.

## 9. Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-row4-v-completion.chem.py`: 24 theorems, no false
theorem; 4 rest on `sorry` (`J_integrand`, `J_drift`, `J_rows`, `J_old`), 11 rest on `given` (the
order-arithmetic and scale-factor case proofs). `uv run chemlean --sorries` on the same file lists
exactly those four. `uv run ruff format --check` on the file passes; `uv run ruff check` on the file
passes with no findings (the prose `sorry` strings were wrapped to the 100-column limit). The full
test suite, `ruff` on the whole repo, and `--sorries` on `general_theorem.chem.py` were **not** run,
as instructed, because this leaf edits no file that program imports. No float run was used. Only the
two assigned files were written; no round-1/2/3 leaf, chemlean, or main checkout was touched.

The scalar content (`A`, `B`, `C`, `mean F`, `Q(1)`, `Q'(1)`) was recomputed once more by hand, off
the chemlean program, using the closed-form circle moment
`mean(x^(2a) y^(2b)) = binom(2a,a) binom(2b,b) / (4^(a+b) binom(a+b,a))` of note 183 section 3 rather
than the program's double-factorial formula. The two engines agree at several rational `(X, Y1, nu)`
points. This recomputation is a consistency check, not part of the repository and not a proof; the
proof of record is the chemlean program.

**Strict closure: no.** The algebra is proved by the program, but J-integrand, J-drift, J-rows and
J-old are joins made by reading, and no second agent has checked this leaf. So the lemma is
proved-conditional, not closed.
