import sympy as sp
omega = sp.sqrt(sp.Rational(5,4))
x = [sp.Integer(-1), sp.Integer(0), sp.Integer(1)]
m = [sp.Integer(1)]*3
def d3(i,j): return abs(x[j]-x[i])**3

# z modes: z_i'' = sum_j m_j (z_j - z_i)/|xj-xi|^3 ; char in lam with z~e^{lam t}
M=sp.zeros(3,3)
for i in range(3):
    for k in range(3):
        if k==i: M[i,i]+= sum(-m[j]/d3(i,j) for j in range(3) if j!=i)
        else: M[i,k]+= m[k]/d3(i,k)
lam=sp.symbols('lam')
print("z-mode eigenvalues (lam^2):", M.eigenvals())
print("z charpoly in lam^2:", sp.factor(M.charpoly(sp.symbols('mu')).as_expr()))

# planar 12x12 eigenvals (numeric)
A=sp.zeros(12,12)
def ip(i,c): return 2*i+c
def iv(i,c): return 6+2*i+c
for i in range(3):
    A[ip(i,0),iv(i,0)]=1; A[ip(i,1),iv(i,1)]=1
    A[iv(i,0),iv(i,1)]+=2*omega; A[iv(i,0),ip(i,0)]+=omega**2
    A[iv(i,1),iv(i,0)]+=-2*omega; A[iv(i,1),ip(i,1)]+=omega**2
    for k in range(3):
        if k==i:
            A[iv(i,0),ip(i,0)]+=sum(2*m[j]/d3(i,j) for j in range(3) if j!=i)
            A[iv(i,1),ip(i,1)]+=sum(-m[j]/d3(i,j) for j in range(3) if j!=i)
        else:
            A[iv(i,0),ip(k,0)]+=-2*m[k]/d3(i,k)
            A[iv(i,1),ip(k,1)]+=m[k]/d3(i,k)
print("planar eigenvals (numeric):", [complex(e).__round__(6) for e in A.eigenvals() ])
for e in A.eigenvals():
    print(complex(e).__round__(6), "mult", A.eigenvals()[e])
