n=int(input("enter the how many numbers: "))
v=list(map(int,input("enter the finishing lines").split()))
for i in range(n):
    for j in range(i+1,n):
        if v[i]>v[j]:
            v[i],v[j]=v[j],v[i]
print(v[2])