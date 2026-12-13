# h4-k7-clock-direct-input-packet: the noncircular input packet for the direct clock closure

Serves the core `k7-clock`. It supplies, in one self-contained argument, the inputs that every
later step of the direct Sundman-clock closure consumes: the Jacobi energy and angular-momentum
identities, `h12` (i) and (ii) **without** the lower inner-energy bound (b'), the axis bounds
`1/2 <= a <= 2`, the distance and speed bounds in axis units, note 89's condition (1) in the
stronger `-7|w'|` form, and the complete axis-unit dictionary.

**Status: proved** on its own completeness. Every analytic step is shown below. The scalar and
algebraic steps are checked by
[h4-k7-clock-direct-input-packet.chem.py](h4-k7-clock-direct-input-packet.chem.py)
(9 assertions, 19 theorems, no `sorry`; `--sorries` lists nothing). There is **no join made only
by reading**: no note, paper or sibling leaf is used as a premise. What the proof does use, beyond
its own hypotheses, is a short list of foundational real-analysis facts, all named in section 10
and all applied to functions explicitly shown to be `C^1` or `C^2`. Strict closure in the sense
of [H-README.md](H-README.md) additionally asks for an **independent second agent** to read the
argument for missing cases; that check is not performed here.

The task named four read joins J1 to J4 of [r2-g6a-hypothesis-check](r2-g6a-hypothesis-check.md).
This leaf removes all four: J1 (the Jacobi reduction) and J2 (the standard facts) are derived in
sections 3 and 4 below; J3 (the safe prefix) is a definition, not a join; J4 is the lower bound
(b') that this leaf does not use.

## 1. Setting and hypotheses

Fix masses `m1, m2, m3 > 0`. Put `M = m1 + m2`, `alpha = m1/M`, `beta = m2/M` (so `alpha +
beta = 1`), `gamma = m3/M > 0`, `K = 1 + gamma`, `nu = alpha beta`, `c = max(alpha, beta)`,
`lambda95 = gamma/nu`, `rho = lambda95/K`.

**Note-95 units.** Length is the floor `d`, so `1/r` is the inner Kepler term; time is
`sqrt(d^3/(G M))`, so `G M = 1`; energy is `G m1 m2/d`. Write `q = x1 - x2`, `u = q'`,
`r = |q|`, `xc = (m1 x1 + m2 x2)/M`, `Y = x3 - xc`, `V = Y'`, `R = |Y|`. Let

    eps = |u|^2/2 - 1/r,   s = q x u,   h = Y x V,   B = |V|^2/2 - K/R.

The inner osculating semimajor axis and inverse axis are

    a = -1/(2 eps)   (when eps < 0),   rho_inv = 2/r - |u|^2 = -2 eps = 1/a.

**Hypotheses (H).**

(H1) the masses are fixed and positive;

(H2) at `t = 0`: pair 12 is closest, all three gaps are at least `1`, and there are constants
`p0, eta, b0 > 0` with `0 < p < p0`, `|E + 1/2| <= eta p^2`, `-rho B >= b0 p^2`, where
`E` and `p` are the energy and the small parameter defined in section 3;

(H3) `[0,T]` is a **safe prefix**: all three gaps are at least `1` at every time of `[0,T]`.
(This is the weak floor of note 95. `T > 0` is arbitrary; no lower bound on `T` is used — the
round-2 finding that "`tau1 = 20`" is not needed.)

The condition `-rho B >= b0 p^2` is stated for faithfulness to `h12` and is **not used**; only
`E <= -1/4` and the value of `|L|` are used from (H2), exactly as in `h12`. The floor of (H3)
is the only meaning of "safe" here; whether a given orbit has such a prefix (that no pair hits)
is the hypothesis NOHIT of note 184, not proved here.

Two conventions the rest of the tree fixes, kept here:

* `p := rho sqrt(K) / |L|`, the definition of note 183 (so `|L| = rho sqrt(K)/p`). This is the
  only definition of `p` used. Note 95's `p = 1/sqrt(P)` is **not** used, so the "agrees to
  leading order" remark of `h12` is not needed.
* `E` and `L` are the total energy and angular momentum normalised in note-95 units, as
  constructed in section 3.

## 2. Newton to the equations of motion

Newton's law, in note-95 units (`G M = 1`, so `G m_j/M = mu_j`):

    x1'' = alpha (x2 - x1)/|x2-x1|^3 + gamma (x3 - x1)/|x3-x1|^3,
    x2'' = beta  (x1 - x2)/|x1-x2|^3 + gamma (x3 - x2)/|x3-x2|^3,
    x3'' = -alpha (x3 - x1)/|x3-x1|^3 - beta (x3 - x2)/|x3-x2|^3.

With `x1 - xc = beta q` and `x2 - xc = -alpha q` (from `q = x1 - x2` and `xc = alpha x1 + beta x2`),
one has `x3 - x1 = Y - beta q` and `x3 - x2 = Y + alpha q`. Put `f(X) = X/|X|^3` and
`F(z) = f(x3 - z) = (Y - z)/|Y - z|^3`. Subtracting the first two equations, the mutual terms give
`-(alpha + beta) q/r^3 = -q/r^3`, so

    q'' = -q/r^3 + T,        T = gamma (F(x1) - F(x2)).                 (2.1)

Adding `alpha x1'' + beta x2''` the mutual terms cancel, and `Y = x3 - xc` gives

    Y'' = -(1 + gamma) (alpha F(x1) + beta F(x2)).                      (2.2)

From `r^2 = q.q`, `r' = q.u/r`; then `d(2/r)/dt = -2 q.u/r^3` and `d|u|^2/dt = 2 u.q'' =
-2 q.u/r^3 + 2 u.T`, so

    rho_inv' = d(2/r - |u|^2)/dt = -2 u.T.                              (2.3)

Equations (2.1) to (2.3) are the whole analytic content of the "Newtonian input": (2.1), (2.3)
are `h12`'s `q'' = -q/r^3 + T` and `rho' = -2 u.T`; (2.2) is `r2-g6a-bootstrap`'s outer pull.
All three are derived here from the displayed equations and the vector algebra of the barycentre.

## 3. The Jacobi energy and angular-momentum identities, from Newton

Add and subtract `G m3 M/R` in the total potential and normalise by `G m1 m2/d`. In note-95 units
the total energy in the centre-of-mass frame is

    E = |u|^2/2 + rho |V|^2/2 - 1/r - lambda95 [ alpha/|Y - beta q| + beta/|Y + alpha q| ].   (3.1)

Indeed the pair kinetic term `(m1 m2/M)|q'|^2/(2 G m1 m2/d)` is `|u|^2/2`; the outer kinetic term
`(m3 M/(M+m3))|Y'|^2/(2 G m1 m2/d)` carries the mass ratio `m3 M^2/((M+m3) m1 m2) = rho` (checked
symbolically, `outer_weight_is_rho_95`); the inner potential is `-1/r`; the outer Kepler term
`-G m3 M/R/(G m1 m2/d)` is `-lambda95/R` (checked, `coupling_prefactor_is_lambda_95`); and the
coupling bracket is `lambda95 [alpha/|Y-beta q| + beta/|Y+alpha q|]` (checked,
`coupling_prefactor_is_lambda_95`). Collecting the outer kinetic and outer Kepler terms as
`rho B = rho |V|^2/2 - rho K/R = rho |V|^2/2 - lambda95/R` (since `rho K = lambda95`), and the
coupling bracket as `Psi = lambda95 [alpha/|Y-beta q| + beta/|Y+alpha q| - 1/R]`, (3.1) reads

    E = eps + rho B - Psi.                                             (3.2)

This is `h12` J1's `E = eps + rho B - Psi`, **derived** here from Newton, not read from note 95.

For the angular momentum, the total about the centre of mass is `L_tot = m1 x1 x x1' + m2 x2 x x2'
+ m3 x3 x x3'` in the centre-of-mass frame, equal to `(m1 m2/M) q x q' + (m3 M/(M+m3)) Y x Y'`.
Normalising by `(m1 m2/M) sqrt(G M d)` (so the inner part is `s = q x u`), the outer part carries
the same mass ratio `rho` (checked, `outer_weight_is_rho_95`), giving

    L = s + rho h.                                                     (3.3)

This is `h12` J1's `L = s + rho h`, derived here.

**Conservation.** `E` and `L` are constant on `[0,T]`. For `E = K_tot + U` with
`K_tot = sum m_i |x_i'|^2/2` and `U = -sum mu_ij/d_ij`,

    dE/dt = sum m_i x_i'.x_i'' + sum_i (dU/dx_i).x_i' = sum x_i'.(m_i x_i'' - F_i) = 0,

because `m_i x_i'' = F_i = -dU/dx_i` by Newton. For `L_tot = sum m_i x_i x x_i'`,

    dL_tot/dt = sum m_i x_i x x_i'' = sum x_i x F_i = 0,

since every force is central (parallel to a difference of positions) and the internal torques
cancel in pairs. Both are one-variable calculus on a smooth stretch; they are named in section 10.
Conservation gives `E(t) = E(0) <= -1/4` for all `t` (choosing `p0` so `eta p0^2 <= 1/4`), and
`|L(t)| = |L(0)| = rho sqrt(K)/p` for all `t` — the two constant facts every later step uses.

`eps` is negative throughout: `eps = E - rho B + Psi`, and step (ii.4) below gives `eps <=
-1/2 + C p^2 < 0` for small `p`. So `a = -1/(2 eps) > 0` is defined at every `t`.

## 4. h12 (i) and (ii), with J1 derived and (b') not used

Let `kappa = 1 + m3/m2 + m3/m1 = sum mu_ij`, and `V0 = sqrt(2 kappa/m)` with `m = rho` (the
outer weight). These depend only on the masses.

### (i) Trapping the nearest pair

**Step 1 (speeds).** `U = -sum mu_ij/d_ij >= -kappa` because every gap is at least `1` (H3).
With `E <= -1/4` and `K_tot >= 0`, `K_tot <= kappa + 1/4`; hence `|V| <= V0` and `|u| <= U0`
for constants depending only on the masses (`third_body_speed_is_bounded` for `|V|`).

**Step 2 (diameter).** Let `D` be the largest gap at time `t`. Every body is within `D` of the
centre of mass (`|x_i - xc| <= D`, since `xc` lies on the segment `[x1,x2]`). So
`|L_tot| <= M D V0`, and with `|L| = |L_tot|/((m1 m2/M) sqrt(G M d))` and the value `|L| = rho
sqrt(K)/p` from section 3,

    D >= c1 / p,     c1 = rho sqrt(K) / (C_L V0),   C_L = M / ((m1 m2/M) sqrt(G M d)),

a constant depending only on the masses. This holds at **every** time, including `t = 0`, since
`L` is conserved.

**Step 3 (some gap is small).** `E <= -1/4` and `K_tot >= 0` give `U <= -1/4`, i.e.
`sum mu_ij/d_ij >= 1/4`. If every term were below `1/12` the sum would be below `1/4`, so some
term is at least `1/12`, giving a gap `<= 12 max mu_ij =: C1`.

**Step 4 (the other gaps are large).** Let `d1 <= d2 <= d3` be the gaps, so `d1 <= C1` and
`d3 = D >= c1/p`. The three bodies make a triangle, so `d3 <= d1 + d2`, hence `d2 >= c1/p - C1`.
Choose `p0` so that `c1/p0 > 4 C1`; then `d2 > 3 C1 >= C1`. So at each fixed time exactly one gap
is at most `C1`, and the other two are at least `c1/p - C1`.

**Step 5 (the identity is fixed).** `g(t) = d12(t)` is continuous on `[0,T]` (gaps are continuous
because the bodies never coincide on the prefix). By step 4, for every `t`, either `g(t) <= C1`
or `g(t) >= c1/p - C1 > 3 C1`, never a value in `(C1, c1/p - C1)`. At `t = 0` pair 12 is closest,
so `g(0) <= C1`. If `g(t1) >= c1/p - C1` for some `t1`, the intermediate value theorem gives a
time in `[0,t1]` where `g` takes a value in the forbidden interval, contradicting step 4. Hence
`g(t) <= C1` on all of `[0,T]`: **pair 12 is the closest pair at every time**, and `d13, d23 >=
c1/p - C1 > 3 C1` at every time. This is (i).

### (ii) The bounds at every time

* `r = d12 <= C1`.
* `|s| = |q x u| <= r |u| <= C1 U0 =: C_s`.
* From `L = s + rho h`, `rho |h|` lies between `|L| - |s|` and `|L| + |s|`. With
  `|L| = rho sqrt(K)/p`, this is `rho |h| = rho sqrt(K)/p + O(1)`, so `|h| = sqrt(K)/p + O(1)`.
* `R >= d13 - r >= c1/p - 2 C1` (since `|x3 - xc| >= |x3 - x1| - |x1 - xc| >= d13 - r`).
* **Tide.** `Psi = lambda95[alpha/|Y-beta q| + beta/|Y+alpha q| - 1/R]`. Each `|Y +- (.)q|` lies
  in `[R - r, R + r]`, and `|1/x - 1/R| <= r/((R-r)R) <= 2 r/R^2` for `x` within `r` of `R`. So
  `|Psi| <= 2 lambda95 r/R^2 <= C_Psi p^2`, using `r <= C1` and `R >= c1/(2p)` for small `p`.
* **Outer energy from below.** For the outer Kepler motion `|V|^2 >= |h|^2/R^2` (since
  `|h| = |Y x V| <= R|V|`), so with `y = 1/R`, `B >= |h|^2 y^2/2 - K y >= -K^2/(2|h|^2)` by
  completing the square. With `|h| = sqrt(K)/p + O(1)` this gives `rho B >= -C_B p^2`. This is an
  exact bound from the angular momentum; it needs no bound on `|A|` and no information on `R`
  beyond `R > 0`.
* **Inner energy from above.** `eps = E - rho B + Psi <= (-1/2 + eta p^2) + C_B p^2 + C_Psi p^2
  = -1/2 + C p^2`. For small `p` (`C p^2 <= 1/4`) this is `< 0`, and `a <= 2` (section 5).

This is (ii). It is exactly `h12` (ii), with `h12`'s J1 read join replaced by section 3. **No
use is made of `h12` (b')**, the lower bound `eps >= -1/2 - C p^2`; that is the point of the
packet, and it is why the route is noncircular (the upper bound for `a` comes from (ii), the lower
bound from the floor `r >= 1`, and `h12` (b') needs the results that follow).

## 5. The axis bounds and the distance and speed bounds in axis units

**Upper `a <= 2`.** From (ii), `eps <= -1/2 + x` with `x = C p^2 <= 1/4`, so `e = -eps >= 1/4`
and `a = 1/(2e) <= 2` (`inner_axis_is_at_most_two`).

**Lower `a >= 1/2`.** `eps = |u|^2/2 - 1/r >= -1/r`, and `r >= 1` (H3 at time `t`). With
`eps < 0` this gives `e = -eps <= 1/r <= 1`, so `a = 1/(2e) >= 1/2`
(`inner_axis_is_at_least_one_half`). **Only the floor at the same instant is used**, never
`h12` (b'), never a bound on `a`.

So `1/2 <= a(t) <= 2` at every `t` of the safe prefix, and `eps(t) < 0` throughout. The word
"uniform" is only pointwise: `a(t)` is a value at each `t`, and no claim is made about how it
changes.

**Distance.** `R' = R/a` with `0 < a <= 2` gives `R' >= R/2 >= c1/(2p) - C1 >= c1/(4p)` when
`p <= c1/(4 C1)` (`distance_in_axis_units_is_at_least_half_the_distance`,
`distance_in_axis_units_is_at_least_c1_over_4p`).

**Radial speed.** `w = Y.V/R`, `w' = w sqrt(a)`, `|w| <= |V| <= V0`, `a <= 2`, so
`|w'| <= sqrt(2) V0 < (3/2) V0` (`radial_velocity_in_axis_units_is_bounded`).

## 6. Note 89 condition (1) in the `-7|w'|` form at `D = R'/2`

Condition (1) of note 89 states `R0 + 7 min(0,w0) - 2.04 c > D + 49 (1 + gamma)/(2 D^2)`. Since
`min(0,w') >= -|w'|`, the stronger **`-7|w'|` form**

    R' - 7 |w'| - 2.04 c > D + 49 (1 + gamma)/(2 D^2),   D = R'/2,                     (6.1)

implies (1) with either sign of `w'`, hence in both time directions at once (this is the
"minimum over both directions" the task asks for; it replaces the two separate `min(0,w0)` forms
of `r2-g6a-bootstrap`).

With `D = R'/2`, (6.1) is `R'/2 - 7|w'| - 2.04 c > 98 (1 + gamma)/R'^2`. Let

    X0 = 21 V0 + 5 + 196 (1 + gamma),       p0 <= c1 / (4 X0).

By section 5, `R' >= c1/(4p) >= X0 >= 5 > 1`, `|w'| <= (3/2) V0`, and `c <= 1`. Then

    R'/2 - 7|w'| - 2.04 c - 98 (1 + gamma)/R'^2
      >= R'/2 - (21/2) V0 - 2.04 - 98 (1 + gamma)
      >= [ (21/2) V0 + 5/2 + 98 (1 + gamma) ] - (21/2) V0 - 2.04 - 98 (1 + gamma)
      = 5/2 - 2.04 = 0.46 > 0,

using `R' >= 1` so `98 (1+gamma)/R'^2 <= 98 (1 + gamma)`. The margin `0.46` is explicit and
strict, so (6.1) holds at every `t` of the prefix (`hypothesis_one_in_the_minus_seven_abs_w_form`;
the constant `5/2 - 2.04 = 0.46` is checked exactly).

**The smallness parameter.** With `y = 1/R' <= 4p/c1 =: 4z`,

    lambda = 2 gamma / D^3 = 16 gamma / R'^3 <= 1024 gamma z^3 = 1024 gamma (p/c1)^3.

This is `<= 1/1000` when `gamma (p/c1)^3 <= 1/1024000` (since `1024/1024000 = 1/1000`);
`tidal_smallness_parameter_is_cubic_in_p` checks that `16 gamma y^3 <= 1024 gamma z^3 <= 1/1000`.
So `lambda = O(p^3)` and the note-89 smallness holds for all small `p`.

## 7. The complete axis-unit dictionary

At each time `t` rescale length by the osculating axis `a = a(t)` and time by `a^{3/2}`:
`q_ax = q/a`, `Y_ax = Y/a`, `r_ax = r/a`, `R_ax = R/a`, `t_ax = t/a^{3/2}`. Velocities scale by
`a^{-1/2}` (a length over the time `a^{3/2}`), so `u_ax = u sqrt(a)`, `V_ax = V sqrt(a)`,
`w_ax = w sqrt(a)`; and `s_ax = q_ax x u_ax = s / sqrt(a)`.

* **Inverse axis.** `rho_ax = 2/r_ax - |u_ax|^2 = a (2/r - |u|^2) = a rho_inv = a (1/a) = 1`.
  So the semimajor axis in axis units is `1` (`inverse_axis_in_axis_units_is_one`,
  `inner_energy_is_minus_one_half_at_the_axis`). The identity holds for **any** `t`, not only
  `t = 0`.
* **Inner Kepler term.** `q_ax'' = -q_ax/r_ax^3 + T_ax` with the **same** tide coefficient
  `gamma` and, for the outer equation, the same `K = 1 + gamma`, `alpha, beta`
  (`gamma_c_and_e_do_not_rescale`, `coupling_prefactor_is_lambda_95`).
* **Spin.** `|s_ax|^2 = |s|^2 / a`, i.e. `|s|^2 = a |s_ax|^2` (`spin_squared_scales_by_the_axis`,
  `velocity_scale_is_sqrt_a`).
* **Eccentricity.** `e^2 = 1 - |s|^2/a` (note-95 units) and `e_ax^2 = 1 - |s_ax|^2/a_ax` with
  `a_ax = 1`. Substituting `|s|^2 = a |s_ax|^2` gives `e_ax^2 = 1 - |s_ax|^2 = 1 - |s|^2/a =
  e^2`; with `e, e_ax >= 0`, `e = e_ax` (`eccentricity_is_unchanged`).
* **Time.** `t = a^{3/2} t_ax`, written squared as `t^2 = a^3 t_ax^2`
  (`time_scales_by_the_three_halves_power`). A window of `7` in axis time is `7 a^{3/2}` in
  note-95 time units, and `a <= 2` gives `7 a^{3/2} <= 7 * 2^{3/2} < 20`
  (`axis_window_is_below_twenty_note_95_units`).
* **Unchanged constants.** `gamma = m3/M` and `c = max(alpha, beta)` are ratios of masses, and the
  eccentricity `e` is dimensionless; a change of length or time unit leaves all three fixed
  (`gamma_c_and_e_do_not_rescale`, `eccentricity_is_unchanged`). The four symbol clashes between
  notes 89 and 95 (`rho`, `lambda`, `B`, `d`) are resolved in the notes' own files; no
  statement here depends on either note's `rho`, `lambda` or `B`.

## 8. The explicit constant p0

Let `p0` be the least of:

1. `h12`'s own `p0` (so `c1/p0 > 4 C1` and `eta p0^2 <= 1/4`);
2. `sqrt(1/(4C))`, so `C p0^2 <= 1/4` (this is the `x <= 1/4` of section 5);
3. `c1/(4 C1)`, so `R' >= c1/(4p)` from `R >= c1/p - 2 C1`;
4. `c1/(4 X0)`, `X0 = 21 V0 + 5 + 196 (1 + gamma)`, `V0 = sqrt(2 kappa/rho)`, so (6.1) holds;
5. `c1 (1/(1024000 gamma))^{1/3}`, so `lambda <= 1/1000`.

Each depends only on the masses and `eta` (`C` also on `eta`), and none depends on `t`, `T`, `p`
or the orbit. Items 3 and 4 are linear in `p`, item 2 is `p^2 <= 1/(4C)`, item 5 is
`p^3 <= c1^3/(1024000 gamma)`: rational inequalities once `c1, C1, C, V0, kappa` are given numbers.

## 9. Respect for the apoapsis counterexample

[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) refutes the
unconditional bound `e <= C p^2` on a short safe prefix: a sequence `p_n -> 0` with `h12`'s data,
`R = kappa theta^2/p_n^2`, `theta -> 1`, and `e(0) = 1/2` exactly. This leaf makes **no**
eccentricity claim and is consistent with that refutation: its item (i) and (ii) are the trapping
and size bounds, whose counterexample witness satisfies `a = 1`, `r <= 3/2`, `r^2|u|^2 = r(2-r)
<= 1` on the controlled prefix, so `1/2 <= a <= 2` and `R' >= c1/(4p)` hold there. The window
clause stays needed for `h14` and `h311`, not for this packet. The upper eccentricity bound is
**not** reasserted here.

## 10. Sources, and whether they were read

Nothing is imported as a premise. The proof is self-contained given its hypotheses and the
foundational facts listed below.

* **Note 95, section 1**: reading for the meanings of `q, Y, rho, B, Psi, epsilon, L, p`. Its
  identities `E = eps + rho B - Psi` and `L = s + rho h` are **re-derived from Newton** in
  section 3, not treated as sourced authority. Note 95 was **not** consulted in this pass.
* **Note 89, sections 1 and 2**: reading only for the **form** of condition (1) and the bound
  `lambda = 2 gamma/D^3`. Condition (1) is used as a **hypothesis** of the packet (section 6),
  not derived. The proofs of note 89 sections 2 to 4 are not used.
* **h12** ([h12-nearest-pair-trapped](h12-nearest-pair-trapped.md)): **read** in full. Its
  items (i) and (ii) are re-proved in section 4 with J1 derived (section 3); its (b') is not used;
  its J2 (standard facts) is section 3 and section 2; its J3 is the definition (H3); its J4 is (b').
* **[r2-g6a-hypothesis-check](r2-g6a-hypothesis-check.md)**: **read** in full. It proves the same
  (a), (b) statements with the read joins J1 to J4. Its J1 to J4 are removed here; its statements
  (a) and (b) are reproduced.
* **[r2-g6a-units-dictionary](r2-g6a-units-dictionary.md)** and its program: **read** in full; the
  dictionary of section 7 is the same computation, re-derived here.
* **[r2-g6a-kepler-identities](r2-g6a-kepler-identities.md)**: **read**; the identity
  `e^2 = 1 - |s|^2/a` is used in section 7 and re-derived there.
* **[h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md)**,
  **[r2-g6a-clock-lemma](r2-g6a-clock-lemma.md)**,
  **[r3-k7-clock-tide-field-bound](r3-k7-clock-tide-field-bound.md)**,
  **[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md)**:
  **read**; none is used as a premise. The first-exit leaf shares the foundational-fact list and
  the fixed-`d`-free style; the tide bound is re-proved (section 4, tide step) in note-95 units.
* **[H-ROUND2.md](H-ROUND2.md)**, **[H-ROUND3.md](H-ROUND3.md)**, **[H-README.md](H-README.md)**,
  **[LEAF_B.md](../../LEAF_B.md)** sections H, H6, H7: **read**.
* **No outside paper was read**, and nothing rests on one. No float run is used; every number
  is an exact rational.

## 11. The program and its checks

`uv run chemlean three_bodies/leaves/h4-k7-clock-direct-input-packet.chem.py` reports
`ok (9 assertions, 19 theorems; resting 19 on assumptions)`. `uv run chemlean --sorries` on the
same file reports the same line and **lists no `sorry`**. The "assumptions" are the `given`
hypotheses of the scalar implications (for example `a > 0`, `|w'| <= (3/2) V0`), which are
discharged in the prose above.

The program checks, all exactly: the arithmetic `15 lambda_max = 15/1000`, `2 < 2.04 * .985`,
`1 < 1.008^2 * .985`, `7 * 2.016 = 14.112 < 15`, `5/2 - 2.04 = 0.46 > 0`,
`1024/1024000 = 1/1000`; the axis bounds `1/2 <= a <= 2`, `R' >= R/2 >= c1/(4p)`,
`|w'| <= (3/2) V0`; the `-7|w'|` form of condition (1) at `D = R'/2`; the cubic bound
`16 gamma y^3 <= 1024 gamma z^3 <= 1/1000`; and the dictionary algebra `rho_ax = 1`,
`|s|^2 = a|s_ax|^2`, `e = e_ax`, `t^2 = a^3 t_ax^2`, `7 a^{3/2} < 20`, the Jacobi weights
`lambda95 = gamma/nu`, `rho = lambda95/K`, `eps_ax = -1/2`. It does **not** and cannot check the
calculus (derivatives, conservation, the mean value inequality, the FTC) or the continuity and
first-identity argument of section 4 step 5; chemlean has no derivative of a function and no
integral.

## 12. Joins, sorries, and what a second reader must check

* **Joins made only by reading: none.** No note, paper or sibling leaf is used as a premise.
* **Named `sorry`: none.** `--sorries` lists nothing.
* **Open reductions: none.** Every step is shown.

The only non-derived ingredients are foundational real-analysis facts, all applied to functions
explicitly shown to be `C^1` or `C^2`:

* Newton's law as the model (the displayed equations of section 2), and that the force is central;
* the chain rule, the product rule, the fundamental theorem of calculus, and "a `C^1` function
  with zero derivative on an interval is constant" (energy and angular-momentum conservation,
  section 3; the mean value inequality along the pair segment, section 4);
* Cauchy-Schwarz / the Lagrange identity for `R^3` (`|Y.V| <= R|V|`, `|Y x V| <= R|V|`, section 4);
* continuity of gaps, and the intermediate value theorem (section 4 step 5).

These are the same foundations the whole `k7` core rests on, and chemlean has no derivative or
integral, so they cannot be machine-checked; they are named rather than hidden. **Strict closure**
in the sense of [H-README.md](H-README.md) additionally requires an **independent second agent**
to read this argument for missing cases, unjustified hypotheses and gaps between the lemmas of
which this is one. That independent check has **not** been performed here; this leaf reports
**proved** on its own completeness (every step shown, no `sorry`, no read-only join, no open
reduction), and a second agent is what the workflow's judge supplies.
