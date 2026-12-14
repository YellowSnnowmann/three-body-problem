# m1-extract-h77-degenerate-apsidal-cases: mechanical micro-ledger

Read-only extraction. This file writes no proof program and edits no existing file. It splits the
exact remaining claim of child `h77-degenerate-apsidal-cases` under parent **H7** (node H77) into
elementary obligations with one proof step each, and names every piece that is not eligible and
why. It claims no strict closure.

## Sources read

- [`h77-degenerate-apsidal-cases.md`](h77-degenerate-apsidal-cases.md), the whole child.
- [`h77-degenerate-apsidal-cases.chem.py`](h77-degenerate-apsidal-cases.chem.py), the whole
  program (8 theorems).
- [`h774-apsidal-angle-contradiction.md`](h774-apsidal-angle-contradiction.md), the directly
  linked dependency ledger. It confirms that the child's `|nl| >= c0` hypothesis is the H774
  route, that H774's own blockers J1 (note 100 alignment) and J5 (recurrence to the window) are
  open, and that H774 does not exclude `|nl| -> 0` (its section 7).
- The `H-README.md` entry for H77, for the child's placement and status.

The child's quotations of notes 185, 186, 187, 130, 95 and 125 to 129 were not reopened beyond its
text. No outside paper was read. The child uses no numerical run; every program number is exact.

## The exact remaining claim of the child

The child's verdict is **reduced**, not proved. Its remaining claim is a case split of the apsidal
family of 187 section 1 with `Y.V = 0`:

- **(a)** `nl -> 0` (equivalently `th` near `0` or `pi/2`), including the exact sets
  `kt.Y = 0` or `kt.V = 0`, and the symmetric set `Sigma` where `nl = 0` exactly.
- **(b)** `|nl| >= mu`, `N2 -> 0`, `n^2 - l^2 -> 0` (exact set `n^2 = l^2`, `N2 = 0`).
- **(c)** `T -> 0`: the sign test covers `0 < T <= K` when `S T` is large, leaving the low-spin
  plunge `U_c = {Y.V = 0, S T <= C0 (ln S)^(2/3)}`.

Nothing here proves an orbit claim. The three propositions A, B, C are reductions conditional on
open inputs: A' (near-coincident quadratics), the order-seven row at `U_b`, and the barrier H4/H6
for `U_c`. The eligible rows below are only the finite polynomial, order and substitution content
that each case needs and that chemlean can check. Every open or cited input is dropped by name.

## Coverage of the claim

Every clause of the child is either an eligible row or a named dropped piece. None is omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | s.0 trig parametrisation `nl = rho^2 sin 2th/2`, `n^2-l^2 = rho^2 cos 2th`, `nl(n^2-l^2) = rho^4 sin 4th/4` | dropped D-TRIG (trigonometric parametrisation) |
| C02 | s.0 `(n^2-l^2)^2 + (2nl)^2 = rho^4` | H77R-04 |
| C03 | s.0 cases (a) and (b) are disjoint regions of `th` | dropped D-TRIG (geometric angle split) |
| C04 | s.1 `n^2`, `l^2`, `n^2 l^2`, `(n^2-l^2)`, `T` rational | dropped D-HEIGHT (height/arithmetic argument) |
| C05 | s.1 height at most `S^c`; a nonzero value at least `S^(-c)` | dropped D-HEIGHT (Liouville-type height bound) |
| C06 | s.1 exact rational test `nl != 0` via `kt.Y != 0` and `kt.V != 0` | dropped D-HEIGHT (rational-height bookkeeping) |
| C07 | s.1 the reciprocal `S^c` is a pole; the descent needs a fixed `mu` | dropped D-DESCENT (notes 125, 126, 129) |
| C08 | s.2 `P+ = (n^2-l^2)N1 + 2nl N2`, `P- = (n^2-l^2)N1 - 2nl N2` | join D-JOIN1; the algebra it feeds is H77R-01, H77R-02, H77R-11 |
| C09 | s.2 real polynomial identities hold at complex Zariski points | dropped D-COMPLEX (algebraic-geometry passage) |
| C10 | s.2 fifth-order pole survives iff `(P+,P-) != (0,0)` | dropped D-POLE (187 pole machinery) |
| C11 | s.2 `P+ = P- = 0` iff `(n^2-l^2)N1 = 0` and `nl N2 = 0` | H77R-02 with `a = N1`, `b = N2` |
| C12 | s.2 `max(\|P+\|,\|P-\|) = \|(n^2-l^2)N1\| + 2\|nl N2\|` | H77R-11 |
| C13 | s.2 `N1^2+N2^2 = 1-n^2 >= l^2`, so `N1`, `N2` not both zero | H77R-12 |
| C14 | s.2 Prop B: replace `\|n^2-l^2\| >= mu` by (B), pass to a subsequence, adjoin a reciprocal | dropped D-POLE and D-DESCENT (pole comparison and asymptotic reduction) |
| C15 | s.2 `U_b` exact set `n^2=l^2`, `N2=0`; order six dies; order seven needed | dropped D-ORDERC (order-seven row not computed) |
| C16 | s.3 `A F - C G = nl u` | H77R-05 |
| C17 | s.3 `nl = 0` gives `A F = C G`, so the two quadratics have the same zero set | H77R-06 (with `A != 0` when dividing by `A`) |
| C18 | s.3 zeros of `G` and `F` apart by order `\|nl\|`; independence of `A_a`, `B_1`; rank drop | dropped D-SERIES (series and rank analysis) |
| C19 | s.3 lower-bound sketch: minors vanish to order `m`; `M c = O(x^k)`; second-order resonance candidate | dropped D-APRIME (unproved hand sketch) |
| C20 | s.3 exact `nl = 0` reflection symmetry; `Sigma` time-reversal symmetry | dropped D-SYMMETRY (geometric reflection argument) |
| C21 | s.3 at `nl = 0`, `P+ = P- = (n^2-l^2)N1`, vanishing iff `N1 = 0` | H77R-07 |
| C22 | s.3 Prop A and A' (near-coincident quadratics) | dropped D-APRIME, D-SOURCE (explicit scalars of note 130 sec 2) |
| C23 | s.4 apsidal `w = 0` gives `T = \|z\|^2` | H77R-08 |
| C24 | s.4 near-parabolic hard region `z^2 = 2K`, so `T = 2K` | dropped D-DYNAMICS (note 186 hard region) |
| C25 | s.4 `K D(t_launch) = rho T(K-T/2) + O(p^4 T^3)` | dropped D-JOIN4 (asymptotic expansion of note 185) |
| C26 | s.4 `K D >= rho K T/2` for `0 < T <= K` | H77R-09 |
| C27 | s.4 the binding vanishes only at `T = 0` or `T = 2K` | H77R-10 |
| C28 | s.4 Prop C: `t_launch >= c T`; error smaller than `T`; `cT/5 >= exp(-a/p^3)` | dropped D-ASYMPTOTIC (asymptotics, transcendental comparison) |
| C29 | s.4 185 barrier gives `R <= C/(p^2 d) = O(S)` | dropped D-BARRIER (H4/H6 cited) |
| C30 | s.4 middle ranges `T in [K,2K-eps]`, `T >= 2K+eps`, and series case `\|T-2K\| <= eps` | dropped D-SERIES and D-DYNAMICS |
| C31 | s.4 open low-spin plunge `U_c` | dropped D-PLUNGE (no perturbative regime) |
| C32 | s.5 coverage table and exact rational tests for a given launch | dropped D-CONSOLIDATION and D-HEIGHT |
| C33 | s.5 thresholds `S0(mu)` are ineffective | dropped D-EFFECTIVE (effectivity) |
| C34 | s.6 no counterexample; `Sigma` limits the method; phase convention; H4 open; order-six not re-derived | dropped D-NOCLAIM, D-SOURCE |
| C35 | joins 1 to 6 of the child's header | dropped D-JOIN1 to D-JOIN6 |
| C36 | any route through A06, A15 or wave-integral composition | no eligible row uses them (D-ROUTE) |
| C37 | numerical evidence | none used (D-FLOAT) |

## Eligible obligations

Each row is one self-contained implication over the reals. The hypotheses are the exact scalar
antecedents of that implication; definitions (`L+`, `L-`, `G`, `F`, `s`) are part of the statement,
not hidden assumptions of the conclusion. No row assumes a bound, a height, a smoothness, a pole
count, or its own conclusion. Rows H77R-01 to H77R-10 are already machine-checked in the child's
program; H77R-11 and H77R-12 are new elementary real-order steps, marked in the route column.

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
|---|---|---|---|---|---|
| H77R-01 | `n, l, a, b` real; `L+ = (n^2-l^2)a - 2nl b`, `L- = (n^2-l^2)a + 2nl b` | `L+ + L- = 2(n^2-l^2)a` and `L- - L+ = 4nl b` | expand the two definitions and collect like terms | C08: the two real parts of the order-six pole pair split into two real products | `order_six_pole_pair_splits_into_two_real_products` |
| H77R-02 | `n, l, a, b` real; `L+ = (n^2-l^2)a - 2nl b`, `L- = (n^2-l^2)a + 2nl b`; `L+ = 0`, `L- = 0` | `(n^2-l^2)a = 0` and `nl b = 0` | add the two equations to get `2(n^2-l^2)a = 0`; subtract them to get `4nl b = 0`; divide by 2 and 4 | C11: both order-six poles vanish only on a codimension-two set | `both_order_six_poles_vanish_only_on_a_codimension_two_set` |
| H77R-03 | `n, l` real | `4(n^2-l^2)(2nl) = 8nl(n^2-l^2)` | commutativity and associativity of multiplication in the polynomial ring | C08: the determinant is the product of the two degenerations | `determinant_is_the_product_of_the_two_degenerations` |
| H77R-04 | `n, l` real | `(n^2-l^2)^2 + (2nl)^2 = (n^2+l^2)^2` | expand both squares and cancel the two cross terms | C02: `nl` and `n^2-l^2` cannot both vanish unless `n^2+l^2 = 0` | `the_two_degenerations_cannot_hold_together` |
| H77R-05 | `A, C, J, D, u, nl` real; `s = 1-u^2`; `G = A s + 2J u`; `F = C s - 2D u`; `A D + J C = -nl/2` | `A F - C G = nl u` | expand `A F - C G = -2u(A D + J C)` and substitute `A D + J C = -nl/2` | C16: the branch quadratics differ by a multiple of `u` times `nl` | `quadratics_differ_by_a_multiple_of_u_times_nl` |
| H77R-06 | `A, C, J, D, u` real; `s = 1-u^2`; `G = A s + 2J u`; `F = C s - 2D u`; `A D + J C = 0` | `A F - C G = 0` | the same expansion; the cross term `-2u(A D + J C)` vanishes | C17: at `nl = 0` the two quadratics coincide up to the scale `A` | `quadratics_coincide_up_to_scale_when_nl_vanishes` |
| H77R-07 | `n, l, N1, N2` real; `P+ = (n^2-l^2)N1 + 2nl N2`, `P- = (n^2-l^2)N1 - 2nl N2`; `nl = 0` | `P+ = P-` and `P+ = (n^2-l^2)N1` | substitute `nl = 0` in both definitions | C21: at exact `nl = 0` both branches reduce to the same number | new elementary substitution; the `nl = 0` case of H77R-01 |
| H77R-08 | `z1, z2, z3, w` real; `T = z1^2 + z2^2 + z3^2 - w^2`; `w = 0` | `T = z1^2 + z2^2 + z3^2` | substitute `w = 0` and add the three squares | C23: an apsidal launch has `T = \|z\|^2` | new elementary substitution (child's section 4, "hand, exact") |
| H77R-09 | `K > 0`, `T > 0`, `T <= K`, `rho > 0`; `K D = rho T (K - T/2)` | `K D >= rho K T/2` | `T <= K` gives `K - T/2 >= K/2`; multiply by `rho T > 0`; substitute `K D` | C26: positive apsidal binding for `0 < T <= K` | `apsidal_binding_is_positive_when_transverse_speed_is_small` |
| H77R-10 | `K > 0`, `T > 0`, `rho > 0`; `rho T (K - T/2) = 0` | `T = 2K` | `rho T > 0` forces `K - T/2 = 0`; multiply by 2 | C27: the binding vanishes only at zero or parabolic speed | `apsidal_binding_vanishes_only_at_zero_or_parabolic_speed` |
| H77R-11 | `x, y` real | `max(\|x+y\|, \|x-y\|) = \|x\| + \|y\|` | if `xy >= 0` then `\|x+y\| = \|x\|+\|y\|` and `\|x-y\| <= \|x\|+\|y\|`; if `xy < 0` then `\|x-y\| = \|x\|+\|y\|` and `\|x+y\| <= \|x\|+\|y\|` | C12: `max(\|P+\|,\|P-\|) = \|(n^2-l^2)N1\| + 2\|nl N2\|` with `x = (n^2-l^2)N1`, `y = 2nl N2` | new elementary real-order step; not in the program |
| H77R-12 | `n, l, N1, N2` real; `n^2 + l^2 <= 1`; `N1^2 + N2^2 = 1 - n^2`; `l != 0` | `N1^2 + N2^2 > 0` | `l != 0` gives `l^2 > 0`; then `1 - n^2 >= l^2 > 0`, so `N1^2 + N2^2 > 0` | C13: `N1` and `N2` cannot both vanish | new elementary order step; the norm identity is the explicit antecedent from the outer frame |

## What the rows give and do not give

- They give the finite skeleton of all three cases: the order-six pole split and its
  codimension-two vanishing (H77R-01, H77R-02), the determinant and sum-of-squares identities
  (H77R-03, H77R-04), the near-coincident quadratic difference (H77R-05, H77R-06), the exact
  `nl = 0` collapse (H77R-07), the apsidal `T` identity (H77R-08), the binding sign (H77R-09,
  H77R-10), and the two real-order facts used to pass from the pole products to the nonzero
  vectors (H77R-11, H77R-12).
- They do **not** prove the child. Every dynamical, asymptotic, pole-count, symmetry and
  Diophantine input is dropped below. No eligible row shows that a pole survives, that a branch
  pair is independent, that a launch returns, or that any of `U_a`, `Sigma`, `U_b`, `U_c` is
  excluded or covered.
- **No strict closure.** `strict_closed` is not asserted. The child's own `reduced` verdict
  stands.

## DROPPED (ineligible, with reason)

- **D-TRIG the trigonometric parametrisation and angle split (C01, C03).** The identities
  `nl = rho^2 sin(2th)/2`, `n^2-l^2 = rho^2 cos(2th)`, `nl(n^2-l^2) = rho^4 sin(4th)/4`, and the
  claim that cases (a) and (b) are disjoint regions of `th`. Reason: a trigonometric
  parametrisation of the launch direction, not a finite polynomial implication in the launch
  coordinates. The algebraic consequence that is needed is H77R-04. Ineligible.
- **D-HEIGHT the rational-height argument of Lemma 1 (C04, C05, C06, C32).** That `n^2`, `l^2`,
  `n^2 l^2`, `n^2-l^2` and `T` are rational of height at most `S^c`, and that a nonzero such value
  is at least `S^(-c)`, together with the exact rational tests `kt.Y != 0`, `kt.V != 0` for
  `nl != 0`. Reason: a height/Liouville arithmetic argument over the rational launch data, tied
  to the descent. No self-contained scalar implication of the child's variables supplies it.
  Ineligible.
- **D-DESCENT the descent reading (C07, C14).** That the adjoined reciprocal is a pole on the arc,
  that the constant point is the degenerate point, and the subsequence/adjoin-reciprocal step of
  Proposition B. Reason: the hand descent of notes 125, 126 and 129; an unproved read-only join
  and external analysis. Ineligible.
- **D-JOIN1 the order-six pole coefficients (C08).** That the highest-pole coefficients at `u = +i`
  and `u = -i` are `4[(n+il)^2 A + (n-il)^2 C]` and `4[(n-il)^2 A + (n+il)^2 C]`. Reason: child
  join 1, taken from note 187 section 4 and not re-derived. The rows H77R-01, H77R-02 and H77R-11
  take `P+`, `P-` as explicit antecedents; they do not produce them. Ineligible as a join.
- **D-COMPLEX the Zariski-closure passage (C09).** That the real polynomial identities continue to
  hold at every complex point of the Zariski closure, where `C` is no longer the conjugate of `A`.
  Reason: algebraic-geometry argument, not a scalar implication. Ineligible.
- **D-POLE the fifth-order pole criterion (C10, C14).** That the fifth-order pole at `u = +i` or
  `u = -i` survives iff `(P+,P-) != (0,0)`, and the passage to a subsequence with
  `|P+| >= mu/2` or `|P-| >= mu/2`. Reason: the pole machinery of note 187 section 4 plus an
  asymptotic reduction; external analysis and a read join. H77R-02 checks only the algebraic
  vanishing. Ineligible.
- **D-ORDERC the order-seven row at `U_b` (C15).** That on the exact set `n^2 = l^2`, `N2 = 0` the
  order-six coefficient dies and the next order is needed, and the order-seven row itself.
  Reason: the child did not compute it; it is open new mathematics. Ineligible.
- **D-SERIES the series and rank analysis (C18, C30).** That the zeros of `G` and `F` are apart by
  order `|nl|`, that the functions `A_a` and `B_1` are independent over the field of series, that
  the derivative matrix has a rank drop growing with the number of merging pairs, and the series
  treatment of `|T-2K| <= eps`. Reason: external series analysis with an arc parameter. The
  finite identity is H77R-05; the analysis is ineligible.
- **D-APRIME the near-coincident quadratic statement A' (C19, C22).** That the Taylor-derivative
  matrix has a nonzero minor of order `|nl|^m` with explicit `m`, that the scalars satisfy
  `c- = -c+(1+O(nl))`, and the second-order resonance candidate. Reason: the child states it is
  not proved; it is an open hand sketch, not a self-contained implication. Ineligible.
- **D-SYMMETRY the reflection and `Sigma` argument (C20).** That the reflection in the plane
  `(N,k)` composed with time reversal fixes the outer data and fixes the inner data on `Sigma`,
  forcing the odd parts to cancel. Reason: a geometric symmetry argument resting on the unread
  phase convention and the descent. Ineligible.
- **D-SOURCE the cited scalars of note 130 section 2 (C22).** The explicit scalars attached to the
  two signs, needed for the last clause of A'. Reason: a cited mathematical source that was not
  read here, and the child says it needs them explicitly. Ineligible.
- **D-DYNAMICS the hard-region and middle-range dynamics (C24, C30).** That the near-parabolic
  region is `z^2 = 2K`, hence `T = 2K`, and that `T` in `[K,2K-eps]` or `T >= 2K+eps` has a sign
  and size independent of `S` so note 186 section 5 applies. Reason: dynamical facts of note 186,
  not scalar algebra. Ineligible.
- **D-JOIN4 the binary-energy expansion (C25).** `K D(t_launch) = rho T(K-T/2) + O(p^4 T^3)`,
  from note 185 (2), note 95 and the definition of `p`. Reason: child join 4; an asymptotic
  expansion, an unproved read-only join. H77R-09 and H77R-10 take the exact leading relation as
  an explicit hypothesis; they do not produce it. Ineligible.
- **D-ASYMPTOTIC the size and transcendental comparisons of Proposition C (C28).** That
  `t_launch >= cT` with `c` fixed, that `O(p^4 T^3)` is smaller than `T`, and that
  `cT/5 >= exp(-a/p^3)` because `p^(-3)` grows faster than `ln(1/T)`. Reason: asymptotic and
  transcendental estimates, external analysis. Ineligible.
- **D-BARRIER the barrier outputs (C29).** That 185's barrier applies with `d = t_launch/5` and
  gives `R <= C/(p^2 d) = O(S)` under NOHIT, and the sign test that rests on H4 of note 184.
  Reason: cited barriers H4 and H6, still open. Ineligible.
- **D-PLUNGE the low-spin plunge `U_c` (C31).** That `|Y x V|^2 = ST` is at most
  `(ln S)^(2/3)`, that the pericentre is `O((ln S)^(2/3))`, and that D must treat it by another
  route. Reason: a near-radial free-fall dynamical regime with no perturbative expansion; no
  eligible row reaches it. Ineligible.
- **D-CONSOLIDATION the section 5 coverage table (C32).** The table of which launches notes 186 and
  187 cover and which remain. Reason: a status summary, not a proof step. Ineligible.
- **D-EFFECTIVE the effectivity of the thresholds (C33).** That `S0(mu)` is ineffective and a
  finite search cannot decide a threshold. Reason: an effectivity statement about the hand
  argument, not a scalar implication. Ineligible.
- **D-JOIN2 the quadratic definitions and `A D + J C = -nl/2` (child join 2).** That
  `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du` and `A D + J C = -nl/2`. Reason: a read join from note
  187 section 2. H77R-05 and H77R-06 take `A D + J C = -nl/2` (or `= 0`) as an explicit scalar
  hypothesis. Ineligible as a join.
- **D-JOIN3 the phase normalisation (child join 3).** That `g_sigma = (1,-sigma i,0)/2`, hence
  `A = (N1-iN2)/2`, `C = (N1+iN2)/2`, and which launch phase fixes the binary axes. Reason: a read
  join from note 130 section 2; the child did not check the phase convention. Ineligible.
- **D-JOIN5 the departure and launch bounds (child join 5).** That `t_launch > 5h_*` bounds `R` and
  `t_launch < -h_*` gives departure. Reason: rests on the open barrier H4; an unproved read-only
  join. Ineligible.
- **D-JOIN6 the descent reading (child join 6).** That adjoined quantities must be bounded, not
  merely of polynomial growth, at the constant point of an arc. Reason: child's reading of
  "subpower growth" in note 186 section 4; an unproved read-only join. Ineligible.
- **D-NOCLAIM the section 6 disclaimers (C34).** That there is no counterexample family, that
  `Sigma` is a limitation of the method, and that the order-six coefficient was not re-derived.
  Reason: these are scope statements, not claims to prove. No obligation.
- **D-ROUTE any route through A06, A15 or wave-integral composition (C36).** No eligible row uses a
  definite integral, a symbolic angle, a trigonometric parametrisation, or a phase/wave
  composition. Such a route is excluded. Ineligible.
- **D-FLOAT numerical evidence (C37).** The child uses no float run and no sampled orbit; every
  program number is an exact integer or fraction. Numerical evidence would be ineligible in any
  case.

## What this ledger does not do

No row closes a node, and no row is a strict closure. The child's `reduced` verdict stands: its
cases (a), (b), (c) remain open through D-APRIME, D-ORDERC and D-PLUNGE respectively, and its
reductions rest on D-JOIN1 to D-JOIN6, D-DESCENT, D-ASYMPTOTIC and D-BARRIER. The eligible rows are
only the finite polynomial, order and substitution subset, recorded so a reviewer can see exactly
what is left.
