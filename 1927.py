import sys
import heapq
input = sys.stdin.readline

heap = []

n = int(input())

for _ in range(n):
    x = int(input())
    if x == 0:
        if not heap: 
            print(0)
            continue
        print(heapq.heappop(heap))
    elif x >= 1:
        heapq.heappush(heap, x)
    