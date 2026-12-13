# Reciprocal bounds in the descent (round 2, G6b-apsidal, U_a and U_b)

Leaf `r2-g6b-uniform-reciprocal-bound-descent` (kind new-math).
Program: [r2-g6b-uniform-reciprocal-bound-descent.chem.py](r2-g6b-uniform-reciprocal-bound-descent.chem.py)
(5 theorems, no `sorry`; the exponent bookkeeping and the toy of sec 4 only).

**Status: reduced.** The question as put is half ill-posed. The corrected
statement is in sec 5. It is not proved. Nothing here is a proof of the orbit
claims.

## Joins made by reading (no program checks them)

1. Notes 125 and 126 sec 4 describe the descent as I summarise it in sec 1.
   I read them for this leaf. I did not re-derive their Gröbner or local
   algebra steps, and I did not check the degree constant "O(j+1)" of the
   coefficients J_j. I do not know the constant C1 below.
2. Whether the adjoined reciprocal of q occurs inside the coefficients J_j
   (or the derivative lists of 187 sec 4) is not read from any source. The
   notes adjoin reciprocals "for the nonvanishing at the constant point". I
   treat both cases (sec 3).
3. Lemma 1 of h77 (rational heights): q_S is 0 or at least S^(-c) in absolute
   value. Taken from h77 as written. The size of c is not controlled by me.
4. The cost C0 of one division by s in the ideal quotient (note 125 sec 6) is
   an effective-membership constant that the notes call "fixed". Its
   dependence on the adjoined relation q w = 1 is my analysis (sec 3).

Sources, with read or quoted status:
- Note 125: read in full (sections 1 to 7).
- Note 126: read sec 1 start and sec 3 end and sec 4 in full. Sec 1 and 2
  only skimmed.
- Note 129: read sec 6 only. Sec 1 to 5 and 7 only quoted.
- Note 186: read sec 4 in full. Other sections quoted through h77.
- h77 (leaf): read in full.
- Stacks Lemma 10.115.4 and 10.116.1 (Noether normalization, dimension
  formula): used by note 125, quoted only. Nothing here rests on them beyond
  what note 125 uses.

## 0. The two questions, stated exactly

Setting of h77 join 6. A sequence of rational launches, parameter s (a fixed
power of S^(-1)), coordinates y_i bounded, and an adjoined quantity q (nl,
n^2-l^2, or a minor of order nl^m) with reciprocal w = 1/q. Lemma 1 gives
|q| >= S^(-c) or q = 0, so |w| <= s^(-eps) for a fixed eps > 0 that depends on
the height exponent B and is not small.

* **Q1.** Does the descent of 125/126/129 sec 6 need eps = 0+ (subpower), or
  does a fixed eps > 0 do?
* **Q2.** Can a fixed eps be removed by rescaling the arc parameter?

Answers, short:

* Q2: **no**. A pure rescaling changes nothing (Prop 1, proved).
* Q1: a fixed eps does **not** work as an abstract principle. A toy system
  satisfies every hypothesis of the descent with w of size s^(-2) and still
  has a real tie sequence (sec 4, proved). So "polynomial reciprocals are
  enough" is false in general.
* What is true: the descent survives exactly as far as one also excludes
  ties on Laurent arcs where q vanishes to order at most c. That is the
  corrected statement (sec 5). Whether such arcs are excluded is the
  degenerate problem itself (U_a, U_b, Sigma). It is not settled here.

## 1. Where the size of a coordinate enters the descent

From note 125 (read). Write F = sum s^j J_j, J_j polynomials of degree
O(j+1) in the coordinates. The proof has three places that look at the size
of a coordinate.

(i) **Diagonal sequence, 125 sec 1 (2).** The tail sum_(j>k) |s^j J_j| must
be at most s^k. If each coordinate has size at most s^(-eps) and J_j has
degree at most D(j+1) in it, this needs eps D < 1. If J_j has degree 0 in w
there is no cost.

(ii) **Integrality, 125 sec 3.** The image of each coordinate in the
completion is integral over k[[s]] "since bounded". This is what makes the
arcs power series without poles, so that the constant point of the arc
exists. For a coordinate w of size s^(-eps) this is false: w is a unit
times a negative power of s on arcs where q(0) = 0. In the ring A_0 with
the relation q w = 1 such arcs are simply **not points of Spec A_0 over
s = 0**: any prime containing s and q w - 1 must have q a unit. The
points where q -> 0 live at infinity of the w coordinate. They are not seen
by the Claim of 125 sec 3.

(iii) **Final count, 125 sec 6.** Division by the Groebner basis gives, for
a polynomial of degree l, remainders at each step j with degree at most
l + C1 j. Each discarded error carries the size of a polynomial of that
degree in the unbounded coordinates.

Items (i) and (iii) are quantitative. Item (ii) is qualitative and is the
real gap.

## 2. Proposition 1: rescaling does not help (proved)

Let eps be the size exponent of the coordinates (|y| <= s^(-eps)) and kappa
the growth, per order of s, of the degree that carries the unbounded
coordinate (kappa = C1 times the share of unbounded variables in degree). The
loss in the final sum after j steps is s^(-eps kappa j), the gain is s^j.

Substitute s = sigma^m (m a positive integer, the finer arc parameter, or the
substitution x -> x S^(-c') of the question, which is a rational power
change of s). Then eps becomes m eps, since s^(-eps) = sigma^(-m eps), and the
degree growth per order of sigma becomes kappa/m, since m orders of sigma make
one order of s. Product:

    (m eps) (kappa / m) = eps kappa.

This is the chemlean theorem
`rescaling_the_parameter_leaves_the_growth_ratio_unchanged`. The net exponent
per step is 1 - eps kappa
(`net_exponent_per_division_step_is_one_minus_the_ratio`). So whether the
contradiction survives depends on the dimensionless number eps kappa < 1, and
no choice of parameter scale moves it. Note 126 sec 4 gets eps -> 0 by taking
alpha = 1/j at order j, which is what "subpower" means: it makes eps kappa
small for every kappa.

**Where rescaling is harmless.** If the contradiction is obtained at one
**fixed finite order** k (a fixed kernel computation, as in the finite
derivative list of 187 sec 4), then the loss is a fixed power S^(c m') and
the gain x^k can be made larger by taking k large, because k is free and
not tied to a degree l. There multiplying constants by powers of S costs
nothing. This is not the descent of 125, where k must grow with l
(k >= (C+1) l) and the loss grows with k.

## 3. Proposition 2: when the quantitative part holds (hand sketch)

Take the case of coordinates y bounded and one adjoined w with |w| <= s^(-eps),
and suppose we already know that no bad arcs exist (item (ii) is granted,
see sec 5). The final count needs

    eps kappa_w < 1,    kappa_w = delta + gamma,

where delta is the limit of deg_w(J_j)/j (growth of the degree in w in the
coefficients) and gamma is the cost, in w-degree per power of s, of one
division by s in the ideal quotient.

* If w does not occur in J_j (delta = 0) the sum (i) is harmless. Use a
  weighted degree with weight omega on w, a valid monomial order, so the
  dimension counts of 125 sec 6 are unchanged up to constants. Then
  deg_w of a degree-l polynomial is at most l/omega, and the loss from the
  starting degree is absorbed by taking k = K l with K large.
* The quantity gamma is not zero in general. In a ring where s^a w = 1
  (the toy below) one division by s^a costs one w, so gamma = 1/a, and
  the net exponent of a step is 1 - eps/a. With w of size s^(-a) it is exactly
  0: no gain. This is the borderline that sec 4 shows to be sharp.

I did not compute delta or gamma for the families of 186 and 187. The
constants are not in the notes.

## 4. A concrete obstruction (proved, toy)

The abstract principle "(a) F has no formal arc at points where q(0) != 0,
(b) heights polynomial, (c) w <= s^(-eps), (d) F_<k = O_k(s^k) for all k,
imply a contradiction" is false.

Toy, any integer a >= 1 (the program has a = 2). One parameter s, one
coordinate y, adjoined w with y w = 1, and

    F = y - s^a.

* (a) holds: at s = 0, F = y, so F(0) = 0 forces y(0) = 0. There is **no**
  formal arc with q = y a unit at the constant point
  (`toy_has_no_tie_at_a_nondegenerate_constant_point`).
* (b) to (d): take s_n = 1/n and y_n = s_n^a. F = 0 exactly, so (d) holds for
  every k, heights are polynomial in n, and w_n = n^a = s_n^(-a), so (c) holds
  with eps = a.
* On the sequence s^a w = 1 (`toy_tie_survives_with_a_vanishing_adjoined_quantity`).
  The formal arc is y = s^a: q **tends to 0** along it and F vanishes to all
  orders. This is the "arc on which the adjoined quantity tends to 0 and the
  formal tie persists" the question asks for, in the toy.
* The descent cannot reach a contradiction: A_0 = k[s,w]/(s^a w - 1) has
  V(s) empty, one division by s^a costs one w, which has size s^(-a): net
  exponent zero (`weight_of_the_reduction_step_in_the_toy_is_one_reciprocal_per_power`).

So the correct reading is not "polynomial reciprocal loses a power". It is:
with eps >= a the near-tie sequences are real, and the arcs they follow have
q ~ s^a. Whether the physical F has such arcs is not decided by this toy.
It only shows no quantitative argument of type 125 can exclude them without
extra input.

## 5. The corrected statement (reduced, not proved)

**Statement R.** Let c > 0 be the exponent of Lemma 1 and eta > 0. Suppose

  (R1) there is no formal arc (algebraic power series in a variable t, with
  s = t^a) satisfying the identities of 125 sec 1 (3) with F = 0 in which
  q has order gamma in [0, c + eta] (q = t^gamma times a unit, gamma = 0
  being the old nonvanishing case), the other coordinates being bounded; and

  (R2) eps kappa_w < 1 for eps = c + eta, in the sense of sec 3.

Then the descent of 125 goes through and gives the contradiction with the
sequence.

**What I show for it (hand, not detailed).** Replace w by the bounded
coordinate w' = s^(c+eta) w. The relation becomes q w' = s^(c+eta), and all
coordinates are bounded, so items (i) and (ii) of sec 1 apply verbatim to the
new ring. The points of V(s) now include exactly the arcs with
ord(q) + ord(w') = c + eta, both orders at least 0. These are the arcs of (R1).
The old constant-point claim of 125 sec 3 must hold on them, which is (R1).
The final count then loses s^(-(c+eta) times the share), controlled by (R2).
I did not write out the Groebner step for the new relation, so (R2) is a
condition, not a result. Join 4.

So the rescaling x -> x S^(-c') of the question is the substitution w -> w',
and it does not make the requirement go away. It moves it into (R1): the
Claim must hold on arcs with q(0) = 0 and pole order up to c + eta.

## 6. What this means for U_a and U_b

* **Q1, the statement of h77 join 6**, should read: "the adjoined quantity
  must have **no tie at constant points with q(0) != 0, and also no tie on
  arcs with ord q <= c** (R1), or have subpower reciprocal." The second
  alternative is the one in note 126 sec 4. The first replaces it for
  polynomial reciprocals.
* For q = nl, the arcs of (R1) with ord q = gamma > 0 are arcs near the
  symmetric set Sigma of h77 sec 3 (nl = 0 with symmetric inner phase). On Sigma
  itself the ties are forced by the time-reversal symmetry. So (R1) cannot be
  expected to hold with gamma = infinity. For finite gamma, F restricted to
  an arc with q = s^gamma q_0 differs from the value on Sigma by terms in
  q, and the tie persists only if the next-order functions (which are the
  second-order resonance candidate of h77 sec 3) also vanish. That is open.
* For q = n^2 - l^2 with N2 -> 0 (U_b) the same shape holds one order
  higher: exact degeneration of the order-six pole coefficients, and the
  order-seven row is not computed (h77 sec 2).
* Lemma 1 plus finite minors does **not** rescue the family. It supplies
  the exponent c in (R1) and (R2) and nothing more. The finite minors only
  matter if (R1) is proved for each of them up to pole order c.

## 7. Reduced to smaller precise statements

1. **S1 (proved here).** Prop 1: rescale invariance of eps kappa.
2. **S2 (proved here, toy).** The abstract principle with polynomial
   reciprocal is false (sec 4). Not a physical counterexample.
3. **S3 (open).** (R1) for q = nl, with the physical F of 187: no formal
   tie on arcs with ord(nl) <= c. Needs the second-order resonance of h77
   sec 3 (A').
4. **S4 (open).** (R2): delta and gamma for the physical J_j. Needs the
   degree bookkeeping of 125 sec 6 with the relation q w' = s^(c+eta).
5. **S5 (open).** (R1) for n^2 - l^2 at U_b: the order-seven row.

## 8. Not claimed

* No claim that the degenerate family is closed or open as an orbit statement.
* No physical counterexample. The toy of sec 4 is a toy system.
* No bound on c, kappa or C1 from the sources.
* The corrected statement R is a reduction, not a theorem. Its proof sketch
  in sec 5 omits the effective-membership step.
