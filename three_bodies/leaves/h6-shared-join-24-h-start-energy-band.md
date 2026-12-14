# h6-shared-join-24-h-start-energy-band: the start lies in the fixed outer-energy band

Shared join **24** (type **J-source, initial condition**) of the H cluster. It closes, once, the
read step that [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md)
carries at section 3, test **(H)**, and in its program `high_end_test_at_the_start`: at the
start, the fixed-band hypothesis of the counterexample gives the weighted lower bound
`-rho B_phys/p^2 >= rho b0` on the physical outer energy. The consumer's program takes that
lower bound as a hypothesis; this leaf derives it from the counterexample's initial condition by
exact algebra.

**Status: proved; not strictly closed, for the tree's own second-agent reason.** The implication
from the initial-condition hypothesis to the weighted band is proved below with exact algebra and
checked by the companion program. There is no `sorry`, no open reduction, no missing case and no
join made only by reading a proved claim elsewhere. The band itself is **not derived**: it is the
counterexample's initial-condition hypothesis, i.e. the J-source this leaf introduces. Taking that
hypothesis as the premise is the content of a J-source, not a read join to another leaf. By
[H-CLOSURE](H-CLOSURE.md) the only remaining bar to `strict_closed = true` is an independent
second-agent check.

## The shared statement

Fix the positive masses of note 95 and the constants `rho > 0`, `K > 0`, `p > 0`. Let the third
body, relative to the pair centre, have physical position `Y_0` and velocity `V_0` at the **start**
(the initial instant of the counterexample), with `R_0 = |Y_0| > 0`. Its physical outer Kepler
energy at the start is

    B_phys := |V_0|^2/2 - K/R_0                                      (note 95 section 1).

This is the quantity written `B` in note 183 section 1 and note 184; at the initial instant there
is no chart change in force, so `B = B_phys`. Fix constants `b0 > 0` and `b1` with `b0 <= b1` and
`b1 < K/2`. Note 184 states its initial condition as `-rho B_phys >= c p^2` for a free constant
`c > 0`; take `c = rho b0`, the note 183 section 1 normalization. The counterexample's
initial-condition hypothesis is then the **fixed band**

    0 < b0 <= -B_phys/p^2 <= b1 < K/2.                                  (band)

Equivalently, note 184's form is `-rho B_phys >= (rho b0) p^2`; `rho b0` is a positive constant
and `band` is its normalization by `rho p^2`.

**SJ24 (start-energy band).**

1. **(Normalized lower end.)** `-B_phys/p^2 >= b0`.
2. **(Weighted lower bound.)** `-rho B_phys/p^2 >= rho b0 > 0`. This is the consumer's statement.
3. **(Weighted upper end.)** `-rho B_phys/p^2 <= rho b1 < rho K/2`.
4. **(Normalization equivalence.)** For `rho > 0`,
   `-rho B_phys/p^2 >= rho b0` if and only if `-B_phys/p^2 >= b0`; and note 184's constant
   `rho b0` is positive.

No dynamics, no limit `p -> 0`, and no inequality linking a band width `d` to `p` appears. The
statement is about one initial physical outer state and two fixed constants.

## Consumer

Only one consumer is listed in the task.

* **h4-k4-cnew-traverse-end-energy-tests** (`h4-k4-cnew-traverse-end-energy-tests.md`). **Read in
  full this pass** (303 lines). Section 3, test **(H)**, writes: "with
  `-rho B_phys/p^2 >= rho b0` and `A xi_max^3 <= rho b0/2` ..., `D >= rho b0/2`; with
  `g <= 5/4`, `t >= 2 rho b0/5`". Its companion program
  (`h4-k4-cnew-traverse-end-energy-tests.chem.py`), `high_end_test_at_the_start` at line 315,
  states in its docstring: "(H) At the start `-rho B_phys/P >= rho b0` (note 184 hypothesis
  `-rho B_phys >= rho b0 p^2`, read)", and takes `D >= rho b0 - A xm^3` as a `given`. The
  program's `P` is `p^2`, its `xm` is `xi_max`, and its `D` is `-rho B_phys/p^2` up to the (E)
  error.

The consumer's instance is exactly SJ24. Its `rho`, `b0`, `p`, `K` and `B_phys` are SJ24's; its
`P = p^2`; the start is the initial instant. SJ24(2) gives its hypothesis
`-rho B_phys/P >= rho b0` verbatim. Section F below checks the composition with the consumer's
(E) lower side. **No consumer statement changes, no hypothesis is added, and nothing is
weakened.**

## Sources actually read

* [Note 184](../notes/184-b-polar-band.md): the top matter and sections 1 and 2, **read in
  full** this pass. The initial condition `|E+1/2| <= eta p^2, -rho B >= b0 p^2` (line 17); the
  contradiction set-up of section 1 (safe prefixes with `p -> 0`, `E+1/2 = o(p^2)`, points with
  `R p^2 -> oo`); the traverse `[d,6d]` of `-rho B/p^2` and "Take `6d < b0` and `12d < rho K`"
  (line 52); section 2's central portion `2d <= t <= 5d`. Section 3 was read only to its opening
  (lines 160 to 180) and is not used; sections 4 and 5 were not read.
* [Note 183](../notes/183-b-polar-torque.md): sections 1 and 2, **read in full** this pass. The
  definitions `L = s+rho h`, `E = -1/(2I^2)+rho B-Psi`, `I = sqrt(a)`, `p` (section 1); the fixed
  band `0 < b0 <= -B/p^2 <= b1 < K/2` (line 38); the normal form (1) and the remark that all
  coordinates henceforth refer to it. Section 1 uses `B` as the physical outer Kepler energy of
  note 95, exactly `B_phys` at the initial instant.
* [Note 95](../notes/95-b-forced-pair.md): section 1, **read**. The definitions
  `B = |V|^2/2 - K/R`, `R = |Y|`, `E = epsilon + rho B - Psi`, `rho`, and the units. This is the
  definition of `B_phys`; nothing else from note 95 is used.
* [Note 185](../notes/185-b-shrinking-band.md): **not read this pass.** It is not a premise. The
  consumer's notation `B_phys` and the `(E)` error are quoted from the consumer, not from note
  185.
* [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md): **read in
  full**, and its program **read** at the header (lines 1 to 60) and `high_end_test_at_the_start`
  (lines 315 to 347). The instance is checked in section F.
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure rule and the second-agent requirement.
* Chemlean's `docs/specs/language.md` and `docs/specs/every-case.md` (the editable checkout at
  `/home/ubuntu/work/chemlean`): **read**, before writing the companion program.
* No outside paper or textbook. No float run.

## Proof

### A. The definition of `B_phys` and the two normalizations

By note 95 section 1, the physical outer Kepler energy of the third body relative to the pair
centre is `B_phys = |V_0|^2/2 - K/R_0`, with `R_0 = |Y_0|`. This is a definition of the object;
it asserts no dynamics. Note 183 section 1 writes the same quantity as `B` in
`E = -1/(2I^2)+rho B-Psi` and in the band `0 < b0 <= -B/p^2 <= b1 < K/2`. At the initial instant
the orbit has not been changed, so `B = B_phys`. The canonical change of note 183 section 1 is
applied to the safe prefix for the analysis; it does not redefine the initial data.

Note 184 states its initial condition as `-rho B >= b0' p^2` for a free constant `b0' > 0`. Put
`b0' = rho b0` with `b0 > 0`. This is a choice of the free constant, not an extra assumption:
the counterexample's initial data are being fixed once. Dividing `-rho B_phys >= rho b0 p^2` by
`rho p^2 > 0` gives `-B_phys/p^2 >= b0`, the lower end of `band`; the upper end
`-B_phys/p^2 <= b1 < K/2` is note 183 section 1's fixed band. This is SJ24(1) and the two-sided
form. Program theorem `the_note_184_hypothesis_is_the_normalized_band` checks the division.

### B. The weighted lower bound

Multiply SJ24(1), `-B_phys/p^2 >= b0`, by `rho > 0`:

    -rho B_phys/p^2 = rho * (-B_phys/p^2) >= rho b0.

The equality is exact (`the_weighted_energy_is_rho_times_the_normalized_energy`); the inequality
is multiplication of a nonnegative difference by a positive number
(`the_start_band_gives_the_weighted_lower_bound`). This is SJ24(2).

Since `rho > 0` and `b0 > 0`, the floor is strictly positive:
`rho b0 > 0` (`the_note_184_constant_is_positive`). The lower bound is therefore a genuine
positive floor at the start, not the trivial zero bound.

### C. The weighted upper bound

Note 183 section 1 gives `-B_phys/p^2 <= b1` and `b1 < K/2`. Multiplying by `rho > 0` preserves
both inequalities:

    -rho B_phys/p^2 <= rho b1 < rho K/2.

This is SJ24(3), checked by `the_start_band_gives_the_weighted_upper_bound`. The consumer uses
only the lower end; the upper end is recorded because it is half of the fixed band and is what
makes the outer ellipse compact in note 184 section 1. No consumer statement depends on it.

### D. The normalizations are the same inequality

For `rho > 0`, divide `-rho B_phys/p^2 >= rho b0` by `rho`:

    -B_phys/p^2 >= b0.

This is `dividing_by_rho_recovers_the_normalized_lower_bound`. Together with B, it shows SJ24(4):
the weighted and normalized lower ends are the same statement, so using note 183's `b0` rather
than note 184's constant `c = rho b0` adds nothing and drops no case.

### E. Every case

There is one instant (the start) and no case split. `p > 0` and `rho > 0` are fixed positives;
`b0 > 0` and `b1 < K/2` are fixed constants; `B_phys` is one real number. `band` is a hypothesis
on that one state, not a condition that could fail in some dynamical case. Consequently SJ24(1)
to (4) hold for every counterexample initial state that satisfies the fixed-band hypothesis, and
there is no unconsidered case.

The only way the conclusion could fail is if the premise failed: an initial state with
`-B_phys/p^2 < b0` is outside the counterexample's fixed band and is not an instance. That is
not a missing case; it is the hypothesis.

### F. The consumer's instance, checked

The consumer's `P`, `B`, `D`, `rho`, `b0`, `A` and `xm` instantiate section 3 (H) as follows:
`P = p^2`; `B` is `B_phys` at the start; `rho` and `b0` are SJ24's; `A = C p^4` and
`xm = xi_max` are the (E) constants. By SJ24(2), `-rho B_phys/P >= rho b0`. The consumer's
energy identity (E) gives the lower side

    D >= -rho B_phys/P - A xi^3 >= -rho B_phys/P - A xm^3,

since `xi <= xm` and `A >= 0`. Adding the two displayed inequalities gives

    D >= rho b0 - A xm^3,

which is exactly the `given` of the consumer's `high_end_test_at_the_start`. Program theorem
`the_consumer_high_end_uses_the_band` checks this composition. The consumer's next step,
`A xm^3 <= rho b0/2` hence `D >= rho b0/2`, is its own arithmetic and is not repeated here.

Nothing in the consumer's statement is weakened, no consumer hypothesis is dropped, and the
consumer's `d0 = rho b0/14` and `2 rho b0/25` windows are untouched. The shared join supplies
only the starting lower bound the consumer already names.

## What is a definition and what is not

1. **`B_phys = |V_0|^2/2 - K/R_0`** is the definition of the physical outer Kepler energy (note
   95 section 1). It is not a dynamical claim.
2. **`B = B_phys` at the start** is the identity of two names for the same initial physical
   outer energy. The note 183 change acts on the safe prefix; the initial condition is stated
   before it. This is a definitional identification, not a read join to a proved statement.
3. **The fixed band `band`** is the counterexample's initial-condition hypothesis (note 184's
   `-rho B >= b0' p^2` with the free constant `b0' = rho b0`, plus note 183's two-sided
   normalization). This is the J-source: the leaf does not prove it, and does not claim the
   counterexample exists. It proves the implication from it.
4. **`rho b0 > 0`** uses `rho > 0`, `b0 > 0`, and the product of positives. No analysis.
5. **The upper end `b1 < K/2`** is read from note 183 section 1 as part of the band hypothesis;
   it is not used by the consumer and nothing rests on it besides SJ24(3).

No other leaf or note is a premise. In particular, note 185 is not used, and the sibling leaves
J-xi and J-tide are not used: this join contains no analysis. The proof is exact algebra plus the
definition of `B_phys`.

## Joins made by reading

**None.** The fixed band is the counterexample's hypothesis, which is the object this J-source
introduces; taking it as the premise is not a join to a proved claim. The constant relabeling
`b0' = rho b0` is a choice of a free positive constant. The identification `B = B_phys` at the
start is definitional. Every algebraic step is checked by the companion program.

## Exact blocker to `strict_closed`

Only [H-CLOSURE](H-CLOSURE.md)'s independent second-agent check remains. This pass is a single
agent, so it cannot certify its own proof. There is no analysis base, no `sorry`, no read join and
no open reduction. A second agent reading sections A to F and running the program is the whole
remaining obligation. The honest status is `proved` with `strict_closed = false`.

## Checks and run results

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-24-h-start-energy-band.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-24-h-start-energy-band.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-24-h-start-energy-band.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-24-h-start-energy-band.chem.py

Exact outputs:

    h6-shared-join-24-h-start-energy-band.chem.py: ok (8 theorems; resting 5 on assumptions)
    h6-shared-join-24-h-start-energy-band.chem.py: ok (8 theorems; resting 5 on assumptions)
    All checks passed!
    1 file already formatted

The first two lines are `chemlean` and `chemlean --sorries`; both exit `0`, and `--sorries` lists
no sorry. The five "resting on assumptions" are the `with given(...)` hypotheses: the note 184
normalization, the lower and upper band ends, the division by `rho`, and the consumer's
composition. The three theorems resting on nothing are the exact rewriting
`rho * (-B/p^2) = -rho B/p^2`, the positivity of `rho b0`, and the exact rational sample.

`--sorries` on `general_theorem.chem.py` was **not** run: this leaf edits no file that program
imports, and full-repo checks belong to the final judge. No commit was made, no other file was
edited, and chemlean was not touched.
