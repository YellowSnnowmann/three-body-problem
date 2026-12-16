# r2-g6-r. Note 179 section 5 (descent) and the transfer to note 178

Serves node R of `LEAF_B.md` (gap g6-r). Kind: reduction. Files: this note and
`r2-g6-r-note179-sec5-descent-and-transfer-to-178.totum.py`.

## Status

**proved-conditional.** The transfer (Theorem T below) is shown from three
named hypotheses, FL-eq, SP and G131. None of them is shown here.
Section 5 of note 179 is correct as a sketch, with five repairs (section 2).
The one real gap in the transfer is the passage from rational inputs to
bounded-degree algebraic inputs in the descent. I close it by hand in section 5,
modulo note 123, which I did not read.

## Joins by reading, and sources

Joins that no program checks:

* J1. Note 178's proof is the six steps T1 to T6 of section 3. That list is my
  reading of 178 and 132 section 3, not a quotation.
* J2. FL-eq (section 1) is what the descent of 125, 126, 177, 179 proves. I
  take it as the reading of "the first-leg test of 179", because 179 does not
  state its own conclusion. It says only that eccentric launches "admit the
  first-leg test".
* J3. The rational-to-algebraic extension (section 5) is by hand, from the
  statement of (4) in note 125 section 1.
* J4. Notes 131 section 1 and 132 section 1 are hand arguments (G131, SP).

| Source | Status |
| --- | --- |
| note 179, all five sections | read in full. Sections 3 and 4 were **not** audited line by line here; the sibling leaf `r2-g6-r-note179-sec3-4-constant-point-powers` (proved-conditional) audits them, and I did not re-check it. Sections 1 and 2 are audited in the sibling leaf `r2-g6-r-note179-sec1-2-two-residues`, which is proved-conditional. |
| note 178 | read in full |
| note 132 | read in full |
| note 177 | read in full |
| note 126 | read in full (section 4 closely) |
| note 125 | sections 1 to 3 read. Sections 4 and 5 skimmed. The descent is used as quoted by 126 and 177. |
| note 128 | opening, section 1 and the start of section 2 read |
| note 131 | read in full |
| note 122 | sections 1, 3 (the error bound (4)) and 4 read. The drift proof was not re-read. |
| note 41 | used only as quoted in 132, 178 and r2 |
| note 123 | **not read.** Used only as quoted in 125 section 1 and 131 section 3. |
| Sutherland, Hasse, torsion, Chebotarev | used only inside note 179 section 1. Statements read in the sibling leaf, proofs unread. |
| `r2-hypotheses-at-later-crossings` | read. I take its checks (its sections 1 to 4) as given. |

Float runs: none. Every identity in the program is exact.

## 1. The two statements

Units as in note 122: `n, f, m, K = m + c` (total mass), `G = 1`. Normalized
launch variables `q, u, e, z`, radius `R` in the normalization with `lambda = 1`.
Write `A = r(u.u + 1)/2`, `D = q.u`, `w = e.z`, `s = R^(-1/2)`, `V = s z`.

**FL-eq (the first-leg interface).** Fix positive rationals `m1 = m2 = mu` and
`c`, a comparison floor, a spin slack, `eta > 0`, `B > 0` and a degree bound `D'`.
An *admissible state at radius R* is a point `(q, u, e, z)` of `R^3` with:

* all coordinates in one real number field of degree at most `D'`, with all
  conjugates and all clearing denominators at most `R^B`;
* `e.e = 1`, `r = |q|` at least the comparison floor, spin slack
  `n |q ^ u| >= sqrt(2 n^2 m d) + eta`;
* the velocity box `sqrt K <= w <= sqrt(3K)`, `|e ^ z|^2 <= K/8`;
* `(r - A)^2 + D^2 >= eta`;
* the exact normalized energy identity `n(A - m) + r s^2 (f z.z/2 - c sum m_i v_i) = 0`.

FL-eq says: there are an order `p` and `R0` such that every admissible state at
every `R >= R0` has `|F_<(p+1)| > 2 error_p`, the clock inequality of note 125
section 1, with `error_p` the bound (4) of note 122. This is the same
conclusion that 125, 126 and 177 reach for unequal masses.

This is stated with a *fixed* `eta`. Note 126 section 4 and note 179 allow
`eta = R^(-alpha)`. A fixed `eta` is the special case, so the subpower
argument of 126 section 4 is not needed in the transfer. See 2.1.

**Theorem T (transfer).** Assume FL-eq, SP and G131 (sections 3 and 4). Take
an exact start with `E < 0` algebraic, `L` an algebraic vector, no hit, positive
masses with the limiting binary pair of **equal** mass, a zero-speed departure
(`R' > 0` from some time on, `R -> infinity`, `R' -> 0`) and `e_inf > 0`.
Then for all `H > 0` and `D >= 1` there are `C > 1` and `R0` such that at every
integer `R >= R0` the six-component record `X(R)` of note 178 has maximum-norm
distance `> R^(-C)` from every real algebraic six-tuple of entry degrees at most
`D` and heights at most `R^H`. The same holds for real algebraic `R` of degree
at most `D` and height at most `R^H`. `C` depends on
`(e_inf, H, D, masses, E, L, d)` and not on `R`.

## 2. Audit of note 179 section 5

Section 5 has five sentences. I check each.

| Sentence of 179 section 5 | Verdict |
| --- | --- |
| "Use note 126 section 4 with only the eccentricity reciprocal allowed to grow by a subpower." | Correct. In 126 section 4 three reciprocals may grow: `m1 - m2`, the eccentricity quantity, and the projection (2). Equal masses drop the first. Note 177 deletes the third. See 2.1. |
| "Add the inverses from note 177 except the mass difference, and the inverse of 4K - m." | Correct, with repair R1: `4K - m` is a fixed positive rational, so there is nothing to adjoin. See 2.2. |
| "For 3K - w^2 on the real sequence of failures, leading energy gives z^2 -> 2K, so eventually 3K - w^2 >= K/2. Adjoin its bounded reciprocal as well." | Correct, with repair R2: the step needs `w^2 <= z^2`, which is Cauchy-Schwarz with `e.e = 1`. See 2.3. |
| "Thus all the nonvanishing requirements in section 2 hold on the arcs produced by the descent." | Correct once R3 is done: the list of requirements must be written out. See 2.4. |
| "The equality of the two masses is a polynomial identity on the sequence, hence also on the arc. This proves the proposed first-leg result." | Correct but trivial for fixed masses (R4). The last clause is true only given sections 1 to 4 and the arithmetic input (R5). |

### 2.1 What is adjoined, and what grows

The descent of 125 adjoins a reciprocal of a polynomial as a new coordinate
whose size enters the height count (4). Note 126 section 4 allows these
reciprocals to grow like `s^(-o(1))`. For the transfer on a zero-speed
departure none grows: `(r-A)^2 + D^2 >= eta` is a fixed positive bound,
and the masses are fixed. The power-of-`R` version is needed only for
families in which the eccentricity tends to zero. That is the circular limit,
which is another leaf (r6).

### 2.2 R1. `4K - m` is not a hypothesis

In note 122 section 1, `K = m + c` is the total mass. So `4K - m = 3m + 4c > 0`
for all positive masses. Note 179 section 3 uses `4K - m != 0` to exclude
`xi^2 = 1`. That exclusion is automatic: at `xi^2 = 1` the equation (3) of
179 reads `(3/4) m = 3K`, i.e. `m = 4K > m`. Program:
`four_K_minus_m_is_a_positive_constant`,
`S_at_plus_minus_one_cannot_meet_the_radial_equation`.

### 2.3 R2. `3K - w^2 >= K/2` and why

On a failure sequence, for each fixed `k`, `F_<k = O(s^k)` (note 125 (2)).
The leading term of `J` is `s^2 (z.z/2 - K)`, so `z.z = 2K + O(s)`. Since
`e.e = 1`, the Lagrange identity gives `z.z - w^2 = |e ^ z|^2 >= 0`, so
`w^2 <= z.z`. Eventually `z.z <= 5K/2`, hence `3K - w^2 >= K/2`. This is exact
and is in the program (`cauchy_schwarz_for_the_unit_axis_e`,
`three_K_minus_w_squared_is_at_least_K_over_two_when_z_squared_is_near_2K`).
179's sentence says "using the latter only where the transverse argument of
note 128 applies. In that case one can instead use `z^2 = 2K`...". That
sentence is garbled. It is true that 128 (2) needs `(3K - w^2)(2K - w^2) != 0`.
The case `2K - w^2 != 0` at zero is 128's, with masses allowed equal (128 line 4).
The case `2K - w^2 = 0` is the radial case that 179 section 2 treats.

### 2.4 R3. The list of nonvanishing quantities, with their bounds on real data

| Quantity (where used) | Bound on real admissible data |
| --- | --- |
| `r` (unit on arcs; 177 section 1) | `r >= d`, the floor |
| `h+ h-  = ((r-A)^2 + D^2)/4` (177 (1), 179 (1)) | `>= eta/4`. Program: `h_plus_h_minus_is_a_quarter_of_the_eccentricity_square` |
| `w` | `w >= sqrt K` (box) |
| `K + w^2` | `>= 2K` |
| `det Gram(q,u) = |q ^ u|^2` | positive: spin slack |
| `3K - w^2` | `>= K/2` eventually on the failure sequence (R2) |
| `2K - w^2` | not adjoined: its vanishing is a case split, see 2.3 |
| `4K - m`, `m`, `c`, `K`, `f`, `A` | fixed positive constants (`A -> m`) |
| `m1 - m2` | not adjoined. It is `0`. |

Every row is bounded away from zero on the real sequence, so every adjoined
reciprocal is a bounded coordinate. This is what the height count (4) of 125
needs. The Gram row is the "squared spin per unit reduced mass" of 177
section 5.

R4. For fixed masses `m1 = m2` is true at every point of every arc, so the
sentence about a polynomial identity says nothing. It matters only for the
variable-mass version of 126 section 4, which 179 itself excludes.

R5. The sentence "This proves the proposed first-leg result" is conditional
on 179 sections 3 and 4 (not audited here), on 128 (for the transverse case)
and on the rational-to-algebraic extension (section 5 below). 179's last
paragraph itself says no bound on later visits is obtained.

## 3. Proof of Theorem T

Setting. `r2-hypotheses-at-later-crossings` (r2) gives, for `R >= R_e`:
(i) one fixed tail pair, `R` strictly increasing, each integer `R` crossed once;
(ii) `|A_vec|/m >= e_inf/2`, i.e. condition (2) of 178 with `eta = e_inf/2`
(here `A_vec` is the Laplace-Runge-Lenz vector of r2, not the scalar `A = r(u.u+1)/2` of
section 1, which tends to `m`);
(iii) `M = infinity >= R^C` for every `C`;
(iv) `v^2 <= 4/R`, `w = sqrt(R) v -> sqrt(2K)`, scaled transverse speed `-> 0`;
(v) floor `d`, bounded `|Y x V|`, inner spin slack for a smaller rational floor
(that is SP, the compactness argument of 132 section 1).

**The relabelling.** Let `t_R` be the time at which `R(t) = R`, `R` an integer
`>= R0 >= R_e`. Regard the state at `t_R` as the initial state of a new orbit.
It is a *first leg* in the sense of 125 if, and only if, three things hold.

* **(Rel1) It is outward forever.** By (i) `R' > 0` on `[t_R, infinity)`.
  So the new orbit has no turn and (by the zero-speed hypothesis) no
  positive-speed escape. Both alternatives of the first-leg test are
  contradicted by the true future. That is how the test is used.
* **(Rel2) It lies in the admissible family.** Spin slack, velocity box,
  floor, eccentricity, exact normalized energy: by (ii) to (v).
  The velocity box is `sqrt K <= w <= sqrt(3K)` and `|e ^ z|^2 <= K/8`:
  both hold for large `R` by (iv).
* **(Rel3) The integrals are the original ones.** `E` and `L` are conserved,
  so the reconstruction of 178 uses the same `E` and `L` at every crossing.
* **(Rel4) The future is the true future.** The flow is autonomous. The
  first-leg test concerns only the forward orbit of the state it is given.
  No hypothesis on the past is used. This is why "later crossing" costs nothing
  beyond (Rel2).

There is no assumption of an "inner phase", of closeness to a previous
return, or of rational data at `t_R`. Rationality entered only through `E` and
`L` being algebraic, and it entered in 178's reconstruction and not in the test.

**The steps of 178, with the one that changes.**

* **T1. Reconstruct the algebraic state.** Given an algebraic six-tuple
  `X'` (degree `<= D`, height `<= R^H`), 178 solves `V` from `L` and `E`
  (clipping in `a`), with the frame `e = third axis`. Pure algebra. Masses enter
  through `n, f, m, c, b_i = (m2/m, -m1/m)`, never through `1/(m1 - m2)`.
  **Inherited unchanged for equal masses.**
* **T2. Margins persist.** If `|X' - X| <= R^(-C)`, `C >= 3`, then the true
  radicand is at least `K/R` (note 132 (3), 41) and the reconstruction has
  `O(R sqrt(eps))` error in `sqrt(R) V`. **Inherited.** Uses SP for the margins.
* **T3. Arithmetic lower bound (4).** For each nonzero rational polynomial
  `P` of degree `l` in the coordinates, `P = 0` or `|P| >= s^(C0 l)`, with `C0`
  depending on `D, H`, the integrals, and the masses, not on `C`.
  **Inherited**, and it is the piece extended in section 5.
* **T4. First-leg test on `X'`. REPLACED.** 178 applies note 177
  (`|m1 - m2| >= R^(-alpha)`). Here FL-eq applies instead, with `B = B(H, D)`,
  giving `p` and `R0` with `|J_p(X')| > 2 error_p`. This is the only step that
  touches the mass hypothesis.
* **T5. Compare.** `J_p` is polynomial in the bounded normalized variables.
  Its value on `X` differs from that on `X'` by `O_p(R^(1-C))`. The bound
  `error_p` is the same: it depends on `p`, masses, energy, comparison floor
  and radius only (note 122 (4), read; 132 section 3). Take `C > p + 3`. The
  program checks that `1 - C < -(p-2)/2` for all `p` in `5..400`,
  `C` in `p+4..p+40`. Since `error_p >= c0 R^(-(p-2)/2)`, the true gap
  exceeds `error_p/2 > 0`.
* **T6. Dichotomy. Inherited.** Note 131 section 1 (G131): a positive gap
  `g` gives a permanent fast escape, or a turn at normalized radius at most
  `6K/g = O(R^((p-2)/2))`. Both contradict (Rel1).

The order is **p first, then C**. `p` depends on `H, D` through `B`, on the
masses, `E, L, d, eta`; `C0` of T3 does too; `C > p + 4` is chosen after both.
There is no circularity because the reconstruction's heights come from `X'`
and not from `C`. This is the observation of note 132 section 2.

Hence T. The dependency on `H` and `D` is through `p`, as r2 flagged (S3).

## 4. Which hypotheses of 178 are replaced, inherited, or new

| Hypothesis of 178 | In the transfer |
| --- | --- |
| negative algebraic `E`, algebraic `L`, positive rational masses, `G = 1` | inherited. `E` lies in a multiquadratic field of degree `<= 8` (r2). `L` vector rational, `|L|` a square root of a rational. |
| future distance floor | inherited, as NOHIT (r2 section 4, J3 of r2) |
| "visits with an unequal inner pair" | **replaced** by: the limiting binary pair has `m1 = m2`. For the tail pair this is a fixed property by (i). Third mass `c` arbitrary, including `c = m1`. |
| "Apply the descent using note 177" | **replaced** by FL-eq (T4) |
| `R >= R0`, `M >= R^C` | inherited. `M = infinity` on a zero-speed departure. |
| `eta` condition on the eccentricity vector | inherited, `eta = e_inf/2` (r2 section 3) |
| frame, pole, clipping, six components | inherited |
| 126 projection condition (2) | **dropped**: 177 deletes it and 179 says "no restriction on direction" |
| 126 `|m1-m2| >= R^(-alpha)` | **dropped**: `0` mass difference |
| fixed `eta` instead of `R^(-alpha)` | **stronger** than needed (special case of FL-eq) |
| algebraic (not rational) inputs of bounded degree | **new at the interface**, section 5 |
| `E` irrational, so `lambda = -2E/n` and the normalized radius `lambda R` algebraic | **new at the interface**, same section |

The eccentricity forms agree. By `A -> m` on the tail, `m times the
eccentricity vector` equals `(A - m) q/r - C0` and `|C0|^2 = (r-A)^2 + D^2`
(program: `inner_eccentricity_vector_in_launch_variables`,
`norm_squared_of_C0_is_r_minus_A_squared_plus_D_squared`). So `|ecc| >= eta/2`
gives `(r-A)^2 + D^2 >= (eta m/4)^2` for large `R`, which is the form FL-eq uses.

The data enter 179's family in the corner the notes call "radial":
`|e ^ z|^2 = O(1/R)`, because `|Y x V|` is bounded and `V_perp = h/R`.
Note 128 requires `|e ^ z|^2 >= R^(-alpha)` with `alpha` unknown, so it cannot
supply this case. It is exactly the `rho = 0` case at the start of 179 section 2.
So the transfer needs 179 sections 2 to 4 in the radial corner, not only 128.

## 5. Sub-lemma A: algebraic inputs

Claim. FL-eq for admissible states with bounded-degree algebraic coordinates
follows from the same descent as for rational states.

Proof by hand. The descent of 125 uses the input arithmetic only through
(4): for every fixed nonzero rational polynomial `P` of degree `l` in the
coordinates, `P = 0` or `|P| >= s^(C0 l)` for all late terms, with `C0`
independent of the index. Everything else (sections 2 to 5 of 125: choice of
a least-dimensional `Q`-closed set containing infinitely many failure points,
local algebra, arcs, specialization, contradiction with 124 and 179) is about
the points as points of `Qbar^N`, not about their arithmetic.

(a) The Zariski closure over `Q` of a set of points of `Qbar^N` is a
`Q`-variety. "Every nonzero element of `A0` vanishes at only finitely many
retained points" still holds by minimality. So section 2 of 125 goes through.

(b) (4) for algebraic points. Let `alpha` be an admissible point. All its
coordinates lie in one field `F` with `[F : Q] <= D'`. Let `a` be a common
clearing denominator, `a <= R^B` after taking the product of the leading
coefficients (so the bound is `R^(BD')`). For `P` of degree `l` with integer
coefficients, `beta = a^l P(alpha)` is an algebraic integer in `F`. If `P(alpha) != 0`,
`|N(beta)| >= 1`, so `|beta| >= prod |sigma(beta)|^(-1)` over the other
`D' - 1` embeddings. Each `|sigma(beta)| <= a^l |P|_1 (1 + R^B)^l`. Hence
`|P(alpha)| >= R^(-C0 l)` with `C0` depending on `B, D'` and `|P|_1`'s
size only through a constant. The point is the **common** bound on degree
and conjugates, as 132 section 2 insists.

(c) The extra operations in the normalization (scaling by `lambda`, the square
roots for `s` and `v_i`) add a fixed number of conjugate-bounded operations
(note 123 section 4, which I did not read, as quoted by 125 and 132).

So (4) holds with `C0 = C0(B, D', masses, E, L)`. The diagonal sequence of 125
section 1 is built from points of that kind, so the sequence argument is the
same. This closes sub-lemma A up to note 123 (not read) and the unread
sections 4 and 5 of note 125.

Note on where this is stated in the repo. Note 132 section 2 says "the proof
of note 125 uses exactly this lower bound ... so applies to all the
reconstructed data". That is the same claim, with the same dependency.

## 6. Corrections to `r2-hypotheses-at-later-crossings`

* Its section 6, (c), "through notes 178 and 179" is now made exact: it is
  Theorem T, conditional on FL-eq, SP, G131.
* r2's sub-lemma S5 (audit 179 sections 1 to 4) splits. Sections 1 and 2 are done
  in the sibling leaf. Sections 3 and 4 are still open. The radial corner makes
  them necessary (section 4 above).
* r2's S3 (dependence of `C` on `H, D`): it is through `p`, as in 3.

## 7. Open sub-lemmas

* **S1. SP.** The spin slack and margins on a one-sided infinite leg (note 132
  section 1). Same as r2's S1. Hand join.
* **S2. FL-eq proper.** 179 sections 3 and 4 (the equations (3), (4) and the
  separation of the powers), and the use of note 128 for the case
  `2K - w^2 != 0` with equal masses. Not audited here.
* **S3. Note 123 section 4 and note 125 sections 4 and 5.** Read the unread parts.
* **S4. G131.** Note 131 section 1 is a hand argument that rests on the safety
  result of note 122 on the whole ascent.
* **S5. Variable masses.** Not needed here. 179 excludes them.

## 8. What this says about node R

For equal tail masses in space, the arithmetic obstruction of 178 applies at every
integer crossing of a zero-speed departure with `e_inf > 0`, if FL-eq holds.
The step "applies on later crossings" is **not** a separate analytic join: the
first-leg test is a statement about the forward flow of the state it is given.
The joins that remain are the ones listed in section 7. Nothing in this note
supplies a near-algebraic record: the obstruction is only a necessary condition
on exact algebraic records, as 178 says in its last paragraph.

## 9. Audit remarks (adversarial pass)

* FL-eq as stated in section 1 quantifies over the whole velocity box
  `|e ^ z|^2 <= K/8`. The transfer only needs the radial corner
  `|e ^ z|^2 = O(1/R)`, where 128 does not apply. FL-eq over the whole box needs
  128 for the non-radial part and is therefore stronger than needed. A statement
  restricted to the radial corner would suffice and rests only on 179. Not changed.
* In 5(b) the bound on `|P(alpha)|` is for a fixed `P`: the constant depends on
  `|P|_1`, absorbed into the power of `R` only for late terms. It is not uniform in `P`.
  This is how 125 uses (4) (fixed `P`), but it is a hand join together with note 123.
* The symbol `A` meant the scalar in section 1 and the vector in the setting of
  section 3. Fixed above.
