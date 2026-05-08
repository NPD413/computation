<<<<<<< HEAD
#find the minimum element in an unsorted array using basic traversal
n=int(input("number of elements: "))
arr=list(map(int,input("enter the elements:").split()))
min_value=arr[0]
for i in arr:
    if i < min_value:
        min_value=i
=======
#find the minimum element in an unsorted array using basic traversal
n=int(input("number of elements: "))
arr=list(map(int,input("enter the elements:").split()))
min_value=arr[0]
for i in arr:
    if i < min_value:
        min_value=i
>>>>>>> 5e4570f769d7c13e245f597f62fbdc7bde312d12
print(min_value)