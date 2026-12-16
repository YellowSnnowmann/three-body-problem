# h4. Intrinsic Cartesian tube, with the nearly parabolic chart only on the arc

Lemma `h4-k1-data-cart-arc-chart`, kind computation. Program:
[h4-k1-data-cart-arc-chart.totum.py](h4-k1-data-cart-arc-chart.totum.py).

**Status: proved-conditional.** The chart statements (F), (I), J3, JI, JC and JR are proved below,
with explicit constants. The only unproved mathematical input is **H1**, the Cartesian normal-form
induction itself. No second agent has checked this version, so `strict_closed = false`.

This replaces the previous attempt rather than repeating it. In particular:

* J3 is now an exact consequence of fixed total spin, not an assumed band.
* The old forward angle estimate was not sufficient: it bounded one frame vector only by
  `O(sigma d^(-1/2))` and then treated it as `O(sigma)`. Section 3 instead uses the regular pair
  `(Q,T) = (1 + e cos theta, e sin theta)` and the sharp real identity `r|v| <= 2 Lambda/sqrt(w)`.
* The constants of both (F) and (I) are fully collected. The old inverse lower bound for `C_I` was
  only a placeholder and is not used.
* There is no J1 identification join. H1 is run in Cartesian variables. The chart below is applied
  afterwards, to old or new Cartesian variables alike.
* JC is exact. Its forward `v`-row is not `p`-free: `|dv/dLambda| >= rho/(2p^3)`. The direction used
  to put a contract polydisc in the Kepler chart has `|dLambda/dv| <= 2p^3/rho`, so this causes no
  loss in S4a.

## 0. Sources and joins

Read in full for this version:

* [r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md). Its counterexamples A, B,
  C stand. Its corrected directions are reproved here with different angle and constant estimates.
* [h21-equivariant-normal-form](h21-equivariant-normal-form.md), sections 1 to 7. Used for the
  Cartesian induction scheme and its rotation-equivariant averaging and bracket operations.
* [h41-section-chart-uniform](h41-section-chart-uniform.md). Used for the definitions of the frame,
  `(a,kappa,eta,lambda)`, `C,v`, and the section angle.
* [r2-g2-normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md), sections 1 to 3.
  Used for the real set `K` and the arc facts.
* [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md). Read to check which direction
  of JC its polydisc inclusion uses.
* [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md) and
  [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md). Read for H1 and
  the Cartesian tube widths. H1 remains conditional there, including its nested-tube repair.
* Notes [95](../notes/95-b-forced-pair.md) sections 1 and 2 and
  [183](../notes/183-b-polar-torque.md) sections 1 and 2, read. Used only for the displayed
  definitions; the identities used here are rederived.

No outside paper is used. No float run is used. The program checks exact rational identities and
negative controls; finite samples are evidence, while the proofs below are for the stated domains.

**Named input H1.** On the relative Cartesian tube, the finite H21 induction supplies holomorphic
`Z_n,G_s`, their flows, reality and the stated weighted bounds. H1 is not reproved in this leaf. All
other chart steps are shown. The program has one `sorry`, naming H1. The hand analytic arguments
(root branches, trigonometric bounds, Cauchy, fixed-point and ODE arguments) are in sections 2, 6
and 7; they are not reads from a textbook.

## 1. The real set and the exact angular-momentum band J3

Write `k0` for the outer gravitational parameter, `s=q x u`, `h=Y x V`, and
`L=s+rho h`. The family fixes `L`, and `p=rho sqrt(k0)/|L|`. On `K`,

    a in [7/10,13/10],   |b| <= 3/10,   |c| <= 3/4,
    r_y := |Y'| >= 1/16,   tau in [d/4,8d].

Here `Y'=p^2Y`, `V'=V/p`, `Lambda=|Y' x V'|=p|h|`. Also
`|s|^2=a(1-|b|^2) <= 13/10`, so put `S0=sqrt(13/10)`. Since `rho h=L-s`,

    Lambda = (p/rho)|L-s| = sqrt(k0) |L-s|/|L|,
    sqrt(k0)(1-S0/|L|) <= Lambda <= sqrt(k0)(1+S0/|L|).

Assume `S0/|L| <= 1/2`, equivalently `p <= rho sqrt(k0)/(2S0)`. Then **J3 is proved**, with

    Lambda_- = sqrt(k0)/2,   Lambda_+ = 3 sqrt(k0)/2.

Any tighter band from the family may be used instead. Throughout take `d <= d0 <= 1` and

    72 d0 Lambda_+^2 <= rho k0^2,   c1 := Lambda_-^2/(4 rho k0^2).

For a real point put `e0` for its outer eccentricity and `delta0=1-e0`. The identities below give
`e0^2 >= 7/9` and `delta0 >= c1 d`. Indeed `1-e0^2=2 tau Lambda^2/(rho k0^2)` lies between
`d Lambda_-^2/(2 rho k0^2)` and `16d Lambda_+^2/(rho k0^2)`.

## 2. The chart, its right inverse, and elementary complex estimates

At a noncollision outer point define

    tau = rho(k0/|Y'|-|V'|^2/2),  ell=Y' x V',  Lambda=|ell|,
    ev = V' x ell/k0-Y'/|Y'|,  e=|ev|,  m=ell/Lambda,
    ehat=ev/e,  nhat=m x ehat,
    Q = Lambda^2/(k0|Y'|),  T = Lambda(Y'.V')/(k0|Y'|),
    w := Q = 1+e cos theta,  T=e sin theta.

The inverse, with `p_sem=Lambda^2/k0`, is

    Y' = p_sem w^-1 (cos theta ehat+sin theta nhat),
    V' = (k0/Lambda)(-sin theta ehat+(e+cos theta)nhat),
    e^2 = 1-2 tau Lambda^2/(rho k0^2).

Direct substitution gives `Y' x V'=Lambda m`, `ev=e ehat`, the energy identity, `Q=w`, and
`T=e sin theta`. Moreover `(Q-1,T)=e(cos theta,sin theta)`. Thus a local branch of `theta` is
obtained from `Q-1+iT` by `atan2`, without a `1/sin theta` or a frame denominator. This is the
regular angle formula missing from the previous proof.

We use the following elementary facts, all checked directly. If `z` is in the right half-plane,
the principal square root is holomorphic and `Re sqrt(z)>0`. For `|z|<=1`, the power series give
`|sin z| <= 2|z|` and `|cos z-1| <= |z|^2`. On a disc `|z-z0|<|z0|/4`, a branch of `log z` is
holomorphic and `|log z-log z0| <= 2|z-z0|` when `|z0|>=1/sqrt(2)`; this follows by integrating
`1/z` on the segment. Cauchy's estimate is the one-variable contour integral applied in each
coordinate. No identity theorem is needed: the inverse identities above are direct substitutions on
each chosen branch.

## 3. Forward direction (F), with explicit constants

Define

    CQ = 258/5,
    CT = 15246/875 + 117/10,
    Ctheta = 2(CQ+CT),
    Ce2 = Lambda_+^2 [725/(4k0) + 2268/(5 rho k0^2 sqrt(c1))],
    Ce = Ce2/sqrt(2),
    Lambda_b = Lambda_+ + Lambda_-/6,
    Cev = 4 sqrt(2k0)/k0 [Lambda_b + (21/5)Lambda_+/sqrt(c1)] + 3,
    Eb = 1 + (22/5)sqrt(2k0) Lambda_b/k0,
    CLambda = 63 Lambda_+/(10 sqrt(c1)),
    Cframe = 3 sqrt(2)[Cev+Ce+Eb (14 Lambda_+/(Lambda_- sqrt(c1)))],
    sigma_F = min(1/10, 1/(58 rho k0),
                  5 Lambda_- sqrt(c1)/(126 Lambda_+),
                  1/(8(CQ+CT))),
    C_F = max(58 rho k0, CLambda, Cframe, Ctheta/c1).

Let `R_sigma` be the Hermitian relative tube `|Y'-y|<=sigma|y|`,
`|V'-v|<=sigma|v|` about real points of `K`.

**(F).** For `sigma <= sigma_F d`, the chart is holomorphic and injective on `R_sigma`, and its
image lies in `T_(C_F sigma/d)`. Here `T_epsilon` has widths `epsilon d` in `tau`, `epsilon` in
`Lambda` and the frame, and `epsilon delta0` in `theta`.

*Proof.* Write `r=|y|`, `w0=1+e0 cos theta0`. The real Kepler identities give

    r = Lambda0^2/(k0 w0),
    r^2|v|^2 = Lambda0^2 [2w0-(1-e0^2)]/w0^2 <= 2 Lambda0^2/w0,

because `1-e0^2 >= 0`. Hence

    r|v| <= 2 Lambda0/sqrt(w0),  w0 >= delta0 >= c1d.       (1)

Also `|v| <= sqrt(2k0/r) <= 4 sqrt(2k0)`. Put `sigma<=1/10`. The bilinear root satisfies
`|Y'.Y'-r^2| <= (21/100)r^2`, so `|sqrt(Y'.Y')| >= 7r/8`, and

    |1/|Y'|-1/r| <= (3/2)sigma/r,  |Y'/|Y'|-y/r| <= 3 sigma.

The energy estimate of the outer-chart leaf remains valid:

    |dtau| <= 58 rho k0 sigma <= d.                           (2)

For `ell=Y' x V'`, equation (1) gives

    |dell| <= (21/10)sigma r|v| <= (21/5)Lambda0 sigma/sqrt(w0) =: A.

The third condition in `sigma_F` makes `A<=Lambda_-/6`. Consequently `Lambda^2` stays away from
zero, `|dLambda| <= 3A/2 <= Lambda0/4`, and

    |d(Lambda^2)| <= (9/2)Lambda0 |dLambda|
                    <= (567/20)Lambda0^2 sigma/sqrt(w0).       (3)

In particular `|dm| <= (A+|dLambda|)/|Lambda| <= 14 Lambda_+ sigma/(Lambda_- sqrt(w0))`.

Now the angle. From (3), `1/|Y'|` and `r=Lambda0^2/(k0w0)`, direct collection gives

    |dQ| <= sigma[(162/5)sqrt(w0)+(3/2)w0] <= CQ sigma.

For `T`, put `D=Y'.V'` and `B=Lambda/(k0|Y'|)`. Then `T=BD`, `|D0|<=2 Lambda0/sqrt(w0)`,
`|dD|<=A`, `|B0|=w0/Lambda0`, and

    |dB| <= (sigma/Lambda0)[(36/5)sqrt(w0)+(3/2)w0].

Expanding `d(BD)=(dB)D+B0(dD)+(dB)(dD)` therefore gives the fully collected estimate

    |dT| <= sigma[72/5+(36/5)sqrt(w0)
                    +sigma(756/25+(63/10)sqrt(w0))]
           <= CT sigma.                                            (4)

For the last inequality, `sqrt(w0)<=3/2`, and the last condition in `sigma_F` implies
`sigma<=1/100`; the bracket is at most `255969/10000 < CT`. Since `(Q-1,T)=e exp(i theta)`
and `e0>=sqrt(7/9)`, that condition also makes the `(Q,T)` displacement at most `1/8`.
The logarithm estimate of section 2 therefore gives

    |d theta| <= 2(CQ+CT)sigma = Ctheta sigma.                     (5)

This proves the `O(sigma)` angle bound without pretending that the frame moves only by `O(sigma)`.

For the remaining frame entries, `e^2=1-2tau Lambda^2/(rho k0^2)`, (2), (3), and
`d/sqrt(w0)<=1/sqrt(c1)` give `|d(e^2)| <= Ce2 sigma`. To check its root margin, put
`x=rho k0`. Then `x>=162d`, `sqrt(c1)=1/(4 sqrt(x))`, and

    Ce2 = 6525/16 + 20412/(5 sqrt(x)).

Using `sigma<=d/(58x)` in the first term and `sigma<=5d/(1512 sqrt(x))` in the second gives
`|d(e^2)|<1/7`. The real centre has `1-e0^2<=2/9`, so the tube stays in `|1-e^2|<1/2`;
integration of `1/(2 sqrt(z))` on that disc gives `|de| <= Ce sigma`. Also

    |d ev| <= (|v| sigma |ell|+|v| A)/k0+3 sigma <= Cev sigma/d,

where the conversion from `1/sqrt(d)` to `1/d` uses `d<=1`. Finally

    |d ehat| <= sqrt(2)(Cev+Ce)sigma/d,
    |d nhat| <= sqrt(2)Eb |dm|+|d ehat|,

which accounts for `Cframe`. The tube conditions now follow term by term: `C_F>=58 rho k0` for
`tau`, `C_F>=max(CLambda,Cframe)` for `Lambda` and the frame, and

    |d theta| <= Ctheta sigma <= (C_F sigma/d)c1d <= (C_F sigma/d)delta0.

Injectivity is the explicit right inverse of section 2, with the angle branch selected by (5). `[]`

## 4. Inverse direction (I), with explicit constants

Put

    Ae2 = 2(4 Lambda_+^2+20 Lambda_+)/(rho k0^2),
    Cp = 5/(2 Lambda_-),
    Cw = 2 Ae2/c1+3,
    Cr = Cp+(8/3)Cw,
    CY = 8 Cr+14,
    CW = 2 Ae2/c1+26,
    CV = CW+4/Lambda_-,
    CI0 = max(CY,CV),  CI = 2 CI0,
    sigma_I = min(1/10, Lambda_-/2, 1/(4 Ae2), 1/(4 Cw),
                  1/Cp, 1/CW, 1/(4 CI0)).

**(I).** For `sigma' <= sigma_I`, the explicit inverse is holomorphic on `T_sigma'`, injective
modulo `2 pi` in `theta`, and maps into `R_(CI0 sigma')`. Its Jacobian in relative norms is at most
`CI`. Thus one may use `CI` in both conclusions.

*Proof.* All primes below refer to the chart perturbation, not to differentiation. First
`|Lambda| <= 2 Lambda_+`, `|d(e^2)| <= Ae2 d sigma' <= 1/4`, and hence
`|de| <= Ae2 d sigma' <= (Ae2/c1)delta0 sigma'`. The semilatus rectum moves relatively by at most
`Cp sigma'`.

Write `w0=1+e0 cos theta0` and `w=1+e cos theta`. The identity

    (1+e0 cos theta0)^2-(1-cos^2 theta0)(1-e0^2)=(e0+cos theta0)^2

gives `|sin theta0| <= w0/sqrt(1-e0^2)`. With `|d theta| <= sigma' delta0` and section 2,

    |cos theta-cos theta0| <= 3 w0 sigma'.

Therefore `|dw| <= Cw w0 sigma' <= w0/4`. Also `|w0/w-1| <= (4/3)Cw sigma'`, so
`|r/r0-1| <= Cr sigma'`. For `u=cos(theta) ehat+sin(theta) nhat`, the frame widths and the
trigonometric estimate give `|u|<=4` and `|du|<=16 sigma'`. Expanding `d(ru)=(dr)u+r0 du`
gives `|dY'| <= (4Cr+16)r0 sigma' <= CY r0 sigma'`, since `Cr>=8`.

For velocity, let `S0=|V'0|Lambda0/k0`. Then

    S0^2 = (e0+cos theta0)^2+sin^2 theta0 = 2w0-(1-e0^2),
    S0 >= delta0,  S0 <= 2,  w0 <= 2 S0.

The last inequality follows from `1-e0^2 <= 2 delta0 <= 2 S0`. Both trigonometric differences are
at most `3w0 sigma' <= 6 S0 sigma'`. The new frame vectors have norm at most `11/10`, and the
real coefficients `sin(theta0)` and `e0+cos(theta0)` have norm at most `S0`. Together with
`|de| <= (Ae2/c1)S0 sigma'`, expansion of the four perturbation terms gives

    |dW| <= [(11/10)Ae2/c1+76/5] S0 sigma' <= CW S0 sigma',
    |d(k0/Lambda)|/(k0/Lambda0) <= 2 sigma'/Lambda_-.

Since `sigma' <= 1/CW`, telescoping as `d(AW)=(dA)W+A0 dW` yields
`|dV'| <= CV |V'0| sigma'`. Holomorphy follows from
`|w|>=3w0/4`, `|Lambda|>=Lambda_-/2`, and `|e|>=1/2`. Applying the same estimates on a tube of
half width and Cauchy in each relative coordinate gives the Jacobian bound `2CI0=CI`. `[]`

This is the direction needed to place the chart polydisc inside the intrinsic Cartesian induction
tube. Its widths are all `d`-free after division by `d` in `tau` and by `delta0` in `theta`.

## 5. JI: the inner Poincare chart, with no J1 join

The functions are defined directly by

    a=-1/(2 eps), eps=|u|^2/2-|q|^-1, s=q x u, k=s/|s|,
    b=u x s-q/|q|,  b=kappa i+eta g,
    lambda=F-kappa sin F+eta cos F,

where `(i,g)` is the h41 basis of the inner plane. These are exactly the h41 definitions, not an
identification with a different chart. On `K`, `a>=7/10`, `|b|<=3/10`, and the real-set leaf's
proved radius bound gives `|q|>=49/100`. Also `|s|^2=a(1-|b|^2)>=637/1000`. Thus `a,b,kappa,eta`
and `k` are analytic on a fixed complex tube with explicit denominator margins.

The fixed-point iteration `F_(j+1)=lambda+kappa sin F_j-eta cos F_j` is a uniform contraction on a
small complex tube because `|kappa cos F+eta sin F| <= |b|+O(sigma) < 1`. Its uniform limit is
holomorphic and solves the displayed equation. Cauchy gives every fixed Cartesian partial bound.
All these constants are absolute; `d` never enters. This proves JI, including the circular case
`b=0`, without using an apse direction.

## 6. JC: exact contract conversion and its `p`-weights

The dictionaries are

    t=tau=-rho B/p^2,  c=k.m,
    A=e ehat=e(cos phi f+sin phi g),
    theta_contract=theta_chart+phi,
    C=(|L|^2-1-rho^2H^2)/(2rho H),  v=(C-sigma p)/p^2.

Indeed `N=cos theta_contract f+sin theta_contract g` and
`nhat=-sin phi f+cos phi g`, so the two angle formulas are identical. The inner triple is JI.

With `Lambda=pH`, the exact scalar relation is

    v = [rho(k0-Lambda^2)-p^2/rho-2 sigma Lambda p^2]/(2 Lambda p^3).

At fixed `p,L`, `dC/dH<=-rho/2`, so

    dv/dLambda = p^-3 dC/dH,  |dv/dLambda| >= rho/(2p^3).

Thus the earlier informal statement that the whole forward Jacobian is `p`-free would be false.
It is nevertheless `d`-free. For the direction actually used for chart polydisc inclusion,

    Lambda=pH(C),  C=sigma p+p^2v,
    dLambda/dv = p^3 (dC/dH)^-1,  |dLambda/dv| <= 2p^3/rho.

Every other entry is one of `tau`, an inner element, or a frame angle. Consequently JC is analytic
with no `d` in either Jacobian; the inverse direction used by S4a is also uniformly small in `p`.
A contract polydisc therefore embeds in the chart polydisc of section 4 without an extra `p^-27`.

## 7. JR: rotation descent, proved from the scheme

The averaging and primitive operations in H1 are integrals along the inner Kepler circle action.
That action is the Cartesian Kepler flow and commutes with every simultaneous spatial rotation.
The interaction, inner and outer Kepler energies are rotation invariant. Averaging and the periodic
primitive preserve invariance; the canonical bracket of two invariant functions is invariant; and
composition with a rotation-equivariant map preserves it. Induction on the H21 formulas therefore
gives invariance of every `G_s,M_s,Z_s`, not merely a reading of h21.

For completeness, if `X` is holomorphic and `X(Rz)=R X(z)` for a linear rotation `R`, Picard
iteration on a small polydisc constructs a local flow holomorphic in the initial point. Both
`R phi_t(R^-1z)` and `phi_t(z)` solve the same initial-value problem, so uniqueness makes the flow
equivariant. The same Picard argument on a real subspace proves reality for a real field. Hence
H1's time-one maps and their composites are rotation-equivariant and real.

An invariant Hamiltonian has an equivariant Hamiltonian field. It is tangent to the level sets of
`L` and descends to the quotient by rotation about `L`. On `l>0`, h41's slice `{g=g0}` meets each
such orbit once. To write the induced field on the slice, let `n_L=L/|L|` and `h_g=n_L x g`.
Restoring the slice after an infinitesimal step adds a rotation of rate

    alpha_dot = -h_g . dg/dt,

since `h_g.(n_L x g)=1`. This is a tame frame factor times the same tidal terms as the frame rows,
which is exactly the `CH_rates` shape. No unproved slice-correction formula is imported. JR follows,
conditionally only on H1.

## 8. Consequence for S4a and remaining obligations

The intrinsic normal form does not use (F). It is constructed on the anisotropic Cartesian tube of
H1. Direction (I) then places the nearly parabolic chart polydisc inside that tube. JI, JC and JR
supply respectively the inner chart, the contract conversion and the reduced slice field.

After the sup bounds of H1 are transferred, Cauchy on radii `sigma'd/2` in `tau` and
`sigma'delta0/2` in `theta`, with `delta0>=c1d`, costs at most `d^-1` per derivative. Nine such
derivatives give the stated `d^-9`. Section 6 shows that the contract polydisc inclusion uses the
small `dLambda/dv` direction, so JC adds no hidden `p` power. The remaining `d^-9` S4a theorem is
therefore exactly as conditional as H1 and the weighted Cartesian row estimates, not on a global
nearly parabolic chart.

**Still open.** H1, including D1 to D4 and the nested saturated-tube repair, is not closed here.
This leaf has not had its required independent second-agent check. No strict closure is claimed.
The program checks the scalar identities and the constant arithmetic in exact rationals and lists
only H1 as a named `sorry`.

## 9. Checks

    uv run totum three_bodies/leaves/h4-k1-data-cart-arc-chart.totum.py
    uv run totum --sorries three_bodies/leaves/h4-k1-data-cart-arc-chart.totum.py
    uv run ruff check three_bodies/leaves/h4-k1-data-cart-arc-chart.totum.py
    uv run ruff format --check three_bodies/leaves/h4-k1-data-cart-arc-chart.totum.py

Exact outputs are reported in the structured result. Full-repo checks belong to the final judge.
No other file was edited and no commit was made.
