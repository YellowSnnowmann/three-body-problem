# b6-focus-p-p2-a1: P2 equality at the actual crossing state, direct attempt and blocker

Serves the exact child **p2** of node P of `LEAF_B.md`: *at the actual crossing state prove
`Delta = v - v* = 0`, or prove zero-speed departure another way*. Assigned residuals: a
computable separation of `Delta`, a decider or a rational point, and the Post-theorem joins;
an open enclosure or a narrow bracket must not be allowed to certify equality.

**Status: stuck, with a precise blocker.** The analytic implication at an *admissible*
crossing is an equivalence conditional on H16, and it is not the difficulty: if the orbit is
of kind P then `Delta = 0` at its last outward crossing (Lemma 1), and if `Delta = 0` there
then the orbit is of kind P (Lemma 2). What the child actually needs is the **recognition**
direction from the rational start, and that is the open P2 core. Four obstructions are
proved or cited, none of them a counterexample: no open or bracket certificate (Theorem B1),
no finite exact ladder (Theorem B2), the `Pi^0_1` / separation barrier (Theorem B3), and the
missing input plus the strict H16 margins (Theorem B4). No statement below is weakened. No
rational start is shown to be of kind P, and none is excluded. `strict_closed = false`.

Program: [the checks](b6-focus-p-p2-a1.totum.py). It proves 13 exact scalar facts with **zero
`sorry`**; it proves no dynamical statement. The dynamical inputs are named, not hidden.

## 0. The child, and the two readings of it

The parent P recognises a final zero-speed escape: the far body `k` leaves with
`R_k -> infinity` and `R_k' -> 0`, while the other two bodies stay a bound pair that never
hits. At the section `R = S >= S0`, with data `d` in the compact family `K` of note 16 and
radial speed `v`, the critical speed is `v*(d; S)` and `Delta = v - v*`.

- **(R1) implication.** *If the orbit after the crossing is a zero-speed escape, then
  `Delta = 0` at the crossing.* True, conditional on H16 (Lemma 1). It assumes the
  conclusion, so it cannot help recognise a start.
- **(R2) recognition.** *From the rational start and a certified prefix that locates the
  crossing, prove `Delta = 0` at that state.* This is the obligation of node P. It is open.

A proof of (R1) is not a proof of the child. The child is only useful to the parent in
reading (R2), and that is the reading tested here. The distinction is the same one
`b4-x-integration-fix-poq-assembly` section 5 draws between soundness and completeness.

## 1. Setting and hypotheses

Positive rational masses, `G = 1`, `E < 0`, NOHIT with a floor `d`, NOPOS. Fix the far body
`k` and the other pair `p`; `R = R_k`. The section is `R = S`, `S >= S0`. A crossing is
**admissible** when the inner state lies in the note-16 compact family `K` (inner energy
`<= -e0 < 0`, spin `>= s_min > 0`, `r <= a`) and `r <= a` at the crossing.

**H16** (note 16, a hand proof that its own header says needs review; not read here) is the
base: `v*` exists, is unique and continuous; the turn set is `(0, v*)` and the fast-escape
set is `(v*, vmax]`; an unresolved shot has `R -> infinity`, `R' -> 0`, and the inner state
stays in `K`. It is the hypothesis of every dynamical statement below. It is not proved in
this leaf or in the corpus.

We write `F(0) = |V|^2 - 2K/S = v^2 + |b|^2/S^2 - 2K/S` at the section, and
`Phi = F(0)` evaluated at `v = v*`.

## 2. The analytic implication is an equivalence (conditional on H16), and is not the task

**Lemma 1 (P => Delta = 0 at the last admissible crossing; on H16).** Let the orbit of a
rational start be of kind P for the far body `k`. Let `t_c` be its last outward crossing of
`R = S >= S0`, and assume that crossing is admissible. Then `Delta(t_c) = 0`.

*Proof.* Suppose `Delta(t_c) < 0`. By H16 Theorem A the shot from `t_c` turns: `R'` becomes
negative and `R` returns to `S` at a finite later time. Since the orbit is of kind P, `R`
tends to infinity, so it crosses `R = S` outward again after `t_c`; this contradicts that
`t_c` is the last outward crossing. Suppose `Delta(t_c) > 0`. By H16 Theorem A the shot is a
fast escape: the fast test `R'^2 - 4/R` is nondecreasing and positive, so `R'` has a positive
limit. This contradicts `R' -> 0`, which holds on a kind P orbit. Hence `Delta = 0`. QED.

**Lemma 2 (Delta = 0 at an admissible crossing => P; on H16).** If an admissible crossing
has `Delta = 0`, then the shot after it is the critical shot: `R -> infinity`, `R' -> 0`,
the inner pair stays in `K`, and it never hits. So the start is of kind P for `k`.

*Proof.* `Delta = 0` puts the state on `Sigma`, the graph of `v*` (H16 Theorem A/B). By H16
the critical shot is unresolved forever with `R -> infinity`, `R' -> 0`, and the inner state
stays in the compact family `K`. The parent hypothesis NOHIT gives a classical solution with
no collision, and `r <= a` makes the pair bound. QED.

So at admissible crossings the exact child is equivalent, conditional on H16, to being of
kind P. The hard content is not the implication: it is the recognition of the state as
admissible and on `Sigma` from the rational start. The rest of this file is about that.

## 3. The exact identity, and the only exact rational test

Let `F = S w - 2K` with `w = v^2 + |b|^2/S^2`. Then

    F(v) - F(v*) = S (v^2 - v*^2) = S (v - v*)(v + v*),      (3.1)

so `Delta = (F - Phi)/(S (v + v*))`, with `S > 0` and `v + v* > 0`. This is checked
(`delta_is_the_energy_defect_over_S_v_plus_vstar`,
`equality_is_the_outer_energy_at_the_critical_value`). It corrects the loose identity
`Delta = D - Phi` (a speed is not an energy) and shows the sign rule and the zero set are
both exact.

For a **rational section state**, write `2K = a2/b2`, `S = n/d`, `w = p/q` in lowest terms.
Then `F = N/(b2 d q)` with `N = b2 n p - a2 d q` a whole number. So:

- if `N != 0` and `S^2 > C_F b2 d q`, then `|F| >= 1/(b2 d q) > C_F/S^2 >= |Phi|`, hence
  `Delta != 0`, and `sign(Delta) = sign(N)`. This is an exact sound semi-decision of
  **non-equality**, with the sign (program: `a_nonzero_whole_numerator_gives_the_exact_floor`,
  `the_floor_beats_the_work_bound_above_the_threshold`; the work bound `C_F = 32 sqrt(2) K a^2`
  is Theorem 2(v) of `r2-g5-p2-equality-as-exact-energy-integral`, proved-conditional there).
  The threshold is a genuine extra hypothesis: masses 1, 3, 2 with `S = 1`, `w = 1` give
  `N = -11 != 0` but `S^2 = 1 <= 12`, so the test is silent
  (`off_the_locus_alone_does_not_reach_the_threshold`).
- if `N = 0` (the locus `S w = 2K`), the test is silent. On the locus `Delta = -Phi/(S(v+v*))`,
  so equality is exactly `Phi = 0`, a bounded-quantity test, not a rational one.

**The actual crossing state is not a rational section state.** For a general rational start
the crossing is a flow image at a real time, hence a computable real, not a rational tuple.
The exact numerator `N` does not exist for it. The rational test applies only to the subcase
of a rational start already on the section. For the actual crossing one has only enclosures,
and by Theorem B1 below no positive-width enclosure can certify equality.

## 4. Blocker I: no open, robust or bracket certificate

**Theorem B1 (no open certificate; on H16 / Theorem C1).** At fixed data `d`,
`Delta(d, v) = v - v*(d)` is `C^1` in `v` with `d Delta / d v = 1`. Hence at any point of
`Sigma` and any neighbourhood `U`, there are states in `U` with `Delta > 0` and states with
`Delta < 0`. No sound predicate whose accepting set is open at a point of `Sigma` can
certify equality.

*Proof.* `v -> v - v*` is affine with slope one. Take `v = v* +/- c/2` for `c > 0` small
enough that the two states stay in `U`; their defects have opposite signs (program:
`an_open_speed_box_around_the_threshold_holds_both_signs`). A sound predicate accepting an
open set containing a point of `Sigma` accepts one of them, and is unsound. QED.

Two consequences, with the arithmetic checked:

1. **A bracket of positive width never decides.** For any `vlo < v* < vhi` the bracket holds
   a state below the graph, the graph point, and a state above it
   (`a_positive_width_bracket_holds_both_nonzero_sides`). "Narrow" does not help; only zero
   width would, and a zero-width enclosure is the value itself.
2. **Equality is a minimum, not a crossing.** On `{tau = inf}` the quantity
   `I = F(0) + int F' = vinf^2` is nonnegative and vanishes exactly at `Delta = 0`
   (`r2-g5-p2-equality-as-exact-energy-integral`, Theorem 1, read in full). A bracket of
   radius `eps` around `0` cannot separate `I = 0` from `I = eps/2 > 0`
   (`a_value_below_the_bracket_radius_is_indistinguishable_from_zero`). No uniform positive
   separation exists near `Sigma` (`no_uniform_positive_separation_near_the_threshold`).
   The robust/interior form is Theorem R of `c3-p2-s2-l6` (quoted through
   `b4-a-admission-p2-separation-certificate`, read in full): no interior sound verifier
   accepts a P start.

This is the exact sense in which an open enclosure, a narrow bracket, or a robust semialgebraic
verifier cannot do the child.

## 5. Blocker II: no finite exact expansion or ladder certifies equality

The corpus has a sharp first rung and a sharp refutation of the finite ladder:

- **FR1** (`b4-x-integration-p-node` section 2, proved there on the hand lemma AD-1): for every
  `x'` in `K` and `S >= S0`,
  `|Phi(x', S) - d_4(x') S^-2| <= C_5 S^-3`, with an explicit rational `C_5`. On `D = 0` with
  `d_4 != 0`, this proves `Delta != 0` and its sign for `S > C_5/|d_4|`; it never proves
  equality. The threshold arithmetic is checked
  (`the_first_rung_gives_a_linear_threshold_and_no_equality`).
- **The first rung has a nonempty zero set.** For the circular 1:3 binary (`masses 1, 3, 2`,
  `a = 1`, `K = 6`, `mu = 3/4`, `m = 4`), `d_4 = (9/16)(1 - 3 cos^2 i)`: in the orbit plane
  `d_4 = 9/16`, at the magic angle `cos^2 i = 1/3` it is `0`, and from the pole it is `-9/8`
  (program: `the_first_rung_coefficient_has_a_nonempty_zero_set`). So `{d_4 = 0}` is
  nonempty and the first-rung exclusion does not cover it.
- **No uniform finite order.** The exact cancelling point of `c3-p2-s1-l5` (quoted through
  `b4-x-integration-p2-equality`, read in full) has `d_4 = ... = d_8 = 0` at a state that lies
  in the H16 family. So no uniform ladder order `<= 8` exists; l3's descent needs a first
  nonzero `d_{N*}` with `N*` possibly `>= 9`, and on a circular inner orbit the octupole
  `d_6` also vanishes. Beyond all orders the flat remainder is not controlled (the BS-S
  question of s1-l5 is open). The corrected exponent bookkeeping (p-node Theorem Dk) gives
  at most half a power of `S` per even rung and nothing on an odd one, so no rung beyond
  `N = 4` excludes anything new.

Every rung proves only `x not in Sigma`. None certifies equality. This is a method
obstruction, not a proof that equality fails anywhere.

## 6. Blocker III: recognition is `Pi^0_1`, and the child is equivalent to a separation

Fix the computability hypothesis of `c3-p2-s2-l1` (read in full): `Delta` is a computable
real on the rational section states, which H16 supplies. Let
`Z_sec = { x in D_sec : Delta(x) = 0 }`.

- `Z_sec` is `Pi^0_1`: it is the intersection over `n` of the decidable sets
  `{|A_n(x)| <= 2^-n}`, where `A_n` is a rational approximation to `Delta` with error
  `<= 2^-n`. Its complement `{Delta != 0}` is `Sigma^0_1`; this is exactly what the two open
  searches give (`TURN_s` halts on `Delta < 0`, `FAST_s` on `Delta > 0`).
- By Theorem S / L1 of `c3-p2-s2-l1`, the following are equivalent: `Z_sec` is decidable;
  `Z_sec` is c.e.; a sound-and-complete computable certificate scheme exists; a computable
  separation `phi > 0` exists with `Delta != 0 => |Delta| >= phi`. The proof is Post's
  theorem plus the exact zero-test arithmetic (`the_threshold_zero_test_needs_the_error_below_half_phi`).
- At a point of `Sigma`, both searches run forever. A machine that only dovetails `TURN_s`
  and `FAST_s` never halts at the actual crossing of a P orbit. A decider needs an
  additional magnitude, i.e. the separation `phi`, not a better search. The two sign
  semi-decisions are strictly weaker than computability (Theorem O of
  `b4-a-admission-p2-separation-certificate`, read in full, which builds an abstract witness
  where both sign sets are c.e. yet the zero set is undecidable).
- The global crossing version needs `J6`, a computable modulus of `v*` in `d`, and inherits
  the same equivalence (`c3-p2-s2-l1`, Theorem L1-glob). For a later crossing the state is a
  computable real of no known height; even the rational test of section 3 is unavailable.

So "prove `Delta = 0` at the actual crossing state" is not a single-state finite check. It is
the decision of `Z_sec`, equivalently the existence of `phi`, equivalently the existence of a
sound complete certificate scheme. None of the three is known; the exact rational test is
only a non-equality semi-decision. A rational point of `Sigma` would settle existence
(Proposition E of `c3-p2-s2-l6`, quoted through `b4-a-admission-p2-separation-certificate`),
but no rational point is known and none is excluded. The generic case `D != 0` is a
transcendence question about `Phi`; the algebraic-invariant route is proved impossible on the
GMPS channel region and open outside it (`c3-p2-s2-l5`, quoted; not read here).

## 7. Blocker IV: the input is not yet a certified object, and H16 has strict margins

Two further conditions block the child as stated, independently of the equality logic.

1. **The actual crossing is not yet computably produced with a certified past.**
   `p1-certified-prefix` has status **gap**: soundness is conditional on named textbook
   theorems and a correct directed-rounding implementation, and completeness is only a hand
   sketch. `p1-effective-section` is proved-conditional with seven `sorry`s and an effective
   `S0` above `10^780` (its section 4, read at header level). The crossing state that the
   child is supposed to evaluate is therefore not available as a certified object before
   those gaps close. A proof at "the actual crossing state" must include or inherit that
   location step.
2. **The H16 family has strict margins that kind P does not imply.** `K` requires inner
   energy `<= -e0 < 0` and spin `>= s_min > 0` (`p2-equality-is-stable-manifold` section 1;
   `p1-effective-section` section 1). The P definition of `LEAF_B.md` asks only that the
   other pair be bound and never hit; it imposes no strict energy or spin margin at the
   crossing. The p-node's `adm_k` *adds* admissibility as part of the certificate, so the
   child's scope is admissible crossings, not all P crossings. If "the actual crossing
   state" is read literally for every P start, the boundary strata (inner energy tending to
   `0`, spin tending to `0`) are outside `K` and H16 says nothing there
   (`the_family_margins_are_strict` checks the arithmetic of the strict inequalities). This
   is a scoping gap, not a counterexample: no orbit on such a boundary stratum is exhibited.

## 8. No counterexample, and what would close the child

There is no counterexample in this attempt. Lemma 1 shows a kind P orbit cannot have
`Delta != 0` at its last admissible crossing, conditional on H16. Nothing here exhibits a
rational start of kind P, so the existence question is untouched.

By `b4-x-integration-p-node` section 4 and `CORE-c3-p2` sections 4 and 6, a proof of the
child must supply one of:

1. a proof that `Z = W ∩ Q^n` is empty (no rational start of kind P);
2. a computable separation `phi` on the whole family, including the later crossings (and
   `phi` cannot be a function of `S` alone, because `|Delta| -> 0` as `d_4 -> 0` on `D = 0`);
3. an exact closed condition that lands a rational start on `Sigma` and on the grazing side
   of P3.

No one of the three is proved or refuted in the corpus. The child is therefore not closed by
a direct exact algebra proof from rational data: every rational computation is a semi-decision
of non-equality, and equality is a `Pi^0_1` condition whose decision is equivalent to `phi`.

## 9. What the program checks

`uv run totum three_bodies/leaves/b6-focus-p-p2-a1.totum.py` prints

```text
b6-focus-p-p2-a1: exact arithmetic of the P2 blocker checked; no equality certificate.
three_bodies/leaves/b6-focus-p-p2-a1.totum.py: ok (13 theorems; resting 6 on assumptions)
```

`--sorries` lists **no** sorry: the file has zero. The six "on assumptions" are the `given`
hypotheses of the scalar lemmas. Checked exactly: the identity `Delta = (F - Phi)/(S(v+v*))`
and the zero-set equivalence; both signs in any open speed box and any positive-width bracket;
the no-uniform-separation fact; the exact whole-numerator floor, the threshold comparison and
the silent below-threshold example; the zero-test error arithmetic; the `d_4` values
`9/16`, `0`, `-9/8`; the first-rung linear-threshold arithmetic; and the strict family margins.
`ruff check` passes and `ruff format --check` reports the file already formatted. No float is
used; every number is an exact fraction or an identity on unknowns.

## 10. Sources and read status

| Source | Read status |
| --- | --- |
| `b4-x-integration-p-node.md`, `b4-x-integration-fix-poq-assembly.md` | read in full |
| `b4-a-admission-p2-separation-certificate.md`, `b4-a-admission-p3-limit-clearance-total.md` | read in full |
| `CORE-c3-p2.md`, `p2-equality-is-stable-manifold.md` | read in full |
| `c3-p2-s2-l1-decidable-iff-computable-separation.md` | read in full |
| `r2-g5-p2-equality-as-exact-energy-integral.md`, `b4-x-integration-p2-equality.md` | read in full |
| `b4-a-admission-p2-diophantine-exact.md` | read in full |
| `p1-zero-speed-iff-gap-zero.md` | read sections 0 to 4 |
| `p1-certified-prefix.md`, `p1-effective-section.md` | read the statement and status sections |
| `b4-a-admission-global-p2-separation.md`, `b4-t-termination-exact-sign-p2-separation.md` | read the statement and status sections |
| `LEAF_B.md` | read the P1 to P3 rows and the tree |
| notes 15, 16, 132, 182 | **not read**; used only as H16 and the height statement, exactly as the leaves state them |
| Chazy, McGehee, BFM, GMPS, Pila-Wilkie, van der Hoeven | **quoted, not read**; nothing here rests on them |
| `c3-p2-s1-l3`, `c3-p2-s1-l5`, `c3-p2-s2-l5`, `c3-p2-s2-l6`, `r2-g5-p2-no-open-certificate-for-equality` | **quoted** through the leaves read above; not read directly here |

Hand joins no program checks: J-H16 (note 16's graph and trichotomy), J-P1 (P1(a) and the
hypothesis A of P1(b')), J-W (the work bound with `C_F`), J-NF (the first-rung normal form
`NF_1`), J-H16-K (the family margins), and the reading that the actual crossing is a flow
image and not a rational section state. Lemma 1 and Lemma 2 are hand arguments using H16
Theorem A/B; they are not program-checked. No sibling leaf and no existing proof was edited.
`general_theorem.totum.py --sorries` was not run: it was not changed, and its sole sorry
`what_is_left_is_open` is untouched.
