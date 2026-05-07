#store,iterate and calculate total product prices using arrays or list
n=int(input("number of elements:"))
price=list(map(int,input("enter the values").split()))
total_price=0
for i in price:
    total_price +=i 
print(total_price)
