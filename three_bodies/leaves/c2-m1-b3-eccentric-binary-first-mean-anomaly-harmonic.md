# Leaf c2-m1-b3: an eccentric binary has a first mean-anomaly harmonic

**Status: proved-conditional, and the statement is corrected (section 1).** Program:
`c2-m1-b3-eccentric-binary-first-mean-anomaly-harmonic.totum.py` (15 theorems pass; `--sorries`
lists 3, named in section 8). Float runs: one scratch run (section 6), marked as evidence. It is
not in the program.

## 0. Joins by reading, and sources

Sources. **None was read for this leaf.**
- GMPS (Guardia, Martin, Paradela, Seara; the "section 4 setting"): **not read.** Only the task text's
  summary of it is used. Nothing here rests on it. The identification of my `lam` with the
  paper's `nu Theta^3 / L0^3` is a guess from the task text.
- Hansen coefficients and the Bessel generating function: textbook (Murray and Dermott, ch. 2;
  Watson), recalled, **not read**. The program does not rest on the textbook values: it recomputes
  the series (section 3) by two routes that agree.
- Steepest descent, Watson's lemma, half residue at a pole on the contour: textbook, recalled,
  **not read**. Section 5 gives the steps; the remainder is a named `sorry`.
- Notes `m1o-equal-mass-octupole-vanishing` (read, in this tree): odd multipoles vanish at
  `m_i = m_j`, so the quadrupole is the first term.

Hand joins (no program checks them):
1. **The model.** Planar, outer body on an exact parabola about the inner centre of mass, inner
   binary an exact Kepler ellipse (`a`, `e0`, `g`, mean anomaly `l = l0 + omega t`) over the whole
   excursion. The perturbation is the quadrupole `H1 = -kappa (r^2/R^3) P2(cos gamma)`,
   `gamma = phi_q - phi_R`. `kappa` is a mass constant; its value does not enter.
2. **What a Melnikov potential is here.** `L(tau) = int H1 dt` along the unperturbed path. Its
   `e^{ikl}` coefficient is `int c_k(t) e^{ik omega t} dt`. Real `H1` gives `k = -1` as the
   conjugate of `k = +1`.
3. **Barker.** `R = (Theta^2/2mu)(1+s^2)`, `phi = 2 arctan s`, `t = (Theta^3/2mu^2)(s + s^3/3)`.
   Textbook, recalled. The program checks the algebra it feeds (section 4).
4. **Shifting the contour.** From real `s` to `Im s = c` with `0 < c < 1` (no singularity there;
   the decay is `exp(-(lam/2) c (1 + x^2) + ...)`), and the steepest-descent form at `s = i`.
5. **The Hansen coefficients as a Fourier integral** in the eccentric anomaly `E`, with
   `dl = (1 - e cos E) dE`. The program computes the constant term of a Laurent series in
   `z = e^{iE}`; that this is the Fourier coefficient is the join.
6. **The asymptotic remainders** of the integrals `Phi_0`, `Phi_{-1}`, `Phi_1` (section 5). Named
   `sorry`.
7. **The dropped multipoles.** The hexadecapole `a^4/R^5` and beyond are not in `H1`. The scale
   of the saddle (section 5) puts them below by a factor of order `(L0/Theta)`. Not proved here.
8. **Dependence of `e`, `g` along the excursion.** The unperturbed binary has `e0`, `g` fixed.
   They drift under the perturbation. This lemma does not control that (section 7).

## 1. What was asked, and what is true

**Asked.** For `m_i = m_j` and fixed `e0` in `(0, e*)`, the first Fourier coefficient in `l` of
the quadrupole Melnikov potential is `e0 h(e0) C Theta^b e^{-lam/3} (1 + o(1))`, with `h` "a finite
sum of Hansen coefficients `X_1^{2,m}(e0)`, `m = 0, +-2`", and show `h != 0` on an interval.

**Problems with the statement.**
1. **The three terms do not sit at the same order.** They carry different powers of the large
   parameter `lam`. A common `Theta^b` is false for the sum. Section 5: the powers of `lam` are
   `3/2`, `1/2`, `-1/2` for `m = +2, 0, -2` (co-rotating case). The `(1 + o(1))` form hides this.
   The leading coefficient is **one** Hansen coefficient, not a sum.
2. **Which one depends on orientation.** If the outer body goes round the same way as the
   binary: `X_1^{2,2}`. If the other way: `X_1^{2,-2}`. In neither case is `X_1^{2,0}` the leading term.
3. **The size in `e0`.** `X_1^{2,2} = -3 e0 + (13/8) e0^3 - ...` is order `e0`, as the task says.
   `X_1^{2,-2} = -(7/24) e0^3 + ...` is order `e0^3`, so in the counter-rotating case
   "`e0 h(e0)`" is `e0^3 h`, and the error term is not uniform as `e0 -> 0`.

**Corrected statement (Lemma C).** Let `lam = omega Theta^3 / mu^2` (`omega` the binary mean
motion, `mu` the outer gravitational constant). Co-rotating orbits, `e0` in `(0, 4/5]`:

    A_1(e0, g) = -(kappa a^2 mu sqrt(2 pi) / (2 Theta^3)) X_1^{2,2}(e0) e^{2 i g}
                 e^{-lam/3} lam^{3/2} (1 + O(lam^{-1/2})),

with `X_1^{2,2}(e0) = e0 h(e0)`, `h(e0) <= -1.91` on `(0, 4/5]` (so `h != 0`), and the
`O(lam^{-1/2})` independent of `e0`. For fixed `omega`, `mu`: `A_1 ~ Theta^{3/2} e^{-lam/3}`, so
`b = 3/2` in `Theta`. The counter-rotating case is the same with `X_1^{2,-2}` (order `e0^3`) in place of
`X_1^{2,2}`, and valid when `e0^2 lam` is large.

Status of Lemma C: Part A (`h != 0`) is shown by program, modulo join 5. Part B (the asymptotics)
is by hand with a named `sorry` for the remainder, checked against a float run. Hence
proved-conditional. The statement of the task, read literally with the sum, is refuted as to
"same power of `Theta`" and "same order".

## 2. Setup

Binary relative vector `q`, `|q| = r`, true anomaly `f`, pericentre angle `g`, so `phi_q = f + g`.
`P2(cos gamma) = 1/4 + (3/4) cos 2 gamma`. In the planar case

    H1 = -kappa R^-3 a^2 [ (1/4)(r/a)^2 + (3/4)(r/a)^2 cos(2(f + g - phi_R)) ].

With `(r/a)^2 e^{imf} = sum_k X_k^{2,m}(e) e^{ikl}` the `e^{il}` coefficient is

    c_1(t) = -kappa a^2 R^-3 [ (1/4) X_1^{2,0} + (3/8)( X_1^{2,2} e^{2i(g - phi_R)}
                                                    + X_1^{2,-2} e^{-2i(g - phi_R)} ) ].

Only the `m = +2` term pairs with `e^{-2 i phi_R}`; the `m = -2` term with `e^{+2 i phi_R}`.
Put `J_0 = int R^-3 e^{i omega t} dt`, `J_+ = int R^-3 e^{-2 i phi} e^{i omega t} dt`,
`J_- = int R^-3 e^{+2 i phi} e^{i omega t} dt`. Then

    A_1 = -kappa a^2 [ (1/4) X_1^{2,0} J_0 + (3/8)( X_1^{2,2} e^{2ig} J_+ + X_1^{2,-2} e^{-2ig} J_- ) ].

At `e = 0`: `X_k^{2,m}(0) = delta_{km}`, so all three first-harmonic coefficients vanish. The
program checks this (`circular_binary_has_no_first_harmonic`) and `X_2^{2,2}(0) = 1` (the second
harmonic, channel 1, is what a circular binary has).

## 3. The Hansen coefficients (exact, shown)

`X_1^{2,m}(e)` is the `z^0` coefficient of `G(z) z^{-1} exp((e/2)(z - 1/z))`, where `G` is the
Laurent polynomial of `(r/a)^2 e^{imf} (r/a)`. With `z = e^{iE}`:
`(r/a) e^{if} = A z + B/z - e`, `A = (1+c)/2`, `B = (1-c)/2`, `c = sqrt(1 - e^2)`, and
`(r/a) = 1 - e(z + 1/z)/2`. Since `e^{ie sin E} = exp((e/2)(z - 1/z))`, this is join 5.

Two routes, both exact in `Fraction`, degree `N = 24`:

| Route | What it does |
| --- | --- |
| direct | expands `exp` and `c` as power series in `e`, takes the `z^0` coefficient |
| Bessel | writes the `z^0` coefficient as `sum g_i J_{1-i}(e)` and expands each `J_n` and `c` |

They agree coefficient by coefficient (`bessel_route_agrees_with_direct_series`). The leading
terms (theorem `direct_series_leading_hansen`; a sympy run outside the program agrees):

    X_1^{2,2}  = -3 e + (13/8) e^3 + ...
    X_1^{2,0}  = -e + e^3/8 - e^5/192 + ...
    X_1^{2,-2} = -(7/24) e^3 + ...

All three are odd in `e`: even-degree coefficients are zero (`|k - m|` parity).

**Rigorous interval.** The Bessel route is a Taylor model on `e in [0, 4/5]`: a polynomial in `e`
plus `theta R e^{N+1}`, `|theta| <= 1`. The remainder rules: `J_n` is an alternating series whose
terms fall for `e <= 1`, so the tail is at most the first omitted term. `c = sqrt(1 - e^2)` has all
coefficients after the first negative, falling with ratio below 1, so the tail is at most
the first omitted term over `1 - rho^2`. Products spill degrees above `N` into the remainder with `e^k <= rho^{k-N-1} e^{N+1}`.
The remainders on `[0, 4/5]` are all below `3.4e-4` (theorem `taylor_model_remainder_is_tiny`). Results
(`h = X / e^shift`, upper bound over `[0, 4/5]`, program-exact rationals shown as decimals):

| Coefficient | Leading | Bound on `[0, 4/5]` | Conclusion |
| --- | --- | --- | --- |
| `X_1^{2,2}/e` | -3 | <= -1.9146 | negative, nonzero |
| `X_1^{2,0}/e` | -1 | <= -0.9178 | negative |
| `X_1^{2,-2}/e^3` | -7/24 | <= -0.1603 | negative, nonzero |

So `h(e0) = X_1^{2,2}/e0 != 0` on all of `(0, 4/5]`, hence `e* = 4/5` works. (Float quadrature,
section 6, shows no zero up to 0.9. Beyond 4/5 nothing is claimed.) The interval stops at 4/5 only because the
program stops there; the series for `c` has radius 1 and the Bessel series is entire.

## 4. The parabola

With `s = tan(f_R / 2)`:  `R^-3 dt = (4 mu / Theta^3)(1 + s^2)^-2 ds`  (checked: `2^3 * 1/2 = 4`).
`e^{i phi_R} = (1 + is)/(1 - is)`. Hence (checked at 25 exact Gaussian-rational points, both sides
rational of low degree; `phase_factor_collapses_to_a_pole`)

    (1+s^2)^-2 e^{-2 i phi} = (1 + is)^-4,   (1+s^2)^-2 e^{+2 i phi} = (1 - is)^-4,

and `(1 + is)(1 - is) = 1 + s^2`. So

    J_+ = (4mu/Theta^3) int (1 + is)^-4 e^{i(lam/2)(s + s^3/3)} ds        (pole of order 4 at s = i)
    J_- = (4mu/Theta^3) int (1 - is)^-4 e^{...} ds                         (no pole in Im s > 0)
    J_0 = (4mu/Theta^3) int (1 + s^2)^-2 e^{...} ds                        (pole of order 2 at s = i)

with `lam = omega Theta^3 / mu^2`. The phase `omega t = (lam/2)(s + s^3/3)`. At `s = i + sigma`, exactly
(theorem `barker_exponent_at_the_singularity`):

    i (lam/2)(s + s^3/3) = -lam/3 - lam sigma^2 / 2 + i lam sigma^3 / 6.

So every one of the three integrals has the same factor `e^{-lam/3}`, from the **saddle
at `s = i`**, which is also the position of the collision singularity (`R = 0`). The three differ in the
power of `sigma` at the saddle.

## 5. The asymptotics of the three integrals

Write `K = (4mu/Theta^3) e^{-lam/3}` and `Phi_k = int sigma^-k E(sigma) d sigma`,
`E = exp(-lam sigma^2/2 + i lam sigma^3/6)`, on the line `Im sigma = -(1 - c)`, below the pole at `0`.
Then `J_+ = K Phi_4` exactly.

**Leading terms.** Scale `sigma = z / sqrt(lam)`; the cubic term is of relative size `lam^{-1/2}`.
For `z^-4` and `z^-2` the line passes below the pole and no residue arises at even order, so the
integral is the finite part, equal to the continuation of `int |z|^a e^{-z^2/2} dz = 2^{(a+1)/2} Gamma((a+1)/2)`.
In units of `sqrt(2 pi)`: `g(0) = 1`, `g(-2) = -1`, `g(-4) = 1/3` (program: `gaussian_pole_coefficients`).

| Integral | Local form at `s = i` | Leading value, in `K sqrt(2 pi)` |
| --- | --- | --- |
| `J_+` | `sigma^-4` | `(1/3) lam^{3/2}` |
| `J_0` | `(-1/4) sigma^-2` (`1 + s^2 = sigma(sigma + 2i)`) | `(1/4) lam^{1/2}` |
| `J_-` | `(1/16)` (`1 - is = 2`) | `(1/16) lam^{-1/2}` |

(program: `melnikov_integral_leading_constants`; also `J_0/J_+ = 3/(4 lam)`, `J_-/J_+ = 3/(16 lam^2)`.)

**Next term of `Phi_4`.** The cubic term `i lam sigma^3 / 6` times `sigma^-4` gives `sigma^-1`, an **odd**
power with a residue, so the half residue `i pi` survives and is *larger* than the next Gaussian term:

    Phi_4 = (sqrt(2 pi)/3) lam^{3/2} - (pi/6) lam - (sqrt(2 pi)/72) lam^{1/2} + O(lam^0).

The `-(pi/6) lam` term comes from the recurrence `(k-1) Phi_k = -lam Phi_{k-2} + (i lam/2) Phi_{k-3}`
(integration by parts, `E'/E = -lam sigma + i lam sigma^2/2`) at `k = 4`, `Phi_1 = i pi + O(lam^{-1/2})`.
Program: the values `1/3` and `(-1/2)/3 = -1/6` (`integration_by_parts_recurrence`).
So the relative error of the leading term is `-(1/2) sqrt(pi/2) lam^{-1/2} + ...`, not `O(1/lam)`.
That is why Lemma C says `O(lam^{-1/2})`.

**Not shown (named `sorry`).** The remainder estimates for `Phi_0`, `Phi_{-1}` (entire; Gaussian saddle with
a cubic term, `Phi_0` is an Airy function) and for `Phi_1`, with explicit constants for `lam >= lam0`.
Also the sum of the three terms with their `e0`-dependent weights (a finite combination once `Phi_4`
has a uniform error).

**Scale of the saddle, for join 7.** `R = Theta^2 |sigma| / mu`-ish at `|sigma| ~ lam^{-1/2}`, so
`R_eff ~ Theta^{1/2} (L0^{3/2})`-ish and `a / R_eff ~ (L0/Theta)^{1/2}`. Each higher multipole
brings `(a/R_eff)^2 ~ L0/Theta` more. A guess at the scaling, not a proof.

## 6. Float evidence (not proof)

Scratch run, `mpmath`, 30 digits, **not in the program**.

*Hansen coefficients* `X_1^{2,m}(e)`, by quadrature of the Fourier integral in `E`:

| e | X_1^{2,2} | X_1^{2,0} | X_1^{2,-2} |
| --- | --- | --- | --- |
| 0.1 | -0.298375 | -0.099875 | -2.93e-4 |
| 0.3 | -0.856045 | -0.296638 | -8.19e-3 |
| 0.5 | -1.295373 | -0.484537 | -4.09e-2 |
| 0.66 | -1.503897 | -0.624709 | -0.1047 |
| 0.9 | -1.416328 | -0.811899 | -0.3672 |

All real, no sign change, matching the series (`-3e + 13e^3/8` gives `-0.298375` at `0.1`).

*The integral `Phi_4(lam)`*, on the line `Im sigma = -1/2`:

| lam | Phi_4 | Phi_4 / lead | Phi_4 / (lead - pi lam/6) | Phi_4 / (three terms) |
| --- | --- | --- | --- | --- |
| 20 | 64.107 | 0.8578 | 0.99761 | 1.000028 |
| 100 | 782.84 | 0.9369 | 0.99956 | 1.0000011 |
| 400 | 6474.2 | 0.9686 | 0.99989 | 1.0000001 |

Imaginary part below `1e-18`. The ratio to the leading term approaches 1 slowly (like `lam^{-1/2}`); the
three-term expansion fits to better than `3e-5` already at `lam = 20`. This supports the
half-residue term and the correction of section 1.

## 7. What the lemma does not give, and why that matters

1. **The first harmonic depends on `l + 2g`, not on `l` alone.** `A_1 e^{i l}` carries `e^{2ig}`.
   The Melnikov potential `L(l, g)` at leading order is `C cos(l + 2g + theta_0)`: a function of
   one combination. Its critical set is a curve, not isolated points. A nondegenerate twist
   argument in `(l, g)` (the task's "isolating block") needs the next order in `g`, or a reduction
   by the drift of `g`. Not done.
2. **`e0`, `g` drift along the excursion.** At the quadrupole order, the planar secular
   change of the binary's angular momentum, hence of `e`, vanishes: `int R^-3 cos(2 phi) dt = 0`
   (with `s = tan th`: `cos^2 th * cos 4 th` over a period; theorem
   `quadrupole_coplanar_secular_kick_vanishes`, checked as Fourier orthogonality, the frequencies 2 and 4). So at that order `e`
   comes back unchanged to `O(Theta^-3)`. The pericentre `g` does precess, at polynomial order. The
   hexadecapole kick of `e` is not computed (`sorry`). Unlike the circular case (`e = 0` is invariant
   for the secular quadrupole flow), nothing here makes `e0 > 0` invariant to **exponential** accuracy. The
   new `(eta0, xi0)` domain of the task must hold that.
3. **Size against channel (1).** The `k = 2` harmonic is `~ X_2^{2,2}(0) e^{-2 lam/3}`. The first
   harmonic `~ e0 e^{-lam/3}` beats it when `e0` is above about `e^{-lam/3}` times powers of
   `lam`. That is a much weaker condition than the task's "fixed `e0`". It is a hand
   scaling, not a theorem here: the `k = 2` constant was not computed.
4. **Same order as GMPS's octupole term?** The exponential order `e^{-lam/3}` is the same. At `e = 0` the octupole
   has `R^-4 dt = (8 mu^2/Theta^5)(1+s^2)^-3 ds` and a pole of order 4 at `s = i`, so the same
   `lam^{3/2}`. The quadrupole term at fixed `e0` is larger by about `e0 Theta^2/(a mu)`.
   Hand count, not checked.
5. **No claim on the full Melnikov function.** Only its first Fourier coefficient in `l`, from `H1` at
   quadrupole order. Splitting, transversality, scattering maps, twist: not touched.

## 8. Named `sorry`s

1. `integration_by_parts_recurrence`: remainders of `Phi_0`, `Phi_{-1}`, `Phi_1`, explicit constants
   for `lam >= lam0`. Textbook; checked only at `lam = 20..400` by float run.
2. `hierarchy_of_the_three_harmonic_terms`: the `lam^{-1/2}` uniformity of the leading term in `e0`,
   and the combination of three terms.
3. `quadrupole_coplanar_secular_kick_vanishes`: the secular coefficient `X_0^{2,2}` and the precession of `g`;
   the hexadecapole kick of `e`.

## 9. Verdict

- **Statement as given:** the sum form with a common power is wrong. The corrected Lemma C (section 1) holds.
- **Shown:** `h(e0) = X_1^{2,2}(e0)/e0 < -1.91` on `(0, 4/5]` by a Taylor model with a remainder,
  by two agreeing exact routes; the exact leading constants of the three integrals; the
  exponent `e^{-lam/3}` and the powers `lam^{3/2}, lam^{1/2}, lam^{-1/2}`.
- **Not shown:** the remainders (section 8); anything in section 7, in particular the
  `(l, g)` degeneracy and the drift of `e`, `g` over a passage. These, not the harmonic, decide whether
  channel (2) rebuilds the homoclinic channels. The next leaf should take the `(l, g)` degeneracy.
