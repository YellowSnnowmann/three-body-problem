# m1-extract-h5-two-sided-zero-threshold-decay: mechanical micro-ledger

Date: 2026-12-14. Read-only extraction for child
`h5-two-sided-zero-threshold-decay` under parent `H5`. No proof program is written and no
existing file is edited. The ledger splits the child's exact displayed claim into one-step
implications that current totum can check as finite algebra, order, substitution or
quotient/remainder. Nothing here closes the child, H5 or H. No row is a self-declared strict
closure.

## Sources read

- [`h5-two-sided-zero-threshold-decay.md`](h5-two-sided-zero-threshold-decay.md): the claim
  (sections 1 to 4), the joins J1 to J6, and section 6.
- [`h5-two-sided-zero-threshold-decay.totum.py`](h5-two-sided-zero-threshold-decay.totum.py):
  the five checked facts, used only to fix the exact algebraic shapes.
- [`m1-extract-h5.md`](m1-extract-h5.md): the parent extraction, read only to reuse the same
  arithmetic and not contradict its rows. Its rows H5-35 to H5-45 are the same arithmetic.

No other file was read. `b_polar_shadow.totum.py` and note 184 are referred to by the child but
were not read here; they are listed in DROPPED.

## Exact remaining claim of the child

Let `a>0`, `bL>=0`, `bD>=0`, `n>=1`, and `U_j,S_j>=0` for `j=0..n`, with
`M_j=max(U_j,S_j)`. Rows: (H1) for `0<=j<n`, `U_j>=S_j` implies
`U_{j+1}>=(1+a)U_j`; (H2) for `0<j<=n`, `S_j>=U_j` implies `S_{j-1}>=(1+a)S_j`.

**Part A.** With `C=max(M_0,M_n)`, for every `j`
`M_j<=C(1+a)^(-min(j,n-j))<=C exp(-kappa min(j,n-j))`, `kappa=a/(1+a)`; and `a<=1` gives
`kappa>=a/2`.

**Part B.** With `m=floor(n/2)`, base orbit `x_0..x_n`, graph orbit `y` with `y_m=x_m`,
`d_j=|x_j-y_j|`, and (H3),(H4), `g=a-bL>0`: `d_j<=bD C(1+a)/g` for every `n,j`.

**Part C.** If `e'<=q e+b/(1+a)` with `q=(1+bL)/(1+a)<1` and `e` starts at `0`, then
`(1-q)e<=b/(1+a)` at every step, so `e<=b/g`; the weaker `e'<=q e+b` keeps `(1-q)e<=b`.

The constant rows use `k` for the note's `kappa1`.

## Eligibility rule

A row is eligible only if it is one self-contained implication with explicit scalar antecedents
and one step of finite algebra, order, substitution or quotient/remainder, expressible with
`show`, `given`, `exact` or `repeats`. No row assumes its own conclusion; a hypothesis that is
another leaf's conclusion is named as such. Exponent comparisons below are over integer
exponents with base `1+a>1`; `repeats` is the current finite-iteration construct.

## Eligible ledger (TZD-01 to TZD-35, dependency order)

A = envelope; Bf/Bb = Part B forward/backward; K = constants; C = normalised recurrence.

| id | exact hypotheses | exact conclusion | one proof step |
|---|---|---|---|
| TZD-01 | `a>0`; `C>=0`; `M=0`; integer `e>=0`; `F=(1+a)^(-e)` | `M<=C*F` | `0<=C` and `F>0`; the left side is `0` |
| TZD-02 | `a>0`; `U>0`; `0<=S<=U`; `S1>=0`; `U1>=(1+a)*U`; `S>=(1+a)*S1` | `S1<U1` | `(1+a)*S1<=S<=U<U1` |
| TZD-03 | `a>0`; `S>0`; `0<=U<=S`; `U0>=0`; `S0>=(1+a)*S`; `U>=(1+a)*U0` | `U0<S0` | `(1+a)*U0<=U<=S<S0` |
| TZD-04 | `a>0`; `c0>=0`; integers `0<=j<=n`; `M_n=c0`; `M_i>=0` all `i`; `(1+a)*M_{i+1}<=M_i` for `i=j..n-1`; `G_n=c0`, `G_i=(1+a)*G_{i+1}` | `M_j<=G_j` and `G_j=c0*(1+a)^(-(n-j))` | `repeats` invariant `M_i<=G_i` with `G` shrinking; substitute `G` |
| TZD-05 | `a>0`; `c0>=0`; integers `0<=j<=n`; `M_0=c0`; `M_i>=0` all `i`; `(1+a)*M_i<=M_{i-1}` for `i=1..j`; `G_0=c0`, `(1+a)*G_i=G_{i-1}` | `M_j<=G_j` and `G_j=c0*(1+a)^(-j)` | mirror `repeats` invariant; substitute `G` |
| TZD-06 | `a>0`; integers `e>=f>=0`; `0<=X<=C`; `X1=X*(1+a)^(-e)` | `X1<=C*(1+a)^(-f)` | `(1+a)^(-e)<=(1+a)^(-f)` for `1+a>1`; then `X<=C` |
| TZD-07 | integers `n>=1`, `0<=j<=n` | `min(j,n-j)<=j`, `min(j,n-j)<=n-j`, `min(j,n-j)>=0` | definition of `min` of two nonnegatives |
| TZD-08 | `a>0`; `a<=1`; `kappa=a/(1+a)` | `kappa>=a/2` | `2>=1+a` since `a<=1`; multiply `a/(1+a)>=a/2` |
| TZD-09 | `a>0`; `bD>=0`; `C>=0`; `M>=0`; `M<=C*(1+a)^(-e)`; `eps=bD*M` | `eps<=bD*C*(1+a)^(-e)` | multiply the bound by `bD>=0` |
| TZD-10 | integers `n>=1`, `0<=j<=n-1`; `m=floor(n/2)`; `j>=m` | `min(j,n-j)>=n-1-j` | if `j>=n-j` then `min=n-j>=n-1-j`; else `j=(n-1)/2` and `min=j=n-1-j` |
| TZD-11 | `a>0`; integers `n,j`; `Z=bD*C*(1+a)^(-(n-1-j))`; `Znext=bD*C*(1+a)^(-(n-2-j))` | `Znext=(1+a)*Z` | exponent identity `n-2-j=(n-1-j)-1`; one factor of `1+a` |
| TZD-12 | `a>0`; `bD>=0`; `C>=0`; `min(j,n-j)>=n-1-j`; `eps<=bD*C*(1+a)^(-min(j,n-j))` | `eps<=bD*C*(1+a)^(-(n-1-j))` | monotone power with base `1+a>1` |
| TZD-13 | `bL>=0`; `eps>=0`; `d>=0`; `|G(u)-G(v)|<=(1+bL)*|u-v|`; `|x1-G(x)|<=eps`; `d=|x-y|`; `y1=G(y)` | `|x1-y1|<=(1+bL)*d+eps` | triangle: `|x1-y1|<=|x1-G(x)|+|G(x)-G(y)|`; substitute |
| TZD-14 | `y_m=x_m` | `|x_m-y_m|=0` | substitution, `|x-x|=0` |
| TZD-15 | `g>0`; `bL>=0`; `Z0>=0`; `d0=0`; each step `Z'=(1+g+bL)*Z`, `0<=eps<=Z`, `d'<=(1+bL)*d+eps` | `g*d<=Z` at every step | `g d'<=(1+bL)g d+g eps<=(1+bL)Z+gZ=(1+g+bL)Z=Z'`; `repeats` |
| TZD-16 | `a>0`; `bD>=0`; `C>=0`; integers `j<=n`; `Z=bD*C*(1+a)^(-(n-1-j))` | `Z<=bD*C*(1+a)` | `n-1-j>=-1`, so exponent `<=1`; at `j=n` equality |
| TZD-17 | `g>0`; `d>=0`; `Z<=bD*C*(1+a)`; `g*d<=Z` | `d<=bD*C*(1+a)/g` | divide by `g>0` |
| TZD-18 | integers `n>=1`, `0<=j<=m=floor(n/2)` | `min(j,n-j)=j` | `j<=n/2<=n-j` |
| TZD-19 | `a>0`; `Z=bD*C*(1+a)^(-j)`; `Zprev=bD*C*(1+a)^(-(j-1))` | `Zprev=(1+a)*Z` | exponent identity `-(j-1)=-j+1` |
| TZD-20 | `min(j,n-j)=j`; `eps<=bD*C*(1+a)^(-min(j,n-j))` | `eps<=bD*C*(1+a)^(-j)` | substitute `min=j` |
| TZD-21 | `bL>=0`; `eps>=0`; `|Gi(u)-Gi(v)|<=(1+bL)*|u-v|`; `|x0-Gi(x)|<=eps`; `d=|x-y|`; `y0=Gi(y)` | `|x0-y0|<=(1+bL)*d+eps` | triangle with `Gi` in place of `G` |
| TZD-22 | `a>0`; `bD>=0`; `C>=0`; integer `j>=0`; `Z=bD*C*(1+a)^(-j)` | `Z<=bD*C` | exponent `-j<=0`, power `<=1` |
| TZD-23 | `g>0`; `d>=0`; `g*d<=Z<=bD*C` | `d<=bD*C/g` | divide by `g>0` |
| TZD-24 | `a>0`; `bD>=0`; `C>=0`; `g>0`; `d<=bD*C/g` | `d<=bD*C*(1+a)/g` | `1<=1+a`; multiply the bound by `1+a` |
| TZD-25 | `p>0`; `k>0`; `c>0`; `a=k*p^5`; `bL=c*p^9`; `2*c*p^4<=k` | `bL<=a/2` | `bL/a=(c/k)*p^4<=1/2` |
| TZD-26 | `p>0`; `k>0`; `c>0`; `a=k*p^5`; `bL=c*p^9`; `bD=c*p^9`; `2*c*p^4<=k`; `a<=1` | `k*bD*(1+a)<=4*c*p^4*(a-bL)` | cancel `c*k*p^9>0`: left `1+a<=2`; right `4*(1-(c/k)*p^4)>=2` |
| TZD-27 | `p>0`; `k>0`; `c>0`; `g=a-bL>0`; `bD*(1+a)*k<=4*c*p^4*(a-bL)` | `bD*(1+a)/(a-bL)<=4*(c/k)*p^4` | divide by `k*(a-bL)>0` |
| TZD-28 | `k>0`; `c>0`; `C>=0`; `g>0`; `d<=bD*C*(1+a)/g`; `bD*(1+a)/g<=4*(c/k)*p^4` | `d<=4*(c/k)*p^4*C` | substitute the quotient bound, multiply by `C>=0` |
| TZD-29 | `a>0`; `bL>=0`; `q=(1+bL)/(1+a)` | `q<1` iff `bL<a` | cross-multiply by `1+a>0` |
| TZD-30 | `a>0`; `bL>=0`; `Z>0`; `Z'=(1+a)*Z`; `d'<=(1+bL)*d+eps`; `0<=eps<=Z`; `e=d/Z`; `e'=d'/Z'` | `e'<=((1+bL)/(1+a))*e+1/(1+a)` | divide by `Z'>0`; `d/Z=e`; `eps/Z<=1` |
| TZD-31 | `eps>=0`; `Z>0`; `eps<=Z` | `eps/Z<=1` | divide by `Z>0` |
| TZD-32 | `a>0`; `b>=0`; `q>=0`; `e0=0` | `(1-q)*e0<=b/(1+a)` and `(1-q)*e0<=b` | `(1-q)*0=0<=b/(1+a)<=b` |
| TZD-33 | `0<=q<1`; `b>=0`; `(1-q)*e<=b/(1+a)`; `e'<=q*e+b/(1+a)` | `(1-q)*e'<=b/(1+a)` | `(1-q)e'<=(1-q)q e+(1-q)b/(1+a)<=q b/(1+a)+(1-q)b/(1+a)` |
| TZD-34 | `a>0`; `bL>=0`; `g=a-bL>0`; `b>=0`; `q=(1+bL)/(1+a)`; `(1-q)*e<=b/(1+a)` | `e<=b/g` | `1-q=g/(1+a)`; multiply by `(1+a)/g>0` |
| TZD-35 | `0<=q<1`; `b>=0`; `(1-q)*e<=b`; `e'<=q*e+b` | `(1-q)*e'<=b` | same step as TZD-33 with `b` in place of `b/(1+a)` |

## Coverage of every case of the child's claim

| Clause of the claim | Covered by | Outside the ledger |
|---|---|---|
| A, `M_j=0` | TZD-01 | none |
| A, unstable node (Step 1, chain to `n`) | TZD-02, TZD-04, TZD-06, TZD-07 | H1 row (D01) |
| A, stable node (Step 2, chain to `0`) | TZD-03, TZD-05, TZD-06, TZD-07 | H2 row (D01) |
| A, `M_j>0` is unstable or stable | TZD-02, TZD-03 plus total order of `U_j`,`S_j` at TZD-07 | none; `max` is one of the two |
| A, rational envelope `C(1+a)^(-min)` | TZD-04, TZD-05, TZD-06, TZD-07 | none |
| A, exponential envelope and `kappa` | TZD-08 keeps `kappa>=a/2` | `(1+a)^(-m)<=exp(-kappa m)` is D04 |
| B, forward half `m..n` | TZD-09, TZD-10, TZD-11, TZD-12, TZD-13, TZD-14, TZD-15, TZD-16, TZD-17 | H3 defect and H4 Lipschitz provenance (D02, D03); `y` existence (D06) |
| B, backward half `m..1` | TZD-18, TZD-19, TZD-20, TZD-21, TZD-15, TZD-22, TZD-23 | same D02, D03, D06 |
| B, `d_m=0` | TZD-14 | none |
| B, combine the two halves | TZD-24 | none |
| B, constants `bL<=a/2`, product bound | TZD-25, TZD-26, TZD-27, TZD-28 | `a=k p^5` etc. are exact antecedents; no source |
| B, `O(p^(M+4))`/`O(p^4)` reading | exact `4(c/k)p^4 C` kept at TZD-28 | asymptotic reading is D07; tube input is D12 |
| C, largest-defect `Z` recurrence | TZD-15, TZD-30 | none |
| C, `q<1` and normalised step | TZD-29, TZD-30, TZD-31 | none |
| C, base and one-step invariant | TZD-32, TZD-33 | none |
| C, conclusion `e<=b/g` | TZD-34 | none |
| C, weaker form `e'<=q e+b` | TZD-32, TZD-35 | none |
| every `n`, every `j` | `repeats` at TZD-04, TZD-05, TZD-15; integer index rows TZD-10, TZD-18 | hand glue J6 is D05 |

No clause is omitted: each is an eligible row or a named dropped piece.

## DROPPED (ineligible, with exact reason)

| id | dropped piece | why ineligible |
|---|---|---|
| TZD-D01 | J1: note 184 s.5 rows give (H1),(H2) with growth `1+a`, `a=k p^5`, zero threshold, `O(p^9)` row error absorbed | unproved read-only join to a cited note; no program checks the dynamical row form |
| TZD-D02 | J2: base map differs from graph map by `bD*\|w_j\|`, `bD=c p^9` (H3) | unproved read-only join |
| TZD-D03 | J3: `G`, `G^{-1}` are `(1+bL)`-Lipschitz in the comparison coordinates, `bL=c p^9<a` (H4); the coordinates giving `bL<a` are not specified | unproved read-only join; section 5 item 2 says possibly ill-posed; external analysis |
| TZD-D04 | J4: `(1+a)^(-m)<=exp(-kappa m)`; the exponential envelope; convergence of `sum_l exp(-kappa2 p^5 l)(1+O(p^9))^(l+1)` | exterior log/exp and series analysis, a cited textbook result; not a finite algebraic step |
| TZD-D05 | J6: the hand glue joining the `repeats` inductions, and the claim "proved, conditional on J1 to J6 only" | hand composition over the joins; not one implication |
| TZD-D06 | existence of the exact graph orbit `y` with `y_m=x_m` forwards and backwards, i.e. existence of `G^{-1}` iterates | dynamical existence resting on D03; needed to state Part B, not decomposed |
| TZD-D07 | `O(p^(M+4))` when `C<=p^M`, and `O(p^4)` when `C=1` | asymptotic notation with a variable exponent; no exact scalar certificate, though the exact `4(c/k)p^4 C` is kept in TZD-28 |
| TZD-D08 | section 2 Remark: the threshold form for `M_j` above `p^M` | a different claim with a threshold; structural and dependent on the parent tube joins |
| TZD-D09 | `sharpness_needs_the_lipschitz_excess_below_the_growth_rate` (`bL=a`, `e'=e+r`) | side counterexample, not part of the displayed claim, and it takes `bL=a`, violating `bL<a` |
| TZD-D10 | `b_polar_shadow.totum.py` "checks in its weaker form" | cited program, read not run; no machine check here |
| TZD-D11 | section 5 prose items 1 to 6 (why `bL<a` is needed, whether `bL` is `O(p^9)`, `C` is the endpoint, odd length, decay at the middle, the note's weaker inequality) | commentary and analysis; the exact scalar content is kept in TZD-24, TZD-26, TZD-28, TZD-35 |
| TZD-D12 | "the earlier argument of section 5 puts `C` in the `p^M` tube" | rests on the parent H5 tube-entry joins, an unproved read-only join |
| TZD-D13 | any float, `Decimal`, grid or CSV run | numerical evidence; the child states floats were not used, and nothing here rests on one |
| TZD-D14 | the status meta-sentence and the join-conditional closure | conditional on D01 to D05; not a decomposable implication |
| TZD-D15 | feeding Part B into the parent's diameter and exclusion bounds | composition with parent H5, outside this child's exact displayed claim |

## Boundary

This is a mechanical decomposition, not a proof of the child. It does not supply H1 to H4, does
not prove the joins, and does not close the child, H5 or H. Every eligible row is one exact
implication; every piece needing a read-only join, a cited source, external analysis or
numerical evidence is named in DROPPED. No row assumes its own conclusion, and no row declares a
strict closure.
