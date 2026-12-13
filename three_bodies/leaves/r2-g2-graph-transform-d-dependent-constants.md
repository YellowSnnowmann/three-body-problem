# r2. The graph transform with d-dependent constants

Lemma `r2-g2-graph-transform-d-dependent-constants`. Round 2, serves G2
(H41 chart). Kind: reduction of
[h41-graph-transform-gap](h41-graph-transform-gap.md) (called h41 below).
Checks: [r2-g2-graph-transform-d-dependent-constants.chem.py](r2-g2-graph-transform-d-dependent-constants.chem.py).

**Status: proved-conditional.** Every step is shown, but on four named
inputs (JD1 to JD4 below): the hypotheses A2' to A5' with their exponents,
the two hand lemmas of h41 (re-read here, not machine checked), and the
cost of the change of basis P. The chemlean file checks the scalar
arithmetic only. The old statement survives with one correction to its
constants and one correction to its proof text. Both are listed in
section 6.

## Sources and joins

Sources.

* h41 sections 1 to 6 (statement, Lemma A, Lemma B, iteration,
  limit). **Read, all of it.** This lemma is a re-reading of it.
* Hirsch-Pugh-Shub, Fenichel. **Named only, not read, not used.**
* Faa di Bruno's formula. **Quoted** as a standard fact.
  Arzela-Ascoli. **Quoted.**
* Notes 183 and 184. **Not reread here.** The hypotheses A2' to A5' are
  inputs, with exponents left as parameters.

Joins that no program checks.

* **JD1.** Lemma A (factor 1 + 300 e) is a hand proof (h41 section 3).
  I re-read it with e arbitrary. It uses only e <= 1/100 and the Bell
  number 203. No d enters. Not machine checked.
* **JD2.** Lemma B (inverse of id + G) is a hand proof (h41 section 4).
  Re-read with e = C' d^(-b2) p^9. The constants B_m depend on m alone.
  Not machine checked.
* **JD3.** The exponents b2 to b5 and a3 are inputs. How they come out of
  the original coordinates is a recipe (section 5), not shown.
* **JD4.** On the band, |P|, |P^-1| <= C d^(-c0) and
  d_t^j P <= C d^(-c0-j). This is a hypothesis on note 184, not shown.
* **JD5.** C^6 bounded and C^0 convergent gives a C^5 limit
  (Arzela-Ascoli). Standard, not run.
* **JD6.** The slow rate is at least kappa d^(a3) p^5 on the whole
  extended cylinder, including the collar where e(t) is extended past the
  band. Not rechecked. See section 6, item 3.

A float run is used nowhere. No number here comes from a run.

## 1. The statement, with d in it

Fix d in (0, d0]. Coordinates (lambda, T = t/p^12, y in R^4, |y| <= 1),
y = (y_s, y_u). The map is x+ = F(x,y), y+ = D(T) y + r(x,y), x = (lambda, T).
Norm: maximum over orders 0 to 6 of the sup of the derivative, in all
variables. Constants C, kappa, a3, b2, b3, b4, b5 do not depend on d or p.
They may depend on N (see section 6, item 2). The integers M >= 1 and
N >= M+7 are fixed.

* **(A1')** As A1 of h41: the whole cylinder.
* **(A2')** ||F - id_x||_{C^6} <= C d^(-b2) p^9.
* **(A3')** D diagonal. D_s entries <= 1 - kp, D_u entries >= 1/(1 - kp),
  where **kp = kappa d^(a3) p^5**, and ||D||_{C^6} <= C d^(-b3) p^12.
  Also kp <= 1/2.
* **(A4')** ||r||_{C^7} <= C d^(-b4) p^12 on |y| <= 1.
* **(A5')** ||r(.,0)||_{C^6} <= C d^(-b5) p^N.
* **(A6')** p <= p0(d) = c d^(e0), with c > 0 independent of d, p, and

      e0 = max{ (a3+b2)/4, (a3+b3)/7, (a3+b4)/7, (a3+b5)/(N-M-5) }.

  Since N - M >= 7 the last entry is at most (a3+b5)/2. So one may
  also take e0 = max{ (a3+b2)/4, (a3+b3)/7, (a3+b4)/7, (a3+b5)/2 }.

**Claim.** For p <= p0(d) the iteration h -> n(h) from h = 0 stays in the
C^6 ball of radius p^M, converges uniformly and geometrically (ratio
1 - kp/2) to a C^5 graph h_inf that is invariant and satisfies

    ||h_inf||_{C^5} <= rho_* = (4 C / kappa) d^(-(a3+b5)) p^(N-5).

In the original coordinates, with J4 (section 4), the surface lies within

    C' d^(-(a3 + b5 + c0 + 5)) p^(N-65)

of z_*(t) in C^5(lambda, t). So the same N >= max(M+7, J+65) gives J.
The d-power of the distance is b' = a3 + b5 + c0 + 5.

The theorem is for each fixed d. It is not uniform as d -> 0 with p
fixed. It is uniform on the set d >= (p/c)^(1/e0) (section 5).

## 2. The margins, one by one

Put E = B* C2 d^(-b2) p^9, with C2 the constant of (4.1) of h41 (it is C
times a combinatorial number) and B* = max(2, B_2, ..., B_6) the constant
of Lemma B. The factor B* is needed because Lemma A is applied to
phi = f_h^-1, for which Lemma B gives only ||D phi - I|| <= 2 e_G and
||D^m phi|| <= B_m e_G, with e_G = C2 d^(-b2) p^9. So the "e" of Lemma A
is B* e_G, not e_G. (Review fix: the first draft took E = e_G, which
silently dropped B*. h41 hid it inside C''. It changes constants only,
not any exponent.) Put L3 = C3 d^(-b3) p^12 (Leibniz terms of
D), L4 = C4 d^(-b4) p^12 (the term R h), S = C d^(-b5) p^N.
The one-step estimate of h41 (5.2) reads, now with the factor
(1 + 300 E) from Lemma A:

    ||n(h)|| <= (1 + 300 E) [ (1 - kp + L3 + L4) ||h|| + S ].      (2.1)

**What has to hold.** Three smallness conditions, each of the form
"error <= kp/8":

| Name | Condition | Same as | Needs p <= |
|---|---|---|---|
| M2 | 300 E <= kp/8 | 2400 C2 d^(-b2) p^4 <= kappa d^(a3) | c d^((a3+b2)/4) |
| M3 | L3 <= kp/8 | 8 C3 d^(-b3) p^7 <= kappa d^(a3) | c d^((a3+b3)/7) |
| M4 | L4 <= kp/8 | 8 C4 d^(-b4) p^7 <= kappa d^(a3) | c d^((a3+b4)/7) |

The conditions M2, M3, M4, with kp <= 1, give three consequences.

* (i) E <= 1/2400, so Lemma A and Lemma B apply (they need
  e <= 1/100). So the hypothesis "e <= 1/100" of Lemma A is not a
  fourth condition. It follows from M2.
* (ii) (1 + 300E)(1 - kp + L3 + L4) <= 1 - kp/2. Because
  1 - kp + L3 + L4 <= 1, the product is at most
  1 - kp + L3 + L4 + 300 E <= 1 - kp + 3kp/8.
  (chemlean: `one_step_factor_is_below_one_minus_half_margin`.)
* (iii) 1 + 300 E <= 2, so the additive term is at most 2S.
  (chemlean: `additive_term_survives_the_same_factor`.)

**Fixed point size.** From (2.1), (ii), (iii), an invariant ball has
radius rho with (1 - kp/2) rho + 2S <= rho, that is rho >= 4S/kp. Take
rho_* = 4S/kp = (4C/kappa) d^(-(a3+b5)) p^(N-5).
(chemlean: `small_ball_radius_is_invariant`.)

**The ball of radius p^M.** It is invariant if 2S <= (kp/2) p^M, i.e.

    4 C d^(-b5) p^(N-M-5) <= kappa d^(a3).                          (M5)

This needs p^(N-M-5) <= kappa d^(a3+b5) / (4C), so
p <= c d^((a3+b5)/(N-M-5)). (chemlean: `ball_p_to_the_M_is_invariant`.)
Since N - M - 5 >= 2 and p <= 1, p^(N-M-5) <= p^2, so
p <= c d^((a3+b5)/2) suffices. M5 also gives rho_* <= p^M, which is
needed so that the start h = 0 and all iterates lie in the ball.

**The C^0 contraction (h41 5.3).** The three cross terms are, in the
notation above: a term from the p^9 shear of f_h (size at most
2 p^M * 2 C2 d^(-b2) p^9, from |D g2| times |phi1 - phi2|_0), a term
from the unstable composition (size p^M C2 d^(-b2) p^9), and the mean
value term of r (size C4 d^(-b4) p^12). Together at most
B <= 3 kp/8 provided M2 and M4 hold with their constants enlarged by a
fixed factor (the constants in the table above are chosen with room: the
two shear terms are together at most 6E <= kp/400, since p^M <= 1, and
the r term is at most L4 <= kp/8). Then the factor is 1 - kp + B <= 1 - kp/2.
(chemlean: `difference_contracts_with_d_constants`.)

**Translation of a threshold into a margin.** If p^4 <= c4 d^(a+b)
then d^(-b) p^4 <= c4 d^a. This is the only property of powers of d used
(chemlean: `p_threshold_turns_into_a_margin_bound`, with the product
law d^(-b) d^(a+b) = d^a as hypothesis).

**So** p0(d) = c d^(e0) with e0 = max of the exponents of M2, M3, M4, M5,
and c is the smallest of the four constants, which depend on C, kappa
and the orders only (and on N through C in A5').

## 3. Lemma A and Lemma B with d-dependent e

**Lemma A (h41 section 3).** Statement: if ||D phi - I|| <= e and
||D^m phi|| <= e for 2 <= m <= 6, e <= 1/100, phi onto, then
||g o phi|| <= (1 + 300 e) ||g||. I re-read the proof. It uses: Faa di
Bruno counts (sum of the counts at order k is the Bell number, at most
203), the bound (1+e)^6 <= 1 + 7e, and (1+e)^5 <= 1.07. None of these
involves d. The proof applies to any e. Here e = C2 d^(-b2) p^9 and the
factor is 1 + 300 e. **The "factor-300" is d-free. Only e carries d.**
This is JD1.

**Lemma B (h41 section 4).** (Review note: Lemma A is applied to the
inverse with e = B* e_G, see section 2.) If ||D^m G|| <= e <= 1/100 for 1 <= m <= 6
then psi = id + G has an inverse phi with ||D phi - I|| <= 2e and
||D^m phi|| <= B_m e. The induction uses only that the matrix inverse
has bounded derivatives near I and the Faa di Bruno shape. B_m depend
on m alone. Here e = C2 d^(-b2) p^9. This is JD2. The difference
estimate |phi1 - phi2|_0 <= |G1 - G2|_0 / (1 - e) is d-free as well.

**The inverse is "close to the identity" in the right sense:** the
size e is d-dependent, and e <= kp/2400 is what M2 asks. So closeness
is measured against the contraction margin and not against 1. That is
the one real change in reading: M2 is stronger than e <= 1/100 by the
factor kp/24 = kappa d^(a3) p^5 / 24, and it is M2 that sets e0.

**The graph map (4.1) of h41.** G_h(x) = Phi(x, h(x)). Each D^m G_h is a
sum of terms with some D^j Phi, j >= 1, times derivatives of
x -> (x, h(x)), bounded by 2 for order 1 and by ||h|| <= p^M <= 1 for
orders 2 to 6. So ||D^m G_h|| <= C2 d^(-b2) p^9 with C2 = (combinatorial
constant) * C. (4.2) of h41 gives
|G_h - G_h'|_0 <= C d^(-b2) p^9 |h - h'|_0, the same exponent.

## 4. The change from the weighted eigenbasis (J4, redone)

Original coordinates: z = z_*(t) + P(t) y (the factor p^12 that h41
section 6 displays is **not** taken. See section 6, item 1).
The surface is y = h(lambda, T), T = t/p^12, so

    z(lambda, t) - z_*(t) = P(t) h(lambda, t/p^12).

**Hypothesis JD4.** On the band, e(t) >= d, P(t) is a matrix function
of e(t) (and of the other slow data, smooth) with
|P|, |P^-1| <= C d^(-c0), and, because e'(t) is bounded and each
derivative in e of a function homogeneous of degree -c0 in e costs
1/e <= 1/d: d_t^j P <= C d^(-c0-j) for 1 <= j <= 5. P does not depend
on lambda. This is a **hypothesis**. It is the content of note 184
(e(t)^-1 enters P through the eigenvector weights) and is not shown here.

**Derivatives.** Leibniz on P(t) h(lambda, t/p^12), order at most 5 in
(lambda, t), with j derivatives on P and k <= 5 t-derivatives on h:

    |d^a_lambda d^k_t (h(lambda, t/p^12))| <= p^(-12k) ||h||_{C^5},
    |d^j_t P| <= C d^(-c0-j).

The sum of terms is at most C d^(-c0-5) p^(-60) ||h||_{C^5}
(constants: binomial, at most 2^5, times C; d <= 1 so d^(-c0-j) <= d^(-c0-5);
p <= 1 so p^(-12k) <= p^(-60)). With ||h_inf||_{C^5} <= rho_*,

    ||z - z_*||_{C^5} <= C d^(-(c0+5)) p^(-60) (4C/kappa) d^(-(a3+b5)) p^(N-5)
                        = C'' d^(-(a3+b5+c0+5)) p^(N-65).

(chemlean: `exponent_after_rescaling_with_d`, the power identity.)

If the chart was also moved by a change of lambda or T that mixes
t (a "chart derivative"), the cost is d^(-1) per t-derivative of that
map, not more, and enters in the same way: replace c0 + 5 by
c0 + 5 + 5 s for s the number of such factors. I did not find such a
mixing in h41 and have not assumed it. Noted as an open reading.

## 5. Where the b exponents come from, and the band edge (recipe, JD3)

**Recipe.** Suppose the map in original coordinates is smooth in t only
through e(t) >= d, so each t-derivative of a coefficient costs 1/d, and
its T-derivative costs p^12/d. Suppose each y-derivative in the chart
costs d^(-c0) (it passes through P and P^-1).

* T-derivatives of order k <= 6: (p^12/d)^k <= p^12/d as soon as
  **p^12 <= d** (chemlean: `p12_below_d_makes_t_derivatives_cost_one_power`).
  This is why D keeps the prefactor p^12 and F - id keeps p^9, with
  one extra d^(-1). The condition p^12 <= d is p <= d^(1/12), exponent
  1/12. It is implied by M2 to M5 whenever e0 >= 1/12, which holds if
  a3 + b2 >= 1/3. If one is not sure of that, add 1/12 to the maximum
  in e0. I add it: **e0 := max{ ..., 1/12 }** in the final statement
  when the recipe is used. (Under the bare hypotheses A2' to A5' it is
  not needed.)
* Then b_j = b_j^0 + 7 s, where b_j^0 is the exponent of the
  undifferentiated coefficient in the chart (including the P, P^-1
  factors: 2 c0), and s = max(1, c0) is the cost per derivative, at most 7
  derivatives (6 plus the extra one for r in C^7).

This recipe is **not a proof** of the b's. It says what to check when
note 184's coefficients are computed.

**The band edge, and the meaning of kappa.** The slow rate at the
chart is Delta p^2 e(t), and e(t) >= d on the band. The rate needed
in A3' is kappa d^(a3) p^5. So:

* If the other, faster rates are at least p^5 times a constant, then
  the minimum of the rates is at least min(Delta p^2 d, k0 p^5). For
  p^3 <= Delta d / k0 this is k0 p^5: **kappa is d-free, a3 = 0**, at
  the price of one more threshold p <= c d^(1/3), exponent 1/3 in e0.
* Otherwise a3 = 1, kappa = min(Delta, k0) (the rate Delta p^2 d >=
  kappa d p^5 holds for p^3 <= 1, and k0 p^5 >= kappa d p^5 as d <= 1).

Which case holds I did not check (it needs the rates of notes 183, 184
that A3 is taken from). Both are covered by the theorem as stated, with
a3 in {0, 1}. The leaf h41 said "kappa does not depend on d". That is
true in the first case, **after** the extra threshold p <= c d^(1/3), and
false in general without it. This is the correct form of the remark in
the task: kappa may be taken d-free only at the price of that threshold.

**Uniformity in d.** p <= c d^(e0) is the same as d >= (p/c)^(1/e0).
(This needs e0 > 0. If e0 = 0 there is no restriction on d.)
So the theorem holds for all d in [(p/c)^(1/e0), d0] with the same
constants. The band may shrink to the edge d ~ p^(1/e0) as p -> 0,
no further. (If e0 is large this is a very thin band reaching down to
d ~ p^(1/e0), and the distance bound C d^(-b') p^(N-65) then loses the
power d^(-b') ~ p^(-b'/e0); the exponent of p is then N-65-b'/e0, and so
a larger N is needed. That is a consequence of the d-dependent statement
and not shown further.)

## 6. What changed against h41, and what was found

1. **Section 6 of h41 is inconsistent.** It displays
   z = z_* + P(t) p^12 h(lambda, t/p^12) and then computes the distance
   without the factor p^12 (and says "no gain is taken"). Both cannot be
   the text. Here I use no factor p^12. That is weaker (true in both
   readings, since p^12 <= 1). If the p^12 factor is real, the distance
   is smaller by p^12 and J = N - 53 holds, as h41 remarks. **Not
   resolved by me; it is a point for whoever owns the chart.**
2. **The b exponents may depend on N.** A5' says the remainder
   r(.,0) = O(p^N) with a constant. Averaging to order N will in general
   cost d^(-q N) for some q (each averaging step divides by a
   d-dependent small divisor). So b5 = b5(N) and C = C(N), and so
   e0, c, b' all depend on N. This does not break the logic, since the
   order of choices is: d, then J and M, then N, then p0(d, N). But a
   later step that lets N grow with p, or d with p, cannot use this
   statement. **I could not check q;** notes 183 and 184 are not reread.
3. **kappa.** See the end of section 5. It is d-free only after the
   threshold p <= c d^(1/3), and in that reading e0 >= 1/3.
4. **Fixed point constant.** h41 states 2C/kappa. With the factor
   (1 + 300 e) on the additive term (it was absorbed without a word
   in h41 (5.2)) the constant is 4 C / kappa. This is a change of the
   number 2 to 4 only. The task text writes 2C because C is generic.
5. **Condition M2 is stronger than the "e <= 1/100" of Lemma A.**
   h41 ran both with the same condition C p^4 <= kappa / 2. With the
   d-dependent margin, e must be compared with kappa d^(a3) p^5 / 2400,
   not with 1/100. That is where e0 = (a3 + b2)/4 comes from.
6. **Nothing is false.** No hypothesis was strengthened beyond adding
   p <= p0(d). The claim of h41 is correct for each fixed d, as the task
   says, once its constants are read as above.

## 7. Summary of the d-exponents

| Quantity | d-exponent | From |
|---|---|---|
| threshold p0(d) = c d^(e0) | e0 = max{(a3+b2)/4, (a3+b3)/7, (a3+b4)/7, (a3+b5)/2} (and 1/12 if the recipe of section 5 is used) | M2, M3, M4, M5 |
| size ||h_inf||_{C^5} | -(a3 + b5) | rho_* = 4S/kp |
| distance in (lambda, t) | -(a3 + b5 + c0 + 5) | rho_* times P and 5 t-derivatives |
| p-exponent of distance | N - 65 | as h41 |
| uniform range of d | d >= (p/c)^(1/e0) | p <= p0(d) |

## 8. What is not shown

* The hypotheses A2' to A5', their exponents, and JD4: inputs.
* Uniqueness of the invariant surface. Not claimed (as h41).
* The hand proofs of Lemmas A and B are re-read, not machine checked.
* Regularity of h_inf above C^5. Not claimed.
* The value of a3 (0 or 1), of c0, and the N-dependence of b5.

## 9. Run

    uv run chemlean three_bodies/leaves/r2-g2-graph-transform-d-dependent-constants.chem.py
    uv run chemlean --sorries three_bodies/leaves/r2-g2-graph-transform-d-dependent-constants.chem.py

The first reports nine theorems, one resting on sorry (the joins), the
rest on their assumptions. The second lists JD1 to JD6.
