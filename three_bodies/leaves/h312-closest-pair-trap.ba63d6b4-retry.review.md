# Independent review: h312 retry at chemlean ba63d6b4

Date: 2026-12-14. **candidate=true**, scoped only to the ten new standalone
vector theorems. The h312 leaf is not closed or strict. Candidate-strict
status remains pending the chemlean follow-up PR; this review does not promote
any theorem or count.

The fresh checks used chemlean commit
`ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (`ba63d6b4`) through the isolated
source archive at `/tmp/chemlean-ba63/src`.

## Scope and claim preservation

The diff preserves every pre-existing scalar theorem. It adds the vector
obligations and replaces the old combined J1/J2 sorries in the top chain with
calls to the new theorems plus the residual J1a sorry. The J3 sorry remains.
No original hypothesis or conclusion is weakened, no bound is widened, no case
is dropped, and no example is substituted for a universal claim. The example
in `jacobi_kinetic_split` is only a witness for its hypotheses; its emitted
certificate retains the positive-mass and zero-total-momentum givens and
certifies the polynomial identity for every case.

The candidate scope is exactly:

- `jacobi_kinetic_split`;
- `cross_norm_product`, `cross_norm_le_D`, `scaled_norm`, `sum_triangle`,
  `angular_sum_bound`, and `angular_momentum_bound`;
- `centre_offset_bound`;
- `norm_sum_le` and `gap_triangle`.

These certify, respectively, the Jacobi kinetic-energy identity under the
stated barycentric hypothesis, the stated cross-product and angular-momentum
norm bounds, the weighted centre-offset bound, and all three triangle
inequalities when the third edge is `e1+e2`. The source identification of the
physical energy and spin is not inside these certificates. The identifications
of the generic edge vectors with actual particle separations, and of `a`, `b`
with the stated position differences, likewise remain joins by reading outside
the candidate obligations.

All scalar variables in the new obligations are introduced by plain
`unknown(...)` names. Certificate atom names match
`[A-Za-z_][A-Za-z_0-9]*`; derived inverse/root atoms are not disguised source
claims. No new obligation contains a `sorry`, hand/read join, or example-only
conclusion.

## Fresh checks at ba63d6b4

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`.

```text
$ PYTHONPATH=/tmp/chemlean-ba63/src uv run python -m chemlean three_bodies/leaves/h312-closest-pair-trap.chem.py
three_bodies/leaves/h312-closest-pair-trap.chem.py: not finished (20 theorems; resting 1 on sorry, 17 on assumptions)
```

Exit status 0.

```text
$ PYTHONPATH=/tmp/chemlean-ba63/src uv run python -m chemlean --sorries three_bodies/leaves/h312-closest-pair-trap.chem.py
three_bodies/leaves/h312-closest-pair-trap.chem.py: not finished (20 theorems; resting 1 on sorry, 17 on assumptions)
  three_bodies/leaves/h312-closest-pair-trap.chem.py:312: theorem 'the_closest_pair_is_the_same_at_every_time_of_the_prefix'
    to show: J1a: the physical energy and spin are the Jacobi forms E = T - U, L = s + rho h, with Y = al (x3-x1) + be (x3-x2) and |q| = r12; matching these formulas to the physical quantities is a source join by reading
  three_bodies/leaves/h312-closest-pair-trap.chem.py:315: theorem 'the_closest_pair_is_the_same_at_every_time_of_the_prefix'
    to show: J3: gaps are continuous in time on the connected prefix, so the label of the unique smallest gap, being locally constant, is constant; persistence needs the intermediate value theorem, which chemlean cannot state
```

Exit status 0. Exactly two sorry steps remain, both in the top theorem.

```text
$ PYTHONPATH=/tmp/chemlean-ba63/src uv run python -m chemlean --proofs /tmp/h312-closest-pair-trap-ba63-review-proofs.json three_bodies/leaves/h312-closest-pair-trap.chem.py
three_bodies/leaves/h312-closest-pair-trap.chem.py: not finished (20 theorems; resting 1 on sorry, 17 on assumptions)
/tmp/h312-closest-pair-trap-ba63-review-proofs.json: ok (19 theorems about every case, checked again)
```

Exit status 0. The certificate is 128628 bytes, with SHA-256
`65bf009b5179d92e08055a960dc1b72cf1f2f6a55137227ddd1b850e6891931f`.

## Actual certificate inspection

The JSON has `format: 1`, 19 theorem entries and 57 statement entries. The 19
entries are the nine pre-existing proved scalar theorems and exactly the ten
new candidate theorems listed above. The new obligations account for 45
statements. Every statement uses only the `numbers` rule; `start`,
`throughout`, and `goal` are empty throughout. The certificates contain the
stated givens and root/nonnegativity reasoning, including the instantiated
helper certificates used by `angular_momentum_bound` and the two substituted
`norm_sum_le` certificates used for the other two triangle inequalities.
There is no certificate entry for the sorry-bearing top theorem.

## Verdict and remaining blockers

The retry note accurately reports the mechanization and its scoped status.
J2's generic vector algebra and the stated vector parts of J1 are certified;
neither the physical/source joins nor the analytic persistence step is silently
discharged. The ten new theorems are **CANDIDATE STRICT** only, pending the
chemlean follow-up PR, not strict now.

The leaf remains blocked by:

1. **J1a:** identification of physical energy and spin with the Jacobi forms,
   including the stated position geometry, remains a source join by reading.
2. **J3:** continuity/connectedness and persistence of the closest-pair label
   remain open. The triangle and norm certificates do not prove this analytic
   claim.

Accordingly, this is an accepted partial target, not closure of h312.
