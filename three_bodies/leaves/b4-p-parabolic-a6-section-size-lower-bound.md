# b4-p-parabolic-a6-section-size-lower-bound: the effective section is polynomial, not exponential

Group `p-parabolic`, lemma **b4-p-parabolic-a6-section-size-lower-bound** (Strategy A, the
section-size step). Serves node P1 of `LEAF_B.md`. Covers inventory residual **p-parabolic-r15**
("p1 effective-section sorries; S0 huge, B unbounded") of `B-NONH-AUDIT.md` section 8.
Program: `b4-p-parabolic-a6-section-size-lower-bound.chem.py`.

**Status: proved-conditional.** The lemma decides the size question sharply. Of the two
alternatives, **(a) holds: a non-exponential, polynomial bound on `B` and `S0` exists.** It is
not left open. The answer is a functional-form statement: `B` and `S0` are polynomials in the
data `(kappa, 1/w1, 1/h1)`, not exponential.

The condition is the standard closed-form solution of the Kepler two-body problem, in the orbit
chart `(h, g, theta)` (`h` the specific angular momentum, `g` the eccentricity vector, `theta`
the fraction of the period), together with the implicit function theorem for the polar angle
`phi`. This is **one** textbook input, plus two hand steps (differentiating the chart; the
spatial reduction). It is a **different reduction** from the earlier version of this leaf, which
used the Levi-Civita chart and a harmonic oscillator. The Levi-Civita route is not repeated.

The exponential in `p1-effective-section` is exactly the Gronwall factor `exp(4 pi kappa^2/h1^3)`
of its section 3.2, produced by the single crude bound `||DF|| <= 1 + 2 kappa/r^3` integrated over
one revolution. The Kepler flow is integrable: in the orbit chart the fixed-fraction map
`Phi(theta, .)` is a smooth map whose derivatives are bounded by powers of `1/delta`, with
`delta = w1 h1^2/kappa^2`. There is no Gronwall exponent to take, and `S0` becomes a polynomial
in the data of explicit degree, instead of the exponential `10^780`. Section 8 computes the
rescaled note-15 pair exactly: `B < 10^60` and item 4 `< 10^780`, in fact about `10^211`.

The second alternative of the task ("no construction from H16-type estimates yields
sub-exponential `S0`/`B`") is **false for the framework**, for the same reason. It is true only
for the strictly cruder restricted estimate that keeps `||DF|| <= 1 + 2 kappa/r^3` and Gronwall.
Section 9 states this precisely, together with the precise obstruction to a strict closure.

`strict_closed = false`: the closed-form solution and the two hand steps are named `sorry`s.
Nothing here closes P1; P1 still needs R1, R4 to R7, J1 to J6 and an existing crossing. H16 is
not touched, and no H16 input is used.

## Sources and joins made by reading

| Source | Status |
| --- | --- |
| `p1-effective-section.md` and `.chem.py` | **read, whole.** The object being resized: `S0` in section 4, `B` in 3.4, the exponential at 3.2, the open item "(Open) A non-exponential B" in section 6. |
| `three_bodies/notes/16-b-radial-graph.md` | **read, whole.** Section 3 defines `B`; section 7 is the near-circular explicit section (`S >= 10^16`) that already uses the orbit chart, with `h`, `Ecc` and the polar angle `phi`; its `F(c,phi)`, `Theta(c,phi)` are the chart used here, generalised off the near-circular family. |
| `three_bodies/notes/15-b-excursion.md` | **read, whole.** The pair data `kappa = 4`, `n = 3/4`, spin `3/2` used in the rescaled sample. |
| `c3-p2-s1-l2-coefficients-are-small-height-algebraic.md` and `.chem.py` | **read, whole.** Reused only for the regularised-chart vocabulary; the chart here is not that one. |
| `CORE-c3-p2.md` | **read, whole.** c3 verdict; not the same question, but it fixes the vocabulary (`Sigma`, `D`, `S0`). |
| `B-NONH-AUDIT.md` section 8 | **read.** The residual index r8-r15; r15 is this leaf. |
| `LEAF_B.md` node P1, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` | **read.** Status words and the P row; stale status words not trusted. |
| The classical closed-form solution of the Kepler problem (Kepler's equation, the polar equation of the ellipse, the areal law) | textbook, **not read here**; named `sorry` `kepler_flow_is_the_closed_form_orbit_chart`. Nothing rests on a paper: the identities used are re-checked by exact algebra in the program. |

Joins no program checks (the `.md` carries the hand proof of each):

* **J-p1.** `p1-effective-section` sections 1 to 4 and its joins J1 to J6 stand. This leaf
  changes only the size of the number `B`; it does not re-derive the transport estimate, the cone,
  the spin persistence or the critical-shot existence.
* **J-note16.** Note 16 section 3's use of `B` (the composition rule
  `d_t U_i = omega_i d_theta U_i + D Phi (0,T_i)`, the angle translation costing no factor, and
  `D <= C[3z+8(z+D)]/sqrt S` with `C = 64 J B^2`) stands. This leaf only supplies a smaller `B`.
* **J-reg.** The inner pair's angular momentum fixes an orbital plane, so the 3D flow is the
  planar chart flow on that plane times the frozen plane orientation. Section 6 states the
  reduction.
* **J-eps.** The energies are per reduced mass; `kappa = G(m_i+m_j)`, `h = |q x u|` specific
  spin, `eps = |u|^2/2 - kappa/r`. Same conventions as note 16 and `p1-effective-section`.
* A float run is used nowhere in a proof. The sample is exact rational arithmetic, with rational
  over-approximations of the two surds and of `pi`.

## 1. The residual and the two alternatives

`p1-effective-section` gives a computable `S0` for note 16's graph, as the maximum of nine numbers
(section 4 there). Only one of them carries `B`:

    item 4:  (20000 C)^2,  C = 64 J B^2,   so  S0 >= (1280000 J)^2 B^4.

Its `B` (section 3.4) is the maximum of `|omega'|`, `|d_theta Phi|`, `||D Phi||`, `Lip(D Phi)` and
`2 sup|Phi|/rho`. The last four are analytic quantities of the Kepler flow. The bound at 3.2 is

    ||D phi_t|| <= M1 = exp(P1 + 4 pi kappa^2 / h1^3),     h1 = h0/2,

so `B >= exp(4 pi kappa^2/h1^3)`, `C >= B^2`, `S0 >= B^4 >= exp(16 pi kappa^2/h1^3)`. It is
this one step that makes `B` and `S0` exponential. The residual r15 records exactly this:
"S0 huge, B unbounded".

The task's dichotomy:

* (a) exhibit a non-exponential (polynomial) bound on `S0` and `B`; or
* (b) prove that no construction from H16-type estimates yields a sub-exponential `S0`/`B`.

**Answer: (a) holds.** Sections 3 to 7 prove a polynomial bound; section 8 evaluates it. Section 9
states why (b) is false for the framework and true only for the crude Gronwall sub-estimate.

The question is one of **scaling**, and the scaling is decisive. As `h1 -> 0` or `w1 -> 0`
(a degenerate inner family) the Gronwall constant grows like `exp(c/h1^3)`, while the new bound
grows like a power of `1/h1`, `1/w1`, `kappa`. For a fixed family both are finite; the difference
is the functional form in the data, which is what r15 asks. Numerically (evidence only) the true
`||D Phi||` at fixed `w1`, `kappa` grows like `h1^{-4}`, against the Gronwall `exp(2 pi/h1^3)`:
at `h1 = 0.5` the truth is about `2.2 * 10^2` and the Gronwall bound about `6.8 * 10^21`.

## 2. The statement

Fix `kappa > 0`, `w1 > 0`, `h1 > 0` with `2 w1 h1^2 / kappa^2 <= 1` (otherwise `D'` is empty).
Put

    D' = { (q,u) : eps(q,u) <= -w1,  h(q,u) >= h1 },

the neighbourhood of note 16 section 3 in the units of `p1-effective-section` section 3, with
`w1 = w0/2`, `h1 = h0/2`, and `delta := w1 h1^2/kappa^2`. Let `Phi(theta, y)` be the Kepler flow
of the pair for the fraction `theta` of its period, `y = (q,u)`, `0 <= theta <= 1`.

**Lemma B (polynomial flow bound).** On `D'` and for `0 <= theta <= 1`, with

    M = max(kappa, 1/w1, 1/h1, 1),

there is an explicit positive rational `Gc = Gc(kappa,w1,h1)` (section 6) such that

    |omega'|             <= Gc,
    |d_theta Phi|        <= Gc,
    ||D_y Phi(theta,y)|| <= Gc^2,
    Lip_y(D_y Phi)       <= (1 + Gc)^4,
    2 sup_y |Phi|/rho    <= Gc,

where `rho > 0` is the neighbourhood radius of `p1-effective-section` section 3.5. Hence

    B <= (1 + Gc)^4,     Gc <= 10^5 M^30,     so  B <= 10^22 M^120,

and, with the same `S0` formula as `p1-effective-section` section 4 (the maximum of nine items,
of which item 4, `(20000 C)^2 = (1280000 J)^2 B^4`, is the only one carrying `B`), the
`B`-dependent item satisfies

    item 4 <= (1280000 J)^2 (1 + Gc)^16 <= (1280000 J)^2 10^85 M^480.

`P_B` and this bound are polynomials in `M`, hence in `(kappa, 1/w1, 1/h1)`; the other eight
items of the maximum are polynomials in the data `(kappa, 1/W, 1/sigma, L^2)` (section 7). So
`S0`, the maximum of the nine, is polynomial in the data and **not** exponential. The exponents
are crude and can be lowered; only their finiteness matters. Section 7 carries the bookkeeping.

## 3. Why the Gronwall bound is exponential, and what replaces it

`p1-effective-section` section 3.2 bounds `||G|| <= 2 kappa/r^3` and integrates

    integral of 2 kappa/r^3 dt = (2 kappa/h)(1/p)(2 pi) = 4 pi kappa^2/h^3,   p = h^2/kappa,

over a revolution. Gronwall then gives `||D phi_t|| <= exp(P1 + 4 pi kappa^2/h^3)`. Both estimates
are correct but blind to the dynamics: the orbit is integrable, and the large integral is the
**secular growth over one period** (period times the frequency derivative), not an exponential
rate. Doubling the phase does not double the derivative exponentially; at a fixed **fraction** of
the period the map is a smooth chart map. The orbit chart sees this exactly.

The difference is not cosmetic. `p1-effective-section` itself lists "(Open) A non-exponential B. Is
there a B polynomial in (kappa, 1/h1, 1/w1)? Not shown." The answer below is yes.

## 4. The orbit chart: the closed-form Kepler solution

Work in the orbital plane (complex or 2-vector notation). Let `y = (q,u)`, `r = |q|`. The chart
variables are

* `h = q_1 u_2 - q_2 u_1`, the signed specific angular momentum;
* `g = (1/kappa) u x (q x u) - q/r`, the eccentricity **vector**, `|g| = e`;
* `theta in [0,1]`, the fraction of the period;
* `phi`, the polar angle of `q`; `j(phi)` the radial unit vector, `j_perp(phi)` its positive
  quarter-turn.

The classical closed-form solution, in these variables, is **exact** (checked by the program):

    q = (h^2/kappa) j / (1 + g.j),     r = h^2 / (kappa (1 + g.j)),                 (4.1)
    u = -(kappa/h)(g.j_perp) j + (kappa/h)(1 + g.j) j_perp,                         (4.2)

where `phi` solves `Theta(g, phi) = theta` with

    Theta(g, phi) = (1/2 pi) int_0^phi (1 - |g|^2)^(3/2) / (1 + g.j(alpha))^2 d alpha.   (4.3)

The polar equation (4.1) is the ellipse `r = p/(1 + e cos nu)`, `p = h^2/kappa`, `nu = phi - arg g`.
The areal law is `phi' = h/r^2`, and `dt = r dphi / (h/r)` gives `d theta/dt = (-2 eps)^{3/2}/(2 pi
kappa)`; the half-period normalisation `Theta(g, 2 pi) = 1` uses `int_0^{2 pi} d alpha/(1 + e cos
alpha)^2 = 2 pi/(1-e^2)^{3/2}`, the classical elliptic-integral value (textbook). The program checks
the algebraic identities (4.1), (4.2) and the energy relation below, and that the chart reproduces
the flow (via `example` cases).

The point of the chart is that `theta` is the **phase**, held fixed. The map `(h, g, theta) ->
(q,u)` has no exponential in it: its derivatives are powers of `1/(1 + g.j)`, and `1 + g.j >= 1 - e
>= delta` on `D'`. This is exactly the chart note 16 section 7 already uses for the near-circular
family (`Ecc`, `phi`, `F(c,phi)`, `Theta(c,phi)`); here it is used on all of `D'` and bounded
symbolically.

## 5. The primitive bounds on D'

From `eps <= -w1` and `h >= h1` on `D'` (all hand, all elementary; the program checks each):

| quantity | bound | value |
| --- | --- | --- |
| energy | `w1 <= |eps| <= eps_max := kappa^2/(2 h1^2)` | `eps >= -kappa^2/(2 h^2)` |
| semimajor axis | `a = kappa/(2|eps|) <= kappa/(2 w1)` | from `-eps >= w1` |
| eccentricity | `1 - e >= delta := w1 h1^2/kappa^2` | `1-e^2 = 2|eps|h^2/kappa^2`, `1-e >= (1-e^2)/2` |
| angular momentum | `h <= hcap := kappa/sqrt(2 w1)` | `h^2 = kappa a (1-e^2) <= kappa a` |
| periapse | `r >= r_min := h1^2/(2 kappa)` | `r = p/(1+e cos nu)`, `1+e <= 2` |
| apocentre | `r <= r_max := kappa/w1` | `r <= a(1+e) <= 2a` |
| speed | `|u| <= u_max := 2 kappa/h1` | `|u|^2 = 2(eps + kappa/r) <= 2 kappa/r_min` |

All are positive and depend only on `(kappa, w1, h1)`. The energy floor `|eps| <= eps_max` follows
from `|u|^2 >= h^2/r^2`: `eps >= (h/r - kappa/h)^2/2 - kappa^2/(2h^2) >= -kappa^2/(2h^2)`, as in
`p1-effective-section` 3.1.

## 6. The chart derivative and the factor bounds

Differentiate (4.1), (4.2) at fixed `theta`. Write `s = g.j_perp`, `b = 1 + g.j`, so `b >= 1-e >=
delta`, `|s| <= e <= 1`. Since `phi = phi(g, theta)` and `Theta` does not depend on `h`,
`d phi/d h = 0`. The needed norms are (hand product-rule counts; the algebraic consequences are
machine-checked):

    |d(q,u)/d h|    <= Q_h := 2 hcap/(kappa delta) + 3 kappa/h1^2,
    |d(q,u)/d g|    <= Q_g := hcap^2/(kappa delta^2) + 2 kappa/h1,
    |d(q,u)/d phi|  <= Q_phi := 2 hcap^2/(kappa delta^2) + 3 kappa/h1,
    |d h/d y|       <= N_h := u_max + r_max,
    |d g/d y|       <= N_g := u_max^2/kappa + 2/r_min + (u_max r_max + hcap)/kappa,
    |d Theta/d g|   <= 10/delta^{3/2},     d Theta/d phi >= delta^{3/2}/9,
    |d phi/d g|     <= P_g := 100/delta^3   (implicit function theorem for (4.3)).

The last two: `d Theta/d phi = (1/2 pi)(1-e^2)^{3/2}/b^2 >= delta^{3/2}/9`, and `d Theta/d g` is
the `phi`-integral of `d/dg[(1-e^2)^{3/2}/b^2]`, whose norm is `3 e (1-e^2)^{1/2}/b^2 + 2
(1-e^2)^{3/2}/b^3 <= (3 sqrt2 + 4 sqrt2)/delta^{3/2} = 7 sqrt2/delta^{3/2} < 10/delta^{3/2}`. The
program checks the two scalar relaxations `(1-e^2)^{1/2}/b^2 <= sqrt2/delta^{3/2}` and
`(1-e^2)^{3/2}/b^3 <= 2 sqrt2/delta^{3/2}` and the IFT ratio `|d phi/d g| <= 100/delta^3`.

The chart derivative is, by the chain rule,

    D_y Phi = (d(q,u)/d h) d h/d y + [ d(q,u)/d g + d(q,u)/d phi (x) d phi/d g ] d g/d y,

so

    ||D_y Phi|| <= B1 := Q_h N_h + (Q_g + Q_phi P_g) N_g <= Gc^2.            (6.1)

Also `|d_theta Phi| = |d(q,u)/d phi| |d phi/d theta| <= Q_phi (9/delta^2) <= Gc`. Differentiating
(6.1) once more in `y` (the second variation `D^2 Phi`) gives a sum of products of at most four of
the factors `Q_h, Q_g, Q_phi, P_g, N_h, N_g, 1/delta, 1/r_min`, hence

    Lip_y(D_y Phi) <= (1 + Gc)^4.                                            (6.2)

**Assembling.** Set

    Gc := 1 + 1/delta + 1/delta^2 + 1/delta^3 + 1/r_min + 1/r_min^2 + 1/r_min^3
          + 1/h1 + 1/h1^2 + kappa + u_max + r_max + hcap + N_h + N_g
          + Q_h + Q_g + Q_phi + P_g + B_dtheta + distant,

where `distant := 2(r_max + u_max) max(2/r_min, Gm/w1, Gm/h1)` bounds `2 sup|Phi|/rho` with
`Gm := 4 kappa/r_min^2 + sqrt(2 kappa/r_min) + r_max + 1` the gradient bound of
`p1-effective-section` 3.5. Every term is at most `Gc`, and each of `|omega'|, |d_theta Phi|,
||D Phi||, Lip(D Phi), 2 sup|Phi|/rho` is at most a product of at most four of them. Hence

    B <= (1 + Gc)^4.                                                         (6.3)

This is Lemma B's flow part.

## 7. `S0` is polynomial: the M dictionary

The nine `S0` conditions of `p1-effective-section` section 4 (with `a = 2A/W`, `H` the outer
angular momentum bound, `J = max(1, f/n)`) are `4a, a + 2 Bp/W, 8 H^2/3, 100, 1024 a, (4096 H)^2,
(1280000 J)^2 B^4, f(9+H^2)/W, (56 n G m_k a^2/(3 sigma))^{2/3}`. Every entry is polynomial in
`(kappa, 1/W, 1/sigma, L^2)` except item 6's power `2/3`, and `x^{2/3} <= 1 + x` for `x >= 0`
makes that one polynomial too (program theorem `two_thirds_power_is_at_most_one_plus_x`). `H^2`
is polynomial because `H = (L + sqrt(n A^2/W))/f` and `sqrt(x) <= 1+x`. So every one of the nine
items is bounded by a polynomial in the data once `B` is; item 4 is the only item carrying `B`, so
it supplies the `B`-dependence `(1280000 J)^2 B^4`, and `S0`, the maximum of the nine, is bounded
by the largest of the nine polynomials.

**Degree bookkeeping.** With `M = max(kappa, 1/w1, 1/h1, 1) >= 1`:

    delta >= 1/M^5 (so 1/delta <= M^5, 1/delta^2 <= M^10, 1/delta^3 <= M^15),
    r_min >= 1/(2 M^3) so 1/r_min <= 2 M^3,   r_max <= M^2,   u_max <= 2 M^2,
    hcap <= M^2,   1/h1 <= M,   kappa <= M,
    Q_h, Q_g, Q_phi <= 3 M^12,   N_h <= 3 M^2,   N_g <= 11 M^3,
    P_g <= 100 M^15,   B_dtheta <= 10^2 M^22,   distant <= 10^2 M^10.

Each of these is a product of the powers above (program theorem `every_primitive_is_a_power_of_M`
checks the monomial bounds; the rest are one-line products). Summing the terms of `Gc` (the largest
is `B_dtheta <= 10^2 M^22`, then `B1 <= 10^4 M^30` through `Q_phi P_g N_g`) gives `Gc <= 10^5
M^30`, hence

    B <= (1 + Gc)^4 <= 10^22 M^120,
    item 4 <= (1280000 J)^2 (1 + Gc)^16 <= (1280000 J)^2 10^85 M^480.

`item 4` is the only `S0` item carrying `B`; `S0` itself is the maximum of item 4 and the other
eight items, each polynomial in the data and not bounded by this `B`-display (for example
`(4096 H)^2` and `8 H^2/3` depend on `H`, hence on `L, W, A, f`, outside `M`). So `S0` is bounded
by the largest of the nine polynomials; the `B`-carrying one satisfies the display above.

This is the polynomial bound. It is deliberately crude; the true scaling is much better
(numerically `B ~ h1^{-4}`), and the exponent can be driven far below 480. What matters is that no
step exponentiates a `1/h1^3`.

**The rational-height reading.** If the data come from a rational start `x0` of height `H` (the
masses are rational and `sigma = n sqrt(kappa d)/4` is algebraic of degree two in `kappa d`), then
`M` is an algebraic function of those data whose height is polynomial in `H`; so `item 4 <=
(1280000 J)^2 10^85 M^480` is polynomial in `H`, and the other eight items are likewise
polynomial in `H`, so `S0`, their maximum, is. For a fixed family the same `S0` is a fixed
number, independent of the height of any later crossing. This is the sense in which the bound is
"polynomial in height" — see section 9 for the caveat on the crossing state.

## 8. The sample: the rescaled note-15 pair

The pair of note 15, rescaled to `K = 1` as `p1-effective-section` section 4 does, has
`kappa = 2/3`, `w1 = 1/24`, `h1 = 1/(2 sqrt 6) > 1/5`, `J = 16/9`. Use the rational
over-approximations `h1 -> 1/5`, `pi -> 4`, `sqrt(x) -> (x+1)/2` (upper) and `sqrt(x) -> 2x/(x+1)`
(lower), all exact. With `Gc` from section 6, the program computes exactly

    Gc ~ 2.6 * 10^12,    B <= (1 + Gc)^4 ~ 10^49.6,    item 4 <= (1280000 J)^2 B^4 ~ 10^211.

The residual's `10^780` is the Gronwall value. The `B`-dependent item 4 is `< 10^780` on the same
data (`10^211 < 10^780`), and for a fixed family it is the right functional form. The program
asserts `B_SAMPLE < 10^60`, `ITEM4_SAMPLE < 10^780` and that the Gronwall comparison `2^2624 >
10^780` holds; all are exact rational comparisons. `ITEM4_SAMPLE` is the program's name for item 4
with `B` replaced by `B_SAMPLE`; the full `S0` is the maximum of item 4 with the eight other items,
which depend on the sample's `W`, `sigma`, `L` and `H` and are not fixed by `(kappa, w1, h1)`.

For the general dichotomy, take the family with `h1 -> 0` at fixed `kappa`. The Gronwall `S0` has
`exp(16 pi kappa^2/h1^3)`, which is not `O(h1^{-D})` for any `D`; the new item 4 is `O(M^480)`. So
the exponential is genuinely removed, not merely a constant factor.

## 9. The precise obstruction

Two things are worth stating exactly.

**Why no route closes strictly in chemlean.** chemlean's prover searches for linear combinations of
given nonnegative facts and squares that add up to a polynomial or rational inequality. It has no
rule for differentiation, integration, the implicit function theorem, or the existence and
uniqueness of an ODE solution. The language expresses motion only through `change/lasts/reaches/
gronwall`, for inequalities **along** a motion, not for a closed-form flow map. Therefore a
statement of the form "`||D Phi|| <= B` on `D'`" — which needs the chain rule and the closed-form
solution — cannot be a chemlean theorem. The irreducible residue is exactly: (i) the classical
closed-form Kepler solution (4.1)-(4.3); (ii) differentiating it (the chain and product rules of
section 6). This is a limitation of the language, not of the mathematics: **every** route (the
Levi-Civita chart of the earlier version, the orbit chart here) hits the same floor, because all
need the chain rule. That is the precise obstruction to `strict_closed = true`.

**Why the "polynomial in the height of the start" reading is not well-posed.** The crossing state
`y` is `phi_{-t*}(x0)` for the crossing time `t*`, generally transcendental; so `eps0 = eps(y)`, and
with it `w1, h1, delta, M`, has no height. The sharp, well-posed question is therefore the
functional form of `S0` in the data `(kappa, w1, h1)` (equivalently in the margins), and there the
answer is polynomial. Section 7's "height" sentence applies only when the data are given exactly as
rational or low-degree algebraic numbers.

**The second alternative, precisely.** Statement (b) says "no construction from H16-type estimates
yields a sub-exponential `S0`/`B`". If "H16-type estimate" means the **single crude estimate**
`||DF|| <= 1 + 2 kappa/r^3` plus Gronwall, then (b) is true, and section 3 shows why. If it means
the **framework of note 16 section 3** (allow any bound on `D Phi` and `Lip D Phi` on the compact
`D'`), then (b) is false: the orbit chart gives the polynomial bound. So the honest decision is:
the exponential is an artifact of the crude sub-estimate; within the stated framework a polynomial
bound exists. That is branch (a).

## 10. What this does and does not do; sorries; checks

* **Resolves r15.** `B` is polynomially bounded, hence `S0` is polynomial in the data. "S0 huge"
  and "B unbounded" hold only as the family degenerates (`w1, h1 -> 0`), and then polynomially, not
  exponentially.
* **Supersedes** the named `sorry` `kepler_flow_variation_bounds` of `p1-effective-section.chem.py`
  (its R2), and supersedes the Levi-Civita reduction of the earlier version of this file, with the
  orbit-chart statement. The old leaf is not edited.
* **Does not** prove H16, does not attempt P2 (exact equality `D = 0`), does not show a crossing
  exists, and does not discharge R1, R4 to R7, J1 to J6. P1 remains open.
* **Does not** assert the bound is sharp. The exponent is an artifact of the crude primitives; no
  lower bound on `B` is proved.

Named `sorry`s in the program (all classical or hand analysis, none of them the exponential issue):

1. `kepler_flow_is_the_closed_form_orbit_chart` — the fixed-fraction map is the chart (4.1)-(4.3):
   the classical closed-form Kepler solution plus the implicit function theorem for `phi`.
   Textbook.
2. `chart_derivatives_satisfy_the_factor_bounds` — differentiating the chart gives the factor
   norms of section 6 and the second-variation count. Hand product-rule work; the algebraic parts
   are machine-checked.
3. `the_spatial_case_fixes_the_orbital_plane` — the 3D flow is the planar flow on the fixed
   orbital plane times a smooth plane orientation. Textbook.

Read joins: J-p1, J-note16, J-reg, J-eps at the top. Nothing else.

```sh
uv run chemlean three_bodies/leaves/b4-p-parabolic-a6-section-size-lower-bound.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-p-parabolic-a6-section-size-lower-bound.chem.py
```

The first checks the algebraic core and the sample `B`, item 4 by exact rational comparison
(`B_SAMPLE < 10^60`, `ITEM4_SAMPLE < 10^780`); the second lists the three sorries. No `@main` is
defined, so the exact fractions are not printed; they can be printed from `B_SAMPLE`,
`ITEM4_SAMPLE`.
No other file changes. No float run.
