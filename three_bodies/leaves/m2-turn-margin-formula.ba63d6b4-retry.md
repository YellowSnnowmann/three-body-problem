# m2-turn-margin-formula: vectors retry at ba63d6b4

Date: 2026-12-14. Target: `three_bodies/leaves/m2-turn-margin-formula.chem.py` and its `.md`.
Feature under test: the merged vector language (ADR 42, `docs/specs/vectors.md`, `vectors.py`):
`vector`, `dot`, `cross`, `norm_squared`, `==` on vectors. Scope: only the Jacobi vector energy
split and the exact norm identities. The inverse-distance Taylor remainder is out of scope and is
left open. Work done inside `worktrees/h-polar-leaves`.

## Result

**Partial success, not a closed child.** The exact Jacobi vector identities are now program-checked
at chemlean `ba63d6b4`, and the `jacobi_split` sorry is gone. `tide_is_small` is still a sorry: its
scalar function is a reciprocal square root of a quadratic, so the merged Taylor rules cannot state
it. The leaf stays `proved-conditional`; nothing is promoted strict.

- The chem file now has 14 theorems: 1 on sorry, 9 on assumptions, and 4 checked outright.
- The one sorry listed by `--sorries` is `tide_is_small`, unchanged in statement.
- `--proofs` writes 13 certificates, every non-sorry theorem including `jacobi_split`, and the
  second checker reads them again.

The new steps are CANDIDATE STRICT for the vector content, pending the chemlean follow-up PR (the
plain-name refusal now on main as PR #132), and are not promoted strict. The child is not closed:
the non-polynomial Taylor step still blocks the parent.

## Chemlean version and exact outputs

Editable chemlean main is `ba63d6b4`:

```
ba63d6b472512d7cc275e7849c7aa8d76eb9db83
```

While this session ran, another session advanced the main checkout to `50ac9f02` (PR #132,
"review-follow-ups", which adds the refusal of non-plain unknown names). To pin the version the task
names, the three runs below used a read-only archive of `ba63d6b4`:

```
$ rm -rf /tmp/chemlean-ba63 && mkdir -p /tmp/chemlean-ba63
$ git -C /home/ubuntu/work/chemlean archive ba63d6b4 | tar -x -C /tmp/chemlean-ba63
$ PYTHONPATH=/tmp/chemlean-ba63/src uv run python -c "import chemlean; print(chemlean.__file__)"
/tmp/chemlean-ba63/src/chemlean/__init__.py
```

Commands run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, with
`PYTHONPATH=/tmp/chemlean-ba63/src`, exact output:

```
$ uv run chemlean three_bodies/leaves/m2-turn-margin-formula.chem.py
three_bodies/leaves/m2-turn-margin-formula.chem.py: not finished (14 theorems; resting 1 on sorry, 9 on assumptions)
EXIT=0

$ uv run chemlean --sorries three_bodies/leaves/m2-turn-margin-formula.chem.py
three_bodies/leaves/m2-turn-margin-formula.chem.py: not finished (14 theorems; resting 1 on sorry, 9 on assumptions)
  three_bodies/leaves/m2-turn-margin-formula.chem.py:240: theorem 'tide_is_small'
    to show: Taylor remainder of 1 / |x| along the pair segment, Hessian norm 2 / |x|^3
EXIT=0

$ uv run chemlean --proofs /tmp/m2-turn-margin-formula-ba63-proofs.json three_bodies/leaves/m2-turn-margin-formula.chem.py
three_bodies/leaves/m2-turn-margin-formula.chem.py: not finished (14 theorems; resting 1 on sorry, 9 on assumptions)
/tmp/m2-turn-margin-formula-ba63-proofs.json: ok (13 theorems about every case, checked again)
EXIT=0
```

The certificates (format 1) are for:

```
the_kinetic_energy_splits_in_jacobi_variables
the_far_position_is_the_outer_position_plus_the_pair_offset
the_squared_distance_to_i_expands_exactly
the_squared_distance_to_j_expands_exactly
the_weighted_squared_distances_are_R_squared_plus_alpha_beta_r_squared
at_a_turn_the_squared_spin_is_R_squared_times_the_squared_speed
at_a_turn_the_motion_is_f_h_squared_over_two_R_squared
the_margin_is_the_kepler_term_minus_motion_plus_the_tide
jacobi_split
with_the_stated_hypotheses_u_is_between_two_multiples_of_the_kepler_term
the_sandwich_fixes_the_size_to_a_factor
a_size_bound_gives_the_margin
size_form_of_the_margin
```

The same three commands also pass at the checkout now on main (`50ac9f02`), with identical counts.

## What is now checked

- `the_kinetic_energy_splits_in_jacobi_variables`. The exact vector polynomial identity
  `M M_p sum m_a |v_a|^2 = M_p |sum m_a v_a|^2 + m_i m_j M |v_j - v_i|^2
  + m_k |M_p v_k - m_i v_i - m_j v_j|^2`. This replaces the earlier one-component scalar identity
  with one vector equation whose entries chemlean expands.
- `the_far_position_is_the_outer_position_plus_the_pair_offset`. `x_k - x_i = Y + alpha q` and
  `x_k - x_j = Y - beta q`, as vector equalities, from `Y = x_k - (m_i x_i + m_j x_j)/M_p`,
  `q = x_j - x_i`, `alpha = m_j/M_p`, `beta = m_i/M_p`.
- `the_squared_distance_to_i_expands_exactly`, `the_squared_distance_to_j_expands_exactly`.
  `|x_k - x_i|^2 = |Y|^2 + 2 alpha (Y.q) + alpha^2 |q|^2`, and the `-2 beta`, `beta^2` form.
- `the_weighted_squared_distances_are_R_squared_plus_alpha_beta_r_squared`.
  `beta |x_k - x_i|^2 + alpha |x_k - x_j|^2 = |Y|^2 + alpha beta |q|^2`, the exact norm identity
  behind the cancellation of the first-order tide terms.
- `at_a_turn_the_squared_spin_is_R_squared_times_the_squared_speed`. Lagrange's identity and
  `Y.Y' = 0` give `|Y x Y'|^2 = |Y|^2 |Y'|^2`.
- `at_a_turn_the_motion_is_f_h_squared_over_two_R_squared`. From that identity and
  `motion = f |Y'|^2/2`, `motion = f h^2/(2 R^2)`.
- `the_margin_is_the_kepler_term_minus_motion_plus_the_tide`. The scalar assembly of
  `u = w - motion + tide` from the definitions of `E`, `T`, `V`, `E_pair`, `B_k`, `w`, `tide`.
- `jacobi_split`. Composes the turn motion and the margin assembly into
  `u = B_k/R - f h^2/(2 R^2) + tide`. Its two `given`s are the conclusions of the two checked
  sub-theorems above; the remaining gap is naming the vector polynomial pieces as the physical
  energy. That naming is a join by reading.

No unknown name contains a newline, space or operator. The old labels `"B_k / R"`,
`"f h^2 / (2 R^2)"` and `"u_k = E_pair - E"` were changed to `w`, `motion` and `u`; the docstrings
and the `.md` still say what each stands for.

## What is still open

1. `tide_is_small` is still a sorry, with the same claim:
   `|tide| <= G m_k n r^2 / (R - max(alpha, beta) r)^3`, `n = m_i m_j/(m_i + m_j)`. Its scalar
   function is `(R^2 + 2 t (Y.q) + t^2 r^2)^(-1/2)`, a reciprocal square root. The merged
   `taylor_bound` requires a polynomial (`_is_plain`) and a polynomial bound (`_bound`), so it
   refuses the function before the claim can be stated. ADR 38 also leaves rational functions for
   later, and this is worse than rational.
2. The Hessian operator norm `2/|x|^3` (`(3 x x^T - |x|^2 I)/|x|^5`, eigenvalues `2/|x|^3` and
   `-1/|x|^3`). This is a non-polynomial analytic step. The vector identities check the algebra
   above, not a sup norm of a Hessian along a segment.
3. Join 3 of the `.md`: `R >= 8 r` and `R >= 2 h^2/(G M)` at turns beyond S1 are quoted from
   `fact_what_is_left`, not re-proved here.
4. The physical naming join: the checked vector polynomial identity is the kinetic energy split,
   and the checked scalar assembly uses `T = T_pair + motion`, `V = V_pair - ...`. Reading the
   pieces as the physical energies is not checked by any program.

So the child is not closed, and no success here promotes it to strict.

## Files changed

- `three_bodies/leaves/m2-turn-margin-formula.chem.py` (target).
- `three_bodies/leaves/m2-turn-margin-formula.md` (target).
- `three_bodies/leaves/m2-turn-margin-formula.ba63d6b4-retry.md` (this note).

No count ledger, parent, other leaf, chemlean file or config was changed. No float is used in any
claim. The checked vector claims are exact polynomial identities over exact unknowns.
