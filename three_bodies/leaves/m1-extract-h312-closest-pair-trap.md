# m1-extract-h312-closest-pair-trap: mechanical micro-ledger for child h312 under parent H1

Date: 2026-12-14. Read-only extraction. This file writes no proof program and edits no existing
file. It splits the exact remaining claim of child `h312-closest-pair-trap` under parent **H1**
(`H-README.md`, "H1. Trap the nearest pair, find a compact band"; the child is listed as `proved`
with hand joins J1 to J3 and three `sorry` in its program) into elementary obligations with one
proof step each, and names every piece that is not eligible and why. It claims no strict closure
and does not close `H1`.

## Sources read

- [`h312-closest-pair-trap.md`](h312-closest-pair-trap.md) and
  [`h312-closest-pair-trap.chem.py`](h312-closest-pair-trap.chem.py), the whole child, both read.
- [`H-README.md`](H-README.md) H1 table row for `h312` and the H1 corrections note, read.
- [`H-CLOSURE.md`](H-CLOSURE.md) row `H1`, read.
- The child's notes 95, 99, 101, 183, 184 are named and marked read by the child; I did **not**
  open them, and nothing in the eligible ledger rests on them.
- The child's program has 11 `@theorem`s, all scalar. The three `sorry` are J1, J2, J3.

No other leaf was opened. The child is `proved by hand`: the scalar arithmetic is in chemlean, and
the three geometric joins (Jacobi form, triangle inequality, continuity) are prose only.

## The exact remaining claim

Under (H) at every time of the safe prefix, the child proves the lemma (i)-(iv):

> With positive masses, `m=m1+m2`, `alpha=m1/m`, `beta=m2/m`, `nu=alpha beta`,
> `gamma=m3/m`, `K=1+gamma`, `lambda=gamma/nu`, `rho=lambda/K`, `c2 = rho sqrt(K)/sqrt(2(1+rho)(1+lambda))`,
> a positive small parameter `p`, `e=eta p^2<=1/4`, `|E+1/2|<=e`, `|L|=rho sqrt(K)/p`,
> `p<p0=min(1/(2 sqrt eta), c2/(8(1+lambda)))`, and a safe prefix on which every gap
> `r12,r13,r23>=1` with pair 12 closest at time 0:
>
> (i) `T<=1+lambda`, so `|u|<=sqrt(2(1+lambda))`, `|V|<=sqrt(2(1+lambda)/rho)`, and every body
>     `|v_i|<=|u|+|V|`;
> (ii) the largest gap `D>=c2/p`;
> (iii) with `g1<=g2<=g3=D`, `1<=g1<=4(1+lambda)` and `g2>=D/2>=c2/(2p)>g1`, so the closest pair
>     is unique at each time and pair 12 is closest throughout the prefix;
> (iv) with `rbar=4(1+lambda)`, `ubar=sqrt(2(1+lambda))`: `1<=r<=rbar`, `|s|<=rbar ubar`,
>     `|H-sqrt(K)/p|<=rbar ubar/rho` (where `H=|h|`), and `R>=c2/p-rbar`.

The coverage map at the end shows every case. Eligible rows are self-contained real-algebra, order,
substitution, and quotient/remainder steps over explicit scalar antecedents. The Jacobi-form
identification, the spin geometry `|L|<=D(|u|+rho|V|)`, the gap triangle inequality, and the
continuity argument are DROPPED. Their conclusions enter the ledger only as explicit scalar
antecedents of a different implication.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar hypotheses and whose one step is finite algebra, order, substitution, or
quotient/remainder, with no cited source, no read-only join, no external analysis, no numerical
evidence, and no use of `A06`, `A15` or wave-integral composition. A desired conclusion is never
written as a hypothesis. The geometric facts `|L|<=D(|u|+rho|V|)`, `g3<=g1+g2`, and
`r13<=R+beta r` are the exact geometric antecedents of genuine scalar implications (the diameter
bound, the tie bound, the `R` bound); they are not conclusions of the rows that consume them and
their own proofs are dropped. The sqrt constants `ubar`, `vbar`, `c2` are named by their positive
squares; the step from `x^2<=y^2`, `x,y>=0` to `x<=y` is finite algebra `(y-x)(y+x)>=0`.

## Notation

`x=|u|>=0`, `y=|V|>=0`, `r=|q|`, `R=|Y|`, `H=|h|`, `s=qxu`, `h=YxV`, `T=x^2/2+rho y^2/2`,
`U=1/r12+lambda alpha/r13+lambda beta/r23`, `E=T-U`, `L=s+rho h`. Gaps sorted `g1<=g2<=g3=D`.
`rbar=4(1+lambda)`, `ubar>0` with `ubar^2=2(1+lambda)`, `vbar>0` with `vbar^2=2(1+lambda)/rho`,
`kap=sqrt(K)>0` with `kap^2=K`, `c2>0` with `c2^2=rho^2 K/(2(1+rho)(1+lambda))`.
Dijkstra note: products are written with `*`, powers with `**`.

## Eligible ledger (H312-01 to H312-60, dependency order)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H312-01 | `m1>0`, `m2>0`, `m=m1+m2` | `m>0` | sum of two positives |
| H312-02 | `m1>0`, `m2>0`, `m=m1+m2`, `alpha=m1/m` | `0<alpha<1` | quotient of positives, `m1<m` because `m2>0` |
| H312-03 | `m1>0`, `m2>0`, `m=m1+m2`, `alpha=m1/m`, `beta=m2/m` | `alpha+beta=1`, `beta=1-alpha` | common denominator `m`; `(m1+m2)/m=1` |
| H312-04 | `m2>0`, `m>0`, `beta=m2/m`, `alpha+beta=1`, `alpha>0` | `0<beta<1` | quotient positive; `beta=1-alpha<1` |
| H312-05 | `alpha>0`, `beta>0`, `nu=alpha*beta` | `nu>0` | product of positives |
| H312-06 | `m3>0`, `m>0`, `gamma=m3/m`, `K=1+gamma` | `gamma>0`, `K>1`, `K>0` | quotient of positives; add `1` |
| H312-07 | `gamma>0`, `nu>0`, `lambda=gamma/nu` | `lambda>0` | quotient of positives |
| H312-08 | `lambda>0`, `K>0`, `rho=lambda/K` | `rho>0` | quotient of positives |
| H312-09 | `K>0`, `kap>=0`, `kap**2=K` | `kap>0` | a positive number has a positive nonneg root |
| H312-10 | `rho>0`, `K>0`, `c2>0`, `c2**2*2*(1+rho)*(1+lambda)=rho**2*K` | `c2>0`, `c2**2=rho**2*K/(2*(1+rho)*(1+lambda))` | definition of `c2`; denominator positive |
| H312-11 | `p>0`, `p<p0`, `p0=min(1/(2*sqrt(eta)), c2/(8*(1+lambda)))` | `p<c2/(8*(1+lambda))` | a min is at most each argument |
| H312-12 | `lambda>0`, `rbar=4*(1+lambda)` | `rbar>0` | product of positives |
| H312-13 | `lambda>0`, `ubar>=0`, `ubar**2=2*(1+lambda)` | `ubar>0` | positive square has positive root |
| H312-14 | `|E+1/2|<=e`, `e<=1/4` | `E<=-1/4` | `E+1/2<=e<=1/4`, add `-1/2` |
| H312-15 | `r12>=1`, `r13>=1`, `r23>=1`, `x12=1/r12`, `x13=1/r13`, `x23=1/r23` | `0<x12<=1`, `0<x13<=1`, `0<x23<=1` | reciprocal of `>=1` is in `(0,1]` |
| H312-16 | `lambda>0`, `alpha>0`, `x13<=1` | `lambda*alpha*x13<=lambda*alpha` | multiply a nonneg inequality by `lambda*alpha>0` |
| H312-17 | `lambda>0`, `beta>0`, `x23<=1` | `lambda*beta*x23<=lambda*beta` | multiply a nonneg inequality by `lambda*beta>0` |
| H312-18 | `x12<=1`, `lambda*alpha*x13<=lambda*alpha`, `lambda*beta*x23<=lambda*beta`, `U=x12+lambda*alpha*x13+lambda*beta*x23` | `U<=1+lambda*(alpha+beta)` | add the three termwise inequalities |
| H312-19 | `alpha+beta=1` | `1+lambda*(alpha+beta)=1+lambda` | substitute |
| H312-20 | `U<=1+lambda*(alpha+beta)`, `alpha+beta=1` | `U<=1+lambda` | substitute equals |
| H312-21 | `T=E+U`, `E<=-1/4`, `U<=1+lambda` | `T<=3/4+lambda` | add inequalities: `T<=-1/4+(1+lambda)` |
| H312-22 | `T<=3/4+lambda`, `3/4+lambda<=1+lambda` | `T<=1+lambda` | transitivity of `<=` (`3/4<=1`) |
| H312-23 | `T=x**2/2+rho*y**2/2`, `rho>0`, `y**2>=0` | `x**2<=2*T` | drop the nonneg term `rho*y**2/2`, multiply by `2` |
| H312-24 | `x**2<=2*T`, `T<=1+lambda` | `x**2<=2*(1+lambda)` | multiply `T` bound by `2`, transitivity |
| H312-25 | `x>=0`, `ubar>0`, `ubar**2=2*(1+lambda)`, `x**2<=2*(1+lambda)` | `x<=ubar` | `ubar**2-x**2=(ubar-x)(ubar+x)>=0`, `ubar+x>0` |
| H312-26 | `T=x**2/2+rho*y**2/2`, `x**2>=0`, `T<=1+lambda` | `rho*y**2<=2*(1+lambda)` | drop the nonneg term `x**2/2`, multiply by `2` |
| H312-27 | `rho*y**2<=2*(1+lambda)`, `rho>0` | `y**2<=2*(1+lambda)/rho` | divide by `rho>0` |
| H312-28 | `y>=0`, `vbar>0`, `vbar**2=2*(1+lambda)/rho`, `y**2<=2*(1+lambda)/rho` | `y<=vbar` | `vbar**2-y**2=(vbar-y)(vbar+y)>=0`, `vbar+y>0` |
| H312-29 | `x12<=1/g1`, `x13<=1/g1`, `x23<=1/g1`, `g1>0`, `U=x12+lambda*alpha*x13+lambda*beta*x23`, `alpha+beta=1` | `U<=(1+lambda)/g1` | termwise bound, factor `(1+lambda)/g1` |
| H312-30 | `T=E+U`, `T>=0`, `E<=-1/4` | `U>=1/4` | `U=T-E>=-E>=1/4` |
| H312-31 | `U<=(1+lambda)/g1`, `U>=1/4`, `g1>0` | `g1<=4*(1+lambda)` | `1/4<=(1+lambda)/g1`, multiply by `4*g1>0` |
| H312-32 | `r12>=1`, `r13>=1`, `r23>=1`, `g1=min(r12,r13,r23)` | `g1>=1` | a min of numbers `>=1` is `>=1` |
| H312-33 | `|L|<=D*(x+rho*y)`, `x>=0`, `y>=0`, `rho>0`, `D>=0` | `|L|**2<=D**2*(x+rho*y)**2` | square both nonneg sides of `|L|<=D*(x+rho*y)` |
| H312-34 | `x>=0`, `y>=0`, `rho>0` | `(x+rho*y)**2<=(1+rho)*(x**2+rho*y**2)` | expand: `(1+rho)(x**2+rho*y**2)-(x+rho*y)**2=rho*(x-y)**2>=0` |
| H312-35 | `x**2+rho*y**2=2*T`, `T<=1+lambda` | `x**2+rho*y**2<=2*(1+lambda)` | substitute `2*T`, use `T` bound |
| H312-36 | `(x+rho*y)**2<=(1+rho)*(x**2+rho*y**2)`, `x**2+rho*y**2<=2*(1+lambda)`, `rho>0` | `(x+rho*y)**2<=2*(1+rho)*(1+lambda)` | multiply second by `1+rho>0`, transitivity |
| H312-37 | `|L|**2<=D**2*(x+rho*y)**2`, `(x+rho*y)**2<=2*(1+rho)*(1+lambda)`, `D**2>=0` | `|L|**2<=2*(1+rho)*(1+lambda)*D**2` | multiply by `D**2>=0`, transitivity |
| H312-38 | `|L|=rho*kap/p`, `rho>0`, `kap>0`, `kap**2=K`, `p>0` | `|L|**2=rho**2*K/p**2` | square both sides; `kap**2=K` |
| H312-39 | `|L|**2=rho**2*K/p**2`, `|L|**2<=2*(1+rho)*(1+lambda)*D**2` | `rho**2*K/p**2<=2*(1+rho)*(1+lambda)*D**2` | substitute equal left sides |
| H312-40 | `rho**2*K/p**2<=2*(1+rho)*(1+lambda)*D**2`, `rho>0`, `K>0`, `p>0`, `(1+rho)*(1+lambda)>0` | `D**2>=rho**2*K/(2*(1+rho)*(1+lambda)*p**2)` | divide by `2*(1+rho)*(1+lambda)>0`; reverse |
| H312-41 | `c2**2=rho**2*K/(2*(1+rho)*(1+lambda))`, `p>0` | `c2**2/p**2=rho**2*K/(2*(1+rho)*(1+lambda)*p**2)` | divide the identity by `p**2>0` |
| H312-42 | `D**2>=c2**2/p**2`, `D>=0`, `c2>0`, `p>0` | `D>=c2/p` | `(D-c2/p)(D+c2/p)=D**2-c2**2/p**2>=0`, `D+c2/p>0` |
| H312-43 | `g3<=g1+g2`, `g1<=g2` | `2*g2>=g3` | `g1+g2<=2*g2`, transitivity |
| H312-44 | `2*g2>=g3`, `g3=D`, `D>=c2/p` | `g2>=c2/(2*p)` | substitute `D`, divide by `2` |
| H312-45 | `p>0`, `p<c2/(8*(1+lambda))`, `c2>0`, `lambda>0` | `c2/(2*p)>4*(1+lambda)` | multiply `8*(1+lambda)*p>0`; `c2/(2p)>4(1+lambda)` |
| H312-46 | `p<c2/(8*(1+lambda))`, `p>0`, `c2>0`, `lambda>0`, `rbar=4*(1+lambda)` | `c2/p>rbar` | multiply by `8*(1+lambda)/p>0`: `c2/p>8*(1+lambda)>rbar` |
| H312-47 | `g1<=4*(1+lambda)`, `g2>=c2/(2*p)`, `c2/(2*p)>4*(1+lambda)` | `g1<g2` | `g1<=4(1+lambda)<c2/(2p)<=g2` |
| H312-48 | `g1<=g2`, `g2<=g3`, `g1<g2` | `g1` is the unique smallest gap | `g1<g2<=g3`, so `g2,g3>g1` |
| H312-49 | `r12=g1`, `r13>=g2`, `r23>=g2`, `g2>g1` | `r12<r13`, `r12<r23` | substitute `r12=g1`; `g1<g2<=r13,r23` |
| H312-50 | `1<=g1<=4*(1+lambda)`, `r=g1`, `rbar=4*(1+lambda)` | `1<=r<=rbar` | substitute `r=g1` and `rbar` |
| H312-51 | `|s|<=r*x`, `r<=rbar`, `x<=ubar`, `r>=0`, `x>=0` | `|s|<=rbar*ubar` | multiply the nonneg inequalities, transitivity |
| H312-52 | `L=s+rho*h`, `H=|h|`, `|L|=rho*kap/p`, `rho>0` | `rho*H>=rho*kap/p-|s|` | `rho*h=L-s`; reverse triangle `|L-s|>=|L|-|s|` |
| H312-53 | `L=s+rho*h`, `H=|h|`, `|L|=rho*kap/p`, `rho>0` | `rho*H<=rho*kap/p+|s|` | `rho*h=L-s`; triangle `|L-s|<=|L|+|s|` |
| H312-54 | `rho*H>=rho*kap/p-|s|`, `rho*H<=rho*kap/p+|s|`, `|s|<=rbar*ubar`, `rho>0` | `|H-kap/p|<=rbar*ubar/rho` | subtract `rho*kap/p`, divide by `rho>0`, use `|s|` bound |
| H312-55 | `D>=c2/p`, `c2/p>rbar` | `D>rbar` | transitivity of `<` |
| H312-56 | `r13<=R+beta*r`, `0<beta<1`, `r<=rbar` | `r13<=R+rbar` | `beta*r<=r<=rbar`, add `R` |
| H312-57 | `r23<=R+alpha*r`, `0<alpha<1`, `r<=rbar` | `r23<=R+rbar` | `alpha*r<=r<=rbar`, add `R` |
| H312-58 | `D=max(r12,r13,r23)`, `r12<=rbar`, `D>rbar` | `D=r13` or `D=r23` | finite max: `D=r12` would give `D<=rbar`, contradiction |
| H312-59 | `D=r13` or `D=r23`, `r13<=R+rbar`, `r23<=R+rbar` | `D<=R+rbar` | case split, substitute |
| H312-60 | `D<=R+rbar`, `D>=c2/p` | `R>=c2/p-rbar` | subtract `rbar` from `R>=D-rbar>=c2/p-rbar` |

Rows H312-25, H312-28 and H312-42 are the only square-root steps; each is the exact finite-algebra
implication on nonnegatives, not an appeal to an irrational value. Rows H312-33, H312-43, H312-56,
H312-57 and H312-58 consume the geometric antecedents whose own proofs are dropped; the rows prove
only the scalar passage from those antecedents.

## Coverage of every case of the child's claim

| Case of the child's claim | Covered by | Status |
| --- | --- | --- |
| constants positive: `m,alpha,beta,nu,gamma,K,lambda,rho,kap,c2,rbar,ubar` | H312-01..H312-13 | complete sign algebra |
| `p<c2/(8(1+lambda))` from `p<p0` | H312-11 | complete (min property) |
| `E<=-1/4` from `|E+1/2|<=e<=1/4` | H312-14 | complete |
| (i) `U<=1+lambda` from gaps `>=1` | H312-15..H312-20 | complete scalar chain |
| (i) `T<=1+lambda` | H312-21, H312-22 | complete |
| (i) `|u|<=sqrt(2(1+lambda))` | H312-23..H312-25 | complete squared chain + monotone square |
| (i) `|V|<=sqrt(2(1+lambda)/rho)` | H312-26..H312-28 | complete squared chain + monotone square |
| (i) every body `|v_i|<=|u|+|V|` | none | `D-VEL`: velocity decomposition + vector triangle, dropped |
| smallest gap `U<=(1+lambda)/g1` | H312-29 | complete |
| smallest gap `U>=1/4` | H312-30 | complete |
| (iii) `g1<=4(1+lambda)` | H312-31 | complete |
| (iii) `g1>=1` | H312-32 | complete |
| (ii) `|L|**2<=2(1+rho)(1+lambda)D**2` | H312-33..H312-37 | complete given `D`-spin antecedent |
| (ii) `D>=c2/p` | H312-38..H312-42 | complete given `D`-spin antecedent |
| (iii) `2*g2>=g3` | H312-43 | complete given gap-triangle antecedent |
| (iii) `g2>=c2/(2p)` | H312-44 | complete |
| (iii) `c2/(2p)>4(1+lambda)` | H312-45 | complete from `p<p0` |
| (iii) `g1<g2` | H312-46, H312-47 | complete |
| (iii) closest pair unique at each time | H312-48 | complete |
| (iii) pair 12 closest at a time with `r12=g1` | H312-49 | complete given `r12=g1` |
| (iii) pair 12 closest throughout the prefix | none | `D-CONT`: J3 continuity argument, dropped |
| (iv) `1<=r<=rbar` | H312-50 | complete given `r=g1` (from `D-CONT`) |
| (iv) `|s|<=rbar*ubar` | H312-51 | complete |
| (iv) `|H-kap/p|<=rbar*ubar/rho` | H312-52..H312-54 | complete |
| (iv) `D>rbar` | H312-46, H312-55 | complete |
| (iv) `R>=c2/p-rbar` | H312-56..H312-60 | complete given gap-triangle antecedents |
| safe prefix: all gaps `>=1`, pair 12 closest at `0` | none | `D-PREFIX`: hypotheses of the child, not derived |
| `p>0`, `p<p0`, `e<=1/4`, `|L|=rho*sqrt(K)/p` | none | `D-HYP`: parameter hypotheses, not derived |

No case of the child's claim is omitted: each case either has eligible rows or its non-mechanical
part is named in DROPPED with a reason. The rows do **not** prove the Jacobi identification, the
spin geometry, the gap triangle inequality, or the constancy of the pair label in time.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D-JACOBI | J1: the Jacobi-form identity, that the defined `T=x**2/2+rho*y**2/2`, `U=1/r12+lambda alpha/r13+lambda beta/r23`, `E=T-U`, `L=s+rho h` equal the physical total energy and spin (the factor `M3/mu=rho`, `mu=nu m`, `G m=1` computation) | unproved read-only join / hand proof. The rows treat `E=T-U` and `L=s+rho h` as the definitions of `E,L`; nothing in the ledger re-derives the physical correspondence |
| D-SPIN | the spin geometry `|L|<=D*(|u|+rho*|V|)` from `|q|<=D`, `|Y|<=D`, `|s|<=|q||u|`, `|h|<=|Y||V|` | unproved read-only join (J1 prose): cross-product magnitude and `|q|,|Y|<=D`. Consumed as an explicit antecedent in H312-33, not derived |
| D-TRI | J2: the three gaps are the sides of a triangle, giving `g3<=g1+g2` and `r13<=R+beta*r`, `r23<=R+alpha*r` | unproved read-only join / geometric triangle inequality. Consumed as explicit antecedents in H312-43, H312-56, H312-57, not derived |
| D-CONT | J3: continuity of the gaps on the connected interval `[0,t1]` plus the open/closed argument that makes the closest-pair label constant, hence pair 12 closest throughout and `r=r12=g1` at every time | external analysis (continuity, connectedness, an open-and-closed set argument). Only the pointwise scalar consequence at a time with `r12=g1` is kept (H312-49, H312-50) |
| D-VEL | the velocity decomposition `v1=-beta*u-(gamma/K)*V`, `v2=alpha*u-(gamma/K)*V`, `v3=V/K` and `|v_i|<=|u|+|V|` for every body | requires the Jacobi velocity transform (D-JACOBI) and the vector triangle inequality; no scalar antecedent isolates it. Claim (i)'s body-speed clause is therefore uncovered |
| D-PREFIX | the safe-prefix hypotheses: every gap `>=1` on `[0,t1]`, and pair 12 closest at time 0 | these are hypotheses of the child's lemma, not conclusions. They enter H312-15 and H312-32 as antecedents (the floor) and H312-49 as the launch label; nothing derives them |
| D-HYP | the parameter hypotheses `p>0`, `p<p0`, `e=eta*p**2<=1/4`, `|L|=rho*sqrt(K)/p` | inputs of the lemma, not proved. `p<p0` is consumed in H312-11; `p>0` and the `E`,`L` values are antecedents |
| D-FLOAT | the comparison of the energy and spin formulas with a random triple to 15 digits | numerical evidence / float run, explicitly "a guess, not a proof" in the child |
| D-SOURCE | notes 95, 99, 101, 183, 184, named and read by the child for units and definitions | cited hand sources; not read in this extraction, and nothing in the eligible rows rests on them |
| D-UNEQ | the correction that unequal inner masses are not needed, and that `E` near `-1/2` from below is not used | scope remarks; the eligible rows already use only `E<=-1/4`, and the sign rows hold for all positive masses |
| D-FLOOR-F | section 5b, a floor `f!=1` with `W=(1+lambda)/f` and the redefined `c2` | hand remark, "not in the program", a generalisation outside the exact claim; no program check |
| D-SHARP | section 4's sharper constants `T<=1/2+lambda+e`, `g1<=(1+lambda)/(1/2-e)`, and the corrections list | remarks and optional sharpening; not part of the exact claim's obligations |
| D-SCOPE | section 6: the compact band (`R p**2` large, `-rho B/p**2`) and any upper bound on `R` | explicitly not given by the child; outside this claim |
| D-A06 | `A06` (FTC2 / definite integrals) | ineligible by the round rule; not used anywhere in this child |
| D-A15 | `A15` (symbolic trigonometry / `pi`) | ineligible by the round rule; not used anywhere in this child (no angle appears) |
| D-WAVE | wave-integral composition or phase averaging | ineligible by the round rule; not used anywhere in this child |

The definition of `c2` via nested square roots is a naming convention, not a proved claim: H312-10
records the positive-square relation the rows use. The child's three `sorry` in the program are
exactly D-JACOBI, D-TRI and D-CONT, and `--sorries` on the child lists those three.

## What this does and does not do

This is a mechanical decomposition of `h312-closest-pair-trap`, not a proof of it and not a proof of
`H1`. It isolates 60 eligible algebra, order, substitution and quotient/remainder obligations. Parts
(i), (ii), (iii) and (iv) are fully covered by scalar rows given the geometric antecedents
`|L|<=D*(x+rho*y)`, `g3<=g1+g2`, `r13<=R+beta*r`, `r23<=R+alpha*r` and the pointwise label
`r12=g1`. The body-speed clause of (i) (D-VEL) and the constancy of the pair label across the prefix
(D-CONT) are not covered. The Jacobi identification, the spin geometry and the gap triangle
inequality remain unproved, read-only joins; the parameter hypotheses remain inputs. No existing
file was edited and no chemlean program was written for this extraction. `--sorries` on
`general_theorem.chem.py` is unchanged.
