# b4-m1-margin-local-02-true-planar-leg

Node M1 of `LEAF_B.md`, kind computation/new-math. Covers the inventory residuals
**m1-margin-r33** (leg / secular flow), **m1-margin-r36** (planar twist) and **m1-margin-r37**
(secular level-set floor) **for the true planar outer arc**, not for the frozen-axis model. It
builds on the three round-2 leaves `r2-g2-m1-leg-is-secular-flow`, `r2-g2-m1-twist-nondegeneracy`
and `r2-g2-m1-secular-level-set-floor` and closes their open joins at finite order.

Status: **proved-conditional, with an exact obstruction.** Two statements are proved here in full
for the true planar arc: the unequal-mass octupole averaging estimate at order `S^-5/2` (section 2),
and the corrected planar excursion map with its nondegenerate swept-angle twist (section 3). The
floor on regular compact quadrupole level components is stated with explicit constants (section 4),
and it is shown NOT to transport to the exact planar problem, whose exact obstruction is `h = 0`
(the polar slice, section 4.3). The distance between the real excursion and the secular model over
the domain is one named `sorry` (section 5, J-MODEL). No all-time M1 statement is claimed.
Checks: `b4-m1-margin-local-02-true-planar-leg.chem.py` (18 theorems, 2 named sorries).

## Joins made by reading, and sources

Joins that no program checks:

- **J-CLASS.** The fixed-axis quadrupole classification, `m1o-quadrupole-secular-classification`
  (its (A) to (G), and part (F) on the polar plane `h = 0`): the reduced flow `Phi`, the cubic
  `R3`, the poles, the Kozai point, and `h` conserved. **Read in full.** Its own joins J1 to J8
  stay. Everything in section 4 that uses it is a statement about the model, and section 4.3 uses
  (F) directly.
- **J-REENT.** `m1o-reentry-same-pair-gap-floor`: the Jacobi equations, Theorem A (the box, the
  leg time `tau <= C S^3/2`, the gap floor `d - C S^-3/2`), the exact energy identity, and the
  cancellation of the linear tide in its (E). **Read in full.** Its own hand joins 1 to 4 stay.
- **J-AV.** The averaging identity and its corrector (J-REENT section 5, Lemma AV). Taken as it
  stands there; the third-moment corrector of section 2 is the `f3` analogue, computed here.
- **J-TRUE.** The exact planar three-body motion has `h = j.N = 0` for all time. One-line vector
  fact: `s = m_red q x u` is normal to the common plane, `Y` lies in it, so `s.N = 0`. Checked on
  rational data (`true_planar_spin_vanishes_exactly`).
- **J-MODEL.** The C^1 distance between the real excursion and the secular model over the domain,
  with explicit constants. Carried as the named `sorry` `model_to_flow_C1_distance_over_the_domain`
  (section 5). This is the one genuinely new estimate the lemma asks for and does not get.
- Degree counts for the polynomial identities of sections 2 and 3 are by hand; the program checks
  the identities at more circle/bi points than the degree (section 8).

Sources.

| Source | Status |
| --- | --- |
| `m1o-quadrupole-secular-classification.md` | **read** (all). `Phi`, `R3`, the poles, part (F). |
| `m1o-reentry-same-pair-gap-floor.md` | **read** (all). Theorem A, Lemma AV, (E). |
| `r2-g2-m1-leg-is-secular-flow.md`, `-twist-nondegeneracy.md`, `-secular-level-set-floor.md` | **read** (all three). |
| `r2-g2-m1-planar-slow-reduction.md` (sections 1 to 10) | **read.** The reduced map and its sizes. |
| Guardia-Martin-Paradela-Seara (arXiv:2207.14351) | **not read.** Cited only through `CORE-c2-m1`; nothing rests on it here. |
| Kozai 1962, Lidov 1962 | recalled, **not read.** Not used. |

A float run is evidence, not proof. This file uses none: every number in the program is exact.

## 0. The claim

**Setting.** Planar, masses `(m_i, m_j, m_k)`, `kappa = m_i + m_j`, `mu = m_k`, `M0 = kappa + mu`,
`alpha = m_j/kappa`, `beta = m_i/kappa`, `m_red = m_i m_j/kappa`. `q = x_j - x_i`, `u = q'`,
`Y = x_k -` (centre of the pair), `R = |Y|`, `N = Y/R`. The launch box of J-REENT Theorem A with
`L_out = h <= H_B`, `e in [e_-, e_+] subset (0, 1)`, `rho = S/M <= rho_max <= 3/4`. Slow variables
`z = (I, A)` (Kepler energy and eccentricity vector).

**(T1)** The true planar outer leg is a Kepler conic up to a relative error `O(S^-2)` in `R(t)`; the
spin change over one leg is `Delta s = Delta s_quad + Delta s_oct + O(S^-3)`, with `Delta s_quad`,
`Delta s_oct` explicit; `Delta s_oct = O(S^-5/2)` and is nonzero for `m_i != m_j`.

**(T2)** The corrected planar excursion map is `(G, g') -> (G - k sin(2 g') S^-3/2 + ..., g' - Dphi(G) + ...)`,
with `Dphi(ell) = 2 arccos W` explicit and strictly monotone in `ell`; the twist `dDphi/dG` is
`O(S^-1/2)` and dominates the kick `O(S^-3/2)`.

**(T3)** On every regular compact quadrupole level component `K` with `0 < Theta < 1` off the
separatrix and the poles, the gap floor `a(1-e) >= a(1 - sqrt(1-r_-))` holds with explicit constants
and a positive margin `eta(K)`. In the exact planar problem `Theta = 0`, so there is no such `K`;
the obstruction and the replacement are section 4.3.

## 1. The true planar arc: setting

Work on the true flow `q'' = -kappa q/r^3 + F`, `Y'' = -M0[beta g(Y + alpha q) + alpha g(Y - beta q)]`,
`g(w) = w/|w|^3` (J-REENT section 1). The tide `W = mu[1/(beta|Y - beta q|) + 1/(alpha|Y + alpha q|)]`
expands in Legendre terms: order `n` has coefficient `beta^(n-1) + (-1)^n alpha^(n-1)`. With
`alpha + beta = 1`: `n = 2` gives `1`, `n = 3` gives `beta - alpha` (zero iff `m_i = m_j`), `n = 4`
gives `1 - 3 alpha beta > 0` (chem `legendre_weights_of_the_tide`).

**The exact planar fact (J-TRUE).** In the planar problem the three bodies move in one plane through
the centre of mass. The inner pair's angular momentum `s = m_red q x u` is normal to that plane; `Y`
lies in it; so `h = j.N = 0` for all time. Hence `Theta = h^2 = 0` **exactly**, at every launch,
for every trip. (This is the fact that makes the frozen-axis model the polar slice; see section 4.3.)

**The outer deviation.** The first-order terms of `beta g(Y + alpha q) + alpha g(Y - beta q)` cancel
(`beta*alpha - alpha*beta = 0`, chem `outer_kepler_deviation_cancels_to_second_order`), so
`Y'' = -M0 Y/R^3 + delta` with `|delta| <= 12 M0 alpha beta r^2/(theta R)^4` (J-REENT (E), with the
review correction). This is the remainder J-REENT leaves un-integrated (its join J1).

## 2. The octupole averaging estimate at order S^-5/2 (T1)

**2.1 The third-moment averaging primitive.** Put `f3 = q (x) q (x) q (x)`, components
`xxx, xxy, xyy, yyy` in the frame `(P, Q)`, with `x = c - e`, `y = b s`, `c = cos E`, `s = sin E`,
`b = sqrt(1-e^2)`, and the `l`-weight `w = 1 - e c`. The mean over the inner orbit `l` is exact:

    <xxx> = -5 e (4 e^2 + 3)/8,  <xxy> = 0,  <xyy> = 5 e (e^2 - 1)/8,  <yyy> = 0.

(chem `third_moment_means_are_these`, 6 rational `(e, b)`; a degree-3 trig polynomial's mean is a
rational function of `(e, b)`, fixed by the degree count.) The zero-mean corrector `G3` solves the
homological equation

    X_K G3 = f3 - f3bar,   i.e.   dG3/dE = (f3 - f3bar)(1 - e c),

and is an explicit trig polynomial of degree `<= 4` (chem
`third_moment_corrector_solves_the_homological_equation`, 14 circle points per `(e, b)`, more than
the `2*4 + 1 = 9` a degree-4 identity needs). Its coefficients are in the program and in md section
2.3; each component is bounded by `12` (chem `third_moment_corrector_entries_are_bounded`, exact:
the largest sum of absolute coefficients is `139/12`). This is the third-moment primitive.

**2.2 The mean torque.** The octupole part of the tide is
`W3 = mu (beta - alpha) R^-4 [(5/2)(q.N)^3 - (3/2) r^2 (q.N)]`. Its mean torque about `z` is the
contraction of `f3bar` with the `N`-tensor:

    <q x grad W3>_z = mu (beta - alpha) (15/16) a^3 e (35 e^2 sin^2 th - 27 e^2 - 1) sin th,

with `N = (cos th, sin th)` in `(P, Q)`, `a = 1` (chem `octupole_mean_torque_formula`, exact as a
rational function of `e` — the `b` cancels; a degree-5 trig polynomial, so the identity in `e` is
fixed by its degree). It is not identically zero: at `e = 3/5`, `th = (3/5, -4/5)` the angular
factor `e(35 e^2 s^2 - 27 e^2 - 1) s` is `0.86`. For contrast the quadrupole mean is
`(15/2) a^2 e^2 cos th sin th` (chem `quadrupole_mean_torque_formula_for_contrast`).

**2.3 The R^-4 weight.** Over the radial Kepler leg, `F = -(2/15) x^(-5/2)(1-rho x)^(1/2)(3 + 4 rho x + 8 rho^2 x^2)`
satisfies `x^(7/2)(1-rho x)^(1/2) F' = 1`, so `F' = x^(-7/2)(1-rho x)^(-1/2)` (chem
`radial_R_minus_four_antiderivative`, exact in `(rho, x)`). Since `F(1/rho) = 0` and
`F(1) = -(2/15)(1-rho)^(1/2)(3+4rho+8rho^2)`, integrating over the leg gives

    int_S^inf R^-4 dt = (2 sqrt 2/(5 sqrt gamma)) S^-5/2 (1 + O(rho)),

(chem `R_minus_four_integral_is_order_S_minus_five_halves`: the exponent count is
`-4 + 3/2 = -5/2`, and the `rho -> 0` value is `(2/sqrt(2 gamma))*(2/5) = 2 sqrt 2/(5 sqrt gamma)`).

**2.4 The estimate.** On the true leg, `Delta s = delta s_quad + delta s_oct + O(S^-3)` with
`delta s_oct = mu (beta - alpha) <q x grad W3>_z`-contraction times `int R^-4 dt`, of **exact order**
`S^-5/2`; the quadrupole part is `O(S^-3/2)`. Hence the octupole is the leading correction to the
statement's flow, subleading to the quadrupole by `S^-1`. **Proof.** The inner state is Kepler to
the order the AV identity controls (J-AV, J-REENT section 5); the outer weight is `R^-4`; the mean
torque is 2.2; the weight integral is 2.3. The oscillatory part is `[w3 G3]` at the endpoints, of
order `S^-4`, and the `w3' G3` bulk term is smaller, so the coherent mean part `int R^-4 dt <...> =
S^-5/2` is the leading term. QED (modulo J-AV, J-REENT).

**2.5 The integrated effect of the outer deviation.** The deviation `delta` of section 1, integrated
twice over a leg of duration `t_leg <= C S^(3/2)`, gives

    |Delta Y| <= (1/2) sup|delta| t_leg^2 = O(S^-1),   so   |delta R/R| = O(S^-2),

the relative `O(S^-2)` of J-REENT join J1. Since the weight `N N^T R^-3` then changes by the
relative `O(S^-2)` and `int R^-3 dt = O(S^-3/2)` over the leg, the deviation's effect on the leg map
is `O(S^-2 * S^-3/2) = O(S^-7/2)` (chem `deviation_displacement_exponents`). This is **below** both
the octupole `S^-5/2` and the second-order term `tau^2 = S^-3` (chem
`octupole_dominates_the_outer_deviation`). So the deviation does not enter the leg map at order
`S^-3`, and J-REENT join J1's un-integrated remainder is harmless.

## 3. The corrected planar excursion map and its twist (T2)

**3.1 The map.** On the excursion half-map `P: Sigma^+ -> Sigma^-` of `r2-g2-m1-planar-slow-reduction`
(section 8), with `G` the signed inner spin and `g' = arg A - arg Y`, the leading terms are

    G_1 = G_0 - k(G_0, L) sin(2 g'_0) S^-3/2 + ...,   g'_1 = g'_0 - Dphi(G_0) + ...,

with `k > 0` bounded on the box, and `Dphi = int (J-G)/(mu_o R^2) dt` the outer swept angle. This is
the TRUE planar map, not the frozen-axis model, and it is not the secular-period map.

**3.2 The swept angle is exact and monotone.** Per unit mass the outer relative orbit has
`ell = (J-G)/mu_o`, energy `eps_o < 0`, gravity `M0`. Put `b = 1/(M0 S)`, `d = (2 M0 - c0)/(M0^2 S)`,
`c0 = c + ell^2/S`, `y = ell^2`. From the crossing at `R = S` out to apocentre and back,

    Dphi(ell) = 2 arccos W,   W = (1 - b y)/sqrt(1 - d y).

The exact monotonicity identity is

    d(W^2)/dy = -(1 - b y)[M0 S c0 - y (2 M0 - c0)] / (M0^3 S^2 (1 - d y)^2),

(proved by the quotient rule and checked on a rational grid, chem `swept_angle_monotonicity_numerator`,
which confirms both signs). So `Dphi` is **strictly increasing in `ell`** exactly while
`y (2 M0 - c0) < M0 S c0`, which holds for `y < S c_-/2` and hence for `S > 2 H_B^2/(mu_o^2 c_-)` on
the box. Then `dDphi/dG = -(1/mu_o) dDphi/dell < 0`, nonzero.

**3.3 Nondegeneracy.** With `dDphi/dell ~ 2 sqrt(c)/(M0 sqrt S)` the twist coefficient is `O(S^-1/2)`,
and the kick `k sin(2 g') S^-3/2` is `O(S^-3/2)`; the ratio is `S^-1` (chem
`planar_twist_dominates_the_kick`). So the planar map is a near-identity (flow) twist map: the twist
is `O(S^-1/2)`, the perturbation `O(S^-3/2)`. This is the same conclusion as
`r2-g2-m1-twist-nondegeneracy` section 7, but derived here on the true map, and it is nondegenerate
(no exceptional `F`, no separatrix layer needed for the sign). It does not claim the `h`-preserving
form `r2-g2-m1-twist-nondegeneracy` (section 9 item 2) needs for Moser at 2 dof; see section 5.

## 4. The floor on compact level components, and the obstruction in the plane (T3)

**4.1 The floor with explicit constants.** Fix `0 < Theta < 1`. For a level `F` put
`S = 10 + 12 Theta - F`, `q(x) = 9 x^2 - S x + 15 Theta`, `x_a = (F + 5 + 3 Theta)/6`,
`D = S^2 - 540 Theta`, `r_- = (S - sqrt D)/18`. On every point of the level, `q(x) <= 0` (J-CLASS
section 3, step 2), so `r_- <= x = 1 - e^2`; hence `e <= e_max`, `e_max^2 = 1 - r_-`, and

    a (1 - e) >= a (1 - sqrt(1 - r_-)).

Membership `r_- > kappa` (`kappa = (d/a)(2 - d/a)`) holds iff `S - 18 kappa > 0`,
`(S - 18 kappa)^2 > D`, `5 Theta > 3 kappa^2` and `F > F_low = 10 - 9 kappa + (12 - 15/kappa) Theta`
(J-CLASS section 5); the margin is `eta = a(rho - sqrt(1-r_-)) >= a kappa (F - F_low)/(2 rho (24 - 18 kappa))`,
`rho = 1 - d/a`. On a compact `K` inside `K_d` off the poles and the separatrix, `eta(K) > 0`. The
identity `1 - rho^2 = kappa` makes `r_- > kappa` exactly the statement `a(1 - e_max) > d` (chem
`level_component_gap_floor_constants`, worked example `a = 1`, `d = 1/10`, `Theta = 1/10`, `F = 2`).
The **spin floor** is `|h| >= sqrt(Theta_d) > 0` on `K_d`, `Theta_d = 3 kappa^2/5`, since `K_d`
excludes the band `Z_delta` (`5 Theta > 3 kappa^2`). All constants are explicit rationals.

**4.2 What it costs.** The constants above are the model's. Two named steps stand between them and
the true flow, both J-CLASS: `level_curve_is_one_orbit` (sharpness only) and the model join.

**4.3 The obstruction: the floor does not transport to the exact planar problem.** By J-TRUE,
`Theta = h^2 = 0` exactly in the planar problem. In J-CLASS part (F) the polar slice `h = 0` is
invariant with `R3 = x(F + 5 - 6x)(10 - F - 9x)`, positive on `0 < x < min((F+5)/6, (10-F)/9)`, so
`x` runs to `0`: **every** non-circular orbit reaches `e = 1` (a collision of the inner pair) in
finite time (chem `polar_plane_has_no_compact_level_component`). Hence the exact planar problem has
**no regular compact quadrupole level component avoiding collision**: `K_d` has no point with
`Theta = 0`, and the frozen-axis floor is vacuous in the plane. This is the exact obstruction, and it
is why `r2-g2-m1-planar-slow-reduction` F6 and `r2-g2-m1-leg-is-secular-flow` C5 say the planar
"frozen-axis floor" is empty.

**4.4 The replacement estimate on the true map.** In the exact planar problem the gap floor must
come from the outer body, not from a secular level set. On one true excursion J-REENT Theorem A gives

    r >= d' = d - C S^-3/2,   C = (4096 sqrt 2/3) mu a0^(5/2) (kappa M0)^(-1/2) + o(1),

and the sharpness family (J-REENT Theorem B) shows the exponent `3/2` cannot be improved. That is
the replacement for `r_- > kappa` at finite time. The all-time replacement is the open M1 statement
(named `sorry` below) and is not claimed here.

## 5. The model-to-flow distance (the missing estimate)

**(J-MODEL, named `sorry`).** Over the domain (the box of section 0, `R >= 3S/4`), the real
excursion map differs from the weighted secular model by `O(S^-3)` in `C^1`, with the octupole
`S^-5/2` (section 2) and the outer deviation `S^-7/2` (section 2.5) accounted. Carrying this out
needs the explicit constants of the `C^1` averaging: the bound of `D_u G3` (the Gauss rates of
`(I, A)`, the rate of the phase `l` under the tide, and the Jacobian of the Kepler-element map), and
a Kepler-shear bound in place of `exp(Lam t)`. These are exactly sublemma 1 of
`r2-g2-m1-leg-is-secular-flow` and join J-OC of `r2-g2-m1-planar-slow-reduction`; neither is
discharged. Until it is, the "distance between the real excursion and the secular model over the
domain" is a statement of the right shape with the constants unnamed.

**(all-time, named `sorry`).** The all-time M1 margin (same pair on every trip, one common margin)
is not implied by the finite-time leg and excursion estimates. It needs S2 (the compact passage) and
a cancellation or monotone quantity (LEAF_B M1, cores c1 and c2). This lemma supplies sound
finite-time inputs to those routes; it does not present local error control as an M1 proof.

## 6. What this gives r33, r36, r37

- **m1-margin-r33 (leg / secular flow).** The true planar leg map to first order is the time-`tau`
  flow of `H_sec(.; N_eff)` in relative variables, plus a precession of size `lambda tau`, with the
  unequal-mass octupole at exact order `S^-5/2` (section 2) and the outer deviation at `S^-7/2`
  (section 2.5). Supersedes `r2-g2-m1-leg-is-secular-flow` C3/C4 (the corrector is now the
  third-moment one, explicit).
- **m1-margin-r36 (planar twist).** The true planar map's twist is the swept-angle twist of section 3,
  `O(S^-1/2)`, nondegenerate, derived on the true map rather than the frozen-axis model.
- **m1-margin-r37 (secular floor).** The floor holds with explicit constants on regular compact
  quadrupole level components (section 4.1), and it does **not** transport to the exact planar
  problem (section 4.3); the replacement is J-REENT Theorem A / B (section 4.4).

## 7. What each number is

Exact (chemlean): the Legendre weights; the third-moment means and corrector (14 circle points per
`(e, b)`); the octupole and quadrupole mean torques (rational in `e`, the `b` cancelling); the
`R^-4` antiderivative and the `S^-5/2` exponent; the deviation exponents `(-1, -2, -3/2, -7/2)`; the
swept-angle identity (rational grid); the twist/kick exponents; the floor constants on the worked
example; the polar-plane cubic. No float is used. The degree counts that upgrade the grid checks to
polynomial identities are by hand and stated in each docstring.

## 8. Checks

`uv run chemlean three_bodies/leaves/b4-m1-margin-local-02-true-planar-leg.chem.py`:
`not finished (18 theorems; resting 2 on sorry, 2 on assumptions)`. `--sorries` lists exactly two:
`model_to_flow_C1_distance_over_the_domain` and `all_time_transport_of_the_margin`. The two
assumptions are `alpha + beta = 1`. I did not run ruff, the full tests, or `--sorries` on
`general_theorem.chem.py` (not asked). This file edits no other file.
