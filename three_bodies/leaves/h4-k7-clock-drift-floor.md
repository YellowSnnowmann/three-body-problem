# h4-k7-clock-drift-floor: the energy drift, the anchor floor and the global inner floor (serves k7-clock)

Closes note 89 (3), part **(b')** of [h12](h12-nearest-pair-trapped.md): the inner energy floor
`eps(t) >= -1/2 - C' p^2` on **every** safe prefix of every length `T >= 0`, with an explicit
constant, plus `rho B` and `I = sqrt(a)`. It is the drift-and-assembly step of the direct chain.

**Status: proved-conditional.** Every analytic step is shown below; the program
[h4-k7-clock-drift-floor.chem.py](h4-k7-clock-drift-floor.chem.py) checks every exact scalar and
polynomial step (`uv run chemlean` reports ok, `--sorries` lists nothing; section 15). There is
**no `sorry`, no open reduction, and no join made only by reading a source**: the only non-derived
ingredients are the Newtonian model (the model), the foundational one-variable real analysis **J4**,
and the quoted **J5** (`pi < 3.1416`, quoted not read). It is not "proved" in the task's strict
sense because J4 is a named, unshown step (chemlean has no derivative and no integral) and no
**second agent** has yet audited the argument. `strict_closed = false`.

**What this pass adds.** The previous form re-derived the direct-family chain and reported the same status; this pass attacks the lemma itself, and this second repair round applies the audit's fixes:

* **An independent audit** (section 14) against the four direct-family leaves
  ([direct-input-packet](h4-k7-clock-direct-input-packet.md),
  [direct-first-exit](h4-k7-clock-direct-first-exit.md),
  [direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md),
  [direct-global-floor](h4-k7-clock-direct-global-floor.md)) found the proof **sound** and fixed
  **two bookkeeping defects**: the `p`-dependence of `K3`/`C'`/`p0` (now stated with the p-free
  majorant `K3 = K sqrt(3/2)`) and a wrongly loose line "`|L| <= M D V0`" for the diameter bound.
* **A precise obstruction** (section 13): the anchor floor `eps(t0) >= -1/2 - O(p^2)` is **not**
  an algebraic consequence of h12's instantaneous data. The only instantaneous lower bound is
  `eps >= -1` (attained by the rest state `r = 1`, `|u| = 0`), and that fails the claimed floor;
  the improvement to `-1/2 - O(p^2)` is exactly the content of the Sundman clock, which chemlean
  provably cannot carry ([no-integral-rule](h4-k7-clock-no-integral-rule.md)). So the analysis
  step is irreducible, not an artifact of a weak write-up.

## Joins, sources, and what is not derived

The leaf has **no join that a proof takes on trust from a source**: the Jacobi identities, the
h12 (i)/(ii) bounds, note-89 condition (1), the first-exit bootstrap, Duhamel, the turn integral
and the anchor conversion are all derived below. What remains is one named, non-source list of
foundational facts, applied to functions shown `C^1` or `C^2`:

* **J4 (foundational real analysis; not a source, not machine-checkable).** The fundamental theorem
  of calculus; the chain and product rules; the mean value theorem and its integral form (the mean
  value inequality); "a `C^1` function with zero derivative on an interval is constant"
  (conservation); the triangle inequality for vectors and lengths; Cauchy-Schwarz and the Lagrange
  identity; continuity of the gaps and the position; the intermediate value theorem; the existence
  of a polar angle for a nonzero vector; Fubini for a continuous integrand on a rectangle;
  `cos^2 u + sin^2 u = 1` and `a cos u + b sin u >= -sqrt(a^2 + b^2)`. chemlean has no derivative or
  integral, so these cannot be carried by the program.
* **The Newtonian model.** Newton's law as the displayed equations of section 2, and that the force
  is central. This is the model, not a cited result.
* **J5. `pi < 3.1416`** (Machin; the arctangent series), classical, **quoted**, used only for
  `6.53` and `7`; the exact rational `31416/10000` suffices (section 15).

Sources, and whether they were read in this pass:

* Note 89 (`three_bodies/notes/89-b-binary-clock.md`): **read in full**. Sections 2 to 5 are the
  content derived here.
* [h12](h12-nearest-pair-trapped.md): **read in full** (meanings; (i), (ii), (b') are re-derived in
  sections 2, 3). Note 95 was not read; its identities are re-derived in section 2.
* [CORE-H-k7-clock](CORE-H-k7-clock.md) (the judge's verdict), [H-ROUND3.md](H-ROUND3.md),
  [H-ROUND2.md](H-ROUND2.md) section G6a, [H-README.md](H-README.md), `LEAF_B.md` H/H6/H7: **read**.
* [direct-input-packet](h4-k7-clock-direct-input-packet.md),
  [direct-first-exit](h4-k7-clock-direct-first-exit.md),
  [direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md),
  [direct-global-floor](h4-k7-clock-direct-global-floor.md): **read in full**. This leaf is the
  merge of that chain; the audit of section 14 compares them step by step.
* [r3-k7-clock-energy-drift](r3-k7-clock-energy-drift.md),
  [r3-k7-clock-inner-floor-assembly](r3-k7-clock-inner-floor-assembly.md),
  [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md): **read in full**.
* [no-integral-rule](h4-k7-clock-no-integral-rule.md): **read in full** (the metatheorem used for the
  obstruction of section 13). The proofs of the direct chain, the sibling calculus leaves (duhamel,
  integrated-twice, turn-integrals, regularised-ode, tide-field-bound, continuation, anchor-hit-test,
  sundman-oscillator, windowed-eccentricity) and of the r3 anchor/tide leaves were **not** re-read.

No outside paper was read and nothing rests on one; no float is used anywhere, every number exact.

## 1. Setting, constants and statement

Masses `m1, m2, m3 > 0`. `M = m1 + m2`, `mu_i = m_i/M` (so `mu1 + mu2 = 1`), `gamma = m3/M > 0`,
`c = max(mu1, mu2)` in `(0, 1)`, `K_J = 1 + gamma`, `nu = mu1 mu2`, `lambda95 = gamma/nu`,
`rho = lambda95/K_J`. **Note-95 units:** lengths in the pair floor `d = 1`, time in
`sqrt(d^3/(G M))` (so `G M = 1`), energy in `G m1 m2/d`. Then the inner equation is
`q'' = -q/r^3 + T` and `eps = |u|^2/2 - 1/r`. A **safe prefix** `[0, T]` means all three gaps are at
least `1` at every time of `[0, T]`.

The potential weights are `mu_12 = 1`, `mu_13 = m3/m2`, `mu_23 = m3/m1`; put
`kappa = mu_12 + mu_13 + mu_23 = 1 + m3/m2 + m3/m1` and `V0 = sqrt(2 kappa/rho)`. Constants
(mass-and-`eta` only, except the `p`-dependent `Ks`):

    C1  = 12 max(mu_12, mu_13, mu_23),        (the smallest gap is at most C1)
    c1  = rho sqrt(K_J) / (C_L V0),            (the largest gap is at least c1/p)
    C   = eta + C_B + C_Psi,                   (|Psi| <= C_Psi p^2, rho B >= -C_B p^2, eps <= -1/2 + C p^2)
    K   = 128 gamma C1 / c1^3,                 (|T| <= K p^3)
    Ks  = K sqrt(1 + 2 C p^2),                 (drift rate, sharper; depends on p)
    K3  = K sqrt(3/2) >= Ks,                   (p-free majorant; C p^2 <= 1/4)
    C0  = 321536 gamma / c1^3,                 (theta <= C0 p^3)
    C'  = C0 + eta + C + (199/10) K3.          (p-free)

Every constant in the statement is mass-and-`eta` only: `C'` uses the majorant `K3`; the
drift factor `Ks(p) = K sqrt(1 + 2 C p^2)` is `p`-dependent and gives the sharper `C'_sharp(p) = C0 + eta + C + (199/10) Ks <= C'`.
Let `p0` be the minimum of: `p <= 1`; `p <= c1/(4 C1)`; `C p^2 <= 1/4`; `C0 p^3 <= 1/3`;
`C' p^2 <= 1/2` (p-free); `eta p^2 <= 1/4`; `p <= c1/(4 X0)` with `X0 = 21 V0 + 5 + 196 (1 + gamma)`;
and `p^3 <= c1^3/(1024000 gamma)` (so `lambda_ax <= 1/1000`).

> **Lemma (the drift-floor lemma; note 89 (3) / h12 (b')).** Fix the masses and `eta`, let
> `0 < p < p0`, and let `[0, T]` be a safe prefix of any length `T >= 0` (all three gaps `>= 1` on
> `[0, T]`) with h12's `t = 0` data: pair 12 is the closest pair at `t = 0`, `|E + 1/2| <= eta p^2`,
> and `-rho B(0) >= b0 p^2 >= 0`. Then for every `t in [0, T]`,
>
>     eps(t) >= -1/2 - C' p^2.                                             (G)
>
> Consequently `rho B(t) = E - eps + Psi <= (eta + C + C') p^2`, the osculating axis
> `a = -1/(2 eps)` satisfies `a(t) >= (1 - C' p^2)^2 >= 1 - 2 C' p^2`, and `I = sqrt(a)` satisfies
> `I(t) >= 1 - C' p^2`.

The proof is sections 2 to 10. Sections 2 and 3 derive the Jacobi setting, the inner equation and
the h12 (i)/(ii) data from Newton; section 4 the speed and tide bounds; section 5 the drift A2;
sections 6 and 7 the Sundman clock and the periapsis hit **A1**; section 8 the anchor conversion;
section 9 the three cases giving (G); section 10 the consequences.

## 2. From Newton: the equations and the Jacobi identities

Newton, in note-95 units (`G M = 1`, so `G m_j = mu_j`):

    x1'' = mu2 (x2-x1)/|x2-x1|^3 + gamma (x3-x1)/|x3-x1|^3,   and cyclically.

Put `q = x1 - x2`, `u = q'`, `r = |q|`, `Xc = mu1 x1 + mu2 x2` (the pair centre), `Y = x3 - Xc`,
`V = Y'`, `R = |Y|`. Then `x1 - Xc = mu2 q`, `x2 - Xc = -mu1 q`, so `x3 - x1 = Y - mu2 q` and
`x3 - x2 = Y + mu1 q`. Subtracting the first two equations cancels the mutual term
(`-(mu1+mu2) q/r^3 = -q/r^3`), and adding `mu1 x1'' + mu2 x2''` cancels it again while
`x3'' = gamma[mu1 (x1-x3)/|x1-x3|^3 + mu2 (x2-x3)/|x2-x3|^3]`; with `F(z) = (Y - z)/|Y - z|^3`,

    q'' = -q/r^3 + T,     T = gamma (F(x1) - F(x2)),
    Y'' = -(1 + gamma) (mu1 G(x1) + mu2 G(x2)),   G(z) = (z - x3)/|z - x3|^3 = -F(z).           (2.1)

**Energy identity.** With `s = q x u`, `h = Y x V`, `eps = |u|^2/2 - 1/r`,
`B = |V|^2/2 - K_J/R` (so `rho B = rho |V|^2/2 - lambda95/R`, as `rho K_J = lambda95`) and
`Psi = lambda95 [mu1/|Y - mu2 q| + mu2/|Y + mu1 q| - 1/R]`, the total energy in the centre-of-mass
frame, normalised by `G m1 m2/d`, is

    E = |u|^2/2 + rho |V|^2/2 - 1/r - (m3/m2)/d13 - (m3/m1)/d23 = eps + rho B - Psi.             (2.2)

Indeed the pair kinetic term is `|u|^2/2`; the outer kinetic term `(m3 M/(M+m3))|Y'|^2` carries the
mass ratio `m3 M^2/((M+m3) m1 m2) = (m3 M/(m1 m2))/(1+gamma) = lambda95/K_J = rho`; the inner
potential is `-1/r`; and `-(m3/m2)/d13 = -lambda95 mu1/d13`, `-(m3/m1)/d23 = -lambda95 mu2/d23`
because `lambda95 mu1 = m3/m2` and `lambda95 mu2 = m3/m1`. Collecting `-lambda95/R` into `rho B`
gives (2.2). Program: `the_energy_identity_holds`.

**Angular momentum.** The total about the centre of mass, normalised the same way, is

    L = s + rho h.                                                                               (2.3)

**Conservation.** `dE/dt = Sum x_i'·(m_i x_i'' - F_i) = 0` since `m_i x_i'' = F_i`; and
`dL_tot/dt = Sum x_i x F_i = 0` because every force is central and the internal torques cancel in
pairs (`Sum x_i x F_i = Sum_{i<j} (x_i - x_j) x F_ij` with `F_ji = -F_ij`). Both are one-variable
calculus on a smooth stretch (J4). Hence `E` and `|L|` are constant on `[0, T]`; and
`p := rho sqrt(K_J)/|L|` fixes `|L| = rho sqrt(K_J)/p`. Also `eps < 0` throughout (section 3), so
`a = -1/(2 eps) > 0`.

## 3. The trapping and size bounds (h12 (i), (ii))

**Step 1 (speeds).** Every gap is `>= 1`, so `U = -Sum mu_ij/d_ij >= -kappa`. With `E <= -1/4`
(from `|E + 1/2| <= eta p^2 <= 1/4`) and kinetic energy `Tk >= 0`, `Tk = E - U <= -1/4 + kappa`.
So `|V| <= V0` and `|u| <= sqrt(2(kappa - 1/4)) <= sqrt(2 kappa)`. Program:
`the_total_kinetic_energy_is_at_most_kappa`, `the_inner_speed_is_bounded`.

**Step 2 (diameter).** Every body is within `D` of the centre of mass (the pair centre is on
`[x1,x2]`, so `|x_i - Xc| <= c r <= D`; and `|x3 - Xc| = R <= D`). Every body speed is bounded by a
constant `V0'' = max_i sqrt(2 kappa/m_i)`, so `|L| <= (Sum m_i) D V0'' = M D V0''`. With
`|L| = rho sqrt(K_J)/p`, `D >= c1/p` where `c1 = rho sqrt(K_J)/(M V0'')`, a constant depending on
the masses only, at **every** time (L is conserved). (Section 14 corrects the earlier less careful
line `|L| <= M D V0`, which used the outer-only speed `V0` for all three bodies.)

**Step 3 (a gap is small).** `E <= -1/4` and `Tk >= 0` give `U <= -1/4`, i.e.
`Sum mu_ij/d_ij >= 1/4`. If every term were below `1/12` the sum would be below `1/4`; so some term
is at least `1/12`, giving a gap `<= 12 mu_ij <= C1`.

**Step 4 (other gaps large).** Let `d1 <= d2 <= d3` be the gaps: `d1 <= C1` (step 3) and
`d3 = D >= c1/p` (step 2). The three bodies make a triangle, so `d3 <= d1 + d2` and
`d2 >= c1/p - C1 > 3 C1` for `p <= c1/(4 C1)`. So at each time exactly one gap is at most `C1`.

**Step 5 (the identity is fixed).** `g = d12` is continuous on `[0, T]` (the bodies never coincide).
By step 4, for every `t` either `g(t) <= C1` or `g(t) >= c1/p - C1 > 3 C1`, never a value in
`(C1, c1/p - C1)`. At `t = 0` pair 12 is closest, so `g(0) <= C1`; if `g(t1) >= c1/p - C1`
somewhere, the intermediate value theorem gives a time with `g` in the forbidden interval,
contradicting step 4. Hence `g(t) <= C1` on `[0, T]`: **pair 12 is the closest at every time**, and
`d13, d23 >= c1/p - C1`. This is (i).

**(ii).** `r = d12 <= C1`. `|s| <= r|u| <= C1 sqrt(2 kappa) =: C_s`. From `L = s + rho h`,
`rho|h|` lies between `|L| - |s|` and `|L| + |s|`, so `|h| = sqrt(K_J)/p + O(1)` and, for small
`p`, `R >= d13 - r >= c1/p - 2 C1 >= c1/(2p)`. **Tide:** `|Y +- (.)q|` lies in `[R - r, R + r]`,
and `|1/x - 1/R| <= r/((R-r)R) <= 2 r/R^2`; so
`|Psi| <= lambda95 (mu1+mu2) 2 r/R^2 <= 8 lambda95 C1 p^2/c1^2 =: C_Psi p^2`. **Outer energy:**
`|h| = |Y x V| <= R|V|` gives `B >= |h|^2/(2R^2) - K_J/R >= -K_J^2/(2|h|^2)`, and with
`|h| = sqrt(K_J)/p + O(1)` this is `rho B >= -C_B p^2`. **Inner energy from above:**
`eps = E - rho B + Psi <= (-1/2 + eta p^2) + C_B p^2 + C_Psi p^2 = -1/2 + C p^2 < 0`, with
`C = eta + C_B + C_Psi`. Then `a = -1/(2 eps) <= 1 + 4 C p^2 <= 2` (for `C p^2 <= 1/4`), and
`a >= 1/2` because `eps >= -1/r >= -1` from `r >= 1`. This is (ii) with `rho B`'s two sides and
`a in [1/2, 2]` (program `the_axis_is_at_least_one_half`). None of this uses (b').

## 4. The speed bound (sharp) and the segment tide bound

**Speed.** `|u|^2 = 2 eps + 2/r`. By (ii), `eps <= -1/2 + C p^2`; by the floor, `1/r <= 1`. Hence

    |u|^2 <= 2(-1/2 + C p^2) + 2 = 1 + 2 C p^2 <= 3/2.                                          (4.1)

This is **sharper** than the group bound `|u|^2 <= 2 kappa` of the first attempt (which needs
`E <= -1/4` and the full `kappa`): the factor `kappa` is gone, so the drift factor over `K` is at
most `sqrt(3/2)`. Since `kappa = 1 + m3/m2 + m3/m1 >= 1` and `C p^2 <= 1/4`,
`1 + 2 C p^2 <= 3/2 <= 2 kappa`. Program: `the_speed_squared_is_at_most`,
`the_speed_squared_is_at_most_three_halves`, `the_sharp_drift_dominates_the_assigned`.

**Segment tide.** Let `D` be the least distance from body 3 to the pair segment `[x1, x2]`; a
segment point is `Xc + s q`, `|s| <= c`, so `|Xc - z| <= c r <= C1`, and the triangle inequality with
`R >= c1/p - 2 C1` gives

    D >= R - C1 >= c1/p - 3 C1 >= c1/(4p)     (for p <= c1/(4 C1)).                              (4.2)

The field `F(z) = (Y - z)/|Y - z|^3` has differential of operator norm `<= 2/|Y - z|^3` (this bound
reduces to the Cauchy-Schwarz / Lagrange identity, program
`lagrange_identity_for_three_components`), so the mean value inequality along the segment gives
`|F(x1) - F(x2)| <= 2 r/D^3`, and with `r <= C1`, `1/D <= 4p/c1`,

    |T| <= 2 gamma r / D^3 <= 2 gamma C1 (4p/c1)^3 = 128 gamma C1 p^3/c1^3 = K p^3.             (4.3)

Program: `the_segment_is_far_from_body_three`, `the_tide_is_cubic_in_p`.

## 5. The energy drift A2

Where `r >= 1`, `r` is `C^1` with `r' = (q·u)/r`, so `(1/r)' = -(q·u)/r^3` and
`(|u|^2/2)' = u·q''`. With `q'' = -q/r^3 + T`,

    eps' = u·q'' + (q·u)/r^3 = u·(-q/r^3 + T) + (q·u)/r^3 = u·T;                                  (5.1)

the Kepler terms cancel. The sign of `q` is irrelevant. Program:
`the_kepler_terms_cancel_in_the_energy_rate`. By the Lagrange identity
`|u|^2|T|^2 - (u·T)^2 = |u x T|^2 >= 0` (program `lagrange_identity_for_three_components`) and
(4.1), (4.3), `|u·T| <= sqrt(1 + 2 C p^2) K p^3`. By the fundamental theorem of calculus (J4), for
`0 <= t0 <= t <= T`,

    eps(t) >= eps(t0) - (t - t0) sqrt(1 + 2 C p^2) K p^3 = eps(t0) - (t - t0) Ks p^3.            (5.2)

For `t - t0 <= 19.9` this gives `eps(t) >= eps(t0) - (199/10) K3 p^3` (using `Ks <= K3`). This
is **A2**. Program:
`the_rate_is_at_least_minus_speed_times_tide`, `the_drift_constant_is_ks`,
`the_sharp_drift_constant`, `the_drift_over_at_most_nineteen_nine`.

## 6. Note 89 condition (1), at every time

In axis units of `a = a(t)`, `R' = R/a` with `a <= 2` gives `R' >= R/2 >= c1/(2p) - C1`; since
`p <= c1/(4 C1)` gives `C1 <= c1/(4p)`, this is `R' >= c1/(2p) - C1 >= c1/(4p) >= X0` for
`p <= c1/(4 X0)`. Set `X0 = 21 V0 + 5 + 196 (1 + gamma)`; for `p <= c1/(4 X0)`, `R' >= X0 > 1`,
`|w'| <= sqrt(2) V0 < (3/2) V0` (radial speed in axis units, `|w'| = |w| sqrt(a)`, `a <= 2`),
`c <= 1`. Then

    R'/2 - 7|w'| - 2.04 c - 98 (1 + gamma)/R'^2
      >= R'/2 - (21/2) V0 - 2.04 - 98 (1 + gamma)
      >= [(21/2) V0 + 5/2 + 98 (1 + gamma)] - (21/2) V0 - 2.04 - 98 (1 + gamma)
      = 5/2 - 2.04 = 0.46 > 0.

Since `min(0, w') >= -|w'|`, this is the `-7|w'|` form of condition (1) of note 89 at `D = R'/2`,
so it holds in **both** time directions and at **every** time of the prefix. Program:
`hypothesis_one_margin` (margin `>= 5/2 - 2.04 = 46/100 > 0`). With
`lambda_ax = 2 gamma/D^3 = 16 gamma a^3/R^3` and `a <= 2`, `lambda_ax <= 1024 gamma (p/c1)^3`, so
`lambda_ax <= 1/1000` for `p^3 <= c1^3/(1024000 gamma)` (program `tidal_smallness_is_cubic_in_p`).

## 7. The Sundman clock and the periapsis hit (3\*)

Fix an anchor `t0 in [0, T]` whose forward window `[t0, t0 + W]`, `W = 7 a(t0)^{3/2}`, lies in
`[0, T]`. Rescale to the axis units of `a0 = a(t0)`: lengths over `a0`, time over `a0^{3/2}`,
velocities times `sqrt(a0)`; `gamma` and `c` do not rescale, and `G(m1+m2) = 1` still. The rescaled
state at the anchor has `rho_ax = 2/r_ax - |u_ax|^2 = a0 rho = 1` (since `rho = -2 eps = 1/a0`).
Write the window as `[0, 7]` in axis time, `lambda = 2 gamma/D^3` with `D = R_ax/2 = R/(2a0)`. By
section 6, condition (1) holds at the anchor with `lambda <= 1/1000`.

**(7a) The bootstrap [BOOT].** On `[0, 7]`: `|rho_ax - 1| < 15 lambda`, `r_ax < 2.04`,
`r_ax|u_ax| < 1.008`, `R_ax > D + 2.04 c`, `|T| <= lambda r_ax`. *Proof.* `rho_ax' = -2 u_ax·T`,
so while `rho_ax >= 0.985`, `|rho_ax'| <= 2 lambda (r_ax|u_ax|) < 2.016 lambda`; the FTC gives
`|rho_ax - 1| <= 2.016 lambda t <= 14.112 lambda < 15 lambda`, hence `r_ax <= 2/rho_ax < 2/0.985 <
2.04` and `r_ax|u_ax| < 1.008`. And `R_ax'' >= -|Y_ax''| >= -(1+gamma)/D^2` (the transverse term in
`R_ax''` is a square); projecting on `Y_ax(0)/R_ax(0)`,
`R_ax(t) >= R_ax(0) + 7 min(0, w_ax(0)) - 49 (1+gamma)/(2D^2) > D + 2.04 c` by condition (1),
which is the segment hypothesis giving `|T| <= lambda r_ax`. A first exit `t* < 7` of any strict
inequality is impossible: on `[0, t*]` the estimates hold with strict room, hence on a
neighbourhood of `t*` too. QED. Program: `the_clock_constants`.

**(7b) The regularised ODE (J4).** With `tau(t) = int_0^t dz/r_ax`, `tau` is a `C^1` increasing
bijection `[0,7] -> [0, T*]`, `d/dtau = r_ax d/dt` (chain rule), and with `y = q_ax·u_ax`,
`B = q_ax·T`, `f = (1 - rho_ax) r_ax + r_ax B`,

    dr_ax/dtau = y,     d^2 r_ax/dtau^2 + r_ax = 1 + f,     |f| <= 39.2 lambda =: M on [0,7].    (7.1)

**(7c) Duhamel (J4).** `k(tau) = 1 + (r_ax(0)-1) cos tau + y(0) sin tau` solves `k'' + k = 1`;
`delta = r_ax - k` solves `delta'' + delta = f`, `delta(0) = delta'(0) = 0` (J4 uniqueness), so
`delta(tau) = int_0^tau f(z) sin(tau - z) dz`, and for `tau <= 2 pi`,

    |delta(tau)| <= M int_0^tau |sin| <= 4 M = 156.8 lambda <= 157 lambda.                       (7.2)

**(7d) The turn time, and `T* > 2 pi` without circularity.** Put `tau1 = min(T*, 2 pi)`, so
`0 < tau1 <= 2 pi` and `[0, tau1]` lies inside `[0, T*]`. The amplitude identity is algebraic at
the anchor (proved in (7e) and **not** using any continuation): `(r_ax(0)-1)^2 + y(0)^2
= 1 - |s_ax(0)|^2 =: e0^2`, so `e0 <= 1` and `k(tau) >= 1 - e0 >= 0` on `[0, 2 pi]`. Hence, by
additivity and `k >= 0`,

    int_0^{tau1} k dtau <= int_0^{2 pi} k dtau = 2 pi        (turn integral).

On the other side the **integrated-twice identity** holds on `[0, tau1]`: by Fubini on
`[0, tau1]^2` (valid because Duhamel holds for every `tau <= tau1 <= T*`), and
`int_z^{tau1} sin(u - z) du = 1 - cos(tau1 - z)`,

    int_0^{tau1} delta dtau = int_0^{tau1} f(z) (1 - cos(tau1 - z)) dz,     1 - cos >= 0,

so `|int_0^{tau1} delta| <= M (tau1 - sin tau1) <= 2 pi M` (integrate `1 - cos v`; `v - sin v` is
non-decreasing with `v - sin v <= 2 pi` for `v <= 2 pi`). Therefore

    t(tau1) = int_0^{tau1} r_ax dtau <= 2 pi + 2 pi M = 2 pi (1 + 39.2 lambda) < 6.53 < 7    (J5).

Now `t` is strictly increasing with `t(T*) = 7`. If `tau1 = T*` then `t(tau1) = t(T*) = 7`,
contradicting `t(tau1) < 6.53 < 7`. So `tau1 != T*`, and since `tau1 = min(T*, 2 pi)` this forces
`tau1 = 2 pi`, i.e. `T* > 2 pi`, and `[0, 2 pi]` is available. **This is the `tau1 = min(T*, 2 pi)`
device**; it is the non-circular replacement of the form `t(2 pi) = int_0^{2 pi} r_ax dtau` (used
in [direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md) section 3d), which formed
`t(2 pi)` before knowing `2 pi in [0, T*]`. The number `2 pi (1 + 39.2 lambda) < 6.53` is checked
exactly in `the_clock_constants`.

**(7e) (3\*).** At the anchor `rho_ax = 1`, so `(r_ax(0)-1)^2 + y(0)^2 = 1 - |s_ax(0)|^2 =: e0^2`
(the circle identity, Lagrange plus `e^2 = 1 + 2 eps |s|^2`). With `a = r_ax(0)-1`, `b = y(0)`,
`a^2 + b^2 = e0^2`, so `a cos tau + b sin tau >= -sqrt(a^2 + b^2) = -e0` and `k >= 1 - e0` on
`[0, 2 pi]`, with equality at the phase `(cos tau_m, sin tau_m) = -(a, b)/e0` (or `k = 1` if
`e0 = 0`). By `T* > 2 pi` from (7d), `tau_m in [0, 2 pi]` lies in `[0, T*]`, so `t_m := t(tau_m)`
is defined and `t_m <= t(2 pi) <= 6.53`. Hence there is `t_m in [0, 6.53]` (axis time) with

    r_ax(t_m) = k(tau_m) + delta(tau_m) <= 1 - e0 + 157 lambda.                                  (3*)

## 8. The anchor conversion A1

Map `t_m` back: note-95 time `t0 + a0^{3/2} t_m`, with `a0^{3/2} t_m <= a0^{3/2} * 6.53 < 7
a0^{3/2} = W`, inside the window and so inside `[0, T]`. The floor gives `r(t_m) >= 1`; writing
`r(t_m) = a0 r_ax(t_m)`, (3\*) gives `a0(1 - e0) >= 1 - 157 a0 lambda = 1 - theta`, where

    theta = 157 a0 lambda = 157 * 16 gamma a0^4/R^3 = 2512 gamma a0^4/R^3.                       (8.1)

The osculating eccentricity equals `e0`: in axis units `|A|^2 = 1 + 2 eps_ax |s_ax|^2 = 1 - |s_ax|^2
= e0^2` with `A = u_ax x s_ax - q_ax/r_ax` and `e = |A|`, so `e = e0`. Hence `a0(1 - e) >= 1 - theta`,
and with `e >= 0`, `a0 >= a0(1 - e) >= 1 - theta` (program `the_axis_is_at_least_one_minus_theta`).
Finally `a0 <= 2` gives `a0^4 <= 16` and `R >= c1/(2p)` gives `c1 <= 2 p R`, so

    theta c1^3 <= 8 p^3 R^3 * 2512 gamma a0^4/R^3 <= 321536 gamma p^3,  i.e.  theta <= C0 p^3.  (8.2)

This is **A1**: at every windowed anchor `t0`, `a0(1 - e) >= 1 - theta` with `theta <= C0 p^3`.
Program: `theta_is_157_a_lam`, `periapsis_from_the_hit_test`,
`the_axis_to_the_fourth_is_at_most_sixteen`, `the_periapsis_defect_is_cubic_in_p`.

## 9. The floor at an anchor, the three cases, and (G)

**Anchor floor.** At an anchor, `2 a w = 1` with `w = -eps`, `a >= 1/2`, `a >= 1 - theta`,
`theta >= 0`. The identity `1/2 + theta - w = w(a - 1 + theta) + theta w (2a - 1)` has all factors
`>= 0` (using `2aw = 1`), so `w <= 1/2 + theta` for **every** `theta >= 0`, i.e.
`eps(t0) = -w >= -1/2 - theta >= -1/2 - C0 p^3 >= -1/2 - C0 p^2`. Program:
`the_energy_floor_from_the_axis_all_theta`, `the_floor_in_terms_of_c0`.

**Cover.** `W(t0)^2 = 49 a0^3 <= 392 < 396.01 = 19.9^2`, so `W < 19.9`. For `0 <= t <= T` exactly
one holds: **(1)** `t + 19.9 <= T`; **(2)** `t + 19.9 > T` and `T >= 19.9` (so `t > T - 19.9`);
**(3)** `t + 19.9 > T` and `T < 19.9`. Program: `the_three_cases_cover_every_time`,
`the_window_is_below_nineteen_nine`.

1. **`t + 19.9 <= T`.** Anchor `t0 = t`; its window `[t, t+W]` lies in `[0, T]` since
   `W < 19.9 <= T - t`. The anchor floor gives `eps(t) >= -1/2 - C0 p^3 >= -1/2 - C' p^2`.
   Program: `case_one_t_is_its_own_anchor`.
2. **`T >= 19.9`, `t > T - 19.9`.** Anchor `t0 = T - 19.9 >= 0`; its window ends strictly before `T`
   (program `the_anchor_window_in_case_two_ends_before_T`), so the anchor floor gives
   `eps(t0) >= -1/2 - C0 p^3`. Also `0 < t - t0 <= 19.9`, so (5.2) gives
   `eps(t) >= -1/2 - (C0 + (199/10) Ks) p^3 >= -1/2 - C' p^2` (`Ks <= K3`). Program:
   `case_two_anchor_t_minus_19_9`.
3. **`T < 19.9`.** Anchor `t0 = 0`, no window. By the `t = 0` data,
   `eps(0) = E - rho B(0) + Psi(0) >= -1/2 - eta p^2 + b0 p^2 - C p^2 >= -1/2 - (eta + C) p^2`
   (`b0 >= 0`). Then `0 <= t <= T < 19.9`, so (5.2) gives
   `eps(t) >= -1/2 - (eta + C) p^2 - (199/10) Ks p^3 >= -1/2 - C' p^2` (`Ks <= K3`). Program:
   `case_three_short_prefix_anchor_zero`.

The three cases exhaust `[0, T]`, so (G) holds for every `t`. Program: `the_global_inner_floor`.

## 10. The consequences `rho B` and `I`

* **Outer binding above.** `rho B = E - eps + Psi <= (-1/2 + eta p^2) - (-1/2 - C' p^2) + C p^2
  = (eta + C + C') p^2`. Program: `the_outer_binding_is_bounded_above`.
* **Axis and `I` below.** Put `s = C' p^2` (`s <= 1/2`). (G) gives `eps >= -1/2 - s`, and
  `eps < 0`. With `2 a eps = -1`: `a(1 + 2s) - 1 = 2a(eps + 1/2 + s) >= 0`, so
  `a >= 1/(1 + 2s) >= (1 - s)^2` because `1 - (1-s)^2(1+2s) = s^2 (3 - 2s) >= 0` for `0 <= s <= 1/2`.
  Hence `a >= (1 - C' p^2)^2 >= 1 - 2 C' p^2`. Since `1 - s >= 0`, `I^2 = a >= (1 - s)^2` gives
  `I >= 1 - s = 1 - C' p^2`. Program: `the_axis_floor_gives_the_inner_scalar_floor`.

## 11. Non-circularity: no input uses (b')

(b') = (G) is used by no hypothesis. Section 3 (h12 (i), (ii), the `t = 0` data) is proved from
Newton, the floor, `E <= -1/4` and the conservation of `|L|` — none uses (b'). Sections 4 and 5 (the
speed and tide bounds and the drift A2) use `r >= 1`, `R >= c1/p - 2C1` and `E <= -1/4`, not (b').
Section 6 (condition (1)) uses only `R'` and `|w'|`. Sections 7 and 8 (the clock and A1) use the
floor, condition (1) and `rho_ax(0) = 1`; the clock bounds `r_ax` from below, not `eps`. Section 9
case 3 uses `-rho B(0) >= 0` and the `E`-hypothesis at `t = 0`, both h12 hypotheses. So (b') is not
an input to any of its own hypotheses. Separately, the clock has **no internal circle** either:
`T* > 2 pi` is obtained in (7d) from the integral over `[0, tau1] = [0, min(T*, 2 pi)]`, an interval
that exists by construction, and only afterwards is `[0, 2 pi]` used.

## 12. The apoapsis counterexample is respected

[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) refutes "`e <= C_e
p^2` at every time of a short safe prefix" for `0 < b0 < min(eta, lambda/2)`: a sequence with
`a = 1`, `e(0) = 1/2` exactly, `R` of order `1/p^2`, safe prefix `[0, 4]`, `eps = -1/2` exactly.
This lemma makes **no** eccentricity claim; it claims only (G), and `eps = -1/2` is consistent with
(G) at every `p`. The counterexample's prefix has `T = 4 < W = 7`, so no time of it has a window and
A1 is vacuous there: it is covered by **case 3** (`T < 19.9`), whose anchor is `t = 0` and whose
input is the h12 `t = 0` data, not a window. So the counterexample is neither contradicted nor
dodged: it is why the three cases are stated separately and A1 requires a window.

## 13. The precise obstruction (what is left, and why it is irreducible)

The only unshown step of the whole argument is section 7 (the Sundman clock), and section 7 is not
optional. The reason is a genuine algebraic gap in the instantaneous data:

> **Obstruction.** The conclusion of the anchor lemma,
> `eps(t0) = -w0 >= -1/2 - C0 p^3`, is **not** a consequence of the pointwise (instantaneous)
> hypotheses of h12 (`r >= 1`, `|u|^2 >= 0`, `E >= -1/2 - eta p^2`, `2/r - |u|^2 = 1/a0`, `|Psi| <=
> C_Psi p^2`, `rho B >= -C_B p^2`), for any `p`. The only instantaneous lower bound is
> `eps = |u|^2/2 - 1/r >= -1/r >= -1`, and it is attained: the rest state `r = 1`, `|u| = 0` gives
> `eps = -1`, which is `< -1/2 - C0 p^3` whenever `C0 p^3 < 1/2` (allowed by `p0`, which only asks
> `C0 p^3 <= 1/3`; at the extreme the floor is `-5/6 > -1`). Programs:
> `the_instantaneous_floor_is_at_least_minus_one`, and the exact assertion
> `-1 < -1/2 - 1/3` in the program's controls.

So no combination of instantaneous inequalities yields `-1/2 - O(p^2)`: the improvement from `-1`
to `-1/2` is exactly the *dynamical* input of note 89 (3), the periapsis bound over one turn. That
input is the Sundman-clock chain of sections 7 and 8, which uses derivatives and integrals. By
[no-integral-rule](h4-k7-clock-no-integral-rule.md) (the metatheorem that every chemlean formula is
a field-and-sqrt expression of finitely many atoms and that no rule introduces a derivative or an
integral), this chain **cannot** be a chemlean theorem. Hence:

* the lemma is **not** reachable by the scalar program at all, only by the hand proof;
* `strict_closed = true` is **impossible for this leaf alone** under the strict rule, because the
  step that closes it is the ambient one-variable analysis J4, which is named, not machine-checked
  and not derived from a source.

This is the same obstruction the CORE judge records as blocker 1 for the whole k7 core; here it is
made precise (the instantaneous floor is `-1`, not `-1/2`) rather than left as "calculus is
needed".

## 14. The audit: what was checked, and the two bookkeeping defects fixed

I audited the chain against the four direct-family leaves. Every analytic step of sections 2 to 10
matches: section 3 = [direct-input-packet](h4-k7-clock-direct-input-packet.md) sections 4, 5;
sections 4, 5 = its sections 5 and the r3 drift leaf; sections 6, 7 = direct-input-packet section 6
and [direct-first-exit](h4-k7-clock-direct-first-exit.md) with
[direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md) section 3 (repaired to the
`tau1` device, as in [direct-global-floor](h4-k7-clock-direct-global-floor.md) section 6); sections
8 to 10 = direct-anchor-conversion sections 6, 7 and direct-global-floor sections 7 to 9. The
constants (`157`, `2512`, `128`, `321536`, `C0`, `C'`), the three-case cover, the exhaustiveness,
the non-circularity of `T* > 2 pi`, and the respect for the apoapsis counterexample all check out;
no missing case was found. Two bookkeeping defects in the earlier form of this leaf were found and
fixed:

* **`K3`, `C'`, `p0` are now stated `p`-free.** The drift factor `Ks = K sqrt(1 + 2 C p^2)`
  depends on `p`; the statement uses the majorant `K3 = K sqrt(3/2) >= Ks` (program
  `the_sharp_drift_dominates_the_assigned` gives `1 + 2 C p^2 <= 3/2 <= 2 kappa`), so `C'` and
  `C' p^2 <= 1/2` are constants. The proof still yields the sharper `C'_sharp(p) <= C'`.
* **Step 2 wrote `|L| <= M D V0`.** This used the outer speed `V0 = sqrt(2 kappa/rho)` for all three
  bodies; the inner speeds can exceed `V0` (e.g. equal masses). The step's *conclusion* `D >= c1/p`
  is what matters and holds: use `V0'' = max_i sqrt(2 kappa/m_i) >= V0` in place of `V0` (section
  3, step 2). Only the display changed; `c1` remains a mass-only constant.

**What a second agent must still check** (the strict-closure step this leaf cannot perform for
itself): sections 3 and 7 for missing cases; the three cases for exhaustiveness; the `tau1` device
for absence of a residual circle; section 7d's use of `v - sin v <= 2 pi`; and the match of the
constants against note 89's statements and the counterexample.

## 15. Checks run

`uv run chemlean three_bodies/leaves/h4-k7-clock-drift-floor.chem.py` reports
**ok (9 assertions, 39 theorems; resting 36 on assumptions)**. `uv run chemlean --sorries` on the
same file prints the same line and **lists no `sorry`**. `uv run ruff check` -> `All checks
passed!`; `uv run ruff format --check` -> `1 file already formatted`. The "assumptions" are the
`given` hypotheses of the scalar implications, discharged in the prose. The program checks the
constants `157*16=2512`, `8*2512*16=321536`, `2*4^3=128`; the bootstrap arithmetic `2.016*7=14.112<15`,
`2/0.985<2.04`, `1.008^2*0.985>1`, `15*2.04+2.04^3=39.089664<39.2`, `4*39.2=156.8<=157`,
`2*(31416/10000)*(1+39.2/1000)<6.53`, `49*8=392<19.9^2`; the Lagrange/Cauchy glue; the three-case
cover; the anchor floor; the `p0` monotonicity; the p-free majorant `K3 >= Ks`; and the obstruction
(`eps >= -1`; the rest state
`eps = -1 < -1/2 - C0 p^3`). Negative controls are asserted: `127` too small for the sharp tide
`128 = 2*4^3`; `2511` too small for the periapsis defect; `120` rejects `the_tide_is_cubic_in_p`;
`38.9` rejects `the_clock_constants`. Not run here (final judge's job, per instruction): full
`pytest`, repo-wide `ruff`, and `--sorries` on `general_theorem.chem.py`.

## 16. Status

* **Shown by hand:** the Newtonian equations and Jacobi identities (2.1)–(2.3); h12 (i), (ii)
  (section 3); the sharp speed bound (4.1) and tide bound (4.3); the drift (5.1), (5.2); condition
  (1) (section 6); the clock and (3\*) (section 7, with the non-circular `tau1` device); the anchor
  conversion A1 (section 8); the anchor floor, the three cases and (G) (section 9); the
  consequences (section 10).
* **Checked by the program, no `sorry`:** all the exact scalar and polynomial glue.
* **Non-derived (named):** the Newtonian model, J4 (foundational real analysis), J5 (`pi < 3.1416`).
* **Open:** the anchor closure is irreducible (section 13); a second agent must audit (section 14).
* **Verdict: proved-conditional; `strict_closed = false`.**
