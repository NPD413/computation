n,e=map(int,input().split())
graph=[[] for i in range(n)]
for i in range(e):
    u,v=map(int,input().split())
    graph[u].append(v)
    graph[v].append(u)

s,d=map(int,input().split())
queue=[s]
visited=[False]*n
visited[s]=True
found=False

while queue:
    node=queue.pop(0)
    if node==d:
        found=True
        break

    for neighbours in graph[node]:
        if visited[neighbours]== False:
            visited[neighbours]=True
            queue.append(neighbours)

if found:
    print("found")
else:
    print("not found")