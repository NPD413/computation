"""n=map(int,input("number of elements: "))
ele=list(map(int,input("enter the number of elments: ").split()))
ans=0
for i in ele:
    ans=ans^i
print(ans)"""







n=int(input())
arr=list(map(int,input().split()))
xor=0
for i in arr:
    xor^=i
print(xor)