n=int(input("enter the number of elements:"))
v=list(map(int,input("enter the numbers:").split()))
t=int(input("enter the search element: "))
for i in range(n):
    if v[i]==t:
        print(i)
        break
else:
    print("not in array")