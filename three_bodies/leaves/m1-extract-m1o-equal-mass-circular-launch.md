# m1-extract-m1o-equal-mass-circular-launch: mechanical micro-ledger

Date: 2026-12-14. Extract step for the child `m1o-equal-mass-circular-launch` under parent `M1`.
Read-only: this file is new, no leaf, program or ledger is edited, and no proof program is
written. It splits the child's exact remaining claim into one-step obligations that current
chemlean can check as finite algebra, order, substitution or quotient/remainder, and lists
everything else as DROPPED. Nothing here closes the child, `M1`, `M`, `B`, `H` or `D`, and no
row is a self-declared strict closure.

## The exact remaining claim

From [`m1o-equal-mass-circular-launch.md`](m1o-equal-mass-circular-launch.md), Lemma L (section 1):

> Take `m1 = m2` (alpha = beta = 1/2), a fixed rational third mass, the compact family, spin
> slack, velocity box and height bound of note 125, and the tilt conditions (1) of note 129 with
> some `beta0 > 0`. Put no lower bound on the eccentricity. Then there are an order `k` and a
> threshold `R0` such that every launch from `S >= R0` is a safe return or a permanent fast
> escape.

The leaf proves this conditionally on six named `sorry` gaps (J1 to J6) and the cited notes. The
task's original phrasing `(r-A)^2 + D^2 >= R^(-alpha)` is ill-posed on an exact circle (section
1 of the leaf); the leaf replaces it by Lemma L. The child splits into three ranges of the order
of the binary eccentricity in `s`: (i) at most 2, (ii) finite above 2, (iii) infinite (exactly
circular). Sections 4 and 5 of the leaf treat (ii) and (iii); L1 of section 6 is (i).

## Read basis

- [`m1o-equal-mass-circular-launch.md`](m1o-equal-mass-circular-launch.md) and
  `m1o-equal-mass-circular-launch.chem.py`: the child, read in full.
- [`m1-extract-m1.md`](m1-extract-m1.md): the directly linked parent extraction. It already
  DROPs the whole `m1o` family at D-M1-13; the rows below are the child-specific mechanical
  pieces, and its `M1E-*` IDs are not reused.
- [`r2-g2-m1-circular-launch-j4-order-audit.md`](r2-g2-m1-circular-launch-j4-order-audit.md):
  the audit that refutes J4 as stated (rule B false for J at p = 7, 11) and gives a corrected
  smaller family. Read for the blocker.
- [`b4-m1-margin-c9-circular-launch-j4-repair.md`](b4-m1-margin-c9-circular-launch-j4-repair.md):
  the repair; records that range (iii) needs the open interface J4'-mode (mode separation,
  which fails at `w = 1`), plus J5', R1 and J-e. Read for the current blocker.

No note or outside paper was read here. Sources not read are named in DROPPED.

## Eligibility rule, conventions

A row is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or algebraic hypotheses (or a dispatched conclusion of an earlier eligible row) and whose
single step is finite algebra, order, substitution, or quotient/remainder. It must not need A06
(FTC2 / integral term former), A15 (symbolic trigonometry), wave-integral composition, a cited
mathematical source, an unproved read-only join, external analysis, or numerical evidence. A
desired conclusion is never used as a hypothesis: a join's conclusion may appear only as an
antecedent of a one-step implication, and the join itself is DROPPED. No conclusion is weakened
and no bound is widened. A number that only a finite instance checks is numerical evidence, not a
proof, and the general statement is DROPPED.

Conventions. Masses are `m1 = m2 = 1/2` (the leaf's alpha = beta = 1/2), third mass `c` rational;
`m = m1 + m2 = 1`. Moments `M_l = m1 A1^l + m2 A2^l` with `A1 = -1/2`, `A2 = 1/2`,
`A1 = -m2/m`, `A2 = m1/m`. `p` is an odd prime, `d = (p-1)/2`; all arithmetic in a field `F` of
characteristic `p`. `g_s = (1, -s i, 0)/2`, `s = +-`, `G_s = Y.g_s`; `z = e^(i theta)`;
`a_n = binom(2n,n)/2^n`. `D` is the derivation of note 129's normalisation; `u = 1/R`; `h = Y.V`.
`e = (e1, e2)` is the transverse tilt. `delta`, `delta_s`, `lambda`, `delta` (arc cost) and
`beta0` are positive scalars. Note: the program's `EQUAL_MASSES` use unnormalised `m1 = m2 = 1`;
that only scales every `M_l` by 2 and changes no nonvanishing, so the leaf's `1/2` convention is
used here and the factor is immaterial to the rows below.

## Eligible ledger

### Group A: equal-mass moments, parity, and the 2p tide (feeds sections 2, 4, 5)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-01 | `m1 = m2 = 1/2`, `M_l = m1 A1^l + m2 A2^l`, `A1 = -1/2`, `A2 = 1/2`, `l` even, `l >= 0` | `M_l = 2^(-l)` | substitute: `(-1/2)^l = (1/2)^l`, so `M_l = (1/2)(1/2)^l + (1/2)(1/2)^l = (1/2)^l` |
| M1O-02 | same, `l` odd | `M_l = 0` | `(-1/2)^l = -(1/2)^l`; the two halves cancel |
| M1O-03 | `p` odd, `M_(2p) = 2^(-2p)`, `2^(2p) = (2^(p-1))^2 * 2^2` | `M_(2p) != 0 mod p` (and `= 1/4 mod p`) | `2^(p-1) = 1` gives `2^(2p) = 4 != 0`; invert a nonzero element |
| M1O-04 | `p` odd, `M_(p-1) = 2^(-(p-1))`, `2^(p-1) = 1 mod p` | `M_(p-1) = 1 mod p` | `2^(p-1) = 1`, so its inverse is `1`; quotient in `F` |
| M1O-05 | `P_l` a Legendre polynomial, `P_l(-X) = (-1)^l P_l(X)`, `P_l = sum_k p_k X^k` | `p_k = 0` whenever `k != l (mod 2)` | compare the `X^k` coefficient: `p_k (-1)^k = (-1)^l p_k`; if `(-1)^k != (-1)^l` then `p_k = 0` |
| M1O-06 | `X = G_+ z + G_- z^(-1)`, `P_(2p)(X) = sum_(k=0)^(2p) p_k X^k`, `a_(2p) = p_(2p)` | coefficient of `z^(2p)` in `P_(2p)(X)` equals `a_(2p) G_+^(2p)` | the top `z`-power of `X^k` is `z^k`, so only `k = 2p` reaches `z^(2p)`, with coefficient `p_(2p) G_+^(2p)` |
| M1O-07 | `p` odd, `a_(2p) = binom(4p,2p)/2^(2p)`, `binom(4p,2p) = 6 mod p`, `2^(2p) = 4 mod p` | `a_(2p) = 3/2 mod p`, in particular nonzero | divide the two congruences in `F`: `6/4 = 3/2 != 0` |
| M1O-08 | `p` odd, `p = 1` or `3 (mod 4)` | `(p-1)/2` is odd iff `p = 3 (mod 4)` | `p-1 = 2^(1+·)`; `(p-1)/2` odd iff `p-1 = 2 mod 4` iff `p = 3 mod 4` |
| M1O-09 | `M_l = 0` for every odd `l` (M1O-02), `(p-1)/2` odd iff `p = 3 (mod 4)` (M1O-08), `p = 3 (mod 4)` | `M_((p-1)/2) = 0` | specialize M1O-02 to the odd index `(p-1)/2` |

### Group B: the cubic row and `D` at equal masses (feeds sections 1, 2)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-10 | `D = (3/4) c alpha gamma (alpha^2 - gamma^2)`, `alpha = gamma` | `D = 0` | substitute `alpha = gamma`; the factor `(alpha^2 - alpha^2) = 0` |
| M1O-11 | `p` odd, `d = (p-1)/2` | `2d = p - 1 = -1 mod p` | `2d = p-1`; `p = 0` in `F` |
| M1O-12 | `A = c m^2 d (1-rho)^2 (-2 rho)^(d-1) binom(2d,d)/2^d`, `rho = -1`, `c,m != 0`, `d != 0`, `binom(2d,d) = (-1)^d`, `2^d != 0`, `2d = -1` (M1O-11) | `A = -(-1)^d c m^2 != 0`; so the cubic row does not degenerate at equal masses | substitute `rho = -1`: `(1-rho)^2 = 4`, `(-2rho)^(d-1) = 2^(d-1)`, so `4 * 2^(d-1)/2^d = 2`; `A = 2 d c m^2 (-1)^d = -(-1)^d c m^2`, a product of units |

### Group C: the inversion symmetry, exactly (feeds section 3)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-13 | `D1 = abs(Y + (1/2) q)^2`, `D2 = abs(Y - (1/2) q)^2`, flip `q -> -q`, `Y` fixed | the flip maps `D1` to `D2` and `D2` to `D1` as polynomials | substitute `q -> -q`: `Y + (1/2)(-q) = Y - (1/2)q` and conversely |
| M1O-14 | `s = q x u`, `A = (1/m) u x s - rho q`, energy `= u.u/2 - m rho`, `rho = 1/abs(q)`, flip `(q,u) -> (-q,-u)` | `s` and the energy are fixed, `A -> -A` | substitute: each summand is even in `(q,u)` except `u x (q x u) = ...`, which changes sign |

### Group D: the two-sign residue contradiction (feeds section 5.2)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-15 | `e = (e1, e2)`, `g_s = (1, -s i, 0)/2` | `(e.g_+)(e.g_-) = (e1^2 + e2^2)/4` | `(e1 - i e2)(e1 + i e2) = e1^2 + e2^2`; divide by 4 |
| M1O-16 | `F` a field, char `p != 2`, `x_+, x_- in F`, `x_+ - x_- = 0`, `x_+ + x_- = 0` | `x_+ = x_- = 0` | add and subtract: `2 x_+ = 0`, `2 x_- = 0`; `2 != 0` |
| M1O-17 | `F` a field, `y_s = e.g_s`, `y_s^(2p) = 0` (i.e. `x_s = 0`), `p >= 1`, M1O-15 | `e.g_+ = e.g_- = 0`, hence `e1^2 + e2^2 = 0` | in an integral domain `y^n = 0` implies `y = 0`; multiply: `4 (e.g_+)(e.g_-) = e1^2 + e2^2 = 0` |
| M1O-18 | `e1^2 + e2^2 = 0` (M1O-17), tilt condition (1): `e1^2 + e2^2 >= R^(-beta0)`, `R > 0`, `beta0 > 0` | contradiction: the tilt condition is false | `0 < R^(-beta0) <= e1^2 + e2^2 = 0`; an order contradiction |

### Group E: the Kepler derivatives at the constant point (feeds section 5.2)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-19 | `u = 1/R`, `D u = -(Y.V) u^3`, `h = Y.V`, `u = 1` | `D u = -h` | substitute `u = 1` |
| M1O-20 | `D^2 u = -(V.V) u^3 + K u^6 (Y.Y) + 3 h^2 u^5`, `u = 1`, `Y.Y = 1`, `V.V = 2K`, `h = Y.V` | `D^2 u = 3 h^2 - K` | substitute: `-2K + K + 3h^2 = 3h^2 - K` |
| M1O-21 | `K > 0`, velocity box `sqrt(K) <= w` (so `w^2 >= K`), `h = w` | `-w != 0` and `3 w^2 - K >= 2K > 0` | `w^2 >= K > 0` gives `w != 0`; `3w^2 - K >= 3K - K = 2K > 0` |

### Group F: order arithmetic of the model (feeds sections 4, 5.3; the model is DROPPED)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-22 | `delta > 0` | `4 + delta < 5 + delta` | add 1 to both sides |
| M1O-23 | model strands with orders/losses (`tide p-1`: 0,1; `tide p+1`: 4,0; `pair sum p-1`: 2, loss 0 if `p=1 mod 4` else 1; `triple sum p-1`: 4,0; `pair sum p-3, xi^3`: 4,0), bilinear order `o_a + o_b + 3(D-1)`, `D = j + loss_a + loss_b`, `p = 3 mod 4`, `1 <= j <= 6` | in the model every bilinear term has order `>= 4p + 3 + 3j`; the single `l = 2p` tide sits at `4p + 2 + 3j`, so it comes first | finite minimum over the `5 x 5` strand pairs: the cheapest pair is two `tide p-1` strands, order `4p + 3 + 3j` |
| M1O-24 | note 130 cost `2(L - p + b + a) + 2r + b + 3 loss + d + delta a_e + lambda a'`, `lambda = 1/2`, `r <= 4`, `b <= 3`, `a_e` odd `<= 7`, `a' <= 3`, `d <= 3`, `L - p in [-(b+a_e), 6]`, `L` even, `delta in {1/3,1,3/2,2,7,40}`, `b = 0`, `d = 0`, cost `<= 5 + delta` | the only fitting rows are `A_1` (`r=2, a_e=1, L-p=0`, cost `4+delta`) and `B_1` (`r=1, a_e=1, L-p=-1, loss=1`, cost `5+delta`), plus `A_a` rows (`r=2`, `a_e = a` odd) | finite enumeration of the integer box; all other tuples have cost `> 5 + delta` or `b >= 1` |

### Group G: the ill-posed original inequality (feeds section 1)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-25 | `r - A = 0`, `D = 0`, `R > 0`, `alpha > 0` | `(r-A)^2 + D^2 = 0 < R^(-alpha)`, so the inequality `(r-A)^2 + D^2 >= R^(-alpha)` fails | left side is `0`; `R^(-alpha) > 0`, so `0 >= R^(-alpha)` is false |

## Coverage of every case of the child's claim

| Case of Lemma L | Eligible rows | Status of the case |
|---|---|---|
| Section 1: the original inequality is ill-posed; an exact circle fails it | M1O-25 | eligible as the one-step failure; supplies only that the task phrasing cannot be the claim |
| Range (i): eccentricity order at most 2 (181 band, L1) | M1O-10, M1O-11, M1O-12 | eligible arithmetic of the cubic unit and of `D = 0`; the range itself is DROPPED (D-M1O-01, D-M1O-07, D-M1O-08) |
| Range (ii): finite order above 2 | M1O-01, M1O-02, M1O-03, M1O-04, M1O-05, M1O-22, M1O-24 | eligible moment/parity algebra and the finite row list; the closing of the range is DROPPED (D-M1O-03, D-M1O-04, D-M1O-06, D-M1O-10) |
| Range (iii): infinite order, exactly circular arcs | M1O-03, M1O-06, M1O-07, M1O-08, M1O-09, M1O-13, M1O-14, M1O-15, M1O-16, M1O-17, M1O-18, M1O-19, M1O-20, M1O-21, M1O-23 | eligible tide coefficient, two-sign algebra, Kepler derivatives at the constant point, model order arithmetic; the residue derivation and the order count are DROPPED (D-M1O-02, D-M1O-05, D-M1O-11, D-M1O-12) |
| The three ranges cover every failing arc (order `<= 2`, finite `> 2`, infinite) | none | DROPPED (D-M1O-22) |
| Assembly and descent to Lemma L (notes 125, 126, 181 section 1) | none | DROPPED (D-M1O-01, D-M1O-21) |
| Fixes S1, S2, S3 proposed by the leaf | none | DROPPED (D-M1O-14, D-M1O-15, D-M1O-16) |
| The six named `sorry` gaps J1 to J6 | none | DROPPED (D-M1O-02 to D-M1O-07) |

No case is omitted: every case has its elementary mechanical part as an eligible row (when one
exists) and a DROPPED entry for the part that carries the dynamics.

## DROPPED (ineligible), with the exact reason

- **D-M1O-01. Lemma L itself, and the descent.** The claim "there are `k`, `R0` so every launch
  from `S >= R0` is a safe return or a permanent fast escape" on a failing arc, plus the descent
  of notes 125, 126 and 181 section 1 (a failing launch gives an algebraic arc with `J = 0`,
  `s = t^b`). Dynamical escape/return and a read-only descent. Ineligible: external analysis,
  unproved read-only join.
- **D-M1O-02. J1.** Note 181 sections 3 to 5 use no `m1 != m2`; sum (2) of 181 section 2 is the
  cubic row of the clock. Read only, not rechecked line by line. Ineligible: unproved read-only
  join, cited note 181.
- **D-M1O-03. J2.** The inversion symmetry passes from `H` to the launch series `J`; every
  normalising generator of notes 74 and 124-129 is the unique zero-mean solution of its
  homological equation and is `iota`-invariant; hence every term `exp(i k lambda) xi^a xibar^b`
  of `J` has `k + a + b` even. Hand equivariance bookkeeping. Ineligible: unproved read-only
  join, external analysis (the whole normalisation).
- **D-M1O-04. J3.** Note 130 sections 1 to 3 are mass-free, and its row list extends to
  difference `5 + delta`. Read plus hand. Ineligible: unproved read-only join; the mass-free claim
  is not derived here.
- **D-M1O-05. J4 and its repair J4'-mode.** The `2p`-level order count (rules A, B, C) of section
  5.3 is a hand sketch; the audit `r2-g2` refutes rule B as stated for `J` at `p = 7, 11`, and
  the repair `b4-m1-margin-c9` states range (iii) needs J4'-mode (mode separation), which is
  open and fails at `w = 1`. Ineligible: unproved join, external analysis, and a refuted premise.
  Only the model arithmetic (M1O-23, M1O-24) is eligible, and it checks the model, not `J`.
- **D-M1O-06. J5 (and J5').** A single prime `p = 3 mod 4` with residue field `F_(p^f)` suffices
  in note 124's scheme. Note 124 was not read in the leaf (the repair read it, but the interface
  J5' remains textbook/R1). Ineligible: unproved read-only join, cited source.
- **D-M1O-07. J6 and the mod-`p` "unit" reduction.** The step from "nonzero algebraic function
  on the arc" to "nonzero mod `p` for all large `p`", and `V.V = 2K` at `R = 1` (the parabolic
  outer-energy normalisation, the leaf's reading of note 129). The real-arc inequality is
  eligible (M1O-21), but its reduction to a unit in the residue field is not. Ineligible:
  unproved join, cited note 129.
- **D-M1O-08. The cubic unit for every large prime.** The averaging identity of note 181 section
  2 specialised at `rho = -1`; the leaf checks it only for `p <= 101`. Only the fixed-`p`
  substitution M1O-12 is eligible. Ineligible: cited source, numerical evidence for the general
  `p`.
- **D-M1O-09. The clock construction as a whole.** Sum (2) of 181 as the cubic row of the clock,
  the linear row with its factor `h`, and the claim that at equal masses the unperturbed rows
  vanish by parity. Ineligible: read-only joins, note 129/130/181 sources.
- **D-M1O-10. Note 130's independence argument and the range-(ii) contradiction.** The independent
  family of row functions, the simple pole of `B_1` in the square root, the regularity and nonzero
  odd coefficient of `A_a`, and the conclusion that the scalars vanish along the whole arc. Read
  only join plus analytic pole language. Ineligible: unproved read-only join, external analysis.
- **D-M1O-11. The residue derivation (5.1) and the claim it is the whole residue.** The bracket
  with `f B` acting as `-B0`, each exceptional division by `2 s i p` cancelled by a factor `2p` or
  `4p` from `B0` hitting `G_s^(2p) R^(-4p)`, and "the single tide `l = 2p` is the whole residue".
  Ineligible: unproved join, wave/division bookkeeping, external analysis; would need
  wave-integral composition.
- **D-M1O-12. Cited Legendre and combinatorial congruences.** `P_(2p) = P_2(X^p)`,
  `P_l = P_(p-1-l)` for `(p-1)/2 < l < p`, `v_p(a_(2p)) = 0` with Lucas,
  `binom(p-1,d) = (-1)^d`, the Kummer carry count and Eisenstein's bounded-denominator theorem.
  The program checks instances only (`p <= 61`), which is numerical evidence for the general
  statement. Ineligible: cited mathematical source, numerical evidence.
- **D-M1O-13. The textbook facts.** Lucas' theorem, Kummer's carry count, Eisenstein on algebraic
  power series, and the Poincare chart of Kepler motion. Recalled, not read. Ineligible: cited
  mathematical source.
- **D-M1O-14. S1.** Derive the second-order Lie-series terms of `J` at orders
  `4p + O(1) + 3j` on the exact circle and show every bilinear term lies at `>= 4p + 3 + 3j`.
  A large symbolic normalisation; not attempted. Ineligible: external analysis, unproved join.
- **D-M1O-15. S2.** Read note 124 and confirm one large prime with a nonzero residue suffices, or
  a Chebotarev splitting argument. Ineligible: cited source.
- **D-M1O-16. S3.** Compute the `A_1` scalar of note 130 and the bilinear residue at
  `4p + 1 + 3j` at `p = 1 mod 4`, then compare with (5.1) by a pole count. Ineligible: external
  analysis, numerical evidence.
- **D-M1O-17. Numerical evidence of every kind.** The program's checks at primes `11` to `101`,
  the `p = 3, 5, 7` tide checks, the 16-prime `a_(2p)` checks, the `3 x 3` grid, the order model
  at 22 primes and `j <= 6`, and any float or `Fraction` run. Finite instances decide nothing
  general. Ineligible: numerical evidence.
- **D-M1O-18. The `--sorries` list and the chemlean status.** Six named `sorry`s and 24 exact
  theorems. A status report, not a proof. Ineligible: no proof content.
- **D-M1O-19. Cited notes and sibling leaves.** Notes 124, 74, 125, 126, 127, 128, 129, 130, 131,
  177, 179, 180, 181, 183-187, and `m1o-equal-mass-octupole-vanishing.md`. Cited sources, some
  unread. Ineligible: cited source.
- **D-M1O-20. A06, A15, wave-integral composition.** FTC2 / any integral term former, symbolic
  trigonometry, and any wave-integral atom. Explicitly excluded; no eligible row uses one.
- **D-M1O-21. The failing-arc existence and `J = 0` identically.** The passage from a failed
  launch to an algebraic arc on which `J` vanishes identically, with `s = t^b` and data `e, z`,
  inner state. Ineligible: external analysis and read-only notes 125, 126, 181.
- **D-M1O-22. The three-range order trichotomy.** That a power series order is at most 2, finite
  above 2, or infinite, and that these exhaust every failing arc. Valuation/order theory of real
  algebraic power series. Ineligible: external analysis, and it consumes J2.
- **D-M1O-23. The tilt condition (1) as a geometric fact and the circular Sitnikov exclusion.**
  `e1^2 + e2^2 >= R^(-beta0)` from note 129, and the sharpness discussion. It appears only as an
  explicit antecedent of M1O-18. Ineligible: cited geometric hypothesis (supplied by note 129).

## Boundary

This is a mechanical decomposition, not a proof. It proves no dynamical fact: no safe return, no
fast escape, no confinement, no failing arc, no clock. It decides no range of Lemma L and closes
no node. Every eligible row is one exact implication conditional on the dropped joins, cited
notes and open interfaces named above; the rows in Group F check the arithmetic of a model that
is itself dropped. No strict closure is claimed. `--sorries` on the general theorem is unchanged.
