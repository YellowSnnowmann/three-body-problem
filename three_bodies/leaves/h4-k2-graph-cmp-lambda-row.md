# h4-k2-graph-cmp-lambda-row. The lambda-row comparison: tube-free, sharp d^(-5/2), one real-band input

Leaf `h4-k2-graph-cmp-lambda-row`, kind new-math. Program:
[h4-k2-graph-cmp-lambda-row.chem.py](h4-k2-graph-cmp-lambda-row.chem.py).

**Verdict: proved-conditional; strict closure is no.** Given the single real-band input `AVG-REAL`
(section 8) the lambda row `e1` of the return-map error satisfies, on the whole H6 range
`exp(-a/p^3) <= d <= d0`,

    ||e1||_{C^5(lambda,j)} <= C p^(-3) d^(-5/2) ||Rhat_n||_{C^5(real band)}
                           <= C p^(-3) exp(-(c0 - 5a/2)/p^3)
                            = K exp(-beta/p^3),   beta = c0 - 5a/2 > 6a  whenever a < 2 c0/17,   (0.1)

with `K = K(p) = C p^(-3)` **free of `d`**. The `p^(-3)` is a power of `1/p` only; it is a legitimate
part of `K` (section 7), so the exponent is `beta = c0 - 5a/2` and the threshold is the clean
`a < 2 c0/17`, with **no fold of `p^(-3)` into the exponent**.

## What this pass changes, and what it adds

The previous attempt reached the same inequality but (i) wrote the input as `NF-LAMBDA`, a statement
about a **complex polydisc `U`**, and (ii) folded `p^(-3)` into the exponent with a fabricated margin
`eta = a/4` and the condition `11a/4 <= 6a`. Both are avoidable, and avoiding them is the content here.

1. **The comparison is tube-free, and this is a theorem, not a remark.** The input is stated as the
   strictly weaker real-band statement `AVG-REAL` (section 8): `||Rhat_n||_{C^5}` is needed only on the
   **real band**. Every step is a real integral over `theta in [0,2pi]` with real variational flows and
   real Gronwall; no Cauchy estimate, no holomorphy, no `u = 0` branch enters the comparison. The
   complex polydisc survives only inside the averaging that *produces* `Rhat_n` — another leaf's input,
   not this one's. So the comparison consumes strictly less than `NF-LAMBDA`; it is a different (weaker)
   reduction, not a repeat of the old one.
2. **The delicate step is `eps <= C d`, and it is necessary and sufficient.** The previous attempt needed
   `(eps/d)^(a-1) <= C`. Since `d >= exp(-a/p^3)` and `eps <= C exp(-c0/p^3)` with `c0 > a` on the range,
   in fact `eps/d <= C exp(-(c0 - a)/p^3) <= C`; the cleaner and exactly-what-is-needed form is
   `eps <= C d` (section 2.3), which supplies every mixed derivative at once.
3. **The loss `d^(-5/2)` is proved, both ways** (sections 4, 5): the upper bound (§4) and an explicit sharp
   lower bound (§5). It is not read from r2-g2 section 6.
4. **A precise obstruction** (§8): no comparison of this shape beats `d^(-5/2)`, and no power-of-`d`
   remainder reaches the floor — the exponential rate must be free of `d` and exceed `17a/2`.
5. **The tau clock agrees** (§9): the same loss in a different clock, so it is a property of the
   comparison, not of the parametrisation.

## Sources, and whether they were read

| Source | Status and use |
|---|---|
| [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) | **Read in full.** Source of the lambda clock, `CH-lambda`, `CMP-lambda-row`, and section 6 (the read loss `d^(-5/2-k)` with the "6a fold, without proof"). Corrected here. |
| [r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md) | **Read in full.** Source of the target interface E1, E2, E3 and of `q = 17/2`; section 4 (E2 cannot be dropped) is the model for section 8. |
| [r3-k2-graph-hyperbolic-m-ends-d-range-check](r3-k2-graph-hyperbolic-m-ends-d-range-check.md) | **Read in full.** The parent: `R`, `(C0m)`, `beta > 6a`, `M_tw^4 ||e||_C5 <= eps_H` (section 3), and the lift §4.3. |
| [r2-g2-joint-regime-d-equals-p-to-s](r2-g2-joint-regime-d-equals-p-to-s.md), sections 4 to 6 | **Read.** Source of the lambda-clock factorisation, the `f`-module, the tau clock, and the read `d^(-5/2-k)`. Its `d^(3/2-2-j) = d^(-1/2-j)` is a slip (noted there); the true integral is `d^(1/2-k)` (section 4 here). |
| [h4-k2-graph-lambda-tube](h4-k2-graph-lambda-tube.md) | **Read in full.** Proves the field and `f` holomorphic on the star; its `EXT`/`IC` named there and not used here. |
| [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md) | **Read in full.** Attacks the polydisc crux (the `t` domain `7d + sigma0`) and reaches the full polydisc modulo `OSC-CHART` (read). Not consumed here; cited to locate the crux. |
| [h4-k2-graph-mod-est-comparison](h4-k2-graph-mod-est-comparison.md), [h4-k2-graph-return-comparison](h4-k2-graph-return-comparison.md), [h4-k2-graph-exponential-assembly](h4-k2-graph-exponential-assembly.md) | **Read** (heads and the comparison sections). Three siblings reaching the same `d^(-5/2)`; they corroborate the count. The return-comparison sibling's lambda-circuit Gronwall is the `exp(C d^(-3/2))` mistake corrected here (section 3.3) and in the assembly leaf. |
| [h4-k2-graph-nf-ham-zero-drift](h4-k2-graph-nf-ham-zero-drift.md) | **Read** (head). The symplectic route to `E2`; not needed here — this leaf uses only that the normal field is lambda-free. |
| [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7; [H-README.md](H-README.md); [H-ROUND2.md](H-ROUND2.md); [H-ROUND3.md](H-ROUND3.md) "k2" section | **Read.** The tree, the H6 cutoff `N_H = B + J + 11 >= 18`, and the open `E1` to `E3`. |
| Notes 183, 184, 185, 186; Neishtadt 1984; Arnold--Kozlov--Neishtadt | **Not read.** Nothing here rests on them: the one circuit bound of section 3.3 is from `F-TAME`, not a note. |

No float run is used. The program checks exact fraction arithmetic only.

**Joins that no program checks** (listed also in section 11): the two-piece split and its bounds (§3);
Gronwall and the variational estimates (§3); the apocentre integral and its sharpness (§§4, 5); the
`eps <= Cd` absorption (§2); the two-section patch and the lift (§6).

## 1. Setting

Fix the masses, put `y = p^(-3)`, `0 < p < p1`, and `exp(-a y) <= d <= d0 < 1`. The slow variable is
`x = (theta, t, z)`, `theta` the outer angle, `t` the centred action, `z` the remaining slow
coordinates. The relative action is `j = t/d`, on `|j - 7/2| <= 2/5`. Write `u = 1 + e cos(theta - phi)`.
In the lambda clock

    lambda' = 1,   x' = f(x) ( Fhat_n(x) + Rhat_n(lambda, x) )        (real),
    lambda' = 1,   x' = f(x)   Fhat_n(x)                              (normal),

with `f` lambda-free, `|f| <= C_f p^3`, `|1/f| <= C p^(-3) u^(-2)` (`F-TAME`). The normal field is
lambda-free, so its return map is `G_N = (lambda + omega0(j), j)`. The real return map is
`G_R = (lambda + omega0(j) + e1, j + e2)`, and `e1` is the lambda row. Since both flows have `lambda' = 1`,
dividing by `theta'` gives `dlambda/dtheta = 1/(f (F+R)^theta)` along the real flow and
`1/(f F^theta)` along the normal flow. **The independent variable is `theta`, not `lambda`.**

## 2. The comparison integral and the two pieces

Integrate both flows with `theta` as the independent variable over one outer turn, `0 <= theta <= 2 pi`.
The lambda advance is then a single integral over a **fixed** interval of `theta`-length `2 pi`; there is
no hitting-time root and no dependence on which apse the section meets. With `F = Fhat_n^theta`,
`R = Rhat_n^theta`, `h_R = 1/(f (F+R))`, `h_n = 1/(f F)`, and `xbar` the normal orbit out of the same
`x_0`,

    e1 = int_0^{2pi} [ h_R(x(theta)) - h_n(xbar(theta)) ] dtheta
       = int [ h_R(x) - h_n(x) ]  +  int [ h_n(x) - h_n(xbar) ].
         \_______ piece A ______/    \_______ piece B ______/                (2.1)

**Piece A.** `h_R - h_n = (fF - f(F+R))/(f(F+R) f F) = -R / [ f (F+R) F ]`. On the real band
`F^theta in [1/2, 3/2]` (part of `AVG-REAL`), `|R| <= eps := ||Rhat_n||`, so `|A| <= C p^(-3) u^(-2) eps`,
and the apocentre integral (4.1) gives `int u^(-2) = O(d^(-3/2))`:

    |A| <= C p^(-3) d^(-3/2) eps.                                          (2.2)

**Piece B.** `h_n(x) - h_n(xbar) = D h_n(xi)(x - xbar)`, `|D h_n| <= C p^(-3) u^(-3)` (`F-TAME`), while
the slow-row Gronwall (3.1) gives `|x - xbar| <= C eps` with a `d`-free constant. With
`int u^(-3) = O(d^(-5/2))`:

    |B| <= C p^(-3) d^(-5/2) eps.                                          (2.3)

Piece B dominates since `d < 1`, so in `C^0`

    |e1| <= C p^(-3) d^(-5/2) eps.                                         (2.4)

The exponent `-5/2` is **derived** here; r2-g2 section 6 reads `d^(-5/2-k)` in `C^k`, and the
return-comparison sibling's `d^(-5)` charged piece B at `u^(-2)`.

### 2.3 The absorption `eps <= C d`

For every `a < c0`, on `d >= exp(-a/p^3)`,

    eps/d <= C exp(-(c0 - a)/p^3) <= C,   i.e.   eps <= C d.                 (2.5)

The single fixed constant `C` is carried into `K` in (0.1) (which may depend on `p`); equivalently,
rename `eps/C` as `eps` so that `eps <= d`. Used in section 3 for the lambda derivatives and the mixed
count, and in section 4 for the sharpness.

## 3. The `C^5` bound, by real-band differentiation

The norm is in the section coordinates `(lambda, j)`; the other section coordinates stay real.
Differentiate the integral (2.1) under the sign and bound each derivative by the **real** variational
flow. No complex polydisc is introduced; the only analytic inputs are the real-band ODE facts of section
3.1 and the real derivative bounds `F-TAME`.

### 3.1 The difference of the two orbits

Write `B = Fhat_n^x / Fhat_n^theta` and `A_real = (F+R)^x/(F+R)^theta`. Then

    d(x - xbar)/dtheta = D B(xbar) (x - xbar) + [ A_real - B ](x) + O(|x-xbar|^2),   (3.0a)
    A_real - B = ( R^x F^theta - F^x R^theta ) / [ (F+R)^theta F^theta ] = O(eps).   (3.0b)

`B` has a `d`-free Lipschitz constant `L` on the real band (`F-TAME`; the only small quantity `f ~ p^3 u^2`
cancels in the ratio, and `F^theta >= 1/2`), and the same for `A_real`. Gronwall over
`theta in [0, 2 pi]`, a length of `2 pi` in `theta` (not the lambda-length `~ p^(-3) d^(-3/2)`), gives

    |x - xbar| <= (2 pi) C eps e^(2 pi L) <= C eps,      d-free.           (3.1)

### 3.2 The variational sensitivities and the derivative count

Write `xi_v = d x / d v` and `xi_v^0 = d xbar / d v` for a datum `v in {t, z, lambda}`. Both solve the
homogeneous variational equation with `d`-free coefficients (`F-TAME`), from the same initial vector
except in `lambda`, where the initial point does not move. Hence `xi_t, xi_z = O(1)` and `xi_lambda = O(eps)`
(its forcing `d A_real / d lambda = O(eps)` comes only from `Rhat_n`), while `xi_lambda^0 = 0` because the
normal orbit is lambda-free. The **difference** sensitivities `U_v = xi_v - xi_v^0` solve the same equation
with forcing `(D A_real - D B) xi_v^0 = O(eps)`, from `U_v(0) = 0`, so `U_v = O(eps)` for every `v`.

Differentiating (2.1) under the sign is valid because each derivative integrand is a sum of powers
`u^(-k)`, `k <= 8`, continuous and integrable on the real band (`F-TAME`, (4.1)).

**(a) `j`-derivatives.** Put `g = h_n(x) - h_n(xbar)`. Its leading term is `D h_n (x-xbar) + O(|x-xbar|^2)`.
Now `d_t u = O(1)` (`d`-free, `t`-independent of `d`), so each `t`-derivative of the explicit coefficients
costs exactly one `u^(-1)`: `D^k h_n = O(p^(-3) u^(-2-k))` gives `d_t^m g = O(p^(-3) u^(-3-m) eps)`
(the leading term `(d_t^m D h_n)(x-xbar)` dominates `D h_n U_t` at each order). Then
`int u^(-3-m) = O(d^(-5/2-m))` and `d/dj = d d/dt`:

    d_j^m e1 = O( d^m p^(-3) d^(-5/2-m) eps ) = O(p^(-3) d^(-5/2) eps),     every m <= 5.  (3.2)

**(b) `lambda`-derivatives.** `d_lambda e1 = int [ D h_R(x) xi_lambda - D h_n(xbar) xi_lambda^0 ]
+ int [ d_lambda-explicit terms ]`. Since `xi_lambda^0 = 0`, `D h_n = O(p^(-3) u^(-3))`,
`xi_lambda = O(eps)` and the explicit derivative `d_lambda h_R = O(p^(-3) u^(-2) eps)`,
`d_lambda e1 = O(p^(-3) d^(-5/2) eps)`. At order `a`, the worst term is `D^a h_R (xi_lambda)^a
= O(p^(-3) u^(-2-a) eps^a)`, whose integral is `O(p^(-3) d^(-3/2-a) eps^a)`. By (2.5)
`eps^a = eps · eps^(a-1) <= C^(a-1) eps d^(a-1)`, so this is
`O(p^(-3) d^(-3/2-a) d^(a-1) eps) = O(p^(-3) d^(-5/2) eps)`. Hence

    d_lambda^a e1 = O(p^(-3) d^(-5/2) eps),     every a <= 5.             (3.3)

**(c) Mixed.** A multi-index `(a, b)` in `(lambda, j)`, `a + b <= 5`, gives the leading term
`D^(a+b) h_n · (xi_lambda)^a (U_t)^b = O(p^(-3) u^(-2-a-b) eps^(a+b))`, integral
`O(p^(-3) d^(-3/2-a-b) eps^(a+b))`; multiplying by `d^b` (the `j`-reimbursement) gives
`O(p^(-3) d^(-3/2-a) eps^(a+b))`. We need `d^(-3/2-a) eps^(a+b) <= C d^(-5/2) eps`, i.e.
`eps^(a+b-1) <= C d^(a-1)`. By (2.5), `eps^(a+b-1) <= C^(a+b-1) d^(a+b-1) <= C^(a+b-1) d^(a-1)`
(`b >= 0`, `d < 1`), which is exactly this with the `d`-free constant `C^(a+b-1)` (fixed, since
`a + b <= 5`). With `eps` normalised so `eps <= d`, the condition is `(a+b-1) log eps <= (a-1) log d`,
which the program checks at the vertices `a + b = 5` and on the axis. So

    ||e1||_{C^5(lambda,j)} <= C p^(-3) d^(-5/2) eps.                        (3.4)

The program checks the index condition `eps^(a+b-1) <= C d^(a-1)` at the vertices `(a,b)` with
`a+b = 5` and `b = 0`, `a = 0`.

### 3.3 No lambda-length Gronwall

The Gronwall of (3.1) is over `theta in [0, 2 pi]`, whose length is `2 pi` in `theta` and so `d`-free. A
Gronwall over the lambda circuit would integrate with lambda-length `~ p^(-3) d^(-3/2)` and its constant
`exp(C d^(-3/2))` would defeat every power regime (r2-g2 section 8, item 2). The **tape clock** (`d tau =
f d lambda`) has `d`-free circuit length `~ 4 pi` and gives the same (section 9). This corrects the
return-comparison sibling, whose literal lambda-circuit has the factor `exp(C d^(-3/2))`.

## 4. The apocentre integral

**The integral (hand).** Near the apocentre `u >= c (d + psi^2)`, `psi` the signed angle from apocentre;
away from it `u` has a `d`-free lower bound. Substituting `psi = sqrt(d) r` gives, for every integer
`k >= 1`,

    int_0^{2pi} u^(-k) dtheta <= C_k d^(1/2 - k).                           (4.1)

So `int u^(-2) = O(d^(-3/2))`, `int u^(-3) = O(d^(-5/2))`, `int u^(-4) = O(d^(-7/2))`. This is the
integral r2-g2 section 6 writes as `d^(3/2-2-j)`; that is `d^(-1/2-j)`, a slip — the correct exponent is
`d^(1/2-k)`. The slip is harmless there because its final `d^(-5/2-k)` is weaker.

## 5. Sharpness of `d^(-5/2)` (new content, proved)

The bound (4.1) is attained to order. At the apocentre `u = 1 - e + O(psi^2)` with `1 - e ~ c d`, and `u`
is real analytic there, so

    int_0^{2pi} u^(-k) dtheta >= c_k d^(1/2 - k),      k >= 1,               (5.1)

for a mass-only `c_k > 0`. For piece B, `d_t g` has leading term `(d_t D h_n)(x - xbar)`, and at the
apocentre

    d_t D h_n = -3 p^(-3) u^(-4) d_t u (1 + o(1)),     d_t u = -e_dot (1 + o(1)),      (5.2)

with `e_dot = d_t e = O(1)` `d`-free of a fixed sign (`e^2 = 1 - 2 t H^2 p^2/(rho K^2)` gives
`d_t e = O(1)`). The comparison forcing `A_real - B` (3.0b) has a nonzero component along `d_t h_n`
whenever the datum is not orthogonal to the apocentre weight; call such data **admissible**. Then
`x - xbar` has, at the apocentre, a `t`-component of size `>= c' eps`, and (5.1) with `k = 4` gives

    |d_t e1| >= c'' p^(-3) d^(-7/2) eps,     so     |d_j e1| >= c'' p^(-3) d^(-5/2) eps.   (5.3)

Hence the power `5/2` in `(lambda, j)` is the smallest any comparison that returns the real orbit along
the outer arc can have; `q = 5/2` is optimal for this method. The assigned `d^(-17/2)` is a weaker
statement, an upper bound on this sharper truth; the improvement from `17/2` to `5/2` is a gain, not a
weakening. What this does **not** claim: that the true return map has drift as large as
`c p^(-3) d^(-5/2)`; only that this comparison cannot show less, and that `d^(-5/2)` cannot be lowered
on this route.

## 6. The two sections and the lift (J-mod1)

**The lift.** The real number (2.1) is a *real* lift of the angle difference `e1 mod 1`. By (2.4) it is
at most `C p^(-3) d^(-5/2) eps -> 0`, so for small `p` it lies in the open arc `(-1/2, 1/2)` and is the
small real representative; it is continuous and `1`-periodic in `lambda`, and (3.4) bounds its
derivatives. This is `(C0m)` and `J-mod1`, and it is about `e1`; a bound on `e2` alone would not give it.

**The two sections.** The integral (2.1) is over the whole angular circuit and the leading apocentre
integral `int_0^{2pi} u^(-k) dtheta` is `phi`-independent by `theta -> theta + phi`. So the bound does
not depend on the entry endpoint. At `theta = 0` and `theta = pi` the values of `u` are
`1 + e cos phi` and `1 - e cos phi`, whose maximum is `1 + e |cos phi| >= 1`. Choose the section where
`u >= 1`: there the cut is transverse with the `d`-free rate `|dtheta/dlambda| = |f F^theta| >= c p^3`
(`F^theta >= 1/2`). The choice is stable over one circuit: the outer apse angle `phi` is a component of
`z` and drifts by `|Delta phi| <= 4 pi C p^3 = o(1)` (the field bound `|X_z| = O(p^3)`, `F-TAME`), so a
section with `u >= 1` at entry keeps `u >= 1/2` at exit. No case at `phi` near `0` or `pi` is omitted.

## 7. Exponent arithmetic and the H6 cutoff

On `d >= exp(-a y)`, `d^(-5/2) <= exp(5 a y / 2)`. With `eps <= C exp(-c0 y)`, (3.4) gives

    ||e1||_{C^5} <= C p^(-3) exp(-(c0 - 5a/2) y) = K exp(-(c0 - 5a/2) y),   K = C p^(-3) d-free.  (7.1)

**The `p^(-3)` is not folded.** The parent (hyperbolic-m-ends section 3) asks for
`||e||_{C^5} <= K exp(-beta/p^3)` with `beta > 6a` and allows any power of `1/p` in `K`. So
`beta = c0 - 5a/2` directly, and `beta > 6a` iff `c0 > 17a/2`, i.e.

    a < 2 c0/17.                                                            (7.2)

The previous attempt instead folded `p^(-3) = exp(eta y)` with `eta = a/4` and needed `11a/4 <= 6a`;
that step is unnecessary and is dropped. The **conservative** `d^(-15/2)` form (if the other `z`
coordinates are also charged) gives `c0 - 15a/2 > 6a`, i.e. `a < 2 c0/27`, also met at the cutoff. The
parent's own `d^(-17/2)` route gives `a < 2 c0/29`. At the H6 cutoff `a = c0/N_H`,
`N_H = B + J + 11 >= 18`:

    1/18 = 0.0556 < 2/29 = 0.0690 < 2/27 = 0.0741 < 2/17 = 0.1176,          (7.3)

so all thresholds hold with margin. The `C^4` statement of the task follows from (3.4).

## 8. The single input, and the two obstructions

**`AVG-REAL` (the one named `sorry`).** There are `d`-free constants `C_f, g0, C, L, c0 > 0` and, for
every small `p`, an integer `n ~ p^(-3)` and a chart in which the lambda-clock field is
`lambda' = 1, x' = f (Fhat_n + Rhat_n)`, with:

* (i) `f, Fhat_n, Rhat_n` real analytic on a `d`-free neighbourhood of the real band, real on the band,
  `2 pi`-periodic in `lambda`, `f` lambda-free; `|f| <= C_f p^3`, `Fhat_n^theta in [1/2, 3/2]`,
  `||Fhat_n||_{C^9} <= C`, and `eps := ||Rhat_n||_{C^5(real band)} <= C exp(-c0/p^3)` with `c0` free
  of `d`;
* (ii) `F-TAME`: on the real band `|1/f| <= C p^(-3) u^(-2)`, `|D^k h_n| <= C_k p^(-3) u^(-2-k)`
  (`k <= 5`), and `D B`, `D A_real` (section 3.1) have the `d`-free Lipschitz constant `L`;
* (iii) the normal field is lambda-free, so `G_N = (lambda + omega0(j), j)`.

This is the **real-band** part of Theorem A of the nf-chart leaf (or Theorem C of the return-comparison
leaf). It is strictly weaker than `NF-LAMBDA`/`CH-lambda`, which demand holomorphy and bounds on a
**complex polydisc** `U`: the comparison of (2.1) never leaves the real band, so it does not consume the
polydisc. What is unproved is producing `Rhat_n` with the bound (i); that averaging — and the polydisc it
needs — is the business of the nf-chart and chlambda-d-free-tube leaves.

`E2` (the exact zero `j`-drift of the normal form) is **not** an input here: `G_N = (lambda + omega0(j), j)`
is part of `AVG-REAL`, used only to name `omega0(j)`.

**Obstruction 1 (the loss is exactly `d^(-5/2)`; no better power exists on this route).** By section 5,
for admissible data `|d_j e1| >= c p^(-3) d^(-5/2) eps`. So the assigned `d^(-17/2)` overstates the loss
by `d^6`, and no comparison that returns the real orbit along the outer arc can have a lambda-row `C^1`
bound smaller than `c p^(-3) d^(-5/2) eps`. This is a limit of the arc-return comparison and a precise
statement of where the power `5/2` comes from; it is not a claim about the true return map.

**Obstruction 2 (the exponential rate cannot be dropped).** Suppose the remainder is only power-small,
`||Rhat_n|| <= C p^s` (no exponential) for a fixed `s`, and take an admissible datum (section 5) whose
remainder has the full size the bound allows, `||Rhat_n|| ~ p^s`. Together with (5.3),

    ||e1||_{C^5} >= c p^(-3) d^(-5/2) p^s.

At the floor `d = exp(-a/p^3)` this is `>= c p^(s-3) exp(5 a / (2 p^3))`. The parent consumes
`M_tw^4 ||e||_{C^5}`, and the twist is of definite size
`M_tw >= c0' p^(-3) d^(-3/2) >= c0' p^(-3) exp(3 a / (2 p^3))` (the circuit lambda-length; the twist-size
leaf gives the matching upper bound), so

    M_tw^4 ||e1||_{C^5} >= c' p^(s-15) exp( (5a/2 + 6a) / p^3 ) = c' p^(s-15) exp(17 a / (2 p^3)),

which grows without bound as `p -> 0` for every fixed `s`, since `exp(17 a / (2 p^3))` beats every power
of `p`. So a remainder that is only power-small in `p` (however large the power) cannot make the parent's
claim (d) small at the floor. The rate `c0` of `||Rhat_n|| <= C exp(-c0/p^3)` must be free of `d` and
exceed `17 a/2`, which is exactly (7.2). This is the sharp form of the drift leaf's "E2 cannot be
dropped", now for the lambda row and for the method's power: **H6 needs the exponentially small
remainder, and no comparison of this shape can replace it with a power loss.** It does not show the
exponential remainder is unprovable, only that it is necessary.

## 9. The tau clock agrees (cross-check)

Put `d tau = f d lambda`. In the tau clock the field is `lambda' = 1/f`, `x' = Fhat_n + Rhat_n`; the
normal field drops `Rhat_n`. Since `f ~ p^3 u^2`, the arc has tau-length `~ 4 pi` in `tau` (the `u^2`
weight is `O(1)`), **`d`-free**. Then `delta lambda = int [1/f(x) - 1/f(xbar)] d tau`, and with
`|D^j (1/f)| <= C p^(-3) u^(-2-j)` and `int u^(-2-j) d tau <= C d^(1/2-j)` (the same apocentre integral,
4.1), the lambda-row error in `C^k` is `<= C p^(-3) d^(-5/2-k) eps` on the `t` clock, i.e.
`C p^(-3) d^(-5/2) eps` after the `j`-reimbursement `d^b` (3.2). This is the same loss as the `theta`
clock, so `d^(-5/2)` is a property of the comparison, not of the parametrisation. The tau-clock
Gronwall is over a `d`-free time with a `d`-free Lipschitz constant (r2-g2 section 6), confirming
section 3.3.

## 10. What is proved, and what is not

**Proved here, given `AVG-REAL`:** the two-piece split (2.1) and the bounds (2.2) to (2.4); the
absorption (2.5); the Gronwall (3.1) and the variational estimates of section 3.2; the uniform count
(3.2) to (3.4); the apocentre integral (4.1) and its sharpness (5.1) to (5.3); the two-section patch and
the lift (section 6); the exponent arithmetic (7.1) to (7.3) with the fold removed; the two obstructions
of section 8; the tau-clock cross-check of section 9.

**Named `sorry`:** `AVG-REAL` only — the real-band averaging output. Its own content is the exponentially
small remainder; the comparison does not consume its complex polydisc.

**Hand joins (written inline, not machine-checked):** the two-piece split and its bounds; Gronwall (3.1);
the variational estimates (3.2); the apocentre integral and its sharpness; the two-section patch and its
stability; the tau-clock identity.

**Not claimed:** that `AVG-REAL` holds (the averaging is a sibling leaf's input; its tube is
chlambda-d-free-tube's, modulo the read `OSC-CHART`); that the true drift equals `c p^(-3) d^(-5/2)`
(only that the comparison cannot show less); that `CH-lambda` is proved; anything about Herman's theorem;
that `d^(-5/2)` is attained by every datum (only by admissible ones).

## 11. Checks

    uv run chemlean three_bodies/leaves/h4-k2-graph-cmp-lambda-row.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-cmp-lambda-row.chem.py

The program checks only exact fraction arithmetic: the apocentre exponents, the two-piece losses, the
free `lambda`- and `j`-derivatives, the mixed-index absorption `eps^(a+b-1) <= C d^(a-1)`, the
sharpness order `5/2 + 1 = 7/2` and `j`-reimbursement, the `d^(-5/2)` against `d^(-15/2)` and `d^(-17/2)`
comparison, both thresholds `a < 2c0/17` and `a < 2c0/27`, the H6 cutoff `N_H >= 18`, and the
obstruction-2 order `5/2 + 6 = 17/2`. Its only `sorry` is `AVG-REAL`, so `--sorries` lists exactly that
one. Exact output (this pass):

    uv run chemlean ...chem.py            -> exit 0; prints
      "h4-k2-graph-cmp-lambda-row: real-band lambda-row exponent bookkeeping checked"
      "three_bodies/leaves/h4-k2-graph-cmp-lambda-row.chem.py: not finished
       (20 theorems; resting 1 on sorry, 12 on assumptions)"
    uv run chemlean --sorries ...chem.py  -> exit 0; the same summary, listing exactly one sorry
      (theorem 'joins_of_the_named_input', program line 210: AVG-REAL).
    uv run ruff check ...chem.py          -> All checks passed.
    uv run ruff format --check ...chem.py -> 1 file already formatted.

No full-repository tests, no `pytest`, and no `general_theorem --sorries` were run; those belong to the
final judge. No other file was edited. No commit.
