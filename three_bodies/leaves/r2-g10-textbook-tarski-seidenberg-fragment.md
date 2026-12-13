# r2-g10: the toy of a6 needs no Tarski-Seidenberg

Serves g10-textbook. Kind: impossibility within scope, plus one small proof.
Status: **proved** for the restricted toy lemma (section 2), by hand.
**Not proved** and not attempted: general Tarski-Seidenberg (section 4).

## Joins made by reading, and sources

- J1. Section 2 is a hand proof over all real x1, x2. The `.chem.py` has no
  prover over the reals. It checks the case split and the inequalities on an
  exact rational grid only. That is evidence, not proof.
- J2. The toy formula is copied from a6-parametric-family-qe.md section 5
  (read in this session). Its link to a real M1 or H4 certificate is NOT
  shown (a6 J4). Nothing here says more than the toy.
- J3. The ill-posed part of the task text is corrected in section 1.
- Sources, NOT read, cited from a6: Tarski 1951; Collins 1975 (CAD);
  Bochnak, Coste, Roy, Real Algebraic Geometry, ch. 2 and 5. Nothing here
  rests on them. They are only the name of the theorem that stays a sorry.
- Sturm sequences and CAD correctness are named in the task as the reason
  the full theorem is out of reach. That is a judgement, not a result.

## 1. Statement, and one correction

The task text says "Exists rho>0, Exists eps>0, Forall x in the box". That
is not the formula in a6 section 5. The a6 toy has one quantified variable,
the margin c, and no box:

    phi(x, c)  :=  c > 0  and  c*c <= x1  and  c <= x2,   x1, x2, c real.

So the lemma below is about that phi. The "rho, eps, Forall x in box" form
is a different formula, and no claim is made about it. (If it is wanted,
send the exact formula; the same method may apply.)

Lemma F. For all real x1, x2:

1. (Witness) If x1 > 0 and x2 > 0, then c0 := min(x2, x1, 1) satisfies
   phi(x, c0).
2. (Converse) If phi(x, c) holds for some real c, then x1 > 0 and x2 > 0.

Hence, for all real x: (exists c. phi(x, c)) iff (x1 > 0 and x2 > 0).

Note on the converse: the margin need not be c0. Any c works for the
converse. Only c > 0 is used.

## 2. Proof

Part 1. Let x1 > 0, x2 > 0. Put c0 = min(x2, x1, 1). The min of three
numbers is one of them, so there are three cases. In each, c0 is one of the
three and is at most each of the three (that is what min means).

- Case c0 = x2. Then x2 > 0 gives c0 > 0. c0 <= x2 is equality. c0 <= 1 and
  c0 <= x1 hold, since c0 is the min.
- Case c0 = x1. Then c0 = x1 > 0. c0 <= x2 and c0 <= 1 hold by min.
- Case c0 = 1. Then c0 = 1 > 0. c0 <= x2 and c0 <= x1 hold by min.

In all three cases: c0 > 0 (it equals a positive number), c0 <= x2, c0 <= x1,
c0 <= 1. For the square: c0 > 0 and c0 <= 1 give c0*c0 <= c0*1 (multiply
c0 <= 1 by the positive c0). Then c0*1 = c0 <= x1. So c0*c0 <= x1. So
phi(x, c0) holds. QED part 1.

Part 2. Let c be real with c > 0, c*c <= x1, c <= x2. Then x2 >= c > 0.
And x1 >= c*c > 0, since c > 0 gives c*c > 0 (product of positives). So
x1 > 0 and x2 > 0. QED part 2.

Both directions use only order axioms of a real closed field. The min
case split has exactly three branches; none is dropped.

## 3. What this removes from a6

The a6 toy has the explicit quantifier-free form psi(x) = x1 > 0 and x2 > 0
and an explicit witness. So for this toy:

- the witness c0 needs no quantifier elimination;
- membership of an exact point x in Omega is decided by the signs of x1 and
  x2 alone, with the sign tests of a6 Steps 3 to 5 (rational: exact; sqrt
  tower: a1 zero test plus interval bracket; general algebraic: bisection).
  Those sign tests are a hand proof in a6, still hand joins there.

So the toy no longer depends on Theorem T at all, not even for
decidability. (The task text says it does for decidability. It does not:
psi is written down in section 2. Correction recorded.) Lemma A6 for a
general phi still depends on T. This file does not change that.

The exact lines in a6 this touches: section 5 "Claim" and its two bullets
are now Lemma F; `witness_works_on_grid` there is evidence for Part 1.
a6 itself is not edited.

## 4. General Tarski-Seidenberg: why it stays a sorry

- The theorem: every first-order formula over (R, +, *, <) with rational
  coefficients is equivalent to a quantifier-free formula, computably.
- It is quoted, not read. Its proof needs a real-root counting tool
  (Sturm or Sturm-Tarski sequences, or Hermite quadratic forms) and a
  cylindrical decomposition whose cells are sign-invariant. Each piece
  is a long induction over polynomial degrees and number of variables.
  None is in chemlean. A new rule of proof belongs in chemlean with an ADR
  (project rules), not in a leaf.
- It is not weakened and not replaced by cases. Lemma F is one instance
  of a formula; it says nothing about any other formula. The `.chem.py`
  keeps `tarski_seidenberg` as a named sorry with the statement above.
- Impossibility claim, stated precisely: *within this leaf and this
  sitting*, no proof of the general theorem is given. This is a statement
  about effort and tooling, not a proof that chemlean cannot prove it.

## 5. The `.chem.py`

Run `uv run chemlean three_bodies/leaves/r2-g10-textbook-tarski-seidenberg-fragment.chem.py`.
Result: "not finished (4 theorems; resting 1 on sorry)". The three checked
theorems are grid evidence (exact rationals, not floats):

- `case_split_is_exhaustive_and_names_the_min`: each grid point falls in a
  branch whose value equals the min.
- `sufficiency_branch_inequalities_on_grid`: where psi holds, c0 meets all
  the inequalities of Part 1, and phi.
- `necessity_on_grid`: where psi fails, no c in a 160-point scan satisfies
  phi. A scan is not a proof; Part 2 is.

`--sorries` lists one item: `tarski_seidenberg` (line 84). That is the
only sorry, and it is the textbook theorem.

## 6. Status

- Lemma F: proved by hand (all real x1, x2). Machine part: grid evidence.
- Hand joins: J1, J2, J3.
- Open, not touched: general T; the link from the toy to M1 and H4 (a6 J4);
  the "rho, eps, Forall x in box" formula if it differs from a6's toy.
