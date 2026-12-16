# r2-g5-label-covariance

Status: **gap** (downgraded on adversarial check, round 2). The algebra for the means,
the graph and Lambda is shown by the program. Two things are not: (a) the
`sorry` that row 1 of (2) is dU/du2, and (b) covariance of the *whole* system (2). Only
the first two rows of (2) are known here (h24 section 5 quotes only those, and note
101 was not re-read), so covariance of all of (2), and the claim that T is invariant,
are not shown. Also (c) that Y1, X and the other frame variables are fixed by
the swap is read off, not checked. The invariance of m2, m3, m4 and Lambda needs
only w z and w^2 and is shown.

Program: [r2-g5-label-covariance.totum.py](r2-g5-label-covariance.totum.py).
It runs clean. `--sorries` lists exactly one item, the join below.
It reuses the polynomials of [h24-slow-row-correction-terms](h24-slow-row-correction-terms.md).

## Sources and joins

- [h24-slow-row-correction-terms.md](h24-slow-row-correction-terms.md), sections 1, 2, 5, and its
  program (c_3 = -nu (alpha - beta), the three means, the check that z is the
  stationary point of U). **Read.** Its polynomials are copied here, not imported.
- Note 183 and note 101 (the rows of (2)). **Not re-read.** Quoted through h24. Nothing here
  rests on them except the one sorry.
- No outside source. Derived here.

Joins that no program checks:

1. **What the swap does to the geometry.** Relabelling alpha <-> beta replaces the
   separation vector q by -q. The inner ellipse is the same set of points, but
   the pericentre of q is now on the other side, so the eccentricity vector
   b goes to -b. The outer direction N, the plane (m, g), and the numbers x, y, X, Y1
   do not change. This is a statement about vectors, read off the setup; the program
   checks only its consequences for the polynomials (section 2).
2. **Rows are Hamilton equations of U** (the sorry). See section 5.
3. **Frame.** u1, u2 are the components of b/p^2 along m and g. They flip
   with b because m and g are fixed by N and k, not by the labels.

## 1. The statement, made precise

The lemma says that the system (2), the graph z = -w Y1/8, the means m2, m3, m4, the
period T and Lambda = (15 - 35 nu + w^2)/32 are all invariant under alpha <-> beta,
and that the claim "w_row = w_pot" does not depend on the labelling.

This is well posed once one says what "invariant" means, because **w itself is not
invariant. It changes sign.** The right statement is covariance:

    (q, kappa, w, b, u1, u2, Phi_3)  ->  (-q, -kappa, -w, -b, -u1, -u2, Phi_3)
    nu, c_2, c_4, Phi_2, Phi_4, x, y, X, Y1, W, Y1-dependence       unchanged

and the objects in the lemma are either invariant (the means, Lambda, T, the physical graph as a
set of points of the section) or covariant (z, the rows).

One correction to the wording: "the graph z = -wY1/8 is invariant" is true as a
physical statement, not as a formula. The graph as a curve in (u2, Y1) maps to
the reflected curve u2 -> -u2, with w -> -w. The same equation holds with the new w.
The equation is form-invariant. The numbers z and w change sign.

## 2. Mass factors and Kepler means (program, sections 1 and 2)

With the offsets of h24 (mass beta at -alpha q, mass alpha at +beta q), the swap is
alpha -> 1 - alpha. Shown:

    c_2 -> c_2,    c_3 -> -c_3,    c_4 -> c_4,    nu -> nu,    kappa -> -kappa,    w -> -w.

The Kepler moments use q.N = y (cos E - e) and r = 1 - e cos E, where e is the signed
component of b along g. Reversing b is the substitution (e, cos E) -> (-e, -cos E):
this sends q.N to -q.N and fixes r. So n = 2 and n = 4 (even in q.N) are fixed
and n = 3 changes sign. The program checks this on the exact polynomials, and
checks that the exact Kepler means are even in e for n = 2, 4 and odd in e for n = 3.

Then Phi_3 = (5/4) kappa (5 x^2 - 1) e y is a product of two things that
both flip, kappa and e. It is **unchanged**. Phi_2 and Phi_4 are unchanged. Shown, with
e and kappa as free symbols.

## 3. Means, rows, graph, Lambda (program, section 3)

Write m2, m3, m4 as functions of w and z with the potentials as in h24:
Phi_3 = w z (5x^2 - 1) y on the graph. Shown, as polynomial identities in
the free symbols w, z, nu, X, Y:

- m2 = 0 and m4 = 15 (1 - 3 nu) X Y / 32 do not contain w or z.
- m3 = -w z X / 4. It depends on w and z only through w z, which is fixed by (w, z) -> (-w, -z).
  The means are therefore invariant.
- Row 1 of (2), 2 u2 + w Y1/4, and row 2, 3 u1: each changes sign under
  (u1, u2, w) -> (-u1, -u2, -w). So the system (2) is covariant: if u(t) solves it
  with w, then -u(t) solves it with -w. Orbits, periods T and the return map to the
  section are mapped to each other, so T is invariant. (This last step uses the
  linearity of (2) in u and is a one-line consequence, no separate check.)
- The graph z = -w Y1/8 goes to -z = -(-w) Y1/8. The product w z, and w^2, are fixed.
  So m3 = w^2 X Y1/32 and Lambda = (15 - 35 nu + w^2)/32 are invariant.

## 4. What is convention and what is not

Two signs appear in the lemma. Write s_row for the sign of w in row 1,

    D0 u1 = 2 u2 + s_row w Y1/4,

and s_pot for the sign of w in the linear potential Phi_3 = s_pot w (5x^2-1) z y.

The program shows, with s_row and s_pot as free symbols:

    z = -s_row w Y1/8,    m3 = s_row s_pot w^2 X Y1/32.

So Lambda = (15 - 35 nu + s_row s_pot w^2)/32. **Only the product s_row s_pot
matters.** If it were -1, Lambda would be (15 - 35 nu - w^2)/32, which is negative at
nu = 1/4, w^2 = 25 (shown). So the claim s_row = s_pot is not a harmless convention.
It decides whether Lambda > 0 for all w.

The label swap flips w in both places at once, since both are the same kappa.
Both signs depend on the same labelling, so the product s_row s_pot does not.
**The relative sign is not convention.** What is convention is the choice of which
inner body is alpha, which only fixes the overall sign of w.

## 5. Why s_row = s_pot, and what is still joined

Let U(u2) = u2^2 + s_pot w (Y1/4) u2 be the u2 part of the averaged potential (h24 section 5,
where it was computed with Phi_3 = w ...). The program shows that the stationary point
is z = -s_pot w Y1/8, and with it m3 = w^2 X Y1/32 whatever s_pot is.

So **if row 1 is dU/du2** (the Hamilton equation of the averaged potential),
then s_row = s_pot is automatic, because z is by definition the zero of row 1, which
is the stationary point of U. In that case the sign of w drops out completely: even
the choice s_pot = +1 or -1 is immaterial (s^2 = 1, shown for both values).

That row 1 is dU/du2 is the `sorry`. h24 section 5 reproduces rows 1 and 2
from U, but it does so by choosing that form. It does not derive them from
the Hamiltonian H21 of note 101. Until that is done, the claim s_row = s_pot rests on
reading, as r2-g5-w-sign-derivation is meant to settle.

A second remark, not proved: a different convention for the sign of the symplectic
form (D0 u = -J grad U instead of +J grad U) reverses both rows and so reverses time. It does
not change the stationary point z of U. So z, m3 and Lambda do not depend on it
either, which is another reason that the lemma's number rests on U and not on the rows.

## 6. Result

Proved-conditional:

- Invariance of m2, m3, m4 and Lambda, and covariance of rows 1 and 2 of (2) and of the
  graph form, under alpha <-> beta. Shown. Covariance of the rest of (2) and
  invariance of T: **not shown** (rows beyond the first two are not in hand;
  the T step also needs the section/return map to be label-free).
- Only s_row s_pot enters Lambda. Shown.
- s_row s_pot = +1 follows from "row 1 is dU/du2". **Sorry** (join 2).

Smaller statements left:

- **S1.** The rows (2) are the Hamilton equations of U, with the sign as above (read note 101).
- **S2.** The join 1 above, that q -> -q gives b -> -b and fixes N, g, m.
  This is elementary geometry, not checked by a program.
