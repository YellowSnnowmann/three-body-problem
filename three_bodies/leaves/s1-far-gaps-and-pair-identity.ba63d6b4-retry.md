# s1 far gaps and pair identity: feature retry at chemlean ba63d6b4 (vectors)

- **Worktree:** `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, branch
  `h-polar-leaves`.
- **Editable chemlean:** `/home/ubuntu/work/chemlean`, main `ba63d6b4`
  (`Merge pull request #129 from tinyhumansai/gap-vectors`, full hash
  `ba63d6b472512d7cc275e7849c7aa8d76eb9db83`).
- **Verdict:** CANDIDATE STRICT for the stated vector reverse-triangle and pair-distance
  obligations. They are now written on `vector` objects and checked by chemlean, not joined
  from three components by reading. The leaf is **not** promoted to strict: the Kepler input,
  the mass-ratio bound and the reading of notes 87 and 89 remain source joins outside the
  program. No `sorry` existed in this leaf, so none was removed.
- **Scope kept:** every original hypothesis and conclusion is preserved. The scalar theorems
  keep their names and statements; the module-level unknowns of `cauchy_schwarz_lower` and
  `reverse_triangle` only moved out of the function body so `.where` can name them. No bound
  was widened, no case dropped, and no example is substituted for a claim. The `example=`
  line only names a case for the prover's case search.

## What the vectors feature provides

Read before use: ADR 42 (`0042-vectors-as-scalar-formulas.md`), `docs/specs/vectors.md`,
`docs/specs/language.md`, `docs/specs/every-case.md`, ADR 36
(`0036-exp-and-log-of-an-unknown.md`, read for scope; no `exp` or `log` is used here).

- `vector`, `matrix`, `dot`, `cross`, `norm_squared`, and `sqrt(norm_squared(u))` are in
  `src/chemlean/vectors.py`. An operation is worked out entry by entry into an ordinary
  scalar formula, so `certificates.py` is unchanged and no checker is made laxer.
- A vector claim is proved as its scalar compilation. The tests prove Lagrange's identity,
  Cauchy-Schwarz (`dot(u,v)**2 <= norm_squared(u) * norm_squared(v)`) and the triangle
  inequality for sizes 2 to 4, and certify them for the other checker.
- ADR 42 lists as a join by reading that the operators compile correctly (`cross` hand,
  `det` terms). That is a property of chemlean, tested there, not a join of this leaf.
- `theorem.where([(x, formula)])` puts a formula in for an unknown of a proved theorem and
  makes `show` prove what the theorem was given (`docs/specs/every-case.md`). This is how the
  two substitutions that the old file read are now checked.

## The original statement, unchanged

Part (a) of the leaf is kept in full. The scalar theorems and their hypotheses are exactly as
before: the two Jacobi gaps, `coefficients_below_one`, `lagrange_identity`,
`scaled_sum_square`, `cauchy_schwarz_lower` (both cases, `R r > 0` and `R r = 0`),
`gap_square_expansion`, `reverse_triangle`, `far_gap_bound`, `far_gap_bound_sharp`. Part (b)
is untouched.

What was added is a vector form of the same claims:

- `jacobi_gap_to_body_one_vector`, `jacobi_gap_to_body_two_vector`: `x3 - x1` and `x3 - x2`
  as vectors, with `q = x2 - x1` and `Y = x3 - (m1 x1 + m2 x2)/M` built from position vectors.
- `lagrange_identity_vector`: `|Y x q|^2 = |Y|^2 |q|^2 - (Y.q)^2`.
- `scaled_sum_square_vector`: `|q R + Y r|^2 = 2 R r (R r + Y.q)` for `R^2 = |Y|^2`,
  `r^2 = |q|^2`.
- `cauchy_schwarz_lower_vector`: `Y.q >= -R r`, applying `cauchy_schwarz_lower.where` with
  `|Y x q|^2` and `|q R + Y r|^2` put in for the scalar `lag` and `w`.
- `gap_square_expansion_vector`: `|Y + c q|^2 = |Y|^2 + 2 c Y.q + c^2 |q|^2`.
- `reverse_triangle_vector`: `|Y + c q| >= R - c r` for `c >= 0`, applying the vector Cauchy
  step, the gap expansion and `reverse_triangle.where`.

## What was mechanized, and what was not

Mechanized (checked on `vector` values, no reading join):

- The pair-distance gap formulae express each body's offset from the pair centre with the pair
  vector `q`, on vectors.
- Lagrange's identity, the scaled square, the Cauchy lower bound and the gap expansion hold on
  the vectors `Y` and `q`.
- The reverse triangle inequality `|Y + c q| >= R - c r` holds on the vector `Y + c q`.
- The two substitutions the old file read (`lag = |Y x q|^2`, `w = |q R + Y r|^2`, and the
  reverse-triangle instantiation at `g = |Y + c q|`, `dot = Y.q`) are now made by `.where`
  and checked.

Still read (source joins, named in the `.chem.py` header and the leaf `.md`):

- Kepler facts for the osculating ellipse: `|s|^2 = kappa a (1-e^2)`, `0 <= e < 1`, and
  `min r = p = a(1-e)`. Textbook, not looked up.
- `max(m1,m2)/M` bounds `m1/M` and `m2/M`.
- The reading of how notes 87 and 89 use J.
- The instantiation that applies a vector gap identity plus `far_gap_bound` to one body's
  distance. The scalar bound and the vector triangle are each checked; joining them to a
  physical body distance is the parent's instantiation (J-instantiation), not a vector fact.

Non-polynomial analytic blocker: none in this leaf. The only root is `sqrt(norm_squared(...))`,
which chemlean handles by the scalar square it already knows. There is no `exp`, `log`, or
non-polynomial function in any claim, and no `sorry`.

## Commands and exact outputs after the change

From `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, editable chemlean
`ba63d6b472512d7cc275e7849c7aa8d76eb9db83`:

```text
$ uv run chemlean three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py
three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py: ok (26 theorems; resting 20 on assumptions)
EXIT:0

$ uv run chemlean --sorries three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py
three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py: ok (26 theorems; resting 20 on assumptions)
EXIT:0

$ uv run chemlean --proofs /tmp/s1-far-gaps-and-pair-identity-ba63-proofs.json three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py
three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py: ok (26 theorems; resting 20 on assumptions)
/tmp/s1-far-gaps-and-pair-identity-ba63-proofs.json: ok (24 theorems about every case, checked again)
EXIT:0

$ uv run ruff check three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py
Found 7 errors.
```

The ruff errors are the 7 SIM117/SIM300 findings the file already had: nested `with given`
blocks and Yoda-style equalities. The count is the same before and after this change. No
lint finding was introduced. The task's three chemlean commands all exit 0.

Before the change the same file, at the same chemlean, gave:

```text
$ uv run chemlean three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py
three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py: ok (19 theorems; resting 15 on assumptions)
```

So the vector retry added 7 theorems and moved 5 more onto assumptions, and it added 7
universal certificates to the `--proofs` export (17 -> 24 theorems about every case).

## Status

- No `sorry` existed, so none was proved and none was removed.
- The stated vector reverse-triangle and pair-distance obligations are now machine-checked
  on `vector` objects at chemlean `ba63d6b4`. This is **CANDIDATE STRICT**, pending the
  chemlean follow-up PR; it is not promoted to strict.
- The leaf as a whole stays **proved-conditional (non-strict)** because the Kepler input,
  the mass-ratio bound and the notes 87/89 reading are source joins that no program checks.
- Only the target `.chem.py`, its `.md`, and this retry file were modified. No parent,
  strict count, chemlean file, or config was changed.

Sources read for this retry: chemlean ADR 42, ADR 36, `docs/specs/vectors.md`,
`docs/specs/language.md`, `docs/specs/every-case.md`; this leaf's `.chem.py` and `.md`; the
notes 87 and 89 usage already recorded in the leaf. No outside source was consulted.
