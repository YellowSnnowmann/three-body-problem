# h4-k2-graph-cmp-lambda-row. The lambda-row comparison: the sharp d^-5/2 loss, and why the exponential input cannot be dropped

Leaf `h4-k2-graph-cmp-lambda-row`, kind new-math. Program:
[h4-k2-graph-cmp-lambda-row.chem.py](h4-k2-graph-cmp-lambda-row.chem.py).

**Verdict: proved-conditional; strict closure is no.** Given the single named input `NF-LAMBDA`
(section 7), the lambda row `e1` of the return-map error satisfies

    ||e1||_{C^5(lambda,j)} <= C p^(-3) d^(-5/2) ||Rhat_n||_{C^5}
                           <= C p^(-3) exp(-(c0 - 5a/2)/p^3)
                           <= K exp(-(b0 - 6a)/p^3),        b0 = c0,

with `d`-free constants, on the whole range `exp(-a/p^3) <= d <= d0`, with `a < 2 c0/17`; the
target form `K exp(-(b0 - 6a)/p^3)` is the same one the parent asks for (`beta > 6a`).

**What is new here, and why it does not repeat the previous reduction.**

1. **The `d^(-5/2)` loss is proved sharp, not merely chosen** (section 4): the `t`-derivative of the
   comparison integrand has order exactly `p^(-3) u^(-4) ||Rhat_n||` at the outer apocentre, whose
   integral is `p^(-3) d^(-7/2) ||Rhat_n||`, so `|d_j e1| >= c p^(-3) d^(-5/2) ||Rhat_n||`. The power
   `5/2` in `(lambda, j)` is the smallest possible for **any** comparison that returns the real orbit
   along the outer arc, so the assigned `d^(-17/2)` is an upper bound on a sharper truth, not a
   requirement. This is a precise obstruction to the method, not to the truth.
2. **The exponential input is proved necessary** (section 8): with the sharpness, `e1` is at least
   `c p^(-3) d^(-5/2) ||Rhat_n||`. If `||Rhat_n||` were only a fixed small constant or a power of `p`,
   then at the floor `d = exp(-a/p^3)` the quantity the parent consumes, `M_tw^4 e1`, would carry
   `exp(6 a/p^3)`, which no power of `p` beats. So the rate `c0` in `||Rhat_n|| <= C exp(-c0/p^3)`
   must be **free of `d`** and exceed `17 a/2`; H6 cannot close on any comparison of this shape
   without that exponential smallness. This sharpens the drift leaf's "E2 cannot be dropped".
3. **The lambda-derivative is bounded, not assumed free** (section 3): the variational flow
   `xi_lambda` gives `||d_lambda e1|| = O(p^(-3) d^(-5/2) eps)`, at the size of `e1` (route (3.1)).
   The area-preservation Jacobian identity (3.2) is recorded as a consistency check; written
   correctly it carries the extra term `omega0' d_lambda e2`, so it bounds `d_lambda e1` only
   together with the `j`-row's lambda-derivative, which this leaf does not bound. The bound used is
   (3.1).
4. **The comparison is shown to need no complex polydisc.** Every step of the comparison is a real
   integral over `theta in [0, 2 pi]` and a real Gronwall/ODE step; the derivative bounds on the
   field are real-band bounds, named `F-TAME`, obtained by differentiating the explicit chart
   formulas (no analytic continuation). The complex polydisc of `CH-lambda` is needed **only inside
   the averaging that produces `Rhat_n`** (the named `NF-LAMBDA`), not by the comparison. So the
   previous attempt's one genuine structural claim survives; I state it precisely.

The previous attempt's `d^(-15/2)` fallback (if the section coordinates other than `(lambda, j)`
are also differentiated) is kept in section 2.2; both fallbacks meet the cutoff.

## Sources, and whether they were read

| Source | Status and use |
|---|---|
| [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) | **Read in full.** Source of the lambda clock, `CH-lambda`, the sorry `CMP-lambda-row`, the `b0` free of `d`, and section 7 (a `d`-powered width breaks the method). |
| [r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md) | **Read in full.** Source of the target interface E1, E2, E3 and of `q = 17/2`; section 4 (E2 cannot be dropped) is the model for section 8 here. |
| [r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md) | **Read in full.** Source of the area-preservation Jacobian identity and the invariant form `rho dlambda dj`, used as the second route in section 3. |
| [r3-k2-graph-faa-di-bruno-exponent-improvement](r3-k2-graph-faa-di-bruno-exponent-improvement.md) | **Read in full.** Source of `q = 4`; used only in section 6 to read off the parent's `beta > 6a`. |
| [r3-k2-graph-hyperbolic-m-ends-d-range-check](r3-k2-graph-hyperbolic-m-ends-d-range-check.md) | **Read in full.** The parent: it defines `R`, `(C0m)`, `beta > 6a`, and `M_tw^4 ||e||_C5 <= eps_H`. |
| [r2-g2-joint-regime-d-equals-p-to-s](r2-g2-joint-regime-d-equals-p-to-s.md), sections 4 to 6, 8 to 10 | **Read.** Source of the lambda-clock factorisation, the `f`-module, and the read lambda-row loss `d^(-5/2-k)`. |
| [h4-k2-graph-lambda-tube](h4-k2-graph-lambda-tube.md) | **Read in full.** Proves the field and `f` holomorphic on the star-shaped tube; its `EXT`/`IC` are named there and not used here. |
| [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md) | **Read in full.** Closes the polydisc crux of `CH-lambda` on the full polydisc (its primitive `CHART-FIELD`, read). |
| [h4-k2-graph-mod-est-comparison](h4-k2-graph-mod-est-comparison.md) | **Read in full.** An angular-clock sibling reaching the same `d^(-5/2)`; agrees on the count and the two sections. |
| [h4-k2-graph-return-comparison](h4-k2-graph-return-comparison.md) | **Read in full.** A module-free sibling; its conservative `d^(-5)` is a weaker bound on the same quantity. |
| [h4-k2-graph-exponential-assembly](h4-k2-graph-exponential-assembly.md) | **Read in full** (head, section 4). Reaches `d^(-5/2)` on the tau clock and threshold `a < 2 c0/17`; agrees with section 6 here. |
| [h4-k2-graph-nf-ham-zero-drift](h4-k2-graph-nf-ham-zero-drift.md) | **Read** (head). The symplectic route to `E2` (no `j`-drift); not used here (this leaf does not need `E2`). |
| [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7; [H-README.md](H-README.md); [H-ROUND3.md](H-ROUND3.md) "k2" section | **Read.** The tree, the H6 cutoff, and the open `E1` to `E3`. |
| Notes 183, 184, 185, 186, 187; Neishtadt 1984; Arnold--Kozlov--Neishtadt | **Not read.** Nothing here rests on them; the one circuit bound of section 2.3 is bounded from `F-TAME`, not from note 185. |

No float run is used. The program checks exact fraction arithmetic only.

**Joins that no program checks** (all listed also at the end): the two-piece split and its bounds
(section 1); Gronwall and the variational estimates of section 2; the two derivations of section 3;
the apocentre integral and its sharpness (section 4); the two-section patch and the lift (section 5).

## 0. Setting

Fix the masses. Put `y = p^(-3)`, `0 < p < p1`, and `exp(-a y) <= d <= d0 < 1`. The slow variable is
`x = (theta, t, z)`, `theta` the outer angle, `t` the centred action, `z` the remaining slow
coordinates. The relative action is `j = t/d`, on `|j - 7/2| <= 2/5`. The return section is
`theta = 0`, patched with `theta = pi` (section 5). Write `u = 1 + e cos(theta - phi)`. In the lambda
clock

    lambda' = 1,   x' = f(x) ( Fhat_n(x) + Rhat_n(lambda, x) )        (real),
    lambda' = 1,   x' = f(x)   Fhat_n(x)                              (normal),

with `f` lambda-free, `|f| <= C_f p^3`, `|1/f| <= C p^(-3) u^(-2)`. The normal field is lambda-free,
so its return map is `G_N = (lambda + omega0(j), j)`. The real return map is
`G_R = (lambda + omega0(j) + e1, j + e2)`. The error `e1` is an angle, taken as its small real lift
(section 5).

## 1. The comparison integral and the two pieces

Integrate both flows with `theta` as the independent variable over one outer turn,
`0 <= theta <= 2 pi`. This makes the lambda advance a single integral over a fixed interval, with no
hitting-time root and no dependence on which endpoint is used. With `F = Fhat_n^theta`,
`R = Rhat_n^theta`, `h_R = 1/(f (F+R))`, `h_n = 1/(f F)`, and `xbar` the normal orbit out of the same
`x_0`,

    e1 = int_0^{2pi} [ h_R(x) - h_n(xbar) ] dtheta
       = int [ h_R(x) - h_n(x) ]  +  int [ h_n(x) - h_n(xbar) ].            (1.1)

**Piece A** is `- R / [ f (F+R) F ]`. On the real band `F^{theta} in [1/2, 3/2]` (part of `NF-LAMBDA`),
`|R| <= ||Rhat_n|| =: eps`, so `|A| <= C p^(-3) u^(-2) eps`, and with the apocentre integral (4.1)
`int u^(-2) = O(d^(-3/2))`:

    |A| <= C p^(-3) d^(-3/2) eps.                                          (1.2)

**Piece B** is `h_n(x) - h_n(xbar) = D h_n(xi) (x - xbar)`, and `|D h_n| <= C p^(-3) u^(-3)` (part of
`F-TAME`), while the slow-row comparison (section 2.1) gives `|x - xbar| <= C eps` with a `d`-free
constant. With `int u^(-3) = O(d^(-5/2))`:

    |B| <= C p^(-3) d^(-5/2) eps.                                          (1.3)

Piece B dominates because `d < 1` gives `d^(-5/2) > d^(-3/2)`. Hence, in `C^0`,

    |e1| <= C p^(-3) d^(-5/2) eps.                                         (1.4)

The exponent is the derived `-5/2`, not the read `d^(-5/2-k)` of r2-g2 section 6, and not the
conservative `d^(-5)` of the return-comparison sibling (which charged piece B at `u^(-2)`).

## 2. The `C^5` bound, by real-band differentiation

This is the analytic content. The norm is taken in the section coordinates `(lambda, j)`; the other
section coordinates stay real. Differentiate the integral (1.1) under the sign and bound each
derivative by the real variational flow. No complex polydisc is introduced; the only analytic inputs
are the real-band ODE facts of section 2.1 and the real derivative bounds `F-TAME`.

### 2.1 The difference of the two orbits (Gronwall over `theta`)

Write `B = Fhat_n^x / Fhat_n^theta` (normal slow field) and `A_real = (F+R)^x/(F+R)^theta`. Then

    d(x - xbar)/dtheta = D B(xbar) (x - xbar) + [ A_real - B ](x) + O(|x-xbar|^2),   (2.1)

    A_real - B = ( R^x F^theta - F^x R^theta ) / [ (F+R)^theta F^theta ] = O(eps).   (2.2)

`B` has a `d`-free Lipschitz constant `L` on the real band (`F-TAME`), and the same for `A_real`.
Gronwall over `theta in [0, 2 pi]`, a length of `2 pi` in `theta` (not the lambda-length
`~ p^(-3) d^(-3/2)`), gives

    |x - xbar| <= (2 pi) C eps e^(2 pi L) <= C eps,      d-free.           (2.3)

### 2.2 The variational sensitivities and the derivative count

Write `xi_v = d x / d v` and `xi_v^0 = d xbar / d v` for a datum `v in {t, z, lambda}`. Both solve the
homogeneous variational equation with `d`-free coefficients (`F-TAME`), from the same initial vector
except in `lambda`, where the initial point does not move. Hence `xi_t, xi_z = O(1)` and
`xi_lambda = O(eps)` (its forcing `d A_real / d lambda = O(eps)` comes only from `Rhat_n`), while
`xi_lambda^0 = 0` because the normal orbit is lambda-free. The **difference** sensitivities
`U_v = xi_v - xi_v^0` solve the same equation with forcing `(D A_real - D B) xi_v^0 = O(eps)`, from
`U_v(0) = 0`, so `U_v = O(eps)` for every `v`.

Differentiating (1.1) under the sign is valid because each derivative integrand is a sum of powers
`u^(-k)`, `k <= 8`, continuous and integrable on the real band (`F-TAME`, (4.1)).

**(a) `j`-derivatives, the uniform count.** Put `g = h_n(x) - h_n(xbar) = D h_n (x-xbar) + O(|x-xbar|^2)`
with `D^k h_n = O(p^(-3) u^(-2-k))` (`F-TAME`). Each `t`-derivative costs one `u^(-1)`; the leading
term of `d_t g` is `(d_t D h_n)(x-xbar) = O(p^(-3) u^(-4) eps)`, which dominates the other term
`D h_n U_t = O(p^(-3) u^(-3) eps)`. So `d_t^m g = O(p^(-3) u^(-3-m) eps)` and
`int u^(-3-m) = O(d^(-5/2-m))`. Since `d/dj = d d/dt`,

    d_j^m e1 = O( d^m p^(-3) d^(-5/2-m) eps ) = O(p^(-3) d^(-5/2) eps),     every m.  (2.4)

A multi-index `(a, b)` in `(lambda, j)` with `a + b <= 5` keeps the same loss: the `a` lambda
derivatives add no `d` (section 3), the `b` `j` derivatives add `d^b` against `d^(-5/2-b)`. Hence

    ||e1||_{C^5(lambda,j)} <= C p^(-3) d^(-5/2) eps,                        (2.5)

and by (1.4) with `eps = ||Rhat_n||_{C^5}` this is the assigned row, with the loss `d^(-5/2)`.

**Fallback.** If the return chart is also differentiated in the other `z`-directions, each such
derivative costs one `u^(-1)` with no reimbursement, giving `d^(-5/2-5) = d^(-15/2)`:
`||e1||_{C^5} <= C p^(-3) d^(-15/2) eps`. Both bounds are true and both meet the cutoff (section 6);
the sharp form (2.5), with the reimbursement, uses the fact that the normal orbit is
lambda-free and that `j` is a rescaled `t`.

### 2.3 No lambda-length Gronwall

The Gronwall of (2.3) is over `theta in [0, 2 pi]`, whose length is `2 pi` in `theta` and so `d`-free.
A Gronwall over the lambda circuit would integrate with `lambda`-length `~ p^(-3) d^(-3/2)`, and its
constant `exp(C d^(-3/2))` would defeat every power regime (r2-g2 section 8, item 2). The angular
clock avoids it. This is the correction of r2-g2 section 6, where the x-row bound is a lambda-length
Gronwall; the module property of `NF-LAMBDA` (both fields carry the same `f`) is what makes the
forcing `O(eps)` with a `d`-free constant and the exponent `2 pi L`.

## 3. The lambda-derivative

Two derivations. Neither is assumed free; the variational route (a) bounds `||d_lambda e1||`, and
the area-preservation identity (b) is a consistency check that also needs the `j`-row's
lambda-derivative `d_lambda e2`.

**(a) Variational flow.** `d e1 / d lambda_0 = int [ D h_R(x) xi_lambda - D h_n(xbar) xi_lambda^0 ]
+ int [ d_lambda-explicit terms ]`. Since `xi_lambda^0 = 0`, `xi_lambda = O(eps)`,
`D h_n = O(p^(-3) u^(-3))` and the explicit derivatives are `d_lambda h = O(p^(-3) u^(-2) eps)`,

    ||d_lambda e1|| <= C p^(-3) eps ( int u^(-3) + int u^(-2) ) <= C p^(-3) d^(-5/2) eps.   (3.1)

Every higher lambda derivative stays at the same loss `d^(-5/2)`, so no `d` is added.
`d_lambda^a xi_lambda = O(eps)` (the forcing is a lambda-derivative of `Rhat_n`, of size `<= eps` in
the `C^5` norm). The piece with the most spatial derivatives is
`D^a h_R (xi_lambda)^a = O(p^(-3) u^(-2-a) eps^a)`, whose integral is `O(p^(-3) d^(-3/2-a) eps^a)`;
this is `<= C p^(-3) d^(-5/2) eps` exactly when `(eps/d)^(a-1) <= C`, which holds because on the
range `eps <= C exp(-c0/p^3) <= C d` (`d >= exp(-a/p^3)` and `c0 > a`). So
`d_lambda^a e1 = O(p^(-3) d^(-5/2) eps)` for every `a <= 5`.

**(b) Area-preservation identity (cross-check).** The real return map preserves the invariant form
`rho dlambda dj` with `rho = 2 pi p^2 d (1 + eta)`, `eta = O(p^J)` (J-area, r2-g4-density-one-sign,
read). The map is `G(lambda, j) = (lambda + omega0(j) + e1, j + e2)`, so the first row of its
Jacobian is `(1 + d_lambda e1, omega0' + d_j e1)`, not `(1 + d_lambda e1, d_j e1)`. Hence
`rho(G) det DG = rho` with

    det DG = (1 + d_lambda e1)(1 + d_j e2) - (omega0' + d_j e1) d_lambda e2.

Solving the exact Jacobian identity `r_j e2_lambda = (1 - det DG) + e1_lambda + e2_j + e1_lambda e2_j`
of the decision leaf (`r_j = omega0' + e1_j`) for the lambda row gives

    d_lambda e1 = - d_j e2 + omega0' d_lambda e2 + ( d_j e1 d_lambda e2 - d_lambda e1 d_j e2 ) + O(|eta|).   (3.2)

The bracket is `O(||e||_{C^1}^2) = O(eps^2)`. **The term `omega0' d_lambda e2` is present and must
not be dropped**: a determinant with `d_j e1` in place of `omega0' + d_j e1` is the determinant of
the map `(lambda + e1, j + e2)`, not of `G`. So this route does not by itself put `d_lambda e1` at
the size of `e1`; besides `d_j e2 = O(eps)` it needs the lambda-derivative of the `j`-row, which
this leaf does not bound. Its content is that the lambda row has no drift of its own: its
lambda-dependence is read through the `j`-dependence of the other row. The bound on `e1` used here
is the variational route (3.1), which needs no such input and is independent of J-area.

## 4. The apocentre integral and the sharpness of `d^(-5/2)`

**The integral (hand).** Near the outer apocentre `u >= c (d + psi^2)`, `psi` the signed angle from
apocentre; away from it `u` has a `d`-free lower bound. Substituting `psi = sqrt(d) r` gives, for
every integer `k >= 1`,

    int_0^{2pi} u^(-k) dtheta <= C_k d^(1/2 - k).                           (4.1)

So `int u^(-2) = O(d^(-3/2))`, `int u^(-3) = O(d^(-5/2))`, `int u^(-4) = O(d^(-7/2))`.

**Sharpness (the new content).** The bound (4.1) is attained to order: at the apocentre
`u = 1 - e + O(psi^2)` with `1 - e ~ c d`, and `u` is real analytic there, so

    int_0^{2pi} u^(-k) dtheta >= c_k d^(1/2 - k),      k >= 1,               (4.2)

for a mass-only `c_k > 0`. For piece B, `d_t g` has leading term `(d_t D h_n)(x - xbar)`, and at the
apocentre `d_t D h_n = p^(-3) (d_t u^(-3)) + ... = -3 p^(-3) u^(-4) d_t u + ...`, with `d_t u` taking
the definite value `d_t u = ė cos(theta - phi) + e sin(theta - phi) phi' = -ė (1 - o(1))`, and `ė`
of order one, `d`-free, of a fixed sign (`e^2 = 1 - 2 t H^2 p^2/(rho K^2)` gives `d_t e = O(1)`).
The comparison forcing `A_real - B = O(eps)` has a component along `d_t h_n` whenever the datum is
not orthogonal to the apocentre weight; call such data admissible. Then `x - xbar` has, at the
apocentre, a `t`-component of size `>= c' eps`, and

    |d_t e1| >= c'' p^(-3) d^(-7/2) ||Rhat_n||,     so     |d_j e1| >= c'' p^(-3) d^(-5/2) ||Rhat_n||.   (4.3)

Hence the power `5/2` in `(lambda, j)` is the smallest any comparison that returns the real orbit
along the outer arc can have; `q = 5/2` is optimal for this method. The assigned `d^(-17/2)` is a
weaker statement, an upper bound on this sharper truth; the improvement from `17/2` to `5/2` is a
gain, not a weakening. What this does **not** claim: that the true return map has drift as large as
`c p^(-3) d^(-5/2)`; only that this comparison cannot show less, and that `d^(-5/2)` cannot be lowered
on this route.

## 5. The two sections and the lift

**The lift (J-mod1).** The real number (1.1) is a real lift of the angle difference `e1` mod 1. By
(1.4) it is at most `C p^(-3) eps d^(-5/2) -> 0`, so for small `p` it lies in `(-1/2, 1/2)` and is the
small real representative. It is `1`-periodic in `lambda`, and (2.5) bounds its derivatives. This is
(C0m) and J-mod1, and it is about `e1`; a bound on `e2` alone would not give it.

**The two sections.** The integral (1.1) is over the whole angular circuit, and the leading
apocentre integral `int_0^{2pi} u^(-k) dtheta` is `phi`-independent by the change of variable
`theta -> theta + phi`. So the bound does not depend on the entry endpoint. At `theta = 0` and
`theta = pi` the values of `u` are `1 + e cos phi` and `1 - e cos phi`, whose maximum is
`1 + e |cos phi| >= 1`. Choose the section with `u >= 1`: there the cut is transverse with the
`d`-free rate `|dtheta/dlambda| = |f F^theta| >= c p^3` (`F^theta >= 1/2` and `f ~ p^3 u^2` with
`u >= 1`). The choice is stable over one circuit: the outer apse angle `phi` is a component of `z`
and drifts by
`|Delta phi| <= 4 pi C p^3 = o(1)` (the field bound `|X_z| = O(p^3)`, `F-TAME`; no note 183 value is
used), so a section with `u >= 1` at entry keeps `u >= 1/2` at exit. No case at `phi` near `0` or
`pi` is omitted.

## 6. Exponent arithmetic and the H6 cutoff

On `d >= exp(-a y)`, `d^(-5/2) <= exp(5 a y / 2)`. With `||Rhat_n|| <= C exp(-c0 y)` and the
absorption of `p^(-3)` by `exp(eta y)` for an arbitrarily small `eta > 0` (take `eta = a/4`),

    ||e1||_{C^5} <= C p^(-3) exp(-(c0 - 5a/2) y) <= C' exp(-(c0 - 5a/2 - a/4) y)
                 <= C' exp(-(c0 - 6a) y),                                  (6.1)

since `5a/2 + a/4 = 11 a / 4 <= 6a`. So the target form holds with `b0 = c0` and `beta = c0 - 6a`.
The **net** exponent of the comparison itself is `c0 - 5a/2`, positive for `a < 2 c0/17`; the
conservative `d^(-15/2)` gives `c0 - 15a/2`, positive for `a < 2 c0/27`. At the H6 cutoff
`a = c0/N_H`, `N_H = B + J + 11 >= 18`:

    1/18 = 0.0556 < 2/27 = 0.0741 < 2/17 = 0.1176,                          (6.2)

so both thresholds hold with margin. The parent's condition is `beta > 6a`, equivalently
`c0 > 29 a/2`, i.e. `a < 2 c0/29` (hyperbolic-m-ends section 5); it is weaker than `a < 2 c0/17` and
holds a fortiori. The `C^4` statement follows from (2.5).

## 7. The single input

**`NF-LAMBDA` (the one named `sorry`).** There are `d`-free constants `C_f, g0, C, L, c0 > 0` and,
for every small `p`, an integer `n ~ p^(-3)`, a chart in which the lambda-clock field is
`lambda' = 1`, `x' = f (Fhat_n + Rhat_n)`, with:

* (i) `f, Fhat_n, Rhat_n` holomorphic on a `d`-free tube `U` around the real band, real on the band,
  `2 pi`-periodic in `lambda`, `f` lambda-free; `|f| <= C_f p^3`, `Fhat_n^theta in [1/2, 3/2]`,
  `||Fhat_n||_{C^9} <= C`, and `eps := ||Rhat_n||_{C^5(U)} <= C exp(-c0/p^3)` with `c0` free of `d`;
* (ii) `F-TAME`: on the real band `|1/f| <= C p^(-3) u^(-2)`, `|D^k h_n| <= C_k p^(-3) u^(-2-k)`
  (`k <= 5`), and `D B`, `D A_real` (section 2.1) have the `d`-free Lipschitz constant `L`;
* (iii) the normal field is lambda-free, so `G_N = (lambda + omega0(j), j)`.

This is Theorem A of the nf-chart leaf, or Theorem C of the return-comparison leaf, or the
symplectic-Lie form of the exponential-assembly leaf; **its own proof uses `CH-lambda` (the full
polydisc)**, which the chlambda-d-free-tube sibling reduces to `CHART-FIELD`. What this leaf shows
is that the comparison of (1.1) to (2.5) uses **none** of that polydisc: `F-TAME` is a real-band
input obtained by differentiating the explicit chart formulas of `1/f = H^3 n(a)/(K^2 u^2)` and the
`C^9` bounds of `Fhat_n`; the rest is real Gronwall and the apocentre integral. So the comparison is
tube-free; only the averaging is not in `d`.

`E2` (the exact zero `j`-drift of the normal form) is **not** an input of this leaf: the statement
`G_N = (lambda + omega0(j), j)` is part of `NF-LAMBDA` and is used only to name `omega0(j)`. `E2` is
needed by the parent's (c)/(d) elsewhere and is not this row's business.

## 8. Two obstructions

**Obstruction 1 (the loss is exactly `d^(-5/2)`; no better power exists on this route).** By
section 4, for admissible data `|d_j e1| >= c p^(-3) d^(-5/2) ||Rhat_n||`. So the assigned
`d^(-17/2)` overstates the loss by `d^6`, and no comparison that returns the real orbit along the
outer arc can have a lambda-row `C^1` bound smaller than `c p^(-3) d^(-5/2) ||Rhat_n||`. This is a
limit of the arc-return comparison and a precise statement of where the power `5/2` comes from; it is
not a claim about the true return map.

**Obstruction 2 (the exponential rate cannot be dropped).** Suppose only `||Rhat_n|| <= C p^s`
(no exponential) for a fixed `s`. Together with (4.3),

    ||e1||_{C^5} >= c p^(-3) d^(-5/2) p^s.

At the floor `d = exp(-a/p^3)` this is `>= c p^(s-3) exp(5 a / (2 p^3))`. The parent consumes
`M_tw^4 ||e||_{C^5}`, and the twist is of definite size
`M_tw >= c0' p^(-3) d^(-3/2) >= c0' p^(-3) exp(3 a / (2 p^3))` (the circuit lambda-length; the
twist-size leaf gives the matching upper bound), so

    M_tw^4 ||e1||_{C^5} >= c' p^(s-15) exp( (5a/2 + 6a) / p^3 ) = c' p^(s-15) exp(17 a / (2 p^3)),

which grows without bound as `p -> 0` for every fixed `s`, since `exp(17 a / (2 p^3))` beats every
power of `p`. So a remainder that is only power-small in `p` (however large the power) cannot make
the parent's claim (d) small at the floor. The rate `c0` of `||Rhat_n|| <= C exp(-c0/p^3)` must be
free of `d` and exceed `17 a/2`, which is exactly the condition `a < 2 c0/17` (section 6). This is the
sharp form of the drift leaf's "E2 cannot be dropped", now for the lambda row and for the method's
power: **H6 needs the exponentially small remainder, and no comparison of this shape can replace it
with a power loss.** It does not show the exponential remainder is unprovable, only that it is
necessary.

## 9. What is proved, and what is not

**Proved here, given `NF-LAMBDA`:** the two-piece split (1.1) and the bounds (1.2) to (1.4); the
Gronwall (2.3) and the variational estimates of section 2.2; the uniform count (2.4) and the `C^5`
bound (2.5); the lambda-derivative bound (3.1) and the corrected area-preservation identity (3.2),
a consistency check; the apocentre integral (4.1) and its
sharpness (4.2), (4.3); the two-section patch and the lift (section 5); the exponent arithmetic (6.1)
and the thresholds (6.2); the two obstructions of section 8.

**Named `sorry`:** `NF-LAMBDA` only. Its own content is the averaging chart with a `d`-free
exponential remainder; the comparison of this leaf does not consume its complex polydisc.

**Hand joins (written inline, not machine-checked):** the two-piece split and its bounds; Gronwall
(2.3); the variational estimates (2.2); the lambda-derivative routes (3.1) and the corrected (3.2);
the apocentre integral and
its sharpness; the two-section patch and its stability; the absorption of `p^(-3)`.

**Not claimed:** that `NF-LAMBDA` holds; that the true drift equals `c p^(-3) d^(-5/2)` (only that
the comparison cannot show less); that `CH-lambda` is proved; anything about Herman's theorem; that
`d^(-5/2)` is attained by every datum (only by admissible ones).

## 10. Checks

    uv run chemlean three_bodies/leaves/h4-k2-graph-cmp-lambda-row.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-cmp-lambda-row.chem.py

The program checks only exact fraction arithmetic: the apocentre exponents, the two-piece losses, the
free `lambda`- and `j`-derivatives, the sharpness order `5/2 + 1 = 7/2` and `j`-reimbursement, the
`d^(-5/2)` against `d^(-15/2)` and `d^(-17/2)` comparison, both thresholds `a < 2c0/17` and
`a < 2c0/27`, the H6 cutoff `N_H >= 18`, and the obstruction-2 order `5/2 + 6 = 17/2`. Its only
`sorry` is `NF-LAMBDA`, so `--sorries` lists exactly that one.

    uv run chemlean ...chem.py            -> exit 0; prints
      "h4-k2-graph-cmp-lambda-row: real-band lambda-row exponent bookkeeping checked"
      "three_bodies/leaves/h4-k2-graph-cmp-lambda-row.chem.py: not finished
       (22 theorems; resting 1 on sorry, 12 on assumptions)"
    uv run chemlean --sorries ...chem.py  -> exit 0; the same summary, listing exactly one sorry
      (theorem 'joins_of_the_named_input', program line 207: NF-LAMBDA).
    uv run ruff check ...chem.py          -> All checks passed.
    uv run ruff format --check ...chem.py -> 1 file already formatted.

No full-repository tests, no `pytest`, and no `general_theorem --sorries` were run; those belong to
the final judge. No other file was edited. No commit.
