n,e=map(int,input().split())
graph=[[] for i in range(n)]
for i in range(e):
    u,v=map(int,input().split())
    graph[u].append(v)
    graph[v].append(u)
s=int(input())
print("bfs traversal", end=" ")
queue=[s]
visited=[False]*n
visited[s]=True
while queue:
    node=queue.pop(0)
    print(node,end=" ")
    for neighbours in graph[node]:
        if visited[neighbours]==False:
            visited[neighbours]=True
            queue.append(neighbours)
print("\n dfs traversal",end="")
visited=[False]*n
def dfs(node):
     visited[node]=True
     print(node,end=" ")
     for neighbours in graph[node]:
         if not visited[neighbours]:
             dfs(neighbours)
dfs(s)