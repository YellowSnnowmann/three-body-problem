# K7-MICRO-LEDGER: the calculus and averaging steps that stop strict closure of the K7 direct clock

Scope: the six-leaf direct clock family (`direct-input-packet` -> `direct-first-exit` ->
`direct-sundman-oscillator` -> `direct-anchor-conversion` -> `direct-global-floor` ->
`direct-windowed-eccentricity`), plus the lifted-angle correlation leaf
`h4-k7-clock-lifted-hit` and the averaging steps of `h4-k7-clock-binet-timing` that the task
names. Read: `CORE-H-k7-clock.md`, `H-CLOSURE.md`, `calculus-base-one-place.md`,
`calculus-base.md`, `no-integral-rule.md`, all six direct leaves and their programs,
`lifted-hit.md`/`.chem.py`, `binet-timing.md`, `direct-anchor-conversion.md`/`.chem.py`, and
chemlean `docs/specs/language.md`, `every-case.md`, `sorry.md`.

Method. Every row is one elementary obligation: one rational inequality, one derivative
identity, one integral with named bounds, one ODE-uniqueness application, or one substitution.
A row names the existing chemlean constructs that could check it (`exact`, `@theorem`, `assert`,
`unknown` + `given` + `show(..., using=[...])`, `change`, `lasts`, `gronwall`, `turn`, `pi`), or
says NONE and isolates the smallest missing certificate. No new or lax proof rule is proposed.

Two corrections to the consuming task, both verified by running the programs:
(1) `h4-k7-clock-lifted-hit.chem.py` reports **11** named sorries, not 8: the eight
integral-table sorries `sorry_integral_of_u_over_a_turn`, `..._u_squared_...`,
`..._u_cubed_...`, `..._abs_sin_...`, `..._abs_cos_...`, `..._cos_times_abs_sin`,
`..._cos_squared_times_abs_sin`, `..._cos_squared_over_a_period`, plus `..._integration_by_parts_for_M1`,
`..._lifted_angle_is_globally_defined`, `..._change_of_variables_angle_time`. The "eight" counts
only the integral table.
(2) The correlation bound is `t_m <= 6.5275 < 6.53` (program prints 6.528 and checks
`t_m < 6.528 < 6.53`); the exact value is 6.52749455. `CONTINUE.md`'s `6.5170` is stale and is
not used. No claim is bent.

**Coordinator reclassification (2026-12-13).** A third correction: the derivative rows marked
BLOCKER below were mis-classified. `change(formula, rates)` is chemlean's exact chain rule, and
`show(change(...) == displayed)` checks a derivative identity as a rational identity. The rows
K7-D01, D02, D03, D04, D05, D06, D07, and the numerator step of D09 are therefore **checkable**,
and they are checked in `h5-k7-direct-derivative-identities.chem.py` (14 theorems plus the
convexity and D10 arithmetic). What remains is the *join*, not the calculus: the declared rates
must be the physical ones (Newton's law `q'' = -q/r^3 + T` and the Sundman clock `dt/dtau = r`),
which is the leaves' own hypothesis H3'. The integral rows K7-I01..I18 and the FTC/Leibniz/Fubini
rows K7-A05..A08 remain BLOCKER: chemlean has no term former for an integral, so no `change`
argument reaches them. The correlation arithmetic is checked in
`h5-k7-correlation-bound.chem.py`; the exact value is pinned above 6.5274 and below 6.5275.
K3 and K4 have the analogous split, recorded in `K3-K4-MICRO-LEDGER.md`. Nothing is weakened:
every new theorem is an exact conditional on the leaf's declared rates, and every still-missing
step is named.

Legend for `triviality`: **TRIVIAL** = exact rational, already checked by an existing construct;
**ALGEBRA** = polynomial/rational identity, checkable by `show`/`exact`; **BLOCKER** = no
chemlean construct can express it; **STRUCTURAL** = input or logical step, not mathematics.

## Ledger (dependency order)

| id | exact statement | deps | source file | old sorry/join | chemlean route | triviality |
|---|---|---|---|---|---|---|
| K7-A01 | A continuous f on a closed bounded interval attains its max and min (used for min tau' > 0 and min of k). | none | direct-sundman-oscillator.md; calculus-base-one-place.md B1 | `J4`; B1 | NONE: no function/set/continuity certificate | BLOCKER |
| K7-A02 | A continuous f on [a,b] attains every intermediate value (first exit; binet crossing). | A01 | direct-first-exit.md s.12; binet-timing.md J4 | `J4`; `sorry_crossing_and_min_is_plus_e` | NONE: no continuity certificate | BLOCKER |
| K7-A03 | For P = (abs(rho-1)<15 lam and R>D+2.04c), S={t:P on [0,t]} is a nonempty closed initial interval and T0=sup S is in S. | A01 | direct-first-exit.md s.5 | `J4` (closed-set argument) | NONE: no set/subset type | BLOCKER |
| K7-A04 | From a classical C2 solution, r,R,rho,B and the three gaps are continuous on [0,7]. | A20 | direct-input-packet.md s.12 | `J4` continuity | NONE: no function type | BLOCKER |
| K7-A05 | H(x)=int_a^x h is C1 with H'=h for continuous h (FTC part 1). | none | direct-sundman-oscillator.md s.12 | `sorry_fundamental_theorem_of_calculus` | NONE: no integral term former; `change` cannot form int | BLOCKER |
| K7-A06 | int_a^b F' = F(b)-F(a) for C1 F, componentwise for vectors (FTC part 2). | A05 | direct-sundman-oscillator.md s.12 | `sorry_fundamental_theorem_of_calculus` | NONE: no integral term former | BLOCKER |
| K7-A07 | G(T)=int_a^T f(z)phi(T-z)dz is C1 and G'=f(T)phi(0)+int_a^T f phi'(T-z) (Leibniz). | A05,A04 | direct-sundman-oscillator.md s.8 | `sorry_fundamental_theorem_of_calculus` | NONE: no differentiation under an integral | BLOCKER |
| K7-A08 | int_0^T int_0^t f(z)sin(t-z)dz dt = int_0^T f(z)(1-cos(T-z))dz (Fubini on a triangle). | A05,A06,A07 | calculus-base-one-place.md D6 | `sorry_fubini_triangle` | NONE: no product-integral/Fubini construct | BLOCKER |
| K7-A09 | (fg)'=f'g+fg' and the quotient rule; also (sqrt x)'=1/(2 sqrt x), (abs x)'=x/abs x. | none | direct-sundman-oscillator.md s.12 | `sorry_product_and_chain_rule` | `change` + `show`: products and quotients are exact identities (a09_product_and_quotient_rule); sqrt/abs are `change`'s trusted root rule. The declared-rate join is Newton's law | **CHECKED** (ALGEBRA) |
| K7-A10 | (g o f)'=(g' o f) f' (chain rule), including differentiating a composition of r,R,rho. | A09 | direct-sundman-oscillator.md s.12 | `sorry_product_and_chain_rule` | NONE: `change` uses declared rates, not a composed function | BLOCKER |
| K7-A11 | Rolle and the mean value theorem on [a,b]. | A01 | direct-sundman-oscillator.md s.12 | `sorry_zero_derivative_means_constant` | NONE: no MVT construct | BLOCKER |
| K7-A12 | A C1 function with zero derivative on an interval is constant. | A11 | direct-sundman-oscillator.md s.7,s.8 | `sorry_zero_derivative_means_constant` | NONE | BLOCKER |
| K7-A13 | Mean value inequality along the pair segment: abs(F(b)-F(a)) <= sup abs(F') (b-a), scalar and vector. | A11,A12 | direct-global-floor.md s.4; direct-first-exit.md s.3 | `J4` mean value inequality | NONE: `lasts` propagates inequalities, it does not supply MVT | BLOCKER |
| K7-A14 | If tau is C1 with tau'>0, tau is a strictly increasing bijection with C1 inverse and t'(y)=1/tau'(t(y)) (IFT). | A11,A04 | direct-sundman-oscillator.md s.4 | `sorry_inverse_function` | NONE: no inverse-function certificate | BLOCKER |
| K7-A15 | (cos)'=-sin, (sin)'=cos, cos^2+sin^2=1, angle addition, period 2pi. | A10 | direct-sundman-oscillator.md s.12 | `sorry_angle_addition_and_polar_parametrization` | NONE: `sin,cos,pi` are inexact error-balls (comparison is an error); `turn` is exact only at rational shares, not at a symbolic angle | BLOCKER |
| K7-A16 | Every unit vector is (cos theta, sin theta) for a theta in [0,2pi). | A15,A02 | direct-sundman-oscillator.md s.10 | `sorry_angle_addition_and_polar_parametrization` | NONE: no exact trig at symbolic angle | BLOCKER |
| K7-A17 | **Interval `[0,T]`**, closed and bounded. **Hypotheses:** continuous `X,Z:[0,T]->R^2` components satisfy `X^2+Z^2>0` throughout; `e0=sqrt(X(0)^2+Z(0)^2)`; `theta0` satisfies `(X(0),Z(0))=e0(cos theta0,sin theta0)`. **Conclusion:** there exists continuous `theta:[0,T]->R` such that, with `e=sqrt(X^2+Z^2)`, `theta(0)=theta0` and `(X,Z)=e(cos theta,sin theta)` throughout. | A15,A16,A02 | lifted-hit.md s.4(b) | `sorry_lifted_angle_is_globally_defined` | e7eb8693 proves only invariance of a supplied differentiable matching angle. General existence remains named open; no parent closes | **PARTIAL: general existence open** |
| K7-A18 | pi < 22/7, from int_0^1 x^4(1-x)^4/(1+x^2) dx = 22/7 - pi > 0. | A05,A06,A09,A11,A15 | calculus-base-one-place.md B9 | B9 | NONE for the integral/positivity step; the polynomial identity x^4(1-x)^4=(1+x^2)(x^6-4x^5+5x^4-4x^2+4)-4 is `ALGEBRA` | BLOCKER |
| K7-A19 | pi < 3.1416 (Machin: 16 arctan(1/5) - 4 arctan(1/239)). | A18,A15 | direct-sundman-oscillator.md s.12 | `sorry_pi_below_3_1416` | Partial: once `exact("31416/10000")` is supplied as an upper bound, the rational comparison is TRIVIAL; the inequality pi<3.1416 itself has no construct | BLOCKER |
| K7-A20 | A classical collision-free C2 solution exists, is unique, and is continuous on [0,7] (H3). | none | direct-sundman-oscillator.md s.12; direct-global-floor.md J4 | `sorry_ode_existence_and_continuity`; H3 | NONE: no solution/function type; `lasts` assumes a motion, it does not produce one | STRUCTURAL |
| K7-D01 | rho' = -2 u.T, from rho=2/r-abs(u)^2, q''=-q/r^3+T and r'=q.u/r. | A09,A10,A20 | direct-global-floor.md s.5 | `J4`; hand | `change` + `show`: d01_rho_rate_is_minus_two_u_dot_T checks it in 2D components; join = Newton's law (declared rates) | **CHECKED** (ALGEBRA) |
| K7-D02 | r'=y/r and y'=abs(u)^2-1/r+B, with y=q.u, B=q.T. | A09,A10,A20 | direct-sundman-oscillator.md s.5 | `J4`; hand | `change` + `show`: d02_y_rate_is_u_squared_minus_one_over_r_plus_B; `r'=y/r` is the declared radial rate | **CHECKED** (ALGEBRA) |
| K7-D03 | eps' = u.T (Kepler terms cancel), eps=abs(u)^2/2-1/r. | A09,A10,A20 | direct-global-floor.md s.5 | `J4`; hand | `change` + `show`: d03_eps_rate_is_u_dot_T checks the Kepler cancellation exactly | **CHECKED** (ALGEBRA) |
| K7-D04 | b'=T x s + u x (q x T), so abs(b')<=2 lam r^2 abs(u)<=4.113 lam and abs(e-e0)<=28.791 lam on [0,7]. | A09,A10,A20 | lifted-hit.md s.2(d),s.5 | hand (lifted-hit) | `change` + `show`: d04_eccentricity_vector_rate checks b' componentwise; the norm bound is the triangle inequality (A13) and the terminal arithmetic is d10_eccentricity_drift_constants | **CHECKED** (ALGEBRA; norm step A13) |
| K7-D05 | d/dtau = r d/dt and dr/dtau = y, where tau'=1/r. | A14,A10,D02 | direct-sundman-oscillator.md s.4,s.5 | `sorry_inverse_function` | `change` + `show`: d05_sundman_radial_rate_is_y checks r_tau = r r_t = y; the IFT (A14) supplies that the clock is invertible | **CHECKED** (ALGEBRA) |
| K7-D06 | r_tautau + r = 1 + f with f=(1-rho)r+rB (regularised oscillator). | D05,A09,A10,D02 | direct-sundman-oscillator.md s.5 | hand | `change` + `show`: d06_regularised_oscillator checks r_tautau = r y_t and the algebra | **CHECKED** (ALGEBRA) |
| K7-D07 | R'' = (abs(V)^2-R'^2)/R + Y.Y''/R >= -abs(Y''), so R(t)>=R0+w0 t-K t^2/2. | A09,A10,A20 | direct-first-exit.md s.3 | `J4` | `change` + `show`: d07_radial_acceleration_identity checks the second-derivative identity; the inequality R''>=-|Y''| is A13 and integrating twice is A06 | **CHECKED** identity (inequality A13, A06) |
| K7-D08 | If w''+w=0 and w(0)=w'(0)=0 then E=(w')^2+w^2 is constant and zero, hence w=0. | A09,A11,A12 | direct-sundman-oscillator.md s.7 | hand (uniqueness energy argument) | `change` + `show`: d08_oscillator_energy_has_zero_derivative checks E'=0; "zero derivative on an interval is constant" (A11,A12) and E(0)=0 remain the join | **PARTIAL** (derivative checked; A11,A12 block) |
| K7-D09 | theta' = l/r + (cos theta (l'y+lB) + sin theta (rho' r))/e, so theta'>=0.478; and abs(rem)<=8 lam via Cauchy-Schwarz on the circle. | D01,D02,A09,A10,A15 | lifted-hit.md s.4,s.5 | hand; `the_exact_rate_identity` checks only the polynomial shadow | `change` + `show`: d09_angle_numerator_identity checks the full numerator X Z'-Z X' and d09_theta_rate_is_above_478 checks the 0.478 lower bound; theta'=(XZ'-ZX')/e^2 is the atan/trig derivative (A15), still the join | **PARTIAL** (numerator and positivity checked; A15 block) |
| K7-D10 | abs(de/dt) <= abs(b') <= 4.113 lam and abs(e-e0)<=7*4.113 lam<=28.791 lam on [0,7]. | D04 | lifted-hit.md s.2(d) | hand | d04_eccentricity_vector_rate gives b'; d10_eccentricity_drift_constants checks 2*2.04*1.008<=4.113 and 4.113*7=28.791; the norm bound is A13 | **CHECKED** identity + arithmetic (norm step A13) |
| K7-RETURN-INV | With (5), (10), `u=rho r`, `l^2=rho`, `l>0`, and `rem>=-8 lam`, the exact pointwise bound `dt/dtheta <= u/(l^3-8 lam u)` holds, with `l^3=rho^{3/2}`. | (5),(10),D09 | lifted-hit.md s.6.1 (12) | formerly a hand reciprocal step | `show` order algebra in `h6-rewrite-k3-k7-return-inv`; independently strict | **CHECKED, independently strict** |
| K7-I01 | int_0^{2pi} (1+a cos u+b sin u) du = 2pi (antiderivative u+a sin u-b cos u). | A05,A06,A15 | direct-sundman-oscillator.md s.8 | formerly hand; turn integrals | `h5-mech-k7-i01a`; exact waves + FTC2, independently strict | **STRICT, WIRED** into direct Sundman; parent open |
| K7-I02 | **Full-period interval `[0,2pi]`:** `int_0^{2pi} abs(sin u) du=4`, now proved. **Arbitrary-window interval `[a,a+L]` hypotheses:** every real `a` and real `L` with `0<=L<=2pi`. **Remaining conclusion:** `int_a^{a+L} abs(sin u) du<=4`. This uses nonnegativity and `2pi`-periodicity. The contained case `0<=a<=b<=2pi`, with `b=a+L`, is also proved. | A05,A06,A15 | direct-sundman-oscillator.md s.8; lifted-hit.chem.py abs-sin | `sorry_integral_of_abs_sin_over_a_period`; remainder `sorry_abs_sin_over_any_interval_of_length_at_most_two_pi` | e7eb8693 `abs_wave_integral`/`window` proves the full period and contained window. Arbitrary periodic translation needs whole-turn substitution and remains a named sorry | **PARTIAL: arbitrary window open** |
| K7-I03 | On `[0,2pi]`, `int_0^{2pi} abs(cos u) du=4` and `int_0^{2pi} cos u du=0`. | A05,A06,A15 | lifted-hit.chem.py abs-cos | `sorry_integral_of_abs_cos_over_a_period` | e7eb8693 `abs_wave_integral` + signed `integral`; independently checked | **CHECKED at scoped integral level; consumers joined by reading** |
| K7-I04 | int_0^tau (1-cos u) du = tau - sin tau <= 2pi on [0,2pi] (monotone). | A05,A06,A15,A11 | direct-sundman-oscillator.md s.8 | hand; turn (iii) | NONE | BLOCKER |
| K7-I05 | If k>=0 is integrable then int_0^tau k <= int_0^{2pi} k for tau<=2pi. | A05 | direct-sundman-oscillator.md s.8 | hand; turn (iv) | NONE: no integral monotonicity construct | BLOCKER |
| K7-I06 | int_0^{2pi} (1-e cos t) dt = 2pi. | A05,A06,A15 | lifted-hit.chem.py line 236 | formerly `sorry_integral_of_u_over_a_turn` | `h5-mech-k7-i06a`; exact waves + FTC2, independently strict | **STRICT, WIRED** into hit/periapsis; parents open |
| K7-I07 | int_0^{2pi} (1-e cos t)^2 dt = pi(2+e^2). | I06,A05,A06,A15 | lifted-hit.chem.py line 242 | formerly `sorry_integral_of_u_squared_over_a_turn` | `h5-mech-k7-i07a`; exact waves + FTC2, independently strict | **STRICT, WIRED** into hit/periapsis; parents open |
| K7-I08 | int_0^{2pi} (1-e cos t)^3 dt = pi(2+3e^2). | I06,A05,A06,A15 | lifted-hit.chem.py line 248 | formerly `sorry_integral_of_u_cubed_over_a_turn` | `h5-mech-k7-i08a`; exact waves + FTC2, independently strict | **STRICT, WIRED** into hit/periapsis; parents open |
| K7-I09 | For real `theta0`, integer `k`, and `W=[theta0,whole_turn(k)]`, `int_W cos(t) abs(sin t) dt=-(1/2)sin(theta0)abs(sin(theta0))`; no sign restriction on `theta0` or `k`. | A05,A06,A15 | lifted-hit.chem.py cos-abs-sin | `sorry_integral_of_cos_times_abs_sin` | e7eb8693 `abs_wave_integral`, antiderivative `sin^2/2`, factor `cos`; exact whole-turn endpoint vanishes | **CHECKED at scoped integral level; consumers joined by reading** |
| K7-I10 | On `[0,2pi]`, `int_0^{2pi} cos(t)^2 abs(sin t) dt=4/3`; for every `[a,b]` contained in `[0,2pi]`, `int_a^b cos(t)^2 abs(sin t) dt<=4/3`. | A05,A06,A15,A09 | lifted-hit.chem.py cos-squared-abs-sin | `sorry_integral_of_cos_squared_times_abs_sin` | e7eb8693 `abs_wave_integral`/`window`, antiderivative `-cos^3/3`, even nonnegative factor `cos^2`; independently checked | **CHECKED at scoped integral level; consumers joined by reading** |
| K7-I11 | int_W cos^2 t dt <= pi+1/4 for a window of length L<2pi. | A05,A06,A15 | lifted-hit.chem.py line 280 | formerly `sorry_integral_of_cos_squared_over_a_period` | `h5-mech-k7-i11a`; exact waves + FTC2, independently strict | **STRICT, WIRED** into hit; parent open |
| K7-I12 | int_0^tau abs(sin(tau-z)) dz = int_0^tau abs(sin u) du (substitution u=tau-z). | A05,A06 | direct-sundman-oscillator.md s.8 | hand; substitution | NONE: no change-of-variable construct | BLOCKER |
| K7-I13 | **Time interval `[0,t]` hypotheses:** `theta` is C1 with `theta'>0` throughout; `s` is C1. **Substitution conclusion:** `int_0^t s'(r)dr=int_{theta(0)}^{theta(t)} (s o theta^{-1})'(u)du`, equivalently `int_0^t f(theta(r))theta'(r)dr=int_{theta(0)}^{theta(t)} f(u)du` for continuous `f`. **Periodic-window interval `[a,a+L]` hypotheses:** integrable `f>=0`, `f(u+2pi)=f(u)`, every real `a`, and `0<=L<=2pi`. **Domination conclusion:** `int_a^{a+L}f(u)du<=int_0^{2pi}f(u)du`. | A05,A06,A10,A15 | lifted-hit.chem.py change-of-variables | `sorry_change_of_variables_angle_time` | Unmerged substitution with periodic domination remains unsound/open after the cache-key counterexample. Both exact clauses remain named open | **BLOCKER: chemlean-feature; do not use the rejected rule** |
| K7-I14 | **Interval `W=[theta0,whole_turn(k)]` hypotheses:** real `theta0,e0`, integer `k`, C1 `e:W->R`, and `e(theta0)=e0`. **Conclusion:** `M1=int_W (e(t)-e0)cos(t)dt=-int_W e'(t)sin(t)dt`. The boundary is exactly `[(e(t)-e0)sin(t)]_W=0`, using only the lower value and `sin(whole_turn(k))=0`. **Strict-width case** `theta0<whole_turn(k)` is proved. **Zero-width remainder:** on `W=[whole_turn(k),whole_turn(k)]`, the same identity must hold with `e(whole_turn(k))=e0`. | A06,A09,A15,D10 | lifted-hit.chem.py M1 | `sorry_integration_by_parts_for_M1`; remainder `sorry_integration_by_parts_for_M1_at_zero_width` | e7eb8693 `by_parts` proves strict width and exact boundary. The zero-width integral evaluation remains a named sorry | **PARTIAL: zero width open** |
| K7-I15 | delta(tau)=int_0^tau f(z) sin(tau-z) dz and it is the unique solution of delta''+delta=f, delta(0)=delta'(0)=0. | A05,A07,A09,A12,D08,D06 | direct-sundman-oscillator.md s.7 | hand; Duhamel | NONE: needs Leibniz, product rule, uniqueness | BLOCKER |
| K7-I16 | int_0^{T1} delta = int_0^{T1} f(z)(1-cos(T1-z))dz (integrated twice). | A05,A07,A09,A12,A08 | direct-sundman-oscillator.md s.8 | hand | NONE | BLOCKER |
| K7-I17 | Binet slow-variation averaging: int_0^{2pi} g cos tau = -int_0^{2pi} g' sin tau (boundary zero); abs(int g cos)<=2.016 lam*4; int g dtau<=2.016 lam (2pi)^2/2; abs(int g cos(2tau-a))<=2.016 lam*4/2. | A06,A09,D10 | binet-timing.md s.6 | hand; J3 | NONE: by-parts on a slowly varying drift | BLOCKER |
| K7-I18 | int_0^{2pi} abs(sin(2 tau - a)) d tau = 4. | A05,A06,A15 | binet-timing.md J3 | `sorry_turn_integral_abs_cos` | NONE | BLOCKER |
| K7-T01 | First exit: with the two bounds strict at T0=sup S, continuity gives P on a right neighbourhood of T0, so T0=7. | A01,A02,A03,A04,A13 | direct-first-exit.md s.5 | hand; `J4` | NONE: no set/topology construct | BLOCKER |
| K7-T02 | Segment field bound: abs(DG(W)v)<=2 abs(v)/abs(W)^3 with DG=I abs(W)^-3-3WW^T abs(W)^-5, hence abs(T)<=lam r. | A10,A13,A09 | direct-global-floor.md s.2,s.4 | `J4` | `show`: t02_lagrange_identity_plane/space check (W.V)^2<=|W|^2|V|^2, the squared operator bound; the MVT along the segment is A13 | **PARTIAL** (Lagrange identity checked; A13 block) |
| K7-T03 | For k=1+a cos tau+b sin tau with a^2+b^2=e0^2, there is tau_m with k(tau_m)=1-e0 (polar minimum attained). | A16,A15 | direct-sundman-oscillator.md s.10 | `J4`; hand | NONE: needs the exact unit-vector parametrization | BLOCKER |
| K7-T04 | Time reversal: q~(tau)=q(t-tau), Y~(tau)=Y(t-tau) is a C2 solution with data (q,-u,Y,-V). | A10,A20 | direct-windowed-eccentricity.md s.2 | hand | NONE: chain rule | BLOCKER |
| K7-T05 | Binet IVT crossing: y(0)>0, y(a+pi/2)<0, y(2pi)>0 give a strict local min, and X=+e (genuine periapsis). | A02,A13,A15 | binet-timing.md s.6 | `sorry_crossing_and_min_is_plus_e` | NONE | BLOCKER |
| K7-T06 | If t(2pi)<7 and t(T*)=7 with t strictly increasing, then T*>2pi; use tau1=min(T*,2pi), not t(2pi) before 2pi is known in [0,T*] (repairs anchor-conversion s.3d). | A14,A06,N03 | direct-anchor-conversion.md s.3d; direct-sundman-oscillator.md s.9 | circular write-up in anchor-conversion s.3d; program `clock_must_reach_a_full_turn` already uses the tau1 form | `exact`/`show`: `given(t7<=tbound,tbound<653/100)` then `show(t7<7)` | STRUCTURAL |
| K7-N01 | On [0,7]: 2.016*7=14.112<15; 2<2.04*(1-14.112 lam); 1<1.008^2*(1-14.112 lam); r<2.04; r abs(u)<1.008. | A05 | direct-first-exit.chem.py | none (already checked) | `exact(...)` comparisons in `@theorem`; `assert`; the convexity step `(1-x)^{3/2} >= 1-3x/2` is `a_max_convexity_bound` | TRIVIAL; convexity **CHECKED** |
| K7-N02 | 15*2.04+2.04^3=39.089664<39.2 and 4*39.2=156.8<=157. | none | direct-sundman-oscillator.chem.py | none (already checked) | `exact("...") < exact("...")` | TRIVIAL |
| K7-N03 | 2*pi*(1+39.2 lam) < 6.53 given lam<=1/1000 and pi<3.1416. | A19 | direct-anchor-conversion.chem.py | none (already checked) | `unknown` + `given(tpi>0,tpi<31416/10000)` + `show(...)` | TRIVIAL |
| K7-N04 | c1=5.2297, c2=4.1127, c1^2+c2^2<= (8*0.837)^2, hence abs(rem)<=8 lam. | A09,A15,D09 | lifted-hit.chem.py line 210-218 | polynomial shadow checked; derivative is D09 | `exact` comparison; Cauchy-Schwarz `show` | ALGEBRA |
| K7-N05 | I <= c1 js+c2 jt+c3 jv <= 4.6717; abs(M1)<=4.113*I lam<=19.22 lam; t_m <= 6.5275 < 6.53 (the correlation bound). | I06,I07,I08,I09,I10,I11,I12,I13,I14,N04 | lifted-hit.chem.py line 335-385 | eight integral sorries + by-parts/substitution | `exact` rational inequalities in `@theorem`; `h5-k7-correlation-bound` checks `t_m <= 6.5275 < 6.53` and `t_m > 6.5274` exactly | **CHECKED** (arithmetic) |
| K7-N06 | 44<157 and 14.112*1.044<15. | none | lifted-hit.chem.py line 391-401 | none (already checked) | `exact` | TRIVIAL |
| K7-N07 | 8.064 + 0.866*21.916 + 14.8 + 33.96 = 75.799 < 76 < 156.8. | I17 | binet-timing.chem.py | none (already checked) | `exact` | TRIVIAL |
| K7-N08 | At rho=1: e0^2=1-abs(s0)^2 and (r0-1)^2+y0^2=e0^2 (Lagrange identity); k>=1-e0 by (a cos+b sin)^2<=a^2+b^2. | A15 | direct-sundman-oscillator.chem.py | none (already checked) | `unknown`+`given`+`show(..., using=[...])`; polynomial identity | ALGEBRA |

## What this reduces to

- **The remaining blockers are the analysis facts chemlean provably cannot state (K7-A01 to
  A08, A11 to A20), not the derivative identities.** Each is a one-variable theorem applied to
  a function the leaves exhibit as C1/C2. `calculus-base-one-place.md` proves them once from one
  primitive core, and `no-integral-rule.md` proves chemlean has no term former for an integral
  and no function/set/solution type, so `--sorries` can never list them and `--no-sorry` can
  never clear them. This is a tool boundary, not a missing case. The derivative rows K7-D01 to
  D10 are **no longer** in this set: `change` is an exact chain rule, and the identities are
  checked in `h5-k7-direct-derivative-identities.chem.py`. Their only remaining input is the
  declared physical rate, i.e. Newton's law H3', which the leaves already assume.
- **The averaging steps are K7-I01 to K7-I18**: the turn integrals (I01-I05), the lifted-angle
  integrals (I06-I11), the substitution and by-parts (I12-I14), Duhamel and integrated-twice
  (I15-I16), and the Binet slow-variation by-parts (I17-I18). The correlation is the single
  sharp averaging bound K7-I14 + K7-N05, which replaces the product of suprema 2.077*4=8.31 by
  4.6717.
- **The terminal arithmetic is already done.** Every K7-N row is checked by an existing
  construct; none needs a new rule. K7-N05 is the only place the correlation number enters, and
  the program reports `t_m <= 6.528 < 6.53` (exact 6.52749455), not 6.5170.
- **The only logical repair is K7-T06**: replace the circular `t(2pi)` step in
  `direct-anchor-conversion` s.3d by the `tau1=min(T*,2pi)` device already machine-checked in
  that program (`clock_must_reach_a_full_turn`) and used in `direct-sundman-oscillator` s.9 and
  `direct-global-floor` s.6.

## Smallest missing certificates (isolated, not proposed as rules)

1. **One FTC/Leibniz certificate:** for each exhibited integrand, `H(x)=int_a^x h`, `H'=h`, and
   `int_a^b F'=F(b)-F(a)`. Covers A05-A08, I01-I18, T01.
2. **A derivative-chain certificate is NOT missing.** `change(formula, rates)` supplies it, and
   the exact identities are checked (D01-D10 in `h5-k7-direct-derivative-identities`; T02's
   Lagrange identity). What remains is the single join that the declared rates are the physical
   rates (Newton's law H3'); it is an input to the leaves, not a tool gap. T04's time reversal
   still needs the chain rule applied to a solution, which is H3'.
3. **One MVT/mean-value certificate** (scalar and vector along a segment). Covers A11-A13,
   T02, T05.
4. **One IFT/monotone-inverse certificate** for the Sundman clock. Covers A14, D05, T06.
5. **One trig-circle certificate:** derivatives, Pythagoras, angle addition, period, and every
   unit vector is `(cos,sin)`. Covers A15-A17, T03, N08.
6. **One continuity/EVT/IVT certificate.** Covers A01-A04, T01, T05.
7. **One ODE existence/uniqueness certificate (H3).** Covers A20, D08, I15, T04.

## Uncovered / not claimed

- No existing chemlean construct can check a K7-* row whose object is an integral or a
  function: the `change` construct derives the derivative of a *formula in unknowns* exactly,
  but it has no integral term former and no function type, and `lasts`/`gronwall` assume a rate
  and propagate it. The BLOCKER rows below are exactly those integral/function rows.
- The eight integral-table sorries plus the by-parts, lift and substitution sorries are 11, not
  8; the task's "eight" is the integral table only. None of the 11 is closed here: all need the
  integral certificate.
- **Checked so far (new programs, all `ok`, no sorry, ruff/format clean):**
  `h5-k7-direct-derivative-identities.chem.py` (16 theorems: D01-D10 identities, product and
  quotient rules, the two Lagrange identities, the D09 numerator and 0.478 bound, the
  rho^{3/2} convexity bound, the D10 arithmetic) and `h5-k7-correlation-bound.chem.py`
  (7 theorems, no assumptions: exact t_m <= 6.5275 < 6.53, t_m > 6.5274, and the stale 6.5170
  shown too small). See MECHANICAL-PROGRESS.md for the dependency order.
- `binet-timing`'s residual `a in (2pi/3,pi), e0 sin a<=76 lam` is open; its section-7 support is
  float evidence (`sorry_numeric_residual`), not proof. It costs the sharper `45 lambda`, not
  the core statement.
- No independent second-agent check of the six-leaf direct family exists. One author and one
  independent checker have checked the scoped `lifted-hit` changes at `e7eb8693`; exactly the
  four open cases in rows A17, I02, I13 and I14 remain.
- `lifted-hit` assumes `Tm>=7`, not `Tm>=6.53`; the dichotomy needs the `7` horizon.
- The lifted branch is redundant for `(3*)` (the one Sundman clock supplies it); its items are in
  this ledger because the task named them, not because the core rests on them.
