# s1-tidal-force-and-potential-bounds-general: retry at chemlean ba63d6b4

- **Worktree:** `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, branch
  `h-polar-leaves`, base commit `78ba21b` (the auto-commit hook later advanced the branch HEAD).
- **Editable chemlean:** `/home/ubuntu/work/chemlean`, main `ba63d6b4` (merge of PR #129
  `gap-vectors`, on the `gap-exp-log` main). Features read: `docs/specs/language.md`,
  `vectors.md`, `exp-log.md`, `docs/adr/0036-exp-and-log-of-an-unknown.md`, and
  `docs/adr/0042-vectors-as-scalar-formulas.md`; the vector tests in
  `tests/test_vectors.py` and `src/chemlean/vectors.py` were read for what a vector claim is.
- **Feature:** vectors. **Scope:** only the vector identities and norm bounds that vectors newly
  express in this leaf. The earlier non-polynomial Taylor blocker is untouched.
- **Verdict:** no `sorry` removed. The vectors of `ba63d6b4` now machine-check the two
  derivative-norm identities of section 2, which were hand algebra (join J2). The analytic Taylor
  step is still one named `sorry`. The child is **not** closed.
- **Candidacy:** not candidate strict. No `sorry` was proved, so there is nothing to promote even
  pending a chemlean follow-up PR.
- **Scope kept:** every original hypothesis and every original conclusion is unchanged. The
  theorem count is still 7. No finite example is offered as a substitute. Only the target `.chem.py`,
  its `.md`, and this retry file were edited.

## What changed, and what it proves

The two derivative-norm theorems now write the vectors and check the squared-norm identity before
the scalar bound. The scalar conclusion is the same `show(...)` as before.

```python
@theorem
def second_derivative_norm_squared_is_at_most_36():
    with given(_c * _c <= 1, _c * _c >= 0):
        z = vector(1, 0, 0)
        h = vector(_c, sqrt(1 - _c * _c), 0)
        d2 = h * (-6 * _c) + z * (15 * _c * _c - 3)
        show(norm_squared(d2) == 45 * _c**4 - 18 * _c**2 + 9)
        return show(45 * _c**4 - 18 * _c**2 + 9 <= 36)
```

and, with `c2 = (15c^2-3)/2` and `c3 = (15c-35c^3)/2`,

```python
        d3 = z * c3 + h * c2
        show(norm_squared(d3) == c3**2 + 2 * _c * c3 * c2 + c2**2)
        return show(c3**2 + 2 * _c * c3 * c2 + c2**2 <= 16)
```

These are the identities `|D^2F[h,h]|^2 = 45c^4-18c^2+9` and
`|D^3F[h,h,h]/6|^2 = C3^2+2cC3C2+C2^2` of the markdown, sections 2 and 3. Before this retry the
program only checked the resulting one-variable polynomials; that they are the squared norms was
read from hand algebra (and a sympy check outside the repo). Now the vector formulas are written
in the program and `norm_squared` of each is found by the prover and checked again by the second
checker. This is a real narrowing of join J2, not a second form of an existing scalar check.

The vector product had to be written vector-first: `h * (-6 * _c)` and `z * (15 * _c * _c - 3)`.
`Unknown * Vector` raises `cannot multiply an unknown by vector(...)`, because `Unknown.__mul__`
runs first; `Vector.__mul__` accepts the formula.

## What stays read

- **J1.** That `d2 = -6c h + (15c^2-3) z` is `D^2F[h,h]` and `d3 = C3 z + C2 h` is
  `D^3F[h,h,h]/6` for `F(z) = z/|z|^3` is still a hand computation: the differentiation and the
  Gegenbauer expansion are not machine-checked.
- **J2b.** The check uses the representative unit pair `z = e1`, `h = (c, sqrt(1-c^2), 0)`, whose
  dot is `c`. Every unit pair `z, h` with `z.h = c` is a rotation of that pair, and the dot and the
  norm are rotation invariant. That invariance is a read join. So the identity is checked for the
  whole range of `c` but through one representative, not symbolically over all unit pairs.
- The mass fractions (J3), the Taylor integral remainders, the segment geometry
  `|Y + s q| >= (1-theta) R`, the potential `Phi`, and the gradient estimate for `Psi*` are still
  the hand proof of the markdown.

## The remaining non-polynomial blocker

The one `sorry`, `taylor_remainder_and_segment_steps`, stands for Taylor with integral remainder
for the vector-valued `F(z) = z/|z|^3` on the segment, the segment norm bound, the potential, and
the gradient estimate. `F` is rational and vector-valued, not a polynomial in one unknown:
`taylor_bound` and `mean_value` refuse it, and chemlean has no vector-valued Taylor remainder rule,
no vector integral, and no `|int v| <= int |v|`. Vectors give the squared-norm algebra only. The
`sorry` is unchanged and still reported at line 103 (it was line 89; the new vector lines moved it).

## Probes and exact outputs

All probes ran with the editable chemlean at `ba63d6b4`, from the worktree, and live in `/tmp`, not
in the repo.

A first probe with fully symbolic unit vectors `z`, `h` and `given(norm_squared(z)==1,
norm_squared(h)==1, dot(z,h)==c)` could not find a case for the three equalities without an
`example=[...]`; with an example it then hit `cannot multiply an unknown by vector(...)`. After
reordering the products it ran past the two-minute foreground limit and was left running in the
background (exit code 0 on completion). The representative form below is fast and is what the leaf
uses. The general symbolic form was not adopted, so no claim rests on that slow run.

The four-probe file `/tmp/vecprobe/p6.chem.py` checked the first-, second-, and third-derivative
vector identities and a second-derivative bound that also carries the vector identity:

```text
/tmp/vecprobe/p6.chem.py: ok (4 theorems; resting 4 on assumptions)
exit=0
```

The target file after this retry, exact output:

```text
$ uv run chemlean three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py
three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py: not finished (7 theorems; resting 1 on sorry, 3 on assumptions)
exit=0

$ uv run chemlean --sorries three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py
three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py: not finished (7 theorems; resting 1 on sorry, 3 on assumptions)
  three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py:103: theorem 'taylor_remainder_and_segment_steps'
    to show: Taylor with integral remainder for F(z)=z/|z|^3 along the segment, with the norms 2, 6, 24
exit=0

$ uv run chemlean --proofs /tmp/s1-tidal-force-and-potential-bounds-general-ba63-proofs.json three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py
three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py: not finished (7 theorems; resting 1 on sorry, 3 on assumptions)
/tmp/s1-tidal-force-and-potential-bounds-general-ba63-proofs.json: ok (5 theorems about every case, checked again)
exit=0
```

The proofs file now lists three `shows` for each enhanced theorem: the vector identity, the
scalar bound, and the existence of `sqrt(1-c^2)` under the given. Five theorems carry `shows`; the
`sorry` theorem and `constants_at_theta_one_half` do not (its equalities are checked inline). The
summary is unchanged from before the retry: 7 theorems, 1 on sorry, 3 on assumptions.

Ruff was also run. It reports three `E501` lines, all pre-existing: the docstrings at lines 46 and
71, and the `sorry(...)` line at 103. `ruff format --check` would wrap that same `sorry` line. None
of these lines is new; this retry added no new lint or format problem.

## Status

- `taylor_remainder_and_segment_steps`: open, still `sorry`, line 103.
- The two derivative-norm identities of section 2 are now machine-checked with vectors, at the
  representative unit pair, with the identification of the formulas with the derivatives and the
  rotation invariance recorded as read joins.
- Classification: not strict, not candidate strict. No `sorry` was removed and no parent claim is
  closed. The analytic blocker needs a vector-valued Taylor remainder rule (and a vector integral)
  before this child can close.
