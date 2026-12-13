# c2-m1-b1: odd harmonics vanish for equal inner masses

**Status: proved-conditional, and the statement is corrected in two places.** Program:
`c2-m1-b1-odd-harmonics-vanish-for-equal-masses.chem.py` (14 theorems pass; `--sorries` lists 3,
named in section 7). Every number below is exact. No float run was used.

## 0. Joins by reading, and sources

Sources:

- **GMPS (35), the formula for N3: NOT read by me.** The task text says it was read elsewhere.
  I only have that text. Nothing proved here rests on the paper. The one step that touches it
  (section 6) is a named `sorry`.
- `m1o-equal-mass-octupole-vanishing.md` (repo): read. It gives the expansion form and the
  `kappa_l` weights; this leaf does the same job for the potential, not the torque.
- No web search was made. No outside paper supplies any number.

Hand joins, no program checks them:

1. The Legendre expansion `1/|Y - x| = sum_l |x|^l P_l(cos t) / |Y|^(l+1)` for `|x| < |Y|`.
   Textbook, recalled, **not read**. The program checks the coefficients from the generating
   function only. The main theorem (section 2) does **not** use it.
2. The offsets of the inner bodies from their centre of mass: `-(m_j/M) q` and `+(m_i/M) q`.
3. For "the integral along any outer orbit": the Fourier coefficient of an absolutely convergent
   integral is the integral of the Fourier coefficients. Named `sorry` (A).
4. Kepler's equation `l = E - e sin E`, the orbit `x = cos E - e`, `y = sqrt(1-e^2) sin E`
   (`a = 1`), and term-by-term integration of the power series of `cos`, `sin` (section 5).
5. The all-`l` parity of `P_l` (one line, section 3). The program checks `l <= 12`. Named
   `sorry` (B), but the argument is written out here.

## 1. The statement, and what was wrong with it

Task statement: for `m_i = m_j`, `W(Y,q) = -m_k m_i (1/|Y+q/2| + 1/|Y-q/2|) + m_k (2 m_i)/|Y|`
satisfies `W(Y,-q) = W(Y,q)`; only even `l` occur; "in any chart where the binary angle gamma
enters as `q -> R_gamma q`, every odd Fourier mode in gamma of W, and of its integral along any
outer orbit, is identically zero".

What is true, and exactly what needs fixing:

1. `W(Y,-q) = W(Y,q)`. True, one line (section 2). It needs no expansion and no `|Y| > |q|`.
2. Only even `l` occur. True, with the `l = 0` term cancelling the monopole (section 3).
3. **The Fourier statement is true only for the rotation angle of the binary's orbit, not for the
   mean anomaly.** "gamma enters as `q -> R_gamma q`" must be read literally: gamma is the angle of
   a rigid rotation of the inner orbit in its own plane, and `R_pi q = -q` needs `q` to lie in
   the plane of rotation. For an orbit that is a circle, the mean anomaly is such an angle. For
   `e > 0` it is **not**: `l -> l + pi` is not `q -> -q` (section 5). The odd modes in the mean
   anomaly are nonzero, with amplitude of order `e`. This is channel (2) of the plan, and the
   lemma does not contradict it. It is what makes channel (2) possible.
4. "Spatial": `R_gamma` must be the rotation about the inner binary's own angular momentum `s`.
   Then `q` lies in the plane of rotation for all time, whatever `Y` does in 3D. A rotation about
   any other axis does not send `q` to `-q` at `gamma = pi`; the symmetry is then not `pi`-periodic.
5. "Its integral along any outer orbit": true for any fixed outer orbit `Y(t)` that does not itself
   depend on gamma (the frozen outer orbit). In the full flow the outer orbit feels the binary.
   Then the right statement is the symmetry of the whole Hamiltonian (section 4), not the
   integral.
6. "In particular GMPS's N3 = 0". This holds if GMPS's `N3` is the `l = 3` amplitude of `W`.
   That identification is by reading of the task text only (section 6).

## 2. The exact symmetry

Let `m_i = m_j = m`, `M = 2m`. Then the centre of mass is the midpoint and the offsets are
`-q/2` and `+q/2`. Let `Y` be the far body's position relative to it. Then

    W(Y, q) = -m_k m ( 1/|Y + q/2| + 1/|Y - q/2| ) + 2 m_k m / |Y|.

Replace `q` by `-q`. The two terms in the bracket swap. So `W(Y,-q) = W(Y,q)`. Done.

**Lemma 1 (exact, no expansion).** Fix `Y` in the plane of `q`. Put `q = r (cos g, sin g)` and
`w(g) = W(Y, q(g))` (with `Y` fixed), for `r` fixed with no collision. Then `w(g + pi) = w(g)`.

*Proof.* `q(g + pi) = -q(g)`. So `w(g+pi) = W(Y,-q) = W(Y,q) = w(g)`. QED.

**Lemma 2.** If `w` is `C^1` and `pi`-periodic, its Fourier coefficients `hat w(n)` vanish for odd
`n`.

*Proof.* `hat w(n) = (1/2pi) int_0^{2pi} w e^{-ing} dg`. Shift `g -> g + pi`: the integral becomes
`e^{-in pi} hat w(n)`. So `hat w(n) (1 - (-1)^n) = 0`. For odd `n` this gives `hat w(n) = 0`. QED.

So every odd Fourier mode in gamma of `W(Y, R_gamma q0)` is identically zero, for each `Y`.
That is exact at all separations, including `|Y| < |q|`, as long as there is no collision.

**The integral along an outer orbit.** Let `Y(t)` be a fixed curve, independent of gamma, and
`I(g) = int W(Y(t), R_g q0) dt`. Then `I(g + pi) = I(g)` by the same swap under the integral sign
(the integrand is `pi`-periodic for every `t`). So `I` has only even modes. The swap needs only
that `I` exists, and not Fubini. Fubini (sorry A) is only needed to say *which* even modes
appear in terms of the integrals of the mode coefficients. For a parabolic outer orbit
`|Y| ~ t^(2/3)` and `|W| <= C |q|^2 / |Y|^3`, which is integrable at infinity.

## 3. The Legendre form: only even `l`, and the weights for any masses

For `|x| < |Y|`: `1/|Y - x| = sum_l |x|^l P_l(cos t)/|Y|^(l+1)`, `t` the angle of `x` to `Y`.
Body i is at `x = -(m_j/M) q`, body j at `x = +(m_i/M) q`. Since `P_l(-c) = (-1)^l P_l(c)`:

    W = -m_k sum_l  weight_l  (|q|/M)^l P_l(cos theta) / |Y|^(l+1)  +  m_k M/|Y|,
    weight_l = m_i (-m_j)^l + m_j m_i^l = m_i m_j ( m_i^(l-1) + (-1)^l m_j^(l-1) ),

where `theta` is the angle of `q` to `Y`. The program proves (exact, `show` on symbols):

- `weight_0 = m_i + m_j`. It cancels the term `+m_k M/|Y|`. For `m_i = m_j` this is the `2 m_i`.
- `weight_1 = 0` for all masses (centre of mass).
- For odd `l = 3, 5, ..., 11`: `weight_l = m_i m_j (m_i - m_j) (sum_a m_i^a m_j^(l-2-a))`.
  So the **octupole term is proportional to `m_i - m_j`**, and so is every odd `l`.
- At `m_i = m_j = m`: `weight_l = 0` for odd `l <= 13`, and `weight_l = 2 m^(l+1) != 0` for even
  `l <= 12`. The program checks these numbers (at `m = 7/3`) and the factorisation.

**Parity of `P_l`, all `l` (sorry B, hand proof).** `F(c,t) = (1 - 2ct + t^2)^(-1/2) = sum P_l(c) t^l`.
`F(-c,-t) = F(c,t)`, since `-2ct` is unchanged. Compare coefficients of `t^l`:
`(-1)^l P_l(-c) = P_l(c)`. The program computes `P_l` for `l <= 12` from the three-term
recurrence and checks that it solves `(1 - 2ct + t^2) F^2 = 1` through `t^12`; every power of `c`
in `P_l` has the parity of `l`.

**Consequence.** For equal masses, `W = -2 m_k m sum_{l even >= 2} (|q|/2)^l P_l(cos theta)/|Y|^(l+1)`.
Only even `l`. This agrees with the leaf `m1o-equal-mass-octupole-vanishing`: the next term after
the quadrupole is `l = 4`, the hexadecapole, not the octupole.

**Fourier support of each `l` (program, `l <= 6`).** In the plane, `cos theta = cos(g - phi)`
with `phi` the direction of `Y`. The coefficient of `e^{inx}` in `P_l(cos x)` is
`sum_k p_{l,k} 2^-k C(k, (k-n)/2)`, over `k = n mod 2`. The program checks for `l <= 6`: it is zero
unless `n = l mod 2` and `|n| <= l`; the top modes `n = +-l` are nonzero; the modes sum to
`P_l(1) = 1`. Together with section 3's weights, the modes of `W` in gamma for `l <= 6` are exactly
`0, +-2, +-4, +-6`. The mode `+-2` first appears at `l = 2` (the quadrupole), the mode `+-4` at `l = 4`.

## 4. The symmetry in the full Hamiltonian

For equal masses the full planar Hamiltonian is invariant under `(q,p) -> (-q,-p)` on the
inner variables with the outer variables fixed. This map is the rotation by `pi` of the inner
pair about `s`, hence is symplectic, and in Delaunay variables it is `g -> g + pi`, with
`L, G, l` and the outer variables fixed. So the full `H` has only **even Fourier modes in the
argument of pericentre `g`**. This holds to all orders and in the true flow, not only for the
frozen outer orbit (this repairs item 1.5 above).

In the chart `(lambda = l + g; xi, eta)` near the circle, the symmetry reads
`(lambda, xi, eta) -> (lambda + pi, -xi, -eta)`. A mode `e^{i n lambda}` with odd `n` must be paired
with an odd polynomial in `(xi, eta)`, hence with an amplitude of at least order `e`. At `e = 0` all
odd modes in `lambda` vanish (circular case). This is the exact statement of "what survives".

## 5. What survives for `e > 0`: the first harmonic in the mean anomaly

Orbit with `a = 1`: `x = cos E - e`, `y = sqrt(1-e^2) sin E`, `l = E - e sin E`. Then

    q(E + pi) = -q(E) + (-2e, 0),    since  x(E+pi) + x(E) = -2e,  y(E+pi) = -y(E).

So `q(l+pi) = -q(l)` fails by `-2e` along the pericentre direction. Also `l(E+pi) = l(E) + pi + 2e sin E`.
The map `E -> E + pi` is not `l -> l + pi`. Hence `W(Y, q(l))` is not `pi`-periodic in `l`, and
odd modes in `l` need not vanish.

The program computes the exact power series of `a_1(f) = (1/pi) int f cos l dl` for `f = x^2, y^2`
(through `e^5`; only odd powers of `e` occur, as `e -> -e` is `l -> l + pi`):

    a_1(x^2) = -5e/2 + (19/24) e^3 - (41/768) e^5 + ...
    a_1(y^2) =  e/2  - (13/24) e^3 + (11/256) e^5 + ...

(The cos `l` coefficient of `xy` is zero: `xy` is odd in `E`.) The numbers were also compared
by a float quadrature at `e = 0.01`: `-2.4999` and `0.4999`, as evidence only.

The quadrupole term is `q^2 P_2(cos theta) = [(3cos^2 phi - 1) x^2 + (3 sin^2 phi - 1) y^2]/2 + 3 sin phi cos phi xy`,
`phi` the direction of `Y` from the pericentre. Its cos `l` coefficient at order `e` is

    phi = 0:     (1/2)(2 (-5/2) - 1/2) e = -11 e / 4
    phi = pi/2:  (1/2)(5/2 + 2 (1/2)) e  =  7 e / 4

Both are nonzero (the program proves both). So for `e > 0` fixed, **the quadrupole carries a first
harmonic in the mean anomaly with amplitude of order `e`**, `0` at `e = 0`. The coefficient above is
at a fixed `Y`. Whether the *integral along the outer orbit* of that term is nonzero is not shown
here. It is a Melnikov-type integral and belongs to the next leaf.

This is a Fourier coefficient in `l`, in an orbit-fixed frame. It fits the plan's channel (2):
the odd first harmonic exists, it is linear in `e`, and `e` is fixed. It is a different thing from
the odd harmonics in the rotation angle `g`, which are exactly zero (section 4). Which one the
GMPS-type Melnikov function uses depends on the chart: a chart in `(l, g)` has the `g`-modes even and
the `l`-modes mixed; a chart in `lambda` near the circle has odd `lambda`-modes of order `e`.

## 6. What this does and does not say about GMPS

- Shown: the `l = 3` amplitude of `W` is `m_i m_j (m_i - m_j)/M^3` times `|q|^3 P_3/|Y|^4`, so it
  is zero at `m_i = m_j`. All other odd `l` too (section 3).
- Not shown: that GMPS's `N3` is this amplitude, and that their `L^[1]` has an `N3` term and no
  other odd contribution. I did not read GMPS. The task text says `N3 = 0` follows; it does
  follow **if** `N3` is the `l = 3` coefficient of the potential. Sorry C.
- Not shown: the size of the second-harmonic channel (1), `exp(-2 nu Theta^3 / 3 L0^3)` against
  `exp(-nu Theta^3 / 3 L0^3)`. That is a statement about the analytic continuation of the
  Melnikov integrand and is outside this lemma.
- The planar chart is assumed (item 1.4). A spatial inner pair with `q` always in its own plane
  gives the same statement for rotation about `s`.

## 7. What the program shows, and the `sorry`s

Run `uv run chemlean <file>` and `uv run chemlean --sorries <file>`. 14 theorems pass, 3 rest on `sorry`:

| theorem | content |
| --- | --- |
| `the_legendre_polynomials_solve_the_generating_function_through_l_12` | exact |
| `p_l_has_the_parity_of_l_through_l_12` | exact |
| `the_monopole_cancels_and_the_dipole_vanishes_for_all_masses` | symbolic |
| `odd_l_weights_carry_the_factor_m_i_minus_m_j` | symbolic, `l = 3..11` |
| `for_equal_masses_odd_l_weights_vanish_and_even_l_weights_do_not` | exact |
| `p_l_of_cos_x_has_only_modes_of_the_parity_of_l_through_l_6` | exact |
| `equal_mass_potential_has_only_even_modes_in_gamma_through_l_6` | exact, modes `0, +-2, +-4, +-6` |
| `circular_limit_has_no_first_harmonic` | exact series |
| `the_first_harmonic_of_x2_and_y2_in_the_mean_anomaly_is_of_order_e` | exact series, `e^5` |
| `the_quadrupole_first_harmonic_is_nonzero_for_eccentric_binary` | exact |
| `a_pi_shift_of_the_orbit_is_minus_q_only_for_the_circle` | only the shift of `x`; light |

The three `sorry`s:

- **A.** Fubini for the orbit integral and integrability of `|Y|^-3` (section 2). Note the
  symmetry argument for `I(g + pi) = I(g)` does not need it.
- **B.** All-`l` parity of `P_l`: hand proof in section 3, one line.
- **C.** The identification of GMPS's `N3` with the `l = 3` amplitude; paper not read.

## 8. Corrected statement

**Lemma (c2-m1-b1, corrected).** Let the inner masses be equal and the inner orbit be planar with
normal `s`. Let `R_g` be the rotation by `g` about `s`.
(a) For every `Y` without collision, `W(Y, R_g q)` is `pi`-periodic in `g`, so every odd Fourier
mode in `g` is zero. The same holds for `int W(Y(t), R_g q) dt` along any fixed outer orbit.
(b) The full Hamiltonian is `pi`-periodic in the pericentre argument `g`. (c) For `|Y| > |q|/2`
only even `l` occur in the Legendre expansion, with `l = 0` cancelling the monopole and `l = 1`
absent for all masses; for general masses every odd `l` carries a factor `m_i - m_j`.
(d) None of this applies to the mean anomaly for `e > 0`: there the quadrupole has a first harmonic
of order `e`, `-11e/4` and `7e/4` at `phi = 0, pi/2`, at fixed `Y`.

Status: (a), (b), (c) proved by the short arguments above (the integral in (a) needs sorry A only
for the mode formula), (d) proved at the stated order. The GMPS link is not proved.
