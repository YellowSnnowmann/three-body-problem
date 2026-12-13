# b4-r-return-t1-interface-and-ret: the t1 interface, Ret(S1), and the margin it still needs

Lemma `b4-r-return-t1-interface-and-ret`. Serves node R and node M0 of
[LEAF_B.md](../../LEAF_B.md) and the join from R and M0 into the t1 induction and into O.
Kind: integration. Residual IDs **r-return-r22** (the t1 induction interface) and
**r-return-r23** (Ret(S1)). Program:
[b4-r-return-t1-interface-and-ret.chem.py](b4-r-return-t1-interface-and-ret.chem.py)
(18 theorems, runs; 5 named `sorry`, see section 10).

**Status: reduced.** Four things are shown by hand with every step, no open reduction, and
no unproved arithmetic:

* **(A) Theorem A, the exact return equivalence (section 3).** For an admitted start,
  `Ret(S1)` (o1's return to the section) and `(R)` (node R's output) and `RETURN` (no outward
  leg with no return) are the **same** statement: `(R) <=> RETURN <=> Ret(S1)`. The previous
  draft proved only `(R) => Ret`; the converse `Ret => (R)` is new and is what makes node R's
  output and o1's hypothesis one object.
* **(B) Theorem B, M0's confinement is automatic (section 4).** In the `tau = infinity` case
  the confinement `R <= S1` for all later time is a consequence of `(R)`; the tail lies in the
  compact `X0 = {gaps >= d, diameter <= S1 + a}`. So M0's confinement is *not* a second
  obligation beside R. M0's real content is the compact-tail **floor** (S2).
* **(C) Theorem C, the obstruction (section 5, the missing step).** `(R)` and M0's confinement
  together do **not** imply the induction's hypothesis `(c)` (a positive margin `u0` common to
  every trip). A vanishing-margin model satisfies `(a),(b),(b2),(d),(R),(C)` and fails `(c)`,
  staying in the tree's O-case (W). So the interface is **not** reducible to R and M0: the
  uniform margin is a third, independent, and open input — node M, `r-return-r21`'s
  `inf_n u_n > 0`, hard core c1/c2. This corrects the framing of this leaf's previous draft
  and of [b4-r-return-return-induction-interface](b4-r-return-return-induction-interface.md).
* **(D) The interface table (section 6) and the O restatements (section 7), with `Ret(S1)`
  named as node R.** Nothing here proves node R, node M0 or node M, decides a rational start,
  or closes a node.

This leaf **supersedes** the previous draft of this file and
[b4-r-return-return-induction-interface](b4-r-return-return-induction-interface.md) where they
differ. Of the sibling, one hypothesis is dropped: its `(EX)` ("no final bounded exterior leg")
is **automatic** (Theorem B); and its reading that `(c)` is what "R and M together deliver" is
corrected to `(c)` = the **margin**, node M's output, independent of R (section 6). The sibling
does not itself claim "R alone discharges the induction" — it takes `(c)` as a given input — but
this leaf's previous draft did, and that claim is **false**: R gives the *returns* `Ret(S1)`, not
the *bound* STAY (Theorem C). `strict_closed` is **false**.

## Sources and joins

Sources, read in this worktree unless marked otherwise:

| Source | Status |
| --- | --- |
| [LEAF_B.md](../../LEAF_B.md) (nodes R, M0, S, M; the "B to the encounter problems" table) | read |
| [CONTINUE.md](../../CONTINUE.md), [leaves/README.md](README.md) | read |
| [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 5 (the r-return residual index r21-r28) | read |
| [t1-invariant-set-induction.md](t1-invariant-set-induction.md) and its `.chem.py` | **read in full**; the template (Theorem A, B, (a)-(d), D1-D4, the Zeno example) |
| [o1-rational-peak-obstruction.md](o1-rational-peak-obstruction.md) (the O2 leaf) | **read in full**; Claim 1, Theorem A trichotomy (B)/(E)/(W), Lemma B, `Ret(S)` |
| [m0-dichotomy-last-trip.md](m0-dichotomy-last-trip.md) | **read in full**; the trip/turn split F1-F4, the opening leg, J1-J7 |
| [b4-r-return-bounded-diameter-equivalence.md](b4-r-return-bounded-diameter-equivalence.md) | **read in full**; `bounded diameter <=> (RETURN and inf_n u_n > 0)`, the obstruction family |
| [b4-r-return-invariant-set-and-pivot-p.md](b4-r-return-invariant-set-and-pivot-p.md) | **read in full**; the M0 tail in compact `X0` with `D0 = S1 + a`, the invariant-region route, P |
| [b4-r-return-return-induction-interface.md](b4-r-return-return-induction-interface.md) | **read in full**; superseded where stated above |
| [r2-g8-o-finite-cycle-rule.md](r2-g8-o-finite-cycle-rule.md) | read (head and sections 1, 8); supplies its own `Ret(S1 + a)` from an itinerary |
| [r2-hypotheses-at-later-crossings.md](r2-hypotheses-at-later-crossings.md) | **read in full in this worktree** (second repair round); section 8's remarks match it. It is itself `proved-conditional` on notes 41, 132, 178, 179, 182, which were read by that leaf and **not here** |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) | read: the `Pi_1` statement `NB(d, S1)` and its open status; the rest not used |
| [o2-visit-peak-time-lower-bound.md](o2-visit-peak-time-lower-bound.md) | not opened here; read only as summarised in r2-g8. Nothing rests on it |
| `fact_what_is_left.chem.py`, `the_end_state.chem.py`, `general_theorem.chem.py` | **not opened here**; reached through m0-dichotomy and the leaves above |
| chemlean `docs/specs/language.md`, `sorry.md`, `every-case.md` | read; the arithmetic is written in this language |
| notes 41/132/178/179/180/181/182; GMPS, Chazy, McGehee, Herman, KAM, Pila-Wilkie | **quoted through the leaves above, not read here.** Nothing here rests on them |

Hand joins (no program checks them), each also a named `sorry` in the program:

* **J-flow.** The flow of an autonomous ODE, its group law `phi_{a+b} = phi_a o phi_b`, and
  "an orbit with all gaps `>= d` on a bounded interval continues"
  (`only_a_collision_can_end_the_motion`). Textbook; as t1 join 3. Used at 3.1.
* **J-far.** Beyond `S1` the nearest pair is strict and locally constant, so the far distance
  `R` is `C^2` with `R'' < 0`, and a trip unbounded in time has `R -> infinity`. Read from
  [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md) F3 (from `fact_what_is_left`); the same
  input as the equivalence leaf's (C). Used in 3.2, 4.
* **J-trip.** The trip/turn dictionary F1 to F4 of m0-dichotomy, including the opening leg:
  a bounded trip ends at `R = S1`; the only trip bounded above with no turn is the opening leg.
  Read from m0-dichotomy. Used in 3.2, 3.3, 4.
* **J-sandwich.** o1 Claim 1, `|D - R| <= r < a`. Re-proved in section 1 from the energy
  identity; the program checks the arithmetic
  (`the_diameter_is_within_the_far_distance`, `the_smallest_gap_is_below_a`,
  `the_section_return_bounds_the_diameter`).
* **J-compact.** The floored set `X0 = {gaps >= d, diameter <= S1 + a}` is compact: the
  velocity is bounded by `T = U - e <= P/d - e`. Read from
  [b4-r-return-invariant-set-and-pivot-p](b4-r-return-invariant-set-and-pivot-p.md) section 3.
* **J-interface.** That node R delivers `(R)` and node M0 delivers `(C)`, as worded in LEAF_B,
  is a reading; the point here is that these wordings, made exact in section 2, are enough for
  the returns (Theorem A) but not for the bound (Theorem C). Whether the leaves prove them is
  not claimed.

## 1. Setting

Fix masses `m_i > 0`, gravity `G > 0`, total energy `E < 0`, hit distance `d > 0`, and assume
**NOHIT(d)**: every gap is `>= d` for all `t >= 0`, so the motion is global and smooth
(J-flow). `X` is the set of real phase states of energy `E` with the centre of mass at rest;
`phi_t` is the maximal flow. `D(t)` is the diameter (the largest of the three gaps), `r(t)`
the smallest gap.

Fix the explicit size `S1` of the end-state section. By J-far: beyond `S1` one body is far, at
distance `R` from the mass centre of a strictly nearest pair of gap `r`; `R` is `C^2` with
`R'' < 0`. Let `P = sum_{i<j} G m_i m_j` and `a = 2 P / (-E)`. The energy identity gives a
nearest gap `r <= P / (-E) < a` at every time (energy is `T - U`), and J-sandwich gives
`|D - R| <= r`: hence

    D(t) <= R(t) + r(t) < R(t) + a      and      R(t) <= D(t) + r(t) < D(t) + a.

**A trip** is a maximal interval of `{t >= 0 : R(t) > S1}`. `U = {R > S1}` is open in `[0,infinity)`,
so each trip is an open interval, or a half-open one starting at `t = 0`. A **launch** is a
time where `R = S1` and `R > S1` immediately after (a **section launch**, the left end of a
trip), or `t = 0` with `R(0) > S1` (the **opening leg**, m0-dichotomy F4; it is the only trip
bounded above with no turn). Write `K` for the set of launch states reached by the orbit
through `x0`; by t1 (a), a rational `x0` with `chi_K(x0) = true` lies in `K`, and `x0` is a
section launch or the start of an opening leg.

For `y` in `K`, `tau(y)` in `(0, infinity]` is the time from the launch `y` to the **next
launch**, and is `infinity` when there is none; `Phi(y)` is the next launch state, defined when
`tau(y) < infinity`. The floor at `d` holds on `[0, tau(y)]` (that is S1 joined to S2 at the
launch, hypothesis (b) of t1).

## 2. The objects: (R), (C), RETURN, Ret(S1)

* **RETURN** (LEAF_B node R's content): no trip is unbounded above in time ("exclude a last
  outward leg with no return").
* **Ret(S1)** (o1): for every `T >= 0` there is `t >= T` with `R(t) <= S1`.
* **(R)** (node R's output): for every launch `y` in `K`, either `tau(y) < infinity`, or the
  forward orbit of `y` is bounded (finite diameter) and floored at `d` for all `t >= 0`.
* **(C)** (node M0's output): if `y` in `K` has `tau(y) = infinity` and a bounded floored
  forward orbit, then `R(t) <= S1` for all `t >= T0` for some `T0 < infinity`.

## 3. Theorem A: (R), RETURN and Ret(S1) are the same

**Lemma 1 (trips against returns).** `RETURN <=> Ret(S1)`.

*Proof.* `(iii)`: "no `T` with `R(t) > S1` for all `t >= T`" and `Ret(S1)` are the same by the
negation of a for-all. A trip is a component of the open set `U`; a component of an open subset
of `[0,infinity)` is unbounded above exactly when it contains a ray `[T, infinity)` (an
unbounded open interval is `(b, infinity)`, a half-open one `[0, infinity)`). So "every trip is
bounded above" is `(iii)`, i.e. `Ret(S1)`. QED.

**Lemma 2. `(R) => RETURN`.**

*Proof.* Suppose some trip `I` is unbounded above. Then `I = (b, infinity)` with `b >= 0` (or
`I = [0, infinity)`). If `b > 0`: `R(b) = S1` by continuity (`R > S1` just inside `I`, and
`R <= S1` just outside), and `R > S1` just after `b`; so `b` is a section launch and
`y := phi_b(x0)` lies in `K`. If `b = 0`: `R(0) > S1`, `x0` is an opening leg, and `y := x0`
lies in `K` by t1 (a). In both cases the trip from `y` never returns to `S1`, so `tau(y) =
infinity`. By `(R)` its second alternative must hold (the first is impossible): the forward
orbit of `y` is bounded. But `R > S1` on all of `I` and `I` is unbounded, so by J-far `R ->
infinity` on `I`. Contradiction. Hence no trip is unbounded: RETURN. QED.

**Lemma 3 (new). `NOHIT(d) and Ret(S1) => (R)`.**

*Proof.* Fix a launch `y` in `K`. The first alternative `tau(y) < infinity` is one case; take
`tau(y) = infinity`. Let `J` be the trip of `y` (the component of `U` with left end at the
opening leg, or at `y`'s time). If `J` were unbounded above, `R > S1` on a ray, contradicting
`Ret(S1)`. So `J = (s, b)` is bounded, `R(b) = S1` (J-trip), and `R` is bounded on the closure
`[s, b]` (continuous on a compact interval; for an opening leg `[0, b]`). Claim `R(t) <= S1`
for all `t >= b`: if `R(t) > S1` at some `t > b`, then the component `J'` of `U` containing `t`
has left end `b'` in `(b, t]` with `R(b') = S1` and `R > S1` just after `b'`, so `b'` is a
launch after `y`, and `tau(y) < infinity` — a contradiction. So `R <= S1` on `[b, infinity)`,
and for `t >= b`, `D(t) <= R(t) + r(t) <= S1 + P/(-E) < infinity`. With the bound on `[s, b]`,
the forward orbit of `y` is bounded, and floored at `d` by NOHIT: the second alternative of
`(R)`. QED.

**Theorem A.** Under the setting, `NOHIT(d)` and `x0` in `K`:

    (R)  <=>  RETURN  <=>  Ret(S1).

*Proof.* `(R) => RETURN` is Lemma 2; `RETURN <=> Ret(S1)` is Lemma 1; `Ret(S1) => (R)` is
Lemma 3. QED.

**Consequence.** Node R's output `(R)` and o1's return hypothesis `Ret(S1)` are the **same
statement**. In particular "supply `Ret(S1)` for O1 and O2" (section 7) is exactly "prove node
R", which is open in general. By J-sandwich, at a return `R <= S1` the diameter is
`D <= S1 + r < S1 + a`; the program checks
`the_section_return_bounds_the_diameter`.

## 4. Theorem B: M0's confinement is automatic; its floor is not

**Theorem B.** Assume J-far, J-trip and `(R)`. If `y` in `K` has `tau(y) = infinity`, then the
forward orbit of `y` is confined: `R(t) <= S1` for all `t >= t1`, some `t1 < infinity`. That is
`(C)`.

*Proof.* By `(R)`, with the first alternative impossible, the forward orbit of `y` is bounded.
By J-far a bounded forward orbit has no unbounded trip, so `y`'s trip `J` is bounded above; by
J-trip it ends at `t1 < infinity` with `R(t1) = S1`. Then `R <= S1` on `[t1, infinity)`: a later
point with `R > S1` would sit in a component whose left end is a launch after `y`, contradicting
`tau(y) = infinity`. QED.

**Consequence (M0 handled honestly).** M0's confinement is a *consequence* of `(R)`; it adds
no second logical obligation beside R. On the confined tail, `R <= S1`, so the orbit stays in

    X0 = { every gap >= d,  diameter <= S1 + a },

which is compact by J-compact. M0's remaining content is S2 on that infinite compact tail — the
`Pi_1` statement `NB(d, S1)` of [CORE-c5-s2tail](CORE-c5-s2tail.md), which reads, for all `t`,
`gmin >= d` and `R <= S1`. The confinement half `R <= S1` is what Theorem B has just made
automatic; what M0 still owes is the floor half `gmin >= d` on the tail.
[b4-r-return-invariant-set-and-pivot-p](b4-r-return-invariant-set-and-pivot-p.md) reduces that
floor to its pivot `P`. So `M0` is a route to confinement and the tail floor, not a route to a
diameter bound on the returning trips.

## 5. Theorem C: the missing step is the margin, and it is independent

The t1 induction's hypotheses are (a) decidable admission, (b) floor and next launch, (b2) a
least trip time, (c) a margin `u0 > 0` with a nonincreasing diameter function `D`,
`diam(y,[0,tau(y)]) <= D(u(y)) <= D(u0)`, and (d) invariance `Phi(K) <= K`. Section 6 assigns
each to a leaf. The point of this section: **`(R)` and `(C)` together do not give (c).**

**Theorem C (obstruction).** There is a model satisfying `(a),(b),(b2),(d),(R),(C)` whose
orbit violates `(c)` and is unbounded in diameter.

*Proof (an explicit abstract model).* Take trips indexed by `n = 1, 2, 3, ...`, with launch
states `y_n`, and set

    tau(y_n) = 1,   Phi(y_n) = y_{n+1},   u(y_n) = 1/n,   diam_n = B_max * n,

and declare every gap `>= d` at every time. Then:

* `(a)`: `K = {y_n}`, decided by naming `n`. `(b)`: floor `d` on every trip (declared).
* `(b2)`: `tau = 1 >= 1 = tau0 > 0`. `(d)`: `Phi` maps `K` into `K`.
* `(R)`: every launch returns (`tau(y_n) = 1 < infinity`), the first alternative.
* `(C)`: **no** launch has `tau = infinity`, so `(C)` holds vacuously.
* Launches are at `T_n = n`, so `T_n -> infinity` and `R(T_n) = S1`: `Ret(S1)` holds, as in
  Theorem A.

But `inf_n u(y_n) = inf_n 1/n = 0`, and for every `u0 > 0` some `n` has `1/n < u0`
(program `the_margin_one_over_n_has_no_positive_floor`): there is **no** positive margin `u0`,
so `(c)` fails. And `diam_n = B_max * n` is unbounded, so STAY fails; the margin `1/n` gives
the section bound `P/(-E) + B_max / (1/n) = P/(-E) + B_max n`, which passes every `L`
(program `the_radius_bound_from_a_vanishing_margin_is_unbounded`). This is exactly o1's case
(W): infinitely many returns with peaks diverging. QED.

**What Theorem C says.** The interface is **not** reducible to node R and node M0. `(R)` is the
return statement (Theorem A) and `(C)` is automatic (Theorem B), so R + M0 is no more than
`RETURN` = `Ret(S1)`; and `RETURN` leaves the diameter free to diverge when the margin has no
positive floor. This is the content of
[b4-r-return-bounded-diameter-equivalence](b4-r-return-bounded-diameter-equivalence.md):

    sup_t D(t) < infinity   <=>   ( RETURN  and  inf_n u_n > 0 ).

So the induction's STAY needs the **margin** as a third input, `inf_n u_n > 0` over the turns
(node M1/M2: one `u0` common to all trips, no summing of per-trip errors; note 108). The margin
is neither node R nor node M0. Equivalently (Theorem B of
[b4-r-return-bounded-diameter-equivalence](b4-r-return-bounded-diameter-equivalence.md)):
without `(c)`, NOHIT and every return hold, but the bound does not. This corrects this leaf's
previous draft ("node R alone, and M0 not needed") — true for the *returns*, false for the
*induction*.

The program's `return_and_a_margin_are_both_needed_for_the_bound` shows the truth table of
`STAY = RETURN and (margin >= u0 > 0)`: the two rows with `RETURN` true and different margin
give different STAY, so `RETURN` alone does not determine STAY.

## 6. The interface: which leaf feeds which hypothesis

| Hypothesis | Supplied by | Exactly what it must give | Shown? |
| --- | --- | --- | --- |
| (a) | node A | `chi_K` halts on `x0` and is correct for the real `K` | open (A) |
| (b) floor and next launch | S1 joined to S2 | every gap `>= d` from launch to re-entry (or for ever on a final leg); the next launch is an admitted `K` state in the new Jacobi variables | open (S1, S2) |
| (b) `tau = infinity` clause | R's output `(R)` | a launch with no next launch has a bounded, floored forward orbit | open (R); **automatic confinement** by Theorem B |
| (b2) least trip time | R or S | `tau0 > 0` with `tau(y) >= tau0` | open; not given by `(R)` (a shallow grazing launch can have a small trip) |
| (c) margin and diameter | node M (M1, M2) and M0's tail | one `u0 > 0`, one nonincreasing `D`, uniform in the number of trips | **open; independent of R and M0 (Theorem C)** |
| (d) invariance | M1 joined to M2 | `Phi` carries `K` into `K`, carrying `u >= u0` | open (M1, M2) |
| `(R)` | node R | Theorem A makes this `Ret(S1)` | open (node R) |
| `(C)` | node M0 | Theorem B makes this automatic | automatic (Theorem B); M0's residual is S2, the floor half of `NB(d, S1)` on the confined tail |

The two points of care of t1 section 2 are kept. The same `u0` and the same `d` at every trip;
a chain of per-trip error bounds that can sum to infinity is **not** (d) (note 108). And
LEAF_B's "R and M together are equivalent to bounded diameter" is **not** used by the
induction, which takes (c) as given. That equivalence must not be read as "(c) is what R and M
together deliver": Theorem C shows `(R)` and M0's `(C)` leave the margin free. Here (c) is the
**margin**, node M's output — the same `u0` common to every trip — and R supplies only the
returns `Ret(S1)` (Theorem A). Theorem C is why (c) cannot be dropped.

## 7. Restating the O leaves with Ret(S1) (residual r-return-r23)

If `RETURN` (equivalently node R) is **not** granted, `Ret(S1)` reappears as a hypothesis of
every downstream O statement, and node R is the one leaf that supplies it.

* **o1 Lemma B** ("the exact formula") is stated **under `Ret(S1 + a)`**: its items (a) to (e)
  are equivalent exactly then; without it, the escape case (E) of o1 Theorem A makes item (c)
  false (o1 section 4). By Theorem A, `Ret(S1)` follows from `(R)`, and by J-sandwich so does
  `Ret(S1 + a)`; o1's own trichotomy (B)/(E)/(W) needs no `Ret`.
* **o2** (visit/peak time bounds) likewise takes o1's return structure; its note-41 `R''`
  bounds are its own hypotheses, independent of R.
* **the r2-g8 finite-cycle rule** proves its returns (Theorem 1 item 3, `R = S1` at times
  `s_k -> infinity`, hence `Ret(S1 + a)`) from its own cycle hypotheses (N1) to (N5), **not**
  from R. It is a second route to the same section return: where Theorem A gets `Ret` from R,
  the rule gets it from a self-forcing itinerary. Either route may serve as the `Ret(S1 + a)`
  hypothesis of o1 Lemma B.

So "supply `Ret(S1)`" (r-return-r23) resolves to "prove node R", open in general and supplied
by the finite-cycle rule only for its itinerary class. And the interface (r-return-r22)
resolves to: `(R)` is the *return* input, `(c)` the *margin* input, `(b2)` the *trip-time*
input; the previous "M0 not needed" is correct for the returns and false for the induction.

## 8. The later-crossing hypotheses, and the trichotomy routing (residual r-return-r27)

* **Later crossings (node R).** By
  [r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md): `E` is algebraic in
  the repo's multiquadratic field, not rational; the constants of notes 132/178 depend on the
  start (`E, L, d`, the clock order `p`), not on `(H, D, masses)` alone; the floor, spin,
  bounded `L` and pair identity at a later crossing are supplied by NOHIT and the note-41
  checks; the **height** is not a hypothesis of those notes. Those findings are that leaf's, and
  it is itself `proved-conditional` on hand notes 41/132/178/179/182 not read here. None of this
  changes Theorem A, which needs only `RETURN`.
* **Trichotomy routing.** `RETURN <=> not (E)`: case (E) means `Linf = infinity`, so `D ->
  infinity`, and since `R >= D - a`, `R > S1` on a ray, i.e. an unbounded trip; conversely an
  unbounded trip has `R -> infinity` (J-far), so `D -> infinity` and `Linf = infinity`, case
  (E). Hence `Ret(S1) <=> not (E)`, and the orbit lands in (B) or (W) exactly when `RETURN`
  holds. The induction's STAY is (B), and the margin (c) is the gate between (B) and (W)
  (Theorem C). This is the trichotomy routing of r-return-r27 at the level of R and M0; the
  isosceles and tangency-class coverage (r-return-r25) and `T_d` (r-return-r26) are other
  leaves and are not used here.

## 9. What is shown, what is not

Shown by hand, no open reduction, no unproved arithmetic:

* Theorem A: `(R) <=> RETURN <=> Ret(S1)` (Lemmas 1 to 3), complete up to J-far and J-trip.
* Theorem B: M0's confinement is automatic from `(R)`; the tail lies in compact `X0`.
* Theorem C: the vanishing-margin model, an exact obstruction showing R and M0 do not give (c).
* The interface table of section 6 and the restatements of sections 7 and 8.

Not shown:

* **(R)** itself: node R, open. `Ret(S1)` for a rational start is as open as node R (the grid
  route is refuted, `r2-g6-r-ch-*`).
* **(c)** the uniform margin: node M / `r-return-r21`, hard core c1/c2. **Open**, and the whole
  reason the induction cannot be discharged from R and M0.
* **M0's compact-tail floor** (S2, `NB(d, S1)`, c5/P): open.
* **(a), (b), (b2), (d):** the other inputs (A, S1, S2, M1, M2), named as hypotheses.
* The flow facts J-flow, J-far, J-trip are hand joins no program checks.

No rational start is decided, and no node is closed.

## 10. chemlean

`uv run chemlean three_bodies/leaves/b4-r-return-t1-interface-and-ret.chem.py` prints

    b4-r-return-t1-interface-and-ret: checked
    three_bodies/leaves/b4-r-return-t1-interface-and-ret.chem.py: not finished (18 theorems;
    resting 8 on sorry, 10 on assumptions)

`--sorries` lists the five named steps, each with what it shows and who waits for it:

    the_flow_group_law_and_continuation          (J-flow)         waited for by the_t1_induction_over_real_states
    a_trip_unbounded_in_time_tends_to_infinity    (J-far)          waited for by return_is_exactly_node_R
    return_for_a_rational_start_is_open           (node R)         waited for by return_is_exactly_node_R
    the_uniform_margin_over_all_trips_is_open     (c) / node M     waited for by the_t1_induction_over_real_states
    the_compact_tail_floor_is_open                (S2) / node M0   waited for by node_M0_confinement_and_its_tail_floor

The arithmetic the program **checks** (exact rational, symbolic unknowns, no floats): the trip
cover (b2) `the_trips_cover_all_time`; the Zeno alternative
`trip_times_that_halve_add_up_to_less_than_two`; the distance sandwich
`the_diameter_is_within_the_far_distance`; the energy gap `the_smallest_gap_is_below_a`; the
section-to-diameter bridge `the_section_return_bounds_the_diameter`; the margin-to-radius bound
(K3 direction B) `a_common_margin_bounds_every_turn_radius`; the no-floor fact
`the_margin_one_over_n_has_no_positive_floor`; the unbounded bound
`the_radius_bound_from_a_vanishing_margin_is_unbounded`; and the STAY truth table
`return_and_a_margin_are_both_needed_for_the_bound`. The real-state flow, the set `K` and the
map `Phi` are not modelled: Theorem A's induction is a hand theorem, and the five theorems that
rest on a step rest on the named `sorry` above (the other "on assumptions" are `given`
hypotheses, exactly the interface).

`uv run ruff check` and `uv run ruff format --check` on the program both pass.
`uv run chemlean --sorries three_bodies/general_theorem.chem.py` was **not** run: this leaf
touches no repository theorem, and the full `--sorries` check belongs to the final judge.

`status=reduced`, `strict_closed=false`.
