# h4-k2-graph-centered-twist: centred twist, with the normal-form seed derived

Leaf under H4 / k2-graph. Program:
[h4-k2-graph-centered-twist.chem.py](h4-k2-graph-centered-twist.chem.py).

**Status: proved-conditional. Strictly closed: no.** This pass goes beyond the old reduction. It
proves the `xi^3`-divisible analytic normal-form seed, rather than assuming SLOW, N185-4,
ETA_SMOOTH and G6. The seed is preserved by averaging, Lie pullbacks and the exponential halving
recursion. The full nonlinear clock, the frame longitude, the divided energy root, the endpoint
conditions and the `F`-restoration estimate are then derived. CHART-ID is a definition and ALIGN
is a section choice, not imported estimates. **One named input remains: ROWS**, the explicit
leading divided return field used to obtain the implicit zero `z_*(t)` and its five derivatives.
The seven `sorry` of the previous version are gone. No float run is used.

## Joins and sources

**J1 = ROWS (read, not rederived).** With `z=(u1,u2,phi,v)` and
`Delta=2 pi a0 p^3`, the angle-free divided field at either alignment has leading part

    (2 u2 + w Y1/4, 3 u1, v, Lambda X Y1),   Lambda=(15-35 nu+w^2)/32>0.       (R)

The fast rows are divided by `Delta`, the slow rows by `Delta p^2`. The higher terms are smooth
and small to any fixed finite order after the analytic normal form of section 1. Source: note 183
(2), (5), **read**. Only the existence and derivative bounds for `z_*` use ROWS; no other step
does. This is the sole named `sorry` in the program.

Standard calculus is used with the relevant step written below: Cauchy's integral formula,
Gronwall, Faa di Bruno, the mean value theorem and the inverse/implicit function theorems. These
are not claims about the three-body dynamics. There are no other joins made only by reading.

Sources and their actual use:

* [Note 52](../notes/52-b-averaging.md), sections 1 to 4: **read**. Its exterior bracket,
  geometric `t^3` factor, homological integral and halving recursion are rederived in section 1;
  its conclusion is not simply quoted as U-A.
* [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4: **read**. Section 1 supplies the
  averaging setting, rederived as above. The leading divided rows (R) are J1, not rederived.
* [Note 184](../notes/184-b-polar-band.md), section 3: **read**. Used for the definitions of the
  section, the implicit zero `z_*`, and the regular inner longitude. No graph-iteration claim is
  imported.
* [Note 185](../notes/185-b-shrinking-band.md), sections 1 to 5 and (1) to (6): **read in full**.
  These are the statements being proved here. Section 1 derives (1), sections 2 to 4 derive the
  needed parts of (3) to (6); no `1/W` assertion is taken on trust.
* [h22-spin-rate-and-frame-lock](h22-spin-rate-and-frame-lock.md): **read**. E1, E2, the frame
  kinematics and the quadrupole frame-rate computation are checked where used.
* [r2-g6c-h63-long-period-twist](r2-g6c-h63-long-period-twist.md) and
  [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md): **read**. The
  Kepler integral and frozen-denominator arguments are redone in section 4.
* The previous version of this leaf, N185-3, N185-4,
  [h4-k3-twist-weighted-lie-ideal](h4-k3-twist-weighted-lie-ideal.md), and
  [h4-k2-graph-exact-twist-ratio](h4-k2-graph-exact-twist-ratio.md): **read**. They are parallel
  attempts, not premises. In particular, this file contains its own weighted-class argument and
  does not cite their conclusions as proof.
* No paper is used. Notes 95 and 101 were not opened here; no new claim rests on them.

## 0. Statement and corrections

`K=1+gamma`, `rho=gamma/(K nu)`, `Iinf=(-2E)^(-1/2)`, `I=Iinf+p^2 t`, `j=t/d`,
`D=t(I+Iinf)/(2I^2Iinf^2)=d j g(j)`, `q0=p^2H^2/K`, `xi=W/q0`, `W=1+e cos psi`.
At entry write `q_f=q0`, `e_f^2=1-2q_fD/(rho K)`, `W_f=1+e_f cos psi`.
The chart band is `I0=[31/10,39/10]`.

**Theorem 1.** There are mass-only `p0,d0,C` such that, with `F` omitted, on `j in [2,5]` and on
`z=z_*(dj)`,

    omega0(j)=A(dj)^(-3/2)(1+R(j)),   A=p^-3 K(rho Iinf/2)^(3/2),
    ||R||_{C^5} <= C(p^2 d+p^4).

Every frame, eccentricity and energy correction is analysed below with **no negative power of `W`
or `xi`**. On `I0`, after shrinking `p0`,

    |omega0'|>=11,   max_{0<=k<=5}sup|omega0^(k)|<=C0 p^-3 d^-3/2,
    M_tw=max_{1<=k<=5}sup|omega0^(k)|<=C0 p^-3 d^-3/2,
    kappa=M_tw/min|omega0'|<=6.

With `n` nearest to `omega0(7/2)-gamma0`, `|r(lambda,7/2)|<=51/100` whenever `|e1|<=1/100`.
With `F` restored, the circuit map changes in `C^8` by at most `C(pd)^-B exp(-b0/p^3)`.

Two necessary corrections to the task wording are kept. First, `kappa<=6` is false on `[2,5]` even
for the pure model: at `k=1` the squared ratio is `(5/2)^5>36`. It is true on `I0`, the only band
used by the shear chart. Second, the decision leaf needs the **additive** estimate
`|(omega0-A(dj)^(-3/2))^(k)|<=m_model/10`, not the dimensionally mismatched assertion
`|R^(k)|<=m_model/10`. The stronger relative bound above implies the additive one.

## 1. The analytic seed: `xi^3` is an invariant weighted class

### 1.1 The geometric factor and the exterior bracket

Use the first exterior chart of note 52: `eps=p`, `S=p^-2`, `t_52=S/R=xi`, `e=N=Y/R`,
outer momentum `f zeta`, `zeta=V/p`. The inner and outer Jacobi blocks have zero cross bracket.
Direct differentiation of `xi=S/R` and `e=Y/R` gives, with the fixed mass factor `f` absorbed in
constants,

    {xi,f zeta_j}=-p xi^2 e_j,
    {e_k,f zeta_j}=p xi (delta_kj-e_k e_j).                                    (1.1)

These formulas are analytic through `xi=0`; Jacobi follows by continuity. This is not a read join.

For the coupling, expand

    f Psi = const * [ alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R ]

by Legendre polynomials on a fixed compact noncollision inner set. The `1/R` term cancels the
constant order. The first order cancels because `alpha beta=beta alpha`. Every remaining order
`n>=2` contains `R^(-n-1)=S^(-n-1) xi^(n+1)`. Multiplying by its fixed mass weight and summing the
uniformly convergent series therefore gives

    U_initial=-f Psi = xi^3 U_3,                                             (1.2)

with `U_3` holomorphic on a fixed complex tube and of size `O(p^6)`. The tube is chosen once from
the compact real set: the real inner Kepler circle action is holomorphic on a common neighbourhood
on a full period, and compactness plus its bounded derivative gives a saturated tube with a fixed
margin. No width depends on `d`.

### 1.2 Closure under brackets, generators and pullbacks

Let `W` be the class `xi^3 h`, with `h` holomorphic and bounded on that tube. By (1.1), for any
holomorphic `G`, the components of `X_G` have `xi`-degrees at least `2,1,1,0` in the
`xi,e,f zeta,inner` directions. If `F=xi^3 h`, then in `{F,G}=X_G F` the three outer terms have
degree at least four and the inner term degree at least three. Thus **brackets preserve W**;
Cauchy on a fixed fraction of the tube bounds any finite number of derivatives.

The inner Kepler circle action fixes `(xi,e,f zeta)` exactly. Hence inner averaging `A` and the
homological generator

    chi(F)=(1/omega) mean((s-pi) F o g_s),   {chi(F),H_inner}=F-AF,

both preserve `W`, with no domain loss. Integration by parts proves the displayed identity.

If `chi=xi^3 c`, (1.1) gives the more precise field weights

    X_chi(xi)=O(p xi^5),   X_chi(e)=O(p xi^4),   X_chi(f zeta)=O(p xi^4).       (1.3)

On its time-`v` flow, `|v|<=1`, consequently `xi(v)=xi(0)(1+xi(0)^4 s(v))` with `s` holomorphic.
Therefore `F o Phi_v` is again in `W`. The same formula differentiated by Cauchy controls all
finite orders. This proves preservation under Lie pullbacks, including at `xi=0`; no extension
theorem and no division by `xi` is used.

### 1.3 The first two means and the exponential remainder

Write `H=H_inner+F_outer+Z+D`, with `F_outer,Z` commuting with `H_inner`. With `P=P_1`, note 52's
exact remaining perturbation is

    (P-1)(F_outer+Z)+(P-1)D - int_0^1 (P_v-1)(D-AD) dv.                         (1.4)

Each term is in `W`: pullbacks preserve it, bracket primitives preserve it, and the last outer
term also has weight because `X_chi F_outer` is `O(p xi^4)` times the bounded outer derivatives.

Start with (1.2). The first generator has size `p^6`, so `{rho B,chi_1}` has size `p^9` and zero
inner mean (averaging commutes with the outer Kepler bracket and `A chi_1=0`). All other terms in
the first Lie expansion have size at least `p^12`. Hence after one operation the mean is still the
original `-<Psi>` up to `p^12`. A second average adds only `O(p^12)` to the mean and leaves a
zero-mean defect `O(p^12)`. Both are in `W`.

Now apply the halving recursion. For completeness, with `m(G)=sup|X_G|`, `||G||=max(|G|,m(G))`
and one width loss `delta`, the variational equation and Cauchy give

    ||P_v G-G|| <= (K/delta)||chi||m(G).                                       (1.5)

If `||D||<=r`, `b>=m(F_outer+Z)`, `M` bounds averaging and primitive, then (1.4) has norm at most
`mu r/delta`, where `mu=KM[b+(2+3M)d]` and `d` bounds the initial defect. Taking successive losses
`1/(2N)` at least halves the defect, with
`N=floor(1/(4 mu))`. Here `b=O(p^3)`, `d=O(p^12)`, so `mu=O(p^3)` and `N>=c p^-3`.
After at most `N` steps the remaining defect is `O(p^12 2^-N)`, while the additional accumulated
mean is `O(p^12)`. Section 1.2 applies at every step. On a final fixed smaller tube, extracting
the holomorphic `xi^3` factor by the maximum principle gives

    U=-<Psi>+p^12 U_r = p^6 xi^3 u,      F=exp(-b0/p^3) xi^3 f,                  (1.6)

for some fixed `b0>0`, with `u,f` in `C^10` and constants free of `p,d`. The first average is
independent of outer velocity because the original potential is. The whole `U` is independent of
the canonical inner angle by construction. **This proves U-A and the absence of a negative `xi`
power in the normal-form data.** No derivative in `p` is claimed or needed.

## 2. The pointwise inputs are now consequences

### 2.1 Chart, full nonlinear field and exact clock

Put `x=pH`. The spin triangle, `C=sigma p+p^2 v`, gives

    x^2+(2C/rho)x+p^2|s|^2/rho^2-K=0,
    x=-C/rho+sqrt(C^2/rho^2+K-p^2|s|^2/rho^2).                                 (2.1)

The positive root and `q0=x^2/K` are smooth at `p=C=0`, and `q0=1+O(p)`. For `|c|<=1/2`,
`f=(k-cm)/l`, `g=m x f` are smooth since `l>=sqrt(3)/2`.

Write the full outer field, not a linear response:

    Ydot=V+deltaY,  Vdot=-KY/R^3+deltaV,
    deltaY=rho^-1 U_V=O(p^11 xi^3),  deltaV=-rho^-1 U_Y=O(p^8 xi^4).            (2.2)

The powers follow from (1.6), `dV=p dzeta`, `xi_Y=-p^2xi^2N`, `N_Y=p^2xi(I-NN^T)`; only the
`p^12` part can depend on `V`. The Kepler terms cancel exactly in `A=V x h/K-N`. For a general
weighted perturbation `M xi^3 g`, direct differentiation gives full rates `M xi^3` for inner
elements and `h`, `p M xi^3` for `A`, and `p M xi^4` for the extra `N` rate. These are nonlinear
identities evaluated at the actual state; no cross term is discarded.

The exact identities `R=H^2/(K W)` and `V=(K/H)m x (A+N)` follow by dotting/crossing
`A=V x h/K-N`. Thus the canonical outer clock is exactly

    dchi/dtime=H/R^2=sqrt(K q0)p^3 xi^2,
    dtime/dchi=q0^(3/2)/(sqrt K p^3 W^2).                                       (2.3)

Dividing the weighted rates by (2.3) leaves positive powers `xi` or `xi^2`, with `C^9` quotients.
The resulting rows are

    t'=0,  u'=p g_u,  v'=p g_v,  q0'=p^4 g_q,
    X'=p^4g_X+Omega Y1,  Y1'=p^4g_Y-Omega X,  Omega=p^4g_Omega.                (2.4)

Here `u=b/p^2`, `v=(C-sigma p)/p^2`; the pointwise `v` rate really is `p`, not `p^3`.
For completeness, the frame rate is computed from the circular quadrupole

    s'=-2 a0 p^3 W (k.N)(k x N)(1+O(p^2))+O(p^5),

and the weighted higher multipoles, which are `C^9` after section 1. With `k=cm+lf`,
`N=xf+yg`, one has `g.s'=-2a0p^3 c l W x^2(1+O(p^2))+O(p^5)` and `m'=O(p^5)`.
Since `k=s/|s|` and `L=s+rho h` is conserved,

    Omega=g.f'=(g.k'-c g.m')/l=-2a0p^3c W x^2+O(p^6).

Finally `c=sigma p+p^2v+O(p^3)` gives `Omega=p^4g_Omega`. The explicit factor `W=q0xi` shows
again that no pole is hidden in the frame rate. The inertial planar `A` rate is `p^4` by the same
quadrupole formulas, and the Kepler-cancellation error from `m` is only `O(p^6)`.

### 2.2 SLOW, both endpoints and ETA_SMOOTH

The frame calculation gives `theta'=1-Omega+kappa`, `phi'=a-Omega`, hence

    psi'=1-a+kappa,   a=(X A'.g-Y1 A'.f)/e^2,
    kappa=(Y x deltaY)/H=O(p^10 xi^2).                                          (2.5)

The `Omega` term cancels exactly; `|a|<=|A'_plane|/e=O(p^4)`. For any such system with all rates
`O(p)`, its first variational equation is `V'=DG1(Phi)V`. Gronwall bounds `V`; at order `k`,
Faa di Bruno gives the same linear equation plus a forcing containing only lower flow derivatives.
Induction through order 8 proves `C^8` dependence on section data. Designated rows of size `p^m`
have displacement `O(p^m)` in `C^8`, because integration and Faa di Bruno retain the row factor.
A `j`-derivative is `d` times a `t`-derivative, with `d<=1`.

Invert the monotone `psi` clock and the `theta` circuit by the inverse function theorem. Exactly
`delta=psi_end-psi_0-2pi=-Delta phi=O(p^4)` in `C^8`. At either alignment choose `theta_s=0` near
`phi=0` and `theta_s=pi` near `phi=pi`; shrinking the fixed neighbourhood gives `|psi_0|<=pi/3`.
Then `cos psi_end>=cos psi_0-|delta|>=0`, so `W_f>=1` at both ends. This proves SLOW and ALIGN.

For the longitude, the canonical angle satisfies, in turns,

    lambda_dot/(2pi)=1/(2pi I^3)+(1/2pi)U_I=1/(2pi I^3)+p^6 xi^3 h_can.           (2.6)

The regular mean longitude of note 184 need not be literally the same angle as the canonical mean
anomaly. That causes no gap: any two such regular angles differ by a smooth function of the
reference directions and slow orbital elements (argument of periapsis and frame angle included).
The inner elements move by `p^6 xi^3` per unit time and every frame rate per `chi` is `p^3 xi`
times `C^9` data, hence `p^6 xi^3` per unit time by (2.3). Therefore the longitude used on the
section also satisfies

    lambda_section_dot/(2pi)=1/(2pi I^3)+p^6 xi^3 h,   h in C^9.                 (2.7)

This proves ETA_SMOOTH without the old FRAME-LON assumption. Section 1, (2.4) to (2.7), and the
flow induction replace all of P1 and P3.

### 2.3 N185-4 by a divided solve

The conic identity and (1.6) give, with `v=2u/(rho K q0^2)`,

    e^2-e0^2+p^4 W^3 v(e,psi,t,Y)=0,    e0^2=1-2q0D/(rho K).                    (2.8)

There is no inverse `W`. Set `delta=p^4 W0^3 d1`, `S=1+p^4 W0^2 cos(psi)d1`; then `W=W0 S`
exactly and (2.8) is equivalent to

    G(d1,l)=d1(2e0+p^4W0^3d1)+S^3v(e0+p^4W0^3d1,l)=0.                          (2.9)

On `|q0D/(rho K)|<=1/16`, `e0` is bounded below. With `R0=9 sup|v|/4` and `p` small, `T(d1)=
-S^3v/(2e0+delta)` maps `|d1|<=R0` into itself and is a contraction; equivalently
`G_d1>=1`. The implicit function theorem and induction on

    G_d1 D^alpha d1 = (terms involving only lower derivatives of d1)

give `||d1||_{C^8}<=C`, free of `p,d`. The outputs are exactly

    e-e0=p^4W^3g,  W=W0(1+p^4W0^2k),  g=d1S^-3,  k=cos(psi)d1.                  (2.10)

On `t>=0`, `W0>=0` and all trial points have `W=W0S>=0`; no analytic extension is needed.
Composition with the section flow retains the `C^8(j,z)` bounds at fixed `psi`. This proves P2.

### 2.4 The implicit graph zero and F restoration

At the leading zero `u1=u2=v=Y1=0`, with `phi=0` or `pi`, the Jacobian of (R) is nonzero: its
fast determinant is `-6`, and after eliminating the fast variables the slow determinant is
`-Lambda e^2`, with `e>=1/2`. The full divided field is `C^8` by sections 1 and 2, and its
perturbation is small. The implicit function theorem and the same derivative induction give
`z_*(t)` with five bounded `t`-derivatives. Higher derivatives of `z_*(dj)` carry `d^m<=1`.
This is the only use of J1/ROWS. It is the implicit zero of the angle-free divided field, not an
assertion about the later invariant-graph iteration.

For (1.6)'s `F`, work in the `theta` clock on exactly one circuit. The unscaled longitude and
its needed derivatives cost only fixed negative powers of `p` and `d`: the dominant rate is
`p^-3d^-3/2`. Put `eps=pd`. Since `p>=eps`, multiplication of the lifted longitude by `eps^3`
already makes the dominant rate uniformly bounded; enlarging that fixed power covers its nine
derivatives. Equations (1.6), (2.8) and Cauchy then make every perturbed derivative at most
`C eps^-B exp(-b0/p^3)`. For `Delta=Phi_F-Phi_0`,

    Delta'=DX_0(Phi_0)Delta+Q(Phi_0,Phi_F)+deltaX(Phi_F),                       (2.11)

with `Q` quadratic in `Delta`. Gronwall proves order zero; differentiating (2.11) and inducting on
`k` gives the same bound through order 8. The transverse return root and unscaling cost only fixed
powers, absorbed in `B`. This proves the restoration estimate rather than quoting note 185 (6).
On `log d>=-a/p^3`, its relative size against `p^-3d^-3/2` is `O(p^4)` when
`a(B-3/2)<b0`; note 185's stronger choice `a(B+J+10)<b0` suffices.

## 3. The exact main term and no-pole integration

Write the time integrand as

    p^3 dT/dpsi=q_f^(3/2)/(sqrt K W_f^2) F1F2F3F4,
    F1=(q0/q_f)^(3/2), F2=(W_f/W0)^2, F3=(W0/W)^2, F4=dchi/dpsi.                (3.1)

Sections 2.1 and 2.2 give `F1,F4=1+O(p^4)` in `C^5`; (2.10) gives `F3=1+O(p^4)`.
For `F2`, `e0^2-e_f^2=2(q_f-q0)D/(rho K)`, so the numerator and its derivatives of
`(W0-W_f)/W_f` are `O(p^4d)` times derivatives of `1/W_f`.

On the band `1-e_f^2` is comparable to `d` and `e_f>=1/2`, hence

    W_f>=1-e_f>=(1-e_f^2)/2>=c d.                                               (3.2)

Every positive `(j,z)`-derivative of `e_f` is `O(d)`: a `j`-derivative acts on `D=djg`, and a
`z`-derivative of `q_f` is multiplied by `D=O(d)`. Thus every positive derivative of `W_f` is
`O(W_f)`. Faa di Bruno for `W_f(1/W_f)=1` yields `D^k(1/W_f)=O(1/W_f)`, and likewise for
`1/W_f^2`. Leibniz therefore gives

    ||(W0-W_f)/W_f||_{C^5}<=C p^4d/(c d)=C'p^4.                                (3.3)

So all four factors are `1+O(p^4)` in `C^5`. The only `W^-2` is the **exact** outer clock; the
frame, energy-root and eccentricity corrections introduce no other negative power.

Split the period into the whole frozen turn and the endpoint segment. The tangent half-angle
integral gives `mean(1/W_f)=(1-e_f^2)^(-1/2)`, and

    (1-e_f^2)/W_f^2=1/W_f-e_f(sin psi/W_f)'

gives `mean(1/W_f^2)=(1-e_f^2)^(-3/2)=:S`. The bulk error is at most `C p^4 S` in `C^5` by the
reciprocal bounds. The endpoint has length `delta=O(p^4)` and `W_f>=1`, so it is `O(p^4)` including
mixed derivatives. Division by `S` is harmless since `S>=1` and
`log S=-(3/2)(log q_f+log d+log j+log g)+const`; `log d` is constant and the other logarithms
have bounded derivatives. Therefore

    p^3T=2pi K(rho/(2D))^(3/2)(1+R_T),   ||R_T||_5<=Cp^4.                        (3.4)

By (2.7), the turns-minus-time integrand is

    p^6 W h F4/(sqrt K q0^(3/2)),

a **positive** power of `W` times bounded data. Its circuit integral is absolutely `O(p^6)` in
`C^5`; relative to the main term it is `O(p^6d^(3/2))=O(p^4)`. Hence

    p^3 omega=(K/I^3)(rho/(2D))^(3/2)(1+r),   ||r||_5<=Cp^4.                    (3.5)

Finally `I=Iinf(1+s)`, `s=p^2dj/Iinf`, and
`g=(2+s)/(2Iinf^3(1+s)^2)` give the exact scale identity

    K I^-3(rho/(2D))^(3/2)=p^3 A (dj)^(-3/2)(1+s/2)^(-3/2).                     (3.6)

The last factor is `1+O(p^2d)` in `C^5`. With `1+R=(1+s/2)^(-3/2)(1+r)`, this proves Theorem 1
before graph restriction. Restriction to `z_*(dj)` uses section 2.4 and costs only bounded
factors. With `F` restored, section 2.4 supplies Theorem 1's stated comparison.

## 4. Five derivatives, lower twist, ratio and offset

The model `M0=A(dj)^(-3/2)` satisfies `|M0^(k)|=A d^-3/2 c_k j^(-3/2-k)`. On `[2,5]` these
powers and `R` have five bounded derivatives; Leibniz gives `M_tw<=C0p^-3d^-3/2`.

For the lower bound on `I0`, put `delta=C_R(p^2d+p^4)`. Then

    |omega0'|>=A d^-3/2(39/10)^(-5/2)[(3/2)(1-delta)-(39/10)delta].

For `delta<=1/10` the bracket is at least `24/25`. Since `d<=1`, shrinking `p0` makes the
prefactor large enough to give `|omega0'|>=11`.

On `I0`, exact rational arithmetic gives

    (sup|M0^(k)|/min|M0'|)^2=(c_k/(3/2))^2(39/10)^5/(31/10)^(3+2k)<=25

for `k=1,...,5`. Writing `rest=omega0-M0=M0R`, Leibniz gives
`|rest^(k)|<=64 A d^-3/2 ||R||_5`. Shrinking `p0` makes this at most `m_model/10`, so

    M_tw<=5m_model+m_model/10,  min|omega0'|>=9m_model/10,
    kappa<=51/10 * 10/9=17/3<6.

Finally `r=[omega0(7/2)-gamma0-n]+e1`, and the nearest-integer bound gives
`|r|<=1/2+1/100=51/100`.

## 5. Residual and strict closure

The sole named unproved dynamical input is **ROWS/J1**. It supplies the leading divided return
field and hence the implicit zero `z_*`; it does not supply any pole estimate, clock estimate,
twist formula or restoration estimate. Those are proved above from the explicit potential,
exterior bracket, full Hamiltonian field and Kepler identities. If ROWS failed, Theorem 1 would
still hold on the section as a `C^5(j,z)` statement, but its restriction to the approximate graph
and the graph-based constants would not follow. The parent k2-graph claim remains open for
additional reasons outside this leaf (the exact invariant graph, area/flux and real error).

This is not strict closure: J1 is read from note 183 and has not been independently derived here,
and no second agent has checked this new whole argument. No conclusion is weakened to hide that
fact.

## 6. Checks run

```
uv run chemlean three_bodies/leaves/h4-k2-graph-centered-twist.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-centered-twist.chem.py
uv run ruff check three_bodies/leaves/h4-k2-graph-centered-twist.chem.py
uv run ruff format --check three_bodies/leaves/h4-k2-graph-centered-twist.chem.py
```

The exact current outputs are recorded in the returned structured result. The program checks
scalar algebra and inequalities only; the analytic and dynamical proof is the hand proof above.
No full-repository checks and no float run were made.
