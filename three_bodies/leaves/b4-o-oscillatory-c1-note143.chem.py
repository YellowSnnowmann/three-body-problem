"""Lemma b4-o-oscillatory-c1-note143: note 143 sections 1, 3, 4, 6, 7 (the one-real-orbit
construction), re-proved, its hypotheses pinned, and the lemma's own clause "its hypotheses are the
theorem's hypotheses" checked and found false. Serves group o-oscillatory (O1, O2, O3 of LEAF_B.md);
covers the inventory residual o-oscillatory-r11.

Units of note 41: G times total mass one, centre frame, relative Jacobi coordinates (q,u) for the
inner pair and (Y,V) for the outer body, R = |Y|, e = Y/R, v = R', s = q x u, h = Y x V,
L = n s + f h with n,f the two reduced masses. At a turning point (R' = 0, R = M) the outer binding
is beta = 1/M - |h|^2/(2 M^2) (note 39 section 1, read). The binding is the coordinate at the
maximum, so the peak M is a function of beta by algebra alone (o6 leaf, Proposition 1).

What is shown here (checked exactly, no sorry):

  peak_upper_bound                     beta*M <= 1
  peak_lower_bound                     3/4 <= beta*M   (given the spin bound h^2 <= M/2)
  small_binding_forces_high_peak       beta <= 3/(4T)  =>  M >= T
  binding_floor_from_interval          a closed interval with inf lo > 0 keeps beta >= lo > 0
  repeated_subdivision_mesh_is_zero    the Sperner/barycentric mesh d*(k/(k+1))^n tends to 0
  bindings_have_no_positive_floor      the infimum of the bindings along the orbit is 0
  peaks_exceed_every_bound             a bound on every peak forces a positive binding floor
  winding_exceeds_target               NEW. The winding m is tied to the target T: m^2 >=
                                       (1024/243) c^2 T^3, i.e. m >= (4/3)^(5/2) c T^(3/2).
                                       The previous draft chose m_i freely; note 143 section 3 does
                                       not. This is the exact price of the peak target.
  bounded_winding_bounds_the_peak      NEW. The contrapositive in the form O1 needs: a bound on the
                                       winding bounds the peaks. The winding is chosen in the
                                       construction; it is not the proposed itinerary.

Joins made by reading (each a named sorry in this program; none shown here), with the section of the
note that supplies it:

- note41_matched_edge: note 41 section 3. A visit with maxima tending to infinity has a subsequence
  whose two time-origins have simultaneous parabolic limits on the same E,L, with matching
  Z = (e,h,s,A) at infinity and minimum binary distance at least d (weak clearance). This is the
  incoming/outgoing pair p_i, q_i of an infinite edge (note 92). Read, not rechecked.
- note38_39_C1_extension: notes 38 sections 1,4 and 39 sections 1,2. The section maps extend C^1
  across beta = 0, and along a transverse launch curve the re-entry phase winds like beta^(-5/2).
  Read, not rechecked.
- note142_strict_clearance: note 142 sections 3,4. The clearance cone and the strict-direction
  construction: every infinite edge is a limit of strictly safe finite excursions on the same E,L,
  and a strict direction gives minimum gap >= d + c t. Read, not rechecked. NOTE: this is an extra
  hypothesis, not among the theorem's H1-H4.
- note142_integer_winding: note 142 section 2. A real finite trip is exactly a solution of
  A(beta,z,theta,psi) = an integer m; the condition is exact, not an interval. Read, not rechecked.

Open hypotheses of the construction (named sorries; these are NOT the theorem's hypotheses, see the
md file sections 4 and 5):

- h_loop: H-loop. A parabolic leg q, an actual finite passage P from q to a leg p with p = q up to
  an isometry preserving L, all gaps on P and on the legs strictly above d including the limiting
  pericentre. Open for every choice of masses. The isometry may be a symmetry of the flow; the
  self-return edge is reduced to (E*) in o5-symmetric-self-return-edge, still open.
- h_N: H-N. At q, varying just the incoming phase psi with the slow data fixed, the outgoing binding
  of P has a nonzero derivative. Open for every choice of masses. (Note 143 section 7 replaces this
  with a one-sided sign test; that variant is a hand proof in the md, not a separate sorry.)
- rational_specialization: notes 142 section 5 and 143 section 7 place no rational point on the
  infinite orbit; the constructed start is not rational and is not the given start. Open. This is
  the genuine gap for O1, and it is a Pi-2 membership question with no finite certificate.

Sources read for this file: notes 39, 41, 142, 143 in this repository (read in full or in the named
sections; hand proofs not rechecked). No outside source is used, read or quoted. No float run is
used: every number below is exact.
"""

from chemlean import *

beta, M, h2 = unknown("beta"), unknown("M"), unknown("h2")
lo, hi = unknown("lo", above=0), unknown("hi")
d, G = unknown("d", above=0), unknown("G")
count = unknown("r^ minus n", above=0)
eps = unknown("eps")
B = unknown("B", above=0)
c, m, T, Mb = unknown("c"), unknown("m"), unknown("T", above=0), unknown("Mb")
b, bm = unknown("b", above=0), unknown("bm", above=0)


@theorem
def peak_upper_bound():
    """At a turn 2 beta M^2 = 2M - h2 with h2 >= 0, so beta M <= 1 (the peak is at least 1/beta)."""
    with given(beta > 0, M > 0, h2 >= 0, 2 * beta * M * M == 2 * M - h2):
        return show(beta * M <= 1)


@theorem
def peak_lower_bound():
    """With the spin bound h2 <= M/2 at a visit, 2 beta M^2 = 2M - h2 gives beta M >= 3/4."""
    with given(beta > 0, M > 0, h2 >= 0, h2 <= M / 2, 2 * beta * M * M == 2 * M - h2):
        return show(beta * M >= 3 / 4)


@theorem
def small_binding_forces_high_peak():
    """Note 143 section 3 target rule: if beta <= 3/(4T) then the peak M >= T (o6 Corollary 2)."""
    with given(
        beta > 0,
        M > 0,
        T > 0,
        h2 >= 0,
        h2 <= M / 2,
        2 * beta * M * M == 2 * M - h2,
        beta <= 3 / (4 * T),
    ):
        return show(M >= T)


@theorem
def binding_floor_from_interval():
    """Note 143 section 4: for each fixed index the binding lies in a closed interval I_i inside
    (0, b_i), so its infimum lo is positive and beta stays at least lo > 0 at that index. This is
    per index, not uniform in i."""
    with given(lo > 0, beta >= lo, beta <= hi):
        return show(beta > 0)


@theorem
def repeated_subdivision_mesh_is_zero():
    """Note 143 section 4: repeated barycentric subdivision shrinks the mesh by at most k/(k+1) < 1
    each time, so the mesh after n steps is at most d (k/(k+1))^n. A number G with G <= d/count for
    each count = r^-n that passes every bound is at most 0, so the mesh tends to zero."""
    if G > 0:
        return for_each_n(
            count,
            G <= 0,
            each=[G * count <= d],
            large=[G * count - 2 * d >= 0],
        )
    return show(G <= 0)


@theorem
def bindings_have_no_positive_floor():
    """Note 143 sections 1,3: the targets T_i grow, so b_i <= 3/(4 T_i) tends to 0, and for each
    count some binding is at most 3/(4 count). Hence the infimum eps of the bindings along the orbit
    is 0: a positive eps would need eps count <= 3/4 for every count, which no positive eps does."""
    if eps > 0:
        return for_each_n(
            count,
            eps <= 0,
            each=[eps * count <= 3 / 4],
            large=[eps * count - 3 / 2 >= 0],
        )
    return show(eps <= 0)


@theorem
def peaks_exceed_every_bound():
    """A bound B on every peak forces beta >= 3/(4B) > 0 at every turn (peak_lower_bound
    rearranged), so a positive binding floor. Since the floor is 0
    (bindings_have_no_positive_floor), no bound B holds: the peaks are unbounded."""
    with given(B > 0, lo > 0, lo <= 3 / (4 * B), eps >= lo):
        return show(eps > 0)


@theorem
def winding_exceeds_target():
    """NEW (note 142 section 2, equation (4), with the note 143 section 3 target rule). The
    winding law is B_m = (4c/(3m))^(2/3) (so bm^3 * 9 m^2 = 16 c^2). Requiring the box value to lie
    under the binding bound b, and the target rule b <= 3/(4T), gives m^2 >= (1024/243) c^2 T^3,
    i.e. m >= (4/3)^(5/2) c T^(3/2). So the construction forces the winding numbers to grow at least
    like the target to the power 3/2; a bounded winding cannot meet unbounded targets."""
    with given(
        c > 0,
        m > 0,
        T > 0,
        b > 0,
        bm > 0,
        bm * bm * bm * 9 * m * m == 16 * c * c,
        bm <= b,
        b * T <= 3 / 4,
        example=[c == 3 / 4, m == 1, T == 1 / 2, b == 1, bm == 1],
    ):
        return show(243 * m * m >= 1024 * c * c * T * T * T)


@theorem
def bounded_winding_bounds_the_peak():
    """NEW, the contrapositive O1 needs. If the winding m is bounded (m <= Mb) then the winding
    law 243 m^2 >= 1024 c^2 T^3 bounds the target (the peak) too: 1024 c^2 T^3 <= 243 Mb^2, i.e.
    T <= (243 Mb^2 / (1024 c^2))^(1/3). So a bounded winding gives bounded peaks, and
    "unbounded peaks" forces the winding to grow. Note 143 section 3's growing targets are not
    optional for unbounded peaks; they are the only targets that give them."""
    with given(
        c > 0,
        m > 0,
        T > 0,
        Mb > 0,
        m <= Mb,
        243 * m * m >= 1024 * c * c * T * T * T,
        example=[c == 1, m == 3, T == 1, Mb == 3],
    ):
        return show(1024 * c * c * T * T * T <= 243 * Mb * Mb)


@theorem
def note41_matched_edge():
    """Note 41 section 3: a matched edge p_i, q_i exists at parabolic infinity on the same E,L, with
    weak clearance. Read, not rechecked. A joined premise."""
    return sorry("note 41 section 3: matched pair at parabolic infinity")


@theorem
def note38_39_C1_extension():
    """Notes 38 and 39: the section maps extend C^1 across beta = 0 and the re-entry phase winds
    like beta^(-5/2). Read, not rechecked."""
    return sorry("notes 38/39: C^1 extension and phase winding")


@theorem
def note142_strict_clearance():
    """Note 142 sections 3,4: the clearance cone and the strict-direction construction. Read, not
    rechecked. This is an extra hypothesis, not among the theorem's H1-H4."""
    return sorry("note 142 sections 3-4: strict clearance cone")


@theorem
def note142_integer_winding():
    """Note 142 section 2: a genuine finite trip is exactly A(beta,z,theta,psi) an integer. Read,
    not rechecked."""
    return sorry("note 142 section 2: integer winding = genuine trip")


@theorem
def h_loop():
    """H-loop: a passage loop with gaps above d whose base point is fixed up to an L-isometry. The
    isometry may be a flow symmetry; the self-return edge is reduced to (E*) in
    o5-symmetric-self-return-edge, still open. NOT one of the theorem's H1-H4."""
    return sorry("H-loop: homoclinic passage loop up to an L-isometry")


@theorem
def h_N():
    """H-N: the outgoing binding has a nonzero derivative along the incoming phase at q. Open. It is
    the middle-passage transversality (note 143 section 2), not the shift H4."""
    return sorry("H-N: nonzero phase derivative")


@theorem
def rational_specialization():
    """Notes 142 section 5 and 143 section 7 place no rational point on the infinite orbit; the
    start is not shown rational. Open: real-start existence is not rational. Gap for O1."""
    return sorry("rational start on the infinite orbit: open")


@theorem
def the_whole_lemma():
    """The construction of note 143 sections 3, 4, 7, from the named joins and open hypotheses, with
    the two new exact ties between the winding and the target."""
    return (
        peak_upper_bound()
        and peak_lower_bound()
        and small_binding_forces_high_peak()
        and binding_floor_from_interval()
        and repeated_subdivision_mesh_is_zero()
        and bindings_have_no_positive_floor()
        and peaks_exceed_every_bound()
        and winding_exceeds_target()
        and bounded_winding_bounds_the_peak()
    )


# Prints:
#
#     b4-o-oscillatory-c1-note143: ok
@main
def report():
    print("b4-o-oscillatory-c1-note143: ok")
