# h4: the characteristic-zero lift of the second p-adic digit

Leaf `h4-k9-uc-characteristic-zero-lift` (serves k9-uc; supplies K5 of
[r3-k9-uc-ub-order-eight-nine-rows](r3-k9-uc-ub-order-eight-nine-rows.md) section 6.4).
Program: [h4-k9-uc-characteristic-zero-lift.chem.py](h4-k9-uc-characteristic-zero-lift.chem.py)
(exact integer and rational arithmetic; the analysis is by hand).

**Status: reduced.** The lemma is reduced to four named `sorry`s (S1a, S1b, S2, S3). The
linear algebra that turns finite-stage solvability into one common solution is proved in
full (Lemmas A to C). The concrete algebra that keeps the logarithm fixed and kills the
p-dependent scalars is proved in full and checked in the program. The open core is the
census: that the second-digit shapes and their unknown scalars are the same finite set for
every index `n`, with no `n`-dependent correction from the `n` exceptional divisions. This
is `sorry` S1b; the companion `sorry` S1a is the assembly of the `n` equations into one
generating identity, read from r2-g6b join 6. A literal phrase in r3's K5 is replaced here:
the second digits are not demonstrably reductions of fixed elements of the number field, so
they are relaxed to free unknowns; the relaxation is carried through and does not hurt the
parent obstruction, because the p-dependent scalars are all no-log.

## Joins made by reading or by hand (no program checks them)

* **J1.** Note 129 sec 2 (read): the recursion `chi = delta^-1[(1-M)H1 + {Z0,chi}]`, the
  budget, and the surviving-row inequality `2r+b+3a+2(L-p+b+a)+3loss+d <= 6` of (2). The
  inequality contains no `j` and no `p`.
* **J2.** Note 129 sec 4 (read): the leading rows at order `N(j+1)` are the `r=1,L=p+2` and
  `r=3,L=p` rows; each `f B` division is by `sigma i p` at the circle; the `r=3` coefficient
  is integral and independent of `j`; `p^j J` is integral through `N` and vanishes mod `p`
  below `N-1`.
* **J3.** Note 129 sec 5 (read): for a fixed finite list of equations, solvability at
  infinitely many primes gives one common characteristic-zero solution (the first-digit
  compactness used in (5)).
* **J4.** Note 187 sec 2 (read through its statements in the r3 and h4 leaves, not this pass
  in the note): the chart `Y(u)=(1-u^2)N+2uP`, `R=1+u^2`, `aT=u+u^3/3`, `G=A(1-u^2)+2Ju`,
  `F=C(1-u^2)-2Du`, `A=N.g+`, `C=N.g-`, `J=P.g+`, `D=P.g-`.
* **J5.** K4 / r3 sec 6.3 (read; the arc variation part is only outlined there and in
  [h4-k9-uc-ub-monodromy-nonzero](h4-k9-uc-ub-monodromy-nonzero.md)): at `a=0` every
  valuation `-j` term other than the leading `p`-parts is rational in `u` with poles only at
  `R=0`, so its time convolution has logarithms only at `u=+-i` and is analytic at a zero
  `u0` of `G`. Shared, not owned here: `sorry` S3.
* **J6.** r2-g6b-order-seven-row joins 5 and 6 (read): the weights `(e.g_sigma)^p` are frozen
  to their constant-point values up to `t`-degree `p`, and the equations at all `t`-degrees
  assemble into one identity of functions in `(t,T)`.
* **J7.** r3 sec 6.4 and 6.5 (read): subtracting a null solution of the first digit, the
  second-digit right side is a polynomial in `T` of degree at most one; the first-digit
  unknowns are `C_+,C_-` and the `r=3` scalars; `Dbar` is fixed.
* **J8.** h77 join 3 (read through the monodromy leaf): on `U_b`, `A=C=N1/2`; the phase
  convention is not checked (residual R3).
* **J9.** By hand: a rational function of `u` is single-valued, so its monodromy at `u0` is
  zero. A single time convolution of a rational function with poles only at `+-i` is analytic
  at `u0`, so its monodromy there is zero too.
* **J10.** By hand: about a simple zero `u0` of `G`, `log G` gains `2 pi i`, and `u0 != +-i`
  so `H_+` is analytic at `u0`; hence `Mon(L_+) = 2 pi i A H_+(u)`.

Sources read this pass: note 129 in full (sections 1 to 7); leaves
`r3-k9-uc-ub-order-eight-nine-rows` (sections 0 to 8), `r2-g6b-order-seven-row` (the joins
list), `h4-k9-uc-ub-monodromy-nonzero` (in full), the docstrings of
`h4-k9-uc-second-digit-fixed-part`, `h4-k9-uc-selected-prime-transfer`,
`h4-k9-uc-complete-row-universe`; `H-ROUND3.md` (k9), `H-README.md`, `H-ROUND2.md` (G6b),
`LEAF_B.md` H/H6/H7. Quoted only, nothing resting on them: notes 74, 127, 128, 130, 187
(the chart formulas of J4 are taken through the leaves, not from the note), 181. No outside
source. No float run; every number below is exact. (Earlier passes read note 129 sections 2,
4, 5 only; this pass read the whole note.)

## 0. The lemma, and its place

r3 proves that at `a=0`, on an exact `U_b` arc with `alpha != gamma`, `N1 != 0`, `nl != 0`
and `0<n^2<1/2`, the order `N(j+1)` equation has a second p-adic digit carrying a fixed
logarithm. The monodromy of that logarithm is nonzero, so `J=0` fails. The step r3 left open
(K5, sec 6.4) is the passage from "the second-digit equations hold mod `p` for all good
primes" to "one characteristic-zero generating identity holds". The monodromy argument needs
that identity, because a polynomial in `T` has zero monodromy while the fixed logarithm does
not.

The lemma to prove is therefore:

> **K5'.** Let `A` be an exact `U_b` arc as above, with `a=0`. Suppose `J = 0` on `A`.
> Then near `T=0` there is an identity of characteristic-zero analytic functions
> `sum_i u_i phi_i(T) = P(T)`, where the `phi_i` are finitely many fixed analytic functions,
> the `u_i` lie in the number field `K` of the arc, `P` is a polynomial of degree at most one,
> one of the `phi_i` is the fixed logarithm `F(T) = kappa A(ell_+(u(T)) - ell_+(0)) H_+(u(T))`
> with a fixed nonzero constant `kappa`, and every p-dependent second-digit scalar enters only a `phi_i` that is
> rational in `u`, hence has zero monodromy at every zero `u0` of `G`.

r3's K5 claims more: that "all coefficients are reductions of fixed elements of `K`" and that
the second-digit unknowns "do not depend on `j`". Section 1 shows the first claim is unsafe as
stated; we replace it by a relaxation that is proved to keep the conclusion. Sections 2 to 6
prove the corrected lift K5' modulo the four `sorry`s named in section 7 (S1a, S1b, S2, S3).
Section 5 carries the order-nine obstruction through.

## 1. The Fermat second digits are p-dependent: why the coefficient claim is relaxed

The leading row carries the factor `G_sigma^p R^(-2p)`, which at the launch equals `A^p`
with `A = G_sigma(0)`. Mod `p`, `A^p = A` (Frobenius at the constant point). At the second
digit it is not `A`: writing `A^p = A(1 + p q)`, the scalar `q = (A^(p-1)-1)/p` is the
Fermat quotient of `A`, which varies with `p`. It is not manifestly the reduction of a fixed
element of `K`, and whether any element of `K` reproduces it at every good `p` is not shown
either way (the paragraph on the CRT system below states this carefully).

The program checks this concretely (`the_fermat_second_digit_is_not_a_fixed_function_of_the_base`):

| base `A` | prime `p` | `(A^p-A)/p mod p` |
|---|---|---|
| 2 | 5 | 1 |
| 3 | 5 | 3 |
| 2 | 7 | 4 |
| 2 | 1093 | 0 (Wieferich) |
| 2 | 3511 | 0 (Wieferich) |

So `q_p` takes the values 1, 3 and 4 at `p = 5, 5, 7` (the first two for different bases)
and 0 at the two Wieferich primes. No single small rational satisfies `q_p ≡ k mod p` at
these primes (`k ≡ 1 mod 5`, `k ≡ 0 mod 1093`, `k ≡ 0 mod 3511` and `k ≡ 4 mod 7` is a
consistent CRT system but its first solution is large; whether some element of `K` reproduces
`q_p` at every good `p` is not shown either way). r3 asserts such fixed reductions exist; we
do not rely on the assertion. The same uncertainty applies to the second digit of `Dbar`
(through `M_(p+2)`), to the `(e.g_sigma)^p` correction, and to the mod-`p^2` Legendre and
Frobenius corrections. **So K5's sentence "all coefficients are reductions of fixed elements
of `K`" is not safe as stated.**

The correction is to **relax** the system: move every p-dependent scalar to the unknown
side. A p-dependent scalar is a single number for each `p`, so it becomes one `K`-unknown
(a column), not an infinite family. A relaxation only enlarges the solution space, so it is
valid; and the program's
`the_second_digit_log_coefficient_does_not_see_the_free_scalars` shows the relaxation is
sound for the monodromy: the coefficient of the logarithm is `A H0`, built from `A` and the
first-digit `C^(0), D^(0)` only, while the p-dependent scalars (`q`, the second-digit
`D^(1)`, the Legendre/Frobenius scalars) multiply only the no-log part `A(N1 + q N0)`. So
freeing them cannot cancel the logarithm.

This is the sense in which the correction is carried through: it replaces r3's wording by a
relaxed statement K5', which is what the monodromy argument uses, and the parent obstruction
survives. Nothing here asserts the relaxed solution equals the arc's p-adic data; it asserts
only that the relaxed system would have a `K`-solution, which is then analytically
impossible.

## 2. The relaxed system over the number field

Fix the arc and its number field `K`. Choose a good prime `p` (outside the finite bad set of
section 4 and of note 129). The second-digit equation at index `n=j+1` is the coefficient of
`p` in the p-adic expansion of the order-`N(n)` equation after the first-digit carry is
removed (r3 sec 6.1). Expanding each leading row,

    G^p R^(-2p) = A^p(1 + p ell + O(p^2)),   H_sigma = H0 + p H1 + O(p^2),
    A^p = A + p A q + O(p^2),
    G^p R^(-2p) H_sigma = A H0 + p[ A(ell H0 + H1) + A q H0 ] + O(p^2),

with `H0 = C^(0) R^-3 + D^(0) Y3^2 R^-5` and `H1 = C^(1) R^-3 + D^(1) Y3^2 R^-5`. The
program checks the separation `A(ell H0 + H1 + q H0) = ell*(A H0) + A(H1 + q H0)`: the
logarithm multiplies only `A H0`.

**The unknowns.** Relaxing as in section 1, the unknowns of the second-digit system are:

1. the second digits of the launch scalars `C_+^(1), C_-^(1), D^(1)` and the `r=3` scalars;
2. the first digits of the valuation `-j` rows (the loss rows and the `b=1` rows other than
   the fixed `F1,F2,F3`);
3. the p-dependent scalars `q` and the mod-`p^2` Legendre/Frobenius corrections, one column
   each;
4. the coefficients of the polynomial `P` (at most two, J7).

**The shapes.** Each unknown multiplies the `n`-th Taylor coefficient of a fixed analytic
function of `T`: `B0^n` of `A R^-3`, `A Y3^2 R^-5`, `A H0`, the loss-row functions and the
arc variations. Summing over `n` with `T^n/n!` packages them into generating functions. So
the system is, formally,

    A u = b,      u in K^M,  M finite and independent of n,      (2.1)

with the `n`-th row the `n`-th Taylor coefficient of `sum_i u_i phi_i - P`. The finiteness
and `n`-independence of `M`, and the fact that the `u_i` are the same unknowns for every
`n`, is exactly `sorry` S1 (steps S1a and S1b of section 3); without it (2.1) is not
finite-dimensional and Lemma C does not apply.

## 3. Why the shape family is finite and j-free (the explicit recursion)

The census is the open core, but its mechanism is checkable and is exactly the sense in which
the task's "j-dependent corrections to exceptional divisions" does not bite at `a=0`.

* **The row types are j-free.** The surviving-row inequality (2) of note 129 sec 2, read as
  J1, is `2r+b+3a+2(L-p+b+a)+3loss+d <= 6`. It contains no `j` and no `p`. At `a=0` its
  integer solutions are a fixed finite set: the program's
  `the_surviving_row_types_form_a_fixed_finite_set` enumerates `33` tuples `(r,b,L-p,loss,d)`,
  with `r<=3`, `b<=4`, `|L-p|<=4`. The enumeration ranges are wider than the inequality
  allows, so the count is exact. In particular only finitely many multipole degrees
  `L = p, p-2, p-4, ...` occur, so only finitely many mass moments `M_L` (Fermat quotients)
  occur as p-dependent scalars.
* **The divisions are exact.** At the constant point of the arc the frequency is exactly
  `sigma p`, and each `f B` division is by `sigma i p` (J2). The power of `p` that multiplies
  `J` at a given index cancels all the divisions of that index exactly, leaving only
  `(-1/(sigma i))^m` with no residual `p`. There is therefore no `(sigma p + epsilon)` expansion
  whose correction would depend on how many divisions occurred. The `r=3` coefficient is
  separately stated independent of `j` (J2).
* **The Bell recursion is j-free.** The `p`-part of `G^p R^(-2p)` obeys
  `B0^m(g) = p g a_m + p^2 b_m` with
  `a_{m+1} = B0 a_m`, `b_{m+1} = g ell1 a_m + B0 b_m`; the program checks the induction
  step (`the_bell_recursion_step_keeps_the_one_digit_form`) and the `m=2` case. The same
  recursion serves every `n`; there is no `n` in it.
* **The arc variations are fixed once the first digit is fixed.** They are data derivatives
  of the outer Kepler flow evaluated at the arc; the first digit is fixed by the compactness
  of J3. Their shape is rational in `u` (J5).

What is **not** shown is `sorry` S1. It splits into two steps, and the split is the honest
one, because the two have different status.

* **S1a (assembly).** The equations at all `n` are the Taylor coefficients of one analytic
  function of `T`, so the sum of generating functions is a single object. This is r2-g6b
  join 6 (read, J6), the sorry `the_rows_assemble_into_one_analytic_identity` there. It is
  not derived in this leaf. Without it there is no one function to take the monodromy of.
* **S1b (finiteness and `j`-independence of the parameters).** The free parameters of the
  second-digit system are finitely many and do not depend on `n`; equivalently no new
  unknown type appears at large `n`, and the scalar attached to a given surviving shape is
  `j`-free. This is what makes `M` in (2.1) finite and `n`-independent.

Partial evidence for S1b, and where it stops. The budget (2) is `j`-free (J1), so the
shape vocabulary is `j`-free at `a=0`: the program's census finds 33 row types, all with
`|L-p| <= 4`. The scalar on a surviving row is a coefficient of the perturbation
expansion, determined by the recursion `chi = delta^-1[(1-M)H1 + {Z0,chi}]` (note 129
sec 2, read) from the fixed input `H1`. Note 129 sec 4 shows the leading coefficient at
order `N(j+1)` is `j`-free — "the input H1 is fixed before any of the j divisions" — and
the `j`-dependence of the leading rows sits in the shape `B0^n`, not in its scalar. What
is **not** written out is the same statement for every valuation `-j` row at every `n`:
that the recursion introduces no `n`-dependent scalar and no new unknown type. The census
of section 3 is the `a=0`, `Delta <= 10` row universe; the earlier leaf
([h4-k9-uc-complete-row-universe](h4-k9-uc-complete-row-universe.md)) censuses that
universe but does not prove that higher `n` adds nothing. If S1b fails, `M` is infinite,
the chain in Lemma A is not finite-dimensional, Lemma C does not apply, and the reduction
genuinely fails — this is a real gap, not a technicality.

## 4. The linear algebra: from finite stages to one solution

These three lemmas are proved in full; the program checks finite instances.

**Lemma A (stabilization).** Let `V` be a finite-dimensional vector space over a field `F`,
and let `S_1 >= S_2 >= ...` be a decreasing sequence of affine subspaces, each the solution
set of a finite linear system. If every `S_n` is nonempty, then the chain stabilizes and
`intersection_n S_n = S_(N0)` is nonempty for some `N0 <= dim V + 1`.
*Proof.* `dim S_n` is a non-increasing sequence of integers, so it is eventually constant,
say from `N0`. Nested affine subspaces of equal dimension are equal, so `S_n = S_(N0)` for
all `n >= N0`. QED. The program checks a concrete chain that stabilizes and one that becomes
empty at a finite stage (`nested_affine_solution_sets_stabilize_or_empty_at_a_finite_stage`).

**Lemma B (rank off a finite prime set).** Let `A` be a matrix over a number field `K` with
finitely many columns `M`; let `r = rank_K A <= M`. There is a nonzero `r x r` minor `Delta`
and a finite set `B` of primes (the primes dividing the denominators of the entries and the
numerator of `Delta`) such that `rank_(F_p)(A) = r` for every `p` not in `B`.
*Proof.* `r` is the largest size of a nonzero minor, so some `r x r` minor `Delta != 0` exists.
For `p` not in `B`, `Delta mod p != 0`, so `rank_(F_p) A >= r`. Conversely every nonzero
mod-`p` minor of `A` is the reduction of a nonzero minor over `K`, so `rank_(F_p) A <= r`.
Hence equality. QED. This holds for an infinite matrix too, because `r <= M` is attained by
some finite set of rows. The program checks the model `[[2,1],[4,3]]` (rank drops at `p=2` only)
and an infinite matrix whose rank `2` is attained by two rows and stays `2` mod `p != 2`
(`a_finite_minor_fixes_the_rank_off_its_prime_divisors`,
`an_infinite_matrix_rank_is_attained_finitely_and_transfers`).

**Lemma C (compactness).** Let `A u = b` be a linear system over `K` with `M` unknowns and
possibly infinitely many rows. Suppose its reduction mod `p` is consistent for infinitely many
primes `p` outside a finite set. Then `A u = b` is consistent over `K`.
*Proof.* Let `r = rank_K A`. By Lemma B, off a finite set `rank_(F_p) A = r`. For each such
`p`, mod-`p` consistency gives `rank_(F_p)[A|b] = r`. So every `(r+1) x (r+1)` minor of the
augmented matrix vanishes mod `p` for infinitely many `p`; a nonzero element of `K` is
divisible by only finitely many primes, so every such minor vanishes in `K`. Hence
`rank_K[A|b] = r = rank_K A`, and the system is consistent over `K`. QED.

Lemma C applied to (2.1) is the "nested solution sets for finite `n` stabilize, lift one
compatible solution" step. It gives a `K`-rational solution, stronger than a p-adic one. The
hypothesis "consistent mod `p` for infinitely many `p`" is supplied by the actual arc: if
`J=0`, then at every good `p` the second-digit equations hold with the p-adic values of the
launch data, which reduce to a mod-`p` solution of (2.1).

## 5. The lift and the monodromy contradiction

Assume `J = 0` on the arc. By Lemma C, (2.1) has a solution `u*` in `K^M`. By Lemma D below,
`u*` gives the analytic identity K5'. Then the fixed logarithm has nonzero monodromy, while
`P` has none: contradiction. Hence `J = 0` is impossible.

**Lemma D (analytic identity).** A solution `u*` of (2.1) yields
`sum_i u*_i phi_i(T) = P(T)` as an identity of analytic functions near `T=0`.
*Proof.* Each `phi_i` is analytic at `T=0` (the launch is not a zero of `G`, `F` or `R`), and
`P` is a polynomial. The `n`-th equation of (2.1) says the `n`-th Taylor coefficient of the
left side equals that of `P`. Two analytic functions with equal Taylor coefficients at `0`
agree near `0`. QED.

**Lemma E (nonzero monodromy).** In the identity of Lemma D the log part is
`F(T) = kappa A(ell_+ - ell_+(0)) H_+(u(T))` with a fixed nonzero constant `kappa` (the
product of the nonzero normalization factors of J10), where `H_+ = H0`, and
`ell(Mon(F)) = 2 pi i kappa A Dbar n l / 4 != 0`. Hence `Mon(F) != 0`.
*Proof.* By J5/J10 the only branching term at `u0` is `log G`; its coefficient is a fixed
nonzero multiple `kappa A H0` of `A H0` by section 1 and 2, where the normalization constant
`kappa` absorbs the time rescaling and the prefactor of J10. On `U_b`, `A = N1/2 != 0`, `Dbar = 3c alpha gamma (alpha^2-gamma^2)/4 != 0`
(alpha != gamma), and `nl = +-n^2 != 0`. The functional `ell(phi) = lim_(u->i)(u-i)^5 phi(u)`
gives `ell(H_+) = Dbar n l / 4`, because `N_+(i) = 4 Dbar (n+li)^2 = 8 Dbar n l i` and
`(2i)^5 = 32 i`. The program checks this exactly at `n=l=3/5`, `Dbar=-1/18`, giving
`ell = -1/200 != 0` (`the_log_has_a_nonzero_order_five_pole_at_u_equals_i`,
`the_log_numerator_u_coefficient_is_four_a_d_n_l`). QED.

The log coefficient is independent of the first-digit `C^(0)`: the `C R^2` term of
`N_+` vanishes at `u=i`, so `ell` samples only `Dbar`. This is why the kernel ambiguity of
the first digit (the polynomial `P`) cannot change the monodromy value.

**Theorem (order-nine obstruction at `a=0`).** On an exact `U_b` arc with `0<n^2<1/2`,
`a=0`, `alpha != gamma`, `N1 != 0`, `nl != 0`, the assumption `J=0` is impossible: it
contradicts Lemma E. Consequently the order `N(j+1)` second digit carries an uncancelled
logarithm at every zero `u0` of `G`, at order nine, below the order-ten pole, and without
using O7, R7c or V4.

*Proof.* Section 0 to 4. The p-dependent second digits are free `K`-unknowns by section 1;
they multiply no-log shapes, so by J9 they do not affect the monodromy of the left side. The
remaining terms are rational, single convolutions, or arc variations (J5), all of zero
monodromy at `u0`. So `Mon(left side) = Mon(F) != 0` by Lemma E. But the right side `P` is a
polynomial, so `Mon(right side) = 0`. Contradiction. QED.

This is the sense in which the theorem "does not assume that O7 or R7c has vanished": the
census at `a=0` and `Delta <= 10` used above is disjoint from the order-seven and order-ten
rows. The two excluded cases agree: equal masses give `Dbar=0`; coplanar launches give
`n=l=0` and `Y3=0`, killing the log coefficient.

## 6. What is genuinely open, restated

The obstruction now rests on:

* **S1a (assembly).** For every `n`, the second-digit equation at `a=0` is the `n`-th
  Taylor coefficient of one analytic function of `T`, so all `n` assemble into one
  generating identity (r2-g6b join 6, read). Read, not derived here.
* **S1b (census completeness, the open core).** The second-digit equation at `a=0` uses
  only the finite shape vocabulary of section 3, with the same `K`-unknowns for every `n`.
  In particular no new unknown type appears at large `n`, and no division correction
  depends on `j`. The `j`-free budget (2) and the exact division J2 are strong evidence,
  and the `Delta <= 10` census is done, but completeness for all `n` is not re-derived
  here. If S1b fails, the unknown space is infinite-dimensional, Lemma C does not apply,
  and the obstruction may fail; this is a real gap, not a technicality.
* **S2 (first-digit kernel and the polynomial).** Subtracting a null solution of the first
  digit gives a right side `P(T)` of degree at most one (J7). The degree bound and the
  matching of the arc's first-digit data to the compactness solution are read, not derived.
  It does not affect the monodromy value (section 5), only the existence of `P`.
* **S3 (arc variations).** The arc-variation terms are rational in `u`, hence single-valued
  at `u0` (J5). r3's K4 outlines this; it is shared with the monodromy leaf and not owned
  here.

Residuals outside the lemma:

* **R1.** `a>0` rows. At `a>0` the rows carry `1/G_sigma^a`, whose time integrals branch at
  `u0` with coefficients proportional to unknown scalars; the fixed logarithm is then not
  isolated and the obstruction is open (the `positive_taylor_degree_is_open` `sorry` of
  `h4-k9-uc-second-digit-fixed-part`). The present leaf is stated at `a=0`, matching r3.
* **R2.** The boundary `n^2 = 1/2` (`P2 = 0`, `F(-u)=G(u)`), the monodromy leaf's R1.
* **R3.** The phase convention of the weights `A=C=N1/2` (J8), not checked.

## 7. Named sorries

* **S1a.** Assembly of the equations at all `n` into one generating identity (section 3),
  r2-g6b join 6 (read).
* **S1b.** Census completeness uniform in `n` and `j`-independence of the parameters
  (section 3), resting on note 129 sec 2/(2) and sec 4 (read). This is the reduction's
  open core.
* **S2.** The first-digit kernel and the degree-`<=1` polynomial right side (J7, read).
* **S3.** Arc variations rational in `u` (J5, outlined in r3, read).

## 8. Status

Reduced, not closed. Shown in full here, with no `sorry`: the correction of the literal
coefficient claim and the relaxation (section 1), the no-log separation (sections 1, 2), the
three linear-algebra lemmas (section 4), the analytic identity from a solution (Lemma D), and
the nonzero monodromy of the fixed logarithm (Lemma E). Reduced to S1a, S1b, S2, S3: the
assembly (S1a), the finite `j`-free shape family (S1b) and the polynomial right side (S2).
The consequence for the parent is Theorem of section 5: order nine is an obstruction at
`a=0`, conditional on S1a, S1b, S2, S3.

Strict closure: **no.** S1b is an open reduction; S1a, S2 and S3 are read joins; R1 to R3
are open. A second agent has not checked the whole argument.

## 9. Checks

`uv run chemlean three_bodies/leaves/h4-k9-uc-characteristic-zero-lift.chem.py` reports
`ok (10 theorems)`. `uv run chemlean --sorries` on the same file reports the same, with no
theorem resting on a `sorry`: the program contains none. It checks exact integer and rational
facts only, and no analysis, orbit, residue or normal form. Ruff, pytest and
`--sorries` on `general_theorem.chem.py` belong to the final judge and were not run. No file
outside this leaf's `.md` and `.chem.py` was written; no round-1/2/3 leaf was edited.