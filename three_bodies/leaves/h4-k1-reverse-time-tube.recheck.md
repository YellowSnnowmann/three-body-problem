# Recheck: h4-k1-reverse-time-tube after repair

Independent recheck of [h4-k1-reverse-time-tube.md](h4-k1-reverse-time-tube.md) and
[h4-k1-reverse-time-tube.chem.py](h4-k1-reverse-time-tube.chem.py) after the repair prompted by
[h4-k1-reverse-time-tube.review.md](h4-k1-reverse-time-tube.review.md). I read the original
review, then the repaired files; I did not edit the proof, run no chemlean changes, commit nothing.
Only this file was written.

**Verdict: the repair is sound and every review finding is addressed without weakening a claim or
hiding a blocker.** The leaf remains conditional (`strict_closed = false`); it still does not
discharge hypothesis S of the d-free induction at the consumer's width. That is stated more
plainly now, not less.

## Fresh checks (run in the worktree)

```sh
uv run chemlean three_bodies/leaves/h4-k1-reverse-time-tube.chem.py
#   prints the corrected-constants line; not finished (8 theorems; resting 1 on sorry)
uv run chemlean --sorries three_bodies/leaves/h4-k1-reverse-time-tube.chem.py
#   not finished (8 theorems; resting 1 on sorry)
#   lists the three antecedents: LIP + two-point form; group law/period/completeness/holomorphy;
#   K_in compact/invariant/projection
uv run ruff check three_bodies/leaves/h4-k1-reverse-time-tube.chem.py        # All checks passed!
uv run ruff format --check three_bodies/leaves/h4-k1-reverse-time-tube.chem.py  # 1 file already formatted
```

The `--sorries` count and the three listed antecedents match the claim in `.md` section 9 exactly.

## Review findings, one by one

1. **Principal blocker: `tau_*` far below `sigma = 1/24` — fixed, and made louder.** The header
   now says the proved range `0 < tau <= tau_*` is "about `10^4913` times below the induction's
   working width `sigma = 1/24`". Section 6(C) adds a paragraph "But the start of the nested scheme
   is not at the induction's width", with the numeric scale and "The leaf does not claim the
   consumer's fixed width is reached." Section 8 item 7 now states the width reset
   `tau_0 <= tau_* = delta0/(2 A C^2)`, an absolute loss `~1/C^2 ~ 10^-4912`, and "the consumer's
   fixed-width domain is not recovered here". Section 10 restates it. The old over-strong closing
   sentence is gone. No claim was widened; the scope was narrowed to match what is proved.

2. **S2 "same outer centre" clause was false — fixed.** Theorem S2 no longer claims the outer
   centre is `c`'s outer part `(y,v)`. It states the outer coordinates "lie within `(1+delta)
   tau a_x(c)` of `c`'s outer part", and explicitly "Its outer centre is `z`'s outer part, which is
   only within `tau a_x(c)` of `(y,v)`; it is not `c`'s outer part." The proof of S2 now uses the
   correct reason: `(1+delta) tau a_x(c) <= K tau a_x(c)` from `delta <= 1/2` and `K >= 3/2`,
   exactly the argument the review asked for. Section 10 repeats the corrected wording.

3. **Program under-checked the saturation width — fixed.** `saturation_width_k` now checks
   `K2 * ax * ax >= 4 * A2`, i.e. `(K a_x)^2 >= (2A)^2`, with a docstring saying the sharp `2A` is
   used "so a wrong `K = A/a_min` would fail the check". `.md` section 9 bullet now states
   `(K a_x)^2 >= (2A)^2 ... (the check uses the sharp `2A`, not the weaker `A`)`. I confirmed the
   code and the prose agree.

4. **Minor reporting: finite rational grids — fixed.** `.md` section 9 now says the program
   "evaluates the scalar identities on **finite rational grids** (`ai, bi` ranges), so it is a spot
   check, not a universal proof", and adds that a hand argument, not the grid, establishes the
   identities for all positive widths. No universal claim remains.

## Independent verification of the mathematics

I rederived the pieces rather than trusting the repair.

* **Inflation and `C_A`.** `A^2 = 3(a_q^2+a_u^2) >= 3 a_min^2`, so `A/a_min >= sqrt(3) > 1`.
  `C_A = C A/a_min` gives `C_A a_min = C A` (tight coordinate) and `C_A a_x >= C A`. S1(b) is
  `|g_t z_in - g_t c_in| <= C|d| <= C A tau`, each coordinate `<= C A tau = C_A tau a_min`, so the
  inner conditions of `T_{C_A tau}(g_t c_in)` hold; outer unchanged and widened since `C_A >= 1`.
  S1(a) is exact set equality from the group law with `t` over `R`. S1(c) follows. Correct.

* **`tau_*`.** The reverse-time step needs `A tau (C + 1/C) <= sigma_1 = delta0/C`, i.e.
  `A tau <= delta0/(C^2+1)`; `tau_* = delta0/(2 A C^2)` gives `A tau_* = delta0/(2C^2) <=
  delta0/(C^2+1)` since `2C^2 >= C^2+1`. The naive `delta0/C` would need `A <= C/(C^2+1) < 1` and
  fails. Confirmed by hand and by `the_start_radius_is_delta0_over_two_a_c_squared`.

* **Lemma T.** `|w - c_in| <= A tau`, so `|z - g_t c_in| <= C A tau` and
  `|q - g_t c_in| <= A tau(C+1/C) <= sigma_1`; `z` is within `sigma_1/2` of `g_t c_in` since
  `C A tau_* <= sigma_1/2`. Applying the two-point LIP to `g_{-t}` on the common ball about
  `g_t c_in in K_in` gives `|g_{-t} q - w| <= A tau`, hence `|g_{-t} q - c_in| <= 2A tau`, which
  sits in the per-coordinate polydisc of width `K tau a_x` with `K = 2A/a_min` because each
  coordinate `<= 2A tau <= K tau a_x`. Sound, given the two-point form.

* **S2.** The inner polydisc radius is `delta tau A = A tau/(2C) < A tau/C`, inside the Lemma T
  ball. Outer coordinates: `z`'s outer part equals `w`'s (flow fixes outer), within `tau a_x(c)` of
  `c`'s; a point within `delta tau a_x(c)` of `z`'s is within `(1+delta) tau a_x(c) <= K tau a_x(c)`
  of `c`'s. `K = 2A/a_min >= 2sqrt(3) > 3/2` and `delta = 1/(2C) <= 1/2`; the line in the proof
  writing `K >= sqrt(3) > 3/2` is weaker than the truth, hence true. Correct.

* **Section 5 counterexample.** I recomputed the derivative of `X_I = w^3(u, -q/r^3)`,
  `w^3 = a^{3/2}`, `a = -1/(2 eps)`, `eps = u.u/2 - 1/r`, at the circular point. The `q_2` row is
  `d(X_I)_{q_2} = 3 dq_1 + 4 a^{3/2} du_2`, and `q_3` decouples. A finite-difference of the actual
  field confirms `dX_{q_2}/dq_1 = 3` and `dX_{q_2}/du_2 = 4 a^{3/2}`. The corner
  `b = (0, tau a_q, 0, tau a_u, 0, 0)` then gives `(g_t z)_{q_2} - (g_t c)_{q_2} = tau a_q +
  4 t a^{3/2} tau a_u + O(t^2)`, the opposite corner its negative, so the `q_2`-extent exceeds
  `2 tau a_q` while every same-width polydisc has extent exactly `2 tau a_q`. The refutation of a
  same-width S1 is sound.

* **Constants and scale.** `C = exp(2 pi * 900) ~ 10^2456`, `C^2 ~ 10^4912`,
  `tau_* ~ 10^-4914`, `sigma ~ 10^-1.4`, so the gap is `~10^4912`, written as "about `10^4913`"
  and `~10^-4912` for `1/C^2` in section 8. Approximate, correctly labelled.

## Residual blockers and joins (all still open; none hidden)

These are the same joins the original review listed, and the repaired `.md` section 8 keeps them
open: (LIP) and its two-point form (the two-point form is now explicitly recorded as a derived
antecedent, not quoted as claim (ii)); the real period `g_{2 pi} = id`; `K_in` compactness,
real-flow invariance and the J2/J3 projection; the outer-part / `V'` width joins; (S3); textbook
Cauchy; and the re-basing of the d-free induction on `Sigma_tau`, now including the width reset
`tau_0 <= tau_*`. The `V'` width and the `Psi`-has-no-`V'`-dependence read are still named as
antecedents. Nothing is claimed strict.

## Status ledger

* `strict_closed`: **false**.
* All four original review defects: **fixed**, with the scope narrowed (not the claim weakened) on
  the width gap. Fresh `chemlean`, `--sorries`, `ruff check`, and `ruff format --check` all pass;
  `--sorries` lists exactly the three named antecedents.
* The proof's arithmetic and the section 5 counterexample are independently confirmed above.
* Only file written by this recheck: `three_bodies/leaves/h4-k1-reverse-time-tube.recheck.md`.
