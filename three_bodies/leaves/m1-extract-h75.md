# m1-extract-h75: mechanical micro-ledger for H75 under H7

Read-only extraction. This file writes no proof program and edits no existing file. It splits the
exact remaining claim of child **H75** (note 186, section 6) under parent **H7** (note 186,
section 1) into elementary obligations with one proof step each, and names every piece that is
not eligible and why. It claims no strict closure. No row below has been run through chemlean;
the last column names the shape of a proposed check, not a result.

## Sources read

- [`186-b-rational-returns.md`](../notes/186-b-rational-returns.md), sections 1, 2, 5, 6 and 7.
  Section 6 is H75. Section 7 is its concrete rational family, which this ledger also covers
  because it is the only exhibited instance of the H75 antecedents.
- [`h7-effective-threshold-or-impossibility.md`](h7-effective-threshold-or-impossibility.md),
  the parent leaf, sections 1 and 6. Section 6 records the two sign arguments and the limit
  statements as D3, which is why the asymptotic half of H75 is dropped here.
- [`95-b-forced-pair.md`](../notes/95-b-forced-pair.md), only the defining rows:
  `r=|q|, R=|Y|, N=Y/R, s=q×u, h=Y×V, B=|V|²/2−K/R, b=u×s−q/r, A=V×h/K−N`, and the example
  coordinate rows. Quoted, not rederived.
- [`183-b-polar-torque.md`](../notes/183-b-polar-torque.md), sections 1 and 2, only the scalar
  definitions `K=1+γ, ρ=γ/(Kν), p=ρ√K/|L|, σ=ν√K/(2γ), C=(|L|²−1−ρ²H²)/(2ρH)`.
- [`185-b-shrinking-band.md`](../notes/185-b-shrinking-band.md), sections 2 to 5, searched and
  read only to identify which H75 premises are hand estimates. Nothing rests on it here.
- [`100-b-polar-alignment.md`](../notes/100-b-polar-alignment.md), section 3, the alignment
  conclusion only.
- [`general_theorem.chem.py`](../../three_bodies/general_theorem.chem.py), part 3 prose, the
  search whose termination H75 asserts.

No leaf-level dependency ledger is linked from H75. The inventory row is
`H75 | notes/186 | — | no dedicated leaf`. No other leaf was opened.

## Joins made by reading (no program checks these)

1. The definitions in note 95 and note 183 are taken exactly as printed. The eligible rows that
   use them restate each one as an explicit hypothesis, so no row relies on the source.
2. H75's premises (1), (2), (5) and the height/floor/closest-pair setup are taken from note 186
   section 6 as the claim's hypotheses; the ledger does not derive them.
3. The asymptotic identity (6), all drift estimates, all limits, the general-theorem search, and
   the strict-breach averaging in section 7 are hand arguments. They are quoted only to say
   which eligible row they would feed; none is used as a premise of an eligible row.
4. "The two events need not be disjoint" is a remark about the search's output set, not a
   mathematical step. It is neither used nor needed below.

## The exact remaining claim of H75

Hypotheses (all read from note 186 sections 1 and 6): exact rational input of height at most S^B,
floor one, fixed positive rational masses, pair 12 closest, `E <= -1/4`, all starting distances
at least one, and

    (1)  μ ≤ T,  μ ≤ |w|,  |z| ≤ 1/μ,  |E+1/2| ≤ η p²
    (2)  1−(k·N)² ≥ μ,  1−(k·m)² ≥ μ
    (5)  |B_physical,launch| ≤ η p²,   |C−σp| ≥ μ p²

with `N=Y/S, z=√S V, w=N·z, T=|N×z|²` and `C` computed at launch from the physical `H`.

Conclusion: for sufficiently small `η` and sufficiently large `S`, the search in part 3 of the
general theorem must end — either there is a strict breach, or there is a positive-speed
departure of one body from a bound pair. The proof is by contradiction and has four parts:

- **I.** On any sequence with NOHIT, recurrence, `p→0`, `E+1/2=o(p²)`, `B_launch=o(p²)` and
  `C_launch` as defined, one has `C_launch = σp + o(p²)` (equation (6)).
- **II.** (6) contradicts (5) for fixed `μ>0`.
- **III.** If termination failed, the general theorem would supply such a sequence with NOHIT and
  no positive-speed departure; the sign arguments give `t_launch > 5h_*` and keep `t` above
  `4h_*` on `χ` length `p⁻⁶`, so the finite windows of part I exist. Contradiction.
- **IV.** The rational family of section 7 satisfies the antecedents and has
  `(C−σp)/p² → 4/3 > 0`, contradicting (6); on that family the outcome must in fact be a strict
  breach.

Parts I, II's limit quantifier, III and most of IV are analysis, dynamics and cited joins. The
eligible rows are the exact algebra inside I and IV and the order contradiction inside II. They
are collected first; the dropped pieces, one per clause, follow.

## Eligible obligations

Every row is a self-contained implication over the reals (or over rationals where it says so).
Hypotheses are exact scalar or component antecedents; no row assumes its own conclusion, a limit,
a height bound, an averaging identity, or a dynamical fact. `supplies` names the part of the
claim the row feeds. The last column is the proposed chemlean check shape, not a run.

| id | exact hypotheses | exact conclusion | one proof step | supplies |
|---|---|---|---|---|
| H75-01 | `m1=3/4`, `m2=1/4`, `m3=1/3`, `α=m1/(m1+m2)`, `β=m2/(m1+m2)`, `ν=αβ`, `γ=m3/(m1+m2)`, `K=1+γ`, `ρ=γ/(Kν)` | `ν=3/16`, `K=4/3`, `ρ=4/3` | substitute the fractions and reduce; `(1/3)/((4/3)(3/16))=(1/3)/(1/4)` | IV, masses |
| H75-02 | `l` an integer, `l>=1`, `n=l²`, `P=4n²/3`, `g=1+l⁻⁵`, `a=9/(64n)+1/(2n²)`, `X=(1−a²)/(1+a²)`, `Z=2a/(1+a²)` | `n,P,g,a,X,Z` are rational, `n,P,g,a>0`, `1+a²>0` | closure of `Q` under `+`, `*`, `/`; a sum and product of positives is positive; `1+a²>0` | IV, the rational launch |
| H75-03 | `n>=1`, `a=9/(64n)+1/(2n²)` | `0<a<1` | `9/(64n)<=9/64`, `1/(2n²)<=1/2`, so `a<=41/64<1`; both terms positive | IV, `X>0` |
| H75-04 | `a` real, `X=(1−a²)/(1+a²)`, `Z=2a/(1+a²)` | `X²+Z²=1` | common denominator `(1+a²)²`; `(1−a²)²+(2a)²=(1+a²)²` | IV, unit spin direction |
| H75-05 | `K>0`, `s>0`, `s²=K`, `γ>0`, `ν>0`, `ρ=γ/(Kν)`, `L>0`, `p=ρ s/L`, `σ=ν s/(2γ)` | `σp = 1/(2L)` | substitute `σ,p`; `σp=νρ s²/(2γL)=νρK/(2γL)=1/(2L)` | IV and I, definition of `σp` |
| H75-06 | `K>0`, `s²=K`, `ρ>0`, `L>0`, `p=ρ s/L` | `p² = ρ²K/L²` | square both sides; `s²=K`; `L²≠0` | IV, `p²` |
| H75-07 | `ρ>0`, `H>0`, `L>0`, `C=(L²−1−ρ²H²)/(2ρH)` | `2ρH·C = L²−1−ρ²H²` | multiply both sides by `2ρH≠0` | IV, `C` definition |
| H75-08 | `g>0`, `s=g(X,0,Z)`, `X²+Z²=1`, `h=(0,0,H)`, `H>0`, `ρ>0`, `L=s+ρh` | `|L|² = g² + 2ρgHZ + ρ²H²` | `L=(gX,0,gZ+ρH)`; sum of squares; `X²+Z²=1` | IV, `|L|²` |
| H75-09 | same as H75-08, and `C=(|L|²−1−ρ²H²)/(2ρH)` | `C = gZ + (g²−1)/(2ρH)` | substitute H75-08 into `C`; the `ρ²H²` terms cancel | IV, `C` for a circular binary |
| H75-10 | `ρ>0`, `H>0`, `L>0`, `C=(L²−1−ρ²H²)/(2ρH)`, `σp=1/(2L)` | `C−σp = (L(L²−1−ρ²H²)−ρH)/(2ρHL)` | put both terms over `2ρHL`; `2ρH·L≠0` | IV, exact form of `C−σp` |
| H75-11 | `Y=(0,P,0)`, `V=(−1,1,0)/n`, `P>0`, `n>0`, `R=|Y|`, `K>0`, `K/P=1/n²`, `B=|V|²/2−K/R` | `B=0` | `|Y|=P`, `|V|²=2/n²`; `B=1/n²−K/P=0` | IV, `B_launch=0` |
| H75-12 | `Y=(0,P,0)`, `V=(−1,1,0)/n`, `P>0`, `n>0`, `h=Y×V`, `H=|h|` | `h=(0,0,P/n)`, `H=P/n` | component cross product; `H²=(P/n)²`, `P/n>0` | IV, outer spin |
| H75-13 | `P=4n²/3`, `n>0`, `H=P/n` | `H=4n/3` | substitute `P`; cancel `n` | IV, `H` value |
| H75-14 | `Y=(0,P,0)`, `V=(−1,1,0)/n`, `h=(0,0,P/n)`, `P=4n²/3`, `n>0`, `K=4/3`, `R=P`, `N=Y/R`, `A=V×h/K−N` | `A=(1,0,0)` | `V×h=(P/n²,P/n²,0)`; `P/(n²K)=1`; `N=(0,1,0)`; subtract | IV, `A` is the first unit vector |
| H75-15 | `A=(1,0,0)`, `N=(0,1,0)` | `A·N=0` | `.` is componentwise; the only nonzero entries meet no partner | IV, alignment value |
| H75-16 | `q=(0,g²,0)`, `u=(−Z,0,X)/g`, `g>0`, `X²+Z²=1`, `s=q×u` | `s=g(X,0,Z)`, `|s|=g` | cross product `(g²X/g,0,g²Z/g)`; norm `g√(X²+Z²)=g` | IV, inner spin |
| H75-17 | `q=(0,g²,0)`, `u=(−Z,0,X)/g`, `g>0`, `X²+Z²=1`, `r=|q|` | `r=g²`, `|u|=1/g` | `|q|=g²`; `|u|²=(X²+Z²)/g²=1/g²`; `g>0` | IV, inner radii |
| H75-18 | `q=(0,g²,0)`, `u=(−Z,0,X)/g`, `s=g(X,0,Z)`, `g>0`, `r=g²`, `b=u×s−q/r` | `b=0` | `u×s=(0,X²+Z²,0)=(0,1,0)`; `q/r=(0,1,0)`; subtract | IV, circular binary |
| H75-19 | `s=g(X,0,Z)`, `g>0`, `X²+Z²=1`, `k=s/|s|`, `N=(0,1,0)` | `k·N=0` | `|s|=g`, so `k=(X,0,Z)`; dot with `(0,1,0)` is `0` | IV, `k·N` |
| H75-20 | `μ>0`, `μ<=1`, `k·N=0` | `1−(k·N)² ≥ μ` | substitute `k·N=0`; the left side is `1`; `1>=μ` | IV, first inequality of (2) |
| H75-21 | `n>0`, `ρ=4/3`, `H=4n/3`, `a=9/(64n)+1/(2n²)` | `2a − 1/(2ρH) = 1/n²` | `2ρH=32n/9`; `1/(2ρH)=9/(32n)`; `2a=9/(32n)+1/n²`; subtract | IV, exact core of `C−σp` |
| H75-22 | `γ>0`, `g>0`, `P>0` | `γg⁴/(4P³) > 0` | a product and quotient of positives is positive | IV, sign of the breach coefficient |
| H75-23 | `μ>0`, `ε>0`, `ε<μ`, `p>0`, `d` real, `|d|<εp²`, `|d|≥μp²` | contradiction | `μp² ≤ |d| < εp² < μp²` | II, (6) against (5) |
| H75-24 | `m1,m2,m3>0` rational, `a1,a2,a3` rational vectors, `M=m1+m2+m3`, `G=(m1a1+m2a2+m3a3)/M` | `G` and each `a_i−G` are rational | `Q` is closed under `+`,`*`,`/`; `M>0` | IV, centre-frame translation |

H75-23 is the only row that closes a logical step of the contradiction. Its premise
`|d|<εp²` is supplied by the dropped limit passage from (6), not assumed as a conclusion.
H75-21 is the exact identity that leaves `1/n²`; the `o(n⁻²)` correction and the ratio limit are
dropped.

## Coverage of the claim

Every clause of H75 is either an eligible row or a named dropped piece below.

- **Part I, identity (6).** The definitional chain is H75-05 (`σp=1/(2L)`), H75-06 (`p²`),
  H75-07 to H75-10 (`C` and `C−σp` in exact form). Every estimate that turns these into
  `C_launch=σp+o(p²)` is D-I1 to D-I7.
- **Part II, contradiction.** H75-23 is the order contradiction. Choosing `η,S` so that (6)
  gives `|C−σp|<μp²` is D-II1. `ε=μ/2` supplies H75-23's `ε<μ`.
- **Part III, termination.** None is eligible. D-III1 to D-III5.
- **Part IV, the rational family.** Mass arithmetic H75-01; parameter rationality and positive
  spin components H75-02 and H75-03; the unit spin direction H75-04; `σp` H75-05; `p²` H75-06;
  `C` H75-07 to H75-09; `C−σp` exact form H75-10; outer `B=0` H75-11; outer spin H75-12, H75-13;
  `A=(1,0,0)` H75-14 and `A·N=0` H75-15; inner spin and circularity H75-16 to H75-18; alignment
  `k·N=0` H75-19 and the first projection test H75-20; the exact `1/n²` cancellation H75-21;
  the sign of the breach coefficient H75-22; the centring H75-24. The limits, the clearance
  comparison, the ratio `(C−σp)/p²→4/3`, and the averaged value of `p²D(t_launch)` are
  D-IV1 to D-IV10.
- **Search output and disjointness.** D-III1 covers the search; the remark that the events need
  not be disjoint is D-REMARK.

## DROPPED (ineligible, with reason)

Each dropped piece names the clause it covers and why it is ineligible: A06 (FTC2 / definite
integrals), A15 (symbolic sine and cosine at a symbolic angle), wave-integral composition, a
cited mathematical source, an unproved read-only join, external analysis, or numerical evidence.

**D-I1 `t_launch = o(1)`, note 185 (2).** Cited asymptotic estimate from note 185 section 2.
Reason: cited source and external analysis; no elementary antecedent.

**D-I2 drift `t = o(1)` on a fixed polynomial number of circuits, note 185 section 3.** Reason:
external analysis over a time window; uses the exponential drift estimate. Not a finite algebra
step.

**D-I3 `|A|→1` and `|b| = o(p²)` on the windows.** Reason: cited hand estimates from note 185
section 2 (conic identity, binary floor). Unproved read-only join.

**D-I4 alignment `k×A→0` and `c = O(p)`, note 185 section 5 and note 100 section 3.** Reason:
unproved read-only join; its derivation uses angles and rotations (A15).

**D-I5 `v→0` at the initial node by sign persistence and uniform alignment.** Reason: external
analysis (a sign argument over an interval); no finite step.

**D-I6 `C` changes by `O(p³)` moving launch to the first section, and by `O(p⁶)` under the
canonical change.** Reason: cited estimates and Taylor remainder; external analysis. The exact
part `C=σp+p²v` is the definition of `v` and carries no content.

**D-I7 assembling (6) from D-I1 to D-I6.** Reason: composition of limits and cited estimates;
external analysis.

**D-II1 from `o(p²)` choosing `η,S` with `|C−σp|<μp²`.** Reason: the quantifier passage over a
sequence (`p→0`); external analysis. H75-23 is only the final order contradiction.

**D-III1 the search in part 3 of the general theorem.** Reason: cited theorem and read-only join
about its output (`general_theorem.chem.py` part 3).

**D-III2 sections 2 to 4 exclude (3).** Reason: quoted hand result of notes 186 and 185; not
reproved here.

**D-III3 the negative sign excludes `t_launch < −h_*`.** Reason: quoted hand sign argument
(section 5 of note 186); external analysis.

**D-III4 `t_launch > 5h_*` and `t` stays above `4h_*` for `χ` length `p⁻⁶`.** Reason: the
exponential drift estimate and an angle budget; external analysis (and A15 for the angle).

**D-III5 if the angle is never reached, `t <= C₁ξ_ph` bounds `R` and forces infinite angle.**
Reason: external analysis and order argument, not finite algebra.

**D-IV1 "all distances exceed one for large `l`".** Reason: large-parameter / numerical evidence;
no bound is exhibited.

**D-IV2 "translate to the centre frame".** Reason: the statement about the physical frame is a
read-only join. Its rational-arithmetic content is isolated as H75-24; the geometric reduction is
not claimed.

**D-IV3 alignment and the first projection test "in the limit".** Reason: limit statement plus the
note 100 join. The exact values are H75-15, H75-19 and H75-20; the limiting assertion is dropped.

**D-IV4 `2ρ s·h → 1`.** Reason: asymptotic limit; external analysis.

**D-IV5 clearance `E+1/2` asymptotic to `l⁻⁵` and larger than a fixed multiple of `p³`.**
Reason: asymptotic expansion and numerical comparison.

**D-IV6 `C−σp = 1/n² + o(n⁻²)` and `|L| = ρH + O(1/n)`.** Reason: Taylor expansion / asymptotic
analysis. The exact identity `2a−1/(2ρH)=1/n²` is H75-21; the error term is dropped.

**D-IV7 `p² ~ 3/(4n²)`.** Reason: asymptotic ratio; the exact identities are H75-06.

**D-IV8 `(C−σp)/p² → 4/3`.** Reason: limit of a quotient of asymptotic expansions; external
analysis.

**D-IV9 strict breach `p²D(t_launch) = γg⁴/(4P³) + o(P⁻³) > 0`.** Reason: averaged quadrupole
value, canonical change and remainder; needs A06, wave-integral composition and cited averaging
from note 185. Only the positivity of the coefficient is H75-22.

**D-IV10 `1−(k·m)² → 1`.** Reason: asymptotic geometric limit (the second inequality of (2) for
the example); external analysis.

**D-REMARK the two events need not be disjoint.** Reason: a remark about the search output, not a
mathematical step; nothing to prove.

## Boundary

This ledger does not close H75 and does not decide NOHIT for the included inputs. It isolates 24
exact algebra and order obligations, most of which are bookkeeping inside the section 7 example.
The child's claim rests on D-I1 to D-IV10, which are the hand analysis, the cited joins, the
general-theorem search, and the averaging that the project rules require to be proved elsewhere.
The H7 parent leaf already records the sign arguments and the limit statements as its D3.
