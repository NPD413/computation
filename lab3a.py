n,p=map(int,input("enter n,p: ").split())
total=0
for i in range(n):
    a,m=map(int,input("enter a,m: ").split())
    total=(total+pow(a,m,p))%p
print(total)