# h4-k5: assembling the universal certificate into the apsidal-launch outcome

Leaf `h4-k5-tie-universal-outcome-assembly` (core k5-tie; parent H7/H77, notes 186 and 187).
Kind: **reduction**. Program:
[h4-k5-tie-universal-outcome-assembly.chem.py](h4-k5-tie-universal-outcome-assembly.chem.py).

**Status: reduced.** This leaf takes the one universal residue-ideal certificate of the sibling
leaf `h4-k5-tie-determinantal-prime-certificate`, specialises it to every case note 187 names, and
carries the resulting "no formal arc" conclusion through note 186 section 8 and note 187 section 5
to the two-series power margin, the exact spin inequalities, the positive and negative binding
signs, the all-time radius-or-departure alternatives, and the finite search conclusion. It does
**not** close the parent: the tie sign is an input (J2/J3), the per-prime quantifier order
(Q-fixed) is open, the degenerate launches `U_a`, `U_b` order ten and `U_c` stay open, and every
dynamical join is read from notes 185 to 187. Under the repo's strict rule this is **not closure**.
The program is `uv run chemlean`-clean except for three named sorries (J7, J8/H6, Q-fixed).

## Joins made by reading, and sources

Nothing here is checked by a program.

* **J1. The universal certificate.** The residue ideal and the 5 x 5 matrix `N`, its nonzero minor
  `a^3 R(z)^2 R(w)^2/(4 G'(z)^5 F'(w)^5)`, the bad set `B(A)`, and the `G = F` blow-up on Sigma
  are the sibling leaf `h4-k5-tie-determinantal-prime-certificate` (hand + program). **Read.** That
  leaf itself carries sorries J1 (Laurent read-off) and J4 (Q-fixed).
* **J2. The tie sign on Sigma.** `J_{-p} = J_p` at a symmetric launch, by the time-reversal
  reality-parity principle of `r3-k5-tie-reality-parity-principle` (read). Rows one, two and radial
  double. The single-convention count `kappa_-/kappa_+ = (-1)^n q` of
  `r3-k5-tie-single-convention-derivation` gives the same sign, conditional on the read count J3
  (`n = k`). Both are **read**; neither is re-derived here.
* **J3. The radial scalar at one prime.** `c_+ - c_- = -i c (M_p/p) e_1(t^p)`, present at
  difference exactly 5 or absent below `5 + p/l`. `r3-k5-tie-radial-scalar-frobenius-join` and
  `r3-k5-tie-wieferich-per-prime-audit` (read).
* **J4. The per-prime dichotomy.** `r3-k5-tie-wieferich-per-prime-audit` sections 3 and 4 (read).
  One selected prime outside `B(A)` suffices; no infinitude of non-Wieferich primes is used.
* **J5. `U_b` is outside note 187.** `r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten` (read);
  `h77-degenerate-apsidal-cases` section 2 (read).
* **J6. The `U_c` return-map classification.** `h77-degenerate-apsidal-cases` section 4 and the
  `r3-k9-uc-*` leaves (read in part, through `H-ROUND3.md`). The fate (CLEAR / HIT) is the open
  decision problem KM.
* **J7. The two-series transport and height descent.** Note 186 sections 3, 4, 8 and note 187
  section 2 (read). Named sorry in the program.
* **J8. The H6 shrinking barrier.** Note 185 sections 6 and 7 (read). Named sorry in the program;
  every use is listed separately in section 8.
* **J9. The angle contradiction.** `h774-apsidal-angle-contradiction` (read); its own sorry is the
  note 100 alignment (J1 there), read not re-derived.

| Source | Status |
| --- | --- |
| Note 187 sections 1 to 5 | read |
| Note 186 sections 1, 2, 3, 4, 5, 6, 8 | read |
| Note 185 sections 1, 2, 3, 6, 7 | read |
| Note 129 (3), (4); notes 130, 181 section 2 | read in part, through the k5 leaves |
| Leaves `h4-k5-tie-determinantal-prime-certificate`, the `r3-k5-tie-*` set, `h77`, `h774` | read |
| Note 127 sums, note 125/126 descent, note 100 proof body | quoted through the leaves |
| Silverman (1988), Wieferich infinitude, Murray-Dermott, Arnold-Kozlov-Neishtadt | not read; nothing rests on them |

## 1. What this leaf assembles

The parent obligation, stated exactly. Fix masses with the first two unequal and sum one, floor
one, and the launch family of note 187 section 1 at an exact outer apsis `Y.V = 0`, with

    |nl| >= m_y > 0,    |n^2 - l^2| >= m_x > 0,    T >= mu,    |E + 1/2| <= eta p^2,    S large.

The conclusion to assemble is the **outcome dichotomy** of note 187 section 5: for sufficiently
small `eta` and sufficiently large launch radius `S`, under NOHIT,

* the negative binding sign gives permanent departure with positive outer speed, and the whole
  future uses less than 16 radians of the physical angle integral;
* the positive binding sign gives an all-time diameter bound by a fixed power of `S`, using the
  H6 barrier of note 185;
* with the extra launch bound `|B_physical| <= eta p^2`, at least one of the two searches in part 3
  of the general theorem terminates (a strict breach, or a positive-speed departure).

The thresholds are ineffective. The exact rational masses, floor and hit distance are those of
`general_theorem.chem.py`.

The assembly rests on three things: the universal certificate (J1) that rules out a formal arc;
the tie sign (J2/J3) that makes the certificate apply in one convention; and the dynamical joins
(J6 to J9) that turn "no formal arc" into the orbit alternatives. The program checks the scalar
and polynomial part, sections 2 to 6 below; the rest is read.

## 2. The universal certificate, as an interface

From J1, fix the arc data `A, C, J, D, a` and the two quadratics

    R = 1+u^2,    G = A(1-u^2)+2Ju,    F = C(1-u^2)-2Du,    k = AD+JC.

The five active functions are `f3 = R^2/G^3`, `f1p = (a/R)(R/G)'`, `f4 = R^2/F^3`,
`f1m = -(a/R)(R/F)'`, `f0 = -2 a u/R^3`. The certificate `N` is the matrix of leading
Laurent-coefficient functionals at the divisor points `z` (a zero of `G`), `w` (a zero of `F`) and
`u = i`. Its determinant is

    det N = a^3 R(z)^2 R(w)^2 / (4 G'(z)^5 F'(w)^5),

nonzero under (H1) `a != 0`, (H2) `A, C != 0`, (H3) `A^2+J^2, C^2+D^2 != 0`, (H4) `k != 0`. The
program re-checks the polynomial identities behind this (simple zeros, no zero at `u = +-i`,
disjoint origins, the local form `G(z+w) = w(G'(z) - A w)`, the cubic pole `a/4` of `f0` at `u = i`).

Two things this leaf needs from the certificate, both from J1:

* **The bad set `B(A)` is finite and fixed by the arc.** `p not in B(A)` is a property of one
  algebraic arc, not of `j`. The program does not build `B(A)`; the sibling leaf writes it down.
* **`det N` is a unit at the constant point.** So a finite derivative list has full column rank,
  and its reduction mod a prime outside `B(A)` is nonzero. This is the rank transfer (J5 of the
  sibling leaf); read, not re-derived.

The tie sign and the scalar formulas are **inputs** to the certificate, not outputs. The row table
of note 187, the sign `1 + q(-1)^(e+m)`, and the scalars are stated first, then fed in.

## 3. Case specialisation

The certificate is one matrix; the cases of note 187 and `h77` are regimes of its data. The program
checks the algebra of each regime; the status is what each regime still needs.

| Case | Data | What the certificate gives | Status |
| --- | --- | --- | --- |
| Nondegenerate | `k != 0`, simple disjoint zeros | det `N != 0`; no formal arc | J1 proved-conditional; needs J2 tie sign |
| Sigma (`G = F`) | `C = A`, `D = -J`, so `k = 0` | one valuation blow-up resolves the merged zero; three-function form | J1 section 7; needs J2 |
| `N1 = 0` | `A = -i N2/2`, `C = -A` | order-six fixed term survives: pole numerator `8 n l N2 != 0` | proved (J1 section 3, `r3-k5-tie-n1-zero-order-six-audit`) |
| Wieferich | `N1 != 0`, `p` a Wieferich prime of the mass ratio | radial scalar `kappa_p e_1(t^p)` present at diff 5 or absent below `5+p/l` | proved-conditional (J3, J4) |
| `U_a` (`nl -> 0`) | two near-coincident quadratics | jet-tree framework; the missing input is (A') | reduced; not completed |
| `U_b` (`n^2 = l^2, N2 = 0`) | `x = 0` | outside note 187; the order-ten row `Q10 = -4 n^4 N1` is not shown to obstruct | part (a) proved, part (b) open (J5) |
| `U_c` (low-spin plunge) | `S T <= C0 (ln S)^(2/3)` | plunge `r_p = S T/(2K - T)`; no perturbative regime | open, decision problem KM (J6) |

The program's `on_U_b_the_order_six_pair_vanishes` shows `P+ = P- = 0` on `U_b`, and
`order_six_bound_holds_on_a_fixed_strip` shows `max(|P+|,|P-|) >= m^2/2` on `|x|, |y| >= m`. The
`U_b` order-ten identity and the `U_c` plunge identity are recorded, not resolved.

## 4. The tie sign in one convention

This is the sigma-symmetric tie of the core task. On Sigma the two signed terms of every row add or
cancel according to a single factor. In real time the ratio of the `s = -1` term to the `s = +1`
term is `(-1)^n` times a unit phase `q`, with the division sign written once. On Sigma `q = 1`
(real scalars) and the read count J3 gives `n = k`, so `N = n - k` is even and the pair sum is

    (1 + q (-1)^N) times the plus term,    q = 1,    N even,

which is 2: every row doubles (`the_tie_sum_factor_is_one_plus_q_times_the_net_parity`,
`doubling_is_the_even_net_count_case`).

The reality-parity leaf derives the same sign without the count: the clock `J` is time-reversal
even, so `J_{-p} = J_p o T`; at a symmetric launch `T x_0 = g x_0` with `g` in O(3), so
`J_{-p}(x_0) = J_p(x_0)`, and reality makes the pair `2 J_p(x_0)`. A cancelling row would have to be
`T`-odd, and the clock is not. Both readings agree: the verdict on Sigma is **doubling**, and the
odd net count case (`cancellation_is_the_odd_net_count_case`) does not occur.

Off Sigma the reality leaf says nothing. The `N1 = 0` case is not a symmetry: the formal reflection
sends `g_s` to `-g_{-s}`, so `q` can be `-1`. This leaf does **not** use the tie sign there; it uses
the order-six pole of section 3, which survives every radial multiple, including zero.

**The tie sign is an input, not an output.** It rests on J2 (the reflection identity and the read
count J3) and on join I of the reality leaf. The certificate takes the scalar 2 (never 0) as given.

## 5. The two-series power margin at launch

From J7 (note 186 sections 3 and 4): with `x = S^(-1/2)` and `p^2 = K/(S T)` (`p_squared_is_K_over_S_T`,
`the_clock_and_physical_scale_are_the_same_x`), each finite-energy series truncation through order
`l` changes by `O_l(x^(l-2))` on the stopped interval, so the sum of orders below `k` is `O_k(x^k)`.
Both series are truncated at the same small parameter `x`; the comparison uses one physical
endpoint, not an equality of the series.

Suppose there were an unbounded sequence of launches with NOHIT and (3) of note 186. The physical
series forces its constant term to vanish at the endpoint; the clock series has a fixed nonzero
constant there (the normalized eccentricity `H_c` has order in `[x^(2+ε), x^2]`). The scalar form
of the contradiction is `no_formal_arc_needs_a_nonzero_constant`: a quantity forced to 0 and a
nonzero constant cannot agree. The height descent of note 186 section 8 turns the two estimates
into a fixed power margin: `|t_launch| >= S^(-m)` for some integer `m`, so the corrected binding
coordinate at launch has an inverse-power lower bound in `S`. This is the "power margin at launch".

The margin is where the certificate enters: the certificate says a formal arc does not exist, so
the height descent succeeds, so the margin is nonzero. With the tie sign of section 4 the
certificate applies on Sigma; with the order-six pole it applies for `N1 = 0`; with the per-prime
dichotomy it applies at one prime for the Wieferich case.

## 6. Spin inequalities and the two binding signs

From J9 (`h774`) and J8: at an apsis `Y.V = 0`, so `|z|^2 = T` and

    A = s N exactly,    s = T/K - 1,

with no `o(1)` in the direction (`k_cross_A_squared_is_s_squared_one_minus_n_squared`). The launch
bound `|B_physical| <= eta p^2` gives `|s - 1| <= 8 eta/mu`, so `s -> 1` and `s >= 1/2` once
`16 eta <= mu`. Then

    |k x A|^2 = s^2 (1 - n^2) >= c0^2/4

from `|nl| >= c0` (`transverse_bound_gives_a_fixed_alignment_defect`). This contradicts the
alignment `k x A -> 0` of note 100 section 3 at the launch. The contradiction needs only `|nl|`
bounded below; `|n^2 - l^2|` is used in section 4 of 187.

The binding signs at launch. The corrected binding coordinate `t_launch` is of order `p^4` for the
positive sign (section 7 of note 186) or below the exponential cutoff for the negative sign. The two
signs give the two alternatives:

* **Negative sign.** `t_launch < -h_*`: note 185 section 7 confines the angular motion to less than
  `4 pi` in the changed clock, and `B_physical` tends to a strictly positive value; the bounded
  outer spin gives positive limiting outward speed. The whole future uses less than 16 radians.
* **Positive sign.** `t_launch > 5 h_*`: take `d = min(d0, t_launch/5)`. It exceeds the cutoff, and
  the H6 barrier gives the all-time radius bound `C/(p^2 d)` (section 8 of note 186; section 5 of
  note 187).

The apsidal leading binding term is `K D = rho T (K - T/2) + O(p^4 T^3)`
(`apsidal_binding_leading_term`, `apsidal_binding_positive_for_small_transverse_speed`). For
`0 < T <= K` it has fixed sign; only `|T - 2K| <= eps` is a series case, and there `T >= K`, so the
`mu <= T` hypothesis is automatic. The `U_c` plunge `r_p = S T/(2K - T)` (`u_c_plunge_radius`) is
where the barrier hypothesis `p -> 0` fails.

## 7. All-time alternatives and the finite search

From note 186 sections 5 and 8 and note 187 section 5: under NOHIT, recurrence, `p -> 0`,
`E + 1/2 = o(p^2)`, the corrected coordinate satisfies `t = o(1)` on any fixed polynomial number of
circuits, so `|A| -> 1` and `|b| = o(p^2)` on the windows. The alignment and `c = O(p)` arguments
of note 185 section 5 then apply, giving `C_launch = sigma p + o(p^2)`. The two-series margin of
section 5 eliminates the middle interval (3) of note 186; the two sign arguments of section 6
eliminate the two sides. Only one alternative survives per launch: bounded motion with an all-time
radius bound, or permanent positive-speed departure.

The finite search conclusion (part 3 of the general theorem). If the search failed for arbitrarily
small `eta` and arbitrarily large `S`, the general theorem would give NOHIT and no positive-speed
departure, so `t_launch > 5 h_*`, and the H6 barrier bounds `R` forever. The angular interval of
length `p^-6` is reached, since a bounded radius forces infinite angle. On it equation (6) of note
186 contradicts (5). So at least one search terminates. The proof leaves the size threshold
ineffective; it does not estimate how large `S` must be.

## 8. Every use of the H6 shrinking barrier, stated separately

The parent uses the H6 barrier (note 185 sections 6, 7; open, `H-ROUND3.md`) in exactly these
places. Each is a join by reading; none is proved here.

1. **The positive-sign all-time radius bound.** `t > 2d` for the whole future gives
   `R <= C/(p^2 d)` (note 186 section 8; note 187 section 5). Used in sections 6 and 7 above.
2. **The negative-sign angular confinement.** Note 185 section 7 confines the changed-clock
   angular motion to less than `4 pi` (note 186 section 5; note 187 section 5).
3. **The polynomial diameter bound H76.** `diameter <= S^N` at all times under (1) alone.
4. **The reach of a fixed power of `S` in one passage.** The stop at the first large radius uses
   the barrier's coordinate comparison (note 186 section 1).

H6 is open: its weakest link is the d-uniform graph construction S4(EXCL) for
`exp(-a/p^3) <= d <= d0`. The certificate does not need H6; the orbit alternatives do. If H6 fails,
the certificate still rules out a formal arc, but the passage from the arc to the radius bound is
not available, and the outcome rests on the search termination argument of section 7 alone.

## 9. The consequences of both refutations, carried through

**Refutation 1.** "The radial scalar `c_+ - c_-` is nonzero at all large primes" is **false**. Mod
`p` it is `kappa_p e_1(t^p)`, present at difference exactly 5 or absent below `5 + p/l` (J3, J4).
The per-prime argument of note 187 uses one selected prime, and no fact about Wieferich primes.
**Consequence here:** the certificate must not require the radial column. Section 2 and section 3
state it as present-or-absent. The order-six pole (`N1 = 0`) does not use the radial scalar. The
`A_a` row is absent below difference 7 (`r3-k5-tie-a-a-b1-leading-scalars`, a conditional
refutation whose check was cancelled: unverified). None of this weakens the asymptotic family, which
is stated one prime at a time.

**Refutation 2.** "Order seven on `U_b` is empty" is **false**: `O7` exists at `Delta = 7` with
pole 5. The order-ten row is **not** the leading obstruction: at the same t-degree its order equals
the order-seven equation for `j+1`, so the `R7c` and `O7` scalars must vanish mod `p` one by one
before the `Q10` equation exists (J5). **Consequence here:** the `U_b` case stays open. The
certificate's divisor set (`z, w, +-i`) does not separate `O7`, which needs the next jet. The
parent `U_b` case is not closed. `U_b` is outside note 187's hypotheses anyway (its `|x| >= m_x`
fails), so note 187 itself is not damaged.

Both refutations are carried to their consequences: the certificate is reshaped (radial-absent
regime), and the `U_b` case is recorded open rather than assumed covered.

## 10. Degenerate launches are not discarded

* **`U_a`** (`nl -> 0`, the two quadratics approach). The missing input is (A'): a quantitative
  independence statement for two near-coincident quadratics, with the leading relation
  `c_- = -c_+(1 + O(nl))` whose `O(nl)` term is not freely chosen. Reduced, not completed. Exact
  `nl = 0` is the symmetric set Sigma, where the odd part of every signed pair cancels by symmetry;
  sets of this kind cannot be excluded by pole comparison.
* **`U_b`** (`n^2 = l^2, N2 = 0`). Outside note 187; the order-ten single tide is not shown to be a
  pole obstruction. Part (a) proved, part (b) open.
* **`W`** (`nl -> 0` within the Wieferich dichotomy). The radial scalar is present or absent; the
  certificate holds in either regime.

A launch on `U_a`, `U_b` or `U_c` is retained and reported as a case the method does not decide, not
dropped. For a given rational launch, `nl = 0` and `n^2 = l^2, N2 = 0` are exact rational tests, so
the case is checkable even though the thresholds are ineffective.

## 11. The second-checker requirement

Under the repo's strict rule this leaf is **not closed**. Closure would require a second agent to
check the whole argument sound, with no `sorry`, no join made only by reading, no open reduction and
no missing case. The pieces a second checker must audit are: the certificate (J1, and its own sorries
J1, J4); the tie sign (J2, joins T, K, Id, K2, W, I); the per-prime dichotomy (J3, J4); the `U_b`
exclusion (J5); the `U_c` classification (J6); the two-series transport and height descent (J7); and
the H6 uses (J8). None of these has had a second-agent check in this pass. The program's three
sorries (J7, J8/H6, Q-fixed) are the points where the assembly is stated, not proved.

## 12. What is proved, and what is not

**Shown (program + hand).**

* The tie sum factor `1 + q(-1)^(e+m)` is 0 or 2; on Sigma (`q = 1`, even net count) it is 2.
* The scaling `p^2 = K/(S T)` and the common small parameter `x = S^(-1/2)`.
* The order-six pole pair `P+- = N1 x +- N2 y`, its sum of squares, and its vanishing set `U_b`.
* The `N1 = 0` factorisation `p^2 - m^2 = 8 n l u(1-u^2)` and the fifth-order pole numerator
  `8 n l N2 != 0`.
* The spin identity `|k x A|^2 = s^2(1-n^2)` and the alignment defect `>= c0^2/4`.
* The apsidal binding leading term and the `U_c` plunge radius.
* The scalar form of the two-series margin contradiction.

**Not shown (named sorries / open / read joins).**

* J7: the two-series transport and height descent (note 186 sections 3, 4, 8). Sorry.
* J8 / H6: the shrinking barrier (note 185 sections 6, 7). Sorry; uses listed in section 8.
* Q-fixed: the arc and its derivative list fixed before the prime. Sorry (the genuine gap).
* J1 to J6, J9: read joins, each conditional on the source leaf.
* `U_a`, `U_b` order ten, `U_c`: open. The tie sign: an input.

Under the strict closure rule this leaf is **not closed**. The honest position: the universal
certificate and the outcome alternatives are now assembled in one place, with the exact spin
inequalities, both binding signs and the finite search conclusion carried through; the remaining
obstructions to a uniform all-launch theorem are the tie sign as an input, the quantifier gap
Q-fixed, and the degenerate sets.

## 13. Program and checks

```sh
uv run chemlean three_bodies/leaves/h4-k5-tie-universal-outcome-assembly.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-universal-outcome-assembly.chem.py
```

Output: `not finished (18 theorems; resting 1 on sorry, 13 on assumptions)`; `--sorries` lists
exactly `J7: the two-series transport and height descent (note 186 sections 3, 4, 8)`,
`J8 / H6: the shrinking barrier of note 185 sections 6, 7 is used, as input`, and
`Q-fixed: the arc and its finite derivative list are fixed before the prime p_j`. The 13
assumptions are the `given` nonvanishing and ordering hypotheses of the identities. No float run
is used. I did not run
`--sorries` on `general_theorem.chem.py`, the full tests or ruff; those belong to the final judge.
No other file was edited.
