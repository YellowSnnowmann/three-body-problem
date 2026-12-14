# Independent review: S1 vector retry at chemlean ba63d6b4

- **candidate: true**
- **Verdict:** CANDIDATE STRICT only for the seven new vector obligations: the two Jacobi
  pair-distance identities, Lagrange's identity, the scaled square, the Cauchy lower bound,
  the gap-square expansion, and the reverse triangle. This remains pending the chemlean
  follow-up PR; it is **not strict now**.
- **Leaf-wide status:** unchanged, proved-conditional and non-strict. The Kepler facts,
  `max(m1,m2)/M` mass-ratio bound, notes 87/89 source reading, `r_max` input, and the parent's
  instantiation from the vector facts to a physical body's far-gap bound remain outside this
  scoped candidate.
- **Reviewed chemlean:** `ba63d6b472512d7cc275e7849c7aa8d76eb9db83`.
- **Scoped blockers:** none found.

## Fresh checks

The editable chemlean checkout had advanced beyond the requested commit. I therefore archived
exactly `ba63d6b472512d7cc275e7849c7aa8d76eb9db83` into an isolated `/tmp` source directory,
confirmed that `chemlean.__file__` resolved there, and prefixed the commands with that source
on `PYTHONPATH`. The target itself was not changed.

From `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```text
$ PYTHONPATH=/tmp/chemlean-ba63d6b4-review/src uv run --no-sync chemlean three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py
three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py: ok (26 theorems; resting 20 on assumptions)
EXIT:0

$ PYTHONPATH=/tmp/chemlean-ba63d6b4-review/src uv run --no-sync chemlean --sorries three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py
three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py: ok (26 theorems; resting 20 on assumptions)
EXIT:0

$ PYTHONPATH=/tmp/chemlean-ba63d6b4-review/src uv run --no-sync chemlean --proofs /tmp/s1-far-gaps-and-pair-identity-ba63-review-proofs.json three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py
three_bodies/leaves/s1-far-gaps-and-pair-identity.chem.py: ok (26 theorems; resting 20 on assumptions)
/tmp/s1-far-gaps-and-pair-identity-ba63-review-proofs.json: ok (24 theorems about every case, checked again)
EXIT:0
```

The `--sorries` run listed no `sorry`. There was none in either the pristine or revised target.
The pristine target, independently exported and run with the same exact chemlean source, gave
`19 theorems; resting 15 on assumptions` and `17 theorems about every case, checked again`.
Thus the author's count changes are reproduced. A fresh ruff run also found the same seven
SIM117/SIM300 findings and no new category; lint was not a passing gate before or after.

## Claim scope and weakening check

I compared the working target with `HEAD`. The 19 original theorem names are retained. Part
(b)'s statements are unchanged. In `cauchy_schwarz_lower` and `reverse_triangle`, the only
mathematical change is alpha-renaming:

- `R,r,dot,lag,w` became the module-level unknowns `cR,cr,cd,clag,cw`;
- `R,r,c,g,dot` became `vR,vr,vc,vg,vd`.

Their hypotheses, case split, conclusions, and bounds are otherwise identical. No hypothesis
was removed, no inequality was weakened, and no case was dropped. The other pre-existing
statements are unchanged apart from whitespace. Seven vector theorems were added; none replaces
or narrows an original theorem.

The new vector statements have the intended scope. Both Jacobi identities construct
`q = X2-X1` and `Y = X3-(m1 X1+m2 X2)/M` from three-dimensional position vectors and assume
`m1,m2 > 0`. The Cauchy and reverse-triangle statements carry the necessary `R,r >= 0`,
`norm_squared(Y) == R**2`, and `r**2 == norm_squared(Q)` hypotheses; reverse triangle also has
`c >= 0`. Its conclusion is the stated `sqrt(norm_squared(Y+cQ)) >= R-c*r`, not merely a
squared or one-example form. `example=` supplies only a search example and is absent from the
certificate's assumptions.

All declared unknown names are plain words. I also checked every name atom in the exported
certificates against the plain-word syntax. In particular, the new substitution names are plain
and do not smuggle claim text into an atom.

## Certificate and join inspection

The fresh export contains all seven new vector theorems among its 24 every-case certificates.
The export was checked again successfully by chemlean. I inspected their statement records,
proof steps, assumptions, and atoms, not only the CLI totals.

- `cauchy_schwarz_lower_vector` has one certificate with exactly its four explicit hypotheses.
  Its 40-step scalar certificate includes 33 `sum` steps, two `equal` steps, and one `use` step.
  The `.where` instantiation is therefore discharged in the scalar proof: the substituted
  Lagrange and scaled-square premises do not survive as unproved assumptions.
- `reverse_triangle_vector` exports its gap-square equality separately and then the main
  certificate. The main certificate has exactly the five explicit hypotheses and 68 proof
  steps, including the root existence step, three `equal` steps, and two `use` steps. Neither
  the `example=` case nor an extra distance bound appears as a hypothesis. The Cauchy premises,
  gap expansion, and instantiated scalar reverse triangle are checked in the certificate.
- The other vector certificates contain the expected algebraic proofs. Each Jacobi vector
  identity yields three scalar entry certificates; Lagrange and gap expansion are direct
  polynomial identities; scaled square uses its two norm hypotheses. No vector certificate
  refers to a `sorry` or an external read assumption.

There is no remaining leaf-level hand substitution from components into these seven vector
claims. ADR 42 and `docs/specs/vectors.md` still explicitly identify correctness of the
vector-to-scalar compilation itself as a chemlean implementation join checked by tests, not by
the scalar certificate reader. The retry report names that limitation. It does not introduce a
new hidden substitution in this leaf.

The far-gap conclusion is deliberately not certified here. `far_gap_bound` and
`far_gap_bound_sharp` stay scalar, and the file assigns their composition with a vector gap and
body-distance identification to the parent. The report's scoped-only wording is therefore
accurate; it does not support promoting the whole S1 leaf or its parent to strict.

No proof, count, status ledger, chemlean source, or other repository file was edited. This is the
only review file written.
