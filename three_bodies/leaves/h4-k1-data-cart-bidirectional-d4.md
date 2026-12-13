# h4-k1-data-cart-bidirectional-d4

Lemma `h4-k1-data-cart-bidirectional-d4`. Supplies D4 and the repaired S1/S2 interface for
`r2-g1-h21-induction-and-p-analyticity` and `r3-k1-data-d-free-induction-constants`.

**Status: proved by the complete hand proof below. Strict closure is not claimed:** the required
independent second-agent check has not been made. There are no named `sorry` steps and no joins
made only by reading. The `.chem.py` checks exact arithmetic; it does not claim to formalise the
analysis. No float computation is used.

The new argument goes beyond the previous draft in three ways. It derives the forward estimate,
reality, periodicity, group law and canonicity instead of importing them. It proves the reverse
inclusion at **every point with the stated margin**, not just at real centres. It then gives the
exact anisotropic polydisc statement used for nested Cauchy estimates. Everything is in Cartesian
`(q,u)`. No eccentricity frame, `tau`, `theta`, `Lambda` band or arc chart occurs.

## 1. Statement and constants

Put `z=(q,u)` in `C^3 x C^3`, with Hermitian norm `|z|`. All dots below are complex bilinear, not
Hermitian. Define

    eps = u.u/2 - 1/r,   r = (q.q)^(1/2),   a = -1/(2 eps),   w = a^(1/2),
    X(q,u) = w^3 (u, -q/r^3),               I = w,   H0 = eps.

On real vectors, `s=q x u`, `b=u x s-q/|q|`, `e=|b|`, and `1/a=2/|q|-|u|^2`. Let

    K = {real (q,u): a in [7/10,13/10], e <= 3/10},
    W = union_{z0 in K} B(z0,delta0),       delta0 = 1/100,
    Lambda = 900,  C = exp(2 pi Lambda),    sigma1 = delta0/C.

The set `K` is compact. Its radius and speed ranges are

    49/100 <= |q| <= 169/100,       |u| <= 183/100.                    (1.1)

Indeed, with `r=|q|` and `x=q.u`, direct expansion gives

    e^2 = 1-|s|^2/a = (1-r/a)^2 + x^2/a,
    a^2 e^2-(r-a)^2 = a x^2 >= 0.                                      (1.2)

Thus `a(1-e) <= r <= a(1+e)`. The speed bound follows from `|u|^2=2/r-1/a`. Also
`|s|^2=a(1-e^2) >= 637/1000`, so `K` contains no radial or collision orbit.

**Theorem D4.** For `0 < sigma <= sigma1`, write `T_sigma={z:dist(z,K)<sigma}` and
`S_sigma=union_{t in R} g_t(T_sigma)`.

1. `X` is holomorphic on `W` and `|DX| <= Lambda` there. For `z in T_sigma`, `g_t z` exists for
   every real `t`, is holomorphic in `z`, and stays in `W`. The maps are `2 pi`-periodic in `t`,
   obey `g_(t+s)=g_t o g_s`, commute with conjugation and with `SO(3)`, and act as `g_t x id` on
   the outer variables `(Y',V')`. They preserve the inner symplectic form, and hence every bracket
   `dq^du+(p/rho)dY'^dV'`.
2. If `z0 in K`, `z in B(z0,sigma)`, and `r` is `s` reduced modulo `2 pi`, then

       |g_s z-g_s z0| <= exp(Lambda r)|z-z0| < C sigma,                (F)

   and `|Dg_s| <= C` on `S_sigma`. Consequently `S_sigma` is invariant and lies in
   `T_(C sigma)`, with the same outer centre.
3. On `S_sigma`, `a` is constant on each orbit and `omega=a^(-3/2)` satisfies

       Re omega > 0,       0.60 <= |omega| <= 2.16.                    (O)
4. **Real-centre reverse inclusion.** If `z0 in K` and `0<delta<=delta0`, then

       B(g_t z0,delta/C) subset g_t(B(z0,delta)).                      (R)
5. **General nested bidirectional inclusion.** If `0<delta<R<=sigma1` and
   `|z-z0|<R-delta` for some `z0 in K`, then, with `y=g_t z`,

       B(y,delta/C) subset g_t(B(z,delta)) subset B(y,C delta).        (N)

Part 5 is the same-centre repair at arbitrary tube points. Section 7 converts it to the exact
polydisc form of S2. All constants depend only on `delta0`, `K` and the choice `Lambda=900`; none
depends on `d` or `p`.

## 2. Holomorphy and the derivative bound on W

Fix real `z0=(q0,u0) in K`, `r0=|q0|`, and `|z-z0| <= delta0`. Cauchy-Schwarz gives

    |q.q-r0^2| <= delta0(2r0+delta0),
    |q.q-r0^2|/r0^2 <= delta0(2/r0+delta0/r0^2) <= 21/500 =: eta.      (2.1)

Thus `q.q` is in the right half-plane and its principal root is holomorphic. Since `Re r >= 0`,
`|r+r0| >= r0`, so

    |r-r0| = |r^2-r0^2|/|r+r0| <= eta r0,
    |r| >= (1-eta)^(1/2) r0 >= (97/100)r0.                             (2.2)

Similarly,

    |eps-eps0| <= delta0(2|u0|+delta0)/2 + eta/((97/100)r0) =: DE.

Exact arithmetic gives `DE<5/13<=|eps0|`. Hence `eps` lies in a disc about a negative real number
not containing zero, `Re a>0`, the principal powers are holomorphic, and `|a|<=9/5`.

For a variation `h=(hq,hu)`, put `E=|u|+|q|/|r|^3`. Then

    delta eps = u.hu+q.hq/r^3,          |delta eps| <= E|h|,
    delta(w^3) = 3a^(5/2) delta eps,
    delta X_q = w^3 hu+u delta(w^3),
    delta X_u = -w^3 hq/r^3+3w^3q(q.hq)/r^5-(q/r^3)delta(w^3).         (2.3)

The triangle inequality therefore yields

    |DX| <= |a|^(3/2)(1+|r|^-3+3|q|^2|r|^-5)+3|a|^(5/2)E^2.             (2.4)

Use `r0>=49/100`, `|r|>=(97/100)r0`, `|q|<=r0+delta0`, `|u|<=184/100`, and
`|a|^(3/2)<=(9/5)^2`, `|a|^(5/2)<=(9/5)^3`. The resulting rational expression is at most `900`;
the program evaluates that expression, rather than rounding it. This proves `|DX|<=900` on `W`.

## 3. The three ODE facts, proved in the form used here

No general ODE theorem is imported as a join.

**Local existence, uniqueness and holomorphic dependence.** Let `X` be holomorphic on an open
set. On a closed ball where `|X|<=M` and `|DX|<=L`, Picard iterates

    z_(n+1)(s)=z+integral_0^s X(z_n(v))dv

stay in a fixed smaller ball for `|s|<=min(r/(2M),1/(2L))`, and their successive distances
contract by `L|s|`. They converge uniformly to the unique solution. Each iterate is holomorphic
in the initial point and in complex `s`. On every interior polydisc, the multidimensional Cauchy
integral formula passes to the uniform limit; differentiating that integral shows that the limit
is jointly holomorphic. If two real-time solutions have the same start, Gronwall below makes
their difference zero. This gives local existence, uniqueness, and holomorphic dependence on the
initial data.

**Continuation.** If a maximal solution on a bounded time interval stays in a compact subset `Q`
of the domain, boundedness of `X` on `Q` makes `z(s)` Cauchy at the endpoint. Its limit is in `Q`,
and a local solution there extends the maximal solution, a contradiction. Thus a solution whose
trajectory has a compact closure in the domain exists on the whole requested interval.

**Gronwall, without a Dini-derivative appeal.** Suppose two solutions and the segment between
them lie where `|DX|<=Lambda`. For `E(s)=|z1(s)-z2(s)|^2`,

    E' = 2 Re<z1-z2,X(z1)-X(z2)> <= 2 Lambda E.                        (3.1)

Therefore `(exp(-2 Lambda s)E)'<=0`, and
`|z1(s)-z2(s)|<=exp(Lambda s)|z1(0)-z2(0)|`. The variational equation
`V'=DX(g_s z)V`, `V(0)=id`, similarly gives `|Dg_s(z)|<=exp(Lambda s)`.

The group law follows by applying uniqueness to the two curves through `g_s z`, and periodicity
extends every local statement to all real times.

## 4. Real closed form, reality and the period

At a real point of `W`, `a>0`. Moreover `|s-s0|<=delta0(|u|+|q0|)<=353/10000`, while
`|s0|>79/100`; hence `s != 0` and `e^2=1-|s|^2/a<1`. Thus the real closed form applies throughout
the real part of `W`.

Write `r0=|q|`, `sg=q.u`, `A=1-r0/a`, `B=sg/w`. Then `A^2+B^2=e^2`, so
`A=e cos E0`, `B=e sin E0` for some real `E0`. Let `x(s)` solve

    Phi(x)=x-A sin x+B(1-cos x)=s.                                    (K)

Because `Phi'(x)=1-e cos(x+E0)>=1-e>0` and `Phi(x+2pi)=Phi(x)+2pi`, `Phi` is an increasing
bijection of `R`, and the root is unique for every real `s`. Define

    r  = a Phi'(x),
    f  = 1-(a/r0)(1-cos x),       G = w r0 sin x+a sg(1-cos x),
    F  = -w sin x/(r r0),         Gd= 1-(a/r)(1-cos x),
    Gamma_s(q,u) = (f q+G u,F q+Gd u).                                (L)

Here `r=a Phi'(x)>0`. Direct expansion of (L), using `q.q=r0^2`, `q.u=sg` and
`u.u=2/r0-1/a`, gives the polynomial identities

    q(s).q(s)=r^2,                    u(s).u(s)=2/r-1/a,
    df/ds=w^3 F,       dG/ds=w^3 Gd,
    dF/ds=-w^3 f/r^3,  dGd/ds=-w^3 G/r^3.                             (4.1)

For the derivatives, `(K)` gives `x'=1/Phi'(x)=a/r`; the four `x`-derivative identities are
immediate from the displayed formulas and `cos^2 x+sin^2 x=1`. For example,
`d(f r0)/dx=-a sin x`, which with `x'=a/r` is the first identity. The other three are the same
short expansion. Consequently `d Gamma_s/ds=X(Gamma_s)`. At `s=0`, `x=0` and (L) is the identity.
Uniqueness in section 3 identifies `Gamma_s` with `g_s`. This proves that the real flow exists for
all real time and maps real points to real points.

The uniqueness of the real root also gives `x(s+2pi)=x(s)+2pi`. Every coefficient in (L) depends
on `x` only through its sine and cosine, so

    g_(s+2pi)=g_s,          g_(2pi)=id                                (4.2)

on the real part of `W`.

For invariance of `K`, differentiation along `w^(-3)X`, that is along `(u,-q/r^3)`, gives

    eps'=0,       s'=u x u+q x(-q/r^3)=0,
    b'=0          (using q x s=q(q.u)-u(q.q)).                         (4.3)

Thus `a,e` are constant and `g_t(K)=K`.

Finally, `W` is conjugation-invariant and `conj X(conj z)=X(z)`: principal roots and powers at
real centres have real Taylor coefficients. If `z(s)` is a solution, so is `conj z(s)` from the
conjugate initial point. Uniqueness gives `conj g_s(conj z)=g_s(z)`. The scalar coefficients in
(L) also show immediately that the real flow commutes with every rotation; equivalently,
`X(Rq,Ru)=R X(q,u)` and uniqueness gives the same statement. This proves the reality and
equivariance clauses without citing R-g.

## 5. Forward estimate and complex periodicity

Fix `z0 in K`, `z in B(z0,sigma)` with `sigma<=sigma1`, and write `z0(s)=g_s z0`. On `[0,2pi]`, as
long as `|z(s)-z0(s)|<delta0`, both points and their segment lie in a ball of section 2. Gronwall
therefore gives

    |z(s)-z0(s)| <= exp(Lambda s)|z-z0| < C sigma <= delta0.           (5.1)

For each fixed `z`, the last bound with `|z-z0|` in place of `sigma` leaves a fixed positive
margin to `delta0`. Its trajectory consequently has compact closure in `W`, and continuation
shows that it exists on all of `[0,2pi]`. This proves (F) on one period and shows holomorphic
dependence on `z`.

The function `g_(2pi)(z)-z` is holomorphic on each such ball. It vanishes on the whole real open
ball by section 4. All its Taylor coefficients at `z0` therefore vanish: they are limits of real
direction difference quotients. It vanishes on the complex ball. Thus (4.2) holds on `T_sigma`.
The group law now makes the flow global and `2pi`-periodic, and reducing `s` modulo `2pi` proves
(F) for every real `s`. In particular `S_sigma subset T_(C sigma) subset W`.

The variational estimate of section 3 applies along every such orbit, so `|Dg_s|<=C` after one
period reduction. Since `g_t` has no outer component, on the full phase space it is `g_t x id`.
The saturation is invariant by the group law and period, and the outer centre is fixed pointwise.

## 6. Both reverse inclusions

### 6.1. Real centres

Take `z0 in K`, `0<delta<=delta0`, and `p` with `|p-g_t z0|<delta/C`. Put `z0'=g_t z0 in K` and
choose `T=(-t mod 2pi) in [0,2pi)`. Since `delta/C<=sigma1`, section 5 applies with real centre
`z0'` and initial radius `delta/C`. Hence `g_T p` exists and

    |g_T p-g_T z0'| < C(delta/C)=delta.

But `g_T=g_(-t)` and `g_T z0'=z0`. Thus `g_(-t)p in B(z0,delta)`, and applying `g_t` proves (R).

### 6.2. Arbitrary points with a margin

This is the step that was only named in the previous draft. Let `0<delta<R<=sigma1`,
`|z-z0|<R-delta`, `y=g_t z`, and `|p-y|<delta/C`. Again put `T=(-t mod 2pi)` and consider the
forward curves `g_s p`, `g_s y`, together with the real centre curve
`c(s)=g_s(g_t z0)=g_(s+t)z0`, for `0<=s<=T`.

The known curve `g_s y=g_(s+t)z` satisfies, after reducing `s+t` modulo `2pi`,

    |g_s y-c(s)| < C|z-z0| < C(R-delta).                               (6.1)

As long as `|g_s p-g_s y|<delta`, both endpoints and their segment lie in `B(c(s),delta0)`,
because

    C(R-delta)+delta = CR-(C-1)delta < CR <= C sigma1 = delta0.         (6.2)

Gronwall between the two curves therefore gives

    |g_s p-g_s y| <= exp(Lambda s)|p-y| < C(delta/C)=delta.             (6.3)

This is a continuation estimate, not a circular use of (F) at a complex centre. The strict
margin in (6.2) gives a compact closure in `W`, so the solution through `p` reaches `s=T`.
At that time `g_T y=z`, hence `|g_T p-z|<delta`. Applying `g_t` gives the first inclusion of (N).

For the second inclusion, if `z' in B(z,delta)`, then both `z,z'` are in `B(z0,R)`. Their forward
orbits stay in the same moving ball `B(c(0),delta0)`; Gronwall between them yields
`|g_t z'-g_t z|<C|z'-z|<C delta`. This proves (N).

## 7. S1/S2 in exact anisotropic polydisc form

For positive fixed widths `a_q,a_u`, let `P_r(z0)` be the inner coordinate polydisc

    |q_i-q0_i| < r a_q,       |u_i-u0_i| < r a_u,       i=1,2,3.       (7.1)

Define

    A0 = (3a_q^2+3a_u^2)^(1/2),   amin=min(a_q,a_u),
    Gamma=A0/amin >= 1,           tau0=sigma1/A0=delta0/(C A0).        (7.2)

Thus `P_tau(z0)` has Hermitian radius `<A0 tau`, and `A0 tau0=sigma1`. The saturated tube with
the **same real inner centre and the same outer centre** is

    calP_tau(z0)=union_{t in R}g_t(P_tau(z0)),
    calT_tau(c)=calP_tau(z0) x O_tau(c),                                (7.3)

where `O_tau(c)` is the outer relative polydisc and `g_t` acts as `g_t x id`.

**S1.** The group law gives `g_s(calT_tau(c))=calT_tau(c)`. The outer pair, and hence the outer
centre `y`, is unchanged.

**S2, with explicit norm bookkeeping.** If `0<eta<tau0/Gamma` and `z in P_(tau0-Gamma eta)(z0)`,
then

    P_(eta/C)(g_t z) subset g_t(P_(Gamma eta)(z))
                       subset g_t(P_tau0(z0)).                           (S2)

*Proof.* At `z`, the Hermitian distance to `z0` is below

    A0(tau0-Gamma eta)=sigma1-A0 Gamma eta <= sigma1-A0 eta.             (7.4)

A point of `P_(eta/C)(g_t z)` has Hermitian distance to `g_t z` below `A0 eta/C`. Apply (N) with
`R=sigma1` and `delta=A0 eta`: its hypotheses are `delta<R` and `|z-z0|<R-delta`, both supplied
by (7.4). It gives a point `z'=g_(-t)p` with `|z'-z|<A0 eta`. For each coordinate,

    |q'_i-q_i| < A0 eta = Gamma eta amin <= Gamma eta a_q,

and similarly for `u_i`. Hence `z' in P_(Gamma eta)(z)`. The second inclusion in (S2) is just the
addition of the coordinate margins. QED

The outer polydisc has its ordinary nested property because it is not moved. Therefore (S2) is
exactly the nested Cauchy property on the saturated tube, with inner Cauchy radii
`(eta/C)a_q,(eta/C)a_u`. If the induction calls its margin `kappa`, take `eta=kappa/Gamma`; the
radii are then `kappa a_q/(C Gamma)`. In the isotropic case `a_q=a_u`, `Gamma=sqrt 6`, the fixed
norm factor of the previous draft. Absorbing that one fixed factor into the displayed base widths
gives the requested `a_q/C,a_u/C` form. Starting at `A0 tau0=delta0/C`, every constant is d-free
and p-free; no extra shrinking by `C` occurs at a Lie step.

This statement also makes precise what must be used downstream: it is the **saturated** tube
(7.3), not the unsaturated static polydisc `P_tau(z0)`, that is `g`-invariant.

## 8. Canonicity and the frequency bound

**Canonicity, derived.** Since `H0=eps=-1/(2I^2)`, `dH0=I^(-3)dI`, so `dI=I^3dH0`. Thus `X=J grad I`:
`g_s` is directly the Hamiltonian flow of `I`, not merely an arbitrary time change. For
`Omega=sum dq_i^du_i`, Cartan's identity and `i_X Omega=dI` (up to the fixed sign convention) give

    d/ds(g_s^*Omega)=g_s^*(d i_X Omega+i_X d Omega)=g_s^*(ddI)=0.        (8.1)

At `s=0` the pullback is `Omega`, proving `g_s^*Omega=Omega`. On the full space `g_s` is
`g_s x id`, so it also preserves `(p/rho)sum dY'_i^dV'_i` for every fixed `p`.

**Frequency.** Energy conservation gives `a(g_t z)=a(z)`, so it suffices to estimate `a` on
`T_sigma`. For `z in B(z0,sigma)`, the derivative estimate in section 2 gives
`|eps-eps0|<=E sigma`. Using `a-a0=2aa0(eps-eps0)`, `|a|<=9/5`, `|a0|<=13/10`, and the explicit
bound for `E`,

    |a-a0| <= 2(9/5)(13/10)E sigma <= 1/10                              (8.2)

when `sigma<=1/310`; and `sigma1<=1/310` because `C>=1+2pi Lambda>310` (using `exp x>=1+x`). Consequently
`3/5<=|a|<=7/5`. The disc of radius `1/10` about real `a0>=7/10` has
`sin|arg a|<=(1/10)/a0<=1/7`, hence `|arg a|<=(pi/2)(1/7)<1/4`. For `omega=a^(-3/2)`, this gives
`Re omega>0` and

    (5/7)^(3/2) <= |omega| <= (5/3)^(3/2).

Squaring the endpoints gives the exact rational checks `125/343>=36/100` and
`125/27<=46656/10000`, hence (O).

## 9. What this supplies, and what it does not

* D4 is supplied with the bidirectional, same-centre estimate, not merely the one-way inclusion
  `S_sigma subset T_(C sigma)`.
* S1 and S2 are supplied on the saturated relative tube (7.3), with the same outer centre and
  starting Hermitian radius `delta0/C`. The mean and primitive operations can keep the same
  centre, and their constants remain d-free.
* The refuted global nearly parabolic chart is neither used nor repaired. S4a can use this
  Cartesian tube on the actual arc, but S4a itself, D1 to D3, the J8 recursion and the outer-chart
  constants are outside this lemma and are not claimed here.

The only remaining step before `strict_closed=true` is the required independent check of this
complete argument. That is a review obligation, not a hidden mathematical premise.

## 10. Program and sources

Program: [h4-k1-data-cart-bidirectional-d4.chem.py](h4-k1-data-cart-bidirectional-d4.chem.py).
It checks the real-set ranges, the rational bounds in section 2, the `Lambda<=900` estimate, the
exponent budget, the norm conversion, the nested-margin identities on exact rational cases, and
(O). It contains no `sorry`. The general inequalities and analytic arguments are proved above,
not represented as finite samples.

Final checks in this worktree:

    uv run chemlean three_bodies/leaves/h4-k1-data-cart-bidirectional-d4.chem.py
    ...: ok (10 theorems)

    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-cart-bidirectional-d4.chem.py
    ...: ok (10 theorems)       [no sorry entries]

    uv run ruff check three_bodies/leaves/h4-k1-data-cart-bidirectional-d4.chem.py
    All checks passed!

    uv run ruff format --check three_bodies/leaves/h4-k1-data-cart-bidirectional-d4.chem.py
    1 file already formatted

Both chemlean commands print `Lambda <= 900; nested D4 budgets and 0.60 <= |omega| <= 2.16
checked exactly` before the status line. Full-repo checks and the general-theorem `--sorries`
run are left to the final judge, as required for this task.

Sources, all actually read in this pass:

* `r3-k1-data-saturated-tube.md` and its program — **read in full**. Source of the set-up and the
  numerical route to `Lambda<=900`; every statement used here is re-derived in sections 1 to 6.
* `r2-g1-h21-circle-action-complex-tube.md` and its program — **read in full**. Source of the
  Lagrange formula (L). Its identities are independently expanded in section 4; no appeal is made
  to its four `sorry` steps.
* `r3-k1-data-d-free-induction-constants.md` — **read in full**. Used to identify the exact S1/S2
  consumer interface, not as a proof of that interface.
* `r3-k1-data-reality-of-generators.md` — **read in full**. R-g is not imported; reality is proved
  in section 4.
* `r3-k1-data-real-set-constants.md`, `r3-k1-data-relative-cauchy.md`, and
  `r3-k1-data-s4a-chart-transfer.md` — **read**. Used only to check constants and the downstream
  scope stated in section 9.

Danby and Battin were named by the older leaf for the Lagrange formula but were **not read** here;
nothing rests on them. No outside paper is used. No claim in this leaf rests on a source that was
only quoted.
