# b4-o-oscillatory-c7-arithmetic-membership: the integrality step behind o7 Lemma 4

Group o-oscillatory, serving node O3 of `LEAF_B.md` (the "arithmetic membership" of a rational
start). Inventory residual covered: **o-oscillatory-r45**. Kind: textbook arithmetic.

Program: [b4-o-oscillatory-c7-arithmetic-membership.chem.py](b4-o-oscillatory-c7-arithmetic-membership.chem.py).
`uv run chemlean` on it prints `ok (8 theorems; resting 6 on assumptions)`; `--sorries` prints the
same line with no `sorry`; ruff passes. It checks the exact algebra, the real order dichotomy, and
all three distance bounds.

Status: **proved.** The claim o7 leaves as its only named `sorry`,
`nonzero_integer_is_at_least_one`, is a textbook fact about the integers and is proved in full
here (section 2). The program carries no `sorry`. The single step that is *not* machine-checkable —
"a nonzero whole number is `>= 1` or `<= -1`" — is shown in section 3 to be **unstatable** in
chemlean, by proof and not by appeal: a chemlean hypothesis cannot pick out the whole numbers, and
no `repeats` invariant can carry the fact either. `strict_closed = false`, but not as a provisional
gap: the reason is itself proved (section 3). This is the obstruction the group's *Strategy C*
("prove the impossibility facts that fence what a certificate can be") asks for.

The leaf does not edit `o7-rational-start-on-the-infinite-orbit.*`; it supersedes o7's `sorry` by
proving exactly what that `sorry` stands for.

## 1. The lemma, exactly

The task names `nonzero_integer_is_at_least_one`, whose o7 docstring is "a nonzero whole number has
square at least 1". Made exact:

**Lemma (integrality).** For every integer `m`, if `m != 0` then `m^2 >= 1`.

**Corollary (cross difference; o7 Lemma 4).** Let `a, b, p, q` be integers with `b > 0`, `q > 0`
and `a/b != p/q`. Then `|a/b - p/q| >= 1/(b q)`.

**Vector form (the parent's use).** Let `x, y` be distinct rationals in `Q^n`. Then `|x - y| >=
1/(B Q)`, where `B, Q` are common denominators of `x` and `y`.

The corollary is the content of `the_whole_arithmetic_lemma` of
`o7-rational-start-on-the-infinite-orbit.chem.py`, the conjunction of the integrality lemma with the
program-checked reduction `distinct_fractions_are_far_apart`. Proving the integrality lemma
discharges that `sorry` (section 6).

## 2. The complete proof (by hand, over the integers)

Let `Z` denote the integers with their usual order. Exactly one fact about them is used.

**(D) Discreteness of `Z`.** Every positive integer is `>= 1`; equivalently, there is no integer
strictly between `0` and `1`. This is the statement that `1` is the least positive integer — the
well-ordering of the positive integers. It is a defining property of `Z` and is not a join from any
source: it is the axiom of the ambient object. (It is what separates `Z` from `Q`.)

**Proof of the integrality lemma.** Let `m` be an integer with `m != 0`. The absolute value `|m|` is
an integer (`Z` is closed under negation and has a total order), and `|m| > 0` because `m != 0`. By
(D), `|m| >= 1`. Squaring is monotone on the nonnegative reals, so `m^2 = |m|^2 >= 1^2 = 1`. ∎

**The lemma is exactly (D), for the relevant `m`.** `m^2` is a nonnegative integer; if `m^2 = 0`
then `m = 0` (a product in the domain `Z` is zero only if a factor is), against `m != 0`; so `m^2`
is a positive integer. Conversely, if the integrality lemma holds and `n` is a positive integer,
then `n != 0` gives `n^2 >= 1`, and `n > 0` turns that into `n >= 1`. So (D) and the lemma are
equivalent on the positive integers: nothing weaker than (D) is used, and nothing stronger is
needed.

**Proof of the corollary.** Let `m = a q - b p`. It is an integer (`Z` is closed under products and
differences). It is nonzero: if `m = 0` then `a q = b p`, and dividing the equality by the positive
integer `b q` gives `a/b = p/q`, against `a/b != p/q`. So `m` is a nonzero integer and the
integrality lemma gives `|m| >= 1`. Then

    |a/b - p/q| = |(a q - b p)/(b q)| = |m|/(b q) >= 1/(b q),

the first equality clearing denominators exactly over the rationals (`b q > 0`) and the last
dividing by the positive `b q`. ∎

**Proof of the vector form.** `x != y`, so some coordinate `i` differs. Write `x_i = a/b`,
`y_i = p/q` in lowest terms. Apply the corollary to that coordinate: `|x - y| >= |x_i - y_i| >=
1/(b q) >= 1/(B Q)`, since `b <= B` and `q <= Q` (a common denominator is a multiple of the lowest
one). ∎ (This is the form the parent uses: one coordinate where the two points differ.)

## 3. Why chemlean cannot state the integrality (a proved obstruction)

The previous pass said the integrality "is not expressible, since the prover is a real closed
field". That is true but was left as an appeal. Here it is a proof, in three parts, all elementary.

**3.1 What a chemlean claim can say.** A chemlean `unknown` is "a number that nobody has chosen": an
arbitrary real. The formulas built from unknowns are rational functions of them (`+ - * / **`, and
`sqrt`), and a *claim* is a comparison `<`, `<=`, `==`, `!=`, `>=`, `>` of two such formulas. A
`given` (or a branch of an `if`) is a finite conjunction of such comparisons; an `if` splits a
theorem into finitely many such conjunctions. Clearing the divisions by the (given) nonzero
denominators turns each comparison into a polynomial (in)equality in the unknowns, except for
`sqrt`: a `sqrt(u)` is algebraic (its graph is `y^2 = u`, `y >= 0`), so a comparison involving it
is decided on a finite union of points and intervals by the same finite-roots argument as 3.2
applied to its defining polynomial. So:

> **The solution set, in the unknowns, of any chemlean hypothesis — any one branch of any proof —
> is a Boolean combination of polynomial (in)equalities: a *semialgebraic* set.**

**3.2 A semialgebraic set in one variable is a finite union of points and intervals.** If `p` is a
nonzero polynomial in one variable, it has finitely many roots `r_1 < ... < r_k`; on each of the
`k+1` open intervals they cut out, the sign of `p` is constant, so `{p > 0}` (and `{p >= 0}`,
`{p = 0}`, `{p != 0}`, `{p < 0}`) is a finite union of points and intervals; and the class of finite
unions of points and intervals is closed under Boolean operations. ∎ (This is the elementary content
of the o-minimality of the real field; van den Dries, *Tame Topology and O-minimal Structures*
(1998), and Marker, *Model Theory* (2002), give the general statement but are **named, not read** —
nothing here rests on them, since the one-variable fact above is proved outright.)

**3.3 The whole numbers are not semialgebraic, so the integrality is not a chemlean claim.**
Suppose the hypothesis "`m` is a nonzero integer", written in the pair form `m = a q - b p` with
`(a, b, p, q)` ranging over integers, were a finite conjunction of polynomial comparisons in the
unknowns `a, b, p, q`. Fix `b = p = q = 1` and put `a = m`. The result is a Boolean combination of
polynomial comparisons in the single variable `a`, and the only `a` it accepts are the integers
(the ones making `a, b, p, q` whole; the extra `a q - b p != 0` only removes `a = 1`). By 3.2 that
set is a finite union of points and intervals. But it is `Z \ {1}`: infinite, and containing no
interval (every interval holds a non-integer). A finite union of points is finite, and no interval
is contained in `Z \ {1}`. Contradiction. ∎

So no chemlean hypothesis can pick out the integers. In particular the integrality lemma is not a
chemlean claim: its hypothesis cannot be written.

**3.4 The bare statement is also false over the reals.** Drop the unwritable hypothesis and the
claim is `given(D != 0): show(D*D >= 1)`, which is false: `D = 1/2` is a counterexample. chemlean
agrees — running that two-line probe it reports

    error: '- 1 + D^2 >= 0' does not hold in every case: it fails for D = -1/3

(and equally at `D = 1/2`). The program below machine-checks the counterexample as theorem 4
(`a_nonzero_real_square_can_be_below_one`: `(1/2)^2 = 1/4 < 1` and `1/2 != 0`). So chemlean is
*right* to reject the integrality as a real statement; what is missing is a theory of `Z`, which is
a chemlean pull request, not a gap in this proof.

**3.5 No `repeats` invariant can carry it either.** One might hope to reach the integers by an
induction on `|m|`, as a sum of `+-1` steps from `0`. It fails, and provably. A `repeats` step
`m -> m + e` with `each=[e^2 == 1]` moves by `+-1` (`e^2 = 1` gives `e = 1` or `e = -1` over the
reals). Its `keeps` is a conjunction of comparisons, so its truth set `S` in the changing unknown
`m` is semialgebraic (3.1). `repeats` demands that `keeps` survive *every* step from *any* real
satisfying it: `m in S` implies `m +- 1 in S`. Hence `S = S + Z` (closed under all integer shifts).
The start needs `0 in S`. To conclude the integrality we need `S` to miss `(0,1) u (-1,0)` — no
nonzero `m` of square below `1`. Being a union of integer translates of `A := S ∩ [0,1)`, `S` misses
`(0,1)` only if `A = {0}`, which forces `S = Z` — not semialgebraic, by 3.3. So no such `S` exists
and the induction cannot be written. (A probe confirms it: `repeats([(m, m+e)], ..., keeps=[m^2(m^2-1)
>= 0], each=[e^2 == 1])` is refused with "`- m^2 + m^4 >= 0` is not kept by every step".)

This is why the group's Strategy C asks for exactly this kind of fact: it pins what a certificate can
be. The integrality is a theorem of `Z`, unreachable from chemlean's reals, and that is now proved,
not conjectured.

## 4. The program, and what it checks

`b4-o-oscillatory-c7-arithmetic-membership.chem.py`, eight theorems, no `sorry`:

1. `clearing_the_denominators_is_exact`: `(a/b - p/q) (b q) = a q - b p`, exact for `b, q > 0`.
2. `a_zero_cross_difference_means_equal_fractions`: `a q - b p = 0` gives `a/b = p/q`; its
   contrapositive is the distinctness step "`m != 0`".
3. `a_square_is_at_least_one_exactly_outside_the_unit_interval`: the three order cases
   `m >= 1`, `m <= -1`, `-1 < m < 1` characterise `m^2 >= 1` — the whole of the integrality that
   the reals can see (section 3 says why the fourth case, "`m` is a whole number", cannot be added).
4. `inside_the_unit_interval_the_square_is_below_one`: the interior `-1 < m < 1` gives `m^2 < 1`.
5. `a_nonzero_real_square_can_be_below_one`: `1/2` is a nonzero real with square below `1` — the
   machine-checked counterexample to the bare real statement (3.4).
6. `distinct_fractions_are_far_apart`: from `(a q - b p)^2 >= 1`, the cleared bound
   `((a/b - p/q)(b q))^2 >= 1` — o7's own reduction, re-checked.
7. `the_distance_bound_when_the_cross_difference_is_one_or_more`: the bound from `a q - b p >= 1`.
8. `the_distance_bound_when_the_cross_difference_is_minus_one_or_less`: the bound from `a q - b p
   <= -1`.

Theorems 3 and 4 are the machine-checked dichotomy `{m : m^2 >= 1} = (-oo,-1] u [1,oo)` over the
reals; 6 to 8 are the corollary in cleared form. The one unstated step — that every nonzero whole
number falls in one of the two order cases — is a theorem of `Z` (section 2) and is not a chemlean
claim (section 3). Composing that hand step with theorems 7 and 8 gives `the_whole_arithmetic_lemma`.

## 5. The `--sorries` count in o7 (clarified)

`uv run chemlean --sorries three_bodies/leaves/o7-rational-start-on-the-infinite-orbit.chem.py`
reports:

    not finished (3 theorems; resting 2 on sorry, 2 on assumptions)
      ...:24: theorem 'nonzero_integer_is_at_least_one'
        to show: a nonzero whole number has square at least 1 (integrality of a q - b p)
        waiting for it: theorem 'the_whole_arithmetic_lemma'

The "2" is a **count of theorems**, not of `sorry`s. There is exactly **one** named `sorry`; the two
theorems that rest on it are that theorem itself and `the_whole_arithmetic_lemma`, its conjunction
with `distinct_fractions_are_far_apart`. o7's `.md` section 8 lists one `sorry`, which is correct.
This leaf's own `--sorries` is empty.

## 6. Interface to the parent (O3) and to o7 Corollary 5

* **o7 `the_whole_arithmetic_lemma`.** It is `distinct_fractions_are_far_apart() and
  nonzero_integer_is_at_least_one()`. The first factor is re-checked here (theorem 6); the second is
  proved by hand in section 2. So the `sorry` is discharged. No dependency on H or on any other node
  is created or removed.
* **o7 Corollary 5 (Liouville test).** Its only arithmetic input is the bound
  `|x* - x_k| >= 1/(b q_k)` for a fixed rational `x*` of denominator `b` against rationals `x_k` of
  denominator `q_k`. That bound is this leaf's corollary (vector form). Nothing here supplies the
  *rate* note 143 is missing (o7 section 5), so it does not close Q-O; it closes only the arithmetic
  step.
* **Cross-node.** No other O leaf's integrality `sorry` is a different fact; `b4-o-oscillatory-
  cycle-calculus.md` part 6 and `b4-o-oscillatory-real-specialization.md` cite the same one, and this
  leaf proves it (and part 6's own `J-int` is the same hand proof, restated here with the exactness
  that section 3 supplies). Where the H fleet needs the same arithmetic: it is the same statement,
  and it has the same, now-proved, mechanization limit.

## 7. What is shown, and what is not

**Shown.** The integrality lemma for every integer, and its equivalence to the discreteness of `Z`
(section 2, by hand); the cross-difference corollary (o7 Lemma 4) and its vector form; the
machine-checked algebra and real dichotomy and all three distance bounds (section 4, no `sorry`);
and the obstruction (section 3, proved): no chemlean hypothesis can state the integrality, the bare
real statement is false, and no `repeats` invariant can carry it.

**Not claimed.** That any rational start lies on the oscillatory orbit, or in `Omega(P)`; that none
does. Those are O1-O3 and are reduced in `o7-...md` and `b4-o-oscillatory-real-specialization.md`.
Nothing here rests on note 143 or on any unread source.

**Status and closure.** `status = proved`: the lemma, as a statement about the integers, is shown in
full, with no `sorry` and no join from any source. `strict_closed = false`: the integrality is not
reachable by chemlean — and section 3 proves that this is impossible, not merely undone. The
discharge is a hand proof of a true arithmetic theorem; the checker cannot host it. This matches the
repository convention that a step the checker cannot reach keeps `strict_closed = false` even when
proved (cf. `b4-f-foundations-mod3-descent.md`, whose single arithmetic core is the well-ordering of
the positive whole numbers, held as a named `sorry`).

## 8. Sources, and whether they were read

| Source | Status |
| --- | --- |
| `o7-rational-start-on-the-infinite-orbit.chem.py` / `.md` | **read in full.** Its Lemma 4 is the corollary; its section 5 is the arithmetic test; its `sorry` is the target. |
| `b4-o-oscillatory-cycle-calculus.md` part 6 | **read.** States the same integrality proof (its `J-int`). This leaf supersedes it: the statement made exact, and the expressibility obstruction (section 3) added. |
| `three_bodies/notes/143-b-infinite-matches.md` | **quoted through o7, not opened here.** Nothing here rests on it; the arithmetic is self-contained. |
| chemlean `docs/specs/language.md`, `every-case.md`, `each-n.md`; `src/chemlean/prover.py` (`unknown`, `repeats`) | **read.** Source of the class of chemlean claims and of the `repeats` rule used in section 3. |
| `b4-f-foundations-mod3-descent.md` / `.chem.py`; `a1-sqrt-independence.md` / `.chem.py` | **read.** The repository's convention for an unexpressible arithmetic core. |
| van den Dries (1998), Marker (2002) on o-minimality; Tarski–Seidenberg | **named, not read.** Only the name "semialgebraic / o-minimal" is borrowed; the one-variable fact used (3.2) is proved outright, so nothing rests on the sources. |

Nothing rests on a source that was only quoted.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-c7-arithmetic-membership.chem.py
    -> ok (8 theorems; resting 6 on assumptions)
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-c7-arithmetic-membership.chem.py
    -> ok (8 theorems; resting 6 on assumptions)   [no sorry listed]
uv run ruff check three_bodies/leaves/b4-o-oscillatory-c7-arithmetic-membership.chem.py
    -> All checks passed!
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-c7-arithmetic-membership.chem.py
    -> 1 file already formatted
uv run chemlean --sorries three_bodies/leaves/o7-rational-start-on-the-infinite-orbit.chem.py
    -> not finished (3 theorems; resting 2 on sorry, 2 on assumptions)
       theorem 'nonzero_integer_is_at_least_one' waiting for 'the_whole_arithmetic_lemma'
```

Probes (scratch, not kept in the repository): `given(D != 0): show(D*D >= 1)` is refused with
`'- 1 + D^2 >= 0' does not hold in every case: it fails for D = -1/3` (3.4); and
`repeats([(m, m+e)], start=[(m, 0)], keeps=[m*m*(m*m-1) >= 0], new=[e], each=[e*e == 1])` is
refused with "`- m^2 + m^4 >= 0` is not kept by every step" (3.5).
