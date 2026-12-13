# Round 3, K1: the Schwarz step with a relative weight

Lemma `r3-k1-data-schwarz-relative-weight`, kind textbook. Serves
`r2-g1-h21-data-exact-weights`, step B. No chemlean program: the proof is two
classical theorems and an estimate, all by hand (see the end).

**Status: proved-conditional.** Every step below is shown, from the four hypotheses
H1 to H4. H1 to H4 are the conclusion of `r3-k1-data-relative-branch`, which is not
in this tree. I did not read it. I read the weights leaf, step A and B, and I restate
what I use from it as H1 to H4. If that lemma gives something weaker, this proof
needs the matching change. Nothing was weakened here to make it pass.

## Joins by reading, and sources

* J1. **H1 to H4 versus `r3-k1-data-relative-branch`** (now **read**, md only). Its
  literal claim is on `|t| <= t* = r0/(20 Rq0)`, not on `|t| <= T(y)`. But its step (3)
  uses `t` only through `|t| Rq0/|y| <= 1/20`, so the same chain gives `|w_c| <= 1025/8432
  < 1/7` and `|F| < 2.1` on all `|t| <= |y|/(20 Rq0)` (and a slightly larger disc, as
  `1025/8432 < 1/7` leaves room). So H1 to H4 hold with **`c = 1/20`, `k1 = 1.05`**
  (the branch lemma's tube is `|eta| <= |y|/24`, `|Y'.Y'| >= 527/576 |y|^2`; the
  `1.07` and `7/8` below are the older round 2 figures). Note `|q| <= (1+1/24) Rq0` on
  `U`, not `Rq0`; `Rq0` is the bound on the real part `q_r`. This is a re-derivation
  by reading, not a statement in the branch file.
* J2. **Series of F.** `F(0) = F'(0) = 0` is section 3 of the weights leaf
  (**read**, and checked there by exact polynomial arithmetic in its program).
* J3. **Maximum modulus principle; holomorphy of a parameter integral; Cauchy
  formula for derivatives.** Textbook, used by name, not looked up.
* J4. **Riemann removable singularity, several variables.** Not used. The proof
  uses the integral form of G, which needs only J3.

Sources: weights leaf `r2-g1-h21-data-exact-weights.md` (**read**), section 3 to 4.
Nothing else.

## 1. Hypotheses (what "the conclusion of the branch lemma" is taken to mean)

`U` is the complex tube in `(q, Y')`. Each point of `U` has a real "centre" `y` with
`Y' = y + eta`, and `|y| >= r0` (so `|y|` is the outer distance). `Rq0` bounds `|q|`
on `U`. `c > 0` is an explicit constant.

* H1. **Domain.** For every `(q, Y')` in `U`, `F(t; q, Y')` is holomorphic on an open
  neighbourhood of the closed disc `|t| <= T(y) := c|y|/Rq0`. `F` is jointly
  holomorphic in `(q, Y', t)` on the open set of all such triples.
* H2. **Size.** `|F| <= 2.1` there.
* H3. **Series.** `F(0) = 0`, `dF/dt (0) = 0` for every `(q, Y')` in `U` (section 3
  of the weights leaf: `alpha + beta - 1 = 0` and `-alpha beta s + beta alpha s = 0`).
* H4. **Branch.** `(Y'.Y')^(-1/2)` (principal) is holomorphic on `U` with
  `|(Y'.Y')^(-1/2)| <= k1 / |y|`, `k1` a constant (the weights leaf has
  `1.07 r0 / (r0 |y|)`-type bound: `|Y'.Y'| >= 7/8 |y|^2`, so `k1 = 1.07`; the branch lemma sharpens this to `k1 = 1.05`, `527/576`).
  `T(y) >= t*` for `|y| >= r0`, where `t* := c r0 / Rq0`.

H4 is stated relative to `|y|`, not `r0`. The weights leaf proves `|Y'.Y'| >= 7/8 r0^2`
there. The relative form `7/8 |y|^2` holds by the same computation when the tube
radius is relative to `|y|`: `|Y'.Y' - |y|^2| <= 2|y||eta| + |eta|^2 <= |y|^2/8`
if `|eta| <= |y|/17`. If the branch lemma gives only the absolute tube width
`sigma0`, then `k1/|y|` needs `sigma0 <= |y|/17`, which holds when `sigma0 <= r0/17`
and `|y| >= r0`. Either way H4 is a short check, listed as J1.

## 2. The claim

Under H1 to H4:

1. `G := F / t^2` extends to a function holomorphic jointly in `(q, Y', t)` on the
   same open set as in H1 (so on a neighbourhood of `|t| <= T(y)`), with
   `G(0) = (1/2) d^2F/dt^2 (0)`.
2. `|G| <= 2.1 / T(y)^2 = 2.1 Rq0^2 / (c^2 |y|^2)` on `|t| <= T(y)`, hence on
   `|t| <= t*`.
3. `psi := lambda (Y'.Y')^(-1/2) G` satisfies `|psi| <= M |y|^(-3)` with
   `M = 2.1 lambda k1 Rq0^2 / c^2` (= 882 lambda Rq0^2 for `c = 1/20`, `k1 = 1.05`). `M` depends on `(lambda, c, k1, Rq0)` only,
   so on `(lambda, r0, Rq0)` through the explicit `c`, `k1`. It does not depend on `y`
   or on any distance `d`.
4. `Psi_p := p^6 psi(q, Y', p^2)` is holomorphic in `p` on `|p| <= sqrt(t*)` and
   `|Psi_p| <= M |p|^6 |y|^(-3)`.

## 3. Proof

**Part 1 (extension, joint holomorphy).** Fix `(q, Y')`. By H1 and H3, Taylor's
formula with integral remainder at `t = 0` gives, for `|t| <= T(y)`:

    F(t) = F(0) + t F'(0) + t^2 * integral_0^1 (1 - s) F''(s t) ds = t^2 * integral_0^1 (1 - s) F''(s t) ds.

(The disc is star-shaped about 0, so the segment `s t` stays in it. This is the
identity `F(t) = F(0) + F'(0) t + int_0^t (t - u) F''(u) du`, with `u = s t`. Valid
for any holomorphic function: differentiate in `t` along the segment twice.)
Define `G(q, Y', t) := integral_0^1 (1 - s) F''(s t; q, Y') ds`. Then `F = t^2 G`
for all `t`, so `G = F / t^2` for `t != 0`, and `G(0) = F''(0)/2`.

Joint holomorphy. `F` is jointly holomorphic on the open set `W` of H1, and the
partial derivative `F'' = d^2F/dt^2` is again jointly holomorphic on `W` (derivatives
of a holomorphic function of several variables are holomorphic). The set `W` is
star-shaped in `t` for each `(q, Y')`: if `(q, Y', t)` is in `W` then so is
`(q, Y', s t)` for `0 <= s <= 1`, because the disc of H1 contains the segment.
The integrand `(s; q, Y', t) -> (1 - s) F''(s t; q, Y')` is jointly holomorphic in
`(q, Y', t)` for each `s`, continuous in `(s, q, Y', t)`, and bounded on compact
subsets. A parameter integral over the compact interval `[0, 1]` of such a function
is holomorphic (differentiate under the integral, or Morera in each variable plus
continuity; Hartogs for the joint statement). This is J3. So `G` is holomorphic
jointly on `W`. No Riemann theorem is needed.

**Part 2 (maximum modulus).** Fix `(q, Y')` in `U`. `G(.; q, Y')` is holomorphic on
a neighbourhood of `|t| <= T`, `T = T(y)`. The maximum modulus principle gives
`max_{|t| <= T} |G| = max_{|t| = T} |G|`. On `|t| = T`, `G = F / t^2`, so by H2
`|G| = |F| / T^2 <= 2.1 / T^2`. Hence `|G| <= 2.1 / T^2` on the whole disc, and
since `t* <= T(y)` the disc `|t| <= t*` is inside it. Substitute `T = c|y|/Rq0`:
`2.1 Rq0^2 / (c^2 |y|^2)`.

This is the point of the step. If one used the disc of radius `t*` only, one would
get `2.1 / t*^2`, flat in `y`. Using the larger disc `T(y)` buys the factor `|y|^(-2)`.

**Part 3 (psi).** Multiply by H4: `|psi| <= lambda (k1 / |y|) 2.1 Rq0^2 / (c^2 |y|^2)
= M |y|^(-3)`.

**Part 4 (Psi_p).** `p -> p^2` is holomorphic and maps `|p| <= sqrt(t*)` into
`|t| <= t*`, inside the domain of `G`. So `psi(q, Y', p^2)` is holomorphic in `p`,
and so is `p^6 psi(q, Y', p^2)`. Its modulus is `|p|^6 |psi| <= M |p|^6 |y|^(-3)`.
Jointly in `(q, Y', p)` it is holomorphic as a composition. The relation
`Psi = p^2 lambda (Y'.Y')^(-1/2) F = p^6 psi` for real `p` is the identity
`F = t^2 G` times `p^2 = t`, `t^2 = p^4`. QED.

## 4. What this does and does not give

* **Quadrupole size.** The weights leaf computes `psi_0 = lambda alpha beta
  |q|^2 P2(cos theta) / |Y'|^3`, real, `|psi_0| <= lambda alpha beta |q|^2 / |Y'|^3`.
  The bound above has the same power `|y|^(-3)` and the same weight `|p|^6`. So the
  power of the outer distance is right and not improvable. But the constant is
  `Rq0^2`, the bound of `|q|^2` over the whole of `U` (strictly `(25/24)^2 Rq0^2`, as `|q| <= (1+1/24) Rq0`), not `|q|^2` at the point. The
  task text says "recovered up to constants". That is true with `Rq0^2` for
  `|q|^2`. To keep `|q|^2` itself one would also apply Schwarz in `q` (note: `F`
  vanishes at `q = 0`, since `f_c = 1` there and `alpha + beta = 1`, and at order
  two in `q` by the same cancellation), a separate lemma. Not shown here.
* **Not on `d`.** `M` has no `d`. Whether the later Cauchy bounds are `d`-free
  depends on the tube width in `Y'` being proportional to `|y|` (H4 check, J1).
  If the tube width were absolute, the Cauchy step in `Y'` costs `1/sigma0`, still
  `d`-free but not relative. That is the consumer's business.
* **Dependence on `c`.** The size of `M` is `Rq0^2 / c^2`. The lemma gives nothing
  if `c` is not an explicit constant from the branch lemma. The statement
  "`M` depends only on `(lambda, r0, Rq0)`" is true only if `c` and `k1` do. They
  depend on `r0, Rq0` and the real constants of the weights leaf.
* **Correction to the statement.** "`|G| <= 2.1/T(y)^2 = O(Rq0^2/|y|^2)`" has the
  constant `1/c^2` hidden in the O. And "holomorphic on `|t| <= T(y)`" must mean on
  a neighbourhood of the closed disc, else the boundary values in Part 2 need
  continuity up to the boundary. This is H1. With only the open disc, take
  `r < T` and let `r -> T`: the bound `2.1/r^2` passes to `2.1/T^2` on the open disc.
  At `|y| = r0` with `t* = T`, the closed disc `|t| <= t*` is then reached by
  continuity of `F` there. Same result.

## 5. Hand joins and what is not machine-checked

No program. Reason: chemlean has no complex analysis (no maximum modulus, no
holomorphy), so there is nothing a `.chem.py` could check but arithmetic of the
constants `2.1 / T^2` and `lambda k1 2.1 Rq0^2 / c^2`, which is one line of algebra
shown above. A program for it would add no assurance.

Unshown, named: (a) H1 to H4 (the branch lemma); (b) the textbook theorems of J3;
(c) the `Y'.Y'` lower bound relative to `|y|` (J1).
