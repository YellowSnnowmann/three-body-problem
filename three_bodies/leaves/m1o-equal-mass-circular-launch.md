# m1o-equal-mass-circular-launch: equal masses at a circular limit

Node M1 of `LEAF_B.md`, kind computation.

**Status: proved-conditional, after a correction.** The statement as given is ill-posed
(section 1). I prove the corrected lemma L conditionally. It rests on five named hand or
reading joins (section 7). One of them, the order count of section 5, is my own hand sketch.
It needs an audit before anything rests on it. Nothing here is effective.

New since the last attempt:

- The near-circle band now splits in two, by whether the chart eccentricity vanishes
  identically along the failing arc.
- Arcs where it does not vanish are closed by note 130's own rows. At equal masses these rows
  come first, because the unperturbed rows vanish by parity (section 4).
- Arcs of exactly circular launches are closed by a clock at frequency 2p, at primes p = 3
  mod 4. Its residue is one tide, l = 2p, and it is computed exactly (section 5).
- At p = 1 mod 4 that clock is contaminated one order earlier. So the prime must be 3 mod 4.

## Joins by reading, and sources

Read in full in this task: notes 129, 130 and 181, and the sibling leaf
`m1o-equal-mass-octupole-vanishing.md`. Read in the earlier attempt, and not reread: note 127
sections 1 to 5, note 126 head and section 6, note 180 sections 1, 3 and 4, and note 179 head.
**Not read**: note 124, which holds the prime selection and reduction scheme, note 74, which
holds the chart, the frequency bound and the generating function, notes 128, 131 and 177, and
note 130's sources. Claims about them come from what 129, 130 and 181 say. I mark them so.

Joins that no program checks:

1. **J1 (read).** Sum (2) of note 181 section 2 is the cubic row of the clock. Sections 3 to 5
   of 181 use no m1 != m2. I read this and did not recheck it line by line.
2. **J2 (hand, section 3).** The inversion symmetry passes from the Hamiltonian to the launch
   series J. The symmetry of the Hamiltonian is checked exactly.
3. **J3 (read and hand, section 4).** Note 130 sections 1 to 3 are mass-free. Its row list,
   with parity, extends to difference 5 + delta. The program checks the arithmetic of the list.
4. **J4 (hand sketch, section 5).** The order count at the 2p level on exactly circular arcs,
   rules A, B and C. The program checks the arithmetic of the model, not the model.
5. **J5 (hand, section 5).** A single large prime p = 3 mod 4 with residue field F_(p^f)
   works in note 124's scheme. Note 124 was not read. This is the weakest join by reading.
6. The textbook facts used: Lucas' theorem, Kummer's carry count, Eisenstein's theorem on
   algebraic power series, and the Poincare chart of Kepler motion. I recalled these and did
   not read them. The program checks the instances it uses.

No outside paper is used. No float is used anywhere.

## 1. The statement is ill-posed; the corrected lemma

The task asks that "(r-A)^2 + D^2 >= R^(-alpha) holds, or else the leg is a safe return or fast
escape". That inequality is a **hypothesis** of notes 126 and 180, on the launch data. No
clock proves it. An exact circle has (r-A)^2 + D^2 = 0, so it fails the inequality for every
alpha. The task's "degree zero coefficient of the cubic" is not a number on the circle either.
The cubic carries h^3, and h = 0 there (section 2).

> **Lemma L.** Take m1 = m2 (alpha = beta = 1/2), a fixed rational third mass, the compact
> family, spin slack, velocity box and height bound of note 125, and the tilt conditions (1)
> of note 129 with some beta0 > 0. Put no lower bound on the eccentricity. Then there are an
> order k and a threshold R0 such that every launch from S >= R0 is a safe return or a
> permanent fast escape.

This is the statement of note 181 with "unequal" removed. Its constants stay ineffective.

As in note 181 section 1, a failure gives an algebraic arc on which the launch series J
vanishes identically, with s = t^b and data e, z and the inner state. Lemma L is the claim that
no such arc exists. There are three ranges, by the order of the binary eccentricity in s:

- (i) at most 2, which is the 181 band H > s^(2+eps) for every eps;
- (ii) finite and above 2;
- (iii) infinite: every launch on the arc is exactly circular.

Sections 4 and 5 treat (ii) and (iii). Range (i) is L1 of section 6.

## 2. The cubic row at equal masses is a unit (from the earlier attempt)

Sum (2) of note 181, over F_p, has masses only through M_l = m1 A1^l + m2 A2^l. At m1 = m2, so
rho = -1, its x^(p-3) coefficient is

    c m^2 d (1-rho)^2 (-2 rho)^(d-1) binom(2d,d) / 2^d = 2 c m^2 d binom(2d,d)
                                                     = -(-1)^d c m^2  (mod p),   d = (p-1)/2,

since 2d = -1 and binom(p-1,d) = (-1)^d mod p. This is a unit. The program rebuilds the sum
exactly for 5 equal-mass triples and 22 primes from 11 to 101. It finds degree p-3 and this top
coefficient. So the task's premise that the cubic degenerates at alpha = beta is **false**.
What does vanish on the circle is the factor h^3 of the cubic row, and the factor h of the
linear row.

## 3. The inversion symmetry

**Exact fact (checked).** Put the inner centre of mass at 0, body 1 at -gamma q and body 2 at
alpha q. With alpha = gamma = 1/2, the flip iota: (q,u) -> (-q,-u), with (Y,V) fixed, swaps
the two squared distances |Y + q/2|^2 and |Y - q/2|^2 as polynomials. The two masses are
equal, so the full potential is invariant. The inner and outer kinetic and Kepler terms are
invariant too. So H o iota = H, exactly. iota is linear and symplectic. At alpha = 1/3 the
flip maps D1 to neither distance (`inversion_swaps_...`).

**On the Kepler ellipse (checked).** iota fixes the spin s = q x u and the energy, and it maps
the eccentricity vector A = u x s/m - q/|q| to -A (`inversion_fixes_spin_...`). So iota turns
the ellipse by pi in its plane and fixes the mean anomaly. In a Poincare chart it acts as
lambda -> lambda + pi and xi -> -xi, where xi is the complex eccentricity, and it fixes the
other slow entries. Note 129 section 3 states this for the inner inversion. I recalled the
chart and did not read it.

**J2 (hand).** Every normalising generator of notes 74 and 124 to 129 is the unique zero-mean
solution of its homological equation. Its data are iota-invariant by induction, so the
generator is iota-invariant. Brackets and means commute with a symplectic map that preserves
the inner Kepler derivative. Hence J o iota = J. Every term exp(i k lambda) xi^a xibar^b of J,
or of a generator, has k + a + b even. In particular:

- (P1) every component of odd frequency, including +-p, lies in the ideal of the eccentricity
  and vanishes on an exactly circular launch, at every order;
- (P2) every multipole that occurs is even, M_l = 2^(-l) or 0 (`equal_mass_moments_...`), so
  the multipole sum L of any term is even.

The earlier attempt left this as a heuristic. It is now a hand proof from an exact symmetry.
The step that remains a sorry is only the equivariance bookkeeping, J2.

## 4. Range (ii): arcs whose eccentricity is not identically zero

Use the invariant normalisation of note 130 section 5. Lengths are scaled by r, the frame runs
along q and the transverse velocity, and the only inner perturbation is the velocity (v1, v2),
an eccentricity. Write xi_s(t) for the chart eccentricity components (s = +-) along the arc.
Say their order in s is 2 + delta_s, with delta = min delta_s finite and positive. Take lambda
= min(delta, 1) in note 130, so v_s = delta_s - lambda >= 0. Then the following holds, with
orders measured from 2p + 3j as in 130.

**Unperturbed rows vanish.** The rows (3) and (4) of note 129, at differences 5 and 6, and every
row with no eccentricity jet, are frequency-p components evaluated on the circle. They vanish
identically by (P1). Directly: (3) needs M_p and D needs M_(p+2), and both are 0. C_s needs three
tides with sum p, which (P2) forbids.

**Rows up to difference 5 + delta (J3, hand).** I redo note 130's count (2) with right side
5 + delta. An eccentricity jet costs 2 + delta_s >= 2 + delta. Another jet costs 2 + lambda.
By (P1) every row has an odd number a_e >= 1 of eccentricity jets. By (P2) L is even. The rows
with cost <= 5 + delta are then:

    row                 r   a_e   L       loss   difference     function (130 sec 2)
    A_1                 2   1     p-1     0      4 + delta_s    1/G_s
    B_1                 1   1     p-1     1      5 + delta_s    B0(R/G_s)
    A_a (a odd >= 3)    2   a     p-a     0      4 + a delta_s  R^(2a-2)/G_s^a   (only if small)

The rows with b >= 1 vanish by note 130's ideal argument, which is mass-free. Outer brackets of
static tides vanish. A single tide with L > p, three tides, or a further division cost at
least 6 + delta. The program enumerates r <= 4, b <= 3, a_e <= 7, a' <= 3 and d <= 3 for six
values of delta. It confirms that nothing else fits
(`order_model_rows_up_to_difference_5_plus_delta`).

**B_1 is present.** Its multiplier is the one in 130 section 2: (p-1)/2 times the top Legendre
coefficient of P_(p-1) divided by p, times M_(p-1). That Legendre coefficient has p-adic
valuation exactly 1. M_(p-1) = 2^(1-p) = 1 mod p at equal masses. Both are checked. With the
leading coefficient of xi_s and the unit e.g_s it is nonzero for large p.

**Contradiction.** All functions in the table belong to note 130's independent family. On the
plus branch, at its own critical time, B_1 has a simple pole in the square root and A_a is
regular with a nonzero odd coefficient. B0(1/R) is absent here. The first order 4 + delta holds
only A_1 terms, so independence makes their scalars zero mod p, and the scalars are then zero
along the whole arc (130 section 3). At 5 + delta the B_1 row for a sign with delta_s = delta
has a nonzero coefficient. The other terms there are A_a terms, also independent. Independence
forces the B_1 coefficient to be 0, which is a contradiction.

So at equal masses note 130 closes range (ii) for **every** finite delta. That is more than
it closes at unequal masses, where the pole of order five of D is needed once delta >= 1. The
reason is that the obstruction rows of 129 vanish by parity. The perturbed rows are then the
first to appear, at every delta.

This section rests on J2, on J3, and on 130 sections 1 to 3 being right and mass-free, which I
read. The frequency-2p terms and bilinear terms start near 4p, far beyond 2p + 3j + 5 + delta
for large p.

## 5. Range (iii): exactly circular arcs, a clock at frequency 2p

Now xi_s(t) = 0 for all t. By (P1) every odd-frequency part of J vanishes on the arc at every
order. The frequency-p clock is empty. The first exceptional frequency left is 2p.

### 5.1 The single tide l = 2p (exact)

On the unit circle q = sum_s g_s e^(i s theta), with g_s = (1, -s i, 0)/2 and G_s = Y.g_s. The
tide of degree 2p is c M_(2p) P_(2p)(X) R^(-2p-1) with X = G_+ z/R + G_- /(z R), z = e^(i theta).
Its frequency-2sp coefficient is exactly

    c M_(2p) a_(2p) G_s^(2p) R^(-4p-1),    a_n = binom(2n,n)/2^n.

Only the top power of X reaches z^(2p). The program checks this at p = 3, 5, 7. Both factors are
p-units:

- M_(2p) = 2^(-2p);
- v_p(a_(2p)) = 0 and a_(2p) = 3/2 mod p, since binom(4p,2p) = binom(4,2) = 6 mod p by Lucas.

The program checks this for 16 primes up to 61, together with P_(2p) = P_2(X^p) mod p.

Each exceptional division is by 2 s i p, after a bracket with f B that acts as -B0, as in
note 129 section 4. When B0 hits G_s^(2p) R^(-4p) it produces a factor 2p or 4p, which
cancels a division. So the residue of p^j J from this strand is

    (common unit) * c M_(2p) a_(2p) * sum_s (-1/(2 s i))^j G_s^(2p) R^(-4p) B0^j(1/R),     (5.1)

at order N' = 4p + 2 + 3j, evaluated at Y = e, V = z, R = 1.

### 5.2 The contradiction, if (5.1) is the whole residue

The program checks D(1/R) = -h/R^3 and D^2(1/R) = -(V.V)u^3 + K u^6 (Y.Y) + 3 h^2 u^5 as
polynomial identities. At the constant point these are -w and 3w^2 - K. Both are units: w is
one of 129's adjoined reciprocals, and 3w^2 - K >= 2K. Put x_s = (e.g_s)^(2p). Then j = 1 gives
x_+ - x_- = 0 and j = 2 gives x_+ + x_- = 0, so x_+ = x_- = 0. In a field, e.g_+ = e.g_- = 0.
But (e.g_+)(e.g_-) = (e1^2 + e2^2)/4, a unit by tilt condition (1) of 129. The program checks
this identity on a 3x3 grid, which is a proof since both sides have degree at most 2 in each
variable. That is a contradiction.

Audit note: "unit" for w and 3w^2 - K is read as "nonzero algebraic function on the arc,
so nonzero mod p for all large p". The bound 3w^2 - K >= 2K is a real inequality and only
gives that nonvanishing on the real arc. It also uses V.V = 2K at R = 1 (parabolic outer
energy, my reading of 129's normalisation, not rechecked). If w can vanish on the arc, the
j = 1 step gives nothing. That is one more hand join, J6.

The argument never uses (e.g_s)^p = e.g_s. Injectivity of the p-th power is enough. So the
residue field may be F_(p^f) for any f. J5 is that note 124's scheme accepts a single such
prime here. Algebraic power series have bounded denominators (Eisenstein), so all coefficients
of the arc are p-integral at every large p. Note 124 was not read.

### 5.3 What else could sit at or below N' (J4, hand sketch)

These rules extrapolate note 129 section 2 from frequency p to 2p.

- **Rule A (linear, 2p level).** A term whose first exceptional frequency is 2sp, built from r
  tides of multipole sum L with b further tides and no jets, costs 2L + 2r + 6b + 3J0 + d and
  needs J0 + b >= j + loss. So 2(L - 2p + b) + 2r + b + 3 loss + d <= N' - 4p - 3j = 2. The only
  solution is r = 1, L = 2p, b = 0 and d = 0: the tide of 5.1. Its loss is 0 by 5.1.
- **Rule B (bilinear).** Odd-frequency generators vanish on the circle, but brackets of two of
  them need not. A xi-linear part paired with a xibar-linear part contracts through {xi, xibar}.
  Such a term at frequency 0 or 2sp, with D exceptional divisions in all, has order
  o_a + o_b + 3(D - 1) and denominator p^(D - loss_a - loss_b). Here o is the order of the
  input of each strand. Bilinear terms of xi^3 inputs need extra tides to contract, at least 6
  orders each (129's k <= b + a with a = 0). The program uses a smaller bound of 4 for these.
- **Rule C (low normalisation).** Below about 2p no division is exceptional. Twice the cutoff
  beats N' only for the pairs above, so trilinear exceptional terms cost at least 6p.

The xi-linear frequency-p inputs at equal masses, with order minus 2p and loss:

    tide p-1 (Legendre top coefficient has v_p = 1)       0   loss 1
    tide p+1                                              4   loss 0
    two tides, l1 + l2 = p-1                              2   loss 0 if p = 1 mod 4,
                                                              loss 1 if p = 3 mod 4
    three tides, sum p-1                                  4   loss 0

The two-tide row decides the outcome. If l1 > (p-1)/2, then P_(l1) = P_(p-1-l1) mod p (checked),
and the total angular degree drops to 2 l2 + 1 < p. This is the loss argument of 129 section 3.
The only split without a drop is l1 = l2 = (p-1)/2, and its moment is 0 when (p-1)/2 is odd,
that is when p = 3 mod 4.

Result of the model (`order_model_single_2p_tide_comes_first_when_p_is_3_mod_4`, j <= 6, 22
primes):

- p = 3 mod 4: every bilinear term with p^(-j) sits at >= 4p + 3 + 3j > N'. The cheapest is two
  tide p-1 strands.
- p = 1 mod 4: two two-tide strands give p^(-j) at 4p + 1 + 3j, one order **before** N'. Their
  scalars are the unknown A_1 scalars of note 130. So this clock is not clean there.

So at p = 3 mod 4, p^j J on the arc is p-integral through N', vanishes mod p below N', and has
residue (5.1) at N'. Section 5.2 then gives the contradiction. Range (iii) is closed,
conditional on J2, J4 and J5.

**Why J4 is the weak point.** Rules A to C carry 129's cost conventions into a range, near 4p,
where no note checks them. These conventions are a tide l costs 2l + 2, an f B bracket costs 3,
and an eccentricity factor on the circle is removed only by a further tide. The ranges are
nonlinear: generators above 2p meet each other. Rule B's formula for a bilinear term was not
derived from the Lie series in full. In particular I did not track whether the pairing
bracket, or the pull-back to physical coordinates in J = P^(-1)(...), adds or saves one order.
One order matters. At p = 3 mod 4 the margin is exactly one order (4p + 3 + 3j against
4p + 2 + 3j). If a bilinear term can come one order earlier than rule B says, it collides with
(5.1). Then its residue would have to be computed, as at p = 1 mod 4.

## 6. Range (i) and the assembly

**L1 (range (i), 181 band).** At m1 = m2 the argument of 181 sections 2 to 5 goes through. The
only mass-dependent coefficient is the cubic unit of section 2, now computed. Row 3 of the 181
table needs M_p and is absent, which only helps. U_1 terms need M_(p-2) = 0 and are absent. 181
section 1 sends H <= s^(2+eps) to note 130 section 5. That is now replaced by sections 4 and 5
here: a failing arc in that band has eccentricity of order above 2, and it falls in (ii) or
(iii). This rests on J1, that 181 sections 3 to 5 are mass-free, which I checked by reading only.

**Assembly.** On a failing arc the eccentricity order is either at most 2 (range (i), L1),
finite and above 2 (range (ii), section 4), or infinite (range (iii), section 5). Each range
gives a contradiction. Then the descent of notes 125, 126 and 181 section 1 gives Lemma L.
The descent was not reread. Note 181 says the descent goes through unchanged.

The program states this as `corrected_lemma_L_at_equal_masses`. It rests on the six sorries
of section 7.

## 7. What is open, as named sorries

`uv run chemlean --sorries three_bodies/leaves/m1o-equal-mass-circular-launch.chem.py` lists
six gaps. Every other theorem is an exact check and passes: 24 theorems, 6 resting on sorry,
none false.

1. `inversion_symmetry_passes_to_the_launch_series`: J2, the equivariance bookkeeping.
2. `note_130_closes_every_arc_...`: J3, 130 sections 1 to 3 mass-free (read) and the row list
   to 5 + delta (hand; arithmetic checked).
3. `exactly_circular_arcs_are_closed_by_the_2p_clock`, gap 1: J4, rules A to C (hand sketch).
4. Same theorem, gap 2: J5, a single prime p = 3 mod 4 in note 124's scheme (124 not read).
5. `band_181_goes_through_at_equal_masses`: J1 (read only).
6. `all_prime_validity_of_the_top_coefficient`: 181's hand averaging identity, which is checked
   for p <= 101 only.

**Smaller precise statements that would finish the job:**

- **S1 (J4).** Derive the second-order Lie-series terms of the launch series J of notes 124 and
  129 at orders 4p + O(1) + 3j, on the exact circle. Show that every term with denominator p^j
  and two exceptional factors has order >= 4p + 3 + 3j when p = 3 mod 4. A finite symbolic run
  of the normalisation at a small prime, say p = 7 or 11 and j = 1, on the exact circle would
  test the margin directly. It is feasible in principle but was not attempted: the full
  equal-mass normal form to order about 4p + 5 is large.
- **S2 (J5).** Read note 124 and confirm that the clock needs only one large prime with a
  nonzero residue. Or show that primes splitting completely in the arc field K, but inert in
  Q(i), exist. They do by Chebotarev when i is not in K, but K may contain i.
- **S3, a fallback if S1 fails by one order.** At p = 1 mod 4, compute the A_1 scalar of note
  130 (two tides with l1 = l2 = (p-1)/2) mod p and the bilinear residue at 4p + 1 + 3j. Then
  compare its time function with (5.1) by a pole count as in 129 section 5.

**What would refute L.** That needs an algebraic arc of exactly circular, tilted, equal-mass
launches with J identically zero. None is known. The circular Sitnikov family (e on the
normal axis) is exactly invariant and has exact parabolic escapes. It is excluded by
e1^2 + e2^2 >= R^(-beta), and section 5.2 uses exactly that factor. So the tilt hypothesis is
used, and it is sharp in this sense.

## 8. Float runs and checks

No float run was made. The only checks run were `uv run chemlean` and `--sorries` on this
program. Per the user's instruction, I did not run ruff, pytest or `--sorries` on
`general_theorem.chem.py`.
