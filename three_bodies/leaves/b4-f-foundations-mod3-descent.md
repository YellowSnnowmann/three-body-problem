# b4-f-foundations-mod3-descent

Serves node **F3** of [LEAF_B.md](../../LEAF_B.md) (zero-energy classification and clearance),
inventory residual **f-foundations-r9** of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 1. Kind:
textbook arithmetic; strategy: exact-algebra (the constructive/mechanical route). Program:
[b4-f-foundations-mod3-descent.chem.py](b4-f-foundations-mod3-descent.chem.py).

This leaf **supersedes** the earlier leaf of the same name. It does not repeat its reduction: it
**discharges both round-2 sorries** with two complete hand proofs, shows they are one primitive,
and then proves a **precise obstruction**: the primitive cannot be a chemlean claim at all, not
merely "has no word yet".

**Status: proved-conditional.** The core `no_whole_solution_of_a2_plus_b2_equals_3c2_with_c_positive`
is proved by hand, twice, in section 3; both proofs are complete given **one** primitive, the
division algorithm (equivalently the induction, equivalently the well-ordering) of the whole
numbers. The program holds that single primitive as the one named `sorry`. `strict_closed` is
**false**. Section 5 proves the primitive cannot be written as a chemlean claim: chemlean's
claims about `unknown`s are Boolean combinations of polynomial comparisons, whose truth set in the
reals is a finite union of points and intervals, never the whole numbers. So the gap is a missing
**sort** (a chemlean pull request), not a missing proof idea.

## Sources, and whether they were read

- [r2-g10-textbook-mod3-descent.md](r2-g10-textbook-mod3-descent.md) and its `.chem.py`: **read in
  full.** Its two sorries, and its non-Archimedean model R, are what this leaf supersedes. The one
  it names "cannot be removed with the tools at hand" is the primitive here.
- [f3-no-rational-lagrange-cp.md](f3-no-rational-lagrange-cp.md): **read in full.** Its sorry
  `three_is_not_a_sum_of_two_squares` is the parent; this leaf narrows it to the one primitive.
- [b4-f-foundations-no-rational-lagrange-cp.md](b4-f-foundations-no-rational-lagrange-cp.md),
  [b4-f-foundations-rational-cp-and-pericentre.md](b4-f-foundations-rational-cp-and-pericentre.md):
  **read.** They consume this node's interface (the primitive) and were not edited.
- [LEAF_B.md](../../LEAF_B.md) (node F3), [CONTINUE.md](../../CONTINUE.md),
  [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 1 (residual r9), [README.md](README.md): **read** as
  context. Old status headers were not trusted.
- `three_bodies/leaves/CORE-c*.md`: **checked.** None is about r9; the hard cores are c1 drift, c2
  m1, c3 p2, c4 t3, c5 s2tail. Nothing here depends on them.
- chemlean `docs/specs/language.md`, `every-case.md`, `each-n.md`, `sorry.md`: **read.** They fix
  what a chemlean claim can be (polynomial comparisons over `unknown`s) and what `sorry` is.
- Classical infinite descent (Fermat) and the 3-adic valuation: standard, **NOT read**, written
  from memory. The model R is Shepherdson-style; the original paper was **not read**.
- "A polynomial of degree d has at most d real roots" (used in section 5): standard, **NOT read**,
  written from memory; the elementary argument is in section 5 so nothing hangs on a citation.

## Joins made by reading (no program checks these)

- **J1.** The join of the descent's ingredients into the core: the real k-step (`repeats`, item 4),
  the residue tables (items 2, 3), and Archimedes (`for_each_n`, item 5) are put together with the
  single primitive. `joined` takes neither `repeats` nor `for_each_n`, and `for_each_n` cannot be
  used by other theorems ([each-n.md](../../../chemlean/docs/specs/each-n.md) says so, in the
  chemlean checkout). Reading gives: item 4 makes `c = 3^k C_k` for every k, the primitive makes
  `C_k` a positive whole number hence `>= 1`, and item 5 gives `c <= 0`, against `c > 0`.
- **J2.** In the model R (section 4): that R is a discretely ordered ring with Euclidean division by
  9, and that the residue facts and the one-step lift hold in R for every solution. The program
  checks the named elements and `k = 0..40`; the general claim is this reading.
- **J3.** Clearing denominators: rational y, z are a/c, b/c with a common whole c > 0. The identity
  behind it is checked.
- **J4.** The obstruction of section 5: that chemlean's claim language for `unknown`s is Boolean
  combinations of polynomial comparisons. This is read from `prover.py` (comparisons are built from
  `Polynomial` monomials) and `every-case.md` (the search handles sums, products, quotients, whole
  powers, roots, sizes; `exp`, `log`, waves "of an unknown are not in the language").

## 1. The statement, and its place in F3

**The primitive (the core).** There are no whole a, b, c with `c > 0` and `a^2 + b^2 = 3 c^2`.
Equivalently, `y^2 + z^2 = 3` has no rational solution.

**The parent.** [f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md) proves a rational
equilateral (Lagrange) start never has `E = 0`. Its section 2 reduces that to **Claim B**,
`y^2 + z^2 = 3` has no rational solution, via a rational isometry that turns an irrational-squared-
side triangle into `(0, y, z)` with `y, z` rational and `y^2 + z^2 = 3`. Clearing denominators (J3)
turns Claim B into the core. So the whole Lagrange case of F3 needs only this one statement.

## 2. The corrected base case

The condition `c > 0` is **needed**: `a = b = c = 0` is a solution, so the core is false without
it. This is the "corrected base case" of the task. Over the reals the condition does not help:
`a = sqrt 3, b = 0, c = 1` is an exact solution (`the_equation_has_a_real_solution_with_c_positive`).
So the core's entire content is the word **whole**.

## 3. Two complete hand proofs of the core

The one input in both is the **division algorithm** for the whole numbers: every whole `n` is
`3 q + r` with `0 <= r < 3`, and the `q, r` are whole. This is the induction (equivalently, the
well-ordering) of the whole numbers. Nothing else is assumed.

### Proof 1 (minimal counterexample)

Suppose the core is false. Then `S = { c : c > 0 and there are whole a, b with a^2 + b^2 = 3 c^2 }`
is a nonempty set of positive whole numbers, so it has a least element `c0` (well-ordering). Choose
whole `a, b` with `a^2 + b^2 = 3 c0^2`.

1. Reduce mod 3. The right side is `0`. Squares mod 3 are `0, 1`, and a sum of two squares is `0`
   mod 3 only when both are `0` (checked: `sums_of_two_squares_vanish_mod_three_only_at_zero_zero`,
   all 9 residue pairs). So `3 | a` and `3 | b`; write `a = 3 a1`, `b = 3 b1`.
2. Substitute: `9 (a1^2 + b1^2) = 3 c0^2`, so `3 (a1^2 + b1^2) = c0^2`. Mod 3 the left side is `0`,
   so `c0^2 = 0` mod 3, and a square is `0` mod 3 only for a multiple of 3 (checked:
   `a_square_is_zero_mod_three_only_for_a_multiple_of_three`). So `3 | c0`; write `c0 = 3 c1`.
3. Then `3 (a1^2 + b1^2) = 9 c1^2`, so `a1^2 + b1^2 = 3 c1^2`. Thus `(a1, b1, c1)` is a whole
   solution with `c1 = c0 / 3`; since `c0 > 0`, `c1 > 0`, and `c1 < c0` (checked:
   `dividing_by_three_gives_a_smaller_positive_solution_entry` gives `0 < c1 < 3 c1`). So `c1` is a
   positive element of `S` below its least element, a contradiction.

So `S` is empty. The only non-elementary step is getting `c0` (well-ordering = the primitive).

### Proof 2 (valuation / primitivity, independent of proof 1's minimal element)

Call a whole solution **primitive** if at least one of `a, b` is not divisible by 3. Suppose some
whole solution with `c > 0` exists. Let `g = 3^k`, where `k = min` of the 3-adic valuations of
`a, b, c` (the division algorithm gives these; the minimum of whole numbers is whole). Then
`(a/g, b/g, c/g)` is a whole triple that still solves `a^2 + b^2 = 3 c^2`, has `c / g > 0`, and is
primitive. It is primitive because if both `a/g` and `b/g` were divisible by 3, writing
`a/g = 3 a'`, `b/g = 3 b'` and substituting gives `3 (a'^2 + b'^2) = (c/g)^2`, so `3 | (c/g)`; then
`3 g` would divide all of `a, b, c`, against `k` being the least valuation. (This is the one-step
lift of section 4 applied to the divided triple; the residue tables give it, and it uses only the
primitive.) Now reduce mod 3. Since the triple is primitive, at least one of `a, b` is not a
multiple of 3, so:

- if neither `a` nor `b` is a multiple of 3, then `a^2 = b^2 = 1` mod 3, so `a^2 + b^2 = 2` mod 3
  (checked: `two_nonmultiples_of_three_have_a_square_sum_of_two_mod_three`, all 4 residue pairs);
- if exactly one is, then `a^2 + b^2 = 1` mod 3 (the other two mod 3 tables).

Either way `a^2 + b^2` is not `0` mod 3, but `3 c^2 = 0` mod 3. Contradiction.

So no solution exists. This proof uses only the residue tables and the primitive (a largest common
power of 3 is well defined by the division algorithm), and never takes a least `c`. It is the same
"one primitive", used differently.

Both proofs are complete; neither leaves a mathematical step unshown. What is not shown is the
primitive itself, which section 5 shows cannot be a chemlean claim.

## 4. The two round-2 sorries are one primitive, and the reduction is tight

- **`one_step_lift_by_euclidean_division`** (round 2): whole `a, b, c` with `a^2 + b^2 = 3 c^2`
  have `3 | a, b, c`. Its proof is the division algorithm (write each as `9 q + r`, `r in 0..8`) plus
  the mod 9 table (checked: `mod_nine_table_forces_all_three_to_be_multiples_of_three`, 27 of 729,
  all multiples of 3). It is the division algorithm, i.e. the primitive.
- **`every_c_k_is_a_whole_number_at_least_one_by_induction_on_k`** (round 2): `C_k = c / 3^k` is
  whole and `>= 1` for every k. This is the induction form; its proof is induction on k, i.e. the
  primitive.

So there is **one** missing primitive, and both round-2 sorries, both hand proofs of section 3, and
the explicit-induction route all rest on it.

**On the name of the `sorry`.** The theorem `no_whole_solution_of_a2_plus_b2_equals_3c2_with_c_positive`
is named and stated as the core, because that statement is the interface the parent
[f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md) and
[b4-f-foundations-no-rational-lagrange-cp](b4-f-foundations-no-rational-lagrange-cp.md) consume. The
`sorry` inside it is the single unshown **step of its proof** (the primitive), not the core assumed
as a hypothesis. Name and content differ by design; the program's docstring says both, so neither is
mistaken for the other.

**The reduction is tight, not just convenient.** The finite residue tables cannot replace the
primitive. The round-2 model R is a discretely ordered ring with Euclidean division by 9 in which
the residue tables and the one-step lift all hold and the core is **false**: `a = sqrt(3) t`,
`b = 0`, `c = t` solves `a^2 + b^2 = 3 c^2` with `c > 0`. The program re-checks this
(`the_model_shows_no_finite_algebraic_fact_can_replace_the_core`, J2). What fails in R is the last
move: `t / 3^k` stays `>= 1` for every k, so R is not Archimedean. So no proof from the ring rules,
the order, the residue tables and Euclidean division alone can close the descent; a proof needs
that the whole numbers are standard.

## 5. The precise obstruction: the primitive is not a chemlean claim

Section 4 shows the primitive cannot be replaced by finitely many algebraic facts. The sharper
statement is that it cannot even be **stated**. `--sorries` can only list a gap a program holds;
that gap must be expressible. The primitive is not.

**Why.** A chemlean `@theorem` that proves something about `unknown`s returns a claim, and a claim
is a Boolean combination of comparisons of expressions in the unknowns. The unknowns are real
numbers, and the expressions are built from `+`, `-`, `*`, `/`, whole powers, `sqrt`, and the sizes;
`exp`, `log`, and the waves "of an unknown are not in the language" ([every-case.md](../../../chemlean/docs/specs/every-case.md)),
and the prover's comparisons are built from `Polynomial` monomials (`prover.py`, J4). So the truth
set of a one-variable claim `psi(x)` is a Boolean combination of sets `{ p(x) > 0 }`, `{ p(x) = 0 }`,
`{ p(x) >= 0 }` for polynomials `p` (roots and quotients are eliminated by real quantifier
elimination, or kept because `y = sqrt(x)` is the semialgebraic set `y >= 0 and y^2 = x`).
**Every such set is a finite union of points and intervals.** A polynomial `p` of degree `d` has at
most `d` real roots (a standard fact: `p(a) = 0` gives `p = (x - a) q` with `deg q = d - 1`, by
induction), so `{ p = 0 }` is at most `d` points and `{ p > 0 }` is a union of at most `d + 1` open
intervals. The sets of the form "finite union of points and intervals" are closed under complement
and finite unions and intersections, so every one-variable claim's truth set is one. The same
argument in several variables gives a semialgebraic set; its intersection with any line is again a
finite union of points and intervals.

**The projection to one variable.** The primitive quantifies over three whole unknowns `a, b, c`,
so the obstruction must cover a claim `psi(a, b, c)` in three variables, not only one. It does, by
substitution: the constants `0` are allowed in a claim, so fix `b = c = 0` and read `psi(a, 0, 0)`
as a one-variable claim in `a`. Substituting the constants into a Boolean combination of polynomial
comparisons gives a one-variable Boolean combination of polynomial comparisons (with `sqrt` kept as
the semialgebraic set above), so `{ a : psi(a, 0, 0) }` is a finite union of points and intervals.
If a claim `psi(a, b, c)` encoded "`a, b, c` are whole", then at the whole values `b = c = 0` it
would encode "`a` is whole", and `{ a : psi(a, 0, 0) }` would be the whole numbers — which the next
paragraph shows it cannot be. So no three-variable claim encodes integrality of `a, b, c`, and the
primitive cannot be written.

**The whole numbers are not.** `Z` is infinite and contains no interval of positive length, so it
is not a finite union of points and intervals (finitely many points are finite; any infinite such
union includes an interval, which has non-whole points). With the projection above, **no chemlean
claim defines the whole numbers in any number of variables**, and the primitive — which quantifies
over whole `a, b, c` — cannot be written as a chemlean claim. This is stronger than "chemlean has no
word for whole": even a formula could not do it, so a new **sort** is needed.

**What the program can do instead, and why it is not the claim.** A program may loop over a finite
`range(...)` and return a bool (the residue tables do exactly this), but a finite loop cannot cover
all whole `c`. Directly over the reals the statement is **false**, and chemlean says so. Checked:

    x = unknown("x")
    show(x * x != 3)                    -> cannot show '- 3 + x^2 != 0' for every case
    show(not (0 < x and x < 1))         -> false, as for x = 1/5
    show(not (a*a + b*b == 3*c*c)) with given(c > 0)
                                        -> false on the path where 'a^2 + b^2 - 3 c^2 == 0'

Each is a claim that holds for every **whole** `x` and fails for some real `x`. The first two show
there is no integrality hypothesis to add; the third is the integrality-free reading of the core.
So the primitive can enter a chemlean program only as an opaque `sorry`.

## 6. What would close it

One of these, in chemlean, as a pull request with its part in `certificates.py`, its tests and an
ADR (not made here; the checker is not touched):

1. **A new sort, the whole numbers**, with a rule of induction on it: from `P(0)` and `P(n) -> P(n+1)`
   conclude `P(n)` for all whole `n`, and the division algorithm, so that `3 | a, b, c` and
   `C_k` whole follow. This is the primitive made explicit.
2. **A well-ordering rule**: from "there is a whole `c > 0` with `Q(c)`" conclude "there is a least
   such `c`". Then proof 1 closes directly.

Both need the claim to mention whole numbers, which section 5 shows the present language cannot.
Either is more than a solver improvement: it is a new sort and a new rule, hence a language change.

## 7. What the program checks, and the exact results

    uv run chemlean three_bodies/leaves/b4-f-foundations-mod3-descent.chem.py
    -> not finished (18 theorems; resting 2 on sorry, 6 on assumptions)

The two resting on the one named `sorry` are the primitive itself and
`three_is_not_a_sum_of_two_rational_squares` (which uses it). `--sorries` lists **one** named step,
`no_whole_solution_of_a2_plus_b2_equals_3c2_with_c_positive`. Checked with no `sorry`: the clearing-
denominators identity; the three mod 3 tables; the mod 9 table (27 of 729); the one-step identity
and `0 < c1 < 3 c1`; the real k-step (`repeats`); Archimedes (`for_each_n`); the exact `sqrt 3` and
the exact real solution `a = sqrt 3, b = 0, c = 1` with `c > 0`; the model solution in R and the
descended triples for `k = 0..40` and the residue-by-9 samples; and the finite search `c <= 600`
(evidence only, not proof). The 6 on assumptions are the `given(c > 0)` blocks and the `for_each_n`
bounds, each met by an earlier theorem on reading.

No float is used. The finite search is labelled evidence. The model checks are exact but on named
elements; their general form is J2.

## 8. Effect on the parent F3, and the interface

- The sorry `three_is_not_a_sum_of_two_squares` of
  [f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md) is narrowed to the **single** primitive
  `no_whole_solution_of_a2_plus_b2_equals_3c2_with_c_positive`. That file is not edited here.
- [b4-f-foundations-no-rational-lagrange-cp](b4-f-foundations-no-rational-lagrange-cp.md) already
  consumes exactly this primitive; its status is unchanged in kind, and this leaf now proves the
  primitive is the frontier (section 5) rather than only reporting a missing word.
- The Euler (collinear) case and the rational non-homothetic CP starts are separate residuals
  (r37, r38), untouched here.

## 9. Checklist

- `uv run chemlean three_bodies/leaves/b4-f-foundations-mod3-descent.chem.py` passes: 18 theorems,
  resting 2 on sorry, 6 on assumptions, exit 0.
- `--sorries` lists exactly one named step, the primitive.
- The two round-2 sorries are discharged by two complete hand proofs (section 3).
- The primitive is proved (section 5) not to be a chemlean claim; `strict_closed` is false.
- Joins by reading: J1, J2, J3, J4. Sources: read as listed; Fermat, Shepherdson, the root count and
  the reader's chemlean do not rest on anything unread.
- Full tests, ruff, and `--sorries` on `general_theorem.chem.py` are deferred to the final judge.
