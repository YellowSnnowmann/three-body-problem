# h4-k4-cnew-map-circuit-rows

Leaf of k4-cnew (subtree H, node H4). Serves the section-only Poincare normalisation
route. Program: [h4-k4-cnew-map-circuit-rows.chem.py](h4-k4-cnew-map-circuit-rows.chem.py).
`uv run chemlean` on it says "not finished (27 theorems; resting 6 on sorry, 11 on
assumptions)". `--sorries` lists exactly **M-sec, M-tail, M-2nd, M-scale, J-row12, J-row3**.
The assumptions are the `given` lines of the symbolic identities.

## Verdict

**proved-conditional.** The four rows of note 183 (2) are read off the exact first-return
map `P_p` on the section and its circuit integrals, not off the continuous-flow remainder.
Proved here, completely: the row functions on the graph (the fast rows are the Hamilton
derivatives of the quadratic potential; the circle-mean identities of the moving frame with
the general factor `kappa`; the phi row; the circular and boundary terms of the `C_P` row;
`T` and `Lambda`; the eigenvalues; the current-section cost; the return-time and section-root
bounds). Conditional on named steps: the assembly of rows 1 and 2 from the averaged potential
and the Lie-Poisson bracket (J-row12), the phi-row remainder (J-row3), and the three map-norm
estimates (M-sec, M-tail, M-2nd, M-scale).

No claim is weakened or widened. The one genuinely new statement of this route is the
transversality/return-time bound (section 5), which is **proved** and is what lets the rows be
differentiated at the map without the `D0R` loss of the flow route.

**Relation to the existing leaves.** This is the computation leaf of the six-lemma
section-only strategy. It does not replace
[h4-k4-cnew-map-covariance-sign](h4-k4-cnew-map-covariance-sign.md) (the object definition,
all-row label covariance, per-circuit monotonicity and the covariance/sign content), nor
[r3-k4-cnew-rows](r3-k4-cnew-rows.md) (the flow-route rows). It computes the rows at the
section map and states the map-norm obligations that replace S1, S2, S3, S7a of the source
ledger. It changes no other file.

## Sources, and what was read

- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 5. **Read in full.** The normal
  form (1), the frame `(f, g, i)`, `N = x f + y g`, `A = X f + Y1 g`, `phi = arg(X + i Y1)`,
  `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`, `v = (C - sigma p)/p^2`, the rows (2), the torque
  `dC/dtheta = Lambda W x y`, the term (4) and its integration by parts, the three means of
  section 4, and (5).
- [Note 184](../notes/184-b-polar-band.md), sections 1 to 4. **Read.** The band `t in [2d,5d]`,
  the section `theta = 0`, the fixed-`E,L` quotient, the limit map `(lambda,t,z) -> (lambda+omega,
  t, Z(t,z))`, the transverse return root, and the derivative-count paragraph.
- [h332-section-rates](h332-section-rates.md), sections 1 to 6. **Read.** The exact-slope
  identities (I1) to (I4), the `xy W` structure of `dC/dtheta`, the C1/C2 proofs and the fact
  that **no bounded `v` is used**.
- [r3-k4-cnew-rows](r3-k4-cnew-rows.md), sections 1, 3, 7. **Read.** The domain `B(d, V)`, that
  row 4 is not uniform in `v`, and the `kappa` source of the `p v Theta` term.
- [r2-g5-w-sign-derivation](r2-g5-w-sign-derivation.md), sections 2 to 5. **Read.** `U`, the
  rows as Hamilton equations of one `U`, the inner means, and the sign of `w`.
- [r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md), sections 2 to 4. **Read.** The
  Lie-Poisson flow `dE/dt = E x grad_J Psi + J x grad_E Psi` from `{q,p} = 1`, up to its N1 to
  N3. Its review note (section 6) records that the reduction to `(u1,u2)` is not shown there.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md), sections 4, 8. **Read.** The `D0` norm, the
  fact that `C*` has no derivative loss of its own, and the `O(p^(9-3j))` loss of the task's
  `C_new`.
- Legendre parity, Kepler solid harmonics, Bernstein's inequality on the circle, the
  implicit-function theorem for a transverse return root. Textbook. **Quoted**; the program
  checks only the algebra they feed.
- No outside paper. No float run.

## Joins made by reading (no program checks them)

- **J-row12.** Rows 1 and 2 of note 183 (2) with their `O(p)`: that the averaged potential is
  the `U` of section 2 below, that its Hamilton flow is the secular flow of the inner Kepler
  constants, and the `O(p)` remainder with the frame terms. From note 183 section 2, note 101
  (6) as quoted there, and r2-g5-w-sign-derivation sections 2 to 4. Its algebra is re-checked
  here (sections 2, 3).
- **J-row3.** The rest `E'` of `d(X, Y1)/dtheta` (the `E` of the xy-drift remainder minus its
  `v` term) has circuit mean `O(p^6)`. Shown only `O(p^5)` in the xy-drift leaf; the finer count
  is note 183's.
- **M-sec.** The section normalisation `U_s` exists to all orders, with `C^k` bounds uniform on
  the shrunk domains, and composes to a symplectic map conjugate to `P_p`. Standard Poincare
  normal form; **from memory**. The operator fact behind it is proved in
  [h4-k4-cnew-map-covariance-sign](h4-k4-cnew-map-covariance-sign.md) section 2.
- **M-tail, M-2nd, M-scale.** The three map-norm estimates of section 5. The map-level form of
  S1, S2, S3 of the source ledger; not derived.
- **J-IBP.** The change of `W` within a circuit enters the integration by parts with weight one
  at this order. Note 183 section 3.
- **J-const.** The dependence of the `O(p)` constants on `d` and `V`; section 5.

## 1. The section map and its circuit integrals

`Sigma` is the fixed-energy (`E = -1/2 + O(p^2)`), fixed-`|L|`, `theta = 0 mod 2 pi` section of
the flow of `H`, quotiented by the rotations about `L`. Coordinates on `Sigma` are
`(lambda, t, z)` with `t = (I-1)/p^2`, `z = (u1, u2, phi, v)`, `lambda` the inner mean longitude
in turns. The map `P : Sigma -> Sigma` solves the flow to the next return to `theta = 0 mod 2 pi`.

**The map.** In normalised coordinates `P = U_s o P_0 o U_s^{-1}` with

    P_0 (lambda, t, z) = (lambda + omega(t, z), t, Z(t, z)).                          (1)

`U_s` is the near-identity symplectic map built order by order from the inner Kepler circle
action (M-sec); `P_0` is the normal form. This is note 184 section 3's normal map with the
remainder dropped, read at `z = z_*(t)`.

**The rows.** With `Delta = 2 pi a0 p^3`, the per-circuit increment of an `S`-fixed function `f`
is

    D0 f = [f(P x) - f(x)] / Delta = (1/Delta) * integral_0^{2 pi} (d f/d theta) d theta,

the integral being the circuit integral of the map. The four rows of note 183 (2) are exactly
these circuit integrals for `f = u1, u2, phi, C`. This is the sense in which the rows are read
"off `P_p`": the map's slow part `Z` **is** the circuit integral of the secular rates, which is
what note 183 computes over "one revolution holding `E, L` fixed" (note 183 section 1).

**Why no small divisor.** The normalisation solves `(D_M) chi = rho - <rho>` with `D_M` the
generator of the inner Kepler circle action (`d/dM`, frequency `1` after rescaling `lambda` by
its rate). On the mode `e^{2 pi i k M}` the multiplier is `2 pi i k`, of modulus `>= 2 pi`
(program: `the_circle_action_multiplier_has_no_small_divisor`). The return rotation `omega` of
`P_0` has multiplier `e^{i k omega} - 1`, small near resonance. Using `D_M` in place of the
return rotation is what removes the small divisor: there is no `e^{i k omega} - 1` factor. The
operator fact (solvability, `||chi||_{C^k} <= 2 ||rho||_{C^k}`, uniqueness of the zero-mean
solution) is proved in h4-k4-cnew-map-covariance-sign section 2; the assembly is M-sec.

## 2. The fast rows from the averaged potential and the Lie-Poisson bracket

Let `Psi` be the Newton potential of the third body on the two inner masses, at offsets
`(+beta q, -alpha q)` from the pair centre, and `<Psi>` its average over the inner Kepler circle.
The orbit average is a function of the inner constants `(J, E)`; the secular flow of those
constants is the Lie-Poisson flow of `<Psi>`,

    dE/dt = E x grad_J <Psi> + J x grad_E <Psi>,   dJ/dt = J x grad_J <Psi> + E x grad_E <Psi>,

derived from `{q, p} = 1` in r3-k4-cnew-hamilton-rows section 3 (its J1, resting on N1 to N3).
In the frame `(f, g, i)` with `J = (1, 0, 0)`, `E = p^2 (0, u2, u1)`, `N = (x, y, 0)`, restricting
to `J^2 = 1 - E^2` and writing `U` for the positive multiple of `<Psi>` that carries the scale
`4/3` of the quadrupole (`a0 = 3 gamma/(4 sqrt K)`), one has

    U(u1, u2) = -(3/2) u1^2 + u2^2 + (w Y1/4) u2,      w = 5 kappa_m/4,  kappa_m = -(alpha - beta),

and the rows are the Hamilton equations of `U`:

    D0 u1 = dU/du2 = 2 u2 + w Y1/4,     D0 u2 = -dU/du1 = 3 u1.                       (2)

**Checked here.** `U` has no `u1 u2` cross term and its derivatives are exactly (2) (program:
`the_fast_rows_are_the_Hamilton_derivatives_of_the_quadratic_potential`,
`the_quadratic_potential_has_no_u1_u2_cross_term`). The graph `u1 = 0, u2 = -w Y1/8` is the zero
of (2).

**General `c` and the frame terms.** The moving frame turns at the rate `Omega = g . df/dchi`.
Note 183 section 2: `Omega = -2 a0 p^3 c W x^2 + O(p^6) = kappa nu p^4 O0 + O(p^5)` with
`O0 = -3 W x^2/4` and `kappa = c/(sigma p)`, using `2 a0 sigma = 3 nu/4` (program:
`two_a0_sigma_is_three_nu_over_four_and_Omega_is_kappa_times_nu_p4_O0`). The frame terms of the
in-plane rate `(F, G)` are `+O0 Y1`, `-O0 X` (note 183 section 3). With the general `kappa`, the
circle means are

    mean F = (3/8)(1 - kappa) Y1,     mean G = -(3/8)(1 - kappa) X                  (3)

(program: `the_frame_terms_with_general_kappa`). At `kappa = 1` (`c = sigma p`) they vanish
(`the_frame_mean_vanishes_at_kappa_one`); the fixed part of the means is `mean F_I = 3 Y1/8`,
`mean G_I = -3 X/8`, `mean(W x^2) = 1/2`
(`the_frozen_quadrupole_mean_identities`). So rows 1 and 2 hold at leading order with the
frame simply rotating, and the frame enters the `O(p)` remainder through `kappa - 1 = p v/sigma`.

**Status.** The algebra is proved. The assembly — that `U` is the average of `Psi` and that its
Hamilton flow is the secular flow — is J-row12, read from note 183 section 2 and
r2-g5-w-sign-derivation, not derived here.

## 3. The phi row with `|A|` bounded below

With `phi = arg(X + i Y1)` and `A = X f + Y1 g`,

    d phi = (X dY1 - Y1 dX) / |A|^2,

so `phi` is defined exactly when `|A| > 0`. The domain (see section 5) has `d <= |A| <= 1 - d`,
so `|A|^2 >= d^2`; this is the `|A|` bounded below that the row needs. Its mean rate per unit
`theta` from (3) is

    nu p^4 (X mean G - Y1 mean F) / |A|^2 = nu p^4 (3/8)(kappa - 1),

**independent of `A`** (program: `row_three_from_the_means_of_the_frame_terms`). Over one circuit
the increment is `2 pi` times this rate; dividing by `Delta = 2 pi a0 p^3` and using
`kappa - 1 = p v/sigma`, `2 a0 sigma = 3 nu/4`:

    D0 phi = p^2 v.                                                                  (4)

**The remainder.** `O(p^3)`, from two sources: the `O(p^3)` in `c = sigma p + p^2 v + O(p^3)`
(an `O(p^2)` in `kappa - 1`, giving `O(p^3)` in `D0 phi`; note 183 section 2), and J-row3 (the
circuit mean of the rest `E'` of `d(X, Y1)/dtheta` is `O(p^6)`, costing `O(p^3)` after division
by `Delta`). The physical reading is note 183's: the frame turns at `-c`, the pericentre at
`-sigma p`, and the difference is `p^2 v`. **No bound on `v` is used in (4)** except through the
exact `kappa - 1 = p v/sigma`.

## 4. The `C_P` row: `T`, `Lambda`, and the full `p^5 v` coefficient

The section map's `C_P` is the function `C` of note 183 section 2 read in the normal-form
coordinates on `Sigma` (the graph value; `C_P = C*` a posteriori by uniqueness, see
h4-k4-cnew-map-covariance-sign section 3). Along the flow, note 183 section 3:

    dC/dtheta = Lambda(theta) W(theta) x y,   Lambda = -2 a0 p^3 eta^3 a^2 l^2 (1 + C/(rho H))/(1 - Omega).

The circuit integral is `Delta C = integral_0^{2 pi} Lambda W x y d theta`. The frozen mean
`mean(x y W) = 0`; only the relative `p^4` variation of `Lambda` and of `W` survives
(h332 sections 3, 4, read). This is the map-level version of the flow computation: `D0 C_P` is
the circuit integral of the map, and the derivative count is at the map (M-sec, M-tail, M-2nd,
M-scale), not at the remainder.

**The circular term.** With the frame factor `kappa` kept, the term (4) of note 183 becomes

    -2 nu mean(x y W kappa O0 + x^3 F/3 - y^3 G/3) = nu X Y1 (3 kappa/8 - 1/16)

(program: `the_circular_term_of_row_four_carries_kappa`).

**The boundary term.** Note 183 integrates (3) by parts with primitives `-x^3/3`, `y^3/3` from the
section `theta = 0`. When `mean F != 0` the primitive is not periodic, and the `x` part leaves
`[(-x^3/3) int_0^theta F]_0^{2 pi}/(2 pi) = -mean F/3`; the `y` part has `y^3 = 0` at both ends.
In (4) this adds

    -2 nu (-mean F/3) = (nu/4)(1 - kappa) Y1

(program: `the_boundary_term_of_row_four_carries_kappa`). At `kappa = 1` it vanishes, which is
why note 183 does not show it.

**Sum.** At `kappa = 1` the circular and boundary terms total `5 nu X Y1/16`
(`row_four_at_kappa_one_is_the_mean_five_nu_over_sixteen`), the note 183 (4) coefficient. Adding
the three graph means of note 183 section 4 (`0`, `w^2 X Y1/32`, `15(1-3nu) X Y1/32`):

    T(u1, u2, X, Y1) = 5 nu X Y1/16 + 15(1 - 3 nu) X Y1/32 - w X u2/4,

and on the graph `u1 = 0, u2 = -w Y1/8`,

    T = Lambda X Y1,    Lambda = (15 - 35 nu + w^2)/32 = (265 - 660 nu)/512 >= 25/128

for `0 < nu <= 1/4` (program: `T_on_the_graph_is_Lambda_times_X_Y1`, `Lambda_is_at_least_25_over_128`).

**The full `p^5 v` coefficient.** The `kappa`-dependent part of the row, beyond its `kappa = 1`
value, is

    nu (kappa - 1)(3X/8 - 1/4) Y1 = p v (2 gamma/sqrt K)(3X/8 - 1/4) Y1 =: p v Theta(X, Y1)

using `nu/sigma = 2 gamma/sqrt K` (program: `the_full_p5_v_coefficient_is_p_v_Theta`). `Theta` is
not identically zero: at `X = 0, Y1 = 1/2` the bracket is `-1/4 != 0`
(`Theta_is_not_identically_zero`). Hence

    D0 C_P = p^4 [ T + p v Theta + R ],     (5)

with `R` the `O(p)` remainder. On `|v| <= V` this is `p^4 [T + O(p)]` with a constant at least
`V max|Theta|`; on `|c| <= c_bar p` alone, `|v|` can be `1/p` and `p v Theta` is `O(1)`, the same
order as `T` (program: `the_pv_term_is_inside_O_p_only_for_bounded_v`). Row 4 is uniform only on a
fixed bounded `|v|`-set. **Exact cancellation of `Theta` is not excluded by anything here**; the
one computed source contradicts uniformity, so strictly the uniform statement is not established.

## 5. The map-norm bounds, and C1 / C2 / B(d,V)

Let `||f||_{k,D} = max_{|alpha| <= k} sup_D |d^alpha f|` in the scaled coordinates
`(u1, u2, v, X, Y1, phi, theta, lambda, I)`, `p` a parameter, no weight in `p`. The domain is

    B(d, V) = { 0 < b0 <= -B/p^2 <= b1 < K/2,  |u| <= K,  d <= |A| <= 1 - d,  |v| <= V,  0 < p <= p0 }.

**The three named estimates (map-level S1, S2, S3).**

- **M-tail.** The tail of the multipole expansion of the energy beyond order `n`, differentiated
  `k` times and read through the composition `U_s`, has `||.||_{C^k, B} <= C_k(d) p^n`. No power
  of `p` is lost per derivative: Bernstein's inequality on the circle adds no `p`, and the
  analyticity in `p` of note 183 section 1 holds on the shrunk domains.
- **M-2nd.** The second-order normal-form remainder of the section map: `O(p^6)` in the energy,
  relative `O(p^4)` in the torque, in the map norms.
- **M-scale.** `H, C, l, a, Omega` vary by relative `O(p^4)` on a circuit, and the frozen values
  carry the leading rate with differential bound `O(p^4)` in the map norms.

**M-ret and M-root (proved).** `d theta/d chi = 1 - Omega` with `|Omega| <= C p^4 <= 1/2` for
`p <= p0` (note 183: `Omega = O(p^4)`). So `theta` is strictly increasing in `chi` with rate in
`[1/2, 3/2]`: the first return to `theta = 0 mod 2 pi` is **unique and smooth**, with
`d chi/d theta = 1/(1 - Omega) in [2/3, 2]` (program: `return_time_is_transverse_and_bounded`).
This is the section-root bound (the return root is transverse, so `P_p` is a diffeomorphism) and
the return-time bound. Unlike the flow remainder, it costs no power of `p`: it is the transversality
`|Omega| < 1`.

**Coarse `v`-independent C1/C2.** By M-tail, M-2nd, M-scale and h332 sections 3 to 6 (read): the
frozen mean of `dC/dtheta` vanishes and only the relative `p^4` variation survives, so
`|D0 C_P| <= M1 p^4`; and `|D0 phi - p^2 v| <= M2 p^3`. Both constants use `|c| <= 2 M p` (the
bootstrap) and **not** a bound on `v` (h332 claim (a)). These are the coarse C1 and C2.

**Refined row B(d, V).** On `B(d, V)`, (5) gives `D0 C_P = p^4 [T + O(p)]` with the constant of
the `O(p)` depending on `d` (through `W >= d`, `|A| >= d`) and at least linearly on `V` (through
`p v Theta`). This is note 183's refined row, now with the map norm; it agrees with
r3-k4-cnew-rows on `B(d, V)`.

## 6. Slow eigenvalues and `Lambda` from the differentiated map

Linearise the differentiated map at the fast zero `u1 = 0, u2 = -w Y1/8`.

- **Fast block.** The `(u1, u2)` rows are `[[0, 2], [3, 0]]`: trace `0`, determinant `-6`,
  eigenvalues `+- sqrt 6` (program: `the_fast_eigenvalues_of_the_differentiated_map_are_plus_minus_sqrt_six`).
  One expanding and one contracting direction.
- **Slow block.** The `(phi, v)` rows on the graph, divided by `p^2`, are `phi' = v`,
  `v' = Lambda X Y1` (note 183 (5)). At the alignment `phi = 0` or `pi`, `d(X Y1)/d phi = |A|^2`
  (program: `the_derivative_of_X_Y1_at_alignment_is_A_squared`), so the block is
  `[[0, 1], [Lambda |A|^2, 0]]`: trace `0`, determinant `-Lambda |A|^2`, eigenvalues
  `+- sqrt(Lambda) |A|` (program: `the_slow_eigenvalues_are_plus_minus_sqrt_Lambda_times_A`).

`Lambda = (15 - 35 nu + w^2)/32 >= 25/128` (section 4). This is note 183 (5), re-read from the
differentiated section map: the sign of the slow instability is `Lambda > 0`, independent of the
labelling (h4-k4-cnew-map-covariance-sign section 4f).

## 7. Evaluating `X, Y1` at the current section

The row (5) uses `X, Y1` read at the section where the increment is taken. Since
`d(X, Y1)/d theta = nu p^4 (F, G) + O(p^6)` moves `X, Y1` by `O(p^4)` over a circuit, reading them
at the current section rather than at any other point of the circuit changes `T` by `O(p^4)`,
which is inside the stated `O(p)` for `p <= 1` (program:
`freezing_X_and_Y1_off_the_section_costs_O_p_four`). So no join is needed to fix the reading
point: the difference is absorbed by `R` in (5). This is the map-level form of the fact that the
row is a section function.

## 8. What is proved, what is named

Proved here (program-checked algebra, with the hand arguments of sections 2 to 7):

1. the fast rows (2) are the Hamilton derivatives of the quadratic potential `U`, with no `u1 u2`
   cross term;
2. the frame mean identities (3) with the general `kappa`, and their vanishing at `kappa = 1`;
3. the phi row (4) and its `O(p^3)` remainder, with `|A|` bounded below;
4. the circular and boundary terms of the `C_P` row, their sum `5 nu X Y1/16` at `kappa = 1`,
   `T` and `Lambda >= 25/128`;
5. the full `p^5 v` coefficient `p v Theta`, nonzero;
6. the eigenvalues `+- sqrt 6` (fast) and `+- sqrt(Lambda) |A|` (slow);
7. the current-section cost `O(p^4)`;
8. the return-time and section-root (transversality) bounds;
9. the absence of small divisors (multiplier `2 pi i k`).

Named open steps:

| Name | Stands for |
|---|---|
| M-sec | the section normalisation `U_s` exists to all orders with `C^k` bounds and composes to a symplectic map conjugate to `P_p` (standard Poincare normal form; assembly from memory) |
| M-tail | the differentiated multipole-tail bound `||tail beyond n||_{C^k} <= C_k(d) p^n` in the map norms |
| M-2nd | the second-order normal-form remainder bound in the map norms |
| M-scale | the scale-factor (`H, C, l, a, Omega`) frozen differential bound in the map norms |
| J-row12 | rows 1 and 2 assembled from the averaged potential and the Lie-Poisson flow, with the `O(p)` remainder and frame terms |
| J-row3 | the phi-row remainder: the circuit mean of `E'` is `O(p^6)` |

None of the six is an artefact of this route: M-tail, M-2nd, M-scale, J-row12, J-row3 are the
same obligations the flow route carries (as S1, S2, S3, the quoted rows 1 and 2, J-row3), and
M-sec is the map-level assembly that this route adds, whose operator content is proved in the
covariance-sign leaf. No core is closed by this leaf; the honest status is proved-conditional.

## 9. Coverage of the k4 components

The section-only strategy has six lemmas covering the k4 components. This leaf supplies the
circuit-integral form of the four rows (the Hamiltonian and torque content of k4), the fast rows
2 and 3 with the frame factor, the `C_P` row with `T` and the full `p^5 v` coefficient, the
eigenvalues and `Lambda`, and the map-norm estimates M-tail, M-2nd, M-scale, M-ret, M-root. It
does not claim the object definition, all-row label covariance, per-circuit monotonicity or the
H3/H4 transfer (the other lemmas of the strategy).

## Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-map-circuit-rows.chem.py`: 27 theorems, 6 resting
on `sorry`, 11 on `given`. `--sorries` lists exactly **M-sec, M-tail, M-2nd, M-scale, J-row12,
J-row3**. `--sorries` on `general_theorem.chem.py` was **not run**: this leaf edits no file that
program imports. Ruff and the test suite were not run, as instructed.

**Read/quoted status.** Notes 183, 184, and the leaves h332, r3-k4-cnew-rows,
r2-g5-w-sign-derivation, r3-k4-cnew-hamilton-rows, r3-k4-cnew-definition were **read**. The
textbook facts (Legendre parity, solid harmonics, Bernstein, the implicit-function theorem) are
**quoted**; nothing rests on them beyond the named joins. No outside paper is used.
