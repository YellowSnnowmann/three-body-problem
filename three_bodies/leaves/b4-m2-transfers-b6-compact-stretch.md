# b4-m2-transfers-b6-compact-stretch: the carry across one stretch, and why a level-uniform psi is impossible

Serves node M2 of [LEAF_B.md](../../LEAF_B.md), residual ids **m2-transfers-r12** (the orbit carry
across one compact stretch) and **m2-transfers-r13** (the level-uniform psi). Kind: new math
(orbit-level carry) plus an impossibility. Program:
[b4-m2-transfers-b6-compact-stretch.chem.py](b4-m2-transfers-b6-compact-stretch.chem.py)
(20 theorems, **no `sorry`**; run `uv run chemlean` and `--sorries` on it).

**Status: proved-conditional.** Both residuals are settled, in exact arithmetic: r12's orbit-level
content is an inequality (a loss), and r13 is the impossibility. The first pass left
the Jacobi split as a named `sorry` (its `S1`); it is **machine-checked here** (A1 to A3), so it is no
longer a missing step. What remains are joins made only by reading (the model, the reverse triangle,
the turn facts, and the lower sandwich quoted from `c5-s2tail-B2`), and the open target `S4`, which
this lemma does **not** prove. **strict_closed = false**: the joins are not machine-checked and `S4`
(nodes R and O) is open. No node closes.

What is new here, in one line each, against the first pass of this leaf and against the sibling
reductions.

* **The Jacobi split is discharged.** A1 to A3 check, as polynomial identities, the kinetic split
  `T = T_pair + T_k + T_cm` and the energy split `E = E_pair + T_k - Phi`; A3 gives the margin
  `u = E_pair - E = Phi - T_k`. This removes the only hand input the first pass named `S1`.
* **The carry is a loss, and the loss is exact.** At a crossing the identity (X) gives
  `u_ik >= u_ij - C_ijk` with the chart constant `C_ijk = |m_k - m_j| m_i/d + (Sigma/d - W)`, uniform
  over every crossing of the orbit and over the whole level once the chart factor is maximised over
  the three charts (B2, B2b). It is positive whenever `C_ijk < e` (B3); across `N` crossings it
  drifts to `u_N >= e - N C`, negative once `N C > e` (B4, B5). So the identity route carries an
  inequality, not a positive margin. This is the exact per-stretch positivity condition, which the
  first pass stated only qualitatively.
* **The impossibility is machine-checked, and turns on the quantifier.** A level-uniform margin floor
  `psi` forces the level-uniform radius ceiling `R <= b0 + B_max/psi` (C4), using only the upper turn
  bound (C2, C3); a ceiling is a bounded-returns statement for every orbit it covers (C8). So
  `(UP)(e) => (UB)(e) => kind B on O_e`, and `psi` cannot prove node B without a uniform ceiling
  (nodes R and O). The converse `(UB) => (UP)` holds too, given the quoted lower sandwich (C5), so
  `(UP) <=> (UB)`. Per-orbit floors have infimum 0 (C6), so per-orbit boundedness does not give a
  level-uniform `psi`.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [m2-band-transfer.md](m2-band-transfer.md) | read in full. Its (X), its exact state counterexample, and its sections 4 and 6 (C3, C4, C-orbit) are the statement attacked here. |
| [c5-s2tail-B4-trichotomy-with-pair-changes.md](c5-s2tail-B4-trichotomy-with-pair-changes.md) | read in full. Lemma B4, Proposition B4' and (2) are the positive carry's framework. |
| [c5-s2tail-B2-turn-margin-for-any-innermost-pair.md](c5-s2tail-B2-turn-margin-for-any-innermost-pair.md) | read (statement, section 2 and the (L) algebra). The lower sandwich `(2/21) c_k/R` is quoted from it (its hand joins J2, J5, J8); its algebra is re-checked here as C7. |
| [b4-m2-transfers-orbit-level-carry.md](b4-m2-transfers-orbit-level-carry.md) | read in full. Its T3, T4, T6 and section 6 are the closest earlier version of the carry and the quantifier. |
| [b4-m2-transfers-uniform-turn-sandwich.md](b4-m2-transfers-uniform-turn-sandwich.md) | read in full. Its turns, its (L) algebra and its far constants are used; its own calculus `sorry`s are not needed here. |
| [b4-m2-transfers-all-pair-trichotomy.md](b4-m2-transfers-all-pair-trichotomy.md) | read in full. Its Parts II and IV (Rmax form, B certificate) are the parent assembly. |
| [b4-m2-transfers-b1-carry-iff-diameter.md](b4-m2-transfers-b1-carry-iff-diameter.md) | read in full. The sibling that proves `MAC <=> BR <=> BD` (turn form, no sorry). This leaf complements it: b1 reduces M2 to bounded turn radii; this leaf settles whether the **state identity (X)** can be the carry. It cannot. |
| [b4-m2-transfers-jacobi-chart-and-energy.md](b4-m2-transfers-jacobi-chart-and-energy.md) | read (head and the kinetic/energy split section). It machine-checks the split for the chart `(ik; j)`; A1 to A3 here re-check the split in the notation used below. Nothing else is taken from it. |
| [c5-s2tail-B5-what-is-left-of-the-margin-core.md](c5-s2tail-B5-what-is-left-of-the-margin-core.md) | read in full. Its B1, B2, B4 and the no-history point are used. |
| `c2-m1-a1-margin-iff-bounded-apocentres` (the three-valued sandwich) | **quoted, not read here.** Re-derived in [b4-m2-transfers-uniform-turn-sandwich.md](b4-m2-transfers-uniform-turn-sandwich.md); the strategy names it as the sandwich behind M2.MARGIN_ACROSS_CHANGES. |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) | read in full. Its `Q_II`, `NB` and the pinch are the open context. |
| [m2-turn-margin-formula.md](m2-turn-margin-formula.md) | read (head and section 1, the exact formula (F)). |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [README.md](README.md), [ROUND2.md](ROUND2.md) | read (the M2 rows and the hard-core list). |
| note 107 (handover gate), note 108, note 180, GMPS, Herman | **not read.** No claim here rests on them. The gate is not used; the carry uses only the energy and the turn sandwich. |

No outside paper is used. No float is used in any claim.

## Joins made by reading

1. **J-model.** `E = T - U` with `U = sum over pairs m_a m_b/r_ab`, `E = -W < 0`, and the margin of
   the pair `{i,j}` with far body `k` is `u = E_pair - E`. This is the model of the problem (the same
   as `m2-turn-margin-formula` (F)). It is a definition, not a theorem.
2. **J-tri.** `r_ik, r_jk >= R - r` for the Jacobi distance `R` and the pair gap `r` (reverse
   triangle: `x_k - x_i = Q + (m_j/mu) q`). Elementary; it is a hypothesis of C2, not machine-checked.
3. **J-turn.** A turn is an apocentre of the far body, `R' = 0`, `R'' <= 0`, at which the nearest pair
   is the far body's pair and the nearest gap is at most `b0` (c5-s2tail-B4 section 3, J5/J3 there).
   The definitions of `turn`, `R_n`, `b0`, `Sigma`, `B_k` are taken as c5-s2tail-B4 states them.
4. **J-sand.** The lower turn sandwich `u_n >= (2/21) c_k/R_n` for `R_n >= 6 b0`, quoted from
   c5-s2tail-B2 (its hand joins J2, J5, J8 and the turn facts). It is a *hypothesis* of C5, not proved
   here; the algebra behind it is re-checked as C7. It is not used by the impossibility (C4), which
   needs only the upper side.
5. **J-uniform.** `b0`, `B_max`, `B_min`, `psi`, `Sigma0` are level constants (masses, `W`, `d`), so a
   pointwise implication with them holds at **every** turn of **every** orbit of the level. This is
   the step from the pointwise C4 to the level statement `(UP) => (UB)` (section 6).

The first pass's `S1` (the Jacobi split `T = T_pair + T_k`, `E = E_pair + T_k - Phi`) is **not** a
join here: A1 to A3 machine-check it. `S4` (the uniform radius ceiling over a level) is not a join
either: it is the *target*, and it stays open.

## 1. Setting

`G = 1`, masses `m_1, m_2, m_3 > 0`, `M = m_1 + m_2 + m_3`, centre of mass at rest, `E = -W < 0`.
**NOHIT(d):** every gap is `>= d > 0` for all time, so the motion is global and analytic. Put

    Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3,     b0 = Sigma/W,
    B_k = m_k (M - m_k),     B_min = min_k B_k,     B_max = max_k B_k.

For the pair `{i,j}` with far body `k`: `mu = m_i + m_j`, `q = x_j - x_i`, `r = |q|`,
`Q = x_k - (m_i x_i + m_j x_j)/mu`, `R = |Q|`, `nu = mu m_k/M`, `T_k = (nu/2)|Q'|^2`,
`Phi = m_k(m_i/r_ik + m_j/r_jk)`. The margin is

    u = E_pair - E = Phi - T_k.                                                   (F)

(F) is formula (F) of [m2-turn-margin-formula](m2-turn-margin-formula.md) section 1, re-derived as
A3. Two copies are used below, one for each pair, at the same state.

## 2. Part 0: the Jacobi split (discharging the first pass's S1)

**A1 (kinetic split).** `(1/2)(m_i v_i^2 + m_j v_j^2 + m_k v_k^2) = (m_i m_j/(2 mu))|q'|^2 +
(nu/2)|Q'|^2 + (M/2)|V|^2`, one Cartesian component, `V` the centre-of-mass velocity; summing the
three components gives the vector identity. **Checked.**

**A2 (energy split).** With `E = T - U`, `U = m_i m_j/d_ij + Phi`, and `E_pair` the Kepler energy of
the pair, `E - (E_pair + T_k - Phi) = (M/2)|V|^2`. **Checked.** So in the centre-of-mass frame
(`V = 0`), `E = E_pair + T_k - Phi`.

**A3 (the margin).** `E = E_pair + T_k - Phi` gives `u = E_pair - E = Phi - T_k`. **Checked.** This
is (F).

So the first pass's `S1` is now a checked theorem, not a hand step. Everything below rests on the
energy and the checked split only.

**A4, A5, A6.** A4: `T_k <= T` (`T = T_pair + T_k`, `T_pair >= 0`). A5: under NOHIT(d),
`T = U - W <= Sigma/d - W`. A6: hence `|T_k - T_j| <= Sigma/d - W` for the two charts at one state
(both far kinetic energies lie in `[0, Sigma/d - W]`). **Checked.** These are the only facts the
carry needs beyond (X); none of them uses a turn, a switch or the gate.

## 3. Part 1: the compact-stretch carry (r12)

### 3.1 The crossing identity (X), exact

At a crossing `r_ij = r_ik = p` (body `j` leaves the inner pair, body `k` joins it), apply (F) twice:
pair `ij` with far body `k`, and pair `ik` with far body `j`. The terms in `r_jk` are `m_k m_j/r_jk`
in both and cancel:

    u_ij - u_ik = (m_k - m_j) m_i/p - (T_k - T_j).                                 (X)

**Proof.** (F) twice, subtract. Two lines. **Checked** as B1 (multiplied form to avoid a division in
a `given`). For equal masses `m_j = m_k` the mass term vanishes and `u_ij - u_ik = T_j - T_k`. This is
the identity of [m2-band-transfer](m2-band-transfer.md) section 2, re-derived.

### 3.2 The carry, and its exact constant

**B2 (compact-stretch carry).** At every crossing in a stretch, with `p >= d`, `|T_k - T_j| <= Mx`
and `u_ij >= e`,

    u_ik >= e - C_I,     C_I = |m_k - m_j| m_i/d + Mx.                             (C-I)

**Proof.** By (X), `u_ik = u_ij - (m_k - m_j) m_i/p + (T_k - T_j)`. Since `p >= d > 0`,
`-(m_k - m_j)m_i/p >= -|m_k - m_j| m_i/d`; and `(T_k - T_j) >= -|T_k - T_j| >= -Mx`. Add. **Checked**
as B2 (two mass-order cases, so no `abs` of a mass difference is left to the search). The constant
`C_I` is fixed by `d`, the masses and the stretch; it does not depend on the crossing state or on
where in the stretch the crossing sits.

**B2b (the constant is a level constant).** By A5 and A6, `Mx <= Sigma/d - W` for every stretch, so
for the chart `(i,j,k)` (body `i` shared, `j` leaving, `k` joining)

    C_ijk := |m_k - m_j| m_i/d + (Sigma/d - W)                                      (C)

works in (C-I) at every crossing with that chart. `C_ijk` is fixed by the level (the masses, `E`,
`d`) and by which body is shared; it does not depend on the stretch or on where in the stretch the
crossing sits. The factor `|m_k - m_j| m_i` does depend on the shared body, so a *single* level
constant that covers every chart is the maximum

    C := max over the three charts of |m_k - m_j| m_i/d + (Sigma/d - W),

and with it (C-I) holds at every crossing of every orbit of the level. **Checked** as B2b (with the
chart factor `|m_k - m_j| m_i` a free `mass_term >= 0`). So the state identity (X) becomes an
orbit-level inequality, uniform in the stretch and over the level, by bounding the far kinetic
energies with the level's energy. The bound is finite and explicit. This is the orbit-level content
of (X); it is an inequality (a loss), not a positive carry, and the positive carry is the turn
sandwich of [b4-m2-transfers-b1-carry-iff-diameter](b4-m2-transfers-b1-carry-iff-diameter.md), not
the identity.

### 3.3 The exact positivity condition, and why the carry is a loss

`C_ijk` in (C) is a **loss**, but the per-stretch loss `C_I` is what matters, and it can be small.

* **The carry is positive when the loss is smaller than the incoming margin.** B3: if `C_I < e` then
  `u_ik > 0`. So the state identity *does* carry a positive margin across a compact stretch whose far
  kinetic energies do not fluctuate by more than `e - |m_k - m_j| m_i/d`. This is the per-stretch
  condition; the first pass stated the negativity only for the level constant `C`.
* **The level constant is not small.** `C >= Sigma/d - W`, and `Sigma/d - W` is a level number that
  can exceed `e` at one crossing. m2-band-transfer section 3 gives an exact gate state with
  `r_ij = r_ik`, `u_ij > 0` and `u_ik < 0`: the sign is not controlled by the state, so no *state*
  constant works, and the level constant is the best that the identity gives uniformly.
* **Across `N` crossings it drifts down.** B4: iterating `u_{n+1} >= u_n - C_I` gives
  `u_N >= e - sum_{n<N} C_I(n)`. With the level constant, `u_N >= e - N C` (B4), and for `N C > e`
  the bound is negative (B5). So the identity certifies no positive floor uniformly in the number of
  crossings: the drift `sum_n (T_k - T_j)` is a summability problem, not a state bound. This is the
  same drift that `m1o-no-summable-shortcut` records on the M1 side.

Therefore the identity route is not the B step of [m2-band-transfer](m2-band-transfer.md) section 6:
it does not carry a **common positive margin**. It carries a positive margin exactly when the stretch
is quasi-static in the far kinetic energy, which is the case that a validated enclosure of one orbit
supplies and the level does not. (The other positive carry, the instantaneous turn sandwich, is read
from the turn radius; it is the sibling reduction
[b4-m2-transfers-b1-carry-iff-diameter](b4-m2-transfers-b1-carry-iff-diameter.md) and is not
re-derived here.)

## 4. Part 2: the impossibility of a level-uniform psi (r13)

Fix a level: the masses, `E`, the angular momentum `L`, and `d`. Let `O_e` be the set of safe orbits
of the level (NOHIT, NFD) with at least one turn beyond the section whose margin is `>= e > 0`.
Define

* **(UP)(e):** there is `psi > 0` with `u_n >= psi` at every turn of every orbit in `O_e` (a
  level-uniform margin floor, independent of the orbit);
* **(UB)(e):** there is `Sigma < infinity` with `R_n <= Sigma` at every turn of every orbit in `O_e`
  (a level-uniform turn-radius ceiling);
* **(Per-orbit-B)(e):** every orbit in `O_e` has `sup_n R_n < infinity` (kind B, not kind O).

### 4.1 The ingredient: the upper turn bound, from the checked split

**C1.** The nearest gap obeys `g <= b0 = Sigma/W` at every time (the energy bound: `U >= W` and
`U g <= Sigma`). **Checked.**

**C2.** At a turn, `r_ik, r_jk >= R - r` (J-tri) with `r <= b0` give
`Phi = m_k(m_i/r_ik + m_j/r_jk) <= m_k(m_i + m_j)/(R - r) = B_k/(R - r)`. **Checked** (the reverse
triangle is the hypothesis).

**C3.** `u = Phi - T_k <= Phi` (A3, `T_k >= 0`), so with C2 and `B_k <= B_max`,
`u (R - r) <= B_max`. **Checked.** This is the upper side of the turn sandwich, proved here from the
margin formula and the energy alone; it is no longer a quoted `sorry`.

### 4.2 `(UP) => (UB)`, and the impossibility

**C4 (a level-uniform floor forces a level-uniform ceiling).** At a turn, `u >= psi > 0` and
`u (R - r) <= B_max` with `r <= b0` give `psi (R - b0) <= B_max`, that is

    R <= b0 + B_max/psi =: Sigma.                                                  (Sigma)

**Checked.** This direction uses **only the upper side** C3 and the energy. By J-uniform, a single
`psi` valid at every turn of every orbit of the level gives a single ceiling `Sigma` for all of them:

    (UP)(e)  =>  (UB)(e).                                                          (UP=>UB)

**C8.** A ceiling is a bounded-returns statement: `R_n <= Sigma` for every turn gives
`sup_n R_n <= Sigma < infinity`. **Checked.** So `(UB)(e) => (Per-orbit-B)(e)`.

**Corollary (the impossibility, r13).** `(UP)(e) => (UB)(e) => (Per-orbit-B)(e)`. A level-uniform
margin floor is therefore at least as strong as node B (no unbounded returns) restricted to `O_e`. A
proof of `(UP)(e)` already proves a uniform ceiling over the level, which is the bounded-diameter
statement for the whole level, so the uniform-`psi` route to node B is circular: it cannot be used to
prove B without first proving a uniform ceiling (nodes R and O). This is residual r13, made precise:
the floor is built from the radius, not from the margin.

### 4.3 The converse, and the quantifier

**C5 (the converse, given the quoted lower sandwich).** If `u_n R_n >= (2/21) B_min` (J-sand,
the lower turn sandwich quoted from c5-s2tail-B2) and `R_n <= Sigma0`, then
`u_n >= (2/21) B_min/Sigma0 > 0`. **Checked** as C5, with J-sand as the hypothesis. So `(UB) => (UP)`
with `psi = (2/21) B_min/Sigma0`, and

    (UP)(e)  <=>  (UB)(e),      psi = (2/21) B_min/Sigma,   Sigma = b0 + B_max/psi.  (UP<=>UB)

The two directions are tight up to constants: the floor and the ceiling carry the same information.
C7 re-checks the lower-sandwich algebra `c/(R + b) - c R/(2 (R - b)^2) >= (2/21) c/R` for `R >= 6 b`.

**C6 (the quantifier).** Per-orbit floors `c/m` for `m = 1, 2, ...` are each positive but their
infimum is `0`: for every `psi > 0` there is `m` with `c/m < psi`. **Checked.** So `(Per-orbit-B)(e)`
does not imply `(UP)(e)`: per-orbit boundedness gives an orbit-dependent `psi(orbit) = (2/21)
B_min/Sigma(orbit)`, whose positivity is exactly the orbit's bounded diameter. Whether a level
actually holds a family of orbits with unbounded finite ceilings is open (nodes R and O); the point
is that the implication is false as a statement about sets, so no proof of `(UP)` can rest on
per-orbit boundedness alone.

So the uniform-`psi` route to node B is ruled out. The open input is `(UB)(e)` itself, the uniform
radius ceiling over a level, which is node R together with node O. No later agent need repeat the
uniform-`psi` attempt.

## 5. Parent assembly, and what is left

**M2.MARGIN_ACROSS_CHANGES.** By the turn sandwich (Lemma B4 of c5-s2tail-B4, re-derived in
[b4-m2-transfers-b1-carry-iff-diameter](b4-m2-transfers-b1-carry-iff-diameter.md)), on a NOHIT, NFD
orbit with pair changes a common positive turn margin is equivalent to `sup_n R_n < infinity`, the
bounded-diameter side of the B/O trichotomy. M2 is therefore not a separate summability problem, and
the identity carry of sections 3.1-3.2 is **not** its proof: it is a loss (section 3.3). The B
certificate supplies a finite `D = sup_n R_n` with `u* = (2/21) B_min/D` (or the sharp
`104 B_min/(441 D)` of [b4-m2-transfers-all-pair-trichotomy](b4-m2-transfers-all-pair-trichotomy.md));
the O certificate supplies `inf_n u_n = 0` and the pinch. Both are read off the orbit's turn radii.

**The gate.** The note-107 gate is not used here. In the frozen case it supplies only Case I
(`2 W d > m_i m_j`): there kind O is empty and the orbit is B with the explicit margin `delta/2`. Case
II (`2 W d <= m_i m_j`) is exactly `Q_II`, open for rational starts (CORE-c5-s2tail). This lemma is
silent on Case II: it proves the carry conditional on the diameter, not the diameter.

**Interface to H.** An outside-H theorem that needs a uniform bound enters through the B certificate
of section 5: a finite `D = sup_n R_n` gives `u* = (2/21) B_min/D > 0`. H would have to supply such a
`D` for its family; this lemma neither supplies nor assumes it. Where an outside-H theorem depends on
H, the dependency is exactly the finite `D`.

**Edge cases.**

* *Empty turn set.* `sup_n R_n = 0 < infinity`; the floor is vacuous (`+infinity`). Bounded.
* *Finite turn set.* `sup_n R_n = max_m R_m < infinity`; the floor `(2/21) B_min/max R_m` holds at
  every turn. Bounded.
* *Ties `r_ij = r_ik`.* (X) holds at the tie; the tie is a crossing, not a turn. The positive carry
  is evaluated at the turns, which come later, so ties do not enter the turn sandwich.
* *Grazing `R'' = 0`.* Still an apocentre (`R' = 0`, `R'' = 0 <= 0`); C3 and C4 apply.
* *Equal masses.* `m_j = m_k` makes the mass term in (X) zero: `u_ij - u_ik = T_j - T_k`, carried by
  `Mx <= Sigma/d - W`.
* *Quasi-static stretch.* B3 is the case that matters for a validated enclosure: on a stretch with
  `Mx < e - |m_k - m_j| m_i/d` the carry is positive, so the identity route can carry a margin there
  even though the level constant cannot.
* *183 ungated levels.* The upper bound C3 is free of the gate and of switch history, so the same
  constants `B_min`, `B_max` apply. The gate's `u_Q < 0` states are not inputs.

## 6. Checks, sorries, hand joins

Commands:

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-b6-compact-stretch.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-b6-compact-stretch.chem.py
```

Both report `ok (20 theorems; resting 20 on assumptions)`. `--sorries` lists **nothing** (no
`sorry`). The "resting on assumptions" are the `given` hypotheses of each theorem.

**Checked by chemlean, no sorry:** the kinetic split (A1); the energy split residual (A2); the margin
formula (A3); `T_k <= T` (A4); the energy bound (A5); the far-kinetic difference bound (A6); the
crossing identity (X) (B1); the compact-stretch carry (B2); the level constant (B2b); the positivity
condition (B3); the additive drift and its negativity (B4, B5); the nearest-gap bound (C1); the
interaction bound (C2); the upper turn bound (C3); the floor-forces-ceiling step (C4); the
ceiling-gives-floor step (C5); the quantifier arithmetic (C6); the lower-sandwich algebra (C7); the
ceiling-is-bounded-returns step (C8).

**Hand, not machine-checked (joins made by reading):** the model (J-model); the reverse triangle
inequality `r_ik, r_jk >= R - r` (J-tri); the turn facts (J-turn); the quoted lower sandwich (J-sand);
the uniform-over-the-level step (J-uniform).

**Not proved and named:** the uniform radius ceiling over a level (`S4`), which is nodes R and O. The
level-uniform `psi` route is ruled out (section 4.2), not used.

## Verdict

The state identity (X) becomes an orbit-level inequality with the explicit chart constant
`C_ijk = |m_k - m_j| m_i/d + (Sigma/d - W)` and the level constant `C = max over the three charts of
C_ijk`, uniform in the stretch and over the level (B2, B2b). It is
positive when the stretch's far-kinetic variation is smaller than the incoming margin minus the
mass term (B3); with the level constant it is a loss that drifts to `e - N C` over `N` crossings and
is negative once `N C > e` (B4, B5). So the identity route carries no common positive margin. A
level-uniform `psi` forces the level-uniform radius ceiling `R <= b0 + B_max/psi` (C4) and hence kind
B on every qualifying orbit (C8); the converse holds with the quoted lower sandwich (C5), so
`(UP) <=> (UB)`, and per-orbit floors have infimum 0 (C6). Hence a level-uniform `psi` is at least as
strong as node B and cannot prove it without circularity (r13). The Jacobi split, the first pass's
only hand input `S1`, is machine-checked here (A1 to A3). Residuals r12 (the carry inequality) and
r13 (the impossibility) are settled in this precise sense. `strict_closed = false`: the reading joins
are not machine-checked and the uniform radius ceiling (`S4`, nodes R and O) is open. No node closes.
