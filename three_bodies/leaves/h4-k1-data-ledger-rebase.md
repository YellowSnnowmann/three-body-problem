# H4 k1: the W^9 ledger re-based — the consumer's norm, and the precise obstruction

Lemma `h4-k1-data-ledger-rebase`, kind computation. It serves S4a and the
`(D)` ledger of
[r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md)
(sections 4, 6, 8). Program:
[h4-k1-data-ledger-rebase.chem.py](h4-k1-data-ledger-rebase.chem.py).

**Status: reduced.** The lemma asks to re-base the contract's `W^9 eps`
bookkeeping to `beta0 = beta1 = 0`, giving `b0 = 27`, and to decide whether the
H41/H44/H64 consumers can be fed from the *Cartesian* S4a (`beta0 = 0`) instead
of the chart S4a. This leaf settles every step the question has, corrects the
previous attack's error, and reduces the remainder to one precise open analytic
fact.

* **The ledger is proved** (section 1). `b0 = beta0 + 27 beta1 + 27`,
  `b1 = beta1`. With `beta1 = 0`, `b0 = beta0 + 27`, so **`b0 = 27` holds
  exactly when `beta0 = 0`** (`b0_is_27_exactly_when_beta0_is_0`).
* **The consumer's norm is the CHART `C^9` norm** (section 2), read: the line
  that carries `beta0` is `A5'` of the H41 graph transform, a chart `C^6` norm
  in `(lambda, T, y)`. The contract feeds it, up to a d-free constant, from
  `CL_W`'s `W^9 eps` (the `(D)` bound), where `eps := ||Z||_{C^9}` in
  `(lambda, theta, t, z)` is a chart `C^9` norm. So `A5'` carries
  `b0 = 27 + beta0`, and that `beta0` is the d-power of the chart `C^9` norm
  `eps`.
* **The two norms are not d-equivalent** (section 3). The chart has a d-scaled
  `theta` direction: `|dV'/dtheta|/|V'| = 1/(1-e)` exactly, and `1-e >= c1 d`
  on the band, so the chart-polydisc radii in `theta` and `t` are of order `d`
  and no d-free constant compares the chart `C^9` norm to the Cartesian one.
  (The Cauchy route costs are `d^-9` and `d^-9/2`; they are route factors, not
  the norms.)
* **The Cartesian `C^9` norm is d-free** (section 4): `beta0 = 0`. This is the
  tree's reading ([cart-c9-cauchy](h4-k1-data-cart-c9-cauchy.md),
  [cart-displacement](h4-k1-data-cart-displacement.md)). The previous attack's
  opposite claim (`beta0 = 9/2 - w`) was the lossy **sup-Cauchy route bound**,
  not a lower bound on the true exponent, and is **withdrawn**.
* **Hence `b0 = 27` is not available to the contract**: it needs the CHART
  `C^9` norm to be d-free, and the consumer's norm is the chart norm. The exact
  chart exponent is open in `[0, 9]` (the chart Cauchy gives the safe upper
  bound `9`); the honest ledger is `27 <= b0 <= 36`, and the contract's safe
  `b0 = 36` stands (section 5).

Nothing is weakened. The premise `beta0 = 0` is *reported* through its exact
consequences, not assumed; the fork "Cartesian norm vs chart norm" is made
explicit; and the previous attack's Cartesian leg is refuted and replaced.

## Sources, and what was read

* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md),
  sections 0, 1, 4, 8. **Read in full.** Used: the setting `Y = (lambda, b)`,
  `b = (theta, t, z)`; `eps := ||Z||_{C^9}`; `W = C_W p^-3 d^-3` from NF_freq;
  `W^9 eps`; `n = N + 27`; `b0 = beta0 + 27 beta1 + 27`, `b1 = beta1`; the
  `CL_W` proof; the `P3`, `P4` lines and the `A2'`/`A5'`/`A6` entries.
* [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md), sections
  0–6. **Read in full.** Used: the chart `C^9` result `beta0 = 9` and its
  source (the `tau`/`theta` polydisc radii `~d`, "the `d^-9` is only the Cauchy
  cost of the `tau` and `theta`"), and the explicit remark that `9` is not
  claimed sharp.
* [r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md),
  section 1 (the explicit inverse `Psi`), section 3 (counterexample C), section
  4 (the corrected statement), **read in full.** Used: `V = (k0/Lambda)(-sin th
  ehat + (e + cos th) nhat)`, `|dV/dtheta|/|V| = 1/(1-e)`, `1-e_0 >= c_1 d`,
  and the `theta`-radius `sigma'(1-e_0)`.
* [h4-k1-data-consumer-cart](h4-k1-data-consumer-cart.md), **read in full.**
  Used: the exact consumer line (`A5'` = `(D)`, fed by `CL_W`'s `W^9 eps`;
  `A2'` is
  `NF_freq`, insensitive to `beta0`; H44 route B and H64 width insensitive to
  `beta0`); and the structural remark that the chart `theta`-direction is
  d-scaled (its own lower bound `beta0 >= 1` is a read, with a named
  non-cancellation sorry there).
* [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md),
  sections 1, 2, 6. **Read.** Used: the tube widths (`|y|` in `Y'`,
  `c_m |y|^-1/2` in `V'`, d-free inner), the H1 weight `|Z_n| <= C_n |p|^n
  |y|^-3`, the centre-preserving flows, and `beta1 = 0`.
* [h4-k1-data-cart-c9-cauchy](h4-k1-data-cart-c9-cauchy.md), **read in full.**
  Used: the V'-grading of `Z_n` (the degree-`k` part is
  `~ p^(6+3k)|y|^(-3-3k/2)`), the ninth-V'-derivative d-freeness, and its own
  `S2`, open there but closed by the sibling cart-displacement. This is a
  *sibling* of the previous attack and proves the
  opposite of what the previous attack quoted it for.
* [h4-k1-data-cart-displacement](h4-k1-data-cart-displacement.md), header and
  sections 1, 2, 5, 6. **Read.** Used: the same V'-grading resolution of the
  Cartesian `C^9` d-question and the statement that it does not hand `b0 = 27`
  to the contract because the consumers use the chart `C^9`.
* [r2-g2-graph-transform-d-dependent-constants](r2-g2-graph-transform-d-dependent-constants.md),
  sections 1, 2, 5, 7. **Read.** Used: the hypotheses `A2'`–`A6'` with exponents
  `b2`–`b5`, `a3`, and the threshold `e0 = max{...}`; `b5 = b0`.
* [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md)
  is the induction leaf above; the pointwise clock absorption `|c| |y|^-3 <=
  C |p|^-3` is in
  [h4-k1-data-cart-clock-cancel](h4-k1-data-cart-clock-cancel.md) sections 0, 2,
  **read.**

The previous version of this leaf, **read**, is superseded. No outside paper is
used. Cauchy on a polydisc, the chain rule and the mean-value bound are textbook
facts, **not looked up**. No float run is used; every number in the program is
an exact rational. No source is cited on the strength of a quotation.

Joins that no program checks: **J1** the contract's `CL_W` bookkeeping;
**J2** the consumer line (`A5'` = `CL_W`'s `eps`) and the `A2'`/H44/H64
insensitivity; **J3** the chart polydisc radii of order `d` (the `theta`/`t`
radii, and `1-e_0 >= c1 d`); **J4** the exact chart inverse and the identity
`|dV/dtheta|/|V| = 1/(1-e)`; **J5** the Cartesian V'-grading and its closure
`S2`. J4 and J5 are the load-bearing dynamics; J4's identity is machine-checked
in the outer-chart leaf, J5's closure `S2` is given in
[cart-displacement](h4-k1-data-cart-displacement.md) (its Lemmas N1/N2), itself
conditional on its `H1` — it is not open in cart-c9-cauchy.

## 0. The statement, and the answer

The contract's `CL_W` writes the remainder in the chart `Y = (lambda, b)`,
`b = (theta, t, z)`, as

    eps := ||Z||_{C^9 chart} <= C_n d^-(beta0 + beta1 n) p^n,            (S4a)

sets `W = C_W p^-3 d^-3`, takes `W eps <= 1`, and concludes that the exact and
normal-form return maps differ in `C^8(lambda, b)` by at most `C W^9 eps`. With
`n = N + 27` this is `C_N d^-(b0 + b1 N) p^N` with

    b0 = beta0 + 27 beta1 + 27,    b1 = beta1.                          (1)

**The answer.** `b0 = 27` requires `beta0 = 0`. The norm `eps` is the **chart**
`C^9` norm, and the chart has an intrinsic d-scaled direction, so a d-free bound
on the **Cartesian** `C^9` norm does not give `beta0 = 0` here. The re-base to
`b0 = 27` is therefore not available to the contract; `b0 = 36` is the safe
value. The rigor of "intrinsic d-scaled direction" is the exact identity
`|dV/dtheta|/|V| = 1/(1-e)` plus `1-e >= c1 d` (section 3); the residual open
fact is the exact chart exponent, not the existence of the d-scaling.

## 1. The ledger, and the single scalar

Generalise the weight: let `W = C_W p^-P d^-D` and apply it `K` times. Then
`W^K eps = C_W^K p^(-KP) d^(-KD) C_n d^-(beta0 + beta1 n) p^n`. Writing the
d-exponent and reindexing `n = N + K P`,

    d-exponent = -(K D + beta0 + beta1 (N + K P))
               = -(beta0 + K D + K P beta1) - beta1 N.

So `b0 = beta0 + K D + K P beta1`, `b1 = beta1`. The contract is `K = 9`,
`P = D = 3`, so `K D = K P = 27`: this is (1). The program checks the expansion
for `beta0 in 0..11`, `beta1 in 0..3`, `N in 0..59`
(`the_w_nine_bookkeeping_gives_the_ledger`).

The d-free induction gives `beta1 = 0`: the relative tube shrinks by
`sigma/(6n)` per Lie step and every constant is built from d-free numbers (sums,
products, quotients, one root). So

    beta1 = 0,    b0 = beta0 + 27.                                      (2)

**Hence `b0 = 27 <=> beta0 = 0`, and `b0 = 27 + beta0` is strictly increasing in
`beta0`** (`b0_is_27_exactly_when_beta0_is_0`). The whole re-base question is the
single scalar `beta0`: the d-power of the norm in S4a. The `27` in (2) is not in
dispute — it is the intrinsic `d^-27` of `W^9 = p^-27 d^-27`, built from
`|D^j omega| <= C_j p^-3 d^(-2-j)` at `j = 1`. What `beta0` decides is only
whether the remainder `eps` adds anything to it.

## 2. The consumer's norm is the chart `C^9` norm

The consumer line that carries `beta0` is `A5'` of the H41 graph transform
(section 1 of
[r2-g2-graph-transform-d-dependent-constants](r2-g2-graph-transform-d-dependent-constants.md)):

    A5':  ||r(., 0)||_{C^6} <= C d^(-b5) p^N,   in (lambda, T, y),   b5 = b0.

That is a `C^6` norm in the **reduced chart** `(lambda, T, y)`. The contract
feeds it from `CL_W`'s `(D)` bound: the exact and normal-form returns differ in
`C^8(lambda, b)` by at most `C W^9 eps`, so `A5'` is bounded, up to a d-free
constant, by `W^9 eps`, with `eps := ||Z||_{C^9}` in `(lambda, theta, t, z)`
(contract section 4; consumer-cart sections 1 and 4). Since
`W^9 = C_W^9 p^-27 d^-27`, `A5'` carries `d^-27` from the weight and the
d-power `beta0` of `eps`: that is `b0 = 27 + beta0`. It is not equal to `eps`
— different variables, different weight — but the `beta0` it carries is
`eps`'s, and `eps` is a chart `C^9` norm. The other entries are insensitive to
`beta0`: `A2'`'s `b2 = 3` comes from `NF_freq` (the Kepler rate on the arc),
the H44 pullback (route B) is d-free given J-xi and J-tide, and the H64 width
condition `a(B+J+10) < b0` needs only a fixed `B` (consumer-cart sections 1,
4). **The exact line is `A5'` alone.** So the `beta0` in (2) is the d-power of
a **chart** `C^9` norm, and nothing else.

This matters because "the Cartesian S4a" and "the chart S4a" are statements
about two different norms, and they do not coincide even up to a d-free
constant. Section 3 is that statement.

## 3. The chart and Cartesian `C^9` norms are not d-equivalent

**The exact fact.** The outer chart is the explicit right inverse (outer-chart
leaf, section 1)

    V = (k0/Lambda)(-sin th ehat + (e + cos th) nhat),        Y = r(cos th ehat + sin th nhat).

At apoapsis `th = pi`, `V = (k0/Lambda)(e-1) nhat` and `dV/dth = (k0/Lambda) ehat`,
so

    |dV/dth| / |V| = 1 / (1 - e).                                       (3)

This is an exact identity in the chart functions (machine-checked in the
outer-chart leaf), not an estimate. On the real band `1 - e^2 = 2 tau Lambda^2 /
(rho k0^2)` with `tau in [d/4, 8d]`, so `1 - e >= (1 - e^2)/2 >= c_1 d` with
`c_1 = Lambda_-^2 / (4 rho k0^2)`, d-free. So on the band

    1/(1 - e)  is in  [2, 1/(c_1 d)]  :  the chart theta direction is d-scaled. (4)

(The program checks the two ends: `1/(1-e) >= 2` for `1-e <= 1/2`,
`1/(1-e) <= 1/(c_1 d)` for `1-e >= c_1 d`.)

**The Cauchy consequence.** In chart variables `(tau, theta, Lambda, frame)`, the
polydisc about a real chart point with radii `sigma' d` in `tau`,
`sigma'(1-e_0)` in `theta`, `sigma'` in the rest lies in the inverse-chart tube
(outer-chart leaf, section 4, direction (I)); and `1-e_0 >= c_1 d`, so **both**
the `tau` and the `theta` radii are of order `d`. Cauchy for a multi-index with
`i` derivatives in `{tau, theta}` and `j` elsewhere, `i + j <= 9`, costs
`(i+j)! r0^-(i+j) d^-i <= 9! r0^-9 d^-9` times the d-free sup. So the chart
`C^9` Cauchy factor is `d^-9`
(`the_chart_cauchy_count_gives_beta0_at_most_nine`).

The Cartesian `C^9` Cauchy factor is smaller: the `V'`-derivative cost is
`|y|^(1/2)` (the tube width is `c_m |y|^-1/2`), which is `<= d^-1/2` at
apocentre `|y| ~ 4 rho k0/d`, so nine of them cost `d^-9/2`. The two Cauchy
**route** factors differ by `d^-9/2`
(`the_chart_and_cartesian_cauchy_factors_differ`):

    chart d^-9  vs  Cartesian d^-9/2.                                    (5)

(5) is the cost of the Cauchy route on each side, not a statement about the two
norms themselves — the true Cartesian norm is d-free, section 4. The genuine
non-equivalence is the exact Jacobian (3)–(4): a chart `theta`-derivative of a
function of `V'` is the Cartesian `V'`-derivative times `1/(1-e)`, which is
`>= 2` and grows like `1/(c_1 d)`. So no d-free constant bounds the chart `C^9`
norm by the Cartesian `C^9` norm: the chart's `theta` direction carries a
`d`-power the Cartesian norm does not see. That is the fork the lemma asks
about, made exact, and the consumer's norm is the chart one.

What (5) does **not** say is that the chart norm's *true* exponent is `9`: the
Cauchy step is lossy, and the source leaf itself says `9` "is not claimed sharp".
The true exponent is `<= 9`; its lower end is section 5.

## 4. The Cartesian `C^9` norm is d-free — and the previous attack is withdrawn

The previous attack of this leaf claimed the **plain Cartesian** `C^9` norm has
`beta0 = 9/2 - w > 0`. **That is wrong, and it is withdrawn.** Its argument was:
nine `V'`-derivatives from the H1 weight `|Z_n| <= C|p|^n|y|^-3` cost `|y|^(9/2)`,
and the weight absorbs only six, leaving `|y|^(3/2) ~ d^-3/2`. That is the best
the **sup**-Cauchy estimate gives for the *class* `{|F| <= C|p|^n|y|^-3}`, which
contains `F = |y|^(3/2)(V'_1)^9` (ninth `V'`-derivative `9!|y|^(3/2)`). A class
member is not `Z_n`; the inference "class saturates ⇒ `Z_n` attains it" is a
non-sequitur, and it is exactly what the sibling
[h4-k1-data-cart-c9-cauchy](h4-k1-data-cart-c9-cauchy.md) refuted
(`the_previous_cartesian_refutation_is_withdrawn`).

The correct reading, which this leaf now adopts, is the tree's:

* `Z_6` is `V'`-independent (`Psi = p^6 psi(q, Y', p^2)` has no `V'`), and the
  recursion `Z_(s+1) = {rho B, G_s} + rest - A rest` raises the `V'`-degree by
  one at a time through the bracket `{rho B, G} = p^3(d_{Y'}J' . d_{V'}G - V' .
  d_{Y'}G)`, at a cost of one factor `|y|^-3/2` (equivalently `p^3 |y|^-3/2`) per
  unit of degree. So the degree-`k` part of `Z_n` is `~p^(6+3k)|y|^(-3-3k/2)`
  (cart-c9-cauchy sections 3–4; cart-displacement section 5).
* A ninth `V'`-derivative needs degree `>= 9`, so its `|y|`-exponent is
  `3/2 - 3k/2 <= -12` for `k >= 9`, i.e. `<= r0^-12` — d-free. `Y'`-derivatives
  cost `1/|y| <= 16` and only lower the `|y|`-exponent.

Hence `||Z_n||_{C^9 Cartesian} <= C_n p^(n-3)` with **no power of `d`**;
`beta0 = 0` for the Cartesian norm
(`the_cartesian_c9_norm_is_d_free_by_the_v_prime_grading`). The closure of the
graded recursion across the nonlinear and mean terms is cart-c9-cauchy's `S2`;
the sibling [cart-displacement](h4-k1-data-cart-displacement.md) now gives it
(its Lemmas N1/N2 and the graded induction), conditional in turn on its `H1`.
So the Cartesian d-freeness is conditional on `H1` (J5), not on an open `S2`.

The previous attack's "self-contained Cartesian refutation" of the *previous
attack of this leaf* was therefore doubly wrong: it misquoted cart-c9-cauchy
(which proves `beta0 = 0`, not `> 0`) and it turned a route bound into a
statement about `Z_n`. Neither the chart obstruction nor the conclusion `b0 = 36`
depends on it: the obstruction is the **chart**, section 3.

## 5. The re-base, carried through

By section 1, `b0 = 27` requires `beta0 = 0`. By section 2, `beta0` is the
d-power of the **chart** `C^9` norm. By section 3, the chart norm is not
d-equivalent to the Cartesian norm — the chart's `theta`/`t` directions are
d-scaled with polydisc radii of order `d` — so the Cartesian d-freeness of
section 4 does **not** give `beta0 = 0` for the consumer's norm. Therefore:

* **`b0 = 27` is not available to the contract.** It would need the chart `C^9`
  norm of `Z_n` to be d-free, i.e. `||Z_n||_{C^9 chart} <= C p^n`. The chart
  Cauchy gives the safe upper bound `beta0 <= 9`, hence `b0 <= 36`; and the
  chart's relative d-scaling of `theta` (`1/(1-e) >= 2`, up to `1/(c_1 d)`,
  equation (4)) makes the chart norm *not* d-free structurally, though no lower
  bound `beta0 >= a > 0` is proved here. (consumer-cart's structural
  `beta0 >= 1` would tighten this to `28 <= b0 <= 36`, as
  [beta0-ledger-reconcile](h4-k1-data-beta0-ledger-reconcile.md) writes it, but
  it rests on a named non-cancellation sorry there; this leaf declines it and
  reports the unconditional ledger.) **The honest chart ledger is
  `0 <= beta0 <= 9`, i.e. `27 <= b0 <= 36`, and the contract's safe value is
  `beta0 = 9`, `b0 = 36`.**
* **`b0 = 36` stands** as the value the contract must use while the consumer's
  norm is the chart `C^9` norm. The `d^-9` and the `d^-27` are the two pinned
  sources; no further power of `d` enters the `(D)` ledger.

**Downstream, parameterised by `beta0`** (re-derived in exact arithmetic):

| quantity | `beta0 = 0` (unavailable) | chart `beta0` in `[0, 9]` |
|---|---|---|
| `b0 = beta0 + 27` | `27` | `[27, 36]` (contract: `36`) |
| P3: `p <= c d^((beta0+3)/(n-3))` | `3/(n-3)` | `[3/(n-3), 12/(n-3)]` |
| P4: `p <= c_N d^(b0/N)` | `27/N` | `[27/N, 36/N]` |
| F4/P2: `p^4 <= c kappa_0 d^(b2)` | `b2/4` (no `beta0`) | same (no `beta0`) |

P3 is implied by P4 as before. The F4/P2 line is governed by the A2 constant
`b2 in [5/2, 3]` (exponent `5/8` to `3/4` in the `p^12` chart) or `b2 = 0` in
the `ell` chart; it never contains `beta0`. The contract's `A6 p <= p0` entry
bundles this F4/P2 line with `A5`'s `M5`, whose exponent `(a3+b5)/(N-M-5)`
carries `b5 = b0`; the `b0`-carrying part is therefore the `P4` row (with
`a3 = 0`, `P4`'s `b0/N` implies `M5`), not the F4/P2 line. So the whole of `A6`
is not beta0-free; only its F4/P2 part is. The P4-vs-F4 crossover
moves with `b0`: `N >= 44` for `b0 = 27`, `N >= 58` for `b0 = 36`, `N >= 45` for
`b0 = 28` (`p3_exponent_is_beta0_plus_three_over_n_minus_three`,
`p4_exponent_is_b0_over_N`, `the_f4_p2_threshold_does_not_contain_beta0`,
`the_p4_a6_crossover_for_b0_27_36_and_28`). Because `b0` is finite and positive
for every value in `[27, 36]`, the `(D)` smallness `p <= c_N d^(b0/N)` holds for
small `p`: the correction is a constant, not a failure of the method.

**What the consumer would need to be fed from the Cartesian statement.** The
consumer's line `A5'` is a chart `C^6` norm. To feed it from a Cartesian bound
one must either (i) prove the chart `C^9` norm d-free, closing the gap of
section 3 at the *chart* norm — not the Cartesian one — or (ii) re-express the
H41 graph transform in Cartesian coordinates. Route (ii) reintroduces the chart
Jacobian `d^-1` per `theta`/`t`-derivative (equation (4)) at the place where the
normal-form coordinates are pulled back to the section, so it does not remove the
`d`-power; it relocates it. Neither is done, and the chart line `A5'` is the exact
place it is wanted.

## 6. Status, sorries and joins

**Status: reduced.** Proved here (exact rationals, no `sorry`): the ledger (1);
the reduction `b0 = 27 <=> beta0 = 0` (section 1); the chart Cauchy count
`beta0 <= 9` (section 3); the theta-Jacobian non-equivalence (3)–(4) and the
route-factor arithmetic (5); the Cartesian
V'-grading d-freeness (section 4); and the downstream table (section 5). Reduced
to a precise open statement: the exact d-power of the **chart** `C^9` norm of
`Z_n`, which is the single analytic fact the re-base turns on (section 5). The
previous attack's Cartesian refutation is withdrawn (section 4).

Named sorries (the program's `--sorries` lists exactly these six, all inside
`the_open_items_and_the_reads`):

1. **READ** — the consumer's norm is the chart `C^9` norm (`A5'` is fed by
   `CL_W`'s `W^9 eps`, so it carries `b0 = 27 + beta0` with `beta0` the
   d-power of the chart `C^9` norm `eps`); the `A2'`/H44/H64 insensitivity.
2. **READ** — the chart polydisc radii in `theta`, `t` are of order `d`
   (`1-e_0 >= c1 d`), the source of the chart `d^-9`.
3. **READ** — the exact chart inverse and the identity `|dV/dtheta|/|V| =
   1/(1-e)` (machine-checked in the outer-chart leaf).
4. **READ** — the Cartesian V'-grading and its closure (`S2` of cart-c9-cauchy,
   given by cart-displacement's graded induction, conditional on its `H1`).
5. **READ** — the contract's `CL_W` bookkeeping and `P3`/`P4`/`A6` (the F4/P2
   part of `A6`; its `M5` part carries `b5 = b0` and sits under `P4`).
6. **OPEN** — the exact chart `C^9` d-power `beta0`, in `[0, 9]`; its positivity
   is structural (equation (4)) but not proved as a lower bound. (The
   `beta0 >= 1` of consumer-cart would sharpen the ledger to `28 <= b0 <= 36`;
   it is not used because it rests on a named non-cancellation sorry.)

Joins made only by reading: J1–J5 of the source list. The one open reduction is
item 6, the exact chart exponent; it does not change the conclusion that
`b0 = 27` is unavailable, because that conclusion only needs the chart norm to
differ from the Cartesian norm (section 3), which is proved. Strict closure is
not met: the exponent is open, and even the half that is proved (`beta0 <= 9`)
rests on the read joins J1–J5. The independent verdict for this repair round
confirmed the chain; a fresh recheck after these wording repairs is still
required.

**Consequence for the parent.** The round-3 verdict in
[H-ROUND3.md](H-ROUND3.md) ("the d-free leaf's `0` would wrongly give `b0 = 27`")
is correct, and now for the right reason: `beta0 = 0` holds for the *Cartesian*
`C^9` norm but not for the *chart* `C^9` norm the consumer measures, so the
contract keeps `beta0 = 9`, `beta1 = 0`, `b0 = 36`, conditional on the chart S4a.
The `S4a-RESCUE` of [h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md) is about the
`p`-exponent, not the `d`-exponent, and does not affect this ledger.

## 7. Checks

    uv run chemlean three_bodies/leaves/h4-k1-data-ledger-rebase.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-ledger-rebase.chem.py
    uv run ruff check three_bodies/leaves/h4-k1-data-ledger-rebase.chem.py
    uv run ruff format --check three_bodies/leaves/h4-k1-data-ledger-rebase.chem.py

The first prints the four summary lines and reports
`not finished (12 theorems; resting 1 on sorry)`; the second lists the six items
of section 6. `ruff check` reports `All checks passed!` and `ruff format --check`
reports `1 file already formatted`. Twelve theorems pass on exact rationals: the
general ledger; `b0 = 27 <=> beta0 = 0`; the chart Cauchy count `beta0 <= 9` and
`b0 <= 36`; the relative d-scaling of the chart `theta` direction; the chart-vs-
Cartesian Cauchy-factor gap `9/2`; the Cartesian V'-grading d-freeness; the
withdrawal of the previous refutation; `P3`, `P4`, the F4/P2 part of `A6`, and
the three crossovers. No float run. Only the two owned files were written; no
other leaf, note, chemlean source or the main checkout was touched. Full-repo
checks, `--sorries` on `general_theorem.chem.py`, and the test suite belong to
the final judge.
