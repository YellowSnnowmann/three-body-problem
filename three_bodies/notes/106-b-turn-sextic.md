# 106. Clearance when the quadratic flattens at a distant turn

There is another test for the case b = 0 of
[note 90](90-b-turn-phase.md). A polynomial of degree at most six
controls actual pericentre passages across a distant visit. Its
leading coefficient is the even term from the parabolic end of
[note 91](91-b-grazing-end.md). The lower terms can overturn that
sign even with a positive clearance in the earlier quadratic test.
Section 5 gives two rational families with the same energy.

I read notes [41](41-b-matched-limits.md), 90 and 91. No external
paper is used. [Chemlean](../b_turn_sextic.chem.py) checks the
derivative and expansion of the polynomial,
the completed square and the even minimum. The dynamics, limits,
sign argument and join to the [rational test](../b_turn_sextic.py)
are by hand. No float results are used. These are asymptotic tests.
They do not supply a cutoff for a particular finite launch.

## 1. The polynomial

Use the hypotheses, variables and orientation of note 90 section 1.
In particular the outer radius has a maximum T tending to infinity,
the outer spin stays bounded, the limiting binary ellipse has
eccentricity strictly between zero and one and pericentre d, and
the turn elements, directions and phase converge. Write

    J = |s|² − 2κd − 2d² ε,      w = −R′,       x = √T w.

Use a subscript T for evaluation at the turn. With i,j the inner
periapse and positive quarter turn directions, put

    X = N·i,      Y₁ = N·j,      U = (h × N)·i,    V = (h × N)·j,
    F = X Y₁,     b = U Y₁ + X V.

Assume T³ J_T and T F_T are bounded and b_T tends to zero.
This includes the flat case left by note 90 for safe sequences
with T³ J_T bounded. Take C,Q,H from note 90 and G₀,Q₁,M from
note 91. Thus H is integrated from periapse, M is its time mean
on the limiting ellipse, G₀ is the mean rate of F from the inner
axes under the quadrupole, and Q₁ differentiates Q in the direction
h × N. Use the following six parameters, retaining the indicated
turn data even if they vary with T.

    p = T³ J_T − H_T,                 a = √T (T C_T F_T + Q_T),
    b₁ = T C_T b_T,                   d₁ = √T (C_T U_T V_T + Q_T/2),
    g = C G₀,                         r = Q₁/3 − M.

Here a and r name polynomial coefficients only. Set

    Z = 1+x²/2,       L = x+x³/6,
    B = x²/2+x⁴/8,    D = x³/3+x⁵/10,
    P_T = p + a L + b₁ B + d₁ D + g L²/2 + r (Z³−1).                (1)

At actual periapses with w tending to zero, uniformly,

    T³ J = P_T(x) + o((1+x²)³).                                    (2)

If the coefficients converge, let P denote the limiting polynomial.

* A negative value of P forces a strict breach for all large T.
* If P is positive on the real line and has positive degree-six
  coefficient k = g/72 + r/8, the whole visit clears d strictly
  down to a sufficiently large fixed radius S on each side.
* A safe sequence requires P nonnegative. The strict tests leave
  contacts and a vanishing leading term open when no breach follows.

Both signs concern only the distant visit. A further encounter
inside S needs a separate argument. Section 4 treats coefficients
that grow without bound.

## 2. Uniform expansion around the maximum

Write t = 1/T in this section only, W = t+w² and z = t+w²/2.
Use the continuation in note 90 section 3, including after a breach
of d. The binary stays elliptic in a compact set away from collision
and circularity on either side down to a large fixed S. We have

    dw/d(time) = Λ/R²,    Λ = 1+O(W),    1/R = z + O(w² W).

The last equality integrates w/Λ. All inner elements other than
phase and the outer spin change by O(|w| W) from the turn. In
particular C(w) = C_T + O(|w| W). We claim

    F(w) = F_T + b_T w + U_T V_T w² + G₀ (tw+w³/6) + o(W^(3/2)),
    Q(w) = Q_T + Q₁ w + o(√W).                                     (3)

First keep the inner axes fixed at the turn. Integrating the
rotation of N as in note 91 section 3 replaces h by h_T with
error O(w² W), using a rotation parameter w+O(|w| W). In the
product of the two projections the cosine squared term is
F_T + O(t w²). The mixed term is b_T w + O(|b_T| |w| W).
The last term is U_T V_T w² + O(w² W). This uses h_T·N_T = 0
and the continuous rotation formula also when h_T = 0.

For the moving axes use the quadrupole average in note 91
section 2, holding N at N_T for this correction. Replacing
the actual forcing direction costs O(|w|) in the rate after
removing R⁻³. The higher forces cost O(W) in the same units.
The mean tends uniformly to G₀. Its integral uses

    ∫₀ʷ du/(RΛ) = tw + w³/6 + O(|w| W²).

The centred rate has a smooth bounded periodic Kepler primitive.
Integration by parts with the monotone weight R⁻³ costs O(W³)
in endpoints and weight variation. Changing the binary velocity
by the tide adds at most a constant times the time integral of
R⁻⁶, which is O(|w| W⁴). Evaluating the axis correction at the
current N costs O(w² W) more. This proves the first line of (3).
Smoothness and the direction derivative give the second.

## 3. Restoring the pericentre phase

Let H₀ be H minus its instantaneous Kepler mean, H₃ the primitive
of note 90 for the cubic term, and K = J−H₀/R³−H₃/R⁴. By note 91
section 4 its physical time derivative is

    C(w) F(w)/R³ + Q(w)/R⁴ + 3 R′ H₀/R⁴ + O(R⁻⁵).

The last error integrates to O(|w| W³). For the H₀ term use
its own bounded periodic primitive. The endpoint weights are
O(W^(9/2)), the time derivative of the weight is O(W⁶) and
the primitive derivative error is O(W²). Hence this integral
is also o(W³). At the turn, K differs from J_T by
(−H_T + M)t³ + o(t³). At a periapse the two primitives from
periapse vanish, so J = K−M z³ + o(W³).

In dK/dw for the two mean terms, replace 1/R by z and Λ by one.
The relative cost O(W) multiplies terms of size o(W^(3/2))
because F_T = O(t) and b_T tends to zero. Thus the integrated
error is o(W³). With (3) the integral to keep has integrand

    z [C_T F_T + Q_T t + C_T b_T w + (C_T U_T V_T + Q_T/2) w²
       + C G₀ (tw + w³/6)] + Q₁ w z².

The change of C costs o(W³) after integration. Substitute
w = x/√T, multiply by T³ and add the endpoint terms.
The derivative of (1) is exactly

    Z (a + b₁ x + d₁ x² + g L) + 3 r x Z².

This proves (2), with errors uniform as T tends to infinity
and w tends to zero together.

A periapse lies within bounded physical time of every target
with w tending to zero. This follows from the nondegenerate
elliptic anomaly and the small tide as in note 90. The resulting
change in w is O(W²). The displayed integrand before rescaling
is o(W^(3/2)), so even for growing coefficients the change
costs o(W³). Thus (2) can be tested at any x = o(√T), with J
taken at the nearby periapse. There J = (r_pair−d)
[2κ+2ε(r_pair+d)], with bracket tending to 2κe > 0.

For the strict positive conclusion the limiting P dominates
a positive multiple of (1+x²)³. The same holds for P_T for
large T. If no fixed large S sufficed, choose failures with
both S and T tending to infinity. A breach or equality at
such a radius gives a nearby periapse at least as low, using
monotonicity between the two apses and extending beyond the
section for a bounded time if needed. The other two distances
grow with S. This contradicts (2).

## 4. Two distinct scales when the curvature grows

Suppose the entire distant visit is safe. Testing at x = ±1
and adding gives b₁ bounded below. Testing at ±1 and ±2 then
bounds |a|+|d₁| by O(1+|b₁|) because the L,D evaluations at
1 and 2 are independent. If b₁ stays bounded this reduces to
the convergent case by taking subsequences.

Otherwise take a subsequence with b₁ = n tending to positive
infinity. In particular n = o(T). Testing at x = ±1/√n gives
a = O(√n), since the term in d₁ there is O(1/√n).
Testing next at x = ±√n and dividing by n³ gives d₁ = O(√n).
All these tests are allowed by section 3. Hence throughout
the flat case a necessary condition is

    |T C_T F_T + Q_T| + |C_T U_T V_T + Q_T/2|
        = O(√(1/T + max(b_T,0))).

Take limits along a further subsequence,

    a/√n → α,      d₁/√n → δ,       p → p₀.

For fixed y, at x = y/√n the limiting expression is

    p₀ + α y + y²/2.

At x = y√n divide by n³ and obtain

    y⁴ (1/8 + δ y/10 + k y²).

Safety therefore requires both

    2 p₀ ≥ α²,                  50 k ≥ δ².                         (4)

Strict failure of either gives a breach for large T. Both
strict inequalities suffice for clearance on the distant
visit. To prove this, consider any sequence of periapses with
w tending to zero. Bounded x√n is covered by the first test
after taking limits. With |x|/√n bounded above and away from
zero the second test gives a positive limit after dividing by
n³, comparable to the error weight. When |x|/√n tends to
infinity the leading k x⁶ dominates. The intermediate case
has |x|√n tending to infinity and |x|/√n tending to zero.
Then n B dominates. Indeed |a L|/(n B) is O(1/(√n |x|))
and |d₁ D|/(n B) is O(|x|/√n). Also (1+x²)³/(n B)
tends to zero. The same contradiction argument as in section 3
now applies. This separates the test close to the turn from
the one farther out on its shoulders.

## 5. Two rational families

Take all three masses equal to 1/3, G = d = 1 and integer T
tending to infinity. In planar Jacobi coordinates put

    q = (1+3/(2T³),0),    u = (0,1),
    Y = (0,T),            V = (v/T²,0),       v = ±8.

Recover the original rational positions by placing the pair
centre at −Y/3 and the third body at 2Y/3, with pair offsets
±q/2. Use the same linear map for velocities. These starts
have the same negative energy for each sufficiently large T.
The inner specific energy tends to −1/6, the outer one to zero
and the interaction correction vanishes. Their total angular
momenta differ. Both are strict outer maxima. The inner body
is at osculating periapse, and the limiting ellipse has
semimajor axis 2, e = 1/2, |s| = 1. For l = |q|,

    J_T = l² − 4/3 − 1 + 4/(3l),          T³ J_T → 1.

We have H_T = F_T = Q_T = V_T = 0, where V_T here denotes
the j component of h × N. Also b_T = v/T, C = 5 and Q₁ = 0.
The earlier quadratic is identically one for both sequences.
The minor-axis formulas in note 91 give G₀ = −3 and M = −49/4.
The six limiting arguments are therefore

    (1, 0, 5v, 0, −15, 49/4).

For v = 8 all coefficients are nonnegative with positive
constant and leading terms. For v = −8 the polynomial is
negative at x = 1. This gives a forward hit for negative v
and strict clearance through the exterior for positive v.
The same statements hold backwards by evenness. In particular
a positive sixth coefficient and strictly positive quadratic
test alone do not ensure clearance.

## 6. Exact sign calculation

The code accepts integer or fractional parameters. The expansion
has rational coefficients. For a nonzero polynomial, a real
root of odd multiplicity implies a strictly negative value on
one side. If there are none, the sign off the roots equals the
sign at positive infinity. A positive polynomial with a real
zero or degree below six cannot pass the strict clearance test.

To count roots, divide out the gcd with the derivative. This
leaves one copy of each factor. Intersect this product with
the gcd by another gcd to find the factors still repeated.
The quotient contains the factors of multiplicity one.
Remove one copy of the still repeated factors from the old
gcd and iterate, increasing the multiplicity index each time.
On each squarefree part count real roots by Sturm variations
at the two infinities. In the signed remainder sequence a
zero at an interior index has neighbours of opposite sign.
Consecutive zeros are impossible by coprimality. The final
constant never vanishes. Only the first polynomial changes
the variation count, dropping it by one at a simple root
because the next polynomial is its derivative.

~~~sh
uv run chemlean --sorries three_bodies/b_turn_sextic.chem.py
uv run pytest tests/test_b_turn_sextic.py
~~~

## 7. Arbitrary rates of approach in space

The same polynomial covers a wider range of approach rates.
Assume just J_T → 0, F_T → 0 and b_T → 0 with the same compact
elliptic hypotheses. For safe visits we must have

    C U V + Q/2 = 0.

Indeed the outgoing and incoming limiting ends of note 41 have
opposite fifth order signs in note 91 if this fails. For a
sequence of separate visits one can take the same limits by
starting at the two crossings of a fixed large radius. Compactness
gives limits on each finite time interval towards the turn, which
recedes to infinite time. The slow element changes from that
radius to the turn tend uniformly to zero as the radius tends
to infinity, by note 90 section 3. Hence these two ends have
the same limiting elements and direction. Only their parabolic
tails are needed here.

Now suppose the displayed cancellation holds. Define

    l = max(T^(−1/2), |J_T|^(1/6), |C_T F_T + Q_T/T|^(1/3),
            √|b_T|, |C_T U_T V_T + Q_T/2|),
    t = 1/(T l²),              x = w/l,
    p = J_T/l⁶ − H_T t³,       a = (C_T F_T + Q_T/T)/l³,
    b₁ = C_T b_T/l²,           d₁ = (C_T U_T V_T + Q_T/2)/l.

Here l tends to zero and all the new parameters stay bounded.
Keep g,r unchanged and use

    Z = t+x²/2,      L = t x+x³/6,
    B = t x²/2+x⁴/8,       D = t x³/3+x⁵/10.

Replace Z³−1 in (1) by Z³−t³. At periapses with w tending to zero,

    J/l⁶ = P_T(x) + o((1+x²)³).

Indeed in sections 2 and 3 take W = l²+w² as the upper bound,
retaining z = 1/T+w²/2. The estimates only need 1/T ≤ l²,
F_T = O(l²), b_T = o(1), all true here. Terms using the mean
of H cost M(T⁻³−z³) as before. Substitution now gives the
displayed formula. In particular the strict tests of section 1
apply along every convergent subsequence of these parameters.
A zero limiting t is allowed. The keyword t in the rational
test implements this form.

## 8. A restriction at fixed energy and spin

Consider planar safe returns at fixed energy and angular momentum,
limiting outer spin zero and eccentric grazing. In the rational
setting of note 91, only an equal pair with limiting minor-axis
direction remains. Work in those units. Write n,f for the inner
and outer reduced masses, s₀ > 0 for the limiting specific binary
spin in its own positive orientation and a₀ for the limiting
semimajor axis. Use scalar signed spins on this fixed normal.
The total angular momentum is n s₀. Energy conservation as in
note 88 gives

    s_T² − s₀² = J_T + 2 f d²/(nT) + O(T⁻²),
    h_T = −d²/(s₀ T) + O(|J_T|+T⁻²).

Here b_T = h_T (X_T²−Y₁_T²), Q_T = 0 and U_T V_T = −h_T² F_T.
Consequently one may use the simpler scale

    l = max(T^(−1/2), |J_T|^(1/6), |F_T|^(1/3)).

The omitted quantities in section 7 obey the required bounds.
In the limit b₁ = C d² t/s₀ and d₁ = 0. Also k > 0 by note 91.

First suppose |F_T| T^(3/2) tends to infinity. Then safety requires

    lim inf J_T / F_T² ≥ C²/(144 k).                                (5)

Indeed negative J_T is bounded below by −O(T⁻³) by note 88.
For any finite subsequential limit of this ratio one can take
l = |F_T|^(1/3) since all normalized parameters stay bounded.
Now t tends to zero. The polynomial becomes

    lim(J_T/F_T²) + C sign(F_T) x³/6 + k x⁶.

Complete the square in x³. Strict inequality in (5) suffices
for exterior clearance, including if the ratio diverges to
positive infinity. In the latter case take l = J_T^(1/6) and
the limiting polynomial is 1+k x⁶.

If |F_T| T^(3/2) stays bounded and T³ J_T is bounded, use
section 1 directly. The even part alone can demand a positive
clearance beyond H_T. Measure the parameters in units of

    D₀ = μ a₀⁴ e (1−e)/4.

In these units at t = 1 we have, by note 91,

    b₁ = 60e(1−e),       g = −180μ e(1+e),       r = 17e²+41e+12.
    w₀ = b₁+g+3r,        k = g/72+r/8 > 0,       u = max(0, −w₀/(12k)).

Averaging the two signs of x cancels the remaining tilt. Put
y = x². The nonconstant even part is

    w₀ y/2 + (w₀/8+3k)y² + k y³.

When w₀ ≥ 0 its minimum is zero. Otherwise adding
k u²(3+u/2) factors it as k(y−u)²(y+3+u/2).
Consequently every such safe sequence satisfies

    lim inf (T³ J_T − H_T)/D₀ ≥ k u²(3+u/2).                       (6)

For example take κ = 1/10, μ = 9/10, e = 4/5 and d = 2.
Then s₀ = 3/5, u = 118/93 and the bound is 4706312/216225.
This is the exact threshold for the even polynomial. A nonzero
limiting tilt can strengthen the requirement.

The bound also holds without either boundedness assumption.
Along a subsequence on which the left side stays bounded
above, note 88 supplies the lower bound and (5) rules out
unbounded scaled tilt. This is a necessary margin for such
returns. It does not assert that a returning orbit on the
level realizes the indicated limit.
