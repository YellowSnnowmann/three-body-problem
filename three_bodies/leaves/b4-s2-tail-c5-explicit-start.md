# b4-s2-tail-c5-explicit-start: decide the explicit C5 rational start `x0`

Group **s2-tail** (S2 compact encounters and infinite tails). Covers inventory residual
**`s2-tail-r54`**. Program: `b4-s2-tail-c5-explicit-start.chem.py`
(`uv run chemlean` -> "not finished (9 theorems; resting 2 on sorry)"; `--sorries` lists the five
named steps of §9). This is the "concrete first target" of the Statement-P pivot of
`CORE-c5-s2tail.md` §5. It supersedes nothing; it composes with `c5-s2tail-C5-a`, `c5-s2tail-C4`,
`b4-s2-tail-b4-algebraic-statement-p-pivot` and `b4-s2-tail-b4-analytic-rational-anchored-tori`
(all read).

**Status: stuck (no decision). The lemma as posed is not decided by the certificate classes
available in the repo; §8 states the obstruction, and that statement is an argument, not a
theorem.** The lemma asks to do exactly one of two
things about the explicit rational start `x0`:

* **(refute P)** exhibit a validated analytic invariant certificate through `x0` (a non-semialgebraic
  torus), proving `x0 in R(1/2, 30)`; **or**
* **(support P)** find a certified time `t*` at which `x0` hits (gap `< 1/2`) or leaves
  (diameter `> 30`).

**Neither is executed. §8 sets out why the repo's certificate classes do not reach either branch as
they stand; that is the precise obstruction this attempt contributes, in place of a bare two-branch
reduction.** Two parts of it are on firm ground (Theorem A of the sibling leaf, read; class K empty
at `x0` by C4, conditional on C3\*); the rest — that no other exact anchor and no finite
witness exist — is supported by the float run, which is a guess. The verifiable new content of
*this* attempt is exact and structural:

1. **The inner pair `{0,1}` is EXACTLY a Kepler ellipse** (§3): specific energy `-61/81`, specific
   angular momentum `11/9`, eccentricity `1/243`, semi-major axis `243/244`, apsides quadratic with
   the **rational** roots `121/122` and `1`. So the unperturbed inner separation ranges over
   `[121/122, 1]` — this is the exact reason the float minimum gap is `0.9919` (`121/122 = 0.991803`).
   New.
2. **The total spin splits exactly, `L0 = n h_in + f h_out`** (§4), so the outer body's angular
   momentum is *determined* by the inner pair's. This identity is used to make the confinement proof
   airtight and is reusable by the fleet. New.
3. **The outer pair `{2,(01)}` is bound and nearly circular**, with rational enclosures of its
   elements (`eps_out in (-0.0766, -0.0759)`, `e_out^2 < 1/100`, `|Y| ~ 10.4`) (§5). New.
4. **A rigorous confinement on `[0, 1/5]`** by a two-scale bootstrap with
   exact rational constants; the only non-elementary input is local existence (§7). New, and it
   *uses* item 2, which the spin identity supplies.
5. **`x0` is off the classical families with no J2**, by an exact complex-linearity test (§2).
6. The **exact Jacobi energy split** (§6) and the **`Pi_1` obstruction** (§8, argued).

`P(x0)` — the single `Pi_1` statement "gap `>= 1/2` and diameter `<= 30` for all `t >= 0`" — remains
**open**. No float run is used as proof; the float run of `c5-s2tail-C5-a` §4 (to `t = 10^5`) is cited
as a guess only, and a float run re-done here to `t = 200` is a guess too (§7).

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `c5-s2tail-C5-a-...-off-the-families.md` (§4 the start `x0`, §5 the float run, §7 the residue) | **read in full.** The start, level, `P(x0)`, the float guess. Recomputed in §1. |
| `c5-s2tail-C4-...-force-a-classical-family.md` (class K, Theorem 1, Corollary 4, §6) | **read in full.** Class-K certificates decide exactly the homographic starts (under C3\*). |
| `CORE-c5-s2tail.md` (§2 C, §4 the verdict, §5 the pivot, §6 open items) | **read in full.** The pivot and this target. |
| `b4-s2-tail-b4-analytic-rational-anchored-tori.md` (all) | **read in full.** The certificate class; its Theorem A (reversibility anchors no non-collinear start with distinct masses). |
| `b4-s2-tail-b4-algebraic-statement-p-pivot.md` (all) | **read.** `Dec_K <=> P`, `Cert_K = R ∩ H`. The interface this leaf feeds. |
| `s2-tail-sufficient-invariant.md` (Propositions 6, 7) | **read (round 1, via the pivot leaf).** `R(d, S1)` closed, compact, forward invariant. |
| `r2-g3-s2-tail-floor-invariant.md`, `LEAF_B.md`, `leaves/README.md`, `leaves/ROUND2.md` | **read.** Floor iff precompactness; the T2/T3 rows. |
| Fejoz (KAM); Figueras-Haro-Luque; Herman ICM 1998; Meyer; Bochnak-Coste-Roy; Seidenberg; Euler/Lagrange central configurations | **quoted** by the leaves above, **not read by me.** Nothing in this file rests on them. |

The two facts this file uses from elsewhere — `R` compact forward-invariant (Prop 6) and reversibility
anchors no non-collinear start with distinct masses (sibling Theorem A) — are named as inputs where
used. No source that was only quoted carries a claim here.

## 1. The target, exactly

Planar, `G = 1`, masses `m = (1, 1/2, 1/10)`, centre of mass and momentum 0. The start `x0` of
`c5-s2tail-C5-a` §4 and its rational level:

* `q = ((-55/84, -5/16), (-55/84, 11/16), (275/28, -5/16))`,
* `v = ((14053/34560, -39/1600), (-28187/34560, -39/1600), (3/256, 117/320))`,
* distances `(1, 220/21, 221/21)`, `E0 = -1561808861761/6049105920000`, `L0 = 382637/483840`,
* `d = 1/2`, `S1 = 30`.

**Sub-lemma 1.1 (program, exact).** `x0` has centre of mass 0, momentum 0, those distances, and
`K - U = E0`, `L = L0`, `E0 < 0`, `L0 != 0`. (`the_explicit_start_lies_on_its_rational_level`.)
Recomputed from scratch, independent of C5-a's program.

`Fl = Fl(1/2, 30) = {gap >= 1/2, diameter <= 30}`; `R = R(1/2, 30)` is the set of states whose forward
orbit stays in `Fl` (closed, compact, forward invariant: Prop 6, named input). `P(x0)` is `x0 in R`.
The lemma's two branches are `x0 in R` (refute `P` as a universal) and `x0 not in R` (support `P`),
each by a *certificate*, not by a float run.

## 2. `x0` is off the classical families (exact, no J2)

A homographic state satisfies `q_a = z c_a`, `v_a = w c_a` for a common shape `c` and `z, w in C`,
equivalently `v_a = lambda q_a` with one complex `lambda = w/z`.

**Lemma 2.1 (program, exact).** No complex `lambda` has `v_a = lambda q_a` for all `a`; hence `x0` is
not homographic. (`the_explicit_start_is_not_homographic`.) The program solves `lambda = v_0 / q_0`
(exact complex division in `Q[i]`) and checks `v_1 != lambda q_1`.

**Corollary 2.2 (program, exact).** `L0 != 0` rules out the collinear and mirror families (those have
`L = 0`; C5-a Lemma 1, read); Lemma 2.1 rules out homographic. So `x0` is **off the classical
families**. This removes the J2 `sorry` of `c5-s2tail-C5-a` §4.

## 3. The inner pair is exactly a Kepler ellipse (new)

Work in the inner relative coordinate `q = x1 - x0`, `u = v1 - v0`, with Kepler constant `K = G(m0+m1)
= 3/2`. The **specific** energy and angular momentum are

```text
eps_in = |u|^2/2 - K/|q|,   h_in = q x u.
```

**Lemma 3.1 (program, exact).** `|q| = 1`, `eps_in = -61/81`, `h_in = 11/9`, and the eccentricity
satisfies `e^2 = 1 + 2 eps_in h_in^2 / K^2 = 1/59049`, so `e = 1/243` exactly. The semi-major axis is
`a = -K/(2 eps_in) = 243/244`. The apsides quadratic `2 eps_in r^2 + 2 K r - h_in^2` has discriminant
`1/6561 = (1/81)^2` and the **rational roots `121/122` and `1`**; so `a(1-e) = 121/122`,
`a(1+e) = 1`. (`the_inner_pair_is_an_exact_kepler_ellipse`.)

**Consequence (the float explanation).** For the *unperturbed* inner Kepler problem the separation
ranges over `[121/122, 1] = [0.991803, 1]`. The measured float minimum gap is `0.99195`, i.e. `121/122`
to five places: the inner pair is, to the precision of the run, exactly the isolated binary. The
outer body perturbs it by `~ m2/D^2 ~ 10^-3`, which is why the observed range is a touch wider.

The known near-circularity (`11/9` against the circular speed `sqrt(3/2)`) is thus not approximate: it
is the exact statement `e = 1/243`. The inner pair is a *tight, deeply bound, near-circular* binary,
which is what makes the hierarchical reduction plausible but also what makes the apside-based drift
bounds hypersensitive (§7, §8).

## 4. The total spin splits exactly (new)

Jacobi coordinates for the pair `{0,1}` and the outer body `2`: `Y = x2 - (m0 x0 + m1 x1)/(m0+m1)`,
`V = v2 - (m0 v0 + m1 v1)/(m0+m1)`. Reduced masses `n = m0 m1/(m0+m1) = 1/3`,
`f = m2 (m0+m1)/M = 3/32`.

**Lemma 4.1 (program, exact).** `h_out := Y x V = 6871/1680`, and the total spin obeys the exact
Jacobi identity

```text
L0 = n h_in + f h_out        ( = (1/3)(11/9) + (3/32)(6871/1680) = 382637/483840 ).
```

(`the_total_spin_splits_into_inner_and_outer`.) This holds at `t = 0` and, since `L0`, `n`, `f` are
constants and the decomposition is exact for all time, **for all `t`**: `h_out(t) = (L0 - n
h_in(t))/f`. So the outer body's angular momentum is *determined* by the inner pair's. This is the
identity that makes the confinement proof of §7 close without a separate outer-torque estimate.

## 5. The outer pair is bound, nearly circular, in range (new)

**Lemma 5.1 (program, exact rational enclosures).** `|Y|^2 = 48449/441`, so `|Y| = sqrt(48449)/21`
with `sqrt(48449) in (220, 221)` (as `220^2 = 48400 < 48449 < 48841 = 221^2`). With the outer Kepler
constant `GM = 8/5` and `h_out = 6871/1680`, the osculating specific energy
`eps_out = |V|^2/2 - GM/|Y|` satisfies

```text
eps_out in ( -0.0766, -0.0759 ) < 0 ,   and its e^2 = 1 + 2 eps_out h_out^2 / GM^2 < 1/100 .
```

(`the_outer_pair_is_bound_nearly_circular_and_in_range`.) So the outer body is *bound* (negative
osculating energy) and *nearly circular* (`e_out < 1/10`), at distance about `10.4` from the pair
centre of mass. The enclosure is rational throughout; no irrational is evaluated.

## 6. The exact Jacobi energy split at `t = 0`

**Lemma 6.1 (program, exact).** With `n` as above, `E_pair = n eps_in = -61/243 < 0` and
`E_out = E0 - E_pair = -178226427/24893440000 < 0`, and `E_pair + E_out = E0` exactly.
(`the_outer_body_has_negative_jacobi_energy_at_the_start`.) The distant body is energetically bound in
the pair frame at `t = 0`; the margin is `E_pair - E0 = |E_out| = 0.00716`. This named margin is the
quantity a boundedness proof must keep positive; it is small, which is why the "energy route" (§8) is
not a shortcut.

## 7. A rigorous confinement on `[0, 1/5]` (new)

Write `q = x1 - x0`, `Y = x2 - (m0 x0 + m1 x1)/(m0+m1)`. The relative equations are

```text
q'' = -K q/|q|^3 + F_in ,   Y'' = -GM Y/|Y|^3 + C(Y,q) ,
F_in = G m2 [ (x2-x1)/|x2-x1|^3 - (x2-x0)/|x2-x0|^3 ] ,
```

where `C` is the remainder of `Y''` beyond the Jacobi-Kepler term `-GM Y/|Y|^3` (derivation:
`Y'' = -G(M/Mp)[ m0 (x2-x0)/|x2-x0|^3 + m1 (x2-x1)/|x2-x1|^3 ]`, and `x2 - x_i = Y + s_i q` with
`s_0 = m1/Mp = 1/3`, `s_1 = -m0/Mp = -2/3`).

**Lemma 7.1 (hand proof below; program checks every constant, rests on J-ODE).** With rational
constants `T0 = 1/5`, `q_lo = 1/2`, `q_hi = 29/20`, `u_hi = 17/8`, `D_lo = 8`, `D_hi = 29`, the orbit
of `x0` lies in `Fl(1/2, 30)` on `[0, T0]`. (`the_orbit_stays_inside_the_floored_band_up_to_one_fifth`.)

*Proof.* Put `B = D_lo - q_hi = 131/20 > 0`. Let `tau*` be the first time in `[0, T0]` at which the
solution fails to exist, or `|q|` leaves `[q_lo, q_hi]`, or `|Y|` leaves `[D_lo, D_hi]`. Suppose
`tau* < T0`. On `[0, tau*)`, `|x2 - x_i| = |Y + s_i q| >= |Y| - |s_i||q| >= D_lo - (2/3) q_hi = B`, so

```text
|F_in| <= 2 G m2 / B^2 = Phi_in = 80/17161 ,
|C| <= G (M/Mp) (2 m0 m1/Mp) q_hi (2/B^3) = (64/45) q_hi/B^3 = Phi_out = 148480/20232819
```

(the second uses the Lipschitz constant `2/|Y|^3` of `Y/|Y|^3`).

*Inner.* `eps_in' = u . F_in` and `|u|^2 = 2(eps_in + K/|q|)`, so `|u| <= u_hi` provided
`eps_in <= Eu := eps_in(0) + T0 u_hi Phi_in` and `|q| >= q_lo`; the program verifies
`Eu <= u_hi^2/2 - K/q_lo`. Hence on `[0, tau*)`, `|q(t)| >= 1 - u_hi t >= 1 - u_hi T0 = 23/40 > q_lo`
and `<= 1 + u_hi T0 = 57/40 < q_hi`.

*Outer, via the exact spin identity (§4).* `h_in' = q x F_in`, so `|h_in(t) - h_in(0)| <= t q_hi
Phi_in`; with `h_in_max = h_in(0) + T0 q_hi Phi_in` and Lemma 4.1, `h_out(t) >= h_out_min := (L0 - n
h_in_max)/f`. Also `eps_out' = V . C` with `|V| <= sqrt(2 (0 + GM/D_lo)) < 2/3`, so
`eps_out(t) <= eps_out_max := eps_out(0)_+ + T0 (2/3) Phi_out < -0.0749 < 0`, where `eps_out(0)_+` is
the rational upper end of Lemma 5.1. For the point `(Y,V)` the radial identity gives `2 eps_out R^2 +
2 GM R - h_out^2 >= 0` with `R = |Y|`; over the whole box `eps_out <= eps_out_max < 0`,
`h_out <= h_out_max` forces `e_out^2 <= 9/400`, so `e_out <= 3/20` and the apsides bound reads

```text
h_out_min^2 / (GM (1+3/20))  <=  |Y(t)|  <=  GM (1+3/20) / (2 |eps_out_max|) ,
```

i.e. `9.06 <= |Y(t)| <= 12.28`, and the program checks `e2_box <= 9/400`. The program also checks
`h_out_min > 0`, the lower bound `>= D_lo`, the upper bound `<= D_hi`, and the two conclusions of
(iv) directly: `min(1 - u_hi T0, B) = 23/40 >= 1/2` and `max(q_hi, D_hi + (2/3) q_hi) = 899/30 <=
30`. So at `t = tau*`, `|q| in (q_lo, q_hi)` and `|Y| in (D_lo, D_hi)` strictly — contradiction.
Hence `tau* >= T0`.

*Conclusion.* On `[0, T0]` the solution exists, `|q| >= 23/40 >= 1/2`, and:
every gap `>= min(23/40, D_lo - (2/3) q_hi) = 23/40 >= 1/2`; the diameter `<= max(q_hi, D_hi +
(2/3) q_hi) = 899/30 <= 30`. So the orbit lies in `Fl(1/2, 30)` on `[0, T0]`. The only non-elementary
input is J-ODE (local existence and uniqueness), a named `sorry`. []

**Remark (why not further).** `T0 = 1/5` is close to the ceiling of this method. The inner pair is
near-circular (`e = 1/243`, §3), so its perihelion is hypersensitive to `h_in`; and the floor
`|q| >= 1/2` with the energy speed bound `u_hi = 17/8` caps the window at `(1 - q_lo)/u_hi ~ 0.24` for
any choice of the constants (the crude `|q| >= 1 - u_hi t` drift is saturated). Pushing past `~0.24`
needs the elliptic structure of the inner pair to be tracked by averaging, i.e. the a posteriori KAM
machinery of §8, not a Lipschitz drift.

## 8. The obstruction: why neither branch is executed (the precise contribution)

### (refute P): an anchored analytic certificate through `x0`

**What it needs.** A tuple `(K, omega, theta0, rho, gamma, tau, eta)` with Diophantine `omega`, an
analytic embedding `K: T^3 -> M`, an **exact anchor `K(theta0) = x0`**, and a satisfied a posteriori
KAM inequality, such that the true torus passes through `x0` with floor `>= 1/2`, diameter `<= 30`
(reduction of the sibling leaf §3.1–3.2).

**Why it is not produced here, and why no mechanism in the repo produces it.**
1. The 3-angle **flow** a posteriori theorem with checked constants is **not in the repo** (only the
   `n = 1` symplectic-**map** form), and the sibling leaf records it as its first open obligation.
2. The **anchor is the wall**. The a posteriori theorem produces a true torus *near* `K` at an
   *uncontrolled phase*; `x0 = K(theta0)` lies on the true torus only under a separate exact
   identity. The one standard exact anchor is reversibility; the sibling leaf's Theorem A proves
   that every anti-symplectic involution of the planar flow fixes only collinear configurations when
   the masses are pairwise distinct. Here the masses `1, 1/2, 1/10` are pairwise distinct and `x0` is
   non-collinear (§2), so **no reversible torus passes through `x0`**. No other exact anchoring
   mechanism is known. This is the sharp form of the task's own warning ("a nearby approximate torus
   does not prove that the given rational start lies on it").

### (support P): a certified hit or leave time

**What it needs.** A validated integration of the exact rational start producing a first time with
gap `< 1/2` or diameter `> 30`. This is a `Sigma_1` condition: it exists **iff `P(x0)` is false**.

**Why it is not produced here.** The float run (C5-a §4, to `t = 10^5`; a guess) keeps
`min gap = 0.9919 > 1/2` and `max diameter = 11.15 < 30` throughout — there is no
violation to certify, and the margin to `S1 = 30` is a factor ~2.7. By Lemma 7.1 there is no
violation on `[0, 1/5]` rigorously. If `P(x0)` holds, no violation exists at all, and (support P) is
*vacuously impossible*: a `Sigma_1` witness cannot be found for a true `Pi_1` statement.

### The precise obstruction (statement)

```text
P(x0) is a Pi_1 statement.  Its negation is Sigma_1 (a finite validated witness).
 A finite certificate proves P(x0) only by exhibiting an exact invariant region containing x0;
 the only finite-certificate route considered here is (refute P), and it reduces to an exact anchor
 at x0 for an analytic invariant set.
 Every known exact anchor (reversibility) provably fails at x0 (sibling Theorem A; distinct masses,
 non-collinear).  Class K (semialgebraic) is also empty at x0: by C4 (conditional on C3*), a
 semialgebraic certificate exists iff the start is homographic, and x0 is not (§2).
 The energy route -- the inner-pair energy stays above E0 for all time, open step (5) of §9 -- is a
 separate Pi_1 statement, not a finite certificate; its margin |E_out| = 0.00716 is tracked in §6.
 The other route (support P) needs a finite witness, which exists only if P(x0) fails; the float run
 and the certified window [0, 1/5] give positive evidence that it does not.
 So the lemma is not decided by the certificate classes available in the repo (this is an argument,
 not a proof):
   either a new certificate class (a non-semialgebraic, non-reversible analytic invariant set
   through an exact rational point) is built, or (support P) is settled negatively by a validated
   integrator that is proved to reach the first loss time -- neither exists.
```

This is more than a two-branch reduction: the point here is the arithmetic form of
the obstruction (a `Pi_1`/`Sigma_1` mismatch), the *exact* inner-pair structure (§3) that makes the
anchor a codimension-infinity condition for a generic rational point, and the quantitative ceiling
`t ~ 1/4` of every elementary drift certificate (§7 remark). The part that is proved, not argued, is
the failure of the reversible anchor (sibling Theorem A) and the emptiness of class K at `x0` (§2,
conditional on C3\*).

### Interface to the parent (the pivot)

Whichever side the parent wants: (a) if `P(x0)` fails, then `x0 in R` and S2(b) needs a certificate
**outside** class K, of the non-semialgebraic anchored kind of §8 — and §8 shows this class is
nonempty only if a genuinely new object is built; (b) if `P(x0)` holds, a finite search decides it (a
validated integrator with a violation to find) — and §8 shows there is no violation. The certificate
class S2 must admit is therefore **the analytic, non-semialgebraic, exactly-anchored class**; the
matching T3 obligation is to exhibit, for a prescribed rational start, a true invariant set through
it. This leaf does not settle which side holds.

## 9. Joins, inputs, and `sorry`s

Inputs used and their status:

* **J-ODE** — local existence and uniqueness of the three-body flow (Picard-Lindelöf). Standard; a
  named `sorry`. Used by Lemma 7.1.
* **Prop 6** (`s2-tail-sufficient-invariant`, read) — `R(d, S1)` closed, compact, forward invariant.
  Used only to read the target.
* **C5-a Lemma 1** (read) — collinear and mirror families have `L = 0`. Used by Corollary 2.2.
* **Theorem A** (`b4-s2-tail-b4-analytic-rational-anchored-tori`, read) — reversibility anchors no
  non-collinear start with distinct masses. Used only to state why (refute P) is blocked.
* **The Jacobi spin identity** `L0 = n h_in + f h_out` is *proved here exactly* (Lemma 4.1), not a join.

Every other step is either checked exactly by the program or proved by hand above (the only hand proof
is the bootstrap of Lemma 7.1, whose arithmetic the program checks).

Named `sorry`s (what `--sorries` lists):

1. `Picard-Lindelof local existence and uniqueness of the three-body flow` (J-ODE, standard);
2. `P(x0): for all t >= 0 the explicit start keeps gap >= 1/2 and diameter <= 30` (open);
3. `refute P: an exact analytic invariant certificate (a validated torus) through x0` (open);
4. `support P: a certified time at which x0 hits (gap < 1/2) or leaves (diameter > 30)` (open);
5. the energy route: `the inner-pair energy stays above E0 for all time` (open).

Items 2–5 are the four open obligations; none of them is a "few cases" replacing a general one.

## 10. Sub-lemmas (program names) and checks run

Exact (all pass):

1. `the_explicit_start_lies_on_its_rational_level`
2. `the_explicit_start_is_not_homographic`
3. `the_explicit_start_is_off_the_families`
4. `the_inner_pair_is_an_exact_kepler_ellipse` (new)
5. `the_total_spin_splits_into_inner_and_outer` (new)
6. `the_outer_pair_is_bound_nearly_circular_and_in_range` (new)
7. `the_outer_body_has_negative_jacobi_energy_at_the_start`
8. `the_orbit_stays_inside_the_floored_band_up_to_one_fifth` (rests on J-ODE; new)
9. `the_decision_of_the_explicit_start_needs_one_of_two_open_steps` (rests on items 2–5; the
   obstruction)

Checks run:

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-c5-explicit-start.chem.py
  -> not finished (9 theorems; resting 2 on sorry)   (exit 0, no false claim)
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-c5-explicit-start.chem.py
  -> lists the five named steps of §9
uv run ruff check three_bodies/leaves/b4-s2-tail-c5-explicit-start.chem.py
  -> All checks passed
uv run ruff format --check three_bodies/leaves/b4-s2-tail-c5-explicit-start.chem.py
  -> 1 file already formatted
```

A float run (DOP853, `rtol = atol = 1e-11`) was executed in `/home/ubuntu/tbp-scratch/` (not in the
repo) to `t = 200`: `min gap = 0.9919`, `max diameter = 11.15`, `|Y| in [10.39, 10.48]`. It is a
**guess**, used only to say "no violation is visible"; the `t = 10^5` values quoted in §8 are C5-a's.
`pytest` and `--sorries` on `general_theorem.chem.py` are deferred to the final judge (as
instructed for this fleet). A separate exact recomputation (plain Python, not the program) confirmed
every constant of §1–§7, including the two new conclusion checks of §7. No float literal appears in
the program; every number is a `Fraction` or a rational enclosure. Nothing was committed; no other
file was edited.

## 11. What moved, and the interface to the parent

* **Decided exactly:** `x0` is not homographic and is off the families (no J2, §2).
* **New exact structure:** the inner pair is exactly a Kepler ellipse `e = 1/243` with rational apsides
  `121/122, 1` (§3, explains the float gap); the exact Jacobi spin identity `L0 = n h_in + f h_out`
  (§4); the outer pair is bound, nearly circular, with rational element enclosures (§5).
* **New rigorous fragment:** the orbit stays in `Fl(1/2, 30)` on `[0, 1/5]` (§7), and a demonstration
  that every elementary drift certificate caps near `t ~ 1/4`.
* **New obstruction (argument, not proof):** §8 — `P(x0)` is `Pi_1`, so no finite certificate proves
  it and (support P) needs a witness that the evidence says does not exist; (refute P) needs an exact
  analytic anchor at `x0`, which reversibility provably cannot supply. The proved parts are the
  failure of the reversible anchor and the emptiness of class K at `x0`.
* **Not moved:** `P(x0)` is undecided; the lemma's two branches are not executed. The verdict is
  **stuck**, with the obstruction stated and its proved parts separated from its argued parts.
