# h6-shared-join-1-h-chart-p-powers

Shared exact read-join. Type: J-coordinates. It closes the chart-change `p`-powers that the leaf
[h4-k3-twist-mixed-rate-gronwall](h4-k3-twist-mixed-rate-gronwall.md) lists as the read `CHG-p`
(its section 1 and the `sorry` in its program). Program:
[h6-shared-join-1-h-chart-p-powers.chem.py](h6-shared-join-1-h-chart-p-powers.chem.py).

**Status: proved-conditional; `strict_closed = false`.** The three `p`-orders are no longer read
from note 185. They are computed here from the chart's explicit Poisson tensor and the `p^6 xi^3`
weight of the perturbation: every row is a single outer-bracket application, and each carries
`p^7`. What is not algebraic is the step from the bracket to the finite chart change (a flow
displacement) and, only if the constants must be free of the band width, a derivative bound on the
higher generators. Those are the standard analytic inputs `A-flow` and `A-Cauchy`; they are not
reads of a note and are not expressible in chemlean without a new proof rule. Nothing is weakened,
no case dropped, no float run used.

## Sources, and read status

* [Note 185](../notes/185-b-shrinking-band.md) section 2, lines 53 to 111. **Read in full.** Used:
  the chart `xi = 1/(p^2 R)`, `N = Y/R`, `zeta = V/p`; the perturbation `U = -<Psi> + O(p^12
  xi^3)`; and the sentence "The inverse changes of inner entries are `O(p^6 xi^3)`. The changes of
  `N, zeta, xi` are respectively `O(p^7 xi^4)`, `O(p^7 xi^4)`, `O(p^7 xi^5)` by the outer bracket,
  with the same estimates for the forward change."
* [Note 52](../notes/52-b-averaging.md) section 1, lines 27 to 62, and sections 2 and 3, lines 63
  to 191. **Read.** Used: the exterior chart and its brackets `{t, f zeta_j} = -eps t^2 e_j`,
  `{e_k, f zeta_j} = eps t (delta_kj - e_k e_j)`, the `t^3` divisibility, and the averaging
  recursion. This is the consumer's existing `STEP`, not a new read.
* [h4-k3-twist-mixed-rate-gronwall](h4-k3-twist-mixed-rate-gronwall.md) and its program. **Read.**
  Its section 4 / Lemma B proves the `xi^3` divisibility and smoothness (there called U-A); its
  `the_chart_change_xi_powers` checks the `xi`-powers `xi^5`, `xi^4`; its `CHG-p` `sorry` carries
  the `p`-powers. Its section 4a proves the exterior tensor used below.
* [h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md). **Read, not needed.**
  It proves the same sentence of note 185 (its J-xi) with the fuller `d`-free bookkeeping, and
  identifies the same two analytic inputs. It is a cross-check, not a dependency.
* No paper. No float run.

## The statement

Coordinates in the exterior chart: `xi = 1/(p^2 R)`, `N = Y/R` (a unit vector), `zeta = V/p`, and
the inner entries `w`. Let the perturbation be

    U = p^6 xi^3 u + O(p^12 xi^3),     u = u(xi, N, zeta, w) smooth,

with `u` and its first partials in `(xi, N, zeta)` bounded on the fixed tube by constants free of
`p` and of the band width `d` (hypothesis U-A, proved for this chart in the consumer's section 4 /
Lemma B). Then the chart change, to leading order the outer bracket with `U`, is

    Delta xi    = O(p^7 xi^5),    Delta N = O(p^7 xi^4),    Delta zeta = O(p^7 xi^4),
    Delta w     = O(p^6 xi^3).                                                          (CHG-p)

The three outer `p`-powers are all `7`; the `xi`-powers are `5, 4, 4`; the inner change keeps
`p^6 xi^3`. This is note 185 section 2's sentence.

**On the task text's ordering.** The computed task text lists the three `p`-powers as
`Delta xi = O(p^7 xi^4)`, `Delta N = O(p^7 xi^4)`, "the third component `O(p^7 xi^5)`". That order
does not match the source. Note 185 pairs them `N, zeta, xi` with `p^7 xi^4, p^7 xi^4, p^7 xi^5`,
so the `xi`-change carries `p^7 xi^5`, and the consumer's own `the_chart_change_xi_powers` proves
`b_xi = -p xi^5 N hz` (hence `p^7 xi^5` with its `p^6` coefficient) and its section 4g states
`Delta xi = O(xi^5)`. The pairing recorded here is the source's; the multiset of `p`-powers is the
same `{p^7, p^7, p^7}` either way, and every outer row carries `p^7`.

## 1. The exterior chart and its Poisson tensor

The Jacobi change `(y_1, y_2, y_3) -> (q, Y)` is linear and preserves the canonical two-form, so
`(q, u)` (inner) and `(Y, Pi)` (outer, `Pi = rho V`) are independent canonical pairs with zero
cross bracket (the consumer's section 4a, JAC). With `{Y_i, Pi_j} = delta_ij`, `R = 1/(p^2 xi)` and
`N = Y/R`,

    d_Y xi = -p^2 xi^2 N,     d_Y N_k = p^2 xi (delta_kj - N_k N_j),

hence `{xi, Pi_j} = -p^2 xi^2 N_j` and `{N_k, Pi_j} = p^2 xi (delta_kj - N_k N_j)`. In the scaled
velocity `zeta = Pi/(rho p)` the fixed mass factor `1/rho` is absorbed and the degrees are
unchanged:

    {xi, zeta_j} = -p xi^2 N_j,     {N_k, zeta_j} = p xi (delta_kj - N_k N_j).               (1)

The `xi` row carries one extra `p` and one extra `xi`; that asymmetry is the mechanism. Program
`the_exterior_tensor_rows_have_p_degrees_one_and_two`.

## 2. The perturbation and its weight

By U-A the perturbation is `U = p^6 xi^3 u + O(p^12 xi^3)`, with `u` and its first partials bounded
on the fixed tube. The `p^6` is the quadrupole weight `R^(-3) = (p^2 xi)^3` of the dipole-free tidal
potential; it is proved in the consumer's Lemma B from the potential's multipole series, and is
not re-read here. The `O(p^12 xi^3)` part is one power of `p^6` higher and cannot affect a `p^7`
statement.

Two partials of `U` enter:

    d_{zeta_j} U = p^6 xi^3 u_{zeta_j},     d_xi U = p^6 xi^2 (3u + xi u_xi),
    d_{N_j} U   = p^6 xi^3 u_{N_j},          d_w U   = p^6 xi^3 u_w.                        (2)

Each is `p^6` times the stated `xi`-power. Program
`the_inner_row_of_the_chart_change_is_p_six_xi_cubed` for the last.

## 3. The explicit expansion (the core)

For a coordinate `a` the chart-change bracket is `{a, U}`. The inner and outer factors are
independent, so an outer coordinate sees only the `zeta` sum. Using (1) and (2):

* **`xi` row.** `{xi, U} = sum_j {xi, zeta_j} d_{zeta_j} U = sum_j (-p xi^2 N_j)(p^6 xi^3
  u_{zeta_j})`, i.e.

      {xi, U} = -p^7 xi^5 (N . u_zeta).                                                     (3)

  `p`-degree `1 + 6 = 7`, `xi`-degree `2 + 3 = 5`. Program
  `the_xi_row_of_the_chart_change_is_p_seven_xi_fifth`.

* **`N` row.** `{N_k, U} = sum_j {N_k, zeta_j} d_{zeta_j} U = sum_j p xi (delta_kj - N_k N_j)
  (p^6 xi^3 u_{zeta_j})`, i.e.

      {N_k, U} = p^7 xi^4 ((delta - N N) u_zeta)_k.                                         (4)

  `p`-degree `1 + 6 = 7`, `xi`-degree `1 + 3 = 4`. Program
  `the_N_row_of_the_chart_change_is_p_seven_xi_fourth`.

* **`zeta` row.** `{zeta_i, U} = sum_j {zeta_i, zeta_j} d_{zeta_j} U + {zeta_i, xi} d_xi U +
  sum_j {zeta_i, N_j} d_{N_j} U`. The first sum vanishes (the `zeta` block is isotropic). With
  `{zeta_i, xi} = -{xi, zeta_i} = p xi^2 N_i` and `{zeta_i, N_j} = -{N_j, zeta_i} =
  -p xi (delta_ij - N_i N_j)`,

      {zeta_i, U} = p^7 xi^4 [ N_i (3u + xi u_xi) - ((delta - N N) u_N)_i ].                   (5)

  Both terms are `p^7 xi^4`: the first is `p xi^2` from the tensor times `p^6 xi^2` from
  `d_xi(xi^3 u)`; the second is `p xi` times `p^6 xi^3`. The two sources of the `xi^4` may not be
  conflated; dropping either loses a power. Program
  `the_zeta_row_of_the_chart_change_is_p_seven_xi_fourth`.

* **inner row.** `{w, U}` uses only the inner bracket, `O(1)`, and `d_w U = p^6 xi^3 u_w`, so
  `{w, U} = p^6 xi^3 (bounded)`.

So the outer bracket carries `p^7` in all three rows, with `xi`-powers `5, 4, 4`, and the inner
row `p^6 xi^3`. Program
`the_three_chart_change_rows_have_p_seven_and_xi_powers_five_four_four`.

## 4. From the bracket to the chart change

The chart `Phi` is the composition of the averaging maps of note 52 sections 2 and 3,
`Phi = Phi_m o ... o Phi_1`, each `Phi_j = exp(X_{chi_j})` the time-one flow of an averaging
generator `chi_j = S(D_j - A D_j)`. This is a **definition** of the object whose size is measured,
and it is the consumer's `STEP`; the proof below uses only the recursion and the chart's tensor,
not the normal-form property.

**(a) One generator.** For a flow `Phi_v` of `G` and any coordinate `a`, the fundamental theorem
along the flow gives

    Delta a = a o Phi_1 - a = int_0^1 {a, G}(Phi_s) ds.                                       (6)

So `|Delta a| <= sup |{a, G}|`. The averaging that builds `chi` is `p`-neutral: `A` averages over
the inner circle, which fixes `(xi, N, zeta)` exactly (the consumer's section 4d), so for an outer
`a`, `{a, A D}` is the average of `{a, D}` and has the same componentwise degree; `S` integrates in
the inner variable and adds no `p`. Hence `{a, chi_1}` has the degree of `{a, D_1}`, and by (3)-(5)
the first generator moves the outer rows by `p^7 xi^5`, `p^7 xi^4`, `p^7 xi^4`.

**(b) The higher generators.** The recursion's leading term is `(P^{(j)} - 1)(rho B) =
int {rho B, chi_j}`, and `rho B` has `p`-degree `2` with Hamiltonian field of `p`-degree `3` (in
(1), `{xi, rho B} = -p^3 xi^2 (N . zeta)` and likewise). Applying it to `chi_j` raises the
`p`-degree by exactly `3`. Starting from `D_1` of degree `6`, the `j`-th generator has degree
`6 + 3(j-1)`, so the `j`-th field has degree `7 + 3(j-1)`. The other recursion terms are squares
of generators and start at degree `12`, so they never lead. Program
`the_per_step_field_gains_three_p_powers`.

**(c) The sum.** The chart change telescopes over the composition,

    Delta a = sum_j [a o Phi_m o ... o Phi_j - a o Phi_m o ... o Phi_{j+1}]
            = sum_j int_0^1 ({a, chi_j} o Phi^j_s) o (Phi_m o ... o Phi_{j+1}) ds,

so its `p`-degree is the largest of the per-step degrees, and the sum over `j` is dominated by the
first plus a geometric tail:

    sum_{j>=1} p^{7+3(j-1)} = p^7 / (1 - p^3) <= 2 p^7   for p^3 <= 1/2.                      (7)

Thus no higher generator raises the order set by the leading bracket, and the chart change is
`Delta xi = O(p^7 xi^5)`, `Delta N = O(p^7 xi^4)`, `Delta zeta = O(p^7 xi^4)`, `Delta w = O(p^6
xi^3)`. Program `the_geometric_tail_is_at_most_twice_the_leading_row`. This is (CHG-p). The inverse
change is the same composition with every generator negated, so it obeys the same bounds; this is
the source's "with the same estimates for the forward change".

## 5. What is strict, and the exact blocker

**Strictly algebraic here.** The tensor (1), the partials (2), and the three expansions (3)-(5) are
a finite chain rule; the degrees `p^7 xi^5`, `p^7 xi^4`, `p^7 xi^4`, `p^6 xi^3` are read off
exactly, and the program checks the monomial arithmetic. The per-step `p`-degree gain `+3` (b) and
the geometric tail (7) are likewise scalar algebra.

**The blocker.** Turning the bracket into the finite chart change uses two standard analytic
facts, neither expressible in chemlean without a new proof rule:

* **A-flow.** The flow `Phi_s` of the chart's analytic Hamiltonian field exists for `|s| <= 1`,
  stays in the fixed tube, and the displacement identity (6) holds. Picard-Lindelof plus the
  fundamental theorem along the flow. chemlean's `gronwall`/`reaches`/`arrival` bonds formalize the
  *estimate* content of this kind of statement, but the leaf does not encode it.
* **A-Cauchy.** If the constants in (b) and (7) must be free of the band width `d`, the sup norms
  of the higher generators' fields need one derivative bound on a holomorphic coefficient on the
  fixed tube (Cauchy's estimate). This is exactly the single input the sibling
  [h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md) isolates as the
  obstruction to strict closure of J-xi.

Neither is a **read join** of a note: the `p`-orders no longer rest on note 185's sentence but on
the expansion above. What remains is the same standard analysis the consumer already carries as
`TEXTBOOK` for its Gronwall. No new proof rule is needed for the `p`-orders themselves; a rule for
a holomorphic derivative bound (A-Cauchy) would be needed to make the `d`-free constants strict,
and that rule belongs in chemlean with its part in `certificates.py`, its tests and an ADR, as a
pull request — it is **not** made here.

Compared with the sibling J-xi, this leaf proves only the orders, not the full `d`-free norm
bounds; that is enough for `CHG-p`, which states the three orders and nothing about `d`.

## 6. Checks run

```
uv run chemlean three_bodies/leaves/h6-shared-join-1-h-chart-p-powers.chem.py
uv run chemlean --sorries three_bodies/leaves/h6-shared-join-1-h-chart-p-powers.chem.py
uv run ruff check three_bodies/leaves/h6-shared-join-1-h-chart-p-powers.chem.py
uv run ruff format --check three_bodies/leaves/h6-shared-join-1-h-chart-p-powers.chem.py
```

`chemlean` -> `not finished (9 theorems; resting 1 on sorry, 8 on assumptions)`; `--sorries`
lists exactly `U-A` (the consumer's proved perturbation weight), `STEP` (note 52 sections 2-3,
the consumer's existing read) and `FLOW` (standard ODE, A-flow) — no dynamical sorry, no false
theorem. `ruff check` and `ruff format --check` pass. Python is byte-compiled. The program proves
no dynamics. No other file was edited. No float run.
