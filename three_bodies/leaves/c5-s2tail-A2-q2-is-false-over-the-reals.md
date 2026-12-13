# c5-s2tail-A2: Q_II is false over the reals, if A1 holds

Lemma c5-s2tail-A2-q2-is-false-over-the-reals. Serves the S2 hard core (Case II).
Program: [c5-s2tail-A2-q2-is-false-over-the-reals.chem.py](c5-s2tail-A2-q2-is-false-over-the-reals.chem.py).

**Status: proved-conditional.** The step from A1 to "Q_II is false over the reals" is shown, up to
named joins. A1 is a literature statement. I read it only in outline, and I could not find one of
its parts in the text I read. Nothing is proved about rational starts. Two parts of the task
statement are corrected in section 5.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| Guardia, Martin, Paradela, Seara 2022, arXiv 2207.14351 ("GMPS"): abstract, sections 1, 1.1, 1.2, 1.3 and the start of section 2 (to the outline of step 1) | **read**. The proofs, and the theorem statements of the later sections, **not read**. |
| `r2-g3-s2-caseII-restated-trichotomy.md`: Theorem T, C1 to C4, sections 5, 7, 8.3, 8.4 | **read** |
| `m2-frozen-reduces-to-M1.md`: sections 1 to 5 (gate, G0, b, Case I and II, L1) | **read** |
| Note 107 (the gate) | **not opened.** Used only through the m2 leaf. |
| `o7-rational-start-on-the-infinite-orbit.md`, section 1 | **read.** Rational data do not give rational E. |
| Sitnikov, Alekseev, Moser, Llibre and Simo, Moeckel, Gorodetsky and Kaloshin | **quoted from the GMPS introduction only. Nothing rests on them.** |
| The task's "KAM tori, planetary and almost-collision" part of strategy A | **not used.** See section 6. |

Adversarial check (later pass): the arXiv abstract page gives the title "Hyperbolic dynamics and
oscillatory motions in the 3 Body Problem" and the hypothesis "masses not all equal" (seen through a
summarising fetch, so quoted only). It states no energy or angular-momentum hypothesis and no
uniform-in-time floor. So "m_0 != m_1", "negative energy, large L", "Theorem 1.3 with X = Y = OS"
and A1(ii) are NOT confirmed by this pass. The conditional logic of sections 2 to 4 was re-checked
and the chemlean file runs as described (10 theorems, 4 on sorry, 3 listed by --sorries).

Joins that no program checks:

* **J_A1.** A1 (section 1). Literature. Read in outline.
* **J_ROT.** The gate may be applied with either member of the pair as the middle body i, because
  far from the pair both r_ij < r_ik and r_ij < r_jk. By reading of the m2 leaf.
* **J_T.** Theorem T of the trichotomy leaf: "kind O" is the same as "no common margin at the
  turns". It rests on J1 to J4 of that leaf. Only the words "kind O" use it here.
* **J_LOG.** The logic of section 4. Hand.

A float run is used nowhere. The one datum of section 3 is exact fractions.

## 0. A1 is not defined in the task

The task says "If A1 holds" and lists "A1" among the sources, but it does not state A1, and I found
no statement of it in `ROUND2.md`, `README.md` or `LEAF_B.md`. I take A1 to be the following. If it
is not what was meant, the lemma below is about my A1 and nothing else.

> **A1.** Let the masses be positive with m_0 != m_1, G = 1.
>
> * **(i)** At negative energy -W and total angular momentum L above a threshold, there is a real
>   planar orbit of kind OS^+ in the sense of Chazy: limsup over t of the largest gap is infinite and
>   liminf is finite. (GMPS Theorem 1.3, with X = Y = OS. Energy fixed negative, angular momentum
>   large. The scaling x -> lambda x moves W, so (i) for one W gives it for all W > 0 with the
>   threshold scaled. That use of scaling is mine.)
> * **(ii)** On that orbit, for all t >= 0, with a = a_W = m_0 m_1/(2W) and R the Jacobi distance of
>   the third body from the pair: a/2 <= r_01 <= 3a/2 and R >= 2a.

(i) is the content of Theorem 1.3 as I read it in the introduction. (ii) is **my reading** of the
"hierarchical regime" of section 2: the first two bodies "perform approximately circular motions"
and the third "close to parabolic motion along a parabola arbitrarily large compared with the
circle". I did not find a displayed bound that holds for all time on every orbit of the set, and
(ii) with the constants 1/2, 3/2, 2 is a weak form of what the text says in words. It is the weakest
join here. If it fails, the lemma fails at section 3.

## 1. What Q_II says

From the trichotomy leaf, section 7. For an exact start with masses m_i > 2 m_k, d > G0,
2Wd <= m_i m_j, E = -W < 0, no hit (all gaps >= d) and no final departure of k:

> **Q_II.** sup R < infinity. That is, kind O is empty.

By Theorem T (J_T) kind O is the same as "no common margin at turns", and the leaf
`m1_fixed_pair_diameter` as written is Q_II. Here "over the reals" means the same statement for
every real start, not only rational ones. The data are tau = (masses, W, L, d). The gate is a
condition on tau alone: K = 2WML^2 must exceed two fixed polynomials, B^2 D < K, and d > G0.

## 2. The window of Case II, as algebra (checked)

Write s = 1 - c, c = B^2 D/K in (0,1), so G0 = A/(W s) and A = m_j m_k.

* `a_case_two_floor_forces_a_heavy_pair_member`. If dWs > A and 2Wd <= m_i m_j then
  2 m_k < m_i s. So m_i > 2 m_k, with the margin s. (L1 of the m2 leaf, with the factor s.)
* `a_case_two_floor_exists_when_the_margin_is_there`. If 2 m_k < theta m_i s with 0 < theta <= 1,
  then d = theta m_i m_j/(2W) = theta a_W satisfies d > G0 and 2Wd <= m_i m_j.

So the window G0 < d <= a_W is nonempty exactly when 2 m_k < m_i s. As the angular momentum grows,
K grows and s tends to 1, so the condition tends to **m_i > 2 m_k**. There is no condition on
m_j except that GMPS asks m_i != m_j when the pair is {i,j}.

**Remark (checked algebra, and a reading).** For a hierarchical orbit the floor d is at most the
pair gap, which is at most about a_W. So d <= a_W, which is the Case II inequality, with nothing to
prove about the dynamics. Case I (d > a_W) cannot occur for them. This agrees with section 8.3 of the
trichotomy leaf, where O is empty in Case I. If the pair members are both at most twice the third
mass, the window is empty and these orbits are outside the gated regime altogether. I did not
follow that case further.

The trichotomy leaf, section 8.4, said that a limit object meeting every bound there is "a circular
pair of axis a_W in [d, b) with k at rest at infinity". That is the picture GMPS build. The static
bounds of that leaf could not exclude it. This lemma says why they could not.

## 3. An exact datum, and the real orbit in Case II

Masses (m_i, m_j, m_k) = (1, 1/2, 1/100), G = 1, W = 1 (energy -1), t = 1/2 in the gate. Then

    a_W = m_i m_j/(2W) = 1/4,    d = a_W/2 = 1/8,    A = 1/200,    B = 51/100.

`the_datum_is_in_the_frozen_case_two_for_every_L_from_one` checks in exact fractions, for L = 1, 2,
10 and 1000: K exceeds both gate polynomials, B^2 D < K, d > G0 (G0 is about 0.0052 at L = 1 and
falls), 2Wd <= m_i m_j, m_i > 2 m_k, m_i != m_j. `the_gate_is_monotone_in_L` shows that
"K above the polynomial at L = 1" gives it for every L >= 1, since K grows like L^2 and the
polynomials do not depend on L. The shape check `the_floor_sits_below_the_width_bound_b`:
3 a_W/2 = 3/8 <= b = B/(W - A/d) = 0.53125, so A1(ii) does not contradict the bound r_ij <= b of
note 107 (as quoted in the m2 leaf).

**Theorem (conditional on A1).** Take the datum above with the pair {i,j} = {m = 1, m = 1/2} and the
far body m_k = 1/100. By A1(i) there is a real orbit x* of kind OS^+ with this pair, with energy
-W' and angular momentum L' for some W' > 0, L' as large as A1 needs. Rescale lengths so that
W' = 1. Then, using A1(ii):

1. **No hit.** r_ij >= a_W/2 = d. And r_ik, r_jk >= R - r_ij >= 2a - 3a/2 = a/2 = d.
   (`the_gap_floor_follows_from_the_hierarchical_bounds`, with R - r_ij as the lower bound for
   both gaps from k, which holds because each of x_k - x_i, x_k - x_j differs from Q by at most
   r_ij.) So every gap is at least d for all t >= 0.
2. **No final departure.** liminf of the largest gap is finite. The largest gap is within r_ij of R, and
   r_ij <= 3a/2, so liminf R is finite.
3. **Kind O.** limsup of the largest gap is infinite, so sup R is infinite.
4. **Case II.** The datum (W = 1, L, d = a_W/2) is in the frozen Case II for L >= 1 (above, exact).
   The initial order r_ij < r_ik is needed only at t = 0. A1(ii) alone does not give it. Start the
   orbit at a time when R > 3a (the orbit is O, so such times exist). Then r_ik >= R - 3a/2 > 3a/2 >=
   r_ij. Hand. The same holds for r_jk.

So x* meets every hypothesis of Q_II and sup R = infinity. By Theorem T it has no common margin at
its turns (C1). **Q_II is false over the reals for this datum**, if A1 holds.
(`the_real_orbit_is_in_case_two_of_the_leaf`, which rests on the sorry `a_1_gmps_real_orbit_exists`.)

The masses can be changed: any m_i > 2 m_k, m_i != m_j, with L large enough that
2 m_k < m_i s. So it is a whole open family of data.

## 4. No proof that uses only the data and the flow

> **Proposition (conditional on A1).** Let x0 be any start, rational or not, with datum tau in the
> region where A1 gives an O orbit (masses with m_i > 2 m_k, m_i != m_j, and (W, L, d) with L large and
> d = theta a_W, theta in (G0/a_W, 1/2]). Then there is no proof of "x0 is not of kind O" whose
> premises are only: the equations of motion, the hypotheses of Q_II, and tau.

*Proof (hand, J_LOG).* By A1(i), applied at the energy and angular momentum of x0 (with scaling), there
is a real start x* with the same masses, W and L. By section 3 it meets the hypotheses of Q_II with
any d <= a_W/2, and with d = theta a_W for theta <= 1/2 the floor is not smaller than d. Both x0 and x*
satisfy all the premises. A proof from those premises that x0 is not O is a proof from the same premises
that x* is not O. But x* is O. QED.

Three cautions.

* This needs A1(i) at **every** (W, L) of the region, not for one level. GMPS fix an energy, take the
  angular momentum large, and (by my scaling) this gives every energy. I did not check the exact
  range of the angular momentum for the scaling.
* **Rational data do not give rational E** (o7, section 1, read). A rational start has E and L in a
  multiquadratic field. So tau(x0) is one algebraic point. The proposition holds at that point only
  if A1 gives an O orbit **exactly there**. A1(i) gives it on an open set of tau, and this point
  may lie in or outside the set. For a given rational start in the hierarchical region, whether
  tau(x0) is in the region is a finite check of inequalities.
* It says nothing about starts outside the region (small L, no near-circular pair).

The corollary the task asked for. Let Phi be the extra property of x0 that a proof of Q_II for
x0 uses. Then Phi(x) implies "x is not of kind O" for every x with the same tau. So **Phi fails at every
O orbit in the region**, not only on a dense part of the GMPS set. The "dense subset" in the task is
true but weak. (The shift on N^Z has dense periodic points, so a dense set of O points does exist,
but the argument above does not need it.)

## 5. What is not true, or not claimed

1. **"If A1 holds, Q_II is false over the reals."** Shown above, conditional on A1 and on the
   hand step 4 of section 3. It is not shown that Q_II is false for any rational start.
2. **"A proof using only (masses, E, L, d, the gate) cannot exist."** Shown in section 4 for the
   region of A1. It is a statement about proofs from those premises. It does not say that no rational
   start of kind O exists, or that one exists.
3. **"It turns the open sorry into an arithmetic question (rational points on the O set)."** Only half.
   The sorry `is_kind_O_empty_in_case_II` is the statement "O intersect the Case II rational starts
   is empty". That is a tautology of the form "no rational point lies in a set". Whether it is
   arithmetic depends on the O set, and that set is a real object built from invariant manifolds,
   with no known arithmetic description. Nothing here describes it. So the lemma does not make the
   question arithmetic. It shows that **dynamics alone, with these premises, cannot answer it**.
4. **"Its residue moves to O and T3."** True in the sense above. The one new open item is named in the
   program as `are_there_rational_starts_of_kind_O_in_case_two`. It is node O (a rational start on an O
   orbit) and node T3 (coverage). The trichotomy leaf, section 7, already said the same of a start with
   infinite turns.
5. **S2 is not closed.** The S2 hard core also has the spin floor for the orbits that are not O, and
   the 183 ungated levels. This lemma says nothing about them. A margin that is a function of the
   data tau alone cannot exist for O data (section 4). It leaves a margin that depends on the start.
6. **Not used.** The planetary KAM tori and the almost-collision tori are named in strategy A. I
   did not read any source on them. They give bounded orbits, which are not counterexamples to Q_II
   (kind B), so they would not help here. Whether they matter for the spin floor is not examined.

## 6. Sub-lemmas, and what is left

| Piece | Status |
| --- | --- |
| Case II window algebra (two theorems) | checked |
| Gap floor from A1(ii) | checked algebra |
| The datum, exact, L >= 1 | checked |
| b above 3 a_W/2 | checked |
| A1(i), A1(ii) | **sorry** `a_1_gmps_real_orbit_exists`. Literature, read in outline. |
| Initial order r_ij < r_ik at t = 0 | hand, in section 3.4 (a far turn as start) |
| Section 4 logic and A1 at every (W, L) of the region | **sorry** in `no_proof_uses_only_the_data_and_the_flow` |
| Rational start of kind O in Case II | **open**, `are_there_rational_starts_of_kind_O_in_case_two` |

To finish A1: read GMPS sections 3 to 6, find the theorem that fixes the energy and angular
momentum ranges, and find or prove a uniform bound for all time on r_ij and on the distance of the
third body in the invariant set X. If the invariant set has orbits whose pair eccentricity grows
or whose third body comes in during a long passage, (ii) fails. Whether Case II then still holds
is checked by the same exact datum with the true floor in place of a_W/2.

## 7. Corrected statement of the lemma

> **c5-s2tail-A2 (corrected).** Assume A1 (section 0). Then for masses with m_i > 2 m_k, m_i != m_j
> and for (W, L) with L large, there is a real start with no hit (floor d = a_W/2), no final departure,
> E = -W, in the frozen Case II of the m2 leaf, and of kind O. So Q_II is false over the reals. A
> proof that a rational start with that datum is not of kind O cannot use only (masses, W, L, d, the
> gate and the flow). It must use a property that fails at every O orbit with the same datum. Whether
> some rational start of kind O exists in Case II is open, and it is the business of nodes O and T3.

## 8. Checks

~~~sh
uv run chemlean three_bodies/leaves/c5-s2tail-A2-q2-is-false-over-the-reals.chem.py
uv run chemlean --sorries three_bodies/leaves/c5-s2tail-A2-q2-is-false-over-the-reals.chem.py
~~~

Ten theorems. Six rest on assumptions, four on a sorry. `--sorries` lists three:
`a_1_gmps_real_orbit_exists`, `no_proof_uses_only_the_data_and_the_flow` (the hand logic) and
`are_there_rational_starts_of_kind_O_in_case_two` (open). The full test suite, ruff and
`--sorries` on `general_theorem.chem.py` were not run. No other file was edited.
