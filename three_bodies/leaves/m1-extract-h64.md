# m1-extract-h64: mechanical micro-ledger for child H64 under parent H6

Date: 2026-12-14. Read-only extraction. This file adds no proof program and edits no existing
file. It does not close H64 or its parent H6 and claims no strict closure.

## Scope and sources

Child **H64** under parent **H6** of [`LEAF_B.md`](../../LEAF_B.md): "Carry H3 and H4 through the
loss of powers of width". Read for this extraction:

* [`185-b-shrinking-band.md`](../notes/185-b-shrinking-band.md): **read**, section 5 in full,
  with sections 1 to 4 for the notation and the inputs (1), (2), (3), (4), (5), (6).
* The directly linked dependency ledger
  [`r2-g6c-h64-width-exponent-choice.md`](r2-g6c-h64-width-exponent-choice.md): **read** in
  full. It states the finite-exponent form S of section 5 and names the seven inputs I1 to I7.
  Its program [`r2-g6c-h64-width-exponent-choice.totum.py`](r2-g6c-h64-width-exponent-choice.totum.py)
  is the only program referred to; its `CHECKED` mark below means "proved there in this exact
  form, variable names may differ".
* The sibling [`r2-g6c-h64-no-crossing-exclusion.md`](r2-g6c-h64-no-crossing-exclusion.md):
  headers, statement and its joins J1 to J4 **read**, only to locate the blockers of the
  localisation and crossing parts. Nothing of its hand argument is used as an antecedent.

No paper was read. Nothing here rests on a quoted source.

The pieces that no program checks (the graph construction of note 184, the invariant circle
theorem, the averaging inputs I1 to I7, the localisation estimates and the crossing) are named in
DROPPED. They are not antecedents of any eligible row.

## Rule used

Eligible: one self-contained implication over real scalars with exact antecedents and **one**
proof step: a polynomial identity, a substitution, a rearrangement, a sign division, an addition
of two inequalities, a product or quotient identity, or an integer order/max step. A geometric or
scalar fact is admitted only as an exact antecedent, never as a conclusion. Dropped: anything
needing `A06` (FTC2), `A15` (symbolic trigonometry or a trigonometric atom), wave-integral
composition, a cited mathematical source, an unproved read-only join, external analysis (limits,
continuity, IVT, Gronwall, compactness), or numerical evidence.

No desired conclusion is placed among a row's hypotheses. No row uses a float, a trigonometric
atom, an integral, or a limit. `pi` in C3 and C5 is a positive real constant, never a
trigonometric expression.

## Notation

`0 < p <= 1`, `0 < d <= 1`, `eps = p d`, `q = 1/p`, `L = log q`, `le = log(1/eps)`,
`h* = exp(-a q^3)`, `j = t/d`, `a3 in {0,1}`, `m = B + J`. `p0, d0, eta, a` are positive
thresholds; `J, J0, k, M, M0, B, c_P, c_prim, c_base, c_circ` are integers, with `k` the fixed
circuit-count power of I7.

## The exact remaining claim

**H64 (note 185 section 1).** There exist `a, d0, eta, p0 > 0` such that for `0 < p < p0`,
`|E + 1/2| <= eta p^2` and `h* <= d <= d0`, no safe segment goes from `t = 5d` to `t = 2d`, or
the reverse.

**The finite-exponent subclaim (note 185 section 5, Statement S of the linked ledger).** There
are integers `n_D, B, M0, J0` (with `J0 >= k+6`), independent of the orbit, of the crossing
length and of `(p,d)`, such that for every integer `J > J0` and every `a > 0` with
`a(B+J+10) < b0`, there are `p0, d0 > 0` for which, if `0 < p < p0` and `h* <= d <= d0`:

1. the F-error (6) is `o(eps^J)` uniformly in `d`;
2. the gap condition (i), the graph iteration R1, the area and circle conditions R2 and the base
   error R3 hold on the band;
3. the invariant circle exists in the strip near `j = 7/2`.

H64 then follows by the localisation and crossing argument of section 5. The eligible rows below
are the scalar bookkeeping and order content of items 1 to 3, the threshold packaging, and the
`j`-coordinate arithmetic of the traverse. Everything dynamical or geometric is in DROPPED.

## Eligible micro-obligations

Total: **33** rows. `CHECKED` = proved in the linked program
`r2-g6c-h64-width-exponent-choice.totum.py`; `NEW` = same one-step rule, not yet in that program.

### E. Every power of `p` and `d` is a power of `eps`

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H64-E01 | `0<p<=1, 0<d<=1, eps=p*d` | `eps<=p` and `eps<=d` | multiply `p<=1` by `d>0`; multiply `d<=1` by `p>0` | eps conversion for E05, E06, P06, P08 | NEW |
| H64-E02 | `0<p<=1, 0<d<=1, eps=p*d` | `p^5 >= eps^5` | `eps^5=p^5*d^5`, and `d^5<=1` | gap `a3=0` is at least `eps^5` | CHECKED |
| H64-E03 | `0<p<=1, 0<d<=1, eps=p*d` | `d*p^5 >= eps^6` | `eps^6=p^6*d^6=(d*p^5)*(p*d^5)`, and `p*d^5<=1` | gap `a3=1` is at least `eps^6` | CHECKED |
| H64-E04 | `0<p<=1, 0<d<=1, eps=p*d` | `p^2*d >= eps^3` | `eps^3=p^3*d^3=(p^2*d)*(p*d^2)`, and `p*d^2<=1` | area density, exponent chain | CHECKED |
| H64-E05 | `0<p<=1, 0<d<=1, eps=p*d` | `1/d <= 1/eps` | `eps<=d` from E01; `eps,d>0` so reciprocals reverse | inverse powers of `d` | CHECKED |
| H64-E06 | `0<p<=1, 0<d<=1, eps=p*d` | `1/(p^3*d^(3/2)) <= 1/eps^3` | `0<d<=1` gives `d^3<=d^(3/2)`, so `eps^3=p^3*d^3<=p^3*d^(3/2)`; reciprocals | `omega` size `O(eps^-3)` for the `eps^9` shear | CHECKED |
| H64-E07 | `eps>0` | `eps^12 * eps^(-3) = eps^9` | exponent law `12-3=9` | derivative `eps^-3` scaled by `eps^12` | CHECKED |
| H64-E08 | `0<p<=1, 0<d<=1, eps=p*d` | `eps^9 <= p^4*p^5` | `eps^9=p^9*d^9<=p^9=p^4*p^5` | shear is a factor `p^4` below the `a3=0` gap | CHECKED |
| H64-E09 | `0<p<=1, 0<d<=1, eps=p*d` | `eps^9 <= p^4*(d*p^5)` | `eps^9=p^9*d^9<=p^9*d=p^4*(d*p^5)`, and `d^9<=d` | shear below the `a3=1` gap | CHECKED |
| H64-E10 | `0<eps<=1, J,n` nonneg integers, `J>=n` | `eps^J <= eps^n` | `eps^J=eps^n*eps^(J-n)`, and `eps^(J-n)<=1` | a larger `J` covers every smaller requirement | CHECKED |

### P. Finite exponent choice, exponential and drift arithmetic

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H64-P01 | `eps>0, E/eps^12 <= u` | `E <= eps^12*u` | multiply by `eps^12>0` | unscale the zero error | CHECKED |
| H64-P02 | `eps>0, E/eps^12 <= eps^(M+5)` | `E <= eps^(M+17)` | `E<=eps^12*eps^(M+5)=eps^(M+17)` | R1 total exponent `M+17` (the 12 added) | NEW |
| H64-P03 | `a>0, m>0, b0>0, q>0, L>=0, le>=0, L<=q, le<=L+a*q^3, 10*a*q^2>=m, a*(m+10)<b0` | `m*le - b0*q^3 <= -(b0-a*(m+10))*q^3 < 0` | `m*L<=10*a*q^3` and `m*le<=m*L+m*a*q^3<=a*(m+10)*q^3`; subtract `b0*q^3`; use `a*(m+10)<b0` | the F-error exponent is negative | CHECKED |
| H64-P04 | `eps>0, m>0, b0>0, q=1/p>0, le=log(1/eps), delta=b0-a*(m+10)>0, m*le-b0*q^3<=-delta*q^3` | `eps^(-m)*exp(-b0*q^3) <= exp(-delta*q^3) < 1` | `eps^(-m)*exp(-b0*q^3)=exp(m*le-b0*q^3)<=exp(-delta*q^3)`, and `delta*q^3>0` | item 1: algebraic core of `o(eps^J)` (the limit itself is D10) | NEW |
| H64-P05 | `a>0, k>0, b0>0, q>0, L>=0, ld>=0, L<=q, a*q^2>=k, b0>=2*a, ld>=-a*q^3` | `k*L - b0*q^3 <= ld-(b0-2*a)*q^3` | `k*L<=k*q<=a*q^3` and `ld>=-a*q^3`; add and collect `-(b0-a)*q^3` on both sides | drift over `p^-k` circuits stays below `d` | CHECKED |
| H64-P06 | `p>0, d>0, eps=p*d, B>=0, k>=0, 0<p<=1, 0<d<=1` | `p^(-(k+5))*d^(-1)*eps^(-B) <= eps^(-(B+k+6))` | LHS `=p^(-(B+k+5))*d^(-(B+1))`, RHS `=p^(-(B+k+6))*d^(-(B+k+6))`, ratio `=p*d^(k+5)<=1` | repaired drift factor `eps^-B` | NEW |
| H64-P07 | `a>0, b0>0, B>=0, J>=k+6, k>=0, a*(B+J+10)<b0` | `a*(B+k+16)<b0` | `B+k+16<=B+J+10`; multiply by `a>0`; chain | `J0>=k+6` makes the repaired drift choice follow | NEW |
| H64-P08 | `p>0, d>0, eps=p*d, a>0, 0<eps<=1, q=1/p, L=log q, le=log(1/eps), L<=q, le<=L+a*q^3` | `p^(-5)*le <= (1+a)*eps^(-8)` | `p^(-5)*le<=p^(-5)*(q+a*q^3)=p^(-6)+a*p^(-8)<=eps^(-6)+a*eps^(-8)<=(1+a)*eps^(-8)` using `q<=1/eps` and `eps<=1` | the discarded length is at most a fixed power `eps^-8` | NEW |
| H64-P09 | `eps>0` | `(eps^(-12))^5 = eps^(-60)` and `5+60=65` | power law `12*5=60`; arithmetic | graph derivative count `65` (`5` fixed-point size plus `60`) | NEW |
| H64-P10 | `M` integer, `c_P>=0, c_prim>=0, M>=13, M>=65+c_P+4+c_prim` | `M>12` and `M-65-c_P>=4+c_prim` | `13>12`; rearrange the second bound | `M0` choice meets the scaling and circle requirements | NEW |
| H64-P11 | `0<p<=1/2, 0<d<=1` | `4*p^3*d^(3/2) <= 1/2` | `d^(3/2)<=1` and `p^3<=1/8`; `4*(1/8)=1/2` | strip width below `1/2`, so the circle fits near `j=7/2` | NEW |
| H64-P12 | `B>=0, J>=0, b0>0, m=B+J` | `a:=b0/(2*(m+10))` satisfies `a>0` and `a*(m+10)=b0/2<b0` | substitute; positivity of `b0` and `2*(m+10)` | existence of `a` with `a(B+J+10)<b0` | NEW |
| H64-P13 | `0<p<=1, eps>0, M` integer | `p^5*eps^M <= eps^M` | `p^5<=1`; multiply by `eps^M>0` | the `p^5` in the tube-entry error is not a loss | NEW |
| H64-P14 | `eps=p*d, p>0, d>0, a3 in {0,1}` | `eps^9/(d^a3*p^5) = p^4*d^(9-a3)` | substitute `eps=p*d`; `p^9/p^5=p^4`; `d^9/d^a3=d^(9-a3)` | base error is `O(p^4*d^(9-a3))`, free of segment length after C04 | NEW |

### C. Case arithmetic of the traverse and the band

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H64-C01 | `d>0, t=5*d` (resp. `t=2*d`) | `j=t/d=5` (resp. `j=2`) | substitute `t`, cancel `d` | `t=5d -> j=5` and `t=2d -> j=2`; both directions use the same two endpoints | NEW |
| H64-C02 | a half-unit buffer | `5-1/2=9/2` and `2+1/2=5/2` | arithmetic | the spare half units of section 5 | NEW |
| H64-C03 | none | `5/2 <= 7/2 <= 9/2` | arithmetic | the circle near `j=7/2` lies inside the working band | NEW |
| H64-C04 | `0<r<1, s>=0, s*(1-r)<=1` | `(1+r*s)*(1-r)<=1` | `(1+r*s)*(1-r)=(1-r)+r*s*(1-r)<=(1-r)+r=1` | geometric sum bound free of the segment length | CHECKED |
| H64-C05 | `0<p<=1, 0<d<=1, eps=p*d` | `2*pi*p^2*d >= 2*pi*eps^3` | E04 multiplied by `2*pi>0` | restricted-area density `2*pi*p^2*d` is at least `2*pi*eps^3` | NEW |

### M. Threshold monotonicity (the "take a minimum of finitely many thresholds" step)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H64-M01 | `eta'<=eta, p>0, abs(E+1/2)<=eta'*p^2` | `abs(E+1/2)<=eta*p^2` | `eta'*p^2<=eta*p^2`; chain | `eta` may be shrunk | NEW |
| H64-M02 | `0<p<p0', p0'<=p0` | `0<p<p0` | chain | `p0` may be shrunk | NEW |
| H64-M03 | `a'<=a, p>0, exp(-a'/p^3)<=d` | `exp(-a/p^3)<=d` | `a'<=a` gives `exp(-a'/p^3)>=exp(-a/p^3)`; chain | H64 for `a` restricts to every smaller `a` | NEW |
| H64-M04 | `d<=d0', d0'<=d0` | `d<=d0` | chain | `d0` may be shrunk | NEW |

## Coverage of H64's claim

| case of the claim | eligible rows | dropped pieces |
| --- | --- | --- |
| `eps` powers / every `p,d` power is an `eps` power | E01, E04, E05, E06, E08, E09, P06, P08, P09, P14 | D1, D2, D3 |
| F-error item 1: `o(eps^J)` uniformly in `d` | P03, P04 | D1, D3, D10 |
| gap condition (i): shear `eps^9` below gap `kappa*d^a3*p^5` | E02, E03, E07, E08, E09, E10 | D4 |
| graph iteration R1 and tube entry | P02, P09, P10, P13, C04 | D4, D8 |
| area and circle conditions R2 | C05, P11, C03 | D5, D6 |
| base error R3 and the length-free sum | C04, P14 | D3, D7 |
| window and drift conditions R5 | P05, P06, P07, P08 | D7, D13 |
| choice of `J`, then `a`, then `p0,d0` | E10, P12, P07 | D8, D9, D23 |
| thresholds `eta, d0, p0` monotone | M01, M02, M03, M04 | D9 |
| traverse endpoints `t=5d`, `t=2d` and both directions | C01, C02 | D11, D12 |
| half-unit buffers and working band `j in [5/2,9/2]` | C02, C03 | D12 |
| suppose failure; counterexample with `p,d,eta -> 0` | none (packaging only) | D10 |
| localisation of the central traverse | none | D2, D13, D14, D15, D16, D17, D18, D19 |
| crossing the circle near `7/2` contradicts exclusion | none | D20 |
| constants, effectivity, dependence on orbit and crossing length | P10, P12 | D23 |
| excluded routes / numerical evidence / prose | none | D21, D22, D24 |

Every clause of H64's finite-exponent claim and of the no-crossing statement is either an
eligible row or a named dropped piece. No clause is unaccounted for.

## DROPPED (ineligible, with reason)

**D1 — Input I1, the F bound (1) of note 185.** `F = O(exp(-b0/p^3)*xi^3)` with `n_D` derivatives
on smaller domains, from the averaging of note 52. Reason: read-only join and cited source; no
program checks it. Ineligible: unproved read-only join / cited mathematical source.

**D2 — Input I2, the twist (5) of note 185.** `p^3*omega = (K/I^3)*(rho/(2D))^(3/2)*(1+O(p^4))`
in `C^8` uniformly in `d`, with a nonvanishing `j` slope. Reason: read-only join; the sibling
`r2-g2-scaled-secular-d-powers` disputes the `O(p^4)` with a float run. Ineligible: read-only
join; the disputed surrogate is numerical evidence (D22).

**D3 — Input I3, the F-perturbation bound (6).** The lifted return map with and without `F`
differs in `C^8` by `C*eps^(-B)*exp(-b0/p^3)`; the triangular `(j,z,lambda)` structure removes
any `exp(period)` factor. Reason: read-only join, and its proof is a Gronwall argument in the
notes. Ineligible: unproved read-only join / external analysis.

**D4 — Input I4, the graph iteration, zero threshold and tube entry of note 184.** Gap
`kappa*d^a3*p^5`, shear `O(eps^9)`, normal diagonal `O(eps^12)`, quadratic remainder `O(eps^12)`,
eigenbasis change `P`. Reason: cited construction and read-only join. Only its exponent
bookkeeping survives as E02, E03, E08, E09, E10, C04. Ineligible: cited source / read-only join.

**D5 — Input I5, the area density `2*pi*p^2*d` on the approximate graph and the cost of the
primitive coordinates as fixed powers of `eps^-1`.** Reason: a Jacobian/coordinate computation
read from note 184. Only the scalar lower bound survives as C05. Ineligible: geometric
hypothesis, read-only join.

**D6 — Input I6, the invariant circle theorem.** `C^4`-smallness of `phi` in the chart
`(lambda,r)` with an absolute threshold; source status as in note 184 and the h43 leaves.
Reason: a cited theorem, not reopened. Ineligible: cited mathematical source.

**D7 — Input I7, the per-circuit drift and the polynomial circuit count of a window.** One
circuit moves `t` by `O(p^-5*exp(-b0/p^3))`; a window holds at most `p^-k` circuits. Reason:
read-only join. Only the scalar drift chain survives as P05 to P08. Ineligible: read-only join.

**D8 — The order of choice and its acyclicity.** `n_D -> b0 -> B` and `M0 -> J0 -> J -> a`; `B`
does not depend on `J`, `M0` not on `J` or `a`. Reason: a reading of the dependency structure,
not an implication. Ineligible: read-only join.

**D9 — "None of these choices depends on a crossing length or on the orbit."** Reason: a prose
claim about the construction, not a scalar step. Ineligible: read-only join.

**D10 — Negation of H64 and extraction of a counterexample sequence.** "Suppose section 1 fails;
take counterexamples with `p,d,eta -> 0`, restrict to a traverse." Reason: quantifier negation
plus subsequence/limit selection. Ineligible: external analysis (compactness/limits).

**D11 — The reverse direction ("or the reverse").** Treating `t=2d -> 5d` like `t=5d -> 2d`.
Reason: the identification is time-reversal symmetry of the dynamics, not a scalar fact. Only
the endpoint arithmetic survives as C01. Ineligible: external/physical symmetry.

**D12 — "The traverse meets the band `j in [5/2,9/2]`" and "work between `j=9/2` and `j=5/2`".**
Reason: `j` varies continuously along the orbit, so a traverse from `j=5` to `j=2` passes
through the band: an intermediate-value/continuity argument. Only the buffer arithmetic survives
as C02. Ineligible: external analysis (IVT/continuity).

**D13 — "Each point of the band has both angular windows needed in note 184 section 2."** Reason:
read-only join combining I7 with the window argument of note 184. Ineligible: read-only join.

**D14 — "In physical coordinates `|A| -> 1` and `|b|/p^2 -> 0` by (2) and the binary test."**
Reason: read-only join from notes 89, 183, 185; the limit is not a one-step implication.
Ineligible: read-only join / external limit.

**D15 — The finite-window argument of note 100.** Fixed secular length, then length `1/|c|` if
`|c|/p` is unbounded; bounded `xi,zeta` only. Reason: cited hand argument from note 100.
Ineligible: cited mathematical source.

**D16 — "The angular clocks in the two coordinate systems have ratio `1+O(p^6)`."** Reason:
read-only displacement estimate; used only to transport alignment between charts. Ineligible:
read-only join.

**D17 — "This gives alignment and `c = O(p)` uniformly."** Reason: read-only join from note 184,
h321 and the multipliers `(1-5c^2)/4`, `(11-15c^2)/4` (trigonometric/geometric model).
Ineligible: read-only join / trigonometric model.

**D18 — Last-window section differences.** `D0*C = O(p^4)`, `D0*phi = C - sigma*p + O(p^3)`,
changes of `q0, l^2, X, Y1` are `O(p^4)` in one circuit; hence `D0*C = O(p^4)` and
`D0*phi = C - sigma*p + O(p^3)`. Reason: read-only join from note 183 (2). Ineligible: read-only
join.

**D19 — "Bounded slopes of `v` and uniform alignment give `v -> 0`"; the sign of `phi` is
locally constant so the central traverse lies in one neighborhood.** Reason: external limit and
continuity arguments. Ineligible: external analysis.

**D20 — "After discarding the two ends the comparison orbit would cross the circle near `7/2`,
in one direction or the other."** Reason: the crossing conclusion EXCL of
`h5-graph-crossing-contradiction` / note 184 section 5, used as a cited theorem. Ineligible:
cited source / unproved read-only join.

**D21 — `A06` (FTC2 / any definite integral), `A15` (symbolic trigonometry or a trigonometric
atom), wave-integral composition.** No eligible row uses an integral, a derivative through the
fundamental theorem, a trigonometric atom, or a phase average. `pi` in C03 and C05 is a positive
real constant and an integer multiple, never a trigonometric expression. Ineligible for the
build: not used, and any route through them is excluded by the round rule.

**D22 — Numerical evidence / float runs.** In particular the sibling's float evidence that the
(5) relative error is `O(p^4/d)`. Reason: a float run is evidence, not proof. Ineligible:
numerical evidence (it would also change D2).

**D23 — Effective values of `b0, B, kappa, M, delta0, c_P, c_prim, c_base, c_circ` and the
existence of `a, d0, eta, p0`.** Reason: the constants come from the read-only inputs I1, I3,
I4, I6, I7. Only the order/max bookkeeping survives as E10, P07, P10, P12. Ineligible: depends
on read-only joins.

**D24 — Prose commentary and "subject to the hand arguments cited above"; the closing remark
that the constants are ineffective.** Reason: not an obligation of the claim. Ineligible: prose.

## What this does not do

The ledger splits H64's finite-exponent claim into 33 self-contained real-scalar implications and
separates the non-elementary pieces as D1 to D24. It proves none of the rows here and writes no
program. The graph construction (D4), the invariant circle theorem (D6), the averaging inputs
(D1 to D3), the localisation estimates (D13 to D19) and the crossing (D20) are untouched, so H64
stays open and H6 remains a HAND proposal. No claim of strict closure is made.
