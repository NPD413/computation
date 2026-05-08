<<<<<<< HEAD
"""import math
N,D,K,R=map(int,input("enter N, D, K,R: ").split())
c=(math.comb(D,R)*math.comb(N-D,K-R))/math.comb(N,K)
print(f"{c:.6f}")"""

"""
def comb(n,r):
    if r>n or r<0:
        return 0
    res=1
    r=min(r,n-r)
    for i in range(r):
       res=res*(n-i)//(i+1)
    return res
N,D,K,R=map(int,input("enter N, D, K,R: ").split())
c=(comb(D,R)*comb(N-D,K-R))/comb(N,K)
print(f"{c:.6f}"
"""

def comb(n,r):
    if r>n or r<0:
        return 0
    res=1
    r=min(r,n-r)
    for i in range(r):
        res=res*(n-i)//(i+1)
    return res
N,D,K,R=map(int,input().split())
c=(comb(D,R)*comb(N-D,K-R))/comb(N,K)
print(f"{c:.6f}")













=======
"""import math
N,D,K,R=map(int,input("enter N, D, K,R: ").split())
c=(math.comb(D,R)*math.comb(N-D,K-R))/math.comb(N,K)
print(f"{c:.6f}")"""

def comb(n,r):
    if r>n or r<0:
        return 0
    res=1
    r=min(r,n-r)
    for i in range(r):
       res=res*(n-i)//(i+1)
    return res
N,D,K,R=map(int,input("enter N, D, K,R: ").split())
c=(comb(D,R)*comb(N-D,K-R))/comb(N,K)
print(f"{c:.6f}")
>>>>>>> 5e4570f769d7c13e245f597f62fbdc7bde312d12
