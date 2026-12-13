# r2-g2. Powers of 1/d in the scaled return map (round 2, second pass)

Lemma `r2-g2-scaled-secular-d-powers`. It serves G2 (the H41 chart) of
[LEAF_B.md](../../LEAF_B.md), parts (C) and (D) of
[h41-section-chart-uniform](h41-section-chart-uniform.md).
Checks: [r2-g2-scaled-secular-d-powers.chem.py](r2-g2-scaled-secular-d-powers.chem.py).

**Status: reduced.** The answer is `B = 3/2` for the twist row, with no dependence on `k`. The
other rows have `m = 0`. This holds to all orders, with constants free of `d`, given two joins
read from note 185 (N185-3, N185-4). At first order in `p^4` the result is **proved** from
note 183's data alone (section 4). One new obstruction, E3, applies only to the `theta = 0`
section at opposition.

The first pass of this lemma found a term of relative size `p^4/d` and suspected a conflict
with note 185 (5). **That conflict is resolved here.** The term is exact, with coefficient
`3 pi (1 + e cos phi)^3 (1-e^2)^(-5/2)`. It comes from measuring `e` at the section, and it
cancels exactly once `e` is anchored to energy, as in the task's `e(t)`. So note 185 (5) holds
at this order, and the first pass's open items S-poly and S-conv are not needed for the twist.

## Sources, and joins made by reading

* [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read.** I used, as written:
  the `F, G, O_0, T_1, T_2` of section 3, `d(X,Y1)/dtheta = nu p^4 (F,G) + O(p^5)`, and
  `d log H/dtheta = 3 nu p^4 W x y/2`. **Not rederived** (join J2).
* [Note 185](../notes/185-b-shrinking-band.md), sections 1 to 4. **Read** in this pass,
  including section 3, which the first pass had not read. I take (3), (4), the fixed-`psi`
  smoothness of section 3 and the integrand of section 4 as written. **Not rederived**: these are
  the named sorries N185-3 and N185-4.
* [h41-section-chart-uniform](h41-section-chart-uniform.md), sections 1, 2, 5. **Read.** It gave
  me the chart `(lambda, t, u1, u2, phi, v)`, the section `theta = 0`, the band, and (C), (D).
* The previous version of this file (the first pass). **Read.** Sections 2 and 3 are kept.
* The circular quadrupole mean `<Psi> = gamma a^2 (1 - 3 (k.N)^2)/(4 R^3)`, per unit reduced
  mass. **Textbook, quoted from memory.** It is used only in section 4.4 as a second check. The
  identity of section 4.1 proves the same thing without it.
* Exact symbolic integration with sympy, in the scratchpad and not kept. It checked that the
  means of `F, G` vanish (note 183 says so) and found the multiplier in section 4.1. That
  multiplier is then checked by chemlean as a polynomial identity.
* Float quadratures with mpmath, not kept. **Evidence only.**

Joins that no program checks:

* **J1.** The circle recursion of section 2 is derived by hand. The program checks its algebra.
* **J2.** Note 183's formulas, as listed above.
* **J3.** The first-order variation and the integrations by parts in section 4 are calculus by hand.
* **N185-3** (named sorry). With `F` omitted, at fixed `psi` the slow variables along a circuit
  are smooth in the section data `(t, z)`, with bounded `t`-derivatives through `t = 0`. Also
  `q0 - q_f = O(p^4)`, `dpsi/dchi = 1 + O(p^4)`, the frame longitude rate is
  `1/(2 pi I^3) + O(p^6 xi^3)`, and `t` is constant. All hold with any fixed number of derivatives.
* **N185-4** (named sorry). `e - e0 = p^4 W^3 g` with `g` smooth, where
  `e0 = sqrt(1 - 2 q0 D(t)/(rho K))`. Section 4 proves the first order of this from note 183.
* **E3-opposition-section** (named sorry). A hand estimate, given in section 6.

## 1. What was asked, and the verdict

In the chart `(lambda, s = t/d, z)` the return map is `(lambda + p^-3 w, s, Zhat)`. The claim:

* **P1.** Every secular coefficient in `w` and `Zhat` is a polynomial in `e`, `u = sqrt(1-e^2)`
  and `1/u`, divided by `(1-e^2)^m`, with `m <= m_max`. Tabulate `m_max`.
* **P2.** `int (1 + e cos)^(-j) ~ (1-e^2)^(-j+1/2)`.
* **P3.** `d^(3/2) Omega_0(d s) = phi(s) = K (rho/2)^(3/2) s^(-3/2)`.
* **P4.** Each `k`-th `s`-derivative is bounded by `C_k d^(-m_max)`. There is no `d^(-k)`.

Verdict:

* **P2, P3: true.** P2 is exact and sharp (section 2). P3 is exact.
* **P4: true, in a sharper form** (section 3). After multiplying by `d^m`, the `C^k` norm is free
  of `d`.
* **P1: true in a corrected form.** The table is:

| Row | m (power of `1/(1-e^2)`) | Proof status |
|---|---|---|
| `Zhat`: `u1, u2, phi, v` (the secular rows of note 183 (2), (4), (5)) | 0, with `s`-derivatives O(`d^k`) | leading order shown (first pass, section 5); all orders from N185-3 |
| `s` row | identity, up to the exponentially small `F` of note 185 (6) | N185-3 (`I` is conserved without `F`) |
| twist, main term | 3/2 | exact (P3) |
| twist, relative corrections `O(p^4)` and `O(p^2 d)` | 3/2 net, so `B = 3/2` for the whole row | first order **proved** (section 4); all orders from N185-3 and N185-4 (section 5) |
| twist with the `theta = 0` section at `phi` near `pi` | 2 at order `p^5`, and `phi`-derivatives lose `d^(-1/2)` each | hand estimate, E3 (section 6) |

P1's premise was that the chi-clock integrals `int W^(-j)` give powers growing with `j`. That
happens only in the twist. Even there the growth stops at `j = 2` once `e` is anchored to
energy. The first pass's growth `m = 3/2 + n` came from measuring `e` at the section. It is
an artefact of that chart, like the `d^(-k)` of the `t` chart.

Notation. `u^2 = 1 - e^2 = 2 d s/(rho K)` (the task's `e(t)`). On `1 <= s <= 6` with
`24 d <= rho K` we have `u^2 <= 1/2` (`the_band_in_s_keeps_e_squared_at_least_one_half`).
`W = 1 + X x + Y1 y = 1 + e cos psi`, with `x = cos theta`, `y = sin theta`, `psi = theta - phi`.

## 2. P2: the angular integrals, exactly (from the first pass)

Let `J_j = int_0^(2 pi) W^(-j) dtheta`. Then for `j >= 2`,

    (j-1) u^2 J_j = (2j-3) J_(j-1) - (j-2) J_(j-2),     J_0 = 2 pi,  J_1 = 2 pi/u.

*Proof (J1).* The derivative `d/dtheta [ y W^(1-j) ]` integrates to 0 around the circle. Expand
it with `e x = W - 1` and `e^2 y^2 = e^2 - (W-1)^2`
(`the_circle_recursion_for_negative_powers_of_w_is_linear_algebra`,
`the_integrated_identity_gives_the_three_term_recursion`).

So `J_j = u^(-(2j-1)) A_j(u^2)`, where `A_j` is a polynomial and `A_j(0) = 2 pi c_j`. Here
`c_j = 1, 1, 3/2, 5/2, 35/8, ...`, all positive (`the_leading_coefficient_never_vanishes`). In
particular `J_2 = 2 pi u^-3` and `J_3 = pi (2 + e^2) u^-5` (`the_recursion_gives_j_three`).
The exponent `j - 1/2` is sharp.

## 3. P3, P4: the scaling lemma (from the first pass)

**P3.** `Omega_0^2 8 (d s)^3 = K^2 rho^3` (`the_twist_in_s_does_not_depend_on_d`).

**Scaling lemma.** Let `g = e^a u^(-b)`. Then
`sup_[1,6] |(d/ds)^k [d^(b/2) g(d s)]| <= C(k, a, b, rho K)`, free of `d`.

*Proof.* `d^(b/2) u^(-b) = (rho K/(2s))^(b/2)` contains no `d`, and on `s >= 1` its derivatives
are bounded (`a_negative_power_of_s_is_bounded_on_one_to_six`). The factor `e = (1 - x)^(1/2)`
has `x = 2 d s/(rho K)` linear in `s`. So each `s`-derivative of `e^a` brings a factor
`2d/(rho K) <= 1/12` (`the_s_derivative_of_e_gains_a_factor_d_not_one_over_d`). Finish with
the Leibniz rule.

**Corollary (P4).** If `f` is a sum of terms `e^a u^(-b)` with `b <= 2m`, then
`|| f(d .) ||_(C^k([1,6])) <= C_k d^(-m)`. The `t` chart gives `d^(-m-k)`, and that `d^(-k)` is
all artefact.

## 4. E1 and E2: the first-order twist, exactly

Hold `t` and the slow rows fixed. Let the direction and size of `A` drift by note 183:
`(X, Y1)(theta) = (X, Y1)(0) + nu p^4 (dX, dY)(theta)`, where `dX = int_0^theta F` and
`dY = int_0^theta G`. With `theta` over `[0, 2 pi]`, the first-order change in `int W^(-2) dtheta`
is `nu p^4 I_1`, where

    I_1 = -2 int_0^(2 pi) W^(-3) (dX x + dY y) dtheta.

### 4.1 The identity: `|A|` is slaved to energy

**Lemma A.** As polynomials in `X, Y, x, y`, with `x' = -y` and `y' = x`:

    X F + Y G = -(1/4) d/dtheta [ W^3 (3x^2 - 1) ] - (3/2)(1 - X^2 - Y^2) W x y
                - (3/2) Y x W^2 (x^2 + y^2 - 1).

On the circle the last term is zero
(`the_eccentricity_rate_of_note_183_is_an_exact_derivative_plus_a_spin_term`, an exact
polynomial identity in chemlean). The frame terms `O_0 Y`, `-O_0 X` cancel
(`the_frame_terms_drop_out_of_the_eccentricity_rate`).

Integrate `e de/dtheta = nu p^4 (X F + Y1 G)`. With `W0 = W(0) = 1 + e cos phi` and `x(0) = 1`:

    e de(theta) = (1/2) W0^3 - (1/4) W(theta)^3 (3x^2 - 1) - (3/2) u^2 int_0^theta W x y     (nu p^4 units).

Read this as energy. The middle term is the quadrupole `U` in note 185 (3). The last term is
`-u^2 d log q0`, since `d log H = 3 nu p^4 W x y/2` and `q0 = p^2 H^2/K`. So note 183's
`(F, G)` reproduce, at first order, note 185's energy relation
`e^2 = 1 - 2 q0 D/(rho K) - 2 q0 U/(rho K p^2)`. This is an independent check of N185-4 at
first order.

### 4.2 The exact leading term (E1)

Use polar parts: `dX x + dY y = de cos psi + e dphi sin psi`, with `e^2 dphi' = X G - Y1 F`.
Split `I_1 = A + B + C + D`:

* **A** (the constant `W0^3/(2e)` in `de`). `-2 int W^(-3) cos psi = dJ_2/de = 6 pi e u^-5`. So
  `A = 3 pi W0^3 u^-5` (`the_osculating_chart_term_is_three_pi_w0_cubed`).
* **B** (the `W^3` term). `(1/(2e)) int cos psi (3x^2 - 1)`, which is bounded: `m = 0`.
* **C** (the `u^2` term). At most `(3 u^2/e) * C * J_3 = O(u^-3)`: `m = 3/2`.
* **D** (the direction). `-2e int W^(-3) sin psi dphi = -[W^(-2) dphi]_0^(2 pi) + int W^(-2) dphi'`.
  Here `dphi(0) = 0`, and `dphi(2 pi) = 0` because `F` and `G` have zero means (J2). So
  `|D| <= max|dphi'| J_2 = O(u^-3)`: `m = 3/2`.

**Proposition E1.** `I_1 = 3 pi (1 + e cos phi)^3 (1-e^2)^(-5/2) + O((1-e^2)^(-3/2))`, with an
error constant that depends only on bounded trigonometric data.

At `phi = 0` this gives `24 pi`, and `the_pericentre_to_apocentre_jump_of_e_is_four_at_phi_zero`
checks the jump of 4 behind it directly: `int_0^pi F = 4`.

Float check (mpmath, **evidence, not proof**). `I_1 u^5` against `3 pi W0^3`, and the remainder
`(I_1 - A) u^3`:

| phi | e | `I_1 u^5` | `3 pi W0^3` | `(I_1 - A) u^3` |
|---|---|---|---|---|
| 0 | 0.999 | 75.248 | 75.285 | -18.8 |
| 1 | 0.999 | 34.383 | 34.406 | -11.2 |
| 2 | 0.999 | 1.877 | 1.880 | -1.61 |
| pi | 0.99 / 0.999 | 1.4e-3 / 1.7e-5 | about 0 | 0.070 / 0.0086 |

The remainder stays bounded, as the proof says. This also explains the first pass's numbers
75.4 and 34.4.

### 4.3 E2: the term A is a chart artefact

Term A equals `dJ_2/de` times the shift `e0 - e_start = nu p^4 W0^3/(2e)`. That shift is the
gap between the eccentricity measured at the section (`W = W0`, `x = 1`) and the eccentricity
at the apocentre, where `W^3 ~ u^6` vanishes. The chart of the task does **not** carry `|A|`
as a coordinate. `z = (u1, u2, phi, v)` carries only the direction `phi`, and `|A|` is fixed
by `t` through energy (h41 section 2, "|A| from E"). So the main term already uses the energy
root `e0` (equal to `e(t)` up to smooth factors `1 + O(p^2)`). Rewritten in that root,
`2 pi u0^-3 = 2 pi u_start^-3 - nu p^4 A + ...`, and term A cancels.

**Corollary E2.** In the task's chart, the first-order relative correction to the twist is
`nu p^4 (B + C + D)/J_2 = O(p^4)`. Note 185 (5) is right at this order. The first pass's
`1 + O(p^4/d)` holds only in an osculating chart.

### 4.4 A second check through the quadrupole mean

The circular quadrupole mean, quoted from memory (see Sources), with `xi = W/q0` and
`rho K = gamma/nu`, puts the following into note 185 (3) at the section:
`e_start^2 = e0^2 - (nu/2) p^4 W0^3 (3 - 1)`. So `e (e0 - e_start) = nu p^4 W0^3/2`
(`the_energy_anchor_moves_e_by_the_same_amount`). This is the same shift as term A. Nothing
rests on this check, because Lemma A already proves it.

## 5. All orders: relative error O(p^4 + p^2 d), with C^k free of d

This is note 185 section 4, recast in `s`. It gives the twist without any series in `p^4/d`.

Fix `psi` as the integration variable (N185-3). Then

    p^3 omega = c int W^(-2) g dpsi,    g = q0^(3/2) (1 + O(p^4)) / (I^3 dpsi/dchi),

where `g/g_f = 1 + O(p^4)` in `C^k`. Let `e_f = sqrt(1 - 2 q_f D/(rho K))` and
`W_f = 1 + e_f cos psi`. Then `1 - e_f^2 = a d s kappa(s)`, with `a = 2/(rho K)`,
`kappa = q_f D/t = 1 + O(p^2)`, and `kappa` in `C^k([1,6])` free of `d`.

**Lemma R.** On `[1,6]`:

1. `W_f >= (1 - e_f^2)/2 >= a d/4`
   (`the_denominator_is_at_least_half_of_one_minus_e_squared`,
   `the_scale_one_minus_e_squared_is_order_d`).
2. `|d^j W_f/ds^j| <= C_j d`, as in the scaling lemma, since `e_f = sqrt(1 - y)` with every
   derivative of `y` of size `O(d)`.
3. Hence `|d^j W_f^(-n)/ds^j| <= C_(j,n) W_f^(-n)`. Expand by Faa di Bruno. Each factor
   `d^i W_f/ds^i` divided by `W_f` is `O(1)` (`a_numerator_of_order_d_over_w_is_bounded`).
4. Let `W = W_f (1 + r)`. Then `r = (e - e0) cos psi/W_f + (e0 - e_f) cos psi/W_f`. The first
   part is `p^4 W^3 g/W_f = O(p^4)` by N185-4. For the second,
   `e0^2 - e_f^2 = -a d s (D/t)(q0 - q_f)`, which has size `p^4 d` in `C^k_s` by N185-3. Over
   `W_f >= a d/4` this is `O(p^4)` in `C^k` (item 3). So `||r||_(C^k) <= C_k p^4`.
5. So `W^(-2) g = W_f^(-2) g_f (1 + h)` with `||h||_(C^k) <= C_k p^4`. By item 3,
   `|d^k/ds^k int W_f^(-2) h| <= C_k p^4 J_2(e_f)`, with `J_2(e_f) = 2 pi u_f^-3`.
6. The endpoints of the `psi`-range lie near pericentre when the section is near pericentre.
   There `W >= 1/2`, so they add `O(p^4)` in absolute size, which is `O(p^4 d^(3/2))` relative.

**Theorem (given N185-3, N185-4).** With the section near pericentre (`theta = 0` at `phi` near
0, `theta = pi` at `phi` near `pi`, as in note 185 section 3) and `F` omitted:

    d^(3/2) p^3 omega(d s, z) = K I^(-3) (rho/(2s))^(3/2) (t/D)^(3/2) (1 + R(s, z; p, d)),
    || R ||_(C^k([1,6] x ball)) <= C_k (p^4 + p^2 d),        C_k free of d.

The factors `I^-3` and `(t/D)^(3/2)` are `1 + O(p^2 d)` and smooth, because `I = I_inf + p^2 d s`
and `|E + 1/2| <= d p^2`. So `B = 3/2` for the twist row, for every `k`.

The rows `Zhat` and `s` have bounded `t`-derivatives through `t = 0` (N185-3). So in `s`,
`||Zhat - z||` is `d`-free in `C^k`, and each derivative in `s` gains a factor `d`. The `s` row
is the identity, since `I` is conserved once `F` is omitted. The `F` part adds
`C (pd)^(-B') exp(-b0/p^3)` by note 185 (6), which is read, not checked here.

## 6. E3: the h41 section at opposition (hand estimate, named sorry)

h41 uses the section `theta = 0` for every `phi`. Near `phi = pi` that section lies at
apocentre, and `W0 = 1 + e cos phi ~ u^2/2 + (phi - pi)^2/2`. Two things then fail:

* The cut endpoint. Over a circuit `phi` turns by `2 pi a0 p^5 v + O(p^6)` (note 183 (2)). The
  `psi`-range misses a piece of that length at apocentre. That adds `W0^(-2) p^5 ~ p^5 d^(-2)`
  to the twist, a relative `p^5 d^(-1/2)`, so `m = 2` at order `p^5`.
* The `z`-derivatives. `d/dphi W0^(-2) ~ (phi - pi) W0^(-3)`, which can reach `W0^(-5/2)`. So each
  `phi`-derivative costs about `d^(-1/2)`. That breaks `C^k` in `z` free of `d`.

At first order in `p^4` nothing goes wrong at `phi = pi`: term A has `W0^3 ~ u^6`, and the
float shows `I_1` small. **Repair:** use note 185's section `theta = pi` near opposition, so
the cut is at pericentre. Then section 5 applies. This repair is a change to the h41 chart and
needs a second chart patch near `phi = pi` in H42/H43. Not shown.

## 7. Output for H41' (C) and (D)

* **(C)** `p^3 T = 2 pi Omega_0(t) (1 + R)`, where `R(d s, z)` has `C^k([1,6] x ball)` norm at most
  `C_k (p^4 + p^2 d)` with `C_k` free of `d`, given N185-3 and N185-4 and a section near
  pericentre. Equivalently, `|| d^(3/2) Rem(d ., .) ||_(C^k) <= C_k (p^4 + p^2 d)`. This replaces
  `O_d(p)`: `B = 3/2` and the bound does not grow with `k`.
* **(D)** The normal-form map in `(lambda, s, z)`. The `lambda` row is `d^(-3/2)` times a
  `d`-free `C^k` function. The `z` row is `d`-free. The `s` row is the identity. The exact map
  then differs only by the `F` part (note 185 (6)) and by whatever S4a of h41 leaves. Those
  exponents are not this lemma's.
* **Joint regime.** The relative error is `p^4 + p^2 d`. The first pass's condition `p^4 << d`
  is **not needed** for the twist. It remains the condition, from h41 (B), for the outer orbit
  to stay closed over the arc.

## 8. What is open, as smaller statements

* **N185-3.** At fixed `psi`, the slow flow is smooth in `(t, z)` with bounded `t`-derivatives
  through `t = 0`, together with the listed rates. Read from note 185 section 3. That section
  argues it in words: every perturbation picks up a factor `xi` after dividing by the chi rate.
* **N185-4.** `e - e0 = p^4 W^3 g` with `g` smooth (note 185 (4)). Section 4.1 proves it at
  first order from note 183.
* **E3.** Either prove that the `theta = 0` chart can be patched at opposition, or move h41 to
  note 185's `theta = pi` section there.
* **First pass's S-poly and S-conv.** No longer needed for the twist. For the `Zhat` rows they
  are replaced by N185-3.

## 9. Checks run

`uv run chemlean three_bodies/leaves/r2-g2-scaled-secular-d-powers.chem.py` prints
"not finished (18 theorems; resting 1 on sorry, 14 on assumptions)". With `--sorries` it lists
exactly N185-3, N185-4 and E3-opposition-section. Every other theorem is shown, including the
polynomial identity of Lemma A. No test suite or ruff was run.
