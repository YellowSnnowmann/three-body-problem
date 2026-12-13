# Lemma h4-k1-data-h41-survival (second pass)

**Status: reduced (conditional). Not closed. `strict_closed = false`.**

Second pass over the first attempt on this leaf, not a repeat of it. The first attempt asked
whether H41, H44 and H64 survive the corrected `p^4` displacement of the near-identity chart
change. Its central answers hold and are kept: the graph-transform factor survives, the A6/F4
line is untouched, H64's width exponent survives. Its verdict accounting was wrong in three
places and its H44 verdict was mislabelled; this pass fixes those and adds the invariance and
the sharp obstruction that make the answers independent of the exact `p`-loss.

The results, in one line each:

- **Invariance.** The correction is a pure `p`-power defect. Write it as a change of the
  *p-loss* `w` of the weight-`a` remainder (`Z_a = O(p^(a-w))`): the old claim had
  `w = 3`, the corrected S4a' has `w = 5`. The contract's `(D)` normalises the field at
  a *contract order* `n`, and neither `n` nor the `d`-offset `b0 = beta0 + 27 beta1 + 27` sees
  `w`; `w` enters only through `weight = order + w`. Hence the contract order
  `n = N + 27` and the offset `b0 = 36` are the same for `w = 3` and `w = 5`; only the
  averaging **weight** moves, `a = N + 32`. (The first attempt wrote this as "the averaging
  order `n = N + 32`", conflating the weight `a` with the order `n`; the program prints both.)
- **Factor 1** `(4C/kappa_0) d^(-B_N) p^(N-5)` **survives**: `d`-slope `a3 + b5 = 36`,
  `p`-exponent `N - 5`, both unchanged, because neither mentions `w`.
- **Factor 2** the A6/F4 line `p^4 <= c kappa_0 d^(b2)` is **unchanged**, `b2 in [5/2, 3]` (the
  contract's interval; the leaf's two admissible values `3` and `5/2` are its endpoints). Its
  `p^4` is `p^9/p^5` (the shear of the `lambda` shift over the contraction margin), a different
  row from the displacement's `p^7/p^3`. The correction does not enter A2 or `b2`.
- **H41 closes conditionally on the full contract sorry set** `{S4a', H21, H1, H2, NF_freq,
  NF_slow, KAPPA_o1}`, not on `{S4a', H1, H2, H21}` alone. H41'(D) needs NF_freq/NF_slow; A3
  and the A6 threshold need KAPPA_o1. The correction adds no new sorry and removes none.
- **H44 survives, via route B.** Its route A (pull the invariant tube back through the chart
  change) is impossible, and the **sharp** failing inequality is `p^(M-4) >= C` (with `C` the
  fixed `d`-free sup constant), visible already in `C^0` (the chart change's sup displacement is
  `C p^4`, free of `d`), not the first attempt's weaker `C^9` form `p^(M-4) >= C d^-9`. The left
  side tends to `0` as `p -> 0`, so route A fails for every sufficiently small `p`. But H44 does
  not use route A: route B pulls back only the
  two traverse ends through the energy identity, whose budget (`p^4 xi^3`) contains no
  `||Phi~_n - id||` term, so the correction does not touch it. H44 is conditional on H64
  (`J-conj`), for its own pre-existing reasons.
- **H64's width exponent** `a(B - 3/2) < b0` **survives**, uncoupled from the correction.

## Joins made by reading (no program checks these)

- **J1 (factor coefficient).** The contract writes the graph-transform factor as
  `(4C/kappa_0) d^{-B_N} p^{N-5}`; `h41-graph-transform-gap` derives the `C^5` ball radius as
  `rho_* = (2C/kappa) p^{N-5}`. Only the exponents are tested; the `2 -> 4` constant is read.
- **J2 (`d^-9` is a Cauchy count).** That the `d^-9` in both `Z_a` and `Phi~_n` comes from the
  `tau`/`theta` polydisc radii of order `d`, so it is a `d`-slope and not a `p`-power, is read
  from `h4-k1-data-cart-s4a` and `h4-k1-data-contract-correct`.
- **J3 (the two `p^4` rows).** That A6/F4's `p^4` is the shear ratio `p^9/p^5` and the
  displacement is `p^7/p^3` (equivalently the `C`-displacement `p^6` over the `v`-chart `p^2`)
  is read from `r2-g2-corrected-interface-contract` (A2/A6 rows) and
  `h4-k1-data-contract-correct`; the program only checks the two exponents agree.
- **J4 (chart-change sup is `d`-free).** That the completed near-identity map has sup bound
  `C p^4` free of `d`, and its `C^9` norm is the same times `d^-9`, is read from
  `h4-k1-data-cart-s4a` section 5.
- **J5 (route B budget).** That route B's largest error is the mean tide `<Psi>/p^2 = O(p^4
  xi^3)`, free of `d` and of the chart change's constant, is read from `r3-k4-cnew-h4-pullback`
  sections 2 to 4.
- **J6 (H64's `B`, `J`, `b0`).** That `B = 3 + (fixed)` and the width conditions come from the
  `F`-perturbation, an object distinct from `Z_a`, is read from
  `h4-k3-twist-forced-action-tail` section 8.

## 1. The input: the accepted corrected S4a'

The round-4 computation fixes the two clauses of S4a that were false (round-4 sources, all read):

- `h4-k1-data-cart-s4a`: the contract chart divides the reduced action by `p^2` (`u_j = b_j/p^2`,
  `v = (C - sigma p)/p^2`, `t_I = (I-1)/p^2`), the chi clock costs `p^-3`, so the weight-`a`
  remainder loses five powers, `Z_a = O(p^{a-5})`, and the near-identity map that really occurs
  has a `p^4` sup displacement, not `p^6`.
- `h4-k1-data-quadrupole-v-coeff`, `h4-k1-data-v-displacement-p6`: the leading `v`-displacement
  from note 95's quadrupole is `Delta v = (3 gamma C_H/(8 rho)) sin(2 beta) sin(2 s) p^4 +
  O(p^6)`, generically nonzero, and it is unremovable (a fast mode-`2` resonance); so the `p^6`
  clause `||Phi~_n - id|| <= C p^6 d^-9` is **false**.
- `h4-k1-data-contract-correct` (round-4 consensus): the corrected S4a' is

  ```
  ||Z_a||_{C^9}   <= C_a d^-9 p^(a-5),     ||Z_(n+5)||_{C^9} <= C_n d^-9 p^n,
  sup |Phi~_n - id| <= C p^4 (d-free),     ||Phi~_n - id||_{C^9} <= C p^4 d^-9,
  beta0 = beta0' = 9,  beta1 = 0,
  ```

  `b0 = 36` unchanged; H41'(A)+(D) survive; A6/F4 unchanged.

Its supports are `H21` (the normal form has `Z_6 = -(Psi - <Psi>)`), `H1` (the `d`-free weighted
induction), and `H2` (the inverse outer chart and the `d^-9` count). All three are named sorries.

The correction is a **`p`-power defect**, not a `d`-slope change. That single fact is why the
`d`-ledger and both named factors survive, and it is what the program checks.

## 2. The invariance: the `p`-loss moves the weight, not the ledger

Write the field bound at weight `a` as `eps_a = ||Z_a||_{C^9} <= C_a d^(-(beta0 + beta1 a))
p^(a - w)`, with `w` the per-weight `p`-loss. The old claim had `w = 3`; S4a' has `w = 5`. The
contract's `(D)` uses `eps = ||Z||` at a **contract order** `n`, i.e. it reads the field at weight
`a = n + w`, so `eps = C_n d^(-(beta0 + beta1 n)) p^n`, and multiplies by
`W^9 = (C_W p^-3 d^-3)^9`:

```
W^9 eps = C_W^9 C_n d^(-(27 + beta0 + beta1 n)) p^(n - 27).
```

Matching `p^(n-27) = p^N` gives the contract order **`n = N + 27`**, and matching the `d`-power
gives `b1 = beta1`, `b0 = beta0 + 27 beta1 + 27`. **Neither `n`, `b0` nor `b1` mentions `w`.**
The weight is `a = n + w = N + 27 + w`; `w = 3` gives `a = N + 30`, `w = 5` gives `a = N + 32`.
So the only visible change is five extra averaging orders, a relabelling of the weight.
(First-attempt correction: it wrote "the averaging order `n = N + 32`"; the contract order `n`
stays `N + 27`, and it is the weight `a` that is `N + 32`.)

```
the_contract_order_and_offset_are_free_of_the_p_loss  -- n = N+27, b0 = 36 for w = 3, 5
the_reindex_moves_the_weight_only                     -- a = N+32 (w=5), N+30 (w=3)
```

## 3. Factor 1: the graph-transform factor survives

The graph transform (`h41-graph-transform-gap`) solves `h = E o h o F^{-1}`; its fixed point
lies in a ball of radius `rho_*`. In the contract's scaled form,

```
rho_* = (4C/kappa_0) d^(-(a3 + b5)) p^(N-5),   b5 = B_N = b0 + b1 N,  a3 = 0,  b0 = 36,  b1 = 0.
```

The p-loss `w` enters nowhere: `a3` is the `d`-slope of the slow rate (d-free, `a3 = 0`), `b5 =
B_N` is the `d`-slope of (D) (`= 36`), and the `p`-exponent `N - 5` is the fixed-point order. So
the factor keeps `d`-slope `a3 + b5 = 36` and `p`-exponent `N - 5`. What moved under the
correction is the weight at which `A5` is read (`a = N + 32`), not the factor.

```
the_graph_transform_factor_survives  -- d-slope a3+b5 = 36, p-exponent N-5
```

The factor's own smallness line `M5` is `rho_* <= p^M`, i.e. `p^(N-M-5) <= c d^36`, i.e.
`p <= c d^(36/(N-M-5))`. For `N - M - 5 >= 144` the exponent is at most `1/4`, so `M5` is no
stricter than the `p0` ledger's entry (i) `2 C_B p^4 <= d`. The correction does not enter `M5`.

```
the_M5_smallness_is_weaker_than_the_ledger  -- 36/(N-M-5) <= 1/4 for N-M-5 >= 144
```

## 4. Factor 2: the A6/F4 line is a different `p^4`

A6/F4 (`r2-g2-corrected-interface-contract`, hypothesis A6; `r2-g2-p0-ledger-h41-h43` row (i))
reads `C p^4 <= kappa_0/2`, equivalently `p^4 <= c kappa_0 d^(b2)`. Its `p^4` is **not** the
corrected displacement; it is the **shear ratio**

```
p^4 = p^9 / p^5 = (A2: F - id in x, its T-derivative p^12 omega_t = p^9 Omega_0') / (slow rate kappa p^5),
```

whereas the corrected displacement is the **other** `p^4`,
`p^7/p^3 = A'(Lambda) p^-3 . {Lambda, G_6}_p` with `{Lambda, G_6}_p = O(p^7)` (equivalently the
`C`-displacement `O(p^6)` divided by the `p^2` of the `v` chart, since `v = (C - sigma p)/p^2`).
The numerator power is `p^7 = p . p^6` (the weight-six generator's `Lambda`-row times the chart
bracket's outer `p/rho`), and the denominator power is `p^-3` from `dv/dLambda = A'(Lambda) p^-3 +
O(p^-1)`, not `p^-2`. Same exponent, different row. A6/F4 involves the normal-form field's
`lambda` shear (A2), not the chart change and not `Z_a`, so the correction leaves it alone:

```
the_A6_F4_p4_is_the_shear_ratio   -- 9-5 = 4 = 6-2, coincidence not identity
the_A6_F4_threshold_is_unchanged  -- b2 in [5/2,3] -> p <= c d^(b2/4) in [5/8,3/4], unchanged
```

`b2 = 3` from NF_freq alone (the A2 constant `C d^-3`), or `b2 = 5/2` once REM_C8 holds in `C^1`
(`C d^-5/2`). The contract writes the interval `b2 in [5/2, 3]`; the two values are its
endpoints, so A6/F4 is `p <= c d^(3/4)` or, leaner, `p <= c d^(5/8)`. (In the `T = t/ell`
chart of `r2-g2-p0-ledger-h41-h43` section 3, A6 is exponent `0`; the chart choice is separate
and unaffected by the correction.)

## 5. The chart change: two norms, and the consumer tolerance

The chart change has **two** norms (J4):

```
sup |Phi~_n - id| = C p^4      (free of d),     ||Phi~_n - id||_{C^9} = C p^4 d^-9.
```

The `d^-9` is a single Cauchy use on the polydisc whose `tau`/`theta` radii are of order `d`; the
sup bound is before that use. So `H41'(A)`, "the chart change tends to the identity", holds
**with no `d` in it in `C^0`** — strictly better than the first attempt's "for fixed `d`" — and
in `C^9` for fixed `d`.

```
the_chart_change_sup_error_is_free_of_d  -- sup = C p^4, d-free
```

A consumer needing the `C^k` norm of `Phi~_n - id` below a constant asks `C p^4 d^-k <= c`, i.e.
`p <= c d^(k/4)`: for `k = 1` that is `d^(1/4)`, the ledger's own bottleneck; for `k = 9` it is
`d^(9/4)`, strictly smaller. So only a consumer with a `C^k` tolerance, `k > 1`, would raise the
ledger. No named consumer (H41'(A), H42, H43, H44) needs one: they work in `C^0` or at fixed `d`.

```
the_chart_change_C_k_tolerance_costs_d_to_the_k_over_four  -- k/4; C^0 is d-free, C^9 is 9/4
```

## 6. H41: the corrected dependency set

H41 ("construct an invariant surface for the exact map") is the graph transform, clauses (A)+(D)
plus the iteration. Under the correction it closes on the following set, which the first attempt
understated:

- **(A) the chart change** needs `S4a'` (with `H1` the constant, `H2` the inverse chart, `H21`
  the normal form it rests on);
- **(D) the comparison `CL_W`** needs `NF_freq` and `NF_slow` (its two named inputs, contract
  section 4) as well as `S4a'`;
- **A3 and the A6 threshold** need `KAPPA_o1` (`kappa >= kappa_0`, `b_kappa = 0`).

So the H41 dependency set is `{S4a', H21, H1, H2, NF_freq, NF_slow, KAPPA_o1}` — the first attempt
named only `{S4a', H1, H2, H21}`. `REM_C8` is H41'(C), the return-time clause, consumed by H42/H43,
not by the invariant surface, so it is not in this set. The correction **adds no new sorry and
removes none**: every line of H41'(A)+(D) has the same `d`-exponent as before (section 2).

**Verdict H41.** Closes conditionally on that seven-item set plus the graph transform's own hand
joins; not closed in itself.

## 7. H44: the sharp route-A obstruction, and why route B is untouched

H44 (`h44-shadow-and-crossing`) compares a finite traverse to one orbit of the graph map. There
are two ways to bring the physical orbit into the normal-form coordinates.

**Route A (tube pullback).** Pull the invariant tube (radius `p^M` in the weighted `y`) back
through the chart change. The **weakest** norm a tube comparison needs is the sup, which is
`C p^4`, free of `d` (section 5); any stronger norm (`C^1` is `C p^4 d^-1`, `C^9` is `C p^4 d^-9`)
is larger. So even the weakest reading of route A needs `C p^4 <= p^M` with `M > 4`, where `C` is
the fixed `d`-free sup constant of the chart change (section 5), i.e.

```
p^(M-4) >= C   (SHARP, from C^0).
```

For `M > 4` the left side tends to `0` as `p -> 0`, so route A fails for every
`p < C^(1/(M-4))` and every `d in (0,1)`. (The first-attempt style `p^(M-4) >= 1` silently took
`C >= 1`; when `C < 1` the inequality can hold for `p` near `1`, but never in the small-`p` regime
`p -> 0` that the asymptotic theorem needs. The failure is therefore uniform in `d`, which is all
route A's abandonment requires.) This is the first failing inequality. (First-attempt correction:
it quoted the `C^9` form `p^(M-4) >= C d^-9`, which also fails and is *larger*; the sharp
obstruction is the `C^0` one and is already visible without any `d`.)

```
the_H44_route_A_obstruction_is_sharp  -- p^(M-4) >= C, fails for p < C^(1/(M-4))
```

**Route B (two ends).** Route B (`r3-k4-cnew-h4-pullback`) does not pull back a tube. It pulls
back only the two traverse ends through the **energy identity**
`D = -rho B_phys/p^2 + rho beta/p^2 + <Psi>/p^2 - (O(p^12 xi^3) + F)/p^2`. Its largest error is
the mean tide, `<Psi>/p^2 = O(p^4 xi^3)`, free of `d`; the next is `rho beta/p^2 = O(p^7 xi^4)`.
**`||Phi~_n - id||` does not appear in route B's budget** (J5). So the correction of that constant
(`p^6 -> p^4`) is not in route B's error budget: route B closes for every `d in (0, d0]` and every
`p <= p1` (mass-only), with `J-conj` (that H41-H44 and H5 hold for the image orbit) as its one
input — and `J-conj` **is H64**.

```
the_H44_route_B_budget_has_no_chart_change_term  -- <Psi>/p^2 = p^4 xi^3, rho beta/p^2 = p^7 xi^4
```

**Verdict H44.** **Survives the corrected displacement, via route B**, conditional on H64 (its
`J-conj` input) and on route B's own `J-xi`, `J-tide`, `J-far`. Route A is a strawman: it is not
the route H44 uses, and it fails. The first attempt's headline "H44 does not close in its current
form" is retracted; the correct statement is "route A fails; route B is H44's route and is
untouched by the correction". This matches the contract section 9 and `h4-k1-data-contract-correct`
section 9 ("H44 survives only through route B").

## 8. H64: the width exponent survives

`h4-k3-twist-forced-action-tail` fixes `B = 3 + (fixed)` from the `F`-perturbation and states the
width exponents `a(B - 3/2) < b0` (twist scale `p^-3 d^{-3/2}`) and note 185's `a(B + J + 10) <
b0`. Since `B - 3/2 <= B + J + 10` for every `J >= 0`, note 185's choice implies the sharper twist
condition. Here `b0` is the **exponential rate** of note 52 (3), `b0 = ln2/(4 K M beta)` in
`exp(-b0 u)`, `u = 1/p^3` (fixed and positive) — a **different symbol** from the contract's
`d`-offset `b0 = 36` of section 2 (J6). `B`, `J` and that rate never see the `p`-power of `Z_a`, so
the corrected displacement cannot change the width exponent:

```
the_width_exponent_survives                        -- a(B-3/2) < b0 follows from a(B+J+10) < b0
the_width_exponent_does_not_see_the_p_correction   -- B, J, b0 set by the F-perturbation
```

**Affected H6/H7 line: H44 (into H6) only, and only through H44's route-B dependency on H64.**
H41 and H64 themselves survive; H6's shrinking band is not newly obstructed beyond that.

**Mutual dependency H44 <-> H64 (disclosed, not resolved).** Route B's `J-conj` is H64 itself
(`r3-k4-cnew-h4-pullback` section 4: "J-conj is H64 and is not reduced here"), while H64 in the
tree is "carry H3 and H4 through the loss of powers of width" (`LEAF_B.md`, H6 tree) and so takes
H4 = H41-H44, H44 among them, as an input. The two are therefore mutually dependent. This leaf
discloses the cycle rather than breaking it: it shows only that the corrected `p^4` displacement
adds no term to either side (route B's budget has no `||Phi~_n - id||`; H64's `B`, `J`, `b0` do
not see the `p`-power of `Z_a`). Neither H44 nor H64 is proved unconditionally here, so this leaf
does not close H44 on its own and `strict_closed` stays false.

## 9. What this pass retracts or corrects in the first attempt

1. **H41's dependency set.** The first attempt named `{S4a', H1, H2, H21}`. Add `NF_freq`,
   `NF_slow`, `KAPPA_o1` (section 6). "H41 closes conditionally" without them was incomplete.
2. **Route A's failing inequality.** The first attempt wrote `p^(M-4) >= d^-9`. The sharp form is
   `p^(M-4) >= C`, from the `C^0` sup error `C p^4`, d-free; it fails for `p -> 0` (sections 5, 7).
3. **The naming `n = N + 32`.** The contract order stays `n = N + 27`; the averaging **weight** is
   `a = N + 32` (section 2).
4. **The H44 headline.** "H44 does not close in its current form" is retracted; H44 survives via
   route B (section 7). The first attempt's own body already said this; its headline did not.
5. **The displacement decomposition.** The displacement is `p^7/p^3 = A'(Lambda) p^-3 .
   {Lambda, G_6}_p` (equivalently the `C`-displacement `p^6` over the `v`-chart `p^2`), not
   "weight-six generator over `p^-2` of the `v` chart"; the exponent `p^4` is unchanged
   (section 4).
6. **The `b2` notation.** The contract writes the interval `b2 in [5/2, 3]`; the leaf's
   `{5/2, 3}` was its endpoints, not a replacement set.
7. **Route A's constant.** The sharp condition is `p^(M-4) >= C` with `C` the fixed sup constant;
   `p^(M-4) >= 1` implicitly assumed `C >= 1`. Either way it fails as `p -> 0` (section 7).

The first attempt's retraction of its *earlier* leaf (the three mis-claims about H44 unchanged,
`REM_C8`, and the `eps^-2` absorption) is correct and is kept.

## 10. Named sorries

From `uv run chemlean --sorries` on the program (eight named steps):

- **S4a'-ACCEPTED** — `Z_a = O(p^(a-5))`, `sup |Phi~_n - id| <= C p^4` (d-free),
  `||Phi~_n - id||_{C^9} <= C p^4 d^-9`, `beta0 = beta0' = 9`, `beta1 = 0`; accepted, not
  re-derived; rests on H21.
- **H21** — the equivariant normal form to fixed order; first generator `G_6 = -p^6 U + O(p^8)`,
  `U = chi psi~`; its analytic estimates are its own sorry.
- **H1** — the `d`-free weighted induction and its derivative bounds; open at its source.
- **H2** — direction (I) of the inverse outer Kepler chart and its `Lambda` band; the source of
  the `d^-9`.
- **NF_freq** — `|D^j omega| <= C_j p^-3 d^(-2-j)`, `j <= 9` (contract sorry; the `CL_W` input).
- **NF_slow** — the `lambda`-free slow field has mass-only `C^9` bounds (contract sorry; the
  other `CL_W` input).
- **KAPPA_o1** — the `o(1)` slow eigen-data in `C^6`; supplies A3 and the A6 threshold.
- **H44-ROUTE-B** — H44 closes through `r3-k4-cnew-h4-pullback`; its `J-conj` input is H64.

Every other step in sections 1 to 9 is either exact exponent arithmetic (the program) or a join
made by reading (J1 to J6).

## 11. Sources, with read / quoted status

**Read (opened in this session).**

- `three_bodies/leaves/h4-k1-data-cart-s4a.md`, `h4-k1-data-angle-s4a.md`,
  `h4-k1-data-quadrupole-v-coeff.md`, `h4-k1-data-v-displacement-p6.md`,
  `h4-k1-data-ledger-rebase.md`, `h4-k1-data-contract-correct.md` — S4a'.
- `three_bodies/leaves/r2-g2-corrected-interface-contract.md` — the contract (A)-(D), `CL_W`,
  `W^9 eps`, A2/A6.
- `three_bodies/leaves/r2-g2-p0-ledger-h41-h43.md` — the `p0` ledger, entry (i), the `ell` chart.
- `three_bodies/leaves/h41-graph-transform-gap.md` — `rho_* = (2C/kappa) p^{N-5}`, A1-A6.
- `three_bodies/leaves/h44-shadow-and-crossing.md` — `delta_j <= (2c/kappa) p^4 theta`, the
  crossing, the order-1 `R` margins.
- `three_bodies/leaves/r3-k4-cnew-h4-pullback.md` — route B, the energy identity, the `xi` powers.
- `three_bodies/leaves/h4-k3-twist-forced-action-tail.md` — `B = 3 + fixed`, the width exponents.
- `three_bodies/leaves/r2-g6c-h64-width-exponent-choice.md`,
  `r2-g6c-h64-no-crossing-exclusion.md` — the H64 width / no-crossing statements.
- `three_bodies/leaves/H-README.md`, `H-ROUND2.md`, `H-ROUND3.md`, and `LEAF_B.md` (H / H6 / H7
  sections) — the tree and the strict-closure rule.

**Quoted only (not opened here; nothing rests on them).**

- "note 95", "note 52 (3)", "note 183/184/185" — named inside the read leaves above. The
  quadrupole, the `xi` powers and the exponent algebra are carried by the read leaves; no claim
  here rests on the notes beyond what those leaves carry.
- The literature (quadrupole / invariant-manifold background) — not used.

## 12. Checks

```
uv run ruff check three_bodies/leaves/h4-k1-data-h41-survival.chem.py -> All checks passed!
uv run ruff format --check three_bodies/leaves/h4-k1-data-h41-survival.chem.py
  -> 1 file already formatted
uv run chemlean three_bodies/leaves/h4-k1-data-h41-survival.chem.py
  -> not finished (13 theorems; resting 1 on sorry, 1 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h4-k1-data-h41-survival.chem.py
  -> lists S4a'-ACCEPTED, H21, H1, H2, NF_freq, NF_slow, KAPPA_o1, H44-ROUTE-B
```

No float is used. No claim is weakened, no bound widened, no case dropped. Full-repo ruff/pytest
and `general_theorem.chem.py --sorries` belong to the final judge.
