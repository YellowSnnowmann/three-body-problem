# m1-extract-m1o-quadrupole-secular-classification: mechanical micro-ledger

Child **m1o-quadrupole-secular-classification** under parent **M1**. The leaf is an M1
"same binary / returning visit" building block (`m1-micro-inventory.md`, M1 table): the
quadrupole (Kozai-Lidov) secular classification of the reduced tide. Its status is
**proved-conditional** on joins J1-J7, and it first corrects the statement it was given.
This file splits the *corrected* remaining claim into elementary obligations. It proves
nothing dynamical, adds no chemlean rule, and edits no existing file.
`strict_closed = false`; no node is closed.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [`m1o-quadrupole-secular-classification.md`](m1o-quadrupole-secular-classification.md) | **read in full** |
| [`m1o-quadrupole-secular-classification.chem.py`](m1o-quadrupole-secular-classification.chem.py) | **read in full**; run: `m1o checks run` (30 theorems; 2 `sorry`, 17 on assumptions) |
| [`m1-micro-inventory.md`](m1-micro-inventory.md), M1 table | **read**; the directly linked ledger placing this leaf under M1 |
| [`m1-extract-o.md`](m1-extract-o.md) | **read** for the row/legend format only |
| Notes 100, 104, 105, 183 | **not opened here**; carried by the leaf. Note 105 (tensor `M2`, torque) is the leaf's cited source; nothing here rests on it. |
| Kozai 1962, Lidov 1962, Naoz 2016 | **not read**; recalled by the leaf, quoted only. Nothing here rests on them. |

No float run is used. Every eligible number below is exact rational or an explicit order
statement.

## Method and legend

One row is one elementary implication: a polynomial identity, one rational inequality, one
substitution, one quotient/cancel step, or one small order chain. Every row names a checked
theorem in `m1o-quadrupole-secular-classification.chem.py` where one exists, or the exact
chemlean construct. The task's hard exclusions are applied: A06 (FTC part 2), A15 (trig /
angle certificate), wave-integral composition, a cited mathematical source, an unproved
read-only join, external analysis, and numerical evidence are all kept out of the eligible
rows.

An explicit scalar or geometric premise may be a hypothesis of an eligible row **only** when
the row is a self-contained implication from that premise. Such a premise is *not* thereby
established; where the leaf takes it by reading, or from J1-J8, it is listed again in the
dropped section.

Legend: **CHECKED** = an existing theorem in the child program checks the row. **ROUTE** =
the row is elementary and chemlean's `show` / `exact` / `change` / `cancel` / order steps
can carry it, but no separate existing theorem states it. **CONDITIONAL** = eligible
arithmetic whose antecedent is a scalar/geometric premise; the implication is elementary,
the antecedent is not proved here.

## 1. The claim and its case split

The leaf replaces the request by a corrected statement (section 2 of the leaf) and proves it
conditional on J1-J7. Write `x = eta^2 = 1-e^2`, `h2 = h^2 = Theta`, `w = 1-x = e^2`,
`s = sin^2 omega`, and

    Phi = -5 + 6x - 3h2 + 15(1-x)(1 - h2/x) s,
    xD := x(Phi_s - Phi) = (1-x)(6x - 15 s (x-h2)),   Phi_s = 1 - 3h2,
    g  := 2x^2 + 5 s (h2 - x^2),   Phi_eta = 6 g / eta^3.

The corrected claim splits exhaustively:

* **(A) conserved:** `a`, `Theta`, `Phi` constant; `dTheta/dt = 0` everywhere.
* **(B) equilibria of the reduced flow:** coplanar pole `x = h2` (nondegenerate minimum);
  circular pole `x = 1` (saddle for `h2 < 3/5`, maximum for `h2 > 3/5`, degenerate at `3/5`);
  Kozai points at `s = 1`, `3x^2 = 5h2`, existing iff `h2 < 3/5`; no other critical points.
* **(C) circulation:** gap `Phi_s - Phi >= gamma > 0` gives `omega' <= -2 eps gamma h^4 < 0`,
  two period bounds, and `|omega'| <= 30 eps/|h|^3`; for `h2 > 3/5` no gap is needed.
* **(D) libration:** `Phi_s < Phi < Phi_K`, closed curve around a Kozai point, period bound.
* **(E) separatrix:** `Phi = Phi_s`, the curve `x(5s-2) = 5 h2 s`, unbounded period at the pole.
* **(F) polar plane `h = 0`:** invariant; `R3` factorisation; every non-pole orbit reaches
  `e = 1` in finite time.
* **(G) border:** outside `Z_delta = {Theta <= delta^2}` the pericentre and period bounds hold;
  `S_gamma` excluded; edge case `|h| = 1`.
* Corrections 1-5, the ring-average reading (section 3), the `M2` derivation (section 4), and
  the five remaining statements of section 8.

**Coverage map.** Every piece of the split appears in exactly one of the two lists below.

| piece of the claim | eligible rows | dropped rows |
| --- | --- | --- |
| Setup: `Phi`, `xD`, `g` identities | QSC-01, QSC-02, QSC-09 | D38, D39 |
| (A) conservation of `a`, `Theta`, `Phi` | none | D01, D12, D13 |
| (B) coplanar pole: minimum, rate, precession | QSC-18, QSC-23, QSC-27 | D05, D19 |
| (B) circular pole: Hessian signs, rates, pitchfork | QSC-03, QSC-20, QSC-21, QSC-22, QSC-26 | D05, D19 |
| (B) Kozai points: location, gap, existence | QSC-03, QSC-04, QSC-17, QSC-24, QSC-25 | D08, D18, D19 |
| (B) no other critical points | QSC-08 | D18 |
| (C) gap lower bound `g >= gamma h^4/3` | QSC-28 to QSC-36 | D02, D04, D11, D21 |
| (C) amplitude chain and `|omega'|` bounds | QSC-37, QSC-38, QSC-39, QSC-40 | D22, D23 |
| (D) libration and period bounds | QSC-16, QSC-46 | D06, D08, D21, D24, D25, D26, D27 |
| (E) separatrix curve | QSC-05, QSC-06, QSC-07 | D08, D27 |
| (F) polar plane cubic, roots, finite time | QSC-15, QSC-44, QSC-45 | D28 |
| (G) border and pericentre | QSC-41, QSC-42, QSC-43 | D29 |
| Corrections 1-5 | none | D12, D13, D14, D15, D16 |
| Section 3 ring average | none | D09 |
| Section 4 `M2` derivation | QSC-47 (four rational samples only) | D02, D10, D11 |
| Section 6 answers (i)(ii)(iii) | none | D30 |
| Section 7 rotation vector, twist, KAM | none | D31, D32, D33 |
| Section 8 remaining statements | none | D32, D33, D34, D35, D36 |
| Section 9 floats | none | D37 |
| parent edge `child => M1` | none | D40 |

## 2. Eligible obligations

### 2.1 Polynomial identities of the reduced potential

| id | exact hypotheses | exact conclusion | one proof step (route) | status |
| --- | --- | --- | --- | --- |
| QSC-01 | commuting indeterminates `x, h2, s` | `x*(x*(6x-5-3h2)+15s(1-x)(x-h2)) - x*(1-3h2) = -(1-x)(6x-15s(x-h2))`, i.e. `x(Phi-Phi_s) = -xD` | expand both sides; ring normalisation; `saddle_level_identity` | CHECKED |
| QSC-02 | `x, h2, s` indeterminate | `2x^2+5s(h2-x^2) = 2x^2(1-s) + s(5h2-3x^2)` | expand and collect in `s`; `g_splits_into_two_sides` | CHECKED |
| QSC-03 | `x, h2` indeterminate | `2x^2+5(h2-x^2) = 5h2-3x^2` | expand; `kozai_point_is_where_g_vanishes_at_s_one` | CHECKED |
| QSC-05 | `x, h2, s`; `5s(x^2-h2) = 2x^2` | `-(x^2-h2)*xD = 6 h2 x (1-x)^2` | substitute the given and QSC-01; `turning_curve_lies_in_the_lobes` | CHECKED |
| QSC-06 | `x, h2, s` indeterminate | `xD = (1-x)(-3x(5s-2)+15s h2)` | expand; `separatrix_curve` | CHECKED |
| QSC-07 | `x, h2, s`; `x(5s-2) = 5h2 s` | `xD = 0` | substitute QSC-06; `separatrix_is_on_the_curve` | CHECKED |
| QSC-08 | `x > 0`; `s = 0` | `2x^2+5*0*(h2-x^2) > 0` | the `s = 0` term vanishes; `no_equilibrium_at_s_zero` | CHECKED |
| QSC-09 | `w = 1-x`; `x, h2, s` indeterminate | `3w(x-h2)xg = x(xD)(x^2-h2) + 6x^2 w^2 h2` | expand both sides; `torque_free_rate_identity` | CHECKED |

### 2.2 Equilibrium algebra

| id | exact hypotheses | exact conclusion | one proof step (route) | status |
| --- | --- | --- | --- | --- |
| QSC-04 | `x, h2`; `3x^2 = 5h2` | `-(1-x)(6x-15(x-h2)) = 9x(1-x)^2` | substitute `5h2 = 3x^2` and expand; `kozai_point_energy_gap` | CHECKED |
| QSC-10 | `W`; `x = 1-W`; `s W = Y^2` | `x(Phi_s-Phi) = 6W(1-W) - 15Y^2(1-h2-W)` | substitute `x=1-W`, `sW=Y^2`; `pole_hessian_exact_remainder` | CHECKED |
| QSC-11 | `W`; `x=1-W`; `sW=Y^2` | `W(6(1-W)-15s(1-W-h2)) - (1-W)(6W-15(1-h2)sW) = 15 h2 W (sW)` | substitute and expand; `pole_quartic_remainder_identity` | CHECKED |
| QSC-18 | `0 < h2 < 1`; `0 <= s <= 1` | `2h2^2 + 5s(h2-h2^2) > 0` | both summands nonnegative, first strictly positive; `coplanar_pole_is_a_nondegenerate_minimum` | CHECKED |
| QSC-20 | `h2 > 3/5` (resp. `h2 < 3/5`) | `18-30h2 < 0` (resp. `18-30h2 > 0`); `-12 < 0` | multiply `h2 > 3/5` by `30`; order arithmetic; Hessian diagonal `(-12, 18-30h2)` | ROUTE |
| QSC-21 | `h2 > 3/5` | `12*(30h2-18) = 36*(10h2-6)` | expand; so `eps*sqrt(|ab|) = 6 eps sqrt(10h2-6)` | ROUTE |
| QSC-22 | `h2 < 3/5` | `12*(18-30h2) = 36*(6-10h2)` | expand; so `eps*sqrt(|ab|) = 6 eps sqrt(6-10h2)` | ROUTE |
| QSC-23 | `|h| > 0`; `a0 = 12|h|`; `b0 = 30(1-h2)/|h|` | `a0*(a0+b0) = 360 - 216h2` | substitute and expand; `a0(a0+b0) = 144h2+360(1-h2)` | ROUTE |
| QSC-24 | `x > 0`; `h2 > 0`; `h2 < 3/5`; `3x^2 = 5h2` | `x < 1` and `x > h2` | `3x^2 = 5h2 < 3` gives `x^2<1`, so `0<x<1`; `5h2 > 3h2^2` gives `3x^2 > 3h2^2`, so `x>h2` | ROUTE |
| QSC-25 | `x > 0`; `x < 1`; `3x^2 = 5h2` | `Phi_K - Phi_s = 9(1-x)^2 > 0` | QSC-04 and divide by `x>0`; `1-x>0` | ROUTE |
| QSC-26 | `h2 = 3/5`; `x > 0`; `3x^2 = 5h2` | `x = 1` | `3x^2 = 3`, so `x^2=1`, and `x>0` | ROUTE |
| QSC-27 | `x = h2`; `h > 0`; `eta = h`; `Phi_eta = 6g/eta^3`; `Phi_h = dPhi/dh` | `Phi_eta + Phi_h = 6h` | differentiate `Phi` in `eta` and in `h`, substitute `x=h2`, `eta=h`; the `s`-terms cancel | ROUTE |

### 2.3 Part (C): gap lower bound

| id | exact hypotheses | exact conclusion | one proof step (route) | status |
| --- | --- | --- | --- | --- |
| QSC-19 | `5h2 > 3`; `h2 <= x <= 1`; `h2 <= 1`; `0 <= s <= 1` | `g >= 2h2^2(1-s) + s(5h2-3)` | two order bounds on the terms of QSC-02; `no_stop_in_omega_when_theta_exceeds_three_fifths` | CHECKED |
| QSC-28 | `h2 >= 0`; `h2 <= x`; `x > 0`; `x <= 1`; `0 <= s <= 1`; `g0 > 0`; `xD >= g0 x` | `(1-x)*6x >= g0 x` | drop the nonnegative `(1-x)s(x-h2)`; `gap_forces_e_squared_large` | CHECKED |
| QSC-29 | as QSC-28 | `6x >= g0 x` | `xD <= 6x(1-x) <= 6x`; `gap_is_at_most_six` | CHECKED |
| QSC-30 | `x>0`; `g0>0`; `xD >= g0 x`; `x^2 >= h2` | `x*xD*(x^2-h2) >= 0` | `xD >= 0` and `x^2-h2 >= 0`; `gap_case_x2_at_least_h2` | CHECKED |
| QSC-31 | `x*xD*(x^2-h2) >= 0`; `w=1-x`; `P=3w(x-h2)x` | `P*g >= 6x^2 w^2 h2` | add the identity QSC-09 and the nonnegative first term; `case_a_step_one` | CHECKED |
| QSC-32 | `h2>0`; `h2<1`; `h2<x`; `x<1`; `g0>0`; `w*6x >= g0 x` | `6xw - (x-h2)g0 h2 >= 0` | `6xw >= g0 x >= g0(x-h2)`, and `h2<1`; `case_a_step_two` | CHECKED |
| QSC-33 | `b >= 0`; `w*x*h2 >= 0`; `P=3w(x-h2)x`; `b=6xw-(x-h2)g0 h2` | `6x^2 w^2 h2 - P(g0 h2^2/3) >= 0` | rewrite as `(w x h2)*b >= 0`; `product_of_nonnegatives`; `case_a_step_three` | CHECKED |
| QSC-34 | `h2>0`; `h2<=x`; `x^2<h2`; `0<=s<=1` | `g >= 2h2^2` | `s(h2-x^2) >= 0` and `x^2 >= h2^2`; `gap_case_b_lower_bound` | CHECKED |
| QSC-35 | `ua >= 0`; `ub >= 0` | `ua*ub >= 0` | product of nonnegatives; `product_of_nonnegatives` | CHECKED |
| QSC-36 | `p > 0`; `p(u-v) >= 0` | `u >= v` | divide by `p>0`; `cancel_positive_factor` | CHECKED |
| QSC-37 | `eps>0`; `g0>0`; `0<eta<=1`; `h2>0`; `g >= g0 h2^2/3`; `omega' = -6 eps g/eta^3` | `omega' <= -2 eps g0 h2^2` | `eta^3<=1`, so `-6eps g/eta^3 <= -6eps g`; `g >= g0 h2^2/3` gives `-6eps g <= -2 eps g0 h2^2` | ROUTE |
| QSC-38 | `5h2>3`; `h2<=x<=1`; `0<=s<=1` | `g >= min(2h2^2, 5h2-3)` | QSC-19 is a convex combination, hence at least the minimum; order | ROUTE |
| QSC-39 | `h2>3/5`; `h2<=x<=1`; `0<=s<=1` | `Phi <= Phi_s`, i.e. `xD >= 0` | `6x-15s(x-h2) >= 15h2-9x >= 15h2-9 > 0` since `x<=1<5h2/3`; `xD=(1-x)(...)>=0` | ROUTE |
| QSC-40 | `eps>0`; `|h|>0`; `|h| <= eta <= 1`; `g <= 5`; `omega' = -6 eps g/eta^3` | `abs(omega') <= 30 eps/|h|^3` | `6eps g <= 30 eps`; `eta^3 >= |h|^3` | ROUTE |

### 2.4 Parts (D), (E): cubic, root gap, separatrix

| id | exact hypotheses | exact conclusion | one proof step (route) | status |
| --- | --- | --- | --- | --- |
| QSC-12 | `A=x(F+5+3h2-6x)`; `B=15(1-x)(x-h2)`; `R3=(F+5+3h2-6x)(B-A)` | `R3 = 54x^3 - (3F+99h2+105)x^2 + (-F^2+9Fh2+5F+36h2^2+180h2+50)x - 15h2(F+3h2+5)` | expand `(F+5+3h2-6x)(B-A)`; `cubic_expanded` | CHECKED |
| QSC-13 | `a1 = F+5+3h2-6`; `B(1)=0` | `a1*(0-a1) = -(F-(1-3h2))^2` | substitute `Phi_s=1-3h2` and expand; `cubic_at_one_is_minus_gap_squared` | CHECKED |
| QSC-14 | `A=x(F+5+3h2-6x)`; `B=15(1-x)(x-h2)`; `A = s B` | `B^2 s(1-s) = A(B-A)` | substitute `A=sB` and expand; `x_speed_squared_is_the_cubic` | CHECKED |
| QSC-15 | `h2 = 0` | `(F+5-6x)(15(1-x)x - x(F+5-6x)) = x(F+5-6x)(10-F-9x)` | expand; `polar_plane_cubic_factors` | CHECKED |
| QSC-16 | `m>0`; `m<=1`; `p>0`; `q>0`; `54mpq = D^2` | `54(p+q)^2 >= 4D^2` | `54pq >= D^2` (since `m<=1`), then `(p-q)^2>=0`; `root_gap_from_the_pole_gap` | CHECKED |
| QSC-17 | `h2=3/20`; `x=1/2` | `2x^2+5(h2-x^2)=0`; `-(1-x)(6x-15(x-h2)) = 9x(1-x)^2`; `9(1-x)^2 = 9/4` | exact rational substitution; `kozai_point_exact_example` | CHECKED |
| QSC-46 | `D` real; `p+q >= 0`; `54(p+q)^2 >= 4D^2` | `p+q >= 2|D|/sqrt(54)` | take square roots on nonnegative sides and divide | ROUTE |
| QSC-44 | `-5 < F < 10`; `h2 = 0` | `(F+5)/6 > 0`; `(10-F)/9 > 0` | order: `F+5>0`, `10-F>0`; the three roots of QSC-15 | ROUTE |
| QSC-45 | `F = 1`; `h2 = 0` | `(F+5)/6 = 1`; `(10-F)/9 = 1` | exact substitution in QSC-15 | ROUTE |

### 2.5 Part (F), (G): polar roots, border, pericentre

| id | exact hypotheses | exact conclusion | one proof step (route) | status |
| --- | --- | --- | --- | --- |
| QSC-41 | `0 < delta < 1`; `|h| > delta`; `x >= h2`; `h2 > delta^2` | `x > delta^2` | order transitivity `x >= h2 > delta^2` | ROUTE |
| QSC-42 | `0 <= e <= 1`; `x = 1-e^2`; `x > delta^2` | `1-e > delta^2/2` | `2(1-e) >= 1-e^2 = x` (since `e<=1`); then `x/2 > delta^2/2` | ROUTE |
| QSC-43 | `eps>0`; `gamma>0`; `|h| > delta`; `omega' <= -2 eps gamma h^4` | `omega' <= -2 eps gamma delta^4` | `h^4 > delta^4` and the coefficient is negative | ROUTE |

### 2.6 Exact torque samples

| id | exact hypotheses | exact conclusion | one proof step (route) | status |
| --- | --- | --- | --- | --- |
| QSC-47 | at each rational tuple `(e2,ci,si,cw,sw)` in `{(1/4,5/13,12/13,4/5,3/5), (9/16,3/5,4/5,5/13,12/13), (1/9,8/17,15/17,7/25,24/25), (4/25,20/29,21/29,-3/5,4/5)}` | `torque_gdot(...)[0] = phi_omega_quarter(...)` and `torque_gdot(...)[1] = 0` | exact rational arithmetic at each tuple; `torque_is_phi_omega` (the four samples only, not its `sorry`) | CHECKED |

## 3. Dropped pieces, and why each is ineligible

Each row is one excluded piece of the child's claim. The reason names the exclusion. A piece
may carry more than one.

| id | dropped piece | reason it is ineligible |
| --- | --- | --- |
| D01 | J1: Kepler averaging of the tide and Hamilton's equations in Delaunay variables, `eta' = eps Phi_omega`, `omega' = -eps Phi_eta`, `h' = a' = 0`, node rate `Omega'` | cited textbook source (Kozai/Lidov, recalled not read) and an unproved read-only join |
| D02 | J2: the torque identity `|s|' = kappa Phi_omega` for **every** state, and zero z-torque | external computer-algebra analysis (sympy, run by hand); only four exact samples QSC-47 are eligible, the general `sorry` is not |
| D03 | J3: the dynamical step `x=eta^2`, `x'=2eta eta'`, `eta'=eps Phi_omega`, giving `x'^2 = 16 eps^2 R3` | rests on J1 (D01); only the pure algebra QSC-14 is eligible |
| D04 | J4: a compact regular level component of a 1-dof Hamiltonian is one periodic orbit; its period is `int dx/|x'|` between simple roots | standard textbook read join, and the period integral is FTC/A06 |
| D05 | J5: for `0<|h|<1` the reduced space is a 2-sphere with `(eta,omega)` polar at the poles `x=h2`, `x=1` | standard read join; supplies the pole geometry used by the linear rates |
| D06 | J6: `int_{x1}^{x2} dx/sqrt((x-x1)(x2-x)) = pi` | calculus, cited; an integral identity, not elementary algebra |
| D07 | J7: reflection symmetry `z -> -z`, `i -> pi-i`, keeps the claims; used for `h<0` | geometric read join; `h<0` halves follow by this symmetry, not by algebra |
| D08 | J8: topology of `{Phi>Phi_s}` (two open discs), one nondegenerate maximum in each, every level one closed curve (Morse theory by hand) | by-hand read join, not checked by a program |
| D09 | section 3: ring average `<U2>_ring = -(1/2)<U2>_N`, `F -> -F/2`, `eps -> -eps/2` | read join and rescaling derivation from the outer-orbit average |
| D10 | section 4: the note-105 tensor `M2`, its three principal values, and the sympy agreement `<U> = -(a^2/4)Phi` | cited source (note 105) and external computer-algebra analysis |
| D11 | section 4: note-105 torque agrees with `G' = -dF/domega` and `h'=0` | read join; is the general J2 (D02), not the four exact samples |
| D12 | (A): `a`, `Theta`, `Phi` constant, `dTheta/dt = 0`, `Theta=(H/L)^2`, `j_z` conserved unaveraged | geometry/J1; conservation of an averaged Hamiltonian is a read join |
| D13 | correction 1: `d/dt(Theta)` is zero, not a sign | same as D12; the corrected wording is a geometric consequence of J1 |
| D14 | correction 2: no strictly monotone `f` on a periodic orbit (`f'<=-c<0` gives `f(T)<=f(0)-cT<f(0)`) | differentiability and `f(T)-f(0)=int f'` are FTC/A06, plus periodicity J4 |
| D15 | correction 3: the period blows up logarithmically near the `e=0` separatrix; introduce `S_gamma` | limit analysis of an integral; external analysis |
| D16 | corrections 4-5: the reading of "coplanar" with `N` (note 105 vs ring normal) and the two uses of "polar" | definitions/read joins; no elementary implication |
| D17 | section 5.2: `de/dt` is linear in `e_vec`, so `e=0` is invariant | vector-flow read join; the visible factor `1-x` in `eta'` is trivial algebra but the flow statement is not proved |
| D18 | section 5.1: `Phi_omega = 0` iff `sin 2omega = 0`, i.e. `s in {0,1}`, so the only critical points have `s=1` | trig factorisation (`sin2omega = 2 sin omega cos omega`) and J1; only the algebraic halves QSC-03, QSC-08 are eligible |
| D19 | section 5.1: pole linear rates `eps sqrt(|ab|)` from the Hessian, and the index check `1+(-1)+2=2` | linearisation/Hamiltonian dynamics (J5) and topological index; only the rate identities QSC-21, QSC-23 are eligible |
| D20 | section 5.1: index consistency `1+(-1)+2=2` and `1+1=2` | topological index argument; not used by any claim |
| D21 | section 5.3: the closed-orbit graph argument (Phi strictly increasing in `x` on lines `omega=const`; each level meets each line once; the orbit is a graph over the `omega`-circle) | analytic dynamics and read join; no finite algebra produces the closed orbit |
| D22 | section 5.3: `T_omega <= 2pi/(2 eps gamma h^4)` and `T_omega = 2 T_x` for circulation | time integration is FTC/A06, and `T_omega = 2T_x` is the `omega -> omega+pi` geometric read join |
| D23 | section 5.3: `T_omega <= pi/(sqrt2 * 54^(1/4) * eps * sqrt(gamma))` | period bound via J4 and the integral J6 |
| D24 | section 5.4: `T_x <= pi/(2 eps sqrt2 54^(1/4) sqrt|D|)` | uses J4 (period as an integral) and J6 (the pi integral); only the root-gap algebra QSC-16, QSC-46 is eligible |
| D25 | section 5.4: `T_omega = 2 T_x` on circulation from invariance under `omega -> omega+pi` | geometric read join |
| D26 | section 5.4: the pole equality check `x3-x1 -> (5h2-3)/3`, `T_x -> pi/(6 eps sqrt(10h2-6))` | limit/analysis at the pole |
| D27 | section 5.4: lobe and separatrix topology; turning curve in the lobes; separatrix leaves the pole at `s = 2/(5(1-h2))` and reaches `x = 5h2/3` | J8 topology and analysis; only the identities QSC-05, QSC-06, QSC-07 are eligible |
| D28 | section 5.5: at `h=0`, `x` runs to `0` and the time `int dx/(4 eps sqrt R3)` is finite since `R3 ~ c x` | analysis and an improper integral (FTC/A06); only the factorisation QSC-15 and roots QSC-44, QSC-45 are eligible |
| D29 | section 5.6: assembly of (G) outside `Z_delta`, including the `|h|=1` edge case as a one-point reduced sphere | read joins J4/J5/J8; only the algebra QSC-41 to QSC-43 is eligible |
| D30 | section 6: the answers (i) coplanar `e` free, (ii) polar `h=0`, (iii) `e=0`, `cos^2 i = 3/5` pitchfork | assembled from (B)-(F); each rests on the dropped dynamical pieces |
| D31 | section 7: the rotation vector `(2pi/T_omega, <Omega'>)`, the node-rate quadrature, and Nekhoroshev/KAM applicability | external analysis of the averaged model; the quadrature is a read join |
| D32 | section 8.1 and section 9: `twist`, strict monotonicity of `T_x(F;h)` on the three branches | float evidence only, explicitly "a guess and not a proof" |
| D33 | section 8.2: the averaged flow is a model; its link to the unaveraged flow with moving `N` is leaf 4; averaging error `O(eps/n)` | external analysis and a leaf-4 obligation |
| D34 | section 8.3: whether `Z_delta` equals H's polar band | open join assigned to H |
| D35 | section 8.4: the general J2, J4, J5 as chemlean proofs | the same dropped general torque identity and standard read joins as D02, D04, D05 |
| D36 | section 8.5: a lower bound for `T_omega` and a separation of the Kozai points from the pole | not proved in the leaf; would need analysis |
| D37 | section 9: every float run (averaged vs unaveraged ODE, elliptic-integral period table, bound grids, rates within 2 percent) | numerical evidence is excluded and cannot be a proof |
| D38 | the second display form of `Phi` and its agreement with the first (`sympy`) | external computer-algebra analysis, and it uses `cos2omega = 1-2s`, a trig identity outside the polynomial language |
| D39 | `Phi_omega = 15(1-x)(1-h2/x) sin2omega` and "`g` linear in `s` gives `Phi_eta>0` for all `s` iff both ends are positive" | the derivative and the trig factor are read from J1; only the algebra QSC-02 is eligible |
| D40 | the parent edge `m1o-quadrupole-secular-classification => M1` | read-only join from `m1-micro-inventory.md` / `LEAF_B.md`; not an elementary implication |

## 4. Corrections and mechanical notes

* The leaf's original request was false or ill-posed in two places: `d/dt(Theta)` is zero
  rather than signed, and no function of `(e,i,omega)` is strictly monotone on a periodic
  orbit. The eligible ledger follows the leaf's **corrected** statement; the corrections
  themselves are dropped (D12-D15) and are not disguised as hypotheses.
* QSC-27 is a rational identity, not a checked theorem. It was verified by differentiating
  `Phi` with respect to `eta` (at fixed `h`) and to `h` (at fixed `x`), substituting
  `x=h2`, `eta=h`, and cancelling the `s`-terms. The leaf's stated `Phi_eta+Phi_h=6h` holds;
  a chemlean theorem for it does not exist yet.
* QSC-21 to QSC-23 are the rate identities. They assert only the polynomial equality that
  turns `eps sqrt(|ab|)` into the stated square roots; the linearisation producing
  `eps sqrt(|ab|)` is D19, not proved.
* QSC-37 to QSC-43 are order and cancel steps. They chain the checked halves QSC-19 and
  QSC-28 to QSC-34 into the amplitude, upper, and border bounds; none of them integrates
  a flow or bounds a period.
* QSC-47 covers only the four exhibited rational states. It is finite exact arithmetic; it
  establishes no general torque identity and no orbit.

## 5. What this ledger does not claim

* It does not close the child, M1, or any node. `strict_closed = false`.
* The eligible rows are small algebra and order steps. They do not supply the averaging,
  the Hamilton equations, the reduced-sphere geometry, the periodic-orbit/period integral,
  the level-set topology, the closed-orbit existence, the circulation or libration period
  bounds, the finite-time collision in the polar plane, the ring-average rescaling, or the
  twist.
* Dropped pieces D01 to D40 are exactly the parts that would need A06, A15, wave-integral
  composition, a cited source, an unproved read-only join, external analysis, or numerical
  evidence. None is replaced by a hypothesis of the same name; an antecedent that is
  dropped is named in the row and again here.
* No new chemlean rule is proposed, and no checker is made laxer.
