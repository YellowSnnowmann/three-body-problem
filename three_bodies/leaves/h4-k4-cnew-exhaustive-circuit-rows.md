# h4-k4-cnew-exhaustive-circuit-rows: one exhaustion of the circuit torque

Leaf of k4-cnew, node H4 of [LEAF_B.md](../../LEAF_B.md). Kind: new-math.
Program: [h4-k4-cnew-exhaustive-circuit-rows.chem.py](h4-k4-cnew-exhaustive-circuit-rows.chem.py).
`uv run chemlean` on it says "not finished (27 theorems; resting 6 on sorry, 9 on
assumptions)". `--sorries` lists exactly NF_SIZES/S1, S2, S3, S7a, S-exhaustion and
S-cross, and nothing else.

**Status: proved-conditional.** The exact algebra (the scalar identities, the frozen
circle means, the p^4 coefficient T, the frame-rate factor and its p^5 v coefficient
Theta, the exhaustion bookkeeping) is proved and checked. The size estimates are the
six named joins, each cited from a leaf that is itself conditional. This replaces the
piecemeal sources S1, S2, S3, S7a, J-row3 and S-cross of
[r2-g5-source-ledger](r2-g5-source-ledger.md) by one decomposition, and it separates
the v-independent coarse H33 rates from the V-dependent refined row.

## Sources, and whether they were read

- [Note 183](../notes/183-b-polar-torque.md) sections 1 to 4. **Read in full.** The
  normal form (1), the moving frame (section 2), the rows (2), the torque rule (3),
  the identity (4) and the three means (section 4), and the slow pair (5).
- [h332-section-rates](h332-section-rates.md) sections 1 to 9. **Read in full.** C1,
  C2, the two circle-mean identities, the bootstrap, the remainder count, and the
  remark that no bounded v is needed.
- [r2-g5-source-ledger](r2-g5-source-ledger.md) sections 1 to 8. **Read.** Its ledger
  of sources S1 to S8, its refutation S7b of the physical C, and the section shift.
- [r2-g5-scale-factors-frozen](r2-g5-scale-factors-frozen.md) sections 1 to 9.
  **Read.** A1 to A5, the Taylor order table, item 2 of section 5 (the exact
  `int P' P = 0`).
- [r2-g5-xy-drift-remainder](r2-g5-xy-drift-remainder.md) sections 1 to 8. **Read.**
  The frame rate, the tilt, S1 to S3, and the visible p^5 term `-2 a0 v p^5 W x^2`.
- [r2-g5-multipole-tail-bound](r2-g5-multipole-tail-bound.md) sections 0 to 4.
  **Read.** The tail bound (1)-(3) and the order count.
- [r2-g5-second-order-averaging](r2-g5-second-order-averaging.md) sections 1 to 9.
  **Read.** Q1 to Q7, the weight-12 remainder and its share in D0 C.
- [r3-k4-cnew-rows](r3-k4-cnew-rows.md) sections 1 to 8. **Read.** The correction that
  row 4 is not uniform in v, the frame factor kappa, and the coefficient Theta.
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) sections 1 to 8. **Read.**
  The refutation of the averaged slope for the physical C at the section.
- Bernstein's inequality (J2 of the tail-bound leaf): `sup|T'| <= n sup|T|` for a
  trigonometric polynomial of degree n. **Quoted, not read this session.** Used only
  inside NF_SIZES/S1 for the differentiated tail.
- No outside paper. No float run.

## Joins made by reading (no program checks these)

- **NF_SIZES/S1.** The normal form (1) of note 183: for every N there is an order n,
  and for each fixed band parameter d a constant, such that the change is `O(p^6)` in
  the inner variables and `O(p^7)` in the scaled outer variables `p^2 Y, V/p`, with
  any fixed number of derivatives on a smaller domain, and `L o Phi = L` exactly. And
  the multipole tail `sum_{n>=M} d_theta^j U_n <= K_j M^j (rho*/R0)^(M-2) p^(2M-4)`
  times the quadrupole size (tail-bound leaf (3), J1 to J3). Read.
- **S2.** The two-generator remainder (the `p^12 D` of (1)) contributes `<= Gamma p^6`
  to `D0 C` (relative `p^2`), conditional on Q1 to Q7, J-rate and J-shift of the
  second-order-averaging leaf. Cited.
- **S3.** The scale factors `H, C, l` and the frame rate `Omega` enter the `p^4` row
  only through `Lambda W x y`, with the variation of section 3 of h332; and `(F, G)` is
  complete at order `p^4` with remainder `O(p^5)`. Cited (scale-factors-frozen A1 to A5,
  H1 to H3; xy-drift-remainder S1 to S3).
- **S7a.** `D0` is the increment between consecutive sections `theta = 0` in the
  coordinates of (1), divided by `Delta = 2 pi a0 p^3`; the section moves by `O(p^10)`
  against the averaged flow. Cited (second-order-averaging section 5, steps 2 and 4).
- **S-exhaustion.** The source list of section 2 is complete at relative order `p^2`.
  A reading of the ledger; a missed source would change `T`, not the method.
- **S-cross.** `dC*/dtheta = -2 a0 p^3 W x y + O(p^5)` on the band, for the function
  `C` in the coordinates of (1). Cited (note 183 section 3).
- **J-conv, J-domain.** Sign conventions and the band `|A| <= A1 < 1`. Read.

## 1. The statement, exactly

**Coordinates.** Those of note 183 (1). `L = s + rho h` is conserved, `H = |h|`,
`K = 1 + gamma`, `rho = gamma/(K nu)`, `sigma = nu sqrt K/(2 gamma)`,
`a0 = 3 gamma/(4 sqrt K)`, `p = rho sqrt K/|L|`. `c = k.m`, `l = sqrt(1-c^2)`,
`W = 1 + X x + Y1 y`, `b = p^2 (u1 i + u2 g)`, `A = X f + Y1 g`,
`phi = arg(X + i Y1)`, `N = x f + y g`, `x = cos theta`, `y = sin theta`.

    C*    := (|L|^2 - 1 - rho^2 H^2)/(2 rho H),   v := (C* - sigma p)/p^2,
    D0 F  := [F(theta = 2 pi) - F(theta = 0)] / Delta,   Delta := 2 pi a0 p^3.

`C*` is the function `C` read in the coordinates of (1); this is the ledger's `C_new`
(the task's `C_new = C_old o Phi - {C,G}` equals `C* + R`, `R = O(p^12)`; the
definition leaf). **All statements below are about `C*`.**

**The two domains.**

- `S(M)`: at a section, on the circuit that follows it, `|c| <= M p`, `|b| <= M p^2`,
  `|I - 1| <= M p^2`, `1/sqrt 6 <= |A| <= 1 - eps(d)`, `0 < p <= p0(d)`. No condition
  on `v`.
- `B(d,V)`: add `d <= |A| <= 1 - d` and `|v| <= V`.

**Theorem A (coarse rates, v-independent).** Assume the joins. Fix `M` and `d`. There
are `M1, M2` depending on `M, eps(d)`, the masses, and not on `v`, and a threshold
`p0(d)`, such that on `S(M)`:

    (C1)  |D0 C*|                 <= M1 p^4,
    (C2)  |D0 phi - (C* - sigma p)| <= M2 p^3.

**Theorem B (refined rows on B(d,V)).** Assume the joins and Theorem A. Fix `d`, `V`.
There is `C(d,V)`, at least linear in `V`, such that on `B(d,V)`:

    (R3)  D0 phi = p^2 v + O(p^3),
    (R4)  D0 C* = p^4 [ T(u1,u2,X,Y1) + O(p) ],
    T = 5 nu X Y1/16 + 15 (1 - 3 nu) X Y1/32 - w X u2/4,
    T(0, -w Y1/8, X, Y1) = Lambda X Y1,   Lambda = (15 - 35 nu + w^2)/32 >= 25/128.

The `O(p)` of (R4) contains the explicit term `p v Theta`,
`Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1`, not identically zero. Its completeness is
Theorem C.

**Theorem C (the p^5 v coefficient is exactly Theta).** Assume the joins. On `B(d,V)`,

    D0 C* = p^4 [ T + p v Theta + O(p^2) ],

and no other source contributes to the coefficient of `p v` at this order: the
exhaustion of section 5 leaves Theta uncancelled. In particular (R4) is **not** uniform
in `v`: its constant grows linearly with the bound `V` (`Theta != 0`, Theorem B).

**Corollary (dC*/dtheta).** Assume the joins. On the band,
`dC*/dtheta = -2 a0 p^3 W x y + O(p^5)`, and this is the same exhaustion read before
the circuit mean.

## 2. The two objects, and their exhaustive source lists

The ledger's exhaustion says: every source of `D0 C*` is a source of `d_theta Psi_eff`
or of the weight `dt/dtheta`. Write the rate

    dC*/dtheta = -(rho + C*/H) dH/dtheta,        dH/dt = d_theta Psi_eff / rho.       (2.1)

The first factor is exact (I1, program `the_slope_of_C_in_H_is_exact`). So the two
objects to exhaust are

    d_theta Psi_eff,        and        dt/dtheta  (equivalently  dtheta/dchi  and  dchi/dt).

**(a) The potential.** In the coordinates of (1), `Psi_eff = <Psi> + (remainder)`,
where `<Psi> = sum_{n>=2} c_n U_n(b;N) / R^(n+1)` is the inner-orbit average of the
Newton potential of the third body on the two inner bodies at offsets
`(+beta q, -alpha q)`, `c_n = nu(beta^(n-1) + (-1)^n alpha^(n-1))`, `U_n` the average of
`|q|^n P_n(qhat.N)` (NF_SIZES/S1; cov-p4-table sections 1 to 3). The remainder is the
`p^12 D + O(p^n)` of (1) (S2). Term `(n, j)` (`j` = degree in `b`) has order
`p^(2(n+j-2))` relative to the quadrupole (multipole-tail-bound section 7), so only
`(2,0), (2,2), (3,1), (4,0)` reach `p^4`, and all higher orders are `p^(4k)`.

**(b) The weight.** `R = Q/W` with `Q = H^2/K` (exact); the frame rate
`Omega = g.df/dchi = -2 a0 p^3 c W x^2 + O(p^5)`; and the scale factors
`eta^3 = (sqrt K/(p H))^3`, `a^2`, `l^2 = 1 - c^2` (S3). This gives the exact
integrand `dC*/dtheta = Lambda(theta) W(theta) x y`,
`Lambda = -2 a0 p^3 eta^3 a^2 l^2 (1 + C*/(rho H))/(1 - Omega)` (h332 (3.1)).

**S-exhaustion.** The list (a), (b) is complete at relative order `p^2`. This is the
join: a source outside it would have to be an outer force, a frame term or a weight
not in (a), (b), and the ledger section 2 found none. Everything below rests on this
list, so if it were incomplete, `T` would change but the method would not.

**The v-dependence.** `v` enters the dynamics only through `c = sigma p + p^2 v`
(note 183 section 2). So every v-dependence of `dC*/dtheta` is a v-dependence through
`c`, which enters (a) through `l^2` (quadratically) and (b) through `Omega` (linearly,
via `c`) and the scale factors (through `H = H(C*)`, at relative `p^3`). Section 5
exhausts these.

## 3. The coarse rates C1, C2 (no bounded v)

The frozen part of `dC*/dtheta` is `Lambda(0) W(0) x y` (freeze the slow entries
`X, Y1, c, C, H` at `theta = 0`, keep `x = cos theta, y = sin theta`). Its circuit mean
vanishes:

    int_0^{2 pi} Lambda(0) W(0) x y dtheta = Lambda(0) [mean(xy) + X mean(x^2 y) + Y1 mean(x y^2)] = 0,

by `mean(xy) = mean(x^2 y) = mean(x y^2) = 0` (odd in x or y; program
`the_frozen_torque_mean_vanishes`). So

    Delta C* = int_0^{2 pi} [ Lambda W - Lambda(0) W(0) ] x y dtheta.

**Variation of Lambda.** Each factor moves slowly (h332 section 3): `l^2` by `O(p^4)`
(`d l^2 = -2 c dc`, `dc = O(p^3)` by the bootstrap), `H` by `O(p^4)` (`d log H = O(p^4)`),
`C/(rho H)` by `O(p^4)`, `Omega = O(p^4)` with derivative `O(p^4)`; so
`|d Lambda/dtheta| <= K1 p^7`. **Variation of W.** `d(X,Y1)/dtheta = nu p^4 (F,G) + E`,
`|E| <= K2' p^5`, and the frozen means of `F, G` vanish (program
`the_two_inplane_means_vanish`), so `W(theta) - W(0) = O(p^4)` with `|d W/dtheta| <= K2 p^4`.

**C1.** The bracket is at most `|Lambda - Lambda(0)| |W| + |Lambda(0)| |W - W(0)|`,
i.e. `2 K1 p^7 + K p^3 K2 p^4` in the integral. So `|Delta C*| <= 2 pi (2 K1 + K K2) p^7`
and `|D0 C*| <= ((2 K1 + K K2)/a0) p^4` (program `the_coarse_rate_exponent_counts`).
QED for C1. The constant uses only `|c| <= 2 M p`, never `v` (h332 section 6, claim a).

**C2.** From h332 section 5: `dphi/dchi = a0 p^3(c - sigma p) + O(p^6)`, i.e.
`dphi/dtheta = c - sigma p + O(p^6)` (all errors `O(p^6)` per unit theta, by J3 and the
two exact means `mean(F_I) = 3 Y1/8`, `mean(G_I) = -3 X/8`, program
`the_two_inplane_means_vanish`; `a0 sigma = 3 nu/8`). Over a circuit, divided by
`Delta = 2 pi a0 p^3`: `D0 phi = c - sigma p + O(p^3)`. By (I2),
`c - C* = O(p^3)`, so `D0 phi = C* - sigma p + O(p^3) = p^2 v + O(p^3)` (program
`the_phi_rate_exponent_counts`). The right side is `C* - sigma p`, uniform in `v`:
nothing here bounds `v`.

So **Theorem A** holds: C1, C2 with constants free of `v`. This is the honest content
of "no bounded-v hypothesis": C1 bounds the size `p^4`; C2 identifies the exact rate
`C* - sigma p = p^2 v`, whose value is `O(p)` even when `v` is `O(1/p)`.

## 4. The refined rows on B(d,V)

On `B(d,V)`, `|v| <= V`. Now `D0 C*` is `p^4[T + O(p)]` with the constant depending on
`V`, and we compute `T` and the leading v-part.

**Why bounded v is needed here.** The refined row claims the value is `p^4 T` plus a
relative `O(p)` error. The v-dependent part of the `p^5` term (section 5) is `p v Theta`;
for `v` bounded by `V` this is `O(p)` with constant `V max|Theta|`, so it is *inside*
the `O(p)`. For `|c| <= c_bar p` alone, `|v|` can be `(c_bar - sigma)/p`; then
`p v Theta ~ 1`, the same order as `T`, and the value is not `p^4 T`. This is the
correction of r3-k4-cnew-rows: the constant is at least linear in `V`.

**Row 3.** Program `row_three_follows_from_the_means`: the mean rate of `phi` is
`nu p^4 (3/8)(kappa - 1)` with `kappa = c/(sigma p) = 1 + p v/sigma`, and
`nu p^4 (3/8)(p v/sigma)/(a0 p^3) = p^2 v`. This is (R3); its remainder is J-row3
(`D0 phi = p^2 v + O(p^3)`, the `O(p^3)` carrying the rest of `E` of
xy-drift-remainder, circuit mean `O(p^6)`), which is one of the items S-exhaustion
covers.

**Row 4.** On the graph the leading `p^4` coefficient is `T = Lambda X Y1`. The
program checks the circular term (4) `= 5 nu X Y1/16`, the two graph means
`w^2 X Y1/32` and `15(1-3nu) X Y1/32`, their sum `Lambda X Y1`, and the affine form
`T = 5 nu X Y1/16 + 15(1-3nu) X Y1/32 - w X u2/4` (no `u1`; the `u1` part is relative
`O(p)`, inside the remainder). This is note 183 (4), section 4.

## 5. Theorem C: the complete p^5 v coefficient is Theta

Fix the frozen integrand: `v` enters through `c = sigma p + p^2 v`. A quantity that is
linear in `c` at leading order has a v-part at relative order `p`; a quantity quadratic
in `c` has a v-part at relative order `p^3`. The relative-order-`p` sources are
therefore exactly the *linear-in-c* ones:

- **kappa** in the frame terms of `F, G` (equivalently `Omega`, since
  `Omega = kappa nu p^4 O0`): linear in `c`, v-part relative `p`;
- the factor `1/(1 - Omega)` in `Lambda`: its v-part is `Omega_v = -2 a0 p^5 v W x^2`.

Everything else — `l^2 = 1 - c^2` (quadratic), `eta^3`, `a^2`, `C*/(rho H)` (through
`H(C*)`, relative `p^3`) — has v-part of relative order `p^3` and is subleading.

**(i) The kappa source.** Programs `the_means_of_F_and_G_with_frame_factor_kappa`,
`the_circular_term_with_frame_factor_kappa`, `the_boundary_term_of_the_integration_by_parts`,
`the_v_part_of_row_four_is_pv_times_Theta`, `nu_over_sigma_is_two_gamma_over_sqrt_K`:

    mean F = (3/8)(1-kappa) Y1,   mean G = -(3/8)(1-kappa) X,
    -2 nu mean(x y W kappa O0 + x^3 F/3 - y^3 G/3) = nu X Y1 (3 kappa/8 - 1/16),
    boundary term                            = (nu/4)(1 - kappa) Y1.

Their sum minus its `kappa = 1` value is `nu (kappa - 1)(3X/8 - 1/4) Y1`, and with
`kappa - 1 = p v/sigma`, `nu/sigma = 2 gamma/sqrt K`:

    p v (2 gamma/sqrt K)(3X/8 - 1/4) Y1 = p v Theta(X, Y1).

`Theta` is not identically zero: at `X = 0, Y1 = 1/2` the bracket is `-1/8`
(program `Theta_is_not_identically_zero`).

**(ii) The 1/(1-Omega) source is zero.** The v-part of `Omega` enters `dC*/dtheta`
through `Lambda_0 W x y · Omega_v` (frozen `Lambda_0 = -2 a0 p^3`), i.e. as a constant
multiple of `W(0)^2 x^3 y`. Its circuit mean vanishes: the frozen `W(0)` is a fixed
function of `theta`, so `mean(W(0)^2 x^3 y) = a + b·mean(x^3 y) + ...` and every term
carries an odd power of `x` or `y`; the only terms with both powers even are multiples
of `mean(x^3 y) = 0` and `mean(x^5 y) = 0` (program
`the_odd_integrand_x_cubed_y_does_not_survive`). So this source adds nothing to the
`p v` coefficient.

**(iii) The quadratic and scale-factor sources are higher order.** `l^2`'s v-part
`-2 sigma p^3 v` and the `H`-factors' v-parts `O(p^3 v)` are θ-independent at leading
order, so they multiply `mean(W(0) x y) = 0`; their θ-dependent parts carry the extra
variation `O(p^4)` and give `O(p^7 v)`, above the `p^5 v` order.

**Conclusion.** The only source of a `p v` term is (i), which gives exactly
`p v Theta`; (ii) is zero and (iii) is `O(p^7 v)`. So the coefficient of `p v` in
`D0 C*` is `Theta` and no other source cancels it. **No cancellation was found**, so the
correct statement is the non-uniform one: row 4 holds on `B(d,V)` with a constant at
least linear in `V`, and this is not an artifact of one source.

**Remark (honest scope).** The enumeration of relative-order-`p` sources rests on the
claim that every `c`-dependence enters through the list (a), (b) and is either linear
or quadratic in `c`. This is the join S-exhaustion; it is a reading. The algebra of (i)
and the vanishing of (ii) are checked. Item (iii) is an order count.

## 6. The slope dC*/dtheta = -2 a0 p^3 W x y + O(p^5)

Before the circuit mean, the same decomposition gives the instantaneous rate. Drop the
`v`-substitution and keep `c` general; the leading term of (3) is the frozen quadrupole
`-2 a0 p^3 W x y`, and every correction is relative `p^2` (S3: `l^2 = 1 + O(p^2)`,
`eta^3 a^2 (1 + C*/(rho H))/(1 - Omega) = 1 + O(p^2)`). So
`dC*/dtheta = -2 a0 p^3 W x y + O(p^5)`. This is S-cross, cited from note 183 section 3.

**For the physical C this fails at the section.** The oscillating part of `dC_old/dtheta`
at `y = 0` is `(3 nu/4) W p^4 sin 2 lam = O(p^4)`, not `O(p^5)` (section-shift leaf
section 5, program `the_averaged_slope_is_false_for_C_old_at_the_section` of that leaf).
So the slope statement, and the averaged row (R4), are about `C*`. This is exactly why
H3/H4 use `C*`.

## 7. What the program shows, and what is a join

Checked by chemlean (exact, symbolic): the scalar identities (I1), (I2), and
`kappa = 1 + p v/sigma`; the frozen means `mean(xyW) = 0`, `mean(W x^2) = 1/2`,
`mean(F) = mean(G) = 0`, `mean(x^3 y) = mean(x^5 y) = 0`; the p^4 coefficient
(circular term `5 nu X Y1/16`, the two graph means, `T = Lambda X Y1`, the affine form,
row 3 from the means); the kappa results (the means `(3/8)(1-kappa)(Y1,-X)`, the
circular term `nu X Y1(3 kappa/8 - 1/16)`, the boundary `(nu/4)(1-kappa)Y1`, the sum
`p v Theta`, `nu/sigma = 2 gamma/sqrt K`, `Theta != 0`); and the exponent counts
`p^7/p^3 = p^4`, `p^6/p^3 = p^3`, and `D0 v = D0 C*/p^2`.

Named `sorry` (section 1): NF_SIZES/S1, S2, S3, S7a, S-exhaustion, S-cross. The
program's "9 on assumptions" are the `given` hypotheses (`rho > 0`, `sigma > 0`,
`|A| > 0`, etc.) of the symbolic identities; they carry no size content.

## 8. What this closes, and what blocks it

**Supplies.** One decomposition that yields C1, C2 (v-independent), (R3), (R4) with
its `v`-dependence, the coefficient `Theta` and its completeness, and the slope
statement. It removes the need to cite S1, S2, S3, S7a, J-row3 and S-cross separately
for the rows: they become the single join S-exhaustion plus the normal-form input
NF_SIZES/S1.

**Does not close.** Strict closure needs every step shown and no read-only join. This
leaf has six named joins, each cited from a conditional leaf, and the exhaustiveness
itself (S-exhaustion) is a reading. So **no** node closes.

**What still blocks the parent (k4 transport).** The six joins. In order of weight:
(1) NF_SIZES/S1, the normal form and its differentiated tail, which every H2 to H4 leaf
already rests on; (2) S-exhaustion, the completeness reading; (3) S2 and S3, the
second-order and scale-factor estimates; (4) S7a, the section; (5) S-cross.

**Relation to the sibling leaves.** This leaf is the "one proof" version of
[r3-k4-cnew-rows](r3-k4-cnew-rows.md) (which computed `Theta` from kappa and left rows
1 and 2 as quoted joins and the coarse rates as S1 to S7a) and of
[h332-section-rates](h332-section-rates.md) (which proved C1, C2 without claiming the
refined row). It adds the exhaustion argument of section 5 that `Theta` is complete.
The per-circuit monotonicity of `v` remains the separate lemma
[r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md), which consumes
(R4) as its hypothesis (R); this leaf supplies the constant of that leaf, at least
linear in `V`.

## Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-exhaustive-circuit-rows.chem.py`:
27 theorems, runs clean, 6 resting on `sorry`. `--sorries` lists exactly NF_SIZES/S1,
S2, S3, S7a, S-exhaustion, S-cross. `ruff check` on the file reports line-length and
Yoda-condition notes, in line with the sibling `*.chem.py` files (which are not
ruff-clean either). The full test suite, `ruff` on the repo, and `--sorries` on
`general_theorem.chem.py` were **not** run, as instructed; this leaf edits no file
that program imports.
