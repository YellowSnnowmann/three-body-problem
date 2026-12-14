# s2-compact-spin-bootstrap: ba63d6b4 feature retry

Date: 2026-12-14. Target: `three_bodies/leaves/s2-compact-spin-bootstrap.chem.py` and
`s2-compact-spin-bootstrap.md`. Editable chemlean checkout: `../chemlean` at
`ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (`ba63d6b4`, "Merge pull request #129 from
tinyhumansai/gap-vectors"). Features under test: `vectors`, `encloses`, `hits`. Scope: the two
open obligations of this leaf, the spin-rate / Jacobi equation step (J1) and the continuation /
bootstrap step (J3), each kept whole over the whole time `I = [t0, t0 + Theta]` that the leaf
claims. Run inside `worktrees/h-polar-leaves`.

## Result

**Blocked. No sorry was removed. No CANDIDATE STRICT result.** At `ba63d6b4` the two `sorry`
theorems cannot be stated and proved without weakening, widening, dropping a case, or
substituting an example. The `.chem.py` is unchanged: 5 assertions, 13 theorems, the same 3
resting on `sorry`, the same 9 on assumptions. The `.md` is unchanged. Only this retry file was
written. The child stays proved-conditional and non-strict.

The features do real work here, and each is shown below with a probe and its exact hard limit.
None reaches either sorry:

| Sorry | What it needs | Nearest feature | Why the feature cannot remove it |
|---|---|---|---|
| `the_spin_rate_is_the_tide_in_the_plane` (J1) | the Newtonian pair acceleration, the cancellation of the central pull in `q x q''`, the reverse triangle `\|d\|z\|/dt\| <= \|z'\|`, and the cross and Cauchy-Schwarz norm bounds, through `g(x) = x/\|x\|^3` | `vectors` with `change` | the kinematic half is now checked generically, but the leaf's sorry bundles the choice of the equations of motion and the notation `g`, which are read joins; substituting the `1/\|x\|^3` force into the checked identities is refused by the prover's search |
| `the_set_of_good_times_is_open_and_closed` (J3) | that `A_t = {t : all gaps >= d on [t0,t] and the solution exists}` is nonempty, closed and open in `I`, so `A_t = I`, and that the solution extends while the gaps stay `>= d` | `encloses` | `encloses` takes polynomial rates only and one exact numeric start and time; the three-body force has a division and a root and is refused, and no rule states a clopen-subset continuation for an arbitrary motion |
| (the same) | a first hit at a deadline | `hits` | `hits` shows one zero of a level that rises at a fixed positive rate; it says nothing of existence or extension of the motion and nothing of a set of times, so it is apart from J3 |

## Chemlean commit and exact outputs

Editable checkout `../chemlean` (the dependency in `pyproject.toml`):

```
$ git -C /home/ubuntu/work/chemlean rev-parse HEAD
ba63d6b472512d7cc275e7849c7aa8d76eb9db83
$ git -C /home/ubuntu/work/chemlean log --oneline -1
ba63d6b4 Merge pull request #129 from tinyhumansai/gap-vectors
```

Its only working-tree entry is the untracked `.claude/worktrees/`, not code. Commands run from
`/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, exact output:

```
$ uv run chemlean three_bodies/leaves/s2-compact-spin-bootstrap.chem.py
E_cap = 19  sigma^2 = 29/100  K'', K', K = 800 16000 640000
certified time at s0 = 1: Theta <= (1 - sigma) / K'' with sigma^2 = 29/100
three_bodies/leaves/s2-compact-spin-bootstrap.chem.py: not finished (5 assertions, 13 theorems; resting 3 on sorry, 9 on assumptions)
exit=0

$ uv run chemlean --sorries three_bodies/leaves/s2-compact-spin-bootstrap.chem.py
E_cap = 19  sigma^2 = 29/100  K'', K', K = 800 16000 640000
certified time at s0 = 1: Theta <= (1 - sigma) / K'' with sigma^2 = 29/100
three_bodies/leaves/s2-compact-spin-bootstrap.chem.py: not finished (5 assertions, 13 theorems; resting 3 on sorry, 9 on assumptions)
  three_bodies/leaves/s2-compact-spin-bootstrap.chem.py:192: theorem 'the_set_of_good_times_is_open_and_closed'
    to show: J3: continuity argument (open and closed in I) and extension of the solution while the gaps are bounded below; read, not checked
    waiting for it: theorem 'the_whole_chain_for_all_three_pairs'
  three_bodies/leaves/s2-compact-spin-bootstrap.chem.py:201: theorem 'the_spin_rate_is_the_tide_in_the_plane'
    to show: J1: the equations of motion for the relative vector; the vector step to Lemma T
    waiting for it: theorem 'the_whole_chain_for_all_three_pairs'
exit=0

$ uv run chemlean --proofs /tmp/s2-compact-spin-bootstrap-ba63-proofs.json three_bodies/leaves/s2-compact-spin-bootstrap.chem.py
E_cap = 19  sigma^2 = 29/100  K'', K', K = 800 16000 640000
certified time at s0 = 1: Theta <= (1 - sigma) / K'' with sigma^2 = 29/100
three_bodies/leaves/s2-compact-spin-bootstrap.chem.py: not finished (5 assertions, 13 theorems; resting 3 on sorry, 9 on assumptions)
/tmp/s2-compact-spin-bootstrap-ba63-proofs.json: ok (10 theorems about every case, checked again)
exit=0
```

Exit 0 does not mean finished. The `--sorries` listing is the same two named gaps, plus the chain
`the_whole_chain_for_all_three_pairs` that waits on them (which is the third "resting on sorry").
The `--proofs` file re-checks the 10 theorems other than the gaps; it contains no `encloses`,
`hits`, or vector step beyond the scalar claims already in the file. Nothing was added.

## The two sorries, exactly

**J1**, `the_spin_rate_is_the_tide_in_the_plane` at line 201, says in words: `d s_ij / dt` has
size at most `n G m3 r |g(a) - g(b)|`, with `a, b` the other two gaps and `g(x) = x / |x|^3`.
Its docstring names the equations of motion for the relative vector and the vector step to
Lemma T. It is one `sorry`, with no unknowns and no hypotheses of its own; the whole Newtonian
setting lives in the `.md` and in the English of the docstring.

**J3**, `the_set_of_good_times_is_open_and_closed` at line 192, says in words: the set
`A_t = {t in I : all three gaps >= d on [t0, t]}` is closed, holds `t0`, and is open in `I` at
each `t < t0 + Theta`, by the chain theorem and continuity of the gaps; so `A_t = I`; and the
solution extends to `t` while the gaps stay `>= d`. It is one `sorry`, about an arbitrary motion
and an uncountable set of times.

## What the features can do, and their exact limits

Read at `ba63d6b4`: `docs/specs/vectors.md`, `docs/specs/flows.md`,
`docs/specs/first-hits.md`, `docs/specs/exp-log.md`, `docs/specs/language.md`, and ADRs 36, 41,
42, 43. Probes are in `/tmp/s2probe/`. All names in them are plain identifiers.

### `vectors` (ADR 42, `vectors.md`)

A vector is a fixed list, every operation is scalar entry by entry, and a vector claim is
checked as a scalar claim. `change` is the chain rule over named unknowns, and a rate may carry
a division or a root of a positively marked unknown. With `change` and `vectors` together, four
pieces that the extraction ledger `m1-extract-s2-compact-spin-bootstrap.md` had marked as
external analysis (its D1) are now mechanically checked:

```
$ uv run chemlean /tmp/s2probe/s2spin_vectors_jacobi.chem.py
/tmp/s2probe/s2spin_vectors_jacobi.chem.py: ok (1 theorems)
```

This is the kinematic Jacobi identity: `d/dt (q x v) = q x a` componentwise, when `q' = v` and
`v' = a`.

```
$ uv run chemlean /tmp/s2probe/s2spin_central_cancel.chem.py
/tmp/s2probe/s2spin_central_cancel.chem.py: ok (1 theorems)
```

This is the cancellation: if the acceleration is `lam q + t` (a pull parallel to `q` plus a
tide `t`), then `d/dt (q x v) = q x t`, componentwise.

```
$ uv run chemlean /tmp/s2probe/s2spin_cauchy_sqrt.chem.py
/tmp/s2probe/s2spin_cauchy_sqrt.chem.py: ok (1 theorems)
```

This is Cauchy-Schwarz in root form: `dot(u, v) <= sqrt(norm_squared(u)) sqrt(norm_squared(v))`.

```
$ uv run chemlean /tmp/s2probe/s2spin_cross_norm.chem.py
/tmp/s2probe/s2spin_cross_norm.chem.py: ok (1 theorems)
```

This is `sqrt(norm_squared(cross(q, t))) <= sqrt(norm_squared(q)) sqrt(norm_squared(t))`.

```
$ uv run chemlean /tmp/s2probe/s2spin_reverse_triangle.chem.py
/tmp/s2probe/s2spin_reverse_triangle.chem.py: ok (1 theorems; resting 1 on assumptions)
```

This is the reverse triangle in time: with `S = |v|` held as a nonneg unknown pinned by
`S^2 = norm_squared(v)`, both `dS/dt <= sqrt(norm_squared(v'))` and `-dS/dt <=
sqrt(norm_squared(v'))`. So the length grows no faster than the speed.

A root rate on a positively marked unknown is also accepted:

```
$ uv run chemlean /tmp/s2probe/s2spin_root_rate.chem.py
/tmp/s2probe/s2spin_root_rate.chem.py: ok (1 theorems)
```

This is `change(sqrt(x), [(x, v)]) == v / (2 sqrt(x))` for `x` marked `above=0`.

**The limit.** Substituting the Newtonian force into these checked identities is refused. The
force needs `q / |q|^3`, a division by a cube of a root of a compound `norm_squared`. With three
bodies, gap lengths `a, b, r` pinned by `a^2 = |x_c - x_i|^2` and so on, the exact central
cancellation identity is refused by the prover's search:

```
$ uv run chemlean /tmp/s2probe/s2spin_full_rate_identity.chem.py
/tmp/s2probe/s2spin_full_rate_identity.chem.py:29: error: no case was found in which '2 x1 c1 - x1^2 + ... + a^2 == 0' and '... + b^2 == 0' and '... + r^2 == 0'. If there is one, name it with example=[x == 2, ...], with a number for each unknown
exit=1
```

The full absolute bound `|d(n|q x v|)/dt| <= n G m_c r |g(u) - g(w)|` is refused the same way:

```
$ uv run chemlean /tmp/s2probe/s2spin_full_rate_bound.chem.py
/tmp/s2probe/s2spin_full_rate_bound.chem.py:40: error: no case was found in which '... + a^2 == 0' and '... + b^2 == 0' and '... + r^2 == 0' and '... + S^2 == 0'. If there is one, name it with example=[x == 2, ...], with a number for each unknown
exit=1
```

The generic identities pass; the substitution of the rational, root-bearing force does not. That
substitution is the equations-of-motion join (D7 in the extraction), a model choice and not a
polynomial fact. So the vector feature proves the calculus the leaf needs, but not the sorry,
which also asserts the motion and the notation.

### `encloses` (ADR 43, `flows.md`)

`encloses(rates, start, time, ...)` proves that for one exact numeric start and one exact
numeric time, a unique motion exists, stays in checked Picard boxes, and meets `always` at every
moment and `goal` at the end. Its rates must be polynomials. The three-body force is not:

```
$ uv run chemlean /tmp/s2probe/s2spin_encloses_nonpoly.chem.py
/tmp/s2probe/s2spin_encloses_nonpoly.chem.py:9: error: a rate is a polynomial here, with no division or root
exit=1
```

So `encloses` cannot even model a Newtonian orbit, let alone J3. Even a polynomial law would not
reach J3. J3 quantifies over every motion that meets H1-H3 and over the whole interval `I`,
and it is about a set of times being clopen. `encloses` is about one start and one fixed time,
and `flows.md` and ADR 43 say `joined` does not take it, a box of starts is future work, and
time as an unknown is future work. There is no set-of-times term and no continuation rule.

### `hits` (ADR 41, `first-hits.md`)

`hits(level, rates, rising_by=c, clock=t, deadline=T, ...)` proves that a level which starts
below zero and rises at a fixed positive rate hits exactly zero by the deadline (probe passes,
resting on assumptions):

```
$ uv run chemlean /tmp/s2probe/s2spin_hits.chem.py
/tmp/s2probe/s2spin_hits.chem.py: ok (1 theorems; resting 1 on assumptions)
```

This is apart from both sorries. J3 is not a first hit of a rising level: it is existence, clopen
and extension of a solution. `first-hits.md` says `hits` "says nothing about what happens after
the hit", does not find the hit, and does not know whether the motion goes on.

## Why the J1 sorry cannot be removed

The sorry is not a single scalar inequality. It stands for the whole chain:

1. the relative acceleration is the central pull plus `G m_c (g(x_c - x_i) - g(x_c - x_j))`;
2. the central pull is parallel to `q`, so `q x q'' = q x (tide)`;
3. `|d|q x v|/dt| <= |q x q''| <= r |tide|`;
4. `s = n |q x v|`, so `|ds/dt| <= n G m_c r |g(u) - g(w)|`.

Step 1 is the choice of the equations of motion, a read join. Step 2 is checked generically (the
central-cancel probe). Step 3 is checked in pieces (reverse triangle, cross norm, Cauchy-Schwarz).
Step 4 is notation and the definition of `s`. Only steps 2-3 are program facts. Proving the
sorry would have to assume step 1 and to identify `g` and `s`, which is exactly the read join the
sorry names ("the equations of motion for the relative vector; the vector step to Lemma T").
Taking step 1 as a `given` would add the conclusion's own model as a hypothesis, which is the
weakening the project rules forbid. Writing the force explicitly and proving it is refused by
the prover, as above. So the sorry stays.

## Why the J3 sorry cannot be removed

J3 needs four things no rule supplies:

- **an arbitrary motion.** It is not `x' = f(x)` for a named polynomial `f`; it is "the solution"
  of the three-body problem, with gaps bounded below. `encloses` takes one named polynomial law.
- **existence past every time of a closed and open argument.** `encloses` shows existence and
  uniqueness for one start on one fixed interval, by Picard and Banach. J3 shows `A_t = I` for an
  arbitrary motion from a clopen argument, then extends the solution. There is no set of times,
  no `A_t`, no open/closed predicate, and no extension criterion (no blow-up alternative) in the
  language.
- **the non-polynomial force.** The extension uses "gaps `>= d` bound `U` above, hence the speeds
  by the energy". That is the analytic continuation criterion for a `1/r` potential; `encloses`
  refuses even a single division.
- **a uniform conclusion.** The `.md` step 5 needs the same continuation for all three pairs at
  once. `encloses` says nothing of all three at once, and `joined` does not take it.

So the sorry stays. This is a non-polynomial analytic blocker and a read source join, recorded
below.

## The whole-time case is not dropped

The leaf claims only the finite `I = [t0, t0 + Theta]`, with the longest certified time
`Theta* = min_ij (s_ij(t0) - sigma_ij) / K_ij`. It never claims the infinite compact tail; that
is the separate node piece `CORE-c5-s2tail.md` and `.md` section 7 item 3. This retry neither
drops nor claims it. Nothing here is a statement for all later times, and no infinite-time result
is asserted. The finite claim is kept exactly as it was.

## Attempts made, and why they do not count

- **Generic vector chain.** The four probes above check the calculus. They are not the sorry,
  because they do not include the equations of motion or the notation `g`. Adding them as
  theorems would change the theorem count (forbidden) and would look like narrowing the one
  sorry.
- **Explicit Newtonian force.** Written out, it is refused by the prover (`no case was found`,
  above). Taking it as an explicit antecedent would add the model to the hypotheses and so weaken
  the claim.
- **Numeric `encloses` instance.** A polynomial surrogate at one rational start would be an
  example, not J3. It is not the arbitrary-motion clopen claim, and adding it would change the
  count.
- **`hits` for the continuation.** `hits` is a first zero by a deadline, not existence or
  extension of a motion. Replacing J3 by it would drop every case.
- **Splitting a sorry.** Splitting J1 into a checked calculus part and a remaining `sorry` for
  the equations of motion, or J3 into pieces, would change the theorem count and would narrow the
  stated gap. The original single `sorry` stays.

## Remaining source joins and non-polynomial analytic blockers

Recorded explicitly, unweakened:

- **J1 source join.** The equations of motion for the relative vector: the central pull plus the
  third-body tide `G m_c (g(x_c - x_i) - g(x_c - x_j))`, with `g(x) = x/|x|^3`. Taken from the
  leaf's own `.md` and `notes/13-j-nohit.md` (read by the leaf, not by this retry). No program
  checks it.
- **J3 source join.** Continuity of the flow, local existence and uniqueness, and the analytic
  continuation criterion (blow-up in finite time needs a collision; gaps `>= d` bound `U` and so
  the speeds). Textbook facts; `encloses` covers only the Picard-Banach part for a polynomial law
  at one numeric start.
- **Non-polynomial analytic blocker.** The physical potential and the force carry `1/|x|` and
  `|x|` (an `inverse` atom and a `square` atom). `encloses` refuses any division or root in a
  rate. The prover's search also refuses the substituted rational, root-bearing force into the
  otherwise checked vector identities. `exp`/`log` do not help: the blocker is a rational
  function of a root, not an exponential.
- **No source is over-read here.** This retry read no paper. The leaf's float run (400,000 random
  triples) stays a guess and decides nothing.

## Status

**Blocked for `vectors` with `change`, for `encloses`, and for `hits`.** Both sorries are left
exactly as they were, so no sorry was removed, nothing is promoted, and nothing is CANDIDATE
STRICT even pending a chemlean follow-up PR. The target `.chem.py` and `.md` are unchanged;
theorem counts, sorries, assumptions, parents, other leaves, chemlean and config are unchanged.
Only this retry file was written. The child remains proved-conditional and non-strict.

Sources read: chemlean ADRs 36, 41, 42, 43; `docs/specs/vectors.md`, `flows.md`, `first-hits.md`,
`exp-log.md`, `language.md`; `src/chemlean/prover.py` (`change`, `_is_plain`); this leaf's
`.chem.py` and `.md`; and `m1-extract-s2-compact-spin-bootstrap.md` for the J1/D1-D7 ledger ids.
No paper was read. The probe programs live under `/tmp/s2probe/` and were not added to the leaf.
