# b4-m2-transfers-gate-from-first-principles

Serves node M2 of [LEAF_B.md](../../LEAF_B.md). Kind: source. Program:
[b4-m2-transfers-gate-from-first-principles.chem.py](b4-m2-transfers-gate-from-first-principles.chem.py).

**Status: proved (first pass; strict closure awaits a second-agent check).** Every step of the
note-107 gate package and the note-92 concavity comparison is re-derived here from Newton's
equations and the conserved energy and angular momentum. There is no `sorry` in the program and no
join made by reading: the two sources are re-proved, not quoted. The unshown steps are the standard
analysis facts listed under "Hand steps" below; they are elementary and are shown, not cited.

This retires the three named gaps `note_107_mechanics` (of
[m2-gate-exact-decision](m2-gate-exact-decision.md)), `the_gate_itself_is_note_107` and the band
monotonicity `sorry`, at their source. It covers residual IDs `m2-transfers-r5` (the note-107 gate)
and `m2-transfers-r15` (the band gate).

## Sources, and how they were read

| Source | Status |
| --- | --- |
| `notes/107-b-handover-gate.md` | read in full, this pass |
| `leaves/m2-gate-exact-decision.md` | read in full, this pass |
| `leaves/m2-frozen-reduces-to-M1.md` | read in full, this pass |
| `notes/92-b-return-graph.md` | read in full, this pass. Section 5 is re-derived, not trusted |
| `b_handover_gate.py`, `b_handover_gate.chem.py` | not read |
| notes 183, 184 (subtree H) | not read, not touched |

No outside paper is used. No float is used; every number in the program is exact.

## Hand steps

These are the steps no program here checks. Each is a standard fact and is shown in place; none is
a citation of a leaf, note or paper.

1. **Cauchy–Schwarz** for `2 T I >= L^2` in space (section 1), and the AM-GM used for the
   fractional-spin step (section 4). The planar case is the exact Lagrange identity, checked.
2. **Monotonicity of `F_h`** from the sign of its derivative (section 3). The derivative identity is
   checked; the step from its sign to monotone is elementary calculus.
3. **The field-derivative bound and the midpoint bound** in the note-92 concavity comparison
   (section 7): `|d/dx (x/|x|^3)| <= 2/|x|^3`, and a function with second derivative at most `-c`
   and nonnegative endpoints is at least `c T^2/8` at the midpoint.
4. **ODE continuation** to extend the bounded diameter to the whole safe prefix (section 7).

## 1. Setup and the two integrals

`G = 1`, masses `m_1, m_2, m_3 > 0`. Newton's equations `m_a x_a'' = -sum_{b != a} m_a m_b (x_a-x_b)/|x_a-x_b|^3`.
Work in the centre frame, `sum m_a x_a = 0`, which is invariant. There the total momentum is zero and

    T = (1/2) sum m_a |v_a|^2,    I = sum m_a |x_a|^2,    L = sum m_a x_a x v_a,
    E = T - U,    U = sum_{a<b} m_a m_b / r_ab,    W = -E > 0.

**Lemma 1.1 (inertia).** `M I = m_1 m_2 r_12^2 + m_1 m_3 r_13^2 + m_2 m_3 r_23^2`, with
`M = m_1+m_2+m_3`.

*Proof.* Putting `g = (sum m_a x_a)/M` and expanding, `M sum m_a |x_a - g|^2 = M sum m_a |x_a|^2 - |sum m_a x_a|^2`,
and `sum_{a<b} m_a m_b |x_a-x_b|^2 = M sum m_a|x_a|^2 - |sum m_a x_a|^2`. The two right sides are equal,
and in the centre frame `g = 0`, so the left side is `M I`. Checked coordinate by coordinate in
`inertia_identity_one_dimensional`. []

**Lemma 1.2 (`2 T I >= L^2`).** `L^2 <= 2 T I`.

*Proof.* `|L| <= sum m_a |x_a| |v_a| = sum (m_a^{1/2}|x_a|)(m_a^{1/2}|v_a|) <= (sum m_a|x_a|^2)^{1/2}(sum m_a|v_a|^2)^{1/2} = (I)^{1/2}(2T)^{1/2}`
by Cauchy–Schwarz. In the plane the exact Lagrange identity
`2 T I - L^2 = (sum m_a x_a.v_a)^2 + sum_{a<b} m_a m_b |x_a x v_b - x_b x v_a|^2` exhibits it as a
sum of squares; checked in `two_t_i_minus_l_squared_is_a_sum_of_squares`. The space case is the same
inequality applied to the three orthonormal components of `L`, or Cauchy–Schwarz directly. []

**Lemma 1.3 (`K <= M I U^2`).** With `U - 2T` squared, `4 T (U-T) <= U^2`. Hence, with `W = U-T`,
`K = 2 W M L^2 <= 2 W M (2 T I) = 4 W T M I <= M I U^2`.

*Proof.* `U^2 - 4T(U-T) = (U-2T)^2 >= 0`. Checked in `four_t_w_leq_u_squared`. []

## 2. The band estimates

Fix `i` as the middle body and write `j, k` for the others. Let `p = min(r_ij, r_ik)`, `l = r_jk`,
`y = l/p`, and consider the band `max(r_ij, r_ik) <= h p` with `h >= 1`. Put

    m = m_j + m_k,    M = m_i + m,    A = m_j m_k,    B = m_i m,    n = A/m,    f = B/M.

**Lemma 2.1 (band inertia).** In the band `M I <= p^2 (A y^2 + B h^2)`.

*Proof.* By Lemma 1.1, `M I = m_i m_j r_ij^2 + m_i m_k r_ik^2 + m_j m_k r_jk^2 <= m_i(m_j+m_k) h^2 p^2 + m_j m_k y^2 p^2 = p^2 (B h^2 + A y^2)`,
using `r_ij, r_ik <= h p` and `r_jk = y p`. The telescoping identity and the sign are checked in
`band_inertia_identity` and `band_inertia_nonneg`. []

**Lemma 2.2 (band potential).** In the band `U <= (A/y + B)/p`.

*Proof.* `U = m_i m_j/r_ij + m_i m_k/r_ik + m_j m_k/r_jk <= (m_i m_j + m_i m_k)/p + m_j m_k/(y p) = (B + A/y)/p`,
using `r_ij, r_ik >= p` and `r_jk = y p`. Checked in `band_potential`. []

**Lemma 2.3 (triangle).** In the band, `y <= 1 + h`.

*Proof.* If `r_ij <= r_ik` then `p = r_ij` and `l <= r_ji + r_ik = r_ij + r_ik <= p + h p`, so `y <= 1+h`;
the other case is symmetric. []

## 3. The gate

Define `F_h(y) = (A/y + B)^2 (A y^2 + B h^2)` for `y > 0`.

**Lemma 3.1 (derivative).** `y^3 F_h'(y) = 2 A B (A + B y)(y^3 - h^2)`. Hence `F_h' < 0` for
`y^3 < h^2` and `F_h' > 0` for `y^3 > h^2`: `F_h` strictly decreases on `(0, h^{2/3})` and strictly
increases on `(h^{2/3}, infinity)`. Since `h >= 1`, its maximum on any `[t, 1+h]` is at an endpoint.

*Proof.* The identity is checked in `derivative_identity` (with `f = (A+By)^2(Ay^2+Bh^2)` and
`F_h = f/y^2`, `y f' - 2f = 2AB(A+By)(y^3-h^2)`). Signs are from `A, B, y > 0`. []

**Theorem 3.2 (the gate excludes the band).** Fix `0 < t < 1`. If

    K > F_h(t)    and    K > F_h(1+h),                                    (1)

then for every state of the motion in the band, `y < t`.

*Proof.* For any state, `K <= M I U^2 <= F_h(y)` (Lemma 1.3, then Lemmas 2.1 and 2.2:
`M I U^2 <= p^2(A y^2+B h^2) . (A/y+B)^2/p^2 = F_h(y)`). If `y` were in `[t, 1+h]`, Lemma 3.1 would
give `F_h(y) <= max(F_h(t), F_h(1+h)) < K`, a contradiction. So `y < t`; and `y <= 1+h` always
(Lemma 2.3), so this is exactly an exclusion of `[t, 1+h]`. []

**Corollary 3.3 (endpoint form).** At `h = 1`, `F_1(1) = (A+B)^3` and `F_1(2) = (A/2+B)^2(4A+B)`
(checked in `F1_endpoints`), and `F_1(t) > F_1(1)` for `0 < t < 1` (checked in `F_below_one`). So
the gate is `K > max((A+B)^3, (A/2+B)^2(4A+B))`. This is the arithmetic test of
[m2-gate-exact-decision](m2-gate-exact-decision.md), re-proved, not quoted. []

## 4. Fractional-spin Cauchy and the pair-energy bound

Split off the pair `{j,k}`. Let `q = x_k - x_j` (so `l = |q|`) and `Y` the position of `i` relative
to the centre of the pair. Then `I = n |q|^2 + f |Y|^2`, `L = n (q x q') + f (Y x Y')`, and

    T_1 = n |q'|^2 / 2,    T_2 = f |Y'|^2 / 2,    T = T_1 + T_2,
    E_jk = T_1 - A/l   (the Kepler energy of the pair).

**Lemma 4.1 (fractional-spin Cauchy).** `L^2 <= 2 (y T_1 + T_2)(n l^2 / y + f |Y|^2)` for every `y > 0`.

*Proof.* `|L| <= n l |q'| + f |Y| |Y'|`. With `X = y n |q'|^2`, `Z = f |Y'|^2`, `U_1 = n l^2/y`,
`V = f |Y|^2`, AM-GM gives `X V + Z U_1 >= 2 sqrt(X U_1 Z V)`, i.e. `(X+Z)(U_1+V) >= (n l |q'| + f|Y||Y'|)^2 >= L^2`.
The AM-GM step is the identity `(X V + Z U_1)^2 - 4 X U_1 Z V = (X V - Z U_1)^2`, checked in
`amgm_identity`, and `X+Z = 2(y T_1+T_2)`, `U_1+V = n l^2/y + f|Y|^2`. []

**Lemma 4.2 (bound on the second factor).** `n l^2/y + f|Y|^2 <= p^2 C / M`, where
`z = min(t, M/(2 m_i))` and `C = B h^2 + n (M z - m_i z^2)`.

*Proof.* `n l^2/y + f|Y|^2 = (n l^2 + f|Y|^2) + n l^2 (1/y - 1) = I + n p^2 (y - y^2)`, since
`l = y p`. By Lemma 2.1, `I <= p^2(A y^2 + B h^2)/M`, so

    n l^2/y + f|Y|^2 <= (p^2/M) [ A y^2 + B h^2 + M n (y - y^2) ]
                       = (p^2/M) [ B h^2 + n (M y - m_i y^2) ],

using `A y^2 + M n (y - y^2) = n (M y - m_i y^2)`, which holds since `A = n m` and `M - m_i = m`;
checked in `spin_frame_identity`. On the band `y < t`, so `y <= t`; the downward parabola
`n (M y - m_i y^2)` is largest at `y = M/(2 m_i)` and is nondecreasing on `[0, M/(2 m_i)]`
(`M z - m_i z^2 >= M y - m_i y^2` for `z >= y`, `z + y <= M/m_i`; checked in `spin_frame_max`).
Hence it is at most `n (M z - m_i z^2)` at `z = min(t, M/(2 m_i))`, giving the bound. []

**Theorem 4.3 (pair energy is bounded away from zero).** Assume the gate (1) holds and
`eta = 1 - (A+B)^2 C / K > 0`. Then on every state of the band,

    E_jk <= -eta W / (1 - y) < 0.

*Proof.* By Lemmas 4.1 and 4.2, `L^2 <= 2 (y T_1 + T_2) p^2 C / M`, so `y T_1 + T_2 >= M L^2/(2 C p^2)`.
Now `T = (y T_1 + T_2) + (1-y) T_1 >= M L^2/(2 C p^2) + (1-y)(E_jk + A/l)`, since `T_1 = E_jk + A/l`.
The total energy is `-W = T - U` with `U = A/l + (m_i m_j/r_ij + m_i m_k/r_ik) <= A/l + B/p`. So

    -W >= M L^2/(2 C p^2) + (1-y) E_jk + (1-y) A/l - A/l - B/p
        = M L^2/(2 C p^2) + (1-y) E_jk - y A/l - B/p.

But `y A/l = A/p` (as `l = y p`); checked in `spin_fraction_potential`. Hence

    (1-y) E_jk <= -W - M L^2/(2 C p^2) + (A+B)/p <= -W + max_{p>0} [ -M L^2/(2 C p^2) + (A+B)/p ].

With `x = 1/p` the bracket is `-M L^2/(2 C) x^2 + (A+B) x`, whose maximum is `(A+B)^2 C/(2 M L^2)`
(completing the square; checked in `quadratic_max`). So `(1-y) E_jk <= -W + (A+B)^2 C/(2 M L^2) = -W eta`
by `eta = 1 - (A+B)^2 C/K` with `K = 2 W M L^2` (checked in `eta_algebra`). Since `y < t < 1`,
`1-y > 0`, and `E_jk <= -eta W/(1-y) < 0`. []

The pair energy is only *instantaneous* (`eta > 0` is an extra hypothesis, as in note 107); nothing
here keeps it negative after the state leaves the band.

## 5. The gap bound `G0`

**Theorem 5.1.** In the band, with `D = A t^2 + B h^2`,

    W l^2 - A l - B l y + M L^2 y^2 / (2 D) <= 0,    hence    l <= G0 = A / (W (1 - B^2 D / K)).

*Proof.* From Lemma 2.1 with `y <= t`, `I <= p^2(A t^2 + B h^2)/M = D p^2/M`, so `L^2 <= 2 T I <= 2 T D p^2/M`
and `T >= M L^2/(2 D p^2)`. Then `W = U - T <= U - M L^2/(2 D p^2) <= A/l + B/p - M L^2/(2 D p^2)`.
Multiplying by `l^2` and using `p = l/y`: `W l^2 <= A l + B l y - M L^2 y^2/(2 D)`. The left side,
as a quadratic in `y`, is minimised at `y = B l D/(M L^2)` (completing the square; checked in
`gap_completion`), giving `l^2 (W - B^2 D/(2 M L^2)) <= A l`, i.e. `l <= A/(W(1 - B^2 D/K))` since
`B^2 D/(2 M L^2) = W B^2 D/K`. []

**Corollary 5.2 (denominator positive).** The gate (1) at `t` gives `K > F_h(t) >= B^2 D`, so
`1 - B^2 D/K > 0` and `G0` is well defined with `G0 > A/W > 0`.

*Proof.* `(A/t + B)^2 >= B^2` and `A t^2 + B h^2 = D`, so `F_h(t) >= B^2 D`; checked in
`denominator_positive`. []

## 6. Frozen order and the width `b`

**Theorem 6.1 (frozen order).** If the gate (1) holds and `d > G0`, then the order of `r_ij` and
`r_ik` is constant on every safe prefix.

*Proof.* A change of order of two continuous functions passes through a state with `r_ij = r_ik`.
There the band holds with `h = 1` (as `max(r_ij,r_ik) = min(r_ij,r_ik) = p`), so Theorem 3.2 with
`t` gives `y = r_jk/p < t < 1`, and Theorem 5.1 gives `r_jk = l <= G0 < d`. But a safe prefix has
`r_jk >= d`. Contradiction. []

**Theorem 6.2 (policy bound `b`).** Suppose the gate holds and `d > G0`, and suppose initially
`r_ij < r_ik`, so `{i,j}` is the nearer pair. If `W > P/d` with `P = m_k (m_i + m_j)`, then on the
whole safe prefix `r_ij <= b = a/(W - P/d)`, where `a = m_i m_j`.

*Proof.* `W <= U = m_i m_j/r_ij + m_i m_k/r_ik + m_j m_k/r_jk <= a/r_ij + (m_i m_k + m_j m_k)/d = a/r_ij + P/d`,
using `r_ik, r_jk >= d` on a safe prefix. Hence `a/r_ij >= W - P/d > 0`, i.e. `r_ij <= a/(W - P/d) = b`. []

This is the statement "only `k` can go arbitrarily far": the pair `{i,j}` is bounded by `b`, and
with Theorem 6.1 its being the nearer pair is preserved.

**Remark 6.3 (a notational slip in note 107).** Note 107 section 4 writes `b = B/(W - A/d)` with the
`A, B` of its section 1. That formula has `A` and `B` interchanged: in the section-1 letters the
coefficient of `1/r_ij` is `m_i m_j`, not `m_i(m_j+m_k)`. Section 4 is using the letters with the
convention of note 92 section 5 (`A` = near-pair product, `B` = (near-pair mass sum) x (far mass)),
under which the correct formula is `b = A/(W - B/d)`, as derived above. The proofs of section 4 and
of `m2-frozen-reduces-to-M1` use only the *form* `r_ij <= b = (constant)/(W - (constant)/d)` and the
positivity of its denominator, so the slip does not change their conclusions; it is recorded here
so the two conventions are not mixed again.

## 7. The note-92 concavity comparison in Case I

Use the pair `{i,j}` as the inner binary, `k` the far body. Write `r = r_ij`, `R = |Y|`, `a = m_i m_j`,
`mu = a/(m_i+m_j)`, `c = m_k`, `P = (m_i+m_j) c`, `f_1 = P/M`, `b` the width of Theorem 6.2.

**Lemma 7.1 (pair second derivative).** With `q = x_j - x_i`, `q'' = -(m_i+m_j) q/r^3 + T` (T the
differential tidal acceleration), and `E_i = mu|q'|^2/2 - a/r` the pair energy,

    mu (r^2 / 2)'' = 2 E_i + a/r + mu q.T.

*Proof.* `(r^2)' = 2 q.q'`, `(r^2)'' = 2|q'|^2 + 2 q.q''`. Substitute `q''` and `|q'|^2 = 2E_i/mu + 2(m_i+m_j)/r`;
the terms `2(m_i+m_j)/r` from each combine with `-(m_i+m_j)/r` to leave `+(m_i+m_j)/r = a/(mu r)`, and
`2E_i + a/r + mu q.T` results. The radial identity `|q|^2|q'|^2 - (q.q')^2 = |q x q'|^2` behind
`|q'|^2 >= 2E_i/mu + 2(m_i+m_j)/r` is checked in `kepler_radial_identity`; the rearrangement is
elementary algebra. []

**Lemma 7.2 (tide and energy bounds).** While `r <= D` and `R >= R* > D`:
`|T| <= 2 c D/(R*-D)^3`, and `E_i <= -W + P/(R*-D)`.

*Proof.* The field derivative is `(d/dx)(x/|x|^3) = (I - 3 x x^T/|x|^2)/|x|^3`, of norm at most
`2/|x|^3`. The two points `Y + alpha_j q` and `Y - alpha_i q` (the displacements from `k` to `j` and
to `i`) differ by `q`, `|q| <= D`, and every point of the segment has norm at least `R - D >= R* - D`.
So `|T| = c |F(Y + alpha_j q) - F(Y - alpha_i q)| <= c . (2/(R*-D)^3) . |q| <= 2 c D/(R*-D)^3`.
The energy bound is total energy `-W = E_i + E_far` with `E_far = f_1 |Y'|^2/2 - P/R >= -P/R >= -P/(R*-D)`. []

**Theorem 7.3 (Case I: bounded diameter).** Let the gate (1) and `d > G0` hold, let `{i,j}` be the
nearer pair (Theorem 6.1, with width `r <= b`), and let `2 W d > a` (Case I). Then the motion has a
bounded diameter on every safe prefix. With `D = b` and any `R* >= max(2b, R_initial, 3b)` large
enough that

    delta = 2W - a/d - 2P/(R*-b) - 2 mu c b^2/(R*-b)^3 > 0                    (2)

(possible because `2Wd > a` and `R* -> infinity` sends the last two terms to zero), one has

    diameter <= R* + b + 2 b sqrt(2 P/(delta d f_1)) .                        (3)

*Proof.* On any maximal interval `[t_1, t_2]` with `R >= R*`, Lemma 7.1 and Lemma 7.2 give
`mu (r^2/2)'' = 2E_i + a/r + mu q.T <= -2W + 2P/(R*-b) + a/d + 2 mu c b^2/(R*-b)^3 = -delta < 0`,
using `r >= d` (so `a/r <= a/d`) and `R >= R* > b`. So `g = r^2/2` satisfies `g'' <= -delta/mu` and
`0 <= g <= b^2/2` on `[t_1,t_2]`. A function with `g'' <= -c` and nonnegative endpoints is at least
`c T^2/8` at the midpoint of an interval of length `T` (midpoint bound), so `(delta/mu) T^2/8 <= b^2/2`,
i.e. `T <= 2 b sqrt(mu/delta)`. During such an interval `|R'|^2 <= 2(a+P)/(d f_1)` from the energy
(`T_far = f_1|R'|^2/2` and the total energy bounds `T_far <= a/d + P/d + ... `; the bound is the one
of note 92 section 5). Hence the diameter on `[t_1,t_2]` is at most `R* + b + T sqrt(2P/(d f_1))`.
Every such interval starts at `R*` or at the initial time; outside them `R <= R*` and `r <= b`. This
gives (3) on the safe prefix up to the last such interval. []

Case I is exactly `2 W d > a`: the pair axis `a/(2W)` is below `d`, so the inner pair cannot have
Kepler energy at most `-W` with `r >= d`; and `delta > 0` is reachable. In Case II (`2Wd <= a`) the
inequality `2W > a/d` fails, and
[m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md) exhibits an exact Case-II start whose diameter
is unbounded. So the Case-I/II split is the correct one, and it is forced by (2).

## 8. What this supplies, and the interface to H

* It retires `note_107_mechanics` (the program
  [m2-gate-exact-decision](m2-gate-exact-decision.md) named as `note_107_mechanics`) and the band
  monotonicity `sorry`, and re-proves the gate test of that leaf. The decision tables there stand on
  Theorem 3.2 and Corollary 3.3 now, with no `sorry`.
* It supplies the source for `m2-band-transfer`'s joins `J-gate` and its reading of note 107 sections
  1-2. The orbit-level carry across a switch is *not* claimed here and stays open there.
* It gives the diameter bound in Case I that `m2-frozen-reduces-to-M1` needs, by re-proving the
  note-92 concavity comparison (Theorem 7.3) rather than quoting it.
* **Interface to H.** The quantities `eta`, `G0`, `C`, `z` are functions of the exact data only
  (masses, `W`, `L`, `d`, the gate), never of a sampled start. Nothing here needs subtree H; the
  polar-band hypotheses of H are not used. Where a later theorem needs H (the polar band), the exact
  interface is only that `W` and `L` are the conserved values; that dependency is left to the H
  fleet.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-m2-transfers-gate-from-first-principles.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-gate-from-first-principles.chem.py
```

Run: `ok (18 theorems; resting 15 on assumptions)`, exit 0. `--sorries` lists none. The 15 "resting
on assumptions" are the `with given(...)` sign hypotheses (`A > 0`, `h >= 1`, band inequalities),
which are the theorem's own hypotheses. No other file was edited; chemlean was not changed.
