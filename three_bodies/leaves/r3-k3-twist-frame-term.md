# r3-k3. Is p^3 d^(-1/2) in (C0) a property of T, of omega, or of the proof?

Lemma `r3-k3-twist-frame-term` (serves k3-twist, kind computation). Second attempt.
Checks: [r3-k3-twist-frame-term.chem.py](r3-k3-twist-frame-term.chem.py).

**Status: reduced.** In the band, there is no p^3 term and no p^4 term in Delta psi - 2 pi. Over one
section circuit Delta psi - 2 pi = -Delta phi = -2 pi a0 p^5 v + O(p^6). That is the lock of h22.
The section term in the return time is slope(nu_sec) times Delta phi. It is p^5 d^(-1/2) at an
apocentric section and p^5 d^(3/2) at a periapsis section. Both lie below p^4/d. So the
p^3 d^(-1/2) of (C0) is the crude bound |Omega| <= C_Omega p^3 times the largest slope. It is
not the size of any term in the band. Every algebraic step is shown (14 theorems). The dynamics
rest on four named sorries: H22-RATES, C-BAND, UNIFORM-E, NF-FRAME.

What is new against the first attempt. The first attempt kept the frame angle IOm and the
inertial apsidal angle Ia apart, and bounded each by p^4. But both have the same leading term,
-(3 pi nu/4) p^4. They cancel in Delta phi = Ia - IOm. That cancellation is the lock of note 183
and h22 section 7. The first attempt's sorry INNER-AVG is gone. In normal-form coordinates the
inner phase is absent, and the theta-mean is an exact circle mean. What it stood for is now
NF-FRAME: the change from normal-form to physical coordinates.

## Sources, and joins made by reading

* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md) section 3, Steps 1
  to 6 and Remarks (1) to (3). **Read.** Used: M(nu, e) and its slopes (Step 3), the rate of M
  along the motion (Step 4), the bounds of Step 5, and the turn count of Step 6.
* [Note 185](../notes/185-b-shrinking-band.md) sections 3 and 4. **Read.** Used: "the frame and the
  inertial apsides move by O(p^4) per unit chi for c = O(p)". Used: the sections sit near
  periapsis (theta = 0 at alignment, theta = pi at opposition). Used: the claim that the chi rates
  of the perturbations are uniform through xi = 0. That claim is taken as written (UNIFORM-E).
* [Note 183](../notes/183-b-polar-torque.md) section 2 (lines 83 to 143). **Read.** Used: the
  definitions of c, C, v, the band hypothesis "bounded v", and the section theta = 0.
* [h22-spin-rate-and-frame-lock](h22-spin-rate-and-frame-lock.md) sections 1 to 9. **Read in
  full.** Used: (E3) theta' = 1 - Omega is exact; (Om) Omega = -2 a0 p^3 c W x^2 + O(p^6); the
  in-plane rate of A, with mean rotation -(3 nu/8) p^4 per unit chi for every A; freezing (J4
  there); (L) Delta phi = 2 pi a0 p^5 v + O(p^6); 2 a0 sigma = 3 nu/4. That leaf is
  proved-conditional on its J1 to J5. Its J6 limits the constants to compact |A| ranges. Here
  that limit is UNIFORM-E.
* [h41-section-chart-uniform](h41-section-chart-uniform.md) section 3 (lines 195 to 250). **Read.**
  Used: |Omega| <= C_Omega p^3 from |c| <= 1/2 only, and the drift of c by O(p^3) over an arc.
* [r2-g2-scaled-secular-d-powers](r2-g2-scaled-secular-d-powers.md) section 6 (E3). **Read in the first
  attempt.** Not reopened. Nothing here rests on it beyond the name "E3 type".
* Note 184 section 2: **not reread.** It is quoted (through h22 J5) as the place that keeps c = O(p).
* The other r3-k3 leaves (chart-split, C8-centred-return-time, N185-3, N185-4, band-recentering):
  **not opened** in this attempt. Nothing rests on them.
* Mean value theorem: standard, not looked up.

Joins that no program checks:

* **J1.** theta' = 1 - Omega (h22 (E3)). phi' = a - Omega, with a the inertial apsidal rate per
  unit chi (h22 section 6, contract Step 4). Read.
* **J2.** dM/dnu = u2^(3/2)/W^2 with u2 = 1 - e^2, and n(B) dt/dchi = dM/dnu (contract Steps 3, 4). Read.
* **J3.** Contract Step 2: e >= 1/2, u2 <= 2 delta, d/(8 rho K) <= delta <= 16 d/(rho K) on the arc. Read.
* **J4.** By hand: the cancellation of (1+e)^3 > 0 in section 3.3, and the mean value theorem in 3.4.
* **Sorries (named in the program):**
  * **H22-RATES.** In normal-form coordinates Omega = -2 a0 p^3 c W x^2 + O(p^6). The theta-mean
    of the inertial apsidal rate is -a0 sigma p^4 + O(p^6). Freezing costs O(p^6) per circuit.
    This is h22 sections 4, 6 and 7.
  * **C-BAND.** c = sigma p + p^2 v + O(p^3), with v bounded on the arc. This is the band hypothesis.
  * **UNIFORM-E.** The O(p^6) constants of H22-RATES hold for all e in [1/2, 1), per unit chi.
  * **NF-FRAME.** IOm, Ia and the chi-length of one circuit of the exact section differ from those
    of the normal form by O(p^5).

No float run was used. No number here is a float.

## 0. Corrections to the question

* The task says p^3 d^(-1/2) = p (p^4/d)^(1/2) is larger than p^4/d near d ~ p^4. That is false.
  At d = p^4 it is p, against 1. In general p^3 d^(-1/2) <= p^4/d iff d <= p^2
  (`p3_over_root_d_against_p4_over_d`). It is larger than p^4 for every d < 1.
* "Is it a property of T or of omega?" T and omega have the same relative error up to O(p^6) per
  unit time. The inner longitude rate in the spin frame is 1/(2 pi I^3) + O(p^6 xi^3) (note 185
  section 4, read). So the question is about T. The answer is in section 1.

## 1. The answer

**(A) Bookkeeping (shown).** Over one section circuit (theta gains 2 pi), IOm = integral of Omega
dchi and Ia = integral of a dchi. Then

    Delta psi - 2 pi = IOm - Ia = -Delta phi.

The frame cancels in dpsi/dchi = 1 - a. It does not cancel in the chi-length of the circuit,
which is 2 pi + IOm.
(`the_circuit_increment_of_the_true_anomaly_is_two_pi_plus_frame_minus_apsides`)

**(B) Sizes in the band (reduced to the four sorries).**

    IOm      = -2 pi a0 sigma p^4 - 2 pi a0 p^5 v + O(p^6) = -(3 pi nu/4) p^4 + O(p^5),
    Ia       = -2 pi a0 sigma p^4 + O(p^6),
    Delta psi - 2 pi = IOm - Ia = -2 pi a0 p^5 v + O(p^6).

(`the_frame_angle_is_p_fourth_and_the_lock_cancels_it_against_the_apsides`,
`the_leading_frame_angle_is_minus_three_pi_nu_over_four_p_fourth`.)
So note 185 is right that Delta psi - 2 pi = O(p^4). In fact it is O(p^5). There is no p^3 term.
The frame angle alone is genuinely of size p^4, with a fixed sign. It is not O(p^5).

**(C) How the frame enters T (shown).** Integrate the rate of mu = M(nu, e) over the circuit.
This is exact (`the_return_time_splits_into_a_section_frame_term_and_the_rest`):

    n0 T - 2 pi = [M(nu0 - Delta phi, e1) - M(nu0, e0)] + Isa - Ie - In,

with Isa = integral of slope(nu(chi)) a dchi, Ie = integral of M_e e' dchi and
In = integral of (n(B) - n0) dt. The bracket is the contract's bracket. It is the only place
where the section enters, and IOm enters only through Delta phi. By the mean value theorem the
bracket is slope(nu0) times (-Delta phi), plus (10 pi/delta)|Delta e| as in the contract. So:

| Section | slope^2 at nu0 | section term, crude (contract) | section term, band (B) |
|---|---|---|---|
| apocentric (W = delta) | (1+e)^3/delta | p^3 d^(-1/2) | p^5 d^(-1/2) |
| periapsis (W >= 1/2) | at most 128 delta^3; at nu0 = 0 exactly delta^3/(1+e) | p^3 d^(3/2) | p^5 d^(3/2) |

Both band entries lie below p^4/d for 0 < p <= 1 and d <= 1
(`the_section_term_with_the_lock_lies_below_p4_over_d`). The crude periapsis entry lies below
p^4/d iff d <= p^(2/5)
(`the_crude_periapsis_frame_term_p3_d_to_three_halves_against_p4_over_d`).

**(D) The other split, and why "the frame term" is not one number.** One may instead split the
bracket at nu0 - Ia. Then IOm appears alone, in F = M(nu0 + IOm - Ia, e1) - M(nu0 - Ia, e1),
which is slope times IOm. At a periapsis section F is two-sided of size p^4 d^(3/2)
(`at_exact_periapsis_the_squared_slope_is_delta_cubed_over_one_plus_e`,
`the_periapsis_frame_term_is_two_sided_p_fourth_delta_to_three_halves`). At an apocentric
section it is p^4 d^(-1/2). But the remaining apsidal part then holds -slope(nu0) Ia. That has
the same leading term with the opposite sign. The sum is split (C). So the "frame term" depends
on the split. Only the sum of the frame and apsidal terms at the section is meaningful, and that
sum is slope(nu0) times Delta phi. With the lock it is O(p^5) times the slope.

**(E) omega and the spin frame.** omega is measured in the spin frame. That removes the frame
rotation from the inner longitude rate. It does not move the section. The section term enters
omega only through T, as a relative term (1/2 pi) slope(nu0) Delta phi. The difference between
the spin-frame and the inertial inner longitude over one circuit is about IOm in turns. That is
absolute O(p^4) against omega ~ p^(-3) d^(-3/2), so relative O(p^7 d^(3/2)). It is negligible.
So the spin frame does not absorb the term, and it does not need to.

**(F) Outside the band.** If c is of order 1 (only |c| <= 1/2, as h41 and the contract allow),
then the leading term of Omega is still -2 a0 p^3 c W x^2 (h22 section 4; only its error terms
use c = O(p)). Then IOm = -2 pi a0 p^3 c + O(p^4) and Ia = O(p^4). So Delta psi - 2 pi has a
genuine p^3 term, and (C0)'s p^3 d^(-1/2) is sharp at an apocentric section. This is why the
contract, which uses only |c| <= 1/2, cannot do better. It is not a counterexample to note 185,
which assumes c = O(p). This remark rests on h22 section 4 read at general c. It is not checked
further.

## 2. The corrected statements

**Remark (1) of the contract, corrected.** The term p^3 d^(-1/2) is slope(nu_sec) times the crude
bound 4 pi C_Omega p^3 on the integral of |Omega|. The slope is a property of the section. It is of
size d^(-1/2) only at an apocentric section (E3 type), and d^(3/2) at a periapsis section. The other
factor is a property of the orbit. In the band it is Delta phi = O(p^5), because the frame and the
apsides rotate together (the lock).

**(C0), as the contract proves it, with F3 only (no sorry).** At a periapsis section (cos nu_sec >= 0,
so W >= 1/2 along the shift), the frame part is C p^3 d^(3/2) in place of C p^3 d^(-1/2).

**(C0) in the band (four sorries).** The section term is C p^5 slope(nu_sec). It is at most
C p^5 d^(-1/2) for any section and C p^5 d^(3/2) at a periapsis section. In both cases it lies below
p^4/d. The other terms of the contract's Step 6 (Isa, Ie, In) are not touched here. They hold the
p^4 d^(-1/2) and p^4/d. So in the band

    |Rem| <= C Omega_0 (p^4 d^(-1/2) + p^4/d) <= C' Omega_0 p^4/d,

and the candidate p^3 d^(-1/2) is struck. Isa is an orbit integral, not a section term. Its bound
p^4 d^(-1/2) uses only the contract's integral of |A'|. A pointwise bound a = O(p^4 W^(3/2)) per
unit chi would make it smaller (section 5). Not claimed.

## 3. Proofs

### 3.1 (A)

From theta' = 1 - Omega and phi' = a - Omega (J1), psi' = 1 - a. The section is theta = const, so
theta gains exactly 2 pi: chi_1 - IOm = 2 pi. psi gains chi_1 - Ia. Subtract. And psi = theta - phi,
so Delta psi = 2 pi - Delta phi. QED.

### 3.2 (C)

Along the motion, with nu unwrapped and mu = M(nu, e),

    dmu/dchi = slope(nu, e) (1 - a) + M_e e',    slope = u2^(3/2)/W^2.

By J2, slope times dchi equals n(B) dt. Integrate over the circuit:

    mu(end) - mu(0) = n0 T + In - Isa + Ie.

At the end nu = nu0 + 2 pi - Delta phi. M(nu + 2 pi, e) = M(nu, e) + 2 pi (area law, contract Step 3). So
mu(end) - mu(0) = 2 pi + M(nu0 - Delta phi, e1) - M(nu0, e0). Rearranging gives (C). Split (D) adds and
subtracts M(nu0 - Ia, e1). The program checks both rearrangements. QED.

The contract writes "+ integral of G". The sign there is loose but only absolute values are used,
so nothing in the contract changes.

### 3.3 The slopes

S = slope^2 = u2^3/W^4, with u2 = delta (1+e).

* Apocentre, W = delta: S delta^4 = delta^3 (1+e)^3, so S = (1+e)^3/delta.
* Exact periapsis, W = 1 + e: S (1+e)^4 = delta^3 (1+e)^3. Cancel (1+e)^3 > 0 (J4): S = delta^3/(1+e).
  The program shows that this value solves the equation. For 1/2 <= e <= 1 it gives
  delta^3/2 <= S <= 2 delta^3/3.
* Near periapsis, W >= 1/2: S <= 16 u2^3 <= 128 delta^3. The nu-derivative of the slope is
  -2 e sin(nu) u2^(3/2)/W^3. Its square is at most 256 u2^3 <= 2048 delta^3. Program checks the scalar steps.

W >= 1/2 holds along the segment between nu0 and nu0 - Delta phi when cos nu0 >= 0 and |Delta phi| <= 1/2.
The contract's Step 5 gives |Delta phi| <= 1/2 for p small. Note 185 puts the sections near periapsis.

### 3.4 (B), from the sorries

*Frame angle.* Change the variable to theta: dchi = dtheta/(1 - Omega), so
IOm = integral of Omega dtheta + O(p^8), since Omega = O(p^4) in the band. Freeze X, Y1, c over the circuit
(H22-RATES, cost O(p^6)). The theta-mean of W x^2 is exactly 1/2 for every X, Y1
(`the_circle_means_in_the_frame_rate_are_exact`). Hence IOm = -2 pi a0 p^3 c + O(p^6), with c at the
section. The start of the circuit does not matter, as the mean is over a full turn.

*Apsidal angle.* h22 section 7: for every A the theta-mean of the inertial rotation rate of A is
-(3 nu/8) p^4 (1 + O(p^2)) = -a0 sigma p^4 + O(p^6). So Ia = -2 pi a0 sigma p^4 + O(p^6).

*Lock.* Put c = sigma p + p^2 v + E3 with E3 = O(p^3) (C-BAND). The program shows the two identities
of (B) with the errors written out: E1 - 2 pi a0 p^3 E3 and E1 - E2 - 2 pi a0 p^3 E3. Each is O(p^6).
2 pi a0 sigma = 3 pi nu/4 follows from 2 a0 sigma = 3 nu/4.

*Uniformity in d.* In chi units, (Om) and the in-plane rate of A are polynomials in x, y, X, Y1 with
|A| <= 1. Nothing divides by W or by 1 - |A|. The division by |A|^2 in phi' is harmless, as e >= 1/2.
So the leading terms are uniform up to e = 1. The error constants are not shown uniform. h22 J6 gives
them on compact ranges only. This is UNIFORM-E. Note 185 section 3 claims it ("division by the chi rate
leaves a factor xi in every perturbation"). I read that claim and did not rederive it.

*Physical coordinates.* h22 works in the normal form of note 183. The contract's section is the exact
reduced section. The two differ by a near-identity change. NF-FRAME asks that IOm, Ia and chi of one
circuit change by O(p^5) under it. Then Delta phi = Ia - IOm = O(p^5) holds in physical coordinates
too. That is the bound used. The sharp value -2 pi a0 p^5 v would need O(p^6), which is not asked.

### 3.5 What the sorries give, and what is unconditional

* Unconditional (contract plus 3.3): the frame part of (C0) at a periapsis section is C p^3 d^(3/2).
* With the four sorries: Delta psi - 2 pi = O(p^5), and the section term is O(p^5 slope(nu_sec)).

## 4. Why the first attempt's INNER-AVG is not needed

In the normal form (h22 J1) the inner mean longitude is gone. Omega has no inner-frequency part.
Its only variation within a circuit is through theta, and the theta-mean is exact. The inner
oscillation lives in the change from normal-form to physical coordinates. An estimate of size:
the torque on s per unit physical time is O(p^6 W^3), and it oscillates at the inner frequency,
so the oscillating part of s has amplitude O(p^6). That would make the frame angle change by
O(p^6). This is a sketch, and it is why NF-FRAME asks only O(p^5). It is not shown.

## 5. Open, as smaller statements

* **H22-RATES** and **C-BAND** are the conditions of h22. Nothing new is needed from them.
* **UNIFORM-E.** Show that the error terms of h22 sections 4 and 6, per unit chi, have constants
  independent of e in [1/2, 1). The natural route is note 185 section 3: each perturbation of size
  M xi^3 per unit time gives O(M xi) per unit chi.
* **NF-FRAME.** Bound the change of IOm, Ia and chi under the normal-form transformation by O(p^5)
  at both ends of a circuit.
* **Pointwise a (not claimed).** |T x h| dt <= C p^4 W^2 dchi, since 1/R^2 = K^2 W^2/H^4. And
  |V x h'|/K dt <= C p^4 W^(3/2) dchi, since |A + N|^2 = 2W - u2 <= 2W. So a = O(p^4 W^(3/2)) per unit chi.
  Then slope times a = O(p^4 u2^(3/2) W^(-1/2)). Its integral is O(p^4 d^(3/2) log(1/d)). So Isa would
  be far below the contract's p^4 d^(-1/2). I have not checked the constants or the division by e.
  If it holds, (C0) in the band is O(p^4/d), coming from Ie and In (eccentricity and energy).
* **Float check.** None was run. A direct integration with c = sigma p would show
  IOm ~ -(3 pi nu/4) p^4 and Delta phi ~ 2 pi a0 p^5 v. That would be evidence only.

## 6. Checks run

`uv run chemlean three_bodies/leaves/r3-k3-twist-frame-term.chem.py` prints "not finished (14 theorems;
resting 1 on sorry, 12 on assumptions)". With `--sorries` it lists exactly H22-RATES, C-BAND,
UNIFORM-E and NF-FRAME. I did not run the test suite or ruff, as the task asked.
