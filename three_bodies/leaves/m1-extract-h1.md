# m1-extract-h1: mechanical micro-ledger for child H1 under parent H

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child `H1`
of parent `H` in [`LEAF_B.md`](../LEAF_B.md). It is read-only: no existing leaf, program or
ledger is edited, and no proof program is written. It extracts only elementary obligations that
current chemlean could check as exact algebra, order, substitution or quotient/remainder steps.
Nothing here closes `H1`, `H` or `D`, and no row is a self-declared strict closure.

## The exact remaining claim of child H1

`LEAF_B.md`, row `H` (read): `H1  Trap the identity of the nearest pair and find a compact band`.
Row `H` states the parent: **"Bound the diameter of every safe prefix in the stated family."**
The H1 leaves make the two halves precise.

H1(a), trapping (h11, h312, h12). Fix masses `m1,m2,m3>0` and the note-95 constants
`alpha,beta,nu,gamma,K,lambda,rho,W`. On a safe prefix (pair 12 closest at 0, every gap `>=1`)
with `|E+1/2| <= eta p^2`, `0<p<p0`, at every time of the prefix: speeds, nearest gap, diameter,
`r`, `|s|`, `|h|`, `R` obey the bounds of h11/h312/h12; pair 12 is the unique nearest pair at
each time; and the inner energy obeys `eps <= -1/2 + C p^2`.

H1(b), compact band (h13 to h16). On the contradiction sequence of note 184, for every fixed
`d` with `0<d`, `6d<b0`, `12d<rho K`, there are `t1<t2` with `f=-rho B/p^2` falling from `6d` to
`d`, and `s1<s2` inside with the action `t=(I-1)/p^2` falling from `5d` to `2d`; on that band the
exact identity `f = t - (E+1/2)/p^2 - Psi/p^2 - theta`, `0<=theta<=4p^2 X^2`, holds.

The coverage map below shows every case of both halves. Rows are eligible; every piece that
fails the rule is in DROPPED with its reason. `A06` (FTC2), `A15` (symbolic trigonometry) and
wave-integral composition do not occur in H1; any route importing them is excluded in D12.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose one step is finite algebra, order, substitution, or
quotient/remainder, with no field theory, no cited source, no read-only join, no external
analysis and no numerical evidence. Weakening a conclusion, widening a bound, or assuming the
desired conclusion as a hypothesis is not done. A `sqrt` appears only where the antecedent
already gives a nonnegative square root.

## Eligible ledger (HM-01 to HM-52, dependency order)

Notation follows the leaves: `s=q x u`, `h=Y x V`, `r=|q|`, `R=|Y|`, `D` the largest gap,
`f=-rho B/p^2`, `eps=|u|^2/2-1/r`, `I` the action and `t=(I-1)/p^2`. Each row is one step.
`exact`/`show` means an exact polynomial or rational identity or inequality; no row needs a new
proof rule.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| HM-01 | `alpha+beta=1`; `gamma>0`; `nu=alpha beta`; `lambda=gamma/nu`; `w12=1`, `w13=lambda alpha`, `w23=lambda beta`; `W=1+lambda` | `w12+w13+w23=W` | `lambda alpha+lambda beta=lambda(alpha+beta)=lambda`; add 1 |
| HM-02 | `T=E+U`, `U=w12 x12+w13 x13+w23 x23`; `E<=-1/3`; `0<x_i<=1`; `w_i>=0`, `sum w_i=W`; `T=|u|^2/2+rho|V|^2/2`; `rho>0` | `T<=W`, hence `|u|^2<=2W` and `rho|V|^2<=2W` | substitute `E<=0`, `x_i<=1`, drop the two nonnegative kinetic terms |
| HM-03 | `T=E+U`, `U=sum_i w_i x_i`; `T>=0`; `E<=-1/3`; `0<x_i<=xm`; `w_i>=0`, `sum w_i=W>0`; `xm=1/m` | `m<=3W` | `1/3<=-E<=-E+T=U<=W xm`, so `xm>=1/(3W)` |
| HM-04 | `q,u` in `R^3`; `s=q x u`; `h2=|q x u|^2`; `r2=q.q`; `u2=u.u` | `s^2<=r2*u2` | Lagrange identity `|q x u|^2=(q.q)(u.u)-(q.u)^2` and `(q.u)^2>=0` |
| HM-05 | `a,b,rho` real, `rho>=0` | `(a+rho b)^2<=(1+rho)(a^2+rho b^2)` | difference equals `rho(a-b)^2>=0` |
| HM-06 | `|L|=rho sqrt(K)/p`, `rho,K,p>0`; `|L|<=D(|u|+rho|V|)`; `(|u|+rho|V|)^2<=2W(1+rho)`; `D>=0` | `2W(1+rho)D^2 p^2>=rho^2 K`, hence `D>=rho sqrt(K)/(p sqrt(2W(1+rho)))` | square the chain and substitute; take the nonnegative root |
| HM-07 | distances `g1<=g2<=g3`; triangle `g3<=g1+g2`; a tie `g1=g2=m` | `g3<=2m` | substitute `g1=g2=m` in `g3<=g1+g2` |
| HM-08 | `g1<=3W`; `D=g3>=c/p`; `c>0`; `0<p<c/(6W)` | `D>2 g1`, so the two least gaps cannot tie | `c/p>6W>=2g1`, so `D>=c/p>2g1` |
| HM-09 | `U=sum_(i=1)^3 w_i/d_i`; `U>=1/4`; `w_i>0`; `d_i>0` | some `i` has `d_i<=12 w_i` | if all `w_i/d_i<1/12` then `U<1/4`; then `w_i/d_i>=1/12` gives `d_i<=12w_i` |
| HM-10 | `0<d1<=d2<=d3=D`; `d3<=d1+d2`; `d1<=C1`; `D>=c1/p`; `c1/p>4C1` | `d2>=c1/p-C1>3C1` | `d2>=d3-d1>=c1/p-C1` and `c1/p-C1>3C1` |
| HM-11 | `L=s+rho h`; `|L|=rho sqrt(K)/p`; `|s|<=S`; `rho>0`; `K>0`; `p>0`; `H=|h|` | `abs(H-sqrt(K)/p)<=S/rho` | `rho h=L-s`, reverse triangle `abs(rho H-|L|)<=|s|<=S`, divide by `rho` |
| HM-12 | `H>=sqrt(K)/p-S/rho`; `S/rho<=(1-1/sqrt2)sqrt(K)/p`; `K>0`; `p>0` | `H>=sqrt(K)/(sqrt2 p)` | subtract: `sqrt(K)/p-(1-1/sqrt2)sqrt(K)/p=sqrt(K)/(sqrt2 p)` |
| HM-13 | `E=-1/2+Delta p^2`; `abs(Delta)<=d`; `0<d<=1/60`; `0<p<=1` | `E<=-29/60<=-1/3` | `Delta p^2<=d<=1/60`, so `E<=-1/2+1/60` |
| HM-14 | `T>=0`; `U=sum m_i m_j/(m1 m2 r_ij)<=(1+Lambda)/r_min`; `E=T-U`; `-E>=1/3` | `r_min<=(1+Lambda)/(-E)<=3(1+Lambda)` | `E>=-U`, so `-E<=U<=(1+Lambda)/r_min`; divide |
| HM-15 | `|u|^2/2<=T`; `T=E+U`; `U<=1+Lambda`; `E<=0` | `|u|^2<=2(1+Lambda)` | `|u|^2/2<=E+U<=1+Lambda` |
| HM-16 | `|s|<=r|u|`; `r<=S0`; `|u|^2<=2(1+Lambda)` | `|s|<=S0 sqrt(2(1+Lambda))` | multiply the two upper bounds |
| HM-17 | `B=|V|^2/2-K/R`; `B<0`; `H=|h|<=R|V|`; `R,K>0` | `H^2<=2KR`, hence `R>=H^2/(2K)` | `|V|^2<2K/R`; `H^2<=R^2|V|^2<2KR` |
| HM-18 | `|V|^2=2B+2K/R`; `B<0`; `R>=1/(4p^2)` | `|V|^2<=8K p^2` | `2K/R<=8K p^2` |
| HM-19 | `E=eps+rho B-Psi`; `x=-rho B/p^2`; `Delta=(E+1/2)/p^2`; `sigma=eps+1/2` | `sigma=(x+Delta)p^2+Psi` | substitute `eps=E-rho B+Psi` and collect the `p^2` terms |
| HM-20 | `sigma=(x+Delta)p^2+Psi`; `d<=x<=6d`; `abs(Delta)<=d`; `abs(Psi)<=d p^2/2` | `abs(sigma)<=8d p^2` | `x+Delta` in `[0,7d]`; so `sigma` in `[-d p^2/2,7.5d p^2]` |
| HM-21 | `abs(Psi)<=(kappa1/2)p^6`; `kappa1 p^4<=d`; `p>0` | `abs(Psi)<=d p^2/2` | `(kappa1/2)p^6=(kappa1 p^4)p^2/2<=d p^2/2` |
| HM-22 | `a=-1/(2eps)>0`; `sigma=eps+1/2` in `[0,1/4]` | `1/a=1-2sigma`, `a<=1+4sigma<=2` | `(1+4sigma)(1-2sigma)=1+2sigma-8sigma^2>=1` on `[0,1/4]` |
| HM-23 | `s=q x u`; `u.s=0`; `b=u x s-q/r`; `eps=|u|^2/2-1/r` | `|b|^2=1+2 eps|s|^2` | `(u x s).q=|s|^2`, `|u x s|^2=|u|^2|s|^2`, expand `b.b` |
| HM-24 | `|b|^2=1+2 eps|s|^2`; `eps=-1/(2a)`; `|s|^2=a(1-e^2)`; `a>0` | `|b|^2=e^2` | substitute: `1-(1-e^2)=e^2` |
| HM-25 | `a(1-e)>=1-theta`; `e>=0`; `a>=2/3`; `a-1<=32d p^2`; `theta<=d p^2` | `e<=50d p^2` | `a e<=a-1+theta<=33d p^2`; divide by `a>=2/3` |
| HM-26 | `B=|V|^2/2-K/R`; `H=|h|`; `|V|^2>=H^2/R^2`; `R,H,K>0` | `B>=-K^2/(2H^2)` | `B>=H^2 y^2/2-Ky=(H^2/2)(y-K/H^2)^2-K^2/(2H^2)`, `y=1/R` |
| HM-27 | `R>r>=0`; `x` in `[R-r,R+r]` | `abs(1/x-1/R)<=r/((R-r)R)` | `abs(1/x-1/R)=abs(R-x)/(xR)<=r/((R-r)R)` |
| HM-28 | `abs(Psi)<=8 gamma r_max^2/R^3`; `R>=1/(4p^2)`; `gamma>0` | `abs(Psi)<=512 gamma r_max^2 p^6` | `R^(-3)<=64 p^6` |
| HM-29 | `0<d`; `6d<b0`; `b0<=rho K/2` | `12d<rho K` | `12d<2b0<=rho K` |
| HM-30 | `diam(s)>n/p^2`; `R>=diam-r_max`; `r_max p^2<=1`; `M=R p^2` | `M>n-1` | `R p^2>=n-r_max p^2>n-1` |
| HM-31 | `B>=-K/R`; `f=-rho B/p^2`; `M=R p^2`; `M>=rho K/d`; `d>0` | `f<=d` | `f<=rho K/(R p^2)=rho K/M<=d` |
| HM-32 | `-B=K^2(1-|A|^2)/(2|h|^2)`; `|A|^2>=0`; `f=-rho B/p^2` | `f<=rho K^2/(2p^2|h|^2)` | `1-|A|^2<=1` and the signs |
| HM-33 | `L=s+rho h`; `|L|=rho sqrt(K)/p`; `|s|<=S`; `x=p S/(rho sqrt(K))<1`; `H=|h|` | `p^2 H^2>=K(1-x)^2` | `H>=sqrt(K)/p-S/rho=(sqrt(K)/p)(1-x)`; square |
| HM-34 | `f<=rho K^2/(2p^2 H^2)`; `p^2 H^2>=K(1-x)^2`; `x<1` | `f(1-x)^2<=rho K/2` | substitute the lower bound for `p^2 H^2` |
| HM-35 | `1/R=K(1+A.N)/|h|^2`; `B=K^2(|A|^2-1)/(2|h|^2)`; `P2=p^2|h|^2/K`; `f=-rho B/p^2` | `|A|^2=1-2f P2/(rho K)` | substitute `B` into `f`, use `p^2|h|^2=K P2` |
| HM-36 | `|A|^2=1-2f P2/(rho K)`; `P2<=(1+x)^2`; `0<f<=6d`; `0<=x<=1/10`; `12d<=rho K/2` | `|A|^2>=1-(1.1)^2/2>1/4` | `2fP2/(rho K)<=12d(1+x)^2/(rho K)<=(1+x)^2/2<=1.21/2` |
| HM-37 | `f>=d>0`; `B=K^2(|A|^2-1)/(2|h|^2)`; `1/R=K(1+A.N)/|h|^2`; `|A|<1`, `|N|=1`; `H>=sqrt(K)/(sqrt2 p)` | `R>=1/(4p^2)` | `1+A.N>=1-|A|>0`, so `R>=H^2/(2K)>=1/(4p^2)` |
| HM-38 | `x>=0`; `I=1+x` | `1-2x<=I^(-2)<=1-2x+3x^2` | identities `(1+x)^2(1-2x)=1-3x^2-2x^3<=1` and `(1+x)^2(1-2x+3x^2)=1+4x^3+3x^4>=1` |
| HM-39 | `-1/2<=x<=0`; `I=1+x` | `1-2x<=I^(-2)<=1-2x+12x^2` | identity `(1+x)^2(1-2x+12x^2)=1+x^2(9+22x+12x^2)>=1` |
| HM-40 | `I=1+x`; `-1/2<=x`; `1-2x<=I^(-2)<=1-2x+12x^2`; `-1/(2I^2)=-1/2+x+e1` | `abs(e1)<=6x^2` | read the two endpoint bounds on `e1` (`[-6x^2,0]` for `x<=0`, `[-3x^2/2,0]` for `x>=0`) |
| HM-41 | `I=(1-2y)^(-1/2)`; `s=1/I>0`; `y=(1-s^2)/2` | `I-1-y=(s-1)^2(s+2)/(2s)` | substitute `I=1/s`; both sides equal `(s^3-3s+2)/(2s)` |
| HM-42 | `s>=7/10` | `s+2<=2s(1+s)^2` | difference `2s^3+4s^2+s-2>0` for `s>=7/10` |
| HM-43 | `s>=7/10`; `y=(1-s^2)/2`; `I-1-y=(s-1)^2(s+2)/(2s)` | `I-1-y<=4y^2` | HM-42 and `(s-1)^2(1+s)^2=(s^2-1)^2=4y^2` |
| HM-44 | `t=(I-1)/p^2`; `y=p^2X`; `I-1-y` in `[0,4y^2]` | `t=X+theta`, `0<=theta<=4p^2X^2` | `t=X+(I-1-y)/p^2`; divide `[0,4y^2]` by `p^2` |
| HM-45 | `X=zeta+f+Psi/p^2`; `t=X+theta` | `f=t-zeta-Psi/p^2-theta` | solve the first for `f` and substitute `X=t-theta` |
| HM-46 | `abs(zeta)<=1/n`; `abs(Psi)/p^2<=C3 p^4`; `0<=theta<=4p^2X^2`; `0<X<=1` | `abs(zeta+Psi/p^2+theta)<=1/n+C3 p^4+4p^2=:kappa_n` | triangle inequality and `X^2<=1` |
| HM-47 | `g(t1)=6d+k1`, `abs(k1)<=kappa<d`; `g(t2)=d+k2`, `abs(k2)<=kappa<d` | `g(t1)>5d`, `g(t2)<2d` | `k1>-d`, `k2<d` |
| HM-48 | `f=t-kappa_sum`; `2d<t<5d`; `abs(kappa_sum)<=kappa<d` | `d<f<6d` | `2d-kappa<f<5d+kappa` and `kappa<d` |
| HM-49 | `abs(f')<=cap` on `[t1,t2]`; `f(t1)=6d`; `f(t2)=d`; `cap>0` | `t2-t1>=5d/cap` | `f(t2)>=f(t1)-cap(t2-t1)`, so `d>=6d-cap(t2-t1)` (`lasts`) |
| HM-50 | `t=f+e`, `abs(e)<=kappa<d`; `t(s1)=5d`, `t(s2)=2d`; `abs(f')<=cap` on `[s1,s2]` | `s2-s1>d/cap` | `f(s1)-f(s2)=3d-(e1-e2)>d`; then the HM-49 step |
| HM-51 | `abs(df/dt)=abs(V)abs(grad Psi)/p^2`; `abs(V)<=sqrt(8K)p`; `abs(grad Psi)<=M p^8` | `abs(df/dt)<=C_f p^7`, `C_f=sqrt(8K)M` | multiply the exponents `p*p^8/p^2=p^7` |
| HM-52 | `abs(Delta I)<=C p^(n-3)` per outer revolution; `abs(Delta t)=abs(Delta I)/p^2` | `abs(Delta t)<=C p^(n-5)` | divide the exponent by `p^2` |

## Coverage of every case of child H1

| Case of H1 | Covered by | Status of the case |
| --- | --- | --- |
| Jacobi weight sum `w12+w13+w23=W` | HM-01 | eligible algebra |
| Speeds bounded, `T<=W` | HM-02 | eligible order |
| Nearest gap `m<=3W` | HM-03 | eligible order |
| Cross-product and Cauchy-schwarz steps | HM-04, HM-05 | eligible algebra |
| Diameter `D>=c/p` (squared form) | HM-06 | eligible algebra |
| No tie at a fixed time | HM-07, HM-08 | eligible order/geometry |
| Smallest gap and second gap separated by `c1/p` | HM-09, HM-10 | eligible order |
| `H=sqrt(K)/p+O(1)` arithmetic | HM-11, HM-12 | eligible order |
| Pair 12 stays the nearest pair over the prefix | none | DROPPED (D1, D14): continuity/IVT |
| Energy sign, closest-gap and inner-speed bounds | HM-13 to HM-16 | eligible order |
| `R` large from `B<0`; outer speed | HM-17, HM-18 | eligible algebra |
| `sigma` identity and bound | HM-19, HM-20 | eligible substitution/order |
| Tide `|Psi|<=C d p^2` | HM-21, HM-28 | eligible order (Taylor source DROPPED, D3) |
| Axis `a<=2` | HM-22 | eligible algebra |
| Eccentricity identity `|b|^2=1+2 eps|s|^2` | HM-23, HM-24 | eligible algebra |
| `|b|<=C d p^2` | HM-25 | eligible order; periapsis input DROPPED (D2, D7) |
| Outer energy lower `B>=-K^2/(2H^2)` | HM-26 | eligible algebra |
| Tide difference bound | HM-27 | eligible algebra |
| `12d<rho K` | HM-29 | eligible order |
| Far point forces `M->infinity` and `f<=d` | HM-30, HM-31 | eligible order |
| Ceiling `f<=rho K/2` and spin floor | HM-32 to HM-34 | eligible algebra; limit DROPPED (D10) |
| Exact relation `|A|^2=1-2fP2/(rho K)` and margin `|A|>=1/2` | HM-35, HM-36 | eligible algebra |
| `R>=1/(4p^2)` on the band | HM-37 | eligible algebra |
| Kepler-term expansions | HM-38 to HM-40 | eligible polynomial identities |
| Exact action identity `I-1-y=(s-1)^2(s+2)/(2s)` | HM-41 | eligible algebra |
| Action remainder `0<=theta<=4p^2X^2` | HM-42, HM-43, HM-44 | eligible algebra/order |
| `f=t-zeta-Psi/p^2-theta` | HM-45, HM-46 | eligible substitution |
| Traverse existence `t1<t2`, `s1<s2` | none | DROPPED (D1): interval selection via IVT |
| Endpoint and middle-band arithmetic | HM-47, HM-48 | eligible order |
| Traverse length and rate | HM-49 to HM-52 | eligible order/exponent count |
| Whole conclusion `diam<=C0/p^2` and quantifier assembly | none | DROPPED (D9, D15, D16) |

No case of H1 is omitted: the eligible rows above are the mechanical part of each case that
survives the rule; every other part appears in DROPPED with its reason.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D1 | Continuity/IVT/connectedness arguments: h11 section 5 (open sets partition a connected interval), h12 Step 5 (forbidden band), h15 section 3 and h313 section 4 (interval selection by completeness) | external real analysis and topology; chemlean has no sets of reals; the IVT is a named `sorry`. Only the per-time uniqueness (HM-08) and the endpoint arithmetic (HM-47, HM-48) survive |
| D2 | Note 89 eq. (3) and its contrapositive, including the "safe window" version: h12 part (b-prime), h14 J1, h311 J1, h313 J3 | cited source, only quoted through notes 95/101 in places and not re-derived; a cited mathematical source is ineligible |
| D3 | Taylor expansions with integral remainder, Hessian/`D^3 g` bounds, tide `O(p^6)`, force `O(p^8)`, rate of `B` `O(p^9)`: h13 section 2 (J5), h14 section 4 Step 1, h311 section 2 (J2), h15 section 6, h313 section 5(b) | external analysis; only the resulting scalar bounds (`HM-21`, `HM-28`, `HM-51`) are kept |
| D4 | Read-only joins J1-J6 of h11, h312, h12, h13, h14, h311, h15, h313, h16: Jacobi reduction, definitions of `E,L,B,Psi,A,p`, safe-prefix continuity, Newton's equations, geometry | unproved read-only joins; the rule admits only self-contained implications |
| D5 | H21 normal-form black box (h16 J1): canonical change `O(p^6)`/`O(p^7)`, remainder estimates with derivatives, Lipschitz J6 | unproved hand join resting on note 183; not derived here |
| D6 | Conservation of `E` and `L`, and the identification `h=Y x V` in the stated coordinates (h11 J1, h12 J1, h13 J3) | dynamical read-only join; the arithmetic that uses the values is kept (HM-11), the conservation is not |
| D7 | Kepler textbook geometry: osculating ellipse, periapsis `a(1-e)`, `r<=a(1+e)<=2a`, `|A|` real (h311 section 1(b), h14) | cited textbook source, not derived; only the algebraic consequences (HM-23 to HM-25) survive |
| D8 | Existence of a safe prefix (NOHIT) (h12 J3) | hypothesis about the flow, not proved; no elementary step supplies it |
| D9 | The child's own conclusion `diam<=C0/p^2` and the contradiction assembly/negation sequence (h15 section 1, h313 section 2) | this is the claim of H1, not a step toward it; it needs all the dropped joins |
| D10 | Limit and closed-inequality passages `p->0`: existence of `p1`, `b0<=rho K/2` from `x_n->0`, `p^2|h|^2/K->1` (h14 section 3, h311, h15 section 5) | external analysis (limits, order completeness); the finite inequalities conditional on the limit are kept (HM-29, HM-36) |
| D11 | Numerical/float evidence: h13 section 5 (DOP853), h312 random-triple 15-digit check, any grid or float run | numerical evidence only; decides nothing |
| D12 | `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, and any integral or trigonometric atom | explicitly ineligible by the round rule; H1 has no integral or trig atom, so no route may import them |
| D13 | Explicit constants `C3`, `c3`, `C_f`, `p1`, `50` vs `60`, the printed note-89 constants | values are not needed; only existence of a constant is used; computing them is not a proof step |
| D14 | Time-persistence of the nearest-pair identity, including the Hill-escape exclusion (h11 item 4, h12 Step 5) | rests on D1; only per-time uniqueness is eligible (HM-08) |
| D15 | Choice of the diagonal sequence and the cofinite choice of `n_k` (h15 section 7) | structure over sequences and cofinite sets; not a single implication |
| D16 | The quantifier existence of `eta,p0,C0` in the H1 statement | quantifier assembly over the flow; not an elementary implication |
| D17 | `|s|` bounded on the whole prefix via persistence of the closest pair (h11 item 4) | rests on D14; the pointwise bound is eligible (HM-16) |
| D18 | Normal-form domain `[d/4,24d]`, `d<rho K/48`, and the hand join for `H21`'s domain (h16 section 5) | hand join for H21, unproved; not algebra |
| D19 | The identification `H=sqrt(K)/p+O(1)` where `H` is read from note 183's coordinates (h13 J3, h14 outer spin) | read join; only the arithmetic from `|L|=rho sqrt(K)/p` and `|s|<=S` is kept (HM-11) |

## Boundary

This ledger is a mechanical decomposition, not a proof of `H1`. It does not trap the nearest pair
over time, does not prove a safe prefix exists, does not derive the tide or the rate of `B`, and
does not close `H1`, `H` or `D`. Every eligible row is a single exact implication; every piece
that needs continuity, a cited source, a Taylor estimate, a read join, a limit, `A06`/`A15`/
wave-integral composition, or numerical evidence is named in DROPPED. No row is a self-declared
strict closure, and `--sorries` on `general_theorem.chem.py` is unchanged by this read-only file.
