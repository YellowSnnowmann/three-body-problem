# K7-I01a recheck against chemlean 6f04e153

Date: 2026-12-14. Independent recheck of
[`h5-mech-k7-i01a.chem.py`](h5-mech-k7-i01a.chem.py), blob
`3bb08a76868284320a1e7cffd5ac1c1289aea4cc`. The proof was read and not edited.

The editable dependency resolves to `/home/ubuntu/work/chemlean/src/chemlean`. Its checkout is at
`6f04e153299ade20f6e562c101820d66d7e436f7`. The prior
[strict review](h5-mech-k7-i01a.strict-review.md) and ledger row K7-I01 were read.

## Fresh checks

All three commands ran on the exact file above and exited successfully.

```text
uv run chemlean three_bodies/leaves/h5-mech-k7-i01a.chem.py
  h5-mech-k7-i01a: exact full-turn linear-combination integral checked
  three_bodies/leaves/h5-mech-k7-i01a.chem.py: ok (4 theorems; resting 2 on assumptions)

uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i01a.chem.py
  h5-mech-k7-i01a: exact full-turn linear-combination integral checked
  three_bodies/leaves/h5-mech-k7-i01a.chem.py: ok (4 theorems; resting 2 on assumptions)
  No sorry is listed.

uv run chemlean --proofs /tmp/h5-mech-k7-i01a-6f04e153-proofs.json \
  three_bodies/leaves/h5-mech-k7-i01a.chem.py
  h5-mech-k7-i01a: exact full-turn linear-combination integral checked
  three_bodies/leaves/h5-mech-k7-i01a.chem.py: ok (4 theorems; resting 2 on assumptions)
  /tmp/h5-mech-k7-i01a-6f04e153-proofs.json: ok (4 theorems about every case, checked again)
```

## Actual counts

- Theorems: **4**.
- Sorries: **0**.
- Theorems resting on assumptions: **2**.
- Certificate `given` counts, in theorem order: **0, 1, 4, 0**. The conditional Pythagoras
  lemma has one given; the conditional endpoint lemma has four. The integral theorem
  `turn_integral_of_the_linear_combination` has **0 givens**, and its exported certificate
  contains the `integral` proof step. The unconditional derivative theorem also has 0 givens.

## Status

The prior exact status remains warranted: `strict_closed = true` and
`classification = closed-exactly` for **K7-I01a only**. The fresh certificate recheck passed all
four theorems, including the unconditional whole-turn integral whose `k = 1` instance is the
required `2 pi` turn.

This does not hide or discharge any consumer sorry. Existing consumer and parent obligations
remain as recorded; the parent stays open. No parent was promoted, no strict count was changed,
and no proof or consumer file was edited.
