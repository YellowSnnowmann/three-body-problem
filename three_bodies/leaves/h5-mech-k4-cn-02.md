# h5-mech-k4-cn-02

Status: **proved**. Strictly closed. No `sorry`, no read join in the proof, no float. The
obligation is a set of polynomial identities over Q in `alpha`, with `beta = 1 - alpha`, checked
coefficient by coefficient.

Program: [h5-mech-k4-cn-02.chem.py](h5-mech-k4-cn-02.chem.py).
`uv run chemlean` says "ok (8 theorems)". `uv run chemlean --sorries` says the same and lists no
`sorry`. `uv run ruff check` and `uv run ruff format --check` on it both pass.

## 1. The obligation

The displayed potential of the third body on the inner pair, in the fast-rows convention (mass
`alpha` at `+beta q`, mass `beta` at `-alpha q`, `alpha + beta = 1`), is

    Psi = gamma ( alpha/|Y - beta q| + beta/|Y + alpha q| ).

Its multipole series is

    Psi = gamma sum_{n >= 0} c_n |q|^n P_n(q.N/|q|) / R^(n+1),
    c_n = alpha beta^n + beta (-alpha)^n.

The coefficient formula is the given input of this leaf. It is the standard Legendre multipole
expansion of the displayed `Psi` (fast-rows section 2 quotes it). The leaf does not re-derive the
expansion; it takes the formula for `c_n` and proves its values. Prove, exactly:

    c_0 = alpha beta^0 + beta (-alpha)^0 = alpha + beta = 1,
    c_1 = alpha beta^1 + beta (-alpha)^1 = alpha beta - beta alpha = 0,
    c_2 = nu = alpha beta,
    c_3 = -nu (alpha - beta)                      (fast-rows, displayed potential),

and, for the note-95 convention which puts `alpha` at `-beta q` and `beta` at `+alpha q` (the
separation `q` reversed),

    c_n^rev = alpha (-beta)^n + beta alpha^n = (-1)^n c_n,
    c_3^rev = +nu (alpha - beta).

## 2. Sources, and what was read

- [h4-k4-cnew-hamiltonian-fast-rows](h4-k4-cnew-hamiltonian-fast-rows.md), section 1 (the frame
  and the offsets), section 2 (the displayed potential and the coefficient list), and section 3.
  **Read.** Its section 2 states `c_0 = 1` and `c_1 = 0` by hand, in the sentence "the n = 0
  monopole is constant on the pair and the n = 1 dipole vanishes"; that is the gap this leaf
  closes. Its program checks `c_0 = 1`, `c_1 = 0`, `c_2 = nu`, `c_3 = -nu (alpha - beta)` in a
  private polynomial ring; this leaf checks the same in the language's own exact arithmetic.
- [h5-mech-k4-cn-01](h5-mech-k4-cn-01.md). **Read.** The sibling leaf of the same series; it
  fixes the style: a polynomial identity over Q, strictly closed, nothing read.
- [r3-k4-cnew-cov-p4-table](r3-k4-cnew-cov-p4-table.md), the theorem
  `c_2_c_3_c_4_agree_with_h24`. **Read.** Same algebraic form `show(c_n(n, a) == ...)` with
  `beta = 1 - a`; it is the precedent named by the task.
- [h4-k4-cnew-covariance-and-sign](h4-k4-cnew-covariance-and-sign.md), section 3. **Read.**
  `c_2` and `c_4` are fixed and `c_3` reverses under `alpha <-> beta`; the `q -> -q` reading.
- [Note 95](../notes/95-b-forced-pair.md), section 1. **Read.** Its potential is
  `alpha/|Y + beta q| + beta/|Y - alpha q|`, the reverse of the fast-rows offsets, which is the
  convention that gives `c_3 = +nu (alpha - beta)`.
- [Note 183](../notes/183-b-polar-torque.md). **Not read in this leaf.** Its literal
  `w = 5 delta/4` is the documented sign clash with the displayed potential; nothing here uses
  `w`, only `c_3` and the sign of its ratio to `c_2`.
- chemlean `docs/specs/language.md`. **Read.**
- No outside paper. The Legendre expansion is textbook and is quoted only as the source of the
  given formula for `c_n`; no checked claim rests on more of it than that formula.

## 3. Joins made by reading (no program checks them)

None for the checked claims. The coefficient formula `c_n` is the given input, not a step: the
program begins from `c_n` and evaluates it. The first two Legendre polynomials `P_0 = 1` and
`P_1(t) = t` are their definitions and appear only in
`the_monopole_is_constant_on_the_pair_and_the_dipole_vanishes`, which rewrites `c_0` and `c_1`
as the constant monopole and the vanishing dipole. Nothing else is assumed: no relation on
`alpha` beyond `beta = 1 - alpha`, no normalisation of `N`, no geometry.

## 4. The exact values

With `beta = 1 - alpha`, expand each coefficient.

`n = 0`:

    c_0 = alpha beta^0 + beta (-alpha)^0 = alpha + beta = alpha + (1 - alpha) = 1.

So the zeroth multipole is `gamma c_0 P_0 / R = gamma/R`, independent of `q`: the monopole is
constant on the pair. Program:
`the_monopole_coefficient_is_alpha_plus_beta_and_equals_one`, and then
`the_monopole_is_constant_on_the_pair_and_the_dipole_vanishes`.

`n = 1`:

    c_1 = alpha beta + beta (-alpha) = alpha beta - beta alpha = 0.

The dipole term vanishes, which is the centre-of-mass statement: the two mass-weighted offsets
`alpha (+beta q) + beta (-alpha q) = alpha beta q - alpha beta q = 0`. Program:
`the_dipole_coefficient_is_alpha_beta_minus_beta_alpha_and_vanishes`, and the same monopole /
dipole theorem.

`n = 2`:

    c_2 = alpha beta^2 + beta (-alpha)^2 = alpha beta^2 + beta alpha^2
        = alpha beta (alpha + beta) = alpha beta = nu.

Program: `the_quadrupole_coefficient_is_nu`.

`n = 3`:

    c_3 = alpha beta^3 + beta (-alpha)^3 = alpha beta^3 - beta alpha^3
        = -alpha beta (alpha^2 - beta^2)
        = -alpha beta (alpha - beta)(alpha + beta)
        = -nu (alpha - beta).

Program: `the_octupole_coefficient_is_minus_nu_alpha_minus_beta`.

## 5. The reversed-q (note-95) convention

Note 95 puts `alpha` at `-beta q` and `beta` at `+alpha q`. Its potential is
`alpha/|Y + beta q| + beta/|Y - alpha q|`, and the coefficient of `|q|^n P_n` is

    c_n^rev = alpha (-beta)^n + beta alpha^n.

This is the fast-rows coefficient with `alpha` and `beta` exchanged, which is exactly what
reversing `q` does to the two offsets. Each term then picks up a sign:

    (-beta)^n = (-1)^n beta^n,        beta alpha^n = (-1)^n beta (-alpha)^n,

because `(-alpha)^n = (-1)^n alpha^n`, so

    c_n^rev = (-1)^n ( alpha beta^n + beta (-alpha)^n ) = (-1)^n c_n.

For `n = 3` this is `c_3^rev = -c_3 = +nu (alpha - beta)`, the positive sign of the note-95
convention. Programs:
`the_note_95_convention_has_the_same_leading_coefficients` (`c_0^rev = 1`, `c_1^rev = 0`,
`c_2^rev = nu`),
`the_reversed_q_octupole_coefficient_is_plus_nu_alpha_minus_beta`, and
`reversing_q_multiplies_the_n_th_coefficient_by_minus_one_to_the_n`, which checks
`c_n^rev = (-1)^n c_n` for `n = 0..8`. The identity holds for every `n` by the two sign
identities displayed above; the program checks a range because `n` is a running integer, not an
unknown. The obligation needs only `n = 0..3`, all of which are included.

The sign split between note 183's literal `w = +(5/4)(alpha - beta)` and the displayed
potential's `c_3 = -nu (alpha - beta)` is therefore a convention clash: reversing the order of
the two inner bodies (the meaning of `q -> -q`) flips `c_3`. It is not an error, and this leaf
does not choose between the conventions; it proves both signs.

## 6. What this closes

This leaf closes the old gap recorded for fast-rows section 2: the values `c_0 = 1` and `c_1 = 0`
were stated by hand ("the n = 0 monopole is constant on the pair and the n = 1 dipole vanishes"),
while `c_2` and `c_3` were already machine-checked. All six facts are now named theorems whose
proofs are exact polynomial identities: `c_0`, `c_1`, `c_2`, `c_3` in the fast-rows convention,
and `c_0^rev`, `c_1^rev`, `c_2^rev`, `c_3^rev` in the note-95 convention, together with the
general reversal identity `c_n^rev = (-1)^n c_n`. There are no dependencies, no `sorry`, no open
reduction, and no float. The statement is not weakened and no axiom is added.

## 7. The program, theorem by theorem

1. `the_monopole_coefficient_is_alpha_plus_beta_and_equals_one`: `c_0 = alpha + beta = 1`.
2. `the_dipole_coefficient_is_alpha_beta_minus_beta_alpha_and_vanishes`: `c_1 = 0`.
3. `the_quadrupole_coefficient_is_nu`: `c_2 = alpha beta = nu`.
4. `the_octupole_coefficient_is_minus_nu_alpha_minus_beta`: `c_3 = -nu (alpha - beta)`.
5. `the_monopole_is_constant_on_the_pair_and_the_dipole_vanishes`: with `P_0 = 1`,
   `P_1(t) = t`, the `n = 0` term is `gamma` (no `q`) and the `n = 1` term is `0`.
6. `the_note_95_convention_has_the_same_leading_coefficients`: `c_0^rev = 1`, `c_1^rev = 0`,
   `c_2^rev = nu`.
7. `the_reversed_q_octupole_coefficient_is_plus_nu_alpha_minus_beta`: `c_3^rev = +nu (alpha - beta)`.
8. `reversing_q_multiplies_the_n_th_coefficient_by_minus_one_to_the_n`: `c_n^rev = (-1)^n c_n`
   for `n = 0..8`.

All eight are `show(...)` comparisons of unknowns. The checker reduces each difference to the
zero polynomial in `alpha`; there is no numerical evaluation and no float anywhere. `--sorries`
lists nothing on this file.

## Checks run

```sh
uv run chemlean three_bodies/leaves/h5-mech-k4-cn-02.chem.py
# ok (8 theorems)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k4-cn-02.chem.py
# ok (8 theorems), no sorry
uv run ruff check three_bodies/leaves/h5-mech-k4-cn-02.chem.py
uv run ruff format --check three_bodies/leaves/h5-mech-k4-cn-02.chem.py
```

The full-repo `ruff` and `pytest` runs belong to the final judge; this leaf edits no shared file.
