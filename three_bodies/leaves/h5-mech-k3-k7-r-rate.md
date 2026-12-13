# H5 mechanical leaf k3/K7: the radial rate r' = (q.u)/r, derived

Leaf of [LEAF_B.md](../../LEAF_B.md), mechanical pass on the K3/K7 clock chain. Closes the
obligation that the radial rate `r' = (q.u)/r` used by
[h4-k7-clock-first-exit-gapfree.chem.py](h4-k7-clock-first-exit-gapfree.chem.py)
(`clock_rate_is_minus_two_u_dot_T`, `rates += [(r, s/r)]`) and listed as `r' = y/r` in the
h5-D09 chain (row K7-D02, "the declared radial rate", in
[K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md)). Companion program:
[h5-mech-k3-k7-r-rate.chem.py](h5-mech-k3-k7-r-rate.chem.py), which passes `chemlean`,
`chemlean --no-sorry` and `chemlean --sorries` with no sorry (3 theorems, each resting only
on its stated `given` hypothesis).

## 1. The obligation

Let `q = (q1, q2)` in the plane, or `q = (q1, q2, q3)` in space, with the declared rates
`qi' = ui`. Put

    r = |q| = sqrt(q1^2 + q2^2)                  (plane),
    r = |q| = sqrt(q1^2 + q2^2 + q3^2)           (space),
    y = q.u = q1 u1 + q2 u2 (+ q3 u3)            (space).

Then the obligation is exactly

    (plane)  q1' = u1, q2' = u2, r > 0   =>   r' = (q1 u1 + q2 u2)/r = y/r,
    (space)  qi' = ui, r > 0             =>   r' = (q.u)/r = y/r.

This is what the old gap declared and never derived: `r' = y/r` was passed as a rate, not
computed from `r = |q|`. Here it is computed, by the chain rule.

## 2. Statement of what is proved

- **Plane, exactly, by the program.** `plane_radial_rate_is_y_over_r` checks
  `change(r, [(q1,u1),(q2,u2)]) == y/r` as an exact rational identity, with
  `r = sqrt(q1^2+q2^2)` and `y = q1 u1 + q2 u2`.
- **Space, exactly, by the program.** `space_radial_rate_is_y_over_r` checks
  `change(r, [(q1,u1),(q2,u2),(q3,u3)]) == y/r` with `r = sqrt(q1^2+q2^2+q3^2)` and
  `y = q1 u1 + q2 u2 + q3 u3`.
- **The root rule named, exactly, by the program.** `root_rule_gives_the_radial_rate` checks
  the intermediate step on its own: with `p = q1^2+q2^2`, `r^2 = p`, `r > 0` and
  `p' = 2(q1 u1 + q2 u2)`, `p'/(2r) = (q1 u1 + q2 u2)/r`.

Status: **closed exactly.** No case is dropped, no bound is widened, and no `sorry`
appears. The only `given` hypotheses are `r > 0` (i.e. `q` is not the origin), which the
root rule and the division by `r` both need, and the definitional equations of the helper
theorem.

## 3. Proof

### 3.1 The chain rule and the root rule

chemlean's `change(formula, rates)` is the exact chain rule over declared rates
(`src/chemlean/prover.py`, `Unknown.change`): it sums, over each name in the formula, the
partial of the formula in that name times the name's rate. When the name is a root `r` of
`p`, with `r^2 = p`, the chain rule gives

    (sqrt(p))' = p' / (2 sqrt(p)) = p' / (2 r).

That is the trusted root rule, applied by the checker; it is not a hand step.

### 3.2 The plane case

With `r = sqrt(q1^2 + q2^2)` and `r^2 = q1^2 + q2^2`, the rate of the square is

    (q1^2 + q2^2)' = 2 q1 q1' + 2 q2 q2' = 2 q1 u1 + 2 q2 u2.

The root rule then gives

    r' = (2 q1 u1 + 2 q2 u2) / (2 r) = (q1 u1 + q2 u2) / r = y / r.

The program computes `change(r, [(q1,u1),(q2,u2)])` (which performs exactly the two
displayed lines) and checks it equals `y/r` as a rational identity. The cancellation of the
common factor `2` is exact arithmetic.

### 3.3 The space case

The same computation in three components:

    (q1^2+q2^2+q3^2)' = 2 q1 u1 + 2 q2 u2 + 2 q3 u3,
    r' = (2 q1 u1 + 2 q2 u2 + 2 q3 u3)/(2 r) = (q1 u1 + q2 u2 + q3 u3)/r = q.u / r.

Again `change(r, ...) == y/r` is checked exactly by the program.

### 3.4 The named root-rule step

`root_rule_gives_the_radial_rate` isolates the middle line. `change(q1^2+q2^2, rates)` is
`2(q1 u1+q2 u2)`; dividing by `2r` gives `(q1 u1+q2 u2)/r`. Under `r^2 = p` and `r > 0` this
is the formula the two main theorems use, and the program checks it directly.

## 4. Joins made by reading

None beyond the stated hypothesis.

- The hypothesis `qi' = ui` **is** the rate list passed to `change`; it is not a join, it is
  the antecedent of the implication, and the program declares it in `rates`.
- The definition `r = |q|` **is** written in the program as `r = sqrt(q1^2+q2^2)` (or the
  three-component sum). Both sides of the implication are formulas in the same unknowns
  `q1, q2, u1, u2`, so the whole implication is one derivative identity and nothing is read.
- `r > 0` is stated as the `given` guard. It is the hypothesis that the pair offset is not
  zero. It is required because the root rule writes `(sqrt p)' = p'/(2 sqrt p)` and the
  conclusion divides by `r`; both need the root to have a value.

There is no remaining hand join between the hypothesis and the conclusion.

## 5. Dependencies

- Declared rate `q' = u` (H3'): **used** as the rate list. It is the stated hypothesis, not a
  new assumption.
- Nothing else. No Newton law, no integral, no inequality, no arithmetic constant is used.
  The parent rows that consume this rate (`h4-k7-clock-first-exit-gapfree`, the h5-D09
  chain) can now take `r' = q.u/r` as derived rather than declared.

## 6. Sources

- [h4-k7-clock-first-exit-gapfree.chem.py](h4-k7-clock-first-exit-gapfree.chem.py), in
  particular `clock_rate_is_minus_two_u_dot_T`: **read** (this is where `rates += [(r, s/r)]`
  declares the rate).
- [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md), row K7-D02 and the h5-D09 rate list: **read**.
- chemlean `docs/specs/language.md`, the `change` and `sqrt` rows and the root bound
  discussion: **read**.
- chemlean `src/chemlean/prover.py`, `Unknown.change` and `Unknown.square_root`, and
  `src/chemlean/certificates.py`, `_change`: **read** (confirms the root rule is
  `p'/(2r)` and is applied by the checker).

No other source was read, and no source is merely quoted. Every number in the program is
exact; no float appears; the program states no `sorry`.
