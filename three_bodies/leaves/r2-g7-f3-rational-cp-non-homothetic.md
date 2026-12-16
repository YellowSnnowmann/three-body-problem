# r2-g7-f3-rational-cp-non-homothetic: what is decidable on a rational E = 0 start

Node F3, kind impossibility. Status: **reduced**, with one part **proved-conditional**.
Not "proved". The statement in the task is cut into pieces below. Some are proved (with
named joins), some are false as worded, and the core (is there such a start at all) is
open new mathematics.

Short answers.

1. (i) Not decided. Real non-homothetic completely parabolic (CP) orbits exist with Euler
   limit shape (given the stable manifold theorem). Whether one has **rational** data is
   open. Rational equilateral starts never have E = 0 (a sibling leaf), so the Lagrange
   homothetic rational start does not exist. Nothing here finds or excludes a rational
   point on the stable set.
2. (ii) Proved for **collinear** starts (any ambient dimension): no finite open-set
   certificate can show NOHIT at a CP start. **Not proved** in general. The argument in the
   task has a gap: a nearby state with a bound pair need not hit. Section 5 shows the
   gap and why it may be real.
3. (iii) Section 8 gives the weakened statement. HIT on R0 is semi-decidable (read from the
   repo, section 7). The total verdict `f3_clearance_of_parabolic_orbits` is equivalent to a
   recursive-enumerability statement about a nowhere dense set. It may be false or
   unprovable. It must not stay as a bare `sorry` that reads as a theorem.

## Joins made by reading, and sources

- J1. `f3-cp-structure.md` sections 2, 5, 6, 7 (reduced flow, Hessians, stable sets, the open
  set HE'). Read in full here. They rest on four repo files (`fact_zero_push`,
  `fact_zero_all_part`, `fact_zero_one_leaves`, `fact_what_is_left`) that I did **not**
  open. I use only what that leaf says they state.
- J2. `f3-verdict-semantics-cp.md` sections 1 to 8: read in full. I use the report CP(x),
  the residual class R0, and the text of HYP-F3.
- J3. `f3-no-open-clearance-near-euler-cp.md`, `f3-no-rational-lagrange-cp.md`: read
  (sections quoted below). Their programs were not run again. Their `sorry`s stand.
- J4. `general_theorem.totum.py` top docstring (items 1 to 4 and the hit convention: a hit is
  two bodies within `d`, `d > 0`) and the names of its theorems. Read. Bodies not opened.
- J5. The tidal formula for a collinear pair (section 3) is written by hand from Newton's law.
- J6. The growth law of the pair spin (section 5) is a dimension count by hand. It is a
  heuristic and I do not use it in a proof.
- H1. Stable manifold theorem for a hyperbolic rest point. **Quoted, not read.** (Only the
  elementary case of an isolated saddle is used here.)
- H3. A countable union of C^1 curves in a surface is null. **Recalled, not looked up.**
- H4 (Saari 1971), McGehee 1974, Marchal and Saari 1976: **quoted, not read.** Sections 3 and
  4 do **not** use H4. Section 4 deliberately avoids it (see the remark there).
- Float run (evidence, not proof): section 6, one conic of rational velocities. Not kept.
- The program `r2-g7-f3-rational-cp-non-homothetic.totum.py` checks only the inequalities
  and the rational arithmetic named in it. Eight `sorry`s remain and each names its join.

## 1. Words

Fix masses `m_i > 0` (rational), `G = 1`, `d > 0` the hit distance of `general_theorem`.
A start is a point of the phase space. `S0` is the surface `E = 0`.

- HIT: some distance is at most `d` at some finite time. This includes a collision.
  NOHIT is the negation. (The repo's hit convention. A true collision is a special HIT.)
- CP: no collision ever, and all three distances tend to infinity.
- ESC: no hit, and one body leaves with positive limit speed.
- `R0`: exact valid E = 0 start, not ESC (by a certificate), not decided homothetic.
- Homothetic: the motion `x_i(t) = c_i a(t)` for a central configuration `c`.
- `C`: the collinear states, positions on a line and velocities along it. It is invariant
  under the flow.
- `N'`: the set of rational R0 starts that are NOHIT and not homothetic.

Here "non-homothetic CP" means a CP start that is not on a homothetic orbit.

## 2. Facts from the repository, as used

- (F-a) E = 0 and NOHIT: the size grows without bound. (`f3-verdict-semantics-cp`, F-a.)
- (F-b) E = 0, NOHIT, not ESC: all three distances tend to infinity, so the start is CP.
  (F-b there, `what_is_left_at_zero_energy`.)
- (D) `f3-cp-structure` section 7. Let `HE'` be the set of E = 0 states with no collision up
  to some time `t0` at which `u > 0` and `P > N0`. Then HE' is open. CP and HE' are disjoint.
  **A state with no collision that is not in HE' is CP.** And a state in HE' has a pair that
  stays within a fixed distance for good (`fact_zero_one_leaves`), while the size grows.
- (S) `f3-cp-structure` section 6 and the table in section 5: the CP set is the union of
  stable sets of rest points at infinity of the reduced flow. For a collinear central
  configuration (Euler) the Hessian on the line is positive (`euler_line_hessian_is_positive`
  there), so the block `lam^2 + (nu/2) lam - h` has one positive and one negative root
  (checked here again: `euler_rest_point_is_a_saddle_in_the_collinear_flow`).

## 3. The bound pair in a collinear motion hits (BP lemma)

**Lemma BP.** In `C` at E = 0, a state with no collision for all time is CP. Equivalently,
every collinear E = 0 state that is not CP has a collision at a finite time, so a HIT.

Proof (hand, with J1 and J5).

1. Suppose no collision for all time, and not CP. By (D) the state is in HE'. So after some
   time, a pair, say bodies `i`, `j`, has `r_ij <= D` for good, for some number `D`. The
   size grows (F-a), so the third body `k` has `R -> infinity` where `R` is its distance to
   the nearer of `i`, `j`.
2. The order along the line never changes (no collision). Since `k` is far and the pair is
   within `D`, `k` is outside the pair. Say the pair is `1`, `2` with `x_1 < x_2 < x_3`.
   Put `s = x_2 - x_1`, `0 < s <= D`, `mu = m_1 + m_2`, `R = x_3 - x_2`.
3. Newton: `s'' = -mu / s^2 + m_3 (1/R^2 - 1/(R+s)^2)`. (J5. Body 3 pulls both to the
   right. It pulls body 2 more, so the tide is positive.)
4. `1/R^2 - 1/(R+s)^2 = s (2R + s) / (R^2 (R+s)^2) <= 2 s / R^3`. Checked
   (`tide_is_at_most_two_s_over_R_cubed`).
5. Once `4 m_3 D^3 < mu R^3`, which holds from some time on, the tide is below
   `mu / (2 D^2)` and the pair pull is at most `-mu / D^2`. So `s'' <= -kappa` with
   `kappa = mu / (2 D^2) > 0`. Checked (`a_bound_pair_with_a_far_third_body_is_pulled_in`).
6. A function with `s'' <= -kappa` on `[t1, infinity)` has `s(t) <= s(t1) + s'(t1)(t - t1)
   - kappa (t - t1)^2 / 2`. This is negative for large `t` (checked in the form
   `constant_pull_in_ends_positivity`). But `s > 0` for all time. Contradiction.

So the assumption "no collision for all time" fails: some pair collides in finite time.
At that moment it has come within `d`. QED, modulo (D) and the tide formula.

Consequences.

- **C1.** In `C` at E = 0: NOHIT implies no collision, which implies CP. So NOHIT is
  contained in CP. (The converse fails: a CP orbit may come within `d` early.)
- **C2.** In `C` at E = 0 there is no ESC start with NOHIT: an escape with a bound pair
  hits. So the clause "not ESC" in R0 is harmless in the collinear class.

Remark. This is the collinear case of the standard fact that a bound pair has zero angular
momentum there, so its Kepler orbit is rectilinear. Here it is proved from scratch, and
it uses the third body only through `R -> infinity`.

## 4. Theorem A: no open-set certificate at a collinear CP start

**Definition.** A finite *open-set certificate* for NOHIT at a start `x` is a finite object,
checked by finite exact arithmetic, whose soundness proves: every state `y` in some set
`V` that is open in `S0` (in the topology of the surface) and contains `x` has NOHIT. Every
method that checks finitely many strict inequalities between continuous functions of the
data (interval enclosures, Lipschitz boxes, cone conditions with margin) is of this kind.

**Theorem A (proved-conditional).** Let `z` be a collinear state in `S0`, any masses, any
ambient dimension (line, plane or space). Let `V` be any relatively open set of `S0`
containing `z`. Then `V` contains a state with a HIT. So there is no open-set certificate
of NOHIT at `z`, whether `z` is homothetic or not.

Proof.

1. `V` meets `C` in a set `V_C` open in `C cap S0`, and `z` is in it. `C cap S0` is a
   3-manifold (two relative positions, two relative velocities, minus one for E = 0).
   Remove the centre of mass first.
2. Suppose every state of `V_C` is NOHIT. A NOHIT state has no collision. By BP and (D)
   it is CP. So `V_C` lies in the CP set of `C cap S0`.
3. The CP set in `C cap S0` is, by (S) and the reduced flow (J1, section 2 there), the set
   `(union of W^s(e)) x (0, infinity)`, where `e` runs over the finitely many collinear
   rest points (three orderings, two mirror images) and `W^s(e)` is the set of points of
   the 2-dimensional reduced space `X_C` whose orbits tend to `e`. Each `e` is a hyperbolic
   saddle (section 2, (S)). By H1 each `W^s(e)` is an injectively immersed curve, so a
   countable union of embedded arcs. By H3 it is null in `X_C`. So the CP set is null in
   `C cap S0`.
4. `V_C` is open and not empty, so it has positive measure. It cannot lie in a null set.
   Contradiction. So some state of `V_C` is not NOHIT. QED.

Joins: (D) read, H1 and H3 quoted. **No use of H4.** The earlier leaf needs H4 to get
"nowhere dense" in general. In `C` the collision set is not needed, because BP turns every
non-CP, non-colliding state into a colliding one.

Corollary A1 (collinear NOHIT is exactly the stable curve). In `C cap S0`:

    NOHIT  is contained in  CP  =  union over the saddles of W^s(e) x (0, infinity),

a closed, null, nowhere dense set in the surface. Under the repo's hit convention NOHIT
is CP with every distance above `d` at all times, so it is a subset of the stable set.

Corollary A2. For collinear R0 starts the only certificates of NOHIT that can exist are
**closed** ones: they must use an exact equation that holds on the stable set (an
exact symmetry, or an exact homothetic ansatz). Strict inequalities cannot do it. The
homothetic orbit is such a case (`f3-exact-homothetic-clearance`). A non-homothetic
`W^s` point is a point of a curve that is not known to be algebraic.

What Theorem A does not say. It does not say that no non-homothetic CP rational start
exists. It does not say the NOHIT question is undecidable. It says only that one
method (an open-set certificate) cannot work at such a point.

## 5. The general case: a gap in the argument of the task

The task says: "CP is closed and nowhere dense, so any open neighbourhood contains HE'
states with an eventual bound pair." The sentence is true (given H4, `f3-cp-structure`
section 7). The step to "so no open certificate shows NOHIT" is **not** valid outside `C`.

Why. A bound pair is not a hit. A NOHIT certificate on `V` may also prove that every bound
pair that forms in `V` clears `d`. That needs a spin floor on those pairs. By Claim K
(`f3-no-open-clearance-near-euler-cp`, section 2, `c^2 / (2 mu) < q <= c^2 / mu`), a bound
pair clears `d` when `c^2 / (2 mu) >= d`, roughly, and meets `d` when `c^2 < mu d`. In `C`
the spin is `0`, so every bound pair comes within `d` (that is BP). Off `C` the spin can be
large.

**Statement U2'.** For a CP start `z` with limit shape Euler or Lagrange, every neighbourhood
`V` of `z` in `S0` contains a state with a HIT.

- U2' is true for `z` in `C` (Theorem A).
- U2' is the statement of `f3-no-open-clearance-near-euler-cp` (U2 there), for `L = 0`, with
  NEAR(d) in place of HIT. It was left open there. It is open here.

**A heuristic that points against U2' for bent `z` (hand, not a proof, J6).** Near an Euler
rest point the bending modes have `h < 0` (`f3-cp-structure`, section 5). Their roots `lam`
satisfy `lam^2 + (nu/2) lam + |h| = 0`. Both have real part in `(-nu/2, 0)`. A bend of
reduced size `eps(tau) ~ e^(lam tau)` gives a pair spin `c ~ r^(1/2) eps`, with `r ~ e^(nu tau)`
(the reduced time `tau` of that leaf). So `c ~ e^((nu/2 + lam) tau)` and the exponent is
positive: the **pair spin grows** along the approach to Euler. (The total angular momentum is
the rotation mode, with root exactly `-nu/2`, and stays constant.) Now take `y_n -> z` off
`W^s`. It leaves the Euler neighbourhood at a time `tau_n -> infinity`. At that time the
bend part of `y_n` is still about that of `z`, so the pair spin at binding is of order
`e^((nu/2 + lam) tau_n) -> infinity` when the bend of `z` is nonzero. Then the pair clears
`d` (Claim K), the nearby non-CP states are HE' states that **do not hit**, and U2' would be
**false** for that `z`. I do not claim this either. Step "the spin at binding is still of the
order of the spin at exit" is not shown, and the exit is nonlinear.

So, for bent CP starts, an open NOHIT certificate may exist in principle. The honest state
is: U2' is open, and the heuristic suggests it may fail off the collinear class.

**What is proved in general (Prop G).** Let `V` be open in `S0`, `z` in `V`. If every state
of `V` is NOHIT, then every state of `V cap HE'` has a bound pair that never comes within
`d`. In particular `V cap HE'` is covered by states with a spin floor. This is a restatement,
not a result. It says where the missing input is.

The Lagrange case. A rational start with E = 0 is never exactly equilateral
(`f3-no-rational-lagrange-cp`, proved with the mod-3 descent kept as a `sorry` there). A
rational start with Lagrange **limit** shape is another matter: it is planar, off `C`, and
U2' is open for it.

## 6. (i): is there a rational non-homothetic CP start?

**What is known.**

(a) Real ones exist (given H1). In `C cap S0` the stable set `W^s(e)` of a saddle `e`
is a curve through `e`, so it has points other than `e`. Their reduced orbits are not
constant, so their motions are not homothetic. (Needs only the elementary stable manifold
theorem for a hyperbolic point.) So the class "CP non-homothetic" is not empty over the reals,
for every choice of masses. This is the collinear Euler class.

(b) A rational E = 0 start has all three distances rational (`rational_energy_zero_has_rational_
distances`, from a1: each non-trivial square-free class of `U = sum m_i m_j / r_ij` is a sum
of positive terms, so it cannot vanish). So rational positions in the plane or space must
form a rational-distance triangle. On a line this is free.

(c) Rational non-homothetic E = 0 starts exist. Exact example, checked in the program.
Masses `1, 1, 1`, positions `-10, 0, 10`, velocities `(a, b, -a-b)`. E = 0 is
`a^2 + a b + b^2 = 1/4`. Parametrise by `t`:

    a = (t^2 - 1) / (2 (t^2 + t + 1)),   b = -t (t + 2) / (2 (t^2 + t + 1)).

`t = 0` gives `(-1/2, 0, 1/2)`, the expanding homothetic orbit. `t = -2` gives
`(1/2, 0, -1/2)`, the contracting one (hits at 40/3). `t = 2` gives `(3/14, -4/7, 5/14)`.
All rational `t` give rational E = 0 starts. The scaling `L = mu^2` keeps rationality. So the
set R0 minus the homothetic family is **not empty as a set of starts**. What is open is
whether some of them are NOHIT.

(d) Float evidence (not proof). I integrated this conic for `t` from `-6` to `6` in steps of
`1/4`, to time 3000, with a stop at a gap of `1e-3`. Only `t = 0` survived. Every other value
hit, at times between about 8 and 40. The hit time grows towards `t = 0` (28.9 at `-1/4`,
38.3 at `1/4`), as one expects near a point of a nowhere dense set. This does not exclude
a CP point of the conic between two grid values. It is a one-line scan, not a search.

**What is not known.** Whether any rational start in `W^s(e) minus {e}` exists. Each of these
is a rational point on a set that has no known algebraic description. The rationals are a
countable set and `W^s` is null, so measure theory says nothing. I find no argument for
or against. **(i) is open.**

**Reduction of (i).** (i) is equivalent to: `N'` is not empty. In `C` this is: some rational
state of `C cap S0` lies on one of the finitely many curves `W^s(e) x (0, infinity)`
without being the rest point. For the plane and space, replace `W^s(e)` by the Euler and
Lagrange stable manifolds of `f3-cp-structure` (codimension 1 and 2 respectively in the
`E = 0` surface). `C` is the lowest-dimensional class.

## 7. HIT on R0 is semi-decidable

**Claim H.** There is a finite procedure that, on an exact valid start with a HIT (two bodies
within `d`, `d > 0`), halts and exhibits it. On a start with no HIT it may run for ever.

Reading. This is item 3 of the docstring of `general_theorem.totum.py` ("at any energy it ends
with no T if two ever hit") and the theorem `a_hit_or_a_leaver_with_speed_to_spare_is_always_found`
there, which rests on `by_any_time_there_is_an_answer`: for every start and every time `T`, it
ends with a true answer, and after a hit the answer is a hit. These theorems have no
`sorry` in the repo. That their hypotheses match R0 is **read**, not checked here.

Why it is plausible and what it rests on. The set of starts with a HIT within `d` is open in the
phase space. The first time the distance equals `d` is before any collision, so the flow is
regular up to it. A validated enclosure on `[0, T]` with strict inequality `r < d` at the end
finds it, once the tolerance is small enough. Termination of the enclosure is the
premise of `a7-section-propagation` (reading (b)), conditional there. I use the repo's own
theorem and not this paragraph.

What is not claimed. A literal collision with `d = 0` is not a strict inequality, and I make
no claim about finding it. The repo's convention is `d > 0`.

Corollary. NOHIT on R0 is co-semi-decidable: the set of NOHIT starts is the complement of
an r.e. set. Nothing else follows. In particular a timeout never proves NOHIT
(`f3-verdict-semantics-cp`, Claim 3).

## 8. The total verdict, the weakest input, and the replacement statement

**Setting.** Let `P0` be the promise "x is in R0", and write `H` for the set of homothetic
orbits for which a closed form decides HIT or NOHIT (`f3-exact-homothetic-clearance`, whose
Euler case is a `sorry` there).

**Theorem E (hand, section 7 as input).** The following are equivalent.

1. There is a procedure `Pi` that halts on every start of `P0` with a correct answer HIT or
   NOHIT. (A *total verdict*.)
2. There is an r.e. set `A` of starts with `A cap P0 = NOHIT cap P0`.

Proof. (1 implies 2) `A` is the set where `Pi` answers NOHIT, which is r.e. as `Pi` is
a program. (2 implies 1) Run the hit search of section 7 and the enumeration of `A` in
turn. On a start of `P0` with a HIT the first halts. On one with NOHIT the second does,
since the start is in `A`. They cannot both halt, and the one that does is right. QED.

So the sorry `f3_clearance_of_parabolic_orbits` read as a total verdict is **exactly** the
claim "the NOHIT starts of R0 form an r.e. set, modulo the promise". It rests on one fact:
the set `N'` of non-homothetic CP starts is either empty, or enumerable by some other means.

- If `N'` is empty, the total verdict holds with `A = H`-clearing starts: run the hit search
  and the homothetic closed form. (Proving emptiness is open; (i).)
- If `N'` is not empty, a total verdict needs an r.e. cover of it. By Theorem A the cover
  cannot be made of open-set certificates in `C`. That leaves only closed certificates
  (A2), which cover rational points of a null set, if at all.

So I say plainly:

> **The sorry `f3_clearance_of_parabolic_orbits`, as a total finite verdict for every R0 start,
> may be false or unprovable.** It is neither proved nor refuted here. If non-homothetic
> rational CP starts exist, no open-set method decides them, and no other method is known.
> If none exist, the statement is true but its proof is exactly the proof that none exist,
> which is open. It must not be carried as a theorem. It is a statement about the
> recursive structure of a null set.

**What a program may sensibly claim (HYP-F3, made precise).** Let a program `Pi_F3` run on an
exact start with E = 0 certified, no ESC certificate, and `d > 0`. Let its answers be: HIT
(with a finite meeting), NOHIT (with a whole-future certificate from a list `L`, here the exact
homothetic clearing orbits), or CP+UNKNOWN for clearance. Then:

- (W1, soundness of the report.) `CP(x)` ("if NOHIT then all three part and all limiting
  speeds are 0") is true for every exact E = 0 start (`f3-verdict-semantics-cp` Claim 1).
- (W2, soundness of HIT.) A HIT answer is true, if the finite meeting is checked.
- (W3, soundness of NOHIT.) A NOHIT answer is true, if its certificate covers the whole
  future (Part 3 of the theorem in `f3-verdict-semantics-cp`, section 6). On `H`, from the
  closed form.
- (W4, completeness for HIT.) If the start has a HIT, `Pi_F3` halts with HIT in finite time
  (section 7).
- (W5, honest silence.) If the start is NOHIT and in no family of `L`, `Pi_F3` may run for
  ever, or print CP+UNKNOWN at a budget. No claim of halting with NOHIT. In particular,
  on `N'` it prints CP+UNKNOWN. (Which is what `f3-verdict-semantics-cp` section 7 says.)
- (W6, structure.) In `C`: NOHIT is a subset of the stable curves (Corollary A1), so no
  open-set certificate can be in `L` for a start of `C` other than by an exact equation.

**HYP-F3 is the weakest input, in this sense.** (1) HYP-F3 is *exactly* soundness of the
positive answers plus the permission to say UNKNOWN. Any T-sound program satisfies it; it is
not an extra assumption on the mathematics, but a restriction on the program. (2) It cannot be
weakened further: dropping "NOHIT only with a whole-future certificate" lets a timeout
print NOHIT, which is unsound (`f3-verdict-semantics-cp` Claim 3, the hit at 40/3 scaled).
(3) It cannot be strengthened to a total verdict without Theorem E's r.e. statement, which
is open. So T1 may carry HYP-F3 and the statement W1 to W5, and **no more**.

**The statement to put in place of the sorry (replacement).**

> For every exact E = 0 start `x` that is not decided ESC, with `d > 0`:
> (a) `CP(x)` is true. (b) If `x` has a HIT, a finite search finds it. (c) The program prints
> NOHIT for `x` only on a whole-future certificate, and prints CP with clearance UNKNOWN
> otherwise. (d) For collinear `x`, NOHIT holds only if `x` lies on the stable curve of an
> Euler rest point, and no open-set certificate proves it (Theorem A).
> The statement "a finite certificate of NOHIT or HIT exists for every R0 start" is a
> separate open problem, equivalent to the r.e. statement of Theorem E.

For `general_theorem.totum.py` this means: add a second named open item (not
`what_is_left_is_open`) with this exact text. I edited no other file.

## 9. What stays open (strictly smaller pieces)

1. **O1 = (i).** A rational point on `W^s(e) minus {e}`, or a proof that none exists. In `C` with
   equal masses one slice (the conic of section 6) shows only the homothetic point to the
   resolution tried (float). A proof of exclusion for that slice would need exact
   control of one transcendental curve.
2. **O2 = U2'.** Off `C`: does every neighbourhood of a CP start contain a state that comes
   within `d`? Open, and the spin-growth heuristic suggests it may fail for bent starts. If it
   fails, an open-set certificate for NOHIT at a bent CP start is conceivable, and Theorem A
   is sharp in `C` but not beyond.
3. **O3.** The r.e. statement of Theorem E for `N'`. Needs O1 (if `N'` is empty) or a closed
   certificate class.
4. Quoted facts: H1 (only the isolated saddle case is used), H3, and the repo files behind
   (D) (`fact_zero_*`, read through `f3-cp-structure`).
5. The tide formula (section 3, step 3) and the statement that the reduced flow of `C` has
   isolated saddles with the block of section 2 (`f3-cp-structure`, hand there too).
6. A rational start with a **non-collinear** Euler limit is also not excluded or found. The
   hit/NOHIT boundary there is a codimension-1 set and its pieces are not named here.

## 10. Checks run

- `uv run totum three_bodies/leaves/r2-g7-f3-rational-cp-non-homothetic.totum.py`: runs,
  checks the BP inequalities (tidal bound, constant pull-in, the saddle block) and the
  rational conic arithmetic. It reports "not finished", with 8 theorems resting on `sorry`
  and 2 on stated assumptions (the two `given` hypotheses in the inequality checks).
- `--sorries` on that file lists the eight named steps: the stable manifold theorem, the null
  union of curves, the HE' dichotomy, the finite-time hit search, the rational distances, and
  the three open statements (i), U2' and Theorem E's equivalence. The last of these is a hand
  proof written in section 8 and held as a `sorry` because the program does not model
  recursive sets.
- Not run: `--sorries` on `general_theorem.totum.py`, the test suite and ruff (told not to).
- Float scan of section 6(d): evidence only, with no `.py` kept in the repo.
