# Review of H7 physical normal-form integrality

`strict_closed = false`.

**Verdict: sound-with-fixes.** No counterexample to NF was found. The finite
normal-form and denominator argument survives review, but Lemma NF2 contains a
definite wrong Jacobian entry and an incorrect determinant calculation. These
must be corrected before the claimed exact determinant is justified. This is a
review of a hand proof, not a chemlean certificate or a strict closure.

## Sources checked

I read `h7-physical-normal-form-integrality.md` and
`h7-physical-residues.md` in full, together with notes 74, 126, 129 and 130.
I also checked the finite Lie convention in note 19 section 5, the outer-bracket
order convention in note 122 section 2, and the physical P-RES statements in
`h7-complex-no-arc.md` section 4.

## Defect: the circular Jacobian calculation is internally false

In the matrix `(Jac)` of Lemma NF2, the `(u_y,e_1)` entry is printed as
`2a^-1`. It is `a^-1`. Indeed `(Variation)` at `theta=0` and `E=(E_1,0)` gives
`delta F=0`, `delta q=(-a^2,0,0)` and

    delta u = a^-1 t E_1 = (0,a^-1 E_1,0).

There is no second contribution from the displayed eccentricity term in `q`,
since it is independent of `F`; the remaining term in the chart is quadratic in
the eccentricity variation at the circle.

This is not merely a typographical inconsistency in an otherwise correct
calculation. With the printed entry, the natural horizontal block has
determinant `3a`, not `-a`, and the full displayed matrix has determinant
`-3a^2`, not `-a^2`.

The corrected calculation is as follows. Replace `2a^-1` by `a^-1`. Group the
columns as `(a,n_1,n_2,e_1)` and `(e_2,theta)`, and the rows as
`(q_x,q_z,u_x,u_z)` and `(q_y,u_y)`. The horizontal and vertical block
determinants are respectively

    a,       a.

The row grouping `(q_x,q_z,u_x,u_z,q_y,u_y)` from the displayed order is an odd
permutation, so the full determinant is `-a^2`. Thus the assertions that the
horizontal block has determinant `-a` and that the row and column regroupings
are even are also wrong and need replacement.

After these corrections, the exact determinant claimed at the start of the file
is correct. Its unit nature and the subsequent geometric-series inversion are
unaffected. This error does not alter the separate first-eccentricity
calculation in note 130 or the `1/2 mod p` multiplier.

## Checks that passed

* **Finite Lie exponentials and inverses.** A low nonidentity generator starts
  with a tide of order at least six, so Lie factorial indices are at most `N/6`.
  Reversing the finite list with negated generators gives the inverse and
  preserves integrality. Nonidentity inverse corrections strictly raise order.
* **Kepler factorials.** The Lagrange-inversion formula in NF1 has the correct
  `1/k!`; vector multidegree extraction introduces only integer multinomial
  coefficients. The jet bound `n+a<=N/(2+lambda)` covers the direct chart,
  eccentric-anomaly inversion and physical Taylor composition.
* **All-prime integrality.** Multipole coefficients have only powers of two and
  fixed mass denominators. The binomial square roots, geometric denominators
  and corrected unit Jacobian inversion introduce no further varying prime.
  Excluding finitely many fixed primes is sufficient.
* **Cutoff and frequencies.** The bound in NF3 is increasing in `d_0`. The
  displayed inequalities make it `<p` below `C=7p/6` and `<2p` through `N`.
  Hence low divisions are units and only `h=+-p` is exceptional. Since `lambda`
  is positive, the final inequality in `(Bounds)` really does have a fixed
  positive gap linear in `p`.
* **High recurrence.** The condition `2C>N` removes all products and brackets
  with two high inputs and all high Lie factorials. The recurrence `(Rec)` and
  inverse expression `(Inv)` agree with notes 126 and 129. Frequency is
  preserved because `Z_0` is mean and the corrected Poisson-matrix argument
  still gives `theta`-independence.
* **Bracket costs and pole count.** Physical `fB` has only its outer bracket,
  costs three orders and acts by `-B_0`. A mean tide costs six in an inner
  bracket and seven in an outer bracket; the extra outer order is the `d_1`
  term. Counting the initial primitive and no primitive after the final bracket
  gives the denominator bound in NF7. The `theta`-derivative of a primitive in
  a mean-tide bracket supplies the stated possible cancellation of `ih`.
* **Physical versus clock construction.** The file correctly does not import
  the clock identity for the inner bracket with `Z_2=fAB` from note 126. That
  clock term has an inner Kepler factor absent from physical `fB`. The physical
  argument instead uses the actual mean-tide derivative cancellation.
* **Surviving inverse chains.** In the equality cases, every allowed division
  and every `fB` bracket is forced. `(Step)` has the sign obtained by combining
  the recurrence, the final bracket without a primitive, and the common `-1/f`
  extraction used in the residue table. Low inverse steps are integral and
  raise order by at least six, so they cannot move an earlier nonzero residue
  into the displayed window through difference six.
* **Independence from `j`.** The cutoff and low generators below it do not
  depend on `j`. For fixed `r,L,a,sigma`, increasing `j` only adds repetitions
  of the same high inverse step and enlarges the discarded tail. Thus the
  stripped input scalar is independent of `j`.

No additional hidden source join or omitted frequency, factorial, bracket or
inverse-chain case was identified. The remaining NF dependency can therefore
be removed as a separate mathematical premise only after the NF2 corrections
above are made; P-RES and its ancestors remain non-strict because the entire
argument is still uncertified hand mathematics.
