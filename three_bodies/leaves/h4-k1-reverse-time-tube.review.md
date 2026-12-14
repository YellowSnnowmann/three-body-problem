# Independent adversarial review: h4-k1-reverse-time-tube

Verdict: **conditionally sound arithmetic core; not strict and not a discharge of hypothesis S at
the induction's width.** `strict_closed = false`. The leaf is honest about being conditional, and
the two corrections it advertises are right: `C_A = C A / a_min`, `tau_* = delta0/(2 A C^2)`,
and the same-width plain S1 is false. But the proved range `0 < tau <= tau_*` sits about `10^4913`
times below the induction's own working width `sigma = 1/24`, so S1/S2 as proved do not
instantiate hypothesis S of `r3-k1-data-d-free-induction-constants` without rescaling the data
tube. Two further statement defects are listed below. No proof file was edited; no commit was made.

## Fresh checks (run in the worktree)

```sh
uv run chemlean three_bodies/leaves/h4-k1-reverse-time-tube.chem.py        # passes
uv run chemlean --sorries three_bodies/leaves/h4-k1-reverse-time-tube.chem.py
#   not finished (8 theorems; resting 1 on sorry)
uv run ruff check three_bodies/leaves/h4-k1-reverse-time-tube.chem.py       # pass
uv run ruff format --check three_bodies/leaves/h4-k1-reverse-time-tube.chem.py  # pass
```

`--sorries` lists exactly the three named antecedents the `.md` section 9 claims: LIP, group
law/period/completeness/holomorphy, and the `K_in` facts. The repo-wide `ruff`/format run is not
clean, but that is pre-existing across the leaf scripts and is not introduced by this file.

## What was checked, and is correct

* **`C_A`.** With Hermitian inner displacement `|d| <= A tau`, `A = sqrt(3(a_q^2+a_u^2))`, LIP
  gives `|g_t z - g_t c| <= C A tau`, hence each inner coordinate is `<= C A tau <= (C A/a_min)
  tau a_x`. `C_A = C A/a_min` is a correct (not minimal) dilation. The program checks
  `A^2 >= 3 a_min^2` and both coordinate directions. Correct.
* **`tau_*`.** The reverse-time step needs `A tau (C + 1/C) <= sigma_1 = delta0/C`, i.e.
  `A tau <= delta0/(C^2+1)`, plus `C A tau <= sigma_1`. `tau_* = delta0/(2 A C^2)` gives
  `A tau_* = delta0/(2C^2) <= delta0/(C^2+1)` since `2C^2 >= C^2+1`, and the second condition
  also holds. So `delta0/C` is genuinely insufficient: it would need
  `A <= C/(C^2+1) < 1`. The program's `the_start_radius_is_delta0_over_two_a_c_squared` verifies
  exactly this arithmetic. Correct.
* **S1(a), S1(b), S1(c).** S1(a) is exact set equality from the group law and `t` ranging over
  `R`, with the outer coordinates fixed. S1(b) is the `C_A` coordinate estimate above with the
  target centre `(g_t c_in, y, v)`; `g_t c_in in K_in` is the second half of LIP, and the outer
  conditions are unchanged and then widened since `C_A >= 1`. S1(c) follows. Correct.
* **Same-width counterexample (section 5).** I recomputed the linearisation of
  `X_I = a^{3/2}(u, -q/r^3)` at the circular point `q=(a,0,0)`, `u=(0,a^{-1/2},0)`:
  `d(X_I)_{q_2} = 3 dq_1 + 4 a^{3/2} du_2`, and the third coordinate decouples. Along the corner
  `b=(0,tau a_q,0,tau a_u,0,0)` this gives `(g_t z)_{q_2} - (g_t c)_{q_2} =
  tau a_q + 4 t a^{3/2} tau a_u + O(t^2) > tau a_q`. A numerical finite-difference of the flow
  field with the state-dependent `a^{3/2}` reproduces `dX_{q_2}/dtau = 4 a^{3/2} tau a_u` and the
  opposite corner gives the negative, so the `q_2`-extent grows by `8 t a^{3/2} tau a_u > 0`.
  No same-width polydisc of any centre has `q_2`-extent more than `2 tau a_q`. The refutation of
  the plain same-width S1 is sound.
* **Literal vs saturated S2.** The "S2-literal" remark is right: `z in T_(tau-delta)(c)` plus a
  coordinatewise triangle inequality puts the `delta a_x(c)` polydisc in `T_tau(c)`, with no flow
  and no reverse time. That is the form used at `r3-k1-data-s4a-chart-transfer.md:150` ("Cauchy on
  `T_(sigma/2)(c)` with margin `sigma/4`"). The saturated form is the one that needs reverse time.
* **Lemma T, inner part.** For `q` with `|q-z| <= A tau/C`: `|z - g_t c_in| <= C A tau`,
  `|q - g_t c_in| <= A tau(C+1/C) <= sigma_1`, and `g_{-t}` LIP gives
  `|g_{-t}q - w| <= A tau`, hence `|g_{-t}q - c_in| <= 2A tau`. This is sound, provided the
  two-point LIP form. That form is not literally in the saturated-tube leaf, but it does follow
  from the same Gronwall run on the difference of two solutions; it should be recorded as a
  derived antecedent rather than quoted as if it were claim (ii).

## Defects found

1. **The proved width window does not reach the consumer's width (principal blocker).**
   `C = exp(2 pi Lambda)` with `Lambda <= 900` is `~10^2456`; hence
   `tau_* = delta0/(2 A C^2) ~ 10^-4914` for `A` of order one. The d-free induction assumes
   hypothesis S for `0 < tau <= sigma` with `sigma = 1/24`, uses `T_sigma` at `s = 6`, and states
   its conclusion on `T_(sigma/2)`. Since `tau_* << sigma` (by about `10^4913`), S1/S2 as proved
   **do not instantiate S at the induction's stated width**. To apply them one must rescale the
   whole data tube (`a_q, a_u, sigma, Rq0` or the working width) down by `~1/C^2` in absolute
   terms. All constants remain free of `d`, which is the only thing the d-free leaf asks formally,
   but the usable tube collapses by a fixed astronomical factor. Section 6(C) and section 8 item 7
   describe the remaining work as "the next working width `tau_{s+1} <= tau_s/K`" with a "fixed
   loss `K`" and do not mention that the *starting* width must satisfy `tau_0 <= tau_*`; item 7
   therefore understates the blocker. This is not a defect in the inequalities, but the leaf's
   closing sentence ("The proposed route is valid after replacing `C` by `C_A` ... and `delta0/C`
   by `tau_*`") is too strong: the route is valid only on tubes `~1/C^2` of the data scale, and
   the downstream fixed-width domain (normal-form arc containment, S4a's `sigma/2` tube) is not
   recovered with the crude `C`.
2. **S2's "same outer centre" clause is false as stated.** For `z = g_t w` with `w in T_tau(c)`,
   `g_t` leaves the outer coordinates at `w`'s outer part, which is only within `tau a_x` of
   `c`'s outer part `(y,v)`; it is not equal to it. A polydisc *about `z`* in the outer
   coordinates is centred at `z`'s outer part, so "its outer centre is `c`'s outer part `(y,v)`"
   is wrong. The containment itself still holds, but needs the correct reason
   `(1 + delta) tau a_x <= K tau a_x` in the outer coordinates (`delta = 1/(2C) <= 1/2` and
   `K = 2A/a_min >= sqrt(3) > 1.5`); the proof's stated reasons ("the radii are at most the
   `T_tau(c)` outer widths because `delta <= 1/2`", "`K >= 1`") do not establish it. Restate S2
   as: the polydisc about `z` with inner radii `delta tau a_q, delta tau a_u` and outer radii
   `delta tau |y|, delta tau c_m |y|^{-1/2}` lies in `T_{K tau}(c)` (hence `Sigma_{K tau}`), i.e.
   its outer coordinates are within `(1+delta) tau a_x(c)` of `c`'s outer part.
3. **The program under-checks the saturation width.** `saturation_width_k` verifies
   `K a_x >= A` with `K = 2A/a_min`, but Lemma T needs `K a_x >= 2A` (the reverse-time ball has
   radius `2A tau`, not `A tau`). The needed inequality is true (`K a_x = 2A a_x/a_min >= 2A`),
   but the machine check as written does not certify it: a wrong `K = A/a_min` would still pass
   `K a_x >= A` while invalidating the proof. The `.md` section 9 bullet repeats the weaker
   inequality. Fix the check to `(K a_x)^2 >= (2A)^2`.
4. **Minor reporting.** The program checks the scalar identities only on finite rational grids
   (`ai, bi` ranges), which the program docstring says; `.md` section 9's "Checked in exact
   rationals" can be read as universal. The identities are in fact valid for all positive widths,
   but the program is a spot check, not the proof.

## Remaining joins and blockers (exact)

None of these is discharged by this leaf; all are open.

1. **(LIP) and flow facts.** Gronwall Lipschitz bound, completeness, holomorphy, group law, and
   `g_t` fixing `Y',V'`, from `r3-k1-data-saturated-tube.md` claims (i)/(ii) and section 4, which
   rest on ODE theory (T1) and the identity theorem (T2), both `sorry` there. The two-point LIP
   form used in Lemma T is an added consequence of the same argument (see above).
2. **Real period `g_{2 pi} = id`** on `K_in` (`r2-g1-h21-circle-action-complex-tube.md`), read.
3. **`K_in` compact, real-flow invariant, inner projection of `K`** (saturated-tube step 1 and
   J2/J3), a hand join.
4. **Outer part of a centre / `V'` width.** That centres have real outer part with
   `|y| >= r0 = 1/16` and `|v| <= c2 |y|^{-1/2}` is the same J2/J3; D1's source tube has no `V'`
   width, and `c_m |y|^{-1/2}` is harmless only because `Psi` has no `V'` dependence (a read).
5. **S3.** `omega^{-1} = I^3 <= c_omega = 5/3` on the tube (saturated-tube claim (iv)); used by
   (P), not by S1/S2.
6. **Textbook.** Cauchy on a polydisc, name only, not looked up.
7. **Re-basing of the induction.** The d-free leaf's norms, shrinking sequence, margin
   `delta = sigma/(6n)`, and functions (which must be holomorphic on the saturation, not only on
   the plain tube) must all be restated on `Sigma_tau`. This is not carried out. It must include
   the width reset of defect 1: `tau_0 <= tau_* = delta0/(2 A C^2)`, i.e. an absolute domain loss
   of `~1/C^2 ~ 10^-4912`, not merely a `K`-loss.
8. **Constants collection.** `C_F, C_I, sigma_F, sigma_I` and the corrected chart are still not
   collected (H-ROUND3 k1 obligation (2)).
9. **Second-agent check.** This review is one adversarial read, not a second independent
   derivation; no k1 leaf had a second-agent check before this.

The leaf does **not** close `r3-k1-data-d-free-induction-constants`, does not establish its
hypothesis S at `sigma = 1/24`, and does not close `r2-g1-h21-induction-and-p-analyticity`. It
supplies a correct conditional saturation statement for `0 < tau <= tau_*` plus two valid
corrections to the proposed repair.

## Status ledger

* `strict_closed`: **false**.
* Soundness: **conditionally sound** for S1(a,b,c) and the inner part of Lemma T / S2; **false as
  literally stated** in S2's "outer centre is `c`'s outer part" clause, which is a repairable
  wording error; principal applicability blocker is the `tau_*` versus `sigma = 1/24` scale gap.
* Only file written by this review: `three_bodies/leaves/h4-k1-reverse-time-tube.review.md`.
