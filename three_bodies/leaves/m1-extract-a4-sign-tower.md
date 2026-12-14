# m1-extract-a4-sign-tower: mechanical micro-ledger for child a4-sign-tower under parent A

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`a4-sign-tower` under node `A` in [`LEAF_B.md`](../LEAF_B.md). It is read-only: it edits no
existing leaf, program or ledger, and it writes no proof program. It extracts only elementary
obligations that current chemlean could check as exact algebra, order, substitution or
quotient/remainder steps. Nothing here closes `a4-sign-tower`, `A`, `B` or `D`, and no row is a
self-declared strict closure.

Files read: [`a4-sign-tower.md`](a4-sign-tower.md) and its program
[`a4-sign-tower.chem.py`](a4-sign-tower.chem.py), both in full; and the directly linked
dependency [`r2-g10-textbook-sign-tower-induction.md`](r2-g10-textbook-sign-tower-induction.md),
which reduces a4's named sorry to the level-induction frame plus two read joins. No other leaf
is used.

## The exact remaining claim of child a4-sign-tower

The leaf is **proved-conditional**. Its one named gap is the theorem
`the_decision_is_correct_for_every_tower`: the section 4 induction on the tower level. The
proved-conditional status also carries join 2 (Kepler data facts read from notes), join 3
(positive radicands read from the code) and the unbounded-fraction-size caveat. The exact
remaining claim to split is:

> **R.** For every tower `K_0 = Q`, `K_i` the pairs `(x, y)` over `K_{i-1}` with value
> `x + y s_i`, `s_i = sqrt(z_i)`, `z_i` in `K_{i-1}` with real value `> 0` (levels built only by
> the radical rule), and every pair at any level: `sign` terminates and returns the true sign
> of the real value, including `0`; `inv` terminates and returns the true reciprocal whenever
> the value is nonzero; the zero test `sign == 0` is exact; the radical rule returns an error on
> a negative radicand, the value `0` on a zero radicand, and a correct new level on a positive
> one; and a tree with `n` nonzero radical steps has value of degree at most `2^n` over `Q`.

"Terminates", "for every tower" and "degree at most `2^n`" are the parts that need induction,
field theory or code reading; they are dropped below. What survives is the level-local content:
the sign table, the value identities, the inverse cases, the radical branch arithmetic, and the
exactness of `Q` at level 0.

## Eligibility rule used

A row is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar hypotheses and whose one step is finite algebra, order, substitution, or
quotient/remainder, expressible with `show`/`given` over real or rational unknowns. No row uses
a cited source, `A06`, `A15`, wave-integral composition, an unproved read-only join, external
analysis, or numerical evidence. `sqrt` appears only where the antecedent already gives a
nonnegative root. No desired conclusion is placed among the hypotheses: each row's conclusion is
a distinct algebraic or order fact. Rows are ELIGIBLE, not proved; none is checked here.

## Eligible ledger (A4-01 to A4-30, dependency order)

`Q` is rational; `s` is the nonnegative real square root of `z`; an element at level `i` is a
pair `(x, y)` with value `x + y s_i`; `N = x^2 - y^2 z_i`; `sgn` is the sign in `{-1, 0, +1}`.

| id | deps | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- | --- |
| A4-01 | none | `q in Q` | `sgn(q) = (q>0) - (q<0)` is in `{-1,0,+1}`, decided by exact rational arithmetic | trichotomy of the order on `Q`; exact comparison of fractions |
| A4-02 | none | `q1, q2 in Q`, `q2 != 0` | `q1+q2`, `q1-q2`, `q1 q2`, `q1/q2` are in `Q`, and each of their signs and comparisons is exact | `Q` is an ordered field closed under the four operations; rational equality and order are decidable |
| A4-03 | none | `z > 0`, `s = sqrt(z)` (nonnegative root) | `s > 0` and `s^2 = z` | definition of the principal square root; strict monotonicity of `sqrt` on `[0,inf)` |
| A4-04 | none | level `m` pairs `a=(a0,a1)`, `b=(b0,b1)`, `s^2=z`, `val(a)=a0+a1 s`, `val(b)=b0+b1 s` | `val(a+b) = val(a)+val(b)` for componentwise addition | add components; distributivity of `+` over `*` |
| A4-05 | none | as A4-04 | `val(-a) = -val(a)` | negate components; `-a0 - a1 s = -(a0+a1 s)` |
| A4-06 | none | `s^2=z`; pairs `a=(a0,a1)`, `b=(b0,b1)` | `(a0+b0 s)(b0+b1 s) = (a0 b0 + a1 b1 z) + (a0 b1 + a1 b0) s` | expand the product of sums and collect using `s^2=z` |
| A4-07 | A4-06 | level `m` pairs `a,b`, `s^2=z` | `val(a b) = val(a) val(b)` for `ab=(a0 b0 + a1 b1 z, a0 b1+a1 b0)` | substitute A4-06; `val` of a pair is its first plus second times `s` |
| A4-08 | none | `a` at level `l`, lifted to `m>l` by `a -> (a,0)` repeatedly, `s_j^2=z_j`, `s_j>0` | the lift has the same real value as `a` | each lift adds `0*s_j`; `a+0=a` |
| A4-09 | none | `s^2=z` | `(x+y s)(x-y s) = x^2 - y^2 z` | expand the product (difference of squares) and substitute `s^2=z` |
| A4-10 | A4-09 | `N = x^2 - y^2 z`, `s^2=z` | `N = (x+y s)(x-y s) = x^2 - (y s)^2` | substitute A4-09 and `s^2=z` |
| A4-11 | A4-03 | `s>0`, `y=0`, `u=x+y s` | `sgn(u) = sgn(x)` | `y s = 0`, so `u=x` |
| A4-12 | A4-03 | `s>0`, `x=0`, `u=x+y s` | `sgn(u) = sgn(y)` | `u = y s`; a positive factor `s` keeps the sign of `y` |
| A4-13 | A4-03 | `x>0`, `y>0`, `s>0` | `u = x+y s > 0` | sum of two positive terms is positive |
| A4-14 | A4-03 | `x<0`, `y<0`, `s>0` | `u = x+y s < 0` | sum of two negative terms is negative |
| A4-15 | A4-03 | `x>0`, `y<0`, `z>0`, `s>0`, `s^2=z`, `u=x+y s`, `N=x^2-y^2 z` | `sgn(u) = sgn(N)` | `u>0` iff `x> (-y)s = abs(y)s` iff `x^2>y^2 z`; equality and `<` likewise, squaring strictly increasing on positives |
| A4-16 | A4-03 | `x<0`, `y>0`, `z>0`, `s>0`, `s^2=z`, `u=x+y s`, `N=x^2-y^2 z` | `sgn(u) = -sgn(N)` | `u>0` iff `y s>abs(x)` iff `y^2 z>x^2`; hence `sgn(u)=sgn(y^2 z-x^2)=-sgn(N)` |
| A4-17 | A4-11..A4-16 | true signs `sx,sy in {-1,0,+1}` of `x,y`; `N` computed only when `sx sy=-1` | the `Tower.sign` branch returns the value of exactly one of rows A4-11..A4-16, and the nine pairs `(sx,sy)` are all covered | finite 9-case table evaluation: rows `sy=0` (A4-11), `sx=0` (A4-12), `sx=sy` (A4-13/14), `sx sy=-1` (A4-15/16); `N` is needed exactly on the last two |
| A4-18 | A4-17 | `sgn(i,a)` equals the true sign of `val(a)` | `sgn(i,a)=0` iff `val(a)=0`, and `sgn(i,a)!=0` iff `val(a)!=0` | read the trichotomy: the true sign is `0` exactly at the zero value |
| A4-19 | A4-17, A4-10 | `u = x+y s` has two representations `(x,y)` and `(x',y')` at level `i` with equal real value, and the sign rule of A4-17 is applied to each | both applications return the same sign, namely `sgn(u)` | by A4-17 each output is the sign of the same real `u`; equal reals have equal signs |
| A4-20 | A4-09 | `u=x+y s != 0`, `N=x^2-y^2 z != 0`, `s^2=z` | `1/u = (x-y s)/N`, i.e. the pair `(x/N, -y/N)` has value `1/u` | multiply numerator and denominator by `x-y s` and use A4-09: `(x+y s)(x-y s)=N != 0` |
| A4-21 | none | `N=0`, `z>0`, `s>0`, `u=x+y s != 0` | `y != 0` and `x != 0` | `y=0` gives `x^2=0` so `x=0` and `u=0`; `x=0` gives `y^2 z=0` so `y=0` since `z>0`, again `u=0`; both contradict `u!=0` |
| A4-22 | A4-03, A4-21 | `N=0`, `z>0`, `s>0`, `x,y != 0` | `abs(x) = abs(y) s` | `x^2 = y^2 z = (y s)^2`; both `abs(x)` and `abs(y s)` are nonnegative, so take nonnegative square roots |
| A4-23 | A4-22 | `N=0`, `u!=0`, `s>0`, `x,y != 0`, `abs(x)=abs(y)s` | `sgn(x) = sgn(y)` | if `sgn(x)=-sgn(y)` then `y s = -x` (A4-28), so `u=0`, contradicting `u!=0` |
| A4-24 | A4-22, A4-23 | `x^2=y^2 z`, `s>0`, `sgn(x)=sgn(y)`, `y!=0` | `x+y s = 2x` | `abs(x)=abs(y)s` and equal signs force `y s = x`; then `u=x+x=2x` |
| A4-25 | A4-22 | `x^2=y^2 z`, `s>0`, `sgn(x)=-sgn(y)`, `x,y!=0` | `x+y s = 0` | `abs(x)=abs(y)s` and opposite signs force `y s = -x`; `x-x=0` |
| A4-26 | A4-24 | `N=0`, `u!=0`, `x!=0`, `u=2x` | `1/u = 1/(2x)` and the returned pair `(1/(2x), 0)` has value `1/u` | substitute `u=2x`; `(1/(2x),0)` has value `1/(2x)+0*s` |
| A4-27 | A4-03, A4-08 | `w>0` in `K_m`; the radical rule appends a level with `z_{m+1}=w` and returns `(0,1)` there | the new level's `s_{m+1}>0`, `s_{m+1}^2=w`, the returned element has value `s_{m+1}=sqrt(w)`, and lifted old elements keep their values | A4-03 gives `s_{m+1}>0`, `s_{m+1}^2=w`; `(0,1)` has value `0+1*s_{m+1}`; A4-08 for lifting |
| A4-28 | A4-03 | `w=0` | the radical rule returns the constant `0`, whose value is `0 = sqrt(0)` | `sqrt(0)=0`; the constant has value `0` and adds no level |
| A4-29 | none | `w<0` in `K_m` is a real value | no real `s` has `s^2=w`, so the radical rule's `ValueError` is sound and no pair is returned | squares of reals are nonnegative; `w<0` contradicts `s^2=w` |
| A4-30 | A4-18 | `sign` is correct at every level; `v` is the denominator of a division node | `inv(v)` raises `ZeroDivisionError` iff `val(v)=0`, and returns a value with `val(v) * val(inv(v)) = 1` otherwise | A4-18: `sign(v)=0` iff `val(v)=0`; A4-20/A4-26 give the reciprocal value in each branch |

## Coverage of every case of claim R

| Case of R | Covered by | Status of the case |
| --- | --- | --- |
| Level 0: sign of a rational, exact | A4-01, A4-02 | eligible exact order on `Q` |
| Level `i>0`: sign table, row `y=0` | A4-11 | eligible |
| Level `i>0`: sign table, row `x=0` | A4-12 | eligible |
| Level `i>0`: sign table, rows `sx=sy` | A4-13, A4-14 | eligible |
| Level `i>0`: sign table, rows `sx sy=-1` (`+,-` and `-,+`) | A4-15, A4-16 | eligible |
| Sign dispatch covers all 9 sign pairs; `N` asked only on opposite signs | A4-17 | eligible finite table |
| Zero test exact, including collapsing radicals and `N=0` | A4-18, A4-19, A4-23 | eligible (uses `N=0` cases) |
| Non-uniqueness of a pair when `z` is a square in `K_{i-1}` | A4-19 | eligible: the rule is a function of the real value |
| Value algebra for add/neg/mul/lift | A4-04, A4-05, A4-07, A4-08 | eligible |
| Inverse, `N != 0` | A4-20 | eligible |
| Inverse, `N = 0`, components nonzero | A4-21, A4-22 | eligible |
| Inverse, `N = 0`, `u != 0` forces equal signs | A4-23 | eligible |
| Inverse, `N = 0`, value collapses to `2x`; opposite-sign case is `u=0` | A4-24, A4-25, A4-26 | eligible |
| Radical rule, `w>0` (new level) | A4-27 | eligible |
| Radical rule, `w=0` (returns 0) | A4-28 | eligible |
| Radical rule, `w<0` (refuses) | A4-29 | eligible |
| Division by zero refused; nonzero division correct | A4-30 | eligible |
| `sign`/`inv` terminate for every tower | none | DROPPED (D-ST-01) |
| Correctness for every tower (the named sorry) | none | DROPPED (D-ST-02) |
| Level uniformity of the method bodies | none | DROPPED (D-ST-03) |
| Every level built by the radical rule has `z_i>0` | none | DROPPED (D-ST-04) |
| Degree at most `2^n`; `2^n` leaves; cost `c^n` | none | DROPPED (D-ST-05, D-ST-06) |
| Kepler data facts and the worked Kepler table | none | DROPPED (D-ST-07, D-ST-08, D-ST-09) |
| Sample runs, `Decimal` cross-check, 3000-tree check | none | DROPPED (D-ST-10) |
| Cited route (b): resultants, Sturm, gcd | none | DROPPED (D-ST-11) |
| `A06`, `A15`, wave-integral composition | none | DROPPED (D-ST-12) |
| Direct `Tower.z` mutation with `z=0` (outside the claim) | none | DROPPED (D-ST-13) |
| Exact instance arithmetic of the sample | none | DROPPED (D-ST-14) |

No case of R is omitted: every branch of the sign, inverse and radical rules has an eligible
row; every part needing induction, field theory, a read join, physics, `A06`/`A15`/wave-integral
composition or numerical evidence is named in DROPPED.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D-ST-01 | Termination of `sign` and `inv` for every tower ("every call drops the level by one, so every call terminates") | needs the level-induction frame over nested pairs; chemlean has no recursion/induction rule over recursive data (`r2-g10` join 1, its named sorry). The per-level arithmetic is in A4-17, but the universal termination statement is not a one-step implication |
| D-ST-02 | `the_decision_is_correct_for_every_tower`: for every tower and element, `Tower.sign` returns the true sign | the named `sorry`; structural induction over nested pairs and the outer natural-number frame. This is the central blocker; only its level-local content is extracted (A4-11..A4-19) |
| D-ST-03 | Level uniformity of the bodies: `l` appears only in level-`l-1` calls and `self.z[l]` | read from the source; unproved read-only join (`r2-g10` join 2), not an algebraic implication |
| D-ST-04 | Invariant that every stored radicand `z_i` has value `> 0` | read from `Num.sqrt`'s code plus induction at the lower level (`r2-g10` join 3); a code-reading join. A4-03 uses `z>0` only as an antecedent |
| D-ST-05 | Degree at most `2^n` over `Q` for `n` quadratic steps (`[K_n:Q] = prod [K_i:K_{i-1}] <= 2^n`) | field theory: the tower law and `[K_i:K_{i-1}] <= 2`; no chemlean field theory, and a cited standard fact |
| D-ST-06 | Representation as a depth-`n` binary tree with `2^n` rational leaves, and cost about `c^n` | combinatorial induction on tree depth (no tree type in chemlean) and algorithmic complexity accounting; external, not an algebraic step |
| D-ST-07 | `E_in` lies in `Q(r_12)`, `L_in^2` is rational, `e^2 = |LRL|^2 >= 0` | physics read from the repo notes; the unproved read-only join 2. Not a self-contained scalar implication, and the last is a squared-norm fact of the dynamics, not of the sign procedure |
| D-ST-08 | `a = -k/(2 E_in)` needs `E_in < 0`; periapse `a(1-e)`, apoapse `a(1+e)`; apsides are the roots of the radial equation | textbook orbital dynamics and definitions; identifying these with the algebraic quantities is a physical reading, not an algebraic step. The pure substitution `periapse=a(1-e)` is trivial notation, not a claim |
| D-ST-09 | `r_12 = sqrt(r.r)`, `mu = m1 m2/(m1+m2)`, `k = G m1 m2` as rational data, and the level table (1,1,0,1,2,2) | definitions plus the depth claim; the depth levels rest on D-ST-05, and the mass/energy formulas are physics read from notes, not derived in the leaf |
| D-ST-10 | Sample `m=(1,2)`, `r=(1,1,0)`, `v=(-1/4,1/4,1/8)` runs; the `Decimal` 60-digit cross-check; the 3000-tree random check and its one disagreement | numerical evidence only; a float or `Decimal` run is a guess and decides nothing. The exact signs it cross-checks are already rows A4-11..A4-30 |
| D-ST-11 | Route (b): integer minimal polynomial by resultants, real-root isolation by Sturm sequences, zero test by gcd, citing Basu-Pollack-Roy and Bochnak-Coste-Roy | cited mathematical sources, marked "not read here"; not used by route (a). Ineligible by the rule |
| D-ST-12 | `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, any integral or trigonometric atom | explicitly ineligible by the round rule. Node `a4-sign-tower` has no integral or trigonometric atom, so no route may import them |
| D-ST-13 | Towers built by appending to `Tower.z` directly, in particular `z=0`; the `a_zero_radicand_breaks_the_table` counterexample as a claim about the table | outside the stated claim (levels are built only by the radical rule, which never appends `z=0`). `r2-g10` shows `z=0` breaks the table; it is a boundary note, not an obligation of R |
| D-ST-14 | Exact instance arithmetic of the sample (`r_12=sqrt 2`, `E<0`, `depth=2`, `0<e<1`, `0<periapse<apoapse`, thresholds `1/10..3`) | instance substitution and evidence for the sample, not part of the universal claim; the general content is A4-01..A4-30 |

## Boundary

This ledger is a mechanical decomposition, not a proof of `a4-sign-tower`. It does not prove
the table for all towers, does not prove termination, does not prove the degree bound, and does
not close `a4-sign-tower` or `A`. Every eligible row is a single exact implication over scalars;
every piece that needs the level induction, field theory, a read-only join, physics, a cited
source, `A06`/`A15`/wave-integral composition, or numerical evidence is named in DROPPED. The
named sorry `the_decision_is_correct_for_every_tower` remains open; this extraction only separates
its level-local content from its induction frame.
