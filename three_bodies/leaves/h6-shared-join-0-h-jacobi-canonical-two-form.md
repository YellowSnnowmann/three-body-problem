# h6-shared-join-0-h-jacobi-canonical-two-form: the linear Jacobi change preserves the canonical two-form

Shared join **h-jacobi-canonical-two-form** (exact linear algebra, not a chemlean rule). It closes,
once, the exterior-algebra identity that
[h4-k3-twist-mixed-rate-gronwall](h4-k3-twist-mixed-rate-gronwall.md) states in section 4a as one
sentence and uses as **JAC**, and that
[h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md) section 1 states as
**J-JACOBI**: for an invertible linear position change `S`, the inverse-transpose momentum change
preserves `sum_i dy_i ^ dp_i`. Hence the Jacobi pairs `(q,u)` and `(Y, Pi)` are canonical with zero
cross bracket.

**Status: proved; strictly closed as a proof, pending the independent second-agent recheck that
[H-CLOSURE](H-CLOSURE.md) requires of every node.** Every step is shown below. There is no `sorry`,
no join made only by reading, no open reduction and no missing case. The only base is finite
linear algebra: the definition of the wedge product, the exterior derivative of a linear
coordinate function, and the inverse of a matrix. The companion program checks the determinant,
the inverse-transpose mass algebra and the coefficient identity exactly. Unlike the analytic
shared joins, there is no ODE, limit or smooth-manifold base for chemlean to be unable to express.

## The shared statement

Let `V` be `R^n` or `C^n`, with coordinates `y = (y_1, ..., y_n)` and dual momenta
`p = (p_1, ..., p_n)`. The canonical two-form is

    Omega = sum_{i=1}^n dy_i ^ dp_i.

**LIN (the linear identity).** Let `S` be an invertible `n x n` matrix. Put `Q = S y` and
`P = S^{-T} p`, that is `Q_i = sum_j S_ij y_j` and `P_i = sum_j (S^{-1})_{ji} p_j`. Then

    sum_{i=1}^n dQ_i ^ dP_i = sum_{i=1}^n dy_i ^ dp_i = Omega.

The second factor is the one-form `dP_i`, the differential of the new momentum; the shorthand
`sum_i (S dy)_i ^ (S^{-T} p)_i` in the consumer's section 4a means this same expression. So the
linear map `(y,p) -> (Q,P)` preserves the canonical two-form, for every dimension `n` and every
invertible `S`. No hypothesis of closedness, nondegeneracy or smoothness is used: the
identity is a finite coefficient computation.

**JAC (the Jacobi consequence).** Take `n = 3` and write `Q = (Q_1, Q_2, Q_3) = (q, Y, G)` and
`P = (P_1, P_2, P_3) = (u, Pi, P_G)`. If `S` is the Jacobi position matrix of section B, then in
the coordinates `(Q,P)` the same form reads

    Omega = dq ^ du + dY ^ dPi + dG ^ dP_G,

with no `dq ^ dPi`, `dY ^ du`, `dq ^ dP_G` or other cross term. Therefore

    {q_i, u_j} = delta_ij,   {Y_i, Pi_j} = delta_ij,
    {q_i, Y_j} = {q_i, Pi_j} = {u_i, Y_j} = {u_i, Pi_j} = 0,

where `{.,.}` is the Poisson bracket of `Omega`. In words: `(q,u)` and `(Y,Pi)` are canonical
pairs with zero cross bracket. When the bodies move in `R^3`, the same `S` acts on the body index
in each spatial component and the conclusion holds componentwise (section A.3).

## Consumer

The task lists one.

* **h4-k3-twist-mixed-rate-gronwall** (h4-k3-twist-mixed-rate-gronwall.md). Read: the statement and
  notation of sections 0 and 1, the pivot section 4, and in particular 4a and 4g, together with the
  program h4-k3-twist-mixed-rate-gronwall.chem.py, `the_exterior_tensor_xi_degrees` and
  `joins_of_the_remaining_steps`. Its instance is checked in section D. The consumer's 4a writes
  `q = y_2 - y_1`, `Y = y_3 - (alpha y_1 + beta y_2)`, cites "the inverse-transpose momentum
  change", and concludes that `(q,u)` and `(Y,Pi)` are canonical with zero cross bracket; its 4a
  then differentiates `xi` and `N` and obtains **EXT-POISSON**. The program's
  `the_exterior_tensor_xi_degrees` only checks the scalar factorization
  `{xi,Pi_j} = xi^2(-p^2 N_j)` and `{N_k,Pi_j} = xi(p^2(...))` *given* `{Y_i,Pi_j} = delta_ij`; it
  does not check that the bracket has that canonical value. That is exactly the gap LIN/JAC fills.
  The consumer itself marks JAC as "proved in md section 4a", so this file supplies the full proof
  once and no longer leaves the two-form step as a slogan.

Two further files use the same join. They are not task consumers, and no statement of theirs is a
premise here.

* [h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md) section 1
  (**read**): its `J-JACOBI` is the same theorem, written with `S` and `S^{-T}` and closed in three
  lines. This file expands those three lines and checks the mass algebra.
* [s2-jacobi-change-map](s2-jacobi-change-map.md) (**read**): the same `(i,j;k)` Jacobi change with
  its `2 x 2` matrix `A`, its determinant `-1`, and its weighted-metric identity. It proves the
  position and metric side, not the two-form side; the two files are complementary.

## Sources actually read

* [h4-k3-twist-mixed-rate-gronwall](h4-k3-twist-mixed-rate-gronwall.md): sections 0, 1, 2, 3 and 4
  (4a through 4g), **read**. Section 4a is the source statement; 4g is the use. The rest of the file
  is not needed for the two-form step.
* h4-k3-twist-mixed-rate-gronwall.chem.py, **read**: `the_exterior_tensor_xi_degrees` and
  `joins_of_the_remaining_steps` (where JAC is named), plus the surrounding theorems for notation.
* [h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md) section 0 and
  section 1, **read**, as the second statement of the same join.
* [s2-jacobi-change-map](s2-jacobi-change-map.md), **read**, for the determinant and the mass
  network of the same change.
* [Note 95](../notes/95-b-forced-pair.md) section 1, **read**: the definitions
  `alpha = m_1/(m_1+m_2)`, `beta = 1 - alpha`, `K = 1 + gamma`, `nu = alpha beta`,
  `rho = gamma/(K nu)`, the positions `q = y_2 - y_1` and `Y` relative to the pair centre, and the
  velocities `u, V`.
* [r2-g6c-h62-perturbation-rates-xi3](r2-g6c-h62-perturbation-rates-xi3.md), lines 22-23 only,
  **read** to confirm the wording of its `J1` ("outer position `Y` has conjugate momentum `rho V`,
  up to fixed positive constants"). It is not a premise: the consumer's section 2 line 160 quotes
  the same statement, and section B.3 derives the scale from note 95's units.
* chemlean's `docs/specs/language.md` (the editable checkout), **read** in full before writing the
  companion program.

No external paper or textbook is quoted. The linear algebra below is standard and is proved, not
looked up.

## Joins made by reading (none)

No assertion of another leaf or note is a premise. The proof uses only:

* the wedge product of coordinate one-forms and its bilinearity;
* `d` of a linear function: for constant `S`, `d(sum_j S_ij y_j) = sum_j S_ij dy_j`;
* the product rule of matrices, `(S^{-1} S)_{kj} = delta_kj`, which is the definition of the
  inverse;
* the mass definitions of note 95, which are definitions, not claims;
* the consumer's own identification of `Pi = rho V` as the outer conjugate momentum (RATES J1),
  which fixes the scale of the second component but not its canonicity.

All of these are stated or checked below. In particular, the earlier sibling
[h6-shared-join-13-h-symplectic-pullback-field](h6-shared-join-13-h-symplectic-pullback-field.md)
proves a different join (the canonical pullback of a field) and is not used; this file's identity
is the constant linear map case and is proved directly.

## A. The linear identity LIN

### A.1 Coordinate computation

Write `S_ij` for the entries of `S` and `(S^{-1})_{ji}` for those of `S^{-1}`; by definition
`(S^{-T})_{ij} = (S^{-1})_{ji}`. Then

    Q_i = sum_j S_ij y_j,        dQ_i = sum_j S_ij dy_j,
    P_i = sum_j (S^{-1})_{ji} p_j,   dP_i = sum_j (S^{-1})_{ji} dp_j.

Substituting and using bilinearity of `^`,

    sum_i dQ_i ^ dP_i
      = sum_i (sum_j S_ij dy_j) ^ (sum_k (S^{-1})_{ki} dp_k)
      = sum_{j,k} ( sum_i S_ij (S^{-1})_{ki} ) dy_j ^ dp_k.

The inner sum is the `(k,j)` entry of `S^{-1} S`:

    sum_i (S^{-1})_{ki} S_ij = (S^{-1} S)_{kj} = delta_kj.

Therefore

    sum_i dQ_i ^ dP_i = sum_{j,k} delta_kj dy_j ^ dp_k = sum_j dy_j ^ dp_j = Omega.

The last step uses that only `k = j` survives. This is the whole proof of LIN; it holds in every
dimension and over `R` or `C`, and it uses invertibility only through the existence of `S^{-1}`.
`square`

### A.2 The block form and the brackets

Take `n = 3` and split the new coordinates as `Q_1 = q`, `Q_2 = Y`, `Q_3 = G`, and
`P_1 = u`, `P_2 = Pi`, `P_3 = P_G`. The sum in LIN is over the same index `i` in both factors, so

    sum_i dQ_i ^ dP_i = dq ^ du + dY ^ dPi + dG ^ dP_G.

There is no term containing `dq` and `dPi`: such a term would require the third factor of the
first term and the second factor of the second term, which the sum does not pair. Hence the
coefficient matrix of `Omega` in the coordinates `(Q,P)` is block diagonal with the standard
`2 x 2` block `[[0,1],[-1,0]]` in each pair.

For a constant form `Omega = sum_i dQ_i ^ dP_i`, the Poisson bracket is

    {f,g} = sum_i ( d f / d Q_i * d g / d P_i - d f / d P_i * d g / d Q_i ).

This is the inverse of the coefficient matrix; in one line, it is the standard Darboux bracket of
the displayed form. Substituting coordinate functions:

    {Q_a, P_b} = delta_ab,     {Q_a, Q_b} = 0,     {P_a, P_b} = 0.

Indeed the only nonzero term in the sum for `{Q_a,P_b}` is `i = a` (all other partials vanish),
and it contributes `1 * 1 = 1`; for `{Q_a,Q_b}` every term has the partial
`d Q_b / d P_i = 0`, and likewise for `{P_a,P_b}`. The block-diagonal split then says that a
bracket of a coordinate in one pair with a coordinate in the other pair is zero. This is JAC.
`square`

### A.3 Several spatial dimensions

In the application the positions are `y_i^a` with body index `i = 1,2,3` and spatial index
`a = 1,2,3`, and the same `S` acts on `i` for every `a`:
`Q_i^a = sum_j S_ij y_j^a`, `P_i^a = sum_j (S^{-1})_{ji} p_j^a`. The canonical form is the sum
over both indices, `Omega = sum_{i,a} dy_i^a ^ dp_i^a`. Applying A.1 for each fixed `a` gives

    Omega = sum_a sum_i dQ_i^a ^ dP_i^a
          = sum_a ( dq^a ^ du^a + dY^a ^ dPi^a + dG^a ^ dP_G^a ).

Thus the pairs are canonical componentwise, and a bracket between a coordinate of the inner pair
and a coordinate of the outer pair is zero in every spatial component, including cross components
`{q^a, Pi^b} = 0` for `a != b`. The statement is not weakened by the vector notation.

## B. The Jacobi position matrix and its inverse-transpose momenta

### B.1 The matrix and its determinant

Let masses `m_1, m_2, m_3 > 0`, `M = m_1 + m_2 + m_3`,
`alpha = m_1/(m_1+m_2)`, `beta = m_2/(m_1+m_2)`, so `alpha + beta = 1` (note 95 section 1). Put

    q  = y_2 - y_1,
    Y  = y_3 - (alpha y_1 + beta y_2),
    G  = (m_1 y_1 + m_2 y_2 + m_3 y_3) / M.

The matrix is

    S = [ -1,     1,     0    ]
        [ -alpha, -beta, 1    ]
        [ m_1/M,  m_2/M, m_3/M ]

acting on the body index. Expanding along the first row and using `S_13 = 0`,

    det S = (-1) [ (-beta)(m_3/M) - 1 (m_2/M) ]
          - (1)  [ (-alpha)(m_3/M) - 1 (m_1/M) ]
          = (beta m_3 + m_2 + alpha m_3 + m_1)/M
          = ((alpha + beta) m_3 + m_1 + m_2)/M
          = (m_3 + m_1 + m_2)/M = 1.

So `S` is invertible for every positive mass choice; no ordering of the masses is needed, only
`alpha + beta = 1`. The centre-of-mass row is not part of the reduced coordinates, but it is
needed to make the `3 x 3` matrix invertible. On the centre-of-mass-zero subspace it is the zero
row; the reduced map `(y_1,y_2,y_3) -> (q,Y)` is the restriction of an invertible map and is
itself invertible there.

### B.2 The inverse-transpose components

Define

    P_1 = -beta p_1 + alpha p_2,
    P_2 = ((m_1+m_2) p_3 - m_3 (p_1+p_2)) / M,
    P_3 = p_1 + p_2 + p_3.

**Claim.** `S^T P = p`, that is `P = S^{-T} p`. Proof, column by column: the first column of `S`
is `(-1, -alpha, m_1/M)`, so

    (S^T P)_1 = -P_1 - alpha P_2 + (m_1/M) P_3
      = beta p_1 - alpha p_2
        - alpha[(m_1+m_2)p_3 - m_3(p_1+p_2)]/M
        + (m_1/M)(p_1+p_2+p_3).

The coefficient of `p_1` is `beta + alpha m_3/M + m_1/M = beta + (alpha m_3+m_1)/M`. Since
`alpha m_3 + m_1 = m_1 m_3/(m_1+m_2) + m_1 = m_1 M/(m_1+m_2) = alpha M`, this is
`beta + alpha = 1`. The coefficient of `p_2` is `-alpha + alpha m_3/M + m_1/M = -alpha + alpha = 0`.
The coefficient of `p_3` is `-alpha(m_1+m_2)/M + m_1/M = -m_1/M + m_1/M = 0`. Hence
`(S^T P)_1 = p_1`.

The second column of `S` is `(1, -beta, m_2/M)`, so

    (S^T P)_2 = P_1 - beta P_2 + (m_2/M) P_3.

The coefficient of `p_1` is `-beta + beta m_3/M + m_2/M = -beta + (beta m_3+m_2)/M`, and
`beta m_3 + m_2 = m_2 m_3/(m_1+m_2) + m_2 = m_2 M/(m_1+m_2) = beta M`, so this is zero. The
coefficient of `p_2` is `alpha + beta m_3/M + m_2/M = alpha + beta = 1`. The coefficient of `p_3`
is `-beta(m_1+m_2)/M + m_2/M = -m_2/M + m_2/M = 0`. Hence `(S^T P)_2 = p_2`.

The third column of `S` is `(0, 1, m_3/M)`, so

    (S^T P)_3 = P_2 + (m_3/M) P_3
      = [(m_1+m_2)p_3 - m_3(p_1+p_2)]/M + (m_3/M)(p_1+p_2+p_3)
      = (m_1+m_2+m_3) p_3 / M = p_3.

Thus `S^T P = p`. Because `S` is invertible, `S^{-T}` exists and `P = S^{-T} p`; `P` is the
inverse-transpose momentum change. `square`

### B.3 The physical momenta

Take the inertial momenta `p_i = m_i v_i`, and put `qdot = v_2 - v_1` and
`Ydot = v_3 - (alpha v_1 + beta v_2)`. Then

    P_1 = -beta m_1 v_1 + alpha m_2 v_2
        = (m_1 m_2/(m_1+m_2)) (v_2 - v_1)
        = mu_12 qdot,          mu_12 = m_1 m_2/(m_1+m_2),

    P_2 = ((m_1+m_2) m_3 v_3 - m_3(m_1 v_1 + m_2 v_2))/M
        = (m_3(m_1+m_2)/M) (v_3 - (alpha v_1 + beta v_2))
        = mu_3 Ydot,           mu_3 = m_3(m_1+m_2)/M.

The first identity uses `alpha m_2 = beta m_1 = m_1 m_2/(m_1+m_2)` and `alpha+beta=1`; the second
uses `alpha = m_1/(m_1+m_2)` and `beta = m_2/(m_1+m_2)`. So `P_1` is the inner Jacobi momentum
`u = mu_12 qdot`, and `P_2` is the outer Jacobi momentum `Pi`.

In note 95's units (length `d`, time `sqrt(d^3/(G(m_1+m_2)))`, energy `G m_1 m_2/d`), the velocity
unit squared is `G(m_1+m_2)/d`, so the outer kinetic coefficient `mu_3 |Ydot|^2/2` in energy
units is

    mu_3 * (m_1+m_2)/(m_1 m_2) = m_3 (m_1+m_2)^2 / (M m_1 m_2)
                               = gamma/(K nu) = rho,

with `gamma = m_3/(m_1+m_2)`, `K = M/(m_1+m_2)`, `nu = m_1 m_2/(m_1+m_2)^2`. Thus the outer
kinetic term is `rho |V|^2/2` and the conjugate momentum is `rho V`, which is exactly `P_2`.
The companion program checks this identity. `square`

## C. The Jacobi two-form and the zero cross bracket

Apply LIN to the matrix `S` of B.1. With `Q = (q,Y,G)` and `P = (u,Pi,P_G)`, A.1 gives

    Omega = sum_{i,a} dy_i^a ^ dp_i^a = sum_a ( dq^a ^ du^a + dY^a ^ dPi^a + dG^a ^ dP_G^a ).

The pairs `(q,u)`, `(Y,Pi)` and `(G,P_G)` are the three canonical pairs. Since the form is the sum
of the three, the Poisson bracket of any coordinate of one pair with any coordinate of another is
zero, and within a pair the bracket is the standard one. This is JAC:

    {q^a, u^b} = delta_ab,   {Y^a, Pi^b} = delta_ab,
    {q^a, Y^b} = {q^a, Pi^b} = {u^a, Y^b} = {u^a, Pi^b} = 0,
    {G^a, P_G^b} = delta_ab,   and all other cross brackets vanish.

No case is dropped: the three spatial components are all included; the centre-of-mass pair is
either kept (the form above) or dropped because the centre is fixed (the first two sums remain);
and the statement is an identity, not an inequality, so there is no small-parameter restriction.

## D. The consumer's instance, checked

Take [h4-k3-twist-mixed-rate-gronwall](h4-k3-twist-mixed-rate-gronwall.md) section 4a.

1. **The positions.** The consumer writes `q = y_2 - y_1` and
   `Y = y_3 - (alpha y_1 + beta y_2)`. This is exactly B.1, with `y_i` the three positions. Note 95
   section 1 defines the same `q` and `Y` and the fractions `alpha = m_1/(m_1+m_2)`,
   `beta = 1 - alpha`; the consumer's POT uses `alpha + beta = 1` and `nu = alpha beta`.
2. **The masses and invertibility.** The consumer's masses are positive, so `M > 0` and `S` has
   determinant one by B.1. No further hypothesis on the mass ratios is needed.
3. **The momenta.** The consumer's inner pair is `(q,u)` and its outer pair is `(Y,Pi)` with
   `Pi = rho V` (RATES J1). By B.2 and B.3 these are the inverse-transpose components of the
   inertial momenta: `u = P_1 = mu_12 qdot`, `Pi = P_2 = mu_3 Ydot`, and in note 95's units
   `mu_3 Ydot` is exactly `rho V`. The inner variable `u` in the consumer's section 0 is the
   corresponding inner momentum; a fixed nonzero rescaling of a coordinate and its momentum would
   only rescale the two-form by a constant, and here the inverse-transpose change is the exact one
   with no rescaling.
4. **The conclusion used.** Section 4a's next sentence, `{Y_i, Pi_j} = delta_ij` with zero cross
   bracket, is precisely C. The program's `the_exterior_tensor_xi_degrees` then takes these
   brackets as given and checks only the scalar `xi`-degree factorization of `{xi,Pi_j}` and
   `{N_k,Pi_j}`. It does not and cannot check the two-form identity; this leaf does.
5. **The sorry.** In the consumer's `joins_of_the_remaining_steps`, `JAC` is a `sorry` whose text
   says "proved in md section 4a". This file is that proof, written out and checked where the
   algebra is finite. The consumer is not edited here; its own status is unchanged.
6. **What is not claimed.** This file proves only the canonicity and the zero cross bracket. It does
   not prove EXT-POISSON's differentiated formulas, the normal form, the value of `rho`, the
   dynamical estimates of the consumer, or any statement about the three-body motion.

## E. Invertibility is necessary

The change `(y,p) -> (Sy, S^{-T}p)` is defined only for invertible `S`; there is no `S^{-T}` for a
singular `S`. For the Jacobi family the determinant is

    det S = ((alpha+beta) m_3 + m_1 + m_2)/M,

so the consumer's `alpha + beta = 1` gives `det S = 1`, while a different normalization of `alpha`
and `beta` can make the determinant zero. For example, with `m_1 = m_2 = m_3 = 1` and
`alpha + beta = -2`, the determinant is `(-2 + 2)/3 = 0`. In that case the two relative
coordinates are not independent and the bracket conclusion is meaningless. Thus the hypothesis is
part of the statement, not decoration.

## F. The companion program

[h6-shared-join-0-h-jacobi-canonical-two-form.chem.py]
(h6-shared-join-0-h-jacobi-canonical-two-form.chem.py) checks only finite exact algebra:

* `the_non_shear_change_preserves_the_canonical_two_form`: the four coefficients of the transformed
  two-form for `S = [[1,1],[1,2]]` (`det = 1`, not a shear);
* `a_shear_change_preserves_the_canonical_two_form`: the same for `[[1,t],[0,1]]`, symbolically in
  `t`;
* `the_jacobi_centre_of_mass_matrix_has_determinant_one`: the determinant of B.1 and
  `alpha + beta = 1`;
* `the_inverse_transpose_momenta_reproduce_the_inertial_momenta`: the three equations `S^T P = p`
  of B.2;
* `the_jacobi_momenta_are_the_relative_velocities_times_the_reduced_masses`: the two identities of
  B.3;
* `the_outer_kinetic_scale_is_rho`: the note-95 unit identity `mu_3 (m_1+m_2)/(m_1 m_2) = rho`, so
  the outer conjugate momentum is `rho V`;
* `a_singular_change_has_no_inverse_transpose_momenta`: the determinant of `diag(1,0)` is zero.

It checks no wedge product, exterior derivative, dimension or bracket as such; those are the hand
proof of sections A to C. The four theorems "resting on assumptions" use the genuine hypotheses
`m_1, m_2, m_3 > 0` (and the matrix determinant identity), not an unproven step.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-0-h-jacobi-canonical-two-form.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-0-h-jacobi-canonical-two-form.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-0-h-jacobi-canonical-two-form.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-0-h-jacobi-canonical-two-form.chem.py

## G. Run results

    three_bodies/leaves/h6-shared-join-0-h-jacobi-canonical-two-form.chem.py: ok (7 theorems; resting 4 on assumptions)
    three_bodies/leaves/h6-shared-join-0-h-jacobi-canonical-two-form.chem.py: ok (7 theorems; resting 4 on assumptions)
    All checks passed!
    1 file already formatted

The first two lines are `chemlean` and `chemlean --sorries`; both exit `0`, and `--sorries` lists
no `sorry`. The four "resting on assumptions" are the genuine positivity hypotheses above. Ruff
passes on the program. No float run and no full-repo test run is made here; no other file was
edited and nothing was committed.

## H. What is proved, and the strict-closure verdict

* **Proved, every step shown:** LIN in every dimension over `R` or `C` for every invertible `S`;
  the block form and the bracket conclusion JAC; the Jacobi determinant equals one; the
  inverse-transpose components are the physical Jacobi momenta; the zero cross bracket. No case is
  dropped, no bound is widened and no hypothesis is weakened.
* **No `sorry`:** `--sorries` lists none.
* **No join made by reading:** no leaf or note is a premise. Note 95's `alpha`, `beta` and `rho` are
  definitions, and the consumer's RATES J1 is a definition of the momentum scale, not a claim this
  proof rests on.
* **No open reduction:** the proof is self-contained finite algebra. It does not reduce to another
  open obligation.
* **The base, and why it does not bar closure.** The only inputs are the wedge product of
  coordinate one-forms, the exterior derivative of a linear function and the matrix inverse. These
  are finite algebraic definitions, not the smooth-ODE, limit or manifold base that bars
  [h6-shared-join-13-h-symplectic-pullback-field](h6-shared-join-13-h-symplectic-pullback-field.md)
  and [h6-shared-join-14-h-cauchy-factor-two](h6-shared-join-14-h-cauchy-factor-two.md). Chemlean
  checks the finite scalar arithmetic; the general coefficient identity is a hand proof of a
  summation, which is exactly the kind of step the exact prover's language does not express but
  that needs no unshown analysis.
* **Verdict:** `status = proved`, `strict_closed = true` as a proof. The independent second-agent
  recheck that [H-CLOSURE](H-CLOSURE.md) requires of every node is still owed by the tree; this
  file does not claim to have had one.
* **No chemlean rule is needed.** There is no missing `certificates.py` entry, test or ADR: the
  statement is finite linear algebra, and no new rule of proof is being assumed.
