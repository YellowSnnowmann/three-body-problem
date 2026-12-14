# Recheck: s1-uniform-drift after repair

Independent recheck of [s1-uniform-drift.md](s1-uniform-drift.md) and
[s1-uniform-drift.chem.py](s1-uniform-drift.chem.py) after the repair prompted by
[s1-uniform-drift.review.md](s1-uniform-drift.review.md). I read the original review first,
then the repaired files. I edited no proof file, launched no agent or workflow, and made no
commit. Only this file was written.

**Verdict: the repair addresses all five review findings in the leaf and does not weaken a
claim or hide a blocker.** The theorem statement, hypotheses, constants, and program are
unchanged; the repair only adds a "Consumer interface requirements" subsection and corrects
the prefix sentence in section 4. One minor documentation defect remains: the new text cites
"section 8", and this leaf has only sections 1--7. `strict_closed` stays **false**.

## Fresh checks (run in the worktree, after the repair)

```sh
uv run chemlean three_bodies/leaves/s1-uniform-drift.chem.py
#   uniform DR scalar steps checked; analytic joins remain in the markdown
#   ok (10 theorems; resting 9 on assumptions)
uv run chemlean --sorries three_bodies/leaves/s1-uniform-drift.chem.py
#   ok (10 theorems; resting 9 on assumptions); no sorry
uv run ruff check three_bodies/leaves/s1-uniform-drift.chem.py        # All checks passed!
uv run ruff format --check three_bodies/leaves/s1-uniform-drift.chem.py  # 1 file already formatted
```

The count matches the 10 `@theorem`s in the program and the review's "10 scalar
identities/inequalities"; the one unconditional theorem is `two_leg_clock_constant`, the
other 9 rest on `given`. The repaired commit `f237a3c` touched only the `.md`; the `.chem.py`
is byte-identical to `6a49063`. Fresh runs above agree with the original review's results.

## Review findings, one by one

1. **Assembly (A1) shrink factor of two -- addressed.** The new item 1 (lines 93--98) states
   that DR admits a launch only in `[a_lo+alpha, a_hi-alpha]` and concludes drift `<= alpha/2`,
   while the assembly's (A1) shrinks by `da` and claims drift `<= da`. It gives both correct
   routes: set `alpha = 2 da` (the admitted set narrows to `[a_lo+2da, a_hi-2da]`, so a launch
   admitted only by the old `da` shrink can sit outside), or restate DR with conclusion
   `<= alpha`. I checked the assembly: (A1) is `a(t0) in [a_lo+da, a_hi-da]` and (DR) claims
   `|a-a(t0)| <= da`. The documented mismatch is real and the statement of it is accurate.
   DR itself is unchanged and consistent; no claim was widened.

2. **Re-entry eccentricity `eta` -- addressed, with one bad reference.** Item 2 (lines
   99--102) says DR returns `e <= 1-eta/2`, so a re-launch needs a fresh budget
   `eta' = eta/2`; this is correct since `1 - (1-eta/2) = eta/2`, and it does not re-admit with
   the same `eta`. The assembly's (A1) does require `e0 <= 1-eta`. **Defect:** the sentence
   ends "the S2 fresh-launch data that section 8 leaves open", but this leaf has no section 8
   (its sections are 1--7; section 7 is where S2's fresh uniform launch data is named). The
   reference is dangling in-file; it should read "the parent assembly's section 8" or
   "section 7 below". The parent assembly's section 8 does declare this open, so the intent is
   clear, but a consumer reading this leaf alone meets a missing section. This is a
   documentation error only; it hides no blocker and changes no bound.

3. **This leaf's own `S*` in `S_0` -- addressed.** Item 3 (lines 103--108) says the assembly's
   `S_0` uses the older `C_L = 320 s_max+1` from `r2-g1-drift-pointwise-from-integrals` and
   does not contain this leaf's `S* = max(S_geo,(D*)^(2/3))`, which enforces `S >= 14 a_hi` and
   `mt S >= 16 h_max^2`. I checked the assembly: `S_0 := max(S*, 4a_hi, 2a_hi+d,
   (4C_L/j_l)^(2/3))` with `C_L = 320 s_max+1`, and its `S*` is the older DR's constant. The
   statement is accurate. The one caveat is presentational: both files call the constant `S*`,
   so the sentence "The assembly's `max(S*,4a_hi,2a_hi+d,...)`" must be read with the
   assembly's `S*`, not this leaf's. The wording "The assembly's" does make that distinction.

4. **Endpoint leaf and NOHIT -- addressed in this leaf.** Section 2 now says NOHIT was
   originally assumed so the osculating elements exist, and that the bootstrap proves a
   positive inner gap instead; item 4 says `r >= a(1-e) >= eta a_lo/2 = 2 r_min > 0` is not
   `r >= d`, and that the floor `r >= d` comes from the separate `J(t0) >= j_l` margin and the
   Loss bound. Both statements are correct: with `e <= 1-eta/2`, `a >= a_lo`, J2 gives
   `r >= a_lo eta/2 = 2 r_min`. The far gaps stay positive with `R >= 14 a_hi`, so J5 runs
   without NOHIT. **Residual cross-file staleness, not a defect in this leaf:**
   `s1-escape-and-return-endpoint-hypotheses.md` section 4 still says DR "is read here under
   NOHIT", and its section 7 still lists DR as a named sorry. That consumer was not updated.
   Its TAIL and `J_infty = 0` cases also remain open there; the parent
   `s1-strict-assembly.md` keeps TAIL/P2/P3 open. This leaf does not claim to close them.

5. **Section 4 prefix wording -- fixed and correct.** The old sentence suggesting a prefix use
   its final radius in place of `B` is gone. The replacement (lines 169--173) says a prefix is
   bounded by the whole-leg integral at the true turn `B`; `B = R_f` is not the same
   inequality since `v` is nonzero at the prefix end, but `R^(-3)|R'|^(-1)` is nonnegative and
   the prefix interval lies in the full leg, so the prefix integral is at most the full-leg
   integral. I re-derived the full-leg integral and this monotonicity step; it is right. No
   consumer can now instantiate `B = R_f`.

## Independent verification of the mathematics (not trusting the repair)

I re-derived the load-bearing pieces before accepting the unchanged claims.

* **Exponent and radial clock.** On a monotone leg, `d(v^2/2) = R'' dR` and `Lambda >= 1/2`
  give `v^2 >= mt(1/R - 1/B)`, so `|R'| >= sqrt(mt) sqrt((B-R)/(RB))` and
  `int R^(-3) dt <= mt^(-1/2) B^(-3/2) int_{S/B}^1 x^(-5/2)(1-x)^(-1/2) dx`. The split at
  `x=1/2` gives at most `(2sqrt2/3)x0^(-3/2) - 8/3` and `8`, and `2sqrt2 x0^(-3/2)` for
  `x0 > 1/2`; all are below `9 x0^(-3/2)`. `B^(-3/2)` cancels `(S/B)^(-3/2)`, leaving
  `9 S^(-3/2)/sqrt(mt)` per leg and `c3 = 18/sqrt(mt)`, independent of `B`, `v0`, duration,
  and outer energy. The unbounded leg gives `(2/3)S^(-3/2) <= 9 S^(-3/2)`. Correct.

* **Constants and `D*`.** With `C_a = 2 a_hi^2 K_eps c3/kappa`, `C_s = K_s c3`, and the three
  `D*` terms, `S >= D*^(2/3)` gives `C_a S^(-3/2) <= alpha/2` and `<= a_lo/9`, and the `c3`
  cancels in the spin and `h` terms, leaving `K_s c3/D* <= sqrt(kappa a_lo eta)/20` and
  `K_h c3/D* <= h_max/2`. The first `D*` term is correctly written as
  `(2 a_hi^2 K_eps/kappa) max(2/alpha,9/a_lo)` after cancelling `c3`. Correct.

* **`Lambda >= 1/2`.** `|h| <= 2h_max` and `mt S >= 16h_max^2` give
  `|h|^2/(mtR) <= 4h_max^2/(mtS) <= 1/4`. `|U| <= 12 mt r^2/R^4` gives
  `R^2 N.U/mt >= -12 r^2/R^2 >= -48 a_hi^2/S^2 >= -1/4` using `r < 2a_hi` and `S >= 14a_hi`
  (the `mt` cancels). Correct; `48/196 < 1/4` is tight but true.

* **Spin closure.** At launch `1-e0^2 >= 2eta-eta^2 >= eta`; with spin loss `<= 1/20` and
  axis gain `<= 1/9`, `(19/20)^2/(10/9) = 0.81225 > 3/4`, giving
  `1-e^2 >= (3/4)(2eta-eta^2) >= eta-eta^2/4`, hence `e <= 1-eta/2`. Correct.

* **No hidden vector or integral theorem.** The program checks only scalar algebra; J1 (Newton
  and vectors), J2 (osculating Kepler facts), J3 (tidal estimate), J4 (FTC, change of
  variables, Beta calculus), and J5 (ODE continuation) remain hand joins, as the header and
  section 1 say. J3's tidal leaf still carries the named sorry
  `taylor_remainder_and_segment_steps`. The status line "proved-conditional, not strict" is
  accurate, not softened.

## Residual blockers and joins (still open, none hidden)

`strict_closed` is **false**. Still open: the J1--J5 hand joins; J3's dependency on the tidal
leaf with its named sorry; the grazing launch band; TAIL for the final leg; the P2/P3
`J_infty = 0` equality; S2's fresh uniform launch data at every trip; and the absence of any
sum of losses over trips. The header and section 7 keep the strict joins and S1's other gaps
in view, and `s1-strict-assembly.md` keeps TAIL/P2/P3/grazing open. The DR theorem itself is
sound and uniform at `gamma = 3/2`, conditional on J1--J5; I found no counterexample.

## Status ledger

* `strict_closed`: **false**.
* Review findings 1--5: **addressed in the leaf**, with no change to the theorem, hypotheses,
  constants, or program.
* Residual documentation defect: line 101's "section 8" is a dangling reference; fix to the
  parent assembly's section 8 or this leaf's section 7.
* Residual cross-file item: the two consumers were not edited; `s1-escape` section 4 still
  says DR is read under NOHIT, and the assembly's (A1)/(DR) still uses the `da`-shrink form.
  The repaired leaf now documents the interface conditions that a consumer must match.
* Fresh `chemlean`, `--sorries`, `ruff check`, and `ruff format --check`: all pass; 10
  theorems, 9 resting on assumptions, no `sorry`.
* Only file written by this recheck: `three_bodies/leaves/s1-uniform-drift.recheck.md`.
