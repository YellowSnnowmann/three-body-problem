# H771 pole-order table for the reflected parabolic chart

Leaf `h771-pole-order-table` (serves H771 to H773, kind computation).
Checks the pole orders that every contradiction in note 187 sections 2 and 3
rests on. Program: [h771-pole-order-table.chem.py](h771-pole-order-table.chem.py).

**Status: proved**, with the joins below made by hand. No `sorry` in the program
(`uv run chemlean --sorries` lists none; 17 theorems, of which the last (`..._cannot_combine_on_the_quadratic_rows`) and the radial
combination are only trivial algebra with no pole content; 4 resting on assumptions,
which are the `given` blocks of orthogonality and of a zero of G).

## Joins made by reading, and sources

Joins that no program checks:

1. **Fourier vectors.** `g_s = (1, -s i, 0)/2` in the binary frame with normal
   `k = e3`, as in note 129 (line 225). Note 187 only says "circular Fourier vectors".
   So `A = (N1 - i N2)/2`, `J = (P1 - i P2)/2`, `C = (N1 + i N2)/2`,
   `D = (P1 + i P2)/2`, `n = N3`, `l = P3`. Hence `C = conj(A)`, `D = conj(J)`.
   N and P are real, orthonormal (since Y.V = 0).
2. **Real to complex.** The theorems are polynomial identities in unknowns that
   chemlean takes as real. An identity true for all reals is a polynomial identity,
   so it holds for complex A, J, C, D, u. Chemlean has no `i`, so values at
   `u = +-i` are read from even polynomials at `s = u^2 = -1` (join 3).
3. **Evaluation at i.** `f(i) f(-i)` for a polynomial f is an even polynomial in u,
   so it is a polynomial `E(s)` at `s = u^2 = -1`. If `E(-1) != 0` then `f(i) != 0`
   and `f(-i) != 0`.
4. **Pole order** at p is (order of the denominator at p) minus (order of the
   numerator at p), read from the identities by evaluation.
5. **Field cancellation.** In a field, `x != 0` and `x y = 0` give `y = 0`.
6. **Quotient rule and chart rule.** `d(R/G)/du = (R'G - RG')/G^2`, and
   `a T = u + u^3/3` gives `du/dT = a/R`, so `d/dT = (a/R) d/du`.
7. **Orthogonal matrix.** The rows and columns of the matrix with columns
   `N, P, M = N x P` are orthonormal. Row relations are used as `given`.

Sources.

- Note 187 sections 2 and 3: **read**. Notes 128, 129, 181: **not re-read**
  for this leaf except note 129's definition of `g_s` (**read**, line 225).
  Note 181 section 5 is used only through 187's citation (**quoted**). Nothing
  here rests on it: the tilt claim it is cited for is re-proved below in
  section 2 from the frame identities.
- `b_apsidal_reflection.chem.py`: **read** (head to tail, **not run**). It checks
  cross-multiplication, forced-root factors and the determinant. This leaf
  does not repeat the determinant.
- Pole order is textbook residue calculus. No outside paper is used.
- The CAS run is sympy 1.14.0 (run from a scratch file, not kept; section 6 gives its output). Its output is
  evidence for the table, and the identities in the program are the proof.

## Verdict on the claims in note 187

Every pole order in the task statement is correct. Two wording points need
repair, and one scalar is not covered by the table.

| Claim in 187 | Result |
| --- | --- |
| `d(1/R)/(R du)` has a cubic pole at `u = i` | true; exactly 3 at both `i` and `-i` |
| `R^2/G^3`, `R^2/F^3`: cubic at their zeros, none at `+-i` | true; order -3 at own zeros, a double zero (order +2) at `+-i`, regular at the other quadratic's zeros |
| `(a/R) d(R/G)/du`, `-(a/R) d(R/F)/du`: double at zeros | true; exactly 2 at own zeros, regular at the other's |
| the same, at most simple at `+-i` | true, and sharper: exactly 1 at `+-i` (it is a pole, not "at most") |
| discriminants `4(A^2+J^2)`, `4(C^2+D^2)` | true; both nonzero, and `|A^2+J^2| = (n^2+l^2)/4` |
| `AD+JC = -nl/2` | true |
| disjoint zero sets | true; in fact `Res(G,F) = -4 (AD+JC)^2 = -n^2 l^2` |
| no zero of G or F at `+-i` | true, but the note's reason ("more directly their discriminants") is not the reason. See 2.3. |

## 1. The frame: A, J, C, D from N and P

The matrix with columns `N, P, M` is orthogonal. Rows 1 and 2 are the
binary-plane axes and row 3 is the normal `k`. So row 3 reads `(n, l, m3)`.

Real and imaginary parts, by hand from join 1:

    Re(A^2+J^2) = (N1^2 - N2^2 + P1^2 - P2^2)/4 = (m2^2 - m1^2)/4
    Im(A^2+J^2) = -(N1 N2 + P1 P2)/2           = m1 m2/2

The first uses `N1^2 + P1^2 + m1^2 = 1` and the same for row 2. The second uses
orthogonality of rows 1 and 2. So

    16 |A^2+J^2|^2 = (m2^2 - m1^2)^2 + 4 m1^2 m2^2 = (m1^2 + m2^2)^2 = (n^2 + l^2)^2,

since `m1^2 + m2^2 = 1 - m3^2 = n^2 + l^2` (column M and row 3). This is the
theorem `the_discriminant_sum_has_modulus_n2_plus_l2_over_four`.
Equivalently `A^2+J^2 = -(M1 - i M2)^2/4`, which the CAS confirms. The same
holds for `C^2+D^2` with `C = conj(A)`, `D = conj(J)`.

So **both discriminants are nonzero exactly when `n^2 + l^2 > 0`**. The
hypothesis `|nl| > 0` of H77 is much stronger. Only this weaker condition is
used for the discriminants.

`|A|^2 = |C|^2 = (N1^2 + N2^2)/4 = (1 - n^2)/4`. If `l != 0` then
`n^2 + l^2 <= 1` gives `n^2 < 1`, so `A != 0` and `C != 0`. This is
`the_projections_A_and_C_do_not_vanish_when_n_l_is_nonzero`. It makes G and F true
quadratics (leading coefficients `-A`, `-C`).

Cross identity. `AD + JC = A conj(J) + J conj(A) = 2 Re(A conj J)
= (N1 P1 + N2 P2)/2 = (N.P - n l)/2 = -nl/2`, since `N.P = 0`. The imaginary
parts of the two terms cancel. Theorem `the_cross_identity_is_minus_n_l_over_two`.

## 2. The two quadratics

`R = 1 + u^2`, `G = A(1-u^2) + 2Ju`, `F = C(1-u^2) - 2Du`, `k = AD + JC`.

### 2.1 Simple zeros

`G' = -2Au + 2J`. Identity: `G'^2 + 4 A G = 4(A^2 + J^2)`.
At a zero z of G this gives `G'(z)^2 = 4(A^2+J^2) != 0`, so the zero is
simple and, `A` being nonzero, there are two distinct ones. Likewise
`F'^2 + 4 C F = 4(C^2+D^2)`. Theorems `the_discriminants_of_G_and_F` and
`a_zero_of_G_or_F_is_a_simple_zero`.

### 2.2 Disjoint zero sets

    k (1-u^2) = D G + J F,        2 k u = C G - A F.

(Theorem `the_cross_multiplier_eliminates_u_and_one_minus_u_squared`.) A common
zero of G and F gives `k(1-u^2) = 0` and `2ku = 0`. With `k != 0` (join 5)
this gives `u = 0` and `u^2 = 1`, which contradict. The identity
`k^2 R^2 = (k(1-u^2))^2 + (2ku)^2` also shows that the only point where both
vanish could be `R = 0`, and `R(0) = 1` shuts out `u = 0`. So no common zero.
Check by resultant: `Res(G, F) = -4 k^2`, which the CAS confirms.

### 2.3 No zero at u = +-i

This is a different identity from the discriminant:

    G(u) G(-u) = A^2 (1-u^2)^2 - 4 J^2 u^2 = E_G(u^2),   E_G(-1) = 4(A^2 + J^2),
    F(u) F(-u) = C^2 (1-u^2)^2 - 4 D^2 u^2 = E_F(u^2),   E_F(-1) = 4(C^2 + D^2).

So `G(i) G(-i) = 4(A^2+J^2)` and `F(i) F(-i) = 4(C^2+D^2)`. Both are nonzero
by section 1. Hence none of `G(+-i)`, `F(+-i)` vanish. Theorem
`neither_quadratic_vanishes_at_plus_or_minus_i`. Both facts rest on the same
quantity `A^2 + J^2`, but note 187's sentence gives the discriminant as the
reason for the second. The discriminant gives distinct roots only. The
identity above, or the Bezout certificate below, gives roots away from `+-i`.
**The claim is true. The justification in 187 should cite this identity.**

Converse direction, the roots of G are not roots of R, with a certificate:

    2(A^2 + J^2) = R (2J^2 - A(Ju - A)) - (Ju - A) G,
    2(C^2 + D^2) = (C + Du)(F + C R) + 2 D^2 R.

If `G(z) = 0` the first gives `R(z) (2J^2 - A(Jz - A)) = 2(A^2+J^2) != 0`,
so `R(z) != 0`. Same for F. Theorem
`a_zero_of_G_is_not_a_zero_of_R_and_likewise_for_F`.

## 3. The pole table

`a` is a nonzero constant. Entries are the order of the function at the point
(negative is a pole). "G-zero" means either of the two zeros of G, and likewise
"F-zero". Identities below, and the CAS in section 6, give each entry.

| function | at `u = i`, `-i` | at the G-zeros | at the F-zeros |
| --- | --- | --- | --- |
| `f1 = d(1/R)/(R du) = -2u/R^3` | -3 | 0 | 0 |
| `R^2/G^3` | +2 | -3 | 0 |
| `R^2/F^3` | +2 | 0 | -3 |
| `(a/R) d(R/G)/du` | -1 | -2 | 0 |
| `-(a/R) d(R/F)/du` | -1 | 0 | -2 |

Reasons, each from an identity in the program.

- **f1.** `d(1/R)/du = -2u/R^2`, so `f1 = -2u/R^3`. The numerator `N = -2u`
  has `N(u) N(-u) = -4u^2 = 4` at `s = -1`, nonzero. `R` has simple zeros at
  `+-i`, so `R^3` has triple ones: order -3 at each of `+-i`. No other
  poles, since `R(z) != 0` elsewhere in the table's points (G-zeros and
  F-zeros are not `+-i`). Theorem
  `radial_function_is_minus_two_u_over_R_cubed_with_nonzero_numerator_at_i`.
- **R^2/G^3.** `R^2` has a double zero at each of `+-i`, and `G(+-i) != 0`
  (2.3), so order +2 there. At a G-zero `z`, `R(z) != 0` (2.2/2.3
  certificate) and `G` has a simple zero (2.1), so `G^3` has order 3 and the
  quotient has order -3. At an F-zero `G != 0` (disjoint, 2.2), so regular.
  `R^2/F^3` is the same with F. This confirms "cubic at their zeros, none at
  `+-i`". Theorem
  `R_squared_over_G_cubed_has_a_double_zero_at_i_and_a_cubic_pole_at_a_zero_of_G`.
- **The second row.** `(a/R) d(R/G)/du = a Q / (R G^2)` with
  `Q = R'G - RG' = 2uG - R G'` (join 6). Identity `Q + R G' = 2uG`
  (theorem `second_row_numerator_agrees_with_two_u_G_modulo_R`). Two cases.
  - At `+-i`: `R` vanishes to first order and `G(+-i) != 0`, so `G^2` is
    regular and nonzero. `Q(+-i) = +-2i G(+-i)` because `R(+-i) = 0`. Their
    product is `4 G(i)G(-i) = 16(A^2+J^2) != 0`, so the numerator is nonzero:
    **exactly a simple pole**. The note's "at most simple" is true and sharp.
    Theorem `second_row_numerator_at_plus_and_minus_i_has_nonzero_product`.
  - At a G-zero `z`: `Q(z) = -R(z) G'(z)`, both factors nonzero (2.1, 2.3). The
    denominator `R G^2` has order 2 there. So **exactly a double pole**.
    Theorem `second_row_numerator_at_a_zero_of_G_is_minus_R_times_G_prime`.
  - At an F-zero, `G != 0` and `R != 0`, so regular. The F row is the same.
- **Radial family, for later use.** With `D1 = (1/R) d/du` the CAS gives the
  order of `D1^r (1/R)` at `+-i` as `-(2r+1)`: -1, -3, -5, -7 for
  `r = 0, 1, 2, 3`. The "fifth-order pole" in note 187 (later in section 4, over R^5) matches r = 2.
  That function is CAS evidence only here, not proved in the program.

Consequences used in 187.

- Section 3 (H772). At `+-i` the radial column has order -3 while the other
  active columns have order >= -1. At each G-zero the three active
  functions have different orders (-3, -2) and nothing else is singular there.
  So the "compare the cubic then the double pole" step is valid with the
  table as written.
- Section 4 (H773). "order-three pole cannot cancel against the other
  functions, all of which have at most a simple pole" is correct. Only the
  functions `R^2/G^3`-type are in the table. The `A_a` and `B_1` families,
  claimed pole orders `a` and 2 at the zeros, are **not** in the task list and
  not checked here.

## 4. The signed-time multipliers

A function of the chart at signed time `-T` is a function of `-u`, because
`u + u^3/3` is odd and `R` is even. Write `Gm(v) = C(1-v^2) + 2Dv`. This is the
`g_-` quadratic at parameter `v`. Then

    F(u) = Gm(-u),     R(-u) = R(u),     Q_F(u) = -Q_Gm(-u),

where `Q_F = 2uF - R F'` and likewise for `Gm`. All three are identities
(theorem `the_reflected_F_row_is_G_minus_at_minus_u_with_the_sign_from_the_chain_rule`).
So `d(R/F)/du (u) = -(R/Gm)'(-u)`. This is the chain rule through `v = -u`.
It follows that

- the sign in the **F row** comes from the chain rule through `v = -u`. The
  signed-time function is `(R/Gm)(-u) = R/F` as a function of `u`. Its
  derivative in `T` is `(a/R) d/du [(R/Gm)(-u)] = -(a/R)(R/Gm)'(-u)`.
  Written with the `Gm` data at `-u` the multiplier is `-a/R`. Written with
  `R/F` in `u`, the same quantity is `(a/R) d(R/F)/du` with plus. Note 187
  writes `-(a/R) d(R/F)/du` with `R/F` in `u`. Whether that minus is this
  chain-rule sign, or an extra sign from a derivative in the residue
  formula (which 187 says may occur), cannot be told from the note. A sign on a whole row does not change any pole order, so the table is
  not affected. It does matter when the row is added to the G row with
  scalar coefficients, so a later computation of coefficients must fix one
  convention. **Flag for 187: the F-row sign is convention-dependent.**
- on the **radial** function the multipliers `+a/R` and `-a/R` act on one
  function `r = 1/R`, which is even. With scalar coefficients `c+`, `c-`,

      c+ (a/R) r' + c- (-a/R) r' = (c+ - c-) (a/R) r'

  (theorem `the_two_signed_multipliers_combine_on_the_radial_function_as_a_difference`).
  So the merged radial column has coefficient **`c+ - c-`**. That is the
  "difference of the two scalar series" in note 187 section 4. If the two
  series are equal at an order, the radial function **is absent** at that
  order. It is not a pole cancelling a pole.
- on the **quadratic rows** there is no such merge: the G row and the F row are
  different functions with disjoint poles, so the multipliers `+a/R`, `-a/R`
  stay with their own rows, and each row's coefficient is its own scalar.

What the table does not give: that `c+ - c-` is nonzero. Note 187 section 3 says
"at least one of these rows must occur" and section 4 uses a cubic pole "at either
critical point". If the radial coefficient is the only active one and `c+ = c-`,
the argument needs a different input. That is a statement about the series of
notes 130 and 181, not about pole orders. It is **open here**; the table does not
decide it.

## 5. Corrected statements for note 187

1. Section 2: replace "None at u = +-i ... More directly their discriminants are
   4(A^2+J^2) ... " by: the discriminants give simple zeros; and
   `G(i)G(-i) = 4(A^2+J^2)`, `F(i)F(-i) = 4(C^2+D^2)` give no zero at `+-i`.
   Both are nonzero iff `n^2 + l^2 > 0`; indeed `|A^2+J^2| = (n^2+l^2)/4`.
2. Section 3: "at most one at `u = +-i`" is exactly one.
3. Section 2: state that the merged radial coefficient is `c+ - c-` and may be
   zero, so the radial column can be absent.

No pole order in the task statement is wrong. No independence-to-dependence flip
comes from the orders computed here.

## 6. The CAS run

Run with `python3 pole.py` (sympy 1.14.0, 2.9 s). The script works from a symbolic
quaternion frame for the identities of section 1, symbolic A, J, C, D for
sections 2 and 3, and three random rational frames for the orders at the
actual zeros (computed by exact Taylor shift and the first nonzero coefficient).

Output, verbatim apart from line wrapping.

    A^2+J^2 + (M1-iM2)^2/4 : 0
    C^2+D^2 + (M1+iM2)^2/4 : 0
    AD+JC + n l/2          : 0
    |A|^2 - (1-n^2)/4      : 0
    M3^2 - (1-n^2-l^2)     : 0
    G(i)G(-i)-4(A^2+J^2): 0
    F(i)F(-i)-4(C^2+D^2): 0
    disc G, F: 4*(A**2 + J**2) 4*(C**2 + D**2)
    G'^2+4AG-4(A^2+J^2): 0
    F'^2+4CF-4(C^2+D^2): 0
    Bezout G: 0
    Bezout F: 0
    k(1-u^2)-(D G + J F): 0
    2ku-(C G - A F)     : 0
    resultant G,F / k^2 : -4   (the first run printed resultant/k^2 as -4*(AD+CJ)**2 in
                                error of label; rechecked: Res(G,F) = -4*(AD+CJ)**2 = -4 k^2)
    trial 0: n,l = 530/567, 125/567; zeros G 2, F 2
       d(1/R)/(R du)      i:-3 -i:-3 G0_0:0 G0_1:0 F0_0:0 F0_1:0
       R^2/G^3            i:2 -i:2 G0_0:-3 G0_1:-3 F0_0:0 F0_1:0
       R^2/F^3            i:2 -i:2 G0_0:0 G0_1:0 F0_0:-3 F0_1:-3
       (a/R)d(R/G)/du     i:-1 -i:-1 G0_0:-2 G0_1:-2 F0_0:0 F0_1:0
       -(a/R)d(R/F)/du    i:-1 -i:-1 G0_0:0 G0_1:0 F0_0:-2 F0_1:-2
    trial 1: n,l = -520/7353, 1945/7353   (same table)
    trial 2: n,l = -1408/1633, -60/1633   (same table)
    radial r = 0..3 order at +-i: -1 -3 -5 -7

The numerical orders at actual zeros are three rational frames and one value of
`a`. They are evidence for the table. The proof is in section 2 and 3 through the
identities above. The scripts' code was run from a scratch directory and is not
kept in the repository; it reproduces from the formulas in this file.

## 7. What remains

- Join 1 (the exact form of `g_s`) is read from note 129. If note 187 means
  another normalisation, A, J, C, D change by a common factor and the table is
  unchanged. A different relative phase between `g+` and `g-` would change
  the identities in section 1 and must be rechecked.
- `c+ - c-` nonzero (section 4) is open and outside this table.
- Orders of `A_a` and `B_1` in note 187 section 4 are outside this leaf.
