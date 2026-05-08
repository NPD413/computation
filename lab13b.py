<<<<<<< HEAD
n=int(input("number of cars: "))
length=list(map(int,input("length of the cars:").split()))
speed=list(map(int,input("speed of the cars:").split()))
left=1
right=n-1
max_time=0
while left<=right:
    left_time=length[left]/speed[left]
    right_time=length[right]/speed[left]
    max_time=max(max_time,left_time,right_time)
    left+=1
    right-=1
print(int(max_time))
=======
n=int(input("number of cars: "))
length=list(map(int,input("length of the cars:").split()))
speed=list(map(int,input("speed of the cars:").split()))
left=1
right=n-1
max_time=0
while left<=right:
    left_time=length[left]/speed[left]
    right_time=length[right]/speed[left]
    max_time=max(max_time,left_time,right_time)
    left+=1
    right-=1
print(int(max_time))
>>>>>>> 5e4570f769d7c13e245f597f62fbdc7bde312d12
