# r2: the first return map is smooth and injective

Round 2 leaf, second pass. Serves J5 of
[h42-exact-reduced-return](h42-exact-reduced-return.md) and Z4 of
[h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md).
Kind: textbook. Program:
[r2-g3-first-return-smooth-injective.chem.py](r2-g3-first-return-smooth-injective.chem.py).

**Verdict: proved-conditional.** The lemma as posed is ill-posed for a
real-valued `sigma` (section 1, kept from the first pass). It is true for
the section that note 184 actually uses: the circle-valued outer angle
`theta = 0 (mod 2 pi)` of note 183 section 2. The first pass left four
items open (O1, O2, H1, the `2 pi` normalisation). This pass closes the
first three up to quoted dynamical bounds, and fixes the normalisation.

**The missing idea.** The rate of `theta` along the flow has an exact
kinematic form (section 3):

    theta' = H/R^2 - g.f' + e,

the outer angular rate, minus the turning rate of the frame `(f, g)`, plus
a remainder from the `V`-dependence of the high-order terms. The first term
is at least `K^2 (1 - A1)^2 / H^3`, of order `p^3`, at **every** point of
the band, not only on the section. The other two are relatively of order
`p^3` and smaller. So `theta' > 0` along the whole circuit. Then the lift of
`theta` is strictly increasing, and three things follow at once:

1. (b) holds: no earlier zero of `theta mod 2 pi` (this was O1);
2. (a) holds with explicit `T0`, `T1`, and the root is globally unique, so
   the compactness step of the first pass is not needed;
3. the backward first return time equals the forward one, so the inverse
   `Psi` is written down explicitly and `Psi o Phi = id` is checked directly
   (this was H1). Injectivity then needs no case argument, and `Phi` is a
   diffeomorphism onto its image with no inverse function theorem.

And `U` can be the whole section over a shrunk band, all inner longitudes
included (this reduces O2 to a quoted drift bound).

## Joins made by reading (no program checks these)

- **R1 (flow and symmetry).** `phi^t` is the smooth flow of the averaged
  Hamiltonian (1) of note 183 (read). `L` is conserved. The flow commutes
  with simultaneous rotation. `theta`, `H`, `L`, `E` are rotation invariant
  (built from `k`, `m`, `N`, which are equivariant). Note 183 s1 says every
  generator is rotation invariant (read; not rechecked).
- **R2 (definitions).** `h = Y x V`, `A = V x h / K - N`, `N = Y/R`,
  `B = |V|^2/2 - K/R`. Read in note 95 section 1 (lines 45 to 47). The identity
  `1/R = K (1 + A.N)/|h|^2` (note 95 line 112) is rechecked in the program.
- **R3 (velocity remainder).** In the chart of (1), `Y' = V + e_Y`, where
  `e_Y = (1/rho) d/dV (p^12 D + O(p^n))`. The other terms of (1) do not
  depend on `V` (`<Psi>` is a function of positions and inner elements).
  Used: `|e_Y| R / H <= 1/4` on the band. Note 183 s1 (read) says the `p^12`
  term costs `O(p^10)` in scaled outer position over a circuit of length
  `O(p^-3)`, which gives `|e_Y| = O(p^11)` and `|e_Y| R/H = O(p^10)`. Quoted,
  not rederived.
- **R4 (frame motion).** `|dk/dchi| <= C1 p^3`, `|dm/dchi| <= C2 p^5` on the
  band. Note 183 s2 (read): `ds/dchi = -2 a0 p^3 W (k.N) k x N + O(p^5)` and
  `dm/dchi = O(p^5)`. With `|s| >= 1/2` and `|dk| <= |ds|/|s|` this gives
  `C1 = 4 a0 (1 + A1) + o(1)`. Quoted. (Note 183 even gives `Omega = O(p^4)`,
  using the extra factor `c`; only the cruder `O(p^3)` is used here.)
- **R5 (band).** The band `B` is a compact region of the chart of (1) on
  which `|c| <= 1/2` (so `l >= 1/2` and the frame and the slice are defined),
  `|s| >= 1/2`, `|A| <= A1 < 1`, `H > 0`, `R > 0`. Note 183 s2 gives
  `c = sigma p + O(p^2)` and `|s| = I sqrt(1 - |b|^2)`, `|b| = O(p^2)`; the
  outer bound `|A| < 1` is in the band definition of note 183 s1. Read.
- **R6 (one circuit stays in the band).** There is a smaller band `B'`
  (each defining inequality of `B` with a fixed margin) such that one
  circuit from a point of `B'` stays in `B`, forward and backward. Quoted
  from note 184 s3 (slow variables move `O(p^3)` per circuit), as in h42
  J6 and J7. Not rechecked.
- **R7 (slice).** h42 J4: `N_sl = {L = l} cap D cap {theta_g = 0}` with
  `theta_g(R_b y) = theta_g(y) + b` on the open rotation-invariant `D`, and
  `B` lies in `D` (for the spin slice, `D = {|c| < 1}`). Quoted from h42,
  which proves it. I write `N_sl` to avoid a clash with `N = Y/R`, and the
  slice vector is not the frame vector `g`.

Textbook facts, named `sorry` in the program, not re-proved: the implicit
function theorem; the unique continuous lift of a path in the circle.

## Sources

- Note 183 sections 1 and 2: **read** in this worktree (the band, (1), the
  frame `k, m, c, l, f, g, i`, `N = x f + y g`, `dchi/dt = H/R^2`,
  `dtheta/dchi = 1 - Omega`, `Omega = g.df/dchi`, the spin rate).
- Note 184 section 3: **read** (the section `theta = 0`, "the return time is
  a transverse root", `p^3 omega -> Omega0(t) = K (rho/(2t))^(3/2)`, `p^2`
  times outer semimajor axis tends to `rho K/(2t)`).
- Note 95 section 1 (lines 40 to 115): **read** for the definitions of `h`, `A`, `B`.
- h42-exact-reduced-return: **read** (J4, J6, J7, section 1).
- No outside paper is used.

## 1. As posed, with a real `sigma`, the lemma is empty

Assume `f'(0) > 0` (true for `sigma = sin theta` at `theta = 0`, by section 3; with `f'(0) < 0` the
claim is not empty, e.g. `-sin theta` returns at `theta = pi`, a half circuit, not the section `theta = 0`).
Let `f(r) = sigma(phi^r x)` with `f(0) = 0`. If `f` has no zero in
`(0, T)` then `f > 0` there, so `f'(T) <= 0`, which contradicts `f'(T) >= kappa`.
(Program: `a_positive_rate_at_the_start_forbids_a_first_zero_with_positive_rate`.)
A real `sigma = sin theta` also vanishes at `theta = pi`, half a circuit
in, so (b) fails for it. The first pass fixed this with an oriented section
and counted only upward zeros. That fix stays valid. This pass uses the
cleaner reading: **`sigma` is the circle-valued `theta`**, and "`sigma = 0`"
means `theta = 0 mod 2 pi`. With that reading the lemma as posed is true on
the band, as shown below. On the band every zero is upward (section 3), so
the oriented section `S+` of the first pass equals `S` there.

## 2. Setting

`S = N_sl cap {H = E} cap {theta = 0 mod 2 pi}`, 6-dimensional (12 minus
3 for `L`, 1 each for `H`, `theta_g`, `theta`). It is an embedded submanifold
where `d theta` is independent of `dL`, `dH`, `d theta_g` there. This holds
on the band: `X_H` kills `dL` and `dH`, the rotation generator `X_J` kills
`dL` (along `n`), `dH` and `d theta` but has `d theta_g(X_J) = 1` (R1, R7), and
`d theta(X_H) = theta' > 0` (section 3). That `{L = l}` is a submanifold and
`N_sl` a slice is h42 J4 (R7). So `d theta` and `d theta_g` are independent of
each other and of `dL`, `dH` on `{L = l}`. Independence of the differentials, argued by hand (second-pass audit):
(i) the three components of `L` are the momentum map of the rotation action,
so their differentials are independent wherever the stabiliser is discrete.
On `B`, `|c| <= 1/2` means `k` and `m` are not parallel, and a rotation
fixing both is the identity, so the action is free there. (ii) If `dH` were a
combination `sum a_i dL_i` at a point, then `X_H = sum a_i X_{L_i}` there is a
rotation generator, which kills `d theta` (R1), contradicting `theta' > 0`.
(iii) A relation `c1 dtheta_g + c2 dtheta + (terms in dL, dH) = 0`: apply `X_J`
(kills `dL`, `dH`, `d theta`, and `d theta_g(X_J) = 1`) to get `c1 = 0`; then
apply `X_H` (kills `dL`, `dH`) to get `c2 theta' = 0`, so `c2 = 0`. Not a
program. This is J1 of the first pass.

Let `S' = S cap B'`. For `x` in `S'`, let `Theta(x, r)` be the continuous lift
of `r -> theta(phi^r x)` with `Theta(x, 0) = 0`. It is the integral of
`theta'` along the orbit, so it is smooth in `(x, r)` while the orbit stays
where `theta` is defined (path lifting; `sorry`).

## 3. The rate of `theta`, exactly, and its sign on the whole band

**Step 3.1 (angle in a turning frame).** `(f, g, m)` is an orthonormal moving
frame and `N = cos(theta) f + sin(theta) g` (note 183 s2: `N` is perpendicular
to `m = h/H` since `h = Y x V`). Then exactly

    theta' = (m x N).N' - g.f'.

Proof: write `f' = a g + b m` and `g' = -a f + e m` (orthonormality), so
`a = g.f'`. Expand `N'` and dot with `m x N = cos(theta) g - sin(theta) f`.
(Program: `angle_in_a_turning_frame`.)

**Step 3.2 (outer angular rate).** `(h x Y).V = |h|^2` and `(h x Y).Y = 0`.
So with `N = Y/R`, `m = h/H`, `Y' = V + e_Y` (R3):

    (m x N).N' = H/R^2 + (m x N).e_Y / R.

(Program: `outer_angular_rate_is_h_over_r_squared`.) This is `dchi/dt` of
note 183, exactly, plus the remainder `e = (m x N).e_Y/R`, `|e| <= |e_Y|/R`.

So `theta' = (H/R^2)(1 - Omega) + e`, where `Omega = g.f' / (H/R^2)` is note
183's `g.df/dchi`. This **derives** note 183's "`dtheta/dchi = 1 - Omega` up to
errors from the final two terms of (1)", and names the error.

**Step 3.3 (the outer rate is bounded below).** `K R (1 + A.N) = |h|^2`
exactly (program: `osculating_conic_radius`, from R2). With `W = 1 + A.N >= 1 - A1`:

    H/R^2 >= K^2 (1 - A1)^2 / H^3 > 0.

(Program: `turning_rate_lower_bound_from_the_conic`.) On the band `H = sqrt(K)/p + O(1)`,
so this is `sqrt(K) p^3 (1 - A1)^2 (1 + O(p))`.

**Step 3.4 (the frame turns slowly).** `f = (k - c m)/l` and `g.f = g.m = 0`
give `g.f' = (g.k' - c g.m')/l`. With `|c| <= 1/2`, `l >= 1/2` (R5):
`|Omega| <= 2 |dk/dchi| + |dm/dchi| <= 2 C1 p^3 + C2 p^5` (R4).
(Programs: `frame_turning_through_spin_and_orbit_normal`,
`quoted_sizes_make_the_turning_small`.) So `|Omega| <= 1/2` once
`C1 p^3 <= 1/8` and `C2 p^5 <= 1/4`.

**Step 3.5 (sign).** With `w = H/R^2`, `|Omega| <= 1/2`, `|e| <= w/4` (R3):

    w/4 <= theta' <= 7w/4     at every point of B.

(Program: `rate_stays_positive`.) Hence on `B`

    kappa_min := K^2 (1 - A1)^2 / (4 Hmax^3)  <=  theta'  <=  kappa_max := 7 K^2 (1 + A1)^2 / (4 Hmin^3),

the upper bound from `W <= 1 + A1` in the same way. Both are of order `p^3`.

This answers the task's "check the sign and size of kappa": positive,
order `p^3` in physical time, for every point of the band.

## 4. The first return: (a) and (b) both hold, with no compactness step

Let `x` be in `S'`. By R6 the orbit stays in `B` for one circuit, so
`Theta(x, .)` has derivative in `[kappa_min, kappa_max]` there.

- `Theta(x, .)` is strictly increasing, so it takes the value `2 pi` at exactly
  one time `T(x)`. Every zero of `theta mod 2 pi` along the orbit is a time
  where `Theta` is in `2 pi Z`. For `0 < r < T(x)`, `0 < Theta(x, r) < 2 pi`
  (program: `monotone_lift_has_no_earlier_crossing`). That is (b).
- `2 pi / kappa_max <= T(x) <= 2 pi / kappa_min` (program: `return_time_bounds`).
  The rate at `T(x)` is at least `kappa_min`. For (a) with **one** window
  `[T0, T1]` for all `x`, take `T0 = inf T`, `T1 = sup T` over `U`. The next
  zero after `T(x)` is at lift `4 pi`, one more full circuit later, at time
  at least `T(x) + T0'`, where `T0'` is the least circuit time from points
  of `B`. So (a) holds if `T1 < T0 + T0'`, roughly `sup T < 2 inf T`. The crude
  rate bounds do not give this (`kappa_max/kappa_min` is about
  `((1 + A1)/(1 - A1))^2`, which may exceed 2), but the circuit time is nearly
  the outer Kepler period, `2 pi Omega0(t)/p^3 (1 + o(1))` (section 7), which
  does not depend on where on the ellipse the circuit starts. So (a) with one
  window holds on any sub-band where `(t1/t0)^(3/2) < 2` with room, for small
  `p`. This needs the `o(1)` of note 184 s3 (quoted). **Nothing below uses the
  fixed window.** What is used is pointwise: `T(x)` is the unique time with
  `Theta(x, T) = 2 pi`, the first return.
- `T` is smooth: `G(x, r) = Theta(x, r) - 2 pi` is smooth with `G_r >= kappa_min > 0`,
  and its root in `r` is globally unique, so the implicit function theorem
  gives a smooth local root that **is** `T` (no compactness argument).
  (`sorry`: implicit function theorem.)

So `tau = T` is smooth on `S'`, and `Phi~(x) = phi^{T(x)} x` is smooth with
`theta(Phi~ x) = 0`, `H`, `L` unchanged, and `Phi~ x` in `B` (R6), hence in `D`
(R7). Put `a(x) = theta_g(Phi~ x)` (h42 shows `a` has the smooth real lift `psi^`,
which is not needed here) and `Phi(x) = R_{-a(x)} Phi~(x)`. As in the first
pass, `Phi(x)` is in `S` and `Phi` is smooth into `S`.

## 5. The inverse, written down (closes H1)

For `z` in `S` with backward circuit in `B` (true on `Phi(S')` by R6, and on
all of `S cap B'` by R6 backward), let `s(z) > 0` be the unique time with
backward lift `Theta(z, -s) = -2 pi`. It is smooth by the same argument.
Put `w(z) = phi^{-s(z)} z` and

    Psi(z) = R_{-theta_g(w(z))} w(z).

**Claim.** `Psi(Phi(x)) = x` for `x` in `S'`.

*Proof.* Let `z = Phi(x) = R_{-a} phi^T x`, `T = T(x)`. Since the flow commutes
with rotation and `theta` is rotation invariant (R1),
`phi^{-r} z = R_{-a} phi^{T - r} x` and `Theta(z, -r) = Theta(x, T - r) - 2 pi`.
This equals `-2 pi` only when `Theta(x, T - r) = 0`, that is (strict
monotonicity, `Theta(x, 0) = 0`) only when `r = T`
(program: `backward_lift_reaches_minus_two_pi_only_at_T`). So `s(z) = T(x)`
and `w(z) = R_{-a} x`. By R7, `theta_g(w) = theta_g(x) - a = -a`, since `x` is
on `N_sl`. So `Psi(z) = R_a R_{-a} x = x`
(program: `inverse_rotation_bookkeeping`). QED.

The same computation with time reversed gives `Phi(Psi(z)) = z` for every `z`
with backward circuit in `B` and `Psi(z)` in `S'`.

**Consequences.**

- `Phi` is injective on `S'`: it has a left inverse. No case argument.
- `Phi` is a diffeomorphism from `S'` onto `Phi(S')`, with smooth inverse
  `Psi`. `Phi(S')` is open in `S`, being the preimage of the open `S'`
  under the continuous `Psi` (restricted to points whose backward circuit
  is in `B`, an open condition). No inverse function theorem is used.

This replaces sections 5 and 6 of the first pass. Their argument (both
backward first-crossing times are equal, then the slice fixes the angle)
was right. It is now one line, because the backward first crossing is
pinned by the lift.

## 6. O2: how much of the cylinder `U` covers

Take `U = S'`, the whole section over `B'`. Nothing in sections 3 to 5
depends on the inner longitude `lambda`, or on the position on the outer
ellipse: the bounds hold at every point of `B`. In the section chart
`(lambda, t, z)` of note 184 s3, `B'` contains `S^1 x [t0', t1'] x {|z| <= r'}`
whenever the band inequalities hold there with the margin of R6. So `Phi` is a
smooth embedding of the full band cylinder, every `lambda` included.

This is all a return map can give. The extension of `G` to a homeomorphism of
the whole `R x S^1` (Z4) is not a property of `Phi`; it is the topological leaf
[r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md), whose
input is the embedded band annulus that
[r2-g3-graph-map-embeds-band](r2-g3-graph-map-embeds-band.md) builds from
this leaf. So O2 reduces to R6 for the chart box, plus those two leaves.

## 7. The `2 pi` normalisation

- In the clock `chi` (`dchi/dt = H/R^2`), one circuit is
  `Delta chi = 2 pi (1 + O(p^3))`, since `dtheta/dchi = 1 - Omega + e/w`.
  In secular time `tau = a0 p^3 chi` it is `Delta = 2 pi a0 p^3`, which is
  exactly the divisor `D0` of note 183 s2 uses.
- In physical time, to leading order, `H/R^2 = sqrt(K) p^3 W^2`
  (program: `leading_rate_is_root_k_p_cubed_w_squared`, from `Q p^2 = 1`,
  `H^2 = K Q`, `R = Q/W`). So the instantaneous rate varies around the
  ellipse between `sqrt(K) p^3 (1 - |A|)^2` and `sqrt(K) p^3 (1 + |A|)^2`.
  The mean rate is `2 pi / T` with `T = 2 pi a_out^(3/2)/sqrt(K)` (Kepler period,
  physical time).
- The inner period is `2 pi` (`I = 1 + O(p^2)`, unit parameter). So one circuit
  is `omega = T/(2 pi)` inner turns, and with `p^2 a_out -> rho K/(2t)` (note 184 s3,
  read): `p^3 omega -> K (rho/(2t))^(3/2) = Omega0(t)`
  (program: `one_circuit_in_inner_turns_is_omega0_over_p_cubed`, squared form).
  This agrees with note 184. So `kappa` (physical time) is `~ p^3`, the return
  time is `2 pi Omega0(t) / p^3` in physical time, and `Omega0(t)/p^3` in inner turns.

These leading-order formulas carry `O(p)` relative errors (from
`H = sqrt(K)/p + O(1)`) and are not used in sections 3 to 6, which use only
the exact lower bound of Step 3.3.

## 8. What is shown, and what remains

Shown by hand, with program checks of every algebraic step, given R1 to R7
and the two textbook facts:

1. As posed with real `sigma`: empty (section 1). As posed with
   circle-valued `sigma = theta`: (b) is true on the band, and the first
   return is unique pointwise. (a) with one fixed window `[T0, T1]` holds on
   sub-bands where the outer period varies by less than a factor 2; it is
   not needed downstream (section 4).
2. `theta' >= kappa_min > 0` on the whole band (section 3). This was O1.
3. `T` smooth, `Phi~`, `Phi` smooth into `S` (section 4).
4. `Psi o Phi = id`, `Phi o Psi = id`: `Phi` is injective and a diffeomorphism
   onto an open subset of `S` (section 5). This was H1.
5. `U` is the full band cylinder (section 6). O2 reduces to R6 and to the
   topological leaves.
6. Normalisation fixed (section 7).

Strictly smaller open statements (the sublemmas):

- **R3**: `|e_Y| R/H <= 1/4` on `B` in the chart of (1). It needs a
  `V`-derivative bound on `p^12 D + O(p^n)`, one derivative, quoted as
  `O(p^10)` relative.
- **R4**: `|dk/dchi| <= C1 p^3`, `|dm/dchi| <= C2 p^5` on `B`. Quoted from the
  spin rate in note 183 s2.
- **R6**: one circuit (forward and backward) from `B'` stays in `B`.
- The transversality in section 2 (`S` is a 6-manifold) uses R7 and section 3
  only; I did not write the independence of the four differentials as a
  program.

None of these is about the return map itself. The return map part of the
lemma is closed given them.

## Check

```
uv run chemlean three_bodies/leaves/r2-g3-first-return-smooth-injective.chem.py
uv run chemlean --sorries three_bodies/leaves/r2-g3-first-return-smooth-injective.chem.py
```

Result: "not finished (15 theorems; resting 1 on sorry, 14 on assumptions)".
`--sorries` lists four, all in the summary theorem: the implicit function
theorem; path lifting in the circle; R3 with R4 (quoted from note 183); R6
(quoted from note 184 and h42). No float run is used. Not run: ruff, the
test suite, `--sorries` on `general_theorem.chem.py` (this leaf is not
linked from it, and the task said not to run the first two).
