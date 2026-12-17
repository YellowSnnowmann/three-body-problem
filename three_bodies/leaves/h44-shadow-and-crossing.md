# h44-shadow-and-crossing: a finite traverse cannot cross the invariant circle

Leaf of H44 in [LEAF_B.md](../../LEAF_B.md), kind reduction. It makes
precise [note 184](../notes/184-b-polar-band.md), section 5. Program:
[h44-shadow-and-crossing.totum.py](h44-shadow-and-crossing.totum.py).

**Verdict: proved from named hypotheses (proved-conditional), with
two repairs of the note.** Every step from the hypotheses S1 to S5
and C1, C2 below to the contradiction is shown here, by hand or by
totum. The hypotheses are not shown here. They are the form of the
exact return in note 184 section 3 (hand, no machine check) and the
invariant circle of the leaf h43. The two "hand pieces" of the task
turn out as follows.

1. **The graph is C^1 enough.** The note worries that only C^5 of the
   graph is known. The map for w needs only that the graph is C^1 with
   small derivative. No second derivative is used (section 3).
2. **The margin is order d, not order p^4.** The circle sits in a strip
   of width of order p^3 in t. The two ends of the segment are at
   distance of order d from it. A comparison error of p^4 in t or in
   the scaled base coordinate is harmless (section 5).

Two smaller repairs. The backward increment is not needed in the
growth argument (section 2). The decay envelope is
`theta (1+c)^(-min(j,n-j))`, with the tube size `theta` and not 1.

## Joins by reading (no program checks these)

- **S1 (form of the map, note 184 sec 3).** In coordinates x = (lambda, T)
  on a cylinder, with T = t / p^12, and y in R^4 (scaled normal
  displacement from z_*(t), two unstable and two stable entries) the
  exact return is `x' = F(x,y)`, `y' = D(T) y + r(x,y)` for |y| <= 1.
  D is diagonal. Stable entries have absolute value <= 1 - kappa p^5.
  Unstable entries have absolute value >= 1/(1 - kappa p^5). Quoted from
  note 184, section 3. Not rechecked.
- **S2 (small coupling).** On |y| <= 1: |D_x F - I| + |d_y F| <= c p^9 and
  |D r| <= c p^12. Also the T part of F moves T by at most c p^N for any
  fixed N (the exact error only; note 184 sec 3). Quoted, not rechecked.
- **S3 (the graph).** h is a C^1 map (note 184 gives C^5) from the
  cylinder to |y| <= p^M, with |Dh| <= p^M, that is exactly invariant:
  `D(T) h(x) + r(x,h(x)) = h(F(x, h(x)))`. This is the fixed point of the
  iteration in note 184 sec 3. Quoted, not rechecked.
- **S4 (base map).** `f(x) = F(x, h(x))` is a homeomorphism of the cylinder
  and moves T by at most 1 on the lift (so it keeps both ends). Note 184
  says its lift differs from the identity by a bounded function with
  derivative norm less than one. Quoted.
- **S5 (the tube).** The segment `(x_j, y_j)`, 0 <= j <= n, of the real orbit
  has `|y_j - h(x_j)| <= theta := 2 p^M` for all j, and stays in |y| <= 1.
  This is the paragraph of note 184 section 5 about deleting
  O(p^-5 log(1/p)) nodes at both ends. I do not redo it. It uses the same
  persistence idea as section 2 below, but with the coupling terms of the
  fixed neighbourhood. The units of the two M (neighbourhood and graph) are
  chosen so that the tube lies inside |y| <= 1; that is bookkeeping I did
  not check. The trimming moves T by at most K c p^N with K = O(p^-5
  log(1/p)), which is negligible.
- **R (the twist, notes 184 sec 3 and 185).** On the working band the
  function `R(lambda, t) = omega(t, h) - n0 - gamma0` is strictly monotone
  in t with `|d_t R| >= sigma / p^3` and `|d_lambda R| <= 1/4`, and (added by the adversarial check; the first
version used it without saying so) `|d_t R| <= C_R / p^3` (so `|d_T R| <= C_R p^9`), for a
  fixed `sigma > 0` depending on d; and `|R(lambda, t_mid)| <= 1` for the
  chosen integer n0, with t_mid = 7d/2 the middle of the band [2d, 5d]. Beyond the band R is
  constant (note 184 sec 3, extension). This is the statement
  `p^3 omega -> Omega0 = K (rho/(2t))^(3/2)` in C^8 (note 184 sec 3). Quoted.
- **C1 (the circle, leaf h43).** There is a simple closed essential curve C
  in `{|R| <= 1}` with `f(C) = C`.
- **C2 (the crossing).** The real segment has `t_0 >= 4.9 d` and
  `t_n <= 2.1 d` (or the reverse order). This is the hypothesis of a
  traverse: the safe orbit goes from near 5d to near 2d.
- **V1 to V4 (since 2026-12-17).** How the mean value form of the w map
  is read from the checked mean value inequality: section 3.
- **V5 (since 2026-12-17).** The separation step of section 5 is the step
  `the_circle_separates_the_two_ends_of_the_extended_cylinder` of
  [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md),
  which the program calls: an end-preserving homeomorphism of the cylinder
  that keeps an essential circle maps each side to itself ("preserves the
  ends" means the same there). Read only for a circle that is a graph, as
  h5's is, it still covers ours: the circle of C1 is h43's graph
  r = psi(lambda), and R is strictly monotone in t at each lambda, so it is
  a graph T = c(lambda) of a continuous function.

The leaf h43-herman-hypotheses-and-separation is now in this checkout
(its own status line says proved, conditional on named joins; Herman's
theorem is a sorry there). I used only the statement C1 above. I did not
check that h43's circle is in the same R as here, nor that it supplies the
upper bound on d_t R; that is a join by reading.

## Sources

- Note 184 sections 3 to 5: read in this worktree.
- Lazzarini, Marco, Sauzin and Herman's theorem: only through C1. **Not
  read here.**
- Textbook facts used: the mean value inequality (checked since
  2026-12-17, by `lasts` in leaf h44-tube-entry-growth), and the Jordan
  separation of a cylinder by an essential simple closed curve (a named
  sorry, since 2026-12-17 the same step of leaf
  h5-graph-crossing-contradiction, V5). No outside text was opened for them.

## Theorem

Assume S1 to S5, R, C1 and C2. Then for p small enough (depending on d,
kappa, c, sigma) there is no segment as in S5 and C2, whatever n is.

The proof has four parts. The first three compare the real segment to
one orbit of the exact graph map. The last one crosses the circle.

## 1. Notation

Write `m_j = |w_j|_inf` with `w_j = y_j - h(x_j)`, and `u_j`, `s_j` for the
largest unstable and the largest stable entry of `|w_j|`, so
`m_j = max(u_j, s_j)`. Put `a = kappa p^5`, and `b = c' p^9` for the
coupling bound of section 3 below. For p small, `0 < b < a < 1`. Put
`g = a - b`.

## 2. The decay law, with zero threshold

**Claim A.** Suppose that for every `0 <= j < n`

    u_{j+1} >= (1+a) u_j - b m_j,        s_{j+1} <= (1-a) s_j + b m_j,    (rows)

and `m_0, m_n <= theta`. Then for every j

    m_j <= theta (1+g)^(-min(j, n-j)).

*Proof.* Say node j is of type U if `u_j >= s_j`, and of type S if
`s_j > u_j`.

(i) *Type U is kept going forward, and grows.* Let j be of type U, so
`m_j = u_j`. The rows give `u_{j+1} >= (1+a-b) u_j` and
`s_{j+1} <= (1-a) s_j + b u_j <= (1-a+b) u_j`. Since `b < a`, this is at
most `u_{j+1}`. So j+1 is of type U, and `m_{j+1} >= u_{j+1} >=
(1+g) m_j`. (Totum: `unstable_dominance_persists_one_step`. It shows
`u2 >= (1+a-b)u` and `s2 <= u2`. The step `1-a >= 0` is the given `a < 1`.)

(ii) *Type S is kept going backward, and decays going forward.* The
contrapositive of (i): if j is of type S then j-1 is of type S. Then
`m_{j-1} = s_{j-1}`, and the stable row gives
`s_j <= (1-a) s_{j-1} + b s_{j-1} = (1-g) s_{j-1}`. So
`m_j = s_j <= (1-g) m_{j-1}` for every node j of type S with j >= 1,
and `(1+g) s_j <= s_{j-1}` since `(1+g)(1-g) <= 1`. (Totum:
`stable_dominance_persists_backward_and_decays`.)

(iii) *Putting the two together.* Let j* be the first node of type U (or
n+1 if there is none). Nodes below j* are of type S, and by (ii) applied
at k = 1, ..., j, `m_j <= (1-g)^j m_0 <= theta (1+g)^(-j)`. Nodes from j* on are
of type U, and by (i) applied at j, ..., n-1,
`m_n >= (1+g)^(n-j) m_j`, so `m_j <= theta (1+g)^(-(n-j))`. In both
cases `m_j <= theta (1+g)^(-min(j,n-j))` since the exponent `-min(j, n-j)`
is the larger. If some `m_j` is zero all is trivial. Qed.

*What changed from note 184.* The note proves the rows with a backward
step "write the inverse increment". It is not needed: the forward rows
alone give both the growth in type U and the decay in type S. There is
no threshold: the rows are linear in w up to the factor b, see section 3.

## 3. The map for w, from C^1 of the graph

Fix a node j and write `x = x_j`, `y = y_j = h(x) + w`, `w = w_j`. Put
`Psi(v) = D(T)(h(x)+v) + r(x, h(x)+v) - h(F(x, h(x)+v))`.
Then `w_{j+1} = y_{j+1} - h(x_{j+1}) = Psi(w)`. By exact invariance S3,
`Psi(0) = 0`. This is the cancellation of the constant term. The map Psi is C^1
because h is C^1 and F, r are smooth. By the fundamental theorem of calculus
on the segment `s -> s w`, `0 <= s <= 1`,

    w_{j+1} = (integral over s of dPsi(s w)) w,
    dPsi(v) = D(T) + d_y r(x, h+v) - Dh(F(x,h+v)) d_y F(x, h+v).

By S2 and S3, `|dPsi(v) - D(T)| <= c p^12 + p^M c p^9 <= b` with
`b = c' p^9`, for all v with `|v| <= theta`, since `h + v` stays in |y| <= 1.
The error term needs no derivative of h beyond the first. Row inequalities:
`D` is diagonal, so for the unstable entry i with the largest `|w_i|`,
`|w_{j+1,i}| >= (1+a) |w_i| - b m_j`; for any stable entry
`|w_{j+1,i}| <= (1-a)|w_i| + b m_j`. These are the rows of Claim A.
(Checked since 2026-12-17: `mean_value_form_of_the_w_map` calls the
mean value inequality `a_component_with_a_bounded_rate_moves_at_most_the_bound`
of [h44-tube-entry-growth](h44-tube-entry-growth.md) (`lasts`: if
`z' = g` with `|g| <= M` at every s, then `|z(s) - z(0)| <= M s`), and
three scalar theorems: `|dPsi - D| <= c p^12 + p^M c p^9 <= 2 c p^9`, and
the unstable and the stable row. Read with V1 to V4: (V1) for
`0 <= s <= 1`, `h + s w = (1 - s) h + s y_j` is in |y| <= 1 (the ball is
convex), so S2 holds on the segment; (V2) `z(s) = Psi_i(s w) - s D_i w_i`
has the rate `((dPsi(s w) - D) w)_i` (chain rule); (V3) that rate is at
most `|dPsi - D| |w|`, and `|dPsi - D| <= |d_y r| + |Dh| |d_y F|`;
(V4) `z(0) = Psi_i(0) = 0` by S3 and `z(1) = w_{j+1,i} - D_i w_{j,i}`. So
`|w_{j+1,i} - D_i w_{j,i}| <= b m_j`. With `|D_i| >= 1/(1 - a) >= 1 + a`
or `|D_i| <= 1 - a` this gives the rows. In matrix form,
`w_{j+1} = (D + E_j) w_j` with `E_j = e sgn(w_{j,k}) e_k^T / m_j`,
`e = w_{j+1} - D w_j`, k an entry of largest size.)

*What changed from note 184.* The note has "w' = D w + O(p^9)|w|, since
the constant term cancels, but only C^5 is available". The cancellation is
exact because S3 is an exact identity. And the error is a first derivative
bound: `|Dh| <= p^M` is enough. Smoothness C^5 is not used.

Similarly for the base: the real next base point is
`x_{j+1} = F(x_j, h + w_j)` and the graph map gives `f(x_j) = F(x_j, h)`.
By S2 and the mean value inequality,

    e_j := |x_{j+1} - f(x_j)| <= c p^9 m_j.                   (injection)

And `Df = D_xF + d_yF Dh = I + E` with `|E| <= 2 c p^9`, so on the lift f has
Lipschitz constant at most `1 + 2cp^9` and its inverse at most
`1 / (1 - 2cp^9) <= 1 + 4cp^9`. Put `bb = 4 c p^9` for both. (Sorry:
`the_graph_orbit_and_the_cylinder_lift`: that f is a homeomorphism and the
two constants. The homeomorphism is S4.)

## 4. The shadow: one graph orbit follows the real orbit

Let `m0 = ceil(n/2)`. Let `g_{m0} = x_{m0}` and `g_j = f^(j - m0)(g_{m0})` for
all j in 0..n (forward with f, backward with f^-1; f is a homeomorphism). Put
`delta_j = |x_j - g_j|`, measured on the lift.

**Forward, j >= m0.** The graph orbit has `g_{j+1} = f(g_j)` and
`x_{j+1} = f(x_j) + e_j`. So `delta_{j+1} <= (1+bb) delta_j + e_j`. For
`j >= n/2`, `min(j, n-j) = n-j`, so by (injection) and Claim A,
`e_j <= beta (1+g)^(-(n-j))` with `beta = c p^9 theta`. Put
`nu_j = delta_j (1+g)^(n-j)`. Multiply the last inequality by
`(1+g)^(n-j-1)`:

    nu_{j+1} <= q nu_j + beta/(1+g),      q = (1+bb)/(1+g).

(Totum: `error_recurrence_normalised_by_the_envelope`, with `a = g`.) We have
`q < 1` because `bb < g` for p small. Start `nu_{m0} = 0`. By the induction
`the_normalised_error_stays_below_the_geometric_bound` (the same one as in
[b_polar_shadow.totum.py](../b_polar_shadow.totum.py), restated here for any
sequence of injections) `(1-q) nu_j <= beta/(1+g)` for all j >= m0, i.e.
`(g - bb) nu_j <= beta` (totum: `the_end_error_is_beta_over_the_gap`).
Hence

    delta_j <= beta / (g - bb) * (1+g)^(-(n-j)) <= beta/(g-bb).

**Backward, j < m0.** Here `j < n/2`, `min(j,n-j) = j`. From
`x_{j+1} = f(x_j) + e_j` and `g_{j+1} = f(g_j)`:
`delta_j <= (1+bb)(delta_{j+1} + e_j)`, with `e_j <= beta (1+g)^(-j)`. Put
`nu_j = delta_j (1+g)^j`. The same recursion holds, now running downward in j.
The injection constant is `(1+bb)beta` and not `beta/(1+g)`, so the bound
is `delta_j <= (1+g)(1+bb) beta/(g-bb)`, at most twice the forward one.
The size estimate below is unchanged up to that factor 2, which `theta =
2 p^M` absorbs.

**Size.** For p small `g - bb >= kappa p^5 / 2`. With `beta = c p^9 theta`
and `theta = 2p^M`, totum `error_size_in_powers_of_p` gives
`delta_j <= beta/(g-bb) <= 2 c p^9 theta / (kappa p^5)`, that is

    delta_j <= (2c/kappa) p^4 theta <= p^4     for all j in 0..n.

This is the O(p^4) of note 184 (here even with a factor theta). It is in
the coordinates (lambda, T). The error in t is p^12 times it, but it is
harmless even if read as an error p^4 in t, see section 5. The sum does not
grow with n: the injection at node j has weight `(1+g)^(-dist to the end)`
and is carried by `(1+bb)^(dist)` with `1+bb < 1+g`.

This also shows that the whole graph orbit stays within p^4 of the real
segment, so it never leaves the working band and the extension of note 184
sec 3 is not used by it.

## 5. The crossing

Take the circle C of C1 and the coordinate R of hypothesis R. The sets
`A+ = {R > 1}` and `A- = {R < -1}` are connected, because R is monotone in T on the band and
constant beyond it, with values of absolute value at least 3 beyond the
band (see below). They miss C since `C subset {|R| <= 1}`. So `A+` lies in
the component of cylinder minus C that holds the + end, and `A-` in the one
that holds the - end.

**The ends have R far from the strip.** Take the real end `x_0`, with
`t_0 >= 4.9d`. Let `lambda_0` be its longitude. At the same longitude,
`|R(lambda_0, t_mid)| <= 1`. By monotonicity with slope at least `sigma/p^3`
and `t_0 - t_mid >= 1.4 d >= d`,

    |R(x_0) - R(lambda_0, t_mid)| >= sigma d / p^3 > 4        (p small).

(Totum: `the_strip_and_the_ends_are_far_apart_in_r`. Here `dr p^3 >=
rate D` with `rate >= sigma`, `D = d` and `p^3 < sigma d / 4`.) R is decreasing in t (as `Omega0` is), so
`x_0`, above t_mid, has R below the strip; the other end
`x_n` has `t_n <= 2.1 d`, `t_mid - t_n >= 1.4 d`, is below t_mid by the same margin, so it has R above the strip.
So `R(x_0) < -3` and `R(x_n) > 3`.

**The graph orbit ends are on the same sides.** `g_0` is within delta of
`x_0`. If delta is the scaled error `p^4` in (lambda, T), R changes by at
most `p^4 (1/4 + C_R p^9)` (this uses the upper bound on d_T R in hypothesis R) which is under 1. If the same number is read as
an error in t, R changes by at most `p^4 * C_R p^-3 = C_R p` which is under 1
for p small. In both readings `R(g_0) < -2` and `R(g_n) > 2`. (Totum:
`a_t_error_of_p4_does_not_change_the_side` checks only the scalar order of p^4 and p^3. The bound on the change of R
is the hand step just above, not a program.) So `g_0` lies in `A-` and `g_n` lies in `A+`.

**The contradiction.** The map f is a homeomorphism of the cylinder
with `f(C) = C`, and by S4 it moves each end into itself. A homeomorphism
that keeps an essential simple closed curve and both ends maps each of the
two components of the complement onto itself. (Plane topology. Totum
names it as the sorry `an_invariant_essential_circle_in_the_strip_
separates_the_ends`, which since 2026-12-17 calls the same step of leaf
h5-graph-crossing-contradiction, V5. Proof: f maps components to components since
`f(C) = C`; the component of the + end contains a neighbourhood of that
end, which f maps into a neighbourhood of that end, so the image meets the
same component, and components are equal or disjoint; the same for f^-1.)

Now `g_j = f^(j - m0)(g_{m0})`. If `g_{m0}` is in `A+`'s component then
`g_0 = f^(-m0)(g_{m0})` is in it, but `g_0` is in `A-`. If `g_{m0}` is in
the other component, then `g_n` is in it, but `g_n` is in `A+`. If
`g_{m0} in C` then `g_0 in C`, so `|R(g_0)| <= 1`, but `R(g_0) < -2`. Each case
is impossible. Hence no segment as in S5 and C2 exists. Qed.

Note that the chosen sign (the orientation) does not matter. If R were
increasing in t, the sides are swapped and the argument is the same.

## 6. Why n does not matter, and what could break it

- The sum in section 4 is geometric in the distance to the nearer end,
  so the error does not depend on n. This is the point of Claim A: the
  w-envelope decays from both ends toward the middle, where the shadow starts.
- A segment with the real error of T per step `c p^N` needs `n >= p^(-12-N)`
  to cross; the argument allows all such n.
- The note's phrase "the graph orbit meets both sides of the circle" is
  correct only in the form of section 5: the ends of the graph orbit lie in
  the two components, and that already contradicts invariance. The strip
  has width order p^3 in t and the segment ends are order d away.
- If the real orbit leaves the band between 2d and 5d the statement is
  not claimed; the hypothesis C2 is a traverse from 4.9d to 2.1d inside it.

## 7. What is left (the exact list)

Nothing of H44 beyond the following is hand-joined here.

1. **S1 to S4.** The form of the map, the small coupling, and the exact
   invariant graph with its derivative bound. They are in note 184 section 3
   and are not machine checked. Most of the weight is on the rate gap
   `kappa p^5 > c' p^9` and on the exactness of the graph.
2. **S5.** The tube, from the fixed neighbourhood. I did not redo it. A
   cheap sanity check on its bookkeeping: the same persistence of section 2
   applies with threshold `p^M`, and the error `r(x,0) = O(p^N)` with
   `N > M + 6` is below `kappa p^(5+M)`; but the fixed-neighbourhood rows have
   coupling terms that need the weights of note 184 section 3.
3. **C1.** The invariant circle of the leaf h43.
4. **R.** The monotone twist coordinate.
5. One named sorry of the program's own: the lift and the two Lipschitz
   constants (section 3). The separation by an invariant circle
   (section 5) is the same step of leaf h5-graph-crossing-contradiction,
   called since 2026-12-17 (V5). The mean value form of the w map
   (section 3) is checked since 2026-12-17, with the reading V1 to V4.

No float run is used. Nothing here is a numerical estimate.
