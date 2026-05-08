pattern=input().strip()
m=len(pattern)
lps=[0]*m
for i in range(m):
    max_len=0
    for j in range(1,i+1):
        if pattern[:j]==pattern[i-j+1:i+1]:
            max_len=j
    lps[i]=max_len
print(*lps)