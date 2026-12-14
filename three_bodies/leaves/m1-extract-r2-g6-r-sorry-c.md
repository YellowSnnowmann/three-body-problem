# m1-extract-r2-g6-r-sorry-c: mechanical micro-ledger for child r2-g6-r-sorry-c under parent R

Date: 2026-12-14. Read-only extraction: no existing leaf, program or ledger is edited, and no
proof program is written. Nothing here closes the child, node R, node M0 or any parent. There is
no self-declared strict closure.

## Sources and read status

- Read in full: `b4-r-return-circular-limit-sorries.md` and its program
  `b4-r-return-circular-limit-sorries.chem.py` (the child's leaf and its 15 theorems).
- Read only the sections needed to pin the blockers and their exact hypotheses:
  `b4-r-return-statement-p-radial-circular.md` sections 7-10 (the `Phi`/`b6`/`Psi` order table
  and the transfer statement, its two named sorries R1, R2);
  `b4-r-return-p2-boundary-interface.md` sections 3-5 (the corrected strata and the
  `{B_inf = 0} = Sigma` interface); `b4-r-return-fl-eq-sp-g131-descent.md` sections 3.5, 7.2 and
  8 (the subpower floor `(r-A)^2+D^2 >= R^(-alpha)` and the ineffective `alpha`).
- Not read and not used: notes 122-132, 177-184 except as quoted in the leaves above; the
  tail-calculus and forced-eccentricity leaves; any paper. No eligible row rests on them.

## The exact remaining claim

The child leaf reduces r5's circular-limit branch to four statements `L`, `Q`, `A/B`, `O` plus
the note 182 sections 1-2 join. Its own status is **reduced**: `L` and `Q` are handed to the tail
calculus (two named standard-calculus sorries there), `A/B` is the forced-eccentricity interface
(named `S-sp`, `N1`, `N2` there), the join is decided as failing for two exponent reasons, and
`O` is sharpened to a two-sided reduction. The **one remaining sorry of the program** is
`the_circular_first_leg_residual_after_the_forcing_and_the_leading_order` (section 6 of the
leaf). That is the exact remaining claim to split:

> `O` wishes: at every integer `R >= R_0` along a zero-speed departure whose limiting binary is
> circular, with osculating eccentricity of exact order `R^(-p)`, `p >= 5/2`, some version of the
> notes 132/178/182 obstruction holds, or none does. Off the exact degeneracy set
> `{B_inf = 0}` this is claimed to follow from the first-leg separation (order six off
> `{Phi = 0}`, order nine on it) composed with the transfer once FL-eq is available at the
> circular exponent `alpha >= 5` (unequal `p = 5/2`), `alpha >= 6` (equal `p = 3`) or
> `alpha >= 3` (note 41 `p = 3/2`). On `{B_inf = 0}` it is exactly the P2 equality question.

The leaf's other four pieces are not part of this remaining claim: `L`/`Q` are discharged
elsewhere (join J1), `A/B` is an interface (join J2), and the note 182 join is decided. They are
entered in the case table and in DROPPED with reasons, so the coverage of the leaf's full claim is
complete.

## Eligibility rule used

An obligation is eligible only if it is a single self-contained implication with explicit scalar
or algebraic antecedents and one exact conclusion, proved by one step of finite algebra, order,
substitution, or quotient/remainder that current chemlean can check (`show`/`exact`, or a finite
rational enumeration as the program itself uses). No desired conclusion is put in the
hypotheses. Excluded: `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, a
cited mathematical source, an unproved read-only join, external analysis, numerical evidence, and
any open dynamical conclusion. `sqrt` is used only where the antecedent gives a nonnegative
radicand; field-theoretic degree conclusions are excluded.

## Case coverage of the child's claim

Every case is either assigned eligible rows or entered in DROPPED. No case is omitted.

| case | what the claim asks | eligible rows | status of the residue |
| --- | --- | --- | --- |
| C1 | gate `\|e\| >= R^(-1/2-delta)` fails for `p in {5/2,3,3/2}`, `delta<1/2` (unequal, equal, note 41) | RC-01, RC-02, RC-05 | the meta-claim that this blocks note 182's exclusion is D3/D10 |
| C2 | clock condition `H >= s^(1+gamma)` is a different condition and can hold | RC-03, RC-04 | the reading of note 182's arc is D18 |
| C3 | note 182 arc has `nu = ps b > b` at the circular crossing | RC-04 | J4 and note 182 itself are D18 |
| C4 | circular tuple does not refute note 178: `C <= q` direction, `C > p+4`, existential in `C` | RC-07, RC-08, RC-09 | note 178's statement and constants are D10 |
| C5 | no asymptotic truncation refutes the obstruction (height ceiling) | RC-10 | the identification height `= R^(2C)` is D7 |
| C6 | circular tuple algebraicity and reduced-record distance | RC-13, RC-14, RC-19, RC-20, RC-25 | degree/height `O(1)` conclusion is D8 |
| C7 | `L`/`Q` constants and rates | RC-11, RC-12 | the limits and rates themselves are D9 |
| C8 | off `{B_inf=0}`, order six off `{Phi=0}` | RC-16, RC-17, RC-18 | `sign(B_inf)=sign(Phi)` is D3 |
| C9 | off `{B_inf=0}`, order nine on `{Phi=0}` | (none) | D4 |
| C10 | transfer at the circular exponent `alpha >= 5, 6, 3` | RC-05, RC-06 | FL-eq availability is D2; the transfer is D19 |
| C11 | on `{B_inf=0}`, section strata vs exact degeneracy set | RC-15, RC-21, RC-22, RC-23, RC-24, RC-26 | `{B_inf=0}=Sigma` is D6; no-fixed-order is D5 |
| C12 | the open disjunction `O` itself | (none) | D1 |

## Eligible ledger (RC-01 to RC-26, dependency order)

Every row is one step. `R`, `R_s`, `s` are positive reals in the stated ranges; all other symbols
are real (or positive where stated). No row uses a limit, a derivative, a cited source or a join.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| RC-01 | `R>1`; `p in {5/2,3,3/2}`; `0<delta<1/2` | `R^(-p) < R^(-1/2-delta)` | `p >= 3/2 > 1/2+delta`; for base `R>1`, `x -> R^(-x)` is strictly decreasing |
| RC-02 | `R>1`; `s=R^(-1/2)`; `p in {5/2,3,3/2}`; `0<delta<1/2` | `R^(-p)=s^(2p)`, `R^(-1/2-delta)=s^(1+2delta)`, and `2p>1+2delta` | substitute `s=R^(-1/2)>0`; `(R^(-1/2))^a=R^(-a/2)`; `2p>=3>1+2delta` |
| RC-03 | `0<s<1`; `ps in {3,5,6}`; `gamma=ps-1` | `gamma>0` and `s^(ps)=s^(1+gamma)` | substitute `gamma`; `1+gamma=ps`; `ps>=3` gives `gamma>=2>0` |
| RC-04 | `b>0`; `ps in {5,6}` | `ps*b>b` | `ps>1`; multiply `b>0` by `ps>1` |
| RC-05 | `p=5/2`, or `p=3`, or `p=3/2` | `2p=5`, or `2p=6`, or `2p=3` | multiply each equality by `2` |
| RC-06 | `R>1`; `alpha>0`; `p>0`; `alpha<2p` | `R^(-2p) < R^(-alpha)` | for base `R>1`, `x -> R^(-x)` is strictly decreasing; apply to `alpha<2p` |
| RC-07 | `R>1`; real `C,q` | `R^(-q) <= R^(-C)` iff `q >= C` | `x -> R^(-x)` is strictly decreasing and injective on the reals |
| RC-08 | `p>=0`; `C=p+5`; `q in {3/2,5/2}` | `q<C` | `C=p+5>=5`; `q<=5/2<5<=C` |
| RC-09 | `q in {3/2,5/2}`; `C=q+1` | `C>1` and `q<C` | substitute `q`; `3/2+1=5/2>1`, `5/2+1=7/2>1` |
| RC-10 | `H>=0`; `C>2H+5` | `2C>H` | `2C>4H+10`; `4H+10-H=3H+10>0` |
| RC-11 | `K>0`; `cJ=(2/3)*sqrt(2/(3K))` | `cJ^2=8/(27K)` | square the product: `(4/9)*(2/(3K))`; `(sqrt(x))^2=x` for `x=2/(3K)>=0` |
| RC-12 | none | `2 >= 3/2` | `2-3/2=1/2>0` |
| RC-13 | `G>0`; `m1,m2>0`; `E<0`; `mu=m1 m2/(m1+m2)`; `Lc2=G^2 m1^3 m2^3/(2(m1+m2)(-E))`; `e2(L2)=1+2E L2/(mu (G m1 m2)^2)` | `e2(L2)=1-L2/Lc2`; `e2(Lc2)=0`; `e2(0)=1` | substitute `mu` and `Lc2`; `2E/(mu (G m1 m2)^2) = -1/Lc2`; apply at `L2=Lc2` and `L2=0` |
| RC-14 | none | `3/2 < 5/2` | `5/2-3/2=1>0` |
| RC-15 | `S!=0`; reals `K,v,b`; `B_s=v^2/2-K/S+b^2/(2S^2)`; `D=S v^2+b^2/S-2K` | `D=2 S B_s`; hence `D=0` iff `B_s=0` | expand `2S B_s=S v^2-2K+b^2/S`; compare term by term; `S!=0` preserves the zero set |
| RC-16 | `C>0`; real `e3`; `e3^2!=1/3`; `b6=-C(1-3e3^2)` | `b6!=0`; `sign(b6)=-sign(1-3e3^2)` | `1-3e3^2!=0`; a nonzero times the positive `C` is nonzero with the same sign |
| RC-17 | `R_s>0`; reals `D,b6`; `\|D\| R_s^2 < \|b6\|`; `Phi=D R_s^2+b6` | `sign(Phi)=sign(b6)` | `\|D R_s^2\|<\|b6\|`, so `D R_s^2` lies strictly between `-\|b6\|` and `\|b6\|`; adding `b6` keeps its sign |
| RC-18 | `R_s>0`; `D=z^2/2-K`; `Phi=D R_s^2+b6` | (i) `z^2=2K` gives `D=0`, `Phi=b6`; (ii) `Phi=0` iff `z^2-2K=-2b6/R_s^2` | (i) substitute `z^2=2K`; (ii) rewrite `Phi=(z^2/2-K)R_s^2+b6` and multiply `Phi=0` by `2/R_s^2` |
| RC-19 | `G=1`; `m1=m2=m3=1`; `E=-(2+sqrt2/2)`; `(sqrt2)^2=2`; `Lc2=G^2 m1^3 m2^3/(2(m1+m2)(-E))` | `Lc2=(4-sqrt2)/28`; `(4-sqrt2)(8+2sqrt2)=28` | `Lc2=1/(4\|E\|)=1/(8+2sqrt2)=(8-2sqrt2)/56`; expand using `(sqrt2)^2=2` |
| RC-20 | `alpha=(4-sqrt2)/28`; `conj(alpha)=(4+sqrt2)/28`; `(sqrt2)^2=2` | `alpha*conj(alpha)=1/56`; `1/56` is not a rational square | `(4-sqrt2)(4+sqrt2)=16-2=14`; `14/784=1/56`; `56=2^3*7` has an odd prime exponent, so no rational square in lowest terms equals `1/56` |
| RC-21 | `B_inf=B_s+Ubar`; `Ubar=b6/R_s^3`; `R_s>0` | `B_inf=B_s+b6/R_s^3` | substitute `Ubar` |
| RC-22 | `S>0`; `b6!=0`; `B_inf=B_s+b6/S^3`; `B_s=0`; `B_inf=0` | contradiction; hence `{B_s=0}` and `{B_inf=0}` are disjoint off the magic angle | substitute `B_s=0`, `B_inf=0`: `b6/S^3=0`; `S>0` gives `b6=0`, contradicting `b6!=0` |
| RC-23 | `S>0`; `B_inf=B_s+b6/S^3`; `B_inf=0`; `D=2 S B_s` | `B_s=-b6/S^3`; `D=-2b6/S^2` | `B_inf=0` gives `B_s=-b6/S^3`; multiply by `2S` |
| RC-24 | `d4=9/16`; `b6=-9/32` | `b6=-d4/2`; `d4/2=9/32` | substitute both values; divide by `2` |
| RC-25 | `R>1`; `c_e,c_h,c_s,c_A>0`; `\|e\|<=c_e R^(-5/2)`; `\|h\|,` `\|s\|,` `\|A\| <= c_x R^(-3/2)` | `max(\|e\|,\|h\|,\|s\|,\|A\|) <= C R^(-3/2)`, `C=max(c_e,c_h,c_s,c_A)` | `R^(-5/2)<=R^(-3/2)` for `R>1`; a finite maximum of bounds bounds the maximum |
| RC-26 | `Ubar=0`; `B_inf=B_s+Ubar` | `B_inf=B_s`; hence `{B_inf=0}={B_s=0}` | substitute `Ubar=0` |

## DROPPED pieces and why each is ineligible

Each entry names the excluded category (A06, A15, wave-integral, cited source, read-only join,
external analysis, numerical evidence) or says it is the open conclusion itself.

- **D1. The sorry `the_circular_first_leg_residual_after_the_forcing_and_the_leading_order`.**
  This is the open disjunction `O` itself, not a one-step implication. It composes unproved leaves
  and an unavailable transfer; it cannot be an obligation. Open conclusion.
- **D2. FL-eq available at `alpha >= 5` (unequal), `>= 6` (equal), `>= 3` (note 41).** The leaf's
  FL-eq correction records only that *some* ineffective `alpha > 0` exists (note 126's descent
  reaches reciprocals `1/j <= 1`); whether `alpha >= 5` is available is the precise residual.
  Requires the note 125/126/179 descent: cited source and external analysis.
- **D3. `sign(B_inf)=sign(Phi)` from `B_inf=Phi/R_s^3+Psi/R_s^(9/2)+O(R_s^-5)`; order six
  separates.** The expansion and the model J1-J5 are an unproved read-only join and external
  asymptotic analysis. Only the algebraic sign core RC-17 with an explicit detuning bound is
  eligible.
- **D4. Order nine separates on `{Phi=0}` via `Psi`.** The coefficient `Psi` and its nonzero
  condition `sin(2(phi_s-psi)) != 0` come from another leaf and use `A15` (symbolic trigonometry)
  and an unproved join. Cited source, A15, read-only join.
- **D5. On the order-nine tie set the deciding order is ten or eleven, and "no fixed order
  separates on `{B_inf=0}`".** This is the open cascade; its boundedness over the family is
  named sorry R1 of the statement-p leaf. Open conclusion, external analysis.
- **D6. `{B_inf=0}` equals P2's equality stratum `{Delta=0}={v=v*}`.** This is an interface read
  through the P2 leaf's definitions and the NONALG imports `v*`, `e_inf`; it is an unproved
  read-only join (J-S, J-D), not an arithmetic identity.
- **D7. A truncation accurate to `R^(-C)` has height `R^(2C)`.** The height composition over
  algebraic sums and products (`a_k R^(-k/2)` of height `R^k`, and the number of terms `2C`) is
  algebraic-number height theory, checked by no program here. External analysis. Only the
  ceiling arithmetic RC-10 is eligible; it does not by itself establish non-refutation.
- **D8. The circular tuple has bounded degree and height `O(1)`; `L_circ` has degree 4 over `Q`.**
  The degree conclusion is field/Galois theory (that a non-square in `Q(sqrt2)` has a quadratic
  extension of degree 4), an unproved external-analysis step. The exact identities in `Q(sqrt2)`
  are RC-19/RC-20; the sample Kepler checks are numerical evidence and are not used.
- **D9. The tail-calculus limits `E_in -> E`, `s -> s_inf`, `A -> A_inf`, `h -> h_inf` and the
  rates `R^(-3/2)`, `R^(-2)`.** These rest on Taylor's theorem with a Lagrange remainder and the
  integral comparison for `int_R^inf rho^(-5/2) d rho` (`A06`/FTC2), the two named sorries of the
  tail-calculus leaf, and a read-only join J1. The constants and exponent comparison are RC-11/12.
- **D10. note 178's and note 182's statements, thresholds and constants (`C>p+4`, the gate, the
  obstruction conclusion).** Cited mathematical source, read only as quoted; nothing here derives
  them. Only their exponent arithmetic (RC-07 to RC-09) is eligible.
- **D11. The note 182 sections 1-2 descent/join, including its wave-integral first-leg
  composition.** The join decision ("fails for a gate reason and an exponent reason") needs the
  note's own arc, its independence count, and J4, and any first-leg composition through the wave
  integral. Wave-integral composition, cited source, read-only join. Only the exponent rows
  RC-02 to RC-04 are eligible.
- **D12. `O` off `{B_inf=0}` follows from the first-leg separation composed with the transfer.**
  This is a composition of unproved leaves (statement P with its sorries R1, R2; the transfer)
  and is not a one-step implication. External analysis and unproved joins.
- **D13. `O` on `{B_inf=0}` is the P2 equality question; P2 holds/fails.** Read-only join to the
  P2 leaf and its open existence/certificate question; the P2 side is open. Open conclusion,
  read-only join.
- **D14. `L`/`Q` and `A/B` are discharged/interfaced.** These are claims about other leaves
  (tail calculus, forced eccentricity `S-sp`, `N1`, `N2`), joined by reading (J1, J2). Read-only
  join; not statements of this child.
- **D15. The fate dichotomy "escape if `B_inf>0`, parabolic if `B_inf=0`, turn if `B_inf<0`"
  via `R'^2 -> 2B_inf`.** Requires an asymptotic limit and the conserved outer energy (J-D).
  External analysis, read-only join.
- **D16. Any float run or numerical sample.** A float run is a guess, not a proof; the program's
  loops are exact rational enumerations and are represented here by finite rational rows, not by
  numerical evidence.
- **D17. `status=proved`, `strict_closed=true`, or any closure claim.** Not claimed. The child's
  own header says the subpower-gate transfer and the exact degeneracy set are open.

`A06` (FTC2) and `A15` (symbolic trigonometry) are used by no eligible row. Wave-integral
composition is used by no eligible row. No cited source, no unproved read-only join, no external
analysis and no numerical evidence is used by any of RC-01 to RC-26.
