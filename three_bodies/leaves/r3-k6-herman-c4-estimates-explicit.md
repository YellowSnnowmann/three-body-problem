# r3-k6 The C^4 estimates of the Herman chart, with explicit constants

Status: **proved-conditional** (adversarial review: two small constant slips fixed in sec 4, nothing else found wrong). Four inductions on the order are shown by
hand below and checked by no program (they are the four named `sorry` of
the `.chem.py`). The hypotheses on W and tau come from h43 and r2-g4 and
are used as read. The statement of the task is true in its first part
and needs three corrections (sec 0): one in the inverse bound, one in
where the loss p^-3 sits, one in the regularity count.

## Joins made by reading, and sources

* J1. The C^k norm is the recursive one of r2-g4 (J3 there): ||f||_{C^0} =
  sup|f|, ||f||_{C^k} = sup|f| + sum_i ||d_i f||_{C^(k-1)}, sups at
  interior points. For a map, the norm is the sum over its components.
  A convention, not a source.
* J2. Hypotheses on W = p^3 omega~ (C^4 or C^5, ||W||_{C^5} <= M free of
  p, W_t >= mu > 0 with mu about Omega0'/2) and on tau (||tau||_{C^4} <= p^N
  from R1). I **read** them in h43-herman-normal-form.md (sec 1, 2, 4, 6)
  and r2-g4-c4-composition-bound.md (J1, J2, sec 0, 4). R1 to R3 and the
  strip facts are hypotheses here, not re-derived.
* J3. The four inductions (Leibniz, composition, reciprocal, inverse
  recursion) are hand proofs. No program checks them.
* Sources: Faa di Bruno and the inverse function theorem are textbook.
  **Not looked up; quoted from memory; nothing rests on them.** The proofs
  below use only the chain rule, Leibniz, the Neumann series and the
  inverse function theorem for C^1 maps (the last as plain calculus).
* Float runs: none.

## 0. The statement, corrected

1. **Part (1), the composition bound: true,** with an explicit constant
   (sec 1): ||g o Phi||_{C^4} <= 169 (1+M)^4 ||g||_{C^4}. It needs only the
   derivative DPhi, not the sup of Phi, so Phi on all of R^2 is fine.
2. **Part (2), the inverse bound, is ill-posed as written.** On R^2 a map
   with ||DPhi - I|| <= 1/2 is close to the identity, so Phi^-1 is
   unbounded, and "||Phi^-1||_{C^4} <= C'(M)" is false (it contains the
   sup). The corrected form (sec 3): ||Phi^-1 - id||_{C^4} <= m0 + C'(M)
   where m0 = ||Phi - id||_{C^0}, and ||D Phi^-1||_{C^3} <= C'(M).
   Both are explicit.
3. **The chart map does not satisfy the hypothesis of (2).** For
   Chi(lambda,t) = (lambda, omega~ - n - gamma0) the entry d_t omega~ is
   p^-3(Omega0' + o(1)), far from 1, so ||DChi - I|| <= 1/2 fails and
   ||DChi||_{C^3} is of size p^-3, not free of p. Applying (1) to Chi
   would give (1 + M)^4 ~ p^-12 (program:
   `naive_composition_through_the_chart_would_cost_p_to_the_minus_twelve`).
   The right route is the **inverse chart** (lambda, r) -> (lambda, T),
   whose derivatives are bounded in p (sec 4). Sec 4 gives the
   estimate for it, by the parametrised version of (2).
4. **Where the p^-3 sits.** The function psi(lambda,r) =
   tau(lambda, T(lambda,r)) has ||psi||_{C^4} <= C p^N with **no loss at
   all** (not p^(N-3)). The one factor p^-3 belongs to the r-displacement
   phi = r_+ - r = p^-3 [tau^ Q + ...] of h43 sec 4 and r2-g4 sec 4, which
   multiplies psi by p^-3 once; so ||phi||_{C^4} <= C p^(K-3), K the
   exponent of tau and b. The wording of the task ("phi = tau o chart^-1
   has norm p^(K-3)") merges the two. Both sentences are true as bounds
   (the first is weaker), but the accurate one is: psi is O(p^N), phi is
   O(p^(N-3)).
5. Regularity: C^4 of T needs W in C^4 only (sec 4). W in C^5 is used in
   r2-g4 for Q in C^4 and not here.

## 1. Composition: explicit Faa di Bruno

**Leibniz.** ||fg||_{C^k} <= 2^k ||f||_{C^k} ||g||_{C^k}.
*Proof.* k = 0 is clear. For k >= 1, d_i(fg) = (d_i f) g + f d_i g. Write
f_k = ||f||_{C^k}, f_0 = sup|f|, and likewise g. By the case k-1,
Leibniz and sum_i ||d_i f||_{C^(k-1)} = f_k - f_0:

    ||fg||_{C^k} <= f_0 g_0 + 2^(k-1) [(f_k - f_0) g_k + f_k (g_k - g_0)]
                  = 2^k f_k g_k - 2^(k-1)(f_0 g_k + f_k g_0) + f_0 g_0.

(used f_(k-1) <= f_k.) Since g_k >= g_0 and f_k >= f_0, the last two
terms sum to at most -2 f_0 g_0 + f_0 g_0 <= 0 for k >= 1 (program:
`leibniz_last_step_sup_term_is_absorbed`). QED.

**Lemma A'** (composition). Let Psi: U -> R^n be C^k on an open set U in
R^m, with image inside the open set V where f is C^k. Put D_k =
||DPsi||_{C^(k-1)} = sum_{i,j} ||d_i Psi_j||_{C^(k-1)}. Then

    ||f o Psi||_{C^k} <= A_k ||f||_{C^k} (1 + D_k)^k,
    A_0 = 1,  A_k = 1 + 2^(k-1) A_(k-1):  A_1..A_4 = 2, 5, 21, 169.

*Proof.* k = 0: sup|f o Psi| <= sup|f|. Take k >= 1 and the case k-1.
d_i(f o Psi) = sum_j (d_j f o Psi) d_i Psi_j. For k-1 >= 1, the case k-1
on d_j f gives ||d_j f o Psi||_{C^(k-1)} <= A_(k-1) ||d_j f||_{C^(k-1)}
(1 + D_(k-1))^(k-1); for k = 1 the norm is just sup|d_j f|. Use ||d_j
f||_{C^(k-1)} <= ||f||_{C^k} and D_(k-1) <= D_k. By Leibniz:

    sum_i ||d_i(f o Psi)||_{C^(k-1)}
       <= 2^(k-1) A_(k-1) ||f||_{C^k} (1 + D_k)^(k-1) sum_{i,j} ||d_i Psi_j||_{C^(k-1)}
        = 2^(k-1) A_(k-1) ||f||_{C^k} (1 + D_k)^(k-1) D_k.

Add the sup norm (<= ||f||_{C^k}) and use D_k <= 1 + D_k:
||f o Psi||_{C^k} <= ||f||_{C^k} [1 + 2^(k-1) A_(k-1) D_k (1+D_k)^(k-1)]
<= A_k ||f||_{C^k} (1+D_k)^k. QED (program: `composition_constants_recursion_a_k`).

**Part (1).** With g in C^4(R^2), Phi in C^4 and ||DPhi||_{C^3} <= M (the
sum of the four entries), Lemma A' with k = 4 gives

    ||g o Phi||_{C^4} <= 169 (1 + M)^4 ||g||_{C^4}.      C(M) = 169(1+M)^4.

Nothing is assumed on sup|Phi|, and no convexity: every step is pointwise.

## 2. The reciprocal

**Lemma R.** Let h in C^k with h >= 1/rho > 0 and ||h||_{C^k} <= H. Then
q = 1/h satisfies ||q||_{C^k} <= R_k with R_0 = rho, 
R_k = rho + 4^(k-1) R_(k-1)^2 H.
*Proof.* d_i q = -q^2 d_i h (program: `reciprocal_derivative_identity`).
Leibniz twice: ||q^2 d_i h||_{C^(k-1)} <= 2^(k-1) 2^(k-1) ||q||^2_{C^(k-1)}
||d_i h||_{C^(k-1)}; sum over i gives <= 4^(k-1) R_(k-1)^2 H. Add sup q <= rho.
QED. For rho = 4: R_1 = 4 + 16H, R_2 = 4 + 4 R_1^2 H, R_3 = 4 + 16 R_2^2 H,
a polynomial in H of degree 7.

## 3. The inverse of a near-identity map (corrected part 2)

**Lemma I.** Let Phi: R^2 -> R^2 be C^4 with the operator norm of
E = DPhi - I at most 1/2 pointwise, ||DPhi||_{C^3} <= M, and
m0 = sup|Phi - id| < infinity (the sup norm of the map is the sum of the sups of its two components, as in J1; then sup|Psi - id| = m0 exactly). Then Phi is a C^4 diffeomorphism of R^2,
Psi = Phi^-1 satisfies sup|Psi - id| = m0 and

    ||DPsi||_{C^3} <= C'(M) := D^(3),  ||Psi - id||_{C^4} <= m0 + D^(3) + 2,

with D^(0) = 8, K = 8 M R_3 (rho = 4, H = 16 M^2),
D^(k) = 4 A_k K (1 + D^(k-1))^k for k = 1, 2, 3.

*Proof.*
* Global diffeo. |Phi(x) - Phi(y) - (x - y)| <= |x-y|/2, so Phi is
  injective. For y fixed, x -> y - (Phi(x) - x) is a 1/2-contraction of
  R^2, so it has a fixed point: Phi is onto. DPhi is invertible, so by
  the inverse function theorem Psi is C^4.
* Pointwise matrix facts. For A = I + E with ||E||_op <= 1/2: Neumann
  series gives ||A^-1||_op <= 2, so every entry of A^-1 is at most 2 and
  the four sum to at most 8 (program: `inverse_matrix_norm_is_at_most_two`).
  The singular values lie in [1/2, 3/2] and det(I + sE) is nonzero on
  s in [0,1] so det A > 0, hence det A >= 1/4 (program:
  `inverse_matrix_determinant_is_at_least_a_quarter`).
* Sup of Psi - id: for y = Phi(x), Psi(y) - y = -(Phi(x) - x).
* The inverse formula. DPsi = N o Psi where N = adj(DPhi) / det(DPhi),
  a function of x. det(DPhi) = ad - bc has C^3 norm at most 16 M^2 = H
  (program: `determinant_c3_norm_bound`) and is >= 1/4, so by Lemma R,
  ||1/det||_{C^3} <= R_3. Each entry of N is plus or minus an entry of
  DPhi (norm <= M) times 1/det: by Leibniz with 2^3 = 8,
  ||N_ij||_{C^3} <= 8 M R_3 = K.
* Induction on k = 1, 2, 3. Lemma A' for N_ij o Psi with Psi in C^k
  gives ||N_ij o Psi||_{C^k} <= A_k K (1 + D_k)^k where D_k =
  ||DPsi||_{C^(k-1)}. Sum over four entries: D^(k) as defined,
  starting at the sup bound D^(0) = 8. Each step raises the known order
  of DPsi by one, which is allowed because N is C^3.
* The norm of Psi - id: sup <= m0, plus the C^3 norm of D(Psi - id) =
  DPsi - I, at most D^(3) + 2 (the identity has two entries equal to 1).
  QED.

The constants are explicit polynomials in M: R_3 is of degree 7 in H =
16 M^2, so K has degree 15 and D^(3) a polynomial in M of degree about
3 * 3 * 15 (nested). They are not sharp, and nothing needs them to be:
they are free of p.

## 4. The chart of the Herman lemma

**Setup (J2, read).** W(lambda,t) = p^3 omega~(lambda,t) is C^4 on the
strip S = T x [2d,5d], ||W||_{C^4} <= M, W_t >= mu > 0, M, mu, d free of p.
Chi(lambda,t) = (lambda, omega~ - n - gamma0); then r = p^-3 W - n - gamma0,
d_t r = p^-3 W_t.

**Lemma B' (inverse chart).** Let u(lambda,s) be the solution of W(lambda,
u) = s, defined on D = image of W, and T(lambda,r) = u(lambda, p^3(r + n
+ gamma0)). Then ||u||_{C^4(D)} <= B(M,mu,d) and, for 0 < p <= 1,
||T||_{C^4} <= B, ||d_r T||_{C^3} <= p^3 B, with B free of p.

*Proof.* Psi_u := (lambda, u). Differentiating W(lambda,u) = s:
u_s = (1/W_t) o Psi_u, u_lambda = -(W_lambda/W_t) o Psi_u, as in
r2-g4 Lemma B. The derivative of Psi_u has entries 1, 0, u_lambda, u_s
(a pointwise sum at most 2 + (1 + M)/mu =: D^(0), program:
`chart_inverse_first_row_is_bounded`). Now 1/W_t and W_lambda/W_t are in
C^3: W_t, W_lambda have C^3 norm <= M and W_t >= mu, so Lemma R (with
rho = 1/mu, H = M; the recursion is the same with R_0 = rho) and Leibniz
bound them by 8 M R_3 and R_3 (in terms of M, mu); put K' = (1 + 8M) R_3,
which bounds the two together (R_3 alone need not be below 8 M R_3 when M
is small). Then for k = 1, 2, 3, Lemma A' with Psi_u gives
||DPsi_u||_{C^k} <= 1 + A_k K' (1 + D^(k-1))^k =: D^(k) (two nonconstant
entries, plus the constant entry 1 of C^k norm 1, which the first version
of this proof left out; review fix). So ||DPsi_u||_{C^3} <= D^(3), and
||u||_{C^4} <= sup|u| + ||Du||_{C^3} <= 5d + D^(3). This is the same
induction as sec 3, on the parametrised inverse; the closeness-to-identity
step is replaced by W_t >= mu. The first-row sum uses |u_lambda| <= M/mu.
The map (lambda,r) -> (lambda, p^3(r+c)) is linear in r, so
d_lambda^j d_r^k T = p^(3k) (d_lambda^j d_s^k u) (program:
`the_s_argument_is_linear_in_r_with_slope_p_cubed` of r2-g4). With p <= 1
each p^(3k), k >= 1, is at most p^3. QED.

Regularity: u in C^4 used W in C^4 only (derivative bounds of W_t,
W_lambda in C^3).

**Output (the corrected claim).** Put Phi = (lambda, T) = Chi^-1 on |r| <
2.9 (the strip of h43 sec 3, J2 of r2-g4). Its derivative
DPhi = [[1,0],[T_lambda, T_r]] has ||DPhi||_{C^3} <= 2 + B =: M_chart,
free of p. Then:

* psi(lambda,r) = tau(lambda, T(lambda,r)) = tau o Phi: by Part (1),
  ||psi||_{C^4} <= 169 (1 + M_chart)^4 ||tau||_{C^4} <= C p^N, **with
  no negative power of p.** The same holds for b o Phi and for every
  C^4 function of the strip whose C^4 norm is p^N.
* The r-displacement of h43 sec 4 is phi = p^-3 [tau^ Q + (b o Phi - b o
  Phi0)] with tau^ = tau o Phi0, Phi0 = (lambda, T), Q C^4 bounded (r2-g4
  sec 4, which uses W in C^5). By Leibniz with 2^4 = 16:
  ||phi||_{C^4} <= p^-3 (16 C p^N C + 2 C p^K) <= C'' p^(K-3), K = min(N, K_b).
  One factor p^-3, paid once (program:
  `pulling_back_through_the_inverse_chart_loses_no_power_of_p`: p^9/p^3 =
  p^6 <= p).
* Orders 1..4 of phi: each is bounded by the C^4 norm, so each is
  <= C'' p^(K-3). The mixed derivative d_lambda t is O(1) (it is -W_lambda/
  W_t, bounded by M/mu), so no extra p^-3 appears; only d_r t = p^3/W_t
  is small.

## 5. What the corrected statement says about the 29/80 threshold

Any p-power plugged into the threshold of h43 must be K - 3 with K the
exponent of tau and b in C^4 (R1, R3), and not K - 12 (naive) or K - 15
(pessimistic, h43 sec 6). With K = 9 this is p^6. The constants C, C'' do
not depend on p. They depend on M, mu, d, and on gamma0 only through the
bounded first slot. For small p the condition p <= p0 of r2-g4 sec 4
(values inside the band) still applies to Q, not to psi.

## 6. What is not shown here

* R1 to R3 (the form of tau and b), the strip facts, W_t >= mu, and
  ||W||_{C^5} <= M free of p: used as read (J2).
* The four inductions are by hand (J3). Their program form is the four
  `sorry` of the `.chem.py` (`--sorries` lists them).
* Sharpness of the constants: not claimed. Necessity of W in C^4: not
  claimed (only that this proof needs no more).
* That the explicit polynomial in M is of high degree is irrelevant here:
  M is free of p. It would matter if M were allowed to grow like p^-1.

## 7. Joins no program checks, listed

1. R1 to R3 and the strip facts, from h43 and r2-g4 (J2).
2. Leibniz, composition, reciprocal and inverse recursions by induction (J3).
3. The norm convention (J1).
4. The use of the inverse function theorem for C^1 maps (plain calculus,
   not looked up in this session).

Run: `uv run chemlean three_bodies/leaves/r3-k6-herman-c4-estimates-explicit.chem.py`
checks 14 theorems, 4 resting on `sorry`.
