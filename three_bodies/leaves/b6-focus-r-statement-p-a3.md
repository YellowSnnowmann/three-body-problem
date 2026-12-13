# b6-focus-r-statement-p-a3: the exact circular first-leg separator

Independent attempt 3/3 on the exact child **statement P** of node R of
[`LEAF_B.md`](../../LEAF_B.md): *the sub-threshold circular first-leg separator.* Parent R is the
arithmetic route of [b4-x-integration-r-node](b4-x-integration-r-node.md); R's circular branch is
the `e_inf = 0` first leg, and P is its open core there.

**Exact residual.** Prove the exact circular first-leg separator with a **computable decision**,
not only an enclosure.

**Status: reduced, with a precise blocker.** `strict_closed = false`. This file does not prove P.
It does four things that the committed corpus leaves do not:

1. It fixes the exact object: the separator is the sign of the outer-energy limit `B_inf`, the
   family is the sub-threshold circular one, and "computable decision, not only an enclosure" is
   made a definition (§0). The definitions show the residual is exactly *bounded order + uniform
   margin*, not an inequality to be improved.
2. It proves the **frozen-`e3` averaged cascade is never flat** (§2): by the addition theorem the
   degree-`l` average is `P_l(0) P_l(e3)`, so the first nonzero averaged multipole is `l = 2`
   (order `s^6`) or `l = 4` (order `s^10`) for **every** direction. Checked exactly in the
   program.
3. It finds a **new gap in the existing order-nine claim** (§3). The section coefficient
   `Phi(S) = D(S)S^2 + b6(e3(S))` is not constant. Under the leaf's own tail rate J3,
   `e3(S) = e3_inf + O(S^(-3/2))`, so `b6(e3(S))/S^3` carries a term
   `b6'(e3_inf) . (e3(S) - e3_inf)/S^3 = O(S^(-9/2))` — the **same order** as the oscillating
   quadrupole. So the order-nine coefficient on the tie set is **not** `Psi` alone. The corpus
   computes only `Psi`; the variation is not computed (and is even earlier if the outer direction's
   rate is the parabola's `S^(-1/2)`). The claim "order nine decides by `Psi`" in
   [b4-r-return-statement-p-radial-circular](b4-r-return-statement-p-radial-circular.md)
   §7 is therefore **not established as written**.
4. It proves the **enclosure/decision arithmetic** (§4): a bounded-order exact test works iff the
   first nonzero order is bounded and separated by a uniform margin. An enclosure decides only
   above its width, and the tie set `{B_inf = 0} = Sigma` is nonempty, so no enclosure can decide
   there. The residual is a genuine decision problem, not an interval-width problem.

The precise blocker is in §5. No node closes and no rational start is decided.

## Sources and read status

| Source | Status |
| --- | --- |
| [b4-x-integration-r-node](b4-x-integration-r-node.md) (parent R), [b4-r-return-statement-p-radial-circular](b4-r-return-statement-p-radial-circular.md), [b4-r-return-radial-circular-p](b4-r-return-radial-circular-p.md) | **read in full** |
| [r2-g6-r-circular-below-threshold-obstruction](r2-g6-r-circular-below-threshold-obstruction.md), [r5-circular-limit](r5-circular-limit.md), [b4-r-return-circular-limit-sorries](b4-r-return-circular-limit-sorries.md) | **read in full** |
| [b4-r-return-p2-boundary-interface](b4-r-return-p2-boundary-interface.md) | **read**: header and sections 0-3; sections 4-5 not read |
| `LEAF_B.md` (node R and P rows), `CONTINUE.md` (opening), `three_bodies/leaves/README.md` (opening) | **read** |
| [r6-forced-eccentricity](r6-forced-eccentricity.md) | **section headings only**; its order `R^(-5/2)` is used only as a citation |
| [b4-r-return-tail-calculus](b4-r-return-tail-calculus.md) | **read in part** (T3, T4 lines) |
| notes 41, 125, 129, 130, 132, 178, 181, 182 | **not read directly.** Used only as quoted in the leaves above; nothing here rests on their content |
| Any paper outside the repo (Kozak, Lidov, Naoz, Chazy, McGehee, GMPS, BFM, Pila-Wilkie) | **none read.** None used |

Joins made by reading, checked by no program here:

* **J1 (model).** The outer body obeys `Y'' = -K Y/R^3 + W`, `K = m + m3`, `W` the tidal
  acceleration, and the tidal force is the multipole series of the circular inner pair
  (`l = 2` quadrupole, `l = 3` octupole, `l = 4` hexadecapole). Read from statement-p J1-J2.
* **J2 (averaged energy).** Along the phase-averaged dynamics `B_inf = B_s + Ubar(Y_s)` with
  `Ubar` the phase-averaged tidal potential, so the accumulated tide is computed without a
  term-by-term integral. Read from statement-p §2 (J5).
* **J3 (tail rate).** `e3(S) = e3_inf + O(S^(-3/2))` and `a(S) = a_inf + O(S^(-3/2))` on a
  zero-speed departure. Read from statement-p J3, from the tail calculus (T4). **This rate is the
  one input the new drift correction uses.**
* **J4 (averaging remainder).** `|Osc| <= C S^(-9/2)`, the non-stationary-phase estimate of
  statement-p §6, applied to the quadrupole harmonic; the octupole is smaller.
* **J5 (ring average).** By the addition theorem `(1/2 pi) int P_l(rho cos theta) d theta =
  P_l(0) P_l(e3)` with `rho^2 = 1 - e3^2`; the only analytic input is the exact uniform-circle
  moments `<cos^2> = 1/2`, `<cos^4> = 3/8`. The program checks the resulting polynomial identity
  on exact data.

No float run is used. Every number in the program is an exact `Fraction`.

**Relation to the sibling attempts.** [b6-focus-r-statement-p-a1](b6-focus-r-statement-p-a1.md)
and [b6-focus-r-statement-p-a2](b6-focus-r-statement-p-a2.md) appeared in the worktree while this
attempt ran; its derivations were made without them and are recorded as written. They reach the
same reduction independently: the separator is `sign(B_inf)`, and a uniform fixed-order decision is
equivalent to a positive lower bound `inf |B_inf| > 0` (a1 Theorem 3) or to the record family
missing `Sigma` (a2 items 2-3). Section 4 below records the same equivalence, with credit to a1.
Two differences matter. (i) a1 refines the boundary layer by `S_6` and `S_9` with `Phi` treated as
constant; §3 here shows that `Phi = Phi(S)` is **not** constant, so the `S_9` refinement is
incomplete. (ii) a1 Theorem 4 shows the full velocity box always straddles `Sigma`, so P is false
as a universal statement over the box; this is consistent with §5 here, where the child is open
only for the specific record family's avoidance of `Sigma`.

## 0. The exact object

Fix masses `m1, m2, m3 > 0`, `G = 1`, `E < 0`, NOHIT with floor `d`, and a fixed last pair.
Jacobi variables: inner pair `(q, u)`, outer `Y, V`, `R = |Y|`, `S` a section radius. Write
`s = R^(-1/2)`. The **outer energy** is

    B = V^2/2 - K/R,     K = m + m3,

and `B_inf = lim_{R->inf} B` along the outgoing leg (the limit exists, `dB/dR = e.W = O(R^-4)`).
The **fate** of the leg is `sign(B_inf)`: `> 0` fast escape, `= 0` parabolic, `< 0` turn and
return.

**Statement P** (r2 §5; read in full in the parent). Unequal inner masses, a compact family with
spin slack, the note-125 velocity box, polynomial input height, outer data radial at leading order
`|e x z|^2 = O(1/R)` (equivalently `h` bounded), in space `|Proj e| >= eta`, `e3 != 0`, and **no**
lower bound on the inner angular momentum `H`. Then one fixed clock order separates permanent fast
escape from a turn and re-entry for all large `R`.

**The exact circular first-leg separator.** On the sub-threshold circular family `F` (the `e_inf = 0`
inner limit, radial outer data, no `H` floor), the separator is the map

    Sep: F -> {+1, 0, -1},    Sep(x) = sign(B_inf(x)).

P says `Sep` never takes the value `0` on `F` and that `Sep` is decided by a fixed finite clock
order (a fixed list of coefficients in the `s`-expansion; §4 makes this exact).

**The clock-order expansion.** For a fixed start its record is the one-parameter family of section
states `x_S`, indexed by the section radius `S`; the compact family `F` collects the starts. Write
`s = S^(-1/2)`. The leaves define the clock order by an asymptotic expansion
`B_inf(x_S) = sum_{k>=0} c_k(x_S) s^k` on the boundary-layer family (statement-p (7.1),
radial-circular-p §4.2), with the coefficients continuous in the start. This file **uses that
expansion as the definition of "decided at order `k`"** and does not re-derive it; the derivation
is upstream (J1-J4). The residual is about the size of the first nonzero `c_k`, not about the
convergence of the series.

**Two readings of the residual.**

* **(P-math)** The mathematical statement P: `Sep(x) != 0` on `F`, decided at a bounded order with
  a margin.
* **(P-compute)** A **computable decision**: an algorithm that, on an exact description of `x`,
  terminates and returns `Sep(x)` — not an interval `[lo, hi]` with `B_inf(x) in [lo, hi]`.

§4 proves these are equivalent, given the expansion. So the residual is not ambiguous: it is the
missing bounded-order-and-margin statement of P, and an enclosure is structurally weaker.

## 1. What the corpus supplies

The existing leaves give, conditional on J1-J5:

    B_inf = A(x) + Osc(x),      A(x) = B_s(x) + Ubar(Y_s(x)),     |Osc(x)| <= C S^(-9/2),   (1.1)

where `A` is the exact averaged functional read at the section state and `Osc` is the accumulated
oscillating tide. `A` is **algebraic in the section data**: `B_s = (z^2/2 - K)/S`, and
`Ubar(Y_s) = kappa_2 a_2(e3)/S^3 + kappa_4 a_4(e3)/S^5 + ...` with `kappa_l > 0` fixed by the
masses and `a_l` the dimensionless ring averages of §2. Each averaged term vanishes exactly when
`a_l` does (the overall gravitational sign is common), and the leading averaged energy coefficient
is `b6 = -C(1 - 3e3^2) = -4 C a_2(e3)`, with `C = G m3 mu a^2/(4 mu3) > 0` (statement-p §4). The
oscillating quadrupole coefficient the corpus writes is

    Psi = (9 C (1 - e3^2) sqrt(2K)/(2 n)) sin(2 phi_s - 2 psi),   (order s^9)     (1.2)

(statement-p §5). The oscillating quadrupole is the only order-nine term the corpus computes.
`{B_inf = 0} = Sigma` is exactly P2's equality stratum, and `Sigma` is **nonempty** (the critical
speed `v*` exists as the boundary between the turn set and the fast-escape set; p2-boundary-
interface §2, read).

Thus (1.1) is a rigorous **enclosure**: `B_inf in [A - C S^(-9/2), A + C S^(-9/2)]`. The residual
asks to turn it into a decision.

## 2. The frozen-e3 averaged cascade is never flat (new, checked)

The phase-averaged tide is the ring average of the multipole expansion. With `e` the outer unit
direction and `n(theta)` the circular inner direction, `n.e = rho cos(theta - alpha)`,
`rho^2 = 1 - e3^2`, and by the addition theorem (J5)

    <P_l(n.e)> = P_l(0) P_l(e3).                                              (2.1)

For the two lowest even degrees, using `<cos^2> = 1/2`, `<cos^4> = 3/8`, and writing
`P_4(e3) = (35 u^2 - 30 u + 3)/8` in terms of `u = e3^2`:

    a_2(u) = (1 - 3u)/4,          u = e3^2,                                   (2.2)
    a_4(u) = P_4(0) P_4(e3) = (3/8) (35 u^2 - 30 u + 3)/8 = (105 u^2 - 90 u + 9)/64.   (2.3)

**Proposition 2.1 (proved, program).** `a_2(u) = 0` iff `3u = 1` (the magic angle). At `3u = 1`,
`a_4 = -7/48 != 0` (equivalently `P_4(1/sqrt 3) = -7/18`). Hence `a_2` and `a_4` have **no common
zero**: for every direction `e3` in `[-1, 1]` at least one of `a_2, a_4` is nonzero.

Program: `the_quadrupole_ring_average_is_P2_zero_times_P2_of_e3`,
`the_hexadecapole_ring_average_is_P4_zero_times_P4_of_e3`,
`the_averaged_quadrupole_vanishes_exactly_at_the_magic_angle`,
`at_the_magic_angle_the_averaged_hexadecapole_is_minus_seven_over_forty_eight`,
`the_two_averaged_multipoles_never_vanish_together_on_the_sphere`.

**Reading.** The **frozen-`e3`** averaged cascade terminates: the first nonzero averaged multipole
is `l = 2` (order `R^-3 = s^6`) off the magic angle, and `l = 4` (order `R^-5 = s^10`) at it. So
the averaged tide by itself is never identically flat. This corrects a tempting misreading of the
"flat complement": flatness cannot come from the averaged multipole sequence alone. It must come
from the phase-dependent (oscillating) terms and from the **drift** of the slow variables, §3.

## 3. The drift correction: order nine is not `Psi` (new, checked; the precise gap)

The corpus treats the section coefficient `Phi` as a constant and writes
`B_inf = Phi/S^3 + Psi/S^(9/2) + O(S^-5)` (statement-p (7.1)). But `Phi` is itself a function of
the section: `Phi(S) = D(S) S^2 + b6(e3(S))` with `D(S) = z(S)^2/2 - K`. Its limit `Phi(S) -> Phi_0`
is the order-six coefficient, and its **variation** `Phi(S) - Phi_0` is a further contribution that
the corpus does not compute. Under the leaf's own rate J3,

    e3(S) = e3_inf + delta(S),    delta(S) = O(S^(-3/2)),                     (3.1)

so

    b6(e3(S))/S^3 = b6(e3_inf)/S^3 + b6'(e3_inf) delta(S)/S^3 + O(delta^2/S^3)
                  = b6(e3_inf)/S^3 + O(S^(-9/2)),                              (3.2)

and `b6'(e3_inf) = 6 C e3_inf`, which is **nonzero at the magic angle** `e3_inf^2 = 1/3`. The
variation sits at `S^(-9/2)` — exactly the order of `Psi` in (1.2). (This is the cleanest case; if
the true rate of the outer direction were the parabola's slower `S^(-1/2)` for `h != 0`, the same
variation would land even earlier, at order seven, so no choice of rate removes it: the point is
that `Phi(S)` is not constant.) So the complete order-nine coefficient is

    c_9 = Psi + b6'(e3_inf) . c + (variation of D through D(S) S^2) + ... ,    (3.3)

where `c = lim S^(3/2) delta(S)` is the drift coefficient, and `a(S) = a_inf + O(S^(-3/2))`
contributes the same way. The `D(S) S^2` variation is a further uncomputed term (of order at most
nine if it converges at the J3 rate). The corpus computes only the first term `Psi`; it computes
neither `c` nor the `D`/`a` variations, and does not bound them.

Program: `the_drift_of_the_direction_puts_the_quadrupole_at_order_nine`,
`the_drift_shift_is_three_powers_of_s`,
`the_drift_term_and_the_oscillating_quadrupole_are_the_same_order`.

**Consequence.** The statement in statement-p §7 that "on the tie set `Phi = 0`, order nine
separates by `Psi`" is true only in the **frozen-section** approximation, where `Phi` is treated as
constant. With the leaf's own rate J3, there is a same-order variation. Since `Psi` itself already
vanishes on the codimension-one phase set `sin(2(phi_s - psi)) = 0`, the sign of `c_9` cannot be
inferred from `Psi` alone: the variation can cancel or reverse it. This is a gap in the existing
proof, not a refutation of P.

The same counting applies generally: a variation of a slow variable at rate `s^m` shifts a
coefficient at `s^k` to `s^(k+m)`. The order-nine variation therefore comes from the order-six
quadrupole; the order-ten averaged hexadecapole `a_4` is not reached by a variation of order three
(the quadratic pair has no dipole, and the octupole average vanishes by parity, so there is no
order-seven term to shift). This is consistent with
§2, but it does **not** rescue order nine: the corpus must supply `c` (and the `a`-drift), or the
order-nine sign is undetermined.

## 4. Enclosure versus decision (proved arithmetic, and the equivalence)

Keep the form `B_inf = A + Osc`, `|Osc| <= w = C S^(-9/2)`.

**Proposition 4.1 (enclosure).** The interval `[A - w, A + w]` certifies a strict sign iff
`|A| > w`. If `|A| <= w` it contains both signs and certifies nothing; in particular a positive-
width enclosure can **never** certify `B_inf = 0`.

Program: `an_enclosure_decides_exactly_when_the_signal_exceeds_the_width`,
`a_positive_width_enclosure_at_zero_straddles_and_decides_nothing`.

**Proposition 4.2 (bounded-order exact test).** Suppose the `s`-expansion has coefficients
`c_k(x)`, the first nonzero index is `k0 <= K`, and `|c_{k0}(x)| >= m > 0` uniformly on `F`. Then for
all small `s` the tail `C s^(K+1)` is dominated by the signal `m s^(k0)`, because
`K + 1 - k0 >= 1 > 0`; hence `sign(B_inf(x)) = sign(c_{k0}(x))`, decided by exact arithmetic on
finitely many coefficients.

Program: `a_bounded_order_exact_test_needs_a_uniform_margin`,
`the_exponent_gap_k_plus_one_minus_k0_is_positive`,
`the_first_nonzero_coefficient_decides_at_small_s`.

**Theorem 4.3 (the residual is exactly bounded order + uniform margin; hand).** This is the same
equivalence as [b6-focus-r-statement-p-a1](b6-focus-r-statement-p-a1.md) Theorem 3, stated in the
clock-order variables. On a compact family `F` with continuous coefficients `c_k` and a uniform
tail bound, a uniform exact decision of `Sep` with a computable modulus in `x` exists at a fixed
order `K` **iff** (i) every `x` has some `c_k(x) != 0` with `k <= K`, and (ii)
`m_K = inf_F |c_{k0(x)}(x)| > 0`.

*Proof.* (if) is Proposition 4.2. (only if) Suppose (i) fails: some `x` has `c_1 = ... = c_K = 0`;
then the first `K` terms give no sign and the decision must use a higher order, so no fixed `K`
works. Suppose (ii) fails: there are `x_n` with `|c_{k0}(x_n)| -> 0`, `k0(x_n) <= K`. Since `F` is
compact and the `c_k` continuous, pass to a subsequence with `k0(x_n) = k*` fixed; then
`c_1 = ... = c_{k*-1} = 0` at the limit `x_*` and `c_{k*}(x_*) = 0`, so the first nonzero order at
`x_*` is `> k*` (or none exists below `K`). At each `x_n`, the order-`K` truncation is
`c_{k*} s^{k*} +` (higher terms). Because `c_{k*}(x_n) -> 0` while the tail bound `C s^{K+1}` is
fixed once `s` is fixed, choose `n` with `|c_{k*}(x_n)| s^{k*} < C s^{K+1}`; then the truncation's
sign need not equal `sign(B_inf(x_n))`, so no fixed-order, fixed-precision test decides all of
`F`. Hence a uniform fixed-order decision needs (ii). ∎

**Corollary 4.4.** "Computable decision, not only an enclosure" is exactly the conjunction
(i)+(ii). An enclosure without a uniform margin is Proposition 4.1 at `|A| <= w`; it is not a
decision. Because `Sigma = {B_inf = 0}` is nonempty (§1), an enclosure of `B_inf` at a point of
`Sigma` can never decide, and the sign is discontinuous there. Only exact algebra on the complete
coefficients, or a proof that `F` misses `Sigma` with a margin, can decide.

This is why the residual cannot be closed by improving constants or shrinking an interval: the
missing object is a bound on the deciding order and its margin.

## 5. The precise blocker, and what would close it

**Blocker.** Let `c_k(x)` be the complete coefficients in `B_inf = sum_k c_k(x) s^k` on the
sub-threshold circular family `F`.

* **(B1) Order nine is incomplete.** `c_9 = Psi + b6'(e3_inf) c + ...` (3.3); the corpus computes
  `Psi` but not the drift coefficient `c` (or the `a`-drift). The sign of `c_9` is therefore not
  determined by the corpus. On the tie set `{Phi = 0}`, where the order-six term vanishes, this is
  the deciding order.
* **(B2) The order beyond is not controlled.** The tie set `{Phi = 0}` is codimension one and
  contains the exactly parabolic launches (`z^2 = 2K`). On it, if `c_9 = 0` (the phase tie set
  `sin(2(phi_s - psi)) = 0`), the next nonzero coefficient decides. The averaged hexadecapole
  `a_4` is nonzero at the magic angle (§2); away from the magic angle `a_4` can vanish at its own
  roots `P_4(e3) = 0`, a further codimension-one set on which the order-six term had to be tuned
  away (`Phi = 0`). The oscillating/forced terms at the orders beyond are not computed. There is
  no proved bound on the deciding order over `F` and no proved uniform margin. This is the
  no-flat algebraic-arc descent on the radial small-`H` strip that the parent leaves name as the
  open core.
* **(B3) No enclosure can substitute.** By Corollary 4.4, an enclosure decides only above its
  width, and `Sigma` is nonempty. So the child cannot be closed by a validated interval; it needs
  the decision of §4, i.e. (i)+(ii).

**What would close the exact child.** One of:

1. Compute the complete `c_9` (the drift coefficient `c` and the `a`-drift), and prove
   `|c_9| >= m > 0` on the tie set off the phase set; then the deciding order is nine there and
   §4 applies. This is a finite computation on the tail calculus, not a new mechanism.
2. Prove the uniform bounded-order-and-margin statement (i)+(ii) on `F`, for example by a
   no-flat algebraic-arc descent: every admissible algebraic arc on the radial small-`H` strip has
   a first nonzero coefficient of bounded order and a uniform margin. Then `Sep` is a finite
   semialgebraic test and is decidable by real-algebraic decision (the corpus's
   `a6-parametric-family-qe` / effective-semialgebraic-QE interface; **not** used here).
3. Exhibit an arc in `F` with `c_k = 0` at every computed order (a flat arc), which would make the
   "one fixed clock order" reading of P false for that arc and force the dichotomy of
   [b4-r-return-radial-circular-p](b4-r-return-radial-circular-p.md) §5 as the replacement. No
   such arc is constructed here.

None of these is done. So P remains open on the tie set, and this attempt returns a **precise
blocker**: the order-nine coefficient is incomplete by a same-order drift term, and the order
beyond is unbounded in the corpus.

## 6. What is shown, what is not, and the checks

**Shown exactly by the program (18 theorems, 2 conditional on their `given` hypotheses, no
`sorry`).**

* the ring-average identities `a_2 = P_2(0)P_2(e3)`, `a_4 = P_4(0)P_4(e3)` on exact data, and
  that both depend on `e3` only through `u = e3^2` (§2);
* the magic angle `a_2 = 0`, the value `a_4(1/3) = -7/48 != 0`, and that `a_2, a_4` never vanish
  together (§2, Proposition 2.1);
* the multipole order table `6 < 9 < 10 < 11` in `s` and `-3 > -9/2 > -5 > -11/2` in `R` (§3);
* the drift arithmetic: `e3(S) - e3_inf = O(S^(-3/2)) = O(s^3)`, so the quadrupole drift lands at
  `S^(-9/2)`, the same order as the oscillating quadrupole (§3);
* the enclosure/decision arithmetic of Propositions 4.1 and 4.2 (§4).

**Shown by hand here:** the definitions of §0 and the equivalence of Theorem 4.3 / Corollary 4.4
(with the compactness argument). The compactness argument uses only continuity and compactness,
stated explicitly.

**Not shown, and not claimed:** that P holds or fails on `F`; that `c_9` is nonzero or has a
definite sign; that the deciding order is bounded; that `Sigma cap F = empty`; that the notes
129/130/181/182 are true; that any rational start is a circular first-leg departure; any closure
of node R.

**Not a weakening.** No bound is widened, no case dropped. The statement P is made *more*
precise: it is the conjunction (i)+(ii) of Theorem 4.3, and the new drift term (3.3) shows the
corpus's "order nine = `Psi`" is incomplete.

Checks run (from the worktree root):

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b6-focus-r-statement-p-a3.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-r-statement-p-a3.chem.py
uv run ruff check three_bodies/leaves/b6-focus-r-statement-p-a3.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-r-statement-p-a3.chem.py
```

Recorded exactly. `chemlean` prints four `@main` lines then
`ok (18 theorems; resting 2 on assumptions)`; `--sorries` prints the same and lists nothing (no
`sorry` in the file); `ruff check` prints `All checks passed!`; `ruff format --check` prints
`1 file already formatted`. The two "assumptions" are the `given` hypotheses of
`the_two_averaged_multipoles_never_vanish_together_on_the_sphere` and
`the_exponent_gap_k_plus_one_minus_k0_is_positive`. No float run. `--sorries
three_bodies/general_theorem.chem.py` was not run: no file there changed.
