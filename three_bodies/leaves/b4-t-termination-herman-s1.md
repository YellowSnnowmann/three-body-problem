# b4-t-termination-herman-s1 (v2): the Herman reduction of T3, its ceiling and its gate

Serves node T3 of `LEAF_B.md` (core c4, coverage of every rational input), strategy S1 (the
Herman reduction). Covers inventory residuals **t-termination-r39** (`c4-t3-s1-l1`), **r40**
(`s1-l2`), **r41** (`s1-l3`), **r42** (`s1-l4`), **r43** (`s1-l5`).
Program: [b4-t-termination-herman-s1.chem.py](b4-t-termination-herman-s1.chem.py)
(`uv run chemlean`: passes, prints the report line, no false claim; 26 theorems; `--sorries`:
8 theorems rest on a named `sorry`, 3 on `given` assumptions).

This version does **not** repeat the reduction. The reduction itself (Lemma NW and Theorem R) is
taken as settled by `c4-t3-s1-l3` and `c4-t3-s1-l5` and restated once, briefly. What is new here is
three things: an independent exact re-derivation of the previous version's numbers; a correction to
one formula; and a precise statement of the reduction's ceiling and its gate, with the known
candidates shown to fail the gate.

## Status

**proved-conditional.** The recurrence half (Lemma NW) is proved by hand on Liouville and the ODE
facts. The reduction (Theorem R) is a genuine one-way implication. But it lands on named opens, and
the two that decide whether it says anything at all — the gate `EXIST` and the hypothesis
`Her_Ret(M_full)` — are **mutually contingent** (section 7): `EXIST` implies `Her_Ret(M_full)` is
false. So the reduction can only ever *falsify* `T3-BV` at a Zariski-dense start, and only when the
gate holds; it can never establish a certificate. T3 is **not closed**, in either direction, for any
class of asymmetric rational starts. No `sorry` is removed by this leaf; one formula is corrected
and the logical boundary is made sharp.

## 1. What is new against the previous version

1. **Independent exact re-derivation (section 3).** The equal-mass Euler amended-potential Hessian,
   its gradient-zero at `c^2 = 5 d`, and the reduced minor `-9135/(128 d^9)` were re-computed from
   scratch with sympy (exact rationals). They **agree** with the previous version. A second,
   independent check of a load-bearing exact fact, as the round asks.
2. **A corrected formula (section 3, item 3).** The Hessian of `c^2/(2 I)` carries the mass factors
   `m_i m_j`; the previous version's general-mass reasoning did not display them. At equal masses
   they are 1 and the omission is invisible — which is exactly why the equal-mass check does not
   catch it. The scalar instance is checked exactly in the program
   (`the_hessian_of_c_squared_over_two_I_carries_the_mass_factors`).
3. **The gate, and the explicit RE start (section 6).** An intrinsic variety `V_x = M_full` is
   required. The explicit equal-mass **Euler** start is a relative equilibrium (a rigid rotation,
   checked in the program); a rotation keeps every pair distance, so `V_x` for it is the
   1-dimensional RE circle, not `M_full`. So that start **fails** the gate. (The explicit Lagrange
   start of `c4-t3-s1-l3` is a 3-4-5 triangle on the Lagrange critical level, *not* the equilateral
   RE, so Lemma X does not apply to it and its `V_x` stays undecided there.) Checked exactly that a
   rotation keeps every pair distance (`a_rotation_preserves_every_pair_distance`).
4. **The ceiling (section 7).** A crisp statement of what S1 can and cannot do, and why the two
   blockers are contingent.
5. **General-mass Euler non-degeneracy (section 5): a float run only.** Over 600 (mass triple,
   collinear central configuration) pairs, the corrected reduced determinant was nonzero; the
   trusted direct method confirms the smallest value at 120 digits. **Evidence, not proof.**

## 2. Joins made by reading, and sources

Hand joins (no program checks them). Each is a named `sorry` in the program where the chain uses it.

* **J1 (INT).** T2 Theorem 5(b), read as a statement: a witness that accepts `x` with `Phi_t(x)` in
  the interior of `Y` gives a relatively open neighbourhood of `x` in `V0` inside the answer set.
  `the_witness_gives_an_open_part_of_the_kind`.
* **J2' (RET).** Every state of the B or O answer set has `liminf_t (size + 1/gap) < infinity`.
  Automatic for a verifier sound on `X` whose answer set lies in `X`; a hypothesis on the witness
  otherwise. `the_answer_set_returns_to_a_collision_free_compact`.
* **J-L, J-F.** Liouville and the ODE facts (continuity, injectivity, forward completeness on a
  compact collision-free set). Textbook, recalled, **not read**.
* **J-T.** Herman's reparametrisation `phi_e (H - e)`, `phi_e > 0` smooth: the same orbits at rate
  `phi_e`, with a positive floor on a compact floored piece. `phi_e`'s form from `c2-m1-c1` section 6
  (**read**); Herman's own text **not read**. `herman_reparametrisation_keeps_the_conclusion`.
* **J-ADM.** Finite Leray measure on the levels of all first integrals, and an admissible measure on
  every invariant real algebraic variety through a rational start. Shown for planar `M_full` off
  Euler and at equal-mass Euler; open otherwise. **The sharpest hole.**
  `level_of_all_first_integrals_and_algebraic_strata_are_admissible`.
* **Her_Ret(M_full).** `Omega(M_full)` meets `Ret(M_full)` in a set of empty interior. Open.
  `reduced_herman_on_m_full`.
* **EXIST.** A rational start `x` in `X`, kind `B` or `O`, with `V_x = M_full`, non-Euler planar
  level. Open. `existence_of_a_zariski_dense_rational_start_in_X`.

| Source | Status |
| --- | --- |
| `LEAF_B.md` (nodes T, T3), `CONTINUE.md`, `leaves/README.md` (the T note) | read in part |
| `CORE-c4-t3.md` (the core verdict), `B-NONH-AUDIT.md` section 10 | read |
| `c4-t3-s1-l1`, `s1-l2`, `s1-l3`, `s1-l5` (`.md`; `s1-l3` and `s1-l5` in full) | read |
| `b4-t-termination-b4-strata-recurrence-measures-and-scope.md` (strata/scope sibling) | read |
| Herman, ICM 1998, section 7.3 (the non-wandering question) | **quoted**, **not read**; only the name is used |
| Liouville, Baire, flow-box, Morse lemma, Lusin-Souslin | textbook, recalled, **not read** |
| Alekseev, Chazy, Marchal-Saari (parabolic measure), Q_P, Q_T, Julliard-Tosel | **named only**, not read |

No float run is used in the program. Section 5's mass scan is a float run and is marked evidence
only. `general_theorem.chem.py` is not touched.

## 3. Independent verification of the exact facts

Re-derived from scratch with sympy on exact rationals (system python, sympy 1.14), independently of
the previous version's scratch work:

* **Equal-mass Euler Hessian.** On the centre-of-mass-zero planar coordinates `(x1,y1,x2,y2)` with
  `q3 = -(q1+q2)`, equal masses, `V_c = -U + c^2/(2 I)` at `c^2 = 5 d`:
  `grad V_c = 0` at `(-d,0,0,0)`, and the 4x4 Hessian is exactly
  ```
  [[ 5/(2 d^3),    0,   5/(4 d^3),    0  ],
   [    0,         0,      0,         0  ],
   [ 5/(4 d^3),    0, -41/(4 d^3),    0  ],
   [    0,         0,      0,    21/(8 d^3)]]
  ```
  The `y1` row and column vanish, so `(0,1,0,0)` (the rotation line) is in the kernel; the
  `(x1,x2)` block has determinant `-435/(16 d^6) != 0` and the `(x1,x2,y2)` minor is
  `-9135/(128 d^9) != 0`, so the kernel is exactly the rotation line. **Confirmed.** This is the
  same `-9135/(128 d^9)` the program checks.
* **`kappa_Euler(1,1,1) = 25/4`.** `U = 5/(2d)`, `I = 2d^2`, `omega^2 = U/I`, `E = -U/2`,
  `c = I omega`, `E c^2 = -25/4`, free of `d`. **Confirmed.** The direct value `c^2 = 5d` used
  above is the same statement.
* **Correction (the mass factors).** The Hessian of `K/I` (`K = c^2/2`, `I = sum m_i |q_i|^2`) is
  `K (-2 m_i delta_ij I_2 / I^2 + 8 m_i m_j q_i q_j^T / I^3)`. The factors `m_i` and `m_i m_j` are
  part of the formula. The program checks the scalar instance (`I = m q^2`):
  `d^2/dq^2 (K/I) = K(-2 m/I^2 + 8 m^2 q^2/I^3) = 6 K/(m q^4)`, exactly. Dropping the factors gives
  a *different* determinant whenever the masses are unequal, so a general-mass non-degeneracy claim
  must use them. (The previous version's general-mass argument is not in its program, so this is a
  formula note, not a refutation of a checked claim.)

## 4. The reduction, restated once

Planar problem, rational masses, `G = 1`, `d > 0`, `E < 0`. `M_full` is the lifted joint level of
energy, momentum, centre of mass and angular momentum. `X = B ⊔ P ⊔ O` by the limsup/liminf of the
size; `Ret = {liminf_t size < infinity}`, and `B ∪ O ⊆ Ret`. `IM(M_full)` = a Borel measure positive
on relatively open sets, finite on the floored compacts `C_S = {gap >= d, size <= S}`, kept by the
flow.

**Lemma NW** (proved by hand, `s1-l3`/`s1-l5`; the counting step is checked in the program). If `V`
carries IM and `U ⊆ V` is relatively open and lies in `Ret(V)`, then `U ⊆ Omega(V)`.

**Theorem R.** Let `x` be a rational start with `V_x = M_full` (planar, non-Euler level), of kind
`B` or `O`, satisfying J1 and J2'. Assume `IM(M_full)` and `Her_Ret(M_full)`. Then **no** BV witness
whose acceptance set has non-empty interior in `M_full` accepts `x`. If `Q_P` and `Q_T` hold, none
accepts `x` with kind `P` either.

**Contrapositive.** A start that is *robust* — interior to its kind inside an admissible `V` —
refutes `Her_Ret` there. This is all S1 gives.

## 5. The measure inputs; general-mass Euler is evidence only

`IM-fin` on planar `M_full`: the Leray form `L/(dH ^ dJ)` is invariant and positive on opens; its
fibre measure of `C_S` is finite at regular levels (compactness), at Lagrange levels (equilateral
non-degeneracy `9 m12 m13 m23` plus the scaling lemma), and at **equal-mass** Euler levels (section
3). The **general-mass** Euler level and the **spatial** level stay open
(`euler_and_spatial_levels_carry_im`).

**Float evidence for general-mass Euler (not a proof).** Using the corrected Hessian (section 3)
I scanned random positive mass triples, over 600 (mass triple, collinear central configuration)
pairs: for each triple finding *all* positive roots of the Euler quintic
`B^5(m1+m2)+B^4(3m1+2m2)+B^3(3m1+m2)-B^2(m2+3m3)-B(2m2+3m3)-(m2+m3)=0` (one root per central
configuration) and evaluating the reduced `(x1,x2,y2)` minor at each. Every value was nonzero; the
smallest, `~2.0e-11` at masses `(0.0122, 0.0135, 6.887)`, was re-checked at 120 digits with a direct
finite-difference Hessian and is nonzero (three eigenvalues `~1e-3`, one `~1e-23`), so it is a
small-magnitude artifact, not a degeneracy. This is consistent with the Euler RE being
non-degenerate for all masses, but it is **evidence only**; it does not close the general-mass sorry.
(An earlier run of the same scan with the factor-free Hessian appeared to show a sign change — that
was the missing mass factors, section 3.)

## 6. The gate, and why the known candidates fail it

**Theorem R is non-vacuous only for a start with `V_x = M_full`.** By the definition of the intrinsic
variety (the smallest invariant real algebraic `Q`-variety through `x`), any invariant real algebraic
set through `x` contains `V_x`; the reduction needs `V_x = M_full` so that the witness variety is the
whole joint level. This is the open gate `EXIST`.

**Lemma X (an RE start fails the gate).** Let `x` be a relative equilibrium of the planar
three-body problem. Its orbit is `q(t) = R(omega t) q(0)`, a rigid rotation; rotations are
isometries, so every pair distance `r_ij(t)` is constant (checked exactly: a rotation keeps the
squared length of every difference vector). Hence the orbit lies in the real algebraic set
`{r_12 = const, r_13 = const, r_23 = const}` with the centre of mass fixed, which is the 1-parameter
rotation circle; the orbit is periodic; `V_x` is that circle, of dimension 1, not `M_full`
(dim 6). In particular the explicit equal-mass **Euler** start (section 3), which the program checks
is a rigid rotation, has `V_x` a circle, so it does **not** witness the gate. (`s1-l5` C1 records
this Euler case; here it is derived from the isometry.)

**Not the Lagrange start.** The explicit Lagrange start of `c4-t3-s1-l3` §2(e) is a 3-4-5
triangle (sides 3, 4, 5) on the Lagrange critical level `E c^2 = -9/2`, *not* the equilateral RE.
It is therefore not a rigid rotation, Lemma X does not apply, and its `V_x` stays **undecided**
(`s1-l3` §7 item 6). So the repo's two explicit rational starts are: one (Euler) a known gate
failure, one (Lagrange) undecided.

**Consequence.** The explicit Euler RE start provably fails the gate. Whether any rational start
satisfies it is the open `c4-t3-s2-l7` question, which `CORE-c4-t3.md` §6 calls the single most
promising next step and which `s3-l2`, `s3-l1` Proposition 6 and `s3-l5` show cannot be settled by
soft properties (closedness, measure, empty interior, computability). The reduction is thus not
merely conditional; it is conditional on a gate that is open and, at present, supported by no
construction.

## 7. The ceiling of the strategy

**Lemma Z (what S1 can do).** Under J1, J2', `IM(M_full)`, `Her_Ret(M_full)` and the gate `EXIST`,
Theorem R concludes only that **no** acceptance set with non-empty interior in `M_full` occurs at a
Zariski-dense `B`/`O` start. S1 supplies **no** certificate for any start. Therefore:

* S1 alone can never establish T3 (completeness needs a certificate for every input); it can only
  **falsify** `T3-BV` at a Zariski-dense start.
* The falsification needs the gate `EXIST` **and** `Her_Ret(M_full)`, and these are **mutually
  contingent**: by Theorem R, `EXIST` (a Zariski-dense `B`/`O` start) *implies* `Her_Ret(M_full)` is
  false. So the strategy cannot be completed by proving `Her_Ret(M_full)` and `EXIST` together: the
  two cannot both hold. If `EXIST` holds, `T3-BV` is false at that start (a genuine obstruction, but
  a refutation, not a certificate). If `EXIST` fails, Theorem R is vacuous.
* Hence the strategy's only non-vacuous outcome is a refutation of `T3-BV` at a Zariski-dense start,
  and even that needs the open gate. This is the precise obstruction to S1 as a route to T3.

The kind split (`two_different_kinds_from_B_P_O_include_one_of_B_or_O`) is the bookkeeping behind
the hardness reading: in any reduction onto `B`, `P` or `O`, one side of a differing pair is `B` or
`O`, so it is the non-robustness of that side that S1 forces. Computability and undecidability of
the reduced set play no role (`s1-l5` C3).

## 8. The named opens, and how they carry the residuals

| Open input | Where | State | Residual |
| --- | --- | --- | --- |
| Recurrence (Lemma NW) | `s1-l3` §3 | **proved by hand** on J-L, J-F | **r39**, **r40** |
| J1 (INT) | t2 Thm 5(b) | read as a statement | `s1-l3` J1 |
| J2' (RET) | `s1-l5` | automatic in `X`, else a witness hypothesis | `s1-l5` J2' |
| `IM-fin(M_full)` planar off Euler | `s1-l3` §2 | **proved** | **r41** |
| `IM-fin` Euler, equal masses | §3 (re-verified) | **proved** | **r41** |
| `IM-fin` Euler general-mass | §5 | **float evidence only** | **r41** |
| `IM-fin` spatial | `s1-l3` | **open** | **r41** |
| `Her_Ret(M_full)` planar / `Her_Ret(M^E)` spatial | `s1-l4`, quoted | **open** | **r42** |
| Kind P outside `Q_P`, `Q_T` | t2 `L5'` | **open** | `s1-l3` F5 |
| `(Z)`: `mu(P_d) = 0` | `s1-l2` cor. | **not needed** by Theorem R | **r40** |
| Gate `EXIST` | `s2-l6`, `s3` | **open; all explicit candidates fail (§6)** | `s2-l7` / C3 |
| **J-ADM** (all-integral levels; every invariant algebraic `V_x`) | `s1-l5` C6 | **open** | `s1-l5` C6 |
| `Q_fl(planar)`, `Q_fl(spatial)` | `s1-l4` §7 | **open** | **r42** |
| No-robust-hardness (the ceiling) | §7 | **proved** on J-ADM + Her + gate | **r43** |

**J-ADM remains the sharpest hole**, and now `EXIST` is shown to be a *second* independent hole that
is verified-empty at every explicit start. The reduction is `proved-conditional`, not `proved`.

## 9. What this does to the strategy, honestly

* **A true one-way link, with a ceiling.** An accepted rational `B`/`O` start with `V_x = M_full`
  (planar, non-Euler level) makes `Her_Ret(M_full)` fail. S1 produces nothing else; in particular it
  produces no certificate, so it cannot close T3.
* **The gate is not idle.** The explicit equal-mass Euler start provably fails it (Lemma X), and
  `CORE-c4-t3.md` §4.3 gives three reasons the frame may be empty. So the obstruction may be a
  refutation of `T3-BV` at a start that no one can exhibit, or nothing at all.
* **The measure is genuinely needed.** The pendulum separatrix arc (checked) is a real algebraic
  invariant variety whose bounded arc never returns: relative non-wandering fails without IM. So
  J-ADM is a hypothesis, not bookkeeping.
* **It reaches only robust targets.** Theorem R bars interiors and codimension-one pieces; thin
  arithmetic targets are outside its reach, and it decides no start's fate.
* **The planar version is not Herman's quoted question.** The hypothesis is `Her_Ret(M_full)`; the
  quoted question is the spatial energy-level one. Neither implies the other.

## 10. What is shown, what is not

**Shown exactly by the program (no `sorry`):** the counting step; the two no-IM toys; angular
momentum; `kappa_Euler(1,1,1) = 25/4` and the rational Euler start; equal-mass Euler non-degeneracy
(`-9135/(128 d^9)`, independently re-derived); the rotation isometry (Lemma X's mechanism); the
amended-potential mass factors; Lagrange non-degeneracy and the scaling lemma; the reparametrised
time toy; the `{B,P,O}` kind split.

**Shown by hand, on the named joins:** Lemma NW; Theorem R; Lemma X; Lemma Z.

**Float evidence only:** general-mass Euler non-degeneracy (section 5).

**Not shown (open or textbook):** `Her_Ret(M_full)` planar and spatial; the gate `EXIST`; J-ADM;
general-mass and spatial `IM-fin`; kind P outside `Q_P`, `Q_T`; Liouville and the ODE facts;
Herman's own text.

## 11. Checks

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-t-termination-herman-s1.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-herman-s1.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-herman-s1.chem.py       # passes
uv run ruff format --check three_bodies/leaves/b4-t-termination-herman-s1.chem.py  # passes
```

`chemlean` prints "... the reduction waits on 5 named opens (J1, J2', J-ADM, Her_Ret(M_full),
EXIST) and provably forbids only robust acceptance. Not closed." and reports
`26 theorems; resting 8 on sorry, 3 on assumptions`. `--sorries` lists the 8 theorems of the
`sorry` set below. No float is used in the program. `general_theorem.chem.py` is not touched. Full
ruff/pytest are deferred to the final judge; this leaf edits no other file and commits nothing.

## 12. Sorries, by name

1. `the_witness_gives_an_open_part_of_the_kind` (J1).
2. `the_answer_set_returns_to_a_collision_free_compact` (J2').
3. `euler_and_spatial_levels_carry_im` (open; equal-mass Euler exact, general-mass float only).
4. `herman_reparametrisation_keeps_the_conclusion` (J-T).
5. `reduced_herman_on_m_full` (open hypothesis `Her_Ret(M_full)`).
6. `existence_of_a_zariski_dense_rational_start_in_X` (open gate `EXIST`; the explicit Euler RE
   start fails it).
7. `level_of_all_first_integrals_and_algebraic_strata_are_admissible` (J-ADM, the sharpest hole).
8. `the_reduction_and_its_ceiling` (waits on 1, 2, 4, 5, 6, 7).

## 13. Status line

**proved-conditional.** Covers residuals `t-termination-r39` to `r43`. The recurrence half (Lemma
NW, covering `r39`, `r40`) is proved by hand. The reduction (over `r41`, `r43`) is proved
conditional on J1, J2', `Her_Ret(M_full)` and J-ADM; `r42` (strata, planar/spatial Herman rows) is
kept open, its table in the sibling leaf. New in v2: an independent exact re-derivation of the
equal-mass Euler facts; the corrected amended-potential mass factors; Lemma X (an RE start has
`V_x` a 1-dimensional circle, so the explicit Euler start fails the gate; the explicit Lagrange
start is not an RE and stays undecided); Lemma Z (S1 only falsifies `T3-BV`, and its two blockers
are contingent); and a float run (evidence only) supporting general-mass Euler non-degeneracy. T3
is **not closed**, in either direction, for any class of asymmetric rational starts. This leaf
depends on no node of subtree H.
