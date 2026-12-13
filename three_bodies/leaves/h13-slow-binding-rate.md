# h13. How fast can the outer binding change?

Leaf of H1 in [LEAF_B.md](../../LEAF_B.md), section H. Kind: computation.

**Status: proved, conditional on the hand joins below.** Every step of the
power count is shown. The statement as worded in the task is corrected in
two places (section 4).

## Joins made by reading, and sources

Read by me: [note 184](../notes/184-b-polar-band.md) section 1,
[note 183](../notes/183-b-polar-torque.md) sections 1 and 2.
**Not read:** note 89 eq. (3). The tide size is derived below from
scratch instead, so nothing here rests on note 89.
No outside paper is used.

Joins that no program checks (all are inputs from notes 183 and 184 s.1,
which are themselves hand arguments):

1. **J1.** Equations of motion in Jacobi form (section 1), with the
   masses of note 183.
2. **J2.** On the trapped set the inner separation obeys |q| <= qbar, a fixed
   constant (notes 183, 184 s.1: "r and |s| stay bounded").
3. **J3.** The outer angular momentum has H = |Y x V| = sqrt(K)/p + O(1), so
   p^2 Q = 1 + O(p) for Q = H^2/K. This is note 184 s.1 ("H = sqrt(K)/p
   + O(1)"). I checked that it follows from exact conservation of
   L = s + rho h with s bounded, given h = Y x V. That identification of h is
   read from note 183, not rederived.
4. **J4.** B < 0 on the trapped set (the band is -rho B/p^2 in [d, 6d]).
5. **J5.** An absolute constant C3 with
   |D^3 g(y)[u,u,w]| <= C3 |u|^2 |w| / |y|^4 for g = 1/|y|, |u|,|w| given and
   y not 0. Section 2 gives the Cauchy-estimate proof. I do not compute C3.
6. The chemlean file checks only the arithmetic in section 3. It does not
   certify J1 to J5 or the Taylor step.
7. A float run (section 5) is evidence, not proof.

## 1. Setup

Units of note 95: inner gravitational parameter one, floor one. Inner mass
fractions alpha, beta (alpha + beta = 1), nu = alpha beta, third mass gamma in
pair-mass units, K = 1 + gamma, rho = gamma/(K nu). Let q be the inner
relative vector and Y the vector from the inner centre of mass to the third
body, V = dY/dt. Place body 1 at +beta q and body 2 at -alpha q. The
potential energy is

    U = -nu/|q| - gamma alpha/|Y - beta q| - gamma beta/|Y + alpha q|.

The outer reduced mass is gamma/K. Split U = -nu/|q| - gamma/|Y| + Psi with

    Psi(q,Y) = -gamma [ alpha/|Y - beta q| + beta/|Y + alpha q| - 1/|Y| ].

Then (J1)

    Y'' = -K Y/|Y|^3 - (K/gamma) grad_Y Psi.

Define the osculating outer energy B = |V|^2/2 - K/|Y|. This matches the
combination rho B in E of note 183, because the outer part of the energy per
inner reduced mass nu is (gamma/(K nu))(|V|^2/2 - K/|Y|). Since -K Y/|Y|^3
is the gradient of K/|Y|, exactly

    dB/dt = -(K/gamma) V . grad_Y Psi.                                  (1)

The scaled binding is x = -rho B/p^2, so dx/dt = (rho K/(gamma p^2))
V . grad_Y Psi, and rho K/gamma = 1/nu.

## 2. The tide has gradient of order |q|^2/|Y|^4

Put g(y) = 1/|y|. With s1 = beta (mass alpha) and s2 = -alpha (mass beta),
Psi = -gamma sum_i m_i [ g(Y - s_i q) - g(Y) ] up to the order of
the dipole. The dipole term sum m_i s_i = alpha beta - beta alpha = 0 cancels
exactly. Taylor's formula with integral remainder to second order gives

    grad_Y Psi = -gamma sum_i m_i  Int_0^1 (1-t) D^3 g(Y - t s_i q)[s_i q, s_i q, .] dt.

**Bound on D^3 g (J5).** For fixed y not 0 and a direction u, the function
t -> |y + t u|^2 = |y|^2 + 2t y.u + t^2 |u|^2 has |value| >= 0.43 |y|^2
on the complex circle |t| = |y|/(4|u|). So |g| <= 1.6/|y| there. The Cauchy
estimate gives |D^k g(y)[u^k]| <= k! * 1.6 * (4|u|/|y|)^k / |y|. The
symmetric trilinear form D^3 g(y) is controlled by its values on the diagonal
(polarization), so an absolute constant C3 exists. I do not compute it.

For |q| <= |Y|/4 every point Y - t s_i q has norm at least 3|Y|/4, since
|s_i| <= 1. Hence, using sum m_i s_i^2 = alpha beta^2 + beta alpha^2 = nu,

    |grad_Y Psi| <= gamma nu (C3/2) |q|^2 (4/(3|Y|))^4.                 (2)

That is the quadrupole force, with the quadrupole potential itself being of
size gamma nu |q|^2/|Y|^3. With |Y| ~ p^-2 the potential is O(p^6) and its
gradient is O(p^8). So the exponents p^6 and p^8 of the note are right.

## 3. The trapped set bounds, and the exponent

**Lower bound on |Y|.** By J3, the osculating orbit has semi-latus rectum
Q = H^2/K = p^-2 (1 + O(p)). Since B < 0 (J4) the eccentricity is below one
and |Y| >= Q/(1 + e) >= Q/2. For p small, |Y| >= 1/(3 p^2), so with
w = 1/|Y|: w <= 3 p^2. Also |q| <= qbar <= |Y|/4 for small p, so (2) applies.

**Speed.** |V|^2 = 2B + 2K w <= 2 K w <= 6 K p^2. So |V| <= sqrt(6K) p.

**Force.** From (2), w <= 3 p^2 gives w^4 <= 81 p^8 and
|grad_Y Psi| <= F0 w^4 with F0 = gamma nu (C3/2) qbar^2 (4/3)^4. So
|grad_Y Psi| <= 81 F0 p^8 (exponent p^8).

**Rate of B.** By (1), |dB/dt| <= (K/gamma) * sqrt(6K) p * 81 F0 p^8,
that is O(p^9).

**Rate of x.** dx/dt = -(rho/p^2) dB/dt, so

    |dx/dt| <= C p^7,    C = (1/nu) sqrt(6K) 81 F0 = O(1) in p.         (3)

The chemlean file shows w^4 <= 81 p^8, |V|^2 <= 6 K p^2, the product
force times speed <= 81 F0 S p^9, the division by p^2 giving p^7, the outer-window count
(p^4) and the inner-revolution count (7 c p^7, using 2 pi < 7).

## 4. Verdict on the wording of the task, and what is true

* **True:** the tide is O(p^6); its Y-gradient (the force on the outer
  variable) is O(p^8); the outer speed is O(p); dB/dt = O(p^9);
  d(B/p^2)/dt, hence dx/dt, is O(p^7). So the claim of note 184 s.1,
  "the change of scaled binding per unit physical time is O(p^7)", is
  correct when "scaled binding" means B/p^2 (or x). If it meant B itself,
  it would be p^9. The note's one-line reasoning, "perturbation O(p^8)
  and speed O(p)", gives O(p^9) for B, so the sentence is correct only
  after dividing by p^2. This was the apparent mismatch; it is not an error
  but a missing step.
* **False as worded in the task:** "at most C p^4 per inner revolution
  of length about 2 pi". Per inner revolution the change is at most
  2 pi C p^7. The figure C p^4 is the change over one outer window of length
  M p^-3 (section 3 theorem `one_outer_window_costs_p_four`). The task text
  has the two windows swapped. The correct pair is: p^7 per inner revolution,
  p^4 per outer window.
* **Sharpening of "at least seven inner time units".** By (3), a motion of x
  by at least d needs physical time at least d/(C p^7). Thus every point
  of the traverse that is at distance at least d from the end that is
  being approached leaves at least d/(C p^7) inner time units before that end
  is reached, in either time direction. For fixed d this is more than seven
  once p^7 < d/(7C), and tends to infinity. Note 184 may have meant a
  number growing like p^-7. The literal "seven" is weaker and follows.
  Time reversal is not needed for this bound; (3) is symmetric in time.

## 5. Float evidence (not proof)

Direct integration (DOP853, rtol 1e-12) of the full three-body problem in the
Jacobi form of section 1, with alpha = 0.7, beta = 0.3, gamma = 1,
circular inner orbit |q| = 1, outer eccentricity 0.5 started at pericentre,
H = sqrt(K)/p, over 40 inner revolutions. The largest finite-difference
|dB/dt| divided by p^9 was 6.98, 6.91 and 6.87 for p = 0.2, 0.14, 0.1. The
ratio is flat, so the exponent 9 for B (hence 7 for x) shows in the data.
Here -B/p^2 = 0.75 at start; this is a single start and not a
scan of the trapped set.

## 6. Remaining unshown steps (named)

These are hand joins, not chemlean `sorry` steps: the file has none, and
`--sorries` lists none.

* Not shown, J2: qbar bound on the trapped set (note 183/184 s.1).
* Not shown, J3: h = Y x V and H = sqrt(K)/p + O(1) in the stated coordinates.
* Not shown, J5: numeric value of C3 (only existence is used).
* Not covered: the rate of B in the **canonically changed** coordinates of
  note 183 (the averaged ones). The change is O(p^7) in the scaled outer
  variables there, so it moves x by a bounded oscillation of that size and
  does not alter (3), but that comparison is not shown here. Lemma (3) is
  about the osculating B(Y, V).

Status: **proved-conditional** on J1 to J5, with all power counts shown.
