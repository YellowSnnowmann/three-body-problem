# m1-extract-b4-s2-tail-b4-analytic-total-s2-and-parent-assembly: mechanical micro-ledger

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`b4-s2-tail-b4-analytic-total-s2-and-parent-assembly` under parent `S2` in
[`LEAF_B.md`](../../LEAF_B.md) (group `s2-tail`, integration). It is read-only: no existing leaf,
program or ledger is edited, and no proof program is written. It extracts only elementary
obligations that current chemlean could check as exact algebra, order, substitution or
quotient/remainder steps. Nothing here closes the child, `S2`, `S` or `D`, and no row is a
self-declared strict closure or a strict-closure claim.

Sources read for this extraction: the target leaf
[`b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.md`](b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.md)
and its program `b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.chem.py` (both in full); the
parent extraction [`m1-extract-s2.md`](m1-extract-s2.md) (whose rows S2-01 to S2-29 are the coarse
version of several rows below); and the sibling [`b4-s2-tail-cross-node-assembly.md`](b4-s2-tail-cross-node-assembly.md)
(sections 1-2 and the residual map r1/r2/r60, for the blockers only). Sources quoted inside those
files (GMPS arXiv 2207.14351, Herman, Meyer, Fejoz, Zhao, Moeckel, Pila-Wilkie, Bochnak-Coste-Roy,
C4/C5 and `CORE-c5-s2tail`) were not read here; nothing below rests on them.

## The exact remaining claim of the child

The leaf is an integration step. Its own status is **reduced, not closed**: the routing of `S2`
into four outputs is written down and proved exhaustive and exclusive, the corner cases and the
scalar reductions are stated, and the parent implication into `what_is_left_is_open` is stated
with a full premise list. The residual is `NB(d,S1)` for rational non-homographic starts, the pair
identity `ID`, and the kind-O question `Q_II`, all open. The exact claim to split is therefore:

> For every exact rational `y` with `E_0 <= 0`, the procedure `DECIDE_S2` routes `y` into exactly
> one of `HIT`, `S2(a)`, `S2(b)`, `EXT-O`, `EXT-P`; the turn sup, the common turn margin and the
> pinch constants obey the stated scalar order inequalities; a reflection flips spin, so the
> mirror and collinear families carry no `L_0 != 0` state; the exact arithmetic instances cited by
> the reduction evaluate as stated; and, given the premise list, the routing composes into the
> parent implication.

Rows below are eligible. Pieces that fail the rule are named in the DROPPED section with the exact
trigger that makes them ineligible. The claim is a routing and scalar-reduction skeleton; the
content of each output (`NB`, admission, kind classification) is a named premise and is dropped.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar, logical or geometric hypotheses and whose one step is finite algebra, order,
substitution, or quotient/remainder, with no field theory, no cited source, no unproved read-only
join, no external analysis and no numerical evidence. Physical or dynamical content appears only
as an explicit scalar antecedent (for example the pinch data `cmin,cmax,b0`, the box widths, the
reflection equivariance, the clearance factor `theta`); supplying those antecedents is exactly
what the dropped pieces would do, so none is asserted as proved. No row assumes its own
conclusion; the routing rows partition *labels*, and the certificate content of each label is
dropped, not assumed.

## Eligible ledger (TS-01 to TS-44, dependency order)

Legend: `Q` rational; `R_n` a turn radius, `Rmax` the largest Jacobi distance; `b0 = P/e`;
`Rbar = sup_t Rmax`, `Rlow = liminf_t Rmax`. Every row is one step; `show`/`exact` means an exact
polynomial, rational or order identity.

### Setting scalars (section 1)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| TS-01 | `P>0`, `e>0`, `b0=P/e` | `b0>0` | quotient of two positive rationals is positive |
| TS-02 | masses `m_a>0` for `a=1,2,3`; `delta=min_{a<b} m_a/(m_a+m_b)` over the three pairs | `0<delta<1` | each ratio is `>0` and `<1` (denominator exceeds numerator, all positive); a finite minimum of numbers in `(0,1)` lies in `(0,1)` |
| TS-03 | `b0>0`, `S1>=0`, `0<delta<1`, `P/e=b0`, `S=max(S1,6b0,2b0/delta,8P/e)` | `S>=S1`, `S>=6b0`, `S>=2b0/delta`, `S>=8b0`, and `S>0` | `max` is `>=` each argument; `8P/e=8b0>0`, so the max is `>0` |
| TS-04 | `b0>0`, `S>=8b0` | `S>b0` and `S>0` | `8b0>b0>0`; transitivity |

### Routing partition (Proposition 1)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| TS-05 | real `Rbar,Rlow` with `Rlow<=Rbar` | exactly one of (B) `Rbar<inf`; (O) `Rbar=inf` and `Rlow<inf`; (P) `Rbar=inf` and `Rlow=inf` | split on `Rbar<inf`; if not, split on `Rlow<inf` |
| TS-06 | a set `T` of times, a real gap function `g(t)`, a rational `d>0` | exactly one of HIT: `exists t in T, g(t)<d`; NOHIT: `forall t in T, g(t)>=d` | order trichotomy for each `g(t)` plus `not exists = forall not`; `<` and `>=` are complementary on the reals |
| TS-07 | a set `L = {t>t0 : R(t)=S and R'(t)>=0}` (definition of a launch) | exactly one of `L != empty`, `L = empty` | excluded middle on the existential |
| TS-08 | B holds (`Rbar` finite) and NOHIT; `L` as TS-07 | exactly one of the labels `S2(a)` (`L != empty`) and `S2(b)` (`L = empty`) | apply TS-07 and attach the two labels |
| TS-09 | the five outputs defined by TS-05, TS-06, TS-07 | the five outputs are pairwise disjoint | HIT vs the rest by TS-06; B/O/P by TS-05; `S2(a)`/`S2(b)` by TS-07; EXT-O/EXT-P by TS-05 |
| TS-10 | TS-05, TS-06, TS-08; priority HIT first, then B gives `S2(a)`/`S2(b)`, O gives EXT-O, P gives EXT-P | exactly one of the five routing labels is assigned to every state | nested case split (is `Rbar` finite? is O or P? is there a hit? is there a launch?) assigns exactly one branch at each leaf |
| TS-11 | a fixed finite priority list of tests; the state is evaluated once | the procedure returns at most one output | first match in a fixed finite ordered list is unique |

### Turn sup, common margin and pinch (Proposition 2)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| TS-12 | real `R,diam,g,b0` with `R<=diam`, `diam<=R+g`, `g<=b0` | `R<=diam` and `diam<=R+b0` | transitivity `R<=diam<=R+g<=R+b0` |
| TS-13 | for every `k`, `R_k<=D_k<=R_k+b0`, with finite `b0>=0` | `sup_k D_k` finite iff `sup_k R_k` finite; `sup R<=sup D` and `sup D<=sup R+b0` | pointwise order under sup: `R_k<=D_k` gives `sup R<=sup D`; `D_k<=sup R+b0` gives `sup D<=sup R+b0` |
| TS-14 | `e>0`, `cmax>0`, `b0>0`; for every `n`, `u_n>=e` and `u_n(R_n-b0)<=cmax` | for every `n`, `R_n<=b0+cmax/e` (a uniform bound) | divide by `u_n>=e>0`: `R_n-b0<=cmax/u_n<=cmax/e`; add `b0` |
| TS-15 | `cmin>0`, `R*>0`; for every `n`, `0<R_n<=R*` and `u_n R_n>=(2/21)cmin` | for every `n`, `u_n>=(2/21)cmin/R*>0` | `u_n>=(2/21)cmin/R_n >= (2/21)cmin/R*` because `1/R_n>=1/R*>0` |
| TS-16 | `b0>0`, `cmax>0`; for every `n`, `u_n(R_n-b0)<=cmax`; `R_n` is unbounded over `n` | no `e>0` satisfies `u_n>=e` for every `n` | contrapositive of TS-14: a uniform floor `e` would bound `R_n<=b0+cmax/e`, contradicting unboundedness |
| TS-17 | exact rationals | `8/9-32/49 = 104/441` | common denominator `441=9*49`: `392/441-288/441` |
| TS-18 | `r>0`, `R>=8r`, `w=R-r` | `R>0` and `w>0` | `R>=8r>0`; `w>=7r>0` |
| TS-19 | `r>0`, `R>=8r`, `w=R-r`, `Bmin<=B<=Bmax`, `u>=104B/(441R)` | `u*R>=104*Bmin/441` | multiply by `R>0`: `uR>=104B/441`; then `B>=Bmin` |
| TS-20 | `w>0`, `B<=Bmax`, `u<=B/w` | `u*w<=Bmax` | multiply by `w>0`: `uw<=B<=Bmax` |

### Spin flip (Proposition 3)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| TS-21 | real `L>0` | `-L<0` and `-L!=L` | multiplying by `-1` reverses the order; `-L=L` would give `2L=0` |
| TS-22 | a map `z|->sigma z` with `L(sigma z)=-L(z)` for all `z`; `sigma z=z` | `L(z)=0` | substitute `z=sigma z`: `L(z)=-L(z)`; hence `2L(z)=0` |
| TS-23 | a family `F` with `sigma z=z` for all `z in F`; `L(sigma z)=-L(z)`; `L0!=0` | `F` intersect `{z : L(z)=L0}` is empty | if `z in F` then TS-22 gives `L(z)=0 != L0` |

### Escape split (section 4d) and clearance arithmetic

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| TS-24 | a real limit speed `v_inf` | exactly one of `v_inf>0`, `v_inf=0`, `v_inf<0`; if `v_inf>=0` exactly one of `>0`, `=0` | order trichotomy on the reals; exclude `<0` under `v_inf>=0` |
| TS-25 | `d>0`, `0<theta<1`, `d_adm=(1-theta)d` | `0<d_adm<d` | `0<1-theta<1`; multiply by `d>0` |

### Case II exact arithmetic (section 4c / A2 datum)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| TS-26 | `m_i=1`, `m_j=1/2`, `m_k=1/100` | `m_j m_k=1/200` | multiply the rationals |
| TS-27 | as TS-26 | `m_i(m_j+m_k)=51/100` | add then multiply the rationals |
| TS-28 | `W=1`, `m_i=1`, `m_j=1/2`, `a_W=m_i m_j/(2W)` | `a_W=1/4` | substitute and divide |
| TS-29 | `W=1`, `d=1/8`, `m_i=1`, `m_j=1/2` | `2Wd<=m_i m_j` (i.e. `1/4<=1/2`) | substitute; compare positive rationals |
| TS-30 | `m_i=1`, `m_k=1/100` | `m_i>2m_k` | `2m_k=1/50<1` |

### Central-configuration exact arithmetic (sections 4b and 8)

Define `p(x;m1,m2,m3) = (m1+m2)x^5+(3m1+2m2)x^4+(3m1+m2)x^3-(m2+3m3)x^2-(2m2+3m3)x-(m2+m3)`.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| TS-31 | `p` as defined, `x=2` | `p(2;m1,m2,m3)=104m1+63m2-19m3` | substitute `x=2`, expand, collect the coefficients `104`, `63`, `-19` |
| TS-32 | masses `(19,38,230)` | `p(2;19,38,230)=0` | `104*19+63*38-19*230 = 1976+2394-4370 = 0` |
| TS-33 | `r=1` | `226r^2-451r+225=0` | substitute: `226-451+225=0` |
| TS-34 | `r=225/226` | `226r^2-451r+225=0` | `226*(225/226)^2=50625/226`, `451*225/226=101475/226`; `(50625-101475)/226+225=-225+225=0` |
| TS-35 | `f(r)=-113/9 r^2+451/18 r-25/2`, `r=1` | `f(1)=0` | common denominator `18`: `(-226+451-225)/18=0` |
| TS-36 | `f` as TS-35, `r=225/226` | `f(225/226)=0` | `18f(r)=-(226r^2-451r+225)`; TS-34 makes it `0` |
| TS-37 | integers `225,226` | `225/226<1` | `0<225<226` |
| TS-38 | `p(x)=3x^5+7x^4+5x^3-11x^2-13x-5` | `p(1)=-14`, `p(-1)=-4`, `p(5)=14030`, `p(-5)=-5840`, `p(1/3)=-832/81`, `p(-1/3)=-2`, `p(5/3)=1580/27`, `p(-5/3)=-1750/81`, all nonzero | substitute each exact rational and evaluate |
| TS-39 | `p` an integer polynomial with leading coefficient `a_n` and constant term `a_0`; coprime integers `r,s` with `s>0` and `p(r/s)=0` | `s` divides `a_n` and `r` divides `a_0` | multiply by `s^n`; reduce mod `s` (coprimality gives `s|a_n`) and mod `r` (gives `r|a_0`) |
| TS-40 | `p` as TS-38 (`a_5=3`, `a_0=-5`) | the rational-root candidates are exactly `{+1,-1,+5,-5,+1/3,-1/3,+5/3,-5/3}` | divisors of `-5` are `+1,-1,+5,-5`; of `3` are `1,3`; form `r/s`, `s>0` |
| TS-41 | TS-38 and TS-40 | `p` has no rational root | every rational root lies in the candidate set (TS-39, TS-40); all eight evaluations are nonzero (TS-38) |

### Certificate bookkeeping and assembly logic (sections 2 and 6)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| TS-42 | a finite list of `m` atomic exact checks `c_1,...,c_m` | the list is accepted iff every `c_k` holds, decided in `m` exact operations (finite) | induction on `m`: base single check; cons step appends one check |
| TS-43 | `NB(d,S1)` defined as "every gap `>=d` and `R<=S1` for all `t>=t0`"; predicates `G(t)`, `R(t)` | `NB(d,S1)` iff `(forall t>=t0, G(t))` and `(forall t>=t0, R(t)<=S1)` | definition of the conjunction under a universal; `forall` distributes over `and` |
| TS-44 | exactly one routing label `o` in `{HIT,S2(a),S2(b),EXT-O,EXT-P}` holds (TS-10); for each `o`, `o` implies `Psi` (the section-6 premise list, abbreviated) | `Psi` | disjunction elimination: each exhaustive disjunct implies `Psi`, so `Psi` |

## Coverage of every case of the child's claim

| Part or case of the child's claim | Eligible rows | What is dropped |
| --- | --- | --- |
| Section 1 scalar setting (`P,e,b0,delta,S`) | TS-01 to TS-04 | the reading `S>=S*` (D29) |
| Prop 1: B/O/P, HIT/NOHIT, launch partition | TS-05 to TS-10 | the dynamical content of B/O/P (D10) and of HIT (D01) |
| Prop 1: unique finite output of the procedure | TS-11 | termination of the three searches (D17) |
| Prop 2: `R_k<=diam<=R_k+b0`, turn sup bounded together | TS-12, TS-13 | the B4/B5 derivation (D10) |
| Prop 2: common turn margin iff finite turn sup | TS-14, TS-15, TS-16 | B5 Theorem 4.1 and Corollary 5.1 (D10) |
| Prop 2: pinch constants `104/441`, `2/21` | TS-17, TS-18, TS-19, TS-20 | the dynamical pinch (D10) |
| Prop 3: reflection flips spin | TS-21, TS-22, TS-23 | the family classification as reflection-fixed (D14) |
| Section 4a: `L0=0` | TS-21 to TS-23 | class-K emptiness C4 section 7 / C1 Theorem 2 (D26) |
| Section 4b: singular levels | TS-31 to TS-41 | central-config decidability, Euler/Lagrange exhaustion (D14); the `T=0` class-K certificate (D04) |
| Section 4c: ties and the Case II boundary | TS-26 to TS-30 | nearest-pair strictness `S>=16 rho0` (D15), the FLOOR-not-LOCAL table (D16), the pair identity `ID` (D08) |
| Section 4d: escapes | TS-24 | `v_inf` as a limit speed and nodes F2/P2 (D11) |
| Prop 4: HIT and `S2(a)` | TS-25 (clearance arithmetic only) | a7 enclosure convergence (D01), B3 Theorem F with joins J1-J9 (D02) |
| Prop 5: `S2(b)` and EXT | TS-43 (definitional conjunction only) | `NB(d,S1)` (D03), class-K (D04), analytic tails (D05), EXT nodes O/P (D10, D11) |
| Section 6: the parent implication | TS-44 | the eleven external premises (D18) and the trichotomy read join (D12) |
| Section 8: exact arithmetic checks | TS-17, TS-26 to TS-41 | the cited interpretations (D14, D23) |
| Certificate finiteness / finite validation | TS-42 | a7 and T2 dovetail convergence (D17) |

No case of the child's claim is omitted: the eligible rows are the mechanical part of each case
that survives the rule; every other part appears below with its reason.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D01 | Prop 4 HIT decidability: the finite engine integrates in validated exact-rational enclosures, and a gap `<d` is found in finite time (a7, F2) | external analysis (validated enclosure convergence, ODE existence); named `sorry` `F2_and_a7_finite_engine_convergence` |
| D02 | Prop 4 `S2(a)`: B3 Theorem F, launch admission from the gap floor on one bounded window, joins J1-J9 | unproved read-only join plus external premises; named `sorry` `B3_theorem_F_launch_admission` |
| D03 | Prop 5 `S2(b)`: `NB(d,S1)` and the all-time spin floor `(T)` | open dynamical statement; named `sorry` `NB(d,S1)_the_floor_on_the_compact_tail` |
| D04 | class-K certificate existence, C4 Theorems 1-2 under `C3*`, joins J1-J7, the exact homographic `T=0` certificate | cited source plus read-only joins; open |
| D05 | analytic tail certificate: Q-torus, Q-wall, separating invariant hypersurface (`s2-tail-sufficient-invariant`) | cited source (Herman/KAM) and external analysis |
| D06 | `Q_II`, kind-O emptiness in Case II (`is_kind_O_empty_in_case_II`) | open; cited A2/GMPS, quoted only |
| D07 | Statement P / pivot P (`R(d,S1) cap Q^8 subset H`) | open; cited `CORE-c5-s2tail` section 5 |
| D08 | pair identity at the next launch (`ID`, B5 section 7, L4) | open; unchecked read join |
| D09 | `C3*`: every flow-invariant real algebraic set has its part in `Fam` | open; cited |
| D10 | the dynamical content of B4/B5: `sup R_n`, Theorem 4.1, Corollary 5.1, the turn dichotomy and the pinch | unproved read-only join and external analysis; only the scalar residue TS-12 to TS-20 is kept |
| D11 | kind-P final departure: `v_inf` as a limit speed, node P, the P2 equality, the zero-speed open c3 | external node and open; only the order trichotomy TS-24 is kept |
| D12 | `J-trichotomy`: `fact_what_is_left.what_goes_on_for_ever_is_one_of_three_kinds` | unproved read-only join (though it carries no `sorry` in `general_theorem`) |
| D13 | C2 Theorem D: no compact open-and-closed part, by strict subharmonicity of `h+U-c^2/(2I)` | cited source and external analysis |
| D14 | Euler/Lagrange central-configuration exhaustion, decidable central-config test (C4 Corollary 3), and the claim that the collinear/mirror families are the reflection-fixed homographic families | cited source and geometric read join; only the polynomial arithmetic TS-31 to TS-41 is kept |
| D15 | nearest pair strict for `S>=16 rho0` (B3 section 2, B5 Lemma 3.1) | unproved read-only join |
| D16 | Case II boundary `2Wd=m_i m_j` is FLOOR not LOCAL (B3 section 4 table) | unproved read-only join; only the arithmetic TS-29 is kept |
| D17 | termination of the three dovetailed searches (a7 convergence, T2 "no branch waits") | external analysis; named `sorry` in the program |
| D18 | the eleven external premises F1/F2/F3, A, Q, S1, R, M1, M2, P, O, T1/T2/T3 and the H interface, and their discharge in the parent implication | external open nodes and read-only interfaces; only the propositional skeleton TS-44 is kept |
| D19 | the whole-leaf program theorems (`the_parent_implication_over_the_stated_premises` and the other theorem blocks) as closure claims | they rest on the named `sorry`s; a theorem block that returns a `sorry` is not a proof, so none is claimed here |
| D20 | `A06` (FTC2): any derivation of energy drift, spin variation or averaged remainder by a definite integral | explicitly ineligible by the round rule; no eligible row uses an integral |
| D21 | `A15` (symbolic trigonometry): any angle parametrisation, spin orientation or polar-band computation | explicitly ineligible by the round rule; no eligible row uses a trigonometric atom |
| D22 | wave-integral composition: the averaged torque / corollary C of the H subtree | explicitly ineligible by the round rule; subtree H is not read and not used |
| D23 | cited sources: GMPS 2207.14351, Herman ICM 1998, Meyer, Fejoz, Zhao, Moeckel, Pila-Wilkie, Bochnak-Coste-Roy, C4/C5, `CORE-c5-s2tail` | cited mathematical sources, mostly quoted only and not read; nothing eligible rests on them |
| D24 | numerical or float evidence: any float run, grid scan, seed or CSV computation cited in the leaves | numerical evidence only, decides nothing; the exact rational evaluations TS-26 to TS-41 are arithmetic, not numerical evidence |
| D25 | residual status claims: "S2 discharges S2-1 and conditionally S2-2/S2-3/S2-5", "the assembly reduces `D` to the eleven nodes and S2-4" | status statements, not obligations; no row above is a strict-closure claim |
| D26 | "for `L0=0` no start has a class-K certificate" (C4 section 7, C1 Theorem 2) | cited source; only the spin-flip arithmetic TS-21 to TS-23 is kept |
| D27 | "on a regular fibre the class-K machinery applies" (J1: a Liouville volume on a regular level) | cited source and read join |
| D28 | `d_adm` clearance as an *admission* certificate | the arithmetic TS-25 is kept, but admission itself is B3 and is dropped (D02) |
| D29 | reading `S>=S*` for the launch section, and the choice of the four-argument maximum as sufficient | read-only join to B3's threshold; only the max order facts TS-03/TS-04 are kept |

## Boundary

This ledger is a mechanical decomposition, not a proof of the child, `S2`, `S` or `D`. It does not
decide any rational start, does not certify any output, and does not close `NB(d,S1)`, `ID` or
`Q_II`. Every eligible row is a single exact implication or finite Boolean step; every piece that
needs a cited source, an unproved read-only join, external analysis, `A06`/`A15`/wave-integral
composition, or numerical evidence is named in DROPPED with its reason. The eligible rows
partition the routing *labels* only; the certificate content of each label is dropped, not
assumed. `--sorries` on `general_theorem.chem.py` is unchanged: the sole parent `sorry` remains
`what_is_left_is_open`, and no strict closure is claimed.
