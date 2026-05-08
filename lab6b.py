<<<<<<< HEAD
"""n=map(int,input("number of packets: "))
v=list(map(int,input("packet values recieved by the server: ").split()))
checksum=int(input("enter the checksum value:"))
xor=0
for i in v:
    xor^=i
    
if xor==checksum:
     print("ok")
else:
     print("ANOMALY")
"""






n=int(input())
arr=list(map(int,input().split()))
check=int(input())
xor=0
for i in arr:
     xor^=i

if xor==check:
     print('divisible')
else:
     print('anolomy')
=======
n=map(int,input("number of packets: "))
v=list(map(int,input("packet values recieved by the server: ").split()))
checksum=int(input("enter the checksum value:"))
xor=0
for i in v:
    xor^=i
    
if xor==checksum:
     print("ok")
else:
     print("ANOMALY")

>>>>>>> 5e4570f769d7c13e245f597f62fbdc7bde312d12
