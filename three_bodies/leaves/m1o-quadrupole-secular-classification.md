# Lemma m1o-quadrupole-secular-classification (node M1, kind textbook)

Status: **proved-conditional, and the statement as given is corrected.** Two parts of the
request are false or ill-posed as written (section 1). The corrected statement (section 2) is
proved from the named joins below. Checks: `m1o-quadrupole-secular-classification.totum.py`.

## Joins made by reading, and sources

Joins that no program checks:

- **J1.** Kepler averaging of the tide, and Hamilton's equations in Delaunay variables for the
  averaged potential. Textbook. Not re-derived here. Cross-checked by a float run (section 9)
  and by one exact identity (J2).
- **J2.** The torque identity of note 105 equals the derivative of the averaged tide:
  `|s|' = 3c/R^3 * a^2/12 * Phi_omega`, and the z part of the torque is 0. A sympy run gave 0
  for the difference. The totum file checks it at four exact rational states, and since
  2026-12-16 for every state with unknowns (`e^2` in `[0,1)`, `cos i, sin i` and
  `cos omega, sin omega` on the unit circle, every `a^2 > 0`), totum 0.4.0 and main. No
  longer a `sorry`. What it compares still rests on J1.
- **J3.** `(x')^2 = 16 eps^2 R3(x)`. The step from the level set to the cubic is checked in
  totum (`x_speed_squared_is_the_cubic`, `cubic_expanded`). The step `x = eta^2`, `x' = 2 eta eta'`
  and `eta' = eps Phi_omega` is J1.
- **J4.** A compact regular level component of a one degree of freedom Hamiltonian is one
  periodic orbit. Its period is the integral of `dx / |x'|` between simple roots. Standard.
  Named `sorry`.
- **J5.** For `0 < |h| < 1` the reduced space (rotation about N removed, `h` fixed) is a
  2-sphere, and `(eta, omega)` are polar coordinates at its two poles `x = h^2` and `x = 1`.
  Standard. Named `sorry`. Only used to read the two poles as ordinary equilibria.
- **J6.** `integral_{x1}^{x2} dx / sqrt((x-x1)(x2-x)) = pi`. Calculus. Named `sorry`.
- **J8.** Topology of the level sets for (D) and (E): for `h^2 < 3/5` the set `{Phi > Phi_s}`
  is two open discs (shown above to lie in `x > 5h^2/3` near `omega = pi/2, 3pi/2`), `Phi` has one
  critical point (a nondegenerate maximum) in each, so every level `Phi_s < F < Phi_K` there is
  one closed curve around it (Morse theory, by hand, not checked by a program).
- **J7.** Reflection symmetry `z -> -z` maps `i -> pi - i` and keeps every claim below. Used
  only to say the `i = pi` statements follow from `i = 0`.

Sources. None was read.

| Source | Status |
| --- | --- |
| Kozai 1962, Lidov 1962 (test particle quadrupole secular problem) | recalled, NOT read. Nothing rests on them. All formulas below are derived or checked here. |
| Naoz 2016, Annu. Rev. Astron. Astrophys. | recalled, NOT read. Not used. |
| Notes 100, 104, 105, 183 | 105 read in part (the tensor `M2`, line 43, and the torque). 100, 104, 183 were only skimmed for the use of the word "polar". Notes 95 and 103 were not used. Nothing rests on 100, 104, 183. |

A float run is evidence, not proof. Section 9 says which numbers are floats.

## 1. What is wrong with the statement as given

1. **`d/dt(Theta)` is zero, not a sign.** The tide is symmetric about the axis N. So `H = j.N` is
   conserved by the averaged flow, and `Theta = (1-e^2) cos^2 i = (H/L)^2` with it. In fact `j_z`
   is conserved by the unaveraged flow too, since the tide has no torque about N (checked:
   the z part of the torque is 0, J2).
2. **No function of `(e, i, omega)` is strictly monotone on a periodic orbit.** If `f' <= -c < 0`
   along an orbit of period `T`, then `f(T) <= f(0) - cT < f(0)`. This is a contradiction
   for any single valued `f`. Every non-equilibrium orbit outside a thin set is periodic
   (section 5). So the first alternative can hold only for an **angle lifted to the real
   line**. That angle is `omega`, and it works only on the circulating orbits. On the
   librating orbits `omega'` changes sign and no monotone coordinate exists.
3. **"Bounded explicit period" is false near the separatrix.** The period tends to infinity
   like a logarithm at the level of the `e = 0` saddle (for `Theta < 3/5`). The correct
   statement has a second excluded set, a thin layer `S_gamma` around that level. The period
   bound is explicit in the width `gamma`.
4. **"Coplanar" depends on what N is.** With N the direction to the outer body (note 105),
   `i = 0` means the inner plane is perpendicular to the line of sight. With N the outer
   orbit normal (ring average), `i = 0` is truly coplanar. Section 3 handles both.
5. **"Polar" is used twice.** Here it means `i = pi/2` relative to N. Notes 100, 104 and
   183 use it for the inner normal lying in the outer plane. Do not mix them.

## 2. The corrected statement

Write `x = eta^2 = 1 - e^2`, `h = eta cos i` (so `Theta = h^2`), `w = 1 - x = e^2`,
`s = sin^2 omega`. Put

    Phi(x, omega; h) = -5 + 6x - 3h^2 + 15 (1-x)(1 - h^2/x) sin^2 omega
                     = -(1/2) [ (2+3e^2)(3 cos^2 i - 1) + 15 e^2 sin^2 i cos 2 omega ]

(the two forms agree, sympy). Averaged tide per unit reduced mass, `a` and `R` fixed:

    <U2> = -kappa Phi,    kappa = c a^2 / (4 R^3),    eps = kappa / L = c a^(3/2) / (4 R^3 sqrt(m)).

Here `c` is the outer mass, `m` the inner total mass, `L = sqrt(m a)`. The flow is

    eta' = eps Phi_omega,    omega' = -eps Phi_eta,    h' = 0,    a' = 0,

and the node moves at `Omega' = -eps Phi_h = 6 eps h (1 + 5 (1-x) s / x)`.

Fix `0 < |h| < 1` and write `Phi_s = 1 - 3h^2` (the value of `Phi` at `e = 0`) and
`Phi_p = 3h^2 - 5` (the value at `i = 0, pi`).

**Theorem (proved-conditional on J1 to J7).**

(A) *Conserved.* `a`, `Theta`, `Phi` are constant. `d Theta/dt = 0` everywhere.

(B) *Equilibria of the reduced flow.* There are exactly these, for each `h`.
 - **Coplanar pole**, `x = h^2` (`i = 0` or `pi`, `e^2 = 1 - h^2` free). `j` is fixed. The
   eccentricity vector turns in the plane at `|d varpi/dt| = 6 eps sqrt(1-e^2)`. This is a
   nondegenerate local minimum of `Phi`, and the linear angular rate is `6 eps sqrt(10 - 6h^2)`.
 - **Circular pole**, `x = 1` (`e = 0`, `cos^2 i = h^2`). A saddle if `h^2 < 3/5`, with growth
   rate `6 eps sqrt(6 - 10 h^2)`. A nondegenerate maximum if `h^2 > 3/5`, with rate
   `6 eps sqrt(10 h^2 - 6)`. Degenerate at `h^2 = 3/5`.
 - **Kozai points**, `omega = pi/2` and `3 pi/2`, at `x* = sqrt(5/3) |h|`, that is
   `e*^2 = 1 - sqrt(5/3)|h|` and `cos^2 i* = (3/5)(1 - e*^2)`. They exist iff `h^2 < 3/5`
   (iff `cos^2 i* < 3/5` at `e* = 0`). Nondegenerate maxima of `Phi`, linear period
   `2 pi / (6 eps sqrt(60 (1-x*)(x*-h^2)/x*))`. At `h^2 = 3/5` they merge into the circular
   pole (pitchfork).
 - There are no other critical points: at `s = 0` the derivative `Phi_eta = 6 g / eta^3` has
   `g = 2x^2 > 0`, and at `s = 1` it has `g = 5h^2 - 3x^2`.

(C) *Circulation.* If `Phi_s - Phi >= gamma > 0` at one point of an orbit, then on the whole
orbit
    omega' <= -2 eps gamma h^4 < 0,
the orbit is closed and `omega` goes round once in a time `T_omega`, with
    T_omega <= pi / (eps gamma h^4)    and    T_omega <= pi / (sqrt 2 * 54^(1/4) * eps * sqrt(gamma)).
Also `|omega'| <= 30 eps / |h|^3`. If `h^2 > 3/5`, every state is of this kind or is a pole,
and without any `gamma`:
    omega' <= -6 eps min(2h^4, 5h^2 - 3) < 0.

(D) *Libration.* If `Phi_s < Phi < Phi_K` the orbit is a closed curve around one Kozai point
(two lobes, each a copy of the other under `omega -> omega + pi`). The period is
    T = (1/(2 eps)) integral_{x1}^{x2} dx / sqrt(R3(x))  <=  pi / (sqrt 2 * 54^(1/4) * eps * sqrt(Phi - Phi_s)).

(E) *Separatrix.* `Phi = Phi_s` is the circular pole together with the curve
`x (5s - 2) = 5 h^2 s` (the two lobes' boundaries). These orbits take infinite time near the
pole. This is the only place with unbounded period.

(F) *The polar plane `h = 0`* is invariant. There `R3 = x (F+5-6x)(10-F-9x)` and every orbit
except the circular pole reaches `e = 1` (`x = 0`) in finite time, forward and backward.
The reduced description stops there.

(G) *The border.* For `0 < delta < 1` put
    Z_delta = { Theta <= delta^2 }.
Outside `Z_delta` (so `|h| > delta`): `x >= h^2 > delta^2`, hence pericentre `a (1-e) >= a delta^2 / 2`,
the bounds in (C) hold with `h^4 > delta^4`, and (B) to (E) apply. Every orbit outside
`Z_delta union S_gamma`, with `S_gamma = { |Phi - Phi_s| < gamma }`, is an equilibrium, or a
closed orbit with `T_x <= T*` where
    T* = pi / (2 sqrt 2 * 54^(1/4) * eps * sqrt(gamma)),
and `T_omega = 2 T_x` on circulating orbits. On the circulating ones `omega' <= -2 eps gamma delta^4`.

Time rescaling. In the real problem `eps = eps(t)` through `R(t)`. For a frozen N the
bounds are as above. For a slowly moving N use `d tau = eps dt`. That belongs to leaf 4.

`Z_delta` is the closed neighbourhood of the critical locus `{Theta = 0} = {i = pi/2} union {e = 1}`.
Whether H's polar band (notes 183, 184) equals `Z_delta` for a given `delta` is a join by hand
for H. Nothing here depends on H.

## 3. Reading with the ring average

If N is the normal of the outer orbit and the outer body is averaged over a **circular** outer
orbit of fixed radius `R` (an eccentric outer orbit adds a factor `(1-e_out^2)^(-3/2)` to `kappa`,
which only rescales `eps`), then
`<U2>_ring = -(1/2) <U2>_N`. So `F -> -F/2`: same level sets, same equilibria, time reversed
and twice as slow. All of (A) to (G) hold with `eps -> -eps/2`: `|omega'|` halves, periods
double, and coplanar prograde precession is prograde. The classification is the same. This
is why the word "coplanar" in the request is right in that reading.

## 4. Derivation of the reduced flow

Take `N = z`, orbit-plane basis `P = x_hat` (node), `Q = (0, cos i, sin i)`, `s_hat = (0, -sin i, cos i)`,
`e_vec = e (cos omega P + sin omega Q)`. Note 105 gives the mean of `q q` as `M2` with
`2 M2 = a^2 (1-e^2) Id - a^2 (1-e^2) s_hat s_hat + 5 a^2 e_vec e_vec`. I checked its three
principal values: `a^2 (1+4e^2)` along `e_vec`, `a^2 (1-e^2)` across it in the plane, `0` along
`s_hat` (each is twice the mean of the squared coordinate). The tide potential per unit
reduced mass, with `c/R^3` stripped, is `U = -(1/2)(3 (q.N)^2 - q^2)`. Its mean is

    <U> = -(1/2)(3 N.M2 N - tr M2) = -(a^2/4) Phi,

(sympy: difference 0). The rate of the spin length is `|s|' = (3c/R^3) s_hat . ((M2 N) x N)`.
The same run shows this equals `kappa Phi_omega` (J2). So the torque of note 105 agrees with
Hamilton's equation `G' = -dF/d omega` for `F = <U>`, and with `h' = 0`.

With `F = -kappa Phi`, `G = L eta`, Delaunay gives `eta' = eps Phi_omega` and
`omega' = -eps Phi_eta` (J1). Then, by direct differentiation,

    Phi_omega = 15 (1-x)(1 - h^2/x) sin 2 omega,
    Phi_eta   = (6 / eta^3) g,        g = 2 x^2 + 5 s (h^2 - x^2) = 2x^2 (1-s) + s (5h^2 - 3x^2).

(totum: `g_splits_into_two_sides`.) `g` is linear in `s`, so `Phi_eta > 0` for all `s` iff both
ends `s = 0, 1` are positive, i.e. iff `3 x^2 < 5 h^2`.

## 5. Proofs

### 5.1 Equilibria (B)

Interior of `(h^2 < x < 1)`. `Phi_omega = 0` iff `sin 2 omega = 0`, so `s = 0` or `s = 1`.
At `s = 0`, `Phi_eta = 12 eta > 0`: no equilibrium (totum `no_equilibrium_at_s_zero`).
At `s = 1`, `g = 5h^2 - 3x^2` vanishes iff `3 x^2 = 5 h^2`, i.e. `x* = sqrt(5/3)|h|`
(`kozai_point_is_where_g_vanishes_at_s_one`). It is interior iff `h^2 < 3/5`. It is above the
coplanar level: `x* > h^2` always for `0 < h^2 < 5/3`.

The gap `Phi_K - Phi_s = 9 (1-x*)^2 >= 0` (`kozai_point_energy_gap`), zero only at `x* = 1`. So the
Kozai points are strict maxima of `Phi` on the lobe side.

Poles (J5). Near `e = 0` put `X = e cos omega`, `Y = e sin omega`, `W = X^2 + Y^2`. Exactly

    Phi = Phi_s - 6 X^2 + (9 - 15 h^2) Y^2 - 15 h^2 W Y^2 / (1 - W)

(`pole_hessian_exact_remainder`, `pole_quartic_remainder_identity`). The area form is `dX dY` up
to sign. The Hessian diagonal is `(-12, 18 - 30 h^2)`. Both negative iff `h^2 > 3/5` (maximum,
centre). Opposite signs iff `h^2 < 3/5` (saddle). The rates are `eps sqrt(|ab|)` with `a = -12`,
`b = 18 - 30 h^2`, giving `6 eps sqrt(6 - 10 h^2)` and `6 eps sqrt(10 h^2 - 6)`.

Near `x = h^2` the term `Phi_eta` is `6 g / eta^3` with
`g = 2h^4 + 5 s h^2 (1 - h^2) > 0` (`coplanar_pole_is_a_nondegenerate_minimum`). So
`Phi` rises in every direction from the pole: a nondegenerate minimum, hence centre.
The linear rate `6 eps sqrt(10 - 6 h^2)` follows from `a0 = 12|h|`,
`b0 = 30 (1-h^2)/|h|` and `a0 (a0 + b0) = 360 - 216 h^2`. At `|h| -> 1` this is `12 eps`,
equal to the circular pole rate at `h^2 = 1`, as it must be (same point).

Coplanar precession. `varpi = omega + Omega` has `varpi' = -eps (Phi_eta + Phi_h)` and at
`x = h^2`, `h > 0`: `Phi_eta + Phi_h = 6h`. So `varpi' = -6 eps h`. For `h < 0` use J7.

Index check (consistency, not used): `1 + (-1) + 2 = 2` for `h^2 < 3/5`; `1 + 1 = 2` above.

### 5.2 `e = 0` is invariant

In vector form `de/dt` is linear in `e_vec` with no constant term, so `e = 0` stays. Here that is
visible as `eta' = eps Phi_omega = 0` at `x = 1` (factor `1-x`).

### 5.3 The key identity and the circulation bound (C)

Define `D = Phi_s - Phi` and `xD = (1-x)(6x - 15 s (x - h^2))` (`saddle_level_identity`).
The exact identity (`torque_free_rate_identity`)

    3 w (x - h^2) x g = x (xD)(x^2 - h^2) + 6 x^2 w^2 h^2,    w = 1 - x

splits `g` into two terms. Take `D >= gamma > 0` at a point, i.e. `xD >= gamma x`.

1. `w >= gamma / 6` and `gamma <= 6`. Since `(x-h^2) s >= 0`, `xD <= 6 x w <= 6 x`
   (`gap_forces_e_squared_large` inside `gap_case_a_lower_bound`, and `gap_is_at_most_six`).
2. *Case `x^2 >= h^2`.* The first term is `>= 0`, so `P g >= 6 x^2 w^2 h^2` with
   `P = 3 w (x-h^2) x` (`case_a_step_one`). Also `6 x w >= gamma x >= gamma (x-h^2) >= gamma (x-h^2) h^2`
   (`case_a_step_two`), so `6 x^2 w^2 h^2 - P gamma h^4 / 3 = (w x h^2)(6xw - (x-h^2) gamma h^2) >= 0`
   (`case_a_step_three`). With `P > 0` this gives `g >= gamma h^4 / 3`
   (`cancel_positive_factor`). Here `x > h^2` because `x^2 >= h^2 > h^4`.
3. *Case `x^2 < h^2`.* `g = 2x^2 + 5 s (h^2 - x^2) >= 2 x^2 >= 2 h^4 >= gamma h^4/3`
   (`gap_case_b_lower_bound`, `gamma <= 6`).

So `g >= gamma h^4 / 3` and `omega' = -6 eps g / eta^3 <= -6 eps g <= -2 eps gamma h^4`.

The glue between steps 2's lemmas (each is checked alone) is by hand here: totum checks
each step with its own givens; the long single chain did not terminate in the search, so I
split it.

Closed orbit. Where `Phi < Phi_s` we have `g > 0` (step 2 or 3 with any `gamma`), so `Phi` is
strictly increasing in `x` along each line `omega = const`, on the component of
`{Phi < Phi_s}` that starts at `x = h^2`. A component of `{Phi < Phi_s}` on such a line cannot
start at a point where `Phi = Phi_s` coming down (it would have to increase there). So it
starts at `x = h^2`, where `Phi = Phi_p` for every `omega`. Hence each level `F` in
`(Phi_p, Phi_s)` meets each line `omega = const` once. The orbit is a graph over the
`omega`-circle. Since `omega' < 0` it returns to the same `x`: a closed orbit. `T_omega`
is the time for `omega` to fall by `2 pi`, so `T_omega <= 2 pi / (2 eps gamma h^4)`.

For `h^2 > 3/5` the bound `g >= min(2h^4, 5h^2-3)` needs no gap: `g = 2x^2(1-s) + s(5h^2 - 3x^2) >=
2h^4 (1-s) + s (5h^2 - 3)` using `h^2 <= x <= 1`
(`no_stop_in_omega_when_theta_exceeds_three_fifths`). And `Phi <= Phi_s` everywhere then, because
`6 - 15 (1 - h^2/x) s >= 15 h^2 - 9 >= 0`.

Upper bound: `g <= max(2, 5h^2) <= 5` and `eta >= |h|` give `|omega'| <= 30 eps/|h|^3`.

### 5.4 The cubic and the period bound (C), (D)

On the level `Phi = F` let `A = x (F + 5 + 3h^2 - 6x)` and `B = 15 (1-x)(x - h^2)`. Then
`A = s B`, and (`x_speed_squared_is_the_cubic`)

    (x')^2 = 16 eps^2 R3(x),   R3 = (F + 5 + 3h^2 - 6x)(B - A) = 54 x^3 - (3F+99h^2+105) x^2 + ...

(`cubic_expanded` gives all four coefficients). Three facts:

1. `R3(1) = -(F - Phi_s)^2 = -D^2` (`cubic_at_one_is_minus_gap_squared`). So `x = 1` is never inside
   the oscillation unless `D = 0`.
2. `R3 = 54 (x-x1)(x-x2)(x-x3)` with `x1 <= x2 < 1 < x3`. The orbit has `x` between `x1` and `x2`,
   and `x` turns at simple roots (J4). Its period is `T_x = (1/(2 eps)) int dx / sqrt(R3)`.
3. From `R3(1) = -D^2` we get `54 m p q = D^2` with `m = 1-x1 = e_max^2 <= 1`, `p = 1-x2 = e_min^2`,
   `q = x3 - 1`. So `54 (p+q)^2 >= 4 D^2` (`root_gap_from_the_pole_gap`). Therefore
   `x3 - x2 = p + q >= 2 |D| / sqrt 54`.

Now on `[x1, x2]`, `x3 - x >= x3 - x2`, so

    T_x <= (1/(2 eps sqrt(54 (x3-x2)))) * pi
        <= pi / (2 eps sqrt 2 * 54^(1/4) sqrt(|D|))

(J6). This holds for libration and circulation alike, and it does not depend on `h`.
For circulation `T_omega = 2 T_x`: the level set is invariant under `omega -> omega + pi`,
so the flow takes the time of one `x`-oscillation to advance `omega` by `pi`.
This gives the second bound in (C). It also gives (D).

Equality check at the pole. For `h^2 > 3/5` and `F -> Phi_s`, `x3 - x1 -> (5h^2 - 3)/3`, so
`T_x -> pi / (6 eps sqrt(10 h^2 - 6))` and `T_omega = 2 T_x = 2 pi / (6 eps sqrt(10h^2-6))`,
equal to the linear rate in (B). The bound is not sharp there (it blows up as `D -> 0`
while the true period stays finite). That is why `S_gamma` is excluded, not a necessary
cost for `h^2 > 3/5`.

Lobes and the turning curve. On the curve `g = 0` (where `omega' = 0`) one has
`(x^2 - h^2) x (Phi - Phi_s) = 6 h^2 x (1-x)^2` (`turning_curve_lies_in_the_lobes`).
So there `Phi >= Phi_s`: every `omega`-turning point lies in the closed lobes. The set
`{Phi > Phi_s}` has two components, each holding one Kozai point (a maximum). On the
separatrix `Phi = Phi_s` the curve is `x (5s - 2) = 5 h^2 s` (`separatrix_is_on_the_curve`). It leaves the
pole at `s = 2/(5(1-h^2))`, which needs `h^2 <= 3/5`, and reaches `x = 5h^2/3` at `omega = pi/2`.

### 5.5 The polar plane (F)

At `h = 0`: `R3 = x (F+5-6x)(10-F-9x)` (`polar_plane_cubic_factors`). Roots `0`, `(F+5)/6`, `(10-F)/9`.
For `-5 < F < 10` both outer roots are positive and `R3 > 0` on `(0, min)`, so `x` runs to 0.
The time is `int dx / (4 eps sqrt(R3)) < infinity` because `R3 ~ c x` near 0. The levels
`F = -5, 10` occur only at `x = 0`. At `F = 1 = Phi_s` the two outer roots coincide at 1: the
orbit leaves the circular pole (as `t -> -inf`) and reaches `e = 1`. In the plane, the circular
pole has `Phi = -6X^2 + 9 Y^2`, a saddle.

### 5.6 Everything at once outside `Z_delta`

(G) is (B) to (E) with `|h| > delta`, and the pericentre bound `1 - sqrt(1-x) >= x/2`.

Edge case `|h| = 1` (`e = 0`, `i = 0` or `pi`). It lies outside `Z_delta` and outside the range
`0 < |h| < 1` of (B). It is a single equilibrium: `e = 0` is invariant (5.2) and the reduced
sphere is one point. So (G) holds there trivially.

## 6. Answers to the three items in the request

- **(i) coplanar, `i = 0` or `pi`, `e` free.** Each `e` is a different `h = +-sqrt(1-e^2)`, so
  each is the coplanar pole of its own leaf. A nondegenerate elliptic equilibrium for
  every `0 < e < 1`; at `e = 0` it meets the circular pole at `h^2 = 1`. `varpi` turns at `6 eps sqrt(1-e^2)`.
- **(ii) polar, `i = pi/2`.** `h = 0` is invariant. Nothing inside is an equilibrium except the
  `e = 0` saddle. Everything else collides (`e -> 1`) in finite time. This is the border:
  `Z_delta` contains it.
- **(iii) `e = 0` and `cos^2 i = 3/5`.** `e = 0` is invariant for all `i`. It is a stable
  centre for `cos^2 i > 3/5` and a saddle for `cos^2 i < 3/5`. At `3/5` the two Kozai fixed
  points are born from it (pitchfork). They sit at `cos^2 i* = (3/5)(1 - e*^2)`. This is the
  classical Kozai window `cos^2 i < 3/5`, derived here, not quoted.

## 7. What this gives T0_k and leaf 4

- Outside `Z_delta union S_gamma` the averaged flow is a pure angle motion on each leaf:
  in circulation `omega` is a strictly decreasing coordinate with a computable period.
  The rotation vector is `(2 pi / T_omega, <Omega'>)`. The node rate is
  `Omega' = 6 eps h (1 + 5 (1-x) s / x)`, a quadrature along the closed orbit.
- For `h^2 > 3/5` there is no `S_gamma`: the whole complement of `Z_delta` is covered,
  except the two poles, which are centres with rates in (B).
- A twist condition (`dT_omega / dF != 0`) is not proved. Float samples at `h = 0.3, 0.5, 0.78,
  0.85, 0.95` show `T_x` strictly increasing in `F` on circulation and strictly decreasing on
  libration. It is the sublemma `twist` below.
- Nekhoroshev or KAM arguments need only: the integrable foliation by `(h, F)`, the explicit
  period bounds, and the separatrix layer as an excluded set. All three are given.

## 8. Remaining statements

Named so another agent can take one.

1. `twist`: `T_x(F; h)` is strictly monotone on each of the three branches
   (circulation, libration; `h` fixed). Float evidence only.
2. The averaged flow is a model. Its link to the true unaveraged flow with moving N is leaf 4.
   First order averaging error `O(eps/n)` per orbit is not controlled here.
3. `Z_delta` versus H's band. The two borders must be matched by H.
4. J4, J5 as totum proofs (all textbook). The general torque identity J2 is now a totum proof.
5. A lower bound for `T_omega` and a separation of the Kozai points from the pole, if needed
   for a fixed `delta` (the upper bound `|omega'| <= 30 eps/|h|^3` gives a crude one).

## 9. What each number is

Exact (totum or sympy): every identity above, the Kozai gap `9 (1-x*)^2`, the cubic's
coefficients, `R3(1) = -D^2`, the factorisation at `h = 0`, the four rational torque samples,
the `h^2 = 3/20` example with `x* = 1/2`.

Float, evidence only (run once in the scratch area, nothing saved in the repo):

- Averaged ODE against the unaveraged problem `q'' = -q/r^3 + mu (3 (q.z) z - q)`,
  `mu = 2e-3`, `a = 1`, `e = 0.3`, `i = 50 deg`, `omega = 60 deg`, to `t = 1500`. `h` was
  constant to `1e-11`. `eta` and `omega` (orbit means) agreed with the averaged ODE to about
  `3e-3` and `0.01` rad. Node angle change over `t = 400`: 0.823 (full) against 0.842 (averaged).
- Period formula `T_x = K(k)/(eps sqrt(54 (x3-x1)))` against the ODE at seven starts: agreement to
  5 digits. `K` is the complete elliptic integral. That formula is for reading, the proof
  uses only the bound.
- The bound `T_x <= pi/(2 sqrt 2 54^(1/4) eps sqrt|D|)` on a grid of 6987 points,
  `h in {0.1, ..., 0.99}`: no violation, worst ratio 0.988.
- The bound `g >= D h^4 / 3` on the grid: no violation.
- Linear rates at the poles and the Kozai period: within 2 percent of the formulas
  (finite amplitude), and the Kozai period at `h = 0.5` agrees to 5 digits.
