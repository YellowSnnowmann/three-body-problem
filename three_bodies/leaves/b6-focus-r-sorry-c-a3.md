# b6-focus-r-sorry-c-a3: exact child sorry C (equal-mass circular order), attempt 3

Exact child **sorry C** of parent **R** of [LEAF_B.md](../../LEAF_B.md): the equal-mass
circular order. Independent attempt 3; it edits no existing proof. Program:
[b6-focus-r-sorry-c-a3.chem.py](b6-focus-r-sorry-c-a3.chem.py), **11 exact theorems, no
`sorry`, no float** (run results in section 6).

**Status: reduced, `strict_closed = false`.** The attempt separates two statements the
earlier leaf runs together, proves the one the parent uses, and blocks the other at one
named analytic lemma. In one place:

1. **The child's conclusion is proved**, conditional on the outer inputs (O1)-(O6):
   `e(R) = |Z0| (1 + O(R^-3/2))` with `|Z0|/(mu3 (a/R)^3) in [4 sqrt2/3, 3]`. The proof is a
   **finite-order** argument (sorry-A section 7.1): `E = Z0 + O(R^-9/2)`, `Z0` the zero-mean
   quadrupole oscillation. It does **not** use `N1` or `N2`. Section 2.
2. **The parent's "so" is not the route.** The bound `e(R) in [..]` is *not* a consequence
   of the mean vector being small beyond all orders: a small mean says nothing about the
   size of the oscillation. It follows from the finite-order osculating control. The
   all-orders mean is a separate statement, neither implied by nor implying the order
   bound. Section 0.
3. **The literal all-orders osculating form is not what `N1`/`N2` give.** Their proved
   content is that the *mean* is `O(R^-M)` for every `M`, not that `E = E_osc + O(R^-M)`.
   The osculating form is established only to `O(R^-9/2)`; beyond that it needs the
   second-order quadrupole coefficient at `R^-9/2` to vanish, which nothing here shows.
   Section 3.
4. **The all-orders mean reduces to exactly one analytic lemma, `N1`** (finite-order
   equivariant averaging with a uniform remainder), with `N2` bookkeeping. `N1` is an
   inequality between analytic functions (small divisors, Cauchy estimates), not an
   algebraic identity. Chemlean checks exact algebra and first-order ODE signs, not uniform
   remainder estimates, so `N1` cannot be discharged in this file. This is the precise
   blocker. Section 3.
5. **Every equality and degenerate case** is listed and handled in section 4.

So the parent's usable content (the order `R^-3`, two-sided, with the sharp constant) is
obtained; the `N1`/`N2` reduction is reduced to the one analytic step, and is not needed for
that content.

## 0. The child, disambiguated

The parent ([b4-x-integration-r-node](b4-x-integration-r-node.md) section 5) writes sorry C
as: *"the mean eccentricity vector stays zero beyond every finite order, so `e(R) in
[(4 sqrt2/3), 3] mu3 (a/R)^3 (1 + O(R^-3/2))` (planar)."* The earlier leaf
[r2-g6-r-circular-sorryC-equal-mass-all-orders](r2-g6-r-circular-sorryC-equal-mass-all-orders.md)
writes it as one conditional claim: *"for every `M`, `E(t) = E_osc(t) + O(R^-M)`"* with
`E_osc` only the leading oscillation. These are **two different statements**, joined there by
"so":

* **(C-order)** `e(R) = |Z0| (1 + O(R^-3/2))`, `|Z0|/(mu3 (a/R)^3) in [4 sqrt2/3, 3]`.
  This is the conclusion the parent uses. It is an **osculating**, finite-order statement.
* **(C-mean)** the `phi`-mean of `E` is `O(R^-M)` for every `M`, i.e. the averaged
  eccentricity vector is zero beyond every finite order. This is the all-orders statement,
  and it is what `N1`+`N2` prove.

The join "mean small, **so** order bounded" is false as stated. Write `E = <E> + (E - <E>)`.
A bound on `<E>` gives no bound on the oscillation `E - <E>`. The order bound comes from
the osculating statement `E = Z0 + O(R^-9/2)`, not from the mean. So the parent needs
**(C-order)**, and the leaf's `N1`/`N2` machinery targets **(C-mean)**. This file proves
(C-order) and reduces (C-mean) to `N1`.

Nothing is weakened: (C-order) is exactly the "so ..." clause the parent states and uses,
and (C-mean) is exactly the "mean ... zero beyond every finite order" clause. They are both
kept; only the false implication between them is removed.

## 1. Reading, sources, joins

| Source | Status |
| --- | --- |
| [b4-x-integration-r-node](b4-x-integration-r-node.md) (the parent, sections 5 and 9) | **read in full** |
| [r6-forced-eccentricity](r6-forced-eccentricity.md) (sections 3, 4.1, 4.2, 4.3, 5, 6.1) | **read in full** |
| [r2-g6-r-circular-sorryC-equal-mass-all-orders](r2-g6-r-circular-sorryC-equal-mass-all-orders.md) and its `.chem.py` | **read in full** |
| [r2-g6-r-circular-sorryA-averaging-remainder](r2-g6-r-circular-sorryA-averaging-remainder.md) (sections 2-7) and its `.chem.py` header and Z0/Z1 part | **read** |
| [r2-g6-r-circular-sorryB-parabolic-outer-orbit](r2-g6-r-circular-sorryB-parabolic-outer-orbit.md) | **read in full** |
| [b4-r-return-forced-eccentricity-sorries](b4-r-return-forced-eccentricity-sorries.md) (sections 3-4, 7) | **read in full** |
| [b4-r-return-circular-limit-sorries](b4-r-return-circular-limit-sorries.md) (sections 1-2) | **read in full** |
| chemlean specs `language.md`, `every-case.md`, `each-n.md`, `growth.md`, `sorry.md` | **read** (for the prover's limits) |
| `LEAF_B.md` row R | **not opened directly**; quoted through the parent |
| note 41, note 182 | **not read as files**; used only as quoted inside r6 and the sorry-A/B leaves |
| `r1-parabolic-asymptotics` | **not read here**; `(O1)-(O6)` are cited through the sorry-A/B leaves |
| any paper (Arnold, Neishtadt, Sanders-Verhulst, Kozai, Lidov, Chazy) | **not read**. Named only as the kind of result `N1` is |

**Joins made by reading, checked by no program.**

* **J1.** The outer inputs `(O1)-(O6)` of sorry-A section 2, from r1 and the sorry-B leaf:
  `R' > 0`, `|R R'^2 - 2K| <= c2/R`, `|theta'| = |h_o|/R^2 = O(R^-2)`, `|R''| <= 3K/(2R^2)`,
  `|Omega'|` bounded, `|a_in/a_inf - 1| <= c_a R^-3`, `|E| <= c_E R^-3/2`. Taken as the
  interface, not re-proved.
* **J2.** Sorry-A's transformed equation (5.1) and the finite removal `Z0, Z1, Z2, Z3`
  giving `E - Z0 = -int_t^inf F_rest ds` with `|F_rest| <= C R^-6` at `d = 0`, hence
  `E = Z0 + O(R^-9/2)` (sorry-A section 7.1). Read; the algebra of the pieces is checked
  there and the constants re-checked here (sections 1 and 5 of the program).
* **J3.** r6's identities (3.1), (3.2), the parity/degree count (section 4.3), and formula
  (1.1). The Fourier coefficients and the range are re-checked here by program.
* **J4.** The mean-zero reading: `Z0` is the zero-mean `phi`-antiderivative, so `<Z0> = 0`,
  and `(C-mean)` is the statement about `<E>` (sorry-C section 3). Read.
* **J5.** `N1` (finite-order equivariant averaging with remainder) and `N2` (the
  composition), sorry-C section 5. These are the analytic steps; `N1` is not proved in-repo.

No outside source was opened. Nothing rests on an unread paper.

## 2. `(C-order)` is proved by finite-order removal

Setting: planar, equal masses `m1 = m2`, inner energy limit `E_inf = 0`, inner semi-major
axis `a_inf`, outer orbit the parabolic escape, `R -> inf`, `Omega = theta' = O(R^-2)`.
`c = mu3 (a_inf/R)^3`, `z = e^(i phi)`, `w = e^(i theta)`, `u = phi - theta`. By r6 (3.3),

    Z0 = c [ -(1/2) z + (9/4) z^-1 w^2 + (1/4) z^3 w^-2 ] = c w g(u),
    g(u) = -(1/2) e^(iu) + (9/4) e^(-iu) + (1/4) e^(3iu),                          (2.1)

so `|Z0| = c |g(u)|` depends on `u` only. **The program checks** `dZ0/dphi = (3.1)` and that
`Z0` has no `z^0` term, so `<Z0> = 0` (`z0_is_the_zero_mean_antiderivative_of_the_quadrupole_series`).

**Theorem 2.1 ((C-order); proved-conditional on J1-J3).** There is `R_0` such that for
`R >= R_0`,

    E = Z0 + O(R^-9/2),      e(R) = |E| = |Z0| (1 + O(R^-3/2)),
    |Z0| / (mu3 (a_inf/R)^3) in [4 sqrt2/3, 3].

*Proof.* J2 gives `E = Z0 + O(R^-9/2)`. In the decomposition `E = Z0 + Z1 + Z2 + Z3 + Et`,
`Z2 = 0` at `d = 0`, `Z1 = O(R^-9/2)` and `Z3 = O(R^-5)` by their sizes, and the
decomposition gives `E - Z0 = -int_t^inf F_rest ds`, the tail of the rate `R^-6`, so
`E - Z0 = O(R^-9/2)`. (The `Z1`, `Z3` pieces cancel exactly against the same terms inside
`Et`; only the order is used here. The leftover rate `F_rest` is `R^-6`, from the
second-order quadrupole, the Taylor remainder `Phi_{>3}`, and `delta[..]`; program
`a_rate_of_order_minus_six_has_a_tail_of_order_minus_nine_halves`.) The range comes from
`|Z0| = c|g|` and J3: `|g|^2 = (9c_u^2 - 10 c_u + 17)/4` with `c_u = cos 2u`
(`the_modulus_squared_of_the_quadrupole_oscillation_is_a_quadratic_in_cos_2u`); this is
`9/4 (c_u - 5/9)^2 + 32/9`, so `|g|^2 >= 32/9` with equality at `c_u = 5/9`
(`the_sharp_lower_bound_is_32_over_9_at_an_interior_point`), and
`36 - (9 c_u^2 - 10 c_u + 17) = (1 + c_u)(19 - 9 c_u) >= 0` on `[-1,1]`, so
`|g|^2 <= 9` with equality at `c_u = -1` (`the_upper_bound_is_9_at_the_endpoint_minus_one`).
Then `|Z0| >= (4 sqrt2/3) c > 0`, and `|E - Z0| <= C R^-9/2 = |Z0| O(R^-3/2)`, so the
triangle inequality (`a_remainder_of_relative_size_q_keeps_the_leading_range`) gives
`|E| = |Z0| (1 + O(R^-3/2))`. ∎

The two error orders match: `R^-9/2` absolute over `|Z0| ~ R^-3` is `R^-3/2` relative
(`a_remainder_of_order_minus_nine_halves_is_relative_order_minus_three_halves`). No `N1` and
no `N2` enter. This is sorry-A section 7.1, restated as the exact child and with the constant
range re-derived.

**What is not in Theorem 2.1.** It does not say `E - Z0` is beyond all orders. It says
`O(R^-9/2)`, which is sharp as an order statement: the second-order quadrupole tail is
`R^-9/2` (r6 section 5 table), so the osculating form cannot be pushed past `M = 9/2`
without showing that coefficient vanishes. That is the next section.

## 3. `(C-mean)`: the correct all-orders statement, reduced to `N1`

**Correct all-orders statement ((C-mean)).** For every `M`, the `phi`-mean
`<E>(t) = O(R^-M)` as `R -> inf`.

This is what the `N1`/`N2` argument proves. It is separate from Theorem 2.1:
(C-mean) bounds the average, Theorem 2.1 bounds the oscillation, and neither implies the
other.

**The mechanism, restated exactly (sorry-C section 5).**

* **`N1` (analytic; open).** For every `N` there are an equivariant near-identity change of
  variables on `(E, phi, a)` and the outer variables, and a normal form
  `E~' = F_N(E~, slow)` with `F_N(0, slow) = 0`, `F_N` odd in `E~`,
  `|dF_N/dE~| <= C R^-3`, and remainder `|r_N| <= C_N t^-(2+N)` along the circular-limit
  orbit.
* **`N2` (bookkeeping, conditional on `N1`).** `E_inf = 0` gives `E~ -> 0`, and
  `E = E~ + (oscillating part)`, the first-order part equal to (2.1) up to relative
  `O(R^-3/2)`.
* **Closure (proved; program).** `u' = F_N(u) + r_N` with `|F_N(u)| <= L(t)|u|`,
  `L(t) <= C t^-2`, `|r_N| <= C_N t^-(2+N)`, and `u -> 0`. Then
  `M(t) = sup_{s>=t}|u(s)|` obeys `M <= (C/t) M + C_N t^-(1+N)/(1+N)`, and
  `M <= theta M + b` with `theta <= 1/2` gives `M <= 2b`
  (`the_backward_closure_step_gives_twice_the_forcing`). So `|E~| <= 2 C_N t^-(1+N)/(1+N)`
  for every `N`, and since `E = E~ + (zero-mean oscillations)`, `<E> = O(R^-M)` for every
  `M`.

**The precise blocker is `N1`.** It is a theorem of real analysis: solve the homological
equation on the nonzero harmonics with the small divisors `n`, `n - 2 Omega`, `3n - 2 Omega`
(kept `>= n/2` from zero by `Omega = O(R^-2)`, J1), then bound the near-identity map and
the remainder by Cauchy estimates. The output is a **uniform inequality** between analytic
functions, `|r_N| <= C_N t^-(2+N)`, not a polynomial identity. Chemlean's prover checks
exact algebraic identities and first-order ODE sign conditions (`lasts`, `gronwall`); it has
no rule for uniform remainder estimates under a change of variables. So `N1` cannot be
discharged in a `.chem.py` file, and no in-repo proof of it exists. Citing Arnold/Neishtadt
without reading or writing the estimates would be a read-only join, which the task forbids
for a strict close. Hence `strict_closed = false`.

**Why `N1` is not needed for the child's content.** The parent uses `(C-order)`, proved in
section 2. `(C-mean)` is a stronger statement about a different quantity. So the parent's
sorry C item is supplied by Theorem 2.1; `(C-mean)` is the residual, not a step of
Theorem 2.1.

## 4. Every equality and degenerate case

1. **Equal masses `d = 0` (the hypothesis).** Even tidal degrees carry the factor
   `a_m^j - b_m^j`, which is `0` at `a_m = b_m = 1/2`; odd degrees carry
   `-(a_m^j + b_m^j) = -2 (1/2)^j != 0`. The program checks `j = 1, ..., 6`
   (`equal_masses_turn_off_every_even_degree_and_keep_every_odd_degree`). Odd degrees have
   no secular source at `E = 0` by the parity count (r6 section 4.3), so **no** degree has a
   secular source at `E = 0`. This is where `d = 0` is used and why the octupole tail (the
   `R^-5/2` term at `d != 0`) is absent.
2. **Lower-bound equality `c_u = cos 2u = 5/9`.** Attained, and `5/9 in [-1, 1]`; equality
   is a genuine interior minimum `|g|^2 = 32/9`
   (`the_sharp_lower_bound_is_32_over_9_at_an_interior_point`). So `4 sqrt2/3` is sharp and
   `|g| > 0` always (`32/9 > 0`).
3. **Upper-bound equality `c_u = -1`.** Attained at the endpoint `2u = pi`; `|g|^2 = 9`.
   The factorization `36 - (9c_u^2 - 10c_u + 17) = (1 + c_u)(19 - 9 c_u) >= 0` on `[-1,1]`
   (`the_upper_bound_is_9_at_the_endpoint_minus_one`). So `3` is sharp.
4. **The old constant `3/2`.** `9/4 < 32/9`, so `3/2` is valid but not sharp
   (`the_lower_constant_is_strict_and_the_old_three_halves_is_not_sharp`). The exact range
   is `[4 sqrt2/3, 3]`, not `[3/2, 3]`.
5. **`|Z0| = 0`.** Impossible in the plane: `|Z0| = c|g| >= (4 sqrt2/3) c > 0`. So the
   relative error `O(R^-3/2)` and the lower bound are well defined. (In space `|Z0_vec|`
   *can* vanish, at `sin^2 iota = 1/4`, `cos^2(phi - theta) = 0`
   [b4-r-return-forced-eccentricity-sorries] section 7; this is why the lower bound is
   **planar-only**, as the child says.)
6. **`sigma = +- 1` (prograde/retrograde).** `Z0` is the same and the mean forcing is zero;
   `sigma` appears only in the unequal-mass tail `T`, which is absent at `d = 0` (r6
   section 3).
7. **`h_inf = 0` (radial outer) or `h_inf != 0`.** The finite-order argument uses the outer
   orbit only through `(O1)-(O6)`, which hold in both cases (`(O2)` bounds `|Omega|`, not
   `h_inf`). The modulus `|Z0|` depends on `u = phi - theta` only. Both are covered.
8. **`a_in != a_inf`.** `|a_in/a_inf - 1| <= c_a R^-3` `(O5)`, so `c = mu3 (a_in/R)^3`
   differs from `mu3 (a_inf/R)^3` by relative `O(R^-3)`, inside the `O(R^-3/2)` relative
   error. Absorbed.
9. **Non-resonance.** The frequencies `n`, `n - 2 Omega`, `3n - 2 Omega` (up to sign) stay
   `>= n/2` from zero for large `R` since `Omega = O(R^-2)` `(O2)`; the finite-order
   removal has no small-divisor obstruction. (This is exactly the input `N1` also needs.)
10. **Spatial case.** Off the plane the leading octupole coefficient carries
    `sin iota`, and `|Z0_vec|` can vanish; the lower bound is planar-only. The child is
    stated planar. The spatial interface is
    [b4-r-return-forced-eccentricity-sorries] sections 2 and 7, not claimed here.
11. **Osculating all-orders form `E = E_osc + O(R^-M)`.** With `E_osc = Z0(1 + O(R^-3/2))`
    (the leading oscillation only), `E - E_osc = O(R^-9/2)`, so the form is established for
    `M <= 9/2` and needs the second-order quadrupole coefficient at `R^-9/2` to vanish for
    `M > 9/2`. Nothing here shows it vanishes. The correct all-orders statement is the mean,
    item (C-mean) in section 3.

## 5. What is shown and what is not

**Shown by exact program (11 theorems, no sorry, no float).** The mass factor of every tidal
degree at equal masses; `|g|^2` and its range `[32/9, 9]` with both ends (a `5/9` interior
minimum and a `c_u = -1` endpoint maximum); `|g| > 0`; the backward-Gronwall closure
`M <= 2b`; the triangle-inequality range preservation of a relative remainder; the tail and
relative orders `R^-6 -> R^-9/2 -> R^-3/2`; the exact `Z0`/`Z1` identities (`Z0` is the
zero-mean antiderivative of (3.1), `Z1` removes `dZ0/dt`).

**Shown by hand, on the joins J1-J4 (read only).** Theorem 2.1 `(C-order)` from sorry-A
section 7.1: `E = Z0 + O(R^-9/2)` and the two-sided bound. The reduction of `(C-mean)` to
`N1`+`N2`+ the proved closure.

**Not shown, and named as the precise blocker.**

* **`N1`.** Finite-order equivariant averaging with a uniform remainder `C_N t^-(2+N)`,
  every order. Analytic, not algebraic; not in-repo. Section 3.
* **The finite-order remainder `E = Z0 + O(R^-9/2)` itself** rests on the hand analytic steps
  of sorry A and the outer inputs `(O1)-(O6)` (J1, J2). It is a read-only join here, so even
  Theorem 2.1 is **conditional**, not strict.

**Not claimed:** that `N1` holds or fails; that `(C-mean)` holds or fails; that the
second-order quadrupole coefficient at `R^-9/2` is nonzero or zero; that any specific orbit
has `E_inf = 0`; that node R or M0 closes. No float run is used as proof.

## 6. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run ruff check three_bodies/leaves/b6-focus-r-sorry-c-a3.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-r-sorry-c-a3.chem.py
uv run chemlean three_bodies/leaves/b6-focus-r-sorry-c-a3.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-r-sorry-c-a3.chem.py
```

Recorded exactly: `ruff check` reports `All checks passed!`; `ruff format --check` reports
`1 file already formatted`. Both `chemlean` calls report
`ok (11 theorems; resting 6 on assumptions)` and print the `@main` line
`equal-mass circular order: E = Z0 + O(R^-9/2), so e(R) = |Z0| (1 + O(R^-3/2)), with
|Z0| / (mu3 (a/R)^3) in [4 sqrt2/3, 3].` The 6 "assumptions" are the `given(...)` hypotheses
of the conditional algebra, not gaps. `--sorries` lists **no** `to show:` line: the program
has no `sorry`. No float. The general-theorem check was not run: no file there changed, and
the final judge owns it.
