# h4-k5-tie-cancel-branch-survivor: the cancel branch on Sigma is empty

Lemma `h4-k5-tie-cancel-branch-survivor` (serves G6b, the tie sign on `Sigma`, and the repair of
[note 187](../notes/187-b-apsidal-reflection.md) sections 3-4, under node H7 of
[LEAF_B.md](../../LEAF_B.md)). Program:
[h4-k5-tie-cancel-branch-survivor.chem.py](h4-k5-tie-cancel-branch-survivor.chem.py).

**Status: proved-conditional.** `strict_closed = false`. Seven named `sorry` in the program are
reads, and no second agent has checked the argument. The argument settles the lemma's question for
every odd-class mechanism the sources compute a `B` factor for: the cancel branch is empty on
`Sigma` there, and the requested first survivor does not exist. It does **not** yet cover the
`Z_6` class-flip mechanisms of [note 181](../notes/181-b-cubic-transition.md) sec 4, whose `B`
factor the note does not compute; if one of those did not carry `B`, a live odd-class term could
sit at difference 8, 9 or 10 and be the survivor. So the "no survivor at every difference"
conclusion is conditional on that residual (§6 and §11 open item 3), recorded rather than claimed away.
Within that scope the result is not a reduction to a smaller open statement: it shows that the
lemma's premise is false and the object it asks for does not exist.

The lemma asks: *assuming `c = e - m` odd (the cancel branch), enumerate the terms of inequality
(2) of note 130 above difference 6 with their `(e, m)` parity, find the FIRST with `e + m` even and
nonzero scalar, prove its function is `B0` of a listed function, and give the exact difference.*

**The answer.** The cancel branch is **empty on `Sigma` at every difference** for every
class-flip mechanism the sources compute, and the requested first survivor does not exist. Three
facts, each argued below (conditional on the named reads):

1. **The class law.** A row's fate under the sigma-pair is decided by the single sign
   `1 + q (-1)^(e+m)`, `q = 1` on `Sigma`: class even doubles, class odd cancels (§2). The
   `(-1)^(e+m)` form is the reality-parity leaf's Corollary D, not a separate convention; §2
   reconciles it against note 129's explicit `(-1)^e` division ratio.
2. **The direct count (route 1, join NF).** The normal-form recurrence pairs every division with
   one bracket, and the first and last brackets cancel: a listed row has `e = m` (§3). The count
   is *per bracket*, so it is independent of the truncation and holds at every difference. Hence
   the listed rows all have even class and the premise `c` odd is **false**; the previous attempt
   reached this for the rows through difference 6, and §3 extends it.
3. **Reality-parity (route 2, join RPAR).** The clock `J` is `T`-even, which forces a nonzero
   row's scalar ratio `kappa_-/kappa_+ = (-1)^(e+m)`; on `Sigma` the scalars tie (`kappa_- =
   kappa_+`), so `e + m` is even. Route 2 is not an independent count: it uses the same `q = 1`
   tied-scalar input as route 1 and reduces to substituting it into Corollary D, so it is a second
   presentation of the same tie sign, not a second derivation (§2, §3).

Therefore no odd-class row has a nonzero scalar on `Sigma`. The sources exhibit two mechanisms for
an odd class: a **tide bracket** (a division with no derivative), which vanishes (§3, §5), and the
**class flips** of note 181 sec 4 (inner `Z_2`, inner `Z_4`, outer `Z_4`; a derivative with no
division), each of which **carries the outer binding `B`**, zero at the constant point `z^2 = 2K`
where note 187 compares poles (§6). The note's further `Z_6` flips have no computed `B` factor and
are the open residual. So in the cancel branch note 187's pole comparison has no active term; it
is silent, not contradictory, and there is nothing to "survive".

**Two corrections to the lemma's framing.** (i) Inequality (2) of note 130 **is** the bound
`difference <= 6`, so "a term of (2) above difference 6" names the configurations (2) excludes, not
a row of the list. This bounds the notes' *list* only; it is a restatement of the truncation, and
the exclusion of a higher-order term is §3/§6's job, not §4's (§4). (ii) The parity rule the
lemma proposes, `(e + m) mod 2`, is the **`Sigma`** rule. Where the cancel branch is really
realized — the degenerate antisymmetric phase `{nl = 0, N1 = 0}` of `h77` sec 2 — the parity is
the **G-degree** sign `(-1)^(p+d)`, a different rule, and that phase lies outside note 187's
hypotheses `|nl| >= mu` (§7). So the lemma's enumeration is the wrong enumeration for the actual
cancel case, and note 187 does not need it.

Nothing here weakens a claim or drops a case. Degenerate launches (`N1 = 0`, Wieferich, `nl -> 0`,
`n^2 = l^2`, low-spin plunge) are all kept (§8); none of them opens the cancel branch on `Sigma`,
and the class law is structural so it holds at each of them.

## 1. Setting and the question, exactly

Work on `Sigma = Sigma_l u Sigma_n` (the sigma-symmetric set of the Sigma leaf). Fix a launch of
note 187 section 1: unequal rational inner masses summing to one, floor one, `E <= -1/4`, launch
radius `S`, `|nl| >= mu` and `|n^2 - l^2| >= mu`. At the constant point a **row** of the frequency
part of `p^j J` is a signed term

    kappa_sigma (sigma i)^(-e) D^m Phi_sigma(0),

with `e` the number of divisions by the inner frequency `sigma p`, `m` the number of real-time
derivatives `D = B0`, `kappa_sigma` the row scalar, and `Phi_sigma` one of the listed functions
(`R^2/G_sigma^3`, `B0(R/G_sigma)`, `1/R`, `C_sigma/R^3 + D Y3^2/R^5`, `A_a = R^(2a-2)/G_sigma^a`,
`B_a = B0(R^(2a-1)/G_sigma^a)`, and note 127's `Q_sigma`). The task's `c = e - m` is the "parity
class"; since `e - m = (e + m) - 2 m`, `c` and `e + m` have the same parity
(`the_class_is_e_plus_m_and_equals_e_minus_m_mod_two`, checked `e, m = 0..11`).

The lemma's hypothesis is `c` odd for the listed rows; its demand is the first term of the other
class above difference 6.

## 2. The class law (argued; the parity reconciled)

On `Sigma`, `Phi_-(T) = Phi_+(-T)` for the rows that carry `G_sigma` (join M, Sigma leaf sec 5.2;
the scalars tie in Sigma leaf sec 5.3), so `D^m Phi_-(0) = (-1)^m D^m Phi_+(0)`; the division
factors are `(i)^e` and `(-i)^e`, ratio `(-1)^e`; the scalar ratio is `q`. The pair sums with
factor

    (PF)   1 + q (-1)^(e+m).

**Reconciling `(-1)^(e+m)` with note 129's `(-1)^e` (a step the earlier round left unshown).**
Note 129 (3)/(4) display the sigma-dependence of a row once, in the division factor
`(-1/(sigma i))^e`, whose sigma-ratio is `(-1)^e`. That is *one of the two* signs, not the whole
ratio: the derivative operator also sees the mirror. Applying `D^m = B0^m` to
`Phi_-(T) = Phi_+(-T)` at the constant point gives `D^m Phi_-(0) = (-1)^m D^m Phi_+(0)`, a second
sign `(-1)^m`. This is exactly the Sigma leaf sec 6 "unsigned bookkeeping" (the two sign flips
cancel in its multiplier case), and it is the derived form of Corollary D of the reality-parity
leaf: writing the row `kappa_sigma (sigma i)^(-e) Psi_sigma^(m)` with real-time `B0`, that leaf
proves `term_sigma(T x) = c_sigma term_{-sigma}(x)` with
`c_sigma = (kappa_sigma/kappa_{-sigma}) (-1)^(e+m)`, and `c_+ = c_- = 1`, so the per-row scalar
ratio is `kappa_-/kappa_+ = (-1)^(e+m)`. So `(PF)` is Corollary D applied to the same display, and
the naive `(-1)^e` reading is the reading that drops the time-reversal sign of `B0^m`: at odd
`e = m` it would make the residue `T`-odd, which the reality-parity leaf refutes (a `T`-even `J`
cannot have such a row unless the row is zero). This is a load-bearing point, not a convention.

**Scope (mirror-even).** The factor `(-1)^(e+m)` is the *mirror-even* form. A mirror-odd base
function, `Phi_-(T) = -Phi_+(-T)`, has the companion factor `1 + q (-1)^(e+m+1)` (sibling leaf
[h4-k5-tie-division-count-rederivation](h4-k5-tie-division-count-rederivation.md) sec 7). The
note-187 rows used here are all mirror-even; the note-126 (3) vector row is mirror-odd and is not
a listed row of this leaf.

For the even rows (radial, and the `D Y3^2/R^5` part of the order-six row) `Phi_- = Phi_+` and
`Phi_+` is even in `T`, so `D^m Phi_+(0) = 0` for odd `m`; only even `m` count and the division
ratio `(-1)^e` equals `(-1)^(e+m)`, the same law. On `Sigma` the scalars are real and tie,
`q = 1`. Hence the factor is `1 + (-1)^(e+m)`: **2 when the class is even (doubles), 0 when it is
odd (cancels)**. Program: `the_pair_factor_is_one_plus_q_times_the_class_sign`,
`even_class_doubles_and_odd_class_cancels`. This is the whole tie sign in one convention (the
real-time convention, `D = B0` with no `sigma` in it), and it is the form the rest of the leaf
uses.

**The Sigma leaf's own status.** The Sigma leaf marks its *tie decision* (sec 6, "doubles, not
cancels") a GAP (round 2 review). What this leaf needs from it is only the sec 5.2 mirror relation
(the outer-arc reflection `G_sigma(-T) = G_{-sigma}(T)`) and the sec 5.3 scalar tie, both reads,
and the tie sign itself is the reality-parity leaf's Corollary D, which that leaf explicitly
offers in place of the GAP decision. So the class law does not inherit the Sigma leaf's unresolved
tie decision; it rests on the named reads M and RPAR.

## 3. The underlying question: which terms are odd-class? (route 1: the count)

The cancel premise is `c = e - m` odd. There are exactly two structural ways to obtain an odd
class: a division with no balancing derivative, or a derivative with no balancing division.

**The normal-form count (join NF).** The residue `f J` is built by the recurrence of note 126
sec 1 and note 129 sec 2 and 4:

    chi = delta^-1 [ (1 - M) H_1 + {Z_0, chi} ],     f J = Z_0 + M H_1 - {Z_0, chi},

with one bracket with `Z_0` per division, and each `f B` bracket a real-time derivative `-B0`
(note 129 sec 4, note 126 sec 1). Expand by the number of brackets:

* the first step `delta^-1 (1 - M) H_1` contributes **one division and no derivative**;
* each further step `delta^-1 {Z_0, chi_n}` contributes **one division and one derivative**;
* the last bracket `-{Z_0, chi}/f` contributes **no division and one derivative**.

The unbalanced first and last steps cancel, so a contribution all of whose brackets are `f B`
brackets has `e = m = J`, an **even** class. Program:
`the_normal_form_bracket_pairs_every_division_with_one_derivative` checks `e = m = J` for
`J = 1..20`. The sibling leaf
[h4-k5-tie-division-count-rederivation](h4-k5-tie-division-count-rederivation.md) sharpens this to
the exact invariant `e - m = T`, where `T` is the number of **tide brackets** -- brackets whose
`Z_0` factor is a static tide, hence a multiplication rather than a derivative (its presentation
lemma `c = p0 - s` records the same sign). So `c = e - m` has the parity of `T`. The listed rows
have no remaining tide (`b = 0`) and no inter-tide outer bracket (`d = 0`), so `T = 0` and
`e = m`; the sibling's order count proves this for every row at order `<= N` without reading the
displays.

**The extension to every difference (new here).** `T` counts structures, not orders, so the
invariant does not depend on the truncation `N = 2p + 6 + 3j`. `T = 0` (all `f B` brackets) gives
`e = m`. `T > 0` needs a tide bracket, which occurs only in the `b >= 1` columns or the `d >= 1`
inter-tide brackets (note 129 sec 3: a remaining tide is "used singly as a mean term of `Z_0` in
one of the brackets following a division"). Such a term vanishes at every truncation, by a
structural reason and not an order count: `b >= 1` by the mean-quadrupole ideal (join VAN, §5),
and `d >= 1` because an outer bracket of two static tide terms is zero (note 130 sec 1). So **no
nonzero tide-bracket term is odd-class**; the listed rows at `T = 0` are even-class; and what
remains above difference 6 is the cancelled-division route of the next paragraph, plus the `Z_6`
mechanisms the sources leave uncomputed (§6). Program: `no_normal_form_term_has_odd_class` checks,
*given join NF*, `e = m = J`, `e + m` even, pair factor `2`, for `J = 0..20`. Therefore the cancel
premise is **false**: every nonzero listed row is even-class and doubles. The cancel branch is
empty for the listed rows and the computed flips, and there is no term of the other class to be
"first". This is the sharpening over the previous attempt, which bounded the survivor's difference
to `{7, 8, 9, 10}` (or "at least 7") instead of showing the branch has no survivor among the
mechanisms the sources compute.

**The one caveat, and why it does not reopen the branch within the computed mechanisms.** The two
routes to an odd class are a tide bracket (a division with no derivative, `T > 0`, handled just
above: it vanishes) and a **cancelled division** (a derivative with no division, `T < 0`). The
sources exhibit the second route: note 181 sec 4, "an inner `Z_2` or `Z_4` cancels its division and
costs two or four extra; outer `Z_4` costs two extra. All three carry `B`." Those are odd-class,
but they carry `B = 0` at the constant point (§6). So the caveat does not produce a survivor among
the three mechanisms whose `B` factor the note states. The note's further `Z_6` flips (costing 3
or 4 extra) are listed without a `B` factor; that is the residual carried in §6 and §11 open item 3.

## 4. Inequality (2) *is* the truncation bound (a restatement, not an elimination)

Inequality (2) of note 130 is

    (2)   2 r + b + lam a + 2 (L - p + b + a) + 3 loss + d1 <= 6,

whose left side is exactly the **difference from `2p + 3j`** of a contribution (note 129 sec 2,
where the same computation with `a`-cost `5a` gives the difference as the left side of note 129's
(2)). So (2) *is* the statement difference `<= 6`: a term "above difference 6" is precisely one
that (2) excludes, and there is no such row *of the notes' list*.

This is a restatement of the truncation, not an independent elimination. The lemma asks about terms
*beyond* note 130's list; showing that the list stops at 6 does not by itself exclude a higher-order
odd-class term produced outside it. The exclusion of such terms is §3 (the count, and the vanishing
of tide brackets) and §6 (the class flips carrying `B`), and it inherits their residual (the `Z_6`
mechanisms). §4 records that the notes' own list is bounded at 6, and no more; the earlier framing
"the literal object is empty" overstated it.

Every term of the left side is nonnegative and `r >= 1`, so the difference is at least 2. Programs:
`inequality_two_minimum_is_two` and the exact-rational enumeration
`inequality_two_admits_nothing_above_six` (for `lam = 1/2` the admissible values over the box
`r <= 3`, `b, a, delta, d1 <= 9`, `loss in {0,1}` are exactly `{2, 5/2, ..., 6}`; for `lam = 1/3`
and `lam = 1` the minimum is 2 and the maximum 6). This is the previous attempt's observation, kept.

## 5. The extra columns the lemma names (b >= 1, r = 2 with d1)

The lemma asks to include "the extra columns `r = 2` with a bracket `d1`, and `b >= 1`".

* **`b >= 1`.** Note 130 sec 1 leaves, for `b > 0`, the cases of note 129 sec 3: `(r = 1, b = 1,
  L = p-1, k = 1)`, `(r = 2, b = 1, L = p-1, k = 1)`, `(r = 2, b = 2, L = p-2, k = 2)`. All three
  **vanish on evaluation** (join VAN): "the mean quadrupole preserves the ideal of functions
  vanishing at zero eccentricity under Poisson bracket", so the initial component is in that ideal
  and the row is zero (note 129 sec 3). A vanishing row has scalar 0 and supplies no survivor.
  Program: `the_b_positive_columns_vanish` records their differences `<= 6` and the named read.
* **`r = 2` with a bracket `d1`.** The `r = 2` column of note 130 sec 1 is at difference
  `4 + lam a`; its function is `A_a = R^(2a-2)/G_sigma^a`, whose class is even by §3 (the sibling's
  table: `A_a` has `e = m = j`). For `A_a` there is also a stronger fact: the `r = 2` initial
  component is `== 0 mod p` (leaf [r3-k5-tie-a-a-b1-leading-scalars](r3-k5-tie-a-a-b1-leading-scalars.md)),
  so no `A_a` occurs below difference 7 at all. Either way it is not a class-flip survivor.

**A warning against conflation (new).** The first row of the *analogous* stratum `U_b` above
difference 6 is `R7c`, at difference 7, shape `(r = 2, L = p, k = 0, loss = 1)`, function
`B0(R^-2)` (leaf [r2-g6b-order-seven-row](r2-g6b-order-seven-row.md) sec 4). Its structure is the
analogue of note 129 (3): an extra factor `-1/(sigma i) = sigma i` against row (4), i.e. **one
more division AND one more derivative**, so `e = m = j + 1` — the **same class** as the listed
rows. Program: `r7c_has_the_same_class_as_the_listed_rows`. So the sources' own first row above
difference 6 is even-class and doubles; it is not a class-flip survivor, and it confirms that the
first row above 6 keeps the class of the listed rows.

## 6. The class-flip carries `B` and dies at the constant point (join B4)

The remaining route to an odd class is a **cancelled division** -- a derivative with no balancing
division, the `T < 0` case of §3 (the tide route `T > 0` was disposed of there). By note 181
sec 4 the mechanisms that do this are inner `Z_2`, inner `Z_4` and outer `Z_4` (costing 2, 4 and
2 extra), and "all three carry `B`", where `B = V^2/2 - K/R` is the outer binding of note 129
sec 1. At the constant point of the arc the leading order of `J` forces
`z^2 = 2K` (note 129 sec 5), so `B = 0` there. Program:
`a_class_flipped_term_carries_b_and_dies_at_the_constant_point`. The pole comparison of note 187
sec 3-4 is made **at the constant point** (the row functions are evaluated at `Y = e`, `V = z`,
`R = 1`). So every odd-class term the sources reach is zero exactly where the comparison happens:
in the cancel branch, note 187 has **no active term**, at any of the differences `{7, 8, 9, 10}` at
which such a term could sit (cost arithmetic: `the_note_181_class_flip_costs_two_or_four` checks
`5 + 2 = 7`, `6 + 2 = 8`, `5 + 4 = 9`, `6 + 4 = 10`, and note 126's weight-3 rule).

This is the honest form of the previous attempt's "the survivor dies at `z^2 = 2K`": now it is not
"the survivor at difference 7..10 is invisible", but "every odd-class term the sources compute a
`B` factor for is invisible there, so there is no survivor to point to among them, and the cancel
branch is silent rather than false". If a later source produced an odd-class term **not** carrying
`B`, it would reopen the question; the sources read here produce none, and note 181 sec 4 lists
the `Z_6` mechanisms (costing 3 or 4 extra, so sitting at differences 8, 9 or 10 off the base rows
at 5 or 6) **without computing their `B` factor**. A `Z_6` mechanism that did not carry `B` would
be a live odd-class term at difference 8, 9 or 10 — exactly the requested first survivor — so the
"every difference" conclusion is conditional on this one uncomputed step. It is recorded, not
claimed away (§11 open item 3).

## 7. Where the cancel branch really is: off `Sigma` (join PHASE)

The parity rule `(e + m) mod 2` is the **`Sigma`** rule, which uses `Phi_-(T) = Phi_+(-T)` and the
tied scalars. There is a genuine cancel phase, and it is **not** `Sigma`. The Sigma leaf sec 7
identifies it: take `{nl = 0, N1 = 0}` (h77 sec 2, the second apsidal phase), where `r` is
perpendicular to `N'`. There the outer reflection formally sends `g_sigma` to `-g_{-sigma}`, so
`e.g_- = -e.g_+`, and a row of **G-degree** `-d` and weight `(e.g)^p` merges with sign
`(-1)^(p+d)`; for an odd prime `p` this is `(-1)^(1+d)`. Hence the radial row (`d = 0`) **cancels**,
`A_a` cancels for even `a`, and the order-six fifth pole cancels (`A(2n)^2 + C(2n)^2 = 0`); rows one
(`d = 3`) and two (`d = 1`) add. The parity here is the G-degree sign, not `(e + m) mod 2` — the
lemma's enumeration is the wrong one for the actual cancel case. Program:
`the_antisymmetric_phase_parity_is_the_g_degree_sign` checks the sign arithmetic (`(-1)^(p+d) =
(-1)^(1+d)` for odd `p`; radial `d=0` cancels, rows one/two add, `A_2` cancels). And `{nl = 0,
N1 = 0}` lies **outside** note 187 section 1 (`|nl| >= mu`), exactly as note 187 says ("this
argument does not control apsidal launches whose `|nl|` tends to zero"). So the cancel branch that
the lemma is about is a degenerate launch that note 187 explicitly excludes; on note 187's own
domain the tie doubles.

## 8. Degenerate launches kept (none opens the cancel branch on Sigma)

* **`N1 = 0`.** The order-six pole does not vanish: with `N1 = 0` the fifth-order pole coefficient
  is `n l N2/(4i)`, nonzero under `n l != 0`, `N2 != 0` (leaf
  [r3-k5-tie-n1-zero-order-six-audit](r3-k5-tie-n1-zero-order-six-audit.md)). The class law is
  structural, so it is unchanged; the pole is `8 A (n^2 - l^2)` in the doubling convention, and the
  order-six row doubles like the rest.
* **Wieferich primes.** They act only on the radial **scalar** `kappa_p e_1(t^p)`, present at
  difference exactly 5 or absent below `5 + p/l` (leaf
  [r3-k5-tie-radial-scalar-frobenius-join](r3-k5-tie-radial-scalar-frobenius-join.md),
  [r3-k5-tie-wieferich-per-prime-audit](r3-k5-tie-wieferich-per-prime-audit.md)). This changes
  whether the radial row is present, not its class: the radial function `B0^(j+1)(1/R)` is even on
  `Sigma` and doubles when nonzero (Sigma leaf sec 6). `N1 = 0` is the `c_+ - c_- = 0` case of the
  same scalar.
* **`nl -> 0` (`U_a`), `n^2 = l^2` (`U_b`), low-spin plunge (`U_c`), exact spin tracking, the
  distance floor.** All stay open as in H-ROUND3 k5 and h77. `(PF)` and the count need only joins
  M and NF, which hold at `l = 0`, `n = 0`, `N1 = 0` and a vectoried `n^2 = l^2` alike; the cancel
  phase of §7 is the only degenerate corner where the parity rule changes, and it is outside note
  187. `U_b` order ten, the near-coincident quadratics, the kick remainder and a certified `P_0`
  are other leaves and are not touched.

## 9. Consequences for note 187 and for the parent

**On note 187's own domain.** Every listed row doubles (`e = m`, `q = 1`). The sigma identity of
the Sigma leaf sec 6 reads `2 c1 R^2/G^3 + 2 c2 (a/R) d(R/G)/du + c3 a d(1/R)/(R du) = const`,
the single-quadratic comparison; the pole comparison
([r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md)) forces
`c1 = c2 = 0`, contradicted by note 181 sec 5 (`c1, c2` not both zero) given that at least one of
rows one and two occurs with a nonzero scalar. So **note 187 sections 3-4 runs on one quadratic
`G = F` with its listed scalars; it is not vacuous on `Sigma`.** The order-six fixed term has the
fifth-order pole `8 A (n^2 - l^2)`, nonzero on `Sigma` (`n l = 0` there, but the sum `8A(n^2-l^2)`
is what survives, and `(n^2 - l^2)^2 = (n^2+l^2)^2 >= mu^2` on `nl = 0`). The task's premise that
the order-six pole is tie-independent is **refuted** in the exact sense that the value
`8 A (n^2 - l^2)` holds only in the doubling convention; the cancelling convention gives
`16 i A n l = 0` on `Sigma`. But on `Sigma` the tie is the doubling one, so the pole survives.

**The two refutations carried.**

1. *The order-six pole is not tie-independent.* The cancelling value `16 i A n l` vanishes on
   `Sigma` because `n l = 0`; the surviving value `8 A (n^2 - l^2)` is the doubling value. Since
   `Sigma` doubles (§2, §3), the pole is `8 A (n^2 - l^2)`. Program:
   `the_order_six_pole_doubling_or_cancelling`, `the_order_six_difference_dies_on_sigma`. The
   n1-zero leaf shows it survives for `N1 = 0` too (`n l N2/(4i)`).
2. *No term of (2) above difference 6 in the notes' list, and no class-flip survivor among the
   computed mechanisms.* The notes' list stops at 6 (§4, a restatement of the truncation), the
   extra columns vanish (`b >= 1`, §5), the sources' own difference-7 row `R7c` has the same class
   (§5), and every odd-class term the sources compute a `B` factor for carries `B` and vanishes at
   the constant point (§6). So `S_next` is **void for the computed mechanisms**; note 187 does
   **not** need it. The one gap is the note-181 `Z_6` flips, whose `B` factor is not computed: a
   `Z_6` term that did not carry `B` would be a live odd-class term at difference 8, 9 or 10 and
   the requested survivor, so this conclusion is conditional on that unshown step (§6 and §11 open item 3).

**What the lemma settles for the parent.** The sign: `S_count` even, the cancel branch unrealized
for the computed mechanisms, note 187 keeps its argument. The honest obstruction *inside* the
cancel branch: were it realized, the only survivors the sources compute carry `B` and are
invisible at the constant point, so a repair of note 187 could not be made there; and the genuinely
realized cancel phase is `{nl = 0, N1 = 0}` (§7), outside note 187. The lemma does not supply the
`F_p` transfer of the pole comparison, the `A_a` exclusion, or the note-181 `Z_6` `B` factor
(other leaves), and it does not settle strict closure.

## 10. Joins made by reading, and sources

The seven named `sorry` of the program (`--sorries` lists exactly these), all reads:

* **NF** — the normal-form pairing of notes 74, 126, 129: `chi = delta^-1[(1 - M) H_1 + {Z_0,
  chi}]`, `f J = Z_0 + M H_1 - {Z_0, chi}`, one bracket per division, each `f B` bracket a
  real-time derivative. Gives `e = m`. Read, not re-derived.
* **M** — the mirror/reality on `Sigma`: `Phi_-(T) = Phi_+(-T)` for sign-carrying rows, `Phi_- =
  Phi_+` even for the radial and order-six rows. This is Sigma leaf sec 5.2 (the outer-arc
  reflection) with the tied scalars of sec 5.3, a read; it is *not* Sigma leaf Theorem 1 (the
  symmetric-state classification) and *not* its sec-6 GAP tie decision. Read, not redone.
* **RPAR** — the reality-parity principle (leaf r3-k5-tie-reality-parity-principle): `J` is `T`-even
  (Lemma R, hand proof) and `O(3)`-invariant, so a nonzero row has `kappa_-/kappa_+ = (-1)^(e+m)`
  (Corollary D, given join I, row independence). Read, not re-derived.
* **B4** — note 181 sec 4: the class-flipping mechanisms (inner `Z_2`, inner `Z_4`, outer `Z_4`)
  cancel a division, add a derivative and carry `B`. Read, not re-derived.
* **W** — the cost tables: note 126 (the outer field `B_0` has weight 3 in `s`), note 181 sec 4
  (flip costs 2 or 4), note 130 sec 1 (the difference table). Read, not re-derived.
* **VAN** — note 130 sec 1 with note 129 sec 3: the `b >= 1` columns vanish on evaluation. Read,
  not re-derived.
* **PHASE** — the antisymmetric phase of leaf r2-g6b-sigma-symmetric-set-classification sec 7 and
  leaf h77-degenerate-apsidal-cases sec 2: at `{nl = 0, N1 = 0}` `g_sigma -> -g_{-sigma}` and a row
  of G-degree `-d` merges with sign `(-1)^(p+d)`. Read, not re-derived.

The program's four "assumptions" (`--sorries` reports "resting 7 on sorry, 4 on assumptions")
are the `given` blocks of the symbolic checks: `a a = 1` with `b b = 1` (the class-sign
arithmetic, `a = (-1)^e`, `b = (-1)^m`); `n l = 0` (the Sigma condition); `z^2 = 2K`; and the
ordering in the inequality (2) check. The third is not free: note 181 sec 4 states "B, zero at the
radial-energy point `z^2 = 2K`", so it is part of the B4 read. None of the four is a `sorry`.

| Source | Status |
| --- | --- |
| Notes 126 sec 1-3, 129 sec 1-5, 7, 130 sec 1-4, 181 sec 2, 4, 187 sec 1-5 | **read** in full or in the sections cited |
| Note 127 (the row sums), note 74, note 122, note 124 | **read in part**; the `h`/`E` exponents are only quoted, and nothing rests on them |
| Sigma leaf r2-g6b-sigma-symmetric-set-classification (classification Theorems 1-3, sec 5.2-5.3, sec 6-7) | **read** (used through join M — the sec 5.2 mirror and the sec 5.3 scalar tie, both reads — and PHASE; its sec-6 *tie decision* is a separate GAP, not used here) |
| Leaves r3-k5-tie-single-convention-derivation, -reality-parity-principle, -n1-zero-order-six-audit, -cancel-branch-next-order, -a-a-b1-leading-scalars, -radial-scalar-frobenius-join, -wieferich-per-prime-audit, -pole-comparison-on-G-eq-F, h4-k5-tie-division-count-rederivation, r2-g6b-order-seven-row, h77-degenerate-apsidal-cases | **read** (statements and arguments) |
| H-README.md, H-ROUND2.md, H-ROUND3.md (k5), LEAF_B.md H/H6/H7 | **read** |
| Murray and Dermott; Arnold-Kozlov-Neishtadt; Herman; Silverman (1988) | **not read; not used** |

No claim rests on a paper that was only quoted. No float appears; every enumeration is exact
chemlean rationals. The one cross-leaf tension (the exact-model leaf reading the radial signed-time
scalar as imaginary) is about the scalar, not the class, and does not affect §2-§3.

## 11. What the program checks, what is a named sorry, what stays open

The program's `@theorem`s are finite arithmetic **models of the reads**, not proofs of the
mathematical claims: they encode `1 + (J-1) = J`, the small-range parities, the order-six split and
the (2) enumeration. Each mathematical step lives in a named read below. Checked by the program
(`uv run chemlean`, 23 theorems; `--sorries` lists exactly the seven reads):

* the class law `(PF)`, `q = 1`, and that the class is `(e+m) mod 2 = (e-m) mod 2`
  (`the_pair_factor_is_one_plus_q_times_the_class_sign`,
  `the_class_is_e_plus_m_and_equals_e_minus_m_mod_two`,
  `even_class_doubles_and_odd_class_cancels`);
* the normal-form count model: *given join NF*, `e = m = J` for `J = 1..20`, and hence no
  odd-class term among the listed rows
  (`the_normal_form_bracket_pairs_every_division_with_one_derivative`,
  `no_normal_form_term_has_odd_class`), that a class flip is one unpaired derivative or one
  unpaired division and either sends the pair factor `2 <-> 0`
  (`a_class_flip_needs_an_unpaired_derivative`);
* reality-parity: `kappa_-/kappa_+ = (-1)^(e+m)` with `kappa_- = kappa_+` forces even class, and an
  odd-class row contributes nothing (`reality_parity_forces_even_class_on_sigma`,
  `an_odd_class_row_contributes_nothing_on_sigma`);
* the order-six pole dichotomy and its vanishing on `Sigma`
  (`the_order_six_pole_doubling_or_cancelling`, `the_order_six_difference_dies_on_sigma`);
* a class-flipped term carries `B` and dies at `z^2 = 2K` (the arithmetic only; the fact that the
  flips carry `B` is join B4) (`a_class_flipped_term_carries_b_and_dies_at_the_constant_point`);
* the lower bound `2` of (2) and that (2) admits nothing above 6
  (`inequality_two_minimum_is_two`, `inequality_two_admits_nothing_above_six`);
* the `b >= 1` columns' differences and the difference-7 row `R7c`'s even class
  (`the_b_positive_columns_vanish`, `r7c_has_the_same_class_as_the_listed_rows`);
* the antisymmetric-phase parity sign and the flip-cost arithmetic
  (`the_antisymmetric_phase_parity_is_the_g_degree_sign`,
  `the_note_181_class_flip_costs_two_or_four`).

Named sorries (the seven reads): `NF`, `M`, `RPAR`, `B4`, `W`, `VAN`, `PHASE`.

Open, and not claimed: (1) strict closure — the reads are not re-derived against a source and
there is no second-agent check; (2) the `F_p` transfer of the pole comparison and the `A_a`
exclusion (other leaves); (3) the note-181 sec-4 `Z_6` mechanisms: whether any higher flip fails to
carry `B` — if one did, the cancel branch could have a live survivor at difference 8, 9 or 10, and
§6 and the top-line "every difference" would need revision (recorded as the residual, not claimed
away; it is the one step between this leaf and a strict closure of the "no survivor" headline);
(4) the degenerate sets `U_a`, `U_b` order ten, `U_c`, the near-coincident quadratics, exact spin
tracking and the distance floor.

## 12. Checks

```
uv run chemlean three_bodies/leaves/h4-k5-tie-cancel-branch-survivor.chem.py
  -> prints the summary line; "not finished (23 theorems; resting 7 on sorry, 4 on assumptions)"; exit 0
uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-cancel-branch-survivor.chem.py
  -> lists exactly VAN, NF, M, RPAR, B4, W, PHASE, one per theorem; exit 0
uv run ruff check three_bodies/leaves/h4-k5-tie-cancel-branch-survivor.chem.py       -> All checks passed!
uv run ruff format --check three_bodies/leaves/h4-k5-tie-cancel-branch-survivor.chem.py -> already formatted
```

The "4 on assumptions" are the `given` blocks of the symbolic checks, not sorries. A negative
control (a scratch copy with the class factor shifted by one) makes chemlean reject the class law,
so the checks are load-bearing. Full-repo checks (`ruff` on the repo, `pytest`, `--sorries` on
`general_theorem.chem.py`) belong to the final judge and were not run here. Only the two assigned
files were written; no round-1/2/3 leaf, note, chemlean, the main checkout or another worktree was
touched; nothing was committed.
