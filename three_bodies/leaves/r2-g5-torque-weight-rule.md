# r2-g5-torque-weight-rule

Status: **proved-conditional**. The weight rule is shown, with four
corrections to the statement as posed (section 1). Three joins are
`sorry` in the program. Each is a statement read from note 183, not
derived here.

Program: [r2-g5-torque-weight-rule.chem.py](r2-g5-torque-weight-rule.chem.py).
`uv run chemlean` on it says "not finished (21 theorems; resting 3 on
sorry, 6 on assumptions)". The 6 are the `given(...)` positivity side
conditions. `--sorries` lists J1, J2, J3 below and nothing else.

## Sources, and what was read

- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read.**
  The torque `dH/dt = d_theta <Psi>/rho`, the rate (3), the rows (2),
  the three means of section 4 are taken from it.
- [h24 slow-row correction terms](h24-slow-row-correction-terms.md).
  **Read.** Join 1 of that leaf ("torque rule") is what is derived here.
- Hamilton's equations in polar coordinates, and Legendre's expansion of
  the potential of a mass pair. **Textbook, not looked up.**
- Note 95 (units, the factor `rho`, the order of the two inner bodies)
  and note 105 (mass factors). **Not re-read.** The mass factors are
  re-derived in the program from the offsets, so nothing rests on 105.
- No outside paper is used.

## Joins made by reading (no program checks them)

- **J1.** The torque on the averaged Hamiltonian (1) of note 183
  section 1 stands for the true torque, to relative `p^4`. That is the
  canonical change of section 1. Not re-derived.
- **J2.** The angular rate is `dtheta/dt = H(1-Omega)/R^2` in the frame,
  with `Omega` of note 183 section 2. Not re-derived. The factor is the
  same for all n. So it cannot change a weight. Its variation inside a
  circuit makes term (4), which is not part of this leaf.
- **J3.** The inner mean `U_n` is analytic in the eccentricity vector `b`
  near 0. The program checks the parity for `n <= 10` along the
  pericentre line only (section 5). Analyticity itself is by hand.
- **J4 (hand, shown in prose below).** The tail `n >= 5` is `O(p^6)`
  relative. The bound uses `|q|/R = O(p^2)` and `|P_n'| <= n(n+1)/2`.
- **J6 (round 2 adversarial check: normalisation of Psi).** The mass
  factors here are `c_n` with `c_2 = nu`. Note 183 treats the mass
  factors as `c_n/nu` (`1, kappa, alpha^3+beta^3 = 1-3nu`, "after
  removing gamma") and has `dC/dtheta = -2 a0 p^3 W x y` with no `nu`.
  So the `Psi` of note 183 is `nu^-1` times the `Psi` written here, or
  the units absorb it. Which one was **not** checked against note 95.
  The constant `nu` is common to all n, so the weights and `Lambda`
  are unaffected. But the "term for term" match with (3) in section 3
  holds only up to this common constant `nu`.
- **J5 (carried over from h24).** Freezing the entries `X, Y1, u` inside
  one circuit costs a relative `O(p)`. Not touched here.

## 1. The statement, and what is wrong with the wording

Claim as posed: the n-th multipole adds to `dC/dtheta` the amount
`-(1 + C/(rho H)) dH/dtheta`, which is `const_n Q^-(n-1) W^(n-1) d_theta Phi_n`.

The claim is **true in substance** and the weights are exactly those of
note 183 section 4. Four points of the wording need correction.

1. **A factor `rho` is missing.** The exact identity (section 3) is
   `dC = -(rho + C/H) dH`, so
   `dC/dtheta = -rho (1 + C/(rho H)) dH/dtheta`. The `rho` cancels the
   `1/rho` in the torque. The right form is in (6) below. This is a
   constant, so no weight changes.
2. **Sign of `Psi`.** `Psi = Sum gamma c_n a^n U_n / R^(n+1)` is
   **minus** the potential energy (note 183: `E = ... - <Psi>`). With
   that `Psi`, the torque is `dH/dt = +d_theta Psi / rho`, as in note
   183, not `-d_theta Psi`. Physical check: the inner ring attracts, so
   `V = -Psi` is lowest in the inner plane (`y^2` largest), the torque
   `-d_theta V = d_theta Psi` pushes `theta` towards `pi/2`, and the
   rate (3) has `-2 x y W` after `dC = -(...) dH`. The sign is common
   to all n, but it fixes the sign of `Lambda`, so it is worth stating.
3. **The Q-power in (a).** The exponent `-(n-1)/2` is not right. The
   n-th term carries `Q^-(n-1)` and the common `1/H`. With `p^2 Q =
   1 + O(p^2)` this is `p^(2(n-1)) (p^2 Q)^-(n-1)` times a factor
   common to all n. Absolutely, with `1/H = Q^-1/2 K^-1/2`, it is
   `(p^2 Q)^-(n - 1/2)`. Either way it is `1 + O(p^2)`, so the
   conclusion of (a) holds.
4. **Orientation of `w`.** With the offsets of the program (mass `beta`
   at `-alpha q`, mass `alpha` at `+beta q`, so `q = r_alpha - r_beta`)
   one gets `kappa = c_3/c_2 = -(alpha - beta)` and `w = 5 kappa/4`.
   Note 183 writes `w = 5 delta/4` with `delta = alpha - beta`. These
   differ in sign. The reason is the orientation of `q`, and so of the
   pericentre vector `b`: swapping the labels flips `delta` and `b`
   together. `w b` is unchanged. The weights `(1, w^2, 1-3 nu)` and
   `Lambda` involve only `w^2` and the product `w z`, so they do not
   depend on it. The sign of the printed `w` in note 183 was **not**
   checked against note 95. This is the same open point as join 3 of h24.

The statement, corrected, is **Theorem** in section 2.

## 2. The theorem

Notation as in note 183. `Psi = Sum_n gamma c_n a^n U_n(N, b)/R^(n+1)` with
`U_n = <q^n P_n(q.N/|q|)>/a^n`, the mean over the inner orbit with time
weight `r dE`. `Phi_n = (4/3) U_n`, so the circular quadrupole gives
`y^2` (up to a constant). `c_n = beta alpha^n (-1)^n + alpha beta^n`.

**Theorem (given J1, J2, J3).** Along a circuit, with `R = Q/W`,

    dC/dtheta = -(1 + C/(rho H)) / (H (1-Omega)) * (3 gamma/4)
                * Sum_n c_n a^n Q^-(n-1) W^(n-1) d_theta Phi_n(x, y; b)      (6)

where `d_theta` differentiates `x, y` only (`x' = -y`, `y' = x`) and
holds `R`, `W`, the frame and the inner ellipse fixed. The prefactor
`(1+C/(rho H))/(H(1-Omega))` does not depend on n. Moreover:

- (a) `Q^-(n-1) = p^(2(n-1)) (p^2 Q)^-(n-1)` and `p^2 Q = 1 + O(p^2)`.
  Also `a^n = 1 + O(p^2)`. So replacing these by one changes each of the
  three terms of relative order `p^4` by a relative `O(p^2)`.
- (b) The n = 3 term uses `b.N = p^2 (u2 y - c u1 x)`. The derivative
  `d_theta` acts on `x` and `y` of `N`. On the graph `u1 = 0` it is
  `p^2 u2 y`, and in general the extra part is `O(c) = O(p)` smaller.
- (c) No term comes from `d_theta` acting on `R` through `W`.
- (d) Of all pairs (n, k), `k` the power of `e = |b|`, only
  `(2,2), (3,1), (4,0)` reach relative order `p^4` besides the
  quadrupole circle term. These three are exactly the terms of note 183
  section 4, with weights
  `W, W^2, W^3` and coefficients `1, w, 1-3 nu` as in section 4 of that
  note (`m2, m3, m4`).

## 3. Proof of (6)

**Step 1: the torque (J1).** In Hamilton form, `theta` and `H` are a
canonical pair, and `R, p_R` another. For the averaged Hamiltonian (1),
Hamilton's equation for `H` is `dH/dt = -dE/dtheta` in the scale of
note 183, which is `d_theta <Psi> / rho` at fixed `R, p_R, H` and fixed
inner variables. That is note 183's rule. This step is J1. The one thing
shown here is what "fixed" means:

- `theta` is the angle about `m` from the frame vector `f`. The outer
  position is in the plane `perp m` exactly (`m = h/H`), so `d_theta`
  rotates `N` about `m` and keeps `R`.
- The frame `(f, g, m)` is built from `k` and `h`, never from `theta`.
  The inertial angle and the frame angle differ by the frame angle
  `phi_f`, which does not depend on `theta`. So `d/dtheta_inertial =
  d/dtheta_frame` at fixed other variables.
- The inner ellipse is fixed in space, hence fixed in the frame.

That gives (c): in Hamilton's equations `R` is its own coordinate, and
the partial derivative in `theta` leaves it alone. `W = Q/R` is a
function of `R` and `H`, and `H` is held fixed too. No `d_theta W` term.
(W appears in the final formula only as the number `Q/R` at the moment
of evaluation.)

**Step 2: the rate (J2).** `dtheta/dt = H(1-Omega)/R^2`. So
`dH/dtheta = (d_theta Psi/rho) R^2/(H(1-Omega))`.

**Step 3: C from H, exactly.** At fixed `L` and fixed `|s|`-data,
`C = N0/(2 rho H) - rho H/2` with `N0 = |L|^2 - 1`. Then
`dC/dH = -N0/(2 rho H^2) - rho/2 = -(rho + C/H)`. This is an identity,
not an approximation. The program checks it
(`C_changes_with_H_at_fixed_L_by_minus_rho_plus_C_over_H`). Hence
`dC/dtheta = -rho(1 + C/(rho H)) dH/dtheta`. With step 2 the `rho`
cancels. The program checks the algebra
(`the_C_factor_is_the_same_for_every_multipole_and_rho_cancels`).

**Step 4: the radial power.** `Psi` is `Sum_n gamma c_n a^n U_n R^-(n+1)`
with `R` fixed under `d_theta`. So the n-th term of `d_theta Psi` is
`gamma c_n a^n R^-(n+1) d_theta U_n`. Multiply by `R^2`: `R^(1-n)
= (W/Q)^(n-1)`. This is the weight `W^(n-1)`, and `Q^-(n-1)`. The
program checks `R^2 R^-(n+1) = (W/Q)^(n-1)` for `n = 2..7` and the ratio
to the quadrupole `(c_n/c_2)(a W/Q)^(n-2)` for `n = 3, 4`.

**Check against (3).** For `n = 2`: `R^(-1) = W/Q`, and with
`1/H = K^(-1/2) Q^(-1/2)` the product is `W Q^(-3/2) K^(-1/2)`. This is
the `W (p^2 Q)^(-3/2)` of (3). The factor `l^2` of (3) is the tilt of
the circular quadrupole: the mean of `(3(q.N)^2-1)/2` over a circle
normal to `k` is `3(1 - l^2 x^2)/4 - 1/2`. Times `4/3`, minus the
constant, it is `-l^2 x^2` and its derivative is `2 l^2 x y`
(program: `the_tilted_circular_quadrupole_...`). So (3) is (6) with
`n = 2`, term for term in the angle, `W`, `l^2`, `(1+C/(rho H))/(1-Omega)`
and `a^2`, up to one constant factor `nu` common to all n (join J6; the
program does not check this constant).
(The sign: `-2 x y W` in (3) is `-W d_theta(y^2)`.) This closes the
claim that the normalisation constant is the same: `const_n` is
`(3 gamma/4) c_n a^n` times the common factor, nothing else.

## 4. The normalisations `Phi_n` and the coefficients `1, w, 1-3 nu`

The mass factors (program, exact in `alpha`, `beta = 1-alpha`):
`c_2 = nu`, `c_3 = -nu (alpha - beta)`, `c_4 = nu (1 - 3 nu)`. So
`c_3/c_2 = kappa = -(alpha-beta)` and `c_4/c_2 = 1 - 3 nu`.

The Kepler means (program, exact polynomials in `e` and `y`, with
`q.N = y(cos E - e)` and `r = 1 - e cos E`):

    U_2 = 3y^2/4 - 1/2 + e^2 (3 y^2 - 3/4)
    U_3 = (15/4) e y - (75/16) e y^3 + O(e^3)
    U_4 = 3/8 - 15 y^2/8 + 105 y^4/64 + O(e^2)

With `y^2 = 1 - x^2` and multiplying by `4/3`:

    Phi_2 = y^2 - 2/3 + e^2 (4 y^2 - 1)      [= y^2 + e^2 (x^2 + 5 y^2) + const]
    Phi_3 = (5/4)(5 x^2 - 1) e y             [times kappa gives w (5x^2-1) e y]
    Phi_4 = P4(x)/2                           [times (1-3 nu)]

Checked by the program (`the_normalised_angle_parts_...`). Constants
drop out of `d_theta`. With `e = p^2 z`, the three potentials are the
`phi2, phi3, phi4` of the means in note 183 section 4, and
`the_three_circle_means_with_these_weights_...` recomputes
`m2 = 0`, `m3 = w^2 X Y/32`, `m4 = 15(1-3 nu) X Y/32`.

**General tilt.** The same symmetry argument (the orbit is a plane
curve normal to `k`, so `U_n` depends on `N` only through `k.N = l x`
and `N_perp = N - (k.N) k`, `|N_perp|^2 = 1 - l^2 x^2`) gives, linear in
`b`, `U_3 = (15/16)(5 l^2 x^2 - 1)(b.N)`. At `c = 0` this is the
formula above. The `e^2` part is
`-(3/4)(1 + |N_perp|^2)|b|^2 + (15/4)(b.N)^2`, again fitted to the two
exact cases (b along g, b along m). This is a symmetry argument, not a
program check. The tilt changes `Phi_3, Phi_4` by `l^2 = 1 - c^2 =
1 - O(p^2)` and `b.N` by `-c u1 x`. So the tilt costs a relative `O(p)`
(on the graph, `O(p^2)`), which is inside join J5.

**Consistency with the fast row.** The same `Phi_2, Phi_3` and the time
weight `R^2 R^-(n+1) = W^(n-1)/Q^(n-1)` give the circuit-mean potential
`U(u2) = u2^2 mean[W(4y^2-1)] + w u2 mean[W^2 (5x^2-1) y] = u2^2 + w Y u2/4`.
Its stationary point is `z = -w Y/8`, the graph of note 183 section 4,
and `D0 u1 = dU/du2 = 2 u2 + w Y/4` is the first row of (2). So the same
`w` stands in the rows (2) and in the torque terms. The program checks
it. The two weights differ in kind: the rows use `mean[W^(n-1) Phi_n]`,
the torque uses `mean[W^(n-1) d_theta Phi_n]`.

## 5. Order count (point (d), also (a))

The n-th term has `Q^-(n-1) = O(p^(2(n-1)))`, and `U_n = O(e^k)`,
`e = O(p^2)`. So the pair `(n,k)` has absolute order `2(n-1) + 2k`. The
quadrupole circle term `(2,0)` has order 2 and sets the scale. Relative
order `p^4` is absolute order 6.

**Parity.** Rotate the inner orbit by `pi` in its plane (normal to
`k`). This sends `q -> -q`, `b -> -b`, keeps the time weight and `a`.
So `U_n(N, -b) = (-1)^n U_n(N, b)`. Hence:

- odd `n` has no `e^0` term (the circle part is zero, as `P_n(0) = 0`);
- `n = 2` has no `e^1` term.

The program checks the parity of the exact Kepler means for `n = 2..10`
(via the Legendre recurrence on polynomials in `(e, y, cos E)`). That
is a check, along the pericentre line, of an argument that holds for
any `n`. The step from there to analyticity in the vector `b` is J3.

Without parity, `(2,1)` (order 4, relative `p^2`) and `(3,0)` (order 4)
would enter, and the lemma would fail. The program shows this too
(`without_parity_...`). With parity, the pairs of absolute order at most
6, other than `(2,0)`, are exactly `(2,2), (3,1), (4,0)`
(`only_three_pairs_reach_...`). For `n >= 5`, `2(n-1) >= 8`
(`every_multipole_from_five_on_...`, proved for all `n` by `given`).

**Tail (J4).** Let `epsilon = max |q|/R <= 2 W/Q = O(p^2)`, since the
band has `|A| < 1`, so `W` lies in a compact interval of `(0, 2)`. At
fixed `R`, `|d_theta (q^n P_n(mu))| <= |q|^n |P_n'| |d_theta mu|
<= |q|^n n(n+1)/2`, with `mu = q.N/|q|`, `|d_theta mu| <= 1`. So the
sum over `n >= 5` of the torque terms, at fixed `R`, is bounded in the
scale of (6) by `Sum_(n>=5) nu n^2 epsilon^(n-2)`, since the n-th term
has `R^(1-n)` against `R^-1` for the quadrupole. This is `O(epsilon^3) =
O(p^6)` relative to the quadrupole scale, below the retained `p^4`.
This is a hand bound, and uses only
`|c_n| <= nu`, which holds because `|beta alpha^n(-1)^n + alpha beta^n|
<= alpha beta (alpha^(n-1) + beta^(n-1)) <= nu`.

**Part (a).** `p^2 Q = 1 - p^2 (1 + 2 rho H C)/(rho^2 K)` exactly
(program: `p_squared_Q_is_one_plus_order_p_squared`). With `C = O(p)`,
`H = O(1/p)` the bracket is `O(1)` and `p^2 Q = 1 + O(p^2)`. Then
`(p^2 Q)^-m = 1 + O(p^2)` for each `m`, and `a^n = I^(2n) = 1 + O(p^2)`.
Each of the three retained terms has the factor
`p^6 (p^2 Q)^-(n-1) a^n`, so factoring out the common `p^6` changes it
by relative `O(p^2)`, i.e. the `p^4` terms by `O(p^6)`. This is the
claim (a), with the exponent corrected as in section 1.

**What does not change.** The prefactor's variation inside a circuit
(through `H`, `C`, `l`, `Omega`, and `W` through `X, Y1`) multiplies the
quadrupole circle term, whose frozen mean is zero. That is where
note 183 (4) comes from. For `n = 3, 4` and the `e^2` part the same
variation is a further `p^4` smaller, so it is below the retained order.
(Shown here only by counting. It is the content of J5, and of the
completeness `sorry` of h24, not of this leaf.)

## 6. What this leaf closes, and what stays open

Closed (given J1 to J3): join 1 of h24 ("torque rule"). Each of the
three retained circle means has the form
`mean[-W^(n-1) d_theta Phi_n]` with the stated `Phi_n` and coefficient,
the Q-powers and `a`-powers are `1 + O(p^2)` after the common factor,
`d_theta` acts on `x, y` only, and no `d_theta W` term exists. The claim
that no *other* relative `p^4` term exists is the other join of h24
(completeness), reduced here for the multipole sum: only `(2,2), (3,1),
(4,0)` survive, given parity. The remaining parts of that completeness
join (the prefactor variation and the normal-form remainder) are as
before.

Still open: J1 and J2 (read from note 183, not re-derived); J3
(analyticity in `b`); the sign of `w` against note 95 (does not change
`Lambda`); freezing of entries (J5, `O(p)`).
