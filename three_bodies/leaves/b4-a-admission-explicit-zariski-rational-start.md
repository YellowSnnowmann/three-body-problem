# An explicit Zariski-rational start: admission, and the local-solvability gap (leaf b4, node A)

Serves node A of [LEAF_B.md](../../LEAF_B.md) (initial membership) through the T3 admission residual
`a-admission-r27`, and the core problem c4 (T3, coverage of every rational input). Program:
[b4-a-admission-explicit-zariski-rational-start.totum.py](b4-a-admission-explicit-zariski-rational-start.totum.py).

## Status

**reduced, with a refuted sub-claim.** Not proved, not refuted for the top component.

* **Refuted (proved here):** "a rational-distance configuration at a rational `(E, L)` always has a
  rational velocity." It is false. Section 2 gives an explicit three-body datum with rational
  distances, `E = -1/2 < 0`, `J = 0`, whose velocity fibre is empty of rational points, while the
  real fibre is not empty. The proof is elementary (`mod 3`, then descent). This is exactly the
  fixed-angular-momentum local-solvability problem the task asks to solve, and the answer is that
  solvability can fail.
* **Reduced (the open core):** whether some rational start `x` has `V_x = M_c` (the admission
  statement `A1`/`Z-iii`) is cut to one named open statement on the top component. Nothing here
  decides it. Section 4 gives the exact decidable form, Section 5 disposes of the proper invariant
  strata, Section 7 says what is missing.

Plain words. The whole conditional obstruction of the T3 round (S1-l3 Theorem 3, S3-l1 Theorem 5,
S3-l4 Theorem 4) rests on the existence of a rational start whose orbit is Zariski dense in its
level. No such start is known. This leaf shows the density route at fixed `(E, L)` has a real
arithmetic hole (it is not merely unproved, its per-fibre form is false), and isolates the true
obligation.

## Joins made by reading, and sources

Hand joins (no program checks them). The program checks the exact identities and residues of
Sections 1 to 3 and 5; it does not check the joins below.

* **J1.** The three-body field in the lift is polynomial and defined over `Q`, and its flow preserves
  the classical integrals (T2 leaf, section 5). Stated, not re-derived.
* **J2.** Hasse-Minkowski for the quaternary form `3 u^2 + w^2 + 3 z^2 - 8 t^2`. **Quoted, not
  read** (Serre, *A Course in Arithmetic*, ch. IV). Section 3 makes the instance independent of it
  by giving the `mod 3` anisotropy directly.
* **J3.** `V_x`, the Zariski closure of the orbit of `x`, is the smallest invariant `Q`-defined
  algebraic set containing `x`; the orbit ideal is generated over `Q`. Proof:
  [c4-t3-s2-l6](c4-t3-s2-l6-generic-rational-start-is-zariski-dense.md), Theorem 2, **read**.
* **J4.** The proper invariant strata (planar set, collinear set, isosceles/Lagrange, homographic /
  Kepler, Euler) are invariant algebraic `Q`-subsets strictly inside the level. Invariance is by
  the symmetry of the field; the equations are in
  [c4-t3-s2-l4](c4-t3-s2-l4-standard-strata-exact.md) (read) and [c4-t3-s1-l4](c4-t3-s1-l4-herman-on-the-standard-strata.md)
  (read).
* **J5.** A `mod 3` obstruction, after clearing denominators, is a genuine rational obstruction
  (via the `3`-adic valuation / infinite descent). This is the descent named
  `three_u2_w2_three_z2_eight_has_no_rational_point`; the residue step is checked.
* **J6.** `4 u^2 + w^2` with real `w` reaches any value `>= 0` (completing the square), so the
  failure in Section 2 is a rational-point failure, not a real one.

| Source | Status |
| --- | --- |
| [LEAF_B.md](../../LEAF_B.md) node A and T3 row; [CONTINUE.md](../../CONTINUE.md); [CORE-c4-t3.md](CORE-c4-t3.md) | read |
| [c4-t3-s2-l6](c4-t3-s2-l6-generic-rational-start-is-zariski-dense.md), [r2-g9-t3-rational-points-on-thin-sets](r2-g9-t3-rational-points-on-thin-sets.md) | read |
| [c4-t3-s2-l4](c4-t3-s2-l4-standard-strata-exact.md), [c4-t3-s1-l4](c4-t3-s1-l4-herman-on-the-standard-strata.md) | read (headers and equations sections) |
| Serre, *A Course in Arithmetic* ch. IV (Hasse-Minkowski) | **quoted, not read** (J2) |
| Julliard-Tosel, Bruns, Jouanolou, Hrushovski, Herman ICM 1998 | **not read.** Enter only through the leaves' `sorry`s |
| [a1-sqrt-independence](a1-sqrt-independence.md) | statement read (cited) |

A float run is used for nothing. Every program claim is exact.

## 0. The lemma and its environment

Rational masses, `G = 1`. A **start** `x` is rational positions, velocities, masses. Lift to the
polynomial field on `(q, v, s)` with `s_ij^2 |q_i - q_j|^2 = 1` (so `U = sum m_i m_j s_ij` is
polynomial and `s_ij` is forced rational by a rational-distance configuration). The classical level
is `M_c`, `c = (E, L)`. For a start `x`, `V_x` is the Zariski closure of its orbit in the lift.

The lemma asks: exhibit (or refute) a rational `x` with `V_x = M_c`, and either establish `A1` /
`Z-i-iii` or replace it by a verified componentwise stratification, resolving the fixed-`L` and
planar local-solvability problems instead of citing spatial energy-level density.

Two facts fix the shape of the answer.

1. `V_x = M_c` is equivalent to `x` lying on **no** proper invariant `Q`-defined algebraic subset
   of `M_c`. Write `Z_all(M_c)` for the union of all of them. Then `V_x = M_c` iff `x not in
   Z_all(M_c)` (Section 4).
2. The naive density route wants: rational starts are dense on `M_c`. At fixed `L` this needs a
   rational velocity at each rational-distance configuration, which is **false** (Section 2).

## 1. The fixed-`(E, L)` velocity fibre is a ternary quadric

Body frame, planar, masses `1, 1, 1`, centre of mass and total momentum at rest: `v1 + v2 + v3 = 0`,
so `v3 = -v1 - v2`. The kinetic energy is

    K = (1/2)(|v1|^2 + |v2|^2 + |v3|^2) = (1/2)(|v1|^2 + |v2|^2 + |v1 + v2|^2)
      = |v1|^2 + |v2|^2 + v1 . v2,                                     (1.1)

the identity `|v1|^2 + |v2|^2 + |v3|^2 = 2(|v1|^2 + |v2|^2 + v1.v2)` being exact (program theorem
`kinetic_energy_is_the_quadratic_form`). The angular momentum is a single scalar

    J = r1 x v1 + r2 x v2 + r3 x v3.                                  (1.2)

The energy condition is `K = E + U`, one quadratic equation in the four velocity components
`(v1, v2)`; `J = const` is one **linear** equation. Two independent linear conditions
(momentum, already used to remove `v3`) plus `J` leave a 3-dimensional rational affine space of
velocities, on which `K = E + U` is a **ternary** quadratic form with rational coefficients. So:

> **Proposition 1.1.** For a rational-distance configuration and rational `(E, L)`, the velocity
> fibre is a rational ternary quadric. Its rational points are the rational velocities.

The same count holds in space (six velocity components, three linear conditions from the momentum
and the vector `J`) and in the planar problem. **All three are ternary**, and a ternary quadric
over `Q` need not have a rational point — this is the whole difference from the energy-only level,
where the form has six variables and Hasse-Minkowski is automatic.

Worked instance (program, sections 1 and 2). For the configuration of Section 2 with `J = 0` one
has `q1 = q2 = q`, and

    K = p1^2 + p2^2 + p1 p2 + 3 q^2,   4K = 3 u^2 + w^2 + 3 z^2,   u = p1 + p2, w = p1 - p2, z = 2q.

The diagonalisation `4(p1^2 + p2^2 + p1 p2) = 3 u^2 + w^2` is the exact identity
`four_times_the_binary_form_is_a_sum_of_two_squares`. So the fibre is the ternary form
`3 u^2 + w^2 + 3 z^2` set equal to `4(E + U)`.

## 2. Refutation: the fibre can be empty of rational points (`E < 0`)

**Datum.** Masses `1, 1, 1`, `G = 1`, planar positions

    r1 = (1, 0),   r2 = (-1, 0),   r3 = (0, 0).

The centre of mass is `0`, the mutual distances are `2, 1, 1` (all rational), and the potential is

    U = 1/2 + 1/1 + 1/1 = 5/2.

Take `J = 0` and `E = -1/2 < 0`, so `K = E + U = 2 > 0`.

**Claim 2.1.** This fibre has no rational velocity.

Proof. With `J = 0` the constraint `q1 - q2 = 0` gives `q1 = q2 = q` (using `J = r1 x v1 + r2 x v2`,
which here is `q1 - q2`, program `kinetic_energy_at_zero_angular_momentum`). By Section 1 the fibre is

    K = p1^2 + p2^2 + p1 p2 + 3 q^2 = 2,   i.e.  4K = 3 u^2 + w^2 + 3 z^2 = 8,  (u, w, z) = (p1+p2, p1-p2, 2q).

Reduce `3 u^2 + w^2 + 3 z^2 = 8` modulo `3`: the terms `3 u^2` and `3 z^2` vanish, and `8 = 2` mod 3,
so `w^2 = 2 (mod 3)`. But `w^2` is `0` or `1` modulo `3` for every rational `w` whose denominator is
coprime to `3`; the residue check is program theorem `two_is_not_a_square_modulo_three`. For a
rational `w` with a denominator divisible by `3`, clear denominators: writing `u = a/d`, `w = b/d`,
`z = c/d` with `a, b, c, d` whole and `d > 0` minimal, `3a^2 + b^2 + 3c^2 = 8 d^2`; `mod 3` forces
`3 | b` and `3 | d` (`b^2 = 2 d^2` mod `3` needs both `0`), whence `3 | a` and `3 | c`, so `d` was
not minimal — a contradiction. (The residue step is the program theorem
`the_quaternary_form_has_no_primitive_zero_mod_three`; the descent is the named `sorry`
`three_u2_w2_three_z2_eight_has_no_rational_point`.) QED

**What it means.** The form `3 u^2 + w^2 + 3 z^2` is anisotropic over `Q_3` (its quaternary
completion `3 u^2 + w^2 + 3 z^2 - 8 t^2` has no nontrivial `3`-adic zero), so the obstruction is a
genuine local one, not a size effect. Over `R` the fibre is non-empty: `3 u^2 + w^2 + 3 z^2 = 8` has
the real solution `w = 2 sqrt 2` (J6). So this is a rational-point failure on a fibre whose real
points are abundant.

**Consequences.**

* The map "rational start -> its `(E, L)`" does **not** hit every rational `(E, L)` over a fixed
  configuration. Per-fibre Hasse-Minkowski does not give density of rational starts on `M_{E,L}`.
  This is the hole flagged in [c4-t3-s2-l6](c4-t3-s2-l6-generic-rational-start-is-zariski-dense.md)
  section 5, here proved rather than asserted: `Dens(M_{E,L})` cannot be argued fibre by fibre.
* The planar problem fails the same way, with the same datum; it is not a dimensional accident of
  the spatial count.
* Honest limit. This shows the **fibre** over one configuration is empty. It does **not** show the
  level `M_{-1/2, 0}` has no rational start globally: another configuration at the same `(E, L)`
  may well carry one. `Dens(M_{E,L})` may still be true. What is refuted is the proposed proof
  strategy, not the density statement itself. (The same caution applies to `J != 0`; no explicit
  `J != 0` empty fibre is constructed here — see Section 8.)

## 3. The exact local-solvability criterion

The correct statement of the fixed-`L` problem is decidable in principle and is what must replace
"cite the spatial energy-level density".

For a rational-distance configuration and rational `(E, L)`, let `Q(u) = E + U` be the ternary form
of Section 1 on the affine velocity space. Then (J2, Hasse-Minkowski, quoted):

    there is a rational velocity  <=>  the quaternary form `Q(u) - (E+U) t^2` is isotropic over R
                                     and over every `Q_p`.

The rationals representable by `Q` form a set defined by finitely many local conditions. The
instance `Q = <3, 1, 3>`, value `8` fails at `p = 3` (Section 2).

**What density would need.** `Dens(M_{E,L})` holds if there is a dense set of rational-distance
configurations `q` for which the fibre over `q` is locally solvable at every prime. Section 2 shows
the fibre is not always solvable, so this is a property of the configuration family, not of the
level. Whether a dense family of good `q` exists at fixed `(E, L)` is **open** and is the honest
content of the "named sorry" `density_with_fixed_angular_momentum` of
[c4-t3-s2-l6](c4-t3-s2-l6-generic-rational-start-is-zariski-dense.md). For the planar problem it is
open too. The spatial energy-level density of
[r2-g9-t3](r2-g9-t3-rational-points-on-thin-sets.md) part D does not descend to either.

## 4. The admission criterion: `V_x = M_c` iff `x` is off `Z_all`

Let `Z_all(M_c)` be the union of all proper invariant `Q`-defined algebraic subsets of `M_c`.
The orbit ideal `I_x = {g in Q[M_c] : g vanishes on O(x)}` is a `Q`-ideal (J3). Two definitions
agree:

> `V_x = M_c`  iff  `I_x = (0)`  iff  no nonzero `g in Q[M_c]` vanishes on `O(x)`  iff  `x not in Z_all(M_c)`.

**Decidable in the limit.** For each degree `d`, let `V_d` be the `Q`-vector space of polynomials of
degree `<= d` on `M_c`, and let `A_d : V_d -> R^N` be `g -> ((D^k g)(x))_{k <= K_d}` (finitely
many Lie derivatives, enough to reach the rank stabilisation of J3). Then `x in Z_all` at degree
`<= d` iff `ker A_d != 0`. So "`x` admits a degree-`<= d` invariant relation" is a finite exact
linear-algebra test on rationals (`A_d` has rational entries when `x` is rational: (J3) proof). The
countable union over `d` equals `Z_all`. **This is the exact, honest form of `A1`**: a finite test
at each degree, with no bound on the degree.

What `A1`/`Z-iii` adds over this is only non-vacuity: `Z(c)` proper with empty interior, and
`Z(c) = Z_all` at a computable level. Neither is shown here.

## 5. Componentwise stratification: no witness lives on a proper stratum

The task offers, as an alternative to a top-component witness, a verified componentwise
stratification. The known proper invariant `Q`-algebraic strata of the three-body field are (J4):

| Stratum `W` | Defined by | Rational points | `V_x` for `x` on `W` |
| --- | --- | --- | --- |
| planar set | `v_i, r_i` in a fixed rational plane | dense on `W` | `V_x` is contained in the planar lift of `M_c`, `!= M_c` |
| collinear set | `(r2-r1) x (r3-r1) = 0` and radial velocities | dense (program §5) | `V_x` lies in the collinear lift, `!= M_c` |
| isosceles / Lagrange | two equal sides, adapted masses | the equilateral data | relative equilibrium: `V_x` is a 2-torus |
| homographic / Kepler, Euler | central configurations | example on the line | collapses to a Kepler-type set |

For each stratum `W`, `W` is a proper invariant `Q`-algebraic subset of `M_c`, so `V_x` is
contained in `W` and `V_x != M_c` for every `x` on `W`. Hence

> **Proposition 5.1.** No start on any listed proper stratum is a witness for `V_x = M_c`. A witness,
> if it exists, lies off the union of these strata, i.e. off `Z_all` as far as the known strata go.

The stratifications are not empty of rational points, so this is not a vacuous exclusion: the
program checks the exact invariance identity `the_collinear_set_is_invariant` (the transverse
acceleration is odd under `y -> -y`, so it vanishes on the line `y_i = 0`), and exhibits the
rational collinear start `(-1,0), (0,0), (1,0)` at rest with `E = -5/2 < 0` (program
`an_explicit_rational_collinear_start_with_negative_energy`). Deciding their rational points
separately is therefore a concrete, non-empty task, and it is done here for the collinear and
planar strata up to the invariance check.

Limits. (i) `c4-t3-s1-l4` shows the collinear and mirror-isosceles strata never meet the promise
set `X`; that does not affect the algebraic statement `V_x != M_c` here. (ii) `c4-t3-s2-l3`
(Picard VI) shows the list need not be finite for a general `D`-variety, so "the strata" is not a
theorem about all invariant subvarieties — it is the list that is known for the three-body field.
(iii) The strata are proper **subvarieties**, not necessarily components of `M_c`; a genuine
"connected component" reading of the lemma needs irreducibility of `M_c`, which is Section 6.

## 6. Irreducibility and uniformity (open)

The uniform route of [c4-t3-s2-l6](c4-t3-s2-l6-generic-rational-start-is-zariski-dense.md) section 6
needs `M_E` irreducible over `R` (or `Z(c')` of empty interior at every rational `c'`), plus a rank-3
point of `L` in each open piece. Neither is shown. The lifted energy level is a finite union over the
signs of the `s_ij` of quadric bundles over the configuration space; whether it is irreducible over
`Q`, and whether `Z(c')` has empty interior for all rational `c'`, are the named `sorry`
`irreducibility_and_uniformity_of_the_lifted_level`. At fixed `L` the difficulty is strictly larger
than on the energy level, because Section 2 shows the fibre can already be empty.

## 7. Did the lemma move? What closes and what is open

* **Refuted (new).** "A rational-distance configuration at rational `(E, L)` has a rational
  velocity." Section 2, explicit datum, elementary proof. This settles the fixed-`L` local-solvability
  question negatively and shows the density route at fixed `L` is not merely unproved.
* **Reduced (new precision).** `V_x = M_c` is exactly "the orbit ideal is zero", decidable at each
  degree; `A1` needs only non-vacuity + a computable `Z(c)` (Section 4). This is the honest form of
  the obligation the task calls `Z-i-iii`.
* **Stratified (new).** The known proper invariant `Q`-strata carry no `V_x = M_c` witness and do
  carry rational points (Section 5).
* **Open.** Existence of a top-component rational witness with `V_x = M_c`. Equal to `A1` /
  `H0(M_c)`; blocked by the same wall as [c4-t3-s2-l6](c4-t3-s2-l6-generic-rational-start-is-zariski-dense.md)
  and [c4-t3-s2-l3](c4-t3-s2-l3-codimension-two-strata.md). No witness and no impossibility proof is given
  here. Irreducibility/uniformity (Section 6) open.

**Why the top-component question is genuinely hard, and not a missing trick.** `c4-t3-s2-l3` shows
no general `D`-variety theorem gives "finitely many invariant subvarieties" (Picard VI), so the
finiteness of the stratum list cannot be assumed and the `Z_all` computation is not a finite
computation in general. `c4-t3-s2-l6` obtains density (hence witnesses in every open piece of
`M_c°` off `Z(c)`) only **given** `A1`; the present leaf shows `A1` cannot be reached by the
per-fibre arithmetic, because that arithmetic is false at fixed `L`.

## 8. What is not shown

1. The open core (Section 7): no rational `x` with `V_x = M_c`, and no proof none exists.
2. A `J != 0` explicit empty fibre. The example has `J = 0`; nonzero `J` shifts the linear
   constraint to an affine one and is not carried out here.
3. Whether `Dens(M_{E,L})` is true at all (Section 3): only that its per-fibre form is false.
4. Irreducibility of `M_E` and uniformity `A1-unif` (Section 6).
5. The proper-stratum list is the known one, not a theorem that it is complete (`c4-t3-s2-l3`).
6. The orbit ideal being `Q`-generated is taken from `c4-t3-s2-l6` Theorem 2 (J3), not re-proved.
7. Hasse-Minkowski (J2) is quoted, not read; the instance of Section 2 does not use it.
8. The program does not run the flow; it checks identities, residues and the reduction only.

## Checks

Run in the worktree `worktrees/leaf-b-leaves`:

```sh
uv run totum three_bodies/leaves/b4-a-admission-explicit-zariski-rational-start.totum.py
# -> 15 theorems; resting 4 on sorry (exit 0)

uv run totum --sorries three_bodies/leaves/b4-a-admission-explicit-zariski-rational-start.totum.py
# -> the 4 named sorries: three_u2_w2_three_z2_eight_has_no_rational_point,
#    hasse_minkowski_quaternary, A1_existence_of_a_zariski_dense_rational_start,
#    irreducibility_and_uniformity_of_the_lifted_level

uv run ruff check three_bodies/leaves/b4-a-admission-explicit-zariski-rational-start.totum.py
# -> All checks passed!
```

The full suite (`pytest`) and `--sorries` on `general_theorem.totum.py` were not run here; this leaf
changes no shared program. `general_theorem.totum.py` is untouched.
