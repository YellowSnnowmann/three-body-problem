# b4-r-return-circular-limit-sorries

Node R of `LEAF_B.md` (residual `r-return-r4`, the circular-limit branch, `e_inf = 0`). Kind:
reduction. Files: this note and
[`b4-r-return-circular-limit-sorries.chem.py`](b4-r-return-circular-limit-sorries.chem.py)
(`uv run chemlean FILE` prints `not finished (15 theorems; resting 1 on sorry)`; `--sorries`
lists exactly one, the named residual of section 5).

**Status: reduced.** The lemma asks to close r5's four named sorries `L, Q, A/B, O` and to
supply the note 182 sections 1-2 join at the circular crossing, or to decide whether the circular
tuple refutes note 182. This file reaches a sharper state than a plain repeat of the `O -> P`
reduction:

* **`L` and `Q` are discharged** (section 1), modulo the two standard-calculus `sorry`s of
  [b4-r-return-tail-calculus](b4-r-return-tail-calculus.md).
* **`A/B` are the forced-eccentricity interface** (section 2), conditional on its `S-sp`, `N1`,
  `N2`.
* **The note 182 sections 1-2 join is decided, with a second and independent obstruction**
  (section 3): not only does the eccentricity gate `|Proj e| >= eta` fail at the circular
  crossing, but the note's own descent arc is parametrised with `nu = ord_t H <= b = ord_t s`,
  while the forced circular clock has `nu = 5b` (unequal) or `6b` (equal). So the join cannot be
  supplied for an exponent reason, not only a gate reason.
* **The circular tuple does not refute note 178/182, and neither does any asymptotic-series
  truncation of the record** (section 4). The correction to r5 section 5 is the same as before,
  but the height-ceiling argument (`C > 2H + 5`, from
  [r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md)) is new here: the truncation accurate
  to `R^(-C)` has height `R^(2C) > R^H`, so it is outside the excluded grid.
* **`O` is sharpened from a single reduction to a two-sided one** (section 5): off the exact
  degeneracy set `{B_inf = 0}` it follows from the first-leg separation of
  [b4-r-return-statement-p-radial-circular](b4-r-return-statement-p-radial-circular.md)
  (`b6 != 0` off the magic angle; order six off `{Phi = 0}`, order nine on it; conditional on
  that leaf's model J1-J5 and its two named sorries) composed with the transfer; **on
  `{B_inf = 0}` it is exactly the P2 equality question**
  ([b4-r-return-p2-boundary-interface](b4-r-return-p2-boundary-interface.md)).
  So `O` is not an independent arithmetic statement; it is the first-leg/P2 question.

`status = proved` and `strict_closed = true` would need every step shown with no `sorry`, no
read-only join and no open reduction. That is false here: the subpower-gate transfer and the exact
degeneracy set `{B_inf = 0}` are open.

## Reading, sources, joins

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (node R/M0 rows, tree, D to Q), `CONTINUE.md` (the R corrections), `three_bodies/leaves/README.md`, `three_bodies/leaves/ROUND2.md` (R rows), `B-NONH-AUDIT.md` section 5 | read |
| [r5-circular-limit](r5-circular-limit.md) | read in full (the leaf this one closes) |
| [r2-g6-r-circular-below-threshold-obstruction](r2-g6-r-circular-below-threshold-obstruction.md) | read in full (statement P, the `nu = 5b` order bookkeeping of its section 4) |
| [b4-r-return-tail-calculus](b4-r-return-tail-calculus.md) | read in full (supplies `L`, `Q`) |
| [b4-r-return-forced-eccentricity](b4-r-return-forced-eccentricity.md) | read in full (the `A/B` interface) |
| [b4-r-return-forced-eccentricity-sorries](b4-r-return-forced-eccentricity-sorries.md) | read in full (its `S-sp`, `N1`, `N2` are the `A/B` residual) |
| [b4-r-return-radial-circular-p](b4-r-return-radial-circular-p.md) | read in full (the `B` dichotomy, the order-six tie set `{Phi = 0}`) |
| [b4-r-return-statement-p-radial-circular](b4-r-return-statement-p-radial-circular.md) | read in full (the leading order `b6 != 0`; supersedes the `P`-is-open reading) |
| [b4-r-return-p2-boundary-interface](b4-r-return-p2-boundary-interface.md) | read in full (the corrected interface: the exact degeneracy set `{B_inf = 0}` is P2's stratum, the section-energy stratum `{B_s = 0}` is not) |
| [b4-r-return-fl-eq-sp-g131-descent](b4-r-return-fl-eq-sp-g131-descent.md) | read in full (FL-eq with the **subpower** floor `(r - A)^2 + D^2 >= R^(-alpha)`; its section 7.2 records that the circular case satisfies that floor at the test level, while `alpha` stays ineffective) |
| [r2-g6-r-note179-sec5-descent-and-transfer-to-178](r2-g6-r-note179-sec5-descent-and-transfer-to-178.md) | read in full (Theorem T, `e_inf > 0`) |
| [r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md) | status and section 1 read (the ceiling `C > 2H + 5`) |
| [CORE-c3-p2](CORE-c3-p2.md) | header and reading list read (the P2 arena) |
| note 182, all | read in full |
| note 178, all | read in full |
| note 132, all | read in full |
| note 41, all | read in full |
| note 126, all | read in full (section 4, the power-of-`R` gate) |
| note 129, all | read in full (section 6, the height descent) |
| notes 122, 123, 124, 125, 127, 130, 131, 177, 179, 180, 181, 183, 184 | **not read.** Used only as quoted inside 126, 129, 132, 178, 182 and the leaves above. Nothing here rests on their content beyond what those files say of them. |
| `r1-parabolic-asymptotics`, `r6-forced-eccentricity` | **not read here.** Named only as what the tail-calculus and forced-eccentricity leaves discharge; nothing rests on them beyond those leaves. |
| any paper outside the repo (Kozai, Lidov, Chazy, McGehee, Marchal-Saari, GMPS, Pila-Wilkie, Arnold/Neishtadt) | **none read.** None used. |

Joins made by reading, checked by no program (also at the program's top, J1 to J5):

* **J1.** r5's `L` and `Q` are the tail calculus (T4) of b4-r-return-tail-calculus, proved there
  (up to its two named standard-calculus `sorry`s).
* **J2.** r5's `A/B` are the interface of b4-r-return-forced-eccentricity sections 2-7,
  conditional on its `S-sp`, `N1`, `N2`. Only the **order** of `e(R)` is used below.
* **J3.** note 178's record is the six components of `q, u`; the coordinates `(e, h, s, A)` are
  the reduced record of note 41 (which has no binary phase). Which coordinates carry the
  obstruction is r5's unread J4; sections 4 and 5 keep both readings and the conclusion holds in
  each.
* **J4.** r2 section 4's reading of note 182's arc orders: `H ~ t^nu`, `s = t^b`, and the forced
  circular clock has `nu = 5b` (unequal) or `6b` (equal). The note's own normalisation is
  `nu <= b`.
* **J5.** `O` reduces off the exact degeneracy set `{B_inf = 0}` to the first-leg separation + the
  subpower-gate transfer, and on `{B_inf = 0}` to the P2 equality question (the corrected
  b4-r-return-p2-boundary-interface).
* No float run is used as proof.

## 0. The four sorries, restated

r5 section 6 reduces "a zero-speed departure with exactly circular limiting binary is excluded"
to four statements, and section 6.6 adds the note 182 sections 1-2 join:

1. **L.** `E_in -> E`, `s -> s_inf`, `A -> A_inf`, `h -> h_inf` exist.
2. **Q.** `|s - s_inf|, |A - A_inf|, |h - h_inf| <= c R^(-3/2)`, `|E_in - E| <= c R^(-2)`.
3. **A/B.** r6's asymptotics: `e(R) = C (a/R)^(5/2)(1 + O(R^(-1/2)))` for `d != 0`, and the
   equal-mass `R^(-3)`.
4. **O.** A version of the notes 132/178/182 obstruction holding at the circular crossing, or a
   proof that none exists.
5. **The join.** note 182 sections 1 to 2 at the circular crossing.

## 1. `L` and `Q` are discharged

[b4-r-return-tail-calculus](b4-r-return-tail-calculus.md) proves, on any zero-speed NOHIT
departure with a fixed nearest pair, the limits `E_in -> E`, `s -> s_inf`, `A -> A_inf`,
`h -> h_inf` and the rates

    |s - s_inf| <= c_s R^(-3/2),   |A - A_inf| <= c_A R^(-3/2),
    |h - h_inf| <= c_h R^(-3/2),   |E_in - E| <= c3 R^(-2),

with explicit constants `c_s = 16 m3 a^2 c_J`, `c_A = 32 m3 a^2 V0 c_J`, `c_h = n c_s / f`,
`c3 = f(c2 + H^2)/2 + 8 m m3 a^2`, `c_J = (2/3) sqrt(2/(3K))`. These are exactly r5's `L` (the
limits) and `Q` (the rates). The proof there is r1's, written out in the tail calculus, uniform in
`t` on the leg; the program re-checks the arithmetic `c_J^2 = 8/(27K)` and the comparison
`2 >= 3/2` (the energy rate is the faster one).

The tail calculus is `status: proved` with two named `sorry` steps, both standard calculus
(Taylor's theorem with a Lagrange remainder; the comparison test for `int_R^inf rho^(-5/2) d
rho`). So `L` and `Q` are discharged modulo those two standard steps, which are named and used
there, not here. This supersedes r5 section 6 items 1 and 2.

## 2. `A/B` are the forced-eccentricity interface

The order `e(R) = C (a/R)^(5/2)(1 + O(R^(-1/2)))` for `d != 0`, and `e(R)` of order `R^(-3)` at
equal masses, is the interface of
[b4-r-return-forced-eccentricity](b4-r-return-forced-eccentricity.md) (its sections 2-7),
conditional on its `S-sp` (the moving-plane bookkeeping and the degenerate first nonzero
coefficient), `N1`, `N2` (the equal-mass all-orders averaging). This file uses only the
**order** of `e(R)`, not the coefficient, and states it as an interface, not as proved here.
Sections 3 to 5 use only the order.

## 3. The note 182 sections 1-2 join: decided, and it fails for an exponent reason too

**What the join is.** note 182 section 1 imposes `|Proj e| >= eta` and bounded outer angular
momentum, states that "it suffices that `H >= s^(1+gamma)` for some `gamma > 0`" for the uniform
first-leg comparison, supposes this fails, and constructs an arc with `s = t^b`,
`0 < nu = ord_t h+ = ord_t h- <= b`. Section 2 computes the cubic coefficient at degree
`b N_j + 3 nu` and proves the first-leg statement by the descent. The **join** is the internal
step from section 1's arc to section 2's independence count.

**Failure one: the eccentricity gate.** The exclusion note 182 feeds is conditional on the gate
`|u x (q x u)/m - q/|q|| >= eta = R^(-1/2-delta)`, `0 < delta < 1/2` (its stated replacement of
note 178's fixed `eta`). At the circular crossing the osculating eccentricity is `|e| ~ C R^(-p)`
with `p = 5/2` (section 2, unequal), `p = 3` (equal) or `p = 3/2` (note 41). For `R > 1` and
`delta < 1/2`, `p > 1/2 + delta` (since `1/2 + delta < 1 < 3/2`), so `|e| < eta`: **the gate
fails**, and the exclusion it feeds is not established. The program checks `p > 1/2 + delta`
(`circular_eccentricity_is_below_note_182_threshold`, and the `s`-exponent form).

**The clock condition is a different condition.** note 182 section 1's sufficient clock condition
`H >= s^(1+gamma)` can be met: with `H ~ |Proj e| ~ s^ps`, `ps >= 3`, and `gamma = ps - 1 > 0`,
`s^ps >= s^(1+gamma)` iff `ps <= 1 + gamma` (as `s < 1`). So the first-leg comparison machinery of
sections 1-2 may extend to the circular crossing; what fails is specifically the gate. The program
records that the two conditions differ (`the_clock_condition_and_the_eccentricity_bound_differ`).

**Failure two: the descent arc's own scaling.** The note's arc requires `nu = ord_t H <= b =
ord_t s`. With r2 section 4's reading (J4), the forced circular clock has `H ~ e ~ s^ps`, so
`nu = ps b`. For `ps = 5` (unequal) or `6` (equal), `nu = ps b > b` for every `b > 0`: the arc is
**outside the note's own range**, independently of the gate. This is the exponent-arithmetic
obstruction the program checks (`note_182_arc_order_exceeds_the_s_order_at_the_circular_crossing`)
and it is why r2 section 4's order bookkeeping puts the note-182 target degree at or beyond the
last order the circular descent reaches. It is a reading-dependent statement (J4), and it is
recorded as such.

**Consequence.** The sections 1-2 join does not give an exclusion at the circular crossing for two
independent reasons: the gate it is paired with fails, and its arc's own order restriction is
violated. This is exactly what note 182's section 3 says ("the new threshold still does not cover
that regime"), and it is why the missing statement is not note 182's descent but a first-leg test
with **no** eccentricity lower bound, statement P.

## 4. Does the circular tuple refute note 182? No, and no truncation does either

**The obstruction, exactly.** note 178 (and note 132, its planar case): for fixed `eta, H > 0` and
integer `D` there are `C > 1` and `R_0` such that if `R >= R_0`, `M >= R^C`, `|e| >= eta`, then at
every integer radius the record has maximum-norm distance `> R^(-C)` from every real algebraic
tuple of entry degrees `<= D` and heights `<= R^H`. The proof chooses `C > p + 4`, `p` the clock
order.

**The circular tuple.** In the plane the limiting binary is circular, `e_inf = 0`, and
`L_in_inf = sigma L_circ(E)` with `sigma = +-1` (r5 Fact 1.3). `L_circ(E)^2 = G^2 m1^3 m2^3 /
(2 m |E|)` is algebraic (a square root of an algebraic number; `E` lies in a multiquadratic field,
r2 correction 1). Hence `s_inf = sigma L_circ(E)/n` and `h_inf = (L - n s_inf)/f` are algebraic,
and `A_inf = 0`. So the reduced tuple `(e, h, s, A) = (0, h_inf, s_inf, 0)` is algebraic of
bounded degree and height `O(1)` in `R`. The program re-checks the degree-4 example of r5
(`L_circ^2 = (4 - sqrt 2)/28`, norm `1/56`).

**The distance.** In the reduced `(e, h, s, A)` record the circular tuple differs from the record
by `e ~ R^(-5/2)` in the `e`-component and by `O(R^(-3/2))` in `h, s, A` (section 1's `Q`). So the
max-norm distance is `R^(-3/2)`; the `e`-component alone is `R^(-5/2)`.

**The direction of the inequality.** An exclusion "distance `> R^(-C)`" is consistent with a
competitor at distance `R^(-q)` exactly when `R^(-q) > R^(-C)`, i.e. `q < C` (as `R > 1`). So the
competitor **refutes** the exclusion exactly when `C <= q`. r5 section 5 says "a version with `C`
finite and `> 5/2` would refute itself"; the correct statement is the opposite: `C <= 5/2` (or
`C <= 3/2` in the reduced record) is refuted, and `C > 5/2` is consistent. The program checks both
directions (`a_competitor_refutes_an_exclusion_iff_C_is_at_most_its_distance_exponent`).

**The decision.** note 178's constructive constant is `C > p + 4 >= 4`, which exceeds both `3/2`
and `5/2`. So the circular tuple is **outside** the excluded ball and does **not** refute note
178. Nor note 182: note 182's conclusion is conditional on `|Proj e| >= eta`, a gate the circular
crossing fails (section 3); a counterexample to a conditional statement must satisfy its
hypothesis. note 178's statement is also an existential over `C`, and a small `C` being refuted
does not refute the existential. The program checks both points.

**No truncation refutes it either (new here).** The natural sharper competitor is a truncation of
the record's asymptotic series, which is what the "asymptotic-series" strategy of the group brief
supplies. Writing the series in `R^(-1/2)`, a truncation accurate to `R^(-C)` needs terms up to
order about `2C`, and each term `a_k R^(-k/2)` is algebraic of height `R^k` (`a_k` of bounded
height; `R^(-k/2)` is a rational of height `R^(k/2)` for even `k` and the root of a polynomial of
height `R^k` for odd `k`), so the truncation has height at least `R^(2C)` up to a factor fixed by
the masses. note 178's exclusion covers
heights `<= R^H` with `C > 2H + 5` (the ceiling of
[r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md)), so `2C > H`: the truncation's height
exceeds the excluded grid and it is not in the excluded ball. The program checks `2(2H + 5 + 1) >
H` for `H = 0, 1, 4, 10` (`no_asymptotic_truncation_of_the_record_refutes_the_obstruction`). So the
grid ceiling also blocks the asymptotic-series competitor, and `O` is not refuted by it. (The
audit's refutation "`X(R)` is not a power series", `B-NONH-AUDIT.md` section 5, is the same fact
from the other side: the record has only an asymptotic expansion, so its truncations are not the
record itself, and by the height count they cannot be the competitors the exclusion forbids.)

**What the circular tuple does say.** It gives only the fixed lower bounds `C > 3/2` (reduced
record) or `C > 5/2` (`e`-component), both below note 178's `C > p + 4`. So it does not force `C`
to diverge as `eta -> 0`; the difficulty of `O` is the first-leg separation, not the circular
tuple.

## 5. `O` is sharpened: off the exact degeneracy set it is the first leg, on it the P2 question

`O` (r5 section 5) asks for a version of the notes 132/178/182 obstruction holding at every
integer `R >= R_0` along a zero-speed departure whose limiting binary is circular, where the
eccentricity is of exact order `R^(-p)`, `p >= 5/2`, or a proof that none exists. By section 3
the gate fails, and by section 4 nothing refutes the obstruction. Two pieces remain, and the
second is new here.

**Off the exact degeneracy set, `O` is the first-leg separation.** The first-leg fate on the
radial circular family is the sign of the outer energy limit `B_inf`, and
[b4-r-return-statement-p-radial-circular](b4-r-return-statement-p-radial-circular.md) evaluates the
first nonzero coefficient: at the boundary layer `z^2 - 2K = O(R^-2)`,
`B_inf = Phi / R^3 + O(R^(-9/2))` with `Phi = (z^2 - 2K) R^2/2 + b6` and
`b6 = -G m3 mu a^2 (1 - 3 e3^2)/4`. Away from the magic angle `e3^2 = 1/3`, `b6 != 0`, so off the
order-six tie set `{Phi = 0}` one fixed order (six) separates escape from return; on `{Phi = 0}`
the next order, nine, separates by `Psi` (that leaf section 7). Composed with the transfer
([r2-g6-r-note179-sec5](r2-g6-r-note179-sec5-descent-and-transfer-to-178.md), Theorem T), the
obstruction then holds with `C > p + 3` (plane) / `p + 4` (space), `p` the deciding clock order. So
off the exact degeneracy set `{B_inf = 0}` (where the deciding order is unbounded) `O` follows from
the first-leg orders just stated, conditional on that leaf's model J1-J5 and its two named sorries,
plus the transfer.

**The transfer needs the subpower gate at the circular exponent.** FL-eq, the transfer's first
input, is stated in
[r2-g6-r-note179-sec5](r2-g6-r-note179-sec5-descent-and-transfer-to-178.md) with a **fixed** gate
`eta` (and its transfer assumes `e_inf > 0`), and in
[b4-r-return-fl-eq-sp-g131-descent](b4-r-return-fl-eq-sp-g131-descent.md) with note 126 section 4's
**subpower** floor `(r - A)^2 + D^2 >= R^(-alpha)` for a given `alpha > 0`; that leaf's correction
(its section 7.2) records that the circular case satisfies the subpower floor and is covered at the
level of the first-leg test, while the exponent `alpha` of the descent stays ineffective. At the
circular crossing `(r - A)^2 + D^2 ~ e^2`, so with the eccentricity of order `R^(-p)` the floor
needs `alpha >= 2p`: `alpha >= 5` for the unequal `p = 5/2`, `>= 6` for the equal-mass `p = 3`
(section 2), and `>= 3` for note 41's `p = 3/2` (note 182's last paragraph). Note 126 section 4
proves such a version exists for **some** ineffective `alpha > 0` (its descent takes `alpha = 1/j`,
so the exponents it reaches are the reciprocals `1/j <= 1`, not `5`); whether the needed
`alpha >= 5` (or `>= 6` at equal masses, `>= 3` from note 41) is available is the precise
residual. This is the one named `sorry` of the program.

**On the exact degeneracy set, `O` is the P2 equality question.** The order-six coefficient
`Phi = D R_s^2 + b6` vanishes on the leading-order tie set `{Phi = 0}`, but that set is **not** the
P2 equality stratum: on it the fate is still decided, at order nine, by `Psi`
([b4-r-return-statement-p-radial-circular](b4-r-return-statement-p-radial-circular.md) section 7).
The set on which **no** fixed order separates is the exact degeneracy set `{B_inf = 0}`, which is
exactly P2's equality stratum `{Delta = 0} = {v = v*}`
([b4-r-return-p2-boundary-interface](b4-r-return-p2-boundary-interface.md) section 2, the corrected
form: the certificate reads the limit `B_inf`, not the section value). The section-energy stratum
`{B_s = 0} = {D = 0}` (with `D = 2 S B_s`) is a **different** stratum, shifted from `{B_inf = 0}`
by the tidal correction `-b6/S^3` and disjoint from it off the magic angle (that leaf section 3);
identifying it with the equality stratum is exactly the error that leaf corrects. On `{B_inf = 0}`
no fixed order separates the outcomes, and that leaf shows node R at the circular limit **is** the
P2 existence-and-certificate question, with every in-repo shortcut either the definitional
relabelling or refuted. The program re-checks the identity `D = 2 S B_s` and `{B_s = 0} = {D = 0}`
(`the_section_energy_stratum_is_the_b4x_functional_over_two_S`); it does **not** identify
`{B_s = 0}` with the equality stratum. So `O` on the exact degeneracy set is not an arithmetic
statement about the circular tuple; it is the P2 equality there.

**Summary of the sharpening.** `O` is not a single reduction to `P`. It is: (i) off the exact
degeneracy set `{B_inf = 0}`, implied (conditionally) by the first-leg separation (order six off
`{Phi = 0}`, order nine on it) and the transfer; (ii) on `{B_inf = 0}`, identical to the P2
equality question. Neither (i) nor (ii) is proved here. The circular endpoint is not decided; node
R and M0 do not close.

## 6. What is shown, what is not

**Shown by the program (exact, Fractions, no floats; 15 theorems):** the exponent comparisons of
sections 3 and 4; the clock-condition separation; the `nu = ps b > b` arc-order obstruction; the
corrected self-refutation direction and the note 178 comparison; the asymptotic-truncation
height-ceiling non-refutation; the tail constant `c_J^2 = 8/(27K)` and the `L/Q` rate comparison;
the Kepler circular identity on samples and the degree-4 algebraicity of `L_circ^2`; the
reduced-record distance exponents; the `D = 2 S B_s` identity of the section functional with the
b4-x `D`.

**Shown by hand here:** the discharge of `L` and `Q` (section 1); the `A/B` interface (section 2);
the decision on the note 182 sections 1-2 join (section 3); the decision on the circular tuple and
its truncations (section 4); the sharpening of `O` (section 5).

**Not shown (named `sorry`s):** one,
`the_circular_first_leg_residual_after_the_forcing_and_the_leading_order` (the subpower-gate
transfer off the exact degeneracy set; the P2 equality on it). The two standard-calculus steps of the tail
calculus are named in that leaf, not here; `S-sp`, `N1`, `N2` are named in the
forced-eccentricity leaf, not here.

**Not claimed:** that `O` holds or fails; that the exact degeneracy set is empty or nonempty; that a zero-speed
parabolic departure occurs from any rational start; that the circular limit is excluded; that
notes 129/132/178/182 are true; that node R or M0 closes. The circular endpoint is not decided.

## 7. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-r-return-circular-limit-sorries.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-circular-limit-sorries.chem.py
uv run ruff check three_bodies/leaves/b4-r-return-circular-limit-sorries.chem.py
uv run ruff format --check three_bodies/leaves/b4-r-return-circular-limit-sorries.chem.py
```

Recorded exactly: `not finished (15 theorems; resting 1 on sorry)` for both `chemlean` calls;
`--sorries` lists exactly one:

    the_circular_first_leg_residual_after_the_forcing_and_the_leading_order

the `@main` prints the four lines quoted above its definition. `ruff check` reports
`All checks passed!`; `ruff format --check` reports `1 file already formatted`. No float run. The
general-theorem check `--sorries three_bodies/general_theorem.chem.py` was also run after this
edit: `not finished (10 theorems; resting 1 on sorry, 9 on assumptions)`, listing its one open
item `what_is_left_is_open`. No node closes.
