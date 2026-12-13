# b4-s2-tail-c3-star-inv: C3\*-inv, stratified, with the descent and collision facts

Serves group s2-tail, node S2, core c5 (S2 compact encounters and infinite tails).
Residual **s2-tail-r50** of `B-NONH-AUDIT.md`. Program:
[b4-s2-tail-c3-star-inv.chem.py](b4-s2-tail-c3-star-inv.chem.py)
(`uv run chemlean`: 31 theorems, runs; `--sorries` lists the named gaps below).

This leaf **supersedes** the round-1 leaf of the same name and the separate leaf
[b4-s2-tail-b4-algebraic-c3inv-rigid](b4-s2-tail-b4-algebraic-c3inv-rigid.md), keeping their
credited input: the dimensional facts `D1`, Theorem R (a reflection forces `L = 0`), the
reduction to the reduced fibre `N`, the `K_f` stratification, the Moeckel interface, and the
co-semi-decidability of C3\*-inv.

**Status: reduced. C3\*-inv is neither proved nor refuted.** This round does **not** repeat the
round-1 reduction (Moeckel + the curve case + a Poincare bound). It changes the *shape* of the
open residue in three ways:

1. **C3\*-inv is a family of dimension strata** (section 3). It splits by dimension
   `d = 2, 3, 4, 5` (in `M`; `d <= 1` is empty, credited), and no stratum is deducible from
   the earlier ones by a descent argument.
2. **A stratum counterexample is either compact or leaves every compact set** (section 4,
   Theorem B, *attempted*). The proposed proof is **not valid**: it used a boundedness of the
   moment of inertia at `E < 0` that is false. So the reading "the *non-compact* half of every
   stratum is a collision object" is **withdrawn**; leaving can also happen by a pair separating
   (`r_ab -> infinity`).
3. **Descent fails** (section 5, Theorem D): a compact minimal invariant algebraic set — the
   model is an algebraic torus with a dense linear flow — contains **no** invariant algebraic
   subset of lower dimension. So there is no argument that extracts a curve from a
   higher-dimensional counterexample, and the `d = 2` stratum cannot discharge `d >= 3`.

Two further new consequences: the *lowest rungs* of the bounded-degree search for a
counterexample are the known open problems (section 6), and C3\*-inv would settle a concrete
open transcendence question about the figure-eight orbit (section 7). No counterexample and no
proof is found; nothing here revises the parents (class-K, CK, Statement P).

## Sources and read status

| Source | Used for | Read? |
| --- | --- | --- |
| `c5-s2tail-C3-lower-dimensional-semialgebraic-invariant-sets.md` | setting, Lemma K, Step Z, Lemma S, `C3* = C3*-inv and C3-rot`, section 4 (rigidity inside the families) | **read** (round 1, re-read at statement level this round) |
| `c5-s2tail-C4-class-K-certificates-force-a-classical-family.md` | `Fam` on `L0 != 0` is the homographic set; `CK`, `CK-thin`, the curve case | **read** at statement level |
| `b4-s2-tail-b4-algebraic-c3inv-rigid.md` | dimensional facts `D1`; the `K_f` stratification (its Theorem 4); Theorem 2 (dim `<= 1` empty) | **read** this round |
| `CORE-c5-s2tail.md` | the core statement, Statement P, the parent statuses | **read** this round |
| `c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md` | Q-C2, the dimension-5 stratum; Theorem D (subharmonicity) | **read** at statement level |
| `b4-x-integration-source-library.md` section 7 | the exact Moeckel statement and its unequal-mass status | **read** (round 1) |
| Moeckel, *Partially rigid motions in the planar three-body problem*, arXiv:2506.13570 (2025) | equal-mass proof; unequal-mass "not feasible" | **quoted** (via C3 and the source library); not read here |
| Chenciner-Montgomery (2000), the figure-eight orbit | section 7, its existence and its non-homographic nature | **quoted**, not read; section 7 is conditional on it |
| Chazy (1922) / Siegel-Moser, *final motions at E < 0* | the `J-BND` input to Theorem B; **as stated it is FALSE** (section 4) | **not read.** Named `sorry` |
| Weyl equidistribution / minimality of an irrational linear flow | `J-MIN`, Theorem D | **not read.** Named `sorry` |
| Bochnak, Coste, Roy, *Real Algebraic Geometry* | `J-BCR` (dimension facts, quotient dimension) | **not read.** Named `sorry` |
| Bell-Moosa-Topaz / Jouanolou-Hrushovski | finiteness (used only indirectly, via `c4-t3-s2-l2`) | **statement read** there |

No float run is used anywhere. Every number the program checks is an exact `Fraction`.

## Joins made by reading (no program checks them)

- **J-BCR.** BCR (not read): the dimension of a semialgebraic set equals that of its Zariski
  closure; a proper closed subvariety of an irreducible real variety has smaller dimension.
- **J-Q.** For the free `SO(2)` action, `pi : M -> N` sends an invariant algebraic subvariety
  to an algebraic one with `dim pi(Z) = dim Z - 1`, and `pi^{-1}` preserves algebraicity and
  invariance. (Invariant theory of a compact free action; J-BCR.)
- **J-Z.** Step Z: the Zariski closure of an invariant set is invariant, and each irreducible
  component of an invariant algebraic set is invariant (from `c5-s2tail-C3` section 2).
- **J-K.** Lemma K: `K_f = {X^k f = 0 for all k >= 1}` is an invariant real algebraic set.
- **J-1.** The classical families are rotation invariant as unions over the axis choice (the
  defining polynomials are checked in `R1`; the union step is hand).
- **J-BND (new).** *As stated this is false.* `E < 0` does not bound the moment of inertia
  `I = sum m_a |q_a|^2`: a bound binary with a third body escaping to infinity (the hyperbolic-
  elliptic final motion of Chazy's classification) has `E < 0` and `I(t) -> infinity`. What
  Theorem B would need is the stronger per-`W` input "every orbit in `W` has bounded `I`", which
  is not classical. Named `sorry`, and flagged false in section 4.
- **J-MIN (new).** A linear flow of irrational slope on `T^n` is minimal: every orbit is dense,
  so `T^n` has no proper nonempty closed invariant subset (Weyl; not read). Named `sorry`.
- **J-Moeckel.** Moeckel 2025 equal-mass result and the unequal-mass status (quoted; section 9).
- **J-EFF.** Effective constructibility (comprehensive Groebner systems; elimination over
  `Qbar`) and decidability of membership in `Fam`. Textbook, not read. Named `sorry`.

## 1. Setting and statement (credited)

Planar, `G = 1`, positive masses `m_a`. Extended variables `(q, v, rho_ab = 1/r_ab)`; the
field `X` is polynomial and the true phase space is `{rho_ab^2 |q_ab|^2 = 1, rho > 0}`.
Centred frame (centre of mass and momentum zero): dimension 8. **Fibre**
`M = M_{E0,L0} = {E = E0, L = L0}`, `E0 < 0`, `(E0, L0)` a **regular** value (no relative
equilibrium on it): a smooth 6-manifold. `SO(2)` acts freely, so `N = M/SO(2)` is 5-dimensional.

`Fam` is the union of the **collinear** states, the **mirror-isosceles** states (for each pair of
equal masses: the fixed set of a reflection in an axis composed with the swap), and the
**homographic** states. In `M` these have dimensions 4, 4, 2; in `N`, 3, 3, 1 (`D1`, program).

**C3\*-inv.** Every irreducible real algebraic subset `Z` of `M` that is (a) rotation invariant,
(b) flow invariant (`X` tangent to `Z`), (c) of dimension at most 5, lies in `Fam`.

## 2. Credited reductions

- **Theorem 1** (`c5-s2tail-C3`, round-1 leaf). C3\*-inv holds iff every flow-invariant
  algebraic subvariety `W` of `N` of dimension at most 4 lies in `pi(Fam)`. *Proof:* saturation
  and J-Q. Uses J-Q, J-1.
- **Theorem R** (round-1 leaf, unconditional). A centred state fixed by a reflection in a line
  through the centre of mass composed with a mass-preserving permutation has `L = 0` (proof:
  `det sigma = -1`). So collinear and mirror-isosceles live on `L = 0` fibres, and on an
  `L0 != 0` fibre `Fam` reduces to the homographic set. Checked (`R2`, `R3`).
- **Theorem 2** (round-1 leaf, unconditional). On a regular fibre there is no rotation-invariant
  invariant algebraic set of dimension at most 1 (it would be a circle of relative equilibria).

## 3. Theorem A: C3\*-inv splits into dimension strata

For `d in {2, 3, 4, 5}` let **C3\*-inv(d)** be C3\*-inv restricted to `dim Z = d`.

**Theorem A.** C3\*-inv is the conjunction of C3\*-inv(2), C3\*-inv(3), C3\*-inv(4), C3\*-inv(5),
and no stratum is deducible from the earlier ones by extracting a lower-dimensional invariant
algebraic subvariety.

*Proof.* The dimension of an irreducible variety is one of `0, 1, ..., 6`; `dim Z <= 5` and
`dim Z <= 1` is empty (Theorem 2), so C3\*-inv is exactly the conjunction over `d = 2, 3, 4, 5`.
Non-descent: by Theorem D a counterexample need not contain an invariant algebraic subset of
smaller dimension, so no stratum is deduced from a lower one by a descent argument. `QED`

(A *logical* independence — an actual model with a lower stratum true and a higher stratum
false — is not established here; only the failure of descent. The honest statement is that the
strata are not related by the one argument that would collapse them.)

Via Theorem 1 the strata are strata of `W = pi(Z)` in `N`, of dimensions `d - 1 = 1, 2, 3, 4`
(program `N1`). The family images in `N` have dimensions `3, 3, 1`; so a `W` of dimension 4
(the `d = 5` stratum) **cannot** lie in `pi(Fam)` at all, and that stratum is exactly "`N` has no
invariant algebraic hypersurface". A `W` of dimension 1, 2, 3 is a counterexample unless it is
(contained in) one of the family images.

## 4. Theorem B: compact, or a collision (attempted; NOT established)

**Theorem B (proposed).** Let `W` be a flow-invariant algebraic subset of the regular fibre `N`
with `E0 < 0`. If `W` is not compact, then a sequence in `W` leaves every compact set only by
`r_ab -> 0` for some pair: the closure of `W` in the extended space meets the collision set.

**This is not established, and the offered proof does not work.** The proposed proof was:

> For `E0 < 0` the moment of inertia `I` is bounded on the orbit through any point (J-BND), so
> `q` is bounded. ... Hence the only way a sequence leaves every compact set is `r_ab -> 0`.

The step `J-BND` is **false as stated**. `E < 0` does not bound `I(t)`: a tight binary (bodies
1, 2) with a third body on a hyperbolic escape keeps `E < 0` — the binary energy is more negative
than the escaping body's positive energy — and has `I(t) -> infinity`. This is the hyperbolic-
elliptic final motion of Chazy's classification, and the sibling leaf
[b4-s2-tail-b4-algebraic-c3rot](b4-s2-tail-b4-algebraic-c3rot.md) section 6 relies on exactly this
escape set being open at `E < 0`. With `I` unbounded, a sequence can leave every compact set by
`r_ab -> infinity` (the `rho_ab = 1/r_ab -> 0` boundary), not only by `r_ab -> 0`. So the
conclusion "only by `r_ab -> 0`" is not justified, and the "compact or collision" dichotomy is
**unproved**.

What *is* checked exactly: the virial identity and the Lagrange-Jacobi identity (`V1`), and the
collision blow-up `U >= m_1 m_2 / r_12` (`V2`). These support the *correct* statement that a
collision makes `U` and `T` blow up, but they do not supply boundedness of `I`.

**Consequence (conditional on a corrected input).** *If* one had the true per-`W` statement
"every orbit in `W` has bounded `I`", then each stratum would split into a compact half and a
collision half. That statement is not proved, and the escape half (leaving via
`r_ab -> infinity`) is not a collision object. So the earlier claim that "the non-compact half of
every stratum is a collision object" is **withdrawn**.

## 5. Theorem D: descent fails (new, unconditional given J-MIN)

**Theorem D.** A compact minimal invariant set has no proper nonempty closed invariant subset,
hence no invariant algebraic subset of lower dimension. Such sets exist as **algebraic** sets:
an algebraic torus with a linear flow of irrational slope.

*Proof.* An algebraic torus `T^n` is a real algebraic variety. A linear flow of irrational
slope is minimal (J-MIN): the closure of every orbit is all of `T^n`. If `C` were a proper
nonempty closed invariant subset and `p in C`, then the orbit of `p` is dense, so `C` is dense
and closed, so `C = T^n`, a contradiction. Hence `T^n` contains no invariant algebraic set of
lower dimension. The *rational* slope case is different and is checked exactly (`M1`): the flow
of slope `(1, p/q)` preserves `q y - p x`, so it has proper invariant algebraic subtori. `QED`

Uses J-MIN, `M1`. **Consequence.** There is no "extract a lower-dimensional invariant algebraic
set from a counterexample" argument. In particular the `d = 2` (curve) stratum does not imply
`d >= 3`: a compact minimal algebraic 3-torus in `M` (2-torus in `N`) would be a `d = 3`
counterexample containing no invariant algebraic curve.

*Caveat, said plainly.* Theorem D is a statement about the *shape of the strategy*, not about
the three-body problem: it rules out a descent argument in general. It does not produce a
three-body counterexample; the algebraic 3-torus is a model of the obstruction, not an orbit of
the problem.

## 6. Theorem 4: the lowest rungs are known open problems (new framing)

**Theorem 4.** C3\*-inv is equivalent (round-1 Theorem 4) to: `K_f cap M` lies in `Fam` for every
rotation-invariant polynomial `f` in `(q, v, rho)` **with `K_f cap M != M`**. The caveat is
needed: `f = L` (the angular momentum) is rotation invariant and constant on `M`, so `K_L = M`,
and `M` is not in `Fam`; without the caveat the equivalence is false. The lowest **nonconstant**
such `f` has degree 2.

*Proof.* No nonzero **linear** form on the centred space is rotation invariant: a nonzero
invariant `l` would vanish on `span{R - I} = R^2` (checked exactly, `L1`). So the first
nonconstant rotation-invariant polynomials are degree 2, spanned by the inner products
`q_a . q_b`, `q_a . v_b`, `v_a . v_b` **and the cross products** `cross(q_a, q_b)`,
`cross(q_a, v_b)`, `cross(v_a, v_b)`. Of the inner-product cases, `f = r_ab^2` is Moeckel's
(section 9, **open for unequal masses**) and `f = I` is Saari's (known, `c5-s2tail-C3` section 3);
a velocity-only quadratic does not constrain the configuration. `QED`

Uses `L1`, J-K. **Consequence.** The lowest nonconstant rung is degree 2, and the bounded-degree
search for a counterexample, the refutation route of the co-semi-decidability theorem, meets a
*published open problem at that first rung*. There is no cheap low-degree refutation. (A
cross-product case such as `f = cross(q_a, q_b)` is configuration dependent and is **not** covered
by the Moeckel/Saari discussion; it is part of the open residue.)

## 7. Theorem E: the figure-eight consequence (new, conditional)

**Theorem E.** Suppose the figure-eight orbit (equal masses, `L = 0`) has a regular fibre
`(E0, 0)` (i.e. `E0` is not the energy of an Euler relative equilibrium). Then C3\*-inv implies
that the figure-eight's reduced phase curve is **not** real algebraic.

*Proof.* The figure-eight is a periodic orbit; write `O` for its phase curve in `M` (a circle)
and `Z = closure(SO(2) . O)`, its rotation sweep. `Z` is rotation invariant and flow invariant
(the flow commutes with rotations), irreducible, and of dimension 2 (Lemma S of
`c5-s2tail-C3`). It contains the non-homographic orbit `O`, so `Z` is not in `Fam`. By
C3\*-inv(2), `Z` is not algebraic; since `O` algebraic would make `Z` algebraic, `O` is not
algebraic. `QED`

Uses J-Q, J-1, the quoted existence and non-homographic nature of the figure-eight. This is the
*weaker* form of a listed open transcendence question (`c5-s2tail-C3` section 7: whether the
eight is algebraic is open; Simo's numerics are against degrees 4, 6, 8, search snippets only).
It is a concrete, checkable consequence of C3\*-inv.

## 8. The strata, one by one

- **`d <= 1`: empty.** Credited (round-1 Theorem 2, unconditional).
- **`d = 2`: the curve stratum.** Equivalent (round-1 Theorem 2) to: every flow-invariant
  irreducible algebraic curve `W` in `N` lies in `pi(Fam)`. Its *compact* part is "every relative
  periodic orbit whose reduced phase curve is real algebraic is homographic", the curve case of
  `CK-thin` of `c5-s2tail-C4` (recorded there as open); its *non-compact* part is either a
  collision curve or an escaping curve (Theorem B does **not** exclude the latter). **Open.**
- **`d = 3, 4`: open.** The compact half includes minimal algebraic tori (Theorem D); the
  non-compact half is a collision or escape object (Theorem B is not established). No descent from
  `d = 2` (Theorem D).
- **`d = 5`: the rotation-invariant part of Q-C2.** `W` has dimension 4 in `N`, so it is off
  `pi(Fam)` automatically (`N1`): the stratum is exactly "`N` has no invariant algebraic
  hypersurface". C2's Theorem D (strict subharmonicity of `h + U - c^2/(2I)`) is unconditional
  but does not exclude an invariant hypersurface. **Open.**
- **The `K_f` stratification.** C3\*-inv is equivalent (round-1 Theorem 4) to `K_f cap M in Fam`
  for every rotation-invariant `f`: an infinite family with no degree bound (section 6).

## 9. The first case `K_{r_ab^2}`: Moeckel, open for unequal masses (credited)

Take `f = r_12^2`. `K_f` is rotation invariant and invariant algebraic (J-K, `R1`), and proper
(empty interior in `M`), so every component has dimension at most 5 and falls under C3\*-inv.

**Interface (hand).** C3\*-inv implies: no motion of the planar three-body problem, for any
masses, has a constant mutual distance on a regular fibre, unless it is a relative equilibrium.

*Proof.* By Step Z each component of `K_{r_12^2} cap M` is in `Fam`; inside `Fam` a constant
distance forces a relative equilibrium (`c5-s2tail-C3` section 4, hand); a regular fibre has
none. Relabel. `QED`

The derivative conditions are mass-general: with `q_12 = q_1 - q_2`, `v_12 = v_1 - v_2`,
`a_12 = a_1 - a_2`,

```
q_12 . a_12 = -(m_1 + m_2)|q_12|^2 / r_12^3 + m_3 q_12 . [ (q_3 - q_1)/r_13^3 - (q_3 - q_2)/r_23^3 ]
```

is checked exactly (`A1`); on `r_12 = 1` the configuration is fixed by `(r_13, r_23)` by Heron
(`A2`). The equal-mass elimination uses the interchange symmetry of bodies 1 and 2, which is a
symmetry of the potential iff `m_1 = m_2` (`S1`: `U - U_swapped = m_3 (m_1 - m_2)(1/r_13 - 1/r_23)`,
checked exactly); for unequal masses it is absent. Moeckel 2025 proves the equal-mass case and
reports the unequal-mass reduction "not feasible" (J-Moeckel; quoted). **So the first case is
open for unequal masses.** Named `sorry`.

## 10. Co-semi-decidability and PB\* (credited)

For `d >= 1`, **C3\*-inv(d)** restricted further to defining polynomials of degree at most `d`:
C3\*-inv holds iff `C3*-inv(d)` holds for every `d`; given J-EFF each `C3*-inv(d)` is decidable,
so a *refutation* is semi-decidable by a bounded-degree search and C3\*-inv is `Pi^0_1`. To
*prove* it one needs the Poincare-type bound **PB\*** ("there is a computable `D` such that
`C3*-inv(D)` implies C3\*-inv"), open, the same shape as `PB` of `c4-t3-s2-l2`. Named `sorry`.
Section 6 says the search's first nonconstant rung is already Moeckel's open problem.

## 11. The parents: class-K, CK, Statement P

Under C3\*-inv, `c5-s2tail-C4` Theorem 1 gives: for `L0 != 0` a class-K certificate forces the
start to be homographic. Nothing here revises that conditional, `CK-fat`, `CK-thin`, or
Statement P (`R(d, S1) cap Q^8 ⊆ H` of `CORE-c5-s2tail.md`). **No nonclassical component was
found**, so no parent is strengthened or weakened. The conditional revision stays: a nonclassical
rotation-invariant invariant algebraic `Z` of dimension 2 to 5 would refute C3\*-inv and enlarge
the class-K reachable set; none is exhibited. C3\*-inv does not depend on subtree H; no `h-*`,
`r3-*`, `h4-*` or `CORE-H-*` file is touched.

## 12. What is proved, joined, sorry; checks

**Proved by hand, new here.** Theorem A (the stratification), Theorem D (descent fails), Theorem 4
(the lowest rungs), Theorem E (the figure-eight consequence). **Attempted, NOT established.**
Theorem B (compact or collision): its proof used `J-BND`, which is false as stated. **Credited.**
Theorem 1, Theorem R, Theorem 2, the Moeckel interface, the `K_f` stratification,
co-semi-decidability.

**Hand joins.** J-BCR, J-Q, J-Z, J-K, J-1, J-MIN, J-Moeckel, J-EFF (above); J-BND is listed with
the joins but is **false**, not merely unproved.

**Named sorries.** `real_algebraic_dimension_facts` (J-BCR); `classical_boundedness_for_negative_energy`
(J-BND, **false as stated**); `minimality_of_the_irrational_linear_flow` (J-MIN); `curve_stratum_is_open` (the `d = 2`
stratum); `higher_strata_dim_3_4_are_open` (the `d = 3, 4` strata); `hypersurface_stratum_is_open`
(the `d = 5` stratum, Q-C2's rotation-invariant part); `derivative_ideal_first_case_moeckel_unequal_open`
(Moeckel unequal masses); `effective_constructibility_for_the_degree_bound` (J-EFF);
`poincare_degree_bound_for_c3_star_inv` (`PB*`); and `C3_inv_rotation_invariant_part` (C3\*-inv
itself). `--sorries` lists these ten gaps (and the theorems that wait on them).

**Checks run.**

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-c3-star-inv.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-c3-star-inv.chem.py
```

The first prints

```
C3*-inv: fibre 6, reduced 5; families M [4, 4, 2], N [3, 3, 1]; strata d = 2,3,4,5 (d <= 1 empty).
new checks (virial, collision, no linear invariant, descent model, strata): True
```

and ends `not finished (31 theorems; resting 18 on sorry)`. The second lists the ten gaps above.
The exact checks that pass, with no `sorry`: `D1` (dimensions), `R1` (rotation invariance of
`r_12^2`, `I`, collinear, isosceles), `R2` (Theorem R), `R3` (the rotating-isosceles trap), `A1`
(the general-mass `f_2` identity), `A2` (Heron), `S1` (the equal-mass interchange symmetry),
`H1` (the homographic/Kepler reduction and its rotation invariance), `V1` (the virial identity
`sum m_a q_a . a_a = -U` and the Jacobi identity `I'' = 2(2T - U) = 4E + 2U`), `V2` (the
collision blow-up `U >= m_1 m_2 / r_12` and the compact-set bound), `L1` (no nonzero
rotation-invariant linear form; rank of `R - I` is 2), `M1` (the rational-slope invariant
subtori of `T^2`), `N1` (the saturated-stratum dimension bookkeeping). All are exact `Fraction`
computations; the sample and grid checks support the hand algebra and are not the proof.

`uv run ruff check` and `uv run ruff format --check` pass on the program.

**Not done.** No elimination for a specific unequal-mass vector (section 9). No search for a
nonclassical component at any bounded degree (section 10). No construction of a three-body
algebraic torus (Theorem D is a model, not an orbit). Full `pytest` and `--sorries` on
`general_theorem.chem.py` belong to the final judge. Nothing was committed; only this `.md` and
its `.chem.py` were written.
