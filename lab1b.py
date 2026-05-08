<<<<<<< HEAD
n=int(input())
total=0
for i in range(n):
    p,d=map(int,input().split())
    total_price=p-(p*d/100)
    total+=total_price
d1=0
d2=0
if total>500:
    d1=total*0.10
if total>1000:
    d2=150

final_price=total-max(d1,d2)
print(int(final_price))
=======
n,m=map(int,input("enter n,m: ").split())
n=list(map(int,input("enter the elements:").split()))
sum=0
for i in n:
    sum+=i
    c=sum%m
print(c)

>>>>>>> 5e4570f769d7c13e245f597f62fbdc7bde312d12
