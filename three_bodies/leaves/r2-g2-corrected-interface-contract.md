# r2-g2. The corrected interface contract H41'

Lemma `r2-g2-corrected-interface-contract`. It serves G2-H41chart (round 2, second attack).
Checks: [r2-g2-corrected-interface-contract.chem.py](r2-g2-corrected-interface-contract.chem.py).

**Status: reduced.** This is the second attack on the lemma. The first attempt left six named
sorries. This one does the following with them:

| First-attempt sorry | Now |
|---|---|
| C0_return_time | **Proved by hand** (section 3), and sharper: \|Rem\| <= C Omega_0 (p^3 d^(-1/2) + p^4/d). |
| CL_triangular | **Proved by hand** (section 4, lemma CL_W), given two statements about the normal-form field (NF_slow, NF_freq). There is no exp(c d^(-B)). |
| y_scale_in_A2 | **Closed** (section 5.3). The y-derivatives of the lambda shift fit under p^9 with d^(-3), given NF_freq. |
| kappa_of_d | **Reduced.** The leading rate is d-free, so b_kappa = 0 (section 5.1). Left open: KAPPA_o1, the d-size of the o(1) terms. |
| NS_remainder | **No longer needed for (D).** CL_W uses real C^9 bounds only. What it was for in (C) is now REM_C8. |
| S4a | Inherited and unchanged. Only its real C^9 form is used. |

So the lemma is still not proved. The sorries left are **S4a, NF_slow, NF_freq, KAPPA_o1, REM_C8**
(section 7). Each is a statement about the normal form of note 183, or a C^8 upgrade of a C^0
bound shown here.

## Sources, and joins made by reading

* [h41-section-chart-uniform](h41-section-chart-uniform.md), sections 1, 3, 5, 6, 8. **Read in full.**
  I use from section 3, as proved there by hand: the sets H0 and H1, R >= 1/(8 p^2),
  H >= sqrt(K)/(2p), |V| <= 4 sqrt(K) p, |h'| <= 16 K nu r^2/R^3, the tide bound
  |dPsi/dY| <= 192 gamma r^2/R^4, the integral of dchi/(R H) <= 64 pi p^3/sqrt(K), |Omega| <= C_Omega p^3,
  rho |B - B0| <= C_B p^6, chi_1 <= 4 pi, and the identity dtheta/dt = H/R^2 - g.df/dt.
* [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md), sections 0 to 7. **Read.**
  I use: A' = -T x h + V x h'/K with T = -(1/lambda) dPsi/dY; 1/R = K(1 + A.N)/H^2;
  1 - e^2 = -2 B H^2/K^2; claim (iii) (the Kepler lambda-rate has C^k size p^-3 d^(-2-k)); claim (ii)
  (the tide part has d-free C^k bounds, b_k = 0). Both claims rest on its sorries CH_strip, CH_rates,
  CH_p_analytic. I did not recheck them.
* [r2-g2-graph-transform-d-dependent-constants](r2-g2-graph-transform-d-dependent-constants.md),
  sections 1, 2, 4 to 7. **Read.** Two of its readings are corrected in section 5.
* [Note 183](../notes/183-b-polar-torque.md), lines 85 to 110 and 215 to 240. **Read.** Delta = 2 pi a0 p^3,
  the secular clock tau = a0 p^3 chi, equation (5), Lambda > 0, "the slow ones, divided by p^2, tend
  to +- sqrt(Lambda) |A|". Not rederived.
* [Note 184](../notes/184-b-polar-band.md), section 3 (lines 160 to 308). **Read.** The eigenvalues
  1 +- Delta p^2 (sqrt(Lambda) e(t) + o(1)), e(t) = sqrt(1 - 2t/(rho K)), y = displacement/p^12,
  T = t/p^12, "the limiting divided rows depend smoothly on e up to e = 1", and the limit (E+1/2)/p^2 -> 0.
  Not rederived.
* [h41-graph-transform-gap](h41-graph-transform-gap.md) section 1, [h42-area-density-and-crossing](h42-area-density-and-crossing.md)
  J1 to J8, [h42-exact-reduced-return](h42-exact-reduced-return.md) joins, [h43-herman-normal-form](h43-herman-normal-form.md)
  sections 0 to 4, [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md): **read in the first
  attempt.** The table rows rest on that reading. Not reopened now, except h41-graph-transform-gap section 1.
* Note 185 and the h332 leaf: **not opened.** Nothing here rests on them.
* Gronwall, the implicit function theorem, Faa di Bruno, the mean value theorem: standard, not looked up.
  The area-law integral (the integral of ds/(1 + e cos s)^2 over a circle is 2 pi (1-e^2)^(-3/2)) is taken
  from h41 section 5, where it is used.

Joins that no program checks:

* **J1.** Every fact listed above from h41 section 3 and from the arc-field leaf, as written there.
* **J2.** The shapes of the downstream hypotheses (section 6), as their leaves state them.
* **J3.** The readings of notes 183 and 184 in section 5.
* **J4.** The hand proofs of sections 3, 4 and 5. The program checks their scalar algebra only.

A float run was not used. No number here is a float.

## 0. Notation

Fix the masses, alpha != beta. K, rho, gamma, lambda, nu are mass constants. c, C, c_k, C_k depend on the
masses (and k) only. d in (0, 1], 24 d <= rho K. s = t/d.

Two time-like coordinates:

* t_B = -rho B/p^2. The section band is d <= t_B <= 6d.
* t' = (I - 1)/p^2, the action coordinate of notes 183 and 184, with t_B = t' - e_E + O(p^2),
  e_E = (E+1/2)/p^2 (note 184 section 1). Under |E+1/2| <= d p^2 we have |e_E| <= d, so the working
  band 2d <= t' <= 5d lies in the section band
  (`the_energy_offset_moves_the_working_band_to_the_wider_band`).

A **d-power** is a factor d^(-a) with a fixed a >= 0 that does not depend on p.

## 1. The master statement H41'

Three clauses of H41 as first posed were wrong or loose. The first attempt found them. They stand:

1. **The s-form of the chart.** The inverse chart gains d per s-derivative (norm <= C). The forward chart
   costs d^(-1) once, never d^(-k) (`the_s_chart_gains_d_per_s_derivative_and_loses_d_once_forward`).
2. **Omega_0 is a function of t_B, not of t'.** h43 takes M_d at 2d and m_d at 5d. On the section band
   t_B reaches d and 6d, so M_d is too small by 2^(5/2)
   (`the_old_upper_constant_with_two_d_fails_when_t_equals_d`). Corrected:
   (3/2) K (rho/2)^(3/2) (6d)^(-5/2) <= |Omega_0'(t_B)| <= (3/2) K (rho/2)^(3/2) d^(-5/2).
3. **The remainder and the comparison constant.** Both are now settled in sections 3 and 4.

**H41'.** Fix the masses (alpha != beta). Fix d in (0, d0], 24 d <= rho K. Take p in (0, p0(d)] and
|E+1/2| <= d p^2. Let sigma be the exact reduced section on d <= t_B <= 6d.

* **(A) Chart.** The explicit chart (lambda, t_B, z) and its inverse have C^8 norm <= C, mass-only
  (h41 section 2). In s: inverse <= C, forward <= C d^(-1). The normal-form chart differs from it by a
  near-identity map with C^9 error <= C d^(-B_A) p^a (part of S4a).
* **(B) Return.** As h41 (B), shown there: first return exists, transverse, chi-time in
  [2 pi/(1 + C p^3), 2 pi/(1 - C p^3)]. Constants mass-only. The d is only in p0(d) = c min(1, d^(1/4)).
* **(C) Return time.** p^3 T = 2 pi Omega_0(t_B) + Rem, Omega_0(t_B) = K (rho/(2 t_B))^(3/2) = d^(-3/2) w(s), and

      |Rem| <= C Omega_0(t_B) (p^3 d^(-1/2) + p^4/d) <= C' d^(-3/2) (p^3 d^(-1/2) + p^4/d)     (C0)

  for 4 C_B p^4 <= d. **Proved by hand, section 3.** Since p^3 d^(-1/2) = p (p^4/d)^(1/2), this is at most
  C d^(-3/2) (p + p^4/d), the target of the first attempt. The C^8 form is REM_C8 (open).
* **(D) Map.** For each N, with n = N + 27, if S4a holds at order n and NF_slow, NF_freq hold, the exact
  return and the normal-form return differ in C^8(lambda, t, z) by at most C_N d^(-B_N) p^N, with

      B_N = b0 + b1 N,   b1 = beta1,   b0 = beta0 + 27 beta1 + 27,

  where B_n = beta0 + beta1 n is the d-slope of S4a. **Proved by hand from those inputs, section 4.**
  The first attempt's "refined" line (n = N + 3) was a sketch. It is dropped. Any p0(d) good for every N
  is at most c d^(b1), since C_N d^(-B_N) p^N = C_N d^(-b0) (p d^(-b1))^N.

## 2. Scaling facts (from the first attempt, still shown)

* **F1.** Omega_0(d s) = d^(-3/2) w(s) exactly (`omega_zero_times_d_to_the_three_halves_is_a_function_of_s_alone`).
* **F2.** In T = t/p^12, the lambda shift p^(-3) Omega_0(t) has T-derivative p^9 Omega_0'(t), at most
  p^9 (3/2) K (rho/2)^(3/2) d^(-5/2) (`the_shear_of_the_lambda_shift_in_T_is_of_order_p_nine_times_d_to_the_minus_five_halves`).
* **F3.** p <= c min(1, d^(1/4)) with c <= 1 gives p^12 <= d^3 <= d
  (`the_p_range_of_the_return_makes_the_T_scaling_free_of_d`). So each further T-derivative of a function with
  d^(-1) per t-derivative costs p^12/d <= 1.
* **F4.** A6 asks C p^4 <= kappa/2. With C = C_s ~ d^(-5/2): 9 K^2 rho^3 p^8 <= 8 kappa^2 d^5
  (`the_graph_transform_smallness_asks_for_p_to_the_eighth_below_d_to_the_fifth`).

## 3. (C0): the physical return time, proved by hand

**Claim.** On the arc of h41 (B), with 4 C_B p^4 <= d and p <= p0, the physical return time T satisfies (C0).
C depends on the masses only.

**Step 1 (the Kepler period has no H).** Let B0 be the outer binding at the start and
n0 = (-2 B0)^(3/2)/K, the Kepler mean motion. With 1 - e^2 = -2 B H^2/K^2 the Kepler period
(H^3/K^2) 2 pi (1-e^2)^(-3/2) equals 2 pi/n0 for every H. With -B0 = p^2 t_B/rho it is
2 pi p^(-3) Omega_0(t_B) exactly (`kepler_period_times_p_cubed_is_two_pi_omega_zero_exactly`).
So p^3 T - 2 pi Omega_0(t_B) = (p^3/n0)(n0 T - 2 pi) = Omega_0(t_B) (n0 T - 2 pi). It is enough to bound
|n0 T - 2 pi|. Note: the "p term from H" that the first attempt expected is not there. The Kepler period
does not see H.

**Step 2 (eccentricity on the arc).** On H1, -rho B lies in [d p^2/2, 7 d p^2] (band plus drift) and
K/(4 p^2) <= H^2 <= 8K/(7 p^2) for p small (from H = |L - s|/rho, |L| = rho sqrt(K)/p, |s| <= 2). So
1 - e^2 = -2 B H^2/K^2 lies in [d/(4 rho K), 16 d/(rho K)], and 1 - e^2 <= 2/3
(`the_eccentricity_stays_above_a_half_on_the_arc`). So e^2 >= 1/3, e >= 1/2, and
delta := 1 - e >= (1 - e^2)/2 >= d/(8 rho K).

**Step 3 (mean anomaly as a function of nu and e).** Put u(s) = 1 + e cos s and

    M(nu, e) = integral from 0 to nu of (1 - e^2)^(3/2) u(s)^(-2) ds.

By the area law, M(nu + 2 pi, e) = M(nu, e) + 2 pi. Bounds, for all real nu:

* dM/dnu = (1-e^2)^(3/2)/u^2 <= 2^(3/2) delta^(-1/2), since u >= delta and 1 - e^2 = delta (1+e) <= 2 delta
  (`mean_anomaly_slope_in_true_anomaly_is_at_most_two_to_three_halves_over_root_delta`).
* dM/de: the e-derivative of the integrand is -3 e (1-e^2)^(1/2) u^(-2) - 2 (1-e^2)^(3/2) cos(s) u^(-3).
  Over one circle the first integrates (in absolute value) to 6 pi e/(1 - e^2) by the area law. The second is
  at most 2 (1-e^2)^(3/2) delta^(-1) times the area-law integral, that is 4 pi/delta. With 1 - e^2 >= delta:
  |dM/de| <= 10 pi/delta (`eccentricity_slope_of_mean_anomaly_is_at_most_ten_pi_over_delta`).
  dM/de is 2 pi-periodic in nu (the e-derivative of 2 pi is 0), so the bound holds for every nu.

**Step 4 (the rate of M along the true motion).** Let nu = theta - phi, where phi is the angle of A in the
frame (f, g) and theta that of N. Both A and N are orthogonal to m. The same computation as h41's
dtheta/dt = H/R^2 - g.df/dt gives dphi/dt = A'.A_perp/e - g.df/dt, A_perp = m x A/e. The frame term cancels:

    dnu/dt = H/R^2 - A'.A_perp/e.

Along the true motion put mu(t) = M(nu(t), e(t)), with nu unwrapped. Then

    dmu/dt = (1-e^2)^(3/2) u^(-2) H/R^2  -  (dM/dnu) A'.A_perp/e  +  (dM/de) e'.

In the first term 1/R = K u/H^2 (exact, conic identity), so it is (1-e^2)^(3/2) K^2/H^3. With
1 - e^2 = -2 B H^2/K^2 this is (-2B)^(3/2)/K = n(B), the Kepler mean motion of the current B. So

    dmu/dt = n(B) + G,    |G| <= (2^(3/2) delta^(-1/2)/e + 10 pi/delta) |A'|.

**Step 5 (A' is small over the arc).** A' = -T x h + V x h'/K with |T| <= 192 gamma r^2/(lambda R^4).
With dt = (R^2/H) dchi, r <= 3/2, 1/R^2 <= 64 p^4 and chi_1 <= 4 pi:

    integral |T x h| dt <= (192 gamma/lambda)(9/4) * 64 p^4 * 4 pi,
    integral |V x h'|/K dt <= (4 sqrt(K) p/K) * 16 K nu (9/4) * 64 pi p^3/sqrt(K).

So the integral of |A'| dt is at most C_A p^4, C_A mass-only. Hence |Delta e| <= C_A p^4.
And |Delta phi| <= C_A p^4/e + 4 pi C_Omega p^3, the second from the frame: the integral of |g.df/dt| dt is
the integral of |Omega| dchi.

**Step 6 (count the turns).** At the return theta has gained exactly 2 pi. So nu has gained 2 pi - Delta phi,
and by periodicity

    mu(T) - mu(0) = 2 pi + [M(nu0 - Delta phi, e1) - M(nu0, e0)].

The bracket is at most 2^(3/2) delta^(-1/2) |Delta phi| + (10 pi/delta) |Delta e| by the mean value theorem on
the segment; delta >= d/(8 rho K) holds on the whole segment, since it holds at both ends and the set
is an interval in e. Integrating Step 4:

    n0 T - 2 pi = [bracket] + integral G dt - integral (n(B) - n0) dt.

The integral of |G| dt is at most (2^(5/2) delta^(-1/2) + 10 pi/delta) C_A p^4. For the last term, |B - B0| <= C_B p^6/rho and
-B0 >= d p^2/rho give |B - B0|/|B0| <= C_B p^4/d <= 1/4, and |(1+x)^(3/2) - 1| <= 2|x| for |x| <= 1/2 (one line
of calculus). So it is at most 2 (C_B p^4/d) n0 T. Collect, with delta^(-1) <= 8 rho K/d:

    |n0 T - 2 pi| <= a + b n0 T,   a = C1 (p^3 d^(-1/2) + p^4 d^(-1/2) + p^4/d),   b = 2 C_B p^4/d <= 1/2.

Then n0 T <= 2 (2 pi + a) and |n0 T - 2 pi| <= a + 2 b (2 pi + a)
(`a_relative_error_with_a_small_slope_closes`). As p <= 1, d <= 1, this is at most C (p^3 d^(-1/2) + p^4/d). With
Step 1 this is (C0). QED.

**Remarks.** (1) The p^3 d^(-1/2) comes from the frame rotation alone. It is a property of the section
theta = const, not of the orbit. (2) Under p^4 <= d, p^3 d^(-1/2) <= p
(`the_frame_term_is_below_p_when_p_to_the_fourth_is_below_d`). (3) This is C^0 only. REM_C8 (section 7)
is the C^8 version.

## 4. (D): a comparison lemma with no exponential in 1/d (CL_W)

The first attempt found the gap: h41 section 6 scales Lambda = mu lambda with mu = p^3 d^2. Then
|d_t (mu omega)| is of size d^(-1), and a Gronwall bound with M = sup |DX| gives exp(C S/d). That is not a
power of d. The fix is to weight by the size of the **derivative** of omega, not of omega, and to use the
triangular shape of the normal form.

**Setting.** Coordinates Y = (lambda, b), b = (theta, t, z), chi as time, S = 4 pi. The normal-form field is
X = (omega(b), X_b(b)), free of lambda. The exact field is X + Z. Inputs:

* **NF_freq** (sorry): |D^j omega| <= C_j p^(-3) d^(-2-j) for 1 <= j <= 9 on a neighbourhood of the arc.
  For the Kepler part (R^2/H) n(a) this is claim (iii) of the arc-field leaf (given CH there).
* **NF_slow** (sorry): |D^j X_b| <= M_j, mass-only, for 1 <= j <= 9, on the same set, for p <= c d^(b_s).
  For the averaged first-order field this is claim (ii) and section 5 of the arc-field leaf (given CH): the
  mean tide has b = 0. The higher normal-form terms are not checked.
* **S4a**: eps := ||Z||_{C^9} <= C_n d^(-(beta0 + beta1 n)) p^n.
* Both flows from the section stay on the arc set for chi in [0, 4 pi] (h41 (B) for the exact flow; the domain
  leaf r2-g2-normal-form-domain-contains-arc for the normal form). Read, not rechecked.

**The weight.** Let W = C_W p^(-3) d^(-3) with C_W >= max(1, C_j). Then W >= d^(-1) and D^j omega <= W^j for
1 <= j <= 9 (`one_scale_w_dominates_every_derivative_of_the_frequency`: Om_1 <= W, and Om_(j+1) = Om_j d^(-1) <= W^(j+1)).
Put b~ = W b. In (lambda, b~) the fields are

    X~ = (omega(b~/W), W X_b(b~/W)),     Z~ = (Z_lambda, W Z_b),   both at (lambda, b~/W).

**Lemma CL_W.** Assume the inputs and W eps <= 1. Then for k <= 8 and chi in [0, 4 pi],
(a) in (lambda, b~), every derivative of order 1 to 9 of X~ is at most L := max(1, M_9) + 1, mass-only;
(b) ||Z~||_{C^9} <= W eps;
(c) the exact and normal-form return maps, in (lambda, b~), differ in C^k by at most C_k W eps, with C_k
mass-only;
(d) in (lambda, b), they differ in C^8 by at most C W^9 eps.

*Proof of (a).* A j-th b~-derivative of omega(b~/W) is W^(-j) D^j omega <= 1. A j-th b~-derivative of
W X_b(b~/W) is W^(1-j) D^j X_b <= M_j for j >= 1. There are no lambda-derivatives. So all derivatives of orders
1 to 9 are <= max(1, M_9). The only large thing is X~ itself (size W), which is never differentiated in a
Gronwall step. (Add 1 for the perturbation in (b).)

*Proof of (b).* lambda-derivatives are unchanged. A j-th b~-derivative gains W^(-j) <= 1. The b~-row carries
the factor W (`the_rescaled_perturbation_is_w_times_eps`).

*Proof of (c).* First the flows. h41's comparison lemma (section 6 there, hand join) gives, for fields with
derivatives of orders 1 to k+1 bounded by L on the set and perturbation z_j <= 1:
|D^j(psi - phi)| <= C_j(S, L) max_i z_i. Its proof uses only the derivatives of order >= 1 of the field (as
Lipschitz constants and in Faa di Bruno), not the sup of the field. With (a) and (b), C_j(S, L) is mass-only:
its exponential is exp(L S) with S = 4 pi. So the flows differ by C W eps in C^k, and D^j of each flow is at
most C_j, mass-only.

Next the return time. Let g(chi, Y~) = theta(phi^chi(Y~)) - theta_0 - 2 pi, with theta = b~_theta/W unscaled.
d_chi g = 1 - Omega + Z_theta lies in [1/2, 3/2]. The theta-row of the field depends on lambda only through
Z_theta. So the lambda-derivatives of theta along the flow are O(eps) and the b~-derivatives are O(1/W), all
times mass-only constants. The chi-derivatives of theta(chi) are mass-only (they involve X_theta and its
derivatives, and d_lambda Z_theta times omega <= W eps <= 1). By the implicit function theorem the hitting time
tau has mass-only C^k bounds in Y~, with d_lambda tau = O(eps) and d_b~ tau = O(1/W). The same holds for the
exact field, and |tau_exact - tau_NF|_{C^k} <= C eps (the theta-rows differ by Z_theta and by the flow
difference, which in theta is (1/W) C W eps).

Last the return map Pi~(Y~) = phi~(tau(Y~), Y~). By Faa di Bruno its derivatives are sums of products of
d_chi^i D^m phi~ and derivatives of tau. Each d_chi brings one factor X~ (size <= W) and otherwise
derivatives of X~ (mass-only). It always comes with a derivative of tau: a b~-derivative of tau (O(1/W)) or a
lambda-derivative (O(eps), and W eps <= 1). So every product is mass-only, and the difference of the two
return maps is a sum of terms each holding one difference factor: C W eps from the flows or from
X~ (tau_ex - tau_NF) <= W C eps. QED for (c).

*Proof of (d).* The map back is (lambda, b~) -> (lambda, b~/W). For the return map Pi = R^(-1) Pi~ R with
R = diag(1, W): a k-th derivative of Pi is R^(-1) D^k Pi~ [R ., ..., R .], at most W^k |D^k Pi~| for W >= 1.
For k <= 8 and C^0: at most W^8 C W eps = C W^9 eps. QED.

**Bookkeeping.** W^9 eps = C p^(-27) d^(-27) C_n d^(-(beta0 + beta1 n)) p^n. With n = N + 27 this is
C_N d^(-(b0 + b1 N)) p^N, b1 = beta1, b0 = beta0 + 27 beta1 + 27
(`the_comparison_bookkeeping_gives_slope_beta1_and_offset_plus_27`). The condition W eps <= 1 is weaker than
the conclusion being small. This is (D) of H41'. The count n = N + 27 agrees with h41's; the d-power is
27 instead of h41's 18 + (the Gronwall loss), because the weight uses D omega ~ d^(-3), not omega ~ d^(-2).
**The Gronwall factor is now exp(4 pi L), mass-only.**

**What this does not show.** NF_slow and NF_freq for the full normal form. CL_W needs them only for
j <= 9. They are statements on one field, not on flows.

## 5. kappa, the matrix P, and the y-scaling of A2 (readings of notes 183, 184)

### 5.1 kappa_of_d: the leading rate is d-free

Note 184 section 3: the slow eigenvalues of the normal map at z_* are 1 +- Delta p^2 (sqrt(Lambda) e(t) + o(1)),
with Delta = 2 pi a0 p^3 (note 183, line 98). So the slow contraction per return is
kappa(t) p^5 with kappa(t) = 2 pi a0 sqrt(Lambda) e(t) (1 + o(1)), and e(t) = sqrt(1 - 2t/(rho K)) is the
**outer eccentricity**, close to 1 on the band. On t <= 7d with 24 d <= rho K, e(t)^2 >= 5/12
(`the_band_keeps_the_outer_eccentricity_above_a_fixed_number`). So

    kappa >= kappa_0 := 2 pi a0 sqrt(Lambda) sqrt(5/12) / 2,   once the o(1) is at most 1/2.

**b_kappa = 0.** The fast pair (1 +- Delta (sqrt 6 + o(1))) has rate p^3, larger. So kappa p^5 is the binding rate.

**Correction to r2-g2-graph-transform-d-dependent-constants, section 5.** That leaf reads "the slow rate at the
chart is Delta p^2 e(t), and e(t) >= d on the band", and so allows a3 = 1 or an extra threshold
p <= c d^(1/3). By note 184, e(t) is the outer eccentricity, which is >= 0.64 on the band, not >= d. So
a3 = 0 with no extra threshold, given KAPPA_o1. (The quantity of size d is 1 - e, not e.)

What is left is **KAPPA_o1** (sorry): the o(1) in the slow eigenvalue, and in the eigenbasis, is at most
C d^(-B_o) p^(a_o) in C^6(t) on the band, with a_o > 0. Then kappa >= kappa_0 for p <= c d^(B_o/a_o).

### 5.2 The matrix P: c0 = 0 at leading order

Note 184: "the limiting divided rows near (1) depend smoothly on e up to e = 1 and the two gaps stay positive".
So the limiting eigenbasis P is a smooth function of e on [0.64, 1], with |P|, |P^-1| <= C. And
e'(t) = -1/(rho K e(t)) is bounded, with all t-derivatives of e mass-only on the band. So d_t^j P <= C_j, with no
d. **This corrects JD4** of the graph-transform leaf (which assumed d^(-c0-j)). Corrections to P are part of
KAPPA_o1. Then the distance exponent there becomes b' = a3 + b5 + c0 + 5 with a3 = c0 = 0, and the "+5" is not
needed either: the t-derivatives of P cost nothing, so b' = b5 at leading order.

### 5.3 y_scale_in_A2: closed

In (lambda, T, y) with y = (z - z_*)/p^12 in the eigenbasis, the lambda-component of F is
lambda + omega(t, z_*(t) + p^12 P y) (plus the exact error). A derivative of order j in (T, y) of omega is
p^(12 j) times a j-th derivative in (t, z), contracted with P (bounded, 5.2). By NF_freq and the form of omega as
the arc integral of the lambda-rate (CL_W gives mass-only flow derivatives in b), this is at most
p^(12 j) C_j p^(-3) d^(-2-j). For j = 1 it is C p^9 d^(-3). Each further order multiplies the bound by
p^12/d <= 1 by F3 (`each_further_scaled_derivative_of_the_lambda_shift_is_smaller`). So **A2 holds with
constant C d^(-3)**, in all of (T, y), from NF_freq alone. The question of R2 ("z-derivatives O(p^4)") is
not needed. If p^3 omega = Omega_0(t_B) + Rem in C^1 with small Rem (REM_C8), the constant improves to the
shear constant C d^(-5/2) of F2. So b2 is in [5/2, 3].

## 6. The table: each downstream hypothesis in the corrected form

Legend: "mass" = mass-only. "d^-a" = C d^(-a). Unknowns: beta0, beta1 (S4a), B_o, a_o (KAPPA_o1), B_r.

### h41-graph-transform-gap (A1 to A6, and J4)

| Hyp | Corrected form | Basis |
|---|---|---|
| A1 whole cylinder | Finite shift, sup <= p^(-3) C d^(-3/2). Cutoff t~ = d chi(t/d) has d^(1-k) per derivative. Only finiteness is used. | F1 |
| A2 F - id, orders 1 to 6, <= C p^9 | **C d^(-3)** in all of (T, y); C d^(-5/2) given REM_C8 in C^1. | 5.3, F2 |
| A3 D(T) entries <= 1 - kappa p^5 | **kappa >= kappa_0, mass-only** (b_kappa = 0), given KAPPA_o1 | 5.1 |
| A3 derivatives of D <= C p^12 | **mass** at leading order: D depends on t through e(t), and d_T = p^12 d_t | 5.2 |
| A4 r in C^7 <= C p^12 | C d^(-B_r), B_r open (secular nonlinearity, in z_* and P only through e: leading part mass-only) | 5.2, read |
| A5 r(x,0) in C^6 <= C p^N | **C_N d^(-B_N)**, B_N = b0 + b1 N | (D) |
| A6 p <= p0 | p^4 <= c kappa_0 d^(b2), b2 in [5/2, 3]: **p <= c d^(5/8) to c d^(3/4)**. Plus the KAPPA_o1 threshold and A5's M5. | F4, 5.1 |
| J4 change of basis P | **Uniform in d** at leading order, in t and in T (5.2). | 5.2 |

Output of the graph transform: ||h||_{C^5} <= (4C/kappa_0) d^(-B_N) p^(N-5), and in original coordinates
C d^(-B_N) p^(N-65) at leading order of P.

### h42-area-density-and-crossing (J1 to J8)

| Hyp | Corrected form | Basis |
|---|---|---|
| J1 Darboux split, omega_w <= p^(-c) | p^(-c) d^(-c'), c' fixed. Area form 2 pi p^2 dt^dlambda = 2 pi p^2 d ds^dlambda. | read |
| J2 R, d_lambda R <= K p^n | K_n d^(-B_n) | S4a |
| J3 exactness on loops | no constant; needs h42-exact J6, J7 | (B) |
| J4 section a graph over (l, I) | p^(-c) d^(-c'); the constraint list is short by two (as that leaf says) | read |
| J5 d_lambda h <= K p^J; d_t h <= p^(-c) | K_J d^(-B_J); d_t h: p^(-c) d^(-1) | (D), F3 |
| J6 sign of dr/dt; phi <= 1/4 | Sign: needs \|Rem'\| <= m_d/4. C^0 part of Rem now shown (C0); its t-derivative is REM_C8. phi: C_N d^(-B_N-5) p^(N-3) <= 1/4 | (C0), REM_C8 |
| J7 powers independent of order | **Split.** Coordinate costs fixed. Remainders d^(-B_n) grow with n; allowed, regime p < d^(b1). | (D) |
| J8 Herman's theorem as stated | d-free; only the smallness of phi involves d | read |

### h42-exact-reduced-return (J2, J5, J6, J7)

| Hyp | Corrected form | Basis |
|---|---|---|
| J2 averaging map symplectic, equivariant | no constant; domain must cover t in a d/2 margin | read |
| J5 return time smooth, transverse | transverse: mass (dtheta/dchi >= 1/2). p^3 T = 2 pi Omega_0(t_B) + Rem with (C0). | (B), (C0) |
| J6 slice defined, \|c\| < 1/2 | supplied by (B), mass-only | (B) |
| J7 arc in the domain of Psi | drift of -rho B <= C_B p^6 <= d p^2/2: domain must reach t_B >= d/2 (d-scaled width) | (B) |

### h43 (R1 to R3, N1 to N4, A, E, T, S)

| Hyp | Corrected form | Basis |
|---|---|---|
| R1 return = model + O(p^N) in C^8 | C_N d^(-B_N) p^N, B_N = b0 + b1 N | (D) |
| R2 p^3 omega_m -> Omega_0 in C^8 | C^0 of the time: (C0). C^8: REM_C8. The z-derivative question is not needed for A2 (5.3). | (C0) |
| R3 graph h - z_* in C^5 <= C p^J | C_J d^(-B_J'), B_J' = B_N at leading order of P | (D), 5.2 |
| N1 phi in C^4 -> 0 | <= C_N d^(-B_N-5) p^(N-3); small for p < c d^(b1 + ...) | (D) |
| N2 window delta = 8 p^3/m_d | m_d taken at 6d (section 1); delta ~ p^3 d^(5/2) <= d/2 | section 1 |
| N3, N4, A, E, T, S | d-free, as the first attempt found | read |

## 7. What closes G2, and what does not

G2 closes when these hold. Each is smaller than the first attempt's list.

1. **S4a** (inherited): ||Z||_{C^9} <= C_n d^(-(beta0 + beta1 n)) p^n on the arc, real C^9 only, with a near-identity
   chart change. The complex extension of the first attempt (NS_remainder) is no longer needed for (D).
2. **NF_slow**: the lambda-free slow part X_b of the normal-form field has mass-only C^9 bounds on the arc, for
   p <= c d^(b_s). Leading term shown in the arc-field leaf (given its CH).
3. **NF_freq**: |D^j omega| <= C_j p^(-3) d^(-2-j), j <= 9. Leading term (Kepler rate) shown there (given its CH).
4. **KAPPA_o1**: the o(1) terms of the slow eigen-data of note 184 are at most C d^(-B_o) p^(a_o) in C^6.
5. **REM_C8**: |p^3 T - 2 pi Omega_0(t_B)|_{C^8(t)} <= C d^(-B_R) p^(a_R), a_R > 0. The C^0 part is (C0).
   A route: S4a, CL_W and the normal-form return time, whose lambda-rate omega has an explicit leading term.

Dropped from the first attempt's list: C0_return_time (proved, section 3), CL_triangular (proved as CL_W from
2 and 3), y_scale_in_A2 (closed from 3), kappa_of_d (now 4, with b_kappa = 0), NS_remainder (not needed for (D)).

## 8. p0 ledger entries this lemma forces

* P1. 4 C_B p^4 <= d ((B) and (C0); a factor 2 stricter than h41's 2 C_B p^4 <= d).
* P2. p^4 <= c kappa_0 d^(b2), b2 in [5/2, 3] (A6 / M2 of the graph transform, with a3 = 0).
* P3. W eps <= 1 in CL_W: C_n d^(-(beta0 + beta1 n) - 3) p^(n-3) <= 1. Implied by P4.
* P4. For each N, p <= c_N d^(b1 + b0/N) ((D) small).
* P5. p <= c d^(b_s) (NF_slow) and p <= c d^(B_o/a_o) (KAPPA_o1).

The binding line as d -> 0 is P2 or P4, by the size of beta1. This lemma cannot say which.

## 9. Answer

* H41 as first posed: ill-posed in three clauses. H41' (section 1) is the corrected statement.
* **New, shown by hand:** (C0), the C^0 return-time bound, with no p term from H (section 3); CL_W, the comparison
  lemma with a mass-only Gronwall factor, which gives (D) with b1 = beta1, b0 = beta0 + 27 beta1 + 27
  (section 4); A2's y-derivatives (5.3); b_kappa = 0 at leading order (5.1).
* **Corrections to a sibling leaf** (graph-transform-d-dependent-constants): e(t) is the outer eccentricity,
  >= 0.64, not >= d; so a3 = 0 and c0 = 0 at leading order.
* **Not proved.** Five named sorries: S4a, NF_slow, NF_freq, KAPPA_o1, REM_C8.

Run `uv run chemlean three_bodies/leaves/r2-g2-corrected-interface-contract.chem.py`. It prints
"not finished (22 theorems; resting 1 on sorry, 21 on assumptions)". `--sorries` lists the five.
