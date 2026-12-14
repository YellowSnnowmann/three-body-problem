# h773 fifth-pole determinant independence: retry at chemlean ba63d6b4

- **Worktree:** `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, branch
  `h-polar-leaves`, base commit `78ba21b`.
- **Editable chemlean:** `/home/ubuntu/work/chemlean`, main `ba63d6b4` (merge of PR #129
  `gap-vectors` into the `gap-exp-log` main). Features read: `docs/specs/language.md`,
  `vectors.md`, `series.md`, `finite-sets.md`, `exp-log.md`, ADRs 36, 39, 40, 42, 44.
- **Verdict:** BLOCKED on the span step. The `sorry`
  `taylor_functionals_separate_span_from_F6` stays. The new features do **not** remove it. The
  real determinant part of Claim D is expressible with `det` and was proved over the whole real
  family, but that is a second program form of what T1 to T3 already check, not a closure of
  the `sorry`.
- **Candidacy:** not candidate strict. A success would be CANDIDATE STRICT only, pending the
  chemlean follow-up PR described below; nothing is promoted strict.
- **Scope kept:** every original hypothesis and conclusion is unchanged. No finite example is
  offered as a substitute. Only this leaf's chem file, its markdown, and this retry file changed.

## The original claim, unchanged

The leaf keeps its five joins and its five theorems. The one open step is:

> `F6` is not in the span `S`; so for `N` large the Taylor map to degree `N` is injective on
> `S + F6`, a nonzero `(r+1)`-minor exists, and it stays nonzero modulo all but finitely many
> primes; chemlean has no rational-function or reduction-mod-`p` step.

The determinant claims (T1 to T3) and the quadratic claim (T4) are unchanged. The `sorry` is
still at `taylor_functionals_separate_span_from_F6`; only its line number moved, from 88 to 98,
because a retry comment now sits above it.

## Attempts, with exact outputs

All probes ran from the worktree with `uv run chemlean /tmp/h773probes/<probe>.chem.py`, so they
used the editable chemlean at `ba63d6b4`.

### Probe 1: the real 4 by 4 determinant, over the whole family

The four real forms L1 to L4 are the rows of a matrix `M` in the coefficients of (a1, a2, c1, c2).

```python
x, y = unknown("x"), unknown("y")
M = matrix(
    [x, -y, x, y],
    [y, x, -y, x],
    [x, y, x, -y],
    [-y, x, y, x],
)


@theorem
def the_real_four_by_four_determinant_is_sixteen_x_squared_y_squared():
    return show(det(M) == 16 * x**2 * y**2)


@theorem
def the_real_four_by_four_determinant_is_positive_when_x_and_y_are():
    with given(x**2 > 0, y**2 > 0):
        return show(det(M) > 0)
```

Output:

```text
/tmp/h773probes/probe-det.chem.py: ok (2 theorems; resting 1 on assumptions)
EXIT:0
```

With `x = n^2 - l^2` and `y = 2nl`, `16 x^2 y^2 = 64 n^2 l^2 (n^2 - l^2)^2`, the squared modulus
of the complex determinant `4ixy = 8i*nl*(n^2-l^2)`. This is Claim D over all real x, y, not a
finite example: it is the determinant independence in matrix form. It does not touch the span
step, and it does not remove any `sorry`.

### Probe 2: the at-least-one-nonzero residue through `norm_squared`

```python
@theorem
def not_both_fifth_order_residues_vanish():
    with given(x**2 > 0, y**2 > 0, a1**2 + a2**2 + c1**2 + c2**2 > 0):
        return show(norm_squared(vector(L1, L2, L3, L4)) > 0)
```

Output:

```text
/tmp/h773probes/probe-nonzero-residue.chem.py:13: error: cannot show '4 x^2 a1 c1 + ...' for every case. It may still be true: split it into smaller steps, or name what helps with show(claim, using=[...])
EXIT:1
```

The decomposition identity `norm_squared(vector(L1,L2,L3,L4)) ==
2*x^2*((a1+c1)^2+(a2+c2)^2) + 2*y^2*((a1-c1)^2+(a2-c2)^2)` **was** proved in the companion probe
`/tmp/h773probes/probe-nonzero-residue2.chem.py` (the error there is only the second theorem), but
the prover would not turn "not all of a1, a2, c1, c2 are zero" into a strict inequality. This is
the same "at least one nonzero" fact that T3 already gives in vanishing form; it was not needed
and was not added.

### Probe 3: a vector or matrix of symbolic size

```python
n = integer("n")
u = vector(*[unknown("c" + str(i)) for i in range(n)])
```

Output:

```text
/tmp/h773probes/probe-vector-symbolic.chem.py:4: error: TypeError: 'Unknown' object cannot be interpreted as an integer
EXIT:1
```

The size of a vector or matrix is a Python integer fixed when the file is read. The span basis has
symbolic length `r`.

### Probe 4: the determinant size cap and complex entries

```python
a = [unknown("a" + str(i)) for i in range(49)]
M = matrix(*[a[j * 7:(j + 1) * 7] for j in range(7)])
D = det(M)
```

Output:

```text
/tmp/h773probes/probe-det7.chem.py:5: error: det is only for matrices up to 6 by 6
EXIT:1
```

```python
M = matrix([turn(1 / 4), 0], [0, 1])
```

Output:

```text
/tmp/h773probes/probe-complex-entry.chem.py:3: error: cannot use Algebraic(4, (0, 1), 1) as an entry: it is not a real exact number, quantity, or formula
EXIT:1
```

So the complex two-pole matrix cannot be stated directly, and even `r + 1 = 6` is the largest
minor `det` can write.

### Probe 5: integers in a family, and in the prover

```python
n = integer("n")
cs = [unknown("c" + str(i)) for i in range(n)]
```

Output:

```text
/tmp/h773probes/probe-int-family.chem.py:4: error: TypeError: 'Unknown' object cannot be interpreted as an integer
EXIT:1
```

```python
n = integer("n")


@theorem
def a_positive_whole_number_is_at_least_one():
    with given(n > 0):
        return show(n >= 1)
```

Output:

```text
/tmp/h773probes/probe-integer-prover.chem.py:9: error: cannot show '- 1 + n >= 0' for every case. It may still be true: split it into smaller steps, or name what helps with show(claim, using=[...])
EXIT:1
```

`integer` marks one unknown as whole; the ADR 39 `whole` and `floor` steps are checker-only, so a
`@theorem` body does not get whole-number arithmetic. This is the same limit the a1 retry found.

### Probe 6: explicit finite sets

```python
n = integer("n")
m = least([unknown("c" + str(i)) for i in range(n)])
```

Output:

```text
/tmp/h773probes/probe-finite-family.chem.py:4: error: TypeError: 'Unknown' object cannot be interpreted as an integer
EXIT:1
```

A written-out list works (`least(a, b)`, `ok (1 theorems)`), but its length is fixed in the
program. `finite-sets.md` refuses a family of symbolic length, a set type, `forall i < n`, and an
induction over members.

### Probe 7: the series word

```python
@theorem
def the_tail_is_bounded():
    with given(s >= 0, q >= 0, q * s < 1, -s <= x, x <= s, m >= 0):
        return power_series_tail(x, s, q, m, a, example=[x == 0, s == 0, q == 0, m == 0, a == 0])
```

Output:

```text
/tmp/h773probes/probe-series-bound.chem.py: ok (1 theorems; resting 1 on assumptions)
EXIT:0
```

The word works as specified, but it gives a bound `|D| <= C (q s)^n / (1 - q s)` for a tail, not
an exact Taylor coefficient, and `series.md` says its result "is a claim about steps" that
`show` and `joined` cannot use. It supplies no entry of the Taylor matrix.

## The remaining joins and the non-polynomial blocker

The five source joins of the markdown are untouched and unproved: the form of `F6` (note 187
section 4, resting on note 129, not read), the span `V` and its pole order at most 4 at `+-i`,
the scalars in `K` containing `i`, the two quadratics from note 187 section 2, and the primes.
The honest blockers for the `sorry` are:

1. **Rational functions and pole orders.** Claim E and section 4 compare the Laurent order at
   `i` and `-i` of `g + c*F6`. chemlean has no rational-function type and no pole-order word.
2. **A symbolic-dimensional function space.** `V` has dimension `r`, with `r` a Python-unknown
   number, and the possible `A_a` carries a symbolic exponent within a finite but unfixed range.
   There is no indexed family, no `forall i < r`, and `det` is capped at 6 by 6.
3. **Taylor coefficients.** Section 5 needs the exact coefficient map `tau_N` on rational
   functions, the injectivity `P_w = 0`, the minor `Delta`, and the functional `L`. `series` is
   bounds only; there is no exact coefficient extraction and no matrix of symbolic shape.
4. **Reduction modulo primes.** Section 6 needs the ring of `S`-integers, units,
   `Delta` surviving all but finitely many primes, and Cramer's rule. No modular arithmetic or
   prime-reduction vocabulary exists in chemlean.

## What a follow-up chemlean PR would need

- A rational-function or local-ring type with a pole-order (valuation) claim, and a rule that
  `f` with order at most 4 plus `c*F6` with order 5 has order 5 where the residue is nonzero.
- Indexed families of symbolic length, with `forall i < r`, and an induction over the members,
  resting on ADRs 28 and 29. ADR 40 names this as not done.
- Exact Taylor-coefficient extraction at a point, with matrices of symbolic shape, or a
  finite-dimensional linear-algebra rule for "rank `r+1` gives a nonzero `(r+1)`-minor".
- Reduction of polynomial identities modulo primes of a ring of `S`-integers, with Cramer's rule.

Until then the original `sorry` is the honest state.

## Commands and exact outputs after this retry

```text
$ uv run chemlean three_bodies/leaves/h773-fifth-pole-determinant-independence.chem.py
three_bodies/leaves/h773-fifth-pole-determinant-independence.chem.py: not finished (5 theorems; resting 1 on sorry, 2 on assumptions)
EXIT:0

$ uv run chemlean --sorries three_bodies/leaves/h773-fifth-pole-determinant-independence.chem.py
three_bodies/leaves/h773-fifth-pole-determinant-independence.chem.py: not finished (5 theorems; resting 1 on sorry, 2 on assumptions)
  three_bodies/leaves/h773-fifth-pole-determinant-independence.chem.py:98: theorem 'taylor_functionals_separate_span_from_F6'
    to show: F6 is not in the span S; so for N large the Taylor map to degree N is injective on S + F6, a nonzero (r+1)-minor exists, and it stays nonzero modulo all but finitely many primes; chemlean has no rational-function or reduction-mod-p step
EXIT:0

$ uv run chemlean --proofs /tmp/h773-fifth-pole-determinant-independence-ba63-proofs.json three_bodies/leaves/h773-fifth-pole-determinant-independence.chem.py
three_bodies/leaves/h773-fifth-pole-determinant-independence.chem.py: not finished (5 theorems; resting 1 on sorry, 2 on assumptions)
/tmp/h773-fifth-pole-determinant-independence-ba63-proofs.json: ok (4 theorems about every case, checked again)
EXIT:0
```

The proofs file holds the four theorem entries
`determinant_is_eight_i_nl_times_n2_minus_l2`, `the_two_pole_coefficients_split_into_sum_and_difference`,
`both_fifth_order_poles_vanish_only_if_A_and_C_vanish`, and
`quadratic_zero_is_at_i_only_if_discriminant_vanishes`, and their `show` steps. The `sorry`
theorem is not among them.

## Status

- `taylor_functionals_separate_span_from_F6`: open, still `sorry`.
- The determinant independence over the real family is now also expressible as
  `det(M) == 16*x^2*y^2 > 0` (probe 1), but that is not a new obligation and no `sorry` was
  removed.
- Classification: not strict, not candidate strict. This retry proves nothing that closes the
  leaf, so it is not promoted.
