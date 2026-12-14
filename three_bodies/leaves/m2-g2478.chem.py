"""Micro-obligation g2478 for consumer H23-E09 (child h23-outer-eccentricity-drift).

Exact hypotheses: k = f = (1, 0, 0);  N = (x, y, 0);  m = (0, 0, 1).
Exact conclusion: m . (k x N) = y, and the other two components of k x N vanish.
Single step: k x N = (0*0 - 0*y, 0*x - 1*0, 1*y - 0*x) = (0, 0, y).

Chemlean has no vector type, so a vector is a triple of scalar expressions and
the cross product is written out component by component.  The components of
k, f, N and m are the exact values the obligation names; N keeps the two free
components x and y.  Nothing else is assumed, no inequality is needed, and the
result holds for every real x and y.

The claim is proved three times, each a full statement of the same implication:

  1. `the_vectors_written_out` writes k, f, N and m as their exact triples and
     proves all four parts of the conclusion.  It rests on nothing.
  2. `given_k_and_N` carries k = f = (1, 0, 0) and N = (x, y, 0) as explicit
     equality antecedents and keeps m = (0, 0, 1) literal.
  3. `given_m` carries m = (0, 0, 1) as an explicit equality antecedent and
     keeps k and N literal.

Together the three make every stated antecedent explicit at least once while
never assuming any part of the conclusion.  The cross product is the exact
polynomial computation of the single step, done by chemlean's own prover.

Joins made by reading (no program checks them): none.  There is no hand join,
no cited source, no composition with another leaf, and no use of A06 or A15.
There is no `sorry`, no float, and no dropped case: x and y are universally
quantified.
"""

from chemlean import *


def cross(u, v):
    """The cross product of two triples, with every component written out.

    (u x v)_i is the usual (u_j v_k - u_k v_j) polynomial in the components.
    """
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def dot(u, v):
    """The dot product of two triples as a scalar polynomial."""
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


@theorem
def the_vectors_written_out():
    """k = f = (1, 0, 0), N = (x, y, 0), m = (0, 0, 1): the full conclusion.

    Every vector is written as its exact triple, so the theorem rests on
    nothing but its own numbers.  It shows that k x N has first and second
    components 0, third component y, and that m . (k x N) = y.
    """
    x = unknown("x")
    y = unknown("y")
    k = (1, 0, 0)
    N = (x, y, 0)
    m = (0, 0, 1)
    c = cross(k, N)
    return show(c[0] == 0) and show(c[1] == 0) and show(c[2] == y) and show(dot(m, c) == y)


@theorem
def given_k_and_N():
    """Given k = f = (1, 0, 0) and N = (x, y, 0), with m = (0, 0, 1): conclusion.

    The components of k, f and N are free unknowns, fixed only by the equality
    antecedents.  None of the four conclusions is among them; each is shown.
    """
    x = unknown("x")
    y = unknown("y")
    kx = unknown("kx")
    ky = unknown("ky")
    kz = unknown("kz")
    fx = unknown("fx")
    fy = unknown("fy")
    fz = unknown("fz")
    nx = unknown("nx")
    ny = unknown("ny")
    nz = unknown("nz")
    with given(
        kx == 1,
        ky == 0,
        kz == 0,
        fx == 1,
        fy == 0,
        fz == 0,
        nx == x,
        ny == y,
        nz == 0,
    ):
        c = cross((kx, ky, kz), (nx, ny, nz))
        m = (0, 0, 1)
        return show(c[0] == 0) and show(c[1] == 0) and show(c[2] == y) and show(dot(m, c) == y)


@theorem
def given_m():
    """Given m = (0, 0, 1), with k = (1, 0, 0) and N = (x, y, 0): conclusion.

    The components of m are free unknowns, fixed only by the equality
    antecedents.  k and N are written as their exact triples.  All four parts
    of the conclusion are shown, not assumed.
    """
    x = unknown("x")
    y = unknown("y")
    mx = unknown("mx")
    my = unknown("my")
    mz = unknown("mz")
    with given(mx == 0, my == 0, mz == 1):
        c = cross((1, 0, 0), (x, y, 0))
        return (
            show(c[0] == 0)
            and show(c[1] == 0)
            and show(c[2] == y)
            and show(dot((mx, my, mz), c) == y)
        )
