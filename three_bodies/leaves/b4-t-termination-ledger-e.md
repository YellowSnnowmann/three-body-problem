# b4-t-termination-ledger-e. Class E: the P2 equality core, decided on the floor family

Serves node **T1** of [LEAF_B.md](../../LEAF_B.md), ledger class **E** ("zero-speed departure"),
second pass. Covers the inventory residuals **t-termination-r7** (ledger class E),
**t-termination-r18** (t1 sign Part B, the equality test at the critical speed) and
**t-termination-r56** (P2 separation) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10. It owns
the two ledger rows

    P2.EQUALITY     "Delta = 0 at the critical speed"
    P2.EXACT_STATE  "the exact crossing state"

of [t1-hypothesis-ledger.md](t1-hypothesis-ledger.md) section 5 (class E = those two rows). Kind:
new-math assembled on the c3-p2 core.

**Status: reduced.** Class E is not closed on the true perturbed orbit and cannot be closed here.
But this pass decides it on a concrete infinite family and sharpens the obstruction; it corrects
the first pass's status line "no rational start is decided either way".

Proved (conditional on the named base **H16** = note 16, a hand proof under review, and on named
textbook facts, each marked):

- **Theorem P (NEW, positive).** Class E is **decided** on an explicit infinite family of rational
  section states: the *floor family* of [b4-p-parabolic-b5](b4-p-parabolic-b5-exact-arithmetic-exclusion.md)
  Theorem D (numerator `N != 0`, `C_W b2 d q < S^2`), together with the circular Kepler-locus
  complement of its Theorem C. On that family `Delta != 0` is decided by exact integer arithmetic,
  and an **explicit computable separation** `phi` exists (the separation half of L1 holds there).
- **The Kepler-limit closure (NEW).** In the unperturbed limit `v*^2 = 2K/S - |b|^2/S^2` (the
  critical shot has `D = 0`), both rows of class E are decided: equality is a rational test and
  the exact state is the radical `sqrt(2K/S - |b|^2/S^2)`.
- **B1** (`Delta != 0` semi-decidable), **B2** (no robust certificate accepts a point of `Sigma`),
  **B3** (equality decidable for algebraic comparison values), and the separation equivalence:
  these are the first pass's corrected targets, kept and reproved.

Open, and named: the **residual**, split into two logically independent halves (NEW sharpening) —
**existence** (a rational state on `Sigma`) and **effective separation** (a uniform computable
`phi` on the residual). The validity of `phi` is `Pi^0_1`. Program:
[the checks](b4-t-termination-ledger-e.chem.py) (32 theorems; `--sorries` lists four).
`strict_closed` is **false**.

## Sources, and whether I read them

| Source | Status |
| --- | --- |
| [t1-sign-and-equality-verifier](t1-sign-and-equality-verifier.md) (Theorem 3, Parts A and B) | **read in full** |
| [t1-hypothesis-ledger](t1-hypothesis-ledger.md) (sections 5, 6) | **read in full** |
| [p2-no-algebraic-certificate](p2-no-algebraic-certificate.md) (N1 to N5, Z_Q) | **read in full** |
| [r2-g5-p2-no-open-certificate-for-equality](r2-g5-p2-no-open-certificate-for-equality.md) | **read in full** |
| [c3-p2-s2-l1-decidable-iff-computable-separation](c3-p2-s2-l1-decidable-iff-computable-separation.md) | **read in full** |
| [b4-p-parabolic-b2-computable-separation-equivalence](b4-p-parabolic-b2-computable-separation-equivalence.md) | **read in full** (L1, Post, Theorem O, the global form) |
| [b4-p-parabolic-b5-exact-arithmetic-exclusion](b4-p-parabolic-b5-exact-arithmetic-exclusion.md) | **read in full** (Theorem D, Theorem C, PAR-2) |
| [b4-p-parabolic-b3-robustness-barrier](b4-p-parabolic-b3-robustness-barrier.md) | **read in full** (Theorem R, R0, R1) |
| [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) | header, section 0, Theorems A/B/C1 read |
| [b4-x-integration-p2-equality](b4-x-integration-p2-equality.md) | header, section 0 read (FR1, D4, item 18) |
| [CORE-c3-p2.md](CORE-c3-p2.md) (sections 1, 2, 4, 5, 6) | **read in full** |
| `LEAF_B.md`, `CONTINUE.md`, `b4-x-integration-ledger-rows.md` section 5, `B-NONH-AUDIT.md` sections 8 and 10 | **read in full** |
| note 16 (H16, `notes/16-b-radial-graph.md`) | **not read.** Used only as the leaves above state it. A hand proof that needs review |
| Chazy, McGehee, Marchal-Saari, BFM, GMPS, van der Hoeven, Pila-Wilkie, Herman | **not read, quoted only.** Nothing rests on them |
| Post's theorem, computable reals, continuous dependence of an ODE flow, real algebraic numbers, Kleene's recursion theorem | textbook; **not read in repo form** |

## Joins by reading (no program checks them)

* **J-E0.** H16 (note 16) and [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md)
  Theorem A: for each section datum `d` the turn set is `[0, v*)`, the fast set is `(v*, vmax]`,
  `Sigma = {Delta = 0}` is the graph of `v*`, and with `D = S w - 2K` (`w = |V|^2`, `K` the total
  mass), `Phi` the critical value of `D` at `v*`, `sign(D - Phi) = sign(Delta)`. Theorem B:
  `Sigma = W^s_loc(N)`. Theorem C1: `Sigma` is a `C^1` hypersurface, closed, nowhere dense, null.
* **J-E1.** [r2-g5-p2-open-searches-halt-off-sigma](r2-g5-p2-open-searches-halt-off-sigma.md): the
  two outcomes are open and each has a finite witness. Hence `Delta != 0` is Sigma^0_1 per
  instance (B1).
* **J-E2.** [r2-g5-p2-no-open-certificate-for-equality](r2-g5-p2-no-open-certificate-for-equality.md)
  and [b4-p-parabolic-b3](b4-p-parabolic-b3-robustness-barrier.md) Theorem R: a robust test around
  a point of `Sigma` contains both signs of `Delta`, so a robust certificate sound for `Sigma` is
  empty (B2).
* **J-E3.** [t1-sign-and-equality-verifier](t1-sign-and-equality-verifier.md) Theorem 3 (via
  Theorem 2 and section 3): algebraic equality and sign are decidable (B3).
* **J-E4.** [c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md) and
  [b4-p-parabolic-b2](b4-p-parabolic-b2-computable-separation-equivalence.md) Theorem L1: `Z_sec`
  is decidable iff a computable separation `phi` exists; and (b2 section 5) `Z_sec` is decidable
  iff `Z_sec` is c.e.
* **J-E5.** [p2-no-algebraic-certificate](p2-no-algebraic-certificate.md) N4: the validity of
  `phi` is the Pi^0_1 sentence "no rational state has `0 < |Delta| < phi`"; no finite run settles
  it.
* **J-E6.** [b4-p-parabolic-b5](b4-p-parabolic-b5-exact-arithmetic-exclusion.md) Theorem D (the
  floor `|D| >= 1/(b2 d q)` off the Kepler locus, and the work bound `|Phi| <= C_W/S^2`) and
  Theorem C (`d_4 != 0` for circular rational data).
* **J-E7.** [b4-p-parabolic-b2](b4-p-parabolic-b2-computable-separation-equivalence.md) Theorem O:
  a computable `v*` on a decidable domain whose zero set is co-c.e. but not c.e., hence
  undecidable with no separation. So the uniformity in J-E4 is a genuine extra input.

## 0. The obligation, exactly

The T1 ledger has 40 rows; the six non-clearance classes `L, K, Rt, Z, E, W` own the 15
promise-open rows, plus clearance `C` under the total reading. Class E owns exactly `P2.EQUALITY`
and `P2.EXACT_STATE`; the obligation is their conjunction: a decidable relation `V_E(x, w)` that
is **sound** (`Accept(x, w)` implies the start has a zero-limit-speed departure) and **complete on
class E** (every such start has an accepted `w`). `LEAF_B.md`'s P2 row states the target as "prove
the radial speed equals the critical value of note 16, or give another proof of departure with
speed tending to zero".

The relation acts on two sets that the first pass did not separate:

* the **section states** `x = (d, v)` — the rational points where the separation equivalence
  (J-E4) lives, and where `P2.EQUALITY` is a question about `Delta = v - v*(d)`;
* the **crossing states of the true orbit** — values of the flow, transcendental from the second
  crossing on. Here `Delta` compares two computable reals.

Class E on section states is what Theorem P and the separation equivalence address; class E on
true crossing states is the global version, which needs the uniform computability of the `k`-th
crossing (join S2 of b2) and is not reached here.

## 1. Theorem P: class E is decided on the floor family (NEW)

**The sign identity (checked).** On the section `D - Phi = S(v^2 - v*^2) = S(v - v*)(v + v*)`,
and `v + v* > 0` by H16, so `sign(D - Phi) = sign(Delta)`. Hence an exact rational test on `D`
decides `Delta != 0`. Program:
`the_sign_of_the_outer_energy_gap_is_the_sign_of_delta`.

**The floor (checked, J-E6).** Write `2K = a2/b2`, `S = n/d`, `w = p/q` in lowest terms and
`N = b2 n p - a2 d q`. Then `D = S w - 2K = N/(b2 d q)` (b5 Theorem D); if `N != 0` then
`|D| >= 1/(b2 d q)`. Program: `the_outer_gap_is_the_exact_floor_of_the_numerator`.

**Theorem P.** Assume H16 (so the work bound `|Phi| <= C_W/S^2` of Prop W holds). Let `x` be a
rational section state with rational `(S, w)`, `N != 0` and `C_W b2 d q < S^2`. Then
`|D| > C_W/S^2 >= |Phi|`, so `D != Phi` and

    Delta(x) != 0,

and this is decided by a finite exact integer computation. Moreover `phi(x) =
(|D| - C_W/S^2)/(2 S vmax) > 0` is an **explicit computable separation** on the family, so by
J-E4 (`L1`, `<=`) `Z_sec` is decided on the family. The complement, `N = 0`, is the Kepler locus
`w = 2K/S`; there b5 Theorem C gives `d_4 != 0` for **circular rational** data, and b4-x's D4
(conditional on b4-x's named `NF_1` and `C_5`) excludes it at large `S` with
`sign(Delta) = -sign(d_4)`. So the two together decide every
rational section state on the *floor family* (generic case and circular Kepler locus).

*Proof.* `D != Phi` is immediate since `|D| > |Phi|`. The separation: `D - Phi = S(v+v*) Delta`
(J-E0), so `|Delta| = |D - Phi| / (S(v+v*)) >= (|D| - |Phi|)/(2 S vmax) >= (floor -
C_W/S^2)/(2 S vmax) = phi > 0`; all quantities are rational and computable. The circular case is
b5 Theorem C with b4-x D4. ∎ (J-E0, J-E6.)

*What Theorem P is, and is not.* It is a **sound decidable** relation that is **total on the floor
family**: each such state is decided "not on `Sigma`", by exact integer arithmetic with no
enclosure and no float. It is **not** completeness: no state on `Sigma` is accepted, and none is
known. So it closes the *refutation* half of `P2.EQUALITY` on a concrete infinite family, and
leaves the *existence* half. This is new against the first pass, whose status line read that no
rational start is decided either way.

## 2. The Kepler-limit closure (NEW)

In the unperturbed limit the outer problem is Kepler and the critical shot is the parabolic escape
(b5 section 2, [p2-no-algebraic-certificate](p2-no-algebraic-certificate.md) section 4): the
critical value of `D = S w - 2K` is `Phi = 0`, so `w* = 2K/S` and

    v*^2 = w* - |b|^2/S^2 = 2K/S - bsq/S^2,     bsq = |b|^2,

a positive rational (`|b|^2 < 2KS`). Then:

- **`P2.EQUALITY`.** `v = v*` iff `v^2 = 2K/S - bsq/S^2` (with `v > 0`, using `v + v* > 0`), an
  exact rational test. Decided.
- **`P2.EXACT_STATE`.** `v* = sqrt(2K/S - bsq/S^2)` is an explicit radical — rational when the
  radicand is a rational square, else a quadratic irrational `a + b sqrt(s)`. The radical-sum test
  of section 3 (B3) decides equality and order with it. So the exact crossing state is returned as
  an exact algebraic number.

So **both rows of class E are decided in the Kepler limit**, fully and with no sorry. Program:
`class_E_is_closed_in_the_kepler_limit` (the radial case `bsq = 0` and the spin case `bsq = 4`),
`equality_is_decided_when_the_critical_speed_is_a_quadratic_irrational`.

*Scope.* The Kepler limit is the unperturbed model, not the perturbed three-body `v*`; the whole
difficulty of the true problem is the tidal correction `Phi = d_4 S^-2 + ...` to the critical
value, which has no known algebraic form (p2-no-algebraic-certificate section 4.3). So the Kepler
closure locates the difficulty exactly at the tidal correction, and does not touch the true row.

## 3. B1, B2, B3 (the corrected targets, kept)

**B1.** Assume H16. For a section state with `v` in the interior of the speed range, `Delta != 0`
is Sigma^0_1: a finite computation witnesses it (a strict turn below `v*`, or `R'^2 > 4/R` with a
certified prefix above). At `v = v*` neither search halts. Program:
`every_state_off_the_threshold_has_exactly_one_finite_outcome_witness`,
`the_two_searches_decide_the_inequality_but_never_the_equality`. (J-E1.)

**B2.** A section predicate is **robust** when `C(x)` implies `C` on an open neighbourhood. If `C`
is robust and sound for `Sigma`, then `C` is empty: any open set meeting `Sigma` meets both signs
of `Delta` (H16 keeps `v*` strictly inside the speed range). So no bracket or enclosure, however
narrow, proves `Delta = 0`. Program:
`a_robust_test_around_the_threshold_accepts_points_of_both_signs`,
`bracketing_the_threshold_never_proves_equality`. (J-E2, Theorem R of b4-p-parabolic-b3.)

**B3.** Let `u` and `g` be real algebraic numbers given as radical sums of positive rationals.
Then `u = g` is decidable (coefficient vanishing) and `sign(u - g)` is decidable (interval
refinement), by the exact algorithm of t1 Theorem 2. For general real algebraic numbers,
equality and sign are decidable by root isolation; that part is the textbook join J-E3. Program:
`algebraic_state_equality_is_decided_by_the_radical_sum_test`; the hand proof of the
square-root independence is the sorry `sqrt_independence_for_zero_test`.

**The two alternatives of the lemma coincide (NEW).** The lemma offers "an exact test of equality
at `v*`" *or* "another finite proof of departure". By B2, a finite proof built from strict
finite-time inequalities is robust, hence sound for `Sigma` only if empty; so a finite proof of
departure must be a **non-robust (closed)** condition. And a closed decidable condition that is
sound for `Sigma` and applied at a state *decides* `Sigma` there. So the second alternative is not
a different route: it is the same decision of `Sigma`, needing the same exact algebraic
characterisation of `v*`. Program: `the_two_alternatives_of_the_lemma_are_the_same_obligation`.

## 4. The separation equivalence and the uniformity obstruction (NEW sharpening)

**Lemma L1** (J-E4; restated from b2 Theorem L1 and c3-p2-s2-l1, proof there). Assume H16 (a+),
H16 (c), J1, J3, J5. Then `Z_sec` is decidable iff a computable separation `phi > 0` exists with
`Delta != 0 => |Delta| >= phi`; and (b2 section 5) `Z_sec` is decidable iff `Z_sec` is c.e. (its
complement is c.e. by B1). Program: `the_separation_zero_test_is_correct_on_a_nonzero_value`,
`..._on_a_zero_value`, `a_decidable_equality_supplies_a_separation_function`,
`decidable_equality_and_a_computable_separation_are_equivalent`,
`the_separation_lower_bound_is_pointwise_not_uniform`.

**The sharpening (NEW).** For a **fixed** rational datum `d`, the slice `Z_sec(d) = {v in Q :
v = v*(d)}` is either empty (`v*(d)` irrational) or the rational singleton `{v*(d)}`. Both are
decidable subsets of the rationals. So `Z_sec(d)` is **decidable for every fixed `d`**, and the
whole obligation of class E is **uniform** decidability over all `d` — equivalently a single
uniform `phi`. Program: `a_fixed_datum_has_a_deciding_machine_for_its_own_slice`.

This is a genuine extra requirement, not an artefact of the proof: by b2 **Theorem O** (Kleene's
recursion theorem) there is a computable `v*` on a decidable domain whose zero set is co-c.e. but
not c.e., hence undecidable and with no separation. Program:
`uniformity_is_the_whole_content_of_class_E_by_lemma_O`. (J-E7.)

So the first pass's phrase "no finite run settles the validity" is imprecise about what is missing:
it is not that some finite computation would decide an instance — no instance is hard — but that no
uniform finite rule produces `phi` for all data at once. The gap is uniformity.

## 5. The residual: two independent halves (NEW)

The residual is the complement of the floor family and the circular Kepler complement: the
eccentric Kepler-locus states, small-`S` states, and everything at later crossings. On it, class E
carries two **logically independent** obligations, which the first pass merged into one:

* **Existence (`Z_Q`).** Is there a rational section state on `Sigma`? If none, class E is
  vacuous. This is a `Sigma^0_2` question; a witness refutes emptiness, and no finite search
  settles it (p2-no-algebraic-certificate N4, Z_Q). Program:
  `a_rational_state_on_sigma_is_known_or_excluded` (open), and the one-point refutation model in
  `the_residual_splits_into_existence_and_effective_separation`.
* **Effective separation.** A computable `phi` valid on the residual, i.e. the `Pi^0_1` sentence
  "no rational state off `Sigma` has `0 < |Delta| < phi`". A finite run refutes it only by
  producing a bad state (`Sigma^0_1`), and never proves it. Program:
  `finitely_many_samples_cannot_prove_the_validity_sentence` (33 exact samples agree, one point
  after them differs) and `an_effective_separation_exists_on_the_residual_states` (open). (J-E5.)

The two have different logical form (a one-point refutation beside an all-states validity), so
neither implies the other; a full class E closure needs both. `v*` has no known algebraic
characterisation, so B3 is confined to the algebraic-comparison and Kepler cases, and does not
reach the perturbed residual.

## 6. The H interface

Class E **does not touch the subtree H** (the polar band, nodes H1 to H7 and H771 to H774). Every
carrying leaf is in the `p-parabolic` / `x-integration` group and none is an `h-*`, `r3-*`, `h4-*`
or `CORE-H-*` leaf (checked by
`class_E_is_carried_by_the_p_parabolic_group_and_touches_no_subtree_H_leaf`). So there is no
dependency to hand to the H fleet and no interface to state. The base it does rest on is **note 16**
(H16), a separate hand proof under review, named by the sorry
`h16_the_graph_the_sign_dichotomy_and_the_work_bound`, plus the joins J-E0 to J-E7 above.

## 7. What is shown, and what is not

Shown (conditional on H16 and the named textbook facts): the sign identity (section 1); **Theorem P**
(class E decided on the floor family, with an explicit `phi`, section 1); the **Kepler-limit
closure** of class E (section 2); B1, B2, B3 and the coincidence of the lemma's two alternatives
(section 3); the separation equivalence and the **uniformity sharpening** (section 4); the **two
halves** of the residual (section 5). The program checks the algebra and the finite models exactly,
with no float.

By hand (joins J-E0 to J-E7): the reading of H16 and the sources; the join of each model to the
flow; the equivalence of L1 (quoted from b2 / c3-p2-s2-l1, not re-proved); Theorem C's parity
argument for all integers (PAR-2 of b5); Theorem O's diagonal (b2).

Not shown: any decision of class E on the **residual** — the eccentric Kepler loci, small `S`, and
later crossings. No rational section state on `Sigma` is known, and none on the residual is
excluded; the uniform `phi` on the residual is the open hard core. `--sorries` lists four:
`sqrt_independence_for_zero_test` (the hand proof of section 3), `h16_...` (the named base),
`a_rational_state_on_sigma_is_known_or_excluded` (existence) and
`an_effective_separation_exists_on_the_residual_states` (separation).

This leaf supersedes the class E *status* of the first pass; it edits no old leaf, and re-proves
none of the detailed dynamics, which live in
[p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md),
[b4-p-parabolic-b2](b4-p-parabolic-b2-computable-separation-equivalence.md),
[-b3](b4-p-parabolic-b3-robustness-barrier.md), [-b5](b4-p-parabolic-b5-exact-arithmetic-exclusion.md)
and [b4-x-integration-p2-equality](b4-x-integration-p2-equality.md).

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-t-termination-ledger-e.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-ledger-e.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-ledger-e.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-ledger-e.chem.py
```

Result: `not finished (32 theorems; resting 4 on sorry)`; `--sorries` lists
`sqrt_independence_for_zero_test` (the hand proof of square-root independence),
`h16_the_graph_the_sign_dichotomy_and_the_work_bound`,
`a_rational_state_on_sigma_is_known_or_excluded` and
`an_effective_separation_exists_on_the_residual_states`; `ruff check` and `ruff format --check`
clean. Full ruff, pytest and `--sorries` on `general_theorem.chem.py` belong to the final judge. No
float run was made; every number in the program is an exact fraction.
