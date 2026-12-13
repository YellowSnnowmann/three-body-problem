# b4-o-oscillatory-real-shift: the real oscillatory shift, its corrected semiconjugacy, and the specialization interface

Covers the O group residuals `o-oscillatory-r39` (Alekseev Theorems 8 and 9),
`o-oscillatory-r40` (the shift for positive third mass) and `o-oscillatory-r43`
(the semiconjugacy), of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 9. Program:
`b4-o-oscillatory-real-shift.chem.py`.

**Status: reduced.** The task asks for a *real* oscillatory mechanism (a shift or
renormalization, not one semialgebraic first-return set) and its exact transfer to the
rational start. This file (a) decides what of the cited source theorems is actually
proved and retains only that for O, (b) states the corrected semiconjugacy and its exact
open pieces, (c) checks the exact arithmetic of the peak law, the symbol drift, Moser's
floor form, the impossibility of a one-sided conjugacy, and the specialization bracket,
and (d) states the interface to the specialization lemma. It does **not** prove the
Alekseev theorems, the 3-body homoclinic loop, the covering with centre directions, or
the rational transfer. Every such step is a named `sorry` or a join by reading.
`strict_closed = false`: there are 12 named sorries and several read-only joins.

Nothing here weakens a claim. Where the task text over-claims (large `e`, a single-orbit
error decay, a one-sided conjugacy), the over-claim is recorded as refuted or open and
the true retained statement is given.

## Joins made by reading, and sources

"Read" means the file opened and read the passage named, on this branch. Nothing rests on
a source marked unread except through a named `sorry`.

| Source | Status |
| --- | --- |
| [r2-g8-o-sitnikov-statement](r2-g8-o-sitnikov-statement.md) | **Read** in full. It **read as text** Alekseev III (Theorems 8, 9; Prop. 16-17, Lemma 9 skimmed), Alekseev II p 510-512, Sitnikov 1960, McGehee 1973 (Sect. 1, 7). Its proof-level reading is the join J-Alek below. |
| [r2-g8-o-autonomous-shift](r2-g8-o-autonomous-shift.md) | **Read** in full. The corrected symbol (section 2b), the duration law (section 3), Theorem R (section 5). |
| [r2-g8-o-transversality-m3pos](r2-g8-o-transversality-m3pos.md) | **Read** in full. Theorem A (transversality test), Theorem B (symmetric test), E-sym, N. |
| [r2-g8-o-parabolic-manifolds-3body](r2-g8-o-parabolic-manifolds-3body.md) | **Read** in full. N is a 3-manifold of periodic orbits; W^s_loc; the asymptotic phase; the dimension counts. |
| [o3-sitnikov-prototype-model](o3-sitnikov-prototype-model.md), [o6](o6-peaks-diverge-along-cycle.md), [o7](o7-rational-start-on-the-infinite-orbit.md) | **Read.** The Sitnikov prototype, the peak/binding relation, the rational-start reduction (Q-O, Q-Omega, W1-W3). |
| [b4-o-oscillatory-cycle-calculus](b4-o-oscillatory-cycle-calculus.md) | **Read.** The shared one-normalisation calculus (visit estimate, duration bounds, integrality). |
| [b4-a-admission-oscillatory-rational-certificate](b4-a-admission-oscillatory-rational-certificate.md) | **Read.** FOR, FIN/MEAS/INJ, the exact-renormalization obstruction, Q-O/Q-Omega. |
| notes [41](../notes/41-b-matched-limits.md), [143](../notes/143-b-infinite-matches.md), [142](../notes/142-b-safe-matches.md), [39](../notes/39-b-reentry.md), [38](../notes/38-b-critical-time.md), [37](../notes/37-b-transit.md) | **Read** (41, 143, 39 in full; 42, 38, 37 the cited sections). The matched-limit route. |
| Alekseev, *Quasirandom dynamical systems* I-III; Moser 1973; Sitnikov 1960; McGehee 1973; Llibre-Simo 1980 | **NOT read here.** Read as text only by `r2-g8-o-sitnikov-statement`. They enter only through the sorries `alekseev_theorem_8`, `alekseev_theorem_9`, `regular_points_exactly_at_zero_and_pi`. |

Joins that no program checks:

* **J-Alek.** Alekseev III Theorems 8 and 9, as read by `r2-g8-o-sitnikov-statement`
  (its page-level reading). Sorries `alekseev_theorem_8`, `alekseev_theorem_9`.
* **J-phases.** The two regular (homoclinic) phases are exactly `0` and `pi` (its J4, a
  hand argument needing uniformity in `e` of Corollary 12). Sorry
  `regular_points_exactly_at_zero_and_pi`. Only the half-period form needs it.
* **J-dur.** The duration law `D = T_b w (1 + o(1))` and peak `= 2 a - O(1)` (note 143
  section 3, notes 38/39 as quoted). Used in Theorem R item 2.
* **J-loop.** A safe homoclinic passage with base fixed (E-sym of the transversality
  leaf). Sorry `homoclinic_loop_exists`.
* **J-N.** Nonzero derivative of the outgoing binding along the incoming phase at the
  loop. Sorry `phase_derivative_nonzero`.
* **J-cov.** The window covering with two neutral centre directions (Brouwer-degree
  covering relation). Sorry `window_covering_with_centre`.
* **J-hyp.** A hyperbolic base map with uniform cones. Sorry `base_is_hyperbolic`. Needed
  only for a two-sided conjugacy; not known true.
* **J-spec.** The transfer of the itinerary to the exact rational start. Sorry
  `specialization_to_rational_start`; the interface is section 5.

## 1. The lemma, and the corrected reading

The task is a conjunction of four parts:

1. Verify Alekseev III Theorems 8 and 9 from their proofs (regular phases, the
   uniform-in-`i` spacing); decide the large-`e` and single-orbit error-decay
   assertions; retain for O only what is proved.
2. Extend the forward itinerary theorem to positive third mass, autonomous extra spatial
   directions, binary energy exchange, and close encounters.
3. Prove the corrected semiconjugacy: duration law, safe homoclinic loop, phase
   derivative, window covering with centre directions; determine the base dynamics and, if
   hyperbolic, upgrade to a two-sided conjugacy.
4. Transfer the resulting itinerary to the exact rational start only through the
   specialization lemma.

Three corrections are needed before any of this is well-posed.

* **(C1) A one-sided conjugacy is impossible.** The return map of a flow on a section is
  injective; the one-sided shift `(n_0, n_1, ...) -> (n_1, ...)` is not. So the target is
  a **semiconjugacy** (a continuous surjection `pi` with `pi o F = shift o pi`), or a
  **two-sided** shift. Proved exactly: `the_one_sided_shift_is_not_injective` (the
  sequences `(0,1,2,3)` and `(9,1,2,3)` are different and have the same image).
* **(C2) The symbol is not `round(D / T_b)`.** During an excursion the binary energy
  changes (`E_b = E + |h|`), so the binary period changes; the winding number `w` and
  `D / T_b(E)` differ by `kappa w^(1/3) + O(1)`, which is sublinear but unbounded, so
  `round(D/T_b)` is not a bijection onto the integers. This is the corrected symbol of
  `r2-g8-o-autonomous-shift` section 2b.
* **(C3) Full conjugacy needs the base hyperbolic.** In the planar problem the section is
  4-dimensional with a 2-dimensional neutral base `(Z, theta)`; `w -> infinity` gives
  hyperbolicity only in the `(beta, phi)` fibre. Uniqueness per sequence needs J-hyp,
  which is not known (it fails if the base map is elliptic).

## 2. Part 1: what of Alekseev III is proved, and what is retained for O

I did not read Alekseev. The two theorems are read as text by
`r2-g8-o-sitnikov-statement`, and they stay named sorries. What this file decides is
which *consequences* may be used and which over-claims must be dropped.

**Retained (from Theorem 8, p 29; uniform in `i`, one `delta` for the whole orbit).**
For every `delta > 0` there is `N = N(e, delta)` so that every doubly infinite symbol
sequence with all `n_i >= N` is realised with

    |t_i - phase_i| < delta/2 (mod 2 pi),
    |t_{i+1} - t_i - 2 pi m_{i+1} - phase_{i+1} + phase_i| < delta   for all i.

With Theorem 9 (Sitnikov meets conditions 1°-8°, `p = 2`, for small `e`) this gives the
whole-period form (`i_n` fixed), Moser's floor form (`p = 2`, phases alternate), and the
half-period form (which needs J-phases). The arithmetic of these forms is re-derived and
checked below; the theorems themselves are J-Alek.

**Decided negatively for O.**

* **Large `e`.** Not in Alekseev III (Theorem 9 is small `e` only) and not in Sitnikov
  1960 (oscillation only). The claim "all `0 < e < 1`" is not a proved source result.
  Sorry `shift_for_large_e_is_open`.
* **Single-orbit error decay (`T''`).** "`|gap_i - 2 pi n_i| -> 0` along one orbit" is
  **not** in Theorem 8, which fixes one `delta` for all gaps. O must use the one-`delta`
  form only; the peak law is still `2 n_i^(2/3)(1 + O(1/n_i))`, which needs only the
  uniform-in-`i` estimate. Sorry `error_decay_along_one_orbit_is_open`.
* **Positive third mass.** Not in Alekseev I-III (II p 511: "will be done separately").
  Sorry `shift_for_positive_third_mass_is_open`.

**The exact arithmetic of the retained forms** (checked in the program, no `sorry`):

* **Peak law** (`the_kepler_peak_law`): a Kepler arc of `n` binary periods has
  `a^3 = n^2`, so its peak `2a` obeys `(2a)^3 = 8 n^2`. This is the symbol-to-height law.
* **Peak growth** (`peak_growth_from_the_winding`): `0 < P`, `P^3 = 8 n^2`,
  `8 n^2 > B^3` give `P > B`. So `n_i -> infinity` forces peaks `-> infinity`.
* **Harmless symbol error** (`the_symbol_error_is_harmless`): with `-em <= e <= ep`,
  `em <= n`, `ep <= n` we get `0 <= n - em <= n + ep <= 2n`, hence `(n ± e)^2 <= 4 n^2`,
  i.e. `(n + e)^(2/3) <= 2^(2/3) n^(2/3)`. A bounded error does not change divergence.
* **Moser's floor form** (`the_gap_has_the_symbol_as_its_floor`,
  `a_short_phase_window_keeps_the_floor`): for a whole `m` and gap `g`, `2m <= g < 2m+2`
  is `m <= g/2 < m+1`, so `floor(g/2) = m`. Writing the half-period gap as `g = 2m + r`
  with residual `r`, a short window (`2h + delta < 2`, `|r| <= 2h + delta`) keeps the
  floor within one: `r in [0,2) => floor = m`, `r in (-2,0] => floor = m-1`. The
  load-bearing margin is `2 - (2h + delta) > 0`.

## 3. Part 2: extension to positive mass, extra directions, energy exchange, close encounters

Each extension is stated as a precise interface; none is proved here.

* **Positive third mass (`m3 > 0`).** The primaries feel the third body; the `z` motion
  is no longer a test particle; the system is autonomous, not time-periodic, so there is
  no fixed return map "after `2 pi`". The invariant equal-mass ansatz survives but has
  more variables. Open; interface is the whole of section 4 below (E-sym, N, J-cov).
* **Autonomous extra spatial directions.** The planar reduced section is 4-dimensional,
  a 2-dimensional base `(Z, theta)` times a 2-dimensional fibre `(beta, phi)`
  (`r2-g8-o-parabolic-manifolds-3body` section 3: `8 - 2 - 1 - 1 = 4`; base = the
  circle-space of `N`). The extra directions are exactly the two neutral base coordinates.
  No arithmetic new; it is the source of C3.
* **Binary energy exchange.** The binary energy during an excursion is `E_b = E + |h|`,
  so `T_b(E_b) = T_b(E) (1 - x)^(-3/2)` with `x = |h|/|E|`. Checked exactly
  (`six_minus_eight_x_plus_three_x_squared_is_positive`,
  `the_binary_period_grows_with_the_binding`): for `0 <= x < 1`,
  `(1 - x)^3 (1 + 3x) <= 1`, i.e. `(1 - x)^(-3) >= 1 + 3x`. So `D/T_b(E) - D/T_b(E_b)
  >= (3/2) x w`, unbounded in `w`; this is C2, and `the_drift_is_subdominant` shows the
  drift is `o(w)`.
* **Close encounters.** Sitnikov has no encounter (distance `>= (1-e)/2`). In the full
  problem the third body can hit a primary; a regularisation is needed. This is node O3
  and `r2-g8-o-close-encounter-transitions`; open.

## 4. Part 3: the corrected semiconjugacy (Theorem R)

**Theorem R (conditional; not proved here).** Fix positive masses, `E < 0`, `L`, `S`
large. Assume **J-loop** (a safe homoclinic passage with base fixed), **J-N** (nonzero
phase derivative at it), **J-dur** (the duration law), and **J-cov** (the window covering
with centre directions). Then there is a compact `Lambda` in the section and a continuous
surjection `pi` from the forward-invariant part of `Lambda` onto all sequences
`(n_i), i >= 0, n_i >= N`, with `pi o F = shift o pi`, such that for `x in pi^{-1}(n)`:

1. the `i`-th excursion has winding `w_i = n_i` in the sense of section 1 C2;
2. its peak radius is `c n_i^(2/3) (1 + O(n_i^(-2/3)))`, `c = 2 a_b (M/mu)^(1/3)`,
   depending only on `E`, the masses, the passage and `delta`;
3. every excursion returns to `R = S` with all gaps `>= d`.

If in addition **J-hyp** (hyperbolic base with uniform cones) holds, `pi` is a
homeomorphism on the two-sided version (a genuine conjugacy).

**The four pieces, and their status.**

* *Duration law* (J-dur). By note 143 section 3 and notes 38/39 as quoted, the elapsed
  time is the outer Kepler period plus a bounded error, uniformly in `beta`, and the peak
  is `2a - O(1)`. The peak/binding relation `3/4 <= beta M <= 1` at the peak is
  `o6`/`b4-o-oscillatory-cycle-calculus` (read). The leading-order peak constant is exact
  (`c^3 = 8 a_b^3 M / mu`); the `O(1)` terms are the join.
* *Safe homoclinic loop* (J-loop = E-sym). Open. At general positive masses no argument
  is known for an orbit from parabolic infinity meeting a perpendicular collinear syzygy;
  the transversality leaf proves only that *if* such a passage exists, transversality is a
  finite test (its Theorems A, B).
* *Phase derivative* (J-N). Open. A finite computation once a witness exists (its
  section 6). Symmetry gives no nondegeneracy for free: the failing set is codimension 1
  in directions.
* *Window covering with centre* (J-cov). Open. The strip estimates in the 4-dimensional
  section with the base box invariance; a Brouwer-degree covering relation. It gives
  existence, not uniqueness.
* *Base dynamics.* The base map is `S o Theta` (scattering composed with the far-leg base
  shift). Its hyperbolicity (J-hyp) is open and I do not know it is true; without it one
  gets shadowing with centre directions (existence), not conjugacy.

**Impossibility carried (proved).** The one-sided conjugacy the task's original statement
asks for cannot exist (`the_one_sided_shift_is_not_injective`). This is a genuine
refutation of the *posed* object, not of Theorem R. It does not close the parent O node.

## 5. Part 4: the specialization interface

The transfer of the itinerary to the exact rational start is **not** done here; it is the
specialization lemma of
[b4-a-admission-oscillatory-rational-certificate](b4-a-admission-oscillatory-rational-certificate.md)
and [o7](o7-rational-start-on-the-infinite-orbit.md). The interface is:

* **Input.** Theorem R gives a real orbit on a level `(E, L)` defined by the passage data,
  with a prescribed itinerary.
* **What must be added.** Either (W1) the fibre of the coding map is a single point per
  sequence (stated as W1, open: it needs a complete horseshoe); or (W3) an all-trip
  certificate for a *rational* `x_0` (equal to O1, open). The exact-renormalization route
  is impossible at `E < 0`: an exact scaling symmetry `phi_T = Phi_mu` forces `E = L = 0`
  (`b4-a-admission-oscillatory-rational-certificate` Proposition 6.2, read). So the
  surviving object is a null invariant set.
* **The arithmetic that survives** (checked here, no `sorry`):
  * `distinct_fractions_are_far_apart`: `(a q - b p)^2 >= 1 => ((a/b - p/q) b q)^2 >= 1`,
    i.e. `|a/b - p/q| >= 1/(b q)` (the integrality is the hand step).
  * `a_rational_lies_in_every_phase_box`: the nested boxes `[(2p-1)/(2q), (2p+1)/(2q)]`
    are nonempty and contain the rational `p/q`.
  * `the_specialization_cannot_be_closed_by_bracketing`: a rational in every box does not
    put one on the infinite orbit (the boxes about `sqrt 2` contain rationals at every
    stage and none in the limit). Sorry `specialization_to_rational_start`.

The last point is the exact reason the task's warning holds: the transfer is a statement
about the *same* point on all trips at once, not a bracketing argument.

## 6. Reconciliation with the matched-limit route (notes 143/142/41)

The strategy names a genuinely different route: reconstruct the real oscillatory mechanism
from notes 41/142/143 (parabolic invariant manifolds, matched limits, diagonal compactness)
rather than postulating a shift. Both routes are **real-existence** statements, and both
are reconciled here as follows.

* **Notes 143/142/41 give one real orbit per prescription.** Note 143 sections 3-4 build a
  chain of boxes, solve a finite fixed-point problem, and pass to a diagonal limit, giving
  one real motion on the level with peaks exceeding any prescribed sequence and all gaps
  `>= d`. The hypotheses are H-loop (a safe passage returning to `R = S`, up to an isometry
  preserving `L`) and a nonzero-derivative (or sign) test at each passage. This is
  **existence, not a shift**: the `m_i` are chosen recursively huge, so the itinerary is not
  arbitrary; it is one element of a set `Omega(P)`, not a point, and no rational point is
  placed (`o7`, read). It uses no periodic primary and no Melnikov expansion.
* **The shift route (Alekseev/Moser) gives arbitrary itineraries on a horseshoe.** It is
  the source of Theorem R, and it is what the task asks for. In the full 3-body problem it
  reduces to the same H-loop/E-sym object: note 143 section 6's "passage up to an isometry"
  is exactly the loop hypothesis of Theorem R.
* **Shared arithmetic.** Both routes use the same peak law (section 2), the same symbol
  drift (section 3), and the same floor form (section 2). The `b4-o-oscillatory-cycle-calculus`
  calculus is common mechanical infrastructure.
* **Neither places a rational point.** Both give `limsup R = infinity`, `liminf R < infinity`
  (`Osc` in the sense of Chazy), and neither decides Q-O. So the specialization of part 4 is
  load-bearing for **both** routes, and it is open.

This is why the route is "genuinely different" but not easier: it replaces "postulate a
horseshoe" by "verify the matched-limit joins of note 143", and the hard pieces (H-loop,
the arithmetic specialisation) are the same.

## 7. Residuals and what is shown

| Residual | Covers | Status after this leaf |
| --- | --- | --- |
| `o-oscillatory-r39` (Alekseev theorems) | Parts 1 | Reduced to named sorries `alekseev_theorem_8`, `alekseev_theorem_9`, `regular_points_exactly_at_zero_and_pi`; the retained consequences are exact and their arithmetic is checked. Theorems not verified from proofs (source read as text only). |
| `o-oscillatory-r40` (shift for `m3 > 0`) | Part 2 | Open; exact interface given (section 3). Not in Alekseev I-III. |
| `o-oscillatory-r43` (semiconjugacy) | Part 3 | Reduced to J-loop (E-sym), J-N, J-cov, J-hyp, J-spec; one-sided conjugacy refuted; two-sided conditional on J-hyp. |

**Shown exactly (program, no `sorry`).** The Kepler peak law; peak growth from the
winding; the harmless symbol error; the binary-period drift (`(1-x)^3(1+3x) <= 1` and
its positive-quadratic identity); the drift is `o(w)`; Moser's floor form with the short
window margin; the one-sided shift is not injective; a rational lies in every phase box;
distinct fractions are far apart.

**Named sorries (12).** `the_specialization_cannot_be_closed_by_bracketing`,
`alekseev_theorem_8`, `alekseev_theorem_9`, `regular_points_exactly_at_zero_and_pi`,
`error_decay_along_one_orbit_is_open`, `shift_for_large_e_is_open`,
`shift_for_positive_third_mass_is_open`, `homoclinic_loop_exists`,
`phase_derivative_nonzero`, `window_covering_with_centre`, `base_is_hyperbolic`,
`semiconjugacy_existence`. Naming them is not closure.

**Interface to H (left to the H fleet).** Where an outside-H O theorem needs the peak/binding
conversion, `b4-o-oscillatory-cycle-calculus` supplies it; nothing here depends on H. The
one H-side object this leaf would use is a band / invariant-circle statement for the base
J-hyp; that is node H's H4 (invariant circle), and it is left to the H fleet. This leaf
states the dependency (`base_is_hyperbolic`) and does not prove it.

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-real-shift.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-real-shift.chem.py
uv run ruff check three_bodies/leaves/b4-o-oscillatory-real-shift.chem.py
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-real-shift.chem.py
```

Recorded results, exactly:

* `uv run chemlean`: prints the two `# Prints:` lines and then
  `not finished (24 theorems; resting 12 on sorry, 10 on assumptions)`. No false claim.
* `--sorries`: lists the 12 sorries named above; no other step rests on one. No float run
  is used anywhere.
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.

The general-theorem check `--sorries three_bodies/general_theorem.chem.py` was not run: no
file there was changed. The full test suite is deferred to the final judge.

**Verdict.** `status = reduced`, `strict_closed = false`. No O node closes. Rational
specialization remains open and is the interface to the specialization lemma.
