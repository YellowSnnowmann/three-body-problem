# m1-extract-a6: mechanical micro-ledger for child a6-parametric-family-qe under parent A

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`a6-parametric-family-qe` of parent `A` in [`LEAF_B.md`](../LEAF_B.md). It is read-only: no
existing leaf, program or ledger is edited, and no proof program is written. It extracts only
elementary obligations that current chemlean could check as exact algebra, order, substitution
or quotient/remainder steps. Nothing here closes `a6`, `A` or `M1`, and no row is a
self-declared strict closure.

## The exact remaining claim of child a6

[`a6-parametric-family-qe.md`](a6-parametric-family-qe.md), Lemma A6 (read): let `phi(x,c)` be a
quantifier-free polynomial formula over `Q` in `x in R^n` and `c in R^m`, built from atoms
`p(x,c)=0` and `p(x,c)>0` with `p in Q[x,c]`; let `Omega = {x : exists c, phi(x,c)}`. For an
exactly-given real algebraic point `x` of type (1) rational, (2) in a tower
`Q(sqrt s_1,...,sqrt s_k)` over positive rationals, or (3) a root of a given nonzero rational
polynomial with a rational isolating interval, decide `x in Omega`, and the answer is right.

The leaf is **proved-conditional** on Theorem T (Tarski-Seidenberg quantifier elimination with
effectiveness, the named sorry `tarski_seidenberg`). The whole decision therefore splits into:
(i) one application of T to `phi`, giving a finite quantifier-free `psi` (DROPPED, cited
theorem); (ii) sign decisions of the finitely many atoms `p(x)` at the exact point (the
arithmetic core, partly eligible); (iii) evaluation of the Boolean combination (eligible); (iv)
assembling a yes/no answer (depends on (i) and on the zero tests, DROPPED). Rows below are the
eligible arithmetic of (ii) and (iii). Everything else is in DROPPED with its reason.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar hypotheses and whose one step is finite algebra, order, substitution, or
quotient/remainder, with no field theory, no cited source, no read-only join, no external
analysis and no numerical evidence. A desired conclusion is never placed among a row's
hypotheses: the "nonzero" and "bracket excludes 0" conditions that appear in rows are genuine
branch hypotheses of a sign sub-step, not the membership answer. `sqrt(q)` appears only with a
stated positive `q` and means the nonnegative real square root. The general nested-radical
decision theory (`a1`) and quantifier elimination (Theorem T) are dropped.

## Eligible ledger (A6-01 to A6-19, dependency order)

Legend: `Q` rational; `sqrt` is the nonnegative real square root; an *atom* is `p(x)=0` or
`p(x)>0`; a *bracket* is a rational interval `[L,U]` known to contain a real value. Every row
is one step. No row needs a new proof rule; no row uses `A06`, `A15`, wave-integral composition,
a cited source, a read join, external analysis, or numerical evidence.

### Reduction and Boolean assembly

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| A6-01 | none | `x in R^n`, `p in Q[x]`; the sign of `p(x)` is decided as one of `{-1,0,+1}`; an atom is `p(x)=0` or `p(x)>0` | the atom's truth value is decided: `p(x)=0` is true iff the sign is `0`; `p(x)>0` is true iff the sign is `+1` | read the atom off the decided sign (order trichotomy) | CHECKABLE (`show`) |
| A6-02 | A6-01 | `psi` is built from finitely many atoms by `and`, `or`, `not`; each atom has a decided truth value | `psi` has one decided truth value, computed in finitely many steps | bottom-up evaluation with the two-element truth tables of `and`, `or`, `not` | CHECKABLE (`show`, finite truth table) |

### Case 1: rational x

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| A6-03 | none | `p in Q[x_1..x_n]`; `x=(r_1..r_n) in Q^n` | `p(x) in Q` | substitute the rationals; `Q` is closed under `+` and `*`; reduce exactly | CHECKABLE (`exact`) |
| A6-04 | none | `r in Q` | exactly one of `r<0`, `r=0`, `r>0` holds, decided exactly | write `r=m/d` with `d>0` integers; compare `m` with `0` | CHECKABLE (`exact`) |

### Case 2: x in the sqrt tower

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| A6-05 | none | `a,b in Q`, `a>=0`, `b>=0`; `s=sqrt(a)`, `t=sqrt(b)` | `s t = sqrt(a b)` | both sides are `>=0` and have square `a b`; a nonnegative number has one nonnegative square root | CHECKABLE (`show`) |
| A6-06 | A6-05 | `t_1..t_L` positive rationals; each coordinate `x_i` is a `Q`-linear combination of monomials in the `sqrt(t_l)` (equivalently of `sqrt(u)` for finitely many positive rationals `u`); `p in Q[x]` | `p(x)=sum_j a_j sqrt(u_j)`, finitely many `a_j in Q`, each `u_j` a finite product of the `t_l` (positive rational) | expand `p(x)` into monomials; on each monomial combine roots by A6-05 and use `(sqrt(u))^2=u`; collect rational coefficients | CHECKABLE (`show`, finite expansion) |
| A6-07 | none | `a in Q`; `t in Q`, `t>0`; rationals `lo,hi` with `0<lo<=sqrt(t)<=hi` and `hi-lo<=2^(-N)`, `N>=0` integer | `a sqrt(t)` lies in `[a lo,a hi]` if `a>=0`, in `[a hi,a lo]` if `a<0`; the interval width is `abs(a)(hi-lo)<=abs(a) 2^(-N)` | multiply `0<lo<=sqrt(t)<=hi` by `a`, splitting on `sign(a)`; the width scales by `abs(a)` | CHECKABLE (`show`) |
| A6-08 | none | finite real `x_j` with `L_j<=x_j<=U_j`; rationals `a_j`; `S=sum_j a_j x_j` | `S` lies in `[L,U]` with `L=sum_{a_j>=0} a_j L_j + sum_{a_j<0} a_j U_j` and `U=sum_{a_j>=0} a_j U_j + sum_{a_j<0} a_j L_j` | multiply each `L_j<=x_j<=U_j` by `a_j` (sign cases) and add the finitely many order inequalities | CHECKABLE (`show`) |
| A6-09 | A6-07, A6-08 | `p(x)=sum_j a_j sqrt(u_j)` as A6-06; each `sqrt(u_j)` in `[L_j,U_j]` with `U_j-L_j<=2^(-N)`; `C=sum_j abs(a_j)` | `p(x)` lies in the interval `[L,U]` of A6-08 and `U-L<=C 2^(-N)` | apply A6-07 to each term, then A6-08; add the width bounds | CHECKABLE (`show`) |
| A6-10 | none | `C in Q`, `C>=0`; `delta>0` real | there is an integer `N>=0` with `C 2^(-N)<delta` | if `C=0` take `N=0`; else Archimedean: choose integer `N` with `2^N>C/delta` (powers of 2 are unbounded), so `C 2^(-N)<delta` | CHECKABLE (`for_each_n`, elementary Archimedean order) |
| A6-11 | none | real `y`; rationals `L<=U` with `y in [L,U]`; `0 not in [L,U]` | `sign(y)=sign(L)=sign(U)`: `y>0` if `L>0`, `y<0` if `U<0` | `0 not in [L,U]` gives `L>0` or `U<0`; then `y` lies between `L` and `U`, hence shares their sign | CHECKABLE (`show`) |
| A6-12 | none | `q in Q`, `q>0` | `sqrt(q)>0` and `(sqrt(q))^2=q` | the nonnegative square root of a positive number is positive; definition of `sqrt` | CHECKABLE (`exact`) |

### Case 3: general algebraic x (evaluation core only)

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| A6-13 | none | intervals `A=[a1,a2]`, `B=[b1,b2]` with `a1<=a2`, `b1<=b2`; reals `a in A`, `b in B` | `a b` lies in `[min(a1b1,a1b2,a2b1,a2b2), max(a1b1,a1b2,a2b1,a2b2)]` | bilinearity of `a b` plus monotonicity in each variable: the extreme products are at endpoints | CHECKABLE (`show`) |
| A6-14 | A6-08, A6-13 | `theta` real with `theta in [lo,hi]` (rational `lo<=hi`); rationals `B_0..B_d`; `H_d=[B_d,B_d]`; for `k=d-1..0`, `H_k=[B_k,B_k]+H_{k+1}*[lo,hi]` using A6-13 and A6-08 | `p(theta) in H_0` for `p(z)=sum_{k=0}^d B_k z^k` | induction down the Horner nesting: the suffix value lies in `H_{k+1}`, so `theta*suffix in H_{k+1}*[lo,hi]`, then add `B_k` | CHECKABLE (`show`, finite induction) |
| A6-15 | A6-12 | `q in Q`, `q>0`; rationals `0<lo<=hi` with `lo^2<=q<=hi^2` | `lo<=sqrt(q)<=hi` | `t->t^2` is increasing on `[0,inf)`, and `sqrt(q)>=0` (A6-12); square the target back to `lo^2<=q<=hi^2` | CHECKABLE (`show`) |

### Worked-toy core (fixed example; exact implications, not the general decision)

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| A6-16 | A6-15 | `29929<=30000<=30276` (integer comparison) | `173/100<sqrt(3)<174/100` | divide by `10000` and apply A6-15 with `q=3`, `lo=173/100`, `hi=174/100`; strictness from the strict integer bounds | CHECKABLE (`exact`, `show`) |
| A6-17 | none | reals `x1,c` with `c>0` and `c*c<=x1` | `x1>0` | `c>0` gives `c^2>0`; then `x1>=c^2>0` | CHECKABLE (`show`) |
| A6-18 | none | reals `x2,c` with `c>0` and `c<=x2` | `x2>0` | `x2>=c>0` | CHECKABLE (`show`) |
| A6-19 | none | reals `x1>0`, `x2>0` | there is `c` with `c>0`, `c<=x2`, `c*c<=x1` | put `c=min(x1,x2,1)`; then `0<c<=1` and `c<=x2`, and `c^2=c*c<=1*c=c<=x1` | CHECKABLE (`show`) |

The toy statement `Omega={x1>0 and x2>0}` for `phi(c)=c>0 and c*c<=x1 and c<=x2` is exactly
A6-17 and A6-18 (necessity, from any witness `c`) together with A6-19 (sufficiency). This is a
genuine elementary equivalence and is eligible; the toy is not the M1 family, and its grid run
is evidence only (D17).

## Coverage of every case of child a6

| Case of `a6` | Covered by | Status of the case |
| --- | --- | --- |
| Type 1, rational `x`: sign of each atom `p(x)` | A6-03, A6-04, A6-01 | complete eligible sign decision at a rational point |
| Type 2, sqrt tower: reduction of `p(x)` to `sum a_j sqrt(u_j)` | A6-05, A6-06 | eligible expansion |
| Type 2, zero decision (`p(x)=0` iff merged coefficients vanish) | none | DROPPED (D02, D03) |
| Type 2, nonzero branch: bracket, width, sign | A6-07 to A6-11 | eligible, conditional on knowing `p(x)!=0` (branch hypothesis) |
| Type 3, general algebraic `x`: polynomial-at-root evaluation | A6-13, A6-14 | eligible interval containment |
| Type 3, construction of the simple extension, zero test, bisection halting | none | DROPPED (D04) |
| Type 3, sign from an excluding bracket | A6-11, A6-15 | eligible, conditional on the bracket |
| Boolean combination `psi` at decided atoms | A6-01, A6-02 | complete finite evaluation |
| The `psi` itself (quantifier elimination) | none | DROPPED (D01, D20) |
| Worked toy `Omega = {x1>0 and x2>0}` | A6-17 to A6-19 (and A6-16 for the sqrt point) | exact toy algebra; grid check DROPPED (D17) |
| Sections 4 and 6, non-coverage and complexity | none | DROPPED (D10 to D16, D24) |
| Whole-claim yes/no answer and termination | none | DROPPED (D22); depends on D01 and the zero tests |

No case of the claim is omitted: every case has either eligible rows covering its arithmetic
core or a DROPPED entry with the exact blocker.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D01 | Theorem T (Tarski-Seidenberg quantifier elimination with effectiveness) and CAD; Step 1 of the leaf | cited textbook theorem (Tarski 1951, Collins 1975, Bochnak-Coste-Roy), unread, named `sorry` `tarski_seidenberg`. This is the essential step; without it the claim is not proved |
| D02 | `a1` sqrt independence and its zero test: `sum a_i sqrt(x_i)=0` iff merged coefficients vanish | field degree and tower law, cited standard facts, named `sorry`; no chemlean field theory. Needed for the case-2 zero decision |
| D03 | squarefree-part existence and uniqueness, merging coefficients `c_s`, integer factoring of numerators and denominators | unique factorization and number theory, not a chemlean step; external |
| D04 | Case 3 construction: minimal polynomial, primitive element theorem, `[K:Q]`, gcd/divisibility zero test, rational root isolation by bisection, sign of the minimal polynomial at rational endpoints | field theory and cited algorithms; bisection halting is real analysis. Only the interval containment A6-13/A6-14 and the sign A6-11 survive |
| D05 | "every real algebraic point must be given exactly"; the three encodings as a total input format; "a float near a point decides nothing" | specification and reading, not algebra; no exact-encoding type in chemlean |
| D06 | Section 2 Jacobi-frame remark: adjoin radii `r` with `r*r=sum of squares`, `r>0`, clear denominators so gap, energy, angular momentum and spin become polynomial formulas over `Q`; rational or algebraic masses | read join (J4) and a reading of the dynamics; not a mechanical identity |
| D07 | Hypothesis (J4) that a given M1 or H4 certificate family has the form `exists c, phi(x,c)` | unproved read-only join; the leaf states it as a hypothesis, not a result |
| D08 | Joins J1 and J3: that the whole argument is a hand proof and that sign in the tower is decided by `a1` plus interval arithmetic (not re-run) | unproved read-only joins |
| D09 | Cited sources: Tarski (1951), Collins CAD (1975), Bochnak-Coste-Roy ch. 2 and 5; Matiyasevich (1970), Richardson (1968), Macintyre-Wilkie (1996) | cited mathematical sources, unread; none rests on them here |
| D10 | Section 4 item 1: an integer or discrete quantifier over `N` or `Z` ("exists n", "after k encounters"), and the Matiyasevich undecidability | outside the lemma; cited recursion theory and external; not a real-quantifier formula |
| D11 | Section 4 item 2: the time-`t` flow map and "stays at gaps `>=d` for all time" | non-polynomial flow statement; external dynamical analysis; not of the form `phi` |
| D12 | Section 4 item 3: `exp`, `sin`, `cos`, standalone angles, winding number; Richardson undecidability and Schanuel/Macintyre-Wilkie | transcendental atoms and cited sources; outside the semialgebraic world. Also excluded by the round rule's `A15`/wave-integral ban |
| D13 | Section 4 item 4: non-quantified infinite-dimensional parameters (a function, a time-dependent margin `eps(t)`) | outside the finite real-variable setting; no mechanical step |
| D14 | Section 4 item 5: irrational non-algebraic data (`pi`, `e`, decimal truncation taken as exact) | outside the exactly-given algebraic input; external |
| D15 | Section 4 item 6: existence of a suitable `Omega` / invariant set (the content of H4 and M1) | the lemma decides membership in a given region, not its existence; open elsewhere |
| D16 | Section 4 item 7 and Section 6: complexity, CAD doubly exponential, eight Jacobi coordinates, feasibility, ranked breakages | external complexity analysis and reading; the lemma claims no bound |
| D17 | Numerical evidence: `witness_works_on_grid`, `no_witness_when_psi_fails_on_grid`, the `k/20` rational scan, float runs, the worked-toy grid, the `3>0`/`2>0` exact checks as evidence | evidence only; decides nothing; no row rests on a float run or a grid |
| D18 | `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, and any integral or trigonometric atom | explicitly ineligible by the round rule; `a6` has no integral or trigonometric atom, so no route may import them (Section 4 items 2 and 3 are exactly these worlds) |
| D19 | The Section 3 remark: apply T to the closed sentence "exists y with `q_i(y)=0`, `y` in its box, and `phi(y,c)`" | still one application of Theorem T (D01); the claim that it decides membership is not mechanical |
| D20 | Step 2's premise that `psi` is a finite Boolean combination of atoms, and that deciding each sign then evaluating suffices; the finiteness of the atom list | the finite `psi` and its atom list are the output of Theorem T (D01); only the Boolean evaluation A6-01/A6-02 is eligible |
| D21 | Case-2 merged-coefficient zero test and case-3 "`p(x)=0` iff the minimal polynomial divides it" | zero decisions resting on D02/D04; no eligible row decides equality, only the nonzero branch sign |
| D22 | The conclusion "a terminating program returns yes or no, and the answer is right" | depends on D01 (QE), D02/D04 (zero tests) and a finite assembly; not an eligible row and no self-declared closure |
| D23 | The toy's identification with "one common margin `eps>0` and a radius" (`.chem.py` J2) and the reading that it stands for the M1 family | reading, not checked; the toy is not the M1 family |
| D24 | Section 6 claim that node A is decidable for every exact start once the invariant set is polynomial | read join to H4/M1 and the open existence step; not mechanical |

## Boundary

This ledger is a mechanical decomposition, not a proof of `a6`. It decides no membership
question, because the quantifier elimination (D01) and the zero tests (D02, D04) are dropped,
and it does not close `a6`, `A` or `M1`. Every eligible row is a single exact implication over
scalars or finite rational intervals; every piece that needs quantifier elimination, field
theory, a cited source, a read join, external analysis, `A06`/`A15`/wave-integral composition,
or numerical evidence is named in DROPPED. `--sorries` on `general_theorem.chem.py` is
unchanged; the sole parent `sorry` remains `what_is_left_is_open`.
