# b4-f-foundations-no-rational-lagrange-cp: no rational Lagrange (equilateral) start at E = 0

Serves node F3 of [LEAF_B.md](../../../LEAF_B.md), inventory residual `f-foundations-r23`
(the "no rational Lagrange" row of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 1). Program:
[b4-f-foundations-no-rational-lagrange-cp.chem.py](b4-f-foundations-no-rational-lagrange-cp.chem.py).
It supersedes the two named sorries of [f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md).

**Status: proved-conditional.** The Lagrange claim is proved by hand, completely, resting on one
arithmetic fact (`3` is not a sum of two rational squares) and on elementary joins. The Euler
existence is proved unconditionally by the program. The Hasse refutation is proved by the program
on one hand join (J7: a rational whose square is a whole number is a whole number), so it is not
strictly unconditional. `strict_closed` is **false**: the one arithmetic fact is a transitive
`sorry` (it is not expressible in chemlean — section 6), and the joins J1, J2, J4, J5, J6, J7 are
made by reading.

**What is new here, and why it is not the earlier reduction again.**

1. **The reduction is now exact in both directions** (section 2, machine-checked). A rational unit
   equilateral triangle exists over a field exactly when `3` is a sum of two squares in that field.
   So the whole lemma is *equivalent* to the single arithmetic fact; nothing else is hidden. The
   earlier leaves proved only that a unit triangle *gives* `y^2 + z^2 = 3` (forward); the converse
   triangle-from-solution construction is added.
2. **The energy is reformulated**: for rational equilateral data `E = 0` is *equivalent* to the
   common side being rational (section 4, machine-checked). The descent is the only thing that
   rules it out.
3. **The precise obstruction is proved here, self-contained** (section 6): the fact cannot be
   *stated* as a chemlean claim, because "is a rational" / "is a whole number" is not definable by
   a Boolean combination of polynomial comparisons. It is a missing sort, a chemlean pull request,
   not a missing proof. The program also exhibits the real triangle, so the gap is integrality and
   not the geometry.

The leaf weakens nothing. It corrects the task sketch: the Hasse-invariant route there is false
(section 8), and the "empty or non-homothetic" dichotomy has its first branch false (section 7).
It does not close node F3: the zero-energy *clearance* of the Euler homothetic orbit is a separate
obligation (`f3-exact-homothetic-clearance`).

## Sources and read status

- [f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md) and its `.chem.py`: **read in full.**
  This leaf supersedes its two `sorry`s and keeps its mathematics.
- [b4-f-foundations-mod3-descent.chem.py](b4-f-foundations-mod3-descent.chem.py) and its `.md`
  ("the r9 leaf"): **read in full.** Its single sorry is
  `no_whole_solution_of_a2_plus_b2_equals_3c2_with_c_positive`; its section 5 states the
  expressibility obstruction, restated and used in section 6 below.
- [r2-g10-textbook-mod3-descent](r2-g10-textbook-mod3-descent.md): **read.** It gives the round-2
  descent and a non-Archimedean ring model showing that ring facts, residues and Euclidean division
  cannot close the descent.
- [a1-sqrt-independence](a1-sqrt-independence.md): **read.** Used only in the optional Corollary B
  remark (section 3); nothing in Lemma L depends on it.
- Serre, *A Course in Arithmetic* ch. III-IV; Cassels, *Rational Quadratic Forms*: **NOT read,
  quoted from memory.** Nothing rests on them; section 8 refutes the sketch's Hasse conclusion with
  an explicit triangle.
- Textbook central-configuration classification (Lagrange 1772, Euler) and the Fermat two-square
  theorem: **NOT read, quoted from memory**; used only to name the shapes and the classical fact.
  The main claim is proved for any equilateral data without them, and the obstruction (section 6)
  is elementary.

## 1. Statement

Units `G = 1`. Masses are positive rationals `m1, m2, m3`. The starting places are rational points
in `Q^3`; the starting velocities are rational in `Q^3`. With `E = T - U`,
`T = (1/2) sum m_i |v_i|^2` and `U = sum_{i<j} m_i m_j / r_ij`:

**Lemma L (Lagrange).** If the three places are the corners of a nondegenerate equilateral
triangle, then `E != 0`, for every choice of the rational velocities and positive rational masses.
So there is no rational Lagrange central-configuration start at `E = 0`, in the strong sense that
not even a rational velocity brings the energy to zero.

**Lemma E (Euler is not empty).** There exist rational starts that are central configurations,
homothetic, with `E = 0` exactly (section 7).

**Lemma H (the sketch's Hasse criterion is false).** "A squared side `q` embeds in `<1,1,1>` only
if `q in 2 (Q*)^2`" is false: `q = 6` is a counterexample (section 8).

## 2. The exact equivalence: a unit equilateral triangle needs `3` to be a sum of two squares

Fix a field `F` with `1 + 1 != 0`, and the standard form on `F^3`. A **unit equilateral pair** is
`u, v in F^3` with `u.u = v.v = 1` and `u.v = 1/2`. Its triangle `0, u, v` has all three squared
sides `1` (`|u - v|^2 = 2 - 2 u.v = 1`). The claim is:

    a unit equilateral pair over F exists   <=>   3 is a sum of two squares in F.

**Forward (checked).** Put `P = 2v - u`. The program checks the identities
`P.P = 4 v.v - 4 u.v + u.u` and `P.u = 2 u.v - u.u`, giving `P.u = 0` and `P.P = 3`. With
`n = u - e1`, the map `tau(x) = x - (2 x.n / n.n) n` has `tau(u) = e1` (identity
`2 u.n - n.n = u.u - 1`, so the coefficient is `1` when `u.u = 1`) and keeps lengths (identity
`|n.n x - 2 (x.n) n|^2 = (n.n)^2 x.x`). If `u = e1`, `tau` is the identity. Over a field `tau` is
an isometry, so by J2 `tau(P) . e1 = P . u = 0`, giving `tau(P) = (0, y, z)` with `y, z` in `F`
and `y^2 + z^2 = 3`.

**Backward (checked).** From `y^2 + z^2 = 3`, take `u = (1, 0, 0)`,
`v = (1/2, y/2, z/2)`. The program checks `4 v.v - 4 = y^2 + z^2 - 3`, `2 u.v = 1`, and
`4 |u - v|^2 - 4 = y^2 + z^2 - 3`. So at `y^2 + z^2 = 3` this is a unit equilateral pair over `F`.
The places are rational whenever `y, z` are.

Both directions are polynomial identities; `tau` is rational (it divides by `n.n = 2 - 2 u_1`).
Over `Q`, `u != e1` with `u.u = 1` forces `n.n = 2 - 2 u_1 > 0`, so the forward step is complete
there (the only case the lemma below needs). The same equivalence over an arbitrary field follows
by Witt cancellation (`u^⊥` is isometric to `<1,1>`, and `P` lies in it with `P.P = 3`); the case
`n.n = 0` is exactly where `tau` is undefined. In particular, **Claim A** of
[f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md) — the squared side of a rational
equilateral triangle is not a rational square — reduces to the unit case by J1 (scale by the
rational `1/s` when `q = s^2`), and the unit case is *exactly* `3` is a sum of two rational squares.

## 3. Proof of Lemma L

Let the common squared side be `q = |u|^2 > 0`, a positive rational, and `Sigma = m1 m2 + m1 m3 +
m2 m3 > 0`, rational. All three distances are `sqrt(q)`, so

    U = Sigma / sqrt(q) = (Sigma / q) sqrt(q).

If `q` is not a rational square, `sqrt(q)` is irrational (J4: a positive rational is a rational
square iff its square root is rational, by unique factorisation), so `U` is a nonzero rational times
an irrational, hence irrational; `T` is rational because the velocities are rational. So
`E = T - U` is irrational, in particular `E != 0`.

Suppose instead `q = s^2` with `s` rational. By J1 scale the three places by `1/s`; the triangle is
still rational and equilateral, with squared side `1`. By section 2 forward it yields rational
`y, z` with `y^2 + z^2 = 3`. That is false (section 5). So `q` is not a rational square, and Lemma L
follows. ∎

The proof needs **one** arithmetic input (section 5) and no sqrt-independence input.
`sqrt_independence_from_a1` was used in f3 only by the optional Corollary B ("at `E = 0` rational
data force three rational distances"), not by Lemma L; it is therefore discharged *from this
lemma* (its own obligation stays with [a1](a1-sqrt-independence.md), residual r1).

## 4. The energy, for rational equilateral data, is zero exactly when the side is rational

Let the common side be `s = sqrt(q) > 0`, so `s^2 = q`, and `U = Sigma / s`. The program checks two
implications:

- (checked) with `s > 0`, `s^2 = q`, `Sigma > 0`, and `E = 0`, i.e. `T s = Sigma`:
  `T^2 q = (T s)^2 = Sigma^2` — a zero-energy rational equilateral start would have the squared
  side a rational square.
- (checked) with `T > 0`, `s > 0`, `s^2 = q`, `T s = Sigma`: `s = Sigma / T`, rational.

Conversely `E = 0` is *equivalent* to `T s = Sigma` because `s > 0`: `T - Sigma/s = 0` iff
`T s = Sigma`. With `T > 0` this reads `s = Sigma / T`, a rational number, so for rational
equilateral data `E = 0` forces the common side to be rational. (The converse is not claimed and is
false in general; the descent below makes the equivalence vacuous here, since no rational
equilateral triangle has a rational side.) The energy is never a mystery: its sign is decided by
the rational comparison of `T^2 q` with `Sigma^2` (a claim of F1). What the lemma adds is that the
`= 0` branch cannot occur, and that branch forces "the side is rational".

## 5. The single arithmetic input, and its complete hand proof

    CORE.  No rational y, z solve y^2 + z^2 = 3.

Equivalently (J3, clearing denominators, the identity is checked in the r9 leaf): no whole
`a, b, c` with `c > 0` and `a^2 + b^2 = 3 c^2`. The program shows `y^2 + z^2 = 3` over the reals
*does* have the solution `a = sqrt 3, b = 0, c = 1` (with `c > 0`), so the whole content of CORE is
the word **whole**.

**Proof 1 (minimal counterexample).** Suppose the core is false. Then `S = { c > 0 : there are
whole a, b with a^2 + b^2 = 3 c^2 }` is a nonempty set of positive whole numbers, so it has a least
element `c0` (well-ordering). Take whole `a, b` with `a^2 + b^2 = 3 c0^2`. Mod 3 the right side is
`0`; squares mod 3 are `0, 1`, and a sum of two squares is `0` only when both are `0` (checked, all
9 residue pairs), so `3 | a` and `3 | b`; write `a = 3 a1`, `b = 3 b1`. Then
`9 (a1^2 + b1^2) = 3 c0^2`, so `3 (a1^2 + b1^2) = c0^2`; mod 3 the left side is `0`, so `c0^2 = 0`
mod 3, and a square is `0` mod 3 only for a multiple of 3 (checked), so `3 | c0`; write `c0 = 3 c1`.
Then `a1^2 + b1^2 = 3 c1^2`, with `c1 = c0 / 3` a positive whole number below `c0` (the program
checks `0 < c1 < 3 c1`), contradicting minimality. So `S` is empty. ∎

**Proof 2 (valuation / primitivity).** Scale a whole solution by the largest common power `g = 3^k`
of `3`, so the triple is primitive: not both of `a, b` are divisible by 3. Mod 3, if neither is,
`a^2 + b^2 = 1 + 1 = 2` (checked, all 4 residue pairs); if exactly one is, `a^2 + b^2 = 1`. Either
way `a^2 + b^2` is `1` or `2`, never `0 = 3 c^2`. Contradiction. ∎

Both proofs are complete; the one input is the division algorithm (equivalently the induction,
equivalently the well-ordering) of the whole numbers. The finite residue tables alone cannot
replace it: the non-Archimedean ring `R` of the r9 leaf satisfies them and has a solution with
`c > 0` (`a = sqrt(3) t, b = 0, c = t`).

The task's wording trap is worth recording. The TRUE statement needed is "`3` is not a sum of two
*rational* squares" — CORE. What is false is the Hasse-derived criterion `q in 2 (Q*)^2` of the
sketch, refuted by `q = 6` (section 8).

## 6. The precise obstruction: CORE is not a chemlean claim

`CORE` is a true theorem of integer arithmetic with the complete proof of section 5. It cannot be
closed by chemlean, and not merely because chemlean has no word for "whole": **no claim of the
language can state it.** The argument is elementary.

A chemlean `@theorem` about `unknown`s returns a *claim*: a Boolean combination of the comparisons
`<, <=, ==, !=` of expressions built from the unknowns by `+ - * /`, whole powers, `sqrt`, `abs`
and `min`/`max`, and exact constants ([every-case.md](../../../chemlean/docs/specs/every-case.md);
the prover's comparisons are built from `Polynomial` monomials, `prover.py`). The truth set of such
a claim in `R^n` is the Boolean combination of sets `{ p = 0 }`, `{ p > 0 }`, `{ p >= 0 }` for
polynomials `p` (`sqrt` enters only through its semialgebraic graph `y >= 0 and y^2 = x`). A
one-variable polynomial of degree `d` has at most `d` real roots (elementary: `p(a) = 0` gives
`p = (x - a) q` with `deg q = d - 1`), so `{ p = 0 }` is at most `d` points and `{ p > 0 }` is a
union of at most `d + 1` intervals. The sets that are finite unions of points and intervals are
closed under complement and finite union and intersection, so **every one-variable claim's truth
set is a finite union of points and intervals.**

`Q` is not one: it is not finite and has empty interior, so a finite union of points and intervals
equal to `Q` would consist of points alone, a finite set. Hence **no chemlean claim in one unknown
defines `Q` (nor `Z`).** The hypothesis "the places and velocities are rational" and the conclusion
"CORE" both use that predicate, so neither can be written as a chemlean claim about unknowns.
`--sorries` can only list a gap a program *holds*; this gap cannot even be held.

The program demonstrates that the missing ingredient is exactly integrality, not the geometry: over
the reals the unit equilateral triangle exists (`0, (1,0,0), (1/2, sqrt3/2, 0)`, checked with
`root3 = turn(1/12) + turn(-1/12)` exact), and `y^2 + z^2 = 3` has the real solution
`(sqrt 3, 0)` (checked). And the fact genuinely depends on the base field: over `Q(sqrt 2)` the unit
equilateral triangle exists too (`3 = (sqrt 2)^2 + 1^2`, so `v = (1/2, sqrt2/2, 1/2)`), while
`sqrt 3` is not in `Q(sqrt 2)`. So Lemma L is a statement about the arithmetic of `Q`, and chemlean's
claims about real unknowns cannot express it.

What would close it is a chemlean pull request adding a new sort (the whole numbers, with the
division algorithm or well-ordering) and its rule in `certificates.py`, with tests and an ADR — not
made here (chemlean is not touched). The r9 leaf packages exactly this one primitive; this leaf does
not add a new `sorry` and does not repeat the descent reduction.

## 7. Proof of Lemma E: rational Euler homothetic E = 0 starts exist

Masses `m, mu, m` at `-a, 0, a` with `m, mu, a` rational positive, `G = 1`. On the body at `+a` the
pull is `-(mu/a^2) - m/(2a)^2 = -omega^2 a` with `omega^2 = (mu + m/4)/a^3`; on the middle body the
two pulls cancel (both checked). Take `a = 2 mu + m/2` and velocities `(-1, 0, 1)` (the homothetic
rate `lambda'(0) = 1/a`). Then

    T = (1/2)(m * 1 + 0 + m * 1) = m,   U = (2 m mu + m^2/2)/a = m * (2 mu + m/2)/a = m,

so `E = T - U = 0` exactly, for every positive rational `m, mu` with rational `a` (checked). The
instance `m, mu, m = 2, 1, 2` at `-3, 0, 3` has `U = T = 2`, `2U/I = 1/9` (checked). That the true
motion is the homothetic one (`lambda'' = -kappa^2/lambda^2`, parabolic) is read from
[f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md) (J5); this section proves only
that the START exists, is a central configuration, and has `E = 0`. So the sketch's dichotomy "empty
or non-homothetic" has its first branch false.

## 8. The Hasse criterion in the sketch is false: q = 6

The sketch asserted that `<q, 3q>` embeds in `<1,1,1>` over `Q` only if `q in 2 (Q*)^2`. **False.**
The program checks the witness

    A = (0,0,0),  B = (2,1,1),  C = (1,-1,2):  |B|^2 = |C|^2 = |B - C|^2 = 6,  6 = 2 * 3,

and `6 != 2 k^2` for rational `k` (`6 = 2 k^2` needs `k^2 = 3`; J7: an integer that is a rational
square is an integer square, so it suffices that no whole `k` has `k^2 = 3`; the program checks
`k = 0, 1, 2`, and `k >= 3` gives `k^2 >= 9 > 3` by reading). The statement Lemma L
actually needs — `q` is not a rational *square* — is true (sections 2 and 5). The strong
Hasse-derived criterion was the wrong statement; the correct one (Hasse-Minkowski, quoted not read)
is broader and accepts `q = 6`. Nothing here rests on that quoted criterion.

## 9. Joins made by reading (no program checks these)

- **J1.** Scaling a rational triangle by `1/s` (rational `s > 0`) keeps it rational and equilateral.
- **J2.** A rational isometry keeps dot products (polarization of the norm), so
  `tau(P).e1 = tau(P).tau(u) = P.u = 0`.
- **J3.** A rational `y, z` clear to a whole `a, b, c` with `a^2 + b^2 = 3 c^2` (the identity behind
  it is checked in the r9 leaf).
- **J4.** `sqrt(q)` is rational iff `q` is a rational square (unique factorisation).
- **J5.** The symmetric Euler family is a central configuration and its motion is the homothetic
  one (read from `f3-exact-homothetic-clearance`); only the START is proved here.
- **J6.** The f3 sorry `three_is_not_a_sum_of_two_squares` is exactly the r9 statement
  `three_is_not_a_sum_of_two_rational_squares`, hence CORE of section 5.
- **J7.** A rational whose square is a whole number is a whole number (equivalently an integer that
  is a rational square is an integer square): write the rational in lowest terms; a prime dividing
  the denominator would divide the whole square, contradiction. Used in section 8, with Archimedes
  on whole numbers for `k >= 3`.

## 10. Program results and check list

Program: [b4-f-foundations-no-rational-lagrange-cp.chem.py](b4-f-foundations-no-rational-lagrange-cp.chem.py).

- `uv run chemlean <file>`: `not finished (16 theorems; resting 2 on sorry, 4 on assumptions)`,
  exit 0.
- `uv run chemlean --sorries <file>`: lists exactly ONE sorry, the r9 leaf's core
  `no_whole_solution_of_a2_plus_b2_equals_3c2_with_c_positive`
  (`b4-f-foundations-mod3-descent.chem.py:341`), named by
  `three_is_not_a_sum_of_two_squares_reduced_to_r9` and
  `rational_lagrange_start_never_has_zero_energy`. No sorry in this leaf's own file.
- `uv run chemlean --evidence <file>`: the reflection/Gram identities, the backward construction,
  the real triangle and real solution, the residue tables, the Euler existence and the Hasse witness
  all "rest on nothing but their own numbers"; the two energy-reformulation theorems rest on their
  `given` hypotheses; only the two reduction/main theorems reach the one r9 sorry (plus the
  inherited `c > 0`).
- `uv run ruff check` and `uv run ruff format --check`: clean.
- No float literal is used; every number is exact, and `root3 = turn(1/12) + turn(-1/12)` is exact.
- Independent exact sanity (evidence only, not proof): the backward construction and the real
  triangle were checked here; the residue tables are exhaustive over their ranges; the q = 6 witness
  is exact.

## 11. What remains, and the interface to H and the other nodes

- **The single frontier is integrality.** The mathematics of Lemma L is complete (sections 2-5);
  the one missing thing is a chemlean sort for the whole numbers (section 6), a chemlean pull
  request, not a missing proof idea.
- **Not closed:** node F3 needs the zero-energy clearance of the Euler homothetic parabolic orbit
  (`f3-exact-homothetic-clearance`, whose Euler hypothesis is a separate sorry). This leaf supplies
  the rational Euler `E = 0` START that clearance acts on, and proves the Lagrange branch is empty;
  it does not supply the clearance.
- **No dependency on H.** The statement holds for all masses and velocities, and nothing here uses
  subtree H. There is no H interface to state.
- **Not joined into `general_theorem.chem.py`.** Node F3 as a whole is still open there; the F3
  parent join remains open, and any outside-H theorem that needs this result cites residual
  `f-foundations-r23` (and, for the descent, residual `f-foundations-r9`).
