# h4-k4-cnew-map-covariance-sign

Leaf of k4-cnew (subtree H, node H4). Serves the section-only Poincare normalisation
route. Program: [h4-k4-cnew-map-covariance-sign.chem.py](h4-k4-cnew-map-covariance-sign.chem.py).
`uv run chemlean` on it says "not finished (18 theorems; resting 4 on sorry, 6 on assumptions)".
`--sorries` lists exactly S-sec, S-nat, S-rows, S-phys. The assumptions are the `given` lines
of the symbolic identities.

## Verdict

**proved-conditional.** Three groups of claims, with precisely stated status.

1. **Proved here, completely.** The potential is label-covariant; the all-`n` Legendre parity
   and the term-by-term invariance of `c_n U_n`; the row function `T` is invariant under
   `(u1, u2, w) -> (-u1, -u2, -w)`; `Lambda` is even in `w` and `Lambda >= 25/128`; the strict
   monotone threshold algebra with `|A|^2` and not `|A|`; the endpoint telescoping identity.
   All are program-checked and the hand arguments are complete (sections 3, 4, 5, 6).
2. **Proved conditional on S-sec.** Label-naturality of `Chi_P` and `C_P` (section 3). The
   implication is a short complete argument; S-sec supplies the object it is about.
3. **Named open steps.** S-sec (the section normalisation exists to all orders with `C^k` bounds
   and no small divisor), S-rows (the map remainder `(R)`), S-phys (the physical-`v` sign
   counterexample and the telescoping in `v_old`).

No claim is weakened or widened. The statement of the task is met where the tree allows and
reduced to named sorries elsewhere.

**Relation to the existing leaves.** This leaf does not replace
[r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md),
[r3-k4-cnew-cov-p4-table](r3-k4-cnew-cov-p4-table.md),
[r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md) or
[r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md). It re-derives their covariance and sign
content at the object where the dynamics is computed (the section map), which is what the
strategy asks, and it names one genuinely new obligation (S-sec). It changes no other file.

## Sources, and what was read

- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 5. **Read.** The normal form (1), the
  frame `(f, g, i)`, `N = x f + y g`, `A = X f + Y1 g`, `phi = arg(X + i Y1)`, `v = (C - sigma p)/p^2`,
  the rows (2), the graph value `Lambda = (15 - 35 nu + w^2)/32`, and (5).
- [r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md), sections 2 to 5. **Read.** The swap
  `S(q,u,Y,V) = (-q,-u,Y,V)`, its symplectic and involution properties, `J o S = J`, `E o S = -E`,
  `phi_t o S = S o phi_t` (same period, same mean anomaly), the potential identity, the Poisson
  involution `Sigma`, the frame term, rows 3 and 4 covariance.
- [r3-k4-cnew-cov-p4-table](r3-k4-cnew-cov-p4-table.md), sections 1 to 6. **Read.** `c_n = nu(beta^(n-1)
  + (-1)^n alpha^(n-1))`, `U_n(-b) = (-1)^n U_n(b)`, the term `(n,j)` invariance, and the warning
  that the downstream map to `m2, m3, m4, T, Lambda` is not automatic (its J3).
- [r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md), sections 1 to 4. **Read.**
  Part A (the threshold, with `|A|^2`), Part B (the `v_old` contrast), and the telescoping.
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md), sections 5 to 7. **Read.** `C_old - C_new`
  at sections, the `(v_old - v_new) = O(p^5)` size, and that `C_old` is not per-circuit monotone.
- [r3-k4-cnew-rows](r3-k4-cnew-rows.md), sections 1, 3, 7. **Read.** The domain `B(d, V)`, that row 4
  is not uniform in `v`, and the constant `M_r` of `(R)`.
- Legendre parity `P_n(-t) = (-1)^n P_n(t)`. Textbook. **Quoted**; the program checks it through
  Bonnet's recurrence for `n <= 10`.
- Jordan's inequality `sin x >= 2x/pi` on `[0, pi/2]`. Textbook. **Proved by hand** in section 6
  (concavity of `sin`).
- The cohomological equation of a circle action and the Poincare normal form of a map. Textbook.
  **From memory.** The content used is only the two operator facts of section 2, both proved there.
- No outside paper. No float run.

## Joins made by reading (no program checks them)

- **J-swap.** `S` is a symplectic involution fixing `J, h` and the outer variables, sending the
  Kepler eccentricity vector `b` to `-b`, with `phi_t o S = S o phi_t` (same period and mean
  anomaly). From r3-k4-cnew-hamilton-rows sections 2 and 4, itself resting on its N1, N2, N3.
- **J-pot.** `Psi^(beta,alpha)(q, Y) = Psi^(alpha,beta)(-q, Y)` for the Newton potential of the third
  body at the offsets `(+beta q, -alpha q)`. An identity of positions (r3-k4-cnew-cov-p4-table
  section 1). The program checks its `c_n` consequence.
- **J-tensor.** For the `u`-dependent part of `Phi_2`, `<q q^T> = (1-e^2)(I - s s^T)/2 + 5 b b^T/2`.
  Textbook (cov-rows34 J3). Needed only for the value of `T` off the graph, not for covariance or
  the sign.
- **J-rows.** S-rows below, `(R)`: rows 1 to 4 of note 183 (2) in the coordinates of (1), at the
  sections of the true flow, with the domain `B(d, V)`.
- **J-ledger.** R1 of the source ledger, quoted by r3-k4-cnew-section-shift sections 5 to 7:
  `D0 v_old = D0 v_P + p^2 J + O(p^3)`, `J = +-(nu K/(2 pi gamma))(1+X)^3 [cos 2 lam_1 - cos 2 lam_0]`.
  This is S-phys.

## 0. The statement

On the section `Sigma` (fixed energy, fixed `|L|`, the rotation quotient, `theta = 0 mod 2 pi`)
of the true three-body flow, let `P : Sigma -> Sigma` be the exact first-return map. Let
`C_P : Sigma -> R` be the section barrier (the graph value of the normal form of `P`, section 2),
and `v_P = (C_P - sigma p)/p^2`. The lemma asserts:

1. the section, the normalising map `U_s`, `Chi_P` and `C_P` are **label-natural**: the change of
   labels `alpha <-> beta` acts on `Sigma` and carries the structure of one labelling to the other;
2. the Hamiltonian is **covariant**: `H^(beta,alpha) o S = H^(alpha,beta)`;
3. **all-`n` Legendre parity** and term-by-term invariance of `c_n U_n`;
4. **covariance of the return time and every row remainder**;
5. **invariance of `T` and `Lambda`**;
6. from the map remainder, `|D0 v_P - p^2 Lambda X Y1| <= M_r p^3` on `|v_P| <= V`, and the same
   strict-monotone threshold, stated with `|A|^2`;
7. from the section ripple, the physical-`v` sign counterexample and endpoint telescoping, with
   **no per-circuit meaning** assigned to `v_old`.

Items 2 to 5 and the algebra of 6 are proved here. Item 1 is proved conditional on S-sec. Item 6's
size statement is S-rows and item 7 is S-phys.

## 1. The section and the map

`Sigma` is the fixed-energy, fixed-`|L|`, `theta = 0` section of the flow of `H`. The map `P` is
exact: solve the flow until the next return to `theta = 0 mod 2 pi`. On `Sigma` the fast angle is
the **inner mean anomaly** `M in S^1`; the inner Kepler flow is the circle action `rho_s`,
`(rho_s z)(M) = z(M + s)` in that angle, `s in S^1 = R/Z`, generated by the Kepler vector field
`D_M = d/dM` (frequency `1` after rescaling `M` by its own rate `n`). The section normalisation
writes `P = U_s o P_0 o U_s^{-1}`, `P_0` the normal form, `U_s` a near-identity symplectic map
built order by order.

## 2. The cohomological equation of the circle action (S-sec)

**The operator.** On the space `C^k_0(S^1)` of `C^k` functions on `S^1` with zero mean
`<rho> = int_{S^1} rho dM`, let `(D_M chi)(M) = chi'(M)`.

**Lemma (solvability, unit bound).** For every `rho in C^k_0(S^1)` there is a unique
`chi in C^k_0(S^1)` with `D_M chi = rho`, and `||chi||_{C^k} <= C_k ||rho||_{C^k}` with `C_k`
depending only on `k`.

*Proof.* Put `F(M) = int_0^M rho` and `chi(M) = F(M) - <F>`. Then `chi' = rho`, so `D_M chi = rho`,
and `<chi> = <F> - <F> = 0`. Uniqueness: if `D_M chi_1 = D_M chi_2 = rho`, then `(chi_1 - chi_2)' = 0`
and `chi_1 - chi_2` is constant on the connected circle; if both have zero mean the constant is `0`.
For the bound, `F` is the antiderivative of the `C^{k-1}` function `rho` on `[0, 1]`, so `chi in C^k`
with `chi^{(j)} = rho^{(j-1)}` for `1 <= j <= k` and `|chi| <= |F| + |<F>| <= 2 ||rho||_{C^0}`.
Hence `||chi||_{C^k} <= C_k ||rho||_{C^k}` with `C_k = 2`. **No factor `1/k` or `1/omega` enters:**
the Fourier multiplier of `D_M` on the mode `e^{2 pi i k M}` is `2 pi i k`, of modulus `>= 2 pi` for
`k != 0`. This is the **absence of small divisors**: the return-map operator `P_0 - id` has
multiplier `e^{i k omega} - 1`, small when `k omega` is near `0 mod 2 pi`; the circle-action
operator `D_M` does not. QED.

**The map normalisation.** The normal form of the exact section map is obtained by composing
time-`1` maps of vector fields `X_{G^(j)}` whose generators are the zero-mean primitives of the
oscillating parts of the energy at each order, exactly as in note 183 (1) but read on `Sigma` and
with `D_M` (the circle-action generator) in place of the return rotation. Each order is a
cohomological equation `D_M chi = rho - <rho>`, solvable with the unit bound above. Finitely many
orders (`j = 1..m`) give `U_s` up to weight `n - 1`, with a `C^k` remainder of weight `n`.

**S-sec.** That this normalisation exists to all orders with `C^k` bounds uniform on the shrunk
domains, and that the finitely many maps compose to the stated normal form, is not proved here: it
is the named step S-sec. What is proved here is the operator fact above, which is the reason the
strategy has no small divisor. The map-level assembly (that composing the time-`1` maps of the
generators gives a symplectic map conjugate to `P`) is standard Poincare normal form; **from
memory**.

## 3. Label-naturality of Chi_P and C_P (conditional on S-sec)

`S` fixes the mean anomaly `M` at each time (J-swap: `phi_t o S = S o phi_t`, same mean anomaly),
hence fixes the circle action and `D_M`. Suppose a remainder `rho` at some order is label-natural:
`rho o S = rho`. Then, with `chi = int_0^M (rho - <rho>) - <int_0^. (rho - <rho>)>`,

    D_M (chi o S) = (D_M chi) o S = (rho - <rho>) o S = rho - <rho> = D_M chi,

because `<rho> o S = <rho>` (`S` fixes `M`, so it preserves the mean over `S^1`). So `chi o S - chi`
has zero `D_M`-derivative, hence is a constant; since both `chi o S` and `chi` are zero-mean, the
constant is `0`. Thus `chi o S = chi`: **the zero-mean solution is label-natural.**

By induction over the finitely many orders, `U_s` is `S`-equivariant, and the normal form `P_0`
is label-natural (it is built from label-natural generators). The barrier `C_P` is a function of
the normal-form jet on `Sigma`, which `S` fixes (it fixes `theta`, `|L|`, the energy, `X`, `Y1`,
`x`, `y`, `phi`, `v`). Hence `Chi_P` and `C_P` are label-natural.

**Remark (C_P vs C\*).** The barrier of the flow normal form is `C* = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`
in the coordinates of (1). The normal form of a map is unique modulo the centraliser, so `C_P`
and `C*` agree a posteriori. The H3/H4 proof of this route does **not** use that identification:
it runs entirely on `Sigma`. S-nat is this section, conditional on S-sec.

## 4. Hamiltonian covariance, Legendre parity, return time, rows (proved)

**(a) Potential.** `Psi^(alpha,beta)(q, Y) = gamma(alpha/|Y - beta q| + beta/|Y + alpha q|)`.
Swap the masses and `q -> -q`:

    Psi^(beta,alpha)(q, Y) = gamma(beta/|Y - alpha q| + alpha/|Y + beta q|)
                           = Psi^(alpha,beta)(-q, Y).

So `Psi^(beta,alpha) = Psi^(alpha,beta) o S`. Term by term, `c_n(beta, alpha) = (-1)^n c_n(alpha, beta)`
(program), matching `P_n(-t) = (-1)^n P_n(t)`. **Exact, no series.** Everything else in `H` (Kepler
inner, `rho` times Kepler outer) is label-free, so `H^(beta,alpha) o S = H^(alpha,beta)`.

**(b) Legendre parity, all `n`.** `G_n(q, N) = |q|^n P_n(qhat.N)`; `q(M; -b) = -q(M; b)` for every
`M`; so `G_n(-q, N) = (-1)^n G_n(q, N)`, and averaging over `M`, `U_n(-b) = (-1)^n U_n(b)`. With (a),
`c_n U_n` is invariant term by term: the swap multiplies `c_n` by `(-1)^n` and flips `b`, which
multiplies `U_n` by `(-1)^n`. The program checks the recurrence `G_n(-T, r^2) = (-1)^n G_n(T, r^2)`
and `U_n(-b) = (-1)^n U_n(b)` by the independent Kepler average, `n = 2..10`. The all-`n` proof is
the argument just given (its only input is Legendre parity, quoted).

**(c) Symplectic involution and frame.** `S` has canonical brackets and `S o S = id`; `J o S = J`,
`h o S = h`, `E o S = -E`; it fixes `s, k, m, c, f, g, i, x, y, X, Y1, phi, C, v, rho, H`, sends
`b -> -b` hence `(u1, u2) -> (-u1, -u2)`, and flips `w` (J-swap). From these, `S` is symplectic
and `S_* X_{H^(alpha,beta)} = X_{H^(beta,alpha)}`, so the flows satisfy
`phi_t^(beta,alpha) o S = S o phi_t^(alpha,beta)`.

**(d) Return time.** `S` fixes `theta` and the section `theta = 0`, and the conjugacy of (c) gives
the same return times. So the first-return map to the section, and the return time, are label-free.

**(e) Rows.** Every row of (2) is the value of a label-free function at a section of the orbit.
Write a row as `D0 C_P = p^4 [T(u; w) + R(u; w; p)]` in the labelling `(alpha, beta)`, and
`D0 C_P = p^4 [T(-u; -w) + R(-u; -w; p)]` in `(beta, alpha)`. The left sides are the same number
(the conjugacy of (c)). Subtract, divide by `p^4`, let `p -> 0` at fixed `(u, X, Y1, w)`:
`T(-u1, -u2, X, Y1; -w) = T(u1, u2, X, Y1; w)`, and the remainder `R` is covariant too. This holds
for the full `T` and `R`, with no term list, and applies to rows 1 to 4. The frame term is
`Sigma`-invariant and adds nothing (hamilton-rows section 4).

**(f) T and Lambda.** With `T(u, X, Y1) = 5 nu X Y1/16 - w u2 X/4 + 15(1 - 3 nu) X Y1/32`, the
polynomial identity `T(-u1, -u2, X, Y1; -w) = T(u1, u2, X, Y1; w)` is the program's
`the_row_function_T_is_invariant_under_the_swap`. On the graph `u1 = 0, u2 = -w Y1/8` it is
`T = Lambda X Y1`, `Lambda = (15 - 35 nu + w^2)/32 = (265 - 660 nu)/512`, even in `w` and
`>= 25/128` for `0 < nu <= 1/4` (program). So `Lambda`, and with it the sign of the slow rate, is
label-free.

## 5. The map remainder (S-rows)

**(R)** `|D0 v_P - p^2 Lambda X Y1| <= M_r p^3` on `B(d, V) = {d <= |A| <= 1 - d, |v_P| <= V,
0 < p <= p0(d, V)}`, with `X, Y1` read at the current section. This is the content of
[r3-k4-cnew-rows](r3-k4-cnew-rows.md), itself reduced to S1, S2, S3, S7a of the source ledger and
the quoted rows 1 and 2. Its row 4 is **not uniform in `v`**: the frame factor `kappa = 1 + p v/sigma`
produces the explicit term `p v Theta(X, Y1)`, so `M_r` depends at least linearly on `V`. Named
sorry S-rows. This leaf proves nothing about `(R)`; section 6 uses it as a hypothesis.

## 6. Strict monotonicity and the physical-v sign (S-phys)

**Part A, from `(R)`.** Write `s = X Y1`, `r2 = |A|^2`, `delta = phi - pi n` with `|delta| <= pi/2`,
`Lambda > 0`.

(i) If `Lambda |s| >= 2 M_r p`, then `sign(D0 v_P) = sign(s)` and `|D0 v_P| >= p^2 Lambda |s|/2`.
(Program: `increment_has_the_sign_of_Lambda_s_above_the_threshold`.)

(ii) `s = (r2/2) sin(2 delta)`, so `sign(s) = sign(delta)` on `|delta| < pi/2` in every alignment
`n`. Jordan: `sin` is concave on `[0, pi]`, so on `[0, pi/2]` it lies above the chord
`2x/pi`; for `|delta| <= pi/4`, `|sin 2 delta| >= 4|delta|/pi`, hence `|s| >= 2 r2 |delta|/pi >= r2 |delta|/2`.
Then `|delta| >= 4 M_r p/(Lambda r2)` gives `Lambda |s| >= 2 M_r p`, the premise of (i).
(Program: `X_Y1_is_A_squared_sin_cos`, `threshold_on_phase_distance_gives_threshold_on_X_Y1`.)

(iii) Hence on any run of consecutive sections with `|delta| <= pi/4`, (T), and one sign of `delta`,
`v_P` is strictly monotone. The threshold uses `|A|^2`; with `|A|` it is too weak when `|A| < 1`
(program: `with_A_in_place_of_A_squared_the_threshold_is_too_weak`). Nothing here says the run is
long.

**Part B, the physical `v` (S-phys).** From R1 of the ledger, `D0 v_old = D0 v_P + p^2 J + O(p^3)`,
`J = +-(nu K/(2 pi gamma))(1+X)^3` at suitable phase data (`lam_0` free at fixed `(phi, v, u, X, Y1)`),
of both signs, size `O(1)` — of order `p^2` in `D0 v_old`, exactly like `p^2 Lambda s`. So where
`Lambda |s| + M p < J0`, both signs of `D0 v_old` occur for suitable phase data, and the physical
per-circuit increment has no sign statement on the region `|s| < J0/Lambda`. The J terms telescope:
`sum_{j<N} p^2 J_j = O(p^5)` summed (the program's `per_circuit_increments_telescope_to_the_endpoint_values`
is the scalar identity; the `O(p^5)` per circuit and the endpoint identification are R1 of the
ledger). Hence over `N` circuits `v_old(N) - v_old(0) = [v_P(N) - v_P(0)] + O(p^5)`.

**No per-circuit meaning for `v_old`.** Part A is a statement about `v_P` only. `v_old` is read
only at section times, through the `O(p^5)` endpoint cost. Named sorry S-phys.

## 7. What this supplies to H3 and H4

- The barrier of H3/H4 is `C_P` (or `C*`, equal a posteriori by uniqueness). Its rows are label-free
  (section 4), so no sign convention for the inner bodies enters the barrier. The fast zero
  `(u1, u2) = (0, -w Y1/8)` flips with `w`, and `Lambda` is even in `w` (section 4f).
- The strict-monotone region is `|phi - pi Z| >= 4 M_r p/(Lambda |A|^2)`, `eps <= pi/4` (section 6A).
  It is a genuine `p`-neighbourhood, not the order-one `|s|` region of Part B.
- The pullback to physical `v` happens only at section times, with cost `O(p^5)` (section 6B), so
  H4/H5 may run in the section coordinates and pass to `v_old` at the two traverse ends
  (r3-k4-cnew-h4-pullback, route B). No `D0 R` derivative loss is incurred by `C_P` itself: the
  section normalisation has `C^k` bounds at every order (section 2), unlike the flow remainder of
  the definition leaf (its S-D0).

## 8. What remains (strictly smaller statements)

1. **S-sec.** The section normalisation exists to all orders with `C^k` bounds uniform on the shrunk
   domains, and the finitely many time-`1` maps compose to a symplectic map conjugate to `P`. The
   operator fact of section 2 (solvability, unit bound, no small divisor, uniqueness) is proved; the
   assembly is standard Poincare normal form, not written out.
2. **S-nat.** Label-naturality of `Chi_P` and `C_P`. The proof is section 3, conditional on S-sec.
3. **S-rows.** `(R)` with a stated `M_r`, on `B(d, V)`. This is r3-k4-cnew-rows, reduced: S1, S2,
   S3, S7a of the ledger and the quoted rows 1 and 2. Row 4 not uniform in `v`.
4. **S-phys.** The physical-`v` sign counterexample and the telescoping in `v_old`. This is R1 of
   the source ledger, quoted by the section-shift leaf.

None of these is an artefact of this leaf's route: 3 is the same rows obligation the flow route
carries, and 4 is the same ledger step. 1 and 2 are the operator content that the section route
adds, and 1 is the one genuinely new obligation.

## 9. Coverage of the six k4 components

The section-only strategy has six lemmas covering the k4 components. This leaf supplies the
covariance at the section (all-row label covariance), the exact Hamiltonian covariance, the all-`n`
Legendre parity, the invariance of the return time, `T` and `Lambda`, the section barrier
definition's label-naturality, and the per-circuit monotonicity and sign (object definition, all-row
label covariance, per-circuit monotonicity). The remaining components (rows 3 and 4 off the graph
with their `d`, `V` dependence, the H3 transfer, the H4 pullback, the section shift) are the other
lemmas of the strategy and are not re-proved here. This leaf does not claim them.

## Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-map-covariance-sign.chem.py`: 18 theorems, 4 resting
on `sorry`, 6 on `given`. `--sorries` lists exactly **S-sec, S-nat, S-rows, S-phys**.
`--sorries` on `general_theorem.chem.py` was **not run**: this leaf edits no file that program
imports. Ruff and the test suite were not run, as instructed.
