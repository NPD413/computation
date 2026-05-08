import heapq
n=int(input())
bids=list(map(int,input().split()))
pq=[]
for i in bids:
    heapq.heappush(pq,-i)
print(-pq[0])