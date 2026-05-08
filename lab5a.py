"""import math

k,r=map(int,input("enter the k,r: ").split())

def comb(n,r):
     return math.comb(n,r)

prob=(comb(13,r)*comb(39,k-r))/comb(52,k)

print(f"{prob:.6f}")"""


import math
k,r=map(int,input().split())
def comb(n,r):
     return math.comb(n,r)

c=(comb(13,r)*comb(39,k-r))/comb(52,k)
print(f"{c:.6f}")
