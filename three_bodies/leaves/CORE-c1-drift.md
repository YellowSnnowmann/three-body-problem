# Core c1-drift: a margin common to every trip, judged

This note judges round 3 on core problem c1-drift (ROUND2 hard core 1, "drift and margin
uniformity"). It reads the 15 leaves `c1-*` in this folder and edits nothing else. No program was
run for this note, and no web search was made. Run counts and verdicts are the ones the leaves and
their reviewers report.

What I read for this note:

- In full or in their key sections: `c1-b4` (sections 0 to 3, 7, 9), `c1-b5` (sections 0, 4 to 9),
  `c1-b6` (sections 0, 4), `c1-a2` (sections 1, 2, 6, 7), `c1-a3` (header, section 0), `c1-c4`
  (header, status), `c1-c5` (header, sections 8, 9), `c1-b1` (section 8, the polar remark),
  `c2-m1-c2` section 6 (the cone argument), ROUND2 "What remains, ranked".
- From their summaries and reviews only: `c1-a1`, `c1-a4`, `c1-b2`, `c1-b3`, `c1-c1`, `c1-c2`,
  `c1-c3`.
- Outside sources: none read by me. Every paper named below (GMPS, FHL, Herman, Moser) is as the
  leaves report it. Nothing in this note rests on a paper's wording.

Joins made by reading in this note (no program checks them): the synthesis in section 4.1, and the
two judge's remarks in sections 4.3 and 4.4, are mine and are hand arguments, not checked.

## 1. The core statement

Data. `G = 1`, rational masses, `E < 0`, hit distance `d > 0`, an exact start `x`. Assume:
(i) from some trip on the orbit is in node M1: infinitely many launches `t_n` (outward crossings of
`R = S`), with the same nearest pair `{i, j}` and far body `k` at every launch; (ii) NOHIT(d) on
every safe prefix; (iii) at launch `n` the pair semi-axis is in `[a_lo, a_hi]`, `d <= a_lo`.

Margins. `u_n = E_pair - E` at the `n`-th far turn. `J_n = |s|^2 - 2 kappa d + kappa d^2/a` at
launch `n`. Exactly `J = (kappa/a)(q - d)(Q - d)`, so `J >= 0` iff the osculating pericentre `q >= d`.

c1 asks for `S >= S_0`, `u_* > 0`, `j_* > 0`, depending on `x` but not on `n`, with `u_n >= u_*` and
`J_n >= j_*` for all `n`, and a finite checkable reason. Or a proof that for some rational `x` in M1
none exist, or that no certificate of a named kind gives them.

By `r2-g1-drift-uniform-S-star`, `J_n >= j_*` at launch already gives the one-excursion floors. So c1
is the demand for a fresh `j_*` at every launch, never inherited.

## 2. Strategies and how far each got

### A. The margin is compactness

| Leaf | Verdict | What it gives |
| --- | --- | --- |
| a1 launch J from a strict gap floor | proved (hand, 2 named sorries shown in the md), sound-with-fixes | If every pair gap over the next inner period is `>= d + delta`, then `J(launch) >= kappa (1 - d/a_lo)(delta - C_T S^-3)`, with explicit `C_T = (512/9) m_k a_hi d^3 (cosh z - 1)/kappa`, `z = 2 pi sqrt2 (a_hi/d)^(3/2)`. Error `S^-3`, one inner period only. `S_0` must depend on `delta`. Converse: `J >= j` gives the floor over the period. |
| a2 margin iff bounded with strict floor | proved-conditional (DR, J-peri), sound-with-fixes | Under START(S) and RET(S), for `S >= S_0(j_*)`: (u, J and a compact-phase floor) iff (sup diam `< inf` and inf gap `> d`). Explicit `u_* = (275/686) B_min/D`, `j_* = kappa (delta/2)^2/a_hi`. The compact-phase floor is **not** implied by the launch margins. |
| a3 failure set O, P or T_d | proved-conditional (5 named sorries), sound-with-fixes | The answer depends on which margin. With the floor (UM): fails iff `x` in O, P or `T_d`. With the turn margin and "no last leg" only (UM'): fails iff O or P; `T_d` has a margin. `x in T_d` iff `omega(x)` is compact and meets `{gap = d}`. |
| a4 T_d has no open certificate | proved-conditional, sound-with-fixes | Unconditional in spirit, and the cleanest result of the round. The flow scaling `s_lam(q, v) = (lam q, lam^(-1/2) v)` gives `mu(s_lam x) = lam mu(x)`. At `x in T_d`, `lam < 1` hits and `lam > 1` is bounded with strict floor `lam d`. So no open test is sound for HIT, NOHIT, B_strict or `T_d` at any point of `T_d`, and `T_d` has empty interior. No derivative hypothesis is needed. `T_d` is non-empty (elliptic Lagrange orbits), but that example is **not in M1**. Rational points of `T_d` are not decided. |

How far A got. The "which mechanism" question is closed. A margin uniform in `n` is not a drift
estimate. It is bounded diameter plus a strict gap floor, read off by compactness, the turn sandwich
and a one-period tide bound, with no sum over trips. The per-trip loss `C S^-3/2` of K1 limits only
certificates that carry the margin from trip to trip, and none needs to. The open input is moved, not
removed: DR (exponent 3/2) and J-peri stay named sorries in a2.

### B. Exact invariant objects in the spatial isosceles family

| Leaf | Verdict | What it gives |
| --- | --- | --- |
| b1 subspace invariant and rational | proved-conditional, sound-with-fixes | Invariance holds iff `m1 = m2`. Reduced 2-dof equations in physical time, rational. Dictionary to Hu et al. Corrections: the `z` scale `sqrt(kappa)` is irrational; the floor chain needs `h < 0`. |
| b2 exact gap floor from integrals | proved-conditional, sound-with-fixes | Pair spin equals `L` for all time. `r >= r_min` (root of a Hill quadratic). Every gap `>= r_min/2`, sharp. NOHIT(d) for all time on the whole level iff two exact signs. `J_n >= j_*` **not** shown; `j_*` cannot depend on masses, `d`, `E` alone. |
| b3 u-margin iff z bounded | proved-conditional, sound | As posed false: an exact escaping isosceles start at `E < 0` has a vacuous margin and infinite diameter. Corrected: sup `|zeta| < inf` iff bounded diameter iff RETURN plus a uniform turn margin. Pair radius `c^2/(4 m Pi) <= r <= Pi/e` for all time. Hill bound: for `E < -m^5/(4c^2)`, `zeta` is bounded by the integrals. |
| b4 section map, twist near escape | reduced, escalated | Section transverse on the open disc `D`; `P = Q^2`, area preserving. **Theorem A**: for `kappa = varpi^2 abs(E) > 1/4`, `u >= abs(E) - 1/(4 varpi^2) > 0` on every orbit for all time, no KAM, no drift. **Theorem B**: for `kappa < 1/4`, `P` is undefined on a non-empty open set; exact rational escape witness. The Kepler-map claim (3) is ill-posed; uniform `C^1` control near `w = 0` is open and false where the kick is large. |
| b5 certified circle encloses start | reduced, escalated | **Theorem V** (modulo Jordan-Brouwer and joins): an invariant Jordan curve `Gamma` of `P`, plus two certified escape witnesses on its far side, bound `abs(zeta) <= Z_T` for all time on the near side, with `u >= 2 alpha/sqrt(r+^2 + Z_T^2)` at every turn. The KAM existence step is a named sorry. **No instance certified.** |
| b6 coverage limits | proved-conditional, sound-with-fixes | Four kinds of start: H (Hill-bounded, `E < E*(L)`), A (circle-decided), X (escape found), U (the rest). U is **closed** and non-empty for `E* < E < 0`, not open. Measure zero (6 of 12 dimensions). Nothing for asymmetric data. |

How far B got. Three leaves (b3 T4, b4 Theorem A, b6 set H) found the same fact independently: below
the pair threshold `E < E*(L)` (equivalently `kappa > 1/4`), the integrals alone give a turn margin
`u_* = E* - E` and a gap floor for every orbit, for all time. That is a positive answer to the
u-part of c1 on an exactly decidable rational class, with no KAM. Above the threshold the margin needs
a certified circle, and none was produced.

### C. Impossibility and the counterexample side

| Leaf | Verdict | What it gives |
| --- | --- | --- |
| c1 real M1 orbits without a u-margin | proved-conditional (GMPS Thm 1.3 as a sorry), sound-with-fixes | A planar future-oscillatory orbit with `m0 != m1` and its pair in an annulus `c <= gap <= 2c` is M1 in the repo's sense through `S1`, and `u_n <= 1.006 B/R_n -> 0` along a subsequence. The all-forward-time annulus is not in GMPS's statements, so it is a join. |
| c2 finite-horizon rules defeated near a horseshoe | reduced, escalated | Corrected to Theorem F: a rule that reads names (rational approximations) and halts. Use principle proved. A rule sound for real starts rejects every cell meeting the GMPS set `X`, so it is incomplete there. Rational starts of fate O in every cell (S-Q) open. |
| c3 tori cannot trap in the 4D section | proved-conditional, sound-with-fixes | A closed family of 2-tori with **zero-dimensional index set** has dim `<= 2` and separates no connected open set of the 4D section. "Any closed union of tori" is false (an arc of tori has dim 3 and separates). Extends K5 Prop N. |
| c4 margin procedure decides B on M1 | reduced, escalated | A total correct margin procedure on M1+ is a decision of B_strict. It does not separate O from P. c1, TD and MOD are each **independent** of five soft flow properties P1 to P5 (abstract models A, B, C). Any proof or refutation must use more of the Newtonian flow. |
| c5 local Herman implies no open certificate | reduced, escalated | An open sound certificate accepts `x` iff `x in int B` (Theorem 1). Under J-SEC, J-WIN, J-LS+: `int B` misses `cl(W^s(X))`. The neighbourhood statement as posed is equivalent to "no point of `X` is a limit of `int B`" (Theorem 6), open. |

How far C got. The negative side is now a set of precise "no open method" theorems: c1-c4 Theorem 1
(c1 = deciding B_strict), c1-c5 Theorem 1 (open acceptance = interior of B), c1-a4 (no open test at
`T_d`), c1-c3 (zero-dimensional torus families do not separate), c1-c2 (finite rules fail near `X`).
The only real counterexample (c1-c1) is for real starts and rests on GMPS statements plus a join.

## 3. Refutations and corrected claims

No leaf refutes c1 itself. Corrections, by leaf:

1. **a1.** `S_0` must depend on the floor `delta`: `S_0 >= (2 C_T/eps)^(1/3)`.
2. **a2.** `S` cannot be an existential; it must be `S >= S_0(j_*)` with `j_*` chosen first.
   "Infinitely many launches" depends on `S`; the right hypothesis is RET(S). START(S) was missed.
   `J` at launch is osculating and the floor is actual, so (ii) => (i-b) needs DR and J-peri.
3. **a3.** "No margin iff O, P or `T_d`" is false for the turn margin alone; true for UM. A launch
   must be any time with `R >= S1`, `R' > 0`, else a P start beyond `S1` is vacuously a margin.
4. **a4.** The non-degenerate derivative hypothesis is neither needed nor sufficient; the scaling
   law replaces it. Under "hit means gap `<= d`" the Lagrange example is HIT, not `T_d`.
5. **b1.** `z` scale irrational; floor chain needs `h < 0`.
6. **b2.** Constants were unit-dependent; `c_iso = 1/2` in `r`, sharp; `j_*` must depend on `L`.
7. **b3.** The lemma without RETURN is false: exact escaping isosceles start at `E < 0`.
8. **b4.** Claim (3) is ill-posed and partly false. `P` is a global map on `D` only for `kappa > 1/4`.
9. **b5.** `Z(Gamma)` must be the max over the swept torus `T` (on `Gamma`, `zeta = 0`). The escape
   end must be certified by two witnesses. Three earlier objections withdrawn.
10. **b6.** The undecided rest U is closed, not open.
11. **c1.** "A suitable section" replaced by the repo's `S1`; the annulus regime for all forward time
    is not in GMPS's statements.
12. **c2.** Four ill-posed points, including "exact data of `x`" (a rule with it computes anything).
13. **c3.** "Any closed union of 2-tori has dim `<= 2`" is false.
14. **c4.** The posed equivalence with the full B/O/P split is false (O vs P not separated).
15. **c5.** Round 1's "X misses `int B`" is strictly weaker than the posed neighbourhood statement.

Against the plan. The plan's reformulation "margins fail exactly on O, P, `T_d`" needs a3's
qualification. Strategy B's slogan "the u-margin comes from an invariant circle" is too narrow below
the pair threshold, where integrals alone give it (b4 Theorem A, b6 set H).

Stale cross-references. a2 says c1-a1 is not in the repo; b2 says c1-b1 is not in the repo. Both
exist now. a2 used c2-m1-a1 instead; b2 could not state `j_*` exactly. Nothing breaks; these should
be relinked when next touched.

## 4. Did the core move?

Strictly: **c1 is not answered for any asymmetric rational start, in either direction.** No rational
start in M1 outside the isosceles family has a certified uniform margin, and none has a proof that
none exists.

### 4.1 What moved

- **The core changed its nature.** With a2 and a3, c1 is no longer a drift problem. Under RET and
  M1, a certificate of c1 (with the compact-phase floor) is exactly a certificate of B_strict. With
  c4, a total margin procedure on M1+ is a decision of B_strict. So c1, as a hard core, is the
  B-certification problem of hard core 4 restricted to M1, plus the compact floor of hard core 5.
  It is not a separate problem. This is a recommendation for ROUND2/LEAF_B, not applied here.
- **Judge's synthesis (hand, not checked).** For c1 exactly as posed (u and J only, no compact-phase
  floor), the failure set is O, P, and the part `T_d^exc` of `T_d` whose gap tends to `d` along
  excursions. Reason: by a1's converse, `J_n -> 0` iff the excursion gaps tend to `d`; by a2 item 3,
  near-`d` gaps in compact phases do not touch `J`. Whether `T_d^exc` meets M1 is unknown.
- **The tangency class is fully obstructed.** a4's scaling argument is the strongest clean result:
  no open certificate works at any point of `T_d`. It is exact and needs no estimate.
- **Open methods are ruled out on large sets.** c5 Theorem 1, c4 Theorem 1 and c3 say that wherever
  `int B` is empty (and, under GMPS joins, on `cl(W^s(X))`), only a non-open, exact certificate can
  work. c4's models show that no argument using only P1 to P5 can decide c1 either way.

### 4.2 What did not move

- The DR exponent and J-peri (a2), and the compact floor (hard core 5), stay open.
- The negative side for rational starts. c1-c1 is about real starts, conditional on GMPS statements
  plus an all-time annulus join. c2's rational fate-O starts (S-Q) are open.
- No invariant circle was certified anywhere (b5 K3: "no run exists").

### 4.3 Strategy B lives in the polar band (judge's observation)

The spatial isosceles family has the third body on the pair's spin axis. By the cone argument of
`c2-m1-c2` section 6, every state with nonzero pair spin has `Theta = 0`, so the whole family lies
in `Z_delta` for every `delta`. b1 section 8 says the same ("the polar configuration of subtree H").
So every positive result of strategy B is a result inside subtree H's domain. It does not touch c1
outside the band. Whoever owns H should be given b2, b3 T4, b4 Theorem A and b6.

### 4.4 Strategy B in regime B is aimed at the wrong orbits (judge's observation)

b4 L6 and the b5 float collar put invariant circles next to the Euler orbit `dD`. There the third
body stays near the pair's plane: b5's float table has `max abs(zeta)` between 0.29 and 0.80 while
`r` reaches 2.48. Such orbits never reach `R = S >= S_0 >= 12 a_hi`, and at those heights `{1,2}` is
not even the nearest pair (b1: needs `3 r^2 < kappa^2 z^2`). They are not M1. So L6 and Theorem V as
instantiated give margins to orbits that c1 does not ask about. The M1 orbits of the family are those
with large `abs(zeta)` turns, that is `w = -u` near 0, which is where b4 places the stochastic layer.

### 4.5 The positive side in regime A is real but possibly vacuous (judge's remark, hand)

In b4's units (`m1 = m2 = 1`, `m3 = alpha`, `varpi = Lz`, `E* = -1/(4 varpi^2)`), for `E < E*`:

- `u_n >= u_* = E* - E` at every turn (b4 Theorem A).
- **J-margin, unchecked sketch.** The pair's relative specific angular momentum is `h = 2 varpi`,
  conserved (b2: pair spin equals `L`), and `kappa = 2`. The osculating semi-latus rectum is
  `p = h^2/kappa = 2 varpi^2`, so `q = p/(1 + e) > varpi^2` whenever the pair is bound. At a launch
  `H_b <= E + 2 alpha/S < 0` for `S > 2 alpha/abs(E)`, so `a <= a_hi = 1/(abs(E) - 2 alpha/S)`. With
  `Q >= q`, `J_n >= (kappa/a_hi)(varpi^2 - d)^2 > 0` whenever `varpi^2 > d`. This answers b2's "J not
  shown" without an eccentricity floor. It should be checked and added to b2.

So c1 holds, with explicit constants, for every rational isosceles start with `E < E*` and
`varpi^2 > d`, **provided** the orbit is in M1. Whether any such orbit is in M1 is not shown. At a
turn `rho = 2 alpha/u`, and `u = (H_b - E*) + (E* - E)`. So a turn reaches `S_0` iff the pair
excitation `H_b - E*` is at most `2 alpha/S_0 - (E* - E)`. M1 needs this infinitely often: the pair
must stay nearly circular. That is itself a trapping statement.

In one line: the drift framing is dead and c1 is now B_strict certification on M1; the only positive
instances are symmetric, inside the polar band, and not yet shown to be in M1; the negative side
holds for real starts only, conditionally.

## 5. Open joins, collected

- **DR** (exponent 3/2, uniform in B) and **J-peri** (a2). The compact-phase floor (hard core 5).
- **c1-a2-T / Prop 5 of a3**: answered by a4 for open certificates at `T_d`; `T_d` meeting M1, and
  rational points of `T_d`, open.
- **Isosceles**: KAM existence (FHL, `n = 1`) and the complex validated flow (b5 K1, K2); Jordan-
  Brouwer (b5 KJB); L2b, L3, L5 (b4); `kappa = 1/4` open.
- **GMPS**: Thm 1.3 and 1.4 as sorries, the all-time annulus (c1), S-top, S-H1 to S-H3, S-E, S-Q
  (c2), J-SEC, J-WIN, J-LS+ (c5). These overlap U and LS of `CORE-c2-m1.md`.
- **c4**: MOD and TD; and the Turing-embedding question UM of r2-g9.
- **c5**: `no_point_of_X_is_a_limit_of_interior_of_B`.
- **c3**: S-R1 (a closed invariant codimension-1 set), S-CLOSURE, S-SPATIAL.

## 6. The single most promising next step

For asymmetric starts no step within reach was found. The open sets where an open certificate could
work are exactly `int B` (c5), and whether `int B` meets M1 outside the band is a local form of
Herman's question. So the step below is the one that can produce a theorem now: the **first rational
start that is provably in M1 and has certified uniform margins**. It shows the positive side of c1 is
not vacuous, and it moves strategy B from the Euler orbit (not M1) to the orbits c1 is about.

Precise statement (proposed lemma `c1-b7-nearly-circular-pair-traps-M1-starts`):

> Units of c1-b4: `G = 1`, `m1 = m2 = 1`, `m3 = alpha`, `varpi = Lz > 0`, `E* = -1/(4 varpi^2)`.
> Take rational `alpha`, `varpi`, `d` with `varpi^2 > d`, and `E < E*` with
> `delta_E = E* - E < 2 alpha/S_0`, where `S_0 = S_0(d, j_*)` is the radius of c1-a1 for
> `j_* = (2/a_hi)(varpi^2 - d)^2`. Let `x_c` be the reversible fixed point of the half map `Q` on
> `{p_r = 0}` near the circular-pair point `(r, p_r) = (varpi^2, 0)` of the section `D`.
>
> Show, by validated flow and exact rational checks:
> (a) `x_c` exists in an explicit box (one-dimensional shooting with the reversor `SR`);
> (b) an invariant circle `Gamma` of `Q` around `x_c` exists (FHL `n = 1`, b5 Theorem K, or Moser
>     twist from elliptic multipliers plus a nonzero first Birkhoff coefficient);
> (c) on the closed disc bounded by `Gamma` (a tube check as in b5 section 5), every next turn has
>     pair excitation `H_b - E* < 2 alpha/S_0 - delta_E`, and `3 r^2 < kappa^2 zeta^2` there.
>
> Conclusion: every rational start inside `Gamma` (b5's inside test) is in M1 with infinitely many
> launches through `S_0`, and for all `n`: `u_n >= delta_E` and `J_n >= j_*`.
>
> Or show that for every rational `(alpha, varpi, E)` in a stated box, `x_c` is hyperbolic or the
> chaos border of b4 L5 exceeds `2 alpha/S_0`. Then circles cannot make c1's positive side
> non-vacuous even in this 2-dof family.

Why this is the right try. As `alpha -> 0` with the pair circular, the family is the circular
Sitnikov problem, which is integrable (a test body on the axis of a fixed circular pair); this is a
guess from the reduced Hamiltonian, not a cited result. So for small rational `alpha` the region near
`x_c` should be near-integrable even at large heights, and b4's kick, which made the near-escape twist
route fail, should be `O(alpha)`. In regime A the margins are already free (section 4.5), so the only
work is the trap. Caveats: it is measure zero, it lies in the polar band (coordinate with subtree H),
and it says nothing about asymmetric starts.

The structural step to take alongside it: retire c1 as a separate hard core. Merge it into hard core
4 (certify B_strict per start, restricted to M1) and hard core 5 (the compact floor), with a4, c4
Theorem 1 and c5 Theorem 1 as the stated reasons.

## 7. Checks

Not run for this note: ruff, pytest, `chemlean --sorries` on `general_theorem.chem.py`, or any leaf
program. This note changes no program, so the sorry list of `general_theorem.chem.py` is unchanged.
