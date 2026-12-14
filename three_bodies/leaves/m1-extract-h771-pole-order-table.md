# m1-extract-h771-pole-order-table: mechanical micro-ledger for h771 under H7

Read-only extraction. This file writes no proof program and edits no existing file. It splits the
exact remaining claim of child `h771-pole-order-table` under parent **H7** into elementary
obligations with one proof step each, and it names every piece that is not eligible and why. It
claims no strict closure.

## Sources read

- [`h771-pole-order-table.md`](h771-pole-order-table.md) and
  [`h771-pole-order-table.chem.py`](h771-pole-order-table.chem.py), the whole child.
- [`H-README.md`](H-README.md) and [`H-CLOSURE.md`](H-CLOSURE.md), which record the leaf status
  `proved` and the two blockers: join 1 (the Fourier normalisation) is by hand, and `c+ - c-`
  is open. They also record that the F-row sign is convention-dependent and that the CAS script
  is not kept.
- [`h7-effective-threshold-or-impossibility.md`](h7-effective-threshold-or-impossibility.md),
  the parent, for the H7 context only.
- [`m1-micro-inventory.md`](m1-micro-inventory.md), which records the child as an H7 leaf,
  non-strict.

The child names note 187, note 129, note 181 and `b_apsidal_reflection.chem.py` as read sources.
All four are read-only joins or cited sources; none is a program-checked dependency. They are
therefore not opened here and are DROPPED below. chemlean's `docs/specs/language.md` and
`every-case.md` were inspected only to decide which steps the current prover can show.

## The exact remaining claim of h771

Fix real `A, J, C, D` and write, for real `x`,

    R(x) = 1 + x^2,   G(x) = A(1-x^2) + 2Jx,   F(x) = C(1-x^2) - 2Dx,   k = AD + JC,
    dG(x) = -2Ax + 2J,   dF(x) = -2Cx - 2D.

The child asserts the pole table of its section 3. On the chart `u`, with `a` a nonzero constant,
the five functions

    f1 = -2u/R^3,   R^2/G^3,   R^2/F^3,   (a/R) d(R/G)/du,   -(a/R) d(R/F)/du

have these orders: `f1` has -3 at `u = +-i`, 0 at the zeros of `G`, 0 at the zeros of `F`;
`R^2/G^3` has +2 at `+-i`, -3 at the `G`-zeros, 0 at the `F`-zeros; `R^2/F^3` is the mirror;
`(a/R) d(R/G)/du` has -1 at `+-i`, -2 at the `G`-zeros, 0 at the `F`-zeros; `-(a/R) d(R/F)/du`
is the mirror. It also asserts the supporting facts of its sections 1 and 2 and the signed-time
algebra of section 4:

- **(S1)** the discriminants `4(A^2+J^2)`, `4(C^2+D^2)` are nonzero, and `|A^2+J^2| = (n^2+l^2)/4`
  in the frame of orthogonal rows;
- **(S2)** `AD + JC = -nl/2`;
- **(S3)** the zeros of `G` and `F` are simple, the two zero sets are disjoint, and neither
  quadratic vanishes at `+-i`;
- **(S4)** the second-row numerator has nonzero product at `+-i` and equals `-R G'` at a `G`-zero;
- **(S5)** `F(u) = Gm(-u)` for `Gm(v) = C(1-v^2) + 2Dv`, the merged radial coefficient is `c+ - c-`,
  and the two quadratic rows do not merge.

Every `n, l, m` below is real; the orthogonality equalities on them are explicit hypotheses of a
polynomial implication. The derivation of those equalities from an orthonormal frame (`N, P, M`)
is D-J7, and the reading of `A, J, C, D, n, l` as Fourier data is D-J1. Neither is assumed by a
row beyond the hypothesis it writes.

## Eligible obligations

Every row is a self-contained implication over the reals. Hypotheses are exact scalar antecedents;
no row assumes S1 to S5, the Fourier identification, or its own conclusion. The `supplies` column
says which clause the row feeds. In the route column, `shown` means the exact theorem is in
`h771-pole-order-table.chem.py` (17 theorems), and `rule` means the row composes the same order,
substitution and product rules; `rule` rows were not separately run, since this extraction writes
no program.

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
|---|---|---|---|---|---|
| H771-01 | `n1^2+p1^2+m1^2 = 1`, `n2^2+p2^2+m2^2 = 1` | `(n1^2-n2^2+p1^2-p2^2)/4 = (m2^2-m1^2)/4` | subtract the two equalities and divide by 4 | S1, real part | shown · `the_discriminant_sum_has_modulus_n2_plus_l2_over_four` |
| H771-02 | H771-01 and `n1 n2+p1 p2+m1 m2 = 0` | `-(n1 n2+p1 p2)/2 = m1 m2/2` | move `m1 m2` across and divide by `-2` | S1, imaginary part | shown · same theorem |
| H771-03 | `n3^2+p3^2+m3^2 = 1`, `m1^2+m2^2+m3^2 = 1` | `m1^2+m2^2 = n3^2+p3^2` | both sides equal `1-m3^2` | S1, modulus | shown · same theorem |
| H771-04 | `m1^2+m2^2 = n3^2+p3^2` | `(m2^2-m1^2)^2 + 4 m1^2 m2^2 = (n3^2+p3^2)^2` | `(m2^2-m1^2)^2+4m1^2m2^2 = (m1^2+m2^2)^2`, then substitute | S1, modulus | shown · same theorem |
| H771-05 | `n1 p1+n2 p2+n3 p3 = 0` | `(n1 p1+n2 p2)/2 = -n3 p3/2` | move `n3 p3` across | S2, real part | shown · `the_cross_identity_is_minus_n_l_over_two` |
| H771-06 | (none) | `(-(n2 p1)+n1 p2)/4 + (n2 p1-n1 p2)/4 = 0` | the two numerators are negatives | S2, imaginary part | shown · same theorem |
| H771-07 | `n1^2+n2^2+n3^2 = 1` | `n1^2+n2^2 = 1-n3^2` | subtract `n3^2` | S1, projection | shown · `the_projections_A_and_C_do_not_vanish_when_n_l_is_nonzero` |
| H771-08 | `p3 != 0`, `n3^2+p3^2 <= 1` | `n3^2 < 1` | `p3^2 > 0`, so `n3^2 <= 1-p3^2 < 1` | S1, projection | shown · same theorem |
| H771-09 | `n1^2+n2^2 = 1-n3^2`, `n3^2 < 1` | `n1^2+n2^2 > 0` | `1-n3^2 > 0` | S1, projection | rule · order substitution |
| H771-10 | (none) | `(2J)^2 - 4(-A)A = 4(A^2+J^2)` | expand; `-4(-A)A = 4A^2` | S1, `G` discriminant | shown · `the_discriminants_of_G_and_F` |
| H771-11 | (none) | `(-2D)^2 - 4(-C)C = 4(C^2+D^2)` | expand | S1, `F` discriminant | shown · same theorem |
| H771-12 | (none) | `(-2Au+2J)^2 + 4A(A(1-u^2)+2Ju) = 4(A^2+J^2)` | expand; the `AJu` and `u^2` terms cancel | S3, simple `G` root | shown · `a_zero_of_G_or_F_is_a_simple_zero` |
| H771-13 | (none) | `(-2Cu-2D)^2 + 4C(C(1-u^2)-2Du) = 4(C^2+D^2)` | expand | S3, simple `F` root | shown · same theorem |
| H771-14 | (none) | `G(u)G(-u) = A^2(1-u^2)^2 - 4J^2 u^2` | `(X+Y)(X-Y)=X^2-Y^2` with `X=A(1-u^2)`, `Y=2Ju` | S3, `G` even part | shown · `neither_quadratic_vanishes_at_plus_or_minus_i` |
| H771-15 | (none) | `F(u)F(-u) = C^2(1-u^2)^2 - 4D^2 u^2` | same product with `X=C(1-u^2)`, `Y=2Du` | S3, `F` even part | shown · same theorem |
| H771-16 | `s = -1` | `A^2(1-s)^2-4J^2 s = 4(A^2+J^2)` and `C^2(1-s)^2-4D^2 s = 4(C^2+D^2)` | substitute `s = -1`; `(1+1)^2 = 4` | S3, evaluating the even parts | shown · same theorem |
| H771-17 | (none) | `2(A^2+J^2) = R(u)(2J^2-A(Ju-A)) - (Ju-A)G(u)` | expand the right side; the `G` terms cancel to `2(A^2+J^2)` | S3, `R(z) != 0` | shown · `a_zero_of_G_is_not_a_zero_of_R_and_likewise_for_F` |
| H771-18 | (none) | `2(C^2+D^2) = (C+Du)(F(u)+C R(u)) + 2D^2 R(u)` | expand the right side | S3, `R(z) != 0` for `F` | shown · same theorem |
| H771-19 | `k = AD+JC` | `k(1-u^2) = D G(u) + J F(u)` | expand; `2DJu - 2JDu = 0` | S3, disjoint zeros | shown · `the_cross_multiplier_eliminates_u_and_one_minus_u_squared` |
| H771-20 | `k = AD+JC` | `2ku = C G(u) - A F(u)` | expand; the `(1-u^2)` terms cancel | S3, disjoint zeros | shown · same theorem |
| H771-21 | `k = AD+JC` | `k^2 R(u)^2 = (k(1-u^2))^2 + (2ku)^2` | right side `= k^2((1-u^2)^2+4u^2) = k^2(1+u^2)^2` | S3, disjoint zeros | shown · `a_common_zero_would_make_k_times_R_vanish` |
| H771-22 | (none) | `R(0) = 1` | substitute `u = 0` | S3, `u = 0` excluded | shown · same theorem |
| H771-23 | `G(z) = 0`, `A^2+J^2 != 0` | `dG(z) != 0` | H771-12 at `u=z` gives `dG(z)^2 = 4(A^2+J^2) != 0`; over the reals a nonzero square has a nonzero root | S3, simple zero | rule · substitution, nonzero square |
| H771-24 | `G(z) = 0`, `A^2+J^2 != 0` | `R(z) != 0` | H771-17 at `u=z` gives `R(z)(2J^2-A(Jz-A)) = 2(A^2+J^2) != 0`; a zero factor would make the product zero | S3, `R` away from `G`-zeros | rule · product nonzero |
| H771-25 | `F(z) = 0`, `C^2+D^2 != 0` | `dF(z) != 0` | H771-13 at `u=z` gives `dF(z)^2 = 4(C^2+D^2) != 0` | S3, simple zero | rule · substitution, nonzero square |
| H771-26 | `F(z) = 0`, `C^2+D^2 != 0` | `R(z) != 0` | H771-18 at `u=z` gives `(C+Dz)(C R(z)) + 2D^2 R(z) = R(z)(C+Dz+2D^2) = 2(C^2+D^2) != 0` | S3, `R` away from `F`-zeros | rule · product nonzero |
| H771-27 | `G(z) = 0`, `F(z) = 0`, `k != 0` | `k^2 R(z)^2 = 0` and `k^2 R(z)^2 > 0` | H771-19, H771-20 at `u=z` put the right side of H771-21 at zero; `k != 0` and `R(z) = 1+z^2 >= 1` give the left side positive | S3, no common zero | rule · substitution, positivity |
| H771-28 | (none) | `(-2u)(-2(-u)) = -4u^2` | multiply; `(-2)(-2)(-1) = -4` | table row `f1`, numerator | shown · `radial_function_is_minus_two_u_over_R_cubed_with_nonzero_numerator_at_i` |
| H771-29 | (none) | `-4(-1) = 4` | arithmetic | table row `f1`, value at the even substitution | shown · same theorem |
| H771-30 | `G(u) = 0` | `2uG(u)-R(u)dG(u) = -R(u)dG(u)` | substitute `G(u) = 0` | table row 4, at a `G`-zero | shown · `second_row_numerator_at_a_zero_of_G_is_minus_R_times_G_prime` |
| H771-31 | `F(u) = 0` | `2uF(u)-R(u)dF(u) = -R(u)dF(u)` | substitute `F(u) = 0` | table row 5, at an `F`-zero | shown · `second_row_numerator_agrees_with_two_u_G_modulo_R` |
| H771-32 | (none) | `(2uG(u))(2(-u)G(-u)) = -4u^2(A^2(1-u^2)^2-4J^2u^2)` | commute the factors and use H771-14 | table row 4, at `+-i` | shown · `second_row_numerator_at_plus_and_minus_i_has_nonzero_product` |
| H771-33 | (none) | `-4(-1)(4A^2+4J^2) = 16(A^2+J^2)` | arithmetic | table row 4, product value | shown · same theorem |
| H771-34 | (none) | `R(u)^2 = (1+u^2)^2` | definition of `R` | table row 2, `R^2` numerator | shown · `R_squared_over_G_cubed_has_a_double_zero_at_i_and_a_cubic_pole_at_a_zero_of_G` |
| H771-35 | `v = -u`, `Gm(v) = C(1-v^2)+2Dv` | `F(u) = Gm(v)` | substitute `v = -u` | S5, `F` reflected | shown · `the_reflected_F_row_is_G_minus_at_minus_u_with_the_sign_from_the_chain_rule` |
| H771-36 | (none) | `R(u) = R(-u)` | `(-u)^2 = u^2` | S5, `R` even | shown · same theorem |
| H771-37 | `v = -u`, `QF = 2uF(u)-R(u)dF(u)`, `QGm = 2vGm(v)-R(v)dGm(v)`, `dGm(x) = -2Cx+2D` | `QF = -QGm` | substitute `v = -u`; `Gm(-u) = F(u)`, `dGm(-u) = -dF(u)`, `R(-u) = R(u)` | S5, reflected numerator | shown · same theorem |
| H771-38 | (none) | `cp*a*r1 + cm*(-a)*r1 = (cp-cm)*a*r1` | collect the common factor `a*r1` | S5, merged radial coefficient | shown · `the_two_signed_multipliers_combine_on_the_radial_function_as_a_difference` |
| H771-39 | (none) | `cp*a*gq + cm*(-a)*fq = a*(cp*gq - cm*fq)` | distribute `a` and collect | S5, quadratic rows stay separate | shown · `the_two_signed_multipliers_cannot_combine_on_the_quadratic_rows` |

## Coverage of the claim

- **Table row `f1`.** H771-28 and H771-29 give the numerator and its value at the even
  substitution. The derivative identity `f1 = -2u/R^3` is D-J6; the order `-3` at `+-i` needs
  D-J3 and D-J4; regularity elsewhere needs D-J4 and H771-24/H771-26. So the eligible rows give
  the numerator algebra, not the order.
- **Table rows `R^2/G^3` and `R^2/F^3`.** H771-34 gives the `R^2` numerator; H771-23 to H771-27
  give the simple-zero and disjoint-zero facts, conditional on nonzero `A^2+J^2`, `C^2+D^2` and
  `k`. The orders `+2`, `-3`, `0` need D-J3 and D-J4. Covered by eligible algebra plus D-J3/D-J4.
- **Table rows 4 and 5.** H771-30, H771-31 give the numerator at a zero; H771-32, H771-33 give
  the nonzero product at `+-i`; H771-19 and H771-21 give the cross-multiplier identities. The
  derivative `d(R/G)/du` is D-J6 and every order is D-J3/D-J4. Covered as algebra plus drops.
- **(S1).** H771-01 to H771-09 are the frame arithmetic under the explicit orthogonality
  hypotheses. The identification of those expressions with `Re`, `Im` and `|A^2+J^2|` is D-J1 and
  D-J2; H771-10 and H771-11 give the discriminant forms. So S1's nonzero conclusions are D-DISC.
- **(S2).** H771-05 and H771-06 are the real and imaginary parts. The reading `AD+JC = -nl/2` is
  D-J1. So the eligible rows give the algebra, not the identification.
- **(S3).** H771-23 to H771-27 state the simple/disjoint facts that are real-algebra implications,
  each conditional on the stated nonzero. Existence of two zeros, simplicity over the complex
  numbers, and vanishing at `+-i` are D-FTA and D-J3.
- **(S4).** H771-30 and H771-32 with H771-33 give the two numerator facts as polynomials. The
  evaluation at `i` and the reading as a residue numerator are D-J3 and D-J4.
- **(S5).** H771-35 to H771-39 are the reflected-quadratic and coefficient-collection identities.
  The physical signed-time reading, the F-row sign convention and `c+ - c- != 0` are D-TIME-SIGN
  and D-OPEN.

Every clause is either an eligible row or a named dropped piece below. Nothing is left
unaccounted for.

## DROPPED (ineligible, with reason)

**D-J1 (join 1, Fourier vectors).** `g_s = (1, -s i, 0)/2`, so `A = (N1-iN2)/2`, `J = (P1-iP2)/2`,
`C = conj(A)`, `D = conj(J)`, `n = N3`, `l = P3`, and hence `C = conj(A)`, `D = conj(J)` and
`|A|^2 = (N1^2+N2^2)/4 = (1-n^2)/4`. Reason: the child lists this as a join made by reading from
note 129, and no program checks it. It needs the complex unit `i`, which chemlean does not have.
It is an unproved read-only join and a cited source. H771-01 to H771-09 keep only the real
polynomial shadows under explicit orthogonality hypotheses.

**D-J2 (join 2, real to complex).** A polynomial identity true over the reals is a polynomial
identity over the complex numbers, and is evaluated at complex `A, J, C, D, u`. Reason: an
unproved read-only join. H771-04, H771-10 to H771-21 are real identities only; their complex use
is dropped.

**D-J3 (join 3, evaluation at `i`).** `f(i)f(-i)` is the even polynomial `E(s)` at `s = -1`, so
`E(-1) != 0` gives `f(i) != 0` and `f(-i) != 0`. Reason: chemlean has no `i`; the substitution
`s = -1` into a real polynomial is eligible (H771-16), but the conclusion about values at `+-i`
is a read-only join. It carries the conclusions `G(+-i) != 0`, `F(+-i) != 0`, `Q(+-i) != 0`,
`R(+-i) = 0` and every "at `u = +-i`" table entry. All are dropped here.

**D-J4 (join 4, pole order).** The order of a function at `p` is the order of its denominator
minus the order of its numerator. Reason: the child calls this textbook residue calculus; it is a
cited mathematical source and an unproved read-only join. Every numerical order in the table is
dropped.

**D-J5 (join 5, field cancellation).** In a field, `x != 0` and `xy = 0` give `y = 0`. Reason: a
read-only join the child uses for its common-zero argument. H771-27 replaces that argument with a
sum-of-squares implication over the reals, so the eligible half is kept; the cancellation step
itself is dropped and is not needed.

**D-J6 (join 6, quotient and chart rules).** `d(R/G)/du = (R'G-RG')/G^2`, and `aT = u+u^3/3`
gives `du/dT = a/R`, so `d/dT = (a/R)d/du`. Reason: read-only join. The chart rule is physical.
The derivative identities `f1 = -2u/R^3`, `Q = 2uG-RG'` and `d(R/F)/du = -(R/Gm)'(-u)` are
dropped; H771-28 to H771-34 keep only the polynomial numerators with `dG`, `dF` defined
explicitly, and H771-35 to H771-37 keep only the polynomial reflection.

**D-J7 (join 7, orthogonal matrix).** The rows and columns of the matrix with columns `N, P,
M = N x P` are orthonormal, and the row relations are used as `given`. Reason: a read-only join.
H771-01 to H771-09 take the equalities as explicit scalar hypotheses; the derivation of them and
the claim that `N, P, M` is an orthogonal matrix are dropped.

**D-ORDER-TABLE.** The 25 entries of the section-3 table, as orders: `f1` at `+-i`, `G`-zeros,
`F`-zeros; `R^2/G^3` and `R^2/F^3` at the same three point classes; the two second-row functions
at the same three classes. Reason: each entry combines D-J3 (value at a complex point), D-J4
(order is denominator order minus numerator order) and, for the second row, D-J6. They are the
child's conclusion and are not restated as hypotheses. The eligible rows supply only their
polynomial ingredients.

**D-DISC.** `A^2+J^2 != 0` and `C^2+D^2 != 0` when `n^2+l^2 > 0`, and `A != 0`, `C != 0` when
`nl != 0`, so `G` and `F` are true quadratics. Reason: transferred from H771-04 by D-J1 and
D-J2, with the modulus reading `|A^2+J^2| = (n^2+l^2)/4`. The nonzero hypotheses are written
into H771-23 to H771-27; their derivation is dropped.

**D-K-NONZERO.** `k = AD+JC = -nl/2 != 0` from `nl != 0`. Reason: H771-05 gives the algebra, but
the identification `AD+JC = -nl/2` is D-J1. `k != 0` is a hypothesis of H771-27, not a conclusion.

**D-FTA.** That `G` and `F` have two distinct zeros, and that their zeros are simple as complex
zeros. Reason: existence needs the fundamental theorem of algebra or the positive discriminant,
and distinctness over the complex numbers needs D-J2; neither is in the real prover. H771-23 and
H771-25 give only that a real zero has nonzero derivative, and H771-24/H771-26 only that `R` does
not vanish there.

**D-TIME-SIGN.** The physical reading of signed time: a chart function at `-T` is a function of
`-u` because `u+u^3/3` is odd, the chain rule through `v = -u`, the F-row sign convention, and
the statement that the signed-time function is `(R/Gm)(-u)`. Reason: physical identification plus
D-J6. H771-35 to H771-39 keep only the polynomial identities; the sign convention is dropped and
the child itself flags it as convention-dependent.

**D-OPEN.** `c+ - c- != 0`, so the merged radial column is present. Reason: the child states it
as open, resting on the series of notes 130 and 181, which are read-only and not re-read. It is
neither in the table nor proved here. H771-38 keeps only the coefficient identity.

**D-SOURCES.** Note 187 sections 2 and 3, note 129 line 225, note 181 section 5 (quoted through
187), and `b_apsidal_reflection.chem.py` (read, not run). Reason: cited sources and read-only
joins. Nothing here rests on them; the tilt claim they support is re-derived in the child from
the frame identities, whose real algebra is H771-01 to H771-09.

**D-CAS.** The sympy 1.14.0 run of the child's section 6 (symbolic identities, resultants, exact
Taylor shifts at three rational frames). Reason: external computer algebra and numerical
evidence, not proof. It is not used here.

**D-NUM.** The three rational `(n,l)` trials and the order lists `i:-3 -i:-3 ...` and the radial
orders `-1 -3 -5 -7`. Reason: numerical evidence for the table, not proof. The child says so.

**D-A06, D-A15, D-WAVE.** Empty for this child. h771 uses no definite integral or FTC (A06), no
symbolic trigonometry or `pi` (A15), and no wave-integral composition or phase averaging. Every
dropped piece above is a join, a cited source, external analysis or numerical evidence.

## What this does and does not do

This file isolates 39 eligible elementary obligations: all 39 are the exact scalar claims or
identity shadows the child's program checks or composes from the same `show`/`given` rules; the
`rule` rows (H771-09, H771-23 to H771-27) were not separately run. It does not prove the pole
table. The Fourier identification, the real-to-complex transfer, evaluation at `i`, the pole-order
convention, the quotient and chart rules, the orthogonal-frame derivation, the 25 table entries,
the nonzero-discriminant transfer, the F-row sign, `c+ - c- != 0`, the cited sources and the CAS
run remain in DROPPED, unweakened and unproved. No existing file was edited and no chemlean
program was written. This is not a strict closure.
