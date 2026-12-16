# m1-extract-b4-r-return-boundary-families: mechanical micro-ledger

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`b4-r-return-boundary-families` under parent `R` in [`LEAF_B.md`](../LEAF_B.md) (R row, line
109). It is read-only: no existing leaf, program or ledger is edited, and no proof program is
written. It extracts only elementary obligations that current totum can check as exact
algebra, order, substitution or quotient/remainder steps. Nothing here closes the child, R or
B, and no row is a self-declared strict closure.

## Sources, and read status

- Read in full for this ledger: `LEAF_B.md` R row and B table; the child note
  [`b4-r-return-boundary-families.md`](b4-r-return-boundary-families.md) and its
  [`.totum.py`](b4-r-return-boundary-families.totum.py) (245 lines, 12 theorems, 2 named sorries);
  [`m1-extract-r.md`](m1-extract-r.md) (the directly linked parent ledger, for the R vocabulary).
- Read only to pin exact definitions and constants, not as proof: the heads of `c1-b6`
  (isosceles reduction and J1-J5) and the headers of `c1-a2`, `c1-a3`, `c1-a4` as the child
  reports them.
- Quoted, not read: Chazy, GMPS, Alekseev, Moeckel, Chenciner-Montgomery, KAM/Herman. Nothing
  here rests on them; the child marks the same.
- No float run, grid, CSV or decimal is used. All numbers below are exact rationals.

## The exact remaining claim of child `b4-r-return-boundary-families`

`LEAF_B.md` R: *exclude a last outward leg with no return, or prove a global radius bound*. The
child isolates the two **boundary families** the earlier leaves could not decide, and asks to
classify each as far as it goes:

> **`T_d`** (tangency class): bounded global orbits with `mu(x) = d`, `d` the hit distance.
> Decide the scaling classification (Lemma 1), the empty-interior / no-open-certificate fact
> (Corollary 1), the rational-ray alternative (Lemma 2), exclusion inside any floored family,
> in particular the isosceles family (Lemma 3), and `T_d ∩ M1`.
> **`U`** (isosceles undecided set): decide whether `U` has interior, whether it holds a
> rational start, and on it produce a radius bound or an exact unbounded witness; keep the
> floor-augmented margin UM distinct from the turn margin UM'.

The child's own status line is **reduced, not closed**: it *proves* Lemmas 1-3 and Corollary 1,
and *reduces* `T_d ∩ M1`, `int U`, and rational membership of `U` to precise open statements.
So the mechanical part of the claim is the exact algebra/order core of Lemmas 1-3 and
Corollary 1, of the isosceles floor constants, of the escape-energy sign identity, of the
rational-circle and Lagrange-triangle algebra, and of the UM/UM' boolean separation. Every
dynamical, topological, cited or open piece is excluded in DROPPED.

Eligibility rule: a piece is eligible only if it is one self-contained implication whose
antecedents are explicit scalar or geometric hypotheses and whose single step is finite
algebra, order, substitution, or quotient/remainder, with no cited source, no read-only join,
no external analysis, no `A06`/`A15`/wave-integral composition and no numerical evidence. A
desired conclusion is never assumed as a hypothesis; `inf` enters only through its
greatest-lower-bound definition, and `sqrt` never appears except as a rational `g` with
`g^2 = rho^2 + zeta^2` and `g > 0` given.

## Ledger: case coverage

| case of the child's claim | covered by | status |
| --- | --- | --- |
| T_d, Lemma 1(i) flow scaling, algebraic core | B4R-01 | eligible algebra; the flow law is D1 |
| T_d, Lemma 1(ii) gap scaling, finite core | B4R-02 | eligible order/min; the orbit inf is D2 |
| T_d, Lemma 1(iv) ray meets `{mu=d}` once | B4R-03, B4R-04 | eligible order/quotient; assembled via D2 |
| T_d, below/above the floor (HIT vs `B_strict`) | B4R-05, B4R-24 | eligible order |
| T_d, Corollary 1 empty interior / no open test | none | D4 (topology + J-scale + continuity) |
| T_d, Lemma 2 rational scale | B4R-06, B4R-07, B4R-08 | eligible algebra/order; neighbourhood claim D5 |
| T_d, rational membership itself | none | D6 (open arithmetic-equality question) |
| T_d, Lemma 3 floored-family exclusion | B4R-09 | eligible order/g.l.b. |
| T_d, isosceles floor closed form | B4R-10, B4R-11, B4R-12 | eligible algebra/order; the floor fact D7 |
| T_d, isosceles constants (J2 algebra) | B4R-13, B4R-14 | eligible algebra; the reduction D27 |
| T_d, pair threshold `E*` algebra | B4R-15, B4R-16 | eligible algebra/order; physical reading D28 |
| T_d ∩ M1, Reduction 5.1 and both cases | none | D8, D9 (open dynamics / reading of M1) |
| Section 6 named inputs `turn_sandwich`, `far_body_facts` | none | D10, D11 (named theorems, textbook sorries) |
| Section 7 strict floor fails on T_d | B4R-24, B4R-26 | eligible order |
| Section 7 UM vs UM' separation (boolean) | B4R-25, B4R-27 | eligible finite truth table / min |
| Section 7 `(b)`, `(c)` hold for T_d; set classification | none | D12, D13 (turn sandwich, limsup cases) |
| U closed / non-empty | none | D14, D15 (openness joins, hand topology) |
| U interior identity and density question | none | D16 (closure topology; density open) |
| U escape-energy sign identity | B4R-17, B4R-18 | eligible algebra/order; the derivative D17 |
| U escape subcases and coverage of `X` | none | D18 (open, J-iso, comparison) |
| U radius bound or unbounded witness | none | D19 (open dynamics, quoted type-O) |
| U rational start | B4R-19, B4R-23 | eligible arithmetic only; membership open, D20 |
| Lagrange triangle algebra | B4R-20, B4R-21, B4R-22 | eligible vector algebra; the orbit D26 |
| Routing, H interface, R/M0 use | none | D21, D22 (read joins, `m0-confinement-bound`) |
| Joins J-scale, J-iso, J-sand, J-far, J-kepler, J-mo | none | D23 |
| Any `A06` / `A15` / wave-integral route | none | D24 |
| Quoted sources, floats, unevaluated tables | none | D25 |

No case of the child is omitted: each case is either matched to eligible rows or entered in
DROPPED with its exact reason.

## Eligible obligations

Every row is one step. `Q` denotes a rational; `a(q)` is the 1-D Newton acceleration
`a_i = sum_{j != i} G m_j (q_j - q_i)/|q_j - q_i|^3`.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| B4R-01 | `G>0`; `m_1,m_2,m_3` rational `>0`; `q` rational 3-vector with all gaps nonzero; `lam>0` rational; `a` as above | `a(lam q) = lam^(-2) a(q)` (componentwise) | substitute: `(lam r)/abs(lam r)^3 = lam r/(lam^3 abs(r)^3) = lam^(-2) r/abs(r)^3`; finite rational algebra |
| B4R-02 | rational `g_1,...,g_n>0`; `lam>0` rational; `d = min_i g_i` | `min_i (lam g_i) = lam d` | multiplication by `lam>0` preserves order; the finite minimum is carried to the scaled minimum |
| B4R-03 | rational `d>0`; `0<lam_1<lam_2` | `lam_1 d < lam_2 d` | multiply the strict inequality `lam_1<lam_2` by `d>0` |
| B4R-04 | rational `d>0`, `lam>0`; `lam d = d` | `lam = 1` | divide the equality by `d>0` |
| B4R-05 | rational `d>0`, `lam>0` | `lam<1` gives `lam d<d`; `lam>1` gives `lam d>d` | multiply each comparison with `1` by `d>0` |
| B4R-06 | rational `mu!=0`; rational vectors `q,v`; `lam = mu^2` | `mu^2 q` and `v/mu` are rational vectors, and `(v/mu) mu = v` | `Q` is closed under multiplication; a nonzero rational's reciprocal is rational; `(v/mu)mu = v` by cancellation |
| B4R-07 | rational `mu>0`, `d>0` | `mu<1` iff `mu^2 d<d`; `mu>1` iff `mu^2 d>d` | `mu^2 d - d = d(mu-1)(mu+1)`; sign set by `mu-1` since `d>0` and `mu+1>0` |
| B4R-08 | rational `mu>0`; `mu^2 = 1` | `mu = 1` | `(mu-1)(mu+1)=0` and `mu+1>0`, so `mu-1=0` |
| B4R-09 | real set of gaps `G`; `gF` with `g >= gF` for all `g in G`; `d = inf G` | `d >= gF` (so `d<gF` and `d=inf G` cannot both hold) | `gF` is a lower bound, `d` is the greatest lower bound, so every lower bound is `<= d` |
| B4R-10 | rational `L,m,M,g>0`; `A = L^2/(4m)`; `B = g m (m/2 + 2M)`; `B>0` | `A/B = L^2/(g m^2 (2m+8M))` | clear denominators: `4m * g m (m/2+2M) = 4 g m^2 (m/2+2M) = g m^2 (2m+8M)`; simplify |
| B4R-11 | rational `A>0`, `B>0`; `A/B>0` | `min(2A/B, A/B) = A/B` | `2A/B > A/B` since `A/B>0`; the minimum of two ordered reals is the smaller |
| B4R-12 | rational `d,L,m,M,g>0`; `D = g m^2 (2m+8M) > 0`; `N = L^2` | `d < N/D` iff `d D < N` | multiply both sides by `D>0` |
| B4R-13 | rational `g,m,M>0`; `S = 2m+M` | `g S = 2 g m + g M` and `2mM/S = 2mM/(2m+M)` | substitute `S` and distribute; substitute in the quotient |
| B4R-14 | rational `rho=3`, `zeta=4`, `g=5` | pair gap `2rho = 6`; `rho^2+zeta^2 = 25`; `g^2 = rho^2+zeta^2` | arithmetic: `6=2*3`, `9+16=25=5^2` |
| B4R-15 | rational `L,m,g>0`; `rho>0`; `rho* = L^2/(g m^3)`; `E* = -g^2 m^5/(4L^2)`; `Vp(rho) = L^2/(4m rho^2) - g m^2/(2rho)` | `Vp(rho) - E* = (L^2/(4m))(1/rho - 1/rho*)^2` | expand the right square and substitute `1/rho* = g m^3/L^2`; the cross term is `-g m^2/(2rho)`, the last is `+g^2 m^5/(4L^2)` |
| B4R-16 | as B4R-15; `rho>0` | `Vp(rho*) = E*`; if `rho != rho*` then `Vp(rho) > E*` | B4R-15: the square is `0` iff `rho = rho*`, else `>0`; multiply by `L^2/(4m)>0` |
| B4R-17 | rational `rho,zeta,g`; `g>0`, `zeta>0`; `g^2 = rho^2+zeta^2` | `g^3 - zeta^3 = rho^2 (g^2 + g zeta + zeta^2)/(g+zeta)` | `g^3-zeta^3 = (g-zeta)(g^2+g zeta+zeta^2)` and `g-zeta = (g^2-zeta^2)/(g+zeta) = rho^2/(g+zeta)` |
| B4R-18 | as B4R-17 and `rho>0` | `g^3 - zeta^3 > 0` | in B4R-17 the numerator is `rho^2(g^2+g zeta+zeta^2)>0` and the denominator `g+zeta>0` |
| B4R-19 | rational `c=3/5`, `s=4/5` | `c^2 + s^2 = 1` | arithmetic: `9/25 + 16/25 = 25/25 = 1` |
| B4R-20 | `q_i = P_i - c`, `P_1=(1,0,0)`, `P_2=(0,1,0)`, `P_3=(0,0,1)`, `c=(1/3,1/3,1/3)` | all pairwise squared gaps `abs(q_i-q_j)^2 = 2` for `i!=j` | compute `q_1-q_2 = (1,-1,0)`, etc.; each norm square is `1+1=2` |
| B4R-21 | `q_i` as B4R-20 | for each `i`, `sum_{j!=i} (q_j - q_i) = -3 q_i` | sum the two vectors; `q_1+q_2+q_3 = 0` by the centroid subtraction, so the sum is `-3q_i` |
| B4R-22 | `q_i` as B4R-20; `abs(q_1)^2 = 2/3` | `abs(q_i-q_j)^2 = 3 abs(q_1)^2 = 2` | expand `abs(q_i-q_j)^2 = abs(q_i)^2+abs(q_j)^2-2 q_i.q_j` using `q_1+q_2+q_3=0`; then `3*(2/3)=2` |
| B4R-23 | rational `c,s,th'`; `v = th'(-s,c)` | `v` is rational and `v.(c,s) = 0` | componentwise multiplication; `th'(-s c + c s) = 0` |
| B4R-24 | rational `d>0`, `eps>0`; `d = inf G` | not `(d >= d+eps)` | `d < d+eps`; the comparison to `d+eps` fails |
| B4R-25 | propositions `a,b,c`; `UM = a and b and c`; `UM' = b and c`; `a` false, `b` true, `c` true | `UM` false and `UM'` true | four-row truth table over `(a,b,c)` with the stated values |
| B4R-26 | for all `t`: `g(t) - d >= eps_0 > 0` | for all `t`: `g(t) >= d + eps_0` (a strict floor with margin `eps_0`) | add `d` to the inequality at each `t` |
| B4R-27 | rational `eps_1>0`, `eps_2>0`; `eps = min(eps_1,eps_2)` | `0 < eps <= eps_1` and `eps <= eps_2` | the minimum of two positives is positive and is one of them, so it is `<=` each |

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D1 | Lemma 1(i): the flow scaling law `Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2)t)(x)` | chain rule plus uniqueness of ODE solutions (J-scale), named `sorry` in the child; external analysis and an unproved read-only join. Only its algebraic core is B4R-01 |
| D2 | Lemma 1(ii): `mu(s_lam x) = lam mu(x)` for the orbit | rests on D1 and on scaling the infimum of a continuum of gap values; unproved read-only join. Only the finite-list core is B4R-02 |
| D3 | Lemma 1(iii): `s_lam x` global and bounded exactly when `x` is | immediate from D1/D2 over the flow; no finite step |
| D4 | Corollary 1: `int T_d = empty` and no open certificate for HIT/NOHIT/B_strict/T_d | point-set topology, J-scale and continuity in `lam`; external analysis, not finite algebra |
| D5 | Lemma 2's "every neighbourhood contains" the scaled starts | continuity of `mu` at `lam=1`; external real analysis. Only the rational-algebra and order cores are B4R-06, B4R-07 |
| D6 | Whether `T_d` contains a rational start (rational membership) | open arithmetic-equality / `Sigma`-like question, the child's own open item; the Lagrange example needs `sqrt(3)`. Not decided, no obligation |
| D7 | The isosceles all-time floor `rho >= A/B` itself | rests on J-iso: the Routh reduction, all-time existence and invariance (`c1-b6` J1, J2), unproved read-only joins. Only the closed-form arithmetic is B4R-10 to B4R-12 |
| D8 | Reduction 5.1 and both cases of `T_d ∩ M1` | uses `c1-a3` Theorem 3 (omega-limit compact, meets `{g=d}`) and the open existence question; external dynamics. Open |
| D9 | The reading that M1 is vacuous when `Smax <= S1` and the strict-pair requirement | definitional/stuctural reading of M1, a read-only join; not an algebra step |
| D10 | `turn_sandwich_of_c2_m1_a1` (the `275/686` sandwich) | named theorem resting on three textbook `sorry`s (symmetric norm, Taylor remainder, vector MVT); cited/unproved. Discharged only by reference, not here |
| D11 | `far_body_facts_of_g9` (`R'' <= -K/(2R^2)`, spin bound, `R' >= 0` eventually) | named theorem resting on two textbook `sorry`s; unproved read-only join; also needs the far-body ODE |
| D12 | Section 7 `(b)` and `(c)` for `x in T_d`, with `eps = (275/686)B/Smax` | needs D10 (turn sandwich) plus `Smax = sup_t S < infinity`; external dynamics |
| D13 | Section 7 set classification "UM fails exactly on `O ∪ P ∪ T_d`", `UM'` on `O ∪ P` | limsup/liminf case analysis of `S` and the dynamical meaning of `O`, `P`; structural join, not algebra |
| D14 | `U` is closed (`A` and `X` open) | `A`, `X` openness read from `c1-b6` sections 4-5 (J3, J4); unproved read-only join |
| D15 | `U` is non-empty (`∂X ∩ N' != empty`, `N'` connected) | hand topological argument, `c1-b6` J3, not re-audited; external |
| D16 | `int U = N' \ cl(A ∪ X)` and the density equivalence `int U != empty` iff `A ∪ X` not dense | point-set topology via closure; and density itself is open. External analysis / open |
| D17 | `e(t) = zeta'^2/2 - kappa/zeta` is non-decreasing (`e' >= 0`) | the derivative computation is calculus; only the algebraic sign identity is B4R-17, B4R-18 |
| D18 | The parabolic (`e -> 0+`) and hyperbolic (`e -> e_inf>0`) escape subcases; "`X` covers every escaping start" | needs global existence and a comparison argument (J-iso); the coverage is open |
| D19 | A radius bound or an exact unbounded witness on `U` | open dynamical question; type-`O` existence is quoted (J5, unread), zero-speed escape is a correction not a proof |
| D20 | A rational start in `U` | a Diophantine condition on `∂X`, open; no rational point of `U` exhibited. Only the rational-circle and rational-velocity arithmetic is B4R-19, B4R-23 |
| D21 | Section 9 H interface: whole isosceles family in the polar band `Z_delta` | read-only join to `c1-b6` section 6 and `c2-m1-c2` section 6 (cone argument, not re-audited); H not used |
| D22 | Section 9 use for R and M0: `(b) => not P` via far-body facts; global bound via `m0-confinement-bound` | rests on D11 and on M0's `R <= S1` from `t0` on, which the child does not establish; cited/unproved |
| D23 | The joins J-scale, J-iso, J-sand, J-far, J-kepler, J-mo of the child | explicitly unproved read-only joins (or textbook `sorry`s); ineligible by the rule |
| D24 | Any route through `A06` (FTC2), `A15` (symbolic trigonometry), or wave-integral composition | excluded by the round rule; the child's eligible rows use squares, squares of rationals and order only |
| D25 | Quoted sources (Chazy, GMPS, Alekseev, Moeckel, Chenciner-Montgomery, KAM/Herman), floats, grids, sample tables | quoted-not-read sources and numerical evidence decide nothing; nothing here rests on them |
| D26 | "Elliptic Lagrange orbits are exact points of `T_d`" | existence and periodicity of the Lagrange orbit is J-kepler (textbook `sorry`) and `c1-a4` section 5; only the triangle algebra is B4R-20 to B4R-22 |
| D27 | The isosceles reduction identification `kappa = g S`, `mu = 2mM/S`, third gap `= sqrt(rho^2+zeta^2)` as a physical reduction | J-iso read-only join; only the substituted constants are B4R-13, B4R-14 |
| D28 | `E*` as the physical pair-energy threshold and `rho*` as the physical turning radius | interpretation resting on the reduction and cited dynamics; only the square-completion and its minimum are B4R-15, B4R-16 |

## Boundary

This ledger is a mechanical decomposition, not a proof of the child, R or B. It does not decide
`T_d ∩ M1`, `int U`, or rational membership in either family; those are the child's open
reductions and remain open. It does not discharge the two named inputs; those are D10 and D11.
Every eligible row is a single exact implication checked by finite algebra, order, substitution
or quotient; every piece that needs a cited source, an unproved read-only join, external
analysis, `A06`/`A15`/wave-integral composition, or numerical evidence is named in DROPPED.
`--sorries` on `general_theorem.totum.py` is unchanged; **no strict closure** is asserted.
