"""Micro-obligation g4006 for consumer H74 (row H74-J01 of m1-extract-h74.md).

Exact hypotheses:

    |N| = 1;  T = |N x z|^2;  w = N.z;  |z|^2 = 2 K;  A.N = T/K - 1;  K != 0.

Exact conclusion:

    1 - (A.N)^2 = T w^2 / K^2.

Single step, the one in row H74-J01:

    T = |z|^2 - w^2 = 2 K - w^2, so A.N = 1 - w^2/K;
    then 1 - (1 - w^2/K)^2 = (w^2/K)(2 - w^2/K) = w^2 T / K^2.

Reading the vectors.  Chemlean has no vector type, so N and z are written in the
standard coordinates of R^3: N = (n1, n2, n3), z = (z1, z2, z3).  The Euclidean
dot and cross products are the standard ones, written out:

    N.z    = n1 z1 + n2 z2 + n3 z3,
    |N|^2  = n1^2 + n2^2 + n3^2,
    |z|^2  = z1^2 + z2^2 + z3^2,
    |N x z|^2 = (n2 z3 - n3 z2)^2 + (n3 z1 - n1 z3)^2 + (n1 z2 - n2 z1)^2.

That is a definition of the objects, not an added hypothesis: every vector of R^3
has these coordinates, and these formulas are what the symbols |.|, N.z and N x z
mean.  No mathematical fact about R^3 is assumed.  The one vector identity needed,
|N x z|^2 = |N|^2 |z|^2 - (N.z)^2, is proved here by expanding in these coordinates
(`lagrange_identity_in_coordinates`), not taken on trust.

Joins made by reading: none.  There is no flow, no pair geometry, no cited source,
no integral (A06), no trigonometry (A15) and no wave-integral composition.  Every
step is exact real algebra under the stated hypotheses.  No float is used: every
number in the program is exact.  No `sorry` is used, no case is dropped, and the
conclusion is not among the givens.

The `example` lists one exact model meeting all the antecedents; it shows the
hypotheses are consistent and is not evidence for the claim, which is proved for
every real N, z, T, w, K and A.N meeting them.
"""

from chemlean import *

n1, n2, n3, z1, z2, z3 = (unknown(name) for name in ("n1", "n2", "n3", "z1", "z2", "z3"))
T, w, K, A_N = (unknown(name) for name in ("T", "w", "K", "A_N"))

cross_squared = (n2 * z3 - n3 * z2) ** 2 + (n3 * z1 - n1 * z3) ** 2 + (n1 * z2 - n2 * z1) ** 2
norm_n_squared = n1**2 + n2**2 + n3**2
norm_z_squared = z1**2 + z2**2 + z3**2
dot = n1 * z1 + n2 * z2 + n3 * z3


@theorem
def lagrange_identity_in_coordinates():
    """|N x z|^2 = |N|^2 |z|^2 - (N.z)^2 for the standard dot and cross products.

    Both sides are expanded in the six real coordinates of N and z, so this is the
    polynomial identity behind the vector identity, with nothing assumed.
    """
    return show(cross_squared == norm_n_squared * norm_z_squared - dot**2)


@theorem
def transverse_speed_is_twice_kinetic_minus_radial_squared():
    """|N| = 1, T = |N x z|^2, w = N.z and |z|^2 = 2 K give T = 2 K - w^2.

    The Lagrange identity turns |N x z|^2 into |N|^2 |z|^2 - (N.z)^2; |N| = 1 makes
    that |z|^2 - w^2, and |z|^2 = 2 K finishes it.
    """
    with given(
        norm_n_squared == 1,
        cross_squared == T,
        w == dot,
        norm_z_squared == 2 * K,
        example=[
            n1 == 1,
            n2 == 0,
            n3 == 0,
            z1 == 1,
            z2 == 2,
            z3 == 0,
            T == 4,
            w == 1,
            K == 5 / 2,
        ],
    ):
        return show(
            2 * K - w**2 == T,
            using=[lagrange_identity_in_coordinates],
        )


@theorem
def normal_projection_is_one_minus_radial_over_kinetic():
    """K != 0, T = 2 K - w^2 and A.N = T/K - 1 give A.N = 1 - w^2/K."""
    with (
        given(K != 0),
        given(
            2 * K - w**2 == T,
            A_N == T / K - 1,
            example=[T == 4, w == 1, K == 5 / 2, A_N == 3 / 5],
        ),
    ):
        return show(1 - w**2 / K == A_N)


@theorem
def scaled_projection_is_kinetic_minus_one():
    """K != 0 and A.N = T/K - 1 give K A.N = T - K."""
    with given(K != 0), given(A_N == T / K - 1, example=[T == 4, K == 5 / 2, A_N == 3 / 5]):
        return show(K * A_N == T - K)


@theorem
def squared_projection_identity():
    """T = 2 K - w^2 and K A.N = T - K give K^2 (1 - (A.N)^2) = T w^2."""
    with given(
        2 * K - w**2 == T,
        K * A_N == T - K,
        example=[T == 4, w == 1, K == 5 / 2, A_N == 3 / 5],
    ):
        return show(T * w**2 == K**2 * (1 - A_N**2))


@theorem
def g4006():
    """1 - (A.N)^2 = T w^2 / K^2 from the six stated hypotheses.

    The single step of row H74-J01.  |N| = 1 and T = |N x z|^2 give
    T = |z|^2 - w^2 by the Lagrange identity; |z|^2 = 2 K then gives T = 2 K - w^2.
    Hence A.N = T/K - 1 = 1 - w^2/K, and 1 - (A.N)^2 = (w^2/K)(2 - w^2/K)
    = T w^2/K^2.  The only division is by K, which the hypothesis K != 0 rules out
    as zero.  The conclusion is not among the givens.
    """
    with (
        given(K != 0),
        given(
            norm_n_squared == 1,
            cross_squared == T,
            w == dot,
            norm_z_squared == 2 * K,
            A_N == T / K - 1,
            example=[
                n1 == 1,
                n2 == 0,
                n3 == 0,
                z1 == 1,
                z2 == 2,
                z3 == 0,
                T == 4,
                w == 1,
                K == 5 / 2,
                A_N == 3 / 5,
            ],
        ),
    ):
        return show(
            T * w**2 / K**2 == 1 - A_N**2,
            using=[
                transverse_speed_is_twice_kinetic_minus_radial_squared,
                scaled_projection_is_kinetic_minus_one,
                squared_projection_identity,
            ],
        )


@main
def run():
    print("m2-g4006: |N|=1, T=|N x z|^2, w=N.z, |z|^2=2K, A.N=T/K-1, K!=0")
    print("give 1 - (A.N)^2 = T w^2/K^2; checked for every real N, z, T, w, K, A.N.")
