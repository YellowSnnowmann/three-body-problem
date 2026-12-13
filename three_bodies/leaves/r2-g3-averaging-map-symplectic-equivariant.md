# r2-g3-averaging-map-symplectic-equivariant

Round 2 leaf. It serves J2 and J7 of
[h42-exact-reduced-return](h42-exact-reduced-return.md), kind textbook.
Program: [r2-g3-averaging-map-symplectic-equivariant.chem.py](r2-g3-averaging-map-symplectic-equivariant.chem.py).

**Verdict: proved-conditional, with two corrections to the statement.**
(Round 2 audit: the Cartan and Noether chain was re-derived and is sound.
Two overstatements in section 3 were fixed: 'iff' became 'if', and the
case D = e is excluded because (M) is strict.)
The textbook part is proved by hand from Cartan's formula. The domain
condition J7 is stated exactly, with a numeric margin test. The two
corrections are in section 1.

## Joins by reading (no program checks these)

- **K1 (form of the averaging map).** The map of note 183 section 1 is a
  finite composition of time-one maps of Hamiltonian flows with smooth
  rotation-invariant generators. Quoted from note 183 section 1 ("finitely
  many time-one maps", "every generator is invariant under simultaneous
  rotation"). Not rechecked.
- **K2 (displacement is small).** The generators move points by far less
  than one circuit moves the slow variables: the note gives O(p^6) in the
  inner variables and O(p^7) in the scaled outer variables, against O(p^3)
  per circuit. Quoted. Comparing them needs one common norm on R^12, which
  the notes do not fix. This is the only place where numbers enter.
- **K3 (margin).** The domain of the generators contains a neighbourhood of
  the swept set of the circuit segments (section 3). Quoted from note 184
  section 3.
- **K4 (the group is SO(3)).** "Rotation invariant" means invariant under
  all of SO(3) acting simultaneously on the four vectors. Only the last
  step of section 4 (the alternative proof) needs more than the circle
  about n.
- **K5 (primed return data).** Return time, section and slice in the primed
  chart (J5, J6 of h42) are hypotheses stated in the primed chart. Psi does
  not produce them.

## Sources

- Note 183 section 1: read in this worktree. Note 184 section 3: read.
- h42-exact-reduced-return sections 1 to 5: read.
- Cartan's formula, flows of vector fields, the escape lemma: textbook,
  cited from memory. Arnold, *Mathematical Methods of Classical
  Mechanics*, chapter 9: **not re-read**. Nothing here rests on a quote;
  each fact is derived below from Cartan's formula and basic ODE facts.

## 1. The statement, corrected

Two things in the task statement are wrong or loose.

1. **"Bounded on V' with flows existing from V'" is not enough.** A
   bounded generator can have an unbounded Hamiltonian field (the field is
   the derivative of the generator). And the second stage of the
   composition starts at the image of the first stage, which need not lie
   in V'. So the domain of Psi is not V'. What is needed is that the
   Hamiltonian *fields* are bounded in a fixed norm, and a margin
   condition (section 3). Then Psi is defined on an open set Dom, which is
   computed, not assumed.
2. **c is better than closed.** For generators that are functions, c is
   exact, c = dF with F an explicit rotation-invariant function (section
   2). Closedness is all that is used for the second way of h42 section 5.
   If a generator were only a closed form (multi-valued), c would still be
   closed, and the claim L' o Psi = L would need the SO(3) argument of
   section 4. Both are covered.

**Setting.** P = R^12, alpha = u.dq + rho V.dY, omega = d alpha,
convention i_X omega = -dH (h42 section 1). SO(3) acts linearly and
simultaneously. L = q x u + rho Y x V, and L_n = n.L. Let V' be an open
SO(3)-invariant set. Let chi_1, ..., chi_N be smooth on V' and SO(3)
invariant, with X_k the Hamiltonian field of chi_k, and

    delta_k = sup over V' of |X_k|     (Euclidean norm, finite: hypothesis).

Let phi_k^t be the flow of X_k, and phi_k = phi_k^1. Psi = phi_N o ... o
phi_1, defined where each stage exists and stays in V'.

**Theorem.** Assume the setting and the margin condition (M) of section 3.
Let Dom be the set where Psi is defined and Im = Psi(Dom). Then:

1. Dom and Im are open and SO(3) invariant, and Psi : Dom -> Im is a
   diffeomorphism with Psi^*omega = omega.
2. Psi R = R Psi for every rotation R.
3. L o phi_k = L for each k, so L o Psi = L, that is Psi^*(L') = L, where
   L' is the same formula in the primed coordinates (q', u', Y', V').
4. Psi^*alpha' - alpha = dF on Dom, with F smooth and SO(3) invariant.
   In particular c is closed and c(X_J) = 0.
5. (Exactness in the primed chart.) Put H' = H o Psi^{-1} on Im. Then H'
   is SO(3) invariant, the flow of H' for omega is the conjugate
   Psi o phi_H^t o Psi^{-1} as long as the true orbit stays in Dom, and
   the theorem of h42 sections 1 to 4 holds for (P, alpha', H', L',
   primed slice g', primed section) under J1, J4, J5, J6 in the primed
   chart, verbatim. This includes the case where g' is the averaged spin
   s'.

## 2. Proof of items 1 to 4 (one stage, then compose)

Write X = X_k, chi = chi_k, phi^t = phi_k^t, from a point whose orbit on
[0, 1] stays in V'.

**Symplectic.** Cartan: L_X = d i_X + i_X d. Since i_X omega = -d chi and
d omega = 0, L_X omega = d(-d chi) = 0. So d/dt (phi^t)^* omega =
(phi^t)^* L_X omega = 0 and (phi^t)^* omega = omega. (The component
identity i_X omega = -eta, for any eta, is the chemlean theorem
`cartan_for_a_flow_of_a_closed_generator_form`. Cartan's formula itself is
the named sorry.) This used only d(d chi) = 0. A closed form eta in place
of d chi would give the same.

**Equivariant.** Let R in SO(3). R is symplectic and chi o R = chi, so
R_* X = X_{chi o R^{-1}} = X. A vector field fixed by R has a flow that
commutes with R. So R phi^t = phi^t R, and Dom is R-invariant.

**Rotation field.** Let xi be the field of the rotation about n. Since R
preserves alpha, L_xi alpha = 0, so i_xi d alpha = -d(alpha(xi)). The
pairing alpha(xi) = u.(n x q) + rho V.(n x Y) = L_n (chemlean
`rotation_generator_pairs_to_angular_momentum`). So xi is the Hamiltonian
field of L_n. Then, using i_X omega = -d chi and i_xi omega = -d L_n,

    dL_n(X) = -omega(xi, X) = omega(X, xi) = -d chi(xi) = 0.

The component form is `rotation_field_is_the_hamiltonian_field_of_angular_momentum`:
dL(X_chi) = -d chi(xi) with the weight rho. The last step is invariance of
chi. So d/dt L_n(phi^t x) = dL_n(X) = 0 along every orbit and
L o phi^t = L (Noether). This is item 3 for one stage; compose.

**Exact primitive.** By Cartan, d/dt (phi^t)^* alpha = (phi^t)^*(i_X d alpha
+ d i_X alpha) = (phi^t)^* d(alpha(X) - chi) = d[(alpha(X) - chi) o phi^t].
Integrating on [0, 1]:

    phi^* alpha - alpha = dG,   G = integral_0^1 (alpha(X) - chi) o phi^t dt.

G is a smooth function. It is SO(3) invariant: alpha(X)(R x) = alpha(X)(x)
(R preserves alpha and X), chi is invariant, phi^t commutes with R.

**Composition.** Psi^* = phi_1^* ... phi_N^*. The sum telescopes (chemlean
`composition_pulls_back_by_a_telescoping_sum`):

    Psi^* alpha' - alpha = sum_k (phi_1 ... phi_{k-1})^* (phi_k^* alpha' - alpha')

with alpha' the same formula as alpha, in the target chart. So
F = sum_k G_k o (phi_{k-1} o ... o phi_1) is smooth and SO(3) invariant.
Then c(xi) = dF(xi) = 0, and L'(Psi x) = L(x) holds with the pairing
alpha'(xi) = L'_n on one side and (alpha + dF)(xi) = L_n on the other, a
second proof of item 3.

**Open and diffeomorphism.** The set D_k of x whose orbit of X_k on [0, 1]
stays in V' is open (the orbit is compact; smooth dependence on initial
data). phi_k maps D_k diffeomorphically onto the set E_k of points whose
backward orbit stays in V', with inverse the time -1 map. Dom = {x : x in
D_1, phi_1 x in D_2, ...} is open and Psi is a diffeomorphism onto Im,
inverse the composition of backward maps. Both facts are the sorry named
in the program (smooth dependence and the escape lemma; textbook).

## 3. The domain condition J7, stated

Let S be the swept set: the union of all orbit segments {phi_H^t x :
0 <= t <= tau(x)} for x in U, in the unprimed chart, together with the
primed segments for x' in the primed section U'. Let

    m = dist(S, complement of V')    (Euclidean, over the closed set S),
    D = delta_1 + ... + delta_N.

**(M)  m > D.**

**Lemma (domain and image).** Under (M), S is contained in Dom and in Im.

*Proof.* Take y in S and put r_j = delta_1 + ... + delta_j, r_0 = 0.
Claim: the stage orbits of y stay in the closed ball B(y, r_N) inside V'
(r_N = D < m). Induction on j: let y_j be the point after j stages, with
|y_j - y| <= r_j. On the orbit of X_{j+1} from y_j, as long as it stays in
V', the speed is at most delta_{j+1}, so after time t it is within
r_j + t delta_{j+1} <= r_{j+1} of y. This is below m, so the orbit stays
in a compact subset B(y, r_{j+1}) of V'. An orbit of a smooth field cannot
leave every compact subset in finite time (escape lemma), so it exists on
[0, 1]. This is the algebra of
`margin_beats_total_displacement_at_every_stage`. So y in Dom. For
Im, run the same argument on the backward maps, the inverse of Psi, whose
stages have the same bounds delta_k, and reverse the order. Then y = Psi(x)
with x = Psi^{-1}(y), and the forward path from x is the backward path
traced back, inside V'. QED

**The numeric form of "margin at least twice the circuit movement".** Let
e be the largest distance that an orbit segment of one circuit goes from
the (fast angle saturated) band Band that contains U. Suppose V' contains
the 2e-neighbourhood of Band. Then m >= 2e - e = e. So (M) holds if (sufficient, not necessary)

    D < e,

that is, if the total displacement of Psi is below the circuit
excursion. This is chemlean `two_excursions_of_margin_cover_the_displacement`.
The "factor 2" in the task is thus not what matters. What matters is that
the margin after removing the excursion, which is e, exceeds D. The notes
give D = O(p^6) in the inner variables and O(p^7) in scaled outer ones, and
e = O(p^3) (K2). In one common norm D < e for small p. That comparison is
a hand join, since the norm is not fixed in the notes and the constants
depend on the compact band.

If V' contained only the e-neighbourhood, the margin would be 0 and the
lemma would give nothing. So the threshold is a margin of e plus D. A
factor 2 gives m >= e, and (M) is strict, so it suffices when D < e and
gives nothing at D = e. The bound delta_k need only hold on the closed
m-neighbourhood of S, not on all of V'.

## 4. If the generators are only closed forms, or Psi is only assumed equivariant

For a symplectic Psi commuting with SO(3), with no generators in hand:
c = Psi^* alpha' - alpha is closed and SO(3) invariant (alpha and alpha'
are, and Psi commutes with R). Then d(c(xi_i)) = L_{xi_i} c - i_{xi_i} dc
= 0, so each c(xi_i) is locally constant. The vector kappa = L' o Psi - L
(components c(xi_i)) is locally constant and equivariant: kappa(Rx) =
R kappa(x). The SO(3) orbit of x is connected and lies in Dom, so kappa is
constant on it, hence kappa(x) = R kappa(x) for every R. Half turns about z
and about x force kappa = 0
(`a_vector_fixed_by_two_half_turns_is_zero`). So L' o Psi = L even then.
With only the circle about n acting this step fails: kappa_n could be a
nonzero constant, and this is why K4 matters. For the actual averaging map
the direct argument of section 2 makes this unnecessary.

## 5. Item 5: the exactness theorem in the primed chart

Psi : Dom -> Im is a symplectomorphism for the same omega on P (the primed
chart is the same R^12 with the same formula for alpha', and omega' = d
alpha' is the same form).

1. **Hamiltonian field.** If Psi^* omega = omega, then Psi_* X_H has
   i omega = (Psi^{-1})^*(i_{X_H} omega) = -d(H o Psi^{-1}). So the field
   of H' = H o Psi^{-1} is Psi_* X_H, and its flow is Psi o phi_H^t o
   Psi^{-1} where the true orbit stays in Dom. H' is SO(3) invariant
   since H and Psi are.
2. **Level and angular momentum.** {L' = l} = Psi({L = l}) by item 3. J4
   holds for the primed chart (the action of SO(3) on {L' = l} is the same
   action).
3. **What the h42 proof uses.** Sections 1 to 4 of h42 use: a symplectic
   form with a rotation-invariant primitive alpha', the generator pairing
   alpha'(X_J) = L'_n = J, a rotation-invariant Hamiltonian, a smooth
   equivariant slice g', a rotation-invariant section function, J5 and J6
   in that chart. They use no formula for H. All of these hold for
   (alpha', H', L', g'). The segments of the H' flow must lie where H' is
   defined: that is Im, and (M) gives S inside Im.

So Phi'^* theta' - theta' = d(W' - |l| psi'^) with the primed primitives
verbatim. J5' and J6' are hypotheses of the primed chart (K5): that part
is note 184 sections 3 and 4.

*The link between the two charts.* With segments in Dom and V' as in
section 3, the second way of h42 section 5 applies: Phi^* c - c is exact
on U, since c is exact (dF), more simply than closed: Phi^* c - c =
d(F o Phi - F) on U, a single-valued function, with no homotopy and no
period argument needed. So exactness for alpha and for alpha' is the same
statement. This uses (M) only to make F o Phi defined: Phi(U) must lie in
Dom, which the lemma gives (Phi(U) lies in the swept set S).

## 6. What is shown and what is not

Shown by hand, from K1 to K5 and Cartan's formula:

1. Items 1 to 4: symplectic, equivariant, L o Psi = L, exact c = dF.
2. The domain lemma with the margin test (M), and its numeric form.
3. Item 5 and the link by dF.

Not shown (named):

- **Cartan's formula** and the **ODE facts** (open domain, escape lemma,
  smooth dependence): textbook `sorry`, cited and not re-read.
- **The constant** in K2: that D < e in one norm is quoted from the sizes
  of note 183 and not checked. The leaf does not compute D.
- **K5:** J5', J6' in the primed chart are hypotheses.
- If a generator is not single valued, item 4 weakens to "c closed" and
  the proof of item 3 goes through section 4 (needs K4).

**What this changes in h42.** J2 can be replaced by: the averaging map is
a composition of time-one maps of invariant Hamiltonian fields with
displacement sum below the circuit excursion (K1, K2). J7 becomes (M).
Then the "second way" of h42 section 5 is simpler (dF replaces the
homotopy and J7 shrinks to the lemma of section 3).

## 7. Checks run

    uv run chemlean three_bodies/leaves/r2-g3-averaging-map-symplectic-equivariant.chem.py
    uv run chemlean --sorries three_bodies/leaves/r2-g3-averaging-map-symplectic-equivariant.chem.py

Result: no false claim; "not finished (10 theorems; resting 4 on sorry, 8
on assumptions)". Three named sorries: `cartan_for_a_flow_of_a_closed_generator_form`
(Cartan's formula), the ODE facts in
`time_one_map_of_an_invariant_generator_is_symplectic_and_equivariant_and_exact`
(open domain, escape lemma), and the step "d/dt of a function with zero
derivative is constant" in
`an_invariant_generator_conserves_angular_momentum` (calculus; the
algebra of the derivative is checked). Not run: ruff, the full test suite,
`--sorries` on `general_theorem.chem.py`.
