# r2-g8-o-lam-boxes: interval boxes for the binding covector and the phase vector

Serves `r2-g8-o` (node O3 of `LEAF_B.md`). Kind: reduction. Status: **proved-conditional**.
The procedure and its soundness are shown. They rest on two hypotheses that this leaf does not
discharge (H-C, whose source is the sibling leaf in a different norm, and H-chart, section 1) and on three named hand joins.

## Joins made by reading, and sources

- **Sources read.** `leaves/o4-derivative-or-sign-test-checkable.md` (all; sections 2 and 3, T6, are the
  target). `notes/39-b-reentry.md` lines 1 to 160 (sections 1 to 3: the charts, estimate 1, the
  section variables). `notes/143-b-infinite-matches.md` lines 1 to 140 (sections 1 to 3, in particular
  section 2). `LEAF_B.md`, `leaves/README.md`, chemlean `docs/specs/language.md` and `sorry.md` (read).
- **Not read.** `notes/38-b-critical-time.md`: only cited by note 39. Nothing here rests on it
  beyond what note 39 says of it. `notes/92`, `notes/142`: cited only.
- **The sibling leaf `r2-g8-o-n39-explicit-const` is now in this tree** (checked by the adversarial
  review; the first draft of this leaf was written when it was absent). It proves, conditionally on its
  own eight `sorry`s, `|d(beta)(v) - d(1 - x^2/2)(v)| <= C S^(-1/2) ||v||` for admitted states
  (`1 <= x <= 3/2`, `|b| <= b_hi`, inner state in the Kepler set, `S >= S_*`), in **its own weighted
  Euclidean norm** on section tangent vectors (`|dN|^2 + dx^2 + S|dzeta_perp|^2 + |dq|^2 + |du|^2`),
  not in a chart `(E, x, w, theta)`. So H-C below is not given by it verbatim. The interface is: for the
  chart `gamma`, `|ell_j + x delta_jx| <= C S^(-1/2) ||d_j gamma||`, so H-C holds with
  `C_chart = C * kappa`, `kappa >= max_j ||d_j gamma||` over `D` in that weighted norm. `kappa` is a part
  of H-chart. The sibling's `S_*` and `C` are astronomically large (`2^171`), so this leaf's procedure is
  sound with them but cannot be run on a real box. The sibling's D is its "admitted" set (L through
  `b_hi`, E through `rho_q`, `d` through the Kepler set), and `Bc` must lie inside it. I read the sibling's
  sections 0 to 4 and its interface notes; not its section 5 to 7 proofs line by line.
- **Interval arithmetic** is textbook (Moore). No book was opened. Nothing rests on a book beyond the
  inclusion property, which is a named `sorry` in the program (J-M).
- **Hand joins (no program checks them).**
  - J-C. H-C itself. J-chart. H-chart itself.
  - J3. Nondegeneracy of the form on the fixed-E section (note 143 section 2). Only the algebra
    after it is a theorem here.
  - J-rot. `beta` is invariant under rotation, and its extension by the flow is C^1 (o4 section 4, by reading).
  - J-M. The interval inclusion property of the operations used.
  - J1 (validated flow, `DP`), J4, J5 of o4 are untouched.
- A float run is evidence, not proof. This leaf runs none. The program uses exact fractions only.
- The 4-dimensional instance in the program (chart, `H`, `f`, `beta`, `DP`) is **made up**. It tests the
  arithmetic and the refusals. It says nothing about the real flow, and no number in it is a constant of note 39.

## 0. The statement, as posed, and what it needs

Task. Given C, give a finite procedure on rational interval data. For each rational box `B_in` on
`Sigma_in` (resp. `B_out` on `Sigma_out`) with `S >= S0` it outputs rational interval vectors `Lam_in`,
`Lam_out` containing `d(beta)` at every point of the box, and `A_in` containing the unit-scaled phase vector
`a` at every edge point of `B_in`. Prove them sound. Then `Pi = Lam_out . DP . A_in` encloses
`d(beta_out)(DP a)` up to a fixed positive scale.

Three points where the statement as posed is under-specified. Each is corrected in the text below.

1. **A covector needs a coordinate system, and it must be the one of `DP`.** The constant C bounds `d(beta)`
   in the chart coordinates `(E, x, w, theta)` of note 39. `DP` of o4 T4 is a matrix in the phase-space
   coordinates of the flow solver (Cartesian Jacobi, canonical). To form `Lam_out . DP . A_in` one must
   convert. That needs an explicit chart, with interval-computable Jacobian and inverse. The constant C
   holds for one chart, not for all. Note 39 builds `theta` from "a small transverse disk"; the disk has to
   be chosen. This is H-chart. It is an extra input that the statement did not list.
2. **`d(beta)` lives on a section, but the Hamiltonian field of `beta` is a phase-space object.** `beta` is
   defined at a section state. Its Hamiltonian field needs `d(beta)` on the whole tangent space. The natural
   extension is "invariant along the flow near the section" (`beta` is the same along the outer leg). This
   gives `lambda(f) = 0`, with `f` the flow field. Section 2 shows that this is what makes `a` the phase
   vector. Note that this is **not** global flow invariance: `beta_out o P != beta_in`, which is the whole
   point of the passage hypothesis.
3. **The test is one-sided in power.** At fixed S the box for `d(beta)` has an irreducible half-width
   `eps = C S^(-1/2)`. A true pairing that is smaller than the effect of `eps` cannot be proved nonzero.
   The procedure is sound and refuses without guessing. It is not complete at fixed S. In particular
   it never passes a tangent pair.

## 1. Hypotheses

Notation. Phase space `R^(2m)` (here `2m = 8`: planar, centre of mass removed, Jacobi canonical
coordinates `y = (q, p)`). `Omega(u, v) = u^T Omega_0 v` with `Omega_0 = [[0, I], [-I, 0]]`. `H` the energy,
`f = Omega_0 grad H` the flow field, so `Omega(f, v) = dH(v)`. `s` the section function, `ds` its covector,
`Sigma = {s = S}`, `S_E = Sigma meet {H = E}`.

**H-chart.** A chart of the section: `gamma : U -> Sigma`, `U` open in `R^(2m-1)`, with coordinates
`c = (E, x, w, theta)` where `H o gamma = c_E` and `x` is the radial speed of note 39 (`p_0 = sigma x`).
A left inverse `chi` with `chi o gamma = id`. The program can evaluate on rational boxes: `D gamma`, `f o gamma`,
and `chi` (interval extensions). There is one such chart for `Sigma_in` and one for `Sigma_out`. They may be
the same formulas with `sigma = -1, +1`.

**H-C.** There are rational `C > 0`, `S0 >= 1` and a compact set `D` of chart points such that, for
every `S >= S0` and every `c in D`: the function `beta(c)` of note 39 section 1 satisfies

    || grad_c ( beta - (1 - x^2/2) ) ||_2  <=  C S^(-1/2).               (H-C)

This is the derivative part of note 39 estimate 1 ("the map extends C^1 to beta = 0, and differs from
`(E, 1 - x^2/2, w, theta)` by `O(S^(-1/2))` in C^1"), read for the first row. The Euclidean bound
implies the bound `eps = C S^(-1/2)` on every single partial derivative. The procedure uses only that.
Same C for both sections (note 39 says "for either half").

## 2. Why the objects are what the statement says

Let `lambda(q)` be the covector on `T_q R^(2m)` with `lambda(f) = 0` and `lambda|_{T Sigma} = d(beta)`
(section 0, point 2). Define `X = Omega_0 lambda^T`, so `Omega(X, v) = lambda(v)` for all `v` (Lemma 1).
Define `a_raw = pi(X)`, `pi v = v - f (ds v)/(ds f)`, requires `ds f != 0` (transversality, o4 T3).
Define `a = a_raw / max_j |a_raw_j|` (a positive scale).

**Lemma 1 (algebra; chemlean, dimension 4, same computation in any dimension).**
(a) `Omega(X, v) = lambda v`. (b) `lambda X = 0` (antisymmetry). (c) `dH(X) = -lambda f`.
(d) `N lambda(pi X) = -(ds X)(lambda f)`, with `N = ds f`. (e) `N dH(pi X) = -N lambda f`.
(f) `ds(pi X) = 0`. (g) `N Omega(pi X, v) = N lambda v - (ds X) dH(v)`.
These are the theorems `the_field_of_a_covector_...` to `..._with_every_vector_of_the_energy_section`.

**Corollary 2.** Since `lambda f = 0`: `a_raw` lies in `T Sigma`, in `ker dH`, in `ker lambda`; and for every
`v in T S_E` (so `dH v = 0`, `ds v = 0`), `Omega(a_raw, v) = lambda v`.

So `a_raw` is the `Omega|_{T S_E}`-dual of `d(beta)|_{T S_E}`. This is what the task calls "the Hamiltonian
field of beta projected to the E, L, section tangent space". It is in the E level and in the section by
Corollary 2, and in the L level by J-rot: `dL(X) = Omega(X_L, X)` up to sign `= dbeta(X_L) = 0` since
`beta` is rotation invariant (`X_L` the rotation generator).

**Lemma 3 (it is the phase vector).** Let `q in Z = {beta = 0}` and suppose `lambda|_{T S_E} != 0`. Then
`a_raw != 0` and `span(a_raw)` is exactly the kernel of `Omega` on `T Z meet T S_E`.
*Proof.* `Omega` is nondegenerate on `T S_E` (J3). Put `W = T S_E`, `K = ker(lambda|_W)`, a hyperplane.
If `Omega(a_raw, .) = lambda` on `W` and `lambda|_W != 0` then `a_raw != 0` and `lambda(a_raw) = 0`, so
`a_raw in K`; and `Omega(a_raw, w) = lambda w = 0` for `w in K`, so `a_raw` is in the kernel. Conversely if
`w in K` has `Omega(w, K) = 0` then `Omega(w, .)` vanishes on `K`, so equals `c lambda = Omega(c a_raw, .)`
on `W`; nondegeneracy gives `w = c a_raw`. QED, given J3.

In the chart, `T S_E = span{d_j gamma, j != E}` (because `H o gamma = c_E` and `ds` kills them), so
`lambda|_{T S_E}` is the chart covector with its E entry dropped. It is nonzero as soon as the x entry
excludes 0. That is the check in step 1 below.

## 3. The procedure LAMBOX

Input: rational `S >= S0`, rational chart box `Bc` (an interval vector in `R^(2m-1)`) with `Bc` inside `D`, the
constant `(C, S0, D)`, and the interval data of H-chart. Output: `(Lam, A)` or REFUSE.

1. **Chart covector.** Let `m = isqrt(floor(S k^2))` and `r = k/m`, for a fixed integer `k`
   (the program uses `k = 1000`). Then `m^2 <= S k^2`, so `r^2 S >= 1`, so `r >= S^(-1/2)`. Put `eps = C r`.
   For each chart index j: `ell_j := [-eps, eps]` if `j != x`, and `ell_x := -Bc_x + [-eps, eps]`.
   REFUSE if `0` is in `ell_x`, or `Bc` is not in `D`, or `S < S0`.
2. **Cartesian frame.** `G := [ D gamma(Bc) | f(gamma(Bc)) ]`, an interval `2m x 2m` matrix (natural
   extension). Its columns are the chart partials of `gamma` and the flow field.
3. **Covector in phase space.** Solve `lambda G = [ell, 0]` for all `G in G, ell in ell` by the verified solve
   (section 4). `Lam :=` the output box. REFUSE if the verified solve cannot prove invertibility.
4. **Projected field.** `X := Omega_0 Lam` (exact signed permutation). `dsf := ds . f(gamma(Bc))`.
   REFUSE if `0` is in `dsf`. `c := (ds . X) / dsf`. `a_raw := X - f c`.
5. **Unit scale.** `Nint := [ max_j mig(a_raw_j), max_j mag(a_raw_j) ]`. REFUSE if `lo(Nint) <= 0`.
   `A := a_raw * [1/hi(Nint), 1/lo(Nint)]`.

Outputs: `Lam_in := Lam(Bc_in)`, `Lam_out := Lam(Bc_out)`, `A_in := A(Bc_in)`.
`mig` and `mag` are the smallest and largest absolute value of an interval.

The box `B_out` must be a **chart** box. The tube of o4 T3 gives a Cartesian box `W_out` with
`P(B_in) in W_out`. Take `Bc_out` as any rational interval box containing `chi_out(W_out)` (interval
evaluation of the chart coordinates), and ask `Bc_out` inside `D`. That is the extra containment check that
H-chart makes possible; without `chi` the statement "d(beta_out) at every point of `P(B_in)`" has no way to be applied.

## 4. The verified solve (full proof)

**Lemma 4.** Let `M` be an interval `n x n` matrix, `b` an interval vector, `R` any real `n x n` matrix, and
`E = I - R M` as an interval matrix. Put `alpha_i = sum_j mag(E_ij)` and suppose `alpha := max_i alpha_i < 1`.
Then every `M in M` is nonsingular, and for every `M in M, b in b` the solution `x = M^-1 b` satisfies
`||x||_inf <= rho := max_i mag((R b)_i) / (1 - alpha)` and
`x_i in (R b)_i + [-alpha_i rho, alpha_i rho]`. Moreover, if `x` lies in a box `x0`, then `x_i in (R b)_i + sum_j E_ij x0_j`.
*Proof.* For `M in M`, `||I - R M||_inf <= alpha < 1`, so `R M = I - (I - R M)` is invertible (Neumann series),
so `M` is invertible. From `M x = b`: `R M x = R b`, i.e. `x = R b + (I - R M) x`. Take norms:
`||x|| <= ||R b|| + alpha ||x||`, giving the first bound. Each entry: `|((I - R M) x)_i| <= sum_j |(I-RM)_ij| |x_j|
<= alpha_i rho`. For the last claim substitute `x_j in x0_j` in the same identity. QED.

The program takes `R` = the exact inverse of the midpoint matrix, applies the first form, then six times
`x <- (R b + E x) meet x`. The meet is non-empty because the true `x` is in both boxes; the program refuses
if it ever is empty (it cannot be). The refinement matters in practice: the first form alone gave a box about
ten times wider on the toy and failed the sign test.
For a row system `lambda G = ell` use `G^T lambda^T = ell^T` (step 3 does this).

## 5. Soundness

**Theorem L (conditional on H-C, H-chart, J3, J-rot, J-M).** If LAMBOX returns `(Lam, A)` on the chart box
`Bc`, then for every `c in Bc` and `q = gamma(c)`:
(i) `d(beta)|_{T Sigma}` at `q`, in chart coordinates, lies in `ell`. Hence
`lambda(q) in Lam`.
(ii) `a(q) := pi_q(X_beta(q)) / ||pi_q(X_beta(q))||_inf` lies in `A`; the denominator is a positive number.
(iii) If `beta(q) = 0` the vector `a(q)` is a nonzero spanning vector of the phase line of `Z` at `q`.
(iv) If `P : Sigma_in -> Sigma_out`, `q in gamma_in(Bc_in)`, `P(q) in gamma_out(Bc_out)`, and `DPint` encloses
`DP(q)`, then `d(beta_out)(P(q))(DP(q) a(q)) / N(q)` lies in `Pi = Lam_out . DPint . A_in`, where
`N(q) > 0`. In particular if `0` is not in `Pi` then `d(beta_out)(DP a) != 0`, and its sign is that of `Pi`.
*Proof.*
(i) By H-C, for `c in Bc`, `d_j beta = d_j(1 - x^2/2) + e_j` with `|e_j| <= C S^(-1/2) <= C r = eps`.
`d_j(1 - x^2/2)` is `-x` for `j = x` and 0 otherwise, and `x in Bc_x`. So `d_j beta in ell_j`.
`lambda` is defined by `lambda G(c) = [d beta, 0]`, with `G(c)` in `G` (J-M: the interval extension contains the
point value). Lemma 4 gives `lambda(q) in Lam`. (Invertibility of `G(c)`: Lemma 4.)
(ii) `X(q) = Omega_0 lambda(q) in X := Omega_0 Lam`. `ds f(q) in dsf`, which excludes 0. So `c(q) in c` and
`a_raw(q) in a_raw` by J-M. `||a_raw(q)||_inf` is `max_j |a_raw_j(q)|`, which lies in `Nint`: each
`|a_raw_j| >= mig`, `<= mag`. So the max is at least `max mig` and at most `max mag`. Then `1/N in [1/hi, 1/lo]`
and `a_j / N in a_raw_j * [1/hi, 1/lo]`. Also `N(q) >= lo > 0`.
(iii) By step 1 the x entry excludes 0, so `lambda|_{T S_E} != 0` (it is `ell` with the E entry dropped; the
x entry equals the x entry of `lambda G` on the column `d_x gamma`, and `d_x gamma in T S_E`). Lemma 3.
(iv) `DP a` is the matrix-vector product of true objects, which lie in the boxes (J1 for `DPint`,
T3 for `P(q)` in `gamma_out(Bc_out)`, (i) for `Lam_out`, (ii) for `A_in`). Interval products and sums contain
the products and sums of points (J-M). The positive factor is `1/N(q)`. QED.

**Remark (event-time term).** o4 defines `DP = (I - f ds/(ds f)) DPhi`. Because `lambda_out(f_out) = 0`,
`lambda_out DP = lambda_out DPhi` exactly. So one may take `DPint := DPhi` on the hitting-time interval.
It is a smaller box and loses nothing. (True values equal; the interval for `DP` also contains them.)

**What this closes.** J2 of o4 becomes: H-C and H-chart. Given those, T6 is a finite check, and the
section-3 theorem of o4 holds with hypothesis `Lam` replaced by H-C and H-chart.

## 6. The check on a made-up instance

`r2-g8-o-lam-boxes.chem.py` runs the procedure on a 4-dimensional toy. Section `q_1 = S`, `S = 10^4`,
chart `c = (E, x, theta)`, `gamma(c) = (S, c_1 - c_2 + c_3^2, c_2, c_3)`, `H = q_2 + p_1 - p_2^2` (so `H o gamma = c_1`),
`f = (1, -2 p_2, 0, -1)`, `beta = 1 - c_2^2/2 + (1/100) c_1 c_3`, `C = 3`, `S0 = 10^3`, so `eps = 3/100`.
The error gradient of the toy `beta` has entries at most `2/100`, so (H-C) holds there.
The `DP` is a made-up exact symplectic matrix. Results (exact, all theorems pass):

- `Lam_in` and `A_in` contain the exact true covector and the exact unit phase vector at all 27 sample points.
- Exact checks at the samples: `lambda f = 0`, `ds a = 0`, `dH a = 0`, `lambda a = 0`, and `Omega(a_raw, v) = lambda v` for
  the two basis vectors of `T S_E`.
- `Pi` is about `[0.25, 5.05]`: it excludes 0, and contains the exact pairing at all 729 sample pairs.
- Refusals, each tested: `eps` larger than `x_lo` (the x entry reaches 0); `S < S0`; a box outside `D`;
  a `c_3` range so wide that the verified solve cannot prove `G` invertible; a flow not transverse to the section.
- The verified solve itself: contains exact solutions of a perturbed 2x2 system; stops on a system with a
  singular member.
- The toy needed boxes of width 1/10 in `c_1`, `c_2` and 1/10 in `c_3`. With width 1/2 the interval
  dependency made `Pi` contain 0. That is the expected limit of naive interval arithmetic. It is not a failure of
  soundness, and shows that real use needs small boxes or Taylor models, as o4 section 3 says.

The symbolic part (Lemma 1) is proved by chemlean for `m = 2`. It is the same polynomial computation in
every dimension (a signed permutation `Omega_0` and dot products). I did not run it for `m = 4`.

## 7. Cost and what is not claimed

- Step 3 needs one exact `2m x 2m` inverse and two matrix products of intervals: `O(m^3)` rational operations
  per box. Rational sizes grow with the box width and with `S`. No bound on bit size is given here.
- The width of `Lam` is about `2 eps` per chart entry, plus the width of `x`, then amplified by `G^-1`.
  `eps = C S^(-1/2)` does not shrink with the box. So no completeness at fixed `S` (section 0, point 3).
- The Euclidean form of H-C is used only through its consequence for single partials. Using the ball directly
  would give a tighter box. Not done.
- Exponent. Note 39 section 2 also says the terminal slow variables change by `O(S^(-3/2))` in C^1. The
  estimate-1 exponent `-1/2` comes from the outer direction change. I use `-1/2` as stated in estimate 1.
  The sibling leaf may sharpen it. Then only `eps` in step 1 changes.

## 8. Smaller statements left

1. H-C: the explicit `(C, S0, D)` of note 39 estimate 1, derivative part, for the chosen chart
   (sibling leaf `r2-g8-o-n39-explicit-const`; norm differs, see Sources: use `C_chart = C kappa`).
2. H-chart: choose the transverse disk explicitly, and give `gamma`, `chi`, interval Jacobian, in the
   Cartesian Jacobi coordinates of the flow solver. Show that `E` and `x` can be coordinates of it.
3. J3 in dimension 8 as a chemlean theorem (shared with o4 J3).
4. J-rot: invariance of `beta` and a C^1 flow extension. A hand argument is in o4 section 4.
5. A tighter enclosure for the sign pair: Taylor models for `A_in` (the dependency in `pi` and the
   normalisation), or an exact `Omega`-dual formula that avoids the division by `ds f`.

## 9. Verdict

- Procedure LAMBOX is defined, finite and sound (Theorem L), under H-C, H-chart, J3, J-rot, J-M.
- The statement needed three corrections or additions (section 0): the chart and `chi`, the flow extension of
  `d(beta)`, and no completeness at fixed S.
- Status **proved-conditional**: not proved outright, because the chart, its Jacobian factor `kappa`, and the sibling's own `sorry`s remain.
- `--sorries` on the program lists five open items: H-C, H-chart, J3, J-rot, J-M. None is a step of the
  procedure's logic. `--sorries` on `general_theorem.chem.py` was not run (not asked).
