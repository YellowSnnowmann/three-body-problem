# h6-shared-join-35-h-j-ivt: a continuous advance spread contains a quarter turn

Shared exact read-join **35** (an analytic rule, the intermediate value theorem; not a chemlean
rule). It closes, once, the step that
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md) uses
in section 4, lines 235 to 256: the advance `A` is continuous in the eccentricity `e`; its spread
over the band is at least `c0/p^3 >= 2 pi > pi > 0`; an interval of that length contains a value
`pi/2 + k pi`; hence `A mod pi` attains a quarter turn. The consumer's own line "Since `A` is
continuous in `e` (the slow data), `A mod pi` covers all of `[0, pi)`" is the join closed here.
Program: [h6-shared-join-35-h-j-ivt.chem.py](h6-shared-join-35-h-j-ivt.chem.py).

`uv run chemlean` on the program: `ok (7 theorems; resting 5 on assumptions)`.
`uv run chemlean --sorries` lists no sorry (exit 0).
`uv run ruff check` and `uv run ruff format --check` on the program: both clean.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** The rule and
its instance are fully proved below. There is no `sorry`, no open reduction, no missing case and
no *new* read join. The proof rests on two standard-analysis bases, stated in section A and C:
the least-upper-bound property and sequential continuity (which give the intermediate value
theorem, proved here), and continuous dependence of a `C^1` flow on its initial point along a
transverse section (which gives continuity of the advance). Chemlean cannot check either, so by
[H-CLOSURE](H-CLOSURE.md) the leaf is barred from strict closure exactly as every sibling
shared-join leaf and the consumer already are. The spread itself is the consumer's existing read
join **J-KEPLER**; this leaf does not add a join, it turns the consumer's one-line appeal into a
proved rule.

## The shared statement

**SJ35 (the IVT rule).** Let `u < v` be real, let `A : [u,v] -> R` be continuous, and suppose

    A(v) - A(u) >= L        for some    L >= pi > 0.

Then for every real `r` there is `e_*` in `[u,v]` with `A(e_*) = r + k pi` for some integer `k`;
that is, `A(e_*) = r` modulo `pi`. In particular, with `r = pi/2`, the value `A(e_*)` is a quarter
turn `pi/2 + k pi`. If `A(u) > A(v)` the same holds with `u` and `v` interchanged.

**SJ35-band (the instance the consumer uses).** On the band `B(d,V)` of
[r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 1, with `0 < d < 1/2` and `V > 0`, fix `p <= p0`
and take the segment on which `e = |A_ecc|` runs over the band's eccentricity range
`I_e = [e_-, e_+]` inside the fixed window `[d, 1-d]`, at fixed remaining slow entries, with the
eccentricity direction `phi = 0` and `v = 0`. Then:

1. the advance `e |-> A(e)` is continuous on `I_e`;
2. its spread on `I_e` obeys `A(e_+) - A(e_-) >= c0/p^3`, with `c0 > 0` fixed (depending only on
   the band data `d, b0, b1, K`), and for `p` below a fixed threshold this is at least
   `2 pi > pi > 0`;
3. hence some point of the band has `s = X Y1 = 0`, `phi in pi Z`, `v = 0` (the saddle of the
   slow field (5)) and advance a quarter turn `pi/2 + k pi`.

Part 3 uses SJ35 with `r = pi/2`; the direction `phi = 0` makes `Y1 = 0`, so `s = X Y1 = 0`.

**What the rule does not claim.** It says nothing about `A` outside the interval, about the sign
of `A(v)-A(u)`, or about uniqueness: an interval longer than `pi` contains a quarter turn, in
fact one representative of every residue, but not necessarily only one. It does not prove the
spread; that is the consumer's J-KEPLER, checked in section C.3.

## Consumer

Only one consumer is listed in the task.

* **h4-k4-cnew-physical-per-circuit-impossible**. **Read in full this pass** (500 lines). The
  relevant passages are:
  * section 1, part (iii): "On the band there is a slow point with `s = 0` and `A` a quarter turn,
    and there the both-signs conclusion holds from the slow drift at the saddle alone";
  * section 4, lines 235 to 256: the quarter-turn paragraph. It derives
    `A = 2 pi/(p^3 sqrt(K) (1-e^2)^(3/2)) (1 + O(p^2))` from the outer-Kepler limit and the
    ellipse integral (J-KEPLER), bounds `range(A) >= Theta(p^-3) >> pi`, and concludes: "Since
    `A` is continuous in `e` (the slow data), `A mod pi` covers all of `[0, pi)` and attains
    `pi/2`." This sentence is the implicit join the reviewer flagged as (b);
  * section 5, the pointwise impossibility at the saddle: `s = X Y1 = 0`, `phi in pi Z`, `v = 0`,
    `D0 v* = O(p^3)`, and the advance a quarter turn.

The consumer's instance is SJ35-band. Its `A` is the circuit advance of section 1; its `e` is
`|A_ecc|` with `A_ecc = X f + Y1 g`; its band is `B(d,V)`; its `s` is `X Y1`; its slow field is
note 183 (5) `phi' = v`, `v' = Lambda X Y1`, whose fixed point at `s = 0`, `v = 0` is the saddle
of section 5. The spread `>= c0/p^3 >= 2 pi` is its own computed length bound; the remaining
content, that a continuous function with that spread attains a quarter turn, is SJ35. **No
consumer statement changes, no hypothesis is added, and nothing is weakened.** The consumer's
sentence is upgraded from a read join to a proved consequence.

## Sources actually read

* **The consumer**, [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full** this pass, including sections 1 to 12, its join list, its checks section, and
  its program header and quarter-turn theorems
  (`the_kepler_period_spread_makes_the_advance_spread_exceed_pi`,
  `the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing`).
* [Note 183](../notes/183-b-polar-torque.md): sections 1 to 3, **read**. Section 1: the band
  `0 < b0 <= -B/p^2 <= b1 < K/2`, `0 < |A| < 1`; `p, K, rho, gamma, nu`; `H = |h|`,
  `H = sqrt(K)/p + O(1)`; the normal form (1) with all coordinates referring to it and its
  uniform-derivative error statement; "In the stated band a revolution takes `O(p^-3)` time."
  Section 2: the frame `k, m, c, l, f, g, i`, `A = X f + Y1 g`, `N = x f + y g`,
  `phi = arg(X + i Y1)`, `W = 1 + X x + Y1 y`, soon `R = Q/W`. Section 3 and the end of section 2:
  the slow field (5) `phi' = v`, `v' = Lambda X Y1`, `Lambda > 0`, with "at either alignment
  `phi = 0` or `pi` the derivative of `X Y1` in `phi` is `|A|^2`". Section 4 of note 183 was not
  read; nothing rests on it.
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md): section 1, **read** (lines 1 to 95). The domain
  `B(d,V)`: `0 < b0 <= -B/p^2 <= b1 < K/2`, `|u| <= K`, `d <= |A| <= 1 - d`, `|v_new| <= V`,
  `0 < p <= p0(d,V)`; `A = X f + Y1 g`; `phi = arg(X + i Y1)`; the band is the J-source of the
  rows leaf.
* [h6-shared-join-33-h-j-band](h6-shared-join-33-h-j-band.chem.py): the program header, **read**.
  It records the same window `d <= e <= 1-d` as the band J-source and its exact ordered-field
  consequences; the band is not derived from note 183's looser `0 < |A| < 1`, it is declared as
  the J-source. This leaf reuses that declaration; it does not re-prove it.
* [h6-shared-join-8-h-kepler-ellipse-invariant](h6-shared-join-8-h-kepler-ellipse-invariant.md)
  (KI 2 to KI 4) and
  [h6-shared-join-9-h-kepler-third-law](h6-shared-join-9-h-kepler-third-law.md) (the statement):
  the headers and the stated invariants, **read**. They corroborate the two Kepler inputs used in
  section C.3: `1 - e^2 = H^2/(K a)` (equivalently `e^2 = 1 + 2 B H^2/K^2`) and the period
  `2 pi a^(3/2)/sqrt(K)`. Both are proved tree theorems; the consumer's own read is J-KEPLER.
* [h6-shared-join-19-h-t-continuity](h6-shared-join-19-h-t-continuity.md): header, shared
  statement, and its analysis-base section, **read** for the form of a continuity shared join.
* [h6-shared-join-34-h-j-spread](h6-shared-join-34-h-j-spread.chem.py): the program header,
  **read after the first draft**. It computes the same endpoint factor `f(e) = (1-e^2)^(-3/2)`
  and its positive difference `c(d)` independently. This leaf does not rest on it; it keeps the
  short computation (C.3) so the IVT rule is readable on its own.
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure rule and the second-agent requirement.
* Chemlean's [language.md](../../../chemlean/docs/specs/language.md): **read**, before writing
  the program.
* No outside paper or textbook. The IVT and the ceiling step are proved in section A. No float
  run.

## Joins made by reading

The leaf introduces **no new read join**. The statements it uses are of three kinds.

* **The band and its window** (`d <= e <= 1 - d`, `e` a slow coordinate). This is the J-source
  already declared by [h6-shared-join-33-h-j-band](h6-shared-join-33-h-j-band.chem.py) and by
  r3-k4-cnew-rows section 1, and already used by the consumer's section 4. It is a hypothesis of
  the instance, not a claim proved here.
* **J-KEPLER**, the consumer's existing read join: the outer-Kepler limit of note 183 (1) and
  the ellipse integral give `A = 2 pi/(p^3 sqrt(K) (1-e^2)^(3/2)) (1 + eta(e))` with
  `|eta(e)| <= C p^2` uniformly on the compact band. Read from note 183 (1), (2), and from the
  consumer's own J-KEPLER paragraph. Section C.3 uses it and nothing more; it is not a new join,
  it is the consumer's.
* **Standard analysis**, stated in sections A and C: the least-upper-bound property and
  sequential continuity (the IVT); the floor/ceiling property of the integers (the Archimedean
  step); and continuous dependence of the flow and the Poincaré return map on the initial point
  along a transverse section. These are the analysis base B1 to B3 of section F. They are not
  readings of any note or leaf.

## A. The IVT rule

### A.1 The sign-change form

**Lemma A.1.** Let `F : [u,v] -> R` be continuous and `F(u) <= 0 <= F(v)` (or `F(v) <= 0 <= F(u)`).
Then there is `x` in `[u,v]` with `F(x) = 0`.

*Proof.* If `F(u) = 0` or `F(v) = 0` we are done, so assume `F(u) < 0 < F(v)`. Let

    S = { x in [u,v] : F(x) < 0 }.

`S` is nonempty (`u` belongs) and bounded above (`v`), so `x_* := sup S` exists in `[u,v]` by the
least-upper-bound property (B0). Since `x_*` is the supremum, there is a sequence `s_n` in `S` with
`s_n -> x_*`. Each `F(s_n) < 0`, so by sequential continuity `F(x_*) <= 0`. If `x_* = v`, then
`F(x_*) = F(v) > 0`, contradicting `F(x_*) <= 0`; so `x_* < v`. Take a sequence `t_n` with
`x_* < t_n <= v` and `t_n -> x_*`. Every `t_n` exceeds the supremum of `S`, so `t_n` is not in `S`
and `F(t_n) >= 0`; continuity gives `F(x_*) >= 0`. Hence `F(x_*) = 0`. `[]`

The same argument with `-F` covers the reversed signs. This is the only place the completeness of
`R` is used. No derivative, no mean value theorem, and no connectedness of an image is assumed.

### A.2 Every residue is attained

**Lemma A.2.** Let `A : [u,v] -> R` be continuous and `A(v) - A(u) >= L >= pi > 0`. Then for every
real `r` there are `x` in `[u,v]` and an integer `k` with `A(x) = r + k pi`.

*Proof.* Reversing the roles of `u` and `v` if needed, write `A_0 = A(u) <= A(v) = A_1`. Fix `r`.
By the ceiling property of the integers (B1) applied to `c = (A_0 - r)/pi`, there is an integer
`k` with

    k - 1 < (A_0 - r)/pi <= k .

Multiplying by `pi > 0` gives `r + (k-1) pi < A_0 <= r + k pi`. Put `t = r + k pi`. Then `t >= A_0`.
The strict left inequality also gives `A_0 - r > (k-1) pi`, hence

    t = r + k pi < A_0 + pi <= A_0 + L <= A_1 .

Thus `t` lies in the value interval `[A_0, A_1]`. Apply Lemma A.1 to `F = A - t` on `[u,v]`:
`F(u) <= 0 <= F(v)`, so some `x` has `A(x) = t = r + k pi`. `[]`

Taking `r = pi/2` gives SJ35: a quarter turn is attained. Since `r` is arbitrary, `A mod pi` is
onto `[0, pi)`; the consumer's stronger sentence "covers all of `[0, pi)`" is exactly Lemma A.2.
The strict inequality `t < A_1` shows the attained point is not excluded by an endpoint value.

### A.3 The arithmetic the proof feeds on

The proof uses only two ordered-field facts, both checked by the program:

* **Target placement.** `a <= t`, `t < a + pi`, and `a + pi <= b` imply `a <= t < b`
  (`a_target_above_the_lower_end_lies_below_the_upper_end`). Here `a = A_0`, `b = A_1`.
* **Spacing.** `(r + (k+1) pi) - (r + k pi) = pi` for all real `r, k, pi`
  (`the_targets_are_exactly_pi_apart`).
* **Quarter-turn value.** At `A = pi/2 + k pi` the double cosine is `cos(2A) = -1`
  (`a_quarter_turn_advance_has_double_cosine_minus_one`, exact at the rational turns `k = 0..4`).
  The identity for every integer `k` is the addition formula `cos(x + 2 pi k) = cos x`; the
  program's `turn(1/2 + k)` is the exact algebraic `exp(2 pi i (1/2+k)) = -1`, which is a spot
  check, not the proof for every real angle. Section 3 of the consumer already proves the sign
  consequence `cos 2A = -1 < 1`; this leaf does not need more.

## B. The arithmetic of the spread

The consumer's length bound is `c0/p^3 >= 2 pi`, obtained from `p^3 (2 pi) <= c0` with `c0 > 0`,
`p > 0`. The program checks:

* `the_advance_spread_is_at_least_two_pi`: `p^3 (2 PI) <= c0` and `p > 0` give `c0/p^3 >= 2 PI`;
* `the_advance_spread_is_at_least_pi_and_positive`: the same hypotheses give `c0/p^3 >= PI` and
  `c0/p^3 > 0`;
* `two_pi_exceeds_pi_and_pi_is_positive`: `PI > 3` gives `2 PI > PI > 0`.

So the spread supplied to SJ35 is `>= c0/p^3 >= 2 pi > pi > 0`. The rule needs only `>= pi`; the
factor two is unused slack. The program does not and cannot prove the intermediate value theorem,
and it does not claim to: it checks the exponent count the task names, and the placement and
spacing arithmetic.

## C. The instance on the band

### C.1 The eccentricity range is a fixed interval of positive length

The band `B(d,V)` is the domain of r3-k4-cnew-rows section 1. On it `d <= e = |A_ecc| <= 1 - d`
with `d > 0`, and the outer energy obeys `0 < b0 <= -B/p^2 <= b1 < K/2`. For the osculating outer
Kepler ellipse the eccentricity, energy and angular momentum are tied by the exact invariant

    e^2 = 1 + 2 B H^2 / K^2 ,        H = |h|,                                         (C.1)

the `K`-normalized form of KI 2 of
[h6-shared-join-8-h-kepler-ellipse-invariant](h6-shared-join-8-h-kepler-ellipse-invariant.md)
(`1 - e^2 = H^2/(K a)`, `a = -K/(2B)`). With `H = sqrt(K)/p + O(1)` (note 183 section 1) and
`B = -b p^2`, `b in [b0,b1]`,

    e^2 = 1 - 2 b/K + O(p) .                                                        (C.2)

So as `b` runs over the fixed interval `[b0,b1]`, `e` runs over a fixed interval
`I_e = [e_-,e_+]` with `e_+ - e_- >= delta_e := (b1-b0)/(2K) > 0` for all small `p`, and
`I_e` lies in the window `[d,1-d]` (the consumer's section 4 sentence that the band constrains
`e` to that window). By (C.2), `de/db <= -1/(2K) < 0` for all small `p` (the `O(p)` term has
bounded derivative), so `b |-> e(b)` is continuous and strictly decreasing, and `e` is a genuine
continuous slow coordinate on the segment. This uses only the band J-source and the Kepler
relation already inside J-KEPLER; it is not a new join.

### C.2 The advance is continuous in `e`

The advance between consecutive sections is the accumulated phase

    A = lam_1 - lam_0 = int_0^{T} n(z(s)) ds ,

where `T` is the return time to the section `theta = 0 mod 2 pi` and `z` the true orbit. In the
coordinates of note 183 (1) the normal form is a finite composition of time-one maps of smooth
generators on a fixed tube (the setting of
[h6-shared-join-19-h-t-continuity](h6-shared-join-19-h-t-continuity.md) sections B and C), so the
flow is `C^1` in the initial point. The section is transverse: `d theta/dt = n = 1 + O(p^2)` is
bounded below by `1/2` for small `p`. By the analysis base B2 (continuous dependence on initial
data, and the implicit function theorem for a transverse return time) the return time `T` and the
return phase `A` are continuous on the compact band `B(d,V)`.

The eccentricity `e = |A_ecc|` is continuous in the slow data, and `d <= e` keeps it away from
zero. Restrict to the segment `e |-> (X, Y1) = e (cos phi_0, sin phi_0)` at `phi_0 = 0`, fixed
`u, theta` and `v = 0`. This segment lies in `B(d,V)` by the window and the choice of the free
remaining slow entries. The composite `e |-> A(e)` is continuous on `I_e`. This is the consumer's
"`A` is continuous in `e` (the slow data)", now derived from B2 and transversality rather than
read.

### C.3 The spread is `Theta(p^-3)` with a fixed constant

On the band, J-KEPLER (note 183 (1), (2); the consumer's own read) gives

    A(e) = T_K(e) (1 + eta(e)),     T_K(e) = 2 pi / (p^3 sqrt(K) (1 - e^2)^(3/2)) ,
    |eta(e)| <= C p^2 ,                                                             (C.3)

uniformly on the compact band, `C` depending only on the band data (note 183 section 1: the
error estimates hold with uniform derivatives on the compact band). Let
`f(e) = (1 - e^2)^(-3/2)`. On `[d, 1-d]`,

    f'(e) = 3 e (1 - e^2)^(-5/2) >= 3 d (d(2-d))^(-5/2) =: m_1 > 0 ,
    f(e) <= (d(2-d))^(-3/2) =: M_1 .                                                (C.4)

Hence, with `e_+ > e_-` the ends of `I_e` and `delta_e` from C.1,

    A(e_+) - A(e_-)
      >= (2 pi/(p^3 sqrt(K))) [ f(e_+) - f(e_-) ] - 2 C p^2 (2 pi/(p^3 sqrt(K))) M_1
      >= (2 pi/(p^3 sqrt(K))) [ m_1 delta_e - 2 C M_1 p^2 ] .                       (C.5)

Choose `p_1 > 0` with `2 C M_1 p_1^2 <= m_1 delta_e / 2`. For `0 < p <= p_1`,

    A(e_+) - A(e_-) >= (2 pi/(p^3 sqrt(K))) (m_1 delta_e / 2) =: c0 / p^3 ,
    c0 := (pi m_1 delta_e)/sqrt(K) ,                                                (C.6)

and `c0` depends only on `d` and `K` (through `b0,b1,d,C`), not on `p` or `V`. Then choose
`p_2 > 0` with `c0/p_2^3 >= 2 pi`, i.e. `p_2^3 <= c0/(2 pi)`. For
`0 < p <= min(p0, p_1, p_2)`,

    A(e_+) - A(e_-) >= c0/p^3 >= 2 pi > pi > 0 .                                    (C.7)

This is the consumer's `range(A) >= Theta(p^-3) >> pi`, with the `(1 - o(1))` made explicit and
the constant fixed. The program checks exactly the last step (`c0/p^3 >= 2 PI`) and the chain
`2 PI > PI > 0`; the epsilon estimate (C.5) is hand analysis.

### C.4 The quarter turn at the saddle

Now apply Lemma A.2 on the interval `[e_-, e_+]`, where `A` is continuous by C.2 and the spread
obeys (C.7). Take `r = pi/2`. There is `e_*` in `I_e` and an integer `k` with

    A(e_*) = pi/2 + k pi .                                                          (C.8)

At the corresponding band point, the direction was fixed at `phi_0 = 0`, so `Y1 = 0` and

    s = X Y1 = 0 ,        phi = arg(X + i Y1) = 0 in pi Z ,        v = 0 .          (C.9)

The slow field (5) of note 183 has `phi' = v = 0` and `v' = Lambda X Y1 = 0` there, so this is
its fixed point, the saddle of the consumer's section 5. The advance being a quarter turn means
`cos 2A = -1 < 1`, the non-degenerate case the consumer's section 3 uses; by section 3 at the two
inner phases `lam_0 = 0` and `lam_0 = pi/2` the bracket `B` takes the values `-2` and `+2`. That
downstream use is not part of this leaf; it is the consumer's.

## D. What is covered, and what is not claimed

**Covered.** The consumer's section 4 sentence "Since `A` is continuous in `e` (the slow data),
`A mod pi` covers all of `[0, pi)` and attains `pi/2`" is now two proved pieces: continuity in
`e` (C.2, from the analysis base B2) and the IVT rule (A.2, from B0 and B1), fed by the
consumer's own spread (C.3, J-KEPLER). Section 5's saddle point `s = 0`, `phi in pi Z`, `v = 0`
is the point (C.9). The instance matches the consumer's symbols exactly: its advance `A`, its
`e = |A_ecc|`, its band `B(d,V)`, its `s = X Y1`, its slow field (5).

**Not claimed.**
1. The band geometry is not proved: it is the J-source of h6-shared-join-33 and r3-k4-cnew-rows
   section 1, already used by the consumer.
2. The outer-Kepler limit and the ellipse integral are not re-derived: they are J-KEPLER, the
   consumer's existing read join. Section C.3 only makes its `O(p^2)` uniform and its constant
   fixed.
3. This is not strict closure. The analysis base (completeness and continuity of the flow) is not
   machine-checkable, and no independent second agent has re-read this leaf. By H-CLOSURE that
   is the remaining bar, exactly as for the consumer and every sibling shared-join leaf.
4. Nothing is claimed outside the compact band, at large `p`, or about the number of quarter-turn
   points.

## E. The kernel of the rule, without the instance

If a reader wants only the reusable statement: SJ35 is Lemma A.2. It needs three things, all
stated: a continuous real function on a closed interval; a spread of its values of length at
least `pi`; and nothing else. The proof is the least-upper-bound argument of A.1 plus the ceiling
step of A.2. The spread `c0/p^3 >= 2 pi` enters only through C.7, to produce the hypothesis
`L >= pi` of Lemma A.2.

## F. Analysis base

* **B0.** Every nonempty subset of `R` bounded above has a least upper bound.
* **B1.** For every real `c` there is a unique integer `k` with `k - 1 < c <= k` (the ceiling
  property), and `pi > 0`. Used for the target `t = r + k pi`.
* **B2.** A `C^1` vector field on an open set has a `C^1` local flow; the flow depends
  continuously on the initial point and the time; and the return time and return map of a
  transverse section are continuous on a compact set of initial data with a positive
  transversality margin.
* **B3.** Sequential continuity: a continuous `F` maps a convergent sequence to a convergent
  sequence with the limit `F` of the limit. Used in A.1.

None of B0 to B3 is a statement of this tree; each is standard analysis. They are stated so the
bar to strict closure is visible and not hidden.

## Checks

```sh
uv run chemlean three_bodies/leaves/h6-shared-join-35-h-j-ivt.chem.py
#   ok (7 theorems; resting 5 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h6-shared-join-35-h-j-ivt.chem.py
#   ok (7 theorems; resting 5 on assumptions)   -- no sorry listed
uv run ruff check three_bodies/leaves/h6-shared-join-35-h-j-ivt.chem.py
#   All checks passed!
uv run ruff format --check three_bodies/leaves/h6-shared-join-35-h-j-ivt.chem.py
#   1 file already formatted
```

The program checks, on exact arithmetic with no floats: the spread `c0/p^3 >= 2 PI >= PI > 0`
from `p^3 (2 PI) <= c0`; the target placement `a <= t < a + PI <= b => a <= t < b`; the exact
spacing of targets; and `cos(2A) = -1` at quarter turns, spot-checked at exact rational turns.
The full pytest suite and `general_theorem.chem.py --sorries` were not run: this leaf imports
nothing and edits nothing but its two owned files. Only those two files were written; nothing was
committed.
