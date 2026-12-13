# h4-k7-clock-osculating-input-packet

Serves the k7-clock core: this is the complete, non-circular **input packet** for an
independent osculating-element proof of the periapsis hit, which avoids the Duhamel
and integrated-twice calculus of note 89 sections 2 to 4 altogether. Its two clocks
are the lifted eccentricity-vector angle (small spin, eccentricity bounded from zero)
and a forced Binet/angular-clock system (spin bounded below). Both need the same
interface, and this leaf fixes it, sorry-free.

**Status: proved.** Every step below is shown. Nothing is imported from a note, a
paper or a sibling leaf; the only non-derived ingredients are the foundational
real-analysis facts listed in section 11, all applied to functions shown to be `C^2`.
The scalar algebra is checked by
[h4-k7-clock-osculating-input-packet.chem.py](h4-k7-clock-osculating-input-packet.chem.py);
`--sorries` lists nothing. **No join is made by reading a source.** The packet is
derived from Newton's law and the hypotheses of `h12` alone.

## 0. What this leaf supplies

The packet, at every time `t` of a safe prefix `[0,T]`, in the units named as we go:

1. **`h12` (i), (ii)** without part (b'): pair `12` is the unique closest pair;
   `r = d12 <= C1`; the other two gaps are `>= c1/p - C1`; `|s| <= C`,
   `|h| = sqrt(K)/p + O(1)`, `R >= c1/p - 2 C1`, `|Psi| <= C p^2`,
   `rho B >= -C p^2`, `eps <= -1/2 + C p^2`, hence `I = sqrt(a) = 1 + O(p^2)`
   from above only.
2. **osculating-axis rescaling:** `rho0 = 1` (the inverse axis in axis units);
   `1/2 <= a <= 2`.
3. **rescaled radii and speed:** `R' >= c1/(4p)`, `|w'| <= (3/2) V0`.
4. **hypothesis (1) of note 89 in the `-7|w'|` form** at `D = R'/2`.
5. **smallness:** `lambda <= 1024 gamma p^3 / c1^3 <= 1/1000`.
6. **the exact `p0`** (section 7) and **every velocity, spin, eccentricity and time
   conversion** the osculating equations need (section 8).

Here `c1, C1, C, K, V0, kappa` depend only on the masses (and, for `C`, on `eta`),
never on `p`, `T`, `t` or the orbit. `rho` is the note 95 mass ratio; the note 89
symbol `rho = 2/r - |u|^2` is written `ra` below where both occur.

## 1. Setting, notation, units

Masses `m1, m2, m3 > 0`. Put

    M = m1 + m2,   alpha = m1/M,   beta = m2/M,   gamma = m3/M > 0,   c = max(alpha,beta),
    K = 1 + gamma,   nu = alpha beta.

Units of note 95 / `h12`: **length unit the pair floor `d`**, and inner Kepler
parameter `G M = 1`; so `eps = |u|^2/2 - 1/r` and the floor of the safe prefix is
`r >= 1`. Jacobi coordinates

    q = x2 - x1,   u = q',   r = |q|,
    Y = x3 - (m1 x1 + m2 x2)/M,   V = Y',   R = |Y|.

The **note 95 mass ratio** and the binding are

    rho = gamma/(K nu) = mu_out/mu_in > 0,   mu_in = m1 m2/M,   mu_out = m3 M/(M + m3),
    K = 1 + gamma,   B = |V|^2/2 - K/R,   L = s + rho h,   s = q x u,   h = Y x V,
    p = rho sqrt(K)/|L|.

`E` is the relative energy divided by `G m1 m2/d` (with `G M = 1`, `d = 1`, that is
`mu_in`). **Axis units** (note 89): lengths divided by `a`, times multiplied by
`a^{3/2}`, where `a` is the current osculating inner semimajor axis. A quantity in
axis units is written with a prime (`r', R', w'`) or the suffix `ax`.

**Hypotheses (`h12`).** At `t = 0`: pair `12` closest, all three gaps `>= 1`,
`0 < p < p0`, `|E + 1/2| <= eta p^2`, `-rho B >= b0 p^2`. A **safe prefix** `[0,T]`:
all three gaps `>= 1` at every `t in [0,T]`. Only `E <= -1/4` (from `eta p0^2 <= 1/4`)
and `|E + 1/2| <= eta p^2` are used below.

## 2. The Jacobi decomposition, from Newton

With `G = 1/M` (so `G M = 1`), Newton's law in Jacobi coordinates is

    q'' = -q/r^3 + T,            T = gamma (F(x1) - F(x2)),
    Y'' = -(1 + gamma)(alpha F(x1) + beta F(x2)),
    x3 - xi = Y - xi,            F(z) = (Y - z)/|Y - z|^3,   |xi| <= c r.

This is section 2 of [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md),
re-derived there from Newton and not used as a premise here.

**Energy.** The relative kinetic energy is `(mu_in/2)|u|^2 + (mu_out/2)|V|^2`, because
`x1 = beta q`, `x2 = -alpha q`, `x3 = Y + ` pair-centre (so the two Jacobi blocks are
orthogonal). The potential is

    U = -G m1 m2/r - G m1 m3/|Y + beta q| - G m2 m3/|Y - alpha q|.

Dividing everything by `mu_in` and using `G M = 1`:

    U/mu_in = -1/r - (gamma/beta)/|Y+beta q| - (gamma/alpha)/|Y-alpha q|
            = -1/r - rho K/R - rho K (alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R),

because `rho K alpha = (gamma/(K nu)) K alpha = gamma/beta` and `rho K beta = gamma/alpha`.
Adding the kinetic part `|u|^2/2 + rho |V|^2/2` and regrouping the outer Kepler energy
`rho B = rho|V|^2/2 - rho K/R` gives the exact identity

    E = eps + rho B - Psi,        eps = |u|^2/2 - 1/r,
    Psi = rho K (alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R).                (2.1)

**Angular momentum.** The total angular momentum about the centre of mass is
`mu_in (q x u) + mu_out (Y x V)` (the two Jacobi blocks are orthogonal; the centre of
mass term cancels). Dividing by `mu_in`,

    L = s + rho h,      s = q x u,   h = Y x V,   rho = mu_out/mu_in.           (2.2)

Both `E` and `L` are conserved (relative energy and total angular momentum). Equations
(2.1), (2.2) and `p = rho sqrt(K)/|L|` are the definitions the packet uses. **`p` is a
definition here, not a read fact.** The symbol clash with note 89's periapsis `a(1-e)`
is kept apart: note 89's `lambda = 2 gamma/D^3` is written `lam` below, while `h12`'s
`lambda` (= `rho K = gamma/nu`) never appears.

## 3. `h12` (i), (ii), re-derived

Fix the masses and `eta`. Write `kappa = 1 + gamma/beta + gamma/alpha` (the sum of the
three potential coefficients `mu_ij = 1, gamma/beta, gamma/alpha`).

**Step 1 (speeds).** `U/mu_in >= -kappa` because every gap is `>= 1`. From `E <= -1/4`,
`|u|^2/2 + rho|V|^2/2 = E - U/mu_in <= -1/4 + kappa`. Hence `|u| <= sqrt(2kappa)` and
`|V| <= sqrt(2kappa/rho) =: V0`. **Kappa, V0 depend only on the masses.**

**Step 2 (diameter `>= c1/p`).** `r <= D` and `R <= D` where `D = max gap` (the pair
centre lies on the segment `[x1,x2]`, so `R <= max(d13,d23) <= D`). By (2.2),
`|L| <= |s| + rho|h| <= D sqrt(2kappa) + rho D V0 = D sqrt(2kappa)(1 + sqrt(rho))`.
With `|L| = rho sqrt(K)/p` this is `D >= c1/p`, where

    c1 = rho sqrt(K)/(sqrt(2kappa)(1 + sqrt(rho))) > 0,                         (3.1)

a mass-only constant. This holds at **every** time, since `L` is conserved; no separate
initial diameter is needed.

**Step 3 (some gap `<= C1`).** `E <= -1/4` and kinetic energy `>= 0` give
`1/r + (gamma/beta)/d13 + (gamma/alpha)/d23 >= 1/4`, so some term is `>= 1/12`, giving
that gap `<= 12 max(1, gamma/beta, gamma/alpha) =: C1`, a mass-only constant.

**Step 4 (other gaps large).** Let `d1 <= d2 <= d3 = D` be the gaps. `d1 <= C1` by
Step 3 and `d3 = D >= c1/p` by Step 2. The three bodies make a triangle, so
`d3 <= d1 + d2` (triangle inequality), giving `d2 >= c1/p - C1`. Take
`p <= c1/(4 C1)`; then `d2 >= c1/p - C1 > 3 C1 >= C1`. Hence **at each fixed time**
exactly one gap is `<= C1`, the smallest, and the other two are `>= c1/p - C1`.

**Step 5 (the identity cannot change).** The gaps are continuous on `[0,T]` (the three
bodies never coincide on the prefix, and the motion is `C^2`). By Step 4,
`g(t) = d12(t)` takes values only in `[0,C1] union [c1/p - C1, inf)`, and
`c1/p - C1 > 3C1`. Since `g(0) <= C1`, if `g(t1) >= c1/p - C1` for some `t1`, the
intermediate value theorem gives `t in [0,t1]` with `g(t)` in the open interval
`(C1, c1/p - C1)`, contradicting Step 4. Hence `g(t) <= C1` on all of `[0,T]`:
**pair 12 is the closest pair at every time, and a swap or a Hill escape is excluded**
(it would force `d12` or `d13` across the forbidden band `(C1, c1/p - C1)`, which no
continuous gap can cross). This is `h12` (i).

**Step 6 (`h12` (ii)).** On `[0,T]`:

* `r = d12 <= C1`.
* `|s| = |q x u| <= r|u| <= C1 sqrt(2kappa) =: C_s`.
* From `L = s + rho h`, `rho|h|` lies between `|L| - |s|` and `|L| + |s|`, so
  `rho|h| = rho sqrt(K)/p + O(1)` and **`|h| = sqrt(K)/p + O(1)`**.
* `R >= d13 - r >= (c1/p - C1) - C1 = c1/p - 2 C1`.
* **Tide.** For `z` on the pair segment, `z = sigma q`, `|sigma| <= c`, so
  `|z| <= c r <= c C1`; with `R >= 2 c C1` (small `p`) the two distances
  `|Y + beta q|, |Y - alpha q|` lie in `[R - c C1, R + c C1]`, and
  `|1/x - 1/R| <= 2 c C1/R^2`. Hence `|Psi| <= rho K (alpha+beta) 2 c C1/R^2
  = 2 rho K c C1/R^2 <= C p^2`. (Same form as `h12` (ii); the true size is `p^3`, but
  `p^2` is what is needed.)
* **Outer energy from below.** `|V|^2 >= |h|^2/R^2` because `|h| = |Y x V| <= R|V|`.
  So `B = |V|^2/2 - K/R >= |h|^2/(2R^2) - K/R >= -K^2/(2|h|^2)` (complete the square),
  whence `rho B >= -rho K^2/(2|h|^2) >= -C p^2`.
* **Inner energy from above.** `eps = E - rho B + Psi <= (-1/2 + eta p^2) + C p^2
  + C p^2 = -1/2 + C p^2`. With `x = C p^2 <= 1/4` and `eps < 0`, `a = -1/(2 eps)
  <= 1 + 4x`, so `I = sqrt(a) <= 1 + C p^2` from above.

This is `h12` (ii) with the lower half of `I` left to part (b'), which this packet
**does not use and does not prove**. `C` depends on the masses and `eta`.

## 4. The osculating-axis rescaling and `rho0 = 1`

At a fixed time `t`, let `a = -1/(2 eps)` be the osculating inner semimajor axis and
`ra = 2/r - |u|^2` the note 89 inverse axis. Since `eps = -1/(2a)`,

    ra = 2/r - |u|^2 = -2 eps = 1/a.                                            (4.1)

Rescale to **axis units** (lengths `÷ a`, so `ra' = ra, r' = r/a`):

    rho0 := 2/r' - |u'|^2 = 1.                                                  (4.2)

Indeed `r' = r/a`, `|u'|^2 = a |u|^2`, so `|u'|^2 r' = |u|^2 r`, and

    2/r' - |u'|^2 = (1/r')(2 - |u'|^2 r') = (a/r)(2 - |u|^2 r).

Now `2 - |u|^2 r = 2 - (2 - ra r) = ra r`, since `ra = 2/r - |u|^2`. Hence
`2/r' - |u'|^2 = (a/r)(ra r) = a ra = 1` by (4.1). This is (4.2).

**Axes.** With `|u|^2 >= 0`, (4.1) gives `ra = 2/r - |u|^2 <= 2/r <= 2` (the floor
`r >= 1`), so `a = 1/ra >= 1/2`. And `eps <= -1/2 + C p^2`: with `C p^2 <= 1/4`,
`eps <= -1/4 < 0`, so `ra = -2 eps >= 1/2`, i.e. `a <= 2`. Therefore

    1/2 <= a <= 2   on the whole prefix.                                        (4.3)

## 5. Rescaled radii, speed

With `R' = R/a` and `w' = w sqrt(a)`, where `w = Y·V/R` is the radial speed `dR/dt`
in note 95 units:

* `R' = R/a >= (c1/p - 2 C1)/2 = c1/(2p) - C1 >= c1/(4p)` once `p <= c1/(4 C1)`.
* `|w| <= |V| <= V0`, `a <= 2`, and `sqrt 2 < 3/2`, so `|w'| <= (3/2) V0`.

So on the whole prefix

    R' >= c1/(4p),      |w'| <= (3/2) V0.                                       (5.1)

## 6. Hypothesis (1) of note 89 in the `-7|w'|` form

Note 89's condition (1) reads `R0 + 7 min(0,w0) - 2.04 c > D + 49(1+gamma)/(2 D^2)`,
`lam = 2 gamma/D^3 <= 1/1000`. The **`-7|w'|` form** is

    R' - 7 |w'| - 2.04 c > D + 49 (1 + gamma)/(2 D^2),      D = R'/2.           (6.1)

It implies note 89's `min` form, and also its reverse-time form (`min(0,-w') >= -|w'|`),
so it covers both time directions with one hypothesis. Take

    X0 = 21 V0 + 5 + 196 (1 + gamma),                                           (6.2)

a mass-only constant, `X0 >= 201 > 1`. Assume `p <= c1/(4 X0)`, so by (5.1)
`R' >= X0 >= 1`. Then, with `D = R'/2`:

    R' - 7|w'| - 2.04 c - D - 49(1+gamma)/(2 D^2)
      = R'/2 - 7|w'| - 2.04 c - 98(1+gamma)/R'^2
      >= (21 V0/2 + 5/2 + 98(1+gamma)) - 21 V0/2 - 2.04 - 98(1+gamma)
      = 5/2 - 2.04 = 23/50 > 0.

The three middle inequalities are: `R'/2 >= 21V0/2 + 5/2 + 98(1+gamma)` from `R' >= X0`;
`7|w'| <= 21 V0/2` from `|w'| <= (3/2)V0`; `2.04 c <= 2.04` from `c <= 1`; and
`98(1+gamma)/R'^2 <= 98(1+gamma)` from `R' >= 1`, `gamma >= 0`. Hence (6.1) holds with
the explicit margin `23/50`.

## 7. `lambda <= 1024 gamma p^3 / c1^3 <= 1/1000`, and the exact `p0`

With `D = R'/2` and `R = a R'`, note 89's `lam = 2 gamma/D^3 = 16 gamma/R'^3`
(the factor `a^3` cancels). By (5.1), `R' >= c1/(4p)`, i.e. `1/R' <= 4p/c1`. Hence

    lam = 16 gamma/R'^3 <= 16 gamma (4p/c1)^3 = 1024 gamma p^3/c1^3.             (7.1)

This bound uses no bound on `a`. Then `lam <= 1/1000` exactly when

    gamma (p/c1)^3 <= 1/1024000,      i.e.  p <= c1 (1/(1024000 gamma))^{1/3}.   (7.2)

**The exact `p0`.** Take `p0` to be the least of:

1. `h12`'s own `p0` (it already contains `c1/p0 > 4 C1` and `eta p0^2 <= 1/4`);
2. `sqrt(1/(4C))`, so that `C p0^2 <= 1/4` (this is `h12`'s condition; listed for
   clarity);
3. `c1/(4 C1)`, for `R' >= c1/(4p)` (section 5);
4. `c1/(4 X0)`, `X0 = 21 V0 + 5 + 196(1+gamma)`, for (6.1) (section 6);
5. `c1 (1/(1024000 gamma))^{1/3}`, for `lam <= 1/1000` (7.2).

Each item depends only on the masses and `eta` (`C` also on `eta`); none depends on
`t`, `T`, `p` or the orbit. Items 3, 4 are linear in `p`; item 2 is `p^2 <= 1/(4C)`;
item 5 is `p^3 <= c1^3/(1024000 gamma)`. These are rational inequalities in the
given mass-only numbers `c1, C1, C, V0, kappa, gamma` — exactly the "rational
inequalities" of the task.

## 8. Conversions for the osculating equations

All the following hold at every `t` of the prefix; `a = a(t)` is the current
osculating axis. Sources: the algebra of sections 2, 4, 5 and the identity of section 9.

| Physical / note 95 | axis units (note 89) | relation |
| --- | --- | --- |
| length `r, R` | `r', R'` | `r = a r'`, `R = a R'` |
| time `t` | `t_ax` | `t = a^{3/2} t_ax` (since `G M = 1` both sides) |
| relative velocity `u` | `u'` | `|u'|^2 = a |u|^2` |
| outer velocity `V` | `V'` | `|V'|^2 = a |V|^2` |
| radial speed `w = Y·V/R` | `w'` | `w' = w sqrt(a)` |
| spin `s = q x u` | `s'` | `|s'|^2 = |s|^2/a`, and `e = e0 = sqrt(1 - |s'|^2)` |
| mass ratio `gamma, c` | same | mass ratios do not rescale |
| note 89 `lam = 2 gamma/D^3` | `D = R'/2` | `lam = 16 gamma a^3/R^3 = 16 gamma/R'^3` |
| note 95 `lambda = gamma/nu` | same | not used here |
| parameter `p` | same | `h12`'s parameter; **not** rescaled |

**Eccentricity.** The osculating eccentricity vector `A = u x s - q/r` has (in note 95
units, `mu = 1`)

    |A|^2 = 1 + 2 eps |s|^2 = 1 - 2 w |s|^2,      w = -eps = 1/(2a),            (8.1)

the Lagrange/Laplace identity, checked in coordinates in the program. With
`|s|^2 = a |s'|^2` and `2 a w = 1` this is `e^2 = |A|^2 = 1 - |s'|^2 = e0^2`, and
`e, e0 >= 0` give `e = e0`. `e` is dimensionless, so it is the same number in both
unit systems. This is the entry the two clocks read: the lift `theta` of the
eccentricity-vector angle is well defined once `e = e0` is bounded from zero (small
spin), and the forced Binet system uses `w'`, `R'`.

## 9. The identity `|A|^2 = 1 + 2 eps |s|^2` (3 coordinates)

With `mu = 1`, `r^2 = q·q`, `s = q x u`, `A = u x s - q/r`, the polynomial identity

    r^2 |A|^2 = r^2 + r^2 |u|^2 |s|^2 - 2 r |s|^2                                 (9.1)

holds identically; dividing by `r^2` gives (8.1). The program checks (9.1) as a
polynomial identity in the six coordinates `qx,qy,qz,ux,uy,uz` and `rr = r`.

## 10. Relation to the apoapsis counterexample

[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) refutes
the unconditional bound `e <= C p^2` at every time of a short safe prefix: a sequence
of starts with `h12`'s data, `R = kappa theta^2/p_n^2`, `theta -> 1`, has a safe
prefix `[0,4]` with `e(0) = 1/2` exactly. This packet makes **no eccentricity upper
bound**; it keeps only `1/2 <= a <= 2`, which the counterexample satisfies
(`a = 1` there). It therefore respects the counterexample, and the downstream hit
proof that reads this packet must keep the window clause of
[r3-k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md) for `h14`/`h311`;
this packet supplies the `e = e0` conversion only.

## 11. Sources, joins, and what is not derived

**Sources.** None is a premise of the derivation. Read for orientation only:
[`h12`](h12-nearest-pair-trapped.md) (its statement (i),(ii),(b') and its J1 to J4),
[r2-g6a-hypothesis-check](r2-g6a-hypothesis-check.md) (the same packet with read joins),
[r2-g6a-units-dictionary](r2-g6a-units-dictionary.md),
[r3-k7-clock-anchor-hit-test](r3-k7-clock-anchor-hit-test.md),
[h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md) (Newton's equations),
[note 89](../notes/89-b-binary-clock.md) sections 1 and 5 (condition (1), `rho`, `lam`),
[note 183](../notes/183-b-polar-torque.md) section 1 (`E = -1/(2I^2) + rho B - Psi`,
`p = rho sqrt(K)/|L|`), [note 95](../notes/95-b-forced-pair.md) only **as quoted by**
`h12` and note 183 — note 95 itself is **not read directly** and nothing here rests on
it. The energy/angular-momentum decomposition is re-derived in section 2, not quoted.
No outside paper was read; no float run is used.

**Joins (the only non-derived ingredients), all foundational real analysis:**

* the intermediate value theorem and continuity of the gaps (section 3, Step 5);
* the triangle inequality for lengths and vectors, and the Lagrange/Cauchy-Schwarz
  facts `(Y·V)^2 <= R^2 |V|^2` and `|h| = |Y x V| <= R |V|` (sections 3, 5);
* the bound-orbit fact `r <= 2a` and `a = -1/(2 eps)` (section 4);
* the product/chain rule used to write `eps`, `ra`, `r'`, `w'` and the identity
  (9.1) (sections 2, 4, 9).

None is read from a source; each is applied to functions shown to be `C^2`. They are
named here rather than hidden. This leaf reports **proved** on its own completeness:
every step is shown, no `sorry`, no join made only by reading, no open reduction. Strict
closure in the H-README sense additionally needs a **second agent** to read this
argument for missing cases; that independent check is what the workflow's judge
supplies and has not been done here.

**The downstream interface, and its risk.** This packet is the complete,
non-circular input for the *independent osculating-element hit proof*: it does not
pass through note 89 sections 2 to 4, so that proof must be carried out afresh against
this packet. The known risk of the route is the window length: the osculating
argument must retain the sharper turn `6.53` (equivalently `2 pi (1 + 39.2 lam) <
6.53`) rather than note 89's weaker `7`, because `1/2 <= a <= 2` lets the rescaling
`t = a^{3/2} t_ax` shorten the physical window by up to `2^{3/2}`. This packet supplies
the exact conversions (`a^{3/2}` in time, `sqrt(a)` in velocity, `16 gamma/R'^3` in
`lam`) that fix where `6.53` must enter; it does **not** prove the hit. Whether the two
clocks can hold the `6.53` window is the open point of the parent route, not of this
input lemma.

## 12. Checks run

`uv run chemlean three_bodies/leaves/h4-k7-clock-osculating-input-packet.chem.py`
reports `ok (8 assertions, 9 theorems; resting 9 on assumptions)`; the assumptions are
the `given` hypotheses of the scalar implications, discharged in the prose proof.
`uv run chemlean --sorries ...` reports the same line and lists nothing. The program
checks: the exact constants (`23/50`, `21/2`, `1024`, `1024000`); the `-7|w'|` margin
`23/50` of (6.1); the cubic bound (7.1) and the threshold (7.2); the axis bounds (4.3);
the rescaling identities `rho0 = 1` (4.2) and `R' >= c1/(4p)` (5.1); the `e = e0`
identity (9.1); and the arithmetic of each item of `p0`. It cannot check the calculus,
continuity or the intermediate value argument; those are the prose proof. `ruff check`
and `ruff format --check` pass on the program. The full test suite and `--sorries` on
`general_theorem.chem.py` were not run, by instruction.
