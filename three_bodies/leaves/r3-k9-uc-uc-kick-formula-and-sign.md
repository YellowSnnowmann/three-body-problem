# r3-k9-uc-uc-kick-formula-and-sign: the first-pass kick, its size and its sign

Lemma `r3-k9-uc-uc-kick-formula-and-sign` (serves k9-uc, kind new-math).
Program: [r3-k9-uc-uc-kick-formula-and-sign.chem.py](r3-k9-uc-uc-kick-formula-and-sign.chem.py)
(13 theorems, 4 `sorry`; `uv run chemlean` says "not finished", `--sorries` lists the four, sec 7).

**Status: reduced.** The statement as written is ill-posed in four small ways (sec 1). The corrected
statement is reduced to one hard open piece (the remainder of the real orbit against the first-order
term, sec 6) and three small ones. What is shown: the first-order kick, with every constant, derived
by hand (sec 3 to 5); its size is `A_1(P) f(phi)` with `A_1 ~ P^(3/4) exp(-n P^(3/2) / (3 sqrt K))`
and `f` a pure sinusoid; the sinusoid takes both signs; a float run of the real planar problem agrees
with the formula to a factor below 3 for P = 8, 10, 12 at e = 0.5 (sec 8). Nothing here proves the lemma. In
particular the lower bound on the real kick is **not** proved.

## Joins made by reading, and sources

Joins made by reading (no program checks them):

1. Units and symbols of note 95 sec 1: G(m1+m2) = 1, K = 1 + gamma (gamma = m3/(m1+m2)),
   E = eps + rho B - Psi conserved, P = H^2/K, outer pericentre r_p = P/2 on a near-parabola. Read in
   r2-g6b, not re-derived.
2. The chem program proves scalar identities only. That they are the exponent, the power of P, and
   the energy bookkeeping of sec 3 to 5 is by reading of this file. The chain of the three theorems
   `prefactor_square_step`, `prefactor_fourth_power_step`, `prefactor_grows_like_P_three_quarters`
   is composed by hand (A there stands for A0^4 r^12... see their docstrings).
3. The quadrupole tide per unit reduced mass, `Phi = -gamma r^2 P2(cos psi)/R^3`, with the exact
   coefficient: standard, hand-checked here, not looked up.
4. The first-order formula for the inner energy change as an integral of the explicit time
   derivative (sec 3): derived by hand here (two lines).
5. The Fourier series (r/a)^2 e^(2 i theta) = sum_k Y_k e^(i k l): definition only. Values of Y_k come
   from a float quadrature (sec 5), not from a formula.
6. The saddle-point value `(4 sqrt(pi)/3) x^(3/2) e^(-2x/3)` of the integral J: hand sketch (sec 4)
   plus float check to x = 40. A named sorry.
7. Float runs of the real three-body flow (sec 8): evidence, not proof.

Sources and read status:

* Read: r2-g6b-low-spin-plunge-Uc.md sec 3, 5, 6, 7 (this leaf is its sorries 2 and 3);
  r3-k9-uc-uc-near-exact-test-and-statement.md only for the line that cites this lemma.
* Quoted only, **not read; nothing rests on them**: Heggie 1975 (slow-flyby energy exchange),
  Roy and Haddow 2003, Petrosky and Broucke (Kepler map). Their result is **re-derived** at first
  order here from the quadrupole tide, so the first-order formula does not depend on them; the
  remainder statement of sec 6 is exactly what they would be asked for, and is not read.

## 1. The statement as written, and what is wrong with it

Claimed: for P in (P0, C0 (ln S)^(2/3)/K], `delta(B) = A(P) f(phi) (1 + o(1))` + algebraic tide terms
of mean zero, `exp(-c1 P^(3/2)) P^(-m) <= A <= exp(-c2 P^(3/2)) P^m`, `f` continuous 2pi-periodic with
both signs.

* **(W1) The `o(1)` is as P -> infinity.** The tide expansion is in r/R at pericentre, about 2 a/P.
  For P just above a fixed P0 there is no smallness. The lemma can only hold on P1 <= P <=
  C0 (ln S)^(2/3)/K with P1 a large constant. The gap P0 < P < P1 stays with the near case U2 of
  r2-g6b (finite integration), not with the formula. Float: at P = 6 (r_p = 3) the real kick is 2.5
  times the first-order one, at P = 8 it is 16 times for a circular inner pair (sec 8).
* **(W2) `f` is not a function of one phase.** In the planar problem the inner orbit has the mean
  anomaly `l0` at outer pericentre and the apsidal angle `varpi` of the inner pericentre measured
  from the outer pericentre direction. At leading order `f` depends on `l0 + 2 varpi` only (sec 5),
  so `f(phi)` is right with `phi = l0 + 2 varpi`, but "the inner mean anomaly" alone is not enough.
  In the lemma's use (sec 5 of r2-g6b) this is harmless: any rotation of the inner orbit sweeps phi.
* **(W3) "Tide terms of mean zero" is the wrong description.** Measured at apocentres
  (R >= S/2), the osculating inner energy differs from the adiabatic one by O(gamma r^2/R^3) = O(S^-3).
  They are not mean zero (they are one-signed in energy), they are just small: below the binding
  rho |B| ~ 1/S and below A wherever A >= 1/S. The kick matters only where `A >= |B| ~ K/S`, so only
  there is the claim used (sec 6, last paragraph). Named sorry `tide_terms_are_removed_...`.
* **(W4) Orientation and the exponent.** The exponent is `c = n / (3 sqrt K)` with `n = a^(-3/2)` the
  inner mean motion at the moment of the pass. So `c1 = c2` for fixed a, and `c1 >= c2 > 0` is
  only the range of a in [1/2, 2] (floor, r2-g6b 2a): c2 = 2^(-3/2)/(3 sqrt K), c1 = 2^(3/2)/(3 sqrt K),
  at first order. Prograde and retrograde (outer motion in the sense of the inner motion, or against
  it) swap the dominant harmonic k = +1 and k = -1 (sec 4); both amplitudes are nonzero.
* **(W5) e_inner bounded away from 0 is needed, not a convenience.** For a circular inner orbit the
  harmonic k = 1 has Y_1 = 0 at first order. The real kick then has the *same* exponent as the
  k = 1 term, through the algebraic eccentricity the tide itself induces (second order). The float
  run at r_p = 3, 4, 5 decays like exp(-0.95 r_p^(3/2)), half the first-order k = 2 rate
  1.886, and equal to 2 tau/3 per unit n tau = 0.943 r_p^(3/2) for k = 1 (sec 8). So for e small
  the statement holds with a different amplitude (algebraic times e). This is a second-order effect
  and is not treated.

**Corrected statement (K).** Fix e_in0 in (0,1). There are constants P1, S1 and m = 3/4 such that for
planar coplanar inner Kepler orbits with e_in in [e_in0, 1 - e_in0], a in [1/2, 2], and an outer orbit
that is a near-parabola of semi-latus rectum P with P1 <= P <= C0 (ln S)^(2/3)/K, P <= sqrt S,
the change of the outer energy from one apocentre to the next is

    delta(B) = -(1/rho) A_1(P) (sin(l0 + 2 varpi) + o(1)),     A_1 = gamma a^2 |Y_1(e)| sqrt(pi) n^(5/2)
                                                                    (2/K)^(5/4) (P/2)^(3/4) exp(-n P^(3/2)/(3 sqrt K)),

(prograde case; retrograde: replace |Y_1| by |Y_-1|). The `o(1)` is as P -> infinity, uniform in the
phases. Everything except this `o(1)` is shown or sorried at the small level. The `o(1)` is sec 6.

## 2. What is proved in chemlean (all pass)

1. `decay_rate_on_the_imaginary_axis_is_at_most_two_thirds`: `2/3 - (y - y^3/3) = (1-y)^2 (y+2)/3 >= 0`.
   The decay of the Fourier kernel along the imaginary axis of the parabola parameter is at most 2/3,
   at `y = 1`, which is the singularity. This is why the nearest singularity gives rate 2/3.
2. `exponent_is_P_three_halves_over_three_root_K`: `(2 tau/3)^2 9 K = P^3` when `tau^2 K = 2 r^3`, r = P/2.
   So `exp(-w 2 tau/3) = exp(-w P^(3/2) / (3 sqrt K))`.
3. `prefactor_square_step`, `prefactor_fourth_power_step`, `prefactor_grows_like_P_three_quarters`:
   with `A0 = tau r^-3 (n tau)^(3/2)`, `A0^4 K^5 = 4 n^6 P^3`. So the prefactor is P^(3/4).
4. `outer_kick_is_minus_inner_kick_over_rho`: `rho (B1 - B0) = -(eps1 - eps0) + (Psi1 - Psi0)`.
   A positive kick of B is the binary tightening by `rho delta(B)` (gives sign meaning).
5. `a_sinusoid_with_a_nonzero_coefficient_takes_both_signs`: `a cos + b sin` with `(a,b) != 0` is
   `+c` at `(a,b)/c` and `-c` at `-(a,b)/c`.
6. `kick_beats_binding_and_overshoots_zero`, `threshold_between_kick_and_binding`: the algebra of
   r2-g6b sec 3, 5. If `A m >= |B|`, B < 0 then `B + A m >= 0`.

## 3. The first-order energy change (hand derivation, this file)

Inner relative orbit r(t), Kepler, `eps = |u|^2/2 - 1/r`. Third body at R(t), polar angle Theta(t),
mass m3, `gamma = m3/(m1+m2)`. Quadrupole term of the tide on the inner motion per unit reduced mass
(planar):

    Phi = -gamma r^2 P2(cos psi) / R^3 = -(gamma/4) r^2 R^-3 [1 + 3 cos(2 theta - 2 Theta)],  psi = theta - Theta.

Then `r'' = -r/r^3 - grad Phi` gives `d eps/dt = -u . grad_r Phi = d_t Phi - d Phi/dt`, where `d_t` is
the derivative through R(t), Theta(t) at fixed r. Between two far points the total derivative is
`O(gamma r^2 / R^3)` (W3), so

    delta(eps) = int d_t Phi dt = -(3 gamma/4) Re int r^2 e^(2 i theta) d_t g dt,   g = R^-3 e^(-2 i Theta)

(the `1` term gives `int d_t R^-3 = 0`). Write `r^2 e^(2 i theta) = a^2 e^(2 i varpi) sum_k Y_k e^(i k l)`,
`l = l0 + n t`, with `Y_k = < (r/a)^2 e^(2 i theta) e^(-i k l) >` (varpi = 0 value). Integrating by parts,

    delta(eps) = -(3 gamma/4) a^2 Re sum_k Y_k e^(i k (l0 + 2 varpi/k)) (-i k n) G(k n),    G(w) = int e^(i w t) g dt.

The k = 0 term is 0 (nothing is left: `int d_t(.)` of a function vanishing at both ends). So **delta(eps)
has mean zero over l0 at this order**, which is the source of both signs.

Outer near-parabola, pericentre r_p, direction `sigma = +1` (same sense as the inner motion) or `-1`:
`R = r_p (1 + eta^2)`, `t = tau (eta + eta^3/3)`, `tau^2 = 2 r_p^3/K`, `tan(Theta/2) = sigma eta`. Then
`e^(i Theta) = ((1 + i eta)/(1 - i eta))^sigma` and

    G(w) = tau r_p^-3 J_sigma(w tau),   J_+(x) = int e^(i x (eta + eta^3/3)) (1 + i eta)^(-4) d eta,
                                          J_-(x) = same with (1 - i eta)^(-4).

(`R^-3 e^(-2 i Theta) (1 + eta^2) = r_p^-3 (1 + i eta)^(-2-2 sigma)(1 - i eta)^(-2+2 sigma)`, hand check.)
The correction from an outer orbit that is an ellipse of apocentre S instead of a parabola is
relative O(P/S) (hand, not shown), and P <= C0 (ln S)^(2/3) makes it small.

## 4. The nearest singularity: asymptotics of J

`d t/d eta = tau (1 + eta^2)` vanishes at `eta = +- i`: the saddles of the phase are exactly the
singularities of the integrand (`(1 + i eta)^-4` has its pole at `eta = i`). The phase there is
`i x s(i) = -2x/3` (`s = eta + eta^3/3`, `s(i) = 2i/3`). That is the "contour shift to the nearest
complex singularity" of the lemma, and its distance, 2/3 of the fall time, is item 1 of sec 2.

* **J_+(x), x > 0 (the pole is at the saddle).** With `w = eta - i`: `1 + i eta = i w`, and
  `i x s = -2x/3 - x w^2 + i x w^3/3`. The contour (real eta, below the pole) deforms to the
  steepest-descent line `w` real, passing below `w = 0`. Leading term
  `e^(-2x/3) int_(R - i0) w^-4 e^(-x w^2) dw = e^(-2x/3) x^(3/2) FP int v^-4 e^(-v^2) dv`.
  The residue of `v^-4 e^(-v^2)` at 0 is 0 (no `v^3` term), so there is no half-residue, and the
  value is the Hadamard finite part `2 * (1/2) Gamma(-3/2) = 4 sqrt(pi)/3`. Hence

        J_+(x) = (4 sqrt(pi)/3) x^(3/2) e^(-2x/3) (1 + O(1/x)),   real and positive.

  Float check (mpmath, 40 digits, contour Im eta = 0.9): `J e^(2x/3) x^(-3/2) = 2.13, 2.17, 2.20` at
  x = 20, 30, 40, against 2.363 (deficit about 6.6/x). This is the sorry
  `first_order_integral_asymptotics`; the remainder bound `O(1/x)` is the part to prove.
* **J_+(x), x < 0 (harmonic k < 0, prograde).** The pole is on the other side (`1 + i eta = 0` at
  `eta = i`, the contour closes downward and does not meet it). The saddle gives
  `|J| ~ x^(-1/2) e^(-2|x|/3)` (float: 0.037, 0.030, 0.023, 0.019, 0.017 at x = 5..40, a power -0.44).
  By the symmetry `(sigma, k) -> (-sigma, -k)` the retrograde case is the mirror.

So with prograde motion the harmonic `k = +1` dominates every `k >= 2` by `e^(-2x/3)` and `k = -1`
by a factor `x^2 |Y_1/Y_-1|` (`|Y_-1| <= 0.7` for e <= 0.99, sec 5), large for large x.

## 5. The first-order kick, with constants, and its sign

Keep k = 1 (`x = n tau = n P^(3/2)/(2 sqrt K)`). With G real and positive:

    delta(eps) = -(3 gamma/4) a^2 Y_1 n G(n) Re(-i e^(i alpha)) = -(3 gamma/4) a^2 Y_1 n G(n) sin(alpha),
    alpha = l0 + 2 varpi,    G(n) = tau r_p^-3 J_+(n tau).

`Y_1(e) < 0` on the whole range (float, below), so `delta(eps) = + A_1 sin(alpha)` with

    A_1 = (3 gamma/4) a^2 |Y_1| n tau r_p^-3 (4 sqrt(pi)/3) (n tau)^(3/2) e^(-2 n tau/3)
        = gamma a^2 |Y_1| sqrt(pi) n^(5/2) (2/K)^(5/4) (P/2)^(3/4) exp(-n P^(3/2)/(3 sqrt K)).

(Hand algebra: `tau^(5/2) r_p^-3 = (2/K)^(5/4) r_p^(3/4)`; this is `prefactor_grows_like_P_three_quarters`
in sec 2.) By item 4 of sec 2, `delta(B) = -delta(eps)/rho`, so `delta(B) = -(A_1/rho) sin(alpha)`.

* The sign of `f = -sin(alpha)`: `a_sinusoid_with_a_nonzero_coefficient_takes_both_signs` gives `f > 0` at
  `alpha = -pi/2` and `f < 0` at `alpha = pi/2`. So "f takes both signs, f(phi*) > 0" holds **for the
  first-order formula, for every e with Y_1 != 0**.
* The size: `A_1 >= exp(-c1 P^(3/2)) P^(-m)` and `<= exp(-c2 P^(3/2)) P^m` with m = 3/4 (and any m > 3/4
  absorbs the constants `gamma a^2 |Y_1| sqrt(pi) ...`), c1, c2 as in W4. Shown **given** Y_1(e0..1-e0) is
  bounded away from 0 and infinity: `Y_1` is continuous in e on [e0, 1-e0], so it only needs `Y_1 != 0`.
* `Y_1(e)`: float quadrature of `< (r/a)^2 e^(2 i theta) e^(-i l) >` (N = 20000):

        e     0.05    0.1    0.3    0.5    0.7    0.9    0.99
        Y_1  -0.150  -0.298 -0.856 -1.295 -1.529 -1.416 -1.062
        Y_-1 -4e-5  -3e-4  -8e-3  -0.041 -0.129 -0.367 -0.697

  `Y_1 ~ -3e/2` for small e. Imaginary parts are zero to 1e-16 (varpi = 0 gives real coefficients).
  `Y_1 != 0` on (0,1) is the sorry `first_hansen_coefficient_is_nonzero`; the table is evidence only.
* The inner phase: `alpha = l0 + 2 varpi`. Rotating the inner orbit by an angle psi rigidly changes
  `alpha` by `2 psi`, so over psi in [0, pi] the kick runs through all values of `A_1 sin` once.

## 6. What is open: the remainder (the heart of the lemma)

The formula above is the first term of an expansion in two small things, `r/R ~ 1/P` (algebraic) and
`e^(-2x/3)` (exponentially small). The lemma asks for the *last* with relative error `o(1)`. Every
term of the algebraic expansion is larger than the answer. What is needed, precisely:

**Remainder (Rem).** Let `delta(eps)` be the true change of the osculating inner energy of the real
planar three-body flow from the apocentre at `R = S` (inbound) to the next apocentre, with the
inner orbit of elements `(a, e, l0, varpi)` as above, e in [e0, 1 - e0], and the outer orbit of semi-latus
rectum P in [P1, (c-dependent bound)]. Then `|delta(eps) - A_1 sin(alpha)| <= o(1) A_1`, `o(1) -> 0` as
`P -> infinity`, uniformly in `(a, e, l0, varpi)` and in `S >= P^2`.

What would prove it, and why it is not here:

1. A complex-time picture. The real flow has two kinds of complex-time singularities: the outer one
   at `eta = +- i` (distance of order P^(3/2) from the real axis, in the inner clock) and the inner
   binary-collision ones, at distance of order 1 (my guess from the Kepler orbit, not checked here).
   The inner ones are not small compared with `P^(3/2)`, so a plain "shift the contour to the nearest
   singularity of the true flow" gives rate O(1), not 2/3 of P^(3/2). The exponent of the lemma is
   obtained only after an averaging (normal-form) step that removes the inner angle up to an
   exponentially small remainder; the outer singularity then sets the rate. That normal-form step
   with exponentially small remainder is a Neishtadt-type theorem. It gives an **upper** bound
   `exp(-c P^(3/2))`, with a smaller c, and no lower bound on the kick. This paragraph is a
   judgement of the difficulty, not a theorem.
2. A lower bound needs the first term to be larger than the remainder, i.e. a remainder with the
   *same* exponent and a smaller prefactor: this is the (open) problem of exponentially small splitting
   with the *exact* exponent (Lazutkin, Gelfreich, Treschev for model maps). I know of no proof for the
   planar Kepler-pair problem. Heggie and Roy-Haddow are asked to supply it by the lemma; they are not
   read, and they are physics-level (an asymptotic series with a first term), not a remainder theorem
   with a constant. If their result is such a theorem, it settles (Rem). **I do not claim it is.**
3. The sorry `real_orbit_follows_the_first_order_formula_to_relative_error_o_one` is exactly (Rem).

Consequence for k9-uc: the all-time bound `R <= S^c` is **not proved false** by this leaf. What is
shown is: (a) the mechanism is correct at first order and has both signs; (b) the kick beats the
binding `rho |B| ~ rho K/S` exactly when `A_1(P) >= rho K / S`, i.e. when
`n P^(3/2)/(3 sqrt K) <= ln S - ln(P^(3/4) gamma a^2 |Y_1| ... / (rho K))`. In that sub-range, **if (Rem)
holds**, by the intermediate value theorem in the rotation angle of the inner orbit, some launches give
`B' in (-S^(-c'), 0)` and the third body then reaches `R >= S^c'` for any chosen c', and the conclusion
of r2-g6b sec 5 follows. Without (Rem), only the *upper* bound on the kick is a theorem (and even it is
Neishtadt-type, not shown here).

## 7. The four sorries (`--sorries`)

1. `first_order_integral_asymptotics`: `J_+(x) = (4 sqrt(pi)/3) x^(3/2) e^(-2x/3) (1 + O(1/x))`. Small,
   provable by steepest descent with an explicit remainder; not done here.
2. `first_hansen_coefficient_is_nonzero`: `Y_1(e) < 0` on (0,1). Small, Bessel-series in e.
3. `real_orbit_follows_the_first_order_formula_to_relative_error_o_one`: (Rem). **Open.**
4. `tide_terms_are_removed_by_measuring_at_apocentres`: W3. Small, follows from the fall-tracking
   bootstrap of r2-g6b (its own sorry).

These are not hidden under other steps. `general_theorem.chem.py` is untouched; I did not run
`--sorries` on it, since no file but this pair was changed.

## 8. Float evidence (a guess, not a proof)

Restricted planar problem, my own script (scipy DOP853, rtol 1e-13, atol 1e-15, not kept in the repo):
inner test particle on a Kepler orbit of semi-major axis 1 around mass 1 (n = 1), third body of mass
gamma = 0.01 (K = 1.01) on an exact parabola of pericentre r_p, prograde, started and stopped at
R = 300. The inner relation `r'' = -r/r^3 + gamma [(X - r)/|X - r|^3 - X/|X|^3]` is the full
(not quadrupole) one. `delta(eps)` over 8 values of the inner periapsis angle psi0 (so alpha takes 8
values, two full turns of alpha).

* Circular inner orbit, prograde, amplitude (max |delta eps|):
  r_p = 3: 6.9e-5 (first-order k = 2 formula: 2.8e-5); r_p = 4: 3.0e-6 (1.8e-7); r_p = 5: 1.3e-7 (5.6e-10).
  The real kick decays at 0.95 per unit r_p^(3/2), the first-order k = 2 formula at 1.886 and the k = 1
  rate would be 0.943. So the real kick for a circular pair is the k = 1 mechanism through the induced
  eccentricity (W5), and the first-order formula is not it. Retrograde, r_p = 3: 3.2e-6 against a
  first-order 6e-9.
* Eccentric inner orbit e = 0.5, prograde, first-order k = 1 formula `A_1` (with the exact J, not the
  asymptote) against the largest |delta eps| over 8 phases:

        r_p    4         5         6
        P      8         10        12
        A_1    7.3e-5    4.5e-6    1.9e-7
        real   1.5e-4    7.1e-6    5.4e-7

  Ratio real/formula: 2.0, 1.6, 2.8. The 8 values do not follow a clean sinusoid (the octupole and
  higher multipoles are not small at r/R = 0.2 to 0.4, and 8 samples at two turns of alpha see only
  some harmonics). Both signs occur in every run. The decay between r_p = 4 and 6 is close to the
  formula: ln(1.5e-4/5.4e-7) = 5.6, the formula 5.9.

So at P = 10, 12 and e = 0.5 the formula is right to a factor below 3, both signs occur, and the rate
`n/(3 sqrt K)` is right within the scatter. That is far from a proof of (Rem), and the range is a
tiny stretch of P (8 to 12). The float runs use gamma = 0.01 and one inner a, no variation.
