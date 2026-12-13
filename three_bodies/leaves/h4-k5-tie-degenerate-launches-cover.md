# h4-k5-tie-degenerate-launches-cover

Lemma `h4-k5-tie-degenerate-launches-cover` (core k5-tie; node H7/H77 of
[LEAF_B.md](../../LEAF_B.md); the repair of [note 187](../notes/187-b-apsidal-reflection.md)).
Kind: **new-math / reduction**. Program:
[h4-k5-tie-degenerate-launches-cover.chem.py](h4-k5-tie-degenerate-launches-cover.chem.py).

**Status: reduced.** The lemma: assemble the launches note 187 cannot reach — `U_a` (`nl -> 0`),
`U_b` (`n^2 = l^2`, `N_2 = 0`), `U_c` (low-spin plunge) — into the note-187 contradiction, or record
each precisely open; prove at least one case closes and name the residual for the others.

**No case closes.** After this repair pass every one of `U_a`, `U_b` and `U_c` is still open. The
positive exclusions (Theorem B) are of sub-regions of the near-`U_b` complement and rest on named
reads; the closures of Theorem C are conditional on the row count `S-Mp2`. So the lemma's demand
"prove at least one case closes" is **not met**, and the leaf stays **reduced**: it is recorded for
parking, not for closure.

This fourth pass keeps the third pass's refutation and **goes past it**. The third pass compared the
two fifth-order poles at `u = +-i`, showed the octupole Duhamel row `O7` carries **no** relative sign
flip (so the two conditions are not independent and their sum is the identity `2 sigma x` at every
`t`-order below `2l`), and concluded that the near-`U_b` strip is `theta < 1`, with the closure of the
third pass resting on the read `S-O7power`. Three new results are proved here.

* **A. The flip parity is the power of the singular factor, not the pole order (Lemma A).** A row
  whose collision singularity is `(analytic) . R^-m` has pole-coefficient ratio `(-1)^m` between
  `u = -i` and `u = +i`. The D row has `m = 5` and flips; `O7` is the integral of a pole-**six**
  integrand, so its effective `m` is `6` and it does not. Exact complex arithmetic, machine-checked.
* **B. The leading pair excludes every arc with `ord_t x` in `(l, 2l)` (Theorem B).** The third
  pass only analysed the single equation at `t`-order `l` and wrote that `ord_t x = l` "is not
  excluded", reading the whole band `[1,2)` as open. In fact, for `ord_t x > l` the `t`-order-`l`
  equation **forces the `O7` scalar `sigma = 0`** (since `x^(l) = 0` and `w_0^2 = 2 i n_0 l_0 != 0`),
  after which the D row alone at the order `rho = ord_t x` forces `x^(rho) = 0` — a contradiction.
  So the pair's exact boundary is: **excluded unless `ord_t x = l`**. The residual of the near-`U_b`
  band is therefore a single knife-edge, `ord_t x = l` (equivalently the exact rate `theta = 1`,
  `x = s/q(t)`), and **not** the interval `[l, 2l)` of `t`-orders.
* **C. The knife-edge is decided at `t`-order `2l` (Theorem C).** At the knife-edge the sum of the
  two critical-point conditions is a tautology for every `k < 2l` but becomes **live** at `k = 2l`,
  where it equals `2 sigma beta_0 x^(l)` plus the pole-five sum of the difference-eight rows. Of
  those, the two-tide row's pole-six condition forces `c_+ = c_-`, killing its own pole-five sum
  contribution; the three `M_p/p` rows vanish on `U_b` (`J2`). So the order-`2l` sum reduces to a
  single row, the `M_p/p^2` row, whose pole is `1 + 2k` by Lemma PC(b), an odd integer. **If that
  pole is `<= 4` (`k <= 1`) the knife-edge closes and the boundary becomes `theta < 2`. If it is
  exactly five (`k = 2`) the knife-edge survives and the boundary stays `theta < 1`. If it is
  `>= 7` (`k >= 3`) the row is unique at that top pole at `t`-order `2l`, so its scalar is forced
  to vanish before it reaches pole five, and the knife-edge again closes (`theta < 2`).** Named
  `S-Mp2`. This is the precise obstruction: the near-`U_b` extension past `theta < 1` is decided by
  one pole count of one row, and the only surviving branch is the single value five.

`U_a` stops at `Sigma`; the exact `U_b` set is open at the difference-nine logarithm; `U_c` is
outside note 187 and open. Nothing is discarded; no bound is widened.

## Sources, with read / quoted status

| Source | Status | Used for |
| --- | --- | --- |
| [note 187](../notes/187-b-apsidal-reflection.md) sec 1-5 | **read** | the chart, the two quadratics, the order-six fixed function, the pole comparison, the family `F_ord` |
| [r2-g6b-order-seven-row](r2-g6b-order-seven-row.md) sec 3-5, 5.1 | **read in full** | the moving chart, the pole table 4.3, the `t`-order rule, `R7c`, Prop. 7, the difference-eight row list |
| [r3-k9-uc-ub-order-ten-row-J5](r3-k9-uc-ub-order-ten-row-J5.md) sec 3.2, 6, 7 | **read in full** | the missed row `O7` (difference 7, pole 5), its integral time function, the `W R` pole six, the leading `Y3(+-i)^2` |
| [r3-k9-uc-ub-order-eight-nine-rows](r3-k9-uc-ub-order-eight-nine-rows.md) sec 2, 6 | **read in full** | the difference-eight rows, `M_p/p`, the difference-nine logarithm, `K4`/`K5` |
| [h4-k5-tie-first-survivor-pole-ladder](h4-k5-tie-first-survivor-pole-ladder.md) sec of Lemma PC (b) | **read in part** | `B0^k(1/R)` has pole `1+2k`; the pole ladder |
| [r2-g6b-near-coincident-minor](r2-g6b-near-coincident-minor.md) | **read in full** | rank 7, `m = 3`, the one-power `1/nl` loss |
| [r2-g6b-merged-limit-kernel](r2-g6b-merged-limit-kernel.md) | **read in full** | the normalised kernel, Results 1-3 |
| [h77-degenerate-apsidal-cases](h77-degenerate-apsidal-cases.md) | **read in full** | `U_a`, `U_b`, `U_c`; Lemma 1; `Sigma` |
| [h4-k5-tie-radial-column-dichotomy](h4-k5-tie-radial-column-dichotomy.md) | **read in full** | the radial column `kappa_p e_1(t^p)`, present-at-5-or-absent, `N_1 = 0`, Wieferich |
| [h4-k5-tie-pole-comparison-fp](h4-k5-tie-pole-comparison-fp.md) | **read in full** | the transfer to `F_p`, the bad set `B(A)`, `p > 12` |
| [h4-k5-tie-nonzero-or-counterarc](h4-k5-tie-nonzero-or-counterarc.md) | **read in full** | the order-six invariant; the order-nine `log G` obstruction; the two refutations |
| [r3-k5-tie-single-convention-derivation](r3-k5-tie-single-convention-derivation.md) | **read in part** (head, joins J1-J4, statement) | the tie sign in one convention `kappa_-/kappa_+ = (-1)^n q`; the read count J3 |
| [r3-k5-tie-reality-parity-principle](r3-k5-tie-reality-parity-principle.md) | **read in part** (through H-ROUND3 k5 and the two leaves above) | `J_{-p}(x0) = J_p(x0)`; the pair doubles on `Sigma` |
| [h4-k5-tie-degenerate-arc-cover](h4-k5-tie-degenerate-arc-cover.md) | **read in full** | the sibling `U_a`/`U_b` route (Props U1, U2; the `U_b` jet sequence) |
| notes 74, 95, 100, 125-130, 181, 183-186 | **quoted only**, through the leaves above | nothing rests on them beyond the named joins |
| Murray-Dermott; Heggie; Silverman (1988); Wieferich finiteness/infinitude | **not read**; **not used** | — |

## Joins made by reading (no program checks them)

* **J1. The chart.** `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du`, `R = 1+u^2`, `X = 1-u^2`, `Yh = 2u`,
  `Y3(u) = n X + l Yh`, `aT = u+u^3/3`, `A = N.g_+`, `C = N.g_-`, `J = P.g_+`, `D = P.g_-`,
  `A D + J C = -nl/2`. Note 187 sec 2, h77 sec 0. **Read.** Program checks `A F - C G = -2u(AD+JC)`.
* **J2. Rows, order rules, the `M_p/p` vanishing.** Note 129 (2)-(4), note 130 sec 1, note 181
  sec 2, note 187 sec 2-4, note 129 sec 5 (`J = 0` forces `M_p/p = 0`), through the r2/r3 k5/k9
  leaves. **Read.**
* **J3. The radial column is `kappa_p e_1(t^p)`**, a possibly zero multiple of `phi`; present at
  difference exactly 5 or absent below `5 + p/l`, per prime. [h4-k5-tie-radial-column-dichotomy].
  **Read.**
* **J4. The pole table below difference 8, corrected to include `O7`, and the `t`-order rule.**
  Rows and their pole orders at the moving collision: `(3)` of 129 (diff 5, pole 3), `C_sigma`
  (6, 3), **D** (6, 5), `A_a` (4+a delta, 0), `B_a` (5+a delta, <= 1), the a=1 budget-6 rows
  (6+delta, <= 3), `R7c` (7, 4), **`O7`** (7, 5). A difference-`delta` row first contributes at
  `t`-order `l(delta-6)`, so `O7` enters at `t`-order `l` and the difference-8 rows at `2l`. r2
  sec 4.3, 5.1 + r3-k9 sec 6, 7. **Read in full.**
* **J5. Near-coincident quadratics.** `m = 3`, one power `1/|nl|`, kernel dimension three, no
  second-order resonance. r2 leaves. **Read in full.**
* **J6. `U_c`.** `r_p = ST/(2K-T)`, `P = ST/K`, `t1 ~ S^(3/2)`; the near/mid split at
  `P0(mu,S,sense)`; `KM`. **Read in full.**
* **J7. The per-prime quantifier and the bad set.** `Q-fixed`, `B(A)`. **Read.**

## 0. The cover

Note 187 sec 1 covers launches with fixed positive lower bounds `|nl| >= mu_y`,
`|n^2-l^2| >= mu_x`, `T >= mu` (`F_ord`). The launches it does not reach are

    U_a = {|nl| -> 0},                        (the two quadratics approach),
    U_b = {n^2 = l^2, N_2 = 0},               (the order-six determinant vanishes),
    U_c = {Y.V = 0, S T <= C0 (ln S)^(2/3)}   (the low-spin plunge).

Write `x = n^2 - l^2`, `y = 2 n l`, `w = n + i l`, so `w^2 = x + i y`, `x = Re w^2`. Both
`x^2 + y^2 = (n^2+l^2)^2` and `A F - C G = -2u(AD+JC)` are program-checked exact identities.

## 1. The tie in one convention, `N_1 = 0`, Wieferich (the assembled contradiction)

This section assembles the per-prime note-187 contradiction the degenerate launches are measured
against; every step is a pointer to a leaf, none is re-derived here.

**The tie sign, in one convention.** On `Sigma` the two signed terms of every row add. The
single-convention derivation reads the division count `J3` (`n = k`) and gets `kappa_-/kappa_+ =
(-1)^n q`; on `Sigma` `q = 1` and the net count is even, so the pair doubles
(`h4-k5-tie-universal-outcome-assembly` sec 4). The reality-parity route derives the same sign
without the count: the clock is `T`-even and `O(3)`-invariant, so `J_{-p} = J_p o T`, and at a
symmetric launch `T x_0 = g x_0`, hence `J_{-p} = J_p`. **Read**, conditional on the read count.

**The order-six pole.** On `F_ord` the order-six fixed function of note 187 sec 4 is
`[A Y3(u)^2 + C Y3(-u)^2]/R^5`; its pole-five coefficient at `u = +i` is `P_+/(8i)` and at
`u = -i` is `P_-/(8i)` with `P_+ = A w^2 + C conj(w)^2`, `P_- = A conj(w)^2 + C w^2`. Every other
column below difference six has pole `<= 4` at `+-i`. So the tie is impossible whenever
`max(|P_+|,|P_-|) != 0`; the pair matrix determinant is `8 i nl (n^2-l^2)`. The transfer to `F_p`
with the explicit finite bad set `B(A)` is `h4-k5-tie-pole-comparison-fp` (Lemma K5(i): rank 3
over any field of characteristic `0` or `p > 12`, the derivative method needing `p > 12` and the
residue route needing only `p` odd). **Read**, conditional on `J4 = Q-fixed`.

**`N_1 = 0`.** With `N_1 = 0`, `A = -i N_2/2`, `C = -A`, and `P_+ = 2 N_2 nl`, `P_- = -2 N_2 nl`:
both order-five poles are present and nonzero because `nl != 0` and `N_2^2 = 1 - n^2 >= l^2 > 0`.
The order-six contradiction survives **whatever the radial scalar is** (the radial term is at most
cubic at `+-i`). `h4-k5-tie-n1-zero-order-six-audit`; **read**.

**Wieferich.** The radial scalar is exactly `kappa_p e_1(t^p)`: present at difference exactly 5, or
absent below `5 + p/l`. `N_1 = 0` is the absent case at every prime; the Wieferich primes are some
primes where it vanishes for `N_1 != 0`. It never has a term in difference `(5,6]`, so it cannot
cancel the order-five pole; the order-six step is unchanged. **No fact about the infinitude of
non-Wieferich primes is used** (only that the selected primes are infinite, which is `J7`).

So on `F_ord` the note-187 contradiction holds per prime outside a fixed finite `B(A)`, given the
tie sign (one read join) and `Q-fixed`. It does **not** reach the launches of section 0 below.

## 2. The flip parity of a row (Lemma A, new)

**Setup.** At the moving collision of r2 sec 4.2, a row is analytic in `(t,u)`; write its
singularity at `u = +i` as `k_+(t,u) (u-i)^{-m}` with `k_+(t,i) != 0`. By the reality/covariance of
the row family the same row at `u = -i` is `k_-(t,u)(u+i)^{-m}` with `k_-(-i)` the corresponding
regular value.

**Lemma A.** The singular contribution to the pole-coefficient ratio between `u = -i` and
`u = +i` is `(-1)^m`, because `(u+i)^{-m} = (2i)^{-m}` at `u = i` and `(u-i)^{-m} = (-2i)^{-m} =
(-1)^m (2i)^{-m}` at `u = -i`. The ratio of the whole pole coefficients is `(-1)^m` times the
ratio `k_-(-i)/k_+(i)` of the regular factors.

*Proof.* Immediate from `(-2i)^{-m} = (-1)^m (2i)^{-m}`, an exact identity of complex numbers.
Program `power_of_two_i_flip_parity`. QED.

**The D row has `m = 5` and flips.** `[A Y3(u)^2 + C Y3(-u)^2]/R^5` has its singular factor
`R^{-5}`, so `m = 5`; with `A = C = A_0` (on `U_b`) the regular factors are equal
(`A Y3(i)^2 + C Y3(-i)^2 = 4(A w^2 + C conj(w)^2) = 8 A_0 x` at `+i` and the same at `-i`), so the
ratio is exactly `-1`. Program `D_row_pole_pair_flips`.

**`O7` has `m = 6` and does not flip.** `O7`'s time function is `(1/G_s)(T) . int_0^T W_s(s) ds`
(r3-k9 sec 7), an *integral* of a pole-**six** integrand `W R`; a residue adds only a log, not a
higher pole, and `1/G_s` is regular nonzero there. So the singular factor of the antiderivative is
power **six** (`m = 6`), the leading coefficient is `propto Y3(+-i)^2 = 4 w^{+-2}`, and the
regular-factor ratio is `conj(w)^2/w^2`. With `(-2i)^{-6} = (2i)^{-6}`, the two coefficients are
`sigma beta w(t)^2` at `+i` and `sigma beta conj(w(t))^2` at `-i` — **the same scalar, no sign
flip**. Program `O7_pole_pair_does_not_flip`. This is the fact the third pass is built on; here it
is separated from the pole table and checked as the pure flip statement it is.

**The sum and difference.** `w^2 + conj(w)^2 = 2x`, `w^2 - conj(w)^2 = 4 i nl`. So the sum of the
two critical-point conditions carries `propto x` and their difference carries `propto nl`. Program
`sum_and_difference_of_w_squared`.

## 3. Near-`U_b`: the leading pair excludes `ord_t x < 2l` except `ord_t x = l` (Theorem B, new)

Fix an arc of the note-187 descent whose constant point lies in `U_b` (`x(0) = 0`,
`nl(0) = n_0 l_0 != 0`), `x` not identically zero. Put `rho = ord_t x` and `l = l` (the launch
datum), `s = t^l`. By `J4`, for `t`-orders `k < 2l` the **only** rows at pole five are the D row
(coefficient `c_D x^(k)`, `c_D != 0`) and `O7` (coefficient `sigma beta_0 (w^2)^(k-l)`, `O7`
entering at `t`-order `l`); every other row has pole `<= 4` (named `S-leadpair`). The two
critical-point conditions at `t`-order `k` are

    Psi_+^(k) = c_D x^(k) + sigma beta_0 (w^2)^(k-l) = 0,
    Psi_-^(k) = -c_D x^(k) + sigma beta_0 conj(w^2)^(k-l) = 0.                 (3.1)

**Theorem B.** Under (3.1) and `w_0^2 = 2 i n_0 l_0 != 0`:

* **(i) `rho < l` is excluded.** No `O7` term (`k < l`), so `c_D x^(rho) = 0`, contradicting
  `rho = ord_t x`. (The third pass's `theta < 1`.)
* **(ii) `l < rho < 2l` is excluded.** At `k = l`, `x^(l) = 0` (as `l < rho`), so (3.1) reads
  `sigma beta_0 w_0^2 = 0` and `sigma beta_0 conj(w_0)^2 = 0`; with `w_0^2 = 2 i n_0 l_0 != 0`
  this forces `sigma = 0`, i.e. `O7` absent. Then at `k = rho` the D row alone gives
  `c_D x^(rho) = 0`, contradicting `rho = ord_t x`.
* **(iii) `rho = l` is not excluded by the pair.** At `k = l`, `x^(l) != 0`, and (3.1) is the one
  equation `c_D x^(l) + i sigma beta_0 y^(0) = 0` in the two unknowns `x^(l), sigma`; at each
  `t`-order `k in (l, 2l)` the sum is the identity `2 sigma beta_0 x^(k-l) = 0` (because
  `k-l < l = rho`) and the difference is the one equation `c_D x^(k) + i sigma beta_0 y^(k-l) = 0`,
  introducing one new unknown `x^(k)`. So the pair gives `l` equations in `l+1` unknowns — a
  one-parameter family.

*Proof.* (i) is the D row alone. (ii): at `k = l`, `k-l = 0`, `(w^2)^(0) = w_0^2 = 2 i n_0 l_0`, and
`x^(l) = 0`; the two equations are `sigma beta_0 w_0^2 = 0` and `sigma beta_0 conj(w_0)^2 = 0`,
which with `w_0^2 != 0` give `sigma = 0` (program `leading_pair_forces_sigma_zero`). With `O7` gone
and `k = rho < 2l` free of difference-8 rows, (3.1) reads `c_D x^(rho) = 0`. (iii): at `k = l` the
sum is `sigma beta_0 (w^2 + conj w^2)^(0) = sigma beta_0 . 2 x^(0) = 0`; at `l < k < 2l` it is
`2 sigma beta_0 x^(k-l) = 0` since `k-l < rho = l`; the difference is one equation per order. QED.

**Consequence, and the correction to the third pass.** The third pass wrote "the band `theta in
[1,2)` returns to the open set", and justified it by "`kappa_0 = l` is not excluded". The band
statement stays literally true — every band `theta in [1,2)` is `{|x| >= mu s^theta} = {rho <= l
theta}` and contains the knife-edge arcs `rho = l`, which are not excluded — but the third pass's
*reason* is incomplete: **every arc with `rho in (l, 2l)` is excluded** by the pair, so the open part
of the band is not the interval `[l, 2l)` of `t`-orders but the single knife-edge `rho = l`,
equivalently the exact rate `theta = 1` (`x = s/q(t)`, `q` analytic `q(0) != 0`). Program
`knife_edge_is_the_only_survivor`.

## 4. The knife-edge and the order-`2l` obstruction (Theorem C, new)

Let `rho = l` (`x = x^(l) t^l + ...`, `x^(l) != 0`). At the knife-edge the sum equation of (3.1) is
a tautology for every `k < 2l`; the first **live** sum equation is at `k = 2l`, where
`k - l = l = rho` and `x^(l) != 0`.

**Theorem C.** At `t`-order `2l`, the sum of the two critical-point conditions is

    Psi_+^(2l) + Psi_-^(2l) = 2 sigma beta_0 x^(l) + (the pole-five sum of the difference-8 rows).

Of the difference-8 rows (r3-k9 sec 2, r2 sec 5.1): the two-tide row
`n^2 [(c_+ + c_-) R^2 + 2(c_+ - c_-) X Yh]/R^6` has pole-six coefficient `propto (c_+ - c_-)`;
its value at `u = +i` is the negative of its value at `u = -i` (because `X Yh` is odd in `u`), but
both are the **same nonzero constant** times `(c_+ - c_-)`, so its own pole-six condition at either
point forces `c_+ = c_-`, after which its contribution is `n^2 2 c R^{-4}` (pole four) and
contributes nothing at pole five; and the three `M_p/p` rows vanish on `U_b` (`J2`, `M_p/p = 0`).
Hence the only possible pole-five contributor to the sum besides `O7` is the `M_p/p^2` row
`(1,0,0,0,2,0,0)`, whose scalar is not computed and whose pole is `1 + 2k` by Lemma PC(b), with
`k` a nonnegative integer tower depth. The three branches are exhaustive and the arithmetic on
`k` is machine-checked (`mp2_pole_ladder_trichotomy`: pole `<= 3` for `k <= 1`, pole `5` for
`k = 2`, pole `>= 7` for `k >= 3`). Therefore:

* **If the `M_p/p^2` row's pole at the collision is `<= 4`** (`k <= 1`), the sum forces
  `sigma x^(l) = 0`, i.e. `sigma = 0` and `x^(l) = 0`, contradicting `rho = l`: the knife-edge
  closes and the near-`U_b` boundary becomes `theta < 2`.
* **If that row's pole is exactly five** (`k = 2`), the order-`2l` sum is one equation with the
  extra pole-five unknown `M_p/p^2`, the knife-edge survives, and the boundary stays `theta < 1`.
* **If that row's pole is `>= 7`** (`k >= 3`), the row is the unique row at that top pole at
  `t`-order `2l` (no other difference-8 row has pole `>= 7`: after `c_+ = c_-` the two-tide row is
  pole four, and the `M_p/p` rows vanish). That top-pole condition forces its scalar to vanish
  before it can reach pole five, so its pole-five contribution is zero, the sum is again
  `2 sigma beta_0 x^(l) = 0`, and the knife-edge closes with boundary `theta < 2`.

So the knife-edge closes **unless** the `M_p/p^2` pole is exactly five. This replaces the earlier
two-way split, which named only the `<= 4` and "reaches five" branches and left the odd poles
`>= 7` unaddressed; those poles force the row's scalar to zero and close the knife-edge rather
than open it.

*Proof.* The difference-8 rows first contribute at `t`-order `2l` (`J4`). The two-tide row: at
`u = i`, `X = 2`, `Yh = 2i`, `X Yh = 4i`, and `R^{-6}` gives factor `(2i)^{-6}`; at `u = -i`,
`XYh = -4i` and `R^{-6}` gives `(-2i)^{-6} = (2i)^{-6}`, so the pole-six coefficients are
`+8 i (2i)^{-6}` times `(c_+ - c_-)` and `-8 i (2i)^{-6}` times `(c_+ - c_-)`: they FLIP, but both
carry the same nonzero constant `8 i (2i)^{-6}` times `(c_+ - c_-)`, so the pole-six condition
`c_+ = c_-` holds from either point (program
`two_tide_row_pole_six_flips_but_forces_cplus_eq_cminus`). With `c_+ = c_-` the row is
`2 c n^2 R^{-4}`, pole four. The `M_p/p` rows: `M_p/p = 0` is `J2`. Then the order-`2l` sum is
`2 sigma beta_0 x^(l)` plus only the `M_p/p^2` row. If its pole is `<= 4`, the sum is
`2 sigma beta_0 x^(l) = 0`; with `beta_0 != 0` and `x^(l) != 0` this gives `sigma = 0`, and then
`x^(l) = -i sigma beta_0 y^(0)/c_D = 0`, a contradiction. If its pole is `>= 7`, the same top-pole
condition sets the row's scalar to zero first, and the same two equations give the same
contradiction. If its pole is five, the row survives at pole five and no contradiction follows.
QED, given `S-Mp2` (the value of `k`), the uniqueness of the row at its top pole (part of the
pole-table read), and the substitution step `S-elim`.

`S-Mp2` (named sorry): the pole order at the moving collision of the difference-8 row
`(1,0,0,0,2,0,0)` (`M_p/p^2`, shape "a `B0` tower on `R^{-1}`", scalar `M_p/p^2`). It is `1 + 2k`
if the tower is `B0^k(R^{-1})` (Lemma PC (b)); the value of `k` for this row is not stated in
r2/r3, and the row is flagged "unknown" in [r3-k9-uc-ub-order-eight-nine-rows] sec 2. Neither
`S-Mp2` nor its scalar is computed anywhere read here. The corrected Theorem C uses all three
branches of `1 + 2k`; only `k = 2` (pole five) survives.

`S-elim` (named sorry): substituting the linear order-`l` relation `x^(l) = -K sigma` (`K != 0`)
into the bilinear order-`2l` sum `sigma x^(l) = 0`, giving `sigma^2 = 0` and then `sigma = 0`,
`x^(l) = 0`. Elementary algebra over the field; the program checks the pure square-zero step and
the coefficient identities, but chemlean cannot chain a bilinear elimination.

Under the third pass's statement, the branch `theta < 1` is closed (Theorem B(i), on `S-O7power`).
Theorem C adds a **second** conditional closure: `theta < 2` on `S-Mp2` and `S-elim`, in both the
pole `<= 4` and the pole `>= 7` branches; only the exact pole-five branch survives.

## 5. The exact `U_b` set: no contradiction through difference 8

On the exact set `x = 0` identically, the order-six fixed part collapses to `A_0 K(t) R^{-3}` (the
same shape as the lower `r = 3` row), so no order-five pole (program
`ub_exact_set_pole_five_is_x_times_eight`). Then:

* **Difference 6, 7.** The live rows are the collapsed order-six row, `R7c` (pole 4, scalar `c7/p`
  unknown) and `O7` (pole 5, scalar `sigma` unknown). Both scalars are merely forced to vanish one
  by one — a consistency condition, not a contradiction. With `O7` the top pole at difference 7 is
  five, not `R7c`'s four.
* **Difference 8.** The `M_p/p` rows vanish (`J2`); the two-tide row forces `c_+ = c_-` and then
  leaves one equation in two unknowns (`2c + gamma = 0`), satisfied by `(c,gamma) = (0,0)` and
  `(1,-2)` (program `delta_eight_one_equation_two_unknowns`). No contradiction.

The first fixed nonzero scalar is the **difference-nine** second-digit logarithm
`g D-bar A (log G - log G(0)) H_+` (r3-k9 sec 6), which would exclude `U_b` — and, as its own
reader warns, every `a = 0` launch with `alpha != gamma`, `A != 0`, `nl != 0`. It rests on the
unwritten `K4`/`K5`. So the exact set stays open, obstruction pinned at difference nine. Named
`S-exactUb`.

The round-two task text calls the `U_b` obstruction "at difference 8". That is the first place the
second pass left open, not the first fixed nonzero scalar: difference eight gives no contradiction
(above), and the obstruction is the difference-nine logarithm.

## 6. `U_a` (`nl -> 0`) stops at `Sigma`

`Gh = G/A`, `Fh = F/C`; `A F - C G = nl u` gives `Fh - Gh = delta u`, `delta = nl/(AC)`
(program `normalised_quadratics_differ_by_delta_u`, which checks the division
`F/C - G/A = nl u/(AC)` from `A D + J C = -nl/2`). At `nl = 0`, `F = (C/A) G` — the two
quadratics have the **same** zero set (program `nl_zero_merges_the_quadratics`), so the
disjoint-pole comparison of note 187 has nothing to compare. The leading kernel is the **sum**
coordinate `s_a = c_G^a + c_F^a = 0` (dimension three), and the change `(c_G,c_F) -> (s_a, delta c_F)`
is unit lower triangular (program `ua_change_of_coordinates_is_unit_lower_triangular`), so no single
relation excludes the tie. On the exact symmetric set `Sigma` the reflection symmetry makes every
row add (section 1), and the pole comparison runs on one quadratic: **`Sigma` is a hard boundary of
the method**, not a technical gap (note 187 sec 1 says it does not control `|nl| -> 0`).

The one-power loss is exact: the telescoping identity `E^a - Gh^a = delta u S_a` gives
`psi_a/delta -> -a g_a`, bounded as `delta -> 0`, so the loss is **one** power `1/|nl|` carried only
by the difference coordinate `c_F^a`; there is no second-order resonance (`m = 3` exactly, `J5`), and
`c_- = -c_+(1+O(nl))` is **false for a general `r`**. Residuals: `(R)` the actual right-hand side
`r`; `(R2)` the descent coverage `eps kappa_w < 1`. Named `S-rankUa`, `S-ratioUa`, `S-descUa`.

## 7. `U_c` (low-spin plunge) is outside note 187 and open

`U_c = {Y.V = 0, S T <= C0 (ln S)^(2/3)}` fails `T >= mu` for large `S`, because `ST <= C0 (ln
S)^(2/3)` and `(ln S)^(2/3)` grows slower than `S` (program `uc_scope_fails_the_transverse_floor`).
The point-mass picture is exact: `a = KS/(2K-T)`, `r_p = 2a - S = ST/(2K-T)`, `P = ST/K`
(programs `uc_plunge_radius_identity`, `uc_semilatus_is_ST_over_K`). The third body starts near rest
at apocentre `S` with pericentre `(ln S)^(2/3)/2`: a genuine close encounter, outside the perturbative
regime. Residuals, all open: `KM` (the return-map decision), the kick remainder with its exact
exponent (`S-kickUc`), a certified `P0(mu,S,sense)` with error bounds (`S-P0Uc`), exact spin tracking
and the distance floor (`S-spinUc`).

## 8. The cover table, and the refutations carried

| Case | Status | Residual |
| --- | --- | --- |
| `F_ord`, per prime outside `B(A)` | note-187 contradiction (sec 1); tie sign and `Q-fixed` read | `S-tie`, `S-Qfixed` |
| `N_1 = 0`, Wieferich | covered by the radial dichotomy (sec 1); no infinitude used | — |
| near-`U_b`, `rho < l` (`theta < 1`) | **excluded** (Thm B(i)), given `S-O7power` | — |
| near-`U_b`, `l < rho < 2l` | **excluded** (Thm B(ii), **new**), given `S-leadpair` | — |
| near-`U_b`, knife-edge `rho = l` (`theta = 1`) | **open**; closes unless the `M_p/p^2` pole is exactly five (Thm C) | `S-Mp2`, `S-elim` |
| `U_b` exact (`x = 0`) | open; differences 6, 7, 8 give no contradiction (sec 5) | `S-exactUb` (difference-nine log, `K4`/`K5`) |
| `U_a` (`nl -> 0`) | open; stops at `Sigma` (sec 6) | `S-rankUa`, `S-ratioUa`, `S-descUa`; `(R)` |
| `U_c` (low-spin plunge) | outside 187, open (sec 7) | `S-kickUc`, `S-P0Uc`, `S-spinUc`, `KM` |

**Refutations carried (and their consequences).**

1. **The radial scalar `c_+ - c_-` is not nonzero at all primes.** Mod `p` it is `kappa_p e_1(t^p)`:
   present at difference exactly 5, or absent below `5 + p/l`. Fails at every prime when `N_1 = 0`,
   and at the Wieferich primes when `N_1 != 0`. **Consequence:** the order-six step must not require
   the radial column; section 1 states it as present-or-absent. The exact U_b set and section 3 do
   not use it. No infinitude of non-Wieferich primes is used; the residual is the quantifier order
   `Q-fixed` (`S-Qfixed`): the arc and its finite derivative list must be fixed **before** the prime.
2. **Order seven on `U_b` is not empty, and order ten is not the leading obstruction.** `O7` exists
   at difference 7 with pole 5, one above `R7c`'s pole 4; the order-ten single tide `Q10` sits one
   level **below** the difference-seven equation. **Consequence:** the leading pair below `t`-order
   `2l` is `(D, O7)`, which is exactly what Theorems B and C use; and the exact `U_b` set is pinned
   at the difference-nine logarithm, not at order ten.
3. **The third pass's near-`U_b` picture is sharpened, not weakened.** `theta < 1` still closes;
   but the residual is the single knife-edge `rho = l`, not the interval `[1,2)`, and that
   knife-edge is decided by one pole count (`S-Mp2`). The knife-edge closes for `M_p/p^2` pole
   `<= 4` or `>= 7` (boundary `theta < 2`) and survives only at pole exactly five (boundary
   `theta < 1`).

Under the repo's strict rule `strict_closed = false`: the joins are read, the closure of `theta < 1`
uses `S-O7power`, Theorem B uses `S-leadpair`, the knife-edge rests on `S-Mp2` and `S-elim`,
`U_a`'s `(R)`, `U_b`'s exact set (`K4`/`K5`) and `U_c` are open, `S-tie`/`S-Qfixed` are reads, and
no whole argument has a second-agent check.

## 9. Program and checks

```sh
uv run chemlean three_bodies/leaves/h4-k5-tie-degenerate-launches-cover.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-degenerate-launches-cover.chem.py
uv run ruff check three_bodies/leaves/h4-k5-tie-degenerate-launches-cover.chem.py
uv run ruff format --check three_bodies/leaves/h4-k5-tie-degenerate-launches-cover.chem.py
```

Results (this pass), exact:

```text
$ uv run chemlean three_bodies/leaves/h4-k5-tie-degenerate-launches-cover.chem.py
h4-k5-tie-degenerate-launches-cover: polynomial identities verified
three_bodies/leaves/h4-k5-tie-degenerate-launches-cover.chem.py: not finished
  (46 theorems; resting 8 on sorry, 26 on assumptions)

$ uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-degenerate-launches-cover.chem.py
h4-k5-tie-degenerate-launches-cover: polynomial identities verified
three_bodies/leaves/h4-k5-tie-degenerate-launches-cover.chem.py: not finished
  (46 theorems; resting 8 on sorry, 26 on assumptions)

$ uv run ruff check ... && uv run ruff format --check ...
All checks passed!
1 file already formatted
```

`--sorries` names these unshown steps, each waiting on the final assembly theorem
`the_degenerate_launches_cover_is_honestly_reduced`: `S-leadpair` (376), `S-Mp2` (462),
`S-elim` (469), `S-tie` (490), `S-Qfixed` (495), `S-O7power` (707), `S-exactUb` (739),
`S-rankUa` (764), `S-ratioUa` (769), `S-descUa` (774), `S-kickUc` (793), `S-P0Uc` (798),
`S-spinUc` (803). Every one is a read join or an explicitly open case; none is a numeric
identity the prover could close, and the program's polynomial, rational and pair-complex
identities are all verified. The load-bearing checks are **exact
complex arithmetic**, not floats: `(-2i)^{-m} = (-1)^m (2i)^{-m}` (Lemma A), the D-row flip
`c_D -> -c_D`, the `O7` pair `sigma beta w^2, sigma beta conj(w)^2` with `(-2i)^{-6} = (2i)^{-6}`,
the tautology `sigma(w^2+conj w^2)^(k-l) = 2 sigma x^(k-l)` below `2l`, the live sum
`2 sigma beta_0 x^(l)` at `2l`, the two-tide row's pole-six coefficient `propto (c_+ - c_-)` at
both `+-i`, the normalised division `F/C - G/A = nl u/(AC)`, and the pole-ladder trichotomy
`1 + 2k` in `k`. No float is used as proof.

## 10. Files

Wrote only `three_bodies/leaves/h4-k5-tie-degenerate-launches-cover.md` and
`three_bodies/leaves/h4-k5-tie-degenerate-launches-cover.chem.py`. No round-1/2/3 leaf, note, other
worktree, the main checkout or chemlean was touched.
