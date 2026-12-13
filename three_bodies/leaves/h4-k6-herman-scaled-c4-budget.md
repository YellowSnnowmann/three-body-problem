# h4-k6-herman-scaled-c4-budget: the complete analytic input to the lambda-free Herman theorem

Leaf of **k6-herman** in [LEAF_B.md](../../LEAF_B.md). Kind: new-math. Program:
[h4-k6-herman-scaled-c4-budget.chem.py](h4-k6-herman-scaled-c4-budget.chem.py).

**Verdict: proved-conditional. Strictly closed: no.** This leaf assembles the one analytic input the
lambda-free Herman route needs: the centred, `d`-uniform `C^4` smallness of the reduced return
`phi` in the scaled coordinate `x = t/d`, at the corrected threshold `5/16`, using zero flux from
[h4-k6-herman-geometric-exactness](h4-k6-herman-geometric-exactness.md) (a sibling of this round,
read here; its Claims 6.1 to 6.3 supply zero flux and density positivity). The proof of the assembly — the scale change,
the two exact derivative identities, the split budget, the zero-on-every-circle lemma, the
interpolation, and the `p0` arithmetic — is complete. What is *not* shown is the small set of named
inputs the chain consumes: the centred twist with no `1/xi` (read from
[h4-k2-graph-centered-twist](h4-k2-graph-centered-twist.md), itself conditional), the bounded scaled
drift `RD5`, the exponentially small lambda-dependent remainder `SUP_lam` (with `b0, B, C_R` **not
extracted** from the notes), zero flux (the sibling), and Herman's theorem. Eight named `sorry`
remain.

**What this leaf is not.** It is not a machine-checked proof: the inductions on the order are hand
proofs, as in the `c4` leaf, and the program checks only their recursion arithmetic and the scalar
budget. It does not re-derive the centred twist of h4-k2-graph-centered-twist; it cites it. A float
run is never used.

**Corrections against round 3 (this is a rewrite at the corrected constants).** The round-3 leaf
[r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) ran the same chain at the threshold
`29/80` with the budget `29/160 + 29/160` and used the flux-quantum `FZQ` (`|w| < 1`,
quantisation). This leaf runs at `5/16` with the budget `5/32 + 5/32`, drops the quantum entirely,
and takes zero flux from geometric exactness instead. The `29/80` pair is Herman's A.2, which needs
`lambda = 1` on all of `K_x` and is **not licensed** (see
[r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md), section 3); `5/16` is the
licensed threshold of the pair `(5, 0.154)`.

## 1. The statement

Fix unequal inner masses and the mass data of note 183. Let `num = p^3 d^(3/2)`. Put

    x = t/d in [2,5],   W^(lam, x) = d^(3/2) p^3 omega~(lam, d x),   tau^(lam, x) = tau(lam, d x)/d.

Then `omega~ = W^/num`, the section increment is `r = W^/num - n - gamma0`, and the band map is
`G(lambda, t) = (lambda + omega~, t + tau)`.

**Theorem D\* (the analytic input).** There are `p0 > 0` and `d0 > 0`, depending only on the mass
data, such that for every `0 < p <= p0` and every `d` in the exponential range
`exp(-a/p^3) <= d <= d0` the map `G` in the coordinates `(lambda, r)` has the form

    (lambda, r) -> (lambda + gamma0 + r mod 1, r + phi(lambda, r)),

with **no correction in the first slot**, and

    max over 1 <= i + j <= 4 of |d_r^i d_lam^j phi|  <=  5/16,        (Herman's M)
    sup |phi|  <=  5/32,                                               (C^0, on A_1)
    3 < x < 4 for the whole strip |r| <= 2.                            (window)

Herman's theorem at the pair `(c, C2) = (5, 0.154)` and `Gamma = 1/4` then applies, with the
threshold `5 Gamma^2 = 5/16`, and gives the separating invariant circle.

The proof is sections 3 to 12. It is complete **given** the named inputs of sections 4, 5, 7 and the
joins of section 13.

## 2. Sources and read status

**Read in full for this leaf:** [r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) (the chain
this leaf rewrites); [r3-k6-herman-c4-estimates-explicit](r3-k6-herman-c4-estimates-explicit.md)
(the `Leibniz`, composition, reciprocal and inverse inductions and the constants `A_k`); the first
half of [r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md) (the licensed pair
`(5, 0.154)`, threshold `5/16`, graph `|r| < 0.0046`); [h43-herman-normal-form](h43-herman-normal-form.md)
(the form of `G`, the one `p^-3` in `phi`); [h4-k2-graph-centered-twist](h4-k2-graph-centered-twist.md)
(the centred twist and its pole-freeness); [h4-k6-herman-geometric-exactness](h4-k6-herman-geometric-exactness.md)
(its header, sections 5 and 6: the exactness Theorem, Claims 6.1 to 6.3 for zero flux and density
positivity); [H-ROUND3.md](H-ROUND3.md) and [H-ROUND2.md](H-ROUND2.md)
(k6, G4, G6c syntheses); the chemlean [language spec](../../../chemlean/docs/specs/language.md);
[note 185](../notes/185-b-shrinking-band.md) sections 4 and 5.

**Read in part:** [r2-g4-herman-statement-read](../leaves/r2-g4-herman-statement-read.md) (the
statement of Herman 11.3 and its hypothesis (3.54)) — via the round-3 leaves, not reopened.

**Not read:** Herman's printed proof (Asterisque 144 ch. VII) — a named `sorry`; Lazzarini-Marco-Sauzin
arXiv:1507.02050 sec 3.6 — statement only, proof unread; note 184 directly; the Faa di Bruno and
inverse-function-theorem sources (textbook, quoted from memory; nothing rests on them beyond the
named calculus join).

## 3. The scale change (exact)

Put `x = t/d`, `W^ = d^(3/2) p^3 omega~`, `tau^ = tau/d`, `num = p^3 d^(3/2)`. The model twist is

    Omega^(x) = d^(3/2) Omega0(d x) = G x^(-3/2),   G = K (rho/2)^(3/2),

with **no `d`**: this is the exact identity `Omega0(t)^2 t^3 = G^2` read at `t = d x` and
multiplied through. On `[2,5]` the twist constants are `m^ = min |Omega^'| = (3/2) G 5^(-5/2)`,
`M^0 = ||Omega^||_{C^5}`; the program checks `m^ > 3G/112` and `M^0 < 13G/2`. The inverse chart
gains one factor `num` per `r`-derivative: `d_r^k T^ = num^k d_s^k U^`.

Write `W^ = a^(x) + b^(lam, x)`, where `a^` is the lambda-mean of `W^` and `b^` has lambda-mean
zero. This split is fixed here (round 3 fixed it the same way).

## 4. The centred twist bound with no negative power of `xi` (named input CT)

In the centred coordinate `x = t/d` the twist of the normal-form return map on the invariant graph
is `omega0(x) = A (d x)^(-3/2)(1 + R(x))` with `A = p^-3 K (rho Iinf/2)^(3/2)` and

    |R^(k)(x)|  <=  C (p^2 d + p^4),   k = 0, 1, ..., 5,   C free of p and d.        (CT)

There is **no** factor `1/xi` (`xi = W/q0`) and **no** factor `1/W`: the outer clock is the exact
integrable `int dpsi/W_f^2 = 2 pi (1 - e_f^2)^(-3/2)`, and each of the four corrections (energy,
eccentricity, energy root, frame clock) is `1 + O(p^4)` with the denominators `W_f >= c d` cancelling
`d` against the `O(p^4 d)` numerators. This is Theorem team of
[h4-k2-graph-centered-twist](h4-k2-graph-centered-twist.md), read in full; it is conditional there
on the pointwise slow-field facts `P1` to `P3` and the reads `CHART-ID, GRAPH, ALIGN`. **CT is a
named input here** (sorry `the_centred_twist_has_no_negative_power_of_xi`).

Consequence (the twist hypothesis `T` of the Herman step). Write `tau^(lam,x) = t_increment/d` and
`W^_x` for its `x`-derivative rate. Then `T` holds,

    |W^_x| >= mu^  and  ||W^||_{C^5} <= M^  on  T x [2,5],

as soon as `|a^ - Omega^|_{C^5} + beta <= m^/4`, where `beta` is the additive twist error
`omega0 - A(dx)^(-3/2) = O(p^2 d + p^4)` by `CT`. Since `m^` is free of `d`, this is a condition
`p <= p_T` with **p_T free of d**. The disputed `O(p^4/d)` form is *not* used: it would restrict to
`d >= p^s`, `s < 4`, and fail on the exponential range. The program checks the exponent arithmetic.

## 5. RD5 and SUP_lam (named inputs)

**RD5 (bounded scaled drift).** On `I = [5/2, 9/2]`, uniformly in `d`,

    sup |tau^| <= 1/2  and  sup |d_x^k tau^| <= K,  k = 1, ..., 5.   (RD5)

Bounded, not small. Sorry `the_scaled_drift_is_bounded_in_c5`. This is the u-profile hypothesis of
the interpolation; the lambda-mean of the drift is *not* small (flux zero fixes only its sup).

**SUP_lam (exponentially small lambda-dependent part).** The lambda-dependent part of the scaled
return map obeys

    tl + be  :=  ||d_lam tau^||_{C^3} + ||b^||_{C^5}  <=  C_R (p d)^(-B) exp(-b0/p^3),   (SUP_lam)

on the exponential range, where `b^` is the lambda-mean-free part of `W^` **with the graph error
included**. Sorry `the_lambda_dependent_part_is_exponentially_small`.

**The S4 graph-gap loss, explicit.** SUP_lam is note 185 (6). Its exponent `B` is the `F`-restoration
loss of that section; the recentring of the output graph costs `J` further derivatives, and the graph
is known only to accuracy `eps^J` (note 185 section 5, the iteration "works with graph size `eps^M`").
Hence the effective exponent of the exponential, written `B_bar`, satisfies

    B_bar  <=  B + J + 17/2,                                                (GAP)

and note 185 section 5's choice `a (B + J + 10) < b0` implies the budget condition `b0 > a(B_bar + 3/2)`
below. This is the "S4 graph-gap loss". **`b0, B, C_R` are not extracted from the notes** (round 3
records this; H-ROUND2 G6c lists "the primitives `b0, B, J` extracted from notes 52, 89, 183" as
open). The leaf therefore states the form and the condition, not the numbers.

## 6. The inductions, and the constants `A1, A2`

The four inductions are those of
[r3-k6-herman-c4-estimates-explicit](r3-k6-herman-c4-estimates-explicit.md) sections 1 to 3, read.
With the norm of join J1 there, and writing `f_k = ||f||_{C^k}`:

* **Leibniz.** `||fg||_{C^k} <= 2^k f_k g_k`. Recursion: the last two terms are absorbed for `k >= 1`.
* **Composition (Faa di Bruno).** `||f o Psi||_{C^k} <= A_k ||f||_{C^k}(1 + D_k)^k` with
  `D_k = ||DPsi||_{C^(k-1)}` and `A_0 = 1`, `A_k = 1 + 2^(k-1) A_(k-1)`. Hence
  **`A_1, A_2, A_3, A_4 = 2, 5, 21, 169`.**
* **Reciprocal.** `||1/h||_{C^k} <= R_k`, `R_0 = rho`, `R_k = rho + 4^(k-1) R_(k-1)^2 H`.
* **Inverse.** `||DPsi||_{C^3} <= D^(3)`, `D^(k) = 4 A_k K (1 + D^(k-1))^k`, `D^(0) = 8`,
  `K = 8 M R_3`.
* **Scale covariance (SC).** The proofs of h43 sections 3 to 4 and of the `c4` leaf use `p` only
  through `p^3` (the inverse chart) and one prefactor `p^-3` (`phi`). In the scaled variables they
  are the same proofs with `p^3 -> num` and `[2d,5d] -> [2,5]`. **Read, not rewritten line by line**
  (sorry `scaled_chain_is_the_d_equals_one_chain`).

**The split, and `A1, A2`.** On the strip, with `T = T(lam,r)`, `s = tau^(lam,T)`, `lam+ = lam + gamma0 + r`:

    phi = g + h2,   g = num^-1 [a^(T + s) - a^(T)],   h2 = num^-1 [b^(lam+, T + s) - b^(lam, T)].

The inverse chart gives `T_r W^_x = num`, `T_lam W^_x = -b^_lam`. Put `a1 = a^'(T+s)`, `a0 = a^'(T)`.
Then **exactly** (two identities, both checked in the program):

    d_r g     = (a1 (1 + tau^_x) - a0) / W^_x                       (no num^-1),
    num d_lam g = a1 tau^_lam - (b^_lam / W^_x)(a1 (1 + tau^_x) - a0).

The first right side equals `H1(lam, x= T)` with `H1 = [a^'(x+s) - a^'(x)]/W^_x + a^'(x+s) tau^_x/W^_x`,
a smooth `C^3` function of `(lam,x)` **bounded by a polynomial in `(M^, 1/mu^)` times `||tau^||_{C^4}`**
(the difference `a^'(x+s)-a^'(x)` is `s` times a bounded mean value; `mu^` bounds `W^_x` below).
Composing with `x = T(lam,r)` and using the composition constant `A_4 = 169` gives

    ||d_r g||_{C^3}  <=  A1 · t4,   t4 = ||tau^||_{C^4},

    A1 := 169 (1 + D_1)^4 · 16 · (M^/mu^),

with `D_1 = ||D T||_{C^3} <= 2 + B_chart` free of `p, d` (c4 leaf Lemma B'), and `16 = 2^4` the
Leibniz loss over the four orders. The second and `h2` contribute the `num^-1` part: each lam-number
of a derivative of `g` or `h2` brings one `tau^_lam` or one `b^_lam`, and each brings one `num^-1`.
Summing the strings with at least one lam number (there are `1 + 3 + 7 + 15 = 26` of length `<= 4`)
and using `A_2 = 5` for the composition with the shift map of derivative norm `D_2 = ||D(shift)||_{C^3}`,

    A2 := 169 (1 + D_2)^4 · 32 · (1 + M^/mu^).

Both are explicit polynomials in `(M^, 1/mu^, D_1, D_2)`, free of `p` and `d`. So, for the maximum
over orders `1 <= i + j <= 4`,

    max |d_r^i d_lam^j phi|  <=  A1 t4 + A2 (tl + be)/num.                          (SPLIT)

**Split lemma.** If `A2 >= 4`, `A1 t4 <= 5/32` and `A2 (tl + be) <= (5/32) num`, then (3.54) holds
at `5/16` and `be <= num/20`.

*Proof.* Immediate from SPLIT: the maximum is `<= 5/32 + 5/32 = 5/16`. And
`be <= tl + be <= (5/32) num/A2 <= (5/32) num/4 = 5 num/128 < num/20`. QED
(program: `the_split_budget_gives_the_herman_threshold_at_five_sixteenths`).

## 7. Zero flux from geometric exactness; a zero of `tau^` on every horizontal circle

**FZ (named input).** The exact reduced return `Phi` on the band satisfies `Phi^* theta - theta = dF`
with `F` (= the re-rotation angle `W`) real and single valued, on a domain containing every circle
`C_c = {x = c}`, `c in I = [5/2, 9/2]`, and its image; hence the flux between `C_c` and `Phi(C_c)`
is zero. This is [h4-k6-herman-geometric-exactness](h4-k6-herman-geometric-exactness.md), read,
Claims 6.1 and 6.2 (zero flux on every essential `C^1` loop, from the orbit-segment geometry of its
Part 4), together with Claim 6.3 (density positivity, quoted there from
[h42-area-density-and-crossing](h42-area-density-and-crossing.md)). It replaces the `FZQ`
flux-quantum of round 3 entirely: no wind number `w`, no `AP/PER/ANN` intersection package, no
`lambda = 1` on `K_x`. Since that sibling is itself conditional on the `h42` joins `J1, J2, J4, J5, J7`,
**FZ is a named input here** (sorry `zero_flux_by_geometric_exactness`).

**Lemma (a zero on every circle).** Assume FZ, `sup |tau^| <= 1/2` (RD5), and that the band density
is strictly positive (one sign): `0 < 1 + e <= 2` there. Then for every `c in I`, `tau^(., c)` has a
zero.

*Proof.* If `tau^(., c) > 0` everywhere, then `Phi(C_c)` lies in `{x > c}`: the second coordinate of
`Phi` is `x + tau^`. The region between `C_c` and `Phi(C_c)` is a nonempty open set, and the density
is `>= rho0 > 0` there (one-sign), so the flux is `>= rho0 · area > 0` (`a_one_signed_increment_has_nonzero_flux`).
This contradicts FZ. The case `< 0` is the same. The region lies in `[2,5]` because `sup |tau^| <= 1/2`.
QED. A `1`-periodic function with a zero and slope at most `L` is at most `L/2`
(`a_periodic_function_with_a_zero_is_bounded_by_half_its_slope`). Hence

    sup over T x I of |tau^|  <=  (1/2) sup |d_lam tau^|  <=  tl/2.                  (S0)

The same argument in the `r`-chart (density `a > 0`) gives `sup |phi(., c)| <= (1/2) sup |d_lam phi|`.
With `|d_lam phi| <= 5/16` from SPLIT this gives `sup |phi| <= 5/32` on `A_1` — the `C^0` control that
Herman's hypothesis (3.54) leaves out. This is the only place `|phi| <= 5/32` is used.

## 8. The interpolation bound

Pure `x`-derivatives of `tau^` are not controlled by `tl`; they follow from (S0) and RD5.

**TAY (hand).** Let `f` be `C^2` on `I` and `0 < h <= 1/2`. For `x in I` take `x' = x + h` if
`x <= 7/2`, else `x' = x - h`; then `x' in I`. Taylor to second order gives
`h |f'(x)| <= 2 sup|f| + (h^2/2) sup|f''|`, hence `|f'(x)| <= 2 sup|f|/h + h sup|f''|/2`.

**Interpolation.** Let `M_k = sup |d_x^k tau^|`. Applying TAY to `d_x^(k-1) tau^` at fixed `lam`:
`M_k <= 2 M_(k-1)/h + h M_(k+1)/2`. Fix `Y in (0,1/2]` with `M_0 <= Y^16` and put `u_k = Y^(16/2^k)`,
so `u_k^2 = u_(k-1)` and `u_k <= 1/2`. Use `h = u_k` and `M_(k+1) <= K` (RD5). By induction
`M_k <= c_k u_k` with `c_0 = 1`, `c_k = 2 c_(k-1) + K/2`. Hence

    c_1..c_4 = 2 + K/2, 4 + 3K/2, 8 + 7K/2, 16 + 15K/2,   sum = 30 + 13K.

Since `u_k <= Y` for `k <= 4`,

    M_1 + M_2 + M_3 + M_4  <=  (30 + 13 K) Y.

**`C^4` norm.** In the recursive norm of J1, `t4 = ||tau^||_{C^4}` is a sum over derivative strings of
length `<= 4`. The strings with at least one `lam` number number `1 + 3 + 7 + 15 = 26`, and each is
`<= tl`. So, with (S0) and `tl <= Y^16 <= Y`,

    t4  <=  tl/2 + (30 + 13K) Y + 26 tl  <=  (57 + 13 K) Y                  (S1)

(program: `the_c4_norm_of_the_drift_is_slaved_to_theta_lambda`).

## 9. The single budget constant, and Theorem D\*

Let `Y = 5/(32 A1 (57 + 13K))` (so `Y <= 1/2` for `A1 >= 1`, `K >= 0`) and

    eps* = min( 5/(32 A2),  Y^16 ).

**Theorem D\* (given SC, CT, F, FZ, SPLIT).** Fix `0 < p <= 1`, `0 < d <= d0 <= 1`. Assume (T),
(W) `num <= m^/16` (the window condition, d-free), RD5, and

    (E*)   tl + be <= eps* num.

(No flux-quantum condition `4 p^3 < s` is needed: with FZ taken from exactness rather than
quantisation, the density `2 pi p^2 (1 + e)` is positive on the compact band for every `p > 0`, so
the one-sign density used in section 7 is unconditional.)

Then:

* (3.54) holds on `A_1` at the threshold `5/16`: `max |d_r^i d_lam^j phi| <= 5/16` for `1 <= i + j <= 4`.
* `sup |phi| <= 5/32` on `A_1`, so `phi` is far inside the strip `|r| < 1`.
* The chart window of `|r| <= 2` lies in `3 < x < 4`.
* Zero flux holds and the graph intersection property follows (by FZ and the sibling).

*Proof.* (S0) gives `M_0 <= tl/2 <= eps* num <= Y^16` (using `num <= 1`). Then (S1) gives
`A1 t4 <= A1 (57 + 13K) Y = 5/32`, and (E*) gives `A2 (tl + be) <= (5/32) num`. The split lemma of
section 6 then gives the `5/16` bound and `be <= num/20`. Section 7 gives `sup |phi| <= 5/32`.
Section 10 gives the window. QED (program: `the_single_budget_constant_covers_both_halves`).

**What changed against round 3.** Round 3 asked `theta = ||tau^||_{C^4} <~ num` (the whole drift) at
`29/80`. `(E*)` asks it only of `d_lam tau^`, at `5/16`. The lambda-mean of the drift needs only RD5
(bounded) and nothing else: its sup is forced small by flux zero (S0), its `x`-derivatives by
interpolation (S1).

## 10. The chart window lies in `3 < x < 4`

The window `|r| <= 2` has half-width `4 num/mu^` in `x` around the periapsis section `x* = 7/2`
(the inverse chart with `W^_x >= mu^`). It lies in `[3,4]` iff `4 num/mu^ <= 1/2`, i.e.
`num <= mu^/8 = m^/16` (program: `the_window_fits_exactly_when_num_is_below_mu_hat_over_sixteen`).
Since `num = p^3 d^(3/2) <= p^3` for `d <= 1`, the condition follows from `p^3 <= m^/16`, i.e.
`p <= p_W := (3G/1792)^(1/3)`, a **d-free** number (`m^/16 > (3G/112)/16 = 3G/1792`). This is the
correction (b) of round 3: the right condition is `num <= m^/16`, not "`p^3 << d`".

## 11. An explicit d-free `p0` on the exponential range

Write `p_W = (3G/1792)^(1/3)` (window) and `p_T` (twist, `CT`); both are free of `d`. On the
exponential range `d >= exp(-a/p^3)`, with `y = p^-3`,

    (p d)^(-B_bar)  <=  p^(-B_bar) exp(a B_bar / p^3),   num = p^3 exp(-3a/(2p^3)),

so SUP_lam beats the budget `(E*)` (times `eps*`) exactly when the net exponent of `exp(y)` is negative:

    c := b0 - a (B_bar + 3/2)  >  0.                                            (C)

By GAP, note 185's `a(B + J + 10) < b0` implies (C). Put `Q = C_R/eps*` and an integer
`k >= (B_bar + 3)/3`. By `EXP`, `exp(c y) >= (c y)^(k+1)/(k+1)!`; requiring this to dominate
`Q y^k` gives `y >= (Q (k+1)!/c^(k+1))^(1/3)`. Hence

    p0 = min( 1, p_W, p_T, ( c^(k+1) / (Q (k+1)!) )^(1/3) )        (P0)

is explicit and **free of `d`** (the density one-sign carries no smallness condition, section 9).
This answers item (a) to (c) of the task with the constants
`(b0, B_bar, C_R, G, s, K, A1, A2)`, where `B_bar <= B + J + 17/2` (GAP) and `A1, A2` are the
constants of section 6. The program checks the exponent arithmetic, the `k = 3` case, and the
implication `a(B+J+10) < b0 ⟹ (C)`.

## 12. What fails, exactly

1. **`B_bar` is not extracted.** SUP_lam's `b0, B, C_R` are read only in form from note 185 (6); the
   graph-gap loss `J` of S4 is not computed. So (P0) is a formula, not a number.
2. **`CT` is conditional.** The pole-freeness of the centred twist rests on `P1` to `P3` and
   `FRAME-LON` of h4-k2-graph-centered-twist. If a `1/W` pole exists, the centred error becomes
   `O(p^4/d)` and the exponential range is lost — but no such pole was found.
3. **FZ is cited, not re-proved.** The sibling's Claims 6.1 to 6.3 are taken as given; the exactness
   itself is not re-proved here.
4. **Herman's theorem** is a `sorry`; the pair `(5, 0.154)` and threshold `5/16` are licensed only
   from the printed formulas read in r2-g4 and r3-k6-constants-rewrite.

No claim is weakened to reach these verdicts.

## 13. Joins, and named sorries

**Joins made by reading (no program checks them).** `SC` (section 6); `CT` with its pointwise facts
`P1` to `P3`, `CHART-ID`, `GRAPH`, `ALIGN` (section 4); `RD5` (section 5); `SUP_lam` with GAP
(section 5); `FZ` from the sibling's Claims 6.1 to 6.3 (section 7); Herman (`H`, section 1); the density one-sign;
`SPLIT` and the four inductions (section 6); the norm convention J1; Faa di Bruno, the inverse
function theorem and the implicit function theorem (textbook, quoted).

**Named sorries** (listed by `--sorries`): `scaled_chain_is_the_d_equals_one_chain` (SC);
`the_centred_twist_has_no_negative_power_of_xi` (CT); `the_scaled_drift_is_bounded_in_c5` (RD5);
`the_lambda_dependent_part_is_exponentially_small` (SUP_lam); `zero_flux_by_geometric_exactness` (FZ);
`herman_theorem_replacement_pair_5_0_154` (H); `exponential_beats_powers` (EXP);
`split_composition_bounds` (SPLIT).

**What is proved outright here:** the scale covariance identities; the twist and window constants;
the two exact derivative identities of the split; `A_1..A_4 = 2, 5, 21, 169` and the reciprocal and
inverse recursions; the split lemma at `5/32 + 5/32 -> 5/16`; the zero-on-every-circle step and (S0);
the interpolation recursion and (S1); the single constant `eps*`; the exponent arithmetic of (C) and
(P0); GAP.

## 14. Strict closure

**No.** Eight named `sorry` and read-only joins remain: `SC`, `CT` (with its `P1` to `P3`), `RD5`,
`SUP_lam`, `FZ`, `H`, `EXP`, `SPLIT`. The lambda-free route removes the `WIND` quantum, the
`AP/PER/ANN` intersection package, the `lambda = 1` on `K_x` and the uniqueness assertion — but the
remaining inputs are genuine. Under the strict rule (a second agent checks the whole argument sound,
no `sorry`, no read-only join, no open reduction, no missing case) this leaf is **not closed**. What
it does show is that, **given** the named inputs, the centred `C^4` budget of the lambda-free Herman
step is `5/16`, with `sup |phi| <= 5/32`, the window in `3 < x < 4`, and an explicit d-free `p0` on
the exponential range — the complete analytic input to the lambda-free theorem.

## 15. Checks run

```
uv run chemlean three_bodies/leaves/h4-k6-herman-scaled-c4-budget.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-scaled-c4-budget.chem.py
```

Result: `not finished (42 theorems; resting 9 on sorry, 27 on assumptions)`. The `9 on sorry` are the
eight named `sorry` of section 13 plus the collecting theorem. `--sorries` lists exactly
`scaled_chain_is_the_d_equals_one_chain`, `the_centred_twist_has_no_negative_power_of_xi`,
`the_scaled_drift_is_bounded_in_c5`, `the_lambda_dependent_part_is_exponentially_small`,
`zero_flux_by_geometric_exactness`, `herman_theorem_replacement_pair_5_0_154`,
`exponential_beats_powers`, `split_composition_bounds`. `ruff format --check` passes on the program.
No float run is used. No file other than this `.md` and its `.chem.py` was written; no round-1/2/3
leaf was edited.
