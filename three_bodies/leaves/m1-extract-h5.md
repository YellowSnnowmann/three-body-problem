# m1-extract-h5: mechanical micro-ledger for child H5 under parent H

Date: 2026-12-14. Read-only extraction for child `H5` of parent `H` in
[`LEAF_B.md`](../LEAF_B.md), row "H5 Exclude a crossing and convert binding to a radius bound".
No proof program is written and no existing file is edited. The ledger splits the exact remaining
claim of H5 into single-step implications that current chemlean can check as algebra, order,
substitution or quotient/remainder. Nothing here closes H5, H or H5's three leaves, and no row is
a self-declared strict closure.

## Sources read

- [`H-README.md`](H-README.md), the H5 table and the "H5 is not closed" verdict: Z4 and the
  tube-entry joins are unproved.
- [`h5-graph-crossing-contradiction.md`](h5-graph-crossing-contradiction.md) and its program,
  the exact remaining claim (sections 1 to 7).
- [`h5-hyperbolic-max-step.md`](h5-hyperbolic-max-step.md) and its program, the discrete
  neighbourhood lemma feeding the shadow bound.
- [`h5-two-sided-zero-threshold-decay.md`](h5-two-sided-zero-threshold-decay.md) and its
  program, the zero-threshold decay and `O(p^4)` shadow error.
- [`H-CLOSURE.md`](H-CLOSURE.md) H5 row and [`m1-micro-inventory.md`](m1-micro-inventory.md)
  H5 rows, only to confirm all three children are non-strict.

No K3/K4/K7 mechanism ledger is needed for H5's own claim: the `h5-mech-*`, `h5-k3-*`,
`h5-k4-*` and `h5-k7-*` programs serve the K3/K4/K7 children, not the H5 radius conversion.

## The exact remaining claim of H5

`h5-graph-crossing-contradiction.md` section 1: assume Z1 to Z6 and P1 to P5. There are constants
`C, c2, d0, p1` and `a > 0` such that for `0 < p < p1`, every safe prefix of length at least 80
satisfying P5 has:

1. **Exclusion.** With `h_* = exp(-a/p^3)` and `h_* <= d <= d0`, no segment of the prefix has
   `t(start) = 5d` and `t(end) = 2d`, nor the reverse.
2. **Conversion.** If the prefix has a radial maximum of radius `M` with
   `1/(p^2 M) >= C h_*`, then every point has `R <= C M`, so `diam <= C M + C_b`.

The claim also includes the two supporting discrete lemmas: the hyperbolic maximum step
(`(F)` and `(N)` give growth, no reversal and the tube) and the two-sided zero-threshold decay
(parts A, B, C). Every case is mapped in the coverage table; every non-elementary piece is in
DROPPED with the exact reason.

## Eligibility rule used

A row is eligible only if it is one self-contained implication with explicit scalar antecedents
and one step of finite algebra, order, substitution, or quotient/remainder, checkable by the
current chemlean constructs `show`, `given`, `exact` or `repeats`. No field theory, cited source,
unproved read-only join, external analysis or numerical evidence. No row assumes its own
conclusion; constants appear only as literal names in exact inequalities.

## Eligible ledger (H5-01 to H5-45, dependency order)

Part E = exclusion scalar core; S = shadow-size consistency; C = conversion; H = hyperbolic max
step; Z = two-sided zero-threshold decay. `repeats` is the current finite-iteration construct; it
is one induction step, not a hand proof over sets.

| id | exact hypotheses | exact conclusion | one proof step |
|---|---|---|---|
| H5-01 | `delta>=0`; `delta<=C*p^4*d^9`; `C>0`; `p^4*d^9<=1/(10*C)` | `delta<=1/10` | combine the two bounds: `C*p^4*d^9<=1/10` |
| H5-02 | `s>=0`; `L>=0`; `(L+1)*s<=1/2` | `9/2-s-L*s>=4` and `5/2+s+L*s<=3` | `s+L*s=(L+1)s<=1/2`; subtract and add |
| H5-03 | `s>=0`; `L>=0`; `m>=0`; `(L+1)*s<=1/2`; `m<=2*L` | `m*s<2-2*s` | `m*s<=2*L*s=2(L+1)s-2s<=1-2s<2-2s` |
| H5-04 | `delta>=0`; `delta<=1/10` | `4-delta>37/10` and `3+delta<33/10` | arithmetic: `4-1/10=39/10>37/10`, `3+1/10=31/10<33/10` |
| H5-05 | `w>=10`; `dj>=0`; `r>=w*dj`; `r<=1` | `dj<=1/10` | `10*dj<=w*dj<=r<=1` |
| H5-06 | `T>=80`; `0<=s<=T` | `max(s,T-s)>=T/2` and `T/2>=40` | `max>=` the average `(s+(T-s))/2`; divide `T>=80` |
| H5-07 | `u>0`; `u<=1`; `p>0` | `p^9*u^21<=p^9*u^18`; `p^9*u^21=(p*u^2)^12/(p^3*u^3)` | `u^21<=u^18` on `(0,1]`; exponent arithmetic |
| H5-08 | `r>=0`; `r<1`; `b>=0`; `e>=0`; `e1<=r*e+b`; `(1-r)*e<=b` | `(1-r)*e1<=b` | multiply `e1<=r*e+b` by `1-r>=0`, substitute `(1-r)e<=b`, and `(1-r)b<=b` |
| H5-09 | `a>b`; `b>=0`; `e>=0`; `(1-(1+b)/(1+a))*e<=b` | `e*(a-b)<=b*(1+a)` | `1-(1+b)/(1+a)=(a-b)/(1+a)`; multiply by `1+a>0` |
| H5-10 | `H` real; `K>0`; `M>0` | `H^2/(2*M^2)-K/M=-(K/M)*(1-H^2/(2*K*M))` | expand the right side and collect `K/M` |
| H5-11 | `K>0`; `M>0`; `H^2/M^3-K/M^2+a<=0` | `H^2/(K*M)<=1-a*M^2/K` | move `a` and multiply by `M^2/K>0` |
| H5-12 | `c>=0`; `K>0`; `M>0`; `a>=-c/M^4`; `M^2*K>=3*c` | `-a*M^2/K<=1/3` | `-a*M^2/K<=c/(K*M^2)<=c/(3c)=1/3` |
| H5-13 | `K>0`; `M>0`; `ratio<=4/3` | `(K/M)*(1-ratio/2)>=K/(3*M)` | `1-ratio/2>=1-2/3=1/3` |
| H5-14 | `t>0`; `I>0`; `J>0`; `g=(I+J)/(2*I^2*J^2)` | `g>0` and `t*g>0` | positive numerator and denominator; product of positives |
| H5-15 | `rho>0`; `K>0`; `xi>0`; `D>=rho*K*xi/3-E`; `E<=rho*K*xi/12` | `D>=rho*K*xi/4` | substitute: `rho*K*xi*(1/3-1/12)=rho*K*xi/4` |
| H5-16 | `c>=0`; `p4>=0`; `xi>0`; `rho>0`; `K>0`; `c*p4*xi^2<=rho*K/12` | `c*p4*xi^3<=rho*K*xi/12` | multiply by `xi>0` |
| H5-17 | `g>0`; `gmax>=g`; `t>0`; `D=t*g`; `D>=rho*K*xi/4`; `rho>0`; `K>0`; `xi>0` | `t>=rho*K*xi/(4*gmax)` | `t=D/g>=(rho*K*xi/4)/g>=(rho*K*xi/4)/gmax` |
| H5-18 | `d0>=0`; `b>=0`; `d=min(d0,b)` | `d<=d0` and `d<=b` and `d>=0` | definition of the minimum of two nonnegatives |
| H5-19 | `d0>0`; `xmax>0`; `xi>0`; `xi<=xmax`; `c1>0`; `t>=c1*xi` | `d0>=(d0/xmax)*xi` and `t/5>=(c1/5)*xi` | multiply `xi<=xmax` by `d0/xmax>0`; divide the `t` bound by 5 |
| H5-20 | `h>0`; `C>0`; `c2>0`; `xi>=C*h`; `c2*C>=1` | `c2*xi>=h` | `c2*xi>=c2*C*h>=h` |
| H5-21 | `c0>0`; `K>0`; `cQ>0`; `p>0`; `M>=c0/p^2`; `p^4<=c0^2*K/(3*cQ)` | `M^2*K>=3*cQ` | `M^2*K>=c0^2*K/p^4>=3*cQ` |
| H5-22 | `p2>0`; `R>0`; `M>0`; `C1>0`; `c2>0`; `d>=0`; `t<=C1/(p2*R)`; `t>2*d`; `d>=c2/(p2*M)` | `R<C1*M/(2*c2)` | `C1/(p2*R)>t>2d>=2c2/(p2*M)`, cancel `1/p2` |
| H5-23 | `g0>0`; `t>0`; `D=t*g`; `g>=g0`; `D<=A*xi`; `xi>0` | `t<=(A/g0)*xi` | `t=D/g<=A*xi/g<=A*xi/g0` |
| H5-24 | `a>0`; `a<=G`; `G<=1/8`; `th>0`; `th<=1/8`; `M>0`; `eps>=0` | `(1-a)*M-th*a*M-eps>=(1-2*G)*M-eps` | `2G-a(1+th)>=G(2-9/8)>=0` since `a<=G`, `th<=1/8` |
| H5-25 | `a>0`; `a<=G`; `G<=1/8`; `th>0`; `th<=1/8`; `M>0`; `eps>=0` | `(1+a)*M-th*a*M-eps>=(1-2*G)*M-eps` | `1+a(1-th)>=1>=1-2G` |
| H5-26 | `g>0`; `g<=a`; `a<=1/8`; `th>0`; `th<=1/8`; `mu>0`; `M>mu`; `eps>=0`; `eps<=th*g*mu` | `(1+a)*M-th*a*M-eps>=(1+(1-2*th)*g)*M` and `(1-2*th)*g>=g/2` | `eps<th*g*M<=th*a*M`; `a-th*a-g+2*th*g=(a-g)(1-th)+th*g>=0`; `2th<=1/4` |
| H5-27 | `a>0`; `G>=a`; `G<=1/8`; `th>0`; `th<=1/8`; `Mn>0`; `eps>=0`; `eps<=th*a*Mn`; `Mn>=(1-2*G)*Mp-eps` | `Mp<=7*Mn/5` | `Mp<=(Mn+eps)/(1-2G)<=(Mn+Mn/64)*(4/3)<7*Mn/5` |
| H5-28 | `a>0`; `a<=1/8`; `th>0`; `th<=1/8`; `M>0`; `Mp>0`; `Mp<=7*M/5`; `eps>=0`; `eps<=th*a*M`; `dd>=0`; `dd<=th*a*Mp+eps`; `v>=0`; `(1-a)*v>=M-dd` | `v>=(1+a/2)*M` | `(1-a)v>=(1-(12/5)th*a)M>=(1-a/2)M`; `(1-a/2)/(1-a)>=1+a/2` |
| H5-29 | `c>1`; `x>0`; `y>0`; `x>=c*y`; `y>=c*x` | contradiction (no such `x,y`) | `x>=c*y>=c^2*x>x` |
| H5-30 | `q>1`; `qm>0`; `mu>0`; `r0>0`; `qm*mu<r0` | `qm<r0/mu` | divide by `mu>0` |
| H5-31 | `a>0`; finite list `M_0..M_n` with `(1+a)*M_{i+1}<=M_i` for every `i`; `M_n=c0`; `c0>=0`; every `M_i>=0` | `M_i<=c0*(1+a)^(-(n-i))` for every `i` | repeated division by `1+a>0`; `repeats` |
| H5-32 | `c>1`; `r0>0`; `Mj>=0`; `Mn>=c^(n-j)*Mj`; `Mn<=r0` | `Mj<=r0*c^(-(n-j))` | `Mj<=Mn*c^(-(n-j))<=r0*c^(-(n-j))` |
| H5-33 | `c>=1`; `mu>=0`; `r0>=0`; `Mj<=mu` or `Mj<=r0*c^(-(n-j))` or `Mj<=r0*c^(-j)`; `min(j,n-j)<=n-j`; `min(j,n-j)<=j` | `Mj<=max(mu,r0*c^(-min(j,n-j)))` | case split; `c>=1` reverses each exponent comparison |
| H5-34 | `c>1`; `mu>0`; `r0>0`; `L>=0`; `r0<=c^L*mu`; `Mj>mu`; `Mj<=r0*c^(-(n-j))` | `n-j<L` | `mu<Mj<=r0*c^(-(n-j))<=c^L*mu*c^(-(n-j))`, so `c^(n-j)<c^L` |
| H5-35 | `a>0`; `U>0`; `S>=0`; `S<=U`; `S1>=0`; `U1>=(1+a)*U`; `S>=(1+a)*S1` | `S1<U1` | `(1+a)*S1<=S<=U<U1` |
| H5-36 | `a>0`; `S>0`; `U>=0`; `U<=S`; `U0>=0`; `S0>=(1+a)*S`; `U>=(1+a)*U0` | `U0<S0` | `(1+a)*U0<=U<=S<S0` |
| H5-37 | `g>0`; `bL>=0`; `Z0>=0`; each step `Z'=(1+g+bL)*Z`, `0<=eps<=Z`, `d'<=(1+bL)*d+eps`; `d` starts at `0` | `g*d<=Z` at every step | one recurrence step: `g d'<=(1+bL)g d+g eps<=(1+bL)Z+gZ=(1+g+bL)Z=Z'`; `repeats` |
| H5-38 | `a>0`; `r*(1+a)=1`; `r>0`; `e` starts at `0`, each step `e'=e+r` | `e=k*r` after `k` steps | add `r` each step; `repeats` |
| H5-39 | `p>0`; `k>0`; `c>0`; `a=k*p^5`; `bL=c*p^9`; `bD=c*p^9`; `2*c*p^4<=k`; `a<=1` | `bL<=a/2` and `k*bD*(1+a)<=4*c*p^4*(a-bL)` | substitute the powers; `bL/a=(c/k)p^4<=1/2`; multiply out and use `a<=1` |
| H5-40 | `m=floor(n/2)`; `m<=j<=n-1` | `min(j,n-j)>=n-1-j` | if `j>=n-j` then `min=n-j`; else `j=(n-1)/2`, so `min=j=n-1-j` |
| H5-41 | `j<=m=floor(n/2)` | `min(j,n-j)=j` | `j<=n/2<=n-j` |
| H5-42 | `Z>0`; `Z'=(1+a)*Z`; `d'<=(1+bL)*d+eps`; `0<=eps<=Z`; `e=d/Z` | `e'<=((1+bL)/(1+a))*e+1/(1+a)` | divide the `d'` bound by `Z'>0`, substitute `e`, `eps/Z<=1` |
| H5-43 | `bD>=0`; `C>=0`; `s>=0`; `min(j,n-j)>=s`; `M_j<=C*(1+a)^(-min(j,n-j))`; `eps_j<=bD*M_j`; `1+a>1` | `eps_j<=bD*C*(1+a)^(-s)` | exponent comparison for base `1+a>1` |
| H5-44 | `j<=n/2`; `M_j<=C*(1+a)^(-j)`; `eps_j<=bD*M_j` | `eps_j<=bD*C*(1+a)^(-j)` | substitute the envelope bound |
| H5-45 | `g>0`; `d>=0`; `Z=bD*C*(1+a)`; `g*d<=Z` | `d<=bD*C*(1+a)/g` | divide by `g>0` |

## Coverage of every case of H5

| Case of H5 | Covered by | What remains outside the ledger |
|---|---|---|
| Exclusion, forward traverse `5d -> 2d` | H5-01, H5-02, H5-03, H5-04, H5-05, H5-06 | Z1-Z6, Claim T (D12), circle barrier (D13) |
| Exclusion, reverse traverse `2d -> 5d` | same scalar rows with `U+`/`U-` exchanged | the exchange symmetry is by reading (D14) |
| Shadow-size consistency (section 4) | H5-07, H5-08, H5-09 | Z1 itself and the propagation direction argument (D01) |
| Conversion: acceleration and spin ratio | H5-10, H5-11, H5-12, H5-13, H5-21 | P4 derivation (D10), P1 (D07) |
| Conversion: binding and action at the turn | H5-14, H5-15, H5-16, H5-17, H5-19, H5-20, H5-23 | P2 (D08), P3 (D09), ineffective constants (D22) |
| Conversion: choice of `d` | H5-18, H5-19, H5-20 | Z6 choice of `a` (D06) |
| Conversion: radius bound | H5-22, H5-23, H5-45 | addition of `C_b` to the diameter (D21) |
| Hyperbolic step: one-step growth both row types | H5-24, H5-25, H5-26, H5-27, H5-28, H5-29 | J1 row form (D17), J2 neighbourhood (D18) |
| Hyperbolic step: envelope and tube | H5-30, H5-31, H5-32, H5-33, H5-34 | chain over node types as a set induction (D20), `ln` bound (D19) |
| Zero-threshold decay, Part A envelope | H5-31, H5-35, H5-36 | H1/H2 row inequalities (D17) |
| Zero-threshold decay, Part B accumulated error | H5-37, H5-40, H5-41, H5-43, H5-44, H5-45 | H3/H4 joins (D17), `bL<a` provenance (D24) |
| Zero-threshold decay, Part C recurrence | H5-38, H5-42 | `(1+a)^(-m)<=exp(-kappa m)` (D19) |
| Odd/even prefix length | H5-40, H5-41 | none extra: the two index rows cover both parities |

No case of H5 is omitted: each clause above is either an eligible row or a named dropped piece.

## DROPPED (ineligible, with exact reason)

| id | dropped piece | why ineligible |
|---|---|---|
| H5-D01 | Z1 shadow bound: actual base orbit within `delta` of a graph orbit, `delta<=C eps^9/p^5` | unproved read-only join; output of the two-sided leaf's own joins J1-J3; no program checks it |
| H5-D02 | Z2 tube entry: trim `L<=C p^-5 log(1/eps)` nodes at each end into the `p^M` tube | unproved read-only join; rests on note 185 s5 and note 100 angular windows; external analysis |
| H5-D03 | Z3 weighted metric and `(1+b)`-Lipschitz of `G`, `G^-1` | unproved read-only join (note 185 s5 reading) |
| H5-D04 | Z4 invariant circle, its location `3.3<c<3.7`, and the end-preserving homeomorphism `G~` of the whole cylinder | unproved read-only join plus a cited invariant-curve (Herman type) theorem, quoted not read; F3 says the strip-to-cylinder extension was not constructed |
| H5-D05 | Z5 step size of `t` over one circuit, `<=C p^-5 exp(-b0/p^3)` | unproved read-only join; ODE/analytic estimate from note 185 s3 |
| H5-D06 | Z6 choice of small `a` with `(L+1)s<=1/2` and `a(B+J+10)<b0` | rests on D02 and D05; log/exponent selection over `p` is external analysis |
| H5-D07 | P1 confinement of the prefix: `R>=c0 p^-2`, `xi_ph<=xi_max`, `O(1)` inner separation | unproved read-only join (note 185 s2); F1 correction |
| H5-D08 | P2 relation `D(t)=-rho B_ph/p^2+O(p^4 xi_ph^3)` at every prefix point | unproved read-only join (note 185 (2)) |
| H5-D09 | P3 monopole `B_ph=|V|^2/2-K/R>=-K/R` | unproved dynamical read join (energy sign) |
| H5-D10 | P4 outer equation `R''=H^2/R^3-K/R^2+a_r`, `abs(a_r)<=c_Q R^-4` | analytic estimate: Taylor expansion of `f` and a `D^2 f` bound; external analysis, no exact scalar certificate |
| H5-D11 | P5 family hypothesis (`0<p<p0`, `|E+1/2|<=eta p^2`, pair 12 closest, unequal inner masses) and existence of a safe prefix | structural input, not an implication; existence/nonemptiness is dynamical |
| H5-D12 | Claim T: a traverse with `2d<t<5d` exists between times with `t>=5d` and `t<=2d` | external analysis (intermediate value theorem on a continuous curve); program `sorry` |
| H5-D13 | circle barrier: Jordan separation of the cylinder, invariance of domain, each side mapped to itself | external topology; program `sorry`; uses D04 |
| H5-D14 | reverse-direction symmetry `U+`/`U-` exchange | by reading; program proves only scalar steps |
| H5-D15 | continuity of `t` on the prefix and smoothness of the chart (F6) | analytic read join (chart of note 185 s2) |
| H5-D16 | length 80 gives the one-direction binary test (F5's dynamical meaning) | read join to note 185 s1; only the arithmetic half `max(s,T-s)>=T/2` is kept (H5-06) |
| H5-D17 | J1: exact return map has the row form `(F)` with small `theta`, rates `a`, error `eps`; and the two-sided H1/H2/H3/H4 row inequalities | dynamical read join from note 184 s3 and s5; no machine check |
| H5-D18 | J2: every node of the traverse lies in the neighbourhood `M<=r0` | unproved read-only join (H3, note 184 s2) |
| H5-D19 | J3/J4: `ln(1+x)>=x/2` on `(0,1]` and `(1+a)^(-m)<=exp(-kappa m)`, hence `L<=4 ln(r0/mu)/gamma+1` | external calculus (logarithm/concavity); program `sorry` |
| H5-D20 | hyperbolic chain induction classified by node type (sets `A_U`, `A_S`) | hand induction over sets and types; program `sorry`; only the scalar `repeats` chain H5-31 is kept |
| H5-D21 | final `diam<=C M+C_b` | metric/constant absorption in `C` and the binary-diameter definition; not an exact scalar implication without fixing the metric |
| H5-D22 | all `O(.)` remainder bounds and the `p<p1` constant selections beyond H5-21 | asymptotic analysis with ineffective constants; external |
| H5-D23 | F1 correction: the lower bound on `M` sourced from P1 | the algebraic consequence is kept only as the explicit antecedent of H5-21; P1 itself is D07 |
| H5-D24 | F2 plain-metric shear blow-up and the `bL<a` provenance question | read join and analytic comparison; external |
| H5-D25 | F4/F6 prose corrections not expressible as a scalar implication | hand arguments and read joins |
| H5-D26 | K3/K4/K7 mechanism leaves (`h5-mech-*`, `h5-k3-*`, `h5-k4-*`, `h5-k7-*`) | separate children; several use trigonometry, integrals or A15-type atoms; not part of H5's exact claim |
| H5-D27 | `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, and every integral, trig or phase-averaging atom | explicitly ineligible by the round rule; H5's claim has no such atom |
| H5-D28 | cited sources: the invariant-curve/Herman-type theorem, notes 183-185, textbook topology and calculus, `b_polar_shadow.chem.py` | cited mathematical sources; not read or not derived here |
| H5-D29 | every float, `Decimal`, grid or CSV computation in the H5 leaves | numerical evidence; decides nothing |
| H5-D30 | existence of all forward and backward iterates of `G~` from the middle node ("no prior confinement") | dynamical argument resting on the whole-cylinder extension D04 |

## Boundary

This ledger is a mechanical decomposition, not a proof of H5. It does not prove Z1 to Z6 or P1 to
P5, does not supply the invariant circle, and does not close H5, H or the H5 leaves. Every eligible
row is one exact implication; every piece needing a read-only join, a cited source, external
analysis, `A06`/`A15`/wave-integral composition or numerical evidence is named in DROPPED.
`--sorries` on `general_theorem.chem.py` is unchanged.
