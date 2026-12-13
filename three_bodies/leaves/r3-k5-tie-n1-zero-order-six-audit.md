# r3: the order-six pole of note 187 when N1 = 0 (audit)

Status: **proved-conditional** (kind: reduction). Every algebraic step is shown and
[the program](r3-k5-tie-n1-zero-order-six-audit.chem.py) checks the scalar and polynomial parts
(11 theorems, 3 named `sorry`). What remains are the read joins J1 to J5 and three
named `sorry`. The statement is well posed. One sharpening is made in section 6: the
claim holds for every value of the radial scalar, and also for the other sign reading of the tie.

## Joins made by reading, and sources

Nothing here is checked by a program.

* **J1. The list of functions in the formal tie at first order six.** The radial function
  `u/R^3` with an unknown multiple, the `C_sigma/R^3` term, `A_a`, `B_1` for each sign, and
  the fixed term `D*T` of note 129 (4). From note 187 section 4 and note 129 (4). Read.
  The derivation of (4) in note 129 is **only quoted**, not rederived.
* **J2. Weights and branches of `T`.** `T = [A p^2 + C m^2]/R^5`, with
  `p = n(1-u^2)+2lu`, `m = n(1-u^2)-2lu`, weights `A = N.g_+`, `C = N.g_-`.
  Note 187 section 4 and leaf r2-g6b-phase-convention-N1-N2. Read. The sign of the
  relative weight is the open "tie sign" of ROUND2. Section 5 shows the result does not
  depend on it when `N1 = 0`.
* **J3. Axes.** `N`, `P` real in the binary axes, `g_sigma = (1, -sigma i, 0)/2`, so
  `A = (N1 - i N2)/2` and `C = (N1 + i N2)/2`. Leaf r2-g6b-phase-convention-N1-N2 (read);
  note 130 section 2 (skimmed only).
* **J4. Leading scalars.** `A_a` and `B_1` have nonzero leading scalars, and the row scalars
  of note 181 are nonzero at large selected primes. Taken as hypothesis (b) of the task. The
  leaf [r3-k5-tie-a-a-b1-leading-scalars](r3-k5-tie-a-a-b1-leading-scalars.md) is in the tree
  (read in part). It says the `A_a` scalar is **not provable** from the sources (note 130 computes
  the one-tide row only), and that it is not needed: its corrected statement (ii') and independence
  by the highest pole (iii) hold for every subset of the candidates. So hypothesis (b) for `A_a`
  is stronger than what is known. Nothing in this leaf proves it, and the pole argument of
  section 4 below does not use it: it uses only that the first nonzero order is six. The `B_1` part is
  proved in r2-g6b-cplus-minus-nonzero-A-a-B1 (read) given its join 3.
* **J5. `D`.** `D = 3 c M_(p+2)/4`, and `M_(p+2) = alpha gamma (alpha^2 - gamma^2)` mod p.
  Note 129 section 4 (read; the derivation of `D` is quoted).

| Source | Status |
| --- | --- |
| Note 187 sections 2 to 5 | read |
| Note 129 section 4, section 5 up to "(4) at the constant point" | read; (3), (4) not rederived |
| r2-g6b-phase-convention-N1-N2 (md and program) | read |
| r2-g6b-cplus-minus-nonzero-A-a-B1 (md) | read; formula (star) and joins not rederived |
| r2-g6b-sigma-symmetric-set-classification | only its summary in ROUND2 read |
| Note 181 | not reopened; its row scalars are hypothesis (b) |

## 1. The statement

Fix a launch with all hypotheses of note 187 section 1 and `N1 = 0`, so `N = (0, N2, n)`
with `N2^2 = 1 - n^2`. Put `R = 1+u^2`, `A = -i N2/2`, `C = -A`.

**What the tie is.** At the first order `rho` at which a scalar of the finite energy
expansions is nonzero at a large selected prime, the equations for all derivative orders
`j >= 1` say that a finite scalar combination of fixed rational functions of `u` has all
positive Taylor derivatives zero at `u = 0`, hence is constant.

**Claim (audit).** Let `s` be any rational function with pole order at most 4 at `u = i` and at
`u = -i`, and `k` a constant. If `D != 0`, then `D*T + s + k` is not constant, provided
`n l N2 != 0`. In particular it holds with the radial multiple `lam` equal to zero or not.

**Corollary (the gap).** Every step of 187 sections 3 to 5 goes through with `c_+ - c_-` equal
to anything, for `N1 = 0` and for Wieferich-type primes.

## 2. `N1 = 0` is a statement about `C = -A`

From J3, `N1 = 0` gives `A = -i N2/2`, `C = i N2/2 = -A`. And
`|A|^2 = N2^2/4 = (1-n^2)/4 > 0`: `l != 0` and `n^2 + l^2 <= 1` give `n^2 < 1`
(`with_N1_zero_C_is_minus_A_and_A_is_nonzero`). So `A, C` are nonzero, as note 187 needs.
Nothing else in the discriminant, simple zero and no-common-zero facts of the r2 phase leaf
used `N1`: they use only `N.P = 0`, `|N| = |P| = 1` and `(n,l) != (0,0)`.

## 3. The fixed term for `N1 = 0`

With `C = -A` the numerator is

    A p^2 + C m^2 = A (p^2 - m^2) = A (p-m)(p+m) = A (4 l u)(2 n (1-u^2)) = 8 n l A u (1-u^2).

This is a polynomial identity (`numerator_of_the_fixed_term_factors_when_C_is_minus_A`).
So `T = 8 n l A u (1-u^2) / R^5 = -4 i n l N2 u (1-u^2)/R^5`. It is an odd function of `u`.

**Pole coefficients.** At `u = e i` with `e = +1, -1`: `1 - u^2 = 2`, `u(1-u^2) = 2 e i`. The
numerator is `8 n l (-i N2/2)(2 e i) = 8 n l N2 e`, real (`numerator_values_at_plus_and_minus_i_for_N1_zero`).
The other factor of `R^5 = (u-i)^5 (u+i)^5` is `(2i)^5 = 32 i` at `i` and `(-2i)^5 = -32 i`
at `-i` (`the_fifth_order_pole_coefficient_of_the_fixed_term`). So the coefficient of
`(u - e i)^(-5)` in `T` is

    (8 n l N2 e) / (32 i e) = n l N2 / (4 i)        at both points.

This agrees with the task: the coefficient `(n+il)^2 A + (n-il)^2 C = 4 i n l A = 2 n l N2`
at `u = i` and `-4 i n l A` at `-i`; times 4 and divided by `32 i e` it is the same number.
It vanishes only if `n l N2 = 0`, i.e. `n l A = 0`. Under the hypotheses of note 187 `n l != 0`,
and `N2 != 0` by section 2. So **both** fifth-order poles are present and nonzero. (Note 187
only needs one. For `N1 = 0` the determinant condition `n^2 != l^2` is not even used here.)

## 4. The unknown multiple of `1/R^3` absorbs the radial term

List the functions of J1 and their pole order at `u = +-i`, measured by regularity of `R^k f`:

| function | `R^3 f` | order at `+-i` |
| --- | --- | --- |
| radial `phi = a (1/R)'/R`, proportional to `u/R^3` | `u` | 3 |
| `C_sigma / R^3` | `1` | 3 |
| `A_a = R^(2a-2)/G^a`, either sign | `R^(2a+1)/G^a` | 0, since `G(+-i) != 0` |
| `B_1 = a W/(R G^2)`, `W = R'G - R G'` | `R^2 W / G^2` | 1 |
| constants | | 0 |

(`other_functions_have_pole_order_at_most_three_at_the_critical_points` shows the cleared
forms.) `G(+-i) != 0` and `F(+-i) != 0` are in the r2 phase leaf section 4 (they vanish only for
`n = l = 0`). The `F` versions are the same with `F`.

The radial scalar enters only as a coefficient `lam` of `phi`. Whatever `c_+ - c_-` is,
`lam*phi + lam' C/R^3` has pole order at most 3 at both points. Setting `lam = 0` (the case
`N1 = 0`, by formula (star) of r2-g6b-cplus-minus-nonzero-A-a-B1, read, derivation
quoted) or `lam != 0` (`N1 != 0`, non-Wieferich) changes the set of admissible `s` by a
subspace of the set already allowed. So the claim of section 1 is **monotone** in the radial
term: it is proved for the largest span, and then for every smaller one.

**Proof of the claim.** `R^4 (D T + s + k)` is regular at `u = i` if the sum is constant.
But `R^4 s` is regular at `+-i` (pole order at most 4) and `R^4 k` is regular, and
`R^4 T = 8 n l A u (1-u^2)/R` has numerator `8 n l N2 e != 0` over `R`, a pole, at `u = e i`
(`R4_times_the_fixed_term_is_numerator_over_R`, which checks only the identity `R^4 T = nu/R`; the pole counting is by hand). So `R^4 D T` is not regular
at `i` when `D != 0`. Contradiction. QED (given J1, J2).

This also settles "independent of the span of lower pole terms and constants": the span of
all of section 4 is contained in `V4 = {rational functions with pole order at most 4 at both
points} + constants`, and `T` is not in `V4`.

## 5. Sign robustness (the tie sign)

ROUND2 leaves open whether the relative weight is `A, C` or `A, -C` (a sign convention of the
chain rule). For `N1 = 0` this does not matter. With weights `A, -C = A` the numerator is
`A(p^2 + m^2) = 2 A (n^2(1-u^2)^2 + 4 l^2 u^2)` (`numerator_with_the_opposite_relative_sign_factors`),
and at `u = +-i` it is `A * 8 (n^2 - l^2)`, which is nonzero under the hypothesis
`n^2 != l^2` of note 187 (checked in the same theorem, on pairs).
So in **both** readings the order-five pole is nonzero at both critical points. The
full determinant and the real-line discussion of the r2 phase leaf are not needed.

## 6. The rest of sections 3 to 5 of note 187, step by step

* **Section 3 (H772).** Rows 1 and 2 give poles at the zeros of `G` and `F`, which are
  disjoint (`AF - CG = nl u`, no common zero). The radial column is merged and present only if its
  scalar is nonzero. The argument says "the selected functions are independent modulo
  constants, including the merged radial column". Linear independence of a set passes to
  every subset, so dropping the radial column (`lam = 0`) changes nothing. The nonzero
  row scalar is hypothesis (b). Unchanged.
* **Section 4 below six.** The functions are `phi`, `A_a`, `B_1` (J1). The only use of
  `phi` is "its cubic pole cannot cancel". If `phi` is absent, it needs no cancelling. The
  remaining `A_a`, `B_1` are separated at the zeros of `G` (and `F`) by the highest pole
  order: `a` against `2`, a tie `a = 2` only at `delta = 1`, which is order six
  (C1 of r2-g6b-cplus-minus-nonzero-A-a-B1, proved there). At a simple zero `z` of `G` the
  leading Laurent coefficients are `R(z)^(2a-2)/G'(z)^a` and `-a/G'(z)`, nonzero because
  `R(z) != 0` and `G'(z)^2 = 4(A^2+J^2) != 0`. These are `sorry` S3 together with J4 (the
  Laurent step is read from the r3-k5 pole-comparison leaf, where it is also a named `sorry`).
  Hence below six the finite set `{A_a^+-, B_1^+-}` is independent mod constants. If its
  leading scalars are zero at all orders `< 6`, the first nonzero order is six. Unchanged.
* **Section 4 at six.** Sections 3 and 4 above. The step "A finite algebraic linear
  combination of the Taylor derivatives annihilates that span and not the fixed function" is
  linear algebra on a finite-dimensional space (the family `A_a` is finite since `4 + a lam <= 6`
  bounds `a`). Unshown, named `sorry` S2: the functional has algebraic coefficients and
  persists at large primes because `l(T) != 0` is a nonzero algebraic number and `D`
  reduces to a unit (section 7).
* **Section 5 (H774).** It uses only the contradiction of sections 3 and 4 for the two
  series and the dynamical joins of note 186. `N1` does not occur. One caution: for
  `N1 = 0` the clock and physical series are still two series on the same launch;
  nothing in 187 section 5 reads the radial scalar.

## 7. `D` carries no factor `N1`

`D = 3 c M_(p+2)/4` (note 129 (4)). `c` is the fixed constant of `f = c/K`, and
`M_l = alpha (-gamma)^l + gamma alpha^l` (note 129). For an odd prime `p`, `x^p = x` in the
prime field, so `M_(p+2) = -alpha gamma^3 + gamma alpha^3 = alpha gamma (alpha^2 - gamma^2)`.
With `alpha + gamma = 1` this is `alpha gamma (alpha - gamma)`
(`D_is_a_function_of_the_masses_and_not_of_the_launch`, polynomial identity, and a check of the
mod-p values at six primes for `alpha = 1/3`, `gamma = 2/3`; the exact value is `-2/27`). No launch
variable occurs. `D != 0` for large `p` exactly when the inner masses are unequal, as note 187
section 1 assumes. The radial scalar, by contrast, carries `M_p/p` and `N1` (star). So the
two are separate: `D` is the mass-only part, the radial part is the launch part.

## 8. An exact launch with `N1 = 0`

`N = (0, 3/5, 4/5)`, `P = (4/5, -12/25, 9/25)`. Then `|N| = |P| = 1`, `N.P = -36/125 + 36/125 = 0`,
`n = 4/5`, `l = 9/25`, `nl = 36/125`, `n^2 - l^2 = 319/625`, `N2 = 3/5`,
`A = -3i/10`. The pole numerator is `8 n l N2 = 864/625 != 0`
(`exact_launch_with_N1_zero_meets_the_hypotheses`). For `N = (0, 3/5, 4/5)` any real `l` with
`n l (n^2 - l^2) != 0` and `l^2 <= 9/25` works (so that `P1` is real); `9/25` is one rational choice.

## 9. What this does to the gap

ROUND2 item 5 ("the `N1 = 0` and Wieferich cases of note 187"). Result:

* The pole that kills the tie at order six is the order-five pole of the fixed term. It does
  not use the radial scalar, so `c_+ - c_- = 0` (all primes when `N1 = 0`, Wieferich primes
  otherwise) is harmless.
* **The text of note 187 section 4 needs one change in wording:** it must not say "unknown
  multiple of `1/R^3`" with the radial scalar assumed nonzero; the radial term should be
  written as "a multiple (possibly zero) of `phi`". The proof is unchanged.
* **Not covered:** the independence of `A_a` and `B_1` below six rests on J4, and the tie
  sign is bypassed for `N1 = 0` only (section 5). For `N1 != 0` the tie-sign gap of the sigma
  set is not touched by this leaf.

## 10. What is shown, what is not

Shown (given J1 to J3): `C = -A`; the factorisation of the fixed term; the order-five pole
coefficient `n l N2/(4i)` at both points; independence from every function of pole order
at most 4 and constants, with any radial multiple; the other sign reading; `D` has no `N1`;
an exact example.

Not shown: the list J1 (the order-six functions); the functional S2 and its reduction mod
`p`; the nonzero leading scalars of `A_a` and `B_1` (S3, J4; see the note in J4: the `A_a` scalar is known to be unprovable and is not needed); that `T` really is the order-six
function in note 129 (4); dynamics. No float run was used.

Checks: `uv run chemlean three_bodies/leaves/r3-k5-tie-n1-zero-order-six-audit.chem.py` and
with `--sorries`: 11 theorems, three named `sorry` (J1, S2, S3).
