# H4 K1-data: intrinsic Cartesian normal form

Lemma `h4-k1-data-cart-normal-form`, kind reduction with the data and tube steps now derived.
Program: [h4-k1-data-cart-normal-form.chem.py](h4-k1-data-cart-normal-form.chem.py).

**Status: proved by the complete hand proof below; strict closure: no, pending an independent
second-agent check.** There is no `sorry`, no open reduction, and no analytic claim joined only by
reading. The physical Hamiltonian and the definition of the real set are inputs, not theorems. All
scaling, branch, reality, flow, nesting, Cauchy and induction steps are proved here. The program
contains no `sorry`; it checks the exact scalar arithmetic.

This version corrects four points in the previous draft. The invariant domain is the **saturation**,
not each polydisc about a fixed inner centre. The primitive has the opposite sign: with
`X_G F = {F,G}`, one has `{H0,F} = -omega d(F o g_t)/dt`. The Kepler Lipschitz estimate is recomputed
with `|a| <= 2`, giving `Lambda <= 892.5 < 900`. Finally `U_6 = max(1,2M)`, also when `M < 1`.

## Sources and inputs

I read note 95 lines 33 to 50 (the physical `E` and `Psi`), note 183 section 1 (the scaling and the
outer bracket), and note 52 sections 2 and 3 (the Cartesian averaging setting). I also read in full
the three sources named in the task, `r3-k1-data-d-free-induction-constants`,
`r2-g1-h21-lie-step-cauchy-weights`, and `r3-k1-data-reality-of-generators`, and the branch, Schwarz,
relative-Cauchy, real-identification, real-set, saturated-tube and circle-action leaves. Their
arguments are checked, not cited as proof substitutes. No outside paper is used. Danby, Battin and
Arnold--Kozlov--Neishtadt were not read and nothing rests on them. No float run is used.

The inputs from note 95 are
`E = H0 + rho B - Psi`, `H0 = |u|^2/2 - 1/r`, `B = |V|^2/2 - k0/|Y|`, and

    Psi = lambda ( alpha/|Y + beta q| + beta/|Y - alpha q| - 1/|Y| ),

with `alpha,beta >= 0`, `alpha+beta = 1`, `lambda,rho,k0 > 0`. Note 183 gives
`Y' = p^2 Y`, `V' = V/p`, `{q,u} = 1`, `{Y,V} = 1/rho`. Here `k0` is the mass constant, not a set.

## 1. Statement and real geometry

Put `x = (q,u,Y',V') in C^12`, `t = p^2`, and use bilinear dots and principal roots in analytic
formulas. Let `s = q x u`, `b = u x s-q/r`, `1/a = 2/r-|u|^2`, `e = |b|`, and
`tau = rho(k0/|Y'|-|V'|^2/2)`. The closed real centre set `KK` is defined by

    a in [7/10,13/10], e <= 3/10, |s.(Y' x V')| <= (3/4)|s||Y' x V'|,
    |Y'| >= r0 := 1/16,                              d/4 <= tau <= 8d.

The third condition is `|c| <= 3/4` when `Y' x V' != 0`, extended continuously to radial outer
points. Thus `KK` contains the set `K` of the domain leaf, including its polar-singular closure. No
Lambda band or outer frame is used. The inner radius identity is

    a^2 e^2-(r-a)^2 = a (r^2|u|^2-|s|^2) = a(q.u)^2 >= 0.             (1)

It gives `.49 <= a(1-e) <= r <= a(1+e) <= Rq0 := 169/100`. Also
`|u| <= 183/100`, `|y| <= 4 rho k0/d`, and `|v| <= sqrt(2k0)|y|^-1/2` at a centre `(q_r,u_r,y,v)`.
These bounds make `KK` compact. Kepler's first integrals below preserve `KK`. It is nonempty when
`d < 2 rho k0`: take `q = y = (1,0,0)`, `u = (0,1,0)`, and `v = (0,0,w)` with
`w^2 = 2(k0-d/(2rho))`. Then `a = 1`, `b = 0`, `tau = d/2`, and `s.(y x v) = 0`.

For fixed d-free `a_q,a_u,c_m > 0`, let `T_w(c)` be the per-coordinate polydisc with widths

    w a_q (q),  w a_u (u),  w |y| (Y'),  w c_m |y|^-1/2 (V').          (2)

Let `g_t` be the inner Kepler circle flow of section 3 and define the **saturated Cartesian tube**

    S_w = union_{c in KK, t real} (g_t x id)(T_w(c)),       T_w subset S_w.

All polydiscs are open; the estimates pass to their closures by continuity.

Fix `n >= 7`. The theorem proved below gives d-free `C_n,p_n* > 0` and a finite composite
`Phi_n = Phi_6 o ... o Phi_(n-1)` on `S_(sigma/2) x {|p| < p_n*}` such that

* each `Phi_s` is holomorphic and canonical for the frozen bracket, and `Phi_n` is real and
  simultaneous-rotation equivariant;
* `E_p o Phi_n = H0 + rho B - A Psi + M_n + Z_n`, with `A M_n = M_n`, `A Z_n = 0`;
* `Z_n` is holomorphic, real and rotation invariant, `|Z_n| <= C_n |p|^n |y|^-3`, and
  `|M_n| <= m_n |p|^12 |y|^-3` for a d-free `m_n <= U_n`;
* every factor moves a coordinate by at most `delta/2` of its width, `delta = sigma/(6n)`;
* for a d-free `c_N > 0`, the ordinary Hermitian tube satisfies
  `U_(c_N sqrt d)(KK) subset T_(sigma/2) subset S_(sigma/2)`. Thus N0 holds with `s = 1/2` (and
  consequently with `s = 1` for `d <= 1`). This covers all of `K`; the outer chart belongs only to
  the separate S4a arc transfer.

## 2. The analytic facts, proved rather than cited

For holomorphic `f` on a polydisc, iterated Cauchy contour integration gives

    d^alpha f(z) = alpha!(2 pi i)^(-N) integral f(w)/prod(w_j-z_j)^(alpha_j+1) dw,
    |d^alpha f(z)| <= alpha! sup|f| / prod r_j^(alpha_j).                    (C)

The one-variable mean value on every small circle proves maximum modulus: at an interior maximum
all circle values have the same modulus, and equality in the triangle inequality forces constancy
on circles, hence local and then global constancy on the disc. Taylor's integral remainder follows
by integrating the second derivative twice. A compact parameter integral of a jointly continuous,
holomorphic integrand is holomorphic by Morera and Fubini in each variable.

For a holomorphic ODE field, Picard's iterates of `z(t) = z0 + int X(z)` contract on a small closed
ball and converge uniformly; each iterate is holomorphic in initial data and parameters, and Morera
passes holomorphy to the limit. Uniqueness follows from `(e^(-Lt)|z1-z2|)' <= 0`. A trajectory in a
compact subset of the field domain continues, since its limiting endpoint would provide another
Picard interval. The group law is uniqueness applied to two trajectories. If a holomorphic function
vanishes on a real open ball, all its derivatives vanish there, so its Taylor series vanishes on a
complex ball; connectedness gives the identity theorem used below.

## 3. D1--D3: explicit data, reality and outer estimates

For `c in {beta,-alpha}` put

    Q_c = (Y'+ctq).(Y'+ctq) = Q_0(1+w_c), Q_0 = Y'.Y',
    w_c = (2ctY'.q+c^2t^2q.q)/Q_0, F = alpha(1+w_beta)^-1/2
          + beta(1+w_-alpha)^-1/2 - 1.

On the data tube `|q-q_r| <= Rq0/24`, `|Y'-y| <= |y|/24`, direct expansion gives

    |Q_0/|y|^2-1| <= 49/576,       |Q_0| >= (527/576)|y|^2,
    |w_c| <= (625/527)(2u+u^2) <= 1025/8432 < 1/7,  u = |t|Rq0/|y| <= 1/20.

Thus all principal roots are holomorphic, `|Q_0^-1/2| <= 1.05/|y|`, and `|F| < 2.1` whenever
`|t| <= T(y) := |y|/(20Rq0)`. The binomial terms of orders zero and one cancel:
`alpha+beta-1 = 0` and `-alpha beta s+beta alpha s = 0`, where `s = Y'.q/Q_0`. Therefore

    G(t) := int_0^1 (1-r) F_tt(rt) dr,  F = t^2 G,
    psi := lambda Q_0^-1/2 G,           Psi_p = p^6 psi(q,Y',p^2).           (D1)

Section 2 makes `G` jointly holomorphic. Maximum modulus on `|t| = T(y)` gives
`|G| <= 2.1/T(y)^2`. On `|p| <= p0* := sqrt(t*)`, `t* := r0/(20Rq0) = 5/2704`, this proves

    |psi| <= M |y|^-3,  M = 2.1(1.05)400 lambda Rq0^2 = 882 lambda Rq0^2.    (3)

No upper bound on `|y|` enters. `Psi` has no `u` or `V'` dependence, so no width in those variables
is needed for D1. All spatial, `p`, and mixed Cauchy estimates follow from (C); the induction uses
only (3) and holomorphy, not a separate derivative hypothesis.

At real points every `Q_c` is a positive square and the principal root is the positive root, so D1
is the physical interaction and `psi` is real. Moreover `Q_c(conj z) = conj Q_c(z)` and conjugation
commutes with the principal root on the right half-plane. Hence
`psi(conj q,conj Y',conj t) = conj psi(q,Y',t)`, including complex `p`. This derives R-Psi directly.

Substitution of `Y = Y'/p^2`, `V = pV'` gives

    rho B = rho p^2 J', J' = V'.V'/2-k0(Y'.Y')^-1/2,
    {F,G}_p = {F,G}_in+(p/rho){F,G}_out.                                  (D2,D3)

The second identity is just the Jacobian of the block-linear scaling; `p` is frozen. Write
`E_p = H0+rho p^2 J'-Psi_p` for this scaled family, called `E` in the induction. With
`eps_Y = sqrt3 sigma <= 1/24` on the eventual tube, set

    c_J = max( sqrt(2k0)+eps_Y c_m,
               k0(1+eps_Y)(576/527)^(3/2) ).                              (4)

Then `|J'_(V')| <= c_J|y|^-1/2` and `|J'_(Y')| <= c_J|y|^-2`, since
`|R_(Y')| = |k0 Y'(Y'.Y')^(-3/2)|`. Reality of `H0,J'` and reality of the bracket for real `p` are
immediate from these formulas.

## 4. D4: Kepler action and two-sided saturated nesting

The inner action `I = sqrt a` has field and first integrals

    X_I = a^(3/2)(u,-q/r^3),  eps' = s' = b' = 0,
    {H0,F} = -omega d(F o g_t)/dt,  omega = I^-3 = a^-3/2.                 (5)

The sign in (5) follows from `d(F o g_t)/dt = {F,I}` and `H0 = -1/(2I^2)`. Real `a,e,s,b` are
constant, so `KK` and its inner projection are invariant. Reality follows from the real ODE and
uniqueness. For the period, use an explicit real solution rather than quoting Kepler's third law.
At a real nonradial point put `r_c = |q|`, `A_K = 1-r_c/a`, `B_K = q.u/sqrt a`, and

    Phi(x) = x-A_K sin x+B_K(1-cos x),  r = a Phi'(x),
    f = 1-(a/r_c)(1-cos x), G = sqrt(a) r_c sin x+a q.u(1-cos x),
    F = -sqrt(a) sin x/(r r_c),       Gd = 1-(a/r)(1-cos x),
    g_s(q,u) = (fq+Gu,Fq+Gd u),  where Phi(x(s)) = s.                       (K)

Vector algebra gives `A_K^2+B_K^2 = e^2`, hence `Phi' >= 1-e > 0`, so the real root exists uniquely.
Also `x' = a/r`, and direct substitution using `u.u = 2/r_c-1/a` gives
`f' = a^(3/2)F`, `G' = a^(3/2)Gd`, `F' = -a^(3/2)f/r^3`, and
`Gd' = -a^(3/2)G/r^3`. Thus (K) solves `X_I`. Since `Phi(x+2pi) = Phi(x)+2pi` and all coefficients
are trigonometric in `x`, `g_(s+2pi) = g_s`; at `s = 0`, `x = 0` gives `g_0 = id`. This proves
`g_(2pi) = id` at every real nonradial point.

Let `W` be the union of Hermitian `1/100`-balls about the real inner centres, and write
`r_c = |q0|` at a real centre. On real `W`, `|s-s0| <= (1/100)(184/100+170/100)`, while
`|s0|^2 = a(1-e^2) >= 637/1000`; hence `s != 0` and `e < 1`. On such a ball,
`|q.q/r_c^2-1| <= 1031/25000`, so `q.q` is in the right half-plane and `|r| >= .97r_c`. Direct
estimation gives `|delta eps| <= 1/8`, hence `|a| <= 2` by
`5/13-1/8 = 27/104`. Differentiating `X_I` gives

    |DX_I| <= |a|^(3/2)(1+|r|^-3+3|q|^2|r|^-5) + 3|a|^(5/2)E^2,
    E = |u|+|q||r|^-3 <= 13/2.                                            (6)

Using `|a|^(3/2) <= 3`, `|a|^(5/2) <= 6`, `|r|^-3 < 10` and `3|q|^2|r|^-5 < 33`
gives `|DX_I| <= 3(44)+18(13/2)^2 = 892.5 < 900 =: Lambda`. If `D = |z-z'|` is the distance
between two complex trajectories whose segment stays in one of these convex balls,
`D' <= Lambda D`; integrating `D exp(-Lambda t)` proves the pair Lipschitz estimate

    |g_t z-g_t z'| <= C|z-z'|,  C = exp(2 pi Lambda),                         (F)

on `[0,2pi]`, and then on every period once periodicity is proved. In particular, taking `z'` real
bounds distance from the real centre orbit. The solutions stay in a compact subset of `W`, so
section 2 gives existence and holomorphy. The identity theorem extends the real period to the
complex balls. The group law follows by uniqueness. Finally `Dg_t` solves
`Psi' = J Hess(I) Psi`; hence `(Psi^T J Psi)' = 0`, proving canonicity and (W4) below. The closed
Lagrange `f,g` formula gives the same period, but is not needed.

The action preserves `a`. On an initial ball of radius at most `1/400`, the estimate
`|a-a0| <= 2|a||a0||delta eps| <= 33.8/400 < 1/10` gives `3/5 <= |a| <= 7/5` and
`|arg a| < 1/4`; therefore `.60 <= |omega| <= 2.16`, and invariance of `a` extends this to the
saturation. Put `c_omega = 5/3`.

**S1.** `S_w` is invariant by the group law, and the outer variables and centre `y` are fixed.
This is deliberately not asserted for `T_w(c)`.

**S2.** Let `z = g_t xi` with `xi in T_(w-delta)(c)`. Apply (F) backwards, using
`g_(-t) = g_(2pi-t)`. An inner perturbation `h` with `|h| < delta min(a_q,a_u)/C` satisfies
`|g_(-t)(z+h)-xi| < delta min(a_q,a_u)`, so `g_(-t)(z+h) in T_w(c)` and `z+h in S_w`. Thus, with

    ah := min(a_q,a_u)/(sqrt(6) C),                                    (7)

the coordinate polydisc of inner radius `delta ah` and outer radii `delta|y|` and
`delta c_m|y|^-1/2` about `z` lies in `S_w`, with the same source centre `c`. Indeed its inner
Hermitian radius is at most `sqrt(6) delta ah = delta min(a_q,a_u)/C`. This is the complete
nested-Cauchy proof, including an arbitrary base point `xi`, not only a real centre.

Put `a_* = sqrt(3(a_q^2+a_u^2))`. Choose d-free `sigma` so that `sqrt3 sigma <= 1/24`,
`C a_* sigma <= min(1/400,Rq0/24)`, and `C a_* sigma+min(a_q,a_u)sigma <= 1/100`; all forward and
reverse balls above then remain in `W`. D1 and (4) hold on `S_sigma`: the image centre is again in
`KK`, its `q`-bound is unchanged, and its outer centre is identical.

## 5. Weighted Cauchy, mean, primitive and brackets

For `F = p^a F~` holomorphic on `S_w x P`, define

    ||F||_(a,w) = sup |F(z,p)||y|^3|p|^-a,

over all source representations `(c,z)` used in `S_w`; the quotient is holomorphic through `p = 0`.
Composition preserving `S_w` and the source centre does not increase this norm.

**(C-relative).** S2 and (C) give `|d_x F| <= N|p|^a|y|^-3/(delta a_x)` on `S_(w-delta)`,
with `a_q = a_u = ah`.

**(M).** `A F = (2pi)^-1 int_0^(2pi) F o g_t dt` has norm at most `||F||`, and `A A = A` by S1.

**(P).** If `A F = 0`, put `G0 = (2pi)^-1 int(t-pi)F o g_t dt` and

    chi F := +omega^-1 (G0-A G0).                                          (8)

Integration by parts and periodicity give `d(G0 o g_s)/ds|_0 = F-A F = F`; for example, on the mode
`e^(i lambda)`, `G0 = -iF`. Hence (5) yields `{H0,chi F} = -F`. Also `A chi F = 0`, and

    ||chi F|| <= c_chi||F||, c_chi = pi c_omega = 5pi/3,

because the sawtooth has mean absolute value `pi/2`, subtraction of its mean doubles the bound,
and `omega` is g-invariant. The plus sign in (8) is essential.

**(B1).** Applying C-relative to both factors and summing six products per block proves

    ||{F,G}||_(a+b,w-delta) <= beta_0 delta^-2 ||F||_a||G||_b,
    beta_0 = 6(r0^-3/ah^2 + (p0*/rho)c_m^-1 r0^(-7/2)).                     (9)

The surviving powers are `|y|^-3` inner and `|y|^-7/2` outer.

**(B2).** `{rho B,G} = p^3{J',G}_out`, so (4) and C-relative give

    ||{rho B,G}||_(b+3,w-delta) <= beta_1 delta^-1 ||G||_b,
    beta_1 = 6 c_J max(1,1/c_m)r0^(-3/2).                                 (10)

Both products have surviving power `|y|^-3/2`. Every constant in (7) to (10) is d-free.

## 6. One Lie step and the full finite recursion

Let `||G_s||_(s,w) <= g_s`. Its field is
`X = (G_u,-G_q;(p/rho)G_(V'),-(p/rho)G_(Y'))`. C-relative with loss `delta/2` gives
`|X_x|/a_x <= (2/delta) theta' g_s |p|^s`, where

    theta' = max(r0^-3/ah^2, (p0*/rho)c_m^-1 r0^(-7/2)).

If `|p|^s <= delta^2/(4 theta' g_s)`, each displacement is at most `delta/2` of its width. Picard
continuation as in section 2, with S2 preventing boundary exit, gives a holomorphic time-one flow
from `S_(w-3delta/2)` into `S_(w-delta)`, with the same outer source centre. Hamiltonian canonicity
is the Hessian computation of section 4, now for `G_s`. The extra margin is used below: two
brackets cost `delta`, so `ad^2 F` is estimated on the landing tube `S_(w-delta)`.

For `ad F = {F,G_s}`, the chain rule and Taylor's integral remainder give

    F o Phi = F+ad F+int_0^1(1-t)(ad^2 F)o Phi^t dt,
    ||R_F|| <= (1/2)||ad^2 F||.                                           (11)

Write `delta = sigma/(6n)`, `w_s = sigma-3(s-6)delta`, `beta = 4 beta_0/delta^2`, and
`beta_rho = 2 beta_1/delta`. The invariant on `S_(w_s) x P_s` is

    E_s = H0+rho B-Psibar+M_s+Z_s,  A M_s = M_s, A Z_s = 0,
    ||Psibar||_6 <= M, ||M_s||_12 <= m_s, ||Z_s||_s <= z_s.

Initially `M_6 = 0`, `Z_6 = -(Psi-A Psi)`, `m_6 = 0`, `z_6 = 2M`, and `p_6* = p0* <= 1`.
Set `G_s = chi Z_s`, `g_s = c_chi z_s`. The homological term cancels `Z_s`. The five rows
`(H0,rho B,-Psibar,M_s,Z_s)` have respective first-bracket weights
`(s,s+3,s+6,s+12,2s)` and second-bracket weights `(2s,2s+3,2s+6,2s+12,3s)`. After removing the
homological pair and the single `rho B` bracket, every remainder entry has weight at least `s+6`.
Thus, exactly,

    r_s = (1/2)beta z_s g_s + (1/2)beta beta_rho g_s^2
          + (beta g_s+(1/2)beta^2 g_s^2)(M+m_s+z_s),
    Z_(s+1) = {rho B,G_s}+rest-A rest, M_(s+1) = M_s+A rest,
    z_(s+1) = beta_rho g_s+2r_s, m_(s+1) = m_s+r_s,
    (p_(s+1)*)^s = min((p_s*)^s,delta^2/(4 theta' g_s)).                 (12)

Canonicity of `g_t`, invariance of `rho B`, and `A G_s = 0` give `A{rho B,G_s} = 0`; hence
`A Z_(s+1) = 0`. Since `p0* <= 1`, weight `s+3` may be read as `s+1`, and all weights above `s+6`
as `s+6`. This proves the invariant through `s = n`, with `w_n > sigma/2`.

**Closed majorant (J8).** Put `U_s = max(1,z_s,m_s,M)` and

    K3 = (1/2)beta c_chi+(1/2)beta beta_rho c_chi^2
         +3 beta c_chi+(3/2)beta^2 c_chi^2,
    A0 = 1+beta_rho c_chi+2K3.

Then `r_s <= K3 U_s^3` and `U_(s+1) <= A0 U_s^3`. Induction gives

    U_n <= A0^((3^(n-6)-1)/2) U_6^(3^(n-6)),  U_6 = max(1,2M).            (13)

Thus `C_n = z_n <= U_n` is finite, explicit and d-free. Also
`g_s <= c_chi U_n` for every stage, so

    p_n* >= min(p0*,(delta^2/(4 theta' c_chi U_n))^(1/(n-1))) > 0,          (14)

because the minimum over `6 <= s < n` is no smaller than this quantity (treat the case where the
base exceeds one separately). The disc shrinks only finitely often and remains d-free.

## 7. Reality, rotation and conclusion

For `F*(z,p) = conj F(conj z,conj p)`, conjugation commutes with spatial derivatives, real
integrals and principal roots. D1--D3 are star-fixed. The real Kepler field makes `g_t` star-fixed;
therefore `A` and (8) preserve the star. For real `p`, a star-fixed Hamiltonian has a star-fixed
field, and conjugating its trajectory gives the trajectory through the conjugate initial point.
Uniqueness proves reality of its flow; Taylor integration preserves it. Induction from `Z_6` shows
that every `G_s,M_s,Z_s` is star-fixed and every `Phi_s` maps real points to real points. Joint
holomorphy and the identity theorem give the same reflection formula for complex `p`; no separate
I5 assumption is needed.

For `R in SO(3,C)`, `Q_0,Q_c,H0,J'` depend only on invariant bilinear products, so the data are
rotation invariant. The Kepler coefficients depend only on `q.q,q.u,u.u`, so `g_t` commutes with
rotation. If `G(Rx) = G(x)`, differentiating gives `X_G(Rx) = R X_G(x)` because the bracket matrix
is scalar in each three-vector block and `R^T R = 1`. Uniqueness makes its flow equivariant. Hence
`Phi_n` is equivariant and `Z_n,M_n` are invariant. Simultaneous rotation also preserves `KK`.

Finally (13) supplies `C_n`, (14) supplies `p_n*`, and `3(n-6)delta < sigma/2` supplies the final
tube. The accumulated displacement is at most `(n-6)delta/2 < sigma/12` per coordinate width.
For N0 put `varpi = sigma/2` and

    c_N = min(varpi a_q/sqrt(d0),varpi a_u/sqrt(d0),varpi r0/sqrt(d0),
              varpi c_m/(2 sqrt(rho k0))).

For `0 < d <= d0`, a Hermitian ball of radius `c_N sqrt d` about a centre lies in `T_varpi(c)`:
the first three entries cover the inner and `Y'` widths, while `|y| <= 4 rho k0/d` gives
`varpi c_m|y|^-1/2 >= varpi c_m sqrt(d)/(2 sqrt(rho k0))`. This proves the displayed N0 inclusion
without any outer coordinate chart. S4a is not part of this lemma.

## 8. Checks and remaining review obligation

The program checks the branch constants and `M`, the real-set constants, the conservative
`Lambda < 900` and omega window, the primitive-sign toy, all `|y|` exponents, the flow ratios,
the loss budget, all weight inequalities, the recursion and majorant (13), positivity of its
constants, the N0 exponent, and the sawtooth integral. It has no `sorry` and uses no floats.
`d` is not an argument of any recursion function. The analysis is the hand proof above; chemlean
does not formalize complex analysis. The only remaining closure obligation is an independent
second-agent check of this complete chain and its interface to H21. Conditional on that review,
this leaf is ready for strict review; until then `strict_closed = false`.
