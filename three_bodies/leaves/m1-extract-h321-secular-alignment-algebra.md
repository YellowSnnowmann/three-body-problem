# m1-extract-h321: mechanical micro-ledger for child h321 under parent H3

Date: 2026-12-14. Read-only extraction. This file adds no proof program and edits no
existing file. It does not close h321 and claims no strict closure.

Scope. Child **h321** ("the secular alignment algebra, with a quantitative bound") of
parent **H3** in [`LEAF_B.md`](../../LEAF_B.md). Read:
[h321-secular-alignment-algebra.md](h321-secular-alignment-algebra.md),
[h321-secular-alignment-algebra.chem.py](h321-secular-alignment-algebra.chem.py), and the
h321 row of the parent ledger [m1-extract-h3.md](m1-extract-h3.md) (rows B1-B6, drops
D12-D16), which names the blockers. No paper was read. No other leaf was opened.

## The exact remaining claim

The frozen-model part of H32, clause (i), as stated in h321 section 1.

> **h321.** Let `m` be a unit vector and `A` a vector with `A.m = 0` and `|A| = alpha > 0`.
> Let `k(t)` be a unit vector on a window `[t0, t0+T]`, `T > 0`, with `c = k.m` constant
> and `k' = c k x m`. Put `F = (1-5c^2)/4`, `G = (11-15c^2)/4`, `beta = 5/2`,
> `R(t) = k x [F A + beta (k.A)(k - c m)]`, `S = sup |R(t)|/alpha` over the window,
> `d = |k(t0) x A|/alpha`. Then `S^2 >= kappa(T) d^2` with `kappa(T) = min(1/64, T^2/(160 pi^2))`,
> and in particular `|c| <= d <= S/sqrt(kappa(T))`. If `R = 0` on a window of positive
> length then `d = 0`, hence `c = 0` and `k = +-A/|A|`; conversely `c = 0` and `k = +-A/|A|`
> give `R(t0) = 0`.

The clause splits into: the residual components (section 2), the identity `d^2 = c^2+y^2`,
Case A `c^2 <= 1/10` (section 3), Case B `c^2 > 1/10` (section 4), and the consequences
and converse (end of section 4), plus the two model remarks of section 5 and the
`T`-dependence example of section 1.

## Rule used

Eligible: one self-contained implication over real scalars with exact antecedents and
**one** proof step: a polynomial identity, a substitution, a rearrangement, a sign
division, an addition of two inequalities, an endpoint/affine order step, or a
quotient/remainder step. A geometric or scalar fact enters only as an exact antecedent,
never as a conclusion. Dropped: anything needing `A06`, `A15` (symbolic trigonometry or a
trigonometric atom), wave-integral composition, a cited source, an unproved read-only
join, external analysis, or numerical evidence. No desired conclusion is placed among a
row's hypotheses.

Legend. **CHECKED** = the leaf's program proves this exact form (names may differ).
**CHECKED(split)** = the program proves the pieces and one substitution joins them.
**ELEMENTARY** = a finite real-algebra or order step not yet in the program; of the kind
chemlean's rules cover, but not verified here. A row marked "consumes Dxx" uses as an
antecedent the output of a dropped piece; the implication is still elementary, but the
chain through that antecedent is not closed.

## Eligible micro-obligations

### (R) Residual components and squared norm (h321 section 2)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H321-01 | `m=(0,0,1)`, `A=(alpha,0,0)`, `k=(x,y,c)`, `F=(1-5c^2)/4`, `beta=5/2`, `R=k x [F A+beta (k.A)(k-c m)]` | `R = F (k x A) - beta c (k.A) (k x m)` | cross product is bilinear and `k x k = 0` | expansion | ELEMENTARY |
| H321-02 | hypotheses of 01 plus `k.A = alpha x`, `k-c m = (x,y,0)`, `R = F(k x A)-beta c(k.A)(k x m)` | `R = alpha*(-beta c x y, c(F+beta x^2), -F y)` | compute the two cross products and substitute | residual components | CHECKED |
| H321-03 | `k=(x,y,c)`, `A=(alpha,0,0)`, `x^2+y^2+c^2=1` | `|k x A|^2/alpha^2 = c^2+y^2` | `k x A = (0, alpha c, -alpha y)` and expand | distance `d^2` | CHECKED |
| H321-04 | `y^2=(1-c^2)s`, `d^2=c^2+y^2` | `d^2 = c^2+(1-c^2)s` | substitute `y^2` | distance `d^2` | CHECKED |
| H321-05 | `x2=(1-c^2)(1-s)`, `y2=(1-c^2)s`, `F=(1-5c^2)/4`, `G=(11-15c^2)/4`, `beta=5/2` | `beta^2 c^2 x2 y2 + c^2(F+beta x2)^2 + F^2 y2 = F^2 s + c^2 G^2(1-s)` | substitute `x2,y2`, replace `G=F+beta(1-c^2)`, expand | squared residual `Q` | CHECKED |
| H321-06 | `F=(1-5c^2)/4`, `G=(11-15c^2)/4`, `beta=5/2` | `G-F = beta (1-c^2)` | expand | the two multipliers | CHECKED |
| H321-07 | `c^2=1`, `F=(1-5c^2)/4`, `G=(11-15c^2)/4` | `F=-1` and `G=1` | substitute `c^2=1` | pole `|c|=1` | ELEMENTARY |
| H321-08 | `c^2=1`, `Q=F^2 s+c^2 G^2(1-s)`, `|R|^2/alpha^2 = Q` (row 05) | `Q=1` and `|R|^2/alpha^2=1` | substitute `F=-1,G=1,c^2=1` | pole `|c|=1` | CHECKED(split) |

### (A) Case A, `c^2 <= 1/10` (h321 section 3)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H321-09 | `c^2 <= 1/10`, `F=(1-5c^2)/4` | `F >= 1/8` | `F = 1/4 - 5c^2/4 >= 1/4 - 5/40` | Case A multipliers | CHECKED |
| H321-10 | `c^2 <= 1/10`, `G=(11-15c^2)/4` | `G >= 1/8` | `G >= (11-3/2)/4 = 19/8 >= 1/8` | Case A multipliers | CHECKED |
| H321-11 | `c^2 <= 1/10`, `0 <= s <= 1`, `F=(1-5c^2)/4`, `G=(11-15c^2)/4` | `F^2 s + c^2 G^2(1-s) >= (s+c^2(1-s))/64` | add `F^2 s >= s/64` and `c^2G^2(1-s) >= c^2(1-s)/64` from rows 09,10 | Case A bound | CHECKED |
| H321-12 | none | `s+c^2(1-s) = c^2+(1-c^2)s` | rearrange | Case A bound | ELEMENTARY |
| H321-13 | `Q=F^2 s+c^2G^2(1-s)`, `c^2<=1/10`, `0<=s0<=1`, `d0^2=c^2+(1-c^2)s0` | `Q(s0) >= d0^2/64` | substitute row 11 and row 12 at `s=s0` | Case A at `t0` | CHECKED(split) |
| H321-14 | `S^2 >= Q0`, `Q0 >= d0^2/64` | `S^2 >= d0^2/64` | transitivity | Case A | ELEMENTARY |
| H321-15 | `kappa=min(1/64, T^2/(160 pi^2))`, `d0^2 >= 0` | `kappa <= 1/64`, hence `d0^2/64 >= kappa d0^2` | min bound, then multiply by `d0^2 >= 0` | Case A constant | ELEMENTARY |
| H321-16 | `S^2 >= d0^2/64`, `d0^2/64 >= kappa d0^2` | `S^2 >= kappa d0^2` | transitivity | Case A conclusion | ELEMENTARY |

### (B) Case B, `c^2 > 1/10` (h321 section 4)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H321-17 | `F=(1-5c^2)/4`, `G=(11-15c^2)/4` | `16(F^2+c^2G^2) = 1 + c^2(111-305c^2+225c^4)` | expand | multiplier floor | CHECKED |
| H321-18 | `x` real, `225x^2-305x+111`, discriminant `305^2-4*225*111 = -6875 < 0`, leading coefficient `225 > 0` | `225x^2-305x+111 > 0` | positive leading coefficient and negative discriminant | multiplier floor | CHECKED |
| H321-19 | rows 17,18, `c^2 >= 0` | `F^2+c^2G^2 >= 1/16` | divide row 17 by `16` and use `c^2*(positive) >= 0` | multiplier floor | CHECKED(split) |
| H321-20 | `T>0`, `|c| > 1/sqrt(10)`, `Delta=min(|c|T, pi/2)`, `t2=t0+Delta/|c|` | `t2 <= t0+T` | `Delta <= |c|T`, divide by `|c| > 0` | second time in window | ELEMENTARY |
| H321-21 | `T>0`, `|c| > 1/sqrt(10)`, `Delta=min(|c|T, pi/2)` | `Delta >= min(T/sqrt(10), pi/2)` | `|c|T > T/sqrt(10)` and `min` is monotone | `Delta` lower bound | ELEMENTARY |
| H321-22 | `s1^2+c1^2=1`, `sD^2+cD^2=1`, `s2=s1 cD+c1 sD`, `c2=c1 cD-s1 sD`, `mixed=c1 c2-s1 s2` | `s2^2+c2^2=1`, `s1^2+s2^2=1-cD*mixed`, `mixed^2+(c1 s2+s1 c2)^2=1` | expand, substitute `sD^2=1-cD^2` and `s1^2=1-c1^2` | polynomial two-point identity | CHECKED |
| H321-23 | `mixed^2 <= 1` | `-1 <= mixed <= 1` | factor `mixed^2-1=(mixed-1)(mixed+1)` | two-point range | CHECKED(split) |
| H321-24 | `s1+s2 = 1-g*m`, `|m| <= 1`, `0 <= g <= 1` | `1-g <= s1+s2 <= 1+g` | `-g <= -g*m <= g`, then add `1` | two-point range | ELEMENTARY |
| H321-25 | `Q_i=f2 s_i+p(1-s_i)`, `u=s1+s2` | `Q1+Q2 = f2*u + p(2-u)` | expand the definitions | affine form | ELEMENTARY |
| H321-26 | `f2>=0`, `p>=0`, `0<=g<=1`, `1-g<=u<=1+g`, `Q_i=f2 s_i+p(1-s_i)` | `Q1+Q2 >= (1-g)(f2+p)` | affine in `u`; both endpoint values `f2(1-g)+p(1+g)` and `f2(1+g)+p(1-g)` exceed `(1-g)(f2+p)` | Case B two-time bound | CHECKED |
| H321-27 | `S^2 >= Q1`, `S^2 >= Q2` | `S^2 >= (Q1+Q2)/2` | `S^2 >= max(Q1,Q2) >= (Q1+Q2)/2` | sup vs two times | ELEMENTARY |
| H321-28a | `g=cos Delta`, `sD=sin^2(Delta/2)`, `1-g=2 sD` (D06) | `(1-g)(F^2+P)/2 = sD(F^2+P)` | substitute `1-g=2 sD` | Case B | ELEMENTARY |
| H321-28b | `S^2 >= (Q1+Q2)/2`, `Q1+Q2 >= (1-g)(F^2+P)`, `(1-g)(F^2+P)/2 = sD(F^2+P)` (row 28a) | `S^2 >= sD(F^2+P)` | divide the middle inequality by `2` and substitute | Case B | ELEMENTARY |
| H321-29 | `sD >= 0`, `F^2+c^2G^2 >= 1/16` (row 19), `P=c^2G^2` | `sD(F^2+P) >= sD/16` | multiply the floor by `sD >= 0` | Case B floor | ELEMENTARY |
| H321-30 | `sin(Delta/2) >= Delta/pi` (D07), `sin(Delta/2) >= 0`, `Delta >= min(T/sqrt(10), pi/2)` (row 21), `T>=0`, `pi>0` | `sin^2(Delta/2) >= min(T^2/(10 pi^2), 1/4)` | square both nonnegative lower bounds | Case B concavity output | ELEMENTARY |
| H321-31 | `S^2 >= sin^2(Delta/2)/16` (rows 28b,29), `sin^2(Delta/2) >= min(T^2/(10 pi^2),1/4)` (row 30) | `S^2 >= min(T^2/(160 pi^2), 1/64)` | multiply by `1/16` and distribute it over the min | Case B bound | ELEMENTARY |
| H321-32 | `d^2=c^2+(1-c^2)s`, `0<=s<=1`, `0<=c^2<=1` | `d^2 <= 1` | `(1-c^2)s <= 1-c^2`, then add `c^2` | `d <= 1` | ELEMENTARY |
| H321-33 | `kappa >= 0`, `0 <= d^2 <= 1` (row 32) | `kappa >= kappa d^2` | multiply `d^2 <= 1` by `kappa >= 0` | Case B constant | ELEMENTARY |
| H321-34 | `S^2 >= kappa` (row 31), `kappa >= kappa d^2` (row 33) | `S^2 >= kappa d^2` | transitivity | Case B conclusion | ELEMENTARY |

### (C) Consequences, alignment and converse (h321 end of section 4, section 5)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H321-35 | `d^2=c^2+y^2`, `y^2 >= 0` | `c^2 <= d^2` | add `c^2` to `y^2 >= 0` | `|c| <= d` | ELEMENTARY |
| H321-36 | `c^2 <= d^2`, `d >= 0` | `|c| <= d` | take nonnegative square roots | `|c| <= d` | ELEMENTARY |
| H321-37 | `T>0`, `kappa=min(1/64, T^2/(160 pi^2))` | `kappa > 0` | `min` of two positive numbers | zero residual | ELEMENTARY |
| H321-38 | `S^2 >= kappa d^2`, `S=0`, `kappa>0` (row 37), `d^2>=0` | `d=0` | `kappa d^2 <= 0` forces `d^2=0` | zero residual | ELEMENTARY |
| H321-39 | `d^2=c^2+y^2=0` | `c=0` and `y=0` | a sum of two nonnegative squares is zero only if both are zero | zero residual | ELEMENTARY |
| H321-40 | `c=0`, `y=0`, `x^2+y^2=1-c^2` | `x=1` or `x=-1` | substitute into `x^2=1` and factor | alignment | ELEMENTARY |
| H321-41 | rows 39,40, `A=(alpha,0,0)`, `k=(x,y,c)` | `c=0` and `k=(+1,0,0)` or `k=(-1,0,0)`, i.e. `k=+-A/|A|` | combine rows 39,40 in the coordinates of row 03 | alignment | ELEMENTARY |
| H321-42 | `S^2 >= kappa d^2`, `kappa>0`, `S>=0`, `d>=0` | `d <= S/sqrt(kappa)` | divide by `kappa`, then take nonnegative square roots | `d <= S/sqrt(kappa)` | ELEMENTARY |
| H321-43 | `c=0`, `y=0`, `R/alpha = (-beta c x y, c(F+beta x^2), -F y)` (row 02), `F=1/4` | `R=0` | substitute `c=0`, `y=0` | converse | ELEMENTARY |
| H321-44 | `c=0`, `F=1/4`, `R_2/alpha=-F y`, `R_2=0` | `y=0` | `-y/4=0`, divide by `-1/4 != 0` | converse | ELEMENTARY |
| H321-45 | `c=0`, `y=0`, `d^2=c^2+y^2` | `d=0` | substitute | converse | ELEMENTARY |
| H321-46 | `c=0`, `R(t0)=0`, rows 44,45,40 | `d=0` and `k=+-A/|A|` | combine rows 44,45,40 and read `A/alpha=e1` | converse | ELEMENTARY |

### (D) Model remarks (h321 sections 1 and 5)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H321-47 | `A=m=e3` (so `A.m=1`), `k=m`, `c=k.m=1`, `F=(1-5c^2)/4`, `beta=5/2`, `R=k x [F A+beta(k.A)(k-cm)]` | `R=0` and `c=1` | `k-c m=0` and `k x A=0`, so `R=0` | `A.m=0` is necessary | ELEMENTARY |
| H321-48 | `c^2=11/15`, `F=(1-5c^2)/4`, `G=(11-15c^2)/4` | `F=-2/3` and `G=0` | substitute the exact rational `c^2=11/15` | `T`-dependence example | ELEMENTARY |
| H321-49 | `c^2=11/15`, `k=(l,0,c)`, `l^2=1-c^2`, `A=(alpha,0,0)`, `G=0` (row 48), `R/alpha` as row 02 | `R(t0)=0` and `d^2=c^2=11/15` | substitute `y=0` and `G=0` in row 02, then `d^2=c^2+y^2` | `T`-dependence example | ELEMENTARY |

## Coverage of h321's claim

| Case of h321 | Eligible rows | Dropped pieces |
|---|---|---|
| Residual vector and its components | 01, 02 | D01, D02, D03 |
| Squared norm `Q` and the multipliers `F`, `G` | 05, 06 | D03 |
| Pole `c^2=1` (a subcase of Case B) | 07, 08 | D04 |
| Distance `d^2` and `d^2=c^2+(1-c^2)s` | 03, 04 | D03 |
| Case A, `c^2 <= 1/10` (includes `c=0`): floor and `S^2 >= d^2/64` | 09, 10, 11, 12, 13, 14, 15, 16 | D08 |
| Case B, `c^2 > 1/10` (includes `0<|c|<1` and `|c|=1`): multiplier floor | 17, 18, 19 | — |
| Case B: second time, `Delta`, two-point identity and bound | 20, 21, 22, 23, 24, 25, 26, 27, 28a, 28b | D04, D05, D06 |
| Case B: concavity chain to `kappa` | 29, 30, 31, 32, 33, 34 | D07 |
| `|c| <= d <= S/sqrt(kappa)` | 35, 36, 42 | D08 |
| `R=0` on a window `=>` `d=0`, `c=0`, `k=+-A/|A|` | 37, 38, 39, 40, 41 | D08 |
| Converse: `c=0` and `k=+-A/|A|` `=>` `R(t0)=0` | 43, 44, 45, 46 | — |
| `A.m=0` and `|A|>0` as needed hypotheses | 47 | D09 |
| Constant depends on `T`; example at `c^2=11/15` | 48, 49 | D10, D11 |

Every clause is either an eligible row or a named dropped piece. The two cases
`c^2 <= 1/10` (A) and `c^2 > 1/10` (B) are complementary and cover `c=0`, `0<|c|<1`,
`|c|=1` and `c^2=11/15`. No case is unaccounted for.

## Note on the section 1 example

h321 section 1 says "at `c^2 = 11/15` and `k(t0) = A/|A|`". With `A.m = 0` and `c = k.m`,
`k(t0)=A/|A|` forces `c=0`, which contradicts `c^2=11/15`. The exact content that matches
the component formula is `k(t0)=(l,0,c)`, `l^2=1-c^2`: the horizontal part of `k` is along
`A`, not `k` itself. Row 49 states it that way. The literal reading is false and supports
no row.

## DROPPED (ineligible, with reason)

**D01 h321 join 1: the frozen limit model from note 100 section 3.** Reason: read-only
join and a cited source; `m,A` constant, `A.m=0`, `k'=c k x m` are not derived here.

**D02 h321 join 2: the residual formula from note 184 section 2.** Reason: read-only join;
the bracket `F A + beta(k.A)(k-c m)` is quoted, not derived from the equations of motion.

**D03 h321 angle bookkeeping: `e(t)=e0-ct`, `x=l cos e`, `y=l sin e`, and
`x^2=(1-c^2)(1-s)`, `y^2=(1-c^2)s`.** Reason: `A15` trigonometric atoms and the rotation
of `k` (dynamics). Only the polynomial consequences are eligible, as rows 04,05,12.

**D04 h321 `g=cos Delta` with `0<=g<=1`.** Reason: `A15` trigonometric atom plus a range
fact for cosine on `[0,pi/2]`.

**D05 h321 two-point identity `s1+s2=1-cos D cos(e1+e2)`, `|cos(e1+e2)|<=1`.** Reason:
`A15` symbolic trigonometry. Its polynomial shadow is eligible as rows 22,23; the
trigonometric reading of `D` and `e1+e2` is not.

**D06 h321 `1-cos Delta = 2 sin^2(Delta/2)`.** Reason: `A15` trigonometric identity. Admitted
only as the exact antecedent `1-g=2 sD` of row 28a; it is not proved.

**D07 h321 concavity: `sin y >= 2y/pi` on `[0,pi/2]`, hence `sin(Delta/2) >= Delta/pi`.**
Reason: `A15` plus external analysis (concavity of sine). Admitted only as the exact
antecedent of row 30; it is not proved.

**D08 h321 sup and the window point.** `S = sup |R|/alpha` gives `S >= |R(t0)|/alpha` and
`R=0` throughout gives `S=0`. Reason: a supremum over a continuum interval is real
analysis, not finite algebra; used by rows 14,16,38.

**D09 h321 section 5 additions of the model.** `A.m=0`, `|A|=alpha>0`, and `c=k.m` are the
exact antecedents of the whole claim; they are model hypotheses, not derivable here. The
counterexample row 47 shows `A.m=0` cannot be dropped; the necessity of `alpha>0` is a
scaling remark, not a row.

**D10 h321 section 6: the real-orbit stability estimate.** The frozen residual differs
from the true residual by `C epsilon`. Reason: unwritten external analysis (a polynomial
Lipschitz bound on the frozen residual).

**D11 h321 section 6: the whole-window near-`A` estimate and the decimal bars.** Reason:
hand triangle-inequality analysis with the decimal surrogates `0.86` and `1.2`; the exact
part `|c|<=d` survives as row 35. The decimal is numerical evidence.

**D12 h321 section 6: the float sanity run (`S^2/(kappa d^2) > 3.6`).** Reason: numerical
evidence; no row uses a float.

**D13 h321 section 1: the decimal `d` is about `0.86` at `c^2=11/15`.** Reason: numerical
evidence. The exact values `F=-2/3`, `G=0`, `R(t0)=0`, `d^2=11/15` survive as rows 48,49.

**D14 h321 section 1: "the constant depends on `T` and must."** Reason: the qualitative
assertion rests on the motion of `k` over the window (D03) and on Case B; the arithmetic
example (rows 48,49) shows `G=0, R(t0)=0` but not the dependence by itself.

**D15 `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition.** No row
imports an integral, a derivative through the fundamental theorem, a trigonometric atom,
or a phase average. Every place h321 needs one is D03-D07 or D12.

**D16 Parent H32 clauses (ii) and (iii) (the limit `c->0`, `k` near `A`, `W->0`, and the
staying in `U(r)`).** Reason: they belong to siblings h322 and h323, not to this child;
they are out of scope here.

## What this does not do

This ledger splits the frozen-model clause of h321 into 50 self-contained real-algebra
implications. It proves none of them here and writes no program. h321 stays as the leaf
states it: Case B's concavity chain (D06, D07) and the sup reading (D08) are dropped, so
the quantitative conclusion is not closed by eligible rows alone. No claim of strict
closure is made.
