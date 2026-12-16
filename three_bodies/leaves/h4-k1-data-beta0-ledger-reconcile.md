# H4 k1: the beta0 ledger reconciled

Lemma `h4-k1-data-beta0-ledger-reconcile`. Kind: computation and bookkeeping. It serves the
contract's (D) ledger
([r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md), sections 4, 7, 8)
and reconciles it with the S4a leaves
([r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md),
[h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md),
[h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md)).
Program: [h4-k1-data-beta0-ledger-reconcile.totum.py](h4-k1-data-beta0-ledger-reconcile.totum.py).

**Status: proved-conditional.** This is the second attack. It proves the bookkeeping and
reduces the previous attack's four read joins to two named external hypotheses.

What this leaf **shows**:

* **(a) The symbol table.** The tree writes `beta0` for two different objects. Section 1
  separates the d-free leaf's `beta0` (the d-slope of its relative sup-norm constants, value
  0) from the contract's `beta0` (the d-power of the `C^9` chart norm, value 9), and names the
  two unrelated sup-constants also written `beta_0` and `beta_1`.
* **(b) The general ledger, re-derived.** With the frequency weight `W = C_W p^-P d^-D` applied
  `K` times and S4a at order `n`, the contract's `W^K eps` bookkeeping gives
  `b0 = beta0 + K D + K P beta1`, `b1 = beta1`. The contract's `b0 = beta0 + 27 beta1 + 27` is
  the case `P = D = 3`, `K = 9`. The two 27s are `K P` and `K D`; they coincide **because the
  weight's p-offset and d-offset are equal**. With `beta0 = 9`, `beta1 = 0`: `b0 = 36`, `b1 = 0`,
  `P3: p <= c d^(12/(n-3))`, `P4: p <= c_N d^(36/N)`.
* **(c) `beta0 <= 9`, derived.** The contract chart has nine coordinates; exactly two (`theta`
  and `t`) have polydisc radius of order `d`, the other seven are d-free. Cauchy on a multi-index
  of order at most 9 gives at most `9! r0^-9 d^-9` times a d-free sup. So `beta0 <= 9`. It is an
  upper bound, not claimed sharp; section 6 gives `beta0 >= 1` from a sibling leaf, so
  `28 <= b0 <= 36` and the contract takes the safe value 36.
* **(d) `beta1 = 0`, derived in sketch from H1's arithmetic.** The induction's constants are
  built from d-free numbers by sums, products, quotients and one root; the tube shrinks by
  `sigma/(6n)` per step, d-free. So the constants are d-free and `beta1 = 0`. This is the
  d-exponent bookkeeping of the argument; the induction itself is J1, inherited (section 6),
  and is not proved here.
* **(e) No further power of d.** The (D) ledger's d-sources are exactly `beta0` (the `C^9`
  count), `K D = 27` (the weight d-offset times its applications), and `K P beta1 = 0`. Every
  other factor is d-free.
* **(f) The corrected p-exponent does not change the d-ledger.** Strategy A (the "cancellation
  is real" rescue) is **refuted** by sibling leaves; the corrected S4a is
  `||Z_n||_{C^9} <= C_n d^-9 p^(n-5)`. The p-offset of `eps` becomes 5, so the reindex moves to
  `N + 32`, but the d-exponent of `W^K eps` is still `-K D - beta0 = -36`. So `b0 = 36`, `b1 = 0`.
  The reconciliation is robust to the p-correction.

What this leaf does **not** show: the value `beta0 = 9` as an equality (it is an upper bound),
and it does not close S4a. The p-part of S4a is refuted and repaired to `p^(n-5)`; this leaf
reconciles the `d`-bookkeeping, it does not repair the `p`-power.

## 0. Sources, and what was read

Read in full for this attack:

* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md), **read in full.**
  Used: the setting `Y = (lambda, b)`, `b = (theta, t, z)`; `eps := ||Z||_{C^9}`; the weight
  `W = C_W p^-3 d^-3` and its justification from NF_freq; `W^9 eps`; `n = N + 27`;
  `b0 = beta0 + 27 beta1 + 27`, `b1 = beta1`; the `P3`, `P4` lines; the downstream table. Its
  `CL_W` is proved by hand there (section 4). This leaf re-derives the ledger from it.
* [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md), **read in
  full.** Used: its Lemma B1, B2 sup-constants `beta_0`, `beta_1` (positive d-free numbers,
  section 3), and its section 6 conclusion that every relative sup-norm constant is d-free,
  written "`beta1 = 0`, and `beta0 = 0`". That is the d-slope meaning of `beta0`.
* [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md), **read in full.** Used:
  its section 2 to 4 chart-geometry and clock-cancellation argument (the sup of the clocked
  remainder is d-free), and its section 6 result `beta0 = 9`, `beta1 = 0`, `beta0' = 9`. The
  `d^-9` is the C^9 Cauchy count; the transfer explicitly does not claim 9 is sharp.
* [h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md), **read in full.** Used: its corrected transfer
  `||Z_n||_{C^9} <= C_n d^-9 p^(n-5)` (the p-power is corrected, the d-power is not), the chart
  polydisc radii (`r_0 d` in `theta` and `t_B`, `r_0` elsewhere), and its equation (10),
  `beta0 = 9`, `beta1 = 0`, `beta0' = 9`, `b0 = 36`, `b1 = 0`.
* [h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md), **read in full.** Used only for the status of
  the p-exponent: the actual reduced action row is `p^(a-5)` after the clock and the generic
  first displacement is `p^4`. Nothing here rests on the refutation beyond the fact that the
  p-exponent is open; the d-exponent is not affected.
* [h4-k1-data-v-row-cancel](h4-k1-data-v-row-cancel.md) and
  [h4-k1-data-invariant-kernel](h4-k1-data-invariant-kernel.md), **read in full.** Used: the
  refutation of Strategy A. The offending Laurent coefficients of `v` are functions of `Lambda`
  alone, hence `g_t`-invariant; invariance is a **fixed point** of the fast average, so the term
  survives, and the two-power loss is real. This confirms that the p-correction is not removable
  and the corrected p-exponent is `n-5`, while the d-ledger is untouched.
* [h4-k1-data-consumer-cart](h4-k1-data-consumer-cart.md), **read in full.** Used: the lower
  bound `beta0 >= 1` (the chart `theta`-direction Jacobian is of order `1/d`), giving
  `1 <= beta0 <= 9`.

Not read for this leaf, and nothing rests on them: the notes 183 to 187, the arc-field leaf,
`r2-g1-h21-induction-and-p-analyticity`, and the earlier leaves they cite. No outside paper was
used. No float run was used; every number in the program is an exact rational.

Joins made only by reading are listed in section 6.

## 1. The symbol table

Four distinct objects are written `beta0` or `beta_0` in the tree.

| Symbol | Where it appears | What it denotes | Value |
|---|---|---|---|
| `beta_0` (underscore) | d-free leaf, Lemma B1 | bracket sup-constant `6 r0^-3 (1/(a_q a_u) + (p*/rho)/(c_m r0^(1/2)))` | a positive d-free number; **not** a d-slope |
| `beta_1` (underscore) | d-free leaf, Lemma B2 | `rho B` sup-constant `6 c_J max(1, 1/c_m) r0^(-3/2)` | a positive d-free number; **not** a d-slope |
| `beta0` | d-free leaf, §6 | **d-slope of the relative sup-norm constants** | **0** |
| `beta1` | d-free leaf, §6 | d-slope of the relative sup-norm constants | **0** |
| `beta0` | contract S4a | **d-power of the `C^9` chart norm** in `eps = ||Z||_{C^9}` | **9** (an upper bound) |
| `beta1` | contract S4a | d-power per order `n` | **0** |
| `beta0'` | contract; chart change | d-power of the near-identity map `Phi~_n - id` | **9** |

The task's phrasing "the d-free leaf's sup-constant symbol `beta0` (value 0, the d-slope of the
relative sup norms)" is the **third row**: the symbol the d-free leaf attaches to the d-slope of
its sup-norm constants, whose value is 0. It is not the positive sup-constant of the first row.
The d-free leaf writes the same token `beta_0` for both, which is an internal clash of that leaf,
not a mathematical conflict. The first row is the number inside Lemma B1's bound
`||{F,G}|| <= (beta_0/delta^2) N_F N_G`; the third row is what its section 6 means by
"the d-slope ... is `beta0 = 0`".

## 2. The reconciliation: two norms, two d-powers

The two `beta0` values, 0 and 9, are both correct and do not conflict, because they measure
different norms.

**The d-free leaf measures the relative sup norm.** On the relative Cartesian tube
`T_(sigma/2)(c)`, `|F|` is weighted by `|y|^-3`, and `|y|^-3 <= 4096` because `|y| >= 1/16`. Every
product in its induction has a nonpositive power of `|y|` after the weight is divided out, and
`|y| >= r0` is the only fact used about `|y|`. So every constant `C_n`, `z_s`, `m_s`, `p*_s` is
d-free. **The d-slope of these relative sup-norm constants is 0.** This is `beta1 = 0` and the
flat part `beta0 = 0`.

**The contract measures the `C^9` chart norm.** S4a is
`eps = ||Z||_{C^9} <= C_n d^-(beta0 + beta1 n) p^n`. The chart transfer
([r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md) sections 2 to 4, and
[h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md) section 4) shows where the `d` comes from:

1. **The sup is d-free.** The clocked remainder row is `c(z) (X_(Z_n) f)(z)` with
   `c = R^2/H = |Y'|^2/(p^3 Lambda)`. A chart row carries `|y|^-3` or less from the weight, so the
   pointwise product carries `|y|^-1`, and `|y|^-1 <= 16`. This is d-free. It is the pointwise
   product, taken at one point, that matters; the product of the two sups would be `d^-2` and is
   not used. (The corrected `v`-row carries an extra `p^-2` from `dv/dLambda`; that is a **p**
   power, not a `d` power, so the sup stays d-free.)
2. **The `C^9` norm costs nine derivatives, at most one `d^-1` each.** The contract chart has
   nine coordinates `(lambda, theta, t, z_1, ..., z_6)`. The polydisc has radius of order `r0 d`
   in `theta` and `t` (the section band is `d <= t <= 6d`, and the `theta`-radius is
   `sigma'(1-e_0)` with `1 - e_0 >= c1 d`), and `r0` (d-free) in the other seven. Cauchy for a
   multi-index with `i` derivatives in `{theta, t}` and `j` elsewhere, `i + j <= 9`, costs
   `(i+j)! r0^-(i+j) d^-i <= 9! r0^-9 d^-9` times the d-free sup. This is the only source of `d`,
   and it is exactly `d^-9`. So `beta0 <= 9`.

So the relative sup norm is d-free (slope 0), while the `C^9` chart norm acquires `d^-9` from the
Cauchy step. **These are different norms, and both statements are true.** The d-free leaf's
sentence "the contract S4a may drop the d-slope entirely for this induction" is the leap that
this table corrects: it identifies the relative sup-norm slope (0) with the contract's `C^9`
d-power (9). They are not the same number. The contract's `beta0 = 9` stands. Substituting the
d-free leaf's 0 would give `b0 = 27` (section 5), which is wrong.

The near-identity chart change has the same `d^-9` (its `beta0' = 9`), from the same nine Cauchy
derivatives. It is the same 9, not an additional power.

## 3. The general ledger, re-derived from the weight

The contract's (D) comparison (section 4 there, lemma `CL_W`) bounds the difference of the exact
and normal-form return maps. Generalize its two constants. Let the frequency weight be

    W = C_W p^-P d^-D          (P, D fixed, d-free),

chosen so that `W^j >= |D^j omega|` for `1 <= j <= K`; and let `K` be the number of weight
applications reaching the `C^8` output (`K = 8` chart derivatives, plus one for the map itself).
Let S4a be `eps = ||Z||_{C^9} <= C_n d^-(beta0 + beta1 n) p^n` at order `n`. Then

    W^K eps = C_W^K C_n p^(n - K P) d^-(K D + beta0 + beta1 n).

**Step 1 (reindex).** Set `n = N + K P`, so `p^(n - K P) = p^N`. This is the contract's choice
`n = N + 27` with `K P = 9 * 3 = 27`.

**Step 2 (the d-exponent).**

    d-exponent = -(K D + beta0 + beta1 (N + K P))
               = -(beta0 + K D + K P beta1) - beta1 N.

So

    b0 = beta0 + K D + K P beta1,        b1 = beta1.                       (L)

**Step 3 (the contract values).** `NF_freq` gives `|D^j omega| <= C_j p^-3 d^(-2-j)`, so at
`j = 1` the rate is `p^-3 d^-3`: `P = D = 3`. The output is `C^8`, so `K = 9`. With
`beta0 = 9`, `beta1 = 0`:

    b0 = 9 + 9*3 + 9*3*0 = 9 + 27 + 0 = 36,      b1 = 0.

**The two 27s.** In `b0 = beta0 + 27 beta1 + 27` the coefficients are `K P = 27` (of `beta1`) and
`K D = 27` (the constant). They coincide **because the weight's p-offset `P` equals its d-offset
`D`**. This is the exact content of the contract's formula. If a chart gave unequal offsets, say
`P = 3`, `D = 2`, the constant would be `K D = 18` and `b0 = 27`, not 36. So the value 36 is not
automatic from `beta0 = 9`; it also uses `P = D`. The program checks both the general formula and
the unequal-offset control.

**Step 4 (`P3`, `P4`).** `P3` is `W eps <= 1`:
`C p^(n-3) d^-(beta0 + beta1 n + 3) <= 1`, i.e. `p^(n-3) <= c d^(beta0 + beta1 n + 3)`, so with
`beta1 = 0`

    p <= c d^((beta0 + 3)/(n - 3)) = c d^(12/(n - 3)).

`P4` is the (D) smallness `p <= c_N d^(b1 + b0/N)`, so with `b1 = 0`, `b0 = 36`

    p <= c_N d^(36/N).

Every line is exact arithmetic; the program checks the general formula `(L)` for four
parameter sets, the two 27s, `b0 = 36`, `b1 = 0`, the `P3` exponent for `n = 4 .. 59`, and the
`P4` exponent for `N = 1 .. 59`.

## 4. No further power of d enters

The claim is that the (D) ledger's powers of `d` are exactly `beta0 = 9` and `K D = 27`, and
that no other factor contributes a power of `d`. Proof, by enumerating the factors of `W^K eps`
with the contract values.

1. **The 9.** S4a's d-exponent `beta0 + beta1 n` with `beta0 = 9`, `beta1 = 0` is `9`. It is
   the Cauchy count of nine derivatives, at most one `d^-1` each (section 2). It is the only
   place the chart-norm `C^9` enters.
2. **The 27.** `W = C_W p^-3 d^-3`, so `W^9 = C_W^9 p^-27 d^-27`. The `3` in `d^-3` is the
   d-power of the Kepler lambda-rate at `j = 1` (`NF_freq`); the `9` is the number of weight
   applications. `3 * 9 = 27` is d-free arithmetic.
3. **The 0.** `beta1 = 0`: the relative tube shrinks by `sigma/(6n)` per step, d-free (the
   d-free leaf's section 6). So the `K P beta1` term carries no `d`.
4. **Everything else is d-free.** `C_W` is `max(1, C_j)` from `NF_freq`, d-free. `C_n` is the
   d-free induction constant. `C_N` collects `C_W^K C_n`, d-free. `n = N + 27` is d-free. `p0`
   of S4a is d-free. The `CL_W` comparison constants `C_k` (mass-only, including the Gronwall
   factor `exp(4 pi L)`) are d-free. The p-exponents are d-free.

Hence the (D) ledger's d-exponent is `-(36 + 0*N)`, and its only powers of `d` are `d^-9` and
`d^-27`. **No further power of d enters.** The program checks that the sum of the three pinned
sources is 36 and that the ledger d-exponent is `-36` for every `N`.

**Scope.** This is the (D) ledger (`b0`, `b1`, `P3`, `P4`). The contract's other lines carry
other powers of `d`, and they are different quantities, not part of `b0`:

* `(C0)`, the return time, has `d^-3/2` and `d^-1`; it feeds `REM_C8`, not (D).
* `P1` (`4 C_B p^4 <= d`), `P2` (`p^4 <= c kappa_0 d^(b2)`), `F2` (`d^-5/2`), `F4` (`d^5`) are
  separate smallness lines.

None of these enters `b0 = 36`. The claim "no further power of d enters" is about the (D)
ledger, which is where `b0`, `b1`, `P3`, `P4` live.

## 5. The corrected p-exponent does not change the d-ledger

[h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md) and
[h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md) refute the old `p`-exponent of S4a: the actual
reduced action row is `p^(a-5)` after the clock, not `p^(a-3)`, and the first displacement in
`v` is `p^4`, not `p^6`. The proposed rescue (Strategy A, "the invariance of the Laurent
coefficients cancels the loss") is **refuted** by
[h4-k1-data-v-row-cancel](h4-k1-data-v-row-cancel.md) and
[h4-k1-data-invariant-kernel](h4-k1-data-invariant-kernel.md): `{v,F}_p = (dv/dLambda){Lambda,F}_p`
carries the nonzero `p^-3` of `dv/dLambda`, and invariance under the fast flow is a **fixed
point** of the averaging (a survivor), not a cancellation. So the corrected S4a is

    ||Z_n||_{C^9} <= C_n d^-9 p^(n-5),     ||Z_(n+5)||_{C^9} <= C_n d^-9 p^n.

It does **not** change the d-exponent. The `d^-9` in S4a is the Cauchy count of nine derivatives
(section 2, point 2); it is independent of the field's power of `p`. The clock still cancels the
weight pointwise, so every corrected row is still d-free (`|y|^-1 <= 16`). The p-offset of `eps`
changes from 3 to 5, so the reindex becomes `n = N + K P + 5 = N + 32`, but the d-exponent of
`W^K eps` is still `-K D - beta0 = -36`. So `b0 = 36`, `b1 = 0`.

The reindex shift is also d-free. The coefficient `K P = 27` of `beta1` in `(L)` is the `W^K`
p-offset (`W^9 = p^-27 d^-27`), not the field's p-power. The correction changes which normal-form
order realizes the bound's `p^n` (`n+5` instead of `n+3`), but it leaves `W`, hence `K P`, `K D`,
unchanged. With `beta1 = 0`, `b0 = beta0 + K D = 36` for every d-free reindex. The program checks
the corrected ledger (still `b0 = 36`) and the corrected `P3` analog
`W eps <= 1` reading `p <= c d^(12/(n-8))`.

This section does not repair the `p`-power; the reconciliation is robust to the correction, it
does not make it.

## 6. What remains conditional, the obstruction, and the joins

The ledger arithmetic (sections 3 and 4), the general formula `(L)`, the Cauchy count (section
2) and the corrected-p invariance (section 5) are shown. Four inputs are named here: two
inherited (`J1`, `J2`), one re-derived (`J3`), one read (`J4`).

* **J1 (inherited H1).** The d-free weighted induction
  ([r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md)): the
  relative sup-norm constants are d-free. Proved-conditional there on R, N, S, J, O, D1 (with
  the S1/S2 repair). It gives `beta1 = 0` and the d-free constant `C_n`.
* **J2 (inherited H2).** Direction (I) of the inverse outer Kepler chart
  ([r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md), used by the transfer
  leaf as H2), and the chart polydisc radii (`r0 d` in `theta` and `t`, `r0` elsewhere;
  [h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md) section 4). It is the only source of the two
  d-scaled chart directions, hence of `beta0 = 9`.
* **J3 (derived).** The contract's `CL_W` (section 4 of the contract, proved by hand there). This
  leaf re-derives the ledger `(L)` from it; it is no longer a bare read.
* **J4 (read).** The identification of the two leaves' token `beta0` with the two objects in the
  table: the d-free leaf's §6 `beta0` is the d-slope of its relative sup norms, and the
  contract's `beta0` is the `C^9` d-power. This is by reading the two statements; the values are
  different norms and do not conflict.

The program names these as `sorry`. No other step is unshown.

**The precise obstruction.** This leaf cannot be strictly closed from inside, for a structural
reason: the integer `9` is the chart's **coordinate/Cauchy count**, which is the content of H2
(the chart radii), not a bookkeeping fact. The bookkeeping gives `(L)` — `b0` as a function of
`beta0`, `beta1`, `P`, `D`, `K` — for **any** value of `beta0`. Fixing `beta0 = 9` requires the
chart geometry, and the only bound available is `1 <= beta0 <= 9` (the lower bound is the
`1/d` chart `theta`-Jacobian of [h4-k1-data-consumer-cart](h4-k1-data-consumer-cart.md)). Hence
`28 <= b0 <= 36`; the contract takes the safe upper bound 36. Strict closure would need H1 and
H2 closed, which are separate leaves and are not closed (see
[H-ROUND3.md](H-ROUND3.md) section k1). The status is therefore **proved-conditional**, and it
cannot be upgraded by any further bookkeeping.

**Corollary for the parent.** The (D) ledger's `b0 = 36` is a theorem of the bookkeeping given
`beta0 = 9`, `beta1 = 0`, `P = D = 3`, `K = 9`, and it is invariant under the corrected
p-exponent. So the contract's (D) line and `B_N = 36` stand; what the p-correction moves is the
`REM_C8` and `KAPPA_o1` lines (re-based in
[h4-k1-data-contract-correct](h4-k1-data-contract-correct.md)), not the d-ledger.

## 7. Checks

    uv run totum three_bodies/leaves/h4-k1-data-beta0-ledger-reconcile.totum.py
    uv run totum --sorries three_bodies/leaves/h4-k1-data-beta0-ledger-reconcile.totum.py
    uv run ruff check three_bodies/leaves/h4-k1-data-beta0-ledger-reconcile.totum.py
    uv run ruff format --check three_bodies/leaves/h4-k1-data-beta0-ledger-reconcile.totum.py

The first prints the four lines shown in the program and reports
`not finished (13 theorems; resting 1 on sorry)`. Twelve theorems pass on exact rationals:

1. the symbol table (two meanings of `beta0`, and `beta0' = 9`);
2. the general ledger `(L)` for four parameter sets (the contract, a Cartesian re-statement, a
   nonzero per-order slope, and an unequal-offset control);
3. the two 27s are `K P` and `K D`, and coincide because `P = D`; with `P = 3`, `D = 2` the
   constant is 18 and `b0 = 27`;
4. `b0 = 36`, `b1 = 0`;
5. `P3` exponent `12/(n-3)` for `n = 4 .. 59`;
6. `P4` exponent `36/N` for `N = 1 .. 59`;
7. the `C^9` Cauchy count bounds `beta0 <= 9` (all multi-indices of order at most 9);
8. the d-exponent model of H1's induction stays 0 for every step to order `n` (`beta1 = 0`;
   the induction itself is J1);
9. no further power of d (three pinned sources sum to 36; ledger `-36` for every `N`);
10. the corrected p-exponent leaves `b0 = 36` (reindex `N + 32`) and the corrected `P3` analog
    `12/(n-8)`;
11. the d-free leaf's `beta0 = 0` would give `b0 = 27` (negative control);
12. the two-sided bound `1 <= beta0 <= 9`, hence `28 <= b0 <= 36`.

The thirteenth is the named `sorry` J1 to J4. No float is used. `ruff check` and
`ruff format --check` pass. Full-repo checks, the test suite and `--sorries` on
`general_theorem.totum.py` were not run here (final-judge scope). No file other than these two
owned files was created or edited; no commit was made.
