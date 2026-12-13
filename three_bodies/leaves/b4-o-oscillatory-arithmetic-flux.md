# b4-o-oscillatory-arithmetic-flux

Serves the o-oscillatory group (O1, O2, O3) of [LEAF_B.md](../../LEAF_B.md); residual ID
`o-oscillatory-r14` ("flux measure; o1/o2 hand joins"). Kind: measure bookkeeping (textbook).
Files: this note and [`b4-o-oscillatory-arithmetic-flux.chem.py`](b4-o-oscillatory-arithmetic-flux.chem.py).

Status: **proved-conditional.** The three measure facts that
[r2-g8-o-rational-start-in-N](r2-g8-o-rational-start-in-N.md) carried as the hypotheses FIN, MEAS,
INJ are proved here **for a first-return rule**. The injectivity of the first-return map is proved
in full (section 5); the manifold, flux and measurability facts are standard differential-geometry
facts, stated as the reads J1 to J5. The measure-zero conclusion `mu(N) = 0` and the nullness of
the entry set are then assembled in the shape of Theorem 1 of r2-g8-o. **The conclusion is limited
to measure**: it gives **no** rational-membership verdict (r7, section 9). No `sorry`; no float run.
`strict_closed` is **false**: J1 to J5 are reads of standard theorems, not proofs inside this file.

**What this lemma is not.** It does not prove that any N exists, that any rational start lies in N
or enters it, or anything about O1 existence. It discharges the three measure sorries of
r2-g8-o-rational-start-in-N and nothing else. It does not close any node of LEAF_B.md.

## Sources and joins

| Source | Status |
| --- | --- |
| [r2-g8-o-rational-start-in-N](r2-g8-o-rational-start-in-N.md) | **read.** The entity being discharged: its three measure sorries and its Theorem 1 / Corollaries 1.1, 1.2. Its hand joins J-meas, J-fub are re-examined here. |
| [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) | **read.** Used: the rule (N1) to (N5), the peak growth (N3), Proposition 3 (N not compact). Proofs not rechecked. |
| [o1-rational-peak-obstruction](o1-rational-peak-obstruction.md) | **read.** Used: Claim 1 (`abs(D - R) <= r < a`), the energy bound `-E <= P/g_min`, Theorem A. Not rechecked. |
| [o2-visit-peak-time-lower-bound](o2-visit-peak-time-lower-bound.md) | **read**, head and statement. Used: the visit hypothesis H (`R'' <= -1/(2 R^2) < 0`), which makes the turn transversal. |
| [o3-sitnikov-prototype-model](o3-sitnikov-prototype-model.md) | **read**, section 5 item 3 (the dimension count). |
| [r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) | **read.** Used: Lemmas 1, 2 and the Theorem (section 9 here). |
| [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md), [m0-confinement-bound](m0-confinement-bound.md) | **read** (statements). Used only to fix the turn language. |
| [note 143](../../notes/143-b-infinite-matches.md), sections 1 and 2 | **read.** Used in J2: the reduced 2-form is nondegenerate on a transverse fixed-E section and passage maps preserve the section form ("event-time variations only add flow vectors"). Its hand proofs are not rechecked. |
| [note 182](../../notes/182-b-small-spin-transition.md) | **read**, sections 1 to 3, not rechecked. Not used here (it is an arithmetic exclusion, section 9). |
| Alekseev, Sitnikov, Chazy, McGehee, Marchal-Saari | **quoted from memory, not read.** Consistency check only (section 12). Nothing rests on them. |

Joins made by reading (no program checks them):

- **J1 (regular value theorem / implicit function theorem).** A level set of a submersion is a
  C^1 submanifold. Standard differential topology, quoted, not read in a text this pass.
- **J2 (Liouville and the flux form).** The Hamiltonian flow preserves the symplectic form; on the
  reduced shell the restricted 2-form has one-dimensional kernel spanned by the flow; on a section
  transverse to the flow the restriction is nondegenerate. Note 143 section 2 (read) states exactly
  this and that passage maps preserve the section form.
- **J3 (relative compactness gives finite measure).** A smooth nondegenerate top form on a
  relatively compact set has finite total variation. Standard.
- **J4 (implicit function theorem at the transversal turn).** With `R' = 0`, `R'' < 0` at the
  turn, the turn time is a C^1 function of the start. Standard.
- **J5 (a C^1 map is locally Lipschitz).** Hence it sends Lebesgue-null sets to Lebesgue-null sets.
  Standard real analysis; same use as J-fub of r2-g8-o.

No `sorry`. No float run. All constants are rational.

## 1. Corrections and sharpenings of the statement

The task asks to prove FIN, MEAS, INJ for a first-return rule and to conclude `mu(N) = 0` and
nullness of the entry set. Four points.

1. **`mu(N) = 0` needs the growth (N3), not only FIN, MEAS, INJ.** A finite-measure first-return
   map on a bounded region need not be null: take the map to be the identity (or any
   measure-preserving map) on a positive-measure subset, with `tau` the first return. Then FIN,
   MEAS and INJ all hold and `mu(N) > 0`. **Poincare recurrence gives only that almost every point
   returns; it does not give measure zero.** The escape that forces `mu(N) = 0` is the strictly
   growing peak `M(F y) >= lambda M(y)`, `lambda > 1` (N3), used in section 7 step 2. So the
   conclusion is `mu(N) = 0` for a first-return rule **that also satisfies (N3) with `lambda > 1`**,
   and the phrase "under FIN/MEAS/INJ" in the task names the three things being discharged, not the
   whole hypothesis set.
2. **"First return" is a genuine change to the rule.** It is the added clause (N2') of
   r2-g8-o-rational-start-in-N section 5. It is not free: if `F` obeys (N3) for some `tau`, the
   first-return `tau'` can come sooner at a smaller peak and (N3) can fail. **Whether any nonempty N
   satisfies (N3) with a first-return `tau` is open** (r2-g8-o section 8, item 2; kept open here).
   This file works in the first-return universe and states that dependency.
3. **The manifold statement holds on the strict-nearest-pair region.** `R` (the distance from the
   third body to the centre of the nearest pair) is C^1 only where the nearest pair is strictly
   nearest; at a tie it is not even single-valued. The launch region carries the strict-pair
   inequalities as part of the rule's definition, so this is exactly the region. Section 3 says so.
4. **Nullness of the entry set uses "C^1 implies locally Lipschitz", not same-dimension Sard.** The
   map `(y, t) -> phi_t(y)` has domain of the same dimension as the shell, but the argument needs
   only local Lipschitzness, which holds in any dimension (section 8).

## 2. Setting and the rule

Fix masses `m_1, m_2, m_3 > 0`, `G > 0`, energy `E < 0`, angular momentum `L`, and a gap floor
`d > 0`, as in o1. Let `P` be the planar phase space with the centre of mass removed, `omega` the
symplectic form, `phi_t` the Hamiltonian flow. `H = T + U` is the energy, `U = -G sum_{i<j} m_i m_j
/ |q_i - q_j| < 0` on the level `H = E`.

Write `S` for the **reduced shell**: `P` with the centre of mass fixed, then `H = E` and `L = l`
fixed, then the rotation removed. In the planar case `dim S = 5` (o3 section 5 item 3;
r2-g8-o-transversality-m3pos). The flow preserves `S`, and on `S` the restricted 2-form `sigma`
has one-dimensional kernel spanned by the flow `X` (note 143 section 2). Write `R` for the distance
from body 3 to the centre of mass of the nearest pair, on the open set where that pair is strictly
nearest and all gaps exceed `d`.

A **rule** `Rl` is as in r2-g8-o-finite-cycle-rule: `x_0` exact rational, constants `S_1 >= 1`,
`d > 0`, `lambda > 1`, `T_0 > 0`, a finite list of rational inequalities defining `N subset S`, and
certificates for (N1) to (N5). We add **(N2')**: `tau(y)` is the **first** positive time with
`phi_tau(y)(y) in N`. The **section** is

    Sigma = { y in S : the nearest pair is strict, all gaps >= d, R(y) = S_1, R'(y) > 0 }.

This is the "reduced section ... in the bounded launch region" of the task. The set `N` of the rule
lies in `Sigma`. In the planar case `dim Sigma = 4` (section 3).

## 3. Sigma is a C^1 manifold (J1)

**Lemma 1.** On the strict-nearest-pair, gap-floor region, `R` is C^1 and `dR != 0` on `Sigma`;
hence `Sigma` is a C^1 submanifold of `S` of codimension one, of dimension 4 in the planar case.

*Proof.* On the strict-pair region the pair centre `c = (m_1 q_1 + m_2 q_2)/(m_1 + m_2)` is a
smooth function of the positions and `R = |q_3 - c|` is smooth (the pair gap is `< a < S_1`, and
`q_3 != c` since `R = S_1 > 0`). The constraint map `(CM, P_cm, H, L)` defining `S` is a
submersion off collision (standard reduction: the four centre-of-mass conditions are linear, and
`dH`, `dL` are independent there), so `S` is a C^1 manifold. On `Sigma`, `R' = dR(X) > 0 != 0`
(X = the flow), so `dR != 0`; `R = S_1` is thus a regular value and `{R = S_1}` is a codim-1 C^1
submanifold of `S` by J1. The condition `R' > 0` is open, so it does not change the manifold
structure. The dimension count is section 2 arithmetic: `12 - 4 - 2 - 1 = 5` for `S`, minus one for
`R = S_1`, giving `4`. The program checks the count
(`the_section_is_one_dimension_below_the_shell`). `square`

Remark. `R' > 0` is a strict inequality, so it is open and adds no equation; the section is
`{R = S_1}` locally, dimension 4. The flow crosses `Sigma` transversally, since `dR(X) = R' > 0`.
This transversal crossing is what makes the flux form nondegenerate (Lemma 2). No compactness is
used: `Sigma` is not compact (r2-g8-o Proposition 3), and none is needed.

## 4. The flux measure: nondegeneracy, finiteness, preservation (J2, J3)

**Lemma 2 (nondegeneracy).** Let `omega_Sigma` be the restriction of `sigma` to `T Sigma`. Then
`omega_Sigma` is a nondegenerate 2-form on the 4-dimensional `Sigma`. Its top power
`mu := omega_Sigma ^ omega_Sigma` is a volume form, the **flux measure**.

*Proof.* On `S`, `ker sigma = span(X)` (note 143 section 2; J2). At a point of `Sigma`,
`ker(sigma|T Sigma) = ker sigma ∩ T Sigma = span(X) ∩ T Sigma`. By Lemma 1 the flow is transverse,
`X not in T Sigma`, so this intersection is `{0}`. A 2-form with zero kernel on a 4-dimensional
space is nondegenerate. `square`

The program checks the underlying linear-algebra fact in exact form on made-up instances
(`flux_is_nondegenerate_exactly_when_transverse`, `flux_vanishes_on_a_tangent_field`): in a
4-dimensional symplectic vector space with form `Omega`, on a codim-1 subspace `{a . y = 0}` the
3-form `i_X(Omega^2)` is nonzero exactly when `X` is transverse (`a . X != 0`), and zero on every
tangent `X`. This is the algebraic content of "kernel equals the flow spans" plus transversality.
It is a toy: it says nothing about the real flow.

**Lemma 3 (finiteness, FIN).** `mu(N) < infinity`.

*Proof.* On `N`, every gap is `>= d` (N2). With `E < 0` the potential is bounded below,
`U >= -P/d`, where `P = G sum_{i<j} m_i m_j`; hence the kinetic energy `T = E - U <= E + P/d` is
bounded above, and `T >= 0`, so all velocities are bounded. By o1 Claim 1, at `R = S_1` with the
nearest gap `< a`, the diameter obeys `D <= S_1 + a`, so all positions are bounded (the third body
is at distance `S_1` from the pair centre and the pair gap is `< a`). Thus `N` is **relatively
compact** in `Sigma`. The form `mu` is smooth and nondegenerate (Lemma 2), so its total variation
over the relatively compact `N` is finite (J3). `square`

This is exactly the FIN of r2-g8-o-rational-start-in-N section 2: finiteness comes from the gap
floor and `E < 0`, not from compactness of the shell.

**Lemma 4 (preservation).** The first-return map `F(y) := phi_{tau(y)}(y)` preserves `mu`: for
every measurable `A subseteq N`, `mu(F(A)) = mu(A)`.

*Proof.* `F` is the flow restricted to the transverse section `Sigma` at the first return time. The
flow preserves `sigma`, and event-time variations add only flow vectors, which lie in `ker sigma`
(note 143 section 2; J2). Hence the section form `omega_Sigma` is preserved, so its top power `mu`
is preserved. `square`

## 5. The first-return map is injective (proved in full)

**Lemma 5 (INJ).** If `tau` is the first return time to `N` (N2'), then `F` is injective on `N`.

*Proof.* Suppose `F(y_1) = F(y_2) = z` with `y_1, y_2 in N`, `y_1 != y_2`. Both `y_1` and `y_2`
lie on the orbit of `z` **before** `z`: `y_i = phi_{-s_i}(z)` with `0 < s_i < tau(y_i)`... more
directly, both lie on the orbit of `y_1`. Relabel so that `y_2 = phi_s(y_1)` with `s > 0` and
`s < tau(y_1)` (taking `y_2` the later of the two, `s = ` the positive time from `y_1` to `y_2`;
`s < tau(y_1)` because `phi_{tau(y_1)}(y_1) = z != y_2`). Then `y_2 in N` is a point of the section
`N` reached at the positive time `s < tau(y_1)`, contradicting that `tau(y_1)` is the **first**
positive time with `phi_{tau(y_1)}(y_1) in N`. Hence `y_1 = y_2`. `square`

Consequences. `F` has no periodic point in `N`: if `F^k y = y` with `k >= 1` then the peaks would
satisfy `M(y) = M(F^k y) >= lambda^k M(y) > M(y)` by (N3), a contradiction (this is
r2-g8-o Proposition 3's second remark). This is consistent with Lemma 5. The proof uses only (N2')
and is complete. **Without (N2') the statement fails**: r2-g8-o section 5 gives a non-injective
bookkeeping `tau` obeying (N3) whose orbit returns to `{M <= 2}` infinitely often, so the recurrence
argument (section 7) needs INJ. That the natural geometric rule is the first return is why (N2') is
the right universe; whether (N3) survives it is open (section 1, item 2).

## 6. The peak function is measurable (J4)

**Lemma 6 (MEAS).** The peak `M(y) = max { R(phi_t(y)) : 0 <= t <= sigma(y) }` is a continuous
(hence Borel) function on `N`, and `tau` is C^1 on `N`.

*Proof.* On a leg (N1), `R(0) = S_1`, `R > S_1` just after, and `H` holds: `R'' <= -1/(2 R^2) < 0`
on the leg (o2). So `R'` is strictly decreasing and has exactly one zero, the turn `t_*(y)`, where
`R` attains its maximum `M(y)`. At the turn `R'(t_*) = 0` and `R''(t_*) < 0`, so the map
`(y, t) -> R'(phi_t(y))` has nonzero `t`-derivative at `t = t_*(y)`; by J4 the turn time `t_*` is a
C^1 function of `y`, and `M(y) = R(phi_{t_*(y)}(y))` is C^1, hence continuous, hence Borel. The
first-return time `tau` is C^1 on `Sigma` by the same implicit-function argument on the transverse
section. `square`

## 7. Theorem: mu(N) = 0 (the recurrence count)

**Theorem 7.** Let `N` be a first-return rule set with (N1) to (N5), `lambda > 1`, and satisfying
Lemmas 3, 4, 6 (FIN, MEAS, and preservation). Then `mu(N) = 0`. In particular `N` has empty
interior in `Sigma`.

*Proof.* For a bound `B >= S_1` put `V_B = { y in N : M(y) <= B }`; it is measurable by Lemma 6,
and `N = union_{B} V_B` over `B = S_1, S_1 + 1, S_1 + 2, ...`. It suffices to show `mu(V_B) = 0`
for each `B`. Fix `B`, put `v = mu(V_B)`, and suppose `v > 0`.

*Step 1 (a number K).* By (N3) and induction, `M(F^k y) >= (1 + k(lambda - 1)) M(y)` for every
`y in N` and `k >= 0`. Since `M(y) > S_1`, choose an integer `K >= 1` with `K(lambda - 1) S_1 >= B`.
Then for `w in N` and `k >= K`,

    M(F^k w) >= (1 + k(lambda - 1)) M(w) > (1 + K(lambda - 1)) S_1 >= S_1 + B > B,

so `F^k w` is **not** in `V_B`. (Program: `a_grown_peak_clears_the_bound`.)

*Step 2 (disjoint images).* Put `A_j = F^{jK}(V_B)`, `j = 0, 1, 2, ...`. By (N2) each `A_j` lies
in `N`. They are pairwise disjoint: if `x in A_j ∩ A_l` with `j < l`, then
`x = F^{jK}(u) = F^{lK}(w)` with `u, w in V_B`. Write `F^{lK} = F^{jK} o F^{(l-j)K}`; by Lemma 5
`F^{jK}` is injective, so `u = F^{(l-j)K}(w)`. Since `(l-j)K >= K`, Step 1 gives `M(u) > B`,
contradicting `u in V_B`. Hence `A_j ∩ A_l = {}`.

*Step 3 (counting).* By Lemma 4, `F` preserves `mu`; on the subset `V_B` it is injective, so
`mu(A_j) = mu(V_B) = v` for every `j`. The `A_j` are pairwise disjoint subsets of `N`, so for every
`n`, `n v = mu(A_0 ∪ ... ∪ A_{n-1}) <= mu(N) < infinity` (Lemma 3). Taking `n >= mu(N)/v + 1`
gives `n v > mu(N)`, a contradiction. (Program:
`too_many_disjoint_copies_overfill_the_set`.) Hence `v = 0`.

So `mu(V_B) = 0` for all `B`, and `mu(N) = mu(union_B V_B) = 0`. A set with an interior point has
positive `mu`, so `N` has no interior point in `Sigma`. `square`

**Corollary 7.1.** For every first-return rule set `N` with `lambda > 1`, `mu(N) = 0` and `N` has
empty interior in `Sigma`. This is the answer of the task in the first-return universe, and it
matches r2-g8-o Corollary 1.1.

## 8. Corollary: the entry set is null (J5)

**Corollary 8.** Let `Ent(N)` be the set of states in the shell `S` whose forward orbit meets `N`.
Then `Ent(N)` has `sigma`-measure zero in `S`.

*Proof.* Consider `Phi : Sigma x [0, infinity) -> S`, `(y, t) -> phi_t(y)`. On the domain,
`Ent(N) = Phi(N x [0, infinity))`. The domain `N x [0, infinity)` is `mu x dt`-null in
`Sigma x R_+`, because `N` is `mu`-null (Theorem 7) and `mu x dt` is a product measure (Fubini).
The flow `Phi` is C^1 wherever it is defined, and on `N x [0, infinity)` the orbit stays with all
gaps `>= d` (N2), so `Phi` is C^1 there. A C^1 map is locally Lipschitz (J5), and a locally
Lipschitz map sends Lebesgue-null sets to Lebesgue-null sets. Hence `Ent(N) = Phi(N x [0, inf))` is
null in `S`. `square`

A rational start can enter `N` only on this null set `Ent(N)`. By r7 that says nothing about a
countable set of rational points (section 9).

## 9. No rational-membership verdict (the task's limit)

The task requires the conclusion to stop at measure. It does, and it must. By r7 (Lemmas 1 and 2,
and its Theorem), any argument that uses about `N` only that it is null, or a countable union of
null sets, or any class closed under countable change, **cannot** conclude `N ∩ Q_data = {}` for
the countable set `Q_data` of rational starts: adding `Q_data` to `N` keeps the property and makes
the conclusion false.

So Theorem 7 and Corollary 8 give:
- `N` is thin (measure zero, empty interior); a *positive* oscillatory prescription would have to
  be thin, agreeing with the strategy note;
- first return supplies INJ without an artificial non-injective `tau` (Lemma 5);
- **no** verdict on whether a given exact rational start `x_0` lies in `N` or enters it.

The rational question routes to the arithmetic leaves (r2-g8-o-rational-start-in-N section 6;
r7; r3, r4) and to the B/P alternatives, not to measure. In particular:
- if `x_0` enters `N`, its orbit is in case (W) of o1 Theorem A (`limsup D = infinity`,
  `liminf D <= S_1 + a`); a certificate of boundedness or of escape (B, P) excludes entry;
- at the first section point (`t_* = 0`) membership in `N` is a finite rational sign test;
- at later crossings it is a countable-quantifier statement with no finite certificate of either
  form (r2-g8-o section 6 (iii));
- note 182 excludes a near-circular part of `N` conditionally, and nothing else.

A **negative** result (no `x_0` enters `N`) would route the exact input to B/P and make the O1 to
O3 coverage vacuous for that input; that is not proved here and is not a measure statement.

## 10. Interface to O1, O2, O3

- **O1 (infinitely many returns).** This lemma gives only that `N` is null. It does **not** show
  that any start returns infinitely often, nor that a rational one does. Existence of a returning
  orbit is note 143 (a real start, sections 1 and 2 read) and is not rational.
- **O2 (peaks diverge).** r2-g8-o-finite-cycle-rule Theorem 1 items 4 and 5 give divergence of the
  peaks for the rule's orbit; this lemma supplies its two measure hypotheses (finiteness and
  preservation) and the growth is (N3). The `o1` leaf supplies the equivalence of divergent peaks
  with `limsup R = infinity` under `Ret(S_1)`.
- **O3 (compact transitions).** Not addressed here. The passage structure is note 143 section 3
  onward and the r2-g8-o transition leaves (`r2-g8-o-close-encounter-transitions`,
  `r2-g8-o-transversality-m3pos`, `r2-g8-o-autonomous-shift`). This lemma supplies only the
  measure layer (the flux form and its preservation), which those leaves may use.

**Exact interface to subtree H.** Nothing here depends on H. The rule (N1) to (N5), the section
`Sigma`, the flux measure and the first-return map are all outside H. If a later assembly needs the
all-time diameter bound (M1, H), that bound is separate and this lemma does not supply it.

## 11. What is shown, and what is not

Shown by hand:

- Lemma 1 (manifold structure), Lemmas 2, 3, 4 (flux nondegenerate, finite, preserved), Lemma 6
  (measurability), Theorem 7 (`mu(N) = 0`), Corollary 8 (entry null), given J1 to J5.
- Lemma 5 (INJ) is proved in full from (N2'); this is the only piece that needs no external fact.

Checked in the program (exact arithmetic, no float):
- `a_grown_peak_clears_the_bound`, `too_many_disjoint_copies_overfill_the_set` (section 7 steps 1
  and 3);
- the dimension count (section 3);
- the flux nondegeneracy identity on made-up instances (Lemma 2).

Not shown (open, kept open here):

- **Existence of `N`** for any rational start (r2-g8-o section 8 item 4; r7).
- **Whether (N3) holds with a first-return `tau`** on any nonempty `N` (section 1 item 2;
  r2-g8-o section 8 item 2). Lemma 5 assumes the first-return rule; whether that universe is
  nonempty is not decided.
- **Any rational-membership verdict** (section 9).
- **O1 existence, O3 transitions** (section 10).

## 12. Status, joins, and the sanity check

`proved-conditional`: Lemmas 1 to 8 are proved by hand from J1 to J5, all standard; no `sorry`
appears (the program reports `5 theorems; resting 2 on assumptions`, the two `given` theorems of
section 7). `strict_closed` is **false**, because J1 (regular value theorem), J2 (Liouville and the
flux form; note 143 section 2 read), J3, J4, J5 are reads, not proofs inside this file, and no
program checks them. No case is dropped and no bound is widened.

Consistency check, not used in the proof: the classical statement that the oscillatory motions have
Lebesgue measure zero (Alekseev, Sitnikov, Chazy). I did **not** read those sources; the argument
above is self-contained given J1 to J5 and does not rest on the recollection. The match is a sanity
check only.

Sources, with read status:

- read in this repo: r2-g8-o-rational-start-in-N, r2-g8-o-finite-cycle-rule, o1, o2, o3, r7,
  m0-dichotomy-last-trip, m0-confinement-bound; note 143 sections 1-2; note 182 sections 1-3
  (not rechecked).
- quoted, not read: Alekseev, Sitnikov, Chazy, McGehee, Marchal-Saari (consistency only); the
  textbook facts of J1, J3, J4, J5 (regular value theorem, variation of a smooth form, the implicit
  function theorem, local Lipschitzness). Nothing rests on the unread sources.
- LEAF_B.md, leaves/README.md, ROUND2.md: read.

Checks run:

- `uv run chemlean three_bodies/leaves/b4-o-oscillatory-arithmetic-flux.chem.py`:
  `ok (1 assertions, 5 theorems; resting 2 on assumptions)`.
- `uv run chemlean --sorries ...`: same line; **no `sorry`**.
- `uv run ruff check` / `ruff format --check` on the program: clean.
- `uv run chemlean --sorries three_bodies/general_theorem.chem.py`: unchanged by this file (it does
  not touch that program). Its one `sorry` `what_is_left_is_open` remains.
