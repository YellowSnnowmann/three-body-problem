# h4-k7-clock-direct-windowed-eccentricity: the eccentricity form with the window condition, done directly

Serves core k7-clock (the window-conditioned eccentricity form and its coverage), one of the six
theorem-sized components of the direct Sundman-clock closure. It replaces the conditional chain of
[r3-k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md) by one self-contained
argument, and it respects the refutation of the unconditional bound.

**Status: proved-conditional.** The statement is true as written, with the window clause, and the
window clause cannot be dropped. Every real-number step is checked by the program
[h4-k7-clock-direct-windowed-eccentricity.chem.py](h4-k7-clock-direct-windowed-eccentricity.chem.py)
(`uv run chemlean` says "ok (21 theorems; resting 16 on assumptions)"; `--sorries` lists nothing:
there is no `sorry`). Three steps are hand proof: the time reversal of a solution from the
position-only Newton forces (section 2); the reading of the two named sources (section 3); and the
association of the anchor theorem with each side of a window (sections 3 and 4).

**The one join.** The **anchor theorem** (the forward hit test at an anchor, join A, section 3):
at a time `t0` whose forward window `[t0, t0 + W(t0)]` lies in the safe prefix, with hypothesis (1)
of note 89 in the size-of-`w` form at `D = R/(2a)`, the inner energy negative and the pair gap at
least one on the window, one has `a(1-e) >= 1 - theta` at `t0`. It is NOT proved here; it is used as
a black box, exactly as the task allows ("apply the anchor theorem in either direction"). Its home is
the sibling component of the direct family (the hit-test/Sundman-clock step); sources:
[r2-g6a-hit-test-contrapositive](r2-g6a-hit-test-contrapositive.md) sections 1, 4, **read**, and
note 89 sections 2 to 4, **read**. Nothing else is imported.

## 0. What is new against the r3 leaf

* The time reversal (section 2) is proved from **Newton's law**, not read from the equations of note
  95. The equations are derived from Newton's law in the units of the anchor.
* The anchor theorem is applied in **either direction** by one argument: the forward window is the
  anchor theorem's hypothesis at `t`, and the past window is the same hypothesis at `t` of the
  **reversed** solution (section 3). No separate "reversed window" lemma is needed.
* The coverage and its **exact complement** are stated (section 6): every `t` has a window once
  `T >= 39.8`, or `T >= 20` once `C p^2 <= 13/200`; the no-window set is `{ t : T - W(t) < t < W(t) }`,
  the interval `(T - W, W)` for `W` fixed, empty iff `T >= 2W`. **No claim is made at a time with no
  window** (section 7).

## 1. Setting and statement

Masses `m1, m2, m3 > 0`. Put `M = m1 + m2`, `mu_i = m_i/M` (so `mu1 + mu2 = 1`), `gamma = m3/M > 0`,
`c = max(mu1, mu2) > 0`. Units: length is the initial osculating inner semimajor axis, time is
`sqrt(a_0^3/(G M))`, so `G M = 1`. Write `q = x1 - x2`, `u = q'`, `r = |q|`,
`Y = x3 - (mu1 x1 + mu2 x2)`, `V = Y'`, `R = |Y|`, `w = Y·V/R`, and

    s = q x u,      b = u x s - q/r,      e = |b|,      eps = |u|^2/2 - 1/r,
    w = -eps,       a = 1/(2w),           rho = 2/r - |u|^2 = 1/a.

`e` is the osculating eccentricity (`|b|`, since the inner parameter is one), `a > 0` the osculating
axis. `gamma`, `c` are the mass constants of note 89. `theta = 2512 gamma a^4/R^3` and
`W(t) = 7 a(t)^(3/2)` (time units of the anchor; r2-g6a-units-dictionary shows `7` axis units are
`7 a^(3/2)` of them — **read**).

Fix the h12 data at `t = 0`: `0 < p < p0`. We use only two consequences at every time of the prefix
(h12 (ii)):

    (P1)  a <= 1 + 4 C p^2,          (P2)  2 p R >= c1 > 0,

with constants `C, C1, c1` of the masses, and the smallness `p <= 1`, `C p^2 <= 1/4`, `C0 p^3 <= 1/3`,
`C0 = 321536 gamma/c1^3`.

> **Lemma (eccentricity form with the window condition).** Let `[0,T]` be a safe prefix (a classical
> solution with all gaps positive). Let `t` be in `[0,T]` with
>
>     [t, t + W(t)] inside [0,T]      or      [t - W(t), t] inside [0,T],
>
> and let hypothesis (1) of note 89 hold at the anchor in the size-of-`w` form (section 4). Then at
> `t`
>
>     a(1-e) >= 1 - theta,     a >= 1 - theta >= 2/3,     theta <= C0 p^3,     and
>     e <= (3/2)(4 C p^2 + theta) <= (3/2)(4 C + C0) p^2.

*(The anchor is `t` itself in the forward case; in the past case it is `t` of the reversed solution,
section 3.)*

## 2. The equations, and the time reversal, direct from Newton

### 2.1 Newton's law in these units

With `G M = 1` the masses in the equations are the fractions `mu_i`. Newton's law gives

    x1'' = mu2 (x2 - x1)/|x2 - x1|^3 + gamma (x3 - x1)/|x3 - x1|^3,   and cyclically.

Write `f(X) = X/|X|^3` and `F(z) = f(x3 - z) = (Y - z)/|Y - z|^3`, using
`x3 - x_i = (x3 - xc) - (x_i - xc) = Y - x_i` with `xc = mu1 x1 + mu2 x2`. Since
`x1 = mu2 q`, `x2 = -mu1 q` (from `x1 - x2 = q` and `mu1 x1 + mu2 x2 = 0`), subtracting the two pair
equations cancels the mutual terms, and the pair centre equation cancels them too:

    q'' = -q/r^3 + T,      T = gamma (F(x1) - F(x2)),                          (2.1)
    Y'' = -(1 + gamma) (mu1 F(x1) + mu2 F(x2)).                                (2.2)

Also `|x_i| = mu_j r <= c r`. Both right-hand sides depend on **positions only**: `T` and the
bracket in (2.2) are functions of `(x1, x2, x3)`. This is the whole of what the reversal needs.

### 2.2 The reversal (hand proof)

*Claim.* Let `(q, Y)` be a `C^2` solution of (2.1), (2.2) on `[t - W, t]`, and put
`q~(tau) = q(t - tau)`, `Y~(tau) = Y(t - tau)` for `tau` in `[0, W]`. Then `(q~, Y~)` is a `C^2`
solution on `[0, W]`, with data at `tau = 0`: `(q(t), -u(t), Y(t), -V(t))`.

*Proof.* By the chain rule, `q~'(tau) = -q'(t - tau)` and `q~''(tau) = q''(t - tau)
= F1(q(t - tau), Y(t - tau)) = F1(q~(tau), Y~(tau))`, where `F1` is the right side of (2.1)
(positions only). The same for `Y~`. The reversed curve is a `C^2` solution. QED

No uniqueness theorem is used. The anchor theorem is a statement about **every** solution that
exists on the forward window with the stated data, so it applies to `q~` directly. In particular the
reversed solution is not required to satisfy the h12 data at `tau = 0` (those are at the original
time `0`); the anchor theorem asks only for the data at its anchor and for the window.

### 2.3 The inner and outer scalars under reversal

Reversal sends `(q, u, Y, V) -> (q, -u, Y, -V)`. Then, checked in coordinates in the program:

* `s = q x u` flips sign (`the_angular_momentum_is_kept_in_length_under_reversal`); so `|s|` is kept;
* `b = u x s - q/r` is **kept**, because `(-u) x (-s) = u x s`
  (`cross_product_of_double_negation`); so `e = |b|` is kept;
* `|u|^2` is kept (`the_speed_squared_is_kept_under_reversal`), so `eps`, `w = -eps`, `a = 1/(2w)`
  and `rho = 1/a` are kept;
* `r`, `R`, the three gaps, `gamma`, `c` are kept;
* `w = Y·V/R` flips sign (`the_radial_velocity_flips_sign_under_reversal`).

Hence the window length `W = 7 a^(3/2)`, the axis units, `R`, `D = R/(2a)`, `lambda`, and `theta`
are the same for the reversed solution; only `w` changes sign. This is all the reversal is used for.

## 3. The anchor theorem, and applying it in either direction (join A)

**The anchor theorem (join A, not proved here).** Let `t0` be a time of the safe prefix. Suppose

(A1) hypothesis (1) of note 89 holds at `t0` in the size-of-`w` form (section 4), with `D = R(t0)/(2a(t0))`
and `lambda = 2 gamma/D^3 <= 1/1000`;

(A2) the inner energy at `t0` is negative, `eps(t0) < 0`;

(A3) the pair gap is at least one on the forward window `[t0, t0 + W(t0)]`, `W = 7 a(t0)^(3/2)`.

Then `a(t0)(1 - e(t0)) >= 1 - theta(t0)` at `t0`, with `theta = 2512 gamma a^4/R^3`.

Source of the form: [r2-g6a-hit-test-contrapositive](r2-g6a-hit-test-contrapositive.md) section 1
(statement `(3*)`) and section 4 (physical form), **read**; its proof is not audited here. The
statement `(3*)` is the contrapositive of note 89's hit test `(3)`, whose clock argument (sections 2
to 4 of [note 89](../notes/89-b-binary-clock.md), **read**) is the sibling Sundman-clock component.
`(A2)` is h12 (ii): `eps <= -1/2 + C p^2 <= -1/4 < 0`. `(A3)` is the safe prefix.

**Forward case.** Let `[t, t + W(t)]` lie in `[0,T]`. At `t`, `(A1)` holds by the size-of-`w` form
(section 4), `(A2)` by (P1) with `C p^2 <= 1/4`, and `(A3)` because the prefix is safe. The anchor
theorem gives `a(1-e) >= 1 - theta` at `t`.

**Past case.** Let `[t - W(t), t]` lie in `[0,T]`. Run the reversed solution `(q~, Y~)` of section
2. Its forward window `[0, W]` is the past window of `t` reversed, so it lies in the (safe) prefix
and is safe; `(A3)` holds. Its `w`-datum at `tau = 0` is `-w(t)`, so `(A1)` for it is the
size-of-`w` form read at `-w(t)` (section 4). Its inner energy is `eps(t) < 0`, so `(A2)` holds. The
anchor theorem gives `a(1-e) >= 1 - theta` for the reversed solution at `tau = 0`; by section 2.3
each of `a, e, theta` equals that of the original at `t`. So the same conclusion holds at `t`.

Either side of a window is covered, with no extra hypothesis.

## 4. Hypothesis (1) in the two-sided size-of-`w` form

Hypothesis (1) of note 89, in axis units, is

    R0 + 7 min(0, w0) - 2.04 c > D + 49 (1 + gamma)/(2 D^2),      lambda = 2 gamma/D^3 <= .001.

For the reversed solution the anchor datum is `-w0`, so we need the same inequality with `min(0, -w0)`.

**The `min(0, w0)` form is not enough.** Exact witness (the program
`the_min_form_does_not_cover_the_reversed_side`, the numbers of r2-g6a-window-geometry, **read**):
`gamma = 1, c = 1/2, D = 20, R0 = 22, w0 = 1`. Then `(1)` reads `22 - 1.02 = 20.98 > 20.1225`,
true, and the reversed `(1)` reads `22 - 7 - 1.02 = 13.98`, not `> 20.1225`.

**The size-of-`w` form covers both.** If `R0 - 7 aw - 2.04 c > D + G` with `aw >= w0` and
`aw >= -w0` (for instance `aw = |w0|`), then both `R0 + 7 min(0, w0) - 2.04 c > D + G` and
`R0 + 7 min(0, -w0) - 2.04 c > D + G`, since `7 min(0, +-w0) >= -7 aw`
(`the_size_of_w_form_gives_both_directions`, checked). The sibling hypothesis-check supplies this
form: `|w'| <= (3/2) V0` and `R' >= 21 V0 + 5 + 196(1+gamma)`, giving `R' - 7|w'| - 2.04 c - D - G > 0`.
So a single inequality — the task's "`-7|w|` form" — holds for the anchor datum **and** its negative,
and no case on the sign of `w0` is left open.

## 5. The arithmetic

Throughout `theta = 2512 gamma a^4/R^3`, `C0 = 321536 gamma/c1^3`. All steps are checked in the
program (exact rationals).

* **Axis at least the periapsis.** `e = |b| >= 0` gives `a >= a(1 - e) >= 1 - theta`
  (`the_axis_is_at_least_the_periapsis`).
* **`theta` is cubic in `p`.** `th R^3 = 2512 gamma a^4`, `a <= 2` (from (P1) and `C p^2 <= 1/4`)
  give `a^4 <= 16`; `2 p R >= c1` gives `R^3 >= c1^3/(8 p^3)`. Hence
  `th c1^3 <= 321536 gamma p^3`, i.e. `theta <= C0 p^3` (`the_periapsis_defect_is_cubic_in_p`).
  With `C0 p^3 <= 1/3`: `a >= 1 - theta >= 2/3` (`the_axis_is_at_least_two_thirds`).
* **The eccentricity bound.** `a(1-e) >= 1 - theta` is `a e <= a - 1 + theta`. With `a - 1 <= 4 C p^2`
  from (P1), `a >= 2/3` and `e >= 0`: `(2/3) e <= a e <= 4 C p^2 + theta`, so
  `e <= (3/2)(4 C p^2 + theta)` (`the_eccentricity_bound_from_the_periapsis`).
* **The quadratic form.** `p <= 1` gives `theta <= C0 p^3 <= C0 p^2`, so
  `e <= (3/2)(4 C p^2 + theta) <= (3/2)(4 C + C0) p^2`
  (`e_at_most_three_halves_of_four_x_plus_theta_with_the_theta_cubic`).

The final assembly (`the_eccentricity_form_from_the_anchor_theorem`) chains these from the anchor
conclusion `a(1-e) >= 1 - theta` and the h12 data, and reports exactly the lemma's conclusions. No
drift analysis of `e` is used.

## 6. Coverage: which times have a window

`W(t) = 7 a(t)^(3/2)`. A time `t` has a **forward** window iff `t + W(t) <= T`, and a **past**
window iff `t - W(t) >= 0` (`a_forward_window_fits_when_t_is_early`,
`a_past_window_fits_when_t_is_late`). So the **no-window set** is

    { t in [0,T] : t + W(t) > T  and  t - W(t) < 0 } = { t : T - W(t) < t < W(t) },

the open interval `(T - W, W)` when `W` is fixed (`a_time_without_a_window_lies_strictly_between_T_minus_W_and_W`).
It is empty iff `T >= 2 W` (`every_time_has_a_window_once_T_is_twice_the_window`): if `T >= 2W` and
`t > T - W`, then `t > W`, so `[t - W, t]` fits.

**The two thresholds.**

* `a <= 2` gives `W^2 = 49 a^3 <= 392 < 396.01 = (199/10)^2`, so `W < 19.9` and `2W < 39.8`
  (`the_window_is_below_19_9`, `the_two_window_thresholds_are_39_8_and_20`). Hence **every `t` in
  `[0,T]` has a window if `T >= 39.8`**, so the lemma holds at every `t`.
* `C p^2 <= 13/200` gives `a <= 1 + 4·(13/200) = 126/100 = 1.26`, so `W^2 = 49 a^3 <= 49·(1.26)^3
  = 98.0184 < 100`, i.e. `W < 10` and `2W < 20`
  (`the_window_is_below_10_when_the_axis_is_at_most_1_26`). Hence **every `t` has a window if
  `T >= 20`** once `C p^2 <= 13/200`.
* Conversely, if `T < W` then no `t` has a window
  (`a_prefix_shorter_than_one_window_gives_no_time_a_window`).

The numbers `49·8 = 392 < 396.01` and `49·(126/100)^3 = 98.0184 < 100` are exact; no float is used.

## 7. The no-window region: no claim is made there

The region `(T - W(t), W(t))` of section 6 is **not** covered by the lemma. On it we assert
**nothing** about `e`. This is forced: the unconditional bound `e <= C_e p^2` at every time of a
short safe prefix is **false**, by
[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) (**read**). That leaf
exhibits a start with `a = 1`, `e = 1/2`, and a safe prefix `[0,4]` on which `e` stays near `1/2`;
here `W = 7 a^(3/2) = 7 > 4 = T`, so **no** time of the prefix has a window, and the lemma says
nothing. The counterexample is consistent with the lemma and is the reason the window clause is
present.

*Read carefully, and not relied on here.* The counterexample's own perturbation steps (its sections
4 and 5: the Gronwall bound and the outer-distance bootstrap) are **read but not independently
checked** in this leaf. Nothing in this leaf rests on them: section 7 only records that a claim in
the no-window region is not made, and the lemma's own proof (sections 2 to 6) never enters that
region. Whether the no-window region is in fact inhabited by h12 data is therefore left open here.

## 8. Sources, and whether they were read

* [note 89](../notes/89-b-binary-clock.md): **read** in full (all five sections). Condition (1),
  the definitions of `rho, lambda, c, w`, the trial radial bound, the drift step and the hit tests
  `(2), (3)` are note 89's. They are re-derived here except condition (1), a hypothesis, and the
  hit test itself, which is join A.
* [r3-k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md): **read** in full. This leaf
  is the direct version of it: the same statement, with the time reversal proved from Newton and the
  coverage stated outright.
* [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md): **read** in full.
  Its sections 4 and 5 are read, not checked (section 7).
* [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md): **read** in full. It proves the
  first-exit bootstrap S3 (all gaps `>= d` on a safe prefix, no `d` assumed) from Newton's law; S3
  is one input of the anchor theorem. Its J1 to J5 are the same Newton-to-equations derivation as
  section 2 here.
* [r2-g6a-hit-test-contrapositive](r2-g6a-hit-test-contrapositive.md): section 1 (statement `(3*)`)
  and section 4, **read**. Its proof is not audited.
* [r2-g6a-inner-floor-from-periapsis](r2-g6a-inner-floor-from-periapsis.md): **read**. The arithmetic
  of section 5 re-derives its section 1.
* H-README.md, H-ROUND2.md (the G6a section), H-ROUND3.md (the k7 section), and `LEAF_B.md`
  sections H, H6, H7: **read**.
* note 95: **quoted** (through the r3 and r2 leaves above); the equations are re-derived here from
  Newton, so nothing rests on note 95 directly.
* No outside paper was read, and nothing rests on one. No float run is used.

## 9. Checks

`uv run chemlean three_bodies/leaves/h4-k7-clock-direct-windowed-eccentricity.chem.py`:
`ok (21 theorems; resting 16 on assumptions)`. `uv run chemlean --sorries ...`: the same line; it
lists **no** `sorry`. The 16 "assumptions" are the `given` hypotheses of the scalar implications
(for example `a(1-e) >= 1 - th`, `th <= C0 p^3`, `2 p R >= c1`), which are discharged in the prose
proof.

The program checks: the reversal identities in coordinates; the two-sided `-7|w|` form and the exact
counterexample to the `min(0,w0)` form; the periapsis-to-eccentricity arithmetic; the cubic periapsis
defect; and the coverage with its exact no-window region and the thresholds `39.8` and `20`. It does
not and cannot check the calculus (the chain rule, the reversal, continuity), because chemlean has no
derivative and no integral; those are the hand proof of section 2.

## 10. What is open, and what a second reader must check

* **Join A** (the anchor theorem): the forward hit test at an anchor. It is a statement about the
  Sundman clock and the hit test of note 89, proved in the sibling component of the direct family.
  Its proof is not audited here. It is the only join, and it is named.
* The reversal (section 2) uses only the chain rule and the fact that the Newtonian forces depend on
  positions only. No source is used.
* A second agent must check (i) the reversal argument for the two- and three-body equations as
  written, and its use to move hypothesis (1) to the past window (section 3); (ii) that the coverage
  is exhaustive and its complement exact (section 6); (iii) that no claim leaks into the no-window
  region (section 7).

Under the strict rule of H-README, this leaf is **not closed**: it carries the one read-only join A.
Everything else is shown.
