# S2: the Jacobi change (i,j;k) to (i,k;j)

Status: **proved** for the exact algebra and the vector/matrix identities, with the remaining
joins by reading and the non-polynomial analytic blockers listed below. The statement is true as
given. One point needed care: "operator norm 1 in the weighted norm" means an isometry from the
form `W = diag(n, f)` on the source to the form `W' = diag(n', f')` on the target. Those are
different forms. The map is not norm 1 for one fixed weighted norm.

Program: `three_bodies/leaves/s2-jacobi-change-map.chem.py`. It runs: 24 theorems, no `sorry`.
(`--sorries` lists none. Eighteen theorems are marked "resting on assumptions": they use
`given(mi > 0, mj > 0, mk > 0)`, which is the hypothesis of the lemma.)

The vector and matrix obligations are checked directly with chemlean's fixed-size vectors and
small matrices (ADR 42): the change map on vectors, the block action `A (x) I_d` for `d = 2, 3`,
the determinant, the inverse, the third gap, the weighted quadratic form with `dot` (the
polarisation step), the matrix identity `A^T W' A = W` with `transpose` and `@`, the angular
momentum with `cross`, the moment of inertia with `dot`, and the Gram characteristic polynomial
with `det`. These were formerly joins by reading and are now theorems in the program.

## Joins by reading, and sources

- A vector or matrix operation is read as the scalar formula it stands for. `dot`, `cross`, `det`,
  `@`, and `transpose` are compiled in chemlean's `vectors.py`; the checker reads only the scalar
  claim. ADR 42 records the tests that pin those compilations down (random exact numbers, the
  determinant against a sum over permutations, the hand of `cross`). That compilation is a join by
  reading, and is not proved here.
- The physical reading of `q`, `Y`, `L`, and the positions is not proved. The exact algebra that
  relates them is. For example `L = n q x q. + f Y x Y.` is the mechanical angular momentum of the
  chart, and the program checks that the primed chart gives the same vector.
- The norm identifications `r_ij = |q|`, `r_ik = |q'|`, `r_jk = |x_k - x_j|` need a square root.
  The vector differences they use are checked (`the_third_gap_on_vectors`); the passage to a
  length is analytic and is a joining by reading.
- The singular value formula, its monotone step, the identification of the Euclidean operator norm
  of `A (x) I_d` with `sigma_1(A)`, and the extraction of `phi` (section 5) are non-polynomial
  analytic steps. They cannot be written as a polynomial or exact-algebraic claim. The polynomial
  and order facts they use are in the program.
- The program takes `kappa`, `kappa'`, `M` as the sums of masses, with the three masses as free
  unknowns. Division by them is allowed only under `given(m > 0)`.
- Sources: none read. Whittaker, Szebehely and the repo notes 107, 92 were **not read** for this
  lemma, and nothing here rests on them. `three_bodies/b_anypair.chem.py` was searched for
  "Jacobi" and has no version of this change (the word does not appear there). The only hits in
  the repo are in other files that use Jacobi variables for one pair.
- A float run was used to find the constant in section 5 (random masses, 10^-4 to 10^4 each, 200k
  and 300k draws). It is a guess only. The proof of `<= phi` is the theorem
  `the_frobenius_square_is_at_most_three`.

## 1. Setting

Masses `m_i, m_j, m_k > 0`. Put `kappa = m_i + m_j`, `kappa' = m_i + m_k`, `M = m_i + m_j + m_k`.
The pair `(i,j)` with far body `k`:

    q = x_j - x_i,    Y = x_k - (m_i x_i + m_j x_j) / kappa.

The pair `(i,k)` with far body `j`:

    q' = x_k - x_i,   Y' = x_j - (m_i x_i + m_k x_k) / kappa'.

Both are differences of positions, so a shift of the origin changes nothing. The centre of mass is
used only for the moment of inertia (section 3).

## 2. The map

Claim: `q' = Y + (m_j/kappa) q` and `Y' = (m_i M / (kappa kappa')) q - (m_k/kappa') Y`.

Proof. First, `kappa (x_k - x_i) = kappa Y + m_j q`: expand `kappa Y = kappa x_k - m_i x_i - m_j x_j`
and add `m_j (x_j - x_i)`. The sum is `kappa x_k - (m_i + m_j) x_i = kappa (x_k - x_i)`.
Program: `q_prime_is_Y_plus_q_part`.

Second, `kappa kappa' Y'` and the claimed combination agree after clearing: the program checks
`kappa * (kappa' Y') = m_i M q - m_k (kappa Y)` as a polynomial identity in the three positions
(`Y_prime_is_the_stated_combination`). Divide by `kappa kappa'`.

So the map is `(q, Y) -> (q', Y') = A (q, Y)` with

    A = [ a   1 ]      a = m_j / kappa,
        [ b  -c ]      b = m_i M / (kappa kappa'),   c = m_k / kappa'.

The same `A` acts on each Cartesian component, so on `R^d x R^d` it is `A (x) I_d` for `d = 2, 3`.
This is checked as one matrix claim for each dimension: `the_map_is_A_tensor_I2` and
`the_map_is_A_tensor_I3` build `A (x) I_d` as a 4x4 and a 6x6 matrix and apply it to the stacked
vector `(q, Y)`. The vector form of the two map formulas, from the position vectors in `R^3`, is
`the_change_map_on_vectors`.

**Determinant.** `det A = -a c - b = -(m_j m_k + m_i M) / (kappa kappa') = -1`, because
`m_i M + m_j m_k = m_i^2 + m_i m_j + m_i m_k + m_j m_k = kappa kappa'`.
Program: `the_two_products_agree`, `the_determinant_is_minus_one`, and the matrix form
`the_determinant_is_minus_one_by_matrix`.
So `A` is invertible with rational entries, and `A^{-1} = [[c, 1], [b, -a]]`-type: it is the same
change with `j` and `k` swapped. `the_inverse_map_is_the_swap` checks `A @ B = I` and `B @ A = I`
with `B = [[c, 1], [b, -a]]` as matrix identities.

**Gaps.** `r_ij = |q|`. `r_ik = |q'| = |Y + (m_j/kappa) q|`. For `r_jk`:
`x_k - x_j = Y + c0 - x_j` with `c0 = (m_i x_i + m_j x_j)/kappa`, and `c0 - x_j = -(m_i/kappa) q`.
So `r_jk = |Y - (m_i/kappa) q|`. Program: `the_third_gap_formula` (cleared by `kappa`) and the
vector form `the_third_gap_on_vectors`.

## 3. The metric

With `n = m_i m_j / kappa`, `f = kappa m_k / M`, `n' = m_i m_k / kappa'`, `f' = kappa' m_j / M`:

    n q^2 + f Y^2  =  n' q'^2 + f' Y'^2     (polynomial identity in q, Y).

Program: `the_metric_is_carried`. Equivalent matrix form `A^T W' A = W`, with `W = diag(n, f)` and
`W' = diag(n', f')`: entries `(1,1)`: `n' a^2 + f' b^2 = n`; `(1,2)`: `n' a - f' b c = 0`;
`(2,2)`: `n' + f' c^2 = f`. Program: `the_weights_satisfy_the_matrix_identity`, and the same
identity as one matrix claim `transpose(A) @ W' @ A == W` in `the_metric_identity_as_matrices`.

The polarisation step is now mechanized, not read. `the_metric_on_vectors_in_the_plane` and
`the_metric_on_vectors_in_space` state `n dot(q,q) + f dot(Y,Y) = n' dot(q',q') + f' dot(Y',Y')`
with `q`, `Y` as vectors in `R^2` and `R^3` and `q'`, `Y'` given by the map. Because these are
claims about `dot` products of vectors, they check the quadratic-form identity in every Cartesian
component at once, which is what the old scalar-to-vector reading supplied.

Consequences, for the motion `u(t) = (q(t), Y(t))`, `u' = A u`:

- Kinetic energy `2T = n|q.|^2 + f|Y.|^2`. Since `A` is constant, `u.' = A u.`, so the identity
  gives `2T = n'|q'.|^2 + f'|Y'.|^2`.
- Moment of inertia (COM at rest). The program checks that `sum m x^2 = n q^2 + f Y^2` once
  `x_k = kappa Y / M`, `x_i = -m_k Y/M - m_j q/kappa`, `x_j = -m_k Y/M + m_i q/kappa` (these are
  the positions in terms of `q, Y` when the centre is at 0; solving is by hand and short).
  Program: `inertia_is_the_weighted_square`, and the vector form with `dot` in
  `inertia_is_the_weighted_square_on_vectors`. By symmetry of the construction the same holds with
  primes, and the two forms agree by the metric identity.

## 4. Angular momentum

`L = n q x q. + f Y x Y.` = `sum_{a,b} W_ab u_a x u._b` (W diagonal, `u = (q, Y)`).
In primed coordinates `L' = sum W'_ab u'_a x u.'_b = sum_{c,d} (A^T W' A)_{cd} u_c x u._d = L`,
by the matrix identity of section 3. This used to be a one-line expansion by hand. It is now the
theorem `angular_momentum_is_carried_on_vectors`: `cross(q, q.)`, `cross(Y, Y.)`, and their
primed counterparts are built and compared as vectors in `R^3`, with the primed positions and
velocities produced by the same block map. It uses only that `A` is constant and `A^T W' A = W`.

## 5. The constants

**Weighted norm.** On the source use `|(q,Y)|_W^2 = n|q|^2 + f|Y|^2`. On the target use
`|(q',Y')|_{W'}^2 = n'|q'|^2 + f'|Y'|^2`. Section 3 gives `|A u|_{W'} = |u|_W` for every `u`.
So the operator norm is exactly 1, and so is that of `A^{-1}`: an enclosure of weighted width `w`
has weighted width exactly `w` (as a ball; for a box see the Euclidean line below).

**Euclidean norm.** For the plain norm `|q|^2 + |Y|^2` on both sides, the norm of `A (x) I_d` is
the spectral norm `sigma_1` of the 2x2 matrix `A` (a tensor with the identity does not change it).
Let `F^2 = 1 + a^2 + b^2 + c^2`, the sum of squares of the entries. `A^T A` has trace `F^2` and
determinant `(det A)^2 = 1`. Program: `the_characteristic_polynomial_of_the_gram_matrix` checks
`det(A^T A - l I) = l^2 - F^2 l + (det A)^2` for a general 2x2 matrix, and `det A = -1` was shown
above. The same identity is checked with `transpose`, `@`, and `det` as matrix operations in
`the_characteristic_polynomial_by_matrix`, and its specialization to `A = [[a, 1], [b, -c]]` in
`the_characteristic_polynomial_of_A_by_matrix`. So `sigma_1^2 + sigma_2^2 = F^2`,
`sigma_1 sigma_2 = 1`, and

    sigma_1^2 = ( F^2 + sqrt(F^4 - 4) ) / 2,

increasing in `F^2` for `F^2 >= 2` (`F^2 >= 2` holds, as `sigma_1 sigma_2 = 1` and AM-GM).
This is the exact `c(m) = sigma_1(m)`. The bound `sigma_1(A^{-1}) = sigma_1(A)` also holds
(`A^{-1} = adj(A) / det`, the adjugate of a 2x2 matrix has the same singular values, `det = -1`).

**An explicit bound with no mass.** The program proves `a^2 + b^2 + c^2 <= 2` for all positive
masses (`the_frobenius_square_is_at_most_three`), so `F^2 <= 3`, so
`sigma_1^2 <= (3 + sqrt 5)/2 = phi^2` with `phi = (1 + sqrt 5)/2`. Hence

    c(m) = sigma_1(m) <= phi = 1.6180...   for every choice of masses.

The monotone step from `F^2 <= 3` to `sigma_1 <= phi` is by hand (the formula above is increasing).
A float scan reached `1.61803379` and `a^2 + b^2 + c^2 = 1.99999992`: the bound is the supremum, not
attained, as masses go to extreme ratios. That sharpness is a guess, not proved. The bound itself
is proved.

**Use for enclosures.** If a state enclosure in `(q, Y)` is contained in a Euclidean ball of
radius `w` around a point, then its image under `A` lies in the ball of radius `sigma_1 w <= phi w`
around the image point. In a coordinate-box enclosure, convert with the usual `sqrt(2d)` factors
yourself and state which; this note does not do it. With the weighted norm there is no loss at all.
There is no other loss: the map is exact and linear, with rational entries, so an enclosure of the
image is the image of the enclosure. The only loss is the norm change, which is `sigma_1(m)` in the
Euclidean norm and `1` in the weighted one.

A transfer lemma should then state its widths in the weighted norm. If it must state them in the
Euclidean norm, use `sigma_1(m)`, and `phi` when the masses are not yet fixed. The weighted norms
on both sides differ in their weights, so comparing a width in `W` with a width in `W'` costs the
factors `sqrt(max(n,f)/min(n,f))` and the same for `n', f'`. Those are mass-only and are not
needed when both widths are weighted.

## 6. What is not shown

- The vector and matrix operations themselves are compiled to scalar formulas by chemlean's
  `vectors.py`. The checker reads only the scalar claim. That compilation, and the tests that pin
  it down, are ADR 42; the program does not prove it.
- The physical reading of `q`, `Y`, `L`, and the positions is by hand. The program checks the exact
  algebra, not that these are the mechanical quantities of the three-body problem.
- Section 3, the explicit position formulas for COM at rest, are supplied by hand; the program
  checks the sum of `m x^2` but not that those positions solve the centre-of-mass equation. (Check:
  `m_i x_i + m_j x_j + m_k x_k = 0` gives `kappa c0 + m_k x_k = 0` and `x_k - c0 = Y`, so
  `x_k = kappa Y/M`, `c0 = -m_k Y/M`.)
- The norm identifications `r = |.|` need a square root. The vector differences are checked; the
  lengths are a reading.
- Monotonicity of `sigma_1` in `F^2`, the identification of the Euclidean norm of `A (x) I_d` with
  `sigma_1`, and the extraction of `phi` are non-polynomial analytic steps. The polynomial and
  order facts behind them are checked, and this file states `sigma_1 <= phi` as the analytic
  conclusion, not as a theorem.
- No `sorry` is used in the program.
