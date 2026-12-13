# b4-x-integration-return-tail-sources: the note-179 source gap and the Fejoz/Zhao quantifier

Group x-integration. Serves residual IDs **x-integration-r43** (transfer of the first-leg
hypotheses to every later crossing with constants that do not drift in the radius) and
**x-integration-r90** (the note-179 source gap and the Fejoz 2002 / Zhao quantifier on S2's
proof path). Program:
[b4-x-integration-return-tail-sources.chem.py](b4-x-integration-return-tail-sources.chem.py)
(`uv run chemlean`: 22 theorems, resting 11 on `sorry`, 4 on `assumptions`, no error;
`--sorries` lists the eleven named gaps in section 8).

**Status: proved-conditional / reduced.** This is a source and assembly lemma. I reduce the
note-179 gap (node R, M0) to five section-3-4 inputs and three section-5 hypotheses, check the
arithmetic it rests on, state the later-crossing transfer with non-drifting constants, and settle
the Fejoz/Zhao quantifier question: Fejoz Theorem 3.3's measure is stated in `P x M`, so reading
its statement alone gives a positive-measure set of **masses** that may miss every rational mass,
while Zhao Theorem 1.1 is already at fixed (arbitrary) masses on each negative energy surface. The
fixed-mass reading of Fejoz needs Theorem 3.2's uniformity in `h`, which Fejoz supplies. So the
Fejoz/Zhao citations are valid on S2's proof path, but only through that fixed-mass reading (Fejoz)
or directly (Zhao). No analytic step (J1, J2, J3, J5, FL-eq, SP, G131) is closed here and no node
closes.

## 1. What is being attacked

Note 179 (`../notes/179-b-axis-trace.md`) extends note 177 to **equal** inner masses: for each
fixed triple of positive rational masses, eccentric launches in the velocity box with spin slack
and polynomial input height "admit the first-leg test in the plane and in space, with no restriction
on direction", so "the arithmetic obstruction on later crossings in note 178 applies to every choice
of pair". The task asks to (i) prove note 179's five section 3-4 inputs and three section 5
hypotheses; (ii) transfer them to every later crossing with non-drifting constants; (iii) settle the
spatial equal-mass case; (iv) state Fejoz 2002 and Zhao at fixed masses versus in mass-times-phase
space, planar versus spatial, and give the fixed-rational-mass / positive-measure consequence only
if the actual theorems imply it, otherwise the exact missing strengthening.

Sister leaves already exist and I read them: `r2-g6-r-note179-sec1-2-two-residues` (sections 1-2),
`r2-g6-r-note179-sec3-4-constant-point-powers` (sections 3-4),
`r2-g6-r-note179-sec5-descent-and-transfer-to-178` (section 5 and the transfer),
`r2-hypotheses-at-later-crossings`, `b4-r-return-later-crossing-joins`, and
`b4-s2-tail-b4-algebraic-fejoz-zhao-meyer`. This lemma does not overwrite them; it is the
integration layer that turns them into one statement of the two residuals and does the source
verification the task asks for.

## 2. Sources, and what was read

"Read" = read this session from the fetched text, in this worktree.

| Source | Status |
| --- | --- |
| `notes/179-b-axis-trace.md` | **read in full** |
| `notes/132-b-integer-crossings.md` | **read in full** |
| `notes/178-b-space-record.md` | **read in full** |
| `notes/182-b-small-spin-transition.md` | **read in full** |
| Fejoz, *Quasiperiodic motions in the planar three-body problem*, JDE 183 (2002) | **read**: Definition 2.1 (perturbing region, planetary/lunar sub-regions), Theorem 3.2 (statement), Theorem 3.3 and its proof paragraph, Theorems 3.4, 3.5, from the fetched full text (ceremade PDF). Proofs **not rechecked** line by line. |
| Zhao, *Quasi-periodic almost-collision orbits in the spatial three-body problem*, CPAM 68 (2015) / arXiv:1308.2484 | **read**: abstract, Theorem 1.1, section 1.2 outline, section 2.2 Hamiltonian, section 4.2 mass hypothesis, section 7 conclusion, from the fetched arXiv HTML. Proof **not rechecked**. |
| `r2-g6-r-note179-sec1-2-two-residues`, `-sec3-4-constant-point-powers`, `-sec5-descent-and-transfer-to-178`, `r2-hypotheses-at-later-crossings`, `b4-r-return-later-crossing-joins`, `b4-s2-tail-b4-algebraic-fejoz-zhao-meyer`, `B-NONH-AUDIT.md`, `CORE-c5-s2tail.md` | **read** |
| notes 125, 126, 127, 128, 131, 177, 41, 122, 123 | **not read here.** Used only as quoted inside 132/178/179/182 and the sister leaves. Nothing below rests on their content beyond what those say. |
| Sutherland 18.783/18.786/18.785 (Hasse, torsion, Chebotarev) | **quoted** through note 179 / sister leaves; proofs unread. |
| Serre, *A Course in Arithmetic*; Lam, *Introduction to Quadratic Forms* (Hasse-Minkowski, `u(Q_p)=4`) | **quoted** (only used by the Meyer part of `b4-s2-tail-...`, not by this lemma). |

No float run is used as proof.

## 3. The five section 3-4 inputs (J1-J5)

Note 179 sections 3 and 4 are exactly correct for equal masses, in the plane and in space, for any
direction, **if** these five inputs hold (the sister leaf `-sec3-4-` proves every coefficient and
shows no term divides by `m1 - m2`; I re-check the arithmetic of the substrate and the germ
separation in the program, Part A):

| ID | The input | Where it comes from | Status | Exact blocking step |
| --- | --- | --- | --- | --- |
| J1 | Formula (1) of note 179 is the exact residue at order `N = 2p+2+3j` at an arbitrary point `(Y,V)` | note 127 sections 1-5 | read, not re-derived | re-derive note 127 (1) at `xi != 0` (its own appendix only checks the radial pole) |
| J2 | At order `N+1` at the radial constant point only the log term (2) survives | note 177 sections 2-3 | parity half checked; excess-one half read | prove the excess-one terms (one shifted tide `l = p-1`, one outer bracket of two static tides, and `Z_2` with a tide) vanish without the pole reflection |
| J3 | The constant point is radial, `d0 = 0` | note 128 sections 1-5 (rho != 0) and note 179 section 2 (isotropic `d0 != 0`, `d0^2 = 0`) | proved in `r2-g6-r-note179-sec1-2-two-residues` (modulo J4-type analytic steps and 128 sections 4-5 read) | the hypergeometric-monodromy argument of note 128 sections 4-5; machine-check it |
| J4 | The first-order part in `(B,rho)` of the exact central motion solves the truncated linear ODE | standard analysis | standard; truncated ODE checked in `-sec3-4-` | none mathematical; make the analytic-dependence statement explicit |
| J5 | `S(xi), S'(xi)` cannot both be fixed at all large degree-one primes, and the reduction holds at every degree-one prime | note 179 section 1 (Hasse, Frobenius on torsion, Chebotarev) + note 124 | the trace identity and the arithmetic count are shown in `r2-g6-r-note179-sec1-2-`/program; three quoted theorems unread | read Hasse, cor 22.2, thm 28.9; write the "every degree-one prime" join into note 124 |

The program Part A independently re-checks the object all of this rests on: (a) the odd inner
moments vanish and carry the factor `m1 - m2`, so nothing in note 179 sections 3-4 divides by it;
(b) the trace identity `a = F(lambda) mod p` for `v^2 = u(u-1)(u-lambda)` by **direct projective
point count** over `F_p` (all `lambda`, twelve primes `= 1 mod 4`); (c) the six germs `X(+-T)^k`,
`k = 2,3,4`, are independent for the rows used, with determinant `276406566912000 = 2^18 3^7 5^3 7 19 29`
(nonzero for every `p > 29`) and the two-sign separation `-40` (nonzero for `p != 5`). These are the
only arithmetic facts note 179 sections 3-4 add to the quoted theorems.

## 4. The three section 5 hypotheses (FL-eq, SP, G131)

Note 179 section 5 ("the descent") is a five-sentence sketch. Its conclusion is the first-leg
interface `FL-eq`, and the transfer to later crossings uses two further hand joins:

* **FL-eq (first-leg interface).** Fix equal inner masses, a comparison floor, spin slack, `eta > 0`,
  `B > 0`, a degree bound `D'`. There are `p` and `R0` such that every admissible state at radius
  `R >= R0` has `|F_<(p+1)| > 2 error_p`, the clock inequality of note 125 section 1, with `error_p`
  the bound (4) of note 122. This is what replaces note 177's `|m1 - m2| >= R^{-alpha}`. Status:
  **cited** (note 125 section 1); the descent of notes 125/126/177/179 is its proof. The three
  repairs to note 179 section 5 (`4K - m` is a fixed positive rational, nothing to adjoin; `3K - w^2 >= K/2`
  by Cauchy-Schwarz on the failure sequence; the list of nonvanishing quantities is written out) are
  all elementary and are in `r2-g6-r-note179-sec5-...`.
* **SP.** Note 132 section 1: on a one-sided infinite leg, the floor `d`, the bounded outer angular
  momentum, the inner spin slack and `A -> m` hold. Status: **hand join**; closed in
  `r2-g6-r-spin-slack-one-sided-leg`.
* **G131.** Note 131 section 1: a positive clock gap gives a permanent fast escape or a turn at
  normalized radius `O(R^((p-2)/2))`. Status: **hand join** on note 122's safety result.

So note 179 is **proved-conditional** on J1-J5 and FL-eq, SP, G131, not proved here. Program Part B:
the two algebraic steps of the fixed-mass reading of Fejoz (section 6) are checked.

## 5. Transfer to every later crossing, with non-drifting constants (r43)

Statement (Theorem T of `r2-g6-r-note179-sec5-...`, restated). Let the start be exact, `E < 0`
algebraic (a multiquadratic field of degree `<= 8`), `L` algebraic, `NOHIT`, a zero-speed departure
(`R -> infinity`, `R' -> 0`) with `e_inf > 0`, and a fixed limiting pair of **equal** mass. Then for
all `H > 0` and `D >= 1` there are `C > 1` and `R0` such that at every integer `R >= R0` the
six-component record `X(R)` of note 178 is at distance `> R^{-C}` from every real algebraic tuple of
entry degrees `<= D` and heights `<= R^H`, with

    C = C(e_inf, H, D, masses, E, L, d)   independent of R.

Why the transfer is free (the four relabelling facts): each crossing at time `t_R` is regarded as
a new first leg. **(Rel1)** `R' > 0` on `[t_R, infinity)` (the tail is one strictly increasing
visit), so both first-leg alternatives (turn, positive-speed escape) are contradicted by the true
future. **(Rel2)** it lies in the admissible family by SP and `e_inf > 0`. **(Rel3)** `E` and `L`
are conserved, so note 178's reconstruction uses the same integrals at every crossing. **(Rel4)**
the flow is autonomous, so the first-leg test concerns only the forward orbit; no hypothesis on the
past, no inner phase, and no closeness to a previous return is used.

**Non-drifting constants.** `C` enters the comparison through the clock order `p` only: the true
gap exceeds half `c0 R^{-(p-2)/2}` with `c0` independent of `R`, while the algebraic approximant
perturbs the clock by `O_p(R^{1-C})`; the gap closes iff `1 - C < -(p-2)/2`. Program Part D checks
this for every `p = 2..199` and `C = p+3..p+60` (plane) and `C = p+4..p+60` (space): `C > p+4` works,
and one `C >= p+4` serves both. By r4 Theorem B (`p >= 2H + 2`), `C > p + 3 >= 2H + 5` in the plane
and `C >= p + 4 >= 2H + 6` in space. So `C` is a fixed number for the orbit, grows at most linearly
in `H`, and no term drifts as `R -> infinity`. `p` is ineffective (note 125 section 1: no effective
`p` or `R0`; note 131 section 2: any order above the first works).

The one thing **not** available is the exclusion **conclusion** itself: it needs a source of
approximate low-height records at some integer `R`, and the notes give none (`b4-r-return-later-crossing-joins`
section 4, `(AP)`). The notes only exclude exact algebraic records (`distance 0 <= R^{-C}`); a
rational start alone gives no such record. This is the honest residue of r43.

## 6. Fejoz 2002 and Zhao: fixed masses versus mass-times-phase space, planar versus spatial (r90)

The task calls the Fejoz/Zhao issue a quantifier error. Stated exactly:

**Zhao (spatial).** Theorem 1.1: "In the spatial three-body problem, there exists a set of positive
measure of quasi-periodic almost-collision orbits **on each negative energy surface**. It follows
that the set ... has positive measure in the phase space." Section 4.2: "the masses `m_0, m_1, m_2`
are (arbitrarily) fixed." So Zhao is **already at fixed masses** (any positive masses, hence any
rational triple), states positive (surface) measure on **each** negative energy surface, and gets
positive measure in phase space by varying the energy and applying Fubini. **The mass-times-phase
quantifier issue does not arise for Zhao.** Zhao is spatial only (Remark 7.1: the orbits are "almost
coplanar"; the result does not give planar orbits).

**Fejoz (planar).** The measure in Theorem 3.3 is stated "inside the perturbing region
`Pi^{k+n(tau+4)}_eps`", and `Pi^k_eps` is an open subset of `P x M`, `P` the restricted planar phase
space and `M ≃ R^3` the mass space (Definition 2.1). Read as stated, the theorem gives positive
measure in `P x M`, and Fubini over the mass parameter gives only a positive-measure set of **masses**,
which can miss every rational mass vector. **This is the quantifier error.** It is repaired by the
engine of the theorem, **Theorem 3.2**, which is **uniform in the parameter `h`**: it assumes "the
frequency map `h -> (alpha_0(h), beta_0(h))` is a local diffeomorphism such that for every `eps > 0`
and `h in B^t_eps` its image contains a `t`-ball of radius `Cst eps`", and concludes that **whenever**
`(alpha_1(h), beta_1(h))` is Diophantine the Hamiltonian has an invariant torus. In the proof of
Theorem 3.3 the parameter is `h = (a_1, a_2, c)` (the two semi-major axes and the angular momentum),
and Fejoz writes: "it is easy to check that, except for a set of parameters of finite measure, the
frequency map is a local diffeomorphism when the frequency vector ... is seen ... as a function of
the semi major axes `a_j` and of the angular momentum `c`. **Rather than adjusting the semi major
axes, it would be possible to adjust the masses of the bodies.**"

So Fejoz offers **both** readings: fix the masses and vary `h = (a_1, a_2, c)`, or fix `h` and vary
the masses. The fixed-mass reading is the one the S2 proof path needs, and it is available because
the frequency map is a local diffeomorphism in `(a_1, a_2, c)` **at fixed masses** (the masses
`M_1, M_2` are fixed constants in `nu_j = sqrt(M_j)/a_j^{3/2}`). Program Part B checks the two
algebraic steps: the lunar condition `(mu_1 + m_2) M_2 a_1 < eps M_1^2 a_2` is satisfiable at any
fixed masses by a small axis ratio (so the mass fibre is nonempty at every mass vector), and the
frequency-map Jacobian on the two axes has determinant `9 a_1^2 a_2^2/(M_1 M_2) > 0`, nonzero for
every fixed mass vector and every `a_1, a_2 > 0`.

**The exact missing strengthening.** If one insists on reading Theorem 3.3's **statement** alone
(not its proof), the fixed-mass consequence requires the extra hypothesis:

> (*S-fixed*) At each fixed mass `m`, the parameters `h = (a_1, a_2, c)` in the perturbing region
> whose frequency is Diophantine form a positive-measure set, and the union of the corresponding
> invariant tori has positive measure in `P|_m`, the planar phase space at mass `m`.

Theorem 3.2 (uniformity in `h`) supplies exactly (*S-fixed*). One caveat in the fetched text: Fejoz
writes "except for a set of parameters of finite measure" for the local-diffeomorphism property; on a
bounded ball a set of finite measure need not be small, so the rigorous reading needs the diffeo on
the specific open set where the tori live (Theorem 3.2's hypothesis assumes it outright). This is the
one wording gap; it does not change the conclusion.

**Program Part C, the quantifier fact, as exact finite counting.** On a finite `X x Y`
(`X` = phase, `Y` = mass), for any surviving set `E`:
* `sum_y |E_y| = |E|`, so `|E| > 0` forces **some** fibre nonempty and some fibre `>= |E|/|Y|`
  (checked exhaustively, `|X|,|Y| <= 4`);
* but `|E|/(|X||Y|) > 0` does **not** give a nonempty fibre: `E = {(0,0)}` in `2 x 2` has product
  measure `1/4 > 0` and an empty fibre at `y = 1` (the error);
* **uniformity in the parameter** does: if `E = X x Z` with `Z ⊆ Y`, then `|E_y| = |X|` for
  `y in Z` and `0` otherwise (Theorem 3.2's form);
* Zhao's slicing is the valid direction: positive surface measure on a positive-measure set of energy
  levels forces positive total measure (checked exhaustively).

**Consequence for S2's proof path.** The citations are **valid**, but not in the naive form:
* **Fejoz (planar):** cite Theorem 3.3 **through Theorem 3.2's uniformity in `h`**, i.e. via
  (*S-fixed*). The bare statement "positive measure in `P x M`" is **not** enough and must not be
  cited as if it were fixed-mass.
* **Zhao (spatial):** cite Theorem 1.1 directly at fixed (arbitrary, hence rational) masses on each
  negative energy surface.
* **Planar vs spatial:** the planar almost-collision object is Fejoz Theorem 3.5 (a positive-measure
  Cantor set of Diophantine punctured tori in the extended asynchronous region); the spatial one is
  Zhao Theorem 1.1. Neither reaches a rational start: a rational point on a KAM torus is statement R
  (`b4-s2-tail-...` section 5), open.

The claimed positive-measure consequence "`F_d(S1)` has positive measure for some rational masses"
(`CORE-c5-s2tail` A4) **does** follow, at fixed rational masses, from Zhao (spatial) directly and
from Fejoz Theorem 3.2 (planar) via (*S-fixed*). The consequence "the universal spin floor / `Q_II`
is false for rational starts" does **not** follow from either theorem: both give real-start existence
only. That still needs statement R (`r2-g6-r-note179-sec1-2-` and `b4-s2-tail-...` section 5).

## 7. The spatial equal-mass case

Note 132 and note 178 as written need an **unequal** inner pair. Three cases of the equal-mass tail:

* **Planar.** r2 section 6 shows the note-182 route covers it: note 182 needs only
  eccentricity `>= R^{-1/2-delta}`, and `e_inf/2` (a constant) is larger for large `R`.
* **Spatial, via note 182.** Note 182 (space) needs the extra input `|Proj e| >= eta` (`Proj` the
  projection onto the instantaneous binary plane). `b4-r-return-later-crossing-joins` **refutes**
  `|Proj e_inf| > 0` in general by the axial configuration: equal inner masses symmetric about the
  `z`-axis with the third body on the `z`-axis is an invariant manifold on which `e` is parallel to
  the binary spin `s` for all time, so `|Proj e| = 0`. So note 182's spatial route has a genuine
  missing input.
* **Spatial, via note 179 (the proved route).** Note 179 states its first-leg result for equal masses
  in the plane **and in space, with no restriction on direction**, and the three sister-leaves find no
  direction condition and no use of `|Proj e|`. The axial/radial corner is exactly note 179 section 2's
  `rho = 0` case (isotropic `d0 != 0, d0^2 = 0`), which exists **only in space** and which note 128
  does not reach. So the spatial equal-mass case is **settled by the note-179 route**, conditional on
  J1-J5 and FL-eq/SP/G131, and the note-182 citation must be **dropped** from S2's spatial equal-mass
  path (it is not needed and its extra input is false in general).

What is **not** settled: that a zero-speed parabolic departure (`R -> infinity`, `R' -> 0`, `E < 0`,
`NOHIT`) actually occurs on the axial configuration. Its existence is Chazy's class (r1 section 7,
not proved). The point for node R is only that the hypothesis `|Proj e_inf| > 0` cannot be assumed.

## 8. Verdict, joins, and what remains

**Status: proved-conditional / reduced.** `status=proved` and `strict_closed=true` would need every
step shown with no `sorry`, no read-only join and no open reduction; that is false here.

Joins made only by reading (named `sorry` in the program): **J1** (note 127 (1)); **J2** (note 177
sections 2-3, excess-one terms); **J3** (note 128 / note 179 section 2, radial constant point);
**J4** (analytic dependence of a linear ODE on a parameter); **J5** (note 179 section 1, Hasse /
torsion / Chebotarev, and the reduction at every degree-one prime); **FL-eq**; **SP**; **G131**;
**Fejoz/Zhao** (the theorem statements, proofs unread); plus the measure-theory joins **FD**
(Diophantine full measure) and **Fub** (Fubini/coarea) carried by the sister leaves.

Proved by the program (exact): the moment parity; the trace identity by direct projective point
count; the six-germ determinant `276406566912000` and the two-sign determinant `-40`; the lunar
inequality satisfiable at fixed masses; the frequency-map Jacobian `9 a_1^2 a_2^2/(M_1 M_2) != 0`;
the finite quantifier models; the transfer exponent chain `C > p+4 => 1 - C < -(p-2)/2`, and
`p >= 2H+2 => C > 2H+5` (plane) / `>= 2H+6` (space).

Not shown, and not claimed: that note 179 sections 1-4 are true (they are a hand proof); that Fejoz
Theorems 3.2/3.3/3.5 or Zhao Theorem 1.1 are true (statements read, proofs not rechecked); an
effective `C` or `p`; statement R; the exclusion conclusion `(AP)` (a source of low-height records).

What closed: nothing under the strict rule. What moved: the note-179 gap is one statement with a
named 8-item debt; the later-crossing transfer is a relabelling with **non-drifting** constants
(r43); the Fejoz/Zhao quantifier is repaired — fixed-mass reading via Fejoz Theorem 3.2 (planar),
direct (Zhao, spatial), with the bare `P x M` statement flagged as insufficient; and the spatial
equal-mass case is routed through note 179, not note 182 (r90).

## 9. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-x-integration-return-tail-sources.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-return-tail-sources.chem.py
```

Recorded exactly: the program runs with no error (22 theorems; resting 11 on `sorry`, 4 on
`assumptions`); `--sorries` lists eleven named gaps (J1, J2, J3, J4, J5, FL-eq, SP, G131, the
Fejoz/Zhao statements). No file in `general_theorem.chem.py` was changed; the general-theorem
`--sorries` check is not run here (nothing outside this leaf changed). No node closes.
