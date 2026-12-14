# m1-extract-s2-exit-margin-lipschitz: mechanical micro-ledger for child s2-exit-margin-lipschitz under parent S2

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`s2-exit-margin-lipschitz` of parent `S2` (`LEAF_B.md` row `S2`: "An admitted inward crossing,
or the initial compact state ... Return a valid certificate for the next launch. A transfer must
use the new Jacobi variables."). It is read-only: no existing leaf, program or ledger is edited,
and no proof program is written. It extracts only elementary obligations that current chemlean
could check as exact algebra, order, substitution, or quotient/remainder steps. Nothing here
closes `S2`, and no row is a self-declared strict closure.

## Sources read

- [`s2-exit-margin-lipschitz.md`](s2-exit-margin-lipschitz.md) and
  [`s2-exit-margin-lipschitz.chem.py`](s2-exit-margin-lipschitz.chem.py), the whole child.
- [`s2-jacobi-change-map.md`](s2-jacobi-change-map.md), the directly linked dependency: rows `a`,
  `a2`, `b`, `c`, the metric identity, and the spectral-norm constant.
- [`m0-pair-floor-from-spin.md`](m0-pair-floor-from-spin.md), the directly linked dependency: the
  floor `s^2/(2 kappa)` and its reading of `s_ab, n_ab, k_ab`.
- [`m1-micro-inventory.md`](m1-micro-inventory.md), which records the child's status: "S2 leaf;
  non-strict".
- `LEAF_B.md` row `S2`. Not read: notes 93 and 108 (the child marks them "not read ... nothing
  rests on them").

No other leaf was opened. The child's own three corrections (section 1), its H-A/H-label gaps
(section 6) and its float run (section 8) are accounted for below.

## The exact remaining claim

The child is **proved-conditional**: the algebra of the constants is written, and one chemlean
`sorry` (`the_gradient_bound_and_the_mean_value_inequality`) stands for the gradient formulas and
the mean value inequality. Four hypotheses sit outside the proof (H-box, H-vel, H-label, H-A), and
`A(x)` is not defined in the repo. The claim to split is one statement:

> Let `K` be convex with centre `c` and radius `w`, `K` inside the closed ball `B(c,w)`. On `K`
> the gaps lie in `[d, Delta]`, the velocities satisfy `|v_ab| <= V_ab`, the far label is fixed,
> and the set `Sigma_A` of required section values is fixed. With the five margin components
> `j_0(z) = E_pair(z) - E - theta_E`, `j_ab(z) = |r_ab x v_ab|^2/(2 kappa_ab) - theta_ab`,
> `j_R(z) = dist(|Y|,Sigma_A) - theta_R`, and `mu = min` of the five, then each `j_a` is
> `L_a`-Lipschitz with `L_E, L_f, L_R` as in the child's section 3, `mu` is `Lip_j = max_a L_a`
> Lipschitz, and if `mu_low <= mu(c)` with `mu_low > Lip_j w` then `mu(z) > 0` on `K`, with the
> per-component form `j_a(c) > L_a w => j_a(z) > 0`.

The coverage map shows every case. Eligible rows are the self-contained algebra and order steps.
The mean value inequality, the gradient formulas themselves, the vector/space joins, the
per-pair kinetic decomposition, `A(x)`, the interval arithmetic, and the float run are DROPPED.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar or geometric hypotheses and whose one step is finite algebra, order,
substitution, or quotient/remainder, with no cited source, no read-only join, no external
analysis, no numerical evidence, and no use of `A06`, `A15` or wave-integral composition. A
desired conclusion is never written as a hypothesis: where a row uses a gradient bound it names
the declared algebra, and where a row uses "each `j_a` is Lipschitz" (the min step) that premise
is the antecedent of a genuine implication, not the conclusion. `A06`/`A15`/wave are absent from
this child; they are named as dropped for completeness.

## Notation

Masses `mi,mj,mk>0`; `kap=mi+mj`, `kapp=mi+mk`, `M=mi+mj+mk`; `P=mi mj+mi mk+mj mk`; `m_min` the
least mass. For a pair `ab`: `n_ab=ma mb/(ma+mb)`, `k_ab=ma mb`, `kappa_ab=ma+mb`, row
coefficients `(alpha,beta)` and `c_ab^2=alpha^2+beta^2`. Rows `(1,0)`, `(a,1)`, `(-a2,1)` with
`a=mj/kap, a2=mi/kap`; the `R`-row `(b,-c)` with `b=mi M/(kap kapp), c=mk/kapp`. States are in the
plane (`D_s=2`) for the exact rows; the space case is the vector join `D-LAG`. `vv=|v|^2`,
`rr=|r|^2`, `r4=rr^2=|r|^4`, `Delta` the gap upper bound, `V` the velocity bound, `d>0` the gap
floor. `Ld = L*a` is a product of a Lipschitz constant and a distance.

## Eligible ledger (S2X-01 to S2X-40, dependency order)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| S2X-01 | `ma>0`, `mb>0`, `n=ma*mb/(ma+mb)` | `n>0` | positive product over positive sum |
| S2X-02 | `ma>0`, `mb>0`, `n=ma*mb/(ma+mb)` | `1/n = 1/ma + 1/mb` | invert and split `(ma+mb)/(ma mb)` |
| S2X-03 | `ma>0`, `mb>0`, `n=ma*mb/(ma+mb)`, `k=ma*mb` | `n/k = 1/(ma+mb)` | cancel `ma mb` (chem `the_pair_floor_has_the_inverse_total_mass`) |
| S2X-04 | `m_min>0`, `m_min<=ma`, `m_min<=mb` | `1/ma + 1/mb <= 2/m_min` | two reciprocal comparisons of positives, added |
| S2X-05 | `ma>0`, `mb>0`, `m_min>0`, `m_min<=ma,mb`, `n=ma*mb/(ma+mb)` | `1/n <= 2/m_min` | S2X-02 then S2X-04 |
| S2X-06 | `mi,mj,mk>0`, `P=mi*mj+mi*mk+mj*mk` | `P>0` | three positive products, summed |
| S2X-07 | `mi>0`, `mj>0`, `a=mj/(mi+mj)` | `0<a<1` | `0<mj<mi+mj`, divide by the positive sum |
| S2X-08 | `mi>0`, `mj>0`, `a=mj/(mi+mj)` | `1+a^2 <= 2` | `a<1` from S2X-07 gives `a^2<1` (chem `every_row_of_the_change_has_norm_squared_at_most_two`) |
| S2X-09 | `mi>0`, `mj>0`, `a2=mi/(mi+mj)` | `1+a2^2 <= 2` | as S2X-08 with `a2<1` |
| S2X-10 | `mi,mj,mk>0`, `M=mi+mj+mk`, `kap=mi+mj`, `kapp=mi+mk`, `b=mi*M/(kap*kapp)`, `c=mk/kapp` | `b^2+c^2 < 2` | `kap*kapp-mi*M=mj*mk>0` gives `b<1`; `c<1`; sum `<2` (chem `every_row...`, `b_is_at_most_one...`) |
| S2X-11 | `n>0`, `f>=0`, `u,V` reals | `n*u^2 <= n*u^2 + f*V^2` | add the nonnegative `f*V^2` (chem `one_pair_kinetic_energy_is_at_most_all_of_it`) |
| S2X-12 | `H<=0`, `U>=0`, `2T=2*(H+U)` | `2T <= 2U` | `H+U<=U`; multiply by `2` |
| S2X-13 | `d>0`, `rij>=d`, `rik>=d`, `rjk>=d`, `U=mi*mj/rij+mi*mk/rik+mj*mk/rjk`, `P=mi*mj+mi*mk+mj*mk` | `U <= P/d` | each `1/r_ab<=1/d`, multiply by positive masses, sum |
| S2X-14 | `n>0`, `d>0`, `P>0`, `vv>=0`, `n*vv <= 2P/d` | `vv <= 2P/(n*d)` | divide by `n>0` |
| S2X-15 | `n>0`, `m_min>0`, `d>0`, `P>0`, `vv>=0`, `vv<=2P/(n*d)`, `1/n<=2/m_min` | `vv <= 4P/(m_min*d)` | `vv <= (2P/d)(1/n) <= (2P/d)(2/m_min)`, `2P/d>=0` |
| S2X-16 | `kappa>0`, `m_min>0`, `m_min<=kappa` | `1/kappa <= 1/m_min` | reciprocal of positives reverses the order |
| S2X-17 | reals `al,be,n,vv` | `al^2*n^2*vv + be^2*n^2*vv = (al^2+be^2)*n^2*vv` | factor `n^2*vv` |
| S2X-18 | reals `al,be,k`, `r4>0` | `al^2*k^2/r4 + be^2*k^2/r4 = (al^2+be^2)*k^2/r4` | factor `k^2/r4` |
| S2X-19 | `c2>=0`, `0<=A<=A'`, `0<=B<=B'` | `c2*(A+B) <= c2*(A'+B')` | add termwise, multiply by `c2>=0` |
| S2X-20 | `n>0`, `k>0`, `r>=d>0`, `0<=vv<=V2` | `n*vv + k^2/r^4 <= n*V2 + k^2/d^4` | `n*vv<=n*V2`; `r^4>=d^4>0` gives `k^2/r^4<=k^2/d^4`; add |
| S2X-21 | `c2>=0`, `n>0`, `k>0`, `r>=d>0`, `0<=vv<=V2` | `c2*(n*vv + k^2/r^4) <= c2*(n*V2 + k^2/d^4)` | S2X-20 then S2X-19 |
| S2X-22 | reals `r1,r2,v1,v2` | `(r1*v2-r2*v1)^2 <= (r1^2+r2^2)*(v1^2+v2^2)` | Lagrange identity minus the square `(r1*v1+r2*v2)^2` (chem `lagrange_identity_in_the_plane`) |
| S2X-23 | `0<=r2`, `0<=v2`, `r2<=D2`, `v2<=V2` | `r2*v2 <= D2*V2` | monotone product of nonnegatives |
| S2X-24 | reals `al,be,p,q` | `(al*p+be*q)^2 <= (al^2+be^2)*(p^2+q^2)` | two-term Cauchy-Schwarz: identity minus `(al*q-be*p)^2` (chem `cauchy_schwarz_for_two_terms`) |
| S2X-25 | reals `rr,vv,s1,s2,dz` with `0<=rr,vv,s1,s2`, `dz=s1^2+s2^2` | `(sqrt(vv)*s1+sqrt(rr)*s2)^2 <= (rr+vv)*dz` | S2X-24 with `al=sqrt(vv)`, `be=sqrt(rr)`, `p=s1`, `q=s2` |
| S2X-26 | `A,B,C,D>=0`, `A<=B`, `C<=D` | `A*C <= B*D` | monotone product (multiply the two bounds) |
| S2X-27 | `c,w,Dv,Vv,rr,vv,dz>=0`; `w<=Dv*Vv`; `rr<=Dv^2`; `vv<=Vv^2`; `(sqrt(vv)*s1+sqrt(rr)*s2) <= sqrt(dz)*sqrt(rr+vv)` | `2*c*w*(sqrt(vv)*s1+sqrt(rr)*s2) <= 2*c*Dv*Vv*sqrt(Dv^2+Vv^2)*sqrt(dz)` | `w<=Dv*Vv`; `rr+vv<=Dv^2+Vv^2` gives `sqrt(rr+vv)<=sqrt(Dv^2+Vv^2)`; multiply the nonneg bounds (S2X-26 twice) |
| S2X-28 | `kappa>0`; `L_G=c*Dv*Vv*sqrt(Dv^2+Vv^2)`; `|grad G|<=L_G`; `j_f=G/(2*kappa)` | the Lipschitz constant of `j_f` is `L_G/(2*kappa) = c*Dv*Vv*sqrt(Dv^2+Vv^2)/kappa` | divide the bound by `2*kappa>0` |
| S2X-29 | reals `a,b` | `\| \|a\|-\|b\| \| <= \|a-b\|` | reverse triangle for the scalar absolute value; cases on the signs of `a,b` |
| S2X-30 | reals `a,b,c,d`, `Ld>=0`; `a<=b`, `c<=d`, `\|a-c\|<=Ld` | `\|a-c\|<=Ld` (the `min`s are `a` and `c`) | identify `min(a,b)=a`, `min(c,d)=c`; hypothesis |
| S2X-31 | reals `a,b,c,d`, `Ld>=0`; `a<=b`, `d<c`, `\|a-c\|<=Ld`, `\|b-d\|<=Ld` | `\|a-d\|<=Ld` (the `min`s are `a` and `d`) | `a-d<=b-d<=\|b-d\|` and `d-a<=c-a<=\|a-c\|`, so `\|a-d\|<=Ld` |
| S2X-32 | reals `j_1..j_5`, `j'_1..j'_5`, `d>=0`, `L>=0`; `\|j_i-j'_i\|<=L*d` for each `i` | `\|min_i j_i - min_i j'_i\| <= L*d` | repeated two-term case split S2X-30/S2X-31 over the finite orderings, then the `L*d` bound |
| S2X-33 | reals `a<=a'`, `b<=b'`, `c<=c'` | `max(a,b,c) <= max(a',b',c')` | case on which term is the maximum |
| S2X-34 | `L>=0`, `w>=0`, `jc>L*w`, `jx>=jc-L*w` | `jx>0` | `jx >= jc-L*w > 0` (chem `a_margin_at_the_centre_beyond_the_loss_is_a_margin_at_every_point`) |
| S2X-35 | `L>=0`, `0<=d0<=w`, `jx>=jc-L*d0` | `jx>=jc-L*w` | `L*d0<=L*w`; subtract from both sides |
| S2X-36 | `mu_low<=mu0`, `mu>=mu0-Lip*w`, `mu_low-Lip*w>0` | `mu>0` | `mu>=mu0-Lip*w>=mu_low-Lip*w>0` |
| S2X-37 | `z in K`, `K` inside the closed ball `B(z0,w)` | `\|z-z0\|<=w` | unpack the ball containment |
| S2X-38 | `jc>L_a*w`, `j_a(z)>=jc-L_a*\|z-z0\|`, `\|z-z0\|<=w`, `L_a>=0` | `j_a(z)>0` | S2X-35 then S2X-34 |
| S2X-39 | `0<=c<=sqrt(2)`, `A>=0` | `c*A <= sqrt(2)*A` | multiply the coefficient bound by `A>=0` |
| S2X-40 | `y>=0` | `2*y <= 1+y^2` | `(y-1)^2>=0`; with `y=sqrt(x)` this is `sqrt(x)<=(1+x)/2` |

Rows S2X-30 to S2X-32 carry a `min`; chemlean has no `min` constructor, so each case is a
separate `if` branch (the finite orderings). The value is never a hypothesis: the premises are the
component bounds `|j_i-j'_i|<=L*d`, exactly the antecedent supplied (in the intended route) by the
per-component Lipschitz rows, not the `mu` conclusion.

## Coverage of every case of the child's claim

| Case of the child's claim | Covered by | Status |
| --- | --- | --- |
| E_pair constant `L_E`, pair `(i,j)` | S2X-17, S2X-19, S2X-20, S2X-21, S2X-39 | norm-of-declared-gradient algebra complete; the gradient formula itself is `D-GRAD` |
| E_pair constant, pair `(i,k)` row `(a,1)` | S2X-08 | row norm `c_ik^2=1+a^2<=2`; per-pair gradient/velocity identification `D-PAIR` |
| E_pair constant, pair `(j,k)` row `(-a2,1)` | S2X-09 | `c_jk^2=1+a2^2<=2`; `D-PAIR` |
| Floor constant `L_f`, every pair | S2X-22..S2X-28 | plane pieces exact; space cross-product/Lagrange join `D-LAG`; gradient of `G` is `D-GRAD` |
| `R` constant `L_R=1`, scalar absolute value | S2X-29 | scalar reverse triangle; the vector norm `\|Y\|` and `dist(|Y|,Sigma_A)` reading is `D-DIST` |
| `mu` is a minimum of five, `Lip_j=max_a L_a` | S2X-32, S2X-33 | finite min/max order complete; needs the per-component Lipschitz premise |
| Box lemma, `mu` version | S2X-34, S2X-35, S2X-36, S2X-37 | pure order; `K` convex/ball is `D-BOX` |
| Box lemma, per-component version | S2X-38 | pure order |
| Velocity bound `V_ab^2<=4P/(m_min d)` | S2X-01, S2X-05, S2X-06, S2X-11..S2X-16 | derivation from `2T<=2U` exact; `H<=0` on `K` is `D-VEL0`; per-pair kinetic decomposition is `D-KIN` |
| Final bound as `max(...)`, polynomial in `1/d`, `Delta`, `1/m_min` | S2X-39, S2X-40, S2X-33 | coefficient and `sqrt(x)<=(1+x)/2` steps exact |
| Plane `D_s=2` | S2X-22, S2X-24 | exact component algebra |
| Space `D_s=3` | none | the vector case is the read join `D-LAG` |
| Degenerate boundaries `\|r_ab\|=d`, `\|r_ab\|=Delta`, `\|v_ab\|=V` | S2X-20, S2X-23, S2X-27 | all rows use `<=`, so equality is included; no strictness is needed |
| Changed Jacobi pair (section 5), direct route | S2X-08 | `c_ik<=sqrt2`; the spectral-norm route `sigma_1<=2` is `D-SPEC` |
| Changed Jacobi pair, weighted-norm transfer | none | `D-NORM` (read join / structural remark) |
| `H-A`, `A(x)` undefined | none | `D-A` |
| `H-label`, far label fixed on `K` | none | `D-LABEL` |
| `H-box`, gaps in `[d,Delta]` on a box | none | `D-BOX` (interval arithmetic, structural input) |
| Float evidence (section 8) | none | `D-FLOAT` |
| Section 7 scope (one launch; M1 open) | none | `D-SCOPE` |

No case of the child's claim is omitted: each case either has eligible rows above or its
non-mechanical part appears in DROPPED with a reason. The passage from `L_E,L_f,L_R` to the
Lipschitz constants themselves is `D-MVT`, so the rows do **not** close the child's theorem.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D-MVT | the mean value inequality `\|F(z)-F(z')\|<=sup\|grad F\|\|z-z'\|` on the convex `K`, and that each component is `C^1` where gaps `>=d` | external analysis (one-variable mean value theorem on a segment). This is exactly the child's `sorry` `the_gradient_bound_and_the_mean_value_inequality`. The rows keep only the gradient-norm algebra, never the passage to a Lipschitz constant |
| D-GRAD | the gradient formulas `grad E_pair = (alpha n v, beta n v, alpha k r/\|r\|^3, beta k r/\|r\|^3)` and `grad \|r x v\|^2` | differentiation, calculus by hand; chemlean has no derivative rule. S2X-17..S2X-28 take the squared-gradient algebra, not the derivative |
| D-LAG | Lagrange identity in space `\|r x v\|^2+(r.v)^2=\|r\|^2\|v\|^2`, and the bilinear/triangle bound of the cross product `\|B(dr,v)+B(r,dv)\|<=\|dr\|\|v\|+\|r\|\|dv\|` | read join: the child states the plane case is a component identity and "in space read by hand". Only the plane component rows S2X-22, S2X-24 survive |
| D-KIN | per-pair kinetic decomposition `n_ab\|v_ab\|^2<=2T` for the pairs `(i,k)` and `(j,k)`, and `2T=n\|u\|^2+f\|V\|^2` reading | read join to the Jacobi metric identity; physico-geometric identification of a pair's relative kinetic energy with part of the total. S2X-11 keeps only the scalar `n u^2<=n u^2+f V^2` for the base pair |
| D-DIST | `\| \|Y\|-\|Y'\|\| <= \|Y-Y'\|` for the vector norm, and that `dist(.,Sigma_A)` is 1-Lipschitz for a nonempty set | reads the Euclidean norm and an infimum over a set: an unproved read-only join plus a limit. S2X-29 keeps only the scalar reverse triangle |
| D-PAIR | that the rows `(a,1)`, `(-a2,1)`, `(b,-c)` give the gaps and `R'` for the primed pairs | read join: identifies the row-norm algebra with the physical pair (Jacobi file's polarisation/position formulas). S2X-08, S2X-09, S2X-10 keep the pure row-norm inequalities |
| D-SPEC | the spectral norm `sigma_1<=phi<=2` of `A`, `F^2<=4`, monotonicity of `sigma_1` in `F^2`, and "the two routes agree" | read join: the singular-value formula, the identification of `\|A(x)I_d\|` with `sigma_1`, and the monotone step are by hand in the Jacobi leaf. Only `c_ik<=sqrt2` (S2X-08) survives |
| D-NORM | conversion between the weighted norm `n\|q\|^2+f\|Y\|^2` and the plain Euclidean norm on a ball | read join / structural remark; the constants are stated in the plain norm and no weighted version is claimed |
| D-A | `A(x)` and the hypothesis H-A that the required section values form a fixed set `Sigma_A` | `A(x)` is undefined in the repo; H-A is a structural hypothesis, an unproved read-only join. S2X-29..S2X-38 speak only about the scalar `j_R` and the ball, never about `A` |
| D-LABEL | H-label: the far-body label is the same at every point of `K` | structural hypothesis (the hysteresis rule), not an implication; a read join to `s2-transversal-exit-section.md` |
| D-BOX | H-box on an enclosure: interval arithmetic proving every gap `>=d` and `<=Delta`, and that `K` is convex and inside `B(c,w)` | structural input and interval arithmetic; the rows take the gap bounds and convex/ball containment as antecedents (S2X-13, S2X-20, S2X-37) |
| D-VEL0 | H-vel: that `H<=0` holds on all of `K` (the child's "thin box" check `H(z)<=E+Lip_H w`) | dynamical/external check not carried out in the child. S2X-12 takes `H<=0` as an explicit antecedent |
| D-FLOAT | the 200,000-draw random search (section 8), gradients by central differences | numerical evidence, a guess only; decides nothing |
| D-SCOPE | section 7 ("closes one launch; M1 stays open"), the note-93/108 quoted divergent-sum remark, and "the constants are not sharp" | scope and external-reading statements, not implications; M1 is a separate open obligation |
| D-SELECT | which thresholds `theta` and which pairs enter the certificate, and `E_pair` for another pair as the `j_0` slot | join by reading the task text against `the_end_state.chem.py`; structural choice, not algebra. Constants are threshold-independent, so no row needs `theta` |
| D-A06 | `A06` (FTC2 / definite integrals) | ineligible by the round rule; this child uses no integral atom |
| D-A15 | `A15` (symbolic trigonometry / `pi`) | ineligible by the round rule; this child uses no trigonometric atom |
| D-WAVE | wave-integral composition or phase averaging | ineligible by the round rule; not used anywhere in this child |

## Boundary

This is a mechanical decomposition of `s2-exit-margin-lipschitz`, not a proof of it and not a proof
of `S2`. It isolates 40 eligible algebra and order obligations, does not prove that any `j_a` is
Lipschitz (that needs `D-MVT` and `D-GRAD`), does not prove the gradient formulas, does not supply
`H-box`, `H-vel`, `H-label` or `H-A`, and handles the space case and the per-pair kinetic
decomposition only as dropped joins. The child's single `sorry` (`D-MVT`) and the four structural
hypotheses remain open, unweakened. No existing file was edited and no chemlean program was
written for this extraction. `--sorries` on `general_theorem.chem.py` is unchanged; the sole parent
`sorry` remains `what_is_left_is_open`.
