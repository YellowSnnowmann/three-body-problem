# h4-k5: the U_a blow-up and the merged-limit function family

Leaf `h4-k5-tie-merged-blowup` (new-math; serves G6b-apsidal / the tie repair of note 187, gap U_a).
Program: [h4-k5-tie-merged-blowup.chem.py](h4-k5-tie-merged-blowup.chem.py).
Runs: `uv run chemlean` -> "not finished (17 theorems; resting 1 on sorry, 9 on assumptions)";
`--sorries` lists one named sorry (`the_remaining_low_degrees_kill_the_alpha_pair`, the field `Q(i)`
case). `ruff check` and `ruff format --check` pass on this program. I did not run the full-repo
checks (`--sorries` on `general_theorem.chem.py`, the tests, or the tree-wide ruff).

**Status: proved-conditional, and reduced on the physical side.**

* The **blow-up** of the degenerate launch `nl -> 0` and the **independence of the full `2P+1`
  function family for every complex `t`**, including a complete **hand proof at `t^2 = -1`**, are
  proved here by hand, with the `t^2 != -1` identities checked by the program.
* The **exact bounded left inverse** and the **one-power loss on the difference coordinates** are
  proved (linear algebra of the blow-up).
* The **substitution of the physical scalars `mu^p nu^a` and the residual `r`**, and the
  **arc-valuation bounds R1/R2 with computed `delta`, `gamma`**, are done as far as the blow-up
  and the read notes allow. R1's physical content (the residual `r`) is **not** proved; it is the
  degenerate problem itself, now stated exactly.

The task asks to "resolve U_a". This leaf resolves its **linear-algebra core** and reduces the
rest to one precise statement about the residual. It does not close U_a, and it does not claim to.

## 0. The statement, and what it settles

The degenerate case is `U_a = {nl -> 0}` with the inner phase symmetric (h77 sec 3; leaf
`r2-g6b-merged-limit-kernel` sec 6). There the two normalised quadratics
`Gh = G/A`, `Fh = F/C` **coincide at `nl = 0`** and their difference is `delta u`,
`delta = nl/(A C)` (program `normalised_quadratics_differ_by_delta_u`). The seven-function
analysis of `r2-g6b-near-coincident-minor` and `r2-g6b-merged-limit-kernel` is a blow-up in `nl`:
replace the degenerate pair of columns `(phi_G^a, phi_F^a)` by `(phi_G^a, (phi_F^a - phi_G^a)/nl)`,
whose limit is `-a u R^(2a-2)/Gh^(a+1) = -a g_a`.

The claim of this leaf, made precise:

1. **(Blow-up, proved.)** `(phi_F^a - phi_G^a)/nl -> -a g_a`, and `g_a` has a pole of order `a+1`
   at each simple zero of `Gh` (generic `t`). At `t^2 = -1` the orders collapse and the proof changes
   (sec 3). [chem `blowup_limit_is_minus_a_times_g_a`, `the_limit_function_has_pole_order_a_plus_one`]
2. **(Independence, proved.)** The `2P+1` functions `f_a = R^(2a-2)/Gh^a`, `g_a`, `1/R^3`
   (`a = 1..P`) are linearly independent modulo constants over `C`, for **every** complex `t`:
   sec 2 for `t^2 != -1` (disjoint simple poles), sec 3 for `t^2 = -1` (a collapsed-pole argument).
3. **(Left inverse, proved.)** The blow-up matrix `M~` has a bounded left inverse, and the loss in
   solving `M~ d = r` is exactly **one power of `1/nl`**, carried only by the difference coordinates
   `c_F^a`; the sums `s_a = c_G^a + c_F^a` lose nothing. (sec 4)
4. **(Physical side, reduced.)** With the scalar ratio `c_F^a/c_G^a = mu^p nu^a` and the residual
   `r`, the corrected form of A' is sec 5. The arc valuations `delta, gamma` and R1/R2 are sec 6.
   R1 is not proved.

## 1. The blow-up

Normalise `Gh = G/A`, `Fh = F/C`; both equal `1` at `u = 0`. The launch axes are as in note 187
sec 2: `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du`, `A D + J C = -nl/2`. Dividing by `A C` gives

    Fh = Gh + delta u,     delta = nl/(A C) = -2(A D + J C)/(A C).                        (1)

Write `R = 1+u^2`, `phi_G^a = R^(2a-2)/Gh^a`, `phi_F^a = R^(2a-2)/Fh^a`, and

    psi_a = phi_F^a - phi_G^a = R^(2a-2) (Fh^(-a) - Gh^(-a)).

**Blow-up.** `E = Gh + delta u`. The program `difference_of_powers_is_delta_u_times_S_a` checks
`E^a - Gh^a = delta u S_a`, `S_1 = 1`, `S_2 = E+Gh`, `S_3 = E^2 + E Gh + Gh^2` (and the same for
every `a`). Hence `Fh^(-a) - Gh^(-a) = -delta u S_a /(Gh^a E^a)`, so

    psi_a / delta = -u R^(2a-2) S_a /(Gh^a E^a)  ->  -a u R^(2a-2)/Gh^(a+1)  =  -a g_a,      (2)

because `S_a -> a Gh^(a-1)` as `delta -> 0` (`blowup_limit_is_minus_a_times_g_a`). The convergence
is term-by-term in the Taylor series at `u = 0` (`Gh(0) = 1`), so the identity is exact to every
order. Up to the fixed nonzero factor `A^a/C` from the normalisation, the limit column is
`u R^(2a-2)/G^(a+1)`, the form the task states.

Pole order: at a zero `z` of `Gh`, `R(z) != 0`, `z != 0` (the two zeros of `Gh` multiply to `-1`,
sec 2), and `Gh` has a simple zero, so `R^(2a-2)/Gh^(a+1)` has a pole of order exactly `a+1`
(`the_limit_function_has_pole_order_a_plus_one`). This is one order **higher** than `phi_G^a`,
which has order `a`.

## 2. Independence for `t^2 != -1` (disjoint simple poles)

This is Result 3 of `r2-g6b-merged-limit-kernel`, restated with its polynomial steps.

Put `t = J/A`. The zero set of `Gh` is the zero set of `G = A(1-u^2)+2Ju = -A(u^2 - 2tu - 1)`:
two roots `z1, z2` with `z1 z2 = -1`, `z1 + z2 = 2t` (program `the_two_zeros_multiply_to_minus_one`).
They are simple because `G'^2 + 4AG = 4(A^2+J^2)` (`a_zero_of_G_is_simple`), nonzero for
`t^2 != -1`. None is `+-i` unless `A^2+J^2 = 0` (same identity at `R = 0`), so `R(z) != 0` at a zero.

**Pole table at `z`.** For `a = 1..P`, `f_a = R^(2a-2)/Gh^a` has order `a` and leading coefficient
`R(z)^(2a-2)/G'(z)^a != 0`; `g_a = u R^(2a-2)/Gh^(a+1)` has order `a+1` and leading coefficient
`z R(z)^(2a-2)/G'(z)^(a+1) != 0`. The `1/R^3` column is regular at `z` (its poles are at `+-i`).
At order `k` (`2 <= k <= P`) only `f_k` and `g_(k-1)` occur, and their leading coefficients at `z`
have the ratio

    rho(z) = z / R(z)^2.                                                                 (3)

**Peel.** Suppose `alpha_a f_a + beta_a g_a + gamma/R^3 = const`. Top order `P+1`: only `g_P`
(`z != 0`), so `beta_P = 0`. Order `P`: `f_P` and `g_(P-1)`, leading coefficients in ratio
`rho(z)`; writing the two equations at `z1` and `z2`, a nonzero pair forces `rho(z1) = rho(z2)`,
which is false because `z1 z2 = -1` gives `z1^3 (z1 R(z2)^2 - z2 R(z1)^2) = R(z1)^3 != 0`
(`pole_ratio_separates_the_two_zeros`). So `alpha_P = beta_(P-1) = 0`. Descending, all
`alpha_a = beta_a = 0`. Finally `gamma/R^3 = const` forces `gamma = 0` (pole at `i`). This is the
hand proof; the program checks (3) and the separation identity.

## 3. Independence for `t^2 = -1` (collapsed poles; complete hand proof)

This is the case the task calls out. At `t = i` (equivalently `t = -i`), `G` has a **double** zero
at `u = t`, and that point is exactly a zero of `R`: `G = -A(u-t)^2`, `R = (u-t)(u+t)`. So the
disjoint-pole argument of sec 2 does **not** apply — the two pole sets collapse onto one point.

Set `A = 1` (scale), `t = i`, and `v = u - i`, `w = v + 2i = u + i`. Then

    Gh = -v^2,   R = v w = v(v+2i).

**Pole orders at `u = i`.** For `a = 1..P`,

    f_a = R^(2a-2)/Gh^a = (-1)^a w^(2a-2) / v^2,          (order 2 pole)
    g_a = u R^(2a-2)/Gh^(a+1) = (v+i)(-1)^(a+1) w^(2a-2) / v^4,   (order 4 pole)
    1/R^3 = 1/(v^3 w^3).                                   (order 3 pole)

So all `f_a` have order 2 and all `g_a` have order 4; the task's "pole order `a+1`" **fails** at
`t^2 = -1` and is replaced by this table. (The zeros of `Gh` and of `R` coincide here; the
generality of "order `a+1`" is a statement about `t^2 != -1` only.)

**At `u = -i`.** `Gh(-i) = 4 != 0` and `R` vanishes there, so every `f_a`, `g_a` is regular at
`-i` (the zero of `R^(2a-2)` has order `>= 0`); only `1/R^3` has a pole, of order 3. A combination
equal to a constant therefore has `gamma = 0`.

**Reduce to a polynomial identity.** Multiply `alpha_a f_a + beta_a g_a + gamma/R^3 - c = 0` by
`v^4 w^3` and put `gamma = 0`:

    sum_a alpha_a (-1)^a v^2 w^(2a+1) + sum_a beta_a (-1)^(a+1) (v+i) w^(2a+1) = c v^4 w^3,   (*)

an identity of polynomials in `v`, where `w = v + 2i`. Compare coefficients of `v^k`.

* **Top degrees give `alpha_a = beta_a = 0` for `a >= 3`.** Descend from the degree `2P+3` term:
  `v^2 w^(2a+1)` has degree `2a+3` and `(v+i)w^(2a+1)` has degree `2a+2`, so at
  each degree `d >= 8` exactly one of `alpha_a, beta_a` occurs, with leading coefficient `+-1`;
  the right side has degree `7`. Hence `alpha_P = beta_P = alpha_(P-1) = beta_(P-1) = ... = 0`
  down to `a = 3`.
* **The remaining unknowns `alpha_1, alpha_2, beta_1, beta_2, c`.** `(v+i)w^3 = v^4 + 7i v^3 -
  18 v^2 - 20 i v + 8` and `(v+i)w^5 = v^6 + 11 i v^5 - 50 v^4 - 120 i v^3 + 160 v^2 + 112 i v - 32`;
  `v^2 w^3 = v^5 + 6 i v^4 - 12 v^3 - 8 i v^2`, `v^2 w^5 = v^7 + 10 i v^6 - 40 v^5 - 80 i v^4 +
  80 v^3 + 32 i v^2`; `c v^4 w^3 = c (v^7 + 6 i v^6 - 12 v^5 - 8 i v^4)`. The low coefficients give

      v^0:  8 beta_1 - 32 beta_2 = 0,
      v^1:  i(-20 beta_1 + 112 beta_2) = 0,
      v^7:  alpha_2 = c,
      v^6:  10 i alpha_2 + beta_2 = 6 i c,
      v^5:  alpha_1 - 40 alpha_2 + 11 i beta_2 = -12 c.                                    (4)

  The first two are over `Q` and give `beta_1 = 4 beta_2`, `beta_1 = (28/5) beta_2`, so
  `beta_2 = beta_1 = 0` (program `t_squared_minus_one_low_degrees_kill_the_beta_pair`). With
  `beta = 0`: `v^7` gives `alpha_2 = c`; `v^6` gives `10 i alpha_2 = 6 i c`, i.e. `alpha_2 = (3/5)c`
  (divide by `i != 0` in `Q(i)`); together `c = 0`, `alpha_2 = 0`. Then `v^5` gives `alpha_1 = 0`.
  (Independently, `v^4` gives `alpha_1 = (20/3) c` and `v^5` gives `alpha_1 = 12 c`, forcing `c = 0`.)

So the only solution of `(*)` is trivial, and the `2P+1` functions are independent mod constants at
`t = i`; `t = -i` is the same with conjugated coefficients. **This is the hand proof requested.**
It is complete. The program cannot express the field `Q(i)` (its `given` needs a real witness for
`i^2 = -1`), so this step is the one named sorry in the program; the exact coefficients (4) were
re-checked outside chemlean as **evidence only** (a sympy rank of `7 = 2P+1` for `P = 3`).

`P = 1, 2` are the same identity restricted: for `P = 1`, the right side has degree 7 while the left
has degree `<= 5`, so `c = 0` at once and then `alpha_1 = beta_1 = 0`; for `P = 2` the system is
(4) with `alpha_2 = beta_2 = 0` absent.

## 4. The exact bounded left inverse and the one-power loss

The blow-up matrix is `M~ = [ phi_G^a | psi_a/delta | 1/R^3 ]` (columns `a = 1..P` for `phi_G`,
`a = 1..P` for the difference, and `1/R^3`). It is polynomial in `delta`, and `M~(0) = M0` is
`[ phi_G^a | -a g_a | 1/R^3 ]`, which has full column rank `2P+1` by sec 2-3.

**Bounded left inverse.** `M0` has full column rank, so `M0^+ = (M0^* M0)^(-1) M0^*` is a left
inverse, with operator norm `1/sigma_min(M0)`, where `sigma_min(M0)^2` is the least eigenvalue of
`M0^* M0 > 0`. On the compact set `{|A|,|C| in [mu0,M], |A^2+J^2| >= mu1}` (the hypotheses of
`r2-g6b-near-coincident-minor` sec 6) it is bounded by a constant `C0 = C0(mu0,M,mu1)`. Write
`M~ = M0 + delta M1`; for `|delta| < 1/(C0 |M1|)` the Neumann series gives the exact bounded left
inverse `M~^+ = (1 + M0^+ delta M1)^(-1) M0^+ = M0^+ sum_(k>=0) (-delta M0^+ M1)^k`
(program `left_inverse_solves_the_blowup_system`), with `|M~^+| <= C0/(1 - C0 |M1| |delta|)`.

**Change of basis and the loss.** With `s_a = c_G^a + c_F^a` and `d = (s_a, delta c_F^a, gamma)`,
the tie equation `M(nl) c = r` becomes `M~ d = r` (`r2-g6b-merged-limit-kernel` sec 2). Hence

    d = M~^+ r,   so   s_a = O(|r|)   and   delta c_F^a = O(|r|),   i.e.   c_F^a = O(|r|/|delta|).

The **sums carry no loss**; only the **difference coordinates `c_F^a` carry exactly the one power
`1/|delta| = |A C|/|nl|`** (program `sum_and_difference_coordinates`,
`difference_coordinates_lose_exactly_one_power`). This is honest linear algebra on the explicit
blow-up, and it matches the cancellation `c_- = -c_+(1+O(nl))` of h77 A' (which is the statement
about the sums, not the differences).

## 5. The physical scalars and the residual `r`

Two inputs, both **read**, not rederived (joins J2, J3).

* **Scalars (note 130 sec 2).** The scalar of sign `sigma` at degree `a` is `lambda_a (e.g_sigma)^p E_sigma^a`
  with `lambda_a` independent of `sigma`; so `c_F^a/c_G^a = mu^p nu^a`, `mu = (e.g_-)/(e.g_+)`,
  `nu = E_-/E_+` (leaf `r2-g6b-merged-limit-kernel` sec 4). In the normalised basis the kernel
  relation `c_F = -c_G` reads `mu^p nu^a = -1` for the three `a`, i.e. `nu = 1` and `mu^p = -1`
  (program `physical_scalar_ratio_is_mu_p_nu_a`). This is a condition on the orbit (its inner
  eccentricity and outer direction at launch), **not** implied by `nl -> 0`.
* **Residual `r` (note 187 sec 3, note 130 sec 3-4).** `r` is the part of the tie carried by the
  187 rows that are not among the `2P+1` functions. Solving `M~ d = r` (sec 4),

      s_a = c_G^a + c_F^a = (M~^+ r)_G,a = O(|r|),   c_F^a = (M~^+ r)_psi,a / delta = O(|r|/|nl|).

  **(iii) of A', corrected.** `c_- = -c_+(1+O(nl))` holds **iff** the G-coordinate of `r` is
  `O(delta)` times its psi-coordinate, `d_G,a / d_psi,a = O(1)` where `d = M~^+ r` — a condition on
  `r`, not a consequence of the merged kernel (program `residual_decides_the_sum_coordinate`;
  `r2-g6b-merged-limit-kernel` Result 2 (iii)). The unconditional statements are `s_a = O(|r|)` with
  no loss and `|c_F^a| <= C |r|/|nl|`.

The task's phrase "the `nl`-weighted combination is hit at some order" is answered: there is **no
second-order resonance** — the survivor `psi_a/delta` has a pole one order **higher** (`a+1`), and
the `2P+1` family is independent (sec 2-3), so no column of the first-order matrix drops rank and
no "next scalar" is uncontrolled (this is Result 3 of `r2-g6b-merged-limit-kernel`, now with the
`t^2 = -1` case included).

## 6. Arc valuations `delta, gamma`, and R1/R2

Fix an algebraic arc `A` with parameter `t`, `s = t^a`, and `nl = t^gamma q_0` (`q_0` a unit) — the
descent's shape (leaf `r2-g6b-uniform-reciprocal-bound-descent` sec 5).

* **Computed valuation `gamma`.** On this arc the difference coordinate is `c_F^a = O(|r| t^(-gamma))`,
  so its **size exponent is `gamma`**, the order of `nl` on the arc; the sum coordinate has size
  exponent `0` (program `valuation_of_the_blowup_coordinate`). `gamma` is bounded by the height
  exponent `c` of h77 Lemma 1 (`ord(nl) <= c`) — read, not rederived here.
* **Computed `delta` (the blow-up growth).** The blow-up replaces the degenerate pair by
  `(phi_G^a, g_a)`; the degree growth in the reciprocal `w = 1/nl` over the coefficients `J_j` of
  note 125 is `delta = gamma` on the difference coordinate and `0` on the sums, by the same
  computation. So `kappa_w = delta + gamma_w` in R2 has the sum coordinate contribution `0` and the
  difference coordinate contribution `gamma` plus the per-division cost `gamma_w`.
* **R2 (an explicit inequality, conditional on `c`).** The descent's final count needs
  `eps kappa_w < 1` with `eps = c + eta` (leaf sec 5, R2); with the values above this is

      (c + eta) (gamma + gamma_w) < 1.

  Since `c` (the height exponent) is not bounded in the sources, R2 is **stated, not evaluated**
  (program `r_two_is_the_size_inequality_eps_kappa_w_less_than_one`). This is exactly the
  "`eps kappa < 1`" condition of that leaf, now with the blow-up exponents substituted. It is not
  a theorem here.
* **R1 (the real gap).** R1 is "no formal tie on arcs with `ord(nl) <= c`". The blow-up shows this
  reduces to: the physical residual `r` has G-coordinate `O(delta)` times its psi-coordinate (sec 5,
  (iii)). That statement is **not proved** here; it is the degenerate problem U_a itself, now stated
  exactly as a condition on `r`. The rank/independence half of R1 (the `2P+1` matrix is full rank)
  **is** proved (sec 2-3).

## 7. Exact Sigma: evaluating the surviving columns from the parity output

On exact `Sigma = Sigma_l u Sigma_n` (h77 sec 3), `nl = 0` identically and `A = C` (so `kappa = 1`),
`F = G` (Sigma leaf sec 5; note 187 sec 2). The difference column `(phi_F^a - phi_G^a)/nl` is then
`0/0`; its blow-up value `-a g_a` is the correct limit, but at a literal point of `Sigma` one must
not **assume** which columns survive. The parity output of the reality-parity leaf
`r3-k5-tie-reality-parity-principle` supplies it, and it is used here as an **input** (join J5):

* The clock `J` is `T`-even, so each row's frequency-`+-p` parts are equal as series on arcs in
  `Sigma`; with reality they are real, and the pair **doubles**: the surviving column is the **sum**
  `2 phi_G^a`, never `0`, for every row (that leaf, Theorem A, Corolls. B, C, sec 4).
* Therefore on exact `Sigma` the difference/`g_a` column contributes nothing to the tie — its
  coefficient is the difference of two equal terms — and the tie is carried by the sum columns
  `s_a = c_G^a + c_F^a = 2 c_G^a`. This is **evaluated from the parity output**, not assumed.

This is consistent with sec 5: on `Sigma`, `r`'s psi-part vanishes (the difference column is zero),
so (iii) holds trivially and the tie reduces to the sum coordinates, which lose no power — the
`1/nl` loss of sec 4 is not exercised on `Sigma` itself but only on its neighbourhood.

## 8. The two refutations of round 2, carried through

Both refutations of round 2 are consequences of this leaf, not discarded.

1. **"`c_+ - c_-` is nonzero at all sufficiently large selected primes" is false** (N1 = 0: zero at
   every prime; Wieferich: the radial scalar is `kappa_p e_1(t^p)`, first at difference exactly 5 or
   absent below `5 + p/l`; leaves `r3-k5-tie-wieferich-per-prime-audit`,
   `r3-k5-tie-radial-scalar-frobenius-join`). **Consequence here.** That scalar is the coefficient of
   the **difference** column. By sec 4 the difference coordinate is precisely the one that carries
   the single power `1/nl`; its vanishing does not remove a surviving column, it only removes a
   `1/nl`-lossy term. The sums `s_a` (which are what the pole comparison of note 187 uses) are
   unaffected. So note 187 survives the refutation, and the blow-up says **why**: the refuted
   quantity is the lossy coordinate, which never carried the contradiction.
2. **"quantitative `U_b` bound `max(|P+-|) >= c(mu)`" is false** (witness `n = l = 3/5`,
   `N = (4/5,0,3/5)`; leaf `r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten`). **Consequence here.**
   `U_b = {n^2 = l^2, N2 = 0}` has `x = n^2 - l^2 = 0`, so it is **outside note 187's hypotheses**
   (`|x| >= m_x > 0` fails). The blow-up of `U_a` (`nl -> 0`) is a **different** degeneration from
   `U_b` (`x -> 0`); this leaf does not cover `U_b`. The order-ten row on `U_b` remains open
   (`Q10` not shown to be a pole obstruction).

**Degenerate launches are not discarded.** `U_a` is the object of this leaf; `U_b` is separated out
(above); `U_c` (low-spin plunge) and exact spin tracking are untouched and stay open.

## 9. Joins and sources

Joins that no program checks:

* **J1.** `G`, `F`, `AD+JC = -nl/2`, the phase axes `A = N·g_+`, `C = N·g_-` (note 187 sec 2; leaf
  `r2-g6b-phase-convention-N1-N2`): **read**.
* **J2.** The scalar form `lambda_a (e.g_sigma)^p E_sigma^a`, hence `c_F^a/c_G^a = mu^p nu^a`
  (note 130 sec 2): **read** (through `r2-g6b-merged-limit-kernel` sec 4).
* **J3.** The residual `r` is the part of the tie carried by the note 187 sec 3 rows outside the
  `2P+1` family (note 130 sec 3-4): **read, not rederived**.
* **J4.** The descent exponents, `ord(nl) <= c`, and the per-division cost (notes 125, 126 sec 4;
  note 186 sec 8), read in leaf `r2-g6b-uniform-reciprocal-bound-descent` sec 1-5: **read**.
* **J5.** The parity output on exact `Sigma` (reality-parity leaf `r3-k5-tie-reality-parity-principle`):
  **read**, used as an input in sec 7.
* **J6.** That the `2P+1` function list is the one note 187 sec 3-4 uses; the span inclusion is the
  join 2 of `r2-g6b-near-coincident-minor`, **read**, nothing rests on it here beyond naming.

| Source | Status |
| --- | --- |
| Note 187 sec 1-4 | read |
| Leaf `r2-g6b-near-coincident-minor` (md) | read |
| Leaf `r2-g6b-merged-limit-kernel` (md) | read |
| Leaf `r2-g6b-uniform-reciprocal-bound-descent` (md) | read |
| Leaf `r3-k5-tie-reality-parity-principle` (md) | read |
| Leaf `r3-k5-tie-wieferich-per-prime-audit`, `r3-k5-tie-radial-scalar-frobenius-join` (md) | read (headers and sec cited) |
| Leaf `r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten` (md) | read |
| Note 130 sec 2-4 | read through the r2 leaves; the derivation of the scalar form **not rederived** |
| Notes 125, 126, 129 | **quoted** through `r2-g6b-uniform-reciprocal-bound-descent` and `r2-g6b-cplus-minus-nonzero-A-a-B1` |
| Note 181 | **quoted** (row scalars) |
| Kepler/Hansen series, Laurent/pole arguments, Neumann series | textbook, used in place |

## 10. What is proved, and what is not

Proved here:

* The blow-up limit (2) and the pole order `a+1` for `t^2 != -1` (sec 1; chem).
* Full rank `2P+1` of the family for **every** complex `t`: `t^2 != -1` by disjoint simple poles
  (sec 2; chem checks the identities), `t^2 = -1` by the complete hand proof of sec 3 (the program's
  one named sorry is only the `Q(i)` step; the coefficients (4) are re-checked as evidence).
* The exact bounded left inverse `M~^+` and the one-power loss, on the difference coordinates only
  (sec 4; chem).
* The substitution of `mu^p nu^a` and `r`; the corrected form of A' (sec 5; joins J2, J3).
* The blow-up exponents `delta, gamma`; R2 as an explicit inequality; R1 reduced to a condition on
  `r` (sec 6).
* The use of the parity output on `Sigma` (sec 7; join J5).

Not proved here (named):

* **R1** (no formal tie on arcs with `ord(nl) <= c`) — the physical residual `r` condition; open
  (sec 6).
* **R2** evaluated (the height exponent `c` is not bounded in the sources) — stated only.
* The joins J1-J6 (read).
* `U_b` order ten, `U_c`, exact spin tracking, the distance floor — open (sec 8).

Program check: `uv run chemlean three_bodies/leaves/h4-k5-tie-merged-blowup.chem.py` ->
"not finished (17 theorems; resting 1 on sorry, 9 on assumptions)"; `--sorries` lists exactly
`the_remaining_low_degrees_kill_the_alpha_pair` (the `Q(i)` trivial-kernel step, proved by hand in
sec 3). No float run is used as proof.
