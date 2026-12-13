# r2-g2-m1-assembly-with-s2-interface: closing the planar case, and what S2 must supply

Node M1 of `LEAF_B.md`, kind reduction. Status: **reduced**. The statement as given is
**ill-posed in three places**, and it does not follow from A1 to A5 as written. A corrected
assembly is proved from five named hypotheses (A1 to A6). It is a pure reduction. Nothing here
proves M1, S2, the spatial case, or the polar band.

## Joins made by reading, and sources

Joins no program checks:

- **J-A1.** The planar reduction is taken from `r2-g2-m1-planar-slow-reduction.md`. I read
  its sections 1 to 10. Its own hand joins (J-OC, J-REV, J-RET, J-RETRO, J-SEC) stay hand joins.
- **J-A2, J-A4: leaves not in this repository.** `r2-g2-m1-leg-is-secular-flow` and the
  Moser trapping leaf are **not present** in this checkout (`ls three_bodies/leaves` shows
  neither). I have not read them. Their statements are taken from the task text only. Every
  claim below about A2 and A4 is a claim about the words of the task.
- **J-A3.** The level-set floor leaf `r2-g2-m1-secular-level-set-floor.md` exists. I read
  its sections 1, 2, 5, 6, 7. It treats the **fixed-axis** model, where the planar case is
  trivial (`e` constant, section 6.2 there). It is not the floor for the planar slow flow
  with a moving outer axis. A twist leaf does not exist. The twist coefficient is stated
  "NOT shown" in the planar leaf (section 8, item 1).
- **J-A5.** Hypothesis. No leaf supplies it.
- **J-TOP.** One topological step (section 4, step 3) is proved by hand here. It is not formalised.
  The chem file holds it as a `sorry`.
- **J-CLASS.** That the per-trip bounds below are all the leaves give is read, as in
  `m1o-no-summable-shortcut`.

Sources.

| Source | Status |
| --- | --- |
| `LEAF_B.md` node M1, section "B to the encounter problems" | **read** |
| `leaves/README.md` | **read** |
| `m1o-no-summable-shortcut.md` | **read** in full. Not rechecked. |
| `r2-g2-m1-planar-slow-reduction.md` | **read** |
| `r2-g2-m1-secular-level-set-floor.md` | read, sections named above |
| `m1o-reentry-same-pair-gap-floor.md` | read: header, Theorems A and B as stated, no proof rechecked |
| Moser twist theorem (1962), Herman, Rüssmann | recalled, **NOT read**. Nothing rests on a stated constant. The theorem is hypothesis A4. |
| Arnold ch. 8, Meyer-Marsden | recalled, **not read** (as in the planar leaf) |

A float run is evidence, not proof. This file uses none. Every number in the chem file is an
exact fraction.

The chem file `r2-g2-m1-assembly-with-s2-interface.chem.py` has 13 theorems. Nine pass on exact
arithmetic. Four rest on named `sorry`s: the topological step, A4, A6, A5.

## 0. Verdict in six lines

1. **A5 as written cannot hold in the box of M1.** The compact phase is not near the
   identity (section 3). The correct interface is smaller (section 3, A5').
2. **"Commuting with the reversing symmetry" is wrong.** The true condition is
   `rho Psi rho = Psi^-1` (section 3). The chem file checks the model case.
3. **The 2-dimensional picture needs L kept exactly.** The true return map is 4-dimensional.
   Invariant circles of a 2D map do not trap a 4D orbit. A1 to A5 as written do not give
   confinement for all `n`. A **sixth hypothesis A6** (L confined for all trips) is needed
   (section 2). It is as strong as the margin of M1 itself.
4. With A1, A2, A3, A4, A5', A6 the planar claim is proved by a short argument (section 4).
5. If A4 fails, the per-trip loss is of order `S^-3/2` and the margin is lost in about
   `S^(3/2)` trips. The pattern is given in section 6.
6. The assembly does not prove S2, the spatial case, the polar band, or any orbit with
   unbounded peaks (section 5, item 4).

## 1. The assembly as the task states it

Planar, `G = 1`. Notation as in the planar leaf: pair `(L, l, G, g')`, outer
`(R, P_R)`, `J` and `E` exact integrals, section `R = S`.

- **(A1)** Planar slow reduction: for `S >= S_N` the excursion map `P` (outward crossing to
  inward crossing) is within `S^(-3(N+1)/2)` of `(L, l + Omega, Phi_{N,L})`, with `Phi_{N,L}`
  exactly area-preserving and reversible (planar leaf, Theorem R, section 9 (a'), (b')).
- **(A2)** The leg is the time-`tau` flow of a secular Hamiltonian, with `tau_n` uniform in the
  unbounded peaks `M_n`. (Taken from the task. Leaf absent.)
- **(A3)** A twist leaf and the level-set floor leaf.
- **(A4)** Moser trapping, non-autonomous form.
- **(A5)** S2 interface: `Psi`, the map from the inbound crossing to the next outward
  crossing with the same pair nearest, is exact area-preserving, `O(S^-3)`-close in `C^l` to
  the identity on the slow annulus, and commutes with the reversing symmetry.

Claim: for `S >= S_*(masses, d)` and all launch data between the two invariant circles bounding
`K_d`, the orbit stays in `K_d`, so `sup e_n <= 1 - d/a0 - eta`, and the common margin of M1
holds for all returns, planar case.

## 2. What is wrong with the claim as written

### 2.1 The reduction is 4-dimensional (hidden hypothesis A6)

The planar leaf says (F1, section 2): the section is 4-dimensional, `(L, l, G, g')`. The
2-dimensional area-preserving map `Phi_{N,L}` exists **at fixed `L`** and for the **normal form**
(F4). For the true flow:

- `L` changes along the excursion by `O(S^-3)` (planar leaf section 5, item 3; `DI` of
  `m1o-reentry`).
- The remainder per excursion is `S^(-3(N+1)/2)`, not zero (section 5, "What is NOT claimed").
- The compact map does not keep `L` (planar leaf section 7).

An invariant circle of a 2D map traps an orbit of that 2D map. In 4 dimensions an invariant
2-torus does not separate the energy level, and no trapping follows from it. So
"orbit stays between two invariant circles for all `n`" has content only if `L` is kept
exactly, or `L` is shown confined by another argument. Without that, `L_n` can drift
`O(S^-3)` per trip with free sign. That is the class of `m1o-no-summable-shortcut`
applied to `L` instead of to the gap. The chem file checks the arithmetic of the crossing
(`a_drift_of_L_of_size_S_minus_3_per_trip_moves_a_by_order_one_in_S3_trips`).

The floor is `a(1 - e) >= d + eta`. It is stated with `a0`. If `a` falls to
`a0 (1 - delta)` at the same `e`, the gap falls below `d + eta`
(`gap_floor_follows_from_the_eccentricity_bound_with_a_fixed`, exact).

**A6 (added).** For every trip `n` the pair energy is kept: `L_n = L_0`. Or in the weaker form
used below: there is an interval `[L_-, L_+]` with `L_n` in it for all `n`, and the circles of
A4 exist for every `L` in the interval and are carried along (this weaker form needs a
statement about the whole family that nobody has proved, so the argument below is given
for the exact form).

A6 is a strong hypothesis. By the exact integral `E`, `L` fixed is the same as the outer
energy fixed, which is the M1 margin `u`. So A6 assumes the margin is conserved. It is not
a harmless closure. What the assembly really shows is: **given** a conserved `L`, the
shape `(G, g')` is trapped. The harder half, trapping `L`, is not reduced here.

### 2.2 A5 is not near the identity in the M1 box

The planar leaf section 7 says: in the M1 box the outer pericentre is of order `h^2/M0 = O(1)`.
The third body then passes through the compact phase, "H is not a small perturbation", and
"C is not near the identity. The 2-dimensional annulus is not an invariant set of F."
The tide at an order-one pericentre `r_p` against the tide at the section: `(S/r_p)^3`
(`tide_at_a_pericentre_of_order_one_is_far_above_the_tide_at_the_section`). So an `S^-3`
closeness cannot hold for the map through the compact phase in that box. A5 can hold only
where the outer body never comes closer than a fraction of `S`. That is the "hierarchical
regime" of the planar leaf (section 7, last bullet), which is **not** the regime of the M1
launches. In that regime there is no compact phase, and A5 is about the leg only.

So A5 as stated is a hypothesis that S2 would have to **prove false in the main M1 box**.
It is therefore not an interface that S2 can supply. The corrected interface is A5' below.

### 2.3 The size count

The planar leaf (section 8) gives, for the half map: twist `S^(-1/2)` (outer swept angle,
non-vanishing not shown), kick in `G` of size `S^(-3/2)`. The task's `O(S^-3)` for `Psi` is
smaller than both. Ratios, exact exponents: kick/twist `S^-1`, `Psi`/twist `S^(-5/2)`,
`Psi`/kick `S^(-3/2)` (`size_ratios_of_the_leg_terms_are_negative_powers_of_S`). So the
count is consistent **if** A5 holds. The ratio `Psi - id` over twist is what a twist theorem
needs to be small. That ratio is `S^(-5/2)`. The constant in the twist theorem is not
computed (A4).

### 2.4 "Commuting with the reversing symmetry"

The planar leaf (Lemma 4.1, Corollary 4.2, section 4): `rho P rho = P^-1`, and the return map
is a product of two involutions. If `Psi` commuted with `rho` and were near the identity then
`Psi = rho Psi rho = Psi^-1`, so `Psi^2 = id`. An involution near the identity is the
identity (linear case: rotation by a small angle is not its own inverse). The chem file checks
`rho Psi rho = Psi^-1` and `rho Psi != Psi rho` for a rotation with `cos = 3/5`, `sin = 4/5`.
The correct requirement is reversibility.

## 3. The corrected interface

**A5' (what S2 has to supply).** In the hierarchical regime, or on any family of launches
where the outer pericentre exceeds `theta S` with `theta > 0` fixed:

1. `Psi` is a symplectic map of the 4-dimensional section (this is automatic for the
   Poincaré map of a Hamiltonian flow between sections, planar leaf Lemma 3.1).
2. `rho Psi rho = Psi^-1` with the `rho` of the planar leaf (reversible, not commuting).
3. `Psi` keeps `L` (A6), and in the `L`-fixed, `l`-independent form it is a map of the
   2D annulus `(G, g')`, exactly area-preserving, with `|Psi - id|_{C^l} <= C S^-3` **in the
   coordinates of the normal form**, and the same uniform in `M_n` of A2.

For the M1 box, with order-one pericentre, no such `Psi` exists, and the interface is
**empty**. What S2 then has to supply is not near-identity at all. It has to prove that the
compact passage maps the admissible annulus into itself. That is the real content of S2 and
is not reduced here. This file only fixes what the dependency looks like.

## 4. The corrected assembly, proved from A1 to A6

**Theorem (conditional).** Assume:

- **A1** as in section 1.
- **A2** the leg is the time-`tau` flow of one autonomous 1-degree-of-freedom Hamiltonian `K`
  in `(G, g')`, so it preserves the level curves of `K`, with `tau_n` in a fixed compact
  interval uniformly in `M_n`.
- **A3** the level curves of `K` that lie in the annulus `A_d := {(G, g') : e <= 1 - (d + 2 eta)/a0}`
  are essential closed curves, and `K` has non-zero twist there.
- **A5'**, including **A6**.
- **A4** for the 2D return map `F = Psi o P`: for `S >= S_*` there exist two essential
  `C^1` Jordan curves `Gamma_- , Gamma_+` in `A_d`, each with `F(Gamma_pm) = Gamma_pm`,
  the region `B` between them contains all launch data.

Then for every launch in `B` and every `n >= 0`, the `n`-th return lies in `B`, and
`sup_n e_n <= 1 - (d + eta)/a0`. In particular `a_n (1 - e_n) >= d + eta` for all `n`.

*Proof.*

1. **`F` is a homeomorphism of the cylinder.** `P` is a diffeomorphism onto its image, with
   inverse given by the reversing symmetry (`P^-1 = rho P rho`, planar leaf Corollary 4.2),
   and the same for `Psi` by A5'(2). So `F` is invertible on the cylinder
   `T x [G_1, G_2]` where it is defined. This uses A1 only for the existence of `P` and for
   `L` kept (A6).
2. **Where the circles are.** By A4, `Gamma_pm` lie in `A_d`.
3. **Trapping (topological step, J-TOP).** Let `B` be the closed region between `Gamma_-`
   and `Gamma_+`. It is a compact annulus. `F` is a homeomorphism fixing `Gamma_-` and
   `Gamma_+` as sets. The complement of `Gamma_- union Gamma_+` in the open cylinder has exactly
   one component with compact closure: the one between the curves. A homeomorphism maps
   components to components, and compact closure to compact closure. So `F(B) = B`. By
   induction `F^n(x)` is in `B` for all `n >= 0`. (Proof uses nothing about twist.)
4. **From `(G, g')` to `e`.** At fixed `L` (A6), `e^2 = 1 - G^2/L^2` is a function of `G` alone,
   and `a = a0` by A6. `B` is inside `A_d`, so `e <= 1 - (d + 2 eta)/a0` there. Hence
   `a0 (1 - e) >= d + 2 eta >= d + eta`. The arithmetic is exact
   (`gap_floor_follows_from_the_eccentricity_bound_with_a_fixed`). []

What the proof used: A6 for steps 1 and 4, A4 for step 2, J-TOP for step 3. A2, A3
are used **only** to supply A4 (where the circles exist and lie). A1 supplies only that `P`
is a well-defined reversible map. So the theorem is: **A4 and A6 are the whole content.** The
rest is bookkeeping. This is the reduction.

**Corollary (common margin).** By A6, the outer energy `E - m_red I` is constant, so the
pair margin `u = m_red I - E` is the same at every trip. The `u >= u_min > 0` of the task
cannot hold as `S` grows (planar leaf F2); it is replaced by `S u >= c`. The common margin of
M1 is therefore a statement about the gap `eta`, as above, and `S u` constant.

**Consequence for unbounded peaks.** The curves `Gamma_pm` lie in the set where the
excursion map is defined, which is `c = S R'^2 < 2 gamma` (below the parabolic value;
`c = 2 gamma` is `M = infinity`). `c` is continuous on `B` (compact), so `c <= c_max < 2 gamma`
on `B`, and the peak is bounded: `M_n <= S/(1 - c_max/(2 gamma))`. So the conclusion
**contains** a bound on the peaks. An orbit with `M_n -> infinity` is never inside `B`. The
assumption of A2, "uniform in unbounded `M_n`", is needed only to make the box for A4
uniform up to the parabolic edge. The theorem does not cover the O side. It covers the
bounded orbits of B.

## 5. What this assembly does NOT prove

1. **S2 is not proved.** A5' is a hypothesis. In the M1 box it is false (section 2.2). The
   compact passage, the infinite compact tail and switches are untouched.
2. **A6 is not proved.** It is as strong as the margin of M1. The no-summable lemma applies
   to it (section 6, pattern P2).
3. **The spatial case is not covered.** All of it is planar: the reduction (A1) is planar,
   the outer pole `N` is a plane vector, `G` is signed `s_z`. In the spatial problem the
   reduced space has more dimensions, `Theta` and `F` of the level-set leaf are the
   fixed-axis integrals and there is no 2D annulus. Nothing here is said about it.
4. **The polar band** (subtree H) is not covered. The planar floor excludes it. The level-set
   leaf shows the polar plane `Theta = 0` is never admissible (section 6.1 there). That
   is not a proof for H.
5. **Orbits with unbounded peaks** are not covered (end of section 4).
6. **A2, A3, A4 are unverified.** Their leaves are absent here. The twist `d Delta phi / d G`
   is "NOT shown" in the planar leaf. A4 for a single autonomous `F` is the classical twist
   theorem and needs `C^l` closeness with `l` large and a twist bound. Neither is computed.
   The non-autonomous form is needed only if the family of maps changes with `n`. Under A6 the
   map is autonomous: `c_n` is a function of the point of the annulus, since `E`, `J`, `L` are
   fixed. So a Moser theorem for one map is enough. If A6 is weakened to a slowly drifting
   `L`, the non-autonomous form is needed and trapping is **not** a consequence of
   applying the twist theorem to each map: the invariant circles of map `n` and of map
   `n+1` differ by about the drift, and an orbit crosses from one family to the other.
   A common pair of curves for the whole family is part of the hypothesis (A4 as written
   above: curves fixed by `F` itself).
7. **No new `sorry` of `general_theorem.chem.py` is touched.** I did not run `--sorries` there.
   This file does not change it.

## 6. Dropping A4 reintroduces the divergent counterexample

The shortcut lemma `m1o-no-summable-shortcut` shows that the per-trip bounds alone do not
keep one margin. Its class A has `|d_n| <= C R_n^-3`. Here the per-trip bound is larger,
so the class must be enlarged. I re-prove the dichotomy for a general per-trip bound.

**Class B(rho).** Real numbers `u_n` with `u_{n+1} = u_n + d_n` and `|d_n| <= rho_n`,
`rho_n > 0` given.

**Claim.** If `sum rho_n = T < infinity` then `|u_n - u_0| <= T` for all `n`. If
`sum rho_n = infinity` then `d_n = -rho_n` is in class B and `u_n -> -infinity`.
*Proof.* Triangle inequality, and the definition of divergence. (Same as section 3 of the
shortcut lemma; the chem file checks the telescoping case
`class_B_dichotomy_for_a_fixed_per_trip_bound`.) []

**What the leaves give per trip, without A4.** From `m1o-reentry-same-pair-gap-floor`:

- Theorem A: the gap falls by at most `C S^(-3/2)` per same-pair trip.
- Theorem B: a planar launch family loses `c S^(-3/2)` on the inward leg, and the exponent
  is sharp. So `rho = S^(-3/2)` is both a bound and attained for a single trip.

With `S` fixed, `rho_n = rho` constant for every `n`. The sum diverges for any fixed `S`
(chem file `loss_is_not_summable_for_any_fixed_S`, exact on a grid). This is a stronger
failure than the shortcut lemma, which needed `R_n -> infinity` with slow growth.

**Pattern P1 (A4 fails, leg kicks are not cancelled).** The realised pattern is the
orientation-independent loss
`d_n = - C S^(-3/2)` for every `n >= 1`. Then

    gap_n = gap_0 - n C S^(-3/2),

and the gap is at most `d + eta` at the first
`n_* = ceil( (gap_0 - d - eta) S^(3/2) / C )`. The chem file checks this first crossing for
`S^(3/2) in {8, 125, 1000}`, `C in {1, 3/2}`, `gap_0 = 1/2`, level `1/5`
(`constant_loss_pattern_crosses_the_floor_at_the_predicted_trip`). For fixed masses and fixed
`gap_0 - d - eta > 0` this is of order `S^(3/2)` trips. So the floor of M1 is lost after a
finite number of returns.

The orientation part. In Theorem B the sign of the spin change is the sign of
`(P.N0)(Q.N0)`; the opposite orientation reverses it (m1o-reentry section 6). The quantity
that fails to cancel in P1 is the one with a fixed sign for the launch family used; the pattern
P1 is the worst case allowed by the bounds. The oscillating variant of the shortcut lemma
(section 4 there, with `|d_n| = C S^(-3/2)` and signs by blocks) also lies in class B and
gives `limsup = +infinity`, `liminf = -infinity`.

**Pattern P2 (A4 fails but the leg is an exact secular flow; only `Psi` moves).** Then
`|d_n| <= C S^-3` and constant. The first crossing is at
`n_* = ceil( (gap_0 - d - eta) S^3 / C )`
(`even_the_best_case_S3_per_trip_crosses_after_order_S3_trips`). It is later, and
still finite. So the leaf A5 alone, with `S^-3`, does not close M1 either.

**What is not claimed.** P1 and P2 are members of class B. That the real planar flow realises
either is **not** claimed. This is the `sorry` `a_real_orbit_realises_a_divergent_member`
of the shortcut lemma. The point is the converse: no proof built from per-trip size bounds and
reversibility cancellation at first order can exclude P1 or P2. A4 is the only item in the list
that couples the signs of the `d_n` across trips (it does so by confining the orbit
in `B` independently of the sizes of the steps). So **A4 is necessary for this route**, as
stated for the shortcut lemma in its section 5.

## 7. The corrected statement, in one place

**Assembly'.** Planar. Let A1 (planar slow reduction), A2, A3 (floor and twist), A4 (circles of
`F`), A5' (interface, `L` kept, reversible) hold. Then for `S >= S_*` and launches in the
region `B` between the circles, all returns lie in `B`, `sup_n e_n <= 1 - (d + eta)/a0`, `a_n = a0`,
and all peaks are bounded by `S / (1 - c_max / (2 gamma))`.

Not proved: A2, A3, A4, A5', A6 (the first four have no leaf in this repository; A5' is
empty in the M1 box; A6 is as strong as M1's margin).

## 8. Which hypotheses are hand joins

| Hyp. | Status |
| --- | --- |
| A1 | **Hand joins** J-OC, J-REV, J-RET, J-RETRO, J-SEC (planar leaf); 6 named `sorry`s there; covers `P` only |
| A2 | **Not read; leaf absent.** Taken from the task text. Hand join. |
| A3 | Floor: leaf exists, other model. Twist: **not shown**. Hand joins. |
| A4 | **Not read; leaf absent.** Hand join (Moser twist theorem, constants not computed) |
| A5 | **False in the M1 box** as stated. A5' is a hypothesis; nobody proves it. |
| A6 | New. **Open.** Equivalent in strength to the margin of M1 |
| J-TOP | Hand proof in section 4. Not formalised. One named `sorry`. |

## 9. Smaller exact statements this leaves

1. **(S2-box)** In the M1 box (pericentre `O(1)`), the compact map `C` sends the admissible
   annulus into a set from which the next excursion again satisfies (K). Not near identity.
2. **(A6)** `L` stays in a compact interval for all trips. Equivalent to M1.
3. **(Twist)** `d Delta phi / d G != 0` on the annulus, with `Delta phi = integral h R^-2 dt`.
4. **(Moser)** Explicit `l` and constants in A4 for the `F` of item 1 in the hierarchical
   regime. Textbook; unread here.
5. **(Floor, planar, moving axis)** The `e_max` of a level curve of `K_1` of the planar leaf
   (equation (2) there), which is not the fixed-axis level-set floor.
6. **(Leaves)** Write the missing leaves `r2-g2-m1-leg-is-secular-flow` and the Moser one.

## 10. Checks run

`uv run chemlean three_bodies/leaves/r2-g2-m1-assembly-with-s2-interface.chem.py`: 13 theorems,
nine proved, four resting on a `sorry`. `--sorries` lists exactly: the topological step, A4, A6,
A5. I did not run `--sorries` on `general_theorem.chem.py`, the full tests, or ruff (not asked).
