# H4 k1: the Cartesian `C^9` **is** `d`-free — the previous refutation is refuted

Lemma `h4-k1-data-cart-c9-cauchy`. Program:
[h4-k1-data-cart-c9-cauchy.chem.py](h4-k1-data-cart-c9-cauchy.chem.py).

**Status: proved-conditional.** The exact claim holds: the plain Cartesian `C^9` of `Z_n` is
`d`-free, `beta0 = 0`. The one open reduction of the previous round (the closure `S2`, the
nonlinear remainder and the mean part) is now supplied by the sibling
[cart-displacement](h4-k1-data-cart-displacement.md) (Lemmas N1/N2 and Lemma G) and enters as the
read join `J6`, not as a `sorry`. The leaf is conditional on `H1` (read, `J1`, itself conditional).
What remains unshown is the textbook Cauchy `S1` and the separate downstream items `S3`, `S4`; none
of the three is about the `d`-power of the exact claim.

This leaf attacks the lemma itself and overturns the previous verdict. The previous
attempt reported "refuted": it argued that the plain Cartesian `C^9` norm of `Z_n` carries
`d^(-3/2)` (`beta0 = 3/2`), because a `V'`-derivative costs `|y|^(1/2)` and the weight `|y|^-3`
absorbs only six of the nine. That refutation is **wrong as a refutation of the lemma**. What it
actually shows is only that the lemma's *stated reason* is invalid: the weight/cauchy count alone
does not bound the derivatives. It does **not** show `beta0 = 0` is false, and in fact `beta0 = 0`
is true.

The reason is a **grading of the `V'`-dependence** the previous attempt did not use.

* `Z_n`'s `V'`-dependence is not the generic `V'`-dependence of a function of size `|y|^-3`. It is
  generated, `V'`-degree by `V'`-degree, by the outer Hamiltonian `rho B = p^2 rho J'`,
  `J' = |V'|^2/2 - k_0/|Y'|`.
* Each unit of `V'`-degree costs a factor `p^3 |y|^(-3/2)` in the weighted sup (section 4). On the
  band `|y| ~ d^(-1)` this is `p^3 d^(3/2) < 1` (since `p <= c d^(1/4)`), so **higher `V'`-degree
  is suppressed**, not amplified.
* Hence the degree-`k` part of `Z_n` is `~ |y|^(-3-3k/2)`, and the ninth `V'`-derivative
  `d_(V')^9 Z_n`, which needs `k >= 9`, is at least `|y|^(-12)` in decay: a `d`-free constant. The
  crude Cauchy bound `|y|^(3/2)` (hence `d^(-1/2)` per derivative) is not attained because it
  bounds `Z_n` by the wrong class `{|F| <= C|p|^n |y|^-3}`, which contains functions far larger
  than `Z_n` (section 5, the counterexample `F = |y|^(3/2)(V'_1)^9`).

So the lemma holds: **`||Z_n||_{C^9} <= C_n p^(n-3)` with no power of `d`, `beta0 = 0`**, the plain
Cartesian `C^9` norm. What the previous attempt refuted was its own too-crude estimate. The
downstream split (section 6) is unchanged and is *not* what makes `beta0 = 0` false: the consumers
need the **chart** `C^9`, a different norm (see the note there).

What is left open and named: the closure of the graded induction across the nonlinear remainder
terms is now a read join (`J6`) to the sibling, not a sorry. The unshown steps that remain are the
textbook Cauchy (`S1`), the separate `p`-exponent (`S3`), and the chart transfer to the consumers
(`S4`). `S1` supports the exact claim and is textbook (not looked up); `S3` and `S4` are separate.
None of them is `beta0 = 0`.

## 0. Sources, and what was read

Read in full for this attack:

* [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md). Used: section 1
  (the variables `(q,u,Y',V')`, the tube `T_tau(c)` with widths `a_q, a_u, |y| (Y')`,
  `c_m |y|^(-1/2) (V')`; the real set `|y| >= r0 = 1/16`, `|y| <= 4 rho k0/d`,
  `|v| <= sqrt(2 k0)|y|^(-1/2)`), section 2 (Lemma C), section 4 (the recursion identity), section 6
  (**H1**: `|Z_n| <= C_n |p|^n |y|^-3`, `Z_6 = -(Psi - A Psi)`, `Z_(s+1) = {rho B, G_s} + rest - A rest`,
  `G_s = chi Z_s`, all constants d-free).
* [h4-k1-data-cart-normal-form](h4-k1-data-cart-normal-form.md). Used: section 1 (the same tube and
  real set; `rho B = p^2 rho J'`, `{F,G}_p = {F,G}_in + (p/rho){F,G}_out`), section 3 (**`Psi` has
  no `u` and no `V'` dependence**, so `Z_6` is `V'`-independent), section 5 (the brackets B1, B2),
  section 6 (the same recursion and weight table). This is the leaf that proves H1's analytic facts.
* [r2-g1-h21-data-exact-weights](r2-g1-h21-data-exact-weights.md), header and sections 1-3.
  Used: `Y' = p^2 Y`, `V' = V/p`, `Psi = p^6 psi` with `|psi| <= M|y|^-3`, weight `6`.
* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md), sections 0, 1, 4.
  Used: `eps := ||Z||_{C^9}` in the **chart** coordinates `(lambda,b)`, `W = C_W p^-3 d^-3`, and the
  ledger `b0 = beta0 + 27 beta1 + 27`.
* [h4-k1-data-cart-c9-cauchy](h4-k1-data-cart-c9-cauchy.md), the previous attempt, **read in full.**
  Its counterexample `F = |y|^(3/2)(V'_1)^9` and its absorption table are reused and re-examined.

Read in part: [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md) (sections 3, 4),
[h4-k1-data-consumer-cart](h4-k1-data-consumer-cart.md) (header and section 3),
[h4-k1-data-ledger-rebase](h4-k1-data-ledger-rebase.md) (sections 4, 5),
[h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md) (header).

Read in full for this repair round, because `S2` is closed by reading them:
[h4-k1-data-cart-displacement](h4-k1-data-cart-displacement.md) — the sibling's graded norm
`[[F]] = sup sum_k |F^[k]| |y|^(3+3k/2)`, its Lemmas N1-N4, its Lemma G (the graded induction), and
the `C^9` extraction (7) of its section 6. That leaf is itself conditional on `H1` and carries its
own textbook `sorry` for the flow existence; `J6` inherits both.

No outside paper is used. Cauchy on a polydisc, the maximum-modulus principle, the Lipschitz
estimate for a holomorphic function on a polydisc, and the iteration of a Cauchy estimate are
textbook facts, **not looked up**. No float run is used; every number in the program is exact.

## 1. The claim, and the two derivative costs

The lemma asks: on the d-free relative Cartesian tube, a `Y'_i`-derivative costs `1/(sigma|y|)`, a
`V'_i`-derivative costs `|y|^(1/2)/(c_m sigma)`, and together with the weight `|y|^-3` every monomial
of `||Z_n||_{C^9}` is d-free, so `beta0 = 0`.

Both costs are right. On `T_tau(c)` the `Y'` width is `tau|y|` and the `V'` width is
`tau c_m |y|^(-1/2)`, so (the d-free leaf's Lemma C, read)

    |d_(Y'_i) F| <= N |p|^a |y|^-3 / (delta |y|),     cost 1/|y|,
    |d_(V'_i) F| <= N |p|^a |y|^(-5/2) / (delta c_m),  cost |y|^(1/2)/(c_m delta).

For a multi-index with `k_y` `Y'`-derivatives and `k_v` `V'`-derivatives,
`|d^alpha Z_n| <= C_n |p|^n |y|^(-3 - k_y + k_v/2) (delta^-1 max(1,1/c_m))^(k_y+k_v)`. This is what
the previous attempt wrote, and it is correct.

**The previous attempt's inference.** It then said: the `C^9` norm needs `k_v = 9`, the surviving
`|y|`-exponent is `-3 + 9/2 = 3/2 > 0`, so `|d_(V'_1)^9 Z_n|` is `d^(-3/2)` and `beta0 = 3/2`. The
arithmetic `-3 + 9/2 = 3/2` is right; the **inference to `Z_n` is not.** The estimate
`sup |Z_n| <= C_n |p|^n |y|^-3` is the only input, and it is an estimate of the **sup**, not of the
`V'`-structure. Section 4 shows the `V'`-structure is graded, and the crude count is therefore
unattained.

## 2. The previous counterexample, and why it is not `Z_n`

The previous attempt's counterexample is `F(z) = |y|^(3/2) (V'_1)^9`. On the tube `|V'_1| <=
C|y|^(-1/2)`, so `|F| <= C^9 |y|^(3/2-9/2) = C^9 |y|^-3`, i.e. `F` obeys the weighted sup. And
`d_(V'_1)^9 F = 9! |y|^(3/2)`, which is `d^(-3/2)` on the band. So the *class*
`{|F| <= C|p|^n |y|^-3}` contains a function with a `d^(-3/2)` ninth `V'`-derivative. That is pure
analysis and it is right. It proves that the implication

    (sup bound |F| <= C|p|^n |y|^-3)  ==>  (d-free C^9)

is **false for the class**. It does **not** prove it false for `Z_n`. The whole question is whether
`Z_n` is close to `F` in `C^9`, i.e. whether `Z_n` also has a `V'`-degree-nine part of size
`|y|^(3/2)`. Section 4 shows it does not: its `V'`-degree-nine part is `~|y|^-12`, a factor
`|y|^(-27/2)` smaller.

## 3. The graded structure of the `V'`-dependence

Write `Z = sum_(k>=0) Z^[k]` for the splitting by `V'`-degree (`Z^[k]` is the part of `V'`-degree
`k`). The outer bracket is, with `J' = V'.V'/2 - k_0|Y'|^-1` and `rho B = p^2 rho J'`,

    {rho B, G} = {rho B,G}_in + (p/rho){rho B,G}_out = p^3 {J',G}_out,
    {J',G}_out = d_(Y') J' . d_(V') G - V' . d_(Y') G,                        (3)

since `rho B` has no inner variable. Its `V'`-degree-`k` part is

    {J',G}_out^[k] = - V' . (d_(Y') G)^[k-1] + d_(Y') J' . (d_(V') G)^[k+1].   (4)

The first term **raises** the degree (`V'` is degree 1, `d_(Y')` keeps the degree); the second
**lowers** it (`d_(V')` drops the degree by 1). So `{J',G}_out` feeds degree `k` from degree `k-1`
and degree `k+1` of `G`, and never from degree `k`.

**The unit cost of raising the degree by one.**

    |p^3 V' . (d_(Y') G)^[k-1]| <= p^3 |V'| . |d_(Y') G^[k-1]|
                               <= p^3 . C|y|^(-1/2) . |G^[k-1]| / (sigma |y|)
                                = (C/sigma) p^3 |y|^(-3/2) |G^[k-1]|.        (5)

Here `|V'| <= C|y|^(-1/2)` on the tube, and `|d_(Y') G^[k-1]| <= |G^[k-1]|/(sigma|y|)` because `G^[k-1]`
is holomorphic on the `Y'`-polydisc of radius `sigma|y|` (Cauchy in one variable, a textbook step).
The second term of (4) costs the same:

    |p^3 d_(Y') J' . (d_(V') G)^[k+1]| <= p^3 . C|y|^(-2) . C|y|^(1/2) |G^[k+1]|
                                       = (C/sigma) p^3 |y|^(-3/2) |G^[k+1]|,    (6)

because `|d_(Y') J'| <= C|y|^-2` (cart-normal-form (4)) and `|d_(V') G^[k+1]| <= C|y|^(1/2) |G^[k+1]|`.
So **every degree step brings one factor `A := p^3 |y|^(-3/2)`** (`+` d-free constants).

**The inner and outer bracket legs do not beat (5).** A bracket that raises the degree by an inner
`(q,u)` derivative acts on the sizes only — the inner widths `a_q, a_u` are d-free — so from factors
of degree `k_1, k_2` with `k_1+k_2 = k` it gives degree `k` with magnitude `|F^[k_1]| |G^[k_2]|`
times a d-free constant: at most `|y|^(-6-3k/2)`, three powers *more* decay than the chain
`|y|^(-3-3k/2)`. An outer bracket is the sum of `d_(Y')F . d_(V')G` and `d_(V')F . d_(Y')G`; each
costs one `|y|^-1` from its `Y'`-derivative and one `|y|^(1/2)` from its `V'`-derivative, so a
product of graded pieces of total degree `k` is `O(|y|^(-13/2-3k/2))` (not the `-8` of an earlier
draft), still strictly faster than the chain. So the least-decaying degree-raising leg is (5), with
cost `A` per degree.

**The nonlinear remainder is larger than the chain pointwise, by a `d`-free factor.** A product term
of degree `k` is `O(|y|^(-6-3k/2))`, which at `|y| = r0` is `r0^-3 = 16^3` *larger* than the chain
`|y|^(-3-3k/2)`, not smaller: the difference is exactly one factor `|y|^-3`. Since `|y| >= r0` and
`r0 <= 1`, that factor is at most `r0^-3`, a **d-free constant**. So such a remainder is bounded by
`r0^-3` times the chain's size — equivalently the extra `p^3` of the higher homological weight
`s+6` versus `s+3` — and folds into a d-free constant. This is the precise sense in which the
nonlinear terms are d-free, and it is why they cannot be dropped pointwise. The recursion for the
degree-`k` sup is

    |Z_(s+1)^[k]| <= (C/sigma) c_chi A (|Z_s^[k-1]| + (k+1)|Z_s^[k+1]|) + (nonlinear).  (7)

(The `k+1` is the contraction `V'^[k+1] -> d_(V') -> V'^[k]`; `c_chi = 5 pi/3` is the primitive
constant of the induction.) The nonlinear terms and the mean part `M_s` are **not** bounded
term-by-term here. The closure of (7) across them, for `6 <= s <= n-1`, is proved in the sibling
[cart-displacement](h4-k1-data-cart-displacement.md) as Lemma G, on the graded norm
`[[F]] = sup sum_k |F^[k]| |y|^(3+3k/2)`: its Lemma N1(a) is exactly the `r0^-3` product factor,
its Lemma N2 the `p^3` contraction of `{rho B,.}`, and its Lemma G the scalar majorant. That is a
read join (`J6`), not an open reduction of this leaf.

## 4. The `V'`-degree of `Z_n`, and `beta0 = 0`

**Base.** `Z_6 = -(Psi - A Psi)`, and `Psi = p^6 psi(q,Y',p^2)` has no `V'`-dependence
(cart-normal-form, section 3). So `Z_6^[0] = Z_6`, `Z_6^[k>0] = 0`, and `|Z_6| <= C|p|^6 |y|^-3`.

**Chain.** Iterating (7) from the base, the pure up-chain to degree `k` costs `A^k = p^(3k)
|y|^(-3k/2)`, so the degree-`k` part of `Z_n` obeys

    |Z_n^[k]| <= C_n,k p^(6+3k) |y|^(-3-3k/2)                                 (8)

for a d-free `C_n,k` (the up-chain has no `k+1` contraction; the `k+1` term only *adds* a
same-`A`-cost leg and, by (6), gives at least the same decay). Equivalently, in the recursion form
the crude closure `|Z_s^[k]| <= A^(s-6) |Z_6|` holds for every `k`, so

    |Z_n^[k]| <= C p^(3n-12) |y|^(6-3n/2) .                                    (9)

**The ninth `V'`-derivative.** For `Z_n^[k] = sum c_beta (V')^beta` (`|beta| = k`), a ninth `V'`
derivative multiplies the coefficient by at most `k!/(k-9)!` and leaves `|V'|^(k-9)`, so

    |d_(V')^9 Z_n^[k]| <= (k!/(k-9)!) |Z_n^[k]| |V'|^-9,   |V'|^-9 = |y|^(9/2),

and only `k >= 9` contribute. Using (8), with `k >= 9`,

    |d_(V')^9 Z_n^[k]| <= C_n,k (k!/(k-9)!) p^(6+3k) |y|^(-3-3k/2+9/2)
                        = C_n,k (k!/(k-9)!) p^(6+3k) |y|^(3/2-3k/2)
                        <= C_n,k (k!/(k-9)!) p^33 |y|^-12 ,

because `3/2 - 3k/2 <= 3/2 - 27/2 = -12` for `k >= 9` and `p^(6+3k) <= p^33`. Summing over the
finitely many `k <= n-6`, with `|y| >= r0`,

    |d_(V')^9 Z_n| <= C_n |p|^33 |y|^-12 <= C_n 16^12 |p|^33 ,                (10)

a **d-free** constant times `p^33`. (`16^12 = r0^-12`.) The recursion form (9) gives the sharper
`p`-power: `|d_(V')^9 Z_n^[k]| <= C (k!/(k-9)!) p^(3n-12) |y|^((21-3n)/2)`, and `(21-3n)/2 <= -12`
for `n >= 15`, so

    |d_(V')^9 Z_n| <= C_n p^(3n-12) <= C_n p^(n-3)     (n >= 7).              (11)

`Y'`-derivatives cost `1/|y| <= 16` (they *lower* the surviving `|y|`-exponent) and `(q,u)`-derivatives
are d-free; so every monomial of `||Z_n||_{C^9}` is d-free:

    ||Z_n||_{C^9} <= C_n p^(n-3),   no power of d,   beta0 = 0.               (12)

**Why (9) holds with the `k+1` leg.** The recursion (7) written for the crude norm
`D_(s,k) := sup |Z_s^[k]|` reads `D_(s+1,k) <= C c_chi A (D_(s,k-1) + (k+1) D_(s,k+1)) + (nonlinear)`,
the nonlinear term being d-free after the `r0^-3` fold of section 3.
Expanding `n-6` times, `D_(n,k) <= (C c_chi A)^(n-6) (number of walks 0->k in n-6 steps on
Z_(>=0)) D_(6,0) + (d-free constant)`, and the walk count is at most `2^(n-6)`. Every step multiplies by the
**same** `A`, so the `|y|`-decay is at least `A^(n-6) = |y|^(-3(n-6)/2)`, independent of `k`; with
`|Z_6| <= C|p|^6|y|^-3` this is (9) at exponent level. The program checks the arithmetic. The
nonlinear closure (`J6`) gives the same conclusion directly: `[[Z_n]] <= C_n p^n` on the graded norm
implies `|Z_n^[k]| <= C_n p^n |y|^(-3-3k/2)` for every `k`, and `p^n <= p^(n-3)` for `p <= 1`; the
ninth-derivative bound below is unchanged.

## 5. The previous "absorption table" re-examined

The previous attempt's table is the count `-3 + k_v/2` for `k_v = 0..9`, absorbed for `k_v <= 6`.
All correct, as written. But it is a table about the **sup** `|Z_n|`, not about the degree-`k_v` part
`Z_n^[k_v]`. The record `-3 + k_v/2` assumes the degree-`k_v` part is as large as the sup, i.e.
`~|p|^n |y|^-3`; section 4 shows it is `~p^(6+3k) |y|^(-3-3k/2)`, i.e. the seventh, eighth and ninth
derivatives see `|y|^(-3-7/2)`, `|y|^(-3-4)`, `|y|^(-3-9/2)`, all `<= |y|^-12`, not the table's
`|y|^(1/2)`, `|y|^1`, `|y|^(3/2)`. The two differ by exactly the missing `V'`-grading. The table's
"`beta0 = 9/2 - w`" formula is the statement `|Z_n^[9]| ~ |Z_n|`, which is false.

## 6. The consumers, and the exact line where the chart is indispensable

The contract's `eps := ||Z||_{C^9}` is the `C^9` norm in the **chart** coordinates
`(lambda,b) = (lambda, theta, t, z)` (contract, section 4), and `CL_W` rescales `b~ = Wb` with
`W = C_W p^-3 d^-3`. That is a *different norm* from the Cartesian one of this lemma. The chart's
`theta`-direction has Jacobian `|dV/dtheta|/|V| = 1/(1-e) >= c/d` on the band (consumer-cart,
citing the outer-chart counterexample C), so the chart `C^9` of `Z` carries at least `d^-1` however
small its Cartesian derivatives are. **This is the exact line where the reduced chart is
indispensable**: it is the pullback `d/dtheta` (and `d/dtau`), a chart-coordinate derivative, not a
Cartesian one. So this leaf's `beta0 = 0` is a statement about the plain Cartesian `C^9`, and it
does **not** by itself hand the consumers `b0 = 27`. The chart `C^9` `d`-power is a chart matter and
it stays. Its exact value is **not** proved here or by
[ledger-rebase](h4-k1-data-ledger-rebase.md): that leaf proves the ledger arithmetic and the safe
range `0 <= beta0 <= 9` (section 5), and `beta0 >= 1` appears in
[consumer-cart](h4-k1-data-consumer-cart.md) section 3 only modulo an unshown non-cancellation. So
`beta0 = 9` (hence `b0 = 36`) is the contract's **safe** chart value, not a proved equality. This
was issue (iii) of the independent verdict; it does not touch the exact Cartesian statement, which
is `beta0 = 0`.

What this leaf changes: the previous verdict "the Cartesian `C^9` is not d-free, `beta0 = 9/2 - w > 0`"
(quoted in [h4-k1-data-ledger-rebase](h4-k1-data-ledger-rebase.md) section 3 and relied on by its
"`b0 = 27` is unreachable") is wrong: the plain Cartesian `C^9` **is** d-free. The reason `b0 = 27`
is still not available to the consumers is the chart, not the Cartesian norm. The consumers' ledger
value `b0 = 36` stands as the contract's **safe** value (exact chart `beta0` in `[0, 9]`, open), but
now for a chart reason, not a Cartesian one.

## 7. Joins by reading

* **J1.** H1 of the d-free induction leaf (section 6 there): `|Z_n| <= C_n |p|^n |y|^-3`,
  `Z_6 = -(Psi - A Psi)`, `Z_(s+1) = {rho B,G_s} + rest - A rest`, `G_s = chi Z_s`, centre-preserving
  flows, d-free constants, with its own hypotheses R, N, S, J, O, D1.
* **J2.** The tube widths and real-set bounds `|y| >= r0 = 1/16`, `|y| <= 4 rho k0/d`,
  `|v| <= sqrt(2k0)|y|^(-1/2)` (d-free leaf, section 1; cart-normal-form, section 1). Only
  `|y| >= r0` is used below.
* **J3.** `Psi` has no `V'` (and no `u`) dependence, so `Z_6` is `V'`-independent (cart-normal-form,
  section 3, equation (D1) and the sentence after it). Read; it is the base of the grading.
* **J4.** `|d_(Y') J'| <= c_J |y|^-2`, `|d_(V') J'| <= c_J |y|^(-1/2)`, `J' = V'.V'/2 - k0|Y'|^-1`,
  `rho B = p^2 rho J'`, `{F,G}_p = {F,G}_in + (p/rho){F,G}_out` (cart-normal-form, sections 1, 4, 5).
* **J5.** The contract's `C^9`, `W`, and the ledger `b0 = beta0 + 27 beta1 + 27` (contract,
  sections 1(D), 4).
* **J6.** The closure of the graded recursion (7) across the nonlinear remainder and the mean part
  `M_s` over `6 <= s <= n-1`, with d-free constants (the previous `S2`): Lemmas N1 (the graded norm
  is a Banach algebra; products cost `r0^-3`), N2 (`[[{rho B,G}]] <= C_2 p^3 [[G]]`), N3, N4, and
  Lemma G (`[[Z_s]] <= C_s p^s`, `[[M_s]] <= m_s p^12`, d-free), with the `C^9` extraction (7), in
  [cart-displacement](h4-k1-data-cart-displacement.md) section 6. Read in full. The sibling is
  itself conditional on `H1` (its `J4`) and carries its own textbook `sorry` for the flow existence;
  this leaf inherits both.

No join is made by reading for the exponent arithmetic of the core: the grading leg costs (5), (6),
the chain (8) and the derivative bound (10) are shown here. The *d-freeness of the nonlinear
closure* is joined (`J6`) from the sibling; only its exponent shape is checked here.

## 8. Unshown steps (named)

* **S1 (textbook, not looked up).** Cauchy in one variable on the `Y'`- and `V'`-polydiscs of
  `T_tau(c)`, and the Lipschitz estimate `|d_(Y')G^[k]| <= |G^[k]|/(sigma|y|)`. This is the d-free
  leaf's Lemma C; the one-variable form is standard.
* **S2, retired (now the read join `J6`).** The closure of the graded recursion (7) across the
  nonlinear remainder terms and the mean part `M_s`, over the finitely many steps `6 <= s <= n-1`,
  with all constants d-free, is proved in the sibling as Lemma G with Lemmas N1/N2, and is read
  here. The sibling's `r0^-3` product factor is exactly the fold of section 3. It is no longer a
  `sorry` of this leaf. Nothing about `d` remains open in this closure; what is inherited is the
  sibling's own conditionality on `H1` and its textbook flow existence.
* **S3 (not shown, separate).** The `p`-exponent `n-3` for the **sup** of `Z_n`'s chart/remainder
  form (S4a-RESCUE). This leaf gives `p^(3n-12) <= p^(n-3)` from the recursion, which is enough;
  but the contract's own `p^(n-3)` normalisation and the reindexing `n+5` (cart-s4a) are separate.
  This leaf is about the `d`-exponent only.
* **S4 (not done here).** Feeding the chart consumers (H41/H44/H64) from the Cartesian statement.
  Section 6 shows the obstacle (the chart pullback `d/dtheta` carries `1/(1-e) >= c/d`); it does not
  rule out another route, but none is offered.

## 9. What the program checks

    uv run chemlean three_bodies/leaves/h4-k1-data-cart-c9-cauchy.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-cart-c9-cauchy.chem.py

Exact rationals only. The theorems check: the two derivative costs; the previous absorption table
(so the previous arithmetic is confirmed, only its inference refuted); the unit cost `p^3|y|^(-3/2)`
of one `V'`-degree; the chain exponent `-3-3k/2` for `k = 0..12`; the recursion exponent
`(6-3n/2)` for `n = 15, 20, 36, 60`; that the surviving `|y|`-exponent of `d_(V)^9 Z_n` is
`(21-3n)/2 <= -12 < 0`, i.e. d-free, against the previous `3/2 > 0`; that the previous counterexample
`F = |y|^(3/2)(V'_1)^9` lies in the class but the *actual* degree-nine part is `|y|^-12`, a factor
`|y|^(-27/2)` smaller; that the inner nonlinear product leg is exactly `|y|^(-6-3k/2)` and the outer
bracket leg exactly `|y|^(-13/2-3k/2)`, both faster than the chain; that a product remainder exceeds
the chain pointwise by exactly `|y|^-3 <= r0^-3 = 16^3`, a d-free constant; that `3n-12 >= n-3`; and
the ledger `beta0 = 0 => b0 = 27` for the plain Cartesian norm, versus `beta0 = 9 => b0 = 36` as the
contract's safe chart value. The program lists the three sorries above (`S1`, `S3`, `S4`); `S2` is
retired to the read join `J6`.
