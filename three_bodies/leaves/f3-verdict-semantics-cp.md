# f3-verdict-semantics-cp: what the F3 verdict may say at E = 0

Node F3, kind reduction. Status: **proved-conditional**. The statement as given is
partly ill-posed. Section 5 gives the corrected version. What is shown is a hand
proof plus exact checks in `f3-verdict-semantics-cp.totum.py`. One piece stays open
and is named.

## Joins made by reading, and sources

- J0 (2026-12-17). Claims 1 and 2 are calls now, not `sorry`s:
  `conditional_report_is_sound` calls F-b and F-c, and `no_bounded_orbit_at_zero_energy`
  calls F-a (all of `fact_what_is_left`, with no `sorry`). Read: NOHIT here is no collision
  (no gap reaches 0, and the motion goes on for all t >= 0), while F-b is stated for gaps that
  stay at least some d > 0. F-b uses that floor only for the far body's spin in its second
  case, where the pair is bound, and the no-floor spin bound of
  [b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
  (section 9, checked there) takes its place; the far-body theorems take any bound on that
  spin. F-a takes no floor (no theorem it calls is given anything about d).
- J1. The `.totum.py` checks the numbers of one example (Section 4), and calls F-a, F-b
  and F-c for Sections 2 and 3. It does not check Sections 5 or 6. Those are hand proofs.
  One open step is left: `f3_clearance_of_parabolic_orbits` (until 2026-12-17,
  `conditional_report_is_sound` and `no_bounded_orbit_at_zero_energy` were `sorry`s too).
  Since 2026-12-18 it is no `sorry` of its own: it calls the same open step of
  b4-f-foundations-f3-clearance-of-parabolic-orbits (J5).
- J5 (2026-12-18). `f3_clearance_of_parabolic_orbits` calls
  `effective_clearance_on_the_residual_branch` (decide m(x) > d for every exact rational
  E = 0 start with no positive-speed escape, homothetic or not; a named `sorry` there) and
  `clearance_on_the_residual_branch_is_the_gap_comparison` (CLEAR(d) iff m(x) > d, and a hit at
  a finite time if m(x) <= d; it rests on F-b and the named attainment `sorry` there). Read:
  NOHIT and HIT in the open statement are at the hit distance d, the repository's hit
  convention (LEAF_B.md, F1 to F3), as the step's name (clearance) and Sections 5 to 7 ("clears",
  "a pair floor") use them; so NOHIT(d) is CLEAR(d). The "no collision" of J0 is the weakest
  reading, used for Claims 1 and 2 only: CP under it gives CP under NOHIT(d). And an exact start
  is an exact rational one, as everywhere in node F.
- J2. That the hypotheses of the conditional report are those of
  `fact_what_is_left.what_is_left_at_zero_energy` is read, not checked.
- J3. The homothetic ansatz and the scaling law (Section 4) are standard and
  used without proof. They are stated in the file header.
- J4. The reading of "STAY" as "defined for all time and bounded" (Section 3) is the
  repository's convention in `LEAF_B.md` and the docstring of
  `what_goes_on_for_ever_is_one_of_three_kinds`. It is a choice of words.
- Sources read: `LEAF_B.md` (node F3, T1), `general_theorem.totum.py`
  (`what_is_left_is_open`, `what_goes_on_for_ever_is_one_of_three_kinds`, top
  docstring), `fact_what_is_left.totum.py` (the zero-energy theorems, their
  docstrings and the statement of `what_is_left_at_zero_energy`),
  `for_ever_parting.totum.py` (top docstring, `three_that_part_are_found_some_day`,
  `a_leaver_of_a_loose_pair_is_found_some_day`, `a_pair_with_this_much_spin_is_never_d_apart`).
  I did not re-read the bodies of the proofs in `fact_zero_*`. I use only their stated
  conclusions.
- Quoted, NOT read: Marchal and Saari 1976 (named in `general_theorem.totum.py`).
  Nothing here rests on it.
- Sibling leaf `f3-exact-homothetic-clearance.totum.py` exists. Its `.md` does not,
  and I did not read the `.totum.py`. I cite it only as the place the homothetic
  family belongs. Nothing here rests on it.

## 1. Words

Fix an exact valid start x with total energy E = 0 (G = 1, positive masses).

- HIT: some two bodies meet at a finite time. NOHIT is its negation. Claims 1 and 2 hold in this
  sense, so also at d; section 7's open step is at d (J5).
- ESC: no hit, and one body leaves with a positive limit speed ("speed to spare").
- ALLPART: no hit, and every distance tends to infinity.
- STAY: the motion exists for all time, and all distances stay below a fixed size.
- SIZE: the largest distance tends to infinity.

Facts used from the repository (all `.totum.py` theorems, no `sorry`):

- F-a. `at_zero_energy_the_size_grows_for_ever`: E = 0 and NOHIT give SIZE. It
  needs no hypothesis on speeds.
- F-b. `what_is_left_at_zero_energy`: E = 0, NOHIT and not ESC give ALLPART.
- F-c. `at_zero_energy_all_speeds_shrink_with_the_distances`, joined with F-b by
  `at_zero_energy_all_three_part_and_the_speeds_tend_to_0`: the speeds from the
  centre then tend to 0.

Caution. The docstring of F-c says "E = 0: all three part" and leaves out
"no hit, no one leaves with speed to spare". F-b states them. Both hypotheses are
needed. ESC at E = 0 is not excluded by F-a to F-c, and a body leaving a bound
pair is exactly that case. So the hypothesis "not ESC" in the task is
right and must be carried.

## 2. The conditional report is sound (clause (i))

Define the F3 verdict CP(x): "if NOHIT and not ESC, then ALLPART and all
limiting speeds are 0".

**Claim 1.** For every exact E = 0 start, CP(x) is a true statement.

Proof. It is the implication F-b and F-c. The conclusion of F-b is ALLPART.
F-c adds the speeds. No fact about x beyond E = 0 is used. QED (hand join J2; since
2026-12-17 a call, with the floor read as in J0).

Two consequences.

1. CP is true whatever the program did. A timeout, a bad horizon or a found hit
   cannot falsify it. If x hits, the hypothesis fails and CP is true and empty.
2. CP is not a claim about the fate of x. It does not say NOHIT. A verdict
   that reports CP and nothing else must not be read as "no hit".

The program may print CP exactly when (E = 0 is certified by A1/A2) and (the search
to the horizon found neither a hit nor an escape certificate). The second condition is
only a label of where the search stopped. It does not enter the truth of CP. This
answers the case "valid exact start, no hit found up to the horizon and not
escaping with positive speed to spare": the verdict set is {CP}, as asked.

## 3. Boundedness needs none of this

**Claim 2.** At E = 0, STAY is false for every exact valid start.

Proof. Case HIT: the motion does not exist for all time, so not STAY by the
definition. Case NOHIT: F-a gives SIZE, so the distances pass every bound. Not STAY.
QED. (hand join: the case split, J4; since 2026-12-17 a call to F-a, J0.)

So the boundedness question at E = 0 has the answer "no". Its inputs are only the
sign of E (decided by the A-leaves) and Claim 2. No NOHIT certificate is needed,
because the two cases agree. This is the sense in which "E = 0, STAY and NOHIT are
incompatible".

Two corrections to the sentence "answered by the sign of E alone".

1. At E = 0 yes. At E < 0 the sign does not settle it. That side is the part
   `what_is_left_is_open` is about.
2. At E > 0 it is also "no" by the same Lagrange-Jacobi idea, but that is **not**
   shown here. I use nothing about E > 0.

Convention warning. If STAY is read on the maximal interval of existence, a
homothetic collapse (Section 4) is bounded on [0, 40/3) and the answer at E = 0 is
not "no". The repository's convention is for all time. Under it, Claim 2 is right.

## 4. A timeout cannot certify NOHIT (clause (ii))

Exact witness, checked in the `.totum.py`. Masses 1, 1, 1 and G = 1. Bodies on a
line at -10, 0, 10 with speeds +1/2, 0, -1/2.

- Energy: T = 1/4 and U = 1/10 + 1/10 + 1/20 = 1/4, so E = 0.
- J3 (read): x_i = s_i a(t) with s = (-1, 0, 1) is a solution. The outer body feels
  1/(4a^2) + 1/a^2 = 5/(4a^2), the middle one feels 0. So a'' = -5/(4a^2) and E = 0
  gives a'^2 = 5/(2a). At a = 10 that is 1/4, matching v = 1/2 (checked).
- Hit time: (2/3) a0^(3/2) = sqrt(5/2) T. Squared, (3T/2)^2 (5/2) = a0^3 holds at
  T = 40/3 (checked). All three bodies meet at the origin at T = 40/3, and not before.
- Scaling (J3, read): length L = mu^2, speed 1/mu, time mu^3. Data stay rational for
  integer mu. Start: a = 10 mu^2, v = 1/(2 mu). Hit time 40 mu^3 / 3. Checked for
  mu = 1, 2, 10.

**Claim 3.** For every finite horizon H there is a valid exact E = 0 start whose
first hit is after H. More exactly, any horizon rule H(x) that is below the
hit time on this family fails. Since T = (40/3)(a/10)^(3/2), a horizon polynomial in
the data of degree below 3/2 in a (or constant) fails.

So a rule "no hit found to the horizon, therefore NOHIT" is unsound at E = 0.

What is not shown. A uniform computable majorant of all hit times would turn
NOHIT into a decidable question, and nobody is known to have one. I do not claim
that no horizon works. I claim that none is **proved**, so (ii) stands as: never
infer NOHIT from a timeout unless a certificate proves the horizon bound.

## 5. Clause (iii) is wrong as given

The task says NOHIT at E = 0 may come from "loose-pair escape with positive speed
(open set, found in finite time) or an exact homothetic orbit". Two problems.

**5a. The escape family cannot serve inside the residual branch.** The verdict set was
defined for starts with "not escaping with positive speed to spare". A
certificate of positive-speed escape (the leaver test) shows that a body leaves with speed to spare, if
there is no hit. It does not by itself show NOHIT (see 5b), so it proves the leaving part of ESC and not
all of it. Such a start is not in this branch. It gets the verdict ESC-or-HIT, a different one. So that family is not available to
certify NOHIT here.

**5b. An escape certificate is not a NOHIT certificate.** The found-some-day theorems
(`a_leaver_of_a_loose_pair_is_found_some_day`) say the leaver test says yes in the
end. They are about the leaver. `LEAF_B.md` (F1 and F2) says the same: a positive-speed
escape alone does not certify the later binary clearance. The pair can still
hit unless a floor holds on the whole future. The repository's tool is the spin and
energy test `never_this_near` (`a_pair_with_this_much_spin_is_never_d_apart`). Its
hypotheses are the extra data. So an ESC verdict that also claims NOHIT needs the
leaver certificate **and** a pair floor, with their joins.

**5c. Homothetic is not a certificate of clearance by itself either.** An exact
homothetic start (a central configuration with radial velocities) is a family, as
Section 4 shows, and half of it hits. Which members clear is the business of
`f3-exact-homothetic-clearance`, not this leaf. Here it is one member of the allowed list.

## 6. The corrected statement

Say a program is T-sound at E = 0 when every answer it accepts is true. Answers are of
three kinds: CP, the unconditional NOHIT, and the unconditional HIT. And STAY = no.

**Theorem (proved-conditional on J2, J4 and F-a, F-b, F-c).**

1. CP and "STAY is false" are true at every exact E = 0 start. Printing them
   can never break T-soundness.
2. HIT is sound if it comes with a finite computation that exhibits the meeting
   (a certificate checked in finitely many steps). Not shown here, and not
   needed beyond the repository's existing hit convention.
3. Unconditional NOHIT is T-sound only if it comes with a certificate whose
   hypotheses cover the whole future of this exact start (a bare NOHIT print may happen to be
   true, but nothing then makes the program sound; sufficiency is as good as the certificate). Therefore (a) it is never
   inferred from a timeout, unless the certificate proves a hit-time bound, and (b) it
   is never inferred from an escape certificate alone. (c) The families
   known to give it are: an exact homothetic orbit that clears, and an escape with a
   pair floor (the latter lies in ESC, not in the residual branch).

The original "iff" is replaced: (i) is **sufficient** for soundness of the
conditional line, and is not necessary, since a program may print less. Clause (iii)
as a closed list is not necessary either: a new family proved sound may be added.
What is necessary is "only with a whole-future certificate", which is 3.

## 7. What stays open, and what the T-node must carry

The residual class R0: exact valid start, E = 0, no escape with speed to spare, not
decided homothetic. For R0 the repository gives CP, and gives no way to decide
HIT or NOHIT. Orbits there are completely parabolic: if NOHIT they have ALLPART and all
limiting speeds 0. The strict speed test of `for_ever_parting` cannot certify them, since
its margin is the speed to spare, which is 0 here.

Hypothesis for node T1 to carry, named `HYP-F3`: "For starts in R0 the program
returns CP and the answer UNKNOWN for clearance. It never returns NOHIT for them without
a whole-future certificate." With HYP-F3, T1 holds on E = 0. Without it, T1 is not
claimed.

The open statement is `f3_clearance_of_parabolic_orbits` in the `.totum.py`: a finite
certificate of NOHIT(d) or HIT(d), at the hit distance d (J5), for every R0 start. It is open. Since 2026-12-18 it calls the same
step of b4-f-foundations-f3-clearance-of-parabolic-orbits, `effective_clearance_on_the_residual_branch`
with the gap comparison (J5), instead of holding a `sorry` of its own.

**What `what_is_left_is_open` does and does not cover.** Its text asks whether a method
can tell stay, one leaves with no speed to spare, and one swings out for every start with
E of 0 or below. At E = 0, by F-a and F-b, stay and swinging out are empty
whenever NOHIT holds, and the third kind is replaced by ALLPART. The sentence does not
mention clearance, and does not list ALLPART. So the sorry must not be read as covering
R0. A reader who sees `what_is_left_is_open` as the only open item at E = 0 has missed
`f3_clearance_of_parabolic_orbits`. I did not edit `general_theorem.totum.py`. The
suggestion is to add that second named sorry there, or to keep it in this leaf and cite it.

## 8. Status

- Claims 1 and 2: proved by hand from named repository theorems. Conditional on the joins
  J2 and J4.
- Claim 3: proved, with a rational example checked by exact arithmetic. The ansatz and
  scaling are read (J3).
- Corrected statement (Section 6): proved-conditional.
- Open: clearance for R0. Not claimed.
- Also: `totum` reports 1 theorem resting on assumptions, `hit_time_is_cubic_in_the_data`.
  It only restates the hit-time law (read, J3) as algebra; it does not derive it.
- Checks run: `uv run totum three_bodies/leaves/f3-verdict-semantics-cp.totum.py`
  passes. `--sorries` on that file listed the three named sorries. Since 2026-12-17
  (totum 0.6.0): `not finished (8 theorems; resting 1 on sorry, 3 on assumptions)`, one
  `sorry` (`f3_clearance_of_parabolic_orbits`); about 11 s, most of it `fact_what_is_left`.
  Since 2026-12-18: `not finished (8 theorems; resting 1 on sorry, 4 on assumptions)`; it lists
  the two `sorry`s of b4-f-foundations-f3-clearance-of-parabolic-orbits that the open step now
  calls (the attainment, and `effective_clearance_on_the_residual_branch`); about 8 s. `--sorries` on
  `general_theorem.totum.py` was not run (deferred, and I edited no totum or other file).
