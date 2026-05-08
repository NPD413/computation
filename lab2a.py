"""n,m=map(int,input("enter n,m: ").split())
n=list(map(int,input("enter the elements:").split()))
sum=0
for i in n:
    sum+=i
    c=sum%m
print(c)



"""

n,m=map(int,input().split())
v=list(map(int,input().split()))
sum=0
for i in v:
    sum+=i
    c=sum%m
print(c)
