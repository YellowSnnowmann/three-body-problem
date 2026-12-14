# a1 square-root independence: feature retry after integers and explicit finite sets

- **Worktree:** `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, branch `h-polar-leaves`, base commit `03a4f4f`.
- **Editable chemlean:** `/home/ubuntu/work/chemlean`, main `6f04e153` (merge of PR #127 `gap-finite-sets`; the integers checker PR #128 `e5ec6f19` is also in main).
- **Verdict:** BLOCKED. The theorem `sqrt_independence` stays a sorry. The two features cannot express the claim's quantifier, and they do not supply the vocabulary to state it even for one fixed length. No proof was obtained, so nothing is promoted and nothing is candidate.
- **Scope kept:** the original hypotheses and conclusion are unchanged. No example replaces the universal statement. Only this leaf's files changed.

## The original statement, unchanged

> Distinct squarefree positive integers `s_1, ..., s_n` have `sqrt(s_1), ..., sqrt(s_n)` linearly
> independent over `Q`. Equivalently, for every `n` and every finite set of distinct squarefree
> integers, a rational sum `sum a_i sqrt(s_i)` is zero only if every `a_i` is zero.

The leaf's hand proof (`a1-sqrt-independence.md`, Sections 2 to 5) proves exactly this, by induction
on `n` (Claim N(n)). That proof is still a hand proof. No program checks any part of it.

## What the two features actually provide

### Integers

- ADR 39 gives the **checker** a `whole` atom, a `floor` atom, and three steps (`floor`, `whole`,
  `multiple`). It is accepted for the checker only. The prover writes none of it.
- `integer("n")` marks one named unknown as a whole number, for a whole turn. It does not make the
  prover able to do whole arithmetic. A direct probe of `n > 0` giving `n >= 1` for `integer("n")`
  failed (probe 4 below). The hand-written certificate steps of ADR 39 are not reachable from a
  `@theorem` body.
- There is **no squarefree predicate** for a whole number, and no claim that a whole number is not a
  rational square.

### Explicit finite sets

- ADR 40 and `docs/specs/finite-sets.md` give `least(...)` and `greatest(...)` for members that are
  **written out** in the program. The length is fixed in the program. `least(a, b)` works (probe 5).
- ADR 40, "Not part of the language", says outright: no index ranges `0..n-1` with a symbolic `n`;
  no set type; no `forall i < n`; no induction on `n` that adds one member to the least.
- `docs/specs/every-case.md` says: "It has no sets. The least and greatest of numbers that are
  written out are words, but a family with a symbolic length, and an induction on the number of its
  members, are not."

## Attempts made, with exact outputs

All probes ran from the worktree with `uv run chemlean /tmp/<probe>.chem.py`, so they used the
editable chemlean at `6f04e153`.

### Probe 1: a family of symbolic length ("for every n")

```python
n = integer("n")
s = [unknown(f"s{i}") for i in range(n)]
```

This is the smallest attempt to make the `n` in `s_1, ..., s_n` symbolic. Output:

```text
/tmp/probe6.chem.py:5: error: TypeError: 'Unknown' object cannot be interpreted as an integer
EXIT:1
```

There is no indexed number `s(i)`, and no list whose length is a whole unknown. The length must be a
Python integer fixed when the file is read.

### Probe 2: the statement for one fixed pair, symbolic radicands, whole coefficients

```python
s1 = unknown("s1", above=0)
s2 = unknown("s2", above=0)
a = integer("a")
b = integer("b")

@theorem
def two_roots_independent():
    with given(s1 == 2, s2 == 3, a * sqrt(s1) + b * sqrt(s2) == 0):
        return show(a == 0 and b == 0)
```

Output:

```text
/tmp/probe7.chem.py:11: error: cannot show 'b == 0' for every case. It may still be true: split it into smaller steps, or name what helps with show(claim, using=[...]) (on the path where 'a == 0')
EXIT:1
```

Even if the length is fixed, the prover has no independence or irrationality rule. This is not
evidence for the general claim, and it is not offered as one.

### Probe 3: concrete radicands

```python
a, b = integer("a"), integer("b")

@theorem
def sqrt2_and_sqrt3_are_independent_over_whole_coefficients():
    with given(a * sqrt(2) + b * sqrt(3) == 0):
        return show(a == 0 and b == 0)
```

Output:

```text
/tmp/probe4.chem.py:8: error: 1.414213562 ± 3.8e-10 is not exact, so nothing can be proved for every case with it
EXIT:1
```

`sqrt(2)` on a concrete non-square is an inexact number, not an exact root atom. Concrete non-square
radicands cannot appear in a theorem at all. Only `sqrt` of a symbolic unknown is an exact atom.

### Probe 4: whole-number arithmetic in the prover

```python
n = integer("n")

@theorem
def a_positive_whole_number_is_at_least_one():
    with given(n > 0):
        return show(n >= 1)
```

Output:

```text
/tmp/probe2.chem.py:8: error: cannot show '- 1 + n >= 0' for every case. It may still be true: split it into smaller steps, or name what helps with show(claim, using=[...])
EXIT:1
```

The `whole` rule lives in `certificates.py`, not in the prover. A theorem body cannot use it.

### Probe 5: what explicit finite sets do support

```python
a = unknown("a")
b = unknown("b")

@theorem
def least_is_at_most_each_member():
    m = least(a, b)
    return show(m <= a) and show(m <= b)
```

Output:

```text
/tmp/probe8.chem.py: ok (1 theorems)
EXIT:0
```

So the feature works as specified. It is the wrong shape for a quantifier over all finite sets.

## The exact remaining feature gap

The gap is expressiveness, not mathematics.

1. **The finite-set quantifier (blocking).** The statement says "for every `n` and every `n`-tuple
   of distinct squarefree integers". Chemlean has no set type, no indexed family `s(i)`, no
   `forall i < n`, and no induction on `n` over a symbolic family. `least`/`greatest` take one
   written-out list whose length is a Python integer. Writing the claim separately for
   `n = 1, 2, ..., K` is still finitely many lengths, not the universal statement, and would be
   substituting examples. That is refused here.
2. **Vocabulary to state it even at a fixed length (blocking).** Needed and absent: a squarefree
   predicate on whole numbers; rational or whole coefficient unknowns that the prover can reason
   about (real coefficients make the claim false, for example `sqrt(3)*sqrt(2) - sqrt(2)*sqrt(3) = 0`);
   a `not in Q` / irrationality claim; and exact concrete non-square roots.
3. **Induction over the members (blocking).** The hand proof is an induction on `n` that adds
   `r_n` to a field. ADR 40 names the missing rule: an induction on `n` over a symbolic family,
   adding one member to a least, resting on ADR 28 and ADR 29. None of it is implemented.

## What a follow-up chemlean PR would need

- A new atom for indexed numbers `c(i)`, one unknown per index.
- A bound and `forall i < n` over such a family, or a set type, with a checker rule.
- An induction rule on `n` over the symbolic family, with its soundness argument and ADR.
- A whole or rational sort for coefficients, plus a squarefree predicate, or a reduction that
  avoids both.
- Prover support for the ADR 39 `whole` and `floor` steps, if whole arithmetic is to be used.

Until then the original sorry is the honest state.

## Commands and exact outputs after this retry

```text
$ uv run chemlean three_bodies/leaves/a1-sqrt-independence.chem.py
three_bodies/leaves/a1-sqrt-independence.chem.py: not finished (12 assertions, 2 theorems; resting 1 on sorry)
EXIT:0

$ uv run chemlean --sorries three_bodies/leaves/a1-sqrt-independence.chem.py
three_bodies/leaves/a1-sqrt-independence.chem.py: not finished (12 assertions, 2 theorems; resting 1 on sorry)
  three_bodies/leaves/a1-sqrt-independence.chem.py:95: theorem 'sqrt_independence'
    to show: sqrt_independence: hand proof N(n) in a1-sqrt-independence.md, for every n and every finite set of squarefree integers
EXIT:0

$ uv run chemlean --proofs /tmp/a1-sqrt-independence-feature-proofs.json three_bodies/leaves/a1-sqrt-independence.chem.py
three_bodies/leaves/a1-sqrt-independence.chem.py: not finished (12 assertions, 2 theorems; resting 1 on sorry)
/tmp/a1-sqrt-independence-feature-proofs.json: ok (0 theorems about every case, checked again)
EXIT:0
```

The proofs file is `{"format": 1, "theorems": [], "statements": []}`. No theorem about every case was
proved, so there is nothing for `certificates.py` to check again.

## Status

- `sqrt_independence`: open, still `sorry`.
- Classification: not strict, not candidate strict. A future success would be CANDIDATE STRICT only,
  pending the chemlean follow-up PR above.
