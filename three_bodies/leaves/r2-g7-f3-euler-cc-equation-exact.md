# r2-g7-f3-euler-cc-equation-exact: the Euler central configuration, exactly

**Status: proved-conditional (hand joins below; theorems with `given` assumptions are by design).** No `sorry` is left in the program. Every
algebraic identity is checked by chemlean. What is joined by reading is listed in the next
section. This is the Euler data for the sorry `a_is_a_central_configuration` of
[f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md). Its Conclusions 1 to 6 then
hold for the Euler orbit with this file as the one extra premise (see "How to replace the sorry").

Program: `r2-g7-f3-euler-cc-equation-exact.chem.py`. It runs with `ok (15 theorems; resting 5 on assumptions)`, and
`--sorries` lists nothing. Nothing here was run with floats: the instances use exact fractions.

## Joins by reading, and sources

Joins that no program checks:

1. **Axes.** The leaf's vector equation `sum_j m_j (a_j - a_i) / r_ij^3 = -kappa a_i` for a
   collinear `a_i = alpha_i e` is the scalar equation below times the unit vector `e`.
2. **Signs.** For `u_p < u_b < u_q`, `(u_j - u_i) / |u_j - u_i|^3` is `+1/r^2` if `j` is to the
   right of `i`, and `-1/r^2` if to the left. The program writes `A_i` in that form. The
   exact instance in item 7 checks the literal form with `abs` for six namings.
3. **Namings.** The program proves the identities for unknown `(mp, mb, mq)`. The six
   orderings of three labelled bodies are the six ways to give `(m1, m2, m3)` to
   `(mp, mb, mq)`, so the identities hold for each by renaming. (A reflection swaps `p` and `q`
   and sends `rho` to `1/rho`. Not needed, since the six namings already cover it.)
4. **Scale.** With `r_pb = 1`. If the sides are `L` times larger, `a_i` is `L` times larger and
   both sides of the equation scale as `L^-2`, so `kappa` scales as `L^-3`. The facts
   `kappa I = U1` and `lambda^2 = 2 kappa` hold at every `L`, since both are homogeneous
   (`kappa I` and `U1` both scale as `L^-1`).
5. **Dividing by `rho^2 (1 + rho)^2 > 0`.** `F = 0` iff `Q = 0` for `rho > 0`.
6. **Instantiation.** The two abstract steps `a_multiple_of_zero_is_zero` and
   `a_positive_product_has_a_positive_factor` are proved for fresh unknowns, and used with
   `z = F`, `w = mq a_q`, `y = kappa I - U1`, and `k = kappa`, `I = I`, `U = U1`. The program does
   not feed one into the other. (Review note: `the_equations_hold_when_the_quintic_vanishes` now feeds
   `Q == 0` straight into the three equations, so that part of the join is closed. The
   `kappa I = U1` and `kappa > 0` part still goes through the abstract steps; a direct
   `given(Q == 0)` for it timed out at 120 s.)
7. **The meaning of the instances** (below) is checked by program, not the choice of them.
8. **Existence and uniqueness of the root** (the last section) is a hand proof only.

Sources: none was needed. Moulton (1910) is the origin of the quintic. He was not read, and
nothing rests on him: the coefficients are derived below and checked by identity (1). The sign
tower of `a4-sign-tower` was not used. The identities need no square root, since masses and
`rho` stay as unknowns, and a sign tower would only be needed to decide the sign of a
specific irrational root, which is not asked here.

## Set-up

Three bodies on a line, `G = 1`. Call the left one `p`, the middle `b`, the right `q`, with masses
`mp, mb, mq > 0`. Put them at `u_p = 0`, `u_b = 1`, `u_q = 1 + rho`, `rho > 0`. So
`r_pb = 1`, `r_bq = rho`, `r_pq = 1 + rho`. The pulls, along the axis:

```text
A_p =  mb + mq / (1 + rho)^2
A_b = -mp + mq / rho^2
A_q = -mp / (1 + rho)^2 - mb / rho^2
```

Write `M = mp + mb + mq`, `c = (mb + mq (1 + rho)) / M` for the centre, and `a_i = u_i - c`:
`a_p = -c`, `a_b = 1 - c`, `a_q = 1 + rho - c`. Then `sum m_i a_i = 0` (theorem
`the_centre_is_at_zero`). Also
`I = sum m_i a_i^2` and `U1 = mp mb + mp mq / (1 + rho) + mb mq / rho`.

The central configuration equations are, for a constant `k` (the leaf's kappa):

```text
E_i := A_i + k a_i = 0       (i = p, b, q)
```

Let `kappa := A_p - A_b` and
`F := rho (A_p - A_b) - (A_b - A_q)`.

## (1) The quintic, derived

Clearing the denominators, `rho^2 (1 + rho)^2 F` is the polynomial

```text
Q(rho) = (mb + mp) rho^5 + (2 mb + 3 mp) rho^4 + (mb + 3 mp) rho^3
         - (mb + 3 mq) rho^2 - (2 mb + 3 mq) rho - (mb + mq).
```

Program: `the_quintic_is_the_cleared_equation` (an identity of rational functions in
`mp, mb, mq, rho`). This is Moulton's quintic; the check shows it is derived and not read.

## (2) The equations hold when Q = 0

With `k = kappa`, three identities (program: `the_equations_are_a_multiple_of_F`):

```text
E_p = A_p + kappa a_p = -(mq / M) F
E_b = A_b + kappa a_b = -(mq / M) F
E_q = A_q + kappa a_q =  ((mp + mb) / M) F
```

By hand, to see why: `E_b - E_p = A_b - A_p + kappa = 0` by the choice of `kappa`. Next,
`E_q - E_b = A_q - A_b + kappa rho = F`. And `sum m_i E_i = sum m_i A_i + kappa sum m_i a_i = 0`
(Newton's third law, and the centre), so `(mp + mb) E_p + mq E_q = 0`. These three give the
displayed values. The program checks them as identities, no matter how they were found.

So `Q(rho) = 0` (so `F = 0`, join 5) gives `E_p = E_b = E_q = 0` with `k = kappa`.

## (3) The equations force Q = 0 (the converse)

Let `k` be any number and `E_i = A_i + k a_i`. Then, as identities
(program: `the_equations_force_the_quintic`):

```text
F = (E_q - E_b) - rho (E_b - E_p)        and        k - kappa = E_b - E_p.
```

(`a_q - a_b = rho`, `a_b - a_p = 1`.) If all three `E_i` are 0, then `F = 0`, so
`Q(rho) = 0`, and `k = kappa = A_p - A_b`. So the three equations hold with some `k`
iff `Q(rho) = 0`, and `k` is then forced to be `kappa`. The equations with the centre at 0 are
exactly the central configuration equations of the leaf.

## (4) kappa = U1 / I > 0 on the quintic

Two identities (program):

- `kappa I - U1 = mq a_q F` (`kappa_times_inertia_minus_u1_is_a_multiple_of_F`).
- `M I = mp mb + mp mq (1 + rho)^2 + mb mq rho^2` (the Lagrange identity, in
  `the_lagrange_identity_for_the_line`), which is `> 0`. And `U1 > 0` (`u1_is_positive`).

If `Q(rho) = 0`, then `F = 0` and `kappa I = U1`. Since `I > 0` and `U1 > 0`,
`kappa = U1 / I > 0`. (Program: `a_multiple_of_zero_is_zero` and
`a_positive_product_has_a_positive_factor`, joined by reading as in join 6.)

Note the logic: `kappa > 0` is not an extra condition. It is a consequence, for every
positive root. The statement "the equations hold iff Q = 0 and kappa = U1 / I > 0" is
then the statement "iff Q = 0", with the other two parts true on every such root.

**Where the identity `kappa I - U1 = mq a_q F` comes from.** `sum m_i a_i A_i = -U1` (the
pair identity in f3, per axis), and so
`kappa I - U1 = sum m_i a_i (kappa a_i + A_i) = sum m_i a_i E_i`. With `E_p = E_b = E`,
`E_q = E + F`, and `sum m_i a_i = 0`: `sum m_i a_i E_i = (sum m_i a_i) E + mq a_q F = mq a_q F`.

## (5) The constant lambda^2 = 2 kappa

The leaf's energy is `E = lambda^2 I / 2 - U1` at `v_i = lambda a_i`. With `E = 0`,
`lambda^2 = 2 U1 / I = 2 kappa`. This is the leaf's own correction, and it is kept. (Not
`U / (2 I)`.) It uses only `kappa I = U1` above.

## (6) The equal-mass instance

Masses `1, 1, 1`. At `rho = 1`: `Q(1) = 2 + 5 + 4 - 4 - 5 - 2 = 0`. Then `c = 1`, and
`a = (-1, 0, 1)`. Program `equal_mass_instance`, in exact fractions:

```text
A = (5/4, 0, -5/4) = -kappa a,    kappa = A_p - A_b = 5/4,
U1 = 1 + 1 + 1/2 = 5/2,     I = 2,     kappa I = 5/2 = U1,
lambda^2 = 2 U1 / I = 5/2 = 2 kappa.
```

All as stated in the task.

## (7) An unequal instance, all six namings

At `rho = 2`, `Q(2) = 63 mb + 104 mp - 19 mq`. With `mp = 1`, `mb = 2`, `mq = 230/19`, the
quintic vanishes. The theorem `unequal_instance_in_every_naming` takes the places
`0, 1, 3` and gives the three roles `(p, b, q)` to the indices `(1, 2, 3)` in each of the six
orders. It checks, in exact fractions and with the leaf's literal form
`sum_j m_j (x_j - x_i) / |x_j - x_i|^3 = -(U1 / I) a_i` with centre 0, that the equations hold
for each index. The guard `the_instance_is_not_central_with_a_wrong_rho` shows that
`rho = 3` fails, so the check can fail.

## How to replace the sorry

In `f3-exact-homothetic-clearance.chem.py`, the theorem `a_is_a_central_configuration` can be
replaced by a use of `a_is_a_central_configuration_for_the_euler_data()` of this program, via
`use("r2-g7-f3-euler-cc-equation-exact")` and the theorem name. For the Euler data the lemma's
hypothesis ("`a` is a central configuration with some `kappa > 0`") then reads: `a_i` are the
points `u_i - c` above, `rho` is a positive root of `Q`, and `kappa = U1 / I`. This file does
not edit that program (the task forbids it). The replacement is a proposed one-line patch, not
applied.

What the replacement needs from the f3 text: nothing more than (2) and (4) above. Its
Conclusion 1 (`kappa = U1 / I`, `lambda^2 = 2 kappa`) is (4) and (5) here. Conclusions 2 to 6
follow from the f3 proof, which takes only the equations and `kappa > 0` as the hypothesis.

## The root exists and is unique (hand proof, not in the program)

For masses `> 0`, divide `Q` by `rho^3`:

```text
h(rho) = (mb + mp) rho^2 + (2 mb + 3 mp) rho + (mb + 3 mp)
         - (mb + 3 mq) / rho - (2 mb + 3 mq) / rho^2 - (mb + mq) / rho^3.
```

Each of the six terms is strictly increasing on `rho > 0`, with a positive coefficient, so `h` is
strictly increasing. As `rho -> 0+`, `h -> -infinity` (the last term has the largest pole). As
`rho -> infinity`, `h -> +infinity`. By the intermediate value theorem there is exactly
one positive root, for each choice of the middle body and each ordering of masses. So each of
the three mass-middle choices gives exactly one collinear central configuration up to the
reflection. This is the textbook count (Euler's three). It is shown here by hand and by
Descartes only as a remark. It is not needed for the lemma: the lemma is "for every
positive root".

## What is not covered

- The `rho` is a real root, often irrational. The program holds the identities for all
  `rho`, as an unknown. Exact instances are rational ones. A sign test on an irrational root
  (`a4-sign-tower`) is not needed here, and was not run.
- Non-collinear equilateral CCs (Lagrange) are in the f3 program already.
- Conclusions 7 and up of the leaf, if any, are not touched.
- The pair `masses = 0` or `rho <= 0` are outside the statement (positive masses, `rho > 0`).

## Verdict on the task

The statement is well posed and true as asked. One refinement: `kappa > 0` and
`kappa = U1 / I` come for free from the quintic, with no sign condition. The remaining joins
are only renamings, the axis, and the scale, all listed above.
