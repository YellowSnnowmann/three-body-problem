# m1-extract-p1: mechanical micro-ledger for child P1 under parent P

Scope: the exact remaining claim carried by
[b4-p-parabolic-a5-section-admissibility-and-critical-shot.md](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md)
and its program, serving node **P1** of [LEAF_B.md](../../LEAF_B.md). Read: that `.md` and
`.chem.py`, the directly linked [p1-effective-section.md](p1-effective-section.md) section 2 and
section 4 (constants and the explicit S0), and [b6-focus-p-p1.md](b6-focus-p-p1.md) section 7
(the blocker list B1 to B8). Nothing else is used. No existing file is edited and no proof
program is written.

This is a **ledger**, not a proof. It splits the claim into elementary obligations and records
what cannot be made elementary. **No strict closure is declared.** P1 stays
`strict_closed = false`.

## The exact child claim

On a fixed pair `(i,j)` with third body `k`, fix `G`, masses, `eps0 < 0`, `sigma > 0`, and a
section radius `S`. Put `W = -n eps0/2`, `a = 2A/W`, `A = G m_i m_j`, `n = m_i m_j/(m_i+m_j)`,
`Bp = G m_k(m_i+m_j)`, `Q = n G m_k a^2/S^(3/2)`. Let `S >= S0` (the explicit maximum of
p1-effective-section section 4) and let the crossing state have inner energy `eps0`, inner spin
`s0 >= sigma`, and outer angular momentum `|b| <= H`. Then the four residuals hold on the
unresolved ascent:

* **r11** `spin_and_energy_persist_on_ascent`: `n eps = E - K_out - U_far <= -W/2`, so
  `eps <= -W/(2n) = -w0`; `r < a`; and (given HS) `s >= sigma/2`.
* **r12** `cone_improvement`: given HT (`D <= z/1000`) and HD, on a common unresolved prefix
  `w >= w0/2`, `|p'| <= w/4`, `z'' >= (31/16) beta z`, `|p''| <= (5/16) beta z <= z''/5`.
* **r13** `critical_shot_exists`: given HS, some `v` in `I = [0, 3/sqrt(S)]` has a shot that
  never turns, never fast-escapes, is defined for all forward time, has `R -> infinity` and
  limiting relative speed `0`.
* **r14** `spin_floor_from_hit_floor`: given HU and the Part 2 data, `s0 > sigma`.

The whole claim is **proved-conditional** on HS, HT, HU (notes 15/16, hand proofs under review)
and on textbook ODE/continuity/measure theory. The ledger below extracts the arithmetic core and
separates it from every input the task marks ineligible.

## Eligibility rule applied

A piece is **eligible** only when it is a self-contained elementary implication over exact
rationals: its hypotheses are explicit scalar or geometric antecedents, its conclusion follows
in one algebraic, order, substitution, or quotient/remainder step, and current chemlean can
express it with `unknown`/`given`/`show` or `exact`. A desired conclusion is never placed among
the hypotheses. A nontrivial dynamical estimate (HS, HT, HU, conservation, the angular-momentum
bound, the pull-range geometry) is *not* eligible; its already-derived scalar consequence may
still appear as an explicit hypothesis of an eligible combine, and is listed under Dropped.

## Case coverage of the claim

Every branch of r11 to r14 is either an eligible obligation or a named dropped piece.

| claim branch | cases | eligible | dropped |
|---|---|---|---|
| r11 energy band | (a) interior `r < a`; (b) first equality `r = a` | HE-01..HE-07 | D-01, D-02, D-03 |
| r11 spin half | never-turning and turning ascent | SL-04, SL-05, SL-06 | D-09, D-19 |
| r12 cone | radial and transverse; `D<=z/1000` and sharper `D<=z/91` | R12-01..R12-08 | D-22..D-27 |
| r13 critical shot | slow endpoint; fast endpoint; middle shot; tail and speed limit; collision-freeness; `R'^2>=1/R` on the middle shot | R13-01..R13-06, SL-05 | D-13..D-21 |
| r14 spin floor | supposition `s0 <= sigma` -> centrifugal quarter, radial acceleration, speed cap, contradiction | R14-01..R14-04 | D-28, D-29 |
| section S0 | each condition met for `S >= S0` | S0-01..S0-04 | D-30, D-31 |
| obstruction checks (metadata) | HT, HS, HU load-bearing | LB-01..LB-03 | D-33, D-34 |
| HD direction input to r12 | arithmetic thresholds only | HD-01, HD-02 | D-04, D-06, D-07, D-08 |
| HR radial input to r13 | constants and combines only | HR-01..HR-04 | D-04, D-05, D-06 |
| wave-integral composition | none in P1 | — | D-32 |

## Eligible obligations (dependency order)

Each row is one proof step. `R2` means `R^2`; `rt` is an abstract positive `sqrt(S)` with
`rt^2 = S` (chemlean's `sqrt` is inexact, so it enters as an unknown, as the companion does).

| id | hypotheses | conclusion | one step |
|---|---|---|---|
| HE-01 | `Bp>0, W>0, R>=S, r<=a, S>=a+2*Bp/W` | `Bp/(R-r) <= W/2` | `R-r >= S-a >= 2*Bp/W > 0`, so divide `Bp>0` by it and substitute |
| HE-02 | `W>0, E<=-W, K>=0, U>=-W/2, E_pair=E-K-U` | `E_pair <= -W/2` | substitute: `E-K-U <= -W-0+W/2 = -W/2` |
| HE-03 | `n>0, E_pair=n*eps, E_pair<=-W/2` | `eps <= -W/(2n)` | divide the inequality by `n>0` |
| HE-04 | `n>0, W=-n*eps0/2, W=2*n*w0` | `w0 = -eps0/4` | `w0 = W/(2n) = (-n*eps0/2)/(2n)` and cancel |
| HE-05 | `A>=0, W>0, r>0` | `2*A*r - W*r^2 <= A^2/W` | expand `W*(r-A/W)^2 >= 0` and divide by `W` |
| HE-06 | `A>0, W>0, a=2*A/W` | `2*A*a - W*a^2 = 0` | substitute `a=2A/W`: `4A^2/W - 4A^2/W = 0` |
| HE-07 | `n>0, B<=0, sq < n*B` | `sq < 0` | `n*B <= 0`, so `sq < n*B <= 0` by transitivity |
| HR-01 | none (`A,W>0` if units wanted) | `7/8 <= 15/17` and `16/9 <= 2` | cross-multiply: `7*17=119<=120=8*15`; `16<=18=9*2` |
| HR-02 | `c>=15/16, m<=17/16, m>0` | `c/m >= 15/17` | `c/m >= (15/16)/m >= (15/16)*(16/17)` |
| HR-03 | `R2>0, h2<=3/(8*R2), g>=7/(8*R2)` | `h2-g <= -1/(2*R2)` | subtract: `3/8-7/8 = -4/8 = -1/2` |
| HR-04 | `R2>0, g<=16/(9*R2)` | `g <= 2/R2` | `16/9 <= 2`, so `16/(9*R2) <= 2/R2` |
| HD-01 | `H>=0, a>=0, rt>=4096*H, S>=1024*a, rt^2=S` | `4*H/rt + a/S <= 1/512` | `4H/rt <= 4/4096 = 1/1024`, `a/S <= 1/1024`, add |
| HD-02 | `H>=0, rt>0, drift=H*integral, integral<=4/rt` | `drift <= 4*H/rt` | multiply the bound by `H>=0` |
| SL-01 | `x>=1, 0<=aa<=1/4` | `2/(x-aa)^3 <= 128/(27*x^3)` | `x-aa >= 3x/4`, cube and reciprocate `2 < 128/27*(4/3)^3` |
| SL-02 | none | `(128/27)*(2/3) = 256/81` | exact rational multiplication `128*2/(27*3)` |
| SL-03 | `Q>=0, sigma>0, Q<=3*sigma/56` | `(256/81)*Q <= sigma/2` | `(256/81)*(3/56) = 32/189 < 1/2` |
| SL-04 | `Q>=0, sigma>0, Q<=3*sigma/56` | `(28/3)*Q <= sigma/2` | `(28/3)*(3/56) = 28/56 = 1/2` |
| SL-05 | `s0>=sigma, loss<=sigma/2, s=s0-loss` | `s >= sigma/2` | `s >= sigma - sigma/2 = sigma/2` |
| SL-06 | `n>0, s=n*h, s>=sigma/2` | `h >= sigma/(2n)` | divide by `n>0` |
| R13-01 | `S>0` | `-1/(2*S^2) < 0` | `S^2>0`, reciprocal positive, negate |
| R13-02 | `r>0, r^2=S, v=3/r` | `v^2 - 4/S = 5/S` and `5/S > 0` | substitute `v^2=9/S`: `9/S-4/S = 5/S` |
| R13-03 | `R>0, Rp>=0, Rpp >= -2/R^2` | `2*Rp*(Rpp+2/R^2) >= 0` | product of two nonnegative factors |
| R13-04 | `R>=S0>0, rp2<=4/R` | `rp2 <= 4/S0` | `4/R <= 4/S0`, then transitivity |
| R13-05 | `c>0, R>0, rp2>=0, rp2<=1/R-c` | `R <= 1/c` | `0<=rp2<=1/R-c` gives `c<=1/R` |
| R13-06 | `R>0, Rp>=0, Rpp<=-1/(2*R^2)` | `2*Rp*Rpp + Rp/R^2 <= 0` | `2RpRpp <= -Rp/R^2`; add `Rp/R^2` |
| R12-01 | `(ell-e)^2<=(1/256)^2, (ell+e)^2<=4` | `(3*ell^2-3*e^2)^2 <= (6/256)^2` | `3l^2-3e^2 = 3(l-e)(l+e)`; square, use `9*(1/256)^2*4` |
| R12-02 | `dx=dy-dxi, |dxi|<=D, D>=0` | `dx <= dy+D` and `-dx <= -dy+D` | `dx = dy-dxi <= dy+|dxi| <= dy+D` |
| R12-03 | `z>=0, 0<=D<=z/1000` | `(6/256)*(5z/4)+3D <= z/16` | `30/1024+3/1000 < 1/16` (both sides exact) |
| R12-04 | `z>=0, 0<=D<=z/91` | `(6/256)*(5z/4)+3D <= z/16` | `30/1024+3/91 = 5802/93184 < 5824/93184 = 1/16` |
| R12-05 | `beta>0, z>=0, zpp/beta-2z >= -z/16` | `zpp >= 31*beta*z/16` | `zpp/beta >= 2z-z/16 = 31z/16`; multiply by `beta` |
| R12-06 | `beta>0, z>=0, |p|<=z/4, |p''/beta+p|<=z/16` | `|p''| <= 5*beta*z/16` | `p'' = beta[(p''/beta+p)-p]`, triangle `beta(z/16+z/4)` |
| R12-07 | none | `5/16 <= 31/80` | `25/80 <= 31/80` |
| R12-08 | `w>=w0>=0, |p'|<=(w-w0)/5` | `|p'| <= w/4` and `w >= w0/2` | `(w-w0)/5 <= w/5 <= w/4`; `w>=w0` halves |
| R14-01 | `k>0, d>0, r>=d, s2<=k*d/4` | `s2/r^3 <= k/(4*r^2)` | `k*d/(4r^3) <= k/(4r^2)` since `d<=r` |
| R14-02 | `k>0, 0<r<=a` | `-k/r^2+k/(4r^2)+k/(4a^2) <= -k/(2a^2)` | `-3k/(4r^2) <= -3k/(4a^2)`; add `k/(4a^2)` |
| R14-03 | `c,T>0, rT<=r0-c*T, |r0|<=V, |rT|<=V` | `c*T <= 2V` | `cT <= r0-rT <= |r0|+|rT| <= 2V` |
| R14-04 | `V>0` | `5V/2 > 2V` | subtract `2V`: `V/2 > 0` |
| S0-01 | `S>=S0, c1,c2,c3,c4 <= S0` | `ci <= S` for each `i` | transitivity `ci <= S0 <= S` |
| S0-02 | `S>=1, S1=S, f*(9+H^2)/W<=S, W>0,H>=0,f>0` | `f*(9/S+H^2/S1^2)/2 <= W` | `9/S+H^2/S^2 <= (9+H^2)/S <= W/f`; multiply by `f/2` |
| S0-03 | `S>0, S3=S^3, c,T,sigma>0, 128*c*T/sigma<=S3` | `128*c*T/S^3 <= sigma` | `S^3 >= 128cT/sigma`, reciprocate, multiply `128cT` |
| S0-04 | `S>0, S3=S^3, g,a,k>0, 512*g*a^2/k<=S3` | `128*g/S^3 <= k/(4a^2)` | `S^3 >= 512ga^2/k`; `128g*S^-3 <= 128g*k/(512ga^2)` |
| LB-01 | `z>0` | `2z - ((6/256)*(5z/4)+3z) < 0` | `= -z - 30z/1024 < 0` |
| LB-02 | `sigma>0, L>sigma/2` | `sigma-L < sigma/2` | subtract `L`: `sigma-L < sigma-sigma/2` |
| LB-03 | `V>0, cT>2V` | `cT-2V > 0` | subtract `2V` from both sides |

## Dropped pieces, and why each is ineligible

Each row is excluded from the eligible list. The reason names the task's ineligibility category.

| id | piece | category | why ineligible |
|---|---|---|---|
| D-01 | energy identity `n eps = E - K_out - U_far`, `E <= -W`, and Jacobi decomposition of energy | unproved read-only join / cited source | textbook conservation and Jacobi split; the `.chem.py` takes `E_pair=E-K-U` as a `given`. Only HE-02's arithmetic is kept. |
| D-02 | `r < a` for all `t` on the ascent from "`r=a` is never reached, so by continuity stays below" | external analysis | continuity/IVT argument over an interval; not a scalar implication. HE-05, HE-06 cover the algebra at a point. |
| D-03 | energy bound for all `t` "at every first time it could fail" | external analysis | first-failure continuity argument; not elementary algebra. |
| D-04 | `h_outer <= H` (Jacobi angular-momentum bound) | unproved read-only join (J2) | textbook Jacobi split, joined by reading; no program checks it. |
| D-05 | pull-range geometry: law of cosines, `t_a>=3/4`, `c_a>=15/16`, `mean(t^2)<=17/16`, Jensen, `g>=15/17`, `g<=16/9` | unproved read-only join (J1) / cited source | note-15 geometry plus convexity, joined by reading. Only HR-01..HR-04's constants and combines are kept. |
| D-06 | `h_outer^2/R^3 <= (3/8)/R^2` from `h<=H` and `S>=8H^2/3` | unproved read-only join / external | inherits D-04 and a nonlinear division not in the companion program; supplied to HR-03 as an antecedent. |
| D-07 | HD radial integral `int_0^t ds/R^2 <= 2(R'(0)-R'(t)) <= 4/sqrt(S)` and `R'(0)<=2/sqrt(S)` | A06 (definite integral/FTC) | needs an integral term former and exact `sqrt`; chemlean has neither. |
| D-08 | HD direction drift `|Y_perp'|/R <= h_outer/R^2`, `int h_outer ds/R^2 <= 4H/sqrt(S)`, end offset `a/S` | A06 + A15 + join | integral of an angle rate (trig) plus geometric offset; only HD-01/HD-02 arithmetic kept. |
| D-09 | SL0 torque derivation `ds/dt=n|q x q''_tidal|`, `|q''_tidal| <= 2r/(R-a)^3` | external analysis / join | difference of `-Gm_k X/|X|^3`, norm `2/|X|^3`; no scalar term former. |
| D-10 | SL0 scaled variables `R=Sx`, `d tau = dt/S^(3/2)`, `Q=nGm_k a^2/S^(3/2)`, `d tau<=sqrt(x) dx` | external analysis + A15 | ODE rescaling and a `sqrt` differential; SL-01 keeps only the scalar torque bound. |
| D-11 | `int_1^inf (128/27) x^-3 sqrt(x) dx = 256/81` | A06 + A15 | integral of a power with `sqrt`; the exact value is kept as SL-02, not the integration. |
| D-12 | SL0 scope: hypothesis `R'^2>=1/R` fails at turns and on the critical tail | applicability note | not a mathematical step; recorded so SL0 is not mistaken for the general bound. |
| D-13 | r13 connectedness: `T,F` open disjoint, `0 in T`, `3/sqrt(S) in F`, `I` connected, so `T union F != I` | external analysis | topology/connectedness of an interval; textbook, not elementary algebra. |
| D-14 | r13 `T` open by continuous dependence; `F` open | external analysis / cited source | Picard-Lindelof continuous dependence; R13-01/02/03 keep only the endpoint arithmetic. |
| D-15 | r13 slow endpoint actually turns (`R'<0` for small `t`) | external analysis | Taylor/continuity from `R'(0)=0`, `R''(0)<0`; R13-01 keeps the sign only. |
| D-16 | r13 fast set never turns by integrating `d/dt(R'^2-4/R)>=0` | A06 | integration of a derivative; R13-03 keeps the sign of the derivative. |
| D-17 | r13 `R -> infinity` contradiction from `R''<=-1/(2L^2)` | external analysis | integration/ODE argument; not a scalar step. |
| D-18 | r13 limiting relative speed zero: `R'^2<=4/R -> 0`, transverse `<=H/R -> 0` | external analysis | limits as `R -> infinity`. |
| D-19 | r13 collision-freeness of the whole connectedness family via HS | cited source (note 15) | the `(28/3)Q` turning-excursion bound is a hand proof under review; its arithmetic is SL-04/SL-05. |
| D-20 | r13 inner state stays in a fixed compact nonradial elliptic family | cited source / join | note 16 section 2; not derived here. |
| D-21 | r13 `R'^2>=1/R` on the middle shot from `d/dt(R'^2-1/R)<=0` and boundedness | A06 + external | integration plus contradiction with `R -> infinity`; R13-05/R13-06 keep the algebraic pieces. |
| D-22 | r12 force-difference MVT, `Dg(X)=(3ll^T-I)/|X|^3`, `||Dg||=2/|X|^3`, MVT remainder `eps<=(6/256) sum w_a A_a |dX_a|` | cited source | mean value theorem and matrix calculus; textbook, not a scalar implication. |
| D-23 | r12 Jacobi reduction `Y''=-sum w_a (Y-xi_a)/|Y-xi_a|^3` | unproved read-only join | textbook Jacobi force split; joined by reading. |
| D-24 | r12 HT transport `D<=z/1000` (and sharp `D<=17z/1536`) | cited source (note 16 s.3) | hand proof under review; only its scalar consequence R12-03/R12-04 is kept. |
| D-25 | r12 integrating `z''>=0` gives `w>=w0`; `|p'|<=(w-w0)/5` from `|p'|'<=z''/5` | A06 | integration of a differential inequality. |
| D-26 | r12 decomposition `(3ee^T-I)dY = 2ze-p` and estimator (C) | linear algebra not expressible | vector/matrix identity; chemlean has no vector term former, and it is not a scalar obligation. |
| D-27 | r12 continuity extends condition (2) to the whole common unresolved prefix | external analysis | continuity of the flow on an interval. |
| D-28 | r14 HU tidal window: `r<=a`, tidal acceleration `<=kappa/(4a^2)`, spin change `<=sigma` over `T`; definitions of `V,sigma,T` | cited source (note 16 s.6) | hand proof under review; R14-01..R14-04 keep the scalar chain it feeds. |
| D-29 | r14 tidal expansion `r''<=kappa/(4r^2)-kappa/r^2+kappa/(4a^2)` and its integration to `r'(T)` | external analysis / join | tidal force expansion and integration; R14-02/R14-03 keep the algebra. |
| D-30 | S0 as a computable function of `(masses,G,eps0,sigma,b,d)` and as a maximum of named numbers | structural | a definition/computability statement, not an elementary implication. |
| D-31 | numerical size bounds such as `S0 > 10^780` and any float check | numerical evidence | a float or integer size estimate is a guess/evidence, not a proof step. |
| D-32 | wave-integral composition | wave-integral composition | **no piece of P1 uses it**; nothing is dropped under this heading. |
| D-33 | "HE, HR, HD do not imply HS, HT, HU" independence claim | external/meta argument | a meta-statement about what is provable, not a scalar implication; LB-01..LB-03 check only the three numeric obstructions. |
| D-34 | `H16(f)` existence/uniqueness/continuity of `v*` | unproved read-only join (J4) | unused by r11 to r14; belongs to the P2 interface. |

## Status

* **Eligible obligations: 44.** They are exact rational implications already in the shape the
  companion program checks, or trivial substitutions. They prove no dynamical statement on
  their own; they are the arithmetic skeleton of r11 to r14 and of the S0 conditions.
* **Dropped: 33 recorded pieces** (D-32 empty by construction). They carry the analysis:
  conservation, the angular-momentum bound, the pull-range geometry, the direction integral, the
  spin-loss torque, the connectedness argument, the transport and tidal estimates, and the
  matrix/MVT remainder.
* **r11** is split: its energy half is elementary once D-01 and D-02 are granted; its spin half
  needs HS (D-19) and only SL-04/SL-05/SL-06 are eligible.
* **r12** needs HT (D-24) and D-22/D-23/D-25/D-26/D-27; only the cone arithmetic R12-01..R12-08
  and HD-01/HD-02 are eligible.
* **r13** needs HS and all of D-13..D-21; only the endpoint/sign arithmetic R13-01..R13-06 and
  SL-05 are eligible.
* **r14** needs HU (D-28) and D-29; only R14-01..R14-04 are eligible.
* **P1 remains blocked.** No eligible obligation closes any of r11 to r14 on its own; the
  dropped inputs are exactly the blockers B3 to B6 of [b6-focus-p-p1.md](b6-focus-p-p1.md)
  section 7. `strict_closed = false`; this ledger claims no closure.
