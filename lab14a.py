t=input().strip()
p=input().strip()

n=len(t)
m=len(p)

found=False

for i in range(n-m+1):
    j=0
    while j<m and t[i+j]==p[j]:
        found=True
        break
if found==True:
    print("patern found")
else:
    print("pattern not found")
