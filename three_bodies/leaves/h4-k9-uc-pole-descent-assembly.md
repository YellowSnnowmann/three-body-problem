# h4: assembling the pole descent on U_b

Leaf `h4-k9-uc-pole-descent-assembly` (serves k9-uc, kind new-math).
Program: [h4-k9-uc-pole-descent-assembly.chem.py](h4-k9-uc-pole-descent-assembly.chem.py)
(19 theorems, 3 named `sorry`, 6 on `given` examples; `uv run chemlean` says
"not finished (19 theorems; resting 3 on sorry, 6 on assumptions)").

**Status: reduced.** This leaf is the assembly. It does not prove the U_b exclusion. It fixes
what the descent needs at the top pole, states which of those pieces are proved elsewhere and
which are open, and it refutes one premise of the task. The top functional on U_b is the
order-ten single tide, `Q10 = -4 n^4 N1`, which is nonzero on all of U_b; the functional that
degenerates is the order-six pair `P+-`. The task's phrase "arcs on which Q10's coefficient
degenerates" therefore names an empty set. What remains is (a) the Groebner step of (R2), (b)
the pole bound on the rival rows, and (c) the sequential vanishing of the order-seven scalars.
Nothing here proves the orbit claim.

## Joins made by reading (no program checks them)

1. **Note 125** (read in full). Section 1: `F = sum s^j J_j`, `J_j` polynomials in
   `r,q,u,e,z` of degree `O(j+1)`, items (i) to (iii); section 3, the completion and
   integrality; section 5, removing a fixed power of `s`; section 6, the Groebner degree
   control and the final count `k = floor((C+1) l)+1`. **J-Rec** is my reading of section 1:
   the `J_j` carry no reciprocal of `q`; the adjoined reciprocals (`1/v_i`, `1/g`, and the h77
   ones) are extra coordinates for the nonvanishing conditions, not factors of `J_j`.
2. **Note 123** section 4 (not read here; quoted through note 125 section 1): a fixed rational
   polynomial `P` of degree `l` is `0` or at least `R^(-A1 l)`, with `A1` independent of `P`.
3. **Note 187** sections 2 and 4 (read through the r2/r3 siblings): the chart
   `Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`, `Y3 = n(1-u^2)+2lu`, `aT = u+u^3/3`, the weights
   `A = (N1-iN2)/2`, `C = (N1+iN2)/2`, the quadratics `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du`,
   `AD+JC = -nl/2`, and the characteristic-zero pole comparison with its persistence at
   selected primes. The phase convention of `A,C` is not checked by anyone (h77 join 3).
4. **h77** (read in full): Lemma 1 (`q = n^2-l^2` is `0` or at least `S^(-c)`), the
   definition `U_b = {n^2 = l^2, N2 = 0}`, and `n^2+l^2 = rho^2 >= mu` (condition (2) of
   note 186).
5. **r2-g6b-uniform-reciprocal-bound-descent** (read in full): Statement R, the toy of
   section 4, the corrected reading of Q1, and the classification (R2) as a condition (its
   section 5).
6. **r3-k9-uc-ub-order-ten-pole-not-in-span** (read in full): `F10`, its `R^-9` coefficient
   `-105 N1 n^4`, `Q10 = -4 n^4 N1` on U_b, and the four declared gaps.
7. **r3-k9-uc-ub-order-ten-row-J5** (read in full): the level identity `N(j)+4 = N(j+1)+1`,
   the rows `R7c` (pole 4) and `O7` (pole 5) at Delta 7, and the exact Laurent bound: the
   `b = 1, d = 1` rows have pole at most 8, shown at two points only.
8. **r2-g6b-order-seven-row** (read in full): Proposition 7, the arc-values table of
   section 4.3, and the moving-chart argument of section 4.2 that excludes the band
   `|n^2-l^2| >= mu s^theta` for every `theta < 2`, conditional on its join 6.
9. **r3-k9-uc-ub-order-eight-nine-rows** (header and sections 1 to 6 read): the order-nine
   logarithm claim, whose own status is "refutation not established"; nothing here uses it.
10. **r3-k9-uc-ub-v4-outer-bracket-rule** (header and section 1 read): V4 proved conditional
    on its reads R1 to R5.
11. **H-ROUND3.md** section k9, and **LEAF_B.md** sections H/H6/H7 (read): the reconciliation
    verdicts for k9.

Quoted only, nothing below rests on them beyond the named statement: notes 74, 126, 127, 128,
129, 130, 181, 186 (taken through notes 125, 187 and the leaves). No outside source. Every
number below is exact; there is no float run.

## 0. The lemma, stated exactly

Let `c > 0` be the exponent of Lemma 1 of h77 and `eta > 0`. Statement R of the r2 leaf is:

* **(R1)** there is no formal arc (algebraic power series in `t`, with `s = t^a`) satisfying
  the identities of note 125 section 1 (3) with `F = 0`, in which `q = n^2-l^2` has an order
  `gamma` in `[0, c+eta]` (`gamma = 0` the old nonvanishing case), the other coordinates
  bounded; and
* **(R2)** `eps kappa_w < 1` for `eps = c + eta`, in the sense of r2 section 3.

Then the descent of note 125 gives the contradiction with the sequence.

The task asks four things: extend the nonzero fixed functional from the constant U_b point to
every Laurent arc with `ord(n^2-l^2)` or `ord(N2)` at most `c`; compute `c` and the physical
`J_j` degree growth; verify (R2) for `q w' = s^(c+eta)`; and conclude R1/R2 for the U_b
descent, covering arcs on which Q10's coefficient degenerates. Sections 0.1 to 4 answer the
first three; sections 5 and 6 assemble the fourth, and section 3 shows the last clause is
empty. Section 0.1 fixes the two meanings of `c` the r2 leaf mixes.

### 0.1 The exponent units

Note 125 writes the launch radius `R = S` and `s = R^(-1/2)`. Lemma 1 of h77 gives
`|q| >= S^(-c_H)` for a fixed `c_H` that depends on the input height exponent `B`. In `s` units
this is `|q| >= s^(2 c_H)`. Write `eps := 2 c_H`. The program checks the conversion at `s = 1/2`
(`height_scaling_concrete`). Calling both `c_H` and `eps` "`c`" is the source of the
`eps = c+eta` line in r2 section 5; the substitution exponent in the physical chart is
`eps = 2 c_H`, and section 2 shows (R2) does not need a small value of it.

## 1. The physical `J_j` degree growth

Note 125 section 1 takes the `J_j` as polynomials in `r,q,u,e,z` with rational coefficients and
degree `O(j+1)`. This leaf does not need the constant in `O(j+1)`: sections 2 and 3 use only
that the degree is `O(j+1)`, hence `deg J_j <= D (j+1)` for one fixed `D`.

The point that matters is what the `J_j` are **not** functions of (join 1, **J-Rec**): they are
polynomials in the bounded coordinates `r,q,u,e,z`, and not in the adjoined reciprocals
(`1/v_i`, `1/g`, `1/nl`, `1/(n^2-l^2)`, `1/Q10`). Those reciprocals are extra coordinates
adjoined for the nonvanishing conditions at the constant point of an arc (note 125 section 1,
note 187 section 2). Whether the adjoined reciprocal of `q` sits **inside** the series is the
exact question the r2 leaf isolates (its join 2); J-Rec is the reading that it does not.

## 2. (R2): the rescaled chart (reduced to its Groebner step)

Let `q = n^2-l^2` and `w = 1/q`, with `|q| >= s^eps` on the sequence. Put `w' = s^eps w`. Then
`q w' = s^eps` and `|w'| <= 1` (`rescaled_coordinate_is_bounded`). The adjoined coordinate `w'`
is bounded, as are `q` (since `|n|,|l| <= 1`) and all the original coordinates on the compact
family. In the ring `A_0' = A_0[w'] / (q w' - s^eps)`:

* **Item (i) of note 125.** The tail `sum_(j>k) |s^j J_j|` is at most `s^k` at the sequence:
  `|J_j| <= C_j` because every coordinate is bounded, so `s^j |J_j| <= C_j s^j <= s^k` for
  small `s`. There is **no** `s^(-eps D j)` loss, because `J_j` has no `w'` dependence (J-Rec).
* **Item (ii) of note 125.** `w'` is integral over `k[[s]]` (it is bounded). The arcs with
  `q -> 0` are now points of `Spec A_0'` over `s = 0`, at `w'` of order `eps - gamma`. That is
  the point of the substitution: they are no longer at infinity.
* **Item (iii) of note 125 (the Groebner step).** In a total-degree-first monomial order the
  two terms of `q w' - s^eps` have total degrees `2` and `eps`. The leading term is the one of
  larger total degree; reducing it replaces it by the other, which has smaller total degree, so
  no division raises the total degree. Every Groebner reduction therefore does not increase the
  total degree, and the remainder at step `j` has degree at most `l + C_1 k`, with `C_1` the
  constant of note 125 section 6, independent of `eps`. The dimension count is unchanged:
  remainders span `O((l+C_1 k)^(d0-2))` and `k = floor((C+1) l)+1` still gives `o(l^(d0-1))`
  conditions against `l^(d0)` unknowns.

Therefore `eps kappa_w < 1` is **not** the right condition in this chart: the size exponent of
`w'` is zero, and the degree growth enters only the constant `C_1`. (R2) holds for every
`c_H > 0`, and the r2 leaf's (R2) is a condition only in the case where the reciprocal is
**inside** the series.

**Where this is a reduction, not a proof.** Item (iii) is a hand join, not a machine check, and
it is the exact point the r2 leaf left open (its sections 3 and 5: "I did not write out the
Groebner step for the new relation"). The program states it as the named `sorry`
`the_rescaled_groebner_degree_does_not_grow`. It rests on J-Rec: if a reader rejects J-Rec, the
lemma is false in this form and the toy of r2 section 4 is a counterexample to (R2) as an
abstract principle. The toy with `a = 2` is checked in the program
(`toy_tie_for_reciprocal`): `s = 1/2`, `y = s^2`, `w = 1/y`, `F = y - s^2 = 0`, `s^2 w = 1`,
so `eps * gamma = 2 * (1/2) = 1` and the net exponent is zero. By J-Rec this is not the
physical case.

## 3. U_b: the order-six functional dies, Q10 does not (proved)

On `U_b = {n^2 = l^2, N2 = 0}` we have `A = C = N1/2` and `w = n+il = n(1+-i)`.

* **Order six.** Note 187 section 4 writes the fifth-order pole pair as
  `P+ = (n^2-l^2) N1 + 2nl N2`, `P- = (n^2-l^2) N1 - 2nl N2`. Both vanish on U_b
  (`order_six_pair_vanishes_on_u_b`). This is the degeneration h77 section 2 and r2
  Proposition B describe; the order-six pole comparison gives nothing.
* **Order ten.** The order-ten single tide has function
  `F10 = [9R^4 - 90 Y3^2 R^2 + 105 Y3^4]/(64 R^9)`. On U_b, with `Y+- = n(1-u^2) +- 2nu`, the
  program checks
  `32 (F10(u) + F10(-u)) R^9 = (9 - 90n^2 + 105n^4)R^4 + 1680 n^4 (R-1)(R-2)^2`
  (`order_ten_function_on_u_b`). At `R = 0` the last factor is `-4`, so the `R^-9` coefficient is
  `1680(-4)/64 = -105` times `N1 n^4`, i.e. `Q10 = -4 n^4 N1` in the r2/r3 normalisation
  (`order_ten_leading_coefficient`). This matches the J5 leaf's `R^-9` coefficient
  `105 c M_(p+4) n^4 N1` up to the fixed scalar.
* **Nonzero.** On U_b, `n^2 = rho^2/2 >= mu/2` and `N1^2 = 1-n^2 >= 1/2`. So
  `(4 n^4 N1)^2 = 16 n^8 N1^2 >= mu^4/2` (`q10_bound_squared`) and in particular `Q10 != 0`
  (`q10_is_nonzero_on_u_b`). The fixed scalar is
  `M_(p+4) = m1(-m2/m)^(p+4) + m2(m1/m)^(p+4)` over the rationals. Since `p+4` is odd and `p+3`
  is even, `M_(p+4) = m1 m2 m^(-(p+4)) (m1^(p+3) - m2^(p+3))`, nonzero for `m1 != m2`. Mod `p`
  it is `alpha gamma (alpha^2-gamma^2)(alpha^2+gamma^2)`; the program gives the example
  `alpha = 3/5, gamma = 2/5` (`mass_moment_nonzero_example`).

**Refutation of the task's premise.** There is no point of U_b at which Q10's coefficient
vanishes. The vanishing functional is the order-six pair `P+-`, not Q10. So the requested case
"arcs on which Q10's coefficient degenerates" is empty on U_b. The phrase has content only if
it means the *total* `R^-9` coefficient (Q10 plus all other rows), which is section 5. The J5
leaf supports this: the `b = 1, d = 1` rows, which the order-ten-pole leaf feared, have pole at
most 8, one below Q10's 9 (`double_tide_pole_below_ten`). So the rival of Q10 is a
lower-order pole, not a cancellation.

## 4. Extending the functional to every Laurent arc (proved, on the pointwise comparison)

Let an arc satisfy the descent identities and `F = 0`, with `ord(n^2-l^2) <= eps` and
`ord(N2) <= eps`. Its constant point (the value at `t = 0`) has `q = 0` and `N2 = 0`, so it
lies in U_b; `rho^2` is continuous and `>= mu` on the family, so `n^2 = rho^2/2 >= mu/2` and
`N1^2 >= 1/2` there. The substitution of section 2 makes the arc a point of `Spec A_0'` over
`s = 0`; its constant point is a U_b point.

The pole comparison of note 187 section 4 is **characteristic zero**: it writes `F = 0` as one
function identity in `u` at the constant point and compares the top Laurent coefficient at a
critical point. At a U_b point the order-six pole pair `P+-` vanishes, but the quadratics `G`
and `F` still have distinct zeros: `AD+JC = -nl/2 = -+n^2/2 != 0` (note 187 section 2), and
`G(+-i) != 0` (read from the r3 order-eight-nine leaf section 6.2, not re-derived here). The
order-ten argument uses the common critical points `u = +-i`, not the quadratic zeros. The top
coefficient at `u = +-i` is `Q10` times the fixed scalar `-(105/4) c M_(p+4)`. It is nonzero
by section 3.

Hence, **given** that no rival row reaches `R^-9` at the same point (section 5), the identity
`F = 0` is impossible at every constant point with `q(0) = N2(0) = 0`. That is (R1) on the
arcs in question. The extension of the functional from the constant point to the arc is
automatic: `Q10(t)` is continuous and `Q10(0) != 0`, so there is no `t` near `0` at which the
coefficient degenerates. No separate "next functional after Q10 degenerates" is needed.

Two remarks on why this is a reduction and not a proof.

* The pointwise statement is exactly the content of the order-ten-pole leaf, whose gaps are
  open beyond the two-point Laurent bound. Section 5 states them as named `sorry`.
* The characteristic-zero reading is a reading of note 187 section 4. The p-adic level
  bookkeeping of r3 must still be used for the *finite-order* route (section 6); it is not
  needed for the existence of an arc, because the contradiction is at `t = 0`.

## 5. The two rate regimes: the band and the residual

The U_b case splits by how fast `n^2 - l^2 -> 0`. The two regimes need different tools, and the
assembly should not conflate them.

**The band (polynomial rate).** Fix `mu > 0` and `0 <= theta < 2`, and strengthen h77
Proposition B by
`|n^2 - l^2| >= mu s^theta` (equivalently `>= mu S^(-theta/2)`). On such a sequence
`n^2-l^2 = s^theta / q(t)` with `q` analytic. Below t-order `kappa_0 < 2l`, r2 Proposition 7
(its section 5, conditional on its join 6, the moving-chart assembly) shows that the order-six
`D` row is the only row of difference `< 8` with pole 5 at the moving collision; its `x^-5`
coefficient is `D A0 E'_(kappa_0)` times a nonzero value, so it must vanish, forcing
`E'_(kappa_0) = 0`. This contradicts `E' = s^theta/q(t) != 0`. So the band is excluded for every
`theta < 2` (`band_to_residual_exponent` records the exponent arithmetic). This is a conditional
result: it rests on the r2 order-seven-row joins 1 to 7 and its sorries S1 to S4.

**The residual (subpower rate).** What the band leaves is
`U_b' = { N2 -> 0, n^2 - l^2 = o(S^(-1+eps)) for every eps > 0 }`, i.e. `n^2-l^2` vanishes
faster than any fixed power `S^(-theta/2)`, `theta < 2`. On a sequence in `U_b'` the order-six
arc variation `D E'(t)(X^2-Yh^2) R^-5` is not identically zero, so the moving-chart route of
r2 Proposition 7 does not directly apply; here the order-ten pole comparison of sections 3 and
4 is the route, and it needs the level filtration of section 6.

## 6. The finite Laurent filtration: what it does and does not do

The parent strategy says to force the `O7` and `R7c` scalars to vanish one by one before using
the order-ten row. Here is what that step is, with the current status of each piece.

* `N(j) = 2p+6+3j`, so `N(j)+4 = N(j+1)+1`: the order-ten single tide is one level below the
  order-seven equation at index `j+1` (`level_shift_order_ten`).
* At Delta 7 there are two rows: `R7c` with pole 4 (r2 section 4.4) and `O7` with pole 5
  (the J5 leaf section 7, the missed octupole row). The poles order them: `9 > 5 > 4`
  (`pole_order_ordering`).
* On an **exact** U_b arc (`q = n^2-l^2` identically zero), the order-six `D` row is purely
  radial: its non-radial part is `D E'(t)(X^2-Yh^2)R^-5` with `E' = 0`, so its pole-5 arc
  variation vanishes at every t-order (r2 sections 3 and 5.1; the J5 leaf section 7 concurs).
  Then the `R^-5` coefficient at the constant point is `O7` alone, and the `R^-4` coefficient is
  `R7c` alone. Their scalars are forced to vanish, one by one, as consistency conditions. This
  is a genuine discharge of the first stage of `the_level_j_plus_one_vanishes_first` on the
  exact U_b arc, given the row enumeration and `O7`'s pole-5 existence (both read).
* The r2 order-seven-row leaf reaches the same conclusion for the band by its section 5: the
  `x^-5` comparison forces `E'_l = 0`, and the `x^-4` comparison forces `c7/p = 0` mod p. The
  J5 leaf states the sequential vanishing as its sorry
  `the_level_j_plus_one_vanishes_first`, and notes that the independence of the `O7` and `R7c`
  functions is "not checked". This leaf carries that as its own named `sorry`
  `the_order_seven_scalars_vanish_one_by_one`.
* On a sequence **approaching** U_b (`q` not identically zero), at `t`-order `ord(q)` the
  order-six `D` row's arc variation has pole 5 and competes with `O7`. The forcing then needs
  `O7` to be independent of that variation, which is not shown. In the band this is bypassed by
  the moving-chart argument of r2 Proposition 7; on the residual `U_b'` it is the open part of
  the filtration.

Crucially, none of section 6 is needed for (R1) of section 4: the existence of an arc is
refuted at `t = 0` by the characteristic-zero comparison, whatever the finite-order level
bookkeeping says. The level bookkeeping is needed only for the *finite-order test* on rational
launches, which is the route the parent strategy calls "the old Q10 route".

## 7. What is left, as named `sorry`

The program's `--sorries` lists exactly these three.

1. **`the_rescaled_groebner_degree_does_not_grow`** (section 2). (R2): the Groebner reduction
   by `q w' - s^eps` does not raise total degree, so the note-125 dimension count is unchanged.
   It rests on J-Rec (the `J_j` carry no reciprocal of `q`) and the leading-term comparison
   `deg(q w') = 2` versus `deg(s^eps) = eps`. Hand join; the r2 leaf left it as a condition.
2. **`the_rival_rows_have_pole_at_most_eight`** (sections 3 and 4). Every rival row of the top
   equation at Delta `<= 10` has pole order at most 8 at `u = +-i`: the `b = 1, d = 1` fixed
   rows of the order-six tide (the J5 leaf section 8, shown at two U_b/generic points only, its
   own sorry `the_variation_rows_cancel_at_every_point`), the `a > 0` rows of note 129
   section 7 (the J5 leaf section 9 sorry `rows_with_a_positive_are_not_treated`), and the arc
   variations of the lower rows (the J5 leaf section 9 sorry
   `arc_variations_of_lower_rows_add_no_pole_nine`). Given these, Q10's `R^-9` pole is
   unmatched and (R1) holds on the residual `U_b'`.
3. **`the_order_seven_scalars_vanish_one_by_one`** (section 6). The level `j+1` vanishing: on an
   exact U_b arc `O7` (pole 5) and `R7c` (pole 4) are isolated by pole order, but their
   independence, and the competition with the order-six arc variation on a sequence approaching
   U_b, are not shown.

Imported dependencies, not re-proved here: V4 (proved conditional on reads R1 to R5 in the V4
leaf); r2 Proposition 7 and its joins 1 to 7 (the band); the J5 leaf's row derivation and its
four sorries; the order-nine logarithm claim of the order-eight-nine leaf (its own status is
"refutation not established", so this leaf does not use it).

## 8. What this changes for the parent

* The r2 leaf's (R2) should not be carried as an `eps kappa_w < 1` condition in the physical
  chart. (R2) is reduced there to its Groebner step, and the rescaling `w -> w'` is enough once
  J-Rec holds. This removes one declared obstruction (leaving the Groebner step as the only
  residue).
* Q10 is nondegenerate on U_b, and its nearest rival has pole at most 8. The phrase "arcs on
  which Q10's coefficient degenerates" should be replaced by "the rival-row pole bound and the
  order-seven sequential vanishing". The first is a two-point Laurent computation plus an
  enumeration; the second is a finite-order obligation, not a step of (R1).
* The U_b case of H is still open. This leaf does not close it. It reduces it to the three
  named `sorry` steps above and separates the band (r2 Proposition 7) from the residual
  (order-ten pole plus filtration).

## 9. What is not claimed

* No proof that the order-ten comparison succeeds at every residual `U_b'` point; the `a > 0`
  rows and the arc variations are not pole-counted, and the `b = 1, d = 1` bound is at two
  points. That is the second `sorry`.
* No claim that the finite-order level filtration holds; it is the third `sorry`.
* No claim that the order-nine logarithm obstruction is true or false; its own leaf says it is
  not established, and nothing here uses it.
* No numerical value of `c_H`, of the `J_j` degree constant `D`, or of the height constant
  `A1`: note 123 section 4 gives their existence only, and (R2) does not need them.
* No orbit statement. The whole U_b exclusion remains conditional on the pole comparison, which
  is the k9 core's subject.

## 10. Checks

```
$ uv run chemlean three_bodies/leaves/h4-k9-uc-pole-descent-assembly.chem.py
U_b: order-six P+- = 0, order-ten Q10 = -4 n^4 N1 != 0, |Q10|^2 >= mu^4/2
rivals: b=1,d=1 pole<=8 (two points), a>0 and arc variations open
rescaled w' = s^eps w is bounded by 1; (R2) reduced to its Groebner step
open: Groebner degree step; rival-row pole bound; order-seven sequential vanishing
three_bodies/leaves/h4-k9-uc-pole-descent-assembly.chem.py: not finished (19 theorems; resting 3 on sorry, 6 on assumptions)

$ uv run chemlean --sorries three_bodies/leaves/h4-k9-uc-pole-descent-assembly.chem.py
  ...:209: theorem 'the_rescaled_groebner_degree_does_not_grow'
    to show: (R2): the Groebner reduction by q w' - s^eps does not raise total degree, so the
    note-125 dimension count is unchanged.
  ...:224: theorem 'the_rival_rows_have_pole_at_most_eight'
    to show: the b = 1, d = 1 Laurent bound pole <= 8 is proved at two points only; the a > 0
    rows and the arc variations are not pole-counted at all.
  ...:239: theorem 'the_order_seven_scalars_vanish_one_by_one'
    to show: the level j+1 vanishing: O7 (pole 5) and R7c (pole 4) are isolated by pole order
    on an exact U_b arc, but their independence, and the competition with the order-six arc
    variation on a sequence approaching U_b, are not shown.
```

`--sorries` lists exactly these three theorems and nothing else.

The 6 "assumptions" are the `given` blocks of the `show` theorems (the U_b values, the height
conversion, the band exponent). No float run anywhere. I did not run ruff, pytest, or
`--sorries` on `general_theorem.chem.py`; those belong to the final judge. No other file was
edited.
