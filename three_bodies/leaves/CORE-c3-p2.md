# Core c3-p2: exact equality in P2, judged

This note judges round 3 on core problem c3-p2 (ROUND2 hard core 3, "exact equality in P2"). It
reads the 15 leaves `c3-p2-*` in this folder and edits nothing else. No program was run for this
note, and no web search was made. Run counts and verdicts are the ones the leaves and their
reviewers report.

What I read for this note:

- `LEAF_B.md`, nodes P1 to P3. `ROUND2.md`, section g5-p2 and the hard-core list.
- In full: `c3-p2-s1-l3`.
- In their key sections: `c3-p2-s1-l1` (header, joins), `c3-p2-s1-l4` (header, sections 8 to 10),
  `c3-p2-s1-l5` (header, sections 0, 4 to 6), `c3-p2-s2-l3` (header), `c3-p2-s2-l5` (header,
  section 11), `c3-p2-s2-l6` (header, sections 3, 9), `c3-p2-s3-l3` (header, sections 4, 8),
  `c3-p2-s3-l4` (header, sections 8, 9).
- From their summaries and reviews only: `s1-l2`, `s2-l1`, `s2-l2`, `s2-l4`, `s3-l1`, `s3-l2`.
- Outside sources: none read by me. Every paper named below (McGehee, BFM, GMPS, BJST, Pila-Wilkie,
  van der Hoeven, Graca-Zhong) is as the leaves report it. Nothing in this note rests on a paper.

Joins made by reading in this note (no program checks them): the cross-leaf conflicts in section 3
(items 16 to 18), and the judgements of sections 4 and 6. They are mine and are hand arguments.

Review state. Six leaves passed an independent check with verdict sound-with-fixes: s1-l2, s2-l1,
s2-l2, s2-l4, s3-l1, s3-l2. The other nine are **reduced** and have no checker verdict. That
includes s1-l1, the analytic engine of strategy S1: its Opus retry was cancelled, so its row is the
Sonnet result and nobody has reviewed it.

## 1. The core statement

Setting of `general_theorem.totum.py`. Positive rational masses, `G = 1`, `E < 0`, NOHIT on the whole
future, any choice of far body. A start `x0` in `Q^n` has kind P when one body leaves with
`R -> infinity` and `R' -> 0`, and the other two stay a bound pair that never hits (Chazy's
parabolic-elliptic final motion). Let `W` be the set of such starts. It is the global stable set of
parabolic infinity, which is a family of periodic orbits, not of fixed points.

At a section `R = S >= S0`, on the compact family of note 16, `W` meets the section in
`Sigma = {Delta = 0}`, the graph `v = v*(d; S)`. This rests on H16 and J1 to J9 (note 16 is a hand
proof under review). `Sigma` is `C^1`, has empty interior, and is null.

Two questions.

- **(Q1) Existence.** Is `Z = W ∩ Q^n` empty? The section case is `Z_sec`, the rational section
  states on `Sigma` with `S` rational. `Z_sec` non-empty implies `Z` non-empty, not the converse:
  a rational start can reach `Sigma` only at a later, irrational crossing.
- **(Q2) Certificate.** If `Z` is non-empty, is there a computable relation `C(x, w)` that is sound
  (`C(x, w)` implies `x` in `W`) and complete on `Z`?

Logical form. "x not in Sigma" is `Sigma^0_1` per instance (the open searches). Globally, `x` in `W`
iff some outward crossing lies in the family with `Delta = 0`. So `Z` is `Sigma^0_2` and, with the
searches we have, semi-decidable from neither side.

LEAF_B's P2 row says: narrow brackets do not prove equality. Round 2 proved that no open test can
(r2-g5-p2-no-open-certificate). The core was left at that.

## 2. Strategies and how far each got

### S1. Gap ladder on the final leg

Idea: expand the critical value of `D = S F(0) = S w - 2K` in powers of `S^(-1/2)`, show the
coefficients are algebraic of controlled height, and use Liouville to exclude rational states.

| Leaf | Status | What it gives |
| --- | --- | --- |
| l1 critical-energy expansion | reduced, **unreviewed** | Exact identity `(mu_out/2) F(0) = E_in(inf) - E_in(0) - W(0)`. Expansion `Phi = sum_{k>=4} d_k S^(-k/2) + rho_N`. Closed form of `d_4` (circular 1:3 binary: `9/16` in `S F` units, `+3/64` in e0 units). `d_5 = 0`. No `log S`. The inner phase first enters at order 7, by a boundary term at `t = 0`. Every `d_k` lies in `Q(m)[sqrt(2K), 1/nu]`. Rests on NF_N (finite-order normal form with a remainder on the infinite horizon) and CHART (regularity at zero eccentricity). 25 theorems, 2 sorries. |
| l2 coefficients have small height | proved-conditional, sound-with-fixes | Regularise first (Levi-Civita or KS), then average. Then `d_k = R_k(x, r0) sqrt(2K)^(k mod 2)` with `R_k` a fixed rational function over Q. The number of square roots does not grow with `k`. On J-SCHEME (l1's NF_N in the regularised chart), J-OUTER, HEIGHT. 27 theorems, 3 sorries. |
| l3 Liouville gap ladder | reduced | Proposition R (rung test, sign rule from Theorem A, no SIGN sorry). Off `D = 0`, higher rungs exclude nothing beyond Theorem D. **Descent** on `D = 0`: one rung at the first nonzero `d_{N*}` gives `S <= T(x') = (C_{N*}/abs(d_{N*}))^2`, free of the arithmetic of `S`. On EXPANSION and Liouville. 16 theorems, 3 sorries. |
| l4 exceptional variety | reduced | `a_5 = 0`. Through `a_6`: unequal masses give `C_circ ∪ C_ap` (codimension 3); equal masses give `{Q_2 = 0}` (codimension 2). `C_ap` has no rational point with `e > 0` (exact 2-descent, rank 0). On the multipole **means**: no datum has `Q_2 = Q_4 = Q_6 = Q_8 = 0`. That the ladder coefficients are these means is J-AV-high, which the leaf itself doubts. |
| l5 beyond-all-orders remainder | reduced | Prop. S: some secular coefficient is non-zero for every bound inner orbit. Prop. F: on each phase circle `V_inf` is finite. **Refutes** l4's "the circular magic angle dies at `a_8`" (section 3, item 5). Whether `V_inf` is empty is reduced to V-PH (finitely many phases per fibre). Whether a flat remainder lives on `V_inf` is BS-S, a borderline Watson case. |

How far S1 got. On rational first crossings with `S >= S0`, l3 gives, on EXPANSION, Theorem A and
Proposition W:

    Z_sec ∩ {S >= S0}  ⊂  {D != 0, S^2 <= C_F g}  ∪  {D = 0, S0 <= S <= T(x')}  ∪  {D = 0, x' in V_inf}.

Here `g` is the denominator of `D`. The first set is the generic case. It is Theorem D's leftover
and S1 adds nothing there. The new content is the second and third sets: on `D = 0` the ladder
bounds `S` by a quantity that depends on `x'` alone. No constant `C_N` is explicit, because NF_N is
a sorry. Every certificate S1 produces says "x is **not** in Sigma". None can certify equality.
Later outward legs (GL) are not reached at all.

### S2. Barrier: P2 is a separation problem

| Leaf | Status | What it gives |
| --- | --- | --- |
| l1 decidable iff computable separation | proved-conditional, sound-with-fixes | On rational section states with `v > 0`: `Z_sec` is decidable iff a computable `phi > 0` exists with `Delta != 0 => abs(Delta) >= phi`. Needs `Delta` to be a computable real (from the two c.e. open sets, J5). The global version needs a new join J6 (a computable modulus of `v*` in `d`). 8 theorems, 3 sorries. |
| l2 rational symmetry closure | proved-conditional, sound-with-fixes | `Z` is closed under the positive part of `G_Q` (Pythagorean rotations, scalings `lambda, mu > 0`, translations, boosts, equal-mass swaps). So `Z` is empty or infinite. `Z_sec(K, S)` is closed only under the subgroup that keeps the family. Planar orbit membership is decidable. 17 theorems, 4 sorries. |
| l3 monotonicity of `v*` in a push | reduced | H16 for the pushed field with the same constants, only `S0` larger (margins checked in exact fractions). **Strict monotonicity** of `eps -> v*_eps` by a two-shot comparison, with no variation equations. `C^1` in `eps` rests on one sorry, C1-eps. 18 theorems, 1 sorry. |
| l4 relativization barrier | proved-conditional, sound-with-fixes | Over an explicit class C of fields (axioms A1 to A4), membership of a fixed rational point in `Sigma(U_M)` is `Pi^0_1`-complete. For each consistent r.e. theory there is a field in C where membership is true and unprovable. **Not** for the Newtonian field. The reduction is N3's, moved to a fixed point and a varying field. |
| l5 algebraic certificate exhaustion | reduced | Theorem A (fibre saturation): an algebraic invariant `V` with `V ∩ U ⊂ W` contains whole stable manifolds over a `(d - 2)`-family of labels. Theorem B: impossible if a label carries a transversal homoclinic channel. So the lemma holds on the GMPS channel region (quoted facts J11 to J16). It is **false** in the decoupled model, so any proof must use the coupling, which GMPS find beyond all orders. Open: HC outside the GMPS regime. 36 theorems, 15 named sorries. |
| l6 honest D' | reduced | D' (the t2 dovetail) is sound on every output and halts on every hit and fast leaver with `E < 0`. Theorem R: a robust sound verifier accepts **no** start of P. Proposition E: "every sound D' diverges on Z" is the same statement as "Z has no rational start". Theorem L (=>): a uniform P-verifier gives `phi`. The converse is a sorry. |

How far S2 got. The certificate half (Q2) now has an exact shape. A complete scheme exists iff `Z`
is decidable iff a computable separation `phi` exists (S2-l1). No robust method can ever accept a
start of P (S2-l6 Theorem R). Any positive answer needs an exact closed condition. Algebraic
invariant sets cannot serve on the channel region (S2-l5). A structure-only argument cannot
decide membership over the class C (S2-l4). The barrier is about C, not about Newton's field. It
rests on axiom A3, and A3 for a real Newtonian deformation is only "reduced" (S2-l3, sorry C1-eps
for `C^1`; strict monotonicity is shown on H16).

### S3. Definability and counting (Pila-Wilkie)

| Leaf | Status | What it gives |
| --- | --- | --- |
| l1 `Sigma` real-analytic | proved-conditional, sound-with-fixes | On H16: `v*` is real-analytic on `int(D) x (S0', infinity)`. In theta-time the field has BFM shape (`N = M = 4`, `A_p = 4a > b_p = a`), after an analytic shear that kills the direction drift. Not analytic at `x = 0`. Rests on BFM Cor. 2.11 (proof unread), J2, J3. |
| l2 symmetry reduction over Q | proved-conditional, sound-with-fixes | Planar: an explicit map `pi` over Q (p and 35 quartics over N) whose fibres are `G`-orbits up to time reversal. Heights grow at most like `h^72`. `pi(Sigma ∩ box)` is definable in `R_an`, given AN. Spatial case open. |
| l3 no semialgebraic arcs | reduced | Theorem O: no arc along an orbit. Theorem I: an arc to infinity forces the ladder series to be algebraic along it. The proposed proof's main input is **false in the model** (section 3). Left: TRANSVERSE_CONE, DIV, DEF_INF. |
| l4 Pila-Wilkie sparsity | reduced | The unreduced count is **false** (at least `H/(256P)` points once one exists). Corrected Theorem 3: at most `c(eps, C) h^eps` G-orbits of rational starts per box `C`, given L1-AN, H-ARC (= l3's TRANSVERSE) and PW. One constant over all `S` needs SUM-DEF. No emptiness follows. |

How far S3 got. The chain AN (proved-conditional) -> reduction (proved-conditional, planar) ->
no arcs (reduced) -> count (reduced) stops at no-arcs. Even complete, it bounds the number of
rational points by `H^eps`. It cannot say there are none.

## 3. Refutations and corrected claims

No leaf refutes c3-p2 itself. Corrections, by leaf:

1. **s1-l1.** `F(0) = O(S^-3)`, so a sum from `k = 4` is right for `S F(0)`, not `F(0)`. The leading
   sign is `+3/64`, not `-3/64`. The coefficient field is `Q(m)[sqrt(2K), 1/nu]`, not `Q(m)`. In the
   eccentric-anomaly chart the coefficients are rational, not polynomial. `v` is not free.
2. **s1-l2.** `a_k` has no meaning until a convention is fixed. "sqrt(r_in)" should be `r0 = abs(q0)`.
   The number of square roots does not grow with `k`. "a_4 rational when abs(A) is rational" is vacuous.
3. **s1-l3.** The cone `{S^((N+1)/2) > C_N H^beta_N}` is **empty**, since `H >= S`. The set
   `V_N = {P_N = 0}` moves with `S` and is the wrong set. With a priori denominators, no rung
   beyond Theorem D excludes anything new; odd rungs never gain a power of `S`.
4. **s1-l4.** `a_5` is identically zero, so "not identically zero" is false. For equal masses the
   exceptional set through `a_6` has codimension 2, not 3.
5. **s1-l5.** The last implication points the wrong way: it bounds `S/a` from above. Round 1's
   "A = 0 on V_inf" was proved for a different series. **l4 section 7 is refuted:** with outer
   angular momentum `h != 0`, a torque term of the quadrupole enters at `S^-4`. There is an exact
   real point with `a_4 = ... = a_8 = 0` (circular inner orbit, `cos^2 i = 1/3`,
   `h^2 = 49/3456` in its units). So no uniform ladder order `<= 8` exists. Rational points of
   this family are not settled.
6. **s2-l1.** Halting of the searches is not enough; `Delta` must be a computable real. The global
   version hid an assumption (J6).
7. **s2-l2.** Negative `lambda` (velocity reversal) leaves `Z_sec`. `Z_sec(K, S)` is not closed under
   scalings. "No finite exception list unless `Z/G_Q` is finite" holds only for exception lists
   of the two defined kinds.
8. **s2-l3.** Wrong sign: an outward push **lowers** `v*`. A real-analytic `U` cannot be supported
   away from the compact phase. "Same `S0`" is false: `S0` grows, all other constants stay.
9. **s2-l4.** The sibling "l3" did not exist as a file; replaced by axioms A1 to A4. Bisection for
   `eps0` is impossible on computable reals; trisection with strict monotonicity (A3) is needed.
10. **s2-l5.** BP and NDL cannot prove it. The lemma is false without the tide. "S2-l1's separation
    is the unique route in the plane" is not earned.
11. **s2-l6.** "D' diverges on Z" is not a fact about procedures. For all sound D' it is the
    existence question itself (Proposition E).
12. **s3-l1.** Phase circles are not fixed points in `t`-time; the phase must be the time. The
    direction angle drifts at degree 4 and needs a shear. BFM is only `C^1` at `x = 0`. Interior of
    the family only. `S1` corrected to `max(S0, 4 rho^-2)`.
13. **s3-l2.** The graph clause is false: every `pi` over Q is invariant under time reversal, so
    `Sigma_red` is two-sheeted over the base, not a graph.
14. **s3-l3.** The input "a nonzero beyond-all-orders term" is false in the first-order model
    (s1-l5: the one-sided defect is the Borel sum of its series). No finite order of the ladder can
    show `v*` is not algebraic, since every `d_k` is algebraic in the start.
15. **s3-l4.** The unreduced count `c H^eps` is false for every `eps < 1`.

Cross-leaf conflicts (my reading; no program checks them):

16. **s1-l3 (C) leans on the refuted claim.** l3 hopes `N* <= 8` for unequal inner masses, from
    l4's "`a_8 != 0` on the circular magic angle". Item 5 removes that. The l5 family lies in
    `C_circ` for every mass ratio (`Q_3 = e Np G = 0` at `e = 0`), so it covers unequal masses too.
    l3 flagged the doubt itself ("if l4's `a_8` is the full coefficient"). It is not.
17. **s1-l4's uniform order is about means only.** l1 puts the first phase term at order 7, and l5
    puts a torque term at order 8. So J-AV-high fails as stated, and l4's Theorems E and U say
    nothing yet about the true ladder.
18. **l5's counterexample may lie outside H16.** l5 notes that the cancelling `h` puts the outer
    periapse inside the binary. The ladder is used only on `R >= S`, but H16's family (where
    `Sigma` is defined) may exclude such states. If it does, item 5 refutes l4 as algebra but not
    on the set c3-p2 is about. Nobody has checked which.

Against the plan. The plan's target (b), "no argument using only H16-type structure, analyticity
and computability can give `phi`", is proved only over the class C, and C's axiom A3 is not shown
for a Newtonian deformation. The plan's target (c) cannot give emptiness even if finished.

## 4. Did the core move?

Strictly: **No on existence. Partly on the certificate.** No rational start has been shown to have
a parabolic final escape. None has been shown not to have one, except on conditional regions. No
rational point of `Sigma` is known, and none is excluded in the generic case.

### 4.1 What moved

- **The certificate half (Q2) has an exact form.** `Z_sec` decidable iff computable `phi` exists
  (S2-l1). Robust verifiers never accept P (S2-l6 Theorem R), which upgrades round 2's "no open
  certificate" from sections to starts. "Every sound D' diverges on Z" is the existence question
  (Proposition E). So P2 cannot be closed by a better search. It needs an exact closed condition,
  or a proof that `Z` is empty.
- **One new conditional exclusion.** On `D = 0` (where Theorem D says nothing), the descent of
  s1-l3 excludes all `S > T(x')`, with no arithmetic of `S`. With l2, `T(x')` is polynomial in the
  height of `x'` for `N* <= 18`. This is conditional on NF_N and CHART, which are unreviewed sorries.
- **Structure of `Sigma`.** Real-analytic at finite `S` on H16 (s3-l1, reviewed). An explicit
  rational quotient by symmetries (s3-l2, reviewed). `Z` is empty or infinite (s2-l2, reviewed).
- **Dead routes, now with reasons.** No finite ladder order can show non-algebraicity (s3-l3
  Prop. F). A beyond-all-orders amplitude on `Sigma` is absent in the model (s1-l5). Algebraic
  invariant certificates fail on the GMPS channel region (s2-l5). Pila-Wilkie gives at most
  sparsity, never emptiness (s3-l4).

### 4.2 What did not move

- **The generic case.** `{D != 0, S^2 <= C_F g}`: is `w*(x', S)` ever rational? This is a
  transcendence question about one analytic function. No leaf touches it. It is where almost all
  rational states live.
- **Later legs (GL).** Every result above is about a rational state on its current outward leg with
  `R >= S0`. A rational start whose last leg comes after a return has an irrational crossing state.
  Nothing here reaches it. So even full success of S1 decides `Z_sec`, not `Z`.
- **The analytic base.** NF_N (l1) carries S1 and DIV of S3. H16 (note 16, under review) carries
  everything. BFM's proof (s3-l1) is unread.
- **The Newtonian barrier.** S2-l4 is a theorem about class C. It shows a method limit, not that
  the true problem is undecidable.

In one line: the round turned "equality cannot be certified by an open test" into "equality can be
certified iff a computable separation exists, and no robust test ever accepts P"; on existence it
added one conditional exclusion on `D = 0` and closed several routes, but the generic case and all
later legs are as open as before.

## 5. Open joins, collected

- **S1:** NF_N and CHART (l1); J-SCHEME, J-OUTER, HEIGHT (l2); EXPANSION, LIOUVILLE, OPEN = (A),
  (B), (C) (l3); J-AV, J-AV3, J-AV-high, L4b, L4c (l4); V-PH, H-IBP, BS-S, HG, the `k = 9, 10`
  rungs on the circular magic angle and their rational points (l5).
- **S2:** Post's theorem and J6 (l1); J-a, J-b, J-e and finiteness of `Z/G_Q` (l2); C1-eps (l3);
  A3 for a real Newtonian family (l4); HC outside GMPS, NI-axial (l5); J-Z, J-R, Theorem L (<=), the
  J-F wiring (l6).
- **S3:** BFM-I, J2, J3, J4 (l1); immersion, rational mates, spatial case (l2); TRANSVERSE_CONE,
  DIV, DEF_INF, TRANSPORT (l3); SUM-1, SUM-2, FLOW-T, S-PF, PW, OMIN (l4).
- **Everywhere:** H16 (note 16), GL (later preimages).
- **New from this note:** item 18 of section 3 (does l5's point lie in the H16 family?).

## 6. The single most promising next step

Nothing in reach decides existence. The generic case is a transcendence question, and later legs
have no heights. So the step below is the one that turns the round's best conditional result into
a theorem with numbers. It removes the sorry that five leaves share (s1-l1 NF_N, which s1-l3
calls EXPANSION, s1-l4 calls J-AV, s1-l5 calls H-IBP, s3-l3 uses for DIV), at the lowest order that
matters.

Proposed lemma `c3-p2-s1-l6-first-rung-with-explicit-remainder`:

> Assume H16 and J5 to J9, as in s1-l1. Let `K` be the compact family of note 16, and let
> `Phi(x', S)` be the critical value of `D = S w - 2K` at section data `x'` and radius `S >= S0`
> (s1-l3, section 1). Let `d_4(x')` be s1-l1's closed form
> `d_4 = (K mu a^2/(2m)) [1 - 6 abs(A)^2 - 3 (s.e)^2/(m a) + 15 (A.e)^2]`.
>
> Prove, with an explicit rational constant `C_5` (depending only on the masses and the box `K`):
>
>     abs(Phi(x', S) - d_4(x') S^-2)  <=  C_5 S^-3      for all x' in K, S >= S0.
>
> The order `S^-3` (not `S^(-5/2)`) uses `d_5 = 0`. The route is s1-l1's exact energy identity
> `(mu_out/2) F(0) = E_in(inf) - E_in(0) - W(0)`, plus a first-order adiabatic bound on the change
> of the inner action along the critical shot, integrated from `S` to infinity with the radial law
> of H16. No normal form beyond first order is needed. Check each constant in exact fractions in
> the program, as s2-l3 did for the margins of notes 15 and 16.

Consequence, by s1-l3's descent with `N* = 4` (proved there on EXPANSION): every rational section
state with `D = 0`, `d_4(x') != 0` and `S > C_5 / abs(d_4(x'))` is not in `Sigma`, and
`sign(Delta) = -sign(d_4)`. For the circular 1:3 binary in its plane (`d_4 = 9/16`) this is a
number: `S > 16 C_5 / 9`. With l2's L2a (`d_4` in `Q(r0)`, degree at most 2) it is explicit in the
height of `x'` for every `x'` off `{d_4 = 0}`.

Why this one. It is the only step that makes a c3-p2 statement unconditional modulo H16. It is
first order, so it avoids the divergence and Stokes questions of l5. It also gives the first test
of l1, which nobody has reviewed: the constant must reproduce `+3/64` and `9/16`. What it will not
do: decide the generic case `D != 0`, reach later legs, or say anything on `{d_4 = 0}`. Say so in
the leaf.

Alongside it, a cheap check: settle item 18 of section 3 (is l5's `a_4 = ... = a_8 = 0` point in the
H16 family?). If not, the ladder may have a uniform order on the set that matters after all.

## 7. Checks

Not run for this note: ruff, pytest, `totum --sorries` on `general_theorem.totum.py`, or any leaf
program. This note changes no program, so the sorry list of `general_theorem.totum.py` is unchanged.
s2-l6 reports that its own run of `general_theorem.totum.py --sorries` listed only
`what_is_left_is_open` (10 theorems, 1 on sorry, 9 on assumptions).
