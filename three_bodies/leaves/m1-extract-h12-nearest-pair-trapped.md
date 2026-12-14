# m1-extract-h12-nearest-pair-trapped: mechanical micro-ledger for child h12 under parent H1

Date: 2026-12-14. Read-only extraction. This file writes no proof program, edits no existing
file, and closes no node. It splits the exact remaining claim of child `h12-nearest-pair-trapped`
under parent **H1** (`H-README.md`: "Trap the nearest pair, find a compact band") into elementary
obligations with one proof step each, and it names every piece that is not eligible and why.
It claims no strict closure. `strict_closed = false`.

## Sources read

- [`h12-nearest-pair-trapped.md`](h12-nearest-pair-trapped.md) and
  [`h12-nearest-pair-trapped.chem.py`](h12-nearest-pair-trapped.chem.py), the whole child.
- [`m1-micro-inventory.md`](m1-micro-inventory.md) row 215: `h12-nearest-pair-trapped`, "H1 leaf;
  non-strict", and the H1 section with its nine children.
- [`H-README.md`](H-README.md) section H1 and the verdict table: H1 "not closed"; h12
  "proved-conditional", "One `sorry`: inner energy lower bound `eps >= -1/2 - C p^2`. Needs note
  89 (3), only quoted."
- chemlean's `docs/specs/language.md` and `src/chemlean/prover.py`, only to decide which steps the
  current prover can show. Each row below was probed with `uv run chemlean` on a scratch file
  outside the repository; no proof program was written for this leaf.

**Not read, and not used as the source of any row:** notes 89, 95, 101, 183, 184; any paper. The
child itself marks note 89 as quoted only, and rests part (b) on it. Everything from those notes
appears only in DROPPED.

## The exact remaining claim of h12

With masses fixed and positive, `p = rho sqrt(K)/|L|`, `E` the total energy over `G m1 m2/d`,
`L = s + rho h`, `eps = E - rho B + Psi`, gaps `d_ij`, `r = |q| = d12`, `R = |Y|`, `Psi` the tide,
and a safe prefix `[0,T]` (all gaps at least one) with `T >= tau1`:

> There are constants `C1, c1, C, p0` such that for `0 < p < p0` and every `t` in `[0,T]`:
> **(i)** exactly one gap is at most `C1`, it is `d12`, and the other two are at least
> `c1/p - C1 > 3 C1`;
> **(ii)** `r <= C1`, `|s| <= C`, `|h| = sqrt(K)/p + O(1)`, `R >= c1/p - 2 C1`,
> `|Psi| <= C p^2`, `rho B >= -C p^2`, `eps <= -1/2 + C p^2`, hence `I = sqrt(a) <= 1 + C p^2`;
> **(b)** `eps >= -1/2 - C p^2`, hence `rho B <= C p^2` and `I = 1 + O(p^2)` downward.

The child proves (i) and the upper half of (ii); (b) is the named sorry
`inner_energy_floor_from_the_safe_prefix`. The ledger below covers (i) and (ii) as scalar
implications, covers the algebra that consumes (b), and drops the continuity, the Jacobi joins,
the tide/outer/kinetic identifications, and the note-89 floor.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder, with no `A06`, no `A15`, no wave-integral composition, no cited source, no
unproved read-only join, no external analysis, and no numerical evidence. A desired conclusion is
never written as a hypothesis. A scalar antecedent that a dropped join would supply is admitted
only as the exact antecedent of the elementary implication ("COND"); it is not asserted proved.
Constants named `C_s` are explicit; `C` in the conclusions is the maximum of the finitely many
`C_s`, and the finite-max repackaging is row H12-54.

## Notation

`m12, m13, m23 > 0`, `M = max(m12,m13,m23)`, `C1 = 12 M`; `CL, V0 > 0` the angular-momentum and
speed constants; `c1 = rho sqrt(K)/(CL V0)`; `p, p0 > 0`, `X = c1/p`; `eta >= 0`. `E, T, U` total
energies; `eps` inner energy, `B` outer energy, `Psi` tide, `s` spin, `h` outer angular momentum,
`hm = rho |h|`, `Lm = |L|`, `R = |Y|`, `a` inner semimajor, `I = sqrt(a)`. Bounds used with the
common constant: `C_S = 2 C1 V0`, `C_Psi = 8 lam (al+be) C1/c1^2`, `C_B = 2 rho K`,
`C_eps = eta + 2 C`.

## Eligible ledger (H12-01 to H12-54, dependency order)

All rows are self-contained implications over the reals. "shown" means the current prover shows
the row on a scratch probe; rows with a product or a root may need `example=[...]` to name a case,
which changes no hypothesis and no conclusion.

| id | exact hypotheses | exact conclusion | one proof step | supplies |
|---|---|---|---|---|
| H12-01 | `m12>0, m13>0, m23>0, M=max(m12,m13,m23), C1=12*M` | `C1>0` | a maximum of positives is positive; multiply by 12 | constant C1 |
| H12-02 | `rho>0, K>0, CL>0, V0>0, c1=rho*sqrt(K)/(CL*V0)` | `c1>0` | quotient of positive factors | constant c1 |
| H12-03 | `c1>0, C1>0, p0>0, p0 < c1/(4*C1)` | `c1/p0 > 4*C1` | divide by `p0>0`; `4*C1>0` | choice of p0 |
| H12-04 | `eta>=0, C>=0, p>0, p<p0, (eta+2*C)*p0^2 <= 1/4` | `0 <= eta*p^2 <= 1/4` and `0 <= (eta+2*C)*p^2 <= 1/4` | squares increase on positives; `0<=eta<=eta+2C` | small-p window |
| H12-05 | `E+1/2 <= eta*p^2, eta*p^2 <= 1/4` | `E <= -1/4` | add `-1/2`; transitivity of order | (i) energy floor |
| H12-06 | `mu>0, d>=1` | `mu/d <= mu` | divide a positive by `d>=1` | speed bound |
| H12-07 | `U=-(a+b+c), a<=A, b<=B, c<=C` | `U >= -(A+B+C)` | negate the three termwise bounds and add | potential floor |
| H12-08 | `E=T+U, U>=-kappa, E<=-1/4` | `T <= kappa-1/4` | `T=E-U`; substitute the two bounds | speed bound |
| H12-09 | `m>0, T>=m*v^2/2, T<=B` | `v^2 <= 2*B/m` | multiply by `2/m>0` | speed bound |
| H12-10 | `v>=0, V0>=0, v^2<=V0^2` | `v <= V0` | ordered squares on nonnegative reals | speed bound |
| H12-11 | `CL>0, V0>0` | `CL*V0>0` | product of positives | diameter step |
| H12-12 | `p>0, K>0, rho>0, C=CL*V0, c1=rho*sqrt(K)/(C*p), Lm*p=rho*sqrt(K), Lm<=C*D` | `D >= c1` | divide `Lm<=C*D` by `C*p>0`, substitute | diameter floor |
| H12-13 | `U=-(a+b+c), U<=-1/4` | `a+b+c >= 1/4` | multiply by `-1`, reverse the inequality | small gap |
| H12-14 | `w1<1/12, w2<1/12, w3<1/12` | `w1+w2+w3 < 1/4` | add the three strict bounds (existing theorem) | small gap |
| H12-15 | `mu>0, d>0, mu/d >= 1/12` | `d <= 12*mu` | multiply by `12*d>0` | small gap |
| H12-16 | `mu<=M, M>0, C1=12*M` | `12*mu <= C1` | multiply by 12; substitute `C1` | small gap |
| H12-17 | `dmin<=dk, dk<=C1` | `dmin <= C1` | transitivity of `<=` | smallest gap |
| H12-18 | `d3<=d1+d2, d1<=C1, d3>=X` | `d2 >= X-C1` | `d2>=d3-d1>=X-C1` (existing theorem) | large gaps |
| H12-19 | `X=c1/p, p>0, p<p0, p0>0, c1>0, c1/p0>4*C1` | `X > 4*C1` | `c1/p>c1/p0`; substitute `X` | large gaps |
| H12-20 | `d2>=X-C1, X>4*C1, C1>0` | `d2 > 3*C1` | `X-C1>4*C1-C1=3*C1` | large gaps |
| H12-21 | `d2>3*C1, d3>=d2, C1>0` | `d2>C1` and `d3>C1` | `3*C1>C1`; transitivity | no tie |
| H12-22 | `d3>=d2, d2>=X-C1` | `d3 >= X-C1` | transitivity | large gaps |
| H12-23 | `X>3*C1, C1>0` | `X-C1>C1` and `X-2*C1>C1` | subtract `C1` from both sides (existing theorem) | band separation |
| H12-24 | `X>4*C1, C1>0` | `X-C1 > 3*C1` | subtract `C1` from both sides | large gaps |
| H12-25 | `d12<=C1, d13>=X-C1, d23>=X-C1, X-C1>C1` | `d13>C1` and `d23>C1` | transitivity | no tie at a fixed time |
| H12-26 | `r=d12, d12<=C1` | `r <= C1` | substitute `r` | (ii) radius |
| H12-27 | `sabs<=r*uabs, r>=0, r<=C1, uabs>=0, uabs<=2*V0, C1>=0, V0>=0` | `sabs <= 2*C1*V0` | multiply the two upper bounds by nonnegatives | (ii) spin |
| H12-28 | `hm>=Lm-sm, hm<=Lm+sm, 0<=sm<=C` | `hm>=Lm-C` and `hm<=Lm+C` | replace `sm` by its bound (existing theorem) | (ii) outer spin |
| H12-29 | `hm=rho*h, Lm*p=rho*sqrt(K), rho>0, C>=0, hm>=Lm-C` | `h >= sqrt(K)/p - C/rho` | divide by `rho>0` and by `p` | (ii) |h| lower |
| H12-30 | `hm=rho*h, Lm*p=rho*sqrt(K), rho>0, C>=0, hm<=Lm+C` | `h <= sqrt(K)/p + C/rho` | divide by `rho>0` and by `p` | (ii) |h| upper |
| H12-31 | `d13<=R+r, d13>=X-C1, r<=C1` | `R >= X-2*C1` | `R>=d13-r>=X-C1-C1` | (ii) R floor |
| H12-32 | `R>=X-2*C1, X>=4*C1, C1>0, r<=C1` | `R >= 2*r` | `X-2*C1>=2*C1>=2*r` | tide setup |
| H12-33 | `R>=X-2*C1, X=c1/p, X>=4*C1, p>0, c1>0` | `R >= c1/(2*p)` | `X-2*C1>=X/2`; substitute `X` | tide setup |
| H12-34 | `R>=c1/(2*p), p>0, c1>0` | `R > 0` | a positive lower bound | tide setup |
| H12-35 | `r>0, R>=2*r, x>=R-r, x<=R+r` | `1/x - 1/R <= 2*r/R^2` | `(R-x)/(xR)<=r/((R-r)R)<=2r/R^2` | tide scalar |
| H12-36 | `P<=2*r/R^2, lam>0, al>0, be>0` | `lam*(al+be)*P <= 2*lam*(al+be)*r/R^2` | multiply by the positive factor | tide |
| H12-37 | `r>0, r<=C1, R>=c1/(2*p), c1>0, p>0, C1>0` | `r/R^2 <= 4*C1*p^2/c1^2` | `R^-2<=4*p^2/c1^2`; multiply by `r<=C1` | tide |
| H12-38 | `Psi<=2*lam*(al+be)*r/R^2, r/R^2<=4*C1*p^2/c1^2, lam>0, al>0, be>0, C1>=0` | `Psi <= 8*lam*(al+be)*C1*p^2/c1^2` | substitute the ratio bound; multiply | (ii) tide upper |
| H12-39 | `Psi>=-2*lam*(al+be)*r/R^2, r/R^2<=4*C1*p^2/c1^2, lam>0, al>0, be>0, C1>=0` | `Psi >= -8*lam*(al+be)*C1*p^2/c1^2` | same with the sign | (ii) tide lower |
| H12-40 | `V2>=H^2*y^2, H>0, K>0, y>0, B=V2/2-K*y` | `B >= -K^2/(2*H^2)` | complete the square (existing theorem), rewrite `B` | (ii) outer energy |
| H12-41 | `H>=sqrt(K)/p-d, sqrt(K)/p>=2*d, H>0, K>0, d>0, p>0` | `H^2 >= K/(4*p^2)` | `H>=sqrt(K)/(2p)`; square | |h| floor |
| H12-42 | `B>=-K^2/(2*H^2), H^2>=K/(4*p^2), K>0, p>0` | `B >= -2*K*p^2` | `1/H^2<=4*p^2/K`; multiply | (ii) outer energy |
| H12-43 | `B>=-2*K*p^2, rho>0` | `rho*B >= -2*rho*K*p^2` | multiply by `rho>0` | (ii) rho B floor |
| H12-44 | `eps=E-rB+Psi, E<=-1/2+x, rB>=-y, Psi<=y, y>=0` | `eps <= -1/2+x+2*y` | add the three bounds | (ii) eps upper |
| H12-45 | `eps<=-1/2+x, e=-eps` | `e >= 1/2-x` | negate both sides | (ii) a upper |
| H12-46 | `e>0, e>=1/2-x, 0<=x<=1/4, a=1/(2*e)` | `a <= 1+4*x` | reciprocal of a lower bound (existing theorem) | (ii) a upper |
| H12-47 | `a>=0, 0<=x<=1/4, a<=1+4*x, I=sqrt(a)` | `I <= 1+2*x` | `sqrt(1+4x)<=1+2x` since `4x^2>=0` | (ii) I upper |
| H12-48 | `rB=E-eps+Psi, E<=-1/2+x, eps>=-1/2-y, Psi<=y, y>=0` | `rB <= x+2*y` | add the three bounds | (b) rho B upper (COND) |
| H12-49 | `eps>=-1/2-y, e=-eps` | `e <= 1/2+y` | negate both sides | (b) a lower (COND) |
| H12-50 | `e>0, e<=1/2+y, a=1/(2*e), y>=0` | `a >= 1/(1+2*y)` | reciprocal of an upper bound | (b) a lower (COND) |
| H12-51 | `y>=0, y<=1/2` | `1/(1+2*y) >= (1-y)^2` | clear denominators; difference `y^2(3-2y)>=0` | (b) a lower (COND) |
| H12-52 | `a>=1/(1+2*y), 1/(1+2*y)>=(1-y)^2` | `a >= (1-y)^2` | transitivity | (b) a lower (COND) |
| H12-53 | `a>=0, 0<=y<=1/8, a>=(1-y)^2, I=sqrt(a)` | `I >= 1-y` | `sqrt(a)>=1-y` from the squared bound | (b) I lower (COND) |
| H12-54 | `b_s<=C_s, C_s<=C, C>=0` for each explicit `C_s` above | `b_s <= C` | transitivity; `C` is the finite maximum of the `C_s` | common constant |

H12-49 to H12-53 and H12-48 are COND rows: their antecedent `eps >= -1/2 - y` is the dropped
floor D-FLOOR. They are elementary implications, not proofs of the floor.

## Coverage of every case of the child's claim

| Case of the child's claim | Covered by | Status |
|---|---|---|
| (i) `E<=-1/4` from the energy hypothesis | H12-04, H12-05 | complete scalar chain |
| (i) `T` and all speeds bounded | H12-06..H12-10 | complete given the kinetic and potential identities (D-POT) |
| (i) diameter `D >= c1/p` | H12-11, H12-12 | complete given the angular-momentum bound (D-ANG) |
| (i) some gap at most `C1` (three-term case split) | H12-13..H12-17 | each of the three terms is one case; H12-17 passes to the smallest |
| (i) second gap at least `c1/p-C1` | H12-18 | existing theorem |
| (i) `c1/p-C1 > 3C1` and no tie at a fixed time | H12-19..H12-25 | complete |
| (i) `d13,d23 >= c1/p-C1` at a fixed time | H12-22, H12-25 | conditional on knowing which gap is smallest (D-CONT) |
| (i) "it is `d12`, at every time" | none | D-CONT: continuity plus the intermediate value theorem |
| (ii) `r <= C1` | H12-26 | complete given `d12` is the small gap (D-CONT antecedent) |
| (ii) `|s| <= C` | H12-27 | complete given `|s|<=r|u|` (D-POT) |
| (ii) `|h| = sqrt(K)/p + O(1)` | H12-28..H12-31 | both signs; `O(1)` is the explicit `C/rho` |
| (ii) `R >= c1/p-2C1` and `R>=2r` | H12-31..H12-34 | complete given `d13<=R+r` (D-TRI) |
| (ii) `|Psi| <= C p^2` | H12-35..H12-39 | complete given the tide formula and `|Y±(.)q| in [R-r,R+r]` (D-TIDE) |
| (ii) `rho B >= -C p^2` | H12-40..H12-43 | complete given `B=|V|^2/2-K/R` and `|h|<=R|V|` (D-ANG) |
| (ii) `eps <= -1/2+ C p^2` | H12-44, and H12-04 with H12-05 | complete |
| (ii) `I <= 1+C p^2` | H12-45..H12-47 | complete |
| (b) `eps >= -1/2-C p^2` | none | D-FLOOR (note 89 (3), quoted only) |
| (b) `rho B <= C p^2` given the floor | H12-48 | complete COND algebra |
| (b) `I = 1+O(p^2)` downward given the floor | H12-49..H12-53 | complete COND algebra |
| common constant `C` for all bounds | H12-54 | finite maximum; repeated for each bound |

Every clause is either an eligible row or has its non-mechanical part named in DROPPED. The
identification of the small gap with `d12` at later times, and every (ii) statement that names
`d12` or `d13`, consume D-CONT; the rows keep the algebra and mark the antecedent.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
|---|---|---|
| D-JACOBI | J1: `E = eps + rho B - Psi` and `L = s + rho h` at every time, and the definitions of `B, Psi, s, h` in the Jacobi frame | unproved read-only join; a change of coordinates and its energy identities, not a chemlean step |
| D-POT | J2: total potential `U = -sum mu_ij/d_ij`, kinetic energy `T>=0` and its decomposition, relative speed `|u|<=2V0` | unproved read-only join from mechanics; H12-06..H12-10 take the resulting scalar bounds as hypotheses |
| D-TRI | triangle inequality for lengths and vectors, and `d13<=R+r` | unproved read-only join; H12-31 takes `d13<=R+r` as an explicit antecedent |
| D-ANG | angular-momentum bound `|L| <= CL*D*V0`, the outer Lagrange bound `|h|<=R|V|`, and the reverse-triangle bounds on `rho|h|` | unproved read-only joins; H12-12, H12-28 and H12-40 take their scalar consequences as antecedents |
| D-CONT | continuity of the gaps and the intermediate value theorem, hence `d12` stays the closest pair for all `t` and no identity change | external analysis (a continuous function on an interval takes intermediate values); the child lists it as join J2, and it is the only bridge from the pointwise band to "it is `d12` at every time" |
| D-FLOOR | the named sorry `inner_energy_floor_from_the_safe_prefix`: `eps >= -1/2-C p^2` on a safe prefix of length at least `tau1` | cited source (note 89 (3), quoted by notes 95 and 101, not read) plus external analysis over a full revolution; it is exactly the remaining unproved claim, not restated as a hypothesis anywhere except as the antecedent of the COND rows H12-48..H12-53, which do not prove it |
| D-TIDE | the tide formula `Psi = lam[al/|Y+be q| + ...]` and the termwise containment `|Y±(.)q| in [R-r,R+r]` | unproved read-only join and a hand model of the third body; H12-35..H12-39 keep only the scalar difference and multiplication steps |
| D-OUTER | the outer Kepler energy `B = |V|^2/2 - K/R` and the identification of its flux terms | unproved read-only join; H12-40 takes the completed-square conclusion as an existing theorem and rewrites `B` |
| D-KIN | existence of the speed constant `V0` in the centre-of-mass frame and that every body speed is at most `V0` | follows from D-POT and a finite kinetic-energy sum; no single elementary implication produces the constant from the orbit, so it is dropped, and H12-09/H12-10 are conditional |
| D-IFF | the physical identification `a = -1/(2 eps)` and `I = sqrt(a)` as the inner semimajor axis and action | a definitional reading of the Kepler element, not derived here; H12-45..H12-53 take `a = 1/(2e)`, `I = sqrt(a)` as antecedents |
| D-NOHIT | existence of a safe prefix, and that no pair hits after `T` | the child's hypothesis J3/note 184 NOHIT; not proved here and not part of the scalar claim |
| D-BP | the initial condition `-rho B >= b0 p^2` | unused by the child, about `t=0` only; no row consumes it |
| D-ASYMP | the `O(1)`, `O(p^2)` and "small `p`" notation, and the existential choice of one `p0` satisfying several smallness conditions at once | asymptotic notation is replaced by explicit constants (`C/rho`, `(eta+2C)p^2`); the simultaneous choice is the finite minimum of finitely many positive thresholds (bookkeeping, not an implication over the orbit) |
| D-A06 | definite integrals and FTC2 | ineligible by the round rule; the child's eligible rows use no integral atom (the integral over a revolution sits in D-FLOOR) |
| D-A15 | symbolic trigonometry and `pi` | ineligible by the round rule; no trigonometric atom occurs in this child |
| D-WAVE | wave-integral composition or phase averaging | ineligible by the round rule; not used anywhere in this child |
| D-SOURCE | notes 95, 101, 183, 184 (read as prose) and note 89 (quoted, not read) | cited mathematical sources; no row rests on any of them |
| D-NUM | any float run or numerical check | the child records no float run; none is used here |
| D-STRICT | a self-declared strict closure of h12 or H1 | this extraction is non-strict and closes nothing |

## What this does and does not do

This is a mechanical decomposition of `h12-nearest-pair-trapped`, not a proof of it and not a
proof of H1. It isolates 54 eligible algebra, order, substitution and exact-rational obligations.
Parts (i) and (ii) are covered by scalar rows **conditional on** the read-only joins D-JACOBI,
D-POT, D-TRI, D-ANG, D-TIDE, D-OUTER, and on the continuity step D-CONT that fixes the small gap
as `d12` for all time. Part (b) is entirely D-FLOOR; the ledger contains only the algebra that
would consume it (H12-48..H12-53) and does not prove it. The child's one `sorry`,
`inner_energy_floor_from_the_safe_prefix`, stays open. No existing file was edited and no chemlean
program was written for this extraction. The child's own program still reports
`not finished (9 theorems; resting 2 on sorry, 8 on assumptions)`.
