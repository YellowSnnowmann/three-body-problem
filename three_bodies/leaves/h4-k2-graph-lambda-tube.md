# h4-k2-graph-lambda-tube. CH-lambda on the full Cauchy tube

Lemma `h4-k2-graph-lambda-tube`, kind new-math. It serves
[r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md).
Program: [h4-k2-graph-lambda-tube.chem.py](h4-k2-graph-lambda-tube.chem.py).

**Status: proved-conditional; strict closure is false.** The old FT hypothesis is proved below on
the **star-shaped** tube of section 0. The previous draft tried to obtain the full polydisc by
global analytic continuation. That is not available: `u` winds around zero, and its square root
changes branch. The star-shaped tube has `Re u>0`, so every formula below is single valued there.
A separate named sorry **EXT** asks for the single-valued continuation of the averaged field from
the star to the full polydisc. The two domains and the step still open are kept distinct.

The other named sorry is **IC**, the coordinate-authority interface. On the actual fixed-`L,E`
section, `a,kappa,eta,c` are dependent functions, not six extra independent coordinates. The formal
componentwise CH-lambda statement is proved on the star. Identifying its dependent rows and real
band with the normal-form section chart is a separate interface assertion. A second agent has not
reviewed this argument.

## Sources and read status

* [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md), sections
  1--4 and 7: **read in full**. Source of CH-lambda and `b0`.
* [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md): **read in full**. Source
  of the clock and three kinds of rate. Its CH_strip and CH_rates are not assumed here.
* [r2-g2-joint-regime-d-equals-p-to-s](r2-g2-joint-regime-d-equals-p-to-s.md), sections 0--5:
  **read**. Source of `lambda' = (R^2/H)(n(a)+delta_l)`.
* [h41-section-chart-uniform](h41-section-chart-uniform.md): **read in full**. Source of the real
  band and frame. Its S4a is not used.
* Notes [95](../notes/95-b-forced-pair.md), [183](../notes/183-b-polar-torque.md),
  [184](../notes/184-b-polar-band.md) sections 1--3, and [185](../notes/185-b-shrinking-band.md)
  sections 1--4: **read**. Formulas used here are rederived. Note 184 gives the actual section
  coordinates `(lambda,t,u1,u2,phi,v)` after fixing `E,L`.
* [h4-k1-data-angle-arc-interface](h4-k1-data-angle-arc-interface.md): **read in full**. Its slice
  observation is reproved in section 6. No normal-form theorem from that file is used.
* Cauchy estimates, contractions, principal roots, and gauge fixing: written inline, **not looked
  up**. No external paper or float run is used.

There are no read-only analytic joins in the formal star proof. Physical definitions are inputs,
not citations used as proof substitutes. **EXT** and **IC** name the two remaining steps.

## 0. Two tubes and the common scalar bounds

Fix masses, `K,rho,sigma > 0`, and `p = rho sqrt(K)/|L|`. Put

    f = K^2 u^2/(H^3 n(a)),   u = 1+e cos(theta-phi),   n(a)=a^(-3/2),
    C = sigma p+p^2 v,  S^2=C^2+|L|^2-1,  H=(S-C)/rho.

Here `C` is the spin-triangle scalar, whereas `c=k.m` is the inclination cosine. Exact conic
algebra gives

    1-e^2 = 2tH^2p^2/(rho K^2),   1/R = Ku/H^2.                            (0.1)

The real band `X` has `d<=t<=7d`, `a in [4/5,6/5]`, `|kappa|,|eta|<=1/4`, `|c|<=1/2`, bounded
`v`, and real angles. Set

    sigma0 = min(1/100,rho K/512),   d0 = min(sigma0/7,rho K/4096).

For real `theta0`, define the **right half-plane**

    J(theta0) = {theta : Re[cos(theta-phi0)conj(cos(theta0-phi0))] > 0}.

This is a connected open angular strip of width `pi`, containing `theta0`; its real interval is
`theta0-phi0 in (-pi/2,pi/2) mod 2 pi`. If `e0` is real in `(0,1]`, then
`Re[1+e0 cos(theta-phi0)conj(cos(theta0-phi0))]>0`. This remains true for `|e-e0|<e0/3`.

Let `calS` be the union over real centers of the product of `J(theta0)` with polydiscs of radius
`sigma0` in all the other variables. Every center deformation preserves `Re u>0`. The union is
star-shaped in each `(lambda,t,z)` coordinate and connected. It contains the required real band
and, for fixed center angles, a polydisc of radius `sigma0` about that center. So Cauchy estimates
apply about every point of `X`.

The **full** target tube `calU` instead takes every `|theta-theta0|<sigma0`. The earlier proof of
`e,H,u,f` is unchanged there: `|t|<3sigma0`, and for mass-small `p0`

    |H| in [sqrt(K)/(4p),2sqrt(K)/p],   |1-e^2|<=1/8,   |u|<=21/10.       (0.2)

On `calS`, `|u|` is also bounded above by `21/10`, so `|f|<=400 sqrt(K)p^3`. The full tube reaches
`Re t = 7d+sigma0`; the star reaches it as well. Neither width is tied to `d`.

## 1. Regular inner coordinates

Let `(i,g)` be the h41 orthonormal basis of the inner plane and write `b=kappa i+eta g`,
`e_in^2=kappa^2+eta^2`. The eccentric longitude solves

    F = lambda+kappa sin F-eta cos F.                                        (1.1)

On the tube, after shrinking `sigma0` if needed, iteration starting at `F0=lambda` contracts on
`|Im F|<=1/4`: it maps that strip into itself and two iterates differ by at most `4/5` times their
previous difference. The limit is holomorphic and periodic in lambda. Put
`beta=1/(1+sqrt(1-e_in^2))`. Direct expansion of
`e^{i varpi}(cos E-e_in+i sqrt(1-e_in^2)sin E)`, with `F=E+varpi`, gives

    q/a = [(1-beta eta^2)cos F+beta kappa eta sin F-kappa]i
          + [beta kappa eta cos F+(1-beta kappa^2)sin F-eta]g.              (1.2)

No division by `e_in` occurs. Differentiating (1.1) gives

    D = 1-kappa cos F+eta sin F,   dot F=n(a)/D,
    velocity = sqrt(a) dot F d(q/a)/dF.                                      (1.3)

On the tube `|D|>=4/5`, `a` is away from zero, and `|q|` is away from zero and bounded above.
The spin satisfies `|s|^2=a(1-e_in^2)`, hence is bounded away from zero.

Differentiating (1.1) along the flow gives

    dot kappa cos F-dot eta sin F = (D-1)dot F.                              (1.4)

So even where an apse angle is undefined, `dot varpi=-dot lambda`, while
`dot b=(dot kappa-F dot kappa)i+(dot eta+F dot eta)g`.

## 2. The tide is rational in the complex separation

Write `alpha,beta_m` for the two mass fractions, `N=cos(theta)f+sin(theta)g`, and `w=q/R`.
For complex Jacobi positions, with bilinear dots,

    (Y-alpha q).(Y-alpha q) = R^2(1-alpha w)^2,
    (Y+beta_m q).(Y+beta_m q) = R^2(1+beta_m w)^2.

Consequently

    (R^2/H)P = calF(N,w)/H,
    calF(N,w) = (N-alpha w)(1-alpha w)^-3
                  -(N+beta_m w)(1+beta_m w)^-3,                              (2.1)

and, for the outer tide,

    (R^2/H)T = Theta(N,w)/H,
    Theta = alpha(N+beta_m w)(1+beta_m w)^-3
             +beta_m(N-alpha w)(1-alpha w)^-3-N.                             (2.2)

There is no square root of a nearly parabolic denominator. Both are polynomials in `N,w` divided
by nonvanishing complex cubes. Also

    calF(N,0)=0,   Theta(N,0)=0,   dTheta/dw|0=0.                            (2.3)

The last vanishing is `alpha beta-beta alpha=0`.

On `calS`, define

    w = qKu/H^2.

Then `|q|<=2` and (0.2) give `|w|<=70p^2`, and the two cubes have modulus at least `1/400`.
Although `R=H^2/(Ku)` and `w=q/R` need not be continued through `u=0`, `w` and (2.1)--(2.2) are
ordinary holomorphic functions on the whole star. At real points this is the physical separation.
There is no branch left to choose. This is the cancellation that the previous FT sketch missed.

## 3. The remaining Kepler elements are regular

Define directly from the chart variables

    A = e(cos phi f+sin phi g),   N = cos theta f+sin theta g,
    Nperp = -sin theta f+cos theta g,
    V = (K/H)[e sin(theta-phi)N+u Nperp].                                    (3.1)

These are the conic identities without `R` or `1/u`. The real-band relations are those of section 0;
`c` and `H` also obey the spin triangle.

The slice has the following closed frame reconstruction. Put `nL=L/|L|`, fix a unit `g0`
perpendicular to `nL`, and put `j=nL x g0`. On `{g=g0}`,

    mu = (|s|c+rho H)/|L|,   m = mu nL+(|s|l/|L|)j,
    k = (|L|nL-rho H m)/|s|,   l=sqrt(1-c^2),
    f = (k-cm)/l,   i=(m-ck)/l,   g=m x f=g0.                                (3.2)

Indeed `L=|s|k+rho Hm`, `k.m=c`, and direct cross products give the last equation. Every varying
denominator is bounded away from zero on the star. The other elements are

    h=Hm,  s=|s|k,  b=kappa i+eta g,  eps=-1/(2a),  B=-p^2t/rho.             (3.3)

Together with (1.2), (1.3), (3.1) these give every old-coordinate factor used below, except `Y`.
The latter appears only in combinations simplified by section 2.

## 4. Exact physical-time rates

Write `calG_+(N,w)=(N+beta_m w)(1+beta_m w)^-3` and
`calG_-(N,w)=(N-alpha w)(1-alpha w)^-3`. The physical field is

    dot q = velocity,   dot velocity = -q/r^3+gamma R^-2 calF(N,w),
    dot Y = V,   dot V = -K R^-2[alpha calG_+ + beta_m calG_-].               (4.1)

On real noncollision points this is Newton's equation. Differentiation of the first integrals gives

    dot s = gamma q x R^-2 calF,   rho dot h = -dot s,
    dot eps = gamma velocity.R^-2 calF,
    dot B = (K/rho) V.[N-alpha calG_+-beta_m calG_-]R^-2,
    dot b = dot velocity x s+velocity x dot s,
    dot A = (dot V x h+V x dot h)/K-dot N,
    dot N = (h x N)/R^2.                                                      (4.2)

For the last inner energy line, `dPsi/dq=gamma R^-2 calF`. For `B`, the Kepler terms cancel exactly.

For `v`, `Cdot=-(rho+C/H)Hdot` and `C=sigma p+p^2v` give

    dot v = -p^-2(rho+C/H)(m.dot h)/H.                                       (4.3)

For `t`, `dot t=-rho dot B/p^2`. For the inclination,
`dot c=(dot s.|s|-s.dot s/|s|).m/|s|+k.dot m`.

For the two inner Poincare components, the scalar equation (1.4) combines with `dot b`. The two
scalar multipliers of `dot kappa,dot eta` have determinant `D`. Explicitly, they are `1/D` times
linear functions of `dot b,dot lambda`. There is no `1/e_in` Gauss equation.

For the angles, `A.Aperp=e`, so

    dot phi = (dot A.Aperp)/e-g.dot f,
    dot theta = H/R^2-g.dot f,
    dot f = (dot k-cdot m-c dot m)/l+(k-cm)c cdot/l^3.                       (4.4)

Only `e` occurs, never `1-e` or `u`.

## 5. The chi-clock field is tame on the star

Set `clock=R^2/H` formally as `H^3/(K^2u^2)`. It may vanish; do not divide by it. Every tide term
in section 4 satisfies

    clock R^-2 calF = calF/H,    clock R^-2 Theta = Theta/H.                 (5.1)

Thus:

* `X_theta=1-clock g.dot f`, whose subtracted frame term is a bounded coefficient times `calF/H`;
* `X_t,X_a,X_kappa,X_eta,X_c,X_phi,X_v` are finite sums of products of bounded chart functions,
  `1/H`, and entries of `calF,H^-2Theta`;
* `delta_l` is a finite sum of the same form, obtained from `dot lambda` with the Kepler `n(a)`
  removed. Equation (1.4) and dot products with rotating frame vectors introduce no denominator.

So `X_x` and `delta_l` are well-defined holomorphic expressions involving `w`. They do not contain
`Y,R`, `1/u`, `1/e_in`, or a near-parabolic denominator. The only eccentricity denominator in (4.4)
is `e>=sqrt(7/8)`.

The slice correction is zero on these coordinate rates. Simultaneous rotation about `L` changes
the basis but not any component `lambda,theta,t,a,kappa,eta,c,phi,v`. If `chi` is such a component
and `S_gamma` restores the gauge,

    X_red(chi) = X_full(chi)-alpha(X)X_rot(chi) = X_full(chi),                (5.2)

because `X_rot(chi)=0`. This proves CH_rates without an inverse-Jacobian calculation.

Finally `|1/H|<=4p/sqrt(K)`, `|calF|<=C|w|<=70Cp^2`, and `|Theta|<=C|w|^2`. Every tide row is
`O(p^3)` and `delta_l=O(p^6)`. For small mass-only `p0`,

    |X_x|<=11/10,   |delta_l/n(a)|<=1/10,                                     (5.3)

using `X_theta=1+O(p^3)` and `n(a)>=3/4`. Reality and lambda-periodicity follow from the formulas.

## 6. Ghat and Cauchy bounds on the star

From `lambda'_chi=clock(n+delta_l)`, put `g1=clock delta_l`, so `f g1=delta_l/n`.
Then `Ghat=X_x/(1+f g1)`. Its denominator has real part at least `9/10`, so

    |Ghat|<=(11/10)/(9/10)=11/9<2.                                            (6.1)

Thus `f` and `Ghat` are holomorphic on `calS`, real on `X`, periodic in lambda, and `f` is
lambda-free. For every real center and `k<=9`,

    |D^k f| <= k!(2/sigma0)^k(400 sqrt(K))p^3,
    |D^k Ghat| <= k!(2/sigma0)^k(11/9).                                       (6.2)

Cauchy is applied on the concentric polydisc of radius `sigma0/2` contained in the star. No old
normal-form S4a input is used.

## 7. The precise remaining obstruction and parent consequence

**EXT.** The star excludes angles near apocentre. The full target `calU` does not. On that full
tube, `u` can wind about zero, so `R=H^2/(Ku)` cannot be used to define a single-valued extension.
No global branch is asserted here. EXT is exactly the assertion that `X_x,delta_l,Ghat` extend
from `calS` to `calU` with the displayed mass-only bounds. Local continuation near any fixed center
is easy by choosing a small disc with `Re u>0`; the unproved point is a global single-valued
extension around the apse direction. If such an extension is not supplied, the full-polydisc
CH-lambda claim is not established. The star result is not silently substituted for it.

**IC.** On a fixed-`L,E` section the spin triangle fixes `c` by

    |L|^2 = |s|^2+rho^2H^2+2rho|s|Hc,                                         (7.1)

and energy fixes another relation among `(a,kappa,eta,t,v,theta,phi,lambda)`. The actual section
of note 184 is six-dimensional and uses `(lambda,t,u1,u2,phi,v)`. So
`z=(a,kappa,eta,c,phi,v)` in the older wording is a set of dependent coordinate functions, not six
independent directions. IC asks for the precise pullback of the averaging statement to those
section coordinates, including `b=p^2(u1 i+u2 g)` and the energy band. It is not hidden by taking
an `8`-dimensional slow variable.

Once EXT and IC are supplied, `b0=3 sigma0/(6400(m+1)C_M)` is free of `d` throughout `(0,d0]`,
with `C_M=800 sqrt(K)`. The full exponential `d`-range is kept. No S4a or Cartesian normal-form
induction is assumed. Without EXT, the parent still has a genuine full-tube gap; this is not strict
closure and not a replacement of the target by `d>=p^s`.

## 8. Checks

Run

    uv run chemlean three_bodies/leaves/h4-k2-graph-lambda-tube.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-lambda-tube.chem.py

The program checks the scalar tube and `f/Ghat` arithmetic, the exact inner equinoctial formula,
the determinant `D`, and the rational separation identities. It does not pretend to formalize
complex analysis or Newton's equations. Its sorries are EXT and IC.
