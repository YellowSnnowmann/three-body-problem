# Independent review of the GMPS U and upper-LS attack

- **U: SOUND.** The scaled slow-subsystem argument covers every actual global leg, including
  pericentre; it does not reuse the excluded graph neighborhood.
- **Upper LS: SOUND.** The last global/local factor gives a uniform positive lower edge and hence a
  finite increasing local-passage majorant. The strip is indexed by a time interval, so the clean
  formula uses `n+delta` (or an inessential label shift), not just `n`.
- **strict_closed: false.** The exact obligations still have the hand joins declared below, and the
  attack should state the inner-pair consequence of its own estimate and the LS interval indexing
  explicitly. These are not open mathematical reductions.

This is an independent mathematical review, not a delegation. I read the attack, source check,
verdict, `CORE-c2-m1`, and the GMPS PDF/text itself. The load-bearing passages are GMPS pp.15–18,
25–29, 31, 43–44, 69–77, and 87–91. The normal-form proof on pp.69–75 was checked for the proposed
parabolic scaling. [GMS16], [BFdlLM07], and other works cited by GMPS were not read independently;
this review uses GMPS's stated lemmas, not an unseen statement from those works. No float argument
is used.

Joins made by reading, not checked by a program: GMPS's coordinate dictionary; the decomposition of
an orbit of `X` into its local and global legs; ordinary finite-time dependence and Gronwall for the
smooth flow; and the repo's identification of its turn with the last-local-passage maximum. The
last is precisely why this is not strict closure.

## 1. U: attempted refutation and result

### 1.1 The flow chart really covers real pericentre

The old objection confuses the common graph domain with the flow domain. For real `v`, GMPS (112),
p.43, gives

```
-(1/3-kappa G0^-3)/tan(beta1) < v < (1/6+delta)/tan(beta2).
```

This interval contains a fixed neighborhood of zero. Lemma 7.18, p.44, extends the invariant-manifold
parameterization there, with `u=v+G0^-1 U` and `U=O(G0^-3)`. The radial component of (71), p.32,
is exactly

```
r~=G0^2 rhat_h(u),       rhat_h(u)=(tau(u)^2+1)/2 >= 1/2,
```

using Lemma 4.1 (23)–(24), p.17. There is no `Y,Lambda,alpha,beta` term in this component.
Consequently the attack's (1)–(2) are correct on the flow chart. The singularity at `u=0` concerns
the graph form, not the radius or the flow parameterization. Away from this bounded central piece,
the graph parameterization has the same radial identity. Thus no excluded fixed `u`-neighborhood is
silently used.

This proves the floor on each reference channel, not yet on a nearby actual orbit. The attack says
this distinction correctly at lines 61–63.

### 1.2 The free section size is legitimate

Theorem 5.4, p.27, allows every `0<a<=rho` and then every sufficiently small `delta/a`. Choosing
`a=a0/Theta`, with `a0` fixed and small, is therefore allowed after raising the GMPS threshold.
It also makes the section radius in `rhat=r~/G0^2` bounded independently of `Theta`.

The large normal-form coefficient does not obstruct this choice. In (53), p.26, `A=Theta^2/8+O(1)`.
The potentially large terms in (181), p.72, are `A q^3`, `A q^2 p`, and analogous terms. Under
`q=Q/Theta`, `p=P/Theta`, they are `O(Theta^-1)` relative to the leading `(q+p)^3 q` terms. The
straightening transformations in Lemmas 10.1–10.3, pp.70–75, then have a fixed small scaled domain.
So `Theta*a=a0` is the right uniformity condition, not merely a heuristic. Theorem 5.2's relation
`x=q+p+O2(q,p)` and `r~=2/x^2` give the attack's local-leg floor (4), with constants independent of
an orbit and of `Theta` in the chosen regime.

### 1.3 The scaled Gronwall estimate covers the actual global leg

I independently checked the scaling in the attack's (5) directly from GMPS (20), p.16. With
`t=G0^3 s`, `r~=G0^2 rhat`, and `y~=G0^-1 yhat`,

```
rhat_s=yhat,
yhat_s=(G/G0)^2 rhat^-3-rhat^-2+O(G0^-4),
L_s=O(G0^-3),             (eta*xi)_s=O(G0^-3),
G=Theta-L+eta*xi.
```

For example, the physical coupling derivative is `O(r~^-4)`, so its contribution to `yhat_s` is
`G0^4 O(r~^-4)=O(G0^-4)` on the bootstrap region. The fast inner angle occurs only in these small
forcing terms. No Lipschitz estimate in that angle is needed. This answers the main possible
objection to (5).

A global leg is not just a point on an invariant manifold. By GMPS's definition on p.29, it is the
actual flow from `Sigma2` to `Sigma1` through the point near a channel. Compare it with the reference
channel trajectory having the same `z` and `(p,tau)=(0,0)`. Both section radii are bounded in
`rhat`; compactness of the two channels and transversality of the sections give a uniform scaled
flight-time bound `S*`. Smooth dependence at the initial section makes the initial slow-variable
error `epsilon` arbitrarily small after shrinking `delta/a` and the other free parameters.

On `rhat>=1/8`, the right-hand sides are uniformly Lipschitz in `(rhat,yhat,L,eta*xi)`, with the
coupling terms additive. Gronwall therefore gives the attack's (6) up to the first possible exit
from that region or arrival at `Sigma1`. Since the reference radius is at least `1/2`, choosing
`C*epsilon<1/8` makes the supposed first crossing of `rhat=1/8` impossible. The estimate thus lasts
for the whole actual flight, and

```
r~=G0^2 rhat >= G0^2(1/2-C*epsilon) >= G0^2/4.
```

This argument uses no chart estimate outside its domain and no fixed excluded neighborhood around
pericentre. It applies to each of the finitely many global legs in one return, uniformly over all
returns, and equally in forward and backward time. Together with the local-leg estimate it covers
all real time.

**Verdict on the floor: SOUND.** The claimed new step is a proof for actual orbits, not another
citation of a manifold formula.

### 1.4 The exact U obligation also includes the inner pair

The attack's section 1 displays only the outer floor, while `CORE-c2-m1` lines 168–170 also requires
`c1 L0^2<=rho~<=c2 L0^2`. This omission is not a mathematical gap in the supplied estimates, but it
should be made explicit.

On local legs, GMPS's energy relation on p.25 and `q,p<=a` give `L=L0+O(a^2+delta^2)`. On global
legs, the same slow-subsystem estimate (6) gives `L-L_ref` and `eta*xi-(eta*xi)_ref` uniformly small.
In both cases GMPS (11), p.15, and the eccentricity formula on p.16 give

```
L^2(1-e) <= rho~ <= L^2(1+e),
e=L^-1 sqrt((eta*xi)(2L-eta*xi)).
```

The scattering rectangle keeps `eta`, `xi` small, so `e` is uniformly small and `L` is uniformly
close to `L0`. This yields the required positive `c1,c2`. The outer inequality then follows from
the `Theta^2` floor and the fixed mass-conversion constants. Equal inner masses remain excluded by
GMPS Theorems 4.5 and 4.7, pp.22–24; nothing in this review extends U to `m0=m1`.

**Exact remaining step for the note:** append the three-line inner-pair consequence above. There is
no remaining analytic reduction for U.

## 2. Upper LS: independent derivation

### 2.1 Invert the last return-time estimate

Write

```
alpha=3/2-Ca>0,                 b=1+Ca.
```

Theorem 5.4's `Ca<3/5` ensures `alpha>0`. In Lemma 12.2, p.90, the last factor is specifically
`Lambda~_{M+1}=Psi~_{1,2} o Lambda_M`. The same argument as (243) gives its return-time estimate

```
T~_{M+1}(tau,z1) >= C tau^(-alpha).
```

If `tauhat_{M+1}(T,z1)` is the printed inversion, then substitution yields

```
T >= C tauhat^(-alpha)   =>   tauhat >= (C/T)^(1/alpha).
```

The inequality direction in the attack's (10) is correct. Uniform convergence of `tauhat` to zero is
also printed on p.90.

### 2.2 Follow that same factor through (62) and (202)

The global-map formula (62), p.29, evaluated at the input of this last factor, gives

```
q_entry=tauhat nu_1^1(z)(1+O1(p,tauhat)).
```

All center values in the fixed `M+1` factors lie in the fixed rectangle. Since `nu_1^1` is continuous
and nonvanishing, after shrinking the free parameters,

```
q_entry >= (nu_*/2)(C/T)^(1/alpha).
```

The local exit law in Theorem 5.4(1) and Lemma 11.1 (202), p.77, is
`p_exit>=q_entry^(1+Ca)`. Hence the output `p`-coordinate satisfies

```
h~_1(T,z1) >= c0 T^(-b/alpha),
c0=(nu_*/2)^b C^(b/alpha)>0.
```

The exponent is exactly

```
b/alpha=(1+Ca)/(3/2-Ca).
```

The inversion `z1=zhat_{M+1}(T,Z1)` in (253), p.91, changes only the base parameter. The lower bound
is pointwise in `Z1`, so no positivity at an open-base boundary is needed. This repairs the precise
omission identified in the earlier source check.

### 2.3 Use the actual strip endpoint convention

The attack's sentence identifying a lower edge with the fixed time `T=n` is too literal. On GMPS
p.91, `h~_n` is the restriction to **`T in [n,n+delta]`**. Since the bound above decreases with `T`,
its uniform infimum on that interval is at the right endpoint:

```
inf h~_{n,1} >= c0 (n+delta)^(-b/alpha)>0.
```

If the rectangle's lower edge is the adjacent output surface rather than the upper edge, replace `n`
by `n+1`; this label shift does not alter finiteness or monotonicity. Thus the attack's parenthetical
`n+delta` correction is sufficient, but it should be the main formula.

For `F^k(x) in H_n`, `p_k>=h^-_{1,n}`. The local-passage estimate independently following from
Lemma 11.1 (202)–(204), p.77, and `r~=2/x^2` is

```
A_k <= kappa c_+ p_k^(-theta_+),          theta_+>0.
```

Therefore a valid majorant is

```
r_+(N)=kappa c_+ c0^(-theta_+) (N+delta)^(b theta_+/alpha),
```

with `N+1+delta` if required by the lower-surface labeling. Its exponent is positive, so it is finite
and increasing for every fixed `N`. This is not merely positivity at each base point: it is a uniform
positive infimum over the whole open strip base, exactly what the earlier review found missing.

**Upper-LS verdict: SOUND.** No use of (243) beyond the last-factor return-time estimate is needed;
(62) and (202) supply the quantitative lower edge.

### 2.4 Scope and strict status

`A_k` here is the maximum on the last local passage ending at the `k`-th return. The argument does
not bound a whole-return apocentre and must not be read as doing so. On the invariant-channel
boundary the outer excursion recedes to infinity, which is why that distinction matters. The lower
half `r_-(n)->infinity` is unchanged. The equal-mass case remains excluded.

**Exact remaining step for the note:** replace the fixed-`T=n` wording by the interval/right-endpoint
formula above, allowing the harmless adjacent-surface index shift. There is no remaining analytic
reduction for upper LS.

## 3. Final classification

| Obligation | Verdict | Remaining mathematical step |
| --- | --- | --- |
| U, unequal inner masses, all real time | **SOUND** | State the inner-pair bounds already implied by the same `L,eta*xi` estimates. |
| Upper LS, last-local-passage apocentre | **SOUND** | State the `T in [n,n+delta]` infimum and any adjacent-surface label shift. |

Neither item is `strict_closed=true`: the flow/coordinate/turn identifications are explicit hand
joins, and this note has not converted those joins or the cited GMPS machinery into checked chemlean
certificates. No attack or proof file was edited, and no commit was made.
