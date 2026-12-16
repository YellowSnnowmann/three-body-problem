# m1-extract-s1-compact-launch-set-interval-validation

Date: 2026-12-14. Extract step of the mechanical micro-ledger round for child
`s1-compact-launch-set-interval-validation` of parent `S1` (`LEAF_B.md` row `S1`). Read-only:
no existing leaf, program or ledger is edited, and no proof program is written. Nothing here
closes `S1`; no row is a self-declared strict closure.

## Sources, and read status

- **Read in full:** `three_bodies/leaves/s1-compact-launch-set-interval-validation.md` (241
  lines) and `three_bodies/leaves/s1-compact-launch-set-interval-validation.totum.py` (332
  lines), the child's own statement and program.
- **Read in full:** `three_bodies/leaves/s1-spin-and-energy-drift-whole-excursion.md` (266
  lines), the one dependency ledger linked directly from the child's sources. It carries the
  same whole-excursion move at `S >= 10^12`, its own hand joins, and two named `sorry`s
  (`averaging_remainder_note_87_section_3`, `quartic_equals_true_integral`). It is used here
  only to locate the child's blockers, never as a proof.
- **Read:** the `LEAF_B.md` S1 row (line 107) and the tree lines 28-57.
- **Not read, not used:** `notes/87-b-grazing.md` (quoted through the drift leaf only),
  `notes/89-b-binary-clock.md`, `the_end_state.totum.py`, `what_could_be_kept_map.py`, and the
  body of `fact_what_is_left.totum.py`. Its stated bounds are visible in the child's joins J6;
  they are a read dependency and are dropped (D-06). No paper was used.

## The exact remaining claim of the child

`LEAF_B.md` row `S1` (read): **"An admitted exterior launch: Keep all gaps >= d up to re-entry,
or for the entire final leg. A spin value at one endpoint does not suffice."**

The child's own status is **proved-conditional, for a corrected statement**. The statement as
given (a compact launch set covered by an interval flow across `[S1, S*]`) is ill-posed; its
five faults (a)-(e) are kept in part 1. The child replaces it by **S1-margin**: a launch at a
section `S >= S1` that passes an explicit spin/energy test keeps every gap above `d` for its
whole excursion, with no interval integration and no `S*`. That corrected theorem is proved on
the hand joins J1-J6. One named `sorry` remains, the **grazing band** of launches that fail the
test.

So the content to split is:

> **S1-margin.** Fix exact `m_1,m_2,m_3 > 0`, `G > 0`, `d > 0`. With `M = m_1+m_2`,
> `kappa = G M`, `K = G(m_1+m_2+m_3)`, `Sigma = G(m_1m_2+m_1m_3+m_2m_3)`,
> `rho_0 = Sigma/|E|`, `rho = 2rho_0`, `v* = sqrt(3K/S)`,
> `Delta_s = 12G m_3 rho^2 v*/(KS)`, `Delta_eps = 12G m_3 rho vm v*/(KS)`,
> `eps_bar = eps_0 + Delta_eps`, `g(x) = 2kappa x + 2eps_bar x^2`, a launch **admitted at `S`**
> (test 1: `E<0`, gaps `>= d`, `r12 <= 2rho_0`, `R = S >= S1`, `R' >= 0`; test 2:
> `eps_bar < 0`, `2|eps_bar|d <= kappa`; test 3: `|s_0| > Delta_s`,
> `(|s_0|-Delta_s)^2 > g(d)`) satisfies, at every time until `R` first returns to `S` (or for
> ever), `r12 > d`, `r13,r23 >= 15rho_0 > d`, and `(1,2)` is the nearest pair.

The mechanical residue below is everything in that claim that is a single exact scalar or
geometric implication. Everything that attaches the scalars to the flow - J1-J6, continuity,
the first-failure argument, and every integral - is DROPPED, as is the open grazing band and
the exact example.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication with explicit scalar or
geometric hypotheses and one step of finite algebra, order, substitution, or
quotient/remainder, with no cited source, no unproved read-only join, no external analysis, no
numerical evidence, no `A06` (FTC2/definite integral), no `A15` (symbolic trigonometry), and no
wave-integral composition. A desired conclusion is never written as a hypothesis. Bounds that
the flow would supply (the drift bounds, `|s|^2 <= g(r)`) enter only as explicit antecedents;
each row is then a conditional implication, and its physical instantiation is DROPPED.

## Notation

`r_{1k}` stands for either far gap `r13` or `r23`; the algebra is identical for `k=2,3`. `Ds`,
`De`, `v*` are the child's `Delta_s`, `Delta_eps`, `v*`. `st` is `|s(t)|`, `s0` is `|s_0|`,
`s2` is `|s|^2`, `eb` is `eps_bar`. `Phi_t` is `vt^2/2 - 3K/(2Rt)` and `Phi_0` is
`v0^2/2 - 3K/(2S)`. Every row is checked by the existing `unknown`/`given`/`show`/`exact`
patterns; no new proof rule is proposed.

## Eligible ledger (SC-01 to SC-46, dependency order)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| SC-01 | `m1,m2,m3>0`, `G>0`, `Sigma=G(m1m2+m1m3+m2m3)`, `E<0`, `rho0=Sigma/abs(E)` | `Sigma>0`, `abs(E)>0`, `rho0>0` | each product is positive; `E<0` gives `abs(E)=-E>0`; a quotient of positives is positive |
| SC-02 | `rho=2 rho0` | `8 rho=16 rho0` | substitute and multiply by 8 |
| SC-03 | `S1=max(8rho,2C/K)` | `S1>=8rho` | `max(u,v)>=u` |
| SC-04 | `R=S`, `S>=S1`, `S1>=8rho` | `R>=8rho` | transitivity of `<=` |
| SC-05 | `rho=2rho0`, `r12<=2rho0` | `r12<=rho` | substitute `rho=2rho0` |
| SC-06 | `d<=r12`, `r12<=2rho0`, `rho=2rho0` | `d<=rho` | substitute then transitivity |
| SC-07 | `E<0`, `Sigma=G(m1m2+m1m3+m2m3)`, `rho0=Sigma/abs(E)`, `S1>=8rho`, `rho=2rho0` | `S1 abs(E)>=16 Sigma=16G(m1m2+m1m3+m2m3)` | `8rho=16Sigma/abs(E)`; multiply `S1>=16Sigma/abs(E)` by `abs(E)>0` |
| SC-08 | `S>0`, `K>0`, `v*=sqrt(3K/S)` | `v*>0`, `v*^2=3K/S`, `v*^2 S=3K` | nonnegative square root definition; multiply by `S` |
| SC-09 | `v*>0`, `v0>=0`, `v0^2<=v*^2` | `v0<=v*` | `x -> x^2` is increasing on `[0,inf)` |
| SC-10 | `v0>=0`, `vr>=0`, `v0<=v*`, `vr<=v*`, `W=v0+vr` | `W<=2v*` | add the two inequalities |
| SC-11 | `vt>=0`, `v0>=vt`, `W=v0-vt` | `W^2<=v0^2-vt^2` | `(v0-vt)(v0+vt)-(v0-vt)^2=2vt(v0-vt)>=0` |
| SC-12 | `v0>=vt>=0`, `W=v0-vt`, `v*>=0`, `v0^2-vt^2<=v*^2` | `W<=v*` | `W^2<=v*^2` and both sides nonnegative |
| SC-13 | `R>=S>0`, `K>0` | `3K/R<=3K/S` | `1/R<=1/S`; multiply by `3K>0` |
| SC-14 | `v^2<=3K/R`, `3K/R<=3K/S` | `v^2<=3K/S` | transitivity |
| SC-15 | `Phi_t=vt^2/2-3K/(2Rt)`, `Phi_0=v0^2/2-3K/(2S)`, `Phi_t>=Phi_0`, `Rt>=S>0`, `K>0` | `v0^2-vt^2<=3K/S` | rearrange; `3K/S-3K/Rt<=3K/S` because `Rt>=S` |
| SC-16 | `Phi_0=v0^2/2-3K/(2S)<=0`, `S>0`, `K>0` | `v0^2<=3K/S` | multiply by 2 and rearrange |
| SC-17 | `K>0`, `W=v0-v`, `v0-v-(K/2)I2>=0` | `I2<=2W/K` | add `(K/2)I2`; divide by `K/2>0` |
| SC-18 | `S>0`, `S I3<=I2` | `I3<=I2/S` | divide by `S>0` |
| SC-19 | `I3<=I2/S`, `I2<=2W/K`, `K>0`, `S>0` | `I3<=2W/(KS)` | substitute the `I2` bound; `1/S>0` |
| SC-20 | `I3<=2W/(KS)`, `W<=2v*`, `K>0`, `S>0` | `I3<=4v*/(KS)` | multiply `W<=2v*` by `2/(KS)>0`; transitivity |
| SC-21 | `R>=8rho`, `r<=rho`, `rho>=0` | `R-r>=7R/8` | `8rho<=R` gives `rho<=R/8`; then `R-r>=R-rho>=7R/8` |
| SC-22 | `z>=R-r`, `R-r>=7R/8` | `z>=7R/8` | transitivity |
| SC-23 | `z>=7R/8>0`, `R>0` | `2/z^3<=2(8/7)^3/R^3` | `1/z<=8/(7R)`; cube, multiply by 2 |
| SC-24 | (none) | `2(8/7)^3<=3` | exact rational: `1024/343<=3` |
| SC-25 | `C=2(8/7)^3`, `C<=3`, `R>0` | `C/R^3<=3/R^3` | multiply by `1/R^3>0` |
| SC-26 | `2/z^3<=C/R^3`, `C/R^3<=3/R^3` | `2/z^3<=3/R^3` | transitivity |
| SC-27 | `Ds=12Gm3rho^2v*/(KS)`, `ds<=3Gm3rho^2 I3`, `I3<=4v*/(KS)`, `Gm3>0`, `rho>0`, `K,S>0` | `ds<=Ds` | multiply the `I3` bound by `3Gm3rho^2>0`; substitute `Ds`; transitivity |
| SC-28 | `De=12Gm3rho vm v*/(KS)`, `de<=3Gm3rho vm I3`, `I3<=4v*/(KS)`, `Gm3,rho,vm,K,S>0` | `de<=De` | multiply by `3Gm3rho vm>0`; substitute `De`; transitivity |
| SC-29 | `v*^2S=3K`, `Ds=12Gm3rho^2v*/(KS)`, `K,S>0` | `Ds^2 S^3 K=432Gm3^2rho^4` | substitute `Ds`, cancel `S,K`, use `v*^2S=3K`; `144*3=432` |
| SC-30 | `vm^2=4Tbar(1/m1+1/m2)`, `De=12Gm3rho vm v*/(KS)`, `v*^2S=3K`, `K,S>0` | `De^2 S^3 K=432Gm3^2rho^2 vm^2` | substitute `De`, cancel, use `v*^2S=3K` |
| SC-31 | `s0>Ds`, `Ds>=0` | `s0-Ds>0` | `s0>Ds>=0` |
| SC-32 | `st>=s0-Ds>=0` | `st^2>=(s0-Ds)^2` | `x -> x^2` is increasing on `[0,inf)` |
| SC-33 | `st^2>=(s0-Ds)^2`, `(s0-Ds)^2>g(d)` | `st^2>g(d)` | transitivity |
| SC-34 | `eb<0`, `d>0` | `abs(eb)=-eb`; `(-2eb d<=kappa iff 2abs(eb)d<=kappa)` | substitute `abs(eb)=-eb`; multiply by `d>0` |
| SC-35 | `g(x)=2kappa x+2eb x^2` | `g(d)=2kappa d+2eb d^2`, `g(r)=2kappa r+2eb r^2` | instantiate the definition at `x=d` and `x=r` |
| SC-36 | scalars `d,r,kappa,eb` | `(d-r)(2kappa+2eb(d+r))=[2kappa d+2eb d^2]-[2kappa r+2eb r^2]` | expand `(d-r)(d+r)=d^2-r^2` and collect |
| SC-37 | `eb<0`, `0<=r<=d`, `-2eb d<=kappa`, `kappa>0` | `2kappa+2eb(d+r)>=0` | `d+r<=2d`; `eb(d+r)>=2eb d>=-kappa`; add `2kappa` |
| SC-38 | SC-36 identity; `d-r>=0`; `2kappa+2eb(d+r)>=0` | `g(r)<=g(d)` | `g(d)-g(r)` is a product of two nonnegatives, hence `>=0` |
| SC-39 | branch `r<=d`; `s2<=g(r)`, `g(r)<=g(d)`, `s2>g(d)` | `r>d` | the chain `s2>g(d)>=g(r)>=s2` is a contradiction; the branch is impossible |
| SC-40 | `eps=-kappa/(2a)`, `g(x)=2kappa x+2eps x^2`, `a!=0` | `g(x)=kappa x(2-x/a)` | substitute `eps` and collect `kappa x` |
| SC-41 | `8rho=16rho0`, `R>=8rho`, `r<=2rho0`, `r1k>=R-r` | `r1k>=14rho0` | `R-r>=16rho0-2rho0` |
| SC-42 | `8rho=16rho0`, `R>=8rho`, `r<=rho0`, `r1k>=R-r` | `r1k>=15rho0` | `R-r>=16rho0-rho0` |
| SC-43 | `r1k>=15rho0`, `rho0>0` | `r1k>rho0` | `15rho0>rho0` |
| SC-44 | `r1k>=14rho0`, `rho=2rho0`, `d<=rho` | `r1k>d` | `14rho0=7rho>rho>=d` |
| SC-45 | `r1k>=15rho0`, `d<=rho0` | `r1k>d` | `15rho0>rho0>=d` |
| SC-46 | `r1k>=14rho0`, `r12<=2rho0`, `rho0>0` | `r1k>r12` | `14rho0>2rho0>=r12` |

Rows SC-15, SC-16, SC-17, SC-19, SC-27, SC-28, SC-38, SC-39 are conditional: their antecedents
`Phi_t>=Phi_0`, `v0-v-(K/2)I2>=0`, the `I3` bound, the `ds`/`de` bounds, and `s2<=g(r)` are
exactly the flow facts DROPPED in D-03 to D-09. The row proves only the scalar step from those
antecedents.

## Coverage of every case of the child's claim

| Case | Covered by | Status of the case |
| --- | --- | --- |
| As-given statement, fault (a) no compact launch set | SC-07 | exact arithmetic only; the faults (b)-(e) are D-18 to D-20 |
| As-given statement, faults (b)-(e) | none | D-18; ill-posed, unit/estimate/interval remarks, not implications |
| Corrected S1-margin, test 1 (`E<0`, gaps, `r12<=2rho0`, `R=S>=S1`, `R'>=0`) | SC-01 to SC-06 | positivity and order only; the flow reading of the launch data is D-06 |
| Test 2 (`eps_bar<0`, `2abs(eps_bar)d<=kappa`) | SC-34, SC-37 | substitution/order; `eps_bar` and the drift are inputs |
| Test 3 (`abs(s0)>Ds`, `(abs(s0)-Ds)^2>g(d)`) | SC-31 to SC-33 | order only; the spin drift is D-08 |
| `v*` and the launch speed | SC-08 to SC-10 | exact square-root definition and order |
| Any launch speed, with a turn | SC-09, SC-10, SC-16 | scalar bounds; the turn itself and `Phi` are D-02/D-03 |
| No turn yet (final outward leg) | SC-11, SC-12, SC-15 | scalar bounds; the invariant `Phi_t>=Phi_0` is D-03 |
| On the way in | SC-13, SC-14 | scalar bounds; the rate theorem is D-03 |
| The integral over a whole excursion | SC-17 to SC-20 | scalar order; `I2,I3` as time integrals and their comparisons are D-03 |
| Body 3 to the pair segment, `z>=R-r` | SC-22 | conditional on the geometric reading `z>=R-r`, D-02 |
| Tidal constant `2(8/7)^3<=3` | SC-21, SC-23 to SC-26 | exact order and rational arithmetic |
| Spin drift `ds<=Ds` | SC-27 | conditional on the drift theorem, D-08 |
| Energy drift `de<=De` | SC-28 | conditional on the drift theorem, D-08 |
| Margin scaling `Ds^2 S^3 K=432Gm3^2rho^4` | SC-29, SC-30 | exact algebra; the phrase "falls like `S^(-3/2)`" is D-21 |
| `abs(s(t))^2` from the launch spin | SC-31 to SC-33 | order only; the physical `st` reading is D-01/D-08 |
| `g(r)<=g(d)` and the gap conclusion `r12>d` | SC-35 to SC-39 | exact algebra and order; the chain from `J1` is D-01 |
| Kepler sharpness `g(x)=kappa x(2-x/a)` | SC-40 | exact identity only; the pericentre reading is D-22 |
| Far gaps via the launch test alone (`r13,r23>=14rho0`) | SC-41, SC-44 | exact order, no nearest-pair upgrade |
| Far gaps as stated (`r13,r23>=15rho0>d`) | SC-42, SC-43, SC-45 | exact order, conditional on `r12<=rho0` from the pair-stays-nearest step (D-04) |
| Pair `(1,2)` nearest at one time | SC-46 | order only; "stays nearest for all times" is D-04 |
| Return to `S` at a finite time, or for ever | none | the excursion, `t_f`, and first failure are D-09 |
| Grazing band (a launch failing test 2 or 3) | none | the named `sorry`; D-10 |
| Exact example of part 4 | none | instance / numerical evidence; D-11 |
| `report` prints and square roots with error bounds | none | numerical evidence; D-12 |
| Old S1-flow, `S*`-lower, S1-slab, cell cover, S1-box | none | superseded/ill-posed, external analysis; D-19 |

No case of the child's claim is omitted: each case is either an eligible row above or its
non-mechanical part appears in DROPPED with its reason.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D-01 | J1, the inner-pair vector calculus: `q''=-kappa q/r^3+T`, `s'=q x T`, `eps'=u.T`, `abs(s)<=r abs(u)`, `abs(u)^2=2eps+2kappa/r` | unproved read-only join (the child lists it as a hand join). Standard dynamics, not finite algebra; only its scalar consequences are kept where stated as antecedents |
| D-02 | J2, the tidal bound `abs(T)<=2Gm3 r/z^3` by the mean value theorem, and the geometric reading `z>=R-r` for the segment | cited mean value theorem, `abs(D(z/abs(z)^3))=2/abs(z)^3`, and a geometric join; external analysis. SC-21 to SC-26 keep only the scalar order from the stated `z>=R-r` |
| D-03 | J3 and every `lasts` rate theorem: `going_out_...`, `coming_in_...`, `R_prime_plus_half_K_...`, `int_dt_over_R_cubed_is_at_most_int_dt_over_R_squared_over_S`; the `Phi` invariant and `int dt/R^2`, `int dt/R^3` as accumulated integrals | differential-invariant rule over motion rates plus integration of rates (FTC2-adjacent, `A06`); the rates are the physical joins J1/J5/J6; external analysis. Only the scalar consequences are kept (SC-13 to SC-20) |
| D-04 | J4, the pair stays nearest: the set `{r12<=2rho0}` is open and closed in `[0,t_f]`, hence all of it; the first-failure argument that bounds the whole excursion | connectedness of an interval, continuity, and a topological case argument; external analysis. SC-41 to SC-46 keep only the pointwise arithmetic |
| D-05 | J5, "the unknowns of one theorem stand for the same quantity in the next one" | unproved read-only join; no program checks the identification |
| D-06 | J6, the `fact_what_is_left` inputs: `-3K/(2R^2)<=R''<=-K/(2R^2)` for `R>=S1`, nearest gap `<=rho0`, `abs(v_i)+abs(v_j)<=vm` | read-only join to `fact_what_is_left`; the last is the middle line of a proof, not a stated theorem; the ODE bounds are external analysis. Used only as explicit antecedents |
| D-07 | the `lasts` spin and energy drift theorems `the_spin_drifts_...`, `the_energy_drifts_...`, and the rate bounds `abs(s')<=3Gm3rho^2/R^3`, `abs(eps')<=3Gm3rho vm/R^3` | J1 and J3 joins plus rate integration; external analysis. Only the scalar `ds<=Ds`, `de<=De` steps are kept (SC-27, SC-28) |
| D-08 | existence of `t_f`, the "work on `[0,t_f]`" reduction, and the closing argument that `t_f` is the end of the excursion or infinity | supremum/first-failure/continuity argument; external real analysis, no finite step |
| D-09 | the physical chain from the flow to `s2<=g(r)` and `abs(s(t))` staying above the launch value | rests on J1, J4, D-07 and D-08; read joins and external analysis. Only SC-31 to SC-39 (the scalar implication) are kept |
| D-10 | the grazing band: `launches_in_the_grazing_band`, `sorry("grazing_launch_band_outside_the_spin_margin")`, any launch failing test 2 or 3 | the child's one named `sorry`; an open dynamical claim, no finite algebra, and the note-87 sign quote is D-13 |
| D-11 | the exact example of part 4: the launch `(1,1,1,1,1/10,13000,...)`, every `assert`, and the claim that the test is non-empty | instance/numerical evidence; decides no general obligation. The exact rational arithmetic is an evaluation, not a proof of the claim |
| D-12 | the printed numbers `S1=12593.5`, `Delta_s=0.00112...`, `Delta_eps=0.00147...`, `margin=1.577...`, and `sqrt` with error bounds | float/error-bound numerical evidence; not a proof |
| D-13 | `notes/87-b-grazing.md` and its averaged-sign remark (a hit can follow a grazing launch) | cited source, explicitly not read by the child; nothing rests on it |
| D-14 | `fact_what_is_left.totum.py` and its vector-calculus docstrings as a source | read dependency; the probe bounds are D-06 and the vector calculus is D-01 |
| D-15 | `A06`, the definite-integral/FTC2 rule, and every step that turns a rate bound into an integral bound | explicitly ineligible by the round rule |
| D-16 | `A15`, the symbolic-trigonometry rule, and any trigonometric atom | explicitly ineligible by the round rule; the child has none, but no route may import one |
| D-17 | wave-integral composition | explicitly ineligible by the round rule |
| D-18 | the as-given statement's faults (b)-(e): units of `10^12`; order `10^17` inner turns; the apex hand-off hole; the strict interval margin | unit remark, an unproved estimate, and external interval/Taylor-model analysis; not implications. Fault (a) is kept only as SC-07 |
| D-19 | the old sub-statements S1-flow, `S*`-lower, S1-slab, S1-box, S1-pair, and the cell cover of `[S1,S*]`; validated interval integration and Taylor models | superseded by S1-margin; interval arithmetic and Taylor-model validation are external analysis (Lohner/Makino-Berz/Tucker-type), and the plan is ill-posed (D-18) |
| D-20 | "the margin falls like `S^(-3/2)`" as an asymptotic claim, and "the constants are not optimal" | order-scaling remark, not a finite implication; the exact identities behind it are SC-29 and SC-30 |
| D-21 | the Kepler pericentre reading: `d<=a` and `g(d)>0` iff the pericentre is beyond `d`; `g(d)=kappa d(2-d/a)` as an orbit statement | cited textbook dynamics (vis-viva, apsides). Only the algebraic identity SC-40 is kept, with no orbit reading |
| D-22 | "what this removes from the old reduction" and the node-M margin suggestions | scope/strategy statements, not obligations; they name what is not proved |
| D-23 | `the_end_state.totum.py`, `what_could_be_kept_map.py`, `notes/89`, and any other unread source | not read; nothing in the ledger rests on them |
| D-24 | "no interval integration is needed" and the verdict that the proof is complete on J1-J6 | proof-strategy and status statements; they assert closure, which this ledger does not |
| D-25 | every float, `report`, seeded-random, grid, or CSV computation in the child | numerical evidence; decides nothing |

## Boundary

This ledger is a mechanical decomposition, not a proof of `S1`. It does not prove that any gap
stays at least `d` along a flow, does not prove the pair stays nearest, does not close the
grazing band, and does not close `S1`. Every eligible row is one exact implication; every piece
that needs `A06`, `A15`, wave-integral composition, a cited source, an unproved read-only join,
external analysis, or numerical evidence is named in DROPPED. The child's corrected theorem
stays **proved-conditional on J1-J6** with its named `sorry`; `--sorries` on
`general_theorem.totum.py` is unchanged, and the sole parent `sorry` remains
`what_is_left_is_open`.
