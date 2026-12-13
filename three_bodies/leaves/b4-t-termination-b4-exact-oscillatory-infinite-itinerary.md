# b4-t-termination-b4-exact-oscillatory-infinite-itinerary

Node T (T1, T2, T3) of [LEAF_B.md](../../LEAF_B.md), the O half of the
"complete exact certificates" strategy. This is one of the three research-level
lemmas of that strategy. It attacks the lemma itself.

Program:
[b4-t-termination-b4-exact-oscillatory-infinite-itinerary.chem.py](b4-t-termination-b4-exact-oscillatory-infinite-itinerary.chem.py).
`uv run chemlean FILE` prints `not finished (21 theorems; resting 9 on sorry, 10 on
assumptions)`; `--sorries` lists the 8 named sorries below. Ruff and pytest are the
final judge's.

**Status: reduced. `strict_closed = false`. The lemma is neither proved nor refuted.**
The rule `W` is defined exactly, its mechanical spine (soundness, the binding-to-peak
conversion, the non-Zeno cover, the exact scaling obstruction, the FH trichotomy as a
disjunction) is proved here; the three dynamic/arithmetic cores are named and left
open. No rational O start is decided either way. The task's "uniform contraction down
to zero binding" is **not available** (note 143 section 7, read); its replacement is
given.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [leaves/README.md](README.md), [ROUND2.md](ROUND2.md) sections g8-o, g9-t3 | **read.** Stale status words not trusted; the O rows re-checked against the leaves. |
| [CORE-c4-t3.md](CORE-c4-t3.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10 | **read.** T3 = coverage of every rational input; the residual list r1-r64. |
| [note 143](../notes/143-b-infinite-matches.md) | **read in full.** Section 1 (loop + sign-test hypotheses); section 3 (the box recursion); section 4 (finite fixed point, diagonal limit); section 6 (the loop up to an L-isometry); section 7 ("no lower bound on the ratio of successive small binding scales"; "does not place a fraction on the infinite orbit"; "the new infinite orbit need not be that orbit"). Proofs read, not rechecked line by line. |
| [note 41](../notes/41-b-matched-limits.md) | **read in full** (matched limits, the finite exclusion search, "there is no binary phase in Z"). |
| [b4-a-admission-oscillatory-rational-certificate](b4-a-admission-oscillatory-rational-certificate.md) | **read in full.** Used: FOR, (FR),(N1),(N3); Prop. 2.1 (INJ), 3.1 (FIN), 4.1 (MEAS), 5.1-5.2; section 6 (exact self-similarity is parabolic, Prop. 6.2); section 7 (Q-O, Q-Omega, W1-W3, the nesting warning). |
| [b4-o-oscillatory-cycle-calculus](b4-o-oscillatory-cycle-calculus.md), [b4-o-oscillatory-cycle-invariance](b4-o-oscillatory-cycle-invariance.md), [b4-o-oscillatory-cycle-drift](b4-o-oscillatory-cycle-drift.md), [b4-o-oscillatory-cycle-rational-entry](b4-o-oscillatory-cycle-rational-entry.md) | **read.** The binding/peak sandwich, the non-Zeno estimate, the one-trip drift `DR` uniform in the peak, the exact-entry arithmetic. |
| [b4-o-oscillatory-real-notes143](b4-o-oscillatory-real-notes143.md), [b4-o-oscillatory-real-peak-assembly](b4-o-oscillatory-real-peak-assembly.md), [b4-o-oscillatory-real-specialization](b4-o-oscillatory-real-specialization.md) | **read.** The matched-limit reconstruction, the peak assembly, the `J12 rational_specialization` gap. |
| [o7-rational-start-on-the-infinite-orbit](o7-rational-start-on-the-infinite-orbit.md) | **read in full.** Q-O, Q-Omega, W1-W3, Lemma 1 (measure is blind), Lemma 2 (membership is Pi-2), Lemma 4/Cor. 5 (Liouville). |
| [r2-g9-t3-oscillatory-sigma1](r2-g9-t3-oscillatory-sigma1.md) | **read in full.** Props A, B, C; Theorem D (the FH trichotomy); section 7 (T3_O under FH). |
| [r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md) | **read in full.** Theorem U (the excursion floor, labels, the phase-saturated re-entry set, the compact-passage floor, peak uniformity, the pair change); section 7 (HN2 is strong and may be unsatisfiable). Review verdict **gap**. |
| [t2-dovetail-semidecision](t2-dovetail-semidecision.md), [t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md) | **read** (statements and Theorems 4, 5, 6, 9). |
| Moeckel, Guardia-Martin-Paradela-Seara, Alekseev, Gorodetski-Kaloshin, Chazy, Marchal-Saari, Herman | **quoted, not read** (through the leaves above). Nothing here rests on them; in particular none can supply rational membership. |

No float run is used. Every number in the program is exact.

## Joins made by reading (no program checks them)

* **J-1 (the loop and the sign test give a real orbit).** Note 143 sections 1 and 7: a
  one-sided sequence of matched edges with actual finite passages, a loop with gaps
  above `d` and a nonzero phase derivative (or the one-sided sign test), produce one
  real orbit with infinitely many safe returns and unbounded peaks. This is the real
  half of the rule `W`; its hypotheses are open (`j_passage_loop`, `j_nonzero_phase_h`).
* **J-2 (drift DR, uniform in the peak).** `b4-o-oscillatory-cycle-drift`: on every
  exterior leg and on the parabolic limit, every gap is `>= d + delta`, with constants
  free of the peak, the launch speed and the outer-energy sign. This is the clearance
  floor on the excursion.
* **J-3 (the phase-saturated compact passage floors and the pair change).** Theorem U of
  `r2-g8-o-close-encounter-transitions`: the excursion and the compact passage keep all
  gaps above `d`; the re-entry set `Q` is phase-saturated; a change of the nearest pair
  at exit is handled by the Jacobi change map once, with no additive loss. The
  saturation hypothesis `(HN2)` is a review **gap** and may be unsatisfiable; it is an
  open input here, not a fact.
* **J-4 (Bernoulli).** If `M' >= M / lambda` with `lambda <= 3/4` at every step, then
  `M_k >= (4/3)^k M_0` and the peaks diverge. Textbook; not program-checked.
* **J-5 (FOR).** The first-return rule `FOR` of `b4-a-admission` has `INJ`, `FIN`,
  `MEAS`; a growth rule set is null and has no interior. Read, used as the shape of `W`.
* **J-6 (H_O and the time change).** The measure of `O` and the Herman time-change join
  are open; the interface to the H fleet is stated, not used.

## A. The rule `W`, exactly

Fix masses, `G = 1`, a rational energy `E < 0` and a rational section radius `S1 >= 1`.
Let `Sigma = {R = S1, R' > 0}` be the outward section (third body leaving the nearest
pair), `phi_t` the flow, `G` the first-return map to `Sigma` on its domain. Write
`gap(y)` for the least mutual distance and `M(y)` for the peak of `R` on the leg of `y`
(its first excursion above `S1`).

For a rational-start `x0`, a **rule `W(x0)`** is a finite object with these parts, each
an exact finite check:

* **(a) launch membership.** `x0` is a rational point of `Sigma` (`R(x0) = S1`,
  `R'(x0) > 0`), written with exact fractions.
* **(b) invariant hull.** A finite list of rational polynomials `g_1,...,g_r` whose
  common zero set `V = V_x0` is flow-invariant, certified by the exact identity
  `L g_i = sum_j a_ij g_j` for rational-polynomial `a_ij` (`L` the Lie derivative along
  the field). `V_x0` is the smallest such set through `x0`; `x0 in V` is a finite exact
  evaluation.
* **(c) return closure.** `N := V cap Sigma`, and the first-return map `F := G|_N`
  satisfies `F(N) subset N`, certified exactly.
* **(d) clearance floor.** `gap(y) >= d` for every `y in N`, a rational-polynomial
  positivity on `V`.
* **(e) no-Zeno floor.** A rational `tau0 > 0` with the trip time `r(y) >= tau0` on `N`.
* **(f) peak divergence.** A rational function `beta: N -> (0, inf)` (the outer binding)
  with `beta(F y) <= beta(y)` on `N`, `inf_N beta = 0`, and `M(y) beta(y) >= 3/4` on `N`.

`W` **accepts** `x0` iff all of (a)-(f) hold. The checks (a), (b), (d) are exact
polynomial evaluations; (c), (e), (f) are the dynamical conditions.

**Why a finite closed graph alone cannot be `W`.** `r2-g9-t3-oscillatory-sigma1` Prop A:
a finite closed graph of boxes bounds the diameter for all later time, so it certifies
kind B and never kind O. `W` therefore contains the infinite-time object `V_x0` (b) and
the divergence certificate (f), not a finite graph. This is the correction the leaf
records against a "robust boxes only" reading of the task.

## B. Soundness of `W` (the mechanical spine), proved

**Theorem W-sound.** If `W(x0)` accepts `x0`, then `x0` is of kind O: its orbit is safe
for all time, returns to `Sigma` infinitely often, the return times are not Zeno, and
the peaks diverge.

*Proof.* From (a), `x0 in N`. From (c), `F^k x0` is defined for every `k >= 0` and lies
in `N`: an infinite itinerary of returns to `Sigma`. From (d), every gap on `N` is
`>= d`, so the orbit never hits and `x0 in D0 = X` (clearance). From (e), the launch
times `t_k = sum_{i<k} r(F^i x0) >= k tau0 -> infinity` (no Zeno; this is the program's
`non_zeno_cover`). From (f), `beta_k := beta(F^k x0) <= beta_0` is non-increasing, and
`M_k beta_k >= 3/4`. The program's `binding_sandwich_lower` and
`peak_from_binding_passes_any_target` give the exact step: `M beta = 3/4` and
`beta T <= 3/4` imply `M >= T`. Since `inf_N beta = 0`, for every target `T` there is a
`y in N` with `beta(y) <= (3/4)/T`, and along the orbit (which stays in `N`) some
iterate has binding at most `(3/4)/T`, hence peak `>= T`. So `limsup M = infinity`. The
orbit is safe, returns infinitely often, and has unbounded peaks: kind O. The exact
one-step factor is `1/lambda` (`one_step_peak_growth`): `M' beta' = M beta` with
`beta' = beta lambda`, `lambda <= 1`, gives `M' >= M`. The limit passage
`M_k -> infinity` is join J-4. ∎

**Theorem W-decides (set-logic).** Over a finite promise `X` with a labelling by kind,
if the accepted set `A_O` is complete on the O part, cleared (`A_O <= X`) and sound on
`X` (`A_O cap X <=` O part), then every start `A_O` accepts is of kind O and lies in
`X`. This is `t1` Lemma 4 / `t2`, checked exhaustively by
`sound_and_cleared_rule_decides_its_starts`. Soundness on `X` alone is not enough: a
rule `A_O = {0,2}` with `2` off `X` is complete and sound but not cleared, and makes a
false claim off the promise (`a_sound_but_uncleared_rule_gives_a_false_answer`). So `W`
needs clearance `C`, not soundness alone.

**What the program checks, exactly.** `binding_sandwich_lower` (the conversion
`M beta = 1 - h^2/(2M) >= 3/4`), `peak_from_binding_passes_any_target`,
`non_zeno_cover`, `one_step_peak_growth`, the two set-logic theorems, the FH
disjunction and the density shadow. Every other step of W-sound is a hand join (J-1,
J-2, J-4).

## C. The exact scaling obstruction, proved

The task suggests an "exact renormalizing symmetry" as the all-at-once object. It is
impossible at `E < 0`. With `Phi_mu(q,v) = (mu q, mu^{-1/2} v)`:

* `U(Phi_mu) = mu^{-1} U` (`potential_scales_inversely`: `1/(mu r) = mu^{-1} (1/r)`);
* `E(Phi_mu) = mu^{-1} E`, `L(Phi_mu) = mu^{1/2} L`;
* `Phi_mu o phi_s = phi_{mu^{3/2} s} o Phi_mu`.

**Prop. 6.2 (reproved arithmetic).** If `phi_T(x0) = Phi_mu(x0)` with `mu != 1`, then
`E(x0) = 0` and `L(x0) = 0`. The program checks the two identities that carry it:
`scaling_forces_zero_energy` (`E mu = E`, `mu != 1` gives `E = 0`) and
`scaling_forces_zero_angular_momentum` (`L mu2 = L`, `mu2 != 1` gives `L = 0`). The
time recursion `t_{k+1} = mu^{3/2} t_k + T` strictly increases
(`self_similarity_time_recurrence_has_no_fixed_point_scale`). So an exact self-similarity
at `E < 0` is impossible; the surviving all-at-once object is the null invariant set
`V_x0` of part A(b). This matches `b4-a-admission` section 6 and note 143 section 6
(the symmetry holds only up to an isometry, with non-constant heights).

## D. The FH trichotomy, resolved to a disjunction

`r2-g9-t3-oscillatory-sigma1` Theorem D, under the format hypothesis `FH`: a scheme
complete for O on the rational starts forces (A) `Z = empty` (no rational O start), or
(B) `O` has nonempty interior (positive measure on the level), or (C) every rational O
start is accepted through a thin set (a proper invariant real algebraic variety, or a
degenerate box). The program checks the pure logical content
(`fh_trichotomy_is_a_valid_disjunction`): completeness makes the cover hit every
`x in Z`, so either some witness is robust, or every witness is thin; the disjunction is
valid for every labelling.

Two exact remarks, both program-checked:

* The robust branch (B) yields witnesses for the rational starts in the interior part:
  a nonempty open rational box contains a rational point
  (`open_rational_interval_holds_a_rational_point`, the density shadow). But (B) does
  **not** cover a rational O start on the boundary of `O`. So (B) is necessary for a
  robust witness, not sufficient for completeness: the boundary rational starts still
  need thin (C)-witnesses.
* The thin branch (C) needs the orbit's Zariski closure to be a proper subset of the
  level. No such structure theorem for the three-body field is proved (`s2-l2` open, `A1`
  open); the classical integrals are already in the level, and extra invariant varieties
  are known only from symmetry (`c4-t3-s1-l4`).

So the trichotomy is **exhaustive** but each branch is open: (A) is
`j_O_no_rational_or_interior`, (B) is `j_O_no_rational_or_interior` and
`j_measure_of_O_H_O`, (C) is `j_coverage_complete`. None is decided here.

## E. What is open: the three cores, coverage, and H_O

1. **`j_passage_loop` (H-loop).** A passage loop with every gap above `d`, base point
   fixed up to an L-preserving isometry (note 143 section 6). Owns the infinite
   itinerary of `W`. OPEN.
2. **`j_nonzero_phase_h` (H-N).** The outgoing binding has a nonzero derivative in the
   incoming phase, or the one-sided sign test of note 143 section 7. OPEN.
3. **`j_rational_specialization`.** Nothing in notes 142/143 places a rational point on
   the infinite orbit; both state it plainly (note 143 section 7). This is the lemma's
   genuine gap. OPEN. It is the same gap as `o7` and `b4-a-admission` section 7.
4. **`j_coverage_complete`.** Every rational O start has an accepted `W`. This is T3
   for O, the research-level core (`CORE-c4-t3`). OPEN.
5. **`j_O_no_rational_or_interior`.** FH branch (A) or (B). OPEN.
6. **`j_measure_of_O_H_O`.** H_O, the measure of O. OPEN (Kolmogorov / Alekseev /
   Gorodetski-Kaloshin, not read).
7. **`j_herman_time_change`.** The time-change join to the H interface
   (`c4-t3-s1-l2` section 5, item 3). Owned by the H fleet; stated here, not used.
8. **`j_uniform_contraction_is_refuted`.** See part F.

## F. The uniform-contraction ask, corrected

The task asks to "prove the parametric family and contraction estimates uniformly down
to zero binding". The **uniform geometric form** is false: note 143 section 7 (read)
states "There is no lower bound on the ratio of successive small binding scales". So
there is no rational `lambda < 1` with `beta(F y) <= lambda beta(y)` on all of `N`. What
`W` uses instead is the non-uniform statement of part A(f): `beta` is non-increasing on
`N` and `inf_N beta = 0`. The peak divergence then follows from `M beta >= 3/4`
(part B), not from a uniform rate. The one-step factor `1/lambda` of
`one_step_peak_growth` is the exact per-instance factor, and it degrades to `1` as
`lambda -> 1`. The naive uniform claim is recorded as unavailable, with this
replacement, and is **not** used to close anything.

## G. Refuted and corrected claims

1. **"A finite closed graph certifies O."** False (`r2-g9-t3-oscillatory-sigma1` Prop A);
   a finite graph certifies only boundedness. `W` therefore carries the infinite-time
   object `V_x0`.
2. **"A robust (open) witness covers every rational O start."** False: it covers the
   interior part only; boundary rational starts need thin witnesses (part D).
3. **"Exact renormalizing symmetry certifies an `E < 0` oscillatory start."** False
   (Prop. 6.2, part C): it forces `E = L = 0`, a parabolic case of another node.
4. **"Contraction is uniform down to zero binding."** False as stated (part F); the
   correct form is a non-uniform sequence with `inf beta = 0`.

None of these refutations closes the parent. They sharpen where a proof of `W` can and
cannot come from.

## H. Verdict, sorries, checks

**Verdict: reduced.** The exact mechanical spine of the rule `W` is proved: soundness
part B (modulo joins J-1, J-2, J-4), the binding-to-peak conversion and the analytic
bounds part B, the exact scaling obstruction part C, and the FH trichotomy as a
disjunction with its two exact remarks part D. The three dynamic/arithmetic cores
(loop, sign test, rational specialization), coverage, `H_O` and the H interface are
named open. **No rational O start is decided either way; no node O1, O2, O3 or T3 is
closed; `strict_closed = false`.** The lemma's demand for one finite rule `W` per
rational O start is met in form (the rule is defined exactly) and reduced in content to
the three cores; the prescribed-rational-start question is exactly
`j_rational_specialization`.

`--sorries` lists exactly the eight named sorries: `j_passage_loop`,
`j_nonzero_phase_h`, `j_rational_specialization`, `j_coverage_complete`,
`j_O_no_rational_or_interior`, `j_measure_of_O_H_O`, `j_herman_time_change`,
`j_uniform_contraction_is_refuted`.

## I. Checks

```sh
uv run chemlean three_bodies/leaves/b4-t-termination-b4-exact-oscillatory-infinite-itinerary.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-b4-exact-oscillatory-infinite-itinerary.chem.py
```

First command: ok, 21 theorems (10 resting on stated assumptions; 8 on sorry; the 9th
"on sorry" is the assembly, which uses them). Second command lists the eight sorries
above. Ruff, pytest and `--sorries` on `general_theorem.chem.py` were not run (final
judge). No float run is used. No step is a new rule of proof, so no chemlean change is
needed.
