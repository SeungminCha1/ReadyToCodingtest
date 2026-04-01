import heapq
import sys
input = sys.stdin.readline

heap = []
heap_max = []
n = int(input())
for _ in range(n):
    x = int(input())
    if len(heap) == len(heap_max):
        heapq.heappush(heap_max, -x)
    else:
        heapq.heappush(heap, x)
    if heap and -heap_max[0] > heap[0]:
        left = -heapq.heappop(heap_max)
        right = heapq.heappop(heap)

        heapq.heappush(heap, left)
        heapq.heappush(heap_max, -right)
    
    print(-heap_max[0])



# 7
# 1,7
# 1,7,5
# 1 2 3 4 5 6

# 1 5 2 