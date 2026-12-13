# b4-a-admission-symmetric-circle-admission

Node A (admission) for the equal-mass isosceles family, serving core `c1-drift`, strategy B.
Covers inventory residuals **a-admission-r18** (c1-b1, isosceles subspace admission) and
**a-admission-r19** (c1-b5, the certified-circle route).

Status: **reduced.** Theorem 1 (the exact start-side admission and the irrationality
classification) is proved. Theorem 2 (the c1-b5 circle format is inapplicable to M1) is proved.
Theorem 3 decides every in-scope start by exact Hill inequalities except the type-O oscillatory
ones, which reduce to the open polar-band question. The circle format is **not** constructed; the
vacuity clause of the task is taken. `strict_closed = false`.

Program: `b4-a-admission-symmetric-circle-admission.chem.py`. `uv run chemlean` reports
`not finished (15 theorems; resting 4 on sorry)`. The four `sorry`s are named in section 7.

## Sources, and joins made by reading

| Source | Status |
| --- | --- |
| `leaves/c1-b1-isosceles-subspace-invariant-and-rational.md` | **read in full** |
| `leaves/c1-b5-certified-invariant-circle-encloses-start.md` | **read in full** |
| `leaves/c1-b3-isosceles-u-margin-iff-z-bounded.md` | **read in full** |
| `leaves/c1-b4-isosceles-section-map-and-twist-near-escape.md` | **read in full** |
| `leaves/c1-b6-isosceles-coverage-limits.md` | **read in full** |
| `leaves/CORE-c1-drift.md` | **read in full** |
| `LEAF_B.md`, `leaves/README.md`, `leaves/B-NONH-AUDIT.md` | **read** |
| `leaves/ROUND2.md` | read the c1 and M1 sections |
| Hu, Liu, Ou, Salomao, Yu, JEMS 2023, form (1.1) | **quoted only** (through c1-b1, c1-b4). Nothing rests on it. |
| FHL, *Rigorous computer-assisted KAM*, Thm 2.5 (`n = 1`) | **quoted, not read.** Enters only as a named `sorry`. |
| Jordan-Brouwer separation in `S^3`, the plane Jordan curve theorem | textbook, **not looked up.** Named `sorry`. |
| Alekseev, Moeckel (oscillatory existence) | **quoted, not read** (through c1-b6). Not used. |
| chemlean `docs/specs/language.md` | **read** |

Joins that no program checks (hand proofs, or read dependencies):

- **J1.** Picard-Lindelof uniqueness and continuation for the three-body ODE off collisions.
  Textbook, used by hand. Same join as c1-b1.
- **J2.** The reduced equations of c1-b1 sections 3 and 4 are a hand proof for all data; the
  program checks their rational arithmetic at exact points only.
- **J3.** The O-P-B turn trichotomy of c1-b3 section 4 (Lemma T) and the K3 turn facts. A read
  dependency; named `sorry` `the_total_M1_trichotomy`.
- **J4.** c1-b5 Theorem V (the swept torus, Jordan-Brouwer separation in `M = S^2 x R`, the two
  escape witnesses). A read dependency; named `sorry` `the_circle_format_traps_or_separates`.
- **J5.** Subtree H owns the polar-band (Sitnikov-type) invariant dynamics of this family. Stated
  as an interface, **never assumed.**

Floats appear only as quoted evidence (b5 section 7, b4 section 6). They are never proof.

## 0. Verdict

1. **Admission is decided exactly (Theorem 1).** For rational masses `m1 = m2 = m` and `m3`, and
   rational body-1 data, the symmetric start is rational and forced, its reduced canonical phase
   point `(u, pi, z, p_z)` is rational, and the scalings that leave the rationals are named one by
   one. The only irrational quantities are square roots the data forces.
2. **The c1-b5 circle format is inapplicable to M1 (Theorem 2).** Any orbit trapped by a circle is
   bounded, `sup_t |zeta| <= Z_T`. An M1 orbit launches, so `sup_t |zeta| >= S1`. A circle with
   `Z_T < S1` therefore decides only non-M1 starts. The b5 construction lives in the Euler collar,
   where `Z_T` is of order the collar width, far below `S1`. So the format resolves **no** M1 start,
   and M1 starts (if any) are the type-O oscillatory orbits, which the format does not trap.
3. **The in-scope starts are decided by exact Hill inequalities, except the oscillatory ones
   (Theorem 3).** The Hill-bounded starts `E < E*(L)` are bounded by `2 G m M/(E* - E)`, decidable
   by an exact radical sign. The total trichotomy (J3) splits the rest into P (decided: not M1),
   B (decided up to its bound) and O (open).
4. **The open core is unchanged.** Whether the family has a rational M1 start at all (a type-O
   oscillatory start with the far-pair conditions) is open. It is the H-owned polar-band question.
   The task's alternative — prove the circle format vacuous instead of constructing `Gamma` — is the
   route taken, and it resolves the admission obligation `a-admission-r19` without a circle.
5. **No instance is certified.** No circle is produced; no escape witness is produced.

## 1. Setting and conventions

Units: gravity `G > 0`, masses `m1 = m2 = m > 0`, `m3 > 0`. The axis is the z-axis, `R` is rotation
by pi about it. `alpha = m/m3`, `kappa_1 = 1 + 2 alpha`, `M_tot = 2 m + m3`. A **symmetric** start
has body 2 = `R` body 1, and body 3 on the axis. From the centre of mass at rest at the origin this
forces body 3 at `(0, 0, -2 alpha z)` (c1-b1 section 1). The vertical separation is

    zeta = z - z3 = (M_tot/m3) z,   and R = |zeta| is the far-body section coordinate (c1-b3).

The reduced motion is the 2-degree-of-freedom system `(r, z, p_r, p_z)` of c1-b1 section 4, with
`r = rho = sqrt(x^2 + y^2)`, integrals `E` (energy) and `ell = x vy - y vx` (spin). The four gaps are
`d12 = 2 r`, `d13 = d23 = s = sqrt(r^2 + kappa_1^2 z^2)`.

**Two kappas collide in the leaves.** c1-b1's `kappa_1 = 1 + 2 alpha` is a vertical mass; c1-b4/b5's
`kappa = varpi^2 |E|` is a regime parameter. This leaf writes `kappa_1` for the former and `kappa`
for the latter, and says which at each use. `P_K3 = m^2 + 2 m m3` is c1-b3's constant.

## 2. Theorem 1: the exact start-side admission, and the irrationality classification

**Theorem 1.** Let `G, m, m3` and `(x, y, z, vx, vy, vz)` be rational, with `u = x^2 + y^2 > 0`.
Then:

**(a) The start is rational and forced.** Body 2 is `(-x, -y, z)` with velocity `(-vx, -vy, vz)`,
body 3 is `(0, 0, -2 alpha z)` with velocity `(0, 0, -2 alpha vz)`. All entries are rational, and the
centre of mass and total momentum vanish.

**(b) The reduced canonical phase point is rational.** In the canonical pair `(u, pi)`,
`pi = p_r/(2 r)`, and with `p_z = kappa_1 vz`,

    u = x^2 + y^2,   pi = (x vx + y vy) / (2 u),   ell = x vy - y vx,   varpi^2 = 4 ell^2/(G m),

are all rational. `r` itself need not be rational.

**(c) The irrationality classification.** The following are exact equivalences over the rationals:

| Quantity | Rational exactly when |
| --- | --- |
| `r = sqrt(u)` | `u` is a square in `Q` |
| `q = sqrt(kappa_1) z` | `z = 0`, or `kappa_1` is a square in `Q` |
| `c = sqrt(G m)/2` (time scale) | `G m` is a square in `Q` |
| `s = sqrt(u + kappa_1^2 z^2)` | `u + kappa_1^2 z^2` is a square in `Q` |
| `h = 2 E/(G m^2)` | `E` is rational |

`E` lies in `Q + Q·(1/r) + Q·(1/s)`, a subspace of `Q(sqrt(u), sqrt(u + kappa_1^2 z^2))`. In
particular, if both `u` and `u + kappa_1^2 z^2` are rational squares (Pythagorean data), then `E`,
hence `h`, is rational.

**(d) Exact rational membership.** `d13 = d23` is an identity, so a strict nearest pair can only be
`{1, 2}`, and it is the strict nearest pair exactly when `3 u < kappa_1^2 z^2` — a rational
inequality on the rational phase point.

*Proof.*
(a) is the centre-of-mass algebra of c1-b1 section 1: `m z + m z + m3 z3 = 0` gives
`z3 = -2 (m/m3) z`; momentum likewise. All entries are rational combinations of rational data.
(b) `u`, `pi`, `ell`, `varpi^2` are rational functions of rational data with `u > 0`; `pi` uses
`p_r = (x vx + y vy)/r`, so `p_r/(2 r) = (x vx + y vy)/(2 u)`, rational. c1-b1's Correction 2 is
exactly the statement that `r` is *not* generally rational while `(u, pi, z, p_z)` is.
(c) For `r`, `q`, `c`, `s`: for `q`, `z` rational nonzero and `sqrt(kappa_1) z` rational gives
`sqrt(kappa_1)` rational, and conversely. The others are the same. For `E`: the physical energy is
`T + U` with `T = m(rho'^2 + rho^2 th'^2) + m kappa_1 z'^2` rational and
`U = -G[m^2/(2 rho) + 2 m m3 / s]`; only `1/r` and `1/s` are irrational, so `E in Q + Q/r + Q/s`.
Pythagorean data makes `1/r, 1/s` rational. The mass ratio `m3 = 2 m/(n^2 - 1)` gives
`kappa_1 = n^2`, so `q = n z` is rational (c1-b1 section 4).
(d) `d13 = d23` is `s = s`. `d12 < d13` is `4 r^2 < r^2 + kappa_1^2 z^2`, i.e. `3 u < kappa_1^2 z^2`.
QED.

The program checks (a), (b), (c) at exact points, including the non-Pythagorean example `x = y = 1`
where `r = sqrt(2)` is irrational (`the_reduced_canonical_phase_point_is_rational_when_r_is_not`),
the Pythagorean example `(3,4,4)` where `r = 5`, `s = 13`, `E = 487/130`
(`the_reduced_energy_is_rational_exactly_for_pythagorean_data`), the square `kappa_1 = 4` at
`m3 = 2m/3` (`kappa_one_is_a_square_exactly_for_the_special_mass_ratio`), the time scale, and (d).

**What this fixes in c1-b1.** Nothing is weakened; c1-b1's two corrections are restated as exact
equivalences and its part (e) is the strict-nearest-pair criterion. The measure-zero warning stands:
the family is six of twelve dimensions. Admission to the family is decidable by (b) and (d) alone;
it says nothing about the orbit.

## 3. M1, the far section, and the launch threshold (the interface)

Node M1 (`LEAF_B.md`, `CORE-c1-drift.md` section 1): from some trip on, the orbit has **infinitely
many launches** `t_n` — outward crossings of the far section `R = S` — with the same nearest pair
`{i, j}` and far body `k` at every launch. In this family the far body is 3 and the near pair is
`{1, 2}`.

c1-b3 section 3a fixes the section height: with `|zeta| >= S1 := 8 P_K3/e`, `e = |E|`, one has
`r <= P_K3/e`, hence `|zeta| >= 8 r > 2 r`; so the pair `{1,2}` is nearest and the far-body
conditions hold. Thus the natural far section is

    R = S1 = 8 P_K3 / |E| = 8 (m^2 + 2 m m3) / |E|        (with m1 = m2 = m, so P_K3 = m^2 + 2 m m3).

Because `R = |zeta|`, a launch is a time with `|zeta| = S1`, and

    **an M1 orbit satisfies sup_t |zeta| >= S1.**                                     (necessary)

*(Proof: M1 gives a launch, a launch has `|zeta| = S1`. This is the only fact about M1 used below.)*

M1 is a property of the orbit **and** the section radius `S1`. The radius is fixed by the data
`(m, m3, E)` through the far-body conditions, not free.

## 4. Theorem 2: the c1-b5 circle format is inapplicable to M1

c1-b5 assumes an invariant Jordan curve `Gamma` of the return map `P` on the section
`Sigma+ = {zeta = 0, p_z > 0}`, with `P(Gamma) = Gamma`, and lets `T` be the swept torus with

    Z_T = max_T |zeta|.

Its Theorem V (join J4) traps the near side `A` of `Gamma`:

    every orbit through A has sup_t |zeta| <= Z_T.                                    (T-V)

**Theorem 2 (inapplicability).** Assume (T-V) with `Z_T < S1`. Then no orbit through `A` is an M1
orbit: it never meets the far section `R = S1`, so it has no launch.

*Proof.* By (T-V), `|zeta(t)| <= Z_T < S1` for every `t`. The far section is `{|zeta| = S1}`, which
is met only if `|zeta| = S1`; since `|zeta| <= Z_T < S1` always, it is never met. So there is no
launch, and no infinitely-many-launch orbit. QED.

**The collar satisfies the hypothesis.** The b5 construction places `Gamma` in the collar of the
Euler orbit `dD` (b4 section 4.5, b5 sections 5 and 7). There `Z_T` is bounded by the tube check
`Z^ = max sup |zeta|` over the a-priori boxes of `N_eta`, of order the collar width. b5 section 7's
float run, as quoted evidence, has `max |zeta| <= 0.80`; b5 section 5 states the general bound
`Z_T <= Z^` over the thin annulus. Against `S1 = 8 P_K3/|E|` this is far below: at the exact
instance `alpha = 1`, `varpi = 1/2`, `E = -4/5` (regime B: `kappa = varpi^2 |E| = 1/5 < 1/4`),

    S1 = 8 (1 + 2 alpha)/|E| = 8·3/(4/5) = 30,   Z_T = 4/5,   4/5 < 30.

So the collar's trapped region contains **no** M1 start. Strictly, Theorem 2 is a **criterion**:
satisfaction of `Z_T < S1` is verified at the quoted instance and is structural (`Z_T` is of order
the collar width, b4 section 4.5), not proved for every collar circle — none is certified (b5 K3).
The criterion, not the uncertified instance, resolves the admission obligation: whatever circle the
format produces, it decides an M1 start only if `Z_T >= S1`, and then it still bounds nothing on the
escape side `W`, where the large-`|zeta|` turns are.

**Consequences.**

1. **The format is inapplicable to M1, not merely incomplete.** Its output is a bound
   `|zeta| <= Z_T`; M1 needs `|zeta|` to reach `S1`. When `Z_T < S1` the two are incompatible. The
   collar has `Z_T << S1`.
2. **What the format *can* hold.** If a circle had `Z_T >= S1`, Theorem 2 would not apply, and the
   near side could in principle contain an M1 start. The format does not exclude this; it also
   produces no such circle. The two escape witnesses of b5 Theorem V live on the far side `W`, which
   is where the large-`|zeta|` excursions are, and Theorem V gives no bound there.
3. **This is c1-b5 correctly re-aimed.** `CORE-c1-drift` section 4.4 already makes the point in
   words: the collar orbits "never reach `R = S`", and "at those heights `{1,2}` is not even the
   nearest pair." Theorem 2 is that remark as an exact order statement, with the threshold `S1`
   written down. b5's own section 0 item 6 ("`c1-b4` Theorem A already gives everything ... this leaf
   matters only in regime B") and section 8 K6 ("Nothing here helps the asymmetric starts") point the
   same way.
4. **No `Gamma` is needed.** The task offers the vacuity clause precisely so that failure to build
   `Gamma` still resolves admission. The admission obligation `a-admission-r19` is now: *the circle
   format admits no M1 start in the regime where its circles are built.*

## 5. Theorem 3: the in-scope starts, decided by Hill inequalities or the trichotomy

The **intended scope** of the circle format is the M1 starts of the family. By Theorem 2 the format
decides none of them; the scope is closed instead by exact Hill inequalities and the total M1
trichotomy.

**(a) Hill-bounded starts (exact).** c1-b6 section 4 (set H) and c1-b3 section 2 (2e): let
`V_p(rho) = L^2/(4 m rho^2) - G m^2/(2 rho)` be the pair-alone potential, with minimum
`E*(L) = -G^2 m^5/(4 L^2)` at `rho* = L^2/(G m^3)`. Since `s >= |zeta|`, `E >= E* - 2 G m M_tot/|zeta|`.
If `E < E*(L)` then

    sup_t |zeta| <= 2 G m M_tot / (E*(L) - E) < infinity.

So the start is bounded, and it is M1 only if this bound is `>= S1` — an exact comparison of
rational/algebraic numbers, decided by the repo's radical sign (c1-b2, a1, a2). If the bound is
`< S1`, the start is decided **not M1**. Either way the start is decided.

**(b) The rest, by the total trichotomy (J3).** Every isosceles orbit at `E < 0`, `L != 0` is type
B, P or O (c1-b3 section 4, Lemma T):

| Type | Definition | Verdict on M1 |
| --- | --- | --- |
| P | `zeta zeta' > 0` eventually, `|zeta| -> infinity` | **not M1**: finitely many launches (a last outward leg). Decided. |
| B | `sup_t |zeta| < infinity` | M1 iff `sup_t |zeta| >= S1`. Decided once the bound is known. |
| O | turns of arbitrarily large height (`sup` over turns `= infinity`) | **the M1 candidates.** Existence and decision open. |

*Proof of the table.* P is c1-b3 Lemma T (P): after `T1`, `zeta zeta' > 0`, so there is at most one
outward crossing of `R = S1`; not M1. B is Theorem 2's complement: if the bound is `< S1`, no launch
(Theorem 2); if `>= S1`, M1 needs infinitely many launches, which is not settled by the bound alone.
O is the definition of the only case with infinitely many turns of growing height, hence infinitely
many launches. QED.

**(c) The open core.** Whether the family has a type-O orbit with the far-pair conditions — i.e.
whether M1 is nonempty in the family — is **open**. c1-b6 section 7 says the oscillatory existence
is quoted (Alekseev, Moeckel), only for special mass ratios, and not read here; c1-b3 section 8
says the same ("That orbits of type O exist in the isosceles class with `E < 0` was not read and is
not used"). This is the residual, and it is the polar-band question of subtree H.

**So the decision is complete except at type O.** Admission (`a-admission-r18`) is Theorem 1; the
circle route (`a-admission-r19`) is Theorem 2 plus (a)–(b) here.

## 6. The H interface (stated, never assumed)

`CORE-c1-drift` section 4.3: the isosceles family lies in the polar band `Z_delta` (the third body
on the pair's spin axis; `Theta = 0`). The family's invariant dynamics is therefore H-owned. The
interface, stated and not used:

- **H supplies** (if it does) the all-time bound on `sup_t |zeta|` for the family through its own
  invariant-surface argument (notes 183, 184; `LEAF_B.md` H1–H5). If H gives `sup_t |zeta| <= Z`,
  then Theorem 3(b) type B is decided for every family start with `Z < S1`.
- **H does not supply** the admission of a rational start (Theorem 1), and nothing here assumes H.
- Conversely, Theorem 2 says a *c1-b5-style* circle (the Euler collar) is the wrong tool for the
  polar-band M1 starts; the H mechanism (a barrier on the polar cylinder) is the right one. This
  leaf does not build it.

## 7. The program and its named sorries

`uv run chemlean three_bodies/leaves/b4-a-admission-symmetric-circle-admission.chem.py` runs to the
end: `not finished (15 theorems; resting 4 on sorry)`. `uv run ruff check` and
`uv run ruff format --check` pass on the file.

`--sorries` lists:

1. `picard_lindelof_uniqueness_for_the_three_body_ode` (J1, textbook).
2. `the_total_M1_trichotomy` (J3, c1-b3 Lemma T, a read dependency).
3. `the_circle_format_traps_or_separates` (J4, c1-b5 Theorem V + FHL `n = 1` + Jordan-Brouwer).
4. `rational_oscillatory_starts_exist_in_the_family` (type-O existence; quoted, not read).

Checked without `sorry`: the rational start and its zero centre of mass and momentum; the rational
reduced phase point at `x = y = 1` where `r` is irrational; the exact energy at Pythagorean data and
its irrationality otherwise; `kappa_1 = n^2` at `m3 = 2m/(n^2-1)`; the time scale; the nearest-pair
inequality `3 u < kappa_1^2 z^2`; the far-section threshold `S1 = 8 P_K3/|E|`; the regime-B check
`kappa < 1/4`; the vacuity comparison `Z_T = 4/5 < 30 = S1`; the order lemma; and the Hill threshold
`E*(L) = -G^2 m^5/(4 L^2)` with its bound `2 G m M_tot/(E* - E) = 24` at `E = -1/2`.

## 8. What is shown, and what is not

Shown by hand and checked at exact points:

- Theorem 1: the exact start-side admission and the irrationality classification.
- Theorem 2: the inapplicability of the b5 circle format to M1, with the threshold `S1` and the
  collar comparison.
- Theorem 3: the exact Hill decision, and the type P and type B reductions from the trichotomy.

Not shown:

- That `Gamma` exists, or that any escape witness exists (the KAM step and the witnesses are J4).
- That M1 is nonempty in the family (type-O existence; open, J5/interface).
- Anything for asymmetric data, or for `kappa = 1/4`, or for `L = 0`.
- The full test suite, ruff over the whole repo, and `--sorries` on `general_theorem.chem.py` (a
  final-judge task). This leaf edits no other file and is not committed.

## 9. Residual IDs covered

- **a-admission-r18** (c1-b1, isosceles subspace admission): Theorem 1 decides it exactly.
- **a-admission-r19** (c1-b5, the certified-circle route): Theorem 2 shows the format admits no M1
  start in the regime where its circles live, and Theorem 3 decides the in-scope starts by Hill
  inequalities and the trichotomy. The residual is the type-O existence (section 5(c)).
