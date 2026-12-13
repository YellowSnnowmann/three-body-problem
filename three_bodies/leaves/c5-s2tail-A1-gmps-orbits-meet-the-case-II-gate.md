# c5-s2tail-A1: the GMPS oscillatory orbits meet the Case II gate

Serves core problem c5-s2tail, strategy A (counterexample). Kind: reduction toward a refutation.
Program: `c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.chem.py`.

**Status: proved-conditional.** The lemma is true in the form below if one join holds that I did
not extract from the paper: uniform control, for all time, of the three gaps on the orbits of the
GMPS invariant set. All the algebra of the d-window is checked exactly. Two sharper points:

1. The task's statement is **well posed** and its window for d is exactly the one forced by L1 of
   `m2-frozen-reduces-to-M1`. The mass condition m_k < m_i/2 is necessary, not only sufficient.
2. What it refutes is the leaf `m1_fixed_pair_diameter` **as written (all orbits)**. It does **not** refute
   Q_II for exact **rational** starts. The orbits of GMPS form a thin set (a Cantor set times a
   circle inside the energy level). Whether it holds a rational point is not touched here. Section 5.

## Sources, and what was read

| Source | Status |
| --- | --- |
| GMPS, arXiv:2207.14351 (Guardia, Martin, Paradela, Seara), abstract, sections 1 and 2, Theorems 1.3, 1.4 | read |
| GMPS section 3 (Jacobi and Poincare variables), Theorems 4.3, 4.5, 4.7 (statements) | read, statements only. Proofs of sections 7 to 13 not read. |
| GMPS Propositions 6.4, 6.5 (isolating block, return map) | not read. Nothing proved here rests on them, but the join in section 3 would. |
| `three_bodies/notes/107-b-handover-gate.md`, sections 1 to 5 | read |
| `m2-frozen-reduces-to-M1.md` | read |
| `r2-g3-s2-caseII-restated-trichotomy.md`, Theorem T and section 5 to 7 | read. Section 8 read in outline only. |

No other paper is used.

## Joins that no program checks

| Join | Where | Status |
| --- | --- | --- |
| J-G. For Theta large and every orbit of OS inside the invariant set X: for all t, r_ij >= a(1 - e_max) - eta (with a = m_i m_j/(2W)) and r_ik, r_jk >= d. | GMPS sections 4 to 6, Theorem 1.4 | **the one big join. Not extracted.** See section 3. |
| J-107. d > G0 and the gate (1) freeze the order and give r_ij <= b on a safe prefix. | note 107 sections 1, 2, 4 | read, not re-derived. Sorry `note_107_gate_freezes_the_order`. |
| J-S. Scaling x -> s x, t -> s^(3/2) t. W -> W/s, L -> s^(1/2) L, so K = 2WML^2 is unchanged. G0, a, d scale like s. | by hand | sorry `scaling_symmetry`. A line of calculus. |
| J-T. Theorem T of the trichotomy leaf: frozen Case II, no final departure, sup R = infinity gives kind O. | r2-g3-s2-caseII-restated-trichotomy | read. It rests on its own J1 to J4. Sorry `theorem_T_applies`. |
| J-E. Energy: the energy of the GMPS orbit is the Kepler energy of the pair at infinity, -m_i m_j/(2a). | GMPS section 3.2, energy level K = -nu/(2 L0^2) on E_inf | read. Kepler fact, by hand. |

`--sorries` on this file lists four: `gmps_regime_and_uniform_control`, `note_107_gate_freezes_the_order`,
`scaling_symmetry`, `theorem_T_applies`. `general_theorem.chem.py` was not run.

## 1. Setting of GMPS (read)

Planar three-body problem, masses m0, m1, m2 > 0 with **m0 != m1** (the only mass condition).
Jacobi coordinates: Q1 = q1 - q0, Q2 = q2 - (m0 q0 + m1 q1)/(m0 + m1). The energy is fixed negative of order 1,
with the pair energy -nu/(2 L0^2), L0 in [1/2, 2]. The total angular momentum Theta is large.
Then bodies 0 and 1 are on a nearly **circular** Kepler orbit (Poincare variables (eta, xi) with
|eta| <= rho Theta^(-3/2) on the domain of the scattering maps, Theorems 4.3 and 4.5) and body 2
is on a near-**parabolic** orbit, far away, with motion slower by O(Theta^(-3)). Theorem 1.3:
X^- cap Y^+ is non-empty for X, Y in {OS, B, PE3, HE3}, so there are orbits oscillatory in both
time directions. They have negative energy, and lie in the set X of Theorem 1.4 (shift on N^Z times a circle).
Oscillatory means: liminf of the diameter is finite and limsup is infinite, as t tends to +- infinity.

So the pair is {0,1} and the far body is k = 2. Which of 0, 1 is called i is free: the gate (1) and
G0 are defined for any labelling. Take **i the heavier** of the two. Then m_i != m_j and the condition
m_k < m_i/2 is as weak as possible.

## 2. The algebra (checked, exact)

Notation as in note 107. A = m_j m_k, B = m_i(m_j + m_k), M = m_i + m_j + m_k, K = 2WML^2,
D = B + A t^2, G0 = A/(W(1 - B^2 D/K)), and a = m_i m_j/(2W) is the Kepler axis of a pair of energy -W (J-E).

| Claim | Theorem in the program |
| --- | --- |
| A/W = 2 a m_k/m_i. So the **lower end** of the window is exactly the limit of G0 as L grows. | `the_limit_of_G0_is_twice_a_times_mk_over_mi` |
| If 2 m_k < m_i (1 - e) then 2 a m_k/m_i < a(1 - e). With eta small the window (2 a m_k/m_i, a(1 - e) - eta) is not empty. | `the_window_is_open_when...` |
| Conversely d W > A and 2Wd <= m_i m_j force 2 m_k < m_i. The hypothesis m_k < m_i/2 is **necessary**. (This is L1.) | `the_window_needs_a_far_mass...` |
| d < a(1 - e) - eta gives 2Wd < m_i m_j. So Case II (the second condition). | `two_W_d_below_the_pair_product` |
| With dW > A: K(dW - A) > dW B^2 D gives d > G0. An explicit threshold in K, and K = 2WML^2 so a threshold in L^2. | `d_above_G0_once_K_is_large`, `K_grows_like_Theta_squared...` |
| The two gate inequalities (1) at y = t and y = 2 are lower bounds K > F(t), K > F(2). F is a fixed number at fixed masses (t = 1/2). | by the same L^2 threshold |

All of these are conditions on K alone, and K is scale invariant (J-S). So **the d-window and the three
gate inequalities need only that Theta^2 exceeds one explicit number, once d is chosen in the window**.
The threshold is

    K* = max( F(t), F(2), d W B^2 D / (d W - A) ),      L^2 > K*/(2 W M).

**Instance** (`an_instance_with_masses_2_1_half`, exact): masses (2, 1, 1/2), W = 1 (so a = 1),
e_max = eta = 1/100, d = 7/10, t = 1/2. Then 2 a m_k/m_i = 1/2 < 0.7 < 0.98 = a(1 - e_max) - eta. The
threshold is L^2 > K*/(2WM) (a few units). At L = 4 the program checks: both gate inequalities,
B^2 D < K, d > G0, 2Wd <= m_i m_j, m_i != m_j and m_k < m_i/2. This shows the window is not empty.
It is not a GMPS orbit. The GMPS Theta* is not explicit in the paper (it says "Theta large enough"), so the instance only fixes the algebra.

## 3. The dynamic claim and the one big join

We still need, for an orbit of OS (in X) and for **all** t:

* (G1) r_ij >= d. By J-G, r_ij >= a(1 - e_max) - eta > d. Where this comes from: at infinity the
  pair has axis a (energy: J-E), eccentricity e <= sqrt(2/L0) |eta| = O(Theta^(-3/2)) -> 0, so e_max is
  tiny (read, Theorem 4.3 and 4.5 domain D~). The parametrisations of the invariant manifolds are
  within Theta^(-3) of the unperturbed ones (|Y*|, |alpha*| <= Theta^(-3), |Lambda*| <= C Theta^(-6), Theorem 4.3,
  read). So the pair stays a near circle of axis a (1 + O(Theta^-3)) **along the pieces of the orbit that
  are controlled by those parametrisations**. The pieces near the section, in the isolating block, are not read.
* (G2) r_ik, r_jk >= d. The third body has total angular momentum of order Theta, on a near parabola,
  so its distance of closest approach is of order Theta^2 (units of a) by the Kepler relation for the outer
  orbit. This is the picture of the paper ("arbitrarily large compared with the circle"). I did not
  find an explicit lower bound for the closest approach along a whole X-orbit.
  A rigorous replacement from conservation laws alone does not work: L = L_pair + L_out only bounds
  |L_out| <= nu R |Q'| from above, and the speed of k is not bounded without a lower bound on R.
  So G2 is part of J-G.

Both G1 and G2 for all time are what "the orbit lies in a small neighbourhood of circle times parabola, all
the time" gives, and that is the content of the isolating block of GMPS. I state J-G as a join and do
not claim it is a theorem I read.

## 4. The lemma, with the join

**Lemma (conditional on J-G, J-107, J-S, J-T).** Fix masses with m0 != m1, call i the heavier of
{0,1}, j the other, k = 2, and assume m_k < m_i/2. Fix W > 0 and a = m_i m_j/(2W). Let e_max be the largest
eccentricity of the pair on X and eta > 0 with 2 a m_k/m_i < a(1 - e_max) - eta (possible, since e_max -> 0
as Theta -> infinity). Choose d with 2 a m_k/m_i < d < a(1 - e_max) - eta. Then for Theta large (an explicit threshold
in K, section 2), every orbit of OS in X satisfies:

1. d > G0, and G0 -> m_j m_k/W as L grows. (algebra, checked)
2. (1) of note 107 at y = t and y = 2, h = 1. (algebra, checked)
3. 2Wd <= m_i m_j. (algebra, checked)
4. All gaps >= d for all t, and no hit. (J-G, **not shown**)
5. No final departure of k, since liminf of the diameter is finite. (definition of OS, read)

So it is a frozen Case II orbit with d > G0 (J-107 gives r_ij <= b and the frozen order), and by Theorem T
(J-T) it is of kind O: sup R = infinity (limsup of the diameter is infinite), infinitely many turns, and a
turn margin u_n with inf u_n = 0 (with u_n R_n between (2/21) c and c R_n/(R_n - b)).

**Consequence.** If J-G holds, the leaf `m1_fixed_pair_diameter` of `m2-frozen-reduces-to-M1`
is **false as written**: its conclusion (a common margin, equivalently a bounded diameter by Theorem T)
fails for these orbits. This holds for the leaf as a statement about all orbits of Case II
with no final departure. In the same sense, "kind O is empty in Case II" is false for real data.

## 5. What this does and does not say

* **Does:** the universal real form of Q_II is false, if J-G holds. The Case II margin cannot be a theorem
  about every orbit by dynamics (energy, angular momentum, the pair virial, Theorem A) alone. This confirms
  the suspicion of section 8 of the trichotomy leaf, that those tools cannot exclude O in Case II, with
  an example class, and not only a missing proof.
* **Does not:** refute Q_II as the trichotomy leaf states it, for **exact rational starts**. The set X is
  a Cantor set times a circle in a 5-dimensional energy level. Nothing here says that it contains a point with
  rational coordinates and rational masses (it has empty interior and, as far as I can tell,
  zero measure in the energy level. Not checked). Also the leaf asks for exact starts, and a hyperbolic set
  does not have to contain any rational point.
  So a proof for rational starts "has to use the arithmetic of the start" only if X has no rational points.
  This is the question moved to nodes O and T3 (rational points on thin sets, `r2-g9-t3-rational-points-on-thin-sets`,
  not re-read here).
* **Does not:** show the 183 ungated levels of `LEAF_B.md` contain such a start. Those have specific masses
  and shapes. Which levels have m_k < m_i/2 for some labelling is a table question that I did not run.
* A float run is not used anywhere.

## 6. Corrections to the task text

1. "OS+" in Theorem 1.3: the theorem gives X^- cap Y^+, in particular OS^- cap OS^+. Forward oscillatory
   is all that Theorem T needs.
2. "m_k < m_i/2" is for the labelling in which i is the heavier of {0,1}. For the other labelling
   the condition may fail while the gate still holds. The conclusion needs only one labelling.
3. "a and e_max on the invariant set": a is the Kepler axis at infinity. On the orbit the axis moves
   by O(Theta^-3) relative, which is what eta absorbs. The paper does not state eta explicitly.
4. d > G0 does not follow from d > 2 a m_k/m_i alone. It needs K above the explicit threshold of section 2.
5. The statement of the leaf is about all orbits, and the claim "refutes Q_II" holds for the real,
   not the rational, version.

## 7. Smaller statements that remain

| Id | Statement | Status |
| --- | --- | --- |
| S-G | J-G: uniform-in-time lower bounds on the three gaps along every orbit of X (and of OS) for Theta >= Theta*, with explicit e_max, eta. | open here. Read GMPS Prop. 6.4, 6.5 and the return map section. |
| S-G2 | An explicit closest-approach bound for k along the near-parabola, e.g. R >= c Theta^2. | open here. A lemma on near-Kepler motion with a perturbation estimate would give it. |
| S-R | Does X (or the OS subset) contain a point with exact rational data? | open. Moves to nodes O and T3. |
| S-L | Which of the 183 ungated levels have m_k < m_i/2, and for what d window? | not run |

~~~sh
uv run chemlean three_bodies/leaves/c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.chem.py
uv run chemlean --sorries three_bodies/leaves/c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.chem.py
~~~
