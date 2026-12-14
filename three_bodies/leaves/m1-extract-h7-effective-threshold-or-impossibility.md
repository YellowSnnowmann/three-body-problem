# m1-extract-h7-effective-threshold-or-impossibility: mechanical micro-ledger for h7 under H7

Read-only extraction. This file writes no proof program and edits no existing file. It splits
the exact remaining claim of child `h7-effective-threshold-or-impossibility` under parent
**H7** into elementary obligations with one proof step each, and it names every piece that is
not eligible and why. It claims no strict closure.

## Sources read

- [`h7-effective-threshold-or-impossibility.md`](h7-effective-threshold-or-impossibility.md)
  and [`h7-effective-threshold-or-impossibility.chem.py`](h7-effective-threshold-or-impossibility.chem.py),
  the whole child: the six exponent theorems and the four `sorry`.
- [`H-README.md`](H-README.md), the H7 leaf table, which records the child as **reduced** and
  says neither "effective" nor "impossible" is shown.
- [`LEAF_B.md`](../../LEAF_B.md) lines 180 and 225, which record parent H7 as `HAND` and say
  the thresholds in H6 and H7 are ineffective.
- [`m1-micro-inventory.md`](m1-micro-inventory.md), which records the child as an H7 leaf,
  non-strict.

The child's four `sorry` are the direct blockers: `bezout_lowers_dimension_and_multiplies_degree`,
`descent_runs_on_every_irreducible_subvariety`,
`no_algebraic_arc_of_the_series_with_all_orders_vanishing`, and
`dynamical_constants_are_explicit`. Through them the child names notes 122, 124, 125, 126,
129, 130, 181, 183, 184, 185, 186 and 187. I did **not** open any note. The child itself says
the algebra of notes 124 to 130 and 181 was not checked and that notes 181, 183 and 184 were
not read. Everything from those notes is treated below as a read-only or cited join and is
DROPPED.

I also opened chemlean's `docs/specs/language.md`, `every-case.md` and `each-n.md` only to
decide which steps the current prover can show. They say that `exp` and `log` of an unknown
are not in the language, that a power needs an integer literal, and that the search handles
order, products, squares, roots and positive division.

## The exact remaining claim of the child

Fix `B > 0`, the masses and `mu > 0`. Put `S` for the launch radius, `s = S^(-1/2)` and
`L = log(1/s)`, so `log S = 2 L`. The child's remaining claim is the conjunction

1. **NEG (section 2).** For `K >= 3` and `D >= 1` the Liouville exponent `D*K` is at least
   `K`, and `K > K-2`, so `D*K > K-2`; per order the exponent `D*(1/2) + D*gamma*c_H` is at
   least `1/2`. Hence Liouville alone gives no explicit exponent for any `B`.
2. **GAP (section 2).** With `k = (C+1)*l + 1` the auxiliary polynomial's error has `l+1`
   orders to spare over the Liouville bound `C*l`, and `C = c_0*B + c_1` with `c_0 = 2*D*c_h`.
3. **COUNT (section 4).** At a node where the dimension is `3`, the number of monomials
   exceeds the number of linear conditions once `l > l_0 = b/a`, where
   `b = r*(C+2)*(1 + C_1*(C+2))` is quadratic in `C` and `C` is linear in `B`.
4. **EA (sections 4 and 9).** The tree over the Q-irreducible components of `W`, run with
   the explicit `E_k`, closes at every node; `K_0 = max_A K_A` and `S_0 = s_0^(-2)` with
   `s_0 = min_A s_A` are computable from `(B, masses, mu)`.
5. **D1 to D3 (section 6).** Explicit truncation constants `E_k`, explicit cutoff and
   circle-theorem constants, and rates in the three limit statements.
6. **NOT CLAIMED.** No closed formula `N(B, masses)`; no impossibility statement. Section 9
   also leaves open an a priori bound on the search for `b_A`.

Only the scalar exponent, order, substitution and quotient/remainder content of 1 to 4 is
mechanically eligible. The geometric, analytic and dynamical content of 4 to 6 is DROPPED
below.

## Eligibility rule

A row is eligible only if it is one self-contained implication with explicit scalar
antecedents and one step of finite algebra, order, substitution or quotient/remainder. No row
assumes its own conclusion, and no row assumes a `sorry`. A hypothesis that is another row's
conclusion is named. Exponent comparisons are written as products of unknowns, as in the
child's own program; they do not use `exp`, `log` or a symbolic exponent. `shown` means the
exact claim is checked by `h7-effective-threshold-or-impossibility.chem.py`, which reports
six theorems all shown and four `sorry`. `rule` means the row composes the same order,
product, square and substitution rules and was not separately run, since this extraction
writes no program.

## Eligible obligations

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
|---|---|---|---|---|---|
| H7-01 | `K >= 3`, `D >= 1` | `D*K >= K` | `K > 0` and `D-1 >= 0`, so `(D-1)*K >= 0`; add `K` | NEG, Liouville exponent at least `K` | shown · `liouville_alone_misses_the_truncation_exponent` |
| H7-02 | `K >= 3` | `K > K-2` | `-2 < 0`; add `K` | NEG, truncation exponent `K-2` | shown · same |
| H7-03 | `D*K >= K`, `K > K-2` | `D*K > K-2` | transitivity of `<=` and `<` | NEG, Liouville loses | shown · same |
| H7-04 | `D >= 1`, `g >= 0`, `c >= 0` | `D*g*c >= 0` | `D > 0`; a product of nonnegative factors is nonnegative | NEG, height term per order | shown · `liouville_exponent_per_order_is_at_least_the_series_exponent` |
| H7-05 | `D >= 1`, `g >= 0`, `c >= 0` | `D*(1/2) + D*g*c >= 1/2` | `D/2 >= 1/2` from `D >= 1`; add H7-04 | NEG, no room per order | shown · same |
| H7-06 | `K >= 3`, `D >= 1` | `D*K - (K-2) = (D-1)*K + 2` | expand `D*K - K + 2` and collect `K` | NEG, shortfall at one monomial | rule · polynomial identity |
| H7-07 | `l >= 1`, `C >= 0`, `k = (C+1)*l + 1` | `k - C*l = l + 1` | expand `k = C*l + l + 1`; cancel `C*l` | GAP, the `l+1` surplus | shown · `the_descent_polynomial_beats_liouville_by_one_order_per_degree` |
| H7-08 | `l >= 1`, `C >= 0`, `k = (C+1)*l + 1` | `k > C*l` | H7-07 gives `k = C*l + (l+1)`, and `l+1 > 0` | GAP, polynomial beats Liouville | shown · same |
| H7-09 | `l >= 1` | `l + 1 > 0` | `l >= 1 > -1` | GAP, surplus is positive | rule · order |
| H7-10 | `c_0 = 2*D*c_h`, `D >= 1`, `c_h >= 0` | `c_0 >= 0` | a positive times a nonnegative is nonnegative | GAP, coefficient of `B` | rule · product sign |
| H7-11 | `c_0 > 0`, `B2 > B1`, `l >= 1`, `k_i = (c_0*B_i + c_1 + 1)*l + 1` for `i = 1,2` | `k_2 - k_1 = c_0*(B2 - B1)*l` | subtract the two formulas; `c_1` cancels; factor | GAP, order grows with `B` | shown · `exponent_C_is_linear_in_the_height_exponent_B` |
| H7-12 | `c_0 > 0`, `B2 > B1`, `l >= 1`, `c_1` arbitrary, `k_i` as in H7-11 | `k_2 > k_1` | H7-11, and `c_0*(B2-B1)*l > 0` | GAP, order increases with `B` | shown · same |
| H7-13 | `a > 0`, `b > 0`, `l > b/a` | `a*l > b` | multiply `l > b/a` by `a > 0` | COUNT, `l` passes `l_0 = b/a` | rule · order multiplication |
| H7-14 | `r > 0`, `C >= 0`, `C_1 > 0`, `b = r*(C+2)*(1 + C_1*(C+2))` | `b >= r*C_1*C^2` | `b = r*(C+2) + r*C_1*(C+2)^2`; both terms are nonnegative and `(C+2)^2 >= C^2` | COUNT, `b_A` quadratic in `C` | shown · `threshold_in_b_is_quadratic_in_C_when_dimension_is_three` |
| H7-15 | `r > 0`, `C >= 0`, `C_1 > 0`, `b = r*(C+2)*(1 + C_1*(C+2))` | `b > 0` | `C+2 >= 2 > 0` and `1 + C_1*(C+2) >= 1 > 0`; `r > 0` | COUNT, `b_A` positive | rule · product sign |
| H7-16 | `a > 0`, `l >= 1`, `a*l > b` | `a*l^3 > b*l^2` | `a*l - b > 0`; multiply by `l^2 > 0` | COUNT, monomials side | shown · `dimension_three_count_closes_above_a_threshold_linear_in_the_ratio` |
| H7-17 | `r > 0`, `C >= 0`, `C_1 >= 0`, `l >= 1`, `b = r*(C+2)*(1 + C_1*(C+2))` | `b*l^2 = r*((C+2)*l)*(l + C_1*(C+2)*l)` | both sides expand to `r*(C+2)*(1 + C_1*(C+2))*l^2` | COUNT, conditions side | shown · same |
| H7-18 | `a > 0`, `l >= 1`, `r > 0`, `C >= 0`, `C_1 >= 0`, `b = r*(C+2)*(1 + C_1*(C+2))`, `a*l > b` | `a*l^3 > r*((C+2)*l)*(l + C_1*(C+2)*l)` | H7-16 and H7-17, then transitivity | COUNT, count closes above `l_0` | shown · same |
| H7-19 | `r > 0`, `C_1 > 0`, `C = c_0*B + c_1`, `b >= r*C_1*C^2` | `b >= r*C_1*(c_0*B + c_1)^2` | substitute `C = c_0*B + c_1` in the bound | COUNT, `b_A` quadratic in `B` | rule · substitution |
| H7-20 | `n >= 1`, `s_1 > 0`, ..., `s_n > 0` | `min(s_1,...,s_n) > 0` | finite minimum of positive reals; induction on `n` | EA, `d = 0` and constant-`s` nodes | rule · finite minimum |
| H7-21 | `s_min = min(s_1,...,s_n) > 0`, `s_A = s_min/2` | `0 < s_A < s_i` for every `i` | `s_min/2 > 0`, and `s_min <= s_i` | EA, explicit `s_A` at a finite node | rule · order |
| H7-22 | `S > 0`, `s > 0`, `s_0 > 0`, `S*s_0^2 >= 1`, `S*s^2 = 1` | `s <= s_0` | `s^2 = 1/S <= s_0^2`; both `s` and `s_0` are nonnegative | EA, `S_0 = s_0^(-2)` | rule · squares and order |
| H7-23 | finite nonempty node set, `K_0 = max_A K_A`, `s_0 = min_A s_A`, `s_A > 0` at each node | `K_0 >= K_A` and `0 < s_0 <= s_A` for every node | definition of a finite maximum and minimum | EA, tree constants | rule · finite max/min |
| H7-24 | finite `k < K`; `s_j >= 0`, `M_j >= 0` for `k <= j < K`; `|F_K| <= A`; `|J_j| <= M_j`; `F_k = F_K - sum_{j=k}^{K-1} s_j*J_j` | `|F_k| <= A + sum_{j=k}^{K-1} s_j*M_j` | triangle inequality, then termwise `|s_j*J_j| <= s_j*M_j` | EA, Step 0 assembly kernel | rule · finite triangle sum |
| H7-25 | `A > 0`, `kappa > 0`, `0 <= u < v`, `A*u < kappa*v` | `A^2*u^2 < kappa^2*v^2` | both sides are nonnegative; square a strict inequality | EA, error gap below Liouville | rule · order and squares |
| H7-26 | `R > 0`, `f^2 > 4*R^2`, `(g-f)^2 <= R^2` | `g^2 > R^2` | `|g| >= |f| - |g-f| > 2R - R = R`; square | section 5, certificate kernel | rule · triangle and squares |

H7-20 and H7-21 cover the child's `d = 0` case and the positive part of the `s`-constant
case. H7-22 turns `S >= S_0 = s_0^(-2)` into `s <= s_0`, which is the form the tree needs.
H7-24 is the elementary order kernel of Step 0 once the bounds `|J_j| <= M_j` and `|F_K| <= A`
are granted; the derivation of `M_j` from the recurrence of note 122 is D-JBOUND. H7-25 is
the order kernel that makes a nonzero `P_A` impossible once its error is below the Liouville
bound; the Liouville bound itself is D-LIOUVILLE. H7-26 is the order kernel of the
one-sided per-input test; computing the number field and the remainder is D-CERT.

## Coverage of the claim

- **NEG (section 2).** H7-01 to H7-06 are exactly the exponent arithmetic the program checks.
  The claim that Liouville is too weak also needs the height lower bound, the truncation
  error, and the relation `h(s^K) >= K*h(s)`; those are D-LIOUVILLE and D-HEIGHTS. The
  parenthetical "`B >= 1` up to `o(1)`" needs the radius-height comparison and is in
  D-HEIGHTS. So the ledger supplies the arithmetic and does not prove NEG.
- **GAP (section 2).** H7-07 to H7-12 give the `l+1` surplus and the linear growth of `C`.
  The note 125 descent that uses the surplus is D-EA-DESCENT.
- **COUNT (section 4).** H7-13 to H7-19 give the whole `d = 3` count once `a`, `r`, `C_1`
  and the remainder-dimension bound are granted. The count for general `d`, the formula
  `a = deg(A)/d!`, and the Hilbert-function facts are D-HILBERT. The `d = 3` rows do not
  prove the count; they check the algebra after `a`, `b` and the condition count are given.
- **EA (sections 4 and 9).** H7-20 to H7-24 give the finite edge-case minima, the `S_0`
  arithmetic and the Step 0 order kernel. The local-ring claim, the no-arc claim, the
  Bezout step, the Liouville elimination, the tree coverage and the halting of the search
  for `b_A` are D-LOCAL-RING, D-NOARC, D-BEZOUT, D-LIOUVILLE, D-TREE and D-EXPLICIT. The
  symbolic geometric bound `s^j <= s^k` and the assembly `(1 + sum M_j)*s^k` are
  D-STEP0-SCHEMA.
- **D1 to D3 (section 6).** All three are D-D1, D-D2 and D-D3. None has an eligible scalar
  kernel that is stated in the child.
- **Step 2 edge cases.** `d = 0` and positive constant `s` are H7-20 and H7-21. `d = 1`,
  the unit case `s = 0`, and a constant `s` on a positive-dimensional node are D-EDGE.
- **Section 5.** Only the certificate kernel H7-26 is eligible. The exact number-field
  computation, the rigorous remainder and totality are D-CERT.
- **Sections 1, 3, 7 and 9.** The three senses of "effective", the E1/E2 ineffectivity, the
  Thue-Siegel-Roth analogy, the "not asked" a priori bound, and the final "computable if
  EA and D1 to D3" are D-META, D-SEQUENCE, D-ANALOGY and D-EXPLICIT. None is a scalar
  implication.

Every part of the claim is either a named eligible row or a named dropped piece. Nothing is
left unaccounted for.

## DROPPED (ineligible, with reason)

**D-EA-DESCENT.** The new hand step of section 4: run note 125 sections 3 to 6 on an
arbitrary irreducible `Q`-subvariety `A` in place of the minimal `A_0`, and the claim that
every node closes. Reason: this is the `sorry`
`descent_runs_on_every_irreducible_subvariety`. The child states it is new and by hand, that
the algebra of notes 125, 126 and 129 was not checked, and that the "no minimality" claim was
read, not verified. It is a hand argument and an unproved read-only join. Its conclusion is
the main content of EA and is not restated as a hypothesis.

**D-NOARC.** `no_algebraic_arc_of_the_series_with_all_orders_vanishing`, the no-algebraic-arc
claim of notes 124, 126, 129, 130 and 181. Reason: the notes are hand proposals, quoted and
not read in full; note 130 is read only at section 3 and 181 not at all. It is a cited
mathematical source and an unproved read-only join, and it runs over complex arcs (A15).

**D-BEZOUT.** `bezout_lowers_dimension_and_multiplies_degree`, the intersection of an
irreducible variety with a hypersurface not containing it. Reason: cited textbook Bezout,
not in chemlean, held as a `sorry`. It is a cited mathematical source.

**D-LIOUVILLE.** The Liouville inequality `|a| >= exp(-D*h(a))` and the height bound on
`P(x)`, and the use of `exp(-D*K*L)`. Reason: textbook, quoted in join 5 and not opened in
the child, so a cited mathematical source and an unproved read-only join. It also uses
`exp` and `log` of unknowns, which the prover does not have. H7-01 to H7-06 keep only the
exponent comparison once the lower bound is granted; they do not produce the bound.

**D-HEIGHTS.** Join 4: every lifted coordinate has height at most `c_h*log S + c_h'`, `D` is
at most `2^m`, and the parenthetical `B >= 1`. Reason: quoted from note 125 section 1 and
note 126 section 4 and explicitly not recomputed; a read-only join. It also uses `log` and
heights, which are outside the prover's fragment.

**D-HILBERT.** The Hilbert-function monomial count `a*l^d` with `a = deg(A)/d!`, the linear
condition count `r*(C+2)*(1 + C_1*(C+2))*l^(d-1)`, the general-`d` threshold `l_0 = b_A/a_A`,
and the Bezout degree product. Reason: cited Hilbert function and Siegel-type linear
algebra, read from note 125 and not opened; a cited mathematical source. Only the `d = 3`
algebra with `a`, `b`, `r`, `C`, `C_1` granted is H7-13 to H7-19.

**D-LOCAL-RING.** The claim that `F` is a unit in the completed local ring, the search for
`b` by trying `b = 0, 1, 2, ...`, saturation at the primes, and the Noether-normalization
and complex-arc proof that `b` exists. Reason: external commutative algebra and complex
analysis, cited from note 125 sections 3 to 5 and not checked. It is external analysis and a
read-only join.

**D-STEP0-SCHEMA.** The symbolic geometric comparison `s^j <= s^k` for `k <= j`, the
substitution `s_j = s^j`, and the final bound `(1 + sum M_j)*s^k`. Reason: chemlean has only
integer literal powers and no symbolic integer exponent or `exp`/`log` of an unknown, so the
symbolic order bound is outside the fragment. H7-24 keeps the finite triangle sum; the
exponent bookkeeping is dropped, not because it is false but because it cannot be stated in
the prover.

**D-JBOUND.** The existence of explicit constants `M_j` bounding `J_j` on the compact
domain, from the finite recurrence of note 122, and the truncation identity
`F_<k = F_<K - sum s^j*J_j`. Reason: note 122 is not read here, and the bound is a read-only
join. H7-24 takes `|J_j| <= M_j` and the telescoping identity as hypotheses.

**D-EDGE.** The `d = 1` case `1 = O(s)`, the unit case where `s = 0` never meets `A` and
`s^(-1)` is a bounded polynomial, and the reduction of a positive-dimensional node with
constant `s` to the finite case. Reason: these are ring-theoretic and geometric arguments
about the completed local ring and the coordinate ring, not scalar implications. They use
D-LOCAL-RING.

**D-TREE.** The tree itself: every bad point at order `K_0` lies in some leaf, the depth is at
most `n_W + 1`, the width is finite, and no leaf contains a bad point. Reason: a geometric
induction using Bezout and D-EA-DESCENT, both unproved. H7-20, H7-21 and H7-23 keep only the
finite min/max bookkeeping.

**D-D1.** The explicit truncation constants `E_k`, with `E_k <= c^k*(k!)^a`, from the
derivative bound of note 122. Reason: the child states this is needed and not supplied. It
uses the derivative bound and the decay estimate, i.e. differentiation and possibly the
fundamental theorem (A06). It is an open computation and is dropped.

**D-D2.** The explicit exponential cutoff `a`, the explicit `M`, and the smallness of the
`C^4` error in the invariant-circle theorem, from notes 184 and 185. Reason: notes 181, 183
and 184 were not read here and note 185 only searched. Effective KAM with explicit constants
is external analysis and a cited source; the circle averaging is wave-integral composition.
Dropped.

**D-D3.** The rates in the limit statements of note 186 sections 5 and 8 and note 187 section
5. Reason: the child states the notes give no rates and that the drift estimates would need
work. These are dynamical limit statements, external analysis, and the two sign arguments
use the phase/circle composition. Dropped.

**D-SEQUENCE.** The choice of the minimal set `A_0` from a failure sequence (E1) and the
unbounded "finitely many exceptions" (E2). Reason: an observation about the sequence method,
not a scalar claim; it depends on D-EA-DESCENT. The tree is the child's replacement, and it
too is dropped.

**D-CERT.** Section 5 in full: computing `F_<k(x)` exactly in the number field, a rigorous
remainder bound, the claim that the search halts on every `x` outside a finite set, and
totality above `S_0`. Reason: the number-field computation, the remainder bound (which is
D-D1) and the halting statement are computational and dynamical, not scalar algebra. H7-26
keeps only the order kernel of the one-sided test.

**D-K-ORDER.** `k = O_A(B^d)`, `K_A = b_A + k + 3`, the constants `a_A`, `r_A`, `b_A`, `C_1`
depending on the node, and "degree in `B` at most `n_W`". Reason: an asymptotic with
node-dependent constants, resting on D-HILBERT and D-TREE; not a finite identity. H7-14 and
H7-19 keep only the quadratic shape once `b >= r*C_1*C^2` and `C = c_0*B + c_1` are granted.

**D-EXPLICIT.** A closed formula `N(B, masses)`, an a priori bound on the search for `b_A`,
and the final "the thresholds are computable if EA, D1, D2 and D3 hold". Reason: the child
explicitly does not claim these; they are not obligations of the claim. The last is a
conditional assembly whose premises are all dropped.

**D-META.** Section 1's three senses of "effective" (explicit, computable, certifiable per
input) and section 2's claim that no explicit exponent comes from Liouville "for any `B`".
Reason: a definition and a statement about a method, not an implication in the prover. The
arithmetic inside it is H7-01 to H7-06.

**D-ANALOGY.** Section 7's Thue-Siegel-Roth analogy and the claim that the contradiction
structure is not inherent. Reason: explicitly labelled "an analogy, not a proof" and "not
shown" for the dynamics. No argument to check.

**D-NUM.** Any float run or numerical evidence. Reason: the child uses none as proof and says
the program checks exponent arithmetic only. This ledger uses none either. The six-theorem
count is a program report, not evidence for the claim.

**D-A06, D-A15, D-WAVE.** The truncation constants (D-D1) need a derivative/FTC step, which
is A06. The no-arc claim (D-NOARC), the completed-local-ring step (D-LOCAL-RING) and the
circle theorem (D-D2) use complex arcs and symbolic trigonometry, which is A15. The
exponential cutoff and circle averaging in D-D2 and the limit rates in D-D3 are
wave-integral composition. All are excluded from the eligible rows above.

## What this does and does not do

This file isolates 26 eligible elementary obligations: H7-01 to H7-05, H7-07, H7-08,
H7-11, H7-12, H7-14, H7-16, H7-17 and H7-18 are the exact claims the child's six theorems
check; the other 13 are order, substitution, square or finite-minimum steps that compose the
same rules and were not separately run. No row assumes its own conclusion or a `sorry`. The
descent, the no-arc claim, Bezout, Liouville, the heights, the Hilbert count for general `d`,
the local ring, the tree, the symbolic exponent schema, the edge cases, D1 to D3, the
per-input computation and the asymptotic order remain in DROPPED, unweakened and unproved.
No existing file was edited and no chemlean program was written for this extraction. This is
not a strict closure. Neither "effective" nor "impossible" is shown.
