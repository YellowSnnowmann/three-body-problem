# r3-k2-graph-exp-threshold-arithmetic. The thresholds of the graph-exp lemma

Round 3 leaf, kind computation. It serves `r3-k2-graph-exp-small-drift-in-nf-chart`.
Program: [r3-k2-graph-exp-threshold-arithmetic.chem.py](r3-k2-graph-exp-threshold-arithmetic.chem.py)
(13 theorems, one `sorry`: `exp(y) >= y^N/N!`, textbook, shown by hand in section 3).

**Verdict: proved-conditional.** Parts (i) and (ii) are proved. Part (iii):
sufficiency ("`a < b0/49` gives the C^4 bound") is proved. The "only if" is
**not a theorem**: the hypotheses are upper bounds, so necessity holds only
for the method, or if `M` and `eps` attain their bounds (S4, a hand join).
Everything is conditional on S1, the form `K exp(-(b0-a)/p^3)` of the drift,
which is not what h64 gives (it gives `eps^-B exp(-b0/p^3)` with `eps`
tied to `d`; see section 5). The cutoff `a = b0/(B+J+11)`
does **not** always satisfy it. The exact condition is `B + J > 38`, strict.
Reading the task as `B+J+11 >= 49` is one step too weak: at `B+J+11 = 49`
the net exponent is zero and the power of `p` is not beaten. The only
unproved piece is the textbook inequality for `exp`.

## Joins by reading, and sources

- **S1. The form of the hypotheses.** The task text gives the drift as
  `K exp(-(b0-a)/p^3)` and the twist as `C p^-m d^(-3/2)`. I took both as
  given. **Joined by reading, not derived here.** Where the `-a` in
  `b0 - a` comes from is not shown in the task. See section 5.
- **S2. The exponent 32** of the C^4 claim is `2k^2` at `k = 4`. Source:
  [r2-g3-shear-chart-c1-small](r2-g3-shear-chart-c1-small.md), sections 5
  and 7, **read**. The exponent is crude and comes from Faa di Bruno from
  memory in that leaf. Nothing here improves it.
- **S3. The cutoff `a = b0/(B+J+11)`** and the condition `a(B+J+10) < b0`.
  Source: [r2-g6c-h64-width-exponent-choice](r2-g6c-h64-width-exponent-choice.md),
  sections 3.4 and 4, **read in part** (lines 125 to 180 only). `B`, `J`,
  `b0` are fixed integers and a constant there, with `J > J_0 >= k + 6`.
  Their values are not extracted from the notes (ROUND2 open item).
- **S4. The twist size** `M <= C p^-m d^(-3/2)`. Source: section 6 of the
  shear leaf (**read**); the audit note there says the sizing for all five
  derivatives is itself a hand join.
- `exp(y) >= y^N/N!` for `y >= 0`: textbook, a `sorry` in the program.
- The constants `C_4` of the Faa di Bruno step are unspecified in the source.
  Here they sit in `C`. Nothing rests on their value.

## 1. Setting

Put `y = p^-3 > 0`. The hypotheses (S1) are, for `d` in the range
`d >= exp(-a y)`:

    M <= C p^-m d^(-3/2),       eps <= K exp(-(b0 - a) y).

The shear leaf needs `M eps <= 1/12` (C^0 and C^1) and `C_4 M^32 eps <= 1/4`
(C^4). `a`, `b0`, `C`, `K`, `m` are positive constants (`m >= 0`). Folding
a possible `p^-c` into `m` covers the `c` in the task.

## 2. Part (i)

`a = b0/N`, `N = B + J + 11`. Since `B, J > 0`, `N > 11 > 5/2`, so
`a < 2 b0/5`. This is `i_the_cutoff_is_below_two_fifths_of_b0`. Also
`b0 - a > 3a/2` is the same as `b0 > 5a/2`, that is `a < 2 b0/5`
(`i_equivalence_of_the_two_forms_of_the_c1_condition`). **Proved.**

## 3. Part (ii)

**Claim.** Let `a < 2 b0/5`. For all `K, C, m >= 0` there is `p* > 0` such
that for `0 < p < p*` and every `d >= exp(-a/p^3)`:
`C p^-m d^(-3/2) exp(-(b0-a)/p^3) K <= 1/12`.

**Proof.**

1. *Monotone in `d`.* The map `d -> d^(-3/2)` decreases on `d > 0`. So for
   `d >= exp(-a y)`, `d^(-3/2) <= exp(3 a y / 2)`. In logs: `log d >= -a y`
   gives `-(3/2) log d <= 3 a y / 2`
   (`ii_the_floor_in_d_bounds_the_power_of_d`). No upper bound on `d` is
   used.
2. *Net exponent.* The quantity is at most
   `C K y^(m/3) exp(-(b0 - a - 3a/2) y) = C K y^(m/3) exp(-delta y)` with
   `delta = b0 - 5a/2 > 0` (`ii_the_net_exponent_is_b0_minus_five_halves_a`
   and part (i)). This is where `a < 2 b0/5` is exactly the condition.
3. *Exp beats powers.* Take an integer `N0 > m/3`, `N0 >= 1`, and put
   `g = N0 - m/3 > 0`. For `y >= 0`, `exp(delta y) = sum (delta y)^k/k!`
   has only positive terms, so `exp(delta y) >= (delta y)^N0 / N0!`. This
   is the `sorry` (textbook, and the series argument is the proof).
   Hence the quantity is at most
   `Q0 y^(-g)` with `Q0 = C K N0! delta^(-N0)`.
4. *The threshold.* `Q0 y^(-g) <= 1/12` when `y^g >= 12 Q0`
   (`ii_once_the_gap_in_powers_is_positive_the_bound_is_below_one_twelfth`).
   So `p* = min(1, (12 Q0)^(-1/(3g)))` works. Explicit in `K, C, m, a, b0`.
   `d` does not appear in `p*`. **Proved**, modulo the one textbook step.

**The same proof with the power `N` of `M`.** If the left side is
`C4 (C p^-m d^(-3/2))^N K exp(-(b0-a) y)` then the net exponent is
`delta_N = b0 - a - N(3a/2)` and the prefactor power is `y^(N m/3)`.
Steps 1 to 4 go through whenever `delta_N > 0`, with `p*` as above (with
`m` replaced by `N m` and `C` by `C4 C^N`). If `delta_N <= 0` there is no
`p*` in general (section 4). `N = 1` is part (ii). `N = 32` is part (iii).

## 4. Part (iii) and the verdict on the cutoff

For `N = 32`: `delta_32 = (b0 - a) - 32 (3a/2) = b0 - 49 a`
(`iii_the_net_exponent_at_the_c4_power_is_b0_minus_49a`). So

> the C^4 smallness `C4 M^32 eps <= 1/4` holds for all `d >= exp(-a/p^3)`
> and small `p` **if** `a < b0/49` (strict).
> `iii_the_c4_condition_is_a_below_b0_over_49`.

**Necessity of strictness.** At `a = b0/49` the factor is
`C K y^(32 m/3) exp(0) = C K p^(-32 m)`. For `m > 0` this blows up. For
`m = 0` it is a constant `C K`, not `<= 1/4` for every `K`. The worst `d`
(`d = exp(-a y)`) makes the bound attained when the twist estimate is sharp,
which (S4) says it is (`M ~ p^-3 d^(-3/2)`, so `m = 3` in fact). So with
`m = 3` the product grows like `p^-96` at `a = b0/49`. For `a > b0/49` it
grows like `exp((49a - b0)/p^3)`.

**The cutoff `a = b0/(B+J+11)`.** With `b0 = N a`,
`b0 - 49 a = (N - 49) a`, positive iff `N > 49`
(`iii_the_cutoff_meets_the_c4_condition_iff_N_exceeds_49`). In `B, J`:

    a = b0/(B+J+11) satisfies a < b0/49   iff   B + J > 38.

(`iii_the_condition_in_B_and_J_is_B_plus_J_above_38`, and the converse
`iii_the_condition_fails_for_B_plus_J_at_most_38`). So the answer to
"is `B+J+11 >= 49`" is: **it must be `> 49`**, and it is **not implied** by
anything in the read sources. `J > J_0 >= k + 6` gives only `J >= k + 7`.
`B = 9m + B2` is not extracted. If `B + J <= 38` the cutoff fails for C^4,
and the proof of the C^4 claim breaks at the floor `d = exp(-a/p^3)`: the
bound `M^32 eps` is then not small. This is the failure of the *method*;
it is not shown that the claim itself is false.

**Extra condition on `J` (and the repair).** State it as one of:

- (R1) require `B + J > 38`, which is a lower bound on `J` of `39 - B` if
  `B < 39`, no condition if `B >= 39`. Since the order of choice is
  `... J_0 -> J -> a` (S3) and any `J > J_0` is allowed, **this is free**:
  take `J >= max(J_0 + 1, 39)`. It changes no earlier choice.
- (R2) keep `J`, and choose the cutoff `a = b0/max(B+J+11, 50)`, or simply
  `a = b0/(B+J+50)`. This still satisfies `a(B+J+10) < b0` (so S3's
  condition and the drift bounds of section 3.4 there are unharmed), and
  `a < b0/49`. The cost: a smaller `a` means a larger floor
  `exp(-a/p^3)` for `d`, so a smaller d-range. Whether the downstream
  statements (the radial-maximum corollary `> (c1/5) p^-2 exp(a/p^3)` of
  h64) lose anything is **not checked here**.

R1 is cleaner. Note that R1 is the same as the shear leaf's own remark that
C^4 needs `J >= 32 c + ...`: here the `32` is paid in the exponent of `a`
rather than in `J`, and the two are the same price seen from two sides.

## 5. A variant to watch (not in the task)

The note-185 drift carries `eps^-B` as well (h64 section 3.4, its round 2
correction). On the floor `d^-B <= exp(aB y)`. If the hypothesis (S1) is
really `K exp(-b0 y) d^-B` (and not the form with `b0 - a`), the loss per
factor is `(B+1) a` and the C^4 net exponent is
`b0 - (B+1) a - 48 a`. With `b0 = (B+J+11) a` this is `(J - 38) a`
(`iii_variant_with_d_to_the_minus_B_the_condition_is_J_above_38`). Then the
condition is **`J > 38`** itself, not `B + J > 38`, and R1 becomes
`J >= 39`; R2 becomes `a < b0/(B+49)`. The C^1
case then needs `b0 - (B+1)a > 3a/2`, i.e. `(B+J+11) - (B+1) = J + 10 > 3/2`,
which holds. So the C^1 part is safe in both readings and the C^4
part needs `J > 38`. I do not know which reading S1 is; the task text
says `b0 - a`. This is a hand join. The safest choice is `J >= 39` and
`B+J >= 39` together, which covers both.

## 6. What is and is not shown

| step | status |
|---|---|
| (i) `a < 2 b0/5` | proved (program) |
| (ii) existence and form of `p*` | proved (program, plus textbook `exp` bound) |
| (ii) `exp(y) >= y^N/N!` | `sorry`, textbook, proof in one line above |
| (iii) `a < b0/49` implies `C4 M^32 eps <= 1/4` | proved (program, plus the textbook `exp` bound) |
| (iii) converse (necessity) | method only; needs sharp `M`, `eps` (hand join S4) |
| `a = b0/(B+J+11)` meets it | iff `B+J > 38`; **not implied** by the sources |
| the value of `B`, `J`, `b0` | not extracted (open) |
| the exponent 32 | crude, from the shear leaf; improving it lowers 49 |

If the Faa di Bruno exponent is improved from `32` to `E`, the condition
becomes `a < b0/(1 + 3E/2)`. For example `E = 28` gives `b0/43`. The check is `B+J+11 > 1 + 3E/2`.

## Run

    uv run chemlean three_bodies/leaves/r3-k2-graph-exp-threshold-arithmetic.chem.py
    uv run chemlean --sorries three_bodies/leaves/r3-k2-graph-exp-threshold-arithmetic.chem.py

The first reports one theorem resting on a `sorry` (`exp(x) >= x^N/N!`).
