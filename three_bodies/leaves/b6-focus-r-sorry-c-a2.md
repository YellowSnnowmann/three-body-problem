# b6-focus-r-sorry-c-a2: sorry C, the equal-mass circular order

Serves the child **sorry C** of node R, named in
[b4-x-integration-r-node](b4-x-integration-r-node.md) section 5 and
[r2-g6-r-circular-sorryC-equal-mass-all-orders](r2-g6-r-circular-sorryC-equal-mass-all-orders.md).
Independent attempt 2/3. Kind: consolidation of a finite-order averaging proof plus an
adversarial check of the all-order form.

Program: [b6-focus-r-sorry-c-a2.chem.py](b6-focus-r-sorry-c-a2.chem.py).
`uv run chemlean` prints `ok (13 theorems; resting 4 on assumptions)`; `--sorries` lists
nothing.

**Status: proved-conditional for the order; the literal all-order pointwise form is not
proved and is separated below as a precise blocker.** The order that node R uses,
`e(R) = mu3 (a/R)^3 |g| (1 + O(R^-3/2))` with `4 sqrt2/3 <= |g| <= 3`, is proved in the
plane on the outer inputs (O1) to (O6) and the hand analysis of the sorry-A leaf. The
all-order reading "`E = Z0 + O(R^-M)` for every `M`" is stronger than that proof. The
proof supplies exactly `E = Z0 + O(R^-9/2)`, and its bookkeeping has a genuine `R^-9/2`
order (not shown to vanish); no step in the reduction removes it. The all-order
**fast mean** is a different statement (S3 below); it is the averaging theorem N1, and
it is not needed for node R.

`strict_closed = false`: this file is not a strict proof. It rests on the outer inputs
(O1) to (O6), on the planarity of the child, and on hand inequalities that live in the
sorry-A leaf. Those are named in sections 1 and 5. No new `sorry` is introduced.

## 0. The child, its three readings, and the verdict

Setting of the child, as in r6 section 6.1: planar, `m1 = m2`, `d = (m2 - m1)/m = 0`,
the inner orbit tends to a circle (`E -> 0`, `a -> a_inf`), and the outer orbit tends to
the parabolic escape (`R -> infinity`, `R' -> 0`). `mu3 = m3/m`, `n = sqrt(kappa/a_inf^3)`.
`Z0` is the leading quadrupole oscillation

    Z0 = mu3 (a_inf/R)^3 [ -(1/2) e^(i phi) + (9/4) e^(2 i theta - i phi)
                          + (1/4) e^(3 i phi - 2 i theta) ] = mu3 (a_inf/R)^3 g(phi - theta) e^(i theta),

with `g(u) = -(1/2)e^(iu) + (9/4)e^(-iu) + (1/4)e^(3iu)`.

Three statements are in play. They are not the same.

* **S1, all-order pointwise.** For every `M`, `E(t) = Z0(t) + O(R^-M)`. This is the
  sentence "for every `M`, `E(t) = E_osc(t) + O(R^-M)`" of the sorry-C leaf, read with
  `E_osc = Z0` (the fixed leading oscillation).
* **S2, the order.** `E(t) = Z0(t) + O(R^-9/2)`, hence
  `e(R) = mu3 (a_inf/R)^3 |g(phi - theta)| (1 + O(R^-3/2))`, with
  `4 sqrt2/3 <= |g| <= 3`. This is the "equal-mass circular order" that node R uses
  (props. 5.1 and 5.2 of the parent).
* **S3, all-order fast mean.** The mean of `E` over the inner phase is `O(R^-M)` for
  every `M`: "the mean eccentricity vector stays zero beyond every finite order".

**Verdict.**

| Statement | Verdict | Where |
| --- | --- | --- |
| S2, the order | **proved-conditional** on (O1)-(O6), planar | sections 1 and 2 |
| S1, pointwise all orders with `E_osc = Z0` | **not proved**; the proof gives only `R^-9/2`, and an `R^-9/2` order is present but not shown to vanish | section 3 |
| S3, fast mean all orders | **open**, exactly the averaging theorem N1; not needed for S2 | section 3 |

The reduction of the sorry-C leaf was "N1 plus N2". The conclusion here is that
**neither N1 nor N2 is needed for S2**. The finite-order theorem of the sorry-A leaf,
restricted to `d = 0`, proves S2 directly. N1 is the exact blocker for S3. N2's
all-order composition does not follow, because the oscillating part beyond `Z0` is only
known to be `R^-9/2`, not `O(R^-M)`.

## 1. The exact algebra, and every equality case

The program checks all of this independently.

**Z0 and its derivative.** `d Z0/d phi` equals the quadrupole series (3.1) of r6, and
`Z0` has no `z^0` term, so it is the zero-mean antiderivative. In Laurent form
(`z = e^(iu)`), with `w` the outer phase,

    |g|^2 = 17/4 - (5/2) x + (9/4) x^2,    x = cos 2u.      (1.1)

**Range and equality cases.** The quadratic is convex. Its vertex is
`x = (5/2)/(2 * 9/4) = 5/9`, which lies strictly inside `[-1, 1]`, and
`value(5/9) = (9/4)(5/9 - 5/9)^2 + 32/9 = 32/9`. On the ends,
`value(-1) = 9` and `value(1) = 4`. So

    min |g|^2 = 32/9  (attained at cos 2u = 5/9),    max |g|^2 = 9  (attained at cos 2u = -1).

Both ends of `[4 sqrt2/3, 3]` are attained. The old constant `3/2` has
`(3/2)^2 = 9/4 < 32/9`, so it is valid and not sharp. The minimum is strictly positive:
`|g| >= 4 sqrt2/3 > 0`, so no relative bound below divides by zero.

The program checks the completed square, the vertex, `5/9 in [-1,1]`, both endpoint
values, and `32/9 > 9/4 > 0` exactly. These are the "every equality" cases of the range.

## 2. The order S2, and why N1 and N2 are not needed

**Theorem (S2).** Under the planar equal-mass hypotheses and the outer inputs (O1) to
(O6) of the sorry-A and sorry-B leaves, for `R` large

    E = Z0 + O(R^-9/2),      so      e(R) = mu3 (a_inf/R)^3 |g| (1 + O(R^-3/2)),
                                     4 sqrt2/3 <= |g| <= 3.      (2.1)

**Proof chain.** This is the `d = 0` case of Theorem A of the sorry-A leaf, section 7.1.
The steps are these.

1. **A priori bound.** Section 6 (Step 1) of the sorry-A leaf gives a backward
   Gronwall bound. At `d = 0` the octupole mean `M_oct` vanishes and the ledger `g(t)` is
   `<= g_1 R^-3` (the `Z0` size `3 mu3 R^-3` plus the small `Z1, Z2, Z3`). The
   reversed-time Gronwall then gives `|E| <= 2 g_1 R^-3`. This is the only step that
   uses Gronwall. The equality case of the closure is harmless:
   `M_sup <= theta M_sup + b` with `theta <= 1/2` gives `M_sup <= 2b` at
   `theta = 1/2`.
2. **The remainder identity.** Let `Ztot = Z0 + Z1 + Z2 + Z3` and `Et = E - Ztot`.
   Equation (5.1) of the sorry-A leaf is exact:

       Et' = M_oct + rest - d(Z1 + Z2 + Z3)/dt,
       rest = sum_{j=1}^3 (Phi_j - Phi_j^0) + Phi_{>3}
              - delta [ Phi_1^0 + Phi_2^{0,osc} + Phi_3^0 - dZ0/dt ].

   Because `Et -> 0` (`E -> 0` and `Ztot -> 0`), `Et = -int_t^inf Et' ds`. The total
   derivative `d(Z1+Z2+Z3)/dt` integrates exactly to `-(Z1+Z2+Z3)(t)`, so those terms
   cancel against `Ztot`. With `M_oct = 0`,

       E = Z0 - int_t^inf rest ds.      (2.2)

   This is the sharp form. The auxiliary `Z1` does **not** appear in the physical
   remainder: it cancels identically in (2.2).
3. **Size of `rest`.** Insert the a priori `|E| <= 2 g_1 R^-3` and `eta = O(R^-3)` from
   (O5). Then `eps = |E| + |eta| = O(R^-3)`. The Lipschitz bound (3.1) of the sorry-A
   leaf gives `sum_{j=1}^3 (Phi_j - Phi_j^0) = O(R^-6)`; the phase-speed bound gives
   `delta = O(R^-3)`, and the bracket is dominated by `Phi_1^0 = O(R^-3)`, so the
   `delta` term is `O(R^-6)`; and the Taylor remainder gives `Phi_{>3} = O(R^-6)`.
   Hence `|rest| <= C R^-6` for a finite `C`. (Parity actually lowers the leading
   `Phi_{>3}` to degree 5, `R^-7`, but the crude `R^-6` already suffices.)
4. **Tail integral.** The clock (2.1) of the sorry-A leaf gives
   `int_t^inf R^-m ds <= J_m R^-(m-3/2)` with `m = 6`, so
   `int_t^inf |rest| ds <= C J_6 R^-9/2`. By (2.2), `E - Z0 = O(R^-9/2)`.
5. **The rate.** `|Z0| = mu3 (a_inf/R)^3 |g|` and `|g| >= 4 sqrt2/3`. The reverse
   triangle inequality gives

       |Z0| - O(R^-9/2) <= e(R) <= |Z0| + O(R^-9/2),

   and dividing by `|Z0|` uses `|g| >= 4 sqrt2/3 > 0`. This is (2.1). The relative
   error is `R^-9/2 / R^-3 = R^-3/2`, the exact exponent difference
   `9/2 - 3 = 3/2` (program).

**What this does and does not use.** It uses the outer inputs (O1) to (O6), the exact
quadrupole series, the transformed equation (5.1), and the hand inequalities of sections
3 to 6 of the sorry-A leaf. It does **not** use N1 or N2. The `a` of the parent is
`a_inf` here; `a(t) - a_inf = O(R^-3)` by (O5) is inside `rest` and changes the rate by
relative `O(R^-3)`, inside `O(R^-3/2)`.

## 3. The all-order forms, and the exact residual

### 3.1 S1, pointwise, is not proved

The proof above gives `E = Z0 + O(R^-9/2)`. It gives no bound `O(R^-M)` for `M > 9/2`.
The all-order claim is not a consequence of the finite-order theorem, and the reduction's
N1/N2 route does not supply it either (section 3.3). The bookkeeping has a real `R^-9/2`
order in two places, neither shown to vanish, so there is no gap that can be pushed to
all orders for free:

* The second-order auxiliary term `Z1` has a nonzero first harmonic. With
  `c = mu3 R^-3` and `nu = c'/c = -3 R'/R`, its `(k, m) = (1, 0)` coefficient is

      Z1_(1,0) = (i/1) * (-1/2) * c * nu = -(i/2) c nu = i (3/2) mu3 R' R^-4.      (3.1)

  It is pure imaginary, independent of `Omega`, and nonzero because `mu3 > 0` and
  `R' > 0` (O1). Its modulus is `(3/2) mu3 R' R^-4 = O(R^-9/2)`. The program checks
  (3.1) exactly, on the sign `sigma = +-1` and on `Omega = 0`.
* In the physical remainder (2.2), `Z1` cancels. The `R^-9/2` term there is
  `-int rest`, whose size is `R^-9/2`. Its nonvanishing is not proved here. The float
  evidence recorded in the sorry-A leaf (section 8) shows `R^(9/2)|E - Z0|` roughly
  constant, but a float run is a guess and not a proof.

So the honest verdict is: S1 is **not proved**, and the proof does not reach it. This
is a precise blocker, not a refutation. It is also harmless for node R, which needs S2.

### 3.2 S3, the fast mean, is exactly N1

S3 says the inner-phase mean of `E` is `O(R^-M)` for every `M`. The sorry-C leaf's
section 3 derives this from the formal normal form `F_N(0) = 0` plus the backward
Gronwall. That argument is sound **conditional on N1** (and on the near-identity
composition of N2).

* **N1 (the blocker).** For every `N` there is an equivariant near-identity change of
  variables and a normal form with `F_N(0) = 0`, `|dF_N/dE~| <= C R^-3`, and remainder
  `|r_N| <= C_N t^-(2+N)` along the orbit. The frequencies are `n`, `n - 2 Omega`,
  `3n - 2 Omega`; since `Omega -> 0` (O2), they stay at least `n/2` from zero, so there
  is no fast resonance. The slow data are asymptotic in `t^(-1/3)` (the outer orbit:
  sorry B). This is standard non-resonant averaging, but no line of it is written in the
  repo.
* Given N1, the backward Gronwall gives `E~ = O(t^-(1+N))` for each `N`, hence
  `E~ = O(R^-M)` for each fixed `M` after choosing `N`. This is S3 for the normal-form
  variable, and it is what the sorry-C leaf actually proves conditional on N1.
* S3 is **not** S1. A term of size `R^-9/2` oscillating in the fast phase has zero
  fast mean and is not `O(R^-M)`. So S3 does not imply S1, and proving N1 would not
  close S1 either.

### 3.3 N2's all-order composition is not valid as stated

N2 says `E = E~ + (oscillating part)` with the first-order part equal to `Z0` up to
relative `O(R^-3/2)`. To conclude S1 from `E~ = O(R^-M)` one would need the entire
oscillating part beyond `Z0` to be `O(R^-M)`. The proof supplies only `R^-9/2`: the
auxiliary expansion has a nonzero `R^-9/2` term (3.1), and the physical `R^-9/2` term
`-int rest` is not shown to vanish. The correct composition is the finite one, (2.2):
`E = Z0 + O(R^-9/2)`. Thus N2, read as an all-order statement, is the gap; read at
finite order it is true and is what is used.

**Resolution of the residual "close N1/N2 completely".** The residual cannot be closed
as an all-order theorem with the current ingredients, and it need not be. The child's
content is S2; S2 is closed by the finite-order route above. N1 is the honest open
statement behind S3, and N2's all-order form does not follow. Nothing in S2
depends on either.

## 4. Adversarial search, and the degenerate cases

The strategy was a counterexample search first. No counterexample to S2 exists in the
plane under (O1) to (O6): S2 is a theorem there. The possible failure modes were
checked one by one.

* **Fast resonance.** The three frequencies are `n`, `n - 2 Omega`, `3n - 2 Omega`.
  Since `Omega = O(R^-2) -> 0` (O2), all three are `>= n/2` in modulus for large `R`.
  No denominator degenerates. The `Omega = 0` case is a subcase, not a resonance.
* **The two signs `sigma = +-1`.** `Z0` is the same for both signs (the `sigma` of the
  forced oscillation drops out). Every `Z1` coefficient carries one factor `sigma`, so
  the other sign flips the sign and not the modulus, and (3.1) stays nonzero. The
  program checks this.
* **Radial outer data (`Omega = 0`).** (3.1) depends only on `nu = -3R'/R`, which is
  nonzero because `R' > 0`. The `R^-9/2` term (3.1) survives. The program checks that the
  `(1,0)` coefficient is the same for every `Omega`.
* **`R' = 0`.** This is the positive-speed escape or a turning point; it is outside the
  child. (O1) gives `R' > 0` eventually for the zero-speed parabolic escape, and the
  parent excludes positive-speed escapes (F2).
* **`mu3 = 0`.** No third body; not a case of the child.
* **`E = 0` exactly at finite `R`.** Ruled out for large `R`: `e(R) >= (4 sqrt2/3 -
  o(1)) mu3 (a_inf/R)^3 > 0`. So the phase `phi` stays defined and `E = 0` is not a
  degenerate case of the leading order.
* **`|g| = 0`.** Impossible, since `|g|^2 >= 32/9 > 0`. The relative error is well
  defined. The minimum is attained only at `cos 2u = 5/9`; the maximum only at
  `cos 2u = -1`; both are admissible.
* **`d != 0`.** The child is `d = 0`. The proof uses `d = 0` exactly: the octupole mean
  `M_oct` and `Phi_2` vanish, and `g(t) <= g_1 R^-3`. At `d != 0` the same ledger gives
  `R^-5/2`, not `R^-3` (r6 section 5). This is a check that the argument does not prove
  too much.
* **The `theta` hypothesis.** The sorry-A leaf's section 0.2 shows that
  `theta = theta_inf + O(R^-1/2)` alone is too weak: a spurious fast angle component
  can make the `R^-3` term non-oscillating. The theorem needs the derivative bound
  (O4). This is an actual hypothesis of S2, not a convenience.
* **Spatial case.** Not covered. In space the inner plane moves at `O(R^-3/2)` and the
  quadrupole torque at `E = 0` is not zero. The child is stated planar (r6 section
  6.1), so this is a residual of the spatial extension, not of S2.
* **All-order pointwise.** No counterexample is constructed. The finite-order proof
  does not reach it, and the auxiliary `R^-9/2` term (3.1) shows the expansion does not
  terminate at `Z0` in the auxiliary series. See 3.1.

## 5. What is shown, what is joined, and the checks

**Exact, in the program (13 theorems, no `sorry`).**

1. `Z0` is the zero-mean antiderivative of the quadrupole series.
2. The identity `|g|^2 = 17/4 - (5/2)x + (9/4)x^2`.
3. The minimum `32/9` is at `x = 5/9`, inside `[-1,1]`, with the completed square; the
   maximum `9` is at `x = -1`, and `4 < 9`.
4. The first harmonic of `Z1` is pure imaginary, independent of `Omega`, and equals
   `-(i/2)c nu = i (3/2) mu3 R' R^-4`, nonzero, of modulus `O(R^-9/2)`.
5. The other `Z1` coefficients have the listed slow rates. Every `nu` part is at
   `R^-9/2`; the `Omega` parts of the `(-1,2)` and `(3,-2)` coefficients are `R^-5`,
   smaller. So the `(1,0)` `R^-9/2` part is purely `nu` and survives `Omega = 0`.
6. The order arithmetic `3 + 3/2 = 9/2`, `9/2 - 3 = 3/2`, and the boundary: for every
   `M > 9/2`, `R^-9/2` is not `O(R^-M)`; no fixed exponent is beyond every `M`.
7. The minimum is strictly positive, so the relative bound divides; `32/9 > 9/4 > 0`.
8. `sigma = +-1` flips the `Z1` sign, not its modulus.
9. `Omega = 0` keeps the first harmonic nonzero.
10. `R' > 0` and `mu3 > 0` make the first harmonic strictly nonzero.

**Joined by reading, not checked by any program (no new sorry).**

* **J1.** r6's identities (1.1), (3.1), (3.2), and the zero mean of the degree-3 force
  at `E = 0` (r6 sections 2 to 4.3).
* **J2.** The outer inputs (O1) to (O6): r1 and
  [r2-g6-r-circular-sorryB-parabolic-outer-orbit](r2-g6-r-circular-sorryB-parabolic-outer-orbit.md),
  read in full. In particular (O1) `R' > 0` and `R v^2 = 2K(1 + O(1/R))`, (O2)
  `Omega = h_o/R^2`, `|h_o| <= H`, (O4) the derivative bound on `Omega`, (O5)
  `a_in/a_inf - 1 = O(R^-3)`, (O6) `|E| = O(R^-3/2)`.
* **J3.** The transformed equation (5.1) of the sorry-A leaf, and its hand
  inequalities and integrals (sections 3 to 6 there), including the two-step Gronwall
  and the clock `int R^-m <= J_m R^-(m-3/2)`. This is the analytic content of S2; I
  read it and re-use it, I do not rewrite it.
* **J4.** Planarity of the child, and units (`kappa = a_inf = 1` in the sorry-A leaf,
  restored by dimension).
* **J5.** The float evidence of the sorry-A leaf section 8 is quoted only as a guess
  for the nonvanishing of the `R^-9/2` term; nothing rests on it.

**Not shown, and not claimed.** That S1 holds; that the `R^-9/2` physical remainder is
nonzero; that N1 holds; that S3 holds beyond what N1 would give; the spatial case; any
statement about a specific orbit beyond the conditional (O1) to (O6). No float is used
as proof.

**Checks run.**

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run ruff check three_bodies/leaves/b6-focus-r-sorry-c-a2.chem.py        # All checks passed!
uv run ruff format --check three_bodies/leaves/b6-focus-r-sorry-c-a2.chem.py  # already formatted
uv run chemlean three_bodies/leaves/b6-focus-r-sorry-c-a2.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-r-sorry-c-a2.chem.py
```

Recorded exactly: `uv run chemlean` prints `ok (13 theorems; resting 4 on assumptions)`,
no error; `--sorries` lists nothing. `general_theorem.chem.py` was not run: no file there
changed. No node closes.
