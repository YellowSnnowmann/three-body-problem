# H313 feature retry: first hits (`hits`)

Leaf: `h313-traverse-extraction`. Chemlean commit: `6f04e153`
(`Merge pull request #127 from tinyhumansai/gap-finite-sets`, full hash
`6f04e153299ade20f6e562c101820d66d7e436f7`). Date: 2026-12-14.

Status: **blocked. No sorry removed. No CANDIDATE STRICT result.**
The one named sorry, `intermediate_value_selection_of_endpoints`
(`three_bodies/leaves/h313-traverse-extraction.chem.py:101`), stands for the
intermediate value theorem in full and is left exactly as it was. The traverse
extraction (items 3 and 4 of the markdown, sections 4 and 6) rests on that one
step, through two uses of the same lemma, so it stays open with it.

## The statement attempted, unchanged

The sorry stands for the markdown's intermediate value lemma (section 4):

> Let g be continuous on [0, S], with g(0) > u > l >= g(S). Then there are
> 0 < t1 < t2 <= S with g(t1) = u, g(t2) = l and l < g < u on (t1, t2).

The quantifier is over **every continuous real function** and every S, u, l with
those inequalities. In the leaf, g = f_n = -rho B/p_n^2 on the safe prefix
[0, s_n], u = 6d, l = d; the second use (section 6) is the same lemma on
[t1, t2] for t = (I - 1)/p^2 with u = 5d, l = 2d. No hypothesis, case or
conclusion was weakened, widened or replaced by examples, and no antecedent was
added. In particular, monotonicity of g, or any lower bound on its downward
rate, is **not** in the original claim and was not assumed.

## Feature examined at 6f04e153

Read before use:

- [ADR 41](../../../chemlean/docs/adr/0041-first-hits.md) and
  [docs/specs/first-hits.md](../../../chemlean/docs/specs/first-hits.md): the
  rule `hits(level, rates, rising_by=c, clock=t, deadline=T, throughout=[...])`.
- [docs/specs/language.md](../../../chemlean/docs/specs/language.md), the row
  for `hits`, and [docs/specs/finite-sets.md](../../../chemlean/docs/specs/finite-sets.md)
  with [ADR 40](../../../chemlean/docs/adr/0040-least-and-greatest-of-finitely-many.md),
  because the first lower endpoint is a least time.
- `src/chemlean/prover.py` (`hits`, `least`, `greatest`), `src/chemlean/certificates.py`
  (`_check_hits`), and `tests/test_hits.py`, to see what the prover and the
  checker each demand.

What `hits` shows: for a level that is **below zero at a moment** and **rises at
a fixed positive rate** `rising_by = c` (its change is shown `>= c` at every
moment, from `given` and `throughout`), there is a **first** moment at which the
level is not below zero, and the level is exactly zero there; with a clock and a
deadline it also says the clock is at most the deadline. The rate must be fixed
(the prover refuses a rise that changes with time), above zero, and a lower
bound on the level's change.

## Why the feature cannot reach the sorry

- **The claim has no rate, and `hits` is a rate rule.** `hits` proves the first
  zero of a level by integrating a *positive lower bound on its change*. The
  intermediate value theorem needs no such bound: a continuous g can cross l
  with an arbitrarily small, zero, or sign-changing slope. Continuity plus
  g(0) > u > l >= g(S) already forces a crossing, and that existence is real
  completeness (a least time in a closed set), not a fixed-rate first hit. The
  two are different theorems; the second does not imply the first.
- **The physics gives an upper bound on speed, not a lower bound on the descent
  rate.** On the traverse, h15 shows only `|df/dt| <= cap` with `cap = O(p^7)`
  (`three_bodies/leaves/h15-traverse-selection.md`, section 6). That is
  `-cap <= a <= cap` for `a = f'`. The falling level `l - f` changes at `-a`,
  and only `-a <= cap` is known. `hits` needs `-a >= c > 0` and refuses the
  weaker hypothesis; see the probe below. Note 184 section 1 itself says
  "the continuous variable -rhoB/p^2 traverses [d,6d]" and "stop at the first
  lower endpoint", i.e. a continuity/first-time statement, and records no
  monotone descent.
- **Adding `-a >= c` would be a forbidden new antecedent.** The only way to make
  `hits` apply is to add "f falls at least at rate c" (or "g is monotone
  decreasing"). That antecedent is absent from the original claim and from
  note 184. Assuming it would be exactly the "convenient antecedent" the task
  forbids; the resulting theorem would no longer be the leaf's claim.
- **The first lower endpoint is a least time in a set a condition picks out.**
  chemlean's `least`/`greatest` are order minima of finitely many written-out
  polynomials in unknowns (ADR 40; `finite-sets.md`). They cannot denote
  `min { t in [0,S] : g(t) <= l }` for a condition on a continuous g, and they
  have no rate, so they cannot appear in a motion rule. There is no supremum,
  infimum or completeness word in the language.
- **An arbitrary continuous function cannot even be typed.** chemlean's claims
  are pointwise polynomial relations between unknowns, and its only
  time-dependent statements are the motion rules (`lasts`, `happens`, `hits`,
  `settles`, `joined`, `reaches`, ...). There is no `continuous` predicate and
  no way to quantify a theorem over a function. So the sorry's statement,
  which quantifies over every continuous g, is not expressible as a `.chem.py`
  theorem at all, with `hits` or without it.

## Probes run (exact output)

Probe 1: the shape the traverse needs — a falling level with only a speed
bound. `hits` refuses it.

```text
$ uv run chemlean /tmp/h313_probe_falling.chem.py
/tmp/h313_probe_falling.chem.py:13: error: '- g' may rise more slowly than 'c': its change is - a
exit=1
```

(File content: `hits(-(g), [(g, a), (clock, 1)], rising_by=c,
throughout=[a <= c, a >= -c])` with `c > 0`.)

Probe 2: the same level with the missing lower bound added by hand. It is
accepted, which shows the only obstacle is the antecedent the original claim
does not have.

```text
$ uv run chemlean /tmp/h313_probe_positive.chem.py
/tmp/h313_probe_positive.chem.py: ok (1 theorems; resting 1 on assumptions)
exit=0
```

(File content: `hits(-g, [(g, a), (clock, 1)], rising_by=c,
throughout=[-a >= c])` with `c > 0`. `-a >= c` is **not** available in the
leaf.)

Probe 3: the intermediate value selection cannot be stated as a pointwise
claim, let alone proved.

```text
$ uv run chemlean /tmp/h313_probe_ivt.chem.py
/tmp/h313_probe_ivt.chem.py:13: error: 'g - l == 0' does not hold in every case: it fails for g = -1000, l = -1, u = -1/3
exit=1
```

(File content: a theorem with `given(u > l, l >= g)` trying `show(g == l)`; the
prover rightly refuses, because a pointwise conditional is not the IVT. There
is no syntax for the time variable or for continuity.)

Probe 4: `least`/`greatest` work on a written-out list, not on a set a
condition picks out. A two-member minimum is fine, but it is not the first
crossing time.

```text
$ uv run chemlean /tmp/h313_probe_ivt2.chem.py
/tmp/h313_probe_ivt2.chem.py: ok (1 theorems)
exit=0
```

(File content: `m = least(t1, t2)`; `show(m <= t1)` and
`show((t1 - m) * (t2 - m) == 0)`. The members are two written-out unknowns,
not the set `{ t : g(t) <= l }`.)

## Commands and exact output (from worktrees/h-polar-leaves)

```text
$ uv run chemlean three_bodies/leaves/h313-traverse-extraction.chem.py
three_bodies/leaves/h313-traverse-extraction.chem.py: not finished (11 theorems; resting 1 on sorry, 10 on assumptions)
exit=0

$ uv run chemlean --sorries three_bodies/leaves/h313-traverse-extraction.chem.py
three_bodies/leaves/h313-traverse-extraction.chem.py: not finished (11 theorems; resting 1 on sorry, 10 on assumptions)
  three_bodies/leaves/h313-traverse-extraction.chem.py:101: theorem 'intermediate_value_selection_of_endpoints'
    to show: intermediate value theorem for a continuous real function; proved in words in the markdown, section 4
exit=0

$ uv run chemlean --proofs /tmp/h313-traverse-extraction-feature-proofs.json three_bodies/leaves/h313-traverse-extraction.chem.py
three_bodies/leaves/h313-traverse-extraction.chem.py: not finished (11 theorems; resting 1 on sorry, 10 on assumptions)
/tmp/h313-traverse-extraction-feature-proofs.json: ok (10 theorems about every case, checked again)
exit=0
```

The proofs file holds ten statements about every case, exactly the ten scalar
theorems already in the file. Nothing in it covers the sorry or the traverse
existence.

## The open step left, and what is missing

- Open step: `three_bodies/leaves/h313-traverse-extraction.chem.py:101`,
  `intermediate_value_selection_of_endpoints`, equal to the intermediate value
  lemma of the markdown section 4. The traverse extraction (items 3 and 4) is
  not separable from it: section 4 uses it for t1, t2 on f, and section 6 uses
  it again for s1, s2 on t.
- Missing feature: a rule for the **intermediate value theorem / a first
  crossing from continuity alone** — equivalently, completeness of the reals in
  the form "the least t with g(t) <= l, and the last t <= t2 with g(t) >= u,
  for a continuous level g". It must not require a positive lower bound on the
  level's rate. `hits` is not that rule: it is a fixed-positive-rate first hit,
  and its own spec says it hits "by a fixed rate" and does not cover a tangent
  hit or a crossing whose rate is not bounded below.
- Missing mathematics: none. The hand proof in markdown section 4 is correct
  and stays as the proof of this step. What is missing is a machine rule for
  it, not an argument.

## Verdict

No sorry was proved by chemlean, so none was removed. This is not CANDIDATE
STRICT and nothing is promoted. Only this retry file was written; the chem and
markdown files, the theorem and sorry counts, parents, other leaves, chemlean
and config are unchanged.

Sources read: chemlean ADR 41, ADR 40, `docs/specs/first-hits.md`,
`docs/specs/finite-sets.md`, `docs/specs/language.md`, `tests/test_hits.py`,
`src/chemlean/prover.py`; note 184 section 1; this leaf's `.chem.py` and `.md`;
h15's `.chem.py` and `.md`. No outside paper was read or used.
