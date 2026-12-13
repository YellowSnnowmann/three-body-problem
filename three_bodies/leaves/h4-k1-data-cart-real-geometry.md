# h4 K1: intrinsic Cartesian real geometry

Lemma `h4-k1-data-cart-real-geometry`, kind computation. It supplies the real geometry for
G1/G2, H21's tube N0, and the arc-only input to S4a. Program:
[h4-k1-data-cart-real-geometry.chem.py](h4-k1-data-cart-real-geometry.chem.py).

**Status: proved by the complete hand proof below. Strict closure is not claimed:** a second agent
has not yet checked the whole argument. There are no named sorries, no read-only joins, and no open
reductions in this leaf. The program contains no `sorry`.

**Read-only joins: none.** Definitions and hypotheses are stated explicitly in section 1. Every
fact used from them is proved below, including the exact-arc estimates and the arc margin that the
previous version only quoted. The normal form on the Cartesian tube is an input to consequence (e),
not something this geometry lemma claims to construct.

## Sources and provenance

* [Note 95](../notes/95-b-forced-pair.md), sections 1 and 2, **read**. Source of the Jacobi
  variables and outer Kepler formulas. Those formulas are rederived in section 2.
* [h41-section-chart-uniform](h41-section-chart-uniform.md), **read in full**. Its section 3 is the
  model for the self-contained arc proof in sections 2 to 4. Its unrelated S4a/S6c gaps are not used.
  Its prose has a factor-of-two slip in the drift of `a,b,c`: the correct bound is
  `64 pi M p^3/sqrt(K)`, not `32 pi M p^3/sqrt(K)`. Section 4 uses the larger bound.
* [r2-g2-normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md), **read in
  full**. Source of the box `K` and of N0. Its Lemma A is reproved with explicit arithmetic in
  section 6, rather than assumed.
* [r3-k1-data-real-set-constants](r3-k1-data-real-set-constants.md) and
  [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md), **read in
  full**. Provenance of the real bounds and the anisotropic widths. The needed bounds and tube
  properties are proved directly here.
* [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md), sections 0 to 3,
  **read**. Used only to check the clock convention.
* [r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md), sections 1 to 4, **read**.
  Its counterexamples concern a global nearly parabolic chart. No such chart is used here.
* [H-ROUND3.md](H-ROUND3.md), k1 section, **read**. It records why the chart route is not a proof of
  the Cartesian geometry. No external paper is used. No float run is used.

Triangle and Cauchy-Schwarz, vector triple products, the mean-value inequality, and continuation of
an ODE are used below with the nontrivial calculations written out. They are not citations or joins.

## 1. Exact statement and standing hypotheses

Fix positive mass parameters, with `alpha+beta=1`, `nu=alpha beta`, `K=1+gamma`, and
`rho=gamma/(nu K)`. Write `k0` for `K` when confusion with the set `K` is possible. Let
`0<d<=1`, `24d<=rho K`, and `p>0`. The family parameter is defined by

    |L| = rho sqrt(K)/p,        L = s + rho h,
    s = q x u,  h = Y x V,  H = |h|,  Y' = p^2 Y,  V' = V/p.

Thus `Lambda := |Y' x V'| = pH`. Inner and outer Kepler elements are

    r = |q|,  R = |Y|,  N = Y/R,
    b = u x s - q/r,  1/a = 2/r - |u|^2,
    A = V x h/K - N,  B = |V|^2/2 - K/R,
    tau = -rho B/p^2 = rho (K/|Y'| - |V'|^2/2),
    k = s/|s|,  m = h/H = Y' x V'/Lambda,  c = k.m.

At a section point assume the original H0 data

    a0 in [9/10,11/10],  |b0| <= 1/10,  |c0| <= 1/4,
    tau0 in [d,6d].

Put

    C_Omega = 6912 (gamma + K nu/sqrt(K))/sqrt(K),
    C_B = 884736 pi gamma,
    M_arc = max(3456 gamma/25, 492 gamma/5, 24 sqrt(3) gamma + 72 nu sqrt(K)).

Choose `p` so small that

    p <= 1/5,  p <= 5 rho sqrt(K)/11,
    C_Omega p^3 < 1/2,  2 C_B p^4 < d,
    640 pi M_arc p^3 < sqrt(K).                                      (S)

These are the usual fixed-`d` smallness conditions; no uniformity in `d` of `p0` is asserted.
The exact arc is the solution from that section point to its first return `theta=2 pi`, in the clock
`d chi/dt = H/R^2`. Sections 2 to 4 prove that it exists and satisfies the estimates used below.

Define the real box

    K = {(q,u,Y',V') : a in [7/10,13/10], |b| <= 3/10, |c| <= 3/4,
                       |Y'| >= 1/16, tau in [d/4,8d]}.

Here `a,b,c` must be defined; in particular points of this chart-defined `K` have `Lambda>0`.
The claims are:

* **(a)** `K` is nonempty, and the whole exact arc lies in its interior with an explicit real margin
  `delta_A = min(1/200,c_1 d)`, where `c_1` depends only on the masses.
* **(b)** On the exact arc,

      sqrt(K)/2 <= Lambda <= 3 sqrt(K)/2.

  Both endpoints are mass-only. The band is not claimed on radial points or on all complex tube
  points.
* **(c)** For mass-only `a_q,a_u,c_m>0` and `0<sigma<=1/24`, define `T^C_sigma` as the union over
  real centres `(q_r,u_r,y,v) in K` of the coordinate polydiscs

      |q_i-q_ri| <= sigma a_q,       |u_i-u_ri| <= sigma a_u,
      |Y'_i-y_i| <= sigma |y|,       |V'_i-v_i| <= sigma c_m |y|^(-1/2).

  This is an intrinsic Cartesian tube. It needs no `Lambda`, eccentricity frame, `tau` chart, or
  `theta` chart.
* **(d)** With

      c_* = min(sigma a_q, sigma a_u, sigma/16,
                sigma c_m/(2 sqrt(rho K))),

  the isotropic Hermitian tube satisfies `U_(c_* sqrt(d))(K) subset T^C_sigma`. The constant `c_*`
  is mass-only once the d-free tube widths are fixed.
* **(e)** A holomorphic normal form on `T^C_sigma`, real on real points, restricts to
  `U_(c_* sqrt(d))(K)`. Hence N0 holds with exponent `s=1/2`, and also with `s=1` because
  `d<=sqrt(d)` for `d<=1`.

## 2. Kepler identities and bounds on the enlarged arc set

For the inner orbit put `e=|b|`. Since `s` is perpendicular to `q,u`,

    |b|^2 = |u|^2 |s|^2 - 2|s|^2/r + 1 = 1 - |s|^2/a.

Thus `|s|^2=a(1-e^2)`. If `mu := r^2|u|^2-|s|^2=(q.u)^2`, direct expansion gives

    a^2 e^2 - (r-a)^2 = a mu >= 0.

Consequently `a(1-e)<=r<=a(1+e)`. On the enlarged set

    a in [4/5,6/5],  |b| <= 1/5,  |c| <= 1/2,  B<0,          (H1)

this yields

    1/2 <= r <= 3/2,  |u|^2 = 2/r-1/a <= 4,
    3/4 <= |s|^2 <= 6/5,  |s| <= 11/10.

For the outer orbit, `(V x h).Y=H^2`, so `A.N=H^2/(KR)-1`, which is exactly

    1/R = K(1+A.N)/H^2.                                             (1)

Also `V` is perpendicular to `h`, hence `|V x h|^2=|V|^2H^2`. Expanding
`|V x h/K|^2=|A+N|^2` and substituting (1) gives

    B = K^2(|A|^2-1)/(2H^2).                                        (2)

On (H1), `B<0` implies `|A|<1`. The family definition and the triangle inequality give

    rho H = |L-s| >= rho sqrt(K)/p - |s| >= rho sqrt(K)/(2p),

where the last inequality uses `|s|<=11/10` and `p<=5 rho sqrt(K)/11`. Therefore

    H >= sqrt(K)/(2p),  1/R <= 2K/H^2 <= 8p^2,
    1/(RH) <= 16p^3/sqrt(K),  R >= 1/(8p^2) >= 3 >= 2r.             (3)

From (1), (2), and `1-|A|=(1-|A|^2)/(1+|A|)`,

    1/R >= K(1-|A|)/H^2 = -2B/(K(1+|A|)) >= -B/K,

so on the arc, where section 4 proves `-rho B>=dp^2/2`,

    R <= K/(-B) <= 2 rho K/(dp^2),  |Y'|=p^2R <= 2 rho K/d.         (4)

Finally `B<0` and (3) give

    |V|^2/2 <= K/R <= 8Kp^2,  |V| <= 4 sqrt(K)p,
    |V'| <= 4 sqrt(K),  |Y'| >= 1/8.                                (5)

## 3. Exact force and clock estimates

Write `G(x)=x/|x|^3`. The two third-body relative positions are
`r3-r1=Y+beta q` and `r3-r2=Y-alpha q`. Subtracting the two inner-body equations gives `q''`;
subtracting the inner-pair barycentre acceleration from `r3''` gives `Y''`. Thus Newton's equations
in Jacobi variables are

    q'' = -q/r^3 + gamma P,
    P = G(Y-alpha q)-G(Y+beta q),
    Y'' = -K[alpha G(Y+beta q)+beta G(Y-alpha q)].

Differentiation gives

    s' = gamma q x P,  rho h' = -s',  epsilon' = gamma u.P,
    rho B' = V.[lambda(G(Y)-alpha G(Y+beta q)-beta G(Y-alpha q))],
    epsilon = |u|^2/2-1/r.

These formulas follow directly from the definitions. For example, the Kepler terms in `B'` cancel,
and `rho K=lambda` gives the displayed outer line. In particular `L'=0`. The formula for `B'` is also
`rho B'=V.dPsi/dY` with the potential of note 95; no averaged or normal-form equation enters.

For a unit vector `e`, `DG(x)v=(v-3(e.v)e)/|x|^3`, whose norm is at most `2|v|/|x|^3`.
The segment between `Y-alpha q` and `Y+beta q` has length `r` and stays at distance at least `R-r`
from zero. Since `R>=2r`,

    |P| <= 2r/(R-r)^3 <= 16r/R^3,
    |s'| <= 16 gamma r^2/R^3,  |h'| <= 16K nu r^2/R^3.              (6)

The third derivative tensor of `1/|x|` has norm at most `24/|x|^4`: its two kinds of term contribute
at most `15` and `9`. Taylor's formula to second order, with the first-order terms cancelling by
`alpha beta-beta alpha=0`, gives

    |dPsi/dY| <= 12 gamma r^2/(R-r)^4 <= 192 gamma r^2/R^4.          (7)

For the clock, let `(f,g,m)` be the orthonormal frame used for the section angle `theta`. From
`N'=V/R-Y(Y.V)/R^3` and `(Y x V) x Y=VR-Y(V.Y)`, we get `N'=(h x N)/R^2`, hence

    dtheta/dt = H/R^2 - g.df/dt,
    dtheta/dchi = 1-Omega,  Omega=(R^2/H)g.df/dt.

On (H1), `l=sqrt(1-c^2)>=sqrt(3)/2`. Explicitly,

    f'=(k'-c'm-cm')/l+(k-cm)cc'/l^3,
    |f'| <= (|k'|+|c'|+|c||m'|)/l+|c||c'|/l^2
          <= 6(|k'|+|m'|),

where `|c'|<=|k'|+|m'|`, `|c|<=1/2`, and `1/l<=2` were used. Using
`|k'|<=|s'|/|s|`, `|m'|<=|h'|/H`, and (6),

    |Omega| <= 96r^2 (gamma/|s| + K nu/H)/(RH).

Now `|s|>=1/2` (a deliberately loose bound), `1/H<=2p/sqrt(K)`, `p<=1`, and (3) imply

    |Omega| <= 6912(gamma+K nu/sqrt(K))p^3/sqrt(K)
             = C_Omega p^3 < 1/2.                                   (8)

Thus `theta` is strictly increasing in `chi` and `chi_1<=4 pi` at the first return.

## 4. Continuation proves every arc estimate

While (H1) holds, the preceding section gives rates of the form `M/R^3` for `a,b,c`. Explicitly,
from `a'=2a^2 epsilon'`, from `b'=gamma P x s+u x s'`, and from `c'=k'.m+k.m'`,

    |a'| <= (3456 gamma/25)/R^3,
    |b'| <= (492 gamma/5)/R^3,
    |c'| <= (24 sqrt(3) gamma+72 nu sqrt(K))/R^3.

The last line also uses `1/H<=2p/sqrt(K)` and `p<=1`. Hence `M_arc` serves all three rates. Since
`dt=(R^2/H)d chi`, (3) and `chi_1<=4 pi` give

    |X(chi)-X(0)| <= M_arc integral d chi/(RH)
                  <= 64 pi M_arc p^3/sqrt(K) < 1/10,                (9)

for `X=a,b,c`, by (S). This is the correct `64 pi`, not the `32 pi` in the older prose.

Similarly, by (5), (7), and `chi_1<=4 pi`,

    rho|B(chi)-B(0)|
      <= integral |V| |dPsi/dY| (R^2/H) d chi
      <= 4 pi (4 sqrt(K)p)(192 gamma (3/2)^2)(128 p^5/sqrt(K))
      = C_B p^6.                                                    (10)

The condition `2C_Bp^4<d` therefore gives

    -rho B >= dp^2-C_Bp^6 > dp^2/2,
    d/2 < tau < 13d/2.                                               (11)

Now run the standard continuation argument. The initial point lies strictly inside (H1). On any
maximal interval on which (H1) holds and `theta<2 pi`, (9) keeps `a,b,c` strictly inside their H1
bounds and (10) keeps `B<0`. There is no collision or velocity blow-up, by section 2. Also (4) and
`H>=sqrt(K)/(2p)` bound `d chi/dt=H/R^2` below by a positive constant. Thus the solution continues,
`chi` advances, and (8) forces a first transverse root `theta=2 pi` with `chi_1<=4 pi`. The H1 bounds
and (3) to (5), (11) hold on the whole arc.

In summary, the exact arc satisfies

    a in [4/5,6/5], |b|<=1/5, |c|<=1/2,
    1/2<=r<=3/2, |u|<=2, sqrt(3)/2<=|s|<=11/10,
    |Y'|>=1/8, |V'|<=4 sqrt(K), |Y'|<=2 rho K/d,
    tau in [d/2,13d/2],  1/(RH)<=16p^3/sqrt(K).                     (A)

No fact about a normal form was used.

## 5. Nonemptiness and the mass-only Lambda band

**Nonemptiness.** Take `q=(1,0,0)`, `u=(0,1,0)`. Then `r=1`, `s=(0,0,1)`, `b=0`, and `a=1`.
Take `Y'=(1,0,0)` and `V'=(0,0,w)`, where

    w^2/2 = K-d/(2rho).

The right side is positive because `24d<=rho K`. Then `|Y'|=1`, `tau=d/2`, and `Y' x V'=(0,-w,0)`,
so `m=(0,-1,0)` and `c=0`. All five clauses of `K` hold.

**Lambda band.** On the arc, `rho H=|L-s|` and the two-sided triangle inequality give

    sqrt(K)-p|s|/rho <= pH=Lambda <= sqrt(K)+p|s|/rho.

Using `|s|<=11/10` and `p<=5 rho sqrt(K)/11`,

    p|s|/rho <= (5 rho sqrt(K)/11)(11/10)/rho = sqrt(K)/2.

Therefore `sqrt(K)/2<=Lambda<=3sqrt(K)/2`. Both bounds come from the family angular momentum.
The separate arc product `|Y'||V'|<=8rho K^(3/2)/d` is d-dependent and cannot by itself supply the
mass-only upper bound. This distinction is essential and nothing has been replaced by that weaker
product estimate.

## 6. The exact arc has an explicit real margin in K

Let `x=(q,u,y,v)` be an arc point and `x'=(q',u',y',v')` real, with Euclidean `|x'-x|<=delta`.
Each block displacement is at most `delta`. Put

    M_tau = 70K+4 sqrt(K)+1,
    M_c = 2rho K+4 sqrt(K)+2,
    delta_A = min(1/200,
                  d/(4rho M_tau),
                  d sqrt(K)/(64 M_c)).

Assume `delta<=delta_A`. All estimates below are uniform in the arc point.

**The `a` clause.** Since `r>=1/2`, `r'>=1/2-delta>=99/200`, and `|u|<=2`,

    |Delta(1/a)| <= 2delta/(rr') + delta(2|u|+delta)
                 <= (800/99+801/200)delta.

At `delta<=1/200` this is at most `0.06043<5/78`. On the arc `1/a` lies in `[5/6,5/4]`; the lower
margin to `10/13` is `5/78`, and the upper margin to `10/7` is `5/28`. Hence
`1/a' in [10/13,10/7]`, equivalently `a' in [7/10,13/10]`.

**The `b` clause.** First

    |Delta s| <= (|u|+r+delta)delta <= 18delta/5,
    |Delta(u x s)| <= delta|s'|+|u||Delta s|
                    <= 83delta/10+18delta^2/5.

For any nonzero real `w,w'`, the unit-vector estimate is

    |w'/|w'|-w/|w|| <= 2|w'-w|/|w|,

as one sees by comparing `w'/|w'|-w'/|w|` and `w'/|w|-w/|w|`. Thus
`|Delta(q/r)|<=2delta/r<=4delta`, and

    |Delta b| <= 123delta/10+18delta^2/5 <= 0.0616.

So `|b'|<=1/5+0.0616<3/10`.

**The `Y'` clause.** `|y'|>=1/8-delta>=3/25>1/16`.

**The `tau` clause.** The reciprocal bound above gives
`|Delta(K/|y|)|<=70K delta`. Also

    |Delta(|V'|^2/2)| <= delta(|v|+delta/2) <= (4 sqrt(K)+1)delta.

Hence `|Delta tau|<=rho M_tau delta<=d/4`. Since the arc has `tau in [d/2,13d/2]`, the new value lies
in `[d/4,8d]`.

**The `c` clause.** With `W=y x v`, `|W|=Lambda>=sqrt(K)/2` and

    |Delta W| <= delta(|y|+|v|+delta)
              <= delta(2rho K+4 sqrt(K)+2)/d =: N <= sqrt(K)/64.

Here `delta<=2/d` because `delta<=1/200` and `d<=1`. In particular `W'` is nonzero. Splitting the
unit-vector difference at `w'/|w|` now gives

    |w'/|w'|-w/|w|| <= |w'-w|/|w'|+||w'|-|w||/|w'|
                     <= 2N/(|W|-N).

For `(w,w')=(W,W')` this gives

    |Delta m| <= 2N/(|W|-N) <= 1/8.

The earlier weak unit-vector estimate, applied to `(s,s')`, gives
`|Delta k|<=2|Delta s|/|s|<=9delta`. Therefore

    |Delta c| <= |Delta k|+|Delta m| <= 9/200+1/8 < 1/4,

and `|c'|<=1/2+|Delta c|<3/4`.

All five clauses hold strictly. Thus the closed real `delta_A`-neighbourhood of every arc point is
in the interior of `K`, and `delta_A=min(1/200,c_1d)` with the displayed mass-only `c_1`.

## 7. Cartesian tube containment

The widths are positive because `|y|>=1/16` on `K`. Let `rho_0=c_*sqrt(d)` and take
`z=(q,u,Y',V')` in `U_rho_0(K)`. Choose a real centre `(q_r,u_r,y,v) in K` whose Hermitian distance
to `z` is at most `rho_0`. Each coordinate displacement is then at most `rho_0`.

* Inner directions: `rho_0<=c_*<=min(sigma a_q,sigma a_u)` because `d<=1`.
* The `Y'` direction: `rho_0<=c_*<=sigma/16<=sigma|y|`.
* For the `V'` direction, the definition of `tau` and `tau>=d/4` give

      K/|y| = tau/rho+|v|^2/2 >= d/(4rho),
      |y| <= 4rho K/d.

  Therefore

      sigma c_m |y|^(-1/2)
        >= sigma c_m sqrt(d/(4rho K))
        = [sigma c_m/(2sqrt(rho K))]sqrt(d)
        >= c_*sqrt(d)=rho_0.

So every coordinate lies in the polydisc about the same centre, proving (d). No estimate of `c`, an
outer eccentricity, or an angle is used. Radial or other chart-singular points that may occur in the
complex Cartesian tube cause no problem for this containment.

For (e), holomorphy restricts to any subset. Since `sigma_0d<=c_*sqrt(d)` whenever
`sigma_0<=c_*` and `d<=1`, the same normal form is defined on `U_(sigma_0d)(K)`. This gives N0 with
`s=1/2` and with `s=1`. It does not prove the normal form's existence, its remainder bounds, or S4a;
those remain separate parent obligations.

## 8. Checks and scope

Run

    uv run chemlean three_bodies/leaves/h4-k1-data-cart-real-geometry.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-cart-real-geometry.chem.py

Both commands print

    h4-k1-data-cart-real-geometry: exact checks pass; no sorry.
    Arc drift factor: 64 pi; Lambda band and Cartesian margin are mass-only.
    three_bodies/leaves/h4-k1-data-cart-real-geometry.chem.py: ok (9 theorems; resting 3 on assumptions)

The `--sorries` command lists no item. The three assumption counts are the universally quantified
statements with explicit `given` hypotheses, not sorries. The program checks the exact vector
example, the scalar band arithmetic, the corrected `64 pi` factor, all numerical margin bounds, the
four containment inequalities, and `d<=sqrt(d)` for `0<d<=1`. Exact rationals are used; there are no
floats and no sorries. The full analytic argument is the hand proof above, not a finite grid test.

Strict closure still requires an independent second-agent review. The analytic normal form on
`T^C_sigma`, the induction inputs, and the arc-only S4a transfer are outside this lemma and remain
open in their own leaves.
