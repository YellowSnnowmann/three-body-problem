# Where the work stands, and how to take it up

Read this first if you are a new agent. Then read [`AGENTS.md`](AGENTS.md) and
[`three_bodies/README.md`](three_bodies/README.md).

## The question

For an exact rational start with E < 0 and no hit, do the three bodies stay together for ever?
Beyond a size S1, STAY holds iff the far body turns back every trip and there is e > 0 with
E_pair(n) ≥ E + e at each turn (proved). The tree has three leaves over those turns:

- **A:** the start is in a set J. A finite exact check. Closed relative to J.
- **B:** J is carried from turn to turn for ever. **Open for every start without symmetry.**
- **C:** J gives the margin e, and no hit at *any* moment, not only at turns. Closed for the margin;
  the no-hit part needs a spin floor and belongs with B.

## What is closed

E ≥ 0; every hit and every escape with speed to spare (a certificate per start); leaves A and C
relative to J; symmetric families; three closed motions in boxes (note 12, not exact fractions).
Start B2 (masses 1, 1, 1/10): the KAM inequality holds, 0.2306 < 1, if a cited theorem holds
(note 9).

## What is open, and what a J cannot be

About 88 of the 2,000 sampled starts wait on Leaf B. A J must be made of whole motions. So it is
not a box, a funnel, energy and spin alone, or a sign-only monotone number (notes 8, 10, 13).
A start that is inside a KAM torus has no wall around it. For the 195 sampled, no KAM route exists
(note 9).

## The core every case reduces to

1. **Summable loss.** The per-trip loss of u (the far-turn margin) is summable, or at least
   inf u_n > 0. A bound of the one-trip tide better than the a-priori one is needed
   (`b_oneenergy`, B2e; `j_trip` once it lands).
2. **Spin floor.** The near pair's spin stays above s_hit = √(2nkd) on every trip, so there is no
   hit between turns (`j_nohit`; `b_planar` P3.5; `b_oneenergy` B3d). The torque has to cancel
   between trips, because the sum of per-trip bounds diverges.
3. **Handover.** The far body is the same on every trip. Proved for the 8 starts with a Hill-kept
   pair (`j_hill`); open for the rest of the any-pair case.

A J that holds the start and carries 1 and 2 would close Leaf B for it, and answer Herman's
question for that start's level.

## Where to attack first

Starts that are both slow in the box follower and nested: **376, 1320, 1955, 1126, 1532**
(`j_horizon`, `j_secular`, `b_nested`). Planar start **1772** looks like a regular secular cycle
(`b_planar`). Idea not yet tried: the orbit-averaged secular energy of the nested orbits with the
octupole term (`j_secular`, `j_data`). Do not chase starts 35, 61, 199, 280: they leave.
Starts 1743 and 1102 may be a counterexample to a hierarchy J (floats, unconfirmed).

## Map of the files

| Folder item | What it is |
| --- | --- |
| `notes/13-j-*.md` | Seven ingredient studies for J: monotone, trip, secular, hill, data, horizon, nohit |
| `notes/14-b-*.md` | Leaf B cut by kind of start: comparable, nested, planar, oneenergy, spins, anypair |
| `j_*.chem.py`, `b_*.chem.py` | The programs. Each has a `# Prints:` comment from a real run |
| `*_map.py`, `j_data_*.py`, `j_nohit_table.py` | Scripts that make the data. Slow; run by hand |
| `data/j_*`, `data/b_*` | Their output. Floats are guesses; exact rows say so |
| `tests/test_b_nested.py` | Tests of `b_nested.py` |

Each `.chem.py` ends "not finished" with the `sorry` it names. That is meant. Run one with
`uv run chemlean three_bodies/<name>.chem.py` (from a machine that is not loaded; some take minutes).

## Honest limits

- No start is shown to stay as an exact fraction. No J exists. Leaf B is not closed anywhere
  without symmetry.
- Many sources were cited from memory and never read; each note marks which. Notes 5 and 7 are
  hand arguments no expert has checked.
- Float runs are guesses. Runs in these notes were cut by wall time on a machine at load 250 to
  300, so turn counts are lower than an idle run would give.
- Theorem counts and assumption counts are not comparable between programs.
- Files that use `repeats(..., using=[earlier])` need the chemlean PR `induction-rests-on-induction`.
  Until it merges they do not check against chemlean `main`.

## Not yet brought over

Three agents were still running when this was written, in chemlean worktrees:
`three-body-j-trip` (note 13, one-trip increments), `three-body-b-spins` (note 14, three spins),
`three-body-b-anypair` (note 14, one energy of any pair). Their files arrive in a later PR.
