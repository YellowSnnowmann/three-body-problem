# h4-herman-density: the one-signed density on the whole Herman strip

**Status: reduced to one explicit analytic estimate; not strictly closed.**
The change to the normal-form chart and the sign argument are proved below.
The present normal-form data R1--R3 do not determine the restricted symplectic
density: they do not bound the longitude tangent of the section shell. Thus this
is not a proof of the physical density claim, and it is not a counterexample to it.

`strict_closed: false`

## Sources actually read, and joins by reading

Read in this worktree: the corrected
[h4-herman-source-audit](h4-herman-source-audit.md), its
[review](h4-herman-source-audit.review.md) and
[recheck](h4-herman-source-audit.recheck.md); note 184 sections 3--5;
[h42-exact-reduced-return](h42-exact-reduced-return.md);
[h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md);
[h43-herman-normal-form](h43-herman-normal-form.md);
[h42-area-density-and-crossing](h42-area-density-and-crossing.md); and
[r2-g4-density-one-sign](r2-g4-density-one-sign.md). Note 183 sections 1 and 2
was also read for the averaged chart. The later leaf
[h4-k2-graph-invariant-density](h4-k2-graph-invariant-density.md) was read; it
identifies the same unresolved section and graph estimates in a stronger,
`d`-uniform setting. Nothing here assumes that stronger setting.

No external paper is used. Herman's theorem and exactness E-one are not used
here. The following geometric data are read joins, not independently derived:
the averaged map is symplectic; the reduced section and invariant surface are as
in notes 183--184; and a split Darboux chart exists about the section. The chart,
inverse-function, and graph estimates R1--R3 are quoted from the normal-form
leaf, not rechecked. No pending chemlean feature is a dependency; no chemlean
program is needed for the scalar formulas below.

## 1. Objects, coordinates, and domain

Fix `d>0` and then take `p>0` small, with every threshold allowed to depend on
`d`. On the working band `2d<=t<=5d`, let `S` be the averaged reduced return
section and let

    alpha' = u'.dq' + rho V'.dY',       Omega' = d alpha'.

Let `M={z=h(lambda,t)}` be the invariant two-dimensional surface, with inclusion
`i_M:M -> S`. The primitive in hypothesis D is precisely

    alpha_1 = i_M^* alpha',             d alpha_1 = i_M^* Omega'.

Exactness E-one concerns periods of `alpha_1`; it neither states nor implies a
pointwise bound on `d alpha_1`.

Write `l=2 pi lambda`, `I=1+p^2 t`, and use a split Darboux chart in which

    Omega' = dI ^ dl + Omega_w,

on a neighbourhood of the section, with `w` denoting the ten complementary
canonical coordinates. The section is a graph `w=W(lambda,t,z)`, so its
embedding on `M` is

    i_M(lambda,t) = (1+p^2 t, 2 pi lambda,
                     widetilde w(lambda,t)),
    widetilde w(lambda,t) = W(lambda,t,h(lambda,t)).                (1)

The graph and chart joins give the following on the working band:

* `h` is `C^5` and `W` is smooth enough that `i_M` is at least `C^3`;
* `calW=p^3 omega~=a(t)+b(lambda,t)` is the scaled longitude increment of the
  normal-form leaf (and is distinct from the section embedding `W` above);
* `r=omega~-n-gamma_0=calW/p^3-n-gamma_0`, where
  `gamma_0=(sqrt(5)-1)/2` and the integer `n` is chosen as in the normal form;
* `T(lambda,r)` is the inverse at fixed `lambda`, so `t=T(lambda,r)`, and the
  closed strip `|r|<=2` lies in `3d<t<4d`.

Consequently the target domain is the entire open cylinder

    U = (R/Z) x (-0.51,0.51),

not a neighbourhood selected after Herman's output graph is known.

For the twist, put

    m_d = (3/2) K (rho/2)^(3/2) (5d)^(-5/2) > 0,
    M_d = (3/2) K (rho/2)^(3/2) (2d)^(-5/2).

The normal-form smallness hypothesis is

    |calW_t(lambda,t)-Omega_0'(t)| <= m_d/4                    (Ntw)

throughout the working band, where
`Omega_0(t)=K(rho/(2t))^(3/2)`. The normal-form leaf obtains (Ntw) from R1--R3
for sufficiently small `p`. In particular,

    -M_d-m_d/4 <= calW_t <= -3m_d/4 < 0.                         (2)

## 2. Exact density formula

Define the complementary tangent components

    v_t = d_t widetilde w = d_t W + D_z W.d_t h,
    v_lambda = d_lambda widetilde w
             = d_lambda W + D_z W.d_lambda h.                  (3)

The tangent vectors of (1), in the `(I,l,w)` splitting, are

    E_t = (p^2,0,v_t),          E_lambda = (0,2 pi,v_lambda).

Bilinearity and antisymmetry therefore give the exact identity

    Omega'(E_t,E_lambda) = 2 pi p^2 + Q(lambda,t),
    Q := Omega_w(v_t,v_lambda).                                (4)

There is only one `Q` term: `v_t` and `v_lambda` already contain the section
shell as well as the graph correction. Thus, as forms on `M`,

    d alpha_1 = (2 pi p^2+Q) dt ^ dlambda.                       (5)

At fixed `lambda`, (2) and `r_t=calW_t/p^3` give

    T_r = p^3/calW_t,      dt = T_lambda dlambda + T_r dr.

Substitution into (5), with all functions composed with `t=T(lambda,r)`, yields

    d alpha_1 = a dlambda ^ dr,
    a(lambda,r) = -T_r(2 pi p^2+Q)
                = 2 pi p^5/(-calW_t) + p^3 Q/(-calW_t),               (6)

where `Q` and `calW_t` are evaluated at `(lambda,T(lambda,r))`.

**Regularity.** Under the stated `C^3` embedding and `C^5` chart joins, `Q` and
`T_r` are at least `C^1`, so `a` is `C^1` on all of `|r|<=2`. No derivative
smallness of `Q` is needed for D.

## 3. The precise sufficient estimate and the proof of D

The missing analytic input is exactly the following strip estimate.

> **D-pairing.** With `Q` defined by (3)--(4), there is `epsilon<1` such that
>
>     |Q(lambda,T(lambda,r))| <= 2 pi epsilon p^2
>     for every lambda in R/Z and every |r|<=0.51.                 (Dpair)

A convenient sufficient choice is `epsilon=1/2`, but any fixed `epsilon<1`
works. The estimate is uniform on the whole strip, not merely near an unknown
output graph.

**Conditional proposition.** Assume the geometric and chart joins of section 1,
(Ntw), and (Dpair). Then on `U` the coefficient `a` in (6) is `C^1` and strictly
positive. In fact, by (2),

    a >= 2 pi p^2(1-epsilon) p^3/(M_d+m_d/4) > 0.                (7)

If (Dpair) is also assumed on `|r|<=2`, the same calculation gives positivity there. If only one sign,
rather than the sign selected by the orientation of the Darboux chart, is
wanted, (7) supplies it without assuming it in advance. This proves hypothesis D
of the corrected audit on the required full strip. QED

A directly equivalent formulation of (Dpair), without splitting the two terms
in (3), is

    |Omega_w(d_t(W o h),d_lambda(W o h))| < 2 pi p^2.             (8)

No bound on the normal-form error `phi`, no Herman smallness threshold, and no
`C^1` smallness of the density enters (Dpair).

## 4. Why the current normal-form data do not supply (Dpair)

R1--R3 control the return map, `h-z_*`, and hence the term `D_z W.d_lambda h`
when the fixed chart derivatives of `W` are bounded. They do **not** bound the
other term `d_lambda W` in (3). That term describes how the ambient reduced
section shell tilts with the inner longitude. The graph normal form is a
statement on `M`, whereas the pairing (4) also differentiates the embedding of
the section transverse to `M`. Thus R1--R3 plus (Ntw) are insufficient data for
(6) to have a known sign.

The old area-density leaf supplies (Dpair) only after adding its J1, J2, J4 and
J7 section-chart estimates and choosing its averaging and graph orders large.
Those are precisely additional analytic joins, not consequences of the current
normal-form leaf. In particular, the phrase "the graph error costs `o(p^2)`" in
note 184 section 4 omits the independent shell pairing
`Omega_w(d_t W,d_lambda W)`.

For a sufficient separated estimate, let `c_0>=0` and constants `A,B` satisfy,
on the `T`-preimage of `|r|<=0.51`,

    ||D_z W|| <= A p^(-c_0),          ||d_t widetilde w|| <= B p^(-c_0),
    ||d_lambda W|| + A p^(-c_0)||d_lambda h||
        <= C p^(2+c_0+q),                                             (9)

for some `q>0`, with `A,B,C,c_0,q` independent of `p` at fixed `d`. Constant
coefficients in the Darboux complement then make
`|Q|<=C'p^(2+q)`, which implies (Dpair) for small `p`. This is only a sufficient
route: (8), not both factors in (9), is the sharp quantity needed.

A simple model shows why graph smallness alone cannot close the gap. Take
`Omega_w=dw_1^dw_2` and a shell for which
`d_lambda W=(1,0)` and `d_t widetilde w=(0,1)`. Even with `d_lambda h=0`, one
gets `Q=-1`, so `Q/p^2` diverges as `p->0`. This is an abstract Darboux-chart
model, **not** a counterexample to the real Hamiltonian return map. It shows
that a further section-shell estimate is mathematically necessary for this
proof route.

## 5. Exact remaining obligation

Prove (Dpair) for the actual averaged reduced section and its invariant graph,
uniformly for all `(lambda,r)` in the fixed cylinder `|r|<=0.51`. A sufficient asymptotic route is
to prove that the single correction `Q` in the exact formula (6) is `o(p^2)` there; that little-o
statement is stronger than one sign at each fixed `p`.
The required `C^1` regularity already follows from the chart regularity; the
missing content is the **pointwise `C^0` relative bound** on `Q`.

Until that estimate is proved, the corrected audit's D remains open on the full
strip. E-one cannot substitute for it, and R1--R3 alone do not determine it.
No sign has been assumed, no output-dependent neighbourhood has been used, and
no assertion about `d`-uniformity or the finite-traverse comparison is made.
