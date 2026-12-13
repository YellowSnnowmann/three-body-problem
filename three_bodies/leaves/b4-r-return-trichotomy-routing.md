# b4-r-return-trichotomy-routing: the per-start trichotomy, verified, with the margin's scope and the thin-certificate obstruction

Serves nodes R and M0 of `LEAF_B.md` (the cross-node assembly), and covers the inventory residual
**r-return-r27** (the per-start trichotomy routing and J-margin). Program:
[`b4-r-return-trichotomy-routing.chem.py`](b4-r-return-trichotomy-routing.chem.py).

**Status: proved-conditional**, `strict_closed = false`. The routing lemma is proved sound and
complete up to the named hand joins below. The margin that M1 consumes is discharged without H and
without any set `J`; the `J` clause of (i) is the certificate question, not extra dynamical content.
The program prints `routing: ok`; `--sorries` lists exactly five named steps, of which the routing
uses two (J1, J2) and the measure obstruction uses two more (J-Liouville, J-Baire).

This note proves the lemma as posed:

> **Routing lemma.** Under M1's hypotheses, exactly one of the following holds for the start:
> **(i)** bounded diameter, with a common margin `u* > 0` at every **far** turn, and (optionally) a
> compact forward-invariant `J` containing the start; **(ii)** fixed-pair OS+ (node O); **(iii)**
> `S -> infinity` (nodes R and P).

It also proves the routing is **sound** (each alternative feeds the exact interface of its
destination node) and **complete**. It classifies **no** rational start (section 8).

**What this revision adds.** (a) **Correction of the interface.** c2-m1-c4 states its (i) as
"`u >= u*` at every turn". That is not obtainable and is false at an interior turn (`R < S1`), where
`u = -E_outer` can be negative (section 5); the correct object is the **far**-turn margin, which is
what M1 consumes. (b) **Correction of a limit claim.** `|diam - R| <= r <= P/e` transfers
finiteness and divergence between `diam` and `R`; it does **not** make the values of `limsup` or
`liminf` equal (section 1; this corrects o1 Claim 1's phrasing and the previous version's).
(c) **Reduced dependencies.** The orbit margin follows from `B` and J1 alone — no `J`, no
continuation (J2), no `RETURN` (section 4). (d) **A precise obstruction to strict closure**: J1 is
vector analysis, J2 is ODE continuation, J-Liouville/J-Baire are measure theory; all three lie
outside chemlean's ordered-real language, so `strict_closed = false` is forced, not accidental
(section 10).

## Joins made by reading, and sources

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (nodes R, M0, M1; the B table; "R and M together are bounded diameter"), `CONTINUE.md`, `ROUND2.md`, `leaves/README.md` | read |
| `c2-m1-c4-rescope-node-m1.md` and its `.chem.py` | **read in full.** The per-start statement of M1, its Theorem 1 (trichotomy), Theorem 2 (interior dichotomy), Theorem 3 (no open certificate), and its joins J-Liouville, J-cont, J-Baire, J-margin, J-a4 |
| `CORE-c2-m1.md` | **read in full.** The core statement (M1's `J` is "by a finite exact test"), the verdict that c4's trichotomy is the round's most useful output, and "M1 for one orbit holds exactly when `sup_n R_n < infinity`" |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` | **read in full.** Sections 1 to 5 are the spine of sections 3 here: the Jacobi split, the radial equation at a turn, the pointwise sandwich, both directions of the diameter/margin equivalence, and its correction 3 (interior turns) |
| `o1-rational-peak-obstruction.md` | **read in full.** Claim 1 (`|D - R| <= r`) is section 1 here (with its limit claim corrected); Theorem A is the B/O/P split |
| `m0-confinement-bound.md`, `m0-dichotomy-last-trip.md` | **read in full.** The gap bound `g <= P/e`, the trip facts F1 to F4, and the opening leg |
| `m0-tail-spin-floor.md` | **read in full.** Theorem A (existence of `J` is `NOHIT(d)`), Theorem B (the exact shape of `J`), Corollary B' (no strict barrier). Transferred into section 9 |
| [b4-r-return-diameter-trichotomy-assembly](b4-r-return-diameter-trichotomy-assembly.md) (+ `.chem.py`) | **read in full.** Prior work on the same residual; agrees; superseded where this note is sharper |
| [b4-r-return-bounded-diameter-equivalence](b4-r-return-bounded-diameter-equivalence.md) | **read in full.** The equivalence from the other side. It proves direction (=>) with a **sharper** input (its (K), the deep-turn bound `T_Y <= B_k/(4R)`, from the global spin bound) than the radial equation used here (`T_Y <= 32 B_k/(49R)`); this is a strengthening, not a disagreement, since the routing only needs a positive margin and the radial equation already gives `104/441` |
| `r2-g4-ledger-K6-...md` (Theorem S, Corollary E) | **quoted through K3 and the assembly, not read.** Only positivity is used, so K3's weaker `104/441` serves. Nothing rests on it |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` (Lemmas 3.1 to 3.3) | **quoted through the assembly, not read.** The far set has a strict nearest pair |
| GMPS (arXiv 2207.14351), K6 Theorem S, Herman (ICM 1998); Liouville, Baire, ODE continuation | **quoted / textbook, not read.** Named where load-bearing: GMPS/K6 for the certificate bar (section 9), Liouville and Baire for the measure obstruction (section 9), continuation for J2 |

No float run is used. Nothing rests on a source that was not read.

Joins that no program checks (named `sorry`s are marked):

1. **J1.** The vector facts of a turn (K3 sections 1 and 2): the Jacobi split
   `E = E_pair + E_outer`, so `u = E_pair - E = -E_outer`; the distance bounds `R - r <= d_i, d_j <=
   R + r` for `R > r`; the radial equation at a turn `f R'' = f h^2/R^3 + Yhat.F_k`; and the
   smoothness convention (an interior maximum of `R` is a turn, `R' = 0`, `R'' <= 0`). Hand; named
   `sorry` `the_vector_facts_of_a_turn`. Used by sections 3 to 5.
2. **J2.** Continuation (J-cont): a solution kept in a compact collision-free set with gaps `>= d`
   exists for all `t >= 0`, and the flow is continuous there. Textbook; named `sorry`
   `continuation_on_a_compact_gap_floor_set`. Used by the `J` clause of (i) only, **not** by the
   orbit margin.
3. **J3.** `|diam - R| <= r <= P/e` (o1 Claim 1 with the gap bound of m0-confinement-bound). Read.
   The `|diam - R| <= r` half is used by sections 1, 6, 7; the gap bound `r <= P/e` by sections 3, 4
   (Lemma 3.3, Lemma 4.2).
4. **J4.** m0-dichotomy F2, F3, F4: a bounded trip with right end `b > 0` ends at `R = S1`; an
   unbounded trip has `R' > 0` and `R -> infinity`; the opening leg is the one bounded trip that may
   lack a turn. Read. Used by sections 6, 7.
5. **J5.** The definitions (`u`, turn, trip, `RETURN`, `Ret(S1)`, `diam`, `B_k`, `B_min`, `B_max`,
   `S1`). Read, not re-derived.
6. **J-Liouville, J-Baire.** (Section 9 only.) Liouville volume preservation and Baire category.
   Textbook; named `sorries` `liouville_flow_preserves_volume` and `baire_category`. **Not used by
   the routing.**
7. **J-a4.** (Section 9 only.) c2-m1-c4 Theorem 3 and its a4 (GMPS conjugacy, uniform control, K6
   Theorem S). Quoted. **Not used by the routing.**

## 0. Setting and the corrected statement

`G = 1`. Masses `m_1, m_2, m_3 > 0`, centre-of-mass frame, `E = -e < 0`. **NOHIT(d):** every pair
distance is `>= d > 0` for all `t >= 0`, so the motion is global and smooth. `P = m_1 m_2 + m_1 m_3
+ m_2 m_3`, `S1 = 8 P/e`.

For a time `t`: `{i,j}` is a nearest pair (smallest gap `g = r_ij`), `k` the third body, `c_ij` the
mass-weighted pair centre, `R = |x_k - c_ij|`, `E_pair` the two-body energy of `{i,j}`, and
`E_outer = E - E_pair`, so `u = E_pair - E = -E_outer`. `B_k = m_k(m_i + m_j)`, with `B_min <= B_k
<= B_max`. `diam(t)` is the largest of the three gaps. A **far turn** is a time with `R >= S1`,
`R'(t) = 0`, `R''(t) <= 0` for the pair. An **interior turn** is the same with `R < S1`. A **trip**
is a maximal interval of `{t : R(t) > S1}`. **`RETURN`** is: no trip is unbounded above.
**`Ret(S1)`** is: `diam <= S1 + P/e` at arbitrarily large times (equivalently `R <= S1` at
arbitrarily large times, by J3).

**M1-hyp** (c2-m1-c4). Masses, `G`, an exact start `x0`, `E < 0`, NOHIT(d), the same inner pair at
every turn, no positive-speed escape, and `x0` outside `Z_delta`. The routing below uses only
`E < 0`, NOHIT(d) and the trip structure.

**The three alternatives**, for the orbit of `x0`:

* **(i)** `sup_t diam(t) = D < infinity`, and `u >= u* := 104 B_min/(441 D) > 0` at every far turn.
  (Optionally, and only when wanted: a compact set `J` with `x0` in `J`, forward invariant, all gaps
  `>= d` on `J`, and the same `u*` at every far turn of every orbit in `J`.)
* **(ii)** fixed-pair OS+: `limsup diam = infinity` and `liminf diam < infinity`.
* **(iii)** `S(t) := diam(t) -> infinity`.

**(i) as c2-m1-c4 writes it is corrected here.** Its (i) asks `u >= u* > 0` "at every turn" and a
"compact forward-invariant `J`". Two repairs. First, the margin is available only at **far** turns
(section 5). Second, the `J` clause carries no dynamical content beyond NOHIT(d) plus a diameter
bound (section 4); it is a certificate object, and it is stated as optional.

## 1. The diameter and the far-body distance share finiteness

**Lemma 1.1.** `|diam(t) - R(t)| <= r(t) <= P/e` at every time (J3). Hence each of the following
holds, and no statement is made about the *values* of the limits:

    limsup diam < infinity  <=>  limsup R < infinity;
    limsup diam = infinity  <=>  limsup R = infinity;
    liminf diam = infinity  <=>  liminf R = infinity;   diam -> infinity  <=>  R -> infinity.

*Proof.* o1 Claim 1 (read): the pair centre lies on the segment `[x_i, x_j]` of length `r`, so
`R - r <= |x_k - x_i|, |x_k - x_j| <= R + r` and `diam = max(r, |x_k - x_i|, |x_k - x_j|)`, giving
`|diam - R| <= r`. The sharp gap bound `r <= P/e` is m0-confinement-bound (a). A perturbation bounded
by the constant `P/e` transfers **finiteness and divergence** between `diam` and `R` (if `limsup R <
infinity` then `limsup diam <= limsup R + P/e < infinity`, and conversely), but two functions within
a bounded additive error need not have equal `limsup` or equal `liminf`. `[]`

**Correction.** o1 Claim 1 and the previous version of this note say `diam` and `R` have "the same
limsup and the same liminf". That is too strong: `R = 2 + sin t`, `diam = 2 + sin t + cos t` differ
by `|cos t| <= 1`, yet `limsup R = 3 != 2 + sqrt 2 = limsup diam`. Only the finiteness/divergence
content above is used, and it is what the routing needs.

Program: `a_bounded_perturbation_shares_finiteness` (finite model of the transfer).

## 2. The partition is total and exclusive

Watch `limsup diam` and `liminf diam` in `[0, infinity]`, with `liminf <= limsup`. The patterns that
respect the order are `(finite, finite)`, `(infinite, finite)`, `(infinite, infinite)`. Define

* **B:** `limsup diam < infinity` (bounded diameter);
* **O:** `limsup diam = infinity` and `liminf diam < infinity`;
* **P:** `liminf diam = infinity` (`diam -> infinity`).

**Lemma 2.1.** Exactly one of B, O, P holds for each orbit. (o1 Theorem A; pure order logic.)

Program: `the_b_o_p_partition_is_total_and_exclusive`.

## 3. The margin is the negated outer energy, and the far-turn sandwich

**Lemma 3.1 (the identity).** `E = E_pair + E_outer` (Jacobi split, J1) gives `u = E_pair - E =
-E_outer`. So a positive margin at a turn is exactly a negative outer energy there.

Program: `the_margin_is_the_negated_outer_energy`.

**Lemma 3.2 (the far-turn sandwich, K3 section 3).** At a turn with `R >= 8 r`,

    104 B_k / (441 R) <= u <= B_k / (R - r),    equivalently   -B_k/(R - r) <= E_outer <= -104 B_k/(441 R).

*Proof.* Potential: `d_i, d_j <= R + r <= 9R/8` gives `m_k(m_i/d_i + m_j/d_j) >= 8B_k/(9R)`. Kinetic:
the radial equation (J1) gives `(f/2)|Y'|^2 <= B_k R/(2(R-r)^2) <= 32 B_k/(49 R)` when `R - r >= 7R/8`.
Subtract: `8/9 - 32/49 = 104/441`. `[]`

Programs: `the_turn_sandwich_constant_is_what_the_md_says`, `the_pointwise_far_turn_sandwich`,
`the_outer_energy_is_negative_at_a_far_turn`.

**Lemma 3.3 (far turns have a strict nearest pair).** Beyond `S1`, `r = g <= P/e = S1/8 <= R/8`, so
`R >= 8r` and the other two gaps are `>= R - r >= 7R/8 > r`: the nearest pair is strict.

Program: `a_far_turn_has_a_strict_nearest_pair`.

## 4. (i) is B, with the margin, and with no H and no J

**Lemma 4.1 ((i) => B).** If (i) holds then B holds. If the `J` clause is present, `J` is compact and
`diam` is continuous on the collision-free states, so `diam <= D(J) := sup_J diam < infinity`, and
the orbit lies in `J`; without the `J` clause, `D < infinity` is the first clause of (i) itself. `[]`

Program: `a_compact_forward_invariant_set_forces_a_bounded_diameter`.

**Lemma 4.2 (B => the orbit margin, J1 only).** If `sup_t diam = D < infinity`, then every far turn
of the orbit has `u >= 104 B_min/(441 D) > 0`.

*Proof.* At a far turn `R >= S1` and `R >= 8r` (Lemma 3.3), so Lemma 3.2 gives `u >= 104 B_k/(441 R)
>= 104 B_min/(441 R)`. And `R <= diam <= D`. `[]`

No `J`, no continuation (J2) and no `RETURN` appears: the diameter bound is the first clause of (i).
This discharges c2-m1-c4's join J-margin (its open point 4, "I did not check that K3's safe-prefix
hypothesis holds uniformly over `J`") **for the orbit**, with the corrected hypothesis "the orbit's
diameter is bounded", not H. It agrees with the assembly's Lemma 6.1 and with CORE-c2-m1's "M1 for
one orbit holds exactly when `sup_n R_n < infinity`".

Program: `the_orbit_margin_needs_only_the_diameter_bound`.

**Lemma 4.3 (B => the `J` clause, optional, J2).** If `sup_t diam = D < infinity`, let `J` be the
closure of the forward orbit of `x0`. Positions are bounded by `D` (each body is within `D` of the
others); velocities are bounded because `E = T - U = -e` gives `T = U - e <= U <= P/d`, so `T <=
P/d`; hence `J` is compact. Gaps `>= d` pass to `J` (a closed condition), and `x0` is in `J`. By J2
the flow is defined and continuous on `J`, so `J` is forward invariant and Lemma 4.2's margin holds
on every orbit in `J`.

Program: `the_kinetic_energy_is_at_most_P_over_d`.

**The `J` clause is not dynamical content.** By m0-tail-spin-floor Theorem A (read), the set
`J*(d) = {x : the forward orbit is defined and all gaps are >= d}` is forward invariant, closed, and
contains `x0` **iff** NOHIT(d) — a hypothesis of M1-hyp. So "there is a forward-invariant `J` with
gaps `>= d` containing `x0`" is equivalent to NOHIT(d); all the content is in how `J` is *specified*
("by a finite exact test", CORE-c2-m1). The compactness here comes from the diameter bound, and the
forward invariance from J2. Neither is a statement about M1's margin. This is why (i) is stated with
the `J` clause optional.

**Theorem 4.4.** `(i) <=> B`. (i) supplies the M1 margin `u* = 104 B_min/(441 D) > 0` at every far
turn of the orbit. Class B is exactly the case where M1 holds.

## 5. The margin's scope: far turns only (correction of the interface)

**Lemma 5.1.** At an interior turn (`R < S1`) the sign of `u` is not determined by the far-turn
route. By Lemma 3.1, `u = -E_outer`, so `u < 0` exactly when the outer body is instantaneously
unbound (`E_outer > 0`). The lower side of Lemma 3.2 needs `R >= 8r`, which the gap bound gives
beyond `S1` and does not give at an interior turn.

Program: `an_interior_turn_can_carry_a_negative_margin`.

**Correction.** c2-m1-c4's (i) asks `u >= u*` at "every turn". K3 section 6 correction 3 (read)
already says of interior turns: "Nothing is claimed for them ... `u` there can be negative, since the
far body is not far." So the literal all-turn margin is not obtainable, and it is false whenever an
interior turn has `E_outer > 0`. The routing takes the **far**-turn margin. This is not a weakening
of M1: the end-state counts a turn as a time with `R' = 0` **and `R > S1`** (m0-dichotomy J4, read),
and only far turns are turns of trips, so the far-turn margin is exactly what M1 consumes. The
all-turn reading would need a separate, and in general false, statement.

## 6. (ii) is O, and it feeds node O

**Lemma 6.1 ((ii) => `RETURN` and `Ret(S1)`).** In class O, no trip is unbounded above (`RETURN`),
and `R = S1` at infinitely many times (so `Ret(S1)`).

*Proof.* By Lemma 1.1, `liminf R = infinity` would contradict `liminf diam < infinity`; so `R` does
not tend to infinity. If a trip `T` were unbounded above, m0-dichotomy F3 (J4) gives `R' > 0` on `T`
and `R -> infinity` on `T`, hence `diam -> infinity` there (Lemma 1.1), contradiction. So every trip
is bounded: `RETURN`. In class O `limsup diam = infinity`, so by Lemma 1.1 `limsup R = infinity` and
`R > S1` at infinitely many times: there are infinitely many trips. Each bounded trip with right end
`b > 0` ends at `R = S1` (m0-dichotomy F2, J4), and the opening leg ends at `R = S1` too, so `R = S1`
at infinitely many times. For `Ret(S1)` no accumulation statement is needed: if `R > S1` for all
`t >= T`, then `{t >= T}` lies in one trip, which is unbounded above; F3 gives `R -> infinity` on it,
so `liminf diam = infinity`, contradiction. Hence `R <= S1` at arbitrarily large times, and there
`diam <= R + P/e <= S1 + P/e` (J3): `Ret(S1)`. `[]`

**Lemma 6.2 ((ii) => `inf u_n = 0`).** In class O, `inf_n u_n = 0` over far turns, and `u_n > 0`
there.

*Proof.* By Lemma 6.1, `RETURN` holds, so every trip is bounded. If the turn radii were bounded by
some `C`, then on a bounded trip the maximum of `R` is at a turn (m0-dichotomy F1: `R` is strictly
concave on a trip, so it has at most one turn, and F2: a bounded trip that is not the opening leg
has the value `S1` at both ends), and the opening leg is bounded by `R(0)` (F4: it has no turn and
`R'(0) < 0`, so `R` decreases on it); off the trips `R <= S1`. So `R`, and hence `diam` (Lemma 1.1),
would be bounded, contradicting `limsup diam = infinity`. So there are far turns with
`R_n -> infinity`. Along them the upper side of Lemma 3.2 gives `u_n <= B_max/(R_n - r) <=
B_max/(R_n - P/e) -> 0`; the lower side gives `u_n > 0`. So `inf_n u_n = 0`, not attained. `[]`

**Theorem 6.3.** `(ii) <=> O`, and O supplies node O's exact interface: infinitely many returns
(`O1`'s `Ret(S1)`), no final outward leg (`RETURN`), and vanishing relative margin (`inf u_n = 0`,
so a divergent peak subsequence exists, `O2`).

Program: `a_vanishing_margin_along_a_divergent_turn_sequence`.

## 7. (iii) is P, and it feeds node R

**Lemma 7.1 ((iii) => `not RETURN`).** If `diam -> infinity`, then `R -> infinity` (Lemma 1.1), so
`R > S1` for all large `t` and the far set `{R > S1}` contains all large `t`; its last component is
unbounded above, a final outward leg. By m0-dichotomy F3 (J4) `R -> infinity` on it. So
`not RETURN`. `[]`

**Theorem 7.2.** `(iii) <=> P`, and P supplies node R's interface: a last outward leg with no
return, which `P1` to `P3` are built to recognise.

## 8. The routing theorem

**Theorem 8.1 (routing; sound and complete).** Under M1-hyp exactly one of (i), (ii), (iii) holds,
and:

* (i) `<=> B`, and supplies the M1 margin `u* > 0` at every far turn (Theorem 4.4);
* (ii) `<=> O`, and supplies node O's interface `RETURN` + `Ret(S1)` + `inf u_n = 0` (Theorem 6.3);
* (iii) `<=> P`, and supplies node R's interface: a final outward leg (Theorem 7.2).

*Proof.* **Completeness** is Lemma 2.1: B, O, P partition the orbits, and Theorems 4.4, 6.3, 7.2
identify (i), (ii), (iii) with B, O, P. **Soundness** is Theorems 4.4, 6.3, 7.2: each alternative
is a valid input to its destination node, with the destination's own hypothesis met (`u* > 0`;
`RETURN` + `Ret(S1)` + `inf u_n = 0`; `not RETURN`). **Exclusivity** is Lemma 2.1: the alternatives
are disjoint. `[]`

Program: `the_routing_class_is_total_and_exclusive_sound`. The routing makes the per-start M1
question exact: M1 holds iff the start is in class (i). It is a routing, not a proof: it does not
decide which class a given start belongs to (section 11).

## 9. The measure obstruction: a region certificate is thin (Liouville)

The routing's only non-logical ingredients are the far-turn sandwich (J1, Lemmas 3.1 to 3.3) and,
for the optional `J` clause, continuation (J2). Neither Liouville nor Baire appears in the routing.
They appear here, as the *obstruction* to a region-type certificate of (i). The statements are
m0-tail-spin-floor Theorems A, B and Corollary B' (read in full); this section records them as the
routing's certificate-side interface and marks the two textbook joins they need.

**Theorem 9.1 (m0-tail-spin-floor Theorem B; thinness of `J`).** Let `J` be compact, forward
invariant, gaps `>= d` on `J`, and let `mu` be the Liouville measure on the regular part of the
energy level, `mu(J)` finite. Put `J_inf = cap_{t>=0} Phi_t(J)`. Then `Phi_t(J)` decreases to
`J_inf`; `mu(J \ J_inf) = 0` (J-Liouville, `Phi_t` injective); `Phi_s(J_inf) = J_inf` for all `s`,
invariant in both time directions, every point of `J_inf` has gaps `>= d` for all `t in R`; and if
`J` is the closure of its inside then `J = J_inf`. Consequently a start `x0` whose orbit has a gap
`< d` at some earlier time cannot lie in a region-type `J` at all (there `J = J_inf`, and every point
of `J_inf` has gaps `>= d` for all `t in R`); for a general `J` it lies in `J \ J_inf`, a `mu`-null
set: the certificate `J` is **thin**.

**Corollary 9.2 (m0-tail-spin-floor Corollary B'; no strict barrier).** If `J` is as above with
`mu(J) > 0` and `B : J -> R` is continuous with `B(Phi_t x) <= B(x)`, then `B(Phi_t x) = B(x)` for
`mu`-almost every `x in J`. So a strictly decreasing Lyapunov certificate cannot exist on a set of
positive measure; a funnel certificate lives only on null sets.

Programs (finite toys of the two statements): `a_kept_finite_measure_leaves_no_loss`,
`a_descending_finite_certificate_is_constant`.

**The interior dichotomy (c2-m1-c4 Theorem 2c), stated but not used.** Let `W` be a non-empty open
set of starts on which every start is in class (i) for some `d`. Then some `K_{n,m} = {E <= 0, gaps
>= 1/m, S <= n}` has interior in `W`, and that interior is a non-empty open set of non-wandering
points. Its proof uses J2 (continuation) and J-Baire: `W` lies in the countable union of the closed,
forward-invariant, compact `K_{n,m}`, so some `K_{n,m}` has interior in `W`; then a finite-measure
pigeonhole argument (J-Liouville) makes that interior non-wandering. It is **not** part of the
routing: the routing is a case split, while this bounds what a certificate of (i) can look like. The
**bar on open certificates** (c2-m1-c4 Theorem 3, from its a4 and GMPS, J-a4) is further still from
the routing and is left to the c2 fleet.

## 10. Why `strict_closed = false` is forced, not accidental

Strict closure of this lemma would need J1, J2, J-Liouville and J-Baire to be shown, with no `sorry`.
They cannot be, inside this repo's proof system:

* **J1** is vector analysis and calculus: the Jacobi split of the energy, the distance bounds via the
  triangle inequality, the radial equation `f R'' = f h^2/R^3 + Yhat.F_k` at a turn, and the
  smoothness convention. chemlean's language is ordered real arithmetic on scalar unknowns, and a
  vector can be carried as a tuple of scalars: a polynomial identity such as the Jacobi split, and
  the distance bounds as squared comparisons, are checkable in components (the sibling leaf
  `b4-r-return-bounded-diameter-equivalence.chem.py` checks both). What chemlean has no language for
  is the **calculus**: no derivatives, so the radial equation (`R''`) and "an interior maximum of `R`
  is a turn" are not expressible. The program checks the *arithmetic consequences* of the scalar
  inequalities (and does), not the calculus that produces them.
* **J2** is the ODE continuation theorem (existence of the flow for all `t >= 0` on a compact
  collision-free set, and its continuity). This is a limit/compactness statement, not a polynomial
  or affine inequality; chemlean's motion prover (`reaches`, `arrival`) follows a prescribed motion
  from a box to a goal with bounded error, not this existence theorem.
* **J-Liouville, J-Baire** are measure and category theory.

So the program must name J1, J2, J-Liouville, J-Baire as `sorry`, and the strict rule ("no `sorry`,
no join made only by reading") leaves `strict_closed = false`. This is a precise obstruction, not a
gap in the routing argument: the routing itself is a complete hand proof (sections 1 to 8) whose only
external inputs are J1 and J2, and J-margin has been reduced to J1 alone (Lemma 4.2).

## 11. What is open: no rational start is classed

The routing classifies no start. Whether a given rational start is (i), (ii) or (iii) is open, and it
is the hard core c2:

* A certificate that the start is (i) must be **non-open** (section 9, c2-m1-c4 Theorem 3, and the
  thinness of Theorem 9.1): an exact periodic orbit, an exact torus, a bounded piece of a hyperbolic
  set — a thin `J`.
* An exact (ii) witness needs O1's returns and O2's divergent peaks (node O); `CORE-c5-s2tail` shows
  no rational start of kind O.
* An exact (iii) witness needs P1 to P3 (node R/P); `CORE-c3-p2` shows no open test can accept it.

This is T3 coverage of `LEAF_B.md` and the hard core c2/c3/c5. It is the named `sorry`
`rational_starts_are_classified_by_a_certificate_or_witness`, open, not made smaller here.

## 12. What the program checks, and its sorries

`uv run chemlean three_bodies/leaves/b4-r-return-trichotomy-routing.chem.py` prints

    routing: ok

followed by `not finished (21 theorems; resting 5 on sorry, 11 on assumptions)`. It checks, exactly
and symbolically (no floats): the identity `u = -E_outer`; the turn-sandwich constant `8/9 - 32/49 =
104/441 > 0`; the pointwise far-turn sandwich `104 B/(441 R) <= u <= B/(R - r)` and its outer-energy
form `E_outer <= -104 B/(441 R)`; the strict-nearest-pair inequality (`R >= 8r`, other gaps
`>= 7R/8`); that an unbound outer state gives `u < 0` (the interior-turn correction); the orbit
margin from the diameter bound alone; the kinetic bound `T <= P/d`; the finiteness transfer
`|diam - R| <= c`; the arithmetic that a divergent turn sequence has `u_n <= 2 B_max/R_n -> 0`; the
totality and exclusivity of B/O/P; the routing soundness table; and the two finite toys of Liouville
Theorem B.2 and Corollary B'.

`uv run chemlean --sorries three_bodies/leaves/b4-r-return-trichotomy-routing.chem.py` lists exactly
five steps:

* `the_vector_facts_of_a_turn` — J1. Hand, K3 sections 1 and 2. **Used by the routing.**
* `continuation_on_a_compact_gap_floor_set` — J2. Textbook. **Used by the optional `J` clause only.**
* `liouville_flow_preserves_volume`, `baire_category` — J-Liouville, J-Baire. Textbook. **Used only
  by section 9.**
* `rational_starts_are_classified_by_a_certificate_or_witness` — T3, open, section 11. **Not used by
  the routing.**

`uv run ruff check` and `ruff format --check` on the program pass.

## 13. Summary

* **Proved-conditional (on J1, J2):** the routing lemma — exactly one of (i), (ii), (iii) under
  M1-hyp, sound and complete (Theorem 8.1); `(i) <=> B` with the M1 margin (Theorem 4.4); `(ii) <=>
  O` with node O's interface (Theorem 6.3); `(iii) <=> P` with node R's interface (Theorem 7.2).
* **Discharged:** J-margin (c2-m1-c4 join J-margin and open point 4) without H **and without any set
  `J`**, by Lemma 4.2, resting on J1 alone.
* **Corrected:** the margin is a far-turn object, not an all-turn one (section 5); `diam` and `R`
  share finiteness, not the values of their limits (section 1).
* **Placed on the right claim:** Liouville and Baire (J-Liouville, J-Baire) belong to the
  certificate-side obstruction (section 9), not the routing.
* **Precise obstruction:** the calculus inside J1 (the radial equation and the smoothness
  convention), J2 (continuation), J-Liouville/J-Baire (measure) are outside chemlean's language, so
  strict closure is impossible in-repo (section 10). The polynomial parts of J1 (the Jacobi split,
  the distance bounds) are checkable in components and are not the obstruction.
* **Open:** the classification of a given rational start (section 11). No rational start is decided.
* `status = proved-conditional`, `strict_closed = false`.
