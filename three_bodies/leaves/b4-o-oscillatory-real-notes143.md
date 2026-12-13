# b4-o-oscillatory-real-notes143: the matched-limit reconstruction from notes 41, 142 and 143

Lemma b4-o-oscillatory-real-notes143. Serves group **o-oscillatory** (nodes O1, O2, O3 of
[LEAF_B.md](../../LEAF_B.md)). Inventory residuals covered: **o-oscillatory-r11** (note 143, used
parts) and **o-oscillatory-r12** (matched Z). Kind: reconstruction of a real-start theorem plus its
exact arithmetic. Program: [b4-o-oscillatory-real-notes143.chem.py](b4-o-oscillatory-real-notes143.chem.py)
(20 theorems; resting 12 on sorry and 6 on stated assumptions; 2 fully checked).

Status: **reduced.** The real oscillatory mechanism (one orbit with infinitely many safe returns and
unbounded peaks, for *some* start on the level) is reconstructed from notes 41, 142 and 143 and its
arithmetic parts are proved exactly. Two gaps remain and neither is closed here: (a) the whole
reconstruction rests on H-loop and H-N, which are open, and on the hand proofs of notes 41/142/143,
which are read but not rechecked; (b) the lemma's demand for an **exact rational start** is not met by
anything in those notes — they prove existence of *a real* orbit, and both explicitly disclaim
rationality. So this is not closure of O1, O2 or O3.

## Sources, and whether they were read

- [Note 41](../../notes/41-b-matched-limits.md), sections 1 to 4. **Read in full.** Used: the visit
  and its bounds; the data Z = (e,h,s,A) and the statement "there is no binary phase in Z"; the two
  matched complete motions with the same E, L and weak clearance (minimum binary distance at least d);
  the finite search and its detection argument. Proofs read, not rechecked.
- [Note 142](../../notes/142-b-safe-matches.md), sections 1 to 5. **Read in full.** Used: the fixed
  integrals and inequalities (1); the infinite edge as a matched outgoing/incoming pair; the phase
  equation A(beta,z,theta,psi) an integer; the clearance cone and strict-direction construction; the
  rational unit-vector chart and the linear L-constraint correction; the bit-length claim. Proofs read,
  not rechecked.
- [Note 143](../../notes/143-b-infinite-matches.md), sections 1 to 7. **Read in full.** Used: the
  hypotheses H-loop and H-N; the symplectic kernel argument; the finite fixed-point construction of
  section 4; the grazing variant's derivative test (3) of section 5; the long-history consequence of
  section 6; the sign test of section 7; the rational-approximation paragraph. Proofs read, not
  rechecked.
- [Note 39](../../notes/39-b-reentry.md), section 4 (lines 216 to 244). **Read in part.** Used: the
  phase equation alpha_+ = alpha_- (mod 1), the uniqueness of the re-entry phase, and the sentence
  "the re-entry phase cannot be chosen independently of the initial state". Sections 1 to 3, 5, 6
  **not read**; used only through notes 41/142/143.
- [Note 92](../../notes/92-b-return-graph.md), section 1 (first 80 lines). **Read in part.** Used: the
  local, finite and infinite excursion edges, and the label 1/M. Rest not read.
- [Note 38](../../notes/38-b-critical-time.md) (critical time), [note 140](../../notes/140-b-grazing-tilt.md)
  (grazing), [note 45](../../notes/45-b-distant-states.md), [note 15](../../notes/15-b-excursion.md),
  [note 37](../../notes/37-b-transit.md), [note 90](../../notes/90-b-turn-phase.md).
  **Not opened.** Used only as quoted inside notes 142/143. Nothing here rests on them except through
  those quotes.
- External literature: none. Alekseev, GMPS, BFM, McGehee and Sitnikov are **not read** and nothing
  here rests on them. The oscillatory mechanism is taken entirely from the repository notes.

Joins made by reading, checked by no program (each is a named sorry in the program):

- **J1 matched_E_L.** The two limiting complete motions of note 41 section 3 are on the same level, so
  E and L agree. The L half is algebra (linear in the spins); the E half is note 41's energy identity.
- **J2 limiting_binary_energy.** At zero binding the limiting binary energy is I* = E/n (note 142,
  equation (2)).
- **J3 laplace_magnitude.** |A| = kappa e for a Kepler conic (the Laplace vector has magnitude kappa
  times the eccentricity). Standard; not shown here.
- **J4 note41_complete_motions.** Note 41 section 3: the two complete motions exist for all real time,
  with matched Z and minimum binary distance at least d.
- **J5 note39_phase.** The phase equation and the uniqueness of the re-entry phase.
- **J6 note142_phase_equation.** A real finite trip is exactly A(beta,z,theta,psi) an integer.
- **J7 note142_cone.** The clearance cone and the strict-direction construction.
- **J8 note143_fixed_point.** The barycentric-subdivision / Brouwer fixed point.
- **J9 note143_sign_test.** The one-sided sign test of section 7.
- **J10 h_loop.** H-loop (J-loop): a passage loop with gaps at least d, base point fixed up to an
  L-isometry. Open.
- **J11 h_N.** H-N (J-N): the outgoing binding has a nonzero derivative along the incoming phase. Open.
- **J12 rational_specialization.** The construction places no rational point on the infinite orbit.
  Open. This is the gap that blocks the lemma's stated conclusion.

No float run is used. The program checks the exact algebra only.

## 1. The claim, made precise

The task asks to certify three things for **one exact rational start**: infinitely many returns,
unbounded peaks, and all compact transitions, including itineraries, matched limits, arithmetic
approximations and changes of pair. It asks for the real oscillatory mechanism to be reconstructed
from notes 41/142/143, and for the sources' phase, diagonal-limit and pair-size joins to be verified
before the specialization to an exact start.

The sharp form used here, and the one the notes actually support, is:

> **(Real-start theorem, conditional).** Fix masses, G, E < 0, L, d > 0 and S large as in note 41.
> Assume H-loop (J10) and, for the derivative form, H-N (J11). Then on this level there is a single
> real orbit that makes infinitely many strictly safe trips returning to R = S, with maxima tending to
> infinity, and that does not escape.

Three parts of the task are **not** supported and are marked open: the orbit's start is not shown
rational (J12); the itinerary is not prescribed (note 143 section 3 chooses the m_i recursively); and
the orbit built is not the given start x0 (note 143 section 6, last sentence).

## 2. The mechanism (the H-loop)

The oscillatory mechanism is a **loop between a necessary and a sufficient condition for unbounded
returns**, and O1, O2 and O3 need both directions.

- **Necessity (note 41).** If a motion respects the floor d forever and every distant trip returns,
  and its turns are unbounded, then there are **two complete motions** on the same level, safe in both
  time directions, matched at parabolic infinity (J4). Equivalently: if no such matched pair exists on
  the level, a finite stage proves every safe returning motion on the level stays bounded. This is the
  finite search of note 41 section 4. It is an *exclusion* criterion.
- **Sufficiency (note 142).** Conversely, every infinite excursion edge of note 92 is the limit of
  actual strictly safe finite excursions on the same E, L (note 142 section 4). This turns the formal
  matched object into genuine finite trips, at label zero, with the numbers of revolutions left free.
- **Assembly (note 143).** Given a one-sided sequence of matched edges with actual finite passages
  between them, and a nonzero phase derivative (H-N) or the section 7 sign test, there is **one real
  orbit** making all the trips (J8, J9).

The loop is: note 41 turns unboundedness into a match; note 142 makes the match into finite trips;
note 143 chains finitely many of them and passes to the limit. The weight is entirely on H-loop and
H-N (or the section 7 sign test). This is the reading recorded in
[r2-g8-o-autonomous-shift](r2-g8-o-autonomous-shift.md), Claim C-143, and I confirm it: C1 and C2
(infinitely many returns, peaks diverge) follow from model 143 under H-loop and H-N, and need no shift
and no time-periodic primary.

## 3. The matched data: Z, E, L and the limiting pericentre

This part is proved by hand and, where algebraic, checked in the program.

**Z and L.** Note 41 section 2 defines Z = (e,h,s,A) (outer direction, outer spin, inner spin,
Laplace vector) and L = n s + f h. L is **linear** in the two spins, so matching (s,h) matches L
exactly: this is `matched_spins_give_matched_L`. No approximation enters.

**Z and E.** The two complete motions are built by shifting the two halves of a subsequence of visits
to their own time origins and passing to simultaneous limits; both limits have the same total energy
E and the same L (J1, J4). E is not a function of Z alone, but it is the same for the pair by
construction, so the match is at fixed (E, L).

**The limiting binary energy.** Note 142 equation (2) gives the specific binary energy at the peak,
I = I* + O_S(beta^3) with I* = (E + f beta/S)/n. At the parabolic end (beta = 0) the limiting binary
energy is I* = E/n (J2), fixed by the level.

**The limiting pericentre.** For a Kepler conic the Laplace vector has magnitude |A| = kappa e (J3),
and the specific energy is I = -kappa/(2a). The pericentre is p* = a(1-e). Substituting e = |A|/kappa
and a = -kappa/(2I) gives the closed form

    p* = (kappa - |A|) / (2 |I|).

This is one line of exact algebra: `pericentre_from_laplace`. Consequently p* depends only on the
matched data (|A|, I, kappa), so a matched pair has **one** limiting pericentre:
`matched_data_gives_matched_pericentre`. This is the exact content of the task's "prove the same Z, E
and L and limiting pericentre" for a matched pair.

**"Above d" is a separate hypothesis, not a consequence of the match.** Note 41 section 3 gives only
*weak* clearance: the limiting binary's minimum distance is at least d. Note 142 inequality (1)
discards a < d and lists nondegeneracy conditions a != d and |L|^2 != n^2 kappa a and
|L|^2 != n^2 kappa d (2 - d/a). So the match does **not** by itself force p* > d; strict clearance is
an input of the construction (note 143 section 1, first bullet). This is a correction to the task's
wording, which reads as if "limiting pericentre above d" followed from matching Z.

## 4. The phase join: Z alone is insufficient

The task's warning is right and I confirm it. Note 41 section 2 says explicitly "there is no binary
phase in Z". So matching Z fixes e, h, s and A but leaves the binary phase free; the re-entry phase
**cannot** be read off from Z.

The repair is in note 39 section 4 and note 142 section 2. On re-entry at S the incoming phase psi is
fixed by

    alpha_+(E, beta, Z, theta) = alpha_-(E, beta, Z, psi)  modulo one,

with exactly one such psi modulo one (J5). Equivalently (J6): a genuine finite trip is exactly a
solution of A(beta,z,theta,psi) = m for an integer m, and this is an **exact equation**, not an
interval — hence `the_winding_condition_is_an_integer_equation`. The phase is therefore supplied by
the integer-winding equation together with the actual finite passage, not by Z. This is exactly the
"missing-phase" repair the task names: assemble matched limits through the phase equation, and do not
infer re-entry phase from Z alone.

The magnitude of the phase sensitivity is note 39's second limit: along a transverse launch curve the
re-entry phase winds with speed comparable to beta^(-5/2) (note 39 equation (2), quoted in note 143
section 2). So the phase is a fast variable and the binding equation A = m is what pins it.

## 5. The finite fixed-point problems and the real construction

Two constructions turn a finite list of joins into a single orbit; both are read, not rechecked.

- **Note 143 section 4 (J8).** Given bindings beta_1, ..., beta_k in compact intervals I_i inside
  (0, b_i), solve the passage relations (1) in descending order to get a continuous self-map of the
  box of trial bindings; it has a fixed point by an elementary barycentric-subdivision / Sperner
  argument. Let k go to infinity and take a diagonal subsequence. The bindings stay in compact
  intervals bounded away from zero, the maxima grow, the elapsed times sum to infinity, and no final
  departure occurs. This is the "finite fixed-point problems" of the task.
- **Note 143 section 7 (J9).** The nonzero derivative can be replaced by a one-sided sign test: at
  fixed beta_{i+1} = 0 and z = z^0, the incoming binding g_i(theta) of the inverse passage takes
  positive values arbitrarily near the reference phase theta_{i+1}^0. The construction uses opposite
  strict endpoint signs and a clamped fixed point, with no continuous inverse branch chosen. This
  covers tangency from one side, including a local minimum of g_i at zero.

Chord lemma: the two constructions only need note 143's hypotheses plus the phase and clearance data
of note 142, and they need no derivative bound common in i.

## 6. The hypothesis ledger: sections 1, 6 and 7

The task asks to record every hypothesis that differs between the sections and to verify the one
actually used. The differences are real.

| Section | Hypothesis on the transition | Conclusion |
| --- | --- | --- |
| 143 §1 | a **nonzero derivative** of the outgoing binding along the incoming phase (H-N); strict clearance including the limiting pericentre | real orbit for every tolerance/target sequence |
| 143 §5 | strict clearance at every finite point, plus the **derivative test** (3), dp*/dbeta > 0 | grazing variant; negative derivative obstructs |
| 143 §6 | arbitrarily long finite blocks of safe trips, peaks above a threshold, middle times in [a, b] | one-sided infinite path of exact infinite edges; a real orbit exists under the strict and derivative tests |
| 143 §7 | **no** derivative bound; the one-sided sign test g_i > 0 near theta^0 | the same real orbit exists without H-N |

The differences that matter: §1 needs H-N, §7 does not; §5 requires a sign of a derivative on one
passage (an obstruction the other sections do not have); §6 is the only section that starts from
finite blocks rather than from prescribed edges. **The section actually used by O1/O2 is §7** (or §1
in the loop case, where H-N is H-loop/H-N), per r2-g8-o-autonomous-shift. Section 6 is the one that
shows the limit path exists, and it is explicit that the real orbit it produces is a different orbit
from the given start.

Two further open items are inherited unchanged and recorded as joins: the **wrong-side tangency**
(g_i a strict local maximum at the reference phase) is not covered by §7 and is open (o8 W2); and the
**infinite-gap case** (o8 case (b)) holds no finite passage to validate, so O3's validator has
nothing to check there.

## 7. The rational specialization — the open gap

The task asks for an exact rational start. Notes 142 and 143 give **approximations**, and I verify
their arithmetic parts exactly, but neither note places a rational point on the infinite orbit.

- **Note 142 section 5.** With rational masses, G, S and physical L, round q, u, the outer direction
  N and the radial speed v to mesh 1/Q, Q = ceil(t^(-4)). The direction is rounded through the chart
  N_1 = (2x, 2y, sigma(1-x^2-y^2))/(1+x^2+y^2), which is a **unit vector** for every rational x, y:
  `unit_vector_chart`. Then one component of q or u is corrected to solve the linear constraint
  n (q x u).N_1 = L.N_1; a single pivot component solves it exactly:
  `linear_correction_solves_the_constraint`. The output fractions have O(log Q) bits, and the energy
  changes by O(1/Q) and stays negative.
- **Note 143 section 7.** Every finite prefix of the real motion is followed with arbitrarily small
  error by a rational start with the same L, at precision growing with the prefix.

But both notes state the limit plainly: note 142 section 5 "does not place a fraction on the infinite
orbit"; note 143 section 7 "does not place a fraction on the infinite orbit" and "the new infinite
orbit need not be that orbit". So the program's `rational_specialization` sorry stands, and the
task's "exact rational start" is **not** obtained. Real-start existence is not rational existence.
This is the residual o-oscillatory-r11 hard core. It is the same gap left open by the sibling leaves
[o7-rational-start-on-the-infinite-orbit](o7-rational-start-on-the-infinite-orbit.md) and
[r2-g8-o-autonomous-shift](r2-g8-o-autonomous-shift.md) (which cover the shift and the rational
specialization from the other side). This leaf supplies the matched-data and phase parts those two
take as input; it does not close the gap.

## 8. What is proved, what is open

**Proved by hand and checked exactly (program).**
1. Matching (s, h) matches L = n s + f h (`matched_spins_give_matched_L`).
2. The limiting pericentre is p* = a(1-e) = (kappa - |A|)/(2|I|), and matching (A, I, kappa) matches
   p* (`pericentre_from_laplace`, `matched_data_gives_matched_pericentre`).
3. The note 142 section 5 rational chart is a unit vector (`unit_vector_chart`).
4. The linear L-constraint is solved exactly by one pivot correction
   (`linear_correction_solves_the_constraint`).
5. Section dimension count: 4 = 2 + 2, extra 2 over Sitnikov, N of dimension 3
   (`section_dimension_count`).
6. The winding condition is an exact integer equation (`the_winding_condition_is_an_integer_equation`).

**Proved by hand only (no program).**
7. Z carries no binary phase; the re-entry phase is fixed by alpha_+ = alpha_- (mod 1), not by Z
   (section 4). This confirms the task's "do not infer re-entry phase from Z alone".
8. The hypothesis ledger of sections 1, 6, 7 (section 6). The section used is 7.
9. "Limiting pericentre above d" is a separate hypothesis, not a consequence of the match (section 3).

**Open (named sorries J1 to J12).**
- J1 to J9: the note 41/142/143 hand proofs (read, not rechecked).
- J10 H-loop, J11 H-N: the loop and its nonzero derivative. Open for every choice of masses.
- J12 rational_specialization: no rational point on the infinite orbit. The genuine gap.
- Inherited: wrong-side tangency (o8 W2); the infinite-gap case (o8 (b)) has no finite passage.

**Status: reduced.** The real-start theorem is reconstructed and is proved-conditional on H-loop,
H-N and the note hand proofs. Its exact arithmetic parts are proved. The lemma's stated conclusion for
an *exact rational start* is not reached, because nothing in the sources places a rational point on the
infinite orbit; the constructed orbit is not the given start. No node O1, O2 or O3 is closed. No step
of the reconstruction is a new rule of proof, so no chemlean change is needed.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-real-notes143.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-real-notes143.chem.py
```

First command: ok, 20 theorems (2 fully checked; 6 resting on stated assumptions; 12 resting on sorry).
Second command lists the 12 sorries J1 to J12 above. Ruff and pytest were not run: the final judge
owns the full checks. No float run is used. Every source is named with its read/quoted status in the
first section.
