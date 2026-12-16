# Strict mechanical micro-obligation registry

Frozen coordinator manifest: **439 unique obligations**. Every row has a latest independent
`strict_closed=true` verdict and passed fresh coordinator totum and `--sorries` checks.
Ruff and format also passed. The manifest contains **192 H** and **247 non-H** obligations.
The earlier candidates `g0477` and `g0953` are excluded because their latest independent reviews
are non-strict. No consumer or parent is promoted by this list; dropped source, rule, and model
residuals remain.

| ID | Branch | Exact conclusion | Exact hypotheses |
|---|---|---|---|
| [g0001](m2-g0001.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | `abs(a) >= abs(y) - abs(y - a)` | `none (y, a arbitrary reals)` |
| [g0002](m2-g0002.md) | non-H: what_is_left_is_open (under parent D; three_bodies/general_theorem.totum.py:322-332, sorry at line 328) | `U > 0` | `G > 0; m1, m2, m3 > 0; r12, r13, r23 > 0; U = G*(m1*m2/r12 + m1*m3/r13 + m2*m3/r23)` |
| [g0005](m2-g0005.md) | non-H: T, T2 | `Exactly one of B, P, O holds for each of the ten feasible pairs; the three kinds partition.` | `(l,L) ∈ {0,1,2,∞}² with l ≤ L; B: L < ∞; P: l = ∞; O: L = ∞ and l < ∞.` |
| [g0015](m2-g0015.md) | non-H: O1 | `x*vy - y*vx = (p1*r2 - p2*r1)/(q*s)` | `q > 0, s > 0, x = p1/q, y = p2/q, vx = r1/s, vy = r2/s` |
| [g0026](m2-g0026.md) | non-H: M, m2-frozen-reduces-to-M1 | `d*W > A` | `A > 0; W > 0; 0 < c < 1; d > 0; d*W*(1-c) > A` |
| [g0030](m2-g0030.md) | non-H: s2-switch-certificate-carry (under parent S2) | `e - S > 0` | `S <= e - einf, einf > 0` |
| [g0040](m2-g0040.md) | non-H: r3-grid-approximation (child under parent R, LEAF_B.md) | `height(p/Q) <= R^H` | `note-123 height(p/Q) <= max(\|p\|,Q); \|p\| <= R^H; Q <= R^H` |
| [g0051](m2-g0051.md) | non-H: m0-confinement-bound (under parent M0) | `a e > P` | `a > P/e; e > 0` |
| [g0056](m2-g0056.md) | non-H: m1o-no-summable-shortcut | `for every n >= 0, u_n = u_0 - C * sum_{k=0}^{n-1} 1/(k+n0)` | `d_n = -C/(n+n0); u_{n+1} = u_n + d_n for all n >= 0; u_0 real` |
| [g0057](m2-g0057.md) | non-H: m1o-no-summable-shortcut | `u <= 0` | `u = u_0 - C s; C > 0; s >= u_0/C` |
| [g0099](m2-g0099.md) | H: h23-outer-eccentricity-drift | `\|S~0 M0 - M0\| <= A B p^2` | `\|S~0 - 1\| <= A p^2; \|M0\| <= B` |
| [g0105](m2-g0105.md) | H: h42-exact-reduced-return | `u1(-q2)+u2 q1+rho(V1(-Y2)+V2 Y1) = (q1u2-q2u1)+rho(Y1V2-Y2V1)` | `reals q1,q2,u1,u2,Y1,Y2,V1,V2,rho; rotation about z sends q to (-q2,q1) and each vector to z cross itself` |
| [g0110](m2-g0110.md) | H: H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6 (note 185 section 1) | `p^10 <= p^7, p^9 <= p^6, xi^5 <= xi^4` | `0 < p <= 1, 0 < xi <= 1` |
| [g0156](m2-g0156.md) | non-H: s2-switch-certificate-carry (under parent S2) | `a < c` | `a < b, b < c` |
| [g0182](m2-g0182.md) | non-H: m0-confinement-bound (under parent M0) | `S1 + g < S1 + a` | `g < a; S1 > 0` |
| [g0192](m2-g0192.md) | non-H: m2-frozen-reduces-to-M1 | `R - b > b` | `b > 0, R > 2 b` |
| [g0219](m2-g0219.md) | H: h16-action-coordinate-identity | `dB/p^2 <= Lip*p^7 and Lip*p^7 <= Lip*p^2` | `Lip > 0, 0 < p <= 1, 0 <= dB, dB <= p^2*(Lip*p^7)` |
| [g0235](m2-g0235.md) | H: H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6 (note 185 section 1) | `1/2 + N*(1/(2*N)) = 1` | `N > 0` |
| [g0243](m2-g0243.md) | H: h77-degenerate-apsidal-cases | `max(\|x+y\|, \|x-y\|) = \|x\| + \|y\|` | `x, y real` |
| [g0258](m2-g0258.md) | non-H: T2 | `c = min(max(1,1,4), max(2,0,3)) = min(4,3) = 3; D returns (3,2,"").` | `V_1 accepts "1" at t=4; V_2 accepts "" at t=3; table {(1,"1"): 4, (2,""): 3}.` |
| [g0271](m2-g0271.md) | non-H: s1-escape-and-return-endpoint-hypotheses (parent S1, LEAF_B row S1) | `a*(1-e) - d >= J/(2*kappa)` | `kappa>0, a>0, e>=0, e<1, d>0, d<=a; J = kappa*a*(1-e^2) - kappa*d*(2 - d/a); J>=0` |
| [g0284](m2-g0284.md) | non-H: m0-confinement-bound (under parent M0) | `m_a m_b / r_ab <= m_a m_b / g` | `m_a,m_b > 0; r_ab >= g > 0` |
| [g0285](m2-g0285.md) | non-H: m0-confinement-bound (under parent M0) | `D < S1 + a` | `D = max(d_ij,d_ik,d_jk); d_ij < S1 + a; d_ik < S1 + a; d_jk < S1 + a` |
| [g0288](m2-g0288.md) | non-H: m1o-no-summable-shortcut | `for every j >= 1, abs(S_j) >= j C` | `S_0 = 0; S_j = S_(j-1) + eps_j b_j; eps_j in {-1,+1}; b_j >= 2 abs(S_(j-1)) + C; C > 0` |
| [g0331](m2-g0331.md) | H: h43-herman-hypotheses-and-separation | `s > 14` | `s>0; s^2 >= 210` |
| [g0333](m2-g0333.md) | H: h5-hyperbolic-max-step | `contradiction: x >= c*c*x and c*c*x > x cannot both hold` | `c>1; x>0; y>0; x>=c*y; y>=c*x` |
| [g0343](m2-g0343.md) | H: h77-degenerate-apsidal-cases | `(n^2-l^2)^2 + (2nl)^2 = (n^2+l^2)^2` | `n, l real` |
| [g0345](m2-g0345.md) | H: H72 | `x^(2n) = x^16 <= x^(l-2) = x^5 = x^k` | `0 < x <= 1, l = 7, k = 5, n = 8` |
| [g0353](m2-g0353.md) | H: h773-fifth-pole-determinant-independence | `a2 + c2 = 0` | `x^2 > 0; x*a2 + y*a1 + x*c2 - y*c1 = 0; x*a2 - y*a1 + x*c2 + y*c1 = 0` |
| [g0354](m2-g0354.md) | H: h773-fifth-pole-determinant-independence | `a2 - c2 = 0` | `y^2 > 0; x*a1 - y*a2 + x*c1 + y*c2 = 0; x*a1 + y*a2 + x*c1 - y*c2 = 0` |
| [g0361](m2-g0361.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | `abs(vs - p) <= e and abs(vs - (p+q)/2) <= e and q - p > 0` | `p < vs, vs < q, q - p <= e` |
| [g0366](m2-g0366.md) | non-H: T, T3 | `Exactly one of Dense, H0 holds; {Dense, H0} is a dichotomy.` | `Dense any predicate on rational starts; H0 := ¬Dense.` |
| [g0384](m2-g0384.md) | non-H: s1-escape-and-return-endpoint-hypotheses (parent S1, LEAF_B row S1) | `2*kappa*A - J = kappa*A*(A+2*d)/a >= 0, hence A >= J/(2*kappa)` | `kappa>0, a>0, e>=0, e<1, d>0; A = a*(1-e)-d; A>=0; J = kappa*a*(1-e^2) - kappa*d*(2 - d/a)` |
| [g0385](m2-g0385.md) | non-H: s1-escape-and-return-endpoint-hypotheses (parent S1, LEAF_B row S1) | `s^2 >= kappa*d + j` | `kappa>0, d>0, a>=d; J = s^2 - 2*kappa*d + kappa*d^2/a; J>=j` |
| [g0397](m2-g0397.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `a^2/(3*k) = b*M^2/(2*L2)` | `L2 > 0; k = 3*L2/8; k > 0; a^2 = (9/16)*b*M^2` |
| [g0399](m2-g0399.md) | non-H: r3-grid-approximation (child under parent R, LEAF_B.md) | `\|p\| <= R^H` | `\|p\| <= Q(B+1/2); Q <= 2 R^C; B >= 0; R^H >= 2(B+1) R^C` |
| [g0410](m2-g0410.md) | non-H: m1o-outside-band-lyapunov | `B^p >= 1` | `C > 0, B >= 1, p >= 1 integer` |
| [g0411](m2-g0411.md) | non-H: m1o-outside-band-lyapunov | `C/R^p >= C/B^p` | `0 < R^p <= B^p, C > 0` |
| [g0444](m2-g0444.md) | H: h42-exact-reduced-return | `J = l and J >= 0` | `L in R^3, l=abs(L)>0, n=L/l, J=n.L` |
| [g0449](m2-g0449.md) | H: H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6 (note 185 section 1) | `K*M*(c*p^3 + (2+3*M)*c*p^6) <= K*M*c*(3+3*M)*p^3` | `K > 0, M > 0, c > 0, 0 < p <= 1` |
| [g0456](m2-g0456.md) | H: H72 | `x > 0 and S = x^(-2) and 1/S = x^2` | `S > 0, x = S^(-1/2)` |
| [g0457](m2-g0457.md) | H: H72 | `R^(-(l+1)/2) = R^(-3) = R^(-2) * R^(-1)` | `R > 0, l = 5` |
| [g0471](m2-g0471.md) | H: h773-fifth-pole-determinant-independence | `C^2*(1-s)^2 - 4*D^2*s > 0` | `s = -1; C^2 + D^2 > 0` |
| [g0473](m2-g0473.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | `abs(vs - (p+q)/2) <= e` | `p < vs, vs < q, q - p <= e/2, e > 0` |
| [g0474](m2-g0474.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | `phi = A - e satisfies phi > 0 and Delta >= phi` | `e >= 0, abs(Delta - A) <= e, A > e` |
| [g0475](m2-g0475.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | `phi = -A - e satisfies phi > 0 and -Delta >= phi` | `e >= 0, abs(Delta - A) <= e, A < -e` |
| [g0476](m2-g0476.md) | non-H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | `m_i\|u_i\|^2 + m_j\|u_j\|^2 + m_k\|u_k\|^2 = n\|q'\|^2 + f\|Y'\|^2.` | `m_i,m_j,m_k>0; M_p=m_i+m_j; M=M_p+m_k; n=m_i m_j/M_p; f=m_k M_p/M; q=x_j-x_i; Y=x_k-(m_i x_i+m_j x_j)/M_p; velocities u_a=x_a'; centre-of-mass condition m_i u_i+m_j u_j+m_k u_k=0.` |
| [g0478](m2-g0478.md) | non-H: T1 | `not (A_support subset Q_support) and cap_i A_i = {B0} subset GOOD[B].` | `GOOD[B]={B0}; A_conf=Q_conf={B0,H1}; A_floor=Q_floor={B0,P0,O0}; A_support=U, Q_support={B0}.` |
| [g0490](m2-g0490.md) | non-H: a7-section-propagation | `E < 0 if and only if k^2*(x^2 + y^2) < 1` | `Rational x, y, u, w with x^2 + y^2 > 0; r = sqrt(x^2 + y^2); k = (u^2 + w^2)/2; E = k - 1/r` |
| [g0491](m2-g0491.md) | non-H: a7-section-propagation | `E = 0 if and only if k^2*(x^2 + y^2) = 1` | `Rational x, y, u, w with x^2 + y^2 > 0; r = sqrt(x^2 + y^2); k = (u^2 + w^2)/2; E = k - 1/r` |
| [g0506](m2-g0506.md) | non-H: s1-escape-and-return-endpoint-hypotheses (parent S1, LEAF_B row S1) | `R - c*r >= d` | `r>=0, r<=2*ahi, c>=0, c<=1, R>=2*ahi + d` |
| [g0521](m2-g0521.md) | non-H: M1, b4-m1-margin-a2-margin-iff-bounded-diameter | `R + r <= 2P/e + B_max/u_*` | `R <= P/e + B_max/u_*, r <= P/e` |
| [g0545](m2-g0545.md) | non-H: m2-frozen-reduces-to-M1 | `d W (1-c) > A` | `W > 0, A > 0, c < 1, G0 = A/(W(1-c)), d > G0` |
| [g0555](m2-g0555.md) | H: H4, h43-herman-hypotheses-and-separation | `14(1/4)^2 = 7/8` | `none (exact rationals)` |
| [g0583](m2-g0583.md) | H: H74 | `(t < -h_* or t > 5 h_*) iff not(-h_* <= t <= 5 h_*)` | `t real; h_* > 0` |
| [g0589](m2-g0589.md) | H: h773-fifth-pole-determinant-independence | `A^2*(1-s)^2 - 4*J^2*s > 0` | `s = -1; A^2 + J^2 > 0` |
| [g0592](m2-g0592.md) | non-H: Q (child of parent D): for E<0, NOHIT(d), no positive-speed escape, exactly one of B=[limsup S<inf], O=[limsup S=inf and liminf S<inf], P=[liminf S=inf] holds; the partition is proved, the decision is open. | `E - delta <= E_pair <= E + delta.` | `E_pair = E - h + c; h >= 0; c >= 0; h <= delta; c <= delta; delta >= 0.` |
| [g0593](m2-g0593.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | `abs(a) <= e` | `e >= 0, abs(y - a) <= e, y = 0` |
| [g0597](m2-g0597.md) | non-H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | `(R's claim and not GB) implies RET; proving RET under not GB covers both disjuncts.` | `GB is the proposition 'a global radius bound holds'; RET is 'the launch returns at a finite time'; R's claim is GB or RET.` |
| [g0601](m2-g0601.md) | non-H: T | `Equal input size does not determine the first step: C(2) = 1, C(3) = 10, and both inputs have bit length 2.` | `Fixed rule C(n) = n/2 if n is even, else 3n+1; inputs 2 and 3.` |
| [g0603](m2-g0603.md) | non-H: B (Safe and bounded), child of Q, b4-m1-margin-a2-margin-iff-bounded-diameter | `q0 >= d + delta/2` | `min r >= d + delta, min r <= q0 + eps0, eps0 <= delta/2 and delta > 0` |
| [g0618](m2-g0618.md) | non-H: s1-escape-and-return-endpoint-hypotheses (parent S1, LEAF_B row S1) | `a*(1-e) >= d` | `kappa>0, a>0, e>=0, d>0, d<=a; J = kappa*a*(1-e^2) - kappa*d*(2 - d/a); J>=0` |
| [g0622](m2-g0622.md) | non-H: s2-switch-certificate-carry (under parent S2) | `l < p` | `l == y*p, y < t, t < 1, p > 0` |
| [g0623](m2-g0623.md) | non-H: s2-switch-certificate-carry (under parent S2) | `y >= 1` | `p > 0, l == y*p, l >= p` |
| [g0624](m2-g0624.md) | non-H: s2-switch-certificate-carry (under parent S2) | `y < 1` | `y < t, t < 1` |
| [g0631](m2-g0631.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `g >= d and g < d1` | `d < d1; d > 0; g = d` |
| [g0634](m2-g0634.md) | non-H: r3-grid-approximation (child under parent R, LEAF_B.md) | `-1 <= 2 Q e <= 1; hence \|e\| <= 1/(2Q)` | `Q > 0; e = x - p/Q; -1/2 <= Q e <= 1/2` |
| [g0645](m2-g0645.md) | non-H: b4-m1-margin-a2-margin-iff-bounded-diameter (parent M1), row B4A2-05 | `u >= c B_min/D` | `u >= c B_k/R; B_k >= B_min; R <= D; R > 0; c > 0; D > 0; B_min > 0 by the positive-mass definition` |
| [g0646](m2-g0646.md) | non-H: b4-m1-margin-a2-margin-iff-bounded-diameter | `c B_min/u_* = D` | `u_* = c B_min/D; c > 0; B_min > 0; D > 0; u_* > 0` |
| [g0647](m2-g0647.md) | non-H: m1o-no-summable-shortcut | `c R^(-p) <= c R^(-3)` | `R >= 1; R > 0; integer p >= 3; c > 0` |
| [g0673](m2-g0673.md) | H: H4, h42-exact-reduced-return | `abs(s x L)^2 = rho^2(abs(s)^2 abs(h)^2 - (s.h)^2)` | `s, h in R^3, L = s + rho h` |
| [g0674](m2-g0674.md) | H: h16-action-coordinate-identity | `d + off < 2d` | `d > 0, -d/2 <= off <= d/2` |
| [g0679](m2-g0679.md) | H: h23-outer-eccentricity-drift | `\|Omega^2\| <= C^2 p^8 and p^8 <= p^5` | `0 < p <= 1; \|Omega\| <= C p^4` |
| [g0688](m2-g0688.md) | H: H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6 (note 185 section 1) | `(-1/(2*I^2) - E)/p^2 = t*(I+Iinf)/(2*I^2*Iinf^2)` | `p > 0, Iinf > 0, I = Iinf + p^2*t, I > 0, E = -1/(2*Iinf^2)` |
| [g0696](m2-g0696.md) | H: h77-degenerate-apsidal-cases | `A F - C G = 0` | `A, C, J, D, u real; s = 1-u^2; G = A s + 2J u; F = C s - 2D u; A D + J C = 0` |
| [g0705](m2-g0705.md) | non-H: what_is_left_is_open (under parent D; three_bodies/general_theorem.totum.py:322-332, sorry at line 328) | `E < 0` | `E <= 0 and E != 0` |
| [g0714](m2-g0714.md) | non-H: B (Safe and bounded), child of Q, m0-confinement-bound (under parent M0), M0 | `e > 0` | `E < 0 and e = -E` |
| [g0729](m2-g0729.md) | non-H: s2-transversal-exit-section (parent S2) | `Rb <= S and S <= Ra` | `reals S1 > 0, Rb, Ra, S with Rb <= S1, S1 <= S, S <= 2 S1, Ra >= 2 S1` |
| [g0741](m2-g0741.md) | non-H: m0-confinement-bound (under parent M0), M0 | `U <= P/g` | `for each pair ab: p_ab/r_ab <= p_ab/g (CB-04 with p_ab = m_a m_b); U = p_12/r_12 + p_13/r_13 + p_23/r_23; P = p_12 + p_13 + p_23` |
| [g0742](m2-g0742.md) | non-H: m0-confinement-bound (under parent M0) | `T <= P/d` | `U <= P/d (potential bound at the floor d, i.e. CB-04/CB-05 with g := d); U = T + e; e > 0` |
| [g0743](m2-g0743.md) | non-H: M2, m2-frozen-reduces-to-M1 | `m_i > 2 m_k` | `dW > A; A = m_j m_k; 2Wd <= m_i m_j; m_j > 0` |
| [g0746](m2-g0746.md) | non-H: m1o-no-summable-shortcut | `for every n >= 0, abs(u_n - u_0) <= C s_n` | `R_k > 0; abs(d_k) <= C R_k^(-3) for all k >= 0; s_n = sum_{k=0}^{n-1} R_k^(-3); u_n = u_0 + sum_{k=0}^{n-1} d_k; C > 0` |
| [g0778](m2-g0778.md) | H: h23-outer-eccentricity-drift | `\|L delta\| <= A B p^6 and p^6 <= p^5, so \|L delta\| <= A B p^5` | `0 < p <= 1; \|delta\| <= A p^2 (tilt c = O(p)); \|L\| <= B p^4` |
| [g0792](m2-g0792.md) | H: h43-herman-normal-form | `r2 - r1 = p^-3 (W2 - W1)` | `p > 0, W1 = p^3 omega1, W2 = p^3 omega2, r1 = omega1 - n - g, r2 = omega2 - n - g` |
| [g0798](m2-g0798.md) | H: H72 | `T' >= mu/2` | `mu > 0, T >= mu, 1/2 <= c <= 2, T' = c*T` |
| [g0799](m2-g0799.md) | H: H74 | `R < C_1/(2 p^2 h_*)` | `t > 2 h_*; t <= C_1 xi; xi = 1/(p^2 R); p > 0; R > 0; C_1 > 0; h_* > 0` |
| [g0808](m2-g0808.md) | H: h773-fifth-pole-determinant-independence | `(x*a1 - y*a2 + x*c1 + y*c2) + (x*a1 + y*a2 + x*c1 - y*c2) = 2*x*(a1 + c1)` | `none` |
| [g0812](m2-g0812.md) | non-H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | `R-r <= B_k/u.` | `u>0; u<=B_k/(R-r); R>r; B_k>0.` |
| [g0815](m2-g0815.md) | non-H: O2 (under parent O): the returns of O1 — for every bound, some return peak exceeds it. Status reduced, strict_closed=false. Ledger mirror of /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-o2.md (172 lines). Eligible rows cover r16, r17, r18-arithmetic, the tidal-work algebra and the r22 skeleton; the assembly O2-M23 is conditional on the two named open premises. No proof program written; no existing file edited; no node closed., O, O1 | `lam > 1.` | `lam = 3*mu/4, mu > 4/3.` |
| [g0820](m2-g0820.md) | non-H: A (child of parent B in LEAF_B.md: exact rational input and a specified admission family -- decide membership with the family's actual hypotheses; assembly over the seven family tests), a7-section-propagation | `p(x) in Q and its sign is decided by exact rational arithmetic` | `p in Q[x_1,...,x_n]; exact rational x in Q^n` |
| [g0821](m2-g0821.md) | non-H: O, O1 | `M >= 3/(4*beta)` | `beta > 0; beta*M >= 3/4` |
| [g0845](m2-g0845.md) | non-H: s2-switch-certificate-carry (under parent S2) | `Ep - E == U - T` | `E == Ep + T - U` |
| [g0852](m2-g0852.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `m <= n + a^2/(3*k)` | `k > 0; (3*k/2)*m <= a^2/2 + (3*k/2)*n` |
| [g0853](m2-g0853.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `Imin >= I0/c^2` | `m > 0, b > 0, c > 0, Imin > 0, I0 > 0; m^2*Imin = 1; b^2*I0 = 1; m <= b*c` |
| [g0855](m2-g0855.md) | non-H: r3-grid-approximation (child under parent R, LEAF_B.md) | `\|q'\| >= q0/2` | `\|q'\| >= \|q\| - sqrt(2) delta; \|q\| >= q0 > 0; sqrt(2) delta <= q0/2` |
| [g0888](m2-g0888.md) | H: h21-return-map-differentiated | `p^12/p^3 = p^9, p p^12/p^3 = p^10, p^9/p^2 = p^7` | `p > 0` |
| [g0891](m2-g0891.md) | H: h23-outer-eccentricity-drift | `-d/dq Phi on the circle = x(15 x^2 - 9)` | `On the circle: q = x, r = y, rho = 1, y^2 = 1 - x^2; Phi = (2 q^2 - r^2) rho^-5` |
| [g0904](m2-g0904.md) | H: h43-herman-hypotheses-and-separation | `T+b > T1` | `B>=0; -B<=b<=B; T>T1+B` |
| [g0910](m2-g0910.md) | H: h43-herman-normal-form | `q \|q gamma - a\| = q^2 u` | `q > 0, u = \|gamma - a/q\|` |
| [g0915](m2-g0915.md) | H: H71 under H7 | `1 - C*h <= e <= 1.` | `W = 1 - e, 0 <= W, W <= C*h, C > 0, h >= 0, e >= 0.` |
| [g0916](m2-g0916.md) | H: h77-degenerate-apsidal-cases | `P+ = P- and P+ = (n^2-l^2)N1` | `n, l, N1, N2 real; P+ = (n^2-l^2)N1 + 2nl N2; P- = (n^2-l^2)N1 - 2nl N2; nl = 0` |
| [g0917](m2-g0917.md) | H: H72 | `R^(-(l+1)/2) <= (1/c^2) * x^4 * R^(-2)` | `R > 0, c > 0, S > 0, R >= c*S, l = 7` |
| [g0930](m2-g0930.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | `abs(A) <= phi/3 and phi/3 < phi/2` | `phi > 0, abs(Delta - A) <= phi/3, Delta = 0` |
| [g0936](m2-g0936.md) | non-H: T1 | `(A_conf cap A_val) subset GOOD[B] and A_osc not subset Q_floor and (A_conf cap A_osc) not subset GOOD[B].` | `GOOD[B]={B0}; Q_floor={B0,P0,O0}; A_val={B0,P0,O0}; A_osc={B0,P0,O0,H1}; A_conf={B0,H1}.` |
| [g0949](m2-g0949.md) | non-H: T3 | `For each pair (a,b), a.bit_length() = b.bit_length() and c(a) ≠ c(b).` | `c(n) = n/2 if n even, 3n+1 if n odd; pairs (2,3), (4,5), (6,7), (8,9), (10,11).` |
| [g0952](m2-g0952.md) | non-H: a7-section-propagation | `Phi(x0) is not in Omega` | `Phi(x0) in B; B is inside the complement of Omega` |
| [g0974](m2-g0974.md) | non-H: r3-grid-approximation (child under parent R, LEAF_B.md) | `\|e\| < R^{-C}` | `R^C >= 2; Q >= R^C; \|e\| <= 1/(2Q)` |
| [g0981](m2-g0981.md) | non-H: m0-confinement-bound (under parent M0) | `g > 0` | `r_12,r_13,r_23 > 0; g = min(r_12,r_13,r_23)` |
| [g0999](m2-g0999.md) | non-H: m2-frozen-reduces-to-M1 | `d/ds[-1/(w (X + w s))] = 1/(X + w s)^2` | `X > 0, w > 0, s >= 0` |
| [g1011](m2-g1011.md) | H: H4, h43-herman-hypotheses-and-separation | `1/(1/4) = 4 and 4 >= 0.123` | `none (exact rationals)` |
| [g1015](m2-g1015.md) | H: h16-action-coordinate-identity | `(1+x)^2*(1-2x+3x^2) >= 1` | `x >= 0` |
| [g1037](m2-g1037.md) | H: H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6 (note 185 section 1) | `p^9*x^4 <= X*p^6*x^3` | `0 < p <= 1, 0 <= x <= X, X >= 0` |
| [g1038](m2-g1038.md) | H: H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6 (note 185 section 1) | `u + rho*db <= (c1 + rho*c2*X)*p^6*x^3` | `u >= 0, db >= 0, c1 >= 0, c2 >= 0, rho > 0, u <= c1*p^6*x^3, db <= c2*p^9*x^4, p^9*x^4 <= X*p^6*x^3` |
| [g1039](m2-g1039.md) | H: H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6 (note 185 section 1) | `b*r^2 = p^21, d^2 = p^6, p^21 = p^15*p^6, r^2 = p^18, p^18 = p^15*d, p^15 <= p^12` | `0 < p <= 1, b = p^3, r = p^9, d = p^3` |
| [g1067](m2-g1067.md) | non-H: T2 | `D returns at stage exactly c, and the returned pair (j*,w*) attains c: max(j*,\|w*\|,t_{j*}(x,w*)) = c.` | `A = {(j,w) : t_j(x,w) < infinity} finite and nonempty; c = min_{(j,w) in A} max(j,\|w\|,t_j(x,w)).` |
| [g1075](m2-g1075.md) | non-H: O1, r7-soft-exclusion-impossible (child of parent R) | `1/r = r/q` | `q in Q, q>0, r in R, r>0, r^2=q` |
| [g1094](m2-g1094.md) | non-H: s2-transversal-exit-section (parent S2) | `0 < S1 < 2 S1` | `real S1 > 0` |
| [g1095](m2-g1095.md) | non-H: s2-switch-certificate-carry (under parent S2) | `m1 <= e - c*(n + 1)` | `m1 <= m0 - c, m0 <= e - c*n` |
| [g1105](m2-g1105.md) | non-H: r3-grid-approximation (child under parent R, LEAF_B.md) | `(X - Y)(X + Y) = A - B` | `reals X, Y, A, B with X^2 = A, Y^2 = B` |
| [g1117](m2-g1117.md) | non-H: b4-m1-margin-a2-margin-iff-bounded-diameter | `kappa a(1-e^2) - 2 kappa d + kappa d^2/a = kappa (q-d)(Q-d)/a` | `q = a(1-e); Q = a(1+e)` |
| [g1142](m2-g1142.md) | H: H4, h43-herman-normal-form | `A - C = (A - B) + (B - C)` | `A, B, C reals` |
| [g1147](m2-g1147.md) | H: h16-action-coordinate-identity | `p^17 / p^3 / p^2 = p^12` | `p > 0` |
| [g1182](m2-g1182.md) | H: H74 | `-rho B/p^2 <= -delta/2 < 0, hence B > 0` | `D <= -delta; D = -rho B/p^2 + E; \|E\| <= delta/2; rho > 0; p > 0; delta > 0` |
| [g1200](m2-g1200.md) | non-H: T1 | `S+(V_B) holds under the validated-floor data.` | `A_floor = Q_floor; A_conf subset Q_conf; Q_conf cap Q_floor subset GOOD[B].` |
| [g1207](m2-g1207.md) | non-H: T3 | `A_K ∩ X = K.` | `X ⊆ U; K ⊆ X; A_K = (U \ X) ∪ K.` |
| [g1209](m2-g1209.md) | non-H: a7-section-propagation | `B is not inside {x : x > c}` | `B nonempty with min(B) = c` |
| [g1216](m2-g1216.md) | non-H: s1-escape-and-return-endpoint-hypotheses (parent S1, LEAF_B row S1) | `kappa*d^2/a2 >= kappa*d^2/a - kappa*d^2*da/alo^2` | `kappa>0, d>0, alo>0, a>=alo, a2>0, a2<=a+da, da>=0` |
| [g1223](m2-g1223.md) | non-H: s2-switch-certificate-carry (under parent S2) | `l < t*p` | `l == y*p, y < t, p > 0` |
| [g1232](m2-g1232.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `a^2 = (9/16)*b*M^2` | `q > 0; a = (3/4)*q*M; b = q^2` |
| [g1236](m2-g1236.md) | non-H: r3-grid-approximation (child under parent R, LEAF_B.md) | `9 + 2a <= 11` | `0 < a <= 1` |
| [g1251](m2-g1251.md) | non-H: m1o-outside-band-lyapunov | `a_N >= a_0 - m` | `a_0 - a_N <= m` |
| [g1257](m2-g1257.md) | non-H: m2-frozen-reduces-to-M1 | `2 e r^2 + 2 mu r - c2 = r^2 rdot^2` | `r > 0, e = (rdot^2 + c2/r^2)/2 - mu/r` |
| [g1281](m2-g1281.md) | H: h16-action-coordinate-identity | `with e1 = -1/(2*I^2) - x + 1/2: -(3/2)*x^2 <= e1 <= 0` | `x >= 0, I = 1+x` |
| [g1286](m2-g1286.md) | H: h21-return-map-differentiated | `r + a1 y1 + a2 y2 = h^2/k` | `k > 0, r > 0, r^2 = y1^2 + y2^2; h = y1 v2 - y2 v1; a1 = v2 h/k - y1/r, a2 = -v1 h/k - y2/r` |
| [g1287](m2-g1287.md) | H: h21-return-map-differentiated | `e2 >= 1 - 2 b1 (1+d)/k, 1 - 2 b1 (1+d)/k > 0, e2 <= 1 - 2 b0 (1-d)/k, 1 - 2 b0 (1-d)/k < 1` | `b0 > 0, b0 <= beta, beta <= b1, k > 0, 0 <= d < 1, 2 b1 (1+d) < k, eta2 <= 1+d, eta2 >= 1-d; e2 = 1 - 2 beta eta2/k` |
| [g1304](m2-g1304.md) | H: h43-herman-hypotheses-and-separation | `T+b > c-B` | `B>=0; -B<=b<=B; T>c` |
| [g1305](m2-g1305.md) | H: h43-herman-hypotheses-and-separation | `T+b < c+B` | `B>=0; -B<=b<=B; T<c` |
| [g1315](m2-g1315.md) | H: H72 | `R^(-1) <= 1/(c*S)` | `R > 0, c > 0, S > 0, R >= c*S` |
| [g1330](m2-g1330.md) | non-H: T | `B is not entailed: the assignment A=false, B=false satisfies A ⇒ B and ¬B; B follows only with A independently established.` | `Two atoms A, B; a certificate concludes B from the implication A ⇒ B alone.` |
| [g1335](m2-g1335.md) | non-H: O, O1 | `(s/2)*(k^2-k) - c*k >= k` | `s > 0; c >= 0; k >= 1; s*(k-1) >= 2*(c+1)` |
| [g1337](m2-g1337.md) | non-H: T3 | `Acc ⊆ A_K.` | `K ⊆ X; A_K = (U \ X) ∪ K; Acc ⊆ U; Acc ∩ X ⊆ K.` |
| [g1341](m2-g1341.md) | non-H: a7-section-propagation | `L^2 < c is a rational comparison and is decided` | `Rational x, y, u, w, c; L = x*w - y*u` |
| [g1364](m2-g1364.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `U <= M/d0` | `d0 > 0; U = u12 + u13 + u23; u12 <= M12/d0, u13 <= M13/d0, u23 <= M23/d0; M = M12 + M13 + M23` |
| [g1372](m2-g1372.md) | non-H: r7-soft-exclusion-impossible (child of parent R) | `phase-space coordinate count = 6+6 = 12` | `position count 6; velocity count 6; phase space = positions + velocities` |
| [g1378](m2-g1378.md) | non-H: m0-confinement-bound (under parent M0) | `e <= U` | `T >= 0; U = T + e` |
| [g1381](m2-g1381.md) | non-H: m1o-outside-band-lyapunov | `sum_{n=0}^{N-1} (a_n - a_{n+1}) = a_0 - a_N` | `reals a_0,...,a_N` |
| [g1409](m2-g1409.md) | H: h16-action-coordinate-identity | `with e1 = -1/(2*I^2) - x + 1/2: -6*x^2 <= e1 <= 0` | `-1/2 <= x <= 0, I = 1+x` |
| [g1410](m2-g1410.md) | H: h16-action-coordinate-identity | `13d/2 <= 12d` | `d > 0` |
| [g1428](m2-g1428.md) | H: h42-exact-reduced-return | `u'.dq = u2 q1 - u1 q2` | `c^2+s^2=1; dq=(-s q1-c q2, c q1-s q2); u'=(c u1-s u2, s u1+c u2)` |
| [g1447](m2-g1447.md) | H: h773-fifth-pole-determinant-independence | `Gw*Gmw = A^2*(1-s)^2 - 4*J^2*s` | `s = w^2; Gw = A*(1-s) + 2*J*w; Gmw = A*(1-s) - 2*J*w` |
| [g1454](m2-g1454.md) | H: h77-degenerate-apsidal-cases, H77 — Handle exact outer apsides for separated spin projections (under parent H7) | `K D >= rho K T/2` | `K > 0; T > 0; T <= K; rho > 0; K D = rho T (K - T/2)` |
| [g1455](m2-g1455.md) | H: h77-degenerate-apsidal-cases, H77 — Handle exact outer apsides for separated spin projections (under parent H7) | `T = 2K` | `K > 0; T > 0; rho > 0; rho T (K - T/2) = 0` |
| [g1461](m2-g1461.md) | non-H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | `u >= u* > 0.` | `B_k>=B_min>0; R<=D_max; u>=23 B_k/(36 R); u*=23 B_min/(36 D_max).` |
| [g1465](m2-g1465.md) | non-H: T1 | `The set of pairs (S+(A,k), EX(A,k)) over all A subset U and k in {B,P,O} equals {(T,T),(T,F),(F,T),(F,F)}.` | `U={B0,P0,O0,H1,E0,Z0}; GOOD[B]={B0}, GOOD[P]={P0}, GOOD[O]={O0}; kinds {B,P,O}.` |
| [g1499](m2-g1499.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `v1sq <= 2*Tmax/m1` | `m1 > 0; (1/2)*m1*v1sq <= T; T <= Tmax` |
| [g1503](m2-g1503.md) | non-H: r7-soft-exclusion-impossible (child of parent R) | `centre-of-mass coordinate count = 2+2 = 4` | `centre of mass has 2 position and 2 momentum coordinates` |
| [g1504](m2-g1504.md) | non-H: r7-soft-exclusion-impossible (child of parent R) | `shell coordinate count = 8-2 = 6` | `reduced count 8; fixing E and L imposes two independent scalar conditions` |
| [g1505](m2-g1505.md) | non-H: r7-soft-exclusion-impossible (child of parent R) | `S_1 = 1-2^(-1) = 1/2` | `S_1 := 2^(-1)` |
| [g1514](m2-g1514.md) | non-H: m0-confinement-bound (under parent M0) | `d_ik <= g + S1 and d_jk <= g + S1` | `d_ik <= g + R; d_jk <= g + R; R <= S1` |
| [g1546](m2-g1546.md) | H: h16-action-coordinate-identity | `-d/2 <= Z + e <= d/2` | `d > 0, -d/4 <= Z <= d/4, -d/4 <= e <= d/4` |
| [g1547](m2-g1547.md) | H: h16-action-coordinate-identity | `-d/4 <= e <= d/4` | `d > 0, C > 0, -C*p^2 <= e <= C*p^2, C*p^2 <= d/4` |
| [g1571](m2-g1571.md) | H: H71 under H7 | `x^2 * S = 1 and S = x^(-2).` | `S > 0, x > 0, x^2 = 1/S.` |
| [g1572](m2-g1572.md) | H: H74 | `T w^2 >= mu^3 > 0 and T w^2/K^2 >= mu^3/K^2 > 0` | `T >= mu; \|w\| >= mu; mu > 0; K > 0` |
| [g1585](m2-g1585.md) | non-H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | `R-r <= B_max/u*.` | `u>=u*>0; R-r<=B_k/u; B_k<=B_max.` |
| [g1589](m2-g1589.md) | non-H: b4-m1-margin-a2-margin-iff-bounded-diameter (parent M1), row B4A2-02 | `R-r <= B_max/u_*` | `R > r; u(R-r) <= B_k; u >= u_*; B_k <= B_max; u_* > 0` |
| [g1593](m2-g1593.md) | non-H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | `pot <= B_k/(R-r).` | `R>r>=0; d_i>=R-r; d_j>=R-r; m_i,m_j,m_k>0; B_k=m_k(m_i+m_j); pot=m_k(m_i/d_i+m_j/d_j).` |
| [g1595](m2-g1595.md) | non-H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | `u >= 23 B_k/(36 R) > 0.` | `R>=8r>=0; R>0; B_k>0; u=pot-T_Y; pot>=B_k/(R+r); T_Y<=B_k/(4R).` |
| [g1596](m2-g1596.md) | H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited., H | `B_min<=B_k<=B_max for each k in {1,2,3}.` | `m1,m2,m3>0; B_k=m_k*(m_i+m_j) for {i,j,k}={1,2,3}; B_min=min_k B_k, B_max=max_k B_k.` |
| [g1597](m2-g1597.md) | non-H: T1 | `confinement(p)=p[0] holds exactly at (finite,finite); swings(p)=(not p[0]) and p[1] exactly at (infinite,finite); departure(p)=not p[1] exactly at (infinite,infinite).` | `Feasible patterns p in {(finite,finite),(infinite,finite),(infinite,infinite)}.` |
| [g1609](m2-g1609.md) | non-H: M, b4-m1-margin-a2-margin-iff-bounded-diameter | `q_0 - d >= 3 j_*/(8 kappa)` | `J <= 2 kappa (q_0-d); J >= 3 j_*/4; j_* > 0; kappa > 0` |
| [g1623](m2-g1623.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `I*Ipp >= L2/2 + p^2/4` | `I > 0, w > 0, 4*w*I <= L2, I*Ipp >= L2 + p^2/4 - 2*w*I` |
| [g1625](m2-g1625.md) | non-H: r7-soft-exclusion-impossible (child of parent R) | `reduced coordinate count = 12-4 = 8` | `phase count 12; centre-of-mass count 4; reduced = phase minus centre of mass` |
| [g1631](m2-g1631.md) | non-H: m0-confinement-bound (under parent M0) | `some pair {i,j} has r_ij = g, so d_ij = g for the chosen pair` | `g = min(r_12,r_13,r_23)` |
| [g1641](m2-g1641.md) | non-H: m1o-no-summable-shortcut | `u_n > 0` | `abs(u_n - u_0) <= C s_n; s_n <= S; u_0 > C S; C >= 0` |
| [g1672](m2-g1672.md) | H: h16-action-coordinate-identity | `(1+x)^2*(1-2x+12x^2) >= 1` | `-1/2 <= x <= 0` |
| [g1678](m2-g1678.md) | H: h23-outer-eccentricity-drift | `3 g/(2 s) = 2 a0` | `a0 = 3 g/(4 s)` |
| [g1679](m2-g1679.md) | H: h23-outer-eccentricity-drift | `p^7 <= p^5` | `0 < p <= 1` |
| [g1701](m2-g1701.md) | H: h5-hyperbolic-max-step | `v >= (1+k)*M with k=g/2` | `g>0; g<=a; a<=1/8; th>0; th<=1/8; k=g/2; mu>0; M>mu; eps>=0; eps<=th*g*mu; unstable row v >= (1+a)*M-(th*a*M+eps)` |
| [g1702](m2-g1702.md) | H: h5-hyperbolic-max-step | `v >= (1+k)*M with k=g/2` | `g>0; g<=a; a<=1/8; th>0; th<=1/8; k=g/2; M>0; Mp>0; Mp<=7*M/5; eps>=0; eps<=th*a*M; dd>=0; dd<=th*a*Mp+eps; v>=0; (1-a)*v>=M-dd; stable row at previous node` |
| [g1708](m2-g1708.md) | H: h43-herman-normal-form | `\|drdt\| >= (m/2) p^-3` | `p > 0, m > 0, \|Wt\| >= m/2, drdt = Wt/p^3` |
| [g1709](m2-g1709.md) | H: h43-herman-normal-form | `1/omega_t = p^3/Wt and p^3/Wt <= p^3/mu` | `p > 0, mu > 0, Wt >= mu, omega_t = Wt/p^3` |
| [g1721](m2-g1721.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence), P (under parent Q; sub-nodes P1, P2, P3), P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence), P (under parent Q; sub-nodes P1, P2, P3) | `Delta != 0` | `e >= 0, Delta - A <= e, A - Delta <= e, A > e` |
| [g1725](m2-g1725.md) | H: H5, h5-hyperbolic-max-step | `Mp<=7*Mn/5` | `a>0; G>=a; G<=1/8; th>0; th<=1/8; Mn>0; eps>=0; eps<=th*a*Mn; Mn>=(1-2*G)*Mp-eps` |
| [g1727](m2-g1727.md) | H: H4, h42-exact-reduced-return | `mu2/mu1 = gamma/(K nu)` | `m1, m2, m3 > 0, mu1 = m1m2/(m1+m2), mu2 = m3(m1+m2)/(m1+m2+m3), nu = m1m2/(m1+m2)^2, gamma = m3/(m1+m2), K = 1 + gamma` |
| [g1728](m2-g1728.md) | H: H4, h43-herman-normal-form | `p^9/p^3 = p^6 and p^6 <= p` | `p > 0, p <= 1` |
| [g1732](m2-g1732.md) | H: h77-degenerate-apsidal-cases, h773-fifth-pole-determinant-independence | `4(n^2-l^2)(2nl) = 8nl(n^2-l^2)` | `n, l real` |
| [g1748](m2-g1748.md) | non-H: s2-switch-certificate-carry (under parent S2) | `g <= h*g` | `h >= 1, g > 0` |
| [g1749](m2-g1749.md) | non-H: s2-switch-certificate-carry (under parent S2) | `Ep - E > 0` | `Ep - E == U - T, U > T` |
| [g1758](m2-g1758.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `T <= E + Umax` | `E = T - U; U <= Umax` |
| [g1772](m2-g1772.md) | non-H: m0-confinement-bound (under parent M0) | `d_ik <= g + R and d_jk <= g + R` | `\|x_i-c\| <= g; \|x_j-c\| <= g; \|x_k-c\| = R; d_ik <= \|x_i-c\| + \|x_k-c\|; d_jk <= \|x_j-c\| + \|x_k-c\|` |
| [g1775](m2-g1775.md) | non-H: b4-m1-margin-a2-margin-iff-bounded-diameter | `c B_min/u_* = D and B_max/u_* > 0` | `u_* = c B_min/D; c > 0; B_min > 0; D > 0; u_* > 0; B_max > 0` |
| [g1807](m2-g1807.md) | H: h16-action-coordinate-identity | `d/2 <= t and t <= 13d/2` | `d > 0, -d/2 <= off <= d/2, d <= f <= 6d, t = f + off` |
| [g1809](m2-g1809.md) | H: h23-outer-eccentricity-drift | `(s^2 n/4) * s^2 / (s/p)^4 = n p^4 / 4` | `s > 0; n > 0; p > 0` |
| [g1823](m2-g1823.md) | H: h43-herman-hypotheses-and-separation | `(1.358*G)/(6*s) <= 0.0162*G` | `s>14; G>0` |
| [g1826](m2-g1826.md) | H: h5-hyperbolic-max-step | `min(j,n-j) >= L` | `j>=L; n-j>=L` |
| [g1831](m2-g1831.md) | H: H71 under H7 | `W = 1 - e.` | `W = 1 + e*c, c = -1.` |
| [g1832](m2-g1832.md) | H: H71 under H7 | `p^6 <= p^2.` | `0 < p <= 1.` |
| [g1834](m2-g1834.md) | H: H72 | `R^(-(l+1)/2) <= (1/c) * x^2 * R^(-2)` | `R > 0, c > 0, S > 0, R >= c*S, l = 5` |
| [g1835](m2-g1835.md) | H: H72 | `2n > l - 2` | `integers n, l with n > l >= 0` |
| [g1836](m2-g1836.md) | H: H72 | `lambda*S > 0` | `lambda > 0, S > 0` |
| [g1860](m2-g1860.md) | non-H: a7-section-propagation | `Phi(x0) in Omega` | `Phi(x0) in B; B is inside the interior of Omega` |
| [g1880](m2-g1880.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `2*T = Ipp - 2*E` | `Ipp = 4*E + 2*U; E = T - U` |
| [g1892](m2-g1892.md) | non-H: m1o-no-summable-shortcut | `u_N > 0 for every N >= 1` | `C > 0; u_0 = 2C; u_N = u_0 - C sum_{n=1}^{N} 1/n^2; N >= 1` |
| [g1893](m2-g1893.md) | non-H: m1o-outside-band-lyapunov | `R^p <= B^p` | `1 <= R <= B, p >= 1 integer` |
| [g1928](m2-g1928.md) | H: H2 (Compute the motion over one revolution in the band; children H21-H24), h23-outer-eccentricity-drift, h23-torque-integration-by-parts (child H23 of parent H2) | `x T2 - y T1 = 6 x y` | `T1 = x (15 x^2 - 9), T2 = y (15 x^2 - 3)` |
| [g1931](m2-g1931.md) | H: h21-return-map-differentiated | `a1^2 + a2^2 = 1 + 2 b h^2/k^2` | `k > 0, r > 0, r^2 = y1^2 + y2^2; h = y1 v2 - y2 v1; a1 = v2 h/k - y1/r, a2 = -v1 h/k - y2/r; b = (v1^2 + v2^2)/2 - k/r` |
| [g1934](m2-g1934.md) | H: h23-outer-eccentricity-drift | `\|L delta\| <= A B p^8` | `p > 0; \|delta\| <= A p^5; \|L\| <= B p^3` |
| [g1945](m2-g1945.md) | H: h43-herman-hypotheses-and-separation | `0.0162*G <= 0.0081 and 0.0081 < d` | `G>0; G<=1/2; d=1` |
| [g1946](m2-g1946.md) | H: h43-herman-hypotheses-and-separation | `2-1 = 1 and -1-(-2) = 1` | `none (exact integers)` |
| [g1947](m2-g1947.md) | H: h5-hyperbolic-max-step | `M_n >= c^(n-j)*M_j` | `k>0; c=1+k; finite list M_j,...,M_n with j<=n; M_i>=0 each; M_{i+1} >= c*M_i for every i in [j,n-1]` |
| [g1950](m2-g1950.md) | H: h43-herman-normal-form | `gain = 4, rend >= 29/10, rend > 2` | `p > 0, mu > 0, -11/10 <= rstar <= 11/10, gain = (mu/p^3)(4p^3/mu), rend >= rstar + gain` |
| [g1951](m2-g1951.md) | H: h43-herman-normal-form | `gain = 4, rend <= -29/10, rend < -2` | `p > 0, mu > 0, -11/10 <= rstar <= 11/10, gain = (mu/p^3)(4p^3/mu), rend <= rstar - gain` |
| [g1957](m2-g1957.md) | H: H71 under H7 | `abs(w) > 0 and w != 0.` | `mu > 0, mu <= abs(w).` |
| [g1958](m2-g1958.md) | H: H74 | `t <= -h_*/2` | `t_0 < -h_*; \|t - t_0\| <= h_*/2; h_* > 0` |
| [g1968](m2-g1968.md) | H: h773-fifth-pole-determinant-independence | `a2 = 0 and c2 = 0` | `a2 + c2 = 0; a2 - c2 = 0` |
| [g1974](m2-g1974.md) | non-H: T | `D returns at stage exactly c, and the returned pair attains c.` | `A finite and nonempty; c = min over (j,w) ∈ A of max(j, \|w\|, t_j(x,w)).` |
| [g1975](m2-g1975.md) | non-H: T2 | `No single kind is sound for both; H_S(x) fails; at most one of B,P equals k(x).` | `Labels 1 -> B, 2 -> P; both accept x at t=1; x has the unique kind k(x).` |
| [g1976](m2-g1976.md) | non-H: B (Safe and bounded), child of Q, s2-exit-margin-lipschitz, m0-confinement-bound (under parent M0), M0 | `P > 0` | `m_1, m_2, m_3 > 0 and P = m_1m_2 + m_1m_3 + m_2m_3` |
| [g1984](m2-g1984.md) | non-H: O1 | `(1/r)^2 = 1/q` | `r > 0, r^2 = q` |
| [g1985](m2-g1985.md) | non-H: O1 | `t_k >= k` | `s > 0, c >= 0, k >= 1, s*(k - 1) >= 2*(c + 1), t_k = t* + (s/2)*(k^2 - k) - c*k, t* >= 0` |
| [g2011](m2-g2011.md) | non-H: s2-transversal-exit-section (parent S2) | `min(Rb,Ra) <= S and S <= max(Rb,Ra)` | `reals Rb, Ra, S with Rb <= S and S <= Ra` |
| [g2030](m2-g2030.md) | non-H: b4-m1-margin-a2-margin-iff-bounded-diameter | `1/2 - 32/343 - 2/343 = 275/686, 1 + 2/343 = 345/343, and 275/686 > 0` | `none` |
| [g2031](m2-g2031.md) | non-H: b4-m1-margin-a2-margin-iff-bounded-diameter | `sigma/(kappa(1+e)) <= r and sigma/(kappa(1-e)) >= r` | `-e r <= A.q <= e r; sigma = kappa(r + A.q); e < 1; kappa > 0; r > 0` |
| [g2032](m2-g2032.md) | non-H: m1o-no-summable-shortcut (parent M1), row MS-05 | `sum_{n=N+1}^{2N} C/(n+n0) >= C/(2(1+n0))` | `integer N >= 1; n0 >= 1; C > 0` |
| [g2055](m2-g2055.md) | H: H4, h43-herman-hypotheses-and-separation | `I > 0` | `m > 0, A > 0, I >= m A` |
| [g2060](m2-g2060.md) | H: h16-action-coordinate-identity | `Psi/p^2 <= C*p^4 and C*p^4 <= C*p^2` | `C > 0, 0 < p <= 1, 0 <= Psi, Psi <= C*p^6` |
| [g2069](m2-g2069.md) | H: h23-outer-eccentricity-drift | `2 a0 sigma = 3 n/4` | `a0 = 3 g/(4 s); sigma = n s/(2 g)` |
| [g2082](m2-g2082.md) | H: h5-hyperbolic-max-step | `Mj <= mu` | `mu>=0; Mj<=max(mu,A); A<=mu` |
| [g2084](m2-g2084.md) | H: H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6 (note 185 section 1) | `(C0*p^6*x^3)/p^2 = C0*p^4*x^3 and (C0*p^6*x^3)/p^2 <= C0*p^4*x^3` | `p > 0, C0 >= 0, x >= 0` |
| [g2088](m2-g2088.md) | H: H71 under H7 | `p^6 <= c^6 * x^6.` | `0 < p, p <= c*x, x > 0, c > 0.` |
| [g2089](m2-g2089.md) | H: h77-degenerate-apsidal-cases | `N1^2 + N2^2 > 0` | `n, l, N1, N2 real; n^2 + l^2 <= 1; N1^2 + N2^2 = 1 - n^2; l != 0` |
| [g2090](m2-g2090.md) | H: H72 | `1/(c*S) = x^2/c` | `S > 0, x = S^(-1/2), c > 0` |
| [g2104](m2-g2104.md) | H: h773-fifth-pole-determinant-independence | `(x*a1 - y*a2 + x*c1 + y*c2)^2 + (x*a2 + y*a1 + x*c2 - y*c1)^2 + (x*a1 + y*a2 + x*c1 - y*c2)^2 + (x*a2 - y*a1 + x*c2 + y*c1)^2 > 0` | `x^2 > 0; y^2 > 0; a1^2 + a2^2 + c1^2 + c2^2 > 0` |
| [g2105](m2-g2105.md) | non-H: Q (child of parent D): for E<0, NOHIT(d), no positive-speed escape, exactly one of B=[limsup S<inf], O=[limsup S=inf and liminf S<inf], P=[liminf S=inf] holds; the partition is proved, the decision is open. | `S >= R_k - a.` | `r_ik >= R_k - a; S >= r_ik; a>0.` |
| [g2110](m2-g2110.md) | non-H: T1 | `GOOD[B], GOOD[P], GOOD[O] are pairwise disjoint and union X; X cap HITS = emptyset; H1, E0, Z0 notin X.` | `U={B0,P0,O0,H1,E0,Z0}; GOOD[B]={B0}, GOOD[P]={P0}, GOOD[O]={O0}; X=GOOD[B] cup GOOD[P] cup GOOD[O]; HITS={H1}.` |
| [g2132](m2-g2132.md) | non-H: s2-transversal-exit-section (parent S2) | `f' = 0 iff R' = 0; sign(f') = sign(R')` | `reals R, R', f' with R > 0 and f' = 2 R R'` |
| [g2141](m2-g2141.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `g < d1` | `g <= d; d < d1` |
| [g2199](m2-g2199.md) | H: h16-action-coordinate-identity | `p^6/p^5 = p and p^7/p^5 = p^2` | `p > 0` |
| [g2214](m2-g2214.md) | H: h43-herman-hypotheses-and-separation | `q^2*u >= 1/4` | `q>=1; u>0; u>=1/4` |
| [g2219](m2-g2219.md) | H: H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6 (note 185 section 1) | `S <= 4/3` | `S*(1 - 1/4) = 1 - qN, qN >= 0` |
| [g2223](m2-g2223.md) | H: h43-herman-normal-form | `q^2 u >= 1/4` | `q >= 1, u > 0, v > 0, v <= u + 3, u v q^2 >= 1` |
| [g2229](m2-g2229.md) | H: H72 | `x^4 * x = x^5 = x^(l-2)` | `x > 0, l = 7` |
| [g2239](m2-g2239.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | `abs(v1 - v2) <= e` | `L > 0, e > 0, abs(v1 - v2) <= L*abs(d1 - d2), abs(d1 - d2) <= e/L` |
| [g2240](m2-g2240.md) | non-H: what_is_left_is_open (under parent D; three_bodies/general_theorem.totum.py:322-332, sorry at line 328) | `T > 0` | `T = U and U > 0` |
| [g2241](m2-g2241.md) | non-H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | `R <= P/e + B_max/u*.` | `R-r<=B_max/u*; r<=P/e.` |
| [g2243](m2-g2243.md) | non-H: T2 | `N(s) <= N(s+1) for all s; total work sum_{s=1}^{c} N(s) <= c * N(c).` | `Scan count N(s) = min(n,s) * \|W_s\|; min(n,s) and \|W_s\| both nondecreasing in s; c >= 1.` |
| [g2260](m2-g2260.md) | non-H: s2-transversal-exit-section (parent S2) | `S < min(Rb,Ra) or S > max(Rb,Ra)` | `reals Rb, Ra, S with not (min(Rb,Ra) <= S <= max(Rb,Ra))` |
| [g2261](m2-g2261.md) | non-H: s2-switch-certificate-carry (under parent S2), s2-switch-certificate-carry (under parent S2) | `e - N*c <= 0` | `c > 0, N*c >= e` |
| [g2289](m2-g2289.md) | non-H: b4-m1-margin-a2-margin-iff-bounded-diameter | `R <= P/e + B_max/u_*` | `R - r <= B_max/u_*; r <= P/e; u_* > 0` |
| [g2322](m2-g2322.md) | H: H4, h42-exact-reduced-return | `(Ru).(Rw) = u1w1 + u2w2` | `c^2 + s^2 = 1, Ru = (c u1 - s u2, s u1 + c u2), Rw = (c w1 - s w2, s w1 + c w2)` |
| [g2323](m2-g2323.md) | H: H4, h43-herman-normal-form | `p^18/p^15 = p^3 and p^3 <= 1` | `p > 0, p <= 1` |
| [g2325](m2-g2325.md) | H: H4, h43-herman-hypotheses-and-separation | `-2 <= r + f <= 2` | `-1 <= r <= 1, -1 <= f <= 1` |
| [g2328](m2-g2328.md) | H: h16-action-coordinate-identity | `2*I^2 * (-1/(2*I^2) + 1/2) = I^2 - 1` | `I > 0` |
| [g2329](m2-g2329.md) | H: h16-action-coordinate-identity | `6d + off > 5d` | `d > 0, -d/2 <= off <= d/2` |
| [g2331](m2-g2331.md) | H: h21-return-map-differentiated | `e2 k = k - 2 beta eta2` | `k > 0, p > 0, e2 k^2 = k^2 + 2 b hh^2, b = -beta p^2, eta2 k = p^2 hh^2` |
| [g2339](m2-g2339.md) | H: h43-herman-hypotheses-and-separation | `v < 4 and q^2*u >= 1/4` | `q>=1; 0<u<1/4; v>0; v<=u+3; u*v*q^2>=1` |
| [g2343](m2-g2343.md) | H: H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6 (note 185 section 1) | `(-q - E)/p^2 = -c/p^2` | `p > 0, q = 1/(2*I^2), E = -q + c` |
| [g2350](m2-g2350.md) | H: h43-herman-normal-form | `w/2 <= a1 + bt <= 3w/2` | `w > 0, \|a1 - w\| <= w/4, \|bt\| <= w/4` |
| [g2351](m2-g2351.md) | H: h43-herman-normal-form | `0 <= r0 < 1` | `s, g, n reals, n an integer, n <= s - g < n + 1, r0 = s - g - n` |
| [g2357](m2-g2357.md) | H: H71 under H7 | `S^2 <= S^n.` | `S > 1, n = 3 (the instance n = 2 is trivial).` |
| [g2358](m2-g2358.md) | H: H71 under H7, H73 | `T > 0.` | `mu > 0, mu <= T.` |
| [g2359](m2-g2359.md) | H: H72 | `\|g/r\| <= (C/r_min) * R^(-3)` | `0 < r_min <= r, R > 0, \|g\| <= C * R^(-3)` |
| [g2360](m2-g2360.md) | H: H72 | `S^(-n) = x^(2n) = x^12` | `S > 0, x = S^(-1/2), n = 6` |
| [g2362](m2-g2362.md) | H: H74 | `t > 0` | `t > 2 h_*; h_* > 0` |
| [g2363](m2-g2363.md) | H: H74 | `t > 2 h_*` | `d = h_*; t > 2 d` |
| [g2364](m2-g2364.md) | H: H74 | `t < 0` | `t <= -h_*/2; h_* > 0` |
| [g2376](m2-g2376.md) | non-H: Q (child of parent D): for E<0, NOHIT(d), no positive-speed escape, exactly one of B=[limsup S<inf], O=[limsup S=inf and liminf S<inf], P=[liminf S=inf] holds; the partition is proved, the decision is open. | `Exactly one of B=[sup=f], O=[sup=i and inf=f], P=[inf=i] holds.` | `(sup,inf) is one of the feasible finiteness-flag pairs (f,f), (i,f), (i,i), where sup is 'limsup S finite?' and inf is 'liminf S finite?' and liminf<=limsup.` |
| [g2377](m2-g2377.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence), P (under parent Q; sub-nodes P1, P2, P3) | `e/L>0 and L*(e/L)=e` | `e>0, L>0` |
| [g2380](m2-g2380.md) | non-H: T1 | `(Q_1 cap Q_2) subset GOOD[B] and A_1 not subset Q_1 and (A_1 cap A_2) not subset GOOD[B].` | `GOOD[B]={B0}; A_1={B0,H1}, Q_1={B0}; A_2={B0,H1,P0}, Q_2={B0,P0}.` |
| [g2388](m2-g2388.md) | non-H: O1 | `s > 0` | `S1 > 0, lam > 1, s = (3/2)*S1*(lam - 1)` |
| [g2389](m2-g2389.md) | non-H: O1 | `c >= 0` | `S1 real, c = 5*S1^2` |
| [g2391](m2-g2391.md) | non-H: a7-section-propagation | `Omega*_eps is inside Omega*_{eps/2} for every eps > 0` | `For every eps > 0, Omega_eps is inside Omega_{eps/2}; Omega*_eps = {c : for all y in Sigma, I(y)=c implies y in Omega_eps}` |
| [g2404](m2-g2404.md) | non-H: s2-transversal-exit-section (parent S2) | `x > 0` | `real x with x >= 0 and x != 0` |
| [g2413](m2-g2413.md) | non-H: r7-soft-exclusion-impossible (child of parent R) | `shell-mod-rotation count = 6-1 = 5` | `shell count 6; quotienting by the one-parameter rotation group imposes one condition` |
| [g2414](m2-g2414.md) | non-H: r7-soft-exclusion-impossible (child of parent R) | `0 < S_N < eps` | `eps in Q, eps>0; integer N>=1; S_N=sum_{n=1}^N eps*2^(-n); S_N=eps(1-2^(-N))` |
| [g2430](m2-g2430.md) | non-H: b4-m1-margin-a2-margin-iff-bounded-diameter | `eps_0 <= delta/2` | `eps_0 <= K_eps/S^{3/2}; 2 K_eps/delta <= S^{3/2}; K_eps > 0; delta > 0; S^{3/2} > 0` |
| [g2431](m2-g2431.md) | non-H: m1o-no-summable-shortcut | `sum_{n=1}^{N} 1/n^2 < 2` | `integer N >= 1` |
| [g2478](m2-g2478.md) | H: h23-outer-eccentricity-drift | `m.(k x N) = y and the other two components of k x N vanish` | `k = f = (1,0,0); N = (x,y,0); m = (0,0,1)` |
| [g2479](m2-g2479.md) | H: h23-outer-eccentricity-drift | `1/(1 - Omega) = 1 + Omega + Omega^2/(1 - Omega)` | `Omega != 1` |
| [g2500](m2-g2500.md) | H: h42-exact-reduced-return | `B - A = D - l L` | `B = P - l L; P - A = D (componentwise, one tangent vector)` |
| [g2511](m2-g2511.md) | H: h43-herman-normal-form | `\|rstar\| <= 11/10` | `0 <= r0 < 1, \|rstar - r0\| <= 1/10` |
| [g2516](m2-g2516.md) | H: H71 under H7 | `-6*h <= t <= 6*h (equivalently abs(t) <= 6*h).` | `-5*h <= t_launch <= 5*h, -h <= t - t_launch <= h.` |
| [g2517](m2-g2517.md) | H: H71 under H7 | `R >= (c/K) * S.` | `R >= c/p^2, c > 0, p > 0, p^2 * S <= K, K > 0, S > 0.` |
| [g2531](m2-g2531.md) | H: h773-fifth-pole-determinant-independence | `(x*a2 + y*a1 + x*c2 - y*c1) - (x*a2 - y*a1 + x*c2 + y*c1) = 2*y*(a1 - c1)` | `none` |
| [g2535](m2-g2535.md) | non-H: T | `(A_1 ∩ ... ∩ A_n) ⊆ (Q_1 ∩ ... ∩ Q_n).` | `U finite; n ≥ 1; A_i, Q_i ⊆ U; A_i ⊆ Q_i for every i = 1..n.` |
| [g2539](m2-g2539.md) | non-H: T1 | `not (M = finite and L = infinite).` | `L, M in {finite, infinite} ordered by finite < infinite; L <= M.` |
| [g2568](m2-g2568.md) | non-H: s2-switch-certificate-carry (under parent S2) | `h*g <= hg*g` | `h <= hg, g > 0` |
| [g2571](m2-g2571.md) | non-H: r7-soft-exclusion-impossible (child of parent R) | `position coordinate count = 3*2 = 6` | `three bodies; planar motion; each body has 2 position coordinates` |
| [g2572](m2-g2572.md) | non-H: r7-soft-exclusion-impossible (child of parent R) | `(1/2,0) in S_{1/2}, and (1/2,0) has rational coordinates` | `a=1/2; S_{1/2}={(x,y): x=1/2}` |
| [g2581](m2-g2581.md) | non-H: m0-confinement-bound (under parent M0), M0 | `g < a` | `g e <= P; a e > P; e > 0` |
| [g2582](m2-g2582.md) | non-H: m0-confinement-bound (under parent M0) | `a > P/e` | `a = 2P/e; P > 0; e > 0` |
| [g2583](m2-g2583.md) | non-H: m0-confinement-bound (under parent M0) | `a > P/e` | `a = P/e + 1; e > 0` |
| [g2584](m2-g2584.md) | non-H: m0-confinement-bound (under parent M0) | `d_ik < S1 + a and d_jk < S1 + a` | `d_ik <= S1 + g; d_jk <= S1 + g; S1 + g < S1 + a` |
| [g2589](m2-g2589.md) | non-H: m1o-outside-band-lyapunov | `eta >= e` | `eta = C/R^p, C/R^p >= C/B^p, e := C/B^p` |
| [g2601](m2-g2601.md) | non-H: m2-frozen-reduces-to-M1 | `d/ds[-1/(2 w (X + w s)^2)] = 1/(X + w s)^3` | `X > 0, w > 0, s >= 0` |
| [g2618](m2-g2618.md) | H: h21-return-map-differentiated | `eta^2 <= 1 + 5 eps` | `eta > 0, eta < 2, eta^2 + 2 t eta = 1 - q, -eps <= t <= eps, 0 <= q <= eps, eps > 0` |
| [g2619](m2-g2619.md) | H: h21-return-map-differentiated | `eta^2 >= 1 - 5 eps` | `eta > 0, eta < 2, eta^2 + 2 t eta = 1 - q, -eps <= t <= eps, 0 <= q <= eps, eps > 0` |
| [g2622](m2-g2622.md) | H: h23-outer-eccentricity-drift | `-d/dr Phi on the circle = y(15 x^2 - 3)` | `On the circle: q = x, r = y, rho = 1, y^2 = 1 - x^2; Phi = (2 q^2 - r^2) rho^-5` |
| [g2639](m2-g2639.md) | H: H71 under H7 | `abs(R*V2 - 2*K) <= 2*rho*beta.` | `R > 0, R*V2 - 2*K = 2*R*B, abs(B) <= beta, R <= rho, beta >= 0, rho >= 0, K >= 0.` |
| [g2640](m2-g2640.md) | H: h77-degenerate-apsidal-cases | `T = z1^2 + z2^2 + z3^2` | `z1, z2, z3, w real; T = z1^2 + z2^2 + z3^2 - w^2; w = 0` |
| [g2641](m2-g2641.md) | H: H72 | `x^(2n) = x^12 <= x^(l-2) = x^3 = x^k` | `0 < x <= 1, l = 5, k = 3, n = 6` |
| [g2642](m2-g2642.md) | H: H74 | `D <= R_1 + 2 r_1` | `D <= R + 2 r; R <= R_1; r <= r_1; R_1 >= 0; r_1 >= 0` |
| [g2648](m2-g2648.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | `p < (p+q)/2 and (p+q)/2 < q` | `p < q, q - p <= e` |
| [g2649](m2-g2649.md) | non-H: what_is_left_is_open (under parent D; three_bodies/general_theorem.totum.py:322-332, sorry at line 328) | `T <= U` | `E = T - U and E <= 0` |
| [g2650](m2-g2650.md) | non-H: what_is_left_is_open (under parent D; three_bodies/general_theorem.totum.py:322-332, sorry at line 328) | `T = U` | `E = T - U and E = 0` |
| [g2656](m2-g2656.md) | non-H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | `R_t <= S.` | `R_t<=R_0; R_0<=S.` |
| [g2657](m2-g2657.md) | non-H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | `R_t <= S.` | `R_t<=C_rad; C_rad<=S.` |
| [g2660](m2-g2660.md) | non-H: T2 | `D returns (2,2,"") at stage 2; the empty-V_1 branch does not delay it.` | `V_1 has no accepting key in the scan; V_2 accepts the empty witness at t=2; table {(2,""): 2}, n = 3.` |
| [g2680](m2-g2680.md) | non-H: s1-escape-and-return-endpoint-hypotheses (parent S1, LEAF_B row S1) | `J*a = kappa*(a*(1-e)-d)*(a*(1+e)-d)` | `scalars kappa,a,d,e with a != 0; J defined as J = kappa*a*(1-e^2) - kappa*d*(2 - d/a)` |
| [g2695](m2-g2695.md) | non-H: r3-grid-approximation (child under parent R, LEAF_B.md) | `\|a'^2 - a^2\| <= d(2B + d)` | `a' = a + t; \|t\| <= d; \|a\| <= B; d >= 0` |
| [g2704](m2-g2704.md) | non-H: b4-m1-margin-a2-margin-iff-bounded-diameter | `min r - q_0 <= eps_0 and q_0 - min r <= eps_0` | `min r <= q_0 + eta; min r >= q_0 - eps; eta <= eps_0; eps <= eps_0; eps_0 > 0` |
| [g2705](m2-g2705.md) | non-H: m1o-outside-band-lyapunov | `e := C/B^p > 0` | `C > 0, B^p > 0` |
| [g2714](m2-g2714.md) | non-H: m2-frozen-reduces-to-M1 | `2 T - a/r = 2 (T - a/r) + a/r` | `r > 0` |
| [g2732](m2-g2732.md) | H: H4, h43-herman-normal-form | `(w2 - n - g) - (w1 - n - g) = w2 - w1` | `w1, w2, n, g reals` |
| [g2733](m2-g2733.md) | H: H4, h43-herman-hypotheses-and-separation | `D - e - e1 > 0` | `D > 0, e > 0, e1 > 0, e + e1 < D` |
| [g2743](m2-g2743.md) | H: h21-return-map-differentiated | `eta < 2` | `eta > 0, eta^2 + 2 t eta = 1 - q, -eps <= t <= eps, 0 <= q <= eps, 0 < eps <= 1/8` |
| [g2760](m2-g2760.md) | H: H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6 (note 185 section 1) | `e*e^6 = e^7 and t*t^3 = t^4` | `symbols e, t (no constraints)` |
| [g2765](m2-g2765.md) | H: H71 under H7 | `-5*h < -h < 0 < 5*h < 6*h.` | `h > 0 (h abbreviates h_* = exp(-a/p^3), taken as a positive atom).` |
| [g2782](m2-g2782.md) | non-H: Q (child of parent D): for E<0, NOHIT(d), no positive-speed escape, exactly one of B=[limsup S<inf], O=[limsup S=inf and liminf S<inf], P=[liminf S=inf] holds; the partition is proved, the decision is open. | `E_pair <= -W/2 and E_pair < 0.` | `E_pair = E - h + c; h >= 0; c >= 0; W = -E; W > 0; c <= W/2.` |
| [g2783](m2-g2783.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | `abs(Delta - An) <= e` | `Delta = v - vs, An = v - A, abs(vs - A) <= e` |
| [g2797](m2-g2797.md) | non-H: T1 | `Q_assert cap Q_support subset GOOD[k].` | `Q_assert subset GOOD[k]; Q_support subset U.` |
| [g2824](m2-g2824.md) | non-H: s1-escape-and-return-endpoint-hypotheses (parent S1, LEAF_B row S1) | `J(t) = s^2 - 2*kappa*d + kappa*d^2/a2 >= jl - (2*smax*ds + kappa*d^2*da/alo^2)` | `kappa>0, d>0; J(t0) = s0^2 - 2*kappa*d + kappa*d^2/a with J(t0)>=jl; s^2 >= s0^2 - 2*smax*ds; kappa*d^2/a2 >= kappa*d^2/a - kappa*d^2*da/alo^2; ds,da,smax>=0` |
| [g2825](m2-g2825.md) | non-H: s1-escape-and-return-endpoint-hypotheses (parent S1, LEAF_B row S1) | `1 - e^2 >= d/a` | `kappa>0, a>0, d>0, j>=0; s2 = kappa*a*(1-e^2); s2 >= kappa*d + j` |
| [g2826](m2-g2826.md) | non-H: s1-escape-and-return-endpoint-hypotheses (parent S1, LEAF_B row S1) | `J/(2*kappa) >= (jl-loss)/(2*kappa) > 0 and d + J/(2*kappa) > d` | `kappa>0, d>0, jl>loss, loss>=0, J>=jl-loss` |
| [g2833](m2-g2833.md) | non-H: s2-transversal-exit-section (parent S2) | `T_out < T* or T_out = T*, and the two are exclusive` | `reals T_out, T* with T_out <= T*` |
| [g2834](m2-g2834.md) | non-H: s2-switch-certificate-carry (under parent S2) | `t*p < p` | `t < 1, p > 0` |
| [g2852](m2-g2852.md) | non-H: m0-confinement-bound (under parent M0) | `g <= P/e (sharper, non-strict form)` | `g e <= P; e > 0` |
| [g2859](m2-g2859.md) | non-H: m1o-no-summable-shortcut | `eps (x + eps b) > 0` | `b >= 2 abs(x) + C; C > 0; x real; eps in {-1,+1}` |
| [g2860](m2-g2860.md) | non-H: m1o-no-summable-shortcut | `abs(x + eps b) >= abs(x) + C` | `b >= 2 abs(x) + C; C > 0; x real; eps in {-1,+1}` |
| [g2911](m2-g2911.md) | H: h41-averaged-closeness-c8 (leaf serving H41; recorded under parent H4) | `p^41 / p^6 / p^27 = p^8` | `p > 0, p <= 1; n = 41, kappa = 6, N = 8` |
| [g2919](m2-g2919.md) | H: H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6 (note 185 section 1) | `e*e^6 = e^7 and t^2*t^3 = t^5` | `symbols e, t (no constraints)` |
| [g2926](m2-g2926.md) | H: h43-herman-normal-form | `a1 + bt <= -w/2 and \|a1 + bt\| >= w/2` | `w > 0, \|a1 + w\| <= w/4, \|bt\| <= w/4` |
| [g2942](m2-g2942.md) | non-H: Q (child of parent D): for E<0, NOHIT(d), no positive-speed escape, exactly one of B=[limsup S<inf], O=[limsup S=inf and liminf S<inf], P=[liminf S=inf] holds; the partition is proved, the decision is open., Q (child of parent D): for E<0, NOHIT(d), no positive-speed escape, exactly one of B=[limsup S<inf], O=[limsup S=inf and liminf S<inf], P=[liminf S=inf] holds; the partition is proved, the decision is open. | `S >= B.` | `M >= B + a; S >= M - a; a>0.` |
| [g2952](m2-g2952.md) | non-H: Q (child of parent D): for E<0, NOHIT(d), no positive-speed escape, exactly one of B=[limsup S<inf], O=[limsup S=inf and liminf S<inf], P=[liminf S=inf] holds; the partition is proved, the decision is open. | `(exists p: sup=i and not O) and (exists p: inf=f and not O).` | `The three feasible patterns (f,f), (i,f), (i,i) of Q-M01; O = [sup=i and inf=f].` |
| [g2953](m2-g2953.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | `y <= 2*e` | `e >= 0, y - a <= e, a <= e` |
| [g2954](m2-g2954.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | `-y <= 2*e` | `e >= 0, a - y <= e, -a <= e` |
| [g2955](m2-g2955.md) | non-H: what_is_left_is_open (under parent D; three_bodies/general_theorem.totum.py:322-332, sorry at line 328) | `diam <= D if and only if r12 <= D and r13 <= D and r23 <= D` | `D is an exact number; r12, r13, r23 are the three pairwise distances of a three-body state; diam = max(r12, max(r13, r23))` |
| [g2965](m2-g2965.md) | non-H: O1 | `(p*s)^2 + (r*q)^2 = (x^2 + y^2)*(q*s)^2` | `x = p/q, y = r/s, q > 0, s > 0` |
| [g2976](m2-g2976.md) | non-H: s2-transversal-exit-section (parent S2) | `x = -b / a` | `reals a, b, x with a != 0 and a x + b = 0` |
| [g2993](m2-g2993.md) | non-H: r7-soft-exclusion-impossible (child of parent R) | `not P` | `propositions P,B; P implies B; not B` |
| [g3003](m2-g3003.md) | non-H: m1o-no-summable-shortcut | `eps_j S_j > 0 and abs(S_j) >= abs(S_(j-1)) + C` | `S_j = S_(j-1) + eps_j b_j; eps_j in {-1,+1}; b_j >= 2 abs(S_(j-1)) + C; C > 0` |
| [g3023](m2-g3023.md) | H: h16-action-coordinate-identity | `24d/rho < K/2` | `rho > 0, K > 0, 0 < d, 48d < rho*K` |
| [g3028](m2-g3028.md) | H: h23-outer-eccentricity-drift | `\|L delta\| <= A B p^7` | `p > 0; \|delta\| <= A p^4; \|L\| <= B p^3` |
| [g3036](m2-g3036.md) | H: h41-averaged-closeness-c8 (leaf serving H41; recorded under parent H4) | `p^59 / p^6 / p^24 / p^12 = p^17; p^69 / p^6 / p^24 / p^12 = p^27` | `p > 0; kappa = 6; M = 10 or M = 20` |
| [g3037](m2-g3037.md) | H: h41-averaged-closeness-c8 (leaf serving H41; recorded under parent H4) | `10 + 7 + 6 + 24 + 12 = 59; 20 + 7 + 6 + 24 + 12 = 69` | `none; M = 10 or M = 20, kappa = 6, N' = M + 7` |
| [g3050](m2-g3050.md) | H: H71 under H7 | `x^(-4) = S^2.` | `x > 0, S > 0, x^2 = 1/S, n = 2.` |
| [g3061](m2-g3061.md) | H: h773-fifth-pole-determinant-independence | `(x*a1 + y*a2 + x*c1 - y*c2) - (x*a1 - y*a2 + x*c1 + y*c2) = 2*y*(a2 - c2)` | `none` |
| [g3064](m2-g3064.md) | non-H: Q (child of parent D): for E<0, NOHIT(d), no positive-speed escape, exactly one of B=[limsup S<inf], O=[limsup S=inf and liminf S<inf], P=[liminf S=inf] holds; the partition is proved, the decision is open. | `R_k'^2 + j^2/R_k^2 <= eps1 + eps2.` | `R_k'^2 <= eps1; j^2/R_k^2 <= eps2; R_k > 0; eps1,eps2 >= 0.` |
| [g3065](m2-g3065.md) | non-H: Q (child of parent D): for E<0, NOHIT(d), no positive-speed escape, exactly one of B=[limsup S<inf], O=[limsup S=inf and liminf S<inf], P=[liminf S=inf] holds; the partition is proved, the decision is open. | `Exactly one accepting row; (S true, C false) is a non-accepting pair.` | `(S,C) ranges over {true,false}^2; accept iff S and C.` |
| [g3066](m2-g3066.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence), P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | `a > e` | `e >= 0, abs(y - a) <= e, y > 2*e` |
| [g3108](m2-g3108.md) | non-H: m1o-no-summable-shortcut | `R^(-3) = 1/n^2` | `R > 0; R^3 = n^2; n >= 1` |
| [g3138](m2-g3138.md) | H: h21-return-map-differentiated | `W >= 1 - a` | `a > 0, x^2 + y^2 = 1, bx^2 + by^2 <= a^2; W = 1 + bx x + by y` |
| [g3142](m2-g3142.md) | H: h23-outer-eccentricity-drift | `alpha*beta^2 + beta*alpha^2 = nu` | `alpha, beta real; alpha + beta = 1; nu = alpha beta` |
| [g3161](m2-g3161.md) | H: h77-degenerate-apsidal-cases | `(n^2-l^2)a = 0 and nl b = 0` | `n, l, a, b real; L+ = (n^2-l^2)a - 2nl b; L- = (n^2-l^2)a + 2nl b; L+ = 0; L- = 0` |
| [g3162](m2-g3162.md) | H: h77-degenerate-apsidal-cases, H77 — Handle exact outer apsides for separated spin projections (under parent H7) | `A F - C G = nl u` | `A, C, J, D, u, nl real; s = 1-u^2; G = A s + 2J u; F = C s - 2D u; A D + J C = -nl/2` |
| [g3180](m2-g3180.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence), P (under parent Q; sub-nodes P1, P2, P3) | `u * f < r` | `u > 0, u < r, f > 0, f <= 1/2` |
| [g3186](m2-g3186.md) | non-H: T | `S+(V_k): (A_1 ∩ ... ∩ A_n) ⊆ GOOD[k].` | `Finite components; sigma: A_i ⊆ Q_i for all i; alpha: (Q_1 ∩ ... ∩ Q_n) ⊆ GOOD[k].` |
| [g3220](m2-g3220.md) | non-H: s2-transversal-exit-section (parent S2) | `S != Rb and S != Ra` | `reals Rb, Ra, S with min(Rb,Ra) < S < max(Rb,Ra)` |
| [g3221](m2-g3221.md) | non-H: s2-transversal-exit-section (parent S2) | `S != Rb and S != Ra` | `reals Rb, Ra, S with not (min(Rb,Ra) <= S <= max(Rb,Ra))` |
| [g3227](m2-g3227.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `(qx*vx + qy*vy)^2 + (qx*vy - qy*vx)^2 = (qx^2+qy^2)*(vx^2+vy^2)` | `reals qx, qy, vx, vy` |
| [g3228](m2-g3228.md) | non-H: r7-soft-exclusion-impossible (child of parent R) | `velocity coordinate count = 3*2 = 6` | `three bodies; planar motion; each body has 2 velocity coordinates` |
| [g3229](m2-g3229.md) | non-H: r7-soft-exclusion-impossible (child of parent R) | `S_{N+1} = 1-2^(-(N+1))` | `integer N>=1; S_{N+1}=S_N+2^(-(N+1)); S_N=1-2^(-N)` |
| [g3237](m2-g3237.md) | non-H: m0-confinement-bound (under parent M0) | `d_ij < S1 + a` | `d_ij = g; g < a; S1 > 0` |
| [g3278](m2-g3278.md) | H: h16-action-coordinate-identity | `(1+x)^2*(1-2x) <= 1` | `x >= 0` |
| [g3279](m2-g3279.md) | H: h16-action-coordinate-identity | `(1+x)^2*(1-2x) <= 1` | `x >= -3/2` |
| [g3295](m2-g3295.md) | H: h5-hyperbolic-max-step | `v >= (1-2*G)*M - eps` | `a>0; a<=G; G<=1/8; th>0; th<=1/8; M>0; eps>=0; stable-row form v_lin=(1-a)*M and v >= v_lin-(th*a*M+eps)` |
| [g3296](m2-g3296.md) | H: h5-hyperbolic-max-step | `v >= (1-2*G)*M - eps` | `a>0; a<=G; G<=1/8; th>0; th<=1/8; M>0; eps>=0; unstable-row form v_lin=(1+a)*M and v >= v_lin-(th*a*M+eps)` |
| [g3303](m2-g3303.md) | H: H72 | `x^2 * x = x^3 = x^(l-2)` | `x > 0, l = 5` |
| [g3304](m2-g3304.md) | H: H72 | `S^(-n) = x^(2n) = x^16` | `S > 0, x = S^(-1/2), n = 8` |
| [g3320](m2-g3320.md) | non-H: T2 | `Stage s performs at most K * s * min(n,s) * \|W_s\| steps and ends.` | `Stage s scans min(n,s) * \|W_s\| pairs; each run is cut off at s steps; fixed per-step overhead K.` |
| [g3328](m2-g3328.md) | non-H: O1 | `xx = mm/(Bq - 1)` | `Bq > 1, xx*Bq = xx + mm` |
| [g3354](m2-g3354.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `u2*s^5 = (3/4)*(s^4*q - p^2/4)` | `s > 0; u2 = (3/4)*q/s - (3/16)*p^2/s^5` |
| [g3360](m2-g3360.md) | non-H: m0-confinement-bound (under parent M0), M0 | `e <= P/g` | `e <= U; U <= P/g` |
| [g3385](m2-g3385.md) | H: H4, h42-exact-reduced-return | `(A + a_x + beta tau_v) - A = a_x + a_s tau_v` | `a_s = beta` |
| [g3389](m2-g3389.md) | H: h16-action-coordinate-identity | `t = x / p^2` | `p > 0, x = p^2 * t` |
| [g3393](m2-g3393.md) | H: h23-outer-eccentricity-drift | `\|L delta\| <= A B p^8 and p^8 <= p^5, so \|L delta\| <= A B p^5` | `0 < p <= 1; \|delta\| <= A p^4; \|L\| <= B p^4` |
| [g3408](m2-g3408.md) | H: h42-exact-reduced-return | `omega(X,w) = -(Hq wq+Hu wu+HY wY+HV wV)` | `reals Hq,Hu,HY,HV,wq,wu,wY,wV; rho>0; Xq=Hu, Xu=-Hq, XY=HV/rho, XV=-HY/rho; omega(X,w)=(Xu wq-Xq wu)+rho(XV wY-XY wV)` |
| [g3410](m2-g3410.md) | H: h43-herman-hypotheses-and-separation | `\|r+f\| <= 2` | `\|r\|<=3/2; \|f\|<=1/2` |
| [g3420](m2-g3420.md) | H: H71 under H7 | `R*V2 - 2*K = 2*R*B, where V2 = \|V\|^2.` | `R > 0, V2 = abs(V)^2, B = V2/2 - K/R.` |
| [g3421](m2-g3421.md) | H: H72 | `lambda >= 1/2 > 0` | `E <= -1/4, lambda = -2*E` |
| [g3429](m2-g3429.md) | H: h773-fifth-pole-determinant-independence | `(x*a2 + y*a1 + x*c2 - y*c1) + (x*a2 - y*a1 + x*c2 + y*c1) = 2*x*(a2 + c2)` | `none` |
| [g3441](m2-g3441.md) | non-H: B row B-28 and b4-m1-margin-a2-margin-iff-bounded-diameter row B4A2-15 | `kappa (q0-d)(Q0-d)/a0 >= kappa (delta/2)^2/a_hi` | `q0 >= d+delta/2; Q0 = 2a0-q0; a0 >= q0; a0 <= a_hi; q0 <= Q0; a0 > 0; a_hi > 0; delta > 0; kappa > 0 by the positive-mass definition` |
| [g3461](m2-g3461.md) | non-H: s1-escape-and-return-endpoint-hypotheses (parent S1, LEAF_B row S1) | `s2^2 >= s^2 - 2*smax*ds` | `ds>=0, s>=ds, s<=smax, s2>=s-ds` |
| [g3519](m2-g3519.md) | H: h23-outer-eccentricity-drift | `2 a0/(rho s) = 3 n/2` | `a0 = 3 g/(4 s); rho = g/(s^2 n); s^2 = K` |
| [g3528](m2-g3528.md) | H: h41-averaged-closeness-c8 (leaf serving H41; recorded under parent H4) | `p^31 * p^-3 = p^28 and p^28 <= 1` | `p > 0, p <= 1; n = 37, kappa = 6` |
| [g3544](m2-g3544.md) | H: H74 | `D < 0` | `D = t (I + I_inf)/(2 I^2 I_inf^2); I > 0; I_inf > 0; t < 0` |
| [g3557](m2-g3557.md) | H: h773-fifth-pole-determinant-independence | `x^2 > 0 and y^2 > 0` | `x = n^2 - l^2; y = 2*n*l; (n*l)^2 > 0; (n^2 - l^2)^2 > 0` |
| [g3558](m2-g3558.md) | H: h773-fifth-pole-determinant-independence | `(x^2 - y^2) - (x^2 - y^2) = 0` | `none` |
| [g3560](m2-g3560.md) | non-H: P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence), P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | `A >= 2*phi/3 and 2*phi/3 > phi/2` | `phi > 0, abs(Delta - A) <= phi/3, Delta >= phi` |
| [g3563](m2-g3563.md) | non-H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | `u <= B_k/(R-r).` | `u=pot-T_Y; T_Y>=0; pot<=B_k/(R-r); R>r.` |
| [g3567](m2-g3567.md) | non-H: T and T2, rows T-M08/T2-M03 | `found_at_length(s,w) iff exists j <= s with |w_j| <= s and acceptance time t_j <= s`, including finite `t_j > s` and `t_j = infinity` | `n,s >= 1; scan indices 1 <= j <= n as in T-M07; |w_j| >= 0; t_j in nonnegative integers union {infinity}` |
| [g3575](m2-g3575.md) | non-H: O, O1 | `S1*(1+(lam-1)*j) - a > B` | `S1 >= 1; lam > 1; a >= 0; S1*(lam-1)*j >= B+a` |
| [g3594](m2-g3594.md) | non-H: s2-switch-certificate-carry (under parent S2) | `(h - 1)*d/(2*V) > 0` | `V > 0, h > 1, d > 0` |
| [g3627](m2-g3627.md) | non-H: m2-frozen-reduces-to-M1 | `v - M/((v/2) X) > v/2` | `v > 0, X > 0, M > 0, v^2 X > 4 M` |
| [g3646](m2-g3646.md) | H: H4, h43-herman-normal-form | `(a + b1) - (a + b2) = b1 - b2` | `a, b1, b2 reals` |
| [g3647](m2-g3647.md) | H: h21-return-map-differentiated | `p^33/p^3/p^2/p^24 = p^4, p^37/p^3/p^2/p^24 = p^8, p^41/p^3/p^2/p^24 = p^12` | `p > 0` |
| [g3659](m2-g3659.md) | H: h42-exact-reduced-return | `P+J s_v = P-l lift_v` | `J = l; s_v = -lift_v` |
| [g3666](m2-g3666.md) | H: H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6 (note 185 section 1) | `e^2*e*e^6 = e^9 and t*t^3 = t^4` | `symbols e, t (no constraints)` |
| [g3669](m2-g3669.md) | H: h43-herman-normal-form | `(lam + (r + n + g)) - n = lam + g + r` | `lam, r, n, g reals, n an integer` |
| [g3675](m2-g3675.md) | H: h773-fifth-pole-determinant-independence | `a1 + c1 = 0` | `x^2 > 0; x*a1 - y*a2 + x*c1 + y*c2 = 0; x*a1 + y*a2 + x*c1 - y*c2 = 0` |
| [g3676](m2-g3676.md) | H: h773-fifth-pole-determinant-independence | `a1 - c1 = 0` | `y^2 > 0; x*a2 + y*a1 + x*c2 - y*c1 = 0; x*a2 - y*a1 + x*c2 + y*c1 = 0` |
| [g3677](m2-g3677.md) | H: h773-fifth-pole-determinant-independence | `A^2*(1-s)^2 - 4*J^2*s = 4*(A^2 + J^2)` | `s = -1` |
| [g3686](m2-g3686.md) | non-H: T1 | `EX(V_k) holds for every k in {B,P,O}; S+(V_k) fails for every k in {B,P,O}.` | `A = U; H1 in U and H1 notin GOOD[k] for each k in {B,P,O}.` |
| [g3707](m2-g3707.md) | non-H: s2-switch-certificate-carry (under parent S2) | `after any number of steps, m <= e - c*n` | `c > 0, start (m,n) = (e,0), each step (m,n) -> (m-c, n+1)` |
| [g3710](m2-g3710.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `m <= b*(1 + M^2/(2*L2))` | `m <= n + a^2/(3*k); n = b; a^2/(3*k) = b*M^2/(2*L2); k > 0; L2 > 0` |
| [g3711](m2-g3711.md) | non-H: s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | `m1*m2/g <= m1*m2/d0` | `g > 0, d0 > 0, g >= d0, m1 > 0, m2 > 0` |
| [g3714](m2-g3714.md) | non-H: r7-soft-exclusion-impossible (child of parent R) | `p in (Z union Q) minus Q iff (p in Z and p not in Q)` | `sets Z,Q; point p` |
| [g3721](m2-g3721.md) | non-H: m0-confinement-bound (under parent M0), M0 | `g e <= P` | `e <= P/g; g > 0` |
| [g3747](m2-g3747.md) | H: H4, h43-herman-normal-form | `4p^3/mu <= d/2, (7/2)d - d/2 = 3d, (7/2)d + d/2 = 4d` | `p > 0, mu > 0, d > 0, p^3 <= mu d/8` |
| [g3785](m2-g3785.md) | H: h77-degenerate-apsidal-cases | `L+ + L- = 2(n^2-l^2)a and L- - L+ = 4nl b` | `n, l, a, b real; L+ = (n^2-l^2)a - 2nl b; L- = (n^2-l^2)a + 2nl b` |
| [g3797](m2-g3797.md) | non-H: what_is_left_is_open (under parent D; three_bodies/general_theorem.totum.py:322-332, sorry at line 328) | `a/b = c/d if and only if a*d = b*c` | `a, b, c, d are exact rational numbers with b != 0 and d != 0` |
| [g3798](m2-g3798.md) | non-H: what_is_left_is_open (under parent D; three_bodies/general_theorem.totum.py:322-332, sorry at line 328) | `a/b <= c/d if and only if a*d <= b*c` | `a, b, c, d are exact rational numbers with b > 0 and d > 0` |
| [g3800](m2-g3800.md) | non-H: T1 | `A_1 cap A_2 subset Q_1 cap Q_2.` | `A_1 subset Q_1; A_2 subset Q_2.` |
| [g3801](m2-g3801.md) | non-H: T1 | `(Q_conf cap Q_floor) subset GOOD[B] and A_conf cap A_floor = {B0,H1} not subset GOOD[B], with H1 in that intersection.` | `GOOD[B]={B0}; A_conf={B0,H1}, Q_conf={B0}; A_floor={B0,H1,P0,O0}, Q_floor={B0,P0,O0}.` |
| [g3807](m2-g3807.md) | non-H: O, O1 | `((a/b-p/q)*b*q)^2 >= 1` | `b > 0; q > 0; (a*q-b*p)^2 >= 1` |
| [g3815](m2-g3815.md) | non-H: s1-escape-and-return-endpoint-hypotheses (parent S1, LEAF_B row S1) | `r > d` | `m>0, p>=d+m, r>=p` |
| [g3820](m2-g3820.md) | non-H: s2-switch-certificate-carry (under parent S2) | `the switch state is impossible: S2C-06 gives l < p while S2C-07 gives y >= 1` | `p > 0, l == y*p, y < t, t < 1, l >= p` |
| [g3821](m2-g3821.md) | non-H: s2-switch-certificate-carry (under parent S2) | `tau*(2*V) == (h - 1)*d` | `V > 0, tau == (h - 1)*d/(2*V)` |
| [g3854](m2-g3854.md) | non-H: b4-m1-margin-a2-margin-iff-bounded-diameter | `q + Q = 2a and q Q = a^2(1-e^2)` | `q = a(1-e); Q = a(1+e)` |
| [g3855](m2-g3855.md) | non-H: b4-m1-margin-a2-margin-iff-bounded-diameter | `min r <= q_0 + eta` | `q_K(t*) = q_0; r(t*) <= q_K(t*) + eta; min r <= r(t*); eta >= 0` |
| [g3857](m2-g3857.md) | non-H: m1o-outside-band-lyapunov | `x := m/(2e) > 0` | `e > 0, m > 0` |
| [g3858](m2-g3858.md) | non-H: m1o-outside-band-lyapunov | `sum_{n=1}^{N} eta_n >= N0 e` | `eta_1,...,eta_N >= e, e > 0, N >= N0` |
| [g3859](m2-g3859.md) | non-H: m1o-outside-band-lyapunov | `a_0 - a_N <= m` | `a_0 - a_N <= m/2, 0 <= m/2 <= m` |
| [g3888](m2-g3888.md) | H: h21-return-map-differentiated | `eta^2 + 2 t eta = 1 - q` | `rho > 0, k > 0, p > 0, rk > 0, rk^2 = k; rho^2 hh^2 + 2 rho c hh = rho^2 k/p^2 - 1; eta = p hh/rk, t = p c/(rho rk), q = p^2/(rho^2 k)` |
| [g3889](m2-g3889.md) | H: h21-return-map-differentiated | `p^7/(p^3 p) = p^3, p^7/(p^3 p^4 p/p^2) = p, p^9/(p^3 p^3) = p^3` | `p > 0` |
| [g3907](m2-g3907.md) | H: h773-fifth-pole-determinant-independence | `(4*x*y)^2 > 0` | `x^2 > 0; y^2 > 0` |
| [g3911](m2-g3911.md) | non-H: Q (child of parent D): for E<0, NOHIT(d), no positive-speed escape, exactly one of B=[limsup S<inf], O=[limsup S=inf and liminf S<inf], P=[liminf S=inf] holds; the partition is proved, the decision is open. | `S <= S1 + a.` | `S <= R_k + a; R_k = S1; a>0.` |
| [g3914](m2-g3914.md) | non-H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | `u = pot - T_Y, and in particular u <= pot.` | `E=T_total-U_total; T_total=T_pair+T_Y; U_total=U_pair+pot; E_pair=T_pair-U_pair; u=E_pair-E; T_Y>=0.` |
| [g3915](m2-g3915.md) | non-H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | `R-r <= d_i <= R+r and R-r <= d_j <= R+r.` | `q=x_j-x_i; r=\|q\|; c=(m_i x_i+m_j x_j)/M_p; Y=x_k-c; R=\|Y\|; w_i=x_i-c; w_j=x_j-c; \|w_i\|<=r; \|w_j\|<=r; r<R; d_i=\|x_i-x_k\|; d_j=\|x_j-x_k\|.` |
| [g3916](m2-g3916.md) | non-H: R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | `R>=8r; d_ik>r; d_jk>r; d_ik>=7R/8.` | `g=\|x_i-x_j\|; r=g; e>0; P>0; g e<=P; 8P/e<=S; S<=R; d_ik>=R-r; d_jk>=R-r.` |
| [g3925](m2-g3925.md) | non-H: O, O1 | `Mp > M` | `M > 0; mu > 1; Mp >= mu*M` |
| [g3942](m2-g3942.md) | non-H: r7-soft-exclusion-impossible (child of parent R) | `(Z union Q) intersected with Q is nonempty` | `sets Z,Q; Q nonempty` |
| [g3943](m2-g3943.md) | non-H: r3-grid-approximation (child under parent R, LEAF_B.md) | `\|q1 u2 - q1' u2'\| <= delta(2B + delta)` | `\|q1\|, \|u2\| <= B; \|q1 - q1'\| <= delta; \|u2 - u2'\| <= delta; delta >= 0` |
| [g3948](m2-g3948.md) | non-H: m1o-outside-band-lyapunov | `sum_{n=1}^{N} eta_n > m/2` | `sum_{n=1}^{N} eta_n >= N0 e, N0 e > m/2` |
| [g3979](m2-g3979.md) | H: h41-averaged-closeness-c8 (leaf serving H41; recorded under parent H4) | `p^(4+27) * p^-24 = p^7 and p^7 <= 1` | `p > 0, p <= 1; n = 37, kappa = 6, N = 4` |
| [g4004](m2-g4004.md) | H: H71 under H7 | `-5*h <= t_launch <= 5*h.` | `h > 0, -h <= t_launch, t_launch <= 5*h.` |
| [g4006](m2-g4006.md) | H: H74 | `1 - (A.N)^2 = T w^2/K^2` | `\|N\| = 1; T = \|N x z\|^2; w = N.z; \|z\|^2 = 2K; A.N = T/K - 1; K != 0` |
| [g2675](m2-g2675.md) | non-H: a7-section-propagation, row A7E-11 | `a+r`, `b+r`, `a*r`, `b*r`, `a/s`, `b/s` have common-positive-denominator rational representatives; every pairwise order comparison is decided | `a,b,r,s` rational with positive-denominator representations; `a <= b`; `S != 0`; pair common-denominator identities are proved, and each order branch carries its numerator sign |
| [g4014](m2-g4014.md) | H: h773-fifth-pole-determinant-independence | `a1 = 0 and c1 = 0` | `a1 + c1 = 0; a1 - c1 = 0` |
