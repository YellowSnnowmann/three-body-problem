# h4-k1-data-angle-homological-estimate: exact averaging on a regularized product tube

Leaf of core k1-data, kind textbook. Program:
[h4-k1-data-angle-homological-estimate.chem.py](h4-k1-data-angle-homological-estimate.chem.py).

**Status: proved.** The abstract estimate and the existence of the H21 product chart are both
proved below. In particular, the former read join J1 is now discharged. The chart is an explicit
mean-longitude/action/eccentricity-vector chart. It does not need canonicality of its transverse
coordinates. There are no named `sorry`s and no joins made only by reading.

**Strict closure: no.** The remaining requirement is an independent second-agent check of the
whole argument. This revision has not had one. Conditional progress is not being called closure.

## 0. Sources, corrections, and joins

Read for this leaf:

* [r2-g1-h21-induction-and-p-analyticity](r2-g1-h21-induction-and-p-analyticity.md), sections 0--2:
  D1--D4, W1--W5, and the sign required by the Lie step (**read**).
* [r2-g1-h21-circle-action-complex-tube](r2-g1-h21-circle-action-complex-tube.md), sections 1--5:
  the Cartesian flow and its saturation problem (**read**).
* [r2-g1-h21-averaging-primitive-no-small-divisors](r2-g1-h21-averaging-primitive-no-small-divisors.md),
  sections 0--5: the centred weight and the repository sign convention (**read**).
* [h4-k1-data-angle-arc-interface](h4-k1-data-angle-arc-interface.md), sections 1.1--1.2 (**read**).
  Its Kepler-element dictionary suggested the explicit construction in section 5. Every formula
  used here is rederived. Its displayed circular differential is not used; section 5.3 gives the
  corrected differential and proves invertibility.
* [h4-k1-data-angle-regularized-atlas](h4-k1-data-angle-regularized-atlas.md) (**read**). It leaves
  Delaunay canonicality and analytic regularization as joins. This leaf does not rely on them.

No paper or external text is used. Morera, Fubini, Cauchy's estimate, integration by parts, the
Banach contraction argument, and the inverse function argument are either carried out or reduced
to a displayed one-line calculation below. No number from a float run is used.

**Joins made only by reading: none.** **Named sorries: none.** The program checks exact algebra;
it is not presented as a substitute for the hand analysis.

Two corrections to the earlier attempt are worth recording. First, its displayed Fourier
coefficient used the wrong integration variable; section 3 uses the correct mode calculation.
Second, choosing `lambda=l+g` while also retaining an independent node angle is singular at a
circular planar orbit. The chart below uses regular vector elements and has no such joint-locus
problem.

## 1. Abstract statement

Fix `rho>0`, an integer `m>=0`, and radii `r_1,...,r_m>0`. Let

    T_rho = {lambda in C/2piZ : |Im lambda|<rho},
    A = D_{r_1} x ... x D_{r_m} subset C^m,       U = T_rho x A.

The quotient is by the real period `2pi`, so `Im lambda` is well defined. The transverse polydisc
may contain actions, regular eccentricity coordinates, outer variables, and the parameter `p`.
Let `omega` be holomorphic and nonvanishing on a neighbourhood of the closure of `A`, and put

    M_omega = sup_A |omega(a)^-1| < infinity.

For real `s`, write `g_s(lambda,a)=(lambda+s,a)`. For holomorphic bounded `F` on `U`, with
`||F||=sup_U|F|`, define

    (AF)(lambda,a)   = (1/2pi) int_0^{2pi} F(lambda+s,a) ds,
    (chi F)(lambda,a)= omega(a)^-1 (1/2pi) int_0^{2pi} (s-pi) F(lambda+s,a) ds.

**Lemma.** On this same domain `U`:

1. `AF` and `chi F` are holomorphic, with no domain loss, and

       ||AF|| <= ||F||,       ||chi F|| <= (pi/2) M_omega ||F|| <= pi M_omega ||F||.

2. `A(F o g_t)=AF` and `chi(F o g_t)=(chi F) o g_t` for real `t`. Also `AAF=AF`, `A chi F=0`.
3. The homological equation and uniqueness with zero mean hold:

       omega(a) d_lambda(chi F) = F-AF.

   Thus `{H0,chi F}=-(F-AF)` in the repository convention `{H0,G}=-omega d_lambda G`.
4. If `0<rho'<rho` and `0<r_i'<r_i`, Cauchy estimates on `U'=T_{rho'} x prod D_{r_i'}` use the
   fixed radii `rho-rho'` and `r_i-r_i'`, with the same centre and no mode-dependent loss.
5. The bounds commute with real equivariant fibered charts, and `A` and `chi` preserve reality.

Sections 2--4 prove every part. Section 5 constructs the actual H21 tube to which the lemma
applies.

## 2. Holomorphy and the sharp sup bounds

For each real `s`, `(lambda,a)->(lambda+s,a)` is holomorphic and maps `U` to itself, since it
leaves `Im lambda` and `a` unchanged. The integrand is jointly continuous in `(s,lambda,a)` and
holomorphic in `(lambda,a)`.

To prove holomorphy of the `s`-integral, freeze all but one complex variable and integrate around
a small triangle in that variable. For each `s` the triangle integral vanishes by Cauchy's
one-variable theorem. Fubini interchanges the compact `s`-integral and the triangle integral, so
the triangle integral of the result is zero. Morera gives one-variable holomorphy; Hartogs gives
joint holomorphy. The weight `s-pi` makes no difference, and multiplication by `omega(a)^-1`
preserves holomorphy. This uses no shrinking of `U`.

For invariance of the mean, periodicity and the substitution `r=t+s` give

    (AF)(lambda+t,a) = (1/2pi) int_0^{2pi} F(lambda+t+s,a) ds = (AF)(lambda,a)  (t real).

For fixed `a`, `AF` is therefore constant on every horizontal real interval in the strip. The
identity theorem in the connected strip makes it independent of `lambda`, not merely invariant
under horizontal translations. Write it `AF(a)` when convenient.

The bounds follow directly from the two exact integrals

    (1/2pi) int_0^{2pi} ds = 1,
    (1/2pi) int_0^{2pi} |s-pi| ds = (1/pi) int_0^pi (pi-t) dt = pi/2.

Indeed `|F(lambda+s,a)|<=||F||` on the whole integration path, so

    |AF| <= ||F||,       |chi F| <= (pi/2) M_omega ||F||.

No width is spent and no Fourier partial sum enters. The centred weight gives `pi/2`, sharper
than the requested `pi`.

## 3. Homological equation, modes, projections, and equivariance

Differentiate the already-proved holomorphic function along a real direction. Integration by parts
and `2pi`-periodicity give, at `t=0`,

    d/dt chi F(lambda+t,a)
      = omega(a)^-1 (1/2pi) int_0^{2pi} (s-pi) d_lambda F(lambda+t+s,a) ds
      = omega(a)^-1 (1/2pi) [2pi F(lambda+t,a)-int_0^{2pi}F(lambda+t+s,a)ds]
      = omega(a)^-1 [F(lambda+t,a)-AF(a)].

Setting `t=0` proves `omega d_lambda(chi F)=F-AF`. Differentiation under the integral is
legitimate by holomorphy: difference quotients are locally uniformly bounded by Cauchy on a small
fixed disc, so dominated convergence applies. The final identity holds on the original `U`.

For a single mode `F=f(a)e^{ik lambda}`, direct integration gives

    (1/2pi) int_0^{2pi} (s-pi)e^{iks} ds = 0          (k=0),
    (1/2pi) int_0^{2pi} (s-pi)e^{iks} ds = 1/(ik)     (k!=0),

by the antiderivative `e^{iks}((s-pi)/(ik)+1/k^2)`. Hence
`chi F=f(a)e^{ik lambda}/(ik omega(a))`. This is a check of the operator on modes, not an
additional convergence assumption. For general holomorphic `F`, the sup estimate was already
proved without expanding it. In particular, the termwise bound by `sum |F_k|/(|k omega|)` is not
used. There is one nonvanishing frequency and `|k|>=1`; no divisor tends to zero.

The projection identities are immediate. `AF` is independent of `lambda`, so `AAF=AF`. Fubini and
`int(s-pi)ds=0` give

    A chi F = omega^-1 (1/2pi) int_0^{2pi}(s-pi) AF(a) ds = 0.

If `G` is any zero-mean solution of `omega d_lambda G=F-AF`, then
`d_lambda(G-chi F)=0`. It is independent of `lambda`, and its mean is zero, so `G=chi F`. This
proves uniqueness, including the case `AF=0` used in H21.

For real `t`, the definitions directly yield

    A(F o g_t)=AF,             chi(F o g_t)=(chi F) o g_t.

Thus `A` is invariant and `chi` is equivariant. If `F` is already invariant, `AF=F` and `chi F=0`.

## 4. Fixed-radius Cauchy, chart composition, and reality

Let `z=(lambda,a)` lie in `U'`. About `z` take the polydisc `P` with angle radius `rho-rho'` and
action radii `r_i-r_i'`. It lies in `U`, because

    |Im(lambda+w)| <= |Im lambda|+|w| < rho'+(rho-rho')=rho,

and the action discs nest by the triangle inequality. Cauchy's integral formula on each boundary
circle gives, for every multi-index `alpha`,

    |d^alpha F(z)| <= alpha! ||F|| /
      ((rho-rho')^{alpha_lambda} prod_i (r_i-r_i')^{alpha_i}).

These radii are fixed by the tubes, not by `F`, a Fourier mode, `p`, or `d`.

For composition, let `U^s=T_{rho_s} x A_s` and let

    Phi(lambda,a)=(lambda+phi(a),psi(a)),       Phi:U^s->U,

be holomorphic, real on real points, and equivariant under real angle translations. Put
`omega_s=omega o psi`. Then `AF` is independent of its angle, so

    A(F o Phi)=(AF) o Phi,       chi_s(F o Phi)=(chi F) o Phi.

Consequently

    ||A(F o Phi)||_{U^s} <= ||F||_U,
    ||chi_s(F o Phi)||_{U^s} <= (pi/2) M_omega ||F||_U.

If `Phi` is a biholomorphism, `||F||_U=||F o Phi||_{U^s}`, so the constants are literally
unchanged. The action shift `lambda->lambda`, `a->a+c` in the program is an exact algebraic model
of these two identities.

Finally assume the domains and `omega` are conjugation invariant and real on real points. If
`F(conj lambda,conj a)=conj F(lambda,a)`, then real `s` commutes with conjugation, the weight is
real, and `omega^-1` has the same reflection property. Conjugating the defining integrals shows
that `AF` and `chi F` are real in the same sense.

## 5. The H21 product chart, explicitly and through circular orbits

This section discharges the old consumer join. Use gravitational parameter one and real inner
variables `(q,u)`, with

    r=|q|,  H0=|u|^2/2-1/r,  a=-1/(2H0),  I=sqrt(a),  s_vec=q x u,
    b=u x s_vec-q/r,  k=s_vec/|s_vec|,  e=|b|.

On the H21 real set, `a in [7/10,13/10]` and `e<=3/10`. Also
`|s_vec|^2=a(1-e^2)>0`. Cover the direction sphere by the six patches on which one component of
`k` has modulus at least `1/sqrt(3)`. On a patch choose an analytic orthonormal frame
`(i0,g0,k)` and write

    kappa=b.i0,  eta=b.g0,  b=kappa i0+eta g0.

The transverse chart coordinates are `(I,kappa,eta,n)`, where `n` is a pair of local coordinates
for `k`. The angle `lambda` and auxiliary angle `F` are determined by

    lambda = F-kappa sin F+eta cos F.                                      (K)

At nonzero `e`, if `varpi` is the angle of `b` and `E` is eccentric anomaly, this is
`F=varpi+E`, `lambda=varpi+(E-e sin E)`, the mean longitude.

### 5.1 An analytic chart-to-state formula with no division by e

Put

    e^2=kappa^2+eta^2,  beta=sqrt(1-e^2),  gamma=1/(1+beta),
    U=kappa cos F+eta sin F,  V=kappa sin F-eta cos F,
    N_F=cos F i0+sin F g0,   T_F=k x N_F,

and define

    q = I^2 [ N_F-b-gamma V (k x b) ],
    u = I^-3 d q/d lambda.                                               (Q)

All operations in (Q) are analytic, including at `kappa=eta=0`; `beta` and `gamma` are analytic
near `e=0`. Since `F_lambda=(1-U)^-1`,

    u = I^-1 (1-U)^-1 [T_F-gamma U (k x b)].                              (V)

At `e=0`, (K) gives `F=lambda`, and (Q)--(V) reduce to the circular state
`q=I^2 N_lambda`, `u=I^-1 T_lambda`.

To identify (Q) away from zero eccentricity, write `zeta=kappa+i eta` in the oriented plane.
Then `U=e cos E`, `V=e sin E`, and `U+iV=conj(zeta)e^{iF}`. Direct multiplication, using
`gamma e^2=1-beta`, gives

    e^{iF}-zeta-i gamma zeta V = e^{i varpi}(cos E-e+i beta sin E).

This is exactly the conic position in the periapsis frame; no formula from a source is assumed:
the vector identities below verify the Kepler data directly. Similarly
`e^2 T_F=-V b+U(k x b)`, so (V) is the conic velocity. Also
`(N_F-b).(k x b)=V`, and therefore the squared radius is

    |q/I^2|^2=|N_F-b|^2+(gamma^2 e^2-2gamma)V^2
             =1+e^2-2U-V^2=(1-U)^2,

because `gamma^2e^2-2gamma=-1` and `U^2+V^2=e^2`. Thus `r=I^2(1-U)`, positive on the real set.
Direct expansion likewise gives `q.u=IV`, `q x u=I beta k`, and
`|T_F-gamma U(k x b)|^2=1-U^2`. Hence

    |u|^2 = I^-2 (1+U)/(1-U) = 2/r-1/a,

so the formulas really have energy `-1/(2a)`, angular momentum `I beta k`, eccentricity vector `b`,
and plane `k`.

### 5.2 The map is a local analytic diffeomorphism

For `e>0`, the inverse is explicit: compute `I,b,k` from `(q,u)`, then `varpi` from `b`, and `E`
modulo `2pi` from

    e cos E=1-r/a,       e sin E=q.u/I.

Set `F=varpi+E` and `lambda=F-e sin E`. Every operation is analytic on `e>0`.

For `e=0`, use the inverse function theorem. Fix `k` and vary `(I,lambda,kappa,eta)` by
`(j,l,K,H)`. At a circular point put `N=N_lambda`, `T=T_lambda`, and

    B_N=K cos lambda+H sin lambda,       B_T=-K sin lambda+H cos lambda.

Differentiating (Q)--(V) at `e=0` gives

    delta q=(2Ij-I^2 B_N)N + I^2(l-B_T)T,
    delta u=-(l/I)N + (B_N/I-j/I^2)T.                                   (D)

For arbitrary planar variations `delta q=xN+yT`, `delta u=XN+YT`, (D) has the unique solution

    j=x/I+I^2Y,   l=-IX,   B_N=x/I^2+2IY,   B_T=-y/I^2-IX.

The normal variations are also nonsingular: if `delta q=z k` and `delta u=Z k`, then differentiating
`s_vec=q x u` at the circular point gives `delta k=-(z/I^2)N-IZT`. Hence the full six-dimensional
Jacobian is invertible. The holomorphic inverse function theorem extends the same local inverse to
a complex neighbourhood. This replaces, and corrects, the circular differential displayed in the
arc-interface leaf.

### 5.3 Exact translation and a fixed complex product tube

Under the Kepler flow, `I,b,k` are constant. In normalized time for the flow of `I`, the mean
anomaly advances at rate one, while `varpi` is fixed. Therefore

    g_s(lambda,I,kappa,eta,n)=(lambda+s,I,kappa,eta,n).                   (G)

This was just verified for `e>0`; it holds at `e=0` by analytic continuation of the chart maps.
For physical `H0` time `t`, the shift is `omega t`, where

    H0=-1/(2I^2),       omega(I)=I^-3.

Thus `X_H0=omega d/d lambda`, and `{H0,G}=-omega d_lambda G` in the repository sign convention.
No claim that `(kappa,eta,n)` are canonically paired is needed.

Each real chart centre has a neighbourhood on which (K)--(V) and their inverses are holomorphic.
For (K), the iteration `F_{j+1}=lambda+kappa sin F_j-eta cos F_j` is a contraction after shrinking
the neighbourhood, since its `F`-derivative is `U` and `|U|<=e<=3/10` at real points. A locally
uniform limit is holomorphic. Compactness of the real H21 set and the finite sphere cover give a
finite atlas with one common positive margin. After shrinking, every chart domain contains a
product

    T_rho x A,   A a polydisc in (I,kappa,eta,n),

and its Cartesian image stays in a fixed collision-free, `e<1` complex tube. Real translations
preserve `T_rho` and fix `A` pointwise. The chart and its inverse commute with complex conjugation,
because all defining formulas have real coefficients and the roots are the positive real ones on
the real set.

The real constants are explicit. Since `I^6=a^3`,

    (7/10)^3 >= 1/4,       (13/10)^3 <= 25/9

give `1/2<=I^3<=5/3`, hence `3/5<=omega<=2`. By taking the small complex margin still smaller,
`M_omega=sup|I^3|<=5/3`. These radii and constants depend on the fixed inner mass and box only,
not on `d` or `p`.

## 6. What this supplies to H21

In each chart, `g_s(T_rho x A)=T_rho x A` with the same centre. Thus S1 holds with constant one.
Section 4 gives S2 with fixed nested radii. There is no Cartesian saturation, no reverse-time
Gronwall argument, and no factor `exp(2pi Lambda)`.

The homological operator has the explicit zero-mean primitive of section 3 and

    ||chi F|| <= (pi/2) M_omega ||F|| <= (5pi/6)||F||

on the chosen H21 chart tube. This is W3 with no small-divisor sum and no domain loss. The bound
`pi M_omega||F||` requested in the task also holds. Reality and equivariance follow from section
4 and the reality of the explicit chart.

The outer variables and `p` can simply be included as additional fixed coordinates in `A`. This
leaf does not assert the separate outer-chart correction, D1--D3, or the later J8 recursion; those
belong to their own leaves. It does remove the product-chart and homological-estimate obstruction.

## 7. Program and checks

The program checks, in exact Gaussian rational algebra on trigonometric/action polynomials:

1. the centred-kernel integral coefficient `1/(ik)` for nonzero modes;
2. `d_lambda chi F=omega^-1(F-AF)` and the single divisor `ik omega`;
3. `A chi=0`, `AA=A`, and `d_lambda A=0`;
4. the single constant `pi/2<pi`;
5. reality preservation;
6. the two composition identities for an action-shift chart;
7. the exact rational inequalities behind `1/2<=I^3<=5/3` on the real H21 box;
8. the circular differential/inverse formulas and the two sign-sensitive `beta,gamma` identities.

The finite test functions are algebraic checks, not evidence replacing the general proof above.
Commands run in this worktree:

    uv run chemlean three_bodies/leaves/h4-k1-data-angle-homological-estimate.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-angle-homological-estimate.chem.py

Their exact outputs are recorded in the structured result accompanying this revision. No commit
was made, and no other leaf or chemlean source was edited.

## 8. Strict status

Every step of the abstract lemma is shown in sections 2--4. Every step of the H21 chart realization
is shown in section 5, including circular orbits and the joint planar case. There is no read-only
join, no open reduction, no missing case within the lemma, and no named `sorry`.

The only remaining strict-closure requirement is review of this whole argument by a different
agent. Until that review exists, the status is **proved**, with **strict_closed=false**.
