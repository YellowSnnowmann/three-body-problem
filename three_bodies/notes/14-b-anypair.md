# 14. Leaf B when any of the three bodies can be the far one

**The question.** `the_end_state.totum.py` reduces "do three bodies with E < 0 and no hit stay
together for ever?" to a set J that the motion carries from turn to turn of the far body beyond S1
(leaf B). In the case "one energy, of any pair" of `what_staying_needs.csv` no pair is kept by
Hill's bound or by spin, so the far body can differ from trip to trip. That is 165 of the 195
starts: 67 leave, 27 hit, **71 are open** (55 late, 16 waiting in `any_start_longer.csv`). What does
B look like there, and how much of it can be shown?

**Verdict.**

- **Proved here: B is one claim at one section.** Call H: *there is phi0 > 0 such that, at every
  crossing of S1 outward by any body, -Phi of that body is at least phi0*, with
  Phi = R'^2 / 2 - G M / R + C / (2 R^2) as in `fact_what_is_left`. Beyond S1, Phi never rises
  while the body goes out. So from a crossing with Phi <= -phi0 the next turn is within G M / phi0,
  and the margin of the pair that was left is between B / (4 R) and 16 B / (15 R) there
  (`b_anypair.totum.py`, B3a, B3b). The induction over crossings is `repeats` (B5), with H as its
  `each`. H is enough for B. I did not show it is needed.
- **Proved here: the three pairs are one condition.** At a turn beyond S1 the two pairs that hold the
  far body have E_pair >= E + 14 W / 15 (B2a). So "all three pairs keep E + e" is the one condition
  on the pair that was left, and a handover has to carry that one only. At the start all three pairs
  are above E for each of the 71 open starts.
- **Not proved: H.** It is the whole of B in other coordinates. It is a bound on the Kepler map of
  the problem: the map from one outward crossing of S1 to the next. Nothing in the folder bounds it
  for a start without symmetry.
- **No run reaches the region where B speaks.** S1 is 53 to 10^11 over the 165 starts and the three
  bodies as the far one (about 10^5 in the middle). The largest R at a turn in any run is 0.035 S1.
  So no run tests B. They test the wider claim that a far body, at least 3 r from the other two,
  keeps its margin.
- **The far body changes in about half of the open starts**, and the change follows the class of
  `kam_for_the_195.csv`: of 34 nested starts 3 change it in some run, of 37 whose ellipses cross, 31.

## 1. The tree

```text
B, one energy of any pair
|- A    all three pairs above E at x0, 71 open starts, run                       P
|- B0   does the far body pass S1 at all?
|  |- B0a  R stays within S1 + rho for ever (STAY), or a first crossing comes     L
|  `- B0b  no run has a turn beyond 0.035 S1                                      M
|- B1   after a turn beyond S1 the far body falls to S1                           C
|- B2   the handover
|  |- B2a  the two pairs that hold the far body keep 14 W / 15                    P
|  |- B2b  one far body at a crossing                                             C
|  |- B2c  the same body goes out again                                           O  as "one energy"
|  |- B2d  a new body goes out                                                    O  new here
|  `- B2e  across a handover u moves far more than with the same body             M
|- B3   from a crossing to the next turn
|  |- B3a  Phi <= -phi0: a turn within G M / phi0                                 P
|  `- B3b  the margin there is B / R, up to a factor of 4                         P
|- B4   no two within d, at the turns and between them                            O  with every case
|- B5   the induction over the crossings                                          P  `each` is H
`- H     the whole of B at one section                                            O
```

P: proved by the prover. C: a theorem of `fact_what_is_left`, called. L: logic. M: measured, proves
nothing. O: open, with a `sorry`. `uv run totum examples/three_bodies/b_anypair.totum.py` prints it
and checks the counts below against the data (it takes about 2 minutes).

**Why a crossing and not a turn.** At a turn the margin is U - T, the pull of the far body on the pair
less its motion about them, and R = B / e up to a factor of 4. So "e is bounded below at every turn" and
"R is bounded at every turn" are one claim (B3b). It is no help to ask it at the turn: what is
uncontrolled is the passage through the middle, where all three are within S1. The energy of the
far body is nearly kept outside it. So the claim sits at the section R = S1, R' > 0, where one body
is out, the others are near each other, and `far_body_cannot_change` says which. That is the
Kepler map of the problem. I took the name from the literature on it (Chirikov, and the
oscillating motions of Chazy), which I did not read here.

**What B0 says.** Either R stays within S1 + rho for ever, and then the three stay and there is
nothing to carry, or there is a first crossing, and H is about all later ones. So a proof of B is
about starts that reach S1, and for those the first alternative is as hard as STAY itself.

**A set J that makes B true by definition.** Let J* be the states from which every later crossing has
-Phi >= phi0. Then B holds for J* by its definition, and C too. So the content of B is not B but A for
J*: that the start is in it. `the_end_state` says what J has to be: a set made of whole motions,
that finite data can name. J* is that, with no finite name.

## 2. What the runs saw

`b_anypair_exact.py` follows each open start with the exact steps of `what_could_be_kept_map.py`.
`b_anypair_map.py` follows them in floats, to a guess. A turn counts if R >= 3 r there. Both write
`data/b_anypair_cases.csv`; the float steps are in `data/b_anypair_steps.csv`.

| Open starts (71) | exact runs | float runs | either |
| --- | --- | --- | --- |
| far body changes | 13 | 32 | 34 |
| never changes, 2 turns or more | 35 | 38 | 37 do not change in any run |
| too few turns | 23 | 1 | 34 change, 37 do not |

The exact runs reach 2 to 12,303 s, with a median of 344 s, and found 876 turns and 55 handovers.
11 of the 71 never finished a step in an hour and have no rows. The float runs reach up to 623,434 s,
35,458 turns and 1,644 handovers. They are not the exact motion: for start 1129 the floats see a pair
at 6e-4 at t = 134, and the exact run to t = 652 sees no hit. So they say how often, and not where.

- **The 37 that never change it** (31 nested, 6 not) reduce, in the runs, to the one-energy tree:
  they need B2c only. **The 34 that change it** need B2d too, which the single-pair cases lack.
- **Where the loss is.** From turn to turn with the same far body, u = (E_pair - E) / W is within a
  factor of 2 in 99.8% of 33,730 float steps. Across a handover it is in 33% of 1,644, and falls
  below half in 34%, and below a tenth in 4%. A guess, but it puts B2d where H would be broken.
- **Floats end** in 33 of the open starts with one body past R = 10^4 and no turn (a guess that it
  leaves), in 2 (317, 1743) with the step shrunk to nothing (a hit, as far as floats go), and in 36
  at the budget. In 18 floats see a pair within 1/1000 between turns, so B4 is not idle.
- **Start 317** has 13 turns with u < 0 in the float run (E_pair below E at a turn). That is not a
  refutation: R is far below S1.

## 3. What is shared with the other cases

The same statement, whichever body is far: B1, B2b, B3a, B3b, B5, and B4. The theorems are written
for one number -Phi, and `whichever_body_is_far_...` of `leaves_a_and_c` already gives the margin of
the lightest B. The step B2c is that of "one energy". H is the claim to put into every tree. B2a
and B2d are new, and B2d is the only claim that the case with one far body does not have. B4 is the C2
and C3 of `leaves_a_and_c.totum.py`.

## 4. What is left

**The core is H, and in it B2d.** The smallest exact statement I can make of it: for a start with
E < 0 and no hit, the body that goes out after the passage through the middle has -Phi >= phi0 at
S1, where phi0 does not depend on the trip. Nothing shown here tells which trips can break it.
What would: a number kept by the passage (no loss), or losses that add up (a torus), as B5 says.

**Next, in order of what it would teach:**

1. Run the exact stepper far enough to cross S1 for a start where S1 is small (start 98 has 70 when its heavy
   body is the far one, and 303 for body 0, where its runs reach R = 10). It would be the first test of H.
2. Put the 11 starts that have no exact rows through a stepper with a cap per step.
3. Settle B4 for the 18 starts whose floats see a pair within 1/1000: an exact run to the time that
   floats name, as a hit or as no hit.

**What a reader has to check.** That `scales` of `b_anypair_map.py` follows
`the_spin_of_the_far_body_is_bounded` (S1 depends on which body is far, through its reduced mass).
That the two givens of B3b are those of `leaves_a_and_c`. That "far" in the runs is the body not in
the nearest pair, with R >= 3 r.
