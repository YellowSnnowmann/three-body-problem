# r2-g8-o-transversality-m3pos: transversality of the parabolic manifolds, all masses positive

Serves g8-o (H3 of Sitnikov in the full problem). Kind: new math. Status: **reduced**.
The statement as posed is ill-posed in two places (section 1). A corrected form is split into a
proved transversality test (Theorem A, linear algebra, shown) and one open existence statement
(E-sym, not shown, not known to be true for every choice of masses). Nothing is proved about the real flow
beyond Theorem A, which is conditional on four hand joins.

## Joins made by reading, and sources

Read by me, as text:

| Source | Status |
|---|---|
| `leaves/o3-sitnikov-prototype-model.md` (all) | read |
| `leaves/r2-g8-o-sitnikov-statement.md` (all) | read. Secondary texts on Moser, quoted there, not read here. |
| `notes/143-b-infinite-matches.md` (all) | read, hand proofs not rechecked |
| `notes/41-b-matched-limits.md` (all) | read, hand proofs not rechecked |
| `notes/39-b-reentry.md` lines 1 to 110 (sections 1, 2 start) | read |
| `leaves/r2-g8-o-lam-boxes.md` lines 1 to 110, `r2-g8-o-validated-flow.md` lines 1 to 90 | read |
| `LEAF_B.md`, `leaves/README.md`, chemlean `docs/specs/language.md`, `sorry.md` | read |

NOT read, quoted from the leaves above, nothing rests on them: Llibre-Simo (1980), Moser (1973),
McGehee (1973), Alekseev (1968-69), Sitnikov (1960). Notes 38, 92, 142 were only cited by others.

**The leaf `r2-g8-o-parabolic-manifolds-3body` named in the task is not in this tree.** I could not read it.
I define the objects myself (section 2) from notes 39, 41, 143. If that leaf defines them differently, only
section 2 changes.

Hand joins that no program checks (each is a named `sorry` in the `.chem.py`):

- **J-rev.** The reversing symmetry `R = (q,p) -> (Sq,-Sp)`, `S` a reflection, keeps E and L, and
  `R o P o R = P^-1` along a passage.
- **J-betaR.** `beta_out o R = beta_in`.
- **J-kernel.** The phase vector `a` satisfies `Omega(a, v) = c dbeta_in(v)`, `c` nonzero
  (lam-boxes Lemma 3, resting on note 143 section 2).
- **J-sect.** The reduced section has dimension 4 and `P` is symplectic on it (note 143 section 2).
- **E-sym.** Existence of a symmetric passage with gaps at least d. Open. The core.
- **N.** Nonvanishing of `Omega(a+, a-)` at a found passage. Open. A finite computation once E-sym has a witness.

A float run is not used anywhere. The program uses exact fractions on made-up 4x4 instances. It checks the
algebra of Theorem A only.

## 1. What is wrong with the statement as posed

1. **Melnikov needs a small parameter and an unperturbed homoclinic loop. With all masses positive
   and fixed there is neither.** In Sitnikov (o3, sitnikov-statement section 4) the parameter is e, and at
   e = 0 the manifolds coincide. For fixed masses `m1, m2, m3 > 0` the passage between an incoming
   parabolic leg and an outgoing one is a compact close encounter. It is not a perturbation of anything
   integrable. So "Melnikov integral of the binary perturbation along the unperturbed radial separatrix,
   with a simple zero" has no meaning at fixed positive masses. The leaf's honest Melnikov-type object is
   the function `M` of section 2, which is an exact function of the passage, not a first-order integral.
   Only in a limit (`m3 -> 0` for the restricted problem, the Llibre-Simo setting, unread) is there a
   small parameter. That is a different statement and I do not claim it.
2. **"Homoclinic point" needs the object named.** In the E,L section the two sets are not two curves of
   one planar map. They are the hypersurfaces `Z_in` and `Z_out` of section 2, joined by the finite passage
   `P`. A "homoclinic point" is a point of `Z_in` whose image lies in `Z_out`.
3. **"Binary phase in a compact range" is empty.** The binary phase is an angle, so it lives on a
   circle. The content of the clause is "all gaps at least d along the passage".
4. **Two different transversality notions are in play** and the task mixes them (section 3):
   the geometric one (the tangent hyperplanes differ), and the strong one of note 143, which is the
   Melnikov simple zero. The strong one implies the geometric one and not conversely.

## 2. The objects (my definitions, from notes 39, 41, 143)

Planar, masses positive, E < 0 and L fixed, a nearest pair fixed, S large. Remove the centre of mass,
fix E, L, the section `R = S`, and quotient the rotation. The section `Sigma` has dimension 4 (J-sect,
checked as a count: 12 - 4 = 8, minus L and rotation = 6, minus E = 5, minus the section = 4; this agrees
with o3 section 5, item 3). The form `Omega` is nondegenerate on `Sigma` and `P` preserves it (note 143
section 2, hand).

- `Sigma_in`, `Sigma_out`: the two halves (`sigma = -1, +1` in note 39).
- `beta`: the binding of note 39 section 1, extended C^1 to `beta = 0`. `Z_in = {beta_in = 0}` is the set of
  section states that came from parabolic infinity (the stable set). `Z_out = {beta_out = 0}` is the unstable
  set. Each is a hypersurface (dimension 3) if `dbeta != 0`, which note 39 estimate 2 gives.
- `a`: the phase vector, the generator of the kernel of `Omega` on `T Z_in`. A hypersurface in a
  4-dimensional symplectic space has a one-dimensional kernel, and `T Z_in = a^Omega` (note 143 section 2).
  Likewise `b` on `Z_out`.
- `P`: a finite passage from `Sigma_in` to `Sigma_out` with all gaps at least d. `D = DP`.
- **The Melnikov-type function.** `M = beta_out o P` on `Z_in`. Its zero set is the set of homoclinic
  points. Write `psi` for the phase along `a`. Then `d_psi M = dbeta_out(D a)`.
  Binding is the energy handed from binary to outer body, so `M` is, up to a positive scale, the change of the
  binary energy between the two parabolic states. It is a genuine analogue of the Melnikov function.

## 3. Theorem A (shown, conditional on J-sect, J-kernel)

Let `x in Z_in` with `P(x) in Z_out`.

**(i) Geometric transversality.** `P(Z_in)` and `Z_out` are transversal at `P(x)` iff `dM` is not zero on
`T Z_in`, iff `D a` is not parallel to `b`.

*Proof.* Two distinct hyperplanes of a 4-dimensional space span it. `D` is symplectic, so
`T P(Z_in) = D(a^Omega) = (D a)^Omega`, and `T Z_out = b^Omega`. Since `Omega` is nondegenerate, the
two hyperplanes agree iff `D a` and `b` span the same line. And `T P(Z_in) = T Z_out` iff
`dbeta_out o D` vanishes on `T Z_in`, i.e. `dM = 0` there. QED.

**(ii) The note 143 test is the simple zero.** `d_psi M = dbeta_out(D a)`. By J-kernel at the out end,
`Omega(b, v) = c' dbeta_out(v)`, so `d_psi M = Omega(b, D a)/c'`. This is the pairing of note 143 section 2.

**(iii) Strong implies geometric, not conversely.** `Omega(b, D a) != 0` implies `D a` is not parallel to
`b`. The converse fails: `D a` may lie in `b^Omega = T Z_out` and not be a multiple of `b`. Then `M` is
critical in the phase direction at a regular zero of `M`. The program has an instance
(`a_simple_zero_can_fail_while_the_crossing_is_still_transversal`).

So the note 143 hypothesis is strictly stronger than "the manifolds meet transversally". Both are
used downstream differently: 143 section 3 needs the strong one for its implicit function theorem;
143 section 7 relaxes it to a sign test.

## 4. Theorem B (shown, conditional on J-rev, J-betaR, J-kernel, J-sect): symmetric passages

Let `R = (q,p) -> (Sq, -Sp)` with `S` a reflection of the plane. `R` is anti-symplectic, keeps E and L,
swaps `Sigma_in` and `Sigma_out`, and descends to the rotation quotient. Then `R(Z_in) = Z_out` (J-betaR).
Fix(R) is the set of collinear configurations with velocities perpendicular to the line.

**(a) Zeros for free.** If `x in Z_in` and `P(x) = R x` (a symmetric passage) then `M(x) = 0`, since
`R x in Z_out`. This is the same mechanism as in Sitnikov, where the zero at phase 0 is forced by the
symmetry and only nondegeneracy needs work (sitnikov-statement section 4, H3).

**(b) The linearisation.** Put `J' = DR_{Rx}` and `K = J' D` on `T_x Sigma_in`. From `R P R = P^-1`:
`D^-1 = J' D J'`, hence `K^2 = I`. `K` is anti-symplectic (`J'` anti, `D` symplectic).

**(c) The eigenplanes are Lagrangian.** Let `E+` and `E-` be the `+1` and `-1` eigenspaces. For `v, w` in
`E+`, `Omega(v,w) = -Omega(Kv, Kw) = -Omega(v,w)`, so `Omega(v,w) = 0`. The same for `E-`. Since
`K^2 = I`, `T = E+ + E-`, so each has dimension 2: both are Lagrangian planes, and `Omega` pairs them
nondegenerately.

**(d) The test in terms of `a`.** Write `a = a+ + a-` with `a+ = (a + Ka)/2`, `a- = (a - Ka)/2`.
By J-betaR, `dbeta_out = dbeta_in o J'`, so `dM(v) = dbeta_in(K v)`. By J-kernel, `dbeta_in = Omega(a, .)/c`.
Therefore

    d_psi M = Omega(a, K a)/c = -2 Omega(a+, a-)/c.

- *Simple zero* (note 143 strong test) iff `Omega(a+, a-) != 0`.
- *Geometric transversality* iff `a` is not an eigenvector of `K`, iff `a+ != 0` and `a- != 0`.

*Proof of the second.* `K` anti-symplectic gives `K(a^Omega) = (Ka)^Omega`. So `K H = H` for
`H = T Z_in` iff `Ka` is parallel to `a`. And `dM|_H = 0` iff `K H = H` (`dM = dbeta_in o K` and
`H = ker dbeta_in`). QED. The program checks (b) to (d) and the relation of (ii) on explicit instances
(`the_two_eigenplanes_of_K_are_lagrangian_and_complementary`,
`the_derivative_in_the_phase_direction_is_minus_twice_the_form_of_the_two_parts`,
`the_143_pairing_equals_the_derivative_in_the_phase_direction`). These are checks on made-up instances,
not proofs of the identities. The proofs are the hand arguments above.

**(e) Nothing forces nondegeneracy.** The set of `a` that fail the geometric test is `E+ u E-`, a union of
two planes, so it is of codimension 2 among directions. The set that fails only the strong test
(`Omega(a+, a-) = 0`) is a codimension 1 set of directions. Symmetry gives no reason for `a` to
avoid either. So transversality at a symmetric passage is a finite computation (N), not a theorem.

## 5. Existence is the open core

**E-sym.** There is `x in Z_in` with `P(x) = R x` and all gaps at least d along the passage.

Dimension count, shown (a count, not a flow fact; program: `the_equation_count_for_one_symmetric_passage`):
the energy level has dimension 5, `Z_in` has dimension 3, `Fix(R)` in the level has dimension 2. Unknowns: a
point of `Z_in` and a flow time, 4. Equations: landing in `Fix(R)`, codimension 3. So the solutions, if any,
form a 1-parameter family, and fixing one component of the slow data `Z` leaves a 3 by 3 system. The count says
nothing about existence. Existence is a global shooting statement (an orbit from parabolic infinity that
meets a perpendicular collinear syzygy). I know of no argument for it at general positive masses.

What I looked for and did not find:

- **A sign change of `M` forced by conservation.** `M` is the binary energy change on a circle of phases
  at fixed slow data. Symplecticity of `P` gives no zero-mean constraint. For a fixed passage family `M` can
  have one sign. For example the binary could be hardened at every phase.
- **A topological linking argument.** `Z_in` is not compact (passages can collide), so a loop `P(gamma)`
  with gaps at least d need not link anything.
- **Zeros on a circle from sign change, then regular zero.** A sign change of `M(Z, .)` gives a zero in the
  phase, of odd order. It does not give a regular zero of `dM`. Take `M(Z, psi) = psi^3`: both signs,
  every zero degenerate. A regular zero needs `M` generic in the sense of Sard, with `M` of class C^3 for three
  variables, and `M` is only known C^1 near `beta = 0`. So even "sign change gives transversality" is open.
- **The restricted limit.** For `m3 -> 0` the Sitnikov-like and Llibre-Simo constructions give homoclinic
  points by perturbation (quoted, unread). That does not cover all positive masses. A continuation from small
  `m3` would need uniform control as the third mass grows, which I do not have.

## 6. Finite certificate once a witness exists (reduction, hand)

Given the three-body masses and a candidate symmetric passage, the transversality claim is checked by
the following, each a leaf that already exists:

1. A symmetric orbit: a 3 by 3 interval Newton step on (`x` in `Z_in`, time) landing in `Fix(R)`. The
   flow and its variation come from r2-g8-o-validated-flow (conditional there on five textbook joins).
2. `x in Z_in` means `beta_in(x) = 0` exactly, which is the equality of P2 and cannot be certified by
   brackets. Replace it by an intermediate value argument: certify `beta_in > 0` and `beta_in < 0` at the two
   ends of a short arc in the 1-parameter family, so a zero exists by continuity, and run the Newton step on
   the arc. The arc then contains a point of the family where `beta_in = 0`. I have not carried this out. It
   needs the (C, chart) of lam-boxes (H-C, H-chart, both open there).
3. `a` and `b` from lam-boxes (interval boxes for `a`), `D` from validated-flow, `K = J' D` with `J'` the
   explicit linear map `(dq, dp) -> (S dq, -S dp)` in Jacobi coordinates.
4. Verify `Omega(a+, a-) != 0` by interval arithmetic (strong) or `a+ != 0 and a- != 0` (geometric).

This is the route "check at one explicit passage". It is a plan, not a result. Its inputs are not complete:
H-C and H-chart are hypotheses in lam-boxes, and no passage was computed here.

## 7. Corrected statement and verdict

**Corrected statement (to use).** Fix positive masses, E < 0, L, and S large.

- (T) *Test.* At a homoclinic point `x` (`x in Z_in`, `P(x) in Z_out`, gaps at least d), `Z_in` and `Z_out` meet
  transversally iff `D a` is not parallel to `b`. The simple-zero form of note 143 is `Omega(b, D a) != 0`.
  Proved (Theorem A), conditional on J-sect and J-kernel.
- (S) *Symmetric points.* At an R-symmetric passage the test is `a+ != 0 and a- != 0`, and the simple
  zero is `Omega(a+, a-) != 0`. Proved (Theorem B), conditional on J-rev, J-betaR, J-kernel, J-sect.
- (E) *Existence.* A homoclinic point with gaps at least d exists at all, with `P(x) in Z_out`; at least
  one R-symmetric one. **Open.** Not refuted. Not known for all masses.
- (N) *Nondegeneracy at a given witness.* A finite computation, undone.

**Status: reduced.** Not proved, not refuted. The remaining pieces, as smaller precise statements:

1. **E-sym.** There is a symmetric passage `P(x) = R x` from `Z_in` with all gaps at least d.
2. **N.** At such a passage, `Omega(a+, a-) != 0` (or the weaker `a+, a- != 0`).
3. **Joins.** J-rev, J-betaR, J-kernel, J-sect, each a hand check against notes 38 and 39 (38 not read).
4. **Regularity, if a sign-change route is used.** `M` of class C^3 near `beta = 0`, or a different argument
   from a zero to a regular zero.
5. **If the restricted limit is wanted.** Read Llibre-Simo and state the `m3 -> 0` theorem exactly.

Which matters downstream: note 143 section 7 does not need the strong test, only that `g` takes positive values
arbitrarily near a zero. At a symmetric passage `g` is the same function as `M` along the phase, and
`Omega(a+, a-) != 0` gives it with a sign change. So E-sym with N is enough for H3 of the Sitnikov analogue.
Without E-sym there is no homoclinic point to test.

Tests: `uv run chemlean three_bodies/leaves/r2-g8-o-transversality-m3pos.chem.py` passes (17 theorems).
`--sorries` lists 6 named sorries: J-rev, J-betaR, J-kernel, J-sect, E-sym, N. The full test suite, ruff,
and `--sorries` on `general_theorem.chem.py` were not run.
