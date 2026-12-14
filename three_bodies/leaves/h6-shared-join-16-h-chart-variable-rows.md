# h6-shared-join-16-h-chart-variable-rows: the exterior-chart variable rows, proved once

Shared join **16** (type **J-coordinates**) of the H cluster. It closes, once, the read join that
[h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md) carries in its
section 2 table, in section 3 (test **L**), and in its "Joins made by reading" list: the exterior
chart's variable rows. In the notation of note 185 section 2, with `xi = 1/(p^2 R)`, `N = Y/R`,
`zeta = V/p` and `R_physical`, `xi_ph = 1/(p^2 R_physical)` the **physical** value before the
change,

    xi = xi_ph (1 + O(p^7 xi_ph^4)),      hence xi <= 2 xi_ph for small p;               (SS1)
    dzeta = O(p^7 xi^4),                  dxi = O(p^7 xi^5),                              (SS2, SS3)

with constants depending only on the masses, `xi_max` and the chart margins — in particular **free
of the band width `d`**. The task's three estimates are (SS1), (SS2) and (SS3); the companion row
`dN = O(p^7 xi^4)` is proved with them and recorded as (R3).

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is
shown below. There is no `sorry`, no join made only by reading, no open reduction and no missing
case. The proof rests on the standard analysis base A of section A.2 (holomorphic derivative bound,
and existence/displacement of a holomorphic ODE flow), which chemlean cannot check. By
[H-CLOSURE](H-CLOSURE.md) that is the same bar the consumer already records and the same analysis
base [h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md) (J-xi) names. No
chemlean rule is missing for this statement: it is a differential/analytic estimate, not a new rule
of proof. Hence `strict_closed = false`; the residual is A-Cauchy and A-flow.

## The shared statement

Fix positive masses and the exterior chart of note 52 section 1 in the scaling of note 185 section 2
(`Yt = p^2 Y`, `xi = 1/|Yt|`, `N = Yt/|Yt|`, `zeta = V/p`). Let `Phi` be the rotation-equivariant
near-identity canonical change built as the finite composition of the inner-Kepler averaging maps of
note 52 sections 2 to 4 (the **object** of note 185 section 2 / J-xi), applied to a point of the
fixed chart tube with `0 < xi_ph <= xi_max`, `xi_max` a fixed number. Write `(N, xi, zeta)` for its
coordinates after the change and `(N_ph, xi_ph, zeta_ph)` for its physical coordinates (the same
estimate holds for `Phi` and for `Phi^{-1}`; section D).

**SS.** There are constants `C_1, C_2, C_3`, depending only on the masses, `xi_max` and the fixed
chart margins, and a `p_0 > 0` free of `d`, such that for `0 < p <= p_0`

    |xi - xi_ph|     <= C_1 p^7 xi_ph^5,                                                      (R1)
    |zeta - zeta_ph| <= C_2 p^7 xi_ph^4,                                                      (R2)
    |N - N_ph|       <= C_3 p^7 xi_ph^4.                                                      (R3)

Consequently `xi = xi_ph(1 + O(p^7 xi_ph^4))`; and with `C_1 p^7 xi_max^4 <= 1/2` it gives
`xi_ph/2 <= xi <= 3 xi_ph/2`, in particular `xi <= 2 xi_ph`. These are the task's three estimates:
(SS1) the relative `xi` row, (SS2) `dzeta = O(p^7 xi^4)`, (SS3) `dxi = O(p^7 xi^5)`; (R1) gives
(SS1) and (SS3), (R2) gives (SS2). Since `xi/xi_ph in [1/2, 3/2]`, the right sides may be written
with `xi` in place of `xi_ph`, absorbing a fixed factor; the `N` row (R3) is proved with them as a
companion.

## Consumer

Only one consumer is listed in the task.

* **h4-k4-cnew-traverse-end-energy-tests** (h4-k4-cnew-traverse-end-energy-tests.md). **Read in
  full.** Its section 2 table uses `rho beta/p^2 = O(p^7 xi^4)` (the `dzeta`/`dxi` rows assembled
  into `beta = B_physical - B = p^2(zeta.dzeta + |dzeta|^2/2 - K dxi)`, where
  `B = p^2(|zeta|^2/2 - K xi)`); its section 3 test **(L)** uses `xi <= 2 xi_ph`; its "Joins made by
  reading" list records both as note 185 section 2 rows read via J-xi. The consumer's program
  `beta_over_p2_is_a_shift_of_zeta_and_xi` and `each_error_term_is_below_C_p4_xi3` are the
  arithmetic that consumes (SS2)-(SS3). Section E checks the instance: the chart is its chart, the
  physical point is its `xi_ph`, and the low-end theorem keeps `xi <= 2 xi_ph` as a hypothesis, so
  **no consumer statement changes**.

A sibling occurrence (not a task consumer): [CORE-H-k4-cnew](CORE-H-k4-cnew.md) and
[h4-k4-cnew-d-uniform-a1](h4-k4-cnew-d-uniform-a1.md) use the same rows through J-xi. This file does
not claim to close those occurrences; it closes the listed consumer's.

## Sources actually read

* [Note 185](../notes/185-b-shrinking-band.md) section 2. **Read in full** (sections 1 to 4 this
  pass; section 2 twice). The exterior chart, `xi = 1/(p^2 R)`, `N = Y/R`, `zeta = V/p`; the
  remainder sizes "The changes of `N, zeta, xi` are respectively `O(p^7 xi^4)`, `O(p^7 xi^4)`,
  `O(p^7 xi^5)` by the outer bracket, with the same estimates for the forward change";
  `D(t) = -rho B_physical/p^2 + O(p^4 xi^3)`; `R >= const p^-2`, hence `xi_max = O(1)`.
* [Note 52](../notes/52-b-averaging.md) sections 1 to 4. **Read.** The exterior chart and its
  Poisson brackets (section 1); the averaging primitive `A, chi` and the estimate (1) (section 2);
  the recursion and the halving (section 3); the `t^3` divisibility (sections 1, 4). Note 52 is the
  **definition** of the chart change and of its generators; its size estimates are re-derived in
  section C, not imported.
* [h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md) (J-xi) and its program.
  **Read in full** this pass. J-xi proves the same rows as parts (b), (c) of its statement by
  Lemma A and Lemma B'. This file is the dedicated shared statement for the consumer; it
  **re-derives** Lemma A and the generator majorant instead of citing J-xi, so J-xi is not a
  premise (see "Joins made by reading").
* [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md), **read in full**,
  and its program's `beta_over_p2_is_a_shift_of_zeta_and_xi`,
  `each_error_term_is_below_C_p4_xi3`; **read**.
* [h6-shared-join-14-h-cauchy-factor-two](h6-shared-join-14-h-cauchy-factor-two.md) and
  [h6-shared-join-13-h-symplectic-pullback-field](h6-shared-join-13-h-symplectic-pullback-field.md):
  **read** as the analysis-base and status precedents; not premises.
* [H-CLOSURE](H-CLOSURE.md): **read**, for the strict-closure rule.
* The language spec [language.md](../../../chemlean/docs/specs/language.md): **read**, before
  writing the companion program.
* Note 183 was **not** read this pass; it is not used: nothing below needs the normal form's mean or
  rotation invariance, only the chart and the size of the generators. No external paper; no float
  run.

## Joins made by reading (none)

No assertion of another leaf or note is a premise.

* The chart, its coordinates and its Poisson brackets are a **definition** (note 52 section 1),
  re-derived in section B.
* The change `Phi` is the note-52 composition of averaging maps: this is the **definition of the
  object** whose rows are asserted, exactly as J-xi records under "J-object". What the proof uses is
  the recursion's structure and the chart brackets; "that `Phi` is a normal form" is not used.
* The only inputs are A1 (Cauchy's derivative estimate for a holomorphic function on a fixed tube)
  and A2 (existence, canonicity and displacement of a holomorphic Hamiltonian flow), stated in
  section A.2 and not drawn from any leaf or note of this tree.
* J-xi states the same rows; it is **not** used as a premise. Sections C and D re-prove them, so the
  reader may compare but nothing rests on J-xi's text.

## A. The chart and the analysis base

### A.1 The chart and its brackets (definition, proved)

Write `Yt = p^2 Y` and `zeta = V/p`; on the outer factor the canonical bracket is
`{Yt_i, zeta_j} = (p/rho) delta_ij`, with `{Yt_i, Yt_j} = {zeta_i, zeta_j} = 0` (note 52 section 1;
`rho` the fixed mass factor there). Put `R = |Yt|`, `xi = 1/R`, `N = Yt/R`. Then `xi = 1/(p^2 R)`.
The inner factor and the outer factor are independent canonical factors of the Jacobi decomposition
(note 52 section 1), so every cross bracket between an inner coordinate and `(N, xi, zeta)` vanishes
exactly. This vanishing is used below; it is not an `O(p)` approximation.

**Lemma 1 (outer brackets).** With `|Yt| = 1/xi` and `N` the unit direction,

    {N_k, zeta_j} = (p/rho) xi (delta_kj - N_k N_j),
    {xi, zeta_j}  = -(p/rho) xi^2 N_j,
    {N_k, xi} = {N_k, N_j} = 0,        {zeta_k, zeta_j} = 0.                                   (1)

*Proof.* `xi = |Yt|^{-1}` gives `d xi/dYt_j = -xi^2 N_j`; `N_k = Yt_k/|Yt|` gives
`d N_k/dYt_j = xi(delta_kj - N_k N_j)`. Thus
`{xi, zeta_j} = sum_i (d xi/dYt_i){Yt_i, zeta_j} = (-xi^2 N_j)(p/rho)`, and
`{N_k, zeta_j} = xi (p/rho) delta_kj + Yt_k (-xi^2 N_j)(p/rho)
= (p/rho) xi (delta_kj - N_k N_j)`. The remaining brackets vanish because `N`, `xi` are functions of
`Yt` and `zeta` components commute. ∎

The physical value of the same coordinate at a point before the change is written `xi_ph`; nothing
in the chart singles out the changed point, so (1) holds at every point of the tube with its own
`xi`.

### A.2 The analysis base (stated, not read)

**A1 (Cauchy derivative bound).** Let `f` be holomorphic on a polydisc of polyradius `r` about a
point `w` of the fixed chart tube. Then `|partial_i f(w)| <= sup |f| / r_i`, and on a fixed tube
whose margin is `delta_0` a first derivative costs at most `C_0/delta_0` in sup norm, `C_0` fixed.
This is Cauchy's integral formula; it is the one irreducible analytic input (as in J-xi and
[h6-shared-join-5-h-cauchy-estimate](h6-shared-join-5-h-cauchy-estimate.md)).

**A2 (holomorphic Hamiltonian flow).** Let `X_G` be the Hamiltonian field of a holomorphic `G` on
the tube, with `sup |X_G| <= delta_0/2`. Then its flow `Phi_v = exp(X_G)` exists and is holomorphic
and canonical for `|v| <= 1`, preserves `{xi = 0}` when `G` is `xi^3`-divisible, obeys the group law,
and on that interval displaces every point by at most `sup |X_G| <= delta_0/2`. This is
Picard–Lindelöf plus the variational equation and a Gronwall displacement bound; it is the kind of
statement chemlean's `gronwall`/`reaches` bonds describe, recorded here rather than encoded.

Both A1 and A2 are standard analysis, stated precisely; neither is a claim of this tree. The
constants in A1, A2 are fixed chart numbers, free of `d`, because `d` is a width in the inner action
`t = (I - I_inf)/p^2` and does not enter the exterior chart (note 52 section 1; J-xi section 1).

## B. The change and its generators (definition and structure)

### B.1 The first perturbation is `p^6 xi^3` times a bounded coefficient

The tidal potential is `Psi = gamma(alpha/|Y - beta q| + beta/|Y + alpha q|)` with
`alpha + beta = 1`. Expanding for `r = |q| < R`,

    Psi = (gamma/R) sum_{n>=0} (r/R)^n P_n(cos) [alpha beta^n + beta (-alpha)^n].

The `n = 0` coefficient is `alpha + beta = 1` (the monopole, `lambda`-independent, in the Kepler
term); the `n = 1` coefficient is `alpha beta - beta alpha = 0` (the dipole vanishes, the pair centre
of mass is fixed); the first surviving term is `n = 2`, of coefficient `alpha beta`. Hence

    Psi_osc = gamma alpha beta (r/R)^2 P_2(cos) + O((r/R)^3)
            = p^6 xi^3 psi,      psi := gamma alpha beta r^2 P_2(cos) + O(r^3 p^2 xi),         (2)

since `1/R^3 = (p^2 xi)^3 = p^6 xi^3`. On the chart tube `r` is bounded (note 185 section 2) and
`xi <= xi_max`, so `psi` and its first two derivatives are bounded by a constant `M_psi` depending
only on the masses, `xi_max` and the chart. The first perturbation is `D_1 = -rho Psi_osc = xi^3 d_1`
with `d_1 = -rho p^6 psi`, so `||d_1||_{C^1} <= M_1 p^6` with `M_1 = rho M_psi`, free of `d`.

### B.2 Everything stays `xi^3`-divisible

Let `A` be the inner-`lambda` average and `S` the zero-mean primitive, `{E_0, S F} = -F` (note 52
section 2; `S` integrates in `lambda` and touches no outer variable). Let `V` be the holomorphic
functions on the fixed tube divisible by `xi^3`, with norm `||F||_V = ||F/xi^3||_{C^1}` (the factors
`xi^3` are carried by `V`, never divided out). The following maps preserve `V` with operator norms
bounded by fixed chart constants:

1. `A` and `S`, because they act on inner variables only and commute with `xi^3`;
2. `F = xi^3 f |-> {rho B, F}`, because `X_{rho B}` has components
   `{zeta_j, rho B} = -p^3 K xi^2 N_j`, `{N_k, rho B} = p^3 xi(zeta_k - N_k(N.zeta))`,
   `{xi, rho B} = -p^3 xi^2 (N.zeta)`, all `O(p^3)` on the tube (using (1)), and
   `d(xi^3)(X_{rho B}) = 3 xi^2 (-p^3 xi^2 (N.zeta)) = -3 p^3 xi^4 (N.zeta)`, so
   `{rho B, xi^3 f} = xi^3 l` with `||l||_{C^1} <= C_* p^3 ||f||_{C^1}` (the finitely many
   derivatives of `f` that occur cost fixed powers of the fixed margin `delta_0` by A1);
3. a bracket of two `V`-functions, `{xi^3 f, xi^3 g} = xi^3(xi^3 {f,g} + ...)`, with a fixed
   constant (again finitely many derivatives, A1);
4. pullback by a flow of a `xi^3`-divisible generator: the flow preserves `{xi = 0}` (A2), so
   `xi o Phi_v = xi . a` with `a` holomorphic and `a(0) = 1`; the divisibility (not the size of
   `a`) is what is needed here. The size `a = 1 + O(p^7 xi_max^4)` is (SS1), proved later, not
   used here.

This is the structural statement `G_j = xi^3 g_j` for every generator. It is the definition of the
generators plus the divisibility of (2); no normal-form or mean statement is used.

### B.3 The generator coefficients sum to `O(p^6)`

The change is `Phi = Phi_m o ... o Phi_1`, `Phi_j = exp(X_{G_j})`, `G_j = xi^3 g_j`. By the
**definition** of the note-52 construction, the running perturbation `D_j = xi^3 d_j` with
`chi_j = G_j = S(D_j - A D_j)` obeys the recursion

    D_{j+1} = (P^{(j)} - 1)(rho B + Z_j) + (P^{(j)} - 1) D_j
              - int_0^1 (P^{(j)}_v - 1)(D_j - A D_j) dv,                                        (3)

where `P^{(j)}` is pullback by the flow of `chi_j` and `P^{(j)}_v` by its time-`v` flow. By A2,
`(P - 1)Q = int_0^1 {Q, chi_j}(Phi_s) ds`, so the leading term is
`(P^{(j)} - 1)(rho B) = {rho B, chi_j} + O(||chi_j||_V^2)`, and B.2 item 2 gives
`{rho B, chi_j} = xi^3 l_j` with `||l_j||_{C^1} <= C_* p^3 ||h_j||_{C^1}`. The remaining terms of (3)
are the quadratic `O(||chi_j||_V ||D_j||_V)` (and `Z_j` is `O(p^6)`, accumulated; its bracket with
`chi_j` is likewise quadratic), so for `p <= p_0`

    ||g_{j+1}||_{C^1} <= C_* p^3 ||g_j||_{C^1}.                                                  (4)

With `q = C_* p^3 <= 1/2` (shrink `p_0` once),

    sum_{j>=1} ||g_j||_{C^1} <= ||g_1||_{C^1}/(1 - q) <= 2 M_1 p^6 =: C_g p^6.                   (5)

No `d` and no step count enters: the tube is fixed and (5) is a geometric sum. (This is the
halving/majorant content of note 52 section 3 and J-xi Lemma B', re-derived; the ratio `p^3` is the
field size `m(rho B) = O(p^3)` computed in B.2.)

## C. The one-step expansion (Lemma A, unconditional)

**Lemma A.** Let `G = xi^3 g` on the chart, `Phi_v = exp(X_G)` its flow for `|v| <= 1` (A2), and
suppose `C_A ||g||_{C^1} p xi_max^4 <= 1/2`. Then at a tube point with value `xi`,

    |Delta zeta| <= C_A ||g||_{C^1} p xi^4,    |Delta N| <= C_A ||g||_{C^1} p xi^4,
    |Delta xi|   <= C_A ||g||_{C^1} p xi^5,                                              (6)

and inner entries move by `O(||g||_{C^1} xi^3)`. `C_A` is a fixed chart constant.

*Proof.* Differentiate along the flow: `d/dv(z_i o Phi_v) = {z_i, G}(Phi_v)`, so
`Delta z_i = int_0^v {z_i, G}(Phi_s) ds`. Expand the brackets with (1) and `G = xi^3 g`:

* `zeta_j`: `{zeta_j, G} = -(p/rho) partial_{Yt_j} G`. Now
  `partial_{Yt_j}(xi^3 g) = xi^3 partial_{Yt_j} g + g partial_{Yt_j}(xi^3)`, and
  `partial_{Yt_j}(xi^3) = 3 xi^2 (-xi^2 N_j) = -3 xi^4 N_j`, while
  `partial_{Yt_j} g = partial_xi g (-xi^2 N_j) + sum_k partial_{N_k} g . xi(delta_kj - N_k N_j)
  + O(inner) = O(xi ||g||_{C^1})`. Hence `partial_{Yt} G = O(xi^4 ||g||_{C^1})` and
  `{zeta_j, G} = O(p xi^4 ||g||_{C^1})`. Both terms — the prefactor derivative and the `dN/dYt = O(xi)`
  factor — carry `xi^4`; neither may be dropped.
* `N_k`: `{N_k, G} = (p/rho) xi (delta - N N)_{kj} partial_{zeta_j} G`, and
  `partial_zeta G = xi^3 partial_zeta g = O(xi^3 ||g||)`, so `{N_k, G} = O(p xi^4 ||g||)`.
* `xi`: `{xi, G} = -(p/rho) xi^2 N_j partial_{zeta_j} G = O(p xi^5 ||g||)`.
* inner: only inner brackets contribute (cross brackets vanish by A.1) and
  `partial_inner G = xi^3 partial_inner g`, giving `O(xi^3 ||g||)`.

Along the flow, `d/ds xi(Phi_s) = {xi, G}(Phi_s) = O(||g|| p xi(Phi_s)^5)`; over `|s| <= 1` and with
`C_A ||g|| p xi_max^4 <= 1/2` this keeps `xi(Phi_s)` within a factor `2` of `xi`, so
`xi(Phi_s)^k <= 2^k xi^k` for `k = 3,4,5` and each bracket above is bounded at the running point by a
fixed multiple of its value at `xi`. Integrating over `|v| <= 1` gives (6), with `C_A` absorbing
`rho`, `xi_max` and the tube constants. ∎

## D. The three rows

**Theorem (SS).** On the fixed chart tube the change `Phi` of section B satisfies (R1)-(R3) with
constants `C_1, C_2, C_3` free of `d`.

*Proof.* Let `w_0` be the start point (`xi_ph` its physical value) and `w_j = Phi_j(w_{j-1})` the
point after step `j`, so `Phi(w_0) = w_m`. Apply Lemma A to step `j` with `g = g_j` at `w_{j-1}`:

    |Delta zeta^{(j)}| <= C_A ||g_j|| p xi(w_{j-1})^4,   |Delta xi^{(j)}| <= C_A ||g_j|| p xi(w_{j-1})^5.

**Induction on the running `xi`.** For `j = 0`, `xi(w_0) = xi_ph <= 2 xi_ph`. Suppose
`xi(w_{i}) <= 2 xi_ph` for `i < j`. Then every increment is bounded by the value at its own start,
which is at most `2 xi_ph`, so

    |Delta xi^{(i)}| <= C_A ||g_i|| p (2 xi_ph)^5 = 2^5 C_A ||g_i|| p xi_ph^5.

Summing over `i <= j` with (5), the total running change is at most `K p^7 xi_ph^5` with
`K = 2^5 C_A C_g`, hence at most `K p^7 xi_max^4 . xi_ph` (since `xi_ph <= xi_max`). Shrink `p_0`
once so that `K p_0^7 xi_max^4 <= 1/2`; then `|xi(w_j) - xi_ph| <= xi_ph/2`, which gives
`xi(w_j) <= 3 xi_ph/2 <= 2 xi_ph` and closes the induction, and also gives (R1) for every `j` (in
particular for `j = m`):

    |xi - xi_ph| <= K p^7 xi_ph^5 = C_1 p^7 xi_ph^5.

**The other rows.** With `xi(w_{j-1}) <= 2 xi_ph` throughout,

    |zeta - zeta_ph| <= sum_j C_A ||g_j|| p (2 xi_ph)^4 <= 2^4 C_A C_g p^7 xi_ph^4 = C_2 p^7 xi_ph^4,

and identically for `|N - N_ph|` with `C_3 = C_2`. This is (R2), (R3), and with the display above
(R1); the task's (SS1)-(SS3) follow.

**Both directions.** `Phi^{-1}` is the reversed composition of the flows of `-G_m, ..., -G_1`, and
each `-G_j = xi^3(-g_j)` has the same `C^1` norm, so the same induction applies. Hence (R1)-(R3)
hold whether the "changed" point is `Phi(w_0)` or `Phi^{-1}(w_0)`; in particular `xi <= 2 xi_ph`
and `xi_ph <= 2 xi`.

Finally, `xi = xi_ph + (xi - xi_ph)` with `|xi - xi_ph| <= C_1 p^7 xi_ph^5 <= (C_1 p^7 xi_max^4)
xi_ph <= xi_ph/2`, so `xi_ph/2 <= xi <= 3 xi_ph/2`, and `xi <= 2 xi_ph`. ∎

**Corollary (SS1).** With `p_0` shrunk so that `C_1 p_0^7 xi_max^4 <= 1/2`, `xi = xi_ph(1 + O(p^7
xi_ph^4))` and `xi <= 2 xi_ph` on the whole tube. The constants and `p_0` are free of `d`.

## E. The consumer's instance, checked

Take the setting of [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md).

1. **Chart and point.** Its `xi = 1/(p^2 R)`, `N = Y/R`, `zeta = V/p` are the chart of section A.1;
   its physical point has `xi_ph = 1/(p^2 R_physical)`. Its tube is the fixed chart tube with
   `xi <= xi_max = O(1)` (note 185 section 2, `R >= const p^-2`). So the hypotheses of SS hold.
2. **Test (L).** Section 3 of the consumer takes a physical point with `rho K xi_ph <= d` and uses
   `xi <= 2 xi_ph` to bound `A xi^3 <= (rho K/4)(2 xi_ph)`. The corollary supplies exactly this,
   with `p_0` free of `d`; the low-end theorem keeps `xi <= 2 xi_ph` as a **hypothesis**, so its
   statement is unchanged.
3. **The energy row.** Its `beta = B_physical - B = p^2(zeta.dzeta + |dzeta|^2/2 - K dxi)` with
   `|zeta| <= Z` bounded. By (R2) and (R1), `|dzeta| <= C_2 p^7 xi_ph^4` and
   `|dxi| <= C_1 p^7 xi_ph^5`; since `xi <= 2 xi_ph` and `xi <= xi_max`, both are `O(p^7 xi^4)`
   after absorbing fixed factors. Then `|beta|/p^2 <= Z C_2 p^7 xi^4 + (C_2 p^7 xi^4)^2/2 +
   K C_1 p^7 xi^5 <= C_beta p^7 xi^4` for small `p` (the middle term is `O(p^14 xi^8) <= O(p^7
   xi^4)` when `p^7 xi^4 <= 1`). This is the consumer's table entry `rho beta/p^2 = O(p^7 xi^4)`.
4. **No statement changes.** The consumer's section 2 table, section 3 test (L), and the four named
   inputs are unchanged; only the provenance of the rows moves from "note 185 section 2 read via
   J-xi" to this shared join.

## F. What is proved, and the exact blocker to strict closure

* **Proved, every step shown:** the chart brackets (1); the multipole weight (2); the `xi^3`
  divisibility of B.2; the generator recursion ratio (4) and geometric sum (5); the one-step
  expansion Lemma A; and the three rows (Theorem SS) with the corollary `xi <= 2 xi_ph`. Every case
  `0 < xi_ph <= xi_max` is covered, both directions of the change are covered, and no constant
  depends on `d`.
* **No `sorry`.** The companion program lists none.
* **No join made by reading.** The chart and the change are definitions; J-xi is not a premise; no
  note assertion is used as a black box.
* **No open reduction.** The proof is not reduced to another obligation.
* **The exact blocker to `strict_closed`:** A1 (Cauchy's derivative estimate) and A2 (the
  holomorphic flow: existence, canonicity, displacement) are analytic facts chemlean cannot check.
  This is the same bar [H-CLOSURE](H-CLOSURE.md) applies to J-xi and to the shared-join 5, 13, 14
  files. No chemlean rule is needed for *this* statement — it is a differential estimate, not a new
  rule of proof — so no chemlean PR is proposed. The right status is `proved` with
  `strict_closed = false`, and the residual is A1-A2.

## G. Checks

The companion program
[h6-shared-join-16-h-chart-variable-rows.chem.py](h6-shared-join-16-h-chart-variable-rows.chem.py)
checks only finite exact algebra:

* the quadrupole weight `1/R^3 = p^6 xi^3` from `xi p^2 R = 1`;
* the weight bookkeeping `p^6 . p . xi^4 = p^7 xi^4` and `p^6 . p . xi^5 = p^7 xi^5`, and
  `d(xi^3)/dYt` has weight `xi^4`;
* the relative row `(p^7 xi^5)/xi = p^7 xi^4`;
* the implication `q <= 1/2 => 1 + q <= 2` and `1 - q >= 1/2` (the `xi <= 2 xi_ph` factor);
* the geometric sum `1/(1-q) <= 2` for `0 <= q <= 1/2`;
* the outer-energy shift `|z dz + dz^2/2 - K dxi| <= (Z + 1 + K) a` when `|dz| <= a <= 1`,
  `|dxi| <= a`.

It does not check the analytic inequalities of A1/A2 or the recursion (4); those are the hand proof.

Exact commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-16-h-chart-variable-rows.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-16-h-chart-variable-rows.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-16-h-chart-variable-rows.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-16-h-chart-variable-rows.chem.py

No float run is made. `--sorries` on `general_theorem.chem.py` was not run: this leaf edits no file
that program imports. Only the two files named in the task were written; no other file was edited
and nothing was committed.
