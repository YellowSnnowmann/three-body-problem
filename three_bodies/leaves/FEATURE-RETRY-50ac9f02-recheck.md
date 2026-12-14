# Recheck of scoped retry candidates at chemlean 50ac9f02

All nine reviewed candidate targets from `wf_2a9c27a1-f22` pass fresh program and
certificate-export checks on the repaired editable chemlean at `50ac9f02`. No
name refusal occurred in these nine files. No source edit, claim change, or rename
was needed for this recheck.

| Target | Fresh result and certified scope |
| --- | --- |
| `r3-grid-approximation` | 11 theorems, four sorries; six certificate theorems checked again. Only the reviewed partial package is admitted. |
| `s2-jacobi-change-map` | 24 theorems, no sorry; all 24 checked again. |
| `s2-exit-margin-lipschitz` | 17 theorems, one sorry; 16 checked again. Only the eight reviewed vector obligations are admitted. |
| `s1-far-gaps-and-pair-identity` | 26 theorems, no sorry; 24 checked again. Only the seven reviewed vector obligations are newly admitted. |
| `h11-diameter-from-spin` | 13 theorems, three resting on sorry; ten checked again. Partial algebra only. |
| `m2-turn-margin-formula` | 14 theorems, one sorry; 13 checked again. Vector identities only. |
| `h312-closest-pair-trap` | 20 theorems, one sorry with two displayed joins; 19 checked again. Partial vector package only. |
| `h44-tube-entry-growth` | 13 theorems, one sorry with three displayed joins; 12 checked again. J3 algebra only. |
| `h5-two-sided-zero-threshold-decay` | 11 theorems, no sorry; all 11 checked again. Only the five reviewed explicit J4 obligations are newly admitted. |

The command for each target was:

```
uv run chemlean --sorries three_bodies/leaves/TARGET.chem.py
uv run chemlean --proofs /tmp/TARGET-50ac9f02-proofs.json three_bodies/leaves/TARGET.chem.py
```

The whole loop exited zero. Remaining sorries are unchanged and are not hidden by
this result. **No child or parent closes.** Earlier independent reviews establish
scope; this recheck establishes that the same programs and their exported proof
certificates survive the chemlean soundness and name repairs.
