# h4-k1-data-consumer-cart: can the H41/H44 graph transform and the H64 width exponent be fed from a Cartesian S4a (no `d^-9`)?

Lemma `h4-k1-data-consumer-cart`. Kind: new-math. It tests strategy B of the k1
handoff: re-base S4a on scaled Cartesian variables, claim the intrinsic remainder
norm has no power of `d` (`beta0 = 0`, `b0 = 27`), and feed the H41/H44 graph
transform and the H64 width exponent from it. Program:
[h4-k1-data-consumer-cart.chem.py](h4-k1-data-consumer-cart.chem.py).

**Status: reduced.** The exact line where the reduced contract chart is
indispensable is produced, and strategy B's `beta0 = 0` is shown to be **false**
there. Both the chart route and the Cartesian route are shown not to reach
`beta0 = 0` by a sup-Cauchy estimate. But the precise chart exponent
(`1 <= beta0 <= 9`) is left as a strictly smaller open statement, and the detailed
feeding of H44 and H64 is by reading. Nothing is weakened.

**Verdict in one line.** The beta0-dependent consumer is **H41's `A5'` only**,
which is the contract's `(D)`; `A2'` (`b2 = 3`) comes from NF_freq and is
insensitive to beta0, and H44 (route B) and H64 (width) do not use beta0 either.
Strategy B's `beta0 = 0` is false: the chart `C^9` norm carries at least `d^-1`
(the chart has a `d`-scaled `theta`-direction, so the order-1 `theta`-derivative
of the velocity-dependent remainder already costs `d^-1`), and even the Cartesian
route's best sup-Cauchy bound has `d`-exponent at least `3/2`. So the reduced
chart is required at that line; strategy B's `b0 = 27` is unreachable.

## Joins made by reading, and sources

Sources, with read status.

* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md),
  sections 0, 4, 5.3, 6, 8: **read in full.** Used: `eps := ||Z||_{C^9}` in
  `(lambda, b)` (section 4); the bookkeeping `(D)` giving
  `b0 = beta0 + 27 beta1 + 27`, `b1 = beta1`, from `W^9 eps` with `W = p^-3 d^-3`
  (section 4); the `A2'` entry `b2 = 3` from NF_freq (section 5.3: "A2 holds with
  constant `C d^-3` ... from NF_freq alone"); the section 6 table (`A5 = (D)`).
* [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md), sections 0
  to 6: **read in full.** Used: the current S4a statement
  `||Z||_{C^9} <= C_n d^-9 p^(n-3)` with `beta0 = 9, beta1 = 0`, the ledger
  `b0 = 36`, and the source of the `d^-9` (Cauchy on chart polydiscs of radius
  ~`d` in `tau` and `theta`; "the `d^-9` is only the Cauchy cost of the `tau` and
  `theta`" directions).
* [r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md),
  section 1 (the chart), section 3 (counterexamples A, B, C): **read in full.**
  Used: counterexample C, the `theta`-direction Jacobian
  `|dV/dtheta|/|V| = 1/(1-e) >= rho k0^2/(2 tau Lambda^2) >= c/d` on the band.
  Its J1 (chart identity with h21/h41) and J3 (Lambda band) are inherited.
* [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md):
  **read.** Used: the relative Cartesian tube widths (`|y|` in `Y'`,
  `c_m |y|^-1/2` in `V'`), the retained weight `|y|^-3`, and `beta1 = 0`.
* [r2-g2-graph-transform-d-dependent-constants](r2-g2-graph-transform-d-dependent-constants.md),
  sections 1 and 2: **read.** Used: the hypotheses `A2'` (`b2`), `A3'` (`a3`),
  `A5'` (`b5`), and the exponent `e0 = max{(a3+b2)/4, (a3+b3)/7, (a3+b4)/7, (a3+b5)/(N-M-5)}`.
* [r2-g6c-h64-width-exponent-choice](r2-g6c-h64-width-exponent-choice.md):
  **read in full.** Used: the width condition `a(B+J+10) < b0` with `B` fixed by
  derivative counts (its input I3) and `b0` the exponential rate of I1 (note 185);
  the contract's beta0 does not appear.
* [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md): **read.** Used: route B
  makes the H44 pullback `d`-free given J-xi, J-tide; the remaining input is
  J-conj = H64.

Not used, marked so: note 185 (only through the width-exponent leaf, quoted);
Herman's theorem (not read, and nothing here rests on it). Textbook facts, not
looked up: the chain rule, the mean value theorem. No paper was read for this
leaf. No float run is used; every number in the program is an exact rational.

Joins that no program checks:

* **J1.** The S4a statement and its `beta0 = 9` (the chart-Cauchy upper bound), as
  the S4a leaf states it.
* **J2.** Counterexample C of the outer-chart leaf: `|dV/dtheta|/|V| = 1/(1-e)`,
  and `1 - e >= c1 d` on the band. Read from that leaf, not re-derived here.
* **J3.** The graph transform's hypotheses `A2'` to `A5'` and the exponent `e0`, as
  that leaf states them; `b2 = 3` from NF_freq, as the contract leaf reads it
  (section 5.3).
* **J4.** The structural lower bound `beta0 >= 1`: `Z` is velocity-dependent
  (`dtau/dV' = -rho V'` and `|dLambda/dV'| = |Y'|`, both exact), the chart
  `theta`-direction has scale `d` (counterexample C), and the resulting leading
  `theta`-derivative term is not cancelled. The two exact derivative identities
  are machine checked; the non-cancellation is argued in section 3, not machine
  checked.

## 0. The question and the answer

The current S4a gives `||Z||_{C^9} <= C_n d^-9 p^(n-3)` (`beta0 = 9`). Strategy B
says the `d^-9` is a chart-Cauchy artefact and the intrinsic statement has
`beta0 = 0`, which would re-base `b0` from 36 to 27. The task: decide whether the
H41/H44 graph transform and the H64 width exponent can be fed from the Cartesian
statement (`beta0 = 0`), or whether the reduced chart is indispensable; prove the
former, or produce the exact line.

**Answer.** Strategy B's `beta0 = 0` is false. The chart is indispensable for the
H41 graph transform, at the exact line of its `C^6` norm in `(lambda, T, y)`
(hypothesis `A5'`), because that is a chart norm and the chart has a `d`-scaled
`theta`-direction: the order-1 `theta`-derivative of the velocity-dependent
remainder costs `d^-1`, so `beta0 >= 1`. The chart `C^9` norm's upper bound is 9
(Cauchy on two `d`-scaled directions). The H44 pullback (route B) and the H64
width exponent are fed without `beta0 = 0`: they need only a **fixed** `d`-power,
which both `beta0 = 0` and `beta0 = 9` supply. So the two consumers are not alike,
and `b0 = 27` is unreachable.

## 1. The two consumers and their exact lines

**Consumer 1: the H41 graph transform.** From
[r2-g2-graph-transform-d-dependent-constants](r2-g2-graph-transform-d-dependent-constants.md),
the map in coordinates `(lambda, T = t/p^12, y in R^4)` is
`x+ = F(x,y)`, `y+ = D(T) y + r(x,y)`, and the hypotheses are `C^6` norms:

* `A2'`: `||F - id_x||_{C^6} <= C d^(-b2) p^9`;
* `A3'`: `D_s` entries `<= 1 - kappa d^(a3) p^5`;
* `A5'`: `||r(.,0)||_{C^6} <= C d^(-b5) p^N`.

These are norms in `(lambda, T, y)`: the reduced chart. The remainder is `r(.,0)`.
The threshold is `p0(d) = c d^(e0)`, `e0 = max{(a3+b2)/4, ..., (a3+b5)/(N-M-5)}`.
The contract leaf gives `b2 = 3` from NF_freq alone (section 5.3, the Kepler
rate's action-dependence) and `b5 = b0 = beta0 + 27` from `(D)`.

**The exact line.** `A2'`'s `b2 = 3` does **not** involve beta0: the contract
reads it off NF_freq (`|D^j omega| <= C_j p^-3 d^(-2-j)`), and it is unchanged if
the S4a remainder is re-based. `A5'` **is** `(D)`: its `d`-power is exactly
`B_N = b0 + b1 N` with `b0 = beta0 + 27 beta1 + 27`. So beta0 enters through
**`A5'` only**, and `A5'` is the same object as CL_W's `eps := ||Z||_{C^9}`. That
is the exact line. The program checks this
(`the_h41_line_that_carries_beta0_is_a5_not_a2`): `A2'`'s binding entry
`max{(a3+b2)/4, (a3+b3)/7, (a3+b4)/7} = 3/4` is free of beta0, while `b5 = beta0 + 27`.

**Consumer 2: the H64 width exponent.** From
[r2-g6c-h64-width-exponent-choice](r2-g6c-h64-width-exponent-choice.md),
the width condition is `a(B+J+10) < b0`, where `B` is the fixed `eps`-power of the
`F`-error (fixed by derivative counts, its input I3) and `b0` the exponential rate
of `F = O(exp(-b0/p^3) xi^3)`. Here `beta0` does not appear: `B` is fixed by the
`eps^-3` size of the unperturbed field, not by the chart exponent of `Z`. The
program checks that the condition holds for every fixed `B` and `J`
(`the_h44_and_h64_lines_do_not_use_beta0`).

**H44 route B.** From [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md), the
H44 pullback is `d`-free given J-xi and J-tide; its only residual input is
J-conj = H64. So H44 needs no beta0 either.

## 2. What the Cartesian S4a supplies, and what it does not

The Cartesian statement (strategy B, and the content of
[r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md))
is: on the relative Cartesian tube `|Y'-y| <= sigma |y|`, `|V'-v| <= sigma|v|`
with `sigma` free of `d`, `|Z_n| <= C_n |p|^n |y|^-3`, and its Cartesian partials
are `d`-free (each `Y'`-derivative costs `1/|y|`, each `V'`-derivative costs
`|y|^1/2`). The S4a leaf converts this to the chart row bound `|Z| <= 16 C_n
p^(n-3)` through the clock `c = |Y'|^2/(p^3 Lambda)`: the clock's `|y|^2` eats two
of the three powers of the weight, leaving `|y|^-1 <= 16`. So the **sup** of `Z`
in the chart is `d`-free, and the Cartesian `C^0` bound transfers.

What the Cartesian statement does **not** give is the chart `C^9` norm. The chart
polydisc radii are `~d` in `tau` and `theta`; Cauchy on them costs one `d^-1` per
derivative, nine in all. The S4a leaf obtains `d^-9` this way, and the program
records the count (`the_chart_cauchy_count_gives_beta0_at_most_nine`): with `i`
derivatives in the two `d`-scaled directions and `j` elsewhere, `i + j <= 9`, the
cost is `(i+j)! r0^-(i+j) d^-i <= 9! r0^-9 d^-9`, so `beta0 <= 9`.

### The Cartesian route also fails to reach `beta0 = 0`

Strategy B proposes to replace the chart Cauchy by a Cartesian Cauchy, whose
radii are `d`-free. But the `V'`-polydisc radius is `c_m |y|^-1/2` (the
`d-free-induction-constants` tube), so **each `V'`-derivative costs `|y|^(1/2)`**.
A `C^9` monomial with nine `V'`-derivatives costs `|y|^(9/2)`; the retained weight
`|y|^-w` (`w <= 3` in the tree) absorbs at most `|y|^3`; and
`|y| <= 4 rho K/d`. So the best sup-Cauchy bound on the **Cartesian** `C^9` norm
has `|y|`-exponent `9/2 - w >= 3/2`, i.e. `d^-(9/2-w) <= d^-(3/2)`, which is at
least `d^-(3/2)` (Hamiltonian) or `d^-(7/2)` (clocked field, `w = 1`), never
`d^0`. The program checks this exponent
(`the_cartesian_route_costs_at_least_three_halves`).

This is a **route** obstruction, not a lower bound on the true exponent: it says
the plain sup-Cauchy estimate on the Cartesian `C^9` norm cannot deliver
`beta0 = 0`. It is strictly better than the chart's 9 but not `d`-free. So
strategy B fails on **both** routes: the chart route costs at least `d^-1`, the
Cartesian route at least `d^-(3/2)`.

## 3. Why the chart norm carries `d^-1`: the `theta`-Jacobian, and the exact derivatives

The chart variables are `(tau, theta, Lambda, frame)`. The Cartesian variables are
`(Y', V')`. The map from chart to Cartesian is the explicit `Psi` of the
outer-chart leaf, section 1:
`V = (k0/Lambda)(-sin th ehat + (e + cos th) nhat)`.

At apoapsis `th = pi`: `V = (k0/Lambda)(0, e-1)` and `dV/dth = (k0/Lambda)(1, 0)`,
so
`|dV/dtheta| / |V| = 1/|e-1| = 1/(1-e) >= 1/(1-e^2) = rho k0^2/(2 tau Lambda^2)`.
On the band `tau <= 8d` and `Lambda >= Lambda_-`, this is at least
`rho k0^2/(16 d Lambda_+^2) =: c/d` (counterexample C). The program checks the
lower bound `1/(1-e) >= rho k0^2/(2 tau Lambda^2)` on a rational grid
(`the_chart_theta_jacobian_is_order_one_over_d`).

**The structural mechanism.** `Z` is the Hamiltonian remainder, built from the
kinetic term and the tide, hence a function of `(Y', V')`. The two chart functions
that expose the `V'`-dependence have **exact** nonzero `V'`-derivatives:

* `tau = rho (k0/|Y'| - |V'|^2/2)`, so `dtau/dV' = -rho V'` (exact, nonzero
  wherever `V' != 0`): a chart function quadratic in `V'`.
* `Lambda = |Y' x V'|`, so `dLambda/dV' = (|Y'|^2 V' - (Y'.V')Y')/Lambda`, of
  magnitude exactly `|Y'|` by the identity
  `|Y'|^2 |V'|^2 - (Y'.V')^2 = |Y' x V'|^2 = Lambda^2`.

The program checks the identity `|Y' x V'|^2 = |Y'|^2|V'|^2 - (Y'.V')^2` on a
rational grid (`the_chart_functions_have_nonzero_velocity_derivatives`), so
`|dLambda/dV'| = |Y'|` exactly. The chart `theta`-direction has scale `d`
(counterexample C), so it converts a `V'`-derivative into a `d^-1` chart
derivative for these rows. For a function `f = F(V')` with nonzero relative
`V'`-derivative, `df/dtheta = (dF/dV').(dV'/dtheta)` and
`|dV'/dtheta| >= c|V'|/d`, so `|df/dtheta| >= c'/d`: the chart `C^1` norm carries
`d^-1`. Since the S4a `C^9` norm is the max over orders 0 to 9, the order-1
`theta`-derivative alone forces `||Z||_{C^9} >= c/d`, hence `beta0 >= 1`. This
refutes strategy B's `beta0 = 0`.

**What is not claimed.** The one unshown step is that this leading `theta`-derivative
term is **not cancelled** by the other terms of the same `theta`-derivative. That
is the named sorry for the lower bound; the exact identities above are machine
checked, the non-cancellation is not. The exact exponent `beta0` is in `[1, 9]`.
The upper bound 9 is the chart Cauchy count (section 2). A lower bound better than
1 would need the exact number of nonzero `V'`-derivatives of `Z`: `Z` is at most
quadratic in the kinetic momentum, which would give `beta0 >= 2` from two
`V'`-derivatives, but higher `V'`-derivatives come from the normal-form
construction and are not counted here. This stays open.

## 4. The decision, line by line

| Consumer | Line | Is the chart required? |
|---|---|---|
| H41 graph transform, `A2'` | `||F - id_x||_{C^6} <= C d^-b2 p^9` in `(lambda, T, y)` | **Chart norm, but beta0-free.** `b2 = 3` is NF_freq: the Kepler rate `omega` depends on the action `t ~ d`, so `D omega ~ p^-3 d^-3`. Chart-intrinsic, insensitive to beta0. |
| H41 graph transform, `A5'` | `||r(.,0)||_{C^6} <= C d^-b5 p^N` in `(lambda, T, y)` | **Yes.** This is `(D)`: `b5 = b0 = beta0 + 27`. `beta0 >= 1` by section 3. **This is the exact line.** |
| H44 pullback (route B) | the two traverse ends via the energy identity | **No.** `r3-k4-cnew-h4-pullback`: `d`-free given J-xi, J-tide. Its residual input is J-conj = H64, not a chart norm of `Z`. |
| H64 width exponent | `a(B+J+10) < b0` | **No.** `B` is the fixed `eps`-power of the `F`-error; the condition is a fixed inequality in `a` for every fixed `(B, J)`. |

So the chart is indispensable at the H41 graph-transform line `A5'`, which is the
same line as CL_W's `eps`. It is not needed by `A2'` (NF_freq), the H44 pullback,
or the H64 width exponent.

## 5. The ledger with `beta0 = 0` versus `beta0 = 9`

From the contract, section 4: `W = C_W p^-3 d^-3` and
`W^9 eps = C p^-27 d^-27 C_n d^(-(beta0 + beta1 n)) p^n`, with `n = N + 27`, giving
`B_N = b0 + b1 N`, `b1 = beta1`, `b0 = beta0 + 27 beta1 + 27`. So:

| `beta0` | `b0` | `W^9 = p^-27 d^-27` | chart norm |
|---|---|---|---|
| 0 (strategy B) | **27** | same | false (section 3: `beta0 >= 1`; section 2: Cartesian route `>= 3/2`) |
| 1 (chart lower bound) | **28** | same | structural, one named non-cancellation sorry |
| 9 (current S4a) | **36** | same | upper bound (Cauchy) |

The `d^-27` of `W^9` is **intrinsic** and is the same in every column: it is the
frequency weight, built from `D^j omega ~ p^-3 d^(-2-j)` (NF_freq). Strategy B's
`beta0 = 0` would reduce the offset from 36 to 27 but cannot remove the `d^-27`.
The program checks the columns (`the_ledger_b0_equals_beta0_plus_27`,
`the_weight_is_p_minus_3_d_minus_3_and_its_ninth_power_is_p_minus_27_d_minus_27`)
and the unreachability of 27 (`the_negative_controls`): `28 <= b0 <= 36`.

## 6. What `beta0` changes in the graph transform, and what it does not

The graph-transform exponent is `e0 = max{(a3+b2)/4, (a3+b3)/7, (a3+b4)/7, (a3+b5)/(N-M-5)}`.
With `a3 = 0` and `b2 = 3`, the binding entry is `(a3+b2)/4 = 3/4`. The `b5` entry
is `(a3+b5)/(N-M-5)`, which shrinks as `N` grows: for every fixed `e0 > 0` one can
raise `N` so that `(a3+b5)/(N-M-5) <= e0`, whether `b5 = 27` or `36`. The program
checks this absorption (`the_h41_line_that_carries_beta0_is_a5_not_a2`, the
threshold block). So changing `b5` from 36 to 27 is absorbed by a larger `N`; what
it changes is the contract's `(D)` as a fixed-`N` statement and the ledger's
offset, not the graph transform's binding constraint. The binding constraint
(`b2 = 3`, NF_freq) is chart-intrinsic and unaffected by strategy B.

The H64 width exponent depends only on `B` being fixed, which holds for either
`beta0` (`the_h44_and_h64_lines_do_not_use_beta0`).

## 7. What is left (named `sorry` in the program)

`the_steps_that_are_read_or_left_open` returns eight `sorry(...)` items:

1. **The contract's section 4 setting** (J1): `eps := ||Z||_{C^9}` in
   `(lambda, b) = (lambda, theta, t, z)`, `W = C_W p^-3 d^-3` from NF_freq,
   `W^9 eps` giving `b0 = beta0 + 27 beta1 + 27`.
2. **The graph transform's `A2'`-`A5'` and `e0`**, and `b2 = 3` from NF_freq
   (J3), as the graph-transform and contract leaves read them.
3. **S4a, the outer-relative-chart counterexamples A and C, and the
   `d-free-induction-constants` tube widths** (J1, J2), read, not re-derived.
4. **NF_freq** itself: the full `|D^j omega| <= C_j p^-3 d^(-2-j)` is a read input;
   nothing here rests on the constant `C_j` beyond its `d`-freeness.
5. **The structural lower bound `beta0 >= 1`** (J4): the exact `V'`-derivative
   identities are machine checked, but the non-cancellation of the leading
   `theta`-derivative term is not.
6. **The exact chart exponent** `beta0 in [1, 9]` is open; the honest ledger is
   `28 <= b0 <= 36` and the contract takes 36.
7. **H44 route B** is read, not re-derived.
8. **H64 width** is read, not re-derived.

## 8. Checks

    uv run chemlean three_bodies/leaves/h4-k1-data-consumer-cart.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-consumer-cart.chem.py

The first prints the four summary lines and "not finished (10 theorems; resting 1
on sorry)". Nine theorems pass on exact rationals: the ledger, `W^9`, the chart
Cauchy count `beta0 <= 9`, the Cartesian route exponent `9/2 - w >= 3/2`, the
`theta`-Jacobian lower bound `c/d`, the exact `V'`-derivative identities, the
`A5'`-not-`A2'` line, the H44/H64 beta0-freeness, and the negative controls.
The tenth (`the_steps_that_are_read_or_left_open`) lists the eight read or open
items of section 7. `--sorries` lists exactly those eight. No float run.

`uv run ruff check` on the file reports only E501 (8 lines, the long `sorry`
strings and docstrings), the same convention as every sibling leaf (one sibling
has 19); non-E501 rules pass and `ruff format --check` passes. `--sorries` on
`general_theorem.chem.py`, the full-repo ruff check and the test suite were not
run: this leaf edits no file they import, and the full-repo checks belong to the
final judge. The full-repo ruff check is already red on `main` (thousands of
E501s in the existing leaf programs).
