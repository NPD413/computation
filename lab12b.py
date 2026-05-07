n=int(input("enter the number of cars: "))
v=list(map(int,input("enter the cars:").split()))
d=int(input("enter the distance:"))
min_dist=v[0]
for i in v:
    if i<min_dist:
        min_dist=i
        c=d/min_dist
print(c)
