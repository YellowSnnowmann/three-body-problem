# Lemma r2-g2-m1-twist-nondegeneracy (serves g2-m1, kind computation)

Status: **proved-conditional, with a corrected statement.** The spatial (fixed `h`) twist is
shown in full from the period formula. The exception set is **empty**. The "planar" half of the
request is ill-posed as written (section 1) and is replaced by a different planar twist
(section 7), which rests on a hand join from another leaf. Checks:
`r2-g2-m1-twist-nondegeneracy.chem.py` (30 theorems, 5 `sorry`, listed below).

## Joins made by reading, and sources

Joins that no program checks:

- **J1.** The model: the fixed-axis averaged quadrupole flow of
  `m1o-quadrupole-secular-classification` (its section 2). Not re-derived. Says nothing about
  the distance of the real flow from it.
- **J3.** `(x')^2 = 16 eps^2 R3(x)` with `R3 = (6x - c) q(x)`. The step from the level set to
  the cubic is checked in that note and in `r2-g2-m1-secular-level-set-floor`. The factored
  form is re-checked here (section 2).
- **J4.** A regular compact level component of a one degree of freedom flow is one periodic
  orbit, and its period is the integral of `dx/|x'|`. Named `sorry`.
- **J6'.** Legendre form: for `e1 < e2 < e3`,
  `int_{e1}^{e2} dx / sqrt((x-e1)(e2-x)(e3-x)) = 2 K(m) / sqrt(e3-e1)`,
  `m = (e2-e1)/(e3-e1)`. Textbook. Named `sorry`.
- **J7'.** Binomial series `K(m) = (pi/2) sum a_n m^n`, `a_n = C(2n,n)^2 / 16^n`, termwise
  differentiable on `[0,1)`. Textbook. Named `sorry` (same one as J6').
- **J-ratio.** `a_{n+1}/a_n = (2n+1)^2 / (4 (n+1)^2)` for every `n`. Checked exactly for
  `n = 0..60`; the general case is a one line factorial identity, named `sorry`.
- **J-K4.** `4(n+1)a_{n+1} - a_n >= 0`: checked for `n <= 60`, general step is
  `(2n+1)^2 - (n+1) = 4n^2 + 3n >= 0`. Named `sorry`. (This fact is used only as a remark.
  The proof uses the next one.)
- **J8'.** Planar only. The first-order reduced planar map is `g' -> g' - Dphi(G) + O(S^-3/2)`.
  A hand estimate in `r2-g2-m1-planar-slow-reduction`, section 8, "not proved". Named `sorry`.
- **J-tau.** `tau = c_* S^(-3/2)` with `c_* > 0` is the secular time `int eps dt` over one
  excursion. Its size is quoted from `r2-g2-m1-planar-slow-reduction` (Lemma L there). Its
  exact constant is not derived here.
- **Hand steps.** Sign bookkeeping in sections 4 and 5 is by hand. The polynomial identities
  behind each step are checked in chemlean.

Sources.

| Source | Status |
| --- | --- |
| `m1o-quadrupole-secular-classification.md` (all) | **read.** `Phi`, the cubic, the period formula, the branches. |
| `r2-g2-m1-secular-level-set-floor.md` (sections 1, 2) | **read.** The factored cubic and `q`. |
| `r2-g2-m1-planar-slow-reduction.md` (sections 1 to 8) | **read.** Only for section 7. Nothing in it is proved here. |
| Legendre normal form, Moser's twist theorem | recalled, NOT read. Moser's theorem is used only as a consumer of the output (section 8). |
| Kozai 1962, Lidov 1962 | recalled, NOT read. Not used. |

Float runs (evidence only, scratch, not saved): the ODE `eta' = Phi_omega`, `omega' = -Phi_eta`
was integrated at five starts (three circulating, two librating, `eps = 1`). The first return
time of `x` agreed with the closed forms of section 3 to 8 digits. A grid of 60 values of
`Theta` and 199 levels per branch showed the two bounds of section 6 with no violation. These
numbers are guesses and nothing rests on them.

## 1. What is wrong with the statement as given

1. **"Planar H_sec" has no closed regular level components.** Planar means `i = 0` or `pi`.
   With the outer direction `Y` frozen in the plane, the averaged tide is (chemlean:
   `planar_average_of_the_tide`)
   `-(a^2/4) [1 + (3/2) e^2 + (15/2) e^2 cos 2g']`, `g' = arg(e_vec) - arg(Y)`.
   Up to constants the Hamiltonian is `Psi = e^2 (1 + 5 cos 2g') = 6X^2 - 4Y^2`, with
   `X = e cos g'`, `Y = e sin g'` (`planar_frozen_hamiltonian_is_a_saddle_in_X_Y`). In the
   canonical annulus `(G, g')`, `G = +-sqrt(1-e^2)`, every level `0 < C0 < 6` is a closed curve
   around `(G, g') = (0, 0)`, and it meets `G = 0`, which is `e = 1`, a collision of the inner
   pair (`planar_secular_levels_cross_the_collision_circle`). The leaf
   `r2-g2-m1-planar-slow-reduction` (F6) keeps `e` inside `(0,1)`. So **no closed level
   component lies in the allowed annulus**, and "period strictly monotone in the level" has
   nothing to apply to. The twist of the planar map is not the secular period (section 7).
2. **The monotone period lives at fixed `h`, in the spatial reduction.** The reduced 1-dof
   system is `(x, omega)` at fixed `Theta = h^2`. Its closed regular level components are the
   circulating orbits `Phi_p < F < Phi_s` and the librating ones `Phi_s < F < Phi_K` (two
   lobes, equal periods by `omega -> omega + pi`), as classified in the secular note.
3. **"Except on an explicit finite set of F (list it)": the set is empty.** Section 5 shows
   `dT/dF` has a strict sign on each branch, for every `Theta` in `(0,1)`. Nothing is excluded
   inside the open branches, and no layer around the separatrix is needed for the sign. The
   layer matters for the size of the constant (section 8).
4. **`exp(tau X_H)` is a 2-dimensional twist map only if `h` is conserved.** In the model it
   is (`h' = 0`). In the true spatial problem `h` is not conserved, so Moser's twist theorem
   (2-dim) does not apply to the true return map. A 2-dof nondegeneracy (frequency map) would
   be needed. That is not claimed here (section 9, item 2).
5. **Time unit.** `T` below is in the unit `eps = 1`. The map over one excursion is
   `exp(tau X_Phi)` with `tau = int eps dt = c_* S^(-3/2)` (J-tau). It is the *frozen axis* model.
   The axis `Y` itself turns by `Delta phi = O(S^(-1/2))` over the excursion, which is much
   bigger than `tau`. So `exp(tau X_Phi)` is a model of the secular part only.

## 2. Setting and the corrected statement

Notation as in the secular note. `x = 1 - e^2`, `Theta = h^2`, `0 < Theta < 1`, and

    Phi_p = 3 Theta - 5,   Phi_s = 1 - 3 Theta,   Phi_K = 10 + 12 Theta - 6 sqrt(15 Theta)  (Theta < 3/5).

For a level `F`: `S = 10 + 12 Theta - F`, `c = F + 5 + 3 Theta`, `sigma = 15 (1 + Theta)`,
`D = S^2 - 540 Theta`, `u = sqrt D`, `w = 4F + 5 - 3 Theta`.

    R3(x) = (6x - c) q(x),   q(x) = 9x^2 - S x + 15 Theta,   (x')^2 = 16 eps^2 R3(x).

Checked (chemlean): `c + S = sigma`; `w = 3c - S = 3 sigma - 4S`; the cubic has leading
coefficient 54 and the expansion `54x^3 - (6S+9c)x^2 + (cS + 90 Theta)x - 15 Theta c`;
`q(1) = F - Phi_s = 6 (x_a - 1)`, `x_a = c/6`; `q((S +- u)/18) = 0`.

**Period in the unit `eps = 1`.** `T_x` is the period of `x`. The orbit period is `P`:

    circulation (Phi_p < F < Phi_s):  T_x = K(m) / sqrt(6u),         m = (1 + w/u)/2,   P = 2 T_x
    libration   (Phi_s < F < Phi_K):  T_x = K(m) / sqrt(3 (w + u)),  m = 2u/(w+u),      P = T_x

(`P = 2 T_x` on circulation because `omega` advances `pi` per `x` period.)

**Theorem (proved-conditional on J1, J3, J4, J6', J7', J-ratio).** Fix `0 < Theta < 1`.

(a) *Circulation.* For every `F` in `(Phi_p, Phi_s)`: `0 < m < 1` and

    d ln T_x / dF  >=  S / (4 D)  >  1/96  >  0.

(b) *Libration* (`Theta < 3/5`). For every `F` in `(Phi_s, Phi_K)`: `0 < m < 1` and

    d ln T_x / dF  <  - 2/(w + u)  <  - 1/45  <  0.

(c) The exceptional set of `F` is **empty**. So `dP/dF > 0` on circulation, `dP/dF < 0` on
libration, for every `Theta` in `(0,1)`. No restriction to `Theta >= delta^2` and no separatrix
layer is needed for the sign. The poles and `Phi_K` are equilibria, not regular components.

(d) *Rotation number.* For the map `exp(tau X_Phi)` on a closed orbit of period `P(F)` the
rotation number (turns per step) is `rho(F) = tau / P(F)` and

    d rho / dF = - rho * d ln P / dF,      with   |d ln P / dF| >= 1/96 (circulation), 1/45 (libration).

With the action `I`, `dI/dF = P / (2 pi)`, the twist is
`d(2 pi rho)/dI = -4 pi^2 tau P'(F) / P(F)^3`, never zero on the open branches.

(e) The same holds at `Theta = 3/5` (the pitchfork) and for `Theta > 3/5`, where there is only
circulation and `m` need not be monotone in `F`.

## 3. The closed forms (J4, J6')

*Roots.* `R3 = 54 (x - x_a)(x - r_-)(x - r_+)` with `x_a = c/6`, `r_+- = (S +- u)/18`. Gaps
(checked, `root_gaps_in_terms_of_w_and_u`): `r_+ - r_- = u/9`, `x_a - r_- = (w+u)/18`,
`r_+ - x_a = (u-w)/18`. So `54 (r_+ - r_-) = 6u`, `54 (x_a - r_-) = 3 (w+u)`.

*Reality of `u`.* `D = S^2 - 540 Theta`. On `F < Phi_s`, `S > 9 + 15 Theta`, and
`(9 + 15 Theta)^2 - 540 Theta = (9 - 15 Theta)^2 >= 0` (checked), so `S > s0 = sqrt(540 Theta)`
and `D > 0`. On `Phi_s < F < Phi_K`, `S > s0` by the definition of `Phi_K`, so `D > 0` again.

*The key polynomial identity* (checked, `discriminant_identity`):

    w^2 - D = 15 (F - Phi_p)(F - Phi_s).

*Circulation.* For `Phi_p < F < Phi_s` the right side is negative, so `|w| < u` and
`0 < m = (1 + w/u)/2 < 1`. Also `F < Phi_s` gives `q(1) < 0` so `r_- < 1 < r_+`, and
`x_a < 1`. With `w + u > 0`, `x_a > r_-`. The orbit has `x <= 1 < r_+`, and `R3 > 0` only on
`(r_-, x_a) union (r_+, inf)`, so `x` oscillates on `(r_-, x_a)` between simple roots. By J6'
with `e1 = r_-`, `e2 = x_a`, `e3 = r_+`: `T_x = (1/2) * 2K(m)/sqrt(54 (r_+ - r_-)) = K(m)/sqrt(6u)`.
(Here `T_x = (1/(2 eps)) int dx / sqrt(R3)` from the secular note, section 2 (D).)

*Libration.* For `F > Phi_s` the right side is positive and `w > 9 - 15 Theta > 0`, so `w > u` and
`0 < m = 2u/(w+u) < 1`. `x_a > 1` and `q(1) > 0`. The midpoint `S/18` of the roots of `q` is
below `1` (`S < 9 + 15 Theta < 18`, checked as `libration_roots_lie_below_one`), so both roots
lie below `1`. `R3 > 0` on `(r_-, r_+)`, and J6' with `e3 = x_a` gives
`T_x = K(m)/sqrt(54 (x_a - r_-)) = K(m)/sqrt(3 (w+u))`.

*Ends.* At `F = Phi_p`: `w = -u`, `u = 15 - 9 Theta`, so `m = 0` and
`T_x = (pi/2)/sqrt(6 (15 - 9 Theta))`, the coplanar-pole period of the secular note (B).
At `F = Phi_s`, `u = |9 - 15 Theta|`, so `m = 1` for `Theta < 3/5` (`T_x -> infinity`, separatrix),
`m = 0` for `Theta > 3/5` (circular pole, finite period). (Checked: `ends_of_the_circulation_branch`.)

## 4. Dimensionless reduction

Put `s0 = sqrt(540 Theta)`, `s = S/s0`, `u1 = u/s0` (so `u1^2 = s^2 - 1`, `s > 1`),
`kappa = sigma/s0 = sqrt(15) (1 + Theta) / (6 sqrt(Theta))`, `N = 3 kappa - 4 s + u1`.
Then `w/s0 = 3 kappa - 4 s`, and `S` decreases as `F` grows: `d/dF = -(1/s0) d/ds`.

Facts about `kappa`: `kappa = 4/3` exactly at `Theta = 3/5` (the value `(1+Theta)/sqrt(Theta)`
is `1.6/sqrt(0.6)`), and `kappa > 4/3` for `Theta < 3/5`. These are used only to say when
`A = 3 kappa s - 4` is positive. Part (a) does not need it. Part (b) does not need it either.

Write `A = 3 kappa s - 4`. Checked (`circulation_modulus_derivative_numerator`):
`4 (s^2 - 1) + s (3 kappa - 4s) = A`.

## 5. Proof of (a), (b), (c)

Two elementary facts about `K` (from J7'; `K(m) = int_0^{pi/2} (1 - m sin^2 phi)^(-1/2) dphi`):

- (K1) `K'(m) > 0`. (The integrand increases with `m`.)
- (K2) `K'(m) <= K(m) / (2 (1 - m))`. (Differentiate: `K' = (1/2) int sin^2 phi (1 - m sin^2 phi)^(-3/2)`;
  use `sin^2 phi <= 1` and `(1 - m sin^2 phi)^(-1) <= 1/(1-m)`.)
- (K3) `(4 - 2m) K'(m) >= K(m)` for `0 <= m < 1`, strict for `m > 0`. Proof: the coefficient of
  `m^n` in `(4 - 2m) K' - K` is `(pi/2) a_n ((2n+1)^2/(n+1) - 2n - 1) = (pi/2) a_n n (2n+1)/(n+1)`,
  by J-ratio. It is `>= 0` (checked: `coefficient_inequality_for_4Kprime_over_K`, and exact for
  `n <= 60`: `termwise_form_of_the_series_step`) and `> 0` for `n >= 1`.

### 5.1 Circulation

`ln T_x = ln K(m) - (1/4) ln (s^2 - 1) + const`, with `m = (1 + (3 kappa - 4 s)/u1)/2`.

    dm/ds = - A / (2 u1^3).

(derivation: `dm/ds = -(1/2) u1^(-3) [4 (s^2-1) + s (3 kappa - 4 s)]`, the bracket is `A`.)

    d ln T_x / ds = (K'/K) (dm/ds) - s / (2 u1^2).

*Case `A >= 0`.* Both terms are `<= 0` (K1), the second is `< 0`. So
`d ln T_x / ds <= - s / (2 u1^2)`.

*Case `A < 0`.* The first term is positive and by (K2) at most `(-A) / (4 (1-m) u1^3)`. Since
`1 - m = (u1 - 3 kappa + 4 s)/(2 u1) > 0`, then
`2 (1-m) u1 = u1 - 3 kappa + 4 s`. The claim `(-A)/(4 (1-m) u1^3) < s/(2 u1^2)` is, after
clearing the positive factors, `4 - 3 kappa s < s (u1 - 3 kappa + 4 s)`, that is
`4 < s u1 + 4 s^2`. This is true because `s > 1` (checked: the difference is `s u1 + 4 u1^2 > 0`,
`circulation_case_B_margin`). More precisely the total is

    d ln T_x / ds <= - (s + 4 u1) / (4 u1^2 (1 - m))  <=  - s / (4 u1^2).

In both cases `d ln T_x / ds <= - s / (4 u1^2) < 0`. Convert: `d/dF = -(1/s0) d/ds`,
`s / (s0 u1^2) = S / D`:

    d ln T_x / dF  >=  S / (4 D).

Since `D <= S^2`, this is `>= 1/(4 S)`, and `S < 15 + 9 Theta < 24` on circulation (checked:
`circulation_lower_bound_uses_S_below_24`), so `> 1/96`. This proves (a). `P = 2 T_x` has the
same logarithmic derivative.

### 5.2 Libration

`ln T_x = ln K(m) - (1/2) ln N + const` (the factor `s0` is a constant), with `m = 2 u1 / N`,
`N = 3 kappa - 4 s + u1 = (w+u)/s0 > 0`. With `du1/ds = s/u1`, `dN/ds = -4 + s/u1`:

    dm/ds = 2 (u1' N - u1 N') / N^2 = 2 A / (u1 N^2)

(checked: `u1 (u1' N - u1 N') = s N + 4 u1^2 - s u1 = A`, `libration_modulus_derivative_numerator`).

    d ln T_x / ds = Q * 2A/(u1 N^2) + (4 u1 - s)/(2 u1 N),     Q = K'(m)/K(m) > 0.

Multiply by `2 u1 N^2`: the sign is that of `E := 4 A Q + N (4 u1 - s)`. Using
`A = s N - s u1 + 4 u1^2` (checked, `libration_A_decomposition`), `m N = 2 u1`, `u1^2 = s^2 - 1`:

    E = N * ( s [4 Q (1 - m/2) - 1]  +  N m (4 Q m + 2) )      (checked, `libration_final_identity`).

By (K3), `4 Q (1 - m/2) = (4 - 2m) K'/K >= 1`, so the first bracket is `>= 0`. The second term is
`> 0` since `N, m, Q > 0`. So `E > 0`, and more precisely

    d ln T_x / ds = E/(2 u1 N^2) >= N m * 2 / (2 u1 N) = m / u1 = 2 / N.

`d ln T_x / dF = -(1/s0) d ln T_x / ds <= -2 / (s0 N) = -2/(w+u)`. On libration `F < Phi_K <= 10`
(`Phi_K = Phi_s + 9 (1-x*)^2 <= 1 - 3 Theta + 9`), so `w = 4F + 5 - 3 Theta < 45` (checked,
`libration_lower_bound_uses_w_below_45`) and `u < w`, so `w + u < 90` and the bound is `< -1/45`.
This proves (b). The cancellation at `u1 -> 0` (Kozai point) is why (K3) is needed and the weaker
`K' >= K/4` is not enough near `Theta = 3/5`: the crude bound leaves `12 kappa - 17 s + 8 u1`, which
is negative at `s = 1` for `kappa < 17/12`.

### 5.3 (c) to (e)

(c) is (a) and (b). (e): nothing in 5.1 used `Theta < 3/5`. For `Theta > 3/5`, `A` changes sign
inside the branch (checked at the `Phi_s` end: `A = 135 (1-Theta)(3-5Theta)/(540 Theta) < 0`
there), which is why the case `A < 0` is needed. Both periods at the ends are finite and
`T_x(Phi_p) < T_x(Phi_s)`. (d): `rho = tau/P`, so `d rho/dF = -tau P'/P^2 = -rho (ln P)'`.
`2 pi rho` is the angle step, `d/dI = (dF/dI) d/dF = (2 pi / P) d/dF`.

## 6. Explicit constants for Moser

For a compact set `K` of levels inside an open branch, with `P_max(K) = max P`:

    |d rho / dF| >= tau / (96 P_max)        (circulation),
    |d rho / dF| >= tau / (45 P_max)        (libration),

with `tau = c_* S^(-3/2)`. Near the separatrix `P_max` grows like a logarithm, so the constant
degrades like `1 / ln(1/gamma)` on the layer `|F - Phi_s| >= gamma`. The sign is unaffected.
(Evidence, float: the minimum of the ratio `d ln T_x/dF / (S/2D)` on the grid was 0.83, and of
`-d ln T_x/dF / (2/(w+u))` was 1.017. The first is below 1, which is why the proved bound has `4D`
and not `2D`. Both are consistent with the proved bounds.)

## 7. The planar case, corrected

The planar twist comes from the outer swept angle, not from the secular period.
From `r2-g2-m1-planar-slow-reduction`, section 8 (J8'): `g'_1 = g'_0 - Dphi(G_0) + (kick O(S^-3/2))`,
where `Dphi = int (J-G)/(mu_o R^2) dt` over the outer excursion. So the planar twist coefficient is
`d Dphi / dG`, of size `S^(-1/2)`.

*Exact swept angle (outer Kepler leg, hand, checked numerically).* Per unit mass the outer relative
orbit has `ell = (J-G)/mu_o`, energy `eps_o < 0`, gravity `M0`. Put
`b = 1/(M0 S)`, `d = -2 eps_o/M0^2`, `y = ell^2`, `e^2 = 1 - d y`. From the crossing at `R = S` out
to apocentre and back:

    Dphi(ell) = 2 arccos(W),    W = (1 - b y) / sqrt(1 - d y).

(Derivation: `u = 1/R`, `ell^2 u^2 - 2 M0 u - 2 eps_o = ell^2 (k^2 - (u - u0)^2)` with
`u0 = M0/ell^2`, then `int du / sqrt(k^2 - (u-u0)^2)`. By hand.) Float check: against an ODE
integration at `M0 = 1`, `S = 400`, `c0 = 1/2`, `ell = 0.5 ... 8`, agreement to 11 digits.

*Hypothesis (K) of that leaf.* `c = S R'^2` at the crossing lies in `[c_-, c_+]`, `0 < c_- <= c_+ < M0`.
Put `c0 = 2 eps_o S + 2 M0 = c + ell^2/S` (checked: `energy_and_crossing_speed_relation`). Then
`d = (2 M0 - c0)/(M0^2 S)`.

*Monotonicity.* `d(W^2)/dy = -(1 - b y) [M0 S c0 - y (2 M0 - c0)] / (M0^3 S^2 (1 - d y)^2)`.
(Checked: the bracket identity `swept_angle_monotonicity_numerator`.) So `Dphi` is **strictly
increasing in `ell`** exactly while `y (2 M0 - c0) < M0 S c0`. This holds if `y < S c_- / 2`
(checked: `swept_angle_increases_while_ell_squared_is_small`). With `|J - G| <= H_B` (box of
Theorem A) it holds for `S > 2 H_B^2 / (mu_o^2 c_-)`. Then, with `ell = (J-G)/mu_o > 0`:

    d Dphi / dG = -(1/mu_o) d Dphi / d ell < 0,   and  |d Dphi / d ell| ~ 2 sqrt(c) / (M0 sqrt(S)).

(The leading form: `Dphi ~ 2 ell sqrt(c)/(M0 sqrt S)`; float check at `ell = 0.5`: 0.03535 exact
against 0.03536 from the leading form.) For `J - G < 0` use the mirror (J-RETRO of that leaf).

*So the planar rotation-number derivative* at the level of the first-order map is
`d rho_pl / dG = -(1/(2 pi)) d Dphi / dG = + (1/(2 pi mu_o)) d Dphi / d ell`, of size
`S^(-1/2)`, nonzero. Against the kick of size `S^(-3/2)` the ratio is `S^(-1)`. This is **conditional
on J8'**, which is a hand estimate there. It is not proved here that the true planar map equals this
first-order form to the accuracy Moser's theorem needs (item 1 of section 9).

## 8. What this gives g2-m1

- Spatial secular twist: nondegenerate everywhere on the open branches, no exceptional `F`.
  The quantitative constants are in section 6.
- The perturbation size relative to the twist: the twist is `~ tau * |ln P|'`, of size
  `S^(-3/2)` times a constant independent of `S`. The leaf `m1o-reentry-same-pair-gap-floor`
  gives the excursion error at order `S^(-3)`. The ratio is `S^(-3/2)`: small. That is the form
  Moser's twist theorem wants, once the map really is `h`-preserving (item 2 of section 9).
- The rotation numbers of `exp(tau X_Phi)` are `rho = tau/P`, of size `S^(-3/2)`: all invariant
  circles that survive have Diophantine `rho` near `0`. A near-identity map has `rho` small, so
  the resonances `rho = p/q` with small `q` are absent and the twist theorem applies in its
  near-identity (flow) form. That is a consumer fact, not proved here.

## 9. What stays open (smaller statements)

1. **J8' and its accuracy.** The planar first-order map to the order Moser needs. In
   `r2-g2-m1-planar-slow-reduction` it is a hand estimate only.
2. **`h` is not conserved by the true spatial map.** The frozen-axis model has `h' = 0`. The axis
   `Y` turns by `O(S^(-1/2))` over an excursion, which exceeds `tau`. A 2-dof twist (frequency map
   nondegeneracy in `(h, F)` with the node rate `Omega' = 6 eps h (1 + 5 (1-x) s / x)`) is a
   different statement and is **not** treated here. Statement: the determinant
   `d(2 pi/P, <Omega'>)/d(h, F)` is nonzero. Not computed.
3. **The constants.** `c_*` (J-tau), and the exact domain `K` that the later leaves choose.
4. **Poles.** Birkhoff action-angle breaks at `x = Theta` and `x = 1`. Compact sets `K` avoid them.
   The finite limits of `P'` at the poles exist and have the same sign (the bounds of section 5
   hold up to the closure), but the smoothness of the action at the pole is not shown.
5. **Polar band.** Subtree H is not touched. Nothing here depends on `Theta >= delta^2`.

## 10. Checks

`uv run chemlean r2-g2-m1-twist-nondegeneracy.chem.py` runs 30 theorems. `--sorries` lists five:
J-ratio, J-K4, J6' with J7', J4, and J8'. No other file was edited. Full tests, ruff, and
`--sorries` on `general_theorem.chem.py` were not run (not asked).
