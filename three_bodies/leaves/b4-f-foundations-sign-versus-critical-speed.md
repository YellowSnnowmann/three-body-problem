# b4-f-foundations-sign-versus-critical-speed

Serves node F1 of `LEAF_B.md`. Residual `f-foundations-r8` (the t1 sign verifier).
Kind: impossibility, with a complete proof of the positive half.
Program: `b4-f-foundations-sign-versus-critical-speed.totum.py` (16 theorems, no `sorry`).

**Status: proved-conditional, `strict_closed = false`.** Part A (the exact sign of the
total energy of a rational start is decidable) is proved in full, by hand, in section 2.
Part B (equality of the outward speed with the critical speed `v*`) is shown to be
ill-posed as stated, and the boundary of the method is fixed in sections 3 to 6. Strict
closure is **not** claimed: there are reading joins (section 8) and the dynamical object
`v*` is read from note 16, a hand proof under review.

**What is new against the previous attempt.** The previous attempt made its load-bearing
section 5 (F1 cannot supply the P2 threshold) **conditional on the quantitative note-16
estimate** `E_in <= -W/2 < 0`, and left the two-body contrast as a hand wave. This version:

1. proves the F1 no-go **from the definition of the object `v*` and the definition of
   kind P alone**, with no quantitative estimate: at a critical shot the total energy is
   `< 0` because the inner pair is bound (section 3, Lemma N), and the energy along the
   radial-speed line is strictly monotone (Lemma M);
2. turns the no-go into an exact statement about F1's *output*: the sign of `E` is `-1`
   on the whole turning set `[0, v*]`, and the exact-zero output can only fire strictly
   above `v*` (section 3, Corollary 3.3);
3. gives a precise criterion for when the method *could* decide `u = v*` (semialgebraicity
   of the critical set `Sigma`), and points the non-tautological content at the existing
   algebraic-certificate-exhaustion result `c3-p2-s2-l5` (section 4);
4. proves the two-body and pushed-Kepler contrasts as exact identities, which show the
   method is not unable in principle to test the threshold; what blocks it on the
   three-body `v*` is that no algebraic closed form for `v*` is available, and whether
   `v*` is algebraic is left open (section 5).

**Correction to the lemma as planned.** The planned reason "because `v*` is not algebraic"
is **not established** and is not used. Nothing in this repository shows `v*`
non-algebraic; the round-3 judge says the same (`CORE-c3-p2.md`, item 14: no finite order
of the ladder can show it). The no-go proved here is about the method and the data: `v*`
is defined as a limit of the flow and is not presented as an algebraic expression. Whether
`v*` is algebraic is left open.

## Joins made by reading, and sources

Read in full for this leaf:

- `t1-sign-and-equality-verifier.md` and `.totum.py`: the point of departure. Its Part A is
  the sign of `E`; its Part B is equality with `v*`; its two `sorry`s are
  `sqrt_independence_for_zero_test` and `critical_speed_equality_is_not_algebraic`. Its
  section 3 is the independence proof reproduced as section 2.3 here.
- `p2-no-algebraic-certificate.md`: N1 (no enclosure rule decides `Delta = 0`), N3, N5, and
  the open set `Z_Q`.
- `CORE-c3-p2.md`: the P2 judge, including item 14 and section 4.2.
- `c3-p2-s2-l3-parameter-monotonicity-of-vstar.md`: the outward-push monotonicity of `v*`
  and the exactly solvable pushed-Kepler model (section 5).
- `c3-p2-s2-l5-algebraic-certificate-exhaustion.md` (header and sections 0 to 4): the
  header's Theorem A, Theorem B and Corollary C say no algebraic *invariant* set carries a
  piece of `Sigma` on the GMPS channel region (quoted from GMPS 2022, not read).
- `b4-f-foundations-threshold-equality-interface.md` and `b4-f-foundations-method-logic-core.md`:
  the sibling b4 leaves for P2/P3 and for T.
- Note 16 `three_bodies/notes/16-b-radial-graph.md`, sections 1 and 2: the definition of
  `v*`; the compact inner family; "below it the outer body turns, above it escapes with
  speed to spare"; "it need not be rational".
- `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`: the F1 row, the P2 row, the index.

Named but **not read directly here**, and nothing rests on them beyond the way the files
above already use or decline them: `a1-sqrt-independence.md` (its argument is the same as
`t1` section 3, which was read); `a5-kepler-state-table.md`; `p2-equality-is-stable-manifold.md`
(its C^1 statement is used only through J7, as reported by `CORE-c3-p2` and the sibling
leaf); `B-NONH-AUDIT.md` (the residual index). Besicovitch 1940 and Mordell 1953 are named
in a1 as the classical sources of the independence theorem; section 2.3 proves it from
scratch and nothing rests on the papers. GMPS 2022 is quoted through `c3-p2-s2-l5`, not
read. Tarski-Seidenberg, Kummer theory and the Kepler facts are standard; the one field
fact used is proved inline (2.3, (a)).

Joins no program checks:

- **J1.** The Python in the program is the algorithm of sections 2 to 6. Read, not
  machine-checked.
- **J2.** The general independence theorem is the hand proof of section 2.3. The program
  checks the mechanism on concrete bases, the product identity `r_S r_T = g r_(S xor T)`,
  and the bookkeeping on grids, not the general statement.
- **J3.** `isqrt(n)` is `floor(sqrt n)` for integer `n >= 0` (Python docs).
- **J4.** The definition of the critical speed `v*` (note 16 sections 1, 2, read): for
  fixed section data there is exactly one outward speed for which `R -> infinity` and
  `R' -> 0`; below it the outer body turns, above it escapes with speed to spare. No
  program computes or compares `v*`. This is the lemma's own object, so its defining
  property is part of the statement, not an extra hypothesis.
- **J5.** The definition of kind P (Chazy's parabolic-elliptic final motion): one body
  leaves with `R -> infinity`, `R' -> 0` while the other two form a bound pair that never
  hits, and that pair converges to a bound Kepler motion. A bound Kepler pair of semimajor
  axis `A_in` has energy `-G m_1 m_2/(2 A_in) < 0`, so the limiting inner energy is `< 0`.
  This convergence — Chazy's characterisation, not the boundedness of the spin — is the
  only read the interface no-go (Lemma N) uses; the boundedness of the inner spin and of
  the outer angular momentum is proved by hand in Lemma N, and the quantitative `-W/2`
  estimate of note 16 section 2 is **not** used.
- **J6.** The outer speed vanishes on a critical shot: `R'^2 <= 4/R` and the outer angular
  momentum is bounded, so `|V|^2 = R'^2 + h^2/R^2 -> 0`. The scalar inequality is checked
  on rational data.
- **J7.** `Sigma = {u = v*}` is a C^1 hypersurface (the C^1 statement of
  `p2-equality-is-stable-manifold`, used only as reported by `CORE-c3-p2` and the sibling
  leaf), and, on the GMPS channel region, no algebraic invariant set carries it
  (`c3-p2-s2-l5`, from GMPS). Used in section 4.3; not re-proved here.

## 1. The two Parts, and what is corrected

- **Part A.** The exact sign of the total energy `E` of a rational start is decidable.
- **Part B.** Equality of the outward speed with the critical speed `v*` of note 16 is
  decidable "iff a stated algebraic identity holds".

Section 2 proves Part A in full. Section 3 proves, from the definitions of `v*` and of
kind P, that F1's output (the exact sign of `E`, and its exact zero) is constant across
the critical shot and every turning shot. Section 4 fixes when the method *could* decide
`u = v*` and points at the existing exhaustion result for the non-tautological part.
Section 5 gives the contrasts where the threshold *is* algebraic.

Two smaller corrections to the planned lemma. First, the planned lemma says "Part A rests
on two sorries". Part A rests on **one** unproved step in `t1`, the independence theorem;
the second `t1` sorry is Part B's. Second, the planned clause "`v*` is not algebraic" is
unproved and is dropped (header).

## 2. Part A: the exact sign of the total energy is decidable

### 2.1 Reduction to a square-root sum

Data: positive rational masses `m_i`, rational `G > 0`, rational positions `x_i` and
velocities `v_i`, with the `x_i` distinct (no collision). The total energy is

    E = sum_i (1/2) m_i |v_i|^2  -  G sum_{i<j} m_i m_j / r_ij.

Let `q_ij = |x_i - x_j|^2`, a positive rational, so `r_ij = sqrt(q_ij)`. Since
`1/sqrt(q) = sqrt(q)/q`,

    E = K + sum_{i<j} a_ij sqrt(q_ij),   K = sum_i (1/2) m_i |v_i|^2,
    a_ij = - G m_i m_j / q_ij.

`K` and every `a_ij` are rational. So `E = c_0 + sum_k c_k sqrt(x_k)` with rational `c_k`
and positive rational `x_k`, the rational part written as the term `x = 1`. This is the
only form the procedure needs.

### 2.2 Squarefree reduction

Every positive rational `x = n/d` equals `s m^2` with `s` the squarefree part of `n d` and
`m = k/d`, `k^2 = n d / s`. Check: `s m^2 = s k^2/d^2 = n d/d^2 = n/d`. So
`sqrt(x) = m sqrt(s)`. The number `s` is unique: if `s m^2 = s' m'^2` with `s, s'`
squarefree, then `s/s'` is a rational square, and comparing the exponent of each prime
forces `s = s'`.

### 2.3 Independence of distinct squarefree radicals (hand proof)

**Theorem 1.** Let `s_1, ..., s_N` be distinct squarefree positive integers (`1` allowed).
Then `sqrt(s_1), ..., sqrt(s_N)` are linearly independent over `Q`.

*Proof.* Let `p_1, ..., p_k` be the primes dividing some `s_i`. Each `s_i` is a product of
a subset `S_i` of these primes, and distinct `s_i` give distinct `S_i` (unique
factorisation). Write `r_S = sqrt(prod of the p_i in S)`. It is enough to show that the
`2^k` numbers `r_S`, `S` a subset of `{1..k}`, are linearly independent over `Q`; then so
is the subset `{r_{S_i}}`.

Let `K_j` be the `Q`-span of the `r_S` with `S` inside `{1..j}`. Claim `(I_j)`: the `2^j`
numbers `r_S`, `S` inside `{1..j}`, are linearly independent over `Q`.

`j = 0`: the single number `1`. Fine.

Step `j-1` to `j`, with `p = p_j`. Assume `(I_{j-1})`, and put `K' = K_{j-1}`.

(a) `K'` is a field. It is closed under products: for subsets `S, T` of `{1..j-1}`,
`r_S r_T = g r_{S xor T}` with `g = prod of the p_i in S and T` (the product of the common
primes; `r_S r_T = sqrt(prod(S) prod(T)) = sqrt(prod(S xor T) * g^2) = g r_{S xor T}`). It
contains `1`, is commutative, and has finite dimension `2^{j-1}` over `Q` by `(I_{j-1})`.
It sits in `R`, so it has no zero divisors. A finite-dimensional commutative `Q`-algebra
with no zero divisors is a field: for `a != 0` the map `x -> a x` is `Q`-linear and
injective, hence bijective, so some `x` has `a x = 1`.

(b) Sign automorphisms. For a sign vector `e` in `{+1,-1}^{j-1}` put
`chi_e(S) = product of e_i over the p_i in S`. Define `tau_e` on `K'` by
`tau_e(sum a_S r_S) = sum a_S chi_e(S) r_S`. This is well defined by `(I_{j-1})` (unique
coordinates), is `Q`-linear, and is multiplicative on the basis:
`tau_e(r_S r_T) = g chi_e(S xor T) r_{S xor T}` and
`chi_e(S) chi_e(T) = chi_e(S xor T) chi_e(S and T)^2 = chi_e(S xor T)`. So `tau_e` is a
ring map, and it is an automorphism because `tau_e tau_e` is the identity.

(c) `sqrt(p)` is not in `K'`. Suppose `x = sqrt(p) = sum a_S r_S` in `K'`. Then `x^2 = p`,
so `tau_e(x)^2 = p` for every `e`. In the field `K'` the equation `y^2 = p` has at most
two roots, and `x` is one, so `tau_e(x) = x` or `tau_e(x) = -x`. Comparing the coefficient
of `r_{S_0}`, for any `S_0` with `a_{S_0} != 0`, gives `chi_e(S_0) = +-1`, and the sign is
the same for every `S` in the support: if `tau_e(x) = x` then `chi_e(S) = 1` for all such
`S`, and if `tau_e(x) = -x` then `chi_e(S) = -1`. If two distinct subsets `S, S'` are in
the support, some prime `p_i` lies in exactly one of them; take `e` with `e_i = -1` and all
other entries `+1`; then `chi_e(S) != chi_e(S')`, contradicting the common sign. So the
support is a single subset `S_0`, and `x = a r_{S_0}` with `a` rational. Then
`p = a^2 prod(S_0)`. Write `a = u/v` in lowest terms: `u^2 prod(S_0) = p v^2`. The prime
`p` is not in `S_0` (which is inside `{1..j-1}`), so `p` does not divide `prod(S_0)`. Hence
`p | u^2`, so `p | u`, and then `p | v^2`, so `p | v`, contradicting lowest terms. So
`sqrt(p)` is not in `K'`.

(d) `(I_j)`. Suppose `sum a_S r_S = 0` over the subsets of `{1..j}`. Split the subsets into
those without `j` and those with `j`: `A + B sqrt(p) = 0` with `A, B` in `K'`. If `B != 0`
then `sqrt(p) = -A/B` is in `K'` (a field by (a)), contradicting (c). So `B = 0`, then
`A = 0`, and `(I_{j-1})` gives every coefficient zero. This proves `(I_j)`, and with it
Theorem 1. ∎

**Corollary.** For distinct squarefree positive integers `s` and rationals `C_s`, the sum
`sum C_s sqrt(s)` is zero if and only if every `C_s = 0`.

### 2.4 The decision procedure

Input: `E = sum_k c_k sqrt(x_k)`, `c_k` rational, `x_k` positive rational (the rational
part is the term `x = 1`).

1. For each `k` compute `(s_k, m_k)` by 2.2 and replace the term by `c_k m_k sqrt(s_k)`.
2. Merge equal squarefree classes: `C_s = sum of c_k m_k` over `k` with `s_k = s`.
3. If every `C_s = 0`, output `E = 0`. Otherwise go on.
4. For `b = 8, 16, 32, ...` let `t_s = isqrt(s * 4^b)`. Then `t_s <= 2^b sqrt(s) < t_s + 1`.
   Form `lo = sum_{C_s>0} C_s t_s + sum_{C_s<0} C_s (t_s+1)` and
   `hi = sum_{C_s>0} C_s (t_s+1) + sum_{C_s<0} C_s t_s`. Then `lo <= 2^b E <= hi`. If
   `lo > 0` output `+`; if `hi < 0` output `-`.

**Soundness.** Steps 1 and 2 do not change the value (2.2). Step 4 is a rigorous enclosure,
so an output sign is correct. The zero output in step 3 is correct by the Corollary.

**Completeness and termination.** If some `C_s != 0` then `E != 0` by the Corollary. The
width `hi - lo = sum |C_s|` is fixed, so the interval for `E` has width `(sum |C_s|)/2^b`,
which tends to `0`. Once it is below `|E|`, the interval misses `0`, and one of `lo > 0`,
`hi < 0` holds. So the loop halts with the sign of `E`. In particular `E = 0` is decided
exactly by coefficient vanishing, and the sign is decided when `E != 0`.

**Theorem A.** For rational `m_i`, `G`, `x_i`, `v_i` with distinct `x_i`, the sign of `E`
in `{-1, 0, +1}` is computable, by steps 1 to 4. ∎

The number of square classes is at most four. The halting bit count is about
`log2((sum |C_s|)/|E|)`, finite for each input, not uniform.

## 3. Part B, half one: F1's output is constant on the turning set

This section is proved from the definitions of `v*` (J4) and of kind P (J5) alone. It uses
no quantitative estimate of note 16.

### 3.1 Lemma M: the energy is strictly increasing in the outer radial speed

Fix the section data: inner state `y`, unit direction `e`, transverse vector `b`
perpendicular to `e`, radius `S`. A shot at this section has `Y = S e` and `V = u e + b/S`,
with outer radial speed `u >= 0`. The total energy splits as

    E(u) = E_in(y) + (f/2) |V|^2 + U_out(Y),   |V|^2 = u^2 + |b|^2/S^2,

where `f` is the outer reduced mass and `U_out(Y) = -G m3 m_i/|Y + (m_j/Mp) q| - G m3 m_j/|Y - (m_i/Mp) q|`
depends only on `Y = S e`, hence not on `u`. So

    E(u) = base + (f/2) u^2,   base = E_in(y) + (f/2)|b|^2/S^2 + U_out(S e),

and for `0 <= u_1 < u_2`,

    E(u_2) - E(u_1) = (f/2)(u_2 - u_1)(u_2 + u_1) > 0.

So `E` is strictly increasing in `u` on `[0, infinity)`. Program:
`energy_along_the_speed_line_is_strictly_increasing`. ∎

### 3.2 Lemma N: the total energy is negative at a critical shot

Let the shot be critical: `R -> infinity`, `R' -> 0`, and (kind P) the inner pair is a
bound pair that never hits.

- Use Jacobi coordinates: `q = x_1 - x_2` is the inner separation and `Y` the outer
  position, with inner and outer reduced masses `mu_in`, `mu_out`. The total angular
  momentum `L = mu_in q x q' + mu_out Y x Y'` is conserved and finite.
- The inner pair is bounded and never hits: `|q| <= a` and `|q| >= delta > 0`. The energy
  `E` is conserved and the potential is
  `-G(m_1 m_2/|q| + m_1 m_3/r_13 + m_2 m_3/r_23)`. The last two terms tend to `0` and the
  first is at least `-G m_1 m_2/delta`, so the potential is bounded below and the total
  kinetic energy `T = E - U` is bounded above. By the Jacobi decomposition of `T` the
  inner relative velocity `q'` is bounded (and so is the outer velocity `Y'`).
- Hence the inner spin `mu_in |q x q'| <= mu_in a |q'|` is bounded, and the outer angular
  momentum `h = |L - mu_in q x q'|` is bounded. (This replaces the previous assertion.)
- The outer transverse speed is `h/R -> 0`, and the radial speed is `R' -> 0`, so
  `|V|^2 = R'^2 + (h/R)^2 -> 0`.
- The two outer potential terms tend to `0`: `|Y +- ...| >= R - a -> infinity` because the
  inner pair stays inside a fixed radius `a`.
- Hence `E_out = (f/2)|V|^2 + U_out(Y) -> 0`. Energy is conserved, so `E = lim E_in`.
- The inner pair is bound (kind P), so it converges to a bound (elliptic) Kepler motion.
  A bound Kepler pair of semimajor axis `A_in` has limiting energy
  `E_in(inf) = -G m_1 m_2/(2 A_in) < 0` (J5). Since `E = lim E_in` from the previous
  bullet, `E = E_in(inf) < 0`.

Program: `the_outer_speed_vanishes_on_a_critical_shot_when_the_spin_is_bounded` checks the
kinetic step (J6). ∎

This is the correction against the previous attempt: the negativity of `E` at the critical
shot is a **definitional** consequence of kind P (bound pair), not a quantitative estimate.

### 3.3 Corollary: neither the sign nor the zero of E separates the critical shot

For `u < v*` the outer body turns (J4); the critical shot is `u = v*`. By Lemma M and
Lemma N, for every `u` in `[0, v*]`,

    E(u) <= E(v*) < 0.

So the exact sign of `E` is `-1` at the critical shot and at every turning shot: **F1's
sign output is constant on the turning set, and it cannot separate the critical shot from
any turning shot.** The exact-zero output of Theorem A fires only at a speed `u_0` with
`E(u_0) = 0`; by strict monotonicity `u_0 > v*` (if the zero is in range at all), i.e. only
in the fast-escape set, never at the critical shot. So neither the sign nor the exact zero
of `E` certifies P2. Program:
`a_negative_critical_energy_puts_the_zero_strictly_above_it` and
`an_irrational_inner_energy_still_gives_one_sign_on_the_turning_set`. ∎

**Interface.** F1 delivers strict sign decisions on `E` (and the exact zero of `E`), for
all time since `E` is conserved. It never delivers a threshold equality with `v*`. P2 must
supply a structural proof of "outward with speed tending to zero" (a stable-manifold or
trapping argument), or a proof that no rational start has it. This is the F1/P2 interface,
and it is settled by Lemma M and Lemma N.

## 4. Part B, half two: when the method could decide `u = v*`

Section 3 shows F1's *available* output cannot decide the threshold. Section 4 asks whether
the method could decide it with some other exact predicate.

### 4.1 The method and its predicates

Let `L` be the multiquadratic field over `Q` generated by square roots of positive
rationals built from the data. Every element of `L` is a rational combination of square
roots of squarefree integers (its basis monomials), so Theorem A decides every predicate
`f(D) = 0` or `f(D) > 0` with `f` in `L`. This is the method's whole power: it evaluates
elements of `L` on the exact data.

### 4.2 The criterion

At a shot the method computes a predicate `phi(x)` in `L` of the section state `x`. It
decides `u = v*` exactly when some `phi` in `L` satisfies `phi(x) <=> u(x) = v*(x)` on the
family. That is: `Sigma = {u = v*}` is a semialgebraic condition on the section data,
equivalently `v*` has an algebraic closed form over the data field. One direction is
immediate (if such a `phi` is given, Theorem A decides it). The other is the definition of
the method: it can evaluate only elements of `L` on the data. So:

**Criterion.** The exact-algebraic method decides `u = v*` on the note-16 family iff
`Sigma` is semialgebraic there (with a predicate in `L`).

### 4.3 What is known, and the precise obstruction

- `Sigma` is the local stable manifold of parabolic infinity, a C^1 hypersurface and the
  graph of `v*` (J7, from `p2-equality-is-stable-manifold`). It has empty interior.
- On the GMPS channel region, **no real algebraic invariant set carries a piece of
  `Sigma`** (J7, from `c3-p2-s2-l5`, which rests on quoted GMPS facts). This rules out the
  natural certificate class there: a conserved algebraic quantity `f` with `f = 0` iff
  `u = v*` would give such an invariant set `{f = 0}`.
- What this does **not** do: it does not by itself prove `Sigma` non-semialgebraic (a
  semialgebraic set need not be carried by an invariant algebraic set). The exact statement
  of `Sigma`'s semialgebraicity is open. `CORE-c3-p2.md` section 4.2 records it as "a
  transcendence question about one analytic function", and item 14 records that no finite
  order of the gap ladder can settle it.

So the non-tautological content of Part B is the semialgebraicity question for `Sigma`,
which the repository reduces to `c3-p2-s2-l5` and leaves open in the generic region. The
F1 interface does not need it (section 3).

### 4.4 Bracket insufficiency (unconditional)

A procedure whose verdict depends only on a finite rational bracket `v_lo < u < v_hi` with
`v_lo < v* < v_hi` cannot decide `u = v*`: the same bracket is consistent with the world
`v* = u` and with a world in which `v*` is a different point of the bracket. So no bracket,
however narrow, proves equality. This is the scalar form of note 16 section 5, "the
shooting procedure does not decide equality at an arbitrary rational input", and of N1 in
`p2-no-algebraic-certificate`. Program:
`a_negative_bracket_cannot_separate_equal_from_unequal`. ∎

This is about shape-(i) methods (validated enclosures). Shape-(ii) methods (exact
algebraic certificates) are the subject of 4.2 and 4.3.

## 5. The contrasts: the method works when the threshold is algebraic

### 5.1 Two-body Kepler

In a Kepler field of parameter `K` (the decoupled outer problem, reduced mass `f`, specific
energy `|V|^2/2 - K/S`), at radius `S` with transverse speed `b/S`, the parabolic
condition is `|V|^2 = 2K/S`, that is

    v*^2 = 2K/S - b^2/S^2,   a rational number,

so `v* = sqrt(v*^2)` is a depth-one algebraic number, and the specific energy vanishes at
the same `v`. Both the threshold and the zero-energy test are algebraic and are decided by
Theorem A. Program: `the_two_body_critical_speed_is_algebraic_and_decided`. ∎

### 5.2 A rational central push

For a test particle in `-K/R` plus a rational central push `eps c R^-4`, the energy
`E = R'^2/2 + h^2/(2R^2) - K/R + eps c R^-4` is conserved. The parabolic orbit has `E = 0`,
so at `R = S`

    v*^2 = 2K/S - h^2/S^2 - 2 eps c S^-4,   again rational.

Program: `the_pushed_kepler_threshold_is_algebraic_and_decided`. This is the toy model of
`c3-p2-s2-l3` section 5, where an outward push lowers `v*` (its derivative is
`-c/(S^4 v*)`, never zero). ∎

So the method is not unable to test equality in principle. What blocks it on the three-body
`v*` is that no algebraic closed form for `v*` is available: the obstruction is the missing
closed form, not the method's power, and whether `v*` is algebraic is left open (header).
This is why the corrected statement of the lemma is about the presentation of `v*`, not about
the method.

## 6. What this gives the tree

| Item | Result |
|---|---|
| Sign of `E`, including `E = 0`, rational data | proved (Theorem A, section 2) |
| Part A of `t1` | proved; its one sorry (independence) discharged by section 2.3 |
| `E < 0` at a critical shot | proved from the definition of kind P (Lemma N); no quantitative estimate |
| F1's sign output on the turning set | constant `-1` (Corollary 3.3) |
| F1's exact-zero output | fires only strictly above `v*`, never at the critical shot |
| Part B as stated | ill-posed (no algebraic identity is stated) |
| `u = v*` decidable by the method | iff `Sigma` is semialgebraic (Criterion 4.2); open in the generic region |
| "`v*` is not algebraic" | not established; not used |
| P2 | needs a structural proof; F1 cannot supply it (section 3) |

The residual `f-foundations-r8` is resolved as follows: Part A is proved; the F1 no-go is
proved from the definitions (section 3); and the deeper question "could the method decide
the threshold" is reduced to the semialgebraicity of `Sigma` (section 4), which the repo
reduces further to `c3-p2-s2-l5` and leaves open. The parent consequence for P2 (`r47` to
`r49`) is the interface of section 3. The P2 side itself is carried by
`p2-no-algebraic-certificate`, `p2-equality-is-stable-manifold`,
`b4-f-foundations-threshold-equality-interface` and `CORE-c3-p2`; this leaf does not
re-prove them.

## 7. Status, sorries, joins

- **Proved by hand:** section 2 (Theorem A, with Theorem 1); section 3 (Lemmas M and N,
  including the boundedness of the inner spin and of the outer angular momentum, and
  Corollary 3.3); section 4.4 (bracket insufficiency); section 5 (the two contrasts).
- **Conditional on reads:** section 3 uses the definition of `v*` (J4, note 16 sections 1,
  2) and, for the negativity of `E`, Chazy's kind-P convergence of the bound inner pair to a
  bound Kepler limit (J5). Section 4.3 uses J7 (`p2-equality-is-stable-manifold` and
  `c3-p2-s2-l5`, the latter on quoted GMPS facts).
- **Sorries:** none in the program. The general independence theorem is a hand proof
  (section 2.3), not a `sorry`.
- **Reading joins:** J1 to J7 of the header.
- **Not claimed:** that `v*` is or is not algebraic; that `Sigma` is or is not
  semialgebraic; that any rational start has a critical shot; that P2 is decidable; strict
  closure.

## 8. Checks

```sh
uv run totum three_bodies/leaves/b4-f-foundations-sign-versus-critical-speed.totum.py
uv run totum --sorries three_bodies/leaves/b4-f-foundations-sign-versus-critical-speed.totum.py
uv run ruff check three_bodies/leaves/b4-f-foundations-sign-versus-critical-speed.totum.py
uv run ruff format --check three_bodies/leaves/b4-f-foundations-sign-versus-critical-speed.totum.py
```

The first reports `ok (16 theorems)`. The second reports the same: no theorem rests on a
`sorry`. Ruff check and format pass. No float is used anywhere in the program; every number
is an `int`, a `Fraction`, or an exact radical sum.
