# b4-a-admission-t3-certificate-boundary: n and delta, and the frontier between an interior point of B and a finite certificate

Serves node A (admission) residual `a-admission-r28`, and node T3 of [LEAF_B.md](../../LEAF_B.md)
(the B half). Kind: reduction. Program:
[b4-a-admission-t3-certificate-boundary.chem.py](b4-a-admission-t3-certificate-boundary.chem.py)
(`uv run chemlean` prints `not finished (21 theorems; resting 9 on sorry, 6 on assumptions)`;
`--sorries` lists the nine names at the end).

This leaf **supersedes** [r2-g9-t3-bounded-certificate-boundary](r2-g9-t3-bounded-certificate-boundary.md)
and the first `b4` pass for the certificate-boundary question. It keeps the correct content of
both (the interior is relative to an invariant variety; a closed graph fails in a model) and adds
one new rigorous result: the two numbers the task asks for, a uniform diameter bound `n` and a gap
margin `delta`, do **not** come as a package.

## Status

**reduced.** The certificate-boundary question is not proved and not refuted for the three-body
flow. What is now shown:

1. **Theorem 1 (the `r28` sorry, discharged by hand).** For an open `U` inside `B`, the points
   that carry a *uniform diameter bound* `n` on a whole neighbourhood form an open dense part of
   `U` (Baire). This is the sorry
   `a_bounded_open_set_has_a_dense_open_part_with_a_uniform_bound`.
2. **Theorem 2 (new): the margin `delta` does not follow, and can fail.** There is an explicit
   smooth flow on the punctured plane, `r' = -(r - d)`, `theta' = 1`, for which `B` is the closed
   exterior `{r >= d}`. At **every** interior point of `B` the diameter bound `K1` holds (the orbit
   from radius `r0` stays in `[d, r0]`) and the gap margin `K3` **fails** (the radius of every orbit
   decreases to the floor `d`, so no `delta > 0` bounds the floor on any neighbourhood). So the
   task's "uniform `n, delta` for interior points" is false as stated: `n` holds, `delta` does not.
   The margin is the "no robust verifier" obstruction, and here it is real.
3. **Theorem 3 (new): `K1` and `K3` are different conditions.** `K1` bounds the diameter and
   `K3` bounds the gap from below; they act on different quantities, so `K1` does not imply `K3`
   (Theorem 2) and a gap margin bounds no diameter (finite reading). The direction `K3 ⇒ K1` at an
   interior point is the open item `K1` itself (Section 4, Remark), not asserted here.
4. **Theorem 4.** A sound finite certificate of the closed-graph class (t2 D4) or the barrier
   class (t2 D3) accepts only points of `int(F_{n,delta})`: a neighbourhood with a uniform `n`
   **and** a uniform `delta > 0`. So a robust certificate is confined to the uniform, margined
   part. This is the exact form of "the natural route from an interior point to a finite
   closed-graph certificate fails": the route would need `K3`, which can fail.
5. **Theorem 5 (the criterion, a reduction).** At an interior point `x`, a sound robust
   certificate exists **iff** `K1(x)` and `K3(x)` and `K5(x)`. The forward direction is Theorem 4;
   the backward direction is `K5`. The three are independent (the rotation model separates `K5`
   from `K1, K3`).
6. **Proposition 6.** `K1` holds automatically on a compact invariant set inside `B`; the
   three-body negative-energy level is not compact and holds escaping orbits, so `K1` is a
   non-compactness statement about
   near-parabolic outer excursions (node O). A remark records that the planar "pinch" models I
   tried all have `N = empty`, so `K1` is not refuted by a pinch; it is confined to the escape
   structure.
7. **The edge (K4), reduced exactly.** By Proposition 7 (the Zariski hull) and Corollary 7.1, an
   edge start can be certified only relative to a proper invariant algebraic variety `V_x`. For a
   rational start with `V_x` equal to the whole level (`c4-t3-s2-l6`, conditional on A1 and Dens),
   the edge question becomes: is every rational bounded start an interior point of `B`? That is
   `K4`, and it is open.

Conclusion: the presence of a finite certificate is **decided negative** on `N` and off the
margined part; **conditionally positive** on `int(F_{n,delta})` given `K5`; and otherwise **exactly
reduced** to `K1`, `K3`, `K5` at interior points and `K4` at edge points, each named. No `sorry`
is replaced by cases.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J1.** The flow is continuous, jointly in `(start, time)`, on the open set of states with all
  gaps positive (standard ODE theory, **not read**); "hit" means a gap `<= d`, the hit distance
  fixed at the top of `general_theorem.chem.py` (lines 3 to 5, read). The later-hit test there
  (lines 202 to 229) is conservative and is not used here.
* **J2.** Liouville: the flow preserves Lebesgue measure, and the induced surface measure on a
  shell. Textbook, **not read**. Used only in the edge and Euler sections.
* **J3.** Baire category: an open subset of a manifold is a Baire space; a countable union of
  closed sets that covers it has a dense open union of interiors. Textbook, **not read**. The
  central step of Theorem 1.
* **J4.** Real algebraic geometry: an irreducible polynomial with a smooth real point of full
  dimension generates the ideal of its zero set; a closed set that separates an `n`-manifold has
  covering dimension at least `n-1`; a semialgebraic set of dimension `k` contains a relatively
  open piece of a `k`-dimensional component. Quoted from Hurewicz-Wallman and Bochnak-Coste-Roy,
  **not read**. Used only in Proposition 8.
* **J5.** The formats D2 (exact integral / Darboux), D3 (vector barrier), D4 (closed graph of
  boxes) and Theorem 5 of the `t2` leaf, as read in `r2-g9-t3-bounded-certificate-boundary`,
  sections 3 and 4. The parent `t2-finite-checkability-of-witnesses.md` was not opened here.
* **J6.** `c4-t3-s2-l6-generic-rational-start-is-zariski-dense` Theorems 1, 3, 4, and its
  hypothesis A1 and Dens, read: for a rational start `x` at a level `M_c`, `V_x = M_c` iff `x` is
  off the thin set `Z(c)`, and such starts are dense given A1 and Dens. Nothing here proves A1 or
  Dens.
* **J7.** `b4-a-admission-t3-coverage-or-hardness` Proposition 6a and Section 6: `B` decidability
  is `MOD ∧ BND`; `MOD` is the r.e. (finite-witness) half and `BND` the `Pi_1` (modulus) half.
  Read. The recursion theory is by reading; this leaf supplies the geometric content of the split.
* **J8.** The two-body escape bound: a negative-energy pair at total energy `-E` with total
  momentum `P` has all separations at most `P/(-E)` while it stays bound, and points of the
  negative-energy level have arbitrarily large configuration diameter (a far third body). Read in
  `r2-g9-t3-escape-two-quantifier`, not re-proved.
* **J9.** The limit-cycle model (Theorem 2). The vector field `r' = -(r - d)`, `theta' = 1` is
  smooth on the punctured plane, and its solution is `r(t) = d + (r0 - d) exp(-t)`, the standard
  linear ODE. The two inequalities the proof uses are checked by the program
  (`the_limit_cycle_orbit_stays_between_the_floor_and_the_start`,
  `the_limit_cycle_orbit_returns_below_the_start_radius`).
* **J10.** The flow of a polynomial vector field is analytic in `(start, time)` where it is
  defined (standard ODE theory, **not read**). Used only in Proposition 7.

| Source | Status |
| --- | --- |
| `LEAF_B.md` (T3 row, B to encounter, P and O tables), `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` section g9-t3 | read |
| `r2-g9-t3-bounded-certificate-boundary.md` and `.chem.py` | read in full; superseded for the boundary question |
| `c4-t3-s2-l6-generic-rational-start-is-zariski-dense.md` | read in full |
| `CORE-c4-t3.md` | read in full |
| `b4-a-admission-t3-coverage-or-hardness.md` | read in full |
| `c4-t3-s3-l2-positive-measure-soft-barrier.md` (Model S: a spiral flow with Zariski-dense orbits off a fixed point) | read; used only to check that no earlier leaf already gives an `N`-model |
| `general_theorem.chem.py` lines 3 to 5 (hit distance `d`) and 202 to 229 (later-hit test) | read |
| Baire category, Liouville, Poincare recurrence, real algebraic geometry | textbook, **not read**, used as stated |
| Bruns, Poincare, Moulton, KAM (Arnold, Fejoz), Chazy, Alekseev, Herman, Julliard-Tosel | **named only, not read**; nothing rests on them |

No float run is used. The program is exact: the prover checks, or a named `sorry`.

## 1. Setting and the corrected statement

Phase space `P`: positions and velocities of three bodies, centre of mass at rest, all gaps
positive. Flow `Phi_t`. Write `g(y,t)` for the smallest gap and `D(y,t)` for the diameter along
`Phi_t(y)`. Let `d > 0` be the hit distance.

* **B** = the starts `y` with `E(y) < 0` whose orbit exists for all `t >= 0`, has `g(y,t) >= d`
  for all `t` (no hit, J1), and has `sup_t D(y,t) < infinity`.
* For `n >= 1`: `F_n = { y : D(y,t) <= n and g(y,t) >= d for all t >= 0 }`.
* For `n >= 1`, `delta > 0`: `F_{n,delta} = { y : D(y,t) <= n and g(y,t) >= d + delta for all t }`.
* **G** = the union of `int(F_n)` over `n`, the *uniform part*; `N = int B \ G`.

**Two readings.** `int` is taken in `P`; on an energy shell or a level `M` of all the integrals one
takes the relative interior `int_M`, and writes `G_M`, `N_M`. A start in `int_M B` need not be in
`int B` (r2-g9 correction C1). Every proof below is topological and holds for either reading.

## 2. Theorem 1: a uniform diameter on a dense open part (r28 discharged)

**Theorem 1.** Let `U` be open in `P` with `U` inside `B`. Then (a) each `F_n` is closed in `U`;
(b) the `F_n` cover `U`; (c) the union `UNION_n int_U(F_n ∩ U)` is open and dense in `U`; (d) on
each `int_U(F_n ∩ U)` every orbit has `D <= n` and `g >= d` for all `t >= 0`.

*Proof.* (a) `F_n = INTERSECT_{t>=0} { D(.,t) <= n and g(.,t) >= d }`. For fixed `t` the map
`y -> (D(y,t), g(y,t))` is continuous on `U` by J1 (the orbit is defined for all `t` because `U`
is inside `B`). Hence each set in the intersection is closed in `U`, and so is `F_n`. (b) Fix `y`
in `U`; then `M = sup_t D(y,t) < infinity`, and any integer `n >= M` puts `y` in `F_n`. (c) `U` is
open in the manifold `P`, hence a Baire space (J3). By (a), (b) the countable family `F_n ∩ U`
covers `U`; in a Baire space that forces the union of interiors to be open and dense. (d) is the
definition. QED (hand proof; the program holds it as the named sorry
`a_bounded_open_set_has_a_dense_open_part_with_a_uniform_bound`).

This rests only on continuity (J1) and Baire (J3); it does **not** need Liouville. The countability
of the family `n in N` is the whole point.

**Corollary 1.1.** `N = int B \ G` is closed in `int B` and nowhere dense. `G` is open and dense
in `int B`. So every interior point of `B` is a limit of uniform-part points. **What is not
obtained:** `N` may be nonempty; a point of `N` has neighbours in `B` with arbitrarily large
`sup_t D`, while its own `sup_t D` is finite. Theorem 1 gives `n`, never `delta` — and Theorem 2
shows `delta` can fail.

## 3. Theorem 2 (new): the margin does not follow, and can fail

The task asks for a uniform `n, delta` for interior points. The Baire argument runs on the single
index `n`, so it gives no `delta`. This section shows the gap is not an artefact of the argument:
`delta` is genuinely independent of `n`, and fails in an explicit flow.

**Theorem 2.** Let `P = R^2 \ {0}` in polar coordinates `(r, theta)`, and let the action be
`r' = -(r - d)`, `theta' = 1`, with `d > 0`. (The model is a standalone smooth flow; it carries
the constant energy `E = -1 < 0`, so the `E < 0` clause in the definition of `B` is met, and the
flow conditions — bounded diameter, `g >= d` — are what decide membership.) Define the gap `g = r`
and the diameter `D = 2r`.
Then: (a) `B = { r >= d }` and `int B = { r > d }`; (b) at **every** point of `int B` the diameter
bound `K1` holds; (c) at **every** point of `int B` the margin `K3` fails.

*Proof.* (a) The solution is `r(t) = d + (r0 - d) exp(-t)`, smooth and defined for all `t >= 0`
for every `r0 > 0` (J9). For `r0 >= d`, `r` decreases to `d` and stays in `[d, r0]`, so the orbit
is bounded and `g >= d` for all `t`; for `r0 < d`, `r` increases through values below `d`, so the
orbit hits. Hence `B = { r >= d }`, a closed half-plane region with `int B = { r > d }`.
(b) Fix `x` at radius `r0 > d` and put `eta = (r0 - d)/2 > 0`. The ball of radius `eta` around `x`
has radii in `((r0 + d)/2, (3r0 - d)/2)`, both endpoints above `d`, so the ball lies in `B`; every
orbit starting there stays in `[d, (3r0 - d)/2]`, hence `D <= 3 r0 - d < 3 r0` on that ball. That is
a uniform diameter bound: `K1` holds. (The larger ball of radius `r0/2` would leave `B` when
`d < r0 < 2d`, so the smaller radius is used; this does not change the conclusion.) (c) Fix `x`
at radius `r0 > d`. Its own orbit is `r(t) = d + (r0 - d) exp(-t)`, which decreases strictly to
`d` and never reaches it, so `inf_t g(x) = d`. Hence `x` is in no `F_{n,delta}` for any
`delta > 0`, so no neighbourhood of `x` is contained in one, and `K3` fails at `x`. QED (hand
proof; the two
inequalities are the program's `the_limit_cycle_orbit_stays_between_the_floor_and_the_start` and
`the_limit_cycle_orbit_returns_below_the_start_radius`, and the "no uniform margin" step is
`the_limit_cycle_model_has_no_uniform_margin`).

So the sentence "a bounded open set has an open dense part with a uniform bound" is true, and its
natural strengthening to a uniform `n` **and** `delta` is false: `n` holds, `delta` does not. The
model is not a three-body configuration; it is a smooth flow with the same topological shape as
`B` near a stable floor, and it shows that the `delta` half of the ask is a separate dynamical
hypothesis, not a consequence of the `n` half.

**The obstruction, exactly.** `delta` fails when a gap can approach `d` asymptotically along some
orbit in every neighbourhood of the point. A gap equal to `d` at a *finite* time is excluded in
`int B`: shrink one gap at the hit time and pull back by the flow; the perturbed start hits, so it
is not in `B`, and `x` was not interior. Only the asymptotic approach is open (K3). In the model
it is not merely open, it is present: the limit cycle is exactly the floor.

## 4. Theorem 3 (new): K1 and K3 are different conditions

`K1` bounds the diameter; `K3` bounds the gap from below, so they are conditions on different
quantities. `K1` does not imply `K3`, and a gap margin bounds no diameter. The program checks both
finite readings (`the_limit_cycle_model_has_K1_without_K3`,
`a_gap_margin_does_not_bound_the_diameter`).

* `K1` does not imply `K3`: Theorem 2.
* `K3` does not bound the diameter: the gap floor `g >= d + delta` says nothing about how far the
  bodies travel. A family of orbits with gaps `1 + k` and diameters `k` has `K3` (floor `2`,
  `delta = 1`) and no finite diameter bound. The program checks this finite reading.

**Remark.** `K3 ⇏ K1` at an interior point would need an interior point with a margin but no
neighbouring diameter bound, i.e. an `N`-point that also carries a margin. Exhibiting that is at
least as hard as exhibiting an `N`-point, which is the open item `K1`. So the two conditions are
separated in the proved direction (`K1 ⇏ K3`), and the direction that would make them equivalent is
exactly the open `K1` item.

## 5. Theorem 4: a robust certificate is confined to the uniform, margined part

**Theorem 4.** Suppose a sound finite certificate of the closed-graph class (t2 D4) or the
vector-barrier class (t2 D3, J5) accepts `x`. Then for some `n` and some `delta > 0`, the point `x`
lies in `int(F_{n,delta})`; in particular `x` is in `G`, and the margin is positive on a
neighbourhood of `x`.

*Proof.* (D4) The certificate is a finite union `Z` of boxes with a validated chain ending inside
`Z`; the trapped set is the closure `K` of the forward saturation of `Z`. Finitely many boxes each
have a diameter bound, so `K` has diameter at most `n`; each box carries a strict gap floor
`d + delta`; the validated chain makes `K` forward invariant (t2 Theorem 4). The certificate
accepts `x` with `x` in the interior of `Z`, hence in `int K`, so a neighbourhood of `x` is in
`F_{n,delta}`. (D3) The barrier traps `K = { g_i >= 0 }`, bounded and inside the region of positive
gaps; strictness and compactness give a floor `d + delta` and a diameter `n`, and the barrier keeps
`K` forward invariant (t2 Theorem 3); the accepted start is in `int K`. QED (hand proof; the
program sorry `a_finite_certificate_accepts_only_the_uniform_part`).

**Corollary 4.1.** A sound box/barrier certificate accepts no point of `N` and no point where the
margin fails. So the certificate scheme cannot reach `N`; it meets at most the margined part, and
Theorem 2 shows the margined part can be empty. This is the exact form of "the
natural route from an interior point to a finite closed-graph certificate fails": the route carries
`K3`, which is an extra hypothesis.

## 6. Theorem 5: the criterion

At a start `x` in `int B`, decompose "a finite robust certificate accepts `x`" into three
conditions:

* **K1(x).** Some neighbourhood of `x` is inside `F_n` for some `n` (`x ∈ G`).
* **K3(x).** Some neighbourhood is inside `F_{n,delta}` for some `delta > 0`.
* **K5(x).** The invariant core around `x` admits a finite box chain (t2 D4), respectively a
  Darboux boundary (t2 D3, Proposition 8).

**Theorem 5.** For `x` in `int B`, a sound finite certificate of the box/barrier class accepts `x`
**iff** `K1(x)`, `K3(x)` and `K5(x)` all hold.

*Proof.* (=>) Theorem 4 gives `K1(x)` and `K3(x)` on a neighbourhood; the certificate itself is the
box chain, that is `K5(x)`. (<=) `K5(x)` is a certificate; `K1`, `K3` are what its bounds mean.
QED.

The content is the forward direction (Theorem 4): every robust certificate forces `K1` and `K3`.
The backward direction is `K5`, which is not automatic: the rotation model below has `K1` and `K3`
at every point yet no closed graph of boxes traps any start. So the three conditions are not the
same condition.

**The frontier, with the recursion-theoretic calibration by reading (J7).** In the language of
`b4-a-admission-t3-coverage-or-hardness`: `K1` and `K3` together are the geometric form of `BND`,
the `Pi_1` half (a computable diameter modulus, with a margin, on a neighbourhood); `K5` (a finite
certificate) is the geometric form of `MOD`, the r.e. half; membership in `B` is decidable relative
to the promise `X` iff both halves hold, on a neighbourhood of the start, that is `MOD ∧ BND`. (The
identification is an analogy, not an equivalence: `K1` and `K3` as stated are existence statements,
whereas `BND` additionally demands a modulus computable and uniform in the bit length of the start.)
That
`K1`, `K3`, `K5` are each open is exactly the statement that neither half is proved for the
three-body flow. The obstruction is pinned at three named places: no effective threshold at `N`
(`K1`), no robust margin on the asymptotic floor (`K3`), no format-compatible boundary of the core
(`K5`). The reverse implication from a bare decision procedure to a computable modulus is **not**
asserted: `sup_t D` is not a computable function of the start in general, so the modulus in `K1` is
an extra demand (J7).

## 7. Proposition 6: K1 is a non-compactness phenomenon

**Proposition 6.** If the invariant set `M` containing the starts is **compact** and lies in `B`
(so every orbit in `M` has `g >= d`), then `N_M` is empty: `K1` holds, and every interior point
in `M` lies in the uniform part `G_M`.

*Proof.* Every orbit lies in `M`, and `M` in `B`, so `g >= d` along it, while
`sup_t D(y,t) <= diam(M) =: L < infinity` for every `y` in `M`. Then `F_L` contains all of `M`,
so its relative interior in `M` is all of `M`; hence `N_M` is empty. QED (hand proof; the program
checks a finite instance,
`a_compact_level_has_no_boundary_exception`).

**The three-body negative-energy level is not compact.** Take a bound pair at internal energy
`E_pair < 0` and put the third body far away at distance `rho` with a small speed; the total energy
stays in a fixed negative interval while the configuration diameter grows like `rho` (J8). So
points of the level have arbitrarily large diameter, the level is non-compact, and Proposition 6
does not apply. The far body can make a large excursion and return, which is the structure of node
O. Thus:

**Corollary 6.1.** `K1` for the three-body problem is a statement about near-parabolic outer
excursions: it fails only at an interior point of `B` every neighbourhood of which contains an
orbit whose outer excursion is large but which still returns. That is the O/P boundary.

**Remark (why a pinch does not settle K1).** To make `N` nonempty one wants an interior point `p`
of `B` every neighbourhood of which holds bounded orbits of arbitrarily large diameter. In every
explicit planar model with the "pinch" shape (a foliation of closed curves through a common
tangency locus) that I tried, the large-diameter orbits accumulate exactly on the tangency locus,
whose orbits are themselves unbounded (or reach the collision in finite time); that locus is
therefore on the boundary of `B`, not in `int B`, and the model has `N = empty` (the pinched
circles-with-a-common-tangent-locus model of `r2-g9` is one such; the spiral model of
`c4-t3-s3-l2` is another with no bounded orbit at all). So `K1` is not refuted by a pinch. Whether
`N` is empty for every smooth planar flow with all orbits bounded is a tameness question I did not
settle; the three-body escape structure, which is genuinely non-planar, is where `N` can be
nonempty. This sharpens `K1` rather than closing it.

## 8. The edge: the Zariski hull and K4

A start on the edge of `B` is not in `int B`; Theorem 4 does not apply to it in `P`. The correct
ambient set is the smallest invariant algebraic variety through `x`.

**Proposition 7 (the algebraic hull).** For a start `x` let `I_x` be the ideal of real polynomials
`f` with `f(Phi_t x) = 0` for all `t` where the orbit exists, and `V_x` its zero set. Then (a)
`L I_x` is inside `I_x`; (b) `V_x` is flow invariant, contains the orbit, and (c) every invariant
real algebraic variety through `x` contains `V_x`. (Hand proof; program sorry
`the_zariski_hull_of_an_orbit_is_the_smallest_invariant_variety`; uses analyticity of the flow of a
polynomial field, J10.)

**Corollary 7.1 (t2 Theorem 5 at the edge).** If a witness of the `t2` Theorem 5 kind accepts `x`,
then `x` is in the relative interior of `B` inside `V_x`. With `V_x` equal to the whole level `M_c`
this forces `x` in `int_M B`; with `V_x` a proper subvariety, `x` needs only be in `B` relative to
`V_x`.

**The edge question, exact (K4).** For a rational start `x` with `V_x = M_c` — the generic case off
the thin set `Z(c)` of `c4-t3-s2-l6` (J6, conditional on A1 and Dens) — the hull gives no proper
variety, so Corollary 7.1 forces `x` into `int_M B` and the interior theory of Sections 2 to 6
applies. Hence:

> **K4.** Is there a rational `x` in `B` that is not in the relative interior of `B` in its own
> hull `V_x`? Equivalently, for `V_x = M_c`: is every rational bounded start an interior point?

`K4` is open. Rational starts are countable and dense; the edge is a countable union of analytic
submanifolds; a countable set can lie in, or miss, a null analytic set, so measure and category
arguments say nothing (`r2-g9-t3-rational-points-on-thin-sets`, and the `r7` remark it rests on,
read in `r2-g9`). A Diophantine argument would be needed, and none is supplied.

**The Euler example fixes what K4 does not say.** Equal masses, `G = 1`, the scale-1 Euler start:
body 2 at the origin at rest, body 3 at `(5,0)` with velocity `(0,1/2)`, body 1 at `(-5,0)` with
velocity `(0,-1/2)`. It is rational, its orbit is the whole circle of radius 5, and four polynomials
generate an invariant algebraic curve `V0`; on `V0` the gaps are `5, 5, 10` and the energy is
`-1/4`. This is an exact finite **variety** certificate even if the start is an edge point. The
algebra is checked in `r2-g9`; it is read, not re-proved here. So Theorem 5's format separation is
real: the variety format (t2 D2) certifies such a start, while the robust formats (D3, D4) need
`K1 ∧ K3`.

**Proposition 8 (barrier needs a Darboux polynomial).** A vector barrier that traps a compact set
with `x` in its interior forces a non-trivial Darboux polynomial `L h = kappa h` whose real zero
set has a hypersurface piece in the boundary of the trapped set. (Hand proof with the real
algebraic geometry of J4; program sorry
`a_barrier_with_a_bounded_region_needs_a_darboux_polynomial`; quoted, not read.) So `K5` for the
barrier format asks for a Darboux polynomial of the lifted three-body field that bounds a compact
region; whether one exists besides the known integrals is open.

## 9. The rotation model: the closed graph fails at an interior point

Model M1: `u' = -(1 + u^2 + v^2) v`, `v' = (1 + u^2 + v^2) u` on the plane. Every orbit is a
circle of radius `r` traversed at angular speed `1 + r^2`; every start is bounded, so `B` is the
whole plane and every point is interior (`K1` and `K3` hold everywhere). The polynomial `r^2` is a
first integral, so the barrier format (t2 D3) certifies every start; a closed graph of boxes does
not (Proposition 9 of `r2-g9`, read). The program re-checks the two exact facts the argument uses:
`r^2` is a first integral (`the_rotation_model_has_a_polynomial_first_integral`) and the turn angle
per unit time is strictly increasing in the radius
(`the_turn_angle_per_unit_time_is_strictly_increasing_in_the_radius`), so uncountably many turn
angles must be rational multiples of a whole turn to be trapped by finitely many box edges.

What this shows: `K1` and `K3` do not imply `K5`. The three conditions of Theorem 5 are genuinely
independent, and the natural route from "interior point with a uniform bound and a margin" to
"finite closed graph of boxes" fails. M1 is a model, not a three-body statement; for the
three-body field the barrier needs the Darboux polynomial of Proposition 8.

## 10. Reduction table: what each open item blocks

| Item | Exact statement | Blocks |
| --- | --- | --- |
| K1 | every interior point of `B` has a local uniform diameter bound (`N = empty`) | Theorem 5(i); automatic on a compact invariant set inside `B` (Prop 6), open here |
| K2 | `int_M B` is nonempty for the rational shells | if empty, the interior case is vacuous and only K4 remains |
| K3 | every interior point has a local strict gap margin `delta > 0` | Theorem 5(ii); **false in general (Thm 2)**, open for the three-body flow |
| K4 | no rational `x` in `B` lies outside the relative interior in its hull `V_x` | the edge case, via Cor 7.1 and J6 |
| K5 | every uniform-part point has a box-compatible or Darboux boundary | Theorem 5(iii); fails for graphs in M1 |
| Zinc | Prop 7 (Zariski hull) | the edge reduction |
| Darb | Prop 8 (barrier needs a Darboux polynomial) | the barrier format of K5 |
| Baire | Thm 1 (r28) — **discharged by hand** | nothing; kept as a sorry only because chemlean has no Baire category |
| Margin | Thm 2 — the general "uniform `n, delta`" claim is **refuted** | the strengthening of r28 |

`K1`, `K3`, `K4`, `K5` (for the three-body flow) are statements that are not shown and not refuted
here. The parent T3 for the kind `B` is reached by Theorem 5 only if `K1`, `K3`, `K5` hold on all
of `int B` and `K4` holds on the edge; then every rational bounded start has a finite robust
certificate. None of that is proved, and none of it is refuted.

## 11. What this leaf does not do

* It does not prove or refute `K1`, `K3`, `K4` or `K5` for the three-body flow. It discharges the
  `r28` sorry (Theorem 1) and **refutes** the task's `n, delta` package as a general claim
  (Theorem 2): `n` holds, `delta` can fail.
* It does not prove the rotation model's behaviour is realised by the three-body field.
* It does not prove A1 or Dens (J6); it uses them by reading.
* It does not run ruff, pytest, or `--sorries` on `general_theorem.chem.py`. It writes only the two
  files named at the top.

## Sorries listed by the program

1. `a_bounded_open_set_has_a_dense_open_part_with_a_uniform_bound` — Theorem 1, hand proof in
   Section 2 (r28, discharged by hand; chemlean has no Baire category).
2. `a_finite_certificate_accepts_only_the_uniform_part` — Theorem 4, hand proof in Section 5.
3. `the_zariski_hull_of_an_orbit_is_the_smallest_invariant_variety` — Proposition 7, Section 8.
4. `a_barrier_with_a_bounded_region_needs_a_darboux_polynomial` — Proposition 8, Section 8 (J4).
5. `a_closed_graph_of_boxes_cannot_trap_in_the_rotation_model` — the multi-time case of
   Proposition 9; only a sketch, Section 9.
6. `the_locally_uniform_bound_holds_at_every_interior_point` — K1, open (Section 7).
7. `the_gap_margin_is_positive_at_every_interior_point` — K3, open for the three-body flow; the
   general claim is refuted by Theorem 2 (Section 3).
8. `every_uniform_part_point_has_a_box_or_barrier_certificate` — K5, open (Section 6).
9. `no_rational_start_in_the_boundary_with_a_zariski_dense_orbit` — K4, open (Section 8).

Sorries 6 to 9 stand for **every case** and are not replaced by finitely many cases.

## Checks run

* `uv run chemlean three_bodies/leaves/b4-a-admission-t3-certificate-boundary.chem.py`:
  `not finished (21 theorems; resting 9 on sorry, 6 on assumptions)`; no theorem false; of the 21
  theorems, 9 rest on a `sorry`, 6 rest on a `given`, and the remaining 6 are checked outright.
* `uv run chemlean --sorries ...`: the nine names above.
* Not run here: ruff on the whole tree, pytest, `general_theorem.chem.py --sorries` (deferred to
  the final judge). `uv run ruff check` and `ruff format --check` on this one file: clean.
