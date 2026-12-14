# m1-extract-h773-fifth-pole-determinant-independence: mechanical micro-ledger for h773 under H7

Read-only extraction. This file writes no proof program and edits no existing file. It splits
the exact claim of child `h773-fifth-pole-determinant-independence` under parent **H7** into
elementary obligations with one proof step each, and it names every piece that is not eligible
and why. It claims no strict closure.

## Sources read

- [`h773-fifth-pole-determinant-independence.md`](h773-fifth-pole-determinant-independence.md)
  and [`h773-fifth-pole-determinant-independence.chem.py`](h773-fifth-pole-determinant-independence.chem.py),
  the whole child.
- [`H-README.md`](H-README.md), the H7 leaf table (h773: "proved-conditional", "One `sorry`
  (Taylor and mod-`p` step). Five joins; form of `F6` from note 129, not read.") and the
  "Which H nodes are closed" row H773 ("One `sorry` and five joins").
- [`m1-micro-inventory.md`](m1-micro-inventory.md), the H7 list, which records the child as
  non-strict.

I did not reopen note 187, note 129, note 130, or `b_apsidal_reflection.chem.py`. They are the
child's read joins J1 and J4; nothing eligible rests on them. I ran the child's program once,
read-only, to confirm its status: 5 theorems, 1 resting on `sorry`
(`taylor_functionals_separate_span_from_F6`), 2 resting on assumptions, and `--sorries` lists
only that `sorry`. Note 187 section 4 is the source of join J1 and is DROPPED below.

## The exact claim of h773

Under joins J1 to J5, and with `n, l, A, C` in a number field `K` containing `i`, `nl != 0`,
`n^2 != l^2`, `A, C` not both zero, and

    P+ = n(1-u^2) + 2lu,   P- = n(1-u^2) - 2lu,   R = 1+u^2,   F6 = [A P+^2 + C P-^2] / R^5,

    Q_i  = (n+il)^2 A + (n-il)^2 C,
    Q_-i = (n-il)^2 A + (n+il)^2 C,

the child claims:

1. the coefficient of `(u-i)^-5` in `F6` is `Q_i / (8i)` and of `(u+i)^-5` is `-Q_-i / (8i)`;
2. **Claim D.** If `nl != 0`, `n^2 != l^2`, and `Q_i = Q_-i = 0`, then `A = C = 0`; hence with
   `A, C` not both zero, at least one of `Q_i, Q_-i` is nonzero;
3. **Claim E.** For `g` in the span `V` and `c` in `K`, `g + c*F6` has pole order exactly 5 at
   `u = i` if `c*Q_i != 0`, and at `u = -i` if `c*Q_-i != 0`;
4. `F6` is not in `V`, and `V + K*F6` has dimension `dim V + 1`;
5. a finite family of Taylor coefficients at `u = 0` annihilates `V` and not `F6`;
6. modulo every sufficiently large selected prime the separation persists, so the contradiction
   with the tie in note 187 holds.

Items 1 to 3 are field algebra with the complex unit `i`; the child shows them by hand and, for
the real part, by program. Items 4 to 6 are the `sorry`. The ledger below separates the exact
real-arithmetic content from the pieces that need `i`, pole orders, function spaces, or primes.

## Notation

`x = n^2 - l^2`, `y = 2*n*l`. The complex numbers `A, C` have real parts `a1, a2` and `c1, c2`:
`A = a1 + i*a2`, `C = c1 + i*c2`. The four real linear forms that the child's program uses are

    L1 = x*a1 - y*a2 + x*c1 + y*c2,      L2 = x*a2 + y*a1 + x*c2 - y*c1,
    L3 = x*a1 + y*a2 + x*c1 - y*c2,      L4 = x*a2 - y*a1 + x*c2 + y*c1.

`L1, L2` are the real and imaginary parts of `Q_i`; `L3, L4` those of `Q_-i`, with
`(n+il)^2 = x+iy` and `(n-il)^2 = x-iy`. The program's three display theorems are T1
(`determinant_is_eight_i_nl_times_n2_minus_l2`), T2
(`the_two_pole_coefficients_split_into_sum_and_difference`), T3
(`both_fifth_order_poles_vanish_only_if_A_and_C_vanish`); its quadratic theorem is T4
(`quadratic_zero_is_at_i_only_if_discriminant_vanishes`). All four are shown; T3 and T4 rest on
satisfiable real `given` hypotheses.

## Eligible obligations

Each row is a self-contained implication over real numbers. The hypotheses are exact scalar
antecedents; no row assumes the claim it proves, a join, or a complex number. `shown` means the
exact identity or implication is checked by the child's program; `rule` means it uses the same
substitution, product, division and order rules and was not separately run, since this
extraction writes no program.

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
|---|---|---|---|---|---|
| H773-01 | `x = n^2 - l^2`, `y = 2*n*l`, `(n*l)^2 > 0`, `(n^2 - l^2)^2 > 0` | `x^2 > 0` and `y^2 > 0` | `x^2 = (n^2-l^2)^2 > 0`; `y^2 = 4*(n*l)^2 > 0` since `4 > 0` | turns `nl(n^2-l^2) != 0` into the antecedents `x^2>0, y^2>0` | rule · substitution and positive product |
| H773-02 | none | `4*(n^2 - l^2)*(2*n*l) = 8*n*l*(n^2 - l^2)` | commute and associate; `4*2 = 8` | the imaginary coefficient `4xy` of the determinant | shown · T1 |
| H773-03 | none | `(x^2 - y^2) - (x^2 - y^2) = 0` | identical terms cancel; the real part of `(x+iy)^2 - (x-iy)^2` | the real part of the determinant vanishes | shown · T1, second `show` |
| H773-04 | none | `L1 + L3 = 2*x*(a1 + c1)` | add `L1, L3`; `-y*a2 + y*a2 = 0`, `y*c2 - y*c2 = 0`, collect `2x*a1 + 2x*c1` | real part of `Q_i + Q_-i` | shown · T2 |
| H773-05 | none | `L2 + L4 = 2*x*(a2 + c2)` | add `L2, L4`; cancel `y*a1` and `-y*c1 + y*c1` | imaginary part of `Q_i + Q_-i` | shown · T2 |
| H773-06 | none | `L3 - L1 = 2*y*(a2 - c2)` | subtract; `y*a2 - (-y*a2) = 2y*a2`, `-y*c2 - y*c2 = -2y*c2` | real part of `Q_i - Q_-i` | shown · T2 |
| H773-07 | none | `L2 - L4 = 2*y*(a1 - c1)` | subtract; `y*a1 - (-y*a1) = 2y*a1`, `-y*c1 - y*c1 = -2y*c1` | imaginary part of `Q_i - Q_-i` | shown · T2 |
| H773-08 | `x^2 > 0`, `L1 = 0`, `L3 = 0` | `a1 + c1 = 0` | H773-04 gives `L1 + L3 = 2x(a1+c1) = 0`; divide by `2x != 0` | Claim D | rule · T2 with T3's combination |
| H773-09 | `x^2 > 0`, `L2 = 0`, `L4 = 0` | `a2 + c2 = 0` | H773-05 gives `2x(a2+c2) = 0`; divide by `2x != 0` | Claim D | rule · T2 with T3's combination |
| H773-10 | `y^2 > 0`, `L1 = 0`, `L3 = 0` | `a2 - c2 = 0` | H773-06 gives `2y(a2-c2) = 0`; divide by `2y != 0` | Claim D | rule · T2 with T3's combination |
| H773-11 | `y^2 > 0`, `L2 = 0`, `L4 = 0` | `a1 - c1 = 0` | H773-07 gives `2y(a1-c1) = 0`; divide by `2y != 0` | Claim D | rule · T2 with T3's combination |
| H773-12 | `a1 + c1 = 0`, `a1 - c1 = 0` | `a1 = 0` and `c1 = 0` | add to get `2a1 = 0`; subtract to get `2c1 = 0`; `2 != 0` | Claim D, first pair | rule · linear solve as in T3 |
| H773-13 | `a2 + c2 = 0`, `a2 - c2 = 0` | `a2 = 0` and `c2 = 0` | add to get `2a2 = 0`; subtract to get `2c2 = 0` | Claim D, second pair | rule · T3 |
| H773-14 | `x^2 > 0`, `y^2 > 0` | `(4*x*y)^2 > 0` | `(4xy)^2 = 16*x^2*y^2`; `16 > 0`, `x^2 > 0`, `y^2 > 0` | real shadow of `det = 4ixy != 0` | rule · positive product |
| H773-15 | `s = w^2`, `Gw = A*(1-s) + 2*J*w`, `Gmw = A*(1-s) - 2*J*w` | `Gw*Gmw = A^2*(1-s)^2 - 4*J^2*s` | `(U+V)(U-V) = U^2 - V^2` with `U = A(1-s)`, `V = 2Jw`; `w^2 = s` | product form of `G(i)G(-i)` | rule · difference of squares |
| H773-16 | `s = -1` | `A^2*(1-s)^2 - 4*J^2*s = 4*(A^2 + J^2)` | substitute `s = -1`: `4A^2 + 4J^2` | value `G(i)G(-i)` | shown · T4 |
| H773-17 | `s = -1`, `A^2 + J^2 > 0` | `A^2*(1-s)^2 - 4*J^2*s > 0` | H773-16 writes it `4(A^2+J^2)`; `4 > 0` and the sum is above 0 | `G(i)G(-i) != 0`, the `±i` exclusion | rule · H773-16 and positive product |
| H773-18 | `s = -1`, `C^2 + D^2 > 0` | `C^2*(1-s)^2 - 4*D^2*s > 0` | H773-15 to H773-17 with `A, J` renamed `C, D` | `F(i)F(-i) != 0`, the same for `F` | rule · renaming |
| H773-19 | `x^2 > 0`, `y^2 > 0`, `a1^2 + a2^2 + c1^2 + c2^2 > 0` | `L1^2 + L2^2 + L3^2 + L4^2 > 0` (forms spelled out below) | contrapositive of Claim D: if the sum were 0 all four forms vanish, H773-08 to H773-13 give `a1=a2=c1=c2=0`, against the positive sum | at least one of `Q_i, Q_-i` nonzero | rule · contrapositive of H773-08 to H773-13 |

The conclusion of H773-19 is the explicit sum of squares

    (x*a1 - y*a2 + x*c1 + y*c2)^2 + (x*a2 + y*a1 + x*c2 - y*c1)^2
  + (x*a1 + y*a2 + x*c1 - y*c2)^2 + (x*a2 - y*a1 + x*c2 + y*c1)^2  >  0.

H773-01 and H773-14 to H773-19 are over real scalars. H773-01 uses the child's `nl != 0` and
`n^2 != l^2` as exact antecedents in the squared form that chemlean can state; it does not
assume them as a conclusion. H773-19's hypothesis `a1^2 + a2^2 + c1^2 + c2^2 > 0` is exactly
"`A, C` not both zero" over the reals.

## Coverage of the claim

- **Item 1, the pole coefficients.** The exact complex statement is not a chemlean statement:
  `i` is not a type, and `i^2 = -1` is not a satisfiable `given` over the reals. Its real
  arithmetic is H773-02 to H773-07 (the four linear forms and the determinant's real and
  imaginary parts) and H773-08 to H773-13 (their joint vanishing). The evaluation at `±i`, the
  powers `(u∓i)^5 = ±32i`, and the unit factor `1/(8i)` are D-PRESENTATION.
- **Item 2, Claim D.** H773-01 turns `nl(n^2-l^2) != 0` into `x^2>0, y^2>0`. H773-08 to
  H773-13 are exactly T3, whose conjunction is `a1=a2=c1=c2=0`. H773-14 is the real shadow of
  the nonzero determinant. H773-19 is the "at least one nonzero" consequence. The child needs
  only "`A, C` not both zero"; H773-19 uses that weaker antecedent, not `A != 0` and `C != 0`
  separately.
- **Item 3, Claim E.** D-ORDER. It compares pole orders of rational functions and consumes
  D-JOIN2.
- **Item 4, `F6` not in the span.** D-SPAN.
- **Item 5, the Taylor family.** D-TAYLOR. This is the child's one `sorry`.
- **Item 6, persistence mod primes.** D-MODP.
- **Degenerate cases.** D-DEGENERATE: `n=0`, `l=0`, `n=±l` are excluded by the child's own
  hypotheses and stated as a limit, not as cases of the claim.
- **Non-real `n, l`.** D-NONREAL.

Every clause of the claim is either an eligible row or a named dropped piece. Nothing is left
unaccounted for.

## DROPPED (ineligible, with reason)

**D-PRESENTATION.** The use of the complex unit `i`: evaluating `P±` at `±i`, the powers
`(u+i)^5 = 32i` and `(u-i)^5 = -32i`, `Q_i` and `Q_-i` as complex numbers, the coefficient
factor `1/(8i)`, and its unit `8i != 0`. Reason: complex numbers are not a chemlean type, as
the child itself says. `given` needs a satisfiable real case, so `i^2 = -1` cannot be assumed
of a real unknown, and `read_claim` admits only real polynomial comparisons. This is a join of
presentation, not of substance; the substance is H773-02 to H773-13 and H773-19.

**D-JOIN1.** The form `F6 = [A P+^2 + C P-^2]/R^5`, taken from note 187 section 4, which rests
on note 129 (4), not read. Reason: cited mathematical source and unproved read-only join.

**D-JOIN2.** The span `V` is finite dimensional, and every `g` in `V` has a pole of order at
most 4 at `u = ±i` (note 187 gives at most 3; the child uses at most 4). Reason: a read-only
join about pole orders of rational functions. H773-15 to H773-18 only exclude the quadratics'
own zeros at `±i`; they do not give the order bound. Claim E needs D-JOIN2.

**D-JOIN4.** That the denominators `G` and `F` of `A_a` and `B_1` are the quadratics
`A(1-u^2)+2Ju` and `C(1-u^2)-2Du`, with `A^2+J^2 != 0` and `C^2+D^2 != 0`, read from note 187
section 2. Reason: the polynomial identities H773-15 to H773-18 are eligible, but the physical
identification and the nonzero facts are a read join.

**D-ORDER.** Claim E: the pole of `g + c*F6` has order exactly 5 at `i` when `c*Q_i != 0` and at
`-i` when `c*Q_-i != 0`, and the disjunction that one of the two points is hit. Reason:
comparison of Laurent orders of rational functions, outside chemlean's scalar fragment, and it
consumes D-JOIN2. H773-19 gives "at least one nonzero" but not the order statement.

**D-SPAN.** `F6` is not in `V`, and `V + K*F6` has dimension `dim V + 1` (section 4). Reason:
it consumes D-ORDER and D-JOIN2 and argues about finite-dimensional function spaces, not scalar
inequalities.

**D-TAYLOR.** Section 5 and the child's one `sorry`
`taylor_functionals_separate_span_from_F6`: a basis `v1..vr` of `V`, the common denominator
`D0 = R^5 * G^a * F^b`, `D0(0) = A^a C^b != 0`, the degree bound `deg P_w <= d`, injectivity of
`tau_N` (`P_w` of degree at most `N` vanishing mod `u^(N+1)` is zero), the rank `r+1` minor
`Delta`, the functional `L` with `L(v_j) = 0` and `L(f) = Delta != 0`, and `k! * t_k` for
derivatives. Reason: rational functions, a polynomial object with a degree, matrices and
determinants, and derivatives are none of them chemlean types; only scalar polynomial
comparisons are. `D0(0) != 0` also uses D-JOIN4. This is exactly the `sorry` the child holds.

**D-MODP.** Section 6: the ring of `S`-integers, units, reduction modulo primes, the nonzero
minor surviving all but finitely many primes, Cramer's rule, and the residue-field case.
Reason: modular arithmetic and a cited textbook method (Cramer's rule), outside chemlean's
fragment; it consumes D-TAYLOR and the unit `8i*nl*(n^2-l^2)` of D-PRESENTATION.

**D-DEGENERATE.** `n = 0`, `l = 0`, or `n = ±l`. Reason: the child's hypotheses `nl != 0` and
`n^2 != l^2` exclude them, and section 8 states that `F6` may lie in the span there. They are
not cases of this claim but a stated limit. This ledger may not add them, and it does not.

**D-NONREAL.** Non-real `n, l` in a general number field `K`. Reason: the eligible rows are
real-arithmetic shadows in real `x, y, a1..c2`. The child's hand argument over a general field
containing `i` (section 2) is not a real scalar identity, and non-real `K` is not a chemlean
type. The child says the hand argument covers it; that is a read hand join, dropped here.

**D-NUM.** Any float run or numerical order test. Reason: the child uses none as proof, and
this ledger uses none. The program report "5 theorems, 1 `sorry`" is a run, not evidence for
the claim.

**D-A06, D-A15, D-WAVE.** Empty for this child. h773 uses no definite integral or FTC (A06), no
symbolic trigonometry or `pi` (A15), and no wave-integral composition or phase averaging.

## What this does and does not do

This file isolates 19 eligible elementary obligations. Six are the exact real identities that
the child's program shows in T1 and T2 (H773-02 to H773-07); H773-16 is the quadratic theorem
T4; and the bundled T3 is the conjunction of H773-08 to H773-13, which are marked `rule` only
because this file splits the one theorem into its steps. The rest compose the same
substitution, product, division and order rules and were not separately run. Together they
supply the full real arithmetic of the determinant and of Claim D, including the "at least one
nonzero" form. They
do not prove the coefficient factor `1/(8i)`, Claim E, the span exclusion, the Taylor family, or
the mod-`p` persistence. The form of `F6`, the span and its pole orders, the quadratics'
provenance, the pole-order comparison, the function-space and Taylor argument, and the prime
reduction remain in DROPPED, unweakened and unproved. No existing file was edited and no
chemlean program was written for this extraction. This is not a strict closure.
