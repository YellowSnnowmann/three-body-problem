# h4-k4-cnew-covariance-and-sign

Round 4 leaf, serves core k4-cnew. Kind: covariance plus sign. Program:
[h4-k4-cnew-covariance-and-sign.chem.py](h4-k4-cnew-covariance-and-sign.chem.py).

`uv run chemlean` on it: `ok (21 theorems; resting 3 on sorry, 7 on assumptions)`. `--sorries` lists
exactly `the_rows_are_a_hypothesis` (R-rows), `the_normal_form_is_built_from_zero_mean_primitives`
(J-pipe) and `the_exact_ripple_of_the_physical_v` (R1), and nothing else. The 7 "on assumptions" are
the `given` hypotheses of the scalar theorems. Ruff and the test suite were not run (that is the final
judge's job); this leaf edits no file that `general_theorem.chem.py` imports.

## Verdict

**proved-conditional.** The lemma splits into two halves, and each is proved here.

- **Covariance.** The swap `S = (q,u,Y,V) -> (-q,-u,Y,V)` is a symplectic involution (section 1). It
  commutes with the inner Kepler flow, so the zero-mean primitive commutes with `S`, and the whole
  normal-form change of note 183 (1) is label-natural: `Phi^(beta,alpha) o S = S o Phi^(alpha,beta)`
  (section 2, Prop A). Legendre parity is proved for **every** `n` by induction from Bonnet's
  recurrence, with no `n <= 10` cutoff, giving `c_n U_n` invariance for every `n` and every
  homogeneous eccentricity degree (section 3, Prop B). Covariance propagates through the time weight,
  the frame, the second averaging and all four row remainders (section 4, Prop C).
- **Sign.** From the row remainder `|D0 v* - p^2 Lambda X Y1| <= M_r p^3` on `|v*| <= V`, `v*` has the
  strict sign of `Lambda X Y1` above the threshold `Lambda |X Y1| >= 2 M_r p`, and is strictly
  monotone on a constant-sign run with `|delta| <= pi/4` and `|delta| >= 4 M_r p / (Lambda |A|^2)`
  (section 5, Prop D). The exact ripple gives both signs of `D0 v_old` and telescopes only at the
  window ends (section 6, Prop E).

Three things are **read, not derived**, and are the named sorries. Nothing else is open in this
leaf:

- **R-rows.** The rows and the remainder (R) on `B(d,V)`. Supplied by
  [r3-k4-cnew-rows](r3-k4-cnew-rows.md), itself `reduced` on its S1, S2, S3, S7a, J-row3.
- **J-pipe.** That the change of note 183 (1) is a finite composition of maps `exp(X_G)` with
  generators that are zero-mean primitives along the inner Kepler flow, and that the frame, the
  W-weights, the second averaging and the finite-circuit averages are built from `S`-fixed outer data
  and inner-orbit means. Read from note 183 (1) and the h24/H21 pipeline.
- **R1.** The exact ripple `C_old - C_new` of section 6. Read from
  [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md), itself conditional on S-torque, S-ripple,
  S-other, S-spin, S-cross.

**Strict closure: no.** The covariance argument itself is complete (no `sorry`, no unread source)
once J-pipe is granted, and the Legendre induction is complete; but J-pipe, R-rows and R1 are read
joins, so the lemma is proved-conditional, not closed. What this leaf **does** discharge is the old
`n <= 10` restriction (the parity is now an all-`n` proof, Jackson is not used) and the two named
joins J1 of [r3-k4-cnew-cov-rows34](r3-k4-cnew-cov-rows34.md) and N1 of
[r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md): both are replaced by the single elementary
uniqueness argument of section 2.

## Sources, with read status

- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read.** The normal form (1), the
  frame `(f,g,i)`, `A = X f + Y1 g`, `b = p^2(u1 i + u2 g)`, `phi = arg(X + i Y1)`,
  `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`, rows (2), the torque rule, `Lambda >= 25/128`.
- [r3-k4-cnew-cov-rows34](r3-k4-cnew-cov-rows34.md), sections 0 to 6. **Read.** Rows 3, 4 label
  covariance; the limit argument of its section 2; its J1 (the normal form is label free), J3, J4.
- [r3-k4-cnew-cov-p4-table](r3-k4-cnew-cov-p4-table.md), sections 0 to 7. **Read.** `c_n` form,
  `U_n(-b) = (-1)^n U_n(b)`, the product `c_n U_n`, the terms `(n,j)`.
- [r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md), sections 1 to 4. **Read.**
  The corrected statement, Part A, the contrast Part B, the threshold with `|A|^2`.
- [r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md), sections 1 to 5. **Read.** The swap on the
  inner phase space, the covariance of the flow including the frame term, the covariance of rows 1
  to 4, and its N1 (zero-mean primitives).
- [r3-k4-cnew-rows](r3-k4-cnew-rows.md), sections 1 to 7. **Read.** The statement (K4-rows), the
  domain `B(d,V)`, row 4 not uniform in `v`, row 3 needs `|A|` bounded below.
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md), sections 3 to 7. **Read.** (5.1), (6.1),
  the per-circuit non-monotonicity of `v_old`, the telescoping.
- [r2-g5-multipole-parity-table](r2-g5-multipole-parity-table.md), sections 1 to 4. **Read.** The
  definition of `U_n` by Bonnet's recurrence, and the Theorem (j <= n, j = n mod 2).
- Legendre polynomials and Bonnet's recurrence. **Quoted, not read this session.** Used only as the
  *definition* of `P_n` (the same definition r2-g5 uses). The parity conclusion rests on the
  recurrence alone; section 3 also shows it from the generating function.
- Jackson ch. 3, and the old leaf's parity citation. **Not used.** The parity is proved here.
- No outside paper. No float run.

## Joins that no program checks

HC1. **The swap is symplectic and commutes with the inner Kepler flow** (section 1). The program
checks the matrix identity `M^T J M = J`; the commutation with the flow is the standard
Hamiltonian-symmetry step, written out in section 1.

HC2. **The zero-mean primitive is unique** (section 2, Lemma U). A short function-theoretic argument,
written out.

The three named sorries R-rows, J-pipe, R1 are the read inputs; everything else below is shown.

## 1. The swap is symplectic and commutes with the inner flow (join HC1)

Let `S(q,u,Y,V) = (-q,-u,Y,V)` on the twelve dimensional phase space of note 183 section 1, where
`(q,u)` are the inner pair in relative (Jacobi) coordinates and `(Y,V)` the outer pair.

**(i) `S` is a symplectic involution.** On each inner pair `(q_i, u_i)` the linear map is `-I_2`, and
on the outer pair `+I_2`. With the standard form `J = [[0,1],[-1,0]]` on one pair, `M = -I_2` gives
`M^T J M = J` and `M M = I` (program, `the_swap_is_a_symplectic_involution_on_one_pair`). A direct
sum of these is again symplectic, and `S o S = id`.

**(ii) The inner Kepler Hamiltonian is even.** In the scaled units of note 183, `H_kep = |u|^2/2 - 1/|q|`
(the reduced mass is `nu = alpha beta`, the same for both labellings). Both terms are even in `(q,u)`,
so `H_kep o S = H_kep`.

**(iii) The flows commute.** If `S` is canonical and `H o S = H`, then the Hamiltonian vector field
`X_H` is `S`-related to itself, so `phi^t o S = S o phi^t`. Indeed, `S` maps the flow of `H o S = H`
to the flow of `H`, and the flow is unique. This applies to the inner Kepler flow `phi^t_kep`.

**(iv) The full Hamiltonian is covariant, not invariant.** The Newton potential on the outer body is
`Psi^(alpha,beta)(q,Y) = gamma (alpha/|Y - beta q| + beta/|Y + alpha q|)` (note 183, r2-g5). Swapping
the two inner masses,

    Psi^(beta,alpha)(q,Y) = gamma (beta/|Y - alpha q| + alpha/|Y + beta q|) = Psi^(alpha,beta)(-q,Y)
                          = Psi^(alpha,beta)(q,Y) o S.

The inner Kepler term and the outer Kepler term are label-free. Hence, with `H` the total Hamiltonian,

    H^(beta,alpha) o S = H^(alpha,beta).                                             (1.1)

Equation (1.1) is the exact statement that the physics does not depend on which inner body is called
alpha. It is the content of correction 1 of
[r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md), section 1.

## 2. Label-naturality of the normal form (Prop A, join J-pipe)

**Prop A.** Grant J-pipe. Then the normal-form change `Phi` of note 183 (1) satisfies

    Phi^(beta,alpha) o S = S o Phi^(alpha,beta),                                     (2.1)

and the section `theta = 0` and every later remainder `R = C_new - C*` are covariant.

**Lemma U (uniqueness of the zero-mean primitive).** Fix the slow data. Suppose `F` has zero mean
over the inner fast angle `lam`. Then there is at most one function `chi` with `{chi, H_kep} = -F` and
zero mean over `lam`.

*Proof.* The equation `{chi, H_kep} = -F` says `dchi/dlam = -F` up to the nonzero factor `dlam/dt`;
its general solution is `chi = chi_0 + K` where `chi_0` is any particular primitive and `{K, H_kep} =
0`, i.e. `dK/dlam = 0`, i.e. `K` is independent of `lam`. The mean of `K` over `lam` is `K` itself,
so if `K` has zero mean then `K = 0`. Hence `chi` is unique. QED.

*Note.* This is the only subtle ingredient. It is why J1 of cov-rows34 ("the normal form is label
free") and N1 of hamilton-rows ("the generators are the zero-mean primitives") are the same single
statement, and it is elementary: no small-divisor or resonance input is used, because the equation is
solved along one Kepler orbit at fixed slow data.

**Proof of Prop A.** J-pipe says `Phi = Phi_1 o Phi_2 o ... o Phi_m` with `Phi_j = exp(X_{G^(j)})`,
where each `G^(j)` is a zero-mean primitive (in `lam`) of a label-covariant oscillating function.

1. *Generators are covariant.* Let `Psi_osc` be the oscillating part of `Psi`. By (1.1),
   `Psi_osc^(beta,alpha) = Psi_osc^(alpha,beta) o S`. The primitive integrates along the inner flow:
   for the zero-mean primitive `S0F = int F o phi^t_kep dt` (normalised to zero mean),

       S0(F o S) = int (F o S) o phi^t_kep dt = int F o (S o phi^t_kep) dt
                 = int F o (phi^t_kep o S) dt = (S0 F) o S,

   using join HC1(iii). So `S0` commutes with `S`. By Lemma U the primitive is unique, so
   `G_I^(beta,alpha) = G_I^(alpha,beta) o S` for the first generator `G_I = S0(Psi_osc)`.

2. *The chain generator.* The second generator is `G_II = -S0{rho B, G_I}` with `rho B` the outer
   energy (note 183 (1)). Since `rho B` is outer and `S`-fixed, and `S` is canonical,
   `{rho B o S, G_I o S} = {rho B, G_I} o S` (brackets are natural under canonical maps). Then apply
   `S0` and Lemma U again: `G_II^(beta,alpha) = G_II^(alpha,beta) o S`. Hence `G = G_I + G_II` is
   covariant.

3. *Time-one maps.* If `G^(beta,alpha) = G^(alpha,beta) o S` and `S` is canonical, the vector fields
   are `S`-related, `X_{G o S} = S_* X_G`, so their flows satisfy
   `exp(X_{G^ba}) o S = S o exp(X_{G^ab})`. That is `Phi_1^(ba) o S = S o Phi_1^(ab)`.

4. *Higher maps and the composition.* Each later `G^(j)` (weight 12, 14, ...) is a zero-mean
   primitive of a corrected oscillating part, which is label-covariant by (1.1) and step 1. So by
   induction on `j`, `Phi_j^(ba) o S = S o Phi_j^(ab)`, and composing, (2.1) holds. (The composition
   `S o phi_2 o phi_1 = phi_2 o S o phi_1 = phi_2 o phi_1 o S` is exactly the associativity used.)

5. *Section and remainders.* The section `theta = 0` is defined by the outer angle `theta` of `N`
   in the frame `(f,g)`; the frame is outer (section 4), so `S` fixes it and the section is
   `S`-invariant. The remainder is `R = C_new - C* = -(rho + C*/H)(t - {H,G}) + t^2 M/(2 rho H^2
   (H+t))` with `t = H o Phi - H` ([r3-k4-cnew-definition](r3-k4-cnew-definition.md), (4.1)). By
   (2.1), `H o Phi^(ba) o S = H o S o Phi^(ab) = H o Phi^(ab)` (`H` is outer, `S`-fixed), so
   `t^(ba) o S = t^(ab)` and every factor in `R` is `S`-covariant. Hence `R` is covariant. QED.

This replaces the `sorry` of [r2-g5-label-covariance](r2-g5-label-covariance.md) and N1 of
hamilton-rows by one uniqueness argument, and it holds for all orders, not only the leading rows.

## 3. Legendre parity for every n, from Bonnet (Prop B)

**Prop B.** Define `P_n` by Bonnet's recurrence

    (n+1) P_{n+1}(t) = (2n+1) t P_n(t) - n P_{n-1}(t),   P_0 = 1, P_1 = t.          (3.1)

Then for every `n >= 0`, `P_n(-t) = (-1)^n P_n(t)`.

*Proof (induction on `n`).* Base: `P_0 = 1` is even; `P_1 = t` is odd. Inductive step: assume
`P_n(-t) = (-1)^n P_n(t)` and `P_{n-1}(-t) = (-1)^{n-1} P_{n-1}(t)`. Evaluate (3.1) at `-t`:

    (n+1) P_{n+1}(-t) = (2n+1)(-t) P_n(-t) - n P_{n-1}(-t)
                      = (2n+1)(-t)(-1)^n P_n(t) - n (-1)^{n-1} P_{n-1}(t)
                      = (-1)^{n+1} [ (2n+1) t P_n(t) - n P_{n-1}(t) ]
                      = (-1)^{n+1} (n+1) P_{n+1}(t).

Divide by `n+1`. QED. The program checks the base cases and the induction-step algebra for
`n = 1..11` (`the_induction_step_of_the_recurrence`) and the parity for `n = 0..12`
(`legendre_parity_through_bonnet_up_to_twelve`).

*Remark.* The same parity also follows at once from the generating function
`(1 - 2 t x + x^2)^(-1/2) = sum_n P_n(t) x^n`: replacing `x` by `-x` gives
`sum_n (-1)^n P_n(t) x^n = (1 + 2 t x + x^2)^(-1/2) = sum_n P_n(-t) x^n`. The recurrence route is the
one the task asks for; both rest on nothing outside the definition of `P_n`.

**Consequences for `U_n` and the multipole sum.** Define the solid harmonic
`G_n(q,N) = |q|^n P_n(qhat.N)`, `qhat = q/|q|`, and the inner orbit average
`U_n(b;N) = mean_M G_n(q(M;b), N)`, where `q(M;b)` is the Kepler orbit of eccentricity vector `b`
with the same `a` and mean anomaly `M`.

1. `G_n(-q,N) = |q|^n P_n(-qhat.N) = (-1)^n |q|^n P_n(qhat.N) = (-1)^n G_n(q,N)` (Prop B).
2. Under the swap, `q(M; -b) = -q(M; b)` for every `M` (section 1: the swap is the rotation by `pi`
   in the orbit plane, which sends `b` to `-b` and keeps the mean anomaly). Averaging,
   `U_n(-b; N) = (-1)^n U_n(b; N)` for every `n`.
3. The mass moment is `c_n(alpha,beta) = nu (beta^{n-1} + (-1)^n alpha^{n-1})` (from the offsets:
   mass `beta` at `-alpha q`, mass `alpha` at `+beta q`). Then `c_n(beta,alpha) = (-1)^n
   c_n(alpha,beta)` for every `n` (swap `alpha <-> beta` and factor `(-1)^n`; program:
   `c_n_reverses_by_the_parity...`, `the_mass_moment_identity_is_beta_power_plus_alpha_power`).
4. Therefore the product `c_n(alpha,beta) U_n(b; N)` is invariant under the swap-and-flip:
   `c_n(beta,alpha) U_n(-b) = (-1)^n c_n(alpha,beta) . (-1)^n U_n(b) = c_n(alpha,beta) U_n(b)`.
5. *Every homogeneous degree.* By the Theorem of r2-g5, `U_n = sum_{j <= n, j = n mod 2} P_{n,j}`
   with `P_{n,j}` homogeneous of degree `j` in `b`. Under `b -> -b`, `P_{n,j}(-b) = (-1)^j P_{n,j}(b)`,
   and the swap multiplies `c_n` by `(-1)^n`. For the allowed degrees `j = n mod 2`, `(-1)^{n+j} = +1`,
   so **each** term `c_n P_{n,j} / R^{n+1}` of the potential is invariant, for every `n` and every
   homogeneous eccentricity degree `j` (program: `every_allowed_degree_has_even_total_parity`).

So the multipole input to every mean is label-covariant at every order `p^{4k}`, with no `n` cutoff.
This is the all-`n` strengthening of [r3-k4-cnew-cov-p4-table](r3-k4-cnew-cov-p4-table.md), whose
program only reached `n = 10`.

## 4. Propagation through weights, frame, averaging, rows (Prop C, join J-pipe)

**Prop C.** Grant J-pipe and Prop A. Then rows 1 to 4 of (2) are covariant under
`(u1,u2,w) -> (-u1,-u2,-w)`, with `phi, C, X, Y1` and the return time fixed, and every row remainder
is covariant.

*Proof.* Every ingredient of (2) is one of four kinds.

1. *Outer geometry.* `|L|, H, rho, C, k, m, h, s, N, X, Y1, theta, x, y` are functions of the outer
   pair `(Y,V)` and the conserved `s, h, L`, all fixed by `S` (section 1, and join HC1). None carries
   a label sign.
2. *The frame.* `(f,g,i)` is built from `k, m` (note 183 section 2), which are fixed, so the frame
   is fixed, as [r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md) section 4(iv) shows. The
   frame rate `omega = (components of d(f,g,i)/dt)` is a function of `(s,h)` and the outer motion, and
   `omega.J` is `S`-invariant, so the frame term is covariant.
3. *Time weight.* `dt = Q^2 dtheta/(H W^2)` with `Q = l^2`, `W = 1 + X x + Y1 y` outer (note 183
   section 1). `S`-fixed, so the parametrisation and the return time are unchanged.
4. *Inner-orbit averages.* `mean_M (F o S) = (mean_M F) o S`, because `q(M; -b) = -q(M; b)` (section
   3). So the averaged coefficients and the finite-circuit averages of section 4 commute with the
   flip, and the multipole inputs are covariant by Prop B.

Rows 1 and 2 are the Hamilton equations of the inner averaged potential in the canonical pair `(u, v)`;
the flip `(u,v) -> (-u,-v)` is `-I` on each canonical pair, hence symplectic and time-fixing, so the
Hamilton equations of an invariant Hamiltonian are covariant. Explicitly (program,
`the_two_fast_rows_are_odd_and_the_slow_potential_is_even`):

    row1 = 2 u2 + w Y1/4   ->  -row1,      row2 = 3 u1 -> -row2,
    U = -(3/2) u1^2 + u2^2 + w Y1 u2/4 -> U,      z = -w Y1/8 -> -z.

Rows 3 and 4 are derived from the torque and from `dC* = -(rho + C*/H) dH` (definition leaf, (ii)).
Every ingredient (`rho, H, C, theta`) is `S`-fixed and `<Psi>` is `S`-invariant (Prop A), so the
coefficient `T` is covariant. Explicitly (program, `the_p4_coefficient_T_is_invariant`),

    T(u1,u2,X,Y1;w) = 5 nu X Y1/16 + 15(1-3nu) X Y1/32 - w X u2/4,
    T(-u1,-u2,X,Y1;-w) = T(u1,u2,X,Y1;w),

and on the graph `u2 = -w Y1/8`, `T = Lambda X Y1` with `Lambda = (15 - 35 nu + w^2)/32`, even in
`w`.

*The remainders.* By Lemma U and the limit argument of [r3-k4-cnew-cov-rows34](r3-k4-cnew-cov-rows34.md)
section 2: `D0 C_new` is a number attached to an orbit and its sections, so it does not depend on the
labelling. Writing row 4 in the two labellings as `D0 C_new = p^4[T(u;w) + R(u;w;p)]` and
`D0 C_new = p^4[T(-u;-w) + R(-u;-w;p)]` and subtracting, `T(-u1,-u2,X,Y1;-w) = T(u1,u2,X,Y1;w)`,
with no need to know the list of `p^4` terms; the same limit applied to row 3 makes its `O(p^3)`
remainder covariant. This holds whether or not (2) is linear in `u`. QED.

## 5. Sign and monotonicity of v* (Prop D, from R-rows)

Write `s := X Y1`, `r2 := |A|^2 = X^2 + Y1^2`, `delta := phi - pi n` with the integer `n` making
`|delta| <= pi/2`, `Delta = 2 pi a0 p^3`, and `Delta v := v*(next) - v*(current) = Delta . D0 v*`.

**Hypothesis (R).** `|D0 v* - p^2 Lambda s| <= M_r p^3`, with `Lambda > 0`, `M_r >= 0`, `0 < p`.

**Prop D.**
(i) If `Lambda |s| >= 2 M_r p`, then `sign(Delta v) = sign(s)` and `|D0 v*| >= p^2 Lambda |s| / 2`.
(ii) If `|delta| <= pi/4` and

    |delta| >= 4 M_r p / (Lambda r2),                                                (T)

then `Lambda |s| >= 2 M_r p`, so (i) applies, and `sign(s) = sign(delta)`.
(iii) Hence on any run of consecutive sections where `|delta| <= pi/4`, (T) holds, and `delta` keeps
one sign, `v*` is strictly monotone: increasing if `delta > 0`, decreasing if `delta < 0`.
(iv) On a region with `r2 >= c d`, (T) is implied by `|delta| >= K p`, `K := 4 M_r/(Lambda c d)`.

*Proof.* (i) Let `t = Lambda s`. By (R), `p^2 t - M_r p^3 <= D0 v* <= p^2 t + M_r p^3`. If
`t >= 2 M_r p` then `M_r p^3 <= p^2 t/2`, so `D0 v* >= p^2 t/2 > 0`; the case `t <= -2 M_r p` is the
same with signs reversed (program: `increment_has_the_sign_of_Lambda_s_above_the_threshold`,
`..._below_minus_threshold`). Since `Lambda > 0`, `sign(t) = sign(s)` and `|t| = Lambda |s|`. The two
cases are exactly `Lambda |s| >= 2 M_r p`.

(ii) `X = r cos phi`, `Y1 = r sin phi`, `r = |A|`, so `s = r2 sin phi cos phi = (r2/2) sin 2 phi`.
With `phi = pi n + delta`, `sin 2 phi = sin 2 delta`, so `s = (r2/2) sin 2 delta` and
`sign(s) = sign(delta)` for `|delta| < pi/2`. Jordan's inequality `sin x >= 2x/pi` on `[0, pi/2]` (sin
is concave on `[0,pi]`, so it lies above the chord from `(0,0)` to `(pi/2,1)`). For `|delta| <= pi/4`,
`2|delta| <= pi/2`, so `|s| >= (r2/2)(4|delta|/pi) = 2 r2 |delta|/pi >= r2 |delta|/2`. Then (T) gives
`Lambda |s| >= Lambda r2 |delta|/2 >= 2 M_r p` (program:
`threshold_on_phase_distance_gives_threshold_on_X_Y1`), which is the premise of (i).

(iii) At each section of the run, `Delta v` has the sign of `s`, i.e. of `delta`; if `delta` keeps
one sign, `Delta v` keeps the same strict sign.

(iv) If `r2 >= c d`, then `4 M_r p/(Lambda r2) <= 4 M_r p/(Lambda c d) = K p`, so (T) follows from
`|delta| >= K p` (program, same theorem with `r2 >= c d` substituted). QED.

**The previously missed hypotheses (corrections to the statement as posed).**

1. **Threshold uses `|A|^2`, not `|A|`.** `s = r2 sin delta cos delta`, so `|s|` near `pi Z` is
   `r2 |delta|`, not `r |delta|`. With `|A|` the stated bound is too weak for `|A| < 1` (program,
   `with_A_in_place_of_A_squared_the_threshold_is_too_weak`: at `|A| = 1/2` it is half of what is
   needed). Note 183's `sqrt(Lambda)|A|` is the slow eigenvalue, a different object.
2. **The constant depends on `V`.** Row 4 is not uniform in `v` (r3-k4-cnew-rows section 7: the
   frame factor `kappa = 1 + p v/sigma` yields a term `p v Theta`); so `M_r` in (R) is a constant for
   the domain `|v*| <= V`, and the hypothesis must say so. `|v*| <= V` is carried in (R).
3. **`Lambda > 0`.** The rows give `sign(Lambda X Y1)`; the sign of `s = X Y1` agrees because
   `Lambda >= 25/128 > 0` (note 183 (5)).
4. **Strictness needs `s != 0`.** If `M_r = 0` and `s = 0`, the increment is `0`, not strict; (i)
   is stated with the closed threshold in terms of `|s|`, and strictness is claimed only when
   `Lambda |s| >= 2 M_r p > 0`.

## 6. The physical v_old: both signs, and telescoping only at the ends (Prop E, from R1)

**Prop E.** Grant R1. Then `D0 v_old = D0 v* + p^2 J + O(p^3)` with `|J| <= J0` and `J` of both
signs, where `J = +- (nu K/(4 pi gamma))(1+X)^3 [cos 2 lam_1 - cos 2 lam_0]`. At every section with
`Lambda |s| + M p < J0` both signs of `Delta v_old` occur for suitable phase data; and

    v_old(N) - v_old(0) = [v*(N) - v*(0)] + O(p^5),

the per-circuit `p^2 J` summing by telescoping to the two window ends only.

*Proof.* By R1, `D0 C_old - D0 C_new = p^4 J + O(p^5)`, so dividing by `p^2`,
`D0 v_old = D0 v* + p^2 J + O(p^3) = p^2 (Lambda s + J) + e`, `|e| <= M p^3`. The bracket
`cos 2 lam_1 - cos 2 lam_0` is `-2` for `lam_0 = 0` at a quarter-turn advance mod `pi` and `+2` for
`lam_0 = pi/2` at the same advance, so `J = +J0` and `J = -J0` both occur at fixed
`(phi, v, u, X, Y1)`. If `J0 > Lambda |s| + M p`, then `p^2(J0 +- Lambda s - M p) > 0`, so `D0 v_old
> 0` for `J = +J0` and `< 0` for `J = -J0` (program:
`the_old_variable_takes_both_signs_when_J_beats_Lambda_s`); whatever the sign of `s`, one of the two
has the opposite sign. So on `|s| < J0/Lambda` there is no per-circuit sign statement for `v_old`.

For the sum, `J_j = delta(end_j) - delta(start_j)` up to `O(p^5)` per circuit, and
`end_j = start_{j+1}`, so `sum_{j<N} J_j` telescopes to the end values (program:
`the_per_circuit_ripple_terms_telescope_to_the_end_values`), giving `O(p^5)` total in `v`. QED.

Consequence for the barrier: a barrier on `v*` passes to `v_old` at section times at cost `O(p^5)`
in `v`, and the pullback is inside a tube of width `d` only when `d >= 2 M p^5`, i.e. `s < 5` for
`d = p^s` — the sharp condition of [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) section 7.
Off the sections `v_old - v* = O(p^4)` in `v`, so no statement may use `v_old` there.

## 7. What is proved; what remains; effect on the parent

**Proved (this leaf).** Sections 1 to 6 complete the covariance (Prop A, B, C) and the sign
(Prop D, E) halves of the lemma, given the three read inputs. No step uses an `n <= 10` cutoff
(Prop B), and the two hypotheses the task flagged as missed (`|A|^2`, `|v*| <= V`) are carried
explicitly (Prop D).

**Open, named.** The three sorries: R-rows (r3-k4-cnew-rows, reduced), J-pipe (note 183 (1) and the
h24/H21 pipeline, read), R1 (r3-k4-cnew-section-shift, conditional on its five sorries). With these,
the lemma is proved-conditional, not closed.

**Effect on the parent k4 transport obligation.** The conjunction that closes the obligation is
{definition, section shift, Hamiltonian rows, all-row label covariance, per-circuit monotonicity,
H3 transfer, H4 pullback}. This leaf supplies the **all-row label covariance** (Prop A, B, C) and the
**per-circuit monotonicity** (Prop D, E), and it removes the old covariance gap J1/N1 (the `sorry` of
r2-g5-label-covariance) by the uniqueness argument of section 2 — the two joins are now one
elementary statement (J-pipe), not an `n <= 10` computation. It does **not** prove the definition,
the section shift, the Hamiltonian rows 1 and 2 (still quoted from note 101 (6), J-row12 of the rows
leaf), the H3 transfer or the H4 pullback; those remain with their own leaves. The parent is closed
only when those pass independent review with no `sorry` and no read-only join.

## 8. Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-covariance-and-sign.chem.py`:
`ok (21 theorems; resting 3 on sorry, 7 on assumptions)`. `--sorries` lists exactly R-rows, J-pipe,
R1, and nothing else. The 7 assumptions are the `given` hypotheses of `product_of_nonnegatives_is_nonnegative`,
the two `increment_has_the_sign_...` theorems, `threshold_on_phase_distance_gives_threshold_on_X_Y1`,
`with_A_in_place_of_A_squared_the_threshold_is_too_weak` and
`the_old_variable_takes_both_signs_when_J_beats_Lambda_s`. Ruff, the full test suite and
`--sorries` on `general_theorem.chem.py` were not run: this leaf edits no file that program imports.
