# m1-extract-h331: mechanical micro-ledger for child h331-spin-mismatch-vanishes

Date: 2026-12-14. Read-only extraction. This file adds no proof program and edits no existing
file. It does not close h331 or its parent H3 and claims no strict closure.

## Scope and sources

Child **h331** under parent **H3** of [`LEAF_B.md`](../../LEAF_B.md), carrying H3's third input
(H33). Read for this extraction:

* [`h331-spin-mismatch-vanishes.md`](h331-spin-mismatch-vanishes.md) and its program
  [`h331-spin-mismatch-vanishes.chem.py`](h331-spin-mismatch-vanishes.chem.py) (6 theorems, no
  `sorry`; `uv run chemlean` reports `ok (6 theorems; resting 6 on assumptions)`).
* The directly linked parent framing only: the H33 row of
  [`m1-extract-h3.md`](m1-extract-h3.md) and the H3 status line of
  [`H-CLOSURE.md`](H-CLOSURE.md) (H3 NOT CLOSED; h331 conditional).

No note and no outside paper was read for this extraction. Nothing here rests on a quoted source.

## The exact remaining claim of h331

The scalar conclusion the leaf proves, stated exactly as in the leaf:

> **h331.** Fix the band, the diagonal choice, `Delta = 2 pi a0 p^3`, `s = p^2 tau`,
> `v = (C - sigma p)/p^2`, and a window of consecutive sections whose `s`-range has length at
> least `lambda > 0`. There are constants `M, c1, eps0 > 0` and `p0 > 0` such that for every
> `eps <= eps0`, every `p <= p0`, and every section in such a window,
> `v^2 <= 8 M eps + 2 M c1 lambda p`.
> No a priori bound on `v` is assumed. The dependence `M, c1` on J1/J2 only is a join.

The proof's cases: `V = |v| = 0`; `V > 0` with Case A `V <= 2 M lam`; `V > 0` with Case B
`V > 2 M lam` (excluded for small `eps, p`); the small-`l` granularity case; and the placement
of the section (one side of `s0` has `s`-length at least `lam = lambda/2`). Every case is a row
or a named dropped piece below.

## Rule used

Eligible: one self-contained implication over real scalars with exact antecedents and **one**
proof step: a polynomial identity, a substitution, a rearrangement, a sign division, an addition
of two inequalities, or a quotient/remainder identity. A geometric or scalar fact is admitted
only as an exact antecedent, never as a conclusion. Dropped: anything needing `A06` (FTC2),
`A15` (symbolic trigonometry or a trigonometric atom), wave-integral composition, a cited
mathematical source, an unproved read-only join, external analysis, or numerical evidence. No
desired conclusion is placed among a row's hypotheses.

Legend. **CHECKED** = the leaf's own program proves the row in this exact form (variable names
may differ). **NEW** = same one-step rule, elementary, not yet in that program. Every row is
real algebra or order; no row uses a float, a trigonometric atom, an integral, or a limit.

## Eligible micro-obligations

### (P) The mismatch, its size, and its per-section slopes (leaf section 2)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H331-P0 | `rho>0, H>0, Lsq=S^2+2*rho*H*c*S+rho^2*H^2, C=(Lsq-1-rho^2*H^2)/(2*rho*H)` | `C = c*S + (S^2-1)/(2*rho*H)` | substitute `Lsq`, cancel `rho^2*H^2` | algebra of `C` before the `O(p^3)` read | CHECKED (F2) |
| H331-P1 | `p>0, B>=0, C-sigma*p = p^2*v, -B*p <= C-sigma*p <= B*p` | `-B/p <= v <= B/p` | divide both bounds by `p^2>0` | (a) `|v|=O(1/p)` | NEW |
| H331-P2 | `Delta>0, B>=0, c3>=0, |v|<=B/p, |e|<=c3*p^3, phi1-phi0=Delta*(p^2*v+e)` | `|phi1-phi0| <= Delta*(B*p+c3*p^3)` | `p^2*|v|<=B*p`, triangle inequality, factor `Delta` | step size, section 3 | NEW |
| H331-P3 | `a0>0, 0<p<=1, B>=0, c3>=0, Delta=2*pi*a0*p^3` | `Delta*(B*p+c3*p^3) <= 2*pi*a0*(B+c3)*p^4` | substitute `Delta`; `B*p^4+c3*p^6 <= (B+c3)*p^4` since `p^6<=p^4` | increment `O(p^4)` (P2+P3) | NEW |
| H331-P4 | `Delta>0, D0v=(v1-v0)/Delta, |D0v|<=M*p^2` | `|v1-v0| <= M*p^2*Delta` | multiply by `Delta>0` | (b) per-section slope of `v` | NEW |
| H331-P5 | `s0=p^2*tau0, s1=p^2*tau1, tau1-tau0=Delta` | `s1-s0 = p^2*Delta` | substitute and factor `p^2` | (b) `s`-increment | NEW |
| H331-P6 | `p>0, Delta>0` | `Delta*p^3 = p*(p^2*Delta)` | exponent law and associativity | (c) `Delta p^3/p^2 = Delta p` per `s`-unit | NEW |

### (L) The lift: scalar separation of the `pi Z` neighbourhoods (leaf section 3)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H331-L1 | `pi>0, eps>=0, j integer, |phi-j*pi|<=eps, |phi1-(j+1)*pi|<=eps` | `|phi1-phi| >= pi-2*eps` | reverse triangle on `(phi1-(j+1)pi)-(phi-jpi)=phi1-phi-pi` | adjacent neighbourhoods are `pi-2eps` apart | NEW |
| H331-L2 | `eps>=0, D>=0, D<pi-2*eps, |phi1-phi|<=D, |phi-j*pi|<=eps` | `|phi1-j*pi| <= eps+D` and `|phi1-j*pi| < pi-eps` | triangle inequality, substitute `D<pi-2eps` | step `<pi-2eps` cannot change `j` | NEW |
| H331-L3 | `eps>=0, |phi_a-j*pi|<=eps, |phi_b-j*pi|<=eps` | `|phi_b-phi_a| <= 2*eps` | subtract `j*pi`, triangle inequality | total travel `<=2eps` on the window | NEW |

### (W) Window arithmetic: `V=0`, Case A, Case B exclusion (leaf section 4)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H331-W0 | `M>0, eps>=0, c1>=0, lambda>0, p>0, V=0` | `V^2 <= 8*M*eps+2*M*c1*lambda*p` | `V^2=0`, RHS is a sum of nonnegatives | case `V=0` | NEW |
| H331-W1 | `lambda>0, d1>=0, d2>=0, d1+d2>=lambda` | `2*max(d1,d2) >= lambda` | if both `<lambda/2` then sum `<lambda` | one side of `s0` has length `>=lam=lambda/2` | NEW |
| H331-W2 | `V>0, M>0, l>0, M*l<=V/2, |v-v0|<=M*l, |v0|=V` | `|v| >= V/2` | reverse triangle `|v|>=|v0|-|v-v0|>=V-Ml>=V/2` | `v` keeps half its size on `[s0,s0+l]` | NEW |
| H331-W3 | `M>0, lam>0, V>0, V<=2*M*lam, l=V/(2*M)` | `l <= lam` | divide `V<=2M lam` by `2M>0`, substitute `l` | Case A: `l=V/(2M)` | NEW |
| H331-W4 | `M>0, V>0, l=V/(2*M)` | `V-M*l = V/2` | substitute `M*l=V/2` | Case A travel lower bound | CHECKED |
| H331-W5 | `M>0, V>0, l=V/(2*M)` | `l*(V/2)=V^2/(4*M)` | substitute `l`, multiply | Case A travel `V^2/(4M)` | CHECKED |
| H331-W6 | `eps>=0, q>=0, l>0, V>0, |travel|<=2*eps, |travel|>=l*V/2-q*l` | `l*V/2 - q*l <= 2*eps` | chain `lV/2-ql <= |travel| <= 2eps` | inequality (d) | NEW |
| H331-W7 | `M>0, V>0, lam>0, eps>=0, q>=0, V<=2*M*lam, l=V/(2*M), l*V/2-q*lam<=2*eps` | `V^2 <= 8*M*eps+4*M*q*lam` | `l*V/2=V^2/(4M)`, move `q lam`, multiply by `4M` | Case A quadratic bound | CHECKED (case_a) |
| H331-W8 | `lam=lambda/2, M>0, c1>=0, p>0, V^2<=8*M*eps+4*M*c1*p*lam` | `V^2 <= 8*M*eps+2*M*c1*lambda*p` | substitute `lam=lambda/2`; `4*(1/2)=2` | claim's stated RHS | NEW |
| H331-W10 | `M>0, lam>0, V>2*M*lam` | `V-M*lam >= V/2` | `M lam<V/2` from `V>2M lam` | Case B half-size | CHECKED (case_b) |
| H331-W11 | `lam>0, eps>=0, q>=0, lam*V/2-q*lam<=2*eps` | `V <= 4*eps/lam+2*q` | add `q lam`, multiply by `2/lam>0` | Case B bound on `V` | NEW |
| H331-W12 | `M>0, lam>0, eps>=0, q>=0, V>2*M*lam, lam*V/2-q*lam<=2*eps` | `M*lam^2 < 2*eps+q*lam` | `lam V/2 > M lam^2` and `lam V/2 <= 2eps+q lam` | Case B leftover | CHECKED (case_b) |
| H331-W13 | `M>0, lam>0, eps>=0, q>=0, V>2*M*lam, V<=4*eps/lam+2*q, 4*eps/lam+2*q<2*M*lam` | `V <= 2*M*lam` | chain `V<2M lam`, contradicting `V>2M lam` | Case B excluded | NEW (E3 is the `lam=1/2` case) |
| H331-W14 | `M>0, lam>0, c1>=0, p>=0, eps>=0, 4*eps<=M*lam^2, 4*c1*p<=M*lam` | `4*eps/lam+2*c1*p < 2*M*lam` | `4eps/lam<=M lam`; `2c1p<=M lam/2`; sum `<2M lam` | explicit `eps0, p0` for W13 | NEW |

### (G) Granularity: small `l` and mesh loss (leaf section 4, tail)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H331-G1 | `M>0, p>0, Delta>0, V>0, l=V/(2*M), l<p^2*Delta` | `V^2 < 4*M^2*p^4*Delta^2` | `l<p^2Delta => V<2M p^2 Delta`; square | no section to use when `l<p^2Delta` | NEW |
| H331-G2 | `V>0, q>=0, l>0, travel >= (V/2)*(l-h)-q*l, 0<=h, 2*h<=l` | `travel >= (V/4)*l - q*l` | `l-h>=l/2`, substitute | travel after losing one section `h=p^2Delta` | NEW |

Total eligible rows: **26**.

## Coverage of h331's claim

| Case of h331 | Eligible rows | Dropped pieces |
| --- | --- | --- |
| (a) pointwise `|v| = O(1/p)` | P1 (P0 algebra) | D4, D5 |
| step size `O(p^4)` / lift unambiguous | P2, P3, P6 | D7, D8 |
| (b) per-section slope of `v` and `s`-increment | P4, P5 | D6 |
| (c) per-section slope of `phi` | P6 | D7 |
| lift separation of `pi Z` neighbourhoods | L1, L2, L3 | D8, D9, D10 |
| one side of `s0` has length `>=lam` | W1 | D15 |
| Case `V=0` | W0 | D5 |
| Case A `V<=2M lam`: half size, `l`, travel, quadratic bound | W2, W3, W4, W5, W6, W7, W8 | D11, D12, D13 |
| Case B `V>2M lam`: half size, `V` bound, leftover, exclusion | W10, W11, W12, W13, W14 | D11, D12, D13 |
| small `l` / mesh loss | G1, G2 | D13 |
| constants `M, c1, eps0, p0` and `v->0` | W13, W14 (given `M,c1`) | D5, D16, D17 |
| joins and sources | none | D1, D2, D3, D14 |

Every clause of the claim is either an eligible row or a named dropped piece. No clause is
unaccounted for.

## DROPPED (ineligible, with reason)

**D1 h331 J1, the two rate laws** `D0 C = O(p^4)` and `D0 phi = C - sigma p + O(p^3)`. Reason:
a read-only join from note 183 section 2 (hand derivative counts). No program checks them; the
`P` rows check only the scalar algebra downstream. Ineligible: read-only join.

**D2 h331 J2, `c = O(p)` and the orientation `c -> 0`.** Reason: read-only join from note 184
section 2, hand argument. Ineligible: read-only join.

**D3 h331 J3, the alignment `phi -> pi Z` uniformly on the window.** Reason: read-only join from
note 184 section 2 (rotation argument, multipliers `(1-5c^2)/4`, `(11-15c^2)/4`). Ineligible:
read-only join, and the multipliers are a trigonometric/geometric model. It is the hypothesis of
`L`/`W`, not a conclusion.

**D4 h331 section 2: `|s|^2 = |s|^2+2 rho s.h+rho^2 H^2`, `|s| = I sqrt(1-|b|^2) = 1+O(p^2)`,
`H ~ 1/p`, hence `C = c(1+O(p^2)) + O(p^3)`.** Reason: norm/geometric expansion and size
analysis (`O(p^2)`, `O(p^3)`) using `|b|=O(p^2)` and `H ~ 1/p`. Only the exact algebraic half-
identity survives as P0. Ineligible: geometric hypothesis and external size analysis.

**D5 h331 section 2: the constants `B` in `|v|=O(1/p)` and the positivity/existence of
`M, c1`.** Reason: their existence and values come from J1/J2, i.e. the dropped joins D1-D2. The
scalar division that uses `B` is P1; the constant itself is a join. Ineligible: depends on
read-only joins.

**D6 h331 (b): summing `|v_{j+1}-v_j| <= M p^2 Delta` over `m` sections to get
`|v_{n+m}-v_n| <= M (s_{n+m}-s_n)`.** Reason: a telescoping bound over a variable number `m` of
sections is finite induction / a mesh argument, not one elementary implication. The window rows
take `|v-v0|<=M l` as an exact scalar antecedent (W2). Ineligible: finite induction.

**D7 h331 (c): `phi_{n+m}-phi_n = sum Delta p^2 v_j + E`, `|E| <= c1 p (s_{n+m}-s_n)`, and its
summed form.** Reason: a sum over a variable number of sections with an accumulated error bound
and the s-density of the error; induction/mesh, not one step. Only the per-section exponent
identity `Delta p^3 = p (p^2 Delta)` survives as P6. Ineligible: finite induction, external
error analysis.

**D8 h331 section 3: existence of the lift and the unambiguous reading of each increment in
`(-pi,pi]`.** Reason: topological/continuity argument that `O(p^4) < pi-2eps` makes the branch
unambiguous over a window. Ineligible: external analysis (continuity/topology).

**D9 h331 section 3, consequence 1: the lifted `phi` stays within `eps` of one fixed `j pi` on
the whole window.** Reason: induction over the sections of the window using D8 and L1-L2. L1-L3
are the one-step scalar pieces; the whole-window induction is dropped. Ineligible: finite
induction plus D8.

**D10 h331 section 3, consequence 2: "if `v` were huge, `phi` would wrap, contradicting J3".**
Reason: qualitative dynamical reading that a large `v` forces a wrap; the quantitative version
is Case B (W11-W13), which does not appeal to wrapping. Ineligible: external/qualitative
dynamics.

**D11 h331 (d): the travel lower bound `|travel| >= l V/2 - c1 p l` from summing `Delta p^2 v_j`
with `|v|>=V/2` and one sign.** Reason: a mesh sum over sections of the signed velocity with the
error `|E|<=c1 p l`; requires the segment `[s0,s0+l]` to contain sections and the sign of `v` to
persist (D12). The window rows take this as the exact scalar antecedent of W6. Ineligible:
external mesh/sum analysis.

**D12 h331 section 4: "`v` has the sign of `v(s0)`"** (`M l <= V/2 < V`, so `v` cannot cross
zero on `[s0,s0+l]`). Reason: sign preservation on an interval is a continuity argument. W2
keeps only the size `|v|>=V/2`; the sign of the summed travel is part of D11. Ineligible:
external continuity.

**D13 h331 section 4 tail: granularity.** Sections are `p^2 Delta = O(p^5)` apart in `s`;
sums lose at most one section; "changes the constants by `O(p^5)`"; and the reconciliation of
the case `l < p^2 Delta`. Reason: external mesh bookkeeping and an `O(p^5)` size claim. The
clean one-step pieces survive as G1 (`l<p^2Delta => V` bounded) and G2 (`l-h>=l/2`). Ineligible:
external mesh analysis, `O`-calculus.

**D14 h331 sections 1 and 5: the window is of length one in `s = p^2 tau`, and the traverse is
long enough (note 184 section 1 gives per-circuit `O(p^N)`).** Reason: a reading of note 184 and
a read-only join on traverse length. Ineligible: cited-source interpretation, read-only join.

**D15 h331 section 5: "near the two traverse ends only the inside half-window exists" beyond the
scalar core.** Reason: the geometric claim that the relevant sections are exactly those at
`s`-distance `>= lambda/2` from at least one end on a traverse of `s`-length `>= lambda`. W1
captures the arithmetic `d1+d2>=lambda => max>=lambda/2`; the traverse geometry and the claim
that no section is nearer than `lambda/2` to both ends are a read join. Ineligible: geometric
join.

**D16 h331 sections 1 and 4: "`v -> 0` uniformly as `eps, p -> 0`".** Reason: the limit/`epsilon`-
management conclusion from the bound, including uniformity over the window. Ineligible: external
limit analysis, not a one-step implication.

**D17 h331 claim packaging: the existential `M, c1, eps0 > 0` and `p0 > 0` "from J1, J2 only".**
Reason: existence and positivity of `M, c1` come from the joins D1-D2; the explicit `eps0, p0`
thresholds for the small-parameter condition survive as W14, but the constants themselves and
their dependence are a join. Ineligible: depends on read-only joins.

**D18 A06 (FTC2), A15 (symbolic trigonometry), wave-integral composition.** No row imports an
integral, a derivative through the fundamental theorem, a trigonometric atom, or a phase average.
The `pi` in L1-L3 and P3 appears only as a positive real constant and an integer multiple, never
as a trigonometric expression. Ineligible for the build: not used anywhere in h331.

**D19 Numerical evidence / float runs.** h331 uses no float and no decimal surrogate. Ineligible:
nothing to admit.

**D20 h331 section 5 and section 6 commentary** (what was wrong or unclear in note 184, the list
of remaining joins). Reason: prose critique and a restatement of the joins D1-D3, not an
obligation of the claim.

## What this does not do

The ledger splits h331 into 26 self-contained real-algebra implications and separates the
non-elementary pieces as D1-D20. It proves none of them here and writes no program. h331 stays
open: J1, J2, J3 and the lift/sum arguments D8-D13 are untouched, and H3 remains NOT CLOSED in
[`H-CLOSURE.md`](H-CLOSURE.md) (blockers `S_avg`, `S-freeze`, `S-c`, `S-j2`, open reduction
`J-conj`). No claim of strict closure is made.
