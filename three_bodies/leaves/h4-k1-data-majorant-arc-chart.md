# h4-k1-data-majorant-arc-chart. The corrected arc chart and its explicit inverse

Lemma `h4-k1-data-majorant-arc-chart`, kind computation (tractability 3/5). It supplies the chart
interface for N0 and S4a after the Cartesian one-shot construction.
Program: [h4-k1-data-majorant-arc-chart.chem.py](h4-k1-data-majorant-arc-chart.chem.py).

**Status: proved-conditional, not strictly closed.** The outer chart, both directions (F) and (I),
the inner/contract dictionary, and the constants below are proved here on the explicit arc set `A`.
The only two mathematical inputs not proved in this file are **J-arc** (the exact arc lies in `A`)
and **J-NF** (the one-shot normal form exists on its stated Cartesian tube). No second agent has
reviewed this version.

This version repairs four defects in the preceding attempt.

1. The upper angular-momentum band no longer imposes the extra condition `p <= rho sqrt(K)/11`.
   The arc's own condition `p <= 5 rho sqrt(K)/11` gives `Lambda <= 3 sqrt(K)/2`.
2. The forward angle estimate is new. The old proof bounded the moving frame and then the angle;
   that does not give the required `d`-free angle bound. Here the angle is recovered from two scalar
   Kepler identities, whose estimates are `d`-free (section 4).
3. The inverse proof now keeps the cancellations between angle and frame at an apsis. A naive term-
   by-term frame estimate loses `1/(1-e)` there (section 5).
4. The normal-form inclusion is `Psi(T_s) subset T_tau(c)`, not a literal inclusion of a chart
   polydisc in a Cartesian polydisc. The old chain embedded `Psi(T)` but called it `T` (section 7).

## 0. Sources and the two remaining joins

Read for this version:

* [r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md), **read in full**. Used for
  the explicit Kepler inverse and counterexamples A, B, C. Its proofs of (F) and (I) are not copied:
  the angle and inverse arguments below replace them.
* [r2-g2-normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md), **read in
  full**. Used for the definitions of `A` and `K`, not for an unexamined proof of N0.
* [h41-section-chart-uniform](h41-section-chart-uniform.md), **read in full**. Section 2 gives the
  frame, slice, inner Kepler equation and the function `C`; section 3 gives the arc bounds.
* [h21-equivariant-normal-form](h21-equivariant-normal-form.md), sections 1 to 4, **read**. The
  normal form is constructed in Cartesian `(q,u,Y',V')`; no identification with an osculating chart
  is needed for the present lemma.
* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md), sections 0 and 1,
  **read**, and [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md), sections 0
  to 3, **read**. They define the contract variables `(lambda,theta,t,z)`.
* [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md), sections 1 to 4, **read**, for the
  inner Cartesian domain.
* [h4-k1-data-majorant-data](h4-k1-data-majorant-data.md), **read in full**. Its sections 5 and 6
  state the Cartesian tube and the one-shot normal form. This is **J-NF**, still conditional there.
* No external paper is used. No float run is used.

The joins are therefore exactly:

* **J-arc.** The exact arc of h41 section 3 lies in the explicitly listed set `A` below. This is a
  dynamical statement about the arc, not a gap in the chart estimates on `A`.
* **J-NF.** The sibling one-shot theorem supplies a normal form on `T_tau(c)` for some mass-only
  `tau0`. Section 7 proves the set inclusion once that theorem is supplied; it does not reprove the
  normal form.

All root, logarithm, trigonometric and Cauchy facts used below are proved in section 8. There is no
identity-theorem join: the chart identities are checked directly by algebra.

## 1. Arc data and a band proved from them

Write `K>0` and `rho>0` for the mass constants. The small family parameter is `p`, and
`|L|=rho sqrt(K)/p`. The scaled outer pair is `(Y,V)=(Y',V')`. On `A`,

    a in [4/5,6/5], |b| <= 1/5, |c| <= 1/2, r_in in [1/2,3/2], |u| <= 2,
    |s| <= 11/10, |Y| >= 1/8, |V| <= 4 sqrt(K),
    tau in [d/2,13d/2], |Y| <= 2 rho K/d, Lambda >= sqrt(K)/2,
    p <= 5 rho sqrt(K)/11,                                                   (A)

where `Lambda=|Y x V|` on the real set. Also `B<=0` gives `|V|^2 <= 2K/|Y|`. Every point of `A`
lies in the larger real set `K` of the normal-form-domain leaf, so `|Y|<=4 rho K/d` and
`tau<=8d` are also available when convenient.

Put

    Lambda_- = sqrt(K)/2,   Lambda_+ = 3 sqrt(K)/2,   c_1 = 1/(8 rho K).       (1.1)

**Lemma A (band).** On `A`, `Lambda_- <= Lambda <= Lambda_+`, hence
`K/4 <= Lambda^2 <= 9K/4`, and `1-e >= c_1 d`.

*Proof.* The lower bound is in (A). Since `L=s+rho h`, `rho H=|L-s|` and `Lambda=pH`,

    Lambda = p |L-s|/rho <= p(|L|+|s|)/rho
           <= sqrt(K) + 11p/(10 rho) <= 3 sqrt(K)/2.

For the gap, `1-e^2=2 tau Lambda^2/(rho K^2)` and `1+e<=2`, so

    1-e >= tau Lambda^2/(rho K^2) >= (d/2)(K/4)/(rho K^2)=c_1 d.              QED

The squared-band ratio is exactly `(9K/4)/(K/4)=9`. This removes the old band join without adding
a hypothesis. Take

    0<d<=d_0:=min(1,rho K/72).                                               (1.2)

On the real arc `1-e^2 <= (117/4)d/(rho K) <= 1/2`, so `e>=1/sqrt2`.

## 2. The full outer chart and its explicit inverse

For complex `(Y,V)` near a real arc point put

    r=(Y.Y)^(1/2), h=Y x V, Lambda=(h.h)^(1/2),
    tau=rho(K/r-V.V/2), ev=(V x h)/K-Y/r,
    e=(ev.ev)^(1/2)=(1-2 tau Lambda^2/(rho K^2))^(1/2),
    m=h/Lambda, ehat=ev/e, nhat=m x ehat.                                    (Phi)

All roots are principal roots. Define the true anomaly `nu`, without `arccos`, by

    cos nu=(Lambda^2/(K r)-1)/e,
    sin nu=Lambda(Y.V)/(K r e),
    z_nu=cos nu+i sin nu,   nu=nu_0-i log(z_nu/z_{nu,0}).                    (2.1)

The logarithm is local about the centre; section 4 makes its domain explicit. On the real set these
are the usual identities `Y.V=(K r/Lambda)e sin nu` and `1+e cos nu=Lambda^2/(K r)`. To see that the
complex pair really is a cosine and sine, use Lagrange's polynomial identity
`Lambda^2=r^2 V.V-(Y.V)^2`. Direct expansion gives

    (Lambda^2/(K r)-1)^2+(Lambda(Y.V)/(K r))^2
      =1-2Lambda^2/(K r)+V.V Lambda^2/K^2=e^2.                              (2.1a)

`cos^2 nu+sin^2 nu=1` on the whole complex tube, without an identity-theorem argument.

The independent outer coordinates are `(tau,Lambda,m,omega,nu)`, where `m` is a unit vector (two
coordinates) and `omega` fixes `ehat` in `m^perp`. Together with the six inner Cartesian coordinates
this is a chart before fixing `L,E` or taking the rotation quotient. In particular, the inner `k`
and the gauge coordinate were missing from the previous abbreviated six-plus-four description; they
are restored here.

For a complex orthogonal frame `(ehat,nhat,m)` put

    p_sem=Lambda^2/K, e^2=1-2 tau Lambda^2/(rho K^2),
    r=p_sem/(1+e cos nu),
    Y=r(cos nu ehat+sin nu nhat),
    V=(K/Lambda)(-sin nu ehat+(e+cos nu)nhat).                              (Psi)

Direct cross and dot products in the frame give

    Y x V=Lambda m,   (V x (Y x V))/K-Y/r=e ehat,
    V.V/2-K/r=-tau/rho,
    Y.V=(K r/Lambda)e sin nu,   Lambda^2/(K r)=1+e cos nu.                   (2.2)

On the small tubes below `r`, `Lambda`, `e` are the same principal roots in (Phi) and (Psi). Thus
`Psi o Phi=id` and `Phi o Psi=id`, modulo `2pi` in `nu`. Injectivity follows by applying the other
map; no identity theorem or inverse-function theorem is used.

For `sigma>0`, `R_sigma` is the outer Cartesian relative tube

    |Y-y| <= sigma |y|,   |V-v| <= sigma |v|                                 (R)

about a real arc centre, with Hermitian norms. For `s>0`, `T_s` is the outer chart tube

    |tau-tau_0| <= s d,   |Lambda-Lambda_0| <= s,
    ||frame-frame_0||_HS <= s,   |nu-nu_0| <= s(1-e_0).                      (T)

Here `frame=(ehat,nhat,m) in SO(3,C)`. The full tube is the product of `T_s` with the fixed,
`d`-free inner polydisc of section 6. The three counterexamples of the outer-relative-chart leaf
show why the `tau` and `nu` radii cannot be replaced by fixed `d`-free radii.

## 3. Constants for the forward direction

Define the following constants, all mass-only:

    C_tau=29 rho K,             C_h=(21/5) sqrt(rho) K,
    C_L=(25/12)C_h=(35/4)sqrt(rho)K,
    C_m=5C_h/Lambda_-=42 sqrt(rho),
    C_ev=97/5,
    C_A=(252/5)(Lambda_+/sqrt K)+12 Lambda_+^2/K=513/5.                     (3.1)

For the eccentricity variation define

    C_Q=C_tau Lambda_+^2+(39/2)Lambda_+ C_h+3C_tau Lambda_+ C_h/10,
    C_e2=2C_Q/(rho K^2),       C_e=sqrt(2)C_e2.                              (3.2)

Then define

    C_ehat=2C_ev+2sqrt2 C_e,
    C_frame=max(C_ehat,2(C_m+C_ehat)),
    C_cos=2C_A+2sqrt2 C_e,
    C_sin=2803/20+24sqrt2 C_e,
    C_z=1+C_cos+C_sin=1+6907/20+26sqrt2 C_e,
    C_nu=2C_z.                                                               (3.3)

Finally

    sigma_F=min(1/10,1/C_tau,Lambda_-/(12C_h),1/(4C_e2),1/(2C_z),1/C_m,
                c_1/(2C_A)),
    C_F=max(C_tau,C_L,C_frame,C_nu/c_1).                                    (3.4)

The binding angular-momentum threshold is `Lambda_-/(12C_h)=5/(504 sqrt(rho K))`; the denominator
threshold is `c_1/(2C_A)=5/(8208 rho K)`.

**Theorem (F).** If `0<sigma<=sigma_F d`, then (Phi) is holomorphic and injective on `R_sigma`, and
`Phi(R_sigma) subset T_{C_F sigma/d}`.

## 4. Proof of (F), especially the missing angle estimate

Write `r_0=|y|`. Since `sigma<=1/10`,

    |1/r-1/r_0| <= (3/2)sigma/r_0,   |r| >= r_0/2,
    |delta tau| <= rho sigma(3/2+21/10)K/r_0 <= C_tau sigma.                 (4.1)

Also `|delta h|<=(21/10)sigma r_0|v|`, hence both

    |delta h| <= C_h sigma d^(-1/2),
    |delta h| <= (21/10)sigma sqrt(2K r_0).                                  (4.2)

The first follows from `r_0<=2rho K/d`, the second from `|v|^2<=2K/r_0`. The threshold in (3.4)
gives `|delta h|<=Lambda_-/12`. Consequently `Lambda^2` stays in the right half plane and

    |Lambda| >= 3Lambda_0/4,   |delta Lambda| <= (25/12)|delta h|,
    |delta m| <= 5|delta h|/Lambda_-.                                        (4.3)

For the last two bounds, `Re(Lambda+Lambda_0)>=Lambda_0` and
`|delta Lambda^2|<=(2+1/12)Lambda_0|delta h|`; the formula for `delta m` is
`delta h/Lambda-h_0 delta Lambda/(Lambda Lambda_0)`.

The choice `sigma<=d/C_tau` gives `|delta tau|<=d`. The formula for `e^2` and (4.2) give
`|delta(e^2)|<=C_e2 sigma<=1/4`. Thus `|e|>=1/2` and
`|delta e|<=C_e sigma`, because `|e+e_0|>=e_0>=1/sqrt2`.

For `ev`, use the unsimplified local bound `|delta h|<=(21/10)sigma r_0|v|`. Then

    |delta ev| <= [4 Lambda_+/sqrt K+42/5+5]sigma=C_ev sigma.                (4.4)

The three terms are `|delta V||h|/K`, `|v||delta h|/K+|delta V||delta h|/K`, and
`|delta(Y/r)|`; use `r_0|v|^2<=2K`, `|v|<=4sqrtK`, and `sigma<=1/10`. It follows that
`|delta ehat|<=(2C_ev+2sqrt2 C_e)sigma`. The frame estimate for `m,nhat` is only
`O(sigma d^(-1/2))`, and `C_frame` in (3.3) collects it. This is harmless in (T), whose frame radius
is `C_F sigma/d`; it is not used for the angle.

**Angle.** Put `A=Lambda^2/(K r)`, `Q=Y.V`. By (2.1), `cos nu=(A-1)/e` and
`sin nu=Lambda Q/(K r e)`. The local bounds (4.1) to (4.3), `r_0>=1/8`, and `|Q_0|<=sqrt(2K r_0)`
give

    |delta A| <= C_A sigma,
    |delta cos nu| <= C_cos sigma,
    |delta sin nu| <= C_sin sigma.                                           (4.5)

For clarity, the three contributions to `delta A` are bounded as follows:

    |delta(Lambda^2)/(K r)| <= (63/5)Lambda_+ sigma sqrt(2K r_0)/(K r_0)
                              <= (252/5)(Lambda_+/sqrt K)sigma,
    |(Lambda_0^2/K)delta(1/r)| <= 12(Lambda_+^2/K)sigma.

For the sine, with `N=Lambda Q`,

    |delta N| <= (287/16)K r_0 sigma+(21/10)Lambda_+ sigma sqrt(2K r_0),

and `|K r e|>=K r_0/4`. The remaining term from `delta(1/(r e))` is at most
`4(Lambda_+/sqrt K)(3+4sqrt2 C_e)sigma`. These are exactly the coefficients in `C_sin`.

Thus `|delta z_nu|<=C_z sigma<=1/2`. Since `z_nu/z_{nu,0}` lies in the disc of radius `1/2` about
`1`, the logarithm in (2.1) is defined and `|delta nu|<=2C_z sigma=C_nu sigma`. This proves the
`d`-free angle bound that the frame argument did not establish. Also `A=1+e cos nu`, and the extra
condition `sigma<=c_1d/(2C_A)` gives `|delta A|<=C_A sigma<=c_1d/2<=w_0/2`; hence the denominator
of (Psi) is nonzero on the forward image.

The four entries of (T) now hold with `s=C_F sigma/d`: the `tau` row uses `C_F>=C_tau`; the
`Lambda` and frame rows use `d<=1`; the angle row uses `1-e_0>=c_1d` and `C_F>=C_nu/c_1`.
Holomorphy follows from the displayed formulas and the nonvanishing just proved. Injectivity follows
from `Psi o Phi=id`. QED

## 5. The inverse direction, with every constant collected

Define

    D_e=2(Lambda_+^2+18Lambda_++9)/(rho K^2),   E_e=sqrt2 D_e,
    C_w=2E_e/c_1+4,       C_p=3/Lambda_-,
    C_r=(4/3)(C_p+C_w),   C_Y=10+11C_r,
    C_W=sqrt2+12+2E_e/c_1,
    C_V=(12/11)(C_W(1+1/Lambda_-)+1/Lambda_-),
    C_*=max(C_Y,C_V),      C_I=2C_*,                                         (5.1)

and

    sigma_I=min(1/100,Lambda_-/12,1/(4D_e),1/(4C_w)).                        (5.2)

**Theorem (I).** If `0<s<=sigma_I`, then (Psi) is holomorphic on `T_s`, injective modulo `2pi`,
`Psi(T_s) subset R_{C_* s} subset R_{C_I s}`, and its Jacobian is at most `C_I` in the weighted
relative norms (tau in units of `d`, nu in units of `1-e_0`).

*Proof.* Write `w_0=1+e_0 cos nu_0>=1-e_0` and `delta=nu-nu_0`. First

    |delta(tau Lambda^2)| <= s d(Lambda_+^2+18Lambda_++9),
    |delta(e^2)| <= D_e s d <= 1/4,
    |delta e| <= E_e s d <= (E_e/c_1)s(1-e_0).                               (5.3)

Also `|delta p_sem/p_{sem,0}|<=C_p s<=1/4`.

For `w=1+e cos nu`, section 8 gives `|cos nu|<=2`, `|sin nu|<=2`, and
`|cos(nu_0+delta)-cos nu_0|<=3|delta|`, with the same bound for sine. The identity

    w_0^2-(1-e_0^2)sin^2 nu_0=(e_0+cos nu_0)^2                             (5.4)

gives `|sin nu_0|<=w_0/sqrt(1-e_0^2)`. Therefore

    |w-w_0|/w_0 <= (2E_e/c_1+2+e_0 s w_0)s <= C_w s <= 1/4.                  (5.5)

The `2` is the `sin` term and `e_0 s w_0<=2s` is the `cos delta-1` term. Since
`r/r_0=(p_sem/p_{sem,0})(w_0/w)`,

    |r/r_0-1| <= (C_p+C_w)s/(1-C_w s) <= C_r s <= 2/3.                         (5.6)

In particular `Re r>0`, so the principal root of `Y.Y` in `Phi o Psi` is exactly this `r`.

Let `D=cos nu ehat+sin nu nhat`. Changing angle at the centre frame costs at most `6|delta|`;
changing frame at the new angle costs at most `4s`. Thus `|D-D_0|<=10s`, and

    |Y-Y_0| <= r_0[10s+C_r s+10C_r s^2] <= C_Y s r_0.                        (5.7)

**Velocity, including the apsis cancellation.** Put
`W=-sin nu ehat+(e+cos nu)nhat`, so `V=KW/Lambda` and
`S_0:=|W_0|>=1-e_0`. Decompose the difference into three parts:

    A_0=-sin nu_0 delta ehat+(e_0+cos nu_0)delta nhat,
    B_0=W(nu,e,frame_0)-W(nu_0,e_0,frame_0),
    C_0=W(nu,e,frame)-W(nu,e,frame_0)-A_0.

Cauchy-Schwarz gives `|A_0|<=sqrt2 s S_0`. The coefficient bound above gives
`|B_0|<=(6+E_e/c_1)s S_0`. The cross part has one angle/eccentricity change and one frame change,
so `|C_0|<=(6+E_e/c_1)s^2 S_0`. Hence

    |W-W_0| <= C_W s S_0.                                                    (5.8)

This is the step missing from a term-by-term frame estimate: at an apsis the coefficients of the
frame variation have the same small factor `S_0` as `W_0` itself.

Finally `|Lambda|>=(11/12)Lambda_0`, and the centre-based decomposition
`delta V=K delta W/Lambda_0+K W_0 delta(1/Lambda)+K delta W delta(1/Lambda)` gives

    |V-V_0| <= C_V s |V_0|.                                                   (5.9)

All denominators are nonzero on `T_s`, so `Psi` is holomorphic; `Phi o Psi=id` gives injectivity.
For the Jacobian, apply the Cauchy estimate on the concentric half tube to `Psi-id`. A `tau`
derivative gains `d/(s d/2)=2/s`, and a `nu` derivative gains
`(1-e_0)/(s(1-e_0)/2)=2/s`; the other rows are identical. Thus the weighted Jacobian is at most
`2C_*=C_I`. QED

## 6. Inner and contract chart identifications, derived

The inner Cartesian pair `(q,u)` has

    r_in=(q.q)^(1/2), s=q x u, k=s/|s|, a^(-1)=2/r_in-u.u,
    b=u x s-q/r_in.                                                          (6.1)

On the inner real set `a in [7/10,13/10]`, `|b|<=3/10`, so
`r_in>=49/100` and `|s|^2=a(1-|b|^2)>=637/1000`. These formulas are analytic on the fixed inner
tube, with `d`-free bounds. In the h41 basis `(i,g)`, write
`kappa=b.i`, `eta=b.g`; these are regular at `b=0`, unlike an apse angle. The eccentric longitude
`F` and mean longitude `lambda` satisfy

    lambda=F-kappa sin F+eta cos F.                                          (6.2)

For `|kappa|,|eta|` small, iteration of `F=lambda+kappa sin F-eta cos F` is a contraction because
`|kappa cos F+eta sin F|<1` on the fixed complex strip. Its limit is holomorphic, and
`d lambda/dF=1-kappa cos F+eta sin F` is nonzero. This proves the inner identification, rather than
reading it.

Now recall h41's exact frame

    k=s/|s|, m=h/H, c=k.m, l=sqrt(1-c^2),
    f=(k-cm)/l, g=m x f.                                                     (6.3)

On the slice `{g=g_0}`, `m` and `c` determine the remaining frame angle. If `phi` is the apse angle
and `theta` the section angle, then

    ehat=cos phi f+sin phi g,   nhat=-sin phi f+cos phi g,
    N=Y/r=cos theta f+sin theta g,
    theta=phi+nu.                                                            (6.4)

This is an exact rotation in `m^perp`, not a small-`p` identification. Also
`Lambda=pH`, `tau=-rho B/p^2=t_B`, and h41's action is

    C=(|L|^2-1)/(2rho H)-rho H/2,   v=C/p,
    H=(sqrt(C^2+|L|^2-1)-C)/rho.                                            (6.5)

Thus `(a,kappa,eta,lambda,c,phi,v,tau,theta)` are the contract variables, subject to the same fixed
`L,E` and slice constraints as in h41. The outer chart here is `(tau,Lambda,m,phi,nu)`; the change
to `(tau,v,c,phi,theta)` is the explicit algebraic/trigonometric dictionary above. No normal-form
chart identification is needed: the one-shot map is already Cartesian, and S4a compares these
functions after pullback by `Psi`.

## 7. The correct embedding in the one-shot tube

The one-shot tube `T_tau(c)` of J-NF has inner coordinate widths `tau a_q`, `tau a_u` and outer
widths

    |Y-y| <= tau |y|,   |V-v| <= tau c_m |y|^(-1/2).                           (7.1)

On the real set, `|v|^2<=2K/|y|`, so `|v|<=sqrt(2K)|y|^{-1/2}`. Choose `c_m>=sqrt(2K)`. Then the
outer part of `R_rho` is contained in (7.1) with the same `tau=rho`. Take the inner radii of the
chart product smaller than `a_q,a_u`, and define

    s_NF=min(sigma_I,tau0/(2C_*)),   rho_NF=C_* s_NF<=tau0/2.                 (7.2)

Theorem (I) and the preceding velocity comparison give the actual inclusion

    Psi(T_{s_NF} x D_inner) subset R_{C_*s_NF} x D_inner
                              subset T_{tau0/2}(c) subset T_tau0(c).          (7.3)

This is the required embedding: a chart polydisc maps, **by `Psi`**, into the one-shot normal-form
tube. Pulling back the one-shot normal form by `Psi` therefore requires no forward chart estimate and
no shrinking `d`-disc. Conversely, (F) gives the standalone inclusion

    R_{sigma_F d} subset Phi^{-1}(T_{C_F sigma_F}),                            (7.4)

whose Cartesian width has exactly one power of `d`. It is not used in (7.3).

## 8. Elementary analytic facts used above

These are proved here so that none remains a textbook join.

* **Roots.** If `|eta|<=21/100`, the binomial series for `(1+eta)^(-1/2)` converges normally and
  `|(1+eta)^(-1/2)-1|<=|eta|/(2(1-|eta|)^{3/2})<=(5/7)|eta|`, because
  `(79/100)^3>=(7/10)^2`. The root has positive real part. Multiplying by `|eta|<=21 sigma/10`
  gives the inverse-root bound in (4.1). For `|delta(e^2)|<=1/4` about `e_0^2>=1/2`, the same branch
  gives `|e|>=1/2` and `|e+e_0|>=e_0`.
* **Trigonometry.** From the exponential series, for `|delta|<=1`,
  `|sin delta|<=2|delta|` and `|cos delta-1|<=|delta|^2`; indeed `sinh1<6/5` and
  `cosh1-1<3/5`. Also `|cos(x+delta)|<=2` and `|sin(x+delta)|<=2` for real `x`. The coefficient
  differences used in sections 5 and 7 are each at most `|delta|^2+2|delta|<=3|delta|`.
* **Logarithm.** If `|eta|<=1/2`, integrate `1/(1+t eta)` on `0<=t<=1` to get
  `|log(1+eta)|<=2|eta|`.
* **Contraction.** A uniform contraction on a closed complex strip has a unique fixed point. Its
  iterates converge normally by the contraction estimate, so the limit is holomorphic; this is the
  only analytic fact used for the inner Kepler equation.
* **Cauchy.** The one-variable contour integral on a circle gives `|f'(x)|<=M/r` when `|f|<=M` on
  the radius-`r` disc. Applying it coordinate by coordinate on the half tube proves the Jacobian
  statement in section 5.

## 9. Named sorries, residuals, and checks

The program has one named-sorry theorem with exactly two entries:

1. **J-arc:** the exact arc lies in `A` (h41 section 3, read).
2. **J-NF:** existence of the one-shot normal form on `T_tau0(c)` (the sibling data leaf, read).

There is no J1/J4 chart-identity sorry and no textbook sorry. The chart dictionary, inner Kepler
step, constants and set inclusions are shown above. Strict closure is still false: J-arc and J-NF
remain conditional inputs, and no second agent has checked the whole argument.

Run

    uv run chemlean three_bodies/leaves/h4-k1-data-majorant-arc-chart.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-majorant-arc-chart.chem.py

The program checks the exact scalar algebra of the band ratio `9`, the thresholds, the coefficient
simplifications `C_A=513/5`, `C_sin=2803/20+24sqrt2 C_e`, `C_nu=6927/10+52sqrt2 C_e`, and the inverse
weight identities. It does not pretend that finite samples prove the hand estimates. No float run is
used. Full-repository tests, ruff and `general_theorem.chem.py --sorries` are left to the final judge;
only the two assigned files were written.
