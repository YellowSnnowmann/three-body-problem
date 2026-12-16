# r3-k2-graph-shear-chart-relative-c1. The shear chart with a relative C^1 hypothesis

Round 3 leaf, kind textbook. It serves
r3-k2-graph-decision-relative-hypothesis. It repairs a gap in
[r2-g3-shear-chart-c1-small](r2-g3-shear-chart-c1-small.md).
Program: [r3-k2-graph-shear-chart-relative-c1.totum.py](r3-k2-graph-shear-chart-relative-c1.totum.py)
(9 theorems, no `sorry`).

**Verdict: proved (claims (a) to (c)), with two corrections to the task text.**

1. The task text leaves out the offset. `Psi` covers `|r| <= 2` only if the
   offset `|r(lambda, 7/2)| <= 51/100` holds (hypothesis (A4) of the r2-g3 leaf).
   Without it the claim is false (any offset, `r` can miss `[-2, 2]`). It is
   added below as (H4), and it is a hypothesis on the data, not a free choice.
2. The hypothesis "`M (sup|e2| + ||e1||_C1 + ||e2||_C1) <= 1/12`" is
   not weaker than "`M N <= 1/12`", `N = ||e1||_C1 + ||e2||_C1`. With a C^1 norm
   that contains the sup, it is **stronger**: it implies `M N <= 1/12`
   (`the_weighted_sum_is_stronger_than_the_plain_one`). So the extra `sup|e2|`
   adds nothing, and the lemma is proved under `M N <= 1/12` alone.
   What matters is that the **derivatives** of `e2` carry the weight `M`.

The check asked for: the C^1 part is needed. A hypothesis on `M sup|e2|` alone
does not give (c). Section 6 gives an explicit counterexample.

## Joins by reading, and sources

- r2-g3-shear-chart-c1-small.md, sections 1 to 4: **read** in full. Its C^1
  bookkeeping used one `eps` for every piece; here the pieces are kept
  apart, so the constants are sharper (about `2.1 M N`).
- Mean value theorem, chain rule, inverse function theorem (implicit
  function theorem with `C^5` regularity): textbook, **used from memory**, not
  re-derived.
- The definition of the C^1 norm, `||f||_C1 = sup|f| + sup|f_l| + sup|f_j|`,
  is a **choice** made here. With a max norm, `N` is read as the sum of the
  six sups, which is at most six times the max-norm sum. The statement is
  the same in that reading.
- That the real return map satisfies the hypotheses, and what `M` and `N`
  are for it: **not shown here**; this leaf is only the chart step.
- Nothing is quoted from a paper. Nothing rests on an unread source.

## 1. The exact statement

Notation. `S^1 = R/Z`, `I0 = {|j - 7/2| <= 2/5}`, `U = S^1 x I0`. `G(l, j) =
(l + omega0(j) + e1, j + e2)`, with `e1, e2` C^5 and periodic in `l`. Write
for the sups over `U`:

    s1 = |e1|, a = |e1_l|, b = |e1_j|, s0 = |e2|, c = |e2_l|, d = |e2_j|,
    N = ||e1||_C1 + ||e2||_C1 = s1 + a + b + s0 + c + d.

Hypotheses.

- (H1) `omega0` is C^5, `|omega0'| >= 11`, `M = max_{k<=5} sup|omega0^(k)|`
  (so `M >= 11`).
- (H2) `N <= 1/100`.
- (H3) `M N <= 1/12`.
- (H4) `r(l, j) = omega0(j) + e1(l, j) - n - gamma0` with `n` an integer,
  `gamma0` real, and `|r(l, 7/2)| <= 51/100`.

**Claim.**
(a) `Psi(l, j) = (l, r)` is a C^5 diffeomorphism of `U` onto its image (the
image of the interior of `U` is open; the preimage of `|r| <= 2` lies in that
interior, see below), and the image contains `S^1 x {|r| <= 2}`; the preimage of that set is in `{|j - 7/2| <=
251/1000}`.
(b) On `|r| <= 2`, `G` maps into `U`, and `Psi G Psi^-1 = (l + gamma0 + r mod 1,
r + phi)`, `phi = F o Psi^-1`, `F = omega0(j + e2) - omega0(j) + e1(G) - e1`.
(c) `||phi||_C0 + sup|phi_l| + sup|phi_r| <= 2.1 M N <= 1/4` (so also with a max
norm).
All three need only `e in C^1` for the bounds and `C^5` for smoothness.

## 2. Chart, claim (a)

1. `r_j = omega0' + e1_j`, so `|r_j| >= 11 - b >= 10.99 >= 10`
   (`the_slope_of_r_in_j_is_at_least_ten`). `r_l = e1_l`, `|r_l| <= a`.
2. `r_j` is continuous and nonzero on the connected `I0`, so it has one sign.
   For fixed `l`, `r(l, .)` is strictly monotone, so `Psi` is injective. Its
   Jacobian is `r_j != 0`. By the inverse function theorem `Psi` is a C^5
   diffeomorphism onto an open image.
3. At an end `j = 7/2 +- 2/5`: `|r - r(l, 7/2)| >= 10 (2/5) = 4`, so by (H4)
   `r` is at least `4 - 0.51 > 2` in size, with opposite signs at the two
   ends (`the_chart_ends_reach_beyond_two`). By the intermediate value theorem
   every `|r| <= 2` is attained, for each `l`.
4. If `|r| <= 2` and `h = |j - 7/2|`, then `10 h - 51/100 <= 2`, so `h <=
   251/1000` (`the_preimage_of_abs_r_at_most_two_is_within_0_251`).

## 3. Shear form, claim (b)

For `|r| <= 2` we have `h <= 0.251`, and `|e2| <= s0 <= 1/100`, so the second
coordinate of `G` has `|j + e2 - 7/2| <= 0.261 < 2/5`: `G` maps into `U`,
and the segment `[j, j + e2]` lies in `I0`. The lifted first coordinate is
`l + omega0 + e1 = l + n + gamma0 + r` by the definition of `r`. This is
exact. Mod 1 it is `l + gamma0 + r`. The second coordinate of `Psi G` is
`r(G)`, and `r(G) - r = omega0(j + e2) - omega0(j) + e1(G) - e1 = F`.

## 4. The bounds on F (all by hand, arithmetic in the program)

Use `|omega0'|, |omega0''| <= M` on `I0`, `M >= 11`, and each of
`s1, a, b, s0, c, d` is at most `N <= 1/100`, with their **sum** at most
`N`. Write `G = (G1, G2)`; `G1_l = 1 + e1_l`, `G1_j = omega0' + e1_j`,
`G2_l = e2_l`, `G2_j = 1 + e2_j`.

- **C^0.** `|omega0(j+e2) - omega0(j)| <= M s0` (mean value theorem) and
  `|e1(G) - e1| <= 2 s1`. So `|F| <= M s0 + 2 s1 <= M N`
  (`the_c0_bound_of_F_is_m_n`; `2 s1 <= (2/11) M s1`).
- **j-derivative.**

      F_j = [omega0'(j+e2)(1 + e2_j) - omega0'(j)]
            + e1_l(G)(omega0' + e1_j) + e1_j(G)(1 + e2_j) - e1_j.

  The bracket is `[omega0'(j+e2) - omega0'(j)] + omega0'(j+e2) e2_j`, at most
  `M s0 + M d` (mean value theorem on `omega0'`, which uses `omega0''`). The
  middle term is at most `a (M + b)`. The last two are at most `b(1+d) + b`.
  Total `<= M(s0 + d) + a M + a b + 2 b + b d <= 1.001 M N`
  (`the_j_partial_of_F_is_at_most_1_001_m_n`). The step: `M N >= M (s0 + a + b +
  d)`, `M a >= 11 a`, `M b >= 11 b`, `a b <= a/100`, `b d <= b/100`.
  Note `e1_j(G) (1 + e2_j) - e1_j` is bounded piece by piece, not as a
  difference, because `G` moves `l` by the large twist.
- **l-derivative.**

      F_l = omega0'(j+e2) e2_l + e1_l(G)(1 + e1_l) + e1_j(G) e2_l - e1_l.

  So `|F_l| <= M c + a(1 + a) + b c + a <= 1.001 M N`
  (`the_lambda_partial_of_F_is_at_most_1_001_m_n`).

The term `omega0'(j+e2) e2_l` is the one that needs the **derivative of
`e2` in `l`, with weight `M`**. No bound by `M s0` can replace it (section 6).

## 5. The inverse chart and the total (claim (c))

`Psi^-1(l, r) = (l, j(l, r))`, with `j_r = 1/r_j` and `j_l = -r_l/r_j`. So
`|j_r| <= 1/10.99` and `|j_l| <= a/10.99 <= 1/1099`. Then

    phi_r = F_j j_r,   |phi_r| <= 1.001 M N / 10.99,
    phi_l = F_l + F_j j_l,   |phi_l| <= 1.001 M N (1 + 0.01/10.99).

Sum with `|phi| <= M N`: `M N (1 + 1.001/10.99 + 1.001 (1 + 0.01/10.99)) <=
2.1 M N <= 2.1/12 < 1/4`
(`the_c1_total_of_phi_is_at_most_a_quarter`). The sup of `phi` over `|r| <= 2`
is at most the sup of `F` over the preimage, which lies in `U`.

The weight `M` is not needed for every piece. In `phi_r` the term
`omega0' e2_j` is divided by `r_j ~ omega0'`, so `M` cancels there; the proof
above does not use this, and it is not claimed to be the sharp hypothesis.

## 6. The sup-only hypothesis fails

Take `omega0(j) = M j` with `M = 1000` (so (H1) holds, `|omega0'| = 1000`),
`e1 = 0`, `e2(l) = s sin(2 pi k l)`, `s = 10^-5`, `k = 158`. Then:

- `sup|e2| = 10^-5`, so `M sup|e2| = 0.01 <= 1/12`.
- `||e2||_C1 = s (1 + 2 pi k) = 0.009937 <= 1/100`, so (H2) holds. The
  six-fold hypothesis of the task text, `M (sup|e2| + ||e1||_C1 +
  ||e2||_C1)`, is `1000 (10^-5 + 0.009937) = 9.95`, far above `1/12`.
- `r = M j - n - gamma0` does not depend on `l`, so `j = (r + n + gamma0)/M`.
  `F = omega0(j+e2) - omega0(j) = M e2`. So `phi = M s sin(2 pi k l)`, and
  `sup|phi_l| = M s 2 pi k = 9.93` (program: `>= 9.9`)
  `> 1/4`
  (`a_sup_only_hypothesis_does_not_bound_the_derivative`).

So with hypotheses (H1), (H2), (H4) and `M sup|e2| <= 1/12`, the claim (c)
**fails**: the C^0 part holds, the derivative part does not. The check on
(a) and (b): they hold under (H1), (H2), (H4) alone, since they use only
`sup|e2| <= 1/100` and `|r_j| >= 10`.

A second example shows `M sup|e2|` itself is needed for C^0: `e2 = s`
constant, `omega0 = M j`, gives `phi = M s`.

(The example's `e2` depends on `l` only. It is not claimed to come from an area
preserving map. The lemma is about the chart for any `e`. Whether the real
return map has such an `e2` is not shown.)

## 7. What the relative-drift route must supply

The decision lemma has to give, on the graph chart, the single bound

    M * (||e1||_C1 + ||e2||_C1) <= 1/12,     ||e1||_C1 + ||e2||_C1 <= 1/100,

with `M` the C^5 size of the twist. In particular it must bound
`M sup|e2_l|` (the l-derivative of the drift of `j`) and not only `M sup|e2|`.
A drift estimate that is only a sup bound (note 184 s3, as quoted in r2-g3,
read there) is not enough. The route must give the `l`-derivative of `e2` at
the same size. This is a statement about the real map, **not shown here**.

## Remaining joins and open items

- Joins by reading: the mean value theorem, the inverse function theorem
  and the chain rule (textbook, memory). The program checks arithmetic
  only, with the product atoms (`M a`, `M b`, ...) and the product bounds
  `a b <= a/100` given as named steps.
- (H4) is a hypothesis on `n`, `gamma0`: whether the real map allows it is in the
  r2-g3 location leaf, not re-derived.
- The C^4 claim (d) of r2-g3 is not touched, nor the exponent 32. The C^5
  hypotheses on `e` are used only for smoothness.
- Not shown: the sharp (not M-weighted on every piece) hypothesis.
- No `sorry`.
