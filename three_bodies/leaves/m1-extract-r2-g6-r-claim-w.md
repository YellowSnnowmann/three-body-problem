# m1-extract-r2-g6-r-claim-w: mechanical micro-ledger for child `r2-g6-r-claim-w` under parent R

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`r2-g6-r-claim-w` ("R canonical child Claim W; non-circular departure open", per
[`m1-micro-inventory.md`](m1-micro-inventory.md)) under parent **R**. It is read-only: no
existing leaf, program or ledger is edited, and no proof program is written. It extracts only
elementary obligations that current chemlean could check as exact algebra, order, substitution,
or quotient/remainder. Nothing here closes `r2-g6-r-claim-w`, `R`, or `M0`, and no row is a
self-declared strict closure.

**Sources, and read status.**

- Read in full: [`b4-r-return-certificate-obstructions-w-torus-wall.md`](b4-r-return-certificate-obstructions-w-torus-wall.md)
  and its [`.chem.py`](b4-r-return-certificate-obstructions-w-torus-wall.chem.py) (the child's own
  leaf: Theorem V, T, N, N1, N2, R-impossibility, 7.1, 7.1', 7.2, the arithmetic no-gos, the
  finite models, and the six named `sorry`s).
- Read to understand the blockers (direct dependencies the child takes as given), not as a source
  of any eligible proof: [`b4-r-return-hit-closure-test.md`](b4-r-return-hit-closure-test.md) (the
  parent for W; Theorems R, W, D, I and their finite topology models) and
  [`b4-r-return-exact-torus-or-wall.md`](b4-r-return-exact-torus-or-wall.md) (the parent for Q;
  the three-outcome reduction, the two no-gos, the orbit closure).
- Not read, not used: the Herman ICM note, the dimension-theory, Bruns/Poincaré, KAM and
  subharmonicity sources, and the six named `sorry`s. No eligible row rests on them.

**Eligibility rule.** A piece is eligible only if it is a single self-contained implication whose
antecedents are explicit scalar, finite-set or boolean hypotheses and whose one step is finite
algebra, order, substitution, or quotient/remainder, with no field theory, no `A06` (FTC2), no
`A15` (symbolic trigonometry), no wave-integral composition, no cited source, no unproved read-only
join, no external analysis and no numerical evidence. A scalar or geometric hypothesis is admitted
only when it is the exact antecedent of the implication; no desired conclusion is hidden as a
hypothesis. Weakening a conclusion, widening a bound, or assuming the target is not done.

## The exact remaining claim

At the prescribed exact rational compact-tail start `x0` the child states one lemma with two open
halves (leaf sections 1-7):

> **(W)** Decide hypothesis W: does `closure(Hit)` meet `{g > 0}`?
> **(Q)** Produce **(Q-torus)** a proved invariant torus through `x0`, **or** **(Q-wall)** a compact
> invariant hypersurface of the level inside `{gmin >= d'}` separating the level component, with
> `x0` on the confined side; a strict barrier is impossible.

The child also proves and re-derives the sound structural statements that frame these halves:
Theorem V (the compact-tail conclusion is membership `x0 in R(d,S1)`, an invariant-set but not a
finite certificate), Theorem T (collision times escape at a W-witness), Theorem N and N1/N2 (the
open floored region avoids `closure(Hit)`; a W-witness is on `bd R`), Theorem R-impossibility (no
robust/open certificate accepts a W-witness), Theorem 7.1 and Corollary 7.1' (a wall exists iff
`int R != empty`; it confines `x0` iff `x0 in int R`), and 7.2 (no strict barrier). Deciding W and
one constructive branch for `x0` remain open; the eligible rows below are only the finite
algebra/order/set/boolean cores.

## Case coverage of the child's claim

Every case below is either assigned eligible rows or entered in DROPPED. No case is omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C0 | The prescribed exact rational start and its positive floor | RW-01 to RW-03 |
| C1 | W true (a safe start in `closure(Hit)`) | decision dropped (D1); the finite non-decision model is RW-20, RW-21 |
| C2 | W false (`closure(Hit)` misses `{g > 0}`) | decision dropped (D1); same finite models RW-20, RW-21 |
| C3 | W-witness structure: collision times escape (Theorem T) | scalar/boolean cores RW-17 to RW-19; the topological theorem dropped (D2) |
| C4 | Invariant-set certificate `R` (Theorem V) | membership/fat tables RW-23 to RW-26; the flow statement dropped (D5, D6) |
| C5 | (Q-torus): rational frequency, golden worst-case, rational anchor arithmetic | RW-04 to RW-16; KAM, anchor and reversibility dropped (D13, D14) |
| C6 | (Q-wall): wall exists iff `int R != empty` | finite table RW-28; Liouville/Herman dropped (D8, D9, D15) |
| C7 | Wall confines `x0` iff `x0 in int R`; no wall confines a W-witness | RW-23, RW-24, RW-28; the analytic proof dropped (D9) |
| C8 | (closure): the orbit closure is the smallest certificate | RW-31, RW-32; a finite description of `K0` dropped (D18) |
| C9 | Robust (open, finite-precision) versus exact certificate (R-impossibility) | finite table RW-27; the reading argument and Theorem N on `M` dropped (D7) |
| C10 | The three named outcomes are sound and not exhaustive (fourth object `R`) | truth tables RW-29, RW-30; the dynamical soundness dropped (D10) |
| C11 | A strict barrier is impossible | finite boolean core RW-28; Liouville invariance both ways dropped (D10) |
| C12 | The algebraic no-go: tori cannot separate, the wall must be non-algebraic | dimension arithmetic RW-33; J2/J4/J5 dropped (D11, D12) |
| C13 | Start in `int R` versus on `bd R` | RW-23, RW-24, RW-27 |
| C14 | W true versus W false is not decided by thinness/codimension data | RW-20, RW-21 |

## Eligible ledger (RW-01 to RW-33, dependency order)

Legend: `Q` rational; all `x`,`y`,`z`,`a`,`b`,`c` integers unless stated; `sq(p,r)` and `q_ab`
are squared distances; `cl`, `int`, `bd` are closure, interior, boundary. Each row is one step;
no row needs a new proof rule, a source, a join or a float.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| RW-01 | `q1=(0,0)`, `q2=(2,0)`, `q3=(0,3/2)` in `Q^2`; `q_ab=(x_a-x_b)^2+(y_a-y_b)^2` | `q_12=4`, `q_13=9/4`, `q_23=25/4` | substitute the coordinates and evaluate rational squares |
| RW-02 | `q1,q2,q3` as RW-01; `a2=(x2-x1)(y3-y1)-(x3-x1)(y2-y1)` | `a2=3 != 0`, so the configuration is non-collinear | substitute and evaluate; zero signed double area is exactly collinearity |
| RW-03 | squared gaps `{4, 9/4, 25/4}`; `gmin=min{2,3/2,5/2}` (nonnegative roots) | `gmin=3/2>0` | compare `3/2<2<5/2`, take the min; `sqrt(9/4)=3/2` as `3/2>=0` |
| RW-04 | integers `a,b,c`; `omega=(a,b,c)`; `k=(b,-a,0)` | `k.omega = ba+(-a)b+0c = 0` | expand the dot product bilinearly |
| RW-05 | nonzero integer `omega=(a,b,c)`; if `(a,b)!=(0,0)` use RW-04, if `a=b=0` use `k=(1,0,0)` | there is a nonzero integer `k` with `k.omega=0` | case split on `(a,b)=(0,0)`; substitute each `k` |
| RW-06 | rational `omega!=0`; `gamma>0`; `tau>=0`; clear denominators to integer `omega'`; RW-05 gives `k` | `|k.omega|=0 < gamma/|k|^tau`, so `omega` is not `(gamma,tau)`-Diophantine | substitute `k.omega=0`; `gamma>0` and `|k|>=1` make the right side positive; `0>=positive` is false |
| RW-07 | `F(0)=0`, `F(1)=1`, `F(2)=1` | `F(0)F(2)-F(1)^2 = -1 = (-1)^1` | substitute and evaluate |
| RW-08 | Fibonacci recurrence `F(n+1)=F(n)+F(n-1)`; Cassini at `n` | Cassini at `n+1`: `F(n)F(n+2)-F(n+1)^2=(-1)^(n+1)` | substitute `F(n+2)=F(n+1)+F(n)`, `F(n+1)=F(n)+F(n-1)`; the polynomial equals `-(F(n-1)F(n+1)-F(n)^2)` |
| RW-09 | `q(0)=q(1)=1`, `q(n+1)=q(n)+q(n-1)`; `F` the Fibonacci sequence | `q(n)=F(n+1)` for all `n>=0` | induction: base `q(0)=1=F(1)`, `q(1)=1=F(2)`; the recurrences agree |
| RW-10 | residues `r,s in {0,1,2,3}` | `(r^2+s^2) mod 4 in {0,1,2}`, never `3` | enumerate the 16 residue pairs |
| RW-11 | integers `x,y,z`; `x^2+y^2=3z^2` | `z` is even | mod 4: a odd `z` gives right side `3`; left side is in `{0,1,2}` by RW-10, contradiction |
| RW-12 | integers `x,y,z`; `x^2+y^2=3z^2`; `z` even | `x` and `y` are both even | `3z^2 = 0 mod 4`; a sum of two `0/1` squares is `0 mod 4` only if both are `0` |
| RW-13 | rational solution `(p/q, r/q)` of `X^2+Y^2=3`; `z=q!=0`; `x=p`, `y=r` | integers `x,y,z` with `x^2+y^2=3z^2` and `z!=0` | multiply the rational identity by `q^2` |
| RW-14 | integers `x,y,z` with `x^2+y^2=3z^2`, `z!=0`; `g=gcd(x,y,z)`; `x'=x/g`, etc. | a primitive solution `x'^2+y'^2=3z'^2` with `z'!=0`, `gcd(x',y',z')=1` | divide the homogeneous identity by `g^2` |
| RW-15 | integers `x,y,z` with `x^2+y^2=3z^2`, `z!=0`, `gcd(x,y,z)=1` | contradiction | RW-11 gives `z` even, RW-12 gives `x,y` even, so `2` divides `gcd`, contradicting `gcd=1` |
| RW-16 | a rational solution of `X^2+Y^2=3` | `X^2+Y^2=3` has no rational solution | chain RW-13, RW-14, RW-15; a rational solution forces a primitive integer one, which is impossible |
| RW-17 | `c=1/2`, `T*=100`, integer `n>=1`, `tau_n=T*+1/n`, `err_n=1/n`, `gap_*(s)=c+|s-T*|` | `gap_*(tau_n)-err_n = c = 1/2 > 0` for every `n>=1` | substitute `|tau_n-T*|=1/n`; `(c+1/n)-1/n=c`; `c>0` |
| RW-18 | reals `a,L`; `a=0`; `a>=L`; `L>0` | contradiction (no real satisfies all three) | chain `0 = a >= L > 0` |
| RW-19 | propositions `B` (time bounded by `T`), `S` (safe limit `g(z)>0`), `W` (W-witness); `W=>S`, `B=>not W` | over `(B,S,W)` the only witness rows have `not B`; `W` requires unbounded time | enumerate the 8 truth rows under the two implications |
| RW-20 | `X={0,1,2}`, `Hit={1,2}`, `safe={0}`; `T1` indiscrete `{empty,X}`, `T2` discrete; `cl`=smallest closed superset | `cl_T1(Hit)&safe={0}` (`W` true); `cl_T2(Hit)&safe=empty` (`W` false); both have `Hit` a proper thin subset | compute the two closures and intersect; finite enumeration |
| RW-21 | as RW-20; `bd(S)=S\int(S)`; `{g=0}=X\safe` | `W <=> cl(Hit)&bd{g>0} != empty` in both models, and `bd{g>0}={g>0}&cl{g=0}` | finite set computation in each topology |
| RW-22 | `X={0,1,2,3}`, the 16-subset closure table `_CLOSURE` | `cl(empty)=empty`; `A<=cl(A)`; `cl(cl(A))=cl(A)`; `cl(A|B)=cl(A)|cl(B)` for all subsets | enumerate the 16 subsets and 256 pairs |
| RW-23 | `R={0,1,2}`, `Hit={3}`, `cl` as RW-22, `int R=X\cl(X\R)` | `cl(R)=R`, `R&Hit=empty`, `int R={0,1}`, `cl(Hit)={2,3}`, `int R&cl(Hit)=empty` | finite set computation |
| RW-24 | RW-23 model; `gap=1` on `{0,1,2}`, `gap(3)=0`; `phi(0)=1,phi(1)=2,phi(2)=2,phi(3)=3`; `g`=min over the orbit | `{g>0}={0,1,2}`; witnesses `cl(Hit)&{g>0}={2}`; `bd R={2}`; witnesses `<= bd R` | iterate the finite map and take the min; set comparison |
| RW-25 | `R={0,1,2}`, `phi` as RW-24, `z=2` | `R` closed and forward invariant; `int R={0,1}!=empty`; `z in R&cl({3})`; `z in bd R`; `z not in int R` | finite checks: closure, the three forward steps, interior, membership |
| RW-26 | propositions `f,d,m,c`; `m <=> (f and d)`; `c <=> m` | over the 16 assignments exactly 4 are consistent; `m <=> (f and d)`; `c <=> m` | finite truth-table count |
| RW-27 | propositions `w` (witness), `r` (robust), `e` (exact), `i` (`z in int R`); `r=>i`, `w=>not i`, `e=>not r` | no consistent row has `w and r`; a row with `w` and `e` occurs; some row is consistent | enumerate the 16 rows under the three implications |
| RW-28 | propositions `intR`, `wall`, `strict`, `both`; `wall<=>intR`; `strict=>both`; `both=>not strict` | every consistent row has `not strict`; `wall<=>intR` | enumerate the 16 rows under the three implications |
| RW-29 | propositions `torus`, `wall`, `closure`, `r_itself`, `witness`, `inint`; `cert=(torus or wall or closure or r_itself)`; `wall=>inint`; `witness=>not inint` | a named outcome occurs; a fourth-only row (`r_itself and not named`) occurs; no `witness and inint` row | enumerate the 128 rows under the constraints |
| RW-30 | binary `torus`, `wall`; `closure` true (always available as a set) | `torus or wall or closure` holds for every assignment; each holder implies the tail conclusion | truth table over `(torus,wall)` |
| RW-31 | `f={0:1,1:2,2:2,3:0}`; orbit of `0`; candidates `C` in `{{0,1,2},{0,1,2,3},{0}}` | the orbit `{0,1,2}` is a subset of every forward-invariant `C` containing `0` | iterate the finite map, test forward invariance, compare subsets |
| RW-32 | set `A`, closed `C`, `A<=C` | `cl(A)<=C` | `cl` is the smallest closed superset and `C` is a closed superset of `A` |
| RW-33 | integer `k in {1,2,3,4}`; `n=2k-2`; `lag=k-1` | `lag>=n-1 <=> k<=2`; at `k=3`, `n=4`, `lag=2<3`; a separating wall needs dimension `n-1=3` | substitute and compare integers for the four values |

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D1 | Hypothesis W itself: a decision that some safe `z` lies in `closure(Hit)`, or that `closure(Hit)&{g>0}=empty` | the open dynamical question; needs regularisation, measure/category and the global flow, not finite algebra. Only the non-decision models RW-20/RW-21 survive |
| D2 | Theorem T as a statement about the flow: `x_n in Hit`, `x_n->z`, `g(z)>0` imply `tau(x_n)->+infinity` | uniform continuity, compactness, `K x B` and the textbook well-posedness join J-CONT; external analysis. Only the scalar sandwich RW-17/RW-18 and the table RW-19 survive |
| D3 | Theorem R / Theorem N on the manifold: `Hit` meager and null, `R` closed and forward invariant, `int_M R & closure(Hit)=empty` | regularisation charts, submanifold codimension, Baire category and measure; read-only joins and external analysis. Only the finite topological model RW-22/RW-23 survives |
| D4 | Corollaries N1/N2 on `M`: a W-witness lies on `bd R`; `x0 not in int C` for every certificate `C` | manifold boundary, flow invariance and `C<=R`; uses D3. Only the finite model RW-24 survives |
| D5 | Theorem V(a) as a flow statement: the compact-tail conclusion is `x0 in R(d,S1)` and `R` is an invariant-set certificate | reads `g`, `gmin`, `diam` and forward invariance of the actual flow; definitional but not a finite step. Only the truth-table core RW-26 survives |
| D6 | Theorem V(b) on `M`: `R` is a fat certificate with the witness on its boundary | uses D3 and the actual flow; only the finite model RW-25 survives |
| D7 | Theorem R-impossibility as an analytic theorem: no robust (open, interval, finite-precision) certificate accepts a W-witness | the "open-condition verifier reads finitely many digits" reading argument is external analysis; the conclusion quotes D3. Only the finite table RW-27 survives |
| D8 | Theorem 7.1: a wall exists iff `int_M R != empty` (invariant core `A_inf`, `mu(A\A_inf)=0`, `phi_s(A_inf)=A_inf`) | Liouville volume J1, the full-flow invariant core and measure-zero arguments; unproved read-only join. Only the finite table RW-28 survives |
| D9 | Corollary 7.1': a wall confines `x0` iff `x0 in int_M R`, so no wall confines a W-witness | uses D3, D8 and open-set containment; external topology. Only RW-23/RW-24/RW-28 survive |
| D10 | Theorem 7.2: no compact strict barrier; and `A` invariant both ways under Liouville | J1 (Liouville) and the tangent-flow argument; read-only join and analysis. Only the conditional boolean core RW-28 survives |
| D11 | Dimension non-separation: a closed set of dimension at most `n-2` in the `n=4` section does not separate (Theorem C3 of c1-c3) | Hurewicz-Wallman / Engelking, a cited source not read (J2). Only the integer arithmetic RW-33 survives |
| D12 | The algebraic no-go: `f=E0+U-L0^2/(2I)` strictly subharmonic (C2 Theorem D); no first integral beyond `E`,`L`, centre of mass (Bruns-Poincaré) | quoted facts J5 and J4, not re-derived, cited sources not read |
| D13 | (Q-torus) the a posteriori KAM theorem for the three-angle flow with checked constants | open named `sorry`; external KAM analysis (Figueras-Haro-Luque, Fejoz, note 9) not in the repo |
| D14 | (Q-torus) the exact anchor: the prescribed rational point lies on a true invariant torus; reversibility blocks the standard mechanism | open named `sorry`; reversibility form J3 (Theorem A of the anchored-tori leaf) is a read-only join |
| D15 | (Q-wall) the floored component contains a separating compact invariant hypersurface (Herman's question) | open named `sorry`; Herman ICM 1998 sec. 7 quoted and not read |
| D16 | The read-only joins J-CONT (flow well-posedness), J1 (Liouville), J2 (dimension non-separation), J3 (reversibility form) | unproved joins by reading; ineligible by the rule |
| D17 | The quoted facts J4 (Bruns-Poincaré) and J5 (strict subharmonicity) | quoted sources, not read or derived |
| D18 | (closure) a finite description of the orbit closure `K0` (the C1 obligation) | open; needs analysis of the omega-limit set and a finitely specified invariant set. Only the minimality RW-31/RW-32 survives |
| D19 | Any route through `A06` (FTC2), `A15` (symbolic trigonometry), or wave-integral composition | explicitly ineligible by the round rule; the child has no integral or trigonometric atom |
| D20 | The six named `sorry`s as a block: 3-dof KAM, the exact anchor, the Herman wall, hypothesis W, the fibre has no compact clopen part, no first integral | named open rests and cited facts; none is a finite algebra step |
| D21 | Numerical or float evidence for W, for a torus or for a wall on sample starts | a float run is a guess, not a proof; ineligible as numerical evidence |
| D22 | Cited sources: Herman (ICM 1998), Hurewicz-Wallman, Engelking, Bruns, Poincaré, Levi-Civita, Kustaanheimo-Stiefel, Morse-Sard, Smale-Birkhoff, Figueras-Haro-Luque, Fejoz, Meyer, Hurwitz, Picard-Lindelöf | cited mathematical sources, quoted or not read; ineligible as cited sources |
| D23 | The corrected inference "W puts the witness off the interior of every certificate, not off all thin certificates" as a statement about `M` | a negative/corrective claim about the prior reading, resting on D3/D4; only its finite witness RW-24/RW-25 is eligible |

## Boundary

This ledger is a mechanical decomposition, not a proof of `r2-g6-r-claim-w`. It does not decide W,
does not produce a torus or a wall for `x0`, and does not close `R`, `M0` or the child. Every
eligible row is a single exact implication over rationals, integers, finite sets or booleans; every
piece that needs a cited source, a read-only join, external analysis, `A06`, `A15`, wave-integral
composition, numerical evidence, or is the open dynamic conclusion itself is listed in DROPPED with
its reason. `--sorries` on `general_theorem.chem.py` is unchanged; no existing file was edited and
no program was written. `strict_closed` is not asserted.
