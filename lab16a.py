n=int(input())
bids=list(map(int,input().split()))
bids.sort(reverse=True)
print(bids[0])
if n>1:
    print(bids[1])