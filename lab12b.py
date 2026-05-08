<<<<<<< HEAD
n=int(input("enter the number of cars: "))
v=list(map(int,input("enter the cars:").split()))
d=int(input("enter the distance:"))
min_dist=v[0]
for i in v:
    if i<min_dist:
        min_dist=i
        c=d/min_dist
print(c)
=======
n=int(input("enter the number of cars: "))
v=list(map(int,input("enter the cars:").split()))
d=int(input("enter the distance:"))
min_dist=v[0]
for i in v:
    if i<min_dist:
        min_dist=i
        c=d/min_dist
print(c)
>>>>>>> 5e4570f769d7c13e245f597f62fbdc7bde312d12
