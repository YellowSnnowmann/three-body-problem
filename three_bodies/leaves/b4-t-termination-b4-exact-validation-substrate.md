# b4-t-termination-b4-exact-validation-substrate: the exact validation substrate, assembled

Serves group t-termination: T1, T2, T3 and c4, and the residual IDs below.
Kind: textbook substrate, with the mechanical core machine-checked.
Program: [b4-t-termination-b4-exact-validation-substrate.chem.py](b4-t-termination-b4-exact-validation-substrate.chem.py).

## Status

**proved-conditional.** The mechanical substrate behind a computable flow approximation is assembled
into one wholly checkable certificate language. Everything that is exact rational arithmetic or a
polynomial identity is machine-checked in the program (30 theorems; 12 rest on `sorry`, 12 on
`given`-assumptions; `--sorries` lists the 11 named textbook/hand steps below). The remaining steps
are textbook analysis, each named as a `sorry` with its hand proof or its textbook name here.

This leaf does **not** close any node and does **not** decide T3. It removes the shared mechanical
`sorry`s behind flow computation, P1 and T2/S2, and makes the certificate language total and
checkable. The last three lemmas of the positive route (intrinsic invariant orbit hulls; the exact
arithmetic covering of the robust, boundary, parabolic and oscillatory rational inputs) are
**research-level and are not touched here**; they live in their own leaves. Nothing here is reported
as a reduction that already implies T3.

What is *proved* (machine-checked, no `sorry`, only `given`-assumptions):

* A. Exact outward-rounded rational interval arithmetic is sound, case by case.
* B. The corrected guarded width recursion, carrying its extra interval-width term `K rho`, as an
  induction over all steps.
* C. The DIM = 3 lifted-field correspondence: the pair-constraint Darboux identity and energy
  conservation, polynomial identities in all masses and `G`.
* D. The start-box square-root bracket, exact rational arithmetic (spot checks over a hand proof).
* E. The radical zero test (squarefree-part merge), exact integer arithmetic (spot checks).
* F. One interval-Newton bracketing step, exact rational arithmetic.

What is *conditional* (named `sorry`s, hand proof or textbook name here): E1 to E6, E7 (the general
recursion), E8 (assembly), E9 to E12 below.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J1.** The natural interval extension of a polynomial is the min/max of its corner forms (the
  four checked sign cases plus this bookkeeping give soundness for arbitrary sign boxes). Standard
  interval analysis.
* **J2.** For a box `X` with midpoint `m` and widths `w_j`, row `i` of the mean value form has width
  `sum_j mag(J_ij) w_j`. Interval arithmetic, by reading.
* **J3.** S0 (Picard box) and S1 (integral Taylor remainder); and the guard step: a box containing
  `phi_{kh}(B0)` lies within `r/2` of `Gamma`. Textbook calculus, section 4.
* **J4.** The order of the width-recursion argument: keeps at step `k`, then the step at `k`, then
  the keeps at `k+1`. The two guard theorems check the arithmetic; the order is by reading.
* **J5.** The Newtonian orbit lifted by `s_ij = 1/r_ij` solves the lifted field. One derivative
  `d/dt (1/r) = -(q.v)/r^3`. The program shows the two identities the lift needs.
* **J6.** `g' = kappa(t) g`, `kappa` continuous, `g(0) = 0`, gives `g = 0` (linear uniqueness). The
  step behind the pair-constraint identity of part C.
* **J7.** `sqrt_inverse_bracket`, `squarefree_part` and `merge_sign` implement, for every input, the
  algorithms of the markdown; the program runs them on cases only.
* **J8.** What a start, a hit and the data are is read from `general_theorem.chem.py` and the t3
  leaves. Only "the lifted orbit exists on `[0, t]`" is used.

Sources and read status.

| Source | Status |
| --- | --- |
| chemlean `docs/specs/language.md`, `every-case.md` | **read** in full this session. Used for the proof words. |
| `r2-g9-t3-flow-computable.md` | **read**. Its Lemma 0, 1, 3 and Theorems S, S', A are the shape of E8; re-derived here with the corrected width recursion. |
| `r2-g10-textbook-validated-enclosure-width.md`, `.chem.py` | **read**. The refutation of the literal `exp(LT)` inequality and the corrected recursion of section 4 are the basis of E7/B. |
| `t2-finite-checkability-of-witnesses.md` (head), `a1`-`a7` (heads), `p1-certified-prefix.md` (head), `s2-transversal-exit-section.md` (head) | **read** in part. Used for the interface and the residual map. |
| Moore, *Interval Analysis*; Lohner 1987; Makino-Berz; Tucker 2011; Neumaier 1990 | **named, not read**. Nothing rests on their wording. The facts used are J1 to J6, textbook calculus. |
| Bochnak-Coste-Roy; Basu-Pollack-Roy; Tarski 1951; Collins 1975 | **named, not read**. The theorem of E11 is quoted by name only. |
| Besicovitch 1940 | **named, not read**; the a1 proof it stands for is read in `a1-sqrt-independence.md`. |

Nothing here rests on a source that was only quoted. No float run is used as proof.

## 1. The statement

Fix DIM in {1, 2, 3}. Let masses `m_i > 0` and gravity `G > 0` be rational. Positions `x_i` in
`Q^DIM`, velocities `v_i` in `Q^DIM`, `q_ij = x_i - x_j`, `r_ij = |q_ij|`, `rho_ij = r_ij^2`.
The **lifted state** is `y = (x, v, s)` with one `s_ij` per pair, in `R^n`,
`n = 2 DIM 3 + 3`. The **lifted field** `P` is

```
x_i' = v_i,   v_i' = G sum_{j != i} m_j s_ij^3 (x_j - x_i),   s_ij' = -s_ij^3 (q_ij . v_ij).
```

**SUB (Exact validation substrate).** The following hold.

1. **S1.** `P` is a polynomial field with rational coefficients, of degree at most 5.
2. **S2.** If `s_ij(0) = 1/r_ij(0)`, the lifted orbit solves Newton's equations and keeps
   `s_ij = 1/r_ij` on its existence interval (Lemma C).
3. **S3.** The outward-rounded rational interval operations `add`, `mul`, `scale`, `round_out` are
   sound (Lemma A).
4. **S4.** A validated Taylor step: if `Y` contains `y(t_i)` and `Yhat` contains `y([t_i, t_i+h])`,
   then the enclosure built from the Taylor recurrence and a remainder in the hull of `a_{N+1}(Yhat)`
   contains `y(t_{i+1})` (E1 to E4).
5. **S5.** If the lifted orbit exists on `[0, T]`, then for every `eps > 0` some validated chain
   over `[0, T]` is accepted and its last box has width below `eps` (E7 with Lemma B).
6. **S6.** Hence the universal search over rational chains halts on every start whose lifted orbit
   exists on `[0, t]`, and returns a rational within `2^-n` of `size(x, t)` (E8).
7. **S7.** The start-box square-root bracket is exact: for rational `rho > 0` and bits `k` there are
   rationals `a, b` with `a >= 0`, `a^2 rho <= 1 <= b^2 rho`, `b - a = 2^-k` (Lemma D).
8. **S8.** The sign and zero tests for a `Q`-combination of square roots of positive rationals are
   exact and terminating (E9, E10).
9. **S9.** Membership in a semialgebraic family over `Q` is decidable, by effective
   Tarski-Seidenberg with a primitive-element sign sub-algorithm (E11).

**Conclusion.** A computable flow approximation exists wherever the lifted orbit exists, and
finite-horizon certificates over rational data are total and checked in finitely many exact rational
operations (E8 and section 5).

**What SUB does not say.** Nothing about coverage of the rational starts `X` (that is T3), nothing
about the kind `B`, `P`, `O` of a start, nothing about termination of a kind-decision, and nothing
about H. In particular it is **not** claimed that an exact future crossing of a transversal section
is an algebraic number: the crossing time is the limit of an interval-Newton iteration, and no
algebraicity is asserted (E12). The hysteresis jump intervals, the grazing case and the
non-integral boundary cases are kept explicit in E12 and section 6.

## 2. Lemma A. Exact outward-rounded rational interval arithmetic

An interval is a pair of `Fraction`s `(lo, hi)` with `lo <= hi`. `add`, `mul`, `scale`, `hull`,
`round_out` are as in the program. Soundness is the claim: if `alpha in A` and `beta in B` then
`alpha op beta in A op B`, and `round_out` preserves containment by widening.

Proof.

* **Addition.** `a in [A0,A1]`, `b in [B0,B1]` give `A0 + B0 <= a + b <= A1 + B1`. Machine-checked
  (`interval_addition_is_sound`); two products of given facts.
* **Multiplication.** Split by sign. The four cases `(>= 0, >= 0)`, `(<= 0, <= 0)`, `(>= 0, <= 0)`,
  `(<= 0, >= 0)` are each two products of given facts; machine-checked
  (`mul_case_nonneg_nonneg`, `mul_case_nonpos_nonpos`, `mul_case_nonneg_nonpos`,
  `mul_case_nonpos_nonneg`). A general box is covered by these four cases (J1: the natural extension
  takes the least lower corner and the greatest upper corner; the bookkeeping is by reading).
* **Absolute-value bound.** `|x| <= r` from `-r <= x <= r`, `r >= 0`, and
  `|x y| <= A0 B0` from `|x| <= A0`, `|y| <= B0`: machine-checked
  (`absolute_value_is_bounded_by_r`, `product_of_bounded_absolute_values`). These are what the width
  estimates read off a box.
* **Rounding.** `round_out([lo,hi], k) = [floor(lo q)/q, -floor(-hi q)/q]`, `q = 2^k`. It widens
  outward: the left end falls and the right end rises. Machine-checked by exact rational spot checks
  (`outward_rounding_preserves_containment`); the general statement is the two monotonicity facts
  `floor(x) <= x` and `x <= -floor(-x)` for every rational `x`.

This is the whole mechanical content of S3. No `sorry`.

## 3. Lemma B. The corrected guarded width recursion

**The wrong form.** The literal inequality `w_N <= exp(L T)(delta + N eps + C h^p T)`, with `L` the
Lipschitz constant of `f`, is **false** for the standard mean value form
(`r2-g10-textbook-validated-enclosure-width`, read). The excess is a term of order `width` in the
rate, not an `h^p` remainder, and cannot be absorbed into `C h^p T`.

**The corrected form.** With `A = exp(h L)(1 + D h^(p+1))` (S3 of that leaf),
`kap = K h` (the interval-width coefficient), `b = eps + C h^(p+1)`, the step is
`w_{k+1} <= G_k w_k + b` with `G_k = A + kap w_k`, and the recursion

```
w_k <= Q_k (delta + k b),  Q_k = E^k,  E = A + kap rho  >= 1,   exp(T (L + D h^p + K rho)) >= E^N.
```

The extra term is exactly `kap rho` inside `E`. The discrete core is machine-checked:

* `invariant_stays_in_the_guard`: `w <= Q (w0 + n b)`, `Q <= QN`, `n <= N`, `QN (w0 + N b) <= rho`
  give `w <= rho`.
* `the_guard_gives_the_growth_factor`: `w <= rho` gives `A + kap w <= E` when `A + kap rho <= E`.
* `guarded_width_recursion_up_to_n`: the induction over all `N` steps (`repeats`), with `Q_k = E^k`,
  `R_k = E^(N-k)`, `Q_k R_k = QN`. The `each` is `G in [0, E]`, `sl in [0, G w + b]`.
* `rounding_alone_forces_n_eps`: if every step widens by at least `e` then `w_n >= w0 + n e`, so
  `n eps -> 0` is necessary.

The passage from the real sequence to the `each` of the induction is J4 (order of the argument), and
the derivation of the one-step bound `S2'` is E7 below. The corrected form is the one used
everywhere in this leaf; the refuted `exp(LT)` form is not used.

## 4. Lemma C. The DIM = 3 lifted-field correspondence

**C1 (pair constraint).** For each pair, `g = s^2 |q|^2 - 1` has `g' = -2 s^2 (q . v) g`,
identically in the lifted field, in three directions, for all masses and `G`. Machine-checked
(`the_lift_keeps_the_pair_constraint_in_three_directions`; a polynomial identity, no assumption).

With `s(0) = 1/r(0)`, `g(0) = 0`; `g` solves a linear equation `g' = kappa(t) g`, and J6 gives
`g = 0`. So `s^2 r^2 = 1` for all time on the existence interval; `s(0) > 0` and continuity give
`s > 0`, so `s = 1/r`. Substituting `s = 1/r` in the velocity rates gives Newton (J5).

**C2 (energy).** `E = sum m_i |v_i|^2 / 2 - G sum_{i<j} m_i m_j s_ij` has `E' = 0` identically in
the lifted field, with no use of `s = 1/r`. Machine-checked
(`the_lifted_field_keeps_the_energy_in_three_directions`). With `s_ij < 1/d` (from `r_ij > d`), the
energy bounds the speeds, and E5 (blow-up) turns the bound into existence on `[0, T]` for every `T`.
This is the only use of the promise set `X` (J8).

## 5. The lemmas E1 to E12, and the assembly

Each lemma gives its ID, hypotheses, conclusion, dependencies, and the step it supplies to SUB.

| ID | Statement | Depends on | Supplied by |
| --- | --- | --- | --- |
| E1 | Taylor recurrence `a_{k+1} = [P(a)]_k/(k+1)` gives `y^(k)(0)/k!`. | — | Textbook (Cauchy product). `sorry` `taylor_recurrence_is_the_derivative_of_the_flow`. |
| E2 | `phi_h(x) = Phi_p(x) + h^(p+1) int_0^1 (p+1)(1-s)^p f^[p+1](phi_{sh} x) ds`, in the hull. | — | Textbook. `sorry` `taylor_remainder_lies_in_the_hull`. |
| E3 | If `y0 + [0,h] P(yhat)` lies inside `yhat`, the solution from `y0` exists on `[0,h]` and stays in `yhat`. | — | Textbook (first exit time). `sorry` `picard_box_inclusion_...`. |
| E4 | The natural interval extension of a polynomial contains its range, arbitrary signs. | A, J1 | Textbook. `sorry` `interval_extension_encloses_the_range`. |
| E5 | A bounded polynomial orbit exists for all time. | — | Textbook (blow-up). `sorry` `a_bounded_polynomial_orbit_...`. |
| E6 | `g' = kappa g`, `g(0) = 0` gives `g = 0`. | — | Textbook (Gronwall / integrating factor). `sorry` `a_linear_equation_...`. |
| E7 | `w(S_h(X)) <= (exp(hL)(1 + D h^(p+1)) + K h w(X)) w(X) + C h^(p+1) + eps`. | A, J1, E1, E2, E3 | Hand (section 3). `sorry` `validated_width_recursion_general_form`; discrete core in B. |
| E8 | Computable flow approximation on the lifted orbit; total finite-horizon certificates. | C, B, D, E1-E7 | Assembly below; `computable_flow_approximation_on_the_lifted_orbit`. |
| E9 | `sqrt(q_1)..sqrt(q_n)` independent over `Q` for positive rationals with pairwise non-square ratios. | — | Hand in `a1` (read). `sorry` `sqrt_independence`. |
| E10 | `radical_sign` halts and returns the exact sign. | E9 | Hand in `a2`, `a4` (read). `sorry` `radical_sign_halts_and_is_sound`. |
| E11 | Semialgebraic membership over `Q` is decidable, effective Tarski-Seidenberg with primitive element. | E9, E10 | Textbook, `a6` (read). `sorry` `effective_tarski_seidenberg_primitive_element`. |
| E12 | Interval-Newton isolation of a transversal crossing. | E1-E4, E11 | Textbook; correctness in general is **open** (section 6). `sorry` `interval_newton_isolation_is_correct`. |

**Assembly (E8).** Let the lifted orbit exist on `[0, T]`. Fix `rho = 1` and a compact tube `K`
around `y([0,T])`. With `m` steps of size `h = T/m`, order `N = 1`, and `B` bits: Lemma A gives
sound boxes; C gives the lift and energy; E5 gives existence; E7 with Lemma B gives
`w_i <= exp(2Ct)(2^-B + t D h + m 2^(1-B))` (the corrected form, no `exp(LT)`). Choose `m`, then `B`,
to make the last width below `eps`. So accepted chains of arbitrarily small width exist. The search
enumerates all rational chains in a fixed order; soundness (E1-E4) shows every accepted chain
encloses the true flow, and completeness (this paragraph) shows a small one is reached. Hence the
search halts on every start whose lifted orbit exists on `[0, t]` and returns a rational within
`2^-n` of `size(x, t)` (S6).

**Operation bound.** Each step is a finite number of exact rational operations: the Taylor
coefficients of order `N` need `O(n^2 N)` interval products per component, and a chain of `m` steps
with `B`-bit rounding is `O(m n N)` interval operations plus the `2^B`-bit integer square roots of
the start box (Lemma D). The bound is finite and explicit in `(m, N, B, n)`. It is **not** an
asymptotic bound in `n` or the bit-size of the data: a bound in the height of the start is not shown
(see section 6, r28).

## 6. What is open, and the parent interfaces

**Open here (research-level; not reductions that imply T3).**

1. **E12 in general.** Interval Newton isolates a simple transversal crossing only under a
   non-degeneracy hypothesis. That the three-body flow has one through a given rational start is
   open. Grazing (`g' = 0` at the crossing), a non-integral crossing, and the **hysteresis jump
   intervals** (where the assigned radius `R` jumps by a factor at a label switch, so `R` has no
   derivative there) are not covered. The crossing time is a limit of an interval-Newton iteration;
   it is **not** claimed algebraic.
2. **E11 at the needed generality.** Effective Tarski-Seidenberg is quoted by name (not read). The
   primitive-element sign sub-algorithm is E9/E10. A cost bound on the elimination is not claimed.
3. **Coverage / T3.** SUB gives no certificate for a start of kind `B`, `P` or `O`; that is T3, and
   it is open (`c4`).

**Interfaces to the parents (state exactly; the dependency is left to the parent fleet).**

* **r11 (T2 finite checking).** E1-E4 + E8: a validated Taylor step is checked in finitely many
  exact rational operations and an accepted chain encloses the flow. Matches Theorem 1 of
  `t2-finite-checkability-of-witnesses`.
* **r15 (flow computable).** E8: `size(x, t)` is computable uniformly in `x`, conditional on E1-E7.
* **r17 (T1 sign, Part A).** E9, E10: the energy sign is a `Q`-combination of square roots, and its
  sign is decided exactly. Part B of the sign test (equality with `v*`) is **not** covered here.
* **r28 (flow runtime).** E8 gives a finite explicit operation bound in `(m, N, B, n)`; an
  asymptotic bound in the height of the start is **not** shown.
* **r57 (P1 certified prefix).** E8 gives a certified finite prefix of the orbit; soundness only.
  Completeness of the `HIT` search is **not** claimed (as in `p1-certified-prefix`).
* **r62 (T2/S2 validation).** E1-E4.
* **r63 (a1-a6 substrate).** E9, E10, E11 and Lemma A (the zero test used by `a1`-`a4`); the
  machine-checked start-box and interval-arithmetic facts.
* **r64 (r2-g10 stack).** E7 and Lemma B: the corrected width recursion with the extra `K rho` term,
  replacing the refuted `exp(LT)` inequality.

**H interface.** Nothing in SUB depends on subtree H. If a later lemma needs the H barrier (an
invariant circle giving a diameter bound), the interface is: `H` supplies a uniform positive margin
on all turns; SUB then supplies the finite certificate once the orbit exists. That dependency is left
to the separate H fleet and is not used here.

## 7. Checks run

```
uv run chemlean three_bodies/leaves/b4-t-termination-b4-exact-validation-substrate.chem.py
  -> not finished (30 theorems; resting 12 on sorry, 12 on assumptions)
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-b4-exact-validation-substrate.chem.py
  -> lists E1 (taylor_recurrence), E2 (taylor_remainder), E3 (picard), E4 (interval_extension),
     E5 (blow_up), E6 (linear_uniqueness), E7 (validated_width_recursion_general),
     E12 (interval_newton), E9 (sqrt_independence), E10 (radical_sign),
     E11 (effective_tarski_seidenberg). E8 waits on E1-E7.
uv run ruff check <program>          -> All checks passed!
uv run ruff format --check <program> -> 1 file already formatted
```

Full checks (ruff on the whole tree, pytest, `--sorries` on `general_theorem.chem.py`) belong to the
final judge and were not run here. No file outside this leaf was edited; no commit was made.
