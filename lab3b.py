"""a,b,p,k=map(int,input("enter a,b,p,k: ").split())
c=(a*b)%p
if k%c==0:
    print("divisible")
else:
    print("not divisible")"""








a,b,p,k=map(int,input().split())
sum=(a*b)%p
if sum%k==0:
    print("divisible")
else:
    print("not divisible")