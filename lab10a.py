n=int(input())
s=set()
for _ in range(n):
    s.add(input())
q=int(input())
for _ in range(q):
    x=input()
    if x in s:
        print("found")
    else:
        print("not found")
