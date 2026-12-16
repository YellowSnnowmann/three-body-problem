# h5-mech-k3-k7-spin-rate: s' = q x T, the differentiated angular momentum

Mechanises the elementary K3/K7 spin-rate obligation: the out-of-plane component of
`q x T` is the derivative of `s = q x u`. It supplies the hand step J5 / eq (15) of
[h4-k7-clock-element-tube.md](h4-k7-clock-element-tube.md), whose program
[h4-k7-clock-element-tube.totum.py](h4-k7-clock-element-tube.totum.py) checked only the
triple-product algebra and not the derivative. No `h5` file and no K7-D row stated
`s' = q x T` before this one: K7-D04 in
[h5-k7-direct-derivative-identities.totum.py](h5-k7-direct-derivative-identities.totum.py)
computed `b'` (which contains `s` as a name) but never differentiated `s` itself.

**Status: proved.** The program
[h5-mech-k3-k7-spin-rate.totum.py](h5-mech-k3-k7-spin-rate.totum.py) checks 4 theorems
with no `sorry`; `--sorries` lists nothing. Each theorem is an exact derivative
identity under the declared rates, checked as a rational identity by `show`; no float
appears, no axiom is added, no claim is weakened.

## Statement

Plane. Let `q = (q1, q2)`, `u = (u1, u2)`, `T = (T1, T2)`, `s = q1 u2 - q2 u1`, and
`r = sqrt(q1^2 + q2^2) > 0`. Under the declared rates

    q_i' = u_i,        u_i' = -q_i / r^3 + T_i,

the rate of `s` is

    s' = q1 T2 - q2 T1 = (q x T)_3,                                 (15)

the out-of-plane component of `q x T`.

Space. Let `s = (s1, s2, s3) = q x u`, so `s1 = q2 u3 - q3 u2`,
`s2 = q3 u1 - q1 u3`, `s3 = q1 u2 - q2 u1`, with `r = sqrt(q1^2 + q2^2 + q3^2) > 0`
and the same rates componentwise. Then

    s1' = q2 T3 - q3 T2,   s2' = q3 T1 - q1 T3,   s3' = q1 T2 - q2 T1,

i.e. `s' = q x T`.

## Proof

The derivative is the product rule on `s = q1 u2 - q2 u1`:

    s' = q1' u2 + q1 u2' - q2' u1 - q2 u1'.

Substitute the rates:

    s' = u1 u2 + q1 (-q2/r^3 + T2) - u2 u1 - q2 (-q1/r^3 + T1).

Two cancellations, both exact and both symbolic:

1. **The `u x u` term.** `q1' u2 - q2' u1 = u1 u2 - u2 u1 = 0`.
2. **The Kepler term.** `q1 (-q2/r^3) - q2 (-q1/r^3) = -q1 q2/r^3 + q1 q2/r^3 = 0`.

What remains is `q1 T2 - q2 T1`. The space proof is the same product rule in each
component: for `s1 = q2 u3 - q3 u2` the `u x u` part `u2 u3 - u3 u2` and the Kepler
part `-q2 q3/r^3 + q3 q2/r^3` both vanish, leaving `q2 T3 - q3 T2`; the other two
components are identical up to the cyclic relabelling `1 -> 2 -> 3`.

Nothing in this argument uses the value of `r` beyond `r > 0` (so that `r^3 != 0`
and `r` is differentiable); the Kepler terms cancel before `r` is evaluated. The
derivative of `r = sqrt(q1^2 + q2^2 [+ q3^2])` is taken by the checker's root rule;
it never needs to be written out, because both Kepler terms carry the same `1/r^3`
and cancel.

## What the program checks

| theorem | exact statement |
|---|---|
| `k3_plane_spin_rate_is_q_cross_T` | `s = q1 u2 - q2 u1`, `q_i' = u_i`, `u_i' = -q_i/r^3 + T_i`, `r > 0` => `change(s, rates) == q1 T2 - q2 T1` |
| `k3_space_spin_rate_first_component` | `s1 = q2 u3 - q3 u2`, same rates in 3D => `change(s1, rates) == q2 T3 - q3 T2` |
| `k3_space_spin_rate_second_component` | `s2 = q3 u1 - q1 u3`, same rates => `change(s2, rates) == q3 T1 - q1 T3` |
| `k3_space_spin_rate_third_component` | `s3 = q1 u2 - q2 u1`, same rates => `change(s3, rates) == q1 T2 - q2 T1` |

Each `show` is the full chain rule: the checker differentiates the products, the
Kepler terms `-q_i/r^3` and the root inside `r`, then checks that the result equals
the displayed `q x T` component as a rational function of the six (or nine) unknowns.
The theorem is not vacuous: it holds for every assignment with `r > 0`, and the
declared rates are exactly those of the leaf hypothesis. A negative check (not in the
program) confirms this: replacing `u_i'` by `-q_i/r^3` alone, dropping `T`, makes
`change(s, rates) == q1 T2 - q2 T1` false, as it must.

## What is joined by reading

* **The declared rates are the physics.** `q' = u` and `u' = -q/r^3 + T` are leaf
  hypothesis H3', Newton's law in the pair frame. This file checks the derivative
  identity conditional on those rates; it does not derive Newton's law from the
  three-body equations. This is the same join K7-D01..D04 make in
  [h5-k7-direct-derivative-identities.totum.py](h5-k7-direct-derivative-identities.totum.py).
* **`r > 0` is the collision-free hypothesis** of the leaf; it makes `1/r^3` and
  `sqrt` differentiable and nonzero-denominatored. No case is dropped: the identity is
  stated for every state with `r > 0`.
* **The plane identity and the space identity are checked independently.** The plane
  `s` is the third component of `q x u` for `q3 = u3 = T3 = 0`; no reading links
  them as a premise, since both are checked here.
* **No other file is a premise.** The triple-product identities already checked in
  [h4-k7-clock-element-tube.totum.py](h4-k7-clock-element-tube.totum.py) are not needed:
  this is a derivative, not a product identity, and `change` supplies it directly.

No paper, note or sibling leaf is a premise. There is no join that only reading
supplies beyond the declared-rate hypothesis named above.

## Check results

Run from `worktrees/h-polar-leaves`:

```sh
uv run totum three_bodies/leaves/h5-mech-k3-k7-spin-rate.totum.py
uv run totum --sorries three_bodies/leaves/h5-mech-k3-k7-spin-rate.totum.py
uv run ruff check three_bodies/leaves/h5-mech-k3-k7-spin-rate.totum.py
uv run ruff format --check three_bodies/leaves/h5-mech-k3-k7-spin-rate.totum.py
```

Output: `ok (4 theorems; resting 4 on assumptions)`; `--sorries` lists nothing;
`ruff check` and `ruff format --check` pass. "On assumptions" means the theorems use
`given` (`r > 0`), which is the statement's hypothesis, not a hidden step.

## Sources

* [h4-k7-clock-element-tube.md](h4-k7-clock-element-tube.md), section 5, step J5 /
  eq (15) — read. The hand argument this leaf mechanises, and the source of the old
  gap.
* [h4-k7-clock-element-tube.totum.py](h4-k7-clock-element-tube.totum.py) — read. Checks
  the triple-product identities behind the element rates but not their derivatives.
* [h5-k7-direct-derivative-identities.totum.py](h5-k7-direct-derivative-identities.totum.py)
  — read. The K7-D04 pattern (`change` + `show` for a componentwise derivative
  identity) followed here; the rates are the same declared rates.
* [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md) — read. Records the reclassification of
  the derivative rows as checkable by `change` + `show`, with the declared-rate join.

No paper is used. Nothing here rests on an unread source.
