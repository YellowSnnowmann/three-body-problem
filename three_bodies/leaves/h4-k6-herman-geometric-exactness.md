# h4-k6-herman-geometric-exactness: the return is exact on the band from the orbit-segment geometry

Leaf of k6-herman in [H-ROUND3.md](H-ROUND3.md), kind new-math. Program:
[h4-k6-herman-geometric-exactness.chem.py](h4-k6-herman-geometric-exactness.chem.py).

**Verdict: proved-conditional.** The logical chain is shown in full: the
band and the required orbit segments lie in the chart domain `U`; the slice
vector keeps a nonzero part perpendicular to `L`; the return map is exact,
`Phi^*theta - theta = dW` with `W` real and single-valued; and exactness alone
gives zero flux on every essential `C^1` loop, with no comparison of a flux
magnitude against the quantum `2 pi |L|`. The section also shows that the
positivity of the induced density is independent of exactness. What is **not**
derived here, and is carried as named joins, is the analytic input: the
containment of the band and the segments in `U` uniformly in `d`, the slice
bound `|c| <= 1/2` uniformly in `d`, the symplectic and rotation-equivariant
averaging map, the smooth transverse return time, and the `d`-uniform density.
This is the same list that
[h42-exact-reduced-return](h42-exact-reduced-return.md) carries as J1, J2, J4,
J5, J6, J7. The difference is the **route**: here zero flux is read off the
single-valuedness of the lifted re-rotation angle, not off a winding integer
and not off the intersection property.

**Route, and what it replaces.** This is the lambda-free Herman route asked for
by the task. The genuinely lambda-free existence step (Herman, Asterisque 144,
VII 11.3 with formula (14)) produces a graph `{(theta, psi(theta) + mu)}`
translated vertically by a constant `mu`. Making that graph invariant needs
`mu = 0`. The round-3 route got `mu = 0` from the **intersection property**
(every essential curve meets its image), whose proof carries AP, PER, ANN and
the WIND/flux-quantum join. This leaf supplies `mu = 0` instead from **exactness
of the return** (zero flux) on the one output graph, compared against the
positive density. So no WIND quantum, no AP/PER/ANN package, no `lambda = 1` on
the whole Schauder set `K_x`, and no uniqueness of `(mu, psi)` is used.

**Correction to carry.** The task text names the "corrected constants 5.8/0.081"
and "threshold 29/80". Those are Herman's row A.2, the **lambda = 1** row. The
lambda-free form used here is the (14) row: the threshold is `5 Gamma^2 = 5/16`
at `Gamma = 1/4`, with pair `(5, 0.154)`. The consensus of round 3
([r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md) reading
[r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md))
is that `29/80` is licensed only if statement L holds, and L is false as a
general claim about the Schauder map. Nothing in this leaf needs `29/80`; the
constants are the business of those two sibling leaves and of
[r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md).

## Joins by reading, and sources

**Read** means opened and followed in this worktree; **quoted** means repeated
from another file, with nothing here checking it.

- [h42-exact-reduced-return](h42-exact-reduced-return.md), sections 1 to 5 with
  their proofs: **read.** The exactness Theorem, Claims A, B, C are re-proved
  compactly in section 5 below. Its joins are inherited: **J1** (units: the
  three-body flow is the Hamiltonian flow of `H = eps + rho B - Psi` for
  `omega = d(u.dq + rho V.dY)`, note 95 section 1), **J2** (the averaging map of
  note 183 section 1 is symplectic and commutes with rotation), **J4** (`L = l`
  fixed nonzero), **J5** (return time smooth, section transverse, note 184
  section 3), **J6** (slice perpendicular part nonzero along the segments),
  **J7** (segments of one circuit stay in the domain of the averaging map).
- [r2-g3-exact-return-on-graph-loops](r2-g3-exact-return-on-graph-loops.md):
  **read.** Supplies join **(B)**: the strip `|r| <= 3/2` of `M` lies in `U`,
  and the loops-and-areas reduction.
- [r2-g3-slice-not-parallel-to-L-along-segments](r2-g3-slice-not-parallel-to-L-along-segments.md):
  **read in full this run, including the proof body** (the task flagged that its
  body had not been checked). Supplies **(C)**: `|c(r)| <= 1/2`, `|s| >= 0.93`,
  `H > 0` on `[0, tau(x)]`, for `p <= p1`, conditional on its own joins G1 to G5
  and J-chart. Its section 2 (exact identity for `c`) and section 4 (the
  bootstrap) were checked line by line; no error found. G1 to G5 and J-chart are
  read there from notes 183, 184 and 89 (3); note 89 (3) is unread there.
- [h42-area-density-and-crossing](h42-area-density-and-crossing.md): **read.**
  Supplies **(A)**: `omega|_M = 2 pi p^2 (1+e) dt ^ dlambda` with `|e| <= p^m`,
  one fixed sign; joins J1, J2, J4 of that leaf. The density positivity is
  quoted from here.
- Note 184 sections 3 and 4 (the invariant graph, the chart, the exactness
  sentence, the transverse return root): **read** in this worktree.
- Note 185 sections 4 and 5 (the long period, the twist, the choice of
  exponential width): **read**; used only to fix the regime
  `exp(-a/p^3) <= d <= d0`.
- Note 183 section 1 (definitions of `p`, `C`, `sigma`, the averaging map):
  **read** for the definitions; the estimates are quoted through the sibling
  leaves.
- **Herman's theorem is not touched here.** No number of Herman's is used.
- Textbook, **from memory, not re-read:** Cartan's formula
  `L_X = d i_X + i_X d`; the unique continuous real lift of a path in
  `R/2 pi Z`; homotopy invariance of the winding number; de Rham: a closed
  one-form has equal periods on homologous loops; Stokes on a 2-chain. Named
  `sorry` in the program.
- No float run is used. No paper is used that was only quoted.

## 1. Setting

Use the units and objects of note 183 and note 95. Phase space `P = R^12`
with `alpha = u.dq + rho V.dY`, `omega = d alpha`, and Hamiltonian
`H = eps + rho B - Psi`; the flow of `X_H` (defined by `i_X omega = -dH`) is the
physical motion (J1). The total angular momentum `L = q x u + rho Y x V` is
conserved and `|L| = rho sqrt(K)/p =: |l| > 0` (J4).

Let `n = L/|L|`. Rotation `R_s` about `n` acts on all four vectors; it preserves
`alpha` and `H`, its generator `X_J` moves `v` to `n x v`, and
`alpha(X_J) = J = n.L = |l|` on `{L = l}` (section 5, checked).

The **slice** is `g = s`, the inner spin, equivariant: `g(R x) = R g(x)`. Let
`D = { g - (g.n) n != 0 }`, open and rotation-invariant. On `D` let `theta_g` be
the azimuth of that perpendicular part about `n`, a smooth map to `R/2 pi Z`
with `theta_g(R_s x) = theta_g(x) + s`. Put `N = {L = l} ∩ D ∩ {theta_g = 0}`.

The **section** is `S = N ∩ {H = E} ∩ {sigma = 0}`, with `sigma` the
rotation-invariant section function of note 184. On an open `U ⊂ S` the return
time `tau : U -> (0, infinity)` is smooth and transverse (J5). Write
`Phi~(x) = phi^{tau(x)}(x)` and `Phi(x) = R_{-psi(x)} Phi~(x)`, where
`psi(x) = theta_g(Phi~ x) in R/2 pi Z` is circle-valued. The **primitive** is
`theta = alpha` restricted to `U` (and to `M ⊂ U` below).

The **exact graph** `M` is the invariant surface `z = h(lambda, t)` of note 184
section 3, in the centred scaled band `{2d <= t <= 5d}`, i.e.
`exp(-a/p^3) <= d <= d0` with `a < b0/(B + J + 10)` (note 185 section 5). In the
chart `(lambda, r)`, `r = lambda_+ - lambda - n - gamma_0`, the map of `M` is
`f(lambda, r) = (lambda + gamma_0 + r mod 1, r + phi(lambda, r))`.

## 2. Part (1): the band and the required segments lie in `U`

`U` is the chart domain of the quotient flow on the section, on which `tau`,
`theta_g ∘ Phi~` and the averaging map are defined and smooth. Two containments
are needed.

1. **The band lies in `U`.** The band is compact in the scaled coordinates
   `(lambda, t, z)` (note 184 section 3): `lambda in T`, `t in [2d, 5d]`, and
   `z` in a fixed neighbourhood of the fixed zero `z_*(t)` of the divided return
   rows. In these coordinates the section equations `{H = E}`, `{sigma = 0}`,
   `{theta_g = 0}` and `{L = l}` are regular (the graph is the set `z = h`), so
   the band is an open subset of `S`; it is `U` up to shrinking. This is join
   **(B)** for the larger strip `|r| <= 3/2` and the restriction to the band.
2. **The segments lie in `U`.** For `x` in the band, the orbit
   `{phi^r x : 0 <= r <= tau(x)}` is one circuit. On it the slow variables move
   by `O_d(p^3)` (note 184 section 3: "the slow variables move `O(p^3)` per
   circuit"), and `t` moves by `O(p^-5 exp(-b0/p^3))` (note 185 section 4), both
   below any fixed positive distance while `p` is small. So the segment stays in
   the fixed neighbourhood that is `U`. This is join **J7**.

Both are read (note 184 section 3, quoted through h42-exact-reduced-return).
The step is a **join by reading**; no program checks it. What matters for
section 5 is only that the segments stay in `D` (so that `theta_g` is defined
and integrates to a real number) and that `tau` is finite; the quantitative
`O_d(p^3)` is used only to make the containment uniform over the band.

## 3. Part (2): the slice vector keeps a nonzero part perpendicular to `L`

**Claim 2.1.** With `c = (s.h)/(|s||h|)` and `h = Y x V`, on the band and along
every segment
`|c| <= 1/2`, `|s| >= 0.93`, `H > 0`, for `p <= p1`.

*Proof.* This is exactly Theorem items 1, 3, 5 of
[r2-g3-slice-not-parallel-to-L-along-segments](r2-g3-slice-not-parallel-to-L-along-segments.md).
Its proof, which **I read in full this run**, is a bootstrap on the segment
`[0, tau(x)]` with four running conditions (i) to (iv), closed by the continuity
of the solution; the exact rates are `|s'| = |q x grad_q Psi| <= 16 gamma r^2/R^3`
and `eps' = u.grad_q Psi`, bounded on the bootstrap range by
`800 gamma/P^3` and `714 gamma/P^3`; the vector lemma
`|x/|x| - y/|y|| <= 2|x-y|/|x|` gives the change of `c` over the segment
`<= 2.56 C1 p^3`, so `|c| <= sigma p + D(p) <= 1/2` under `sigma p1 <= 1/4` and
`D(p1) <= 1/4`. Items 1, 3, 5 are read off items (i) to (iv) at `t1 = tau`. I
found no missing case and no unjustified hypothesis: the only inputs are G1
(note 184 band), G2 (`|b0| <= C_b p^2`, note 89 (3), **unread**), G3 (`v`
bounded), G4 (`|A0| <= a_max < 1`), G5 (one circuit, `chi <= 4 pi`), and J-chart.
QED, conditional on G1 to G5 and J-chart.

**Claim 2.2 (perpendicular part).** If `|c| <= 1/2` then the slice vector `s`
has a nonzero component perpendicular to `L`, and
`|s x L|^2 = rho^2 |s|^2 |h|^2 (1 - c^2) >= (3/4) rho^2 |s|^2 |h|^2 > 0`.

*Proof.* Exact identity `|s x L|^2 = rho^2 (|s|^2 |h|^2 - (s.h)^2)` when
`L = s + rho h` (checked in h42-exact-reduced-return; chemlean
`the_perpendicular_part_squares_to_the_sine_squared`). Factor
`|s|^2 |h|^2 - (s.h)^2 = |s|^2 |h|^2 (1 - c^2) >= (3/4) |s|^2 |h|^2` for
`|c| <= 1/2`. By Claim 2.1 `|s| >= 0.93 > 0` and `H > 0`, so `|h| = H > 0`.
Hence the perpendicular part is nonzero. QED.

The bound `|c| <= 1/2` is stronger than the `|c| < 1` that
h42-exact-reduced-return's J6 needs; note 184 section 4 supplies the crude
`|c| = O(p)`. So J6 holds with room. The uniform-in-`d` version of Claim 2.1
(`p1` free of `d`) is the open SUP item; only `p1 = p1(d)` is shown by the
sibling leaf.

## 4. Part (3): the averaging map, `|L|`, and the return time

Three inputs, all read:

- **Symplectic and rotation-equivariant averaging map (J2).** The change of
  variables `Psi` of note 183 section 1 is symplectic
  (`Psi^* omega' = omega`) and commutes with the simultaneous rotation. Hence in
  the averaged chart `(q', u', Y', V')` the rotation generator is
  `J' = L' o Psi^{-1} = J`, the slice and the section have the same form, and
  `alpha' = u'.dq' + rho V'.dY'` is rotation-invariant with `alpha'(X_J) = J`.
  Quoted from note 183; not rechecked. Checked in chemlean here only the
  component identity `alpha(X_J) = J` (section 5).
- **`|L|` fixed (J4).** `L = l` on the section, `|l| = rho sqrt(K)/p > 0`.
  Rotation about `n` acts freely on `{L = l}` (a point fixed by a nontrivial
  rotation has all four vectors on the axis, so `L = 0`). Shown in
  h42-exact-reduced-return.
- **Return time smooth and transverse (J5).** `tau : U -> (0, infinity)` is
  smooth and the section `{sigma = 0}` is transverse (note 184 section 3, "the
  return time is a transverse root"). Quoted. In the chart `(lambda, r)` this is
  the statement that `dr/dt` is smooth with one fixed sign and never zero (from
  `p^3 omega -> Omega_0(t) = K (rho/(2t))^(3/2)` in `C^8`, note 184 section 3).

## 5. Part (4): `Phi^*theta - theta = dW`, with `W` real single-valued

This is the exactness Theorem of h42-exact-reduced-return, re-derived here for
completeness. The point is that `W` is single-valued on `U` **without** any
winding hypothesis.

**Claim A (variable-time return).** On `U`, `Phi~*alpha - alpha = dW`, with
`W(x) = integral_0^{tau(x)} alpha(X_H)(phi^r x) dr` real, smooth, single-valued.

*Proof.* Cartan's formula gives
`d/ds (phi^s)^* alpha = (phi^s)^* d(alpha(X_H) - H)`. Since `U ⊂ {H = E}`,
`(phi^s)^* dH = dH = 0`, so `(phi^s)^* alpha - alpha = d_x a(x,s)` with
`a(x,s) = integral_0^s alpha(X_H)(phi^r x) dr`. Set `s = tau(x)`: the chain rule
for `(x,s) -> phi^s(x)` adds `alpha(X_H)(Phi~ x) d tau`, and
`d[a(x, tau(x))] = d_x a + (da/ds) d tau` with `da/ds = alpha(X_H)(Phi~ x)`. So
`Phi~*alpha - alpha = d(W)`. QED (joining Cartan's formula; component algebra
`variable_time_chain_rule_leaves_an_exact_term`).

**Claim C (the lifted angle).** Let `f = d theta_g(X_H)`, smooth on `D`, and
`psi^(x) = integral_0^{tau(x)} f(phi^r x) dr` on `U`. Then `psi^` is real,
smooth, single-valued, and `psi^(x) = theta_g(Phi~ x)` mod `2 pi`.

*Proof.* By Claim 2.1 and Part (1), the segment `{phi^r x : 0 <= r <= tau(x)}`
lies in `D`, so `f` is defined along it and the integral converges. The path
`r -> theta_g(phi^r x)` in `R/2 pi Z` starts at `0` (as `x in N`) and has
derivative `f(phi^r x)`; its unique continuous real lift from `0` is
`r -> integral_0^r f`, and at `r = tau` this reduces mod `2 pi` to
`theta_g(Phi~ x)`. QED (joining the path-lift covering fact; component algebra
`lifted_angle_lands_on_the_slice`).

**Claim B (rotating back).** Let `s : U -> R` be smooth and
`G(x) = R_{s(x)} Phi~(x)`. Then `G^*alpha = Phi~^*alpha + |l| ds`.

*Proof.* The derivative of `G` along `v` is `R_s(dPhi~ v) + X_J(G x) ds(v)`.
`alpha` of the first term at `G x` equals `alpha(dPhi~ v)` at `Phi~ x` (rotation
preserves `alpha`); `alpha` of the second is `J(G x) ds(v) = |l| ds(v)`, since
`J` is conserved and `J = |l|` on `U`. QED (component algebra
`rotation_back_subtracts_spin_times_the_lifted_angle`,
`a_fixed_rotation_keeps_the_primitive`).

**Theorem (exactness).** Under J1, J2, J4, J5, J7 and Claims 2.1, 2.2, on `U`:

    Phi^*theta - theta = dW,    W := W_action - |l| psi^,

with `W` real, smooth and **single-valued** on `U`.

*Proof.* Take `s = -psi^` in Claim B: `Phi^*alpha = Phi~^*alpha - |l| d psi^`.
Subtract `alpha` and use Claim A:
`Phi^*alpha - alpha = dW_action - |l| d psi^ = d(W_action - |l| psi^)`. Both
`W_action` (Claim A) and `psi^` (Claim C) are real single-valued smooth
functions on `U`, so `W = W_action - |l| psi^` is too. QED.

**Why no quantum appears.** The naive defect
`Phi^*theta - theta = dW_action - |l| d psi` is written with the **circle-valued**
`psi = theta_g ∘ Phi~`; its `d psi` is a closed one-form whose period on a loop
is `2 pi |l| w`, `w` an integer (the winding, r2-g4-exactness-period-join
Claim 4). Round 3 removed that integer two ways: by the **flux-quantum** argument
(|flux| below `2 pi |l|`, so `w = 0`; r3-k6-herman-flux-zero-slice Proof 1) or
by the **intersection property** AP/PER/ANN. Here the integer is bypassed: by
Claim C, `psi = psi^` mod `2 pi` for a **real** `psi^`, so `d psi = d psi^`
exactly, and the defect is `d` of the single-valued function `W = W_action - |l| psi^`.
No quantum, no integer, is compared. This is the whole content of the route:
exactness is a pointwise identity, not a quantised one.

## 6. Part (5): zero flux on every essential `C^1` loop, and density positivity

**Claim 6.1 (zero flux).** For every piecewise `C^1` closed loop `gamma` in `U`
(in particular in the band of `M`), `integral_{Phi(gamma)} theta = integral_gamma theta`.

*Proof.* By the Theorem, `Phi^*theta - theta = dW` with `W` single-valued. Split
`gamma` into `C^1` pieces `gamma_i` on `[t_i, t_{i+1}]`, `t_0 = 0 < ... < t_k = 1`,
`gamma(1) = gamma(0)`. The chain rule gives
`integral_{Phi ∘ gamma_i} theta = integral_{gamma_i} Phi^*theta`; subtracting,
the difference is `sum_i integral_{gamma_i} dW = sum_i [W(gamma(t_{i+1})) - W(gamma(t_i))]`
by the fundamental theorem of calculus, which telescopes to
`W(gamma(1)) - W(gamma(0)) = 0`. QED (chemlean
`a_closed_loop_of_three_pieces_has_zero_period_of_an_exact_form`).

**Claim 6.2 (flux is loop-independent).** `d(theta) = omega|_M` (naturality of
`d` under the inclusion `M ⊂ S`), and `Phi` preserves `omega`, so
`beta = Phi^*theta - theta` is closed. On the annulus `M`, `H_1 = Z`, so the
flux `c(F; C) = integral_C beta` is the same for all essential `C^1` loops. Thus
Claim 6.1 for one essential loop gives zero flux on all of them. QED. This is the
statement "zero flux", and it is now **unconditional** given the Theorem's joins;
it does not mention `2 pi |L|`, `w`, or a quantum.

**Claim 6.3 (density positivity).** On `M` restricted to the band,
`omega|_M = 2 pi p^2 (1+e) dt ^ dlambda` with `|e| <= p^m`, so `omega|_M` is
nowhere zero with one fixed sign; in the chart `(lambda, r)` the induced density
`2 pi p^2 (1+e) / |dr/dt|` is likewise nonzero with one sign.

*Proof.* This is Lemma (A) of
[h42-area-density-and-crossing](h42-area-density-and-crossing.md), from its joins
J1 to J5. Quoted; its own proof was read there. QED.

**Claim 6.4 (the two consequences are independent).** Explicitly: Claim 6.1/6.2
(exactness, zero flux) comes from the orbit-segment geometry of Part (4) and
needs only that the segments stay in `D`; Claim 6.3 (positivity) comes from the
pairing computation on the graph and needs no exactness. The round-3 Stokes step
uses both: a region `A` between `gamma` and its disjoint image has integral of
`omega` equal to `eps (period_gamma - period_{Phi(gamma)}) = 0` by Claim 6.1,
yet strictly one sign by Claim 6.3, a contradiction. Here only the two
ingredients are named; the Stokes/Jordan step is in the sibling topology leaves
(har42-area-density section 5, r3-k8-topology-*).

## 7. Uniformity in `d`, and the relation to the Herman constants

The exactness identity of Part (4) is **pointwise** and holds for each fixed `d`
in `exp(-a/p^3) <= d <= d0`. The task asks for a single `p0`, free of `d`. The
identity itself is `d`-free in form; what must be uniform in `d` is the list of
inputs to its validity: (i) the containment of Part (2) with `p0` free of `d`;
(ii) the bound `|c| <= 1/2` with `p1` free of `d`; (iii) the symplectic
equivariant averaging map and the return bounds (J2, J5) with `d`-free
constants; (iv) the density (A) with `d`-free constants. These four are exactly
the open `d`-uniformity obligations of
[r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) (its SUP and SUP_lam),
and of [r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md)
S4(EXCL). This leaf does **not** settle them; it records that once they hold,
the exactness conclusion is `d`-uniform, because the identity `Phi^*theta - theta =
d(W_action - |l| psi^)` is an equality of functions with no `d` in its form.

**The constants.** The lambda-free route this leaf serves uses Herman's formula
(14) row, threshold `5 Gamma^2 = 5/16` at `Gamma = 1/4`, pair `(5, 0.154)`.
Herman's A.2 row (5.8, 0.081, threshold 29/80) is the **lambda = 1** row and is
**not** used: it would need formula (15) on all of `K_x`, which
r3-k6-herman-theorem-hypothesis-lambda-mu shows fails off an invariant graph.
The task's "corrected constants 5.8/0.081" is therefore corrected here to
`(5, 0.154)` with threshold `5/16`; `29/80` is not needed and is not licensed
without statement L.

## 8. What is shown, and what is not

Shown by hand, in full (from the joins below):

1. Part (2): the slice perpendicular-part identity and its reduction to
   `|c| <= 1/2` (Claim 2.2), plus Claim 2.1's statement read from a proof body
   that was checked this run.
2. Part (4): Claims A, B, C and the exactness Theorem; the exactness identity
   `Phi^*theta - theta = dW`, `W = W_action - |l| psi^` real single-valued.
3. Part (5): zero flux on every essential `C^1` loop (Claims 6.1, 6.2), with no
   quantum comparison; density positivity quoted (Claim 6.3).
4. Part (4): the logical separation of exactness from the flux-quantum and from
   the intersection property.

Not shown (named joins, none checked by a program):

- **J1, J2, J4, J5, J7** of h42-exact-reduced-return (units, averaging map,
  `|L|` fixed, return smooth transverse, segments in the domain). Read/quoted.
- **(B)** the band lies in `U`; **(C)** `|c| <= 1/2` on segments; its proof body
  was read this run, but its joins G1 to G5 and J-chart rest on note 89 (3),
  unread, and on notes 183/184.
- **(A)** the density `2 pi p^2 (1+e) dt ^ dlambda`, quoted from
  h42-area-density.
- **`d`-uniformity** of (i) to (iv) in Part 7; open in the sibling leaves.
- Textbook: Cartan, the path lift, de Rham homology, the FTC telescoping,
  naturality of `d`, Stokes/Jordan.
- The **downstream use** (forcing the translated Herman graph to be invariant by
  comparing its period against the positive density) is not proved here; it is
  the k8/Herman assembly, and it uses Claim 6.2 plus the density.

**Named `sorry` in the program (textbook facts chemlean cannot state):**
`cartan_step` (Cartan's formula) and `lifted_angle_lands_on_the_slice` (the
path lift in the circle). Two further theorems rest on them by use:
`exactness_gives_zero_flux_with_no_quantum` and
`the_return_is_exact_and_the_density_is_positive`. The telescoping
(`a_closed_loop_of_three_pieces_has_zero_period_of_an_exact_form`), the
winding-pinning (`exactness_pins_the_winding_to_zero`), the perpendicular-part
identity and its `1/2` consequence, the density sign, and the component algebra
are all checked exactly by `show`, not `sorry`.

## 9. Checks run

    uv run chemlean three_bodies/leaves/h4-k6-herman-geometric-exactness.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-geometric-exactness.chem.py

Result: no false claim; "not finished (14 theorems; resting 4 on sorry, 11 on
assumptions)". `--sorries` lists two named steps: `cartan_step` (Cartan's
formula) and `lifted_angle_lands_on_the_slice` (the path lift), waited for by
`exactness_gives_zero_flux_with_no_quantum` and
`the_return_is_exact_and_the_density_is_positive`. Everything else is exact
algebra or exact arithmetic. The `@main` prints
`h4-k6-herman-geometric-exactness: scalar checks passed`.

Ruff on this one file passes (`uv run ruff check` and `uv run ruff format --check`,
both clean). Not run: the full test suite and `--sorries` on
`three_bodies/general_theorem.chem.py` (this leaf is not linked from it); these
belong to the final judge. No file outside the two owned by this leaf was edited.
