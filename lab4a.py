<<<<<<< HEAD
"""import math
n,k=map(int,input("enter n,k: ").split())
c=math.factorial(n)//(math.factorial(k)*math.factorial(n-k))
print(c)"""         

"""def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact

n,k=map(int,input("enter n,k: ").split())
c=factorial(n)//(factorial(k)*factorial(n-k))
print(c)"""




def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact

n,k=map(int,input().split())
s=factorial(n)/(factorial(k)*factorial(n-k))
print(s)
=======
"""import math
n,k=map(int,input("enter n,k: ").split())
c=math.factorial(n)//(math.factorial(k)*math.factorial(n-k))
print(c)"""         

def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact

n,k=map(int,input("enter n,k: ").split())
c=factorial(n)//(factorial(k)*factorial(n-k))
print(c)
>>>>>>> 5e4570f769d7c13e245f597f62fbdc7bde312d12
