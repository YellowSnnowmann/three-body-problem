# r2-g4 The C^4 composition bound with an explicit C^k count

Status: **proved by hand, with two inductions that no program checks; round 2 adversarial check: sound, with fixes to constants, the norm convention and a p-small condition in sec 4**
(named `sorry` in the `.chem.py`). The statement is true, with three
small corrections of form (sec 0). It serves the two `sorry` of
`h43-herman-normal-form` and fixes the regularity count of its sec 4.

## Joins made by reading (no program checks these)

* J1. The hypotheses on W, tau, b are those of h43 sec 2 and 4: W =
  p^3 omega~ is C^5 with norm <= M (M free of p), W_t >= mu > 0, and
  ||tau||_{C^4}, ||b||_{C^4} <= p^K. They come from R1 to R3 of h43,
  that is notes 184 sec 3 and 185 sec 4. I read h43 for them. I do not
  re-derive them here, and here they are only hypotheses.
* J2. The strip facts of h43 sec 3 (for each lambda, t -> r(lambda,t) is
  monotone on a window inside the band [3d,4d] and onto an interval that
  contains [-2.9, 2.9]) are used as read. They give the domain on which
  T is defined.
* J3. The C^k norm is defined by recursion: ||f||_{C^0} = sup|f| and
  ||f||_{C^k} = sup|f| + sum_i ||d_i f||_{C^(k-1)}, sups at interior
  points. (This counts ordered derivative words; it is equivalent to the
  sum over multi-indices, within a factor n^k. The proofs below use the
  recursive one throughout.) The chain rule and the Leibniz rule are
  used pointwise. A convention, not a source. Leibniz for this norm,
  ||fg||_{C^k} <= 2^k ||f|| ||g||, follows by induction on k from
  d_i(fg) = (d_i f) g + f d_i g (checked by hand in review round 2; the
  program has only 2^4 = 16).
* J4. The two inductions of sec 2 and 3 are shown by hand below, and
  checked by no program. They are the two `sorry` of the program.

Sources. Faa di Bruno formula and the inverse function theorem with
parameters: textbook (Krantz and Parks, A Primer of Real Analytic
Functions, and the standard calculus texts). **Quoted from memory, not
read in this session, and nothing rests on them**: sec 2 and 3 prove
the two forms that are used, from the chain rule and Leibniz alone.
Float runs: none.

## 0. The statement, corrected

The statement as given is true, but three things in it need saying.

1. calT(lambda,s) is defined only for s in the image W(lambda,[2d,5d]),
   which depends on lambda. So ||calT||_{C^5} is the sup over this
   region D, at interior points. The claim "independent of p" holds for
   0 < p <= 1 and constants that may depend on M, mu, d. Nothing more
   is needed: T(lambda,r) = calT(lambda, p^3(r+n+gamma0)) is only
   evaluated where (lambda, p^3(r+n+gamma0)) lies in D, and by J2 this
   holds for |r| < 2.9, with room to spare.
2. In (a) the identity d_r^k T = p^(3k) (d_s^k calT)(...) is for the
   pure r-derivatives. The mixed ones obey the same rule:
   d_lambda^j d_r^k T = p^(3k) (d_lambda^j d_s^k calT)(...). This holds
   because the s-argument s = p^3(r+n+gamma0) does not depend on lambda.
   So the C^5 norm of T is at most the C^5 norm of calT, for p <= 1.
3. "Its needed regularity is exactly W in C^5, h in C^5, tau in C^4"
   is true as a statement about **this proof**: W in C^5 is used at one
   place (Q in C^4, sec 4), tau in C^4 is used for tau o (lambda,T).
   Necessity is not claimed and not shown. In h43, tau is C^5 anyway,
   so C^4 for tau is slack.

## 1. The composition bound (hand proof)

**Lemma A.** For each k >= 0 and dimension n there is A_k = A_k(m,n) (m variables of Psi, n of f) with

    ||f o Psi||_{C^k} <= A_k ||f||_{C^k} (1 + ||Psi||_{C^k})^k

for f in C^k on a set containing the image of Psi, Psi in C^k (vector
valued, norm = sum of component norms). Here "f in C^k" is on the open
set, and the bound is on sups.

Also, **Leibniz:** ||fg||_{C^k} <= 2^k ||f||_{C^k} ||g||_{C^k}
(program: `leibniz_count_for_a_product_in_c4`). This is
d^alpha(fg) = sum binomial * d^beta f d^(alpha-beta) g, with at most
2^|alpha| terms, each bounded.

*Proof of Lemma A.* Induction on k. For k = 0, f o Psi has the sup norm
of f on the image, so A_0 = 1. Suppose it holds for k-1, k >= 1. The
C^k norm is the sup norm plus the sum over i of ||d_i(f o Psi)||_{C^(k-1)}.
Now d_i(f o Psi) = sum_j (d_j f o Psi) d_i Psi_j. By Leibniz and the case
k-1 on d_j f in C^(k-1):

    ||d_i(f o Psi)||_{C^(k-1)}
      <= 2^(k-1) sum_j A_(k-1) ||d_j f||_{C^(k-1)} (1 + ||Psi||_{C^(k-1)})^(k-1) ||d_i Psi_j||_{C^(k-1)}.

Use ||d_j f||_{C^(k-1)} <= ||f||_{C^k}, ||d_i Psi_j||_{C^(k-1)} <=
||Psi||_{C^k} <= 1 + ||Psi||_{C^k}, and 1 + ||Psi||_{C^(k-1)} <= 1 +
||Psi||_{C^k}. Sum over i, j (n^2 terms) and add the sup norm. So
A_k = 1 + m n 2^(k-1) A_(k-1) works (m n terms (i,j)). QED.

Only f in C^k and Psi in C^k are used. No convexity of the domain is
used, because every step is pointwise.

## 2. The inverse (hand proof)

**Lemma B.** Let W in C^5(T x [2d,5d]), ||W||_{C^5} <= M, W_t >= mu > 0.
Then calT in C^5(D), with ||calT||_{C^5} <= B(M, mu, d).

*Proof.* For each lambda, t -> W is strictly increasing, so calT is
well defined on D, and Psi(lambda,s) = (lambda, calT(lambda,s)) maps D
into the band. Write u = calT. Differentiating W(lambda, u) = s:

    u_s = (1/W_t) o Psi,        u_lambda = -(W_lambda / W_t) o Psi.

(program: `inverse_first_derivative_in_s_is_one_over_wt`,
`inverse_lambda_derivative_is_bounded`; the next derivative is
`inverse_second_derivative_formula` and `..._is_bounded`: |u_ss| <=
M/mu^3.) Since u is C^1 by the usual inverse function theorem (W_t
nonzero), these formulas hold.

The functions f1 = 1/W_t and f2 = W_lambda / W_t are in C^4 on the
band, with norms bounded in terms of M and mu. Indeed W_t and W_lambda
are in C^4 with norm <= M, W_t takes values in [mu, M], and x -> 1/x
has C^4 norm at most C(mu) on [mu, M]; apply Lemma A and Leibniz.

Now induct on k, for k = 1,...,4: if ||u||_{C^k} <= B_k, then
||Psi||_{C^k} <= 1 + B_k, and f1, f2 are in C^4, so in C^k. Lemma A
gives ||u_s||_{C^k}, ||u_lambda||_{C^k} <= A_k C (2 + B_k)^k. So u is in
C^(k+1) with a norm bounded in M, mu. The start is k = 1: |u| <= 5d,
and u_s, u_lambda are bounded by 1/mu and M/mu. After k = 4 we have u in
C^5. The constant depends on M, mu and d (through |u| <= 5d), and not on p.
QED.

Loss of derivatives. Lemma A needs f in C^k and gives C^k. The step
from u in C^k to u in C^(k+1) costs one derivative of W each time: u in
C^5 needs W_t, W_lambda in C^4, that is W in C^5. This is the count
"W in C^5".

## 3. Part (a): T and its r-derivatives

T(lambda,r) = u(lambda, p^3(r+n+gamma0)). The inner map
(lambda,r) -> (lambda, p^3(r+c)) is linear in r. By the chain rule,
for k >= 1 and j >= 0,

    d_lambda^j d_r^k T = p^(3k) (d_lambda^j d_s^k u)(lambda, p^3(r+c)).

Each r-derivative brings one p^3, and the lambda-derivative brings
nothing (program: `the_s_argument_is_linear_in_r_with_slope_p_cubed`).
For 0 < p <= 1 each p^(3k), k >= 1, is at most p^3 <= 1 (program:
`r_derivatives_of_T_are_small_not_large`). So

    ||T||_{C^5} <= ||u||_{C^5} <= B,       ||d_r T||_{C^4} <= p^3 B.

The statement "||d_r T|| <= C p^3" is sharp in this form: it holds for
the r-derivative and its derivatives, and does **not** hold for
d_lambda T, which is O(1) (the slope of the level lines of W).

## 4. Part (b): composition with Phi, and the consequence

Phi(lambda,r) = (lambda + gamma0 + r, T(lambda,r)). The first component
has all first derivatives 1 and higher ones 0 (and g is periodic in
lambda, so reducing mod 1 changes nothing). The second is T, with norm
<= B and values in [2d,5d]. So ||Phi||_{C^5} <= (1 + gamma0 + 2.9) + 2 + B =: P
(sup of the lifted first slot on |r| < 2.9, its two first derivatives, and ||T|| <= B),
free of p. Lemma A, for k <= 5 and g in C^k on the band:

    ||g o Phi||_{C^k} <= A_k (1 + P)^k ||g||_{C^k}.

This is (b), with C = C(M, mu, d). The same holds for Phi0(lambda,r) =
(lambda, T(lambda,r)), with the same P. Note the constant does not
shrink: D Phi has an entry 1 in the first row. What is gained is only
in the entry d_r T, and it is not needed.

**Consequence.** With tau^ = tau o Phi0, and
Q = int_0^1 W_t(lambda_+, T + s tau^) ds, where lambda_+ is the first
slot of Phi:

* ||tau^||_{C^4} <= C p^K (Lemma A, tau in C^4).
* Q is C^4. The map Theta(lambda,r,s) = (lambda_+, T + s tau^) is C^4
  with norm <= P + 2^4 * 2 * C p^K (the factor s has norm 2), which is
  <= P + 1 for p <= p0. It has values in the band only for p <= p0(C,d,K):
  T is in [3d,4d] (J2) and |tau^| <= C p^K must be below d. So the
  consequence holds for p <= min(1, p0), not for all p <= 1. Neither C
  nor p0 depends on p. W_t is in C^4 with norm <= M.
  Lemma A in three variables gives ||W_t o Theta||_{C^4} <= C, and the
  integral over s in [0,1] does not raise the norm. So ||Q||_{C^4} <= C.
  **This is the place where W in C^5 is used.**
* b o Phi and b o Phi0 are in C^4 with norms <= C p^K (Lemma A, b in C^4).

Then phi = p^-3 tau^ Q + p^-3 (b o Phi - b o Phi0), and by Leibniz
(constant 16 at k = 4)

    ||phi||_{C^4} <= p^-3 (16 C p^K C + 2 C p^K) = C' p^(K-3).

For K >= 4 and p <= 1 this is at most C' p (program:
`the_prefactor_costs_p_to_the_minus_three_once`, which checks p^4/p^3 = p,
and with K = 9, p^6). The factor p^-3 is paid once.

## 5. What the pessimistic count would give, and why it is wrong

If each of four derivatives lost p^-3, and the prefactor also, the
loss would be p^-15 and K = 19 would be needed to reach p^4 (program:
`the_pessimistic_count_would_need_K_at_least_19`). The proof above shows
that no derivative loses p^-3: the C^k norms of T and of Phi are free of p
(sec 3, 4). Either count gives a fixed K, and the h43 conclusion
(phi small in C^4) holds with K >= 4, since R1 and R3 hold for every
fixed K.

## 6. What this changes in h43

* The two `sorry` of `h43-herman-normal-form.chem.py`
  (`inverse_function_bounds_from_bounds_on_the_function` and the chain
  rule bound) are Lemma B and Lemma A. Both are shown here by hand,
  not by program.
* The regularity needed is: omega_m in C^5 (R2 gives C^8), h in C^5
  (R3), and then W = p^3 omega~ in C^5 on the graph, tau in C^4. The
  bound M is free of p because p^3 omega_m tends to Omega0 in C^8 (R2).
  Lemma A on omega_m(t, h(lambda,t)), with ||h||_{C^5} bounded, gives it.
* Not settled here: the hypotheses (R1 to R3), and the strip facts (J2).

## 7. Joins no program checks, listed

1. R1 to R3 and the strip facts, as read in h43 (J1, J2).
2. Lemma A and Lemma B, by hand (J4). Their program form is a `sorry`.
3. The convention for the C^k norm (J3).

Run: `uv run chemlean three_bodies/leaves/r2-g4-c4-composition-bound.chem.py`
checks the scalar steps (12 theorems, 2 resting on `sorry`, the others
on their stated assumptions). `--sorries` lists the two inductions.
