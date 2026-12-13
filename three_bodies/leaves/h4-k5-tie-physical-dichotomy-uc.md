# h4-k5-tie-physical-dichotomy-uc: the physical dichotomy on U_c

Leaf `h4-k5-tie-physical-dichotomy-uc` (serves core k5-tie / residue U_c of
[h77](h77-degenerate-apsidal-cases.md), kind impossibility, tractability 1/5).
Program: [h4-k5-tie-physical-dichotomy-uc.chem.py](h4-k5-tie-physical-dichotomy-uc.chem.py)
(18 theorems, 12 of them on assumptions, 6 `sorry`; the exact runs are in section 10).

**Status: reduced.** The dichotomy is not proved. What is shown by hand is that the four
alternatives are **exhaustive** (section 4, elementary; not the hard part), that each
alternative reduces to a named open piece already in the tree (section 5), and that the
falsification-first minimal-counterexample programme stops at exactly the same open piece
(section 6). No formal counterexample is produced, and no physical U_c counterexample is
constructed. Grazing and tangential launches are the two exceptional sets where the test
does not end; they are not discarded (section 7). The two possible refutations have
different consequences and must not be conflated (section 8).

I read the program and `--sorries` on it (section 10). The full test suite, `ruff` and
`--sorries` on `general_theorem.chem.py` were not run here; those belong to the final judge.

## 1. Joins made by reading (no program checks them)

These are the readings this leaf rests on. Each is either a definition I copied from a note
I read, or a join I did not re-derive.

1. **Units and symbols** of [note 95](../notes/95-b-forced-pair.md) sec 1: `G(m1+m2)=1`,
   floor and hit size one, `K = 1+gamma`, `gamma = m3/(m1+m2)`, `rho = lambda/K`,
   `nu = m1 m2/(m1+m2)^2`, `lambda = gamma/nu`, `s = q x u`, `h = Y x V`,
   `eps = |u|^2/2 - 1/r`, `B = |V|^2/2 - K/R`, `L = s + rho h`, `E = eps + rho B - Psi`,
   `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]`. Read at 95 sec 1; not re-derived.
2. **U_c is the low-spin plunge.** [h77](h77-degenerate-apsidal-cases.md) sec 4 defines
   `U_c = { Y.V = 0, S T <= C0 (ln S)^(2/3) }`, with `S = |Y|`, `T = |N x z|^2 = |Y x V|^2/S`,
   `z = sqrt(S) V`, `N = Y/S` (join 4 of h77, from [note 185](../notes/185-b-shrinking-band.md)
   (2)). At an apocentre `Y.V = 0`, so `|V|^2 = T/S` and `|h|^2 = S T`. Read at h77 sec 4 and
   [r2-g6b](r2-g6b-low-spin-plunge-Uc.md) sec 0; not re-derived. The task's `T = |YxV|^2/S^2`
   is wrong by one power of `S` (r2-g6b sec 0); I use `|YxV|^2 = S T`.
3. **The apse equation.** `2 B R^2 + 2 K R = h^2` at an apse, the roots
   `R = (K +- w)/(-2B)`, `w^2 = K^2 + 2 B h^2`, and `S1 = |Y(z1)|` at a return. Read from the
   program of [r3-k9-uc-uc-near-exact-test-and-statement](r3-k9-uc-uc-near-exact-test-and-statement.md)
   sec 6; the program here re-checks the scalar part.
4. **The first-return map Phi** on the apocentre section `Sigma = {Y.V = 0, d(Y.V)/dt < 0}`,
   and the exact test `HIT1 = HIT(N)` with the rational horizon `N = O(S^(3/2))`, are read from
   [r3-k9-uc-uc-near-exact-test-and-statement](r3-k9-uc-uc-near-exact-test-and-statement.md)
   sec 2, 3, 6. The Kepler map is a *model* of Phi, not Phi (there sec 6, fact 3).
5. **The kick formula, its size and both signs** are read from
   [r3-k9-uc-uc-kick-formula-and-sign](r3-k9-uc-uc-kick-formula-and-sign.md) sec 3 to 5:
   `delta(B) = -(A_1/rho) sin(alpha)`, `alpha = l0 + 2 varpi`,
   `A_1 = gamma a^2 |Y_1| sqrt(pi) n^(5/2) (2/K)^(5/4) (P/2)^(3/4) exp(-n P^(3/2)/(3 sqrt K))`,
   and the open remainder (Rem) of its sec 6. Only the first order is derived there.
6. **The note-187 formal tie and its repair list** are read from
   [note 187](../notes/187-b-apsidal-reflection.md) in full and the k5 audit of
   [H-ROUND3.md](H-ROUND3.md) (section k5), not re-derived. The scalar identities
   `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du`, `AD+JC = -nl/2`, `A = N.g_+`, `C = N.g_-`,
   `g_sigma = (1,-sigma i,0)/2` are read there and in
   [h77](h77-degenerate-apsidal-cases.md) joins 1 to 3.
7. **The height descent** of [note 186](../notes/186-b-rational-returns.md) sec 4 and the
   arithmetic Lemma 1 of [h77](h77-degenerate-apsidal-cases.md) sec 1: a nonzero rational of
   height at most `S^B` is at least `S^(-B)`. Read at h77 sec 1; the algebra is re-checked here.
8. **Standard facts, textbook, not read:** that the motion exists for all `t >= 0` while every
   gap stays at least one (finite-time blow-up is impossible on the non-collision set); that a
   fixed energy bound plus the floor bounds the velocities. Nothing else rests on them.

## 2. Sources, and whether they were read

* **Read:** the programs and marks of [r3-k9-uc-uc-near-exact-test-and-statement](r3-k9-uc-uc-near-exact-test-and-statement.md),
  [r3-k9-uc-uc-kick-formula-and-sign](r3-k9-uc-uc-kick-formula-and-sign.md),
  [h77-degenerate-apsidal-cases](h77-degenerate-apsidal-cases.md),
  [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md); notes
  [95](../notes/95-b-forced-pair.md) sec 1, [186](../notes/186-b-rational-returns.md) in full,
  [187](../notes/187-b-apsidal-reflection.md) in full; [LEAF_B.md](../../LEAF_B.md) H/H6/H7,
  [H-README.md](H-README.md), [H-ROUND3.md](H-ROUND3.md).
* **Quoted only, nothing rests on them:** notes 183, 184, 185, 100, 128, 129, 130, 181 (taken
  through the leaves above); the k5 r3-* leaves beyond the two named, through H-ROUND3's k5
  section; H-ROUND2.md.
* **Not read, no outside source:** Heggie 1975; Roy and Haddow 2003; Petrosky and Broucke;
  Sitnikov and Alekseev oscillatory motions; any Neishtadt/Lazutkin/Gelfreich/Treschev
  exponentially-small-splitting source. They are named in the kick leaf as what a remainder
  theorem would look like. **I do not claim any of them settles (Rem).** No outside source was
  read for this leaf.
* A float run is evidence, not proof. The only floats in the sources are the runs of r2-g6b
  sec 8 and the kick leaf sec 8, marked as evidence there; nothing here rests on them.

## 3. The statement, made precise (no inherited omissions)

I state the lemma with its own hypotheses, so nothing is inherited silently.

**The class U_c.** Fix rational masses with `m1 != m2`, `G=1`, floor and hit size one. A
launch is in U_c when: its Jacobi data `(q, u; Y, V)` are rational; `Y.V = 0` and
`phi'(0) = |V|^2 + Y.A < 0` (an outer apocentre, falling); every starting pair distance is at
least one; `E <= -1/4`; and `S T <= C0 (ln S)^(2/3)` with `S = |Y|`, `T = |YxV|^2/S`. The
**height hypothesis** is that each absolute reduced numerator and positive denominator of the
input is at most `S^B` for one fixed `B`. This is exactly (1) of note 186 sec 1 with the
transverse-speed bound replaced by the U_c bound on `S T` (r2-g6b sec 0).

**An apocentre-return orbit** is an orbit of an admissible U_c launch, started at its
apocentre, followed through its apocentre returns `S_0 = S, S_1, S_2, ...` for as long as a
return exists (Theorem B of the near-exact-test leaf produces `S_1, B_1, h_1` from the exit
state; `T_1 = 2 S_1 B_1 + 2 K`, so `(S_1,T_1)` and `(S_1,B_1)` carry the same data).

**NOHIT** means no pair ever reaches distance one; **HIT(H)** means some pair distance is `< 1`
at some `t` in `[0, H]`. The general theorem's convention (the near-exact-test leaf sec 2) is
used; HIT and NOHIT are complementary.

**The alternatives.**

* **(A) HIT.** Some pair distance is `< 1` at some `t >= 0` (equivalently a hit of `HIT(N)`
  before the first return, or a later hit).
* **(B) escape certificate.** The orbit departs: `R(t) -> infinity`. A *certificate* is a
  finite object proving it: F2 (positive limiting speed, from a section state with `B_1 >= 0`),
  or P (zero-speed departure). The tree treats these separately (nodes F2 and P).
* **(C) compact future.** `sup_{t>=0} R(t) < infinity`; with the floor and a fixed energy bound
  the whole future state lies in a compact set (node S1/S2).
* **(D) unbounded recurrent.** `limsup R = infinity` and `liminf R < infinity` (points in a
  bounded region of relative position space at arbitrarily late times; note 95 sec 1).

**(L) The lemma.** For every admissible U_c launch, one of (A), (B), (C), (D) holds — with (B)
and (C) *certified*, not merely true — **or** one constructs a verified unbounded recurrent
trajectory (D) satisfying the exact rational-input, NOHIT, energy, floor and height hypotheses.

## 4. The four alternatives are exhaustive (proved by hand; elementary)

This part is not the difficulty, but it fixes what is being asked.

* Under NOHIT and the floor, every gap stays at least one, so the field is smooth on the
  future and the motion exists for all `t >= 0` (join 8). Put `M = limsup_{t->inf} R(t)` and
  `m0 = liminf_{t->inf} R(t)`, both in `[c, infinity]` for some constant `c` (the floor and the
  energy bound keep `R` bounded below; the closest gap is at most `4(1+lambda)` by note 95
  sec 2, so `R` never drops below a fixed constant). `R` is continuous, so both exist.
* If `M < infinity`, then `sup R < infinity` (the future is bounded), which is (C). The energy
  bound `E` and the floor bound the kinetic energy, hence the velocities, so the future is
  relatively compact in the state space: this is the tree's compact-motion case.
* If `M = infinity` and `m0 = infinity`, then `R(t) -> infinity`, which is escape (B) as a
  property. A *certificate* is extra.
* If `M = infinity` and `m0 < infinity`, then the orbit visits a bounded region at arbitrarily
  late times, which is (D).

The three cases of `(M, m0)` are exclusive and cover every continuous `R`. Adding the
complementary pair HIT / NOHIT (a hit is (A)) makes the four alternatives exhaustive as a set
of *possibilities*. **The hard content is that (B), (C), (D) must be certified, and that a
solver must decide which.** That is the decision problem `KM` of the near-exact-test leaf,
restated on U_c. So the lemma is not settled by this exhaustion; it is the same open problem.

**A genuine gap in the task's phrasing.** The tree splits negative-energy, no-hit, no-positive-
speed motions into B (bounded), P (zero-speed escape) and O (large returns). Alternative (B)
as written must therefore include P; if "escape certificate" is read as only F2 (positive
speed), the four alternatives omit the zero-speed final departure, and are then *not*
exhaustive. I read (B) as escape in the broad sense (R -> infinity), certified by F2 or P.

## 5. Each alternative reduces to a named open piece

* **(A) HIT.** Decidable off the exceptional sets by Theorem A of the near-exact-test leaf:
  a certified Euler polygon with a proven a posteriori bound decides HIT or CLEAR, at cost
  finite (exponential in `L H`) and polynomial on a textbook join. Two hand joins (the
  differential inequality and the bootstrap) and two named `sorry`
  (`high_order_integrator_cost_is_polynomial`, `first_pericentre_pass_lies_inside_the_horizon`)
  carry it there. Not available unconditionally here.
* **(B) escape certificate.** F2 from a section exit state is the `sorry`
  `escape_certificate_from_the_apocentre_section_state` of the near-exact-test leaf, repeated
  as a named step here. No proof exists in the tree.
* **(C) compact future.** On U_c the polar-barrier route of H (nodes H4, H5, H41 to H44, and
  the shrinking band H6 of note 185) **does not apply**: the barrier interval contains the
  launch, the hierarchy fails at pericentre, and `p -> 0` is out of reach at every time
  (r2-g6b sec 2b, 3; h77 sec 4). So (C) has no available proof on U_c. This is the honest
  reason U_c is the non-perturbative residue.
* **(D) unbounded recurrent.** The mechanism is the kick of the kick leaf: after a pass of size
  `delta(B) = -(A_1/rho) sin(alpha)`, an intermediate-value argument in the inner phase gives
  phases with `B' in (-S^(-c'), 0)`, so the next apocentre reaches `R >= S^(c')`; recurrence
  needs this for arbitrarily late returns. It needs three open steps: the same-exponent
  remainder (Rem), the lower bound on the amplitude `A_1`, and the sign change of `f`. On U_c
  the *upper* bound on the kick is Neishtadt-type and is itself not shown here; the lower bound
  is not known to me in any source.

So the lemma's content is the conjunction `KM` (decide (A)/(B)/(C)/(D)) **and** the mechanisms
above. This leaf proves none of the hard pieces; it names them exactly.

## 6. The falsification-first minimal-counterexample programme, and where it stops

The task's strategy is: define the complete formal tie with no inherited omissions, then at
each minimal jet either exhibit a nonzero invariant or build the next coefficient of an actual
formal counterexample.

**The complete formal tie.** Use note 187's series on the arc produced by the height descent:
the two signed-time branches `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du`, with `A = N.g_+`,
`C = N.g_-`, `g_sigma = (1,-sigma i,0)/2`, `AD+JC = -nl/2`, `n = k.N`, `l = k.P`, and the
hypotheses `|nl| >= mu`, `|n^2-l^2| >= mu` (replaceable by `(B)` of h77 sec 2). The tie is the
formal identity of the two resolved series that note 187 seeks to contradict.

**The minimal-jet rule, as the sources record it.**

* The order-six fixed function has fifth-order poles at `u = +-i` with coefficients
  `(n+il)^2 A + (n-il)^2 C` and `(n-il)^2 A + (n+il)^2 C`, determinant `8i nl(n^2-l^2)`
  (h77 sec 2, note 187 sec 4). With `|nl|` and `|n^2-l^2|` bounded below this is nonzero, so a
  finite derivative combination kills the lower span and not the fixed function: the tie is
  impossible (note 187 sec 4). This is the nonzero-invariant exit at the first minimum.
* If `N1 = 0` the order-six term is `T = 8 n l A u(1-u^2)/R^5`, still with a nonzero
  fifth-order pole `n l N2/(4i)` at both points, so the contradiction survives for any radial
  multiple, including zero (k5 audit, r3-k5-tie-n1-zero-order-six-audit).
* If `nl -> 0` the two quadratics share their zero set (`A F - C G = nl u`), the disjoint poles
  merge, and the exit needs the quantitative independence `(A')` of h77 sec 3, which is not
  proved. If `n^2 = l^2` and `N2 = 0` (the set `U_b`) the order-six coefficient dies, order
  seven is the next minimum, and the order-seven equation comes before the order-ten row; the
  order-ten row is **not** the leading obstruction (r3-k9-uc-ub-order-eight-nine, order-ten-
  pole; H-ROUND3 k5, k9). In the cancel branch (the order-six pole `16 i A n l` vanishes on
  Sigma) the first survivor is at difference at least 7 (r3-k5-tie-cancel-branch-next-order).
* For Wieferich primes the radial scalar is exactly `kappa_p e_1(t^p)`, present at difference
  exactly 5 or absent below `5 + p/l`; one selected prime suffices; no infinitude of
  non-Wieferich primes is used (r3-k5-tie-wieferich-per-prime-audit).

**Where the programme stops.** The minimal-jet programme reaches exactly the same wall as the
dynamical one: to turn a sequence of near-zero leading scalars into either a nonzero invariant
or a formal counterexample, one needs (i) the per-prime quantifier and the finite-equation
lift `(J6)` and the mean-quadrupole ideal `(ID)` of the Wieferich leaf, (ii) the independence
`(A')` for the near-coincident quadratics, and (iii) the same-exponent remainder `(Rem)` and
the amplitude lower bound to hold the formal object to the real orbit. **None of these is
proved.** So the programme currently produces neither a formal counterexample nor a formal tie.

**The distinction that must be kept.** A *formal* counterexample — a nonzero next coefficient
that the arc admits — **refutes note 187's method only**, not the physical orbit claim. A
*physical* counterexample — a verified U_c launch that is NOHIT, satisfies the energy, floor
and height hypotheses, and whose radius is unbounded and recurrent — **refutes the parent
claim** (the all-time bound `R <= S^c` of h77 Prop C / note 186 sec 5). The two are not the
same object, and a formal tie must never be reported as a physical one (task, and H-ROUND3 k5).

## 7. Grazing, tangential and degenerate launches (not discarded)

* **Grazing.** If the least pair distance is exactly one, no finite certified computation tells
  `< 1` from `= 1` (`a_grazing_distance_has_no_certificate`, near-exact-test leaf sec 1, 3.5).
  Such launches lie on the exceptional set `X`; `HIT1` runs for ever on them. The named `sorry`
  `rational_launches_avoid_the_exceptional_set` (open, may be false) excludes them; a hit or a
  clearance at `t = 0` is an algebraic, exactly decided test (near-exact-test leaf sec 0). D
  must treat these launches by a separate test, not discard them.
* **Tangential section points.** A double zero of `Y.V` before the first return is the second
  exceptional set `X'`; the sign test of the return enclosure does not end there (sec 3.7).
  Same open `sorry`.
* **Degenerate U_c launches.** `V = 0, T = 0` (the radial fall from rest), circular inner pair
  (`Y_1 = 0` at first order, W5 of the kick leaf; the real kick then has the `k = 1` exponent
  through the induced eccentricity), `P0(mu) -> infinity`, and `U_a` (`nl -> 0`, with `(A')`
  and `c_- = -c_+(1+O(nl))` missing) all stay open. None is discarded; each is a distinct
  residue on which the same program of section 5 runs.

## 8. Consequences of the two possible refutations, carried through

**If the formal tie is refuted (a formal counterexample exists).** Consequence: note 187's
pole-comparison method is void. The parent node H7 does **not** become false; it becomes
**unproved by that method**. Downstream, the pole-comparison transfer to `F_p` and the
`U_b`/order-ten obstruction must be withdrawn, and the H7 route rests only on the exact test
plus `KM`. This is why the H7 leaf tree must record the method's failure as a gap, not as a
refutation of the orbit statement (H-ROUND3 k5).

**If the physical claim is refuted (a verified unbounded recurrent U_c orbit exists).**
Consequence: the all-time bound `R <= S^c` under NOHIT is **false**, exactly as r2-g6b sec 5
predicts. Then (a) h77 Prop C is false as stated on U_c, (b) the parent alternative "bounded
motion" cannot cover U_c, and (c) the tree's node O (arbitrarily large returns) is realized,
so D must route U_c through the exact test and `KM`, not through any radius bound. Every proof
that used the radius bound on U_c becomes void and must be re-based. This leaf does not
construct such an orbit; it records that the counterexample route and the proof route both
depend on the same three open steps of section 5.

## 9. Status and the program

**What is proved, by hand and by the program.**

| Piece | Status |
|---|---|
| The four alternatives are exhaustive (R continuous, limsup/liminf of R) | proved by hand, elementary |
| The apocentre bookkeeping (apse equation, bound/escape threshold `T = 2K`, `S1 >= K/(-2B1)`) | proved; program |
| The U_c threshold algebra (`T <= C0 Lg/S`, `r_p <= C0 Lg/K`) | proved; program |
| The kick threshold composition and the two signs | proved; program (first order only) |
| The height bound `|a/b| >= 1/H` | proved; program |
| (A) decidable off `X, X'` | conditional (near-exact-test leaf, Theorem A) |
| (B), (C), (D) certified for every U_c launch | **open** |
| The formal tie and the minimal-jet programme | **reduced**, no counterexample produced |
| The physical counterexample | **not constructed** |

**Named `sorry` in the program** (`uv run chemlean --sorries`, section 10):
`every_uc_orbit_meets_hit_or_escapes_or_is_compact_or_is_recurrent` (the lemma, open);
`no_apocentre_return_orbit_in_uc_is_unbounded_and_recurrent` (the falsification target, open);
`real_orbit_follows_the_first_order_formula_to_relative_error_o_one` (Rem, open);
`kick_lower_bound_has_the_exact_exponent` (open);
`escape_certificate_from_the_apocentre_section_state` (F2, open);
`rational_launches_avoid_the_exceptional_set` (grazing/tangential, open, may be false).

**Joins that are only read** (section 1): the note-95 units, the U_c definition, the apse
equation, Theorem B and the return enclosures, the kick first order, the note-187 tie and its
repair list, the height descent, and the two textbook facts of the motion.

## 10. Exact run of the program

```
$ uv run chemlean three_bodies/leaves/h4-k5-tie-physical-dichotomy-uc.chem.py
three_bodies/leaves/h4-k5-tie-physical-dichotomy-uc.chem.py: not finished (18 theorems;
resting 6 on sorry, 12 on assumptions)

$ uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-physical-dichotomy-uc.chem.py
three_bodies/leaves/h4-k5-tie-physical-dichotomy-uc.chem.py: not finished (18 theorems;
resting 6 on sorry, 12 on assumptions)
  ...:169  every_uc_orbit_meets_hit_or_escapes_or_is_compact_or_is_recurrent
          to show: the physical dichotomy on U_c; reduces to KM (the kepler-map decision
                   problem) together with F2 and S2
  ...:181  no_apocentre_return_orbit_in_uc_is_unbounded_and_recurrent
          to show: a verified unbounded recurrent rational NOHIT U_c orbit, or its exclusion
  ...:189  real_orbit_follows_the_first_order_formula_to_relative_error_o_one
          to show: same-exponent remainder for the real planar orbit against the first-order kick
  ...:197  kick_lower_bound_has_the_exact_exponent
          to show: a lower bound on the real kick with the exact exponential exponent
  ...:204  escape_certificate_from_the_apocentre_section_state
          to show: a Lyapunov certificate for positive-speed escape from a section state, with tides
  ...:214  rational_launches_avoid_the_exceptional_set
          to show: no rational launch grazes distance one or touches the apocentre section tangentially
```

Both runs exit 0. `uv run ruff check` and `uv run ruff format --check` on the program both
pass. The 12 assumptions-resting theorems are the `with given(...)` scalar laws; each carries
a numeric `example` and rests on nothing else.

## 11. What this leaf does not claim

* It does **not** prove the dichotomy on U_c; the status is reduced.
* It does **not** construct a counterexample, formal or physical.
* It does **not** use (Rem), the kick lower bound, F2, `KM`, or rational grazing-avoidance as
  proved; they are named open.
* It does **not** rest on any paper; every source used is a repo note, marked read or quoted.
* It does **not** report a formal tie as a physical one (section 6).
