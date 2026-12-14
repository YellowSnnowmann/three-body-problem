# m1-extract-h73: mechanical micro-ledger for child H73 under parent H7

Date: 2026-12-14. Read-only extraction. This file writes no proof program and edits no
existing file. It splits the exact remaining claim of child `H73` under parent **H7**
("Exclude that interval on a family of rational inputs", listed `HAND` in `LEAF_B.md`)
into elementary obligations with one proof step each, and names every piece that is not
eligible and why. It claims no strict closure and does not close H73 or H7.

## Sources read

- [`186-b-rational-returns.md`](../notes/186-b-rational-returns.md), the whole note, in
  particular section 1 (the claims, restrictions (1) and (2)) and section 4 (H73). Read.
- [`h7-effective-threshold-or-impossibility.md`](h7-effective-threshold-or-impossibility.md),
  the H7 leaf and the directly linked dependency ledger: sections 1 to 9, especially
  section 4 (the arithmetic tree EA), section 6 (D1 to D3) and section 9. Read.
- [`LEAF_B.md`](../../LEAF_B.md) H6/H7 block, [`H-README.md`](H-README.md) H7 rows and
  [`m1-micro-inventory.md`](m1-micro-inventory.md) row `H73`. Read for the framing.
- [`181-b-cubic-transition.md`](../notes/181-b-cubic-transition.md) sections 1 to 4 and
  [`177-b-axis-log.md`](../notes/177-b-axis-log.md) lines 1 to 70 were opened only to fix
  the notation `H_c`, `h+`, `h-`. No eligible row depends on them.
- [`129-b-circular-transverse.md`](../notes/129-b-circular-transverse.md) section 5 was
  searched for `3w^2-K` and `2K-3w^2`. Nothing eligible depends on it.
- Notes 130, 125, 126 and 185 were **not** opened. They appear only inside dropped
  pieces.

## The exact remaining claim

Take the hypotheses of note 186 section 1: exact rational masses, `G=1`, floor one,
`E<=-1/4`, all starting distances at least one, `x=S^(-1/2)`, `p` as in note 185, and

    mu <= T,   mu <= |w|,   |z| <= 1/mu,   |E+1/2| <= eta p^2,        (1)

with `N=Y/S`, `z=sqrt(S) V`, `w=N.z`, `T=|N x z|^2`. Assume (2),

    1-(k.N)^2 >= mu,   1-(k.m)^2 >= mu,                            (2)

and `NOHIT`, and suppose there is an unbounded sequence of launch radii with

    -h_* <= t_launch <= 5 h_*,   h_* = exp(-a/p^3),                (3)

where `t` is the corrected clock coordinate. H73 is the assertion that this is
impossible. Section 4 organises the contradiction as follows.

1. In normalized clock variables put `A_c = r(1+u^2)/2`, `D_c = q.u`,
   `H_c^2 = (r-A_c)^2 + D_c^2`. At launch `A_c-1 = O(x^6)` (normalized energy,
   `B_physical=O(x^6)`, tidal bound), and `H_c=O(x^2)` because it differs from the true
   binary eccentricity by at most `|A_c-1|` (note 181).
2. For each fixed rational `0<eps<1`, eventually `H_c > x^(2+eps)`. Otherwise, in the
   rotating binary frame of note 130 section 5, the physical series expands at a rational
   fractional order `2<beta<2+eps`; equation (4) of note 186 section 3 holds for that
   expansion by Taylor remainder, and the descent contradicts it.
3. In the clock variables, adjoin `H_c`, `H_c/x_c`, `(r-A_c)/H_c`, `D_c/H_c`, `x_c^2/H_c`
   and apply the descent of notes 125 and 126 section 4 to the clock form of (4). On the
   resulting arc `x_c=y^b` the signed factors `h+`, `h-` of note 181 have equal order
   `0<nu<=2b`; sections 2 to 5 of note 181 exclude that arc.
4. Hence (3) is excluded, so H73 holds under `NOHIT`.

The claim also fixes the nonvanishing inputs used at the complex arcs: `w(3K-w^2)`,
`T`, the projection squared `1-(k.N)^2`, and the tilt numerator `T(1-(k.m)^2)`.

## Eligibility rule used

A row is eligible only if it is one self-contained implication over real scalars or finite
vectors written componentwise, with explicit antecedents, whose one step is finite
algebra, order, substitution or quotient/remainder. No cited source, no read-only join, no
external analysis, no numerical evidence, no `A06`, no `A15`, no wave-integral
composition. A desired conclusion is never placed among the hypotheses. Scalar
consequences of cited facts (the eccentricity comparison, the circuit bounds) may enter
only as explicit antecedents of a different elementary implication; the cited facts
themselves are dropped.

## Notation

Real scalars: `r`, `u2` (for `u.u`), `A_c`, `D_c`, `H_c`, `e`, `x`, `x2`, `S`, `eps`,
`beta`, `mu`, `T`, `w`, `K`, `h_*`, `t`, `C_E`, `C_A`, `a`, `d`. Vectors `N`, `z`, `k`,
`m`, `q`, `u`; `w=N.z` and `T=|N x z|^2` are scalars. Products use `*`, powers `**`.
`x2` names `x**2`. `N x z` is the cross product. Rows are in dependency order.

## Eligible ledger (H73-01 to H73-31)

### (A) Clock variables and the algebra of `H_c`

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H73-01 | `A_c = r*(1+u2)/2` | `r-A_c = r*(1-u2)/2` | expand `1-(1+u2)/2 = (1-u2)/2` and factor `r` |
| H73-02 | `H_c**2 = (r-A_c)**2 + D_c**2`; `A_c = r*(1+u2)/2` | `H_c**2 = (r*(1-u2)/2)**2 + D_c**2` | substitute H73-01 into the first equation |
| H73-03 | `H_c**2 = (r-A_c)**2 + D_c**2` | `H_c**2 >= 0` | a square is nonnegative and a sum of nonnegatives is nonnegative |
| H73-04 | `H_c**2 = (r-A_c)**2 + D_c**2`; `H_c**2 = 0` | `r-A_c = 0` and `D_c = 0` | a sum of two nonnegative squares is zero only if each square is zero |
| H73-05 | `H_c**2 = (r-A_c)**2 + D_c**2`; `H_c != 0` | `H_c**2 > 0` | a nonzero real number has positive square |
| H73-06 | `H_c != 0`; `a=(r-A_c)/H_c`; `d=D_c/H_c`; `H_c**2=(r-A_c)**2+D_c**2` | `a**2 + d**2 = 1` | divide by `H_c**2 != 0`; `(X/H_c)**2 = X**2/H_c**2` |
| H73-07 | `a**2 + d**2 = 1` | `a**2 = 1-d**2` and `d**2 = 1-a**2` | subtract the other term from both sides, twice |
| H73-08 | `a**2 + d**2 = 1` | `a**2 <= 1` and `d**2 <= 1` | each nonnegative summand is at most the sum |
| H73-09 | `a**2 + d**2 = 1` | not (`a = 0` and `d = 0`) | substituting both zeros gives `0 = 1` |
| H73-10 | `a**2 <= 1` | `(a-1)*(a+1) <= 0` | subtract `1`, then `a**2-1 = (a-1)*(a+1)` |
| H73-11 | `(a-1)*(a+1) <= 0` | `-1 <= a <= 1` | a nonpositive product has factors of opposite sign or zero: `a<=1` and `a>=-1` |
| H73-12 | `A_c = r*(1+u2)/2`; `A_c = 1` | `r*(1+u2) = 2` | substitute `A_c=1`, multiply by `2` |
| H73-13 | `S > 1`; `x > 0`; `x**2 = 1/S` | `0 < x < 1` | `x**2 = 1/S < 1`; a positive number whose square is below `1` is below `1` |

### (B) Consequences of (1) and (2), and the vector identities

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H73-14 | `mu > 0`; `mu <= T` | `T > 0` | transitivity: `T >= mu > 0` |
| H73-15 | `mu > 0`; `mu <= abs(w)` | `w != 0` | `abs(w) >= mu > 0`, and `abs(0)=0` |
| H73-16 | `mu > 0`; `mu <= abs(w)` | `w**2 >= mu**2` | square both nonnegative sides; `abs(w)**2 = w**2` |
| H73-17 | `mu > 0`; `1-(k.m)**2 >= mu` | `1-(k.m)**2 > 0` | transitivity with `mu > 0` |
| H73-18 | `mu > 0`; `1-(k.N)**2 >= mu` | `1-(k.N)**2 > 0` | transitivity with `mu > 0` |
| H73-19 | `mu > 0`; `T >= mu`; `1-(k.m)**2 >= mu` | `T*(1-(k.m)**2) >= mu**2` and `> 0` | multiply the nonnegative inequalities; `mu*mu = mu**2 > 0` |
| H73-20 | `abs(k) = 1`; `abs(N) = 1` | `1-(k.N)**2 = abs(k x N)**2 >= 0` | Lagrange identity `abs(k)**2*abs(N)**2 = (k.N)**2+abs(k x N)**2` |
| H73-21 | `abs(N) = 1`; `w = N.z`; `T = abs(N x z)**2` | `w**2 + T = abs(z)**2` | Lagrange identity `abs(z)**2 = (N.z)**2+abs(N x z)**2` for `abs(N)=1` |
| H73-22 | `abs(N) = 1`; `w = N.z`; `T = abs(N x z)**2`; `T > 0` | `w**2 < abs(z)**2` | substitute H73-21 and subtract the positive `T` |
| H73-23 | `T = abs(N x z)**2`; `T > 0` | `N x z != 0` | a sum of squares is zero only if every term is zero |
| H73-24 | `N x z != 0` | no real `lambda` has `z = lambda*N` | if `z=lambda*N` then `N x z = lambda*(N x N) = 0`, a contradiction |

### (C) The excluded interval (3)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H73-25 | `h_* > 0`; `t >= -h_*`; `t <= 5*h_*` | `abs(t) <= 5*h_*` | if `t>=0` then `abs(t)=t<=5h_*`; if `t<0` then `abs(t)=-t<=h_*<=5h_*` |

### (D) The rational fractional order between `2` and `2+eps`

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H73-26 | `eps` rational; `0 < eps` | `0 < eps/2 < eps` | divide `eps>0` by `2>0`; `eps/2 < eps` because `eps>0` |
| H73-27 | `eps` rational; `0 < eps`; `beta = 2+eps/2` | `beta` rational and `2 < beta < 2+eps` | `beta-2 = eps/2 > 0` and `(2+eps)-beta = eps/2 > 0` |
| H73-28 | `eps` rational; `0 < eps < 1`; `beta = 2+eps/2` | `2 < beta < 3` | H73-27 gives `beta < 2+eps`; `2+eps < 3` since `eps < 1` |

### (E) The bound transfer through the eccentricity comparison

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H73-29 | `abs(H_c-e) <= abs(A_c-1)`; `H_c >= 0`; `e >= 0` | `H_c <= e+abs(A_c-1)` | `H_c-e <= abs(H_c-e)`, then add `e` |
| H73-30 | `abs(H_c-e) <= abs(A_c-1)`; `H_c >= 0`; `e >= 0` | `e <= H_c+abs(A_c-1)` | `e-H_c <= abs(e-H_c) = abs(H_c-e)`, then add `H_c` |
| H73-31 | `H_c <= e+abs(A_c-1)`; `e <= C_E*x2`; `abs(A_c-1) <= C_A*x2`; `C_E >= 0`; `C_A >= 0`; `x2 >= 0` | `H_c <= (C_E+C_A)*x2` | add the two upper bounds and collect `C_E*x2+C_A*x2 = (C_E+C_A)*x2` |

H73-06 to H73-11 are the exact algebraic core of "the normalized two components of `H_c`
have sum of squares one". H73-14 to H73-19 are the exact scalar core of the positive lower
bounds on `T`, `w^2`, the projection squared and the tilt numerator. H73-20 to H73-24 are
the exact vector core of "nonzero `T` gives a nondegenerate outer plane". H73-29 to H73-31
are the only bound-comparison rows; their two external antecedents (`e=O(x^2)` and
`abs(A_c-1)=O(x^6)`, and the comparison `abs(H_c-e)<=abs(A_c-1)`) are named, and their
derivation is `D-CLOCK`.

## Coverage of every case of the child's claim

| clause of H73 | covered by | status |
| --- | --- | --- |
| unbounded launch sequence in (3) with (1), (2), `NOHIT` | `D-SEQ` | case hypothesis, not an implication |
| `A_c=r(1+u^2)/2`, `D_c=q.u`, `H_c^2=(r-A_c)^2+D_c^2` | H73-01, H73-02 | complete algebra |
| `H_c^2` nonnegative, `H_c=0` only if `r=A_c` and `D_c=0` | H73-03, H73-04, H73-05 | complete algebra |
| `A_c-1=O(x^6)` from energy, `B_physical=O(x^6)`, tidal bound | `D-CLOCK` | external + cited; bounds enter H73-31 only as antecedents |
| `H_c=O(x^2)` via the true eccentricity and note 181 | H73-29 to H73-31 plus `D-CLOCK` | triangle/order part eligible; the eccentricity comparison is dropped |
| for each rational `0<eps<1`, eventually `H_c > x^(2+eps)` | `D-EPS` | external limit statement, not a finite step |
| rational fractional order strictly between `2` and `2+eps` | H73-26 to H73-28 | complete ordered-field arithmetic; the application is `D-EPS` |
| otherwise branch: rotating binary frame of note 130 §5 | `D-EPS` | cited note 130 + external analysis |
| true eccentricity `O(x^(2+eps))`; launch perturbations same size | `D-EPS` | external analysis |
| physical series expansion §1 to §4, Taylor remainder | `D-EPS`, `D-TRUNC` | cited source, fractional powers |
| equation (4) for this expansion, higher fixed truncation | `D-H72` | read-only join from sibling H72 |
| fractional order adjoins the fixed root of the small variable | `D-EPS` | field extension, outside finite algebra |
| `z^2=2K+O(x^4)` | `D-NONVAN` | asymptotic, cited |
| `w(3K-w^2)` stays away from zero by (1) | H73-15 (`w != 0`); `D-NONVAN` (`3K-w^2`) | `w != 0` eligible; joint nonvanishing dropped |
| transverse norm squared has a fixed positive lower bound | H73-14 | `T >= mu > 0` |
| projection squared has a fixed positive lower bound | H73-18, H73-20 | `1-(k.N)^2 >= mu > 0` and its cross-product form |
| tilt numerator `T(1-(k.m)^2)` has a fixed positive lower bound | H73-17, H73-19 | product bound `>= mu^2 > 0` |
| adjoin reciprocals and the reciprocal of `w(3K-w^2)` | `D-NONVAN` | descent join |
| conditions at the constant point of every complex arc | `D-ARC` | external complex analysis |
| the two critical value sets differ | `D-ARC` | cited pole argument |
| neither `G` sign vanishes | `D-ARC` | cited pole argument |
| no restriction on the sign of `w` | `D-SIGN` | remark, no obligation |
| independence argument of note 130 §3, cubic pole kills `B0(1/R)` | `D-ARC` | cited source |
| no need for the note 129 §5 derivatives | `D-ARC` | negative remark about cited derivatives |
| fifth-order pole of note 130 §4 rules out the arc | `D-ARC` | cited source |
| height descent applies to (4) as in note 129 §6 | `D-ARC`, `D-H72` | cited descent |
| rotations and fixed roots preserve denominator and conjugate bounds | `D-ARC` | field-invariance argument |
| lower bound on `H_c` is proved | `D-EXCL` | rests on all dropped dynamical pieces |
| clock part of note 181: `x_c` and the adjoined ratios | `D-CLOCK-DESCENT` | cited height/valuation theory |
| all adjoined quantities have at most subpower growth | `D-CLOCK-DESCENT` | external asymptotics |
| their heights are polynomial | `D-CLOCK-DESCENT` | height theory |
| directional inverses and the binary frame are regular | `D-CLOCK-DESCENT` | external |
| descent of notes 125 and 126 §4 on the clock estimate | `D-CLOCK-DESCENT` | cited source |
| arc `x_c=y^b`; `h+`, `h-` have equal order `0<nu<=2b` | `D-ORDER` | valuation theory |
| normalized two components have sum of squares one | H73-06 to H73-09 | complete real algebra |
| both signed combinations are units | `D-COMPLEX`, with H73-09 | complex factors dropped; real nonzero core kept |
| first and last ratios with `x_c` bound the order | `D-ORDER` | valuation theory |
| sections 2 to 5 of note 181 exclude the arc | `D-ORDER`, `D-WIDE` | cited source |
| transfer to the wider velocity range | `D-WIDE` | cited note 181 machinery |
| static angular averages and vector index counts precede velocity | `D-WIDE` | cited source |
| derivatives are polynomial in outer entries at unit radius | `D-WIDE` | cited source |
| `z^2=2K` at the constant point; `A_c=1` there | H73-12 (`A_c=1`); `D-WIDE` (`z^2=2K`) | algebra part eligible |
| no component of `z` has been bounded | `D-SIGN` | remark |
| nonzero `T` gives a nondegenerate outer plane | H73-23, H73-24 | complete vector algebra |
| `w(3K-w^2) != 0` separates the critical values | `D-WIDE`, with H73-15 | `w != 0` eligible; the factor `3K-w^2` dropped |
| tilt keeps `G` nonzero at the selected critical point | `D-WIDE` | cited pole argument |
| three functions: regular odd coefficient, simple pole, cubic pole | `D-WIDE` | cited pole argument |
| other signed branch has only even powers | `D-WIDE` | cited pole argument |
| independence contradicts note 181, first or second row | `D-WIDE` | cited source |
| this excludes (3) | `D-EXCL` | the child's conclusion, not an eligible row |
| all height arguments are at launch; no later rational data | `D-LAUNCH` | scope remark |

Every clause of section 4 of note 186 is either an eligible row or a named dropped piece.
The eligible rows do **not** prove H73: the sequence, the asymptotics, the arc analysis,
the height descent and the pole comparison remain outside.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D-SEQ | the unbounded sequence of launch radii in (3) with (1), (2) and `NOHIT` | a case/existence hypothesis, not an elementary implication. (1), (2), (3) enter eligible rows only as explicit antecedents |
| D-CLOCK | `A_c-1=O(x^6)` from the normalized energy equation, `B_physical=O(x^6)` and the tidal bound; the identification of `H_c` with the true binary eccentricity up to `|A_c-1|` | asymptotic estimates and a cited source (note 181). Their scalar consequences enter only as antecedents of H73-29 to H73-31; the derivations are not re-proved |
| D-EPS | the eventual lower bound `H_c > x^(2+eps)` for every fixed rational `0<eps<1`; the rotating binary frame of note 130 §5; true eccentricity `O(x^(2+eps))`; launch perturbations; expansion of the physical series in sections 1 to 4; Taylor remainder and higher integer truncation; adjunction of a fixed root at a fractional order | cited note 130 plus external asymptotic analysis; rational powers of a small variable are not in the current chemlean scalar language. Only the ordered-field existence of `beta` is retained (H73-26 to H73-28) |
| D-NONVAN | `z^2=2K+O(x^4)`; `w(3K-w^2)` bounded away from zero by (1); the positive lower bounds as derived objects; adjoining their reciprocals in the descent | asymptotics and a read-only descent join. Retained are the direct order consequences of (1), (2) (H73-14 to H73-19) and the vector identities (H73-20 to H73-24); the joint nonvanishing of `w(3K-w^2)` is not established |
| D-ARC | complex arcs and their constant points; the two critical value sets differ; neither `G` sign vanishes; the independence argument of note 130 §3; the cubic pole killing `B0(1/R)`; the note 129 §5 derivatives (requiring `3w^2-K` and `2K-3w^2` nonzero); the fifth-order pole of note 130 §4; the height descent of note 129 §6; invariance of polynomial denominators and conjugate bounds under rotations and fixed roots | cited sources and external complex/pole analysis |
| D-CLOCK-DESCENT | the clock part of note 181: `x_c`, the adjoined `H_c`, `H_c/x_c`, `(r-A_c)/H_c`, `D_c/H_c`, `x_c^2/H_c`; subpower growth; polynomial heights; directional inverses; regularity of the binary frame; the descent of notes 125 and 126 §4 | cited height and valuation theory, not re-proved |
| D-ORDER | on the arc `x_c=y^b`, equal order `nu` of `h+` and `h-` with `0<nu<=2b`; the unit conclusion for both signed combinations; the lower and upper order bounds from the first and last ratios with `x_c`; the exclusion by note 181 sections 2 to 5 | valuation theory and a cited source. The real identity `a^2+d^2=1` is retained as H73-06 to H73-09 |
| D-WIDE | the transfer to the wider velocity range: static angular averages, vector index counts, polynomial outer derivatives at unit radius, `z^2=2K` at the constant point with `A_c=1`, the leading clock coefficient, "no component of `z` bounded", `w(3K-w^2)` separating critical values, tilt keeping `G` nonzero, the regular/simple/cubic pole structure, the even-power other branch, and the final independence contradiction | cited note 181 machinery. Retained only `A_c=1 => r(1+u2)=2` (H73-12) and `T>0 => N x z != 0` (H73-23, H73-24) |
| D-EXCL | the lower bound on `H_c` as a theorem and "this excludes (3)" | the child's conclusion. It rests on D-EPS, D-NONVAN, D-ARC, D-CLOCK-DESCENT, D-ORDER and D-WIDE; no eligible row asserts exclusion |
| D-H72 | equation (4) for both series, "sum of orders below `k` is `O_k(x^k)`" | a read-only join from sibling H72 and note 186 section 3. H73 consumes it and does not re-derive it |
| D-LAUNCH | "all height arguments here are at launch; no later state has been approximated by rational data of some assumed height" | a scope remark, no mathematical obligation |
| D-SIGN | "no restriction on the sign of `w` is used" and "no component of `z` has been bounded" | remarks about what the argument does not use; no obligation |
| D-COMPLEX | the complex signed factors `h+ = (r-A_c-i*D_c)/2`, `h- = (r-A_c+i*D_c)/2` and their unit product | complex algebra over `i` is outside the real scalar ledger; only the real identity `a^2+d^2=1` and its consequences are retained |
| D-TRUNC | truncation-order arithmetic: through order `l` the change is `O_l(x^(l-2))`, `n>l`, `l` larger than any fixed `k` | sibling H72 content, and fractional powers `x^(2+eps)` are not expressible symbolically in the current chemlean scalar language |
| D-SOURCE | notes 181, 177, 130, 129, 125, 126 and 185, named in note 186 | cited hand sources. Notes 130, 125, 126 and 185 were not opened; nothing in the eligible rows rests on them |
| D-NUM | numerical evidence | none was used |
| D-FLOAT | a float run | none was made or used |
| D-A06 | `A06` (FTC2 / definite integrals) | ineligible by the round rule; not used |
| D-A15 | `A15` (symbolic trigonometry / `pi`) | ineligible by the round rule; not used |
| D-WAVE | wave-integral composition or phase averaging | ineligible by the round rule; not used |

## What this does and does not do

This is a mechanical decomposition of section 4 of note 186, not a proof of H73 and not a
proof of H7. It isolates 31 eligible algebra, order, substitution and quotient/remainder
obligations: the clock-variable algebra of `H_c`, the two-component unit identity, the
direct scalar consequences of (1) and (2), the vector identities behind the nondegenerate
outer plane, the interval shape of (3), the ordered-field existence of the rational
fractional order, and one triangle/order transfer of the eccentricity comparison.

It does not supply the unbounded sequence, the asymptotic bounds, the rotating-frame
expansion, the Taylor remainder, the complex-arc nonvanishing, the no-arc pole comparison,
the height descent, the valuation of `h+` and `h-`, or the final exclusion of (3). Those
are `D-SEQ`, `D-CLOCK`, `D-EPS`, `D-NONVAN`, `D-ARC`, `D-CLOCK-DESCENT`, `D-ORDER`,
`D-WIDE` and `D-EXCL`. The H7 leaf reduces the arithmetic half to EA and the dynamical
half to D1 to D3; none of those is asserted here.

No existing file was edited and no chemlean program was written for this extraction.
`--sorries` on `general_theorem.chem.py` is unchanged. No strict closure is claimed.
