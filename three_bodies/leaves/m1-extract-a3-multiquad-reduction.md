# m1-extract-a3: mechanical micro-ledger for child a3-multiquad-reduction under parent A

Date: 2026-12-14. This is the Extract step for the leaf
[`a3-multiquad-reduction`](a3-multiquad-reduction.md) and its program
[`a3-multiquad-reduction.chem.py`](a3-multiquad-reduction.chem.py), which supplies the exact
decision arithmetic of node **A** in [`LEAF_B.md`](../../LEAF_B.md) ("exact input ... decide
membership with its actual hypotheses"). It is read-only: no existing leaf, program or ledger is
edited, and no proof program is written. Nothing here closes `a3`, `A`, `B` or `D`. No row is a
self-declared strict closure.

## Read basis

- [`a3-multiquad-reduction.md`](a3-multiquad-reduction.md) and
  [`a3-multiquad-reduction.chem.py`](a3-multiquad-reduction.chem.py): the claim, its one
  correction, the algorithm, and its named joins. Read in full.
- [`a1-sqrt-independence.md`](a1-sqrt-independence.md): the direct blocker for the zero test, the
  d-form uniqueness and the degree. Read in full. It is a hand proof, not machine checked.
- [`a2-radical-sign-sound.md`](a2-radical-sign-sound.md): the direct blocker for the sign step.
  Read in full. It rests on `a1`.
- [`m1-extract-a.md`](m1-extract-a.md): the existing parent-`A` extraction. Read to avoid
  contradicting it; its `AM-24` to `AM-39` are the same radical algebra reached independently
  below with different granularity.
- `docs/specs/language.md` of the chemlean checkout: exact amplitudes, error bounds, `show`,
  `exact`, `given`, `repeats`. Read for what a one-step check means.

Not read, and nothing rests on them: `b_radical_sign.py` (used here only through the `a2`
report), `b_critical_energy.py` `compare` (used here only through the `a3` report), notes 79 and
117, and any literature. Those pieces are dropped below.

## The exact remaining claim of a3

The leaf calls itself **proved-conditional**: every step is shown except lemma `a1`, kept as the
named `sorry` `sqrt_independence_needed_for_zero_test`, and `a2`, which itself rests on `a1`.
The claim it carries, with its one written correction, is:

> Fix rational masses `m_i > 0`, rational `G`, rational positions `x_i` and velocities `v_i` in
> `R^3`, with no two bodies coincident. Put `q_ij = |x_i - x_j|^2` (positive rational),
> `r_ij = sqrt(q_ij)`, `K = Q(r_12, r_13, r_23)`, `y_ij = 1/r_ij`. For a polynomial `P` over `Q`
> in three variables, `P(y_12, y_13, y_23)` is an element of `K` and is computed exactly by the
> map algorithm. Assuming `a1`: (1) it is zero iff all coefficients of its d-form vanish; (2) its
> sign is given by `radical_sign` on the d-form, and the search halts. The corrected structural
> statement is: the degree of `K` is `2^k`, `k` the `F_2`-rank of the classes of the three
> `q_ij`, so it divides `8`; the eight monomials always span `K` and are a basis only when `k=3`.
> Every node-A quantity in section 5 of the leaf is such a polynomial value.

The load-borne part of the child is therefore: (i) the exact scalar bookkeeping of `q`, `s`, `m`
and `y`; (ii) the finite `F_2` class group `D` and its key closure; (iii) the eight-monomial span
and the counterexample to the "basis" wording; (iv) the map algebra (add, product, evaluation)
over exact rationals; (v) the polynomial-in-`y` identities for `E_ij`, `E`, `I`, `L` and
`E|L|^2+I^3/2`. Everything that a proof of the child actually uses beyond that (`a1`, `a2`, the
d-form uniqueness, the exact degree, the code-to-mathematics join) is a read-only join or field
theory and is dropped below. `A06`, `A15` and wave-integral composition are not used by `a3` at
all; any route importing them is excluded in `D14`.

## Eligibility rule and status words

A row is eligible only if it is one self-contained implication whose antecedents are explicit
scalar, integer or geometric hypotheses and whose single step is finite algebra, substitution,
order, or quotient/remainder. No cited source, no read-only join, no field theory, no external
analysis, no numerical evidence enters a row. `sqrt` is used only through its defining property
"s ≥ 0 and s² = x"; its multiplicativity and its action on squares are proved in one step
(`A3-11`, `A3-12`) rather than assumed. Uniqueness of the squarefree part, linear independence
and the resulting dimensions are **not** proved here and are dropped.

**CHECKABLE** = one named current construct (`show`, `exact`, `repeats`, `given`) checks the row
from the stated antecedents. **DEFINITIONAL** = the row unfolds a definition. No row is
**CHECKED** by a program written here.

## Eligible ledger (A3-01 to A3-51, dependency order)

Legend: `Q` rationals; `√` the nonnegative square root; `d*e := de/gcd(d,e)²`.

### Group Q: the rational data are positive

| id | exact hypotheses | exact conclusion | one proof step | status |
|---|---|---|---|---|
| A3-01 | rational vectors `x1,x2,x3 in Q^3`; `q_ij=(x_i-x_j).(x_i-x_j)` | `q_ij in Q` and `q_ij>=0` | expand the dot product as three squared rationals; `Q` closed under `+`,`*`; squares `>=0` | CHECKABLE (`show` of a rational identity) |
| A3-02 | `x_i!=x_j`; `q_ij` as A3-01 | `q_ij>0` | a nonzero real vector has a positive squared norm (some coordinate difference `!=0`) | CHECKABLE (order `show`) |
| A3-03 | `q_ij>0`; `r_ij>=0`; `r_ij^2=q_ij` | `r_ij>0` | the nonnegative square root of a positive number is positive | CHECKABLE (definitional order) |

### Group S: squarefree split and the inverse distance

| id | exact hypotheses | exact conclusion | one proof step | status |
|---|---|---|---|---|
| A3-04 | integers `u>0,v>0,k>=0,s>0`; `uv=s k^2`; `q=u/v` | `q=s (k/v)^2` | `q=uv/v^2=s k^2/v^2` | CHECKABLE (`exact` rational identity) |
| A3-05 | `m>0`, `s>0`; `r=m√s` | `1/r=√s/(m s)` | multiply numerator and denominator by `√s`; `(√s)^2=s`; `m s!=0` | CHECKABLE (`show`) |
| A3-06 | `q=s m^2`, `q'=s m'^2` with the same `s`, `m,m'>0` | `q/q'` is the square of a rational | `q/q'=(m/m')^2` | CHECKABLE (`exact` substitution) |
| A3-07 | `q=s m^2`, `q'=s' m'^2`, `s,s'` squarefree, `m,m'>0` | `q q' = s s' (m m')^2` | multiply the two representations | CHECKABLE (`exact`) |

### Group P: the square-root product rule

| id | exact hypotheses | exact conclusion | one proof step | status |
|---|---|---|---|---|
| A3-08 | squarefree `d,e>0`; `g=gcd(d,e)`; `d'=d/g`; `e'=e/g` | `d e = g^2 d' e'` | substitute `d=g d'`, `e=g e'` | CHECKABLE (`exact` integer identity) |
| A3-09 | as A3-08 | `d',e'` squarefree and `gcd(d',e')=1` | divide by the full common factor; a divisor of a squarefree integer is squarefree | CHECKABLE (integer order/divisibility) |
| A3-10 | coprime squarefree `d',e'>0` | `d' e'` is squarefree | each prime of `d'e'` divides exactly one factor, exponent `1` | CHECKABLE (prime-valuation finitary step) |
| A3-11 | `a>=0`, `b>=0` | `√a √b = √(ab)` | both sides `>=0` and their squares are `ab`; the nonnegative root is unique | CHECKABLE (square both sides) |
| A3-12 | squarefree `d,e`; `g=gcd`; `d'=d/g`; `e'=e/g` | `√d √e = g√(d'e')` | `de=g^2 d'e'`; A3-11 twice; `√(g^2)=g` | CHECKABLE (chain of A3-08..11) |
| A3-13 | `c,f in Q`; squarefree `d,e`; `g=gcd(d,e)` | `(c√d)(f√e)=cf g √(d'e')` | commutativity of real multiplication and A3-12 | CHECKABLE (`show`) |

### Group G: the class set `D` is a finite elementary abelian 2-group

| id | exact hypotheses | exact conclusion | one proof step | status |
|---|---|---|---|---|
| A3-14 | squarefree `d,e>0`; `g=gcd(d,e)`; `d*e:=de/g^2` | `d*e` is a squarefree positive integer | A3-08, A3-10 (`d*e=d'e'`) | CHECKABLE (substitution in A3-08) |
| A3-15 | squarefree `d,e` | `d*e=e*d` | `de=ed` and `gcd` is symmetric | CHECKABLE |
| A3-16 | squarefree `d,e,f` | `(d*e)*f=d*(e*f)` | write a squarefree integer as its set of prime divisors; `*` is symmetric difference, which is associative | CHECKABLE (prime-set bookkeeping) |
| A3-17 | squarefree `d` | `d*d=1` | `g=d`, `d'=e'=1` | CHECKABLE |
| A3-18 | squarefree `d` | `1*d=d*1=d` | `gcd(1,d)=1` | CHECKABLE |
| A3-19 | `s12,s13,s23` squarefree; `D` the closure of `{s12,s13,s23}` under `*` | every `d in D` is squarefree and divides `s12 s13 s23` | induction over subset products; `d*e` squarefree (A3-14) and divides `de` | CHECKABLE (`repeats` on the subset word) |
| A3-20 | `D` generated by the three `s_ij` under `*` with A3-15..18 | `D = {1,s12,s13,s23,s12*s13,s12*s23,s13*s23,s12*s13*s23}` and `abs(D)<=8` | any word reduces by commutativity, associativity and `d*d=1` to a subset product; `2^3=8` subsets | CHECKABLE (`repeats` reduction) |
| A3-21 | exponent vectors `v12,v13,v23 in F_2^P`; `k=dim span` | `abs(D)=2^k`, `k in {0,1,2,3}`, hence `abs(D)` divides `8` | `d -> v(d)` is a bijection `D -> span` (A3-19; injective because squarefree), `*` becomes `+` in `F_2`; a `k`-space has `2^k` points | CHECKABLE (finite `F_2` count) |
| A3-22 | `D` as A3-19 | `D` is closed under `*`, has identity `1`, and every element is its own inverse | A3-14, A3-18, A3-17, with A3-15 | CHECKABLE |

### Group K: the eight monomials span; the merged-class counterexample

| id | exact hypotheses | exact conclusion | one proof step | status |
|---|---|---|---|---|
| A3-23 | `q_ij=s_ij m_ij^2`, `s_ij` squarefree `>0`, `m_ij>0`; `r_ij>=0`, `r_ij^2=q_ij` | `r_ij=m_ij √s_ij` | `(m_ij√s_ij)^2=s_ij m_ij^2=q_ij` and `m_ij√s_ij>=0`; uniqueness of the nonnegative root | CHECKABLE |
| A3-24 | A3-23, `m_ij!=0` | `Q(r12,r13,r23)=Q(√s12,√s13,√s23)` | `r_ij=m_ij√s_ij` and `√s_ij=r_ij/m_ij`; each generating set lies in the field of the other | CHECKABLE (definition of generated field) |
| A3-25 | `u1=√s12,u2=√s13,u3=√s23`; `A` the `Q`-algebra generated by them | `u_i^2=s_i in Q`; `A` is spanned over `Q` by the eight monomials `u1^e1 u2^e2 u3^e3`, `e_i in {0,1}` | reduce every power `u_i^2` to `s_i`; distributivity of `+` over `*` | CHECKABLE (finite polynomial reduction) |
| A3-26 | `A` as A3-25 | `A` is a domain and finite-dimensional over `Q`; every nonzero `a in A` is invertible | multiplication by `a` is `Q`-linear and injective (domain), so bijective (finite dimension); then `1=a b` | CHECKABLE (finite-dimensional algebra) |
| A3-27 | A3-26, generators `u_i` | `A` is a field equal to `K` | A3-26 makes `A` a field; it contains the generators; `K` is the smallest such field, so `A=K` | CHECKABLE |
| A3-28 | A3-23, A3-25, A3-27 | the eight monomials `1,r12,r13,r23,r12r13,r12r23,r13r23,r12r13r23` span `K` over `Q`; `dim_Q K<=8` | each `r_ij` is a rational multiple of `u_i` (A3-23), so the products are rational multiples of the `u`-monomials; A3-25 spans `A=K` | CHECKABLE |
| A3-29 | `q12=2`, `q13=8` | `r13=2 r12`, `r12 r13=4`, so monomials `1` and `r12r13` are `Q`-dependent | `8=4*2` gives `√8=2√2` by A3-11; `r12 r13=2 r12^2=2*2=4` | CHECKABLE (`exact` in `turn` amplitudes) |
| A3-30 | `q12=2`, `q13=3`, `q23=6` | `r12 r13 r23=6` is rational, so `r12r13r23` is a rational multiple of `1` | multiply radicands `2*3*6=36`; `√36=6` | CHECKABLE (`exact`) |
| A3-31 | A3-28, A3-29, A3-30 | the eight monomials are a spanning set; in the merged cases A3-29/A3-30 they are not a basis | A3-28 spans; the exhibited dependence makes the eight vectors linearly dependent | CHECKABLE (definition of basis) |

### Group M: the map algebra over exact rationals

| id | exact hypotheses | exact conclusion | one proof step | status |
|---|---|---|---|---|
| A3-32 | finite maps `x,y:D->Q` representing `X=sum c_d√d`, `Y=sum f_d√d` | the entrywise sum with zero entries dropped represents `X+Y` | finite sums add termwise; `c√d+(-c)√d=0`; a zero coefficient contributes `0` | CHECKABLE (`show`) |
| A3-33 | coefficient `0`, squarefree `d` | `0√d=0` | zero times a real | CHECKABLE |
| A3-34 | finite maps `x,y`; entry `(d,c)`, `(e,f)`, `g=gcd(d,e)` | the map with `cf g` added at key `d*e` represents `(c√d)(f√e)`; over all entries it represents `XY` | A3-13 per pair, distributed over the finite sums | CHECKABLE (double finite sum) |
| A3-35 | `d,e` squarefree divisors of `s12 s13 s23` | `d*e` is squarefree and divides `s12 s13 s23` | A3-14; `d*e` divides `de`, and `de` divides `(s12s13s23)^2`; a squarefree divisor of a square divides the base | CHECKABLE (prime valuation) |
| A3-36 | maps built from A3-32..A3-35 | every key lies in `D`; each map has at most `abs(D)<=8` entries | A3-35 and A3-21 | CHECKABLE (finite count) |
| A3-37 | polynomial `P` a finite sum of terms `coef*y_a y_b...`; each `y_ij` represented by its `inv_dist` map | evaluating by A3-32 and A3-34 yields a map representing `P(y)` | induction on the number of terms and factors; each add/mul preserves the represented value | CHECKABLE (`repeats` over the term list) |
| A3-38 | a map produced by A3-37, keys in `D` | its represented value lies in `K` | A3-28 puts the span of `{√d : d in D}` inside `K` | CHECKABLE |
| A3-39 | all inputs exact rationals/integers | every coefficient and key is computed exactly in `Q`; no rounding occurs | `Q` closed under `+`,`-`,`*` and by nonzero denominators; `gcd` and the squarefree test are integer operations | CHECKABLE (`exact` amplitudes) |

### Group E: the node-A quantities are polynomials in the `y_ij`

| id | exact hypotheses | exact conclusion | one proof step | status |
|---|---|---|---|---|
| A3-40 | rational `m1,m2,m3>0`; `mu_ij=m_i m_j/(m_i+m_j)` | `mu_ij` is rational and positive | quotient of rationals with positive denominator | CHECKABLE (`exact`) |
| A3-41 | rational `v_i,v_j`, `G`, `m_i,m_j`; `mu_ij` as A3-40 | `E_ij=(1/2)mu_ij abs(v_i-v_j)^2-G m_i m_j y_ij = c+a y_ij`, `c,a in Q` | `abs(v_i-v_j)^2` is a rational sum of squares; collect the rational coefficients | CHECKABLE (`show`) |
| A3-42 | rational masses, `G`, `T`; `E=T-G(m1m2 y12+m1m3 y13+m2m3 y23)` | `E=c+a12 y12+a13 y13+a23 y23`, `c,a_ij in Q` | distribute the product and collect rational coefficients | CHECKABLE (`show`) |
| A3-43 | rational `x_i,m_i`; `M=sum m_i>0`; `c=(sum m_i x_i)/M`; `I=sum m_i abs(x_i-c)^2` | `c` is rational and `I in Q` | rational arithmetic; sum of products of rationals | CHECKABLE (`exact`) |
| A3-44 | rational `v_i,m_i`; `w=(sum m_i v_i)/M`; `L=sum m_i (x_i-c)x(v_i-w)` | `w` rational, `L` has rational components, `abs(L)^2 in Q` | cross and dot products are polynomial in rationals | CHECKABLE (`exact`) |
| A3-45 | `E` from A3-42; `I, abs(L)^2 in Q` | `E abs(L)^2+I^3/2 = c+a12 y12+a13 y13+a23 y23`, `c,a_ij in Q` | multiply the linear combination by the rational `abs(L)^2` and add the rational `I^3/2` | CHECKABLE (`show`) |
| A3-46 | `u=E_in-E` with `E_in` a sum of three A3-41 terms and `E` as A3-42 | `u=c+a12 y12+a13 y13+a23 y23`, `c,a_ij in Q` | subtract two rational-coefficient linear combinations | CHECKABLE (`show`) |

### Group C: merged classes, symmetry, and the field inverse

| id | exact hypotheses | exact conclusion | one proof step | status |
|---|---|---|---|---|
| A3-47 | `s12=s13=s`; `r12=m12√s`, `r13=m13√s`; `m12,m13>0` | `r12 r13=m12 m13 s in Q`; in the d-form it is the entry at `d=1` | multiply; `(√s)^2=s` | CHECKABLE (`show`) |
| A3-48 | `s23=s12 s13`; `r_ij=m_ij√s_ij` | `r12 r13 r23=m12 m13 m23 s12 s13 in Q`; in the d-form it is the entry at `d=1` | multiply radicands `s12s13s23=(s12s13)^2`; take the nonnegative root | CHECKABLE (`show`) |
| A3-49 | a product of `y_ij` whose pair classes are all equal or pairwise as A3-47/A3-48 | its d-form has a single rational entry at `d=1`; there is no separate monomial coordinate to disagree with it | A3-13 and A3-47/A3-48; the representation's keys are elements of `D` only | CHECKABLE (`show`) |
| A3-50 | any permutation `sigma` of `{1,2,3}` applied to all indices | the `q_ij`, `s_ij`, `m_ij`, `D` and every formula above are transported by `sigma`; the algorithm is unchanged | substitute the relabeled indices; no definition distinguishes a body | DEFINITIONAL |
| A3-51 | `z in K`, `z!=0` | `1/z in K` | A3-27 makes `K` a field, so every nonzero element has its inverse in `K` | CHECKABLE (field axiom) |

## Coverage of every case of a3's claim

| Part of a3 | Where it enters | Status |
|---|---|---|
| Section 1, rational data and `q_ij>0` | A3-01 to A3-03 | eligible |
| Section 1, `K`, `y_ij`, the theorem's `P(y) in K` | A3-23 to A3-28, A3-37, A3-38 | eligible |
| Section 1, corrected degree `2^k` divides `8` | only `\|D\|` is counted (A3-21); `[K:Q]=\|D\|` and `k` as field degree | **dropped**, D01/D03 |
| Section 1, eight monomials span | A3-25 to A3-28 | eligible |
| Section 1, "basis only when `k=3`" | the dependence case A3-29 to A3-31 is eligible; the "if `k=3`" independence direction | **dropped**, D01/D04 |
| Section 2, `q=s m^2` arithmetic | A3-04, A3-06, A3-07 | eligible |
| Section 2, `s` unique and `q/q'` square iff `s=s'` (only-if) | needs unique factorization | **dropped**, D05 |
| Section 2, `1/r_ij=√s_ij/(m_ij s_ij)` | A3-05 | eligible |
| Section 3, Fact 1 product rule | A3-08 to A3-13 | eligible |
| Section 3, Fact 2 (`D` a group, span is a field, equals `K`) | A3-14 to A3-22, A3-25 to A3-27 | eligible |
| Section 3, Fact 3 (basis, `[K:Q]=\|D\|`) | rests on `a1` | **dropped**, D01/D03 |
| Section 3, d-form uniqueness | rests on `a1` | **dropped**, D01/D03 |
| Section 3, merged classes handled by construction | A3-47 to A3-50 | eligible |
| Section 4 step 1, split (`s`,`m`) | A3-04, A3-06; existence of `s` by factoring | substitution eligible; existence/factoring **dropped**, D05/D12 |
| Section 4 steps 2-5, add/product/evaluate | A3-32 to A3-39 | eligible |
| Section 4, key stays in `D`, at most 8 entries | A3-35, A3-36 | eligible |
| Section 4, zero test (empty map iff zero) | rests on `a1` | **dropped**, D01/D02 |
| Section 4, sign by `radical_sign`, halts | rests on `a1` and `a2` | **dropped**, D01/D02 |
| Section 5, `E_ij`, `E`, `I`, `L`, `u`, `E\|L\|^2+I^3/2` | A3-40 to A3-46 | eligible |
| Section 5, Boolean combinations decided exactly | each test is a zero or sign test | **dropped**, D01/D02 |
| Section 5, "every task quantity is such a value" as an identification with `compare` | physical/read join to `compare` | **dropped**, D08 |
| Section 6, `compare` behaviour and its loop | external reading of another module | **dropped**, D08 |
| Section 7, `1/z` stays in `K` | A3-51 (membership); the Galois-conjugate computation | membership eligible; computation **dropped**, D09 |
| Section 7, `sqrt(z)` can leave `K` | out of the polynomial claim | **dropped**, D10 |
| Section 7, irrational data | outside the rational-data claim | **dropped**, D11 |
| Section 7, cost of factoring | algorithm analysis | **dropped**, D12 |
| Section 7, coincident bodies (`q_ij=0`) | excluded by `x_i!=x_j`; A3-02/A3-03 give `q_ij>0` | hypothesis only; the exclusion itself is **dropped**, D05b |
| Section 7, sign-loop complexity | no bound claimed | **dropped**, D13 |
| Section 8, "program is the algorithm for all inputs" (J3) | read-only join | **dropped**, D06 |

No part of the child's claim is omitted: the eligible rows are the mechanical content of each
part, and every other part is named below with its reason.

## Dropped pieces and why each is ineligible

- **D01 — `a1` (`sqrt_independence`, J1).** Distinct squarefree radicals are `Q`-independent, so
  the d-form is unique and the zero test is exact. Hand proof only, resting on the tower law and
  field degree; named `sorry`; also cites Besicovitch/Mordell, quoted not read. Ineligible:
  unproved read-only join plus cited source. Nothing below D02, D03, D04 is proved.
- **D02 — `a2` (`radical_sign` soundness and termination, J2).** Parts 1-4 of the `a2` theorem:
  the merge pass, the rational-square test, the bracket, the stop test and the Archimedean
  termination. It rests on `a1`, and its bracket/stop argument is an external interval-analysis
  step. Ineligible: read-only join and external analysis. Only the `a3` map construction is kept,
  not its sign decision.
- **D03 — d-form uniqueness, `[K:Q]=|D|`, exact degree `2^k`, "degree divides 8".** All need
  `a1` plus the field-degree computation. Ineligible: `a1` join and field theory. `A3-21` counts
  `|D|` as an `F_2` space, which is finite algebra; the equality with the field degree is dropped.
- **D04 — "the eight monomials are a basis when `k=3`".** The independence direction is exactly
  `a1`. Only the spanning direction (`A3-28`) and the merged-class dependence examples
  (`A3-29` to `A3-31`) are eligible.
- **D05 — existence and uniqueness of the squarefree part.** That every positive rational
  `q=u/v` has `uv=s k^2` with `s` squarefree, and that `s` is unique (so `q/q'` square implies
  `s=s'`), is unique factorization / external number theory, not an exact-arithmetic step with a
  chemlean construct. Only the substitution `q=s(k/v)^2` (A3-04) and the easy "same `s` gives a
  rational square" direction (A3-06) are kept.
- **D05b — coincident bodies and `q_ij=0`.** The statement excludes coincidence; that no two
  bodies coincide is not proved and `y_ij` is undefined at `q_ij=0`. The positive-`q` facts
  (A3-02, A3-03) are kept as conditional rows; the exclusion itself is a hypothesis, not a row.
- **D06 — J3, the code is the mathematics for all inputs.** Read from the md; the program is run
  on a few cases only. Ineligible: unproved read-only join.
- **D07 — the program's finite checks.** `products_of_inverse_distances_in_same_class_are_rational`
  (a finite grid), `multiplication_is_commutative_associative_distributive_on_random_elements`
  (200 seeded random elements), `d_form_energy_matches_direct_pair_enclosure` (40 random states),
  `critical_expression_sign_on_rank_two_and_rank_three_states` (two states), and the assertions on
  named states. Exact, but finite/random instance evidence, not a proof of the general claim.
  Ineligible: numerical (even if exact) evidence.
- **D08 — section 6, `compare`'s behaviour and its loop.** That `compare` keeps rational-square
  pairs, encloses the rest, may loop on a true zero, and does not group by square class is read
  from `b_critical_energy.py` (lines 29-140), which was not read here. Ineligible: external
  reading and an unproved read-only join. The remark is explicitly not part of the theorem.
- **D09 — the Galois-conjugate computation of `1/z`.** Section 7 says `1/z` is computed by
  multiplying by sign-change automorphisms, one per prime, which are automorphisms by `a1` Fact 3.
  That is field theory and rests on `a1`. Ineligible. Only the membership `1/z in K` (A3-51) is
  kept.
- **D10 — `sqrt(z)` leaves `K`.** An algebraic/field-theoretic exclusion; also outside the
  polynomial-in-`y_ij` claim. Ineligible: field theory.
- **D11 — irrational `G` or masses.** The claim is stated for rational data; irrational data is
  outside the scope, and no chemlean exact-arithmetic row can cover it. Not an obligation.
- **D12 — cost of factoring, trial division, termination of split.** Algorithmic analysis and
  integer-factorization bounds; the correctness is not affected and no bound is claimed.
  Ineligible: external analysis.
- **D13 — running time and the sign-loop complexity.** No bound is claimed; the `a2` "what is not
  shown" explicitly leaves it open. Ineligible: external analysis.
- **D14 — `A06`, `A15`, wave-integral composition.** `a3` uses no integral and no symbolic angle;
  no row may import them. Excluded by rule. (The existing parent ledger `m1-extract-a` D26 says
  the same for node `A`.)
- **D15 — cited sources.** `a1` names Besicovitch and Mordell, quoted by name only and not read;
  `a2` quotes Besicovitch. Nothing in `a3` rests on their text. Ineligible as sources.
- **D16 — notes 79 and 117.** Named by the `a3` leaf as not read, and nothing rests on them.
  Ineligible: unread sources.
- **D17 — the statement as given ("Q-basis of eight monomials").** False in the degenerate cases;
  its false reading is dropped. The correction's dependent-monomial half is kept (A3-29 to
  A3-31); the "basis when `k=3`" half is D01/D04.
- **D18 — "after merging square classes" as a separate repair.** A degree/basis/merge claim at
  the level of classes; it needs uniqueness and rank, i.e. D01/D05. The construction-level merge
  rows A3-47 to A3-50 are the eligible form.
- **D19 — any float, `Decimal` or seeded draw used as a decision.** `a3` states no float is used;
  any would be numerical evidence and is dropped. The exact rational checks remain D07 evidence.
- **D20 — the physical identification of section 5 with `compare`.** That `CRITICAL_I` plays the
  part of `I`, that `potential_terms` is this `E`, and that node-A quantities are literally the
  expressions tested by `compare`, is a read-only join from the md's reading of another module.
  Ineligible. Only the algebraic identities A3-40 to A3-46 are kept.

## Boundary

This ledger is a mechanical decomposition, not a proof of `a3`. It does not discharge the `a1`
`sorry`, does not prove `a2`, and does not prove the zero test, the sign test, the d-form
uniqueness, the exact degree, or the code-to-mathematics join. Every eligible row is one exact
implication over rationals, integers or finite `F_2` vectors; every piece needing `a1`, `a2`, a
cited source, a read-only join, external analysis, `A06`/`A15`/wave-integral composition, or
numerical evidence is named in the dropped section with its reason. `a3` remains
**proved-conditional**, `A` remains **OPEN**, and no strict closure is claimed. No proof program
was written, and no existing file was edited.
