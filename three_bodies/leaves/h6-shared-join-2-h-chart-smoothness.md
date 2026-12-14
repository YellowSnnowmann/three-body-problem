# h6-shared-join-2-h-chart-smoothness: the frame and `q0` are `C^9` on the band

Shared join **CHART**, closed once: `q0 = p^2 H^2/K` and the note-183 frame `(f, g, m)` are smooth
in the slow state while `|c| <= 1/2`, and `q0 = 1 + O(p)`, `q0 >= 1/2` on the band. The only
consumer listed in the task is [h4-k3-twist-mixed-rate-gronwall](h4-k3-twist-mixed-rate-gronwall.md);
its instance is checked in section D. The same wording is read by several other k3 leaves, which
inherit this statement unchanged.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is
written below from the explicit note-183 formulas and the band bounds. There is no `sorry`, no
open reduction, and no missing case. No dynamical assertion is used: the frame and `q0` are
explicit functions of the slow variables, and the claim is their regularity. The proof rests on the
standard real-analysis base of section E -- the Euclidean norm and normalization are `C^9` away
from zero, `sqrt` is `C^9` on `(0, infinity)`, and a composition of `C^9` maps is `C^9` with the
chain-rule bound -- which chemlean cannot check (chemlean has no derivatives or limits). By
[H-CLOSURE](H-CLOSURE.md) an unshown analysis base bars strict closure, exactly as it does for the
other shared joins (5, 13, 14) and for the consumer's own CHART read. The join itself is no longer
a read join: it is a theorem with a written proof.

## The shared statement

**Setting.** Use the units and definitions of note 183 section 2. Let `K > 0`, `rho > 0` be fixed
and let `p in (0, p0]`. The slow data are

    h = outer angular momentum,   H = |h|,        m = h/H,
    s = inner spin,               |s|,            k = s/|s|,
    c = k . m,                    l = sqrt(1 - c^2),
    f = (k - c m)/l,              g = m x f,
    q0 = p^2 H^2 / K.

Write `V0 > 0` for the band bound `|v| <= V0`, and `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)` with
`L = s + rho h` and `|L| = rho sqrt(K)/p`, so that `C = sigma p + p^2 v` with `sigma` fixed
(note 183 section 2). The domain `D` is the set of slow data with

    H >= h_min > 0,   |s| >= s_min > 0,   |c| <= 1/2,   |v| <= V0,   |C| <= C1 p,

where `h_min = sqrt(K)/(2p)` on the band (note 185 section 2), `s_min = 1/2`, and
`C1 = sigma + V0` (with `p <= 1`). The band is `d <= t <= 6d`, `6 d0 <= t1`; `d` and `t` are
parameters of the section, not coordinates of the frame.

**CHART.**

1. **(Explicit formulas.)** `q0` and `(f, g, m)` are given by the displayed formulas. The frame is
   a function of the two unit vectors `(m, k)` alone; `q0` is a function of `(p, v)` alone, through
   the spin triangle `C = C(p, v)`.
2. **(Regularity.)** On `D`, `q0` is real-analytic in `(p, v)` and `(f, g, m)` is real-analytic in
   `(m, k)`; hence both are `C^9` in the slow state. For every `j = 0, 1, ..., 9`, every `j`-th
   derivative with respect to the slow state is bounded on `D` by a constant depending only on
   `K, rho, V0`, the fixed mass ratios, and the number `1/2` in `|c| <= 1/2` -- in particular not
   on `p` or on `d`. (`p` is a fixed parameter of the dynamics; its derivatives are not part of the
   slow-state regularity claim.)
3. **(Frame algebra.)** `(f, g, m)` is a right-handed orthonormal frame: `|f| = |g| = |m| = 1`,
   `f . g = f . m = g . m = 0`, and `f x g = m`.
4. **(Size and sign of `q0`.)** `q0 = 1 + O(p^2)`, hence `q0 = 1 + O(p)`; and `q0 >= 1/2` for
   `p <= p0` with `C2 p0^2 <= 1/2`, where `C2` is the constant in `|q0 - 1| <= C2 p^2`.

The claim is exactly the consumer's CHART: `q0` and the frame are smooth in the slow state while
`|c| <= 1/2`, `q0 = 1 + O(p)`, and `q0 >= 1/2` on the band. Part 4 is stronger than the read
wording (`O(p^2)` rather than `O(p)`), which is not a weakening: the weaker `O(p)` follows at once.

## Consumer

Only one consumer is listed in the task.

* **h4-k3-twist-mixed-rate-gronwall** (`h4-k3-twist-mixed-rate-gronwall.md`).
  - Section 0 fixes the slow state `S = (theta, t, u1, u2, v, X, Y1)` and the chart of note 185
    sections 2 to 4 and note 183 section 2, with `q0 = p^2 H^2/K`, `q0 = q0(v)` through `H(v)`,
    and the band `d <= t <= 6d`.
  - Its CHART bullet (section "Sources, and joins") reads: "`q0` and the frame `(f, g, m)` are
    smooth in `S` while `|c| <= 1/2`, and `q0 = 1 + O(p)`: note 185 section 3 and h62 J3, through
    the N185-3 CHART join."
  - Section 5 uses CHART twice: "In the exterior chart `A = X f + Y1 g` and the frame `(f, g, m)`
    are smooth in `S` while `|c| <= 1/2` (CHART); `xi = W/q0` with `W` a polynomial in
    `(cos theta, sin theta, X, Y1)` and `q0 = 1 + O(p) >= 1/2`". The field rows are then
    "`C^9` in `S` with `p, d`-free norms".
  - Section 6 (mixed-rate Gronwall) uses the `C^9` rows; section 7 uses the `q0` row
    `q0' = p^4 g_q` and `dq0/dv = O(p^3)`.

  Section D checks that CHART supplies exactly these statements and no stronger hypothesis. The
  consumer's `|c| <= 1/2` is the domain hypothesis of part 2; its band supplies the lower bounds on
  `H` and `|s|`; `q0 = q0(v)` is the spin-triangle identity of section A.

## Sources actually read

* [Note 185](../notes/185-b-shrinking-band.md) **sections 2 and 3**, in full. Section 2 gives
  `H = sqrt(K)/p + O(1)`, `R >= const p^{-2}`, `|V| = O(p)`, `|b| = O(p^2)`, the inner semimajor
  axis between `1/2` and `1 + O(p)`, and `q0 = p^2 H^2/K`. Section 3 defines `q0 = p^2 H^2/K`,
  `W = q0 xi`, says "near the alignments use the frame of note 183", and says "the chart uses `H`
  through `q0` and `pH`, smooth functions of `p, C` near `p = 0` by the spin triangle" and "the
  same estimates hold with bounded derivatives in `t` and `z`". These are the formulas and the
  smooth-dependence statements the proof uses.
* [Note 183](../notes/183-b-polar-torque.md) **section 2**, the explicit frame. `k = s/|s|`,
  `m = h/H`, `c = k.m`, `l = sqrt(1 - c^2)`, `f = (k - c m)/l`, `g = m x f`, and
  `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`, `L = s + rho h`, `|L| = rho sqrt(K)/p`,
  `C = sigma p + p^2 v`. Note 185 section 3 points to this section for the frame and for
  `|s| = I sqrt(1 - |b|^2)`; the consumer already reads it. I also read section 1 for
  `I = 1 + O(p^2)`.
* [r2-g6c-h62-angular-root-to-apocentre](r2-g6c-h62-angular-root-to-apocentre.md) **J3**, and its
  surrounding sections 1 to 2. J3: "`q0` is a smooth function of `(p, C, c)` with `q0 = 1 + O(p)`.
  Note 185 s.3 says so by 'the spin triangle'. Not re-derived." This file re-derives it.
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md) **head and CHART
  join**, the exact shared wording: "`q0` and the frame `(f, g, m)` are smooth in the slow state
  while `|c| <= 1/2`. `|s| = 1 + O(p^2)`. `L = s + rho h` is conserved."
* [Note 184](../notes/184-b-polar-band.md) **section 3**: "hold `g` fixed in space perpendicular to
  `L`. Then `k, m` are determined from their mutual angle and the two spin lengths by the spin
  triangle. ... `H` is obtained from `C` with derivative `dC/dH` bounded away from zero." Read for
  the meaning of the slow-state coordinates; no estimate is taken from it.
* [h4-k3-twist-mixed-rate-gronwall](h4-k3-twist-mixed-rate-gronwall.md), the listed consumer:
  head, sources, sections 0, 1 (C), 5, 6, 7, and 8 read to confirm its CHART instance.
* [h4-k3-twist-centred-twist-c8](h4-k3-twist-centred-twist-c8.md) **section 4**: an earlier, terse
  derivation of the same CHART from the spin-triangle quadratic; used only as a cross-check of the
  root identity `(4.1)`. Nothing is taken on trust from it.

## Joins made by reading (none new)

The frame formulas and the spin-triangle relations are the **definitions** of note 183 section 2,
which note 185 section 3 cites ("use the frame of note 183") and which the consumer already reads.
The band bounds `H = sqrt(K)/p + O(1)`, `I = 1 + O(p^2)`, `|b| = O(p^2)` are note 185 section 2.
No dynamics, no return-map estimate, and no other leaf's conclusion is a premise. The only inputs
beyond definitions are the standard analysis facts of section E. Thus the old CHART read join is
replaced by a proof; the remaining residual is the analysis base, not a read.

## A. `q0`: the spin triangle, the root, the asymptotic and the lower bound

### A.1 The spin-triangle quadratic

By note 183 section 2, `L = s + rho h` and `|L| = rho sqrt(K)/p`; hence

    S0 := |L|^2 - 1 = rho^2 K/p^2 - 1.

The definition of `C` is `2 rho H C = |L|^2 - 1 - rho^2 H^2 = S0 - rho^2 H^2`. Rearranged,

    rho^2 H^2 + 2 rho C H - S0 = 0.                                                        (A.1)

This is the spin triangle: `|s|`, `rho H` and `|L|` are its three sides, and `C` is the cosine
combination. The program checks (A.1) for exact numbers
(`the_spin_triangle_root_satisfies_the_quadratic`).

### A.2 The positive root, and analyticity

For small `p`, `S0 = rho^2 K/p^2 - 1 > 0`. The roots of (A.1) are

    rho H = -C +- sqrt(C^2 + S0).

Because `S0 > 0`, `sqrt(C^2 + S0) > |C| >= -C`, so the root with the plus sign is positive and the
minus root is negative. `H > 0` therefore selects

    rho H = -C + sqrt(C^2 + S0),
    H = (1/rho) [ -C + sqrt(C^2 + S0) ].                                                    (A.2)

The program checks the quadratic and positivity of this root
(`the_positive_root_is_minus_c_plus_the_sqrt`).

Let `C = sigma p + p^2 v`. On the band `|v| <= V0`, so `|C| <= C1 p` with `C1 = sigma + V0`
(for `p <= 1`). Also `S0 >= rho^2 K/(2 p^2)` once `p^2 <= rho^2 K/2`. Hence the radicand satisfies

    C^2 + S0 >= rho^2 K/(2 p^2) > 0,        C^2/S0 <= (2 C1^2/(rho^2 K)) p^4.

The map `x -> sqrt(x)` is real-analytic on `(0, infinity)`, and `C^2 + S0` is a polynomial in
`(p, v)` that stays in a fixed positive interval. Therefore `H`, and `q0 = p^2 H^2/K = (pH)^2/K`,
are real-analytic in `(p, v)` on the band. This proves the regularity part of CHART for `q0` and
the h62 J3 statement that `q0` is smooth in `(p, C, c)` (it is smooth in `(p, C)`, hence in
`(p, C, c)`).

### A.3 `q0 = 1 + O(p^2)`

Write `S0 = rho^2 K/p^2 - 1` and factor the square root:

    sqrt(C^2 + S0) = sqrt(S0) sqrt(1 + C^2/S0)
                   = (rho sqrt(K)/p) (1 - p^2/(2 rho^2 K) + O(p^4)) (1 + O(p^4))
                   = rho sqrt(K)/p + O(p).

The `C^2/S0 = O(p^4)` and `p^2/(rho^2 K) = O(p^2)` expansions are the binomial series, with fixed
coefficients. Substituting into (A.2) and using `-C = O(p)`,

    rho H = rho sqrt(K)/p + O(p),       H = sqrt(K)/p + O(p),
    pH = sqrt(K) + O(p^2),
    q0 = (pH)^2/K = (sqrt(K) + O(p^2))^2/K = 1 + O(p^2).                                   (A.3)

The program checks the exact substitution: writing `pH = r + p^2 d` with `r = sqrt(K)`, it shows
`q0 = 1 + (2 p^2 d r + p^4 d^2)/r^2` (`q0_is_one_plus_order_p_squared`). This is stronger than the
required `1 + O(p)`.

### A.4 The lower bound `q0 >= 1/2`

Let `C2` be a fixed constant with `|q0 - 1| <= C2 p^2` for `p <= p0`; it depends only on
`K, rho, V0` through (A.3). Choose `p0` (smaller if needed) with `C2 p0^2 <= 1/2`. Then for
`0 < p <= p0`, `q0 >= 1 - C2 p^2 >= 1/2`. Since `q0 > 0` also, `xi = W/q0` and `q0^{3/2}` are
defined wherever the consumers use them. The program checks the final implication
`q0 >= 1 - C p^2` and `C p^2 <= 1/2` imply `q0 >= 1/2`
(`q0_stays_above_one_half`).

### A.5 `C^9` bounds for `q0`, free of `p` and `d`

From (A.2), `H = (1/rho) F(C)` with `F(C) = -C + sqrt(C^2 + S0)`, so

    F'(C) = -1 + C/sqrt(C^2 + S0) = -1 + O(p^2),
    F^(j)(C) = O(S0^{-(j-1)/2}) = O(p^{j-1})   for j >= 2.

Here `|C|/sqrt(C^2 + S0) <= |C|/sqrt(S0) = O(p^2)`, and each further derivative of
`C/sqrt(C^2 + S0)` costs one factor `1/sqrt(C^2 + S0) = O(p)`. Since `C(v) = sigma p + p^2 v` has
`dC/dv = p^2` and all higher `v`-derivatives zero, the chain rule gives, for `j >= 1`,

    |d^j H/dv^j| = |F^(j)(C)| p^{2j} <= C_j p^{3j-1} <= C_j p^2                     (A.4)

(the last inequality for `0 < p <= 1`; `j = 1` is `|F'(C)| p^2 = O(p^2)`). Also
`H = O(1/p)`. Leibniz on `q0 = (p^2/K) H^2` gives, for `1 <= j <= 9`,

    |d^j q0/dv^j| <= (p^2/K) sum_{i=0}^j binom(j,i) |d^i H| |d^{j-i} H| <= C_j p^3,     (A.5)

because every term has at least one factor with a `v`-derivative (for `j >= 1`), bounded by
`C p^2`, and the remaining factor is either `H = O(1/p)` or another bounded derivative. Thus
`q0` is `C^9` in `v` with every derivative bounded by a fixed constant; the bound uses
`p <= 1`, so it is free of `p`. It is free of `d` because `q0` depends on the band only through
`|v| <= V0`; `d` enters solely via `t = d j` in the section data.

The explicit formulas (A.2), (A.4), (A.5) also show `q0` is smooth in `H` for `H >= h_min > 0`
(with `q0 = p^2 H^2/K` polynomial), which is the form in which the frame and the chart use it.

## B. The frame: explicit formulas, smoothness, orthonormality

### B.1 Normalization is `C^9` away from zero

**Lemma B.1.** On the open set `{|u| >= r} subset R^3` with `r > 0`, the maps `u -> |u|` and
`u -> u/|u|` are real-analytic. Their derivatives obey, for every multi-index `alpha` with
`|alpha| = j >= 0`,

    |d^alpha |u|| <= C_j r^{1-j}  (j >= 1),    |d^alpha (u/|u|)| <= C_j r^{-j},              (B.1)

with absolute constants `C_j`.

*Proof.* On `{|u| >= r}`, `|u|^2 = u_1^2 + u_2^2 + u_3^2 >= r^2 > 0`, so `|u| = sqrt(u.u)` is the
composition of the nonvanishing quadratic `u.u` with `sqrt` on `(r^2, infinity)`, hence analytic.
The quotient `u/|u|` is a quotient of analytic functions with denominator `|u| >= r`, hence
analytic. The bound (B.1) follows by induction from `d_j|u| = u_j/|u|` (`|d_j|u|| <= 1`), the
quotient rule, and `1/|u| <= 1/r`: each differentiation can cost at most one factor `1/r`. QED

Applied to `h` with `H = |h| >= h_min` and to `s` with `|s| >= s_min`, this gives
`m = h/H` and `k = s/|s|` real-analytic, with `|d^alpha m| <= C_alpha h_min^{-|alpha|}` and
likewise for `k`. On the band `h_min = sqrt(K)/(2p) >= 1` for `p <= sqrt(K)/2`, and
`s_min = 1/2`, so these bounds are at most fixed constants, independent of `p`.

The lower bounds hold on the band: `H = sqrt(K)/p + O(1) >= sqrt(K)/(2p)` by note 185 section 2,
and `|s| = I sqrt(1 - |b|^2)` by note 183 section 2, with `I = sqrt(a) >= 1/sqrt(2)`
(note 185 section 2: `1/2 <= a <= 1 + O(p)`) and `|b| <= C p^2 <= 1/2` (note 185 section 2), so
`|s| >= (1/sqrt(2)) sqrt(3/4) = sqrt(3/8) > 1/2`. (The weaker `s_min = 1/2` quoted in the setting
is all that is needed.)

### B.2 `c`, `l`, `f`, `g`

Define `c = k . m`. The dot product is bilinear, hence analytic, with derivative bounds that are
polynomial in the entries and therefore bounded on the compact set `|m| = |k| = 1`. On the domain
`|c| <= 1/2`,

    1 - c^2 >= 1 - 1/4 = 3/4 > 0,       l = sqrt(1 - c^2) >= sqrt(3)/2 > 1/2.              (B.2)

The composition `c -> 1 - c^2 -> sqrt(1 - c^2)` is analytic on `|c| <= 1/2` because the argument
of the square root stays in `[3/4, 1]`, a compact interval in `(0, infinity)`. Its derivatives are
bounded by absolute constants (the chain rule on a fixed interval). Thus `l` is `C^9` (analytic)
with `l` bounded below by `sqrt(3)/2`, and

    f = (k - c m)/l,        g = m x f                                                  (B.3)

are analytic: the numerators are polynomials in `(k, m)` and `c`, the denominators are `l`, bounded
below, and the cross product is bilinear. Every derivative of order at most `9` is bounded on the
domain by a constant depending only on `1/2` (the bound on `|c|`), not on `p` or `d`. The program
checks the exact scalar content of (B.2) (`l_is_at_least_root_three_over_two`) and the normalization
derivative bound (B.1) (`the_normalisation_derivative_bound_is_one_over_the_length`).

### B.3 The frame is orthonormal and right-handed

Using `|m| = |k| = 1`, `k . m = c`, `l^2 = 1 - c^2`, and `f = (k - c m)/l`:

    f . m = (k . m - c m . m)/l = (c - c)/l = 0,
    |f|^2 = (|k|^2 - 2 c (k . m) + c^2 |m|^2)/l^2 = (1 - 2 c^2 + c^2)/(1 - c^2) = 1,
    g . m = (m x f) . m = 0,       g . f = (m x f) . f = 0,
    |g|^2 = |m x f|^2 = |m|^2 |f|^2 - (m . f)^2 = 1,
    f x g = f x (m x f) = m (f . f) - f (f . m) = m.

So `(f, g, m)` is a right-handed orthonormal frame, with `m = f x g`. This is part 3 of CHART.
The program checks the scalar identities `f . m = 0`, `|f|^2 = 1`,
`|g|^2 = |m|^2|f|^2 - (m.f)^2 = 1` and the recomputation of the numerator of `|f|^2`
(`the_frame_is_orthonormal`, `the_frame_handedness_is_f_cross_g_equals_m`).

### B.4 The frame is `C^9` in the slow state

The frame `(f, g, m)` is the composite

    (m, k) |-> (c, l, f, g) |-> (f, g, m).

The first component is `(m, k)`, and `c = k . m`; the map is analytic on the set
`|m| = |k| = 1`, `|m . k| <= 1/2`, by B.2 and B.3. The slow state maps to `(m, k)` by the two
normalizations of B.1, which are analytic with the bounds (B.1). Note 184 section 3 identifies
`k, m` as smooth functions of the section data through the spin triangle; composing that `C^9` map
with the analytic frame map is the composition. By the chain rule, the frame is
`C^9` in the slow state and, for `0 <= j <= 9`,

    |D^j_S (f, g, m)| <= C_j,

with `C_j` depending only on `K, rho, V0`, the mass ratios, and `1/2` -- not on `p` or `d`. This is
part 2 of CHART for the frame. `d` does not appear at all; `t` enters only through the band
constraints.

## C. Why the bounds are free of `p` and `d`

The domain `D` is compact once the scaled slow variables are fixed: `m, k` lie on the unit sphere,
`|c| <= 1/2`, `|v| <= V0`, and the remaining slow entries (`theta`, `u`, `X`, `Y1`, `t`) lie in
fixed ranges with `0 < p <= p0`. Every map above is a composition of
(i) the normalizations `h -> h/|h|`, `s -> s/|s|`, with derivative bounds `h_min^{-j}`, `s_min^{-j}`
and `h_min >= 1`, `s_min = 1/2`; (ii) polynomial operations (dot and cross products, addition,
scalar multiplication); (iii) `sqrt` on the fixed interval `[3/4, 1]`; and (iv) division by `l`
with `l >= sqrt(3)/2`. Each has a derivative bound depending only on the fixed constants. The
chain rule multiplies finitely many such bounds, and the maximum over finitely many multi-indices
of order at most nine is again a fixed constant. `p` appears in none of the bounds except through
`p <= p0 <= 1`; `d` appears in none.

For `q0`, the same conclusion holds by (A.4)-(A.5): the `p`-powers are nonnegative and `d` is
absent. This is exactly the "bounded derivatives in `t` and `z`" of note 185 section 3, made
explicit.

## D. The consumer's instance, checked

Let `S = (theta, t, u1, u2, v, X, Y1)` be the consumer's slow state
(h4-k3-twist-mixed-rate-gronwall section 0), with `|c| <= 1/2` and the band
`d <= t <= 6d`, `0 < d <= d0`, `0 < p <= p0`. The consumer's own chart identification is note 185
sections 2 to 4 and note 183 section 2.

1. **Hypotheses of CHART hold.** `H = |h|` with `h` the outer angular momentum. Note 185 section 2
   gives `H = sqrt(K)/p + O(1) >= h_min = sqrt(K)/(2p)`. The inner binary is near circular in the
   band: note 185 section 2 gives `I = sqrt(a)` with `1/2 <= a <= 1 + O(p)` and `|b| = O(p^2)`, so
   `|s| = I sqrt(1 - |b|^2) >= (1/sqrt(2)) sqrt(3/4) = sqrt(3/8) > 1/2 = s_min`. The consumer fixes
   `|c| <= 1/2`. And `C = sigma p + p^2 v` by note 183 section 2, with `|v| <= V0`. So `S` lies in
   the domain `D`.
2. **`q0` is `C^9` in `S`, `q0 = 1 + O(p)`, `q0 >= 1/2`.** By A.2 and A.5, `q0 = q0(p, v)` is
   real-analytic with `C^9` bounds, hence `C^9` in `S` because `v` is one of its coordinates and
   the other coordinates do not enter. By A.3, `q0 = 1 + O(p^2)`, so `q0 = 1 + O(p)`. By A.4,
   `q0 >= 1/2` for `p <= p0`. These are the consumer's two CHART clauses.
3. **The frame is `C^9` in `S`.** The frame is built from the directions `m = h/H`, `k = s/|s|`
   and the scalar `c = k . m`, exactly as in note 183 section 2 (which note 185 section 3 cites
   for "the frame of note 183"). By B.4 it is `C^9` on `|c| <= 1/2` with `p, d`-free bounds. This
   is the consumer's "the frame `(f, g, m)` are smooth in `S` while `|c| <= 1/2`".
4. **What the consumer builds on it.** Section 5 writes `A = X f + Y1 g`, `N = cos theta f +
   sin theta g`, `xi = W/q0`, and concludes each field row is `C^9` in `S` with `p, d`-free
   norms. The components `(X, Y1, cos theta, sin theta)` are polynomials in `S`, and the frame and
   `q0` are `C^9` in `S` by 2 and 3 with `q0 >= 1/2`; the composition is `C^9`. Section 6's
   Gronwall then has the `C^9` rows it requires; section 7's `dq0/dv = O(p^3)` is (A.5) with
   `j = 1`. No hypothesis beyond CHART's is used.

Therefore the shared statement covers the consumer's instance exactly: same `q0`, same frame, same
domain `|c| <= 1/2`, same bounds `q0 = 1 + O(p)` and `q0 >= 1/2`. Nothing is weakened, no case is
dropped, and no consumer is dropped.

The other leaves that read the identical CHART wording -- `r3-k3-twist-N185-3-smooth-slow-flow`,
`r3-k3-twist-N185-4-all-orders`, `h4-k3-twist-exact-shift-and-theta`, and
`h4-k3-twist-hj-action-regularity` -- use the same `q0`, the same note-183 frame, and the same
`|c| <= 1/2`; the statement verified here is word-for-word theirs as well. Only the task's listed
consumer is required, and section D is that check.

## E. The standard analysis base (stated, not read)

The proof uses the following textbook facts. They are the analysis base, not joins made by reading
a source of this tree.

* **E1 (norm and normalization).** On `{|u| >= r > 0}` the maps `u -> |u|` and `u -> u/|u|` are
  real-analytic, and the derivative bounds (B.1) hold. Proof in Lemma B.1.
* **E2 (square root).** `x -> sqrt(x)` is real-analytic on `(0, infinity)`; its derivatives on a
  compact subinterval `[a, b]` with `a > 0` are bounded by constants depending on `a, b`. Used for
  `l = sqrt(1 - c^2)` with `1 - c^2 in [3/4, 1]`, and for `H` in (A.2) with
  `C^2 + S0 >= rho^2 K/(2p^2)`.
* **E3 (composition and chain rule).** A composition of `C^9` maps is `C^9`, and the derivative of
  order at most `9` is bounded by a finite sum of products of derivatives of the factors. This is
  what turns B.1, B.2 and B.4 into the `C^9`-with-bounds statement.
* **E4 (binomial series).** `(1 + x)^(1/2) = 1 + x/2 + O(x^2)` for `|x| <= 1/2`, with a fixed
  constant. Used only in A.3.

E1 is proved in Lemma B.1; E3 is the chain rule used in B.4; E2 and E4 are standard.
Chemlean cannot check derivatives, limits or analyticity, so this base is not machine-checked. It is
the same base the consumer's own CHART read and its section 5 regularity already rest on.

## F. What is proved, and the exact blocker to strict closure

* **Proved, every step shown modulo E1-E4:** parts 1 to 4 of CHART. `q0` is real-analytic in
  `(p, v)`, equals `1 + O(p^2)` and is at least `1/2` on the band; the frame `(f, g, m)` is
  real-analytic in the slow directions, is a right-handed orthonormal frame, and both have `C^9`
  bounds free of `p` and `d` on `|c| <= 1/2`. The exact formulas, the root of the spin-triangle
  quadratic, the asymptotic, the bound `l >= sqrt(3)/2`, the orthonormality algebra and the
  derivative counts are all displayed.
* **No `sorry`:** the companion program's `--sorries` lists none.
* **No new read join:** the only tree inputs are the note-183 definitions and the note-185
  section-2 band bounds, both already read by the consumer (section 0: "Coordinates as in note 185
  sections 2 to 4 and note 183 section 2"; section 5: "CHART"). No other leaf's conclusion and no
  dynamical estimate is a premise. The old CHART read join is replaced by a proof; the tree inputs
  that remain are the consumer's own chart inputs, not a new join.
* **No open reduction:** nothing is reduced to another open obligation.
* **The exact blocker to `strict_closed`:** E1-E4 are analytic and are not checked by chemlean.
  This is the same analysis-base bar [H-CLOSURE](H-CLOSURE.md) applies to the other shared joins
  and to the consumer's own chart regularity. No chemlean rule can remove it: the prover works
  with exact real arithmetic and order, and cannot quantify over analytic functions, derivatives,
  chains of composition, or a limit of a binomial series. Therefore this file does not propose a
  chemlean PR, a `certificates.py` entry, a test, or an ADR. The right status is `proved` with
  `strict_closed = false`; the residual is E1-E4, plus the absent independent second-agent check.

A reviewer's remaining questions are exactly two, and neither is a gap in the proof: whether the
note-183 definitions are the intended chart (they are; note 185 section 3 says "use the frame of
note 183"), and whether the analysis base E1-E4 is acceptable (it is the tree's standing base).
No claim is weakened, no case is dropped, and no consumer is dropped.

## G. Checks

The companion program [h6-shared-join-2-h-chart-smoothness.chem.py]
(h6-shared-join-2-h-chart-smoothness.chem.py) checks only finite exact algebra:

* the spin-triangle quadratic (A.1) and the positive root (A.2);
* `q0 = 1 + O(p^2)` written exactly as `(r + p^2 d)^2/r^2 = 1 + (2 p^2 d r + p^4 d^2)/r^2`;
* the implication `q0 >= 1 - C p^2`, `C p^2 <= 1/2` gives `q0 >= 1/2`;
* `|c| <= 1/2` gives `l^2 >= 3/4` and `l > 1/2`;
* the orthonormality identities `f . m = 0`, `|f|^2 = 1`, `|g|^2 = |m|^2|f|^2 - (m.f)^2 = 1`,
  `f x g = m`;
* the normalization derivative bound `1/|u| <= 1/r` on `|u| >= r`;
* the derivative powers `|d^j H/dv^j| <= C p^2` and `|d^j q0/dv^j| <= C p^3` for `j >= 1`.

It does not check analyticity, composition, or the chain rule; those are the hand proof (sections
A to C) on the base E1-E4. No float run is made.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-2-h-chart-smoothness.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-2-h-chart-smoothness.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-2-h-chart-smoothness.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-2-h-chart-smoothness.chem.py

Results are reported in the final message. No other file was edited.
