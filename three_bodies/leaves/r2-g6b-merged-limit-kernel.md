# R2 G6b: the kernel at the merged limit and the "second-order resonance"

Leaf `r2-g6b-merged-limit-kernel` (serves G6b-apsidal / A' for nl -> 0, kind new-math).
Program: [r2-g6b-merged-limit-kernel.totum.py](r2-g6b-merged-limit-kernel.totum.py)
(10 theorems, two named `sorry`; polynomial identities only).

**Status: reduced.** The claim as worded in h77 A' is partly false and partly ill-posed.
Corrected statements are proved by hand below (sec 2, 3, 4). The question "is the
resonance real" gets a clean answer for the seven-function tie: **no resonance**. What is
left open is a statement about the orbit (the right-hand side r), and it is sharper than
before (sec 6).

## Joins made by reading, and sources

1. Note 187 sec 2: G = A(1-u^2)+2Ju, F = C(1-u^2)-2Du, AD+JC = -nl/2. **Read**, taken as given.
2. Leaf `r2-g6b-near-coincident-minor` (my own earlier leaf, **read in full**): the seven
   functions, rank 7 of M0, the pole argument, conditioning. I use its results; its
   sympy computation at t^2 = -1 is still a sorry here (listed).
3. h77 sec 3 (hand sketch): **read** (the A' paragraph). The words "formal tie at the first
   nonzero order" are not defined in h77. I read them as: a relation M(nl) c = r, where r is
   the part of the tie that is not one of the seven functions. This reading is a join.
4. Note 130 sec 2: I **read** the lines 60-130 of the note in this repo (the statement
   that the scalars are multiples of (e.g_sigma)^p E_sigma^a, independent of j, and that the
   functions are B_a, A_a built from R^(2a-1)/G_sigma^a and R^(2a-2)/G_sigma^a). I did **not**
   re-derive them (sorry in the program). The previous skim claim "not read" is replaced by
   this: read, not rechecked. Nothing rests on its truth beyond sec 5.
5. Notes 129 and 128 behind it: not read.

## 0. The setting, normalised

Put Gh = G/A and Fh = F/C. Both equal 1 at u = 0. From A F - C G = nl u (program):

    Fh = Gh + delta u,     delta = nl/(A C).

At nl = 0 the two normalised quadratics are **equal**, not just proportional. Take the
functions phi^a_G = R^(2a-2)/Gh^a, phi^a_F = R^(2a-2)/Fh^a, a = 1,2,3, and 1/R^3,
R = 1+u^2. (This is the list of the earlier leaf, rescaled by constants A^a, C^a. The
rank and the minors are not changed by column scaling.)

A tie is a relation, for scalars c = (c_G^a, c_F^a, gamma),

    sum_a c_G^a phi^a_G + c_F^a phi^a_F + gamma/R^3  =  const + r(u),     (T)

where r(u) is whatever the tie carries beyond the seven functions (its Taylor row
vector, after the constant is killed, is the right side of M c = r). In the plus/minus
language, c_+ = c_G^a and c_- = c_F^a, the scalars attached to the two signs.

## 1. The kernel of M(0)

At nl = 0 phi^a_F = phi^a_G. By the rank-7 result of the earlier leaf (pole argument,
t^2 != -1), the four functions phi^1_G, phi^2_G, phi^3_G, 1/R^3 are independent mod
constants. Hence

    ker M(0) = { c : gamma = 0, c_G^a + c_F^a = 0 (a = 1,2,3) },   dim 3.

**Result 1.** In the normalised basis the leading cancellation is exactly c_- = -c_+,
with no a-dependent factor. In the **unnormalised** basis (phi_F = R^(2a-2)/F^a) it is
c_F^a = -kappa^a c_G^a with kappa = C/A, which is -1 only if A = C (program
`unnormalised_kernel_relation_carries_kappa_to_the_a`). On the real family g_- is the
conjugate of g_+, so kappa = conj(A)/A has modulus 1, and kappa = 1 only if A is real.
So h77's "c_- = -c_+" is correct only for the normalised scalars. The kernel is a plane
of dimension 3, not a line, and it contains three independent scalars, one per a.

## 2. The change of coordinates

Put psi_a = phi^a_F - phi^a_G. With E = Gh + delta u the program gives
E^a - Gh^a = delta u S_a, S_1 = 1, S_2 = E+Gh, S_3 = E^2+E Gh+Gh^2. Hence

    psi_a = -delta u R^(2a-2) S_a / (Gh^a E^a) = -a delta g_a (1 + O(delta)),
    g_a = u R^(2a-2) / Gh^(a+1).

(The coefficient of u^k is a polynomial in delta, so the O(delta) term is an exact finite
polynomial in each Taylor coefficient.) Rewrite (T) as

    sum_a s_a phi^a_G + sum_a c_F^a psi_a + gamma/R^3 = const + r,   s_a = c_G^a + c_F^a.

With the unit-lower-triangular change c -> d = (s_a, delta c_F^a, gamma), (T) is

    M~(delta) d = r,      M~ = [ phi_G^a | psi_a / delta | 1/R^3 ] -> M0 = [phi_G^a | -a g_a | 1/R^3].

Here M~ is polynomial in delta, M0 has rank 7 for all t (hand for t^2 != -1; sympy for the
rest, program sorry), so for |delta| <= delta0 the pseudo-inverse of M~ is bounded
(Lipschitz in delta, bounds as in sec 6 of the earlier leaf). Then

    s_a = (M~^+ r)_G,a = O(|r|),      c_F^a = (M~^+ r)_psi,a / delta = O(|r| / |delta|).

**Result 2 (exact linear algebra, a corrected form of A').**
(i) c_G^a + c_F^a = s_a, bounded by |r| times a constant, with no loss in nl.
(ii) c_F^a and c_G^a individually can be as large as |r|/|nl|, and not larger.
(iii) c_- = -c_+ (1+O(nl)) holds **iff** s_a = O(delta) c_F^a, i.e. iff
d_G,a / d_psi,a = O(1) where d = M~^+ r. Program: `sum_over_cF_is_delta_times_ratio_of_coordinates`.

Part (iii) is not automatic: take r = phi^1_G, whose M~-coordinates are d = e_1 (G part
only). Then c_F = 0, c_G = 1, c_+ + c_- = 1 and c_- is not -c_+ at all. So as stated in h77
A' the relation c_- = -c_+(1+O(nl)) is **false for a general r** and the phrase "O(nl)
term not freely chosen" has no content without a hypothesis on r. The true statement is
(i) and (ii). "c_+ + c_- = nl e_1 + O(nl^2)" is the special case d_G = delta e_1 with
delta-independent e_1; it holds iff the G-coordinates of r are of order delta times the
psi-coordinates, and is a condition on r, not a consequence of the merged kernel.

## 3. Is there a "second-order resonance"?

The h77 worry: the surviving combination of merged poles, of size nl c_+, has a next scalar
that is not controlled. Here is what the surviving combination is. It is psi_a/delta, and

    psi_a / delta -> -a g_a = -a u R^(2a-2) / Gh^(a+1).

This has a pole of order **a+1** at each zero of Gh, one **higher** than phi^a_G. It is
not a function with a lower pole. The intuition: two poles at distance of order nl differ,
after dividing by nl, by a derivative in the position of the pole, and a derivative of
(z - z0)^-a is (z - z0)^-(a+1). The hope in the task ("the combination is itself a new
function with a lower pole") is therefore the wrong way round, and the question
of "the first order at which the nl-weighted combination is hit by an independent function"
has the answer: **at first order**, immediately, because g_a is independent of the seven
columns of M0 in the following sense.

**Result 3 (hand proof, any P).** Let f_a = R^(2a-2)/Gh^a, g_a = u R^(2a-2)/Gh^(a+1)
(a = 1..P), and 1/R^3. If t^2 != -1 (the two zeros z1, z2 are simple, z1 z2 = -1, not +-i),
these 2P+1 functions are independent mod constants. Proof by the pole table (program
`pole_order_table_of_the_extended_family`): pole order P+1 at z1 is g_P alone (z1 != 0), so
its scalar is 0. At order k (2 <= k <= P) the leading terms of f_k and g_(k-1) at a zero z
have the ratio rho(z) = z/R(z)^2; rho(z1) != rho(z2) by the identity
z1^3 (z1 R(z2)^2 - z2 R(z1)^2) = R(z1)^3 != 0 (program), so the two equations at z1, z2
force both scalars to zero, then descend. Order 1 is f_1 alone; then gamma = 0. P = 3 is
the case used; any P works the same way.

So the matrix M0 has rank 7 and, with P larger, rank 2P+1: **there is no rank drop in
the first-order matrix**, hence no further order is needed, and no scalar at "the next
order" is uncontrolled. All of d is controlled by r through the bounded matrix M~^+.
The loss is exactly the one power 1/|nl| in the difference coordinates c_F^a (Result 2 (ii)).

The only place where the resonance could occur is **when r itself contains a function
with the same pole structure as g_a at the zero of Gh**. Precisely: if r contains a
multiple of g_a, then d_psi is hit and the combination is absorbed: this is not a
resonance but a coordinate (it is what d_psi measures). A true resonance needs a column
of the first-order matrix to become dependent, i.e. M0 to lose rank, and Result 3 says
this does not happen for any tilt with t^2 != -1 (and for t^2 = -1 by computation at P=3).

**Decision.** The "second-order resonance" in the sense of h77 (an uncontrolled next scalar
for the nl-weighted combination) **does not occur** for the seven-function tie. A'
holds in the corrected form of Result 2. What h77 called resonance is the one power of
1/nl on c_F. I do not claim more: the descent may or may not tolerate that power
(h77 Lemma 1 says polynomial in S, same status as the earlier leaf's sec 4).

## 4. What note 130 sec 2 says about the scalars

Quoted (sorry): the scalar of sign sigma at degree a is lambda_a (e.g_sigma)^p E_sigma^a
with lambda_a independent of sigma. So the ratio c_F^a / c_G^a = mu^p nu^a with
mu = (e.g_-)/(e.g_+), nu = E_-/E_+, where e is the outer eccentricity direction and E
the linear variation of inner eccentricity (note 130 sec 2). These depend on the inner
orbit and not on nl (nl = n l is a function of k.N, k.P, the binary normal and the launch
axes). On the real family g_- = conj g_+, e and E real, so mu and nu have modulus 1.

Consequence. The kernel condition of sec 1 for a = 1,2,3 reads, in the normalised basis,
mu^p nu^a = -1 for the three a (a ratio of the scalars the orbit supplies), i.e.
nu = 1 and mu^p = -1. This is a condition on the orbit's inner eccentricity and
outer direction at launch: **not implied by nl -> 0**. Therefore, even before Result 2 (iii),
the scalars of 130 sec 2 do not give c_- = -c_+ (1+O(nl)) by themselves; they give
c_F^a / c_G^a = mu^p nu^a, free, and with the unnormalised scalars an extra kappa^a.

Two caveats, both joins: (a) the function normalisation. If the natural functions are
phi_F = R^(2a-2)/F^a (not divided by C) then the scalars are rescaled by C^a and the ratio
becomes mu^p nu^a C^a / A^a; I did not check which one the note uses.
(b) the sign of the derivative operator +- a/R d/du in 187 sec 2, which can add (-1)^a or
(-1). The problem is exactly how a relation c_- = -c_+ could appear: it would appear from a
sign, not from the geometry. I did not recompute it, and it is a sorry.

## 5. Summary against the task

| Task question | Answer |
|---|---|
| c_- = -c_+(1+O(nl))? | Kernel relation is c_F = -c_G (normalised), c_F = -kappa^a c_G (raw). With r general the relation to O(nl) is false (Result 2 iii). It holds iff d_G/d_psi = O(1). |
| c_+ + c_- = nl e_1 + O(nl^2)? | c_+ + c_- = s_a = (M~^+ r)_G,a = O(\|r\|). It is O(nl) iff r has a G-part O(nl) in the M~ basis. e_1 is the first-order coordinate of r, not of the merged kernel. |
| Second-order resonance? | No, for the 2P+1 function family (Result 3). The survivor psi/delta has a pole **one order higher**, and is independent of the others. The loss is 1/nl in c_F only. |
| First order hit by an independent function | First order in delta (g_a, order a+1 at each zero). |

## 6. What is and is not settled

Settled (hand + identities): 1, 2, 3 above. Computed only: rank at t^2 = -1 (earlier leaf).
**Open, precise statements** (smaller than A'):

* (R) what r is for the actual orbit: the part of the tie not in the 2P+1 functions. Its
  G-coordinates versus psi-coordinates decide (iii). This needs the rows of 187 sec 3 that
  are not in the list (join 2 of the earlier leaf) and 130 sec 3-4.
* (S) the scalar ratios mu^p nu^a against -1 (sec 4), and the sign convention.
* (L) whether a 1/nl loss on c_F is acceptable to the descent (h77 Lemma 1 gives polynomial S).
* Case t^2 = -1 for Result 3 by hand.

If (R) shows r has no G-part (only psi-part), then c_+ + c_- = 0 identically and the next
statement of A' is true in the form "c_+ + c_- = O(nl) c_F". If r has a G-part of order 1,
A' fails but only through the sum coordinate, which is not lost in 1/nl: it is a
bounded additional constraint, and the tie would need to be closed by the pole comparison
of 187 on the sum coordinates, as for |nl| >= mu. That is the next lemma to attack.
