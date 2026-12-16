# R2-G6-R. Sorry A of r6: the averaging remainder at a circular limit

Serves `g6-r`. Kind: new math, proved by hand on top of exact identities that
[the program](r2-g6-r-circular-sorryA-averaging-remainder.totum.py) checks
(18 theorems, `--sorries` lists two: the value of the constant `C_A`, and the spatial case).

Status: **proved-conditional**. The planar theorem (section 0) is proved in full by hand,
with the hand joins listed below. It rests on the outer-orbit inputs (O1) to (O6), which are
proved by hand in r1 and in
[the sorry-B leaf](r2-g6-r-circular-sorryB-parabolic-outer-orbit.md). The remainder constant
`C_A` is an explicit finite formula (section 6) that is not evaluated. The statement of sorry A
as given is **ill-posed** (section 0.2): it needs a derivative bound on the outer angle.
The corrected statement is the theorem below. As a by-product the planar equal-mass sorry C
of r6 follows (section 7.1).

## Reading, joins, sources

| Source | Status |
| --- | --- |
| `r6-forced-eccentricity.md`, all; its `.totum.py` header and sorries | **read** |
| `r2-g6-r-circular-sorryB-parabolic-outer-orbit.md`, all | **read** |
| `r1-parabolic-asymptotics.md`, lines 195 to 245 (sections 5 and 6) | **read** (rest only via the sorry-B leaf) |
| `LEAF_B.md` (tree) and `leaves/README.md` (index lines on g6-r) | **read** |
| note 41 section 1 | the task says read. **I did not open it.** Its conventions are taken from r6 section 1 |
| Kozai 1962, Lidov 1962, Ford-Kaula-Tremaine 2000, Naoz 2016 | **not read.** Nothing rests on them |
| Banach 1938 (a symmetric multilinear form on a real Hilbert space has its norm on the diagonal) | quoted, **not read**; r1 uses it too (its join J1) |
| Legendre polynomial facts (`|P_k| <= 1`, Bernstein `|d/dg P_k(cos g)| <= k`) | textbook, **quoted, not read in a book** |

**Joins by reading (no program checks them).**

1. J1. r6's identities (1.1), (3.1), (3.2), the zero mean of the degree-3 force at `E = 0`
   (r6 section 4.3), and `f = G m3 [F(Y - a_m q) - F(Y + b_m q)]`. The program here re-checks
   only the new algebra (kinematics in `(h, E, phi)`, `Z0`, `Z1`, the sharp range, constants).
2. J2. The outer inputs (O1) to (O6) of section 2, from r1 and the sorry-B leaf (their joins).
3. J3. Every inequality and integral of sections 3 to 6, including the Gronwall step, the
   Lipschitz constants, and the bound `||D^k F|| <= sqrt2 (k+1)! |x|^(-k-2)` (section 3).
4. J4. Units: `kappa = G m = 1`, `a_inf = 1` (section 1). The passage back is by dimension.
5. J5. The float run of section 8 is evidence only. The script is a scratch file, not kept.

## 0. The statement

### 0.1 Setting and theorem

Planar. Masses `m1, m2, m3`, `m = m1 + m2`, `mu3 = m3/m`, `d = (m2 - m1)/m`, `q = x1 - x2`,
`kappa = G m`. `Y` is the third body minus the pair centre, `R = |Y|`, `w = e^(i theta)` the
direction of `Y`, `Omega = theta'`. The inner vector obeys exactly
`q'' = -kappa q/|q|^3 + f`, `f = G m3 [F(Y - a_m q) - F(Y + b_m q)]`. `E = -i h v/kappa - q/|q|`
(complex form of `(v x h)/kappa - q/r`), `h = q x v`, `sigma = sign h`. `E_inf = 0` and the
inner semi-major axis tends to `a_inf`.

**Theorem A (corrected sorry A).** Under (O1) to (O6) and `E -> 0`, there are `R_0`, `C_A` such
that for all `t` with `R(t) >= R_0`

    E(t) = T(t) + Z0(t) + rho(t),      |rho(t)| <= C_A (a_inf/R)^4,

where, with `n = sqrt(kappa/a_inf^3)` and `z = e^(i phi)`, `phi` the inner angle of `q`:

    T(t)  = i sigma (15/16) d mu3 n a_inf^4 int_t^inf R(s)^-4 e^(i theta(s)) ds,
    Z0(t) = mu3 (a_inf/R)^3 [ -(1/2) z + (9/4) z^-1 w^2 + (1/4) z^3 w^-2 ].

Further, `|T - T_main| <= (15/16)|d| mu3 [ (4H/(9K)) R^-3 + (c2/(7K sqrt(2K))) R^(-7/2) ]`
(scaled units), with

    T_main = i sigma (3 sqrt2/16) d mu3 sqrt(kappa/K) (a_inf/R)^(5/2) e^(i theta_inf),

so `T = T_main (1 + O(R^(-1/2)))`: the form asked for. Moreover
`4 sqrt2/3 <= |Z0|/(mu3 (a_inf/R)^3) <= 3`, both ends attained. This is sharp. The `3/2` of r6
is not (section 7.2). The sign `sigma` appears only in `T`; `Z0` is the same for `sigma = +-1`.

### 0.2 What is wrong with the statement as given

1. **The hypotheses on `theta` are too weak.** "`theta = theta_inf + O(R^(-1/2))`" says
   nothing about `theta'`. Take `theta = theta_inf + R^(-1/2) sin(n t)`. It obeys the hypothesis.
   In `z^-1 w^2` the factor is `w^2 = e^(2 i theta_inf)(1 + R^(-1/2)(e^(i n t) - e^(-i n t)) + ...)`.
   Its `e^(i n t)` part cancels the phase of `z^-1 = e^(-i n t)` when `phi = n t`.
   That term of `E'` is then **not oscillating**: `E' ~ R^-3 R^(-1/2) = R^(-7/2)`, whose
   tail integral is `R^-2`, bigger than `R^(-5/2)`. So the claim fails for such `Y`. (By the
   computation just given, not run.) The proof needs `|Omega| <= c R^-2` and the derivative
   bounds (O4) to (O6). The true motion has them (`Omega = h/R^2`).
2. **"`E_oct,tail (1 + O(R^(-1/2)))` plus `E_osc`" mixes orders.** The relative error `R^(-1/2)`
   of the main term is an absolute `R^-3`, the size of `E_osc`. So the closed form can only be
   joined to `E_osc` through the exact tail integral `T`. The theorem does that.
3. **`O(R^-4)` is the right remainder, and not improvable without more terms.** The octupole
   oscillation `Z2` (section 4) has size up to `(111/64)|d| mu3 R^-4` and is in `rho`.
4. **The hypotheses in space are not covered.** Planar only (section 9).
5. **`E_inf = 0` is used only to write `E(t) = -int_t^inf E'`.** If `E_inf != 0` the same
   method gives `E - E_inf = O(R^(-3/2))` with the linear term (4.1) of r6, a different problem.

## 1. Units and exact variables

Take length unit `a_inf` and time unit `1/n`. Then `kappa = 1`, `a_inf = 1`, `n = 1`,
`G m3 = mu3`, and `K_u = G(m + m3)/kappa = 1 + mu3`. Every outer constant below is in these
units. (Restore by dimension: `R -> R/a_inf`, and so on. The final formulas are written both ways.)

For a state with `h != 0` and `|E| < 1` put `z = q/|q| = e^(i phi)`, `x = Re(E conj z)`,
`p = h^2`, `eta = p - 1`. Then, exactly (program, theorems 1 to 3):

    r = |q| = p/(1 + x),    v = (i/h)(z + E),    q x v = h,    phi' = h/r^2 = sigma (1 + x)^2 / p^(3/2).

So `(q, v)` is a smooth function of `(h, E, phi)`, and **`phi` obeys a closed exact equation**:
no perturbation enters `phi'` except through `(E, h)`. Put `omega = |phi'| = 1 + delta`.
On `|E| <= 1/4`, `|eta| <= 1/4`: `|delta| <= 5 (|E| + |eta|)` (program, theorem "omega bound",
derivatives `< 4` in `E`, `< 5` in `eta`).

Bounds on the same domain (convex, so mean-value estimates hold from `(E, eta) = (0, 0)`):
`|q| <= 5/3`, `|v| <= 3/2`, `|Delta q| <= (20/9)(|E| + |eta|)`, `|Delta v| <= (6/5)(|E| + |eta|)`.
(From `q = p z/(1+x)`: `|dq/dE| <= p/(1-|E|)^2 <= 20/9`, `|dq/d eta| <= 4/3`;
from `v = i(z+E)/h`: `|dv/dE| <= 1/sqrt p <= 1.155`, `|dv/d eta| <= 0.962`.)

The inner equation in these variables: `E' = Phi(q, v; Y)` of (1.1) of r6. Also
`h' = q x f`, but `h` is not needed: the energy argument (B4) gives `eta` directly (section 2).

## 2. Inputs

All for `R >= S` (the `S` of the sorry-B leaf), in the units of section 1. `K = K_u`.

* **(O1)** `R' = v > 0`, `|R v^2 - 2K| <= c2/R`, so `3K/(2R) <= v^2 <= 5K/(2R)` and
  `1/v <= sqrt(2R/(3K))`; also `|1/v - sqrt(R/(2K))| <= c2/(2K sqrt(2K)) R^(-1/2)`. [sorry-B (B1), (1.1)]
* **(O2)** `theta' = Omega = h_o/R^2`, `|h_o| <= H`; `|theta - theta_inf| <= 2H sqrt(2/(3K)) R^(-1/2)`. [(B3)]
* **(O3)** `|R'' + K/R^2| <= K/(2R^2)`, so `|R''| <= 3K/(2R^2)`. [sorry-B section 1]
* **(O4)** `|Omega'| <= C_W R^-5 + 2H sqrt(5K/2) R^(-7/2)`. Proof: `h_o' = Y x W` with
  `|W| <= C_W/R^4` (r1 (2.1)); `Omega' = h_o'/R^2 - 2 h_o R'/R^3`.
* **(O5)** `|a_in/a_inf - 1| <= c_a R^-3`. [(B4)]. Hence `eta = a_in(1 - |E|^2)/a_inf - 1`
  satisfies `|eta| <= c_a R^-3 + (5/4)|E|^2` (exactly `eta = (a_in/a_inf - 1) - (a_in/a_inf)|E|^2`, and `a_in/a_inf <= 5/4` for large `R`).
* **(O6)** `|E| <= c_E R^(-3/2)` (r1 (6.2) with `E_inf = 0`). It is used only to put `E` in the
  domain `|E| <= 1/4` for `R >= R_0`.

**Clock.** Since `R' > 0`, `int_t^inf R^-m ds = int_R^inf rho^-m d rho/v`. By (O1),

    int_t^inf R^-m ds <= J_m R^-(m - 3/2),    J_m = sqrt(2/(3K))/(m - 3/2),    m > 3/2.        (2.1)

The exponent `m - 3/2` is what the program table checks. A rate `R^-m` has tail `<= R^-4` only
for `m >= 11/2`.

## 3. The force and its multipole pieces

`F(Y + lam q) = sum_j (lam^j/j!) D^j F(Y)[q^j]` (Taylor). **Bound.**
`F = -grad(1/|x|)`, and `(u.grad)^k (1/|x|) = (-1)^k k! P_k(cos g)/|x|^(k+1)` with `g` the angle
to `u`. The radial derivative of `r^-(k+1) P_k` is at most `(k+1)! r^-(k+2)`, the angular one at
most `k! k r^-(k+2)` (Bernstein). Hence `|D^k F(x)[u^k]| <= k! sqrt((k+1)^2 + k^2) |x|^(-k-2)
<= sqrt2 (k+1)! |x|^(-k-2)`, and by Banach (Hilbert space) the same bound holds for the norm of
the symmetric form. (Join J3.)

Write `f = f1 + f2 + f3 + f_{>3}`, `f_j = mu3 ((-a_m)^j - b_m^j) (1/j!) D^jF(Y)[q^j]`, homogeneous of
degree `j` in `q`. With `|(-a_m)^j - b_m^j| <= 1` (and `= |d|` for `j = 2`):

    |f_j| <= phi_j |q|^j,    |Df_j| <= j phi_j |q|^(j-1),
    phi_1 = 2 mu3 R^-3,  phi_2 = 3 sqrt2 |d| mu3 R^-4,  phi_3 = 4 sqrt2 mu3 R^-5.

(For `j = 1` the exact bound `2` is used: `f1 = mu3 R^-3 (3 (q.Yhat) Yhat - q)`, eigenvalues
`2, -1`.) The remainder: the segment `Y + s lam q` has length `>= R/2` for `R >= 4`, so
`|f_{>3}| <= 2 mu3 (sqrt2 5!/4!) |q|^4 (R/2)^-6 = 640 sqrt2 mu3 |q|^4 R^-6 < 906 mu3 |q|^4 R^-6`.

Put `Phi_j(q, v) = 2 (v.f_j) q - (q.v) f_j - (q.f_j) v` (`kappa = 1`), `Phi = Sum Phi_j + Phi_{>3}`.

**Lemma L (Lipschitz).** For `|q| <= rho_q`, `|v| <= rho_v`:
`|D_q Phi_j| <= 4 (j+1) phi_j rho_q^j rho_v`, `|D_v Phi_j| <= 4 phi_j rho_q^(j+1)`.
*Proof.* `D_q Phi[dq] = 2(v.Df dq) q + 2 (v.f) dq - (dq.v) f - (q.v) Df dq - (dq.f + q.Df dq) v`;
the norms add to `|dq||v|(4|q||Df| + 4|f|)`. `D_v Phi[dv] = 2 (dv.f) q - (q.dv) f - (q.f) dv`,
norm `<= 4 |q||f||dv|`. QED.

With section 1's numbers, on `|E|, |eta| <= 1/4`, writing `eps = |E| + |eta|`:

    |Phi_j - Phi_j^0| <= Lam_j phi_j eps,    Lam_j = 4 (5/3)^j [ (10/3)(j+1) + 2 ],      (3.1)

`Lam_1 = 520/9`, `Lam_2 = 400/3`, `Lam_3 = 23000/81` (program). Here `Phi_j^0` is `Phi_j` at
`(E, eta) = (0, 0)`: the circular orbit. Also `|Phi_j^0| <= 3 phi_j` (`|q| = |v| = 1`) and
`|Phi_{>3}| <= 4 (5/3)(3/2)(5/3)^4 * 906 mu3 R^-6 < 7.0 * 10^4 mu3 R^-6`.

## 4. The three exact Fourier pieces at the circular orbit

On `E = 0, p = 1`: `q = z`, `v = sigma i z`. Everything is a finite trigonometric polynomial in
`(phi, theta)`, with slow coefficients `mu3 R^-(j+2)`.

* `Phi_1^0` (r6 (3.1)) `= sigma mu3 R^-3 [-(i/2) z - (9i/4) z^-1 w^2 + (3i/4) z^3 w^-2]`. Mean over `phi`: **zero**.
* `Phi_2^0 = -i sigma (15/16) d mu3 R^-4 [3 z^-2 w^3 + w + (1/5) z^2 w^-1 - z^4 w^-3]`
  (r6 (3.2)). Mean over `phi`: `M(t) = -i sigma (15/16) d mu3 R^-4 w`. The rest is `Phi_2^{0,osc}`.
* `Phi_3^0`: mean over `phi` **zero** (r6 section 4.3, parity; checked there by program).
  Harmonics in `z`: `|k| <= 5`; in `w`: `|m| <= 4`.

(For `sigma = -1` the whole of `Phi_j^0` flips sign, r6 section 3.)

Define zero-mean antiderivatives in `phi` at fixed `t` (they depend only on `(t, phi)`):

    d Z0/d phi = c g,        c = mu3 R^-3,   g = Phi_1^0/(sigma c)   (no sigma)
    Z0 = c [ -(1/2) z + (9/4) z^-1 w^2 + (1/4) z^3 w^-2 ]          (program: derivative and zero mean)
    sigma d Z1/d phi = - d Z0/dt|_phi          (Z1 has the coefficients (i sigma/k) times those of d Z0/dt)
    sigma d Z2/d phi = Phi_2^{0,osc}
    sigma d Z3/d phi = Phi_3^0

Here `d Z0/dt` at fixed `phi` has zero mean in `phi` (it is `Z0` with each coefficient
differentiated), so `Z1` exists. Slow rates: with `nu = c'/c = -3R'/R`,
`(c w^m)' = (nu + i m Omega) c w^m`.

**Sizes** (program, theorems on `Z1` and `111/64`):

    |Z0| <= 3 c  (sharp, section 7.2),       |Z2| <= (111/64) |d| mu3 R^-4,
    |Z1| <= c ((17/6)|nu| + (14/3)|Omega|),  |Z3| <= 4.57 * 3 phi_3 < 78 mu3 R^-5.

For `Z3`: a zero-mean trigonometric polynomial with `|k| <= 5` has `sum |c_k|/|k| <= 2 H_5 ||.||_inf`,
`2 H_5 = 4.57`. The coefficient `c_k(theta)` has `sup <= ||Phi_3^0||_inf <= 3 phi_3`.

## 5. The transformed equation

Put `Ztot = Z0 + Z1 + Z2 + Z3` and `Et = E - Ztot`. Use `phi' = sigma omega`, `omega = 1 + delta`:
`Zj' = d Zj/dt + sigma omega d Zj/d phi`. Then (exactly)

    Et' = M(t) + Sum_{j=1}^{3} (Phi_j - Phi_j^0) + Phi_{>3}
          - delta [ Phi_1^0 + Phi_2^{0,osc} + Phi_3^0 - d Z0/dt ] - d(Z1 + Z2 + Z3)/dt .        (5.1)

Check: the zero-mean parts of `Phi_j^0` cancel against `omega sigma d Zj/d phi` up to the
`delta` terms; `d Z0/dt` from `Z0'` cancels against `omega sigma d Z1/d phi = -omega d Z0/dt`
up to `-delta d Z0/dt`; `M` is what is left of `Phi_2^0`. Nothing was dropped: this is an identity.

**Bounds on the terms of (5.1).** `R >= R_0`, `eps = |E| + |eta|`.

* **E-terms.** `|Sum (Phi_j - Phi_j^0)| + |delta| (3 Sum phi_j + |d Z0/dt|) <= L_E mu3 R^-3 eps`,
  with `L_E = 2.5 * 10^3` for `R >= R_0 >= 1`: from (3.1),
  `Sum Lam_j phi_j R^(j+2)/mu3 <= 115.6 + 133.3 (4.243) + 284.0 (5.657) < 2288` and
  `5 (3 (2 + 4.243 + 5.657) + 1) < 184`. (`|d| <= 1`; `|d Z0/dt| <= 1` for large `R`, it is `O(R^(-9/2))`.)
* **N-terms** (no `E`):
  * `|Phi_{>3}| <= 7.0 * 10^4 mu3 R^-6`.
  * `|d Z1/dt| <= (17/6) mu3 R^-6 [ (3 sqrt(5K/2) + 2H)^2 + 12K + 2 C_W + 4H sqrt(5K/2) ]`.
    Proof: `Z1_{k,m} = (i/k) zeta c w^m (nu + i m Omega)`; differentiating,
    `[(nu + i m Omega)^2 + nu' + i m Omega']`; `nu' = -3R''/R + 3 R'^2/R^2`, `|nu'| <= 12 K R^-3`
    by (O1), (O3); `|Omega'|` by (O4); `|m| <= 2`.
  * `|d Z2/dt| <= (111/64) |d| mu3 (4 sqrt(5K/2) + 3H) R^(-11/2)`. (Coefficient size times
    `4 |R'|/R + 3 |Omega|`, `|m| <= 3`.)
  * `|d Z3/dt| <= 4.57 * 3 phi_3 (5 sqrt(5K/2) + 4H) R^(-3/2) < 78 mu3 (5 sqrt(5K/2) + 4H) R^(-13/2)`.
  
  All N-terms are `<= N R^(-11/2)` for `R >= 1`, `N` the sum of the constants.

**Why `Z1` is needed.** If only `Z0` is removed, the leftover `d Z0/dt` has size `R^(-9/2)` and
oscillates, but bounding it in absolute value gives the tail `J_(9/2) R^-3` (rate exponent
`m = 9/2`, tail exponent 3, program). That is the same order as `Z0` itself. `Z1` is the second
integration by parts. The octupole `Z2` needs only one: its slow term has `m = 11/2`.

## 6. Closing: Gronwall and the constant

**Step 1 (a priori to sharp).** For `R >= R_0`, (O6) gives `|E| <= 1/4`; (O5) gives
`|eta| <= c_a R^-3 + (5/4)|E|^2 <= c_a R^-3 + (5/16)|E|`, so `eps <= (21/16)|E| + c_a R^-3`.
Since `E -> 0` and `Ztot -> 0`, `Et -> 0`, so `Et(t) = -int_t^inf Et' ds`. By (5.1), (2.1):

    |E(t)| <= |Ztot| + |int_t^inf M| + int_t^inf |N| + L_E mu3 int_t^inf R^-3 eps ds
           <= g(t) + (21/16) L_E mu3 int_t^inf R^-3 |E| ds,

    g(t) = 4 mu3 R^-3 + (15/16)|d| mu3 J_4 R^(-5/2) + N J_(11/2) R^-4 + L_E mu3 c_a J_6 R^(-9/2) <= g_0 R^(-5/2).

(`|Ztot| <= 4 mu3 R^-3` for `R >= R_0`: `3 c` plus the small `Z1, Z2, Z3`.)
`g` is non-increasing in `t`. **Gronwall in reversed time** (the kernel is `k(s) = R^-3` with
`int_t^inf k <= J_3 R^(-3/2)`): `|E(t)| <= g(t) exp((21/16) L_E mu3 J_3 R^(-3/2))`. For `R_0` with
`(21/16) L_E mu3 J_3 R_0^(-3/2) <= ln 2`: `|E| <= 2 g_0 R^(-5/2)`. This is also the proof that
`e(R) = O(R^(-5/2))` (the order, not yet the constant).

**Step 2 (the remainder).** Insert `|E| <= 2 g_0 R^(-5/2)`: `eps <= (21/8) g_0 R^(-5/2) + c_a R^-3`,
and by (2.1) `L_E mu3 int R^-3 eps <= L_E mu3 [(21/8) g_0 J_(11/2) R^-4 + c_a J_6 R^(-9/2)]`.
Now `E = Ztot + Et`, `Et = -int M - int(rest)`, and `-int_t^inf M ds = T(t)`. So

    E - T - Z0 = Z1 + Z2 + Z3 - int_t^inf (rest of (5.1)) ds.

    |rho| <= (111/64)|d| mu3 R^-4 + Z1, Z3 bounds (R^(-9/2), R^-5)
            + N J_(11/2) R^-4 + L_E mu3 [(21/8) g_0 J_(11/2) R^-4 + c_a J_6 R^(-9/2)].

Every term is `<= const * R^-4` for `R >= 1`. That is the theorem, with

    C_A = (111/64)|d| mu3 + [Z1 const] + 78 mu3 + N J_(11/2) + L_E mu3 [(21/8) g_0 J_(11/2) + c_a J_6].

`g_0`, `N`, `K`, `H`, `c2`, `C_W`, `c_a` are the orbit data of r1 and the sorry-B leaf. **`C_A` is an
explicit formula; its numerical value is not computed here** (named sorry in the program).

**Step 3 (the closed form of `T`).** `T = i sigma (15/16) d mu3 int_t^inf R^-4 w ds`. Use the clock
and sorry-B section 5: `int_R^inf rho^-4/v d rho = (2/5)(2K)^(-1/2) R^(-5/2) + err1`,
`|err1| <= c2/(7K sqrt(2K)) R^(-7/2)` (from the second form of (O1)); and
`|w - e^(i theta_inf)| <= |theta - theta_inf| <= 2H sqrt(2/(3K)) rho^(-1/2)`, which with
`1/v <= sqrt(2 rho/(3K))` adds `err2 <= 2H (2/(3K)) R^-3/3 = (4H/(9K)) R^-3`
(program: the two error constants). And `(15/16)(2/5)/sqrt2 = 3 sqrt2/16`
(program: `9/128`). Restoring units, `K_u^(-1/2) -> sqrt(kappa/K)`, `n a^4 -> sqrt(kappa) a^(5/2)`.
This is `T_main` and the bound of section 0.1.

**First correction of `T` (not needed above).** From (B3) of sorry B,
`theta_inf - theta = h_inf sqrt(2/K) rho^(-1/2) + O(rho^(-3/2))`. Then
`T = T_main [1 - i (5/6) h_inf sqrt(2/K) R^(-1/2) + O(R^-1)]`. The `5/6` is `(1/3)/(2/5)`.
This is a hand computation; the float run of section 8 confirms it (relative error after the
correction `~ 5.36/R`, for `R` from 100 to 25600). It is the true `R^(-1/2)` term of the theorem.

## 7. Consequences

### 7.1 Equal masses, planar (sorry C of r6)

If `d = 0` then `f2 = 0`, `M = 0`, `Z2 = 0`, and no term `R^(-11/2)` is left. Repeat section 6:
`N` has `Phi_{>3}`, `d Z1/dt`, `d Z3/dt` only, all `<= R^-6`, so `g <= g_1 R^-3` and
`|E| <= 2 g_1 R^-3`. The E-term integral is `<= L_E mu3 int R^-6 <= R^(-9/2)`. Hence

    E = Z0 + O(R^(-9/2)),     e = |Z0| + O(R^(-9/2)),     |Z0| in [4 sqrt2/3, 3] mu3 (a/R)^3.

This **proves sorry C in the plane** (the "mean stays zero" claim is not even needed: there is no
mean, because the forcing has none and the feedback is `O(R^-3 E)`). It relies on the same inputs
(O1) to (O6), `E_inf = 0`, and the planar hypotheses. Spatial: not covered.

### 7.2 The sharp range of the forced oscillation

With `u = phi - theta`, `w`-phase removed: `|Z0|^2/c^2 = |g|^2 = 17/4 - (5/2) x + (9/4) x^2`,
`x = cos 2u` (Laurent identity in the program). On `[-1, 1]` the minimum is `32/9` at `x = 5/9`
(completed square `(9/4)(x - 5/9)^2 + 32/9`), the maximum `9` at `x = -1`. So
`|Z0| in [4 sqrt2/3, 3] c` exactly: r6's float value `1.8856` is `4 sqrt2/3 = 1.88562`. The
bound `3/2` in r6 is valid and not sharp, as r6 said. `|Z0|` depends on `u = phi - theta` only (a common factor `e^(i theta)`), and `u` sweeps
all values since `phi` runs at rate `~ n` while `theta` is nearly constant.

### 7.3 What this says about node R

At a circular-limit departure with `d != 0`:
`e(R) = |T + Z0| + O(R^-4)`, where `|T| ~ C (a/R)^(5/2)`, `C = (3 sqrt2/16)|d| mu3 sqrt(kappa/K)`,
`|Z0| <= 3 mu3 (a/R)^3`. The ratio `|Z0|/|T| = O(R^(-1/2))`. So `e(R) = C (a/R)^(5/2)(1 + O(R^(-1/2)))`
and `e(R) ~ R^(-5/2)` is the true order. `5/2 > 1/2 + delta` for `delta < 2`: node R's
hypothesis `e >= R^(-1/2-delta)` of note 182 fails at such departures. Nothing here says that
note 182 is false. The conclusion holds **in the plane, given (O1) to (O6)**.

## 8. Float evidence (not proof)

Scratch script (numpy, scipy `DOP853`, `rtol 1e-13`, not kept). `G = 1`, `(m1, m2, m3) = (1, 2, 3)`,
`a = 1`. The outer motion is the **exact parabola** about the pair centre (`p = 10`, so
`K = 6`, `theta_inf = 0.7 + pi`), prescribed. So this tests sorry A given `Y(t)`, with no
back-reaction (that is the sorry-B leaf). The inner state is set at `R = 3000` with
`E = T + Z0` (the circular limit to `O(R^-4) ~ 10^-14`), and integrated **backward** to `R = 40`.
`T` is the exact tail integral by quadrature.

| `R` | `|E|` | `|E - T - Z0|` | `R^4 |E - T - Z0|` | `R^3 |Z0|` | `R^(5/2)|T|` |
| --- | --- | --- | --- | --- | --- |
| 1200 | 1.55e-9 | 8.4e-13 | 1.74 | 1.97 | 0.0626 |
| 700 | 5.08e-9 | 1.1e-12 | 0.26 | 1.89 | 0.0626 |
| 400 | 6.57e-8 | 3.7e-11 | 0.95 | 2.95 | 0.0627 |
| 250 | 9.47e-8 | 7.6e-11 | 0.30 | 2.38 | 0.0629 |
| 150 | 9.51e-7 | 3.0e-9 | 1.53 | 2.45 | 0.0632 |
| 100 | 1.77e-6 | 7.9e-9 | 0.79 | 2.33 | 0.0635 |
| 60 | 8.83e-6 | 1.6e-7 | 2.07 | 1.97 | 0.0642 |
| 40 | 3.75e-5 | 4.8e-7 | 1.22 | 2.81 | 0.0652 |

`R^4 |rho|` stays between `0.26` and `2.1` over a factor 30 in `R`: the remainder is `O(R^-4)`
and oscillates (the part `Z2`, of size `(111/64)|d| mu3 = 0.58` at most, is in it).
`R^(5/2)|T|` tends to `0.0625 = (3 sqrt2/16)(1/3)(1)(sqrt(3/6))`, the constant `C`. At `R = 1200`
the residual `8e-13` is at the integrator's noise (the table's first row is the least reliable).

Equal masses `(1.5, 1.5, 3)`, same method: `R^3 |E| = 1.9 ... 3.0` (inside `[1.886, 3]`)
and `R^(9/2) |E - Z0|` between `10.1` and `15.5` for `R = 40 ... 1200`: constant, so
`E = Z0 + O(R^(-9/2))` and not better (the `Z1` term has that size).

## 9. What stays open

1. **The numeric value of `C_A`** (formula in section 6; named sorry).
2. **Space.** The plane of the inner orbit moves: `h` is a vector, the secular quadrupole torque
   at `E = 0` is not zero (r6 section 6), so `(h, E, phi)` must be replaced by the Delaunay-type
   variables and `E` must be carried with the plane. The same method should apply: the circular
   orbit has the same harmonic structure in the instantaneous plane. The factor `1 - 5 cos^2 iota`
   appears in `M`. Not done here (named sorry in the program).
3. **The `E_inf != 0` case** (the linear term (4.1)); not asked.
4. **The inputs (O1) to (O6)** are as sound as r1 and the sorry-B leaf (hand). In particular (O5)
   uses `E` only through the energy split, and (O6) is r1 (6.2), where `E` is the vector `A/kappa`.
5. **Equality of the constants.** The `1/2`, `9/4`, `1/4` of `Z0`, and `15/16` of `M`, come from
   r6's program; here I re-checked `dZ0/dphi = (3.1)` but took (3.1) and (3.2) themselves from r6.

## 10. What the program checks

`uv run totum three_bodies/leaves/r2-g6-r-circular-sorryA-averaging-remainder.totum.py`:
18 theorems, 2 resting on sorry, 5 on assumptions. `--sorries` lists
`the_value_of_the_remainder_constant_is_not_evaluated` and `the_spatial_case_is_not_treated`.

1. The osculating state `(r, v)` in `(h, E, phi)` has angular momentum `h`, returns `E`, and
   `phi' = h/r^2 = (1+x)^2/h^3` (kappa = 1).
2. `dZ0/dphi` equals the series (3.1); `Z0` has no `z^0` term.
3. `Z1` with coefficients `(i/k)` times those of `dZ0/dt` satisfies `dZ1/dphi + dZ0/dt = 0`,
   linear in `(nu, Omega)`, checked on both basis vectors and a third sample.
4. `17/6`, `14/3`, `111/64`, `Lam_j`, the omega bound.
5. `|g|^2 = 17/4 - (5/2) x + (9/4) x^2`; its minimum `32/9` and maximum `9`.
6. The tail exponents `m - 3/2` and the list of which rates give `<= R^-4`.
7. The error constants `4H/(9K)` and `c2/(7K sqrt(2K))` (on squares), and `9/128`.

Not checked by program: every inequality and integral (J3), (3.1), (3.2) themselves (J1), the
inputs (J2), the Gronwall step, the sign `sigma = -1` of `T`, and units (J4).

## 11. Smaller statements that remain

* **A1.** Evaluate `C_A` (section 6) for a given orbit. Finite arithmetic.
* **A2.** Spatial form of Theorem A (moving plane). Same method; a new bookkeeping.
* **A3.** Prove (O1) to (O6) under only the hypotheses of the task? **No**: section 0.2 shows
  that `theta = theta_inf + O(R^(-1/2))` alone cannot give the theorem. (O4) is the minimum
  needed, together with `|Omega| <= c R^-2`.
