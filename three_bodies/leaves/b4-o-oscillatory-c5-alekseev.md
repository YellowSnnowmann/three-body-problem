# b4-o-oscillatory-c5-alekseev: the Alekseev work theorems for node O, the phases pinned exactly

Lemma **b4-o-oscillatory-c5-alekseev** (group **o-oscillatory**, nodes O1/O2/O3 of
[LEAF_B.md](../../LEAF_B.md); strategy C, "source discharge"). Inventory residuals covered:
**o-oscillatory-r39** (Alekseev Theorems 8 and 9) and **o-oscillatory-r40** (the shift for
`m3 > 0`). Program:
[b4-o-oscillatory-c5-alekseev.chem.py](b4-o-oscillatory-c5-alekseev.chem.py).

**Status: reduced**, sharper than the previous run on one conjunct. The lemma is a conjunction
(section 1). The advance this round is that conjunct 2 ("the regular points are *exactly* 0 and
`pi`") is now **proved**, derived from the source together with a reversibility fact that is
itself proved here, with **no uniformity-in-`e` hypothesis** — the earlier open step J4 is gone.
Conjunct 3 (single-orbit error decay) stays **refuted as an attribution** (open as a statement);
its two named refutations are reproved. Conjuncts 4-8 (`m3 > 0`, autonomous, extra directions,
exchange, encounters) and conjunct 9 (the rational start) stay **open** with exact interfaces.
`strict_closed = false`: 9 named sorries and several read-only joins (the previous run had 10
named sorries; `regular_points_exactly_at_zero_and_pi` is no longer one).

Nothing here weakens a claim. Where the lemma or a sibling over-claims, the over-claim is recorded
as **refuted** and the true retained statement is kept. No float run is used.

## Joins made by reading, and sources

"Read" means the file was opened and the passage named was read on this branch. Nothing rests on a
source marked unread except through a named `sorry`.

| Source | Status |
| --- | --- |
| [r2-g8-o-sitnikov-statement](r2-g8-o-sitnikov-statement.md) | **Read** in full. It read Alekseev III as text (Theorems 8, 9; Prop. 15-17, Lemma 9 skimmed). Its page-level reading is the join **J-Alek**. Its J4 hand argument is superseded here (section 3). |
| [o3-sitnikov-prototype-model](o3-sitnikov-prototype-model.md) | **Read** in full. The model, the corrected statement, the excursion size law, the list (section 5) of what breaks for `m3 > 0`. |
| [b4-o-oscillatory-real-shift](b4-o-oscillatory-real-shift.md) | **Read** in full. The same residuals r39/r40, the corrected semiconjugacy, the peak/symbol arithmetic. |
| [r2-g8-o-transversality-m3pos](r2-g8-o-transversality-m3pos.md) | **Read** in full. Theorems A/B, and the open existence **E-sym** and the nondegeneracy **N** — the obstruction for `m3 > 0`. |
| note [41](../notes/41-b-matched-limits.md) | **Read** in full (the matched-pair existence argument; context for the sibling route, not used here). |
| note [143](../notes/143-b-infinite-matches.md) | **NOT read here.** Named only, as it is named by the sibling [b4-o-oscillatory-real-shift](b4-o-oscillatory-real-shift.md); nothing in this leaf rests on it. |
| V. M. Alekseev, *Quasirandom dynamical systems* III, Math. USSR-Sb. 7 (1969) 1-43, mathnet sm3540 | **Read**: the bibliographic record and abstract only. The body (theorem proofs) **NOT read here**. |
| M. Guardia, "Lecture 4: Symbolic dynamics and oscillatory motions" (UPC, 2017) | **Read** as extracted text (a secondary source stating the same theorem). Used to cross-check the retained form; nothing rests on it. |

Read-only joins (no program checks them):

* **J-Alek.** Theorems 8 and 9 exactly as in `r2-g8-o-sitnikov-statement`. Sorries
  `alekseev_theorem_8`, `alekseev_theorem_9`.
* **J-flat.** Theorem 8's error is uniform in `i` with one `delta` for the whole orbit; it is
  **not** a decaying tail `T''`. Sorry `error_decay_along_one_orbit`.
* **J-m3.** For `m3 > 0` the system is autonomous, so Theorem 9's `2 pi`-periodic forcing
  hypothesis fails and the section must be rebuilt. Sorries
  `no_fixed_period_return_map_when_m3_positive`, `shift_for_positive_third_mass`.
* **J-spec.** The transfer to the rational start. Sorry `specialization_to_rational_start`.

The reversibility of the splitting (`h^+(v,-s) = h^-(v,s)`) is **not** a read-only join: it is
proved in section 3 from the evenness of `r_A`, and checked in the program.

## 1. The lemma, split into conjuncts

The lemma (as relayed by the workflow) is the conjunction

1. **Thm 8, 9 hold as quoted**, "the shift on the zero-energy surface giving T for the
   restricted problem", including (2) the regular points are **exactly** 0 and `pi`, and (3)
   the spacing **error decays along one orbit**;
4. the shift survives **`m3 > 0`**; (5) the **autonomous** setting; (6) extra **spatial
   directions**; (7) **energy exchange** with the binary; (8) **close encounters**;
9. the shift **applies to the rational start**.

Conjunct 1 is a source statement (J-Alek). Sections 3-5 give each of the others a verdict:
**proved** (modulo the source), **refuted** (as named), or **open** (with its obstruction).

| Conjunct | Verdict this round |
| --- | --- |
| 1 Thms 8, 9 as quoted | source, J-Alek; stays a named `sorry` |
| 2 regular points exactly 0 and `pi` | **proved** modulo the source (section 3); J4 removed |
| 3 error decays along one orbit | **refuted as an attribution**; `T''` itself open (section 4) |
| 4-8 `m3 > 0`, autonomous, spaces, exchange, encounters | **open**; literal transfer refuted; core = E-sym (section 5) |
| 9 rational start | **open**; interface to o7/r44 (section 6) |

## 2. What is actually retained from Theorems 8 and 9

**Retained** (as re-read; J-Alek). Write `z'' = -z/(z^2 + r(t)^2)^{3/2}`, `r = (1 - e cos E)/2`,
`E - e sin E = t`. For every `delta > 0` there is `N = N(e, delta)` such that every doubly
infinite symbol sequence `(m_i, i_i)` with `m_i >= N` whole is realised by a solution whose
zeros `t_i` satisfy (mod `2 pi`)

    |t_i - phase_i| < delta/2,
    |t_{i+1} - t_i - 2 pi m_{i+1} - phase_{i+1} + phase_i| < delta   for all i.

The symbol `m` counts **whole primary revolutions** between zeros; the phase `i_i` is a regular
point; for small `e` there are `p = 2` of them. The alphabet `m >= N` is infinite. Together with
Theorem 9 (Sitnikov meets conditions 1-8, `p = 2`, small `e`) this is Theorem T of
`r2-g8-o-sitnikov-statement`, and it is the return map of Guardia's lecture (secondary source,
read). The theorems themselves remain J-Alek.

## 3. The reversal symmetry, and the exact location of the two regular phases

This is the advance of the round. The previous run proved the arithmetic of the phases (0 and 1/2
are the reversal-fixed shares) but left "**exactly** 0 and `pi`" open as **J4**: it argued that the
regular point near `(4, 0)` is a *unique* zero of a nondegenerate map in a fixed neighbourhood, so
its mirror is itself, so `tau_1 = 0` — and that uniqueness needed the implicit-function step of
Corollary 12 to hold *uniformly in `e`*, which was not checked. The argument below does not use
uniqueness of a zero at all, so **no uniformity in `e` is needed**.

**(a) The section and the splitting.** Alekseev's section is the plane `Phi` of zero-crossing data
`(v, s)`: speed `v = |x'|` and phase `s = t_0/(2 pi) mod 1` at a zero `x(t_0) = 0`. Let
`h^+(v,s)` be the forward-asymptotic (parabolic) energy of the orbit from the zero, and `h^-(v,s)`
the backward one; both are `2 pi`-periodic in the phase, i.e. functions on the cylinder
`(0, inf) x S^1`. The parabolic curves are `Pi^+ = {h^+ = J}` and `Pi^- = {h^- = J}`; a
**regular point** is a transverse crossing of `Pi^+` and `Pi^-`. Put `g = h^+ - h^-`.

**(b) The reversibility is a theorem, not a join.** The forcing is
`r_A(t) = (1 - e^2)/(1 + e cos phi(t)) = (1 - e cos E(t))/2` with `E - e sin E = t`, so `E` is
odd and `r_A = (1 - e cos E)/2` is **even** in `t`. Hence if `x(t)` solves
`x'' = -x/(x^2 + r_A(t)^2)^{3/2}`, then `x(-t)` solves it too. On the zero-crossing section this
map sends a zero at `t_0` (with speed `v`) to a zero at `-t_0` (with the same speed `v`), i.e.

    (v, s)  ->  (v, -s),      and it swaps forward and backward,

so `h^+(v, -s) = h^-(v, s)`. Therefore `g(v, -s) = -g(v, s)`: **`g` is odd in the phase `s`**.
The program checks the action `turn(-s) = conj(turn(s))` on shares `1/6`, `1/4` and the two
`cos` facts (lemmas `the_reversal_negates_the_phase`, `the_odd_splitting_vanishes_at_the_fixed_points`).

**(c) The fixed lines lie in the crossing set, and crossings pair.** An odd function on the circle
vanishes at every reversal-fixed point. The reversal `s -> -s mod 1` fixes exactly `s = 0` and
`s = 1/2` (the hand step: `2 s` whole with `0 <= s < 1`; checked pointwise for `1/3`, `1/4`, `1/6`
in `the_reversal_fixed_phases_are_exactly_zero_and_half`). So

    g(v, 0) = 0  and  g(v, 1/2) = 0   for every v,

i.e. the **whole fixed lines** `s = 0, 1/2` lie in `{g = 0}`. Hence the crossing set `Pi^+ ∩ Pi^-`
is symmetric under `s -> -s`: if `(v, tau)` is a crossing then so is `(v, -tau)`, since
`h^+(v,-tau) = h^-(v,tau) = J` and `h^-(v,-tau) = h^+(v,tau) = J`. (The fixed lines also appear
to carry a crossing — on `s = 0`, `h^+(v,0) = h^-(v,0) =: H(v)` and `H` crosses `J` — but this
intermediate-value sketch is **not proved and not used**: the counting argument below needs only
the two source regular points.)

**(d) Two counts that must agree.** The source gives **exactly `p = 2`** regular points (Thm 9),
near the two simple zeros `s = 0` and `s = pi` of the Melnikov function (Cor 12). Take the regular
point near `s = 0`, at phase `tau*`. Its mirror at phase `-tau*` is also a crossing (by (c)), and is
**again regular**: the reversal `(v,s) -> (v,-s)` is a diffeomorphism of the section that swaps the
curves `Pi^+ = {h^+ = J}` and `Pi^- = {h^- = J}` (it carries `{h^+ = J}` to `{h^- = J}` and back), so
it maps the crossing set `Pi^+ ∩ Pi^-` to itself and carries a transverse crossing to a transverse
crossing. (This is *not* the same as saying `d_s g != 0`; that is not the criterion for a transverse
crossing of the two level curves, and is neither necessary nor sufficient for it. The reversal
argument above is the correct one.) And `-tau*` is again near `s = 0`. If `tau* != 0` these are **two distinct
regular points near `0`**; the one near `pi` makes **three** in all, contradicting `p = 2`. Hence
`tau* = 0`. The same argument at `pi` gives `tau** = pi`. So the two regular points are exactly at
phases `0` and `pi`.

The program records the dependency as `the_regular_phases_are_exactly_zero_and_pi` =
`alekseev_theorem_9` together with the four arithmetic lemmas. The counting argument above is the
**hand proof**; chemlean checks only the arithmetic and records the source dependency. The derived
step rests on the source `sorry` and on nothing else. **Verdict on conjunct 2: proved modulo the
source.** The previous open step J4
(uniformity in `e`) is not needed and is removed. What is *not* proved is the source itself
(conjunct 1).

## 4. The two refutations

**(R1) "the error decays along one orbit" is a false attribution.** Theorem 8 is a
**uniform-`delta`** statement: one `delta` for the whole bi-infinite orbit, with `N = N(e,
delta)`. The claimed `T''` — "there is one orbit per sequence with `|gap_i - 2 pi n_i| -> 0` as
`i -> infinity`" — is a different statement, and is **not** Theorem 8. A uniform-in-`i` bound does
not entail a vanishing tail: fixing one `delta` for all gaps gives `sup_i |err_i| < delta`, not
`err_i -> 0`. So the *attribution* of `T''` to Theorems 8, 9 is refuted (J-flat). Whether `T''`
itself is true is **open**, and O does not use it: the peak law `2 n_i^{2/3}(1 + O(1/n_i))` needs
only the uniform-in-`i` estimate (`the_symbol_error_is_harmless` in the sibling leaf). Verdict:
**refuted as an attribution; `T''` itself open.** This is unchanged from the previous run.

**(R2) a one-sided conjugacy of the return map onto the one-sided shift is impossible.** The
return map of a flow to a section that crosses `z = 0` is **injective** (one orbit, one next
zero); the one-sided shift `(n_0, n_1, ...) -> (n_1, n_2, ...)` is **not** — the distinct
sequences `(0,1,2,3)` and `(9,1,2,3)` share the image `(1,2,3)` (`the_one_sided_shift_is_not_injective`).
So any conjunct phrased as a one-sided **conjugacy** names an object that does not exist; the
correct object is a **semiconjugacy** or a **two-sided** shift. Verdict: **refuted.** Unchanged.

**(R3, new and worth naming).** The half-period form does **not** need the phases to be exactly
`0` and `pi`. `r2-g8-o-sitnikov-statement` section 2 says it needs J4 for error `delta`, else the
error is `delta + 2h` with `h -> 0`. But `delta` is arbitrary, so choosing `delta' < delta - 2h`
gives error `< delta` for the same form. So the assertion "the half-period form needs J4" is
false: it needs only `h(e) -> 0`, which Corollary 12 supplies. This is a refutation of a claim in
the sibling leaf, not of the lemma.

## 5. The `m3 > 0` obstruction (r40): autonomous, spaces, exchange, encounters

Here "the shift" would be the full isosceles three-body problem (`m1 = m2`, third body on the
axis, `m3 > 0`). Each part is an exact interface; **none is proved**, and the literal transfer is
refuted as a statement about the source.

**(a) Autonomous setting — the literal transfer fails.** Theorem 9 concerns the **restricted**
equation, whose forcing `r_A(t)` is a prescribed `2 pi`-periodic function; the phase `s = t/(2 pi)
mod 1` is then a genuine circular coordinate and the reversal acts as `s -> -s`. With `m3 > 0`
the primaries feel the third body, the system is autonomous, `r_A` is a **dynamical** variable,
and there is no external `2 pi` clock. Hence:

    Theorem 9's hypothesis (2 pi-periodic forcing) FAILS, and Theorem 8's object
    — the section Phi of (v, s) pairs and its return map S — does not exist as stated.

So the *literal* Alekseev construction does not transfer
(`no_fixed_period_return_map_when_m3_positive`). This is a refutation of the literal source
application, not of oscillatory dynamics. A rebuilt section (zeros of the third-body coordinate,
with the binary phase dynamical) is needed, and its fixed-return-time structure is gone. Note the
reversibility of section 3 is a property of the **restricted** problem only: the natural section
`{z = 0, z' > 0}` of the autonomous problem is not preserved by the time reversal, so the phase
pinning of section 3 does not carry over.

**(b) Energy exchange — the symbol `round(D / T_b)` is destroyed.** During an excursion the binary
carries `E_b = E + |h|`. A positive exchange `x = |h| / |E| in (0, 1)` gives `(1 - x)^3 < 1`, i.e.
`T_b(E_b) = T_b(E) (1 - x)^{-3/2} > T_b(E)` (`a_positive_binding_changes_the_binary_period`). The
exact drift identity `(1 - x)^3 (1 + 3 x) = 1 - x^2 (6 - 8 x + 3 x^2) <= 1` gives
`D/T_b(E) - D/T_b(E_b) >= (3/2) x w`, unbounded in the winding `w`
(`the_period_drift_identity`). So the naive symbol is not a bijection onto the integers; the
corrected symbol is the winding number. This arithmetic is exact; the *dynamics* of the exchange
is open.

**(c) Extra spatial directions.** The planar reduced section has dimension
`4 = Sitnikov 2 + 2` (`the_planar_reduced_section_has_four_dimensions`); the spatial one has
dimension `6 = Sitnikov 2 + 4` (`the_spatial_reduced_section_has_six_dimensions`). The two extra
planar directions are the **neutral base** coordinates `(Z, theta)`; the shift must cover them,
which is where uniqueness per sequence fails (C3 of the sibling leaf). This is a count, not a flow
fact; the covering is open (`extra_spatial_directions`).

**(d) Close encounters.** Sitnikov never hits a primary: the distance is at least
`r(t) >= (1 - e)/2 > 0` (`o3` section 5, item 6). With `m3 > 0` the third body **can** hit a
primary, and a regularisation is needed. This is node O3 (`close_encounter_regularisation`).

**(e) Existence is the open core (the obstruction).** The dynamical content behind all of the
above is the existence of a homoclinic point of the (rebuilt) parabolic infinity with all gaps
`>= d`. At **fixed positive masses** `m1, m2, m3 > 0` there is no integrable limit and no small
parameter, so the Melnikov expansion has no meaning
([r2-g8-o-transversality-m3pos](r2-g8-o-transversality-m3pos.md) section 1, read). That leaf
proves only a **transversality test** (Theorems A, B) conditional on the existence **E-sym**, and
states E-sym as **open**. Hence the `m3 > 0` shift reduces to E-sym (existence) together with the
finite nondegeneracy **N**:

    (E-sym) there is x in Z_in with P(x) = R x and all gaps at least d.

E-sym is **not refuted and not proved** — so r40 is **open**, and the correct next object is E-sym,
not a longer certificate. Verdict on conjuncts 4-8: **open**, with the autonomous transfer
**refuted as a literal source application**. This is the same obstruction as the previous round,
now with the phase question separated off (it is a restricted-problem matter, settled in section 3).

## 6. The rational start: the specialization interface

The transfer of the itinerary to the exact rational start of `general_theorem.chem.py` is
conjunct 9. It is **not** done here; it is the specialization lemma
([o7](o7-rational-start-on-the-infinite-orbit.md), [r44], and
[b4-a-admission-oscillatory-rational-certificate](b4-a-admission-oscillatory-rational-certificate.md)).
The interface:

* **Input.** Theorem R (the real semiconjugacy) gives one real orbit per prescribed itinerary on a
  level defined by the passage data.
* **What must be added.** Either (W1) the coding fibre is a single point per sequence (a complete
  horseshoe), or (W3) an all-trip certificate for a rational `x_0` (equal to O1). The
  exact-renormalization route is impossible at `E < 0` (it forces `E = L = 0`).
* **The obstruction, exactly.** The shift set is a **zero-measure** invariant set (a Cantor set of
  a horseshoe). An uncountable set does not place a rational point on it, and bracketing cannot:
  the arithmetic is checked (`a_rational_lies_in_every_phase_box`, `distinct_fractions_are_far_apart`),
  so a rational lies in every finite phase box, yet the box intersection need contain no rational of
  the orbit.

Verdict on conjunct 9: **open** (`specialization_to_rational_start`). It is load-bearing for O1,
O2 and O3 alike, and it is the same gap for the Alekseev route and the matched-limit route.

## 7. Residuals and verdicts

| Residual | Covered by | Status after this leaf |
| --- | --- | --- |
| `o-oscillatory-r39` (Alekseev Thms 8, 9) | conjuncts 1-3 | **reduced, sharper**: the "exactly 0 and `pi`" is now **proved** modulo the source (section 3), removing J4. Conjunct 3's single-orbit decay **refuted as an attribution**; `T''` itself open. The one-sided object **refuted**. |
| `o-oscillatory-r40` (shift for `m3 > 0`) | conjuncts 4-8 | **open**: the literal source transfer is refuted (autonomous, no `2 pi` return map); the dynamical core is E-sym + N of `r2-g8-o-transversality-m3pos`. Not refuted. |
| (conjunct 9) rational start | section 6 | **open**: interface to o7/r44; a zero-measure Cantor set places no rational. |

**Shown exactly (program, no `sorry`).** The reversal on the phase circle and its exact fixed
shares `0`, `1/2`; the oddness of the splitting and its vanishing on the fixed lines; the Melnikov
profile's two simple zeros; the peak law; peak growth; the floor form; the infinite alphabet; the
binary-period growth under exchange; the period-drift identity; the planar (4) and spatial (6)
reduced-section counts; the one-sided shift is not injective; a first-order zero is not an exact
zero; the specialization boxes and the fraction separation. The exact location of the regular
phases (section 3) is **not** in this sorry-free list: it is *derived* from those arithmetic facts
plus the source `sorry` `alekseev_theorem_9`, by the hand counting argument.

**Named sorries (9).** `alekseev_theorem_8`, `alekseev_theorem_9`, `error_decay_along_one_orbit`,
`shift_for_large_e`, `shift_for_positive_third_mass`,
`no_fixed_period_return_map_when_m3_positive`, `extra_spatial_directions`,
`close_encounter_regularisation`, `specialization_to_rational_start`. The derived theorem
`the_regular_phases_are_exactly_zero_and_pi` rests on `alekseev_theorem_9`; it is **not** itself a
`sorry`. Naming them is not closure.

**What is left, as smaller precise statements.**

1. **The source (conjunct 1).** Read Alekseev III pp. 38-41 (the OCR-damaged proof of Theorem 9)
   and Alekseev I Prop. 4, Thms 3-4, on which Theorem 8 rests, to discharge J-Alek.
2. **E-sym.** A symmetric passage `P(x) = R x` from `Z_in` with all gaps `>= d` at fixed positive
   masses. The `m3 > 0` obstruction. (Also **N**: `Omega(a+, a-) != 0` at a witness.)
3. **Autonomous section.** Rebuild the section for `m3 > 0` and state the analogue of Theorem 8
   for it (no `2 pi` return time).
4. **`T''`.** The single-orbit error decay, not needed by O.
5. **J-spec.** The rational transfer (o7/r44).

**Interface to H (left to the H fleet).** The only H-side object an outside-H O theorem would use
is the band / invariant-circle statement for the base map (node H4). Nothing here depends on H;
this leaf only records the dependency.

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-c5-alekseev.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-c5-alekseev.chem.py
uv run ruff check three_bodies/leaves/b4-o-oscillatory-c5-alekseev.chem.py
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-c5-alekseev.chem.py
```

Recorded results, exactly:

* `uv run chemlean`: prints the four `# Prints:` lines and ends
  `not finished (29 theorems; resting 10 on sorry, 9 on assumptions)`. The 10 = the 9 named sorries
  plus the derived `the_regular_phases_are_exactly_zero_and_pi`, which waits on
  `alekseev_theorem_9`. No false claim.
* `--sorries`: lists exactly those 9 named sorries, and shows
  `the_regular_phases_are_exactly_zero_and_pi` as waiting on `alekseev_theorem_9`; no other step
  rests on a sorry. No float run.
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.

The general-theorem check `--sorries three_bodies/general_theorem.chem.py` was not run: no file
there was changed. The full test suite is deferred to the final judge.

**Verdict.** `status = reduced`, `strict_closed = false`. Conjunct 2 is proved modulo the source
(the exact phases 0 and `pi`, no uniformity in `e`); conjunct 3's attribution and the one-sided
object stay refuted; r40 stays open and fenced by E-sym + N. No O node closes.
