# Lemma r2-g2-m1-spatial-obstruction (serves g2-m1, kind impossibility)

Status: **reduced.** The statement is partly ill-posed (section 1). What is proved is a count, an exact
identity, a finite-horizon bound and a model that shows the two natural second integrals are different
(sections 2 to 5). Whether the real 4D map is integrable, or has Arnold diffusion, is **not decided**
and cannot be by the methods here (section 6). The weaker conclusion that is available is in section 7.
Checks: `r2-g2-m1-spatial-obstruction.chem.py` (16 theorems, 4 named `sorry`).

## Joins made by reading, and sources

Joins that no program checks:

- **J1.** The reduction count uses the free-action count for SO(3) and the normal-form elimination of
  the pair (L, l). Freeness on the box is read, not shown. The program checks the arithmetic only.
- **J2.** `J = G + ell`, `ell = mu_o Y x Y'`: the Jacobi split of the total spin, read from
  `r2-g2-m1-planar-slow-reduction` section 1. The program checks the vector identity that follows.
- **J-LEG.** Over one outer leg the frozen-axis integral `j.N_eff` is conserved up to `O(S^-5/2)` (equal
  masses). Read from `r2-g2-m1-leg-is-secular-flow`, where it is conditional (lemma AV, sublemma 1).
  Named `sorry`. Nothing below uses its size, only its form.
- **J-S2.** The compact phase (inward crossing to next launch) is node S2 and is open. I use no fact
  about it. In particular I do not know how far it turns the outer apse.
- **J-NI.** The near-integrable model of section 5 is a hypothesis, not a theorem about the real map.

Sources.

| Source | Status |
| --- | --- |
| `r2-g2-m1-planar-slow-reduction.md` (header, sections 1, 2) | **read.** Count, Jacobi split, box (K). |
| `r2-g2-m1-moser-trapping-planar.md` (sections 1, 4, 7, 8, 9) | **read.** Lemma A, Lemma A', question Q2. |
| `r2-g2-m1-leg-is-secular-flow.md` (sections 0 to 2) | **read.** Turning angle `psi = O(h/sqrt(gamma S))`, `Q_out`, `F6`. |
| `m1o-quadrupole-secular-classification.md` (header, sections 1, 2) | **read.** `H = j.N` conserved, polar plane. |
| `LEAF_B.md`, `leaves/README.md`, chemlean `language.md`, `sorry.md` | **read.** |
| Arnold diffusion (Arnold 1964, Bernard-Kaloshin-Zhang) | recalled, **NOT read.** Not used for any proof. |
| Nekhoroshev, Poeschel 1993 | recalled, **NOT read.** The exponent below is a recollection. |
| KAM / Moser twist theorem; Bruns, Poincare non-integrability | recalled, **NOT read.** Named `sorry`. |
| Lidov-Ziglin 1976, Harrington 1968 (double average of the quadrupole) | recalled, **NOT read.** Used only as the origin of the question; nothing rests on them. |

No float is used. There is no numerical evidence for any statement here.

## 0. The verdict in short

1. **The trapping argument of the planar leaf does not survive.** It rests on invariant circles that
   separate a 2D annulus. The spatial slow space is 4D (section 2). Invariant 2-tori there do not
   separate. So "KAM trapping" is the wrong kind of closure for the spatial case (section 6).
2. **There is no exact second integral known.** There are two approximate ones, `H = J.N_eff` (valid on
   one leg) and `K = |ell|` (valid after averaging over the apse angle). They are different functions and
   hold in different regimes (section 4). Which regime the real orbit is in is decided by the compact
   phase, which is node S2 and is open.
3. **What the hand count in the task gets wrong.** The 2D reduction is not "the limit `L_out -> 0`".
   Inside the box `L_out <= H_B` the leg turns by only `O(S^-1/2)`, so one leg is frozen-axis for every
   orbit in the box. What breaks the 2D picture is the change of axis between legs, not the size of
   `L_out` (section 1, item 2).
4. **Maximum available by these methods:** a finite explicit horizon in trips, and, under an extra
   hypothesis, a Nekhoroshev-type exponentially long horizon with resonance exceptions. Not "for all n".
   Even the KAM measure result does not reach a given rational start (section 7).

## 1. What is wrong or ill-posed in the statement

1. **"Exponentially long in `S^{3/2}`" is not a proved or recalled form.** The small parameter of the map
   is `tau = c_* S^-3/2` (the secular time of one leg, leaf `leg-is-secular-flow`, C1). A Nekhoroshev time
   would read `exp(c tau^-a) = exp(c S^{3a/2})` for some `a > 0`, with `a` fixed by the theorem (recalled
   for flows with quasi-convexity: `a = 1/(2n)`, so `1/4` for two degrees of freedom, `S^{3/8}` in the
   exponent; **not read**). The count is in trips. It also needs the model hypothesis J-NI.
2. **"2 only when `L_out -> 0`" is wrong in two ways.**
   (a) In the box of `planar-slow-reduction`, `L_out = h <= H_B`. The turning angle of one leg is
   `psi = O(h/sqrt(gamma S)) = O(S^-1/2)`. So one leg is a frozen-axis leg in the whole box, not only in a
   limit. Over a leg the quadrupole kick is `tau ~ S^-3/2`, much smaller than the axis sweep `S^-1/2`.
   (b) The frozen-axis flow is axisymmetric about `N`, but `N` changes from leg to leg. That is the 4D part
   (section 3). And `ell = J - G` is not small along a secular cycle: `G` changes by `O(1)`.
3. **The planar case is not a limit of the spatial one.** In the plane, `N` lies in the orbit plane, so
   `H = j.N = 0` (checked: `planar_case_is_the_slice_H_equal_zero`). It is the invariant slice `H = 0`,
   the polar plane of `m1o-quadrupole-secular-classification`. Outside the polar band `H != 0`.
4. **"Arnold diffusion cannot be excluded by KAM" is true, but it is not a fact about this map.** It says
   that one method fails. It does not say the map diffuses. I prove only the first (sections 6, 7).

## 2. The count (proved up to J1)

Jacobi phase space: 12 dimensions. Fix `J` (3). Divide by the stabiliser SO(2) of `J` (1). Fix `E` (1). Cut
by the section `R = S` (1). Remove the fast pair `(L, l)`: `L` is conserved by the normal form and `l` is
slaved (2). The count is `12 - 3 - 1 - 1 - 1 - 2 = 4` (`spatial_slow_space_has_dimension_four`).
Planar: `8 - 1 - 1 - 1 - 1 - 2 = 2` (`planar_slow_space_has_dimension_two`). The two extra dimensions are
the out-of-plane spin and its node (`the_extra_two_dimensions_are_the_node_pair`).

So the task's "4 if `N` rotates, 2 only in the limit" is replaced by: **the spatial slow space is 4D, always.**
The planar 2D map is the slice `H = 0`.

Coordinates on the 4D space at the crossing: `(G, g, H, h)`. `G` is the spin size, `g` the argument of the
eccentricity vector, `H = j.N`, `h` the node about `N`. A map on this space is an exact symplectic map
of a 4-manifold, i.e. two degrees of freedom in discrete time.

## 3. The exact identity `H = J.N` (proved up to J2)

At the crossing `N = Y/R` and `J = G + ell` with `ell = mu_o Y x Y'`. Then `ell.Y = 0` as a polynomial
identity (`the_outer_spin_is_perpendicular_to_the_outer_position`), so

    J . N = G . N = H        exactly, at the crossing.

(`frozen_axis_integral_equals_total_spin_along_the_axis`). So the frozen-axis integral is **the height of
the outer axis above the plane perpendicular to `J`**, a function of the direction of `Y` alone, because
`J` is fixed. Consequences:

- `H` is conserved along a leg (up to J-LEG) only if `N` stays at one height. Over a leg the axis turns
  by `psi = O(S^-1/2)` about `ell`, and the height of the crossing axis changes by order `psi |G|`. The
  right object is `H_eff = j.N_eff` with `N_eff` the direction at the peak (leg leaf, F4). Its change is
  `O(S^-5/2)` (J-LEG).
- Between legs the axis is `N_eff` of the next leg. In the Kepler picture the outer orbit is closed, so
  the apse repeats. But the compact phase passes the outer body within `O(1)` of the pair (the periapsis
  of an orbit with `ell <= H_B` is `O(1)`), and the apse turns by an unknown angle `beta_n` (J-S2).

## 4. Two approximate second integrals, and why they differ (proved on a model)

Per leg, the tide is axisymmetric about `N`, so `H_eff` is the second integral of the leg map (leg leaf,
J-LEG). After many legs with the axis turning round the outer plane by `beta_n` each time, averaging over
that angle makes the tide axisymmetric about `ell`. Then `K = |ell| = |J - G|` is the second integral.
(That the double average of the quadrupole has this extra integral is the standard Kozai-Lidov fact. I
recall it, I have not read it, and I do not use it as a premise.)

They are different. Model with the tide off: `J = (0, 0, Jz)`, `ell/|ell| = (0, 3/5, 4/5)`, `N_0 = (1, 0, 0)`.
Turn `N_0` a quarter turn about `ell` to `N_1 = (0, 4/5, -3/5)`. Then `H` goes from `0` to `-(3/5) Jz`
(`rotating_the_axis_in_the_outer_plane_changes_H_by_order_one`) while `|ell|` and `J.ell` do not change
(`the_outer_orbit_integrals_survive_the_rotation`). So:

- If the apse turns by `beta_n = 0 mod pi` (the quadrupole is even under `N -> -N`), `H` is the invariant.
- If it turns by an irrational multiple of `pi`, `H` oscillates over its whole range, and `K` is the invariant.
- In between, near rational multiples, the two regimes meet: this is exactly where a resonance of a
  twist map sits.

So "a hidden symmetry of the frozen-axis problem plus the weak `N` drift" gives an integral **only if
the drift `beta_n` is weak** (section 5). Nothing in the repository bounds `beta_n`. The statement that it
is weak is a hypothesis on S2. I could not prove it, and I do not claim it is false.

## 5. A finite horizon in 4D (proved, Lemma A4)

**Lemma A4.** Let `N_n^eff` be the peak axis of trip `n`, `H_n = j_n.N_n^eff`. Suppose along an orbit

- the leg map changes `H` by at most `c S^-5/2` (J-LEG), and
- the axis moves by `|N_{n+1}^eff - N_n^eff| <= delta_n` between legs.

Then `|H_N - H_0| <= |J| sum_{n<N} delta_n + c N S^-5/2`.

*Proof.* `H_{n+1} - H_n = j_{n+1}.N_{n+1} - j_n.N_n`. Split into the leg change (at most `c S^-5/2`) and
`J.(N_{n+1} - N_n)`, using `j.N = J.N` at the crossing (section 3). By the Lagrange identity
`(J.dN)^2 = |J|^2|dN|^2 - |J x dN|^2 <= |J|^2 |dN|^2` (`drift_of_H_per_trip_is_at_most_J_times_axis_drift`).
Sum over `n`. QED. (The orbit has to stay in the box, as in Lemma A of the planar leaf.)

Corollary. If `delta_n <= delta`, then `H` moves by less than `eta` for `N <= eta/(|J| delta + c S^-5/2)`
trips. If `sum delta_n < infinity`, `H` is trapped with loss `|J| sum delta_n`. If `delta_n = O(1)` there is no
horizon at all beyond one trip. This is the 4D form of Lemmas A and A' in the planar leaf, and it carries
the same limits: a power of `S` at best, never "for all `n`".

**Model NI (hypothesis, J-NI).** Suppose the compact phase acts on the slow variables as a rigid turn of
the apse angle `psi` by `Delta(K)` plus an error `O(tau)`, with the leg map analytic in `psi`:

    psi' = psi + Delta(K) + O(tau),     (G, g, K) kicked by tau F(psi, G, g, K).

This is a two-degree-of-freedom near-integrable map with small parameter `tau = c_* S^-3/2`. Its averaged
part (over `psi`) has the integral `K`. If `Delta'(K) != 0` (twist) and the second frequency is steep,
then averaging to order `N` gives `K` conserved to `O(tau^N)` away from the resonances
`m Delta(K) in 2 pi Z`, and a Nekhoroshev estimate (`sorry`, recalled, not read) gives exponentially long
stability in a power of `1/tau` there. At `Delta = 0 mod pi` the regime is the one with `H` conserved.
Both the twist `Delta'(K) != 0` and the form of the error are unknown for the real compact phase.

## 6. Why KAM does not close the spatial case (proved as far as stated)

1. In 2D (the planar map) an invariant circle separates the annulus, so orbits between two circles are
   trapped forever. This is the only way the planar trapping argument works.
2. In 4D an invariant torus of a twist map has dimension 2. A separating set needs dimension 3. A
   smooth one-parameter family of tori has dimension 3, but it is a strip over a **curve** in the plane
   of actions. To close up, the curve would have to be a Jordan curve in the frequency plane that avoids
   every resonance `k.omega = 0`. A Jordan curve not around the origin meets a rational direction, and one
   around the origin meets all of them. So the surviving Diophantine tori cannot make a closed
   separating hypersurface. This argument is by hand and I did not check every step. It is named
   `sorry` (`invariant_two_tori_do_not_separate_four_space`). It is the honest limit the task asks about.
3. So a KAM proof gives: orbits **on** tori are trapped for all time (a set of large measure when the
   perturbation is small). It gives nothing for orbits off the tori, and a given rational start has no
   reason to be on one. `LEAF_B.md` (T3) already notes that an exceptional null set can contain every
   rational point.
4. The remaining ways to trap are an exact second integral (a 3D level set that separates) or an
   effective stability estimate (finite time). I found no exact integral, section 4. Poincare and Bruns
   rule out analytic or algebraic integrals for the full flow, as I recall (**not read**); they do not say
   whether this reduced, approximate map has one. So non-integrability of the 4D map is **not proved**.
5. Arnold diffusion in two-degree-of-freedom near-integrable maps is expected generically near resonances
   (recalled, **not read**). I do not prove that it occurs for this map. I prove only that the method that
   works in the plane cannot exclude it here.

## 7. The maximum available, and the strictly smaller open statements

**Available by these methods**

- (A) A finite horizon, Lemma A4: `H` (and with it the gap floor of the frozen-axis level sets) is kept
  for `N <= eta/(|J| delta + c S^-5/2)` trips. This needs a bound `delta` on the apse turn, which is S2.
- (B) Under J-NI and the twist condition: `K` kept to `O(tau^N)` for about `tau^-N` trips away from
  resonances, and exponentially long (power of `S` in the exponent) by a Nekhoroshev estimate, with the
  resonance layers `m Delta(K) in 2 pi Z` excluded. Resonant layers include the regime `Delta = 0`.
- (C) KAM: a large-measure set of forever-trapped orbits. Not a statement about a given rational start.

**Not available:** a proof for all trips, for all starts in the box, outside the polar band, of the
invariant-curve type. If an all-`n` M1 closure holds in the spatial case, it needs either an exact
integral or a mechanism that is not perturbative, as the task suspected. I found none.

**Open leaves, smaller and precise**

- **Q-S1 (apse turn).** Bound `beta_n` (equivalently `delta_n`) across one compact phase for the real
  system, or show it is `O(1)`. This is S2 and decides which regime of section 4 applies.
- **Q-S2 (twist).** Compute `Delta(K)` for the real compact phase and decide `Delta' != 0`.
- **Q-S3 (J-LEG).** Prove the leg conservation of `j.N_eff` to `O(S^-5/2)`, equal masses.
- **Q-S4 (separation).** A proof of `invariant_two_tori_do_not_separate_four_space`, or a reference.
- **Q-S5 (diffusion).** A diffusion mechanism, a proof of an exact second integral, or an effective
  estimate with explicit constants for one trip. None is available here.
- **Q-S6 (equal-mass symmetry).** Decide whether the equal-mass problem has a reversing symmetry that
  makes the map reversible. It is true of the excursion map (`reversibility-sign-cancellation`), but
  reversibility does not by itself trap in 4D.

## Not done here

No other file was edited. Full tests, ruff, and `--sorries` on `general_theorem.chem.py` were not run.
`--sorries` was run on this leaf's chem file: it lists four `sorry`s (no-separation, Nekhoroshev for maps,
Arnold diffusion not excluded, J-LEG).
