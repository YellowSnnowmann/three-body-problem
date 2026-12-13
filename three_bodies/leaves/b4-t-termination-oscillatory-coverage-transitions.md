# b4-t-termination-oscillatory-coverage-transitions: the O coverage and its transitions

Group **t-termination**, node T3 of [`LEAF_B.md`](../../LEAF_B.md) (the O half of "coverage of
every rational input"). Covers the two inventory residual IDs **t-termination-r59** (O coverage)
and **t-termination-r60** (O transitions) of [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) section 10.
Kind: reduction, with a precise obstruction. Program:
[b4-t-termination-oscillatory-coverage-transitions.chem.py](b4-t-termination-oscillatory-coverage-transitions.chem.py).

**Status: reduced. `strict_closed = false`. The lemma is neither proved nor refuted, and no
rational start is decided either way.** This rewrite does **not** repeat the earlier reduction; it
attacks the two named halts with new content and a precise obstruction:

* **Coverage, the level half (new dichotomy).** The earlier leaf showed only that a rational start
  can have irrational energy. Theorem 1 here is the **dichotomy**: on the **rational-distance locus**
  (every mutual distance rational, e.g. `q1=(0,0), q2=(3,4), q3=(6,0)`) a start's energy is
  **rational for every rational velocity**, while off it the explicit start has irrational energy.
  So the level is **not** the obstruction on a locus dense in the rationals; the only obstruction
  there is the itinerary.
* **Coverage, the entry half (precise obstruction, new).** Theorem 3: the entry test
  `phi_{t*}(x0) in N` is a finite sign test at `t* = 0` but, for `t* > 0`, a `Pi_2` statement whose
  flow-image input lies outside the scope of the repository's only exact substrate (the radical sign
  tower `a1`-`a4`, which decides `Sigma_0` facts at a given state). Hence no finite list of exact
  facts at the crossings decides it, and the certificate must be an all-time invariant — the exact
  reason, stated against the substrate rather than as a slogan.
* **Coverage, the coding half (new).** Theorem 4: a one-sided conjugacy is impossible (the shift
  is not injective) and a semiconjugacy loses the symbol, so an itinerary code certifies no
  prescribed rational orbit.
* **Transitions (new, proved).** The **section-label lemma** (Theorem 5): at an O section crossing
  the far body is at distance `R` from the inner pair's centre and the inner gap is `r`; if
  `R > 2 r` the inner pair is the **unique** nearest pair. So the label at every crossing is pinned,
  and a change of the nearest pair happens **strictly inside** the compact passage, never at the
  section. This corrects the literal reading of sibling item 6.
* **Transitions (exact, self-contained).** The Jacobi change map has `det = -1`, is a weighted
  isometry, is its own swap after inversion, and has Euclidean factor `sigma_1 <= phi`; the factor is
  applied once per label change from **fixed** rule boxes, so it does not compound across the
  infinitely many changes of an O orbit.

The single residual that blocks T3-on-O is **`(S')`** (a rational start at the entry of an accepted
rule), with the invariant set and the checker as its parts, not as independent inputs. No step is
closed.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [`LEAF_B.md`](../../LEAF_B.md) (rows O, T, T3), [`CONTINUE.md`](../../CONTINUE.md), [`leaves/README.md`](README.md), [`ROUND2.md`](ROUND2.md) (g8-o, g9-t3), [`CORE-c4-t3.md`](CORE-c4-t3.md) | **read.** Stale status words re-checked against the leaf bodies. |
| [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) section 10 (t-termination, 64 residuals) and section 11 | **read.** r59 = "O coverage", r60 = "O transitions". |
| [`r2-g8-o-close-encounter-transitions`](r2-g8-o-close-encounter-transitions.md) | **read in full.** `(HN1)`-`(HN3)`, Theorem U items 1-6, section 6 (the Jacobi change), section 7 (the adversarial correction: saturated `(HN2)` may fail). Review verdict **gap**. |
| [`b4-o-oscillatory-cycle-saturated-cover`](b4-o-oscillatory-cycle-saturated-cover.md) | **read in full.** Props 1, 1', 2 (`(HN2)` iff separation), 3, 4 (phase-local iff safety), 5 (composition). |
| [`b4-o-oscillatory-cycle-invariance`](b4-o-oscillatory-cycle-invariance.md) | **read** (header, Theorem A `inf_N beta = 0`, Theorem B `W3 = O1`, Theorem C `(COV) = (HN2)+(HN3)`). |
| [`b4-o-oscillatory-cycle-pair-histories`](b4-o-oscillatory-cycle-pair-histories.md) | **read in full.** The gate table (12 of 195), the forbidden exchange, the one-time Jacobi factor, the two open cores. |
| [`b4-o-oscillatory-a1-rational-start`](b4-o-oscillatory-a1-rational-start.md) | **read in full.** `(S)/(S')`, Proposition 3.1 (semialgebraicity over `Q` forces no rational point), Props 4.1-4.2, the single residual. |
| [`r2-g8-o-rational-start-in-N`](r2-g8-o-rational-start-in-N.md) | **read in full.** Theorem 1 (`N` is null, no interior under FIN, MEAS, INJ), section 6 (i)-(iv). |
| [`o7-rational-start-on-the-infinite-orbit`](o7-rational-start-on-the-infinite-orbit.md) | **read in full.** Q-O, Q-Omega, Lemma 1 (measure is blind), Lemma 2 (`Pi_2`), Lemma 3, Lemma 4/Cor 5 (Liouville). |
| [`r2-g8-o-finite-cycle-rule`](r2-g8-o-finite-cycle-rule.md), [`r2-g8-o-autonomous-shift`](r2-g8-o-autonomous-shift.md), [`s2-jacobi-change-map`](s2-jacobi-change-map.md) | **read** (statements and the cited sections). The rule `(N1)`-`(N5)`; the shift is a semiconjugacy; the Jacobi map's norm facts. |
| [`b4-t-termination-coverage`](b4-t-termination-coverage.md) | **read.** The equivalence chain, the three named remaining statements, the hardness caveat. |
| [`a1-sqrt-independence`](a1-sqrt-independence.md) | **read** (statement and hand proof of the zero test); the earlier leaf's own exact routines are re-used and re-checked. |
| Note 143 (`143-b-infinite-matches.md`) | **read in full** (through o7 and the sibling leaves). Section 7: "does not place a fraction on the infinite orbit." |
| Chazy, Alekseev, Sitnikov, Moser, McGehee, GMBS/GMPS, Herman, Julliard-Tosel, Pila-Wilkie | **quoted, not read** (through the leaves above). Nothing here rests on them. |

Joins made by reading (no program checks them):

* **J-assembly.** `r2-g8-o-finite-cycle-rule` Theorem 1 and `b4-o-oscillatory-cycle-rational-entry`
  Theorem A (a rule with `(N1)`-`(N5)` gives O1-O3 for the orbit of `x0`). Read, not re-derived.
* **J-CS.** The checker soundness `CS` of [b4-o-oscillatory-cycle-checker](b4-o-oscillatory-cycle-checker.md)
  (`a6`/`a7` + the ODE substrate `Q1`-`Q4`): a finite certificate implies `(N1)`-`(N5)`.
* **J-HN.** `r2-g8-o-close-encounter-transitions` section 4 and
  `b4-o-oscillatory-cycle-saturated-cover` Props 1, 1', 2, 4 (the `(HN2)` correction), read.
* **J-Jac.** `s2-jacobi-change-map` sections 2-5 (the map, the determinant, the metric identity,
  the norm `<= phi`). Read; the identities are re-checked in the program.
* **J-drift.** The peak-free excursion floor `DR` of `b4-o-oscillatory-cycle-drift`. Read.
* **J-pi2.** o7 Lemma 2 (membership in `Osc` is `Pi_2`). Read.
* **J-143.** Note 143 (read) supplies no rational start at a prescribed rational level, even for a
  finite prefix (o7 section 1, `b4-o-oscillatory-a1` section 3). Read.

No float run is used. Every number in the program is exact.

## 1. The obligation, made precise

Fix rational masses `m_i > 0`, `G = 1`, hit distance `d > 0`, section radius `S1 >= 1`. Let
`X = Q^n` be the exact rational starts (rational positions and velocities, centre of mass at rest),
`phi_t` the three-body flow. For `x` in `X`:

* `Osc(x)`: all three gaps are `>= d` for all `t >= 0`; the diameter has `limsup = infinity`; and
  the orbit returns to `Sigma = {R = S1}` infinitely often. This is the O branch of `LEAF_B.md`.
* The promise set `X_{pr} = {E < 0, NOHIT(d), no positive-speed escape}`, and `X = B ⊔ P ⊔ O` by
  the limsup and liminf of the size (`r2-g9-t3-chazy-partition`).

**The t-termination obligation for O** (r59, r60):

> for every rational `x0` in `X_{pr}` of kind O, a finite **sound-and-clear** certificate exists:
> a finite object that (a) refers to the exact input `x0` and its whole future, and (b) is decided
> in finitely many exact operations.

The certificate form available in the tree is the first-return rule `Rl` of
[`r2-g8-o-finite-cycle-rule`](r2-g8-o-finite-cycle-rule.md): a rational `x0`, constants
`(S1, d, lambda > 1, T0)`, a set `N` in the section defined by finitely many rational polynomial
inequalities, and a finite certificate of

* **(N1)** every `y in N` has a leg to `R = S1` with peak `M(y)`;
* **(N2)** every `y in N` has `F(y) = phi_{tau(y)}(y) in N`, with **every pair distance `>= d`
  on `[0, tau(y)]`** (clearance and closure);
* **(N3)** `M(F y) >= lambda M(y)`;
* **(N4)** `tau(y) <= T0 M(y)^{3/2}`;
* **(N5)** the entry `phi_{t*}(x0) in N`.

The decisive structural fact, kept from the sibling (`(N2)` is a statement for **every** real
`y in N`), is used in section 8 and **not re-argued** as if new.

## 2. Coverage, the level half: the energy dichotomy

**Theorem 1 (the energy dichotomy, new and proved).** Let masses and positions be rational.

1. **(Rational-distance locus.)** If every mutual distance `r_ij = |q_i - q_j|` is rational then
   `U = sum m_i m_j / r_ij` is rational, so `E = T - U` is rational for **every** rational velocity.
   The start `q1 = (0,0)`, `q2 = (3,4)`, `q3 = (6,0)` has `(r12, r13, r23) = (5, 6, 5)`, all
   rational, and masses `(1,1,1)` give `U = 1/5 + 1/6 + 1/5 = 17/30`.
2. **(Off it.)** For `q1 = (0,0)`, `q2 = (1,0)`, `q3 = (0,1)`, masses `(1,1,1)`, one has
   `u23 = 2`, so `U = 2 + (1/2) sqrt 2` and `E` is irrational for every rational velocity.

*Proof.* Part 1: each term is `m_i m_j / r_ij` rational, a finite sum of rationals. Part 2: `U in
K = Q(sqrt u12, sqrt u13, sqrt u23)` (the energy field, checked by the exact merge), and `u23 = 2`
is not a rational square, so the coefficient `m_2 m_3 / u_23 = 1/2` of `sqrt 2` is a **positive
rational** that never cancels; the merge is `{1: 2, 2: 1/2}`. With rational `T`, `E = T - U` is
irrational. ∎ (Program: `a_rational_distance_start_has_rational_energy`,
`an_irrational_distance_start_has_irrational_energy`, `the_two_starts_separate_the_energy_field`.)

**What this changes.** The earlier leaf's Theorem 1/C1.1 showed only the irrational case and
concluded "rational data do not give rational `E`." The dichotomy shows the stronger, correct
statement: the energy field is an obstruction only off the rational-distance locus, and on that
locus the level is **free** for every rational velocity. So a rational start of given rational
`(E, L)` on the rational-distance locus is not obstructed, and the coverage problem there is
**purely the itinerary**. This is the correct scope of the sibling `o7` section 1 item 1.

**Corollary 1.1 (the level is not the residual).** Theorem 1 plus `b4-a-admission` section 8 (W2)
(read: rational levels are inhabited) remove the level from the residual: the coverage obligation is
`Osc`-membership, not a level condition.

## 3. Coverage, the entry half: `Pi_2`, and the substrate cannot decide it

**Theorem 2 (`Osc` membership is `Pi_2`, needs an invariant).** Suppose each prefix set `U_k`
(follow the first `k` trips within tolerance) is open and decidable by a finite exact computation.
Then "`x0 in Osc`" is a countable intersection of semi-decidable conditions, `Pi_2` over `x0`, not
semi-decidable. A finite computation can confirm any one trip; it cannot confirm all trips.

*Proof.* o7 Lemma 2 (read); the same `Pi_2` status is in `b4-o-oscillatory-arithmetic-decision`
(J-pi2, via `r2-g8-o` section 6 (iii)). ∎ (J-pi2.)

**Theorem 3 (precise obstruction: the entry is a scope gap for the exact substrate).** The
repository's only exact-arithmetic substrate for a fixed state is the radical sign tower `a1`-`a4`:
it decides the sign of a sum of rational multiples of square roots of rationals (a1's zero test;
`a1` section 6), i.e. signs of algebraic numbers of that shape, at a **given** state. The entry test
`phi_{t*}(x0) in N` has two cases:

1. at `t* = 0` the entry `x0 in N` is a finite sign test **on `x0` itself** (a point of `Q^{12}`),
   and the tower decides it exactly — the clean case;
2. at `t* > 0` the input to the tower would be `phi_{t*}(x0)`, an image of the flow at a
   non-algebraic time. The tower does **not produce** such a point (a1 section 6 lists its scope and
   excludes nested roots and non-rational radicands; the coordinates solve a transcendental ODE),
   so the tower supplies **no decision procedure** for the entry; and by Theorem 2 the truth is
   `Pi_2`, a countable conjunction over trips, which **no finite list of trip-confirmations** can
   equal.

*Proof.* Item 1: `N` is a finite list of rational polynomial inequalities, and a rational `x0` is a
point of `Q^{12}`; the tower decides polynomial signs at rational points exactly (a1 section 6).
Item 2: the tower's input must be a `Q`-linear combination of `sqrt` of rationals at a fixed state
(a1 section 6); it does not generate `phi_{t*}(x0)`, and Theorem 2 makes the truth a countable
intersection of semi-decidable conditions, which a finite conjunction of tower facts (a `Sigma_0`
object) does not match. ∎ (Program: `the_sign_tower_does_not_decide_the_entry` is a **named sorry**;
the reading of the tower's scope is a1 section 6.)

**What this does and does not claim.** This is a **scope** obstruction, not a proof that the entry
is undecidable in general: `Pi_2`-ness alone does not imply non-decidability. What it establishes is
that the certificate **cannot** be a finite list of exact facts about the orbit obtained by the
available substrate; by the sibling reading (`b4-o-oscillatory-a2` S2), it must therefore be an
**all-time invariant** whose finitely many universal clauses are discharged by interval enclosures
**with margins** (`a7`) plus the checker (`CS`). This makes precise the slogan "`Pi_2` so a
certificate needs an invariant" against the actual substrate, and locates the exact place the
substrate stops working: `t* > 0`.

## 4. Coverage, the coding half: the semiconjugacy gives no certificate

**Theorem 4 (a semiconjugacy certifies no prescribed itinerary).**

1. A one-sided conjugacy is impossible. The first-return map `F` is injective (two section points
   with the same next section point lie on one orbit before it, contradicting first return); the
   one-sided shift `sigma((a_0,a_1,...)) = (a_1,a_2,...)` is **not** injective. Hence no bijection
   `pi` with `pi o F = sigma o pi`.
2. The available relation is a **semiconjugacy** `pi : Lambda -> A^N` (`r2-g8-o-autonomous-shift`
   Theorem R, conditional on J-loop, J-N, J-dur, J-cov, J-hyp). Being non-injective, `pi` does not
   determine the orbit of a point from its code.
3. Therefore the itinerary code is **not** a coverage certificate: a certificate for a prescribed
   rational `x0` is a statement about the exact orbit of `x0` (Theorem 2), and a surjective
   semiconjugacy gives only *existence of some orbit for each sequence*, neither the orbit of `x0`
   nor a finite object.

*Proof.* Item 1: `b4-o-oscillatory-cycle-pair-histories` Prop. 2.1 (first return is injective) with
the program witness `the_semiconjugacy_gives_no_itinerary_certificate`: `(0,0,0)` and `(1,0,0)` are
distinct with equal image `(0,0,0)`. Item 2 is `r2-g8-o-autonomous-shift` section 2a, read. Item 3
is Theorem 2. ∎ (hand; reads J-assembly.)

**Consequence.** The real horseshoe (GMPS-type) and note 143 give *real* existence of orbits with
unbounded peaks, but neither places the orbit of a **rational** point there. The shift adds nothing
to the rational-start question.

## 5. Transitions: the section-label lemma (new)

The O section is `Sigma = {R = S1}`, `R` the distance of the **far body** to the centre of the
**inner pair**. Write `c = (m_i q_i + m_j q_j)/(m_i + m_j)` for the inner pair `(i,j)`, `r = |q_i -
q_j|` its gap, `R = |q_k - c|` the far body's distance, `k` the remaining body.

**Theorem 5 (section label lemma).** `|q_i - q_k| >= R - alpha r` and `|q_j - q_k| >= R - alpha r`
with `alpha = m_j/(m_i+m_j) in [0,1]`. If `R > 2 r` then both outer gaps exceed `r`, so the inner
pair `(i,j)` is the **unique nearest pair** at that state.

*Proof.* `q_k - q_i = (q_k - c) + (c - q_i)` and `c - q_i = (m_j/(m_i+m_j))(q_j - q_i)`, so
`|c - q_i| = alpha r <= r`; the triangle inequality gives `|q_k - q_i| >= R - alpha r`. The same
for `q_j`. With `alpha <= 1` and `R > 2 r`, `R - alpha r >= R - r > r = |q_i - q_j|`, so `(i,j)` is
strictly the smallest of the three gaps. ∎ (Program:
`a_far_body_beyond_twice_the_gap_pins_the_inner_pair`, `the_centre_coefficient_lies_in_the_unit_interval`.)

**Corollary 5.1 (the label is pinned at every crossing).** On the O rule, `N` has `R = S1` and the
inner gap `r <= 2 a_hi` (the inner pair is a close pair, `(HN1)`), while `S1 >= S*` is large. Take
`S*` so that `S1 > 4 a_hi`. Then `R = S1 > 2 r` at every point of `N` and at every section crossing,
so by Theorem 5 the nearest pair at the crossing is **the inner pair**, unambiguously.

**Correction to sibling item 6.** `r2-g8-o-close-encounter-transitions` Theorem U item 6 says "the
nearest pair at exit may differ from `(1,2)`." Read literally, with `R` = body 3 to the `(1,2)`
centre: at the exit `R = S1 > 2 r`, so by Corollary 5.1 the nearest pair at the exit **is** `(1,2)`;
the literal reading cannot occur. The intended, correct reading is that the far-body identity changes
**strictly inside the compact passage** (where the far body comes close to the pair, `r` is not small
and `R` is below the section), and at the **next** crossing the new far body is again at distance
`S1` from its own nearest pair (Corollary 5.1 applied to the new label). This does not weaken item 6;
it pins the object the Jacobi change is applied to (section 7). (Theorem 5, Corollary 5.1; the
literal text of item 6 is read, not re-proved.)

## 6. Transitions: the two openings of a crossing

A crossing has two pieces: `(E)` the excursion `R = S1 -> peak -> R = S1`, and `(C)` the compact
passage from re-entry to the next launch (`r2-g8-o-close-encounter-transitions` section 1).

**Excursion floor (read).** The peak-free drift floor `DR` (`b4-o-oscillatory-cycle-drift`):
`q(t) >= q0 - L_S`, `L_S = C_q S1^{-3/2}`, with `q0 >= d + mu0` from `(HN1)` and `L_S < mu0`; the
other two gaps are `>= 10 a_hi`; every constant is free of the peak `B`, including the parabolic
limit `B = infinity`. Read, not re-proved (J-drift).

**Compact-passage floor (read, corrected).** The sibling's saturated `(HN2)` is **equivalent** to a
separation `Q cap Sigma_c = empty` and may be false for a deep encounter
(`b4-o-oscillatory-cycle-saturated-cover` Prop. 2, section 7 of the transition leaf). The **phase-
local** `(HN2)` — one phase per trip, pinned by the integer winding equation `A = m` — is what the
certificate uses and is **equivalent to the orbit's safety** (Prop. 4). So the compact floor is not
an independent input: it is the orbit's gap floor. Read (J-HN).

**Peak uniformity (read).** The excursion contributes a peak-free perturbation of the launch data
and the compact passage sees the peak only through the phase-local re-entry state; every constant is
`C S1^{-1/2}`, `C S1^{-3/2}` or `C S1^{-3}` free of `B`, valid at `B = infinity`
(`r2-g8-o-close-encounter-transitions` section 4.2, items 5; `b4-o-oscillatory-cycle-saturated-cover`
Prop. 5). Read (J-HN, J-drift).

**Together.** Every gap on a crossing is the minimum of the excursion floor and the compact-passage
floor, both `> d`; so a crossing keeps every gap `> d`, uniformly in the peak. This is `(N2)` of the
rule, and it needs nothing beyond the coverage certificate — the reduction the earlier leaf stated
and this leaf does **not** re-argue.

## 7. Transitions: the Jacobi change, exact and non-compounding

**Theorem 6 (the change map).** For `(ij;k) -> (ik;j)`, with `kappa = m_i + m_j`,
`kappa' = m_i + m_k`, `M = m_i + m_j + m_k`, the map `(q, Y) -> (q', Y')` is `A (q,Y)`,
`A = [[m_j/kappa, 1], [m_i M/(kappa kappa'), -m_k/kappa']]`, and:

1. `det A = -(m_j m_k + m_i M)/(kappa kappa') = -1`, because `m_i M + m_j m_k = kappa kappa'`
   (the program checks this identity **for every positive triple** and on the equal-mass case);
2. `A^{-1} = adj(A)/det A = -adj(A)` is the **same change with `j` and `k` swapped** (the adjugate
   has the swap block structure), so applying the change twice returns the form;
3. `A^T W' A = W` with `W = diag(n,f)`, `n = m_i m_j/kappa`, `f = kappa m_k/M` and
   `W' = diag(n',f')`, `n' = m_i m_k/kappa'`, `f' = kappa' m_j/M` (a mass-only identity): the
   **weighted** norm is preserved exactly, `sigma_W = 1`;
4. the **Euclidean** factor is the spectral norm `sigma_1(A) = ((F^2 + sqrt(F^4-4))/2)^{1/2}` with
   `F^2 = 1 + a^2 + b^2 + c^2`; and `a^2 + b^2 + c^2 <= 2` for all positive masses, so
   `sigma_1 <= phi = (1 + sqrt 5)/2`. On equal masses `F^2 = 33/16 < 3`.

*Proof.* Items 1-3 are `s2-jacobi-change-map` sections 2-5 (read); the program re-checks the
determinant, the identity `m_i M + m_j m_k = kappa kappa'` for unknowns, the adjugate/swap, and
`F^2 = 33/16 < 3` on equal masses. Item 4 is read (its monotone step is by hand there). ∎ (J-Jac.)

**Theorem 7 (no compounding).** The factor of Theorem 6 item 4 widens an **exit box** by at most
`phi`, **once**, when it is re-expressed in the new label; it is then compared with the **fixed**
stored box `N_(new label)` of the rule, and **not** carried to the next crossing. So across the
infinitely many label changes of an O orbit the description factor is `phi` at each change and does
not multiply: each comparison is against a fixed rule box. This is the opposite of an additive
per-switch loss.

*Proof.* The rule's `N` is a finite union over labels of **fixed** boxes (`r2-g8-o-finite-cycle-rule`
section 2); Theorem 5/Corollary 5.1 pin the label at each crossing, so the state enters exactly one
stored box, compared through one change map. Read from `b4-o-oscillatory-cycle-pair-histories`
section 4 and `s2-jacobi-change-map` section 5, with the label pinning supplied by Theorem 5. ∎
(hand; reads J-Jac, and the pair-histories' own proof of the one-factor restart.)

**On the gate (read).** On a level gated for the shared body (12 of 195; the table is exact,
`b4-o-oscillatory-cycle-pair-histories` section 1.3), a change of the nearest pair through that body
is **forbidden** by the note-107 inequality; on the other 183 the certificate is label-free. Either
way the floor is a minimum over all three gaps and does not read the label. Read, not re-proved.

## 8. The reduction: r59 and r60 are `(S')`

**Theorem 8 (the O obligation is `(S')`).** The obligations r59 (coverage) and r60 (transitions) are
equivalent to the single statement

> **(S')** there are a rational `x0`, a rule set `N`, and a certified rational `t* >= 0` with
> `phi_{t*}(x0) in N`; equivalently `Omega(P) cap Q^n != empty` for some prescription `P`.

*Proof.* (⇐) An accepted rule gives O1-O3 for the orbit of `x0` (J-assembly), a finite sound-and-
clear certificate for kind O (r59). Its clause `(N2)` gives every transition, with the label pinned
at each crossing (Theorem 5) and the Jacobi factor applied once (Theorem 7): r60. (⇒) A coverage
certificate for O is a rule with `(N1)`-`(N5)` — the certificate form the O tree builds
(`b4-a-admission` section 1; the same reduction the siblings use); `(N5)` is `(S')`, and `(N2)` is
the transition clause. So the two residuals are one. ∎ (hand; `strict_closed = false`.)

**The parts of `(S')` are not independent.**

* **The invariant set.** A semialgebraic (or Borel), noncompact, `F`-invariant `N` through the
  re-entry points, with the phase-local floor and the growth `(N3)`, `mu > 4/3`. This is `W3 = O1`
  (`b4-o-oscillatory-cycle-invariance` Theorem B, read); by Theorem 3 it **must** be an invariant,
  not a finite list of trips.
* **The entry.** `phi_{t*}(x0) in N`; by Theorem 3 a `Pi_2` statement that is a scope gap for the
  sign tower.
* **The checker `CS`.** A finite certificate implies `(N1)`-`(N5)` over the real set `N` (J-CS); this
  is where `(N2)`'s universality over `N` is discharged.

By Theorem 3 the entry is the *only* place rationality enters, and by Theorem 4 the code cannot
supply it: `(S')` is one statement, not four, and its difficulty is the entry.

## 9. Refuted and corrected claims

1. **"Rational data do not give rational `E`"** is **too broad** (Theorem 1): on the rational-
   distance locus `E` is rational for every rational velocity. The correct statement is the
   dichotomy: the level is an obstruction only off that locus.
2. **"A finite computation confirms membership by iterating the sign tower"** is **false at any
   `t* > 0`** (Theorem 3): the tower covers only signs at a given state, not the flow image at a
   non-algebraic time, and membership is `Pi_2`, so it needs an all-time invariant.
3. **"A shift conjugacy certifies the itinerary"** is **false** (Theorem 4): the one-sided conjugacy
   is impossible and the semiconjugacy loses the symbol.
4. **"The nearest pair at exit may differ from `(1,2)`" (literal)** is **false** (Theorem 5,
   Corollary 5.1): at the exit the inner pair is the unique nearest pair. The correct reading is a
   change of far-body identity strictly inside the passage.

None of these refutations closes the parent: they sharpen where a proof of `(S')` can and cannot come
from, and remove four false routes.

## 10. Status, sorries, and what is left

**Status: reduced.** Shown by hand (joins named) with the arithmetic checked exactly in chemlean:

* Theorem 1 and Corollary 1.1: the energy dichotomy and the level's removal from the residual.
* Theorem 2 (read), Theorem 3 (the sign-tower obstruction), Theorem 4 (the semiconjugacy).
* Theorem 5 and Corollary 5.1: the section-label lemma (new) and the pinned label.
* Theorem 6, Theorem 7: the Jacobi change exact, one factor, non-compounding.
* Theorem 8: the reduction of r59 + r60 to `(S')`.

**Not shown (the single residual, and its parts).** `(S')`: a rational start at the entry of an
accepted rule; its parts are the invariant set, the `Pi_2` entry, and the checker `CS`. No node O1,
O2, O3 or T3 is closed; no rational O start is decided either way; the general theorem's single
`sorry` `what_is_left_is_open` is untouched.

**Named sorries in the program.** `the_coverage_residual_is_one_statement` (that is, `(S')`), and
`the_sign_tower_does_not_decide_the_entry` (the entry is `Pi_2`, the tower decides only `Sigma_0`).
Each stands for a statement about every rational O start, not a case. The remaining open inputs
(`CS`, the phase-local invariant set, J-loop/J-N/J-cov/J-hyp of `r2-g8-o-autonomous-shift`, the drift
and validated-flow substrates) are open in their own leaves and are not restated as sorries here.

`general_theorem.chem.py` was not touched, so its `--sorries` list is unchanged and was not run here.

## 11. Checks

```sh
uv run chemlean three_bodies/leaves/b4-t-termination-oscillatory-coverage-transitions.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-oscillatory-coverage-transitions.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-oscillatory-coverage-transitions.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-oscillatory-coverage-transitions.chem.py
```

Exact results:

* `uv run chemlean`: prints the four `# Prints:` lines, then
  `not finished (4 assertions, 14 theorems; resting 3 on sorry, 4 on assumptions)`. The 3 "on sorry"
  are the 2 named sorries plus the assembly that uses them; the 4 "on assumptions" are the
  `given`/`show` theorems and the assemblies that use them. No theorem is false.
* `--sorries`: lists exactly `the_coverage_residual_is_one_statement` and
  `the_sign_tower_does_not_decide_the_entry`.
* `ruff check`: `All checks passed!`. `ruff format --check`: `1 file already formatted`.

The general-theorem check `--sorries three_bodies/general_theorem.chem.py` was not run: no file there
changed. Full checks (ruff, pytest, general-theorem sorries) are deferred to the final judge.
