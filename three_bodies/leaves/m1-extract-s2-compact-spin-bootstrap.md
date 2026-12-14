# M1-EXTRACT-S2-COMPACT-SPIN-BOOTSTRAP: mechanical micro-ledger

Scope: child leaf **s2-compact-spin-bootstrap** under parent node **S2** ("An admitted inward
crossing, or the initial compact state", `LEAF_B.md` line 108). Sources read here: the child
[`s2-compact-spin-bootstrap.md`](s2-compact-spin-bootstrap.md) and its
[`.chem.py`](s2-compact-spin-bootstrap.chem.py) in full; the parent assembly
[`b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.md`](b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.md)
(the S2 routing and its residual `NB(d,S1)`); and the directly linked completion ledger
[`b4-m2-transfers-spin-bootstrap-completion.md`](b4-m2-transfers-spin-bootstrap-completion.md) with
its `.chem.py`, which reduces the child's J1 spin-rate `sorry`. `notes/13-j-nohit.md` was **not**
read here (the child read it); nothing below rests on it. `CORE-c5-s2tail.md` was not read.

This is an extraction, not a proof and not a closure claim. It splits the child's finite-time
claim into elementary obligations, one proof step each, covers its cases, and names every excluded
piece with the reason it is ineligible. No proof program was written. No existing file was edited.
No chemlean rule was added, weakened, or proposed. No self-declared strict closure.

## Joins by reading (dropped, never assumed below)

The child's own program lists J1-J4. The completion ledger adds J-eom, J-deriv, J-norm, J-ode.
Each is a read join or external analysis and is **dropped**, listed in §4 under D1-D7. The
eligible rows are conditional scalar implications only; composing them is not mechanised (D5).
`unknown(..., above=0)` in chemlean means strictly positive, so `n,k,r,d,G,m_i,m_j,m_c > 0` in the
rows that cite it.

## 1. The exact remaining claim of the child, and its cases

The child (md §2) fixes `d > 0`, `S1 >= d`, a pair `ij` with third body `c`, and the scalars
`n = m_i m_j/(m_i+m_j)`, `k = G m_i m_j`, `r = |q|`, `s = n|q x q'|`,
`E_pair = (1/2)n|q'|^2 - k/r`; it puts

    E_cap = max(0, E + (k_ic + k_jc)/d),   sigma^2 = 2 n d (k + d E_cap),
    K_ij  = min( 2 n G m_c S1^2/d^3 , 4 n G m_c S1/d^2 ).

**Claim (section 2).** Let `I = [t0, t0+Theta]`, `Theta >= 0`. Suppose (H1) every gap `<= S1` on
`I`, (H2) every gap `>= d` at `t0`, (H3) for each of the three pairs `Theta K_ij <= s_ij(t0) -
sigma_ij`. Then the solution exists on `I`, all three gaps are `>= d` on `I`, and for every `t in I`
`s_ij(t) >= s_ij(t0) - K_ij(t-t0)` and `2 n_ij r_ij (k_ij + r_ij E_cap,ij) >= s_ij(t)^2`.

The mechanical skeleton of this claim is §2. Case coverage:

| Case of the claim | Eligible rows | Note |
| --- | --- | --- |
| Lemma T identity and its squared inequality | S2B-01, S2B-02 | norm form dropped D3 |
| Second tide bound `2 S1^2/d^3` | S2B-03 | |
| Third tide bound `4 S1/d^2`, branch `a <= b` | S2B-04 | |
| Third tide bound, branch `b <= a` | S2B-05 | both branches, every case |
| First tide bound `2 S1^3/d^4` | S2B-06, S2B-07 | needs `a+b <= 2S1` from H1 |
| Ordering of the three bounds; `min` vs the asked `K` | S2B-08, S2B-09, S2B-10 | all regimes |
| Kinetic split per axis, pair part `<=` whole | S2B-11, S2B-12 | three-axis sum dropped D2 |
| Lagrange identity, `s^2 <= 2 n r^2 T_pair` core | S2B-13, S2B-14 | vector reading dropped D2 |
| Energy cap; both signs of `E + (k_a+k_b)/d` | S2B-15, S2B-16 | `E_cap = max(0, .)` is an antecedent |
| Size from the spin: `s^2 <= phi(r)` | S2B-17 | |
| Floor from the threshold, weak `r >= d` / strict `r > d` | S2B-18, S2B-19 | both end conditions |
| Chain, interior `t < Theta` / endpoint `t = Theta` | S2B-20, S2B-21 | |
| Threshold dominates the old `2 n d k` | S2B-22 | |
| Spin rate, algebraic core (J1 reduction) | S2B-23 to S2B-26 | calculus dropped D1 |
| Every pair `ij`; all three pairs at once | label-symmetric rows | relabelling/assembly dropped D5 |
| Solution exists on all `I`; a real orbit realizes H1-H3 | — | D4, D6 |
| Infinite compact tail; iteration past `Theta*` | — | D11, out of scope |

## 2. Eligible obligations

Each row is one self-contained implication over the reals, with every hypothesis an explicit
antecedent. "Step" is the single proof step, with the existing checked theorem that supplies it.
All inequalities are over the reals; `abs(.)` is absolute value.

### 2.1 Lemma T (squared form)

| id | hypotheses | conclusion | one proof step |
| --- | --- | --- | --- |
| S2B-01 | `A>=0`, `B>=0`, `c2>=0`. | `A^4+B^4 - A*B*(A^2+B^2-c2) = (A-B)^2*(A^2+A*B+B^2) + A*B*c2`. | Expand both sides and collect equal monomials. Checked by `lemma_t_squared` (identity). |
| S2B-02 | `A>=0`, `B>=0`, `c2>=0`, `c2 >= (A-B)^2`. | `A^4+B^4 - A*B*(A^2+B^2-c2) <= c2*(A+B)^2`. | Substitute S2B-01; `(A-B)^2(A^2+AB+B^2) <= c2(A^2+AB+B^2)` since `c2 >= (A-B)^2` and `A^2+AB+B^2 >= 0`; then `c2(A^2+AB+B^2)+AB c2 = c2(A+B)^2`. Checked by `lemma_t_squared`. |

### 2.2 The three tide bounds

| id | hypotheses | conclusion | one proof step |
| --- | --- | --- | --- |
| S2B-03 | `a>0`, `b>0`, `d>0`, `a>=d`, `b>=d`. | `2*a^2*b^2 >= d^3*(a+b)`. | `a*b^2 >= d^3` gives `a^2 b^2 >= d^3 a`; `a^2*b >= d^3` gives `a^2 b^2 >= d^3 b`; add. Checked by `the_sum_over_squares_is_below_two_over_d_cubed`. |
| S2B-04 | `a>0`, `b>0`, `d>0`, `S1>0`, `r>0`; `a>=d`, `b>=d`, `r<=a+b`, `r<=S1`, `a<=b`. | `r^2*(a+b)*d^2 <= 4*S1*a^2*b^2`. | `a+b<=2b` so `r<=2b`; `r^2 <= (2b)(S1)`; then `r^2(a+b)d^2 <= 4b^2 S1 d^2 <= 4 S1 a^2 b^2` using `a^2>=d^2`. Checked by `the_tide_bound_with_the_size_cap` (branch `a<=b`). |
| S2B-05 | `a>0`, `b>0`, `d>0`, `S1>0`, `r>0`; `a>=d`, `b>=d`, `r<=a+b`, `r<=S1`, `b<=a`. | `r^2*(a+b)*d^2 <= 4*S1*a^2*b^2`. | Symmetric: `a+b<=2a`, `r<=2a`, `r^2<=2a S1`, so `r^2(a+b)d^2 <= 4a^2 S1 d^2 <= 4 S1 a^2 b^2` using `b^2>=d^2`. Checked by `the_tide_bound_with_the_size_cap` (branch `b<=a`). |
| S2B-06 | `a<=S1`, `b<=S1`, `S1>=0`. | `a+b <= 2*S1`. | Add the two inequalities `a<=S1`, `b<=S1`. This is H1 (each gap `<= S1`) giving `a+b<=2S1`. `show`. |
| S2B-07 | `a>0`, `b>0`, `d>0`, `S1>0`, `r>0`; `a>=d`, `b>=d`, `r<=S1`, `a+b<=2*S1`. | `r^2*(a+b)*d^4 <= 2*S1^3*a^2*b^2`. | `r^2<=S1^2`, `a+b<=2S1`, so `r^2(a+b)<=2S1^3`; `a^2 b^2>=d^4`, so `r^2(a+b)d^4 <= 2S1^3 d^4 <= 2S1^3 a^2 b^2`. Checked by `the_suggested_k_is_weaker_than_the_sharp_ones`. |
| S2B-08 | `S1>0`, `d>0`, `S1>=d`. | `2*S1^2/d^3 <= 2*S1^3/d^4`. | Multiply by `d^4>0`: equivalent to `2 S1^2 d <= 2 S1^3`, i.e. `d <= S1`. `show`. |
| S2B-09 | `S1>0`, `d>0`, `S1>=2*d`. | `4*S1/d^2 <= 2*S1^2/d^3`. | Multiply by `d^3>0`: equivalent to `4 S1 d <= 2 S1^2`, i.e. `2d <= S1`. `show`. |
| S2B-10 | `n>0`,`G>0`,`m>0`,`S1>0`,`d>0`, `S1>=d`; `k2=2*n*G*m*S1^2/d^3`, `k4=4*n*G*m*S1/d^2`, `k0=2*n*G*m*S1^3/d^4`, `K=min(k2,k4)`. | `K <= k0`. | `K<=k2` (a minimum is at most each entry) and `k2<=k0` by S2B-08; transitivity. `show`. |

### 2.3 Kinetic split and Lagrange identity

| id | hypotheses | conclusion | one proof step |
| --- | --- | --- | --- |
| S2B-11 | `m1,m2,m3>0`, `v1,v2,v3` real; `M=m1+m2+m3`, `vc=(m1 v1+m2 v2+m3 v3)/M`, `w=v3-(m1 v1+m2 v2)/(m1+m2)`, `n12=m1*m2/(m1+m2)`, `mu3=(m1+m2)*m3/M`. | `m1*v1^2+m2*v2^2+m3*v3^2 = M*vc^2 + n12*(v1-v2)^2 + mu3*w^2`. | Expand and collect; clear the positive denominators `M`, `m1+m2`. Checked by `the_pair_kinetic_energy_is_part_of_the_whole`. |
| S2B-12 | `T = T_pair + Q + R`, `Q>=0`, `R>=0`. | `T_pair <= T`. | `T - T_pair = Q + R >= 0`. `show` (the drop of the two nonnegative terms in S2B-11). |
| S2B-13 | `q1,q2,v1,v2` real. | `(q1*v2-q2*v1)^2 + (q1*v1+q2*v2)^2 = (q1^2+q2^2)*(v1^2+v2^2)`. | Expand and collect. Checked by `lagrange_identity_in_the_plane`. |
| S2B-14 | `q1,q2,v1,v2` real; `cross=q1*v2-q2*v1`, `dot=q1*v1+q2*v2`. | `cross^2 <= (q1^2+q2^2)*(v1^2+v2^2)`. | `cross^2 = (q1^2+q2^2)(v1^2+v2^2) - dot^2 <= (q1^2+q2^2)(v1^2+v2^2)` since `dot^2>=0`. S2B-13 plus one order step. |

### 2.4 Energy cap

| id | hypotheses | conclusion | one proof step |
| --- | --- | --- | --- |
| S2B-15 | `d>0`, `ka>=0`, `kb>=0`, `ua>=0`, `ub>=0`; `t_pair<=t_all`, `t_all = E + kij*uij + ka*ua + kb*ub`, `ua*d<=1`, `ub*d<=1`. | `t_pair - kij*uij <= E + (ka+kb)/d`. | `ka*ua <= ka/d`, `kb*ub <= kb/d`; subtract `kij*uij` from `t_all` and add. Checked by `the_pair_energy_has_a_cap_inside_the_compact_region`. |
| S2B-16 | `Ep <= E + (ka+kb)/d`, `E + (ka+kb)/d <= Ecap`, `Ecap >= 0`. | `Ep <= Ecap`. | Transitivity of `<=`. This records both signs of `E+(ka+kb)/d`: if it is `<=0` then `Ecap=0>=Ep`; if `>=0` the first chain applies. `show`. |

### 2.5 Size from the spin, and the floor

| id | hypotheses | conclusion | one proof step |
| --- | --- | --- | --- |
| S2B-17 | `n>0`, `k>0`, `r>0`, `Ecap>=0`; `s^2 <= 2*n*r^2*T_pair`, `T_pair = Ep + k/r`, `Ep <= Ecap`. | `s^2 <= 2*n*r*(k + r*Ecap)`. | Substitute `T_pair`; `s^2 <= 2n r^2(Ep+k/r) = 2n r^2 Ep + 2n k r <= 2n r^2 Ecap + 2n k r` using `Ep<=Ecap`, `r>0`. `show`. |
| S2B-18 | `n>0`, `k>0`, `r>0`, `d>0`, `Ecap>=0`; `s^2 <= 2*n*r*(k+r*Ecap)`, `s^2 >= 2*n*d*(k+d*Ecap)`. | `r >= d`. | `phi(x)=2n x(k+x Ecap)` is strictly increasing on `x>0` because `k+2x Ecap>0` (as `k>0`); `r<d` would give `phi(r)<phi(d)<=s^2<=phi(r)`, contradiction. Checked by `a_spin_above_the_threshold_keeps_the_pair_apart` (weak). |
| S2B-19 | as S2B-18, but `s^2 > 2*n*d*(k+d*Ecap)`. | `r > d`. | Same strict monotonicity; `r<=d` gives `phi(r)<=phi(d)<s^2<=phi(r)`, contradiction. Checked by `a_spin_above_the_threshold_keeps_the_pair_apart` (strong). |

### 2.6 The chain and the threshold

| id | hypotheses | conclusion | one proof step |
| --- | --- | --- | --- |
| S2B-20 | `K>0`, `Theta>=0`, `0<=t<=Theta`, `sig>=0`, `s0-K*Theta>=sig`, `s>=s0-K*t`. | `s >= sig` and `s^2 >= sig^2`. | `s >= s0-K*t >= s0-K*Theta >= sig`; square preserves order on `>=0`. Checked by `the_spin_chain_closes` (weak). |
| S2B-21 | `K>0`, `Theta>=0`, `0<=t<Theta`, `sig>=0`, `s0-K*Theta>=sig`, `s>=s0-K*t`. | `s > sig` and `s^2 > sig^2`. | `s >= s0-K*t > s0-K*Theta >= sig`; square strict on `>=0`. Checked by `the_spin_chain_closes` (strong). |
| S2B-22 | `n>=0`, `d>=0`, `k>=0`, `Ecap>=0`, `sig^2 = 2*n*d*(k+d*Ecap)`. | `sig^2 >= 2*n*d*k`. | `d*Ecap >= 0`, so `2nd(k+d*Ecap) = 2ndk + 2n d^2 Ecap >= 2ndk`. Checked by `the_threshold_is_the_square_of_sigma`. |

### 2.7 The algebraic core of the spin rate (J1 reduction)

These four rows are supplied by the completion ledger (its V1-V4). They discharge the **algebraic**
part of the child's J1; the calculus part stays dropped (D1). They are not in the child's own
program, which holds J1 as a bare `sorry`.

| id | hypotheses | conclusion | one proof step |
| --- | --- | --- | --- |
| S2B-23 | `q` a real 3-vector. | `q x q = 0` componentwise. | Componentwise `q2 q3 - q3 q2 = 0`, etc. Checked by `V1_cross_of_a_vector_with_itself_is_zero`. |
| S2B-24 | `q,u,v` real 3-vectors; `al,be` real. | `q x (al*u+be*v) = al*(q x u) + be*(q x v)` componentwise. | Componentwise expand and collect. Checked by `V2_cross_is_bilinear`. |
| S2B-25 | `q` a real 3-vector; `lam` real; `g = lam*q`. | `q x g = 0` componentwise. | Substitute `g=lam*q`; `q x (lam q)=lam (q x q)=0` by S2B-23. Checked by `V3_a_pull_parallel_to_the_radius_has_no_torque`. |
| S2B-26 | `G,mi,mj,mc>0`; `q,a,b` real 3-vectors; `lamq,lama,lamb>0`; `gq=lamq*q`, `ga=lama*a`, `gb=lamb*b`; `acc=-G*(mi+mj)*gq + G*mc*(ga-gb)`. | `q x acc = G*mc*(q x ga - q x gb)` componentwise. | `gq` is parallel to `q`, so S2B-25 kills the pair term; distribute `q x` by S2B-24. Checked by `V4_the_spin_rate_identity_exact_vectors`. |

## 3. Why these are eligible

Every row is a polynomial identity in finitely many scalars (S2B-01, S2B-11, S2B-13, S2B-23,
S2B-24, S2B-25, S2B-26) or a scalar order / sign / quotient step with explicit rational or real
antecedents (S2B-02 to S2B-10, S2B-12, S2B-14 to S2B-22). Each uses only exact expansion and
substitution (`show`), order on the reals with explicit sign hypotheses, one finite case split
(S2B-04/05), or exact rational arithmetic. No row needs A06 (an integral or FTC), A15 (symbolic
trigonometry), wave-integral composition, a cited mathematical source, an unproved read-only join,
external analysis, or numerical evidence. Physical ingredients enter only as explicit scalar
antecedents: `d`, `S1`, the gap bounds `a,b>=d`, `r<=a+b`, `r<=S1`, the energy cap, and the spin
thresholds. Supplying the orbit-level versions of those antecedents is exactly what the dropped
pieces would do; none is asserted here.

## 4. Dropped pieces, and why each is ineligible

| id | piece | ineligibility |
| --- | --- | --- |
| D1 | **J1 calculus**: the product rule `d/dt(q x q') = q x q''` (as `q' x q' = 0`) and the reverse triangle `abs(d abs(v)/dt) <= abs(v')`; hence `abs(d s_ij/dt) <= G m_c abs(q) abs(g(a)-g(b))` and the rate `K_ij`. | external analysis: chemlean has no rule for a derivative or a norm inequality (named `sorry` V5 in the completion ledger, J1 in the child). Only the algebraic core is kept, as S2B-23 to S2B-26. |
| D2 | **J2 vector reading**: that the scalar componentwise identities are about the physical 3-vectors `q, q'`, that the three axes add, that `abs(q x v)^2 <= abs(q)^2 abs(v)^2` in space, and that `s = n abs(q x q')`, `E_pair = (1/2)n abs(q')^2 - k/r` are the named quantities. | unproved read-only join and instantiation. Only the scalar identities S2B-11, S2B-13, S2B-14 are eligible. |
| D3 | **Lemma T norm form**: `A = abs(x)`, `B = abs(y)`, `c = abs(x-y)`, `2 x.y = A^2+B^2-c^2`, `A^4 B^4 abs(g(x)-g(y))^2 = (the S2B-01 lhs)`, and the passage to `abs(g(x)-g(y)) <= c(A+B)/(A^2 B^2)` by a square root. | unproved read-only join (the identification) plus external analysis (square root). Only the squared algebra S2B-01, S2B-02 is eligible. |
| D4 | **J3 continuation**: `A_t = {t : all gaps >= d on [t0,t] and the solution exists}` is nonempty, closed and open in `I`, so `A_t = I`; the solution extends while gaps stay `>= d`. | external analysis (continuity of the flow, local existence, blow-up criterion, limits). Named `sorry`, `the_set_of_good_times_is_open_and_closed`; no chemlean rule for it. |
| D5 | **J4 assembly and instantiation**: "the unknowns of one theorem stand for the same quantity in the next", the planar-to-space step, the Lemma T-to-tide-bound step, that `the_whole_chain_for_all_three_pairs` is only a conjunction, and that the pieces compose into the section-2 theorem for all three pairs at once. | unproved read-only join. It is why the eligible rows form a conditional skeleton, not an assembled proof. |
| D6 | **The orbit-level hypotheses H1, H2, H3 and "the solution exists on `I`"**: that a real Newtonian orbit has every gap `<= S1` on `I`, every gap `>= d` at `t0`, and that `s_ij(t0)` is that orbit's spin. | external analysis / physical realization, not a scalar implication. The scalar consequences are kept as explicit antecedents; establishing them is the parent node's job. |
| D7 | **J-eom**: Newton's relative equation `q'' = -G(m_i+m_j) g(q) + G m_c (g(a)-g(b))`, with the pulls `g(x)=x/abs(x)^3`. | unproved read-only join (the equations of motion). S2B-26 takes it as an explicit antecedent. |
| D8 | **Definitions `E_cap = max(0, E+(k_ic+k_jc)/d)`, `sigma^2 = 2nd(k+d E_cap)`, `K_ij = min(...)`, `Theta* = min_ij (s_ij(t0)-sigma_ij)/K_ij`.** | semantic instantiation, not proof steps. The `max` property enters only as the antecedent of S2B-16; the `min` as S2B-10; `sigma^2 >= 2ndk` is S2B-22. |
| D9 | **Numerical evidence**: the rational instance (`E_cap=19`, `sigma^2=29/100`, `K = 800, 16000, 640000`, the check `(1-Theta K)^2 >= sigma^2` at `Theta=1/2000`), the 400,000 random triples of md lines 35-37, and the completion ledger's exact instances. | a float run is a guess, and an exact sample is not a general implication. Ineligible as proof. |
| D10 | **The md §1 corrections narrative** ("the old threshold `sqrt(2 n k d)` is wrong in the compact region", "the extra margin `d' > d` is not needed", "`E < 0` is not used"). | explanatory prose and a numerical comparison, not obligations. The only checkable residue, `sigma^2 >= 2 n d k`, is S2B-22. |
| D11 | **The md §6 H1-replacement** (`diam(t) <= D0 + v(t-t0)`, `v = max_ij sqrt(2(E+K_tot/d)/n_ij)`) and the infinite compact tail / iteration past `Theta*` (`s2-compact` §5, §7 items 3-4; the `NB(d,S1)` residual and `rho < 1` cancellation of the completion ledger). | external analysis (a hand growth/continuation argument) and out of scope: this child gives only a finite `Theta*`. Belongs to S2(b) / `CORE-c5-s2tail`. |
| D12 | **"Each of the three bound theorems is re-proved by the program" as one obligation**, and the section-3 statement "the third bound is better when `S1>=2d`, the first is never the best". | whole-theorem statements, ineligible as single obligations; they are decomposed into S2B-03 to S2B-10. The comparisons are kept as S2B-08, S2B-09. |

## 5. What the extraction establishes, and what it does not

The eligible rows S2B-01 to S2B-26 are the complete mechanical skeleton of the child that current
chemlean can check: Lemma T's squared algebra, the three tide bounds and their ordering, the
per-axis kinetic identity and the planar Lagrange identity, the energy cap, the size-from-spin and
floor-from-spin inequalities, the chain and threshold arithmetic, and the algebraic core of the
spin rate. They do **not** prove the child. Every row that would turn a mechanical antecedent into
the physical conclusion is dropped: the calculus of the spin rate (D1), the vector reading (D2),
Lemma T's norm form (D3), the continuation (D4), the assembly (D5), the orbit-level hypotheses
(D6), the equations of motion (D7), and the infinite tail (D11). The child stays
**proved-conditional**, with J1 reduced to D1 and J3 = D4 still open. Under the strict closure
rule it does not close, and this extraction makes no closure claim, adds no `sorry`, and edits no
existing file.
