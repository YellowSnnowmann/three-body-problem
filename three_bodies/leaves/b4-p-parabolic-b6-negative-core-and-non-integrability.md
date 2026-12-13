# b4-p-parabolic-b6-negative-core-and-non-integrability

Group p-parabolic (node P, node P2, core c3-p2). Kind: impossibility and reduction.
Residuals covered: `p-parabolic-r19` (the 3-adic descent), `p-parabolic-r23` (N1, N3, N4,
N5), `p-parabolic-r39` (the negative core), `p-parabolic-r89` (no extra integral:
Bruns-Painleve, nowhere dense, NI-axial).

**Status: proved-conditional on the negative core (r19, r23, r39); reduced on the structural
non-integrability (r89), with NDL now proved.** Every step of the negative core is shown,
conditional on named inputs (H16, textbook recursion theory, the reviewed leaves `c3-p2-s2-l1`
and `c3-p2-s2-l6`). The non-integrability half is cut to the quoted Bruns-Painleve theorem and
the open spatial slice NI-axial; the middle piece, NDL (`Sigma` nowhere dense in each level of
the classical integrals), is **proved here from H16(f)** rather than left open. `strict_closed`
is **false**. Program:
[the checks](b4-p-parabolic-b6-negative-core-and-non-integrability.chem.py)
(30 theorems; 3 named sorries, 13 resting on `given` assumptions).

The headline the lemma asks for:

> No finite interval verifier accepts a start of kind P, and `Z_sec` is decidable iff a
> computable separation exists.

is proved below as Corollary 4.3, conditional on H16 and the two reviewed leaves. It is the
negative core: it says the certificate half of c3-p2 cannot be closed by a better search, and
that the only route is an exact closed condition (a computable `phi`) or a proof that `Z` is
empty.

## What changed since the previous pass

1. **NDL is proved (section 5), not left open.** The previous pass kept the named sorry
   `sigma_has_empty_interior_in_each_classical_level`. It is now a theorem: inside the level
   set of the classical integrals, moving the inner state changes the outer speed by
   `O(S^1/2)` while it changes `v*` by `O(1)` (H16(f)), so `Delta` has no critical point along
   the level set and `{Delta = 0}` has empty interior. The previous pass thought the constants
   of note 16(f) were needed; the S-scaling makes them unnecessary. `r89` loses one open piece.
2. **N3 is formalised (section 2), not a sorry.** The halting reduction is written out and its
   finite model is checked; the only input left is the textbook join J-recursion.
3. The program's named sorries drop from six to three: H16, Bruns-Painleve, NI-axial.

## Joins by reading, and sources

Read in full for this file: [CORE-c3-p2](CORE-c3-p2.md);
[p2-no-algebraic-certificate](p2-no-algebraic-certificate.md);
[r2-g5-p2-no-extra-integral-for-structural-equality](r2-g5-p2-no-extra-integral-for-structural-equality.md);
[c3-p2-s2-l1-decidable-iff-computable-separation](c3-p2-s2-l1-decidable-iff-computable-separation.md);
[c3-p2-s2-l6-honest-D-prime](c3-p2-s2-l6-honest-D-prime.md);
[p2-rational-start-diophantine](p2-rational-start-diophantine.md);
[b4-p-parabolic-b5-exact-arithmetic-exclusion](b4-p-parabolic-b5-exact-arithmetic-exclusion.md);
[b4-p-parabolic-b7-zq-and-rational-points-reduction](b4-p-parabolic-b7-zq-and-rational-points-reduction.md);
[b4-p-parabolic-b9-monotonicity-and-algebraic-exhaustion](b4-p-parabolic-b9-monotonicity-and-algebraic-exhaustion.md);
[b4-p-parabolic-b10-relativization-and-witness-dimension](b4-p-parabolic-b10-relativization-and-witness-dimension.md);
`LEAF_B.md` nodes P1 to P3, `CONTINUE.md`, `B-NONH-AUDIT.md` section 8. Read in part:
[p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) sections 0 to 2 (H16,
Theorem A); [b4-x-integration-p2-equality](b4-x-integration-p2-equality.md) sections 0 to 2.

| Source | Status |
| --- | --- |
| note 16 (H16) | **read** through the leaves above. A hand proof that needs review. |
| Bruns 1887, Painleve 1897 (BP) | **quoted, not read.** Nothing rests on it beyond the conditional Proposition 6.3. |
| McGehee 1973, Robinson 1984, Baldoma-Fontich-Martin, Moeckel 2007, Guardia-Martin-Paradela-Seara 2022 (Q_P, Q_T, J13/J14/J16) | **quoted, not read.** Used only through b9's channel route, which this leaf cites and does not use. |
| Chazy 1922, Marchal-Saari, Pila-Wilkie, van der Hoeven | **quoted** through the leaves above; not read here. |
| textbook: halting is `Pi^0_1`-complete (Post); a nonzero integer has a residue mod `m`; 3 is prime | not a paper; the reductions are written out. |

Hand joins no program checks them: **(J1)** H16 and Theorem A of `p2-equality-is-stable-manifold`
(the graph `Sigma = {Delta = 0}` and the sign); **(J-recursion)** halting is `Pi^0_1`-complete
and the zero test of a computable real is co-r.e. (Post; textbook); **(J-gcd)** the lowest-terms
choice in the proof of Theorem 3.2; **(J-rel)** the centre-of-mass split (section 5.1);
**(J-smooth)** the two smoothness/size facts in section 5.2; **(J-BP)** the quoted
Bruns-Painleve theorem; **(J-4)** the many-valued algebraic `phi` of r2-g5 section 6. No float
run is used. This leaf does not touch subtree H; it leaves no obligation to the H fleet.

## 0. The lemma, made exact

Setting of `general_theorem.chem.py`: positive rational masses, `G = 1`, `E < 0`, NOHIT on the
whole future, any far body. A start has **kind P** when one body leaves with `R -> infinity`
and `R' -> 0`, and the other two stay a bound pair that never hits. Let `W` be the set of such
starts and `Z = W cap Q^n`. At a section `R = S >= S0`, `W` meets the compact family of note 16
in `Sigma = {Delta = 0} = {v = v*(d; S)}` (H16, J1), with `Delta = v - v*`. Let `Z_sec` be the
rational section states on `Sigma`.

The lemma is the conjunction of two halves.

- **Negative core (r19, r23, r39).** N1, N3, N4, N5 of `p2-no-algebraic-certificate` (section
  0 there), the 3-adic descent, and the assembly: no finite interval verifier accepts a kind-P
  start, and `Z_sec` is decidable iff a computable separation exists.
- **Structural non-integrability (r89).** Bruns-Painleve for the planar problem, `Sigma`
  nowhere dense in each level of the classical integrals (NDL), and the axial spatial slice
  NI-axial.

## 1. N1: no enclosure rule concludes `Delta = 0`

Call a certificate of `Delta = 0` an **enclosure rule** if it reads finite-precision
enclosures of the orbit and concludes from them (interval steps, Taylor remainders, validated
bounds). By soundness its conclusion holds for every state in the final enclosing box.

**Theorem 1.1 (N1; conditional on H16 J1).** *Let `B` be a box of section states that contains
a state `x0` with `Delta(x0) = 0` in its interior, with the other data of the shot fixed and
the speed coordinate ranging over an interval around `v*(x0)`. Then `B` contains a state with
`Delta < 0` and a state with `Delta > 0`.*

*Proof.* On the v-line through `x0`, `Delta(v) = v - v*(x0)`. The box holds `v1 < v*(x0) < v2`.
By H16 (J1) `Delta(v1) < 0` (a turn) and `Delta(v2) > 0` (a fast escape). QED. Program:
`a_box_around_a_zero_has_both_signs`.

**Corollary 1.2.** *An enclosure rule is sound for `Delta = 0` only if every state of its final
box has `Delta = 0`. A box with nonempty interior in the v-direction never does (Theorem 1.1).
A box degenerate in the v-direction is not an enclosure of a computed orbit, which has a
positive speed width. So no enclosure rule proves equality, however narrow the bracket.*
Program: `a_box_sound_for_equality_is_degenerate_in_speed`. This is the exact form of note 16
section 5's "narrow brackets never prove equality". It says nothing about exact symbolic
arguments.

## 2. N3 and N4: the recursion-theoretic and logical content

**Theorem 2.1 (N3; conditional on H16 and J-recursion).** *On computable-real inputs, `Delta = 0`
is `Pi^0_1`-complete: neither decidable nor semidecidable.*

*Proof.* Write `v = v* + x` with `x` a computable real near 0; then `Delta = 0` iff `x = 0`. For
a machine `M` put `x_M = 0` if `M` never halts and `x_M = 2^-n` if it halts at step `n`. This is
a computable real, uniformly in `M`: to `2^-k` run `M` for `k` steps, and a later halt moves
`x_M` by at most `2^-k`. A decider for `Delta = 0` on computable `v` would decide halting; and
equality being r.e. would make non-halting r.e. So equality is `Pi^0_1`-complete. QED
(J-recursion). Program: the finite model
`the_halting_encoding_of_equality_is_the_nonhalting_set` checks that `{Delta = 0}` and the
non-halting set agree; the recursion theory itself is the textbook join J-recursion. The family
where `v*` is computable and equality is not decidable is the v-line itself.

**Theorem 2.2 (N4; conditional on H16).** *On rational inputs, `Delta != 0` at this crossing is
`Sigma^0_1` (a finite witness). The sentence B, "for every rational start and every crossing,
`Delta != 0`", is `Pi^0_2`; its negation is `Sigma^0_2`. No finite computation settles either.*

*Proof.* Each side of `Delta != 0` is open (H16), so it has a finite witness: `Delta != 0` is
`Sigma^0_1` per instance. B is a universal quantifier over (start, crossing) of a `Sigma^0_1`
matrix, hence `Pi^0_2`; not-B is `Sigma^0_2`. QED. Program:
`the_bad_set_is_a_conjunction_of_disjunctions` and `a_nonzero_gap_has_a_finite_witness_in_the_model`
check the finite quantifier model. N3 does not transfer to rational inputs: a rational `v`
cannot encode `x_M`, so each instance has a fixed yes or no.

## 3. N5 and the 3-adic descent (r19)

**Theorem 3.1 (N5; conditional on H16 section 8 and Theorem 3.2).** *In the note-16 example
(`G = 1`, `K = 6`, planar, section `S`, speed `v = p/q`), if `S` is an integer square and
`27 q <= S`, then `S p^2 - 12 q^2 != 0`, and `|e0| >= 1/(12 q^2) > (17/6)(60/(13 S))^2`. The
exclusion is sharp, and its exact-zero set is the whole rational curve `S v^2 = 12`:
`S = 12/r^2` works with `v = r`, so `S = 12 q^2`, `p = 1` gives `S p^2 - 12 q^2 = 0` exactly,
and `S = 12 q^2 + k` gives every integer `k`. So arithmetic excludes equality only outside the
band `|e0| <= 17 b/6`, and only at the first crossing.*

*Proof.* `S p^2 - 12 q^2 = 0` would give `(p/q)^2 = 12/S`; with `S` a square this is a rational
square equal to `12` times a rational square, i.e. `12` is a rational square, contradicting
Theorem 3.2. The inequality `1014 S^2 > 734400 q^2` from `S >= 27 q` is `1014 * 729 = 739206 >
734400`; the sharpness is the identity `(12 q^2 + k) - 12 q^2 = k`; the exact-zero set is
`(12/r^2) r^2 = 12`. QED. Program: `the_grid_exclusion_arithmetic`, `the_band_is_sharp`,
`the_exact_zero_set_is_the_kepler_ratios`, `the_note_16_example_constant_27`.

**Theorem 3.2 (the 3-adic descent; proved by hand).** *The equation `X^2 = 12 Y^2` has no
integer solution with `Y != 0`.*

*Proof.* Suppose `X^2 = 12 Y^2` with `Y != 0`. Divide by `g = gcd(X, Y)`; the equation is
homogeneous, so we may take `gcd(X, Y) = 1` (J-gcd).

1. `4 | 12 Y^2 = X^2`. Squares mod 4 are `0, 1` (program `squares_mod_four_are_zero_or_one`),
   so `4 | X^2` forces `2 | X`. Write `X = 2 X1`.
2. Then `4 X1^2 = 12 Y^2`, so `X1^2 = 3 Y^2` (program `the_halving_substitution`).
3. `3 | X1^2`. Squares mod 3 are `0, 1` (program `squares_mod_three_are_zero_or_one`), and 3
   is prime, so `3 | X1`. Write `X1 = 3 X2`.
4. Then `9 X2^2 = 3 Y^2`, so `3 X2^2 = Y^2` (program `the_thirds_substitution`), hence
   `3 | Y^2`, so `3 | Y`.
5. Thus `3 | X1`, so `3 | X`, and `3 | Y`. This contradicts `gcd(X, Y) = 1`.

QED. This is a complete finite proof: the two residue tables are finite, the two substitutions
are exact algebra, and J-gcd is the one-line lowest-terms choice. No infinite descent and no
induction is needed. The program checks the finite steps and a finite sanity search
(`no_small_coprime_solution`, `every_small_solution_has_three_dividing_both`); the closing step
J-gcd is a hand join, not a sorry. This resolves `p-parabolic-r19` and recovers `p2`'s
`three_adic_descent` sorry.

## 4. The negative core (r39)

The two halves of the certificate question are the reviewed leaves `c3-p2-s2-l6` and
`c3-p2-s2-l1`. I restate their results and combine them.

**Theorem 4.1 (Theorem R of s2-l6; conditional on H16, J-Z, J-R, FAST sound).** *Let `V` be a
verifier with answer P that is robust and sound on rational starts. Then `V` accepts no start of
P.* Robust means: for every rational start `x0` that `V` accepts, there is an open ball `U`
around `x0` such that `V` accepts every rational start in `U`. Interval, bracket and float-free
validated runs are robust.

*Proof.* Suppose `V` accepts `x0` in P. By (J-Z), the orbit makes its last outward crossing of a
large section at a state `y0` with `Delta(y0) = 0`. Move `v` up at fixed `d0`:
`y_w' = (d0, v0 + w')` has `Delta > 0` for every `w' > 0` (H16 J1). Pull back by the flow to a
real start `x_w' = Phi_(-t0)(y_w')` inside `U` (J-R). FAST certifies a positive-speed escape on
an open set `A` around `x_w'`. `U cap A` is open and nonempty, so it holds a rational start
`x1`; `V` accepts `x1`, so by soundness `x1` is in P, but `x1` is in `A`, so it is not in P.
Contradiction. QED. Program: cited from s2-l6; here it is a read join, not re-proved.

**Theorem 4.2 (Theorem L1 of s2-l1; conditional on H16(a+), H16(c), J1, J3, J5).** *`Z_sec` is
decidable iff there is a computable separation function `phi > 0` on `D_sec` with
`Delta(x) != 0` implies `|Delta(x)| >= phi(x)`.* The proof upgrades "the open searches halt off
`Sigma`" to "`Delta` is a computable real" (the one named sorry of s2-l1), then reads off the
equivalence.

**Corollary 4.3 (the negative core; conditional on H16, J-Z, J-R, FAST sound, and the inputs of
Theorem 4.2).**

- **(a)** No finite interval verifier accepts a start of kind P. An interval verifier is robust
  (its acceptance is an open condition on the start), so Theorem 4.1 applies.
- **(b)** `Z_sec` is decidable iff a computable separation `phi` exists (Theorem 4.2). So the
  certificate half of c3-p2 is not a search problem: no better dovetail closes it.
- **(c)** "Every sound `D'` diverges on `Z`" is the same statement as "`Z` has no rational start"
  (Proposition E of s2-l6). So the negative core is exactly the existence question, and it
  cannot be shown from the existing leaves.

*Proof.* (a) is Theorem 4.1 with the remark that an interval verifier is robust. (b) is Theorem
4.2. (c) is s2-l6 Proposition E. QED.

**What Corollary 4.3 does not say.** It does not decide `Z_Q`. It does not say `Z_sec` is
undecidable; it says the two are equivalent. The generic case `D != 0` and every later leg (GL)
are untouched, exactly as `CORE-c3-p2` section 4.2 says.

## 5. NDL: `Sigma` is nowhere dense in each level of the classical integrals (proved)

This is the piece the previous pass left open (its sorry
`sigma_has_empty_interior_in_each_classical_level`). It is proved here, conditional on H16.

### 5.1 The level set reduces to the relative problem (J-rel)

The classical integrals of the three-body problem are the total energy `E`, the total angular
momentum `L`, the linear momentum `P` and the centre-of-mass integral `G`. In Jacobi
coordinates `E = E_rel + |P|^2/(2 M)` and `L = L_rel + G x P`, so fixing `(E, L, P, G)` fixes
`(E_rel, L_rel)`; the centre-of-mass data do not constrain the relative motion (program:
`the_classical_level_is_the_relative_energy_and_momentum`). The section `R = S` is a condition
on the relative state alone. So the level set `Lambda_w cap {section}` is a copy of the relative
set `{E_rel = const, L_rel = const} cap {section}`, and empty interior for `Sigma` there
reduces to the relative statement.

### 5.2 The estimate (J-smooth)

Write the section data `d = (y, e, b)`: `y` the inner state, `e` the unit direction, `b` the
impact parameter, and `v` the outer radial speed; the relative energy is
`E = (1/2)|V|^2 + E_in(y) + U_tide(y, S)`, with `V = v e + (b/S) b-hat` and
`E_in = (1/2)|u|^2 - 1/|q|`. Three facts are used.

- `E_v := dE/dv = v` (unit outer mass; `m_out v` in general), and `v <= vmax = 3 sigma` with
  `sigma = S^(-1/2)` (H16(b)).
- `|grad_y E_in| >= 1/|q|^2 >= 1/a^2` on the family, since `|q| <= a` (H16(a)) and
  `grad_q E_in = q/|q|^3` (program: `the_inner_energy_gradient_is_at_least_one_over_a_squared`).
- H16(f): `v*` is Lipschitz in `d` with a constant `K` that does not depend on `S`.

The centre-of-mass term `E_b = b sigma^4` and the `L`-compensation `L_b = +-1` are the only
others; their contribution to `dDelta` is `O(sigma^3)` and is absorbed into `K`. This is the
hand join J-smooth.

### 5.3 The theorem

**Theorem 5.1 (NDL; conditional on H16 (a), (b), (e), (f) and J-rel, J-smooth).** *For
`S >= S0` and H16-type starts, `Sigma` has empty interior in every level set `Lambda_w` of the
classical integrals.*

*Proof.* Fix a point of the relative section. Move the inner state by `delta` along
`grad E_in`, so `dE_in >= delta/a^2` (section 5.2). Keeping `E` fixed, `v` moves by
`|dv| = dE_in/E_v >= (delta/a^2)/(3 sigma) = delta/(3 a^2 sigma)`. By H16(f), `v*` moves by at
most `K delta`. So

    |dDelta| = |dv - dv*| >= delta/(3 a^2 sigma) - K delta = delta (1 - 3 a^2 K sigma)/(3 a^2 sigma),

which is strictly positive once `3 a^2 K sigma < 1`, that is for `S >= S0` large (program:
`the_margin_is_positive_for_large_section_radius`). So `Delta` has a nonzero directional
derivative at every point along this tangent direction; it is a submersion on
`Lambda_w cap {section}`, and `{Delta = 0} cap Lambda_w` has empty interior (program: the
logical model `a_nonvanishing_directional_derivative_gives_empty_interior`). By J-rel the same
holds for the full level set. QED.

**Remark.** The margin is a power `S^1/2` against `S^0`, so it is positive for large `S` without
explicit constants; the previous pass's hesitation ("the constants of note 16(f) are not
explicit enough") is unnecessary. What the proof does need is that H16(f)'s Lipschitz constant
`K` does not grow with `S`. This is a reading of H16(f), part of the hypothesis, not a new
claim.

## 6. Structural non-integrability (r89)

The claim is that no extra algebraic integral cuts out `Sigma`. Four pieces, with their exact
status.

### 6.1 Bruns-Painleve for the planar problem (quoted)

**BP (J-BP; quoted, not read).** Every algebraic (in particular polynomial) first integral of
the planar three-body flow is an algebraic function of `E`, `L`, `P` and `G`. Source: Bruns
1887, Painleve 1897. I did not check that the planar form is covered by their statements, and
nothing here rests on BP beyond Proposition 6.3.

### 6.2 NDL: proved (section 5)

`Sigma = {Delta = 0}` is the graph `v = v*(d; S)`, of codimension one, closed, nowhere dense and
null (H16 and Theorem C1; b7 Theorem 3.1); the derivative form is exact: `d(Delta)/dv = 1 != 0`
(program `the_derivative_of_delta_in_the_speed_is_one`). Section 5 adds the step that BP needs:
empty interior in every level set of the classical integrals. This is the exact gap that turns
the quoted BP into the planar integral statement, and it is no longer open.

### 6.3 The planar integral statement (conditional on BP alone)

**Proposition 6.3 (r2-g5 Proposition 3; conditional on BP and NDL; J-4).** *Let `F` be a
polynomial first integral on the planar space, `F = c` on `Sigma`, and `Sigma` a union of
components of `{F = c}`. Then `F` is locally constant on `Sigma`. So no polynomial integral
independent of `E, L, P` cuts out `Sigma`.*

*Proof.* By BP, `F = phi(w)`. If `dphi != 0` at a value `w0 = Phi(x0)`, `x0` in `Sigma`, then
`{phi = c}` has codimension one in value space and `Phi^-1({phi = c})` is a union of level sets
`Lambda_w` of the same dimension as `Sigma`. `Sigma` is a union of components of it, so it
contains an open subset of some `Lambda_w`, contradicting NDL (Theorem 5.1). If `dphi = 0` on
the image of `Sigma`, `F` is locally constant there. QED. The route is conditional on the quoted
BP only; the previous NDL sorry is gone.

### 6.4 The planar slices are empty (proved)

**Theorem 6.4 (r2-g5 Theorem 2; proved by hand + program).** *For every proper planar symmetry
slice (collinear, isosceles, central, homographic) and `E < 0`, `Sigma cap I` is empty.* The
starts on `I` are either hit (rows 1 and 3, with a certified bound for the isosceles row) or
bounded (rows 4 and 5). Consequence: mechanism (i), an algebraic integral on a planar symmetry
slice that cuts out the escape set, has nothing to act on in the plane. The slice list J1 of
r2-g5 is a hand join unchecked against a source.

### 6.5 The decoupled refutation: the tide is needed (proved)

**Proposition 6.5 (b9 section 4; proved).** *In the decoupled model (binary Kepler at energy
`E_in < 0`, outer body Kepler about the binary centre of mass, no tidal term), the outer energy
`h = |P|^2/2 - mu/|Q|` is kept, and the polynomial `g = |P|^4 |Q|^2/4 - mu^2` factors as
`|Q|^2 h (h + 2 mu/|Q|)`. On `h = 0` the orbit escapes parabolically with the binary bound, so
`{h = 0}` is a branch of the invariant real algebraic hypersurface `{g = 0}` and the lemma is
false.*

*Proof.* The factorisation is exact (program
`decoupled_parabolic_set_is_a_branch_of_a_polynomial_hypersurface`); on `h = 0`, `g = 0`
(program `on_the_decoupled_parabola_the_hypersurface_branch_vanishes`). QED. So any proof of the
planar integral statement must use the tide, at a point where it splits the parabolic
manifolds. This is the same "beyond all orders" wall as S1-l5: GMPS find the splitting
exponentially small in the total angular momentum. On the GMPS channel region b9 proves the
same conclusion without BP, conditional on the quoted channel facts J13, J14, J16 (b9 Theorem
B, Corollary C); that route is cited, not used here.

### 6.6 NI-axial: the spatial slice is not covered (open)

**NI-axial (open).** The spatial slice (rotation by `pi` about an axis combined with the swap of
two equal masses) has `q1 = (x, y, z)`, `q2 = (-x, -y, z)`, `q3` on the axis. The pair relative
vector stays horizontal but may have angular momentum about the axis, so the pair can be a
bound ellipse and body 3 can leave along the axis: `Sigma` meets this slice in general. Whether
it has an extra polynomial integral is **open** (r2-g5 section 7, b9 section 5). Program: the
named sorry `the_axial_spatial_slice_is_not_covered`. This is the one case of the planar claim
that does not extend.

## 7. Residual ledger

| Residual | What it is | Disposition |
| --- | --- | --- |
| `r19` | the 3-adic descent | **proved** (Theorem 3.2, complete hand proof; finite steps checked) |
| `r23` | N1, N3, N4, N5 | **proved** (N1, N4, N5 from H16; N3 reduction written out, textbook join J-recursion) |
| `r39` | the negative core | **proved-conditional** (Corollary 4.3, from s2-l1 and s2-l6) |
| `r89` | no extra integral | **reduced to BP (quoted) + NI-axial (open)**; NDL **proved** (Theorem 5.1), planar slices proved, decoupled refuted |

None closes node P2. The negative core is the certificate half; the existence half (`Z_Q`) is
untouched. Interface to the group's other pieces (stated, not used here): the invariant-variety
window is `2 <= dim V_x <= n-3` (b10 section 4, from L5'), and the relativization barrier is
`Pi^0_1`-completeness of membership over the class `C'` (b10 section 2, s2-l4).

## 8. Status, sorries, checks

```sh
uv run chemlean three_bodies/leaves/b4-p-parabolic-b6-negative-core-and-non-integrability.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-p-parabolic-b6-negative-core-and-non-integrability.chem.py
```

Result, recorded exactly:

- `uv run chemlean`: the program's print line, then
  `not finished (30 theorems; resting 3 on sorry, 13 on assumptions)`, exit 0. No false claim.
- `--sorries` lists exactly three named sorries: `hypothesis_h16_graph_and_sign` (H16),
  `bruns_painleve_planar` (BP), and `the_axial_spatial_slice_is_not_covered` (NI-axial). The 13
  "on assumptions" are the `given` hypotheses of the inequality lemmas, each shown for all
  reals under its hypotheses.
- The 3-adic descent and NDL are **not** sorries: their steps are checked and their closing
  steps are the hand joins J-gcd and J-rel/J-smooth.
- `uv run ruff check` and `uv run ruff format --check` pass on the program.
- No float run. `general_theorem.chem.py --sorries` was not run: no file there changed. This
  leaf changes no existing program.

## 9. What is left

1. **`Z_Q`.** Whether a rational start has a parabolic final escape. The negative core shows it
   cannot come from a better search (Corollary 4.3(a), (c)); it needs an exact closed condition
   or a transcendence theorem for stable-manifold values.
2. **BP.** The quoted Bruns-Painleve theorem, or the channel route of b9 (needs HC, open).
3. **NI-axial.** Whether the spatial axial slice carries an invariant algebraic certificate.
4. **H16.** The base hand proof under review; every step above is conditional on it.

No node is closed. `strict_closed` is false: H16, BP, NI-axial and the GMPS facts are open, and
the existence half is untouched.
