# b4-f-foundations-euler-clearance-and-u1: the Euler clearance and U1 lemma

Node F3 (D-to-Q interface), kind new-math. Covers residual IDs
`f-foundations-r28`, `f-foundations-r31`, `f-foundations-r32`, `f-foundations-r33`.

**Status: proved-conditional.** Nothing here is an open question: every step is either checked by
the program, shown on paper here, or a named standard fact (a textbook theorem, or a result
proved conditionally in a sibling leaf and read here). The leaf is **not** strictly closed — it
carries named `sorry`s for those standard facts and one read join. Parts (b), (c), (d) are as
before. **Part (a) has been re-proved by a different route.** The previous version reduced it to
the planar statements U1 and U2, of which U2 (departure with small spin) was open. Part (a) needs neither:
on the collinear slice the departing orbits are exactly the ones that end in a binary collision,
by the collinear `E = 0` dichotomy that the sibling leaf `b4-f-foundations-e0-gate-and-u2` proves
conditionally (Corollary D there). So part (a) now rests on the sibling's collinear dichotomy,
which is itself **proved-conditional** (the sibling's hand joins J1-J6 and its one named `sorry`
for the pair-energy limit pass to part (a) through C0), and the open U2 is removed
from this leaf. The one genuinely open residual of the whole Euler-clearance question is
r35 = U2, which belongs to that sibling leaf and is only reachable through the (unnecessary)
planar route.

Program: [b4-f-foundations-euler-clearance-and-u1.chem.py](b4-f-foundations-euler-clearance-and-u1.chem.py).
`uv run chemlean` passes: 51 theorems, 11 resting on `sorry`, 13 on assumptions, "not finished".
`--sorries` lists the 8 steps named in section 8 (one of them, `departure_with_small_spin`, is
used only by the recorded alternate route).

## Sources and read status

| Source | Status |
| --- | --- |
| `b4-f-foundations-e0-gate-and-u2` (this repo) | **Read in full** (`.md` and `.chem.py`). Supplies the collinear `E=0` dichotomy, its collision end, and Corollary D used by part (a); also the planar U2 residual (r35). |
| `f3-cp-structure` (this repo) | **Read in full.** Supplies D3 (Parts B, C); not re-run. |
| `f3-no-open-clearance-near-euler-cp` (this repo) | **Read in full.** Supplies the part (a) statement and the Kepler bracket. |
| `r2-g7-f3-rational-euler-homothetic-starts` (this repo) | **Read in full.** Supplies part (b) and its two ODE steps. |
| `r2-g7-f3-U1-hessian-index-euler` (this repo) | **Read in full.** Supplies part (c) and the Hessian signs. |
| `r2-g7-f3-U1-stable-set-nowhere-dense` (this repo) | **Read in full.** Supplies part (d) and its four steps. |
| McGehee, *Invent. Math.* 27 (1974); Marchal and Saari (1976); Fenichel (1971); Hirsch, Pugh, Shub; Moeckel; Moulton (1910) | Named. **NOT read.** Nothing proved here rests on them; they name standard or open statements. |
| Kepler two-body pericentre formulas | Standard, used as the hand join A1. |

I read the six repo leaves above, the `g7-f3` table of `ROUND2.md`, `LEAF_B.md`, `CONTINUE.md`,
and the language spec. I read no external paper.

## The statement

Fix `G = 1`, masses `m_i > 0`, a hit/clearance distance `d > 0`. Write `U = sum_{i<j} m_i m_j / r_ij`,
`I = sum_i m_i |x_i|^2`, `U~ = U sqrt(I)`, `lam = U / I`.

**(a) No open clearance near the Euler CP orbit.** Let `x` be a state on the expanding homothetic
orbit of the collinear Euler CC at `E = 0`, `L = 0`. Then every neighbourhood of `x` in
`{E = 0, L = 0}` contains a state whose orbit has a pair at distance at most `d` at a finite time.
Hence no open set containing `x` certifies "no distance is at most `d` for all time", and no
interval certificate with positive margin around a rational `x` proves clearance.

**(b) Rational Euler homothetic starts.** Let `(X, V)` be rational, centred, `X` a collinear CC,
`V = mu X` with rational `mu > 0`, and `E = 0`. Then `(X, V)` is an expanding Euler homothetic
start. Its true motion is `x_i(t) = S(t) a_i` with `S(0) = s > 0`, `S'(0) = mu s`,
`S'' = -kappa / S^2`, and the radial speed `S'` is positive for all `t >= 0`. Every pair distance
rises, `r_ij(t) = r_ij(0) (1 + (3/2) mu t)^(2/3)`, so "no distance is at most `d` for all
`t >= 0`" holds iff `min_{ij} r_ij(0) > d`. For the normalised Euler shape this is
`s min(1, rho) > d`. The recognizer is exact rational arithmetic.

**(c) Morse index one.** At a collinear CC the Hessian of `U~` on the shape sphere
`{I = 1}/SO(2)` (mass metric) is diagonal in the longitudinal and transverse directions, with
longitudinal eigenvalue `2 mu3 + lam > 0` and transverse eigenvalue `lam - mu3 < 0`, where
`mu3 > lam > 0` is the third eigenvalue of `N = M^-1 L`. So the Hessian is nondegenerate with
one negative and one positive eigenvalue: **Morse index 1**. Equal masses, `I = 1`: eigenvalues
`29 sqrt 2 / 2` and `-7 sqrt 2 / 2`.

**(d) Empty interior of the stable set.** Let `W_E` be the set of `E = 0` states with no collision
on `[0, inf)`, all `r_ij -> infinity`, and `r_ij / rho` tending to the Euler distance ratios. In
each of `S = {E = 0}`, `S_0 = {E = 0, L = 0}` and `S_c = {E = 0, collinear}`, `W_E` is contained
in a countable union of embedded submanifolds of codimension 1 (in that space), hence
Lebesgue-null with empty interior. Equivalently its complement is dense.

## Part (a): proof by the collinear route

The point `x` is collinear (its configuration and velocity lie on one line: the Euler shape is
collinear and the homothetic velocity is radial). Write `C` for the collinear slice, the states
of `{E = 0}` whose configuration and velocity are collinear.

**Step 1 (C0, read join; proved conditionally in the sibling leaf).** The sibling leaf proves
the collinear `E = 0` dichotomy and its collision end:

* (C5) the collinear `E = 0` flow is a planar flow in `(theta, w)`; `e* = (theta*, 0)` (the Euler
  point) is a hyperbolic saddle;
* (C10) every collinear `E = 0` orbit with `r' > 0` off the stable set `W^s_E` enters a monotone
  branch and reaches a **binary collision of an adjacent pair at a finite time**;
* (C12, Corollary D) the set of such orbits is open and accumulates at every point of `W^s_E`, in
  particular at `x`.

So: let `V` be a neighbourhood of `x` in `{E = 0, L = 0}`; write `V = W ∩ {E = 0, L = 0}` for
some open `W` in `{E = 0}`. By the sibling's Corollary D applied to `W`, there is a collinear
state `y_0 in W ∩ C`, off `W^s_E`; its orbit has an adjacent pair, say `(2,3)`, with `r_23 -> 0` as
`t -> t_c < infinity`, and the full flow is smooth on `[0, t_c)`. Choose `t' < t_c` with
`r_23(y_0, t') < d`. (These are exactly Corollary D and its proof in the sibling leaf, read here,
not re-run.)

**Step 2 (the saddle direction, checked).** Why the branch exists, as the sibling derives it:
convexity of `U~` on the collinear circle gives `k = U~''(theta*) > 0`, so the linearisation at
`e*` is `theta' = w`, `w' = k theta - (v*/2) w` with `v* = sqrt(2 U~(theta*)) > 0`. The polynomial
`p(x) = x^2 + (v*/2) x - k` has `p(0) = -k < 0` and discriminant `(v*/2)^2 + 4k > 0`: two real
roots of opposite sign, one unstable direction. This is
`euler_point_is_a_hyperbolic_saddle_on_the_collinear_circle`, checked. The global branch-to-
collision statement (Step 1) is the sibling's, and is the read join C0.

**Step 3 (continuity).** The map `y -> (state of y's orbit at time t')` is continuous at `y_0` on
the open set of states with no collision on `[0, t']` (the flow of a smooth vector field). Since
`r_23(y_0, t') < d`, there is an open ball `O` of that set around `y_0`, inside `W`, on which
`r_23(., t') < d`; in particular `O ∩ C != empty` and every state of `O` comes within `d`. (This
is the standard continuity-of-the-flow join; the sibling uses it as Corollary D's last line.)

**Step 4 (the slice).** A collinear state has `L = sum m_i (x_i x v_i) = 0`, because every cross
product of parallel planar vectors vanishes (`collinear_state_has_zero_angular_momentum`, checked
on an exact instance). So `O ∩ C ⊂ W ∩ {E = 0, L = 0} = V`.

**Conclusion.** `O ∩ C` is nonempty, lies in `V`, and lies in `{E = 0, L = 0}`; every state of it
comes within `d`. Since `V` was an arbitrary neighbourhood of `x`, every neighbourhood of `x` in
`{E = 0, L = 0}` contains such a state. Hence no open set at `x` certifies "never within `d`".
This is `no_open_clearance_near_euler_cp`. **It uses neither U1 nor U2.**

**Why U2 is not needed here.** U2 was needed only for the planar route, where a nearby non-stable
orbit is claimed to depart with a *bound pair of small spin*. On the collinear slice the pair
spin is `c = 0` exactly, and the departure is a *collision*, which is the strongest form of
coming within `d`; the small-spin transfer over a pericentre passage (the content of U2) is then a
detour. The coincidence `{L = 0} ⊇ {collinear}` is what lets the collinear route settle the
`L = 0` statement: a `{E = 0, L = 0}`-neighbourhood contains collinear states, and those are the
ones whose fate the dichotomy decides.

**The alternate planar route, recorded (not used).** U1 (part (d)) makes the Euler-tending set
have empty interior in `{E = 0, L = 0}`, so every neighbourhood of `x` contains a state `y`
outside it; U2 gives such a `y` a bound pair with `c^2 < mu d` and a tide below the margin; the
Kepler bracket `c^2/(2 mu) < q <= c^2/mu` (`pericentre_upper_bound_c2_over_mu`,
`small_spin_forces_pericentre_within_d`, `pericentre_within_d_under_small_tide`, all checked)
closes it. This route is `no_open_clearance_near_euler_cp_by_u1_and_u2`; it needs the OPEN U2, the
sibling's r35. It is kept only so the two routes can be compared; the primary theorem above does
not call it.

## Part (b): proof

**Scaling (B1).** Put `x_i(t) = S(t) a_i`, `S > 0`. Distances are `|x_j - x_i| = S |a_j - a_i|`,
so the pull on `i` is `S^{-2}` times the pull of `a`, and the acceleration is `S'' a_i`. Newton's
equations hold iff `S'' a_i = S^{-2} pull_i(a)`. Since at least two `a_i` are nonzero, this forces
`pull_i(a) = -kappa a_i` for one `kappa` (so `a` is a CC) and `S'' = -kappa / S^2`. The "if"
direction is pure scaling and is checked (`homothetic_ansatz_solves_newton_given_a_cc`). The
converse (a homothetic solution forces a CC) is the hand join B1. By Picard-Lindelof the solution
from `(s a, lambda a)` is unique on the open set where distances are positive; the scaled curve is
a solution and stays there while `S` is finite and positive, so it is the true motion for all
`t >= 0` (energy keeps `S` growing). This is B1.

**Positive radial speed (B2).** With `E = 0`, `(S'^2 / 2 - kappa / S)' = S'(S'' + kappa / S^2) = 0`,
so `S'^2 = 2 kappa / S > 0`. Thus `S'` never vanishes; `S'(0) = lambda > 0` and `S'` is
continuous, so `S' > 0` for all `t >= 0`. The algebra `S'^2 = 2 kappa / S > 0` is checked
(`radial_speed_never_vanishes_given_energy_zero`); continuity is B2.

**Closed form; clearance.** `y = S^(3/2)` has `y' = (3/2) sqrt(2 kappa)`, so
`S(t)^(3/2) = s^(3/2)(1 + (3/2) mu t)` with `mu = lambda / s`, and
`r_ij(t) = r_ij(0)(1 + (3/2) mu t)^(2/3)`. Program: `radial_identity_on_the_closed_form` shows
`S'^2 S = s^3 mu^2` is constant. Since `S(t) > s` for `t > 0`, every distance rises and the
minimum over all time is at `t = 0`. Hence clearance for distance `d` holds iff
`min_{ij} r_ij(0) > d`; for the normalised Euler shape this is `s min(1, rho) > d`. Program:
`clearance_distance_is_starting_distance_times_s_over_s0`,
`clearance_holds_iff_starting_gap_exceeds_d`.

**Recognizer.** Given rational `(X, V)`: check centred, `X` is a CC (exact rational pull test),
`V = mu X` with rational `mu > 0`, and `E = 0` (exact rational energy). Program:
`equal_masses_collinear_shape_is_a_central_configuration_with_kappa_5_over_4`,
`equal_masses_start_s_equals_10_over_q2_v_equals_q_over_2_has_energy_zero`,
`equal_masses_starts_are_recognised_for_many_q`,
`wrong_speed_or_wrong_scale_is_not_recognised`. The equal-mass start is `s = 10/q^2`,
`v = (q/2)(-1, 0, 1)`, exact for every rational `q`.

Part (b) is proved-conditional on B1 and B2, both standard ODE facts shown above.

## Part (c): proof

Hand joins J1 to J6 are the standard calculus and linear algebra below; the algebra is checked.

- J1 (hand). At a critical point the Hessian of `U~` on `{I = 1, centre 0}` is `D^2 U + lam M` on
  tangent vectors, `lam = U / I`. The rotation direction `Jq` is in the kernel, and the quotient
  by rotation does not change the form on the horizontal space.
- J2 (hand). The planar Hessian of `1/|d|` at `d = (dx, 0)` is `diag(2, -1) / |dx|^3`, so for
  `v = (u, y)`, `D^2 U(v, v) = 2 u.Lu - y.Ly`.
- Set-up (checked). With `N = M^-1 L` (the weighted Laplacian over the mass matrix), `N x = lam x`
  at a CC and `lam = U / I > 0`; the matrix-tree identities `det N = 0`, `e2(N) = D` hold
  (`determinant_vanishes`, `second_symmetric_function_is_D`, `row_sums_vanish`,
  `euler_relations_for_x`).
- J3 (hand). Both horizontal directions are the third eigenvector `y3` of `N`, so the Hessian is
  diagonal with longitudinal `(2 mu3 + lam)|y3|^2` and transverse `(lam - mu3)|y3|^2`.
- J4 and the sign (checked). `lam mu3 = D = e2(N)` and `D > A B`, while at a CC `lam = A = B`. The
  key identity and inequality are `D - A B = num / (a^5 b^5 (a+b)^4)` with `num` four squares plus
  positive terms (`gap_is_the_polynomial`, `num_splits`, `rest_is_positive`, `gap_is_positive`). So
  `lam mu3 > lam^2`, giving `mu3 > lam`.
- Conclusion (checked). `2 mu3 + lam > 0` and `lam - mu3 < 0`, and their product is `< 0`, so the
  2x2 Hessian is nondegenerate with one positive and one negative eigenvalue: index 1
  (`hessian_is_a_nondegenerate_saddle`).
- Equal masses (checked). `lam = 5 r / 2`, `mu3 = 6 r` with `r = sqrt 2`, so the eigenvalues are
  `29 r / 2` and `-7 r / 2` (`equal_mass_morse_values`).
- J5, J6 (hand). Passing from `{I = 1}` to the shape sphere does not change the Hessian on the
  horizontal space (J5). The collinear-arc uniqueness of the Euler CC is J6; it is used only for
  the "strict minimum on the arc" remark, not for the index.

Part (c) is proved-conditional on J1, J2, J3, J5, J6, standard calculus and linear algebra.

**Independent check (evidence, not proof).** I re-derived the two eigenvalues by a direct
finite-difference second variation of `U~` on the normalised curve through the Euler point,
longitudinal and bending, for equal masses `I = 1`: `20.5061... = 29 sqrt2/2` and
`-4.9497... = -7 sqrt2/2`, matching the program. I also re-checked the identity
`D - A B = num/(a^5 b^5 (a+b)^4)`, the SOS split, and `D - A B > 0` on 2000 random rational
`(a, b, m1, m2, m3)` and on 3000 more for the sign: all held. A float or random run is evidence
only; the proof is the checked algebra above.

## Part (d): proof

**Reduced flow (hand).** Write `r = |x|`, `s = x / r`, `v = r^(1/2) x'`, `nu = <s, v>`,
`w = v - nu s`, `d tau = r^(-3/2) dt`. Then

    s-dot = v - <s, v> s,      v-dot = (<s, v>/2) v + grad U(s),             (R)

with `|s| = 1` and `E~ = |v|^2/2 - U(s)` invariant (`dE~/dtau = nu E~`, checked as the scalar
identity `energy_zero_is_invariant`). The flow of `(s, v)` does not involve `r`, and `{E~ = 0}`
has dimension 6 in the plane.

**Equilibria.** `w = 0` and `grad U(s) = -U(s) s`: exactly the CC equation. So the equilibria with
`nu > 0` are one circle `N*` per Euler class, with `nu*^2 = 2 U(s*)`.

**Linearisation.** Perturbing `p* = (s*, nu* s*)`, with `omega = eta - nu* sigma`, gives

    sigma-dot = omega,   omega-dot = -(nu*/2) omega + Q sigma,   Q = Hess_S U(s*).   (Lin)

In a `Q`-eigenvector with eigenvalue `h` the block is `[[0, 1], [h, -nu*/2]]`, characteristic
polynomial `p(x) = x^2 + (nu*/2) x - h` (`block_characteristic_polynomial`). The eigenvalues of
`Q` are `0` (rotation), `2 mu3 + lam > 0` (line), `lam - mu3 < 0` (bend), by part (c). So:
`h > 0` gives exactly one positive root (`positive_h_gives_exactly_one_positive_root`,
`other_root_is_minus_a_minus_r`); `h < 0` gives two roots with real part `< 0`
(`negative_h_gives_two_stable_roots`); `h = 0` gives a simple zero `0` and stable `-nu*/2`
(`rotation_block_has_simple_zero`). The zero is exactly the tangent of `N*`; an eigenvector with
nonzero root is transverse to `N*` (`unstable_direction_is_transverse`). Hence `N*` is a compact
normally hyperbolic manifold of equilibria with one unstable direction.

**Stable set (D1, D2).** (The labels `H1`, `H3` here are `f3-cp-structure`'s textbook facts, not
the polar-band subtree `H1`, `H3` of `LEAF_B.md`; nothing here depends on that subtree.) D1
(`H1`, `sorry`): for a compact normally hyperbolic manifold `N*` of
equilibria, the points whose forward orbit converges to `N*` form an injectively immersed
`C^infinity` submanifold of dimension `dim N* + n_s = 1 + 4 = 5`, a countable union of
`Phi^{-n}(W^s_loc)`. D2 (`H3`, `sorry`): a countable union of embedded `C^1` codimension-one pieces
is null with empty interior; the product with `(0, infinity)` stays null (Fubini). So `W^s(N*)`
has codimension 1 in `X` (dim 6), and empty interior.

**Convergence (D3, `sorry`, read in repo).** A CP orbit with Euler limit shape has
`(s, w, nu) -> N* x {0, nu*}` in the reduced flow; this is Part B and the "Inside" step of Part C
of `f3-cp-structure`. Hence `W_E` lies inside `W^s(N*) x (0, infinity)`, a set with empty
interior, so `W_E` has empty interior.

**Slices (D4, `sorry`, by hand).** `L = 0` iff `<s, J w> = 0`. `Y = X cap {<s, J w> = 0}` is a
submanifold of dimension 5 (the derivative of `<s, J w>` is nonzero at `w = 0`, since the allowed
`delta w = eps J s` changes it), it is invariant, and `N*` lies in it. On `Y` the roots are one
zero, one unstable, three stable, so `W^s_Y` has dimension `1 + 3 = 4`, codimension 1 in `Y`. The
collinear slice is the fixed set of the reflection `y -> -y`; on it `N*` is two isolated points,
the linearisation is the line block with one positive and one negative root (a hyperbolic saddle),
and `W^s` is a countable union of arcs, null in `S_c`. The dimension counts are checked
(`codimension_one_everywhere`): plane 6, `L = 0` slice 5, collinear 2, spatial 10; codimension one
in each.

**Spatial remark.** Not asked and not proved; the count gives codimension one but the two bending
Hessian values being equal to the planar one is a hand claim not shown.

Part (d) is proved-conditional on D1 (`f3-cp-structure`'s H1, quoted not read), D2
(`f3-cp-structure`'s H3, recalled), D3 (read in repo,
not re-run) and D4 (by hand), plus the hand derivation of (R) and (Lin).

## What is joined, and how

- A1. The Kepler pericentre equation and "`q` is the smaller root". Standard (alternate route).
- A2 (new). The collinear `E = 0` dichotomy and its collision end: C0, proved conditionally in the
  sibling leaf `b4-f-foundations-e0-gate-and-u2` (C5, C10, C12, Corollary D), read here, not re-run.
  **Convexity** `U~''(theta*) > 0` is the sibling's hand join J9 there; used here inside C0. C0
  itself is conditional on that sibling's hand joins J1-J6 and its pair-energy `sorry`.
- A3. U2 (departure with small spin): the sibling leaf's open residual r35. Used only by the
  recorded alternate route; the primary part (a) does not need it.
- B1, B2. The homothetic scaling converse with Picard-Lindelof, and the sign of `S'` by continuity.
  Standard ODE; shown in words in part (b).
- C1 to C6. The calculus and linear-algebra steps J1 to J6 of part (c).
- D1. H1 stable manifold theorem (`f3-cp-structure`'s textbook fact, not the polar-band subtree
  `H1` of `LEAF_B.md`). Quoted, not read.
- D2. H3 countable null union (`f3-cp-structure`'s textbook fact, not the polar-band subtree `H3`
  of `LEAF_B.md`). Recalled, not looked up.
- D3. Convergence of the CP orbit in the reduced flow. Read in the repo, not re-run.
- D4. Invariance and submanifold structure of the two slices. Hand.
- The reduced flow (R) and its linearisation (Lin). Derived by hand in part (d).
- Continuity of the flow map (part (a) Step 3, and the sibling's Corollary D). Standard.

## The named `sorry`s (exactly what `--sorries` lists)

1. `collinear_e0_dichotomy_ends_in_a_binary_collision` (C0; proved conditionally in the sibling
   leaf, read).
2. `departure_with_small_spin` (A3 = U2, r35; **open**, used only by the alternate route).
3. `homothetic_motion_is_the_true_motion` (B1; standard).
4. `radial_speed_stays_positive` (B2; standard).
5. `cp_euler_orbit_converges_in_reduced_flow` (D3; read).
6. `normally_hyperbolic_stable_manifold` (D1, `f3-cp-structure`'s H1; textbook).
7. `countable_union_of_codim_one_pieces_is_null` (D2, `f3-cp-structure`'s H3; textbook).
8. `slices_are_invariant_manifolds_with_the_same_equilibrium` (D4; hand).

The composite theorems `no_open_clearance_near_euler_cp` (part a) and
`u1_stable_set_has_empty_interior` (part d) are marked "not finished" because they rest on these.
**No step of the primary part (a) is open**: of the list, only item 2 is open, and it is used only
by the secondary theorem `no_open_clearance_near_euler_cp_by_u1_and_u2`. Item 1 (C0) is a
proved-conditional repo result: it rests on the sibling leaf's hand joins J1-J6 and its pair-energy
`sorry`. Items 3 and 4 are standard ODE facts, item 5 is read in the repo, items 6 and 7 are
textbook theorems, and item 8 is shown by hand.

## Interface with the sibling leaves

- **Part (a) uses `b4-f-foundations-e0-gate-and-u2`, Part C** (its C5, C10, C12 and Corollary D).
  That leaf proves the collinear dichotomy conditionally (on its hand joins J1-J6 and its
  pair-energy `sorry`); this leaf reads it and uses it. The one open item of
  that leaf that the *alternate* part (a) route would need is U2 (its r35; U2b reach-the-state and
  U2c small-L-to-small-spin). Part (a) no longer needs U2.
- **Parts (c) and (d) supply P1 of that leaf.** Its planar slab leaves P1 (Hessian index, one
  unstable direction, codimension-one stable set) open. Part (c) is exactly the Hessian sign
  pattern; part (d) is the one unstable direction and codimension-one stable set (conditional on
  D1 to D4). So P1 is met by this leaf up to the same textbook facts. Its P2 (lambda-lemma exit)
  and P3 (higher Euler CC) stay open there.
- **The two no-open-clearance routes agree.** The sibling's Corollary D (collinear, no U2, no
  Kepler) and this leaf's primary theorem are the same statement; the route recorded here is that
  Corollary D, written in the `{E = 0, L = 0}` terms of the parent lemma. The planar U1+U2 route
  (this leaf's alternate theorem) reaches the same conclusion but needs the open U2.

## Residuals against the four source IDs

| ID | Part | State after this leaf |
| --- | --- | --- |
| `f-foundations-r28` | (a) | **Proved-conditional**, collinear route: rests on the sibling's proved-conditional collinear dichotomy C0 (+ standard continuity), NOT on U2. The earlier reduction to U1+U2 is retained only as an alternate route. |
| `f-foundations-r31` | (b) | **Proved-conditional** on B1, B2 (standard ODE, shown in words). |
| `f-foundations-r32` | (c) | **Proved-conditional** on the calculus hand joins J1 to J6; eigenvalues re-derived by an independent second variation. |
| `f-foundations-r33` | (d) | **Proved-conditional** on D1 (`f3-cp-structure`'s H1), D2 (`f3-cp-structure`'s H3), D3 (read), D4 (hand). |

**What was resolved, and what still blocks.** The open reduction of the previous version
(part (a) → U1 + U2, with U2 open) is gone: part (a) now follows from the collinear dichotomy, a
proved-conditional repo result (conditional on that sibling leaf's hand joins and its pair-energy
`sorry`, as C0). The remaining conditional steps are all standard facts (Picard-Lindelof,
continuity of the flow, Fenichel's stable manifold theorem, Fubini-nullness) or hand proofs, not
open questions. For strict closure the leaf still needs: a second-agent sound check, the
textbook facts D1 and D2 taken as read, D3 re-derived rather than re-read, and the sibling's
convexity J9 re-derived. No step weakens a claim.

## What this does for the tree

- F3's Euler-clearance question is now two independent pieces: part (a)
  (no open clearance; one proved dependency) and part (d) (the L = 0 generic set is null;
  textbook). The exact homothetic clearance (part b) and the Hessian index (part c) are the exact
  structure at the one clear point, which the tree's rule needs (open-set certificates fail; only
  exact structure settles a point).
- It leaves the P2 equality case (`CORE-c3-p2`) untouched; that is a different question.

## Program results (exact)

`uv run chemlean three_bodies/leaves/b4-f-foundations-euler-clearance-and-u1.chem.py`:

    Euler clearance + U1: algebra checked; analytic steps named as sorries.
    part (a): collinear saddle (one unstable direction) -> no open clearance, no U1, no U2.
    equal masses: lam = 5r/2, mu3 = 6r -> Morse index 1.
    equal masses, q = 1: s = 10, x = [-10, 0, 10], v = [-1/2, 0, 1/2], recognised = True
    codimension of the Euler stable set: 1 in every slice.
    ...: not finished (51 theorems; resting 11 on sorry, 13 on assumptions)

`--sorries` lists exactly the 8 steps of section 8. The 13 "resting on assumptions" are the
`given`-conditional theorems (the Kepler bracket, the tidal margin, the homothetic if-direction,
the positive-speed algebra, the Hessian signs, the root counts, the block signs, the saddle) and
the composites that call them; those are conditional implications, not gaps. A false variant
(claiming `-ks > 0`) is rejected by the prover, so the passing theorems are not vacuous. No float
is used as proof.
