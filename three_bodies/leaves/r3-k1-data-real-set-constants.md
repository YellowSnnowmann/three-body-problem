# Round 3, K1: d-free data constants on the real set K

Lemma `r3-k1-data-real-set-constants`, kind computation. Serves
`r2-g2-normal-form-domain-contains-arc`. Program:
[r3-k1-data-real-set-constants.totum.py](r3-k1-data-real-set-constants.totum.py). It runs; `--sorries`
lists three named sorries (the joins below).

**Status: proved-conditional.** Every step is shown, by hand or by exact rational arithmetic, given the
three joins J1 to J3. Nothing was weakened. No correction to the statement was needed, but two remarks
(section 5) fix what "d-free" means.

## Joins made by reading, and sources

* J1. **Definition of K and of the chart.** K, and the formulas `s = q x u`, `b = u x s - q/r`,
  `1/a = 2/r - |u|^2`, `tau = rho (K/|Y'| - |V'|^2/2)`, are taken from section 2 of
  [r2-g2-normal-form-domain-contains-arc.md](r2-g2-normal-form-domain-contains-arc.md). **Read.**
  Units are mu = 1 for the inner pair. I did not rederive the formulas from note 95 or h41.
* J2. **`|q| = r` and the sign facts.** `r = |q| > 0`, `rho > 0`, `K > 0` (K here is the mass constant, not the
  set). Read from the same section ("24 d <= rho K"). No program checks them.
* J3. **What the branch lemma needs.** That `r3-k1-data-relative-branch` asks only for `|y| >= r0`
  and `|q| <= Rq0` on the real centres, with `t* = r0/(20 Rq0)`. Checked against
  [r3-k1-data-relative-branch.md](r3-k1-data-relative-branch.md) (section 1 and section 3: `sigma = 1/24`,
  `t* = r0/(20 Rq0)`, hypotheses `|q_r| <= Rq0`, `|y| >= r0`, no upper bound on `|y|`). **Read** the .md
  (header and sections 1, 3); I did not re-prove that lemma. An earlier draft said no .md exists; it does.
* Sources. Kepler radius range `a(1-e) <= r <= a(1+e)`: textbook. **Not looked up.** Section 2 below
  does not use it as quoted: it proves it from J1 in four lines. Nothing else is cited.

## 1. Statement

Notation: K is the real set `{a in [7/10, 13/10], |b| <= 3/10, |c| <= 3/4, |Y'| >= 1/16,
tau in [d/4, 8d]}`, with `0 < d <= d0`, `rho > 0`, `K > 0`.

* (i) On K: `|q| <= Rq0 := 169/100 = 1.69`, `|Y'| >= r0 := 1/16`. So the real centres satisfy the
  hypotheses of `r3-k1-data-relative-branch`, with `r0`, `Rq0` pure numbers, and
  `t* = r0/(20 Rq0) = 5/2704`.
* (ii) On K: `|Y'| <= 4 rho K/d` and `|V'|^2/2 <= K/|Y'| <= 16 K`.
* (iii) None of (i), (ii) uses the outer-ellipse parameters `a1, b1`. Only the inner ellipse, through the
  definition of K, enters.

## 2. Proof of (i)

**Step 1, the bound `r <= a(1+e)` from the definitions.** Let `e = |b|`, `r = |q|`. Since `s = q x u`,
`s` is perpendicular to `q` and `u`. Then

* `|u x s| = |u||s|`, and `(u x s).q = s.(q x u) = |s|^2`.
* `|b|^2 = |u|^2|s|^2 - 2 |s|^2/r + 1 = 1 - |s|^2 (2/r - |u|^2) = 1 - |s|^2/a`.

Write `m := r^2|u|^2 - |s|^2 = (q.u)^2 >= 0` (Lagrange: `|q x u|^2 = |q|^2|u|^2 - (q.u)^2`). Then, with
`1/a = 2/r - |u|^2`:

    a^2 e^2 - (r - a)^2 = a^2 - a|s|^2 - r^2 + 2 a r - a^2 = 2 a r - r^2 - a|s|^2
                        = 2 a r - r^2 - a (r^2 |u|^2 - m) = a m + (2 a r - r^2 - a r^2 |u|^2).

and `a r^2 |u|^2 = a r^2 (2/r - 1/a) = 2 a r - r^2`, so the bracket is 0. Hence

    a^2 e^2 - (r - a)^2 = a m >= 0    (a > 0 on K).

So `|r - a| <= a e`, that is `a(1-e) <= r <= a(1+e)`. This is the Kepler range, proved here for the inner
ellipse from J1. The program checks the identity `a^2 e^2 - (r-a)^2 = a m` on a grid of rational points
(`the_kepler_range_identity`); the algebra above is the proof.

**Step 2, the numbers.** On K, `a <= 13/10` and `e <= 3/10`, and `a(1+e)` is increasing in both for
`a, e >= 0`, so `r <= (13/10)(13/10) = 169/100`. Likewise `r >= (7/10)(7/10) = 49/100 > 0`. Both are
exact (`the_largest_outer_radius_on_k_is_169_over_100`, `the_smallest_inner_radius_on_k_is_49_over_100`).
The value 169/100 is attained (apocentre with `a = 13/10`, `e = 3/10`), so `Rq0 = 1.69` is sharp for K.

**Step 3, `r0`.** `|Y'| >= 1/16` is a clause in the definition of K. Nothing to prove.

**Step 4, the branch lemma.** The branch program needs `|y| >= r0` and `|q| <= Rq0` at real centres and
takes `t* = r0/(20 Rq0)` (J3). Here `t* = (1/16)/(20 * 169/100) = 5/2704`. This is positive and has no `d`
in it (`the_branch_lemma_constants_are_pure_numbers`).

## 3. Proof of (ii)

`tau = rho (K/|Y'| - |V'|^2/2) >= d/4` on K. Since `|V'|^2/2 >= 0` and `rho > 0`:
`K/|Y'| >= K/|Y'| - |V'|^2/2 >= d/(4 rho)`, so `|Y'| <= 4 rho K/d`. Next, from the same line,
`|V'|^2/2 <= K/|Y'| - d/(4 rho) < K/|Y'|`, and `|Y'| >= 1/16` gives `K/|Y'| <= 16 K`. So
`|V'|^2/2 <= 16 K`. Edge cases (a point of K with `V' = 0` and `|Y'| = 4 rho K/d`, tau exactly `d/4`)
are checked in `the_outer_bounds_follow_from_tau_at_least_d_over_4`. The `|Y'|`-window
`[1/16, 4 rho K/d]` is non-empty when the family constraint `24 d <= rho K` holds: `1/16 <= 4 rho K/d`
needs `d <= 64 rho K`, and `d <= rho K/24` gives it. This is only the window for `|Y'|`. That the whole
five-variable set K is non-empty (some `(a,b,c)` with some `Y', V'` hitting `tau in [d/4, 8d]`) is not shown
here and nothing in (i) to (iii) uses it; Lemma A of r2-g2 supplies points of K (the arc, read, not checked here)
(window check: `k_is_not_empty_for_the_family_constraint`).

## 4. Proof of (iii)

Steps 1 to 4 use only `a`, `b` (inner), `|Y'| >= 1/16`, `tau`. The outer eccentricity enters K only
through the clause `tau in [d/4, 8d]`, which is used in (ii) as the single inequality `tau >= d/4`. No
bound `a1`, `b1` is introduced. So the J2 of the weights leaf (outer-ellipse range, "stated, not cited")
is not needed on K: `r0 = 1/16` replaces `(K/(2 b1))(1 - a1)`, and `Rq0 = 1.69` replaces `(3/2)(1 + c0)`.

## 5. Two remarks

1. **"d-free" is for (i) only.** The constants `r0`, `Rq0`, `t*` do not depend on `d`. The upper bound on
   `|Y'|` in (ii) does depend on `d` (it is `4 rho K/d`). That is a true fact of the arc (`tau ~ d` means
   near-parabolic), not a defect. The relative branch lemma does not use an upper bound on `|y|`
   (its program says so: the bound is a function of `u = t* Rq0/r0` only).
2. **K is a set of chart values, not of orbits.** That the exact arc lies in K, with margin, is Lemma A of
   the domain leaf, not this one. The old weights leaf used `|q| <= a(1+e)` for the outer-orbit-dependent
   set `K_in`. Here the same inequality is used only for the inner chart, and is proved (Step 1).
   Also the `Rq0 = 1.69` here is larger than the `3/2` of the arc set A (`r in [1/2, 3/2]`) because K is
   the box with margin; that is as intended.

## 6. What is not shown

The three sorries in the program: the vector algebra (`|q| = r`, the identity `|b|^2 = 1 - |s|^2/a`,
Lagrange) which section 2 does by hand; the meaning of the chart variables (J1); the signs `rho, K > 0` (J2).
Nothing else rests on reading.
