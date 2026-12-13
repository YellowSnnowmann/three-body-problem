# r2-g6c. H64: one choice of exponential width

Lemma `r2-g6c-h64-width-exponent-choice`. Round 2, serves H64 of
[LEAF_B.md](../../LEAF_B.md), kind reduction. Source: section 5 of
[note 185](../notes/185-b-shrinking-band.md).
Checks: [r2-g6c-h64-width-exponent-choice.chem.py](r2-g6c-h64-width-exponent-choice.chem.py).

**Status: proved-conditional.** The bookkeeping is shown. It rests on seven
inputs I1 to I7 (section 2), taken from notes 183 to 185 and not derived
here. One of them, I2, is disputed by a sibling leaf (section 6). The
statement needs four repairs (section 5). The program checks scalar
arithmetic only. No dynamical estimate is proved.

## 1. Sources and joins made by reading

Sources.

* Note 185 sections 1 to 5: **read, in full.** Section 5 is the text under
  study. Sections 3 and 4 give (3), (4), (5), (6).
* Note 184 sections 3 to 5: **read.** Graph iteration, zero threshold, circle.
* [h41-graph-transform-gap](h41-graph-transform-gap.md) sections 1, 6:
  **read, the lines on the exponent 65.** [r2-g2-graph-transform-d-dependent-constants](r2-g2-graph-transform-d-dependent-constants.md)
  sections 1, 2: **read.** They give the gap `kappa d^a3 p^5`.
* [r2-g2-scaled-secular-d-powers](r2-g2-scaled-secular-d-powers.md) section 5
  and [r2-g2-joint-regime-d-equals-p-to-s](r2-g2-joint-regime-d-equals-p-to-s.md)
  section 5: **read.** Section 5 of the second already checks the exponential
  arithmetic of section 3 below. I redo it here in my own file.
* The invariant circle theorem as used in note 184: **not reopened.** Its
  status is stated there and in the h43 leaves. A theorem only quoted, and
  nothing here rests on it beyond the input I6.
* No paper was read for this leaf.

Joins that no program checks: the inputs I1 to I7 of section 2, and the
reading of "scaled" in the statement (section 4, item U).

A float run is used nowhere.

## 2. What is taken as input

Write `eps = p d`, `0 < p <= 1`, `0 < d <= 1`, `q = 1/p`. Every input is
read from the notes. None is derived here.

* **I1.** (1) of note 185: `F = O(exp(-b0/p^3) xi^3)` with `n_D`
  derivatives on smaller domains. So `b0 = b0(n_D)` and `n_D` is the largest
  derivative count used below (nine, plus the counts of coordinate changes).
* **I2.** (5): `p^3 omega = (K/I^3)(rho/(2D))^(3/2) (1 + O(p^4))` in C^8 in
  `(j,z)`, uniformly in `d`. It gives `omega ~ p^-3 d^(-3/2)` and the
  nonvanishing `j` slope.
* **I3.** (6): the lifted return map with and without `F` differ in C^8 by
  `C eps^(-B) exp(-b0/p^3)`. The number `B` is fixed by derivative counts and
  by the `eps^-3` size of the unperturbed field. The (j,z) equations do not
  depend on `lambda` and the `lambda` equation is driven by them, so the
  system is triangular and no `exp(period)` enters.
* **I4.** The graph iteration, zero threshold and tube entry of note 184
  with `eps` for `p`: gap `kappa d^a3 p^5` with `a3` in `{0,1}`, shear
  `F - id = O(eps^9)`, `D' = O(eps^12)`, quadratic remainder `O(eps^12)`,
  eigenbasis change `P` with `|P|, |P^-1| <= eps^(-c_P)`.
* **I5.** Area density `2 pi p^2 d` on the approximate graph. All
  coordinates in the primitive cost fixed powers `eps^(-c_prim)`.
* **I6.** The invariant circle theorem needs a `C^4`-small `phi` in the chart
  `(lambda, r)`, with an absolute smallness threshold.
* **I7.** A window of the finite-window argument holds at most `p^-k`
  circuits, `k` fixed. One circuit moves `t` by `O(p^-5 exp(-b0/p^3))`.

## 3. The proof, given I1 to I7

### 3.1 Every power of p and d is a power of eps

For `p, d` in `(0,1]` the program shows:

* `p^5 >= eps^5`, `d p^5 >= eps^6`, `p^2 d >= eps^3`,
* `1/d <= 1/eps`, and `p^-3 d^(-3/2) <= eps^-3`,
* `eps^12 * eps^-3 = eps^9`.

So a gap `kappa d^a3 p^5` is at least `kappa eps^(5+a3)`, the area density is
at least `eps^3`, and any inverse power of `p` or `d` is an inverse power of
`eps`. The positive powers go the other way and are never used as upper
bounds. This is why note 185 may say "absorbing fixed powers of p": the
absorbing is by monotone powers of `eps`, and costs no more than the sum of
the exponents.

### 3.2 The conditions that do not involve J

* **(i) gaps against the shear.** `eps^9 <= p^4 * (gap/kappa)` for `a3 = 0`
  and for `a3 = 1` (two theorems). So the shear is a factor `p^4` below the
  gap, for every `d` in `(0,1]`. The note writes the gap as `kappa p^5`.
  With `a3 = 1` it is `kappa d p^5`. The conclusion is the same. It would
  fail only if `a3 >= 9` (then `p^4 d^(9-a3)` need not be small). I4 gives
  `a3 <= 1`.
* **(iii) zero-threshold sum.** Per node the base error is `O(eps^9)|w_j|`
  and `|w_j| <= C exp(-kappa_2 gap min(j, n-j))`. The sum over `j` is bounded
  by the geometric sum `1/(1-r)` with `1 - r ~ kappa_2 gap`, for **every**
  `n`. The program shows the induction step. So the base error is
  `O(eps^9 / (d^a3 p^5)) = O(p^4 d^(9-a3))`, free of the segment length
  and of the orbit. That is what "uniform in segment length" means.
* **The circle location.** The strip `|r| <= 2` has width `4/omega_j` in
  `j`, about `p^3 d^(3/2)`. It is below one half for small `p`, whatever `d`
  is. So the circle fits in `[3,4]` of `j`, near `7/2`. This uses the
  leading term of I2 and `omega` large, not any power of `J`.

### 3.3 The conditions that fix J

Each requirement has the form "an error built from the `F`-part is at most
`c eps^n_i`", with `n_i` a finite integer made of named losses:

| Req. | Needs | `n_i` |
|---|---|---|
| R1 graph iteration | scaled zero error `<= o(gap * eps^M)`, `M > 12` | `M + 5 + a3 + 12 + c_P` |
| R2 area and circle | graph distance in `(lambda,t,z)` small against `eps^(3+c_prim)` and the `C^4` threshold | enters through `M` (below) |
| R3 base increments | `F`-part of one circuit of the base, summed with factor `1/gap` | `5 + a3 + c_base` |
| R4 tube entry | `F`-error at the entry nodes, times `p^-5 log(1/eps)` nodes | `5 + a3 + 1` |
| R5 windows | drift over `p^-k` circuits is below `d` | none beyond `a < b0` (3.4) |

R1: the scaled coordinate is the displacement over `eps^12`, so the unscaled
`F`-error must be `eps^12` smaller (program: `the_unscaling_...`), and the
change of basis `P` adds `c_P`. R2: five `t`-derivatives of the graph cost
`eps^-60` (the exponent 65 of h41 is 5 for the fixed-point size and 60 here),
`P` adds `c_P + 5`, so the surface is within `eps^(M-48-c_P-5)` of `z_*` at
best, and `eps^(M-60-c_P-5)` if `y` is not scaled. Take the worse. Then
`M` is the least integer with `M > 12`, `M - 65 - c_P >= 3 + c_prim + 1`, and
the `C^4` smallness. Call it `M_0`. Then

    J_0 = max( M_0 + 17 + a3 + c_P,  5 + a3 + c_base,  c_circ ),

where `c_circ` is the finite power that `omega` (size `eps^-3`), four
derivatives and the chart cost in `phi`. Every number in `J_0` is a fixed
integer, since it is a sum of derivative counts (at most nine), the exponents
`3` of `omega`, `12` of the scaling, `5` of the gap, `a3`, `c_P`, `c_prim`.
None depends on the orbit, on the crossing length, on `p` or `d`. A larger
`J` covers every smaller requirement (`eps^J <= eps^n` for `J >= n`, one
theorem).

**The order of choice has no cycle.**

    n_D  ->  b0  ->  B   and   M_0  ->  J_0  ->  J  ->  a.

`n_D` is fixed by the theorems used (the C^8, C^6, C^4 counts). `B` depends
on `n_D` and `omega`, not on `J` (I3). `M_0` depends on the losses, not on
`J` or `a`. `J` is any integer above `J_0`. Only then is `a` chosen.

### 3.4 The choice of a

Let `m = B + J`, `L = log q <= q`, `log(1/d) <= a q^3`, so
`log(1/eps) <= L + a q^3`. For `p` small, `10 a q^2 >= m`. Then (program)

    m L <= 10 a q^3,    m log(1/eps) <= a (m+10) q^3,
    m log(1/eps) - b0 q^3 <= -(b0 - a(m+10)) q^3 < 0.

So `eps^(-B-J) exp(-b0/p^3) <= exp(-(b0 - a(B+J+10))/p^3)`. With
`a(B+J+10) < b0` this is `o(1)` uniformly in `d`, faster than every power of
`p`. Hence (6) is `o(eps^J)`, and the same for any fixed extra power of `p`
or `d` times it. This is the claim of note 185. Note that `a(B+J) < b0` is
enough; the 10 only buys the margin `b0 - a(B+J+10) > 0` to absorb powers.

The drift of R5: with `k L <= a q^3` and `b0 >= 2a` (true, since
`b0 > a(B+J+10)`), `p^-k exp(-b0/p^3) <= d exp(-(b0-2a)/p^3)`. So a
polynomial number of circuits moves `t` by `o(d)`. (program)

Correction found in round 2 review. The program theorem above drops the
factor `eps^-B` of I3, which the drift also carries. The drift per window is
`p^-(k+5) C eps^-B exp(-b0/p^3)`, and divided by `d` it is at most
`C eps^-(B+k+6) exp(-b0/p^3)`, because `p^-(k+5)`, `d^-1` and `eps^-B` multiply to at most
the matching power of `eps^-1` (hand step, `p, d <= 1`). The exponential
choice above with `m = B+k+6` then gives `o(1)` provided `a(B+k+16) < b0`.
This follows from `a(B+J+10) < b0` only if `J >= k+6`. So `J_0` must also
satisfy `J_0 >= k+6` (k from I7). The statement is repaired accordingly in
section 4. The sentence "b0 >= 2a suffices" above is true only for the
`exp(-b0/p^3)` factor alone and is not the full drift bound.

## 4. The statement, read precisely

**Statement S (corrected).** Assume I1 to I7. There are integers `n_D`, `B`,
`M_0`, `J_0` (with `J_0 >= k+6`, `k` of I7), independent of the orbit, of the length of a crossing and of
`(p,d)`, such that for every integer `J > J_0` and every `a > 0` with
`a(B+J+10) < b0`, there are `p_0, d_0 > 0` for which, if `0 < p < p_0` and
`exp(-a/p^3) <= d <= d_0`:

1. the F-error (6) is `o(eps^J)` uniformly in `d`;
2. the gap condition (i), the graph iteration R1, the area and circle
   conditions R2 and the base error R3 hold on the band;
3. the circle exists in the strip near `j = 7/2`.

Item U (units). The note writes "scaled tube `eps^M`" and "error at zero
`o(eps^(M+5))`" without saying whether the error is the scaled or the
unscaled one. I take the scaled one and add 12, which is the safe side:
a larger `J` is allowed by the statement.

## 5. What was wrong or loose in the statement

1. **The list is not "finite and independent" by itself.** It is finite
   only given the order of choice of 3.3, which the note leaves implicit.
   With `B` allowed to depend on `J` the statement would be circular.
   I3 says it does not. That is an input, not a proof.
2. **The gap is `kappa d^a3 p^5`**, not `kappa p^5`, per
   r2-g2-graph-transform-d-dependent-constants. Condition (i) survives.
3. **The scaling adds 12 powers** to the exponent in R1 and costs 60 in R2.
   Neither appears in the statement of note 185 section 5, which says only
   "a finite lower bound". This is only a count; it makes `J_0` larger and
   it makes nothing false.
4. **The statement hides a hypothesis, I2.** Without it there is no lower
   bound on `omega'` and no circle (section 6).
5. **The `(i)` shear is `eps^9` only if the frequency C^8 norm is `O(eps^-3)`.**
   This is (5) read with `d <= 1` (program: `p^-3 d^(-3/2) <= eps^-3`).

## 6. The open point: I2 against the sibling leaf

[r2-g2-scaled-secular-d-powers](r2-g2-scaled-secular-d-powers.md) section 5
has a float run (evidence, not proof) that the relative error of (5) is
`O(p^4/d)` at a generic section angle, not `O(p^4)`. It did not read note 185
section 3. The note's argument for `O(p^4)` is its replacement of `q_0` by
`q_f` and its bound `O(p^4 d)` on the change of the numerator. I did not
re-derive either side.

What this means for H64. If the relative error is `O(p^4/d)` then for
`d <= p^4` the leading term of (5) no longer dominates. Then:

* the `j` slope of `omega` is not shown nonzero, so there is no twist and no
  circle in the region `exp(-a/p^3) <= d <= p^4`, which is most of the range;
* the C^8 size of `omega` may be larger than `eps^-3`, changing `c_circ` and
  the claim `eps^9` in (i). It remains a power of `eps` only if the
  excess is a power of `p^4/d`, which is at most `eps^-5`. I did not check
  that the derivatives keep this form.

So Statement S is **true if I2 holds as written**, and its conclusion fails
or is unknown otherwise. I do not decide I2 here.

## 7. Open items and sorries

The program lists seven `sorry` (I1 to I7). The ranked ones:

1. **I2** (twist with `O(p^4)` or `O(p^4/d)` in C^8). Decides whether the
   circle exists for small `d`.
2. **I3** (the F-error in C^8 with a fixed `B` and no `exp(period)`).
   Triangular structure is argued in note 185 and here; the Gronwall step
   and the scaling of the lift are read, not shown.
3. **I1**, with the loss of `b0` per derivative and per domain. Only `b0 > 0`
   is needed, but it must be fixed before `B` and `J`.
4. **c_P, c_prim, c_base, c_circ**: named integers, not computed. A value for
   `a` (needed for effectivity D2) needs them. **This lemma does not give an
   explicit `a`.** It gives the order of choice and the inequality
   `a < b0/(B+J+10)`.
5. **I4 to I7**, read.

Checked by program (14 theorems, one carrying the seven sorries): the powers
of `eps`, the gap against the shear for `a3` in `{0,1}`, the geometric sum
step, `eps^J <= eps^n`, the unscaling by 12, the exponential choice and the
drift. Run `uv run chemlean` and `--sorries` on the file.
