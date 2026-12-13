# r2-g7-f3: the Euler central configurations exist, one for each middle body

**Status: proved-conditional.** Every step is shown by program or by the short hand proof below,
except one named `sorry`: the intermediate value theorem (a textbook fact). The statement is true
as written, with one reading fixed (see "The statement").

Program: [r2-g7-f3-euler-cc-existence.chem.py](r2-g7-f3-euler-cc-existence.chem.py).
`uv run chemlean` on it passes. `--sorries` lists one gap,
`intermediate_value_for_the_quintic`, and the two theorems that rest on it.

## Sources and joins

| Source | Status |
| --- | --- |
| Moulton 1910 (the collinear quintic) | Named in earlier leaves. **Not read by me.** Not used: the quintic is derived below and checked by program. |
| Moeckel, notes on central configurations | Named. **Not read by me.** Not used. |
| Descartes' rule of signs | Not used. A direct monotonicity argument replaces it. |
| Intermediate value theorem | Textbook, quoted. It is the one `sorry`. |

Joins made by reading (no program checks them):

1. J1. The definition of central configuration (CC) is equivalent to two difference equations
   plus the centre condition. Linear algebra, shown in step 2 below.
2. J2. Translation: the pull on body i does not change when the origin moves. So `x_i = a_i + c`
   and the program works with a free origin `x1`.
3. J3. Reflection `a -> -a` maps a CC with order (L, M, R) to a CC with order (R, M, L) and
   the same middle body. It sends `rho` to `1/rho` and swaps the end masses. Obvious from the equation.
4. J4. The count "three classes" counts the middle body. The middle body is unchanged by scale,
   translation and reflection, so different middle bodies are different classes.
5. J5. `kappa = U / I`: substitute `acc_i = -kappa a_i` into the virial sum (shown by program as
   `the_virial_sum_is_minus_U`) and use `I > 0` (`the_lagrange_identity`). Written in step 5.
6. J6. The program names the bodies 1, 2, 3 left to right. Other orderings are this one with masses renamed.

## The statement

Let `G = 1` and `m1, m2, m3 > 0`. A configuration is three distinct points `a_i` on a line with
`sum m_i a_i = 0`. It is central if there is a real `kappa` with

    sum_{j != i} m_j (a_j - a_i) / |a_j - a_i|^3 = -kappa a_i    for i = 1, 2, 3.

Claim. (a) For each choice of the middle body there is, up to scale and reflection, exactly one
CC. (b) In it `rho = r_{mid,right} / r_{left,mid}` is the unique positive root of

    Q(rho) = (m1+m2) rho^5 + (3 m1+2 m2) rho^4 + (3 m1+m2) rho^3
             - (m2+3 m3) rho^2 - (2 m2+3 m3) rho - (m2+m3),

where 1, 2, 3 is the order left to right. (c) So there are exactly three classes. (d) Any CC has `kappa > 0`.

Remarks on the reading. "Up to scale and reflection" needs the translation fixed by the centre
condition, which it is. `kappa` is not a constant of the class: it scales like `scale^-3`. It is
a constant of one configuration. Coincident points are excluded, since the equation has
`|a_j - a_i|^-3`. Nothing in the statement is false or ill-posed. `kappa > 0` need not be assumed:
it follows (step 5). The sign `kappa` in the task text agrees with the equation above.

## Proof

Order the bodies 1, 2, 3 along the line (the middle body is body 2; the other cases rename
masses). Put `A = a2 - a1 > 0`, `B = a3 - a2 > 0`, `rho = B / A`. Let `x1` be the origin-free
position of body 1, `x2 = x1 + A`, `x3 = x1 + A + B`.

### Step 1. The pulls

With the positive direction to the right, the pull (acceleration at G = 1) on each body is

    acc1 =  m2/A^2 + m3/(A+B)^2
    acc2 = -m1/A^2 + m3/B^2
    acc3 = -m1/(A+B)^2 - m2/B^2.

They depend on `A, B` only, not on the origin (J2). The program shows
`m1 acc1 + m2 acc2 + m3 acc3 = 0` (`the_pulls_add_up_to_zero`).

### Step 2. A CC is the same as Q(rho) = 0

Say `acc_i = -kappa a_i` with `a_i = x_i - c`, `c` the centre. Subtract: `acc2 - acc1 = -kappa A`
and `acc3 - acc2 = -kappa B`. Eliminate `kappa` (A and B are positive):

    B (acc2 - acc1) = A (acc3 - acc2).                               (E)

The program shows (`eliminating_kappa_gives_the_quintic`)

    A^2 B^2 (A+B)^2 [ B (acc2 - acc1) - A (acc3 - acc2) ] = -Q(A, B),

with `Q(A, B)` the homogeneous form of Q above. This is the derivation of Moulton's quintic, not a
quotation. Since `A^2 B^2 (A+B)^2 > 0`, (E) holds exactly when `Q(A, B) = 0`, and with `A = 1`,
`B = rho` that is `Q(rho) = 0`.

Converse (existence of `kappa`). Suppose `Q(A, B) = 0`. Define `kappa = -(acc2 - acc1)/A` and
the residuals `e_i = acc_i + kappa x_i`. The program shows `e2 - e1 = 0` and
`(e3 - e2) A^3 B^2 (A+B)^2 = Q(A,B)` (`the_third_residual_is_the_quintic_over_a_positive_factor`).
So `e1 = e2 = e3 = e`. Then `0 = sum m_i acc_i + kappa sum m_i x_i`, and with the origin at the
centre (`sum m_i x_i = 0`) this reads `M e = 0`. Hence `e = 0`, that is `acc_i = -kappa a_i` for
all i. So the CC equation holds. (Here "origin at the centre" is J2: translate so that `c = 0`.)

### Step 3. Exactly one positive root

Write `Q(rho) = rho^3 g(rho)` with

    g(rho) = (m1+m2) rho^2 + (3 m1+2 m2) rho + (3 m1+m2)
             - (m2+3 m3)/rho - (2 m2+3 m3)/rho^2 - (m2+m3)/rho^3.

(The program shows the rewriting is an identity.) Each of the six terms is strictly increasing on
`rho > 0`, or constant (the third). The program shows `g(rho + d) > g(rho)` for all `rho, d > 0`
(`the_quintic_over_r_cubed_is_strictly_increasing`). So `g`, and `Q` (same sign as `g` on `rho > 0`),
has at most one positive zero.

Existence. `Q(0) = -(m2+m3) < 0`. At `R = 1 + (4 m2 + 7 m3)/(m1 + m2)` the program shows `Q(R) > 0`
for all masses (`the_quintic_is_positive_for_large_r`). By the intermediate value theorem
(the `sorry`) `Q` has a zero in `(0, R)`. A polynomial is continuous, so the textbook
statement applies as it stands.

This replaces Descartes. The coefficient signs are `+ + + - - -`, one change, which would give the
same count. The monotone argument needs no rule of signs and is shown by program.

### Step 4. Counting classes

Given the middle body, the left and right bodies can be placed in two ways. They are reflections
of each other (J3), so up to reflection there is one order. The root `rho` is unique (step 3), `A` is
a free scale, and the origin is fixed by the centre. So exactly one CC for each middle body, up to
scale and reflection. Three middle bodies, three classes (J4). A collinear CC is a configuration
of three distinct points on a line, so some body is in the middle and the argument covers all of them.

Check of the symmetric case. Masses all equal to 1: `Q = 2 rho^5 + 5 rho^4 + 4 rho^3 - 4 rho^2 - 5 rho - 2`,
and `rho = 1` gives `0`. The unique root is `rho = 1`, equally spaced, as expected.

### Step 5. kappa is positive

Take a CC with `acc_i = -kappa a_i` and `sum m_i a_i = 0`. Multiply by `m_i a_i` and sum. The left
side is `sum m_i a_i acc_i = -U` with `U = m1 m2/A + m1 m3/(A+B) + m2 m3/B > 0` (the program shows
this for every origin: `the_virial_sum_is_minus_U`). The right side is `-kappa I` with
`I = sum m_i a_i^2`. The Lagrange identity `M I = sum m_i m_j r_ij^2` (`the_lagrange_identity`)
gives `I > 0`, since the points are distinct. Therefore `kappa = U / I > 0`. This matches the
`kappa = U / I` of [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md).

## What this does for the Euler `sorry`

The `sorry` `a_is_a_central_configuration` in `f3-exact-homothetic-clearance` is a hypothesis of
that lemma, on the data `a`. This leaf shows the hypothesis is satisfiable in the collinear case,
for every middle body, and gives its content: `a` is the one-parameter family `(A, rho(m))`
with `rho` the root of Q. It does not discharge that `sorry`, which is about a given `a`. To discharge
it for a given collinear `a`, show that its ratio `rho = r23 / r12` is a root of `Q`. For rational
`a` and rational masses that is an exact check of one rational polynomial equation (`Q(rho) = 0`).
A rational `rho` root needs the rational root test on `Q`, which a later leaf could do.

## Not claimed

* Nothing about which exact rational data are collinear CCs. The root `rho` of Q is in general
  irrational for rational masses, so a rational collinear CC exists only for special masses.
  (See `f3-no-rational-lagrange-cp` for the note "Euler rational E = 0 starts exist".)
* The three-body planar CC classification (Euler plus Lagrange only) is not shown. The claim above
  is about collinear CCs only.
* No float is used. Every number is exact.
