# Independent review: angle arc interface

Status: **gap; not strictly closed**. This file records a fresh review, not a proof.
The reviewer read the interface, its three r3 dependencies, h41's chart, and note 183.
No source paper was used. The interface author was still running when this was written.

## Checks actually run

From `worktrees/h-polar-leaves`:

```sh
uv run chemlean three_bodies/leaves/h4-k1-data-angle-arc-interface.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k1-data-angle-arc-interface.chem.py
```

Both exited 0 and reported `ok (7 theorems)`; `--sorries` listed none.
The exact rational identity `C_F sigma_F = 1/100` was confirmed.

## Sound points checked independently

- The forward theta cancellation holds. The apparent linear term is quadratic because
  `m0 . mu = -|mu|^2/2`; there is no `d^(-1/2)` loss.
- The reversed-inclusion refutation is valid. A fixed chart polydisc cannot lie in the
  shrinking `R_(sigma_F d)`. Downstream consumers must use direction (I), not that inclusion.
- The contract algebra in (14)/(15) agrees with note 183.
- No circular dependency was found among the interface and its r3 dependencies.

## Repairs required

1. **Define `sigma_D`.** In the interface, (18)-(20) use an undefined `sigma_D`.
   Identify it explicitly with the `sigma` of
   `r3-k1-data-d-free-induction-constants`, and show that `T_(sigma_D/2)` is verbatim
   that theorem's domain. At present landing in the exact required tube is a hand join.
2. **Remove symbol collisions.** Add a symbol table or rename overloaded `A`, `B`, `v`,
   `tau`, `E`, `F`, and `K`. In particular h41's `theta` is the `(f,g)`-frame angle
   `theta_c`, not true anomaly. Note 183's secular `tau` is a different variable.
3. **Derive the circular-orbit Jacobian.** The full 6 by 6 nonsingularity and sphere block
   are asserted. The program checks a displayed 4 by 4 linear map, not the derivative of
   the actual chart `(K)`. Supply the derivation or retain a named open join.
4. **Correct the omega interval.** For `a in [7/10,13/10]` and `omega=a^(-3/2)`, the range
   is approximately `[0.6747,1.7075]`, not `1.07 < omega < 1.35`. The no-small-divisor
   conclusion survives.
5. **Align program docstrings with checks.** `the_inner_kepler_identities_are_polynomial`
   does not substitute `(K)` or prove `q.q=r^2` and `u.u=2/r-1/a`. Strengthen the program
   to check the actual `(K)` and `(L)` substitutions and, if feasible, a second rational
   instantiation. Otherwise narrow the docstring only, never the parent theorem.
6. **List the remaining hand joins.** These include `C_ev`, `C_T`, `C_w`, `C_r`, `C_Y`,
   `C_V`, and the IFT, flow, and slice steps. Several were spot-checked and found
   conservative, but they are not machine-checked. Strict closure requires each join to
   be discharged or honestly retained as open.

The smallest immediate repair is items 1, 2, 4, and 5, followed by the actual Jacobian
derivation and a complete accounting of item 6. Chemlean passing alone is not strict closure.
