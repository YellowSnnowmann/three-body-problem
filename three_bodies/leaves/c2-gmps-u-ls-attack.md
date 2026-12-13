# c2: attack on the orbit floor and the upper LS half

**Verdict: DISCHARGED, as a mathematical extraction from GMPS.** Both remaining facts follow from
GMPS. The old `u=0` objection uses only the common *graph* domain and overlooks the flow chart in
Lemma 7.18. The old strip-floor objection overlooks the quantitative lower bound obtained by
running the last global/local factor backwards from a fixed strip time. This is one-agent work,
not independent strict closure. No claim here covers equal inner masses.

Joins made by reading, not checked by a program: the identification of an orbit of `X` with its
finite concatenation of local and global legs; the formulas for the GMPS coordinate changes; and
ordinary finite-time dependence for the Hamiltonian flow. The tube argument below is written out
rather than inferred from the printed endpoint map. No graph bound is called orbit-global.

Source read: Guardia--Martin--Paradela--Seara, *Hyperbolic dynamics and oscillatory motions in the
3 Body Problem*, arXiv:2207.14351v1, local PDF and text under `sources/gmps/`. In particular, read
(16), (20), Lemma 4.1, (30), (51), (55)--(67), Theorem 5.4, Proposition 6.4, Lemmas 7.17--7.18 and
(108)--(115), Lemma 11.1, and Lemma 12.2 with (242)--(253). [GMS16], [BFdlLM07], and [Wig90] are
quoted inside GMPS but were not read; nothing below rests directly on them. No float run is used.

## 1. The two statements

Write `G0 = Theta-L0+eta0*xi0` and `r~=r` for GMPS's scaled outer radius. The first target is

> **Floor.** After a legitimate further shrinking of the free section parameters, there are
> `c>0` and `Theta_U`, depending only on the masses and `L0`, such that every orbit of `X` obeys
> `r(t) >= c Theta^2` for all real `t`.

The second target concerns only `A_k`, the maximum on the **last local passage** ending at the
`k`-th return. It is not the maximum over a whole return; the latter is infinite on the invariant
manifolds. The target is a finite `r_+(n)`, equivalently a uniform positive lower bound on
`h^-_{1,n}` for each fixed `n`.

Throughout, `m0 != m1`. The constants may depend on the two channels and on the fixed compact
center-variable set, but not on an orbit, a return, or a strip index unless `n` is displayed.

## 2. U: the flow chart, not the common graph chart, covers pericentre

### 2.1 The reference channel has the exact floor

The coordinate change (71) has the radial component

    r = G0^2 r_hat_h(u),                         r_hat_h(u) = r0(tau(u)) >= 1/2.       (1)

This formula is also the radial component in the graph parameterization (30). It contains no
`Y,Lambda,alpha,beta` error term. In Lemma 7.17 one changes parameters by
`u=v+g1(v,xi)`, and (114) writes `g1=G0^-1 U`. Lemma 7.18 gives `||U||_{0,0} <= C G0^-3` on
`D^flow_{kappa1,delta1}`. Hence on that chart

    r(v,xi) = G0^2 r_hat_h(v+G0^-1 U(v,xi)) >= G0^2/2.                               (2)

For real `v`, (112) requires

    0 < tan(beta1) v + 1/3-kappa G0^-3,
    0 < -tan(beta2) v + 1/6+delta.

This is an interval containing a fixed neighborhood of `v=0`. Thus (2) covers the closest-approach
region. The singularity of the other components of (71) at `u=0` does not affect its radial
component. The graph charts cover the parts of the same compact channel segment away from this
flow chart, with the same identity (1).

Consequently every reference homoclinic-channel segment used by a global map has
`r >= G0^2/2`. This does **not** yet say anything about a nearby orbit of `X`; that is the next
step.

### 2.2 Put the sections at the parabolic scale

Theorem 5.4 permits every sufficiently small `a`, and all later constructions permit further
shrinking. Choose

    a = a0/Theta,                  delta/a small enough,                               (3)

with `a0` small. Increase `Theta_U` so that `a<=rho` and every later smallness condition holds.
This is compatible with the normal form: its potentially large coefficient is
`A=O(Theta^2)`, while `Theta*a=a0` is small. On a local passage `0<q,p<=a`, and Theorem 5.2 gives
`x=q+p+O2(q,p)`. After (3), the nonlinear factors are uniformly close to one, so there is `C>0`
with `x <= C(q+p) <= 2Ca`. Since `r=2/x^2`, every local leg obeys

    r >= (2 C^2 a^2)^-1 >= c_loc Theta^2,             c_loc=(2 C^2 a0^2)^-1.             (4)

This also explains why a section of fixed radius independent of `Theta` must not be used for the
`Theta^2` formulation without an additional scaling argument.

### 2.3 A uniform tube around each global leg

Fix a channel `i` and a center point `z` in the compact isolating rectangle. Let `gamma_{i,z}` be
the reference channel orbit from `(p,tau,z)=(0,0,z)` on `Sigma2` to `Sigma1`, and let an actual
global leg start at `(p,tau,z)`. It is compared with this reference orbit, not asserted to lie on
an invariant manifold.

Use `t=G0^3 s`, `r=G0^2 rhat`, and `y=G0^-1 yhat`. By (3), the two sections occur at bounded
`rhat`, so the reference flight times between them lie in a fixed interval `0<=s<=S*`, uniformly
in `z` and large `G0`. Transversality of the sections gives the same bound for the actual flight
time after shrinking `delta`.

On any region where `rhat` is bounded above and below by fixed positive constants, the scaled
equations obtained from (20) have the form

    rhat_s = yhat,
    yhat_s = (G/G0)^2 rhat^-3-rhat^-2+O(G0^-4),
    L_s = O(G0^-3),                 (eta*xi)_s = O(G0^-3),                              (5)

where `G=Theta-L+eta*xi`. The inner fast phase enters the radial equation only through the
displayed small perturbation. In particular, no Lipschitz estimate on the fast angle is needed.
The displayed `O` bounds are uniform on the compact channel family; the potential terms use
`W=O(L^4/r^3)` and its corresponding derivatives.

At the initial section, the actual and reference values of `(rhat,yhat,L,eta*xi)` differ by at
most `epsilon`, where `epsilon` can be made arbitrarily small by shrinking `delta/a` and the other
free small parameters. Subtract the actual and reference equations in (5). Gronwall on this slow
subsystem, with the small radial forcing treated as an additive term, gives

    |(rhat,yhat,L,eta*xi)(s)-(rhat,yhat,L,eta*xi)_ref(s)| <= C*epsilon,   0<=s<=S*.    (6)

The estimate is bootstrapped on `rhat>=1/8`: if `C*epsilon<1/8`, (6) shows that this boundary
cannot be reached. Then (2) and (6) yield

    r(s) = G0^2 rhat(s) >= G0^2(1/2-C*epsilon) >= G0^2/4                                (7)

on the whole actual global leg. Since `G0/Theta -> 1` uniformly on the compact center set, (4)
and (7) give `r>=c Theta^2`. A return is a fixed finite composition of these legs ((66)--(67)),
so the minimum over finitely many legs has the same form. Forward and backward time and every
point between returns are covered. The endpoints `u -> +/-infinity` only increase the reference
radius and are handled by the local-leg estimate.

This proves the precise orbit-level J-CA/J-PAR floor. No use is made of a graph estimate outside
its domain.

## 3. LS: a fixed strip has a quantitative positive lower edge

Keep the notation of Lemma 12.2. Its last map is

    Lambda~_{M+1}(tau,z1) = Psi~_{1,2}(Lambda_M(tau,z1)),
    Lambda~_{M+1}=(h~_1,T~_{M+1},Z~).                                                  (8)

Set

    alpha = 3/2-Ca > 0,                    b = 1+Ca.                                    (9)

For fixed `T`, (251) defines `tauhat_{M+1}(T,z1)` by
`T~_{M+1}(tauhat,z1)=T`. The lower bound in (251), namely
`T~_{M+1} >= C tau^(-alpha)`, gives the uniform estimate

    tauhat_{M+1}(T,z1) >= (C/T)^(1/alpha).                                             (10)

Now follow the **last** global/local factor itself. By the global-map formula (62), its entry to
the local passage has

    q_entry = tauhat * nu_1^1(z) * (1+O1(p,tauhat)).                                    (11)

All center values occurring in the fixed `M+1` maps lie in a fixed compact set. Since every
`nu_1^i` is continuous and nonvanishing there, there is `nu_*>0` with `|nu_1^i|>=nu_*`. After
shrinking the small parameters, (10)--(11) give

    q_entry >= (nu_*/2) (C/T)^(1/alpha).                                               (12)

The local exit law (202) is `p_exit >= q_entry^b`. Therefore the output `p`-coordinate of (8)
satisfies

    h~_1(T,z1) >= (nu_*/2)^b (C/T)^(b/alpha) =: c0 T^(-b/alpha),                         (13)

uniformly in `z1`. The final inversion `z1=zhat_{M+1}(T,Z1)` in (253) only reparameterizes the
surface and does not change its `p`-coordinate. Hence (13) is also uniform in `Z1` on the whole
open strip base. No positivity at a boundary of that base is needed.

The lower edge `h^-_{1,n}` is the restriction of this output surface to the fixed time `T=n`
(up to interchanging the labels of the two endpoint restrictions). Thus

    h_n^- := inf_{tau,phi} h^-_{1,n}(tau,phi) >= c0 n^(-b/alpha) > 0.                     (14)

If the endpoint convention includes `n+delta`, replace `n` on the right by `n+delta`; either way
the displayed floor is finite and positive for each fixed `n`.

The already established local-passage upper estimate is

    A_k <= kappa c_+ p_k^(-theta_+),              theta_+>0.                              (15)

For `F^k(x) in H_n`, `p_k>=h_n^-`. Combining (14)--(15) gives the finite, symbol-only majorant

    A_k <= r_+(n) := kappa c_+ c0^(-theta_+) n^(b theta_+/alpha) < infinity.               (16)

With the `n+delta` convention, use `(n+delta)` in (16). This majorant is already increasing. The
lower half is unchanged: `h^+_{1,n}->0` uniformly gives `r_-(n)->infinity`, and taking tail infima
makes `r_-` increasing. Therefore the literal two-sided local-passage LS holds with finite
`r_+(n)`. A whole-return apocentre is still infinite and is not being redefined here.

## 4. Result and checks

* **U/J-CA/J-PAR: DISCHARGED.** The smallest new steps are (2), the section scaling (3), and the
  explicit slow-subsystem tube estimate (5)--(7).
* **Upper LS: DISCHARGED.** The smallest new step is (13), obtained directly from (10)--(12) and
  the local exit law; it yields (16).
* Equal inner masses remain excluded. No bounded-symbol or unbounded-symbol case is dropped.
  The excluded fixed graph neighborhood of `u=0` is respected and bypassed by Lemma 7.18, not
  declared irrelevant.

No `.chem.py` file is added: the new content is the cited ODE/chart extraction and Gronwall, for
which the existing chemlean quantity rules provide no useful assertion. No new rule and no
`float` proof is used.
