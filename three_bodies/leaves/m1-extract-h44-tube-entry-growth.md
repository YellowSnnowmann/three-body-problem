# m1-extract-h44-tube-entry-growth: mechanical micro-ledger for child h44-tube-entry-growth

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
**h44-tube-entry-growth** under parent **H4** of [`LEAF_B.md`](../LEAF_B.md). It is read-only: this
file is new, no existing leaf, program, ledger or note is edited, and no proof program is written.
It extracts only elementary obligations that current chemlean could check as exact algebra, order,
substitution, quotient/remainder or finite induction. Nothing here closes `h44`, `H44`, `H4`, `H`
or `M1`, and no row is a self-declared strict closure.

## Scope and sources read

Child **h44-tube-entry-growth** carries H44 of the H tree. Read in full:

* [`h44-tube-entry-growth.md`](h44-tube-entry-growth.md) (220 lines) and its program
  [`h44-tube-entry-growth.chem.py`](h44-tube-entry-growth.chem.py) (92 lines, 7 `theorem`s and one
  `sorry` listing the joins J1 to J3).
* The directly linked dependency framing only: the `H4`/`H44` rows of
  [`LEAF_B.md`](../LEAF_B.md), the H44 status line of
  [`H-README.md`](H-README.md) ("proved-conditional; joins J1 to J3; fast/slow coupling product
  condition not shown"), and the H44 part of [`m1-extract-h4.md`](m1-extract-h4.md) (Group H,
  rows H4-68 to H4-74).

The child names note 184 section 3 and section 5, note 185 lines 295 to 335, and Katok-Hasselblatt
chapter 6. These are represented here only through the child's joins J1 to J3 and the interface
A1 to A5. None of their content is re-proved, quoted or relied on. No outside paper was read. The
mean-value inequality, logarithms and asymptotics are not looked up; they are dropped.

## The exact remaining claim of h44

Stated exactly as the child states it. A **node** `j = 0..n` has coordinates `(x_j, v_j)`, with
`v_j in R^4` in the weighted eigenbasis, `|v|` the maximum absolute weighted component and
`m_j = |v_j|`. Constants: `p` small, `kappa > 0`, `M, N` fixed, `a = kappa p^5`. The interface:

* **A1** `m_j <= rho` for every node, `rho <= 1`, and `p^M < rho`.
* **A2** `v_{j+1} = D_j v_j + e_j`, `D_j = D(T_j)` diagonal.
* **A3** stable row `|d_i| <= 1 - a`; unstable row `|d_i| >= 1 + a`; all `|d_i| <= 2`.
* **A4** if `m_j <= rho` then `|e_{j,i}| <= (a/4) m_j + delta` for every row, with
  `delta <= (a/4) p^M`.
* **A5** `v_{j+1}` is the image of `v_j` under A2 for `0 <= j < n`.

**Lemma.** Under A1 to A5, with `a <= 1` and `M >= 1`:

1. **Growth.** If `m_j > p^M`, some attaining row is unstable and `j < n`, then
   `m_{j+1} >= (1 + a/2) m_j`. If every attaining row is stable and `j >= 1`, then
   `m_{j-1} >= (1 + a/2) m_j`. Hence `kappa_1 = kappa/2`.
2. **No reversal.** Type U (`j<n` implies `j+1` has `m > p^M` and is type U); type S (`j>=1`
   implies `j-1` has `m > p^M` and is type S).
3. **Entry.** With `L = ceil(ln(rho p^-M)/ln(1+a/2)) <= 1 + 4 M ln(1/p)/(kappa p^5)`, then
   `m_j <= p^M` for all `j` with `L < j < n - L`.

Plus the section 5 assembly of A4 from the coupling, nonlinear, constant and basis-change bounds.
The scalar core of all three parts is eligible. The interface A1 to A5, the joins J1 to J3, the
logarithms and every asymptotic statement are DROPPED.

## Rule used

Eligible: one self-contained implication over real scalars (or over one integer index) with exact
antecedents and **one** proof step: a polynomial identity, a substitution, a rearrangement, a sign
division, an addition of two inequalities, a reverse triangle step, or a finite induction. A scalar
or geometric hypothesis is admitted only as the exact antecedent of the implication; a join's
conclusion may appear only as an antecedent, and the join itself is entered in DROPPED. No desired
conclusion is placed among a row's hypotheses. No conclusion is weakened and no bound is widened.
Dropped: anything needing `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, a
cited mathematical source, an unproved read-only join, external analysis, or numerical evidence.

Legend. **CHECKED** = the child's own program proves the row in this exact form (names may differ).
**NEW** = same one-step rule, elementary, not yet in that program. Notation `c = 1 + a/2`.

## 1. Eligible micro-obligations

### G. Growth (child section 2)

| id | exact hypotheses | exact conclusion | the one step | status |
|---|---|---|---|---|
| H44E-01 | `a>0, pM>0, m>pM, 4*delta<=a*pM` | `4*delta<=a*m` | multiply `m>pM` by `a>0`, chain with `4*delta<=a*pM` | CHECKED |
| H44E-02 | `a>0, m>0, delta>=0, abs(e)<=a*m/4+delta` | `4*abs(e)<=a*m+4*delta` | multiply the bound by `4` | NEW |
| H44E-03 | `a>0, a<=1, m>0, d>=1+a, v=m, delta>=0, 4*delta<=a*m, e>=0, 4*e<=a*m+4*delta` | `d*v-e>=(1+a/2)*m` | `d*v>=(1+a)*m`; `e<=a*m/4+delta<=a*m/2`; subtract | CHECKED |
| H44E-04 | `abs(v)=m, vnext=d*v+e, abs(d*v)-abs(e)>=(1+a/2)*m` | `abs(vnext)>=(1+a/2)*m` | reverse triangle `abs(d*v+e)>=abs(d*v)-abs(e)` | NEW |
| H44E-05 | `a>0, a<=1, abs(d)<=1-a, abs(vp)<=mp, e with abs(e)<=a*mp/4+delta, mj=abs(d*vp+e)` | `mj<=(1-a)*mp+a*mp/4+delta` | triangle `abs(d*vp+e)<=abs(d)*abs(vp)+abs(e)`; `abs(d)*abs(vp)<=(1-a)*mp` | NEW |
| H44E-06 | `a>0, a<=1, m>0, mp>0, delta>=0, 4*delta<=a*m, m<=(1-a)*mp+a*mp/4+delta` | `mp>=(1+a/2)*m` | `m*(1-a/4)<=(1-3*a/4)*mp`; divide by `1-3*a/4>0` and use `(1+a/2)(1-3*a/4)<=1-a/4` | CHECKED |
| H44E-07 | `a=kappa*p^5` | `a/2=(kappa/2)*p^5` and `kappa_1=kappa/2` | substitute `a`, read off the coefficient | NEW |

### N. No reversal (child section 3)

| id | exact hypotheses | exact conclusion | the one step | status |
|---|---|---|---|---|
| H44E-08 | `c=1+a/2, a>0, m>pM>0, mnext>=c*m` | `mnext>pM` | `c>1` gives `mnext>=c*m>m>pM` | NEW |
| H44E-09 | `c>1, x>0, x>=c*y, y>=c*x` | `x>y` and `y>x` (impossible) | `x>=c*y>y`; symmetrically `y>=c*x>x` | NEW (first half CHECKED) |
| H44E-10 | `c=1+a/2>1, mj>0, j<n, m_{j+1}>=c*m_j, (j+1 type S implies m_j>=c*m_{j+1}), j+1 is type U or type S` | `j+1 is type U` | if S then `m_j>=c*m_{j+1}>=c^2*m_j>m_j`, contradiction; exhaustiveness gives U | NEW |
| H44E-11 | `c=1+a/2>1, mj>0, j>=1, m_{j-1}>=c*m_j, (j-1 type U implies m_j>=c*m_{j-1}), j-1 is type U or type S` | `j-1 is type S` | if U then `m_j>=c*m_{j-1}>=c^2*m_j>m_j`, contradiction; exhaustiveness gives S | NEW |

### E. Entry (child section 4)

| id | exact hypotheses | exact conclusion | the one step | status |
|---|---|---|---|---|
| H44E-12 | `0<x<=1` | `x-x^2/2>=x/2` | `x^2<=x`, so `x^2/2<=x/2` | CHECKED |
| H44E-13 | `0<a<=1` (`x=a/2`) | `a/2-a^2/8>=a/4` | substitute `x=a/2` into H44E-12; `a/4-a^2/8>=0` for `a<=2` | NEW |
| H44E-14 | `c>1, k,L integers>=0, R>0, c^L>=R, c^k<=R` | `k<=L` | if `k>L` then `c^k>=c^(L+1)>c^L>=R`, contradiction | NEW |
| H44E-15 | `c>0, mj>0, j<=n, for every t in [j,n): m_{t+1}>=c*m_t` | `m_n>=c^(n-j)*m_j` | induction over the finite range (`repeats`) | NEW |
| H44E-16 | `c>0, mj>0, for every t in [1,j]: m_{t-1}>=c*m_t` | `m_0>=c^j*m_j` | induction over the finite range (`repeats`) | NEW |
| H44E-17 | `pM>0, mj>pM, rho>0, c^(n-j)*mj<=m_n<=rho` | `c^(n-j)<=rho*p^(-M)` | divide by `mj>pM`: `c^(n-j)<=rho/mj<rho/pM=rho*p^(-M)` | NEW |
| H44E-18 | `c>1, c^(n-j)<=R, c^L>=R` | `n-j<=L` | apply H44E-14 with `k=n-j` | NEW |
| H44E-19 | `pM>0, mj>pM, rho>0, c^j*mj<=m_0<=rho` | `c^j<=rho*p^(-M)` | divide by `mj>pM`: `c^j<=rho/mj<rho/pM=rho*p^(-M)` | NEW |
| H44E-20 | `c>1, c^j<=R, c^L>=R` | `j<=L` | apply H44E-14 with `k=j` | NEW |
| H44E-21 | `n-j<=L` | `j>=n-L` | add `j`, subtract `L` | NEW |
| H44E-22 | `every node is type U or type S, (type U implies j>=n-L), (type S implies j<=L)` | `L<j<n-L` implies `m_j<=p^M` | if `L<j<n-L` the node is neither U nor S, hence not `m_j>p^M` | NEW |
| H44E-23 | `kappa>0, p>0, M>0, G>=0, a=kappa*p^5, L<=1+4*M*G/a` | `L<=1+4*M*G*p^(-5)/kappa` | substitute `a`; `1/(kappa*p^5)=p^(-5)/kappa` | NEW |

### A. Section 5, the A4 assembly

| id | exact hypotheses | exact conclusion | the one step | status |
|---|---|---|---|---|
| H44E-24 | `D,C` linear, `v'=(D+C)*v+N(v)+n0`, `vnext=Q*v'`, `e=vnext-D*v` | `e=(Q-I)*(D*v)+Q*(C*v+N(v)+n0)` | substitute `v'` and distribute, then collect `(Q-I)*D*v` | NEW |
| H44E-25 | `abs(D)<=2, abs(Q-I)<=et<=1, abs(C*v)<=ec*m, abs(N(v))<=en*m, abs(n0)<=d0, abs(v)=m` | `abs(e)<=(2*et+2*ec+2*en)*m+2*d0` | triangle inequality; `abs(Q)<=1+et<=2`; `abs(D*v)<=2*m` | NEW |
| H44E-26 | `a>0, et>=0, ec>=0, en>=0, 24*et<=a, 24*ec<=a, 24*en<=a` | `2*et+2*ec+2*en<=a/4` | add the three bounds, multiply by `2` | CHECKED |
| H44E-27 | `a>0, pM>0, d0>=0, 8*d0<=a*pM, delta=2*d0` | `delta<=a*pM/4` | multiply by `1/4`, substitute `delta=2*d0` | NEW |
| H44E-28 | `a>0, bus>0, bsu>=0, w*a=24*bus, 576*bus*bsu<=a^2` | `24*bus=w*a` and `w*bsu*a<=a^2/24` | substitute `w*a=24*bus`; the product bound gives `24*bus*bsu<=a^2/24` | CHECKED |

## 2. Case coverage

Every case of the child's claim is assigned eligible rows or entered in DROPPED. No case is
omitted.

| case | exact case | disposition |
|---|---|---|
| C01 | Part 1 forward: `m_j>p^M`, an unstable attaining row, `j<n` | H44E-01, H44E-02, H44E-03, H44E-04 |
| C02 | Part 1 backward: `m_j>p^M`, every attaining row stable, `j>=1` | H44E-05, H44E-06 |
| C03 | Part 1 `kappa_1=kappa/2` | H44E-07 |
| C04 | Part 2 type U closes forward: `j<n` gives `m_{j+1}>p^M` and type U | H44E-08 (value), H44E-10 (type); H44E-09 blocks reversal |
| C05 | Part 2 type S closes backward: `j>=1` gives `m_{j-1}>p^M` and type S | H44E-08 (value), H44E-11 (type); H44E-09 blocks reversal |
| C06 | Part 3 `L` defined by a ceiling of logarithms, and `L<=1+4 M ln(1/p)/(kappa p^5)` | definition and log bound dropped (D05); algebra H44E-23, polynomial H44E-12, H44E-13 |
| C07 | Part 3 type U count `n-j<=L` | H44E-15, H44E-17, H44E-18 |
| C08 | Part 3 type S count `j<=L` | H44E-16, H44E-19, H44E-20 |
| C09 | Part 3 middle conclusion `L<j<n-L` gives `m_j<=p^M` | H44E-21, H44E-22 |
| C10 | Part 3 vacuous range `n<=2L` (range empty, nothing claimed) | no obligation: the implication is vacuous; no row asserts a fact about an empty range |
| C11 | Quantifier exclusions: type U at `j=n`, type S at `j=0` | outside the claim's hypotheses (`j<n`, `j>=1`), so no obligation and no dropped dynamics |
| C12 | Section 5 exact error identity `e=(Q-I)Dv+Q(Cv+N(v)+n0)` | H44E-24 |
| C13 | Section 5 error bound from `abs(D)<=2`, `abs(Q)<=2`, the three source bounds | H44E-25 |
| C14 | Section 5 budget `2et+2ec+2en<=a/4` | H44E-26 |
| C15 | Section 5 constant `delta=2 d0<=a p^M/4` | H44E-27 |
| C16 | Section 5 weight product `576 b_fs b_sf<=a^2` and the balanced bound | H44E-28 |
| C17 | The interface A1 to A5, the joins J1 to J3, note 184/185 and Katok-Hasselblatt | DROPPED (D01 to D08) |
| C18 | Anything needing `A06`, `A15`, wave-integral composition or numerics | DROPPED (D09 to D12) |
| C19 | Ends of the prefix and the interior of the tube (not claimed by h44) | outside scope, DROPPED (D13) |

## 3. DROPPED (ineligible), with the exact reason

- **D01. Join J1, the neighbourhood A1.** "H3 (H31 to H33) puts every node of the safe prefix in
  the weighted neighbourhood `m_j<=rho`, with `p^M<rho`." This is an unproved read-only join owed to
  H3, and it carries the weighted norm that only note 184 supplies. Its conclusion is used only as
  an antecedent in H44E-17, H44E-19 and the A4 validity condition. Ineligible: read join.
- **D02. Join J2, the form, gaps, sizes and weights from note 184 section 3.** A2 to A5 (the
  diagonal form, `|d_i|<=1-a` stable, `|d_i|>=1+a` unstable, `|d_i|<=2`, the `C^7`/`C^1` sizes of
  `r`, `r(x,0)=O(p^N)`), the coupling product condition that the note does not show, and the
  coordinate identity between the two forms of the note. Ineligible: cited mathematical source and
  read join.
- **D03. Join J3, the logarithm and mean-value facts.** `ln(1+x)>=x-x^2/2` on `(0,1]`, hence
  `ln(1+x)>=x/2`, and the mean-value inequality on the convex ball. Ineligible: external analysis
  and a read join. Only the polynomial part `x-x^2/2>=x/2` (H44E-12) and its substitution
  (H44E-13) are eligible; the logarithm itself is not used.
- **D04. The interface A1 to A5 as obligations.** They are hypotheses, not theorems of this child.
  Only their conclusions enter eligible rows as exact antecedents; the interface itself is unproved.
- **D05. The definition of `L` and its logarithmic bound.** `L=ceil(ln(rho p^-M)/ln(1+a/2))` and
  `L<=1+4 M ln(1/p)/(kappa p^5)` require logarithms, the fact `ln(1+a/2)>=a/4`, and the asymptotic
  order `O(p^-5 log(1/p))`. Ineligible: external analysis. The eligible `L`-free substitute is the
  power comparison H44E-14 and the algebra H44E-23.
- **D06. Taking logarithms of the growth inequality.** Turning `(1+a/2)^(n-j)<=rho p^-M` into
  `n-j<=ln(rho p^-M)/ln(1+a/2)` is a logarithm-monotonicity step. Ineligible: external analysis.
  Replaced by the log-free integer order H44E-14, H44E-18, H44E-20.
- **D07. The derivation of B1 to B4 and the fast/slow weight scaling.** The coupling `C` with zero
  diagonal and `|C v|<=eps_c|v|`, the nonlinear bound from a `C^1`/`C^7` estimate, `|n_0|<=delta_0`
  with `N>M+5`, the basis-change bound `|Q-I|<=eps_t` from the mean-value inequality, the statement
  that weights turn `b_fs` into `b_fs w` and `b_sf` into `b_sf/w`, and the note's two coordinates
  being the same. Ineligible: cited source, read join and external analysis. Only the scalar
  assembly H44E-24 to H44E-28 is eligible.
- **D08. Asymptotics and "for p small".** Every `O(p^n)`, `O(p^-5 log(1/p))`, "`N` large enough",
  "`p` small enough that `a<=1`", and "`rho<=1` from the note" inference. Ineligible: asymptotic and
  external reasoning. The exact scalar antecedents (`a<=1`, `rho<=1`, `8 d0<=a p^M`) appear in rows
  as hypotheses; the derivations are dropped.
- **D09. Dynamics and the orbit itself.** The existence of the safe prefix, A5 (consecutive nodes),
  the U/S classification of an actual orbit, and any invariance, shadowing or crossing statement.
  Ineligible: external analysis. The classification exhaustiveness is taken only as the definitional
  antecedent "type U or type S" in H44E-10, H44E-11, H44E-22.
- **D10. `A06` (FTC2).** No integral, evaluation, area-law mean or drift integral is used: the child
  has none. Excluded by the round rule.
- **D11. `A15` (symbolic trigonometry).** No trigonometric atom, exact trig derivative or quadrature
  is used. Excluded by the round rule.
- **D12. Wave-integral composition and numerical evidence.** No normal-form coefficient, averaging
  remainder, Fourier order statement, table, grid, float or finite run is used. Excluded by the
  round rule.
- **D13. Out-of-scope claims.** The child explicitly does not claim entry at the ends, anything
  inside the `p^M` tube, or the comparison with a graph orbit (H44 proper, the sibling
  `h44-shadow-and-crossing`). Not obligations here.
- **D14. Statement corrections, not obligations.** "The backward step needs no inverse expansion"
  and "the weight condition is a product condition" are repairs to the note's proof, not new
  obligations. No row states them.
- **D15. Any weakening or circular step.** No row weakens a conclusion, widens a bound, or uses a
  desired conclusion as a hypothesis. In particular no row assumes `m_j<=p^M` to prove `m_j<=p^M`,
  and no row assumes the growth factor to prove the growth factor.

## Boundary

This ledger is a mechanical decomposition, not a proof of `h44`. It proves no dynamical fact: no
neighbourhood, no diagonal form, no gap, no error bound, no orbit, no tube entry. It closes no node
and decides no orbit. Every eligible row is a single exact implication, conditional on the dropped
interface A1 to A5 and joins J1 to J3 named above. The child stays **proved-conditional**.
`--sorries` on `general_theorem.chem.py` is unchanged; no strict closure is claimed.
