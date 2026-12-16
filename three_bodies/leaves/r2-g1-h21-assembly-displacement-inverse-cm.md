# r2-g1: assembly of H21 (displacement, inverse, C^m)

Lemma of round 2, serves G1-H21. Kind: textbook.
Program: [r2-g1-h21-assembly-displacement-inverse-cm.totum.py](r2-g1-h21-assembly-displacement-inverse-cm.totum.py).

**Status: proved-conditional.** Every step of the assembly is shown, but
it rests on five inputs I1 to I5. They are the earlier r2-g1 lemmas. When
this file was first written they were absent; **they are now in this worktree**
(`r2-g1-h21-lie-step-cauchy-weights` for I1, `...-fixed-parameter-reduction`
for I2, `...-data-exact-weights` for I3, `...-circle-action-complex-tube` and
`...-averaging-primitive-no-small-divisors` for I4, `...-induction-and-p-analyticity`
for I5). Their own statuses are "proved-conditional" or "reduced" (analytic steps
partly `sorry`), so this lemma stays conditional on them. I state exactly what
is used. Round 2 adversarial check: the budget arithmetic of Part A and the
choice of `p*` of Part B had two slips, fixed below, and two hidden assumptions
are now named (section 7). Three corrections to the wording of the statement
are in section 6. None weakens a claim.

## Joins by reading, and sources

* I1. **Weight algebra.** (Now `r2-g1-h21-lie-step-cauchy-weights`, W1, W2, L;
  it needs `0 < p <= rho` and `delta <= 1`, so below `p* <= min(1, rho)` and
  `sigma <= 1`, which is no loss: shrink `sigma`.) With the plain norm (sup of value and of all
  first derivatives, inner and scaled outer, no factor of `p`) and a fixed
  loss `delta'` of width per Cauchy use: (W1) `{F,G}` has weight `a+b`;
  (W2) `{F, rho B}` has weight `a+3`; (W3) the circle mean `A` and the
  primitive `chi` keep weight with no loss of width. From
  `h21-equivariant-normal-form` section 2 (read). Constants depend on `n`.
* I2. **Invariance.** Every function is rotation invariant, so `{L,F}=0`
  and `p` is a Casimir: the bracket is the frozen-`p0` bracket. Same
  leaf, step 0 (read).
* I3. **Shape of the data.** `Psi = sum_{w>=6} p^w psi_w`, `psi_w`
  bounded with derivatives on the complex tube `T(sigma)`. Note 183
  section 1, note 185 (1): read, not rederived.
* I4. **Circle action.** The Kepler flow is a `2 pi`-periodic symplectic
  circle action `g`, preserving the tubes `T(w)`, with `H0` its generator
  up to the invariant factor `1/omega`, `omega = I^-3` bounded away from 0.
  Note 52 section 2 (read).
* I5. **Analyticity in `p0`.** All data are holomorphic in `p0` on the disc
  `P`, with the same bounds. This is J6 of the leaf, **assumed, not
  checked**. It is used only for item (5).
* T. **Textbook, from memory, not looked up:** the flow of a bounded
  holomorphic vector field; Gronwall; Taylor with integral remainder;
  Cauchy's estimate on a polydisc. Arnold-Kozlov-Neishtadt is **not
  read** and nothing rests on it.

The first four things in the induction (the invariant (I_s), the
generators, the update) are the section 3 of the leaf. Here I re-use
them and repeat only what the assembly needs.

## 1. The statement, made precise

Fix `n >= 13`, `m >= 0`, and a width `sigma > 0` of the starting
complex tube `T_6 = T(sigma)` (the tube of I3, I4, on which the data of
I1 hold). Work in the scaled coordinates `x = (q, u, Y', V')` with `p0`
a parameter. All maps below are in `x`, with the form `omega_{p0}` whose
outer bracket is `p0/rho`.

Claim. There are `p* > 0` and `C = C(n, m, sigma)` such that for
`0 < p0 <= p*` (and for complex `p0` in `P`, with `|p0|`) there are
invariant holomorphic `G_6, ..., G_{n-1}` on `T(sigma)`, `G_s = O(p0^s)`,
mean zero for `A`, and with `Phi = Phi_6 o ... o Phi_{n-1}`, `Phi_s` the
time-one map of `G_s`:

1. `L o Phi = L` and `Phi` is a symplectic embedding for `omega_{p0}`.
2. `|Phi - id| <= C p0^6` (inner), `<= C p0^7` (scaled outer), on `T(sigma/2)`.
3. `Phi^{-1} = Phi_{n-1}^{-1} o ... o Phi_6^{-1}`, with `Phi_s^{-1}` the
   time-minus-one map, exists on `T(3 sigma/8)`, with the same bounds.
4. `E o Phi = H0 + rho B - Psibar + p0^12 D + R` on `T(sigma/2)`,
   `D` constant on `g`-orbits, `|D| <= C`, `|R| <= C p0^n`. On the real
   tube `W_real` of width `sigma/4`: `||D||_{C^m} <= C`,
   `||R||_{C^m} <= C p0^n`.
5. All constants are uniform for `p0` in `P`.

## 2. Part A. Tubes and the budget

`T(w)` is the set of points within complex distance `w` of the real
domain (distance in the sup norm of the coordinates; if the real domain
has boundary, replace it by its `w`-interior at the start, a fixed
shrink, harmless).

Let `delta = sigma/(2n)`. Put `omega_6 = sigma`, `omega_{s+1} = omega_s - delta`.
Step `s` works on `T(omega_s)` and delivers on `T(omega_{s+1})`. Of the
`delta` per step, `delta/4` is reserved for the flow (section 3), and
`3 delta/4` for the Cauchy uses of I1 inside the step: a fixed number `k0`
of them (one for each derivative taken in a bracket or in the flow
Jacobian), each of loss `3 delta/(4 k0)`. The constants `C_s` below are
those of I1 for these losses. They depend on `s, n`, not on `p0`.

Widths (program: `the_forward_tube_is_at_least_half_the_start`).
`omega_n = sigma - (n-6) delta = sigma/2 + 6 delta > sigma/2`, since
`2 n delta = sigma` (so `(n-6) delta = sigma/2 - 6 delta`). (A first version
wrote `3 delta`; the inequality was true but the arithmetic was not.) So after `n - 6` steps the tube has width `>= sigma/2`.
The number of steps is `n - 6`. It depends on `n` only, never on `p0`.

## 3. Part B. The flows exist and the displacement

**Step s.** By I1 (W3) and the leaf, `G_s = chi(Z_s)` is holomorphic on
`T(omega_s)` with `|G_s|, |G_s|' <= C_s p0^s`. The Hamiltonian vector
field of `G_s` for `omega_{p0}` has components
inner: the derivatives of `G_s` in the conjugate inner variables;
scaled outer: `(p0/rho)` times derivatives of `G_s` in the conjugate
outer variables. So on `T(omega_s)`:

    |X_{G_s}| <= C_s p0^s     (inner),      <= (C_s/rho) p0^(s+1)   (outer),

using the first derivatives in `|G_s|'`. Let `C = max C_s` (with `C/rho` in the outer case, absorb `rho`).
Choose `p* = min(1, rho, delta/(4C))`, and smaller below for the Jacobian.
For `p0 <= p*`: `|X| <= C p0^s <= C p0 <= delta/4`
since `p0^s <= p0` (program: `the_flow_field_is_small_for_p_small`). The bound
is read directly from `|G|'` (the outer field needs no `1/delta`, lie-step
correction 2), so no division by `delta` enters. There
are finitely many `s`, so `p*` depends on `n, sigma, rho` only. (A first
version used `delta^2/(4C)`, which gives `delta/4` only if `delta <= 1`;
now not needed.)

**Existence and displacement.** Take `x` in `T(omega_{s+1})`. The
trajectory `phi^t(x)`, `|t| <= 1`, moves at speed `<= delta/4` as long as
it stays in `T(omega_s)`. It cannot leave `T(omega_{s+1} + delta/4)`,
which is inside `T(omega_s)` (as `delta/4 < delta`). So it exists for
`|t| <= 1` (a trajectory that stays in a compact subset of the domain of
the field continues), and

    |Phi_s(x) - x| <= C_s p0^s   (inner),   <= C_s p0^(s+1)/rho   (outer).   (D_s)

**Composite.** Put `x_n = x` in `T(omega_n)` and `x_s = Phi_s(x_{s+1})`.
By induction `x_{s+1}` lies in `T(omega_{s+1})`: indeed
`x_s` lies in `T(omega_n + (n-s) delta/4)`, which is inside
`T(omega_{s})` since `omega_n + (n-s) delta/4 <= omega_s`
(`omega_s - omega_n = (n-s) delta`). So `Phi = Phi_6 o ... o Phi_{n-1}`
is defined on `T(omega_n)`. By the triangle inequality, with no Gronwall,

    |Phi(x) - x| <= sum_{s=6}^{n-1} |x_s - x_{s+1}| <= (n-6) C p0^6      (inner)
                                                    <= (n-6) C p0^7 / rho (outer),

using `p0^s <= p0^6` and `p0^(s+1) <= p0^7` for `p0 <= 1` (program:
`the_displacements_add_up_to_p6_and_p7`). This is item (2), on
`T(omega_n) supseteq T(sigma/2)`.

**Gronwall is used for the derivative, not the displacement.** The Jacobian
`J^t = D phi^t` solves `dJ/dt = DX(phi^t) J`. By Cauchy (one use of the
budget) `|DX| <= C_s' p0^s/delta`, and after shrinking `p*` to `<= delta/(2C')` that is `<= 1/2`,
so `|J^t| <= e^{1/2} < 2` for `|t| <= 1`. Hence `|D Phi_s| <= 2` and
`|D Phi| <= 2^(n-6)`, a constant of `n`. It is used in Part D below.

**Symplectic and `L`.** Each `Phi_s` is a time-one Hamiltonian flow, hence
symplectic for the form of the bracket used (`omega_{p0}`). The composite is
symplectic. By I2 `{L, G_s} = 0`, so `L o Phi_s = L` and `L o Phi = L`.
This is item (1). The map is injective because each factor is (its
inverse is in Part C), and a holomorphic injective map with invertible
derivative is a diffeomorphism onto its image. The derivative is invertible
since the map is symplectic.

## 4. Part C. The inverse

For an autonomous field, `phi^{-1}` (time minus one) is the inverse of
`phi^{1}` wherever the trajectory exists. So `Phi_s^{-1} = phi_{G_s}^{-1}`
exists on `T(omega_{s+1})` by the same argument as in Part B (speed
`<= delta/4`), with the same displacement bound (D_s).

**The image contains a tube.** Claim: `Phi_s(T(w)) supseteq T(w - delta/4)`
for `w <= omega_{s+1}`. Proof: let `y` in `T(w - delta/4)`. The reversed
trajectory from `y` for time 1 moves `<= delta/4`, stays in `T(w)`, and
ends at `x`, and `Phi_s(x) = y`. Let `U_s = Phi_s(U_{s+1})`, `U_n = T(omega_n)`.
By induction `U_s supseteq T(omega_n - (n-s) delta/4)`, using only that
the tubes `T(omega_n - (n-s-1) delta/4)` lie in the domain `T(omega_{s+1})`
of `Phi_s`. So `Phi(T(omega_n))` contains the tube of width

    omega_n - (n-6) delta/4 = sigma - (n-6) delta (5/4) >= 3 sigma/8,

(program: `the_inverse_tube_is_at_least_three_eighths`; at the lower
bound `(n-6) delta < sigma/2`). Call it `T(3 sigma/8)`.

**The composite inverse.** Let `y` in `T(3 sigma/8)`. By the claim, `y = Phi(x)`
for some `x` in `T(omega_n)`, with the forward chain `x_s` of Part B. Reversing
the chain, `x_{s+1} = Phi_s^{-1}(x_s)` is the time-minus-one map applied at
a point `x_s` that lies in `T(omega_{s+1} + delta/4)`, where the field
bound holds. So `Phi^{-1} = Phi_{n-1}^{-1} o ... o Phi_6^{-1}` on
`T(3 sigma/8)`, each factor being `(D_s)`-small. By the triangle inequality
`|Phi^{-1}(y) - y| <= (n-6) C p0^6` (inner), `(n-6) C p0^7/rho` (outer).
Same bounds as for `Phi`. This is item (3), the smaller tube being `T(3 sigma/8)`.

## 5. Part D. The energy identity and the C^m bounds

**Identity (I_s).** By I1 and the leaf, section 3: starting from
`E_6 = H0 + rho B - Psibar - (Psi - Psibar) + ...`, i.e.
`E_6 = H0 + rho B - Psibar + Z_6`, `M_6 = 0`, `Z_6 = -(Psi - Psibar)`
(weight 6 by I3, W3) one has on `T(omega_s)`

    E_s = H0 + rho B - Psibar + M_s + Z_s,   M_s weight 12, A M_s = M_s,
                                             Z_s weight s, A Z_s = 0.

**The step, with an exact remainder.** Let `F` be any of the pieces
`H0, rho B, -Psibar, M_s, Z_s` and `phi` the flow of `G = G_s`. Then
`d/dt (F o phi^t) = {F, G} o phi^t`, so

    F o phi^1 = F + {F,G} + int_0^1 (1-t) ({{F,G},G}) o phi^t dt.        (Taylor)

This is exact, with `J = 2`, and the remainder is an integral of an
analytic function on `T(omega_{s+1})`. No series is truncated and no
`ceil(n/6)` terms are needed (the leaf takes more terms than necessary).
For `F = H0` use `{H0, G} = -Z_s` (homological equation, I4), so
`{{H0,G},G} = -{Z_s, G}`; no size of `H0` enters. For `F = rho B` only its
field enters (W2).

Weights of what is not the cancelling term `{H0,G} + Z_s = 0`, and not
`{rho B, G}`:

    {-Psibar,G}: 6+s;   {M_s,G}: 12+s;   {Z_s,G}: 2s;
    remainder of H0: {Z_s,G}-type, 2s;   remainder of rho B: (s+3)+s;
    remainders of -Psibar, M_s, Z_s: at least (6+2s), (12+2s), 3s.

Every entry is `>= s+6` for `s >= 6` (program:
`the_weight_counts_of_the_rest_are_at_least_s_plus_six`). The remainders
are bounded because `|D phi^t| <= 2` (Part B) so composing with `phi^t`
keeps both the value and the first-derivative norm, and the weight
statements of I1 hold for the integrands on `T(omega_{s+1})` after the
Cauchy uses of the budget. Hence `rest` of weight `s+6 >= 12`.

**Update.** `M_{s+1} = M_s + A(rest)`, `Z_{s+1} = {rho B, G_s} + (rest - A rest)`.
`A{rho B, G_s} = {rho B, A G_s} = 0` (the circle action preserves `rho B`,
leaf section 3). So `A Z_{s+1} = 0` and `Z_{s+1}` has weight `s+3 >= s+1`.
After the step `n-1`: `E_n = E o Phi` equals

    H0 + rho B - Psibar + M_n + Z_n   on T(omega_n),

with `M_n = p0^12 D`, `D` of weight 0 (bounded by `C`) and `A D = D`, i.e.
constant on `g`-orbits, and `|Z_n|, |Z_n|' <= C p0^(n+2) <= C p0^n`.
`R = Z_n`. This is item (4) for sup norms on `T(omega_n)`. The point
"`Psi` at the new coordinates" is the same as "`Psibar` is not changed by
the maps": it is a function of the coordinates; composing `E` with `Phi`
puts the new coordinates into it, and all the change went into `rest`.

Note on `p0` and the full phase space. On the level set `{p(L) = p0}`
the map `Phi` of this lemma equals the full-phase-space composite, up to a
rotation about the `L` axis by an invariant angle (the `J6` remark of the
leaf); `E` is rotation invariant, so the identity is the same. The
displacement of the rotation is `O(p0^(s+1))`, inside `C p0^7`.

**Why `D` is constant on `g`-orbits.** `M_n = M_6 + sum A(rest_s)`, and each
`A(.)` is invariant under `g` (the mean over a group is invariant under
the group). That is the only property used.

**The C^m passage.** Let `W_real` be the real tube of width `sigma/4`:
the real points within `sigma/4` of the real domain (inside the real
domain's `sigma/4`-interior if it has boundary). For `x` in `W_real`
the closed polydisc of radius `r = sigma/8` around `x` (in the real and
imaginary parts of the coordinates, in the chart of the tube) lies in
`T(sigma/4 + sigma/8) = T(3 sigma/8)`, which lies in `T(sigma/2)` and in
the inverse tube of Part C. Cauchy's estimate in `N` variables for `F`
holomorphic on this polydisc gives, for each multi-index `a`,
`|d^a F(x)| <= a! r^{-|a|} sup |F|`. So

    ||F||_{C^m(W_real)} <= C(m, N) sigma^{-m} sup_{T(3 sigma/8)} |F|        (Cauchy)

(program: `the_cauchy_strip_fits_inside_the_inverse_tube`; the width
`3 sigma/8` is the one that serves both `Phi` and `Phi^{-1}`). Apply it to
`F = D` (sup `<= C`), `F = R/p0^n` (sup `<= C`), and to the components of
`Phi - id` and `Phi^{-1} - id` too, to get the `C^m` form of the
displacement. The `N` here is the real dimension of the chart: a number.
The constant has no `p0`. This is the end of item (4). The `C^m` norm
does not need the number of Cauchy uses to be small: it is a **final**
loss, taken once, after the `n - 6` steps, from the unused width.

**Item (5).** Every constant above comes from I1 to I4, which hold with
sup norms over `x` in `T(sigma)` and `p0` in `P`, with `|p0|`. The steps
(flow existence, Gronwall, Taylor, Cauchy) are done for each fixed
`p0`, with constants that do not depend on it. If `p0` is complex, the
ODE is holomorphic in `x` (complex time not needed, `t` is real) and the
field bounds use `|p0|^s`. Holomorphy of `G_s, Phi, D, R` in `p0` follows
from I5 and holomorphic dependence of the flow on parameters, so the
identity extends, and no constant degrades. This is what I5 is for.

## 6. Corrections to the wording, and what was not needed

1. **Gronwall.** The displacement bound is the triangle inequality plus the
   field bound. Gronwall is needed for `D phi^t`, which enters the remainder
   estimates, and for derivative bounds on `Phi`. The sum `sum C p^s/delta`
   in the statement is right; no Gronwall amplification multiplies it.
2. **"Conformally symplectic".** `Phi` is exactly symplectic for the form
   `omega_{p0}` (outer bracket `p0/rho`). In the scaled coordinates this
   form is not a constant multiple of the standard one (inner part
   unscaled, outer part scaled), so against the standard form the map is
   not conformal. "Conformally" should be dropped, or read as "symplectic
   for `omega_{p0}`, which is conformal to the original form on the outer
   block". Nothing later should use a single conformal factor.
3. **Real tube and Cauchy radius.** The statement takes the Cauchy
   strip to be of width `sigma/4` on a tube of width `sigma/2`, leaving a
   real tube of width `sigma/4`. That is right for the forward map. For
   the inverse the image only has width `3 sigma/8` (Part C), so the
   strip is `sigma/8`, not `sigma/4`. The real tube is still `sigma/4`
   wide. The constant in (Cauchy) changes only by `2^m`.
4. **Time-one maps "for the p0-bracket".** The maps live on the fibre `p = p0`
   (a parameter), and are the frozen-`p0` flows. The full-space maps
   differ by a rotation (Part D note). Items (1) to (4) are stated for the
   frozen maps; that is the sense in which "`E o Phi`" is read.
5. **`n >= 13` and `n - 6` steps.** The proof needs `n >= 7` only. The
   term `p0^12 D` is absorbed into `R` for `n <= 12` (leaf section 1). For
   `n >= 13` the claim as stated is non-vacuous; the proof is unchanged.
6. **`R` is better than asked.** `Z_n` has weight `n+2`, since step `n-1`
   gives `Z_n` weight `(n-1)+3`. The claim `p0^n` is a weaker statement.
   Not used.

## 7. What is not shown

* **Reality (hidden assumption, not in I1 to I5).** The statement has `Phi` a
  diffeomorphism of the real tube `W_real` onto its image, and `D`, `R` real
  `C^m` functions. For that, each `G_s` must be real on real points for real
  `p0` (so `Phi` maps real points to real points). This holds if `E`, `Psi`
  are real and `chi`, `A` preserve reality (`chi` has a real weight `s - pi`
  and `omega` real on the real set), which is plausible but is **not shown
  here** and not stated in I1 to I5. Without it the `C^m` bounds hold for
  `Phi` as a map from `W_real` into complex space only.
* The Cauchy radius: for `|a| <= m` the bound `a! r^(-|a|)` is `<= m! r^(-m)`
  only for `r <= 1`; the constant `C(m, N, sigma)` absorbs it (it already
  depends on `sigma`).

* I1 to I5. They are the earlier r2-g1 lemmas and are not in the
  repository. If any of them fails, the assembly stands only in the part
  not using it. In particular I5 is needed only for item (5), I3 and I4
  for the weight claims.
* The constant `k0` (number of Cauchy uses per step) is not counted
  exactly; it is a fixed number, since each step takes a bounded
  number of brackets and one flow Jacobian. A line-by-line count is not
  given. Only its finiteness and independence of `p0` is used.
* The treatment of the boundary of the real domain (the "`w`-interior"
  in Part A) is stated, not worked.
* The three sorries in the program: I1 to I5, the flow theory of Parts B
  to D, Cauchy in several variables. The last two are textbook. They are
  **from memory**, not looked up.

## 8. Verdict

`proved-conditional`. The assembly gives items (1) to (5), with the three
wording corrections of section 6 (Gronwall, conformal, strip width for
the inverse). It does not say the earlier lemmas are true. After they exist,
the three sorries of `h21-equivariant-normal-form` (Cauchy for finitely many
steps, shape of the real system, rotation invariance and constancy of
`p`) are replaced by I1 to I5, as in the plan, and the analytic-to-`C^m`
passage is the Cauchy step of Part D.
