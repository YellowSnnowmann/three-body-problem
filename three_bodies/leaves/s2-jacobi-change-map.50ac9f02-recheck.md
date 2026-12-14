# Recheck of the scoped Jacobi algebra at chemlean 50ac9f02

The active editable checkout was confirmed at `50ac9f02`, after the chemlean
review follow-up PR #132 merged. The previously reviewed scoped candidate at
`ba63d6b4` passes again without a name change or any source edit for this
recheck:

```
$ uv run chemlean three_bodies/leaves/s2-jacobi-change-map.chem.py
three_bodies/leaves/s2-jacobi-change-map.chem.py: ok (24 theorems; resting 18 on assumptions)

$ uv run chemlean --sorries three_bodies/leaves/s2-jacobi-change-map.chem.py
three_bodies/leaves/s2-jacobi-change-map.chem.py: ok (24 theorems; resting 18 on assumptions)

$ uv run chemlean --proofs /tmp/s2-jacobi-change-map-50ac9f02-proofs.json three_bodies/leaves/s2-jacobi-change-map.chem.py
three_bodies/leaves/s2-jacobi-change-map.chem.py: ok (24 theorems; resting 18 on assumptions)
/tmp/s2-jacobi-change-map-50ac9f02-proofs.json: ok (24 theorems about every case, checked again)
```

This admits the same scoped 24-theorem exact-algebra/vector-matrix package that
passed independent review. It does not close S2 or any parent. The analytic,
physical-reading, norm, spectral, differentiation, and enclosure joins listed in
the original review remain outside the certified package. No theorem, hypothesis,
bound, or case changed.
