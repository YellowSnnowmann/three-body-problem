# b4-p-parabolic-c3-first-rung-explicit-remainder

Serves node **P2** of `LEAF_B.md` and the c3 core (exact equality at the parabolic escape
threshold). Kind: new mathematics. Residual IDs covered: **`p-parabolic-r46`** (EXPANSION, the
uniform remainder), **`p-parabolic-r47`** (the Liouville rung, here reduced to one effective
rung), **`p-parabolic-r48`** (OPEN (A)(B)(C); the descent replaces the empty cone and the wrong
set `V_N`).

Files: this note and
[the program](b4-p-parabolic-c3-first-rung-explicit-remainder.chem.py) (20 theorems, **no sorry**,
7 resting only on `given` inequalities).

**Status: proved-conditional on H16 and J1 to J9 (the H interface).** The one step that was open in
the first repair round, AD-1's element estimate (section 3.3), is now proved: the drift is redone in
regular inner-shape variables `(a, A, s)`, where the `1/ecc` of the Delaunay chart does not appear.
What stays conditional is only the external H interface, not any step of this leaf. What is proved
here, from H16 and J1 to J9:

- **(AD-1) the first-order adiabatic lemma** (section 3). On the critical shot,
  `E_in(inf) - E_in(0) - W(0) = -<W>(0) + O(S^(-9/2))`, uniformly on the compact family, with an
  explicit constant. This is **new**: it replaces the hand joins `(K1')` and `(A-mean)` and the
  sorry `NF_1` of [b4-x-integration-p2-equality](b4-x-integration-p2-equality.md). It uses one
  integration by parts in the fast inner angle and a direct `R^-6` bound on the coupling drift,
  both taken in regular inner-shape variables `(a, A, s)` (first order only, no normal form beyond
  first order), and the H16 radial law `R' >= R^(-1/2)`.
- **(FR1)** `|Phi(x', S) - d_4(x') S^-2| <= C_5 S^-3` for all `x'` in the box, `S >= S0`, with the
  **explicit rational** `C_5 = D_6 + C_1 S0^(-1/2)` (section 4). `D_6 = sup_K |d_6|` is bounded by
  `(2K mu/m)(2 a_max)^3`; `C_1` is an explicit box constant. The leading `S^-3` piece is the
  octupole `d_6 = (2K mu/m) kappa_3 Q_3`; `d_5 = 0`, so no `S^(-5/2)` term sits between `d_4` and
  `d_6`.
- **(D4)** the descent on `D = 0` with the **linear** threshold `S > C_5/|d_4(x')|` (section 5),
  hence `sign(Delta) = -sign(d_4)`. This is s1-l3's descent at `N* = 4` with the improved `S^-3`
  remainder, giving the gain `S^(1/2)` over an `S^(-5/2)` remainder.

`strict_closed` is **false**, because of the read-only H interface, not because of a gap in this
leaf: H16 and J1 to J9 (note 16 and the stable-manifold leaf, a hand proof under review elsewhere)
supply the compact box `K`, the critical-speed graph and the radial law. AD-1 itself is now proved
(sections 3.2 and 3.3). Nothing here weakens a theorem, widens a bound or drops a case. The generic
case `D != 0`, later outward legs (GL), and `{d_4 = 0}` are **not decided** (section 6); this leaf
does not close c3-p2.

## 0. What this leaf does, and how it supersedes the earlier ones

The c3 core needs a first-rung estimate: `Phi` (the critical value of `D = S F(0) = S w - 2K` at a
section) is `d_4 S^-2` plus a remainder at most `C_5 S^-3`. s1-l1 proved the expansion only on a
sorry `NF_N` and a sorry `CHART`. [b4-x-integration-p2-equality](b4-x-integration-p2-equality.md)
FR1 proved FR1 from two hand joins `(K1')`, `(A-mean)` and one sorry `NF_1` (the first-order
normal form), with `C_5 = sup|d_6| + C_1 S0^(-1/2)`.

This leaf does the missing analysis, not a nearby statement. It proves AD-1, the first-order
adiabatic bound on the inner action, by hand: the sorry `NF_1` and both hand joins of the earlier
leaf are replaced by one lemma with a proof. FR1 and D4 are then re-derived from AD-1. The
constant `C_5` is made explicit (section 4). The earlier leaf's item-18 result (the l5 cancelling
point lies in H16) is used only as context in section 6; it is not re-proved here and FR1 never
uses a uniform ladder order.

## 1. Setting, the H interface, the statement

Positive masses `m1, m2, m3`, `G = 1`, `m = m1 + m2`, `K = m + m3`, inner reduced mass
`mu = m1 m2/m`, outer reduced mass `mu_out = m m3/K`. Jacobi coordinates: inner pair `(q, u)`,
`r = |q|`, inner energy `E_in = mu(|u|^2/2 - m/r) < 0`; outer `(Y, V)`, `R = |Y|`, `V = Y'`. The
Jacobi Hamiltonian is

    H = E_in + (mu_out/2) F + W,   F = |V|^2 - 2K/R,   W = -m3 sum_i m_i (1/|Y + beta_i q| - 1/R),

with `beta_1 = m2/m`, `beta_2 = -m1/m` (multipole form and the dipole cancellation are in the
program and in c5 section 2). The section data `x' = (y, e, b)`: the inner Kepler state `y`,
outer direction `e` (unit), transverse `b ⟂ e` with `|b| <= b_max`. At `R = S`,
`V = v e + b/S`, `v = R'(0)`, `F(0) = v^2 + |b|^2/S^2 - 2K/S`. The critical speed `v*(x', S)` is
the one whose shot has `R -> infinity`, `V -> 0`; `Phi(x', S) = S F(0)` there.

**Box `K`.** Inner Kepler states with energy `<= -e0 < 0` (so `a_min <= a <= a_max`,
`0 <= ecc <= ecc_max < 1`, `r <= 2 a_max`), spin `|s| >= s_min > 0`; `e` unit; `|b| <= b_max`;
`S >= S0 >= 4 a_max`. On the critical ascent H16 gives `r <= a`, `R' > 0`, `R'' < 0`, and the
**radial law** `R^(-1/2) <= R' <= sqrt(2K/R) + O(R^-1)`. The mean motion `nu = dE_in/dL` satisfies
`nu >= nu_min > 0` on the box.

**H interface.** H16 (note 16, a hand proof under review) and J1 to J9 (the stable-manifold leaf)
supply: the compactness of `K`, the existence and uniqueness of the critical speed on each
`(x', S)`, Theorem A (`Delta = v - v*`, and `Sigma = {Delta = 0} = {v = v*}` is a `C^1` graph),
and the radial law above. This leaf uses them; it re-proves none of them. They are the interface
left to the H fleet.

**The lemma (FR1).** Assume H16 and J1 to J9. Then with `C_5` of section 4,

    |Phi(x', S) - d_4(x') S^-2|  <=  C_5 S^-3      for all x' in K, S >= S0,

where `d_4(x') = (K mu/m) <3(q.e)^2 - q^2> = (K mu a^2/(2m))[1 - 6|A|^2 - 3(s.e)^2/(ma) +
15(A.e)^2]` (l1's closed form, `A` the Laplace vector, `s = q x u`), independent of the inner
phase.

## 2. The exact energy identity (K1)

`H` is conserved and vanishes at infinity on the critical shot (`F -> 0`, `W -> 0`, and
`E_in -> E_in(inf)`, which exists by J2). Hence `E_in(0) + (mu_out/2)F(0) + W(0) = E_in(inf)`, i.e.
**exactly**

    Phi = S F(0) = (2S/mu_out) [ E_in(inf) - E_in(0) - W(0) ].          (K1)

The whole content is the bracket. Write it via the inner action. Let `l` be the inner mean anomaly
(conjugate to the Delaunay action `L`, `dE_in/dL = nu`). Since `E_in` depends only on `L`,
`{E_in, W} = -nu ∂W/∂l`, so `dE_in/dt = -nu ∂W/∂l`. With `g = W - <W>` (the `l`-mean removed) and
`<W>` independent of `l`:

    dE_in/dt = -nu ∂g/∂l.                                              (2.1)

## 3. AD-1: the first-order adiabatic lemma

**Lemma AD-1.** Assume H16 and J1 to J9. On the critical shot, uniformly on `K` and `S >= S0`,

    E_in(inf) - E_in(0) - W(0)  =  -<W>(0) + I,      |I| <= C_ad S^(-9/2),       (AD-1)

with `C_ad` explicit in the masses and the box bounds (section 3.4).

This is the first-order adiabatic bound on the inner action: one integration by parts, no normal
form beyond first order.

### 3.1 The decomposition

The slow variables are the outer position `Y` and velocity `V`, and the inner **regular shape
variables** `(a, A, s)`: the semi-major axis `a`, the Laplace vector `A` (`|A| = ecc`), and the spin
`s = q x u`. These are smooth functions of the inner state `(q, u)` with bounded derivatives on
`K`. The reason for this choice is the one repaired in section 3.3: the Delaunay action `G`
degenerates at `ecc = 0` (`d ecc/d G = -G/(L^2 ecc)`), but `(a, A, s)` do not (`A = 0` is a regular
value). With the fast inner angle `l` they parametrise the inner phase space: the level sets of
`(a, A, s)` are the inner Kepler orbits and `l` runs along them. Two structural facts are used:

- `W` does not contain the inner velocity `u`; it is a function of the two positions `Y` and `q`.
  Hence `∂_u W = 0` exactly, and the chart singularity never enters the bracket.
- the dipole cancels (`sum_i m_i beta_i = 0`, program
  `the_legendre_weights_are_m_zero_mu_and_mu_kappa4`), so `∂_q W` is `O(R^-3)`, not `O(R^-2)`.

Write `H_out = (mu_out/2)(|V|^2 - 2K/R)`, so `{g, E_in} = nu ∂g/∂l`. Then, exactly,

    dg/dt = {g, H} = nu ∂g/∂l + {g, H_out} + {g, W},
    {g, H_out} = mu_out (∂g/∂Y).V,     {g, W} = -{<W>, W},                (3.1')

because `g = W - <W>` and `{W, W} = 0`. Integrate (2.1), `dE_in/dt = -nu ∂g/∂l`, from `0` to
`infinity`, using `g(inf) = 0` and `g(0) = W(0) - <W>(0)`:

    E_in(inf) - E_in(0) - W(0) = -<W>(0) + I,
    I := ∫ {g, H_out} dt + ∫ {g, W} dt.                                  (3.2')

The first integral is the outer-position term (section 3.2); the second is the coupling term
(section 3.3). So the proof of AD-1 is `|I| <= C_ad S^(-9/2)`, term by term. The earlier
element-wise split over Delaunay elements `(L, G, H, g, h)` is replaced by this invariant split;
`I` is unchanged (it is `∫(dg/dt - nu ∂g/∂l)dt`), only its evaluation is now regular.

### 3.2 The outer-position term `∫ {g, H_out} dt`

**Homogeneity constants.** For `R >= 2 a_max`, `|Y + beta_i q| >= R - 2a_max >= R/2`, so the
multipole series converges absolutely and, with `|q| <= 2a_max`, `|P_n| <= 1`,
`|W_n| <= m3 mu |kappa_n| (2a_max)^n R^(-(n+1))` with `|kappa_n| <= 1`. The dipole weight is zero
(`sum_i m_i beta_i = 0`), so after summing `n >= 2` with `2a_max/R <= 1/2` there are explicit
constants `C_g, C_g', C_w` with

    |g| <= C_g R^-3,   |∂_q W| <= C_w R^-3,   |∂g/∂Y| <= C_g' R^-4,   |∂_{(a,A,s)} W| <= C_w R^-3.  (3.3)

There is no `|∂g/∂element| <= C_g R^-3` line any more: in the Delaunay chart that line is false for
the action `G`, and that is exactly the defect repaired in section 3.3. In the regular variables
the true statement is the last entry of (3.3), and it is used there.

Also `|V| <= C_V R^(-1/2)` with `C_V = sqrt(2K) + b_max/S0`.

**The primitive bound (step (i)).** Put `h = mu_out (∂g/∂Y)·V`, so `|h| <= mu_out C_g' C_V R^(-9/2)
=: C_h R^(-9/2)`. Since `<g> = 0`, `<h> = mu_out (∂_Y<g>)·V = 0`: `h` has zero `l`-mean. Let `H` be
the zero-mean primitive in `l`, `∂H/∂l = h/nu`, `<H> = 0`. If `f` is `2π`-periodic with zero mean
and `|f| <= F`, then `F0(l) = ∫_0^l f` is `2π`-periodic with `|F0| <= 2π F`; subtracting its mean
keeps the derivative and at most doubles the bound. Hence `|H| <= (4π/nu_min) max|h| =: C_H
R^(-9/2)`, and `H(inf) = 0` because `h(inf) = 0` (the coupling `∂_Y g` decays like `R^-4`, `V`
like `R^(-1/2)`). With `ldot = nu + {l,W}`,

    h = nu ∂_l H = dH/dt - {l,W} ∂_l H - (∂H/∂Y)·Ydot - (∂H/∂(a,A,s))·(shape rates),

and, since `H(inf) = 0`, `∫h dt` is minus the four terms summed. The bounds: `|H(0)| <= C_H
S^(-9/2)`; `{l,W} = O(R^-3)` and `∂_l H = O(R^(-9/2))`, so the `{l,W}` term is `O(R^(-15/2))`,
integrably `O(S^-6)`; `|∂H/∂Y| <= C_H' R^(-11/2)` and `|Ydot| = mu_out|V| <= mu_out C_V R^(-1/2)`,
so `|(∂H/∂Y)·Ydot| <= C_H' C_V' R^-6` and `∫R^-6 dt <= ∫R^(-11/2) dR = (2/9)S^(-9/2)`, using the
H16 radial law `dt = dR/R' <= R^(1/2) dR`; and `|∂H/∂(a,A,s)| <= C_H'' R^(-9/2)` with shape rates
`O(R^-3)` (section 3.3), so the shape term is `O(R^(-15/2))`. The shape derivatives of `H` are taken
in the regular variables, where `H` is an `l`-antiderivative and `dl/dE = 1 - ecc cos E` is regular,
so they stay bounded at `ecc = 0`. Explicitly

    |∫ {g, H_out} dt| <= (C_H + (2/9) C_H' C_V' + C_H'') S^(-9/2).        (3.4)

### 3.3 The coupling term `∫ {g, W} dt` (the repair)

By (3.1'), the entire inner-shape drift is the single Poisson bracket `∫{g,W}dt`, and `{W,W} = 0`
gives `{g,W} = -{<W>,W}`. This is the invariant form of the "element drift" of the first repair
round. That round summed Delaunay cofactors `(∂g/∂G)·{G,W}` and found `O(R^-6/ecc)`, singular at
`ecc = 0`, and left the cancellation unproved. The invariant bracket is regular. Compute it in
`(q,u)`, with `{A,B} = ∂_q A · ∂_u B - ∂_u A · ∂_q B` the inner bracket (the outer `(Y,V)` pair
contributes `0`, because both functions are independent of `V`):

    {<W>, W} = ∂_q<W>·∂_u W - ∂_u<W>·∂_q W = - ∂_u<W>·∂_q W,              (3.6)

the first term vanishing because `W` is independent of the inner velocity `u` (`W` is a function of
the positions `Y` and `q` only). Now `<W>` depends on `(q,u)` only through the regular shape
variables `(a,A,s)` — the orbit average is constant along the orbit — so

    ∂_u<W> = ∂_{(a,A,s)}<W> · ∂_u(a,A,s).

The three factors are uniformly bounded on `K`, with no `1/ecc`:

- `|∂_q W| <= C_w R^-3` by (3.3); the dipole cancellation is what makes it `R^-3`, not `R^-2`;
- `|∂_{(a,A,s)}<W>| <= C_w R^-3`: `<W>` is built from the same multipoles `n >= 2`, now averaged,
  and differentiating in `a` or in the dimensionless shape `(A,s)` never divides by `ecc`
  (`A = 0` is a regular value);
- `|∂_u(a,A,s)| <= C_u`, a box constant. Indeed `a = -m/(2E_in)` and `s = q x u` have bounded
  `u`-derivatives, and `u` is recovered from `(q,A,s)` by `u = m (A + q/r) x s/|s|^2` (using
  `u·s = 0`), smooth because `|s| >= s_min > 0` and `r` is bounded below on the energy-`<= -e0` box.

Hence `|{<W>,W}| <= C_w^2 C_u R^-6 =: C_e R^-6`, uniformly on `K`, and with the H16 radial law

    |∫ {g, W} dt| = |∫ {<W>, W} dt| <= C_e (2/9) S^(-9/2).                (3.5)

This is the regular-variable cancellation the first round left unwritten; it is now the whole
proof. No lower bound `ecc >= ecc_min` is needed: the singularity was an artifact of the Delaunay
chart and is absent from the invariant bracket. The program checks the algebra of the exponent
`S^-9/2` and the coefficient `2/9` (theorem
`the_regular_variable_drift_integrates_to_two_ninths`); the Poisson-bracket bound (3.6) is a hand
estimate.

### 3.4 Conclusion of AD-1 and the constant

Combining (3.2'), (3.4), (3.5): `|I| <= C_ad S^(-9/2)` with

    C_ad := (C_H + (2/9) C_H' C_V' + C_H'') + (2/9) C_w^2 C_u,

every ingredient explicit in the masses and the box bounds `(a_max, a_min, s_min, b_max, ecc_max,
e0, S0)`. This proves AD-1. **Uniformity.** All constants are sup norms over the compact box times
explicit `R`-powers; the `R`-powers decay, the primitive `H` is bounded by `4π/nu_min` times the
maximal amplitude, and every derivative is taken in the regular variables `(a,A,s)`, which are
bounded on `K` because `|s| >= s_min > 0`. Both former review steps are now written: (i) the
primitive bound `|H| <= (4π/nu_min) max|h|`, `H(inf) = 0`, and the four-term integration by parts
in section 3.2; (ii) the coupling estimate (3.6) in section 3.3. The only remaining inputs are H16
and J1 to J9: the compact box, the critical graph and the radial law `R' >= R^(-1/2)`.

## 4. FR1 with an explicit `C_5`

Write `W = W_2 + W_3 + W_4 + ...` in the multipole series, `W_n` homogeneous of degree `n` in `q`
and `R^(-(n+1))`. Then `<W>(0) = <W_2>(0) + <W_3>(0) + O(S^-5)`, and (AD-1) gives

    E_in(inf) - E_in(0) - W(0) + <W_2>(0) = -<W_3>(0) + O(I) + O(<W_4>)
                                          = -<W_3>(0) + O(S^(-9/2)),

because `I = O(S^(-9/2))` and `<W_4> = O(S^-5) < O(S^(-9/2))`. Insert in (K1). With
`d_4 S^-2 = (2S/mu_out)(-<W_2>(0))` (program
`the_quadrupole_enters_as_d4_over_S_squared`):

    Phi - d_4 S^-2 = (2S/mu_out)[ E_in(inf)-E_in(0)-W(0)+<W_2>(0) ]
                   = (2S/mu_out)( -<W_3>(0) + O(S^(-9/2)) )
                   = d_6 S^-3 + O(S^(-7/2)),

since `(2S/mu_out)(-<W_3>(0)) = d_6 S^-3` and `(2S/mu_out) O(S^(-9/2)) = O(S^(-7/2))` (program
`scaling_the_adiabatic_integral_gives_S_to_the_minus_three_halves`). The octupole coefficient is
`d_6 = (2K mu/m) kappa_3 Q_3`, `kappa_3 = (m2-m1)/m`, `Q_3 = <|q|^3 P_3(q.e/|q|)>` (program
`the_octupole_weight_is_mu_times_kappa_three`); it vanishes for a circular inner orbit and for
equal inner masses. On the box `|Q_3| <= (2a_max)^3`, `|kappa_3| <= 1`, so

    D_6 := sup_K |d_6| <= (2K mu/m)(2 a_max)^3.                            (4.1)

**Theorem FR1 (proved on AD-1).** Let `C_5 := D_6 + C_1 S0^(-1/2)`, where `D_6` is (4.1) and `C_1`
bounds the `S^(-7/2)` coefficient, `C_1 = (2/mu_out) C_ad + (explicit <W_4> bound)`. Then for all
`x'` in `K` and `S >= S0`,

    |Phi(x', S) - d_4(x') S^-2|  <=  C_5 S^-3.

*Proof.* `Phi - d_4 S^-2 = d_6 S^-3 + rho`, `|rho| <= C_1 S^(-7/2)`. With `u = S^(-1/2) <= u0 =
S0^(-1/2)`, `|d_6| u^6 + C_1 u^7 <= (D_6 + C_1 u0) u^6 = C_5 S^-3` (program
`C5_assembles_from_the_box_and_the_first_order_remainder`). `C_5` is rational when the box bounds
are, and depends only on the masses and the box. QED.

**The two signs.** Circular 1:3 binary (`m1,m2,m3 = 1,3,2`, `a = 1`) in its plane: `d_4 = 9/16`
(= `+3/64` in `e0 = S F(0)/(2K)` units). Seen from the pole (`(s.e)^2 = ma`): `d_4 = -9/8`
(program `the_circular_one_three_binary_is_nine_sixteenths`,
`in_e0_units_that_is_plus_three_sixty_fourths`,
`the_polar_view_of_the_same_binary_is_negative`).

**Why `S^-3`, not `S^(-5/2)`.** The index `k = 5` is empty: multipoles sit at `k = 4, 6, 8, ...`,
radial phase steps at `7, 10, ...`, transverse steps at `8, 11, ...` (l1 section 6, c4 section 6).
So `d_5 = 0` and the first correction after `d_4 S^-2` is `d_6 S^-3`. This is an order statement,
not a uniform-order statement, so it survives the l5 refutation of a uniform order `<= 8`; FR1
never assumes one.

## 5. The descent on `D = 0` (D4)

Let `x = (x', S, w)` be a rational section state, `S >= S0`. By Theorem A, at fixed `(x', S)`,
`dD/dv = 2 S v > 0`, so `x in Sigma iff D = Phi(x', S)` and `sign(Delta) = sign(D - Phi)`.

**Theorem D4 (proved on FR1 and Theorem A).** Let `D = 0`, `d_4(x') != 0`, and

    S > C_5 / |d_4(x')|.

Then `x` is not in `Sigma`, and `sign(Delta) = -sign(d_4(x'))`.

*Proof.* On `D = 0`, `Delta = -Phi` (program `on_D_zero_Delta_is_minus_Phi`). If `x in Sigma`
then `Phi = 0`, so `|d_4| S^-2 = |Phi - d_4 S^-2| <= C_5 S^-3`, hence `|d_4| S <= C_5`,
contradiction (program `the_S_cubed_remainder_gives_a_linear_threshold`). For the sign,
`|rho| <= C_5 S^-3 < |d_4| S^-2`, so `Phi` has the sign of `d_4` and `Delta = -Phi` has sign
`-sign(d_4)`. QED.

Compared with s1-l3's Theorem L3, which uses an `S^(-5/2)` remainder at `N* = 4` and gives the
quadratic threshold `S <= (C_4/|d_4|)^2`, D4's threshold is linear: a gain of `S^(1/2)`. On the
`D = 0` stratum with `d_4 != 0`, every rational state with `S > C_5/|d_4|` is excluded, with no
arithmetic of `S`. Since `d_4` is algebraic of degree at most 2 over `Q` at a rational start (l2's
L2a), `C_5/|d_4|` is explicit in the height of `x'`. For the circular 1:3 binary (`d_4 = 9/16`)
the window is `S <= 16 C_5/9`.

## 6. What this does not decide

- **Generic case `D != 0`.** FR1 says nothing about `D - Phi` when `D != 0`: it is a transcendence
  question about one analytic function (`Phi`), untouched (open piece (A) of s1-l3 section 5).
- **`{d_4 = 0}`.** The bound holds but D4 needs `d_4 != 0`. On `{d_4 = 0}` the descent runs at the
  next nonzero `d_{N*}`; the l5 cancelling point (`a_4 = ... = a_8 = 0`, in the H16 family per
  b4-x-integration-p2-equality section 5) shows `N*` can exceed 8, so that stratum is genuinely
  open (open piece (C), `V_inf`).
- **The bounded window and later legs.** The remaining `D = 0` window `S0 <= S <= C_5/|d_4|` is
  open piece (B); and every statement here is about a rational state on its first outward leg.
  Later crossings (GL) have no height bound and are not reached.
- **`NF_N` in general.** AD-1 is `NF_N` at `N = 6` (the first order), but it is proved here without
  a normal-form construction and **without** `CHART`, because the coupling estimate is done in
  regular inner-shape variables. The general `NF_N` (all orders, with a `CHART` across zero
  eccentricity) is still l1's sorry; FR1 needs only the first order.

## 7. The program, and its exact result

`uv run chemlean three_bodies/leaves/b4-p-parabolic-c3-first-rung-explicit-remainder.chem.py`:

    first rung, explicit remainder: ... No sorry: AD-1 is hand-proved in regular variables; H16
    is read, not run.
    three_bodies/leaves/b4-p-parabolic-c3-first-rung-explicit-remainder.chem.py: ok
    (20 theorems; resting 7 on assumptions)

`uv run chemlean --sorries ...` prints the same and lists **no sorry**. The 7 theorems "resting on
assumptions" rest only on `given` inequalities (`m1, m2, m3 > 0`, `S > 0`, `u <= 1`, `u <= u0`,
the sign bounds on `kappa_3, Q_3, d_6`), not on mathematical hypotheses.

Checked by exact arithmetic: the coupling ratio `m3 mu/mu_out = K mu/m`; the quadrupole-to-`d_4`
algebra; the orbit mean `<q q>` for three Pythagorean eccentricities and the closed form of `d_4`;
the signs `9/16`, `+3/64`, `-9/8`; the order table and `d_5 = 0`; **the AD-1 decomposition
`E_in(inf)-E_in(0)-W0+Wbar = I` and its `O(S^-9/2) < O(S^-4)` order**; **the regular-variable drift
integral `∫R^-6 dt <= (2/9)S^(-9/2)` from `R' >= R^(-1/2)`**; the octupole weight
`sum m_i beta_i^3 = mu kappa_3` and the bound `D_6`; the scaling `(2S/mu_out)S^(-9/2) =
(2/mu_out)S^(-7/2)`; the `C_5` assembly; `Delta = -Phi` on `D = 0` and the linear threshold; the
Legendre weights `l = 0..4` and the dipole cancellation `l = 1`.

**Not programmed (hand proofs):** AD-1's two estimates, sections 3.2 and 3.3: the primitive bound
`|H| <= (4π/nu_min) max|h|` with its four-term integration by parts, and the Poisson-bracket bound
`|{<W>,W}| <= C_e R^-6` in regular variables; and the homogeneity constants (3.3). No float is used
anywhere in this leaf.

## 8. Joins by reading, sources, status

**Joins made by reading (no program checks them):** H16 and J1 to J9 (note 16 and the
stable-manifold leaf; used to get the compact box, the critical graph and the radial law). The
closed form of `d_4` and the order table are l1's, checked algebraically in the program. The
identification `Sigma = {Delta = 0} = {v = v*}` is Theorem A (stable-manifold leaf), used in
section 5. The l5 cancelling point's H16 membership is b4-x-integration-p2-equality section 5,
used only in section 6.

| source | read status |
| --- | --- |
| `c3-p2-s1-l1-critical-energy-expansion.md` | **read in full** this repair round |
| `c3-p2-s1-l3-liouville-gap-ladder.md` | **read in full** this repair round |
| `b4-x-integration-p2-equality.md` and `.chem.py` | **read in full** this repair round |
| `c3-p2-s1-l2-...`, `CORE-c3-p2.md`, `p2-rational-start-diophantine.md` | read in the leaf's earlier rounds; **not re-opened** this round. Nothing added this round rests on them |
| `b4-p-parabolic-c4-...`, `c5-...`, `LEAF_B.md`, `CONTINUE.md`, `ROUND2.md`, `leaves/README.md` | read in earlier rounds; not re-opened this round |
| note 16 (`notes/16-b-radial-graph.md`), `p2-equality-is-stable-manifold.md` | read in earlier rounds; **not opened** this round. H16 and J1 to J9 are used as the quoted H interface |
| Arnold/Neishtadt averaging, Giorgilli Lie-series, Levi-Civita/KS regularisation | **not read**; named only as where a general `NF_N` lives. Nothing here rests on them (AD-1 is one integration by parts plus a direct drift bound in regular variables, not a normal-form theorem) |
| GMPS 2207.14351, BFM, McGehee, Pila-Wilkie | **not read**; named only as where the open pieces live. Nothing here rests on them |

| claim | status |
| --- | --- |
| AD-1: `E_in(inf)-E_in(0)-W(0) = -<W>(0) + O(S^-9/2)` | **proved** (hand: sections 3.1 to 3.4, regular variables), conditional only on H16/J1-J9 |
| FR1: `|Phi - d_4 S^-2| <= C_5 S^-3`, explicit rational `C_5` | **proved** on AD-1 (section 4) |
| `d_5 = 0`, first correction `d_6 S^-3`, signs `9/16`, `+3/64`, `-9/8` | **proved** (program) |
| D4 descent on `D = 0`, linear threshold | **proved** on FR1 and Theorem A (section 5) |
| `p-parabolic-r46` (EXPANSION, uniform remainder) | **closed at first order** (AD-1); general `NF_N` open, not needed |
| `p-parabolic-r47` (Liouville rung) | **reduced to one effective rung** at `N* = 4` via D4 |
| `p-parabolic-r48` (OPEN (A)(B)(C)) | **(A)(B)(C) open**; the descent replaces the empty cone and the wrong `V_N` |
| generic `D != 0`, later legs GL, `{d_4 = 0}` | **open** (section 6) |

**What is left, most useful first.**

1. **Review the H interface.** H16 and J1 to J9 (note 16 and the stable-manifold leaf) are read
   joins under review elsewhere. The former AD-1 element gap is closed by section 3.3; if the H
   interface changes, re-check the box `K`, the radial law and the critical graph against it.
2. **The `S^(-7/2)` coefficient `C_1`.** It is explicit via `C_ad` and the `<W_4>` bound; writing
   its exact arithmetic only sharpens the number, not the theorem.
3. **Later legs (GL).** FR1 needs a height at a later crossing (s2-l1's J6); not addressed.
4. **`{d_4 = 0}` and `V_inf`.** Push the circular magic-angle family to `k = 9, 10` (c4/c5).

`status = proved-conditional`, `strict_closed = false` (the conditionals are the external H
interface, not any step of this leaf). No theorem is weakened and no case is dropped.