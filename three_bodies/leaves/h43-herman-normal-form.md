# h43. The graph map in Herman's twist form

Status: **proved conditional on three estimates taken from notes 184 and
185 (R1 to R3 below)**. The conclusion is true. The accounting in the
task ("each r-derivative costs p^-3") is the wrong way round, and the
note's proof sketch is thin at the same place. Section 6 gives the
corrected count. Nothing here is machine verified except scalar steps.

## Joins made by reading (no program checks these)

Fix d > 0 small. All constants may depend on d. p tends to 0. The band
is 2d <= t <= 5d, and the graph is the one of note 184 sec 3.

* R1. In coordinates (lambda, t, z), the exact section return differs
  from the model (lambda + omega_m(t,z), t, Z_m(t,z)) by O(p^N) in C^8,
  for **every fixed N**. The model has lambda-free entries and an
  unchanged t. Source: note 184 sec 3 (first paragraph) and sec 1
  (last paragraph). Hand argument there, with the three-powers-per-
  lambda-derivative loss already paid inside N. I read it, and I do not
  re-derive it. The lift of lambda is unscaled and in turns.
* R2. p^3 omega_m(t,z) tends in C^8 to Omega0(t) = K (rho/(2t))^(3/2),
  also in z (the z-derivatives are O(p^4)). Source: note 184 sec 3
  (the sentence "Also p^3 omega tends in C^8") and note 185 sec 4
  claim (5), whose relative error O(p^4) holds through eight derivatives
  in j,z. I read both. The dependence of D(t) and I on p is absorbed
  into the limit.
* R3. The invariant graph z = h(lambda,t) satisfies
  ||h - z_*||_{C^5} <= C p^J for every fixed J, and z_* is smooth in t
  with bounded derivatives. Source: note 184 sec 3, last paragraph.
  I read it, and I did not recheck the iteration.

Textbook facts used and not proved: the implicit function theorem with
a parameter and the derivative bounds for an inverse; the Faa di Bruno
bound for the C^k norm of a composition.

Sources. Notes 183, 184, 185 of this repository, read in full for the
sections named. The golden-ratio bound is shown by hand in sec 5. The
invariant curve theorem of Herman (note 184 cites Lazzarini, Marco,
Sauzin, section 3.6) is **not used here and I did not read it**. This
leaf only produces the form to which it is to be applied.

One float run (evidence, not proof): the minimum of q|q gamma0 - a| over
q < 200000 is 0.3820, above the proved 1/4. Nothing else uses floats.

## 1. Statement

Let omega~(lambda,t) be the lifted increment of the inner mean
longitude on the graph, and tau(lambda,t) the increment of t, so the
graph map is

    G(lambda,t) = (lambda + omega~, t + tau),     lambda in R/Z.

Let gamma0 = (sqrt5 - 1)/2, n an integer, and

    r(lambda,t) = omega~(lambda,t) - n - gamma0.

For p small enough (depending on d):

1. (Twist) d r/dt = p^-3 (Omega0'(t) + o(1)), and Omega0' has one sign
   and satisfies m_d <= |Omega0'| <= M_d on the band, with
   m_d = (3/2) K (rho/2)^(3/2) (5d)^(-5/2) > 0. So |d r/dt| >= (m_d/2) p^-3.
2. (Strip) There is an integer n for which the set |r| <= 2 lies in
   3d <= t <= 4d, and (lambda,t) -> (lambda,r) is a diffeomorphism of that
   set onto the cylinder (R/Z) x [-2,2].
3. (Form) In the coordinates (lambda,r) the graph map is
   (lambda,r) -> (lambda + gamma0 + r mod 1, r + phi(lambda,r)),
   with **no correction in the first slot**, and
   ||phi||_{C^4} <= C (p^(N-3) + p^(J-3)) for all fixed N, J. With
   tau = O(p^9) in C^5 and the graph error O(p^9), this is O(p^6).
4. (Diophantine) q |q gamma0 - a| >= 1/4 for all integers q >= 1, a.

The twist coefficient is one because lambda_+ = lambda + n + gamma0 + r
is the definition of r. The only thing left to show is that phi is small.

## 2. The splitting of omega~

On the graph put W = p^3 omega~. By R1, R2, R3:

    W(lambda,t) = a(t) + b(lambda,t),
    a(t) = p^3 omega_m(t, z_*(t)),
    b = p^3 [omega_m(t,h) - omega_m(t,z_*)] + p^3 omega_e(lambda,t,h).

Here omega_e is the O(p^N) part of R1.

* ||a - Omega0||_{C^5} -> 0. By R2 and bounded z_*.
* ||b||_{C^5} <= C (p^J + p^(N+3)). The first term is the integral
  of the z-derivative of p^3 omega_m (bounded in C^6 by R2) times h - z_*
  (R3). The second is R1.
  So ||b||_{C^5} <= p^K for any fixed K, once p is small.
* tau(lambda,t) = tau_e(lambda,t,h(lambda,t)), so ||tau||_{C^5} <= C p^N.

The composition with h is C^5 only. That is why W is controlled in C^5,
and why phi is then claimed in C^4 and no better.

## 3. Part 1 and 2: twist and strip

Part 1. d r/dt = p^-3 (a' + b_t). Now a' -> Omega0' uniformly, and
b_t = O(p^K). By hand, Omega0'(t) = -(3/2) K (rho/2)^(3/2) t^(-5/2), which
is negative and decreasing in modulus, so on [2d,5d] its modulus lies
between m_d and M_d = (3/2) K (rho/2)^(3/2) (2d)^(-5/2). For p small,
|a' + b_t - Omega0'| <= m_d/4, so a' + b_t has the sign of Omega0' and
modulus at least m_d/2 (scalar step: `r_derivative_in_t_has_the_size_...`).
Put mu = m_d/2. Then |d r/dt| >= mu p^-3 on the whole band, for every lambda.

Part 2. Put t* = 7d/2. Choose n = floor(omega~(0,t*) - gamma0), so
r(0,t*) is in [0,1). For other lambda,
|omega~(lambda,t*) - omega~(0,t*)| = p^-3 |b(lambda,t*) - b(0,t*)| <= p^(K-3),
so |r(lambda,t*)| <= 11/10 for p small. By part 1, for every lambda the
map t -> r(lambda,t) is strictly monotone with slope at least mu p^-3.
At |t - t*| = delta = 4 p^3/mu, |r| rises by at least 4, so r is at least
29/10 on one side and at most -29/10 on the other (scalar step
`the_strip_edges_are_reached_inside_the_window`). Also delta <= d/2
once p^3 <= mu d/8, and then the window [t*-delta, t*+delta] lies in
[3d,4d] since t* = 7d/2 (scalar step
`the_window_of_the_strip_fits_in_the_band`). So |r| <= 2 forces
|t - t*| < delta, hence 3d < t < 4d, as stated in part 2. Fix lambda. By the intermediate
value theorem and monotonicity, r(lambda,.) is a bijection from the
window onto an interval containing [-2,2]. Since the slope is nonzero,
Psi(lambda,t) = (lambda, r) is a C^5 diffeomorphism onto the cylinder
over [-2,2], with inverse (lambda,r) -> (lambda, T(lambda,r)).
Nothing in this needs the choice of n beyond keeping the window inside
the band, so any n with the centre at least delta from both ends works.

## 4. Part 3: the form of the map

Inverse. Let 𝒯(lambda,s) be the inverse of t -> W(lambda,t). Since
W is C^5 with bounded norm and W_t >= mu, the inverse 𝒯 is C^5 with a
norm independent of p (textbook, the inverse function theorem with
parameter). Then

    T(lambda,r) = 𝒯(lambda, p^3 (r + n + gamma0)).

So d^k T / d r^k = p^(3k) (d^k 𝒯 / d s^k) for k >= 1. **Each derivative
in r gains p^3.** Thus ||T||_{C^5} <= C, and T_r = O(p^3)
(scalar step `the_inverse_in_r_gains_p_cubed_per_derivative`).

The map. Let (lambda,r) be in the strip and t = T(lambda,r), so
omega~(lambda,t) = r + n + gamma0. Then lambda_+ = lambda + omega~
= lambda + gamma0 + r mod 1, since n is an integer. Put
t_+ = t + tau(lambda,t) and r_+ = omega~(lambda_+, t_+) - n - gamma0. The
point t_+ is in the band, as tau = O(p^N) is far smaller than the
margin. Then

    phi = r_+ - r = p^-3 [W(lambda_+, t_+) - W(lambda, t)].

Split with B = W(lambda_+, T), writing tau^ = tau(lambda, T):

    phi = P1 + P2,
    P1 = p^-3 [W(lambda_+, T + tau^) - W(lambda_+, T)]
       = p^-3 tau^ Q,    Q = integral over s in [0,1] of W_t(lambda_+, T + s tau^),
    P2 = p^-3 [b(lambda_+, T) - b(lambda, T)].

In P2 the term a(T) cancels exactly, because both W have the same t
(scalar step `the_longitude_part_does_not_see_the_averaged_rate`).
That is the one place where the structure matters: the big slow part of
omega~ never enters phi.

All functions of (lambda,r) here are compositions of C^5 functions with
the map (lambda,r) -> (lambda + gamma0 + r, T(lambda,r)), whose C^5 norm
is bounded. Hence, by the chain rule bound,

    ||Q||_{C^4} <= C            (W is C^5, bounded)
    ||P1||_{C^4} <= C p^-3 ||tau||_{C^4} <= C p^(N-3)
    ||P2||_{C^4} <= C p^-3 ||b||_{C^4}  <= C p^(K-3).

Take N and K large. So ||phi||_{C^4} -> 0. With the exact exponents of the
task (tau = O(p^9) in C^4, b = O(p^9)) the bound is O(p^6)
(scalar step `the_error_budget_closes_with_o_p_nine_in_t`). This proves
part 3.

## 5. Part 4: the golden-ratio bound

Let gamma = gamma0, a root of x^2 + x - 1, with other root gamma' =
-(1 + sqrt5)/2. For integers a, q >= 1 put u = |gamma - a/q|, v = |gamma' - a/q|.

* a^2 + a q - q^2 is an integer, and it is not zero. If it were zero,
  (2a + q)^2 = 5 q^2. Take a solution with q minimal. Then 5 divides
  (2a+q)^2, so 5 divides 2a+q, so 25 divides 5 q^2, so 5 divides q, and
  then 5 divides 2a, so 5 divides a. Then (a/5, q/5) is a smaller solution.
  This is impossible.
* So u v = |a^2 + a q - q^2| / q^2 >= 1/q^2.
* If u >= 1 then q^2 u >= 1. Otherwise v <= u + |gamma - gamma'| < 1 + sqrt5
  < 4 (as sqrt5 < 3), so q^2 u >= q^2 u v / 4 >= 1/4 (scalar step
  `golden_ratio_is_badly_approximable_core_step`).

Thus q |q gamma - a| = q^2 u >= 1/4. The same holds with gamma0 mod 1.

## 6. What was wrong with the count, and the cost that is real

The task text says each r-derivative costs p^-3 from the change of
variable. That is not so for derivatives in the new coordinate:

* In the old coordinate t, the lifted shift omega~ has t-derivative of
  size p^-3. So lambda + omega~(lambda,t) loses p^-3 per t-derivative.
  This is the cost the note has in mind.
* The coordinate r is exactly this shift. In it the first slot of the
  map is lambda + gamma0 + r, with all derivatives bounded. And
  d t/ d r = O(p^3), which is a gain, as in sec 4.

The one factor p^-3 that remains is the prefactor of phi (sec 4), paid
**once**, not once per derivative. Neither count breaks the lemma if tau
and the graph error are O(p^N) for every N (R1, R3): even the pessimistic
count p^-3 per derivative, five derivatives, costs p^-15 and is paid by N
>= 18. But the pessimistic count would **fail** for a fixed tau = O(p^9)
in C^4, as p^-12 times p^9 does not tend to zero. The accurate count
needs only p^-3 times p^9.

Second caution. The note 184 contraction estimate says F - id has
derivatives O(p^9) in the scaled coordinates (lambda, T = t/p^12).
Converting to t costs p^-12 per derivative, so that bound does not
give tau small in C^4(lambda,t). R1 is what carries the proof, not that
estimate. So the lemma should cite R1 (sec 1 and 3 of note 184), not
"the t-increment O(p^9)".

## 7. Where the form stops

* phi small in C^4 is what the lemma gives. Whether it is small enough
  for Herman's theorem depends on the constant of that theorem and on
  the 1/4 of part 4. Both are read nowhere here. The constants of this
  lemma depend on d, and the theorem is to be applied for each fixed
  d, as in note 184.
* The change Psi does not preserve the area form. The invariant two-form
  of note 184 sec 4 is 2 pi p^2 dt^dlambda. Since dt = p^3 dr / W_t
  at fixed lambda, it becomes about 2 pi p^5 |Omega0'|^-1 dr^dlambda
  in (lambda,r) (an earlier draft had p^-1 |Omega0'|, which was wrong):
  a positive smooth density, but not constant. The note's use of the **intersection
  property** survives, as it is preserved by Psi. A version of the
  theorem that asks for exact symplecticity for dlambda^dr is not
  covered. This is for the H43 step that applies the theorem.
* The extended base map and the two ends of the band (note 184 sec 4,
  last sentence) are not used here.

## 8. What the program checks

`h43-herman-normal-form.totum.py` checks the scalar steps named above.
`--sorries` lists three: the inverse-function bound, the composition
bound, and the three borrowed estimates R1 to R3. These are named, and
each stands for a general statement (no case was replaced).
