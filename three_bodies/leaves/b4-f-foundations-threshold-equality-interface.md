# b4-f-foundations-threshold-equality-interface

Serves nodes **P2** and **P3** and the D-to-Q interface of [LEAF_B.md](../../../LEAF_B.md).
Carries inventory residuals **f-foundations-r44** (the limiting-periapse equality), **r45** (the
note-132 rational condition), **r47** (P2 equality as a C^1 hypersurface), **r48** (no finite
equality certificate; `Z_Q`) and **r49** (rational starts and the Diophantine test) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 1. Program:
[b4-f-foundations-threshold-equality-interface.totum.py](b4-f-foundations-threshold-equality-interface.totum.py).
It assembles the five round-1/round-2 leaves named below and re-checks their scalar algebra in one
program. It does not edit them.

**Status: reduced.** Parts A, B, C and E are **proved-conditional** on the named hand joins J1, J2,
J7 and J3 below (and, through them, on note 16, a hand proof under review). Part D is **proved**
for enclosure rules and **reduced** to the open statement `Z_Q`. The genuinely open residuals are:
the degenerate `G = 0` case of the periapse sign (r44); rational points of `Sigma` (`Z_Q`, r48);
the sign of the `O(S^-3)` coefficient at `F = 0` and later crossings (r49); and the global preimage
question `GL` (r47, but outside the corrected C^1 statement). `strict_closed` is **false**: six
named `sorry`s, joins by reading, and open new mathematics remain. No node closes.

## 0. Words, and the interface

Setting of `general_theorem.totum.py`: positive rational masses, `G = 1`, `E < 0`, `NOHIT` on the
whole future (every gap `> d` for all finite time; a strict dip below `d` is a hit, join J5), and no
positive-speed escape. Under these, kind 2 of the trichotomy
(`what_goes_on_for_ever_is_one_of_three_kinds`) is: **one body leaves, its speed tends to 0, and the
other two form a bound pair that never hits** (Chazy's parabolic-elliptic final motion). Write `W`
for the set of such starts.

- **P2 (outer).** At an outward crossing of the section `R = S`, does the outer radial speed `v`
  equal the critical speed `v*`? Put `Delta = v - v*(d; S)`. On the compact family of note 16,
  `Delta < 0` is a turn, `Delta > 0` a fast escape, `Delta = 0` the zero-speed departure.
- **P3 (inner).** After that departure the inner pair is a Kepler binary with limiting periapse
  `rho_inf = a_inf(1 - e_inf)`. Compare `rho_inf` with the hit distance `d`.

The interface is sequential: P3's hypotheses H1 to H5 already contain the zero-speed departure
`R -> infinity`, `R' -> 0`, so P2 must supply `Delta = 0` at the last outward crossing. The
condition `rho_inf = d` is then one more real equation on the section data, restricted to the
hypersurface `Sigma = {Delta = 0}`: "zero-speed escape with limiting periapse exactly `d`" is
generically codimension two. That count is a heuristic, not a theorem.

## 0.1 Corrections to the five clauses, including a correction to the previous attempt

1. **(a).** The sign rule `-sign(n_x n_y)` and the graze/hit table are proved from H1 to H5,
   `e_inf > 0` and the remainder estimate H_avg. **New here:** H_avg is needed **only at the
   equality `rho_inf = d`**; the strict rows need only the convergence of the elements, and the
   floor on all of the tail follows from the floor at the apse times alone (Lemmas U and N below).
   The previous attempt read H_avg as a **uniform-in-time** estimate and said the P3 floor needed
   it; that strengthening is unnecessary and is withdrawn. The `G = 0` case is open (r44).
2. **(b).** The note-132 argument is invalid. Its "algebraic of controlled height" premise is
   automatic under the equality, not an extra hypothesis. The conclusion "equality is impossible"
   is neither proved nor refuted.
3. **(c).** `{Delta = 0}` is the local stable set and a C^1 codimension-one hypersurface. The
   global stable set is the union of its preimages under the return map; whether a later preimage
   is non-empty is `GL`, open. The corrected C^1 statement does **not** use the analyticity `sorry
   AN`.
4. **(d).** What is proved is: no **enclosure rule** (a validated finite-precision bracket)
   certifies equality. An exact symbolic certificate is not excluded; its existence is equivalent
   to a computable separation. Rational membership is the open statement `Z_Q`.
5. **(e).** The first-order test **does** exclude `Delta = 0` in the generic case (`2K S` not a
   rational square) above an explicit threshold. The residuals are `F = 0` and every later crossing.

## 1. Part A (r44): the periapse floor and its sign

Downstream of P2: assume H1 to H5 of `p3-limit-binary-exists` (zero-speed departure; see that
leaf), `e_inf > 0`. Notation: `q`, `u`, `s = q x u`, `eps = |u|^2/2 - m/r`,
`A = u x s/m - q/r`, `m = m1 + m2`, `a = m/(2|eps|)`, `e = |A|`, `rho = a(1 - e)`; limits
`eps_inf`, `A_inf`, `s_inf`, `e_inf = |A_inf|`, `a_inf = m/(2|eps_inf|)`; unit vectors
`e_hat = A_inf/e_inf`, `s_hat = s_inf/|s_inf|`, `y_hat = s_hat x e_hat`, and
`n_x = N_inf . e_hat`, `n_y = N_inf . y_hat`. These are join J1.

### 1.1 The apse identity (hand; source section 3)

**Lemma 1.** At a strict local minimum `t_k` of `r = |q|`, the osculating periapse equals the actual
distance: `r(t_k) = rho(t_k)`.

*Proof.* At a minimum `q.u = r r' = 0`, so `r` is a root of the radial quadratic of the osculating
orbit; the roots are `a(1-e)` and `a(1+e)`. At the apoapse root `|u|^2 - m/r = -m e/r < 0`, so
`r'' = (|u|^2 - m/r + q.U)/r < 0` once `R` is large (the tide `|q.U| <= (19/4) m3 r^2/R^3` is
smaller than `m e/(2 a_max)`), while a minimum has `r'' >= 0`. So it is the periapse root. QED.

### 1.2 The apse-time reduction (new; hand)

Write `t_k` for **all** strict local minima of `r`, in increasing order. Join J7: there is at least
one per inner revolution (the pair is Kepler-like, `e_inf > 0`), so `t_k -> infinity` and there are
finitely many in each compact interval. The flow is real-analytic away from collisions, so its local
minima are isolated; there is thus no flat minimum for the word "strict" to skip.

**Lemma U.** Let `t_{k0}` be the first apse time with `t_{k0} >= T`. If `r(t_k) >= d` for every
`k >= k0`, then `r(t) >= d` for every `t >= t_{k0}`.

*Proof.* Fix `t >= t_{k0}`. If `t` is a local minimum it is some `t_k`, `k >= k0`, and
`r(t) = r(t_k) >= d`. Else `t` lies in `[t_k, t_{k+1}]` for some consecutive minima with `k >= k0`.
On that interval `r` has no interior local minimum (such a point would be another `t_j` strictly
between), so its minimum over the compact interval is at an end, and
`r(t) >= min(r(t_k), r(t_{k+1})) >= d`. QED.

**Consequence (this is the correction to the previous attempt).** The P3 floor needs a statement
**only at the apse times** `t_k`, not on all `t`. The source's remainder estimate is stated at the
apse times; no uniform-in-time strengthening is required. The program's
`the_apse_time_floor_controls_the_whole_tail` checks the scalar core.

### 1.3 The decomposition, and the strict rows need no rate (hand; source section 3)

**Lemma 2.** `delta_k := rho(t_k) - d = (rho_inf - d) + sum_{j>=k} c_j` with
`c_j = rho(t_j) - rho(t_{j+1})`, `|c_j| <= C R(t_j)^(-3)`, and `sum_j |c_j| < infinity`.

*Proof.* `rho(t) -> rho_inf` by H1 to H5; the telescoping sum converges. The derivatives
`|eps'|, |s'|, |A'| <= c R^(-3)`, and `rho` is smooth in `(eps, A)` on the compact set that H1 to
H5 give, so `|rho'| <= C R^(-3)`; with `R ~ (9K/2)^(1/3) t^(2/3)` this is `O(j^(-2))`. QED.

The strict rows. If `rho_inf > d` then, by convergence alone (`P3a (d), (e)`; no rate), `rho(t_k) > d`
for all `k >= k0`; by Lemma U, `r(t) > d` for all `t >= t_{k0}`: **CLEAR**. If `rho_inf < d`, then
`rho(t_k) < d` for all `k >= k0`, a **HIT** at the finite time `t_{k0}`. Neither uses H_avg. The
program checks `the_strict_floor_needs_only_convergence`.

### 1.4 The leading drift `G` and H_avg, needed only at equality (hand; source section 5, join J4)

Freeze the outer body over one inner revolution; the quadrupole tide is
`U = (m3/R^3)(3(q.N)N - q) = grad Psi`, `Psi = (m3/(2R^3))(3(q.N)^2 - |q|^2)`. Two time means:
`<eps'> = <u.U> = <dPsi/dt> = 0`, so `a` has no secular `R^-3` drift; and
`s' = 3(m3/R^3)(q.N)(q x N)` gives `<s'> = 3(m3/R^3)(T N) x N` with `T = <q q^T> =
diag(a^2(1+4e^2)/2, a^2(1-e^2)/2, 0)`, hence `<d|s|/dt> = (15/2)(m3/R^3)a^2 e^2 n_x n_y`. With
`e^2 = 1 - |s|^2/(ma)` and `a` fixed on average,

    <e'> = -(15/2) kappa e sqrt(1-e^2) n_x n_y,    kappa = m3 a^(3/2) m^(-1/2) R^-3,   (1.1)

and, because `rho = a(1-e)` and `a` is constant at this order,

    <rho'> = G R^-3,   G = (15/2) m3 a_inf^(5/2) m^(-1/2) e_inf sqrt(1-e_inf^2) n_x n_y.   (1.2)

The program checks the coefficient chain and the sign at a rational sample
(`the_leading_drift_coefficient_is_minus_g`, `the_sign_of_the_floor_slope_is_the_sign_of_nx_ny`).
The general `(e, N)` orbit average is checked at four rational samples in
`p3-limit-periapse-equality.totum.py`; it is not re-derived here (join J4).

**H_avg (join J2).** Exactly `rho' = R^-3 Phi(elements, M, N) + O(R^-4)`. Split `Phi = Phibar +
Phitilde` with `Phitilde` of zero mean in the mean anomaly; `Phitilde` is a total time derivative
(modulo a remainder of lower order), so `int_{t_k}^inf Phitilde dt = O(R_k^-3)`, below the main
`R_k^(-3/2)`. The octupole integrates to `O(R_k^(-5/2))`; the `a`-drift to `O(R_k^-3)`; the
`N`-change contributes a relative `O(R^(-1/2))` correction to `G`. All are below `R_k^(-3/2)`. This
is H_avg, argued by orders, not shown; it is a named `sorry`. It is needed **only** to settle the
sign at the equality row of section 1.6.

### 1.5 The tail sign at equality, and the NOHIT collapse (new; hand, given H_avg)

Use `R' = sqrt(2K/R)(1 + O(1/R))` (join J1). For `p = 3`, `int_t^inf R^(-3) dt =
(2/(3 sqrt(2K))) R^(-3/2)`. So, at the apse times,

    rho(t_k) - rho_inf = -G (2/(3 sqrt(2K))) R_k^(-3/2) (1 + o(1)).   (1.3)

Writing `x = R_k^(-3/2) > 0`, `B = |G| 2/(3 sqrt(2K)) > 0`, and `|err| <= eta x` with `eta < B`:
if `G > 0` then `delta_k = -B x + err < 0`; if `G < 0` then `delta_k = B x + err > 0`. The sign is
eventually constant and equals `-sign G = -sign(n_x n_y)`. Program:
`the_tail_sign_is_minus_the_sign_of_the_leading_coefficient`.

**Lemma N (NOHIT collapse).** Assume H1 to H5, H_avg, `e_inf > 0`, `rho_inf = d`. If `G > 0` then
`rho(t_k) < d`, hence `r(t_k) < d`, for all `k >= k0`: a hit at the finite time `t_{k0}`. Under
NOHIT this is impossible. Hence, under NOHIT, `rho_inf = d` forces `G <= 0`.

*Proof.* Immediate from (1.3) and Lemma 1. Program: `the_NOHIT_collapse_at_equality`.

### 1.6 The clearance table under NOHIT (the P3 join)

By Lemma 1, `r(t_k) = rho(t_k)`; by Lemma U the floor of `r` is the limit of the apse floor. With
the prefix `[t_0, t_{k0}]` checked separately (H_prefix of `p3-strict-limit-clearance`), and under
the parent's NOHIT:

| `rho_inf` vs `d` | `G` | verdict | needs |
| --- | --- | --- | --- |
| `> d` | any | **CLEAR**, strict: `r(t) > d` for `t >= t_{k0}` | H1 to H5 only |
| `= d` | `< 0` | **CLEAR, grazing**: `r(t) > d` for all `t >= t_{k0}`, `inf = d` not attained | H_avg (J2) |
| `= d` | `> 0` | **excluded by NOHIT** (would be a hit) | H_avg (J2) |
| `= d` | `= 0` | **OPEN** (r44) | — |
| `< d` | any | **excluded by NOHIT** (would be a hit) | H1 to H5 only |

The equality+`G < 0` row gives a genuine **strict** floor: `rho(t_k) > d` for all `k >= k0`, and by
Lemma U `r(t) >= min(r(t_k), r(t_{k+1}))` on each interval with both ends `> d`, so `r(t) > d` for
every `t >= t_{k0}`. This meets NOHIT's "every gap `> d`". The previous attempt's caveat, that the
`G > 0` row "describes the unobstructed flow" and was not checked against the P1 floor definition,
is now discharged: under NOHIT that row is simply empty.

### 1.7 The `G = 0` residual (r44), open, with a precise obstruction

`G = 0` iff `e_inf = 0` (excluded here) or `n_x n_y = 0`: `N` along the periapse direction, `N`
along `y_hat`, or the spin parallel to `N`. The leading `R^-3` coefficient vanishes and the sign of
`rho(t_k) - rho_inf` is no longer decided by (1.3).

**Obstruction.** The next coefficient is stated in the source, section 9 (its (9.1)), as
`(15/(4K)) m3 a^(5/2) m^(-1/2) e g D` with `D = (w.e_hat) n_y + n_x (w.y_hat)`, `w = h_inf x
N_inf`. It is a **hand statement, not derived with a program and not integrated against a flow**;
it comes from `N - N_inf = -(2/sqrt(2K)) R^(-1/2) w`, a change the leading analysis drops, and its
simplification to `15/(4K)` was done once by hand. Whether the source coefficient is correct is
open; the residual cannot be closed by any statement in this program. Even granting it, it vanishes
when `h_inf = 0` (radial escape) or `D = 0`, below which the octupole and the next forcing enter at
`R^(-5/2)`. **There is no term above that changes sign with `k`** (each is a fixed coefficient times
a positive power of `R_k^-1`), so an oscillating sign would need the oscillating part of `rho'` to
survive to leading order, which happens only if `G = D = 0` and the `R^(-5/2)` coefficient also
vanishes. No example of that was found or excluded. **Residual r44: proved-conditional for
`G != 0`; open for `G = 0`, with the obstruction being the unverified source coefficient (9.1).**

## 2. Part B (r45): the note-132 route is invalid

The proposed route: exclude `rho_inf = d` for a rational start because `a_inf`, `e_inf` are
"algebraic of controlled height" while the crossing record `X(R)` of note 132 stays farther than
`R^(-C)` from every real algebraic tuple of degree at most `D` and height at most `R^H`.

### 2.1 The equality fixes the limit elements (proved under H1 to H5; checked in the program)

Let `M_in = m1 m2/m`. From the Jacobi split `E = M_in eps + (M_out/2)|Y'|^2 - m3(m1/rho1 + m2/rho2)`,
along a zero-speed departure `|Y'| -> 0` and the last two distances tend to infinity, so
`eps_inf = E/M_in`.

- **A1.** `a_inf = m/(2|eps_inf|) = m1 m2/(2|E|)`. Checked.
- **A2.** Under `rho_inf = d`, `e_inf = 1 - d/a_inf = 1 - 2d|E|/(m1 m2)`, algebraic of fixed height.
  Checked.
- **A3.** `e_inf > 0` iff `2d|E| < m1 m2`; `e_inf = 0` is the circular limit `a_inf = d`.
- **A4.** `|s_inf|^2 = m^2(1-e_inf^2)/(2|eps_inf|)`, and `h_inf` up to sign from `L = M_in s + M_out h`,
  are fixed algebraic numbers.

`E` is a sum of three square roots of rationals, hence algebraic of degree at most 8; so `a_inf`,
`e_inf`, `|s_inf|` are fixed algebraic numbers. **The premise "algebraic of controlled height" is
automatic under the equality, not an extra hypothesis.**

### 2.2 Three reasons the separation does not contradict the equality

1. **Precision.** The elements at radius `R` differ from their limits by `O(R^(-3/2))`, while note
   132 separates at `R^(-C)` with `C >= 3`. Since `R^(-C) < R^(-3/2)` for `R > 1`, being within
   `R^(-3/2)` of the limit is not being within `R^(-C)` of any algebraic tuple. Checked.
2. **Phase.** `X(R)` depends on the mean anomaly at the crossing time, which carries an integration
   constant and a transcendental integral; equality of `rho_inf` with `d` places no constraint on it.
3. **Frame.** The record is in the frame of `e = Y/R`, and `N` converges only at rate `R^(-1/2)`;
   the angle between the apse line and `e` is the unconstrained limit angle plus an `O(R^(-1/2))` term.

The route additionally needs a named statement `H_phase` (source section 5): under the equality,
`X(R)` is within `R^(-C)` of an algebraic tuple for infinitely many integer `R`. That is not implied
by A1 to A4, and section 2.2 gives reasons to expect it false. **Residual r45: the route is refuted;
the equality itself is neither excluded nor shown.** Program:
`the_note_132_gap_does_not_contradict_the_equality`.

## 3. Part C (r47): equality is the zero set of a C^1 function

The corrected statement, proved in `p2-equality-is-stable-manifold` from H16 and the hand joins J1
to J9 there (here J3), is:

- **(i)** For `S >= S0` and section data `d`, `Delta(d,v) = v - v*(d;S)` is negative exactly on the
  turn set `[0, v*)`, positive exactly on the fast-escape set `(v*, vmax]`, and zero exactly on the
  local stable set `W^s_loc(N)` (`N = {x = 0, y = sqrt(2K)}`, a family of phase circles; `x =
  R^(-1/2)`, `y = R^(1/2)R'`).
- **(ii)** `v*` is C^1 in `(d,S)`, so `{Delta = 0}` is a closed, nowhere dense, null C^1 hypersurface
  of codimension one, the graph of `v*`.
- **(iii)** Along the critical shot the inner first variations grow at most like `C(1+t)`, and
  `R ~ (9K/2)^(1/3) t^(2/3)`.

The proofs are a connectedness/sign argument for (i), an averaging step over the inner Kepler circle
action plus a blow-up/Green-function bootstrap for (ii); hand joins with exact exponent tables
checked in that leaf's program. This leaf does not re-prove them. The C^1 result uses neither the
analyticity `sorry AN` nor `GL`. Real-analyticity of `v*` is not shown and not refuted (`AN`).

**Local versus global.** `{Delta = 0} = W^s_loc` is local: the orbit stays in `R >= S`. If `P` is
the return map from an outward crossing to the next, the global stable set meets the section in
`{Delta = 0} union P^-1({Delta = 0}) union ...`, and never in `{Delta > 0}`. `P` is a local C^1
diffeomorphism where defined, so each piece is a C^1 hypersurface or empty and the union is null.
Whether some `P^-k({Delta = 0})`, `k >= 1`, is non-empty is `GL`, open. **Residual r47:
proved-conditional (H16 + J1 to J9); `AN` and `GL` open.** A returning crossing that later escapes
parabolically would put a rational start on the global stable set at a non-first crossing; that is
exactly the `LATER` question of Part E, r49.

## 4. Part D (r48): no enclosure rule certifies equality; `Z_Q` is the open core

### 4.1 No enclosure rule (proved, given H16)

Assume H16. Let `B` be a box of section states containing an interior point `x0` with `Delta(x0) =
0`, with the other data fixed and the speed coordinate ranging over an interval around `v*`. `B`
contains `v1 < v*` and `v2 > v*` on the v-line through `x0`; by (i), `Delta(v1) < 0` and
`Delta(v2) > 0`. An enclosure rule is sound only if its conclusion holds for **every** state in the
final box. Hence a box with non-empty interior in the v-direction can never support the conclusion
`Delta = 0`. A box degenerate in v is not an enclosure of a computed orbit. So no enclosure rule,
however narrow, proves equality. (Program: the scalar core is the sign lemma of section 1.5; the
reading "sound rule" is join J6.) The round-3 core judge `CORE-c3-p2.md` strengthens this from
sections to starts: no *robust* verifier accepts any start of kind P (`S2-l6` Theorem R, read there).

### 4.2 The logic on rational inputs (source sections 4 and 5; hand, given H16)

`Delta > 0` and `Delta < 0` each have a finite open witness, so `Delta != 0` is `Sigma^0_1` per
instance. `B` ("no rational start has `Delta = 0` at any crossing") is `Pi^0_2`; `not-B` is
`Sigma^0_2`. A finite computation settles neither. On computable-real inputs `Delta = 0` is
`Pi^0_1`-complete (the source's N3, which rests on H16 and standard recursion theory, not on this
leaf's program; its source program carries it as the `sorry` `equality_is_pi_one_on_computable_inputs`).
On rational inputs each instance has a fixed yes/no, so that completeness does not transfer.

### 4.3 The correction to "no finite exact computation", and the open core

A finite exact computation of shape (ii) (an algebraic identity, an invariant, a valuation) is not
excluded by 4.1. Its existence is exactly the computable-separation question of `c3-p2-s2-l1`: on
rational section states with `v > 0`, `Z_sec` is decidable iff there is a computable `phi > 0` with
`Delta != 0 => |Delta| >= phi`. Nothing here proves or refutes either side. The open statement is:

> **`Z_Q`.** Does the graph of `v*` meet the rational section data at any outward crossing of any
> rational start? (Source N5/Z_Q; residual r48.)

**Obstruction.** `Z_Q` is not a search problem. If `Z_Q = empty` the zero-speed row is vacuous; if
`Z_Q != empty`, a finite-witness verifier diverges on its members, and coverage then needs a
shape-(ii) certificate for them. Neither side follows from any finite computation (4.2), and the
judge `CORE-c3-p2.md` records that the generic case `2K S` not a square is "a transcendence question
about one analytic function" that no leaf reaches, while later legs have no height. The named
`sorry` `z_q_rational_points_on_sigma` stands for `Z_Q`. **Residual r48: N1/N3/N4 proved-conditional
on H16; `Z_Q` open.**

## 5. Part E (r49): the first-order Diophantine test

Fix a rational crossing at `R = S` with rational outer velocity, `w = |V|^2 = v^2 + |b|^2/S^2`
rational. Put `E = w/2 - K/S` and `F = S w - 2K = 2K eps`.

### 5.1 The work bound (Proposition W; conditional on H16 and joins J1 to J4 of the source)

The outer acceleration in Jacobi coordinates is `V' = -K g(Y) + T`, `g(x) = x/|x|^3`, where the
dipole cancels and `|T| <= 96 K beta^2 a^2 / R^4`. On the critical shot `R' > 0`, `R' >= R^(-1/2)`,
and the outer energy tends to 0; integrating `d/dt(V^2/2 - K/R) = V.T` from `S` to infinity gives
`|E| <= C_E / S^3`, hence `|F| <= C_F / S^2`. This is the named `sorry W` of
`p2-rational-start-diophantine`; the scalar identities are checked in its program. This leaf
re-checks the floor algebra below, not W.

### 5.2 Theorem D (the exact exclusion; proved conditional on W)

Write `2K = a2/b2`, `S = n/dq`, `w = p/q` in lowest terms. Then

    F = S w - 2K = N / (b2 dq q),     N = b2 n p - a2 dq q  in Z.   (5.1)

- If `N != 0` then `|F| >= 1/(b2 dq q)`.
- If `N != 0` and `C_F b2 dq q < S^2`, then `|F| > C_F/S^2`, so by W the shot is not critical:
  `Delta != 0`. (The sign of `Delta` is given separately by note 16 section 8, read not re-proved.)
- With `w = u^2`, `u` rational: `N != 0` iff `F != 0` iff `2K S` is not the square of a rational
  number. For integer `S` and `S >= k q`, the condition is `b2 C_F < k^2`.
- Example (masses 1, 3, 2): `2K = 12`, `C_F = 12 (17/6)(60/13)^2` (the `F`-constant is `2K` times
  note 16's `e0`-constant `(17/6)(60/13)^2`), and `C_F < 27^2`, so `27 q <= S` suffices; `12` is not
  a rational square.

The program checks (5.1), the threshold inequality, the `F`-zero criterion and the example constants.
**Corrected.** The task's "cannot be excluded by a first-order Diophantine argument" is true only on
the residual cases; in the generic case the argument does exclude above the explicit threshold.

### 5.3 The two residuals, and the coefficient that decides `F = 0`

- **`F = 0`** (`2K S` a rational square): rational starts with `w = 2K/S` exist. Prop D
  (`p2-equality-is-stable-manifold`) gives `v*^2 = 2K/S - |b|^2/S^2 + c3 S^-3 + ...`. At `F = 0`
  the crossing speed obeys `v^2 = 2K/S - |b|^2/S^2` exactly, so `v*^2 - v^2 = c3 S^-3` and
  `Delta = v - v* = (v^2 - v*^2)/(v + v*) = O(S^(-5/2))`. Hence the verdict at `F = 0` is the
  **sign of `c3`**, the `O(S^-3)` coefficient of `v*^2`, which is exactly the first rung `d_4` of
  `c3-p2-s1-l1`, with closed form
  `d_4 = (K mu a^2/(2m)) [1 - 6 |A|^2 - 3 (s.e)^2/(m a) + 15 (A.e)^2]`. The program checks the
  exponent arithmetic (`the_F_zero_second_order_delta_is_order_S_minus_5_over_2`). `c3` can vanish
  on a codimension-one subfamily; its sign is not derived here. Named `sorry`:
  `second_order_at_F_zero` (N2). **Open.**
- **Later crossings:** `F` is then the image under the flow, not a rational with known height;
  Theorem D cannot run. Named `sorry`: `later_crossings_have_no_height_bound` (LATER). Note 132
  restricts approximation at records but gives no vanishing statement. **Open.**

**Residual r49: Theorem D proved-conditional (H16, W); the sign of `c3` at `F = 0` and later
crossings open.**

## 6. What the cluster gives the parent, and what it does not

**P2.** `Sigma = {Delta = 0}` is the local stable manifold and a C^1 codimension-one hypersurface
(H16 + J1 to J9). No enclosure rule certifies it; any exact certificate is equivalent to a
computable separation; rational membership is `Z_Q`, open. So P2 can be certified on a start only by
an exact structural condition (none exhibited) or by deciding `Z_Q`.

**P3.** Given a zero-speed departure, the floor on the whole tail splits cleanly: the strict rows
follow from convergence alone (no averaging), and the equality row, under the parent's NOHIT, is
decided by `G`'s sign once `G != 0` (Lemma N): `rho_inf = d` forces `G < 0` and gives a strict
graze. The only place where the delicate estimate H_avg (J2) is used is this equality row. The
`G = 0` residual (r44) is genuinely open, and no interval certificate decides `G = 0` either.

**Assembly.** P2 and P3 are two distinct scalar conditions on the same section data; P3 is defined
only on P2's zero set. Neither implies the other. No rational start has been shown to satisfy both,
nor excluded. Closing node P would still need `Z_Q` (or a proof it is empty), the `G = 0` case, the
sign of `c3` at `F = 0`, an effective height at later crossings, and T3 coverage of the equality row.

**Interface to H.** Nothing here uses subtree H (notes 183/184, H1 to H7, H771 to H774). The shared
analytic input is note 16 (the radial graph), outside H and a hand proof under review. No edit is
made to any `h-*`, `r3-*`, `h4-*` or `CORE-H-*` file.

## 7. Sources, and whether they were read

- `p3-limit-periapse-equality.md` and `.totum.py`: **read** in full. Its status header was checked
  against the body. Lemma 1, Lemma 2, (5.1), (5.2), (6.1) and the sign table are its results. The
  apse-time reading of H_avg is the source's own; the previous attempt's uniform-in-time
  strengthening is withdrawn here (section 1.2).
- `p3-limit-binary-exists.md`: **read**, sections 1 to 4. H1 to H5 and the limits are used as given;
  it is itself proved-conditional.
- `p3-limit-binary-rational-condition.md` and `.totum.py`: **read** in full. A1 to A4, the three gaps
  and `H_phase` are its results. Note 132 was read only through this leaf and is **not** audited.
- `p2-equality-is-stable-manifold.md` and `.totum.py`: **read** in full. The corrected statement,
  Theorems A, B, C1 and Proposition E (and Prop D, used in 5.3) are its results; J1 to J9 are joins
  by reading there.
- `p2-no-algebraic-certificate.md` and `.totum.py`: **read** in full. N1 to N5 and `Z_Q` are its
  results.
- `p2-rational-start-diophantine.md` and `.totum.py`: **read** in full. Proposition W, Theorem D, N2
  and LATER are its results.
- `CORE-c3-p2.md` (the round-3 judge): **read** in full. Its s1-l1 closed form of `d_4` and its
  statements about `Z_sec`, s2-l1, and s2-l6 Theorem R are used as reported there.
- Note 16 `notes/16-b-radial-graph.md`: **read**, sections 1, 2, 5, 8, 9. A hand proof; its header
  asks for review. `H16` is its conclusion, inherited, not re-proved.
- `p3-strict-limit-clearance.md`: **read**, section 2 and the `r(t) >= rho(t)` step.
- `b4-f-foundations-rational-cp-and-pericentre.md`: **read**, section 0 (the HIT/NOHIT convention
  and the knife-edge). Used for J5.
- `c3-p2-s2-l1-decidable-iff-computable-separation.md`: **read** through the CORE-c3-p2 judge and
  the p2 leaves; the equivalence is quoted, not re-proved here.
- Notes 101, 140, 141, 91, 132, 182: **not read here.** Nothing rests on them beyond the way the
  P2/P3 leaves already use or decline them. No paper (Chazy, McGehee, GMPS, BFM, Pila-Wilkie,
  Julliard-Tosel) was read. Nothing rests on a paper.

## 8. Joins made by reading (no program checks them)

- **J1.** P3a hypotheses H1 to H5 and the limits `eps_inf`, `s_inf`, `A_inf`; the radial law
  `R' = sqrt(2K/R)(1 + O(1/R))` and `N - N_inf = O(R^(-1/2))`. Hand, from `p3-limit-binary-exists`.
- **J2.** H_avg at the apse times: the tail remainder of `rho'` from `t_k` is `o(R_k^(-3/2))`
  (the source's own reading). Hand by orders; constants not written. Needed only at `rho_inf = d`.
- **J7.** The local minima of `r` are the periapse passages `t_k`; at least one per inner
  revolution and finitely many in each compact interval (Lemma U's premise). Hand.
- **J3.** H16 and the joins J1 to J9 of `p2-equality-is-stable-manifold`. Hand, needs review.
- **J4.** The general `(e,N)` orbit average (1.1) is the quadrupole mean; only samples are checked.
- **J5.** The clearance convention (`NOHIT` = every gap `> d`; strict dip = hit) and `r(t) >= rho(t)`
  for the osculating pair.
- **J6.** "A sound enclosure rule concludes something about every state in its final box." A
  definition, not a theorem.

## 9. What the program checks, and the named sorries

`uv run totum three_bodies/leaves/b4-f-foundations-threshold-equality-interface.totum.py`
reports: **25 theorems; 6 resting on `sorry`, 10 on `given` assumptions.** Every scalar step passes
in exact rational arithmetic. Checked: the turning-point equation and the near-root condition; the
apse-time floor reduction (Lemma U) and the convergence-only strict floor; the coefficient chain and
sign of `G`; the tail sign in both cases and the verdict table; the NOHIT collapse at equality; the
note-132 exponent comparison; A1 and A2; the integer numerator (5.1), the threshold inequality, the
`F = 0` criterion, the example constants, and the `F = 0` exponent `-3 + 1/2 = -5/2`.

`uv run totum --sorries ...` lists exactly these six:

1. `h_avg_the_periapse_remainder` — H_avg at the apse times (J2).
2. `h16_and_the_c1_joins` — H16 and J1 to J9 (J3).
3. `z_q_rational_points_on_sigma` — `Z_Q` (r48, open).
4. `global_later_preimages_gl` — `GL` (r47 residual, open).
5. `second_order_at_F_zero` — the sign of `c3 = d_4` at `F = 0` (r49, open).
6. `later_crossings_have_no_height_bound` — LATER (r49, open).

The hand parts (Lemmas 1, U, 2, the derivation of (1.1) to (1.3), Lemma N, the three gaps of
section 2) are not checked by any program. No float run is used. Nothing was run on
`general_theorem.totum.py`; this leaf changes no program it imports.

## 10. Residual verdicts

| Residual | Part | Verdict |
| --- | --- | --- |
| f-foundations-r44 | A | proved-conditional for `G != 0` (and NOHIT forces `G < 0` at equality); `G = 0` open, obstruction = the unverified source coefficient (9.1) |
| f-foundations-r45 | B | route refuted; algebra A1 to A4 proved-conditional; `H_phase` not shown |
| f-foundations-r47 | C | proved-conditional (H16 + J1 to J9); `AN`, `GL` open |
| f-foundations-r48 | D | N1/N3/N4 proved-conditional; `Z_Q` open (a transcendence question, not a search problem) |
| f-foundations-r49 | E | Theorem D proved-conditional (H16, W); sign of `c3` at `F = 0` and later crossings open |

**What changed against the previous attempt.** (i) The needed averaging hypothesis is weakened: H_avg
is used only at `rho_inf = d`, and only at the apse times (Lemmas U, and section 1.3); the previous
"uniform-in-time" reading is withdrawn. (ii) The NOHIT collapse (Lemma N) removes the equality+`G > 0`
row and its caveat for the parent. (iii) The `F = 0` residual is identified with the sign of the
first rung `d_4` of `c3-p2-s1-l1`, via Prop D. (iv) Each open residual is given a precise
obstruction rather than a bare reduction: r44 needs the unverified source coefficient (9.1) and the
possibility that the `R^(-5/2)` coefficient vanishes too; r48 is a transcendence question about one
analytic function, not a search problem; r49's `F = 0` needs the sign of `c3` and LATER needs a
height bound at non-rational crossings. None of the residuals closes.
