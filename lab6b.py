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

