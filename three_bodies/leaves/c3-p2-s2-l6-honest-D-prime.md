# c3-p2-s2-l6: the honest D'

Core problem c3-p2, strategy S2, part (iii). Status: **reduced.** The statement as given is
ill-posed in one clause, "D' diverges on Z". This file settles that clause exactly, in three
parts (section 3). The rest is proved from named hand joins.
Program: [c3-p2-s2-l6-honest-D-prime.chem.py](c3-p2-s2-l6-honest-D-prime.chem.py).
Ten theorems. Seven are checked (one of them under its stated hypotheses, with `given`). Three
rest on named `sorry`s.

What is new since the first attempt (sections 3 and 4):

- **(a) Theorem R.** Every D' built from *robust* sound verifiers diverges on all of Z. Robust
  means that a verifier accepting a rational start also accepts every rational start close
  enough to it. Interval, bracket and float-free validated runs are robust. This proof does not
  need the open sublemma GL-int of g5-p2.
- **(b) The clause "for every sound D'" is exactly the existence question.** Some sound D'
  halts on a point of Z iff Z contains a rational start. So the clause cannot be shown without
  settling whether a rational start has a parabolic final escape.
- **(c) Theorem L.** Take a single sound D'' that halts on all of Z and names the last crossing.
  If it exists, S2-l1 gives a computable separation. The converse is a named sorry with its
  joins listed.

## 0. Joins made by reading, and sources

- [t2-dovetail-semidecision](t2-dovetail-semidecision.md): **read, whole.** It gives the
  dovetail, halting exactly when some pair accepts, a sound output, and the runtime correction.
- [t3-necessary-semidecidability](t3-necessary-semidecidability.md): **read, whole.** It gives
  Theorem 1: a decision method exists iff B, P and O are each r.e. relative to X.
- [c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md) (S2-l1): **read**,
  sections 0 to 4. It gives Theorem L1 and Corollary C1: Z_sec is decidable iff a certificate
  scheme exists iff a computable separation phi exists. S2-l1 is proved-conditional. It rests on
  its own sorry (Delta is a computable real) and, for the global version, on its J6.
- [r2-g5-p2-no-open-certificate-for-equality](r2-g5-p2-no-open-certificate-for-equality.md)
  (g5-p2): **read**, sections 0 to 8. I use Step 1 (both signs of Delta at a fixed d0 near
  Sigma) and the robustness claim of section 3.
- [r2-g5-p2-open-searches-halt-off-sigma](r2-g5-p2-open-searches-halt-off-sigma.md):
  **read, whole.** I use it for this: FAST halts exactly on Delta > 0 and is sound, so the orbit
  escapes with positive limit speed.
- [r2-g5-p2-rational-points-on-sigma](r2-g5-p2-rational-points-on-sigma.md): header **read.**
  Whether Sigma has a rational point is not decided there.
- [p1-zero-speed-iff-gap-zero](p1-zero-speed-iff-gap-zero.md): header and setting **read.** It
  is conditional on note 16 (H16), which I did **not** read.
- `three_bodies/general_theorem.chem.py`: **read**, lines 1 to 340: the docstrings and the
  bodies of `a_hit_or_a_leaver_with_speed_to_spare_is_always_found`,
  `each_kind_of_leaving_is_found`, `a_later_hit_is_decided_too` and
  `what_goes_on_for_ever_is_one_of_three_kinds`. I did not import it. `use` looks beside this
  file and in the chemlean library, and the file is in neither.
- `LEAF_B.md`, rows T1 to T3, P1 to P3 and F1 to F3: **read.**
- Chazy 1922, Marchal and Saari 1976, van der Hoeven: **not read.** Nothing here rests on them.
- No float run. No web search.

**Hand joins that no program checks:**

- **(J-F)** For E < 0, a hit is found in finite time by a sound search. So is a positive-speed
  leaver of a bound pair, with the pair's later hit decided. This is the checked theorem
  `general_theorem.a_hit_or_a_leaver_with_speed_to_spare_is_always_found`, which I read. It
  appears here as the sorry `the_F_verifiers_below_zero_are_sound_and_complete`, because it is
  not called. Its own hand joins are listed in its docstring.
- **(J-X)** B, P and O partition X. X is the set of starts with E < 0, no hit and no
  positive-speed escape (`what_goes_on_for_ever_is_one_of_three_kinds`, read; t3 J3).
- **(J-Z)** Z = P. A start of P has a last outward crossing of each large section S, at a
  finite time, and its state there is on Sigma (Delta = 0). A section state on Sigma, taken
  as a start, is in P. Source: p1 and g5-p2 J2, conditional on H16.
- **(J-S)** Every verifier put in the list is sound on rational starts (t1 and the family
  leaves).
- **(J-U)** The dovetail facts of t2: step-bounded simulation and finite witness lists.
- **(J-R)** The flow from a rational start exists on a finite interval with no hit. Then it
  depends continuously on the start (textbook, g5-p2 J3). Its strict finite-time inequalities
  hold on an open set of starts (g5-p2 section 3, read). An interval or bracket computation is
  an instance of such a predicate (g5-p2 J4, by hand).

## 1. Setting and names

A start is a rational tuple: masses, positions, velocities, G, and hit size d. Fix the masses,
G and d. Write Q for the rational points of the position-velocity space, and Dom for the starts
in Q with E < 0. The sign of E is decided exactly (t1, Part A, proved), so D' may branch on it.
Inside Dom:

- HIT: two bodies come within d at some time.
- LEAVE: there is no hit, and one body leaves with a positive limit speed.
- X = Dom minus (HIT and LEAVE). By (J-X), X splits into B, P and O, which are disjoint.

Z is the set of starts with a parabolic (zero-speed) final escape. By (J-Z), Z = P. So
"outside Z, B and O" means Dom minus X, that is HIT and LEAVE.

**Pair energy.** Say a body leaves with limit speed c > 0, and the reduced mass is mu > 0. In
the limit E = (1/2) mu c^2 + E_pair, so E_pair < E < 0, and the pair left behind is bound. This is
why the leaver case for E < 0 has no zero-speed clause, and why (J-F) covers it. The algebra is
checked for every case with `given`/`show`:
`a_positive_speed_leaver_leaves_a_bound_pair_below_zero_energy`.

## 2. The corrected statement and its proof

**Theorem D'.** Fix a finite list V_1, ..., V_n of verifiers. Each has an answer a_j in
{HIT, LEAVE, B, P, O}. Let D' be the dovetail of t2 over the list, run on x in Dom. Assume
(J-S), (J-F), (J-X) and (J-U). Then:

1. **(Sound.)** If D'(x) halts, its answer is the true kind of x.
2. **(Halts on HIT and LEAVE.)** If the list contains the two F-verifiers, D'(x) halts for
   every x in Dom minus X.
3. **(Exactly the certified set.)** D'(x) halts iff some V_j accepts x on some witness. On B
   and O it halts only through a verifier with answer B or O.
4. **(Time.)** D'(x) halts at stage c(x) = min over accepting (j, w) of max(j, |w|, t_j(x, w))
   (t2). The runtime is not a function of the witness length alone (t2, corrected).

*Proof.* (1) is t2 (ii): the output is an accepted pair, and soundness gives its answer. (2) is
(J-F) plus t2 (i). The F-verifiers accept every x with a hit, or with a positive-speed leaver,
which leaves a bound pair (section 1). So some pair accepts and D' halts, and by (1) the answer is
true. (3) is t2 (iii) and (i), plus soundness and the disjointness of the kinds. (4) is t2. QED

The finite model checks (1) to (3) over every list of three verifiers, every true kind and every
sound acceptance table: `a_sound_dovetail_never_outputs_a_wrong_kind`,
`halts_on_every_start_of_the_F_branch_when_the_F_verifiers_are_complete`,
`a_halt_on_B_or_O_needs_a_B_or_O_verifier`, and
`with_no_verifier_for_P_the_dovetail_never_halts_on_P`. The model covers the schedule logic
only, not the dynamics.

## 3. The clause "D' diverges on Z", settled

The task asks for a D' that diverges on Z. Read as "every sound D' diverges on Z", that is not a
fact about procedures. It is a fact about Z, and it has three exact forms.

**(a) Robust lists: proved, from the joins.** Call a verifier V *robust* if this holds for every
rational start x0 that V accepts: there is an open ball U around x0 such that V accepts every
rational start in U, possibly with other witnesses. Theorem R (section 4): a robust verifier
that is sound on rational starts accepts no start of P. Hence:

> **Corollary R.** Let every verifier in the list be robust and sound. Then D' diverges on all
> of Z, whatever their answers are.

The F-verifiers of (J-F), and every bracket or interval verifier, are robust by (J-R). So are the
stay families with an open certificate. So the D' that the repository has today diverges on Z.
This is a theorem about the class of verifiers, not a remark about a list that happens to have no
P-verifier.

**(b) All sound lists: equivalent to the existence half.**

> **Proposition E.** Some sound D' halts on some start of Z iff Z contains a rational start.

*Proof.* (=>) D' runs only on rational starts, so a halt on a start of Z means that start is a
rational point of Z. (<=) Let z be a rational start in Z. The verifier "accept x iff x = z, with
answer P" is computable, since equality of rational tuples is decided. It is sound, since z is in
Z = P. Put it in the list. Then D' halts on z. QED

So "every sound D' diverges on Z" is the same statement as "no rational start has a parabolic
final escape". That is the open existence question of c3-p2 (g5-p2 rational points on Sigma). It
cannot be shown from the existing leaves, and I do not claim it. The point verifier is not robust:
its accepting set is a single point (`the_point_verifier_is_sound_and_not_robust`). This fits
(a). An exact closed condition is the only way past Theorem R, which is the "exact algebraic form"
that strategy S2 points to.

**(c) One uniform D'' for all of Z: equivalent to a separation, in one direction proved.** See
Theorem L in section 5.

## 4. Theorem R

**Theorem R.** Assume (J-Z), (J-R), H16 (d), (e) as g5-p2 J1 states it, and that FAST is sound
(open-searches leaf). Let V be a verifier with answer P that is robust and sound on rational
starts. Then V accepts no start of P.

*Proof.* Suppose V accepts x0 in P. By robustness there is an open ball U around x0 such that V
accepts every rational start in U.

Step 1 (a section point near the crossing with Delta > 0). By (J-Z), the orbit of x0 makes its
last outward crossing of a large section S at a finite time t0, at a state y0 = (d0, v0) with
Delta(y0) = 0. By H16 (g5-p2 J1), 0 < 1/sqrt(S) <= v0 < 3/sqrt(S) = vmax. So for every small
w' > 0 the section state y_w' = (d0, v0 + w') is in the section, and Delta(y_w') = w' > 0. This is
g5-p2 Step 1. It moves v only, at the fixed d0, so it needs no interior point of the H16 domain.

Step 2 (pull back into U). The orbit of x0 has no hit on [0, t0] (x0 is in P, so it never has a
hit). The flow map Phi_t0 is a homeomorphism from a neighbourhood of x0 onto a neighbourhood of
y0, by (J-R), with the inverse flow Phi_(-t0). So for w' small enough, x_w' = Phi_(-t0)(y_w') is
in U. It is a real start, not always rational. Its orbit reaches y_w' at time t0 with no hit.

Step 3 (an open set of escapes). FAST halts on y_w', because Delta(y_w') > 0. It certifies
positive-speed escape from a strict finite-time inequality on the flow from y_w', checked at
some time t1. So the predicate "no hit on [0, t0 + t1], and the FAST inequalities hold at time
t0 + t1" holds at x_w'. By (J-R) it holds on an open set A around x_w'. Each start in A escapes
with positive limit speed, or has a hit. Either way it is not in P.

Step 4 (a rational start in both). A meet U is open and contains x_w', so it is not empty.
Rational starts are dense, so it holds a rational start x1. V accepts x1, since x1 is in U. By
soundness x1 is in P. But x1 is in A, so it is not in P. This is a contradiction. QED

**Notes on the proof.**

- It uses the *global* reading of P. A start of P must have no zero-speed escape *ever*
  undone, and Step 3 rules this out through a positive-speed escape, not through a return.
  So the open sublemma GL-int of g5-p2 section 5 (return points might later be parabolic) is
  not needed. Only the Delta > 0 side of Step 1 is used.
- It uses soundness on rational starts only. It does not need soundness on real starts.
- It uses nothing about how V works inside. Robustness is the only property used. A type-2
  machine, which reads x only through rational approximations, is robust when it is sound for
  every valid name of each rational start: the finitely many answers it read remain valid for all
  starts close enough. That remark is by hand and is not used above.
- Toy check: the program puts a made-up threshold at 1/3 on a one-dimensional section. Every open
  cell with eighths as ends around 1/3 holds a rational start with Delta > 0
  (`a_robust_verifier_for_P_that_accepts_the_threshold_is_unsound`). It illustrates the proof and
  proves nothing about v*. Theorem R itself is the sorry `a_robust_sound_verifier_accepts_no_start_of_P`,
  as it rests on (J-Z) and (J-R).

## 5. Theorem L: the P-branch and the separation function

S2-l1 works on section states x = (d, v) in D_sec, with Z_sec = {Delta = 0}. A rational section
state is itself a rational start, written in Jacobi coordinates, with rational masses. Here is
the uniform question.

Call a verifier V_P *indexed* if it accepts pairs (x, k), with answer "x is in P, and the last
outward crossing of section S is crossing number k". Crossing 0 is the start itself when the start
lies on the section and moves outward. It is *complete* if every x in P is accepted with its true
k.

**Theorem L.** Assume (J-Z) and the hypotheses of S2-l1 Theorem L1.

- **(=>, proved by hand.)** Say a sound and complete indexed P-verifier exists. Then Z_sec has a
  certificate scheme. So, by S2-l1 C1, Z_sec is decidable and a computable separation phi exists.
- **(<=, not shown.)** Say a computable phi exists in the global form of S2-l1, extended to
  computable section states. Then a sound and complete P-verifier exists on rational starts, and
  the D' of section 2 with it added halts on all of Z.

*Proof of (=>).* Let x be in D_sec. Put Cert(x, c) iff c is a witness on which V_P accepts
(x, 0).

- *Sound.* Cert(x, c) says that x is in P and that its last outward crossing of S is x itself.
  By (J-Z) that crossing state has Delta = 0. So x is in Z_sec.
- *Complete.* Let x be in Z_sec. By g5-p2 J2 (Theorem A, under H16), the orbit stays at R >= S
  for all t >= 0, with R' tending to 0. So x is in P. Its outward crossing at time 0 is the last
  one, since R >= S afterwards and v > 0 at time 0. By completeness some c gives Cert(x, c).

So Cert is a certificate scheme for Z_sec, and S2-l1 C1 gives the rest. QED

Why the index is needed: without it, a P-verifier accepts x in D_sec when Delta(x) < 0, if the
orbit comes back and is parabolic at a later crossing. That is the global question GL, which is
open. To decide Z_sec from such a verifier, one would have to tell Delta = 0 from Delta < 0 after
it accepts. TURN gives "Delta < 0" only as a c.e. event, so this does not decide.

*Why (<=) is not shown.* It needs four steps. (i) The global phi of S2-l1 (its J6, plus the
extension to computable points of K). (ii) The crossing state of a rational start at a large
section is a computable real, uniformly. The crossing is transversal (v0 > 0), but the uniform
computation is not written in any leaf. (iii) The crossing state lies in the H16 family K, and
this is decided. (iv) No hit before the crossing, and none after it. Before: a finite-time
search, which is open-certified only away from a touch at exactly d. After: H16 must keep the
inner pair from hitting along the stable manifold. Each step is plausible. None is shown here.
The named sorry is `a_separation_gives_a_complete_P_verifier`.

By Theorem R such a P-verifier **cannot** be robust. The non-robust part is the phi test
"|A_n| < phi(x)/2". It reads x exactly through phi(x), a pointwise bound that may shrink to 0
along points near Z. This is consistent with section 3 (a).

## 6. The honest D for the repository

> There is a sound dovetailed procedure D' on rational starts of negative energy. It halts on
> every start with a hit or with a positive-speed leaver. It halts on those starts of B that a
> finite family certifies. It never halts on O, as no O-verifier exists. While its verifiers are
> robust, as all of them are today, it never halts on Z = P (Theorem R).
>
> Whether some sound procedure halts on some start of Z is exactly whether a rational start has
> a parabolic final escape (Proposition E). That question is open. A procedure that halts on all
> of Z, naming the last crossing, yields a computable separation function for Delta (Theorem L,
> =>). Whether it can halt on all of X is the question whether B, P and O are each r.e. relative
> to X (t3, Theorem 1). That question is also open.

## 7. The open searches of P2 add nothing to the halting set

The P2 searches TURN and FAST of the open-searches leaf halt at every crossing off Sigma.

- FAST certifies a positive-speed leaver. That is LEAVE, which the F-verifier already finds.
- TURN certifies a return at this crossing. That holds for B, for O, and for P at every crossing
  before the last one. So it names no kind.
- Both are robust. So by Theorem R, no combination of them proves P.

## 8. Residual cases with E >= 0 (recorded, not used)

- **E = 0, no hit, no positive-speed leaver.** The size grows and all three part
  (`fact_what_is_left`, as general_theorem quotes it). D' halts there only with a finite
  certificate of no hit, which is the open clearance of F3.
- **E > 0, kind 3.** general_theorem part 2 says the method ends, unless the two that part do so
  with exactly zero speed. That is another exact equality, the same shape as P2. Theorem R has an
  analogue there, but it is not shown.

## 9. Status and what is left

| Part | Status |
| --- | --- |
| D' sound on every output | Proved from (J-S), (J-U). Finite model checked. |
| D' halts on HIT and LEAVE, E < 0 | Proved from (J-F), a checked theorem of general_theorem, read, not called. |
| Pair energy below zero | Checked for every case (`given`/`show`). |
| Robust sound D' diverges on Z (Theorem R) | Proved by hand from (J-Z), (J-R), H16 J1, FAST sound. Sorry in program. Toy checked. |
| "Every sound D' diverges on Z" | **Equivalent to "Z has no rational start"** (Proposition E). Open. |
| Uniform indexed P-verifier => phi | Proved by hand from S2-l1 C1 and (J-Z). |
| phi => P-verifier | **Not shown.** Four steps listed in section 5. Sorry. |
| D' halts on B and O | **Not claimed.** B only on certified families. O on none. |

Smaller statements left:

1. (J-F): call `a_hit_or_a_leaver_with_speed_to_spare_is_always_found` from a program in
   `three_bodies/`, so that its sorries show through. That needs a file outside `leaves/`, or a
   library path. It is not open mathematics.
2. (J-Z): rests on H16 (note 16, not read by me, hand proof).
3. Whether Z has a rational start (Proposition E). It is the existence half of c3-p2. By Theorem
   R, any proof that it does must use an exact closed condition.
4. Theorem L (<=), steps (i) to (iv) of section 5.
5. An O-verifier (O1 to O3), completeness of the B-verifiers on B (T3), and the E >= 0 residuals.

Checks run: `uv run chemlean` on the program (10 theorems: 3 on named sorries, 1 resting on
assumptions, which is the `given` of the pair-energy theorem), and `--sorries` (it lists the 3
sorries named above). `uv run chemlean --sorries three_bodies/general_theorem.chem.py` was
run. It reports 10 theorems, 1 on sorry and 9 on assumptions, and lists only
`what_is_left_is_open`. Theorem `a_hit_or_a_leaver_with_speed_to_spare_is_always_found` does not
call it. So (J-F) is a checked theorem with the hand joins of its docstring. The only gap in
using it is that it is not called from here. Not run: ruff and pytest, which the task forbids.
