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