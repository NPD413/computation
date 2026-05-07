#calculate total cost using product prices and quantities
n=int(input("total number of products: "))
t=list(map(int,input("enter the price of the product:").split()))
d=list(map(int,input("enter the quantity of product purchased:").split()))
c=0
for i in range(n):
    c +=t[i]*d[i]
print(c)