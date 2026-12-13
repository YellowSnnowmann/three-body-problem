# Lemma r5-circular-limit

Status: **reduced.** Not proved, not refuted. Part (i) is r6 (conditional there). Part (ii)
is not settled: the "algebraic relation" is a restatement and carries no test by itself. What
remains is four named statements, L, Q, A/B and O (section 6). The last, O, is new maths.

Serves node R of `LEAF_B.md`. Kind: new-math. Program: `r5-circular-limit.chem.py`
(`uv run chemlean FILE`; `--sorries` lists four, shown in section 6). The program has twelve
theorems; eight are exact (Fractions) and four rest on sorry.

## Reading, sources, joins

| Source | Status |
| --- | --- |
| `LEAF_B.md`, tree, node R, node P and O rows | read |
| `leaves/README.md`, open leaf 6 | read |
| `r6-forced-eccentricity.md`, sections 0 to 7 and 9 | read (this worktree). Its sorries A, B, C are not discharged. |
| `r2-hypotheses-at-later-crossings.md`, status, sources and the corrected statement | read (first 60 lines only) |
| note 182, section 3 (last paragraph) and the end of section 6 | read (those lines only) |
| note 129, lines 330 to 360 | read (those lines only). The rest of 129 was **not read**. |
| notes 16, 41, 132, 178 | **not read.** Only as quoted in r2, r6 and 182. Nothing here rests on their content. |

Joins by reading, checked by no program:

* J1. On a zero-speed departure (hypothesis, from r1, which is not in this worktree) the
  limits `E_in`, `L_in`, `L_out` exist. This is sorry L (section 6).
* J2. The Jacobi form of energy and angular momentum. The program checks the angular
  momentum split on one sample, not that it is the three-body one in general.
* J3. r6's asymptotics. They are conditional on r6's sorries A and B.
* J4. Which coordinates of the record `X(R)` of notes 132 and 178 carry the Diophantine
  obstruction. Not read. This is why section 5 stops at a question and does not claim a result.

## 0. The statement, and what is wrong with it as given

1. **"L_out_inf is determined" is true only in the plane, and there it is a definition.**
   In the plane `L_in_inf = sigma L_circ(E)` with `sigma = +-1`, so `L_out_inf = L - sigma L_circ(E)`
   for **every** `L`. It is a name for a limit, not a condition on `(E, L)`. In space only
   `|L_in_inf| = L_circ(E)` holds, and `L_out_inf = L - L_in_inf` ranges over a whole set
   (section 3). The "one place where arithmetic of E, L could be used" is not a place, yet.
2. **`L_out_inf` is not a datum of the start.** It is the limit of a dynamical quantity. A
   relation on `(E, L, L_out_inf)` becomes a test on the start only if the rate of
   convergence is known (sorry Q). Without a rate, it is the same statement as `e_inf = 0`.
3. **`E` is not rational** (r2 correction 1). Then `L_circ(E)` is not rational either
   (section 4), so even in the plane `L_out_inf` is an irrational algebraic number whenever `L` is rational.
4. **"e(R) exponentially small" does not occur** (section 2, conditional on r6).
5. **Codimension.** r6 section 6: `E_inf` is a vector, so circular is codimension two, if the
   departure map is a submersion (not shown). The scalar equation `L_in = sigma L_circ` is one
   equation, but it is a critical value: `L_in^2 = L_circ^2 (1 - e_inf^2)` (section 1), so the circle
   is the extreme point of the allowed range `|L_in| <= L_circ`.

## 1. What a circular limit means (shown: program section 1; hand: the rest)

Setting: planar or spatial, exact masses, `G`, `E < 0`, NOHIT, last outward leg with no return,
speed tending to zero (r1's hypotheses; J1). Jacobi variables: `q` the pair vector, `Y` the third body
from the pair centre, `m = m1 + m2`, `mu = m1 m2 / m`, `mu3 = m m3 / (m + m3)`.

**Fact 1.1 (exact, hand).** About the centre of mass, `L = mu q x q' + mu3 Y x Y'`, `E = E_in + E_out + W`,
with `E_in` the Kepler energy of the pair, `E_out` the Kepler energy of `Y`, and the interaction
`W = O(a^2 / R^3)`. Program: the angular momentum split holds on a sample.

**Fact 1.2 (hand, uses J1).** If `R -> infinity` with outer speed tending to zero, then `E_out -> 0` and
`W -> 0`, so `E_in -> E`. Hence the limiting semi-major axis is `a_inf = G m1 m2 / (2 |E|)`.

**Fact 1.3 (exact, program).** For a Kepler binary of energy `E` and angular momentum `L`,

    e^2 = 1 + 2 E L^2 / (mu (G m1 m2)^2) = 1 - L^2 / L_circ^2,
    L_circ^2 = G^2 m1^3 m2^3 / (2 m |E|) = mu^2 G m a.

So `e_inf = 0` iff `|L_in_inf| = L_circ(E)`, and always `|L_in_inf| <= L_circ(E)`. The program checks
the identity on three mass and energy samples, and that `mu^2 G m a = L_circ^2`.

**Fact 1.4.** So "exactly circular limit" is equivalent to one real equation, `|L_in_inf| = L_circ(E)`,
between a dynamical limit and an algebraic number. Nothing more is forced.

## 2. Sub-claim (i): the order of e(R)

This is r6, not new. Quoted from r6 section 5, **conditional on its sorries A and B**:

* `d = (m2 - m1)/m != 0`, planar: `e(R) = C (a_inf/R)^(5/2) (1 + O(R^(-1/2)))`,
  `C^2 = (9/128)(m1 - m2)^2 m3^2 / (m^3 (m + m3))`.
* `d = 0` planar: `(3/2) mu3 (a/R)^3 <= e(R) <= 3 mu3 (a/R)^3` up to `1 + O(R^(-3/2))`
  (needs r6's sorry C for the mean staying zero). The lower constant is not sharp.
* Space: the same with the factor `(1 - 5 cos^2 iota)`, weaker (r6 section 6).

So `p = 5/2` or `p = 3` for the **osculating** `e(R)`, in the planar case. It is never exponentially small,
because the quadrupole oscillation is of order `R^-3` and is not zero (3.3 of r6). In space and in the
special direction `cos^2 iota = 1/5` the leading term is lost, and the exact order there is not known.

The program checks the exponent arithmetic only: both `5/2` and `3` exceed `1/2 + delta` for the largest
`delta` (`1/2`) that note 182 allows, and so does note 41's `3/2`. So **note 182 gives nothing here,
and note 41 alone does not give `e >= R^(-1/2-delta)` either** (r6 shows the true order is smaller still).

The sub-claim (i) is therefore reduced to r6's sorries A, B (and C for equal masses). Nothing new is shown.

## 3. Sub-claim (ii), first alternative: the relation on (E, L, L_out_inf)

**Planar.** `L_in_inf = sigma L_circ(E)` and `L_out_inf = L - sigma L_circ(E)`. For a fixed `(E, L)` both
signs `sigma` are possible a priori. A parabolic outer orbit exists for every real `L_out_inf` (including 0,
a radial leg). So this gives no constraint on `(E, L)`. (Program: the check `planar_L_out_inf_is_a_definition`
only records that `L_circ^2 = 3/4` on one sample is independent of `L`. It is not a proof of the claim, which is
the reading above.)

**Space.** `L_in_inf` is any vector of length `L_circ(E)` in the plane normal to `h_in`. Then `|L_out_inf|` lies in
`[ | |L| - L_circ |, |L| + L_circ ]`. The program checks three values for `|L| = 5, L_circ = 3`:
`|L_out|^2 = 4, 64, 34`. No algebraic relation on `(E, L, |L_out_inf|)` is forced.

**Conclusion.** The relation exists but only as a definition. The arithmetic of `(E, L)` enters only through
`L_circ(E)`, which is a fixed algebraic number. Whether it can be tested depends on sorry Q and sorry O.

## 4. L_circ is irrational for rational data (exact, program section 4)

`E` lies in a multiquadratic field (r2). Example: masses `1,1,1`, `G = 1`, points `(0,0), (1,0), (0,1)`:
`E = -(2 + sqrt(2)/2)`, `L_circ^2 = 1/(4|E|) = (4 - sqrt 2)/28`. The program checks the product and that the norm to Q
is `1/56`, which is not a rational square. So `(4 - sqrt 2)/28` is not a square in `Q(sqrt 2)`, and `L_circ` has degree 4
over Q. Planar, with `L` rational, `L_out_inf = L -+ L_circ` is then irrational, of degree 4.

This is a single example, not a theorem for all rational starts. It shows only that the circular `L_out_inf`
is not a rational number. An irrational limit is no contradiction with anything known: the limit of the outer
angular momentum of an orbit with rational start is in general transcendental-looking, and nobody has
a reason to forbid it equalling an algebraic number.

## 5. Sub-claim (ii), second alternative: a version of note 129 / 182 at small e

What is needed, stated precisely (sorry O):

> **O.** There is a version of the Diophantine obstruction of notes 132, 178 and 182 which holds at
> every integer `R >= R0` along a zero-speed departure whose limiting binary is circular, where the
> eccentricity of the record is of exact order `R^(-p)` with `p >= 5/2` (part (i)), with `Proj e` controlled in space,
> or else a proof that no obstruction of that form can hold there.

Why the present notes do not give it (read: r6 section 6, r2, note 182 end of section 3 and section 6 end):

* Note 182's constant `C` depends on `eta`, the lower bound on `e`. With `eta = R^(-1/2-delta)` it stays finite.
  With `eta ~ R^(-5/2)` the dependence is not controlled. I could not check this, because notes 132 and 178 were not read.
* Note 182's last paragraph says note 41 allows `e` of order `R^(-3/2)` and the new threshold does not cover it.
  Note 129 line 346 says it does not cover equal masses on a circular binary, coplanar launches, or unconstrained
  later crossings. The present case has all three.
* There is a **possible obstruction to any such version, not a proof.** On a circular limit the record `X(R)` is
  within `O(R^(-3/2))` (sorry Q) of the circular state with the algebraic data `(E, L_in_inf, L_out_inf)`, and
  with an inner phase and an outer direction that are not algebraic. If the obstruction is stated on a record
  that includes those angles, the circular tuple is no algebraic competitor. If it is stated on `(e, h, s, A)`
  only (note 41's Z, per r2), then the circular tuple of height polynomial in `R` is an admissible
  algebraic tuple at distance about `R^(-5/2)` and a version with `C` finite and `> 5/2` would
  **refute** itself on circular limits. That would show that no such version exists in those coordinates and
  that the circular case is a different problem, not a harder instance. This I could not decide, since
  J4 is unread.

This is a precise question, not an answer. Chemlean cannot check it, since it is about notes not read in full.

## 6. The reduction

The statement "a zero-speed departure with exactly circular limiting binary is excluded" follows from the
conjunction of these four, none of which is shown here (program `--sorries`):

1. **L (sorry `limits_of_inner_energy_and_momenta_exist`).** `E_in`, `L_in`, `L_out` converge on a zero-speed
   NOHIT departure. Expected shape of the proof: tidal torque `O(R^-3)`, `R^-3 dt` integrable on `R ~ t^(2/3)`.
2. **Q (sorry `rate_of_convergence_of_inner_momentum`).** `|L_in(R) - L_in_inf|, |E_in(R) - E| <= c R^(-3/2)`.
3. **A, B (sorry `asymptotics_of_e_in_circular_limit`).** r6's remainders. The order of `e(R)`.
4. **O (sorry `diophantine_obstruction_at_eccentricity_below_threshold`).** Section 5.

And even with all four, the final exclusion still needs the join of note 182's sections 1 to 2 at the
circular crossing. That join was not read.

Corrections, in short: the claim "one value `L_out_inf` constrained" is a definition (planar) or false (space);
the arithmetic is not a test on the start; "exponentially small" never occurs; the order is `R^(-5/2)` or `R^(-3)`.

## 7. Float evidence

None run here. r6 section 8 has the float run for `(1, 2, 3)` (a float run, not a proof); it supports
the `15/16` octupole source and the order `R^(-5/2)` to about ten percent on `R` from 60 to 350.

## 8. What would close it

1. Prove L and Q (hand, short; they use r1 and the floor).
2. Discharge r6's A and B.
3. Read notes 132 and 178 for the coordinates of `X(R)` and for how `C` depends on `eta`; then either prove O
   or show that the circular tuple refutes it (section 5).
4. In space, treat `cos^2 iota = 1/5` and `Proj e` (r6 section 6, last paragraphs).
