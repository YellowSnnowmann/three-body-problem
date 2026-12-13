# c4-herman-full-level-verdict: EXAMPLE, IMPOSSIBLE, or OPEN

Serves the existence question of `CORE-c4-t3.md` section 6 (proposed lemma
`c4-t3-s2-l7`). It judges the two routes tested in
`c4-herman-full-level-analysis.md` and the sources read in
`c4-herman-full-level-search.md`. Program:
`c4-herman-full-level-analysis.chem.py` (12 theorems, no sorries).

## Verdict

**OPEN.**

- **Not EXAMPLE.** The 3-4-5 lifted-rational start is exact and passes every prerequisite:
  rational positions, velocities and mutual distances; centre of mass and momentum zero; negative
  energy; nonzero angular momentum; off the critical Lagrange and Euler values; on a smooth
  six-dimensional level; off the collinear, isosceles, Lagrange and Euler strata. But `V_x0 =
  M_full(c0)` is not proved, and cannot be proved from any source read. It is Problem 3 of
  Albouy-Cabral-Santos at one level, which is open.
- **Not IMPOSSIBLE.** No theorem read confines such an orbit. Bruns/Darboux cover only codimension
  one. The nearest impossibility-type theorem (projective "wild vector field", arXiv:2211.02122)
  does not apply: the level is affine, its hypothesis is far stronger, and its conclusion would not
  forbid one dense orbit. Non-integrability (Maciejewski-Przybylska-Combot) is evidence for
  density, not against it, and does not prove it.

## Why this is not a hedge: the two directions are both live

- Zariski density is *not* generic in the arithmetic sense. Rational points of an irreducible
  Q-variety can all lie in a countable union of proper invariant Q-subvarieties. So "a typical real
  point has a Zariski-dense orbit" (if true) would not give a rational example. The rational start
  is the whole difficulty.
- Conversely, rational starts can have Zariski-dense orbits in polynomial flows, so there is no
  general arithmetic obstruction: the polynomial field `x' = 1, y' = y` on `R^2` has the
  Zariski-dense orbit `(t, e^t)` from the rational point `(0,1)`. No such example is known for the
  three-body level.
- The literature states the exact question twice and leaves both open: Problem 3 of
  Albouy-Cabral-Santos (algebraic invariant subvarieties besides the known ones) and
  Birkhoff-Herman Problem 7 (do
  escaping solutions fill the integral manifold densely). Neither is answered. Herman's ICM
  Question 7.3 is open as well and is a different level and property.

## The single smallest exact mathematical fact that would decide the route

For the explicit start `x0` of section 3 of the analysis, at its rational level `c0`:

> **(D)** `x0` lies on no proper invariant real-algebraic subvariety of the irreducible component of
> the polynomial level through `x0`, where the polynomial level is
> `{ s_ij^2 |q_i - q_j|^2 = 1, H = E0, J = J0, sum q_i = 0, sum v_i = 0 }` and `x0` is the 3-4-5
> start.

`(D)` is equivalent to `V_x0 = M_full(c0)`, hence to EXAMPLE for that start. It is exactly
Problem 3 of Albouy-Cabral-Santos at one level, at one mass triple, evaluated at one point.

- If `(D)` is true, the answer is **EXAMPLE** (the explicit 3-4-5 start).
- If `(D)` is false but some other rational start has `V_x = M_full`, the answer is still EXAMPLE
  with a different start.
- The answer is **IMPOSSIBLE** only if `Z_all(c0)` contains every rational point of every rational
  level reachable by the core, i.e. if the statement `H0(M_c)` fails everywhere. No known result
  gives this.

**Finitary certificate needed for `(D)`.** A computable degree bound `D(c0)` such that every
proper invariant algebraic subvariety of the level is defined by polynomials of degree `<= D(c0)`.
With it, the orbit ideal of `x0` can be compared with the level ideal in bounded degree by exact
linear algebra (the Darboux-search route of `CORE-c4-t3` section 6(a)). Without such a bound, no
finite computation can certify `(D)`; checking more Lie derivatives is evidence only. The bound
(PB in `CORE-c4-t3` section 5) is open, and `c4-t3-s2-l3` shows it cannot come from general
D-variety theory (the sixth Painleve equation with Picard parameters has no rational first integral
and infinitely many invariant curves in no invariant surface).

## What was checked exactly for the example

From `c4-herman-full-level-analysis.chem.py`, by exact `Fraction` arithmetic:

- `D(H) = 0` and `D(J) = 0` on the full 15-variable lift.
- `s_ij^2 r_ij^2 = 1`, `s_ij > 0`, distances `3, 4, 5`, centre of mass and momentum zero.
- `E0 = -111318551/150300150`, `J0 = 381/715`, `E0 J0^2 = -5386370727237/25612398061250`.
- Rank of the nine level gradients at `x0` is 9 (smooth level of dimension 6 at `x0`).
- Off collinear, all three isosceles, Lagrange and Euler strata.

These are necessary conditions. They do not imply `(D)`.

## Caveats, stated plainly

1. **One agent.** This result is not independently reviewed. It is not strictly closed. It should
   not be recorded as closed in `LEAF_B.md` without a separate check.
2. **One start, one level.** `(D)` is a single arithmetic fact. Even a positive answer does not
   cover rational starts with irrational mutual distances, and does not decide membership in `X`
   (`S3-l1`).
3. **Irreducibility unproved.** If the polynomial level is reducible over R, the target must be the
   component through `x0`; the verdict is unaffected but the wording of the core's `M_full` needs
   that correction.
4. **Herman on the joint level.** The conditional obstruction of `CORE-c4-t3` uses reduced Herman
   on `M_full`, which is not Herman's quoted energy-level question. This verdict does not depend on
   which Herman statement is used; it concerns existence only.

## What would change the verdict

- **To EXAMPLE:** a proof of `(D)`, or a proof that `Z_all(c0)` is a proper Q-subvariety and a
  dense family of rational starts off it (the `c4-t3-s2-l6` route), or a published negative answer
  to Problem 3 of Albouy-Cabral-Santos.
- **To IMPOSSIBLE:** a proof that every rational start of the level lies in `Z_all(c0)` (failure of
  `H0(M_c)` everywhere), or a theorem confining the orbits of the lifted field on every rational
  level, or a proof that the polynomial level is reducible in the relevant way (definitional, and
  the least likely).
- **No partial credit for a float run.** A numerical orbit, however dense it looks, is evidence
  only and does not move the verdict.

## Checks

- `uv run chemlean three_bodies/leaves/c4-herman-full-level-analysis.chem.py`: ok (12 theorems).
- `uv run chemlean --sorries` on the same program: no sorries.
- `uv run chemlean --sorries three_bodies/general_theorem.chem.py`: not finished (10 theorems; 1
  sorry, 9 assumptions). The sorry is line 328, theorem `what_is_left_is_open`. This note changes
  no file that program reads; its list is unchanged.
- No file was committed. Only this verdict, the analysis note, its program, and a second-pass
  section in the search note were written.
