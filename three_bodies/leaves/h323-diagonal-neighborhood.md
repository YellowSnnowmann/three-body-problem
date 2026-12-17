# h323. The central traverse stays in a fixed neighborhood (H32, closing step of H3)

Leaf of H32 in [LEAF_B.md](../../LEAF_B.md), kind reduction. It makes
precise the first and last paragraphs of [note 184](../notes/184-b-polar-band.md)
section 2, the "diagonal sequence" paragraph.

**Verdict: proved-conditional, with two corrections to the note.** Every
step from the stated inputs to the conclusion is shown, by hand here or
by [totum](h323-diagonal-neighborhood.totum.py). The inputs are the
joins J1 to J9 below, made by reading. No program checks them. The
sine step of section 6 is checked in totum (2026-12-17), given the bound
`3 < pi < 16/5`; that bound on the exact pi is the one named `sorry` left.

Corrections, in short (details in section 2):

1. The diagonal limit `d -> 0` is **not optional**. At a fixed `d`, the
   inner eccentricity is only `|u| <= 50 d + o(1)`, not `o(1)`. So
   `u -> 0` needs `d` small, chosen **after** the neighborhood and
   **before** `p`. The right form is an order of quantifiers
   (U, then d, then p), not a sequence.
2. The worry about "uniformity in d of the leading coefficients" does
   not arise in this step. Only one constant must not depend on `d`:
   the 50 in `|b| <= 50 d p^2` (leaf h311). The radius of the
   neighborhood must not depend on `d` either, but that is an input
   for H4 (section 7).

## Joins made by reading (no program checks these)

Notation: sections are the sections `theta = 0` of
[note 183](../notes/183-b-polar-torque.md) section 2. `Delta = 2 pi a0 p^3`
is the secular time between sections, `s = p^2 tau` as in
[h331](h331-spin-mismatch-vanishes.md). So one unit of `s` is
`1/(2 pi a0 p^5)` sections. `t = (I-1)/p^2`, `zeta = (E+1/2)/p^2`.
Fix the integer order `N = 7` of the normal form once and for all.

* **J1 (definitions).** The variables, frame `f, g, i`, `u1, u2, v, phi`,
  and the conserved `E, L, p` of notes 95, 183 sec 2 and 184. Read.
  Facts used from them: `A` lies in the plane orthogonal to `m`; `f` is
  the unit vector `(k - c m)/l`, `l = sqrt(1-c^2)`; `i, g` are orthonormal
  in the plane orthogonal to `k`: `g` is orthogonal to `m` and `f`
  (hence to `k`), and `i = (m - c k)/l` has length one (chem:
  `orthonormal_frame_pair`; orthogonality of `i` and `g` follows from
  `m . g = k . g = 0`). So `|b| = p^2 |(u1,u2)|`.
* **J2 (the traverse).** The hypothetical sequence of note 184 sec 1
  (see [h313](h313-traverse-extraction.md)): safe prefixes with `p -> 0`,
  `zeta -> 0`, and for each fixed small `d` a stretch of the prefix on
  which `-rho B/p^2` runs from `6d` down to `d` and stays in `[d, 6d]`.
  The **wide traverse** is the finite list of sections `0..M` in that
  stretch. Read in note 184 sec 1; extraction is h313.
* **J3 (drift of t).** `|t_{n+1} - t_n| <= C1(d) p^7` for consecutive
  sections. Source: note 184 sec 1 last paragraph, "changes come from
  the remainder", with the order `N = 7`. Hand join. Note 183 (1) says
  the same.
* **J4 (t against the binding).** `|t + rho B/p^2 - zeta| <= C2(d) p^2`
  at every section (note 184 sec 1, "t = ... + O_d(p^2)"), and
  `-rho B/p^2` varies by at most `C4(d) p^4` over one revolution (energy
  conservation and the O(p^6) size of Psi's oscillation). The second
  part is my reading of the same line of note 183. Hand join.
* **J5 (small eccentricity, leaf h311).** If `|E+1/2| <= d p^2`,
  `d p^2 <= -rho B <= 6 d p^2`, `p^4 <= d/C_h`, `p < p1_h` and the
  seven-unit window holds, then `|b| <= 50 d p^2` with `C_h, p1_h, 50`
  **independent of d**. Proved there, conditional on its own joins.
  The normal-form `u` differs from the physical one by at most
  `C_u(d) p^4` (change of variables O(p^6) in the inner variables,
  note 183 sec 1). Hand join.
* **J6 (rate law for phi).** `D0 phi = C - sigma p + O(p^3)` with
  `C - sigma p = p^2 v`: that is, the circle distance
  `|phi_{n+1} - phi_n| <= Delta (p^2 |v_n| + c3 p^3)` (note 183 (2),
  h331 J1). Hand join.
* **J7 (band relation).** `1/|h|^2 = (p^2/K)(1 + O(p))` and
  `B = K^2 (|A|^2 - 1)/(2|h|^2)` (note 95 sec 2, as in h313 J4). So
  `-rho B/p^2 = (rho K/2)(1-|A|^2)(1 + O(p))`. Read in h313.
* **J8 (the three conclusions, uniform form).** For every `d` in
  `(0, d0]`, `delta > 0`: there is `p1_I(d, delta) > 0` such that for
  every `p < p1_I`, every wide traverse at `(d, p)` with `|zeta| < d/16`,
  and every section `n` whose block `[n - m, n + m]` lies inside the wide
  traverse, with `m = ceil(K1(d) p^-5)`:

      |c_n| <= delta,    sin(alpha_n) <= delta,    |v_n| <= delta,

  where `alpha` is the angle between `k` and the line of `A`. This is
  H321 (alignment, [h321](h321-secular-alignment-algebra.md)), H322
  (`c = O(p)`) and H331 (`v -> 0`). **Uniformity** over traverses and
  sections is part of J8. In the notes it comes from taking the tested
  circuit arbitrarily; a contradiction sequence over `(p_j, traverse_j,
  n_j)` with compact limit data. Not rechecked here.
* **J9 (window budget).** The windows used to prove J8 (a fixed
  secular length `T0` for alignment; `1/|c|` when `|c|/p` diverges;
  `s`-length `lambda` for H331 nested on the alignment window) together
  need at most `K1(d) p^-5` sections on one side, with `K1(d) >= 1`.
  Count: `T0/(2 pi a0 p^3)`, `1/(|c| 2 pi a0 p^3) <= p^-4/(2 pi a0)`,
  `lambda/(2 pi a0 p^5)` plus `T0/(2 pi a0 p^3)` for the nesting. All are
  at most a constant times `p^-5`. Hand join; the windows themselves are
  in notes 100, 184 and h331.
* **J10 (the sine step).** Every `phi` is `k pi + e` or `k pi - e`, with
  `e = dist(phi, pi Z)` in `[0, pi/2]` and `k pi` the nearest multiple
  of `pi`, and `k` is `2j` or `2j + 1` for a whole `j`. So the four forms
  of `the_size_of_the_sine_near_a_multiple_of_pi` are every `phi`.

Sources. Notes 95, 183, 184, 185 (sec 5 only for the shape of the
argument) and the leaves h311, h313, h321, h331 of this repository: all
**read**. Note 89 eq (3) is behind h311 and is **quoted** there; nothing
here rests on it directly. No outside paper. No float run.

## 1. Statement

Let `U(r)` be the set of section points with

    |u1| < r,  |u2| < r,  |v| < r,  dist(phi, pi Z) < r,        0 < r <= 1,

with `phi` taken mod `2 pi`. It is the union of `U0(r)` (near `phi = 0`)
and `Upi(r)` (near `phi = pi`), the two neighborhoods of point (1) of
note 184.

**Lemma (h323).** Fix the masses and `b0`, and the hypothetical sequence
of J2. For every `r` in `(0,1]` put `d_U = min(r/200, rho K/30, d0)`.
For every `d` in `(0, d_U]` there is `p*(d, r) > 0`, given as a minimum
of finitely many explicit positive numbers (section 5), such that for
every wide traverse with `p < p*` and `|zeta| < d/16`:

1. the central portion `{n : n1 < n < n2}` (section 3) is nonempty and
   has at least `3d/(C1 p^7) - 1` sections;
2. both buffers (before it and after it) have at least `0.7 d/(C1 p^7)`
   sections, which is more than twice the number of sections of every
   window of J9;
3. every central section lies in `U(r)`;
4. all central sections lie in the same one of `U0(r)`, `Upi(r)`.

This is exactly "the whole traverse of t from 2d to 5d stays in U" with
the sign constant. The quantifier order is U (that is `r`), then `d`,
then `p`.

## 2. What was wrong or unclear in note 184

* **Only `d -> 0` gives `u -> 0` and `|A| -> 1`.** The note says "we have
  `b/p^2 -> 0` and `|A| -> 1`" for the diagonal sequence. At fixed `d`,
  J5 gives `|b|/p^2 <= 50 d`, and J7 gives `1 - |A|^2 ~ 2t/(rho K)` with
  `t` between `2d` and `5d`. Neither tends to its limit as `p -> 0`. So
  point (1), `u1 = u2 = 0`, is reached only as `d -> 0`. A neighborhood
  `U` of fixed size is entered once `d <= r/200`. This is what the
  diagonal choice is for, and it is a statement about the order of
  choices, not a need for a joint sequence.
* **`|A| -> 1` is not needed.** The alignment argument is homogeneous
  in `A` (note 184 sec 2, the displayed residual). It needs `A != 0`,
  and J7 gives `|A|^2 >= 1/2` for `d <= rho K/30` (section 4).
  The note's `12 d < rho K` alone does not give a margin once the slack
  in `t` (section 3) is counted; `rho K/30` does.
* **Uniformity in d of leading coefficients is not used.** After `d` is
  fixed, `C1, C2, C4, C_u, c3, K1` and the constants inside J8 may
  depend on `d` freely, because `p` and the alignment accuracy are
  chosen after `d`. For example H331 gives
  `v^2 <= 8 M eps + 2 M c1 lambda p` with `M, c1` depending on `d`. Take
  `eps` small compared with `1/M(d)`; H321 allows that, since `eps` is
  an output of `p -> 0` at that `d`. The only constant that must not
  depend on `d` is the 50 of J5, and the radius `r` (section 7).
* **"c -> 0" is used only to define the frame.** The membership in `U`
  needs `sin(alpha)` and `v`; `c` enters only through `l <= 1`, and
  `l >= 1/2` to keep `f` defined.
* **The buffer must be counted.** "Longer than any polynomial window"
  is true, but only if the order `N` of the normal form is at least 7:
  the longest window has `~p^-5` sections and each section moves `t` by
  `p^N`. Then `p^-N` against `p^-5` leaves `p^-2`. With `N = 6` it
  would be only `p^-1`, still enough; `N = 5` would fail.

## 3. The central portion and the buffers

Let `g = C1 p^7`. Take `p` so small that `|zeta| < d/16`,
`C2 p^2 < d/16`, `C4 p^4 < d/16`, and `g <= d/10` (section 5).

**Band of t.** At every section, `-rho B/p^2` lies in `[d, 6d]` (J2),
so by J4, `t` lies within `|zeta| + C2 p^2 < d/8` of it:

    7d/8 < t_n < 6d + d/8.                                         (3.1)

The first section lies within `C4 p^4` of the binding `6d` (the stretch
starts when the binding is exactly `6d`, and the first section is
within one revolution), so `t_0 > 6d - 3d/16 > 5.8 d`. Likewise
`t_M < d + 3d/16 < 1.2 d`.

**Definition.** `n2 =` the first `n` with `t_n <= 2d`. It exists because
`t_M < 1.2 d`, and `n2 >= 1` since `t_0 > 5.8 d`. `n1 =` the largest
`n < n2` with `t_n >= 5d`. It exists since `t_0 > 5d`. The **central
portion** is `n1 < n < n2`. For its sections `2d < t_n < 5d` (by the
choice of `n2` and by maximality of `n1`).

**Length of the central portion.** Since `t_{n1} >= 5d` and
`t_{n2} <= 2d`, each step moves `t` by at most `g`, so
`(n2 - n1) g >= 3d`. Hence `n2 - n1 >= 3d/g`. This is the chem step
`step_count_from_total_change`.

**Left buffer.** By maximality `t_{n1+1} < 5d`, so `t_{n1} < 5d + g`.
Thus `(n1 - 0) g >= t_0 - t_{n1} > 0.8d - g`, and with `g <= d/10`,
`n1 >= 0.7 d/g`.

**Right buffer.** By minimality `t_{n2-1} > 2d`, so `t_{n2} > 2d - g`.
Thus `(M - n2) g >= t_{n2} - t_M > 0.8 d - g`, and `M - n2 >= 0.7 d/g`.

**Window budget.** One side of a window has at most `m = ceil(K1 p^-5) <=
2 K1 p^-5` sections (J9). The chem step
`buffer_has_more_sections_than_any_window` (with `K = 2 K1`, `C = C1`,
`D = d/2`) shows `D/(C1 p^7) >= 2 (2 K1)/p^5` whenever
`4 K1 C1 p^2 <= d/2`. So the requirement R5 of section 5,
`10 K1 C1 p^2 <= d`, implies that (as `10 >= 8`), so each buffer holds
at least `D/g >= 2m` sections. It also gives
`g = C1 p^7 <= d p^5/(10 K1) <= d/10` (using `K1 >= 1`, `p < 1`).
(With the constant 8 one only gets `g <= d/8`, not the `d/10` used
above; this was corrected in review.)

**Windows exist.** For `n1 < n < n2` we get `n - m >= n1 - ... >= 0`,
since `n > n1 >= 0.7d/g >= m`, and `n + m <= M`, since
`M - n2 >= 0.7d/g >= m` and `n < n2`. So the full block `[n-m, n+m]`
lies in the wide traverse, as J8 requires. This is point (b) of the
task. It also shows why the endpoints need no discarding in the central
portion itself: the buffers are outside it, and are the only place a
window sticks out.

This proves points 1 and 2 of the lemma.

## 4. Membership in U (point 3)

Take a central section `n` and `delta = r/2`, `p < p1_I(d, r/2)`.

**v.** J8 gives `|v_n| <= r/2 < r`.

**phi.** Write `A = X f + Y1 g`. As `A` is orthogonal to `m` (J1),
`|A|^2 = X^2 + Y1^2` and `cos(phi) = X/|A|`. Since `k = c m + l f`,

    cos(alpha) = (k . A)/|A| = l X/|A| = l cos(phi).

So `cos^2(alpha) = l^2 cos^2(phi) <= cos^2(phi)`, hence
`sin^2(phi) <= sin^2(alpha)` (chem
`sine_of_alignment_angle_bounds_sine_of_phi`, with `x = y l`). By J8,
`|sin(phi)| <= r/2`. Put `e = dist(phi, pi Z)` in `[0, pi/2]`. Then
`sin(e) >= 2e/pi` (section 6), so `e <= (pi/2)(r/2) = pi r/4 < r`
(since `pi/4 < 1`; chem `sine_to_angle` with `s = r/2`: the hypothesis
`pi s < 2r` reads `pi r/2 < 2r`, true as `pi < 4`).

**u.** By J1, `|u|^2 = u1^2 + u2^2 = |b|^2/p^4` (chem
`norm_of_u_is_norm_of_b_over_p_squared`). By J5 (its hypotheses hold
at every central section: `|zeta| < d/16`; the binding lies in
`[d, 6d]`; `p^4 <= d/C_h` is R1; the seven-unit window of h311 is a few inner time units, far shorter than
one section (one outer revolution, `O(p^-3)` time), so it lies in the
traverse),

    |u| <= 50 d + C_u p^4 <= r/4 + r/4 < r

when `d <= r/200` and `C_u p^4 <= r/4` (R4; chem
`u_is_inside_the_neighborhood_when_d_is_chosen_after_the_radius`).
Each of `|u1|, |u2|` is at most `|u|`.

**The band of A.** For J8's compact data we need `|A|^2` bounded away
from zero. At each section `-rho B/p^2 <= 6d`, so by J7,
`1 - |A|^2 <= (12 d/(rho K))(1 + C_A p) <= 0.41` for `d <= rho K/30`
and `C_A p <= 1/100`. Hence `|A|^2 >= 0.59 > 1/2`. Also `|A| < 1`
since `B < 0`.

Point 3 is shown.

## 5. The finite list of errors and the choice of p

Choose in this order.

1. `r` (from the neighborhood needed by H4).
2. `d <= d_U = min(r/200, rho K/30, d0)`.
3. From `d`: the constants `C1, C2, C4, C_u, c3, K1, C_A, C_h` and the
   thresholds `p1_h` (J5) and `p1_I(d, r/2)` (J8). All finite, positive,
   depending on `d`, except `C_h` and `p1_h`, which do not depend on `d`.
4. `p* = min` of the following. A minimum of finitely many positive
   numbers is positive (chem `order_of_choices_is_consistent`).

| Error term | What it controls | Required |
| --- | --- | --- |
| R0 | `p < 1`, `p < p1_h`, `p < p1_I(d, r/2)` | smallness of the inputs |
| R1 | `p^4` in J5 | `C_h p^4 <= d` |
| R2 | `t` against the binding (J4) | `C2 p^2 < d/16` |
| R3 | binding varies per revolution (J4) | `C4 p^4 < d/16` |
| R4 | normal form against physical `u` (J5) | `C_u p^4 <= r/4` |
| R5 | per-section drift against the windows (J3, J9) | `10 K1 C1 p^2 <= d` |
| R6 | step of `phi` below the gap (section 6) | `2 pi a0 (1 + c3) p^3 <= 1` |
| R7 | band of `A` (J7) | `C_A p <= 1/100` |
| Seq | the sequence itself | `|zeta| < d/16` |

The last row is not a power of `p`: it is the condition `zeta_n -> 0`
of J2, taken at the term used. All power errors are `C(d) p^r` with
`r >= 1`, and each is either below `d` (R1 to R3, R5) or below a fixed
fraction of `r` (R4). Any such condition can be written `C(d) p^r < d'`
with `d'` a positive number fixed at step 2. None of them depends on a
crossing length or on the orbit.

R5 comes from the buffer count of section 3.

## 6. The sign is constant (point 4), and the elementary facts

**Step of phi.** For central `n` and `n+1`, J6 and `|v_n| <= 1/2` give

    |phi_{n+1} - phi_n| <= 2 pi a0 p^3 (p^2/2 + c3 p^3) <= 1

under R6 (chem `phi_step_is_below_the_gap`). Here "circle distance"
is meant, and no a priori bound on `v` is used: J8 gives `|v| <= r/2`
directly at both sections, so the increment is read in `(-pi, pi]`
without ambiguity (this is the point treated in h331 sec 3).

**Gap.** Take lifts with `phi_n = j pi + e1`, `phi_{n+1} = j' pi + e2`,
`|e1|, |e2| < r`, `k = j' - j`. Then `|phi_{n+1} - phi_n| >= |k| pi - 2r`.
Since the step is at most `1 < pi - 2r` (for `r <= 1`), `|k| pi < pi`
(chem `two_neighborhoods_are_a_gap_apart`). The integer `k` has
`|k| < 1`, so `k = 0`. Thus `j'` and `j` are equal, and so are their
parities: the section `n+1` is in the same one of `U0(r)`, `Upi(r)` as
`n`. By induction over the central portion all of its sections lie in
the same one. This is point (a) of the task. No continuity of a flow is
needed, only that the steps are shorter than the gap.

**Sine.** For `e` in `[0, pi/2]`, `sin(e) >= 2e/pi`. Indeed `sin` is
concave there (`sin'' = -sin <= 0`), so it lies above the chord from
`(0,0)` to `(pi/2, 1)`. The totum file now shows it with the exact pi and
exact waves (`the_sine_lies_above_its_chord`): up to `e = 7/5` the Taylor
bound of the sine gives `sin e >= e - e^3/6 >= 2e/3 >= 2e/pi`; above, the
chord less the sine does not fall up to `pi/2`, as its rate `2/pi - cos u`
is not below zero (`cos u <= 1 - u^2/2 + u^3/6 <= 3/5`). It also shows
`pi |sin phi| >= 2 |phi - k pi|` for the four forms of J10. Both are given
`3 < pi < 16/5`: totum's exact pi has the values of its waves and no value
of its own, and with `5 pi` in its place the chord is false at `e = pi`.
That bound is the named `sorry` `the_exact_pi_is_between_3_and_16_5`.

This proves point 4. The lemma is shown.

## 7. What H4 must supply, and the diagonal sequence

* **The radius.** The lemma needs `r` fixed before `d`. H4 builds its
  graph in a neighborhood of radius `r(d)` (note 184 sec 3). Note 184
  says the radius and weights "may be chosen uniformly as d decreases".
  That uniformity is **exactly** what makes the order U, d, p work.
  If only `r(d) >= 200 d` held, the lemma would still apply
  with `r = r(d)` at that `d`, because `d_U = r/200`. A radius that
  shrinks faster than `d` would make the lemma useless.
* **The smallness of p for H4.** H4 asks `p < p_H4(d)`. Since `d` is
  fixed first and `p` may be taken arbitrarily small along the
  sequence, `p < min(p*, p_H4(d))` is allowed. No circularity.
* **The diagonal sequence of the note, as a corollary.** Fix `r` and
  `d_U`. Put `d_j = d_U/j`. For each `j` choose `n(j) >= j`, increasing,
  with `p_{n(j)} < p*(d_j, r)` and `|zeta_{n(j)}| < d_j/16`; this is
  possible since `p_n -> 0`, `zeta_n -> 0`, and for each fixed `d_j`
  the traverse exists for all large `n` (note 184 sec 1). Then the
  wide traverse of `P_{n(j)}` at `d_j` has its central portion in
  one component of `U(r)`, and `p_{n(j)} -> 0`, `d_j -> 0`. This is
  the "further diagonal sequence" of the note, now with its choices
  listed.

The input for H4 is therefore: for fixed small `r` and every small `d`,
every sufficiently small `p`, the central traverse from `2d` to `5d` lies
in one of the two neighborhoods, with at least `3d/(C1 p^7) - 1`
sections.

## 8. What is not shown

* J3 to J6 and J8 to J9 are hand arguments in the notes and leaves
  cited. This leaf does not recheck them.
* The uniformity of J8 over all traverses and sections. If the notes'
  contradiction argument does not give a single `p1_I(d, delta)`, then
  (3) of the lemma fails to be uniform and a weaker, per-traverse form
  holds. I see no obstruction, but it is not proved here.
* J9: the windows of H322 are described in note 184 and in the chem file
  [h322](h322-limit-secular-equations.totum.py) (forward window of
  secular length `T + 1/(M p)`). This leaf has not rechecked that file
  against the count in J9; the count is read.
* `--sorries` on this leaf's chem file lists one sorry: the bound
  `3 < pi < 16/5` on the exact pi (2026-12-17; it was the sine chord).
  Run on `general_theorem.totum.py` was not done: this leaf does not
  touch it.
