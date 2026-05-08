<<<<<<< HEAD
n=int(input("enter the number of elements:"))
v=list(map(int,input("enter the numbers:").split()))
t=int(input("enter the search element: "))
for i in range(n):
    if v[i]==t:
        print(i)
        break
else:
=======
n=int(input("enter the number of elements:"))
v=list(map(int,input("enter the numbers:").split()))
t=int(input("enter the search element: "))
for i in range(n):
    if v[i]==t:
        print(i)
        break
else:
>>>>>>> 5e4570f769d7c13e245f597f62fbdc7bde312d12
    print("not in array")