"""Finite exterior energy polynomials for arbitrary inner ellipses in note 122.

I read notes 19, 52 and 74. The time substitution, the Poisson table,
the link from formal commutation to physical drift and the terminal signs
are hand joins. No numerical integration or outside sources are used.
"""

from fractions import Fraction as F

from b_clock_poly import Poly, add, constant, derivative, multiply, scale, variable

Series = dict[int, Poly]


def _positive(value):
    if type(value) not in (int, F):
        raise TypeError("expected an integer or Fraction")
    if value <= 0:
        raise ValueError("positive value required")
    return F(value)


def _sum_series(*terms):
    orders = set().union(*(term.keys() for term in terms))
    result = {}
    for j in orders:
        entry = add(*(term[j] for term in terms if j in term))
        if entry:
            result[j] = entry
    return result


def _angular(i, j):
    if i == j:
        return {}
    return scale(variable(f"L{min(i, j)}{max(i, j)}"), 1 if i < j else -1)


def _table(size, lam):
    """Return the linear bracket table before division by inner reduced mass."""
    table = {}

    def put(x, y, value):
        if value:
            table[x, y] = value
            table[y, x] = scale(value, -1)

    r, a, d = (variable(x) for x in ("r", "A", "D"))
    put("r", "D", r)
    put("r", "A", d)
    put("D", "A", add(a, scale(r, -lam)))
    for i in range(size):
        q, p, c = (f"{name}{i}" for name in "qPC")
        acc = add(variable(c), scale(variable(q), -lam))
        put("r", p, variable(q))
        put("r", c, variable(p))
        put(q, "D", variable(q))
        put(q, "A", variable(p))
        put(p, "A", acc)
        put("D", c, acc)
        put(q, p, r)
        put(p, c, add(a, scale(r, -lam)))
        for j in range(size):
            put(q, f"C{j}", d if i == j else _angular(i, j))
        for j in range(i + 1, size):
            put(p, f"P{j}", scale(_angular(i, j), -1))
            put(c, f"C{j}", scale(_angular(i, j), lam))
            angular = f"L{i}{j}"
            for name in "qPC":
                put(angular, f"{name}{i}", variable(f"{name}{j}"))
                put(angular, f"{name}{j}", scale(variable(f"{name}{i}"), -1))
            for k in range(size):
                for ell in range(k + 1, size):
                    if (i, j) < (k, ell):
                        terms = []
                        if i == k:
                            terms.append(_angular(j, ell))
                        if i == ell:
                            terms.append(_angular(k, j))
                        if j == k:
                            terms.append(_angular(ell, i))
                        if j == ell:
                            terms.append(_angular(i, k))
                        put(angular, f"L{k}{ell}", add(*terms))
    return table


class Clock:
    """Use G=1, two inner masses, a third mass and λ=-2E/n > 0."""

    def __init__(self, first, second, third, lam, size=3):
        """Fix the physical masses, clock parameter and dimension."""
        if size not in (2, 3):
            raise ValueError("expected two or three axes")
        self.size = size
        self.lam = _positive(lam)
        self.first, self.second, self.third = map(_positive, (first, second, third))
        self.m = self.first + self.second
        self.total = self.m + self.third
        self.n = self.first * self.second / self.m
        self.f = self.m * self.third / self.total
        self.table = _table(size, self.lam)
        self.inner = {x for x, y in self.table}

    def _rates(self, poly):
        return add(
            *(
                multiply(derivative(poly, x), rate)
                for (x, y), rate in self.table.items()
                if y == "A"
            )
        )

    def split(self, poly):
        """Return the mean and the zero-mean primitive of the oscillation."""
        degree = max((sum(x in self.inner for x in k) for k in poly), default=0)
        mean = poly
        primitive = {}
        for j in range(1, degree + 1):
            # Remove frequency j by multiplying by 1+δ²/(λ j²).
            correction = scale(self._rates(mean), 1 / (self.lam * j**2))
            primitive = add(primitive, scale(correction, -1))
            mean = add(mean, self._rates(correction))
        return mean, primitive

    def _gradient(self, order, poly):
        """Scaled derivatives with respect to the outer Y,V."""
        de = [derivative(poly, f"e{i}") for i in range(self.size)]
        dz = [derivative(poly, f"z{i}") for i in range(self.size)]
        radial = scale(poly, -F(order, 2))
        for i in range(self.size):
            radial = add(
                radial,
                scale(multiply(variable(f"e{i}"), de[i]), -1),
                scale(multiply(variable(f"z{i}"), dz[i]), F(1, 2)),
            )
        return [add(de[i], multiply(variable(f"e{i}"), radial)) for i in range(self.size)], dz

    def bracket(self, left: Series, right: Series, limit: int) -> Series:
        """Compute the Poisson bracket through order limit in s."""
        result = {}
        for j, p in left.items():
            for k, q in right.items():
                if j + k > limit:
                    continue
                dp = {x: derivative(p, x) for x in self.inner}
                dq = {x: derivative(q, x) for x in self.inner}
                inner = add(
                    *(
                        multiply(dp[x], dq[y], v)
                        for (x, y), v in self.table.items()
                        if dp[x] and dq[y]
                    )
                )
                result = _sum_series(result, {j + k: scale(inner, 1 / self.n)})
                if j + k < limit:
                    px, pv = self._gradient(j, p)
                    qx, qv = self._gradient(k, q)
                    outer = add(
                        *(
                            add(multiply(x, w), scale(multiply(v, y), -1))
                            for x, v, y, w in zip(px, pv, qx, qv, strict=True)
                        )
                    )
                    result = _sum_series(result, {j + k + 1: scale(outer, 1 / self.f)})
        return result

    def hamiltonian(self, limit: int) -> Series:
        """Return r(H-E), with q pointing from first to second."""
        q2, eq, z2 = [
            add(*(multiply(variable(f"{x}{i}"), variable(f"{y}{i}")) for i in range(self.size)))
            for x, y in ("qq", "eq", "zz")
        ]
        r = variable("r")
        result = {0: scale(add(variable("A"), constant(-self.m)), self.n)}
        if limit >= 2:
            result[2] = scale(multiply(r, add(scale(z2, F(1, 2)), constant(-self.total))), self.f)
        # Legendre recurrence for the two offset inverse distances.
        previous, current = constant(1), eq
        for j in range(2, limit // 2):
            previous, current = (
                current,
                add(
                    scale(multiply(eq, current), F(2 * j - 1, j)),
                    scale(multiply(q2, previous), -F(j - 1, j)),
                ),
            )
            moment = (
                self.first * (-self.second / self.m) ** j + self.second * (self.first / self.m) ** j
            )
            if moment:
                result[2 * j + 2] = scale(multiply(r, current), -self.third * moment)
        return result

    def _transform(self, series, generator, limit, sign):
        term = result = series
        for k in range(1, limit // min(generator) + 1):
            term = {
                j: scale(p, F(sign, k)) for j, p in self.bracket(term, generator, limit).items()
            }
            if not term:
                break
            result = _sum_series(result, term)
        return result

    def energy(self, limit: int) -> Series:
        """Return the commuting exterior series through limit, before error bounds."""
        if type(limit) is not int or limit < 2:
            raise ValueError("limit must be an integer at least two")
        series = self.hamiltonian(limit)
        steps = []
        for order in range(2, limit + 1):
            if order not in series:
                continue
            _, primitive = self.split(series[order])
            if primitive:
                generator = {order: primitive}
                series = self._transform(series, generator, limit, 1)
                steps.append(generator)
        del series[0]
        for generator in reversed(steps):
            series = self._transform(series, generator, limit, -1)
        return {j: scale(p, self.lam / (self.f * self.m)) for j, p in series.items()}
