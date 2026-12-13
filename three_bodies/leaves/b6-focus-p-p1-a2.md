# b6-focus-p-p1-a2: the P1 child, the closed-floor obstruction, and the conditional repair

Parent P: recognise a final zero-speed escape. Child p1 of [LEAF_B.md](../../LEAF_B.md):
*find an outward crossing whose entire past since launch is certified and for which P2
and P3 can be checked.* The exact residual assigned here is the validated-prefix
completeness and the effective-section / critical-shot analysis: Picard inclusion,
interval extension/Newton, Taylor remainder, exponential domination, Gronwall/MVT
transport, persistence, cone improvement, shot existence and spin floor.

**Status: reduced. Not closed.** The child is provable under a positive gap margin and
conditional on named analytic theorems and H16. It is **not** provable with no `sorry`
and no join from the present pieces, and its strict-floor completeness is **blocked** on
the closed floor of NOHIT. The obstruction is proved below and is exact. `strict_closed
= false`.

Program: [`b6-focus-p-p1-a2.chem.py`](b6-focus-p-p1-a2.chem.py). It checks 17 exact
scalar theorems and carries no `sorry`. It proves no dynamical statement.

## Joins made by reading (no program checks these)

- **J1. The two floors are different.** `NOHIT(x0, d)` is `r_ij >= d` for all
  `t >= 0` (`the_end_state.chem.py` line 11, `negative_energy_tree.chem.py` line 9).
  The floor a `CERT` prefix proves is `r_ij > d` (`p1-certified-prefix.md`, result
  1). The `>=` / `>` gap is the obstruction of section 3.
- **J2. Acceptance by a validated enclosure is open in the start.** It is the existence
  of a finite list of boxes whose per-step inequalities are strict. If the true flow is
  continuous in the start (J-R of `b4-a-admission-p2-separation-certificate`, read), a
  small perturbation keeps the same finite list valid with the same positive slack.
- **J3. Prefix completeness is stated only under a margin.** The leaf's theorem is: if
  all gaps are `>= d + delta` on `[0, T]` for some rational `delta > 0`, and the
  crossings are transversal, then enough order and precision return `CERT`. The margin
  is a hypothesis, not a consequence of NOHIT.
- **J4. The crossing is an enclosure, not a state.** `CERT` returns boxes `X(J_i)`. It
  cannot by itself prove P2 equality (`p1-certified-prefix.md` section 5).
- **J5. The effective section depends on the crossing energy.** With `W = n|eps0|/2`
  and `a = 2A/W`, `p1-effective-section.md` has `a = 4A/(n|eps0|)` and `S0 >= 4a`
  (section 2, defect 1). Its own text says the dependence cannot be removed.
- **J6. The tail energy bound.** Under `E < 0` and `R' -> 0`, the Jacobi split gives
  `M_in eps = E - T_out + W_far -> E < 0` on the tail
  (`b4-a-admission-p3-limit-clearance-total.md` Part IV, join J-B), so eventually
  `eps <= -e/(2 M_in)` with `e = -E`.
- **J7. H16.** Note 16's radial graph, the existence and uniqueness of `v*`, and the
  critical shot. A hand proof that needs review; the note was **not read here**. It
  enters only as a named dependency (shot existence).
- **J8. The spin floor.** Note 16 section 6, with the scalar core checked below.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `p1-certified-prefix.md`, `p1-effective-section.md`, `p1-zero-speed-iff-gap-zero.md` | read in full |
| `b4-x-integration-p-node.md`, `b4-x-integration-fix-poq-assembly.md` | read in full |
| `b4-a-admission-p2-separation-certificate.md`, `b4-a-admission-p3-limit-clearance-total.md` | read in full |
| `LEAF_B.md` (P rows), `B-NONH-AUDIT.md` (section 8), `the_end_state.chem.py` (header), `general_theorem.chem.py` | read |
| `b6-focus-p-p2-a1.chem.py` (the sibling P2 attempt) | read |
| chemlean `docs/specs/language.md` | read |
| notes 15, 16, 101, 132 | **not read**; their content enters only as H16 and the named dependency |
| McGehee, BFM, GMPS, Pazy, Moore, Lohner, Pila-Wilkie | **quoted, not read**; nothing rests on them |

No external paper is leaned on. No float is used.

## 1. The child, stated exactly

Fix rational positive masses, `G = 1`, a rational start `x0`, a rational floor `d > 0`,
and a far body `k` with inner pair `p`. Let `R_k` be the distance of `k` to the centre of
`p`. The note-16 section is `R_k = S` with `S >= S0`, and `K` is the compact family:
inner energy `<= -e0 < 0`, inner spin `>= s_min > 0`, `r_p <= a`, `|b| <= b_max`.

**Child p1.** For every start of kind P (with the promise `E < 0`, NOHIT, NOPOS) the
verifier must produce:

1. **a crossing:** a time `t_c` with `R_k(t_c) = S`, `S >= S0`, and `R_k'(t_c) > 0`;
2. **a certified past:** a finite validated enclosure of the true orbit on `[0, t_c]`
   that proves every gap `> d`, shows the solution exists, and isolates the crossing;
3. **checkability:** the crossing state lies in `K`, so `v*` exists (H16) and the P2
   equality and the P3 tail are well posed.

Three readings must be kept apart. *Produce* means the verifier is complete for every
kind-P start, not only that a witness exists for one start. *Checkable* means the P2 and
P3 tests are defined (the state is in `K`), not that they are decided. Section 7 says
what the strong reading would cost.

## 2. The adversarial search

The search tried six ways to break the child. Five are repairable; one is fatal.

**A1. The wrong pair.** `R_k -> infinity` does not make the crossing admissible; the
chosen pair may be the unbound one. `p1-zero-speed-iff-gap-zero.md` (read) isolates
this as hypothesis A: the pair `p` stays bound, `r_p <= a`, on the last leg. The parent
node ORs over the three far bodies, so the correct body supplies A. Not a
counterexample, but A must be carried and is not proved by `R -> infinity` alone.

**A2. An early turn.** A start may cross `S0`, turn, return, interact, and escape only
later. `p1-zero-speed` shows the corrected (b') is about the **last** outward crossing;
earlier crossings may have `g > 0` and are irrelevant to p1. Not a counterexample.

**A3. A near-parabolic pair.** `a = 4A/(n|eps0|)` diverges as the crossing energy
`eps0 -> 0`, so no `S0` independent of the crossing energy follows from the formula.
Checked: at `A = n = 1`, `|eps0| = 1/2` gives `a = 8`, and `|eps0| = 1/4` gives
`a = 16`. This is the defect `p1-effective-section.md` calls unremovable. Section 5
gives the conditional repair.

**A4. A zero-spin pair.** `K` needs `s_min > 0`. A bound pair with zero angular momentum
is radial and collides, which NOHIT forbids. On the finite past the spin may pass
through zero, but only the crossing state must be in `K`, and on the final ascent the
tail bound and the gap floor give `|s| >= s_min` (section 5.5). Not a counterexample at
the crossing.

**A5. A tangential section crossing.** If `R_k = S` is touched with `R_k' = 0`, `CERT`'s
Step 3 reports `FAIL`: "tangency cannot be certified". Checked: for `g(t) = (t-t*)^2`,
`g'` has no positive lower bound near `t*` (`2(c/3) < c` for every `c > 0`), so the
transversal interval-Newton test cannot pass. This is a defect of the **procedure**,
not of the certificate predicate: a tangency is neither an outward nor an inward
transversal root, so a certificate may omit it. Repair: add a second-order tangency
test (`g''(t*) < 0` at a local maximum). This is not in the residual list and is a
named procedure gap.

**A6. The boundary of the floor.** `NOHIT(d)` admits a minimum gap exactly `d`. The
strict-floor certificate proves `> d`. Section 3 proves that no sound open certificate
accepts such a start. This is the fatal one.

No concrete kind-P counterexample was found. One cannot be exhibited honestly: a
concrete rational start proved to be kind P would settle the open problem. The
obstruction below is therefore a theorem about the **certificate**, plus a precise
conditional: if the boundary stratum contains a kind-P start, p1 is false for it.

## 3. The closed-floor obstruction (the new exact result)

**Theorem B (no sound open certificate meets the closed floor).** Let `g(x)` be the
minimum gap of the true orbit from `x` over a finite `[0, T]` on which the motion is
classical. `NOHIT(d)` gives `g >= d`. Accepting by a validated enclosure is open in `x`
(J2), and soundness forces every accepted `x` to have `g > d`. Hence no accepted `x`
has `g = d`.

*Proof.* If an open acceptance set `A` contains a point with `g = d`, then since `A` is
open it contains a whole neighbourhood of that point; in particular it contains a start
with `g = d - eta/2 < d` for some `eta > 0` (checked:
`an_open_acceptance_that_meets_the_boundary_holds_a_violation`). That start is a hit at
floor `d`, so accepting it is unsound. Contradiction. QED. (Model checked:
`no_open_acceptance_is_sound_and_meets_the_boundary`.)

Three exact corollaries, all checked:

- `g = d` satisfies NOHIT but not `g > d`
  (`the_closed_floor_does_not_give_the_strict_floor`);
- NOHIT gives `g >= d` but never `g >= d + delta` for a `delta > 0`; the margin
  hypothesis of prefix completeness is strictly stronger
  (`a_positive_margin_is_not_a_consequence_of_no_hit`);
- a certificate at a smaller floor `d - eta` proves only `g > d - eta`, which is
  compatible with `g < d` (`a_smaller_floor_does_not_prove_the_hit_floor`). Shrinking
  the floor does not prove NOHIT at `d`.

**Consequence.** The residual "validated-prefix completeness" is exactly the extension
of the margin theorem to the closed floor. It cannot be closed in the present
certificate language. Completeness over `{NOHIT(d)}` needs the closed predicate
`g >= d` to be decided at its boundary; that is a zero test on a real, the same
phenomenon as P2's `Delta = 0` (`c3-p2-s2-l1`; p-node Theorem Ds). A non-robust exact
rule could accept special algebraic touchings (for example a circular pair at radius
`d`), but no rule covers a generic transcendental touching, and adding a rule of proof
belongs in chemlean as a pull request, not here.

This does not weaken the child. It says the child as written is not reachable by the
stated method, and names the added rule it would need.

## 4. The conditional positive theorem (what does close under a margin)

**Theorem P1-M (on H16, the margin and the textbook analytic theorems).** Let the true
orbit from `x0` have all gaps `>= d + delta` on `[0, t_c]` for some rational
`delta > 0`; let `R_k(t_c) = S >= S0` be a transversal outward crossing with the state
in `K`; and let the classical solution exist on `[0, t_c]`. Then `CERT` with enough
order, small enough step and fine enough rounding returns a certified past, and P2 and
P3 are well posed at the crossing.

*Proof.* The margin gives `g >= d + delta > d` (checked:
`a_margin_floor_is_above_the_hit_floor`). The finite step count is
`steps < T/h + 1` (checked: `a_fixed_step_covers_a_finite_interval_in_finitely_many_steps`).
Picard inclusion needs `eps + hF <= rho` and the start radius `eps`
(`the_start_radius_plus_the_step_stays_in_the_box`); `hF <= rho` alone fails, with the
exact witness `eps = F = rho = h = 1` (`picard_inclusion_needs_the_start_radius_too`).
Floor soundness is `g >= lo > d` implies `g > d`
(`an_enclosure_above_the_floor_is_a_true_floor`). The crossing is isolated by interval
Newton on the transversal step. The state is in `K` by hypothesis, so H16 gives `v*` and
the P2/P3 tests are defined. QED.

This is the sharpest positive statement available. It is **not** a no-`sorry` proof: it
uses Picard-Lindelöf, interval Newton, Gronwall and H16, as section 6 records.

## 5. Effective section and critical shot

**5.1 The crossing-energy dependence.** Checked:
`the_section_threshold_grows_as_the_crossing_energy_shrinks` (A3 above) and
`the_tail_energy_deficit_gives_a_uniform_inner_energy_floor`: with `E = -e < 0` and the
Jacobi split `M_in eps = -e - T_out + W_far`, if `T_out` and `W_far` are each at most
`e/4` then `eps <= -e/(2 M_in) < 0`. Then
`a = 4A/(n|eps0|) <= 8 A M_in/(n e)`, a uniform bound
(`a_uniform_inner_energy_floor_bounds_the_section_threshold`). So the `eps0`
dependence **is** removable on the tail, contrary to the pessimistic reading of the
old leaf, but only after the tail bound is available.

**5.2 The effectivity gap.** The repair needs the time after which `T_out, W_far <= e/4`.
That threshold is not explicit in any leaf read here: it is the rate content of
`H_conv` / `H_R` of P3, which are named open. So an explicit `S0(data)` is still not
proved. The old leaf's "explicit S0" is therefore conditional on those rates.

**5.3 A dovetail replaces the explicit S0 for completeness.** The verifier need not know
`S0` in closed form. It can enumerate rational sections `S` and precisions, test at each
whether the crossing enclosure proves `eps <= -e0` and `s >= s_min`, and stop at the
first success. Since `eps -> E/M_in < 0` and `s -> s_inf` with `s_inf >= s_min > 0` on
the final ascent (J6 and the spin floor), success occurs for large `S` at a kind-P
start. Completeness follows from convergence, not from a formula. Soundness still needs
H16's `S0` to know `v*` exists at the section used; that is a numerical test once the
H16 constants are written. This is the alternative exact route for the effective
section: **search, do not solve for `S0`.**

**5.4 Critical shot existence.** H16 (note 16 section 2) gives `v*` in `[0, 3/sqrt S]`
by connectedness. The bracket is checked: an unresolved ascent has `R'^2 <= 4/S`, hence
`R'^2 S <= 4` and `R' <= 2/sqrt S < 3/sqrt S`
(`the_crossing_speed_is_at_most_two_over_root_S`). The intermediate-value step, its
continuity, and the exclusion of a collision or tangency at the threshold are **not**
proved here; they are H16.

**5.5 Spin floor.** The scalar chain is checked:
`the_spin_floor_chain_gives_the_inward_acceleration`. From `4 sigma^2/n^2 <= k d/4` and
`r >= d`, get `4 sigma^2/(n^2 r^3) <= k/(4 r^2)`; with `r <= a` the radial acceleration
is `-k/r^2 + k/(4r^2) + k/(4a^2) <= -k/(2a^2)`. The dynamical step (if the spin were
`<= sigma`, then `r'' <= -k/(2a^2)` for time `T` while `|r'| <= V`, impossible) is note
16 section 6 and is not proved here.

## 6. The named analytic residuals, and why no `sorry`-free proof exists here

| Residual | Status in this leaf |
| --- | --- |
| Picard inclusion | exact scalar condition checked; the existence/uniqueness on a box is Picard-Lindelöf, not formalized |
| interval extension / Newton | the interval-Newton operator's existence and contraction on a transversal step is not formalized; its tangency failure is checked (`a_tangency_has_no_positive_derivative_margin`) |
| Taylor remainder | the `O(h^{p+1})` bound needs a `C^{p+1}` bound on the box; analyticity is assumed, and the **computed** width bound (wrapping effect) is the real gap, not shown |
| exponential domination | the Gronwall factor `exp(L T)` with `L <= 6M/(d+delta/2)^3`; textbook, not formalized |
| Gronwall / MVT transport | bounds the **true** propagation, not the algorithm's enclosure; this is exactly the sorry `enclosure_width_tends_to_zero_as_precision_grows` |
| persistence | note 15 spin and energy persistence; not re-derived |
| cone improvement | note 16 section 4; not re-derived |
| shot existence | H16 (note 16 section 2) by connectedness; not proved |
| spin floor | scalar chain checked; the dynamical argument is note 16 section 6 |

The first four are textbook analytic theorems. chemlean checks scalar algebra, not
analysis; adding them as axioms is forbidden by the project rules, and proving them
inside chemlean is out of scope. The Taylor/Gronwall row contains a genuine gap even on
the analysis side: the leaf proves a bound on the true flow, not on the enclosure the
algorithm computes. That is a research gap, not a missing citation.

## 7. The strong reading of "P2 and P3 can be checked"

The crossing state is a computable real given only by an enclosure (J4). Deciding
`Delta = v - v* = 0` is a zero test. A positive-width bracket holds both signs:
`lo < 0 < hi` contains `lo/2 < 0` and `hi/2 > 0`
(`an_enclosure_through_zero_holds_both_signs`). Without a computable separation
(`c3-p2-s2-l1`) the equality is not decidable; this is the p-node's completeness core.
So `checkable` can only mean **well posed** (the state is in `K`), not **decided**. If
the parent needs `P2` decided at the crossing, p1 cannot supply it: the child collapses
into the P2 separation core. This is a scoping blocker, not a new counterexample.

## 8. Verdict: the precise blockers

The child is **reduced** to four named inputs. It is not closed, and none may be
silently assumed.

1. **B1 (fatal, new).** The strict-floor completeness is blocked on the closed floor of
   NOHIT (`r >= d` versus `r > d`). No sound open certificate accepts a start whose
   minimum gap is `d`. Closing it needs a new rule of proof for closed inequalities
   (exact boundary algebra), which must go into chemlean as a pull request.
2. **B2 (procedure).** The `CERT` crossing test fails on a tangential crossing of the
   section. A higher-order tangency test fixes it; this is not in the residual list.
3. **B3 (effectivity).** An explicit `S0(data)` needs the explicit tail rates
   `H_conv` / `H_R`. A dovetail over `S` removes the need for completeness, not for
   soundness; soundness still needs H16's `S0`.
4. **B4 (analytic).** Picard-Lindelöf, interval Newton, Gronwall/MVT and the algorithm's
   enclosure-width bound are not formalized; the width bound is an open gap.

Plus H16 itself (shot existence and the critical shot) remains a hand proof under
review.

## 9. Checks run

```sh
uv run chemlean three_bodies/leaves/b6-focus-p-p1-a2.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-p-p1-a2.chem.py
uv run ruff check three_bodies/leaves/b6-focus-p-p1-a2.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-p-p1-a2.chem.py
```

Results on 2026-12-13:

```text
b6-focus-p-p1-a2: P1 reduced; strict-floor completeness blocked by the closed NOHIT
boundary; conditional repair checked.  No sorry.
three_bodies/leaves/b6-focus-p-p1-a2.chem.py: ok (17 theorems; resting 14 on assumptions)
```

`--sorries` lists no `sorry`. `ruff check` passes; `ruff format --check` reports the
file already formatted. The 14 "on assumptions" are the `given(...)` hypotheses of the
scalar lemmas. No float is used; every checked number is an exact fraction. The other
checks of the project (`ruff check .`, `pytest`, `general_theorem.chem.py --sorries`)
belong to the final judge; no existing file was edited here.

## 10. What is shown, and what is not

**Shown, and exact:** the closed-floor obstruction (Theorem B and its three
corollaries); the conditional positive theorem under a margin with its scalar steps;
the `eps0` dependence of the section threshold and its uniform repair from the tail
energy; the spin-floor chain; the speed bracket; the zero-test; the tangency derivative
gap. All in `b6-focus-p-p1-a2.chem.py`, no `sorry`.

**Not shown, and not claimed:** that the child holds with no `sorry`, no join and no
open reduction; that a kind-P start with a gap exactly `d` exists (it would settle the
open problem); that any rational start is kind P; a computable separation for P2; an
explicit effective `S0`; H16; the algorithm's enclosure-width bound. No node is closed.
