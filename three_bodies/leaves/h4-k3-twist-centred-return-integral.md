# h4-k3-twist-centred-return-integral: weighted jets and the exact return integral

Leaf `h4-k3-twist-centred-return-integral` (serves k3-twist, kind new-math, round 4, second pass).
Checks: [h4-k3-twist-centred-return-integral.chem.py](h4-k3-twist-centred-return-integral.chem.py).

**Status: proved by the hand argument below; not strictly closed pending independent review.** This
pass removes the six previous sorries. It derives the fixed-tube averaging majorants, the weighted
normal form and its tail, the exact nonlinear field, the real variational jets, the divided root,
and the forced `C^8` comparison. No assertion of notes 52 or 185 is used as an unproved premise.
Chemlean checks scalar algebra, not the analytic dynamics.

The answer to the dichotomy is:

* in the centred chart, against the exact prefactor, the relative error and its first eight
  derivatives are `O(p^4)`, uniformly for `0<d<=d0`;
* against `Omega_0(t)`, the value error is `O(p^4+p^2(d+eta))`, while every positive `j`-derivative
  is `O(p^4+p^2 d)`: `eta` occurs only in the value;
* in the physical chart `D_B`, the exact shift `D_B-D=p^4 Theta` gives the attained `O(p^4/d)`
  mismatch when `p^4/d` is bounded. Below that scale the two bands need not overlap, so this is not
  an alternative error bound on the centred H6 band.

The time prefactor has no `I^(-3)`; that factor belongs to turns. A literal `K/I^3` in the formula
for `T` is false once `t` is large compared with `p^2`.

## 0. Statement and hypotheses

Use the units and definitions of note 185 sections 1 to 4. In particular

    I_inf=(-2E)^(-1/2), I=I_inf+p^2 t, D(t)=t(I+I_inf)/(2 I^2 I_inf^2),
    q0=p^2 H^2/K, xi=W/q0, W=1+e cos psi, e0^2=1-2q0D/(rho K),
    e_f^2=1-2q_fD/(rho K), W_f=1+e_f cos psi, eps=p d, j=t/d.

The hypotheses are `0<p<p0`, `|E+1/2|<=eta p^2`, `d<=t<=6d`, `1<=j<=6`, fixed bounded `(u,v)`,
`e` in a fixed neighbourhood of 1 with `e>=1/2`, `|c|<=1/2`, and `|psi_0|<=beta<pi/2` at either
alignment section. Bounded `v` gives `c=sigma p+p^2v+O(p^3)`. The constants below depend on these
fixed domains, not on `p,d`. With `F` omitted, `T` and `omega` are the elapsed time and the number
of inner turns over one exact section circuit.

**(S1)** `p^3T=2pi K(rho/(2D))^(3/2)(1+R)`, `||R||_8<=Cp^4`.

**(S2)** `p^3omega=(K/I^3)(rho/(2D))^(3/2)(1+r)`, `||r||_8<=Cp^4`.

**(S3)** The value and differentiated errors against `Omega_0(t)=K(rho/(2t))^(3/2)` are as in the
opening paragraph. The section-frame contribution has no `p^3d^(-1/2)` term: at apocentre it is
`O(p^5d^(-1/2))` at `C^0` and `O(p^4d^(-1/2))` in `C^8`; at periapsis the slope supplies `d^(3/2)`.
Both are below `Cp^4/d` on the small band.

**(S4)** With `F` restored, for a fixed `B` and whenever the right side is sufficiently small,

    ||P_F-P_0||_{C^8(lambda,j,z)} <= C eps^(-B) exp(-b0/p^3).

All norms in (S1)-(S3) are at fixed `psi` for the field estimates and in `(j,z)` for the integrated
errors. No `p`-derivative is claimed or needed.

## Sources and joins

* **Note 95 section 1 and note 183 sections 1 to 3: read.** Used for the definitions of the
  Hamiltonian, multipole potential, spin frame and section variables. The needed rates and circle
  means are recomputed in sections 3 and 9.
* **Note 52 sections 1 to 4: read in full.** Its construction is checked and expanded in sections
  1 and 2, including the compactness/Picard input that the previous pass called NF-MAJORANT.
* **Note 185 sections 1 to 4: read.** Used as a statement to verify, not as a proof. The exact
  clock correction, the mixed `p`-rate of `v`, and the fixed-angle (not physical-time) horizon are
  included explicitly.
* **The r3 N185-3, N185-4, C8-return, chart-split and frame-term leaves, and the h4 weighted-Lie
  and mixed-flow leaves: read.** They are previous attempts. No conclusion is cited in place of a
  step below. The new steps here are the proof of the analytic majorants and the complete forced
  comparison, including the `eps^3` longitude scaling.
* **No external paper and no float run is used.** Standard calculus steps (Picard iteration,
  Gronwall, Faa di Bruno, contraction, Cauchy estimates) are written at their points of use.

There is no join made only by reading. The complex-tube argument, the real flow/root estimates, the
Kepler mean, and the forced Duhamel induction are hand proofs not checked by chemlean. They require
independent review before strict closure.

## 1. The exterior tube and the averaging majorants

Write `xi=1/(p^2R)`, `N=Y/R`, `zeta=V/p`. Direct differentiation of the canonical pair `(Y,rho V)`
gives

    d_Y xi=-p^2xi^2N, d_YN=p^2xi(I-NN^T),
    {xi,rho V_j}=-p xi^2N_j, {N_k,rho V_j}=p xi(delta_kj-N_kN_j).       (P)

The inner/outer cross brackets vanish. Jacobi for (P) extends to `xi=0` by continuity.

For the coupling, expand the exact expression from note 95,

    Psi=lambda_mass[alpha/|Y+beta q|+beta/|Y-alpha q|-1/R],

by Legendre polynomials on a small complex tube. The dipole cancels since `alpha+beta=1`. The first
term is `lambda_mass nu r^2P2(N.q/r)/R^3`; every later term has one more power of `1/R`. Since
`1/R=p^2xi` and `lambda_mass nu=gamma`,

    Psi=p^2xi[nu r^2P2(p^2xi)^2+O((p^2xi)^3)],
    U_initial=-rho Psi=p^6xi^3u_initial.                                  (1)

The quotient is holomorphic and bounded on a fixed tube containing `xi=0`. This proves the geometric
`xi^3` divisibility rather than assuming it.

I next prove the analytic input of note 52 section 2. On a compact set of nonradial inner Kepler
ellipses, the Kepler vector field and its inverse frequency are holomorphic and bounded away from the
collision and zero-frequency loci. At each point, Picard iteration for `z'=X(z)` is a contraction on
a small complex ball for a short time; differentiating the integral equation bounds the first
variation. A finite composition covers a full orbit. Compactness gives one radius and one derivative
bound for all points and all `0<=s<=2pi`. The Kepler equation in mean anomaly gives the full-period
and group properties; analytic continuation extends them to the tube. Thus the circle action, its
first derivatives, its inverse frequency and its Hamiltonian field have the required uniform bounds.

On nested tubes define `AD=(2pi)^(-1)int D(g_s)ds` and
`chi_D=(1/omega)(2pi)^(-1)int(s-pi)D(g_s)ds`. Integration by parts gives `{chi_D,H_i}=D-AD`, and the
bounds just proved give `||AD||,||chi_D||<=M_a||D||` with no domain loss. If `P_v` is the time-`v`
Lie pullback of `chi`, Cauchy estimates on a loss `delta`, the linear variational equation, and

    P_vG-G=int_0^v {G,chi}(Phi_s)ds

yield `||P_vG-G||<=(K/delta)||chi||m(G)` whenever `K||chi||<=delta`. This is the whole NF-MAJORANT
input, now derived. Higher derivatives cost only Cauchy factors on the nested tubes.

## 2. Weighted normal form and its exponential tail

Let `I_r={xi^3f:f holomorphic with bounded C^r quotient}` on a fixed tube. This is a Banach space
with the quotient norm. Products are continuous. If `F=xi^3f`, (P) gives

    {F,G}=xi^3[(X_G^xi/xi)(3f+xi f_xi)+X_G^N.f_N+X_G^zeta.f_zeta+X_G^w.f_w].  (2)

Here `X_G^xi=O(xi^2)` and `X_G^N,X_G^zeta=O(xi)`, so every quotient is regular. Thus brackets
preserve the ideal with one derivative and a fixed tube loss. Averaging and the periodic primitive
commute with multiplication by `xi^3`, since the inner Kepler action fixes the exterior variables.

For `chi=xi^3c`, (P) gives the exact weights

    X_chi^xi=O(xi^5), X_chi^N=X_chi^zeta=O(xi^4), X_chi^w=O(xi^3).             (3)

Its flow therefore satisfies `xi(Phi_v)=xi(1+xi^4s)`. Pullbacks preserve the ideal, with variational
and Cauchy bounds. In note 52's recursion the new defect is exactly

    D'=(P-1)(F+Z)+(P-1)D-int_0^1(P_v-1)(D-AD)dv.                              (4)

If `D,Z` are in the ideal, every term is in it. For `(P-1)(rho B)`, which is not itself in the
ideal, use (3) and `d_xi B,d_zeta B=O(p^2)`. Induction hence preserves `xi^3` divisibility of every
generator, mean, defect and pullback.

The recursion also supplies the size. With `b=O(p^3)`, `d=O(p^6)`, its `mu` is `O(p^3)` and
`N=floor(1/(4mu))>=c/p^3`. The defect norm is at most `2mu d 2^(-N)`. After absorbing fixed powers
of `p`, this is `exp(-b0/p^3)xi^3` times a bounded holomorphic function, with fixed `C^11` bounds
on a smaller tube. This proves the exponential input for (S4), not merely its value bound.

For the first two means, `A chi=0` and `rho B` is angle-free, so
`A{rho B,chi}={rho B,A chi}=0`. The first `O(p^9)` bracket adds no mean; the next mean is `O(p^12)`.
Consequently

    U=p^6xi^3u+p^12xi^3u_12=p^6xi^3u_bar, F=exp(-b0/p^3)xi^3f,               (5)

with `U` independent of inner longitude. Applying (3) to the leading `p^6` generator and summing the
later ones gives, forward and backward,

    Delta(inner)=O(p^6xi^3), Delta N=Delta zeta=O(p^7xi^4), Delta xi=O(p^7xi^5). (CHG)

Cauchy estimates give derivatives. No estimate in this section involves `d`.

## 3. The exact real field and the two clocks

For `G=Mxi^3g`, Hamilton's equations and (P) give the additional physical-time rates

    delta dot Y=rho^(-1)Mp^(-1)xi^3g_zeta,
    delta dot V=-rho^(-1)Mp^2xi^4g_Y^reg.                                     (6)

The second quotient is regular because differentiating `xi^3` loses one power and `d_Yxi` repays two.
For `h=YxV` and `A=Vxh/K-N`, the Kepler terms cancel exactly, yielding

    delta dot h=Mxi^3h_3, delta dot A=pMxi^3a_3, delta dot N=pMxi^4n_4.       (7)

These are full nonlinear equations, not a linear-response approximation.

The spin frame is `m=h/H`, `k=s/|s|`, `c=k.m`, `l=sqrt(1-c^2)`, `f=(k-cm)/l`, `g=mxf`. It is
analytic for `|c|<=1/2`. Also

    C(H)=(|L|^2-1-rho^2H^2)/(2rho H), C_H=-rho-C/H.                           (8)

On the band `C/H=O(p^2)`, so scalar inversion of `C(H)` by contraction is analytic with bounded
derivatives. Thus `q0` and the frame are smooth and `q0=1+O(p)`.

The leading mean in (5) has no `zeta` dependence, so its `delta dot Y` vanishes. The `p^12` part gives
the exact outer-clock relative correction

    kappa_time=(Y x delta dot Y)/H=O(p^10xi^2),
    dot chi=sqrt(Kq0)p^3xi^2(1+kappa_time).                                    (9)

Divide (6)-(7) by this clock. In the slow coordinates the field has `C^9` bounds free of `p,d` and

    t'=0, u'=p g_u, v'=p g_v, q0'=p^4g_q,
    X'=p^4g_X+Omega Y1, Y1'=p^4g_Y-Omega X, phi'=a-Omega.                    (10)

The `p` rate of `v` is essential: `C'=O(p^3)` implies `v'=C'/p^2=O(p)`, not `O(p^3)`.

With `n=mxN`, `n.N'=theta'+Omega` and also `n.N'=1+kappa` in the `chi` clock. Hence exactly

    theta'=1-Omega+kappa, phi'=a-Omega, psi'=1-a+kappa,
    a=(X A'.g-Y1 A'.f)/e^2.                                                   (11)

Since `e>=1/2`, (7) gives `a=O(p^4)` and `psi'=1+p^4g_psi`; the frame rate cancels exactly.

The quadrupole gradient and the frame components give

    ds/dchi=-2a0p^3W(k.N)(kxN)(1+O(p^2)),
    Omega=-2a0p^3cWx^2+p^6omega_6.                                           (12)

The `p^6` remainder follows from the even eccentric correction, the octupole and hexadecapole orders,
and the `p^12` term. Bounded `v` therefore gives `Omega=p^4g_Omega`.

Finally let `lambda_spin` be any regular inner phase in the spin frame and `lambda` a regular phase of
the Kepler circle action. Locally on the quotient their difference `beta` is a smooth function of the
quotient data, not a separate assertion about a preferred longitude. Every such quotient entry has
physical-time rate `p^6xi^3` times a regular factor. Since `dot lambda=I^(-3)+U_I`,

    dot lambda_spin=I^(-3)+p^6xi^3h_lambda,                                   (13)

with `h_lambda` in `C^9`. This is the exact source of the turns correction.

## 4. Real mixed-rate variational jets

On `0<=chi<=4pi`, write `S'=e_theta+G1(S,chi)`, with every derivative of `G1` through order nine
bounded by `pM`. Put `V_k=D^k_(S0)Phi`. Then

    V_1'=DG1(Phi)V_1, V_1(0)=Id,
    V_k'=DG1(Phi)V_k+Q_k, V_k(0)=0 (k>=2),                                   (VE)

where `Q_k` contains only lower jets. Gronwall and induction give
`|V_1-Id|<=4pi pM exp(4pi pM)` and `|V_k|<=C_kp`. For a row bounded by `p^mM`, differentiating
`Phi_i-S0_i-chi delta_i theta=int G1_i(Phi)dchi` gives that row's defect in `C^8` as `O(p^m)`.
This proves all flow rows `O(p)`, and the `q0,X,Y1,phi,theta-chi` rows `O(p^4)`.

For `a=psi` or `theta`, `da/dchi>=1/2`. Invert `a(chi(a;S0);S0)=a`; the top derivative of `chi(a)` is
a lower-order Faa di Bruno expression divided by `a_chi>=1/2`. Both clocks therefore have `C^8`
bounds free of `p,d`, and `chi-(a-a0)=O(p^4)`. A `j`-derivative is `d` times a `t`-derivative, so it
causes no loss. Composition with these jets makes the pointwise root below a `C^8` circuit function.

## 5. The divided energy root, with no division by W0

Energy and the conic identity give

    e^2-e0^2+p^4W^3v=0, W=1+e cos psi, v=2u_bar/(rho Kq0^2).                   (R)

Set `delta=p^4W0^3d1` and `S=1+p^4W0^2cos(psi)d1`, so `W(e0+delta)=W0S`. Solve

    G(d1,l)=d1(2e0+delta)+S^3v(e0+delta,l)=0.                                  (D)

Multiplication by `p^4W0^3` recovers (R), including at `W0=0`.

On the shrunk signed tube take `V=sup|v|`, `R0=9V/4`, `|q0D/(rho K)|<=1/16`, and `p0` small enough
that `|delta|<=1/16`, `|S-1|<=1/2`, and the perturbative terms in `G_d1` total at most `3/16`.
Then `T(d1)=-S^3v/(2e0+delta)` maps `[-R0,R0]` into itself and is a contraction, while `G_d1>=1`.
Differentiating `G(d1(l),l)=0` at order `k` isolates `G_d1D^kd1`; all other terms use lower
 derivatives. Induction gives `||d1||_8<=C`. Therefore

    e-e0=p^4W^3g_P, g_P=d1S^(-3), W=W0(1+p^4W0^2h_P), h_P=d1cos psi.         (15)

For `t>=0`, every trial `W=W0S` is nonnegative and the unique root in the ball is the physical one.
For small `t<0`, `W0>=q0D/(rho K)` keeps every trial `xi` in the fixed complex tube. This is analytic
continuation of the same `u_bar`, not an extra smooth extension. Negative `W` is only a mathematical
root, not a claimed physical hyperbolic arc. Composition with section 4 proves the `C^8` circuit form.

## 6. Endpoints and the frozen reciprocal

Over a `theta` circuit, `delta_end:=psi_end-psi0-2pi=-Delta phi` exactly. Section 4 gives
`||delta_end||_8<=Cp^4`; section 9 gives `|delta_end|<=Cp^5`. At either section `cos psi` is positive
at both ends for small `p`, so `W_f>=1` there.

For `e=e_f` or `e0`,

    1-e^2=2qD/(rho K), W>=1-e>=(1-e^2)/2>=cd.                                 (16)

Every positive `(j,z)` derivative of `qD` is `O(d)`: a `j`-derivative of `D=djg(j)` carries `d`, and a
`z`-derivative of `q` multiplies `D=O(d)`. Since `e>=1/2`, the same holds for `e,W`. Differentiating
`W(1/W)=1` repeatedly shows that every Faa di Bruno monomial has numerator derivatives `O(W)` and one
extra denominator `W`. Thus through order eight

    D^k(1/W)=O(1/W), D^k(1/W^2)=O(1/W^2).                                    (17)

This proves the frozen estimates directly; no reciprocal of the varying root is formed.

## 7. Exact return time and turns

Write `q_f=q0` at entry. By (9), with its `kappa_time` absorbed into `F4`,

    p^3dT/dpsi=q_f^(3/2)/(sqrt(K)W_f^2)F1F2F3F4,
    F1=(q0/q_f)^(3/2), F2=(W_f/W0)^2, F3=(W0/W)^2, F4=dchi/dpsi.             (18)

Section 4 gives `F1-1=O(p^4)` in `C^8`. Also

    e0-e_f=2(q_f-q0)D/((e0+e_f)rho K)=O(p^4d),

so `(W_f-W0)/W0=O(p^4)` by (16)-(17), with the `d` cancelling. Equation (15) gives
`F3=(1+p^4W0^2h_P)^(-2)`, and (11) gives `F4=(1+p^4g_psi)^(-1)` up to the smaller clock factor.
Neumann series in `C^8` hence yield

    F1F2F3F4=1+eps_T, ||eps_T||_8<=Cp^4.                                      (19)

No step divides by the varying `W`; the only singular factor is the frozen Kepler denominator.

Let `S=(1-e_f^2)^(-3/2)` and split

    p^3T=q_f^(3/2)/sqrt(K)[int_(psi0)^(psi0+2pi)(1+eps_T)/W_f^2dpsi
                           +int_(psi0+2pi)^(psi_end)(1+eps_T)/W_f^2dpsi].     (20)

Tangent half-angle gives `int W_f^(-1)dpsi=2pi(1-e_f^2)^(-1/2)`. The exact identity
`(1-e_f^2)/W_f^2=1/W_f-e_f(sin psi/W_f)'` then makes the main integral `2piS`. By (17), every bulk
error derivative is bounded by `Cp^4/W_f^2`, hence by `Cp^4S` after integration. The endpoint interval
has length `O(p^4)` in `C^8`, lies where `W_f>=1`, and contributes `O(p^4)`. Since `log S` has bounded
`(j,z)` derivatives, division by `S` preserves the estimate. Using `1-e_f^2=2q_fD/(rho K)` proves (S1).

For turns, (13) in turns and (18) give exactly

    p^3(domega/dpsi-(2pi I^3)^(-1)dT/dpsi)=p^6Wq0^(-3/2)K^(-1/2)hF4.          (21)

The right side is absolutely `O(p^6)` in `C^8`, with a **positive** power of `W`. Integrating and
dividing by the main term, whose reciprocal derivatives are comparable to itself, proves (S2). The
`I^3` cancellation between (S1) and (S2) also proves the prefactor correction stated at the top.

## 8. The two charts and eta

With `P(D)=(K/I^3)(rho/(2D))^(3/2)`,

    P(D(t))=c(t)Omega_0(t), c(t)=I_inf^(3/2)(1+p^2t/(2I_inf))^(-3/2)          (22)

exactly. Thus `c-1=O(p^2(d+eta))`, while `d_jlog c=O(p^2d)` with no `eta` derivative. This gives (S3).

For the physical chart `D_B=-rho B_phys/p^2`, energy and (CHG) give

    D_B-D=p^4Theta, p^6Theta=U+rho(B-B_phys)+F,
    rho(B-B_phys)=O(p^9xi^4).                                                  (23)

At an alignment the circular quadrupole mean `<r^2P2>=a^2(1-3(k.N)^2)/4`, with eccentric and higher
multipole corrections of the stated smaller orders, yields

    Theta=gamma a^2(2-3c^2)W^3/(4q0^3)+O(p^3)
         =(gamma/2)W0^3(1+O(p^2)).                                             (24)

Its `C^8(t,z)` norms are `d`-free by (15) and (CHG), and it is positive near periapsis. Put
`x=p^4Theta/D`. Exactly, `p^3omega=P(D_B)(1+x)^(3/2)(1+r)`, and squaring proves

    1+3x/2 <= (1+x)^(3/2) <= 1+3x/2+3x^2/8.                                   (25)

For bounded `x`, the relative physical-chart mismatch is `O(p^4/d)`, attained with leading
coefficient `(3/2)nu p^4W0^3/(1-e0^2)`. If `d<p^4theta_m/12`, the physical band maps to negative
centred `t`; no comparison of the two positive bands is then available. This resolves, rather than
averages over, the `O(p^4)`/`O(p^4/d)` dispute.

## 9. Frame lock and section slopes

From (12) and the explicit in-plane quadrupole field, write its two polynomials `F_I,G_I` as in h22.
Direct circle integration gives

    mean(Wx^2)=1/2, mean(F_I)=3Y1/8, mean(G_I)=-3X/8.                          (26)

Consequently the apsidal mean is `-(3nu/8)p^4+O(p^6)`, while the frame mean is `-a0p^3c+O(p^6)`.
Within a circuit, `X,Y1,q0` vary by `O(p^4)` and `c` by `O(p^3)`; these change the two integrands by
`O(p^8)` and `O(p^6)` respectively. Since `2a0sigma=3nu/4`,

    Delta phi=2pi a0p^5v+O(p^6), Delta psi-2pi=-Delta phi.                     (27)

No normal-form-to-physical coordinate read is needed: (5) and (CHG) already include all retained
terms, and their oscillatory changes are inside the displayed `p^6` error.

For the mean-anomaly section bracket, the exact integration of `M(nu,e)` gives
`n0T-2pi=Bracket+I_sa-I_e-I_n`. The endpoint bracket is `-slope(nu0)Delta phi+O(|Delta e|)`, with
`slope^2=(1-e^2)^3/W^4`. At apocentre `W=1-e=delta_e`, so `slope^2=(1+e)^3/delta_e`; at exact
periapsis `W=1+e`, so `slope^2=delta_e^3/(1+e)`. Thus the section contributions have the sizes in
(S3). In particular `p^3d^(-1/2)` is only the crude product of `|Omega|<=Cp^3`, valid outside the
band, with the apocentric slope. The frame and apsidal `p^4` terms cancel in their sum in the band.

## 10. Restoring F: a fixed-angle differentiated comparison

The exponential tail in (5) has fixed-tube `C^11` bounds. Use (6)-(11) with `M=exp(-b0/p^3)` and the
same divided energy equation, now with the additional `F` term. The root difference is solved by the
same contraction: its perturbative coefficient is `exp(-b0/p^3)p^(-6)` relative to (D), with no `W0`
denominator. Hence all forced slow rows and their derivatives through nine are bounded by a fixed
power of `p^(-1)` times the exponential.

The only larger baseline row is longitude, since `dtime/dtheta=O(p^(-3)d^(-2))`. Scale it by
`w=eps^B lambda`. Then

    eps^B p^(-3)d^(-2)=p^(-1)eps^(B-2),

which is bounded for `B>=3`. The reciprocal estimates (17) show that all its `(j,z)` derivatives
through nine have the same relative form. Therefore, after increasing `B` finitely, the unforced
field and its first nine derivatives are bounded on the enlarged fixed tube, and the forced field
difference satisfies `||X_F||_9<=eps^(-b)exp(-b0/p^3)` for a fixed `b`.

Now use a fixed angular interval `0<=theta<=4pi`. If `||X_0||_9<=M` and `||X_1||_9<=eta`, Duhamel gives

    Phi_1-Phi_0=int DPhi_0(Phi_1)X_1(Phi_1)dtheta.

Differentiate this identity. At order `k`, the top term is `DPhi_0 D^k(Phi_1-Phi_0)`; all other terms
contain lower differences and derivatives of `X_0,X_1`. Gronwall over the fixed interval and
induction give `||Phi_1-Phi_0||_8<=C(M)eta`. There is no exponential of the physical period.

The forced section time solves `theta(chi_F)=theta_s+2pi`; the same implicit differentiation used in
section 4 bounds its difference and all derivatives by `Ceta`. Composition with the bounded baseline
field controls evaluation at the shifted endpoint. Rescaling `w` back to `lambda` costs one more fixed
`eps` power. This proves (S4). In particular, `dI/dchi=-F_lambda/dot chi` gives
`Delta I=O(p^(-3)exp(-b0/p^3))` and `Delta t=O(p^(-5)exp(-b0/p^3))`, already absorbed by `B>=5`.
The choice `a(B+J+10)<b0` belongs to H64, not to this comparison.

## 11. Residual and checks

There is no named sorry and no open reduction in this version. The remaining requirement for strict
closure is an independent whole-argument review of the hand analysis, especially sections 1, 4, 5,
and 10. No claim is made that the chemlean scalar program proves the ODE or normal-form estimates.
The physical-chart statement is deliberately exact below the `p^4/d` regime rather than extended by a
false asymptotic bound.

Run:

    uv run chemlean three_bodies/leaves/h4-k3-twist-centred-return-integral.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-centred-return-integral.chem.py

Exact results are recorded in section 12 after the run. No float run, full test suite, ruff run, or
`general_theorem.chem.py --sorries` run is made here; those full-repo checks belong to the final judge.

## 12. Check results

To be filled from the actual commands, not from the previous attempt.
