# S1 leaf: far gaps and the osculating pair threshold

Status: part (a) proved, with a sharper radius, and its vector facts now checked on actual
vectors rather than joined from components. Part (b) is false as stated. The
corrected form is proved, and so are the two places where notes 87 and 89 use it.

## Joins by reading, and sources

Joins no program checks:

- Kepler facts for the osculating ellipse with negative energy:
  `|s|^2 = kappa a (1-e^2)`, `0 <= e < 1`, and `min r = p = a(1-e)` over one
  Kepler orbit, with `kappa = G(m1+m2)`. Textbook, not looked up.
- `max(m1,m2)/M` bounds both `m1/M` and `m2/M`. Read.
- The check of how notes 87 and 89 use J (section "Use in notes 87 and 89") is a
  reading of those notes. The algebra behind it is checked.

The vector facts of part (a) used to be read from three components. They are now
stated on `vector` objects, with `dot`, `cross` and `norm_squared` (ADR 42), and
checked there. The scalar theorems stay because later leaves name them. The two
substitutions that used to be read are now made by `.where`, so the checker shows
them: `cauchy_schwarz_lower_vector` puts `|Y x q|^2` and `|rY + Rq|^2` in for the
scalar names, and `reverse_triangle_vector` puts the vector gap and Cauchy steps in.

Sources, all read in this session: `notes/87-b-grazing.md` (definition of J in
section 1, the factorisation in section 5), `notes/89-b-binary-clock.md` section 5,
`three_bodies/b_binary_clock.totum.py` (`binary_floor_threshold_identity`),
`fact_what_is_left.totum.py` (S1, rho). No outside source was consulted.

Program: `three_bodies/leaves/s1-far-gaps-and-pair-identity.totum.py`.
`uv run totum` on it: ok, 26 theorems. `--sorries`: none.
A false variant (part (b) with `d <= 2a`) was fed to the prover in a scratch file.
It was refused, as it should be.

## (a) Far gaps

Let `M = m1 + m2`, `q = x2 - x1`, `Y = x3 - (m1 x1 + m2 x2)/M`, `r = |q|`, `R = |Y|`.
Then

    x3 - x1 = Y + (m2/M) q        (jacobi_gap_to_body_one)
    x3 - x2 = Y - (m1/M) q        (jacobi_gap_to_body_two)

Both coefficients lie in `(0,1)` (coefficients_below_one). Each is at most
`c = max(m1,m2)/M < 1`.

Reverse triangle inequality, checked by components and now also on vectors:

- `|Y|^2 |q|^2 - (Y.q)^2 = |Y x q|^2` (lagrange_identity; lagrange_identity_vector).
- `|rY + Rq|^2 = 2Rr(Rr + Y.q)` (scaled_sum_square; scaled_sum_square_vector).
- Hence `Y.q >= -Rr` (cauchy_schwarz_lower; cauchy_schwarz_lower_vector, with the
  vector substitution made by `.where` rather than read).
- `|Y + cq|^2 = R^2 + 2c Y.q + c^2 r^2` (gap_square_expansion;
  gap_square_expansion_vector).
- So for `c >= 0`, `|Y + cq| >= R - cr` (reverse_triangle; reverse_triangle_vector).

The vector `name_vector` theorems put `_Y = vector(Y1,Y2,Y3)` and `_Q = vector(q1,q2,q3)`
or the position vectors directly, and prove the claim with `norm_squared` and `sqrt`.
The two Jacobi gap identities are also stated on the position vectors
(`jacobi_gap_to_body_one_vector`, `jacobi_gap_to_body_two_vector`), so the pair vector
`q = x2 - x1` enters the vector claim itself and not a component of it.

For body 2 apply this with `-q` in place of `q`; `|-q| = r` and the sign
of `Y.q` does not matter in the bound used.

Far gap bound: if `0 <= r <= r_max` and `R >= r_max + d` on the interval, then
`R - c r >= d` (far_gap_bound). So both far gaps are at least `d`.

Sharper: `R >= c r_max + d` already suffices (far_gap_bound_sharp). With
`c = max(m1,m2)/M` this is a strictly smaller radius than `r_max + d`.

Consequence for S1: once `R >= c r_max + d`, only the inner gap `|q|` needs the
perturbation argument. A bound `r_max` on the inner separation over the interval
is an input. It is not part of this lemma. In the regime of note 87 it is the
`r <= 4` used in section 5 there. Note 89 section 5 gets one from energy.

## (b) The osculating threshold

Set `J = |s|^2 - kappa d (2 - d/a)`. With `|s|^2 = kappa a (1-e^2)`,
`p = a(1-e)` and `P = a(1+e)`:

    J = (kappa/a) ((a-d)^2 - a^2 e^2)      (threshold_factorisation)
      = (kappa/a) (p - d) (P - d)          (apsidal_factorisation)
      = kappa (p - d) (2 - (p+d)/a)        (note_87_form)

This is the missing idea. J is the product of the two apsidal margins, pericentre
and apocentre, times `kappa/a > 0`. So `J >= 0` iff `d` is not strictly between
`p` and `P`. In other words, `J >= 0` iff `d <= p` or `d >= P`.

### The lemma as stated is false

Claim: for `d <= 2a`, `r_min >= d` iff `J >= 0`.

The branch `P <= d <= 2a` is not empty when `e > 0`. There `J >= 0` but
`r_min = p < P <= d`.

- `a = 1`, `e = 1/2`, `d = 3/2`: `J = 0`, `p = 1/2 < d` (apocentre_branch_is_a_counterexample).
- `a = 1`, `e = 1/2`, `d = 7/4 < 2a`: `J = 5/16 > 0`, `p = 1/2 < d` (strict_counterexample).

The direction `r_min >= d => J >= 0` is true for every `d > 0`, with no
condition against `a` (pericentre_branch_converse). Only the other direction fails.

`d <= 2a` only makes the factor `2 - d/a` non-negative. It does not pick the
pericentre branch.

### Corrected statement (proved)

Let `kappa > 0`, `a > 0`, `0 <= e < 1`, `d > 0`, osculating ellipse only.

1. `p >= d` implies `J >= 0`. (pericentre_branch_converse)
2. If `d < a(1+e)`, then `J >= 0` implies `p >= d`. (pericentre_branch_below_apocentre)
3. If `d <= a`, then `J >= 0` implies `p >= d`. (pericentre_branch)

So `r_min >= d` iff `J >= 0` and `d <= a`. Also `r_min >= d` iff `J >= 0` and
`d < a(1+e)`, when `e > 0`. Form 3 has the merit that it does not need `e`. It
also covers `e = 0`, where `d = a` gives `J = 0` and `p = d`.

Proof of 2 in words: `J >= 0` and `kappa/a > 0` give `(p-d)(P-d) >= 0`. With
`P - d > 0` this gives `p - d >= 0`. Item 3 follows from 2 when `e > 0`, since
`d <= a < P`. It is also checked directly.

## Use in notes 87 and 89

The previous attempt left open whether the notes use the false direction. They
do not.

Note 87, section 5. It writes `J = kappa (p-d)(2 - (p+d)/a)` (our note_87_form)
and says the last factor is positive since `d < a`. Its range is `a0 = 1`,
`d <= .95`, with `a` changing by `O(S^-3)`, so `d < a` holds there (read). With
`d < a`, `p <= a` gives `p + d < 2a`, so the factor is positive and the sign of J
is the sign of `p - d`. This is item 3. Correct.

Note 89, section 5. It uses only the necessary direction, in the perturbed form
`p >= d - delta  =>  J >= -2 kappa delta`, with `delta = 2512 gamma a^4/R^3`. Its
reason: the factor `2 - (p+d)/a` is at most two when `p < d`, and is non-negative
when `p >= d`. This is checked as near_miss_bound_note_89, for all `d > 0` and
`0 <= e < 1`, with no condition on `d` against `a`. Correct. Its later line with
`d <= a/2` sits inside the safe branch anyway.

So the error in the lemma text does not reach either note. The lemma text should
read `d <= a` (or `d < a(1+e)`) in place of `d <= 2a`.

## Scope

Osculating ellipse only. Nothing here is claimed for the perturbed flow. The
bound `r_max` in (a) is an input.

## What remains

No program `sorry` in this leaf, and none was removed: there was none to remove. The
part (a) vector join is now mechanized, so the reverse triangle and the two gap
identities are claims on vectors that the program checks. What is still read is the
Kepler input, the mass ratio bound, the reading of notes 87 and 89, and the
instantiation that applies a vector gap and `far_gap_bound` to one body's distance.
The one outside input is the bound `r_max` on `r` over the interval in (a).
Supplying it belongs to the node that uses (a).
