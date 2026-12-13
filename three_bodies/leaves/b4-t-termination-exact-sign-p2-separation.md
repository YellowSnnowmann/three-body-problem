# b4-t-termination-exact-sign-p2-separation

Exact sign of the total energy E for rational data (including E = 0), and the
separation equivalence that decides the P2 equality set `Z_sec`. Serves group
`t-termination` (node T of `LEAF_B.md`) and the residual ids **`t-termination-r17`**
(t1 sign, Part A), **`-r18`** (t1 Part B, equality with `v*`) and **`-r56`** (P2
separation). Program:
[b4-t-termination-exact-sign-p2-separation.chem.py](b4-t-termination-exact-sign-p2-separation.chem.py)
(`uv run chemlean` passes: 34 theorems; resting 5 on `sorry`, 15 on assumptions;
`--sorries` lists the 5).

## Status

**proved-conditional.** `strict_closed = false`. This is a second pass over the
same lemma, superseding the first; see "What changed" below.

* **Part A (r17): proved**, up to the named `sorry` `sqrt_independence_for_zero_test`
  (a complete hand proof in `a1-sqrt-independence.md`) and the textbook fact that
  `isqrt` is the floor of the square root. Everything else — the squarefree
  reduction, the coefficient merging, the rational enclosures of `sqrt(s)`, the
  soundness of the two sign tests, and the termination — is machine-checked for
  every case. The first pass still read one symbolic step (its join `J-stop`);
  this pass reads none.
* **Part B (r18): the statement as posed is refuted**, and replaced by the
  corrected B1, B2, B3. B2 is now a for-every-case statement, not a grid shadow.
  B3 is proved for algebraic comparison values. B1 is conditional on note 16
  (H16), a hand proof under review.
* **The section equivalence (r56): proved-conditional**, with its hypothesis
  ("`Delta` admits a computable approximation") made explicit, and shown
  **necessary**: without it both directions are false, by two countermodels
  (section 4). The hypothesis is exactly what H16 supplies for the real `Delta`.
  The global version additionally needs `J6`.

No rational start is decided either way, and no `phi` is shown valid. That is the
open core (`CORE-c3-p2`), not closure.

## What changed from the first pass

The first pass (`proved-conditional`, 31 theorems, 5 sorries) claimed to have
machine-checked the sign algorithm but read one step, its joint `J-stop`. This
pass:

1. removes `J-stop`. The scaling substitution `U = 2^b V` is gone. The sign test
   is stated directly on the merged sum `sum_s C_s sqrt(s)`, with the bracket
   `L_s <= sqrt(s) < U_s` as a hypothesis of the enclosure theorem. The
   composition `lo <= V`, `lo > 0  =>  V > 0` is now one machine-checked theorem
   (`a_positive_lower_enclosure_gives_a_positive_value`).
2. replaces the grid shadow of B2 with for-every-case statements
   (`box_around_a_graph_point_has_both_signs`, `no_nonempty_box_lies_in_the_graph`,
   `no_uniform_separation_exists_near_sigma`,
   `a_bracket_admits_an_equal_and_a_nonequal_state`).
3. states the r56 equivalence with its hypothesis explicit, proves the hypothesis
   necessary, and so converts "we could not drop it" into a precise obstruction.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J-a1.** The independence theorem, `a1-sqrt-independence.md` sections 2 to 5:
  a complete hand proof. Distinct squarefree positive integers have `Q`-independent
  square roots, so `sum_s C_s sqrt(s) = 0` for rational `C_s` on distinct
  squarefree `s` iff every `C_s = 0`. The program holds this as the named sorry
  `sqrt_independence_for_zero_test`; chemlean has no field theory. The squarefree
  *reduction* (a1 section 2: every positive rational is `s m^2`, `s` squarefree)
  is likewise a hand argument from a1, though its bookkeeping is checked here.
* **J-H16.** Note 16: at a section `R = S` the critical speed `v*` is the unique
  outward speed with the outer leg tending to infinity at speed zero; the two
  outcomes (turn back, escape with speed to spare) are open and witnessed in
  finite time; `v*` is continuous. This is the base of B1, of `Delta`
  computability, and of the global `J6`. **Note 16 was not read by me**; it is
  quoted as `t1-sign-and-equality-verifier`, `p2-no-algebraic-certificate`,
  `r2-g5-p2-no-open-certificate-for-equality` and `c3-p2-s2-l1` report it, and it
  is the named sorry `note16_defines_the_critical_speed_geometrically`.
* **J-alg.** Real algebraic numbers have decidable equality and sign by root
  isolation (Sturm sequences). Textbook, named, **not read**. Used only for the
  general B3; the radical-sum part of B3 is machine-checked here.
* **J-halt.** The halting set is undecidable (Turing). Textbook, named, **not
  read**. Used only for the two countermodels of section 4 that show the
  computability hypothesis of the r56 equivalence is necessary. The finite part of
  countermodel 2 is machine-checked
  (`a_coarse_separation_is_valid_when_a_positive_value_is_detected`).
* **J-isqrt.** `isqrt(n)` is `floor(sqrt(n))` for integer `n >= 0` (Python
  standard library docs, read). The bracket `t <= 2^b sqrt(s) < t + 1` follows, and
  `the_bracket_isqrt_grid_is_exact` checks `t^2 <= s 4^b < (t+1)^2` exactly on a
  grid.
* **J-rest.** Post's theorem, and the reading that the Python `sign_of_radical_sum`
  is the algorithm of section 2. The mathematics of the algorithm is checked for
  every case; the correspondence of the loop to the checked mathematics is read.

Sources, **read** in this repo: `t1-sign-and-equality-verifier.md` and program;
`c3-p2-s2-l1-decidable-iff-computable-separation.md` and program;
`r2-g5-p2-no-open-certificate-for-equality.md`; `p2-no-algebraic-certificate.md`;
`a1-sqrt-independence.md`; `p2-equality-is-stable-manifold.md` (header);
`CORE-c3-p2.md` (sections 1, 2); `CORE-c4-t3.md`; `LEAF_B.md`; `CONTINUE.md`;
`three_bodies/leaves/README.md`; `ROUND2.md`; the chemlean `docs/specs/language.md`,
`sorry.md`, `every-case.md`, `cases.md`, `each-n.md`.

Sources, **quoted, not read**: note 16 (H16); Besicovitch 1940 and Mordell 1953 on
square-root independence (nothing rests on them: the fact is proved from scratch
in `a1`); van der Hoeven (zero-test shape, excerpt only). Nothing load-bearing
rests on an unread source; each such input is a named `sorry` or named join.

Supersession. For r17, r18 and r56 this leaf supersedes the corresponding claims
of the first pass of this leaf, of `t1-sign-and-equality-verifier`, and of
`b4-t-termination-b4-exact-parabolic-finite-witness`. It does not edit them.

## 1. Setting

Data: rational masses `m_i > 0`, rational `G > 0`, rational positions `x_i`
(distinct, no collision), rational velocities `v_i`. The total energy is

    E = sum_i (1/2) m_i |v_i|^2  -  G sum_{i<j} m_i m_j / r_ij.

Write `q_ij = |x_i - x_j|^2`, a positive rational, and `r_ij = sqrt(q_ij)`. Since
`1/sqrt(q) = sqrt(q)/q`,

    E = K + sum_{i<j} a_ij sqrt(q_ij),   K = sum_i (1/2) m_i |v_i|^2,   a_ij = -G m_i m_j / q_ij.

`K` and every `a_ij` are rational. So `E = c_0 + sum_k c_k sqrt(x_k)` with
rational `c_k` and positive rational `x_k` (put `x_0 = 1` for the rational part).
That is the only form the algorithm needs. `E` has the rational part and three
pair terms, so **at most four** square classes after merging
(`the_energy_has_at_most_four_square_classes`).

## 2. Part A: the exact sign of E

### 2.1 Squarefree reduction and merging

Every positive rational `x = n/d` is `s m^2` with `s` the squarefree part of `n d`
and `m = k/d`, `k = isqrt(n d / s)`; then `s m^2 = n/d` and `sqrt(x) = m sqrt(s)`
(`the_reduction_reproduces_every_rational_in_the_grid` for all `1 <= n, d <= 40`,
`the_squarefree_part_is_squarefree_on_a_grid` for `1 <= n <= 400`; the general
argument is a1 section 2, J-a1). Replace each term `c_k sqrt(x_k)` by
`c_k m_k sqrt(s_k)` and group by `s`:
`E = sum_s C_s sqrt(s)`, `C_s = sum over k with s_k = s of c_k m_k`. The value is
unchanged (`the_merge_collects_equal_square_classes` is an exact zero by merging
alone). The classes `s` are distinct squarefree integers.

### 2.2 Independence (the named sorry)

**Theorem 1** (hand, a1 sections 2 to 5). Distinct squarefree positive integers
`s_1, ..., s_N` have `sqrt(s_1), ..., sqrt(s_N)` linearly independent over `Q`.
Hence for rational `C_s` on distinct squarefree `s`, `sum_s C_s sqrt(s) = 0` iff
every `C_s = 0`. This is the sorry `sqrt_independence_for_zero_test`; it is the
only unproved step of Part A.

### 2.3 Rational enclosures, for every case

Fix `b >= 0` and set `t_s = isqrt(s 4^b)`. By J-isqrt,
`t_s <= 2^b sqrt(s) < t_s + 1`, i.e. the rational bracket

    L_s := t_s / 2^b  <=  sqrt(s)  <  (t_s + 1) / 2^b =: U_s.       (bracket)

`the_bracket_isqrt_grid_is_exact` checks the integer form exactly on a grid. With
the bracket as a hypothesis, `four_term_enclosure_for_every_sign_pattern` shows
for every one of the 16 sign patterns of four coefficients, with `r_s` any reals
satisfying `t_s <= r_s < t_s + 1`,

    lo := sum_{C_s>0} C_s t_s + sum_{C_s<0} C_s (t_s+1)
    hi := sum_{C_s>0} C_s (t_s+1) + sum_{C_s<0} C_s t_s
    lo <= V := sum_s C_s r_s <= hi.

(The program writes this with `lo_k = C_k t_k` and `hi_k = C_k (t_k+1)` on a
`C_k >= 0` path, and `lo_k = C_k (t_k+1)`, `hi_k = C_k t_k` on a `C_k < 0` path;
`each_term_between_its_endpoints` is the one-term step, `min`/`max` form.)
`four_term_width_is_the_sum_of_the_sizes` shows the width `hi - lo = sum_s |C_s|`,
a rational independent of `b`. This covers the three-body energy, since it has at
most four classes (section 1). The four-term case is the exact count here, so
nothing is left to "the same step iterated" as a reading.

### 2.4 Soundness of the two sign tests

`a_positive_lower_enclosure_gives_a_positive_value` shows `lo <= V, lo > 0  =>  V > 0`;
`a_negative_upper_enclosure_gives_a_negative_value` shows `hi >= V, hi < 0  =>  V < 0`.
With `V = sum_s C_s sqrt(s) = E` (put `r_s = sqrt(s)`, which satisfies the bracket
by J-isqrt; and the merge is `E = sum_s C_s sqrt(s)`, section 2.1), the sign of `E`
is the sign of `V`. This is the composition the first pass read as `J-stop`; it is
one checked theorem here.

### 2.5 Termination and the exact zero test

If every `C_s = 0`, then `E = 0` (a sum of zeros; `the_merge_collects...`). If some
`C_s != 0`, then by Theorem 1 `E != 0`, so `m = |E| > 0`. The interval for `E` has
width `(sum_s |C_s|) / 2^b`, which tends to `0`; once it is below `m`, the interval
misses `0`, and `lo > 0` or `hi < 0` holds. This is the Archimedean core,
machine-checked for every case as
`an_enclosure_that_never_separates_forces_zero` (`for_each_n`).

**Theorem 2 (Part A).** For rational `m_i, G, x_i, v_i` with distinct `x_i`, the
sign of `E` in `{-1, 0, +1}` is computable, by sections 2.1 to 2.5. The exact-zero
case is decided by coefficient vanishing; the strict signs by the enclosures. ∎

Work bound: at most four classes, and the bit count `b` is about
`log2(sum|C_s| / |E|)`; finite per input, not uniform. A tiny nonzero `|E|` costs
many bits. This is a real cost, not a gap.

## 3. Part B: the P2 equality, corrected

The t1 Part B statement: "the radial speed at an exact crossing equals the critical
value `v*` of note 16 iff a stated algebraic identity holds."

**Refuted as stated.** `v*` is defined by the whole future flow (H16). No algebraic
identity for `v*` is known (`p2-no-algebraic-certificate`; `c3-p2-s2-l1`). The
crossing state of a rational start after time `t > 0` is in general not algebraic
(the Kepler equation is transcendental), so "equality at a crossing" is an equality
of computable reals, not of rationals or algebraic numbers. There is nothing for an
algebraic identity to state. The corrected statements:

* **B1 (inequality is semi-decidable).** If `u != v*`, a finite witness exists (a
  strict turn, or `R'^2 > 4/R` on an ascent), and persists under small change. This
  rests on H16 (J-H16), the sorry `note16_defines_the_critical_speed_geometrically`.
* **B2 (bracketing cannot prove equality).** For every case, a bracket `vlo < v* <
  vhi` holds a state with `Delta < 0`, the state `Delta = 0`, and a state with
  `Delta > 0` (`a_bracket_admits_an_equal_and_a_nonequal_state`). So a bracket never
  proves `Delta = 0`, whatever its width. Further: any box around a graph point
  holds both signs (`box_around_a_graph_point_has_both_signs`), so `Sigma` has empty
  interior (`no_nonempty_box_lies_in_the_graph`); no uniform positive lower bound on
  `|Delta|` holds near `Sigma` (`no_uniform_separation_exists_near_sigma`); and no
  robust sound certificate can hold at a point of `Sigma` (the hand theorem of
  `r2-g5-p2-no-open-certificate-for-equality`, read). This is B2 in full.
* **B3 (decidable when the comparison value is algebraic).** If the claim is
  replaced by `u = g` with `g` an algebraic expression of the algebraic state,
  equality and sign are decidable. For radical sums this is Theorem 1's
  merge-and-vanish test (`the_graph_zero_test_is_exact_where_the_value_is_algebraic`);
  in general it is root isolation (J-alg).

So the corrected P2 claim is: **the exact-zero test of Part A cannot certify P2.**
P2 needs a structural proof of "outward and speed to zero" (a trapping or
stable-manifold argument), not an equality test.

## 4. The section equivalence (r56), and why its hypothesis is needed

**Setting.** Fix `S >= S0` rational and the compact family `K` as in the P2 leaves.
`D_sec = { x = (d, v) : d in K rational, v rational, 0 < v <= vmax }`.
`Delta(x) = v - v*(d)`, `Z_sec = { x in D_sec : Delta(x) = 0 }`. "Decidable" means a
Turing machine halting on every `x` in `D_sec` with the right answer. A
**separation function** is a computable `phi` on `D_sec` with values in positive
rationals such that `Delta(x) != 0` implies `|Delta(x)| >= phi(x)`.

**Theorem L1 (the corrected form of the lemma).** *Assume `Delta` admits a
computable approximation: there is a computable `A(x, n)` in the rationals with
`|Delta(x) - A(x, n)| <= 2^-n` for every `x` in `D_sec` and every `n`. Then*

    Z_sec is decidable  <=>  there is a computable separation function phi.

**The hypothesis is necessary (the obstruction).** Without it, **both directions of
L1 are false.** They are refuted by two countermodels; the halting set is
undecidable (J-halt).

* *Countermodel 1: "`Z_sec` decidable `=>` a separation exists" fails.* Let `D = N`,
  enumerate the Turing machines `M_e`, and let `psi(e)` be the halting time of `M_e`.
  Set `Delta(e) = 2^{-psi(e)-1}` if `M_e` halts, `Delta(e) = 1` if it does not. Then
  `Z = {Delta = 0} = empty`, so `Z` is decidable, and `Delta(x) != 0` is c.e.
  (indeed all of `D`). But no computable `phi` has `phi(e) <= Delta(e)` for all `e`:
  if it did, `T(e) := ceil(-log2 phi(e))` would be computable with `T(e) >= psi(e)`
  for every halting `M_e`, and `M_e` would then be decided by simulating it for
  `T(e)` steps. Also `Delta` is not computable (else `{e : M_e halts}` would be
  decidable). So the direction fails.
* *Countermodel 2: "a separation exists `=>` `Z_sec` decidable" fails.* Let
  `D = {0, 1}`, with `Delta(0) = 0` and `Delta(1) = 0` if a machine `M` halts,
  `Delta(1) = 1` else. Then `Z = {0}` if `M` halts and `Z = {0, 1}` if not: `Z` is
  decidable iff `{M halts}` is decidable, which is undecidable for a suitable `M`.
  But `phi == 1` is a valid computable separation: the premise `Delta(x) != 0` is
  false at `x = 0` and, at `x = 1`, `Delta(1) != 0` means `Delta(1) = 1 >= 1`. So a
  computable separation exists while `Z` is undecidable. The finite core is
  machine-checked (`a_coarse_separation_is_valid_when_a_positive_value_is_detected`).

Hence L1 cannot be stated unconditionally, and the computability of `Delta` is
load-bearing, not decoration. In the three-body setting that hypothesis is exactly
what H16 supplies: the dovetail over the open TURN / FAST searches (c3-p2-s2-l1
Step A) gives `Delta` a computable approximation. That is the sorry
`delta_is_a_computable_real_on_rational_section_states`.

**Proof of L1** (with the hypothesis). Write `A_n(x)` for `A(x, n)`.

*(<=) a separation decides.* Let `phi` be computable, positive, valid. Given `x`,
compute `phi(x)`, pick `n` with `2^-n <= phi(x)/3`, compute `A = A_n(x)` with
`|Delta - A| <= phi(x)/3`, and answer "in `Z_sec`" iff `|A| < phi(x)/2`. If
`Delta = 0` then `|A| <= phi/3 < phi/2` ("yes"); if `Delta != 0` then
`|Delta| >= phi`, so `|A| >= |Delta| - phi/3 >= 2 phi/3 > phi/2` ("no"). Correct and
total. The two cases are checked for every case
(`a_valid_separation_decides_equality_at_zero`,
`a_valid_separation_rejects_a_positive_deviation`, and its negative mirror), and the
reconstruction on a finite model (`a_separation_reconstructs_the_decision`).

*(=>) a decision gives a separation.* Let `M` decide `Z_sec`. On input `x`, if `M`
says "in `Z`" set `phi(x) = 1` (the premise `Delta != 0` is false). Else `Delta != 0`;
search `n = 0, 1, 2, ...` for the first `n` with `|A_n(x)| > 2^-n` and set
`phi(x) = |A_n(x)| - 2^-n`. The search halts because `Delta != 0`
(`a_nonzero_value_is_strictly_above_a_close_approximation`), and `phi(x) <= |Delta|`
(`the_approximation_minus_its_error_is_below_the_value`). Computable, positive,
valid. The search on a finite model is `a_decision_reconstructs_a_separation`. ∎

**Corollary C1 (a complete finite structural certificate is a phi).** A certificate
scheme for `Z_sec` is a computable relation `Cert(x, c)` that is sound (`Cert(x, c)`
implies `x in Z_sec`) and complete (every `x in Z_sec` has such a `c`). Such a scheme
exists iff `Z_sec` is decidable iff a computable separation exists: `Z_sec` is c.e.
(search `c`), its complement is c.e. (a finite witness of `Delta != 0`), so both c.e.
give decidable by Post (J-rest); and a decision gives the scheme `c = empty`. Hence
**any complete finite structural certificate for equality is, by itself, a
computable separation function in disguise.** Machine-checked as the finite shadow
`a_complete_certificate_scheme_is_a_separation`. McGehee coordinates, a
parametrization method or analytic continuation can enter only as a way to build
`phi` (or the scheme), never as a substitute for it.

**What L1 does not say.** It is an equivalence of existence; it does not say which
side holds, and it does not build one side without the other. It does not say
`Z_sec` is nonempty. The validity of a specific `phi` is the sentence "the bad set
`{ x : 0 < |Delta(x)| < phi(x) }` is empty", a `Pi_1` statement about every rational
start at once; no finite run proves it. That validity is the open arithmetic core,
the sorry `some_separation_is_valid_on_all_rational_states`.

**Global version.** For a rational start `x0` and its `k`-th outward crossing
`x_k = (d_k, v_k)`, with `Delta_k = v_k - v*(d_k)` on the promise `D_glob`, the same
proof gives `Z_glob` decidable iff a computable `phi(x0, k)` exists, provided `v*` is
continuous in `d` with a computable modulus (`J6`, the sorry
`v_star_has_a_computable_modulus_of_continuity`). Without `J6` the global
equivalence is open in both directions (c3-p2-s2-l1 section 5).

## 5. What the program checks, exactly

`uv run chemlean three_bodies/leaves/b4-t-termination-exact-sign-p2-separation.chem.py`:

    exact sign and separation core checked
    three_bodies/leaves/b4-t-termination-exact-sign-p2-separation.chem.py: not finished (34 theorems; resting 5 on sorry, 15 on assumptions)

No theorem is false. `--sorries` lists exactly five:

| sorry | content | kind |
| --- | --- | --- |
| `sqrt_independence_for_zero_test` | distinct squarefree `s` give independent `sqrt(s)` | hand proof, `a1` |
| `note16_defines_the_critical_speed_geometrically` | H16: `v*` by the flow, open searches halt off `Sigma` | quoted, not read |
| `delta_is_a_computable_real_on_rational_section_states` | Step A dovetail for `v*`, the hypothesis of L1 | open analytic input |
| `v_star_has_a_computable_modulus_of_continuity` | J6 | open |
| `some_separation_is_valid_on_all_rational_states` | the arithmetic core | open |

The `15 on assumptions` are the `given(...)` side conditions of the universally
quantified symbolic theorems (the enclosure patterns, the sign facts, the
separation cases). They are hypotheses of universally quantified theorems, not gaps.

Checked with no sorry: the reduction and merge identities and the exact sign on the
listed exact states (Group A); the bracket grid, the four-term enclosure for all
sign patterns with the width identity, the two atomic sign facts, and the
`for_each_n` termination core (Group B); the B2 facts and the B3 algebraic-equality
fact (Group C); the separation ⇔ decision ⇔ certificate facts and the countermodel
core of L1's obstruction (Group D). `ruff check` and `ruff format --check` pass on
the program.

## 6. Summary

* **Proved (machine-checked for every case).** The squarefree reduction and merging
  identities; the rational enclosures of `sqrt(s)` and their fixed width; the
  soundness of the two sign tests, including the composition the first pass read;
  termination of the sign test given independence; the B2 bracket and box facts and
  the absence of a uniform separation; the B3 algebraic-equality fact; the two
  directions of the `Z_sec` separation equivalence; Corollary C1; and the finite
  core of the countermodels that show L1's hypothesis is necessary.
* **Proved by hand, named as sorry.** `sqrt_independence_for_zero_test` (complete in
  `a1`).
* **Conditional.** B1 on note 16; the equivalence on `Delta` computable (necessary
  by section 4) and on J6 for the global version.
* **Open.** The validity of a specific `phi` on all rational states, equivalently
  the arithmetic exclusion of `Z_sec`; and the global `J6`. This is the hard core
  `CORE-c3-p2`, not closure.
* **`strict_closed = false`.** No rational start is decided either way, and the
  named sorries remain.
