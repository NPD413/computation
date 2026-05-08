<<<<<<< HEAD
n=int(input("number of books:"))
id=list(map(int,input("enter the elements:").split()))
x,k=map(int,input("enter x,k:").split())
found=False
for i in range(n):
    if id[i]==x:
        found=True
    if i<k:
        print("valid axcess")
    else:
        print("invalid axcess")
    break
if not found:
    print("does not exist")
=======
n=int(input("number of books:"))
id=list(map(int,input("enter the elements:").split()))
x,k=map(int,input("enter x,k:").split())
found=False
for i in range(n):
    if id[i]==x:
        found=True
    if i<k:
        print("valid axcess")
    else:
        print("invalid axcess")
    break
if not found:
    print("does not exist")
>>>>>>> 5e4570f769d7c13e245f597f62fbdc7bde312d12
