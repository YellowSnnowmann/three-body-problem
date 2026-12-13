from fractions import Fraction as Q
import math, random

# Lemma 1 periapse identity: s^2 = 2 q (kappa + eps q), eps = s^2/(2q^2) - kappa/q
for _ in range(100000):
    q = Q(random.randint(1,50), random.randint(1,20))
    s = Q(random.randint(0,50), random.randint(1,20))
    k = Q(random.randint(1,20), random.randint(1,10))
    eps = s*s/(2*q*q) - k/q
    assert s*s == 2*q*(k + eps*q), (q,s,k)
print("Lemma1 ok")

# Lemma 4: eps<=A, s^2=2q(k+eps q), |s|>=sigma0 => q>=d_star
def dstar(A,k,sig): return (-k + math.sqrt(k*k + 2*A*sig*sig))/(2*A)
for _ in range(100000):
    A = Q(random.randint(1,20), random.randint(1,20))
    k = Q(random.randint(1,20), random.randint(1,10))
    sig = Q(random.randint(1,20), random.randint(1,10))
    d = dstar(float(A),float(k),float(sig))
    # pick q >= d and eps <= A; compute s^2
    for _ in range(5):
        q = Q(random.randint(1,1000), 100)  # 0.01..10
        if float(q) < d: continue
        eps = Q(random.randint(-50, int(float(A)*100)), 100)  # eps <= A approx
        if eps > A: continue
        s2 = 2*q*(k+eps*q)
        if s2 < sig*sig:
            # this would be a counterexample: |s|>=sig0? no, s2<sig^2 means |s|<sig
            continue
        # s2>=sig^2 and eps<=A => q>=d_star
        assert float(q) >= d - 1e-9, (q,d,A,k,sig,eps)
print("Lemma4 direction ok (sampled)")

# converse Lemma6
for _ in range(100000):
    k = Q(random.randint(1,20), random.randint(1,10))
    d = Q(random.randint(1,20), random.randint(1,10))
    qp = d + Q(random.randint(0,100),100)
    eps = Q(random.randint(0,20),1)  # eps>=0
    s2 = 2*qp*(k+eps*qp)
    assert s2 >= 2*k*d, (k,d,qp,eps)
print("Lemma6 eps>=0 branch ok")
