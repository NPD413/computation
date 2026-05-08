<<<<<<< HEAD
n=int(input("number of cars:"))
v=list(map(int,input("enter the number of cars").split()))
left=0
right=n-1
while left <= right:
    if left==right:
        print(v[left],end=" ")
    else:
        print(v[left],v[right],end=" ")
    left+=1
    right-=1


=======
n=int(input("number of cars:"))
v=list(map(int,input("enter the number of cars").split()))
left=0
right=n-1
while left <= right:
    if left==right:
        print(v[left],end=" ")
    else:
        print(v[left],v[right],end=" ")
    left+=1
    right-=1


>>>>>>> 5e4570f769d7c13e245f597f62fbdc7bde312d12
