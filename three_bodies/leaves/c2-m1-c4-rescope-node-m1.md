# c2-m1-c4: what node M1 can ask for, per start

Serves c2-m1, node M1 of `LEAF_B.md`. Program:
[c2-m1-c4-rescope-node-m1.totum.py](c2-m1-c4-rescope-node-m1.totum.py)
(runs; 16 theorems, 5 named sorries listed by `--sorries`).

## Status

**proved-conditional, with three corrections to the statement.** The trichotomy is proved
(a logic split, plus one margin join). The interior dichotomy is proved by hand from Liouville
and Baire. The bar on open certificates is proved from c2-m1-a4, so it rests on GMPS as a4 does.
Nothing here proves M1, and nothing here refutes it for a rational start.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `c2-m1-a4-no-open-certificate-near-the-horseshoe.totum.py` (docstring, Lemma A4, the corollary) | **read in full.** Used for part 3. |
| `c2-m1-a3-fixed-pair-oscillatory-orbit-exists.md` | read to line 80 (what GMPS states, corrections). |
| GMPS, arXiv:2207.14351, Thm 1.3, 1.4 | **statements read, as quoted by a3 and a4. Proofs not read.** |
| `r2-g4-ledger-K6-...md` (Corollary E, Theorem S) | read in part (joins list, Corollary E, sandwich). |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` | **header and joins read only.** Used as one named sorry. |
| `r2-g9-t3-chazy-partition.md` | read to Section 2. The partition is re-proved here; its part (b) is not used. |
| `LEAF_B.md`, `ROUND2.md` (g2-m1, the hard core list) | read. |
| `the_end_state.totum.py` | **not read.** "STAY iff margin" is taken from `LEAF_B.md` and K3/K6. |
| lemmas c2-m1-a1 and c2-m1-c1 of this plan | **not in this worktree, not read.** Nothing rests on them. The part of c1 that is used (the interior case) is proved in Section 3. |
| Herman's question (open sets of non-wandering points; ICM 1998) | **quoted, not read.** I do not know its exact wording. The lemma states its own conclusion, "a non-empty open set of non-wandering points", and does not use the name for anything. |
| Liouville, Baire, ODE continuation | textbook, recalled, not read. Named sorries. |

Note on the program: `a_compact_forward_invariant_set_forces_class_b`, the finite models, and
`an_open_certificate_..._is_unsound` check only the logic shape (a bound implies a bound, a finite
cell model). The real content of Sections 2 to 4 is the hand proof plus the five sorries.
Also, "open certificate implies (i)-starts open" uses that a certified margin with NOHIT and no
escape gives bounded diameter (the converse reading of Section 2, a hand join, not a sorry).

Joins that no program checks:

1. **J-Liouville.** The flow preserves the Liouville volume, and on a regular level the Liouville measure of the level. Sorry.
2. **J-cont.** A solution kept inside a compact set of collision-free states with gaps at least d exists for all t >= 0, and the flow is continuous there. Sorry.
3. **J-Baire.** Sorry.
4. **J-margin.** Under NOHIT(d) and E < 0, a bound on the diameter over a set gives one lower bound on the margin u at every turn of every orbit in it (K3, K6 Corollary E). Sorry. K3 is itself conditional on H and RETURN. I have not re-checked that its hypotheses hold on a compact J.
5. **J-a4.** Everything a4 rests on (GMPS conjugacy and uniform control on X, K6 Theorem S). Sorry.
6. **J-def.** "Common margin" means inf over all turns of u is positive. "Turn" is as in K3, join 3. A kink turn at a pair switch is not covered. Under a fixed inner pair there are none.
7. **J-open.** Definition D-open below. It is a reading of "open in the start".

## 1. The statement as posed, and what is wrong with it

Hypotheses, called M1-hyp: masses, G, exact start x0, E < 0, NOHIT(d) for all t >= 0 (all three gaps stay at least d), the same inner pair at every turn, no positive-speed escape (the promise of F2), and x0 outside Z_delta.

Faults of the posed text.

* **"Fixed-pair set".** The set J in (i) should not carry a pair clause. The pair at every turn is a property of the orbit of x0, and it is given by M1-hyp. Whether every orbit in the closure of the forward orbit keeps the same pair at its turns is not shown (a limit of turns can be a degenerate turn or a tie). Nothing below needs it. So (i) says "compact forward-invariant J with a common margin", and the pair clause is dropped.
* **"Outside Z_delta".** It is not used. The partition holds for every start. Outside Z_delta only the reading changes: there is no open certificate of (i) (Section 4), while inside the band the polar leaves H may give one. I do not claim that.
* **"c1 says thin or Herman".** Stated as a dichotomy for J, and made local, in Section 3. The list "KAM torus, periodic orbit, bounded part of a hyperbolic set" is a list of examples of thin J. It is not a classification and I do not prove it.
* **"Last outward leg".** In Section 2, (iii) is "S(t) tends to infinity". By the Chazy leaf (b) (read to its statement only; proof not read) this has the shape of one body leaving a fixed bound pair with relative speed tending to 0. I take only the statement S -> infinity. That the leg is a single outward leg after the last turn is the node R/P1 question and is not claimed.

Notation. S(t) is the largest of the three distances. B, O, P are as in the Chazy leaf: B limsup S < infinity; O limsup S = infinity and liminf S < infinity; P liminf S = infinity.

## 2. Theorem 1 (trichotomy, per start)

Under M1-hyp exactly one of the following holds.

* **(i)** There is a compact set J, with x0 in J, forward invariant under the flow, with all gaps at least d on J, and a number u* > 0 such that every orbit in J has u >= u* at every turn.
* **(ii)** x0 is fixed-pair OS+: limsup S = infinity and liminf S < infinity. This is node O.
* **(iii)** S(t) -> infinity. This is node R (exclude a last outward leg) and, to recognise it, node P.

**Proof.** The three classes (i)-as-B, (ii)=O, (iii)=P are the case split of limsup and liminf (`b_o_p_cover_and_exclude_each_other`; it needs no hypothesis, not even E < 0). It remains to show that (i) is B.

*(i) implies B.* S is continuous on the compact J, so bounded. Then limsup S along the orbit of x0 is finite.

*B implies (i).* Let sup S = S* < infinity. The kinetic energy is U - |E| <= U <= G sum m_i m_j / d, since E < 0 and every gap is at least d. So velocities in the centre-of-mass frame are bounded, and the closure J of the forward orbit is compact. Its points have all gaps at least d, so lie in the collision-free set. By J-cont the flow is defined and continuous there, so phi_t(J) is in J for t >= 0. For the margin: the diameter on J is at most S* (S is continuous, the bound passes to the closure). By J-margin there is one u* > 0 for every turn of every orbit of J. This is the sorry `bounded_diameter_gives_a_common_margin`. For far turns it is K6 Theorem S: u > 0.484 B/R at an apocentre with R >= 8r, for any masses. For the other turns it is the K3 direction. []

The converse reading also holds and is the same step: a common margin with no final departure gives a turn-radius bound (`LEAF_B.md`, section B). So (i) is B, margin and bounded diameter being equivalent under NOHIT.

**What this changes.** M1 stops being a lemma for all orbits. For one start it is the question which of three things happens. (i) is the only case where a margin exists. (ii) and (iii) are exactly the cases where M1 is false, and they are the nodes O and R. Round 2 showed that (ii) occurs, and (i) with B^+ too, for real starts at an unequal inner pair (c2-m1-a3, conditional on GMPS). It did not show that (iii) occurs for a fixed-pair start; a3 gives OS+, not S -> infinity. Nothing is shown for rational starts.

## 3. Theorem 2 (interior dichotomy, and an open set of (i)-starts)

Phase space P: collision-free states of the reduced problem (centre of mass fixed), with the flow phi_t and Liouville volume mu.

**Lemma 2a (interior is non-wandering).** Let J be compact, forward invariant, and let V be a non-empty open set with V in J. Then every point of V is non-wandering.

*Proof.* Fix T > 0. The sets phi_{kT}(V), k = 0, 1, 2, ..., lie in J. Each has measure v = mu(V) > 0 (J-Liouville, and phi is injective). mu(J) is finite, J being compact. If N v > mu(J), then N of these sets cannot be pairwise disjoint (`disjoint_images_of_equal_measure_cannot_fit_in_a_finite_set`). So phi_{jT}(V) meets phi_{kT}(V) for some j < k. Let y = phi_{jT}(a) = phi_{kT}(b) with a, b in V. By the group law and injectivity of phi_{jT}, a = phi_{(k-j)T}(b). So V meets phi_{(k-j)T}(V) at a time (k-j)T >= T. T was arbitrary, so each neighbourhood of any point of V meets its own image at arbitrarily large times. []

(The same works on a regular energy level with the level measure, so the open set can be taken in the level. This is by hand, J-Liouville.)

**Corollary 2b (the local dichotomy).** Under M1-hyp, let x0 be in class (i) with J the closure of its forward orbit. Exactly one holds.

* **Thin near x0.** Some neighbourhood W of x0 has W meet int J empty. Then J meet W is closed in W with empty interior: it is nowhere dense near x0.
* **Local negative answer.** x0 is in the closure of int J. Then every neighbourhood of x0 holds an open set of non-wandering points (Lemma 2a), forward invariant.

This is c1 as I use it. It does not say which of the two occurs. The two cases are exclusive and exhaustive by logic.

**Theorem 2c (an open set of (i)-starts).** Let W be a non-empty open subset of {E < 0} on which every start is in class (i) for some d depending on the start. Then there are n, m with a compact forward-invariant set K_{n,m} with non-empty interior inside W, and its interior is an open set of non-wandering points.

*Proof.* Put K_{n,m} = { E <= 0, all gaps >= 1/m, S <= n for all t >= 0 }. It is closed: if x_k -> x with x_k in it, the orbit of x stays in the compact set {E <= 0, gaps >= 1/m, S <= n}, so exists for all t >= 0 (J-cont), and the conditions pass to the limit time by time. It is forward invariant (shift in t). It is compact: kinetic energy at most G sum m_i m_j m. W lies in the union of the K_{n,m}: a start of class (i) has some n, m. W is open in a manifold, so Baire (J-Baire) gives some K_{n,m} meet W with interior in W. Apply Lemma 2a to that interior. []

So **the set of (i)-starts has empty interior, or Herman-local has a negative answer.** No margin test that accepts an open box can work unless the second holds. The first option is the expected one (see the open point at the end).

## 4. Theorem 3 (no open certificate of (i) at a point of the closure of X)

**Definition D-open.** A certificate for (i) is open in the start if its accepting set U is open in the section, and every point of U has the common margin. A finite-precision interval or ball test is of this form: it accepts a box around the rational or interval input and is sound for every point of the box. A test that is sound only for the exact point (a periodic orbit, an algebraic coincidence) is not open. J-open.

**Theorem 3.** Assume c2-m1-a4 (GMPS and its joins). Let X be the GMPS set in the section, for unequal inner masses. If x0 is in the closure of X, no certificate open in the start establishes (i) at x0.

*Proof.* Suppose U is such a set and x0 in U. U is open and x0 is in the closure of X, so U meets X. Then U meet X is a non-empty relatively open subset of X. By a4's Lemma A4 it holds a point with liminf u = 0, which has no common margin. That point is in U. This contradicts that every point of U has a common margin. []
(`an_open_certificate_at_a_point_of_the_closure_of_X_is_unsound` checks the logic on a finite model. Lemma A4 is the sorry `gmps_every_open_set_meeting_X_has_a_point_without_a_common_margin`. It is a4's own sorry, not re-derived.)

Two remarks. First, Theorem 2c gives a bar that does not use GMPS: an open (i)-certificate anywhere would produce an open set of non-wandering points. Theorem 3 says more, namely that near X it is impossible, for real. Second, X is not shown to contain or approach any rational point. Whether x0 rational can lie in the closure of X is open. If it does, only a non-open test can certify (i) there. If not, nothing here bars an open test near x0.

## 5. What is routed where

| Case | Where it goes |
| --- | --- |
| (i), certificate not open (exact data: a periodic orbit, a torus whose frequencies are exact, a hyperbolic set with explicit bounded part) | per-start, non-open certificate. A node of its own, not a lemma. |
| (i), open certificate | only if Herman-local is negative (Thm 2c). Not expected. Inside Z_delta the polar leaves H may differ. Not claimed. |
| (ii) | node O (O1 to O3). |
| (iii) | node R, with P1 to P3 to recognise it. |
| no certificate found by any search | T3 coverage. Zero-measure sets can hold rational points only if non-open (`r2-g9-t3-rational-points-on-thin-sets`, ROUND2 row only). |

Not proved here: the claim that fixed-pair M1 is Sigma_2-complete on computable starts (item 3 of Strategy C). It is not part of this lemma. Nothing above uses it.

## 6. Replacement row for `LEAF_B.md` (for the parent to apply)

| Node | Assume | Required conclusion and use |
| --- | --- | --- |
| M1 | E < 0, NOHIT(d), same inner pair at every turn, exact start x0, no positive-speed escape | **Not an all-orbit lemma.** Per start, exactly one of: (i) x0 lies in a compact forward-invariant J with a common margin (this is bounded diameter); (ii) x0 is fixed-pair OS+ (node O); (iii) S -> infinity, a last outward leg (nodes R and P). A margin is asked for only in (i). A certificate of (i) that is open in the start cannot exist unless a compact forward-invariant set with interior exists (an open set of non-wandering points), and near the GMPS set X it cannot exist at all (c2-m1-a4). So M1 asks for a **non-open, per-start** certificate, or hands the start to O, R, T3. Equal inner masses give the same statement; the a4 bar needs an unequal circular pair, so for an equal fixed pair only the Herman-local bar of Thm 2c applies. Hand H (polar band) keeps its own row. Sources: c2-m1-c4, c2-m1-a4, K6 Corollary E. |

Also edit the sentence "Outside the band and for equal inner masses the general M1 problem is also open." to point at this row.

## Open points

1. **Equal inner masses.** a3 and a4 use GMPS, which needs the circular pair unequal. A start with the fixed inner pair equal has no GMPS orbit. Theorem 2c still bars open certificates there, only conditionally on Herman-local being positive. Theorem 3 does not apply.
2. **Is Herman-local negative somewhere?** If yes, an open certificate could exist. I do not decide. I expect no, since the non-wandering set is expected to have empty interior near the GMPS-type behaviour. That is a belief, not a result.
3. **Rational x0.** Do rational starts meet the thin J of (i), the set (ii), or the set (iii)? Open. This is the one question left.
4. **J-margin on J.** K3 needs H and RETURN. On a compact J inside (i) the hypothesis RETURN is the turn statement, but I did not check that K3's safe-prefix hypothesis holds uniformly over J.
5. **Fixed pair on limit orbits.** Not shown, not used.
