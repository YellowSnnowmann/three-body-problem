# b4-f-foundations-rational-cp-and-pericentre

Serves node **F3** of [LEAF_B.md](../../../LEAF_B.md) (zero-energy classification and clearance).
Carries inventory residuals **f-foundations-r37** (the pericentre knife-edge) and
**f-foundations-r38** (rational non-homothetic CP starts) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 1. Program:
[b4-f-foundations-rational-cp-and-pericentre.totum.py](b4-f-foundations-rational-cp-and-pericentre.totum.py).
It joins the two round-2 leaves
[r2-g7-f3-pair-pericentre-knife-edge](r2-g7-f3-pair-pericentre-knife-edge.md) and
[r2-g7-f3-rational-cp-non-homothetic](r2-g7-f3-rational-cp-non-homothetic.md), re-checks their
algebra in one program, and adds four new results.

**Status: reduced.** The two halves are **proved-conditional** on the named hand joins of
section 6 (Theorem T, Theorem A, the sharpened Theorem E′, and the textbook or repository input
each names). The three existence cores are **open and not decided**: a non-trivial rational tie
(r37), a rational non-homothetic CP start (r38 / O1), and U2′ off the collinear slice.
`strict_closed` is **false**: the program rests on named `sorry`s, several joins are made by
reading, and the three existence questions are open new mathematics. This is a reduction, not closure.

**What is new here.** (1) The scaling symmetry is **shown** (section 2c), so Theorem T and the range
theorem no longer rest on it as a `sorry`. (2) **Theorem R** (section 2f): `m` maps the real escape
branch onto `(0, infinity)` (given a nonempty branch); a rational ray hits a fixed `d` only under a
rational-square condition. (3) **Theorem N′** (section 3f): rational non-homothetic CP starts, if any,
come in infinite rational scaling orbits. (4) **The equal-mass Euler collinear central configuration
is proved exactly** (section 3g), supplying that case of `a_is_a_central_configuration` in
[f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md). (5) r37 and r38 are **one
obstruction type** (section 4): rational points of a real-analytic level set.

## 0. Words

Fix the exact rational masses, gravity `G = 1`, and hit distance `d > 0` of
`three_bodies/general_theorem.totum.py`. Its convention, from `fact_the_pair_returns.totum.py` ("a hit
is a moment with `r = d`") and the docstring ("any size `d` at which two bodies hit"), is that a hit
is a pair gap `<= d` at a finite time:

- **HIT (NEAR(d))**: some pair gap is at most `d` at a finite time. The numerical search has a
  tolerance (it reports at `1.003 d`), so the *effective* search finds the open event "gap strictly
  below `d`"; the exact event is `gap <= d`.
- **NOHIT (CLEAR(d))**: every gap is `> d` for all `t >= 0`.
- `COLL`: a collision (some gap `0`). `CLEAR(d)` implies `noCOLL`.
- `CP`: no collision, and all three distances tend to infinity.
- `ESC` (the positive-speed escape branch): one body leaves with positive limit speed (`speed to
  spare`). As a branch predicate this is the escape alone; the no-hit condition is the separate
  `NOHIT`/`CLEAR(d)` above, and a start on the escape branch may still hit at `d` (that is exactly
  the clearance verdict r37 leaves open). The sources write `ESC` with "no hit" because they state
  it on the F3 residual branch, where no-hit is assumed; here the branch is used off that
  assumption (Theorem R, R1, R2 and section 4).

Two facts from the repository, stated with no `sorry` there and read here from
[f3-verdict-semantics-cp](f3-verdict-semantics-cp.md) section 1. There `HIT` is a collision and
`NOHIT` means "no collision ever"; this file's `NOHIT` above is the different `CLEAR(d)`. Both facts
use the source's `NOHIT`, which is `noCOLL`, and are written that way here:

- **F-a.** `E = 0` and `noCOLL` give SIZE (the largest distance passes every bound).
- **F-b.** `E = 0`, `noCOLL` and `not ESC` give ALLPART (all three distances tend to infinity).

So at `E = 0`, a `noCOLL` orbit is CP or ESC. "NOHIT" in the tasks below means `CLEAR(d)`.

**The knife-edge is a boundary of the verdict, not a value of a limit.** The clearance verdict is
read from `m(x) = inf over t >= 0 and over the three pairs of the gap`. Then (source section 4a):

| `m(x)` | verdict |
| --- | --- |
| `m < d` | NEAR, with a strict dip (some gap `< d`) |
| `m > d` | CLEAR |
| `m = d`, attained at a finite time | NEAR (a gap equals `d`); no strict dip |
| `m = d`, not attained (limit from above) | CLEAR (every gap `> d`) |

The last two rows give **opposite verdicts at the same real number `d`**. This is the knife-edge.
The tie set is `TIE = {x : m(x) = d}`.

## 1. What is proved and what is open

| Claim | Status | Rests on |
| --- | --- | --- |
| Exact clearance test for the osculating pair (Lemma 1) | proved, checked | Vieta; program |
| Tie set of the limit pair is the segment (T) | proved, checked | program |
| **Scaling symmetry** of the flow | **shown** | section 2c (ODE check); program checks the exponents |
| **Theorem T**: no open certificate decides the tie `m = d` | proved-conditional | J5 (open-certificate reading) |
| **Lemma M**: a CP start attains its minimum gap; a tail tie is ESC-only | shown by hand | continuity + coercivity, F-b |
| **Theorem R**: `m` maps the real ESC branch onto `(0, infinity)` (given a nonempty branch); the rational ray obstruction | **shown** | scaling (2c) |
| **Theorem A**: no open-set NOHIT certificate at a collinear CP start | proved-conditional | BP, (D), H1, H3 |
| Off the collinear slice: U2′ | **open** | — |
| **Theorem E′**: total verdict off the tie ⟺ CLEAR starts r.e. | **shown** | strict-dip search (argued) |
| **Claim H**: a hit (gap `<= d`) is semi-decidable | read from repo | general_theorem item 3 |
| **Euler collinear CC** (equal masses) is central | **shown**, checked | section 3g |
| Non-trivial **rational** tie (r37) | **open** | — |
| Rational non-homothetic CP start (r38 / O1) | **open** | — |

## 2. Part A. The pair pericentre knife edge (r37)

On the positive-speed escape branch (`v_inf > 0`) the pair `(i,j)` stays bound. Write
`mu = G(m_i+m_j)`, and for the limit pair `c^2 = c_inf^2`, `hn = hn_inf > 0`,
`q = q_inf = c^2/(mu(1+e))`, `e^2 = 1 - 2 hn c^2/mu^2`. Checked in the setting:
`q` and the apocentre `q2` are the roots of `2 hn x^2 - 2 mu x + c^2`.

### 2a. The exact test (proved, checked)

**Lemma 1.** For `hn > 0`: `d < q` if and only if `Phi(d) > 0` and `2 hn d < mu`, where
`Phi(d) = c^2 + 2 hn d^2 - 2 mu d`.

*Proof.* Vieta gives `Phi(d) = 2 hn (d-q)(d-q2)` (program:
`the_clearance_polynomial_factors_through_the_two_apsides`). If `d < q <= q2`, both factors are
negative, so `Phi(d) > 0`; and `2 hn d < 2 hn q <= hn(q+q2) = mu`. Conversely `2 hn d < mu`
gives `d < q2`; with `Phi(d) > 0` this forces `d < q`. Both directions are programs
(`a_gap_below_the_pericentre_...`, `a_positive_polynomial_and_a_small_two_hn_d_...`). QED.

**Corollary 2 (Claim K).** `c^2 >= 2 mu d` gives `q > d`. From `c^2 = 2 mu q - 2 hn q^2` and
`hn q^2 > 0`: `c^2 < 2 mu q`, so `2 mu d <= c^2 < 2 mu q` (program
`a_spin_squared_of_at_least_two_mu_d_clears_the_gap`).

### 2b. The tie set of the limit pair (proved, checked)

`q = d` iff `Phi(d) = 0` and `2 hn d <= mu`, i.e. the **segment**

    Sigma_d :  c^2 = 2 mu d - 2 hn d^2,     0 <= hn <= mu / (2 d).

On it `mu^2 - 2 hn c^2 = (mu - 2 hn d)^2`, so `e = 1 - 2 hn d/mu` and `c^2 = d mu (1+e)`, hence
`q = d` (programs `on_the_knife_edge_line_...`). At `hn = mu/(2d)` it touches `e = 0` (circular,
radius `d`) with the same slope `-2 d^2`; at `hn = 0` it is parabolic (program
`the_line_touches_the_circular_curve_and_ends_at_the_parabolic_point`, exact rationals).

### 2c. The scaling symmetry (shown)

This step was a `sorry` in the first attempt. It is shown here; the program checks only the
exponent bookkeeping (`the_newton_scaling_exponents_agree`,
`the_flow_scaling_sends_the_energy_to_lam_to_the_minus_two`).

**Lemma S (scaling).** Fix the masses and `G`. For `lam > 0` put `x_lam(t) = lam^2 X(t / lam^3)`.
Then `x_lam` solves Newton's equations (with the same masses and `G`) if and only if `X` does.
Moreover `E(x_lam) = lam^{-2} E(X)`, every gap scales by `lam^2`, so `m(x_lam) = lam^2 m(X)`, and
the time map `t -> t / lam^3` is a bijection of `[0, infinity)`, so attainment of the minimum is
preserved. If `X` is rational and `lam` is rational, `x_lam` is rational, and `x_lam -> X` as
`lam -> 1`.

*Proof.* Write the equations as `x_i'' = sum_{j != i} G m_j (x_j - x_i) / |x_j - x_i|^3`.
From `x_lam(t) = lam^2 X(t/lam^3)`: `x_lam'(t) = lam^{-1} X'(t/lam^3)` and
`x_lam''(t) = lam^{-4} X''(t/lam^3)`. The right side at `x_lam` is
`sum_j G m_j lam^2 (X_j - X_i) / (lam^6 |X_j - X_i|^3) = lam^{-4} X_i''(t/lam^3)`. The two sides
agree at every `t` exactly when `X` satisfies Newton at time `t/lam^3`. Since `lam > 0` the map is
invertible, giving both directions. The kinetic energy `T = (1/2) sum m_i |x'|^2` and the potential
`U = sum_{i<j} G m_i m_j / r_ij` are homogeneous of degree `2` and `1` in the lengths, so both scale
by `lam^{-2}`; each gap is a length, so it scales by `lam^2`. QED.

### 2d. Theorem T: no open certificate decides the tie

**Definition (J5).** A finite *open certificate* for a verdict at `x` is a finite object, checked by
finite exact arithmetic, whose soundness proves the verdict on a set `V` that is relatively open in
the `E = 0` surface and contains `x`. Every method that decides finitely many strict inequalities of
continuous functions of the data (interval enclosure, Lipschitz box, cone condition with margin) is
of this kind.

**Theorem T (proved, given J5 and Lemma S).** Let `x` be a start with `m(x) = d > 0`. Then no open
certificate proves CLEAR at `x`, and none proves NEAR at `x`.

*Proof.* Suppose `V`, open with `x` in `V`, is certified CLEAR. For `lam < 1` near 1, `x_lam` is in
`V` (Lemma S: `x_lam -> x`) and `m(x_lam) = lam^2 d < d`, so `x_lam` is NEAR. Contradiction. Suppose
`V` is certified NEAR. For `lam > 1` near 1, `x_lam` is in `V` and `m(x_lam) = lam^2 d > d`, so
`x_lam` is CLEAR. Contradiction. QED.

Remarks. (i) The theorem does not use the escape branch; it holds at the tie of any orbit.
(ii) A *non-open* exact argument at the tie (a symmetry, a homothetic solution, an algebraic
identity) is not excluded. (iii) A strict dip `m < d` and a strict margin `m > d` are the two open,
finite, certifiable sides.

### 2e. A CP start attains its minimum; a tail tie is ESC-only

**Lemma M (shown by hand).** Let `x` be CP (no collision, all `r_ij -> infinity`), any energy. Then
`g(t) = min over pairs r_ij(t)` is continuous on `[0, infinity)`, `g(t) -> infinity`, and its
infimum is attained at a finite time.

*Proof.* No collision keeps the three-body flow smooth on `[0, infinity)`, so `g` is continuous. All
pairs tend to infinity, so `g(t) -> infinity`. Fix `T` with `g(t) > g(0)+1` for `t > T`. Then
`inf_{t>=0} g = min( min_{[0,T]} g , inf_{t>T} g )`, and `inf_{t>T} g >= g(0)+1 > g(0) >=
min_{[0,T]} g` (as `0` is in `[0,T]`). So the infimum equals `min_{[0,T]} g`, attained on the
compact interval. QED.

**Consequence.** On a CP start, `m(x)` is attained. So a **tail tie** (infimum `d`, not attained,
all gaps `> d`) cannot lie on CP. By F-b, at `E = 0` a `noCOLL` orbit is CP or ESC; therefore an
`E = 0` tail tie lies on the **ESC** branch. On CP, `m = d` forces some gap `= d` at a finite time
(a true equality, a NEAR/hit at the boundary). This separates the two residuals: r37 (tail tie) lives
on ESC, r38/O1 (non-homothetic CP) lives on CP, and at `E = 0` the two branches are disjoint (in CP
all speeds tend to 0, so no body leaves with speed to spare). Closing one would not close the other.
And O1 gives a CP start whose minimum is attained, so it is **never** a tail tie; it yields a rational
tie (r37) only if that attained minimum equals the fixed `d` exactly, a codimension-one arithmetic
condition.

### 2f. The range of `m` and the ray obstruction (new)

**Theorem R (shown, from Lemma S; conditional on the escape branch being nonempty).** Suppose a real
ESC start exists. Then for `lam > 0` the scaled start `x_lam = (lam^2 x, v/lam)` is again ESC and
`m(x_lam) = lam^2 m(x)`, so `m` maps the real ESC branch **onto** `(0, infinity)`.

*Proof.* Scaling preserves `E = 0`, no collision, the escape with `v_inf > 0`, and the bound pair
(Lemma S), so `x_lam` is ESC; and `m` scales. Fix any real ESC `x` with `0 < m(x) < infinity`. Its
ray `{x_lam}` gives `m = lam^2 m(x)`, which runs over all of `(0, infinity)` as `lam` runs over
`(0, infinity)`. Since `m > 0` on ESC, the image is exactly `(0, infinity)`. QED. That the `E = 0`
escape branch is nonempty is a separate existence question, not proved here.

Corollaries (under the same hypothesis).

- **R1 (real ties).** For every `d > 0` the level set `{x ESC : m(x) = d}` is nonempty, and the two
  open sets `{m < d}` and `{m > d}` are nonempty.
- **R2 (the ray obstruction for r37).** Let `x` be a **rational** ESC start. Its **rational** ray
  members `x_lam`, `lam` in `Q*`, are rational ESC starts with `m(x_lam) = m(x) lam^2`. So the
  thresholds reached exactly by this one ray are `m(x) (Q*)^2`, a countable **dense** subset of
  `(0, infinity)` (squares of rationals are dense). The fixed `d` lies on the ray if and only if
  `d / m(x)` is the square of a rational. Thus scaling alone can certify a rational tie only under
  this square condition, and for a fixed `d` it usually does not.

This is the precise reason r37 is not settled by the scaling family: the family produces values
dense in `(0, infinity)` but pins the fixed `d` only against a square. A decision for the fixed `d`
must use the actual value of `m(x)`, not the flow's symmetry.

### 2g. r37: the non-trivial rational tie, open

**r37.** Does there exist a rational start `x` with `m(x) = d` whose minimum is not attained at
`t = 0`? Equivalently (by Lemma S, which maps `t = 0` to `t = 0` and so preserves attainment), the
same question with `m(x) = d / s^2` for a rational `s`; the non-attainment clause belongs to both
sides. The forward direction is `s = 1`; the converse scales the start by `s`.

- **Trivial ties (attained at `t = 0`).** These exist when the fixed masses and `d` admit a
  rational expanding homothetic start whose smallest initial gap is `d`. The equal-mass Euler data
  `(-10, 0, 10)`, **expanding** velocities `(-1/2, 0, +1/2)`, has `E = 0` and smallest initial gap
  `10`; its scale `a(t)` has `a(0) = 10`, `a'(0) = 1/2 > 0`, `a'^2 = 5/(2a)`, so `a` increases and
  the minimum gap is attained at `t = 0` (program
  `a_rational_expanding_homothetic_start_has_zero_energy_and_smallest_gap_ten`). The program
  `the_homothetic_expanding_example_has_a_rational_speed_at_gap_ten` checks the instance `d = 10`.
  In general, with min gap `d` and equal masses, `E = 0` forces `lambda^2 = 5/(2d)`, so `lambda` is
  rational exactly when `5/(2d)` is a rational square (argued by prime exponents, not checked by the
  program). That holds at `d = 10` (`lambda = 1/2`) and fails at `d = 1`, where `5/2` has the odd
  prime exponents `5` and `2^{-1}`. This matches
  [r2-g7-f3-rational-euler-homothetic-starts](r2-g7-f3-rational-euler-homothetic-starts.md), read in
  part: the reachable gaps are `10/q^2`, `q` rational, equivalently `10/d` a rational square. So for
  the fixed `d` of `general_theorem` a trivial rational tie exists only if `10/d` is a rational
  square; the source's "trivial rational ties exist" is loose for the fixed data. This does not
  affect r37, which asks about the *non-trivial* tie.
- **Why open.** For a genuine tail tie, `q_inf = d` is a codimension-one transcendental condition on
  the escape branch. The rationals are countable and the level set is null, so measure says nothing
  (Theorem R, given a nonempty escape branch, shows every ESC scaling ray crosses it). No exact
  solution, symmetry, or algebraic identity placing a rational start on it is known.

## 3. Part B. Rational non-homothetic CP starts (r38 / O1)

### 3a. The collinear bound pair hits (BP lemma, proved-conditional)

**Lemma BP.** In the collinear flow (`C`) at `E = 0`, a state with no collision for all time is CP.
Equivalently, every collinear `E = 0` state that is not CP collides in finite time (a HIT).

*Proof.* Suppose no collision ever and not CP. By (D) below the state is in `HE'`: eventually a pair
`(1,2)` has `r_12 <= D` for good, while the third body `k` recedes (`R -> infinity`). Order along
the line `x_1 < x_2 < x_3`; put `s = x_2 - x_1` in `(0,D]`, `R = x_3 - x_2`, `mu = m_1+m_2`.
Newton gives `s'' = -mu/s^2 + m_3(1/R^2 - 1/(R+s)^2)` and
`1/R^2 - 1/(R+s)^2 = s(2R+s)/(R^2(R+s)^2) <= 2 s/R^3` (program
`tide_is_at_most_two_s_over_R_cubed`). Once `4 m_3 D^3 < mu R^3` the tide is under `mu/(2D^2)` and
the pull is at most `-mu/D^2`, so `s'' <= -kappa` with `kappa = mu/(2D^2) > 0` (program
`a_bound_pair_with_a_far_third_body_is_pulled_in`). But `s'' <= -kappa` forces `s` negative in
finite time (program `constant_pull_in_ends_positivity`), contradicting `s > 0`. QED. (Joins: the
tide formula is hand ballistics, J7; (D) is read, J8.)

### 3b. Theorem A: no open-set NOHIT certificate at a collinear CP start

**Definition.** A finite *open-set certificate* for NOHIT (`CLEAR(d)`) at `x` is a finite object
proving that every `y` in some relatively open `V` containing `x` has NOHIT.

**Theorem A (proved-conditional on BP, (D), H1, H3).** Let `z` be a collinear state in `S0`, any
masses, line, plane or space. Every relatively open `V` of `S0` containing `z` contains a state with
a HIT. So no open-set certificate of NOHIT exists at `z`, homothetic or not.

*Proof.* `V` meets `C` in a nonempty relatively open `V_C`. If every state of `V_C` were NOHIT, then
(no collision, so by BP and (D)) it would be CP. By (S) the CP set in `C cap S0` is a union over
finitely many Euler saddles `e` of `W^s(e) x (0, infinity)`; each `W^s(e)` is, by H1, an injectively
immersed curve (a countable union of embedded arcs) in the 2-dimensional reduced space `X_C`, hence
null by H3. A countable union of null sets is null. But `V_C` is open and nonempty, so it has
positive measure and cannot lie in a null set. Contradiction. QED.

**Corollary A2.** The only certificates of NOHIT at collinear `R0` starts that can exist are
**closed** ones: exact equations holding on `W^s` (a symmetry, or the homothetic ansatz of
f3-exact-homothetic-clearance, now including the Euler collinear case of section 3g). Strict
inequalities cannot do it.

### 3c. Off the collinear slice: U2′ is open

Let `z` be a CP start with limit shape Euler or Lagrange, `z` off `C`.

**U2′.** Every neighbourhood `V` of `z` in `S0` contains a state with a HIT (gap at most `d`).

U2′ is true on `C` (Theorem A). Off `C` it is **open**. The gap in the task's argument: a bound pair
is not a hit, because its spin can be large and it then clears `d` (Claim K). A hand heuristic
(pair-spin grows along the approach to Euler, `c ~ e^((nu/2+lambda)tau)`) suggests U2′ may **fail**
for bent starts, in which case an open NOHIT certificate is conceivable off `C`. Not shown either
way. This is the residual the source calls O2.

### 3d. What the hit search is semi-decidable for (Claim H)

**Claim H (read).** There is a finite procedure that halts and exhibits a hit on every exact start
that has one; in the repository this is item 3 of the `general_theorem` docstring with
`a_hit_or_a_leaver_with_speed_to_spare_is_always_found`, read, not re-run. The exact hit event is a
gap `<= d` (closed). The implemented search reports at a `1.003 d` tolerance, so what it certifies is
a strict gap below `1.003 d`, not a strict gap below `d`. The **strict** version used below, "halts
and exhibits a gap strictly below `d`", is argued here, not read: the set `{some gap < d}` is open in
phase space; up to the first time the gap is below `d` the flow is smooth (no collision, `d > 0`),
and a validated enclosure with strict `r < d` finds it. Neither version halts on the boundary
`gap = d`; that closed event is the tie, and section 2d shows no open test decides it.

### 3e. Theorem E′: the total verdict, sharpened off the tie (shown)

This was a `sorry` in the first attempt. The proof is complete and is recorded here.

Let `P0` be the promise "exact valid `E = 0` start, not decided ESC", and let
`TIE = {x in P0 : m(x) = d}`.

**Theorem E′ (shown, with the strict-dip search of section 3d as input).** Restricted to `P0 \ TIE`,
a procedure halting with a correct HIT/NOHIT answer exists iff the CLEAR starts of `P0 \ TIE` are r.e.

*Proof.* (=>) The set where a decider answers CLEAR is r.e. (it is a program's output set).
(<=) Dovetail the strict-dip search of section 3d (argued, not read) with the CLEAR enumerator. Off
`TIE`, a start has `m != d`, so either `m < d` (some gap `< d`, the strict search halts) or `m > d`
(CLEAR, the enumerator halts). They cannot both halt, and the one that does is right. QED.

This is the source's Theorem E with the boundary made explicit: the source's r.e. statement is
correct **only after removing `TIE`**, because its hit search reports at the `1.003 d` tolerance and
does not halt on `gap = d`. `TIE` is exactly the residual r37. So the sorry
`f3_clearance_of_parabolic_orbits`, read as a total verdict, is equivalent to `TIE` being
absent-or-r.e.; that is open.

### 3f. r38 / O1: rational non-homothetic CP, open; and it comes in scaling orbits (new)

**O1.** Is there a rational `E = 0` start that is CP and not homothetic? Equivalently, a rational
point of `W^s(e) minus {e}` for a collinear Euler CC (or the Euler/Lagrange stable manifold off the
line).

**Theorem N′ (shown, from Lemma S).** The property "rational, `E = 0`, CP, not homothetic" is
invariant under the rational scaling group `lam` in `Q*`. Hence the set `N′` of such starts is a
union of rational scaling orbits, and is **either empty or infinite**. In particular r38 has no
"exactly one such start" answer.

*Proof.* Lemma S gives `E = 0`, CP, non-homothetic (the shape trajectory is unchanged, only its time
and length scale change) and rationality are preserved. The orbit `{x_lam : lam in Q*}` is infinite
because `m(x_lam) = lam^2 m(x)` takes distinct values. QED.

Remarks.

- Real ones exist: `W^s(e) minus {e}` is a curve through `e` with points other than `e` (H1); their
  reduced orbits are not constant, so they are not homothetic.
- Rational non-homothetic `E = 0` starts exist (equal masses, positions `-10,0,10`, velocities on
  the conic `a^2+ab+b^2 = 1/4`; program `conic_has_rational_non_homothetic_points`,
  `conic_points_have_energy_zero`; the homothetic points are `t = 0` and `t = -2`, program
  `conic_contains_both_homothetic_starts`). Their `E = 0` distances are rational (J12, a1).
- Whether any lies on `W^s` is **open**. A `W^s` point is a point of a curve with no known algebraic
  description; the rationals are countable and `W^s` is null, so measure says nothing. A float scan
  of the conic (source section 6d) found only `t = 0` surviving to time 3000, hits for the rest:
  evidence only, not proof. Rational equilateral starts never have `E = 0`
  ([f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md), as quoted in the source; not opened
  here), so the Lagrange homothetic rational start does not exist; a rational start with Lagrange
  *limit* shape is open like U2′.
- r38 is **mass- and `d`-dependent**: the rational homothetic CP family is nonempty only under the
  square condition of section 2g, which fails for some data. So the question is not a universal one;
  a proof either way is a statement about the specific curve `W^s(e)`.

### 3g. The Euler collinear central configuration (new)

The `sorry` `a_is_a_central_configuration` in
[f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md) is shown there for the equilateral
family and not for the collinear one; that leaf's own rational example is equilateral and does not
use the collinear case. The collinear equal-mass case is proved exactly here (program
`the_equal_mass_collinear_euler_configuration_is_central`), so the hypothesis is supplied for a
third case beyond the equilateral one.

**Lemma E0 (shown, checked).** With `G = 1`, masses `m_1 = m_2 = m_3 = 1`, and positions
`(x_1, x_2, x_3) = (-L, 0, L)`, `L > 0`: the centre of mass is `0`, and the acceleration of body `i`,
`sum_{j != i} m_j (x_j - x_i)/|x_j - x_i|^3`, equals `-kappa x_i` with `kappa = 5/(4 L^3) > 0`. So
`(-L, 0, L)` is a collinear Euler central configuration.

*Proof (checked).* Body 1: `(0-(-L))/L^3 + (L-(-L))/(2L)^3 = 1/L^2 + 1/(4L^2) = 5/(4L^2)`,
and `-kappa x_1 = -kappa(-L) = (5/(4L^3)) L = 5/(4L^2)`. Body 2: `(-L)/L^3 + L/L^3 = 0 = -kappa . 0`.
Body 3 by the mirror of body 1. The centre `(-L) + 0 + L = 0`. Each line is a polynomial identity
after clearing `L^2 > 0`, checked in the program. QED.

For general masses the Euler configuration exists (the positive root of Moulton's quintic,
[r2-g7-f3-euler-cc-existence](r2-g7-f3-euler-cc-existence.md), read in part), and `kappa = U/I > 0`;
the equal-mass value `kappa = 5/4` at normalized shape `(-1,0,1)` agrees with
[r2-g7-f3-rational-euler-homothetic-starts](r2-g7-f3-rational-euler-homothetic-starts.md). This
supplies the equal-mass collinear case of `a_is_a_central_configuration`; the general-mass existence
is not re-proved here.

## 4. The unified obstruction

r37 and r38 are the **same kind of question**: does a specific real-analytic set contain a rational
point?

- **r37**: does the level set `{m = d}` on the escape branch (a real-analytic hypersurface; Theorem
  R, given a nonempty branch, makes it and `{m<d}`, `{m>d}` nonempty) contain a rational point whose
  infimum is not attained?
- **r38**: does the stable curve `W^s(e)` (a real-analytic immersed curve; its physical lift
  `W^s(e) x (0, infinity)` contains the rational homothetic starts) contain a rational point other
  than a point of that homothetic family?

Both sets are **null** (H3 / codimension at least one) and **nowhere dense**, and the rationals are
countable and dense. So neither measure nor density decides the question: `measure = 0` does not
exclude a rational point, and `dense` does not force one onto a fixed null set. Both are excluded to
every open method (Theorems T and A): every method that decides finitely many strict inequalities of
continuous data fails at the tie, because the scaling ray crosses it. So any decision needs a
**closed / exact certificate at the specific point** (a symmetry, a homothetic ansatz, an algebraic
identity). For r37 no such identity is known; for r38 the only known closed certificates are the
homothetic ansatz (now including the Euler collinear case, section 3g) and the empty class of
algebraic first integrals. (That the three-body problem has no new algebraic first integral beyond
the classical ones is Bruns' theorem / Poincaré; quoted, not read, and nothing here rests on it.)

The two residuals differ only in the set: a difference level set for r37, the stable curve for r38.
This is one problem type with two instances.

## 5. Sources and read status

- **Read in full here**: the two source leaves
  `r2-g7-f3-pair-pericentre-knife-edge.md` and `r2-g7-f3-rational-cp-non-homothetic.md`;
  [f3-cp-structure](f3-cp-structure.md) (all sections); [f3-verdict-semantics-cp](f3-verdict-semantics-cp.md)
  (all sections); [LEAF_B.md](../../../LEAF_B.md), [CONTINUE.md](../../../CONTINUE.md),
  [leaves/README.md](README.md).
- **Read in part**: [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md) (through its
  Lemma and Step 2), [f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md)
  (sections 0 to 2), `r2-g7-f3-euler-cc-existence.md` (statement and proof header),
  `r2-g7-f3-rational-euler-homothetic-starts.md` (statement and section 1), [ROUND2.md](ROUND2.md)
  (the g7-f3 table), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) (the totals and section 1), and the
  hit-convention parts of `three_bodies/general_theorem.totum.py` (lines 168 to 264) and
  `fact_the_pair_returns.totum.py` (header).
- **Read through the sources, not opened here**: the four `fact_zero_*` programs behind (D), named in
  f3-cp-structure J1.
- **Quoted, not read**: the stable manifold theorem for a hyperbolic equilibrium (H1); a countable
  union of `C^1` curves in a surface is null (H3); Marchal and Saari 1976, behind the shape limit and
  (D); Moulton 1910, behind the Euler quintic; Bruns / Poincaré, behind the absence of new algebraic
  integrals. H1 and H3 are named `sorry`s where used. No paper is read in this leaf.
- **Not read**: notes 16, 89, 107, 108, 132, 178 to 187, McGehee, Saari-Hulkower. Nothing here rests
  on them.

## 6. Joins made by reading (no program checks these)

- **J1 (Kepler roots).** `q, q2` are the roots of `2 hn x^2 - 2 mu x + c^2`, and `q <= q2`. Textbook
  (Danby), not read; identical to source J1.
- **J2 (oscillating pair limits).** H_lim: `(c,hn) -> (c_inf, hn_inf)` with a `K/t` rate for
  `v_inf > 0`. Sorry `the_osculating_pair_has_limits_with_a_rate`.
- **J3 (passage minimum).** H_pass: each pass minimum is within `delta_n -> 0` of the osculating
  pericentre; `r(t) >= rho(t)`. Sorry `a_passage_minimum_is_within_...`.
- **J4 (tail clearance).** H_tail: `p3-strict-limit-clearance` for `q_inf > d`. Sorry
  `the_tail_is_clear_when_the_limit_pericentre_exceeds_d`.
- **J5 (open certificate).** The definition of "open certificate" and that a finite-time interval
  enclosure with strict inequalities is one. A choice of words.
- **J6 (computable m).** Under H_lim with computable `K`, `m(x)` is a computable real. Sorry
  `the_minimum_gap_is_a_computable_real_on_the_escape_branch`.
- **J7 (BP tide formula).** The collinear `s''` formula and the sign of the tide. Hand ballistics;
  the inequalities are checked.
- **J8 ((D) dichotomy).** `HE'` open, CP disjoint from it, non-colliding non-`HE'` is CP. Read from
  f3-cp-structure section 7, which reads four repo files. Sorry
  `no_collision_and_not_completely_parabolic_means_he_prime`.
- **J9 (hyperbolic stable manifold).** H1. Sorry `stable_manifold_of_a_hyperbolic_rest_point`.
- **J10 (null union).** H3. Sorry `a_countable_union_of_curves_is_null_in_a_surface`.
- **J11 (hit search).** Claim H (`gap <= d`) is read from `general_theorem` item 3; the strict-dip
  search is argued in section 3d. Sorry `hit_is_found_in_finite_time`.
- **J12 (rational distances).** `E = 0` with rational data gives rational distances, from a1. Sorry
  `rational_energy_zero_has_rational_distances`.
- **Shown, not read (no longer `sorry`)**: Lemma S (scaling, section 2c); Lemma M (section 2e);
  Theorem R and R2 (section 2f); Theorem E′ (section 3e); Lemma E0 (section 3g). Each is proved in
  this file.

## 7. New content in this leaf

1. **Lemma S** (scaling) is shown, not a `sorry`; Theorem T and R rest on it as a proved step.
2. **Theorem R** (range) and corollary **R2** (a rational ray reaches thresholds dense in
   `(0, infinity)` but pins a fixed `d` only against a rational square): the sharpened r37 obstruction.
3. **Lemma M** proves a tail tie at `E = 0` is **ESC-only**, separating r37 from r38.
4. **Theorem N′** (amplification): rational non-homothetic CP starts come in infinite rational
   scaling orbits, so r38 is an "empty or infinite" question.
5. **Lemma E0**: the equal-mass Euler collinear central configuration, supplying the collinear case
   of `a_is_a_central_configuration`.
6. **Section 4**: r37 and r38 are one obstruction type, rational points of a real-analytic level set.
7. **The trivial-tie square condition** (section 2g): a trivial tie at a fixed `d` needs `5/(2d)` a
   rational square.

## 8. Checks run

- `uv run totum three_bodies/leaves/b4-f-foundations-rational-cp-and-pericentre.totum.py`:
  `not finished (37 theorems; resting 12 on sorry, 14 on assumptions)`. Every checked theorem
  passes, no error line. The 14 on assumptions are the `given` hypotheses of the conditional
  algebra and Lemmas S and E0, met by earlier theorems on reading.
- `uv run totum --sorries` on the same file lists exactly 12 named steps: H_lim, H_pass, H_tail,
  computability of `m`, the **open** tail tie (r37); the stable manifold theorem, the null union, the
  HE′ dichotomy, the finite-time hit search, the rational distances; and the **open** r38/O1 and U2′.
- Markdown is 500 lines (limit 500). `ruff check` and `ruff format --check` pass on this program. Not
  run: pytest and `--sorries` on `general_theorem.totum.py` (repo-wide ruff has pre-existing failures).

## 9. What stays open (strictly smaller pieces)

1. **r37.** A rational start with `m(x) = d` not attained at `t = 0`; equivalently `m(x) = d/s^2`
   for a rational `s` (Lemma S, the non-attainment clause on both sides). Both outcomes open.
2. **r38 / O1.** A rational CP start on `W^s(e) minus {e}`, or a proof none exists. Open; it is
   either empty or infinite (N′).
3. **U2′.** Off the collinear slice, whether every neighbourhood of a bent CP start contains a HIT.
   The pair-spin-growth heuristic suggests it can fail.
4. The four conditional inputs H_lim, H_pass, H_tail, computable `m`, and the named `sorry`s H1, H3,
   (D), a1 rational distances.
