# H4 K1: the angle-arc interface, with explicit constants and the corrected target tube

Lemma `h4-k1-data-angle-arc-interface`, kind computation (tractability 3/5).
Program: [h4-k1-data-angle-arc-interface.chem.py](h4-k1-data-angle-arc-interface.chem.py).

**Status: proved as an interface theorem; not strictly closed pending an independent whole-chain
check.** The previous version had two real errors. First, its section 6 reversed an inclusion:
a fixed-width chart tube cannot in general lie in the shrinking forward tube `R_(sigma_F d)`.
The correct target for S4a is the **d-free relative induction tube**, and direction (I) does embed
in that tube (section 6). Second, its values `C_F=29/4`, `C_I=32` were not collected from the
estimates. They are replaced by finite, displayed constant recipes (sections 3 and 4).

There are no read-only chart joins and no named `sorry` in this version. The inner chart is
identified by formulas, including at circular orbits. The h41/contract dictionary, the `Lambda`
band, the slice, and the `c=k.m` partials are derived below. This proves the interface only;
it does not prove D1--D4 or the normal-form induction itself.

## Sources, all read

* [r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md), **read in full**. I use
  its explicit outer inverse and its counterexamples, but recollect all constants here.
* [r2-g2-normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md), **read in
  full**. Source of the real box `K`; the box inequalities used here are re-derived in section 2.
* [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md), **read in
  full**. Source of the target tube's coordinate widths. Its own hypotheses are not reproved here.
* [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md), **read in full**. This is
  where the corrected direction-(I) inclusion is consumed.
* [h21-equivariant-normal-form](h21-equivariant-normal-form.md) and
  [h41-section-chart-uniform](h41-section-chart-uniform.md), **read in full**. h21 uses scaled
  Cartesian variables; it has no outer Kepler chart in its section 2. The dictionary to h41 is
  proved in section 5.
* [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md), sections 0--3,
  **read**, and [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md),
  **read in full**.
* [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md) and
  [r2-g1-h21-circle-action-complex-tube](r2-g1-h21-circle-action-complex-tube.md), **read in
  full**. Their closed-form Kepler calculation is independently put in chart form in section 1.
* Notes [95](../notes/95-b-forced-pair.md), sections 1--2, and
  [183](../notes/183-b-polar-torque.md), sections 1--2, **read**. They supply the definitions of
  `A,B,C,v`; the identities used below are re-derived.
* No outside paper is used. Banach fixed point, the inverse function theorem, Cauchy's integral
  estimate, and ODE uniqueness are used with their proofs indicated where they occur. Nothing
  rests on a source marked only as quoted. No float run is used.

## 0. Exact statement

Write `k0` for the outer mass constant (called `K` in the force) and `K_box` for the real box.
Inner `(q,u)` has gravitational parameter one. Outer `(Y',V')` has

    tau = rho (k0/|Y'| - V'.V'/2),     Lam = Y' x V',
    Lambda = (Lam.Lam)^(1/2),           ev = V' x Lam/k0 - Y'/|Y'|,
    e = (ev.ev)^(1/2),  m = Lam/Lambda,  ehat = ev/e,  nhat = m x ehat,
    N = Y'/|Y'|,  (cos theta,sin theta) = (N.ehat,N.nhat).

Roots are principal roots for the bilinear dot product. The explicit inverse is

    r = Lambda^2/(k0(1+e cos theta)),
    Y' = r(cos theta ehat + sin theta nhat),
    V' = (k0/Lambda)(-sin theta ehat + (e+cos theta)nhat).             (Psi)

Direct substitution gives `N x V'`-free conic identities, `Y' x V'=Lambda m`, `ev=e ehat`, and
the energy `tau`. Thus `Psi` is a right inverse and is injective modulo `2 pi` in `theta`.

The real box is

    a in [7/10,13/10], |b| <= 3/10, |c| <= 3/4,
    |Y'| >= 1/16, tau in [d/4,8d], |L| fixed by the family.

Assume `0<d<=d0<=1`, `16 d0 Lambda_+^2 <= rho k0^2/2`, and, on the enlarged box,
`p <= 2 rho sqrt(k0)/5`. On the smaller arc set the older condition
`p <= 5 rho sqrt(k0)/11`, `|s| <= 11/10` already suffices. Here
`Lambda_-=sqrt(k0)/2`, `Lambda_+=2 sqrt(k0)`. Section 2 proves the band on every centre used below.

The theorem has four parts.

1. A finite regularized inner atlas makes the Kepler circle action exactly
   `(lambda,a,b,k) -> (lambda+s,a,b,k)`, circular orbits included. Product angle/action tubes
   saturate with constant one in the chart (section 1).
2. The corrected outer directions (F) and (I) hold with the explicit constants of sections 3--4.
3. The h41 and contract charts are identified by analytic formulas, with d-free partial bounds
   away from `tau`; `c=k.m` and the slice `g=g0` are included (section 5).
4. Direction (I) embeds the final chart polydisc in the pullback of the **actual induction
   domain**. Its `tau` radius is `sigma'd`, its `theta` radius is at least `sigma'c1 d`, and its
   other radii are d-free (section 6).

## 1. The regularized inner atlas and exact translation

### 1.1 A finite atlas, regular at `e=0`

Put

    eps = u.u/2-1/r, a=-1/(2eps), w=sqrt(a), s=q x u,
    b=u x s-q/r, k=s/|s|, |s|^2=a(1-|b|^2).

Use six charts on the two-sphere, choosing an axis with `|k_i|>=1/sqrt(3)`. In each, choose a
fixed coordinate axis whose component along `k` is at most `1/sqrt(3)`, and set

    i0 = (e_j-k_j k)/sqrt(1-k_j^2),       g0 = k x i0.

These are analytic local frames. Write `kappa=b.i0`, `eta=b.g0`, so `b=kappa i0+eta g0`.

Away from `e=|b|=0`, let `varpi` be the angle of `b` in `(i0,g0)`, let `E` be eccentric anomaly,
and put `F=varpi+E`. The conic solution is

    r=a(1-e cosE),
    q=a(cosE-e)(b/e)+a sqrt(1-e^2) sinE (k x b/e),
    u=(w/r)(-sinE (b/e)+sqrt(1-e^2) cosE (k x b/e)).                    (K)

With `A=e cosE`, `B=e sinE`, direct expansion gives

    A=1-r/a=kappa cosF+eta sinF,   B=q.u/w=kappa sinF-eta cosF,
    lambda=F-B=F-kappa sinF+eta cosF.                                    (L)

This is the mean-longitude/Poincare chart of h41, not a chart using true longitude. At `e=0`,
`lambda` is the ordinary longitude of `q`, and `(K)` has its circular limit.

To prove regularity at `e=0` without dividing by `e`, use the inverse function theorem. At a
circular point `q=aN`, `u=a^(-1/2)T`, direct differentiation of `a,b` and of the longitude gives,
for variations `(dl,da,dkappa,deta)=(l,A,K,H)`,

    dq = (A-aK) N + al T,
    du = -(H+l)/sqrt(a) N + (2aK-A)/(2a^(3/2)) T.

These formulas are obtained from `delta a=2N.dq+2a^(3/2)T.du` and

    db=((N.dq)/a+2 sqrt(a)(T.du))N
       -((T.dq)/a+sqrt(a)(N.du))T.

They have a unique solution for every `(dq,du)`, so the eccentricity block is non-singular.
The semimajor-axis, longitude, and sphere blocks are non-singular as well. Hence the chart and
its inverse are analytic through `e=0`. Compactness of the real inner box gives a finite atlas
and a complex product tube of fixed width. On that tube, `F` is obtained from

    F=lambda+kappa sinF-eta cosF.

For `|kappa|,|eta|<=1/4`, `|Im lambda|<=1/8`, and `|Im F|<=1/4`, the right-hand map is a
contraction with constant at most `sqrt(kappa^2+eta^2) cosh(1/2)^(1/2)<1`. Banach's iteration
`F_(j+1)=lambda+kappa sinF_j-eta cosF_j` converges geometrically; its locally uniform limit is
holomorphic by Cauchy's integral formula. The real root agrees with (L).

### 1.2 The flow is exactly a translation

Define `T_s` in the chart by `lambda -> lambda+s`, fixing `a,b,k`. Away from `e=0`, differentiating
(L) gives `F'=a/r`, and differentiating (K) gives

    dq/ds=w^3 u,     du/ds=-w^3 q/r^3.

Indeed `q_F=(ar/w)u` and `F_s=a/r`, so `q_s=(a/r)(ar/w)u=a^2u/w=w^3u`.
This is exactly `X_I=w^3(u,-q/r^3)`. The two curves agree at `s=0`; their difference satisfies a
linear Gronwall inequality, so ODE uniqueness identifies `T_s=g_s`. The calculation is algebraic
and also holds on the complex chart. At `e=0` it holds by analytic continuation from the local
inverse already constructed, not by using an argument of pericentre.

Moreover `F -> F+2 pi` when `lambda -> lambda+2 pi`, by uniqueness of the Kepler root, and (K) is
unchanged. Thus `g_(s+2pi)=g_s`. In coordinates,

    g_s(lambda,a,b,k)=(lambda+s,a,b,k),       Dg_s=id.                   (1)

For a product tube `P=D_lambda x D_a x D_b x D_k`,

    union_(0<=s<2pi) g_s(P) = (full lambda circle) x D_a x D_b x D_k.     (2)

Every action, eccentricity, and frame radius is preserved **exactly**. This is S1/S2 with constant
one in the regularized chart. Cartesian transfer needs no Gronwall: if `C_F,C_I` are the chart
Lipschitz constants on the fixed tube, the Cartesian saturation constant is at most `C_F C_I`.
Those constants are d-free by the formulas above and Cauchy on a fixed margin.

For the homological equation, write `Z=<Z>+sum_(n!=0)Z_n e^(in lambda)` and
`omega=a^(-3/2)`. Then

    G=lambda-primitive of (Z-<Z>)/omega,
    G=sum_(n!=0) Z_n e^(in lambda)/(in omega).                            (3)

On the real box `1.07<omega<1.35`; on a small complex strip it is bounded away from zero. On a
strip loss `delta`, (3) gains only `2 sum_(n>=1)e^(-n delta)/n`, a d-free constant. Derivatives
gain the corresponding finite polynomial-in-`n` sum. There are no small divisors.

## 2. The real inequalities and the `Lambda` band

At a real centre write `R=|y|`. From `tau=rho(k0/R-|v|^2/2)>0`,

    |v|^2 <= 2k0/R,  R <= 4 rho k0/d,  R|v| <= sqrt(8 rho) k0 d^(-1/2).  (4)

The first follows directly; `tau>=d/4` gives `k0/R>=d/(4rho)`, hence the second. Also
`|s|^2=a(1-e_in^2)<=13/10<=(5/4)^2`.

The family definitions `|L|=rho sqrt(k0)/p`, `L=s+rho h`, and `pH=Lambda` give the exact formula

    Lambda = |sqrt(k0) n - p s/rho|,       n=L/|L|.

For `p<=2 rho sqrt(k0)/5`, the two triangle inequalities give

    |Lambda-sqrt(k0)| <= p|s|/rho <= (2/5)(5/4)sqrt(k0)=sqrt(k0)/2.

Therefore `Lambda_-<=Lambda<=3 sqrt(k0)/2<Lambda_+`. On the arc, replacing `5/4` by `11/10`
and the threshold by `5 rho sqrt(k0)/11` gives the same lower bound. This closes the old J3,
with an explicit mass-only p0 line on the enlarged box.

Finally `e0^2=1-2tau Lambda^2/(rho k0^2)>=1/2`, and

    1-e0 >= (1-e0^2)/2 = tau Lambda^2/(rho k0^2)
          >= d Lambda_-^2/(4 rho k0^2) =: c1 d.                            (5)

## 3. Direction (F): a fully collected constant recipe

Let `sigma<=sigma_F d`, `sigma<=1/10`, and let `(Y,V)` be in the relative Hermitian tube about
`(y,v)`. Write `Delta=|delta Lam|`. The mean-value estimates give

    |delta tau| <= 58 rho k0 sigma,
    Delta <= A sigma d^(-1/2),             A=(21/10)sqrt(8 rho)k0,
    |delta Lambda| <= 3 Delta,
    |delta m| <= 6 Delta/Lambda_-,
    |delta N| <= 3 sigma,
    |delta ev| <= C_ev sigma,
    |delta e^2| <= C_e2 sigma,  |delta e| <= C_e sigma,
    |delta ehat| <= C_eh sigma=2(C_ev+C_e)sigma.

The first four use (4) and `Delta<=Lambda_-/6`. The `ev` row uses `|v|Delta<=C sigma R|v|^2`,
**not** a separate worst bound on `|v|`; this is why it has no `d` loss. Explicitly,

    C_ev=4 sqrt(2k0) Lambda_+/k0 + 231/50 + 3.

To define the remaining constants, choose an auxiliary `sigma_F0<=1/1000` and put

    B_e=58 rho k0 Lambda_+^2 + 24 Lambda_+ A sqrt(d0)
        +174 rho k0 Lambda_+ A sigma_F0 sqrt(d0),
    C_e2=2B_e/(rho k0^2),       C_e=sqrt(2) C_e2,
    C_m=6A/Lambda_-,            C_eh=2(C_ev+C_e).

These come from `delta(tau Lambda^2)=Lambda_0^2 delta tau+tau_0 delta Lambda^2
+delta tau delta Lambda^2`. The program uses the rational bound `sqrt(2)<=3/2`.

The angle needs one cancellation. Put `E=N.(ehat+i nhat)`, `n=delta N`, `mu=delta m`,
`eta=delta ehat`. Multilinearity and `m0.mu=-mu.mu/2` give the exact bound

    |delta E| <= 2|n|+2|eta|+2|n||eta|+|mu|^2/2
                 +|n||mu|+|mu||eta|+|n||mu||eta|.                         (6)

The term linear in `mu` alone vanished because `N0.(mu x ehat0)=sin(theta0) m0.mu`.
Thus `theta` has no `d^(-1/2)` loss. Substitution yields `|delta E|<=C_T sigma`, where

    C_T=6+2C_eh+6C_eh d0+C_m^2/2+3C_m sqrt(d0)
        +C_m C_eh sqrt(d0)+3C_m C_eh d0.

For the full frame,

    |delta frame| <= C_frame sigma d^(-1/2),
    C_frame=2C_m+2C_eh sqrt(d0)+C_m C_eh sigma_F0 d0.

Impose the smallness conditions

    sigma_F0 d0<=1/10,       A sigma_F0 sqrt(d0)<=Lambda_-/6,
    C_e2 sigma_F0 d0<=1/4,   C_m sigma_F0 sqrt(d0)<=1,
    C_eh sigma_F0 d0<=1,     C_T sigma_F0 d0<=1/2.                       (7)

Then all roots are nonzero, `|e|>=1/2`, and `|delta theta|<=2|delta E|<=2C_T sigma`.
Consequently

    C_F=max(58 rho k0, 3A sqrt(d0), C_frame sqrt(d0), 2C_T/c1),
    sigma_F=min(sigma_F0, sigma'_cap/C_F).                                (8)

For `sigma<=sigma_F d`, every chart row is in `T_(C_F sigma/d)`, and
`Phi(R_(sigma_F d)) subset T_(sigma'_cap)`. The right inverse proves injectivity; the angle
variation is below `pi`, so there is one branch. Cauchy on a half tube gives a factor-two
Jacobian bound. Every constant in (7)--(8) is a finite mass-only expression.

## 4. Direction (I): a fully collected constant recipe

Choose `sigma_I0<=min(1/10,Lambda_-/2)` and `sigma'<=sigma_I0`. On `T_sigma'`,

    |delta tau|<=sigma'd, |delta Lambda|<=sigma',
    |delta frame|<=sigma', |delta theta|<=sigma'(1-e0).

Put

    B_I=Lambda_+^2+(8+sigma_I0)(2Lambda_++sigma_I0),
    C_Ie2=2B_I/(rho k0^2),  C_Ie=sqrt(2)C_Ie2,
    C_p=(2Lambda_++sigma_I0)/Lambda_-^2.

Then `|delta e^2|<=C_Ie2 sigma'd`, `|delta e|<=C_Ie sigma'd`, and
`|delta p|/p0<=C_p sigma'`. For `w=1+e cos theta`, the inequality
`|sin theta0|<=w0/sqrt(1-e0^2)` and `|delta theta|<=sigma'(1-e0)` yield

    |w-w0| <= C_w sigma' w0,       C_w=2C_Ie/c1+2+sigma_I0.                (9)

Require

    C_Ie2 sigma_I0 d0<=1/4,       C_w sigma_I0<=1/2.                      (10)

So `|w|>=w0/2`, and with

    C_r=C_p+2C_w+2C_p C_w sigma_I0,

one has `|r/r0-1|<=C_r sigma'`. Since the complex trigonometric functions are bounded by `2`
on the tube, `|delta(cos theta ehat+sin theta nhat)|<=8 sigma'`. Hence

    |Y-Y0|/|Y0| <= C_Y sigma',   C_Y=C_r+8+8C_r sigma_I0.                (11)

For velocity, do not bound the frame and the small vector `W=-sin theta ehat+(e+cos theta)nhat`
separately. Split coefficient changes from frame changes. At the real centre `|W0|>=1-e0`, and

    |delta coeff| <= (C_Ie/c1+4)sigma'(1-e0)=:C_coef sigma'(1-e0),
    |delta W| <= C_Wrel sigma'|W0|,  C_Wrel=C_coef(1+2sigma_I0)+2.

With `C_l=1/(Lambda_--sigma_I0)`, this gives

    |V-V0|/|V0| <= C_V sigma',
    C_V=C_l+C_Wrel+C_l C_Wrel sigma_I0.                                  (12)

Thus `Psi(T_sigma') subset R_(C_disp sigma')`, `C_disp=max(C_Y,C_V)`. Taking `C_I=2C_disp`
also bounds the relative Jacobian by Cauchy on a half tube. All constants are explicit.

## 5. The chart dictionaries, partials, `c=k.m`, and the slice

### 5.1 h21 and h41

h21's variables are `(q,u,Y',V')`; sections 1 and 3 give analytic chart functions of precisely
those variables. For h41, note 95 defines `A=V x h/k0-N`, and note 183 writes
`A=e(cos phi f+sin phi g)`, `N=cos theta_c f+sin theta_c g`. Since `Y'=p^2Y`, `V'=V/p`,

    h=Lam/p, H=Lambda/p, ev=A, ehat=cos phi f+sin phi g,
    nhat=-sin phi f+cos phi g.

Substitution in (Psi) gives h41's Kepler velocity

    V=(k0/H)(e sin(theta_c-phi)N+(1+e cos(theta_c-phi))N_perp),

and therefore **exactly**

    theta=theta_c-phi,       theta_c=theta+phi,       t=tau.              (13)

The last identity follows by direct scaling: `tau=-rho B/p^2`. No chart identification is left
to reading.

### 5.2 The contract's `C` and `v`

Note 183's exact definitions are `C=(|L|^2-1-rho^2H^2)/(2rho H)` and
`v=(C-sigma p)/p^2` (not `C/p`). With `H=Lambda/p`, `|L|^2=rho^2 k0/p^2`, they are equivalent to

    rho^2 Lambda^2+2rho(sigma p^2+p^3v)Lambda+p^2-rho^2 k0=0.            (14)

Thus

    dv/dLambda=-(rho Lambda+sigma p^2+p^3v)/(p^3 Lambda),
    dLambda/dv=-p^3 Lambda/(rho Lambda+sigma p^2+p^3v).                 (15)

On the band the denominator is bounded away from zero for small p. This is an explicit analytic
change, with d-free (indeed `O(p^3)` inverse) Jacobian. It also prevents a p-normalisation error
in any later Cauchy count.

The inner dictionary is section 1: `kappa,eta` are the two components of `b`; if note 183's
scaled `u1,u2` are used, then `b=p^2(u1 i+u2 g)`. The frame angles `phi` and the slice angle are
ordinary rotation coordinates. All these changes have d-free partials on the fixed tube.

For `c=k.m`, the product rule is exact:

    dc=dk.m+k.dm.                                                        (16)

The `dk` term is inner and d-free by section 1. For the outer factor, the Cartesian formulas are

    D Lambda=(Lam.D Lam)/Lambda,
    Dm=D Lam/Lambda-Lam(D Lambda)/Lambda^2,
    |D_Y Lam|<=|V|,       |D_V Lam|<=|Y|.

On the chart tube `Lambda>=Lambda_-/2`, `|V|<=C|y|^(-1/2)`, and `|Y|<=2|y|`; hence
`|D_Y m|<=C|y|^(-1/2)` and `|D_V m|<=C|y|`, with no `d`. Thus every Cartesian partial of `dc`
has the corresponding d-free bound. On the box `|c|<=3/4`, so `l=sqrt(1-c^2)>=sqrt(7)/4`, and
`c` and the frame are regular.

### 5.3 Why the slice needs no extra read join

The functions `(lambda,a,kappa,eta,c,phi,v,t,theta_c)` are invariant under simultaneous rotation
about `L`: their defining frames rotate equivariantly, while their components do not change.
They therefore descend to the quotient. The angle of `g` is a free rotation coordinate because
`g.L=0` and `l>0`.

If `gamma` is that angle and `X_rot` generates rotation about `L`, the representative on
`{gamma=gamma0}` is `X-gamma-rate(X) X_rot`. It is tangent to the slice, and on every invariant
chart function its rate equals the unreduced rate, since `X_rot` annihilates that function.
The only correction in non-invariant vector components is a frame rotation built from
`k'=(s'/|s|)-k(k.s')/|s|` and the analogous `m'` formula. These are exactly the tame frame rows;
no additional singular factor appears because `l>=sqrt(7)/4`. This proves the JR statement used
in S4a.

## 6. Direction (I) embeds in the actual normal-form domain

The induction tube `T_tau(c)` about `c=(q_r,u_r,y,v)` has coordinate widths

    tau a_q in q_i, tau a_u in u_i,
    tau |y| in Y'_i, tau c_m |y|^(-1/2) in V'_i.                          (17)

On a real centre `|v|<=sqrt(2k0)|y|^(-1/2)`. Let `C_in` be a Lipschitz bound for the inner chart
on its fixed product tube. By (11)--(12), the joint chart inverse lands in `T_(sigma_D/8)` as soon as

    C_I sigma'<=sigma_D/8,
    sqrt(2k0) C_I sigma'<=c_m sigma_D/8,
    C_in sigma'<=a_q sigma_D/8,
    C_in sigma'<=a_u sigma_D/8.                                          (18)

Choose `sigma_I` to be the minimum of `sigma_I0` and the four corresponding right-hand ratios.
Then, for every `sigma'<=sigma_I`,

    Psi_joint(T_sigma') subset T_(sigma_D/8) subset T_(sigma_D/2).        (19)

This is exactly the domain on which the d-free induction theorem states its remainder bounds.
Its chart polydisc has radii

    sigma'd in tau, sigma'(1-e0)>=sigma'c1 d in theta,
    sigma' in Lambda and the frame.                                      (20)

So the tau/theta radii are order `d`, with d-free lower constant `sigma'min(1,c1)`, and all
other radii are d-free. This is the inclusion S4a actually uses.

**Why the older section 6 was wrong.** It used `R_(sigma_F d) subset R_(C_I sigma')`, which goes
the wrong way for an embedding of the chart tube. In fact no fixed chart polydisc with a d-free
frame radius can lie in every `R_(sigma_F d)`. Rotate `(ehat,nhat)` by a small fixed angle,
holding `tau,Lambda,theta` fixed. Then `r` is unchanged while `Y` rotates by that angle, so
`|Y-Y0|/|Y0|` is a positive d-free number. It exceeds `sigma_F d` for all sufficiently small `d`.
The program checks a rational rotation explicitly. Thus the shrinking forward tube must not be
used as the target of (I); (19) is the correct and sufficient repair.

## 7. Consequences for the parent, and checks

The old Gronwall saturation factor `exp(2 pi Lambda)`, `Lambda<=900`, is unnecessary in the
regularized chart: (2) is exact. The reverse-time Gronwall repair is also unnecessary there.
The homological primitive is (3), with no small divisor.

For N0/S4a, use (19), not the reversed inclusion. The contract dictionary is (13)--(15), and the
slice argument is section 5.3. This supplies the chart interface only. D1--D4, the induction's
hypotheses R/N/S/J/O, and the normal-form theorem remain properties of their own leaves; nothing
here claims to prove them. No fixed-width chart over all of `K_box` is revived, and counterexamples
A/B/C of the outer-chart leaf remain true.

Strict closure still requires a second agent to check the whole argument. Until that check exists,
this leaf is not marked strictly closed.

Run:

    uv run chemlean three_bodies/leaves/h4-k1-data-angle-arc-interface.chem.py
      -> ok (7 theorems)
      prints the explicit rational forward/inverse constants and the data-tube margins
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-angle-arc-interface.chem.py
      -> ok (7 theorems), with no sorry listed

The seven theorems check the band, every smallness condition, both constant recipes, the actual
induction-tube inclusion, a rational rotation obstructing the old inclusion, the exact `v/Lambda`
dictionary, and the polynomial Kepler identities. All arithmetic is exact rational. The analysis,
chart formulas, and dynamics are the hand proof above, not numerical samples.
