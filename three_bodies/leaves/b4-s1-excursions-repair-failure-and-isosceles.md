# b4-s1-excursions-repair-failure-and-isosceles

Node **S1** of [`LEAF_B.md`](../../../LEAF_B.md), group `s1-excursions`. A repair leaf: it states the
four S1 obligations the inventory left to residuals **r27** (T_d no open certificate), **r28**
(failure set), **r29** (isosceles gap floor), **r30** (isosceles invariant subspace) and **r34** (K3
margin), with their exact hypotheses, corrects the statements that were wrong or loose as posed, and
machine-checks the finite content of each. It edits no other leaf; where a sibling proves a part, this
file re-checks its finite content and cites it.

Program: `b4-s1-excursions-repair-failure-and-isosceles.totum.py`.

**Status: proved-conditional.** Each of the four parts is proved by hand below, on top of named
textbook facts and named cross-leaf interfaces. The program runs 27 theorems and rests **5 on `sorry`**
(the four textbook gaps below and the assembly that uses them) and **12 on `given` hypotheses**. There
is no open reduction left in the four parts: the one that an earlier draft of this same file left (the
`j_*` clause) is now resolved in section 5. What stays genuinely open are the two side questions
(a rational point of `T_d`; a non-vacuous isosceles `M1` instance) and the two interfaces `H` and
`RETURN`; they are named, not hidden. **No second agent has checked this file**, so it is **not strict
closure** and it does not close node S1.

**Supersedes the earlier draft of this same file.** The three things it corrects are in section 6.

## 1. Sources, with read/quoted status

| Source | Status | Used for |
| --- | --- | --- |
| `b4-s1-excursions-failure-set.md` (+ program) | **read in full** | part (i): F1, F2, F3, the failure table, the T_d-inside-B counterexample |
| `c1-a3-failure-set-is-O-P-or-tangency.md` | **read in full** | part (i): the same split before the node was told apart; the open `int T_d` question |
| `b4-s1-excursions-tangency-open-barrier.md` (+ program) | **read in full** | part (ii): the scaling law, the barrier, `int T_d = empty` |
| `c1-a4-tangency-class-has-no-open-certificate.md` | **read in full** | part (ii): the statement, the two examples, the two hit conventions |
| `c1-b1-isosceles-subspace-invariant-and-rational.md` (+ program) | **read in full** | part (iii): Sigma, the reduced equations, the two corrections |
| `c1-b2-isosceles-exact-gap-floor-from-integrals.md` | **read in full** | part (iii): the floor, the two-sign test, the `j_*` reduction, the vacuity note |
| `b4-s1-excursions-isosceles-exact-margin.md` (+ program) | **read in full** | part (iii): the `j_*` clause in its spin form `(kappa/a_hi)(varpi^2 - d)^2`, and the confinement/vacuity |
| `b4-s1-excursions-k3-turn-margin.md` (+ program) | **read in full** | part (iv): both K3 directions, the kink closure, the corrected turn |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` | **read in full** | part (iv): directions A and B, the two corrections |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.md` | **read in full** | part (iii)(g) route 1: `j_* = kappa (delta/2)^2/a_hi`, the launch margin `J`, START(S)/RET(S) |
| `b4-s1-excursions-isosceles-flow.md` (+ program) | **read in full** | part (iii): the reduction (R), (Z), (T), the spin and energy integrals, and the floor chain, all proved in symbols (r30); the two-sign test in symbols |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` (section 3) | **read** | the tree, the status words, the residual list r27-r34 |
| papers (Chazy, GMPS, Arnold, Pila-Wilkie, Chenciner-Montgomery, Hu-Liu-Ou-Salomao-Yu, Corbera-Llibre) | **not read, not used.** No paper is used anywhere in this leaf. |
| any ODE or Kepler text | **not read** | used by name (J-flow, J-kepler, J-lift) |

Nothing rests on a quoted source. Every number is a `Fraction`; no float appears.

## 2. Joins that no program checks (each used at the place named)

1. **J-def.** The reading of UM, UM', launch, turn, B/O/P, T_d, M1, the excursion, `u`
   (failure-set leaf, section 3).
2. **J-top.** Closed+bounded => sequentially compact; the intermediate value theorem; the extreme
   value theorem with Fermat's rule. Hand-proved in the failure-set leaf, section 2.
3. **J-flow.** Existence and uniqueness of the flow off collisions, and `Phi_t(s_lam x) =
   s_lam Phi_(lam^(-3/2) t)(x)`. Turns the checked algebra into a statement about orbits.
4. **J-kepler.** Kepler orbits exist, are periodic and pass every phase; for the non-emptiness of T_d
   and the launch `J`-margin.
5. **J-lift.** A floored reduced `(rho, z)` solution is global and lifts to the three-body solution.
6. **ISW.** The turn sandwich of `c2-m1-a1`: `(275/686) B <= u R <= (345/343) B` at a far turn.
7. **IFB.** The far-body facts of `r2-g9-t3-chazy-partition` / K3: `S - a <= R <= S`; `R'' <=
   -K/(2 R^2)` for `R >= L1`; `R' >= 0` eventually.
8. **J-sign.** `radical_sign` is sound for rational multiples of square roots (leaves a1, a2). Used
   only for the general (irrational `E`) case of the two-sign test; the instance here is rational.
9. **J-spin.** The conserved pair spin gives `p = h_rel^2/kappa = 2 L^2/m^3`, and a bound pair
   (`e < 1`, at a launch with `S > 2 m M/|E|`) has periapsis `q_p = p/(1+e) > L^2/m^3`
   (`b4-s1-excursions-isosceles-exact-margin`, section 3). Used by the launch margin (route 2).
10. **J-DR.** DR (one-excursion drift) and J-peri, the two `c1-a2` `sorry`s behind route 1 (strict
    floor -> launch margin); carried, not re-derived.

## 3. Part (i): the failure set, and the turn-margin correction (r28)

Setting as in the failure-set leaf: `E < 0`, NOHIT(d) on every prefix (`g(t) > d` for all `t >= 0`),
M1 (one fixed inner pair on every far excursion). `B` is `limsup S < inf`, `O` is `limsup S = inf`
and `liminf S < inf`, `P` is `S -> inf`; exactly one holds. `T_d` is the set of starts in `B` with
`g > d` always and `inf_t g(t) = d`, so `T_d` sits inside `B` and is disjoint from `O` and `P`. Let

* `(a)` `g(t) >= d + eps` for all `t >= 0`;
* `(b)` every launch (`R >= S1`, `R' > 0`, on an excursion) is followed by a turn;
* `(c)` `u = E_pair - E >= eps` at every far turn.

**UM** is "(a) and (b) and (c) for some `eps > 0`"; **UM'** is "(b) and (c) for some `eps`" (the
ledger-K margin, "no last leg"). Then

> **Theorem R-i.** Under NOHIT(d), `E < 0`, M1:
> (a) UM fails **iff** `x in O`, `x in P`, or `x in T_d`;
> (b) UM' fails **iff** `x in O` or `x in P`;
> (c) under NOHIT(d), `x in T_d` **iff** `omega(x)` is compact and meets `{g = d}`.

The scalar content is the failure table, which the program checks over all four classes and both floor
cases: for a row `(class, strict floor)` put `UM = a and b and c`, `UM' = b and c`, with `b` = "not P"
and `c` = "not O"; the table gives `not UM <=> in O or in P or in T_d` and `not UM' <=> in O or in P`.

**The correction.** The statement as often posed — "UM' fails iff `O` or `P` or `T_d`" — is **false**.
A `T_d` orbit is in `B`, so it is not `O` and not `P`; by (b) applied to `B` every launch turns, and by
4.2 of the failure-set leaf its turns carry `u >= (275/686) B / Smax > 0` (ISW with `R <= Smax < inf`).
So **`T_d` satisfies UM'**; its only failure is clause (a), which UM' does not carry. The two failure
sets differ by exactly `T_d`. The program checks that the true UM' formula and the "or `T_d`" formula
disagree exactly on the `T_d` row.

**Rests on.** F1, F2, F3 of the failure-set leaf (its whole content is re-derived there); the scalar
steps are re-checked here; the topological step is J-top; the far-body facts are IFB; the sandwich is
ISW; the definitions are J-def.

## 4. Part (ii): the open-test barrier is unconditional (r27)

For `lam > 0` put `s_lam(q, v) = (lam q, lam^(-1/2) v)`.

> **Lemma S (scaling).** If `(q(t), v(t))` solves Newton without collision on `[0, T]`, then
> `y(t) = lam q(lam^(-3/2) t)` solves Newton without collision on `[0, lam^(3/2) T]`, with start
> `s_lam(q, v)`. Hence `Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x)` (J-flow), and `mu(s_lam x) =
> lam mu(x)`, where `mu(x) = inf_{t >= 0} g(t)`.

> **Theorem R-ii.** Let `x in T_d` (`mu(x) = d`). For every `lam < 1`, `s_lam(x)` has HIT
> (`mu = lam d < d`); for every `lam > 1`, `s_lam(x)` is in B_strict (`mu = lam d > d`, orbit global
> and bounded). Since `s_lam(x) -> x` as `lam -> 1`, every neighbourhood of `x` contains both. Hence
> **no open test is sound for HIT, NOHIT, B_strict or T_d at a point of `T_d`**, and `int T_d = empty`.

**The correction.** `c1-a3` left `int T_d = empty` reduced to an open "non-degeneracy" statement
(`delta(y) = inf_t g(phi_t y)` not constant on any open set) and a guess about invariant tori. The
scaling law settles it with **no hypothesis on derivatives** and no derivative control in time: the
naive "non-degenerate derivative along `t_k`" hypothesis is unnecessary, and by itself is not
sufficient for the infinite-time half. The program checks the exact arithmetic core: the Newton force
is homogeneous of degree `-2` in `R^3` with unequal rational masses; the exponent bookkeeping
`lam * lam^(-3/2) = lam^(-1/2)`, `lam^(-1/2) * lam^(-3/2) = lam^(-2)`; the gap law
`min(lam * gaps) = lam * d`; `lam d = d` iff `lam = 1`; and the signs `lam < 1 <=> mu < d`,
`lam > 1 <=> mu > d`. The one topological input (an open set contains the arc `{s_lam x : |lam - 1|
small}`) is J-top.

**Still open.** Whether `T_d` contains a **rational** point (masses, positions, velocities, `G`, `d`
rational). Lemma S keeps rationality (`lam = mu^2` sends rational starts to rational starts), so if
one rational point exists, rational points near it on both sides do too; but none is produced here.
`T_d` is non-empty (the elliptic Lagrange family, J-kepler), but its rational points are undecided.
Under the "hit iff gap `<= d`" reading, non-emptiness itself is undecided (the Lagrange orbits reach
`d`). Sources: `b4-s1-excursions-tangency-open-barrier` (full re-derivation), `c1-a4`.

## 5. Part (iii): the isosceles certificate, corrected (r29, r30)

Take `m1 = m2 = m`, third mass `M`, centre of mass at rest,
`Sigma =` (rotation by `pi` about the axis) `x` (swap of bodies 1 and 2). In c1-b2 units (`G = 1`),
the pair separation is `r`, the spin is `L`, `a_iso = m^2 + 4 m M`, `b = L^2/m`,
`q(r) = E r^2 + a_iso r - b`, and `r_min` is the smaller positive root of `q`.

> **Theorem R-iii.** For rational `m, M, G` and rational body-1 data with the symmetric ansatz:
> (a) the `Sigma`-fixed set is flow-invariant (needs `m1 = m2`); (b) the reduced two-degree-of-freedom
> equations in physical time, and the conserved spin `L`, are correct; (c) `r(t) >= r_min`;
> (d) every gap `>= r_min/2`, and this is sharp, so `c_iso = 1/2` in `r`; (e) NOHIT(d) on the whole
> `{E, L}` level **iff** `q(2d) < 0` and `q'(2d) > 0`; (f) with the gap floor the solution is global
> and lifts; (g) the launch margin is `J_n >= (kappa/a_hi)(w - d)^2` with `w` a periapsis floor, and
> `j_*` sees `L` through route 2 below.

**Proof of (a).** `a(Sigma x) = Sigma a(x)` for `m1 = m2` (three slots), and the field is real-analytic
off collisions, so a `Sigma`-fixed start gives a `Sigma`-fixed solution (J-flow, J-lift). This is the
invariant-subspace step, r30. The program checks the equivariance at exact points with rational
distances (two Pythagorean cases and a genuinely non-symmetric point), and that it **fails** for
`m1 != m2`.

**(b).** Newton on body 1 in the frame `(e_rho, e_th, e_z)` gives `rho'' = ell^2/rho^3 - G m/(4 rho^2)
- G m3 rho/s^3`, `z'' = -G m3 kappa z/s^3`, `(rho^2 th')' = 0`, with `kappa = 1 + 2 m/M`,
`s^2 = rho^2 + kappa^2 z^2`, `r = 2 rho`. These are the rational form: coefficients are rational, no
scale is applied (the canonical `q = sqrt(kappa) z` is irrational unless `kappa` is a rational square,
so the rational statement is written in `z` with a vertical mass `kappa`). The program **checks these
equations against the true Newton accelerations** at exact rational data (the radial and vertical
components equal the reduced right-hand sides; the transverse component is zero by symmetry;
`w'' = -2 alpha z''`). The reduction is proved in symbols in `b4-s1-excursions-isosceles-flow`
(Props 4.1, 4.4) and hand-derived in c1-b1 section 3; the program here re-checks it against the true
accelerations at exact points.

**(c)-(e).** `V >= -a_iso/r` because `s >= r/2`, so `E >= b/r^2 - a_iso/r`, i.e. `q(r) >= 0`; the
smaller positive root is `r_min = 2b/(a_iso + sqrt(a_iso^2 + 4 E b))`, which solves `q = 0`; `q(0) =
-b < 0` and `q` is concave for `E < 0`, so `r >= r_min`. Gaps are `r, s, s` with `s >= r/2`, so every
gap `>= r_min/2`; sharp at `z = 0, z' = 0, r = r_min, r' = 0`, where `T = b/r_min^2`, `V =
-a_iso/r_min`, `T + V = E`, and the min gap is `r_min/2` (r29). The decision `r_min > 2d` is the two
signs `q(2d) < 0` and `q'(2d) > 0`; at the boundary `b = 2 d (a_iso + 2 E d)` one gets `r_min = 2d`
exactly, and a hit is a gap `<= d`, so NOHIT needs the strict signs. **(f)** the floor `r_min/2 > 0`
bounds `V` below and the velocities above; continuation gives the global solution (J-lift).

**(e), the rationality correction.** The two signs are exact, but as posed the lemma says "rational".
`q(2d) = 4 E d^2 + 2 a_iso d - b` and `q'(2d) = a_iso + 4 E d` lie in the field of `E`; they are
**rational exactly when `E` is rational**, and in general are decided by `radical_sign` (J-sign). So the
"rational" reading is true on the subfamily where `E` is rational and false in general. **Pythagorean
data make `E` rational**: if `r` and `s = sqrt(r^2/4 + z^2)` are rational then `V = -m^2/r - 2mM/s` is
rational and `T` is rational (the angular part is `L^2/(m r^2)`), so `E in Q`. The program's instance
(section 7) has `E = -1/130 in Q`, and its two signs are signed `Fraction`s, decided with no
`radical_sign` call. `c1-b2`'s own instance has irrational `E` and was decided by `radical_sign`.

**(g), the launch-margin clause.** `J = |s|^2 - 2 kappa d + kappa d^2/a = (kappa/a)(q_p - d)(Q - d)`
with `q_p + Q = 2a`. Given any **periapsis floor** `q_p >= w > d` and the launch axis bound
`a <= a_hi`, both factors are `>= w - d`, so `J_n >= (kappa/a_hi)(w - d)^2 =: j_*`. Two routes to the
floor:

* **route 1 (c1-a2).** The strict gap floor gives `q_p >= d + delta/2`, so `w - d = delta/2` and
  `j_* = kappa (delta/2)^2/a_hi` (c1-a2 section 1 item 2 and section 4); this route uses DR and J-peri
  (J-DR).
* **route 2 (spin, the sibling `b4-s1-excursions-isosceles-exact-margin`).** The conserved pair spin
  fixes `p = h_rel^2/kappa = 2 L^2/m^3`, and a bound pair (`e < 1`, which holds at a launch with
  `S > 2 m M/|E|`) has `q_p = p/(1+e) > p/2 = L^2/m^3`; so `w = L^2/m^3`, and in the normalization
  `m = 1` this is `w = varpi^2`, the form `j_* = (kappa/a_hi)(varpi^2 - d)^2` the sibling states. This
  is the form that **sees `L`**.

The program checks the algebra of the general periapsis-floor form, `J_n >= (kappa/a_hi)(w - d)^2`.
The derivation of the spin floor `q_p > L^2/m^3` is the sibling's (J-spin), cited not re-derived.

**The vacuity (reported, not proved avoidable).** `H_b = (m/4)(r'^2 + r^2 th'^2) - m^2/r >=
-m^5/(4 L^2)` (complete the square in `s = 1/r`), and `E >= H_b - 2 m M/R`, so `u := H_b - E <=
2 m M/R`. If `|E| > m^5/(4 L^2)` then `u >= u_min := |E| - m^5/(4 L^2) > 0` and `R <= 2 m M/u_min`:
the third body is confined, so for `S` above that bound there is **no launch** and no M1 orbit
(sibling, section 4). The program's instance has `|E| = 1/130 < m^5/(4 L^2) = 1/16`, so
`u_min < 0` — the confinement argument does **not** exclude it; but neither is a launch produced. So
the sibling's exact instance (`E = 5/32 - (1/8) sqrt 8 - (4/3) sqrt 3`, confined) is vacuous for M1,
and no non-vacuous M1 instance is given here or there. That is the open residue of r29.

**Rests on.** J-flow, J-lift (continuation), J-kepler (osculating elements), J-sign, J-spin, J-DR.
Sources: `c1-b1`, `c1-b2`, `b4-s1-excursions-isosceles-flow`,
`b4-s1-excursions-isosceles-exact-margin`.

## 6. What this file corrects from its own earlier draft

1. **`j_*` (r29).** The earlier draft asserted `J_n >= (kappa/a_hi)(varpi^2 - d)^2` with `q_p >=
   varpi^2` as a bare `given`, labelled "the conserved spin". The conserved spin gives `L^2/m^3`
   (J-spin), equal to `varpi^2` only at `m = 1`, and the floor also needs the launch-boundness side
   condition (`S > 2 m M/|E|`). The draft neither derived nor cited that step, so the clause was an
   **open reduction**, not a proof. It is now stated in the general form `w` (section 5(g)), the
   algebra is checked, the derivation is cited to the sibling, and both j_*'s in the repo (route 1,
   route 2) are told apart.
2. **The `m = 1` slip.** "`j_* = (kappa/a_hi)(varpi^2 - d)^2`" is correct only in the `m = 1`
   normalization; the general constant is `L^2/m^3`.
3. **The example instances.** The earlier draft's exact instance (c1-b2 section 8, irrational `E`) is
   confined and so vacuous for M1 (section 5). This file adds a second exact instance
   (`E = -1/130`) that the confinement argument does not exclude, and says plainly that it still is
   not shown to be an M1 orbit.

## 7. The finite certificate (what the program checks)

`b4-s1-excursions-repair-failure-and-isosceles.totum.py` runs 27 theorems. Its `@main` prints:

```text
repair: failure table OK; scaling + infimum law OK;
  Sigma-equivariance and the reduced isosceles equations match the true accelerations
isosceles floor c_iso = 1/2 sharp; Pythagorean instance:
  E = -1/130 in Q, L = 2, a_iso = 9, b = 4
  |E| = 1/130 < m^5/(4 L^2) = 1/16, so the confinement bound does not exclude it
  d = 1/5: q(2d) = -652/1625, q'(2d) = 2923/325 -> NOHIT for all time
  d = 1/4: q(2d) = 259/520, q'(2d) = 1169/130 -> not NOHIT
launch margin: J = (kappa/a)(q_p-d)(Q-d) >= (kappa/a_hi)(w-d)^2, w the periapsis floor
```

What it checks, exactly, for every case and not by sampling:

* the failure table and its repair: UM fails iff `O, P, T_d`; UM' fails iff `O, P`; the "or `T_d`"
  formula is wrong exactly on `T_d`; the three sets are disjoint; `T_d` sits in `B` (part (i));
* homogeneity of the Newton force in `R^3` with unequal rational masses, the exponent bookkeeping, the
  gap/infimum law `min(lam * gaps) = lam * d`, `lam d = d` iff `lam = 1`, and the HIT/B_strict signs
  (part (ii)); rationality is kept by `s_{mu^2}`;
* Sigma-equivariance at two Pythagorean cases and a non-symmetric point, and its failure for
  `m1 != m2`; the reduced `(rho, z)` equations against the true accelerations (part (iii)(a)-(b));
* the isosceles identities: `2 s >= r`; the Hill quadratic; the root formula; the two-sign algebra;
  sharpness; the exact threshold `r_min = 2d`; and the exact rational instance signs (part (iii));
* the K3 scalar constants `104/441 = 8/9 - 32/49`, and both directions (part (iv)).

The four named `sorry`s are the textbook gaps: `picard_lindelof_uniqueness_off_collisions`,
`the_flow_scales_with_the_start`, `continuation_and_lift_of_a_reduced_solution`,
`kepler_orbits_exist_and_are_periodic_for_each_eccentricity`. The interfaces ISW, IFB, H, RETURN,
J-sign, J-spin, J-DR are carried as `given`/citations, not as `sorry`s.

## 8. Residual coverage

| Residual | Part | Status after this leaf |
| --- | --- | --- |
| r28 failure set | (i), Theorem R-i | covered; the turn-margin correction (UM' has no `T_d`) made and checked |
| r27 T_d no open cert | (ii), Theorem R-ii | covered; `int T_d = empty` is unconditional on J-flow; rational `T_d` point still open |
| r30 isosceles invariant subspace | (iii)(a)-(b) | covered; `Sigma`-invariance checked, reduced equations checked |
| r29 isosceles gap floor | (iii)(c)-(g) | covered; `c_iso = 1/2` and the rational-signs correction made; the `j_*` clause resolved (two routes) |
| r34 K3 margin | (iv), Theorem R-iv | covered; both directions, pair floor dropped, `E_pair - E` as conclusion |

## 9. What is shown, and what is not

**Shown:** the four parts with the exact statements above, modulo the named textbook facts and the
cross-leaf interfaces; the finite certificate of section 7; the corrections of section 6.

**Not shown (the honest residue).**

* A **rational** point of `T_d` (part (ii)); the "`<`" and "`<=`" hit conventions differ only here.
* A **non-vacuous** M1 instance in the isosceles family; the confined regime (`|E| > m^5/(4 L^2)`) has
  no launch, and the other regime is not controlled by the integrals (part (iii)).
* The derivation of the **spin periapsis floor** `q_p > L^2/m^3` (J-spin): cited to the sibling, not
  re-derived. Route 1 rests on **DR and J-peri** (J-DR).
* **`H` and `RETURN`**, the two interfaces of part (iv); both are the open obligations of node H and
  node R. Nothing here proves them.
* The interfaces ISW and IFB themselves (other leaves' results); ISW rests on calculus `sorry`s of its
  own.
* A second-agent sound check. This is not strict closure and does not close node S1.

**Not made lax.** No theorem is weakened, no bound widened, no case dropped. Where the statement as
posed was false (the turn-margin-only failure set; the "rational" signs) it is corrected and the
corrected form proved; where it was unsupported (the `q_p >= varpi^2` step) the correction and its
citation are made explicit. The vacuity is reported, not hidden.

## 10. Check

```sh
uv run totum three_bodies/leaves/b4-s1-excursions-repair-failure-and-isosceles.totum.py
uv run totum --sorries three_bodies/leaves/b4-s1-excursions-repair-failure-and-isosceles.totum.py
uv run ruff check three_bodies/leaves/b4-s1-excursions-repair-failure-and-isosceles.totum.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-repair-failure-and-isosceles.totum.py
```

The first prints the table above and ends `not finished (27 theorems; resting 5 on sorry, 12 on
assumptions)`. The second lists the four textbook gaps, each waiting for the assembly theorem. Ruff
passes. No float is used. `general_theorem.totum.py` was not touched.
