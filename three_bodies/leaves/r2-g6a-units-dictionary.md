# r2-g6a-units-dictionary: the dictionary between note 95 and note 89

Status: **proved** by hand, with the scalar steps run in chemlean, and with two
corrections to the statement as given (section 6). Serves G6a-note89. Kind: reduction.

## Joins by reading, sources

* **Read here:** [note 89](../notes/89-b-binary-clock.md) sections 1 and 2 (symbols,
  hypothesis (1), the bounds |T| <= lambda r and |Y''| <= (1+gamma)/D^2);
  [note 95](../notes/95-b-forced-pair.md) section 1 and the formula for T in section 2;
  [h12](h12-nearest-pair-trapped.md) J1 and the step "rescale by a"; h14 Step 3.
  No outside source. Notes 41 and 13 are not read.
* **J-a. Newton and the chain rule.** The equations of motion of three point masses
  with Newtonian attraction, and the chain rule for a change of units. Standard. By hand.
* **J-b. The vector algebra of the pair centre** (section 1). By hand, in this file only.
  No program checks it. As float evidence only: `chk.py` (not kept in the repo) took 200
  random masses and states, computed the accelerations straight from Newton, and compared
  them with the formulas below, in physical units, in the units of note 89 and
  in the units of note 95. The worst residual was 9e-13. A float run is not a proof.
* **J-c. What the symbols mean in the two notes.** Note 89 does not say which of q is
  x1 - x2 or x2 - x1. I read it as free: every statement of note 89 is unchanged
  under q -> -q, T -> -T (section 3). Note 95 says "position two minus position one".
* **J-d. "Hit distance d" of note 89** is a length in axis units; the floor of h12 is
  a length in note 95 units. They are different numbers (section 4, "The floor").
* The scalar steps are in
  [r2-g6a-units-dictionary.chem.py](r2-g6a-units-dictionary.chem.py): 14 theorems, no sorry.
  They rest on their `given` hypotheses only (positive masses, positive axis).

## 1. The equations in physical units

Masses m1, m2, m3 > 0, constant G. Put M = m1 + m2, mu = G M, gamma = m3/M,
alpha = m1/M, beta = m2/M (so alpha + beta = 1), K = 1 + gamma, c = max(alpha, beta).

Newton: x1'' = G m2 (x2-x1)/|x2-x1|^3 + G m3 (x3-x1)/|x3-x1|^3, and the same
with 1 and 2 exchanged; x3'' = G m1 (x1-x3)/|x1-x3|^3 + G m2 (x2-x3)/|x2-x3|^3.

Let q = x1 - x2 (the task's sign) and f(X) = X/|X|^3. The pair centre is
xc = (m1 x1 + m2 x2)/M, so x1 - xc = beta q and x2 - xc = -alpha q. With
Y = x3 - xc this gives

    x3 - x1 = Y - beta q,        x3 - x2 = Y + alpha q.

**Inner equation.** q'' = x1'' - x2''. The mutual terms add to
-G(m1+m2) q/r^3 = -mu q/r^3. The third-body terms are G m3 [f(x3-x1) - f(x3-x2)]. So

    q'' = -mu q/r^3 + G m3 [ f(Y - beta q) - f(Y + alpha q) ].

**Outer equation.** The mutual terms cancel in xc'', so
xc'' = G m3 [ alpha f(x3-x1) + beta f(x3-x2) ]. Then Y'' = x3'' - xc'' =

    -G (m1 + alpha m3) f(Y - beta q) - G (m2 + beta m3) f(Y + alpha q)
    = -mu K [ alpha f(Y - beta q) + beta f(Y + alpha q) ],

because m1 + alpha m3 = alpha M (1 + gamma) and likewise for 2
(theorem `outer_pull_has_mass_K_alpha`). The outer acceleration is minus K mu times
the weighted mean of f at the two body positions, weights alpha and beta. This is the
sentence of note 95 section 2.

## 2. The change of units

Fix a time t0 with eps = |u|^2/2 - mu/r < 0, and a = -mu/(2 eps) > 0. Put

    L = a,      T0 = sqrt(a^3/mu),      q = a q~,   Y = a Y~,   t = T0 t~.

A tilde marks a rescaled quantity. Then d/dt = (1/T0) d/dt~, so
q'' = (a/T0^2) q~''. Note a/T0^2 = mu/a^2.

**Inner.** Divide the inner equation by mu/a^2 and use f(a X~) = f(X~)/a^2:

    q~'' = -q~/r~^3 + (G m3/mu) [ f(Y~ - beta q~) - f(Y~ + alpha q~) ].

The Kepler term has coefficient (a^2/mu)(mu a/a^3) = 1 (theorem
`kepler_term_coefficient_is_one`). The tide has coefficient G m3/mu = m3/M = gamma
(theorem `tide_coefficient_is_gamma`). So q~'' = -q~/r~^3 + T~ with

    T~ = gamma [ f(Y~ - beta q~) - f(Y~ + alpha q~) ].                    (T)

**Outer.** Divide by mu/a^2:

    Y~'' = -K [ alpha f(Y~ - beta q~) + beta f(Y~ + alpha q~) ].          (Y)

This is note 89 section 2: the bound |Y''| <= (1+gamma)/D^2 follows when both
points are farther than D, since the weights add to one. The constants gamma, K,
alpha, beta are dimensionless ratios of masses, so the same gamma and c stand in the
rescaled and the physical system. Nothing else (G, a, mu) is left in (T), (Y).

**Initial energy.** eps~ = |u~|^2/2 - 1/r~ = (a/mu) eps = -1/2 (theorem
`inner_energy_is_minus_one_half`), hence rho_89 = 2/r~ - |u~|^2 = -2 eps~ = 1
and the initial axis is 1. This is the "inverse axis and gravitational parameter
are one" of note 89 section 1.

**The other quantities.** Lengths scale by 1/a and times by 1/T0, so velocities by
T0/a = sqrt(a/mu) (theorem `velocity_scale_is_sqrt_mu_over_a`):

    R~ = R/a,    V~ = sqrt(a/mu) V,    w~ = Y~.V~/R~ = sqrt(a/mu) w,    d~ = d/a.

A window of 7 in rescaled time is physical time 7 T0 = 7 sqrt(a^3/mu).
The number c enters note 89 only through the pair segment: a point
x2 + s q (0 <= s <= 1) is at (s - alpha) q from xc, of length at most max(alpha, 1-alpha) r = c r.
It is a ratio of masses, so it is the
same in both systems; it is symmetric under exchanging 1 and 2 (c, gamma, K are).

## 3. The sign of q

Put q^ = -q (note 95: position two minus position one). Then (T) becomes
T^ = -T~ = gamma [ f(Y~ - alpha q^) - f(Y~ + beta q^) ], which is exactly the formula of
note 95 section 2: "gamma times the value at Y - alpha q minus gamma times the value
at Y + beta q". The inner equation q^'' = -q^/r^3 + T^ has the same form. Note 89 uses
T only through |T| and B = q.T, and q.T = q^.T^. So nothing in note 89 depends on
the sign. Mean value check of |T| <= lambda r: the two arguments are the ends of
a segment of length r, f has derivative (I - 3NN)/|X|^3, of norm 2/|X|^3, so if the
segment stays farther than D from the origin, |T| <= 2 gamma r/D^3 = lambda_89 r.
This is the claimed bound, with lambda_89 = 2 gamma/D^3 and it agrees with (T).

## 4. The dictionary to note 95 and h12

Note 95 uses length d (its floor: all gaps >= d), time sqrt(d^3/mu), and
energy G m1 m2/d. In those units mu = 1 and d = 1. The same computation as in
section 2 with a replaced by d gives (T) and (Y) again. Set

    nu = alpha beta,     lambda_95 = gamma/nu,     rho_95 = lambda_95/K,
    delta = alpha - beta.

(So c = (1 + |delta|)/2 and nu = (1 - delta^2)/4; c is not used in note 95.)
Then, with the 95-units quantities q, Y, u, V in the sign of section 3:

* The coupling prefactor is G m3 M over the centre energy G m1 m2/d, which is
  m3 M/(m1 m2) = gamma/nu = lambda_95 (theorem `coupling_prefactor_is_lambda`).
* The outer reduced mass over the inner one is [m3 M/(M+m3)]/[m1 m2/M] =
  (gamma/nu)/(1+gamma) = rho_95 (theorem `mass_ratio_of_outer_to_inner_is_rho`).
* The outer Kepler term: (outer reduced mass) G (M+m3)/R = G m3 M/R, so in the
  units above it is rho_95 K/R, so B = |V|^2/2 - K/R (theorem
  `outer_energy_coefficient_is_K`).
* The total potential is -G m1 m2/r - G m3 m1/|x3-x1| - G m3 m2/|x3-x2|. Adding and
  subtracting G m3 M/R gives the three terms: inner Kepler, outer Kepler, and
  coupling -G m3 M [alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R].

Dividing the energy in the centre of mass frame by G m1 m2/d (d = 1) gives
**E = eps + rho_95 B - Psi**, Psi = lambda_95 [alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R],
exactly as in note 95 section 1. In the same way, the angular momentum divided by
(m1 m2/M) sqrt(mu d) is **L = s + rho_95 h**. This checks h12 J1 (which was
"read, not re-derived"): E and L are the total energy and angular momentum, and are
conserved because the system is isolated. The identity holds for any labelling of
the pair; I used x1, x2 in the pair, and exchanging 1 and 2 swaps alpha, beta, and q -> -q.

**From 95 units to 89 units** (h12 step 3, h14 step 3). Let a95 be the inner axis in
note 95 units, a95 = -1/(2 eps). Then a rescaling by a95 in length and a95^(3/2) in
time, applied to 95 units, is the rescaling of section 2: (d a95) = a, and
(d^3/mu) a95^3 = (d a95)^3/mu (theorem `floor_and_units_compose`). So the 89-units
system is reached directly from the physical one, and (T), (Y) hold in it with the
same gamma, c.

**The floor.** A physical gap g >= d is g/a >= d/a = 1/a95 (theorem
`floor_in_axis_units`). So the h12 floor "all gaps >= 1" in 95 units is, in 89 units,
d~ = 1/a95: the hit distance of note 89 is d~ = 1/a95, and a gap that is
strictly below d~ is a gap below the floor.

**The window.** Seven axis units are physical time 7 a^(3/2)/sqrt(mu) = 7 a95^(3/2)
**in note 95 time units** sqrt(d^3/mu). If a95 <= 2, then 7 a95^(3/2) <= 7 * 2^(3/2) =
19.799 < 20 (theorems `seven_axis_units_are_below_twenty_for_axis_at_most_two` and
`seven_times_two_to_three_halves_is_below_twenty`).

## 5. The tide at a fixed point: one check across notes

The leading term of T in note 95 is gamma (3 l N - q)/R^3 with l = q.N. From (T):
f(Y - alpha q) - f(Y + beta q) = -Df(Y) q + O(r^2/R^4), and Df(Y) q =
(q - 3 l N)/R^3, so T = gamma (3 l N - q)/R^3 + .... This agrees with note 95 and with
|T| <= 2 gamma r/R^3 in note 89. In 89 units the same formula holds with q~, R~
(homogeneity: each term has the same weight under the change of section 2).
This is the check that gamma, c and the tide agree in the two notes.

## 6. Corrections to the statement, and traps

1. **"a <= 2" and "20 physical units" are mixed.** The bound 7 * 2^(3/2) < 20 is in
   the time unit sqrt(d^3/mu) of note 95, for a **dimensionless** a95 <= 2. In physical
   units the window is 7 sqrt(a^3/mu) = 7 a95^(3/2) sqrt(d^3/mu), and "20" means
   20 sqrt(d^3/mu). The same for "d' = 1/a": it is 1/a95. As the task wrote
   a in both senses, I state the corrected claim:
   **if a95 <= 2, the 89-window of 7 is shorter than 20 note-95 time units.**
2. **Four symbol clashes between notes 89 and 95**, which a reader of h12 or h14 must
   not mix:

   | symbol | note 89 | note 95 |
   | --- | --- | --- |
   | rho | 2/r - |u|^2 (equal to 1 at the start) | lambda_95/K (mass ratio) |
   | lambda | 2 gamma/D^3 (tide bound) | gamma/nu (coupling) |
   | B | q.T | |V|^2/2 - K/R |
   | d | hit distance, in axis units (= 1/a95 here) | floor, the length unit |

   Also q is x1 - x2 in this task and x2 - x1 in note 95 (section 3: harmless).
   The identities of h12 and h14 that I read use the symbols of note 95 until the call of
   note 89 (3) and the symbols of note 89 inside it. No place I read mixes them.
3. **Range of use.** Condition (2) of note 89 asks d~ <= 1/2, that is a95 >= 2, while
   the window bound of item 1 asks a95 <= 2. They meet only at a95 = 2. This is not
   an error in the dictionary (condition (3) has no such limit). It is a thing to
   keep in view where h12 or h14 use (2): there the 20 need not apply.
4. **Not covered.** The dictionary says the two systems are the same system. It does
   not say that the hypotheses (1) of note 89 hold in an application (that is
   h14 Step 3's own estimate) nor that a95 is bounded above and below (note 95 (4)).

## 7. Result

The statement of the lemma holds, with the correction 1 of section 6: the
rescaled system is q~'' = -q~/r~^3 + T~, Y~'' as in (Y), with the same gamma, K, c
(and alpha, beta); rescaled R, w, d, window as listed in section 2; and the
dictionary of section 4 holds, with E and L as in note 95. Every step is shown; the
hand steps are J-a and J-b. No sorry. The float check confirms the formulas on
200 random states and proves nothing.
