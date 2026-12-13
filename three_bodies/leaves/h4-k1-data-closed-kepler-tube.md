# h4-k1-data-closed-kepler-tube. Explicit closed Kepler tube and nested D4

Round 4 leaf, kind textbook. It serves W3 of
[h21-equivariant-normal-form](h21-equivariant-normal-form.md), item D4 of
[r2-g1-h21-induction-and-p-analyticity](r2-g1-h21-induction-and-p-analyticity.md), and the four
textbook `sorry` of [r2-g1-h21-circle-action-complex-tube](r2-g1-h21-circle-action-complex-tube.md).
Program: [h4-k1-data-closed-kepler-tube.chem.py](h4-k1-data-closed-kepler-tube.chem.py).

    uv run chemlean three_bodies/leaves/h4-k1-data-closed-kepler-tube.chem.py
      -> g_{2pi} = id; delta = 1/10000; Lambda <= 900; 1/2 < |omega| < 2; contraction < 0.50
      -> three_bodies/leaves/h4-k1-data-closed-kepler-tube.chem.py: ok (17 theorems)
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-closed-kepler-tube.chem.py
      -> three_bodies/leaves/h4-k1-data-closed-kepler-tube.chem.py: ok (17 theorems)

**Status: proved. Strict closure: no, pending the required independent second-agent check.**
There is no `sorry`, no open reduction, and **no join made only by reading**. In particular, the
three read joins of the previous draft are removed: the Hamiltonian setting is derived, `K_in` is
defined and analysed here, and the explicit tube radii and `Lambda <= 900` are recomputed here.
The new proof also gives the bidirectional inclusion and the anisotropic S1/S2 statement used for
nested Cauchy estimates. No float run is used.

## Sources and what was read

* [r2-g1-h21-circle-action-complex-tube](r2-g1-h21-circle-action-complex-tube.md): **read in
  full.** Source of the Lagrange formula and the four gaps. Every identity used below is expanded
  again; none of its `sorry` is imported.
* [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md) and its program: **read in full.**
  Source of a route to the field estimate. Sections 2 and 6 below independently display the whole
  calculation, so `Lambda <= 900` is not a read join.
* [r3-k1-data-real-set-constants](r3-k1-data-real-set-constants.md),
  [r3-k1-data-relative-branch](r3-k1-data-relative-branch.md), and
  [r3-k1-data-relative-cauchy](r3-k1-data-relative-cauchy.md): **read.** Used to identify the
  parent interface, not as premises of this proof.
* [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md) (**read,
  sections 0 to 4**) and [h4-k1-data-cart-bidirectional-d4](h4-k1-data-cart-bidirectional-d4.md)
  (**read in full**). Used to identify the exact S1/S2 consumer statement. Section 8 proves that
  statement from the present estimates; neither file is cited as a proof.
* [LEAF_B.md](../../LEAF_B.md) (H, H6, H7), [H-README.md](H-README.md),
  [H-ROUND2.md](H-ROUND2.md), and [H-ROUND3.md](H-ROUND3.md) (k1): **read.** Context only.
* Danby and Battin were named by the older leaf for the Lagrange formula: **not read.** Nothing
  rests on them. Arnold--Kozlov--Neishtadt: **not read; nothing rests on it.** No outside paper is
  used.
* The analytic arguments are written inline: contraction, direct differentiation of the fixed-point
  equation, Picard iteration and continuation, squared-norm Gronwall estimates, the variational
  equation, and the Hessian computation for canonicity. No ODE existence theorem, identity theorem,
  Picard--Lindelof citation, Weierstrass citation, or Cauchy-estimate citation is used.

**Hand proofs not represented in chemlean.** Sections 1 to 9 contain the analysis and vector
estimates. The program checks their exact rational arithmetic and the universal polynomial
Lagrange identities; it does not claim to formalise derivatives, integrals, or complex analysis.
These are displayed proofs, not read-only joins.

## 1. Statement and constants

Put `z=(q,u)` in `C^3 x C^3`. Dots are complex bilinear and `|.|` is the Hermitian norm. Define

    r0=(q.q)^(1/2),  sg=q.u,  eps=u.u/2-1/r0,  a=-1/(2eps),  w=a^(1/2),  I=w,
    A=1-r0/a,  B=sg/w,  X(q,u)=w^3(u,-q/r0^3).                              (1.1)

On real vectors put `s=q x u`, `b=u x s-q/r0`, `e=|b|`. The real inner set is

    K_in={real (q,u): a in [7/10,13/10], e<=3/10}.                           (1.2)

This is exactly the inner projection obtained by deleting the outer clauses from the parent set K;
that is unfolding its definition, not an identification supplied by reading. Let

    delta=1/10000,  Delta=1/100,  Lambda=900,
    C=exp(2 pi Lambda),  sigma*=Delta/C.                                    (1.3)

For `rho>0`, let `N_rho` be the union of the open Hermitian `rho`-balls about points of `K_in`, and
put `T_rho={z:dist(z,K_in)<rho}`. Thus `T_rho=N_rho`. Since `exp x>=1+x` and `pi>3.1415`,

    C>5400,  sigma*<min(delta,1/310).                                       (1.4)

**Theorem.** The Kepler root and the formula (L) below define a flow holomorphic in `(s,z)` on
`{|Im s|<1/20} x N_delta`, and for every real `s`. It is `2 pi`-periodic, real, canonical,
`SO(3,C)`-equivariant, and fixes outer variables. The field is holomorphic and `|DX|<=900` on
`N_Delta`. For `0<sigma<=sigma*`, the saturation

    S_sigma=union_{t real} g_t(T_sigma)

is exactly invariant, lies in `T_{C sigma} subset N_Delta`, and has the bidirectional nested
polydisc property of section 8. On it, `omega=I^-3=a^(-3/2)` is constant on each orbit and

    Re omega>0,       1/2<|omega|<2.                                        (1.5)

Every constant is absolute; in particular none depends on `d`, `p`, or the shrinking band.

## 2. The real set, without an imported Kepler fact

Write `r=r0>0`, `x=q.u`, at a real point. Since `s` is perpendicular to `q,u`,

    e^2=|u x s-q/r|^2=|u|^2|s|^2-2|s|^2/r+1=1-|s|^2/a,
    |s|^2=r^2|u|^2-x^2.                                                      (2.1)

Consequently

    e^2=(1-r/a)^2+x^2/a,       a^2e^2-(r-a)^2=a x^2>=0.                      (2.2)

The program checks the equivalent identity `A^2+B^2=e^2` universally as a polynomial identity.
Thus `a(1-e)<=r<=a(1+e)`, and on `K_in`

    49/100<=r<=169/100,
    |u|^2=2/r-1/a<=(183/100)^2,
    |s|^2=a(1-e^2)>0.                                                        (2.3)

So `K_in` is closed, bounded, disjoint from collision and radial orbits, and compact. It is
nonempty: `q=(1,0,0)`, `u=(0,1,0)` is a unit circular orbit with `a=1,e=0`.

Also `H0:=eps=-1/(2I^2)`. Differentiating `I=(-2eps)^(-1/2)` directly gives
`dI/deps=I^3`; indeed, for a small change `h`,

    (I(eps+h)-I(eps))/h -> (1/2)(-2eps)^(-3/2)*2=I^3.                        (2.4)

Hence `X=J grad I` and `X=I^3 J grad H0`. This derives the old setting join J1.

## 3. The explicit radius on which the contraction hypotheses hold

Fix a real centre `(q0,u0)` in `K_in`, with `r_*=|q0|`, and take `|z-z0|<=delta=1/10000`.
Cauchy--Schwarz and the bounds (2.3) give

    |q.q-r_*^2|<=delta(2r_*+delta)<=DQ:=delta(2*169/100+delta).              (3.1)

Moreover `DQ/r_*^2<1`, so `q.q` is in the right half-plane and its principal root `r0` is
holomorphic. Since `Re r0>0`, `|r0+r_*|>=r_*`, hence

    |r0-r_*|<=DQ/r_*<=DR:=7/10000,
    4893/10000<=|r0|<17/10.                                                  (3.2)

Write `eps0=eps(z0)`. The same estimates give

    |eps-eps0|<=delta(2*183/100+delta)/2+DR/(r_*(r_*-DR))<=DE:=32/10000.     (3.3)

Because `|eps0|>=5/13`, this disc does not meet zero. It gives

    |a|<=ABAR:=132/100,
    |a-a0|=2|a||a0||eps-eps0|<=DA:=11/1000,
    |a/a0-1|<=DA/(7/10)<1/10.                                                (3.4)

The program evaluates every one of these rational bounds.

For `A`, use `1/a=-2eps` to obtain the exact identity

    A-A0=(r_*-r0)/a0+2r0(eps-eps0).                                          (3.5)

Therefore `|A-A0|<=DR/(7/10)+2(17/10)DE<1/20`. Next,

    |sg-sg0|<=delta(|u0|+delta+r_*)<=DSG:=36/10000.                           (3.6)

Both `w0=sqrt(a0)` and `|w|` are at least `83/100`, because `(83/100)^2<7/10-DA`. Also

    |1/w-1/w0|=|a-a0|/(|w+w0||w|w0)<=DA/(a0|w|).                              (3.7)

Since `|sg0/w0|=|B0|<=e0<=3/10`,

    |B-B0|<=DSG/(83/100)+(3/10)DA/(83/100)^2<1/20.                            (3.8)

Thus every point of `N_delta` satisfies precisely the parameter conditions used in section 4:
`(A,B)` is within `1/20` of a real pair of norm at most `3/10`, and `a` has relative error below
`1/10`. This proves the radius instead of obtaining it from an unquantified compactness argument.

## 4. The complex Kepler root and the closed flow

For complex time `s`, let `x` solve

    Phi(x):=x-A sin x+B(1-cos x)=s.                                          (K)

With `c=cos x`, `sn=sin x`, define

    r=a+(r0-a)c+w sg sn=a Phi'(x),
    f=1-(a/r0)(1-c),       G=w r0 sn+a sg(1-c),
    F=-w sn/(r r0),        Gd=1-(a/r)(1-c),
    g_s(q,u)=(f q+G u,F q+Gd u).                                             (L)

**Contraction.** Put `e1=3/10`, `h=1/2`, `h'=1/20`, and `delta'=1/20`. Let
`S_h={|Im x|<=h}`. On `S_h`, `|sin x|,|cos x|<=cosh h`. The real-centre part of
`psi'(x)=-A cos x-B sin x` is `-e cos(x+E0)`; the two complex perturbations contribute at most
`2delta' cosh h`. Hence

    |psi'|<=Lip:=(e1+2delta')cosh h<0.46<1.                                  (4.1)

For the strip, use imaginary parts rather than a modulus bound:
`|Im sin x|<=sinh h` and `Im(1-cos x)=sin(Re x)sinh(Im x)`, whose modulus is also at most
`sinh h`. Hence `|Im psi|<=(e1+2delta')sinh h`, and `x|->s-psi(x)` maps `S_h` into itself when
`|Im s|<=h'`. Exact Taylor tails give `cosh(1/2)<1.1276`, `sinh(1/2)<0.5211`; the program checks
these and both inequalities. The strip is closed and convex. Iterating the contraction proves
existence and uniqueness: successive distances are bounded by `Lip^n`, so the iterates are Cauchy,
and two fixed points would contradict `Lip<1`.

**Holomorphy without an analytic-limit citation.** Write `w=(s,A,B)` and `x=x(w)`. Subtracting
two fixed-point equations gives

    dx=ds-psi_x dx-psi_A dA-psi_B dB+o(dx)+o(dw),
    Dx=(1+psi_x)^(-1)(1,sin x,-(1-cos x)).                                   (4.2)

The contraction first gives `dx=O(dw)`, so `o(dx)=o(dw)`. Also `|1+psi_x|>=1-Lip>0`. Thus the
derivative exists and is complex-linear in `dw`. This is complex differentiability at every
interior parameter point, hence holomorphy. For real parameters the iteration stays real, so the
root is real.

**Positive radius.** By (3.4), write `a=a0(1+eta_c)` with `a0>0`, `|eta_c|<=1/10`. Then

    Re(r)/a0=Re((1+eta_c)(1+psi'))>=1-1/10-Lip(1+1/10)>0.                    (4.3)

So `r` is nonzero, `(r^2)^(1/2)=r`, and (L) is holomorphic on the stated tube.

**The Lagrange identities.** The program proves, modulo `c^2+sn^2=1` and using only
`q.q=r0^2`, `q.u=sg`, `u.u=2/r0-1/a` at the start,

    q(s).q(s)=r^2,               u(s).u(s)=2/r-1/a,
    df/ds=w^3F, dG/ds=w^3Gd, dF/ds=-w^3f/r^3, dGd/ds=-w^3G/r^3.             (4.4)

For the derivatives, (K) gives `x'=a/r`; the program checks the four exact `x`-derivative
polynomial identities and the chain factor is displayed here. It also checks `G=w^3(s-x+sin x)` on
(K), the values at `x=0,2pi`, and negative controls with a wrong sign and with the energy relation
removed. Therefore

    d(g_sz)/ds=X(g_sz),       g_0z=z.                                        (4.5)

Energy and the principal radius remain on their original branches by (4.3) and the second identity
in (4.4).

**Periodicity is algebra.** Since `Phi(x+2pi)=Phi(x)+2pi`, uniqueness in the shifted strip gives
`x(s+2pi)=x(s)+2pi`. All coefficients in (L) depend on `x` only through sine and cosine. Hence

    g_(s+2pi)=g_s,       g_(2pi)=id                                           (4.6)

at every point of `N_delta`, including complex points. No identity theorem enters.

## 5. ODE existence, continuation, and differentiability proved directly

**Local real-time existence.** On a closed ball inside `N_Delta`, let `|X|<=M`, `|DX|<=L`. Picard
iterates

    z_(n+1)(s)=z+integral_0^s X(z_n(v))dv                                     (5.1)

stay in a fixed smaller ball for `|s|<=min(r/(2M),1/(2L))`, and successive distances contract by
`L|s|<=1/2`. The uniform limit is continuous and satisfies the integral equation, hence is a local
solution. Uniqueness follows from (5.3).

**Continuation.** If a solution on a bounded time interval stays in a compact subset `Q` of the
domain, boundedness of `X` on `Q` makes it Cauchy at the endpoint. Its limit lies in `Q`, and a
local Picard solution extends it. Thus a maximal solution with compact closure in the domain
exists on the whole requested interval.

**Gronwall and the variational bound.** For two real-time solutions whose joining segment lies
where `|DX|<=L`, put `E(s)=|z1(s)-z2(s)|^2`. Then

    E'=2 Re<z1-z2,X(z1)-X(z2)><=2LE,
    (exp(-2Ls)E)'<=0,       |z1-z2|<=exp(Ls)|z1(0)-z2(0)|.                    (5.3)

The same calculation for `V'=DX(g_sz)V`, `V(0)=id`, gives `|V|<=exp(Ls)`. This linear equation
has a solution on the whole interval: its Picard series converges because its `n`th term is bounded
by `(Ls)^n/n!`. Two nonlinear solutions with the same start coincide, which proves the group law
wherever their curves are defined.

**Initial-data derivatives, without an ODE regularity citation.** Fix a complex initial-data
perturbation `h`, and write `z_h(s)=g_s(w+h)`, `z(s)=g_s(w)`. Suppose a time interval is partitioned
so that, on each part, both curves and their segment lie in one ball where `|DX|<=L` and the second
derivative is bounded by `M2`. On such a part, Taylor's integral formula gives

    X(z_h)-X(z)=DX(z)(z_h-z)+R_h,       |R_h|<=M2|z_h-z|^2/2.                  (5.4)

The linear system `V'=DX(z)V`, `V(0)=id`, supplies the candidate derivative. Put
`y_h=z_h-z-Vh`. Then `y_h(0)=0` and

    y_h'=DX(z)y_h+R_h.                                                         (5.5)

Gronwall applied first to `z_h-z` gives `|z_h-z|<=exp(Ls)|h|` (with the initial point reset at each
part). Applying it to `y_h` and inserting (5.4) gives

    |y_h(s)|<= (M2/2) integral_0^s exp(L(s-r)) exp(2Lr)|h|^2 dr
             <= C(s)|h|^2.                                                     (5.6)

The endpoint of one part is the initial point of the next, so the same argument propagates through
the finite partition. Therefore `z_h-z=Vh+O(|h|^2)`: the initial-data derivative exists, equals
`V`, and is complex-linear in `h`. Since `z` and `V` are continuous in `(s,w)`, this proves the
holomorphic dependence on initial data used on the saturation. No Weierstrass or analytic-ODE
theorem is invoked.

## 6. Reality, invariance, canonicity, equivariance, and `|DX|<=900`

**Reality and invariance of `K_in`.** For real parameters the root is real, so (L) is real. Along
the normalised real field `q'=u`, `u'=-q/r^3`, direct differentiation gives

    eps'=u.u'+(q.u)/r^3=0,       s'=u x u+q x(-q/r^3)=0.                      (6.1)

Using `q x s=q(q.u)-u r^2`,

    b'=(-q/r^3)x s-u/r+q(q.u)/r^3=0.                                          (6.2)

Thus `a,e` are constant and `g_t(K_in)=K_in`. For complex conjugation, the conjugate root solves
the conjugate fixed-point equation; uniqueness gives reality in the complex form as well.

**Canonicity.** Section 2 shows `X=J grad I`. If `V=Dg_s`, then `V'=J Hess(I)V` and

    d/ds(V^TJV)=V^T(Hess(I)J^TJ+J^2Hess(I))V=0,                               (6.3)

because `J^TJ=id`, `J^2=-id`, and the Hessian is symmetric. Since `V(0)=id`, `V^TJV=J`. On the
full space `g_t` is `g_t x id`, so it also preserves the outer form and every frozen-`p` bracket.

**Equivariance.** The coefficients in (L) depend only on `q.q,q.u,u.u`, and (L) is linear in
`(q,u)`. It therefore commutes with every complex orthogonal transformation, in particular with
`SO(3)` on real phase space. It fixes the outer variables pointwise.

**The field estimate on `N_Delta`.** Fix a real centre in `K_in` and take `|z-z0|<=Delta=1/100`.
The same calculation as (3.1), now with `Delta`, gives

    |q.q-r_*^2|/r_*^2<=Delta(2/r_*+Delta/r_*^2)<=21/500=:eta.                 (6.4)

Thus `|r0|>=(1-eta)^(1/2)r_*>=(97/100)r_*`, and

    |eps-eps0|<=DE0:=Delta(2*183/100+Delta)/2+eta/((97/100)r_*),
    DE0<5/13,       |a|<=9/5.                                                (6.5)

For a variation `h=(hq,hu)`, the chain rule gives

    delta eps=u.hu+q.hq/r0^3,      delta(w^3)=3a^(5/2)delta eps,
    delta X_q=w^3hu+u delta(w^3),
    delta X_u=-w^3hq/r0^3+3w^3q(q.hq)/r0^5-(q/r0^3)delta(w^3).                (6.6)

With `E_X=|u|+|q|/|r0|^3`, `|delta eps|<=E_X|h|`, and the triangle inequality yields

    |DX|<=|a|^(3/2)(1+|r0|^-3+3|q|^2|r0|^-5)+3|a|^(5/2)E_X^2.                  (6.7)

Insert `r_*>=49/100`, `|r0|>=(97/100)r_*`, `|q|<=r_*+Delta`, `|u|<=184/100`, and
`|a|^(3/2)<=(9/5)^2`, `|a|^(5/2)<=(9/5)^3`. The exact rational value is below `872.02`, hence
below `Lambda=900`. The program evaluates the displayed expression, not a decimal approximation.

## 7. Forward saturation and the frequency bound

Let `z0` be in `K_in`, `|z-z0|<sigma<=sigma*`, and `z0(s)=g_sz0`. On `[0,2pi]`, as long as
`|g_sz-z0(s)|<Delta`, their segment lies in `N_Delta`, so (5.3) gives

    |g_sz-g_sz0|<=exp(Lambda s)|z-z0|<C sigma<=Delta.                          (7.1)

A first time at which the left side reached `Delta` would contradict this strict inequality.
Continuation and (7.1) therefore hold on the whole period; here the closed form also supplies the
curve directly. Periodicity extends the estimate to every real time, with `exp(Lambda r)` for
`r=t mod 2pi`. The variational estimate gives `|Dg_t|<=C`. Uniqueness gives
`g_(t+s)=g_t o g_s`; consequently the definition of `g_t` on a saturation point is independent of
the representative `y=g_sz`. It follows that

    g_r(S_sigma)=S_sigma,       S_sigma subset T_(C sigma) subset N_Delta.     (7.2)

The centre `g_sz0` remains in `K_in`, and the outer centre is untouched. This is D4 with a fixed,
d-free loss `C`, paid once.

For the frequency, energy conservation makes `a(g_tz)=a(z)`, so it suffices to estimate the
initial tube. The derivative calculation (6.6) gives `|eps-eps0|<=E_X sigma`. With tenfold room,
put `D_a=10*2(9/5)(13/10)E_X<=310`. Then

    |a-a0|=2|a||a0||eps-eps0|<=D_a sigma<D_a Delta/5400<1/1000.                (7.3)

Hence `699/1000<|a|<1301/1000`. The exact inequalities
`(699/1000)^3>1/4` and `(1301/1000)^3<4` prove (1.5). Finally
`sin|arg a|<=1/700`, so `|arg omega|=(3/2)|arg a|<pi/2`, proving `Re omega>0`.

## 8. Bidirectional nesting and the exact S1/S2 interface

The one-way inclusion (7.2) is not by itself the nested Cauchy property. The needed stronger
statement follows by running the same estimate backwards.

**General nesting (N).** Let `0<eta<R<=sigma*`, `|z-z0|<R-eta` for some `z0` in `K_in`, and
`y=g_tz`. Then

    B(y,eta/C) subset g_t(B(z,eta)) subset B(y,C eta).                         (N)

*Proof.* For `p` with `|p-y|<eta/C`, put `T=(-t mod 2pi)` and
`c(s)=g_(s+t)z0`. The known curve `g_sy=g_(s+t)z` satisfies

    |g_sy-c(s)|<C(R-eta).                                                      (8.1)

As long as `|g_sp-g_sy|<eta`, both points and their segment lie in `B(c(s),Delta)`, because

    C(R-eta)+eta=CR-(C-1)eta<CR<=C sigma*=Delta.                               (8.2)

Gronwall therefore gives `|g_sp-g_sy|<=exp(Lambda s)|p-y|<eta`; a boundary hit is impossible and
continuation gives the solution through `T`. Since `g_Ty=z`, `g_Tp` lies in `B(z,eta)`. Applying
`g_t` proves the first inclusion. For the second, the forward estimate between `z` and any point of
`B(z,eta)` applies inside the same moving `Delta`-ball. QED.

**Anisotropic polydiscs.** Fix positive `a_q,a_u`, and let `P_tau(z0)` mean

    |q_i-q0_i|<=tau a_q,   |u_i-u0_i|<=tau a_u,   i=1,2,3.                     (8.3)

Put

    A0=(3a_q^2+3a_u^2)^(1/2),  amin=min(a_q,a_u),  Gamma=A0/amin,
    tau0=sigma*/A0,       calP_tau(z0)=union_t g_t(P_tau(z0)).                 (8.4)

The group law gives **S1**: `g_s(calP_tau(z0))=calP_tau(z0)`, with the same outer centre.
If `0<eta<tau0/Gamma` and `z` is in the interior of `P_(tau0-Gamma eta)(z0)`, then

    P_(eta/C)(g_tz) subset g_t(P_(Gamma eta)(z)) subset g_t(P_tau0(z0)).       (S2)

Indeed, the initial Hermitian margin is below `sigma*-A0 eta`. A point of the left polydisc is
within `A0 eta/C` of `g_tz`. Apply (N) with `eta` replaced by `A0 eta`; the preimage differs from
`z` by less than `A0 eta=Gamma eta amin`, hence lies in `P_(Gamma eta)(z)`. The second inclusion
is addition of coordinate margins. Strict margins handle the closed polydisc by slightly enlarging
`eta`. The outer polydisc is fixed, so its ordinary nesting needs no factor. All Cauchy radii are
therefore the fixed inner widths divided by `C`; no new loss occurs at a Lie step.

## 9. What is checked, what is supplied, and the remaining review

The 17 chemlean theorems check: the Lagrange position, energy, and derivative identities; the
Kepler and eccentricity identities; values at `0,2pi`; non-vacuity controls; the action derivative
algebra; the contraction, strip, and positive-radius constants; the real-set ranges; every rational
bound in section 3; the field singularity and `Lambda<=900` calculations; and the sharper frequency
window. `--sorries` lists nothing.

This supplies D4, the four circle-action textbook proofs, and the repaired S1/S2 interface with
absolute constants. It does **not** claim D1--D3, the outer-chart repair, J8, S4a, or closure of
k1/H/H6. Those are separate obligations. The only residual for this leaf is the strict rule's
independent second-agent review of the complete argument above. No mathematical premise is hidden
in that residual.
