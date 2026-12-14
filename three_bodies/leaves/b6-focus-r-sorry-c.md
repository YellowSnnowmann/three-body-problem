# b6-focus-r-sorry-c: sorry C (equal-mass circular order) -- verdict, strongest route, blockers

Serves the exact child **sorry C** of node **R** of [LEAF_B.md](../../LEAF_B.md) (residual
**r45**): *the equal-mass circular order*. This leaf judges the three attempts
[a1](b6-focus-r-sorry-c-a1.md), [a2](b6-focus-r-sorry-c-a2.md),
[a3](b6-focus-r-sorry-c-a3.md) and keeps the strongest sound route. Program:
[b6-focus-r-sorry-c.chem.py](b6-focus-r-sorry-c.chem.py), **39 exact theorems, no `sorry`, no
float**, ruff and format clean (section 6).

**Status: reduced, `strict_closed = false`.** The exact claim has two clauses, and they must
be kept apart:

1. **The order (S2).** `E = Z0 + O(R^-9/2)`, hence
   `e(R) = |Z0| (1 + O(R^-3/2))` with `|Z0|/(mu3 (a/R)^3) in [4 sqrt2/3, 3]`, planar. This is
   **proved-conditional** on the outer inputs (O1)-(O6) and the hand analysis of
   [sorry A](r2-g6-r-circular-sorryA-averaging-remainder.md) section 7.1. It uses **no N1 and
   no N2**. Section 2.1.
2. **The all-orders mean (S3).** The `phi`-mean of `E` is `O(R^-M)` for every `M`. This is
   **not proved**. It is **reduced** to the single analytic averaging lemma **N1** plus the
   composition **N2**; N1 is a theorem of real analysis (small divisors, Cauchy estimates,
   uniform remainders), not an algebraic identity, and no in-repo proof exists. This is the
   precise blocker. Section 2.2.

Two corrections are load-bearing. First, the parent's "so" is not a valid implication: a
small **mean** of `E` says nothing about the size of its **oscillation**. S2 follows from the
finite-order osculating statement, not from S3. Second, the literal pointwise all-orders
form `E = E_osc + O(R^-M)` (with `E_osc` the leading oscillation) is **not** what N1/N2 give
and is established only to `M = 9/2`; the total is `E = Z0 + O(R^-9/2)`, and only the mean is
all-orders small. Neither clause is dropped or weakened below. Section 0 and 2.3.

## 0. The exact child, with both clauses

The parent ([b4-x-integration-r-node](b4-x-integration-r-node.md) section 5) writes sorry C
as:

> the mean eccentricity vector stays zero beyond every finite order, so
> `e(R) in [(4 sqrt2/3), 3] mu3 (a/R)^3 (1 + O(R^-3/2))` (planar).

The setting is r6's planar circular limit: `m1 = m2`, `d = (m2 - m1)/m = 0`, inner
eccentricity vector `E(t) -> 0` (`E_inf = 0`), inner semi-major axis `a(t) -> a_inf > 0`,
outer orbit the parabolic escape, `R ~ c0 t^(2/3)`, `Omega = theta' = O(R^-2)`. Write
`mu3 = m3/m`, `c = mu3 (a_inf/R)^3`, `z = e^(i phi)`, `w = e^(i theta)`, `u = phi - theta`.
By r6 (3.3),

    Z0 = c [ -(1/2) z + (9/4) z^-1 w^2 + (1/4) z^3 w^-2 ] = c w g(u),
    g(u) = -(1/2) e^(iu) + (9/4) e^(-iu) + (1/4) e^(3iu).                        (0.1)

The one sentence packs three statements, and only two are claims of the child:

* **S2, the order.** `E(t) = Z0(t) + O(R^-9/2)`, hence
  `e(R) = |Z0| (1 + O(R^-3/2))` with `|Z0|/(mu3 (a_inf/R)^3) in [4 sqrt2/3, 3]`.
* **S3, the all-orders mean.** The `phi`-mean `<E>(t) = O(R^-M)` for every `M`, i.e. the
  averaged eccentricity vector is zero beyond every finite order.
* **S1, the literal pointwise all-orders total.** `E(t) = Z0(t) + O(R^-M)` for every `M`.
  This is stronger than S2 and is **not** the content of N1/N2; it is not claimed here.

The join "mean small, **so** order bounded" is false as written: write
`E = <E> + (E - <E>)`; a bound on `<E>` gives no bound on `E - <E>`. The order S2 is an
**osculating** finite-order statement. S3 is a statement about the average, and neither
implies the other. The child as stated contains both; this leaf proves S2 conditionally and
reduces S3, so nothing is weakened.

## 1. Judgment of the three attempts

| Attempt | Strongest sound content | Limit |
| --- | --- | --- |
| **a1** | 34 theorems, no `sorry`. The full exponent table with every equality case, the backward Gronwall with `theta = 0`, `1/2`, `b = 0`, the two-sided assembly, the equal-mass necessity, non-resonance, and the spatial degeneracy. Correctly separates the total (`Z0 + O(R^-9/2)`) from the mean (all-orders small). | Concludes the order is proved-conditional but still records the all-orders mean as open; its finite-order chain is a citation of sorry A, not the exact cancellation written out. |
| **a2** | 13 theorems, no `sorry`. The sharpest finite-order chain: equation (5.1), the exact cancellation `E = Z0 - int rest` (the auxiliary `Z1` cancels in the physical remainder), `rest = O(R^-6)`, tail `R^-9/2`. Shows `Z1` has a nonzero `R^-9/2` first harmonic and correctly says it cancels physically, so the physical `R^-9/2` coefficient is not shown either way. | Its status "proved-conditional for the order" is right; the all-orders mean is only identified with N1. |
| **a3** | 11 theorems, no `sorry`. The cleanest disambiguation of S2/S3, the proof that the parent's "so" is not the route, and the exact statement of N1 as the blocker. Every equality and degenerate case listed. | Does not write the `Z1` cancellation as explicitly; its finite-order theorem is a read join through sorry A. |

**Verdict on the three.** a3 is the base for the logical split: it is the only attempt that
states plainly that the parent's "so" is false and that the order comes from the osculating
finite-order statement. a2 supplies the sharpest finite-order proof chain (the exact
cancellation and the `R^-6` remainder). a1 supplies the widest exact bookkeeping (the
exponent table, the Gronwall equality cases, the spatial degeneracy). No attempt contains a
mathematical error. The one overstatement to correct is present in all three headlines in
different words: the total is `E = Z0 + O(R^-9/2)`, not `E = Z0 + O(R^-M)` for every `M`;
only the mean is all-orders small. The canonical note keeps S2 and S3 separated and both
unweakened.

## 2. The strongest sound route

### 2.1 S2, the order, by finite-order removal

**Theorem (S2; proved-conditional on (O1)-(O6) and sorry A section 7.1).** Planar, equal
masses, `E_inf = 0`, `a -> a_inf`, and the outer inputs (O1)-(O6). There is `R_0` such that
for `R >= R_0`

    E = Z0 + O(R^-9/2),      e(R) = |Z0| (1 + O(R^-3/2)),
    |Z0| / (mu3 (a_inf/R)^3) in [4 sqrt2/3, 3].

*Proof chain.* This is the `d = 0` case of Theorem A of sorry A.

1. **A priori bound.** Sorry A section 6, Step 1: at `d = 0` the octupole mean `M` vanishes,
   `Z2 = 0`, the ledger is `g <= g_1 R^-3`, and the reversed Gronwall gives
   `|E| <= 2 g_1 R^-3`. The equality case of the closure is harmless: `M <= theta M + b`
   with `theta <= 1/2` gives `M <= 2b`.
2. **Exact remainder identity.** Put `Ztot = Z0 + Z1 + Z2 + Z3`, `Et = E - Ztot`. Sorry A
   equation (5.1) is exact:
   `Et' = M + rest - d(Z1+Z2+Z3)/dt`, with
   `rest = sum_{j=1}^3 (Phi_j - Phi_j^0) + Phi_{>3} - delta[Phi_1^0 + Phi_2^{0,osc} + Phi_3^0 - dZ0/dt]`.
   Since `E -> 0` and `Ztot -> 0`, `Et -> 0`, so `Et = -int_t^inf Et'`. The total derivative
   integrates to `-(Z1+Z2+Z3)(t)` and cancels against `Ztot`. At `d = 0`, `M = 0`, so
   `E = Z0 - int_t^inf rest ds` exactly. The auxiliary `Z1` is not in the physical remainder.
3. **Size of `rest`.** Insert the a priori `|E| <= 2 g_1 R^-3` and `eta = O(R^-3)` from (O5),
   so `eps = |E| + |eta| = O(R^-3)`. The Lipschitz bound (3.1) of sorry A gives
   `sum (Phi_j - Phi_j^0) = O(R^-6)`; `delta = O(R^-3)` and the bracket is `O(R^-3)`, so the
   `delta` term is `O(R^-6)`; the Taylor remainder is `Phi_{>3} = O(R^-6)`. Hence
   `|rest| <= C R^-6`.
4. **Tail integral.** The clock (2.1) of sorry A gives `int_t^inf R^-m ds <= J_m R^-(m-3/2)`.
   With `m = 6`, `int_t^inf |rest| ds <= C J_6 R^-9/2`. Hence `E - Z0 = O(R^-9/2)`.
5. **The rate.** `|Z0| = c|g|`, `c = mu3 (a_inf/R)^3`, and `|g| >= 4 sqrt2/3`. The reverse
   triangle inequality gives `|Z0| - O(R^-9/2) <= e(R) <= |Z0| + O(R^-9/2)`; dividing by
   `|Z0|` uses `|g| >= 4 sqrt2/3 > 0`. The relative error is `R^-9/2 / R^-3 = R^-3/2`. ∎

**What it uses and does not use.** It uses (O1)-(O6), the exact quadrupole series, (5.1),
and the hand inequalities and integrals of sorry A sections 3-6. It uses **no N1 and no N2**.
`a(t) - a_inf = O(R^-3)` by (O5) is inside `O(R^-3/2)`. This is the exact child content the
parent consumes. It is **conditional**: (O1)-(O6) and section 7.1 are read joins, not
re-proved here.

### 2.2 S3, the all-orders mean, reduced to N1

**S3.** `| <E>(t) | = O(R^-M)` for every `M`.

**N1 (analytic; open).** For every `N` there are an equivariant near-identity change of
variables on `(E, phi, a)` and the outer variables, and a normal form `E~' = F_N(E~, slow)`
with `F_N(0, slow) = 0`, `F_N` odd in `E~`, `|dF_N/dE~| <= C R^-3`, and a uniform remainder
`|r_N| <= C_N t^-(2+N)` along the circular-limit orbit.

**N2 (bookkeeping).** `E_inf = 0` gives `E~ -> 0`, and `E = E~ + (oscillating part)`, the
first-order part equal to (0.1) up to relative `O(R^-3/2)`.

**Closure (proved; program).** Let `u = E~`. Then
`u' = F_N(u) + r_N`, `|F_N(u)| <= L(t)|u|`, `L(t) <= C t^-2`, `|r_N| <= C_N t^-(2+N)`, and
`u -> 0`. With `M(t) = sup_{s>=t}|u(s)|`,

    M <= (C/t) M + C_N t^-(1+N)/(1+N);      M <= theta M + b, theta <= 1/2  =>  M <= 2b.

For `t >= 2C`, `|E~(t)| <= 2 C_N t^-(1+N)/(1+N)`. Choosing `N` gives `E~ = O(R^-M)` for every
`M`, hence `<E> = O(R^-M)` for every `M`, since the oscillating part has zero fast mean at
each finite order. This is S3 conditional on N1 and N2.

**Exponent table (S3 needs every `N`).**

| `N` | forcing `r_N` | mean in `t` | mean in `R` | relative to `R^-3` |
| --- | --- | --- | --- | --- |
| 0 | `t^-2` | `t^-1` | `R^-3/2` | worse |
| 1 | `t^-3` | `t^-2` | `R^-3` | equal (degenerate) |
| 2 | `t^-4` | `t^-3` | `R^-9/2` | `R^-3/2` |
| `N` | `t^-(2+N)` | `t^-(1+N)` | `R^(-(3/2)(1+N))` | `R^(-(3/2)(N-1))` |

`N = 0` is insufficient; `N = 1` is the equality boundary (mean `R^-3` equals the
oscillation `R^-3`); `N = 2` is the first strict order and is exactly the finite-order route
of section 2.1. S3 needs all `N`.

### 2.3 Why N2 does not give S1, and the correct two statements

The all-order composition **does not follow**. `E~ = O(R^-M)` makes the normal-form variable
small; it does not make the entire oscillating part beyond `Z0` small. Two facts show this.

* The auxiliary `Z1` has a nonzero `(k, m) = (1, 0)` first harmonic. With `nu = c'/c = -3R'/R`,
  `Z1_(1,0) = (i/1)(-1/2) c nu = -(i/2) c nu = i sigma (3/2) mu3 R' R^-4`, of modulus
  `(3/2) mu3 R' R^-4 = O(R^-9/2)`, independent of `Omega`. It is checked exactly in the
  program. This coefficient **cancels in the physical remainder** `E - Z0`, so it does not
  by itself make the total `R^-9/2` nonzero.
* The physical `R^-9/2` term is `-int_t^inf rest`, of size `R^-9/2`. Its nonvanishing is not
  shown; the float evidence in sorry A section 8 is quoted only as a guess and nothing rests
  on it.

So the honest total statement is `E = Z0 + O(R^-9/2)`. The pointwise all-orders form S1 would
require the second-order quadrupole coefficient at `R^-9/2` to vanish, which nothing shows
either way. The correct all-orders target is the **mean**, S3, not the total. This correction
does not weaken the child: the child's mean clause is S3, and its order clause is S2.

## 3. Every equality and degenerate case

1. **Equal masses `d = 0` (the hypothesis).** Even tidal degrees carry `a_m^j - b_m^j = 0` at
   `a_m = b_m = 1/2`; odd degrees carry `-(a_m^j + b_m^j) = -2(1/2)^j != 0`. Odd degrees have
   no secular source at `E = 0` by the parity count (r6 section 4.3), so no degree does.
   Program: `equal_masses_turn_off_every_even_degree_and_keep_every_odd_degree`. This is
   exactly where `d = 0` enters.
2. **`d != 0` (not the child).** The averaged octupole rate at `E = 0` is
   `-(15i/16) d mu3 n (a/R)^4 e^(i theta)`, nonzero, and the mean order is `R^-5/2`, which is
   **larger** than `R^-3`. Program:
   `a_nonzero_mass_difference_gives_a_nonzero_octupole_constant_term`,
   `the_unequal_mass_octupole_order_is_five_halves_and_larger_than_r_minus_3`. The reduction
   proves the equal-mass case and not more.
3. **Lower-bound equality `cos 2u = 5/9`.** `|g|^2 = (9/4)(c - 5/9)^2 + 32/9`; the minimum
   `32/9` is at `c = 5/9`, which is **interior**. Program:
   `the_completed_square_has_the_sharp_minimum`,
   `the_lower_bound_is_32_over_9_and_its_equality_is_unique`.
4. **Upper-bound equality `cos 2u = -1`.** `36 - (9c^2 - 10c + 17) = (1 + c)(19 - 9c) >= 0`
   on `[-1,1]`; the maximum `9` is at the **endpoint** `c = -1`. Program:
   `the_upper_bound_is_9_and_its_equality_is_unique`.
5. **Nonvanishing and the old constant.** `|g|^2 >= 32/9 > 0`, so the relative error divides
   everywhere; `9/4 < 32/9 < 9`, so `3/2` is valid but not sharp. Program:
   `the_oscillation_never_vanishes_in_the_plane`,
   `the_old_constant_is_valid_but_not_sharp`.
6. **Coverage of `[-1,1]`.** `(1+c)/2 >= 0`, `(1-c)/2 >= 0`, sum `1`; every `c in [-1,1]` is
   `x^2 - y^2` on the circle. The choice of real roots is a hand join. Program:
   `the_parameter_interval_is_covered`.
7. **`sigma = +-1` (prograde/retrograde).** `Z0` is the same; every `Z1` coefficient carries
   one factor `sigma`, so the sign flips and the modulus does not. Program:
   `the_sign_of_sigma_flips_the_z1_coefficient_and_not_its_modulus`.
8. **`h_inf = 0` (radial outer) or `h_inf != 0`.** Only (O1)-(O6) are used, and they hold in
   both cases; `(O2)` bounds `|Omega|`, not `h_o`. The modulus `|Z0|` depends on
   `u = phi - theta` only. `Omega = 0` keeps the `Z1` first harmonic nonzero, but that term
   is auxiliary. Program:
   `the_first_harmonic_of_z1_is_pure_imaginary_and_independent_of_omega`,
   `the_other_z1_coefficients_have_the_listed_slow_rates`.
9. **`a_in != a_inf`.** `a_in/a_inf - 1 = O(R^-3)` by (O5), inside the relative `O(R^-3/2)`
   error. Program: `the_a_in_correction_is_inside_the_relative_error`.
10. **Non-resonance.** The frequencies `n`, `n - 2 Omega`, `3n - 2 Omega` stay `>= n/2` when
    `|Omega| <= n/4`, which `Omega = O(R^-2)` gives for large `R`; a zero `n - 2 Omega` would
    need `Omega = n/2`, outside the strip. Program:
    `the_three_frequencies_stay_above_half_the_inner_frequency`,
    `a_resonance_would_need_omega_half_of_n`. This is the input both the finite removal and
    N1 need.
11. **`m3 = 0`.** The forcing is zero and `E` is constant; `E_inf = 0` gives `E = 0`. The
    bounds hold with `mu3 = 0`. Trivial degenerate case.
12. **`E = 0` exactly at finite `R`.** Impossible for large `R` in the circular limit:
    `e(R) >= (4 sqrt2/3 - o(1)) c > 0`. So `phi` stays defined and the leading order is not
    degenerate.
13. **`R' = 0`.** A turning point or a positive-speed escape; outside the child. (O1) gives
    `R' > 0` for the zero-speed parabolic escape, and the parent excludes positive-speed
    escapes (F2).
14. **The exponent boundary.** `N = 0` insufficient; `N = 1` the degenerate equality case;
    `N = 2` the first sufficient order; S3 needs every `N`. Program:
    `order_zero_and_one_do_not_beat_the_oscillation`,
    `order_two_is_the_first_that_beats_the_oscillation`,
    `the_time_radius_conversion_gives_three_halves`.
15. **The Gronwall equality cases.** `theta = 1/2`, `M = 2b` attains the factor `2`;
    `theta = 0` gives `M <= b`; `b = 0` forces `M = 0`; the threshold is `t >= 2C`. Program:
    `the_closure_equality_case_is_attained`, `the_zero_share_case_is_stronger`,
    `the_zero_forcing_case_forces_zero`,
    `the_gronwall_threshold_is_t_at_least_twice_the_constant`.
16. **The spatial case.** Not covered by the child. The planar lower bound is **planar-only**:
    the spatial oscillation modulus squared is
    `9 a^2 X^2 + (10a - 24a^2) X + (1 - 4a)^2`, `a = sin^2 iota`, `X = cos^2(phi - theta)`
    ([b4-r-return-forced-eccentricity-sorries](b4-r-return-forced-eccentricity-sorries.md)
    section 7), which reduces to the planar quadratic at `a = 1` but **vanishes** at
    `a = 1/4`, `X = 0`, below `32/9`. Program:
    `the_planar_polynomial_is_the_spatial_polynomial_at_a_equal_one`,
    `the_spatial_oscillation_can_vanish`,
    `the_planar_lower_bound_does_not_extend_to_space`. A spatial all-orders mean needs the
    moving plane and the non-zero quadrupole torque at `E = 0`; it is a separate analytic
    problem and is not claimed.
17. **The literal all-orders total (S1).** Established only to `M = 9/2`; for `M > 9/2` it
    would need the second-order coefficient to vanish, which is not shown. Program:
    `no_fixed_exponent_is_beyond_every_M`. The correct all-orders target is the mean.
18. **The exchange symmetry.** At `m1 = m2`, `q -> -q` sends solutions to solutions with
    `E -> -E`, `lambda -> lambda + pi`, and fixes `a`, `R`, `theta`; the pair force is odd and
    the force on `Y` is even. The averaged normal form is therefore odd in `E~`, giving
    `F_N(0) = 0`. The symmetry alone is **not** the result: the orbit is not invariant under
    it, and `E_inf = 0` (plus the Gronwall) is what puts the orbit on the formal invariant
    set. This is a hand join (J4).

## 4. The exact blockers

- **B1, N1.** Finite-order equivariant averaging with a uniform remainder
  `|r_N| <= C_N t^-(2+N)` for every `N`, along the circular-limit orbit. This is an
  inequality between analytic functions (solve the homological equation on the non-zero
  harmonics with small divisors `n`, `n - 2 Omega`, `3n - 2 Omega`; bound the near-identity
  map and remainder by Cauchy estimates). It is not an algebraic identity. Chemlean checks
  exact algebra and first-order ODE signs (`lasts`, `gronwall`); it has no rule for uniform
  remainder estimates under a change of variables. No in-repo proof exists. This is the
  precise blocker for S3.
- **B2, N2's all-order composition.** `E~ = O(R^-M)` does not give `E = Z0 + O(R^-M)`. The
  auxiliary expansion has a genuine `R^-9/2` order (the `Z1` first harmonic, which cancels
  physically), and the physical remainder `-int rest` is `R^-9/2` and is not shown to vanish.
  So the literal S1 is open. The correct all-orders statement is the mean S3.
- **B3, the finite-order route is conditional.** S2 rests on the outer inputs (O1)-(O6) and
  the hand analysis of sorry A section 7.1. Those are read joins. Even the order theorem is
  therefore conditional, not strict.
- **B4, the spatial case.** The planar lower bound is planar-only; the spatial all-orders
  mean (moving plane, non-zero quadrupole torque at `E = 0`) is not covered.

## 5. Sources, read status, joins

| Source | Status |
| --- | --- |
| [b6-focus-r-sorry-c-a1](b6-focus-r-sorry-c-a1.md), `-a2`, `-a3`, and their programs | **read in full** |
| [b4-x-integration-r-node](b4-x-integration-r-node.md) (the parent, sections 1, 2, 5, 9) | **read in full** |
| [r6-forced-eccentricity](r6-forced-eccentricity.md) | **read in full** |
| [r2-g6-r-circular-sorryC-equal-mass-all-orders](r2-g6-r-circular-sorryC-equal-mass-all-orders.md) and program | **read in full** |
| [r2-g6-r-circular-sorryA-averaging-remainder](r2-g6-r-circular-sorryA-averaging-remainder.md) | **read** sections 0, 2, 5, 6, 7, 8, 9; sections 1, 3, 4 read through their summaries and the program |
| [b4-r-return-forced-eccentricity-sorries](b4-r-return-forced-eccentricity-sorries.md) | **read** section 7 formula and section 2 corrections (excerpts); not read in full |
| `r1-parabolic-asymptotics`, [r2-g6-r-circular-sorryB-parabolic-outer-orbit](r2-g6-r-circular-sorryB-parabolic-outer-orbit.md) | **not read here**; (O1)-(O6) are quoted through sorry A |
| notes 41, 125, 129, 130, 132, 178, 179, 182; Arnold, Neishtadt, Sanders-Verhulst, Kozai, Lidov | **not read**. Named only as the kind of result N1 is; nothing rests on them |

Joins made by reading, checked by no program:

* **J1.** The outer inputs (O1)-(O6) of sorry A section 2 (from r1 and the sorry-B leaf):
  `R' > 0`, `|R R'^2 - 2K| <= c2/R`, `theta' = Omega = h_o/R^2` with `|h_o| <= H`,
  `|R'' + K/R^2| <= K/(2R^2)`, `|Omega'| <= C_W R^-5 + 2H sqrt(5K/2) R^-7/2`,
  `|a_in/a_inf - 1| <= c_a R^-3`, `|E| <= c_E R^-3/2`.
* **J2.** r6's identities: the tidal force, `E' = (1/kappa)[2(v.f)q - (q.v)f - (q.f)v]`, the
  quadrupole and octupole Fourier series (3.1), (3.2), and (3.3).
* **J3.** Sorry A equation (5.1) and its hand estimates, the clock
  `int_t^inf R^-m <= J_m R^-(m-3/2)`, the reversed Gronwall, and section 7.1.
* **J4.** The symmetry action `q -> -q` and the equivariance of the averaged normal form
  (sorry-C source section 2).
* **J5.** Planarity of the child and units (`kappa = a_inf = 1` in sorry A, restored by
  dimension).
* **J6.** `R ~ c0 t^(2/3)`, so `t^-(1+N) = c0^(1+N) R^(-(3/2)(1+N))`.
* **J7.** N1 and N2 are analytic statements about limits and uniform remainders; no program
  checks them.
* **J8.** The spatial quadratic of section 7 of the forced-eccentricity sorries leaf.

No outside paper was opened. Nothing rests on an unread paper. No float is used as proof.

## 6. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run ruff check three_bodies/leaves/b6-focus-r-sorry-c.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-r-sorry-c.chem.py
uv run chemlean three_bodies/leaves/b6-focus-r-sorry-c.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-r-sorry-c.chem.py
```

Recorded exactly: `ruff check` reports `All checks passed!`; `ruff format --check` reports
`1 file already formatted`. Both `chemlean` calls report
`ok (39 theorems; resting 26 on assumptions)` and print the `@main` line

    sorry C: order E = Z0 + O(R^-9/2) and e = |Z0|(1 + O(R^-3/2)),
    |Z0|/(mu3 (a/R)^3) in [4 sqrt2/3, 3], conditional on (O1)-(O6); the all-orders mean is
    reduced to the analytic averaging lemma N1 (with N2); no sorry

`--sorries` prints the same line and lists **no** `to show:` entry: the program has no
`sorry`. The 26 "assumptions" are the `given(...)` hypotheses of the conditional algebra,
not gaps. No float. `general_theorem.chem.py --sorries` was not run because no file there
changed.

## 7. Verdict

- **S2, the order:** proved-conditional on (O1)-(O6) and sorry A section 7.1. It needs no
  N1/N2 and gives the exact child's order with the sharp range `[4 sqrt2/3, 3]` and both
  equality cases. This is the strongest sound content the three attempts reach.
- **S3, the all-orders mean:** not proved, reduced to N1 (with N2). N1 is an analytic
  averaging theorem with a uniform remainder; it is not expressible in chemlean as it
  stands, and no in-repo proof exists. This is the precise blocker.
- **S1, the literal all-orders total:** not proved and not what the reduction gives; the
  total stops at `R^-9/2`, and only the mean is all-orders small.
- **Every equality and degenerate case** is handled in section 3; the spatial case is
  correctly left outside the child, and the planar lower bound is marked planar-only.
- **`strict_closed = false`.** The order is conditional on read joins; the all-orders mean is
  an open analytic reduction. No attempt closes the exact claim, so the residual "close N1/N2
  completely" is not met. The blockers are B1 (N1), B2 (S1/N2 composition), B3 (the
  conditional finite-order route), and B4 (the spatial case).

No existing leaf or proof was edited; no chemlean source was changed, and nothing was
committed. The exact claim is unchanged: nothing below widens a bound, drops a case, or moves
a claim to an easier exponent to make it pass.
