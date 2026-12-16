# c3-p2-s2-l3. Parameter monotonicity of v* under an added radial push

Serves strategy S2 of core problem c3-p2 (exact equality in P2), and lemma l4 (the barrier).
Status: **reduced, with a corrected statement.** The statement as posed is wrong in sign and
ill-posed in two other places (section 1). Of the corrected statement (section 2):

- (A) H16 for the pushed field, **with the same constants** and only S0 enlarged: shown by
  a re-run of notes 15 and 16 with explicit margins (section 3). Conditional on notes 15
  and 16 themselves, which are hand proofs that need review, exactly as P2 is.
- (B) **Strict monotonicity** of eps -> v*_eps(d), with the sign of -c: shown by a direct
  comparison of two shots in the style of note 16 section 4 (section 4). This is new. It
  needs no variation equations, no averaging, and none of the p2 joins J5 to J9.
- (C) C^1 in eps with slope -(Phi(S)/v*)(1 + O(S^-2)): still conditional on one named
  sorry, C1-eps (section 6). The barrier does not need (C) (section 7).

Program: [the program](c3-p2-s2-l3-parameter-monotonicity-of-vstar.totum.py),
18 theorems, 1 resting on sorry, 9 under `given` assumptions. `--sorries` lists only
`the_bootstrap_of_p2_sections_5_and_6_carries_the_extra_parameter_eps` (C1-eps).

What is new against the previous attempt: the sorry H16-eps is gone, replaced by a hand
re-run with every numeric margin checked in exact fractions. And the barrier's real need,
strict monotonicity, now has its own proof that avoids the C^1 machinery.

## Joins by reading, and sources

- Note 15 ([15-b-excursion](../notes/15-b-excursion.md)), sections "A distance threshold"
  and "Spin loss": **read** in full. Its constants a, H, W, B and the bounds on R'' are
  re-used.
- Note 16 ([16-b-radial-graph](../notes/16-b-radial-graph.md)), sections 1 to 5:
  **read** in full. Section 9 (H16 (f), the Lipschitz bound in d): **not read**, and not
  used. Sections 6 to 8: not used.
- [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md), sections 1, 2,
  5, 6 and 7: **read.** Theorem A there is used for the pushed field. Sections 5 and 6 are
  the template for the C^1 part (C), which stays a sorry.
- Sibling [l4](c3-p2-s2-l4-relativization-barrier.md), sections 1 and 2: **read**, to
  see what the barrier needs (its axiom A3, strict monotonicity).
- No outside paper was used. No web search was needed.
- Hand joins, no program checks them:
  - (K-H) the re-run of notes 15 and 16 in section 3 lists every place where the push
    enters. The program checks each margin, not that the list is complete;
  - (K-C) the continuity step and the reading of "unresolved" in section 4 follow note 16
    sections 2 to 4 line by line, with the changes written out here;
  - (K1) the push acts on the outer Jacobi coordinate only (it depends on |Y| only);
  - (K3) the computable-inverse step of section 7 (standard).
- No float run. Units K = G(m1+m2+m3) = 1 as in note 16, unless K is written.

## 1. The statement as posed, and what is wrong with it

As posed: for the Newtonian field plus eps U, U real-analytic, O(R^-4) with its
derivatives on R >= S and "supported away from the compact phase", H16 holds uniformly for
|eps| <= eps0 with the same S0. And v*_eps(d0) is C^1 in eps with derivative >= c > 0, for
an explicit U (an outward radial tidal push).

1. **The sign is wrong.** An outward push lowers v*. Section 4 proves this without any
   smoothness: for an outward push v* is strictly *decreasing* in eps. The derivative, where
   it exists, is <= 0, never >= c > 0. The claim holds for the inward push (c < 0), or with
   eps replaced by -eps. The exactly solvable model shows the same sign (section 5).
2. **Analytic and "supported away" cannot both hold.** A real-analytic function that
   vanishes on an open set is zero. The usable form is a push that depends only on the outer
   Jacobi distance R = |Y|, so it never acts on the inner pair (K1). Take
   U(R) = c (1 + R^2)^-2. It is real-analytic on all of phase space (no new singularity at
   R = 0), equals c R^-4 (1 + O(R^-2)) for large R, and its force is 4 c rho(R) l with
   rho = R (1 + R^2)^-3 <= R^-5 (program). It does act on the outer coordinate near the
   compact phase. That is harmless when the start lies on the section R = S (section 7).
3. **"Same S0" is not what a re-run gives.** Every constant of notes 15 and 16 stays the
   same (a, H, W, B, J, C, the bounds 2 and 1/2, the thresholds 4/R and 1/R, 288, 1/1000,
   1/16). S0 grows: it must also satisfy |eps0 c| S^-3 <= 1/1024 and two energy conditions.
   S0 stays the old one only if the old S0 already met them (section 3).

"O(R^-4)" is read as the potential, as in the previous attempt. Then the force is
O(R^-5), one power weaker than the quadrupole force.

## 2. The corrected statement

Fix the masses, the compact family of note 16 and c != 0. Let U0(R) = (1 + R^2)^-2 and
U = c U0. The pushed field is Y'' = (Newton) - eps grad U(|Y|), with the inner pair
unchanged. Write Phi(S) = c U0(S), the push potential at the section.

**Theorem L3 (corrected).** Let S0' = max(S0, (1024 eps0 |c|)^(1/3), (4 f eps0 |c| / W)^(1/4)),
with S0 from notes 15 and 16 computed with a + 4B/W in place of a + 2B/W, and with W
chosen so that -E >= W for every |eps| <= eps0 (section 3.2). For S >= S0' and every d in
the family:

- **(A)** For every |eps| <= eps0, H16 (a) to (e) hold for the pushed field with the same
  constants. So v*_eps(d) exists and is unique (Theorem A of p2), and is continuous in
  (d, eps).
- **(B)** If eps2 c > eps1 c then v*_eps2(d) < v*_eps1(d). So eps -> v*_eps(d) is strictly
  decreasing for c > 0 (outward push) and strictly increasing for c < 0 (inward push).
- **(C)** (Conditional on the sorry C1-eps.) v*_eps(d) is C^1 in eps with
  dv*/deps = -(Phi(S)/v*)(1 + O(S^-2)). So |dv*/deps| >= c0 := |c| S^(-7/2)/2 for S >= S0',
  with the sign of -c.

(A) and (B) rest on notes 15 and 16 and on the hand joins K-H, K-C, K1. (C) rests in
addition on C1-eps.

## 3. Proof of (A): notes 15 and 16 re-run with the push

The push acceleration is a_p(Y) = 4 eps c rho(R) l, l = Y/R, with |a_p| <= 4|eps c| R^-5.
Its Jacobian is 4 eps c (1+R^2)^-3 (I - 6x l l^T), x = R^2/(1+R^2), of norm <= 20 |eps c|
R^-6 (program). The push is central in Y, so it is rotation invariant: the total angular
momentum is conserved, and the outer angular momentum Y x V feels no torque from it. The
total energy E (with the term f eps U(R)) is conserved. The push does not act on the inner
pair (K1). Standing condition, units K = 1:

    |eps c| S^-3 <= 1/1024   for all |eps| <= eps0.                     (P)

### 3.1 Margin M1: the bounds on R''

Note 15 gives R'' = h^2/R^3 - g/R^2 with g in [225/256, 16/9] and h^2/R <= 3/8 (from
S >= 8H^2/3). The push adds at most 4 |eps c| R^-5 <= (4 |eps c| S^-3)/R^2 <= (1/256)/R^2.
Since 3/8 - 225/256 + 1/256 = -1/2 and -16/9 - 1/256 >= -2 (program),

    -2/R^2 <= R'' <= -1/(2 R^2)

hold with the same constants. Note the upper bound uses the margin 225/256 - 7/8 = 1/256 of
note 15 exactly. That is why (P) has the constant 1/1024.

### 3.2 Margin M2: the pair stays bound

Note 15 bounds |far potential| < B/(S - a) and needs it below W/2. With the push the pair
energy is E_pair = E - kin - far - f eps U(R). Ask S >= a + 4B/W (so |far| <= W/4) and
f eps0 |c| S^-4 <= W/4 (so the push term is <= W/4). Then E_pair <= -W/2 (program), as in
note 15. The rest of that section (s^2 < n A^2/W, r < a, f h <= L + s, h <= H) is
unchanged: it uses only E_pair and the conserved total spin L.

W must satisfy 0 < W <= -E for the pushed energies too. E changes by at most
f eps0 |c| S^-4 <= W/4, so it suffices that the Newtonian W was taken with -E >= 5W/4.
Note 15 allows any 0 < W <= -E, so this costs nothing but a choice.

### 3.3 Spin loss, and note 16 section 2

Note 15 "Spin loss": the torque on the pair comes from the third body only, so
|z'| <= 7/(3 x^3) is unchanged. It also uses v' <= -1/(2x^2) and, on descent, that
v^2 - 4/x cannot rise. Both follow from 3.1. So the safety condition and its constants
stand. Note 16 section 2 then gives, unchanged: the inner state stays in a fixed compact
set, r <= a, |Y x V| <= H, the two open outcomes (strict turn, and R'^2 > 4/R on ascent),
the bound R'^2 >= 1/R on a shot that is unresolved for ever, and, on every unresolved
ascent, int ds/R^2 <= 4/sqrt S, R^(3/2) <= S^(3/2) + 3t, and the direction bound
4H/sqrt S + a/S <= 1/512. Each uses only 3.1, the spin bound and |Y x V| <= H.

### 3.4 Margin M3: the response of the pair (note 16 section 3)

Two shots from the same data, speeds differing by w0 > 0, the same eps. The only new term
in |Delta eps| is the push potential difference, |eps c| |U(R2) - U(R1)| <=
4 |eps c| m^-5 (5z/4) <= (5/1024) z/m^2 by (P). So the coefficient of z/m^2 goes from 5 to
5 + 5/1024, and

    |Delta eps| <= J [ 15 w/(4 sqrt S) + 2 w0/sqrt S + (5 + 5/1024) z/m^2 + 4 d/m^2 ].

With B, J >= 1 every coefficient of the derivative bound B^2 |Delta eps| + B d |T1| +
B |Delta T| stays below C = 64 J B^2 (program: 15/4, 45 + 5/1024, 52). So D <= z/1000
follows with the same condition sqrt S >= 20000 C.

### 3.5 Margin M4: why two speeds separate (note 16 section 4)

The new term in Delta Y'' is a_p(Y2) - a_p(Y1) (same eps on both shots), bounded on the straight segment
by 20 |eps c| int |Y_s|^-6 ds |Delta Y|. On the segment |Y_s| >= R_s (511/512) and each
end vector has |X_s| <= R_s (513/512) (note 16 section 2), with R_s >= S. So
|Y_s|^-6 <= kappa S^-3 |X_s|^-3, kappa = (512/511)^6 (513/512)^3 <= 103/100, and after
the weighted mean the term is at most 20 kappa |eps c| S^-3 beta (5z/4). The error budget
in units of beta is then

    (6/256)(5z/4) + 2D + 20 kappa (1/1024)(5z/4) <= z/16     (program),

the same z/16 as in note 16. So z'' >= 31 beta z/16, |p''| <= z''/5, and (1) of note 16
holds with the same 288. **So H16 (a) to (e) hold for the pushed field with the same
constants.** Continuity of v* in (d, eps) jointly is note 16's argument with eps as one
more datum: the two open outcomes are open in (d, eps, v) jointly by continuous dependence
on parameters, so a limit of critical shots is critical. QED (A), given K-H.

H16 (f) (note 16 section 9) is not re-derived. Nothing below uses it.

## 4. Proof of (B): a comparison of two fields at one speed

Take eps1, eps2 in [-eps0, eps0] and put lambda = 4 (eps2 - eps1) c. By symmetry (swap the
names of the two shots) assume lambda > 0: field 2 pushes outward more than field 1.
Let v1 = v*_eps1(d). Shot 1: field 1, speed v1, critical, so unresolved for ever, with
R1'^2 >= 1/R1 and hence R1^(3/2) >= S^(3/2) + (3/2) t. Shot 2: field 2, the same data
and **the same speed** v1. Claim: shot 2 escapes fast. Then v1 lies in the fast-escape set
(v*_eps2, vmax] of field 2 (Theorem A of p2, which holds for field 2 by (A)). So
v*_eps2 < v*_eps1. That is (B).

Write Delta = shot 2 minus shot 1, Delta Y = z e + p, w = z', as in note 16. Now
z = w = 0 and p = p' = 0 at t = 0. The difference of accelerations is

    Delta Y'' = [Newton difference] + eps1 (a_p(Y2) - a_p(Y1)) + lambda rho(R2) l2.

The last term is the source. Work on the common prefix on which shot 2 is unresolved, with

    w >= 0,      |p'| <= w/4.                                         (2')

**Start.** At t = 0 the two states agree, so Delta Y''(0) = lambda rho(S) e: z''(0) > 0
and p''(0) = 0. By continuity, on a short [0, delta], z'' >= lambda rho(S)/2 and
|p''| <= lambda rho(S)/10, so w >= lambda rho(S) t/2 and |p'| <= w/5. (2') holds there
with room.

**Inner response.** On (2'), z is nondecreasing, |p| <= z/4, |Delta Y| <= 5z/4,
|Delta V| <= 5w/4. The energies now differ at the start: Delta E/f = (eps2 - eps1) U(S),
since the speeds are equal. Together with the push potentials at time t, |Delta eps| gains
J times the term

    T_E = |eps2 - eps1| |c| (U0(S) - U0(R2)) = (lambda/4)(U0(S) - U0(R2)),

and the term eps1 c (U0(R2) - U0(R1)), which 3.4 already absorbs. Now
U0(S) - U0(R2(s)) = int_0^s 4 rho(R2) R2' and 0 <= R2' <= 2 S^(-1/2), so

    int_0^t T_E <= 2 lambda S^(-1/2) I(t),   I(t) = int_0^t (t - s) rho(R2(s)) ds.

The source gives z'' >= (255/256) lambda rho(R2) (below), so z >= (255/256) lambda I(t)
and int_0^t T_E <= (512/255) S^(-1/2) z(t) (program). The other terms are as in 3.4 with
w0 = 0. Integrating from equal inner data,

    D <= C (9 z + 8 D)/sqrt S + (C/64)(512/255) z/sqrt S,

and sqrt S >= 20000 C gives D <= z/1000 (program, exact). So the new energy term is
absorbed. This is the one place where the proof differs in kind from note 16: there the
initial energy gap was proportional to w0, here it is driven by the push, and it is
bounded by the same source that drives z.

**Outer difference.** By 3.5, Delta Y''/beta = 2 z e - p + err + lambda rho(R2) l2/beta
with |err| <= z/16. Since |l2 - e| <= 1/256, e.l2 >= 255/256 and the part of l2
perpendicular to e is <= 1/256. So

    z'' >= (31/16) beta z + (255/256) lambda rho(R2) > 0,
    |p''| <= (5/16) beta z + lambda rho(R2)/256 <= z''/5        (program).

Integrating, w > 0 for t > 0 and |p'| <= w/5 < w/4. This improves (2') strictly, so by
continuity (2') and all the bounds above hold on the whole common unresolved prefix (K-C).

**Shot 2 moves out faster.** R2' - R1' = l2 . Delta V + (l2 - l1) . V1. The first term is
>= (255/256 - 1/4) w. For the second, write V1 = R1' l1 + V1perp, |V1perp| <= H/R1. Then
(l2 - l1) . l1 = -|l2 - l1|^2/2, and |l2 - l1| <= min(1/128, 5z/(2 R1)). Use z <= t w
(w is increasing), t <= (2/3) R1^(3/2) (shot 1 is critical), R1' <= 2 R1^(-1/2) and
H/sqrt S <= 1/2048 (note 16 section 2). The two losses are at most (20/1536) w and
(5/3)(1/2048) w. So (program)

    R2' - R1' >= (7/10) w > 0     for t > 0 on the common prefix.

**Conclusion.** Shot 2 cannot stay unresolved for ever. If it did, both shots would be
unresolved for ever. Then for t >= 1, w(t) >= w1 := (255/256) lambda int_0^1 rho(R2) > 0
and z(t) >= w1 (t - 1), while z <= |Delta Y| <= R1 + R2 <= 2 (S^(3/2) + 3t)^(2/3). Cubing,
a cubic in t would stay below a quadratic for all t, which is false (program, at an
explicit t). So the common prefix ends at a finite time tau, when shot 2 leaves the
unresolved region. At tau, R2' >= R1' + (7/10) w > 0, so shot 2 does not turn there. It
leaves through R2'^2 > 4/R2 on ascent: a fast escape. QED (B).

What (B) does not give: a rate. It shows v*_eps2 != v*_eps1 with a sign, not
|v*_eps2 - v*_eps1| >= c0 |eps2 - eps1|. The rate needs (C), or a version of this
comparison with a speed handicap w0 < 0, which I did not close (the growing mode of the
radius then competes with the push, and (2') fails near t = 0).

## 5. The exactly solvable model

Drop the inner pair: a test particle in -K/R plus the push eps c R^-4. The energy
E = R'^2/2 + h^2/(2R^2) - K/R + eps c R^-4 is conserved (program). The parabolic orbit has
E = 0, so at R = S

    v*^2 = 2K/S - h^2/S^2 - 2 eps c S^-4,     dv*/deps = -c/(S^4 v*)   (program),

with |dv*/deps| >= |c| S^(-7/2)/sqrt(2K). The sign agrees with (B). No hypothesis is used.

## 6. Part (C): an exact identity, and what remains

Let F = R'^2 + |h|^2/R^2 - 2K/R as in p2 section 6.1. Along the critical shot F tends to 0.
F' is the power of the non-Kepler forces: the push part is 2 R' (4 eps c rho(R)), whose
integral from the section to infinity is exactly 2 eps Phi(S), Phi(S) = c U0(S) (program,
the push is a gradient of R alone). Call Theta(eps) the integral of the tidal part of F' on
the critical shot of field eps. Then, **exactly**,

    v*_eps^2 = 2K/S - |b|^2/S^2 - 2 eps Phi(S) - Theta(eps).

Theta = O(S^-3) (p2 Proposition D), which is larger than Phi ~ S^-4. So the size of Theta
says nothing. Its *variation* in eps is what matters. Part (C) is equivalent to:
Theta is C^1 in eps with |dTheta/deps| <= C S^-2 |Phi(S)|. The exponent count (program,
kept from the previous attempt): the push moves the radius by dR ~ tau^(4/3) t0^(-8/3); the
tidal power responds with an integrand of exponent -7/3; the ratio to the leading term is
t0^(-4/3) = S^-2. The same ratio holds through the slow block and through the shift of v*.

The rigorous form is the p2 bootstrap (sections 5.3, 6.2 to 6.4) with eps as one more first
variation: the sorry **C1-eps**. It is a re-run of an existing hand proof with one more
bounded forcing term, 4 c rho(R), which enters only the radius block. It is not done here.

Note the split this file makes: (B) needs only the joins of notes 15 and 16. (C) needs in
addition all of p2's J5 to J9 (averaging, weighted bootstrap, second variations).

## 7. What the barrier (l4) needs, and gets

l4 assumes (A1) H16 on a window with constants independent of eps, (A2) eps -> v*(eps)
computable, (A3) v* strictly monotone with v*(e_lo) < v0 < v*(e_hi).

- **A1** is (A) above, with the same constants and a larger S0' (section 3).
- **A2.** For rational (or computable) eps and rational v, the two open outcomes are
  witnessed in finite time when v != v*_eps (H16 (b) for field eps). Note 16 section 5's
  trisection then computes v*_eps, uniformly in a computable eps.
- **A3** is (B), with the sign of -c. Use c < 0 for an increasing v*, or flip eps. No rate is
  needed. Trisection in eps finds the unique eps* with v*_eps* = v0: at two trisection points
  at most one is eps*, the other gives v* != v0, which A2 detects. So eps* is a **computable
  real**, in general not rational (K3). A halting-encoded shift eps* + 2^-n moves v* off v0
  strictly, by (B), which is all the logical reduction needs. A rate c0 2^-n (from (C))
  would only bound how long the open search takes.
- **The start must lie on the section.** U acts on the outer coordinate everywhere,
  including near the compact phase. If the rational start x0 lies inside R < S, the data d
  at the crossing depends on eps, and d/deps [v*_eps(d(eps))] picks up
  (dv*/dd)(dd/deps), which has no sign. So take x0 on R = S, with the inner state in the
  family. Then d does not depend on eps and (B) applies directly. The barrier family stays
  real-analytic (U0 is analytic on all of phase space).
- **v0 in the range.** v*(-eps0) and v*(eps0) differ by (B), and both are computable, so a
  rational v0 strictly between them is found by a halting search.

So the barrier now needs no smoothness in eps at all. Its input from this lemma is (A) and
(B), both shown conditional on notes 15 and 16 only.

## 8. Verdict

| Claim as given | Verdict |
| --- | --- |
| derivative >= c > 0 for an outward push | **False in sign.** Outward push: v* strictly decreasing (B, proved from notes 15, 16). Inward: increasing. |
| U real-analytic and supported away from the compact phase | Ill-posed (analytic and vanishing on an open set means zero). Use U = c (1+R^2)^-2 on the outer coordinate only, start on the section. |
| H16 uniform for abs(eps) <= eps0 with the same S0 | Same **constants**, larger S0' (section 3, hand re-run, margins checked). |
| v* is C^1 in eps | Toy model: proved. Full field: conditional on C1-eps. |
| abs slope >= c0 | Toy: proved, c0 ~ abs(c) S^(-7/2). Full field: conditional on C1-eps. Not needed by l4. |

## 9. What is left

1. **C1-eps**: the p2 weighted first and second variations with eps added. Only for (C).
2. A rate for (B) without C^1: the comparison of section 4 with a speed handicap.
3. Review of notes 15 and 16 themselves, and of K-H: that section 3 lists every place the
   push enters. Everything in (A) and (B) rests on them, as P2 does.
4. H16 (f) for the pushed field (note 16 section 9, not read). Not used here.

Not run, as instructed: ruff, pytest, `general_theorem.totum.py --sorries`.
