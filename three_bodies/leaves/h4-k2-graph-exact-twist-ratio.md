# h4-k2-graph-exact-twist-ratio: the centred twist, pole-free in C^5

Leaf `h4-k2-graph-exact-twist-ratio`, serving k2-graph and H4/H6.
Program: [h4-k2-graph-exact-twist-ratio.chem.py](h4-k2-graph-exact-twist-ratio.chem.py).

**Status: proved-conditional.** This pass proves the three pointwise inputs
SLOW, N185-4 and ETA_SMOOTH instead of reading them. It also proves I3: `z_*`
is the implicit zero of the **angle-free averaged map**, not the invariant graph
constructed later in note 184. The exact small lift follows from the
`F`-restoration estimate, whose variational proof is included. Only two upstream
inputs remain: ND (the analytic normal-form data) and ROWS (the explicit leading
divided rows of note 183). They are named `sorry` in the program.

Conditional on ND and ROWS, the remainder `R` in
`omega0 = p^-3 d^(-3/2) P(j)(1+R)` has `||R||_C5 <= C p^4`, uniformly for
`exp(-a/p^3) <= d <= d0`. Also `M_tw <= 64 B p^-3 d^(-3/2)`,
`|omega0'| >= m >= 11`, `M_tw/m <= 17/3 < 6`, and the thresholds are `1/420`
and `1/150`. With `||e||_C1 <= 1/100`, the offset is at most `51/100` and
`|r_j| >= 10`. Strict closure is not claimed: ND and ROWS remain read joins,
and no second agent has checked this new proof.

## Sources and read status

Read here in full: [note 52](../notes/52-b-averaging.md),
[note 183](../notes/183-b-polar-torque.md),
[note 184](../notes/184-b-polar-band.md), and
[note 185](../notes/185-b-shrinking-band.md). Also read in full:
[r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md),
[r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md),
[r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md),
[r3-k2-graph-twist-size-five-derivatives](r3-k2-graph-twist-size-five-derivatives.md),
[r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md),
[r3-k2-graph-hyperbolic-m-ends-d-range-check](r3-k2-graph-hyperbolic-m-ends-d-range-check.md),
[r2-g6c-h62-perturbation-rates-xi3](r2-g6c-h62-perturbation-rates-xi3.md),
[r2-g6c-h63-long-period-twist](r2-g6c-h63-long-period-twist.md), and
[h22-spin-rate-and-frame-lock](h22-spin-rate-and-frame-lock.md).
The new derivations below do not cite a leaf as a proof; they use the original
definitions and write out the calculus.

No paper is used. Note 95 and note 101 are not read here; nothing is taken from
them directly. No float run is used as proof. All numerical comparisons in the
program are exact.

## 0. Data and the two remaining inputs

Let `I0=[31/10,39/10]`, `j=t/d`, `D=t(I+Iinf)/(2I^2Iinf^2)=d j g(j)`,
`I=Iinf+p^2t`, `q0=p^2H^2/K`, `xi=W/q0`, `W=1+e cos psi`, and
`e0^2=1-2q0D/(rho K)`. At entry write `q_f=q0`,
`e_f^2=1-2q_fD/(rho K)`, `W_f=1+e_f cos psi`. The section is
`theta=theta_s`, with `theta_s=0` near `phi=0` and `theta_s=pi` near `phi=pi`.
Shrink the fixed neighbourhood so `|psi_0|<=pi/3`; this is ALIGN, not a new
hypothesis on the orbit.

**ND (normal-form data; read, not reproved).** On a fixed complex tube around
the real slow domain, with Cauchy bounds free of `p,d`, the canonical chart of
notes 52 and 185 gives

    U = -<Psi> + p^12 U_r = p^6 xi^3 u,
    F = exp(-b0/p^3) xi^3 f.                                      (ND1)

Here `U` is independent of the inner mean longitude, `-<Psi>` is independent
of outer velocity, and `u,f` are analytic through `xi=0`. The inner angle is
the ordinary mean-anomaly angle of note 52, measured from a chart-fixed
reference direction. The coordinate change is rotation equivariant and
conserves `L=s+rho h`. This is exactly the seed whose absence would permit a
`1/W` pole. Its d-free tube is essential.

**ROWS (read from note 183 (2), (5), not reproved).** After division by
`Delta=2 pi a0 p^3` in the fast rows and by `Delta p^2` in the slow rows, the
angle-free return field at either alignment has leading part

    (2u2+wY1/4, 3u1, v, Lambda X Y1),
    Lambda=(15-35nu+w^2)/32>0.                                    (ROWS1)

Its coefficients extend smoothly to `e=1`. ND supplies the same regularity for
the higher-order terms. The only use of ROWS is the implicit-zero Jacobian in
section 3, not the invariant-graph iteration.

## 1. SLOW and ETA_SMOOTH are consequences of ND

### 1.1 The chart is regular at p=0

Put `x=pH`. Since `|L|=rho sqrt(K)/p`, the spin triangle and
`C=sigma p+p^2v` give

    x^2 + (2C/rho)x + p^2|s|^2/rho^2 - K = 0.                      (1)

The positive root is

    x = -C/rho + sqrt(C^2/rho^2 + K - p^2|s|^2/rho^2).

At `p=C=0` it is `sqrt(K)`, and the derivative of (1) in `x` is `2sqrt(K)`.
Thus `x`, `q0=x^2/K`, and `H=x/p` are smooth in the scaled slow data, with
`q0=1+O(p)`. The same triangle gives
`dC/dH=-(|L|^2-1+rho^2H^2)/(2rho H^2)`, bounded away from zero.
For `|c|<=1/2`, `l=sqrt(1-c^2)>=sqrt(3)/2` and
`f=(k-cm)/l`, `g=m x f`, `k=s/|s|` are smooth. This proves CHART.

### 1.2 The full nonlinear field, with no linear-response omission

Use the canonical outer pair `(Y,rho V)` and write the perturbation equations
as

    Ydot = V + deltaY,  Vdot = -K Y/R^3 + deltaV,
    deltaY = rho^-1 U_V,  deltaV = -rho^-1 U_Y.                    (2)

Because `U` enters through `xi^3`, and
`xi_Y=-p^2xi^2N`, `N_Y=p^2xi(I-NN^T)`,

    deltaY = O(p^5 xi^3),       deltaV = O(p^8 xi^4).              (3)

The mean part has no `V`, so actually `deltaY=O(p^11 xi^3)`. These are full
nonlinear rates, evaluated at the actual state. There are no discarded cross
terms. Every quotient is smooth through `xi=0`.

Define the **canonical outer clock** by `dchi/dtime=H/R^2`, where `h=Y x V`
and `H=|h|`. This is a smooth monotone clock; it need not be the geometric
angle when `deltaY` is nonzero. The definitions give exactly

    dchi/dtime = sqrt(K q0) p^3 xi^2,
    dtime/dchi = q0^(3/2)/(sqrt(K)p^3W^2).                         (4)

Let `h~=Y x Ydot=h+Y x deltaY`. If `n=m x N`, then
`n.Ndot=h~/R^2`, so h22's frame calculation gives

    theta' = 1-Omega+kappa,   kappa=(Y x deltaY)/H = O(p^10 xi^2),  (5)
    phi' = a-Omega,           psi' = 1-a+kappa,
    a=(X A'.g-Y1 A'.f)/e^2.

Thus the frame term cancels in `psi` exactly. Formula (4) has no hidden clock
error; the canonical-versus-geometric velocity correction is precisely
`kappa`, and is far below `p^4`.

### 1.3 The designated rows and the mixed-rate flow

The Kepler terms cancel in `A=V x h/K-N`. With (2), (3), ND and the smooth
chart, physical-time rates are `O(p^6xi^3)` for inner elements and `h`,
`O(p^7xi^3)` for `A`, and `O(p^7xi^4)` for the extra `N` rate. Division by the
clock leaves, in `C^9`,

    t'=0,       u'=p g_u,       v'=p g_v,
    q0'=p^4g_q, X'=p^4g_X+Omega Y1, Y1'=p^4g_Y-Omega X,
    Omega=p^4g_Omega, theta'-1=p^4g_theta.                         (6)

Here `u=b/p^2`, `v=(C-sigma p)/p^2`, and `e>=1/2`, so
`|a|<=|A'_plane|/e=O(p^4)`. Every `g` is `C^9` with constants free of `p,d`.
The mixed rates matter: the pointwise `v` rate is `p`, not `p^3`.

For `S'=e_theta+G1(S,chi)`, suppose `||G1||_C9<=pM` on a tube with margin
`4 pi pM`. Then `|Phi-S0-chi e_theta|<=4 pi pM`, and `V=D Phi` solves
`V'=DG1(Phi)V`, `V(0)=Id`. Inductively,

    (D^k Phi)' = DG1(Phi)D^kPhi + Q_k,                             (7)

where `Q_k` contains only `D^rG1`, `r>=2`, and lower derivatives of `Phi`.
Gronwall gives `||D^k(Phi-S0-chi e_theta)||<=C_kp`, `k<=8`.
If a row has `||G1_i||_C9<=p^mM`, integrating that row and applying Faa di
Bruno gives its displacement in `C^8` as `O(p^m)`. Apply this to (6): the slow
state is `C^8` in section data, while `q0-q_f`, `phi-phi_0`, and `theta-chi`
are `O(p^4)` in `C^8`.

Since `psi'=1-a+kappa=1+O(p^4)`, the inverse `chi(psi)` exists and has bounded
`C^8` derivatives. The circuit end `psi_end` solving
`psi+phi=theta_s+2pi` likewise has bounded derivatives, and

    delta := psi_end-psi_0-2pi = -Delta phi = O(p^4) in C^8.        (8)

At the ends `cos psi>=1/2+O(p^4)`, hence `W_f>=1/2` (and `>=1` after shrinking
`p0`). A `j`-derivative is `d` times a `t`-derivative, so composition with
`t=dj` costs no negative power of `d`. This is SLOW.

### 1.4 ETA_SMOOTH, including the frame longitude

The canonical mean-longitude rate in turns is

    1/(2pi I^3) + (1/2pi) U_I
      = 1/(2pi I^3) + p^6 xi^3 h_can.                              (9)

For the longitude used in note 184, choose the chart-fixed reference direction
of ND and project `g` onto the inner plane. The projection is nonzero for
`|c|<=1/2`. If `beta` is the angle between these two directions, then
`lambda_g=lambda+beta(k,g)`. This is an explicit smooth chart identity, not an
assumption that two longitudes have the same rate.

From `sdot=-rho hdot`, `k=s/|s|`, `m=h/H`, and `g=m x (k-cm)/l`, every frame
rate per `chi` is `p^3 xi` times a `C^9` function. Multiplying by (4) gives
`p^6xi^3` per unit time. Therefore

    lambda_g_dot/(2pi) = 1/(2pi I^3) + p^6xi^3 h,                  (10)

with `h` `C^9`-bounded. This is ETA_SMOOTH; FRAME-LON is proved by the
displayed `beta`, not read.

## 2. N185-4: solve the divided energy equation

The conic identity and (ND1) give, with `v=2u/(rho K q0^2)`,

    e^2-e0^2+p^4W^3v(e,psi,t,Y)=0.                                (11)

There is no inverse power of `W`. Put `c=cos psi`, `delta=p^4W0^3d1`, and
`S=1+p^4W0^2c d1`. Then `W(e0+delta)=W0S` exactly, and (11) becomes

    G(d1,l)=d1(2e0+p^4W0^3d1)+S^3v(e0+p^4W0^3d1,l)=0.             (12)

On `|q0D/(rho K)|<=1/16`, `e0` is bounded away from zero. Let `V=sup|v|` and
`R0=9V/4`. For `p` small and `|d1|<=R0`, `S in [1/2,3/2]`,
`|delta|<=1/16`, and `T(d1)=-S^3v/(2e0+delta)` maps the ball into itself.
Moreover

    G_d1 = 2e0+2delta+3S^2p^4W0^2cv+S^3p^4W0^3v_e >= 1.            (13)

Thus `T` is a uniform contraction and (12) has one root. The physical root is
that root: equation (11) puts it within `O(p^4)` of `e0`, while every `d1` in
the ball gives `|e-e0|=|delta|<=1/16`, and (13) makes the root unique in that
larger ball. The implicit function
theorem makes it `C^8`. Differentiating `G(d1(l),l)=0` gives
`G_d1 D^alpha d1=R_alpha`, where `R_alpha` contains only lower derivatives of
`d1`; induction yields `||d1||_C8<=C`, free of `p,d`. Finally

    e-e0=p^4W^3g,  W=W0(1+p^4W0^2k),
    g=d1S^-3,      k=cos(psi)d1.                                  (14)

On `t>=0`, `W0>=0` and every trial point has `W=W0S>=0`, so no extension is
needed. For small negative `t`, `W0>=q0D/(rho K)` and the same points lie in
ND's fixed complex tube. Composition with the section flow from section 1
preserves all `C^8(j,z)` bounds at fixed `psi`. This proves N185-4 without a
`1/W` division.

## 3. I3 and the exact small lift

### 3.1 The implicit zero is not the invariant graph

At either alignment, the fast equilibrium has `u1=u2=0`, `Y1=0`, and `v=0`.
By (ROWS1), the fast Jacobian and the slow Jacobian after eliminating the fast
variables are

    A=[[0,2],[3,0]], det A=-6,
    B=[[0,1],[Lambda e^2,0]], det B=-Lambda e^2.                   (15)

Both are nonzero uniformly as `e->1`. Coupling blocks cannot change
invertibility after the fast elimination. The full divided field is `C^8` in
`(t,z)` by ND and section 1. The implicit function theorem therefore gives
`z_*(t)` with bounded `t`-derivatives through order 5, uniformly in `p,d`.
Higher derivatives of `z_*(dj)` in `j` carry factors `d^m<=1`. This proves I3.
It does **not** prove existence of the invariant graph; that later construction
is not used in Lemma PF.

### 3.2 F restoration and C0m

Scale the lifted longitude by a fixed power of `eps=pd` so the unperturbed
field and its first nine derivatives are bounded. ND and sections 1 and 2 show
that this is possible, with every perturbed derivative at most
`C eps^-B exp(-b0/p^3)` for some fixed `B`. For two flows `Phi_0,Phi_F`, write
`Delta=Phi_F-Phi_0`. Then

    Delta' = DX_0(Phi_0)Delta + Q(Phi_0,Phi_F) + deltaX(Phi_F),     (16)

where `Q` is quadratic in `Delta`. Differentiate (16) successively. At order
`k`, Gronwall and the induction hypothesis bound `D^kDelta` by
`C_k eps^-B exp(-b0/p^3)`. The return-section root and unscaling cost only
fixed powers, absorbed into `B`. Hence the exact and `F`-free maps differ in
`C^8` by that bound. This is note 185 (6), now derived from ND.

With `a(B+J+10)<b0`, this difference tends to zero on the H6 range. Choose the
small real representative of the angle-row difference; for `p` small it is
`<1/100`. It is unique because two representatives differ by an integer. Thus
C0m follows, and is no longer a separate input.

## 4. Lemma PF: the pole-free centred remainder

Write the exact prefactor as

    P(j)=K(rho/2)^(3/2) I^-3g(j)^(-3/2)j^(-3/2),
    omega(j,z)=p^-3d^(-3/2)P(j)(1+R(j,z)).                         (17)

By (4),

    p^3 dT/dpsi = q_f^(3/2)/(sqrt(K)W_f^2) F1F2F3F4,
    F1=(q0/q_f)^(3/2), F2=(W_f/W0)^2,
    F3=(W0/W)^2, F4=dchi/dpsi.                                    (18)

Sections 1 and 2 give `F_i=1+O(p^4)` in `C^5` for `i=1,3,4`. For `F2`,

    e0^2-e_f^2=2(q_f-q0)D/(rho K),
    (W0-W_f)/W_f=(e0-e_f)cos(psi)/W_f.                             (19)

Since `q0-q_f=O(p^4)` in `C^8`, `D=djg`, and `e0+e_f>=1`, the numerator and
all its derivatives through order 5 are `O(p^4d)`.

Now `W_f>=1-e_f=(1-e_f^2)/(1+e_f)>=c d`. Positive-order derivatives of `e_f`
are `O(d)`: those in `j` act on `D=djg`, and those in `z` multiply `D=O(d)`.
Thus positive-order derivatives of `W_f` are `O(W_f)`. Faa di Bruno for
`W_f(1/W_f)=1` gives `D^k(1/W_f)=O(1/W_f)`, and likewise for `1/W_f^2`.
Leibniz in (19) yields

    ||(W0-W_f)/W_f||_C5 <= C p^4 d/W_f <= C'p^4.                   (20)

This is the entire no-pole cancellation. Hence the product in (18) is
`1+eps_T`, with `||eps_T||_C5<=Cp^4` at fixed `psi`.

Split

    p^3T = q_f^(3/2)/sqrt(K) [M+E_bulk+E_end],
    M=int_{psi_0}^{psi_0+2pi}W_f^-2dpsi = 2pi S,
    S=(1-e_f^2)^(-3/2).                                            (21)

The Kepler mean follows from
`(1-e^2)/W^2=1/W-e(sin psi/W)'` and the tangent half-angle integral
`mean(1/W)=(1-e^2)^(-1/2)`. By (20) and the reciprocal bounds,
`||E_bulk||_C5<=Cp^4S`. The endpoint integral has length `delta=O(p^4)` in
`C^5`, with `W_f>=1/2` and bounded mixed derivatives, so it is `O(p^4)` in
`C^5`. Since `S>=1` and `D^k(1/S)=O(1/S)` from
`log S=-(3/2)(log q_f+log d+log j+log g)+const`,

    p^3T=2pi K(rho/(2D))^(3/2)(1+R_T),  ||R_T||_C5<=Cp^4.          (22)

Using (10), the correction from turns to time is

    p^3(d omega/dpsi-(2pi I^3)^-1dT/dpsi)
      =p^6 W h F4/(sqrt(K)q0^(3/2)).                               (23)

It is a positive power of `W` times a bounded function. Integrating gives an
absolute `O(p^6)` in `C^5`. Division by the main term, at least `c d^(-3/2)`,
adds only `O(p^6d^(3/2))=O(p^4)` to the relative remainder. Therefore
`||R(j,z)||_C5<=Cp^4`. Composition with `z_*(dj)` is bounded by section 3.1.
This proves Lemma PF.

## 5. Twist size, slope, ratio, and offset

On `I0`, the model `omega_model=A j^(-3/2)`,
`A=K(rho/2)^(3/2)p^-3d^(-3/2)`, satisfies

    (sup|omega_model^(k)|/m_model)^2
      =(c_k/(3/2))^2(39/10)^5/(31/10)^(3+2k)<=25,                 (24)

for `k=1,...,5`, where `m_model=min|omega_model'|`. The program checks all
five exact fractions. Lemma PF and `P^(m)=O(1)` give, for small `p`,

    M_tw=max_{1<=k<=5}sup|omega0^(k)|<=64B p^-3d^(-3/2).           (25)

The prefactor `I^-3g^-3/2` is `1+O(p^2)` in `C^5`; each positive derivative is
`O(p^2d)`. Combining it with `R=O(p^4)` and Leibniz gives
`|(omega0-omega_model)^(k)|<=m_model/10`, `k<=5`, after shrinking `p0`.
Consequently

    M_tw/m <= (5+1/10)/(1-1/10)=17/3<6,
    m >= (9/10)m_model.                                            (26)

Since `d<=1`, `m_model` grows like `p^-3`; choose `p0` so `m_model>=110/9`.
Then `m>=11`. The decision-leaf thresholds at `kappa<=6` are
`N<=1/(60kappa+60)=1/420` and density variation `<=1/(25kappa)=1/150`.

Finally let `r=omega0+e1-n-gamma0`, with `||e||_C1<=1/100`. Section 3.2 gives
the real lift `|e1|<=1/100`. Take `n` nearest to `omega0(7/2)-gamma0`. Then

    |r(lambda,7/2)|<=1/2+1/100=51/100,
    |r_j|>=11-1/100=1099/100>=10.                                  (27)

## 6. Residuals, joins, and checks

The only unproved inputs are **ND** and **ROWS**. ND is the analytic averaging
and fixed-tube statement (ND1), including the `p^12` improvement of note 185;
ROWS is the explicit leading divided field (ROWS1). If ND's tube or constants
depended on `d`, sections 1 to 4 would not be d-uniform. This is now the precise
upstream obstruction, not a possible pole hidden in SLOW, the root, or the
longitude rate.

Not touched: the actual invariant-graph construction, absolute `C^1` smallness
of the real error, J-area, the range of J-flux, or the twist-free `C^4`
sublemma. The thresholds in section 5 are conditional on those separate facts.
This leaf does not close H6 or S4(EXCL).

The joins made only by reading are ND and ROWS. The chart/twist identification
is the definition of the same angle-free section map; ALIGN is the fixed section
choice; EXACT_CHI is (4); FRAME-LON is (9) to (10); I3 is (15) and the implicit
function theorem. Leibniz, Faa di Bruno, Gronwall, the inverse and implicit
function theorems, and the Kepler integral are used with the steps shown above.
No claim rests on a paper seen only quoted.

`uv run chemlean three_bodies/leaves/h4-k2-graph-exact-twist-ratio.chem.py`
prints `not finished (20 theorems; resting 2 on sorry, 12 on assumptions)`;
no theorem fails. `uv run chemlean --sorries` on that file lists exactly
`input_normal_form_data` and `input_regular_divided_rows`. `ruff check` and
`ruff format --check` both pass on the program. The program checks scalar
arithmetic only; it has no derivatives or integrals. The analytic arguments
above are hand proofs, not machine-checked analysis.
