#find the minimum element in an unsorted array using basic traversal
n=int(input("number of elements: "))
arr=list(map(int,input("enter the elements:").split()))
min_value=arr[0]
for i in arr:
    if i < min_value:
        min_value=i
print(min_value)