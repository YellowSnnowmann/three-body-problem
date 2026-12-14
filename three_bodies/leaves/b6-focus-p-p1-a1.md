# b6-focus-p-p1-a1: the P1 child. Refuted as stated, and reduced as intended

Independent attempt 1/3 on the exact child **p1 of parent P** ("Recognize final zero-speed
escape"). The child as written: *produce an outward crossing whose full past since launch is
certified and at which P2/P3 are checkable.*

**Status: refuted as stated; the corrected conditional form is reduced to three named inputs.**
`strict_closed = false`.

Program: [the checks](b6-focus-p-p1-a1.chem.py) (`uv run chemlean` prints
`ok (22 theorems; resting 16 on assumptions)`, and `--sorries` the same, **no sorry**).

What this attempt adds.

1. **A counterexample to the literal child (new).** An exact rational classical solution of the
   three-body equations, with `E = -1 < 0`, no hit at any `d < 1`, and every far-body radius
   `R_k` bounded (`R_1 = R_3 = 11/7`, `R_2 = 0`), so **no outward crossing exists at any
   `S >= 2`** and none at the effective section `S0`. The existence clause is therefore not a
   theorem about rational starts: it is the B/P decision itself, and cannot be closed inside P1.
2. **The interval layer is proved, not sketched (new).** Picard inclusion, uniqueness, the
   interval-Newton isolation test, and the Taylor-remainder/Gronwall width recursion are shown in
   full for an explicit scheme (sections 3.1 to 3.3). This replaces the gap of
   [p1-certified-prefix](p1-certified-prefix.md) 4.5 ("the width actually computed is not shown")
   by a proof for the mean-value Taylor model; the only residues are the standard real-analysis
   theorems, named.
3. **The spatial KS algebra is off the critical path (new).** Soundness is Cartesian Picard;
   completeness uses the explicit step bound `h* = (delta/32)/F`. Regularisation only enlarges the
   step. So `spatial_kustaanheimo_stiefel_identities` is not needed by the child (section 3.5).
4. **The exact residual is named.** For the corrected child the non-textbook content is exactly
   **HS** (note 15 spin loss), **HT** (note 16 section 3 transport), **HU** (note 16 section 6
   tidal window), plus **H16(f)** (uniqueness of `v*`) for P2. This agrees with the sibling
   reductions, which are cited, not repeated.

## Joins made by reading (no program checks these)

* **J1.** The rigid rotation of the counterexample is the global solution: the initial velocity is
  `omega z x x_i`, the acceleration is `-omega^2 x_i`, and uniqueness of the ODE solution (the
  data are collision-free) makes the rigid rotation the solution. The program checks the pointwise
  identities, not the symmetry/uniqueness step.
* **J2.** Scalar bounds on a state box are used one pair at a time; `|x_j - x_i|/r^3 <= 1/r^2`.
  The 18 phase variables are enclosed componentwise. By reading, as in `p1-certified-prefix`.
* **J3.** The standard analysis: Banach's fixed-point theorem, the intermediate value theorem, the
  mean value theorem, Taylor's theorem with remainder, and Gronwall's inequality. The hand proofs
  below are complete modulo these named theorems; none is a research input.
* **J4.** The sibling closures are used as read: [a4](b4-p-parabolic-a4-effective-section-constants.md)
  for r8/r9/r10, [a5](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md) for
  HE/HR/HD/SL0 and the reduction of r11 to r14 to HS/HT/HU, [a6](b4-p-parabolic-a6-section-size-lower-bound.md)
  for the polynomial `B`.
* **J5.** Notes 15 and 16 were **not read by me**. Their content enters only as HS, HT, HU and
  H16(f), quoted from the sibling leaves; those leaves say they read the notes in full.

## Sources and read status

| Source | Status |
| --- | --- |
| [b4-x-integration-p-node](b4-x-integration-p-node.md), [b4-x-integration-fix-poq-assembly](b4-x-integration-fix-poq-assembly.md), [b4-a-admission-p2-separation-certificate](b4-a-admission-p2-separation-certificate.md), [b4-a-admission-p3-limit-clearance-total](b4-a-admission-p3-limit-clearance-total.md) | **read in full** |
| [p1-certified-prefix](p1-certified-prefix.md), [p1-effective-section](p1-effective-section.md), [b4-p-parabolic-a5-section-admissibility-and-critical-shot](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md) | **read in full** |
| [b4-p-parabolic-a4-effective-section-constants](b4-p-parabolic-a4-effective-section-constants.md) | **read**: header, sections 5 to 7 |
| [b4-p-parabolic-a6-section-size-lower-bound](b4-p-parabolic-a6-section-size-lower-bound.md) | **read**: header, sections 9 and 10 |
| `chemlean/docs/specs/language.md` | **read**, sections 1 and the proof-construct table |
| notes 15, 16 (HS, HT, HU, H16(f)) | **not read**; used through the sibling leaves |
| McGehee, BFM, GMPS, Herman, Chazy, Baldoma-Fontich-Martin, Pila-Wilkie | **quoted, not read**; nothing here rests on them |

No float run is used as proof. Every number in the program is exact rational arithmetic.

## 0. The exact child, and what it quantifies over

The child has three clauses:

* **(E) existence.** There is an outward crossing of `R_k = S` at some `S >= S0`.
* **(C) certification.** The whole past `[0, t_cross]` is covered by a certified enclosure: the
  true orbit exists, every gap exceeds `d`, every crossing is listed, and the crossing state at
  `t_cross` is enclosed.
* **(K) checkability.** At that crossing, P2 (`Delta = 0`) and P3 (tail clearance) can be checked.

Read literally, (E) quantifies over every exact rational start with `E <= 0`; read in the parent,
it is conditional on the start being a zero-speed escape for `k`. The two readings differ, and the
difference is the whole point of section 1.

## 1. The literal child is false: an exact rational counterexample

Take `G = 1`, masses `(m1, m2, m3) = (1, 3/4, 1)`, positions and velocities

| body | position | velocity |
| --- | --- | --- |
| 1 | `(-1, 0, 0)` | `(0, -1, 0)` |
| 2 | `(0, 0, 0)` | `(0, 0, 0)` |
| 3 | `(1, 0, 0)` | `(0, 1, 0)` |

This is the collinear Euler relative equilibrium: body 2 sits at the centre of mass, the two equal
outer masses rotate rigidly about it with `omega = 1`. The program checks, exactly:

* the centre of mass is `0`: `(1(-1) + (3/4)0 + 1(1))/(11/4) = 0`;
* each acceleration is the centripetal one: body 1 gets `(3/4)/1^2 + 1/2^2 = 1`, body 2 gets
  `-1 + 1 = 0`, body 3 gets `-1`; with `omega = 1` this is `-omega^2 x_i`;
* energy `E = 1 - (3/4 + 1/2 + 3/4) = -1 < 0`;
* gaps `r12 = r23 = 1`, `r13 = 2`, so NOHIT holds at `d = 1/2`;
* the far-body radii `R_1 = |x_1 - cm(2,3)| = 11/7`, `R_2 = 0`, `R_3 = 11/7`, all `< 2`.

The configuration is rigid, so every `R_k` is constant for all time. Hence **there is no outward
crossing of `R_k = S` for any `S >= 2`**, and in particular none at the effective section, whose
`S0` is the maximum of the list in `p1-effective-section` section 4 and so satisfies `S0 >= 100`.
The start is a rational classical solution with `E < 0` and NOHIT; it is of class **B**
(`S = max r_ij = 2` is constant, so `limsup S < infinity`).

**Consequence.** The existence clause (E) is not a theorem that P1 can supply. It is exactly the
`B` versus `P` decision on this start (and its relatives), which the parent P does not have. On
this start P1 can certify the floor for every finite `T` with an empty crossing list, or return
`FAIL`; either way it cannot produce the crossing the child asks for. Any
statement of the child that omits "the start is of kind P for `k`" is false. This is a
counterexample, not a weakening.

## 2. The corrected child P1', and what it reduces to

**Hypotheses.** (H1) the start is a zero-speed escape for the far body `k`: `R_k(t) -> infinity`,
`R_k'(t) -> 0`, the other two stay in the compact family; (H2) the last outward crossing of
`R_k = S`, `S >= S0`, is transversal, `R_k'(t_cross) > 0`, and every periapse of every pair on
`[0, t_cross]` is transversal (`r_ij'' > 0` at `r_ij' = 0`); (H3) NOHIT at floor `d`; (H4) the
effective section `S0` is the explicit one of `p1-effective-section` (with the polynomial `B` of
a6). The inner pair is the other two bodies.

**Theorem P1'.** Under H1 to H4:

1. an outward crossing exists at a finite `t_cross` (from H1);
2. for every `epsilon > 0` the explicit Taylor-model scheme of section 3 returns `CERT` on
   `[0, t_cross]` with the crossing enclosed to width `epsilon`, and every gap `> d` on that past;
3. the crossing state is enclosed to width `epsilon`; P2 and P3 are posed on that enclosure, but
   are not decided by it (section 5).

*Proof.* (1) is H1. (2) is sections 3.1 to 3.4: on the compact `[0, t_cross]` the minimum gap
exceeds `d` (NOHIT plus continuity), so a margin `delta > 0` exists; the width recursion makes the
enclosure width tend to `0`; the margin then passes every step test; transversality (H2) passes the
interval-Newton tests for the crossing and for every periapse. (3) is (2). QED.

**Note.** H2 is not implied by H1. A periapse exactly on the section has `R_k' = 0` at the
crossing, and the interval-Newton hypothesis `g' > 0` fails there. A certified crossing by
tangency needs a separate design (a certified local minimum of `R_k` at the level `S`), not the
transversal root test. The child does not mention this, so as written it also silently assumes
transversality. This is a second precise gap, not a counterexample (no rational tangency example is
constructed here).

## 3. The validated prefix, proved for an explicit scheme

The P1 leaf's completeness paragraph says: the *true* propagation of an initial box obeys the
Gronwall bound, but "that the enclosure actually computed ... has width of this order is not
shown; it is the content of the sorry and is a gap". We close that gap for one explicit scheme.

**The scheme.** On a step `[t_n, t_n + h_n]`, the state box is `X_n`, with centre `c_n` and width
`w_n`. Let `phi_h` be the flow of `x' = f(x)`. Enclose

    X_{n+1} = E_n + M_n (X_n - c_n),
    E_n ⊇ phi_{h_n}(c_n)  (order-p Taylor expansion with a rigorous remainder),
    M_n ⊇ { D phi_{h_n}(xi) : xi in B_n }  (interval enclosure of the variational flow).

This is the mean-value form of the Taylor-model step; `B_n` is the step box. Then `X_{n+1}`
contains the exact image `phi_{h_n}(X_n)`.

### 3.1 Picard inclusion and uniqueness

Let `B` be a closed ball of radius `rho` about `c`, and suppose `f` is continuous on `B`,
`|f| <= F` there, and Lipschitz with constant `L`. The start box has radius `eps` about `c`, so
`|x(0) - c| <= eps`.

* **Inclusion.** The Picard operator `T(u)(t) = x(0) + int_0^t f(u(s)) ds` sends every continuous
  `u : [0,h] -> B` into `B`, because `|T(u)(t) - c| <= eps + h F <= rho` under the checked
  condition `eps + h F <= rho`. (The weaker `h F <= rho` does not suffice; the start box already
  spends `eps`.)
* **Uniqueness.** Use the weighted sup norm `||u||_lambda = sup e^{-lambda t}|u(t)|`. Then
  `||T(u) - T(v)||_lambda <= (L/lambda) ||u - v||_lambda < 1` for `lambda > L`. Banach's theorem
  gives a unique fixed point in `B`, which is a `C^1` solution of the ODE and the only solution
  staying in `B`.
* **All steps.** Induct on `n`: the true state at `t_n` lies in `X_n`; the step theorem applied to
  `X_n` gives existence and containment on `[t_n, t_n + h_n]`. So the true orbit exists on
  `[0,T]`, and every true gap is inside the interval range of the step box. If that range is above
  `d`, the true gap is above `d`. This is the floor soundness.

This is a complete proof of `validated_step_existence_and_inclusion` (Picard-Lindelöf on a box);
the only named theorem is Banach's, whose standard geometric-series proof is two lines.

### 3.2 Interval Newton isolation

Let `J = [a,b]`, `g in C^1(J)`, and suppose the interval enclosure of `g'` over `J` satisfies
`0 < m <= g' <= M`. Let `mc` be the midpoint and define the Newton image
`N = mc - g(mc)/[m,M]` (interval division). Then:

**Theorem.** If `N ⊆ int J`, then `g` has exactly one zero in `J`.

*Proof.* If `g(mc) = 0`, `mc` is the zero; strict monotonicity (`g' >= m > 0`) makes it unique.
If `g(mc) > 0`: the left endpoint of `N` is `mc - g(mc)/m > a`, so
`g(a) <= g(mc) - m(mc - a) < 0` (checked scalar), while `g(b) > g(mc) > 0`; the intermediate value
theorem gives a zero, and monotonicity gives uniqueness. If `g(mc) < 0`, the same argument with
the signs exchanged gives `g(a) < 0 < g(b)` (the right-end scalar is checked). QED.

The test `N ⊆ int J` is decidable in exact rationals with outward rounding, and iterating it
shrinks `J` (the standard interval-Newton contraction). This proves
`interval_newton_isolates_the_crossing_time` for a transversal root. The scalar cores are checked
in the program. A tangency (`g'` straddling `0` at the root) is not certifiable by this test; see
H2.

### 3.3 Taylor remainder and the width recursion

Let `R` bound `|d^{p+1}/dt^{p+1} phi_t(c)|` on the step box. The point Taylor expansion has
remainder at most `R h^{p+1}/(p+1)!`; absorb constants into `C_T`, so `w(E_n) <= 2 C_T h^{p+1}`.
The variational flow satisfies `D phi_t' = Df(phi_t) D phi_t`, so Gronwall on the step gives
`||M_n|| <= e^{L h}`. (`M_n` is enclosed by applying the same one-step Picard/Taylor enclosure to
this linear interval ODE; that enclosure is what makes the bound usable, and Gronwall is the norm
bound.) Hence

    w_{n+1} <= e^{L h} w_n + 2 C_T h^{p+1}.                    (3.1)

This is the one-step width amplification; the program checks `G w + b <= G(w + b)` for `G >= 1`,
`b >= 0`. Iterating (3.1) over `N` steps with `G = e^{Lh}` and `b = 2 C_T h^{p+1}` gives, by the
discrete Gronwall induction (also checked as the same algebraic step),

    w_N <= G^N (w_0 + N b) <= e^{L T} (w_0 + 2 C_T h^p (T + h)).  (3.2)

The `N b` term is `2 C_T h^p (N h)`, and `N h <= T + h`. So at fixed `p`, `w_N -> e^{LT} w_0` as
`h -> 0`; with rounding, `w_0 = O(2^{-k})`; letting `p` grow at fixed small `h` reduces
`2 C_T h^p T` further as long as `h` is below the radius of convergence (a condition on the data,
available on the compact floor region because `f` is analytic there). This is the width bound the
P1 leaf asserted but did not prove for the computed enclosure; it is now proved for the explicit
mean-value Taylor model. The program checks the final target: if `w_0 <= delta/(64 G)` and the
remainder term `<= delta/(64 G)`, then `w_N <= delta/32`.

This closes the "gap" of P1 4.5 in the following precise sense: the *scheme* now has a proved
width recursion and no hidden wrapping term. It does not make the statement a chemlean theorem;
the analysis is a hand proof modulo Taylor's theorem and Gronwall.

### 3.4 Margins, and why every step passes

Take `delta > 0` with every true gap `>= d + delta` on `[0,T]` (exists on a compact past by NOHIT
and continuity). Let the step box radius be `rho = delta/16` and the state box width
`eps <= delta/32`. Then:

* a component moves by at most `rho + eps <= 3 delta/32`, so a pair gap moves by at most
  `2 sqrt(3)(rho + eps) <= (7/2)(3 delta/32) = 21 delta/64 < delta/2`; gaps in the box stay above
  `d + delta/2` (checked);
* every component of the velocity is at most `V + rho + eps <= V + delta/8`, and every
  acceleration is at most `A' = M/(d + delta/2)^2` (`M` the sum of the other two masses), so
  `F = V + delta/8 + A'` bounds the field componentwise;
* Picard passes with `h <= h* = (rho - eps)/F >= (delta/32)/F`;
* the number of steps is `< T/h* + 1 <= 32 F T/delta + 1` (checked).

So `delta`, `d`, `E`, the masses and `T` fix a positive step floor and a finite step count. With
`h <= h*` and the precision of 3.3, the computed width is `<= delta/32`, every box test passes,
and `CERT` is returned. At the transversal crossing, the interval-Newton test of 3.2 passes once
the enclosure is finer than the local margin; away from the crossing, `|g|` has a positive
compact-set minimum, so the sign is certified. This is the completeness theorem, now with no
unproved width step.

### 3.5 Spatial KS is off the critical path

The floor test is sound in Cartesian coordinates: a box whose interval gap range is above `d`
certifies the true gap above `d`. Completeness used only the explicit `h*` above, which is finite
even at a close pass (it shrinks with `d` like `d^2`, but is positive). Regularisation keeps the
step count from growing like `1/d^2`; it is an efficiency device, not a soundness or existence
requirement. Hence `spatial_kustaanheimo_stiefel_identities` is not needed by the child. (The
planar Levi-Civita algebra is checked elsewhere, `s2-validated-segment-floor.chem.py`; it is not
used here either.)

## 4. The effective section and the critical shot

This part is already sharply done by the siblings; I record the exact dependency rather than redo
it.

* **Effective section constants.** a4 proves the neighbourhood-segment lemma r9 by exact algebra
  (no mean value theorem), up to its reading step J8 (an actual state to the scalars `eps, h`),
  and reduces r8 (Kepler variation bounds) and r10 (transport with `B`) to two single hand-proved
  comparison principles, each shown outside chemlean's rules. a6 replaces the crude
  `B = exp(4 pi kappa^2/h1^3)` by a polynomial `B` through the closed-form orbit chart, conditional
  on its three named classical sorries (the Kepler solution, the chart derivative, the spatial
  reduction). So the "exponential domination" is a quantitative artifact, not a blocker: either
  the finite exponential or the polynomial bound gives an explicit `S0`.
* **Persistence and the spin floor.** HE (energy band) and HR (radial bounds) are proved in a5
  from conservation, the Jacobi angular-momentum bound and elementary geometry. The energy half of
  r11 needs only HE. The spin half of r11 needs **HS** (note 15: loss `<= (28/3) Q` on a turning
  excursion, `<= (28/3) Q sqrt(1 - S/T)`).
* **Cone improvement.** r12 is reduced in a5 to **HT** (note 16 section 3: `D <= z/1000` when
  `sqrt(S) >= 20000 C`); the cone arithmetic is checked there, and a5 shows HT is load-bearing.
* **Critical-shot existence.** r13 is reduced in a5 to HE, HR (proved), **HS** for
  collision-freeness of the whole connectedness family, and textbook ODE. The scalar core is:
  `v = 0` turns (`R'^2 - 4/R = -4/S < 0`), `v = 3/sqrt(S)` is a fast escape
  (`9/S - 4/S = 5/S > 0`), the turn and fast sets are open and disjoint, so connectedness gives a
  middle shot; HR then forces `R -> infinity` and `R' -> 0` (checked endpoints and the slow-shot
  contradiction). Uniqueness/continuity of `v*` is H16(f) and is not used here.
* **Spin floor from the hit floor.** r14 is reduced in a5 to **HU** (note 16 section 6: over a
  tidal window of length `T`, the pair stays `r <= a`, the tidal acceleration is at most
  `kappa/(4a^2)`, and the spin changes by at most `sigma`).

So the corrected child rests, beyond the now-proved interval layer, on exactly `{HS, HT, HU}`, plus
`H16(f)` when P2 asks for `v*`. Those are the three note 15/16 hand estimates. I did not read the
notes; the sibling leaves did.

## 5. What "P2/P3 checkable" can mean

The certified crossing gives an enclosure `X(t_cross)` of positive width `w > 0`. At a P2 crossing
`Delta = 0`; by [p-node](b4-x-integration-p-node.md) Theorem D, no robust (open) predicate is sound
for `Delta = 0`, and `Sigma` has empty interior. So the enclosure contains states of both signs of
`Delta` and cannot decide equality (the program checks the trivial fact that `lo < 0 < hi` admits
both signs). The same holds for P3's equality face `rho_inf = d`
([b4-a-admission-p3-limit-clearance-total](b4-a-admission-p3-limit-clearance-total.md) III.5).
Thus clause (K) is true only in the weak sense "the state is known well enough to pose the question
and to run the separation tests"; it is false in the strong sense "the certificate decides
`Delta = 0`". The P2 core is exactly a computable separation
([b4-a-admission-p2-separation-certificate](b4-a-admission-p2-separation-certificate.md)
Theorem S), which is open.

## 6. The precise blockers

* **B1 (existence).** Clause (E) is the B/P decision. The rational relative equilibrium of
  section 1 has `E = -1`, NOHIT and no outward crossing, so (E) is false unconditionally. Inside
  kind P it is automatic (H1).
* **B2 (transversality).** A periapse exactly on the section has `R_k' = 0`; the interval-Newton
  test needs `g' > 0`. H1 does not exclude this. Closing P1 needs either a theorem that the last
  outward crossing of a kind-P rational start is transversal, or a certified tangency test.
* **B3 (HS).** Note 15 spin loss on turning excursions. Load-bearing for the spin half of r11 and
  for collision-freeness of the critical-shot family (r13).
* **B4 (HT).** Note 16 section 3 transport `D <= z/1000`. Load-bearing for the cone improvement
  (r12); a5 shows a bound `D = O(z)` is exactly what it needs, and no weaker hypothesis replaces
  it.
* **B5 (HU).** Note 16 section 6 tidal window. Load-bearing for the spin floor from `d` (r14).
* **B6 (H16(f)).** `v*` exists, is unique and continuous on the section family. Needed by P2, not
  by r11 to r14.
* **B7 (P2/P3 equality).** Neither equality is decidable from a finite enclosure; both are
  computable-separation existence questions. This is the c3 core and the P3 face, not a gap in
  P1's interval analysis.

None of B1 to B7 is a missing line in the interval proofs: B1 is a counterexample to the literal
statement, B2 is an independent hypothesis, B3 to B6 are the note 15/16 hand estimates, B7 is the
hard core of the parent.

## 7. Status of each exact residual named in the task

| Residual | Status in this attempt |
| --- | --- |
| Picard inclusion | **proved by hand**, scalar condition checked (§3.1) |
| interval extension / Newton | **proved by hand**, scalar cores checked (§3.2) |
| Taylor remainder | **proved by hand** for the explicit Taylor model (§3.3) |
| exponential domination | **not a blocker**: finite `e^{LT}`; a6 gives polynomial `B` (§4) |
| Gronwall / MVT transport | width Gronwall proved (§3.3); HT remains (B4); r9 closed by a4 |
| persistence | energy half proved (a5 HE); spin half = HS (B3) |
| cone improvement | reduced to HT (B4) by a5 |
| shot existence | reduced to HS (B3) by a5, scalar endpoints checked here |
| spin floor | reduced to HU (B5) by a5 |

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b6-focus-p-p1-a1.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-p-p1-a1.chem.py
uv run ruff check three_bodies/leaves/b6-focus-p-p1-a1.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-p-p1-a1.chem.py
```

Results (run 2026-12-13 in this worktree):

```text
b6-focus-p-p1-a1.chem.py: ok (22 theorems; resting 16 on assumptions)
b6-focus-p-p1-a1.chem.py: ok (22 theorems; resting 16 on assumptions)
All checks passed!
1 file already formatted
```

`--sorries` lists **no sorry**: there are no `sorry(` calls in the program. The 16 "on
assumptions" are the `given(...)` hypotheses of the scalar theorems, not missing steps. The
analysis of sections 3 to 5 is hand-proved and not machine-checked, as chemlean has no rule for
differentiation, integration, Banach's theorem or Taylor's theorem.

`general_theorem.chem.py --sorries` was **not** run: no file it depends on changed, and this leaf
edits nothing outside its own two files. `uv run pytest` and whole-tree ruff were not run, per the
task's scope.

## 9. What is shown, and what is not

**Shown.** An exact rational counterexample to the literal child (class B, `E = -1`, NOHIT, no
outward crossing). The corrected child P1', with hypotheses H1 to H4. A complete hand proof of the
validated-prefix layer for an explicit Taylor-model scheme, including the width recursion the P1
leaf left as a gap. The removal of spatial KS from the critical path. The exact residual set
`{HS, HT, HU, H16(f)}` for the effective section and critical shot, with each item's role.

**Not shown, and not claimed.** That P1 is closed. That any rational start is of kind P. That the
last outward crossing is transversal. HS, HT, HU, H16(f). P2 equality, P3 clearance, or any
rational start decided. No sibling leaf is edited; where a sibling is sharper, it is cited. The
counterexample is a refutation of the unconditional child, not evidence against the parent, whose
scope is exactly the kind-P case it excludes.
