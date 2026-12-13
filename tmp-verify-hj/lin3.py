import sympy as sp
omega = sp.sqrt(sp.Rational(5,4))
x = [sp.Integer(-1), sp.Integer(0), sp.Integer(1)]
m = [sp.Integer(1)]*3
def d3(i,j): return abs(x[j]-x[i])**3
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
ev=A.eigenvals()
for e in ev:
    print(round(float(sp.re(e)),6), round(float(sp.im(e)),6), "mult", ev[e])
print("---- spatial full 18 dim ----")
B=sp.zeros(18,18)
def jp(i,c): return 3*i+c
def jv(i,c): return 9+3*i+c
for i in range(3):
    for c in range(3):
        B[jp(i,c),jv(i,c)]=1
    # centrifugal omega^2 on x,y only
    B[jv(i,0),jp(i,0)]+=omega**2
    B[jv(i,1),jp(i,1)]+=omega**2
    B[jv(i,0),jv(i,1)]+=2*omega
    B[jv(i,1),jv(i,0)]+=-2*omega
    for k in range(3):
        for c in range(3):
            if k==i:
                B[jv(i,c),jp(i,c)]+=sum(-m[j]/d3(i,j) for j in range(3) if j!=i)
            else:
                B[jv(i,c),jp(k,c)]+=m[k]/d3(i,k)
# wait: gravity x-derivative for x-component is -2 m/|d|^3 off-diag, +2m/|d|^3 diag for x; for y,z off-diag +m/|d|^3
# fix x-component properly:
for i in range(3):
    B[jv(i,0),jp(i,0)]+=0  # reset contribution handled below
# recompute carefully
B=sp.zeros(18,18)
for i in range(3):
    for c in range(3):
        B[jp(i,c),jv(i,c)]=1
    B[jv(i,0),jp(i,0)]+=omega**2
    B[jv(i,1),jp(i,1)]+=omega**2
    B[jv(i,0),jv(i,1)]+=2*omega
    B[jv(i,1),jv(i,0)]+=-2*omega
    for k in range(3):
        if k==i:
            B[jv(i,0),jp(i,0)]+=sum(2*m[j]/d3(i,j) for j in range(3) if j!=i)
            B[jv(i,1),jp(i,1)]+=sum(-m[j]/d3(i,j) for j in range(3) if j!=i)
            B[jv(i,2),jp(i,2)]+=sum(-m[j]/d3(i,j) for j in range(3) if j!=i)
        else:
            B[jv(i,0),jp(k,0)]+=-2*m[k]/d3(i,k)
            B[jv(i,1),jp(k,1)]+=m[k]/d3(i,k)
            B[jv(i,2),jp(k,2)]+=m[k]/d3(i,k)
lam=sp.symbols('lam')
print("spatial full charpoly factor:", sp.factor(B.charpoly(lam).as_expr()))
