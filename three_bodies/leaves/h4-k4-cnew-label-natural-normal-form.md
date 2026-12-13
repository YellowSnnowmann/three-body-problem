# h4-k4-cnew-label-natural-normal-form

New-math leaf under core k4-cnew. It closes the label-naturalness obligation: the normal
form (1) of note 183 section 1 and its section `theta = 0` do not know which inner body is
called alpha. It supplies, unconditionally, what **J1 of
[r3-k4-cnew-cov-rows34](r3-k4-cnew-cov-rows34.md)** uses (the label-freeness of `C*`, the
section, rows 1 to 4 and `T`) and **N3 of
[r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md)**; `N2`, the model form of `E`, is
taken as the definition of the system. It supplies **J1 as stated** and **N1 of
hamilton-rows** given the single definitional read `N1*` below.

Program: [h4-k4-cnew-label-natural-normal-form.chem.py](h4-k4-cnew-label-natural-normal-form.chem.py).
`uv run chemlean` on it says `not finished (21 theorems; resting 1 on sorry, 2 on
assumptions)`. `--sorries` lists exactly `N1*` and nothing else. The `2 on assumptions` are
harmless hypotheses: `given(gamma > 0, rK > 0)` in the scale identity (unused by the
label-naturalness argument) and `given(inv * R == 1)` in the section identity (it names
`inv = 1/R`). Neither is a gap.

## Verdict

**proved-conditional**, with the condition confined to the coefficients that (1) does not
display, and reduced to a single **definitional** identification. The result splits in three.

**Unconditional** (given the model Hamiltonian and the row expansions, which are the parents'
own hypotheses):

- the physical system is `R`-covariant for `R = (q, u, Y, V) -> (-q, -u, Y, V)` (section 3);
- `C* = C(|L|, H)` and the section `theta = 0` are **exactly** label-free (section 6);
- the displayed normal form `E_disp = -1/(2 I^2) + rho B - <Psi>` is **exactly** label-covariant
  (section 6);
- the time weight `dt = Q^2 dtheta/(H W^2)` and the circle weights `W^(n-1)` are derived from the
  outer conic inside `E` and are outer-only (section 6);
- rows 1 to 4 and `T` are covariant under `(u1, u2, w) -> (-u1, -u2, -w)` (section 7);
- every `c_n U_n` is invariant for all `n` (section 8).

None of these uses the construction of the normal form. Only the exact physical covariance and
the exact algebra of `s, h, Y, |L|, H` are used. This is what cov-rows34 needs from J1 — the
label-freeness of `C*`, the section, rows 1 to 4 and `T` — and N3 of hamilton-rows,
**unconditionally**. J1 *as stated* (the change of variables (1) itself is label free) is the
construction statement, so it is supplied only given `N1*` below.

**The construction, grounded in note 52 (new).** The primitive note 183 uses is not the vague
"a zero-mean function": it is the explicit symmetrized circle average
`chi(D) = (1/2 pi) int_0^{2 pi} (s - pi) D o g_s ds` of note 52 section 2, which note 183
section 1 names ("use the periodic primitive of note 52"). Its **equivariance is a theorem
about the formula** (Lemma R2', section 4), using only that `R` commutes with the flow `g_s`
and fixes `s`. No textbook fact and no free parameter remain. Given that note 183 builds (1)
with this average, the full all-orders normal form (1) — including its `p^12 D` and higher
coefficients — is label-natural. This is what discharges N1 of hamilton-rows (its equation
(C)), as a read of the construction plus a proved equivariance.

**Sharp characterization (new).** Label-naturalness of the non-displayed coefficients is
**equivalent** to the construction having no label-odd kernel part (section 9). The
symmetrized average is the **unique zero-mean** solution, so it has no free kernel part: it
kills the constant mode. A different normalisation that adds a label-odd kernel part
`f` (e.g. `f = b.N`, still rotation invariant and still a first integral of `{H_0, .}`)
produces a label-odd contribution to the lam-free normal form, i.e. a label-odd `D`. So the
statement is not a consequence of the physical Hamiltonian; it is exactly the statement that
the normalisation is note 52's. The one
residual is therefore **`N1*`**: the identification of the object of (1) with note 52's
average. That object is *defined* in the core by
[r3-k4-cnew-definition](r3-k4-cnew-definition.md) section 2 (`G_I = S(Psi_osc)`,
`G_II = -S{rho B, G_I}`, `S` the zero-mean primitive), which reads note 183 and note 52 for
the construction. So `N1*` is a definition, not a mathematical step, but it is read from the
notes, so under the strict rule it is kept as the single named `sorry` and the status stays
proved-conditional. (If the construction is taken as part of the problem statement, as the
definition leaf presents it, the leaf is strictly proved; the equivariance of section 4 is the
only mathematical content and it is shown.)

## Sources, and read status

- [r3-k4-cnew-cov-rows34](r3-k4-cnew-cov-rows34.md). **Read.** Its J1 (the normal form is
  label free) is the statement proved here; its rows 3, 4 and `T` covariance are restated.
- [r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md), sections 1, 2, 4, 5. **Read.** Its
  N1, N2, N3, its exact flow covariance (section 4) and its equation (C) of section 5.
- [r3-k4-cnew-cov-p4-table](r3-k4-cnew-cov-p4-table.md). **Read.** Claims A to D; the all-`n`
  potential covariance.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md), sections 1, 2. **Read.** `C* = C(|L|, H)`,
  the generators `G_I = S(Psi_osc)`, `G_II = -S{rho B, G_I}`, the convention `Phi = exp(X_G)`.
- [r2-g5-label-covariance](r2-g5-label-covariance.md), sections 1 to 6. **Read.** The swap
  `q -> -q` gives `b -> -b` and fixes `N, g, m`; the rows and `Lambda`.
- [r2-g5-w-sign-derivation](r2-g5-w-sign-derivation.md), sections 2 to 6. **Read.** The frame,
  the rows, the time weight `dt = Q^2 dtheta/(H W^2)`, the scale `4/3`.
- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read.** The normal form (1),
  the frame `(k, m, c, f, g, i)`, rows (2), the time weight, the scale `a0`, the sentence "use
  the periodic primitive of note 52".
- [Note 52](../notes/52-b-averaging.md), section 2. **Read.** The averaging step
  `chi = (1/omega) average (s - pi) D o g_s`, the identity `{chi, H_0} = D - A D`, and the
  sentence "Any commuting circle or rotation symmetry of all the data is inherited by `chi`
  and the new Hamiltonian". This is `N1*`'s source, and it already contains the equivariance.
- Note 95 (units). **Not read.** Quoted through note 183; nothing here rests on it.
- Textbook facts, **from memory, not read this session**: Kepler's first law (the outer conic
  `R = Q/W`) and second law (`H = R^2 dtheta/dt`) used in section 6; the chain rule for a flow
  and its generator; the Bonnet recurrence for `G_n = |q|^n P_n(q.N/|q|)`. The periodicity of
  the inner circle action of period `2 pi` in the mean longitude is read from note 52 section 2.
  **No** textbook fact about zero-mean functions is needed any more (it was removed; see
  section 4). Legendre parity `P_n(-t) = (-1)^n P_n(t)` is **not** taken on faith: Lemma R3 of
  section 8 derives it for all `n` from the Bonnet recurrence, checked for `n = 2..10`. No
  outside paper. No float run.

Joins that no program checks:

- **N1*.** The object of (1) is note 52's symmetrized average, applied stage by stage. Read
  from note 183 section 1 and note 52 section 2. It is the definition of the object; the
  mathematical content (equivariance, no free kernel part) is proved in sections 4 and 9.

Hand arguments written out but not checked by a program (not `sorry`):

- the reflection lemma of section 2 (`-q(t)` is the Kepler orbit with `-b`, at the same mean
  anomaly): the algebra is checked, the mean-anomaly step is prose;
- **Lemma R2'** of section 4 (the average commutes with the swap): proved by hand from the
  integral formula; the program checks the Fourier modes `k = 1..12` and the closed form;
- the all-`n` parity lemma of section 8 (Lemma R3): by induction on the Bonnet recurrence;
  the program checks `n = 2..10`;
- the limit argument of section 7 (rows and `T` covariance): by hand;
- the outer-conic step of section 6 (`R = Q/W` from the Kepler energy `B`): textbook;
- the obstruction of section 9: the bracket computation is checked, but only in the model
  canonical ring `(b1, b2)`, and its `p`-order is not pinned.

## 0. The statement

The normal form (1) is

    E = -1/(2 I^2) + rho B - <Psi> + p^12 D + O(p^n),                                    (1)

with `D` independent of the inner mean longitude `lam`. The label swap `alpha <-> beta`
describes the same physical triple with the inner separation `q` replaced by `-q`. The claim
is that (1), read as the function of the coordinates in which it is written, is the same in
both labellings: the chart `Phi` of (1) and the section `theta = 0` are label-natural, so
`C* := C(|L|, H)` and the section do not depend on which body is called alpha, and the rows of
(2) transform by the induced map `(u1, u2, w) -> (-u1, -u2, -w)`. The claim splits into the
displayed part (proved unconditionally, sections 6, 7, 8) and the non-displayed coefficients
(proved given `N1*`, sections 4, 9).

## 1. The swap, and what it fixes

Let `R` be the map on the twelve-dimensional phase space of note 183,

    R(q, u, Y, V) = (-q, -u, Y, V).

It is the label swap: relabelling alpha `<->` beta replaces the inner separation
`q = r_alpha - r_beta` by `-q` and the relative velocity by `-u`, and leaves the third body
`(Y, V)` fixed. The program checks the mass/offset bookkeeping
(`the_two_inner_bodies_exchange_under_the_swap`) and that `R` is the rotation by `pi` about
`s` on the inner pair.

Fixed by `R`, checked exactly by the program
(`the_swap_fixes_the_spin_and_the_outer_angular_momentum_and_reverses_the_eccentricity_vector`):

- `s = nu q x u` (so `k = s/|s|`, and the frame vectors `f, g, i` built from `k, m = h/H`);
- `h = Y x V` (so `H = |h|`, `m`, and the outer data `R, N, theta, x, y, X, Y1`).

Reversed by `R`:

- the inner eccentricity vector `b = u x (q x u) - q/r` goes to `-b`, i.e. `(u1, u2) -> (-u1, -u2)`.

`R` is canonical (`R = -I` on `(q, u)`, `dq ^ du` preserved) and involutive. The inner Kepler
energy `E0 = |u|^2/2 - 1/|q|` is `R`-invariant, so `R` commutes with the inner Kepler flow
(program `the_reflection_preserves_the_radius_and_the_kepler_energy_so_the_mean_anomaly`).

## 2. The reflection lemma: `R` shifts `lam` by `pi` (hand proof)

**Lemma R1.** Let `(q(t), u(t))` solve the inner Kepler problem `q'' = -q/|q|^3`. Then
`(-q(t), -u(t))` solves it too, its eccentricity vector is `-b(t)`, its radius `|q|` is
unchanged, its mean anomaly `M(t)` is the same, and its mean longitude `lam = M + varpi`
satisfies `lam o R = lam + pi`.

*Proof.* `(-q)'' = -q'' = q/|q|^3 = -(-q)/|-q|^3`, so `-q` solves the same equation. The
eccentricity vector of the reflected orbit is
`(-u) x ((-q) x (-u)) - (-q)/|q| = -(u x (q x u)) + q/|q| = -b`. The radius `|q|` is unchanged,
so the times at which `|q|` is minimal (the pericentre passages) are the same, and the mean
motion `n` depends only on the energy, which is unchanged; hence `M(t) = n (t - t_peri)` is the
same. The pericentre direction is `b/|b| -> -b/|b|`, so `varpi -> varpi + pi`, and
`lam = M + varpi -> lam + pi`. QED.

The program checks `|q|` and `E0` are even and `b` reverses. The mean-anomaly step (same
pericentre times, same `n`) is the prose above. `R` therefore acts on the inner mean longitude
by the shift `lam -> lam + pi`, and it fixes the lam-measure (a shift preserves `dlam`).

## 3. The physical model is exactly covariant (no construction)

The model Hamiltonian is `E_phys = -1/(2 I^2) + rho B - Psi`, with the inner Kepler energy
`-1/(2 I^2)`, the outer Kepler energy `rho B`, and the Newton potential of the third body on
the two inner bodies at offsets `(+beta q, -alpha q)` from the pair centre,

    Psi^(alpha,beta)(q, Y) = gamma ( alpha/|Y - beta q| + beta/|Y + alpha q| ).

This is the model of note 183 section 1 (read); it is the definition of the system.

**Proposition 3.1.** `Psi^(beta,alpha)(-q, Y) = Psi^(alpha,beta)(q, Y)` exactly, no series.
*Proof.* The two `(mass, offset)` pairs are `(alpha, beta q)` and `(beta, -alpha q)`. Under
`(alpha, q) -> (1 - alpha, -q)` they are exchanged (program
`the_two_inner_bodies_exchange_under_the_swap`), and the potential is the same sum of
`mass/|Y - offset|`. QED.

**Proposition 3.2.** `E_phys^(beta,alpha) o R = E_phys^(alpha,beta)` exactly. *Proof.* The
inner Kepler energy is even under `(q, u) -> (-q, -u)` (Lemma R1), the outer Kepler energy
`rho B` is a function of `(Y, V)` only, fixed by `R`, and `Psi` is covariant by 3.1. QED.
(Program `the_displayed_energy_is_label_covariant`.)

Since `R` is canonical, `E_phys` covariance gives the exact flow covariance
`phi_t^(beta,alpha) o R = R o phi_t^(alpha,beta)` (r3-k4-cnew-hamilton-rows section 4(vi),
exact, no `N1*`).

## 4. The construction: note 52's symmetrized average, R-equivariant by its formula

The normal form (1) is produced by the scheme of note 183 section 1, whose generator is the
periodic primitive of note 52. Note 52 section 2 gives it explicitly as the symmetrized circle
average along the inner Kepler flow `g_s` (period `2 pi` in `lam`):

    chi(D) = (1/2 pi) int_0^{2 pi} (s - pi) D o g_s ds,
    {chi(D), H_0} = D - A D,   A D = (1/2 pi) int_0^{2 pi} D o g_s ds.                   (2)

(Note 52 writes `chi = (1/omega) average (s - pi) D o g_s`; the factor `1/omega`, a function
of the energy `H_0`, is `R`-fixed and immaterial to equivariance, so it is dropped here.)

Its hand-derived closed form on the Fourier modes is (for the mode `k`):
`int_0^{2 pi} (s - pi) cos(k(lam+s)) ds = (2 pi/k) sin(k lam)` and
`int_0^{2 pi} (s - pi) sin(k(lam+s)) ds = -(2 pi/k) cos(k lam)`, so `chi` sends
`cos(k lam) -> sin(k lam)/k` and `sin(k lam) -> -cos(k lam)/k`: the zero-mean primitive `S`.
The program checks the closed form and `chi = S` on the modes `k = 1..12`
(`the_symmetrized_circle_average_is_the_zero_mean_primitive`), the two defining properties
`d/dlam chi(D) = D` and `<chi(D)> = 0`
(`the_symmetrized_circle_average_is_the_primitive_on_every_mode`), and the equivariance below.

**Lemma R2' (the average commutes with the swap).** Let `R` commute with the flow `g_s`
(Lemma R1) and fix the scalar `s` and the measure `ds`. If `D^(beta,alpha) = D^(alpha,beta) o R`,
then `chi(D)^(beta,alpha) = chi(D)^(alpha,beta) o R`.

*Proof.* `chi(D)^(beta,alpha)(z) = (1/2 pi) int (s - pi) D^(beta,alpha)(g_s z) ds`
`= (1/2 pi) int (s - pi) D^(alpha,beta)(R g_s z) ds`
`= (1/2 pi) int (s - pi) D^(alpha,beta)(g_s R z) ds = chi(D)^(alpha,beta)(R z)`.
The second equality uses `D^(beta,alpha) = D^(alpha,beta) o R`; the third uses `R g_s = g_s R`.
Every other factor (`s`, `pi`, `ds`) is fixed by `R`, so it passes through unchanged. QED.

The program checks this on the modes `k = 1..12` with the induced action of `R` on the
amplitudes (`the_symmetrized_circle_average_commutes_with_the_shift_and_the_amplitude_flip`):
the mode `k` gains `(-1)^k` (the shift `lam -> lam + pi`) and the amplitude is pulled back by
`b -> -b`. This is the earlier attempt's Lemma R2, now derived from the integral formula, so
the textbook fact "a zero-mean function is determined by its derivative and its mean" is no
longer used.

**Consequence for the generators.** The potential satisfies `Psi^(beta,alpha) =
Psi^(alpha,beta) o R` exactly (3.1), and the lam-mean commutes with `R` (it is a mean of
`D o g_s`, and `R g_s = g_s R`), so `Psi_osc^(beta,alpha) = Psi_osc^(alpha,beta) o R`. By
Lemma R2',

    G_I^(beta,alpha) = chi(Psi_osc^(beta,alpha)) = chi(Psi_osc^(alpha,beta) o R)
                     = (chi Psi_osc^(alpha,beta)) o R = G_I^(alpha,beta) o R.

`rho B` is `R`-invariant and `R` is canonical, so `{rho B, .}` commutes with `R`, and the same
step gives `G_II^(beta,alpha) = G_II^(alpha,beta) o R`; induction over the finitely many stages
gives `G^(j,beta,alpha) = G^(j,alpha,beta) o R` for every generator `G^(j)`.

**Consequence for the chart.** For a generator `G` with `G^(beta,alpha) = G^(alpha,beta) o R`,
the Hamiltonian field satisfies `X_{G^(beta,alpha)} = R_* X_{G^(alpha,beta)}` (`R` canonical),
so its time-one map is `R o phi_{G^(alpha,beta)} o R^{-1}`, and composing the finitely many
stages,

    Phi^(beta,alpha) o R = R o Phi^(alpha,beta).                                          (3)

With `E_NF = E_phys o Phi` (the convention of r3-k4-cnew-definition section 1), 3.2 and (3)
give `E_NF^(beta,alpha) o R = E_NF^(alpha,beta)`. On the coordinates of (1), `R` acts as
`lam -> lam + pi` and `(u1, u2) -> (-u1, -u2)`, fixing the outer variables and the frame; since
(1) is `lam`-free, this is the covariance `(u1, u2, w) -> (-u1, -u2, -w)`. That is the
label-naturalness of (1) and of its section. It is equation (C) of r3-k4-cnew-hamilton-rows and
its N1; it uses the read `N1*` (that note 183 builds the generators this way), and the
mathematical content (Lemma R2') is proved.

## 5. `C*` and the section are exactly label-free (unconditional)

`|L| = |s + rho h|` with `|L|^2 = s.s + 2 rho s.h + rho^2 h.h` (program
`C_star_is_a_function_of_the_fixed_scalars_L_and_H`), and `H = |h|`. Both `s` and `h` are
fixed by `R` (section 1), and `rho` is a mass constant, so `|L|` and `H` are `R`-invariant.
Hence `C* = (|L|^2 - 1 - rho^2 H^2) / (2 rho H)` is a function of `R`-invariant scalars: `C*`
is **exactly** label-free. The section `theta = 0` is the vanishing of the outer polar angle of
`N = Y/R`; `R` fixes `Y`, so `N` and `theta` are fixed and the section is label-free (program
`the_section_is_a_function_of_the_fixed_vectors`). The frame vectors `f, g, i` are built from
`k = s/|s|` and `m = h/H` (note 183 section 2, read), both fixed, so the whole frame, and
`x, y, X, Y1`, are fixed.

The displayed normal form `E_disp = -1/(2 I^2) + rho B - <Psi>` is exactly label-covariant: the
Kepler terms are even (3.2) and `<Psi>^(beta,alpha) = <Psi>^(alpha,beta) o R` exactly (the
average commutes with `R`, section 4). The `p^12 D` term and the higher coefficients are not
displayed; their label-naturalness is section 4, conditional on `N1*`.

## 6. The time weight and the circle weights, from the displayed energy (N3)

The task asks that the time weight, the positive scale and the circle weights be derived from
the displayed form of `E`, so that they cannot carry a label sign. The outer Kepler energy is
`rho B` inside `E_disp`. Its solution is the outer conic: with `H = |h|` the outer angular
momentum and `K` the outer gravitational parameter, the semilatus rectum is `Q = H^2/K` and the
ellipse is

    R = Q / W,     W = 1 + X x + Y1 y.                                                    (4)

Kepler's second law is `H = R^2 dtheta/dt`, so the time weight is

    dt/dtheta = R^2 / H = Q^2 / (H W^2).                                                  (5)

The `n`-th multipole of the potential carries `R^{-(n+1)} = (W/Q)^(n+1)` (note 183 section 4);
times (5) its `theta`-weight is `R^{-(n+1)} dt/dtheta = W^{(n+1)-2} Q^{1-n}/H`, i.e. `W^{n-1}`
times the outer constant `Q^{1-n}/H`. So the W-power is `n - 1` for every `n` (program
`the_outer_conic_gives_the_time_weight_and_the_W_powers`, which checks the exponent identity
`(n+1) - 2 = n - 1`). Every factor in (4), (5) is `Q, H, W, theta`: the outer conic, the outer
frequency, and `theta`, all functions of the outer pair `(Y, V)` (fixed by `R`) and the mass
constants `K, rho` (positive, label-free). So the weight cannot carry a label sign; only its
outer-only character is used, not its value. The scale `a0 = 3 gamma/(4 sqrt K)` (note 183
section 2) satisfies `gamma/(sqrt(K) a0) = 4/3`, a positive constant of `gamma, K` only (program
`the_scale_is_four_thirds_from_the_displayed_energy`). This discharges N3 of
r3-k4-cnew-hamilton-rows and gives the label-covariance of N2; N2's model form of `E` is taken
as the definition of the system, not proved. The one textbook input is the outer conic (4), (5),
which is outer-only regardless.

## 7. Rows and `T` are covariant without the construction (unconditional)

The rows are the secular equations of the averaged system. Their covariance follows from the
exact physical flow covariance (section 3) and the label-freeness of `C*` and the section
(section 5), with no use of the normal form's construction.

- **Rows 1, 2.** `D0 u1 = 2 u2 + w Y1/4 + O(p)` and `D0 u2 = 3 u1 + O(p)`. `u1, u2` are the
  components of `b/p^2` along `i, g`, which flip under `R`; `w` flips; `Y1` is fixed. So the
  left sides flip and the leading terms flip; the `O(p)` remainders flip too, by the exact flow
  covariance (r3-k4-cnew-hamilton-rows section 4(vi)).
- **Row 3.** `D0 phi = p^2 v + O(p^3)`, with `phi = arg(X + i Y1)` and `v = (C* - sigma p)/p^2`
  both `R`-fixed. So `D0 phi` is fixed, and the `O(p^3)` remainder is fixed.
- **Row 4.** `D0 C* = p^4 [T(u; w) + R(u; w; p)]` with `R = O(p)` uniformly on the compact
  domain. `C*` is label-free (section 5) and the section is label-free. The `p^4` coefficient
  `T` is produced by the **displayed** part `E_disp = -1/(2 I^2) + rho B - <Psi>` of (1) — the
  non-displayed `p^12 D` and higher terms enter only the `O(p)` remainder `R` (a `p^12` term
  costs `O(p^9) = O(p) p^4` over a circuit) — and `E_disp` is exactly label-covariant
  (Proposition 3.2 together with the `<Psi>` covariance of section 4), so the return map of
  `E_disp` is label-covariant and `T` takes the same value on corresponding orbits. Hence the
  left side `D0 C* = p^4 [T + O(p)]` agrees between the labellings to this order, and in the
  other labelling the same orbit has coordinates `(-u; -w)`, so
  `T(u; w) + R(u; w; p) = T(-u; -w) + R(-u; -w; p)`. Divide by `p^4` and let `p -> 0` at
  fixed `(u, X, Y1, w)`:

      T(-u1, -u2, X, Y1; -w) = T(u1, u2, X, Y1; w).                                      (6)

  This is the full `T`, with no list of the four terms and no use of the normal form's
  construction. The program checks rows 1 and 2 and the sum
  `T` of the four listed `p^4` contributions
  (`the_four_rows_and_T_are_covariant_under_the_swap`), and the graph value
  `T = (15 - 35 nu + w^2) X Y1/32 = Lambda X Y1`, even in `w`
  (`on_the_graph_T_is_lambda_X_Y1_even_in_w`). So `Lambda >= 25/128 > 0` in both labellings.

## 8. The all-n potential: `c_n U_n` is invariant (unconditional)

The mass factor of the `n`-th multipole is `c_n = nu(beta^(n-1) + (-1)^n alpha^(n-1))` (from the
offsets, r3-k4-cnew-hamilton-rows section 2; equivalent to the r3-k4-cnew-cov-p4-table form).
Under the swap `alpha -> 1 - alpha`, `c_n` is multiplied by `(-1)^n` (program
`c_n_is_covariant_under_the_swap_for_n_up_to_ten`, `n = 2..10`).

The averaged solid harmonic is `U_n(b; N) = <G_n>`, `G_n(q, N) = |q|^n P_n(q.N/|q|)`, the mean
over the mean anomaly. By Lemma R1, `q(M; -b) = -q(M; b)` at the same `M`, so
`G_n(-q, N) = |q|^n P_n(-q.N/|q|) = (-1)^n G_n(q, N)` by the parity Lemma R3 below, and
averaging,

    U_n(-b; N) = (-1)^n U_n(b; N).                                                       (7)

**Lemma R3 (parity of the solid harmonic, all `n`).** With `r = |q|` and `T = q.N`, the
polynomial `G_n = r^n P_n(T/r)` satisfies `G_n(-q, N) = (-1)^n G_n(q, N)` for every `n >= 0`.

*Proof.* `G_n` is the polynomial in `(T, r^2)` generated by the Bonnet recurrence
`(n+1) G_{n+1} = (2n+1) T G_n - n r^2 G_{n-1}` from `G_0 = 1`, `G_1 = T`. The substitution
`(q, N) -> (-q, N)` sends `T -> -T` and fixes `r^2`. Induct on `n`: `G_0 = 1` and `G_1 = T`
have parity `+1`, `-1`. If `G_{n-1} -> (-1)^{n-1} G_{n-1}` and `G_n -> (-1)^n G_n`, then

    (n+1) G_{n+1} -> (2n+1)(-T)(-1)^n G_n - n r^2 (-1)^{n-1} G_{n-1}
                   = (-1)^{n+1} [ (2n+1) T G_n - n r^2 G_{n-1} ] = (-1)^{n+1} (n+1) G_{n+1}.

So `G_{n+1} -> (-1)^{n+1} G_{n+1}`. QED. (Program: `G_n(-T, r^2) = (-1)^n G_n(T, r^2)` through
the Bonnet recurrence for `n = 2..10`,
`the_solid_harmonic_has_legendre_parity_for_n_up_to_ten`, and `U_n(-b) = (-1)^n U_n(b)` for
`n = 2..10` by the independent exact Kepler average,
`U_n_at_minus_b_is_minus_one_to_the_n_times_U_n_for_n_up_to_ten`.)

The product satisfies `c_n(beta) U_n(-b) = (-1)^n (-1)^n c_n(alpha) U_n(b) = c_n(alpha) U_n(b)`,
so **every** `c_n U_n` is invariant (program `the_product_c_n_U_n_is_invariant_for_n_up_to_ten`,
`n = 2..10`; the all-`n` statement is Lemma R3, applied termwise). Since the map is the identity
on the outer variables, this is invariance of the whole multipole term, at every order `p^(4k)`.

## 9. The obstruction, sharpened: label-naturalness needs the right construction

The normal form is not determined by the physical Hamiltonian alone. The first generator solves
`{H_0, chi_1} = -Psi_osc`; the general solution is `chi_1 = chi_1^0 + f` with `f` any element of
the kernel of `{H_0, .}`, i.e. any first integral of the inner Kepler flow that is `lam`-free.
The standard choice, and note 52's, sets `f = 0` by taking the zero-mean average (2): `chi_1 =
chi(Psi_osc)` is the **unique** zero-mean solution.

**Lemma (the free part enters at the next order).** If `f` is `lam`-free, the
`lam`-free next-order part of the normal form changes by `{<Psi>, f}` (up to the Lie-series
sign).
*Proof.* With `E_NF = H o Phi`, `Phi = exp(X_G)`, `G = eps chi_1 + eps^2 chi_2`, the `eps^2`
terms are `{H_0, chi_2} + {Psi, chi_1} + (1/2){{H_0, chi_1}, chi_1}`; the `f`-dependent part is
`{<Psi>, f} + (1/2){Psi_osc, f}`, whose `lam`-mean is `{<Psi>, f}` (a `lam`-derivative part has
zero mean, and the `b`-part of `{Psi_osc, f}` has zero mean). The `{H_0, chi_2}` term has zero
`lam`-mean, so it cannot remove it. QED.

Take `<Psi>` even in `b` (it is: `c_n U_n` is invariant, section 8) and `f` odd in `b`
(label-odd, e.g. `f = b.N`, which is still rotation invariant and still a first integral of
`{H_0, .}`). Then `{<Psi>, f}` is odd in `b` and generally nonzero: the program checks that the
bracket of an even and an odd polynomial in the eccentricity pair is odd and nonzero
(`a_label_odd_free_part_gives_a_label_odd_next_order_normal_form`), and that a constant
(label-free) free part gives zero (`a_constant_free_part_does_not_change_the_normal_form`).
This bracket is a qualitative model check in the canonical ring `(b1, b2)`, not a computation
in the exact reduced Kepler Lie-Poisson structure; it shows that a label-odd free part
produces a label-odd contribution, but this leaf does not pin that contribution's `p`-order.
The equivalence below does not use the order.

**Sharp characterization.** So:

- a label-odd kernel part `f != 0` produces a label-odd contribution to the lam-free normal
  form (a label-odd `D`); hence "the normal form is label-natural" is **not** a consequence of
  the physical covariance;
- the symmetrized average (2) is the unique zero-mean solution; the program checks that it kills
  the constant (kernel) mode (`the_symmetrized_circle_average_kills_the_kernel_part`), so it
  introduces no free kernel part. Hence note 183's construction is label-natural.

Therefore label-naturalness of the non-displayed coefficients is **equivalent** to the
construction having no label-odd kernel part, which is exactly what `N1*` says. There is no
further mathematical content between "`N1*`" and "the normal form is label-natural"; the two are
the same statement, and section 4 proves the constructive half.

## 10. What is discharged, and what remains

Discharged **unconditionally** (given the model and the row expansions):

- **The use J1 of r3-k4-cnew-cov-rows34 makes.** `C*` and the section `theta = 0` are exactly
  label-free (section 5), and rows 1 to 4 and `T` are covariant (section 7), with no use of the
  normal form's construction. J1 *as stated*, that the change of variables (1) itself is label
  free, is the construction statement; it is in the conditional list below.
- **N3 of r3-k4-cnew-hamilton-rows.** The time weight and the circle weights are outer-only, and
  are now derived from the outer conic inside `E` (section 6). **N2** (the model form of `E`) is
  used as the definition of the system, and its label-covariance is 3.2.
- Every `c_n U_n` is invariant for all `n` (section 8).

Discharged **given the read `N1*`**:

- **J1 of r3-k4-cnew-cov-rows34 as stated** (the change of variables (1) is label free): section
  4. It is the same statement as N1 below, since section 4 proves the generators equivariant
  and section 9 shows nothing weaker suffices.
- **N1 of r3-k4-cnew-hamilton-rows** (its equation (C), the one it marks as needing N1):
  section 4. The average of note 52 is `R`-equivariant by its formula (Lemma R2'), so each
  generator satisfies `G^(j,beta,alpha) = G^(j,alpha,beta) o R`, the chart is equivariant, and
  the full normal form (1) is label-natural.

Remains:

- **`N1*`.** That note 183 builds (1) with note 52's symmetrized average is read (and the
  object is defined by r3-k4-cnew-definition section 2). By section 9 this cannot be weakened:
  the statement is exactly the label-freeness of the construction. So the full normal form is
  label-natural **conditional on `N1*`**; the displayed rows 1 to 4 and `T`, `C*`, the section,
  the weights and `c_n U_n` are label-natural unconditionally.
- The row expansions themselves (`D0 C* = p^4[T + O(p)]`, `D0 phi = p^2 v + O(p^3)`) are the
  rows leaf's obligation; this leaf uses them as hypotheses for the covariance conclusion.
- The completeness of the `p^4` list (`J4` of cov-p4-table) and the `O(p)` frame rotation,
  finite-circuit freezing (`JC, JD, JE` of r3-k4-cnew-hamilton-rows) are not touched: they are
  row-value estimates of other k4 leaves, not label-naturalness.
- This leaf does **not** claim the invariant graph, the Herman circle, per-circuit monotonicity
  of the true map, or the rest of H3/H4.

## 11. Checks run

    uv run chemlean three_bodies/leaves/h4-k4-cnew-label-natural-normal-form.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k4-cnew-label-natural-normal-form.chem.py

Result: `not finished (21 theorems; resting 1 on sorry, 2 on assumptions)`; `--sorries` lists
`N1*` (theorem `the_normal_form_is_built_by_note_52_s_symmetrized_average`) and nothing else.
`uv run ruff check` and `uv run ruff format --check` pass on the program. Full-repo checks and
`--sorries` on `general_theorem.chem.py` were **not** run: this leaf edits no file that program
imports. No file other than the two above was written; no round-1, round-2 or round-3 leaf was
edited. No float run; a float run is evidence only.
