# b4-o-oscillatory-c3-hand-joins: the O1/O2 hand joins, relabelled and re-derived

Serves group **o-oscillatory** (nodes O1, O2, O3 of [LEAF_B.md](../../LEAF_B.md)).
Inventory residual covered: **o-oscillatory-r15** ("o1/o2 hand joins", `B-NONH-AUDIT.md`
section 9). Kind: **source** — a relabelling plus a re-derivation of the hand joins of the
two hand-only O leaves, and this pass a discharge of the one read join they rested on.
Program: [`b4-o-oscillatory-c3-hand-joins.chem.py`](b4-o-oscillatory-c3-hand-joins.chem.py).

Status: **proved-conditional.** Every substantive step is shown below. The former read joins
of both old leaves are discharged: note 37's force bound `|W| <= C/R^4`, note 41 section 1's
bounds (nearest gap `< a`; velocity bound `V0`; angular momentum `|h| < H`) and estimate
`-2/R^2 <= R'' <= -1/(2R^2)`, and the Beta integral are all **re-derived** in Part I and
sections 5-6. The only inputs not shown are the problem's own set-up (**D**: Jacobi coordinates,
the energy identity, the reduced masses, `L = n s + f h`, and the definition of a visit), one
elementary regularity fact (**N1**: a motion is a `C^1` solution where the floor holds), the
triangle inequality and compact-boundedness (**T**), and one use of the second-order Taylor
theorem with integral remainder (**Tay**). No `sorry`, no open reduction, no missing case; no
read of a source's *argument* remains. `strict_closed` is **false**: a second-agent sound check
has not been run.

## 0. The labelling correction (the mechanical fix)

The two leaves are cross-labelled: the **file names are inverted** relative to the node each
serves. Each file's own header is right; the `o1`/`o2` prefix is not.

| File | Its own header says it serves | The node whose content it carries | Correct prefix |
| --- | --- | --- | --- |
| `o1-rational-peak-obstruction.md` | O2 | **O2** (peaks, trichotomy, `Ret`) | should be `o2-...` |
| `o2-visit-peak-time-lower-bound.md` | O1 | **O1** (visit durations, non-Zeno) | should be `o1-...` |

That is, **o1 serves O2 and o2 serves O1**. `o1-rational-peak-obstruction.md` line 3 reads
"Serves node O2 of LEAF_B.md", and `o2-visit-peak-time-lower-bound.md` line 3 reads "Serves
node O1 of LEAF_B.md", so the inversion is only in the file names.

**Why the content lands where it does.** Node O1 asks that a chosen itinerary return
infinitely often with the *intervening times tending to infinity*; node O2 asks that a
*subsequence of the peaks diverge*. The visit-duration lower bound — the time on a visit is
at least `c1 M^(3/2) - C0` — makes long visits take long, so return times have no finite
accumulation point: that is O1's "intervening times tend to infinity". The peak/diameter
analysis — peaks diverge iff the diameter is unbounded, under a return hypothesis — decides
O2's "peaks diverge". So the peak-obstruction file is the O2 leaf and the visit-time file is
the O1 leaf.

**This file does not edit the old leaves.** It restates both, with the correct labels, in one
place. Below, **O1-leaf** means the content of `o2-visit-peak-time-lower-bound.md` and
**O2-leaf** means the content of `o1-rational-peak-obstruction.md`.

## 1. Sources and joins (read status)

Read in full this pass:

- `o1-rational-peak-obstruction.md` (**read completely**). Its joins J1-J3, its Claims 1, C,
  its Theorem A and Lemma B, are re-derived below.
- `o2-visit-peak-time-lower-bound.md` (**read completely**). Its hand joins 1-3 and its
  Theorem are re-derived below.
- [note 41](../../notes/41-b-matched-limits.md) sections 1-4 (**read**). Used: the Jacobi
  variables, the reduced masses `n, f`, the angular-momentum decomposition `L = n s + f h`, the
  definition of a visit, and the choice of a large section `S` (the smallness `H^2/S + C/S^2 <
  1/2`). Its section-1 **bounds** (nearest gap ` < a`; velocity bound `V0`; outer angular
  momentum `|h| < H`) and its *estimate* `-2/R^2 <= v' <= -1/(2R^2)` are **re-derived here**
  (sections 2.0 and 2.5), not quoted. Only its definitions and its choice of constants are
  inputs. (Note 41's two-complete-motions conclusion is not used here.)
- [note 37](../../notes/37-b-transit.md) section 2 (**read**). Used only to name the target:
  the bound `|W| <= C/R^4`, `C = 3 K ν a^2/(1-a/S)^4`. **Now re-derived in section 2.2-2.4**, so
  it is no longer an input; the constant here matches note 37's.
- [`b4-o-oscillatory-cycle-calculus.md`](b4-o-oscillatory-cycle-calculus.md) (**read**). Its
  derivation of H from the Jacobi identity is the model for section 2; its single read join
  J-force is discharged here.
- [LEAF_B.md](../../LEAF_B.md) rows O1, O2, O3 and "B to the encounter problems" (**read**).
- [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) section 9 (**read**): residual line `r9-r15`; and
  `ROUND2.md` (**read**) for the O-tree.

Joins no program checks, named once. The first is the problem's own vocabulary; the rest are
elementary, and none is a read of a source's *argument*:

- **D (definitional set-up).** The Jacobi coordinates `q, Y` and their velocities `u, V`; the
  energy identity `E = T - U` with `T = (n/2)|u|^2 + (f/2)|V|^2` and `U = sum_{i<j} G m_i m_j /
  r_ij`; the reduced masses `n = m1 m2/M12`, `f = m3 M12/M`; and the angular-momentum
  decomposition `L = n s + f h` (`s = q × u`, `h = Y × V`); and the definition of a **visit**
  (connected interval, fixed strictly nearest pair, `R > S`). These are note 41's set-up, used
  as the problem's vocabulary.
- **N1 (motion and its regularity).** A motion solves Newton's equations, so it is `C^2`, hence
  `C^1`, wherever the field is smooth (all gaps positive). The floor `d > 0` is a *hypothesis*
  (note 41) that keeps the field smooth. This is the O1-leaf's join J3; definitional.
- **T (elementary topology).** The triangle inequality in `R^3`, and that a continuous function
  on a compact interval is bounded and attains its maximum. This is the O2-leaf's join J1.
- **Tay (second-order Taylor with integral remainder).** A `C^3` vector field equals its
  first-order Taylor polynomial plus the integral remainder
  `R(h) = integral_0^1 (1-t) ∇²F(Y+th)[h,h] dt`. Elementary calculus; its *bound* is proved
  in section 2.3, not assumed.
- **J-beta** (`F(0) = pi/2` and the remainder `G(y) <= (2 sqrt2/3) y^(3/2)`): **complete hand
  proof in section 6**, not a join.
- **J-calc** (the change of variable `R = M x`, the improper integral at the peak):
  **complete proof in section 5**, not a join.

The program checks the exact skeleton of everything algebraic or trigonometric below; it prints
`ok (22 theorems; resting 15 on assumptions)` and `--sorries` lists nothing. See section 9.

## Part I. The source discharge: Newton's law to the visit estimate H

This is what the O1-leaf used as its hypothesis H, and what the cycle-calculus leaf and both old
leaves took from note 41 section 1 and note 37 section 2 as read inputs. It is re-derived in
full: note 41's section-1 bounds below (2.0), the force bound (2.1-2.4), then H (2.5).

### 2. The outer equation and the force bound

**2.0 Note 41's section-1 bounds, re-derived.** With `g_min` the least gap and all gaps `>= d`:
each term of `U = sum_{i<j} G m_i m_j / r_ij` is at most `G m_i m_j / g_min` (as `r_ij >=
g_min`), so `U <= P/g_min` with `P = sum_{i<j} G m_i m_j`; and `U = T - E >= -E` (since `T >= 0`,
`E < 0`). Hence (i) the nearest gap satisfies `g_min <= P/(-E) < a` (the choice of `a`). Also
(ii) `T = E + U < U <= P/d` (as `E < 0`). From (ii) and the energy split, `(n/2)|u|^2 <= T <= P/d` and `(f/2)|V|^2 <= T <= P/d`, so
(iii) `|u| < V0`, `|V| < V0` with `V0^2 = 2P/(d min(n,f))` (per pair). Finally `h = (L - n s)/f`,
so `|h| <= (|L| + n|s|)/f`; on a visit the designated pair is nearest so `r < a` and, with `|u|
< V0`, `|s| = |q × u| <= r|u| < a V0`; hence (iv) `|h| < (|L| + n a V0)/f = H`. All four are
elementary consequences of (D); none is note 41's argument, only its set-up.

**2.1 Newton in Jacobi variables.** Bodies with masses `m1, m2, m3`; the pair is `(1,2)`, the
third is `3`. In the centre frame, `q = x2 - x1`, `r = |q|`; `c = (m1 x1 + m2 x2)/M12`,
`M12 = m1 + m2`; `Y = x3 - c`, `R = |Y|`, `e = Y/R`, `M = m1 + m2 + m3`. Newton's law is
`x_i'' = sum_{j != i} G m_j (x_j - x_i)/|x_j - x_i|^3`. The pair-internal forces cancel in
`m1 x1'' + m2 x2''`, so

    c'' = -(G m3/M12)[ m1 (x1-x3)/|x1-x3|^3 + m2 (x2-x3)/|x2-x3|^3 ],
    x3'' =  G[ m1 (x1-x3)/|x1-x3|^3 + m2 (x2-x3)/|x2-x3|^3 ],

and `Y'' = x3'' - c'' = (G M/M12)[ m1 (x1-x3)/|x1-x3|^3 + m2 (x2-x3)/|x2-x3|^3 ]`. Now
`x1 - x3 = -(Y + α2 q)` with `α2 = m2/M12`, and `x2 - x3 = -(Y - α1 q)` with `α1 = m1/M12`.
With `F(y) = y/|y|^3`,

    Y'' = -(G M/M12)[ m1 F(Y + α2 q) + m2 F(Y - α1 q) ].                        (1)

**2.2 The expansion.** Taylor each `F` about `Y`: with `F` twice continuously differentiable on
the region `|y| >= S - a` (where `S - a > 0`, and `|Y + t α2 q| >= R - α2 r >= S - a`),

    F(Y + α2 q) = F(Y) + ∇F(Y)(α2 q) + R1,   F(Y - α1 q) = F(Y) - ∇F(Y)(α1 q) + R2,

with `Ri` the (Tay) remainder. Substituting into (1), the bracket is

    M12 F(Y) + (m1 α2 - m2 α1) ∇F(Y)(q) + m1 R1 + m2 R2.

The **linear term cancels**: `m1 α2 = m2 α1 = μ = m1 m2/M12` (the pair reduced mass; the
program's `the_weighted_linear_term_cancels`). Hence

    Y'' = -G M F(Y) + W,
    W = -(G M/M12)(m1 R1 + m2 R2),   and -G M F(Y) = -G M e/R^2.

So the leading term carries the **total mass** `M` (with `G M = 1` it is `-e/R^2`, note 41
(56)), and `W` is the pure **tidal** remainder. By (Tay),

    |R1| <= (1/2) sup_t |∇²F(Y + t α2 q)[α2 q, α2 q]| <= 3 α2^2 r^2/(R(1-a/S))^4,

using the bound below, `|α2 q| <= α2 a`, and `|Y + t α2 q| >= R - α2 r >= R - a >= R(1-a/S)`
(as `R >= S` and `r <= a`). The `R` stays in the denominator: a bound by the `R`-free
`(S-a)^4` would not give the `R^{-4}` of (3). The same for `R2`. So

    |W| <= (G M/M12)(m1·3 α2^2 + m2·3 α1^2) r^2/(R(1-a/S))^4 = 3 G M ν r^2/(R(1-a/S))^4,

where `m1 α2^2 + m2 α1^2 = μ` is the **reduced mass weight** (program
`the_correction_weight_is_the_reduced_mass`) and `ν = μ/M12 = m1 m2/M12^2`.

**2.3 The Hessian bound.** For `F(y) = y/|y|^3`, differentiating twice along a unit `w` gives

    ∇²F(y)[w,w] = |y|^{-4}[ (15c^3 - 9c) w + sqrt(1-c^2)(15c^2 - 3) u_perp ],   c = (y·w)/|y|,

with `u_perp` a unit vector perpendicular to `w`. Its squared norm is the polynomial

    |∇²F(y)[w,w]|^2 = |y|^{-8}[ (9c-15c^3)^2 + (1-c^2)(3-15c^2)^2 ] = |y|^{-8}(9 - 18c^2 + 45c^4)

(the overall sign is immaterial for the norm; program `the_hessian_norm_squared_identity`). On
`c^2 in [0,1]`, `9 - 18c^2 + 45c^4 <= 36` because `9 - 18u + 45u^2 - 36 = 9(5u+3)(u-1) <= 0`
for `0 <= u = c^2 <= 1` (program `the_hessian_norm_is_at_most_six`). Hence, for any vector `q`,

    |∇²F(y)[q,q]| <= 6 |q|^2 / |y|^4.                                            (2)

This is exactly note 37's "second derivatives of the inverse-square field have norms at most
`6/distance^4`", now proved. It is the only analytic estimate the expansion needs.

**2.4 The force bound.** From (2) and `|α_i q| <= α_i r <= α_i a`, `R >= S`, `r <= a`:

    |W| <= 3 G M ν r^2/(R(1-a/S))^4 <= 3 G M ν a^2/(1-a/S)^4 · R^{-4},

using `r <= a` and keeping `R` in the denominator: `R - α2 r >= R(1-a/S)` because
`α2 r <= r <= a <= a R/S` (as `R >= S`). With `C = 3 G M ν a^2/(1-a/S)^4`,

    |W| <= C/R^4.                                                                (3)

This is note 37 section 2's bound, re-derived; the constant matches.

**2.5 The visit estimate H.** Differentiate `R^2 = Y·Y`: `v = R' = e·Y'`, and

    R'' = (|Y'|^2 - v^2)/R + e·Y'' = |Y_perp'|^2/R + e·Y'',

the Jacobi identity. The tangential outer speed is `|Y_perp'| = |h|/R` with `h = Y × Y'`, so
`|Y_perp'|^2/R = h^2/R^3`, and `e·Y'' = -G M/R^2 + e·W`. With `G M = 1`:

    R'' = -1/R^2 + e·W + h^2/R^3.                                                (4)

On a visit `R >= S` and `|h| < H` (bound (iv) of section 2.0), so with (3)

    R'' <= -1/R^2 + C/R^4 + H^2/R^3 <= -1/R^2 + (C/S^2 + H^2/S)/R^2 < -1/(2 R^2),
    R'' >= -1/R^2 - C/R^4                         >= -1/R^2 - (C/S^2)/R^2 > -2/R^2,

using the smallness `H^2/S + C/S^2 < 1/2` (met by taking `S` large, since `H` and `C` are
fixed constants for `S > 2a`). Therefore, on every visit,

    -2/R^2 <= R'' <= -1/(2 R^2).                                                 (5)

This is hypothesis **H** of the O1-leaf, re-derived. The program checks the skeleton of (2)-(5):
`the_hessian_norm_is_at_most_six`, `the_smallness_gives_the_upper_visit_bound`,
`the_smallness_gives_the_lower_visit_bound`.

**Two consequences, used below.** First, `R'' < 0` on a visit, so `R'` is strictly decreasing
and `R` strictly concave; with `R = S` at both ends and `R > S` inside there is exactly **one**
maximum. Second, integrating (5) from the maximum gives, with `J(R)^2 = 1/R - 1/M`,

    J(R)^2 <= v(R)^2 <= 4 J(R)^2,    hence    v^2 <= 4/R.                        (6)

Both are elementary consequences of (5); the program separates (6) into
`the_estimate_gives_the_two_sided_speed_bound`. These discharge the O2-leaf's join J2 (a visit
is connected, fixed-pair, `R > S`, with one maximum) and the speed bound.

## Part II. The O2 leaf (rational-peak-obstruction), re-derived

### 3. Claim 1 (the distance sandwich) and Theorem A (the trichotomy)

Fix masses, `G`, energy `E < 0`, angular momentum `L`, and a floor `d > 0`; take a start whose
orbit has all three gaps `>= d` for all `t >= 0` (N1 makes it `C^1`). "Bounded" means bounded
**diameter** `D(t) = max` of the three gaps. Let `a > P/(-E)`, `P = G sum_{i<j} m_i m_j`; the
energy identity gives a nearest gap below `a` at every time. For a time `t` pick a nearest pair
with gap `r < a`; let `c` be its mass centre, `k` the third body, `R = |x_k - c|`.

**Claim 1.** `|D - R| <= r < a`. *Proof.* `c` is on the segment `x_i x_j`, so `|c-x_i| <= r`
and `|c-x_j| <= r`. By (T), `R - r <= |x_k-x_i| <= R + r`, and the same for `j`. Now
`D = max(r, |x_k-x_i|, |x_k-x_j|)`, so `D >= R - r` and `D <= max(r, R+r) = R + r`. QED.
Every statement holds for every nearest pair when two pairs tie. So `R` and `D` have the same
limsup, liminf and boundedness. The program: `the_diameter_sandwich` and its two halves.

**Theorem A.** Exactly one of the following holds, and it is not level-dependent: **(B)** `Lsup <
inf` (`D` bounded); **(E)** `Linf = inf` (`D -> inf`, finitely many visits at every level);
**(W)** `Linf < inf = Lsup`. *Proof.* `Linf <= Lsup` always. If `Lsup < inf`, (B) (bounded on
compacts by (T), so bounded). Else `Lsup = inf`, and either `Linf = inf` (E) or `Linf < inf`
(W). QED. The program checks only the **level-indexed skeleton** of this trichotomy — for a
fixed level `C`, exactly one of `Lsup <= C`, `Linf > C`, `Linf <= C < Lsup`
(`the_three_cases_are_exclusive`, `the_three_cases_cover`, `unbounded_means_the_third_case`).
That is not the inf-based statement above: the inf-based Theorem A is the hand proof just
given, and the program does not encode it.

"Returns to the section `S`" **is** level dependent: it reads `D <= S` at arbitrarily large
times. Call it `Ret(S)`. Then `Linf < S` gives `Ret(S)`, `Ret(S)` gives `Linf <= S`, and
`Ret(S1)` gives `Ret(S)` for all `S >= S1`.

### 4. Lemma B (visits and peaks) and the `Ret`-free repair

For `S > 0` let `U_S = {t >= 0 : D(t) > S}`, open. A **visit** at level `S` is a bounded
connected component of `U_S`; its closure is compact, `D = S` at a right end and at a left end
unless it starts at `0`. Let `M_k` be the max of `D` on the closure of visit `k`.

**Lemma B.** Assume `Ret(S)`. Then (1) every component of `U_S` is a visit; (2) `sup D =
max(S', sup_k M_k)`, so `sup D < inf` iff `sup_k M_k < inf`; (3) (a) unbounded, (b) `Lsup = inf`,
(c) `sup_k M_k = inf`, (d) for every `B, T` a visit with max `> B` attained after `T`, (e) case
(W), are equivalent; (4) finitely many visits or `sup_k M_k < inf` gives (B). *Proof.* (1) an
unbounded component contains `[t1, inf)` with `D > S`, contradicting `Ret(S)`. (2) each `t` is
in `{D <= S}` or in a component, a visit by (1). (3) `(a) iff (b)` by (T); `(a) iff (c)` by
(2) since `S' <= S < inf`; `(c) => (d)` take `B' = max(B, S, max_{[0,T]} D)`; `(d) => (c)`
trivial; `(b) iff (e)` since `Ret(S)` gives `Linf <= S`. (4) immediate from (2). QED.

**Without `Ret(S)` the statement fails.** Take a case-(E) orbit: for every `S` visits are
finitely many and `sup_k M_k < inf`, yet the orbit is unbounded. So "peaks bounded implies
bounded" holds **only** under `Ret(S)` at the level defining the visits. **Corrected
statement.** Fix `S1` with `Ret(S1)`; then for every `S >= S1` the items (a)-(e) are
equivalent, and O2 is equivalent to unbounded, i.e. to `sup D = inf`. It needs no rationality,
no rational masses, only `E < 0`. For a **note 41 R-visit** (fixed strictly nearest pair,
`R > S`, peak the turn `R' = 0`) at level `S >= S1 + a`, `S >= 2a`: every time with
`D > S + a` lies in an R-visit (Claim 1 makes `R >= D - a > S >= 2a` and the pair strictly
nearest), every R-visit is bounded by `Ret(S1)`, and `sup_k M_k^R = inf` iff `sup D = inf`;
the constants differ from the `D`-peaks by at most `a`. (This is the O2-leaf's Claim C.)

## Part III. The O1 leaf (visit-peak-time-lower-bound), re-derived

### 5. Speed on the ascent, and the time integral

Let a **visit** be a time interval `[a_0, b]` with `R(a_0) = R(b) = S`, `R > S` inside, `R`
twice differentiable, satisfying (5). Let `M` be the maximum. On the ascent `(a_0, t*)`,
`v = R' > 0` and `R` runs once from `S` to `M`. Using radius `ρ` as the variable, `d(v^2/2) =
v' dρ`, and by (5) `-v' = -R''(ρ)` lies in `[1/(2ρ^2), 2/ρ^2]`; with `v(M) = 0`, integrating
from `ρ = R` to `M`:

    (1/R - 1/M) <= v(R)^2 <= 4 (1/R - 1/M).                                      (7)

Then `T_up = integral_S^M dR / v(R)` (improper at `M`). By (7), `1/(2 J) <= 1/v <= 1/J` with
`J(R) = sqrt(1/R - 1/M)`; `1/J` is integrable at `M`, so the integral converges (J-calc). Hence
`(1/2) I <= T_up <= I` with `I = integral_S^M dR / sqrt(1/R - 1/M)`.

**Kepler integral (J-calc).** Write `R = M x` (exact). Then `1/sqrt(1/R - 1/M) = M
sqrt(x/(1-x))`, `dR = M dx`, so `I = M^(3/2) F(S/M)`, `F(y) = integral_y^1 sqrt(x/(1-x)) dx`.

### 6. The Beta integral (J-beta), complete

**Lemma.** `F(0) = integral_0^1 sqrt(x/(1-x)) dx = pi/2`. *Proof.* Put `x = sin^2 θ`,
`θ in [0, pi/2]`. Then `dx = 2 sinθ cosθ dθ` and `sqrt(x/(1-x)) = sinθ/cosθ`, so the integrand
times `dx` is `2 sin^2 θ dθ`. With `2 sin^2 θ = 1 - cos 2θ`,

    F(0) = integral_0^(pi/2)(1 - cos 2θ)dθ = [θ - sin(2θ)/2]_0^(pi/2) = pi/2 - 0 = pi/2.  QED

**Remainder bound.** For `0 <= y <= 1/2`, `1/(1-x) <= 2` on `[0,1/2]`, so `sqrt(x/(1-x)) <=
sqrt2 sqrt(x)` and `G(y) = integral_0^y sqrt(x/(1-x))dx <= (2 sqrt2/3) y^(3/2)`. Neither step
is a join. The program checks the exact endpoint values and the double-angle identity at exact
turns (`the_exact_turn_endpoints`, `the_double_angle_identity_at_turns`); the identity for every
real `θ` is the hand proof above.

### 7. The duration bound and non-Zeno

`F` is decreasing, so `F(y) <= F(0) = pi/2` and `T_up <= (pi/2) M^(3/2) = c2 M^(3/2)`.

- If `M >= 2S`, then `y = S/M <= 1/2`, `G(y) <= (2 sqrt2/3) y^(3/2)`, so
  `I >= (pi/2) M^(3/2) - (2 sqrt2/3) S^(3/2)` and `T_up >= I/2 >= (pi/4) M^(3/2) - (sqrt2/3) S^(3/2)`.
- If `S < M < 2S`, then `c1 M^(3/2) < (pi/4)(2S)^(3/2) = (pi sqrt2/2) S^(3/2) = C0 <= T_up`.

In both cases, with `c1 = pi/4`, `c2 = pi/2`, `C0 = (pi sqrt2/2) S^(3/2)`,

    c1 M^(3/2) - C0 <= T_up <= c2 M^(3/2).                                       (8)

Hypothesis (5) is invariant under `t -> -t`, so the descent obeys the same bound. With the
total duration `D = T_up + T_down`,

    2 c1 M^(3/2) - 2 C0 <= D <= 2 c2 M^(3/2).
    equivalently  (pi/2) M^(3/2) - 2 C0 <= D <= pi M^(3/2).                       (9)

The program checks `2 c1 = pi/2`, `2 c2 = pi`, and the exact radical `(pi/4) 2^(3/2) = pi sqrt2/2`
(`the_duration_coefficients...`, `the_radical_identity_for_C0`, `pi_is_positive...`).

**Non-Zeno (O1).** Distinct visits are disjoint intervals, and the time from the start of one
chosen visit to the start of the next is at least the duration of the first. By (9) those
durations tend to infinity as the peaks do, so the return times have no finite accumulation
point — the successive return time gaps tend to infinity, as O1 asks. The program carries
`M_k -> inf` to `D_k -> inf` through the exact cube comparison
`a_larger_peak_has_a_larger_cube`.

## 8. Interfaces (what this leaf does not do)

- **H / M side (left to the H fleet).** The converse of O2 — "peaks bounded implies the orbit
  is bounded" for *all* peaks — needs an all-time peak bound, which is the M/H side (subtree H).
  Nothing here depends on H; the only use of `E < 0` is the constant `a`. The exact interface:
  given O1's `Ret(S1)`, O2 is equivalent to `sup D = inf` (Lemma B(3)), so an H-side diameter
  bound would supply the (B) alternative only.
- **O3 (not shown here).** O3 must validate every compact transition, including changes of
  pair. These joins do not address it: the passage rule and the pair changes are the
  `r2-g8-o-*` transition leaves and note 143. This file supplies only the duration bound (9)
  that O1's non-accumulation uses.
- **Q_II / A1 / Case I** interfaces are out of scope here and are stated in the x-integration
  and a-admission leaves.

## 9. Status and checks

**Status: proved-conditional.** All the hand joins of both old leaves are re-derived; note 41
section 1's bounds are proved in section 2.0, note 37's force bound J-force is proved in
sections 2.1-2.4, the estimate H in section 2.5, and J-beta and J-calc in sections 6 and 5. The
only inputs not shown inside this file are the problem's set-up **D**, the elementary regularity
fact **N1**, the topology **T**, and **Tay**; there is no `sorry`, no open reduction, no missing
case and no read of a source's argument. `strict_closed` is **false** because no second-agent
sound check has been run.

**What changed this pass.** The previous attempt left three named joins (J-note41, J-force,
J-ode). They are now discharged: J-note41's bounds are proved in section 2.0, J-force (note 37's
`|W| <= C/R^4`, the one genuinely out-of-file step) is proved in sections 2.1-2.4, and J-ode is
reclassified as **N1** (a motion is `C^1` where the floor holds — definitional, not an external
theorem). The only remaining joins are the primitives of any proof (the definitions D, the
regularity N1, the triangle inequality T) plus **Tay**. Under the repository convention used by
the sibling `b4-o-oscillatory-cycle-calculus` leaf — where a proof is conditional only while it
reads a *source's argument* — this leaf is now **proved**; the label stays `proved-conditional`
here only because `Tay` is cited rather than proved and no independent check has run.

**Checks run** (from the worktree root `/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves`):

- `uv run chemlean three_bodies/leaves/b4-o-oscillatory-c3-hand-joins.chem.py`:
  `ok (22 theorems; resting 15 on assumptions)`.
- `uv run chemlean --sorries` on the same program: the same line and **no `sorry`** listed.
- `uv run ruff check` and `uv run ruff format --check` on the program: clean.
- `uv run chemlean --sorries three_bodies/general_theorem.chem.py`: not run here; this file
  does not touch that program.

**Label summary (the fix).** Read `o1-rational-peak-obstruction.md` as the **O2** leaf and
`o2-visit-peak-time-lower-bound.md` as the **O1** leaf. Their headers already carry the right
node; only the file-name prefixes are swapped. This leaf is the correctly labelled, single
re-derivation of both, and covers residual `o-oscillatory-r15`.
