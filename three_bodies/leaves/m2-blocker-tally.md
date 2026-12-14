# Mechanical shard blocker tally

Snapshot: 2026-12-14, after 147 returned proof agents and 10 returned independent checks in the
four active shards. This is a moving tally, not a final workflow result. The latest independent
verdict replaces the author's verdict where one exists. Eight strict candidates are excluded; all
eight passed fresh coordinator checks and are in the registry. The other 139 latest records are
non-strict.

## Progress

| Shard | Proof started | Proof returned | Checks returned | Strict after coordinator audit |
|---|---:|---:|---:|---:|
| `wf_09a5c4a3-871` | 74 | 58 | 0 | 0 |
| `wf_803b9e74-23b` | 65 | 49 | 0 | 0 |
| `wf_85c01d73-010` | 47 | 31 | 0 | 0 |
| `wf_46181d6e-253` | 10 | 10 | 10 | 8 |

Shard 3 has also started one repair. No shard 5 or later will launch before this tally is committed.

## Top five residual categories

Categories overlap: one obligation can need both a prover feature and a model/code join. Routine
"author does not self-declare strict", general-theorem timeouts, and residuals belonging only to a
consumer or parent are not counted as micro-proof blockers.

| Rank | Category | Count | Obligations |
|---:|---|---:|---|
| 1 | Missing chemlean feature | 10 | g0118, g1067, g2249, g2390, g2414, g2540, g2992, g3229, g3409, g3600 |
| 2 | Model/code or definitional join | 9 | g1067, g2249, g2390, g2414, g2499, g2540, g3409, g3568, g3600 |
| 3 | Source/read join | 3 | g1067, g2992, g3409 |
| 4 | Ledger provenance unavailable | 3 | g0099, g1594, g3925 |
| 5 | Actual mathematical falsehood | 1 | g2992 |

The other **122** records state no intrinsic micro-proof residual. Most are candidate proofs waiting
for independent review. They are not strict until that review and fresh coordinator checks pass.

## Feature ranking

1. **Integer, rational and symbolic-discrete language: six records.** g0118 needs integers,
   divisibility and descent; g2992 and g3600 need rational membership; g2390 needs whole lengths or
   strings; g3229 and g2414 need a symbolic whole-number exponent or an accepted recurrence encoding.
2. **Finite sets and arbitrary finite domains: three records.** g1067 needs cardinality induction and
   a least member of a finite nonempty set. g2540 needs finite-set cardinality and product-set
   extensionality. g2249 only checks bounded witness sets and domains, so its universal statement is
   not covered.
3. **Irrational-only `given` witnesses: one record.** g3409 has antecedents whose only real solutions
   involve `sqrt(5)`. The current `given` witness search refuses them before the algebraic proof.

No current residual names A06, A15, or wave–integral composition. Those three rule tracks must not
be reprioritized from this tally. Finite-set/cardinality support has the clearest repeated new demand,
but integer/rational/discrete support is the larger family if designed as one coherent language
feature. Any new rule needs certificates, tests, an ADR, independent soundness review, and a chemlean
PR; no canonical leaf may depend on it before merge.

## Real mathematical finding

g2992 is not merely inexpressible. Its ledger row R7-E10 has the wrong sign: with positive
`c_ij = G m_i m_j/q_ij`, energy is `T - sum c_ij r_ij`, not `T + sum c_ij r_ij`. The draft proves the
signed correction. The downstream rational-span conclusion is unaffected, but the literal row is
refuted. The remaining rational-membership clause is still a chemlean language gap.

## Interpretation

The present evidence does not justify another broad shard. First finish independent review of the
122 apparently clean candidates. Then choose a chemlean feature from the residual counts above. A
finite-set rule alone would not address the larger integer/rational/discrete family, and neither
feature repairs the false R7-E10 sign or missing ledger provenance.
