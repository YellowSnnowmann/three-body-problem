# h5-mech-k3-k7-maj-exp: the k3 majorant expansion for the k7 turn time

Serves `k7-clock` through the sharp majorant of
[h4-k7-clock-lifted-hit](h4-k7-clock-lifted-hit.md) section 6.3, equation (16). The
obligation is a single exact polynomial identity in the symbols `u, A, lam`. It is
checked in [h5-mech-k3-k7-maj-exp.chem.py](h5-mech-k3-k7-maj-exp.chem.py).

**Status: proved.** The program checks every step exactly (`show`, rational
coefficients, no `given`, no `sorry`, no float). There is no case split to leave
open: an identity of polynomials that holds as written holds for every value of the
symbols.

## 0. The exact obligation

For symbols `u, A, lam`:

    u * (1 + (A + 8 lam u) + 2 (A + 8 lam u)^2)
        = (1 + A + 2 A^2) u + (8 lam + 32 A lam) u^2 + 128 lam^2 u^3.        (K3)

This is the algebra behind the sharp majorant. In the parent, `A` is the drift
constant `A_MAX = 21.168 lambda`, `lam` is `2 gamma / D^3`, and `u = rho r` is
written as `1 - e cos(theta)` on the turn window. The identity itself needs none of
that reading; it is true for arbitrary `u, A, lam`.

The parent applies the inequality `1/(1-y) <= 1 + y + 2 y^2` (for `y <= 1/2`) at
`y = A + 8 lam u`. That inequality is checked separately, in
[h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py) as
`one_over_one_minus_y_below_quadratic`. It is **not** a premise of (K3): (K3) is the
purely multiplicative step that follows it, and holds unconditionally.

## 1. Joins made by reading, and sources

- **Hand joins (no program checks them).** None. Every step below is one of the three
  `show` identities in the chem file; the prover decides each polynomial equality
  over the rationals. There is no inequality, no integral, no limit, and no case
  split, so nothing is joined by reading.
- **Reading that is not a join.** The parent's substitution `A = A_MAX`,
  `u = rho r = 1 - e cos(theta)` and its use of the inequality at
  `y = A + 8 lam u` are its own; this leaf proves only the exact identity (K3) it
  needs. The cross-reference to the parent changes no claim here.
- **Sources.** None read for this leaf: the identity is elementary algebra and is
  derived in full in section 2. No paper and no repo note is a premise.
- **Floats.** None are used, as proof or otherwise. Every coefficient is an integer
  or a rational constant; `lam` stays a symbol throughout.

## 2. Exact proof

Write the increment as `w = A + 8 lam u`. The claim is

    u (1 + w + 2 w^2) = c1 u + c2 u^2 + c3 u^3,

with `c1 = 1 + A + 2 A^2`, `c2 = 8 lam + 32 A lam`, `c3 = 128 lam^2`.

**(2a) The square of the increment.** Expand `w^2`:

    w^2 = (A + 8 lam u)^2
        = A^2 + 2 A (8 lam u) + (8 lam u)^2
        = A^2 + 16 A lam u + 64 lam^2 u^2.

Program: `square_of_the_increment`.

**(2b) The bracket.** Substitute (2a) into `1 + w + 2 w^2` and collect powers of
`u`:

    1 + w + 2 w^2
      = 1 + (A + 8 lam u) + 2 (A^2 + 16 A lam u + 64 lam^2 u^2)
      = (1 + A + 2 A^2) + (8 lam + 32 A lam) u + 128 lam^2 u^2
      = c1 + c2 u + c3 u^2.

Program: `bracket_is_c1_c2_c3`.

**(2c) Multiply by `u`.** Multiplying (2b) through by the symbol `u`:

    u (1 + w + 2 w^2) = u (c1 + c2 u + c3 u^2) = c1 u + c2 u^2 + c3 u^3,

which is (K3). Program: `maj_expansion`, stated in exactly the form (K3).

That is a complete proof. The three program theorems are the three displayed
equalities, and each is an exact polynomial identity in `u, A, lam` that the
chemlean prover checks by expanding both sides over the rationals. No step is a
reduction, none is conditional, and no case is dropped: a polynomial identity that
holds symbolically holds for all values, with no domain restriction needed.

## 3. What the parent gets

The parent (section 6.3, equation (16)) reads (K3) as

    dt/dtheta <= u [ 1 + (A + 8 lam u) + 2 (A + 8 lam u)^2 ]
               = c1 u + c2 u^2 + c3 u^3,

and then integrates term by term over the turn window, using
`c1 = 1.022064`, `c2 = 0.0086774`, `c3 = 0.000128` at `lam = 1/1000` and
`A = 21.168 / 1000`. The identity guarantees the coefficients are exactly those
values, so no coefficient is read off by hand and no cross term is lost.

## 4. Checks

`uv run chemlean three_bodies/leaves/h5-mech-k3-k7-maj-exp.chem.py` prints
`three_bodies/leaves/h5-mech-k3-k7-maj-exp.chem.py: ok (3 theorems)`.
`uv run chemlean --sorries three_bodies/leaves/h5-mech-k3-k7-maj-exp.chem.py`
prints `ok (3 theorems)` and lists no `sorry`. `uv run ruff check` and
`uv run ruff format --check` pass on the chem file.

**Honest boundary.** This leaf closes only the algebraic identity (K3). It does not
re-check the inequality `1/(1-y) <= 1 + y + 2 y^2`, which is the named dependency
and is checked in the parent's own program, and it makes no claim about the
integration, the window, or the turn time. Those remain where the parent puts them.
