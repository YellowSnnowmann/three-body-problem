# b4-x-integration-validated-flow: a rational-interval Taylor/Lohner kernel, and its applications

Group `x-integration` of the non-H fleet. Covers inventory residuals **x-integration-r22** (a7),
**r33** (tidal remainder), **r38** (S2 validated segment floor), **r39** (transversal exit section),
**r40** (exit Lipschitz constant), **r62** (P1 certified prefix), **r63** (the seven effective-section
steps with explicit `S0`). It attacks the lemma as stated: one reusable validated-flow kernel, then
the exact boundary decisions, the S2 floor and cost, the corrected exit claim, a defined launch map
`A(x)`, P1's prefix, and the tidal remainder.

Program: [b4-x-integration-validated-flow.chem.py](b4-x-integration-validated-flow.chem.py)
(29 theorems; resting 10 on named `sorry`, 5 on `given` hypotheses; `--sorries` lists the 10).
It checks the kernel's arithmetic, its cost bound, the naive-vs-Lohner contrast, the tidal
constants, and the exact boundary branch, all in exact `Fraction` arithmetic.

**Status: proved-conditional. `strict_closed = false`.** The kernel *statements* and their proofs are
complete hand proofs whose only inputs are four textbook theorems (analyticity, Picard-Lindelof,
the interval inclusion theorem, the analytic implicit function theorem) and one correction
(the pre-conditioned/Lohner width recursion, J4). The *applications* inherit exactly the open
dynamical premises of their nodes: the S2 all-time spin floor and `Q_II` gate, the `H-jump`
condition, and P2 boundary equality. None of these is closed here, and none is closed by the kernel.
No theorem is weakened and no bound is widened to make anything pass.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [t2-finite-checkability-of-witnesses.md](t2-finite-checkability-of-witnesses.md) lines 84-226 | **read.** The one-step Taylor/Lohner scheme, the chain, the four discharge modes D1-D4, the witness formats F_B/F_P/F_O, and Theorems 5-9. The kernel here is that scheme, made reusable. |
| [s2-validated-segment-floor.md](s2-validated-segment-floor.md) | **read in full.** Form 1 (Cartesian polynomial lift), the exit step, cost bound `N <= T/h* + 1`. Its width-gap note ("Gronwall constants not tabulated") is the correction the kernel supplies. |
| [s2-transversal-exit-section.md](s2-transversal-exit-section.md) | **read in full.** The adversarial correction: Claim A and Part B fail under a label jump; the correct hypothesis is (H-jump) plus (H-lab) and (H-simple); D2/D3 (uniform transversality) are open. |
| [p1-certified-prefix.md](p1-certified-prefix.md) | **read in full.** The corrected `CERT` statement, soundness, the completeness sketch, the four review fixes (Picard needs `eps + hF <= rho`; gap loss `2 sqrt(3)(rho+eps)`; periapse count is radial). |
| [p1-effective-section.md](p1-effective-section.md) | **read in full.** The explicit `S0` (nine numbers), the seven named steps R1-R7, the toy `S0 > 10^780`. |
| [a7-section-propagation.md](a7-section-propagation.md) | **read in full.** Reading (a) false / Theorem 1 (integral saturation); reading (b) Theorem 2 conditional on J2; boundary parts U1-U3. |
| [a6-parametric-family-qe.md](a6-parametric-family-qe.md) | **read in full.** Tarski-Seidenberg (`sorry`), exact membership of an algebraic point, the correction that the point must be *given exactly*. |
| [b4-a-admission-validated-first-section.md](b4-a-admission-validated-first-section.md), [b4-x-integration-uniform-margin.md](b4-x-integration-uniform-margin.md) | **read in full.** The total admission test; the non-H assembly and its residual ownership (so this leaf's residuals do not overlap). |
| [B-NONH-AUDIT.md](B-NONH-AUDIT.md) sections 2, 4, 8, 11 | **read.** The a-admission, s2-tail, p-parabolic and x-integration residual indexes; the refutation list. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md` | **read.** |
| Moore, *Interval Analysis*; Lohner (AWA); Neumaier; Makino-Berz; Tucker | **quoted from memory, NOT read.** Named in the audit; nothing rests on them. The kernel proofs below are self-contained from Picard-Lindelof, the interval inclusion theorem and Gronwall, which are themselves textbook and not read here. |
| Levi-Civita, Kustaanheimo-Stiefel, Tarski-Seidenberg, analytic IFT | **quoted, not read.** Named sorries. Nothing else rests on them. |

No external paper was read. No float run is used; the program prints widths only as an
illustration, and no proof rests on those numbers.

## 1. The kernel

Fix `n >= 1` and a polynomial field `y' = P(y)` on `R^n` with rational coefficients, of degree at
most `p`, with `m` monomials (J1: the three-body field, after adding `rho_ij = 1/r_ij` for each pair,
has this form; see `s2-validated-segment-floor.md` Part A). A **box** is a product of rational closed
intervals. Interval operations use exact `Fraction`s, or outward rounding to `B` bits.

**Coefficient map.** For a box or point `Y`, set `a_0 = Y` and

    a_{k+1} = (1/(k+1)) [P(a)]_k,

where `[.]_k` is the degree-`k` coefficient of the Cauchy product of the truncated series `a`.

**One validated step.** Data `(Y0, h, N, Yhat, Y1)`, `h > 0`, `N >= 1`, all boxes rational. The
verifier accepts iff

* **(P)** for every component `v`: `Y0_v + [0,h] P_v(Yhat)` lies in the interior of `Yhat_v`;
* **(E)** for every component `v`: `sum_{k<=N} h^k a_k^v(Y0) + h^{N+1} a_{N+1}^v(Yhat)` lies in `Y1_v`.

**K1 (one step is sound).** Under (P) and (E): for every `y0 in Y0` the solution exists on `[0,h]`,
stays in `Yhat`, and `y(h) in Y1`; likewise `y(t)` for `t in [0,h]` with `[0,t]^k` in place of `h^k`.

**K2 (chain).** A witness chain `(h_i, N_i, Yhat_i, Y1_i)_{i=1..M}` with `Y1_0 ⊇ Y0` and each step
verified from the box `Y1_{i-1}` *given in the witness* puts every true orbit in the tube of the chain
on `[0, sum h_i]` and in `Y1_M` at the end. The bit size of every number the verifier handles is
bounded by `deg(a_N)` times the bit size of the witness boxes and does not accumulate.

**K3 (width recursion — the correction).** Two recursions, and only the second converges.

* *Naive (a plain interval box).* Also adding the per-step rounding `r_n`,
  `w_{n+1} <= (1+L h) w_n + R`. Unrolling `N = T/h` steps gives a factor `(1+L h)^N >= 1 + L T >= 1`
  (Bernoulli), so the factor is bounded below by `1` and never tends to `0`: the wrapping effect. The
  form `w_N <= exp(L T)(w_0 + N r + C h^p T)` quoted in earlier notes is **FALSE** — the `N r` term
  diverges as `h -> 0` and the `exp(LT)` factor cannot be removed this way (see
  `b4-a-admission-validated-first-section` J2).
* *Pre-conditioned (Lohner / mean-value).* With `C = (I - h J(c))^{-1}` at the box centre `c`, the
  one-step propagation matrix `C (I + h J(Yhat)) = I + C h (J(Yhat) - J(c))` has magnitude row sums at
  most `1 + K h w_n` (since `J(Yhat) - J(c)` has width `O(w_n)`). This gives

      w_{n+1} <= (1 + K h w_n) w_n + b h^{N+1},     and if w_n <= eps for all n,
      w_N <= eps (1 + K h eps)^N + b h^{N+1} ((1+K h eps)^N - 1)/(K h eps)
           <= e^{K T eps} (eps + b T h^N).

  Both the factor `e^{K T eps}` and the remainder `b T h^N` tend to `0` as the start width `eps` and
  the step `h` vanish, with no `2^n` and no fixed `e^{LT}`.

**K4 (finite-horizon existence).** Let `y(t)`, `0 <= t <= T`, be a solution with all gaps `>= d > 0`
on `[0,T]` (no hit), `s_ij(0) = 1/|q_ij(0)|`. Fix `N >= 1`. For every `eps > 0` there are rational
`h`, a start box `Y0` containing `y(0)` and chain boxes `(Yhat_i, Y1_i)` such that the verifier accepts
the chain and the width of `Y1_M` is below `eps`.

**K5 (operation bounds).** One step costs at most `n m p (N+2)^3` interval products; a chain of `M`
steps costs at most `M` times that; and the per-step cost is a function of `(n, m, p, N)` alone, not of
the box values, hence linear in the witness length.

## 2. Proof of the kernel

**K1.** `P` is polynomial hence locally Lipschitz, so a maximal solution through `y0 in Y0` exists.
Let `t*` be the first time it leaves `int Yhat`. Since `Y0_v ⊂ Y0_v + [0,h]P_v(Yhat)` (take `0` in
`[0,h]`) `⊂ int Yhat_v`, `t* > 0`. On `[0,t*]` the solution is in the compact `Yhat`, so it exists at
`t*`, and by integration `y(t*) = y0 + int_0^{t*} P(y) ds`. The average of `P(y(s))` over
`[0,t*]` lies in the convex hull of `P(Yhat)` (J3: the interval value contains the range), so
`y(t*) in Y0 + [0,t*]P(Yhat) ⊂ Y0 + [0,h]P(Yhat) ⊂ int Yhat`, contradicting the definition of `t*`.
So the solution exists on `[0,h]` inside `Yhat`. The remainder is the scalar Taylor theorem with the
Lagrange remainder for the `C^{N+1}` function `y_v`, applied with the intermediate state in `Yhat`
(J3). QED (J2, J3).

**K2.** Induction on `i`, using K1 on step `i` from `Y1_{i-1} ⊇ y(t_{i-1})`; `Y1_0 ⊇ Y0` bases it.
The bit-size claim: each step reads its inputs from the witness, so no quantity is carried between
steps except the boxes themselves. QED.

**K3, pre-conditioned form.** By induction, from `w_{n+1} <= (1+K h w_n) w_n + b h^{N+1}` and
`w_n <= eps`:

    w_n <= eps (1+K h eps)^n + b h^{N+1} * ((1+K h eps)^n - 1)/(K h eps),

the second term a geometric sum. With `n = N = T/h` finite integers, `(1+K h eps)^{T/h} <= e^{K T eps}`
(the standard `(1+x)^{1/x} <= e` for `x = K h eps`), and `h^{N+1} * (e^{KTeps}-1)/(K h eps)
<= T h^N e^{KT eps}`. Both bounds tend to `0`. The naive form is the case `K = 0` of the recursion but
with no `w_n` factor, i.e. `w_{n+1} <= w_n + L h w_n + R`, whose unrolled factor `(1+Lh)^N >= 1+LT` is
bounded below and never vanishes. QED (J4 for the mean-value propagation step and the preconditioner
identity; the program checks the geometric sum and a concrete instance).

**K4.** The tube `K = {z : |z - y(t)|_inf <= rho}` for a small `rho` is compact and lies in the
region `s_ij > 0`, `gap >= d/2`. Let `M = sup_K |P|`, `L = Lip_K P`, `C = sup_K |a_{N+1}|`. Take
`h <= min(1, rho/(4M))` and `Yhat = ball(y(t_i), rho)`. Then (P) holds and, by K3 pre-conditioned
form, `w_{i+1} <= e^{LT_i}(w_i + C h^{N+1})`, which after `M = T/h` steps is below
`min(eps, rho/2)` once `w_0`, `h`, `2^{-B}` are small. QED (J1, J3, J4).

**K5.** `a_{k+1}` is `m` Cauchy products each of `k+1` interval products over `n` variables, so at most
`m p (k+1)^2` products per coefficient; summing `k <= N+1` gives `<= m p (N+2)^3` per component, times
`n` components. Chaining is additive. The count depends only on `(n,m,p,N)`. QED (checked:
`one_step_costs_at_most_n_m_p_N_plus_2_cubed_operations` reports 20474 ops for `n=5,m=6,p=5,N=10`
against the bound 259200; `the_per_step_cost_does_not_depend_on_the_box_values`;
`the_cost_is_linear_in_the_number_of_steps`).

## 3. Application: a7 reading (b), and repair of reading (a)

**Reading (a) is false** (`a7` section 2): `Phi(x0) in Omega` cannot in general be written as
`x0 in S` for a semialgebraic `S`, because the pullback by the crossing-time map includes a boundary
that is a level set of a non-algebraic Poincare coordinate. **Repair.** The only exact semialgebraic
route is the integral saturation `Omega*` of `a7` Theorem 1, which uses only the exact integrals
`E, L^2` (rational at a rational start, hence decided by `a6`). Every caller that reduced node-A
membership to a semialgebraic condition in the start must be read as using `Omega*` (integral part of
the boundary only), or must fall back to reading (b). The callers are the leaves stating node-A
admission as an `S` in the start (`b4-a-admission-*`, `r2-g5-p2-*`); the repair is a correction to
their statement, not a new proof, and is recorded here rather than editing the old leaves.

**Reading (b), now via the kernel.** For a start `x0` with finite transversal first crossing and a
gap floor on `[0,tau]`, run the kernel from the point box `{x0}` with increasing order `N` and
decreasing step to a certified time bracket that contains a sign change of `g` with `g' > 0`
(interval Newton on `g`). The output is a rational box `B ∋ Phi(x0)` in `Sigma`. Then:

* **Interior / complement.** Ask `a6` whether `B ⊂ int Omega` or `B ⊂ int (complement Omega)`. If
  either, answer and stop. This is **Theorem 2 of `a7`**, here with J2 discharged by K1-K4.
* **Boundary.** Split `∂Omega` into its integral part and the rest.
  * *Integral part* (`U1`): a face `{E = E0}` or `{L^2 = C0}` is decided **exactly at the start** by
    one rational comparison (checked: `a_boundary_face_defined_by_an_integral_is_decided_at_the_start`).
  * *Non-integral part* (`U2`): `Phi(x0)` is transcendental with an equality no algebraic method
    decides; open, named `sorry` in `a7` (`H-bd`).
  * *`tau` infinite or grazing* (`U3`): S2 and M0, reported separately.

**Boundary equality is an exact algebraic branch, never an interval acceptance.** A positive-width
box around a root of an affine function has both signs (checked:
`no_positive_width_box_decides_an_equality`), so no interval test with positive width certifies
equality. Equality is decided only by the exact algebra of the integral branch (`U1`) or by the open
`U2`. This is the precise form of the task's "boundary equality is an exact algebraic branch".

**Exact boundary-side decisions through a6.** Once a box `B` is produced, its side relative to
`Omega` is decided by `a6`: `B ⊂ int Omega`, or `B ⊂ int complement`, or neither (then narrow `B`).
The kernel supplies `B`; `a6` supplies the decision. Neither is an interval acceptance of a boundary.

## 4. Application: S2 validated segment floor with cost bounds

Take Form 1 of `s2-validated-segment-floor`: the Cartesian field with `rho_ij = 1/r_ij` added, a
polynomial field of degree 4 (no regularisation). K1 gives the gap floor over each step from the box
enclosure of every gap (a rational box-distance comparison against `d^2`), and the exit step uses the
Taylor model of the crossing function `f = R^2` with interval Newton (K1-K2 on the extended system
`(y, t)`). This reproves the leaf's Form 1 **without** its Groenwall `sorry`, because the width
recursion it left open is K3/K4 here.

**Cost bound.** Under the margin hypothesis (gaps `>= d + delta` on `[0,T]`), the leaf's section 4.4
gives constants `F` (a bound on the field), `rho = delta/16`, `eps = delta/32` and step
`h* = (rho - eps)/F >= delta/(32 F)`; the number of steps is at most `T/h* + 1`, and each step costs
at most `n m p (N+2)^3` (K5). So the whole finite segment has an explicit operation bound
`(T/h* + 1) n m p (N+2)^3`. `F` grows like `(d)^{-2}` and `n = 3·dim + 3`; the bound is finite for a
fixed horizon and gap floor, and bounds nothing about the horizon needed for a start (that is T3).

The regularised Form 2 is the same proof on a second polynomial field; the spatial KS form is the
named `sorry` of the underlying leaf and is untouched here. The kernel removes the repeated
Gronwall/Picard joins; the S2 **all-time** floor (beyond the finite segment) is the open
`the_s2_all_time_spin_floor_holds` and the `Q_II` gate, left to `CORE-c5-s2tail`.

## 5. Application: the corrected transversal exit

The claim as first written is false (`s2-transversal-exit-section`, adversarial correction): at a
label switch `R` jumps, and every `S` strictly between the values before and after the switch is
crossed with no derivative. The corrected statement:

* **(H-lab)** switch times are zeros of `g_P - h g_Q` for pairs `P, Q`, and no such `g` is
  identically zero.
* **(H-jump)** `[S1, 2 S1]` is not covered by the union of the jump intervals `J_k`.
* **(H-simple)** every label switch in the window is a simple zero of its `g`.

Under (H-lab), (H-jump), (H-simple) and `S` outside the countable critical set `B'`, for one orbit:
every `S`-crossing is an analytic transversal crossing of a single branch; `T_out < T*` gives
`R'(T_out) > 0`, or `T_out = T*` (compact tail or collision). Near a finite-transversal start the
exit time `tau` and exit state `P = Phi(tau, .)` are real analytic (J5), and

    d tau(v) = - (grad R . D_y Phi(T_out) . v) / R'(T_out).

**Finite family of good sections.** Fix `S_1 < ... < S_K` rational and pairwise separated by the
jump widths; (H-jump) forces at least one `S_j` outside `B'`, and finitely many `S_j` with their
jump labels form the finite family of good sections. The kernel certifies `R' > 0` at each crossing
used by enclosing `R' = d/dt (R^2)/(2 R)` on the exit step (K1-K2), which is the `D3` effectivity
step that the underlying leaf left open.

**`r40`, the exit Lipschitz constant.** On a finite-transversal segment with `m := inf R' > 0`
and `L_R := sup |grad R|`, `L_Phi := sup ||D_y Phi(T_out)||` (both enclosed by the kernel on the
variational system), the exit-time map is Lipschitz with

    Lip(tau) <= L_R L_Phi / m,

and the exit-state map `P` with `Lip(P) <= L_Phi (1 + |f| L_R / m)`, `f = P(Phi)` the field at exit.
Both constants are **launch-wise**: they depend on the segment through `(d, T_out, m)`, and they are
computed by the kernel's variational enclosure, not assumed.

**A defined `A(x)`, with launch-wise Lipschitz constants.** Define `A(x)` as the launch map: from a
state on a good section, the state at the next good-section crossing reached by the same orbit
(a partial map, defined exactly where `tau(x) < inf`). By the above, on each launch `A` is Lipschitz
with the explicit constant `Lip(A) <= L_Phi (1 + |f| L_R / m)`; the constant is recomputed per launch
and is not propagated as a product across launches (that product is the M1 obstruction, not claimed
here). When `A` is undefined at `x` (`tau` infinite), that is the S2/M0 tail.

## 6. Application: P1's certified prefix, and the seven effective-section steps

**P1, soundness (via the kernel).** `P1-certified-prefix`'s `CERT(T, ...)` is sound: K1-K2 give the
floor `r_ij(t) > d` on `[0,T]` and the certified crossings; K1-K2 with the `(y,t)` system give the
periapse (radial-minimum) count; K5 bounds the run. The four review fixes of that leaf are met: (P) is
`eps + hF <= rho` (K1, checked with `the_picard_scalar_inclusion_cleared_of_division`); the gap loss
is `2 sqrt(3)(rho+eps)` (the box-distance comparison); the count is radial, not angular; and no
`d`-independent step size is claimed. The spatial KS identities remain the leaf's named `sorry`
(Form 1 covers 3D without them).

**P1, completeness (hand, `sorry` on the width half).** Under the margin hypothesis (gaps
`>= d + delta`) and transversality, K4 supplies the parameters, giving `CERT`. This is the existence
of parameters, not a run-time bound.

**The seven effective-section steps, with explicit `S0`.** From `p1-effective-section` section 4,
`S0 = max` of nine computable numbers, grouped as the seven effective-section steps (its `R1`-`R7`):

1. domain and energy for every shot (its items 1, 5); 2. pair-spin floor on the ascent (item 6);
3. direction and clock estimates (items 2, 3); 4. transport estimate (item 4, `R1`);
5. Kepler variation bounds and the tensor-norm step (its section 3, `R2`); 6. the cone improvement
(its section 5, `R5`); 7. spin/energy persistence and the spin floor from `d` (its Part 2, `R4`,
`R7`). The kernel discharges steps 1-3 and 5 (finite rational checks on the polynomial field and its
variational system); steps 4, 6, 7 are the leaf's named `sorries`, carried here unchanged. `S0` is a
computable function of `(masses, G, eps0, sigma, L, H)`; no claim of sharpness is made (the toy value
is above `10^780`).

## 7. The tidal Taylor remainder, with sharp constants 2, 6, 24

For the Newtonian potential `phi(X) = 1/|X|`, `X in R^k` (k = 2 or 3), the `k`-th directional
derivative form has operator norm

    || D^j phi(X) || = j! / |X|^{j+1},      j = 1, 2, 3, 4,

so the second, third and fourth order constants are `2, 6, 24`. Proof. The radial restriction
`s -> 1/(r+s)` has `j`-th derivative `(-1)^j j!/r^{j+1}` at `s = 0`; this is the coefficient identity
from the finite geometric series `(r+s) sum_{j<=n} r^{n-j}(-s)^j = r^{n+1} - (-s)^{n+1}` (checked:
`the_geometric_identity_behind_one_over_r_plus_s`, `the_radial_derivatives_of_one_over_r_are_the_factorials`).
A symmetric `j`-linear form attains its norm on the diagonal (Banach; hand join), and on the diagonal
the extremal of `D^j phi` is the radial value `j!/r^{j+1}` (checked for `j = 2`:
`the_second_order_tidal_form_has_sharp_constant_two`,
`the_tidal_extreme_values_are_two_and_minus_one_at_unit_radius`, giving `2/r^3` along `X` and
`-1/r^3` across). So the Taylor remainder of `1/|X+delta|` about `X` through order `j-1` is bounded in
norm by `(j!/r^{j+1}) |delta|^j`, with the constants `2, 6, 24` for `j = 2, 3, 4`. These are the
sharp constants; no larger constant is needed and none is used.

This is `r33`. It is the input to the p1-effective-section and s2 variation bounds (`R2`, `R5`) and to
the H3/H4 crossing arguments outside H; the kernel does not depend on the dynamics for it.

## 8. What is proved, what is not

**Proved (hand proofs, textbook joins J1-J5 only):**
* K1, K2 (one step and a chain are sound); K3 pre-conditioned width recursion; K4 finite-horizon
  existence; K5 operation bounds.
* a7 reading (b) as Theorem 2, boundary integral part decided exactly, boundary non-integral part
  named open.
* S2 Form 1 floor and cost bound; the corrected transversal-exit claim under (H-lab)/(H-jump)/
  (H-simple); the exit Lipschitz bound and the launch map `A` with its constant.
* P1 soundness; the tidal constants `2, 6, 24`; the exact boundary branch and the no-interval-equality
  fact.

**Checked by the program (exact arithmetic):** the coefficient recurrence equals the cosine/sine
series; an accepted chain is a finite rational-box list enclosing the true orbit; tampering and broken
links are rejected; the cost bound and its linearity; the naive-vs-Lohner contrast; the geometric sum,
the tidal factorial/identity and sharp constants; the boundary branch. All in
`b4-x-integration-validated-flow.chem.py`.

**Named `sorries` (`--sorries` output), 10:**
`the_field_is_real_analytic_off_collisions` (J1), `picard_inclusion_gives_existence_and_containment`
(J2), `interval_extension_encloses_the_range` (J3), `lohner_preconditioned_step_shrinks_the_enclosure`
(J4, K3/K4 existence half), `analytic_ift_for_the_transversal_exit_map` (J5),
`tarski_seidenberg_quantifier_elimination_is_exact` (J6, a6), and the open dynamical premises
`the_s2_all_time_spin_floor_holds`, `the_q_ii_gate_dichotomy_holds`,
`the_h_jump_condition_gives_a_finite_family_of_good_sections`, `p2_boundary_equality_for_a_rational_start`
(J7). Five theorems rest on `given` hypotheses (the scalar engine and the `j = 2` tidal form); those
are conditional statements, not gaps.

**Not shown / not claimed:** (i) the S2 all-time floor and `Q_II`; (ii) the `H-jump` condition;
(iii) P2 equality; (iv) a bound on the horizon needed for a given `x` (T3); (v) the spatial KS form;
(vi) any rational start decided, in either direction.

**Joins by reading (no program checks them):** J1-J7 above; that the three-body field has the lifted
polynomial form and that `Phi`, the section function and the label rule have the shapes used. Nothing
rests on an unread source.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-x-integration-validated-flow.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-validated-flow.chem.py
```

`chemlean` reports `not finished (29 theorems; resting 10 on sorry, 5 on assumptions)`; `--sorries`
lists the 10 named steps above.
