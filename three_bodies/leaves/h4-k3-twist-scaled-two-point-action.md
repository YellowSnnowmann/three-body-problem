# h4-k3-twist-scaled-two-point-action: the twist by a two-point generating function

Lemma `h4-k3-twist-scaled-two-point-action` (serves `k3-twist`, kind new-math, round 4).
Checks: [h4-k3-twist-scaled-two-point-action.chem.py](h4-k3-twist-scaled-two-point-action.chem.py).

**Status: proved-conditional.** The route is: instead of differentiating the long-period orbit
integral in the `psi` clock (N185-3, N185-4), build a **two-point generating function** on the
energy shell for the F-free averaged Hamiltonian, factor the singular Kepler action out exactly,
and read the return time `T` and the longitude increment `Delta lambda` off its first variation
as derivatives of one scalar. The scalar facts that carry the route are proved here: the
Poincare-Cartan first variation and its boundary identity (`the_first_variation_boundary_identity`),
the exact Kepler factoring (`the_circuit_action_splits_into_the_kepler_action_and_a_remainder`,
`the_angle_increment_is_the_circuit_time_over_the_action_cube_plus_the_tidal_part`), the
`O(p^4)` preservation from a scalar `O(p^4)` (`a_p4_scalar_correction_...`), the `d`-scaling of
`j`-derivatives (`the_j_derivative_gains_only_a_power_of_d_at_most_one`) and the two-chart
squeeze and shift. What is **not** derived here is the analytic core: the uniform-in-`d` `C^9`
bound on the reduced generating function (the named read **HJ-REG**), which is the *same*
estimate as N185-3 — whether a correction can carry a `1/W` (`xi^-1`) pole. So the lemma is
**proved conditional on five reads** (U-A, CHART, N185-3, N185-4, HJ-REG), and **nothing is
closed under the strict rule**.

**One-line answer to the posed question.** The two-point action is a *scalar* on the section. Its
first variation gives `T = dW/dE` and `Delta lambda = dW/dI` with no differentiation of a moving
section and no dropped `lambda`-endpoint term. The reduced action's integrand has **no `1/W`** —
the pole question is answered at the level of the one-form, not of the `psi`-integrand. Hence the
differentiated error is `O(p^4)` in the centred chart, and the `O(p^4/d)` is the physical chart
`t_B`, a chart artefact (sections 6 and 7). This agrees with the centred-chart leaves
[h4-k3-twist-centred-return-integral](h4-k3-twist-centred-return-integral.md) and
[h4-k3-twist-mixed-flow-divided-root](h4-k3-twist-mixed-flow-divided-root.md), on an independent
route.

## Sources, and joins made by reading

No program checks these joins.

* **Note 185** sections 1 to 4, (1) to (5). **Read** in this pass. The energy relation
  `E = -1/(2I^2) + rho B + U + F`, the definitions of `t = (I - I_inf)/p^2`, `D(t)`, `xi = W/q0`,
  and (5) are taken as written.
* **Note 183** sections 1 to 3. **Read.** I use the Hamiltonian (1), the frame `(f, g, m)`, the
  section `N = x f + y g`, `c = sigma p + O(p^2)`, `b = O(p^2)`, and the slow rates (2).
* **Note 95** section 1. **Read.** Definitions of `Psi`, `B`, `L`, `E`, `p`, `a_0`, `sigma`.
* **r3-k3-twist-N185-3-smooth-slow-flow**, **r3-k3-twist-N185-4-all-orders**,
  **r3-k3-twist-C8-centred-return-time**, **r3-k3-twist-chart-split**,
  **r3-k3-twist-frame-term**, **r3-k3-twist-band-recentering**: **read**. Their statements
  (the slow flow, the energy root, the two charts) are the neighbours this leaf reaches by a
  different route; nothing of theirs is used as an input.
* **Hamilton-Jacobi / Poincare-Cartan first variation and Jacobi's theorem**: textbook, **not
  looked up** in this pass; the proof of the boundary identity used here is written out in
  section 2 and the signs are verified on the pure Kepler case in section 5.
* **No paper is used. No float run is made.** No number in this leaf is a float.

Named sorries (all reads, stated in the program and listed by `--sorries`):

* **U-A** (read, note 185 (1), note 52 sections 1, 3, 4, through the N185-4 leaf): with `F`
  omitted, `U = -<Psi> + O(p^12 xi^3) = p^6 xi^3 u`, `u` smooth with `C^10` bounds free of `p`
  and `d` on a fixed complex tube through `xi = 0`; `U` has no inner longitude. This is the
  weight-3 seed.
* **CHART** (read, note 185 section 3): `q0 = p^2 H^2/K` and the frame `(f, g, m)` are smooth in
  the slow state while `|c| <= 1/2`; `q0 = 1 + O(p)`.
* **N185-3** (read, note 185 section 3): with `F` omitted the slow flow at fixed `psi` is `C^8`
  in the section data `(t, z)`, bounds free of `p` and `d`, through `xi = 0`.
* **N185-4** (read, note 185 (3)-(4)): `e = e0 + p^4 W^3 g`, `W = W0 (1 + p^4 W0^2 k)`, `g`, `k`
  `C^8`-bounded, free of `p` and `d`.
* **HJ-REG** (read; standard Hamilton-Jacobi made uniform): the F-free averaged return map has a
  two-point generating function `W(t, z; j)` that is `C^9` in the section data, uniformly in `p`
  and `d`, and its reduced part `Wred = W - I Dlambda - 2 pi J` has d-free `C^9` bounds.

## 0. Notation

Setting of note 185 section 4: `F` omitted unless said, `0 < p < p0`, `|E + 1/2| <= eta p^2`,
band `d <= t <= 6d`, `0 < d <= d0`, `j = t/d in [1,6]`. The phase space carries the Poincare
one-form

    alpha = I dlambda + alpha_out + alpha_frame.

`(I, lambda)` are the inner Kepler action-angle pair; `alpha_out = V.dY` is the outer Kepler
one-form; `alpha_frame` is the correction of the rotating frame `(f, g, m)`. `H0 = -1/(2I^2) +
rho B + U` is the F-free averaged Hamiltonian, with `B = |V|^2/2 - K/R`, `U = -<Psi>`. It has no
`lambda`: `U`, `B`, `rho` are `lambda`-free (note 185 (1)). `J` denotes the outer action variable,
`B = B(J)`. Mass constants: `rho K nu = gamma`, `a_0 = 3 nu/8`, `sigma = nu sqrt(K)/(2 gamma)`.
The section is near periapsis: `theta = 0` (alignment) or `theta = pi` (opposition); in both
`x^2 = 1` (note 183 section 2). `TP = 2 pi`.

Two section data sets appear: the **centred** `t = (I - I_inf)/p^2`, and the **physical**
`t_B = D_B = -rho B_phys/p^2`. They differ by the exact shift `D_B - D(t) = p^4 Theta` (note 185
(2), chart-split section 2).

## 1. The lemma, split

The lemma asks for five things. I keep them separate so each can be judged:

* **(A) Existence and uniqueness** of the nearby two-point boundary orbit after the scaling
  `t = d j`, uniformly for `j in [1,6]`, bounded `z`, and `d` down to zero, both sections included.
* **(B) Factoring** the exact Kepler action out of `W`, with the remainder `Wred` `C^9`-bounded
  free of `d`.
* **(C) The boundary identity** from the first variation, including the outer endpoint and frame
  terms and the `T dE` term.
* **(D) The derivation** of `T` and `Delta lambda` from `W` by the energy derivative and the
  inner-action Legendre transform.
* **(E) The Kepler sign check.**

(A) is where a naive statement is wrong: over **exactly one revolution in position variables** the
two-point Kepler problem is a **fold** at the apsidal line (a conjugate/caustic section), so a
plain implicit-function reading of "given two endpoints on the section, find the orbit" is
degenerate. The repair is to write the action in **action-angle (Delaunay) variables**, where the
F-free return map is `(lambda, J) -> (lambda + TP + O(p^4), J + O(p^4))`, a composition of maps
close to the identity torus translation; there the two-point orbit exists, is unique, and the
generating function is smooth. This is the correction to the naive wording, and it is why the
lemma says "the appropriate ... Legendre transform"; (A) is then the local inverse-function
statement in those variables. (B), (C), (E) are shown here. (D) is the standard Jacobi/Legendre
step, shown here. The one genuine analytic estimate is the d-free `C^9` bound in (B), which is
**HJ-REG** (the same estimate as N185-3).

## 2. The first variation and the boundary identity (C)

Let `Sigma_E = {H0 = E}` be the energy shell, `d alpha = omega` the symplectic form. Let
`gamma: [0,1] -> Sigma_E` be the F-free orbit segment from `x_0 = gamma(0)` to `x_1 = gamma(1)`,
and define the two-point action

    W(x_0, x_1; E) = int_gamma alpha.

**Theorem (Poincare-Cartan first variation; standard, verified on Kepler in section 5).** For a
smooth one-parameter family of segments with endpoints `x_0(s)`, `x_1(s)` and energies `E(s)`,

    d W/ds = <alpha(x_1), dx_1/ds> - <alpha(x_0), dx_0/ds> + T dE/ds + dW_frame/ds,      (2.1)

where `T` is the time of flight and `dW_frame` collects the frame one-form along the family.

*Proof.* On a Hamiltonian orbit `d alpha(X_H, .) = -dH`, so `iota_{X_H} omega = dH`. Varying
`gamma_s` writes `d/ds int alpha = int L_{partial_s} alpha = int (iota_{partial_s} d alpha +
d iota_{partial_s} alpha)`. The exact term integrates to the boundary `alpha|_{x_0}^{x_1}`. The
interior term is `-int dH(partial_s) = -(dH/ds) dt`-integral along the orbit. Splitting the
variation into the within-shell part (which fixes `E` and gives the two boundary terms) and the
`E`-part gives `+T dE/ds`, since the orbit is traversed at unit rate: `int_0^T ds = T`. The frame
one-form adds its own boundary contribution `dW_frame`. QED.

The scalar content `T dE = d W - boundary - dW_frame` is `the_first_variation_boundary_identity`
in chemlean. On the section the two endpoint covectors `alpha(x_0)`, `alpha(x_1)` are the section
data; the identity keeps them **exactly**, which is the point: no derivative is taken through a
moving section, and the `lambda`-endpoint contribution is the `Delta lambda` term below, not
dropped.

**Jacobi's theorem.** With `W` the characteristic function, fixing the orbit and varying `E`,

    T = dW/dE.                                                                        (2.2)

## 3. Factoring the Kepler action (B)

Write the section data as `(lambda, t, z)`. The inner angle advances by `Delta lambda` over the
circuit, `I` is constant on the F-free shell, and the outer angle advances by `TP` (one
revolution). Hence

    W = I Delta lambda + TP J + Wred,      Wred = W - I Delta lambda - TP J,          (3.1)

which is `the_circuit_action_splits_into_the_kepler_action_and_a_remainder`. The first two terms
are the **exact Kepler action**: a point on the energy shell advances the inner angle at the
Kepler rate `1/I^3` and the outer angle at the outer Kepler rate, and these integrate exactly.
Since `d lambda/dt = dH0/dI = 1/I^3 + dU/dI` and `I` is constant,

    Delta lambda = T/I^3 + delta lambda,      delta lambda = int_0^T (dU/dI) dt,       (3.2)

which is `the_angle_increment_is_the_circuit_time_over_the_action_cube_plus_the_tidal_part`.
`delta lambda` is the tidal part; by U-A, `dU/dI = p^4` times a `C^9`-bounded function, and over
the circuit `T ~ p^{-3}`, so `delta lambda = O(p)` absolute and `O(p^4)` relative to
`Delta lambda ~ p^{-3}`.

**The integrand has no `1/W`.** This is the answer to the pole question, at the level of `(3.2)`.
The integrand of `W` is `I (1/I^3 + dU/dI) + ... = 1/I^2 + I dU/dI + ...`. Every term is smooth
in the section data through `W = 0`: `I = I_inf + p^2 t` and `dU/dI = p^4 (u + xi-partial)`, both
bounded, and neither divides by `xi = W/q0`. In contrast the `psi`-clock time integrand is
`q0^(3/2)/(sqrt(K) p^3 W^2)` (C8-centred section 3.4), whose `1/W^2` is the outer clock — the
place where a correction could have carried a `1/W`. The action repackages the same orbit but the
`1/W^2` is absent, because `W = int alpha` and `alpha` is a smooth one-form. So the pole question
does **not** arise in this route; the reduced action is regular by construction.

**The `d`-free character.** `t = d j`; a `j`-derivative is `d` times a `t`-derivative, and
`d <= d0 <= 1`, so `d^k <= 1` for every order `k >= 1`
(`the_j_derivative_gains_only_a_power_of_d_at_most_one`). Thus a `d`-free `C^9` bound in the
**centred** `(t, z)` is a `d`-free `C^9` bound in the scaled `(j, z)`. `Wred` is a sum of
`d`-free-bounded pieces (`the_reduced_action_keeps_the_d_free_bound`).

## 4. What carries the `C^9` bound: HJ-REG (the analytic core)

**HJ-REG (read; not derived here).** The F-free averaged return map has a two-point generating
function `W(t, z; j)`, `C^9` in `(t, z)` with bounds free of `p` and `d`, and `Wred` from (3.1)
has `d`-free `C^9` bounds.

This is the one genuine analytic estimate, and it is exactly the content of N185-3 in the
generating-function language. Its proof is the standard Hamilton-Jacobi construction in Delaunay
variables, made uniform: the F-free field is the outer Kepler field plus the `O(p^6)` averaged
quadrupole `U`; the generating function is the action of a field that is a small `d`-free
perturbation of an integrable one, and the induction on derivatives is the mixed-rate Gronwall /
Faa di Bruno argument of N185-3 section 4 (its `FLOW`). Since the integrand has no `1/W`
(section 3), the induction keeps `d`-free constants, in the same way the weighted algebra of
[h4-k3-twist-centred-return-integral](h4-k3-twist-centred-return-integral.md) section 2 and
[h4-k3-twist-mixed-flow-divided-root](h4-k3-twist-mixed-flow-divided-root.md) section 3 keeps
them. **The one unresolved pivot is the same as there:** if a correction in U-A or N185-3
carried a `1/W`, HJ-REG would fail and the error would become `O(p^4/d)`. Note 185 section 3
asserts the absence ("division by the chi rate leaves a factor `xi` in every perturbation"), and
this leaf does not rederive its bracket estimates. So HJ-REG is a **read**, and the lemma is
conditional on it.

What HJ-REG **does** buy, unconditionally, is that the pole question is a property of the
one-form `alpha`, not of a `psi`-integrand: no operation in the action route manufactures a
negative `xi` power, because the only division is by `I` (`I >= 1/2`) and by the outer clock,
which is not formed.

## 5. Deriving T and Delta lambda, and the Kepler signs (D, E)

From (2.2) and (3.1), (3.2):

    T = dW/dE = dW_Kep/dE (1 + O(p^4)) = dW_Kep/dE + dWred/dE,                         (5.1)
    Delta lambda = dW/dI = TP + delta lambda,                                          (5.2)

where `dW_Kep/dE` is the exact Kepler period. Both are derivatives of the **same** scalar `W`, so
their `O(p^4)` errors are the derivatives of one `O(p^4)` correction; by
`a_p4_scalar_correction_to_the_generating_function_gives_a_p4_time_error`, a scalar `O(p^4)`
correction to `W` (with bounded derivative) gives a scalar `O(p^4)` relative correction to `T`.
The Legendre transform linking the two: `T = dW/dE` is the energy-conjugate, and `Delta lambda =
dW/dI` is the inner-action-conjugate; on the F-free shell `I` is exactly fixed, so `Delta lambda`
is `T/I^3 + delta lambda` from (3.2), consistent with `dW/dI` because
`dW_Kep/dI = TP = Delta lambda_Kep` and `T = I^3 Delta lambda` on the pure shell.

**Kepler signs (E), verified in chemlean.**

* **Inner Kepler.** `H = -1/(2I^2)`, `W = TP I`, `dW/dI = TP = Delta lambda > 0`,
  `dI/dE = I^3`, so `T = dW/dE = TP I^3 > 0`
  (`the_inner_kepler_action_gives_the_return_time`). Positive return time, positive angle
  increment; both from `+dW/d(.)`. ✓
* **Outer Kepler.** `B = |V|^2/2 - K/R`, `J = K u`, `u = (-2B)^{-1/2}`, `Wout = TP J`,
  `T = dWout/dB = TP K u^3`; then `T^2 K = TP^2 a^3` with `a = K u^2` — Kepler's third law
  (`the_outer_kepler_action_gives_keplers_third_law`). ✓

**Frame and chart terms (C).** The frame one-form `alpha_frame` contributes the frame angle per
circuit `IOm = -(3 pi nu/4) p^4 + O(p^5)` (frame-term (B)), absolute `O(p^4)`; against the
leading circuit action `~ p^{-3} d^{-3/2}` this is relative `p^7 d^{3/2} <= p^4`
(`the_frame_one_form_contributes_relative_order_p4`). The chart terms enter through `xi` and `q0`
in U-A/CHART, not through the one-form. So neither the frame nor the chart term adds a `p^3` or a
`p^4/d` (section 6).

## 6. The two charts: `O(p^4)` versus `O(p^4/d)`

The action `W` is a scalar on the **centred** section `(t, z)`. Its `j`-derivative is `d` times
its `t`-derivative (section 3), and `Wred` is a `d`-free `C^9` scalar, so the differentiated
error is `O(p^4)` with constants free of `p` and `d`, for every `0 < d <= d0`. This is the
centred chart, and it is exactly what H6 needs (down to `exp(-a/p^3)`).

The **physical** chart evaluates the same orbit at `t_B = D_B` instead of `t`. By the exact shift
(3.1 of chart-split), `t_B - t = p^4 Theta/D` with `Theta` of order one, so the relative shift
`x = p^4 Theta/D` is comparable to `p^4/d`
(`the_physical_chart_shift_is_p4_over_d_relative`). The twist responds through `(1 + x)^{3/2}`,
squeezed by `1 + (3/2) x <= (1+x)^{3/2} <= 1 + (3/2) x + (3/8) x^2`
(`the_ratio_of_the_twists_is_squeezed_by_three_halves_x`). So:

| Chart | difference of the action | differentiated error | `p^4/d` attained? |
|---|---|---|---|
| centred `t` (= note 185 (5), H6) | `Wred = O(p^4)` relative, `d`-free | `O(p^4)` | no |
| physical `t_B` | `D_B - D(t) = p^4 Theta` absolute | `(1+x)^{3/2} - 1 = O(p^4/d)` | yes |

The `O(p^4/d)` is a property of reading `W` at the wrong point, not a pole in `W`. Below
`d < p^4 theta_m/12` the physical band maps to centred `t < 0` (band-recentering (ii')), so the
`O(p^4/d)` form is vacuous over most of the H6 range; the action route's centred `O(p^4)` is the
one that reaches it. **This is the verdict: `O(p^4)` in the centred chart, with no `1/W`; the
`O(p^4/d)` is the physical chart, attained but a chart artefact.**

## 7. How this meets the named dependencies

* **N185-3, N185-4.** These are the `psi`-clock forms of the smooth slow flow and the energy
  root. Here they are the reads that make HJ-REG true; the action route does not use their
  formulas, only their content (the field is smooth and `d`-free through `W = 0`).
* **Centred return time.** `T = dW/dE` (5.1) is the centred return time; the `I^3` cancellation
  of C8-centred section 1 is automatic here, because `W_Kep = TP I + TP J` and `dW_Kep/dE` has no
  `I` prefactor once `E` is the outer variable (`the_outer_kepler_action_gives_keplers_third_law`).
* **Frame / chart terms.** Section 5, size `p^4` relative.
* **Every `d`-dependent derivative.** Section 3: `d` enters only through `t = d j` and through
  `W_f >= c d` (h63 step 3a), both taken in relative form; no operation produces `xi^-1`.

## 8. What is proved, what is conditional, what is open

| Item | Status |
|---|---|
| First variation / boundary identity (2.1) | proved here (standard, scalar content chemlean-checked) |
| Kepler factoring (3.1), angle-rate identity (3.2) | proved here (exact algebra, chemlean) |
| Kepler signs (inner and outer) | proved here (chemlean) |
| `d`-scaling of `j`-derivatives; `O(p^4)` preservation | proved here (chemlean) |
| Two-chart shift and squeeze | proved here (chemlean; uses chart-split's exact shift as a read) |
| Existence / uniqueness (A) | reduced to the inverse-function theorem in Delaunay variables (standard); not written out |
| `d`-free `C^9` bound on `Wred` (B) | **HJ-REG**: read, not derived. Same pivot as N185-3 (the `1/W` question) |
| U-A, CHART | read |

**Where this could still fail.** If a correction in U-A or N185-3 carried a `1/W`, HJ-REG fails
and the centred error becomes `O(p^4/d)`. The action route makes this a statement about the
one-form `alpha` (regular) rather than about a `psi`-integrand (which has `1/W^2`), so the
weighted-algebra seeds of the centred-chart leaves apply verbatim; but the bracket estimates of
note 185 section 3 are read, not rederived. The stages that remain genuinely unwritten are (A) and
HJ-REG.

**Strict closure: no.** Five reads (U-A, CHART, N185-3, N185-4, HJ-REG) remain, HJ-REG carries the
unresolved `1/W` pivot, and (A) is not written out. No H node is closed by this leaf. What it
adds is a second, independent route to the centred `O(p^4)` that does not differentiate the
long-period integral, and it locates the pole question in `alpha` rather than in the `psi`-clock.
It does **not** supply S, T2 or T3.

## 9. Checks run

`uv run chemlean three_bodies/leaves/h4-k3-twist-scaled-two-point-action.chem.py` prints
"not finished (12 theorems; resting 1 on sorry, 11 on assumptions)". No theorem failed.
`uv run chemlean --sorries` on the same file lists exactly U-A, CHART, N185-3, N185-4, HJ-REG.
The program checks scalar and polynomial identities and bounds only; it proves no dynamics. No
float run was made. As instructed I did not run the test suite, ruff, or `--sorries` on
`general_theorem.chem.py`; those belong to the final judge. Only this file and its program were
written.
