# Independent review: a3 multiquad reduction feature retry

- **Reviewer verdict:** BLOCKED.
- **`candidate`:** `false`.
- **Strict status:** not strict; the whole child remains non-strict. Candidate status would in any event mean only pending the required chemlean follow-up PR, never promotion now.
- **chemlean reviewed:** editable checkout `/home/ubuntu/work/chemlean`, commit `6f04e153` (full HEAD `6f04e153299ade20f6e562c101820d66d7e436f7`, merge of PR #127).
- **Files reviewed:** `a3-multiquad-reduction.chem.py`, `a3-multiquad-reduction.feature-retry.md`, and the original statement and diff in `a3-multiquad-reduction.md`.

## Claim integrity

The top-level statement has not been weakened. It still quantifies over every rational non-coincident three-body datum and every polynomial `P` over `Q` in three variables, and still asks for membership in `K`, exact d-form computation, the zero test assuming a1, and the sign/termination claim assuming a1 and a2. The pre-existing correction that the eight monomials span rather than always form a basis is unchanged.

The old grid and seeded random checks are now assertions explicitly labelled as evidence, not substitutes for the universal claims. Two new explicit `sorry` theorems preserve the arbitrary-polynomial induction and the ring law for every generated squarefree class set. The original a1 independence sorry also remains. Thus no universal case has silently been replaced by the six new scalar identities.

However, the retry report overstates the scope of the two new **rank-two** product theorems. Both assume `s23 = s12*s13`. For squarefree classes the general rank-two merged relation is

    s23 = s12*s13 / gcd(s12,s13)^2.

The checked relation is only the coprime-factor special case (and does not itself force rank exactly two). For example, `(s12,s13,s23) = (2,6,3)` is a genuine rank-two merged case with gcd 2, but it fails `s23 = s12*s13` because `3 != 12`. Therefore the report's claims that these are the general "two algebraic halves of the rank-two triple product" and cover "the rank-two merged case" are not established. This does not weaken the preserved top-level sorry; it means that part of the claimed new coverage must be discounted.

## What the certificates actually check

The fresh proof export contains exactly six theorem records and 69 certified statements. The `shows` counts are respectively 1, 1, 1, 64, 1 and 1:

1. `inverse_distance_is_a_rational_multiple_of_the_root`;
2. `same_class_inverse_distances_are_rational`;
3. `square_root_product_rule`;
4. `the_eight_monomials_span_is_closed_under_products` (64 product entries);
5. `triple_root_product_in_rank_two` (the restricted relation above);
6. `inverse_product_of_three_pairs_reduces_to_the_roots` (the same restricted relation).

The independent certificate checker accepted all six records and printed their actual `given` and `so` formulas. These are universal conditional polynomial identities over the named positive unknowns, not merely their `example=` values. The first three and the 64 entry identities are genuine new machine-checked micro-results.

The checked content of the fourth record is precisely the 64 basis-entry product identities. chemlean has no span object or arbitrary finite linear-combination induction in this file, so the English conclusion that the whole Q-span is closed still uses the ordinary reading step from entry products to finite linear combinations; it is not a separate certified theorem. Likewise, joining the two restricted triple-product identities by transitivity is expressly left as a reading join and does not count as proof. No hand proof or extra read join was counted toward closure.

## Fresh commands and actual outputs

All commands were rerun from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves` against chemlean `6f04e153`.

```text
$ uv run chemlean three_bodies/leaves/a3-multiquad-reduction.chem.py
three_bodies/leaves/a3-multiquad-reduction.chem.py: not finished (6 assertions, 14 theorems; resting 3 on sorry, 6 on assumptions)
EXIT:0
```

```text
$ uv run chemlean --sorries three_bodies/leaves/a3-multiquad-reduction.chem.py
three_bodies/leaves/a3-multiquad-reduction.chem.py: not finished (6 assertions, 14 theorems; resting 3 on sorry, 6 on assumptions)
  three_bodies/leaves/a3-multiquad-reduction.chem.py:545: theorem 'every_polynomial_in_inverse_distances_lies_in_the_span'
    to show: every polynomial P: the reduction of an arbitrary term y12^a y13^b y23^c (a,b,c whole >= 0, parity cases) to the eight monomials. Missing in chemlean 6f04e153: whole-number exponents with parity/floor usable from a program (ADR 39: whole and floor are checker-only, the prover does not write them, and gcd/divisibility are absent), and a list/term type with induction over a symbolic number of terms (ADR 40: no set type, no symbolic length). The eight-monomial multiplication table checked above covers every pair of basis monomials; joining it to every monomial of P is the missing induction, not a missing algebraic identity.
  three_bodies/leaves/a3-multiquad-reduction.chem.py:569: theorem 'the_d_form_product_is_a_ring_product_for_every_class_set'
    to show: the map product is a ring product for every squarefree class set D: needs gcd(d,e) and d/gcd(d,e) as integer operations in a proof, and a finite set D generated by s12, s13, s23 under d*e = de/gcd(d,e)^2. chemlean 6f04e153 has neither (ADR 39: whole/floor are checker-only and gcd is absent; ADR 40: no set type and no symbolic length). The 200 seeded random elements and the concrete asserts above are evidence, not this claim.
  three_bodies/leaves/a3-multiquad-reduction.chem.py:582: theorem 'sqrt_independence_needed_for_zero_test'
    to show: a1 sqrt_independence: hand proof in a1-sqrt-independence.md, for every finite set of squarefree integers (the d occurring in K)
EXIT:0
```

```text
$ uv run chemlean --proofs /tmp/a3-multiquad-reduction-feature-review-proofs.json three_bodies/leaves/a3-multiquad-reduction.chem.py
three_bodies/leaves/a3-multiquad-reduction.chem.py: not finished (6 assertions, 14 theorems; resting 3 on sorry, 6 on assumptions)
/tmp/a3-multiquad-reduction-feature-review-proofs.json: ok (6 theorems about every case, checked again)
EXIT:0
```

The generated JSON was inspected directly, then checked independently:

```text
$ uv run python -m chemlean.certificates /tmp/a3-multiquad-reduction-feature-review-proofs.json
<frozen runpy>:128: RuntimeWarning: 'chemlean.certificates' found in sys.modules after import of package 'chemlean', but prior to execution of 'chemlean.certificates'; this may result in unpredictable behaviour
/tmp/a3-multiquad-reduction-feature-review-proofs.json: ok (6 theorems)
[the checker then prints the six theorem names and their given/so formulas]
EXIT:0
```

The successful certificate result does not include any of the three sorry theorems or the sampled Python assertions.

## Exact blockers

1. **Arbitrary polynomial, line 545:** the 64 identities do not quantify over an arbitrary monomial exponent vector or over an arbitrary finite list of polynomial terms. Program-usable whole exponents/parity and symbolic-length term induction are absent. The general reduction remains a sorry.
2. **General d-form ring law, line 569:** gcd, division by gcd, squarefree arithmetic, and the generated class set `D` are not prover-visible. The random ring-law assertions are evidence only. The general map correctness remains a sorry.
3. **a1 independence, line 582:** the finite-family square-root independence theorem remains a hand proof and an explicit sorry. No certificate proves the general zero test or uniqueness of d-form coefficients.
4. **Incomplete newly claimed rank-two coverage:** `s23 = s12*s13` omits the non-coprime squarefree-class case, including `(2,6,3)`. The two product certificates cannot be described as covering every rank-two merge. Their transitivity join is also not machine-checked.
5. **Required proof infrastructure:** closing the universal claims requires a sound chemlean follow-up PR with the needed rules, `certificates.py` support, tests and ADRs. No such prover change is part of this retry.

## Conclusion

The author's BLOCKED result and `candidate: false` classification are confirmed. Six universal scalar certificate groups are real progress, but they do not close the original statement, and the claimed general rank-two coverage is too broad. The three named sorries remain exactly open, all hand and reading joins remain unproved, and the leaf stays proved-conditional and non-strict.
