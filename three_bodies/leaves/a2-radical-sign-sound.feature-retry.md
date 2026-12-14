# A2 feature retry: integers and explicit finite sets

Leaf: `a2-radical-sign-sound`. Chemlean commit: `6f04e153`
(`Merge pull request #127 from tinyhumansai/gap-finite-sets`, full hash
`6f04e153299ade20f6e562c101820d66d7e436f7`). Date: 2026-12-14.

Status: **blocked. No sorry removed. No CANDIDATE STRICT result.**
The one named sorry, `a_nonzero_sum_halts_and_zero_returns_zero` (line 106), stands for
Lemma a1 in full and is left exactly as it was.

## The statement attempted, unchanged

The sorry stands for:

> Lemma a1: sqrt of rationals in pairwise distinct square classes are linearly
> independent over Q, so a nonzero merged coefficient list has a nonzero value and
> the loop halts.

Its quantifier is over every finite family: every positive rational `x_1, ..., x_k`
(any `k`) with no two in rational square ratio, and every rational coefficient list
`a_1, ..., a_k`. The conclusion is the iff in `a2-radical-sign-sound.md`: the merged
coefficients all vanish iff the true value `V = sum a_i sqrt(x_i)` is 0, and the loop
therefore halts on a nonzero merged list. No hypothesis, case or conclusion was
weakened, widened or replaced by examples, and no antecedent was added.

## Feature examined at 6f04e153

Read before use:

- [ADR 40](../../../chemlean/docs/adr/0040-least-and-greatest-of-finitely-many.md) and
  [docs/specs/finite-sets.md](../../../chemlean/docs/specs/finite-sets.md): `least` and
  `greatest` of **written-out** polynomials in unknowns. No set type, no set a condition
  picks out, and no index range `0..n-1` with a symbolic `n`; the spec says a family of
  unknown length needs words the language has not.
- [ADR 39](../../../chemlean/docs/adr/0039-whole-numbers-floors-and-divisors.md): the
  whole-number atoms (`whole`, `floor`, `multiple`) are **checker only**. The prover does
  not write them and no program can use them yet. `unknown()` has no whole-number flag, and
  there is no `integer(name)` whole-number unknown (the `integer(name)` in the language is
  an exact-wave angle name, ADR 34). There is no `multiple`/divisor step in a proof file a
  prover writes, and no gcd.

## Why the feature cannot reach the sorry

- **The finite-family quantifier cannot be written.** ADR 40 refuses a symbolic-length
  family and a set a condition picks out. `least`/`greatest` take members written out, so
  they can say "the least of `c_0, ..., c_9`", not "for every finite family". Writing one
  explicit `k` would be the forbidden replacement of a universal statement by examples.
- **`least` is the wrong object even for an explicit family.** `least` is an order
  minimum of polynomials. Independence over Q is not an order statement: it needs the
  multiquadratic field basis `sqrt(r_I)` (a1's Claims N and B) and a rational-square
  predicate on ratios. ADR 40's members are polynomials, and a root, fraction or another
  `least` is refused, so the objects in a1 (roots, square classes, primes) cannot even be
  members.
- **Integers are not usable.** To say "s is squarefree" and "the primes dividing u v" a
  proof needs whole unknowns, divisibility, and a squarefree predicate. ADR 39 has these
  at the checker only; `unknown` cannot declare a whole number, and the prover writes no
  `whole`, `floor` or `multiple` step. So the reduction in a1 Section 2 (to distinct
  squarefree integers) cannot be stated in a `.chem.py` theorem.
- **The mathematics is larger than "integers and finite sets".** Even with a set type and
  integers, the gap map's guess that these two features finish a1/a2/a3 does not hold: the
  proof needs linear independence of radicals over Q, i.e. a rule for the basis of a
  multiquadratic field (or a radical-atom independence rule), not a minimum and not
  divisibility.

## Probes run (exact output)

- `sqrt(2)` as a literal in a theorem is a bounded inexact number, so no symbolic radical
  can be formed from a written radicand:
  `p1.chem.py:9: error: 1.414213562 ± 3.8e-10 is not exact, so nothing can be proved for every case with it`
- Chemlean does not know that distinct root atoms are independent, so it will not show the
  mixed-sign nonzero claim that a1 supplies:
  `p3.chem.py:9: error: cannot show 'a sqrt(x) + b sqrt(y) != 0' for every case. It may still be true: split it into smaller steps, or name what helps with show(claim, using=[...])`
- A sum of two positive roots is shown (`a sqrt(x) + b sqrt(y) > 0` from `a, b > 0`), but
  that uses positivity only; it is not independence and does not touch the sorry.

## Commands and exact output (from worktrees/h-polar-leaves)

```text
$ uv run chemlean three_bodies/leaves/a2-radical-sign-sound.chem.py
three_bodies/leaves/a2-radical-sign-sound.chem.py: not finished (5 theorems; resting 1 on sorry)
exit=0

$ uv run chemlean --sorries three_bodies/leaves/a2-radical-sign-sound.chem.py
three_bodies/leaves/a2-radical-sign-sound.chem.py: not finished (5 theorems; resting 1 on sorry)
  three_bodies/leaves/a2-radical-sign-sound.chem.py:106: theorem 'a_nonzero_sum_halts_and_zero_returns_zero'
    to show: Lemma a1: sqrt of rationals in pairwise distinct square classes are linearly independent over Q, so a nonzero merged coefficient list has a nonzero value and the loop halts; the hand proof is in a2-radical-sign-sound.md
exit=0

$ uv run chemlean --proofs /tmp/a2-radical-sign-sound-feature-proofs.json three_bodies/leaves/a2-radical-sign-sound.chem.py
three_bodies/leaves/a2-radical-sign-sound.chem.py: not finished (5 theorems; resting 1 on sorry)
/tmp/a2-radical-sign-sound-feature-proofs.json: ok (0 theorems about every case, checked again)
exit=0
```

The proofs file holds `theorems: []` (0 statements about every case). The four passing
theorems are concrete computations on grids and named cases, not universal symbolic
proofs, so nothing new here is a machine proof of a1.

## The open step left, and what is missing

- Open step: `a2-radical-sign-sound.chem.py:106`,
  `a_nonzero_sum_halts_and_zero_returns_zero`, equal to Lemma a1.
- Missing feature: a way to state a finite family of symbolic length and a set a
  condition picks out (ADR 40, "Not part of the language", items 1 and 2), together with
  prover support for whole numbers, divisibility and a squarefree predicate (ADR 39,
  "What is not done").
- Missing mathematics / rule: linear independence of square roots of rationals in distinct
  square classes over Q, as an independence fact for radical atoms (equivalently the
  multiquadratic field basis of a1's Claim B). `least` and integers do not supply it.

## Verdict

No sorry was proved by chemlean, so none was removed. This is not CANDIDATE STRICT and
nothing is promoted. Only this retry file was written; the chem and markdown files, the
theorem and sorry counts, parents, other leaves, chemlean and config are unchanged.

Sources read: chemlean ADR 39, ADR 40, `docs/specs/finite-sets.md`,
`docs/specs/language.md`, `docs/specs/each-n.md`; this leaf's `.chem.py` and `.md`; a1's
`.md`. Besicovitch 1940 and Mordell 1953 remain quoted by name only, not read.
