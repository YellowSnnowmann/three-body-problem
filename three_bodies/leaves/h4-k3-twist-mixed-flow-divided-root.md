# h4-k3-twist-mixed-flow-divided-root: weighted normal form, real jets and return time

Lemma `h4-k3-twist-mixed-flow-divided-root` (serves `k3-twist`). Checks:
[h4-k3-twist-mixed-flow-divided-root.chem.py](h4-k3-twist-mixed-flow-divided-root.chem.py).

**Status: proved-conditional; not strictly closed.** This pass replaces the old five downstream
reads by derivations. The only read input left is **NF-MAJORANT**, stated precisely in section 2:
the fixed-tube Kepler/Lie majorants of note 52. The weighted Banach spaces, the two preparatory
steps, the full nonlinear rates, the chart, the lock, both clocks, the divided root, the endpoint
estimates and the exact return-time and turns integrals are proved below. The quotient construction
in section 4 also removes the old FRAME-LON assertion about a specially referenced mean longitude.
No second agent has checked this version, so `strict_closed=false` even apart from NF-MAJORANT.

Two corrections to the previous version matter. First, `t<0` is covered on the actual exterior
chart, including zero reconstructed velocity; no Seeley extension and no extra angular exclusion
is used. Second, the return-time assertion is now proved, not inferred from the flow and root.
For time its prefactor has no `I^(-3)`; that factor belongs to turns.

## Sources and the one remaining read join

* [Note 52](../notes/52-b-averaging.md), sections 1 to 4: **read in full**. Section 1 is
  re-derived in sections 1 and 3 below. Sections 2 and 3 supply NF-MAJORANT; their recursion is
  then used in the weighted proof of section 2. Section 4 is re-derived by the weighted lemmas.
* [Note 185](../notes/185-b-shrinking-band.md), sections 1 to 4: **read**. Its (1) to (5) are
  not taken as proof here. They are the statements checked against the derivation below.
* [Note 95](../notes/95-b-forced-pair.md), section 1: **read**. Used for `Psi`, `A`, `B`, `h`.
* [Note 183](../notes/183-b-polar-torque.md), sections 1 to 3, and
  [h22-spin-rate-and-frame-lock](h22-spin-rate-and-frame-lock.md): **read**. Their frame formulas
  and circle means are recomputed in sections 3 and 4. No J-number is imported as a premise.
* The two r3 N185 leaves, the r3 centred-return and chart-split leaves, and the h4 weighted-Lie,
  nonlinear-clock and centred-return leaves: **read** as the previous attempts. This file does not
  cite their conclusions in place of a step.
* Gronwall, Faa di Bruno, inverse/implicit function, Cauchy and contraction arguments are written
  out at their points of use. No outside paper, float run or numerical evidence is used.

**NF-MAJORANT (read; the sole program `sorry`).** On a fixed nested complex exterior tube, the
inner Kepler circle action, its first derivatives, its inverse frequency and its Hamiltonian field
have uniform bounds. There are the constants `M_a,K` of note 52 for averaging and time-one Lie
pullbacks, with the stated fixed domain losses and Cauchy estimates. After two steps these give
`C^11` bounds on a smaller fixed tube. The tube contains `xi=0`, has widths independent of `p,d`,
and the bounds are uniform in `p`. This is exactly the analytic input of note 52 sections 2 and 3;
the required compactness/Picard estimates are not redone here. Nothing else is read as a premise.

The band hypotheses `|u|<=U0`, `|v|<=V0`, `e in [1/2,1+r0]`, `|c|<=1/2` and `|t|<=t1` are
hypotheses, not sorries. In particular `v` bounded gives `c=sigma p+p^2 v+O(p^3)` and `c=O(p)`.
`F` is omitted, as in the assigned lemma. No claim is made that an actual parabolic orbit returns.

## 1. Exterior chart and the weight-three seed

Use `xi=1/(p^2 R)`, `N=Y/R`, `zeta=V/p`, `q0=p^2 H^2/K`, `W=1+A.N=q0 xi`, and canonical outer
pair `(Y,rho V)`. Direct differentiation of `xi,N` gives

    dY xi=-p^2 xi^2 N,                 dY N=p^2 xi (I-NN^T),
    {xi,rho V_j}=-p xi^2 N_j,          {N_k,rho V_j}=p xi (delta_kj-N_k N_j).       (P)

The inner/outer cross brackets vanish because the phase space is a product. Jacobi for (P) follows
by continuity to `xi=0`. Thus the Poisson coefficient in the `xi` direction has weight two and the
other exterior coefficients have weight one.

For fixed bounded inner `q`, put `z=p^2 xi q`. On a small complex tube the two vectors
`N+beta z`, `N-alpha z` have norms bounded away from zero, including at reconstructed `zeta=0`.
The Legendre expansion, with `lambda_mass nu=gamma` and expansion parameter `p^2 xi r`, gives

    Psi=lambda_mass p^2 xi [nu r^2 P2(N.q/r)(p^2 xi)^2+O((p^2 xi)^3)],
    U=-rho Psi=p^6 xi^3 u0(xi,N,zeta,inner).                              (1)

Here `u0` is holomorphic on the fixed tube. The dipole cancels because `alpha+beta=1`; every remaining
term has weight at least three. Equation (1) is the literal expansion of
`lambda_mass[alpha/|Y+beta q|+beta/|Y-alpha q|-1/R]`. Averaging over the inner longitude at fixed
outer position preserves (1) and leaves no `zeta` dependence. This proves COUPLING-DIV and
EXT-POISSON rather than reading them.

For `r>=0`, let `A_r` be bounded holomorphic functions with bounded derivatives through order `r`
on a fixed tube, and `I_r={xi^3 f:f in A_r}`, with `||xi^3 f||_{I_r}=||f||_{A_r}`. These are Banach
spaces. Multiplication `I_r.I_s -> I_min(r,s)` is continuous. On a nested tube, Cauchy turns a
bound in `A_(r+1)` into one in `A_r`.

## 2. Weighted normal form

**(a) Brackets.** If `F=xi^3 f` and `G` is holomorphic, (P) gives

    {F,G}=xi^3 [ (X_G^xi/xi)(3f+xi f_xi)+X_G^N.f_N+X_G^zeta.f_zeta+X_G^w.f_w ],  (2)

where `X_G^xi=O(xi^2)`, `X_G^N,X_G^zeta=O(xi)`. Every quotient in (2) is regular. Thus brackets
preserve the ideal, with one derivative and a fixed domain loss.

**(b) Average and primitive.** The inner Kepler flow fixes all exterior variables. Write
`D=sum D_k exp(i k lambda)`. Then

    A D=D_0,                    chi_D=sum_(k!=0) D_k exp(i k lambda)/(i k omega),

solves `{chi_D,H_inner}=D-A D`. Fourier coefficients commute with multiplication by `xi^3`, so
`A` and `chi` preserve `I_r`. Their bounds are NF-MAJORANT.

**(c) Pullbacks.** For `chi=xi^3 c`, (P) gives

    X_chi^xi=O(xi^5), X_chi^N=X_chi^zeta=O(xi^4), X_chi^w=O(xi^3).              (3)

Its flow therefore writes `xi o Phi_v=xi(1+xi^4 s)`, with `s` holomorphic. Pullback preserves the
ideal; variational equations and Cauchy give the `C^r` bounds.

**(d) The recursion.** In note 52's notation, with `P=P_1`, the new defect is exactly

    D'=(P-1)(F+Z)+(P-1)D-int_0^1 (P_v-1)(D-A D) dv.                              (4)

If `D,Z` are in the ideal, every term is in it. The last assertion for `(P-1)F`, where `F=rho B`
is not in the ideal, follows from (3) and `d_xi F,d_zeta F=O(p^2)`. Induction proves that every
generator, mean, defect and pullback stays in `I`. With `b=O(p^3)`, `d=O(p^6)`, note 52's
`mu=O(p^3)` and `N=floor(1/(4 mu))`, NF-MAJORANT yields the exponential tail and fixed-tube `C^11`
bounds. These are the only lines using the read join.

**(e) The first two means.** Since `A chi=0` and `F` is angle-free,
`A{F,chi}={F,A chi}=0`. The first `O(p^9)` bracket therefore adds no mean; the next mean is
`O(p^12)`. Consequently

    U=p^6 xi^3 u+p^12 xi^3 u_12=p^6 xi^3 u_bar,                                 (5)

with `u_bar` in `C^11`, free of the inner longitude. The leading `-<Psi>` has no `zeta`; only its
`p^12` part can have it. This is U-A, now derived from NF-MAJORANT and section 1.

The same (3), applied to the leading `p^6` generator and summed over later smaller generators,
gives the forward and inverse displacement table

    Delta(inner)=O(p^6 xi^3), Delta N=Delta zeta=O(p^7 xi^4), Delta xi=O(p^7 xi^5).  (CHG)

Derivatives follow by Cauchy. No `d` enters any estimate.

## 3. Spin chart and the exact nonlinear rates

Put `m=h/H`, `k=s/|s|`, `c=k.m`, `l=sqrt(1-c^2)`, `f=(k-cm)/l`, `g=m x f`. For `|c|<=1/2`,
`l>=sqrt(3)/2`; these formulas are analytic. Also

    C(H)=(|L|^2-1-rho^2 H^2)/(2 rho H),        C_H=-rho-C/H.                     (6)

In the band `|C/H|<=rho/2`, so `H(C)` is analytic by the scalar inverse function argument:
`H-C(H0) C_H(H0)^{-1}(H-H0)` is a contraction on a fixed interval. Hence `q0=p^2 H(C)^2/K` is
analytic and `q0=1+O(p)`. The identity `|s|^2=I^2(1-|b|^2)` and `L=s+rho h` give the stated
`c=sigma p+p^2 v+O(p^3)`.

For a term `G=M xi^3 g`, Hamilton's equations in `(Y,rho V)` are

    delta dot Y=rho^(-1) M p^(-1) xi^3 g_zeta,   delta dot V=-rho^(-1) M p^2 xi^4 g_Y,  (7)

where `g_Y` is the regular quotient obtained from `dY xi,dY N`. Every inner slow element has rate
`M xi^3` times a regular factor. These are exact nonlinear equations, not a linear response.

From `A=V x h/K-N`, the Kepler terms cancel exactly and

    delta dot h=delta dot Y x V+Y x delta dot V=M xi^3 h_3,
    delta dot A=delta dot V x h/K+V x delta dot h/K-delta dot N=M p xi^3 a_3,
    delta dot N=(delta dot Y-N(N.delta dot Y))/R=M p xi^4 n_4.                        (8)

The middle estimate uses `R=p^(-2) xi^(-1)`, `V=p zeta`, and the smooth reconstruction of `h`;
no norm division by `xi` is performed. For the leading mean `M=p^6`, `g_zeta=0`, so `delta dot Y=0`.
For the `p^12` part, the exact outer clock uses `Y x dot Y` and has relative correction

    (Y x delta dot Y)/H=O(p^10 xi^2).                                             (9)

Divide by `dot chi=|Y x dot Y|/R^2=sqrt(K q0) p^3 xi^2(1+O(p^10 xi^2))`. With `M=p^6`, the
per-`chi` rates of inner slow elements and `h` are `p^3 xi` times regular functions, and those of
`A,N` are respectively `p^4 xi`, `p^4 xi^2`. Since `q0'=2p(pH)H'/K`, this proves

    t'=0, u'=p g_u, v'=p g_v, q0'=p^4 g_q,
    X'=p^4 g_X+Omega Y1, Y1'=p^4 g_Y-Omega X, phi'=a-Omega.                      (10)

Here `a=(X A'.g-Y1 A'.f)/e^2`, and every `g` is `C^9` after one derivative of the `C^11` data
and a Cauchy loss. The `p` rather than `p^3` in `u,v` is essential.

The leading quadrupole in (1) gives

    ds/dchi=-2 a0 p^3 W(k.N)(k x N)(1+O(p^2)),
    Omega=g.f'=-2 a0 p^3 c W x^2+p^6 omega_6.                                   (11)

The `p^6` remainder follows by parity and weight: the eccentric quadrupole correction costs
`|b|^2=O(p^4)` relatively, the octupole mean costs `|b|p^2=O(p^4)` relatively, higher multipoles
cost more, and the `p^12` term costs `p^6` per `chi`. The circle mean is computed from
`<r^2 P2>=a^2(1-3(k.N)^2)/4`; no separate rate-table read is used.

## 4. Kinematics, the two clocks and the orientation lock

`R=Q/W` and `V=(K/H)m x(A+N)` follow by dotting and crossing `A=V x h/K-N` with `N,h`.
If `n=m x N`, then `n.N'=theta'+Omega`, while `n.N'=|Y x dot Y|/(H R^2)=1+kappa` in the `chi`
clock. Thus, exactly,

    theta'=1-Omega+kappa, phi'=a-Omega, psi'=1-a+kappa.                         (12)

Equation (9) gives `kappa=O(p^10 xi^2)`. Also `e>=1/2` and `|a|<=|A'_plane|/e=O(p^4)`, so
`psi'=1+p^4 g_psi` and `theta'=1+p^4 g_theta` in `C^9`. The frame rate cancels in `psi` exactly.

**FRAME-LON removed.** Let `lambda` be any regular phase of the inner Kepler circle action and
`lambda_spin` another regular phase measured in the spin frame. On a simply connected chart of the
quotient by that action, `lambda_spin-lambda=beta` is a smooth function of the quotient data only.
It need not be a function of `(k,g)` alone. Every such quotient entry is either a slow inner
element or a frame direction, hence has physical-time rate `p^6 xi^3` times a regular function by
(7), (8) and (11). Therefore

    dot lambda_spin=I^(-3)+p^6 xi^3 h_lambda,

in radians, with `h_lambda` in `C^9`. This proves ETA_SMOOTH without CANON-LONG or FRAME-LON.

Finally `<W x^2>=1/2`, and the polynomial means from (11) give
`<a>=-(3 nu/8)p^4+O(p^6)`, `<Omega>=-a0 p^3 c+O(p^6)`. With `2a0 sigma=3nu/4`,

    Delta phi=int(a-Omega)dchi=2 pi a0 p^5 v+O(p^6)                              (13)

at `C^0`. Freezing changes the `X,Y1` integrand by `O(p^8)` and the `c` integrand by `O(p^6)`;
the mixed-flow estimates in section 5 prove these variation bounds. Equation (13) is LOCK, now
derived rather than read.

## 5. Mixed-rate real variational jets

Let `S'=e_theta+G1(S,chi)` on `0<=chi<=4 pi`, with all `S,chi` derivatives of `G1` through order
nine bounded by `pM`. For `Phi(chi,S0)`, put `V_k=D^k_(S0) Phi`. Then `V_0=Phi` and

    V_1'=DG1(Phi)V_1, V_1(0)=Id,
    V_k'=DG1(Phi)V_k+Q_k, V_k(0)=0 (k>=2),                                     (VE_k)

where `Q_k` is the Faa di Bruno sum over partitions with at least two blocks, involving only
`V_j`, `j<k`. Integrating `V' <= pM V+|Q_k|` from zero proves, inductively,
`|V_1-Id|<=4 pi pM exp(4 pi pM)` and `|V_k|<=C_k p`. The zeroth estimate is
`|Phi-S0-chi e_theta|<=4 pi pM`, which also keeps the flow in the enlarged tube.

For a designated row whose derivatives through order nine are bounded by `p^m M`, differentiate
`Phi_i-S0_i-chi delta_i theta=int G1_i(Phi)dchi`. Every Faa di Bruno term has one factor bounded
by `p^m M`; all flow factors are bounded by the preceding induction. Hence that row has `C^8`
defect `O(p^m)`. Applying (10) proves all rows `O(p)`, and `q0,X,Y1,phi,theta-chi` rows `O(p^4)`.

For either `a=psi` or `a=theta`, `da/dchi>=1/2`. The inverse `chi(a;S0)` is obtained by the
contraction `chi_(n+1)=a-a0-chi_n+a(chi_n)` on an interval; its `C^8` bounds follow by
differentiating `a(chi(a;S0);S0)=a`. The top derivative is the lower-order Faa di Bruno remainder
divided by `a_chi>=1/2`. This gives both clocks with `p,d`-free bounds and
`chi-(a-a0)=O(p^4)` in `C^8`. The section map needs the root only where `W0>=1`; hence Parts A
and B below are independent, and their later composition is not circular.

## 6. Divided energy root on the signed tube

Energy and `|zeta|^2/2-K xi=K(e^2-1)/(2q0)` give

    e^2-e0^2+p^4 W^3 v=0, W=1+e cos psi, e0=sqrt(1-2q0D/(rho K)), v=2u_bar/(rho K q0^2). (R)

Put `c=cos psi`, `delta=p^4 W0^3 d1`, `S=1+p^4 W0^2 c d1`, so `W(e0+delta)=W0 S`. Solve

    G(d1,l)=d1(2e0+delta)+S^3 v(e0+delta,l)=0.                                  (D)

Multiplication by `p^4 W0^3` gives (R), without dividing by `W0`.

On the shrunk signed tube take `V=sup|v|`, `R0=9V/4`, and `|x|<=1/16` for
`x=q0D/(rho K)`. Choose `p0` so that for `|d1|<=R0`, separately,
`|delta|<=1/16`, `|S-1|<=1/2`, and the three `O(p^4)` terms below have sum at most `3/16`.
Then `2e0+delta>=3/2` and `T(d1)=-S^3v/(2e0+delta)` maps `[-R0,R0]` into itself. Moreover

    G_d1=2e0+2delta+3S^2p^4W0^2cv+S^3p^4W0^3v_e>=1,                             (14)

and `|T_d1|<=1/2`. Banach gives one root, and the implicit derivative argument gives `C^8`.
Explicitly, differentiating `G(d1(l),l)=0` at order `k` isolates `G_d1 D^k d1`; all other terms
contain only lower derivatives. Induction and (14) give `||d1||_8<=C`, free of `p,d`.

Since `W^3=W0^3S^3`, the outputs are

    e-e0=p^4W^3 g_P, g_P=d1S^(-3), W=W0(1+p^4W0^2h_P), h_P=d1 cos psi,            (15)

with `C^8` bounds. For `t>=0`, `W0>=0`, so every trial point has `W=W0S>=0`; the unique root in
the ball is the physical one. For small `t<0`, `e0>1` and `W0>=x`. Along every trial segment
`|xi|<=2|x|/q0`, hence `t1` small puts it in the fixed complex tube. Analytic continuation is
therefore literally the same function `u_bar`, with the same Cauchy bounds. At `zeta=0` this is
still the regular exterior chart of section 1. Where `W<0` it is a mathematical root, not a claim
about a physical hyperbolic arc. This proves the signed part of N185-4.

Composing (15) with section 5 gives `g(psi,j,z)=g_P(psi,dj,Y(psi;j,z))`. At fixed `psi`, Faa di
Bruno bounds all `(j,z)` derivatives through eight; `dt/dj=d<=d0` causes no loss.

## 7. Endpoints and reciprocal derivatives

Over a `theta` circuit, `delta:=psi_end-psi0-2pi=-Delta phi` exactly. Section 5 gives
`||delta||_8<=Cp^4`; (13) gives `|delta|<=Cp^5`. At either section `|psi0|<=beta<pi/2`, so for
small `p`, `cos psi_end>=0` and `W_f=1+e_f cos psi_end>=1`.

For `e=e_f` or `e0`, `1-e^2=2qD/(rho K)` is comparable to `d`, and

    W=1+e cos psi>=1-e>=(1-e^2)/2>=c d.                                         (16)

Every positive `(j,z)` derivative of `qD` is `O(d)`: a `j` derivative of `D=d j g(j)` carries `d`,
and a `z` derivative of `q` multiplies `D=O(d)`. Since `e>=1/2`, the same holds for `e` and `W`.
Differentiating `W(1/W)=1` repeatedly therefore gives, for `1<=k<=8`,

    D^k(1/W)=O(1/W),             D^k(1/W^2)=O(1/W^2).                            (17)

Indeed each Faa di Bruno monomial has `m` numerator derivatives `O(W)` and denominator `W^(m+1)`.
This proves h63 steps 3a to 3c for both `W_f` and `W0`, with no read join.

## 8. Exact centred return time and turns

Write `q_f=q0` at entry and `W_f=1+e_f cos psi`. The exact outer clock gives

    p^3 dT/dpsi=q_f^(3/2)/(sqrt(K)W_f^2) F1F2F3F4,
    F1=(q0/q_f)^(3/2), F2=(W_f/W0)^2, F3=(W0/W)^2, F4=dchi/dpsi.                  (18)

By section 5, `F1-1=O(p^4)` in `C^8`. Also
`e0-e_f=2(q_f-q0)D/((e0+e_f)rho K)=O(p^4d)`, so `(W_f-W0)/W0=O(p^4)` in `C^8` by (16), (17).
Thus `F2-1=O(p^4)`. Equation (15) gives `F3=(1+p^4W0^2h_P)^(-2)`, and (12) gives
`F4=(1+p^4g_psi)^(-1)`. Neumann series in the Banach algebra `C^8` hence yield

    F1F2F3F4=1+eps_T,                 ||eps_T||_8<=Cp^4.                          (19)

No operation here divides by `W`; (17) is used only for the frozen `W0,W_f`.

Let `S=(1-e_f^2)^(-3/2)`. Split

    p^3T=q_f^(3/2)/sqrt(K) [int_(psi0)^(psi0+2pi)(1+eps_T)/W_f^2 dpsi
                            +int_(psi0+2pi)^(psi_end)(1+eps_T)/W_f^2 dpsi].        (20)

Tangent half-angle gives `int W_f^(-1)=2pi(1-e_f^2)^(-1/2)`. The identity
`(1-e_f^2)/W_f^2=1/W_f-e_f(sin psi/W_f)'` then makes the first main integral `2pi S`.
By (17), every derivative of the bulk error is bounded by `Cp^4/W_f^2`, hence by `Cp^4 S`
after integration. The endpoint interval has length `O(p^4)` in `C^8`, lies where `W_f>=1`,
and contributes `O(p^4)`. Since `log S` has bounded `(j,z)` derivatives, division by `S` preserves
the estimate. Using `1-e_f^2=2q_fD/(rho K)` proves

    p^3T=2pi K(rho/(2D))^(3/2)(1+R),             ||R||_8<=Cp^4.                    (21)

For turns, section 4 gives the rate correction `p^6 xi^3 h_lambda` in radians. In turns this
becomes, exactly,

    p^3(domega/dpsi-(2pi I^3)^(-1)dT/dpsi)=p^6 W q0^(-3/2)K^(-1/2)h F4.            (22)

The right side is absolutely `O(p^6)` in `C^8`, with a positive power of `W`. Integrating and
dividing by the main term, whose reciprocal derivatives are comparable to itself, gives

    p^3omega=(K/I^3)(rho/(2D))^(3/2)(1+r),       ||r||_8<=Cp^4.                    (23)

This completes the previously missing return-time proof and h63 Claim A.

## 9. The exact chart dichotomy

With `Omega_0(t)=K(rho/(2t))^(3/2)` and `P(D)=(K/I^3)(rho/(2D))^(3/2)`,

    P(D(t))=c(t)Omega_0(t), c(t)=I_inf^(3/2)(1+p^2t/(2I_inf))^(-3/2)               (24)

exactly. Thus `c-1=O(p^2(d+eta))` in value, while `d_j log c=O(p^2d)` with no `eta` derivative.
The centred errors are therefore `O(p^4)` against `P(D(t))` and `O(p^4+p^2d)` after
differentiation against `Omega_0(t)`; the value also carries `p^2 eta`.

For the physical chart `D_B=-rho B_phys/p^2`, energy and CHG give

    D_B-D=p^4 Theta, Theta=U/p^6+O(p^3).                                          (25)

At either alignment, `<r^2P2>=a^2(1-3l^2)/4`, hence
`Theta=gamma a^2(2-3c^2)W0^3/(4q0^3)(1+O(p^2))=(gamma/2)W0^3(1+O(p^2))>0`.
With `x=p^4Theta/D`, (23) is exactly
`p^3omega=P(D_B)(1+x)^(3/2)(1+r)`. The polynomial square check gives
`1+3x/2<=(1+x)^(3/2)<=1+3x/2+3x^2/8`; the relative physical-chart error is `O(p^4/d)` and its
leading coefficient is `(3/2)nu p^4W0^3/(1-e0^2)`. This statement needs `p^4<=M d`. Below that
scale the exact factor is not an asymptotic expansion, and for `d<p^4 theta_m/12` the physical
band maps to negative centred `t`. H64 uses the centred chart, so it takes (23), not (25).

Finally, (1), (2), (3), (4), (7), (8), (12), (15), (18), (19) and (22) show the algebraic source
of regularity: averaging and Lie pullbacks preserve weight three, clock division lowers it only to
weight one, frame and root operations are regular, endpoint integration introduces no denominator,
and the turns correction has positive `W` weight. The only singular factor is the exact frozen
Kepler integrand. No operation manufactures `xi^(-1)`.

## 10. Residual and checks

The sole unshown premise is **NF-MAJORANT** in the source section. If it is discharged, sections 1
to 9 supply the complete proof with no further read join. The band bounds on `u,v,e,c` remain
hypotheses of the assigned statement. Independent whole-argument review is still required for
strict closure. The previous U-A, CHART, RATES, KIN, FRAME-LON, LOCK, FLOW, IFT and h63 reads are
not residual joins here. Restoring the discarded exponential `F` and proving note 185 (6) are
outside this `F`-omitted lemma.

`uv run chemlean three_bodies/leaves/h4-k3-twist-mixed-flow-divided-root.chem.py` and
`uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-mixed-flow-divided-root.chem.py` were
run after this rewrite. Exact output is recorded at the foot of the program. It checks scalar and
polynomial identities only, not the analytic dynamics. No float run, full test suite, ruff run or
`general_theorem.chem.py --sorries` run was made; the latter full-repo checks belong to the final
judge. Only this leaf's two owned files were written.
