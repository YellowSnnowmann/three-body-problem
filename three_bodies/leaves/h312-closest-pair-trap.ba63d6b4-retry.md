# h312-closest-pair-trap: vector retry at chemlean ba63d6b4

**Target.** `three_bodies/leaves/h312-closest-pair-trap.chem.py` and
[its markdown](h312-closest-pair-trap.md).

**chemlean.** Editable checkout `ba63d6b4` ("Merge pull request #129 from
tinyhumansai/gap-vectors"), read together with ADR 42 and
`docs/specs/vectors.md`, ADR 36 and `docs/specs/exp-log.md`, ADR 41 and
`docs/specs/first-hits.md`, and `docs/specs/language.md`. While this retry
ran, the shared editable checkout fast-forwarded to `50ac9f02` ("Merge pull
request #132 from tinyhumansai/review-follow-ups"). That commit is a strict
descendant of `ba63d6b4` and adds a prover check that unknown names are plain
words. The pinned `ba63d6b4` runs below used an archive of that commit on
`PYTHONPATH`; the literal `uv run chemlean` runs resolved to `50ac9f02`. The
three outputs are identical at both commits.

**Feature.** Vectors (`vector`, `dot`, `cross`, `norm_squared`) and `hits`.

## Scope and preservation

Every original theorem keeps its exact hypotheses and conclusion. Every
original `sorry` text is either replaced by a mechanized theorem that implies
it, or kept as a named `sorry` with the remaining join spelled out. No bound
was widened, no case dropped, and no example was substituted for a general
claim. The pre-existing `example=` lists in `no_tie_for_small_p` and
`spin_of_the_pair_is_bounded_and_h_is_near_sqrtK_over_p` are unchanged.

Unknown names in the new code are plain identifiers (`q1`, `u1`, `Db`,
`e11`, `vi1`, ...): no newlines, spaces, or operators.

## What is now mechanized

Ten new theorems were added. All are proved by chemlean; none rests on a
`sorry`.

| Theorem | Claim |
| --- | --- |
| `jacobi_kinetic_split` | `sum m_a |v_a|^2 = n |q|^2 + f |Y|^2` in components, centre at rest |
| `cross_norm_product` | `|q x u| <= |q| |u|` |
| `cross_norm_le_D` | `|q x u| <= D |u|` when `|q| <= D`, `D >= 0` |
| `scaled_norm` | `|rho h| <= rho |h|` when `rho >= 0` |
| `sum_triangle` | `|S + rho h| <= |S| + |rho h|` |
| `angular_sum_bound` | `|S + rho h| <= D (|u| + rho |V|)` from the two cross bounds |
| `angular_momentum_bound` | `|q x u + rho Y x V| <= D (|u| + rho |V|)` when `|q|, |Y| <= D` |
| `centre_offset_bound` | `|ga a + gb b| <= ga |a| + gb |b|` when `ga, gb >= 0` |
| `norm_sum_le` | `|e1 + e2| <= |e1| + |e2|` |
| `gap_triangle` | all three gap triangle inequalities, third side `e1 + e2` |

These discharge the vector content of J1 and the whole of J2:

- J1's spin bound is `angular_momentum_bound`. Its energy split is
  `jacobi_kinetic_split`. Its centre offset `|Y| <= al r13 + be r23` is
  `centre_offset_bound`.
- J2 is `gap_triangle`. The three sides are the edge vectors `e1 = x2-x1`,
  `e2 = x3-x2`, and `e3 = x3-x1 = e1+e2`.

## Exact outputs

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`.

`uv run chemlean three_bodies/leaves/h312-closest-pair-trap.chem.py`:

    three_bodies/leaves/h312-closest-pair-trap.chem.py: not finished (20 theorems; resting 1 on sorry, 17 on assumptions)
    EXIT:0

`uv run chemlean --sorries three_bodies/leaves/h312-closest-pair-trap.chem.py`:

    three_bodies/leaves/h312-closest-pair-trap.chem.py: not finished (20 theorems; resting 1 on sorry, 17 on assumptions)
      three_bodies/leaves/h312-closest-pair-trap.chem.py:312: theorem 'the_closest_pair_is_the_same_at_every_time_of_the_prefix'
        to show: J1a: the physical energy and spin are the Jacobi forms E = T - U, L = s + rho h, with Y = al (x3-x1) + be (x3-x2) and |q| = r12; matching these formulas to the physical quantities is a source join by reading
      three_bodies/leaves/h312-closest-pair-trap.chem.py:315: theorem 'the_closest_pair_is_the_same_at_every_time_of_the_prefix'
        to show: J3: gaps are continuous in time on the connected prefix, so the label of the unique smallest gap, being locally constant, is constant; persistence needs the intermediate value theorem, which chemlean cannot state
    EXIT:0

`uv run chemlean --proofs /tmp/h312-closest-pair-trap-ba63-proofs.json three_bodies/leaves/h312-closest-pair-trap.chem.py`:

    three_bodies/leaves/h312-closest-pair-trap.chem.py: not finished (20 theorems; resting 1 on sorry, 17 on assumptions)
    /tmp/h312-closest-pair-trap-ba63-proofs.json: ok (19 theorems about every case, checked again)
    EXIT:0

The pinned-`ba63d6b4` form of the same three commands (identical output):

    PYTHONPATH=/tmp/chemlean-ba63/src uv run python -m chemlean three_bodies/leaves/h312-closest-pair-trap.chem.py
    PYTHONPATH=/tmp/chemlean-ba63/src uv run python -m chemlean --sorries three_bodies/leaves/h312-closest-pair-trap.chem.py
    PYTHONPATH=/tmp/chemlean-ba63/src uv run python -m chemlean --proofs /tmp/h312-closest-pair-trap-ba63-proofs.json three_bodies/leaves/h312-closest-pair-trap.chem.py

Before the retry the program had 10 theorems and three sorries J1, J2, J3
(`not finished (10 theorems; resting 1 on sorry, 10 on assumptions)`). After
the retry it has 20 theorems and two sorries, J1a and J3. The J2 sorry is
removed; the J1 sorry is split into mechanized parts and the residual J1a.

## What a `hits` mechanization of J3 gives, and why it stops

The persistence step needs: a continuous level that starts positive and is
never zero on a connected interval keeps its sign. `hits` proves the opposite
kind of statement. Its only success shape is:

```python
g, w, t = unknown("g"), unknown("w"), unknown("t")
c, T = unknown("c", above=0), unknown("T")


@theorem
def a_margin_zero_is_reached_from_below():
    return hits(g, [(g, w), (t, 1)], rising_by=c, clock=t, deadline=T, throughout=[w >= c])
```

    /tmp/h312-attempt/hits-pass.chem.py: ok (1 theorems; resting 1 on assumptions)
    EXIT:0

This proves that a level starting below zero reaches exactly zero at a fixed
positive rate. It cannot say a level is never zero, and the persistence
argument has only the two-sided rate cap that continuity gives. The natural
attempt with that cap is refused:

```python
@theorem
def a_margin_stays_positive_from_a_two_sided_rate_cap():
    with given(w >= -c, w <= c):
        return hits(g, [(g, w), (t, 1)], rising_by=c, clock=t, deadline=T, throughout=[])
```

    /tmp/h312-attempt/hits-attempt.chem.py:17: error: 'g' may rise more slowly than 'c': its change is w
    EXIT:1

There is no continuity, connectedness, or intermediate-value rule in
chemlean; `docs/specs/first-hits.md` says `hits` finds a hit from below at a
fixed rate, and `docs/specs/integrals.md` says the language cannot state
continuity on the whole interval. So J3 stays a named `sorry`.

## Remaining joins and blockers

- **J1a, source join by reading.** The physical energy and spin equal the
  Jacobi formulas `E = T - U` and `L = s + rho h`, with
  `Y = al (x3-x1) + be (x3-x2)` and `|q| = r12`. This is the derivation from
  the units of note 95, section 1, in markdown section 2. No program checks
  it. The vector inequalities that follow are mechanized.
- **Geometric identifications by reading.** `gap_triangle` proves the
  inequality for edge vectors; that the actual gaps are the lengths of
  `x2-x1`, `x3-x2`, `x3-x1` is definitional geometry, not checked.
  `centre_offset_bound` proves the weighted sum bound for `ga a + gb b`; the
  identification of `a`, `b` with `x3-x1`, `x3-x2` is likewise definitional.
- **J3, non-polynomial analytic blocker.** Continuity of the gaps and
  connectedness of the prefix. As above, chemlean cannot state it and `hits`
  cannot show the absence of a zero.

## Status

- The ten new vector theorems are machine-checked for every case, with no
  `sorry`. Any strict credit for them is **CANDIDATE STRICT** only, pending
  the chemlean follow-up PR; nothing is promoted to strict here.
- The leaf as a whole is **not closed**: the top theorem still rests on two
  named sorries, J1a and J3. It is not strict and not a closed node.
- No count, parent, chemlean file, or configuration file was changed.
- Only the target `.chem.py`, the target `.md`, and this retry note were
  modified. The other modified files in the worktree belong to other
  concurrent sessions and were not touched.
- Ruff: the target file had 15 pre-existing lint findings at `ba63d6b4`
  (`SIM300`, `SIM117`, `E501`); the retry adds none and removes none. The
  original lines were left unchanged.
