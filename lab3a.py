<<<<<<< HEAD
"""n,p=map(int,input("enter n,p: ").split())
total=0
for i in range(n):
    a,m=map(int,input("enter a,m: ").split())
    total=(total+pow(a,m,p))%p
print(total)"""



n,p=map(int,input().split())
sum=0
for i in range(n):
    a,m=map(int,input().split())
    sum+=(a**m)%p
print(sum)
=======
n,p=map(int,input("enter n,p: ").split())
total=0
for i in range(n):
    a,m=map(int,input("enter a,m: ").split())
    total=(total+pow(a,m,p))%p
print(total)
>>>>>>> 5e4570f769d7c13e245f597f62fbdc7bde312d12
