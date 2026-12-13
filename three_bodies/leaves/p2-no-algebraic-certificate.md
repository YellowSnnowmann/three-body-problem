# P2. Can equality at the threshold be certified by a finite exact computation?

Serves node P2 of `LEAF_B.md`. Kind: new math.
Status: **reduced.** The statement as posed is not a clean trichotomy (section 1).
Two of its forms are settled (box certificates, and computable-real inputs). The
question for the rational inputs of Leaf B is left as one named open statement
(`Z_Q`, section 6). Neither A nor B nor a rational-input C is shown.
Program: [the program](p2-no-algebraic-certificate.chem.py) (9 theorems, 4 sorries).

## Joins by reading, and sources

- Note 16, sections 1 to 8: **read.** A hand proof; its header says it needs review.
  What is used is called **H16**: for fixed data (inner compact family, direction, `b`,
  section `S` large) there is exactly one outward speed `v*`. Below it the outer body
  returns, above it escapes with speed to spare, the two outcomes are open, `v*` is
  continuous and computable by trisection (section 5), and `v*` need not be rational.
- [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md): header and
  statement only. Used: `Delta = 0` is the graph of `v*` (a C^1 hypersurface there,
  conditional). Not re-proved here, and not needed beyond the graph structure.
- [p1-zero-speed-iff-gap-zero](p1-zero-speed-iff-gap-zero.chem.py): docstring and
  program only (the `.md` not read). Used in remark 4.3.
- Notes 29, 32, 132: **not read** for this leaf. Saari on measure-zero parabolic sets,
  Bruns and Poincare on algebraic integrals: **not read, not quoted as facts.** Nothing
  here rests on them.
- Hand joins no program checks:
  - (J1) H16 as a whole, including openness of both outcomes at a finite witness time.
  - (J2) Along the v-line `Delta = v - v*`: negative below, positive above (H16).
  - (J3) The reading of "finite exact computation" as (i) an enclosure rule or (ii) an
    exact symbolic argument (section 2). This is a definition, not a theorem.
  - (J4) The recursion-theory facts used in section 5 are textbook and not formalised.
- No float run is used.

## 1. What is wrong with the statement as posed

1. **The crossing is not rational.** The start is rational. The crossing state is a
   value of an ODE flow and need not be algebraic. Note 16 section 8 says so: "the
   coordinates of later crossings need not be rational, even from rational initial data."
   So "equality at a crossing of a rational start" is an equality between a computable
   real and a computable real, not between rationals, from the second crossing on.
2. **"Which of A, B, C holds" is not a trichotomy.** A and B can both fail. C as worded
   ("a family where v* is computable but equality is not decidable") is true or false
   depending on the input class: true for computable-real inputs (section 5), unshown
   for rational inputs (section 6).
3. **B is not a single-crossing statement.** "No zero-speed escape for this start" is not
   given by one nonzero gap. By the program of leaf p1, a zero-speed escape has gap zero
   at the *last* outward crossing of each large section, not at every earlier one
   (remark 4.3).

Corrected statement. Fix H16. Write `Delta(x) = R' - v*` for a section state `x`.

- **(N1)** No rule that only reads a finite enclosure of the state can conclude `Delta = 0`
  (section 3).
- **(N2)** A class of exact data on which `Delta = 0` for an exact invariant must tie `v`
  to the other data. A class closed under varying `v` is excluded (section 4).
- **(N3)** On computable-real inputs, `Delta = 0` is Pi^0_1-complete: undecidable, and
  not even semidecidable (section 5).
- **(N4)** On rational inputs, `Delta != 0` is Sigma^0_1 per instance. The sentence B is
  Pi^0_2 and its negation Sigma^0_2. No finite computation settles either (section 5).
- **(N5)** The one exclusion by arithmetic (note 16 section 8) works only outside a band
  that contains rational starts exactly on the Kepler curve (section 6).
- **(Z_Q)** Open: whether the graph of `v*` meets the rational data at any crossing of
  any rational start.

## 2. Two kinds of finite exact computation

A certificate of `Delta = 0` has one of two shapes.

- **(i) Enclosure rule.** It reads finite-precision enclosures of the orbit (interval
  steps, Taylor remainders, validated bounds) and concludes from them. Whatever it
  concludes holds, by soundness, for every state inside the final enclosing box.
- **(ii) Exact symbolic argument.** It uses the exact input: algebraic identities, an
  invariant, a valuation or irrationality argument. Note 16 section 8 is of this kind.

Shape (i) is what narrow brackets are. This section only fixes the words.

## 3. N1: no enclosure rule certifies equality

**Claim.** Assume H16. Let `B` be a box of section states that contains a state `x0`
with `Delta(x0) = 0` in its interior, with the other data of the shot fixed and the
speed coordinate ranging over an interval around `v*(x0)`. Then `B` contains a state with
`Delta < 0` and a state with `Delta > 0`.

**Proof.** The box contains `v1 < v*` and `v2 > v*` on the v-line through `x0`. By (J2)
the first returns and the second escapes with speed to spare, so `Delta(v1) < 0` and
`Delta(v2) > 0`. (The program checks this scalar step as
`a_box_around_a_zero_has_both_signs`.) []

**Consequence.** An enclosure rule is sound for the conclusion `Delta = 0` only if every
state of the final box has `Delta = 0`. A box with nonempty interior in the v-direction
never does. A box that is degenerate in the v-direction is not an enclosure of a computed
orbit. The input here is exact, but the *flow* is only enclosed. So no rule of shape (i)
proves equality, however narrow the bracket. This is the exact form of the sentence in
note 16 section 5 that narrow brackets never prove equality.

What it does not say: it says nothing about shape (ii).

## 4. N2: what an exact invariant class has to look like

Candidate classes named in the task: symmetric masses or data, an integrable reduction,
a periodic relative equilibrium family.

**Claim.** Assume H16. Let `K` be a set of exact section states with `Delta = 0` on all of
`K`. Then no two states of `K` differ only in the radial speed `v`. Equivalently `K` is
contained in a graph `v = v*(rest)`.

**Proof.** If `x, x'` in `K` differ only in `v`, then `v*(rest)` equals both speeds by
uniqueness of `v*` (H16), so they are equal. []

**4.1 Symmetric data and integrable reductions.** A symmetry class (equal masses, a
reflection symmetry of the inner pair about the axis, a collinear Sitnikov-type axis
class) restricts the data but leaves the outer radial speed `v` free. Such a class is
closed under varying `v` near `v*`, so by the claim `Delta` does not vanish identically
on it. At best it contains `Delta = 0` as a graph inside it, which is the same problem in
fewer variables. An integrable reduction in which `v` is a free coordinate is excluded
the same way. A reduction would have to be one in which the exact value `v*` is a
checkable function of the other data.

**4.2 Relative equilibria.** A periodic relative equilibrium has bounded `R`. For `S`
larger than its size it never crosses the section, so it has no crossing to test. This
class is vacuous for P2, not a class on which `Delta = 0`.

**4.3 One gap is not B.** Take the program of leaf p1: a crossing with `g = 0` forces
escape (part a), and an escape has `g = 0` at the outward crossings of each large section
after the last time `R <= S1` (part b', under its hypothesis A). The converse for B asks
the last crossing, which a finite run cannot identify. So even excluding `Delta = 0` at
every crossing found so far does not exclude escape. B per start needs the whole future.

**What an A would have to be.** An exact function `I` with `I = 0` iff `Delta = 0` near
the section, evaluated from exact data. By the claim `I` would express `v*` exactly. In
the Kepler limit `v*^2 = 2K/S` (K total mass in units `G = 1`). Any tidal correction to
this is not shown to terminate, to be algebraic, or to vanish on any exact class. So no
A is exhibited, and this leaf does not claim there is none. I do not use the
theorems of Bruns or Poincare on algebraic integrals, because `Delta = 0` is a stable
manifold, not a level set of an integral, and I have not read them.

## 5. N3 and N4: the logic of equality

Fix data `d` and the speed `v` along the v-line. By H16 section 5 and (J2):

- `Delta > 0` has a finite witness (a time at which `R'^2 > 4/R` on an ascent whose
  prefix is certified). `Delta < 0` has a finite witness (a strict turn).
  Both sets are open and each is recursively enumerable on computable inputs.
- `Delta = 0` is the closed complement, so on computable inputs it is **co-r.e.**:
  Pi^0_1 per instance. `v*` itself is computable by trisection (section 5 of the note).

**N3. Computable-real inputs.** Take `v = v* + x` with `x` a computable real near zero.
Then `Delta = 0` iff `x = 0`. For a machine `M` let `x_M = 0` if `M` never halts and
`x_M = 2^-n` if it halts at step `n`. This is a computable real, uniformly in `M`. A
decider for `Delta = 0` on computable `v` would decide halting. Further, equality being
r.e. would make non-halting r.e. So **equality is Pi^0_1-complete on computable inputs: it
is neither decidable nor semidecidable.** This uses H16 and J4 only, and it proves the
literal C of the task for computable-real inputs. The family where `v*` is computable
and equality is not decidable is the v-line itself. The program leaves this reduction as
the named sorry `equality_is_pi_one_on_computable_inputs`, since it assumes H16 and
standard recursion theory.

**N4. Rational inputs.** A rational `v` cannot encode `x_M`. Each single instance has a
fixed yes or no. So N3 does not transfer. What does hold:

- "`Delta != 0` at this crossing" is Sigma^0_1 (a witness).
- B reads "for every rational start and every crossing, `Delta != 0`": Pi^0_2.
- Not-B reads "some rational start and crossing has `Delta = 0`": Sigma^0_2, with
  a Pi^0_1 matrix. A finite computation can confirm neither side. A witness for
  not-B would need an invariant (shape (ii)) or a proof that the Pi^0_1 matrix holds.
  Intermediate values give a *real* start with `Delta = 0` (a sign change along the
  v-line, found by finite witnesses), but say nothing about rationality.

So for the rational inputs of Leaf B: B and not-B are both unproved, and neither can come
from enclosure computation. The truth of the zero-speed row of the section 6 table in
note 16 for rational starts is a statement about arithmetic of a transcendental-looking
function and nothing in the repository reaches it.

## 6. N5 and Z_Q: what arithmetic does reach

Note 16 section 8 (read), on the family of its section 7: `G = 1`, `K = 6`, planar
start, section `S`, speed `v`, `e0 = S v^2/12 - 1`. If `S` is an integer square, `v = p/q`
and `27 q <= S`, then `S p^2 - 12 q^2 != 0` since `sqrt 3` is irrational. So
`|e0| >= 1/(12 q^2) > (17/6)(60/(13 S))^2`, and the sign of the integer decides the first
excursion.

- The arithmetic of the final inequality is checked in the program
  (`grid_exclusion_arithmetic`: `1014 S^2 > 734400 q^2` from `S >= 27 q`, with
  `1014 * 729 = 739206`).
- The step `S p^2 - 12 q^2 != 0` is the descent that `x^2 = 12 y^2` has no nonzero integer
  solution. The program checks that mod 9 forces `3 | y` and leaves the descent as the
  named sorry `three_adic_descent`. The valuation of 3 in `x^2` is even and in `12 y^2`
  odd. It is textbook.

**This exclusion is sharp for its method.** The program shows (`rational_points_sit_exactly_on_the_kepler_hyperbola`)
that `S = 12 q^2`, `p = 1` gives `S p^2 - 12 q^2 = 0` exactly, and `S = 12 q^2 + k` gives
any integer `k`. These are rational starts inside the band `|e0| <= 17 b/6`. At them the
Kepler arithmetic is exactly degenerate (or nearly so), and the sign of `Delta` is fixed by
the tidal terms of order `S^-2`, which the integer test does not see. So **N5: arithmetic
excludes equality only outside this band, and only at the first crossing.** The sign
inside the band is not computed here. I do not claim that the leading tidal term has a
definite sign.

**Z_Q.** Let `Z_Q` be the set of pairs (rational start, outward crossing) with `Delta = 0`.
- B is `Z_Q = empty`. Not-B is `Z_Q != empty`.
- If `Z_Q != empty` a finite-witness verifier diverges on its members. Coverage of zero
  speed escape by T3 then needs shape (ii) certificates for them or must be dropped.
- If `Z_Q = empty` the zero-speed row is vacuous, but nothing proves it, and (by N4) it
  is not provable by any finite search.

Decision in the task's terms: for the rational inputs of Leaf B none of A, B or C
(as worded for rational inputs) is shown. The narrower claims N1 to N5 are proved or
reduced as above. The weak form of C, that bracketing alone cannot decide equality,
holds (N1, N3).

## 7. Sublemmas, strictly smaller than the statement

1. **Z_Q.** `Delta` never vanishes at a crossing of a rational start, or exhibit one.
   (Kind: arithmetic of a transcendental function. Open.)
2. **Band sign.** At rational starts in the band `|e0| <= 17 b/6` of note 16 section 8
   (for example `S = 12 q^2`, `v = 1/q`), compute the sign of `Delta` at the first
   crossing from the `S^-2` tidal work. If it is one definite sign on the band, the
   first crossing is decided by exact arithmetic for all rational `(S, v)`. (Kind:
   hand asymptotics, needs H16 and the inner-phase dependence of the work.)
3. **Later crossings.** A gap theorem at crossings after the first: a lower bound for
   `|Delta|` at algebraic or computable states by a separation bound. Without it the
   second and later crossings are outside any arithmetic test.
4. **H16 review.** Everything above rests on note 16, whose header asks for review.
5. **Descent.** `x^2 = 12 y^2` has no nonzero integer solution (textbook).

## Checks

```sh
uv run chemlean three_bodies/leaves/p2-no-algebraic-certificate.chem.py
uv run chemlean --sorries three_bodies/leaves/p2-no-algebraic-certificate.chem.py
```

The first checks 9 theorems with no failure. `--sorries` lists four: `three_adic_descent`,
`hypothesis_h16_graph_and_computability`, `equality_is_pi_one_on_computable_inputs`,
`rational_inputs_zero_set_Z_Q`. Nothing else in the repository was edited, and
`general_theorem.chem.py --sorries` was not run.
