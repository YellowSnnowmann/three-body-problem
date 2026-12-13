# R2-G1. The displacement b~ - b of H21, against R1 of h22

Lemma `r2-g1-h22-r1-displacement-vs-statement`. It serves G1-H21 of
[Leaf B](../../LEAF_B.md). Program:
[`r2-g1-h22-r1-displacement-vs-statement.chem.py`](r2-g1-h22-r1-displacement-vs-statement.chem.py).

**Verdict: proved-conditional, and R1 is corrected.** The size p^6 in R1 is
right, and it is sharp. But three things in the statement are off or unclear.

1. The `v` in `O(p^6 v^3)` is the outer ratio `P/R` (note 101 calls it `v`,
   note 98 calls it `w`). It is **not** the chart variable `v` of note 184.
   In the H21 chart `P/R = 1/|Y'|`, which is bounded (it is at most 2).
   So there is no `v`-dependence. The honest size is `p^6`.
2. The displacement is **O(1) at b = 0**, not O(|b|). The leading term is an
   explicit trigonometric polynomial of degree **3** (odd harmonics 1 and 3
   of the mean longitude), not degree 2. It is quadratic in the outer unit
   vector. Its size can never vanish (section 3).
3. The rate claim is right per unit physical time, with the right power
   `p^12`. It is **per revolution** and in the variable `u = b/p^2` that the
   size changes: it is `p^4` (section 5). The coordinate change itself costs
   `O(p)` in the section map of the *original* `u` (section 6). That is
   already inside the `O(p)` of (2) in note 183, and it telescopes.

## Sources, and joins by reading

Read in full or in the part named:

- `h22-inner-averaged-rates` section 7 (R1) and its conventions. Read.
- `h21-equivariant-normal-form` sections 1 to 4. Read. The scheme, the weights
  and the counts are taken from it. Its Cauchy estimates are its own
  `sorry` and nothing here proves them.
- Note 101 section 3 and its statement (1) to (3). Read for the definition of
  `v = P/R`, of `G = Lb` and of `b~ = b - IG + I(L1 I G)`.
- Note 98 section 2. Read the part that defines `w = P/R`, `v = V/p`, `L = L0 + L1 + L2`
  and the zero-mean primitive `I`. Not read beyond that.
- Note 183 section 2 (frame, `u`, `D0`). Read. Note 184 sections 2 and 3
  (the chart `z = (u1, u2, phi, v)`). Read.
- No outside paper.

Joins that no program checks.

- **J1.** `{b, chi(Z)} = chi({b, Z})`. This holds since `b` is invariant under the
  Kepler circle action, which is a symplectic flow: for an invariant `b`
  and any `Z`, `{b, Z o g_s} = {b, Z} o g_s`. Then `chi` is an average over
  `s` of `Z o g_s` with a weight, so it commutes with `{b, .}`. Next,
  `{b, -Psi}` is the physical rate of `b` under the tide. It is the Gauss
  form `2 (u.F) q - (q.F) u - (q.u) F` with `F = grad Psi`. This is
  computed from `b = q u^2 - u (q.u) - q/r` by differentiating in `u`: `b` depends
  on `u` only through `u`, and `q-dot = u` is not changed by the tide.
- **J2.** The sign of `Phi` (do we move by `+{b, G}` or `-{b, G}`?). It flips the
  sign of `f` and nothing else.
- **J3.** The mean motion is 1 and the semi-major axis is 1. In truth they are
  `1 + O(p^2)`. This is a relative error `O(p^2)` in `f`. Not shown.
- **J4.** The remainders (Lie series, the weight 12 mean `D`, `R`) are the
  `sorry` of H21. One `sorry` here, named
  `the_remainders_of_the_displacement_and_of_the_rate_are_not_shown`.
- **J5.** `P/R = (P/Q)(1 + A.N)` with `P/Q = 1 + O(p)` and `|A|^2 = 1 + O(p^6 ...)`
  (note 101 section 3 and note 98, quoted, not re-derived). So `P/R <= 2 + O(p)`,
  not exactly 2. Only boundedness is used, so "at most 2" below means "at most 3".
- **J6.** The tide is `Psi = gamma q^2 P2/R^3 + gamma delta q^3 P3/R^4 + ...`
  (h22 section 3, read, itself from note 95). The units are those of note 95.

## 1. The weights, and what `v^3` means

`R = P/(P/R)` and `P = p^-2`. So

    R^-3 = p^6 (P/R)^3,        R^-4 = p^8 (P/R)^4.

The quadrupole has weight 6, the octupole weight 8, the hexadecapole 10.
(H21 says "weight at least 6" for all of `Psi`.) There is no weight 7
term in `Psi`. The scaled outer position is `Y' = p^2 Y`, so
`R = |Y'|/p^2` and `P/R = 1/|Y'|`. On the outer orbit,
`R = P/(1 + A.N)`, so `P/R <= 2` for a bound outer orbit.

Hence on the H21 tube the factors `(P/R)^3` and `(P/R)^4` are bounded
functions of `Y'`. Note 101's `O(p^6 v^3)` is just `O(p^6)` in the chart,
and it is true in the unscaled variables too. The chart `v` of note 184
(the fourth coordinate of the section, `v = (C - sigma p)/p^2`) does not enter
at all: the tide depends only on the inner variables, on `N` and on `R`, and
`b` depends only on inner variables.

## 2. What is computed

The inner orbit is Kepler with `a = 1` and mean motion 1. Write `z = x + i y`
for the plane coordinate (axes `e1 = i`, `e2 = -g`, so that `k = e1 x e2` and the
motion is positive), `T = e^{i lam}` with `lam` the mean longitude, and
`beta = b_x + i b_y`. To the first order in `beta`, from `E = M + e sin M`:

    z = T + (1/2) T^2 conj(beta) - (3/2) beta,       1/r = 1 + (1/2)(beta/T + T conj(beta)).

The theorem `the_orbit_to_first_order_in_b_is_kepler_with_eccentricity_vector_beta`
checks `z'' = -z/r^3`, and that the vector `q u^2 - u (q.u) - q/r` is `beta`,
both to the first order in `beta`, with exact fractions.

The rate `g` of `b` under a tide with force `F` is the Gauss form of J1. Under
the quadrupole, per unit `gamma (P/R)^3 p^6`, with `nu = nx + i ny` the in-plane
part of the outer unit vector `N` and `nz = N.k`, at `b = 0`:

    g0 = -(9i/4) nu^2 T^-1 + (i/2)(3 nz^2 - 1) T + (3i/4) conj(nu)^2 T^3.

It has **zero mean**. The mean of the rate is linear in `b` and vanishes at
`b = 0` (checked, and the b-linear mean is the h22 matrix, checked after the
change of frame `n1 = nx`, `n3 = -ny`, `n2 = nz`, `b_i = b_x`, `b_g = -b_y`.
That check is theorem `the_quadrupole_mean_rate_at_first_order_in_b_is_the_h22_matrix`.
It also checks the third row, `b_k'`).

The displacement is the zero-mean primitive in time (J1, J2). With `dT/dt = i T`:

    f0 = (9/4) nu^2 T^-1 + ((3 nz^2 - 1)/2) T + (1/4) conj(nu)^2 T^3.

The program checks that the primitive of `g0` is exactly this
(theorem `..._is_a_nonzero_trigonometric_polynomial_of_degree_three`).

**So, at leading order,**

    b~ - b = p^6 gamma (P/R)^3 f0(lam, N)  +  O(p^8)       (in the plane, complex form),

where `b~ = b o Phi` up to the sign of J2, with `N` the outer unit vector
and `lam` the inner mean longitude. The `O(p^8)` has three parts, each
sized and each computed or named:

- the b-linear part of the quadrupole, `f1`, of size `p^6 |b| = p^8`. The
  program shows it is nonzero and homogeneous of degree one in `b`.
- the octupole, `p^8 gamma delta (P/R)^4 f0^(8)`, computed at `b = 0`. Its
  harmonics are `-2, 2, 4`, it is nonzero. Its mean rate is the h22 octupole
  vector (checked).
- the hexadecapole `p^10`, and the relative `O(p^2)` of J3. Not computed.

The third component, along `k`, is `O(|b|)`. At `b = 0` the tide on a planar
circular orbit has no `k` component of `b`. This is the one sense
in which the oscillation of `b` is small: only the **tilt**. Its in-plane
part is **not** small. The statement "the oscillatory part is O(1), not
O(|b|)" of the task is correct for the in-plane `b`.

## 3. The bound is sharp, and cannot be improved

The mean of `|f0|^2` over the longitude is, with `s = nx^2 + ny^2`,

    (59/8) s^2 - 3 s + 1  =  (59/8)(s - 12/59)^2 + 41/59  >= 41/59

(the program checks the polynomial identity; the completion of the square is
elementary). So the root mean square of `f0` is at least `sqrt(41/59) ~ 0.83`
for every `N`. The oscillation never vanishes. For `N = k` (the outer body
over the pole of the inner orbit) `f0 = T` and `|f0| = 1`. The sup bound
`|f0| <= 9/4 + 1 + 1/4 = 7/2` follows from `|nu| <= 1`, `|nz| <= 1`.
Together:

    (41/59)^(1/2) <= rms |f0| <= sup |f0| <= 7/2.

So `|b~ - b| = Theta(p^6 gamma (P/R)^3)` at `b = 0`. There is no `|b|`, and
no `v`, to be gained. The exponent 6 of R1 is right and cannot be raised.

**Float check (a guess, not a proof).** I integrated the real inner orbit with the force
`eps (3 (q.N) N - q)`, `eps = 1e-5`, `N = (0.3, 0.5, 0.2)/|.|`, from a circle,
60 time units. The oscillation of `b` has amplitude 3.7e-5. Subtracting
`eps f0(lam(t))` leaves a drift of 4.8e-8 over the 60 units, which is the size of
`eps |b| t` (the mean rate) and not of an oscillation. For the octupole
(`F` as in the program, `eps = 1e-5`) the same with a linear trend removed
leaves 4e-8 on an oscillation of 1.4e-5. The runs were not kept in the repository.

## 4. Which order, then, for `b~` in H21

`Phi` is the composite of time-one maps of `G_6, G_9, ...` The later generators
have weight at least 9, since they come from `{rho B, G_6}`.
So `b o Phi - b = {b, G_6} + O(p^9)`, where `G_6` carries the whole `Psi - <Psi>`. In `{b, G_6}`
only the inner bracket acts, since `b` has no outer dependence. With J1 this is
`+- I(g - <g>)`, i.e. section 2. The second Lie term `1/2 {{b, G_6}, G_6}`
has size `p^12`. This is a hand estimate (the `sorry`).

This is also the statement of note 101 section 3: `b~ = b - I G + I(L1 I G)`
with `G = L b`. The two corrections there are `I G` (this lemma) and
`I(L1 I G)`. The second is `p^3` smaller since `L1` is the outer Kepler
field of size `p^3`. In H21 it is the weight 9 generator `G_9`. So the
two schemes agree in the order counts, and mine fixes the first term.

## 5. The mean rate of b~

In the new coordinates the energy is `H0 + rho B - Psibar + p^12 D + R`. Both
`H0` and `rho B` commute with `b` (`b` is an inner Kepler invariant and `B`
depends on the outer variables only). So, **exactly**,

    d/dt (b o Phi) = {b, -Psibar} + p^12 {b, D} + {b, R}.

`{b, -Psibar}` is the averaged rate of h22 (section 4 there), evaluated at the new
coordinates. The error is `p^12 {b, D} + {b, R}`. `D` is bounded in `C^m`. `R`
has any weight `n`. So the error is `O(p^12)` per unit physical time, as R1
says. What is the natural `v` power? `D` comes from `{Z_6, G_6}` and
`{Psibar, G_6}`, which are products of two quadrupoles, so `(P/R)^6`. This is
bounded too. R1 says `v^3`. It is not wrong (it is bounded either way), but the
right power is 6.

In revolution units. A revolution takes the time `2 pi a0 p^-3 (1 + O(p))`
(note 183 section 2, read). The change of `b` over it is `p^12 * p^-3 = p^9`.
Note 183 divides by `Delta = 2 pi a0 p^3`, so

    D0 b: error O(p^6),        D0 u (u = b/p^2): error O(p^4).

That is **smaller** than the `O(p)` that h22 needs for rows one and two, by a
factor `p^3`. So the mean-rate part of R1 is not the bottleneck. The phrase
"in the normalised time" of R1 should be read as "per unit of the physical time
of note 101", and the number `p^12` is right for `b`, not for `u`.

## 6. The effect on the averaged rate of u over one revolution

Take the original `u = b/p^2`, so `u - u~ = p^4 gamma (P/R)^3 f0 + O(p^6)`.
The section map of note 183 compares `u` at two consecutive sections
`theta = 0 mod 2 pi`. `N`, `P/R` are the same at both (up to `O(p^3)`). The longitudes
`lam_n` and `lam_{n+1}` differ by the inner phase advance, which is a large
number: `lam_{n+1} - lam_n = 2 pi a0 p^-3 mod 2 pi`. So

    D0 u - D0 u~ = (1/(2 pi a0 p^3)) p^4 gamma (P/R)^3 [f0(lam_{n+1}) - f0(lam_n)]
                 = (2 sqrt(K)/(3 pi)) p (P/R)^3 [f0(lam_{n+1}) - f0(lam_n)],

since `a0 = 3 gamma/(4 sqrt K)` cancels `gamma`. At the section, the frame of
note 183 has `N = f`, and at `c = 0`, `f = k`. So `nu = 0`, `nz = 1 - O(p^2)`,
`f0 = T(1 + O(p^2))`, `P/R = 1 + X + O(p^2)`, and the ripple is

    D0 u - D0 u~ = (2 sqrt(K)/(3 pi)) p (1 + X)^3 (e^{i lam_{n+1}} - e^{i lam_n}) + O(p^2).

Three facts follow.

- It is **of order p, not smaller**. For a generic phase advance it is of size
  `p` times a number up to `(4 sqrt K/(3 pi)) (1 + X)^3`. So in the original
  `u` the error `O(p)` of (2) in note 183 is attained by this alone. The
  claim R1 of h22, taken to give `O(p^3)` or better for the passage from
  `u` to the averaged rate, would be false for the original `u`. It is
  true for `u~`, since the normal form removes the ripple.
- It has **zero mean over the phase**. The mean of `e^{i lam}` over the circle is 0.
  So the averaged rate over one revolution, averaged over `lam`, is not shifted.
- It **telescopes**. Summed over `n` revolutions,
  `sum (D0 u - D0 u~) * Delta = (u - u~)_end - (u - u~)_start`, so the total
  displacement is bounded by `2 sup |u - u~| = O(p^4)`, and does not grow
  with `n`. Over a long traverse of `N_rev` revolutions, the original
  `u` and the new `u~` differ by `O(p^4)` at all times, and not by `N_rev p^4`.

Where it matters: H24 and H41 use the return map in the H21 coordinates.
There the ripple is gone and what is left is the mean-rate error of section 5,
`O(p^4)` in `D0 u`. A statement written for the *original* section data
needs the `O(p)` ripple in `D0 u`, or the use of `u~`.

## 7. What is shown, and what is not

Shown by the program, in exact fractions:

- the first-order orbit and eccentricity vector;
- the quadrupole rate at `b = 0` (zero mean, three odd harmonics) and its
  primitive `f0`; its closed form; the mean square identity;
- the b-linear mean rate equals the h22 matrix (an independent check of h22
  and of the change of frame), including the `k` row;
- the octupole mean rate at `b = 0` equals the h22 vector; its displacement is
  nonzero with harmonics `-2, 2, 4`;
- `f1` is nonzero and homogeneous of degree one in `b`; the `k` part is `O(|b|)`.

I changed one coefficient at a time in two places (9/4 in `f0`, and one
octupole entry); each made a theorem fail.

Not shown (one `sorry`):

- the Lie series remainder `p^9` of `b o Phi - b`, and the `p^12` second order terms;
- the bounds `D, R = O(1)` in `C^m` on the scaled chart (these are the H21 `sorry`);
- the relative `O(p^2)` of J3 (mean motion and `a`);
- J5, `P/R <= 2`, taken from note 98 section 3 as read.

`chemlean --sorries` lists exactly that one `sorry` and the summary theorem
that rests on it.

## 8. The corrected statement

> **R1 (corrected).** On the H21 tube, with `P/R = 1/|Y'| <= 2`:
>
> (a) `b o Phi - b = p^6 gamma (P/R)^3 f0(lam, N) + O(p^8)`, with `f0` the explicit
> polynomial above. `|f0| <= 7/2`, and its mean square is `>= 41/59`. So
> `b o Phi - b = Theta(p^6)` at `b = 0`; there is no factor `|b|` and no
> `v` of note 184. In the variable `u = b/p^2`, `u~ - u = Theta(p^4)`.
>
> (b) `d/dt (b o Phi) = {b, -Psibar} + O(p^12)` per unit physical time (the
> error is `p^12 {b, D} + {b, R}`, with `(P/R)^6` bounded). Per revolution this
> is `O(p^6)` in `D0 b` and `O(p^4)` in `D0 u~`.
>
> (c) For the original `u`, the section-to-section difference from `u~` is
> `(2 sqrt(K)/(3 pi)) p (1 + X)^3 (e^{i lam_{n+1}} - e^{i lam_n}) + O(p^2)`: of
> size `p`, mean zero, and a telescoping sum.

## Checks

    uv run chemlean three_bodies/leaves/r2-g1-h22-r1-displacement-vs-statement.chem.py
    uv run chemlean --sorries three_bodies/leaves/r2-g1-h22-r1-displacement-vs-statement.chem.py

The first reports 10 theorems, 2 of them resting on the one `sorry`.
