# G5-P2. Does Sigma contain a rational point? Not decided. Soft arguments cannot decide it.

Serves node P2 (and the fork T3) of `LEAF_B.md`, gap 5 of the round 1 index. Kind: new-math.
Status: **reduced.** The question is neither proved nor refuted. What is shown: (a) the
question is made exact and one clause of it is corrected (section 1); (b) no argument that
uses only the known regularity and bracket of v* can decide it (section 2, proved by hand);
(c) no existence route by symmetry is available, and the Kepler level gives nothing
(section 3); (d) the logical form, and what a decision would need (sections 4 and 5).
Program: [the program](r2-g5-p2-rational-points-on-sigma.chem.py)
(9 theorems, 5 checked, 4 named sorries).

## Joins by reading, and sources

- [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) sections 0 and 1, and
  its status lines: **read.** Gives H16 and "Sigma is a C^1 graph; AN (analyticity) open".
- [r2-g5-p2-equality-as-exact-energy-integral](r2-g5-p2-equality-as-exact-energy-integral.md)
  section 0 (statement list) and the opening lines of the program: **read.** I use its
  Theorem 1 only by statement (join J1 below).
- [r2-g5-p2-open-searches-halt-off-sigma](r2-g5-p2-open-searches-halt-off-sigma.md)
  section 1 (the claim (i) to (iii)): **read.** Used in section 4.
- [r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) sections 1 and 2:
  **read.** Section 2 below is the same device, specialised to graphs.
- `LEAF_B.md` rows T3 and P2: **read.**
- Pila-Wilkie (2006), Bombieri-Pila (1989): **named from memory, not read.** Used only in
  section 5, as a remark. Nothing rests on them.
- Transcendence theory (Baker, Lindemann-Weierstrass, Siegel-Shidlovskii, Schanuel):
  **not read.** I state only that I know of no theorem that reaches the question.
- No float run is used. Every constant is exact.
- **J1.** H16 and Theorem 1 of the energy-integral leaf (hand, needs review). Not checked.
- **J2.** Sigma is the graph of a C^1 function v* with values in `[1/sqrt S, 3/sqrt S)`
  (H16 (e)), with a strict slack in the bracket for the translation argument (section 2).
  The slack is **not** stated by note 16 as I read it. Hand. Not checked.
- **J3.** The reading of "the family K" and of the section as in the P2 leaf. The Sigma
  of this file is the graph over the data d of the compact family, as in the P2 leaf.
- **J4.** Section 4 uses the open searches of the leaf cited above (H16(a+), J1, J3 there).

## 0. The statement as asked

For the family K and the section radius S >= S0 of the P2 leaf: is there a start
`x = (d, v)` with every coordinate rational (masses, positions, velocities), lying on the
section `R = S`, with `v = v*(d; S)`? The task also asks to say which of existence,
non-existence or undecidable is shown. The answer: **none of the first two is shown.**
"Undecidable" is not shown either: it is not a theorem. It is the honest status: **open,
and not decidable by the methods in this repository or, to my knowledge, by any known
method.** Section 2 proves a precise version of the last claim.

## 1. Making it exact, and two corrections

**Rational start versus rational section data.** A rational start is a rational phase point
`(m_i, X_i, V_i)`. On the section, `S = R = |Y|` where `Y` is the rational outer Jacobi
vector, so `S^2` is rational and `S` is a square root of a rational. The radial speed is
`v = (Y.V)/S` (program: `the_radial_speed_squared_is_rational_for_a_rational_start`:
`v^2 = (Y.V)^2/(Y.Y)`). So:

- if `S` is rational, `v` and `b/S` are rational, and "rational start" equals "rational
  (d, v)";
- if `S` is irrational and `Y.V != 0`, then `v` is irrational. The start is rational, the
  section coordinate `v` is not.

So the asked "rational (d, v)" is the case S rational. A rational start can have S rational
by taking `Y` a Pythagorean vector (e.g. `(6, 8)`, `S = 10`). Nothing is lost by taking
S rational as a *sufficient* case: existence in the case "S rational" is existence of a
rational start, but non-existence for rational S does not give non-existence for rational
starts with irrational S. I keep both and say which is used.

**S is a coordinate, not a fixed parameter.** For a rational start, `S = |Y|` is fixed by
the start. So the set asked about is `Sigma* = union over S >= S0 of Sigma_S`, a subset of
phase space, and the question is whether `Sigma*` meets the countable set of rational
points. `Sigma*` is the zero set of the C^1 function `Delta(x) = R'(x) - v*(d(x); R(x))`
on the region `R >= S0`, a hypersurface (join J2). Letting S vary gives no extra
freedom beyond countability: the rational points have only countably many S.

**Correction 1: "P2 never arises for rational starts" does not follow.** The statement of
the fork says: if Sigma has no rational point then P2 never arises for rational starts and
the gap disappears. That is not right as written. P2 is about the crossing state of the
orbit of a rational start at a later time. That state is not rational in general: it is
the value of the flow at a positive time, not an algebraic function of the data. What P2
needs is that no rational start has an orbit that reaches Sigma, i.e. that no rational
point lies on the flow saturation `W = union over t of flow_t(Sigma*)` (the stable set of
parabolic escape for the family, read under the global reading GL, which is itself not
settled; see the P2 leaves). Then:

    rational point on Sigma*  ==>  rational point on W      (take t = 0)
    no rational point on W    ==>  no rational point on Sigma*

The converse of each is not shown. So the question of this file is the **sub-case** of the
real question, with the start at the section. A "no" for W would settle P2 for rational
starts. A "no" for Sigma* alone does not. A "yes" for Sigma* gives a rational start for P2
at once, with all the exactness difficulty of equality (this file does not prove it
satisfies P3 or the rest). The same section-2 argument applies to `W` (it is also a C^1
hypersurface, join J2, J1), so nothing below changes.

**Correction 2: "contain, or avoid, all rational points" needs a precise form.** An
embedded graph over a base set contains at most one point above each base point, so it
cannot contain all rational points of the ambient space. What is true, and is proved in
section 2, is: for C^1 (even analytic) graphs, both the following happen.
(i) The graph meets the rational points over a dense set of rational bases.
(ii) The graph meets no rational point at all.
Both are for functions with the same stated regularity and bracket as v*. (An *immersed*
non-embedded C^1 hypersurface can contain every rational point; this is the content of
r7, section 2, "second form". v* is an embedded graph, so (i) and (ii) are the right
statement.)

## 2. No argument from regularity and bracket decides it (proved by hand)

Let `D` be a nonempty open set in `R^k`, `f : D -> R` any function, and `C` a countable
subset of `D x R` (the rational points of the ambient space, in the application).

**Proposition 2.1 (translations).** The set `T = { c in R : graph(f + c) meets C }` is
countable. For every `(x0, y0)` in `D x R`, the translate `f + c` with `c = y0 - f(x0)`
passes through `(x0, y0)`.

*Proof.* `graph(f + c)` contains `(x, y)` iff `y = f(x) + c`, i.e. `c = y - f(x)`. So
`T = { y - f(x) : (x, y) in C }`, the image of a countable set under a map, which is
countable. The second claim is the same identity with `c = y0 - f(x0)` (program:
`translating_a_graph_moves_it_onto_or_off_a_point`). ∎

**Corollary 2.2 (the class is not decided by regularity).** Let `F` be the class of
functions `g : D -> R` that are C^1 (or C^m, or real-analytic), have `|g - g0| < eta`
for the chosen `eta`, and have the same bracket as v*, with a slack: a function `g0` in the
class whose values lie in `[a + eta, b - eta]` where `[a, b]` is the bracket. Then:

- for every `(x0, y0)` with `|y0 - g0(x0)| < eta` there is a member of `F` whose graph
  contains `(x0, y0)` (take `g0 + c`, `c` constant, which is C^1 and analytic if g0 is);
- for all but countably many `c` with `|c| < eta`, `g0 + c` has **no** rational point.

*Proof.* Proposition 2.1 with `f = g0`, `C` = the rational points, and the constant
function `c` is as smooth as `g0`. The values of `g0 + c` stay in the bracket for
`|c| < eta`. ∎

**What this proves, stated plainly.** Any proof that Sigma has a rational point, or has
none, must use more than: v* is C^1 (or analytic), takes values in the bracket
`[1/sqrt S, 3/sqrt S)`, is Lipschitz (note 16 section 9, H16 (f)), and Sigma is a
hypersurface of the flow. Those hold equally for a function with a rational point and
for one with none. This is the same fact as r7 for sets of measure zero, here for C^1
graphs. The required slack (join J2) must hold for the real v*. If it does not (for
example if v* reaches the end of the bracket), the corollary applies only inside the
bracket, and the conclusion is the same: the real v* is a member of the large class.

**What it does not prove.** It does not show the real v* is generic, nor that it has no
rational point. The real v* is one specific function. Corollary 2.2 says that the
information "C^1 and bracketed" is not enough. It does not say the information in the
ODE is not enough.

**Remark 2.3 (parameters change the answer, not the structure).** If the masses are free
rational parameters too, the same holds in `d`: for fixed rational data except one
coordinate `c`, the set `Sigma` meets this line at the zeros of `g(c) = Delta(c)`, a C^1
function of one variable. A C^1 function of one variable can have all, some, or none of
its zeros rational (`g = c - 1/3`, `g = c^2 - 2`, `g = c^2 + 1`). So fixing all but one
coordinate gives nothing either.

## 3. No existence route by symmetry, and the Kepler level gives nothing

**3.1 Symmetry.** Natural symmetries are rotations, time reversal with a reflection,
scaling, and equal-mass exchange or an isosceles reflection. A symmetry helps for a
rational point only when it forces `v = v*`. The following does not force it:

- Scaling `x -> lambda^2 x`, `t -> lambda^3 t` maps Sigma to Sigma with a different
  `S`, and `v* -> v*/lambda`. It preserves the existence of a rational point in
  one scale if the factor is rational. It never creates one.
- Rotations and reflections preserve Sigma. The set of points with a fixed isotropy
  (isosceles configuration with equal inner masses, or collinear) is an invariant
  submanifold, and `Sigma` cuts it in a hypersurface of the smaller space. The same
  question arises there with fewer coordinates. In a collinear or isosceles invariant
  space, a point on Sigma is not forced to be anywhere in particular. Reducing
  dimension does not turn "R' = v*" into an identity.
- Time reversal with reflection maps the stable set of the escape to its unstable set,
  not Sigma to Sigma, so it has no fixed points on Sigma. A reversible orbit crosses
  the fixed set perpendicularly. It is not a parabolic escape orbit. (Hand, short.
  The statement that a Sigma orbit cannot be reversible is by the asymmetry of the
  limits at +infinity and -infinity of the same orbit. I do not prove more.)

So there is no symmetry from which a point of Sigma is read off. **Existence is not shown.**

**3.2 The Kepler level.** For the pure Kepler outer problem (the tide `W = 0`),
`F(0) = 0` is the parabola condition. It has rational solutions:
`K = 5` (`m1 = m2 = 1`, `m3 = 3`), `S = 10`, `v = 3/5`, `b/S = 4/5` gives
`F(0) = 9/25 + 16/25 - 1 = 0` (program:
`a_rational_zero_tide_start_with_zero_outer_energy_exists`; the identity
`|V|^2 = v^2 + b^2/S^2` is `the_speed_splits_into_radial_and_angular_parts`). That start
is a rational parabolic start of the two-body outer problem. It is **not** a claim about
Sigma. By the energy-integral leaf (Theorem 1, join J1), `Delta = 0` iff `F(0) = -int_0^inf F'`,
`F' = 2 V.W`, and the tide makes the right side nonzero in general. So the zero-tide start
has `Delta != 0` unless a rational-start tidal integral vanishes.

**3.3 What equality means at a rational start (reduction).** For a rational start with S
rational, `F(0) = v^2 + b^2/S^2 - 2K/S` is rational. So

    x in Sigma   iff   F(0) = - int_0^infty 2 V(t).W(t) dt                         (3.1)

(join J1). A rational number equals an infinite-time integral of an algebraic vector
field evaluated along its own orbit. The orbit is the stable-manifold orbit. The integral
does not have a closed form known to me. For fixed d, (3.1) is one equation in `v` (the
right side depends on `v` through the orbit). Solutions exist as reals by H16 (that is
what v* is). The question is only whether a rational `v` is one of them.

## 4. The logical form (reduction to strictly smaller statements)

Use the open searches of
[r2-g5-p2-open-searches-halt-off-sigma](r2-g5-p2-open-searches-halt-off-sigma.md) (J4:
H16(a+), J1 there, J3 there). Under them, for a start `x` in the section, `x` is off Sigma
iff a finite certificate TURN or FAST exists, and the search for one halts. Write `Q` for
the countable set of rational starts. Then, conditional on those joins:

- **A(x)** "`x` not in Sigma" is **recursively enumerable** (semi-decidable) on `Q`.
- **EX** "there is a rational x in Sigma" is `exists x in Q, forall t: no certificate by time t`.
  That is a `Sigma_2` statement of arithmetic, of the form "exists, and the search never halts".
- **NE** "no rational x lies in Sigma" is `forall x in Q: A(x)`, a `Pi_2` statement.

These are the statements. They are **smaller and exact**; none is proved.

- (EX1) a rational x with a *proof* that its searches never halt, such as a program checking
  an invariant region that traps the orbit and gives `R >= S`, `R -> infinity`, `R' -> 0` in
  closed form. The leaf `r2-g5-p2-no-open-certificate-for-equality` shows that an **open**
  condition cannot be such a proof (it would hold nearby off Sigma). The proof must use a
  closed or exact condition. **Hence an existence proof must be an exact equality proof for
  an infinite-time orbit.** For a rational start of the real equations, I know of no
  method for this.
- (NE1) a proof that for each rational x some finite certificate exists. By section 2
  that proof must use arithmetic of the data, not the regularity of Sigma.

**Equivalent form of NE1 (hand, short).** Given the open-search semi-decision, NE holds iff
a computable function `x -> (certificate)` exists with `x in Q` as input. A uniform rule
for rational `x` needs a certificate whose size is bounded by the arithmetic height of
`x`, or some other proof that `Sigma` cannot be reached by height. No such bound is known.

## 5. What would decide it, and what is known to be insufficient

**Non-existence by transcendence.** To show `v*(d) not in Q` for rational `d`, one would
need: a theorem that the value `v*(d)` (a limit at infinite time of an analytic ODE
defined by algebraic data, picked out by a stable-manifold condition) is transcendental,
or at least irrational, for every rational `d`. I know of no theorem of this kind for any
N-body problem. The tools I know by name (Lindemann-Weierstrass, Baker, Siegel-Shidlovskii,
Schanuel) concern exponentials, logarithms, E-functions and linear ODEs. The three-body
flow is neither. Even the existence of an algebraic or elementary form for v* is not
shown (AN open; Sigma may not be analytic). **Non-existence is not shown, and no route
is available from the literature I know.** (Not read.)

**A counting remark, not an argument.** If Sigma were definable in an o-minimal structure,
the Bombieri-Pila and Pila-Wilkie theorems (named, not read) would bound the number of
rational points of height at most `H` in its non-algebraic part by `O(H^eps)` for every
`eps > 0`. That is an upper bound on a count. It does not exclude a finite number of points,
it says nothing about algebraic subsets of Sigma, and definability of v* is unknown
(it is defined by an infinite-time limit; AN open). So it neither proves existence nor
non-existence. It does support the guess that rational points on Sigma are rare if they
exist, which is not a proof of anything. (Program: sorry
`pila_wilkie_does_not_apply_without_definability_and_gives_only_a_count`.)

**Existence by construction.** A rational point on Sigma would need an exactly solvable
subfamily in which `v*` is known in closed form, with positive masses, bounded inner pair
and `R >= S` forever. The known exact solutions (Lagrange and Euler homothetic orbits,
the figure-eight and similar) either have unbounded inner pair, are not parabolic escapes
in the family, or have no exact closed form for the tail. I did not read these in detail
for this file. I claim only that I know of no exact solution in the family K that has a
nonzero tide. **Existence is not shown.**

## 6. Conclusion, in the three categories the task names

| Statement | Status |
| --- | --- |
| Existence of a rational point of Sigma (via a symmetry, then an example) | **Not shown.** No symmetry forces `v = v*` (section 3.1). The Kepler level has rational parabolic starts (3.2) but they are off Sigma unless a tidal integral vanishes. |
| Non-existence (via a transcendence argument) | **Not shown.** No known theorem reaches stable-manifold values of the N-body flow (section 5). |
| Decidable from the C^1 structure and the bracket | **No (proved by hand, section 2).** Both outcomes occur for C^1 or analytic graphs with the same bracket. |
| Logical form (conditional on the open searches) | EX is `Sigma_2`, NE is `Pi_2` over rational starts (section 4). |
| The gap "disappears if Sigma has no rational point" | **False as written.** It would disappear only if the flow saturation W had no rational point (Correction 1). |

So the question is **open**. The honest label is "undecidable by current methods",
meaning: no known method decides it, and it is shown that the methods of soft analysis
(measure, regularity, bracket) provably cannot. It is not shown to be independent of any
formal system, and nothing here rules out that a future transcendence theorem or an
exact solution decides it.

## 7. Named sorries and hand joins

Program `r2-g5-p2-rational-points-on-sigma.chem.py` (`uv run chemlean --sorries`): 4 named sorries.

1. `the_equality_at_a_rational_start_is_a_rational_number_equal_to_a_tidal_integral`:
   Theorem 1 of the energy-integral leaf (J1).
2. `sigma_is_a_c1_graph_over_the_data_and_the_class_is_closed_under_small_translation`:
   H16 and the slack in the bracket (J2).
3. `sigma_has_a_rational_point_or_has_none`: the question itself, open.
4. `pila_wilkie_does_not_apply_without_definability_and_gives_only_a_count`: named, not read.

Hand proofs with no program: Proposition 2.1 and Corollary 2.2 (the algebraic core is
checked, the countability step is by hand), Remark 2.3, section 3.1 (symmetries, short),
section 4 (logical form, from the cited searches).

## 8. What to do next (strictly smaller problems)

1. **Slack.** Show that v* lies in a closed subinterval of the bracket for S >= S0 (needed
   for Corollary 2.2). Elementary from note 16 if its constants have room. Hand.
2. **Saturation.** State the question for `W` (Correction 1), which is what P2 needs, and
   decide whether the section sub-case implies it under a time-shift by a rational flow
   time (it does not; the flow is transcendental in `t`).
3. **A solvable subfamily.** Look for a three-body subfamily with a bounded inner pair
   where the stable shot at `R' -> 0` is exact (for example a restricted problem with
   `m3 -> 0` is excluded by positivity of masses, but a limit statement may give
   `v*` to every finite order, which would give an algebraic-number test).
4. **Arithmetic heights.** A bound of the certificate size by the height of x would give NE1.
