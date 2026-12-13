# b4-m1-margin-a9-isosceles-regime-a-margins: the regime-A margins of the spatial isosceles family

Group `m1-margin`. Covers the inventory residuals **m1-margin-r3** (a rational isosceles start in
regime A) and **m1-margin-r6** (`J_n >= j_*`). Serves node M1 of [LEAF_B.md](../../LEAF_B.md)
outside subtree H, and the parent `what_is_left_is_open` through node D. Kind: new-math.
Program: [b4-m1-margin-a9-isosceles-regime-a-margins.chem.py](b4-m1-margin-a9-isosceles-regime-a-margins.chem.py)
(24 theorems; `--sorries` lists 2).

**Status: proved-conditional, second pass.** The **margin half** (parts a, b, c) is proved; its
only imports are the c1-b4 setting and the textbook Kepler relations (joins J2-J4): the turn
margin `u_n >= u_* = E* - E`; the pair spin `= L` with `h = 2 varpi`
conserved, the Hill radius `r_min` and every gap `>= r_min/2`; and the launch floor
`J_n >= j_* = (kappa_pair/a_hi)(varpi^2 - d)^2 > 0` whenever `varpi^2 > d` and `S > 2 alpha/|E|`,
with no eccentricity floor. Every algebra step is checked by chemlean for all cases or at exact
rational points. The **M1-membership half** (part d) is not decided and is a single, precise H
interface: the two remaining `sorry`s are `S1` (existence of a rational regime-A M1 start, c1-b7)
and `S2` (the negative half). `strict_closed = false`.

**What changed in this pass.** The previous attempt carried four `sorry`s. Two were citations that
are not needed: `S3` (the family is the polar band of notes 183/184) is now **replaced** by a
polar reading with checked algebra (D5, D6: `Theta = 0`), and `S4` (the cited c1-b4 family
statements) is **removed** by re-deriving the margin half from the energy and angular-momentum
integrals together with the setting and the textbook Kepler relations. This pass also adds the
launch **necessity** (D2: `delta_E <= 2 alpha/S`). It corrects a slip in the deep-region claim: the
turn **height** is `|zeta| = sqrt(rho^2 - r^2)`, not `rho`, so a deep turn reaches
`2 alpha/delta_E` only in the collision limit `r = 0` (D3, D4 corrected). What remains is exactly
the two H obligations.

**What this repair round changed.** Two overstatements are corrected. The margin half is not
"self-contained": it imports the c1-b4 setting and the textbook Kepler relations (J2-J4). D5/D6 are
not "proved here rather than cited": the step `N_z = 0` is a reading of the family geometry (the
outer relative motion is radial on the `z` axis, so its osculating angular momentum vanishes and we
take the polar limit), and the cone inequality behind it is c2-m1-c2 section 6; only the algebra is
checked here. The contrapositive hand join `J-(d2)` is now listed with the other joins.

This leaf supersedes the r3/r6 content of
[b4-m1-margin-positive-10-polar-interface](b4-m1-margin-positive-10-polar-interface.md): it sharpens
`a_hi` by a factor 2 (CORE-c1 section 4.5 had `a_hi = 1/(|E| - 2 alpha/S)`, missing a factor 2),
proves the Hill floor and the dictionary to c1-b1/c1-b2, proves the band membership instead of
citing it, and states the M1 half more sharply. It edits no old leaf.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [c1-b4-isosceles-section-map-and-twist-near-escape.md](c1-b4-isosceles-section-map-and-twist-near-escape.md) | **read in full.** The units, the section, Theorem A (regime A), Theorem B (regime B), the escape witness, section 4.2 (apocentre `w = -2 alpha/rho`). Its own joins are not re-checked. |
| [c1-b1-isosceles-subspace-invariant-and-rational.md](c1-b1-isosceles-subspace-invariant-and-rational.md) | **read** (sections 4, 6, 8). Invariance, the reduced Hamiltonian, Proposition 6.1 (the floor `r_-(h) = varpi^2/(A + sqrt(A^2 + 2 h varpi^2))`, `A = 1 + 4/alpha`), section 8 (the polar remark). |
| [c1-b2-isosceles-exact-gap-floor-from-integrals.md](c1-b2-isosceles-exact-gap-floor-from-integrals.md) | **read in full.** Pair spin `= L`, the floor `r_min = 2b/(a + sqrt(a^2 + 4 E b))`, every gap `>= r_min/2`, and section 6 ("`J_n >= j_*` not shown; `j_*` must see `L`"). |
| [CORE-c1-drift.md](CORE-c1-drift.md) | **read in full.** The judge's synthesis, section 4.3 (polar band), section 4.5 (the unchecked J sketch), section 6 (the proposed c1-b7). |
| [c2-m1-c2-two-dimensional-invariant-subsystems.md](c2-m1-c2-two-dimensional-invariant-subsystems.md) | **read** (header, sections 4, 5, 6). The cone inequality and `Theta = 0` are its section 6; the family is its case (iii). |
| [b4-m1-margin-positive-10-polar-interface.md](b4-m1-margin-positive-10-polar-interface.md), [b4-m1-margin-a10-isosceles-threshold-and-circle.md](b4-m1-margin-a10-isosceles-threshold-and-circle.md) | **read in full.** The sibling interfaces; their r6 sketch is sharpened here and their band citation is replaced by a proof. |
| [b4-m1-margin-a1-turn-sandwich-jacobi-split.md](b4-m1-margin-a1-turn-sandwich-jacobi-split.md), [b4-m1-margin-a2-margin-iff-bounded-diameter.md](b4-m1-margin-a2-margin-iff-bounded-diameter.md) | **read** (headers, definitions). The turn/launch reading and the `J` definition. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/B-NONH-AUDIT.md` (section 6), `leaves/ROUND2.md` (part) | **read.** Node M1, the margin-diameter remark, the residual index. |
| Hu et al. (JEMS 2023), the 2026 twist paper | **quoted only**, through c1-b4 section 5. Nothing rests on them. |
| GMPS (arXiv:2207.14351), FHL, Herman, Moser | **not read.** Quoted through the leaves above; nothing here rests on them. |
| Notes 183, 184 (the polar band `Z_delta`) | **not read.** Their identification with `{Theta <= delta^2}` is not used; only the proved membership `Theta = 0` is (D5, D6). |
| Kepler's laws, the vis-viva relation `E_b = -1/(2a)`, `p = h^2/kappa_pair`, `q = p/(1+e)`, the Hill-region argument | textbook; derived or recalled here, not quoted. |

No float is used in any claim. The only float figure (the b5 collar `Z_T`) is marked as evidence in
section 8.

## Joins made by reading (no program checks them)

1. **J0 (invariance and Lz).** The symmetric locus is flow invariant and `Lz` is conserved: the
   rotation by `pi` about the axis maps solutions to solutions and fixes the start, so by uniqueness
   it fixes the solution (c1-b1 section 2). `Lz` is conserved by the full problem. Hand.
2. **J1 (continuation).** In regime A the reduced flow is complete because the level set is compact
   (c1-b4 Theorem A(ii), D1). Hand.
3. **J2 (dictionary).** The unit dictionary to c1-b1 and c1-b2 (section 4). Hand.
4. **J3 (turn and launch).** "Turn" is a far-body apocentre (`R' = 0`, `R'' <= 0`); "launch" is an
   outward crossing `R = S`. `R = |zeta|`, the far-body distance to the pair centre. At a turn
   `p_z = 0`, so `E = H_b - 2 alpha/rho`, i.e. `u = 2 alpha/rho` (the turn relation, used in D2).
   Read from c1-b4 section 0 and b4-m1-margin-a2 J-def.
5. **J4 (textbook Kepler).** `E_b = -1/(2a)` (vis-viva), `p = h^2/kappa_pair`, `q = p/(1 + e)`,
   `Q = a(1 + e)`, `h^2 = kappa_pair a (1 - e^2)`. Textbook; the identity they give is checked (C1).
6. **J5 (continuity).** A far-body apocentre at height `Rmax > S` is followed by a decreasing `zeta`
   that crosses `S`; so a launch exists (section 8, D3/D4). Hand, continuity of `zeta`.
7. **J-(d2) (contrapositive of the negative half).** An invariant circle whose saturation reaches
   `|zeta| >= S` with `3 r^2 < S^2` at a crossing gives M1 orbits: the flow on the swept torus is
   quasi-periodic, so it returns to the deep region infinitely often (section 5.1). Hand.

## 0. Setting

Units of c1-b4 (J2). `G = 1`, `m1 = m2 = 1`, `m3 = alpha > 0`, `varpi = Lz > 0`, `E < 0`,
`kappa = varpi^2 |E|`, `c = 1 + 4 alpha`, `mu = 2 alpha/(2 + alpha)`. Bodies 1, 2 at `(+-x, +-y, h)`,
body 3 at `(0, 0, z3)`; `zeta = z3 - h`, `r = |(x, y)|`, `rho^2 = r^2 + zeta^2`. The reduced
Hamiltonian and the pair energy are

    H   = p_r^2/4 + varpi^2/(4 r^2) + p_z^2/(2 mu) - 1/(2 r) - 2 alpha/rho = E,
    H_b = p_r^2/4 + varpi^2/(4 r^2) - 1/(2 r),          u = H_b - E.

The pair separation is `2 r`; the gaps are `(2 r, rho, rho)`. **Regime A** is `kappa > 1/4`, i.e.
`E < E* := -1/(4 varpi^2)`; put `delta_E = E* - E > 0`. The far-body distance is `R = |zeta|`, and
`rho >= |zeta|` always. The pair's Kepler coupling is `kappa_pair = G(m1 + m2) = 2`.

## 1. The pair spin and `h = 2 varpi` (part b, first half)

Bodies 1 and 2 are at `(x, y, h)` and `(-x, -y, h)` with velocities `(vx, vy, vz)` and
`(-vx, -vy, vz)`; body 3 is on the axis, so it carries no `z` angular momentum. Hence

    Lz = (x vy - y vx) + ((-x)(-vy) - (-y)(-vx)) = 2 (x vy - y vx) = varpi.

The pair's relative position is `2(x, y, 0)` and relative velocity `2(vx, vy, 0)`, so its relative
specific angular momentum is `h = (2x)(2vy) - (2y)(2vx) = 4 (x vy - y vx) = 2 Lz = 2 varpi`
(program `A1`), conserved because `Lz` is (J0). In c1-b2's convention the pair spin is
`(m/2)|r12 x v12| = h/2 = varpi = Lz`, so **c1-b2's `L` is `varpi` and `h = 2 varpi`**. The
osculating semi-latus rectum of the pair is `p = h^2/kappa_pair = 2 varpi^2`.

## 2. The energy floor and the turn margin (part a)

Complete the square in `H_b`:

    H_b + 1/(4 varpi^2) = p_r^2/4 + (varpi/(2 r) - 1/(2 varpi))^2 >= 0.

(Program `A2`, an identity; `A3`, the floor.) So `H_b >= -1/(4 varpi^2) = E*` at **every** state,
hence at every turn. Then

    u = H_b - E >= E* - E = delta_E > 0,     u_* = E* - E = (4 kappa - 1)/(4 varpi^2)

(program `A4`, `A4b`). This is c1-b4 Theorem A(i): the turn margin is one inequality from the two
integrals, uniform in the trip index, with no KAM and no sum of per-trip losses. Its threshold is
`kappa = 1/4`, where `u_* = 0`. **This proves part (a).**

## 3. The Hill floor and the gaps (part b, second half)

Since `rho >= r`, we have `-2 alpha/rho >= -2 alpha/r`, so with `c = 1 + 4 alpha`,

    E = H_b + p_z^2/(2 mu) - 2 alpha/rho >= varpi^2/(4 r^2) - (1/2 + 2 alpha)/r
      = varpi^2/(4 r^2) - (c/2)/r.

Multiplying by `r^2 > 0`, the **Hill quadratic** `q(r) = E r^2 + (c/2) r - varpi^2/4` is `>= 0`
(program `B1`). Write `A = c/2`, `B = varpi^2/4`; `q(0) = -B < 0`, and for `E < 0` with a nonempty
level set (`kappa < c^2/4`) the set `{q >= 0}` is `[r_-, r_+]` with two positive roots. The smaller
root is

    r_floor = 2B/(A + sqrt(A^2 + 4 E B)) = varpi^2/(c + sqrt(c^2 - 4 kappa)),

which solves `q = 0` (program `B2`). Hence `r >= r_floor` for all time. The pair separation floor
is `r_min := 2 r_floor`, and since `rho >= r >= r_floor = r_min/2` and `2 r >= r_min`, **every gap
is `>= r_min/2`** (program `B3` at the exact instance, section 7).

**Dictionary to c1-b1 and c1-b2 (J2).** c1-b1's `alpha` is `m/M = 1/alpha`, so its `A = 1 + 4/alpha`
is our `c`; its `H~` is twice our `H`, so its `h = H~ = 2 E`; its `varpi^2` equals ours. Its
Proposition 6.1 floor is then `varpi^2/(c + sqrt(c^2 + 2 h varpi^2)) = varpi^2/(c + sqrt(c^2 - 4
kappa)) = r_floor`. c1-b2's `a = m^2(1 + 4/alpha)` with its `alpha = m/M = 1/alpha` is `c`, its
`b = L^2/m = varpi^2`, and its floor is `2 varpi^2/(c + sqrt(c^2 + 4 E varpi^2)) = 2 r_floor =
r_min`, with every gap `>= r_min/2`. So the three leaves state the same floor in three
normalisations (program `B4`). **This proves part (b).**

## 4. The launch margin `J` (part c)

At a launch through `R = S` the far-body height is `|zeta| = S`, so `rho = sqrt(r^2 + S^2) >= S`
and

    H_b = E - p_z^2/(2 mu) + 2 alpha/rho <= E + 2 alpha/S = -(e_abs - 2 alpha/S),   e_abs = |E|.

(Program `C2`.) The pair is bound when `H_b < 0`, i.e. `S > 2 alpha/|E|`. **Assume this** (it is the
hypothesis that the pair is bound at the launch; the lemma's `varpi^2 > d` alone does not give it).
The pair's semi-major axis is `a_rel = -1/(2 H_b)` (vis-viva, `E_pair = H_b = -1/(2 a_rel)`), so

    a_rel <= a_hi := 1/(2 (e_abs - 2 alpha/S)).

(Program `C3`.) This is sharper than the `a_hi = 1/(e_abs - 2 alpha/S)` of CORE-c1 section 4.5 by a
factor 2; the section 4.5 sketch dropped the `1/2` in `a = -1/(2 H_b)`.

With `h = 2 varpi`, `p = 2 varpi^2`, and `q = p/(1 + e) >= p/2 = varpi^2` for any `e <= 1`
(program `C4`), the osculating Kepler integral is

    J = (kappa_pair/a_rel)(q - d)(Q - d) = h^2 - 2 kappa_pair d + kappa_pair d^2/a_rel,

with `Q = a_rel(1 + e)` (program `C1`). If `varpi^2 > d` then `q > d` and `Q >= q > d`, so both
factors exceed `varpi^2 - d > 0`, and with `a_rel <= a_hi`,

    J_n >= (kappa_pair/a_hi)(varpi^2 - d)^2 = (2/a_hi)(varpi^2 - d)^2 =: j_* > 0

at every launch (program `C5`, `C6`). **No eccentricity floor is used**: only `e <= 1`, which a
bound pair satisfies. The bound is the worst case `e -> 1`; an actual eccentric pair has
`q > varpi^2` and a larger `J`. **This proves part (c).**

**Reconciliation with c1-b2 (r6).** c1-b2 section 6 states that `J_n >= j_*` is only reduced, and
that `j_*` cannot be a function of masses, `d` and `E` alone but must see `L`. Here `j_*` is a
function of `varpi = L` (through `varpi^2 - d`), of `d`, and of `E`, `alpha`, `S` (through `a_hi`).
The threshold `varpi^2 > d` is exactly the extra data c1-b2 said `j_*` must see; c1-b2's own
sharpness (its section 7) shows `(E, L)` alone cannot force `j_* > 0` below that threshold. This
closes c1-b2's "J not shown" for regime A, conditionally on M1 membership and on `S > 2 alpha/|E|`.

## 5. Compactness, and the M1-membership half (part d)

**Compactness (exact, D1).** In regime A, `u = H_b - E >= delta_E > 0`. From
`E = H_b + p_z^2/(2 mu) - 2 alpha/rho`, we get `2 alpha/rho = H_b - E + p_z^2/(2 mu) >= delta_E`,
hence `rho <= 2 alpha/delta_E` and `|zeta| <= 2 alpha/delta_E`. So the level set is compact and
every orbit is bounded (c1-b4 Theorem A(ii)). If `2 alpha/delta_E < S` there is no crossing of
`R = S` at all, so no M1 through that `S`.

**The launch necessity (D2).** At a turn `p_z = 0`, so `u = 2 alpha/rho` (J3). If the turn height
reaches `|zeta| >= S`, then `rho >= |zeta| >= S`, so `u = 2 alpha/rho <= 2 alpha/S`; with
`u >= delta_E` this forces

    delta_E <= 2 alpha/S.

So a family orbit can launch through `R = S` only if `E* - E` is at most `2 alpha/S`: **M1 lives in
a thin shell `0 < delta_E <= 2 alpha/S` near `E*`.** This is a proved exclusion on the open set
`delta_E > 2 alpha/S`.

**The deep turn (D3, D4, corrected).** At the circular pair (`p_r = 0`, `r = varpi^2`) a far-body
turn (`p_z = 0`) has `H_b = -1/(4 varpi^2) = E*`, so `H = E* - 2 alpha/rho`; the level `H = E`
forces `rho = 2 alpha/delta_E`. Since `rho^2 = r^2 + zeta^2` and `r = varpi^2`, the turn **height**
is `|zeta| = sqrt((2 alpha/delta_E)^2 - varpi^4)`, which is **strictly below** `2 alpha/delta_E`,
and the turn exists only when `2 alpha/delta_E >= varpi^2` (i.e. `delta_E <= 2 alpha/varpi^2`)
(program `D3`). More generally, at every turn `u = 2 alpha/rho` and `|zeta| <= rho <= 2
alpha/delta_E`, with equality only in the collision limit `r = 0` (program `D4`). So `delta_E <=
2 alpha/S` is **necessary** (D2) but **not sufficient** for a launch: a turn reaches height `S` only
when `(2 alpha/delta_E)^2 - r^2 >= S^2` for the pair radius `r` at the turn. (An earlier draft set
the turn height equal to `2 alpha/delta_E` by dropping the `r^2` term of `rho^2 = r^2 + zeta^2`;
that is the error corrected here.) So the deep region is nonempty only under the sharper condition
above; when it is, continuity (J5) gives a launch, but M1 still needs **infinitely many** such
launches with the pair `{1,2}` — a recurrence statement, not a compactness statement.

**The family is polar (D5, D6): the reduction is read, the algebra is checked.** In the family the
pair spin axis is the `z` axis and the third body moves on it, so the outer relative motion is
radial along `z` and its osculating angular momentum vanishes; taking the degenerate outer orbit in
the polar limit gives `N_z = 0`. Then
`Theta = (1 - e^2)(jhat.N)^2 = (1 - e^2) N_z^2 = 0 <= delta^2` for every `delta > 0` (program
`D5`). The `N_z = 0` step is a **reading** of the geometry, not an algebraic consequence, and it is
where "polar" enters; the cone inequality behind it is c2-m1-c2 section 6,
`(jhat.N)^2 <= 1 - (jhat.Rhat)^2`, restated with its algebra checked here (program `D6`). So the
whole family lies in the polar band `Z_delta`. This is CORE-c1 section 4.3 and c1-b1 section 8, with
the reduction made explicit.

### 5.1 The obstruction: neither disjunct of (d) is decidable outside H

Part (d) asks for **either** (d1) an exhibited rational regime-A M1 start, **or** (d2) a proof that
no invariant circle makes the positive side nonvacuous. Both are about M1 membership, and both are
H's domain:

- **(d1) is a recurrence statement.** M1 needs infinitely many launches through `R = S` with the
  pair `{1,2}`. By J1 and c1-b4 Theorem A(iii) the return map `P` of the family is a global
  area-preserving diffeomorphism of the disc `D`, and M1 for a start `x` is: the `P`-orbit visits,
  infinitely often, the open set of section states whose next excursion reaches height `>= S` and
  crosses with `3 r^2 < S^2`. This is a recurrence/trapping property of an area-preserving disc
  map. The siblings a4 and a6 (no open certificate on M1; no robust enclosure for a forever-returning
  orbit) show that no open or finite-enclosure certificate can decide it; the H machinery (an
  invariant circle or barrier, H4/H43) is what would. This is c1-b7, and the H fleet owns it.
- **(d2) is not implied by the integrals.** (d2) is a *no-such-circle* statement: it says no
  invariant circle of `P` has a saturation reaching `|zeta| >= S` with `r < S/sqrt 3` at the
  crossing. I prove the contrapositive direction as a hand join: an invariant circle whose
  saturation reaches height `>= S` (with `3 r^2 < S^2` at a crossing) gives M1 orbits, because the
  flow on the swept torus is quasi-periodic, so it returns to the deep region infinitely often and
  crosses `R = S` each time with the pair `{1,2}`. The integrals alone cannot give (d2): compactness
  (D1) bounds only the diameter, and a deep turn is not excluded by it (D3). So
  (d2) too needs H's circle theory; it is not a consequence of `D1` or `D7`. The only circle route
  ruled out here is the near-Euler collar (`D7`: an orbit with `|zeta| <= Z_T < S` never launches;
  the b4/b5 float collar has `Z_T = 4/5 < 12 = S_0`, evidence only), and that is aimed at non-M1
  orbits (CORE-c1 section 4.4).

**The H interface, exact.** Outside H, the following is available without proof: the polarity
membership `Theta = 0` (D5, D6) and the regime-A floors `u_*`, `j_*` **conditional on M1
membership** (sections 2 to 4). H must supply either

> **H-obligation (d1).** A rational `(alpha, varpi, E, d)` with `kappa > 1/4`, `varpi^2 > d` and
> `delta_E` small enough that a turn reaches height `S_0` (i.e. `(2 alpha/delta_E)^2 - r^2 >=
> S_0^2` for the pair radius `r` at the turn; the weaker `delta_E <= 2 alpha/S_0` is only
> necessary, D2), and a rational family start `x`, such that the `P`-orbit of `x` crosses
> `R = S_0` infinitely often with the pair `{1,2}`. Then `x` is in M1 with `u_n >= u_*` and
> `J_n >= j_*` for all `n` (sections 2 to 4).

or

> **H-obligation (d2).** A proof that no invariant circle of `P` in `D` has a saturation reaching
> `|zeta| >= S_0` with `3 r^2 < S_0^2` at a crossing. Then the circle route to a positive instance
> is empty.

Neither is decided here. **Part (d) is not closed; `strict_closed = false`.**

## 6. An exact instance

`alpha = 1`, `varpi^2 = 4`, `E = -1`, `S = 21/10`, `d = 1`. Then `c = 5`, `kappa = 4` lies in
`(1/4, c^2/4) = (1/4, 25/4)`, `delta_E = 15/16`, and `2 alpha/delta_E = 32/15 < varpi^2 = 4`, so the
circular-pair deep turn does not exist here. The Hill discriminant is `c^2 - 4 kappa = 9`, so
`r_floor = varpi^2/(c + 3) = 4/8 = 1/2`, the pair separation floor is `r_min = 1`, and every gap
`>= 1/2`. Also `a_hi = 1/(2(1 - 2/(21/10))) = 21/2`, `p = 2 varpi^2 = 8 <= a_hi`, and
`j_* = (2/a_hi)(varpi^2 - d)^2 = (4/21)(3)^2 = 12/7 > 0`. (Program `B3`, `B4`, `C6`.) This is a
concrete regime-A parameter point at which the **margins** are exact and positive. Its turn height
is below `2 alpha/delta_E = 32/15` and in fact below `S = 21/10` (a float grid scan of the level
set, evidence only, gives `max |zeta| ~ 1.03`), so this point has **no** launch through `R = S`. It
is **not** shown to be M1, so it does not settle r3.

## 7. What is proved, what is open, and the sorries

**Proved (all steps shown; the program checks the algebra).** `h = 2 varpi` and `Lz = varpi` (A1);
the pair-energy floor `H_b >= E*` (A2, A3); the turn margin `u_n >= u_* = E* - E` (A4, A4b); the
Hill quadratic, the root `r_floor`, the pair-separation floor `r_min`, and every gap `>= r_min/2`
(B1, B2, B3); the dictionary to c1-b1/c1-b2 (B4); the Kepler `J` factorisation (C1); the launch
energy bound and `a_hi` (C2, C3); `q >= varpi^2` and the floor `J_n >= j_* = (2/a_hi)(varpi^2 -
d)^2` with no eccentricity floor (C4, C5, C6); the compactness bound (D1); the launch necessity
`delta_E <= 2 alpha/S` (D2); the deep-turn height `|zeta| = sqrt((2 alpha/delta_E)^2 - varpi^4) <
2 alpha/delta_E`, existing iff `2 alpha/delta_E >= varpi^2` (D3); the turn-height bound `|zeta| <=
2 alpha/delta_E` (D4); the polar membership (D5, D6, from the reading `N_z = 0`); the
confined-orbit no-launch bound (D7).

**Named `sorry` (open; both H's obligation).**

- `S1_exists_a_rational_regime_A_M1_start` — **r3, open.** Existence of a rational regime-A start
  provably in M1 with the margins above. This is c1-b7.
- `S2_no_invariant_circle_makes_the_positive_side_nonvacuous` — **open, not implied by D1/D7.** The
  negative half of part (d) (section 5.1).

**Resolved since the first pass.** `S3` (band identity) is replaced by D5, D6 (the polar reading
with checked algebra); `S4` (cited c1-b4 statements) is removed — the margin half is re-derived
from the energy and angular-momentum integrals together with the setting and the textbook Kepler
relations, and those, with the polar reading, are the only imports left (joins J2 to J4, D5).

**Hand joins.** J0 (invariance, `Lz`), J1 (continuation/compactness), J2 (dictionary), J3
(turn/launch, the turn relation `u = 2 alpha/rho`), J4 (textbook Kepler), J5 (continuity), J-(d2)
(contrapositive of the negative half). None is checked by a program.

## 8. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m1-margin-a9-isosceles-regime-a-margins.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-a9-isosceles-regime-a-margins.chem.py
uv run ruff check three_bodies/leaves/b4-m1-margin-a9-isosceles-regime-a-margins.chem.py
uv run ruff format --check three_bodies/leaves/b4-m1-margin-a9-isosceles-regime-a-margins.chem.py
```

Exact result: the first prints the `@main` line and
`not finished (24 theorems; resting 2 on sorry, 13 on assumptions)`; exit 0. The second lists
exactly `S1_exists_a_rational_regime_A_M1_start` and
`S2_no_invariant_circle_makes_the_positive_side_nonvacuous`; exit 0. `ruff check` and
`ruff format --check` both pass. No float in any claim; the only float figure (`Z_T = 4/5`) is
marked evidence in D7. `ruff`/`pytest` on the whole tree and `--sorries` on `general_theorem.chem.py`
are the final judge's, as instructed. No other file was edited; nothing was committed.
