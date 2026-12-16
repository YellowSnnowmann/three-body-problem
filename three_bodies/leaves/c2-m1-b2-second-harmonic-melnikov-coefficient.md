# Leaf c2-m1-b2-second-harmonic-melnikov-coefficient

**Status: proved-conditional, and the method in the statement is corrected.** The coefficient is
nonzero, so channel (1) is alive at the level of the Melnikov potential. But "by residues at the
pole" is wrong: the pole sits at the saddle, and the answer is a saddle-with-pole integral
(a Gamma value), not a residue. Program: `c2-m1-b2-second-harmonic-melnikov-coefficient.totum.py`
(7 theorems pass, 2 sorries, listed in section 9).

## 0. Joins by reading, and sources

- GMPS Prop 4.2 (the form of `L^[0]`, `L^[1]`): **not re-read for this leaf.** I took the form
  and the exponents from the task text. Nothing below uses a GMPS number except to compare
  exponents (section 7).
- Barker's equation `t = (Theta^3/2)(D + D^3/3)`, `D = tan(phi/2)`: textbook, recalled, **not
  read**. The program checks that it is consistent with `R = Theta^2/(1+cos phi)` and the
  angular momentum law (a derivative check), so only the equation as a name is a join.
- Hand joins no program checks:
  1. The potential. Inner bodies at `+-q/2` from their centre, equal mass `m`, circular, planar;
     outer body at `R(cos phi, sin phi)`. `sum_b m (a/2)^l P_l(cos g) / R^(l+1)` with
     `g = l_b - phi`, `l_b = gamma + Omega t` the binary angle. Legendre expansion: recalled,
     not read.
  2. `Omega` is the binary mean motion in units where the outer body has `mu_o = 1` (so
     `R = Theta^2/(1+cos phi)` is the parabola). The dictionary to GMPS's `nu~`, `Theta~`,
     `L0` is **not checked**: I write `lambda = Omega Theta^3` and say what `nu` must be for the
     task's exponent (section 7).
  3. Contour shift to a horizontal line and the remainder estimate (sections 4 and 5). Proof
     written by hand, only checked by float.
  4. The sum over all multipoles and the passage from the Melnikov integral to the true splitting.
     Not done here (section 8).
- Float runs below (mpmath, 80 digits) are evidence, not proof. They are marked "float".

## 1. The statement, made precise

Planar case, circular binary, equal masses. Only even multipoles `l` are present (odd ones have
weight `(1/2)^l - (1/2)^l = 0`, the point of the strategy). For the quadrupole,

    P_2(cos g) = 1/4 + (3/4) cos 2g.

There is **no first harmonic** in the quadrupole of a circular binary, equal masses or not.
(GMPS's `L^[1]` comes from the octupole.) So the lemma is about the `e^{2 i gamma}` coefficient of

    L(gamma) = int (V(gamma + Omega t, R(t), phi(t)) - V_inf) dt,

and its quadrupole part is, up to a constant `N2` (mass and `a^2` factors, sign included),

    L^[2]_quad = N2 * I_2,     I_2 = int_{-inf}^{inf} exp(2 i (Omega t - phi(t))) R(t)^-3 dt.

`I_2` is real: the imaginary part of the integrand is odd in `t`.

The corrected lemma. With `lambda = Omega Theta^3 -> infinity`:

    I_2 = (16 sqrt(pi)/3) Theta^-3 lambda^(3/2) e^(-2 lambda/3) (1 - (sqrt(pi)/4) lambda^(-1/2) + O(lambda^-1)).

In `Theta`, at fixed `Omega`: `I_2 = c Theta^a e^(-2 Omega Theta^3/3) (1 + O(Theta^-3/2))` with

    **c = (16 sqrt(pi)/3) Omega^(3/2),  a = 3/2,  c != 0.**

Including all multipoles, the relative error is `O(Theta^-1)` (section 6), better than the
`O(Theta^-1/2)` of the task. The exponent is `e^(-2 Omega Theta^3 / 3)`, which equals the task's
`exp(-2 nu~ Theta~^3/(3 L0^3))` when `Omega Theta^3 = nu~ Theta~^3 / L0^3`, i.e. `Omega = nu/L0^3`
in the GMPS scaling (a hand match, not checked).

## 2. The change of variable (program, theorems 1 and 2)

`D = tan(phi/2)`. Then `1 + cos phi = 2/(1+D^2)`, `R = Theta^2 (1+D^2)/2`, and
`dt = (Theta^3/2)(1+D^2) dD`. `exp(i phi) = (1+iD)/(1-iD)`. So

    R^-3 dt = 4 Theta^-3 (1+D^2)^-2 dD,
    exp(-2 i phi) = ((1-iD)/(1+iD))^2,   1 + D^2 = (1-iD)(1+iD),

and the whole integrand collapses to

    I_2 = (4/Theta^3) int_R (1+iD)^-4 exp(i lambda (D + D^3/3)) dD,    lambda = Omega Theta^3.

(The phase `2 Omega t = lambda (D + D^3/3)`.) For general harmonic `k` and multipole `l` the
integrand is `(1-iD)^(k-l) (1+iD)^(-k-l)`, with `lambda = k Omega Theta^3/2`. The program checks
the identity exactly for `k = 1, 2, 3`, `l = 2`, at Gaussian rational points, also off the real line.

## 3. Why the residue method does not apply as stated

The only singularity in the upper half plane is `D = i`, a pole of order 4. The phase is
`f(D) = i (D + D^3/3)`, and `f'(D) = i (1 + D^2)` vanishes at `D = i`. **The pole is at the
saddle.** With `D = i + delta` (program, theorem 3, exact):

    f = -2/3 - delta^2 + (i/3) delta^3,     1 + iD = i delta,     1 - iD = 2 - i delta.

The value `-2/3` gives `e^(-2 lambda/3)`: the exponent of the task. The upper half plane cannot be
closed by Jordan: `Re f = -rho^3 sin 3 theta` is positive for `theta` in `(pi/3, 2 pi/3)`. And the
saddle contribution is of the same size as the pole contribution, so there is no split "residue
plus smaller remainder". What we do is a steepest-descent integral with a pole at the saddle.

## 4. The exact reduction (hand, with program checks)

Shift the real line to `D = x + i y`, `0 < y < 1`. For `D = x + iy`
(program, theorem 4)

    Re f = -(y + x^2 y - y^3/3).

This decays like `e^(-lambda y x^2)` in `x`. On the vertical segments at `Re D = +-X` the integrand
is `O(X^-4)`, so they vanish as `X -> infinity`, and the pole at `D = i` is not crossed. So
(exact)

    I_2 = (4/Theta^3) e^(-2 lambda/3) K(lambda),
    K(lambda) = int_{Im delta = -(1-y)} delta^-4 exp(lambda(-delta^2 + (i/3) delta^3)) d delta.

For `k = 2` the prefactor is exactly `delta^-4`; there is no other `delta` dependence. (For
`k = 1` there is the factor `(2 - i delta)^-1`; not needed.)

Scale `delta = t/sqrt(lambda)`, contour `Im t = -1` (take `1 - y = lambda^-1/2`):

    K(lambda) = lambda^(3/2) int_{Im t = -1} t^-4 e^(-t^2) exp(i t^3 / (3 sqrt(lambda))) dt.

## 5. The asymptotics (hand proof)

Let `eps = lambda^(-1/2) <= 1/4` and `t = x - i`. Then `|e^(-t^2)| = e^(1 - x^2)` and
`Re(i t^3) = 3 x^2 - 1`, so `w := i eps t^3/3` has `Re w = eps(x^2 - 1/3) <= eps x^2` and
`|w| <= eps |t|^3/3`.

*Leading term.* Use `|e^w - 1| <= |w| max(1, e^(Re w))`. On the line `|t| >= 1`, so

    |t^-4 e^(-t^2) (e^w - 1)| <= (eps/3) e e^(-(1-eps) x^2) |t|^-1 <= (eps e/3) e^(-(3/4) x^2).

Hence `K(lambda) = lambda^(3/2) (J_4 + O(eps))` with `J_4 = int_{Im t=-1} t^-4 e^(-t^2) dt`.

*The Gaussian.* `d/dt (t^(1-n) e^(-t^2)) = (1-n) t^-n e^(-t^2) - 2 t^(2-n) e^(-t^2)` and the
boundary terms vanish at `x = +-infinity` on this line. So `J_n = -2 J_(n-2)/(n-1)`
(program, theorem 5). `J_0 = sqrt(pi)`. So `J_2 = -2 sqrt(pi)`, `J_4 = (4/3) sqrt(pi)`,
`J_6 = -(8/15) sqrt(pi)`. Also `J_1 = i pi` (contour passes below the pole; half residue) and
`J_3 = -J_1`.

So `K = (4 sqrt(pi)/3) lambda^(3/2) (1 + O(lambda^-1/2))` and the coefficient of the lemma follows:
`I_2 = (4/Theta^3)(4 sqrt(pi)/3) lambda^(3/2) e^(-2 lambda/3)`.

*The next term is sharp and nonzero.* Expand `e^w = 1 + w + O(|w|^2 e^(|Re w|))`. The `w` term is
`(i eps/3) J_1 = (i eps/3)(i pi) = -pi eps/3` (the pole is what makes an odd power
contribute), and the remainder is `O(eps^2)` since `|t|^2 e^(-(3/4)x^2)` is integrable. So

    K = lambda^(3/2) ((4/3) sqrt(pi) - (pi/3) lambda^(-1/2) + O(lambda^-1)),

relative correction `-(sqrt(pi)/4) lambda^(-1/2)`. The program checks the rational part (-1/4).

Float check (Gauss-Legendre quad on `Im D = 0.6`, `Omega = 1`): the ratio of the numerical `I_2`
to the one-term formula is `0.9140` (`Theta = 3`), `0.9443` (4), `0.9601` (5), `0.9698` (6), and
to the two-term formula `0.99916`, `0.99966`, `0.99983`, `0.99990` (the Theta = 5 value was misquoted as 0.99974; re-run at 120 digits). Evidence, not proof. At
`Theta = 8` the 80-digit run lost accuracy (cancellation, `e^(lambda y^3/3)` growth in the
contour height); that value is discarded.

## 6. The other multipoles

Equal masses: odd `l` vanish. The `l`-th term has `R^-(l+1) dt = 2^l Theta^(1-2l) (1+D^2)^-l dD`
(`4 Theta^-3` for `l = 2`, `16 Theta^-7` for `l = 4`) and pole order `l + k` at `D = i`, so it
gives `lambda^((l+k-1)/2)`. Relative to `l = 2` this is `(a Theta^-1/2)^(l-2)` times constants
(for `a` the binary radius, `mu_o = 1`). For `l = 4`, `k = 2` the integrand is
`(1-iD)^-2 (1+iD)^-6`; leading term `-4 Theta^-7 J_6 lambda^(5/2) e^(-2 lambda/3)`, i.e.
`(32 sqrt(pi)/15) Theta^-7 lambda^(5/2) e^(-2 lambda/3)`. Ratio to `l = 2`:
`J4/J2 = (2/5) Omega/Theta`. With the `l = 4` weight `m a^4/8` against `m a^2/2` for `l = 2`,
and the `cos 2g` coefficients `5/16` against `3/4`, the relative size of the `l = 4` harmonic-2
term is

    a^2 Omega / (24 Theta)  =  O(Theta^-1)  at fixed binary.

(The program checks the constants 5/16, 2/5, 1/24; the `J_6` and pole integral are hand. Float
check at `Theta = 4, 6`: `J4/J2 = 0.1146, 0.0716` against `(2/5)/Theta = 0.100, 0.0667`; the
gap is the same `O(lambda^-1/2)` correction.)

## 7. Comparison with GMPS, and what the exponent means

For the first harmonic of the octupole, the same algebra gives `lambda = Omega Theta^3/2`, a pole
of order `k + l = 4` at `D = i`, and `e^(-Omega Theta^3/3)`. That matches the form the task
quotes for `L^[1]`. So the sign convention (`e^{2i(Omega t - phi)}`, prograde) is the one in which
the exponent matches GMPS, a check on the setup. The exponent ratio is exactly 2: second
harmonic is `(first harmonic)^2` in the exponent, i.e. squared exponentially small.
The power of `Theta` differs from the first harmonic because the pole order differs.

Retrograde outer orbit (`e^{2i(Omega t + phi)}`): the integrand is `(1+iD)^0 (1-iD)^-4`, no pole
at `D = i`, and the plain saddle gives `(1/4) Theta^-3 sqrt(pi/lambda) e^(-2 lambda/3)`
(hand, one line, not proved above). Nonzero but smaller by `lambda^-2`. Not needed.

## 8. What this does not give

- **Only the quadrupole-order Melnikov integral on the unperturbed parabola and circular binary.**
  The true splitting of the invariant manifolds at this exponential order needs the
  Melnikov potential to be the leading term. GMPS-type results for the *first* harmonic get this
  from a Fourier-side argument; at the second harmonic, other effects at order
  `e^(-2 lambda/3)` may enter: the second-order (in the perturbation) correction to the
  first-harmonic channel, which is *absent* at equal masses (odd harmonics vanish), but also
  the secular and inner-pair corrections to `Omega`, which shift `Omega`, hence the exponent
  `2 lambda/3`; a relative shift `delta` moves the prefactor by `e^(O(delta lambda))`, so even a
  small `delta` matters. This is **not shown**.
- Spatial (non-coplanar) case: the angular factor changes (inclination weights), and the
  polar-band subtree H handles that regime elsewhere. Not done.
- The sum over `l >= 4` is controlled only term by term (section 6).
- Whether the scattering maps have a nondegenerate twist, and the isolating block, are outside
  this lemma.

## 9. Verdict and the sorries

- `c != 0`. **Channel (1) is not dead at the Melnikov level.** The answer for the statement is
  `c = (16 sqrt(pi)/3) Omega^(3/2)`, `a = 3/2` (in `Theta`, `mu_o = 1`), with relative correction
  `-(sqrt(pi)/4)(Omega Theta^3)^(-1/2) + O(Theta^-3)` from the quadrupole alone, and `O(Theta^-1)`
  with the hexadecapole. The task's `O(Theta^-1/2)` is true but not sharp here.
- Not by residues; the proof is a steepest-descent integral with a pole at the saddle,
  `J_4 = Gamma(-3/2) = 4 sqrt(pi)/3` (Hadamard finite part: the residue of `t^-4 e^(-t^2)` at 0 is
  zero, so for this harmonic the pole term is not a residue at all).
- Sorry 1: the remainder estimate of section 5 as an analytic fact (written in the md, checked
  by float; the program cannot integrate).
- Sorry 2: the sum over `l >= 4` and the step from the Melnikov integral to the real splitting
  (section 8).
- Everything algebraic is exact and passes: the change of variable, the saddle expansion, the
  real-part formula, the `J_n` recursion, the multipole constants.

If the question is whether the second harmonic of the quadrupole supports a transversality
estimate at its own exponential order: the Melnikov coefficient is nonzero, real, with
`L(gamma) = L^[0] + 2 N2 I_2 cos 2 gamma + ...`, so its critical points in `gamma` are
nondegenerate (4 per `2 pi`). What remains is section 8, first bullet. That bullet is the real gap.
